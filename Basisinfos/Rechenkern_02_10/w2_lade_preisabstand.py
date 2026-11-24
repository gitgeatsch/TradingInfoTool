"""W-II Ladung L-A (E-185) — PREISABSTAND ANDERER BÖRSEN auf den REGEL0-Einstiegen der Menge b.
Vorabfestlegung: Basisinfos/Vorabfestlegung_W2_Neue_Quelle_22_11.md §2 und §8. Freigabe Ladung: Nutzer 22.11. „Ja, L-A laden“.

Lädt NUR öffentliche Stundenkerzen (ohne Schlüssel) von Upbit, Bithumb, Coinbase und rechnet das Merkmal x_A.
Gibt KEINEN Ertrag aus und liest keine Zielgröße außer der Frage, ob ertrag_s vorhanden ist (für die Zählung der Hauptmenge).
Schreibt nur nach data/_w2/preisabstand/. Kurse von Binance aus der lokalen Kopie data/_g7/kurse (mode=ro).

VORAB FESTGELEGT (§2)
  Fremdpreis   Schluss der Stundenkerze mit Beginn = signalstunde (UTC aus dem ANTWORTFELD), in USDT über KRW-USDT bzw. USDT-USD
               derselben Börse und Stunde
  Abstand      p_b(h) = ln(Fremd_b(h) / Binance(h))
  Merkmal      x_A = Mittel über die gültigen Börsen von p_b(Signalstunde) − Median p_b(h), h in den 168 Stunden davor
  gültig       (1) Kerze in der Signalstunde vorhanden (2) ≥ 84 Vorstunden mit allen drei Preisen (3) |Median p_b| < ln 1,25

    python w2_lade_preisabstand.py --probe 5     # je Börse 5 Einstiege laden und auswerten (Kurzprobe)
    python w2_lade_preisabstand.py               # vollständig laden (überspringt Vorhandenes) und auswerten
    python w2_lade_preisabstand.py --nur-auswerten
"""
import json
import os
import sqlite3
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
HIER = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HIER))
MENGE = os.path.join(HIER, "g7_stufe3_menge_b.csv")
ZIEL = os.path.join(PROJ, "data", "_g7", "regel0", "stufe3_zielgroesse_b.csv")
KOPIE = os.path.join(PROJ, "data", "_g7", "kurse")
AB = os.path.join(PROJ, "data", "_w2", "preisabstand")
ROH = os.path.join(AB, "roh")
AUS = os.path.join(AB, "x_a.csv")
BOERSEN = ("upbit", "bithumb", "coinbase")
PAUSE = {"upbit": 0.14, "bithumb": 0.14, "coinbase": 0.22}
VOR = 168
MIN_VOR = 84
GRENZE = np.log(1.25)
FX_VON, FX_BIS = pd.Timestamp("2025-11-20"), pd.Timestamp("2026-10-31")
TXT = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    TXT.append(s)


def hole(url, versuche=5):
    for k in range(versuche):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "w2-ladung/1.0", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 418, 500, 502, 503, 504):
                time.sleep(2.0 * (k + 1))
                continue
            return {"_fehler": e.code}
        except Exception as e:  # noqa
            time.sleep(2.0 * (k + 1))
            last = str(e)[:80]
    return {"_fehler": "netz " + locals().get("last", "")}


# ---------------------------------------------------------------- Märkte und Anfragen
def maerkte():
    for u in ("https://api.upbit.com/v1/market/all", "https://api.bithumb.com/v1/market/all", "https://api.exchange.coinbase.com/products"):
        if not isinstance(hole(u), list):
            raise SystemExit("Marktliste nicht verfügbar (Wartung?): " + u)
    m = {}
    m["upbit"] = {x["market"].split("-")[1] for x in hole("https://api.upbit.com/v1/market/all") if x["market"].startswith("KRW-")}
    m["bithumb"] = {x["market"].split("-")[1] for x in hole("https://api.bithumb.com/v1/market/all") if x["market"].startswith("KRW-")}
    m["coinbase"] = {x["base_currency"] for x in hole("https://api.exchange.coinbase.com/products") if x.get("quote_currency") == "USD"}
    return m


def url_kerzen(b, markt, sig: pd.Timestamp, n=VOR + 1):
    """Kerzen bis einschließlich der Signalstunde (Beginn sig). Auswahl später nach dem Antwortfeld, nie nach der Anfrage."""
    if b == "upbit":
        to = (sig + pd.Timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        return f"https://api.upbit.com/v1/candles/minutes/60?market=KRW-{markt}&to={to}&count={n}"
    if b == "bithumb":   # ohne Zeitzone = KST (Probe 22.11.), mit Z abgelehnt
        to = (sig + pd.Timedelta(hours=10)).strftime("%Y-%m-%d %H:%M:%S")
        return f"https://api.bithumb.com/v1/candles/minutes/60?market=KRW-{markt}&to={urllib.parse.quote(to)}&count={n}"
    st = (sig - pd.Timedelta(hours=n - 1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    en = (sig + pd.Timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
    return f"https://api.exchange.coinbase.com/products/{markt}-USD/candles?granularity=3600&start={st}&end={en}"


def datei(b, sym, sig):
    return os.path.join(ROH, b, "%s_%s.json" % (sym, sig.strftime("%Y%m%d%H")))


def lade_boerse(b, auftraege, stat):
    os.makedirs(os.path.join(ROH, b), exist_ok=True)
    for sym, sig in auftraege:
        f = datei(b, sym, sig)
        if os.path.exists(f):
            stat[b]["vorhanden"] += 1
            continue
        d = hole(url_kerzen(b, sym, sig))
        if not isinstance(d, list):   # Kerzen kommen immer als Liste; alles andere (Fehler, Wartungsseite) wird NICHT gespeichert
            art = str(d.get("_fehler", d.get("status", d.get("error", "?")))) if isinstance(d, dict) else "?"
            stat[b]["fehler"] += 1
            stat[b].setdefault("fehlerarten", {}).setdefault(art[:40], 0)
            stat[b]["fehlerarten"][art[:40]] += 1
        else:
            with open(f + ".tmp", "w", encoding="utf-8") as fh:
                json.dump(d, fh)
            os.replace(f + ".tmp", f)
            stat[b]["geladen"] += 1
        time.sleep(PAUSE[b])


def lade_fx(b):
    """Wechselkurs der Börse für den ganzen Zeitraum, stündlich: KRW-USDT (Upbit/Bithumb), USDT-USD (Coinbase)."""
    f = os.path.join(ROH, "fx_%s.json" % b)
    if os.path.exists(f):
        return
    alle = []
    ende = FX_BIS
    while ende > FX_VON:
        if b == "coinbase":
            st = max(FX_VON, ende - pd.Timedelta(hours=299))
            d = hole("https://api.exchange.coinbase.com/products/USDT-USD/candles?granularity=3600&start=%s&end=%s" % (
                st.strftime("%Y-%m-%dT%H:%M:%SZ"), ende.strftime("%Y-%m-%dT%H:%M:%SZ")))
            ende = st - pd.Timedelta(hours=1)
        else:
            sig = ende - pd.Timedelta(hours=1)
            d = hole(url_kerzen(b, "USDT", sig, n=200))
            ende = ende - pd.Timedelta(hours=200)
        if not isinstance(d, list):
            raise SystemExit("Wechselkurs %s: Fehler %s" % (b, d))
        alle.extend(d)
        time.sleep(PAUSE[b])
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(alle, fh)


# ---------------------------------------------------------------- Auswertung
def kerzen(b, d) -> pd.Series:
    """Antwort -> Schluss je UTC-Anfangsstunde (Zeit aus dem Antwortfeld)."""
    if not d:
        return pd.Series(dtype=float, index=pd.DatetimeIndex([]))
    if b == "coinbase":   # [time, low, high, open, close, volume]
        s = pd.Series({pd.Timestamp(int(k[0]), unit="s"): float(k[4]) for k in d})
    else:
        s = pd.Series({pd.Timestamp(k["candle_date_time_utc"]): float(k["trade_price"]) for k in d})
    return s[~s.index.duplicated()].sort_index()


def fx_reihe(b) -> pd.Series:
    with open(os.path.join(ROH, "fx_%s.json" % b), encoding="utf-8") as fh:
        return kerzen(b, json.load(fh))


def binance(syms) -> dict:
    con = {f: sqlite3.connect("file:%s?mode=ro" % os.path.join(KOPIE, f).replace("\\", "/"), uri=True)
           for f in ("stundenkurse.db", "stundenkurse_alle.db")}
    mb = {r[0] for r in con["stundenkurse.db"].execute("SELECT DISTINCT symbol FROM stundenkurse")}
    out = {}
    for s in syms:
        c = con["stundenkurse.db" if s in mb else "stundenkurse_alle.db"]
        k = c.execute("SELECT stunde, close FROM stundenkurse WHERE symbol=? AND stunde >= '2025-11-15'", (s,)).fetchall()
        out[s] = pd.Series({pd.Timestamp(t): float(v) for t, v in k if v is not None and float(v) > 0}, dtype=float)
    for c_ in con.values():
        c_.close()
    return out


def auswerten(E, M):
    fx = {b: fx_reihe(b) for b in BOERSEN}
    for b in BOERSEN:
        p("  Wechselkurs %s: %d Stunden %s – %s, Median %.4g" % (b, len(fx[b]), fx[b].index.min(), fx[b].index.max(), fx[b].median()))
    bn = binance(sorted(set(E.symbol)))
    zeilen, gruende, nach_sig = [], {b: {} for b in BOERSEN}, {b: 0 for b in BOERSEN}
    for _, r in E.iterrows():
        sig = pd.Timestamp(r.signalstunde)
        z = {"symbol": r.symbol, "signalstunde": r.signalstunde, "stunde": r.stunde}
        devs = []
        for b in BOERSEN:
            if r.symbol not in M[b]:
                continue
            f = datei(b, r.symbol, sig)
            if not os.path.exists(f):
                g = "nicht geladen"
            else:
                with open(f, encoding="utf-8") as fh:
                    k = kerzen(b, json.load(fh))
                leer = len(k) == 0
                nach_sig[b] += int((k.index > sig).sum())
                fenster = pd.date_range(sig - pd.Timedelta(hours=VOR), sig, freq="h")
                k = k.reindex(fenster)
                q = (k / fx[b].reindex(fenster)) / bn[r.symbol].reindex(fenster)
                pb = np.log(q.where(q > 0))
                vor = pb.iloc[:-1].dropna()
                if leer:
                    g = "keine Kerzen (damals nicht gelistet)"
                elif not np.isfinite(pb.iloc[-1]):
                    g = "kein Handel/Kurs in der Signalstunde"
                elif len(vor) < MIN_VOR:
                    g = "zu wenig Vorstunden"
                elif abs(vor.median()) >= GRENZE:
                    g = "Ticker-Identität"
                else:
                    g = None
                    z[b + "_niveau"] = float(pb.iloc[-1])
                    z[b + "_median"] = float(vor.median())
                    z[b + "_dev"] = float(pb.iloc[-1] - vor.median())
                    z[b + "_n_vor"] = int(len(vor))
                    devs.append(z[b + "_dev"])
            if g:
                gruende[b][g] = gruende[b].get(g, 0) + 1
                z[b + "_grund"] = g
        z["x_a"] = float(np.mean(devs)) if devs else np.nan
        z["n_boersen"] = len(devs)
        zeilen.append(z)
    X = pd.DataFrame(zeilen)
    X.to_csv(AUS, sep=";", index=False)
    p("\nAuswertung je Börse (Einstiege)")
    for b in BOERSEN:
        n_ok = int(X[b + "_dev"].notna().sum()) if b + "_dev" in X else 0
        p("  %-8s gelistet %4d · gültig %4d · Ausschlüsse %s · Kerzen nach der Signalstunde in Antworten (verworfen): %d"
          % (b, int(E.symbol.isin(M[b]).sum()), n_ok, gruende[b], nach_sig[b]))
        if b + "_grund" in X:
            ti = X.loc[X[b + "_grund"] == "Ticker-Identität", "symbol"].value_counts()
            if len(ti):
                p("           Ticker-Identität verworfen:", dict(ti))
    Z = pd.read_csv(ZIEL, sep=";")[["symbol", "stunde", "tag", "ertrag_s"]]
    H = X.merge(Z, on=["symbol", "stunde"], how="left", validate="one_to_one")
    H = H[H.x_a.notna() & H.ertrag_s.notna()]
    H = H[H.groupby("tag").symbol.transform("size") >= 2]
    t = pd.to_datetime(H.tag)
    blk = int(((t - pd.Timestamp("2025-12-01")).dt.days // 15).nunique())
    p("\nx_A bekannt: %d Einstiege · Börsen je Einstieg %s" % (int(X.x_a.notna().sum()), dict(X.n_boersen.value_counts().sort_index())))
    p("Hauptmenge (x_A und ertrag_s bekannt, Tage mit ≥ 2): %d Einstiege · %d Tage · %d Assets · %d Blöcke (15 T)"
      % (len(H), H.tag.nunique(), H.symbol.nunique(), blk))
    v = X.x_a.dropna()
    p("Verteilung x_A (nur das Merkmal): P5 %+.4f · P25 %+.4f · Median %+.4f · P75 %+.4f · P95 %+.4f"
      % tuple(v.quantile([.05, .25, .5, .75, .95])))
    for b in BOERSEN:
        if b + "_niveau" in X:
            n = X[b + "_niveau"].dropna()
            p("  Niveau %-8s P5 %+.4f · Median %+.4f · P95 %+.4f" % ((b,) + tuple(n.quantile([.05, .5, .95]))))


def main():
    probe = int(sys.argv[sys.argv.index("--probe") + 1]) if "--probe" in sys.argv else 0
    E = pd.read_csv(MENGE, sep=";")
    p("W-II Ladung L-A · %s · Menge b %d Einstiege" % (time.strftime("%Y-%m-%d %H:%M"), len(E)))
    M = maerkte()
    p("Märkte heute: " + " · ".join("%s %d" % (b, len(M[b])) for b in BOERSEN))
    if "--nur-auswerten" not in sys.argv:
        os.makedirs(ROH, exist_ok=True)
        for b in BOERSEN:
            lade_fx(b)
        auftraege = {b: [(s, pd.Timestamp(g)) for s, g in zip(E.symbol, E.signalstunde) if s in M[b]] for b in BOERSEN}
        if probe:
            auftraege = {b: a[:probe] for b, a in auftraege.items()}
        stat = {b: {"vorhanden": 0, "geladen": 0, "fehler": 0} for b in BOERSEN}
        t0 = time.time()
        th = [threading.Thread(target=lade_boerse, args=(b, auftraege[b], stat)) for b in BOERSEN]
        [x.start() for x in th]
        [x.join() for x in th]
        p("Ladung %.0f s: %s" % (time.time() - t0, stat))
        if probe:
            E = E[E.apply(lambda r: any((r.symbol, pd.Timestamp(r.signalstunde)) in auftraege[b] for b in BOERSEN), axis=1)]
    auswerten(E, M)
    name = "w2_lade_preisabstand_probe.txt" if probe else "w2_lade_preisabstand.txt"
    with open(os.path.join(HIER, name), "w", encoding="utf-8") as fh:
        fh.write("\n".join(TXT) + "\n")


if __name__ == "__main__":
    main()

"""W-II Ladung L-B (E-185) — ORDERBUCH-SCHIEFLAGE auf den REGEL0-Einstiegen der Menge b.
Vorabfestlegung: Basisinfos/Vorabfestlegung_W2_Neue_Quelle_22_11.md §3 und §8. Freigabe Ladung: Nutzer 23.11. „Ja, L-B laden“.

Lädt NUR Tagesdateien des öffentlichen Binance-Archivs (data.binance.vision, futures/um/daily/bookDepth, ohne Schlüssel)
und rechnet das Merkmal x_B. Gibt KEINEN Ertrag aus und liest keine Zielgröße außer der Frage, ob ertrag_s vorhanden ist
(für die Zählung der Hauptmenge). Schreibt nur nach data/_w2/bookdepth/.

VORAB FESTGELEGT (§3)
  Quelle       Tagesdatei <PERP>-bookDepth-<Datum der Signalstunde>.zip, Terminmarkt-Buch auch für Spot-Einstiege
  Format       timestamp, percentage, depth, notional; Stufen ±1 … ±5, kumuliert. WEICHT ES AB -> Abbruch, Rückfrage
  je Aufnahme  I_k = (Kauf_k − Verkauf_k) / (Kauf_k + Verkauf_k) auf notional, k = 1 und 2 (Kauf = negative Stufe)
  Merkmal      x_B = Mittel über die gültigen Aufnahmen der Signalstunde [sig, sig + 1 h) von ½ (I_1 + I_2)
  gültig       Aufnahme: beide Seiten auf beiden Stufen > 0 · Einstieg: ≥ 30 gültige Aufnahmen

Zuordnung Asset -> Perpetual (USDT, contractType PERPETUAL, jeder Status): <SYM>USDT, sonst 1000<SYM>, 1000000<SYM>, 1M<SYM>.
Korrektur gegen die Voranalyse (vor jeder Ladung, 23.11.): Symbole der Menge b, die SELBST schon das Präfix tragen
(1000CAT, 1000000BOB …), sind dort nicht gezählt worden; sie sind dasselbe Asset und gehören dazu (2.290 statt 2.241).

    python w2_lade_orderbuch.py --probe 5       # 5 Dateien laden, Format prüfen, auswerten (Kurzprobe)
    python w2_lade_orderbuch.py                 # vollständig laden (überspringt Vorhandenes) und auswerten
    python w2_lade_orderbuch.py --nur-auswerten
"""
import io
import json
import os
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
HIER = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HIER))
MENGE = os.path.join(HIER, "g7_stufe3_menge_b.csv")
ZIEL = os.path.join(PROJ, "data", "_g7", "regel0", "stufe3_zielgroesse_b.csv")
AB = os.path.join(PROJ, "data", "_w2", "bookdepth")
AUS = os.path.join(AB, "x_b.csv")
FEHLT = os.path.join(AB, "nicht_im_archiv.json")
PERPS = os.path.join(AB, "perps_exchangeinfo.json")
URL = "https://data.binance.vision/data/futures/um/daily/bookDepth/{s}/{s}-bookDepth-{t}.zip"
STRAENGE = 4
PAUSE = 0.2 * STRAENGE   # je Strang; zusammen ≤ 5 Dateien/s
MIN_AUFN = 30
STUFEN = {-5, -4, -3, -2, -1, 1, 2, 3, 4, 5}
# E-186 (Nutzer 23.11. „1 Nur ±1/±2 lesen“): seit 2026-01-15 07:01 UTC führt das Archiv zusätzlich ±0,2. Zugelassen sind
# genau diese zwei Stufensätze; das Merkmal liest weiterhin NUR ±1 und ±2, die Stufe ±0,2 wird nie gelesen.
STUFEN_ZUGELASSEN = (STUFEN, STUFEN | {-0.2, 0.2})
SPALTEN = ["timestamp", "percentage", "depth", "notional"]
TXT = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    TXT.append(s)


class FormatAbweichung(SystemExit):
    pass


# ---------------------------------------------------------------- Zuordnung
def perps():
    """Alle USDT-Perpetuals laut exchangeInfo (jeder Status, also auch SETTLING = eingestellt). Einmal gesichert."""
    if not os.path.exists(PERPS):
        req = urllib.request.Request("https://fapi.binance.com/fapi/v1/exchangeInfo", headers={"User-Agent": "w2-ladung/1.0"})
        d = json.loads(urllib.request.urlopen(req, timeout=60).read())
        P = sorted(s["symbol"] for s in d["symbols"] if s["quoteAsset"] == "USDT" and s["contractType"] == "PERPETUAL")
        with open(PERPS, "w", encoding="utf-8") as fh:
            json.dump({"geholt": time.strftime("%Y-%m-%d %H:%M"), "perps": P}, fh)
    with open(PERPS, encoding="utf-8") as fh:
        return set(json.load(fh)["perps"])


def zuordnung(syms, P):
    out = {}
    for s in syms:
        c = [x + "USDT" for x in (s, "1000" + s, "1000000" + s, "1M" + s) if x + "USDT" in P]
        if len(c) > 1:
            raise SystemExit("Zuordnung mehrdeutig: %s -> %s" % (s, c))
        out[s] = c[0] if c else None
    return out


def datei(perp, tag):
    return os.path.join(AB, "%s-bookDepth-%s.zip" % (perp, tag))


# ---------------------------------------------------------------- Ladung
def lade(auftraege, fehlt, stat, pause):
    for i, (perp, tag) in enumerate(auftraege):
        f = datei(perp, tag)
        if os.path.exists(f):
            stat["vorhanden"] += 1
            continue
        if "%s %s" % (perp, tag) in fehlt:
            stat["nicht im Archiv"] += 1
            continue
        b, art = None, None
        for k in range(5):
            try:
                req = urllib.request.Request(URL.format(s=urllib.parse.quote(perp), t=tag), headers={"User-Agent": "w2-ladung/1.0"})
                with urllib.request.urlopen(req, timeout=90) as r:
                    b = r.read()
                break
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    art = 404
                    break
                art = e.code
                time.sleep(2.0 * (k + 1))
            except Exception as e:  # noqa
                art = str(e)[:60]
                time.sleep(2.0 * (k + 1))
        if b is not None:
            try:
                z = zipfile.ZipFile(io.BytesIO(b))
                if z.testzip() is not None:
                    raise ValueError("defekt")
            except Exception:  # noqa
                b, art = None, "zip defekt"
        if b is not None:
            with open(f + ".tmp", "wb") as fh:
                fh.write(b)
            os.replace(f + ".tmp", f)
            stat["geladen"] += 1
        elif art == 404:
            fehlt.add("%s %s" % (perp, tag))
            stat["nicht im Archiv"] += 1
        else:
            stat["fehler"] += 1
            stat.setdefault("fehlerarten", {}).setdefault(str(art), 0)
            stat["fehlerarten"][str(art)] += 1
        if (i + 1) % 100 == 0:
            p("  … Strang %d von %d · %s" % (i + 1, len(auftraege), {k: v for k, v in stat.items() if k != "fehlerarten"}))
        time.sleep(pause)


# ---------------------------------------------------------------- Format und Merkmal
def lies(f, tag):
    with zipfile.ZipFile(f) as z:
        namen = z.namelist()
        if len(namen) != 1:
            raise FormatAbweichung("Format: %s enthält %d Dateien" % (os.path.basename(f), len(namen)))
        D = pd.read_csv(z.open(namen[0]))
    return D


def formatpruefung(D, f, tag, fp):
    """Bricht ab, wenn das Format nicht dem vorab festgelegten entspricht. Zählt in fp mit."""
    name = os.path.basename(f)
    if list(D.columns) != SPALTEN:
        raise FormatAbweichung("Format: %s Spalten %s statt %s" % (name, list(D.columns), SPALTEN))
    st = set(D.percentage.unique())
    if st not in STUFEN_ZUGELASSEN:
        raise FormatAbweichung("Format: %s Stufen %s — weder ±1 … ±5 noch ±0,2 + ±1 … ±5" % (name, sorted(st)))
    fp["mit_02"] += int(0.2 in st)
    ts = pd.to_datetime(D.timestamp)
    if ts.dt.strftime("%Y-%m-%d").ne(tag).any():
        fp["fremdes_datum_zeilen"] += int(ts.dt.strftime("%Y-%m-%d").ne(tag).sum())
    # kumuliert: je Aufnahme und Seite steigt die Tiefe mit dem Abstand vom Kurs
    W = D.pivot_table(index="timestamp", columns="percentage", values="depth", aggfunc="first")[sorted(STUFEN)]
    voll = W.notna().all(axis=1)
    W = W[voll]
    kauf = W[[-1, -2, -3, -4, -5]].to_numpy()
    verk = W[[1, 2, 3, 4, 5]].to_numpy()
    mono = (np.diff(kauf, axis=1) >= 0).all(axis=1) & (np.diff(verk, axis=1) >= 0).all(axis=1)
    fp["aufnahmen"] += len(W)
    fp["unvollstaendig"] += int((~voll).sum())
    fp["nicht_kumuliert"] += int((~mono).sum())
    fp["dateien"] += 1
    fp["takt_s"].append(float(pd.to_datetime(pd.Series(W.index)).diff().dt.total_seconds().median()))


def merkmal(D, sig):
    ts = pd.to_datetime(D.timestamp)
    H = D[(ts >= sig) & (ts < sig + pd.Timedelta(hours=1))]
    N = H.pivot_table(index="timestamp", columns="percentage", values="notional", aggfunc="first")
    n_roh = len(N)
    for k in (-2, -1, 1, 2):
        if k not in N:
            N[k] = np.nan
    ok = (N[[-2, -1, 1, 2]] > 0).all(axis=1)
    N = N[ok]
    i1 = (N[-1] - N[1]) / (N[-1] + N[1])
    i2 = (N[-2] - N[2]) / (N[-2] + N[2])
    return {"n_aufn_roh": n_roh, "n_aufn": int(len(N)),
            "x_b": float((0.5 * (i1 + i2)).mean()) if len(N) else np.nan,
            "i1": float(i1.mean()) if len(N) else np.nan, "i2": float(i2.mean()) if len(N) else np.nan,
            "tiefe2_usdt": float((N[-2] + N[2]).mean()) if len(N) else np.nan,
            "ts_min": str(H.timestamp.min()) if len(H) else "", "ts_max": str(H.timestamp.max()) if len(H) else ""}


def auswerten(E, Z):
    fehlt = set(json.load(open(FEHLT, encoding="utf-8"))) if os.path.exists(FEHLT) else set()
    fp = {"mit_02": 0, "dateien": 0, "aufnahmen": 0, "unvollstaendig": 0, "nicht_kumuliert": 0, "fremdes_datum_zeilen": 0, "takt_s": []}
    zeilen, gruende = [], {}
    for _, r in E.iterrows():
        sig = pd.Timestamp(r.signalstunde)
        tag = sig.strftime("%Y-%m-%d")
        z = {"symbol": r.symbol, "signalstunde": r.signalstunde, "stunde": r.stunde, "zusatz": r.zusatz, "perp": Z[r.symbol]}
        g = None
        if Z[r.symbol] is None:
            g = "kein Perpetual"
        else:
            f = datei(Z[r.symbol], tag)
            if not os.path.exists(f):
                g = "nicht im Archiv" if "%s %s" % (Z[r.symbol], tag) in fehlt else "nicht geladen"
            else:
                D = lies(f, tag)
                formatpruefung(D, f, tag, fp)
                z.update(merkmal(D, sig))
                if z["n_aufn"] < MIN_AUFN:
                    g = "< 30 gültige Aufnahmen"
                    z["x_b_roh"], z["x_b"] = z["x_b"], np.nan
        if g:
            gruende[g] = gruende.get(g, 0) + 1
            z["grund"] = g
            z.setdefault("x_b", np.nan)
        zeilen.append(z)
    X = pd.DataFrame(zeilen)
    X.to_csv(AUS, sep=";", index=False)
    takt = np.array(fp.pop("takt_s"))
    p("\nFormatprüfung: %d Dateien (davon mit Zusatzstufe ±0,2, nicht gelesen: %d) · %d vollständige Aufnahmen · unvollständig %d · NICHT kumuliert %d · Zeilen mit fremdem Datum %d · "
      "Takt Median %.0f s (P5 %.0f, P95 %.0f)" % (fp["dateien"], fp["mit_02"], fp["aufnahmen"], fp["unvollstaendig"], fp["nicht_kumuliert"],
                                                 fp["fremdes_datum_zeilen"], *np.percentile(takt, [50, 5, 95])) if len(takt) else "")
    if fp["aufnahmen"] and fp["nicht_kumuliert"] / fp["aufnahmen"] > 0.001:
        raise FormatAbweichung("Format: %.2f %% der Aufnahmen nicht kumuliert — Rückfrage" % (100 * fp["nicht_kumuliert"] / fp["aufnahmen"]))
    p("\nEinstiege %d · mit Perpetual %d · Ausschlüsse %s" % (len(X), int(X.perp.notna().sum()), gruende))
    if "n_aufn" in X:
        a = X.n_aufn.dropna()
        p("Aufnahmen in der Signalstunde (gültig): P5 %.0f · Median %.0f · P95 %.0f" % tuple(a.quantile([.05, .5, .95])))
        p("Zeitstempel im Fenster: frühester Abstand zur Signalstunde min %s, spätester max %s" % (
            (pd.to_datetime(X.ts_min.replace("", np.nan)) - pd.to_datetime(X.signalstunde)).min(),
            (pd.to_datetime(X.ts_max.replace("", np.nan)) - pd.to_datetime(X.signalstunde)).max()))
    T = pd.read_csv(ZIEL, sep=";")[["symbol", "stunde", "tag", "ertrag_s"]]
    H = X.merge(T, on=["symbol", "stunde"], how="left", validate="one_to_one")
    H = H[H.x_b.notna() & H.ertrag_s.notna()]
    H = H[H.groupby("tag").symbol.transform("size") >= 2]
    t = pd.to_datetime(H.tag)
    blk = int(((t - pd.Timestamp("2025-12-01")).dt.days // 15).nunique())
    p("\nx_B bekannt: %d Einstiege (Spot %d · Terminmarkt %d)" % (int(X.x_b.notna().sum()), int((X.x_b.notna() & (X.zusatz == 0)).sum()),
                                                                int((X.x_b.notna() & (X.zusatz == 1)).sum())))
    p("Hauptmenge (x_B und ertrag_s bekannt, Tage mit ≥ 2): %d Einstiege · %d Tage · %d Assets · %d Blöcke (15 T)"
      % (len(H), H.tag.nunique(), H.symbol.nunique(), blk))
    v = X.x_b.dropna()
    if len(v):
        p("Verteilung x_B (nur das Merkmal): P5 %+.4f · P25 %+.4f · Median %+.4f · P75 %+.4f · P95 %+.4f" % tuple(v.quantile([.05, .25, .5, .75, .95])))
        p("  I_1 allein: P5 %+.4f · Median %+.4f · P95 %+.4f · I_2 allein: P5 %+.4f · Median %+.4f · P95 %+.4f · Korrelation I_1/I_2 %.3f"
          % (*X.i1[X.x_b.notna()].quantile([.05, .5, .95]), *X.i2[X.x_b.notna()].quantile([.05, .5, .95]),
             X.loc[X.x_b.notna(), ["i1", "i2"]].corr().iloc[0, 1]))


def main():
    probe = int(sys.argv[sys.argv.index("--probe") + 1]) if "--probe" in sys.argv else 0
    os.makedirs(AB, exist_ok=True)
    E = pd.read_csv(MENGE, sep=";")
    p("W-II Ladung L-B · %s · Menge b %d Einstiege" % (time.strftime("%Y-%m-%d %H:%M"), len(E)))
    P = perps()
    Z = zuordnung(sorted(set(E.symbol)), P)
    p("Perpetuals (exchangeInfo, jeder Status): %d · Assets mit Perpetual %d von %d · mit Präfix %s"
      % (len(P), sum(v is not None for v in Z.values()), len(Z), {k: v for k, v in Z.items() if v and v != k + "USDT"}))
    if "--nur-auswerten" not in sys.argv:
        auftraege = [(Z[s], pd.Timestamp(g).strftime("%Y-%m-%d")) for s, g in zip(E.symbol, E.signalstunde) if Z[s]]
        if len(set(auftraege)) != len(auftraege):
            raise SystemExit("Symbol-Tage nicht eindeutig")
        if probe:
            auftraege = auftraege[:probe]
        fehlt = set(json.load(open(FEHLT, encoding="utf-8"))) if os.path.exists(FEHLT) else set()
        t0 = time.time()
        stats = [{"vorhanden": 0, "geladen": 0, "nicht im Archiv": 0, "fehler": 0} for _ in range(STRAENGE)]
        th = [threading.Thread(target=lade, args=(auftraege[k::STRAENGE], fehlt, stats[k], PAUSE)) for k in range(STRAENGE)]
        [x.start() for x in th]
        [x.join() for x in th]
        with open(FEHLT, "w", encoding="utf-8") as fh:
            json.dump(sorted(fehlt), fh)
        stat = {k: sum(st[k] for st in stats) for k in ("vorhanden", "geladen", "nicht im Archiv", "fehler")}
        for st in stats:
            for a, n in st.get("fehlerarten", {}).items():
                stat.setdefault("fehlerarten", {}).setdefault(a, 0)
                stat["fehlerarten"][a] += n
        mb = sum(os.path.getsize(datei(a, t)) for a, t in auftraege if os.path.exists(datei(a, t))) / 1e6
        p("Ladung %.0f s · %d Aufträge · %s · auf der Platte %.0f MB" % (time.time() - t0, len(auftraege), stat, mb))
        if probe:
            sel = set(auftraege)
            E = E[[(Z[s], pd.Timestamp(g).strftime("%Y-%m-%d")) in sel for s, g in zip(E.symbol, E.signalstunde)]]
    try:
        auswerten(E, Z)
    finally:
        name = "w2_lade_orderbuch_probe.txt" if probe else "w2_lade_orderbuch.txt"
        with open(os.path.join(HIER, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(TXT) + "\n")
        with open(os.path.join(AB, "lauf.txt"), "a", encoding="utf-8") as fh:
            fh.write("\n".join(TXT) + "\n\n")


if __name__ == "__main__":
    main()

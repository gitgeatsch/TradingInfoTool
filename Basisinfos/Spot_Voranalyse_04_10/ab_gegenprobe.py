"""Gegenprobe zur Aufteilung (Vorabfestlegung_Aufteilung_BTC_Alts_19_11.md §6.3). NUR LESEND. Eigener Rechenweg:

    python Basisinfos/Spot_Voranalyse_04_10/ab_gegenprobe.py --kohorte     # Kohorte an drei Monatsersten neu gerechnet (kein Ergebnis)
    python Basisinfos/Spot_Voranalyse_04_10/ab_gegenprobe.py --trocken     # Entscheidung B/C auf Zufallskursen nachrechnen
    python Basisinfos/Spot_Voranalyse_04_10/ab_gegenprobe.py --messung     # NUR nach der Messung: Mischungen und Entscheidung nachrechnen

Messung: T2, Bestand, jährlicher Ausgleich, w = 40 %, 70 % und dein w; Vermögen als PRODUKT über die Ausgleichsabschnitte
(je Abschnitt Wert = V0 · (w · B_t/B_0 + (1 − w) · Σ g_i · P_i,t/P_i,0), Reihenende = letzter Kurs vorwärts) — statt der Tagesschleife
mit Stückzahlen in ab_aufteilung.simuliere. Verglichen: Endvermögen ÷ BTC und größter Rückgang je Start.
"""
import argparse
import json
import os
import sqlite3
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ab_geruest as G  # noqa: E402


def kohorte_neu(m):
    """Eigene Rangbildung je Monatserstem aus der Rohtabelle (ohne ab_geruest.kohorte)."""
    X = G.lade()
    c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
    d = pd.read_sql("SELECT symbol, date, close*volume AS u FROM price_history_ohlc WHERE assetklasse='krypto' AND currency='USD' "
                    "AND close > 0 AND date >= ? AND date < ?", c, params=(str((m - pd.DateOffset(months=2) - pd.Timedelta(days=91)).date()),
                                                                           str(m.date())), parse_dates=["date"])
    c.close()
    alts = set(X["alts"])

    def rang(mm):
        a, b = mm - pd.Timedelta(days=90), mm - pd.Timedelta(days=1)
        x = d[(d.date >= a) & (d.date <= b) & d.symbol.isin(alts)]
        n = x.groupby("symbol").u.count()
        mu = x.groupby("symbol").u.sum() / 90 * 90 / n.clip(lower=1)      # Mittel über vorhandene Tage (min_periods 30)
        mu = mu[n >= 30]
        lebt = [s for s in mu.index if pd.notna(X["Kc"].at[mm, s])]
        return mu[lebt].rank(ascending=False)

    r0, r1, r2 = rang(m), rang(m - pd.DateOffset(months=1)), rang(m - pd.DateOffset(months=2))
    erst = X["Kc"].apply(lambda x: x.first_valid_index())
    return {s for s, x in r0.items() if x <= 30 and r1.get(s, 999) <= 30 and r2.get(s, 999) <= 30 and (m - erst[s]).days >= 730}


def pruefe_kohorte():
    X = G.lade()
    k = X["kohorte"]
    for m in (pd.Timestamp("2021-01-01"), pd.Timestamp("2023-07-01"), pd.Timestamp("2025-03-01")):
        neu = kohorte_neu(m)
        alt = {s for s, e in k.items() if e == m}
        erfuellt_vorher = {s for s in neu if s in k.index and k[s] < m}
        print("  %s: H-Regel erfüllt (neu gerechnet) %d · davon schon früher eingetreten %d · Eintritte laut Werkzeug %d · "
              "Eintritt fehlt im Werkzeug: %s · Werkzeug ohne Regel: %s"
              % (m.date(), len(neu), len(erfuellt_vorher), len(alt), sorted(neu - set(k.index)) or "keiner",
                 sorted(alt - neu) or "keiner"))


def segment_wert(P, w, start, ende, glieder_fn):
    idx = pd.date_range(start, ende)
    V = pd.Series(np.nan, index=idx)
    v0 = 1.0
    grenzen = list(range(0, len(idx), 365)) + [len(idx) - 1]
    for a, b in zip(grenzen[:-1], grenzen[1:]):
        s, e = idx[a], idx[b]
        g = glieder_fn(s)
        tage = idx[a:b + 1]
        B = P["BTC"].reindex(tage)
        alt = pd.Series(0.0, index=tage)
        lebend = {k: v for k, v in g.items() if pd.notna(P.at[s, k])}
        tot = sum(lebend.values())
        for k, v in lebend.items():
            alt += v / tot * P[k].reindex(tage).ffill() / P.at[s, k]
        seg = v0 * (w * B / B.iloc[0] + (1 - w) * alt) if tot > 0 else v0 * B / B.iloc[0]
        V.loc[tage] = seg.values
        v0 = float(seg.iloc[-1])
    return V


def pruefe_messung():
    import ab_aufteilung as A
    P, teile, w_dein, _echt = A.daten_messung()
    fn, beginn = teile["T2 Kohorte grosse Altcoins"]
    for w in (0.4, 0.7, round(w_dein, 4)):
        abw_q, abw_r = [], []
        for st in A.starts_bc(beginn):
            Vg = segment_wert(P, w, st, G.ENDE, fn)
            Vb = segment_wert(P, 1.0, st, G.ENDE, fn)
            Vw, _ = A.simuliere(P, fn, [1.0, w], st, G.ENDE, "bestand", "jaehrlich")
            abw_q.append(abs(Vg.iloc[-1] / Vb.iloc[-1] - Vw[w].iloc[-1] / Vw[1.0].iloc[-1]))
            abw_r.append(abs(A.rueckgang(Vg) - A.rueckgang(Vw[w])))
        print("  w %.1f %%: größte Abweichung Endvermögen ÷ BTC %.2e · Rückgang %.2e Pp über %d Starts"
              % (100 * w, max(abw_q), 100 * max(abw_r), len(abw_q)))


# ==================================================================== Erweiterung 19.11. (Prüfer): T1-Stellvertreter, Absturzfenster,
# Entscheidung B/C — mit EIGENEN Gewichtsfunktionen, eigenem Rückgang, eigener Absturz- und Entscheidungslogik.
def eigene_gewichte(P):
    X = G.lade()
    koh = X["kohorte"]
    best = json.load(open(os.path.join("data", "_aufteilung", "bestand.json"), encoding="utf-8"))
    kz = [r for r in best["zeilen"] if r["klasse"] == "krypto"]
    alt = {r["symbol"]: r["wert_eur"] for r in kz if r["symbol"] != "BTC"}
    summe = sum(alt.values())
    alt = {s: v / summe for s, v in alt.items()}
    w_dein = round(sum(r["wert_eur"] for r in kz if r["symbol"] == "BTC") / sum(r["wert_eur"] for r in kz), 4)

    def da(s, t):
        return s in P.columns and pd.notna(P.at[t, s])

    def t2e(t):
        m = [s for s in koh.index if koh[s] <= t and da(s, t)]
        return {s: 1.0 / len(m) for s in m}

    def t1e(t):
        g = {s: v for s, v in alt.items() if da(s, t)}
        fehlt = 1.0 - sum(g.values())
        for s, v in t2e(t).items():
            g[s] = g.get(s, 0.0) + fehlt * v
        return g

    return t1e, t2e, w_dein


def segment_wert_schnell(P, w, start, ende, fn):
    idx = pd.date_range(start, ende)
    teile, v0 = [], 1.0
    grenzen = list(range(0, len(idx), 365)) + [len(idx) - 1]
    for a, b in zip(grenzen[:-1], grenzen[1:]):
        s = idx[a]
        tage = idx[a:b + 1] if b == len(idx) - 1 else idx[a:b + 1]
        g = {k: v for k, v in fn(s).items() if pd.notna(P.at[s, k])}
        tot = sum(g.values())
        B = P["BTC"].reindex(tage).values / P.at[s, "BTC"]
        if tot > 0:
            M = P[list(g)].reindex(tage).ffill().values / P.loc[s, list(g)].values
            alt = M @ (np.array(list(g.values())) / tot)
            seg = v0 * (w * B + (1 - w) * alt)
        else:
            seg = v0 * B
        teile.append(seg if not teile else seg[1:])
        v0 = float(seg[-1])
    return pd.Series(np.concatenate(teile), index=idx)


def eigener_rueckgang(x):
    hoch, rg = x[0], 0.0
    for v in x:
        hoch = max(hoch, v)
        rg = min(rg, v / hoch - 1)
    return rg


def entscheide(P, fn, beginn, W, btc_ph, starts):
    """-> (kleinstes w nach C, erfüllt für dein w) mit eigener Logik."""
    rg = {w: [] for w in W}
    ab = {}
    for st in starts:
        for w in W:
            v = segment_wert_schnell(P, w, st, G.ENDE, fn)
            rg[w].append(eigener_rueckgang(v.values))
            for h, t, _d, _b in btc_ph:
                if h >= st and h <= v.index[-1]:
                    ab.setdefault((h, t), {}).setdefault(w, []).append(eigener_rueckgang(v.loc[h:min(t, v.index[-1])].values))

    def ok(w):
        if np.median(rg[w]) < np.median(rg[1.0]) - 0.05:
            return False
        return all(np.median(d[w]) >= np.median(d[1.0]) - 0.05 for d in ab.values())

    raster = [i / 100 for i in range(101)]        # 1 %-Schritte wie das Werkzeug (eigene Schleife)
    k = None
    for w in sorted(raster, reverse=True):
        if ok(w):
            k = w
        else:
            break
    return k, ok(W[-1])


def pruefe_entscheidung(trocken):
    import contextlib
    import io
    import ab_aufteilung as A
    P, teile, _w, _e = A.daten_messung()
    if trocken:
        P = A.synth(P, trocken)
        with contextlib.redirect_stdout(io.StringIO()):
            erg = A.messung(trocken=trocken)
        btc_ph = G.zickzack(P["BTC"].dropna())
        print("TROCKEN (Zufallskurse %s, kein Ergebnis):" % trocken)
    else:
        erg = pd.read_pickle(os.path.join("data", "_aufteilung", "messung_ergebnis.pkl"))
        btc_ph = G.zickzack(G.lade()["btc_eur"])
    t1e, t2e, wd = eigene_gewichte(P)
    W = [i / 100 for i in range(101)] + [wd]
    for name, fn_eigen in (("T1 dein Alt-Teil (Stellvertreter T2)", t1e), ("T2 Kohorte grosse Altcoins", t2e)):
        fn_tool, beginn = teile[name]
        diff_g = max(max(abs(fn_tool(t).get(s, 0) - fn_eigen(t).get(s, 0)) for s in set(fn_tool(t)) | set(fn_eigen(t)))
                     for t in pd.date_range(beginn, G.ENDE, freq="37D"))
        k, okd = entscheide(P, fn_eigen, beginn, W, btc_ph, A.starts_bc(beginn))
        kt, okt = erg[name]["C"]["kleinst"], erg[name]["B"]["erfuellt"]
        gleich_c = (k is None and kt is None) or (k is not None and kt is not None and abs(k - kt) < 1e-9)
        print("  %s: Gewichte eigen gegen Werkzeug max. Abweichung %.1e · C eigen %s / Werkzeug %s · B eigen %s / Werkzeug %s → %s"
              % (name[:2], diff_g, k, kt, okd, okt, "GLEICH" if (gleich_c and okd == okt and diff_g < 1e-9) else "⚠️ ABWEICHUNG"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--kohorte", action="store_true")
    ap.add_argument("--messung", action="store_true")
    ap.add_argument("--trocken", action="store_true")
    a = ap.parse_args()
    if a.kohorte:
        pruefe_kohorte()
    if a.trocken:
        pruefe_entscheidung(trocken=True)
        pruefe_entscheidung(trocken="scharf")
    if a.messung:
        pruefe_messung()
        pruefe_entscheidung(trocken=False)

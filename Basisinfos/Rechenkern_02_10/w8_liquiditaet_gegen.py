"""ZWEITER WEG zu w8_liquiditaet.py — unabhängig gerechnet (eigene SQL-Abfragen, keine gemeinsame Funktion außer dem Einlesen der CSV).
  1. Liquidität je Einstieg per SQL: 24 Zeilen von stunde−23 h bis stunde, Anzahl = 24 Pflicht, SUM(COALESCE(volumen,0)·close)
  2. Markt je Einstieg aus der Datei, aus der die Kurse kommen (stundenkurse.db -> spot, sonst _quelle.markt)
  3. ertrag_s für die Hauptmenge neu aus den Kursen (Schluss +24 h, σ 60 Tageslog-Erträge vor dem Einstiegstag) gegen die B5-Datei
  4. Hauptmenge (Zeilen) gleich?
  5. S per Tagesschleife mit scipy.stats.rankdata auf einem PLATZHALTER (ohne --messung) bzw. der Liquidität (nur mit --messung)
    python w8_liquiditaet_gegen.py [--messung]
"""
import math
import os
import sqlite3
import sys
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
from scipy.stats import rankdata

HIER = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HIER))
K = os.path.join(PROJ, "data", "_g7", "kurse")
SPUR = os.path.join(PROJ, "data", "_g7", "regel0", "w8_liquiditaet_einstiege.csv")
OUT = []


def p(s):
    print(s, flush=True); OUT.append(s)


def main():
    c_mb = sqlite3.connect("file:%s?mode=ro" % os.path.join(K, "stundenkurse.db").replace("\\", "/"), uri=True)
    c_al = sqlite3.connect("file:%s?mode=ro" % os.path.join(K, "stundenkurse_alle.db").replace("\\", "/"), uri=True)
    E = pd.read_csv(os.path.join(HIER, "g7_stufe3_menge_b.csv"), sep=";")
    liq, markt = [], []
    for sym, st in zip(E.symbol, E.stunde):
        hat = c_mb.execute("SELECT 1 FROM stundenkurse WHERE symbol=? LIMIT 1", (sym,)).fetchone()
        c = c_mb if hat else c_al
        markt.append("spot" if hat else (c_al.execute("SELECT markt FROM _quelle WHERE symbol=?", (sym,)).fetchone() or ["?"])[0])
        t = datetime.strptime(st, "%Y-%m-%d %H:%M")
        von = (t - timedelta(hours=23)).strftime("%Y-%m-%d %H:%M")
        n, s = c.execute("SELECT COUNT(*), SUM(COALESCE(volumen,0)*close) FROM stundenkurse WHERE symbol=? AND stunde BETWEEN ? AND ?",
                         (sym, von, st)).fetchone()
        liq.append(s if n == 24 else np.nan)
    E["L2"] = liq; E["markt2"] = markt
    S = pd.read_csv(SPUR, sep=";")
    m = S.merge(E, on=["symbol", "stunde"], suffixes=("", "_g"))
    p("1  Liquidität Hauptmenge: %d Zeilen · größte relative Abweichung %.1e · Markt gleich %s" % (
        len(m), float(np.max(np.abs(m.L / m.L2 - 1))), bool((m.markt == m.markt2).all())))
    H2 = E[(E.markt2 == "spot") & (E.L2 > 0)].copy()
    Z = pd.read_csv(os.path.join(PROJ, "data", "_g7", "regel0", "stufe3_zielgroesse_b.csv"), sep=";")
    H2 = H2.merge(Z[["symbol", "stunde", "tag", "ertrag_s"]], on=["symbol", "stunde"])
    H2 = H2[H2.ertrag_s.notna()]
    H2 = H2[H2.groupby("tag").symbol.transform("size") >= 2]
    p("4  Hauptmenge gleich: %s (%d gegen %d)" % (set(zip(H2.symbol, H2.stunde)) == set(zip(S.symbol, S.stunde)), len(H2), len(S)))
    # 3 ertrag_s neu
    ab = []
    for sym, g in S.groupby("symbol"):
        c = c_mb if c_mb.execute("SELECT 1 FROM stundenkurse WHERE symbol=? LIMIT 1", (sym,)).fetchone() else c_al
        rows = dict(c.execute("SELECT stunde, close FROM stundenkurse WHERE symbol=? AND stunde >= '2025-08-01'", (sym,)).fetchall())
        tage = {}
        for st_, cl in sorted(rows.items()):
            tage[st_[:10]] = cl                                    # letzter Schluss je Kalendertag
        tl = sorted(tage)
        for st, es in zip(g.stunde, g.ertrag_s):
            t = datetime.strptime(st, "%Y-%m-%d %H:%M")
            p0, p24 = rows.get(st), rows.get((t + timedelta(hours=24)).strftime("%Y-%m-%d %H:%M"))
            vor = [d for d in tl if d < st[:10]]
            # σ: 60 Tageslog-Erträge bis zum Vortag, Tage lückenlos im Kalender wie resample("D")
            kal = pd.date_range(tl[0], st[:10], freq="D")[:-1]
            werte = [tage.get(d.strftime("%Y-%m-%d"), np.nan) for d in kal]
            lr = np.diff(np.log(np.array(werte, float)))[-60:]
            sig = float(np.std(lr, ddof=1)) if len(lr) == 60 and np.all(np.isfinite(lr)) else np.nan
            neu = math.log(p24 / p0) / sig if (p0 and p24 and sig) else np.nan
            ab.append(abs(neu - es) if np.isfinite(neu) else np.inf)
            _ = vor
    ab = np.array(ab)
    p("3  ertrag_s neu aus den Kursen: %d Zeilen · gleich (< 1e-9) %d · größte Abweichung %.1e" % (len(ab), int((ab < 1e-9).sum()), float(ab.max())))
    # 5 S per Schleife
    mess = "--messung" in sys.argv
    if mess and not os.path.exists(os.path.join(PROJ, "data", "_g7", "regel0", "w8_liquiditaet_MESSUNG_GELAUFEN.txt")):
        sys.exit("--messung erst NACH der Messung des Hauptwerkzeugs")
    x = np.log(S.L.to_numpy()) if mess else np.random.default_rng(7).normal(size=len(S))
    num = den = 0.0
    for _t, ix in S.groupby("tag").indices.items():
        n = len(ix); q = (rankdata(-x[ix]) - 1) / (n - 1) - 0.5
        e = S.ertrag_s.to_numpy()[ix]; e = e - e.mean()
        num += (q * e).sum(); den += (q * q).sum()
    p("5  S per Tagesschleife (%s): %+.6f" % ("LIQUIDITÄT" if mess else "Platzhalter Startwert 7", num / den))
    if not mess:
        sys.path.insert(0, HIER)
        import w8_liquiditaet as W
        A = W.Anlage(S.sort_values(["tag", "symbol"]).reset_index(drop=True))
        p("   Hauptwerkzeug auf demselben Platzhalter: %+.6f" % A.S(x, S.ertrag_s.to_numpy())[0])
    with open(os.path.join(HIER, "w8_liquiditaet_gegen%s.txt" % ("_messung" if mess else "")), "w", encoding="utf-8") as f_:
        f_.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()

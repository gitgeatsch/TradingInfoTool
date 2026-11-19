"""Eigene Positivkontrolle E-126 (unabhängig vom Prüferskript): Orakel draußen von Hoch- bis Tiefmonat jeder bestätigten Phase,
verzögert um L Monate an beiden Enden; Rang gegen die E-126-Nullwelt. Nur lesend."""
import sys
sys.path.insert(0, r"D:\CLAUDE_Projects\SoftwareProjekte\TradingInfoTool\Basisinfos\Spot_Voranalyse_04_10")
sys.stdout.reconfigure(encoding="utf-8")
import pandas as pd
import ma_messung as M

px = M.in_eur(M.kurse("btc"))
Z = M.zustand_r2(px)
ph = [(h, t) for h, t, ok in M.phasen(px) if ok]
for L in (0, 1, 2, 3, 4):
    o = pd.Series(True, index=Z.index)
    for h, t in ph:
        a = (h + pd.offsets.MonthEnd(0)) + pd.offsets.MonthEnd(L) - pd.offsets.MonthEnd(1)   # Entscheidung am Monatsende vor dem Hochmonat + L
        b = (t + pd.offsets.MonthEnd(0)) + pd.offsets.MonthEnd(L) - pd.offsets.MonthEnd(1)
        o[(o.index >= a) & (o.index < b)] = False
    zeile = []
    for teil, (s, e) in M.TEILE.items():
        nw = M.nullwelt(px, o, s, e)
        k = M.kennzahlen(px, o.loc[pd.Timestamp(s) - pd.Timedelta(days=1):pd.Timestamp(e) - pd.Timedelta(days=1)], s, e)
        zeile.append("%s Rang Rückgang %.2f / Endverm. %.2f (E/H %.2f, draußen %.0f %%)" % (teil, nw["rang_rg"], nw["rang_end"], k["end_halten"], 100 * k["draussen"]))
    print("Orakel L=%d: " % L + " · ".join(zeile))

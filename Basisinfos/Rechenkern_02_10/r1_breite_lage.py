# -*- coding: utf-8 -*-
"""r1_breite_lage - Auskunft: breites Anschlagen (BTC/ETH/SOL, 24 h) je Lage. NACH dem Blick, rund 160 Ereignisse: Hinweise, kein Filter wird gewaehlt."""
import numpy as np, pandas as pd
import r1_breite as B
from r1_diagnose import lage, RASTER, spanne

y = B.ziel(24)["Kern BTC/ETH/SOL"]; d0 = y - pd.Series(y).groupby(B.jahr).transform("mean").to_numpy(); L = lage().reindex(RASTER.normalize()).reset_index(drop=True)
kern = B.C[:, [B.J[x] for x in ("BTC", "ETH", "SOL")]]; btc = pd.Series(B.C[:, B.J["BTC"]]).ffill(); unter = (btc < btc.rolling(4800).mean()).to_numpy()
def pfad(e, gr):                                              # schlechtester Stand binnen 24 h (Schlusskurse), Anteil unter gr
    return np.mean([np.nanmin(np.nanmean(kern[t + 1:t + 25] / kern[t] - 1, 1)) < gr for t in e])
F = {"Nasdaq": "S3.yfinance.^NDX", "VIX": "S3.yfinance.^VIX", "Dollar": "S4.yfinance.DX-Y.NYB", "Fed-Ton": "S2.gdelt_ton.fed", "Konflikt-Ton": "S7.gdelt_ton.konflikt", "Krypto-Ton": "S1.gdelt_ton.krypto", "Funding BTC": "S1.funding.BTC", "Coinbase-Praemie": "S1.coinbase_praemie.BTC"}
for nm, f in (("Referenz", B.D / "_g7/regel0/a_referenz_nachgerechnet.csv"), ("ab 2019", B.D / "_hist/einstiege_R1_2019-06.csv")):
    e = B.ereignisse(B.lies(f), 21); e = e[np.isfinite(d0[e]) & (B.jahr[e] >= 2024)]
    print(f"\n{nm}: {len(e)} Ereignisse; je Monat {len(e)/32:.1f}; schlechtester Stand unter -3 %: {pfad(e,-.03)*100:.0f} %, unter -5 %: {pfad(e,-.05)*100:.0f} %")
    for a, w in [("BTC unter 200-Tage-Linie", unter[e]), ("BTC ueber 200-Tage-Linie", ~unter[e])] + [(f"{k} {n}", (L[c].to_numpy()[e] < 50) if n == "tief" else (L[c].to_numpy()[e] >= 50)) for k, c in F.items() for n in ("tief", "hoch")]:
        q = e[w]; a_, b_ = spanne(d0[q], B.tag[q]); print(f"  {a:28s} n {len(q):3d}  gegen Durchschnitt {d0[q].mean()*100:+.2f}% [{a_*100:+.2f};{b_*100:+.2f}]  im Plus {np.mean(y[q]>0)*100:.0f}%")

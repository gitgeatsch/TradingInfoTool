"""g1 Grossatlas - Stand je Markt am Datenende (bis 30.11.2026): Trend, Schwankung, Stimmen, Staerke. Anschauung, kein Signal."""
import os, sys, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, g1_regelvorrat as V, g1_stimmen as H
P = pd.read_pickle("data/_g1/panel.pkl"); R = {x[0]: x[4] for x in pd.read_pickle("data/_g1/vorwaerts.pkl") if not x[1]}
for kl, ns in V.KL.items():
    M = [V.markt(n) for n in ns]; c = H.auswahl(M)
    for m in M:
        n = m["n"]; a = H.anwenden(m, c); p = P["Z"][n]; l = np.log(p); f = 365 if kl == "Krypto" else 252; v = l.diff().rolling(60).std() * np.sqrt(f)
        t = sum(int(l.iloc[-1] > l.iloc[-1 - int(x * f / 12)]) for x in (1, 3, 6, 12)); mon = v.iloc[-1] * np.sqrt(1 / 12) * 100
        print(f"{kl:16s}{n:34s}{p.index[-1].date()} Fenster im Plus {t}/4 | Stimmen {a[-1]:.0%} (Schnitt letzte 60 T {np.nanmean(a[-60:]):.0%}) | uebliche Monatsschwankung {mon:.0f}% (Rang {v.rank(pct=True).iloc[-1]:.0%}) | 12 M {np.expm1(l.iloc[-1]-l.iloc[-f])*100:+.0f}% Staerke {(l.iloc[-1]-l.iloc[-f])/v.iloc[-1]:+.2f} | zum Hoch {np.expm1(l.iloc[-1]-l.max())*100:.0f}%")

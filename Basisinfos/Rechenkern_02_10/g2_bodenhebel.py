"""g2 Konzeptpruefung - Z5 Abschluss: Hebel gegen Spot in der Bodenphase je Zyklus, mit Finanzierung 0,38 % + 0,18 % je Tag auf den geliehenen Teil. Beschreibung, 4 Zyklen."""
import numpy as np, pandas as pd
from g2_basis import *
H = [pd.Timestamp(x) for x in ("2011-06-08", "2013-12-04", "2017-12-16", "2021-11-08")]
for nm in ("Bitcoin", "Ethereum"):
    p = Z[nm].asfreq("D").ffill(); t = trend(p); print("==", nm, "Start: jeder Tag der Bodenphase (Bitcoin-Hoch >= 365 T, Rueckgang > 40 %)"); b = Z["Bitcoin"].asfreq("D").ffill()
    for h in H:
        n = [x for x in H + [pd.Timestamp("2025-10-06")] if x > h][0]; q = b[h + pd.Timedelta(days=365):n]; T = q.index[(q / b[h] - 1) <= -.4]; T = [x for x in T if x in p.index and x >= p.index[0]]
        if not T: continue
        a = []
        for hb in (1, 2, 3):
            for d in (30, 90, 180):
                e, w = [], []
                for x in T:
                    s = p[x:x + pd.Timedelta(days=d)]
                    if len(s) < d + 1: continue
                    k = s / s.iloc[0] - 1; tot = hb > 1 and (hb * k - (hb - 1) * (.0038 + .0018 * np.arange(len(k)))).min() <= -.9; e.append(-1. if tot else hb * k.iloc[-1] - (hb - 1) * (.0038 + .0018 * d)); w.append(tot)
                a.append(f"Hebel {hb} {d:3d} T: typ {np.median(e):+.0%}, schlechteste 10 % {np.quantile(e,.1):+.0%}, Totalverlust {np.mean(w):.0%}")
        print(f"  Hoch {h.date()} ({len(T)} Tage)"); [print("     " + " | ".join(a[i:i + 3])) for i in (0, 3, 6)]

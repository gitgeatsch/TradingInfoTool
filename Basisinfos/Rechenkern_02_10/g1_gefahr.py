"""g1 Grossatlas - Messung M: tiefster Stand im Tagesverlauf nach eigener Schwankung. Vorab: Nachtrag 9."""
import re, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from r1_diagnose import RASTER
P = np.load("data/_r1/panel.npz"); sy = list(P["symbole"]); C, L = P["c"].astype(float), P["l"].astype(float); T = len(C); ja = RASTER.year.to_numpy()
sd = pd.DataFrame(np.log(C)).diff().rolling(168, min_periods=150).std(); rk = sd.rolling(8760, min_periods=2000).rank(pct=True).to_numpy()
wl = set(re.findall(r"symbol:\s*['\"]?([A-Z0-9]+)", open("Basisinfos/config.yaml", encoding="utf-8").read()))
G = {"BTC": ["BTC"], "ETH": ["ETH"], "SOL": ["SOL"], "uebrige Watchlist": [s for s in sy if s in wl - {"BTC", "ETH", "SOL"}], "alle Coins": [s for s in sy if s not in ("BTC", "ETH", "SOL")]}
for h, hn in ((24, "24 Stunden"), (120, "5 Tage")):
    tief = pd.DataFrame(L[::-1]).rolling(h, min_periods=h).min().to_numpy()[::-1]; m = np.full_like(C, np.nan); m[:-1] = tief[1:] / C[:-1] - 1; m = np.minimum(m, 0); m[np.arange(T) % 6 != 0] = np.nan
    print("==", hn)
    for n, s in G.items():
        j = [sy.index(x) for x in s]; x, r = m[:, j], rk[:, j]; J = np.repeat(ja[:, None], len(j), 1); ok = np.isfinite(x) & np.isfinite(r)
        f = lambda q: f"typ {np.median(q)*100:.1f} / 5% {np.percentile(q,5)*100:.0f} / 1% {np.percentile(q,1)*100:.0f}"
        a, u = ok & (r <= 1/3), ok & (r > 2/3); je = {int(y): (np.percentile(x[a & (J == y)], 5), np.percentile(x[u & (J == y)], 5)) for y in np.unique(J[ok]) if (a & (J == y)).sum() > 60 and (u & (J == y)).sum() > 60}
        print(f"{n:18s} Coins {len(j):3d} | alle {f(x[np.isfinite(x)])} | ruhig {f(x[a])} | unruhig {f(x[u])} | je Jahr 5% ruhig/unruhig " + " ".join(f"{y}:{b*100:.0f}/{c*100:.0f}" for y, (b, c) in je.items()))

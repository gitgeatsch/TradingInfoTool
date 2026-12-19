"""g1 Grossatlas - Long-Auswahl (J2) gegen Zufallsstunden desselben Monats und derselben Coins, je Jahr und je Signalzahl davor."""
import numpy as np, pandas as pd
from r1_diagnose import RASTER, spanne
P = np.load("data/_r1/panel.npz"); C = P["c"]; T = len(C); L = pd.read_pickle("data/_g1/signale_long.pkl").sort_values("t").reset_index(drop=True); t = L.t.to_numpy(); L["davor"] = np.searchsorted(t, t) - np.searchsorted(t, t - 24)
Y = {}
for h in (24, 72): e = np.full_like(C, np.nan); e[:-h - 1] = C[h + 1:] / C[1:-h] - 1; Y[h] = np.clip(e, -.9, 1.5)
mo = RASTER.to_period("M").astype("int64").to_numpy(); GM = {g: np.where(mo == g)[0] for g in np.unique(mo)}; rg = np.random.default_rng(6); tag = np.arange(T) // 24
# Zufall in ganzen Tagesbloecken: Signaltage werden auf Zufallstage desselben Monats verlegt (Ballung bleibt erhalten)
def welt(q):
    d = np.unique(q.tag); ziel = {x: rg.choice(GM[mo[min(x * 24, T - 1)]]) // 24 for x in d}; n = q.tag.map(ziel).to_numpy() * 24 + q.t.to_numpy() % 24; return np.minimum(n, T - 74)
def z(n, q):
    W = [welt(q) for _ in range(200)]; o = []
    for h in (24, 72):
        x = q[f"e{h}"].mean(); a, b = spanne(q[f"e{h}"].fillna(0).to_numpy(), q.tag.to_numpy()); v = [np.nanmean(Y[h][w, q.c]) for w in W]; o.append(f"{h}h {x*100:+.2f}% [{a*100:+.2f};{b*100:+.2f}] Zufallstage {np.mean(v)*100:+.2f}% 95% {np.percentile(v,95)*100:+.2f} Anteil besser {np.mean(np.array(v)>=x):.2f}")
    print(f"{n:18s} n{len(q):6d} Tage {q.tag.nunique():4d} | " + " | ".join(o))
z("alle", L)
for j in (2023, 2024, 2025, 2026): z(str(j), L[L.jahr == j])
for a, b in ((0, 10), (11, 30), (31, 9999)): z(f"davor {a}-{b}", L[L.davor.between(a, b)])
d = L.groupby("tag").e24.agg(["sum", "size"]); print("groesste 10 Tage tragen", round(d["sum"].nlargest(10).sum() / d["sum"].sum(), 2), "der Summe; schlechteste 10", round(d["sum"].nsmallest(10).sum() / d["sum"].sum(), 2))

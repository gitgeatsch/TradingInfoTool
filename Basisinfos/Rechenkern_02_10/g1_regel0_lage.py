"""g1 Grossatlas - Messung I: REGEL0-Einstiege nach Stimmen des Vortags. Vorab: Nachtrag 3."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, r1_diagnose as D
P = np.load("data/_r1/panel.npz"); J = {s: j for j, s in enumerate(P["symbole"])}; C = P["c"]
e = np.full_like(C, np.nan); e[:-24] = C[24:] / C[:-24] - 1; e = np.clip(e, -.9, 3); mk = np.nanmean(e, 1)
r = pd.read_csv("data/_g7/regel0/a_referenz_nachgerechnet.csv", sep=";"); r["i"] = r.stunde - (D.RASTER[0] - pd.Timestamp("2020-01-01")).days * 24
r = r[r.symbol.isin(J) & r.i.between(5000, len(D.RASTER) - 73)]; i = r.i.to_numpy(); j = r.symbol.map(J).to_numpy()
T = pd.read_pickle("data/_g1/stimmen.pkl"); T["sy"] = T.n.str.replace(r"[-/]?USDT?$", "", regex=True).replace({"Bitcoin": "BTC", "Ethereum": "ETH"})
W = T.reset_index(names="tag").drop_duplicates(["tag", "sy"]).pivot(index="tag", columns="sy", values="s"); tag = D.RASTER.normalize()[i] - pd.Timedelta(days=2)   # Kerze von Tag t schliesst um 0 Uhr t+1 -> am Tag d gilt sicher d-1; ein Tag Reserve
s = pd.DataFrame(dict(y=e[i, j], m=mk[i], jahr=r.jahr.to_numpy(), t=i // 24, b=W["BTC"].reindex(tag).to_numpy(), c=[W.at[a, b] if a in W.index and b in W.columns else np.nan for a, b in zip(tag, r.symbol)])).dropna(subset=["y", "m"])
print(len(s), "Einstiege; mit Stimmen des Coins", s.c.notna().sum())
for sp, nm in (("b", "Stimmen Bitcoin"), ("c", "Stimmen des Coins")):
    print("==", nm); st = pd.cut(s[sp], [-.01, .10, .25, .4999, 1.01], labels=["0-10", "10-25", "25-50", "50+"])
    for g in st.cat.categories:
        q = s[st == g]
        if len(q) < 50: print(f"  {g}: n{len(q)} zu wenig"); continue
        a, b = D.spanne(q.y.to_numpy(), q.t.to_numpy()); print(f"  {g:6s} n{len(q):5d} Tage {q.t.nunique():4d} Ertrag {q.y.mean()*100:+.2f}% [{a*100:+.2f};{b*100:+.2f}] Markt {q.m.mean()*100:+.2f}% | " + " ".join(f"{J_}: {q[q.jahr==J_].y.mean()*100:+.2f}% (n{(q.jahr==J_).sum()})" for J_ in (2024, 2025, 2026)))
    x = s[(st == "50+") | (st == "0-10")]; h = (st.loc[x.index] == "50+").to_numpy(); B = (x.t // 15).to_numpy(); u = np.unique(B); rg = np.random.default_rng(1); bo = []
    g_ = pd.DataFrame(dict(B=B, sh=np.where(h, x.y, 0), nh=h, sl=np.where(h, 0, x.y), nl=~h)).groupby("B").sum().to_numpy(float)
    f = lambda z: z[:, 0].sum() / max(z[:, 1].sum(), 1) - z[:, 2].sum() / max(z[:, 3].sum(), 1)
    bo = [f(g_[rg.integers(0, len(g_), len(g_))]) for _ in range(3000)]; print(f"  50+ minus 0-10: {f(g_)*100:+.2f}% Band {np.percentile(bo,2.5)*100:+.2f} bis {np.percentile(bo,97.5)*100:+.2f}")

"""g1 Grossatlas - Messung J2: Echtzeit-Stufen und Long allein. Vorab: Nachtrag 5."""
import numpy as np, pandas as pd
import g1_stundenvorrat as G
from r1_diagnose import spanne
P = np.load("data/_r1/panel.npz"); u = pd.DataFrame(np.where(np.isfinite(P["q"]), P["q"], np.nan)).rolling(720, min_periods=200).mean().to_numpy(np.float32); ur = pd.DataFrame(u).rank(axis=1, pct=True).to_numpy()
lebt = np.isfinite(G.C[-48:]).any(0); HALB = G.NB * G.NF


def zeile(n, q, jahre=True):
    if len(q) < 30: return print(f"  {n:26s} n{len(q)} zu wenig")
    a, b = spanne(q.e24.to_numpy(), q.tag.to_numpy()); j = " ".join(f"{x}:{q[q.jahr==x].e24.mean()*100:+.2f}%({(q.jahr==x).sum()})" for x in (2023, 2024, 2025, 2026)) if jahre else ""
    print(f"  {n:26s} n{len(q):6d} Tage {q.tag.nunique():4d} je Signal {q.e24.mean()*100:+.2f}% [{a*100:+.2f};{b*100:+.2f}] Median {q.e24.median()*100:+.2f}% gegen Markt {(q.e24-q.m24).mean()*100:+.2f}% im Plus {(q.e24>0).mean():.0%} schlechte 5% {q.e24.quantile(.05)*100:.0f}% 72h {q.e72.mean()*100:+.2f}% | {j}")


def bericht(nm, S):
    S = S.sort_values("t").reset_index(drop=True); t = S.t.to_numpy(); S["davor"] = np.arange(len(S)) - np.searchsorted(t, t - 24) - (np.arange(len(S)) - np.searchsorted(t, t))   # nur Signale streng vor dieser Stunde
    S["davor"] = np.searchsorted(t, t) - np.searchsorted(t, t - 24); S["u"] = ur[S.t, S.c]; S["lebt"] = lebt[S.c]
    print("==", nm); zeile("alle", S); d = S.groupby("tag").e24.mean(); a, b = spanne(d.to_numpy(), d.index.to_numpy()); print(f"    je Tag {d.mean()*100:+.2f}% [{a*100:+.2f};{b*100:+.2f}]")
    for lo, hi in ((0, 2), (3, 10), (11, 30), (31, 9999)): zeile(f"davor 24h {lo}-{hi}", S[S.davor.between(lo, hi)])
    q = S[S.davor <= 2]
    for a, b, n in ((0, 1/3, "wenig Umsatz"), (1/3, 2/3, "mittel"), (2/3, 1.1, "viel Umsatz")): zeile("  0-2, " + n, q[(q.u > a) & (q.u <= b)])
    zeile("  0-2, laeuft noch", q[q.lebt]); zeile("  0-2, eingestellt", q[~q.lebt]); zeile("  0-2, BTC/ETH/SOL", q[q.c.isin([G.sy.index(x) for x in ("BTC", "ETH", "SOL")])])
    return S


S = bericht("Short (Auswahl aus J)", pd.read_pickle("data/_g1/stundensignale.pkl")); S.to_pickle("data/_g1/signale_short.pkl")
W = {}
for m in G.mon: t = G.noten(m)[:HALB]; W[m] = np.argsort(-t)[:68]; 
Lg = bericht("Long allein", G.signale(W)); Lg.to_pickle("data/_g1/signale_long.pkl")
rg = np.random.default_rng(9)
def re_(w_):
    o = []
    for m, w in w_.items(): a, e = G.TA.searchsorted(m), G.TA.searchsorted(m + pd.offsets.MonthBegin(1)); o.append(np.nanmean(G.TM[w, a:min(e, G.D - 4)], 0))
    return np.nanmean(np.concatenate(o))
nu = []
for _ in range(300): j = {}; nu.append(re_({m: j.setdefault(m.year, rg.choice(HALB, 68, replace=False)) for m in G.mon}))
print(f"Long: Ertrag der gewaehlten Regeln je Tag {re_(W)*100:+.3f}% | Zufall Median {np.median(nu)*100:+.3f}% 97,5% {np.percentile(nu,97.5)*100:+.3f}%")
for j in (2023, 2024, 2025, 2026):
    o = [G.NAMEN[i] for m, w in W.items() if m.year == j for i in w]; print(j, {k: f"{v:.0%}" for k, v in pd.Series([b for _, b, _ in o] if o[0][0] in ("Long", "Short") else []).value_counts(normalize=True).head(5).items()}, "| Lage", {k: f"{v:.0%}" for k, v in pd.Series([q for *_, q in o]).value_counts(normalize=True).head(4).items()})

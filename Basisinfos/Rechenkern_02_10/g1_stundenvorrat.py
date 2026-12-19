"""g1 Grossatlas - Messung J: Regelvorrat im Stundenbereich fuer den Hebel (Long und Short). Vorab: Nachtrag 4."""
import os, sys, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from r1_diagnose import RASTER, spanne
P = np.load("data/_r1/panel.npz"); sy = list(P["symbole"]); K = {k: P[k] for k in ("c", "h", "v", "kq", "p", "oi", "ts")}; FU = P["fu"]; C = K["c"]; T, N = C.shape; BT = sy.index("BTC")
L = np.log(C)


def lag(x, h): y = np.full_like(x, np.nan); y[h:] = x[:-h]; return y
def roll(x, w, art="mean", mp=None): return getattr(pd.DataFrame(x).rolling(w, min_periods=mp or w // 2), art)().to_numpy(np.float32)


r1 = L - lag(L, 1); sd = roll(r1, 720, "std"); R = {h: (L - lag(L, h)) / (sd * np.sqrt(h)) for h in (6, 12, 24, 72, 168)}
tr30 = L - lag(L, 720); rel = {h: R[h] - np.nanmedian(R[h], 1)[:, None] for h in (24, 168)}
h7 = L >= lag(roll(np.log(K["h"]), 168, "max"), 1); h30 = L >= lag(roll(np.log(K["h"]), 720, "max"), 1)
v24 = roll(K["v"], 24); v30 = roll(K["v"], 720); vs = v24 / v30; ruhe = roll(r1, 24, "std") / sd; doi = K["oi"] / lag(K["oi"], 24) - 1; dts = K["ts"] - lag(K["ts"], 24)
kq = roll(K["kq"], 24); kqm = roll(K["kq"], 720); kqs = roll(K["kq"], 720, "std"); pr = roll(K["p"], 24)
Z = {"Schwung 6h": R[6] > 1.5, "Schwung 12h": R[12] > 1.5, "Schwung 24h": R[24] > 1.5, "Schwung 24h stark": R[24] > 2.5, "Schwung 3T": R[72] > 1.5, "Schwung 7T": R[168] > 1.5,
     "Ausbruch 7T": h7, "Ausbruch 30T": h30, "Ausbruch 30T mit Umsatz": h30 & (vs > 1.5), "Ruecksetzer 24h": (R[24] < -1.5) & (tr30 > 0), "Ruecksetzer 3T": (R[72] < -1.5) & (tr30 > 0),
     "Ruecksetzer 6h": (R[6] < -1.5) & (tr30 > 0), "Uebertreibung 24h": R[24] < -2.5, "Uebertreibung 3T": R[72] < -2.5, "Uebertreibung 7T": R[168] < -2.5, "Erholung nach 3T": (R[72] < -2) & (R[6] > .5),
     "Erholung nach 7T": (R[168] < -2) & (R[12] > 1), "Staerker als Markt 24h": rel[24] > 1.5, "Staerker als Markt 7T": rel[168] > 1.5, "Schwaecher als Markt 24h": rel[24] < -1.5,
     "Ausbruch aus Ruhe": (ruhe < .6) & h7, "Funding negativ": FU < 0, "Funding hoch": FU > .0003, "Kontrakte und Kurs steigen": (doi > .1) & (R[24] > .5), "Kontrakte fallen im Abverkauf": (doi < -.1) & (R[24] < -.5),
     "Kaeufer draengen": (kq - kqm) / kqs > .5, "Aufschlag negativ": pr < -.0005, "Top-Trader drehen auf Long": dts > .1, "Umsatz springt, Kurs steigt": (vs > 2) & (R[24] > .5), "Stiller Anstieg": (vs < .7) & (R[72] > .5)}
gut = np.isfinite(L) & np.isfinite(tr30) & np.isfinite(sd); BN = list(Z); B = np.stack([np.where(gut, z, False) for z in Z.values()]); del K, P
b = pd.Series(L[:, BT]).ffill(); b200 = b - b.rolling(4800).mean(); br = np.nanmean(np.where(gut, R[24] > 0, np.nan), 1); bv = pd.Series(r1[:, BT]).rolling(168).std().rolling(8760, min_periods=1500).rank(pct=True)
F, FN = [np.ones(T, bool)], ["ohne"]
def f2(n, x, g): x = np.asarray(x, float); F.extend([x > g, x < g]); FN.extend([n + " hoch", n + " niedrig"])
for n, x, g in (("Bitcoin 24h", b.diff(24), 0), ("Bitcoin 7T", b.diff(168), 0), ("Bitcoin 30T", b.diff(720), 0), ("Bitcoin zu 200T", b200, 0), ("Marktbreite 24h", br, .5), ("Bitcoin-Schwankung", bv, .5)): f2(n, x, g)
zu = pd.read_csv("data/_g7/zustaende_taeglich_2021-03-01_2026-10-31.csv").pivot(index="tag", columns="schluessel", values="rang"); zu.index = pd.to_datetime(zu.index); zu = zu.shift(2).reindex(RASTER.normalize())
for n, k in (("VIX", "S3.yfinance.^VIX"), ("Nasdaq", "S3.yfinance.^NDX"), ("Zinsschwankung", "S3.yfinance.^MOVE"), ("Kreditaufschlag", "S3.fred.BAA10Y"), ("Zins 2J", "S2.fred.DGS2"), ("Realzins", "S2.fred.DFII10"), ("Netto-Liquiditaet", "S2.fred.NETTO"),
             ("Dollar", "S4.yfinance.DX-Y.NYB"), ("Oel", "S4.yfinance.BZ=F"), ("Gold", "S4.yfinance.GC=F"), ("Funding BTC", "S1.funding.BTC"), ("DVOL", "S1.dvol.BTC"), ("Stablecoins", "S1.stablecoins.USD"), ("Ton Fed", "S2.gdelt_ton.fed"), ("Ton Konflikt", "S7.gdelt_ton.konflikt"), ("Ton Krypto", "S1.gdelt_ton.krypto")): f2(n, zu[k], 50)
F = np.stack(F); NF, NB = len(F), len(B)
def nach(h): e = np.full_like(C, np.nan); e[:-h - 1] = C[h + 1:] / C[1:-h] - 1; return np.clip(e, -.9, 1.5)
Y = {h: nach(h) for h in (24, 72)}; y = Y[24]; ok = np.isfinite(y); MK = {h: np.nanmean(np.where(gut, Y[h], np.nan), 1) for h in Y}
TAG = np.arange(T) // 24; D = T // 24; y0 = np.where(ok, y, 0)
Sb = np.stack([(B[i] & ok).astype(np.float32).__mul__(y0).sum(1) for i in range(NB)]); Cb = np.stack([(B[i] & ok).sum(1) for i in range(NB)]).astype(float)
tag = lambda X: np.add.reduceat(X, np.arange(0, T, 24), axis=-1)[..., :D]
SD = np.stack([tag(Sb * f) for f in F], 1).reshape(NB * NF, D); CD = np.stack([tag(Cb * f) for f in F], 1).reshape(NB * NF, D)          # Regel = Zustand*NF+Filter
with np.errstate(all="ignore"): TM = np.where(CD > 0, SD / CD, np.nan)                                                                     # Tagesmittel je Regel
NAMEN = [(a, d, f) for d in ("Long", "Short") for a in BN for f in FN]; print("Regeln", len(NAMEN), "Coins", N, "Tage", D)
TA = RASTER[::24][:D]; mon = [m for m in pd.date_range("2023-06-01", "2026-08-01", freq="MS")]


def noten(m):
    e = TA.searchsorted(m) - 2; o = []
    for w in (365, 730):
        x = TM[:, max(0, e - w):e]; n = np.isfinite(x).sum(1); t = np.nanmean(x, 1) / (np.nanstd(x, 1) / np.sqrt(np.maximum(n, 1))); t[n < 40] = np.nan; o.append(t)
    t = np.nanmean(o, 0); t = np.concatenate([t, -t]); return np.where(np.isfinite(t), t, -99)


def signale(wahl, schwelle=.25):
    """Signalliste: Stunde, Coin, Richtung, Stimmen"""
    S = []
    for m, w in wahl.items():
        a, e = RASTER.searchsorted(m), RASTER.searchsorted(m + pd.offsets.MonthBegin(1)); e = min(e, T - 74)
        for ri in (0, 1):
            q = w[(w // (NB * NF)) == ri] % (NB * NF)
            if not len(q): continue
            G = np.zeros((NB, e - a), np.float32); np.add.at(G, q // NF, F[q % NF, a:e].astype(np.float32))
            st = np.zeros((e - a, N), np.float32)
            for i in np.unique(q // NF): st += G[i][:, None] * B[i][a:e]
            st /= len(w); ti, co = np.where(st >= schwelle); S.append(np.column_stack([ti + a, co, np.full(len(ti), ri), st[ti, co]]))
    S = np.concatenate(S); S = S[np.lexsort((S[:, 0], S[:, 1], S[:, 2]))]; be, lz = [], {}
    for k, (t, c, ri, _) in enumerate(S):
        if t - lz.get((c, ri), -99) >= 24: be.append(k); lz[(c, ri)] = t
    S = pd.DataFrame(S[be], columns=["t", "c", "ri", "st"]).astype({"t": int, "c": int, "ri": int}); vz = np.where(S.ri == 0, 1, -1)
    for h in Y: S[f"e{h}"] = Y[h][S.t, S.c] * vz; S[f"m{h}"] = MK[h][S.t] * vz
    S["tag"] = S.t // 24; S["jahr"] = RASTER.year[S.t]; return S.dropna(subset=["e24"])


if __name__ == "__main__":
    W = {m: np.argsort(-noten(m))[:135] for m in mon}; S = signale(W); S.to_pickle("data/_g1/stundensignale.pkl"); rg = np.random.default_rng(4)
    def zeile(n, q):
        if len(q) < 30: return print(f"  {n:22s} n{len(q)} zu wenig")
        d = q.groupby("tag").e24.mean(); a, b_ = spanne(d.to_numpy(), d.index.to_numpy()); print(f"  {n:22s} n{len(q):6d} Tage {len(d):4d} je Tag {d.mean()*100:+.2f}% [{a*100:+.2f};{b_*100:+.2f}] je Signal {q.e24.mean()*100:+.2f}% (Markt in Richtung {q.m24.mean()*100:+.2f}%) im Plus {(q.e24>0).mean():.0%} | 72h {q.e72.mean()*100:+.2f}%")
    zeile("alle", S)
    for j in (2023, 2024, 2025, 2026): zeile(str(j), S[S.jahr == j])
    for ri, n in ((0, "Long"), (1, "Short")):
        zeile(n, S[S.ri == ri]); [zeile(f"  {n} {j}", S[(S.ri == ri) & (S.jahr == j)]) for j in (2023, 2024, 2025, 2026)]
    for a, e in ((.25, .35), (.35, .5), (.5, 1.1)): zeile(f"Stimmen {a:.0%}+", S[(S.st >= a) & (S.st < e)])
    zeile("BTC/ETH/SOL", S[S.c.isin([sy.index(x) for x in ("BTC", "ETH", "SOL")])])
    # Nullwelt 1: Zufallsauswahl aus denselben Regeln (alle 12 Monate neu). Ertrag der gewaehlten Regeln selbst (Tagesmittel), echt gegen Zufall
    def regelertrag(w_):
        o = []
        for m, w in w_.items():
            a, e = TA.searchsorted(m), TA.searchsorted(m + pd.offsets.MonthBegin(1)); vz = np.where(w < NB * NF, 1, -1); o.append(np.nanmean(TM[w % (NB * NF), a:min(e, D - 4)] * vz[:, None], 0))
        return np.nanmean(np.concatenate(o))
    e0 = regelertrag(W); nu = []
    for _ in range(300):
        j = {}; nu.append(regelertrag({m: j.setdefault(m.year, rg.choice(2 * NB * NF, 135, replace=False)) for m in mon}))
    print(f"Ertrag der gewaehlten Regeln je Tag {e0*100:+.3f}% | Zufallsauswahl Median {np.median(nu)*100:+.3f}% 97,5% {np.percentile(nu,97.5)*100:+.3f}% max {max(nu)*100:+.3f}%")
    # Nullwelt 2: dieselben Signale, zeitlich verschoben je Monat nicht moeglich ohne Regimewechsel -> gleiche Coins/Richtung an Zufallsstunden desselben Monats
    mo = RASTER.to_period("M").astype("int64").to_numpy(); anf = {g: np.where(mo == g)[0] for g in np.unique(mo[S.t])}; z = []
    for _ in range(300):
        t = np.array([rg.choice(anf[g]) for g in mo[S.t]]) if len(S) < 3000 else np.concatenate([rg.choice(anf[g], (mo[S.t] == g).sum()) for g in np.unique(mo[S.t])])
        q = S.sort_values("t") if len(S) >= 3000 else S; x = y[np.minimum(t, T - 74), q.c] * np.where(q.ri == 0, 1, -1); z.append(np.nanmean(x))
    print(f"Je Signal {S.e24.mean()*100:+.2f}% gegen Zufallsstunden desselben Monats Median {np.median(z)*100:+.2f}% 97,5% {np.percentile(z,97.5)*100:+.2f}%")
    print("Monate mit Signal", S.groupby([RASTER.to_period("M")[S.t]]).size().describe()[["count", "mean", "min", "max"]].round(0).to_dict(), "von", len(mon))
    for j in (2023, 2024, 2025, 2026):
        o = [NAMEN[i] for m, w in W.items() if m.year == j for i in w]; s = pd.Series([f"{b_} {a}" for a, b_, _ in o]).value_counts(normalize=True).head(5); f = pd.Series([q for *_, q in o]).value_counts(normalize=True).head(4)
        print(j, {k: f"{v:.0%}" for k, v in s.items()}, "| Lage", {k: f"{v:.0%}" for k, v in f.items()})
    ueb = [len(set(W[a]) & set(W[b_])) / 135 for a, b_ in zip(mon[:-12], mon[12:])]; print(f"nach einem Jahr noch dabei {np.mean(ueb):.0%}")

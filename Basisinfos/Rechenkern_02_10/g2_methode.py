"""g2 Konzeptpruefung - S2 Aehnlichkeit, S3 Trend + Bodenzone, S4 Stufen. Vorab: Vorabfestlegung_Konzeptpruefung_19_12.md"""
import numpy as np, pandas as pd
from g2_basis import *
rg = np.random.default_rng(5)
def gu(x, f): x = x[np.isfinite(x)]; return x.mean() / x.std() * np.sqrt(f) if x.std() > 0 else np.nan
print("== S2 Aehnlichkeit: 8 Groessen, Gewicht nach Naehe und Alter (Halbwertszeit 8 Jahre), Folgemonat"); ME = lambda x: x.resample("ME").last()[:ENDE]
KL = {"Aktien": ["Aktien USA gesamt", "Nasdaq", "Aktien Japan", "Aktien Industrielaender ohne USA", "Aktien Schwellenlaender", "Halbleiter/KI"], "Rohstoffe": ["Oel WTI", "Gold", "Silber", "Kupfer", "Rohstoffe breit"], "Anleihen/Dollar": ["Staatsanleihen USA 10J", "Dollar breit", "Hochzinsanleihen"], "Krypto": ["Bitcoin", "Ethereum", "Altcoins (Schnitt)"]}
def rang(x): return x.rolling(120, min_periods=24).rank(pct=True) - .5
U = pd.DataFrame({"VIX": rang(ME(IND["VIX"])), "Zins": rang(ME(IND["Zins USA 2J"]).diff(6)), "Kredit": rang(ME(IND["Kreditaufschlag BAA"])), "Dollar": rang(np.log(ME(IND["Dollar breit"])).diff(6))}); F = {}
for kl, ns in KL.items():
    for n in ns:
        p = Z[n].where(Z[n] > 0); l = np.log(p); f = 365 if kl == "Krypto" else 252; s = ME(l.diff().rolling(round(63 * f / 252)).std() * np.sqrt(f)); m = ME(l); d = pd.DataFrame({"t3": m.diff(3) / s / .5, "t12": m.diff(12) / s, "dd": ME(p / p.cummax() - 1) / s, "sch": rang(s)}); d = d.clip(-2, 2).join(U); d["y"] = (m.shift(-1) - m) / (s / np.sqrt(12)); d["e"] = np.expm1(m.shift(-1) - m); d["tr"] = ME(trend(p, (30, 91, 182, 365) if kl == "Krypto" else (21, 63, 126, 252))); d["s"] = s; F[n] = d.dropna(subset=["t12", "sch"]).fillna({c: 0 for c in U}).assign(kl=kl)
X8 = ["t3", "t12", "dd", "sch", "VIX", "Zins", "Kredit", "Dollar"]
def prog(n, lern, y=None):
    A = pd.concat([F[k].assign(n=k) for k in lern]).dropna(subset=["y"]); Y = A.y.clip(-4, 4).to_numpy() if y is None else y; XA = A[X8].to_numpy(); ta = A.index.to_numpy(); o = {}
    for t, q in F[n].iterrows():
        m = ta < np.datetime64(t)
        if m.sum() < 40: continue
        d = ((XA[m] - q[X8].to_numpy(float)) ** 2).sum(1); b = np.quantile(d, .15) + 1e-9; w = np.exp(-d / b) * .5 ** ((np.datetime64(t) - ta[m]).astype("timedelta64[D]").astype(float) / 365.25 / 8); g = .5 ** ((np.datetime64(t) - ta[m]).astype("timedelta64[D]").astype(float) / 365.25 / 8); yy = Y[m]; o[t] = ((w * yy).sum() / w.sum(), (w * (yy > 0)).sum() / w.sum(), (g * yy).sum() / g.sum())
    return pd.DataFrame(o, index=["f", "h", "g"]).T
def voll(y, s): b = np.arange(len(y)) // 6; return y.to_numpy()[np.argsort(rg.random(b.max() + 1)[b] * 1e6 + np.arange(len(y)) * 1e-3)]
for kl, ns in KL.items():
    al = []
    for n in ns:
        q = prog(n, ns).join(F[n][["y", "e", "tr", "s"]]).dropna(); q = q[q.index >= "1990"]; al.append(q.assign(n=n)); k = np.corrcoef(q.f.rank(), q.y.rank())[0, 1]; ein = (q.f > 0).astype(float); print(f"   {n:34s} n{len(q):4d} Korrelation {k:+.2f} | Guete mit Aehnlichkeit {gu(ein*q.e,12):+.2f} Trend {gu(q.tr*q.e,12):+.2f} Halten {gu(q.e,12):+.2f} | investiert {ein.mean():.0%}")
    A = pd.concat(al); k = np.corrcoef(A.f.rank(), A.y.rank())[0, 1]; nu = []
    for _ in range(1000):
        mo = np.sort(A.index.unique()); b = np.arange(len(mo)) // 6; pe = np.argsort(rg.random(b.max() + 1)[b] * 1e6 + np.arange(len(mo)) * 1e-3); z = pd.Series(mo[pe], mo); B = A.set_index("n", append=True).y; y_ = B.reindex(pd.MultiIndex.from_arrays([z[A.index].to_numpy(), A.n])).to_numpy(); ok = np.isfinite(y_); nu.append(np.corrcoef(pd.Series(A.f.to_numpy()[ok]).rank(), pd.Series(y_[ok]).rank())[0, 1])
    h = pd.cut(A.h, [0, .45, .55, .65, 1]); print(f"  {kl}: gemeinsam {k:+.3f}, Zufall 95% {np.percentile(nu,95):+.3f}, p {np.mean(np.array(nu)>=k):.3f} | je Epoche " + " ".join(f"{a}-{b}: {np.corrcoef(g.f.rank(), g.y.rank())[0,1]:+.2f}" for a, b in ((1990, 2007), (2008, 2019), (2020, 2022), (2023, 2026)) for g in [A[str(a):str(b)] if A.index.is_monotonic_increasing else A[(A.index.year >= a) & (A.index.year <= b)]] if len(g) > 30) + " | vorhergesagte Haeufigkeit -> eingetreten " + " ".join(f"{i}: {g_.y.gt(0).mean():.0%} (n{len(g_)})" for i, g_ in A.groupby(h, observed=True)))
print("\n== S3/S4 Trend, Bodenzone, beides, Stufen; Tagesdaten, Wirkung ab Folgetag")
for a, n in (("btc", "Bitcoin"), ("eth", "Ethereum")):
    p, q, mv, rp = bodenmass(a); t = trend(p); r = p.pct_change(); v = np.log(p).diff().rolling(60).std() * np.sqrt(365); st = np.zeros(len(p)); w = 0.; bz = np.zeros(len(p)); lz = -9999; Q, Tt = q.to_numpy(), t.to_numpy()
    for i in range(len(p)):                                    # Stufen 1/3 bei 0,20/0,10/0,05; gehalten bis der Trend uebernimmt (>= 3/4) oder die Zone klar vorbei ist (q > 0,50)
        if np.isfinite(Q[i]):
            if Q[i] <= .05: w = 1.
            elif Q[i] <= .10: w = max(w, 2 / 3)
            elif Q[i] <= .20: w = max(w, 1 / 3)
            if Q[i] <= .2: lz = i
            if Q[i] > .5: w = 0.
        st[i] = w; bz[i] = i - lz
    S = pd.DataFrame({"Halten": 1., "Trend allein": t, "Boden allein": st, "Trend oder Boden": np.maximum(t, st)}, index=p.index); z = (.6 / v).clip(upper=1); S["… mit Schwankungsgrenze"] = S["Trend oder Boden"] * z
    heb = (t >= .75) & (v < v.rolling(730, min_periods=365).median()) & (bz <= 730); S["… + Hebel 2 nach Boden"] = S["… mit Schwankungsgrenze"] + heb.astype(float); S["Trend + Hebel ohne Bodenbezug"] = t * z + ((t >= .75) & (v < v.rolling(730, min_periods=365).median())).astype(float)
    ab = max(q.first_valid_index(), t.first_valid_index(), v.first_valid_index()); P_ = S.shift(1)[ab:]; R = P_.mul(r[ab:], axis=0); kst = P_.diff().abs().fillna(0) * .0; fin = (P_ - 1).clip(lower=0) * .0018; print(f"-- {n} ab {ab.date()} (Schwankung Halten {R['Halten'].std()*np.sqrt(365):.0%})"); hs = R["Halten"].std()
    for c in S:
        x = R[c].fillna(0); k = (1 + x).cumprod(); g = x * hs / x.std(); kg = (1 + g.clip(lower=-.99)).cumprod(); kf = (1 + x - fin[c].fillna(0)).prod(); J = len(x) / 365.25
        print(f"   {c:30s} Guete {gu(x,365):.2f} Ertrag/Jahr {k.iloc[-1]**(1/J)-1:+.0%} (nach Hebelzins {kf**(1/J)-1:+.0%}) Rueckgang {(k/k.cummax()-1).min():.0%}, gleiche Schwankung {(kg/kg.cummax()-1).min():.0%} | Einsatz {P_[c].mean():.0%} | " + " ".join(f"{u}-{o}: {(1+x[u:o]).prod()-1:+.0%}" for u, o in (("2014", "2015-01"), ("2015-02", "2017"), ("2018", "2018"), ("2019", "2021-11"), ("2021-12", "2022"), ("2023", "2025-10"), ("2025-11", "2026"))))
    print("   Hebeltage", int(heb[ab:].sum()), "Abschnitte", int((heb.astype(int).diff() == 1).sum()), "| Stand 30.11.2026:", {c: round(float(S[c].iloc[-1]), 2) for c in S})
    d = R["Trend oder Boden"].fillna(0) * hs / R["Trend oder Boden"].std() - R["Trend allein"].fillna(0) * hs / R["Trend allein"].std(); B = d.to_numpy()[:len(d) // 180 * 180].reshape(-1, 180); b = [gu(0 * d[:1], 1)] and [B[rg.integers(0, len(B), len(B))].mean() * 365e2 for _ in range(3000)]; print(f"   beides gegen Trend allein, gleiche Schwankung: {d.mean()*365e2:+.0f} Punkte/Jahr Band [{np.percentile(b,2.5):+.0f};{np.percentile(b,97.5):+.0f}] ({len(B)} Halbjahresbloecke)")

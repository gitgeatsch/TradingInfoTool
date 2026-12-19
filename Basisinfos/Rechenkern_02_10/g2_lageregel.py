"""g2 Konzeptpruefung - S5 Regel je Lage, S6 Zyklus je Episode. Vorab: Vorabfestlegung_Konzeptpruefung_19_12.md Nachtrag 2"""
import numpy as np, pandas as pd
from g2_basis import *
rg = np.random.default_rng(9)
KL = {"Aktien": ["Aktien USA gesamt", "Nasdaq", "Aktien Japan", "Aktien Industrielaender ohne USA", "Aktien Schwellenlaender", "Halbleiter/KI"], "Rohstoffe": ["Oel WTI", "Gold", "Silber", "Kupfer", "Rohstoffe breit"], "Anleihen/Dollar": ["Staatsanleihen USA 10J", "Dollar breit", "Hochzinsanleihen"], "Krypto": ["Bitcoin", "Ethereum", "Altcoins (Schnitt)"]}
RN = ["Halten", "Trend", "Ausbruch", "Ruecksetzer", "Sturzkauf", "Short", "Nichts"]; LN = ["Absturz", "Bodenphase", "Aufstieg", "Wackeln"]
def bau(n, kr):
    p = Z[n]; p = p.where(p > 0).dropna(); p = p.asfreq("D").ffill() if kr else p; f = 365 if kr else 252; u = f / 252; l = np.log(p); r = l.diff(); s = r.rolling(round(60 * u)).std(); t = trend(p, (30, 91, 182, 365) if kr else (21, 63, 126, 252)); dd = p / p.cummax() - 1; seit = (p.index - pd.DatetimeIndex(p.index.to_series().where(dd == 0).ffill())).days
    gr = dd <= (-.4 if kr else -.15); L = np.where(gr & (seit < 365), 0, np.where(gr, 1, np.where(t >= .75, 2, 3))); w = round(10 * u)
    ho, ti = p.rolling(round(55 * u)).max().shift(1), p.rolling(round(20 * u)).min().shift(1); au = pd.Series(np.where(p > ho, 1., np.where(p < ti, 0., np.nan)), p.index).ffill().fillna(0)
    rs = ((l - l.shift(5) <= -s * np.sqrt(5)) & (t >= .75)).rolling(w).max(); st = (r <= -2.5 * s.shift(1)).rolling(w).max()
    P = pd.DataFrame({"Halten": 1., "Trend": t, "Ausbruch": au, "Ruecksetzer": rs, "Sturzkauf": st, "Short": -(t <= .25).astype(float), "Nichts": 0.}, p.index); g = (.01 / s).clip(upper=3); R = P.mul(g, axis=0).shift(1).mul(np.expm1(r), axis=0); ok = t.notna() & s.notna(); R["L"] = pd.Series(L, p.index).shift(1); R["n"] = n; return R[ok.shift(1, fill_value=False)]
gu = lambda x, f: x.mean() / x.std() * np.sqrt(f) if len(x) > 30 and x.std() > 0 else np.nan
EP = [(1927, 1989), (1990, 2007), (2008, 2019), (2020, 2022), (2023, 2026)]
for kl, ns in KL.items():
    f = 365 if kl == "Krypto" else 252; A = pd.concat([bau(n, kl == "Krypto") for n in ns]); J = A.index.year; print(f"== {kl}: Guete je Lage und Regel (alle Jahre) | beste je Epoche")
    for k, lg in enumerate(LN):
        q = A[A.L == k]; print(f"   {lg:11s} Anteil {len(q)/len(A):.0%} " + " ".join(f"{c} {gu(q[c], f):+.2f}" for c in RN[:-1]) + " | " + " ".join(f"{a}-{b}: {e.idxmax()} {e.max():+.2f} (Trend {e['Trend']:+.2f})" for a, b in EP for h in [q[(q.index.year >= a) & (q.index.year <= b)]] if len(h) > 250 for e in [pd.Series({c: gu(h[c], f) for c in RN[:-1]}).fillna(-9)]))
    X = []
    for j in range(max(1990, J.min() + 5), 2027):
        v, h = A[J < j], A[J == j].copy()
        if len(v) < 1000 or not len(h): continue
        def wahl(q): e = pd.Series({c: gu(q[c], f) for c in RN[:-1]}); return "Trend" if len(q) < 250 else (e.idxmax() if e.max() > 0 else "Nichts")
        al = wahl(v); wl = [wahl(v[v.L == k]) for k in range(4)]; h["mit"] = np.select([h.L == k for k in range(4)], [h[c] for c in wl]); h["ohne"] = h[al]; X.append(h.assign(w="/".join(wl), a=al))
    X = pd.concat(X); D = X.groupby(level=0)[["mit", "ohne", "Trend", "Halten"]].mean(); D = D / D.std() * .01; print(f"   VORWAERTS ab {D.index[0].year}: Guete mit Lagen {gu(D.mit,f):+.2f}, ohne Lagen {gu(D.ohne,f):+.2f}, Trend {gu(D.Trend,f):+.2f}, Halten {gu(D.Halten,f):+.2f} | ab 2015 " + "/".join(f"{gu(D[c]['2015':],f):+.2f}" for c in D) + " | ab 2023 " + "/".join(f"{gu(D[c]['2023':],f):+.2f}" for c in D))
    for c in ("ohne", "Trend", "Halten"): d = (D.mit - D[c]).to_numpy() * 100 * np.sqrt(f); m = len(d) // 90; B = d[:m * 90].reshape(m, 90).mean(1); b = [rg.choice(B, m).mean() for _ in range(4000)]; print(f"      gegen {c}: Guete-Unterschied {d.mean():+.2f} [{np.percentile(b,2.5):+.2f};{np.percentile(b,97.5):+.2f}] ({m} Bloecke)")
    print("      gewaehlt 2026:", X.w.iloc[-1], "| ohne Lagen:", X.a.iloc[-1], "| Wechsel der Wahl", X.groupby(X.index.year).w.first().pipe(lambda s: (s != s.shift()).sum() - 1), "in", X.index.year.nunique(), "Jahren")
print("== S6 Zyklus je Episode")
p = Z["Bitcoin"].asfreq("D").ffill(); H = [pd.Timestamp(x) for x in ("2011-06-08", "2013-12-04", "2017-12-16", "2021-11-08", "2025-10-06")]; e = Z["Ethereum"].asfreq("D").ffill()
for a, b in zip(H, H[1:] + [p.index[-1] + pd.Timedelta(days=1)]):
    q = p[a:b - pd.Timedelta(days=1)]; q = q[q / p[a] - 1 <= -.4]
    for nm, g in (("< 1 Jahr", q[q.index < a + pd.Timedelta(days=365)]), (">= 1 Jahr", q[q.index >= a + pd.Timedelta(days=365)])):
        if not len(g): continue
        d = g.index[0]; s = lambda x, t, h: x[t + pd.Timedelta(days=h)] / x[t] - 1 if t in x.index and t + pd.Timedelta(days=h) in x.index else np.nan; al = [s(p, t, 180) for t in g.index]; tief = min((p[t:t + pd.Timedelta(days=365)].min() / p[t] - 1 for t in [d])); print(f"   Hoch {a.date()} {nm:9s} {len(g):4d} Tage, erster {d.date()} ({g.iloc[0]/p[a]-1:.0%}): Bitcoin 180 T {s(p,d,180):+.0%}, 365 T {s(p,d,365):+.0%}, tiefster im Jahr danach {tief:.0%} | Ethereum 180 T {s(e,d,180):+.0%}, 365 T {s(e,d,365):+.0%} | alle Tage: typ 180 T {np.nanmedian(al) if np.isfinite(al).any() else np.nan:+.0%}, im Plus {np.mean([x>0 for x in al if np.isfinite(x)]) if np.isfinite(al).any() else np.nan:.0%}")

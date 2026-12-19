"""g4 G7 Robustheit Coins: Abmeldung, Groesse, Schwelle, Einstieg ein Tag spaeter, Bewertung gegen gleich stark gefallene Coins"""
from g4_basis import _c, np, pd
rg = np.random.default_rng(48); q = pd.read_sql("select symbol s,date d,close c,volume v from price_history_ohlc where assetklasse='krypto' and date<='2026-11-30'", _c, parse_dates=["d"]).drop_duplicates(["s", "d"]); C = q.pivot(index="d", columns="s", values="c").astype(float); V = (q.assign(u=q.c * q.v)).pivot(index="d", columns="s", values="u").astype(float); C = C.where(C > 0); k = np.log(C); r = k.diff(); X = k - k.shift(5); med = X.median(axis=1).where(C.notna().sum(axis=1) >= 15); sd = r.rolling(60, min_periods=45).std().shift(5) * np.sqrt(5); UM = V.rolling(30, min_periods=20).median().shift(5); RG = UM.rank(axis=1, ascending=False); last = {s: C[s].last_valid_index() for s in C}; ende = C.index.max()
def lauf(nm, zsd=-2.5, sch=.15, ob=.7, un=.3, ver=0, top=None, ohne=0, ab=None, aus=False):
    T_ = ((X <= zsd * sd) & (X <= np.log(1 - sch)) & (r.abs().rolling(5).max() < 1.2)); 
    if top: T_ &= RG <= top
    tt, ss = np.where(T_.to_numpy() & med.notna().to_numpy()[:, None]); d = pd.DataFrame({"t": tt, "s": ss}).sort_values(["s", "t"]); kp = []; ls, lt = -1, -99
    for a, b in zip(d.s, d.t):
        g = a != ls or b - lt >= 20; kp.append(g)
        if g: ls, lt = a, b
    d = d[kp]; x = X.to_numpy()[d.t, d.s]; d["e"] = 1 - med.to_numpy()[d.t] / x; d["d"] = C.index[d.t]; sy = np.array(C.columns)[d.s]; d["rest"] = [(last[s] - t).days if last[s] < ende - pd.Timedelta(days=5) else 9999 for s, t in zip(sy, d.d)]
    if ohne: d = d[d.rest > ohne]
    if ab: d = d[d.d >= ab]
    o = []
    for h in (5, 20, 60):
        f = k.shift(-h - ver) - k.shift(-ver); rel = f.sub(f.median(axis=1), axis=0).to_numpy()[d.t, d.s]; E, M = (d.e >= ob).to_numpy(), (d.e <= un).to_numpy(); a, b = rel[E], rel[M]; a, b = a[~np.isnan(a)], b[~np.isnan(b)]; mo = d.d.dt.to_period("Q").astype(str).to_numpy(); uq = np.unique(mo); W = []
        S = {m: (np.nansum(rel[E & (mo == m)]), np.sum(~np.isnan(rel[E & (mo == m)]))) for m in uq}; S = np.array([S[m] for m in uq])
        for _ in range(2000): z = S[rg.integers(0, len(uq), len(uq))].sum(0); W.append(z[0] / max(z[1], 1))
        o.append(f"{h}T eigen {np.expm1(np.median(a))*100:+5.1f}% ({(a>0).sum()}/{len(a)}={np.mean(a>0):.0%}) Mittelband {np.percentile(W,5)*100:+.0f}..{np.percentile(W,95)*100:+.0f} | Markt ({np.mean(b>0):.0%} von {len(b)})")
    print(f"{nm:34s} " + " || ".join(o)); return d.assign(sym=np.array(C.columns)[d.s])
lauf("Ausgang"); lauf("Einstieg 1 Tag spaeter", ver=1); lauf("ohne Abmeldung in 120 T", ohne=120, ver=1); g = lauf("100 umsatzstaerkste, 1 T spaeter", top=100, ver=1); lauf("dazu ohne Abmeldung", top=100, ver=1, ohne=120); lauf("40 umsatzstaerkste, 1 T spaeter", top=40, ver=1); lauf("Schwelle -2 SD, -10 %", zsd=-2, sch=.10, ver=1, top=100); lauf("eigen >= 50 %", ob=.5, ver=1, top=100); lauf("eigen >= 90 %", ob=.9, ver=1, top=100); lauf("bis 2022", ver=1, top=100) if False else None
for a, b in (("2018", "2022-12-31"), ("2023", "2024-12-31"), ("2025", "2026-11-30")):
    kk = g[(g.d >= a) & (g.d <= b) & (g.e >= .7)]; print("   ", a, "bis", b, "eigene Faelle in Top 100:", len(kk), "Coins", kk.sym.nunique())
print("   grosse Faelle Top 100:", ", ".join(f"{s} {d:%m/%y}" for s, d in zip(g[g.e >= .7].sym, g[g.e >= .7].d)))

"""g4 G7/G8 eigener oder allgemeiner Einbruch. Vorab: Vorabfestlegung_Geldfluss_Geruest_19_12.md Nachtrag 2"""
from g4_basis import _c, np, pd, _n, Z
rg = np.random.default_rng(47); ERG = []
for kl, sch in (("aktien", .08), ("themen_etf", .08), ("rohstoffe", .08), ("krypto", .15)):
    q = pd.read_sql("select symbol s,date d,close c,volume v from price_history_ohlc where assetklasse=? and date>='1995-01-01' and date<='2026-11-30'", _c, params=[kl], parse_dates=["d"]).drop_duplicates(["s", "d"]); C = q.pivot(index="d", columns="s", values="c").astype(float); V = q.pivot(index="d", columns="s", values="v").astype(float); C = C.where(C > 0)
    if kl != "krypto": ok = C.notna().sum(axis=1) >= .3 * C.notna().sum(axis=1).rolling(60, min_periods=1).median(); ok &= C.index.dayofweek < 5; C, V = C[ok], V[ok]
    r = np.log(C).diff(); r = r.where(r.abs() < 1.2); k = np.log(C); n = C.notna().sum(axis=1); X5 = k - k.shift(5); med = X5.median(axis=1).where(n >= 15); sd = r.rolling(60, min_periods=45).std().shift(5) * np.sqrt(5); vv = V.rolling(5).mean() / V.rolling(60, min_periods=40).median().shift(5); trg = (X5 <= -2.5 * sd) & (X5 <= np.log(1 - sch)) & r.rolling(5).min().gt(-1.2)
    FW = {h: k.shift(-h) - k for h in (5, 20, 60)}; FM = {h: FW[h].median(axis=1) for h in FW}; tt, ss = np.where(trg.to_numpy() & med.notna().to_numpy()[:, None]); df = pd.DataFrame({"t": tt, "s": ss}).sort_values(["s", "t"]); keep = []; ls, lt = -1, -99
    for a, b in zip(df.s, df.t):
        g = a != ls or b - lt >= 20; keep.append(g); 
        if g: ls, lt = a, b
    df = df[keep]; x = X5.to_numpy()[df.t, df.s]; df["eig"] = 1 - med.to_numpy()[df.t] / x; df["d"] = C.index[df.t]; df["vv"] = vv.to_numpy()[df.t, df.s]; df["kl"] = kl; df["x"] = x
    for h in FW: df[f"a{h}"] = FW[h].to_numpy()[df.t, df.s]; df[f"r{h}"] = df[f"a{h}"] - FM[h].to_numpy()[df.t]
    ERG.append(df)
    grp = {"eigen": df.eig >= .7, "Markt": df.eig <= .3}; print(f"== G7 {kl}: {len(df)} Einbrueche; eigen {grp['eigen'].sum()}, Markt {grp['Markt'].sum()}; Werte {C.shape[1]}")
    def zeile(d, h, art): y = d[f"{art}{h}"].dropna(); return f"{np.expm1(y.median())*100:+5.1f}% ({(y>0).mean():.0%} von {len(y)})"
    for g, m in grp.items():
        for nm, u in (("alle", m), ("Umsatz >= 2x", m & (df.vv >= 2)), ("Umsatz < 2x", m & (df.vv < 2)), ("1. Haelfte", m & (df.d < df.d.median())), ("2. Haelfte", m & (df.d >= df.d.median())), ("ab 2023", m & (df.d >= "2023"))): print(f"   {g:6s} {nm:13s} " + " | ".join(f"{h}T gegen Klasse {zeile(df[u],h,'r')} fuer sich {zeile(df[u],h,'a')}" for h in (5, 20, 60)))
    mo = df.d.dt.to_period("M")
    for h in (5, 20, 60):
        for art in "ra":
            G = {g: df[m].groupby(mo[m])[f"{art}{h}"].agg(["sum", "count"]) for g, m in grp.items()}; um = pd.period_range(mo.min(), mo.max(), freq="M"); G = {g: z.reindex(um).fillna(0).to_numpy() for g, z in G.items()}; W = []
            for _ in range(2000): i = (rg.integers(0, len(um), len(um) // 6 + 1)[:, None] + np.arange(6)).ravel()[:len(um)] % len(um); e, m_ = G["eigen"][i].sum(0), G["Markt"][i].sum(0); W.append(e[0] / max(e[1], 1) - m_[0] / max(m_[1], 1))
            print(f"     Unterschied eigen - Markt {h}T {'gegen Klasse' if art=='r' else 'fuer sich   '}: Mittel {(df[grp['eigen']][f'{art}{h}'].mean()-df[grp['Markt']][f'{art}{h}'].mean())*100:+.1f} Punkte, Band {np.percentile(W,5)*100:+.1f} bis {np.percentile(W,95)*100:+.1f}")
D = pd.concat(ERG); D.drop(columns=["t", "s"]).to_csv("data/_g4/eigenanteil.csv", index=False)
print("== G8 Bitcoin gegen Coins im Abschwung"); KA = np.log(_n["k"].where(_n["k"] > 0)); b = np.log(Z["Bitcoin"]); b = b[~b.index.duplicated()].reindex(KA.index); m20 = (KA - KA.shift(20)).median(axis=1); x = b - b.shift(20)
for nm, f_ in (("Bitcoin faellt staerker", (x <= np.log(.88)) & (np.expm1(m20) - np.expm1(x) >= .03)), ("Coins fallen staerker", (x <= np.log(.88)) & (np.expm1(m20) - np.expm1(x) <= -.03))):
    o, l = [], None
    for t in KA.index[f_.fillna(False)]:
        if l is None or (t - l).days >= 30: o.append(t); l = t
    print("  ", nm, len(o), "Faelle:")
    for h in (20, 60): q = (KA.shift(-h) - KA).median(axis=1); w = (b.shift(-h) - b); a1, a2 = w.reindex(o).dropna(), q.reindex(o).dropna(); print(f"     {h}T danach Bitcoin {np.expm1(a1.median())*100:+.1f}% ({(a1>0).sum()}/{len(a1)}), Coins {np.expm1(a2.median())*100:+.1f}% ({(a2>0).sum()}/{len(a2)}), Coins besser {((a2-a1)>0).sum()}/{len(a1)}")
    print("     ", " ".join(f"{t:%y-%m-%d}:{np.expm1(x[t])*100:.0f}/{np.expm1(m20[t])*100:.0f}" for t in o))

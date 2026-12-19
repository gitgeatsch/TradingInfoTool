"""g4 G9 Bitcoin steht, Coins laufen. Vorab: Vorabfestlegung_Geldfluss_Geruest_19_12.md Nachtrag 3"""
from g4_basis import np, pd, _n, Z
rg = np.random.default_rng(49); K = np.log(_n["k"].where(_n["k"] > 0)); K = K["2018-06-01":]; b = np.log(Z["Bitcoin"]); b = b[~b.index.duplicated()].reindex(K.index); n = K.notna().sum(axis=1); ok = n >= 20
def med(h): f = K.shift(-h) - K; return f.median(axis=1)
for w, bb, cc in ((1, .02, .04), (3, .02, .06), (7, .03, .08)):
    X = K - K.shift(w); x = b - b.shift(w); m = X.median(axis=1); br = (X > 0).sum(axis=1) / X.notna().sum(axis=1); fl = (np.expm1(x).abs() <= bb) & (np.expm1(m) >= cc) & (br >= .75) & ok; e = []; lz = -99
    for i in np.where(fl)[0]:
        if i - lz >= 10: e.append(i); lz = i
    e = np.array(e); T = K.index; print(f"== Fenster {w} T: {len(e)} Faelle | je Jahr {pd.Series(T[e].year).value_counts().sort_index().to_dict()} | Coins typisch {np.expm1(m.iloc[e].median())*100:+.1f}%, Bitcoin 30 T davor {np.expm1((b.shift(w)-b.shift(w+30)).iloc[e].median())*100:+.1f}% ({((b.shift(w)-b.shift(w+30)).iloc[e]<0).sum()}/{len(e)} im Minus)")
    print("   ", " ".join(f"{T[i]:%y-%m-%d}" for i in e)); SH = rg.integers(100, len(T) - 100, 2000); rk = X.rank(axis=1, pct=True)
    for h in (1, 3, 7, 20, 60):
        f = K.shift(-h - 1) - K.shift(-1); a = f.median(axis=1); g = b.shift(-h - 1) - b.shift(-1); s = f.where(rk >= .8).median(axis=1) - f.where(rk <= .2).median(axis=1); o = []
        for nm, y in (("Coins", a), ("Bitcoin", g), ("Coins gegen Bitcoin", a - g), ("Laeufer gegen Nachzuegler", s)):
            v = y.to_numpy(); q = v[e]; q = q[~np.isnan(q)]; W = np.array([np.nanmean(v[(e + k) % len(v)]) for k in SH]); p = np.mean(abs(W - W.mean()) >= abs(q.mean() - W.mean())); o.append(f"{nm} {q.mean()*100:+.1f}% ({(q>0).sum()}/{len(q)}, sonst {np.nanmean(v>0):.0%}) p{p:.2f}")
        print(f"     {h:2d} T danach: " + " | ".join(o))
    tief = (b - b.rolling(365, min_periods=200).max()).iloc[e] <= np.log(.6)
    for nm, u in (("Bitcoin > 40 % unter Jahreshoch", tief.to_numpy()), ("sonst", ~tief.to_numpy())): y = (K.shift(-21) - K.shift(-1)).median(axis=1).iloc[e[u]].dropna(); z = y - (b.shift(-21) - b.shift(-1)).iloc[e[u]].reindex(y.index); print(f"     davon {nm}: {u.sum()} Faelle, 20 T Coins {(y>0).sum()}/{len(y)} im Plus, typisch {np.expm1(y.median())*100 if len(y) else 0:+.1f}%, besser als Bitcoin {(z>0).sum()}/{len(z)}")

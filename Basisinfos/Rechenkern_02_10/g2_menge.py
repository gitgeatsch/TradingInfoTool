"""g2 Konzeptpruefung - S7 Lage bestimmt die Menge, S8 Hebel-Signal je Episode. Vorab: Nachtrag 3"""
import re, sqlite3, io, contextlib, numpy as np, pandas as pd
with contextlib.redirect_stdout(io.StringIO()):
    _t = open("Basisinfos/Rechenkern_02_10/g2_lageregel.py", encoding="utf-8").read(); exec(_t[:_t.index("EP = [(1927")])
rg = np.random.default_rng(11)
print("== S7 Lage bestimmt die Menge"); ALLE = []
for kl, ns in KL.items():
    f = 365 if kl == "Krypto" else 252; A = pd.concat([bau(n, kl == "Krypto") for n in ns]); J = A.index.year; X = []
    for j in range(max(1990, J.min() + 5), 2027):
        v, h = A[J < j], A[J == j].copy()
        if len(v) < 1000 or not len(h): continue
        g0 = gu(v.Trend, f); fa = [1. if (v.L == k).sum() < 250 or not g0 > .05 else float(np.clip(np.nan_to_num(gu(v.Trend[v.L == k], f)) / g0, 0, 2)) for k in range(4)]; h["m"] = h.Trend * h.L.map(dict(enumerate(fa))).fillna(1); X.append(h)
    X = pd.concat(X); D = X.groupby(level=0)[["m", "Trend", "Halten"]].mean(); D = D / D.std() * .01; d = (D.m - D.Trend).to_numpy() * 100 * np.sqrt(f); m = len(d) // 90; B = d[:m * 90].reshape(m, 90).mean(1); b = [rg.choice(B, m).mean() for _ in range(4000)]; ALLE.append(pd.Series(B, D.index[89:m * 90:90]))
    print(f"   {kl:16s} ab {D.index[0].year}: Guete {gu(D.m,f):+.2f} Trend {gu(D.Trend,f):+.2f} Halten {gu(D.Halten,f):+.2f} | Unterschied zum Trend {d.mean():+.2f} [{np.percentile(b,2.5):+.2f};{np.percentile(b,97.5):+.2f}] | ab 2015 {gu(D.m['2015':],f):+.2f}/{gu(D.Trend['2015':],f):+.2f} ab 2023 {gu(D.m['2023':],f):+.2f}/{gu(D.Trend['2023':],f):+.2f} | Faktoren 2026 " + " ".join(f"{l} {x:.2f}" for l, x in zip(LN, fa)))
print("== S8 Hebel-Signal: Einstieg bei Trend >= 3/4, Ausstieg bei <= 1/2 oder 60 Tagen")
bp = Z["Bitcoin"].asfreq("D").ffill(); dd = bp / bp.cummax() - 1; seit = (bp.index - pd.DatetimeIndex(bp.index.to_series().where(dd == 0).ffill())).days; BL = pd.Series(np.where((dd <= -.4) & (seit < 365), 0, np.where(dd <= -.4, 1, 2)), bp.index); NA = ["Absturz", "Bodenphase", "Aufstieg/uebrig"]
zy = lambda d: next(a for a, b in (("bis 2013-12", "2013-12-04"), ("bis 2017-12", "2017-12-16"), ("bis 2021-11", "2021-11-08"), ("bis 2025-10", "2025-10-06"), ("seit 2025-10", "2030")) if d < pd.Timestamp(b))
def epi(x):
    t = trend(x).to_numpy(); c = x.to_numpy(); o = []; i = 366
    while i < len(c) - 2:
        if t[i] >= .75 and t[i - 1] < .75:
            k = i + 1
            while k < min(i + 60, len(c) - 2) and t[k] > .5: k += 1
            e, a = i + 1, k + 1; o.append((x.index[i], a - e, c[a] / c[e] - 1, c[e:a + 1].min() / c[e] - 1)); i = k
        i += 1
    o = pd.DataFrame(o, columns=["d", "n", "r", "t"]); o["d"] = pd.to_datetime(o.d); o["L"] = BL.reindex(o.d).to_numpy(); o["z"] = [zy(d) for d in o.d]; return o
def zeig(nm, x, o):
    c = x.to_numpy(); L = BL.reindex(x.index).to_numpy()
    for k in (0, 1, 2):
        q = o[o.L == k]
        if len(q) < 3: print(f"   {nm:9s}{NA[k]:16s} n{len(q)} zu wenige"); continue
        pl = np.where(L[367:-62] == k)[0] + 367; nu = np.array([np.mean([c[s + h] / c[s] - 1 for s, h in zip(rg.choice(pl, len(q)), q.n)]) for _ in range(3000)]); b = [rg.choice(q.r, len(q)).mean() for _ in range(3000)]; net = 2 * q.r - .0038 * 2 - .0018 * q.n
        print(f"   {nm:9s}{NA[k]:16s} n{len(q):3d} Treffer {(q.r>0).mean():.0%} Mittel {q.r.mean()*100:+.1f}% [{np.percentile(b,2.5)*100:+.1f};{np.percentile(b,97.5)*100:+.1f}] typisch {q.r.median()*100:+.1f}% Nullpunkt {nu.mean()*100:+.1f}% (p {np.mean(nu>=q.r.mean()):.2f}) | tiefster typ {q.t.median()*100:.0f}% schlimmster {q.t.min()*100:.0f}% | Dauer {q.n.median():.0f} T | Hebel 2 nach Kosten {net.mean()*100:+.1f}% | " + " ".join(f"{z}: {g.r.mean()*100:+.0f}% ({(g.r>0).sum()}/{len(g)})" for z, g in q.groupby("z")))
zeig("Bitcoin", bp, epi(bp)); ep = Z["Ethereum"].asfreq("D").ffill(); zeig("Ethereum", ep, epi(ep))
k = pd.read_sql("select symbol,date,close from price_history_ohlc where assetklasse like '%rypto%'", sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True), parse_dates=["date"]).drop_duplicates(["symbol", "date"], keep="last")[lambda a: a.date <= ENDE]
aus = re.compile(r"^(BTC|ETH|USDC|BUSD|TUSD|USDP|PAX|DAI|FDUSD|EUR|GBP|AUD|USDT|UST|USTC|PAXG|WBTC|WBETH|SUSD|AEUR|EURI|USD1|XUSD|BFUSD|USDE)([-/]?USD[T]?)?$"); O = []
for s, g in k.groupby("symbol"):
    if aus.match(s) or len(g) < 430: continue
    x = g.set_index("date").close.sort_index().asfreq("D").ffill(); e = epi(x)
    if len(e): # Nullpunkt: mittlerer Ertrag gleicher Dauer an allen Tagen derselben Lage dieses Coins
        c = x.to_numpy(); L = BL.reindex(x.index).to_numpy(); e["o"] = [np.mean(c[pl + h] / c[pl] - 1) if len(pl) else np.nan for h, kk in zip(e.n, e.L) for pl in [np.where(L[:-h] == kk)[0]]]; e["s"] = s; O.append(e)
O = pd.concat(O).replace([np.inf, -np.inf], np.nan).dropna(subset=["r", "o"]); O["r"] = O.r.clip(upper=3); O["o"] = O.o.clip(upper=3)
for kk in (0, 1, 2):
    q = O[O.L == kk]; m = q.groupby(q.d.dt.to_period("M")).agg(r=("r", "mean"), o=("o", "mean"), z=("z", "first")); b = [rg.choice(m.r, len(m)).mean() for _ in range(3000)]; bu = [rg.choice(m.r - m.o, len(m)).mean() for _ in range(3000)]
    print(f"   Coins    {NA[kk]:16s} n{len(q)} in {len(m)} Monaten, Treffer {(q.r>0).mean():.0%}, Monatsmittel {m.r.mean()*100:+.1f}% [{np.percentile(b,2.5)*100:+.1f};{np.percentile(b,97.5)*100:+.1f}] gegen Nullpunkt {(m.r-m.o).mean()*100:+.1f} [{np.percentile(bu,2.5)*100:+.1f};{np.percentile(bu,97.5)*100:+.1f}] typisch {q.r.median()*100:+.1f}% | " + " ".join(f"{z}: {g.r.mean()*100:+.0f}% ({(g.r>0).sum()}/{len(g)})" for z, g in m.groupby("z")))
print("   je Jahr Signale Bitcoin", epi(bp).groupby(lambda i: epi(bp).d.dt.year[i]).size().to_dict())

"""g2 Konzeptpruefung - Z: 4-Jahres-Zyklus. Vorab: Vorabfestlegung_Konzeptpruefung_19_12.md"""
import numpy as np, pandas as pd
from g2_basis import *
p, q, mv, rp = bodenmass("btc"); l = np.log(p); rg = np.random.default_rng(1)
def wenden(x, hoch, w=500, rand=300):
    x = np.asarray(x); s = pd.Series(x if hoch else -x); m = s.rolling(2 * w + 1, center=True, min_periods=rand + 1).max(); i = np.where((s == m) & (np.arange(len(s)) >= rand) & (np.arange(len(s)) < len(s) - rand))[0]; return i
def tiefs(x, ih): return np.array([a + int(np.argmin(np.asarray(x)[a:b])) for a, b in zip(ih, ih[1:])], int)
r = l.diff().fillna(0).to_numpy(); n = len(r); V = np.array_split(np.arange(n), 4)
def welt():
    o = []
    for v in V:
        k = len(v) // 60 + 1; st = rg.integers(v[0], v[-1] - 59, k); o.append(np.concatenate([r[a:a + 60] for a in st])[:len(v)])
    return np.concatenate(o)
W = [welt() for _ in range(2000)]
print("== Z1 Regelmaessigkeit")
for hoch in (True, False):
    i = wenden(l, True) if hoch else tiefs(l, wenden(l, True)); d = np.diff(i); cv = d.std() / d.mean(); print("Hochs" if hoch else "Tiefs", [f"{p.index[a].date()} {p.iloc[a]:.0f}" for a in i], "Abstaende", d.tolist(), f"mittel {d.mean():.0f} Streuung {cv:.1%}")
    z = [np.diff(wenden(x, True) if hoch else tiefs(x, wenden(x, True))) for x in (np.cumsum(w) for w in W)]; tr = np.array([len(x) >= len(d) and x.std() / x.mean() <= cv for x in z]); a4 = np.array([len(x) >= len(d) and x.std() / x.mean() <= .10 and abs(x.mean() - 1461) < 120 for x in z])
    if hoch: print(f"   nur die letzten drei Abstaende: Streuung {d[-3:].std()/d[-3:].mean():.1%}; Welten mit drei aufeinanderfolgenden so gleichen {np.mean([any(y.std()/y.mean() <= d[-3:].std()/d[-3:].mean() for y in (x[k:k+3] for k in range(len(x)-2))) for x in z]):.2%}")
    cva = [x.std() / x.mean() for x in z if len(x) >= len(d)]; print(f"   Welten: typisch {np.median([len(x)+1 for x in z]):.0f} Wenden, Abstand {np.median([x.mean() for x in z if len(x)]):.0f} T, Streuung Median {np.median(cva):.0%}; mindestens so regelmaessig {tr.mean():.2%}; regelmaessig UND rund 4 Jahre {a4.mean():.2%}")
print("== Z2 Jahr nach Halving")
H = HALV + [HALV[-1] + pd.Timedelta(days=1456)]
def phase(idx, per=1461, t0=HALV[0]): return ((idx - t0).days.to_numpy() % per) / per
tab = {}
for a, b in zip(HALV, H[1:]):
    L = (b - a).days
    for k in range(4):
        s, e = a + pd.Timedelta(days=int(L * k / 4)), a + pd.Timedelta(days=int(L * (k + 1) / 4)); e = min(e, p.index[-1]); tab[(a.year, k + 1)] = np.nan if s >= e else p[e] / p[s] - 1
print((pd.Series(tab).unstack() * 100).round(0).to_string())
def staerke(x, per):
    b = (((np.arange(n) - (HALV[0] - p.index[0]).days) % per) / per * 8).astype(int); m = np.bincount(b, x, 8) / np.maximum(np.bincount(b, minlength=8), 1); return m.var() * 1e6
xr = r - np.concatenate([np.full(len(v), r[v].mean()) for v in V]); PE = np.arange(730, 2193, 73); S0 = np.array([staerke(xr, a) for a in PE]); W0 = np.array([[staerke(w - np.concatenate([np.full(len(v), w[v].mean()) for v in V]), a) for a in PE] for w in W[:600]])
for a, s, o in zip(PE, S0, W0.T): print(f"   Periode {a/365.25:.1f} J Staerke {s:.2f} Zufall 50/95% {np.median(o):.2f}/{np.percentile(o,95):.2f} p {np.mean(o>=s):.3f}")
s4 = staerke(xr, 1461); o4 = [staerke(w - np.concatenate([np.full(len(v), w[v].mean()) for v in V]), 1461) for w in W]; print(f"   genau 4 Jahre: {s4:.2f}, p {np.mean(np.array(o4)>=s4):.3f}; bestes irgendeiner Periode p {np.mean(W0.max(1)>=S0.max()):.3f}")
q90 = l.shift(-90) - l; b = pd.Series((phase(p.index) * 4).astype(int), p.index); g = q90[HALV[0]:].dropna(); print(f"   Phase erklaert {1 - (g - g.groupby(b[g.index]).transform('mean')).var()/g.var():.0%} der 90-Tage-Ertraege (im Nachhinein)")
print("   Schwankungsbreite je Zyklus (Tief->Hoch, Hoch->Tief):"); ih = wenden(l, True); it = tiefs(l, ih); al = sorted([(i, "H") for i in ih] + [(i, "T") for i in it]); print("   ", [f"{p.index[a].date()}->{p.index[c].date()} {p.iloc[c]/p.iloc[a]-1:+.0%} ({c-a} T)" for (a, _), (c, _) in zip(al, al[1:])], f"| seit letztem Hoch tiefster Schluss {p[p.index[ih[-1]]:].min()/p.iloc[ih[-1]]-1:.0%} am {p[p.index[ih[-1]]:].idxmin().date()} ({(p[p.index[ih[-1]]:].idxmin()-p.index[ih[-1]]).days} T)")
print("== Z3a neue Menge je Jahr in % der Umlaufmenge"); c = pd.read_sql("select tag,SplyCur s from tag where asset='btc'", sqlite3.connect("file:data/_spot/coinmetrics.db?mode=ro", uri=True), parse_dates=["tag"]).set_index("tag").s
for a, b_ in zip(HALV, H[1:]): x = c[a:min(b_, c.index[-1])]; print(f"   ab {a.date()}: {(x.iloc[-1]/x.iloc[0]-1)*365.25/len(x):.2%} je Jahr, in Geld je Tag {(x.diff()*p.reindex(x.index)).mean()/1e6:.0f} Mio. USD")
print("== Z3b andere Maerkte: Ertrag je Kalenderjahr-Art (1 = nach US-Wahl, 2 = Zwischenwahl, 3 = Jahr davor, 4 = Wahljahr)")
for nm in ("Bitcoin", "Ethereum", "Nasdaq", "Aktien USA gesamt", "Halbleiter/KI", "Kupfer", "Gold", "Aktien Schwellenlaender", "Aktien Japan"):
    x = Z[nm]; y = np.log(x).groupby(x.index.year).last().diff().dropna(); y = y[y.index < 2027]; k = (y.index - 1) % 4 + 1
    for ab in (1900, 2012):
        yy, kk = y[y.index >= ab], k[y.index >= ab]; print(f"   {nm:26s} ab {yy.index[0]}: " + " | ".join(f"Art {a}: {np.expm1(yy[kk==a].mean())*100:+.0f}% ({(yy[kk==a]>0).sum()}/{(kk==a).sum()})" for a in (1, 2, 3, 4)))
x = np.log(Z["Aktien USA gesamt"]); y = x.resample("QE").last().diff().dropna(); ka = (y.index.year - 1) % 4 + 1; nl = []
m_ = ((ka == 2) & (y.index.quarter <= 3)); g_ = ((ka == 2) & (y.index.quarter == 4)) | ((ka == 3) & (y.index.quarter <= 2)); d0 = y[g_].mean() - y[m_].mean()
jb = np.arange(len(y)) // 4
for _ in range(5000): yy = y.to_numpy()[np.argsort(rg.random(jb.max() + 1)[jb] * 1e6 + np.arange(len(y)) * 1e-3)]; nl.append(yy[g_].mean() - yy[m_].mean())
print(f"   US-Aktien 1926-: Quartal in Zwischenwahljahr Q1-Q3 {y[m_].mean()*100:+.1f}% (n{m_.sum()}), danach Q4 bis Q2 {y[g_].mean()*100:+.1f}% (n{g_.sum()}); Unterschied {d0*100:.1f} p {np.mean(np.array(nl)>=d0):.4f}; ab 1975 {(y[g_&(y.index.year>=1975)].mean()-y[m_&(y.index.year>=1975)].mean())*100:+.1f}, ab 2002 {(y[g_&(y.index.year>=2002)].mean()-y[m_&(y.index.year>=2002)].mean())*100:+.1f}")
print("   Geld und Konjunktur, mittlere 12-Monats-Aenderung je Halving-Jahr"); fp = pd.Series(np.minimum((phase(p.index) * 4).astype(int) + 1, 4), p.index)[HALV[0]:]
for nm in ("Geldmenge M2 USA", "Netto-Liquiditaet USA", "Fruehindikator G7", "Leitzins USA", "Dollar breit", "Zins USA 2J"):
    x = IND[nm]; x = (np.log(x) - np.log(x.shift(365))) * 100 if ART[nm] == "wachstum" else x - x.shift(365); g = x.reindex(fp.index); print(f"   {nm:24s}" + " ".join(f"J{k}: {g[fp==k].mean():+.1f}" for k in (1, 2, 3, 4)))
w = pd.DataFrame(dict(b=np.log(p), n=np.log(Z["Nasdaq"]).reindex(p.index).ffill())).resample("W").last().diff().dropna(); be = w.b.rolling(104, min_periods=52).cov(w.n) / w.n.rolling(104, min_periods=52).var(); re_ = (w.b - be.shift() * w.n).dropna(); j = np.minimum((phase(re_.index) * 4).astype(int) + 1, 4)
print("== Z3c Bitcoin je Halving-Jahr, Wochenertrag hochgerechnet: " + " ".join(f"J{k}: {w.b.reindex(re_.index)[j==k].mean()*52*100:+.0f}% ohne Nasdaq-Anteil {re_[j==k].mean()*52*100:+.0f}%" for k in (1, 2, 3, 4)), f"| Beta je Epoche " + " ".join(f"{a}-{b}: {w[str(a):str(b)].b.cov(w[str(a):str(b)].n)/w[str(a):str(b)].n.var():.2f}" for a, b in ((2012, 2016), (2017, 2019), (2020, 2022), (2023, 2026))))
print("== Z4 vorwaerts"); I = [p.index[i] for i in ih]; T = [p.index[i] for i in it]; print("   Hochs", [x.date().isoformat() for x in I], "Tiefs", [x.date().isoformat() for x in T]); ht, th = [], []
for a in I:
    f = [t for t in T if t > a]
    if ht: pr = a + pd.Timedelta(days=int(np.mean(ht))); wahr = f[0] if f else None; print(f"   Tief nach Hoch {a.date()}: vorhergesagt {pr.date()}" + (f", war {wahr.date()} ({(pr-wahr).days:+d} T), Kurs am Termin {p.asof(pr)/p[wahr]-1:+.0%} ueber dem Tief, 12 Monate spaeter {p.asof(pr+pd.Timedelta(days=365))/p.asof(pr)-1:+.0%}" if wahr is not None else f", Kurs am Termin {p.asof(pr):.0f}, Spanne aus frueheren {min(ht)}-{max(ht)} T = {(a+pd.Timedelta(days=min(ht))).date()} bis {(a+pd.Timedelta(days=max(ht))).date()}"))
    if f: ht.append((f[0] - a).days)
for a in T:
    f = [t for t in I if t > a]
    if th and f: pr = a + pd.Timedelta(days=int(np.mean(th))); print(f"   Hoch nach Tief {a.date()}: vorhergesagt {pr.date()}, war {f[0].date()} ({(pr-f[0]).days:+d} T), Kurs am Termin {p.asof(pr)/p[f[0]]-1:+.0%} unter dem Hoch")
    if f: th.append((f[0] - a).days)
print("== Z5 Hebel nach dem Boden"); t = trend(p); dd = p / p.cummax() - 1; E = []; scharf = False; zone = False
for d in p.index[500:]:
    if dd[d] <= -.5 and t[d] <= .25: scharf = True
    if scharf and t[d] >= .5: E.append((d, "Bestaetigung")); scharf = False
    if not zone and q[d] <= .2: E.append((d, "Bodenzone")); zone = True
    elif zone and q[d] > .5: zone = False
for d, a in E:
    i = p.index.get_loc(d) + 1
    if i + 1 >= len(p): continue
    z = [f"{h}T " + (f"{p.iloc[i+h]/p.iloc[i]-1:+.0%} (tief {p.iloc[i:i+h+1].min()/p.iloc[i]-1:.0%})" if i + h < len(p) else f"offen {p.iloc[-1]/p.iloc[i]-1:+.0%} (tief {p.iloc[i:].min()/p.iloc[i]-1:.0%})") for h in (30, 90, 180)]; print(f"   {a:13s}{d.date()} Kurs {p.iloc[i]:.0f}, seit Hoch {dd[d]:.0%}, q {q[d]:.2f}: " + " | ".join(z))
print("   Stand 30.11.2026: q", round(float(q.iloc[-1]), 2), "Trend", t.iloc[-1], "MVRV (fortgeschrieben)", round(float(mv.iloc[-1]), 2), "Realized Price", round(float(rp.iloc[-1])), "Rueckgang", f"{dd.iloc[-1]:.0%}", "| q-Verlauf", {str(d.date()): round(float(q[d]), 2) for d in pd.date_range("2026-05-31", "2026-11-30", freq="ME")})

print("== Z7"); y = l.groupby(l.index.year).last().diff().dropna(); v = y[y < 0].index.tolist(); from math import comb
print("   Verlustjahre", {int(a): f"{np.expm1(y[a])*100:+.0f}%" for a in v}, "von", len(y), "Jahren ab", y.index[0]); zw = [a for a in y.index if (a - 1) % 4 == 1]; k = sum(a in v for a in zw); print(f"   Zwischenwahljahre im Minus {k} von {len(zw)}; Zufall {comb(len(y)-len(zw), len(v)-k)/comb(len(y), len(v)):.2%}, mal 4 fuer freie Wahl der Art {4*comb(len(y)-len(zw), len(v)-k)/comb(len(y), len(v)):.2%}")
print("== Z6 Trendbestaetigung nach grossem Rueckgang, nach Zeit seit dem Hoch")
def faelle(x, gr, tage, seit=None):
    t = trend(x, tage); dd = x / x.cummax() - 1; rec = x.index.to_series().where(dd == 0).ffill(); o = []; sch = False; lz = pd.Timestamp("1900-01-01")
    for d in x.index[tage[-1] + 1:-1]:
        if dd[d] <= gr and t[d] <= .25: sch = True
        if sch and t[d] >= .5:
            sch = False
            if (d - lz).days >= 30:
                lz = d; i = x.index.get_loc(d) + 1; s = (d - (seit.asof(d) if seit is not None else rec[d])).days; f = len(x) / ((x.index[-1] - x.index[0]).days / 365.25) / 365.25
                a = lambda h: (x.iloc[i + int(h * f)] / x.iloc[i] - 1, x.iloc[i:i + int(h * f) + 1].min() / x.iloc[i] - 1) if i + int(h * f) < len(x) else (np.nan, np.nan); o.append((d, s) + a(90) + a(180))
    return pd.DataFrame(o, columns=["d", "s", "e90", "t90", "e180", "t180"])
bh = p.index.to_series().where(p == p.cummax()).ffill()
def zeig(n, f):
    for a, g in ((f"{n} unter 1 Jahr seit Hoch", f[f.s < 365]), (f"{n} ueber 1 Jahr", f[f.s >= 365])):
        g = g.dropna(subset=["e180"])
        if len(g): print(f"   {a:46s} n{len(g):4d} 90T typ {g.e90.median():+.0%} im Plus {(g.e90>0).sum()}/{len(g)} | 180T typ {g.e180.median():+.0%} im Plus {(g.e180>0).sum()}/{len(g)} | tiefster typ {g.t180.median():.0%} schlimmster {g.t180.min():.0%} | je Jahr " + " ".join(f"{j}:{(q.e180>0).sum()}/{len(q)}" for j, q in g.groupby(g.d.dt.year)))
def grund(n, x, seit):
    dd = x / x.cummax() - 1; s = (x.index - pd.DatetimeIndex(seit.reindex(x.index, method="ffill"))).days; e = x.shift(-181) / x.shift(-1) - 1
    for a, m in (("unter 1 Jahr", s < 365), ("ueber 1 Jahr", s >= 365)):
        q = e[(dd <= -.4) & m].dropna(); t_ = trend(x).reindex(q.index); print(f"   Grundquote {n} {a}, jeder Tag mit Rueckgang ueber 40 %: n{len(q)} typ {q.median():+.0%} im Plus {(q>0).mean():.0%} | davon Trend 0-1 von 4: {(q[t_<=.25]>0).mean():.0%} typ {q[t_<=.25].median():+.0%}, Trend 2-4: {(q[t_>=.5]>0).mean():.0%} typ {q[t_>=.5].median():+.0%}")
grund("Bitcoin", p, bh); grund("Ethereum", Z["Ethereum"].asfreq("D").ffill(), bh)
zeig("Bitcoin", faelle(p, -.5, (30, 91, 182, 365))); e = Z["Ethereum"].asfreq("D").ffill(); zeig("Ethereum", faelle(e, -.5, (30, 91, 182, 365), bh))
k = pd.read_sql("select symbol,date,close from price_history_ohlc where assetklasse like '%rypto%'", sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True), parse_dates=["date"]).drop_duplicates(["symbol", "date"], keep="last")[lambda a: a.date <= ENDE]; import re
aus = re.compile(r"^(BTC|ETH|USDC|BUSD|TUSD|USDP|PAX|DAI|FDUSD|EUR|GBP|AUD|USDT|UST|USTC|PAXG|WBTC|WBETH|SUSD|AEUR|EURI|USD1|XUSD|BFUSD|USDE)([-/]?USD[T]?)?$"); o = []
for s, g in k.groupby("symbol"):
    if aus.match(s) or len(g) < 560: continue
    f = faelle(g.set_index("date").close.sort_index().asfreq("D").ffill(), -.5, (30, 91, 182, 365), bh); f["n"] = s; o.append(f)
o = pd.concat([x for x in o if len(x) and len(x.columns) == 7]); o["d"] = pd.to_datetime(o.d); zeig("Einzelcoins", o)
for a, g in (("unter", o[o.s < 365]), ("ueber", o[o.s >= 365])):
    g = g.dropna(subset=["e180"]); m = g.groupby(g.d.dt.to_period("M")).e180.agg(["median", "size"]); print(f"   Einzelcoins {a} 1 Jahr, je Kalendermonat gleich gewichtet: {len(m)} Monate, typ {m['median'].median():+.0%}, Monate im Plus {(m['median']>0).sum()}")
o = []
for n_, x in Z.items():
    if n_ in ("Bitcoin", "Ethereum", "Altcoins (Schnitt)"): continue
    f = faelle(x, -.3, (21, 63, 126, 252)); f["n"] = n_; o.append(f); zeig(n_, f)
o = pd.concat(o); o["d"] = pd.to_datetime(o.d); zeig("ALLE uebrigen Maerkte", o)

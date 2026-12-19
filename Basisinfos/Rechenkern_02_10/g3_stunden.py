"""g3 E8 Stundenreaktion auf Fed und Inflation, E9 Tabelle selber Tag. Vorab: Vorabfestlegung_Ereignis_Reaktion_19_12.md Nachtrag 1"""
import sqlite3, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import g3_ereignis as g
rg = np.random.default_rng(31); c = sqlite3.connect("file:data/_hist/stundenkurse.db?mode=ro", uri=True); ta = [x[0] for x in c.execute("select name from sqlite_master where type='table'")]; print("Tabellen", ta, [c.execute(f"pragma table_info('{t}')").fetchall() for t in ta][:2])
sp = {t: [x[1] for x in c.execute(f"pragma table_info('{t}')")] for t in ta}; tb = next(t for t in ta if any(s in sp[t] for s in ("close", "c", "schluss"))); s_ = next(s for s in sp[tb] if s in ("symbol", "sym")); z_ = next(s for s in sp[tb] if s in ("ts", "zeit", "stunde", "open_time", "datum", "date", "t")); k_ = next(s for s in sp[tb] if s in ("close", "c", "schluss"))
d = pd.read_sql(f"select {s_} s,{z_} z,{k_} k from {tb}", c); d["z"] = pd.to_datetime(d.z, unit="ms") if pd.api.types.is_integer_dtype(d.z) and d.z.max() > 1e12 else pd.to_datetime(d.z, unit="s") if pd.api.types.is_numeric_dtype(d.z) else pd.to_datetime(d.z); K = d.drop_duplicates(["z", "s"]).pivot(index="z", columns="s", values="k").sort_index()[:"2026-11-30 23:00"]; K = K.reindex(pd.date_range(K.index[0], K.index[-1], freq="h")); print("Stunden", K.index[0], K.index[-1], K.shape)
b, e = [next(x for x in K.columns if x.replace("USDT", "") == y) for y in ("BTC", "ETH")]; P = np.log(K); r = P.diff().clip(-.5, .5); S = pd.DataFrame({"Bitcoin": P[b], "Ethereum": P[e], "Korb": r.drop(columns=[b, e]).mean(axis=1).cumsum()})
cpi = pd.read_csv("data/_ra/m9_cpi_termine.csv", parse_dates=["datum"]).datum; cpi = cpi[~cpi.isin(pd.to_datetime(["2023-02-10", "2024-02-09"]))]   # reine Revisionstage
utc = lambda ds, hh: pd.DatetimeIndex([pd.Timestamp(f"{x.date()} {hh}", tz="America/New_York").tz_convert("UTC").tz_localize(None) for x in ds])
# Kerze z traegt den Schluss der Stunde z..z+1: Preis unmittelbar vor T = Schluss der Kerze, die bei T endet
def preis(n, T): return S[n].reindex(T - pd.Timedelta(hours=1)).to_numpy()
SONDER = {"2020-03-03": pd.Timestamp("2020-03-03 15:00"), "2020-03-16": pd.Timestamp("2020-03-15 21:00")}   # 10:00 NY; Sonntag 17:00 NY
wt = pd.bdate_range("2019-06-10", "2026-11-25")
for nm, ds, hh in (("Fed 14:00 NY", [x for x in g.FED if x >= pd.Timestamp("2019-06-10")], "14:00"), ("US-Inflation 08:30 NY", [x for x in cpi if x < pd.Timestamp("2026-11-26")], "08:30")):
    T = utc(ds, hh).ceil("h") if hh == "14:00" else utc(ds, hh).floor("h"); T = pd.DatetimeIndex([SONDER.get(str(x.date()), y) if hh == "14:00" else y for x, y in zip(ds, T)]); T0 = utc([x for x in wt if x >= min(ds) and x not in set(ds)], hh); T0 = T0.ceil("h") if hh == "14:00" else T0.floor("h"); off = 2 if hh == "14:00" else 3; print("==", nm, len(T))
    for n in S:
        for lab, t in (("Ereignis", T), ("andere Werktage", T0)):
            a = preis(n, t); m = preis(n, t + pd.Timedelta(hours=off)); e1 = m - a; o = []
            for h in (6, 24, 72):
                y = (preis(n, t + pd.Timedelta(hours=off + h)) - m) * np.sign(e1); q = np.isfinite(y); gr = q & (np.abs(e1) >= np.nanmedian(np.abs(e1))); bs = [rg.choice(y[q], q.sum()).mean() for _ in range(3000)]; o.append(f"{h}h {np.mean(y[q])*100:+.2f}% [{np.percentile(bs,2.5)*100:+.2f};{np.percentile(bs,97.5)*100:+.2f}] weiter {(y[q]>0).mean():.0%} | grosse {np.mean(y[gr])*100:+.2f}% weiter {(y[gr]>0).mean():.0%}")
            print(f"   {n:9s}{lab:16s} n{np.isfinite(e1).sum():4d} erste {off}h Betrag typ {np.nanmedian(np.abs(e1))*100:.2f}% | " + " || ".join(o))
T9 = pd.DatetimeIndex([SONDER.get(str(x.date()), y) for x, y in zip(g.FED, utc(g.FED, "14:00").ceil("h"))]); s9 = g.z2.to_numpy()[g.BD.get_indexer(g.FED)]
print("== E9b Krypto NUR ab Entscheid bis 24 UTC, ab 06/2019")
for n in S:
    e1 = preis(n, T9.normalize() + pd.Timedelta(days=1)) - preis(n, T9); print(f"   {n:9s}" + " · ".join(f"{l} {(e1[m]>0).sum()}/{m.sum()} ({e1[m].mean()*100:+.1f}%)" for l, q in (("straffer", s9 >= .5), ("erwartet", abs(s9) < .5), ("lockerer", s9 <= -.5)) for m in [q & np.isfinite(e1)]))
print("== E9c gleiche Zinstage OHNE Fed, ab 2012")
nf = ~g.BD.isin(g.FED) & (g.BD >= "2012"); zz = g.z2.to_numpy()
for n in ("Bitcoin", "Gold", "Staatsanleihen USA 10J", "Aktien USA gesamt", "Aktien Schwellenlaender"): print(f"   {n:26s}" + " · ".join(f"{l} {(x>0).mean():.0%} (n{len(x)})" for l, q in (("straffer", zz >= .5), ("erwartet", abs(zz) < .5), ("lockerer", zz <= -.5)) for x in [g.R[n][nf & q].dropna()]))
print("== E9 Fed-Tag und Folgetag: steigt der Kurs? k von n"); i = g.BD.get_indexer(g.FED); su = g.z2.to_numpy()[i]
for n in g.MK:
    o = []
    for ab in ("2012", "2020"):
        for l, m in (("straffer", su >= .5), ("erwartet", abs(su) < .5), ("lockerer", su <= -.5)):
            q = m & (g.FED >= ab); x = (g.R[n].shift(-1) if n in ("Kupfer", "Oel WTI") else g.R[n]).iloc[i[q]].dropna(); y = (g.R[n] + g.R[n].shift(-1)).iloc[i[q]].dropna(); o.append(f"{l} {(x>0).sum()}/{len(x)} ({x.mean()*100:+.1f}%), 2 Tage {(y>0).sum()}/{len(y)}")
        o.append("|| ab 2020:")
    print(f"   {n:26s} " + " · ".join(o[:-1]))

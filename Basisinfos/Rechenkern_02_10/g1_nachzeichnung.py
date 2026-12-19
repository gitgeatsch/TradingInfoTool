"""g1 Grossatlas - Nachzeichnung K: was haettest du gesehen? Beschreibung, kein Nachweis. Vorab: Nachtrag 7."""
import os, sys, sqlite3, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, g1_regelvorrat as V
P = pd.read_pickle("data/_g1/panel.pkl"); T = pd.read_pickle("data/_g1/stimmen.pkl")
con = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)


def faelle(sig, kurs, ein, aus):
    """Signal am Schluss von Tag t, Kauf/Verkauf zum Schluss t+1."""
    sig = sig.reindex(kurs.index); s, p = sig.to_numpy(), kurs.to_numpy(); o, an = [], None
    for t in range(len(p) - 1):
        if an is None and s[t] >= ein: an = t + 1
        elif an is not None and t >= an and s[t] < aus: o.append((an, t + 1, False)); an = None
    if an is not None: o.append((an, len(p) - 1, True))
    return pd.DataFrame([dict(von=kurs.index[a], bis=kurs.index[b], tage=(kurs.index[b] - kurs.index[a]).days, e=p[b] / p[a] - 1, tief=p[a:b + 1].min() / p[a] - 1, offen=f) for a, b, f in o])


def zeige(n, f, kurs, ab, liste=False):
    f = f[f.von >= ab] if len(f) else f
    if not len(f): return print(f"{n:32s} kein Fall seit {ab}")
    k = kurs[ab:]; J = (k.index[-1] - k.index[0]).days / 365.25; im = f.tage.sum() / (J * 365.25)
    print(f"{n:32s} seit {ab[:4]}: {len(f):3d} Faelle ({len(f)/J:.1f}/Jahr), typisch {f.tage.median():.0f} Tage, im Markt {im:.0%} | im Plus {(f.e>0).sum()} von {len(f)} | typisch {f.e.median()*100:+.1f}% Mittel {f.e.mean()*100:+.1f}% schlechtester {f.e.min()*100:+.0f}% bester {f.e.max()*100:+.0f}% | tiefster Stand typ {f.tief.median()*100:.0f}% schlimmster {f.tief.min()*100:.0f}% | Kette {((1+f.e).prod()-1)*100:+.0f}% gegen Halten {(k.iloc[-1]/k.iloc[0]-1)*100:+.0f}%")
    if liste: print("      " + " · ".join(f"{a.von:%m/%y}-{a.bis:%m/%y} {a.e*100:+.0f}%" for a in f.itertuples()))


print("== Krypto, Stimmen: ein 50 %, aus unter 25 %")
for n, s in (("Bitcoin", "Bitcoin"), ("Ethereum", "Ethereum"), ("SOL", "SOL")):
    S = T[T.n == s].s
    if s in P["Z"]: p = P["Z"][s]
    else:
        q = pd.read_sql("select distinct symbol from price_history_ohlc where symbol like 'SOL%'", con).symbol.tolist(); s = [x for x in q if x in T.n.unique() or x in ("SOL", "SOLUSDT")][0]
        p = pd.read_sql("select date,close from price_history_ohlc where symbol=? order by date", con, params=[s], parse_dates=["date"]).drop_duplicates("date", keep="last").set_index("date").close[:"2026-11-30"]; S = T[T.n == s].s
    f = faelle(S, p, .5, .25); zeige(n, f, p, "2019-01-01", True); zeige(n, f, p, "2023-01-01")
g = []
for n, x in T.groupby("n"):
    if n in ("Bitcoin", "Ethereum"): continue
    p = pd.read_sql("select date,close from price_history_ohlc where symbol=? and assetklasse like '%rypto%' order by date", con, params=[n], parse_dates=["date"]).drop_duplicates("date", keep="last").set_index("date").close[:"2026-11-30"]
    f = faelle(x.s, p, .5, .25)
    if len(f): f["n"] = n; g.append(f)
g = pd.concat(g); g["j"] = g.von.dt.year; print("Alle Einzelcoins zusammen (Faelle ueberlappen stark, gleiche Marktphase)")
for j, q in g.groupby("j"): print(f"  {j}: {len(q):4d} Faelle in {q.n.nunique()} Coins, im Plus {(q.e>0).mean():.0%}, typisch {q.e.median()*100:+.1f}%, Mittel {q.e.mean()*100:+.1f}%, typ. Dauer {q.tage.median():.0f} T, tiefster Stand typ {q.tief.median()*100:.0f}%")
print("== Uebrige Maerkte, Trendanteil (1/3/6/12 Monate): ein ab 3 von 4, aus unter 2 von 4")
for kl, ns in V.KL.items():
    if kl == "Krypto": continue
    for n in ns:
        p = P["Z"][n]; l = np.log(p); t = sum((l > l.shift(x)).astype(float) for x in (21, 63, 126, 252)) / 4; t[l.shift(252).isna()] = np.nan
        f = faelle(t, p, .75, .5); ab = max(p.index[260], pd.Timestamp("1994-01-01")).strftime("%Y-%m-%d"); zeige(n, f, p, ab); zeige(n, f, p, "2023-01-01")

"""g1 Grossatlas - Messung H: haelt der Krypto-Befund aus G? Vorab: Nachtrag 2. Gleicher Vorrat, gleiche Auswahl wie g1_regelvorrat."""
import os, sys, sqlite3
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, g1_regelvorrat as V
from concurrent.futures import ProcessPoolExecutor


def coin(a):
    n, p = a
    if V.P is None: V.P = pd.read_pickle("data/_g1/panel.pkl")
    V.P["Z"][n] = p; V.KL["Krypto"].append(n); m = V.markt(n); V.KL["Krypto"].remove(n)
    del m["ers"], m["ein"], m["s2"]; m["W"] = np.nan_to_num(m["W"], nan=-1).astype("int8"); return m


def auswahl(ms):
    g0 = min(m["u0"] for m in ms) + 18; g1 = max(m["u0"] + len(m["nn"]) for m in ms); c = {}
    for G in range(g0, g1):
        ts = [np.nanmean(tt, 0) for m in ms if (tt := [t for f in (36, 96) if (t := V.note(m, G - 2, f)) is not None])]
        if ts: s = np.nanmean(ts, 0); s = np.where(np.isfinite(s), s, -99); c[G] = np.argsort(-s)[:52]
    return c


def anwenden(m, c):
    a = np.full(len(m["idx"]), np.nan)
    for G, o in c.items():
        q = np.where(m["g"] == G - m["u0"])[0]
        if len(q): x = m["W"][np.ix_(q, o)].astype(float); a[q] = np.where(x[:, 0] < 0, np.nan, x.mean(1))
    return a


def guete(x, ja): x = x[np.isfinite(x)]; return x.mean() / x.std() * np.sqrt(ja) if len(x) > 200 and x.std() > 0 else np.nan


if __name__ == "__main__":
    P = pd.read_pickle("data/_g1/panel.pkl"); rng = np.random.default_rng(11)
    with ProcessPoolExecutor(5) as ex: M = {m["n"]: m for m in ex.map(V.markt, [n for v in V.KL.values() for n in v])}
    print("H1 Auswahl gegen 500 Zufallsauswahlen gleicher Groesse"); C = {}
    for kl, ns in V.KL.items():
        ms = [M[n] for n in ns]; C[kl] = c = auswahl(ms); e = np.mean([guete(anwenden(m, c) * np.where(m["ok"], m["rn"], np.nan), m["ja"]) for m in ms])
        # Monatsertraege je Regel reichen fuer die Nullwelt nicht (Streuung je Tag) -> Tagesmatrix je Markt
        nu = []
        for _ in range(500):
            jahre = {}; z = {}
            for G in c: z[G] = jahre.setdefault(G // 12, rng.choice(1044, 52, replace=False))
            nu.append(np.mean([guete(anwenden(m, z) * np.where(m["ok"], m["rn"], np.nan), m["ja"]) for m in ms]))
            if len(nu) == 60 and np.mean(np.array(nu) >= e) > .2: break          # klar durchgefallen
        print(f"  {kl:16s} Guete {e:.3f} | Zufall Median {np.median(nu):.3f} 95% {np.percentile(nu,95):.3f} 98,75% {np.percentile(nu,98.75):.3f} max {max(nu):.3f} (n{len(nu)}) Anteil Zufall besser {np.mean(np.array(nu)>=e):.3f}", flush=True)
    k = pd.read_sql("select symbol,date,close from price_history_ohlc where assetklasse like '%rypto%'", sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True), parse_dates=["date"]).drop_duplicates(["symbol", "date"], keep="last")
    import re
    aus = re.compile(r"^(BTC|ETH|USDC|BUSD|TUSD|USDP|PAX|DAI|FDUSD|EUR|GBP|AUD|USDT|UST|USTC|PAXG|WBTC|AEUR|EURI|USD1|XUSD|BFUSD|USDE)([-/]?USD[T]?)?$")
    L = [(s, g.set_index("date").close.sort_index()) for s, g in k.groupby("symbol") if not aus.match(s) and len(g) > 560 + 500]
    with ProcessPoolExecutor(5) as ex: K = list(ex.map(coin, L, chunksize=8))
    c = C["Krypto"]; z = []; TT = []
    for m in K + [M["Bitcoin"], M["Ethereum"]]:
        a = anwenden(m, c); r = np.where(m["ok"], m["rn"], np.nan); l = np.log((P["Z"][m["n"]] if m["n"] in P["Z"] else dict(L)[m["n"]]))
        t = sum(((l - l.shift(x)) > 0).astype(float) for x in (30, 91, 182, 365)) / 4; t[l.shift(365).isna()] = np.nan; t = t.to_numpy()
        sch = np.where(m["W"][:, 0] < 0, np.nan, m["W"].astype(float).mean(1)); v = (m["idx"].year >= 2019) & np.isfinite(a) & np.isfinite(t) & np.isfinite(r)
        if v.sum() < 500: continue
        z.append((m["n"],) + tuple(guete(x[v], 365) for x in (a * r, t * r, sch * r, r)) + (a[v].mean(), (a * r)[v].mean() * 365e2, r[v].mean() * 365e2))
        d = pd.DataFrame({"s": a, "n": m["n"], "t": t}, m["idx"])
        for h in (1, 5, 10, 21): d[h] = (l.shift(-h) - l).to_numpy()
        d["tief"] = (l[::-1].rolling(5).min()[::-1].shift(-1) - l).to_numpy(); TT.append(d[v])
    z = pd.DataFrame(z, columns=["n", "auswahl", "trend", "schnitt", "halten", "einsatz", "ertrag", "ertrag_halten"]).set_index("n"); e = z.drop(index=["Bitcoin", "Ethereum"])
    print(f"\nH2 {len(e)} Einzelcoins ab 2019: Median Guete Auswahl {e.auswahl.median():+.2f} Trend {e.trend.median():+.2f} Schnitt {e.schnitt.median():+.2f} halten {e.halten.median():+.2f} | besser als Trend {(e.auswahl>e.trend).mean():.0%}, Schnitt {(e.auswahl>e.schnitt).mean():.0%}, halten {(e.auswahl>e.halten).mean():.0%}; Einsatz {e.einsatz.mean():.2f}")
    T = pd.concat(TT); T.to_pickle("data/_g1/stimmen.pkl"); T["j"] = T.index.year; T["hoch"] = T.s >= .5
    def band(x, h):
        # Differenz viele Stimmen minus alle Tage, je Tag gemittelt (Tagesklammer), Blockziehung 63 Tage
        a = x[x.hoch].groupby(level=0)[h].mean(); b = x.groupby(level=0)[h].mean(); a = a.reindex(b.index); B = (np.arange(len(b)) // 63); g = pd.DataFrame(dict(a=a, b=b, B=B)); S = g.groupby("B").agg(sa=("a", "sum"), na=("a", "count"), sb=("b", "sum"), nb=("b", "count")).to_numpy()
        f = lambda q: q[:, 0].sum() / max(q[:, 1].sum(), 1) - q[:, 2].sum() / q[:, 3].sum(); bo = [f(S[rng.integers(0, len(S), len(S))]) for _ in range(3000)]
        return f(S) * 100, np.percentile(bo, 2.5) * 100, np.percentile(bo, 97.5) * 100
    print("\nH3 viele Stimmen (>= 50 %) gegen alle Tage")
    for nm, q in [("Bitcoin", T[T.n == "Bitcoin"]), ("Ethereum", T[T.n == "Ethereum"]), ("SOL", T[T.n.str.startswith("SOL")]), ("alle Einzelcoins", T[~T.n.isin(["Bitcoin", "Ethereum"])])]:
        if not len(q): continue
        h_ = q[q.hoch]; print(f" {nm}: Tage mit vielen Stimmen {q.hoch.mean():.0%}")
        for h in (1, 5, 10, 21):
            d, u, o = band(q, h); print(f"   {h:2d} T: Ertrag {h_[h].mean()*100:+.2f}% (alle Tage {q[h].mean()*100:+.2f}%), im Plus {(h_[h]>0).mean():.0%} (alle {(q[h].dropna()>0).mean():.0%}); Vorsprung {d:+.2f} Band {u:+.2f} bis {o:+.2f} | je Jahr " + " ".join(f"{j}:{(h_[h_.j==j][h].mean()-q[q.j==j][h].mean())*100:+.1f}({int((h_.j==j).sum())})" for j in sorted(q.j.unique())))
        print(f"   H4 tiefster Stand in 5 Tagen: typisch {np.expm1(h_.tief.median())*100:.1f}%, schlechte 5% {np.expm1(h_.tief.quantile(.05))*100:.1f}%, 1% {np.expm1(h_.tief.quantile(.01))*100:.1f}%")
    print("\nStufen der Stimmen, alle Einzelcoins, 5 Tage:")
    q = T[~T.n.isin(["Bitcoin", "Ethereum"])]; s = pd.cut(q.s, [-.01, 0, .1, .25, .5, .75, 1.01]); print(q.groupby(s, observed=True)[5].agg(["mean", "count"]).assign(mean=lambda x: (x["mean"] * 100).round(2)).T.to_string())

"""g1 Grossatlas - Messung F (Vergleich ueber alle Klassen) und Lagetafel je Anlageklasse. Nutzt signale() aus g1_vorwaerts."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
R = [x for x in pd.read_pickle("data/_g1/vorwaerts.pkl") if not x[1]]
P = pd.read_pickle("data/_g1/panel.pkl"); rng = np.random.default_rng(5)
KL = {"Krypto": ["Bitcoin", "Ethereum", "Altcoins (Schnitt)"],
      "Aktien": ["Aktien USA gesamt", "Nasdaq", "Aktien Japan", "Aktien Industrielaender ohne USA", "Aktien Schwellenlaender", "Halbleiter/KI"],
      "Rohstoffe": ["Oel WTI", "Gold", "Silber", "Kupfer", "Rohstoffe breit"], "Anleihen/Dollar": ["Staatsanleihen USA 10J", "Dollar breit", "Hochzinsanleihen"]}
D = {x[0]: x[4] for x in R}
# --- Lagetafel: Trendlage x Schwankung -> naechste 21 Handelstage
EP = [("1962-2007", 0, 2007), ("2008-2019", 2008, 2019), ("2020-2022", 2020, 2022), ("2023-2026", 2023, 2026)]


def tafel(n):
    p = P["Z"][n]; l = np.log(p); h = 30 if n in KL["Krypto"] else 21; d = D[n].copy()
    f = pd.DataFrame({"e": l.shift(-h) - l, "tief": (l[::-1].rolling(h, min_periods=h).min()[::-1].shift(-1) - l).clip(upper=0), "hoch": (l[::-1].rolling(h, min_periods=h).max()[::-1].shift(-1) - l).clip(lower=0)})
    d = d.join(f, how="left"); d["lage"] = np.select([d.t >= .75, d.t <= .25], ["auf", "ab"], "gemischt")
    d["ruhe"] = np.where(d.s >= 1, "ruhig", "unruhig"); d["n"] = n; d["ep"] = np.select([d.index.year <= b for _, a, b in EP], [e for e, _, _ in EP], "-")
    d["um"] = pd.cut(d.u, [-1, .45, .55, 2], labels=["Gegenwind", "neutral", "Rueckenwind"]).astype(str)
    return d


T = {n: tafel(n) for n in D}


def z(x):
    x = x.dropna(subset=["e"])
    return f"n{len(x):6d} Ertrag {np.exp(x.e.mean())*100-100:+5.1f}% im Plus {(x.e>0).mean():4.0%} tiefster Stand typ. {np.expm1(x.tief.median())*100:+5.1f}% schlecht(5%) {np.expm1(x.tief.quantile(.05))*100:+5.0f}% hoechster typ. {np.expm1(x.hoch.median())*100:+5.1f}%"


for k, ns in KL.items():
    d = pd.concat([T[n] for n in ns]); print(f"\n== {k} (naechster Monat)")
    for lg in ("auf", "gemischt", "ab"):
        q = d[d.lage == lg]; print(f" Trend {lg:9s}{z(q)}")
        for r in ("ruhig", "unruhig"): print(f"    {r:9s}   {z(q[q.ruhe == r])}")
        print("    je Epoche:", "; ".join(f"{e} {np.expm1(q[q.ep==e].e.mean())*100:+.1f}%" for e, _, _ in EP if (q.ep == e).sum() > 60))
    for u in ("Rueckenwind", "neutral", "Gegenwind"):
        q = d[d.um == u]; print(f" Umfeld {u:11s}{z(q)} je Epoche: " + "; ".join(f"{e} {np.expm1(q[q.ep==e].e.mean())*100:+.1f}%" for e, _, _ in EP if (q.ep == e).sum() > 60))
    print(" Auf+Rueckenwind", z(d[(d.lage == "auf") & (d.um == "Rueckenwind")])); print(" Ab+Gegenwind   ", z(d[(d.lage == "ab") & (d.um == "Gegenwind")]))
    # Band: Ertrag auf minus ab, gemeinsame Verschiebung aller Reihen der Klasse (Nullwelt) und je Markt
    def diff(sch=0):
        a = []
        for n in ns:
            x = T[n]; e = x.e.to_numpy(); sd = np.nanstd(e); lg = x.lage.to_numpy(); lg = np.roll(lg, int(sch * len(lg))) if sch else lg
            a.append((np.nanmean(e[lg == "auf"]) - np.nanmean(e[lg == "ab"])) / sd)
        return np.array(a)
    nu = np.array([diff(s).mean() for s in rng.uniform(.08, .92, 400)]); e0 = diff()
    print(f" auf minus ab (in Monatsschwankungen): {e0.mean():+.2f}, Null 5/95% {np.percentile(nu,5):+.2f}/{np.percentile(nu,95):+.2f}; je Markt " + " ".join(f"{v:+.2f}" for v in e0))
# --- F: Vergleich ueber alle Klassen, monatlich
TG = pd.bdate_range("1990-01-01", "2026-09-03"); PX = pd.DataFrame({n: np.log(P["Z"][n]).reindex(TG.union(P["Z"][n].index)).ffill().reindex(TG) for n in D})
for n in D: PX.loc[PX.index < D[n].index[0], n] = np.nan
PX = PX.drop(columns=["Nasdaq", "Dollar breit"]); r = PX.diff(); vol = r.rolling(60).std() * np.sqrt(252)      # Nasdaq doppelt zu USA, Dollar kein Kauf
st = sum(((PX - PX.shift(m * 21)) > 0).astype(float) for m in (1, 3, 6, 12)) / 4; st = st.where(PX.shift(252).notna())
um = pd.DataFrame({n: D[n].u.reindex(TG, method="ffill", limit=5) for n in PX}); ZV = .10
mon = np.where(TG.month[1:] != TG.month[:-1])[0] + 1; gew = lambda W: W.iloc[mon].reindex(TG).ffill().shift(1)


def erg(W):
    x = (gew(W).fillna(0) * r.fillna(0)).sum(axis=1)["1994":]; return x


def k(x):
    c = x.cumsum(); return f"{x.mean()*25200:+5.1f}%/J Schw {x.std()*1587:4.1f}% Guete {x.mean()/x.std()*15.87:+.2f} Rueckgang {np.expm1((c-c.cummax()).min())*100:4.0f}%"


iv = (ZV / vol).where(st.notna()); nA = st.notna().sum(axis=1); basis = iv.div(nA, axis=0)
rang = ((PX - PX.shift(252)) / vol).where(st.notna()); top = (rang.rank(axis=1, ascending=False) <= 5) & (rang > 0)
V = {"alle gleich nach Risiko": basis, "nach Trend": basis * st * 1.6, "nach Trend+Umfeld": basis * (st + um) * .95, "staerkste 5": iv.where(top, 0) / 5,
     "staerkste 5 x Trend": iv.where(top, 0) * st / 5, "nur Aktien USA": pd.DataFrame(0., TG, PX.columns).assign(**{"Aktien USA gesamt": .6})}
print("\n== F Vergleich ueber alle Klassen, ab 1994"); X = {}
for n, W in V.items():
    X[n] = x = erg(W); print(f" {n:26s}{k(x)} | " + " | ".join(f"{a} {k(x[a:b])[-42:]}" for a, b in (("1994", "2007"), ("2008", "2019"), ("2020", "2022"), ("2023", "2026"))))
g = lambda x: x.mean() / x.std() * 15.87
for n in ("nach Trend", "nach Trend+Umfeld", "staerkste 5"):
    S = V[n].div(basis) if n != "staerkste 5" else top.astype(float) / 5 * np.maximum(nA, 1).to_numpy()[:, None]; nu = []
    for _ in range(300):
        s = int(rng.integers(500, len(TG) - 500)); Q = pd.DataFrame(np.roll(S.to_numpy(), s, 0), TG, S.columns); nu.append(g(erg(basis * Q.fillna(Q.stack().mean()))))
    b = X["alle gleich nach Risiko"]; print(f" {n}: Guete {g(X[n]):.2f}, Nullwelt (Zuteilung zeitlich verschoben) 50/95% {np.median(nu):.2f}/{np.percentile(nu,95):.2f}")
    # Blockband der Differenz
    a = (X[n] / X[n].std() - b / b.std()).to_numpy(); B = 126; m = len(a) // B; bl = a[:m * B].reshape(m, B).mean(1); z_ = [rng.choice(bl, m).mean() * 252 / np.sqrt(252) for _ in range(4000)]
    print(f"    Vorsprung Guete gegen 'alle gleich': {a.mean()*15.87:+.2f} Band {np.percentile(z_,2.5):+.2f} bis {np.percentile(z_,97.5):+.2f} ({m} Bloecke)")

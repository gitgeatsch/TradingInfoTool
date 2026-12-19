"""g1 Grossatlas - Messung G: Regelvorrat (1.044 Regeln) mit monatlicher Selbstauswahl gegen starre Regeln. Vorab: Nachtrag 1."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
KL = {"Krypto": ["Bitcoin", "Ethereum", "Altcoins (Schnitt)"],
      "Aktien": ["Aktien USA gesamt", "Nasdaq", "Aktien Japan", "Aktien Industrielaender ohne USA", "Aktien Schwellenlaender", "Halbleiter/KI"],
      "Rohstoffe": ["Oel WTI", "Gold", "Silber", "Kupfer", "Rohstoffe breit"], "Anleihen/Dollar": ["Staatsanleihen USA 10J", "Dollar breit", "Hochzinsanleihen"]}
FIL = [("VIX", "Niveau"), ("VIX", "Aenderung 1 M"), ("Zins USA 10J", "Aenderung 3 M"), ("Zins USA 2J", "Aenderung 3 M"), ("Leitzins USA", "Aenderung 12 M"),
       ("Realzins 10J", "Aenderung 3 M"), ("Zinskurve 10J-3M", "Niveau"), ("Kreditaufschlag BAA", "Niveau"), ("Kreditaufschlag BAA", "Aenderung 3 M"),
       ("Dollar breit", "Aenderung 3 M"), ("Oelpreis", "Aenderung 12 M"), ("Netto-Liquiditaet USA", "Aenderung 3 M"), ("Kupfer zu Gold", "Aenderung 3 M"),
       ("Kurs Aktien USA gesamt", "Aenderung 3 M"), ("Kurs Bitcoin", "Aenderung 3 M"), ("Dollar/Yen", "Aenderung 3 M")]
P = None


def markt(n):
    global P
    if P is None: P = pd.read_pickle("data/_g1/panel.pkl")
    p = P["Z"][n]; l = np.log(p); r = l.diff(); kr = n in KL["Krypto"]; f = 365 / 252 if kr else 1; w = lambda x: int(x * f)
    S, N = [], []
    tr = {m: l - l.shift(w(m)) for m in (10, 21, 42, 63, 126, 189, 252, 378)}
    for m, x in tr.items(): S.append(x > 0); N.append(f"Trend {m}")
    halt = lambda e, d: e.astype(float).rolling(w(d), min_periods=1).max() > 0
    for m in (20, 50, 100, 150, 200, 252): S.append(halt(l >= l.rolling(w(m)).max(), 21)); N.append(f"Ausbruch {m}")
    z5 = (l - l.rolling(w(20)).mean()) / l.rolling(w(20)).std(); lang = l > l.rolling(w(200)).mean(); mit = l > l.rolling(w(100)).mean()
    for nm, t in (("200", lang), ("100", mit)):
        for g in (-1, -1.5, -2): S.append(halt((z5 < g) & t, 10)); N.append(f"Ruecksetzer {g} ueber {nm}")
    v20 = r.rolling(w(20)).std(); v120 = r.rolling(w(120)).std(); hoch = l - l.rolling(w(252)).max()
    for q in (2, 3, 4): S.append(halt((l - l.shift(5)) < -q * v120 * np.sqrt(5), 21)); N.append(f"Uebertreibung {q}")
    for q in (6, 10): S.append(halt((hoch < -q * v20.rolling(w(252)).median() * np.sqrt(20)) & (l > l.shift(5)), 21)); N.append(f"Boden {q}")
    for g in (.5, .65):
        for m in (20, 50): S.append(halt((v20.shift(1) / v120.shift(1) < g) & (l >= l.rolling(w(m)).max()), 21)); N.append(f"Ruhe {g} Ausbruch {m}")
    B = np.column_stack([s.fillna(False).to_numpy() for s in S]); ge = l.shift(w(378)).notna().to_numpy()
    F = [np.ones(len(p), bool)]; FN = ["ohne"]
    vr = v20.rolling(w(1260), min_periods=w(252)).rank(pct=True).to_numpy() - .5
    for nm, x in [("eigene Schwankung", vr)] + [(" ".join(k), P["M"][k].reindex(p.index).to_numpy()) for k in FIL] + [("Abstand 200", (l - l.rolling(w(200)).mean()).to_numpy())]:
        c = 0
        F += [x > c, x < c]; FN += [nm + " hoch", nm + " niedrig"]
    F = F[:35] + [(P["M"][("VIX", "Niveau")].reindex(p.index).to_numpy() > 0) & lang.to_numpy()]; FN = FN[:35] + ["VIX hoch und ueber 200"]
    W = np.concatenate([B & f_[:, None] for f_ in F], 1).astype("float32"); NN = [(b, f_) for f_ in FN for b in N]
    rn = r.shift(-1).to_numpy(); d = P["M"]  # Ertrag des Folgetags
    W[~ge] = np.nan
    # Monatssummen fuer schnelle Noten
    mo = p.index.to_period("M"); u = pd.PeriodIndex(sorted(set(mo))); g = mo.astype("int64") - u[0].ordinal; G = int(g.max()) + 1
    ok = np.isfinite(rn) & ge; x = np.where(ok, rn, 0); Wn = np.where(ok[:, None], np.nan_to_num(W), 0)
    agg = lambda A: np.stack([np.bincount(g, A[:, j], G) for j in range(A.shape[1])], 1) if A.ndim == 2 else np.bincount(g, A, G)
    ers = agg(Wn * x[:, None]); ein = agg(Wn); nn = agg(ok.astype(float)); sr = agg(x); s2 = agg(Wn * (x ** 2)[:, None])
    return dict(n=n, idx=p.index, W=W, rn=rn, ok=ok, g=g, u0=u[0].ordinal, ers=ers, ein=ein, nn=nn, sr=sr, sq=agg(x * x), s2=s2, namen=NN, ja=365 if kr else 252)


def note(m, G, mon):
    """t-Wert je Regel am Ende von Kalendermonat G (ordinal), Fenster mon Monate"""
    e = G - m["u0"] + 1; s = max(0, e - mon)
    if e <= 0: return None
    S = lambda A: A[s:e].sum(0); n = S(m["nn"])
    if n < m["ja"] * 1.5: return None
    a = S(m["ein"]) / n; mu = S(m["sr"]) / n; mehr = S(m["ers"]) / n - a * mu
    var = np.maximum(S(m["s2"]) / n * (1 - 2 * a) + a * a * S(m["sq"]) / n, 1e-12); t = mehr / np.sqrt(var / n)
    t[(a < .03) | (a > .97)] = np.nan; return t


def k(x, ja):
    x = x[np.isfinite(x)]
    if len(x) < ja or x.std() == 0: return (np.nan, np.nan, np.nan)
    c = np.cumsum(x); return x.mean() * ja * 100, x.mean() / x.std() * np.sqrt(ja), np.expm1((c - np.maximum.accumulate(c)).min()) * 100


if __name__ == "__main__":
    alle = [n for v in KL.values() for n in v]
    with ProcessPoolExecutor(5) as ex: M = {m["n"]: m for m in ex.map(markt, alle)}
    print("Regeln je Markt", len(M["Bitcoin"]["namen"]))
    V = pd.read_pickle("data/_g1/vorwaerts.pkl"); TR = {x[0]: x[4].t for x in V if not x[1]}; E = {}; WAHL = {}
    for kl, ns in KL.items():
        ms = [M[n] for n in ns]; g0 = min(m["u0"] for m in ms) + 18; g1 = max(m["u0"] + len(m["nn"]) for m in ms); cache = {}
        for G in range(g0, g1):
            ts = []
            for m in ms:
                tt = [note(m, G - 1 - 1, f) for f in (36, 96)]; tt = [t for t in tt if t is not None]     # bis Ende Vorvormonat: letzter Folgetag sicher bekannt
                if tt: ts.append(np.nanmean(tt, 0))
            if ts:
                s = np.nanmean(ts, 0); s = np.where(np.isfinite(s), s, -99); o = np.argsort(-s); cache[G] = o[:max(1, int(.05 * len(o)))]
        WAHL[kl] = cache
        for m in ms:
            T = len(m["idx"]); aus = np.full(T, np.nan); best = aus.copy(); sch = np.nanmean(m["W"], 1) if True else None
            for G, o in cache.items():
                q = np.where(m["g"] == G - m["u0"])[0]
                if len(q): aus[q] = m["W"][np.ix_(q, o)].mean(1); best[q] = m["W"][q, o[0]]
            tr = TR[m["n"]].reindex(m["idx"]).to_numpy(); v = np.isfinite(aus) & np.isfinite(tr) & m["ok"]
            E[m["n"]] = pd.DataFrame(dict(halten=np.ones(T), trend=tr, schnitt=sch, auswahl=aus, beste=best, r=m["rn"]), m["idx"])[v]
    EP = [("alle", 0, 2100), ("bis 2007", 0, 2007), ("2008-19", 2008, 2019), ("2020-22", 2020, 2022), ("2023-26", 2023, 2026)]; rng = np.random.default_rng(3); DI = {a: [] for a in ("trend", "schnitt", "halten")}
    for kl, ns in KL.items():
        print("\n==", kl)
        for n in ns:
            e = E[n]; ja = M[n]["ja"]; print(f" {n} ab {e.index[0].date()}")
            for v in ("halten", "trend", "schnitt", "auswahl", "beste"):
                print(f"   {v:8s}" + " | ".join(f"{a} {'%+.1f%%/J Guete %+.2f R %.0f%%' % k((e[v]*e.r)[(e.index.year>=x)&(e.index.year<=y)].to_numpy(), ja)}" for a, x, y in EP) + f" | Einsatz {e[v].mean():.2f}")
            a = (e.auswahl * e.r); a = a / a.std(); B = 126; m_ = len(a) // B
            for g in DI:
                b = e[g] * e.r; d = (a - b / b.std()).to_numpy()[:m_ * B].reshape(m_, B).mean(1) * np.sqrt(ja); DI[g].append((n, d))
    print("\nVorsprung der Auswahl (Guete) gegen ..., Blockband je Markt und Schnitt ueber alle Maerkte")
    for g, L in DI.items():
        z = []
        for n, d in L: z.append(d.mean())
        bo = [np.mean([rng.choice(d, len(d)).mean() for _, d in L]) for _ in range(3000)]
        print(f" gegen {g:8s} Schnitt {np.mean(z):+.3f} Band {np.percentile(bo,2.5):+.3f} bis {np.percentile(bo,97.5):+.3f} (Maerkte als unabhaengig gerechnet, eher zu eng); besser in {sum(v>0 for v in z)} von {len(z)}")
    print("\nWelche Regeln wurden gewaehlt (Anteil an der Auswahl)?")
    N = M["Bitcoin"]["namen"]
    for kl, c in WAHL.items():
        for a, x, y in EP[1:]:
            o = [N[i] for G, w in c.items() if x <= 1970 + G // 12 <= y for i in w]
            if o: s = pd.Series([b.split()[0] for b, _ in o]).value_counts(normalize=True); f = pd.Series([q for _, q in o]).value_counts(normalize=True); print(f" {kl:16s}{a:9s}", {i: f"{v:.0%}" for i, v in s.items()}, "| Filter", {i: f"{v:.0%}" for i, v in f.head(3).items()})
        ch = [len(set(c[G]) & set(c[G - 12])) / len(c[G]) for G in c if G - 12 in c]; print(f"   nach einem Jahr noch in der Auswahl: {np.mean(ch):.0%}")

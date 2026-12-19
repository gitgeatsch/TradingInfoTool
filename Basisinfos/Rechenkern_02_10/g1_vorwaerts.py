"""g1 Grossatlas - Messung E (dynamisch statt starr) und F (Vergleich ueber alle Klassen). Feste Wahl laut Vorabfestlegung.
Monatlich lernen, nur aus der Vergangenheit; CLI, NFCI, St.Louis-Stress nicht enthalten (nachtraeglich revidiert)."""
import sys, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
P = None
OHNE = ("Fruehindikator", "Finanzbedingungen NFCI", "Stressindex")
KRYPTO = ("Bitcoin", "Ethereum", "Altcoins (Schnitt)")
EP = [("bis 1989", 0, 1989), ("1990-2007", 1990, 2007), ("2008-2019", 2008, 2019), ("2020-2022", 2020, 2022), ("2023-2026", 2023, 2026)]


def signale(name, schub=0):
    """Tagesreihen: r (Ertrag morgen), Einsatzbausteine s (Schwankung), t (Trend 0..1), u (Umfeld 0..1). schub: Merkmale zeitlich verschoben (Nullwelt)."""
    global P
    if P is None: P = pd.read_pickle("data/_g1/panel.pkl")
    p = P["Z"][name]; l = np.log(p); r = l.diff(); ja = 365 if name in KRYPTO else 252; f = ja / 252
    vol = r.rolling(60).std() * np.sqrt(ja)
    zv = vol.expanding(ja).median()                              # Zielschwankung = eigene uebliche Schwankung, nur Vergangenheit
    s = (zv / vol).clip(0, 1.5)
    t = sum(((l - l.shift(int(m * 21 * f))) > 0).astype(float) for m in (1, 3, 6, 12)) / 4
    t[l.shift(int(252 * f)).isna()] = np.nan
    M = P["M"]; M = M[[c for c in M.columns if not c[0].startswith(OHNE) and c[0] != "Kurs " + name]].reindex(p.index)
    X = np.nan_to_num(M.to_numpy(np.float32)); V = np.isfinite(M.to_numpy(np.float32)).astype(np.float32)
    if schub: X, V = np.roll(X, schub, 0), np.roll(V, schub, 0)
    h = int(21 * f); y = (l.shift(-h) - l).to_numpy(); sd = (vol / np.sqrt(ja / h)).to_numpy(); yn = np.where(np.isfinite(y) & np.isfinite(sd) & (sd > 0), y / sd, np.nan)
    yn = np.clip(yn, -4, 4); n = len(p); u = np.full(n, np.nan)
    g = np.isfinite(yn); Y = np.where(g, yn, 0).astype(np.float32)
    # kumulierte Summen -> jedes Lernfenster in einem Schritt
    CX = np.cumsum(X * g[:, None] * V, 0, dtype=np.float64); CV = np.cumsum(V * g[:, None], 0, dtype=np.float64)
    CXY = np.cumsum(X * Y[:, None] * V, 0, dtype=np.float64); CVY = np.cumsum(V * Y[:, None], 0, dtype=np.float64); CXX = np.cumsum(X * X * V * g[:, None], 0, dtype=np.float64)
    mo = p.index.to_period("M"); anf = np.where(mo[1:] != mo[:-1])[0] + 1; hist = []
    for a, b in zip(anf, list(anf[1:]) + [n]):
        e = a - h - 1                                            # letzter voll bekannter Zielwert
        if e < 2 * ja: continue
        sc = np.zeros(b - a); w_ = 0
        for fen in (3 * ja, 8 * ja, 10 ** 9):
            s0 = max(0, e - fen); d = (lambda C: C[e] - (C[s0] if s0 else 0))
            N = d(CV); ok = N > 1.5 * ja
            if ok.sum() < 10: continue
            mx = d(CX)[ok] / N[ok]; my = d(CVY)[ok] / N[ok]; cov = d(CXY)[ok] / N[ok] - mx * my; va = d(CXX)[ok] / N[ok] - mx ** 2
            be = cov / np.sqrt(np.maximum(va, 1e-6)) * (N[ok] / (N[ok] + 5 * ja))       # geschrumpft
            zx = (X[a:b][:, ok] - mx) / np.sqrt(np.maximum(va, 1e-6)) * V[a:b][:, ok]
            sc += (zx * be).sum(1) / np.sqrt((be ** 2).sum() * max(ok.sum(), 1)); w_ += 1
        if w_: u[a:b] = sc / w_
    u = pd.Series(u, p.index); us = 0.5 + 0.5 * np.tanh(2 * u)
    return pd.DataFrame(dict(r=r.shift(-1), s=s, t=t, u=us)), ja


def kenn(x, ja):
    x = x.dropna()
    if len(x) < ja or x.std() == 0: return (np.nan,) * 3
    c = x.cumsum(); return x.mean() * ja * 100, x.mean() / x.std() * np.sqrt(ja), (np.exp((c - c.cummax()).min()) - 1) * 100


def varianten(D):
    return {"immer halten": pd.Series(1., D.index), "Schwankung": D.s, "Trend": D.t, "Umfeld": D.u,
            "Kombination": (D.s * (D.t + D.u) / 1.0).clip(0, 1.5)}


def lauf(a):
    name, schub = a; D, ja = signale(name, schub); D = D.dropna(); o = {}
    for v, w in varianten(D).items():
        o[v] = {"alle": kenn(w * D.r, ja) + (w.mean(),)}
        for en, x, y in EP:
            q = (D.index.year >= x) & (D.index.year <= y)
            if q.sum() > 1.2 * ja: o[v][en] = kenn((w * D.r)[q], ja) + (w[q].mean(),)
    return name, schub, str(D.index[0].date()), o, (D if not schub else None)


if __name__ == "__main__":
    Pp = pd.read_pickle("data/_g1/panel.pkl"); namen = list(Pp["Z"]); rng = np.random.default_rng(77)
    auf = [(n, 0) for n in namen] + [(n, int(s)) for n in namen for s in rng.integers(400, len(Pp["Z"][n]) - 400, 40)]
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(lauf, auf, chunksize=4))
    pd.to_pickle(R, "data/_g1/vorwaerts.pkl")
    for name, sch, ab, o, D in [x for x in R if not x[1]]:
        print(f"\n## {name} ab {ab}")
        nu = [x[3] for x in R if x[0] == name and x[1]]
        for v, e in o.items():
            q = f" | Null-95%: {np.nanpercentile([x[v]['alle'][1] for x in nu], 95):.2f}" if v in ("Umfeld", "Kombination") else ""
            print(f"  {v:13s}" + " ".join(f"{k}: {a[0]:+6.1f}%/J S{a[1]:+.2f} DD{a[2]:4.0f}% E{a[3]:.2f};" for k, a in e.items()) + q)

"""g1 Grossatlas - Messung A bis D (Vorabfestlegung Grossatlas). Aufruf: g1_atlas.py <Zielmarkt-Nr>; schreibt data/_g1/atlas_<nr>.pkl"""
import sys, numpy as np, pandas as pd
P = pd.read_pickle("data/_g1/panel.pkl")
NR = int(sys.argv[1]); NAME = list(P["Z"])[NR]
p = P["Z"][NAME]; e = P["EIG"][NAME]; M = P["M"].reindex(p.index)
selbst = [c for c in M.columns if c[0] == "Kurs " + NAME or (NAME in ("Dollar breit",) and c[0] == NAME) or (NAME == "Oel WTI" and c[0] == "Oelpreis")]
M = M.drop(columns=selbst)
e.columns = pd.MultiIndex.from_tuples([("Eigener Kurs", c) for c in e.columns]); X = pd.concat([M, e], axis=1)
X = X.loc[:, X.notna().sum() > 400]
l = np.log(p).to_numpy(); n = len(l); r = np.diff(l, prepend=np.nan)
HOR = (1, 5, 21, 63, 126); WELTEN = 200
Y = {}
for h in HOR:
    f = np.full(n, np.nan); f[:-h] = l[h:] - l[:-h]; Y[("Ertrag", h)] = f
    if h >= 5:
        s = pd.Series(r).rolling(h).std().to_numpy(); v = np.full(n, np.nan); v[:-h] = np.log(s[h:] + 1e-6); Y[("Risiko", h)] = v
XV = X.to_numpy(np.float64); MA = np.isfinite(XV).astype(np.float64); XN = np.nan_to_num(XV)
EP = [("bis 1989", None, "1989"), ("1990-2007", "1990", "2007"), ("2008-2019", "2008", "2019"), ("2020-2022", "2020", "2022"), ("2023-2026", "2023", "2026")]


def korr(y, xn=XN, ma=MA):
    g = np.isfinite(y); Yv = np.where(g, y, 0.)[:, None] if y.ndim == 1 else np.where(g, y, 0.)
    G = (g[:, None] if y.ndim == 1 else g).astype(float)
    N = ma.T @ G; sx = xn.T @ G; sxx = (xn * xn).T @ G; sy = ma.T @ Yv; syy = ma.T @ (Yv * Yv); sxy = xn.T @ Yv
    with np.errstate(all="ignore"):
        return (N * sxy - sx * sy) / np.sqrt((N * sxx - sx ** 2) * (N * syy - sy ** 2)), N


rng = np.random.default_rng(19120 + NR)
jahr = 365 if NAME in ("Bitcoin", "Ethereum", "Altcoins (Schnitt)") else 252
VER = rng.integers(jahr, n - jahr, WELTEN)
zeil = []; nullz = {}
for k, y in Y.items():
    art, h = k
    # kreisfoermig auf den gueltigen Stellen verschieben
    g = np.where(np.isfinite(y))[0]
    W = np.full((n, WELTEN), np.nan)
    for w, s in enumerate(VER):
        W[g, w] = np.roll(y[g], s % len(g))
    c0, N = korr(y); cw, _ = korr(W)
    m, sd = np.nanmean(cw, 1), np.nanstd(cw, 1)
    z0 = (c0[:, 0] - m) / sd; zw = (cw - m[:, None]) / sd[:, None]
    bl = N[:, 0] / max(15, 3 * h)
    ok = bl >= 20
    nullz[k] = np.where(ok[:, None], zw, np.nan).astype("float32")
    for i, c in enumerate(X.columns):
        zeil.append((art, h, c[0], c[1], c0[i, 0], z0[i], int(N[i, 0]), ok[i]))
A = pd.DataFrame(zeil, columns=["art", "h", "reihe", "form", "korr", "z", "n", "ok"])
# Epochen: Wirkung je Epoche (nur Ertrag/Risiko 21 Tage)
jahrv = p.index.year.to_numpy(); EW = {}
for art in ("Ertrag", "Risiko"):
    for en, a, b in EP:
        msk = (jahrv >= int(a or 0)) & (jahrv <= int(b))
        if msk.sum() > 400:
            cc, N = korr(np.where(msk, Y[(art, 21)], np.nan)); EW[(art, en)] = np.where(N[:, 0] > 400, cc[:, 0], np.nan)
EW = pd.DataFrame(EW, index=X.columns)
# Nullwelten fuer den Gleichlauf der Epochen: Zielreihe verschoben
eps = [en for (a, en) in EW.columns if a == "Ertrag"]; GL = []
for art in ("Ertrag", "Risiko"):
    y = Y[(art, 21)]; g = np.where(np.isfinite(y))[0]
    for e1, e2 in zip(eps[:-1], eps[1:]):
        d = EW[[(art, e1), (art, e2)]].dropna()
        if len(d) < 60: continue
        echt = d.corr(method="spearman").iloc[0, 1]; gleich = (np.sign(d.iloc[:, 0]) == np.sign(d.iloc[:, 1])).mean(); nu = []
        ja = {en: (jahrv >= int(a or 0)) & (jahrv <= int(b)) for en, a, b in EP}
        idx = [list(X.columns).index(i) for i in d.index]
        for s in VER[:60]:
            yy = np.full(n, np.nan); yy[g] = np.roll(y[g], s % len(g))
            a_, _ = korr(np.where(ja[e1], yy, np.nan)); b_, _ = korr(np.where(ja[e2], yy, np.nan))
            nu.append(pd.Series(a_[idx, 0]).corr(pd.Series(b_[idx, 0]), method="spearman"))
        GL.append((art, e1, e2, len(d), echt, gleich, np.percentile(nu, 5), np.median(nu), np.percentile(nu, 95)))
# C Paare: Zustaende oberes/unteres Drittel, Ertrag 21 T ueber dem Schnitt
y = Y[("Ertrag", 21)]; g = np.isfinite(y)
S = np.concatenate([(XV > 1 / 6), (XV < -1 / 6)], 1) & g[:, None]
namen = [(a, b, "hoch") for a, b in X.columns] + [(a, b, "niedrig") for a, b in X.columns]
grob = np.arange(n) // 63                                         # getrennte Phasen = Quartale mit mind. 5 Tagen
Sf = S.astype("float32"); Nn = Sf.T @ Sf
B = np.zeros_like(Nn, dtype="float32")
for b in range(grob.max() + 1):
    t = Sf[grob == b]; B += ((t.T @ t) >= 5)
gut = (B >= 8) & (Nn >= 120); iu = np.triu_indices(len(namen), 1); same = np.array([a[0] for a in namen]); gut &= same[:, None] != same[None, :]
gu = gut[iu]
Va = MA * g[:, None]; Va2 = np.concatenate([Va, Va], 1).astype("float32"); Nv = Va2.T @ Va2


def paar(yv):
    yy = np.where(g, yv, 0).astype("float32")[:, None]
    mit = (Sf.T @ (Sf * yy)) / np.maximum(Nn, 1); bas = (Va2.T @ (Va2 * yy)) / np.maximum(Nv, 1)
    return ((mit - bas) * np.sqrt(B))[iu][gu]


ps = paar(y); gg = np.where(g)[0]; nuK = []; sdv = None; WP = 40; roh = []
for s in VER[:WP]:
    yy = np.full(n, np.nan); yy[gg] = np.roll(y[gg], s % len(gg)); roh.append(paar(yy).astype("float32"))
roh = np.array(roh); sdp = roh.std(); zp = ps / sdp; zr = roh / sdp
best = np.argsort(-np.abs(zp))[:40]; I, J = iu[0][gu][best], iu[1][gu][best]
PA = [(namen[i], namen[j], float(zp[b]), float(ps[b] / np.sqrt(B[i, j])), int(B[i, j])) for b, i, j in zip(best, I, J)]
pd.to_pickle(dict(name=NAME, A=A, nullz=nullz, EW=EW, GL=GL, PA=PA, n_paare=int(gu.sum()),
                  paar_zahl=int((np.abs(zp) > 4).sum()), paar_zahl_null=(np.abs(zr) > 4).sum(1).tolist(),
                  paar_max=float(np.abs(zp).max()), paar_max_null=np.abs(zr).max(1).tolist()), f"data/_g1/atlas_{NR}.pkl")
print(NR, NAME, X.shape, "Zellen ok", int(A.ok.sum()), "Paare", int(gu.sum()), flush=True)

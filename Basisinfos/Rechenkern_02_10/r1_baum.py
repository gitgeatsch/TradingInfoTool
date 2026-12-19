# -*- coding: utf-8 -*-
"""r1_baum - Baummodell Lage x Coin (Vorabfestlegung_Regel1_19_12.md, Nachtrag 2).   python r1_baum.py null|pflanze <von> <anzahl> | echt"""
import sys, time
import numpy as np, pandas as pd
from numba import njit, prange, set_num_threads
from r1_diagnose import RASTER
from r1_regel1 import bau, einstiege, bericht, ZUSTAND, LUECKE

BINS, TIEFE, BAEUME, RATE, MINB, L2 = 16, 4, 150, .05, 2000, 50.


@njit(parallel=True, cache=True)
def hist(X, idx, g, nk, kn):
    F = X.shape[1]; G = np.zeros((F, kn, BINS)); H = np.zeros((F, kn, BINS))
    for f in prange(F):
        for a in range(len(idx)):
            i = idx[a]; b = X[i, f]; k = nk[a]; G[f, k, b] += g[i]; H[f, k, b] += 1
    return G, H


@njit(cache=True)
def teile(X, idx, nk, sf, sb):
    for a in range(len(idx)):
        k = nk[a]; nk[a] = 2 * k + (1 if sf[k] >= 0 and X[idx[a], sf[k]] > sb[k] else 0)


@njit(parallel=True, cache=True)
def sagvor(X, SF, SB, W):
    o = np.zeros(len(X))
    for i in prange(len(X)):
        for b in range(len(W)):
            k = 0
            for d in range(SF.shape[1]):
                f = SF[b, d, k]; k = 2 * k + (1 if f >= 0 and X[i, f] > SB[b, d, k] else 0)
            o[i] += W[b, k]
    return o


def lerne(X, y, rng):
    n = len(X); p = np.full(n, y.mean()); SF = np.full((BAEUME, TIEFE, 2 ** TIEFE), -1); SB = np.zeros_like(SF); W = np.zeros((BAEUME, 2 ** TIEFE))
    for b in range(BAEUME):
        g = y - p; idx = np.nonzero(rng.random(n) < .5)[0]; nk = np.zeros(len(idx), np.int64)
        for d in range(TIEFE):
            kn = 2 ** d; G, H = hist(X, idx, g, nk, kn); GL, HL = G.cumsum(2), H.cumsum(2); GT, HT = GL[..., -1:], HL[..., -1:]
            ge = GL ** 2 / (HL + L2) + (GT - GL) ** 2 / (HT - HL + L2) - GT ** 2 / (HT + L2); ge[(HL < MINB) | (HT - HL < MINB)] = -1
            for k in range(kn):
                f, c = np.unravel_index(np.argmax(ge[:, k]), ge[:, k].shape)
                if ge[f, k, c] > 0: SF[b, d, k], SB[b, d, k] = f, c
            teile(X, idx, nk, SF[b, d], SB[b, d])
        s = np.bincount(nk, g[idx], 2 ** TIEFE); m = np.bincount(nk, minlength=2 ** TIEFE); W[b] = RATE * s / (m + L2)
        p += sagvor(X, SF[b:b + 1], SB[b:b + 1], W[b:b + 1])
    return y.mean(), SF, SB, W


def rechne(B, h, modus="echt", saat=0, staerke=0.):
    ok, A, vol = B["ok"], B["A"], B["vol"]; T, N = ok.shape; y = B["Y"][h]; rng = np.random.default_rng(saat)
    S = B["Z"][:, [B["zn"].index(z) for z in ZUSTAND]]
    if modus != "echt":
        y = np.roll(y, int(rng.integers(T // 5, 4 * T // 5)), 0)[:, rng.permutation(N)]; y = np.where(ok, y, np.nan)
        if modus == "pflanze": y = y + staerke * np.sign(B["X"][:, :, 7] * S[:, [2]])
    mk = np.nanmean(y, 1); gut = np.isfinite(y); z = np.clip(y / vol, -4, 4); t, j = np.nonzero(ok)
    Xb = np.concatenate([np.clip(((B["X"][t, j] + .5) * BINS).astype(int), 0, BINS - 1), np.clip(((S[t] + 2) / 4 * BINS).astype(int), 0, BINS - 1)], 1).astype(np.uint8)
    q = (RASTER[A].year * 4 + (RASTER[A].month - 1) // 3).to_numpy(); pr = np.full((T, N), np.nan, np.float32); zz = z[t, j]; gg = gut[t, j]
    for v in np.unique(q[q >= 2023 * 4]):
        a0 = A[q == v][0]; e = np.nonzero(gg & (A[t] + LUECKE <= a0))[0]; w = np.nonzero(q[t] == v)[0]
        if len(e) > 400000: e = np.sort(rng.choice(e, 400000, False))
        m = lerne(Xb[e], zz[e].astype(float), rng); pr[t[w], j[w]] = m[0] + sagvor(Xb[w], *m[1:])
    return dict(pr=pr, y=y, mk=mk, gut=gut, A=A, jahr=RASTER[A].year.to_numpy(), ok=ok, vol=vol, monat=(RASTER[A].year * 12 + RASTER[A].month).to_numpy())


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); z0 = time.time(); B = bau(); m = sys.argv[1]
    if m == "echt":
        set_num_threads(8)
        for h in (24, 72):
            E = rechne(B, h); jj = E["jahr"]; e = einstiege(E, E["pr"]); bericht(E, f"Baummodell {h} h", e)
            e2 = [x for x in e if E["pr"][x[0], x[1]] > 0]; bericht(E, f"Baummodell {h} h, Erwartung > 0", np.array(e2))
            for y_ in (2023, 2024, 2025, 2026):
                w = np.nonzero(jj == y_)[0][::3]; print("  ", y_, "Rangkorrelation", round(np.mean([np.corrcoef(pd.Series(E["pr"][t][E["gut"][t]]).rank(), pd.Series(E["y"][t][E["gut"][t]]).rank())[0, 1] for t in w if E["gut"][t].sum() > 20]), 3), "Markt", round(np.corrcoef(np.nanmean(E["pr"][jj == y_], 1), np.nan_to_num(E["mk"][jj == y_]))[0, 1], 3))
    else:
        set_num_threads(3)
        for s in range(int(sys.argv[2]), int(sys.argv[2]) + int(sys.argv[3])):
            E = rechne(B, 24, m, s, .006); bericht(E, f"{m} Welt {s}", einstiege(E, E["pr"])); sys.stdout.flush()
    print(f"{time.time()-z0:.0f} s")

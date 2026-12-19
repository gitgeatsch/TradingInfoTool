# -*- coding: utf-8 -*-
"""r1_auswahl - Coin-Auswahl mit Baummodell, Zielgroesse gegen den Markt (Vorabfestlegung_Regel1_19_12.md, Nachtrag 5).   python r1_auswahl.py null <von> <anzahl> | echt"""
import sys, time
import numpy as np, pandas as pd
from numba import set_num_threads
import r1_baum as RB
from r1_regel1 import bau
from r1_diagnose import D, spanne, lage, RASTER

sys.stdout.reconfigure(encoding="utf-8"); B = bau(); A = B["A"]; N = B["ok"].shape[1]; tg = A // 24; ja = RASTER[A].year.to_numpy(); C = np.load(D / "_r1/panel.npz")["c"].astype(float)
r24 = np.full_like(C, np.nan); r24[24:] = np.clip(C[24:] / C[:-24] - 1, -.9, 3); m = pd.Series(np.nanmean(r24, 1)); df = pd.DataFrame(r24); R = lambda x: x.rolling(1440, min_periods=720).mean()
BE = (R(df.mul(m, axis=0)) - R(df).mul(R(m), axis=0)).div(m.rolling(1440, min_periods=720).var(), axis=0).to_numpy()[A].clip(0, 3); BE = np.where(np.isfinite(BE), BE, 1); del df, r24
rel = lambda y: y - np.nanmean(y, 1, keepdims=True)
f = lambda x, g: "%+.2f [%+.2f;%+.2f]" % ((x.mean() * 100,) + tuple(z * 100 for z in spanne(x, g)))


def beste(p, gut, q, an=.1): g = np.nonzero(gut[q] & np.isfinite(p[q]))[0]; return g[np.argsort(-p[q, g])[:max(1, round(an * len(g)))]]


def masse(Y, p):                                                    # je Stunde: bereinigter Vorsprung des besten Zehntels, danach zusaetzlich gegen den Coin-Jahresschnitt
    gut = np.isfinite(Y); mk = np.nanmean(Y, 1, keepdims=True); U = Y - BE * mk; V = U.copy()
    for j in (2024, 2025, 2026): V[ja == j] -= np.nanmean(U[ja == j], 0)
    qs = np.nonzero(ja >= 2024)[0]; qs = qs[gut[qs].sum(1) > 20]; s = [beste(p, gut, q) for q in qs]
    return qs, np.array([U[q, x].mean() for q, x in zip(qs, s)]), np.array([V[q, x].mean() for q, x in zip(qs, s)]), s


if __name__ == "__main__":
    z0 = time.time(); Y0 = {h: B["Y"][h].copy() for h in (24, 72)}
    if sys.argv[1] == "null":
        set_num_threads(3)
        for s in range(int(sys.argv[2]), int(sys.argv[2]) + int(sys.argv[3])):
            r = np.random.default_rng(s); y = np.roll(Y0[72], int(r.integers(len(A) // 5, 4 * len(A) // 5)), 0)[:, r.permutation(N)]; y = np.where(B["ok"], y, np.nan); B["Y"][72] = rel(y)
            qs, u, v, _ = masse(y, RB.rechne(B, 72, "echt", s)["pr"]); print(f"Zufallswelt {s}: bereinigt {f(u, tg[qs])} | gegen Coin-Schnitt {f(v, tg[qs])}", flush=True)
    else:
        set_num_threads(8); import r1_breite as BR; PR = {}
        for h in (72, 24):
            B["Y"][h] = rel(Y0[h]); PR[h] = RB.rechne(B, h)["pr"]; qs, u, v, s = masse(Y0[h], PR[h])
            for n, x in (("bereinigt", u), ("gegen Coin-Schnitt (Zeitpunkt)", v)): print(f"{h} h {n}: {f(x, tg[qs])} je Jahr", {j: round(float(x[ja[qs] == j].mean()) * 100, 2) for j in (2024, 2025, 2026)}, flush=True)
            k = pd.Series(np.concatenate([B["sy"][x] for x in s])).value_counts(normalize=True); print("   haeufigste Coins:", {a: round(b * 100, 1) for a, b in k.head(10).items()})
        np.savez_compressed(D / "_r1/auswahl_pr.npz", p24=PR[24].astype(np.float32), p72=PR[72].astype(np.float32), A=A)
        VIX = lage().reindex(RASTER.normalize())["S3.yfinance.^VIX"].to_numpy(); ke = [list(B["sy"]).index(x) for x in ("BTC", "ETH", "SOL")]
        for nm, fl in (("Referenz", D / "_g7/regel0/a_referenz_nachgerechnet.csv"), ("ab 2019", D / "_hist/einstiege_R1_2019-06.csv")):
            e = BR.ereignisse(BR.lies(fl), 21); e = e[BR.jahr[e] >= 2024]
            for lg, w in (("alle", np.ones(len(e), bool)), ("VIX >= 50", VIX[e] >= 50)):
                for h in (24, 72):
                    zl = []
                    for t in e[w]:
                        q = np.searchsorted(A, t, "right") - 1                      # letzter Anker bis zum Einstieg
                        if q < 0 or t - A[q] > 3 or t + h >= len(C): continue
                        y = C[t + h] / C[t] - 1; g = np.isfinite(y) & np.isfinite(PR[h][q])
                        g = np.nonzero(g & B["ok"][q])[0]
                        if len(g) < 20: continue
                        x = g[np.argsort(-PR[h][q, g])[:max(1, round(.1 * len(g)))]]; zl.append((t, y[x].mean(), y[g].mean(), np.nanmean(y[ke]), BE[q, x].mean()))
                    z = np.array(zl); d = z[:, 0].astype(int) // 24; print(f"{nm} {lg} {h} h n {len(z)}: Auswahl {f(z[:, 1], d)} | Markt {z[:, 2].mean()*100:+.2f} | BTC/ETH/SOL {z[:, 3].mean()*100:+.2f} | Auswahl gegen Markt {f(z[:, 1] - z[:, 2], d)} | gegen BTC/ETH/SOL {f(z[:, 1] - z[:, 3], d)} | Beta {z[:, 4].mean():.2f} | im Plus {np.mean(z[:, 1] > 0)*100:.0f}%")
    print(f"{time.time()-z0:.0f} s")

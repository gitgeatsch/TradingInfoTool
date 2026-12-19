# -*- coding: utf-8 -*-
"""r1_marktdreh - "Der Markt dreht" ohne REGEL0 (Vorabfestlegung_Regel1_19_12.md, Nachtrag 1). Brutto, Einstieg 1 h nach dem Anker, stuendlich."""
import sys
import numpy as np, pandas as pd
from r1_diagnose import RASTER, D, spanne
from r1_regel1 import roll, UMSATZ

sys.stdout.reconfigure(encoding="utf-8"); P = np.load(D / "_r1/panel.npz"); C = P["c"]; J = {s: j for j, s in enumerate(P["symbole"])}; T = len(C)
def vor(h): e = np.full_like(C, np.nan); e[h:] = C[h:] / C[:-h] - 1; return e
def nach(h): e = np.full_like(C, np.nan); e[:-h - 1] = C[h + 1:] / C[1:-h] - 1; return np.clip(e, -.9, 3)
r1 = np.clip(vor(1), -.5, .5); vol = roll(r1, 720, "std", 480) * np.sqrt(24); um = np.where(np.isfinite(P["q"]), P["q"], P["v"] * C)
ok = np.isfinite(C) & (roll(um, 720, "mean", 360) * 24 >= UMSATZ) & np.isfinite(vol) & (np.cumsum(np.isfinite(C), 0) >= 720)
med = lambda x: np.nanmedian(np.where(ok, x, np.nan), 1)
v72 = np.full_like(C, np.nan); v72[72:] = C[48:-24] / C[:-72] - 1; s = med(vol)
alt = med(v72) / (s * np.sqrt(2)); neu = med(vor(12)) / (s * np.sqrt(.5)); Y = {h: np.where(ok, nach(h), np.nan) for h in (24, 72)}; jahr = RASTER.year.to_numpy(); tag = np.arange(T) // 24
ARME = {"schwach UND dreht": (alt < -.5) & (neu > .5), "nur dreht": neu > .5, "nur schwach": alt < -.5, "schwach, dreht NICHT": (alt < -.5) & (neu <= 0), "stark UND steigt weiter": (alt > .5) & (neu > .5)}
for h in (24, 72):
    ziel = {"Markt": np.nanmean(Y[h], 1), **{c: Y[h][:, J[c]] for c in ("BTC", "ETH", "SOL")}}
    for z, y in ziel.items():
        basis = pd.Series(y).groupby(jahr).transform("mean").to_numpy()
        for a, w in ARME.items():
            e = []; l = -10**9
            for t in np.nonzero(w & np.isfinite(y))[0]:
                if t - l >= 48: e.append(t); l = t
            e = np.array(e); d = y[e] - basis[e]; aus = []
            for n, m in (("2022-23 UNGESEHEN", np.isin(jahr[e], (2022, 2023))), ("2024-26 gesehen", jahr[e] >= 2024)):
                q = spanne(d[m], tag[e][m]); aus.append(f"{n}: n {m.sum():3d} Ertrag {y[e][m].mean()*100:+5.2f}% gegen Durchschnitt {d[m].mean()*100:+5.2f}% [{q[0]*100:+.2f};{q[1]*100:+.2f}] Treffer {np.mean(y[e][m]>0)*100:.0f}%")
            if z == "Markt" or a == "schwach UND dreht": print(f"{h} h {z:6s} {a:24s} " + " | ".join(aus), "| je Jahr", " ".join(f"{j}:{d[jahr[e]==j].mean()*100:+.2f}({(jahr[e]==j).sum()})" for j in range(2022, 2027)))
w = ARME["schwach UND dreht"]; e = []; l = -10**9
for t in np.nonzero(w)[0]:
    if t - l >= 48 and np.isfinite(Y[72][t]).sum() > 20: e.append(t); l = t
v12 = vor(12); 
for h in (24, 72):
    for n, js in (("2022-23", (2022, 2023)), ("2024-26", (2024, 2025, 2026))):
        q = []
        for t in e:
            if jahr[t] in js:
                g = np.isfinite(Y[h][t]) & np.isfinite(v12[t] / vol[t]); r = np.argsort(v12[t][g] / vol[t][g]); k = max(3, len(r) // 5); q.append((Y[h][t][g][r[-k:]].mean(), Y[h][t][g][r[:k]].mean(), Y[h][t][g].mean(), t // 24))
        q = np.array(q); d = q[:, 0] - q[:, 1]; a, b = spanne(d, q[:, 3].astype(int)); print(f"Auswahl {h} h {n}: staerkste {q[:,0].mean()*100:+.2f}% schwaechste {q[:,1].mean()*100:+.2f}% alle {q[:,2].mean()*100:+.2f}% Unterschied {d.mean()*100:+.2f}% [{a*100:+.2f};{b*100:+.2f}]")

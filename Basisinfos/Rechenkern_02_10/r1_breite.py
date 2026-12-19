# -*- coding: utf-8 -*-
"""r1_breite - breites Anschlagen von REGEL0 als Markt-Einstieg (Vorabfestlegung_Regel1_19_12.md, Nachtrag 3). Brutto."""
import sys
import numpy as np, pandas as pd
from r1_diagnose import RASTER, D, spanne

sys.stdout.reconfigure(encoding="utf-8"); P = np.load(D / "_r1/panel.npz"); C = P["c"]; J = {s: j for j, s in enumerate(P["symbole"])}; T = len(C)
basis = (RASTER[0] - pd.Timestamp("2020-01-01")).days * 24; jahr = RASTER.year.to_numpy(); tag = np.arange(T) // 24
import sqlite3
leb = {r[0] for r in sqlite3.connect(f"file:{(D/'stundenkurse.db').as_posix()}?mode=ro", uri=True).execute("select distinct symbol from stundenkurse")}
def nach(h): e = np.full_like(C, np.nan); e[:-h] = C[h:] / C[:-h] - 1; return np.clip(e, -.9, 3)        # ab Schluss der Einstiegsstunde (= Signalstunde + 1)
Y = {h: nach(h) for h in (24, 72)}
def ziel(h): return {"Markt": np.nanmean(Y[h], 1), "Kern BTC/ETH/SOL": np.nanmean(Y[h][:, [J[x] for x in ("BTC", "ETH", "SOL")]], 1)}


def lies(f):
    r = pd.read_csv(f, sep=";", encoding="utf-8"); return (r.h if "h" in r else r.stunde).to_numpy(int) - basis


def ereignisse(i, n):
    z = np.zeros(T + 1); i = i[(i >= 0) & (i < T)]; np.add.at(z, i, 1); c = np.cumsum(z[:T]); s = c - np.r_[np.zeros(24), c[:-24]]; e = []; l = -10**9
    for t in np.nonzero((s >= n) & (z[:T] > 0))[0]:
        if t - l >= 48: e.append(t); l = t
    return np.array(e, int)


def zeile(name, e, h=24, ab=2024):
    for zn, y in ziel(h).items():
        q = e[np.isfinite(y[e]) & (jahr[e] >= ab)]
        if len(q) < 10: print(f"{name:34s} {h} h {zn}: {len(q)} zu wenig"); continue
        d = y[q] - pd.Series(y).groupby(jahr).transform("mean").to_numpy()[q]; a, b = spanne(d, tag[q]); s = np.sort(d)
        print(f"{name:34s} {h} h {zn:17s} n {len(q):3d} Ertrag {y[q].mean()*100:+5.2f}% gegen Durchschnitt {d.mean()*100:+5.2f}% [{a*100:+.2f};{b*100:+.2f}] ohne beste 5 {s[:-5].mean()*100:+5.2f}% Median {np.median(d)*100:+5.2f}% im Plus {np.mean(y[q]>0)*100:.0f}% | " + " ".join(f"{j}:{d[jahr[q]==j].mean()*100:+.2f}({(jahr[q]==j).sum()})" for j in range(ab, 2027) if (jahr[q] == j).any()))


if __name__ == "__main__":
    L = {"Referenz": D / "_g7/regel0/a_referenz_nachgerechnet.csv"}; L.update({f.stem[10:]: f for f in sorted((D / "_hist").glob("einstiege_*.csv")) if "cli" not in f.stem})
    for k, f in L.items():
        i = lies(f); e = ereignisse(i, 21); print(f"\n{k}: {len(i)} Einstiege, Jahre {dict(pd.Series(jahr[i[(i>=0)&(i<T)]]).value_counts().sort_index())}"); zeile(k, e, 24, 2022); zeile(k, e, 72, 2022)
    i = lies(D / "_g7/regel0/b_einstiege_betrieb.csv"); r = pd.read_csv(D / "_g7/regel0/b_einstiege_betrieb.csv", sep=";", encoding="utf-8"); g = i < T
    anteil = 21 / 100; n = int(round(anteil * r.symbol.nunique())); print(f"\nBetriebsrechnung {g.sum()} Einstiege bis 08/2026, {r.symbol.nunique()} Coins, Schwelle {n}"); zeile("Betrieb", ereignisse(i, n), 24, 2025); zeile("Betrieb", ereignisse(i, n // 2), 24, 2025)

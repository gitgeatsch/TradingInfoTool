# -*- coding: utf-8 -*-
"""r1_diagnose - Schwachpunkte von REGEL0 (Vorabfestlegung_Regel1_19_12.md, Teil A). Beschreibung auf GESEHENEN Daten 2024-01..2026-08.
Einstieg = Schluss der Einstiegsstunde (Signalstunde+1), Ertrag 24 h brutto; Markt = Mittel aller handelbaren und eingestellten Coins derselben
Stunde; Vorsprung = Ertrag - Markt. Spanne: 15-Tage-Bloecke, 95 %, Mittel JE HANDEL."""
import sys
from pathlib import Path
import numpy as np, pandas as pd

W = Path(__file__).resolve().parents[2]; D = W / "data"
RASTER = pd.date_range("2021-12-01", "2026-08-31 23:00", freq="h")


def spanne(x, tag, n=2000, saat=1):
    b = pd.DataFrame({"b": tag // 15, "x": x}).groupby("b").x.agg(["sum", "size"]).to_numpy(); r = np.random.default_rng(saat)
    z = b[r.integers(0, len(b), (n, len(b)))].sum(1); return np.percentile(z[:, 0] / z[:, 1], [2.5, 97.5])


def lage():
    z = pd.read_csv(D / "_g7/zustaende_taeglich_2021-03-01_2026-10-31.csv"); p = z.pivot(index="tag", columns="schluessel", values="rang"); p.index = pd.to_datetime(p.index)
    return p


def main():
    sys.stdout.reconfigure(encoding="utf-8"); P = np.load(D / "_r1/panel.npz"); sy = list(P["symbole"]); C = P["c"]; J = {s: j for j, s in enumerate(sy)}
    def vor(h): e = np.full_like(C, np.nan); e[h:] = C[h:] / C[:-h] - 1; return e
    def nach(h): e = np.full_like(C, np.nan); e[:-h] = C[h:] / C[:-h] - 1; return np.clip(e, -.9, 3)
    Y = {h: nach(h) for h in (24, 72)}; MY = {h: np.nanmean(Y[h], 1) for h in Y}; V = {h: vor(h) for h in (12, 24, 72)}; MV = {h: np.nanmedian(V[h], 1) for h in V}
    btc = pd.Series(C[:, J["BTC"]], RASTER).ffill(); ueber = (btc > btc.rolling(4800).mean()).to_numpy(); L = lage().shift(2).reindex(RASTER.normalize()).reset_index(drop=True)
    r = pd.read_csv(D / "_g7/regel0/a_referenz_nachgerechnet.csv", sep=";"); basis = (RASTER[0] - pd.Timestamp("2020-01-01")).days * 24
    r["i"] = r.stunde - basis; r = r[r.symbol.isin(J) & r.i.between(5000, len(RASTER) - 73)]; i = r.i.to_numpy(); j = r.symbol.map(J).to_numpy()
    s = pd.DataFrame({"y": Y[24][i, j], "m": MY[24][i], "y72": Y[72][i, j], "m72": MY[72][i], "mv": MV[12][i - 1], "cv": V[12][i - 1, j], "ue": ueber[i - 1], "jahr": r.jahr.to_numpy(), "tag": i // 24})
    for a, b in (("ndx", "S3.yfinance.^NDX"), ("vix", "S3.yfinance.^VIX"), ("fund", "S1.funding.BTC"), ("konf", "S7.gdelt_ton.konflikt"), ("fed", "S2.gdelt_ton.fed"), ("dxy", "S4.yfinance.DX-Y.NYB"), ("liq", "S2.fred.NETTO")): s[a] = L[b].to_numpy()[i]
    s = s.dropna(subset=["y", "m"]); s["n"] = s.groupby("tag").y.transform("size"); s["v"] = s.y - s.m; s["v72"] = s.y72 - s.m72
    print(f"{len(s)} von {len(pd.read_csv(D / '_g7/regel0/a_referenz_nachgerechnet.csv', sep=';'))} Einstiegen\n{'Gruppe':44s} {'n':>6s} {'Tage':>5s} {'Ertrag':>8s} {'Markt':>8s} {'Vorspr.':>8s}  Spanne Vorsprung    je Tag   72h-Vorspr.")
    def z(name, w):
        q = s[w]; 
        if len(q) < 50: return print(f"{name:44s} {len(q):6d} zu wenig")
        a, b = spanne(q.v.to_numpy(), q.tag.to_numpy()); c, d = spanne(q.y.to_numpy(), q.tag.to_numpy())
        print(f"{name:44s} {len(q):6d} {q.tag.nunique():5d} {q.y.mean()*100:+7.2f}% {q.m.mean()*100:+7.2f}% {q.v.mean()*100:+7.2f}%  [{a*100:+.2f};{b*100:+.2f}] {q.groupby('tag').v.mean().mean()*100:+7.2f}% {q.v72.mean()*100:+7.2f}%   Ertrag [{c*100:+.2f};{d*100:+.2f}]")
    z("alle", s.y.notna())
    for j_ in (2024, 2025, 2026): z(f"Jahr {j_}", s.jahr == j_)
    z("Markt 12 h davor gestiegen", s.mv > 0); z("Markt 12 h davor gefallen", s.mv <= 0); g = s.mv.quantile([1/3, 2/3]).to_list()
    z("  Markt stark gestiegen (oberes Drittel)", s.mv > g[1]); z("Coin staerker als Markt", s.cv > s.mv); z("Coin schwaecher als Markt", s.cv <= s.mv)
    z("Markt gefallen UND Coin staerker", (s.mv <= 0) & (s.cv > s.mv)); z("Markt gestiegen UND Coin schwaecher", (s.mv > 0) & (s.cv <= s.mv))
    z("BTC ueber 200-Tage-Linie", s.ue); z("BTC unter 200-Tage-Linie", ~s.ue)
    for a, t in (("ndx", "Nasdaq"), ("vix", "VIX"), ("fund", "Funding BTC"), ("dxy", "Dollar"), ("liq", "Fed-Liquiditaet"), ("fed", "Ton Fed"), ("konf", "Ton Konflikt")):
        z(f"{t} hoch (Rang > 67)", s[a] > 67); z(f"{t} tief (Rang < 33)", s[a] < 33)
    for a, b in ((1, 5), (6, 20), (21, 60), (61, 999)): z(f"{a}-{b} Signale am Tag", s.n.between(a, b))
    print("Ein einzelner Tag erklaert von der Streuung der Ertraege:", round(1 - (s.y - s.groupby('tag').y.transform('mean')).var() / s.y.var(), 2), "| groesster 10-Tage-Anteil am Gesamtplus:", round(s.groupby('tag').y.sum().nlargest(10).sum() / s.y.sum(), 2))


if __name__ == "__main__": main()

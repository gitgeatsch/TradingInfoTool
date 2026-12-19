# -*- coding: utf-8 -*-
"""r1_breite_vix - breites Anschlagen x angespannte Finanzmaerkte (Vorabfestlegung_Regel1_19_12.md, Nachtrag 4)."""
import glob, os, sqlite3
import numpy as np, pandas as pd
import r1_breite as B
from r1_diagnose import lage, RASTER, spanne

L0 = lage(); L = L0.reindex(RASTER.normalize()).reset_index(drop=True); VIX = L["S3.yfinance.^VIX"].to_numpy()
REIHEN = ["S3.yfinance.^NDX", "S3.yfinance.^VIX", "S4.yfinance.DX-Y.NYB", "S2.gdelt_ton.fed", "S7.gdelt_ton.konflikt", "S1.gdelt_ton.krypto", "S1.funding.BTC", "S1.coinbase_praemie.BTC"]
kern = B.C[:, [B.J[x] for x in ("BTC", "ETH", "SOL")]]; btc = pd.Series(B.C[:, B.J["BTC"]]).ffill(); unter = (btc < btc.rolling(4800).mean()).to_numpy()
def ziel(h): e = np.full(B.T, np.nan); e[:-h] = np.nanmean(kern[h:] / kern[:-h] - 1, 1); return e, e - pd.Series(e).groupby(B.jahr).transform("mean").to_numpy()
y, d0 = ziel(24); FASS = {"Referenz": B.D / "_g7/regel0/a_referenz_nachgerechnet.csv", "ab 2019": B.D / "_hist/einstiege_R1_2019-06.csv"}
tl = np.c_[L[REIHEN].to_numpy() >= 50, ~unter]; M = np.c_[tl, ~tl]                                     # 18 Aufteilungen je Stunde
def ev(f, n=21, ab=2024): e = B.ereignisse(B.lies(f), n); return e[np.isfinite(d0[e]) & (B.jahr[e] >= ab)]
def zstat(m, d): k = m.sum(0); mu = (m * d[:, None]).sum(0) / np.maximum(k, 1); s = np.sqrt((m * (d[:, None] - mu) ** 2).sum(0) / np.maximum(k - 1, 1) / np.maximum(k, 1)); return np.where(k >= 15, mu / s, -9), mu
a = int(np.nonzero(B.jahr == 2024)[0][0]); n = (B.T - a) // 24
for nm, f in FASS.items():
    e = ev(f); d = d0[e]; z, mu = zstat(M[e], d); v = 1; r = np.random.default_rng(5); mx, vz, df = [], [], []
    for s in r.integers(20, n - 20, 1000):
        q = a + (e - a + s * 24) % (n * 24); zz, mm = zstat(M[q], d); mx.append(zz.max()); df.append(mm[v] - mm[v + 9])
    print(f"{nm}: VIX hoch {mu[v]*100:+.2f}% t={z[v]:.2f}, beste von 18 t={z.max():.2f} | Zufall: beste >= VIX hoch in {np.mean(np.array(mx) >= z[v])*100:.1f} % | Unterschied hoch-tief {(mu[v]-mu[v+9])*100:+.2f} Pp, Zufall gleich gross {np.mean(np.array(df) >= mu[v]-mu[v+9])*100:.1f} %")
def zeig(nm, e, yy, dd, vx, tg):
    for n_, w in (("VIX >= 50", vx >= 50), ("VIX < 50", vx < 50)):
        if w.sum(): print(f"  {nm} {n_}: n {w.sum():2d} Ertrag {yy[w].mean()*100:+.2f}% gegen Durchschnitt {dd[w].mean()*100:+.2f}% im Plus {np.mean(yy[w]>0)*100:.0f}%")
e = ev(B.D / "_hist/einstiege_B.csv", 21, 2023); e = e[B.jahr[e] == 2023]; print("UNGESEHEN 2023"); zeig("2023", e, y[e], d0[e], VIX[e], B.tag[e])
print("UNGESEHEN 09-10/2026, Kurse:", [os.path.basename(x) for x in glob.glob(str(B.D / "_g7/kurse/*"))][:8])
print("Robustheit (gegen Durchschnitt, Referenz / ab 2019):")
for nn in (10, 15, 21, 30, 40):
    print(f"  Signale >= {nn}, VIX >= 50: " + " / ".join(f"{d0[q].mean()*100:+.2f}% (n {len(q)})" for q in (ev(f, nn)[VIX[ev(f, nn)] >= 50] for f in FASS.values())), "| VIX < 50: " + " / ".join(f"{d0[q].mean()*100:+.2f}%" for q in (ev(f, nn)[VIX[ev(f, nn)] < 50] for f in FASS.values())))
for g in (40, 50, 60, 70): print(f"  VIX >= {g}: " + " / ".join(f"{d0[q].mean()*100:+.2f}% (n {len(q)})" for q in (ev(f)[VIX[ev(f)] >= g] for f in FASS.values())))
for h in (12, 24, 48, 72):
    yh, dh = ziel(h); print(f"  Haltedauer {h} h: " + " / ".join(f"{np.nanmean(dh[q])*100:+.2f}%" for q in (ev(f)[VIX[ev(f)] >= 50] for f in FASS.values())))
for nm, f in FASS.items():
    q = ev(f); q = q[VIX[q] >= 50]; s = np.sort(d0[q]); lo, hi = spanne(d0[q], B.tag[q]); print(f"  {nm}: Spanne [{lo*100:+.2f};{hi*100:+.2f}], ohne beste 5 {s[:-5].mean()*100:+.2f}%, Median {np.median(d0[q])*100:+.2f}%, je Jahr " + " ".join(f"{j}:{d0[q][B.jahr[q]==j].mean()*100:+.2f}({(B.jahr[q]==j).sum()})" for j in (2024, 2025, 2026)), "| je Coin", " ".join(f"{c}:{np.nanmean(kern[q+24,i]/kern[q,i]-1)*100:+.2f}" for i, c in enumerate(("BTC", "ETH", "SOL"))), "| April 2025 ohne:", f"{d0[q][~((RASTER[q].year==2025)&(RASTER[q].month==4))].mean()*100:+.2f}%")
# --- Nachtrag nach dem ersten Lauf: (a) die Zufallsprobe oben misst die Aufteilung samt der Grundwirkung des breiten Anschlagens; die Frage "macht die
#     LAGE den Unterschied" beantwortet die groesste DIFFERENZ hoch-tief ueber alle 9 Paare. (b) ungesehen 09-10/2026 aus den Kursen der G7-Arbeitskopie.
for nm, f in FASS.items():
    e = ev(f); d = d0[e]; r = np.random.default_rng(6)
    def diff(m):
        k = m.sum(0); mu = (m * d[:, None]).sum(0) / np.maximum(k, 1); se = np.sqrt((m * (d[:, None] - mu) ** 2).sum(0) / np.maximum(k - 1, 1) / np.maximum(k, 1)); t = (mu[:9] - mu[9:]) / np.sqrt(se[:9] ** 2 + se[9:] ** 2); t[(k[:9] < 15) | (k[9:] < 15)] = 0; return t
    echt = diff(M[e]); z = np.array([np.abs(diff(M[a + (e - a + s * 24) % (n * 24)])).max() for s in r.integers(20, n - 20, 2000)])
    print(f"{nm}: Unterschied VIX hoch-tief t={echt[1]:.2f}; Zufall, groesste von 9 Lagereihen (zweiseitig) gleich gross: {np.mean(z >= abs(echt[1]))*100:.1f} %")
c = sqlite3.connect("file:" + (B.D / "_g7/kurse/stundenkurse.db").as_posix() + "?mode=ro", uri=True)
k = pd.read_sql("select symbol,stunde,close from stundenkurse where symbol in ('BTC','ETH','SOL') and stunde>='2026-08-01'", c).drop_duplicates(["symbol", "stunde"]).pivot(index="stunde", columns="symbol", values="close"); k.index = pd.to_datetime(k.index); k = k.asfreq("h")
yk = (k.shift(-24) / k - 1).mean(axis=1, skipna=False); b = pd.read_csv(B.D / "_g7/regel0/b_einstiege_betrieb.csv", sep=";", encoding="utf-8"); st = pd.to_datetime(b.stunde); st = st[st >= "2026-08-25"]
za = st.value_counts().sort_index().reindex(pd.date_range("2026-08-25", "2026-11-01", freq="h"), fill_value=0); s24 = za.rolling(24, min_periods=1).sum()
for schw in (134, 67):
    e, l = [], pd.Timestamp("2000-01-01")
    for t in s24.index[(s24 >= schw) & (za > 0)]:
        if t - l >= pd.Timedelta("48h"): l = t; e.append(t)
    e = [t for t in e if t >= pd.Timestamp("2026-09-01") and np.isfinite(yk.get(t, np.nan))]; g = yk["2026-09-01":"2026-10-31"].mean()
    v = L0["S3.yfinance.^VIX"].reindex([t.normalize() for t in e]).to_numpy(); q = np.array([yk[t] for t in e]); print(f"UNGESEHEN 09-10/2026, Schwelle {schw}, Durchschnitt {g*100:+.2f}%: {len(e)} Ereignisse"); zeig("", e, q, q - g, v, None)
    print("   ", "; ".join(f"{t:%d.%m. %H}h VIX {a_:.0f} {w*100:+.2f}%" for t, a_, w in zip(e, v, q)))

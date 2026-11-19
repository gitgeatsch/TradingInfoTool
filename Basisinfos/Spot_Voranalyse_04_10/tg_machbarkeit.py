"""Trendfilter je Gruppe — MACHBARKEIT (19.11.2026): nur Zählungen, KEINE Erträge.

    python Basisinfos/Spot_Voranalyse_04_10/tg_machbarkeit.py

Nur lesend: data/messdaten.db (Krypto USD, mit eingestellten). Klassen wie s3_stufe1.py (§14.2), Gruppen:
BTC · G1 große Altcoins = ETH, SOL + Klasse H · G2 übrige Altcoins = M + S. Zustand R2 = Monatsschluss über dem Mittel der letzten
10 Monatsschlüsse (wie E-126). Gezählt: Assets je Gruppe und Monat, Zustandsmonate je Asset im Hauptzeitraum, Wechsel, Anteil draußen
(ein Zustandsanteil, kein Ertrag), eingestellte.
"""
import os
import sqlite3
import sys

import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.stdout.reconfigure(encoding="utf-8")
SONDER = {"AEUR", "AUD", "EUR", "EURI", "GBP", "PAXG", "WBTC", "WBETH", "BNSOL", "BFUSD", "BUSD", "FDUSD", "PAX", "TUSD", "USD1", "USDC",
          "USDP", "USDSOLD", "XUSD"}
KERN_ALT = {"ETH", "SOL"}
HAUPT = ("2021-01-01", "2026-09-30")

c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
k = pd.read_sql("SELECT symbol, date, close, volume FROM price_history_ohlc WHERE assetklasse='krypto' AND currency='USD'", c,
                parse_dates=["date"])
c.close()
K = k.pivot(index="date", columns="symbol", values="close").sort_index().asfreq("D")
U = k.assign(u=k.close * k.volume).pivot(index="date", columns="symbol", values="u").sort_index().asfreq("D")
ENDE = K.index.max()
ret = K.pct_change(fill_method=None)
stabil = {s for s in K.columns if ret[s].abs().median() < 0.002}
UNIV = [s for s in K.columns if s not in stabil and s not in SONDER]
ALT = [s for s in UNIV if s not in {"BTC"} | KERN_ALT]
ERST = K[UNIV].apply(lambda x: x.first_valid_index())
LETZT = K[UNIV].apply(lambda x: x.last_valid_index())
U90 = U[ALT].rolling(90, min_periods=30).mean().shift(1)
_R = {}


def rang(m):
    if m not in _R:
        da = [s for s in ALT if pd.notna(K.at[m, s])] if m in K.index else []
        _R[m] = U90.loc[m, da].dropna().rank(ascending=False) if da else pd.Series(dtype=float)
    return _R[m]


def gruppen(m):
    r, r1, r2 = rang(m), rang(m - pd.DateOffset(months=1)), rang(m - pd.DateOffset(months=2))
    g = {}
    for s, x in r.items():
        h = x <= 30 and r1.get(s, 999) <= 30 and r2.get(s, 999) <= 30 and (m - ERST[s]).days >= 730
        g[s] = "G1" if h else "G2"
    for s in KERN_ALT:
        if m in K.index and pd.notna(K.at[m, s]):
            g[s] = "G1"
    if m in K.index and pd.notna(K.at[m, "BTC"]):
        g["BTC"] = "BTC"
    return g


# Zustand R2 je Asset (Monatsschluss = letzter Kurs im Monat; nur Monate mit Kurs am Monatsende)
M = K[UNIV].resample("ME").last()
voll = K[UNIV].resample("ME").count()
Z = (M > M.rolling(10).mean()).where(M.rolling(10).count() == 10)

print("Zeitraum Messbasis %s bis %s · Universum %d (ohne %d Sonder, %d stabil) · eingestellt (letzter Kurs > 10 T vor Ende) %d"
      % (K.index.min().date(), ENDE.date(), len(UNIV), len(SONDER & set(K.columns)), len(stabil),
         int((LETZT < ENDE - pd.Timedelta(days=10)).sum())))
monate = pd.date_range(HAUPT[0], HAUPT[1], freq="MS")
tab = []
for m in monate:
    g = gruppen(m)
    zm = Z.loc[m - pd.Timedelta(days=1)] if (m - pd.Timedelta(days=1)) in Z.index else None
    for grp in ("BTC", "G1", "G2"):
        sy = [s for s, v in g.items() if v == grp]
        mit = [s for s in sy if zm is not None and pd.notna(zm.get(s))]
        tab.append((m, grp, len(sy), len(mit), float(np.mean([not zm[s] for s in mit])) if mit else np.nan))
T = pd.DataFrame(tab, columns=["m", "grp", "n", "mit_zustand", "anteil_draussen"])
print("\nAssets je Gruppe und Monat (Hauptzeitraum %s – %s, %d Monate): Median [min … max] · davon mit Zustand R2"
      % (HAUPT[0][:7], HAUPT[1][:7], len(monate)))
for grp, d in T.groupby("grp"):
    print("  %-3s n %4.0f [%3d … %3d] · mit Zustand %4.0f [%3d … %3d] · Anteil draußen (Zustand, kein Ertrag) Median %.0f %%"
          % (grp, d.n.median(), d.n.min(), d.n.max(), d.mit_zustand.median(), d.mit_zustand.min(), d.mit_zustand.max(),
             100 * d.anteil_draussen.median()))
for ep, (a, b) in (("E2", ("2021-01-01", "2024-01-01")), ("E3", ("2024-02-01", HAUPT[1]))):
    d = T[(T.m >= a) & (T.m <= b)]
    print("  %s: " % ep + " · ".join("%s Median %d mit Zustand" % (g_, x.mit_zustand.median()) for g_, x in d.groupby("grp")))

# Zustandsmonate je Asset im Hauptzeitraum, Wechsel
zh = Z.loc[HAUPT[0]:HAUPT[1]]
laenge = zh.notna().sum()
wechsel = (zh.astype(float).diff().abs() > 0).sum()
jemals = {}
for m in monate:
    for s, v in gruppen(m).items():
        jemals.setdefault(v, set()).add(s)
print("\nZustandsmonate je Asset im Hauptzeitraum (Assets, die je in der Gruppe waren):")
for grp in ("BTC", "G1", "G2"):
    sy = sorted(jemals.get(grp, []))
    L = laenge[sy]
    print("  %-3s %3d Assets · Monate Median %d · >= 24 Monate %d · >= 48 Monate %d · Wechsel je Asset Median %d · eingestellt %d"
          % (grp, len(sy), L.median(), (L >= 24).sum(), (L >= 48).sum(), wechsel[sy].median(),
             int((LETZT[sy] < ENDE - pd.Timedelta(days=10)).sum())))
print("\nVerschiebungen der Nullwelt bei %d Monaten und k = 12 … n−12: %d" % (len(zh), len(zh) - 23))
print("Gruppenwechsel G1 <-> G2: Assets, die in beiden Gruppen waren: %d" % len(jemals.get("G1", set()) & jemals.get("G2", set())))

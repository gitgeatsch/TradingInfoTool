"""p87e (19.12.2026) — BESCHREIBUNG, keine Messung (E-216, E-63). Nutzer 19.12.: "Echte Kapitulationen sind durch hohes Volumen gekennzeichnet ohne
dieses ist es keine echte Kapitulation."  Wie hoch war der Umsatz an den Tagen, die unsere Bodenregel (E-230: Sturz <= -3 sigma, q Vortag <= 0,20) Kapitulation nennt?
Umsatz = Binance BTC, Menge x Schlusskurs in USD, gegen den 365-Tage-Median davor. Nullgebühr-Zeit 08.07.2022-22.03.2023 getrennt (nur gegen eigene Tage davor).
2015: Binance gab es nicht; dort CoinMarketCap-Wochenstände (24-h-Umsatz). Nur lesend. Aufruf vom Projektordner."""
import os
import sqlite3
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ro = lambda f: sqlite3.connect("file:%s?mode=ro" % f, uri=True)
c = ro("data/_spot/coinmetrics.db")
cm = pd.read_sql("SELECT tag, PriceUSD kurs, CapMVRVCur mvrv FROM tag WHERE asset='btc' ORDER BY tag", c, parse_dates=["tag"]).set_index("tag")
p, mvrv = cm.kurs.asfreq("D").ffill(), cm.mvrv.asfreq("D").ffill()
pct = lambda x: x[x.index >= "2013-01-01"].expanding(min_periods=365).rank(pct=True).reindex(p.index)
lr = np.log(p).diff()
vol = lr.rolling(365, min_periods=300).std() * np.sqrt(365)
T = [pct(mvrv), 1 - pct(-(p / p.cummax() - 1) / vol), pct(p / p.rolling(1400, min_periods=1400).mean())]
n = sum(t.notna().astype(int) for t in T)
q = (sum(t.fillna(0) for t in T) / n).where(n >= 2)
sig = lr.rolling(365, min_periods=300).std().shift(1)
z1, z7 = lr / sig, np.log(p / p.shift(7)) / (sig * np.sqrt(7))
best = ((z1 <= -3) | (z7 <= -3)) & (q.shift(1) <= 0.20)

c = ro("data/messdaten.db")
b = pd.read_sql("SELECT date, close, volume FROM price_history_ohlc WHERE symbol='BTC' AND assetklasse='krypto' AND currency='USD' ORDER BY date", c, parse_dates=["date"]).set_index("date")
u = (b.volume * b.close).asfreq("D")
null = (u.index >= "2022-07-08") & (u.index <= "2023-03-22")
norm, eig = u.copy(), u.copy()
norm[null] = np.nan
eig[~null] = np.nan
rel = norm / norm.rolling(365, min_periods=180).median().shift(1)
rel0 = eig / eig.rolling(365, min_periods=30).median().shift(1)
R = rel.fillna(rel0)
rang = R.expanding(min_periods=180).rank(pct=True)
print("Binance-Umsatz ab %s bis %s" % (u.index[0].date(), u.index[-1].date()))
tage, letzt = [], None
for t in best.index[best]:
    neu = letzt is None or (t - letzt).days > 30
    letzt = t
    f = R[t - pd.Timedelta(days=3):t + pd.Timedelta(days=3)]
    print("%s %s z1 %+.1f z7 %+.1f q %.2f | Umsatz %s x Median%s, höchster +-3 Tage %s am %s, Rang %s" % (
        "NEU" if neu else "   ", t.date(), z1[t], z7[t], q.shift(1)[t], "%.1f" % R.get(t, np.nan), " (Nullgebühr-Zeit, eigener Maßstab)" if "2022-07-08" <= str(t.date()) <= "2023-03-22" else "",
        "%.1f" % f.max(), f.idxmax().date() if f.notna().any() else "–", "%.0f %%" % (100 * rang[f.idxmax()]) if f.notna().any() else "–"))
print("\nTage mit Umsatz >= 2,5 / 3 / 4 x Median in der Zone q <= 0,20 (jede Meldung nach > 30 T):")
for g in (2.0, 2.5, 3.0, 4.0):
    x = [t for t in R.index[R >= g] if t in q.index and q.shift(1).get(t, 1) <= 0.20]
    ep, l = [], None
    for t in x:
        if l is None or (t - l).days > 30:
            ep.append("%s (Tag %+.0f %%)" % (t.date(), 100 * (np.exp(lr[t]) - 1)))
        l = t
    print("  >= %.1f: %s" % (g, " · ".join(ep)))
print("Anteil aller Tage mit >= 2 / 2,5 / 3 x: %s" % " / ".join("%.1f %%" % (100 * (R.dropna() >= g).mean()) for g in (2, 2.5, 3)))
c = ro("data/_spot/o47_cm.db")
w = pd.read_sql("SELECT stichtag, umsatz FROM cmc_woche WHERE symbol='BTC' AND id=1 ORDER BY stichtag", c, parse_dates=["stichtag"]).set_index("stichtag").umsatz.astype(float)
print("\nCoinMarketCap Wochenstände ab %s, n=%d" % (w.index[0].date(), len(w)))
wr = w / w.rolling(52, min_periods=15).median().shift(1)
for a, e in (("2014-12-25", "2015-02-10"), ("2015-08-05", "2015-09-05"), ("2018-11-10", "2018-12-30"), ("2020-03-01", "2020-04-01"), ("2022-06-01", "2022-06-30"), ("2022-11-01", "2022-11-30"), ("2026-05-25", "2026-06-20")):
    x = wr[a:e]
    print("  ", " · ".join("%s %.1fx" % (t.date(), v) for t, v in x.items()) or "%s keine Daten" % a)
# Rang nach der in §27.14 (07.12., vor diesem Blick) gesetzten Definition: Umsatz / eigener 365-T-Median (Tag eingeschlossen), Nullgebühr-Zeit leer, Perzentil im wachsenden Fenster
s27 = norm / norm.rolling(365, min_periods=180).median()
r27 = s27.expanding(min_periods=365).rank(pct=True)
jahr = u.rolling(365, min_periods=180).rank(pct=True)
print("\nStärkster Umsatztag je Absturz: Rang nach §27.14 (ab 90 % = hoch) · Rang im letzten Jahr (roher Umsatz)")
for a, e in (("2018-11-14", "2018-12-16"), ("2020-03-08", "2020-03-16"), ("2022-05-09", "2022-05-13"), ("2022-06-13", "2022-06-18"), ("2022-11-08", "2022-11-10"), ("2026-02-03", "2026-02-07"), ("2026-06-03", "2026-06-07"), ("2026-06-25", "2026-07-02")):
    x = u[a:e]
    t = x.idxmax()
    print("  %s..%s: %s %+.0f %% am Tag, %.1f x Median, Rang §27.14 %s, Rang im Jahr %.0f %%, q Vortag %.2f" % (a, e, t.date(), 100 * (np.exp(lr[t]) - 1), R[t], "%.0f %%" % (100 * r27[t]) if r27.get(t) == r27.get(t) else "nicht bestimmbar", 100 * jahr[t], q.shift(1)[t]))

"""Trendfilter Großwerte — MACHBARKEIT Fassung 2 (19.11.2026): nur Zählungen, KEINE Erträge, kein Rang gegen Halten.

    python Basisinfos/Spot_Voranalyse_04_10/tg_grosswerte_machbarkeit.py

Nur lesend: data/_spot/coinmetrics.db (BTC ab 2010, ETH ab 2015-08) und data/messdaten.db (übrige, USD, Binance ab 2017-08).
Gezählt je Asset: Datenlänge, bestätigte Abstürze (Zickzack -50 %/+100 % wie ma_messung.phasen, dazu -30 %/+43 %),
davon wie viele NICHT zeitgleich mit einem BTC-Absturz derselben Stufe liegen (Hoch-Tief-Strecken überlappen weniger als 50 %),
und Zustandswechsel je Form: F1 10-Monats-Linie, F2 50-Tage-Linie, F3 Vorzeichen des 28-Tage-Ertrags.
"""
import os
import sqlite3
import sys

import pandas as pd

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.stdout.reconfigure(encoding="utf-8")


def cm(asset):
    c = sqlite3.connect("file:data/_spot/coinmetrics.db?mode=ro", uri=True)
    P = pd.read_sql("SELECT tag, PriceUSD FROM tag WHERE asset=? AND PriceUSD IS NOT NULL", c, params=(asset,), parse_dates=["tag"])
    c.close()
    return P.set_index("tag").PriceUSD.asfreq("D").ffill()


def md(sym):
    c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
    P = pd.read_sql("SELECT date, close FROM price_history_ohlc WHERE assetklasse='krypto' AND currency='USD' AND symbol=?", c,
                    params=(sym,), parse_dates=["date"])
    c.close()
    return P.set_index("date").close.sort_index().asfreq("D").ffill()


def zickzack(px, ab):
    auf = 1 / (1 - ab)
    aus, ht, hp, tt, tp, r = [], px.index[0], px.iloc[0], None, None, "auf"
    for t, p in px.items():
        if r == "auf":
            if p > hp:
                ht, hp = t, p
            elif p <= hp * (1 - ab):
                r, tt, tp = "ab", t, p
        else:
            if p < tp:
                tt, tp = t, p
            elif p >= tp * auf:
                aus.append((ht, tt, tp / hp - 1))
                r, ht, hp = "auf", t, p
    return aus


def ueberlapp(a, b):
    s, e = max(a[0], b[0]), min(a[1], b[1])
    return max((e - s).days, 0) / max((a[1] - a[0]).days, 1)


def wechsel(px):
    M = px.resample("ME").last()
    f1 = (M > M.rolling(10).mean()).where(M.rolling(10).count() == 10).dropna()
    f2 = (px > px.rolling(50).mean()).where(px.rolling(50).count() == 50).dropna()
    f3 = (px / px.shift(28) > 1).where(px.shift(28).notna()).dropna()
    return [int(f.astype(bool).ne(f.astype(bool).shift()).iloc[1:].sum()) for f in (f1, f2, f3)]


REIHEN = {"BTC (CM)": cm("btc"), "ETH (CM)": cm("eth")}
for s in ("SOL", "BNB", "XRP", "ADA", "LINK", "LTC", "DOGE", "TRX", "AVAX", "DOT"):
    REIHEN[s] = md(s)
BTC = REIHEN["BTC (CM)"]
BZ = {ab: zickzack(BTC, ab) for ab in (0.5, 0.3)}

print("Asset | Daten ab | bestätigte Abstürze -50 % (davon nicht zeitgleich mit BTC) | -30 % (davon nicht zeitgleich) | Wechsel F1 / F2 / F3")
for n, px in REIHEN.items():
    zeile = [n, str(px.index[0].date())]
    for ab in (0.5, 0.3):
        ph = zickzack(px, ab)
        eigen = [p for p in ph if all(ueberlapp((p[0], p[1]), (b[0], b[1])) < 0.5 for b in BZ[ab])] if not n.startswith("BTC") else ph
        zeile.append("%d (%d)" % (len(ph), len(eigen)))
    zeile.append("%d / %d / %d" % tuple(wechsel(px)))
    print(" | ".join(zeile))

print("\nBTC und ETH -50 %: Hoch -> Tief, Rückgang")
for n in ("BTC (CM)", "ETH (CM)"):
    for h, t, d in zickzack(REIHEN[n], 0.5):
        print("  %s %s -> %s %.0f %%" % (n, h.date(), t.date(), 100 * d))
print("\nSOL -50 % und -30 %:")
for ab in (0.5, 0.3):
    for h, t, d in zickzack(REIHEN["SOL"], ab):
        print("  %.0f %%: %s -> %s %.0f %%" % (100 * ab, h.date(), t.date(), 100 * d))


# ---- Teil 2: Blockregel des Messstandards je Form (messnorm: Block = erster Abstand, bei dem die Autokorrelation der
# Tageswirkung unter 0,15 fällt, mindestens 15 T; unter 20 Blöcken KEIN BEFUND). Tageswirkung = Position x Tagesertrag
# ist bei einem Zustandsfilter durch die POSITION gebunden; gezählt wird hier die Autokorrelation der Position (obere Schranke).
import numpy as np  # noqa: E402


def zustaende(px):
    M = px.resample("ME").last()
    f1 = (M > M.rolling(10).mean()).where(M.rolling(10).count() == 10).dropna().astype(bool)
    f1 = f1.reindex(px.index, method="ffill").dropna().astype(float)
    f2 = (px > px.rolling(50).mean()).where(px.rolling(50).count() == 50).dropna().astype(float)
    f3 = (px / px.shift(28) > 1).where(px.shift(28).notna()).dropna().astype(float)
    return {"F1": f1, "F2": f2, "F3": f3}


def blocklaenge(z):
    for lag in range(15, 2000):
        if z.autocorr(lag) < 0.15:
            return lag
    return 2000


print("\nBlockregel je Form: Blocklänge (Autokorrelation der Position < 0,15) · Zahl der Blöcke im ganzen Zeitraum")
for n in ("BTC (CM)", "ETH (CM)", "SOL", "XRP", "LINK", "AVAX"):
    zs = zustaende(REIHEN[n])
    print("  %-9s " % n + " · ".join("%s Block %d T → %d Blöcke" % (f, blocklaenge(z), len(z) // blocklaenge(z)) for f, z in zs.items()))


# ---- Teil 3: Kohorte G1 nach der H-Regel (Spot §14.2), Eintritt am ersten Monatsersten, an dem ein Altcoin an drei Monatsersten
# in Folge 90-T-Umsatzrang <= 30 hat und >= 730 T Kurs (nur Daten bis zum Vortag). Ohne ETH/SOL-Sonderregel. Ohne die 11 Reihen
# mit Status 'uebernommen' ist hier NICHT gefiltert (Zählung, Obergrenze).
SONDER = {"AEUR", "AUD", "EUR", "EURI", "GBP", "PAXG", "WBTC", "WBETH", "BNSOL", "BFUSD", "BUSD", "FDUSD", "PAX", "TUSD", "USD1", "USDC",
          "USDP", "USDSOLD", "XUSD"}
c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
k = pd.read_sql("SELECT symbol, date, close, volume FROM price_history_ohlc WHERE assetklasse='krypto' AND currency='USD'", c,
                parse_dates=["date"])
c.close()
K = k.pivot(index="date", columns="symbol", values="close").sort_index().asfreq("D")
U = k.assign(u=k.close * k.volume).pivot(index="date", columns="symbol", values="u").sort_index().asfreq("D")
ret = K.pct_change(fill_method=None)
ALT = [s for s in K.columns if s not in SONDER and s != "BTC" and ret[s].abs().median() >= 0.002]
ERST = K[ALT].apply(lambda x: x.first_valid_index())
U90 = U[ALT].rolling(90, min_periods=30).mean().shift(1)
eintritt = {}
monate = pd.date_range("2018-03-01", "2026-09-01", freq="MS")
R = {}
for m in monate:
    da = [s for s in ALT if pd.notna(K.at[m, s])]
    R[m] = U90.loc[m, da].dropna().rank(ascending=False)
for i, m in enumerate(monate[2:], start=2):
    for s, x in R[m].items():
        if s in eintritt:
            continue
        if x <= 30 and R[monate[i - 1]].get(s, 999) <= 30 and R[monate[i - 2]].get(s, 999) <= 30 and (m - ERST[s]).days >= 730:
            eintritt[s] = m
E = pd.Series(eintritt).sort_values()
print("\nKohorte G1 nach H-Regel: %d Altcoins treten ein (erster Eintritt %s)" % (len(E), E.min().date()))
print("  Eintritte je Jahr: " + ", ".join("%d: %d" % (j, n) for j, n in E.groupby(E.dt.year).size().items()))
print("  ETH %s · SOL %s" % (E.get("ETH", "nie"), E.get("SOL", "nie")))
dauer = {s: (min(K[s].last_valid_index(), pd.Timestamp("2026-09-20")) - m).days for s, m in E.items()}
print("  Beobachtungsdauer ab Eintritt: Median %d T · Summe %d Asset-Jahre" % (int(np.median(list(dauer.values()))), sum(dauer.values()) // 365))

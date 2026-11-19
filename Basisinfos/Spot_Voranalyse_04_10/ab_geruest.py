"""Gemeinsames Gerüst für Aufteilung (Vorabfestlegung_Aufteilung_BTC_Alts_19_11.md) und Trendfilter je Asset
(Vorabfestlegung_Trendfilter_je_Asset_19_11.md): Kurse, Währung, Bereinigung, Universum, Kohorte. NUR LESEND (mode=ro).

    python Basisinfos/Spot_Voranalyse_04_10/ab_geruest.py      # Selbstauskunft: Bereinigungsliste, Universum, Kohorte

AUSLEGUNG, vor jeder Messung festgelegt (19.11.2026):
- Sprung: zwei aufeinanderfolgende Kurse einer Rohreihe mit >= 2 Kalendertagen Abstand (mind. ein fehlender Tag) und Verhältnis
  > 5 oder < 0,2 -> die Reihe ENDET am letzten Kurs vor der Lücke (Trendfilter 2.1 §3). Ein späteres Stück zählt nicht.
- Tausch/Umbenennung (MATIC->POL, FTM->S, EOS->A, RNDR->RENDER, AGIX/OCEAN->FET): Ende ohne Verlust (Art 'tausch').
- 'uebernommen' (11 Reihen, nicht Binance): aus dem UNIVERSUM (Kohorte) ausgeschlossen; für einen Wert DEINES Bestands (T1) wird
  die Reihe genutzt, ihr Ende ist dann Datenende, keine Einstellung.
- Kurse innerhalb der Lebensdauer vorwärts gefüllt, außerhalb NaN. Messende 2026-09-20 (Ende der Messbasis).
"""
import os
import sqlite3
import sys

import numpy as np
import pandas as pd

WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(WURZEL)
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

ENDE = pd.Timestamp("2026-09-20")
SONDER = {"AEUR", "AUD", "EUR", "EURI", "GBP", "PAXG", "WBTC", "WBETH", "BNSOL", "BFUSD", "BUSD", "FDUSD", "PAX", "TUSD", "USD1", "USDC",
          "USDP", "USDSOLD", "XUSD"}
TAUSCH = {"MATIC": "POL", "FTM": "S", "EOS": "A", "RNDR": "RENDER", "AGIX": "FET", "OCEAN": "FET"}
EPOCHEN = (("bis 2020", None, "2020-12-31"), ("E2", "2021-01-01", "2024-01-10"), ("E3", "2024-01-11", None))


def eurusd():
    F = pd.read_csv(os.path.join("data", "_spot", "ma_eurusd_ezb.csv"), parse_dates=["tag"]).set_index("tag").eurusd
    return F.asfreq("D").ffill()


def in_eur(usd):
    F = eurusd()
    return usd / F.reindex(usd.index).ffill().bfill()


def cm_usd(asset):
    c = sqlite3.connect("file:data/_spot/coinmetrics.db?mode=ro", uri=True)
    P = pd.read_sql("SELECT tag, PriceUSD FROM tag WHERE asset=? AND PriceUSD IS NOT NULL", c, params=(asset,), parse_dates=["tag"])
    c.close()
    return P.set_index("tag").PriceUSD.asfreq("D").ffill().loc[:ENDE]


def binance_roh():
    """-> (K Schlusskurse USD roh, Tagesindex mit NaN-Lücken; U Umsatz USD; status je Symbol)."""
    c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
    k = pd.read_sql("SELECT symbol, date, close, volume FROM price_history_ohlc WHERE assetklasse='krypto' AND currency='USD'", c,
                    parse_dates=["date"])
    st = dict(c.execute("SELECT symbol, status FROM messreihen_status WHERE assetklasse='krypto'").fetchall())
    c.close()
    k = k[(k.close > 0) & (k.date <= ENDE)]
    K = k.pivot(index="date", columns="symbol", values="close").sort_index().asfreq("D")
    U = k.assign(u=k.close * k.volume).pivot(index="date", columns="symbol", values="u").sort_index().asfreq("D").reindex(K.index)
    return K, U, st


def bereinige(K, status):
    """-> (Kc gefüllt innerhalb der Lebensdauer, ende: Symbol -> (letzter Tag, Art), schnitte: Liste)."""
    Kc, ende, schnitte = {}, {}, []
    for s in K.columns:
        r = K[s].dropna()
        if r.empty:
            continue
        tage = r.index.to_series().diff().dt.days.values
        q = (r / r.shift(1)).values
        cut = None
        for i in range(1, len(r)):
            if tage[i] >= 2 and (q[i] > 5 or q[i] < 0.2):
                cut = i
                break
        if cut is not None:
            schnitte.append((s, r.index[cut - 1].date(), r.index[cut].date(), float(q[cut])))
            r = r.iloc[:cut]
        letzt = r.index[-1]
        if cut is not None:
            art = "schnitt"
        elif s in TAUSCH:
            art = "tausch"
        elif status.get(s) == "uebernommen":
            art = "uebernommen"
        elif status.get(s) == "eingestellt" and letzt < ENDE - pd.Timedelta(days=10):
            art = "eingestellt"
        else:
            art = "handelnd"
        Kc[s] = r.reindex(pd.date_range(r.index[0], letzt)).ffill()
        ende[s] = (letzt, art)
    Kc = pd.DataFrame(Kc).reindex(K.index)
    return Kc, ende, schnitte


def universum(Kc, ende):
    """Altcoins der Kohorte: ohne BTC, Sonder, stabile (Median |Tagesertrag| < 0,2 %), 'uebernommen'."""
    ret = Kc.pct_change(fill_method=None)
    stabil = {s for s in Kc.columns if ret[s].abs().median() < 0.002}
    return [s for s in Kc.columns if s != "BTC" and s not in SONDER and s not in stabil and ende[s][1] != "uebernommen"], stabil


def kohorte(Kc, U, alts):
    """H-Regel: am Monatsersten m Rang <= 30 im 90-T-Umsatz (bis Vortag) an m, m-1, m-2 und >= 730 T Kurs. -> Symbol -> Eintritt."""
    ERST = Kc[alts].apply(lambda x: x.first_valid_index())
    U90 = U[alts].rolling(90, min_periods=30).mean().shift(1)
    monate = pd.date_range("2018-03-01", ENDE, freq="MS")
    R = {}
    for m in monate:
        da = [s for s in alts if pd.notna(Kc.at[m, s])]
        R[m] = U90.loc[m, da].dropna().rank(ascending=False)
    ein = {}
    for i in range(2, len(monate)):
        m = monate[i]
        for s, x in R[m].items():
            if s not in ein and x <= 30 and R[monate[i - 1]].get(s, 999) <= 30 and R[monate[i - 2]].get(s, 999) <= 30 \
                    and (m - ERST[s]).days >= 730:
                ein[s] = m
    return pd.Series(ein).sort_values()


def zickzack(px, ab=0.5):
    """Abstürze Hoch -> Tief (mind. -ab), bestätigt bei +1/(1-ab)-1 vom Tief; der laufende zählt mit (bestaetigt=False)."""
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
                aus.append((ht, tt, tp / hp - 1, True))
                r, ht, hp = "auf", t, p
    if r == "ab":
        aus.append((ht, tt, tp / hp - 1, False))
    return aus


_CACHE = {}


def lade():
    """Alles auf einmal (zwischengespeichert): Kc (USD), Ke (EUR), U, ende, schnitte, alts, stabil, Kohorte, BTC/ETH CoinMetrics."""
    if "x" not in _CACHE:
        K, U, st = binance_roh()
        Kc, ende, schnitte = bereinige(K, st)
        alts, stabil = universum(Kc, ende)
        koh = kohorte(Kc, U, alts)
        F = eurusd()
        Ke = Kc.div(F.reindex(Kc.index).ffill().bfill(), axis=0)
        btc, eth = cm_usd("btc"), cm_usd("eth")
        _CACHE["x"] = {"Kc": Kc, "Ke": Ke, "U": U, "ende": ende, "schnitte": schnitte, "alts": alts, "stabil": stabil, "kohorte": koh,
                       "status": st, "btc_usd": btc, "eth_usd": eth, "btc_eur": in_eur(btc), "eth_eur": in_eur(eth)}
    return _CACHE["x"]


if __name__ == "__main__":
    X = lade()
    print("Sprünge (Reihe endet vor der Lücke): %d" % len(X["schnitte"]))
    for s, a, b, q in sorted(X["schnitte"]):
        print("  %-8s %s -> %s  x%.4g" % (s, a, b, q))
    arten = pd.Series({s: v[1] for s, v in X["ende"].items()})
    print("Enden nach Art: " + ", ".join("%s %d" % (k, v) for k, v in arten.value_counts().items()))
    print("Tausch: " + ", ".join("%s->%s (%s)" % (s, TAUSCH[s], X["ende"][s][0].date()) for s in TAUSCH if s in X["ende"]))
    print("Universum Altcoins %d · stabil ausgeschlossen %d · Sonder %d" % (len(X["alts"]), len(X["stabil"]),
                                                                        len(SONDER & set(X["Kc"].columns))))
    k = X["kohorte"]
    print("Kohorte H-Regel: %d Eintritte, erster %s, ETH %s, SOL %s" % (len(k), k.min().date(), k.get("ETH"), k.get("SOL")))
    print("BTC-Abstürze -50 % (EUR, CoinMetrics): " + " · ".join("%s->%s %.0f %%%s" % (h.date(), t.date(), 100 * d, "" if b else " laufend")
                                                                 for h, t, d, b in zickzack(X["btc_eur"])))

"""Kryptophase BTC - wie wuerden Definitionsvarianten fuer "Baerenmarkt" und "Uebergang" die Vergangenheit einteilen? (M §5, E-220)

    python Basisinfos/Rechenkern_02_10/uebergang_beschreibung.py

BESCHREIBUNG, keine Messung (E-216): kein Ertrag, keine Nullwelt, kein Urteil "traegt". Es wird nur gezaehlt, WANN welche Variante
einen Zustand ausgerufen haette und wie oft sie zurueckfiel.
VERBLINDET (E-200): Daten werden HART am 30.11.2026 abgeschnitten - nichts ab 01.12.2026 fliesst ein.
Nur lesend (mode=ro): data/_spot/coinmetrics.db. Kein Netz, kein Betriebscode. Schreibt nur uebergang_beschreibung.txt neben dieses Skript.

Zustaende je Tag, nur aus Daten bis zu diesem Tag (kausal):
  Aufwaerts  -> Baerenmarkt : Schluss <= Rekord x (1 - G)                      (G = Baerenmarkt-Grenze)
  Baerenmarkt -> Uebergang  : Startregel (E / Q / J, unten)
  Uebergang  -> Baerenmarkt : Schluss unter dem Tief der Episode (neues Tief)
  Uebergang  -> Aufwaerts   : A1 neuer Rekord  |  A2 Rueckgang vom Rekord wieder kleiner als G/2
Startregeln:
  E-R : Schluss >= Episodentief x (1 + R)
  Q   : q > 0,50, nachdem q in der Episode <= 0,20 war (q wie E-64/E-229: MVRV, Drawdown/Vola, Kurs/1400-T, Perzentile ab 2013)
  J   : Schluss > 365-T-Schnitt, nachdem der Kurs in der Episode darunter war
"""
import os
import sqlite3

import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
AUS = os.path.join("Basisinfos", "Rechenkern_02_10", "uebergang_beschreibung.txt")
SCHNITT = pd.Timestamp("2026-11-30")
Z = []


def out(s=""):
    Z.append(s)
    print(s)


c = sqlite3.connect("file:data/_spot/coinmetrics.db?mode=ro", uri=True)
cm = pd.read_sql("SELECT tag, PriceUSD AS kurs, CapMVRVCur AS mvrv FROM tag WHERE asset='btc' ORDER BY tag", c, parse_dates=["tag"]).set_index("tag")
c.close()
cm = cm[cm.index <= SCHNITT]
p = cm["kurs"].dropna().asfreq("D").ffill()
mvrv = cm["mvrv"].asfreq("D").ffill().reindex(p.index)
IDX = p.index
AB = pd.Timestamp("2013-01-01")


def pct_ab2013(x):
    x = x[x.index >= AB]
    return x.expanding(min_periods=365).rank(pct=True).reindex(IDX)


lr = np.log(p).diff()
dd = p / p.cummax() - 1
vol = lr.rolling(365, min_periods=300).std() * np.sqrt(365)
s1400 = p.rolling(1400, min_periods=1400).mean()
teile = [pct_ab2013(mvrv), 1 - pct_ab2013(-dd / vol), pct_ab2013(p / s1400)]
verf = sum(t.notna().astype(int) for t in teile)
q = (sum(t.fillna(0) for t in teile) / verf).where(verf >= 2)
s365 = p.rolling(365, min_periods=365).mean()


def lauf(G, start, aufw):
    zust, rek, tief, unter = "A", p.iloc[0], None, False
    wechsel = []
    for t in IDX:
        x = p[t]
        if zust == "A":
            rek = max(rek, x)
            if x <= rek * (1 - G):
                zust, tief, unter = "B", x, False
                wechsel.append((t, "Baerenmarkt", x, x / rek - 1))
            continue
        # Baerenmarkt oder Uebergang
        if x > rek or (aufw == "A2" and zust == "U" and x / rek - 1 > -G / 2):
            zust = "A"
            rek = max(rek, x)
            wechsel.append((t, "Aufwaerts", x, x / rek - 1))
            continue
        if x < tief:
            tief = x
            if zust == "U":
                zust = "B"
                wechsel.append((t, "zurueck Baerenmarkt", x, x / rek - 1))
            unter = False
        if zust == "B":
            if start[0] == "E":
                an = x >= tief * (1 + start[1])
            elif start[0] == "Q":
                qt = q.get(t, np.nan)
                if not np.isnan(qt) and qt <= 0.20:
                    unter = True
                an = unter and not np.isnan(qt) and qt > 0.50
            else:
                st = s365.get(t, np.nan)
                if not np.isnan(st) and x < st:
                    unter = True
                an = unter and not np.isnan(st) and x > st
            if an:
                zust = "U"
                wechsel.append((t, "Uebergang", x, x / rek - 1))
    return wechsel, zust


out("Kryptophase BTC - Definitionsvarianten, beschrieben auf CoinMetrics-Schlusskursen %s bis %s (hart geschnitten 30.11.2026)"
    % (IDX[0].date(), IDX[-1].date()))
out("q verfuegbar ab %s" % q.dropna().index[0].date())
out()
for G in (0.35, 0.50, 0.60):
    for start in (("E", 0.5), ("E", 1.0), ("Q", None), ("J", None)):
        for aufw in ("A1", "A2"):
            name = "G %d %% | Start %s | %s" % (G * 100, start[0] + ("-%d %%" % (start[1] * 100) if start[1] else ""), aufw)
            w, ende = lauf(G, start, aufw)
            rueck = sum(1 for x in w if x[1].startswith("zurueck") and x[0].year >= 2013)
            out("=== %s  (Rueckfaelle ab 2013: %d, Stand am Datenende: %s)" % (name, rueck, {"A": "Aufwaerts", "B": "Baerenmarkt", "U": "Uebergang"}[ende]))
            tief_t = None
            for t, s, x, d in w:
                if s == "Baerenmarkt" or s.startswith("zurueck"):
                    tief_t = None
                if t.year >= 2013:
                    extra = ""
                    if s == "Uebergang" or s == "Aufwaerts":
                        # Tief der laufenden Episode bis zu diesem Tag
                        b0 = max([u for u, s2, _, _ in w if (s2 == "Baerenmarkt") and u <= t] or [IDX[0]])
                        seg = p[b0:t]
                        extra = "  | Tief %s (%.0f), %d T danach" % (seg.idxmin().date(), seg.min(), (t - seg.idxmin()).days)
                    out("   %s  %-20s %10.0f  vom Rekord %+5.0f %%%s" % (t.date(), s, x, d * 100, extra))
            out()

with open(AUS, "w", encoding="utf-8") as f:
    f.write("\n".join(Z) + "\n")

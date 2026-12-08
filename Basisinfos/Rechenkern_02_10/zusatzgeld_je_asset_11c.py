"""N Frage 11 c - Kurse BTC/ETH/SOL an den Kapitulationsbestaetigungen (Regel E-229, Fassung 1) - BESCHREIBUNG, keine Messung (E-216).

    python Basisinfos/Rechenkern_02_10/zusatzgeld_je_asset_11c.py

Nimmt den Datenteil und die Regel unveraendert aus boden_eigene_variante.py (Zeilen 1-183, Siegel ae48e8a8) und beschreibt je
Bestaetigung (neuer Hinweis nach > 30 T ohne Regeltag) Kurs, weiteres Minimum in 365 T und Kursfaktor nach 180/365 T je Asset -
ab dem Schlusskurs des Bestaetigungstags t UND ab t+1 (fruehester handelbarer Kurs, Spot §8.8; Nachtrag nach Gegenpruefung 08.12.).
Nur lesend (mode=ro); ETH aus data/_spot/coinmetrics.db, SOL aus data/messdaten.db (Binance, ab 11.08.2020). Daten bis 04.10. bzw.
SOL 20.09.2026 - vor der Pruefzeit (01.12.2026). Schreibt nur zusatzgeld_je_asset_11c.txt neben dieses Skript.
"""
import os, sys
HIER = os.path.dirname(os.path.abspath(__file__))
_kopf = open(os.path.join(HIER, "boden_eigene_variante.py"), encoding="utf-8").read().splitlines()[:183]
exec("\n".join(_kopf).replace('os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))',
                               'os.chdir(os.path.dirname(os.path.dirname(HIER)))'))
import pandas as pd, numpy as np
r = an["REGEL E-229: Sturz und q(Vortag) <= 0,20"]
tage = list(r[r].index)
out("Regeltage: " + ", ".join(str(t.date()) for t in tage))
# Cluster: neuer Hinweis nach > 30 T ohne Regeltag
cl=[]; 
for t in tage:
    if not cl or (t-cl[-1][-1]).days>30: cl.append([t])
    else: cl[-1].append(t)
c=ro("data/_spot/coinmetrics.db")
eth=pd.read_sql("SELECT tag, PriceUSD AS kurs FROM tag WHERE asset='eth' ORDER BY tag",c,parse_dates=["tag"]).set_index("tag")["kurs"].asfreq("D").ffill()
c.close()
c=ro("data/messdaten.db")
sol=pd.read_sql("SELECT date, close FROM price_history_ohlc WHERE assetklasse='krypto' AND currency='USD' AND symbol IN ('SOL','SOLUSDT') ORDER BY date",c,parse_dates=["date"])
c.close()
out(f"SOL Zeilen {len(sol)} {sol.date.min().date()} bis {sol.date.max().date()}")
sol=sol.groupby("date")["close"].last().asfreq("D").ffill()
out(f"Daten bis: BTC {p.index.max().date()} ETH {eth.index.max().date()} SOL {sol.index.max().date()}")
def zeile(s, d):
    if d not in s.index or pd.isna(s.get(d)): return "—"
    x=s[d]; ende=s.index.max()
    f=s[d:d+pd.Timedelta(days=365)]
    mn=f.min()/x-1; tmin=(f.idxmin()-d).days
    out=f"{x:,.0f}".replace(",",".") if x>=100 else f"{x:.2f}".replace(".",",")
    w=[]
    for h in (180,365):
        e=d+pd.Timedelta(days=h)
        w.append(f"{s[e]/x:.2f}".replace(".",",") if e<=ende else f"n.v.({(ende-d).days}T)")
    return f"{out} | Min 365T {mn*100:+.0f} % (+{tmin} T) | x180 {w[0]} | x365 {w[1]}"
for k_ in cl:
    d=k_[0]
    out(f"\nBestaetigung {d.date()} (Regeltage im Cluster: {len(k_)}, bis {k_[-1].date()})")
    for n,s in (("BTC",p),("ETH",eth),("SOL",sol)):
        out(f"  {n} ab t   {zeile(s,d)}")
        out(f"  {n} ab t+1 {zeile(s,d+pd.Timedelta(days=1))}")
open(os.path.join(HIER, "zusatzgeld_je_asset_11c.txt"), "w", encoding="utf-8").write("\n".join(ZEILEN) + "\n")

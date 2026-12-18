"""M-Rest (Voranalyse M §7.4 Punkte 1 und 2): Wirkungsbild-Zahlen aus §4.6 mit eigenen Daten nachpruefen, und die EMPFINDLICHKEIT
JE ASSET (Katalog K29 Treiber, K40 Liquiditaet, K42 Termine) beschreiben. (M §9, E-282)
    python Basisinfos/Rechenkern_02_10/m_rest_beschreibung.py

BESCHREIBUNG, keine Messung (E-216): kein Urteil "traegt", keine Nullwelt, keine Pruefung, ob eine frueher geschaetzte Empfindlichkeit
die spaetere Bewegung ordnet (das ist die Frage von K29 - sie gehoert nach K/P3). Schutz statt Verblindung: Daten HART am 30.11.2026.
Nur lesend: data/messdaten.db (mode=ro; Krypto bis 20.09.2026, Wertpapiere bis 03.09.2026), data/_ra/m8_fred.csv, m9_fred.csv,
m9_cpi_termine.csv (Schreiber hole_m8_fred.py, hole_m9_fred.py), agent.cycles (FOMC-Termine, nur importiert). Schreibt nur
m_rest_beschreibung.txt.

REGELN (festgelegt VOR dem ersten Lauf, 16.12.2026):
  TEIL W  Wirkungsbild nachpruefen: jede Zahl aus §4.6 einzeln gegen eigene Daten (Schlusskurse; "Tag" = Schluss Vortag -> Schluss
          Tag; "Jahr" = Schluss letzter Handelstag Vorjahr -> Schluss letzter Handelstag; Tiefs/Hochs = Tagesschluss, wo die Quelle
          nur Schluesse hat - Intraday-Angaben sind dann NICHT nachpruefbar und werden so markiert). Urteil je Zahl:
            OK = eigene Zahl innerhalb 3 Pp (Prozentangaben) bzw. 5 % (Niveaus) der Angabe; ABWEICHUNG = sonst; NICHT PRUEFBAR = keine
            eigene Reihe. Altcoins = alle Kryptowerte der messdaten.db ausser BTC und Stablecoins (Stablecoin = Median |Tagesrendite|
            ueber die ganze Reihe < 0,3 %), mit Kurs an beiden Enden; Ausgabe Median und Quartile, n.
          Krypto-ETF (IBIT, FBTC; ab 01/2024) als eigene Klasse (E-222) bei den Episoden ab 2024.
  TEIL S1 Empfindlichkeit je Asset gegen Treiber (K29) und Nettoliquiditaet (K40): Wochenrenditen (Freitagsschluss, log; fuer Krypto
          der Schluss am Freitag UTC), je Kalenderjahr 2018-2026 (2026 bis 18.09.), je Asset Korrelation und Beta (univariat) zu:
          Nasdaq (NASDAQCOM), Halbleiter (SOXX), Gold (GLD), Oel (DCOILWTICO), Dollar (DTWEXBGS), 2-J-Rendite (DGS2, Differenz in Pp),
          VIX (VIXCLS, log), Nettoliquiditaet (WALCL - WTREGEN - RRPONTSYD, Mittwochsstand, %-Aenderung; RRP ab 2013, vorher 0).
          Mindestens 40 Wochen je Jahr und Asset. Ausgabe: BTC, ETH, SOL einzeln; alle uebrigen Kryptowerte als Verteilung (Median,
          Quartile, n); dazu je Jahr der Treiber mit der hoechsten |Korrelation| fuer BTC.
  TEIL S2 Reaktion je Asset an Terminen (K42): FOMC-Erklaerungstage 2023 bis 20.09.2026 (agent.cycles) und CPI-Tage (BLS) im selben
          Zeitraum. Je Asset: Median |Tagesrendite| an Termintagen geteilt durch Median |Tagesrendite| an allen anderen Tagen
          (Faktor; Tageskerze UTC enthaelt die Erklaerung 18/19 UTC bzw. die CPI-Zahl 12:30/13:30 UTC). BTC, ETH, SOL, SPY, QQQ, TLT,
          GLD einzeln; uebrige Kryptowerte als Verteilung. Mindestens 15 Termine je Asset.
FASSUNG 2 nach Nachrechnung und Regelpruefung 16.12. (offen, alles nach dem ersten Blick):
  Fehler behoben: Netto-Liq mit RRPONTSYD in Mio. (Einheitenfehler - die Netto-Liq-Werte des ersten Laufs sind UNGUELTIG);
    Kuerzel, die es als Aktie und Krypto gibt, getrennt; Flut-Fenster tiefster/hoechster SCHLUSS; Krypto-Woche am selben Tag
    geschnitten wie der Treiber (Feiertage); S2-Vergleich nur Werktage (Krypto-Wochenenden sind ruhig), CPI ohne
    Saisonfaktor-Revision; FOMC-Folgetag als Auskunft.
  Urteile: "deckt sich / deckt sich NICHT / nicht pruefbar" statt OK/ABWEICHUNG; Grenzangaben ("ueber -50 %", "unter 1,5 %") als
    Grenze gelesen; Intraday-Angaben (VIX 65, EUR/CHF -30, GBP 1,035) nicht pruefbar; Gold 2011 ueber das Tageshoch; Angaben zu
    anderen Groessen (DXY, Rohstoffindex, Anleihen weltweit) nicht pruefbar oder gegen die richtige Groesse; BTC und IBIT im
    selben Fenster.
  Altcoins: Fiat-Paare (ISO 4217), verpackte Werte (Korrelation > 0,97 mit BTC/ETH/SOL) und Gold-Token (> 0,90 mit GLD) sind keine
    Altcoins; ETH/SOL in W mitgezaehlt, in S1/S2 einzeln; eingestellte Werte gezaehlt und ausgewiesen.
  Gestrichen (Auswahl im Rauschen): "Treiber mit der hoechsten |r| je Jahr" und der Quotient Altcoin-Beta/BTC-Beta; neu gepoolt
    2023 bis Datenende und das Band (+-0,27 je Jahr).
  Rechte Dritter (Rohreihen nur lokal, in Dokumenten nur abgeleitete Kennzahlen): Binance (Krypto), Yahoo-Herkunft der
    Wertpapierreihen in messdaten.db (ROT, E-204: nur Beschreibung/Gegenprobe), Coinbase, Nikkei, Cboe, Nasdaq, OECD (CC BY),
    ICE; amtlich frei: Fed H.10, BLS, US-Treasury.
NACHTRAG nach dem ersten Lauf (offen): Teil S1 zusaetzlich BTC 2026 aus Coinbase (CBBTCUSD) bis 27.11., weil messdaten am 20.09.
endet und 2026 sonst unter 40 Wochen bleibt (E-135 T4).
"""
import os
import warnings
warnings.filterwarnings("ignore")
import sqlite3
import sys

import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.getcwd())
from agent.cycles import FOMC_ERKLAERUNG_2023_2025, FOMC_MEETING_DATES_2026  # noqa: E402

AUS = os.path.join("Basisinfos", "Rechenkern_02_10", "m_rest_beschreibung.txt")
SCHNITT = pd.Timestamp("2026-11-30")
Z = []


def out(s=""):
    Z.append(s)
    print(s)


fr = pd.concat([pd.read_csv("data/_ra/m8_fred.csv", parse_dates=["datum"]), pd.read_csv("data/_ra/m9_fred.csv", parse_dates=["datum"])])
fr = fr[fr.datum <= SCHNITT]


def F(n):
    return fr[fr.reihe == n].drop_duplicates("datum").set_index("datum")["wert"].sort_index()


con = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
kr = pd.read_sql("SELECT symbol, assetklasse, date, close, low, high FROM price_history_ohlc WHERE date <= '2026-11-30'", con,
                 parse_dates=["date"])
con.close()
# Schluessel = Kuerzel; sieben Kuerzel gibt es als Aktie UND Kryptowert (BOND, C, DASH, DIA, MDT, STX, T) - Krypto bekommt dann
# den Schluessel "<kuerzel>.k" (Befund der Nachrechnung: vorher gewann die Aktie, und die Reihe war gemischt).
dopp = kr.groupby("symbol")["assetklasse"].nunique()
kr["key"] = np.where(kr.symbol.isin(dopp[dopp > 1].index) & (kr.assetklasse == "krypto"), kr.symbol + ".k", kr.symbol)
KL = kr.drop_duplicates("key").set_index("key")["assetklasse"]
C = {s: g.drop_duplicates("date").set_index("date")["close"].sort_index() for s, g in kr.groupby("key")}
LO = {s: g.drop_duplicates("date").set_index("date")["low"].sort_index() for s, g in kr.groupby("key")}
HI = {s: g.drop_duplicates("date").set_index("date")["high"].sort_index() for s, g in kr.groupby("key")}
KRYPTO = [s for s in C if KL[s] == "krypto"]
STABLE = [s for s in KRYPTO if C[s].pct_change().abs().median() < 0.003]
# keine Altcoins (Regel, Fassung 2): Waehrungscode nach ISO 4217 (Fiat-Paar), oder Tagesrenditen-Korrelation > 0,97 mit BTC, ETH
# oder SOL (verpackt), oder > 0,90 mit GLD (Gold-Token)
ISO = {"AUD", "BRL", "TRY", "RUB", "NGN", "UAH", "ZAR", "EUR", "GBP", "JPY", "ARS", "PLN", "RON", "MXN", "COP", "CZK", "IDR",
       "VND", "BIDR", "IDRT", "BVND"}
_ret = {s: C[s][C[s] > 0].pct_change() for s in ["BTC", "ETH", "SOL", "GLD"]}


def _huelle(s):
    x = C[s][C[s] > 0].pct_change()
    for b, g in (("BTC", .97), ("ETH", .97), ("SOL", .97), ("GLD", .90)):
        d = pd.concat([x, _ret[b]], axis=1).dropna()
        if len(d) >= 60 and d.corr().iloc[0, 1] > g:
            return b
    return None


KEIN_ALT = {s: "Fiat" for s in KRYPTO if s in ISO}
KEIN_ALT.update({s: "an " + b for s in KRYPTO if s not in STABLE and s not in ISO and s not in ("BTC", "ETH", "SOL")
                 for b in [_huelle(s)] if b})
ALTS = [s for s in KRYPTO if s not in STABLE and s not in KEIN_ALT and s not in ("BTC", "ETH", "SOL")]


def ver(x, a, b):
    """% Schluss a -> Schluss b (asof)."""
    if x is None or x.empty or pd.Timestamp(a) < x.index[0] or pd.Timestamp(b) > x.index[-1] + pd.Timedelta(days=3):
        return None
    va, vb = x.asof(pd.Timestamp(a)), x.asof(pd.Timestamp(b))
    if pd.isna(va) or pd.isna(vb) or va <= 0:
        return None
    return (vb / va - 1) * 100


def urteil(eigen, angabe, niveau=False):
    if eigen is None:
        return "nicht pruefbar"
    if angabe is None:
        return "(keine Zahl angegeben)"
    if niveau:
        return "deckt sich" if abs(eigen / angabe - 1) <= 0.05 else "deckt sich NICHT"
    return "deckt sich" if abs(eigen - angabe) <= 3 else "deckt sich NICHT"


def zeile(was, eigen, angabe, niveau=False, einheit="%", u=None):
    e = "-" if eigen is None else (f"{eigen:+.1f} {einheit}" if not niveau else f"{eigen:,.2f}")
    a = "-" if angabe is None else (f"{angabe:+.1f} {einheit}" if not niveau else f"{angabe:,.2f}")
    out(f"    {was:<58} Angabe {a:>12} | eigen {e:>12} | {u or urteil(eigen, angabe, niveau)}")


def alts(a, b):
    v = [ver(C[s], a, b) for s in ALTS + ["ETH", "SOL"] if C[s].index[0] <= pd.Timestamp(a) and C[s].index[-1] >= pd.Timestamp(b)]
    v = np.array([x for x in v if x is not None])
    if not len(v):
        return "Altcoins: keine Daten"
    q = np.percentile(v, [25, 50, 75])
    return f"Altcoins inkl. ETH/SOL, nur mit Kurs an beiden Enden (n {len(v)}): Median {q[1]:+.1f} %, Quartile {q[0]:+.1f} / {q[2]:+.1f} %"


nas, vix, nik, wal = F("NASDAQCOM"), F("VIXCLS"), F("NIKKEI225"), F("WALCL")
dol, oil, jpy = F("DTWEXBGS"), F("DCOILWTICO"), F("DEXJPUS")
btc, eth, spy, tlt, gld = C["BTC"], C["ETH"], C["SPY"], C["TLT"], C["GLD"]
cbb = F("CBBTCUSD")

out("M-REST - Wirkungsbild nachpruefen und Empfindlichkeit je Asset (Daten bis 30.11.2026; Krypto messdaten bis 20.09.2026)")
out(f"  Kryptowerte {len(KRYPTO)}, davon Stablecoins {len(STABLE)} ({', '.join(sorted(STABLE))}); keine Altcoins "
    f"{len(KEIN_ALT)} ({', '.join(f'{k} {v}' for k, v in sorted(KEIN_ALT.items()))}); Altcoins (ohne BTC/ETH/SOL) {len(ALTS)};"
    f" davon vor dem 20.09.2026 eingestellt {sum(C[s].index[-1] < pd.Timestamp('2026-09-01') for s in ALTS)}")
out()
out("TEIL W - Wirkungsbild §4.6 nachpruefen (Schlusskurse; Intraday-Angaben nur mit Tageshoch/-tief)")

out("  Straffung 2018 (Kalenderjahr):")
zeile("BTC", ver(btc, "2017-12-31", "2018-12-31"), -73)
zeile("ETH", ver(eth, "2017-12-31", "2018-12-31"), -80)
zeile("Anleihen lang (TLT)", ver(tlt, "2017-12-29", "2018-12-31"), None)
zeile("Gold (GLD)", ver(gld, "2017-12-29", "2018-12-31"), None)
zeile("Oel WTI", ver(oil, "2017-12-29", "2018-12-31"), None)
out("    " + alts("2017-12-31", "2018-12-31") + "  [Angabe: 'staerker als BTC']")

out("  Straffung 2022 + Energieschock (Kalenderjahr):")
zeile("BTC", ver(btc, "2021-12-31", "2022-12-31"), -65)
zeile("Nasdaq", ver(nas, "2021-12-31", "2022-12-30"), -33)
zeile("S&P 500 (SPY, Kurs)", ver(spy, "2021-12-31", "2022-12-30"), -18)
zeile("Anleihen lang USA (TLT) - Angabe 'weltweit'", ver(tlt, "2021-12-31", "2022-12-30"), -17,
      u="nicht pruefbar (andere Groesse; Global Aggregate fehlt)")
zeile("Gold (GLD)", ver(gld, "2021-12-31", "2022-12-30"), 0)
zeile("Oel WTI (Angabe 'Rohstoffe +16-22' = Index)", ver(oil, "2021-12-31", "2022-12-30"), None)
zeile("Kupfer (HG=F)", ver(C.get("HG=F"), "2021-12-31", "2022-12-30"), None)
zeile("Rohstoffindex DBC (Kurs)", ver(C.get("DBC"), "2021-12-31", "2022-12-30"), 19, u=None if C.get("DBC") is not None else
      "nicht pruefbar (keine Indexreihe)")
zeile("Dollar breit (DTWEXBGS; Angabe +8,5 = DXY)", ver(dol, "2021-12-31", "2022-12-30"), 8.5,
      u="nicht pruefbar (andere Groesse: DXY, Yahoo)")
zeile("Dollar breit 4. Quartal (Angabe -10 = DXY)", ver(dol, "2022-09-30", "2022-12-30"), -10,
      u="nicht pruefbar (andere Groesse: DXY, Yahoo)")
out("    " + alts("2021-12-31", "2022-12-31"))

out("  Lockerung 2019 (Kalenderjahr):")
zeile("S&P 500 (SPY, Kurs)", ver(spy, "2018-12-31", "2019-12-31"), 29)
zeile("Gold (GLD)", ver(gld, "2018-12-31", "2019-12-31"), 17)
zeile("BTC Jahr", ver(btc, "2018-12-31", "2019-12-31"), None)
b19 = btc["2019-01-01":"2019-12-31"]
zeile("BTC vom Jahreshoch (Schluss) bis Jahresende", (b19.iloc[-1] / b19.max() - 1) * 100, -45)
out(f"      (Jahreshoch-Schluss {b19.idxmax().date()}; tiefster Schluss danach {(b19[b19.idxmax():].min() / b19.max() - 1) * 100:+.1f} %)")
out("    " + alts("2018-12-31", "2019-12-31"))

out("  Schock Corona 12.03.2020:")
zeile("BTC am Tag (Schluss 11.03. -> 12.03.)", ver(btc, "2020-03-11", "2020-03-12"), -26)
zeile("BTC am Tag, Coinbase (Gegenprobe)", ver(cbb, "2020-03-11", "2020-03-12"), -26)
zeile("BTC Tagestief 12.03. gegen Schluss 11.03.", (LO["BTC"]["2020-03-12"] / btc["2020-03-11"] - 1) * 100, None)
bf = btc["2020-02-01":"2020-03-13"]
_v = (bf.min() / btc["2020-02-01":"2020-02-29"].max() - 1) * 100
zeile("BTC vom Februar-Hoch (Schluss) bis Tief (Schluss bis 13.03.)", _v, -50,
      u="deckt sich (Angabe 'ueber -50 %')" if _v <= -50 else None)
zeile("S&P 500 (SPY) am Tag", ver(spy, "2020-03-11", "2020-03-12"), -9.5)
zeile("Gold (GLD) am Tag", ver(gld, "2020-03-11", "2020-03-12"), -3)
out("    " + alts("2020-03-11", "2020-03-12"))

out("  Liquiditaetsflut 2020-21:")
zeile("Fed-Bilanz Anfang 03/2020 (Bio. USD)", wal.asof(pd.Timestamp("2020-03-04")) / 1e6, 4.2, niveau=True)
zeile("Fed-Bilanz Hoch (Bio. USD)", wal.max() / 1e6, 8.9, niveau=True)
out(f"      (Hoch am {wal.idxmax().date()}, also NACH dem BTC-Top; hoechster Stand 2020-21: "
    f"{wal['2020-01-01':'2021-12-31'].max() / 1e6:.2f} am {wal['2020-01-01':'2021-12-31'].idxmax().date()})")
zeile("BTC Hoch 11/2021 (Tageshoch, USD)", HI["BTC"]["2021-11-01":"2021-11-30"].max(), 69000, niveau=True)
out("    BTC-Dominanz 70 -> 40 %: NICHT PRUEFBAR (keine freie Marktkapitalisierungs-Historie im Projekt)")
_t0 = btc["2020-03-01":"2020-03-31"].idxmin()
_t1 = btc["2021-10-01":"2021-12-31"].idxmax()
out("    " + alts(_t0, _t1) + f"  (tiefster Schluss Corona {_t0.date()} -> hoechster Schluss {_t1.date()}; BTC " +
    f"{ver(btc, _t0, _t1):+.0f} %)")

out("  Yen-Carry-Abbau 05.08.2024 (Schluss 02.08. -> 05.08.):")
zeile("Nikkei 225", ver(nik, "2024-08-02", "2024-08-05"), -12.4)
zeile("VIX Schluss (Angabe intraday 65)", vix.asof(pd.Timestamp("2024-08-05")), 65, niveau=True,
      u="nicht pruefbar (intraday; FRED nur Schluss)")
zeile("S&P 500 (SPY)", ver(spy, "2024-08-02", "2024-08-05"), -3.0)
zeile("BTC Tagestief 05.08. (USD)", LO["BTC"]["2024-08-05"], 49000, niveau=True)
zeile("BTC Schluss 04.08. -> 05.08.", ver(btc, "2024-08-04", "2024-08-05"), -8)
zeile("Gold (GLD)", ver(gld, "2024-08-02", "2024-08-05"), -0.8)
zeile("BTC Schluss 02.08. -> 05.08. (gleiches Fenster wie IBIT)", ver(btc, "2024-08-02", "2024-08-05"), None)
zeile("Krypto-ETF IBIT 02.08. -> 05.08.", ver(C.get("IBIT"), "2024-08-02", "2024-08-05"), None)
out("    " + alts("2024-08-04", "2024-08-05"))
for mon, txt in (("2025-12", "BoJ-Erhoehung 12/2025"), ("2026-09", "BoJ-Erhoehung 09/2026")):
    m0 = pd.Timestamp(mon + "-01") - pd.Timedelta(days=1)
    m1 = pd.Timestamp(mon + "-01") + pd.offsets.MonthEnd(0)
    j = ver(jpy, m0, m1)
    out(f"    {txt}, ganzer Monat: Yen je USD {j:+.1f} % ({'Yen schwaecher' if j > 0 else 'Yen staerker'}), "
        f"BTC {ver(cbb, m0, m1):+.1f} % (Coinbase) - nicht pruefbar (ganzer Monat statt Termin; BoJ-Erklaerungstag nicht erhoben)")

out("  China-Stimulus 24.09.2024 (Schluss 23.09. -> 30.09.):")
zeile("Kupfer (HG=F)", ver(C.get("HG=F"), "2024-09-23", "2024-09-30"), 6.7)
out("    CSI 300 +14,5 %: NICHT PRUEFBAR (keine China-Aktienreihe im Projekt)")
zeile("BTC", ver(btc, "2024-09-23", "2024-09-30"), None)
zeile("Krypto-ETF IBIT", ver(C.get("IBIT"), "2024-09-23", "2024-09-30"), None)
out("    " + alts("2024-09-23", "2024-09-30"))

out("  Yuan-Abwertung 11.08.2015 (Schluss 10.08. -> 25.08.):")
zeile("Yuan je USD (DEXCHUS) 10.08. -> 13.08.", ver(F("DEXCHUS"), "2015-08-10", "2015-08-13"), None)
zeile("S&P 500 (SPY)", ver(spy, "2015-08-10", "2015-08-25"), None)
zeile("Schwellenlaender (EEM)", ver(C.get("EEM"), "2015-08-10", "2015-08-25"), None)
zeile("Kupfer (HG=F)", ver(C.get("HG=F"), "2015-08-10", "2015-08-25"), None)
zeile("Oel WTI", ver(oil, "2015-08-10", "2015-08-25"), None)
zeile("BTC (Coinbase)", ver(cbb, "2015-08-10", "2015-08-25"), None)

out("  Bankenstress 03/2023:")
zeile("USDC Tagestief 09.-13.03.2023 (Binance-Paar gegen USDT, nicht USD)",
      LO["USDC"]["2023-03-09":"2023-03-13"].min() if "USDC" in LO else None, 0.90, niveau=True)
zeile("BTC 12.03. -> 13.03. (Schluss)", ver(btc, "2023-03-12", "2023-03-13"), 18)
zeile("BTC 11.03. -> 13.03. (zwei Schluesse; '24 h' nur stuendlich pruefbar)", ver(btc, "2023-03-11", "2023-03-13"), 18)
zeile("BTC 10.03. -> 14.03. (Schluss)", ver(btc, "2023-03-10", "2023-03-14"), None)

out("  Europa:")
it = F("IRLTLT01ITM156N")
zeile("Italien 10 J, hoechstes Monatsmittel 2011/12 (%)", it["2011-01-01":"2012-12-31"].max(), 7.0, niveau=True)
de = F("IRLTLT01DEM156N")
_v = de["2012-01-01":"2012-12-31"].min()
zeile("Bund 10 J, tiefstes Monatsmittel 2012 (%)", _v, 1.5, niveau=True, u="deckt sich (Angabe 'unter 1,5 %')" if _v < 1.5 else None)
out("    Euro Stoxx 50 -35 %: NICHT PRUEFBAR (keine Reihe im Projekt)")
g11, h11 = gld["2011-01-01":"2011-12-31"], HI["GLD"]["2011-01-01":"2011-12-31"]
out(f"    Gold-Rekord 09/2011: hoechstes GLD-Tageshoch 2011 am {h11.idxmax().date()} -> "
    f"{'deckt sich' if h11.idxmax().month == 9 else 'deckt sich NICHT'} (hoechster GLD-Schluss am {g11.idxmax().date()}; Spot nicht im Projekt)")
eurchf = (F("DEXUSEU") / (1 / F("DEXSZUS"))).dropna()     # CHF je EUR = (USD/EUR) * (CHF/USD)
zeile("EUR/CHF 14.01. -> 15.01.2015 (Mittagskurs H.10; Angabe intraday -30)", ver(eurchf, "2015-01-14", "2015-01-15"), -30,
      u="nicht pruefbar (intraday; H.10 nur Mittagskurs)")
zeile("GBP/USD tiefster Mittagskurs 09-10/2022 (Angabe intraday 1,035)", F("DEXUSUK")["2022-09-01":"2022-10-31"].min(), 1.035,
      niveau=True, u="nicht pruefbar (intraday; H.10 nur Mittagskurs)")
out("  Brexit-Votum 23.06.2016 (Schluss 23.06. -> 24.06., bzw. -> 27.06.) - bisher nicht recherchiert:")
zeile("GBP/USD (H.10) 23.06. -> 24.06.", ver(F("DEXUSUK"), "2016-06-23", "2016-06-24"), None)
zeile("S&P 500 (SPY) 23.06. -> 27.06.", ver(spy, "2016-06-23", "2016-06-27"), None)
zeile("Nikkei 225 23.06. -> 24.06.", ver(nik, "2016-06-23", "2016-06-24"), None)
zeile("Gold (GLD) 23.06. -> 24.06.", ver(gld, "2016-06-23", "2016-06-24"), None)
zeile("BTC (Coinbase) 23.06. -> 24.06.", ver(cbb, "2016-06-23", "2016-06-24"), None)
out("  Gegenbelege:")
zeile("Fed-Bilanz 03.12.2025 -> 12.08.2026 (Mittwochsstaende; Reservekaeufe)", ver(wal, "2025-12-03", "2026-08-12"), None)
zeile("BTC (Coinbase) 06.10.2025 -> 30.11.2026", ver(cbb, "2025-10-06", "2026-11-30"), None)

# ---------------- TEIL S1 ----------------
out()
out("TEIL S1 - Gleichlauf je Asset (K29 Groessen, K40 Nettoliquiditaet): Wochenrenditen, je Kalenderjahr Korrelation r und Beta b")
out("          (univariat), dazu gepoolt 2023 bis Datenende (Messfokus). Beschreibung, kein Befund, keine Ursache; ob eine fruehere")
out("          Empfindlichkeit die spaetere Bewegung ordnet, ist NICHT geprueft (K29-Frage -> K/P3). Rund 52 Wochen je Jahr: r ist erst")
out("          ausserhalb rund +-0,27 von null zu unterscheiden (gepoolt rund +-0,14); Beta-Unsicherheit je Jahr rund +-0,35.")


def woche(x):
    return np.log(x[x > 0]).resample("W-FRI").last().diff()


tga, rrp = F("WTREGEN"), F("RRPONTSYD") * 1000      # WALCL/WTREGEN in Mio. USD, RRPONTSYD in Mrd. USD -> Mio.
idx = wal.index
netto = wal - tga.reindex(idx).ffill().fillna(0) - rrp.reindex(rrp.index.union(idx)).ffill().reindex(idx).fillna(0)
netto.index = netto.index + pd.Timedelta(days=1)            # Mittwochsstand, erscheint donnerstags
TAGE = {}


def wtag(x, name, idx):
    """letzter Beobachtungstag je Woche des Treibers - Krypto wird am selben Tag geschnitten."""
    x = x.dropna()
    letzte = x.groupby(x.index.to_period("W-FRI")).apply(lambda g: g.index[-1])
    letzte.index = letzte.index.to_timestamp(how="end").normalize()
    TAGE[name] = letzte.reindex(idx)


_CACHE = {}


def krypto_an(s, t):
    k = (s, t.name)
    if k not in _CACHE:
        tage = TAGE[t.name]
        x = KRYPTO_REIHE[s]
        d = pd.DatetimeIndex(tage.values)
        ok = d.notna() & (d >= x.index[0]) & (d <= x.index[-1] + pd.Timedelta(days=1))
        w = pd.Series(np.nan, index=tage.index)
        w[ok] = x.reindex(x.index.union(d[ok])).ffill().reindex(d[ok]).values
        _CACHE[k] = np.log(w).diff()
    return _CACHE[k]


TREIBER = {"Nasdaq": woche(nas), "SOXX": woche(C["SOXX"]), "Gold": woche(gld), "Oel": woche(oil), "Dollar": woche(dol),
           "Zins2J": F("DGS2").resample("W-FRI").last().diff(), "VIX": woche(vix),
           "Netto-Liq": np.log(netto).resample("W-FRI").last().diff()}
_roh = {"Nasdaq": nas, "SOXX": C["SOXX"], "Gold": gld, "Oel": oil, "Dollar": dol, "Zins2J": F("DGS2"), "VIX": vix, "Netto-Liq": netto}
for _n in list(TREIBER):
    _t = TREIBER[_n]
    _t.index = _t.index.normalize()
    _t.name = _n
    if _n == "Netto-Liq":                     # Mittwochsstand +1 Tag, Freitag derselben Woche (kein Vorgriff) - Freitag bleibt
        TAGE[_n] = pd.Series(_t.index, index=_t.index)
    else:
        wtag(_roh[_n], _n, _t.index)
JAHRE = list(range(2018, 2027)) + ["23-"]


def rb(a, t, j):
    if isinstance(a, str):                    # Krypto: Woche am selben Tag schneiden wie der Treiber (Feiertage, Nachrechnung)
        a = krypto_an(a, t)
    d = pd.concat([a, t], axis=1, sort=True).dropna()
    d = d[d.index.year >= 2023] if j == "23-" else d[d.index.year == j]
    if len(d) < 40 or d.iloc[:, 1].std() == 0:
        return None
    r = d.corr().iloc[0, 1]
    b = np.cov(d.iloc[:, 0], d.iloc[:, 1])[0, 1] / d.iloc[:, 1].var()
    return r, b


KRYPTO_REIHE = {s: C[s][C[s] > 0] for s in KRYPTO if s not in STABLE}
KRYPTO_REIHE["CB.BTC"] = cbb[cbb > 0]
WA = {s: s for s in KRYPTO_REIHE}
out("  Korrelation r je Jahr; Zeile 'b Nasdaq' = Beta zum Nasdaq; '23-' = gepoolt 2023 bis Datenende (2026: unter 40 Wochen -> leer):")
out("    " + f"{'Asset':<6}{'Treiber':<10}" + "".join(f"{j:>8}" for j in JAHRE))
for s in ["BTC", "ETH", "SOL"]:
    for tn, t in TREIBER.items():
        teile = []
        for j in JAHRE:
            v = rb(WA[s], t, j)
            teile.append(f"{v[0]:>+8.2f}" if v else f"{'-':>8}")
        out("    " + f"{s:<6}{tn:<10}" + "".join(teile))
    out("    " + f"{s:<6}{'b Nasdaq':<10}" + "".join(
        f"{rb(WA[s], TREIBER['Nasdaq'], j)[1]:>+8.2f}" if rb(WA[s], TREIBER['Nasdaq'], j) else f"{'-':>8}" for j in JAHRE))
# NACHTRAG nach dem ersten Lauf (offen): 2026 blieb leer (messdaten endet 20.09. -> unter 40 Wochen). Fuer E-135 T4 (BTC 2026 vom
# Nasdaq geloest) BTC zusaetzlich aus Coinbase (CBBTCUSD, FRED) bis 27.11.2026 - dieselbe Rechnung, andere Boerse.
cbw = "CB.BTC"
out("  NACHTRAG BTC 2026 aus Coinbase (bis 27.11.; messdaten endet 20.09.) - r: " + ", ".join(
    f"{tn} {rb(cbw, t, 2026)[0]:+.2f}" for tn, t in TREIBER.items() if rb(cbw, t, 2026)) +
    f"; b Nasdaq {rb(cbw, TREIBER['Nasdaq'], 2026)[1]:+.2f}; Gegenprobe 2025 Coinbase r Nasdaq {rb(cbw, TREIBER['Nasdaq'], 2025)[0]:+.2f}"
    + " (SOXX, Gold: Reihe endet 03.09. -> unter 40 Wochen, fehlen)")
out("  Uebrige Kryptowerte (Altcoins ohne ETH/SOL; eingestellte enthalten, sofern >= 40 Wochen im Jahr) - Median r [Quartile] (n):")
for tn in ["Nasdaq", "Dollar", "Gold", "Netto-Liq"]:
    teile = []
    for j in JAHRE:
        v = [rb(WA[s], TREIBER[tn], j) for s in ALTS]
        v = np.array([x[0] for x in v if x])
        teile.append(f"{j}: {np.median(v):+.2f} [{np.percentile(v, 25):+.2f}/{np.percentile(v, 75):+.2f}] ({len(v)})" if len(v) else f"{j}: -")
    out(f"    {tn:<9} " + " | ".join(teile))
v = []
for s in ALTS:
    for j in JAHRE[:-1]:
        a = rb(WA[s], TREIBER["Nasdaq"], j)
        if a:
            v.append((j, a[1]))
vv = pd.DataFrame(v, columns=["j", "b"])
out("  Altcoin-Beta zum Nasdaq, Median je Jahr (BTC-Beta siehe oben): " + ", ".join(f"{j} {g.b.median():+.2f} (n {len(g)})"
                                                                         for j, g in vv.groupby("j")))

# ---------------- TEIL S2 ----------------
out()
out("TEIL S2 - Bewegung je Asset an Termintagen (K42): Median |Tagesrendite| am Termintag / an anderen WERKTAGEN, 2023 bis 20.09.2026.")
out("          Tageskerze UTC: FOMC-Erklaerung 18/19 UTC -> nur 5-6 Stunden im Tag, darum der Folgetag als Auskunft. Zum Vergleich")
out("          p59/termin_fakt (2 Stunden ab Termin): CPI 1,83x, FOMC 2,28x.")
fomc = [pd.Timestamp(d) for d in FOMC_ERKLAERUNG_2023_2025] + [pd.Timestamp(e) for _, e in FOMC_MEETING_DATES_2026]
fomc = [d for d in fomc if d <= pd.Timestamp("2026-09-20")]
cpi = sorted(d for d in pd.to_datetime(pd.read_csv("data/_ra/m9_cpi_termine.csv")["datum"]) if d <= pd.Timestamp("2026-09-20"))
# FRED release 10 enthaelt auch die Revision der Saisonfaktoren (Februar, wenige Tage vor der Januarzahl): folgt einem Termin binnen
# 10 Tagen ein weiterer, gilt nur der spaetere (Nachrechnung: 2023-02-10, 2024-02-09).
cpi = [d for k, d in enumerate(cpi) if not (k + 1 < len(cpi) and (cpi[k + 1] - d).days <= 10)]
out(f"  Termine: FOMC {len(fomc)}, CPI {len(cpi)}")


def faktor(x, tage, folgetag=False):
    r = np.log(x[x > 0]).diff().dropna()
    r = r[(r.index >= "2023-01-01") & (r.index <= "2026-09-20")].abs()
    if folgetag:
        tage = [d + pd.Timedelta(days=1) for d in tage]
    t = r[r.index.isin(tage)]
    o = r[~r.index.isin(fomc + cpi + [d + pd.Timedelta(days=1) for d in fomc]) & (r.index.dayofweek < 5)]   # nur Werktage
    if len(t) < 15 or o.median() == 0:
        return None
    return t.median() / o.median(), len(t)


for s in ["BTC", "ETH", "SOL", "SPY", "QQQ", "TLT", "GLD"]:
    a, b_, c_ = faktor(C[s], fomc), faktor(C[s], cpi), faktor(C[s], fomc, folgetag=True)
    out(f"    {s:<5} FOMC " + (f"{a[0]:.2f}x ({a[1]})" if a else "-") + "  FOMC-Folgetag " + (f"{c_[0]:.2f}x" if c_ else "-")
        + "  CPI " + (f"{b_[0]:.2f}x ({b_[1]})" if b_ else "-"))
for nm, tage in (("FOMC", fomc), ("CPI", cpi)):
    v = np.array([f[0] for f in (faktor(C[s], tage) for s in ALTS) if f])
    out(f"    uebrige Kryptowerte {nm}: Median {np.median(v):.2f}x [Quartile {np.percentile(v, 25):.2f}/{np.percentile(v, 75):.2f}], "
        f"Anteil > 1: {(v > 1).mean() * 100:.0f} % (n {len(v)})")

with open(AUS, "w", encoding="utf-8") as fh:
    fh.write("\n".join(Z) + "\n")

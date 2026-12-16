"""Makrolage - wann haetten a priori gesetzte Regeln "Straffung / neutral / Lockerung" (je Notenbank) und "Risk-on / Risk-off"
(je Region) ausgerufen? (M §7, E-277, E-220)
    python Basisinfos/Rechenkern_02_10/geldpolitik_risiko_beschreibung.py

BESCHREIBUNG, keine Messung (E-216): kein Ertrag, keine Nullwelt, kein Urteil "traegt". Gezaehlt wird nur, WANN ein Zustand an war.
Schutz statt Verblindung (wie E-278/E-279): Daten HART am 30.11.2026 geschnitten; Regeln a priori festgelegt (unten), nicht aus der
Ausgabe gewaehlt. Nur lesend: data/messdaten.db (mode=ro), data/_ra/p74_fred.csv, data/_ra/m7_fred.csv (FRED-API, 16.12. abgerufen:
ECBDFR, IRSTCI01JPM156N, IRSTCI01GBM156N, IRSTCI01CHM156N, INTDSRCNM193N, DFEDTAR, DFEDTARU, VIXCLS, BAA10Y). Kein Betriebscode.
Schreibt nur geldpolitik_risiko_beschreibung.txt neben dieses Skript.

REGELN (festgelegt VOR dem ersten Lauf, 16.12.2026):
  GELDPOLITIK je Notenbank (Fed, EZB, BoJ, BoE, SNB, PBoC):
    Zins:   Leitzins heute minus Leitzins vor 12 Monaten (bekannter Stand). >= +0,25 Pp -> Straffung, <= -0,25 Pp -> Lockerung,
            sonst neutral.  12 Monate = Laenge, in der sich ein Zinszyklus zeigt; 0,25 Pp = ein ueblicher Zinsschritt.
            Fed: Zielsatz (DFEDTAR bis 15.12.2008, danach Obergrenze DFEDTARU), EZB: Einlagensatz ECBDFR (beide taeglich, amtlich).
            BoJ, BoE, SNB: Tagesgeldsatz (OECD, monatlich), PBoC: Diskontsatz (IMF, monatlich) - Monatswerte erst ab Monatsanfang
            + 2 Monate verwendet (Veroeffentlichung, kein Vorgriff; wie E-279).
    Bilanz: Wachstum ueber 52 Wochen (BoJ 12 Monate, +2 Monate Verzug). >= +5 % Ausweitung, <= -5 % Abbau, sonst flach.
            5 % ~ Wachstum des Bargeldumlaufs, also passive Bilanzzunahme; erst darueber bzw. bei Schrumpfen ist es Politik.
            Nur Fed (WALCL), EZB (ECBASSETSW), BoJ (JPNASSETS), alle ab 2008.
    Gesamt: Zins und Bilanz gleichgerichtet oder eine Seite neutral/flach -> die gerichtete Seite; beide neutral/flach -> neutral;
            gegenlaeufig (Zins hoch + Bilanz Ausweitung, Zins runter + Bilanz Abbau) -> "gemischt". Ohne Bilanzreihe: nur Zins.
    Global: Zahl der Notenbanken je Zustand.

NACHTRAG NACH DEM ERSTEN LAUF (16.12., Fassung 2 mit Ursache, offen ausgewiesen):
  - Fassung 1 (Zins = Nettoaenderung ueber 12 Monate) zeigte am Datenende Fed und BoE "neutral", obwohl beide zuletzt ERHOEHT hatten
    (Fed 17.09.2026, BoE 11/2026): die Nettoaenderung hinkt an jeder Wende bis zu 12 Monate nach - an der Wende, um die es geht.
    Fassung 2: Zinsrichtung = Vorzeichen der juengsten Bewegung von mindestens 0,10 Pp binnen 91 Tagen, sofern sie in den letzten
    365 Tagen lag; sonst neutral. 0,10 Pp = kleinster ueblicher Schritt (BoJ 03/2024); 91 Tage glaetten Monatsmittel und Rauschen.
  - BoE: Tagesgeld SONIA (IUDSOIA, taeglich) statt OECD-Monatswert. PBoC: keine taugliche Reihe (Diskontsatz IMF bis 06/2025 ist
    nicht das Steuerinstrument; LPR/RRR nur ueber Eastmoney im Betrieb) -> Luecke, nicht gerechnet.
  - SNB: Tagesgeld (OECD) rauscht um den Leitzins - Fehlsignale moeglich, Vermerk.
  RISIKOAPPETIT je Region (Leitreihen wie E-279: USA SPY, Eurozone EZU, Japan EWJ, Schwellenlaender EEM):
    Trend:  Schlusskurs ueber / unter dem Durchschnitt der letzten 200 Handelstage (im Projekt schon Filter "Nasdaq/BTC 200 T").
    Angst:  realisierte Schwankung der letzten 20 Handelstage, Drittel im eigenen 5-Jahres-Fenster (1260 Handelstage, mind. 756) -
            dieselbe Drittelung wie agent/makro_lage (K1-K9).
    Risk-on  = ueber 200 T UND Schwankung im unteren Drittel.   Risk-off = unter 200 T UND Schwankung im oberen Drittel.
    sonst neutral.  Global: Zahl der Regionen in Risk-on bzw. Risk-off (von 4).
    Begleitfakt USA (kein Teil der Regel): VIX und Kreditaufschlag BAA10Y im Drittel ihres 5-J-Fensters (= K9 / K6 lang).
"""
import os
import sqlite3

import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
AUS = os.path.join("Basisinfos", "Rechenkern_02_10", "geldpolitik_risiko_beschreibung.txt")
SCHNITT = pd.Timestamp("2026-11-30")
Z = []


def out(s=""):
    Z.append(s)
    print(s)


f = pd.concat([pd.read_csv("data/_ra/m7_fred.csv", parse_dates=["datum"]), pd.read_csv("data/_ra/p74_fred.csv", parse_dates=["datum"])])
f = f[f.datum <= SCHNITT]
MONATLICH = ("IRSTCI01JPM156N", "IRSTCI01GBM156N", "IRSTCI01CHM156N", "INTDSRCNM193N", "JPNASSETS")


def reihe(n):
    x = f[f.reihe == n].drop_duplicates("datum").set_index("datum")["wert"].sort_index()
    if n in MONATLICH:
        x.index = x.index + pd.DateOffset(months=2)
    return x


TAG = pd.date_range("1999-01-01", SCHNITT, freq="D")


def taeglich(x):
    return x.reindex(x.index.union(TAG)).ffill().reindex(TAG)


fed = taeglich(pd.concat([reihe("DFEDTAR")[:"2008-12-15"], reihe("DFEDTARU")["2008-12-16":]]))
ZINS = {"Fed": fed, "EZB": taeglich(reihe("ECBDFR")), "BoJ": taeglich(reihe("IRSTCI01JPM156N")),
        "BoE": taeglich(reihe("IUDSOIA")), "SNB": taeglich(reihe("IRSTCI01CHM156N"))}
BIL = {"Fed": reihe("WALCL"), "EZB": reihe("ECBASSETSW"), "BoJ": reihe("JPNASSETS")}


def zustand_geld(nb):
    z = ZINS[nb]
    d91 = (z - z.shift(91)).round(6)                               # round: -0,5-(-0,4) ist in Gleitkomma -0,0999...
    sig = pd.Series(np.where(d91 >= 0.10, 1.0, np.where(d91 <= -0.10, -1.0, np.nan)), index=TAG)
    # Datum der Bewegung: Beginn einer Signalstrecke oder jeder weitere Sprung >= 0,05 Pp in Signalrichtung (Alter ab dem SCHRITT)
    dz1 = z.diff().round(6)
    start = sig.notna() & ((sig != sig.shift()) | sig.shift().isna())
    weiter = sig.notna() & (dz1.abs() >= 0.05) & (np.sign(dz1) == sig)
    ev = sig.where(start | weiter)
    letzte = ev.ffill(limit=365)                                    # juengste Bewegung, hoechstens 365 Tage alt
    zr = letzte.fillna(0.0).where(d91.notna())
    dz = z - z.shift(365)
    if nb in BIL:
        b = BIL[nb]
        lag = 12 if nb == "BoJ" else 52
        g = (b / b.shift(lag) - 1)
        g = taeglich(g)
        br = pd.Series(np.where(g >= 0.05, 1, np.where(g <= -0.05, -1, 0)), index=TAG).where(g.notna())
    else:
        g, br = None, pd.Series(np.nan, index=TAG)
    ges = []
    for a, b_ in zip(zr.values, br.values):
        if np.isnan(a):
            ges.append(None)
            continue
        b_ = 0 if np.isnan(b_) else b_
        bb = -b_                      # Ausweitung (+1) ist Lockerung (-1)
        if a == 0 and bb == 0:
            ges.append("neutral")
        elif a != 0 and bb != 0 and a != bb:
            ges.append("gemischt")
        else:
            ges.append("Straffung" if (a or bb) > 0 else "Lockerung")
    return pd.Series(ges, index=TAG), dz, g


out("GELDPOLITIK je Notenbank - Regel (Fassung 2): Richtung der juengsten Zinsbewegung >= 0,10 Pp in 91 T, hoechstens 365 T alt; Bilanz 52 W +-5 %; gegenlaeufig = gemischt")
out("Daten hart geschnitten 30.11.2026; Monatsreihen +2 Monate Verzug")
out()
GZ = {}
for nb in ZINS:
    s, dz, g = zustand_geld(nb)
    GZ[nb] = s
    out("%s  (Zins ab %s%s)" % (nb, ZINS[nb].first_valid_index().date(), ", Bilanz ab %s" % BIL[nb].index.min().date() if nb in BIL else ", keine Bilanzreihe"))
    beg, alt = None, None
    for t, v in s.items():
        if v != alt:
            if alt is not None and beg is not None and (t - beg).days >= 60:
                out("   %-10s %s bis %s  (%d Monate)" % (alt, beg.date(), (t - pd.Timedelta(days=1)).date(), round((t - beg).days / 30.4)))
            beg, alt = t, v
    if alt is not None:
        out("   %-10s %s bis %s  (laufend)" % (alt, beg.date(), TAG[-1].date()))
    letzt = s.last_valid_index()
    zl = ZINS[nb]
    sprung = zl[zl.diff().abs() >= 0.10]
    out("   Stand %s: %s  (Zins %.2f %%, letzte Aenderung >= 0,10 Pp am %s%s)" % (letzt.date(), s[letzt], zl[letzt],
        sprung.index[-1].date() if len(sprung) else "-",
        ", Bilanz 52 W %+.1f %% (letzter Bilanzwert %s)" % (g[letzt] * 100, BIL[nb].index.max().date()) if g is not None and not np.isnan(g[letzt]) else ""))
    out("   (Phasen unter 60 Tagen nicht einzeln gelistet)")
    out()

out("Global - Zeitraeume, in denen alle vier rechenbaren Notenbanken (Fed, EZB, BoJ, BoE) zugleich straffen bzw. lockern:")
for zst in ("Straffung", "Lockerung"):
    a4 = (pd.DataFrame(GZ)[["Fed", "EZB", "BoJ", "BoE"]] == zst).all(axis=1)
    beg = None
    for tt, v in a4.items():
        if v and beg is None:
            beg = tt
        if not v and beg is not None:
            out("   alle vier %s %s bis %s  (%d Tage)" % (zst, beg.date(), (tt - pd.Timedelta(days=1)).date(), (tt - beg).days))
            beg = None
    if beg is not None:
        out("   alle vier %s %s bis %s  (laufend)" % (zst, beg.date(), TAG[-1].date()))
out()
out("Global - Zahl der Notenbanken je Zustand an Stichtagen (Monatsende):")
G = pd.DataFrame(GZ)
for t in pd.date_range("2000-06-30", SCHNITT, freq="6ME"):
    r = G.loc[t].dropna()
    out("   %s  %s" % (t.date(), "  ".join("%s %s" % (nb, v[:4]) for nb, v in r.items())))
out()

# ---------------- Risikoappetit ----------------
LEIT = [("USA", "SPY"), ("Eurozone", "EZU"), ("Japan", "EWJ"), ("Schwellenlaender", "EEM")]
c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
k = pd.read_sql("SELECT symbol, date, close FROM price_history_ohlc WHERE symbol IN (%s)" % ",".join("'%s'" % s for _, s in LEIT),
                c, parse_dates=["date"])
c.close()
k = k[k.date <= SCHNITT]
out("RISIKOAPPETIT je Region - Regel: Risk-on = ueber 200-T-Schnitt UND 20-T-Schwankung im unteren Drittel (5 J); Risk-off = unter 200 T UND oberes Drittel")
out()
RZ = {}
for reg, sym in LEIT:
    s = k[k.symbol == sym].drop_duplicates("date").set_index("date")["close"].sort_index()
    ma = s.rolling(200, min_periods=200).mean()
    vol = np.log(s).diff().rolling(20, min_periods=20).std() * np.sqrt(252)
    p = vol.rolling(1260, min_periods=756).rank(pct=True)
    z = pd.Series(np.where((s > ma) & (p < 1 / 3), "Risk-on", np.where((s < ma) & (p > 2 / 3), "Risk-off", "neutral")), index=s.index)
    z[ma.isna() | p.isna()] = None
    RZ[reg] = z
    v = z.dropna()
    out("%-16s %s  Daten %s bis %s   Anteil der Tage: Risk-on %.0f %%  neutral %.0f %%  Risk-off %.0f %%" % (
        reg, sym, v.index[0].date(), v.index[-1].date(), (v == "Risk-on").mean() * 100, (v == "neutral").mean() * 100, (v == "Risk-off").mean() * 100))
    # Episoden Risk-off: Tage verschmolzen, wenn <= 20 Handelstage auseinander; gelistet ab 10 Tagen
    tage = list(v[v == "Risk-off"].index)
    ep = []
    for t in tage:
        i = s.index.get_loc(t)
        if ep and i - ep[-1][2] <= 20:
            ep[-1][1], ep[-1][2], ep[-1][3] = t, i, ep[-1][3] + 1
        else:
            ep.append([t, t, i, 1])
    for a, b, _, n in ep:
        if n >= 10:
            out("     Risk-off %s bis %s  (%d Tage im Zustand)" % (a.date(), b.date(), n))
    out("     Stand %s: %s  (Kurs %+.1f %% zum 200-T-Schnitt, Schwankung %.0f %% p.a., %.0f. Perzentil)" % (
        v.index[-1].date(), v.iloc[-1], (s.iloc[-1] / ma.iloc[-1] - 1) * 100, vol.iloc[-1] * 100, p.iloc[-1] * 100))
    out()

R = pd.DataFrame(RZ).ffill(limit=3)
out("Global - Zeitraeume, in denen alle vier Regionen zugleich Risk-off sind (Tage verschmolzen bei <= 20 Handelstagen Abstand, ab 5 Tagen):")
a4 = (R == "Risk-off").all(axis=1)
tage = list(a4[a4].index)
ep = []
for tt in tage:
    i = R.index.get_loc(tt)
    if ep and i - ep[-1][2] <= 20:
        ep[-1][1], ep[-1][2], ep[-1][3] = tt, i, ep[-1][3] + 1
    else:
        ep.append([tt, tt, i, 1])
for a, b, _, n in ep:
    if n >= 5:
        out("   alle vier Risk-off %s bis %s  (%d Tage)" % (a.date(), b.date(), n))
out()
out("Global - Zahl der Regionen (von 4) in Risk-off / Risk-on, Stichtage:")
STICH = ["2008-10-15", "2011-09-15", "2013-06-24", "2016-02-11", "2017-06-30", "2018-12-24", "2020-03-20", "2021-06-30",
         "2022-06-16", "2022-10-12", "2023-03-15", "2024-06-28", "2024-08-07", "2025-04-08", "2026-03-20"]
for t in STICH:
    r = R.loc[:t].iloc[-1].dropna()
    out("   %s  Risk-off %d  Risk-on %d   (%s)" % (t, (r == "Risk-off").sum(), (r == "Risk-on").sum(),
        ", ".join("%s %s" % (g[:3], v) for g, v in r.items())))
r = R.dropna(how="all").iloc[-1].dropna()
out("   Datenende %s  Risk-off %d  Risk-on %d   (%s)" % (R.dropna(how="all").index[-1].date(), (r == "Risk-off").sum(), (r == "Risk-on").sum(),
    ", ".join("%s %s" % (g[:3], v) for g, v in r.items())))
out()

# Begleitfakt USA: VIX, Kreditaufschlag (Drittel im 5-J-Fenster, Kalendertage wie makro_lage)
out("Begleitfakt USA (keine Regel): VIX und Kreditaufschlag BAA10Y, Perzentil im 5-J-Fenster")
for n in ("VIXCLS", "BAA10Y"):
    x = taeglich(reihe(n))
    p = x.rolling(1826, min_periods=1095).rank(pct=True)
    for t in STICH + [str(x.last_valid_index().date())]:
        out("   %-7s %s  %5.2f  %3.0f. Perzentil" % (n, t, x[:t].iloc[-1], p[:t].iloc[-1] * 100))
out()

with open(AUS, "w", encoding="utf-8") as fh:
    fh.write("\n".join(Z) + "\n")

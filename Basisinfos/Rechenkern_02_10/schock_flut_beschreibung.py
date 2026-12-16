"""Makrolage - wann haetten a priori gesetzte Regeln "Schock/Krise" und "Liquiditaetsflut" ausgerufen? (M §6, E-277)

    python Basisinfos/Rechenkern_02_10/schock_flut_beschreibung.py

BESCHREIBUNG, keine Messung (E-216): kein Ertrag, keine Nullwelt, kein Urteil "traegt". Gezaehlt wird nur, WANN eine Regel an war.
Schutz statt Verblindung (wie E-278): Daten HART am 30.11.2026 geschnitten; Regeln a priori festgelegt (unten), nicht aus der Ausgabe gewaehlt.
Nur lesend (mode=ro): data/messdaten.db (Tageskurse), data/_ra/p73_fred.csv, data/_ra/p74_fred.csv. Kein Netz, kein Betriebscode.
Schreibt nur schock_flut_beschreibung.txt neben dieses Skript.

REGELN (festgelegt VOR dem ersten Lauf):
  Schock/Krise je Region (Leitreihe):  20-Handelstage-Log-Rendite <= -3 sigma, sigma = Streuung der Tages-Log-Renditen der
      vorangehenden 250 Handelstage x sqrt(20)  (Muster E-229: Sturz <= -3 sigma gegen die eigene Streuung, hier auf 20 Tage).
      Zustand AN ab dem ersten Ausloesetag, AUS nach 20 Handelstagen ohne neuen Ausloeser.
      Leitreihen: USA SPY · Eurozone EZU · Japan EWJ · Schwellenlaender EEM · Kredit USA HYG · Banken USA XLF.
  Liquiditaetsflut:
      (M2) US-Geldmenge M2SL: Jahreswachstum >= 2 x Median aller Jahreswachstumsraten bis zum Vormonat (doppeltes Normaltempo).
      (Fed) Fed-Bilanz WALCL: dieselbe Konvention, 52-Wochen-Wachstum >= 2 x Median der 52-Wochen-Raten bis zur Vorwoche
            (ein festes QE-Tempo als Massstab waere nicht a priori begruendbar; Reihe erst ab 2008, Median also QE-Aera).
      (G3) Fed + EZB + BoJ in USD (EUR/USD, USD/JPY taeglich, letzter Wert je Woche): 52-Wochen-Wachstum >= 2 x Median bis zur Vorwoche.

NACHTRAG NACH DER NACHRECHNUNG (16.12.): "bis" = letzter AN-Tag (vorher erster AUS-Tag); Monatsreihen M2SL/JPNASSETS erst ab
Monatsanfang + 2 Monate verwendet (Veroeffentlichung, kein Vorgriff); G3 bis zum Ende der WALCL-Reihe fortgeschrieben; Krise-Datum =
erste 20-T-Ausloesung (nicht Episodenbeginn); schlimmste 20-T-Rendite ueber die ganze Episode.
NACHTRAG NACH DEM ERSTEN LAUF (16.12., offen ausgewiesen, keine Schwelle veraendert):
  - Der erste Lauf verfehlte zwei Faelle, die E-277 ausdruecklich als Schock/Krise nennt bzw. §4.6 fuehrt: Bankenstress 03/2023 und
    Yen-Carry 08/2024. Ergaenzt werden darum zwei Kanaele, beide nach bestehendem Muster, nicht nach dem Ergebnis gewaehlt:
      (Woche) 5-T-Log-Rendite <= -3 sigma (E-229 nennt "Tages- ODER Wochen-z <= -3"; 20 T war die eigene erste Auslegung).
      (Notfall) Fed-Bilanz: Wochenzunahme >= 3 sigma der 52 vorangehenden Wochenaenderungen (Notkredite: Diskontfenster, Swaplinien,
                BTFP - der Bankenstress zeigt sich in der Bilanz, nicht im Kurs eines breiten Bank-ETF).
  - Flut zusaetzlich je Region in Landeswaehrung (EZB, BoJ) und G3 WECHSELKURSNEUTRAL (beide Zeitpunkte zum Kurs von vor 52 Wochen),
    weil der erste Lauf 2016 eine "Flut" aus dem Wechselkurs (Yen-Aufwertung) zeigte, nicht aus den Bilanzen.
"""
import os
import sqlite3

import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
AUS = os.path.join("Basisinfos", "Rechenkern_02_10", "schock_flut_beschreibung.txt")
SCHNITT = pd.Timestamp("2026-11-30")
Z = []


def out(s=""):
    Z.append(s)
    print(s)


# ---------------- Schock/Krise ----------------
LEIT = [("USA", "SPY"), ("Eurozone", "EZU"), ("Japan", "EWJ"), ("Schwellenlaender", "EEM"), ("Kredit USA", "HYG"), ("Banken USA", "XLF")]
c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
k = pd.read_sql("SELECT symbol, date, close FROM price_history_ohlc WHERE symbol IN (%s)" % ",".join("'%s'" % s for _, s in LEIT),
                c, parse_dates=["date"])
c.close()
k = k[k.date <= SCHNITT]
out("SCHOCK/KRISE je Region - Regel: 20-T- ODER 5-T-Log-Rendite <= -3 sigma (sigma aus 250 vorangehenden Handelstagen); AUS nach 20 T ohne Ausloeser")
out("Daten hart geschnitten 30.11.2026")
out()
alle = {}
for reg, sym in LEIT:
    s = k[k.symbol == sym].drop_duplicates("date").set_index("date")["close"].sort_index()
    if s.empty:
        out("%-16s %-4s  KEINE DATEN" % (reg, sym))
        continue
    lr = np.log(s).diff()
    sig = lr.rolling(250, min_periods=200).std().shift(1) * np.sqrt(20)
    r20 = np.log(s / s.shift(20))
    r5 = np.log(s / s.shift(5))
    sig5 = lr.rolling(250, min_periods=200).std().shift(1) * np.sqrt(5)
    krise = (r20 <= -3 * sig)
    aus = krise | (r5 <= -3 * sig5)
    tage = list(aus[aus].index)
    ep = []
    for t in tage:
        i = s.index.get_loc(t)
        if ep and i - ep[-1][2] <= 20:
            ep[-1][1] = t
            ep[-1][2] = i
            ep[-1][3] = min(ep[-1][3], float(r20[t]))
            if ep[-1][4] is None and bool(krise[t]):
                ep[-1][4] = t
        else:
            ep.append([t, t, i, float(r20[t]), t if bool(krise[t]) else None])
    out("%-16s %-4s  Daten %s bis %s, %d Episoden" % (reg, sym, s.index[0].date(), s.index[-1].date(), len(ep)))
    for a, b, _, m, kr in ep:
        ende = s.index[min(s.index.get_loc(b) + 20, len(s) - 1)]
        m = float(r20[a:ende].min())
        out("     an %s  letzter Ausloeser %s  aus %s   schlimmste 20-T-Rendite der Episode %+5.1f %%   %s" % (a.date(), b.date(), ende.date(), (np.exp(m) - 1) * 100, ("KRISE ab %s" % kr.date()) if kr is not None else "Schock (Woche)"))
        alle.setdefault(a.strftime("%Y-%m"), []).append(reg)
        if kr is not None:
            alle.setdefault(kr.strftime("%Y-%m"), []).append(reg + "*")
    out()
# Energie (gespiegelt, nach dem Blick ergaenzt wegen Taxativitaet E-277 Teil A; dieselbe Regel, Anstieg statt Sturz)
c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
oel = pd.read_sql("SELECT date, close FROM price_history_ohlc WHERE symbol='CL=F'", c, parse_dates=["date"])
c.close()
oel = oel[(oel.date <= SCHNITT) & (oel.close > 0)].drop_duplicates("date").set_index("date")["close"].sort_index()
lo = np.log(oel).diff()
so = lo.rolling(250, min_periods=200).std().shift(1)
k20 = np.log(oel / oel.shift(20)) >= 3 * so * np.sqrt(20)
k5 = np.log(oel / oel.shift(5)) >= 3 * so * np.sqrt(5)
an_o = k20 | k5
out("Energie (Oel WTI CL=F, nur positive Kurse) - Regel gespiegelt: 5-T- oder 20-T-Log-Rendite >= +3 sigma; Daten %s bis %s" % (oel.index[0].date(), oel.index[-1].date()))
letzt = None
for tt in an_o[an_o].index:
    if letzt is None or oel.index.get_loc(tt) - oel.index.get_loc(letzt) > 20:
        out("     an %s   %s   20-T-Rendite %+5.1f %%" % (tt.date(), "KRISE (20 T)" if k20[tt] else "Schock (Woche)", (oel[tt] / oel.shift(20)[tt] - 1) * 100))
    letzt = tt
out()

f73 = pd.read_csv("data/_ra/p73_fred.csv", parse_dates=["datum"])
f74 = pd.read_csv("data/_ra/p74_fred.csv", parse_dates=["datum"])
f = pd.concat([f73, f74]).drop_duplicates(["reihe", "datum"])
f = f[f.datum <= SCHNITT]


MONATLICH = ("M2SL", "JPNASSETS")


def reihe(n):
    x = f[f.reihe == n].set_index("datum")["wert"].sort_index()
    if n in MONATLICH:
        # Datum = Monatsanfang; bekannt erst nach Veroeffentlichung -> konservativ ab Monatsanfang + 2 Monate (kein Vorgriff)
        x.index = x.index + pd.DateOffset(months=2)
    return x


w = reihe("WALCL").resample("W-WED").last().dropna()
dw = w.pct_change()
sw = dw.rolling(52, min_periods=40).std().shift(1)
mw = dw.rolling(52, min_periods=40).mean().shift(1)
nf = dw >= mw + 3 * sw
out("Notfall Fed-Bilanz - Regel: Wochenzunahme >= Mittel + 3 sigma der 52 Vorwochen; Daten %s bis %s" % (w.index[0].date(), w.index[-1].date()))
letzt = None
for tt in nf[nf].index:
    if letzt is None or (tt - letzt).days > 140:
        out("     an %s   Wochenzunahme %+5.2f %%  (Schwelle %+5.2f %%)" % (tt.date(), dw[tt] * 100, (mw[tt] + 3 * sw[tt]) * 100))
        alle.setdefault(tt.strftime("%Y-%m"), []).append("Notfall Fed")
    letzt = tt
out()
out("Gleichzeitigkeit (Monat: Region = Schock-/Episodenbeginn; Region* = Beginn der KRISE ueber 20 T):")
for m in sorted(alle):
    out("   %s  %s" % (m, ", ".join(alle[m])))
out()

# ---------------- Liquiditaetsflut ----------------
def flut(x, lag, name, einheit):
    g = x / x.shift(lag) - 1
    schw = 2 * g.expanding(min_periods=lag).median().shift(1)
    an = (g >= schw) & (schw > 0)
    out("%s - Regel: Wachstum ueber %d %s >= 2 x Median bis zur Vorperiode" % (name, lag, einheit))
    out("   Daten %s bis %s" % (x.index[0].date(), x.index[-1].date()))
    beg = None
    for t in an.index:
        if an[t] and beg is None:
            beg = t
        if not an[t] and beg is not None:
            letzt = an.index[an.index.get_loc(t) - 1]
            seg = g[beg:letzt]
            out("   AN %s bis %s   Spitze %+5.1f %% (%s), Schwelle beim Beginn %+5.1f %%" % (beg.date(), letzt.date(), seg.max() * 100, seg.idxmax().date(), schw[beg] * 100))
            beg = None
    if beg is not None:
        seg = g[beg:]
        out("   AN %s bis Datenende   Spitze %+5.1f %% (%s), Schwelle beim Beginn %+5.1f %%" % (beg.date(), seg.max() * 100, seg.idxmax().date(), schw[beg] * 100))
    out("   Stand am Datenende: Wachstum %+5.1f %%, Schwelle %+5.1f %%" % (g.iloc[-1] * 100, schw.iloc[-1] * 100))
    out()


out("LIQUIDITAETSFLUT")
out()
flut(reihe("M2SL"), 12, "US-Geldmenge M2 (monatlich)", "Monate")
walcl = reihe("WALCL").resample("W-WED").last().dropna()
flut(walcl, 52, "Fed-Bilanz WALCL (woechentlich)", "Wochen")
WI = walcl.index
ecb = reihe("ECBASSETSW").resample("W-WED").last().reindex(WI, method="ffill")
jp = reihe("JPNASSETS").resample("W-WED").last().ffill().reindex(WI, method="ffill")
eur = reihe("DEXUSEU").resample("W-WED").last().reindex(WI, method="ffill")
jpy = reihe("DEXJPUS").resample("W-WED").last().reindex(WI, method="ffill")
# Einheiten: WALCL Mio USD; ECBASSETSW Mio EUR; JPNASSETS 100 Mio JPY
g3 = (walcl + ecb * eur + jp * 1e2 / jpy).dropna()
flut(g3, 52, "G3-Bilanzen Fed+EZB+BoJ in USD (woechentlich, BoJ monatlich gehalten)", "Wochen")
flut(reihe("ECBASSETSW").resample("W-WED").last().dropna(), 52, "EZB-Bilanz in EUR (woechentlich)", "Wochen")
flut(reihe("JPNASSETS"), 12, "BoJ-Bilanz in JPY (monatlich)", "Monate")
# G3 wechselkursneutral: Wachstum = Summe heute zum Kurs von vor 52 Wochen / Summe vor 52 Wochen zum selben Kurs
eur0, jpy0 = eur.shift(52), jpy.shift(52)
heute = walcl + ecb * eur0 + jp * 1e2 / jpy0
damals = walcl.shift(52) + ecb.shift(52) * eur0 + jp.shift(52) * 1e2 / jpy0
gn = (heute / damals - 1).dropna()
schw = 2 * gn.expanding(min_periods=52).median().shift(1)
an = (gn >= schw) & (schw > 0)
out("G3 wechselkursneutral - Regel: 52-W-Wachstum (Kurse von vor 52 W) >= 2 x Median bis zur Vorwoche")
beg = None
for tt in an.index:
    if an[tt] and beg is None:
        beg = tt
    if not an[tt] and beg is not None:
        letzt = an.index[an.index.get_loc(tt) - 1]
        out("   AN %s bis %s   Spitze %+5.1f %%" % (beg.date(), letzt.date(), gn[beg:letzt].max() * 100))
        beg = None
if beg is not None:
    out("   AN %s bis Datenende" % beg.date())
out("   Stand am Datenende: Wachstum %+5.1f %%, Schwelle %+5.1f %%" % (gn.iloc[-1] * 100, schw.iloc[-1] * 100))

with open(AUS, "w", encoding="utf-8") as fo:
    fo.write("\n".join(Z) + "\n")

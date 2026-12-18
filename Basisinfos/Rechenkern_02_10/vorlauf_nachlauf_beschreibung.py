"""Makrolage - Vor- und Nachlaeufer: in welcher ZEITFOLGE liefen Zinskurve, Notenbank, Aktien, Arbeitsmarkt und Inflation in den
US-Zyklen, in welcher Konjunkturphase steht jede Region (OECD-Fruehindikator), und wann straffte eine Notenbank bei fallendem
Fruehindikator ("Gegenlauf")? (M §8, E-281; baut auf E-280 auf)
    python Basisinfos/Rechenkern_02_10/vorlauf_nachlauf_beschreibung.py

BESCHREIBUNG, keine Messung (E-216): kein Urteil "traegt", keine Nullwelt. Gezaehlt und datiert wird, WANN etwas war, und (Teil F)
was die Kurse danach taten - als Aufzaehlung ohne Folgerung.
Schutz statt Verblindung (wie E-278 bis E-280): Daten HART am 30.11.2026 geschnitten. Nur lesend: data/_ra/m8_fred.csv (heutiger
Stand, Historie), data/_ra/m8_fred_stand3011.csv (Echtzeitstand 30.11., ALFRED), beide Schreiber hole_m8_fred.py; data/_ra/m7_fred.csv
und p74_fred.csv (Geldpolitik wie E-280); data/messdaten.db nur mode=ro (Teil F). Kein Betriebscode. Schreibt nur
vorlauf_nachlauf_beschreibung.txt.

REGELN (festgelegt VOR dem ersten Lauf, 16.12.2026):
  DREI ARTEN NACHLAUF
    Veroeffentlichungsverzug - wann eine Zahl BEKANNT ist (Tabelle VERZUG unten, aus den Veroeffentlichungskalendern, gerundet).
    Wirkungsverzug           - wie lange eine Groesse braucht, bis eine andere folgt (Teil A und B, Anschauung).
    Reaktionsverzug          - wann die Notenbank auf das reagiert, was sie sieht (Teil A: Leitzinshoch, erste Senkung).
  TEIL A  Zeitfolge je US-Rezession (NBER, USREC) seit 1970. Fenster je Rezession: 36 Monate davor bis 12 Monate danach (fest).
    Zinskurve invertiert = erster Monat im Fenster bis zum Rezessionsbeginn mit Monatsmittel < 0 (T10Y2Y ab 1976, T10Y3M ab 1982).
    Entinvertiert        = Monat nach dem letzten invertierten Monat vor Rezessionsbeginn.
    Leitzinshoch         = Monat mit dem hoechsten FEDFUNDS-Monatsmittel in [-36, 0] (erster, falls mehrere).
    Erste Senkung        = erster Monat nach dem Hoch mit FEDFUNDS <= Hoch - 0,25 Pp.
    Aktienhoch           = Tag mit dem hoechsten Nasdaq-Schluss in [-36, 0] (Nasdaq ab 02/1971).
    Arbeitslosigkeit Tief= erster Monat mit dem tiefsten UNRATE in [-36, 0].   Sahm-Ausloeser = erster Monat in [-12, +12] mit >= 0,5.
    Inflation Hoch       = Monat mit der hoechsten Jahresrate CPI bzw. Kern-CPI in [-36, +12].
    OECD-Fruehindikator  = Monat mit dem hoechsten CLI-USA in [-36, 0].
    Alle Angaben in Monaten relativ zum Rezessionsbeginn (negativ = davor).
    Dazu die Inversionen OHNE folgende Rezession binnen 24 Monaten (T10Y3M, Monatsmittel < 0) - als Fehlsignal oder offen.
  TEIL B  Geldmenge -> Inflation: jedes Inflationshoch (CPI-Jahresrate >= 5 % und hoechster Wert in +-24 Monaten); dazu das hoechste
          M2-Jahreswachstum in den 36 Monaten davor und der Abstand.
  TEIL C  Konjunkturphase je Region nach dem Vier-Phasen-Schema der OECD fuer den CLI (Trend = 100):
            ueber 100 und steigend = Aufschwung, ueber 100 und fallend = Abschwaechung, unter 100 und fallend = Abschwung,
            unter 100 und steigend = Erholung (Richtung = gegen den Vormonat, ohne eigene Glaettung).
          Regionen: USA, Eurozone (Mittel der CLI DEU/FRA/ITA - EA19 endet bei FRED 11/2022), Japan, China, GB; Schwellenlaender =
          Zahl der Laender je Phase (IND, BRA, KOR, MEX, ZAF, IDN, TUR); global = G7-CLI. Monatswert bekannt ab Folgemonat + 15 Tage.
  TEIL D  Abhaengigkeit Geldpolitik x Konjunkturphase: Geldpolitik je Notenbank nach E-280 (Fassung 2, unveraendert uebernommen),
          Phase der zugehoerigen Region (Fed-USA, EZB-Eurozone, BoJ-Japan, BoE-GB), taeglich ab 1999.
            GEGENLAUF   = Straffung waehrend Abschwaechung oder Abschwung (die Notenbank straft in den Abschwung hinein).
            NACHZUEGLER = Lockerung waehrend Aufschwung (die Notenbank lockert noch, waehrend der Vorlaeufer schon steigt).
          Je Notenbank: Anteil der Tage je Kombination, und jede Gegenlauf-Strecke >= 60 Tage. Fuer Fed-Strecken daneben, ob binnen
          24 Monaten nach Beginn eine US-Rezession begann (NBER) - Anschauung, kein Beleg.
  TEIL E  Stand am 30.11.2026 - nur was an diesem Tag BEKANNT war (VERZUG): je Region Phase und Gegenlauf; USA-Begleitfakten.

NACHTRAG NACH DEN GEGENPRUEFUNGEN (16.12., Fassung 2, offen ausgewiesen; die Regeln A-D sind unveraendert):
  Fehler behoben (Rechnung, keine Regel):
    - Jahresraten nach DATUM (Wert vor 12 Kalendermonaten), nicht nach Zeilen: der US-Oktoberwert 2025 von CPI, Kern-CPI, UNRATE,
      SAHM fehlt (nicht veroeffentlicht) - zeilenweise wurde Okt 2026 gegen Sep 2025 gestellt (13 Monate; CPI 4,1 statt richtig nicht
      berechenbar, letzter gueltiger Wert Sep 2026). Ebenso Dollar "vor 1 J" und "vor 3 M" kalendergenau.
    - Zinsrichtung (E-280) ab 1997 gerechnet, damit die Fed-Senkungen 09-11/1998 im April-Juni 1999 wirken (vorher Randfehler).
    - Bilanzen mit Veroeffentlichungsverzug (Fed +1 Tag, EZB +4 Tage) - vorher am Beobachtungstag (kleiner Vorgriff).
    - Nachzuegler-Anteil mit demselben Nenner wie die Matrix.
  Teil E auf ECHTZEITSTAND umgestellt: m8_fred_stand3011.csv (ALFRED, so wie am 30.11. veroeffentlicht) statt heutigem Stand -
    vorher flossen Revisionen aus dem Dezember ein (CLI, Beschaeftigung, NFCI).
  NACH dem ersten Blick ergaenzt (Darstellung, keine Regel; Anlass Regelpruefung - Verallgemeinerung je Region unvollstaendig):
    - Teil A: Spalte "letzte Erhoehung" (Fed-Zielsatz ab 1985), weil das FEDFUNDS-Hoch auf einem Plateau ein Rauschwert ist;
      Kennzeichen "R" fuer Werte am Fensterrand (abgeschnitten); Liste der Sahm-Ausloeser OHNE Rezession binnen 12 Monaten.
    - Teil D: je Strecke Zahl der Zinserhoehungen und ob die Bilanz schrumpfte.
    - Teil E: Zinskurve je Region (10 J minus Leitzins), Inflationserwartung, US-Kreditumfrage (SLOOS), Nettoliquiditaet, Yen, Oel;
      Vergleich "vor 3 M" kalendergenau.
    - Teil F (neu): was Nasdaq, S&P 500 (SPY), lange US-Anleihen (TLT), Gold (GLD), BTC, Dollar, 10-J-Rendite und Oel 3/6/12 Monate
      nach jedem Fed-Gegenlauf-Beginn und jeder 10J-3M-Inversion taten (E-216: Szenarien nur auf Daten vor 01.12.).

REGELN TEIL G und H (festgelegt VOR deren erstem Lauf, 16.12.2026, nach dem Nutzerhinweis "auch wenn keine Rezession kommt, drueckt
es auf den Markt und wirkt sich aus"): ZIELGROESSE ist die MARKTWIRKUNG je Asset und Horizont, nicht die Rezession.
  TEIL H  Machbarkeitszeile (ergebnisfrei, Muster E-265), ZUERST ausgegeben: je Asset die Historie bis 30.11. und je Horizont
          (1 Woche, 1, 3, 6, 12 Monate) die Zahl der Bloecke nach Messnorm (Block = max(15 T, 3 x Horizont); unter 20 = KEIN BEFUND).
  TEIL G  Kursverlauf nach Ereignis/Zustand - Rueckblick-Bewertung nach E-277 (Stufe Bewertung), ungeprueft (keine Nullwelt):
    Groessen je Stichtag t und Horizont H: Rendite (Schluss t -> Schluss t+H) und groesster Rueckgang (tiefster Schluss in (t, t+H]
          gegen Schluss t). Assets: Nasdaq, SPY, TLT, GLD, BTC, Dollar breit, Oel WTI. Horizonte 1 Woche, 1, 3, 6, 12 Monate.
    Ereignisse (jede Erhoehung einzeln; Bezug = Schluss am Tag der Erhoehung, die Reaktion am Tag selbst ist NICHT enthalten;
      FASSUNG 2 nach Nachrechnung und Regelpruefung 16.12., offen: Tag = ANKUENDIGUNGSTAG (FRED datiert ab 03/2017 auf den
      Wirksamkeitstag -> einen Handelstag zurueck); Erhoehungen erst ab 04.02.1994 (vorher nicht angekuendigt, kein "bekannt am");
      Basis = Zeitraum des Falls (erster bis letzter Stichtag); Horizonte 1T/5T statt 1 Woche (Hebel, E-225); je Feld unabhaengige
      Episoden und Anteil des groessten Jahres; tiefster Schluss auf 0 begrenzt, negativer WTI 20.04.2020 ausgeschlossen; Nasdaq
      zusaetzlich nur Stichtage ohne Rezession binnen 24 M (nachtraegliche Einteilung); keine Datumsliste. Herkunft: E1/Z2 und E3/Z4
      aus dem Nutzerauftrag M §8 ("schwacher Markt und die FED erhoeht", "Anleihenmarkt Zinskurve"), Z1 aus E-280, Z3 aus E-281.
      "schwach" = 200-T-Linie ist eine DRITTE Definition neben E-280 Risk-off und wurde gesetzt, nachdem Teil E gesehen war):
      E1 Fed-Erhoehung bei SCHWACHEM Markt  = Erhoehung des Zielsatzes, Nasdaq am Vortag unter seinem 200-Tage-Schnitt (Nutzerfall).
      E2 Fed-Erhoehung bei STARKEM Markt    = dito, Nasdaq am Vortag auf/ueber dem 200-Tage-Schnitt (Vergleich).
      E3 Fed-Erhoehung bei INVERTIERTER Kurve = Erhoehung, T10Y3M am Vortag < 0.
    Zustaende (Stichtag = erster Handelstag jedes Monats, an dem der Zustand am Vortag galt):
      Z1 Fed-Straffung (E-280) · Z2 Fed-Straffung UND Nasdaq unter 200-T-Schnitt (Nutzerfall als Zustand) · Z3 Fed-Gegenlauf (E-281)
      · Z4 Kurve 10J-3M invertiert. Z1-Z3 ab 1999 (wie Teil D), Z4 ab 1982.
    BASIS (Nullpunkt = Drift): alle ersten Handelstage jedes Monats im selben Zeitraum wie das jeweilige Ereignis/den Zustand.
    Ausgabe je Fall x Asset x H: Zahl n, Median Rendite, Anteil Rendite < 0, Median groesster Rueckgang - je neben der Basis.
    Die Stichtage ueberlappen (Erhoehungsserien, Zustand ueber Monate): n ist KEINE Zahl unabhaengiger Faelle; dazu die Zahl der
    Kalenderjahre mit mindestens einem Stichtag.
  REGIONEN STATT EINZELLAENDER (Nutzerhinweis 16.12.): fehlen einem Land ohne hohe Relevanz eigene Daten, gilt seine Region
    (Teil E, Zeile "ueber Region"): Schweiz -> Eurozone; ein einzelnes Schwellenland -> Mehrheit der Schwellenlaender.
"""
import os
import sqlite3

import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
AUS = os.path.join("Basisinfos", "Rechenkern_02_10", "vorlauf_nachlauf_beschreibung.txt")
SCHNITT = pd.Timestamp("2026-11-30")
Z = []


def out(s=""):
    Z.append(s)
    print(s)


m8 = pd.read_csv("data/_ra/m8_fred.csv", parse_dates=["datum"])
m8 = m8[m8.datum <= SCHNITT]
st8 = pd.read_csv("data/_ra/m8_fred_stand3011.csv", parse_dates=["datum"])
st8 = st8[st8.datum <= SCHNITT]

# Veroeffentlichungsverzug: (Monate, Tage) ab Beobachtungsdatum. Monatsreihen sind auf den 1. des Monats datiert.
VERZUG = {
    "T10Y3M": (0, 1), "T10Y2Y": (0, 1), "DGS10": (0, 1), "DGS2": (0, 1), "NASDAQCOM": (0, 1), "DTWEXBGS": (0, 7), "T10YIE": (0, 1),
    "WALCL": (0, 1), "ICSA": (0, 5), "NFCI": (0, 5), "STLFSI4": (0, 6),
    "UNRATE": (1, 7), "PAYEMS": (1, 7), "AWHMAN": (1, 7), "SAHMREALTIME": (1, 7), "CPIAUCSL": (1, 14), "CPILFESL": (1, 14),
    "PCEPILFE": (1, 30), "INDPRO": (1, 17), "PERMIT": (1, 18), "NEWORDER": (1, 35), "M2SL": (1, 28), "BUSLOANS": (1, 10),
    "FEDFUNDS": (1, 1), "PCOPPUSDM": (1, 10),
}
CLI = {"USA": "USALOLITOAASTSAM", "Japan": "JPNLOLITOAASTSAM", "China": "CHNLOLITOAASTSAM", "GB": "GBRLOLITOAASTSAM",
       "G7": "G7LOLITOAASTSAM", "DEU": "DEULOLITOAASTSAM", "FRA": "FRALOLITOAASTSAM", "ITA": "ITALOLITOAASTSAM"}
EM = {"IND": "INDLOLITOAASTSAM", "BRA": "BRALOLITOAASTSAM", "KOR": "KORLOLITOAASTSAM", "MEX": "MEXLOLITOAASTSAM",
      "ZAF": "ZAFLOLITOAASTSAM", "IDN": "IDNLOLITOAASTSAM", "TUR": "TURLOLITOAASTSAM"}
for v in list(CLI.values()) + list(EM.values()):
    VERZUG[v] = (1, 15)


def roh(n, quelle=None):
    q = m8 if quelle is None else quelle
    return q[q.reihe == n].drop_duplicates("datum").set_index("datum")["wert"].sort_index()


def monat(n):
    return roh(n).resample("MS").mean()


def jrate(x, monate=12):
    """Veraenderung in % gegen den Wert genau `monate` Kalendermonate zuvor (fehlt er, NaN - kein Zeilenschieben)."""
    vor = x.reindex(x.index - pd.DateOffset(months=monate))
    return pd.Series((x.values / vor.values - 1) * 100, index=x.index)


def ab(a, b):
    """Monate von b nach a (a - b)."""
    if a is None or b is None or pd.isna(a) or pd.isna(b):
        return None
    return (a.year - b.year) * 12 + (a.month - b.month)


def f(m, rand=False):
    if m is None:
        return "    -"
    return f"{m:+4d}" + ("R" if rand else " ")


# ---------------- TEIL A ----------------
rec = monat("USREC")
REZ = list(rec[(rec == 1) & (rec.shift(1) == 0)].index)
rstart = [r for r in REZ if r >= pd.Timestamp("1970-01-01")]
k2, k3 = monat("T10Y2Y"), monat("T10Y3M")
ff, un, sahm = monat("FEDFUNDS"), monat("UNRATE"), monat("SAHMREALTIME")
cpi, core, m2 = monat("CPIAUCSL"), monat("CPILFESL"), monat("M2SL")
cpij, corej, m2j = jrate(cpi), jrate(core), jrate(m2)
nas = roh("NASDAQCOM")
cliu = roh(CLI["USA"])
f7 = pd.concat([pd.read_csv("data/_ra/m7_fred.csv", parse_dates=["datum"]), pd.read_csv("data/_ra/p74_fred.csv", parse_dates=["datum"])])
f7 = f7[f7.datum <= SCHNITT]
ziel = pd.concat([f7[f7.reihe == "DFEDTAR"].set_index("datum")["wert"].sort_index()[:"2008-12-15"],
                  f7[f7.reihe == "DFEDTARU"].set_index("datum")["wert"].sort_index()["2008-12-16":]])
ziel = ziel[~ziel.index.duplicated()]
erh = ziel.diff()
erh = erh[erh > 0].index                      # Tage mit Erhoehung des Fed-Zielsatzes (ab 1985)


def fenster(x, r, a, b):
    return x[r + pd.DateOffset(months=a): r + pd.DateOffset(months=b)].dropna()


def am_rand(t, r, a):
    return t is not None and ab(t, r) == a


def inv(k, r):
    w = fenster(k, r, -36, 0)
    w = w[w.index <= r]
    neg = w[w < 0]
    if neg.empty:
        return None, None
    return neg.index[0], neg.index[-1] + pd.DateOffset(months=1)


out("TEIL A - Zeitfolge je US-Rezession (Monate relativ zum Rezessionsbeginn; negativ = davor). Anschauung, kein Beleg.")
out("Spalten: Kurve 10J-2J invertiert/entinvertiert | 10J-3M invertiert/entinvertiert | Leitzinshoch (FEDFUNDS) | letzte Erhoehung")
out("         (Zielsatz, ab 1985) | erste Senkung | Aktienhoch | Arbeitslosigkeit Tief | Sahm | CLI-USA Hoch | Inflation | Kerninflation")
out("         R = Wert am Fensterrand (-36), also abgeschnitten: der wahre Abstand ist mindestens so gross.")
out(f"{'Rezession':<10}{'2Yinv':>6}{'2Yent':>6}{'3Minv':>6}{'3Ment':>6}{'ZHoch':>6}{'lErh':>6}{'Senk':>6}{'Aktie':>6}"
    f"{'ALtief':>6}{'Sahm':>6}{'CLI':>6}{'Infl':>6}{'Kern':>6}")
for r in rstart:
    a2, e2 = inv(k2, r)
    a3, e3 = inv(k3, r)
    w = fenster(ff, r, -36, 0)
    zh = w.idxmax() if not w.empty else None
    senk = None
    if zh is not None:
        nach = ff[zh:]
        s = nach[nach <= ff[zh] - 0.25]
        senk = s.index[0] if not s.empty else None
    le = [t for t in erh if r - pd.DateOffset(months=36) <= t < r + pd.DateOffset(months=1)]
    le = pd.Timestamp(le[-1].year, le[-1].month, 1) if le and r >= pd.Timestamp("1988-01-01") else None
    wn = nas[r - pd.DateOffset(months=36): r + pd.DateOffset(months=1) - pd.Timedelta(days=1)]
    ah = wn.idxmax() if not wn.empty else None
    wu = fenster(un, r, -36, 0)
    alt = wu.idxmin() if not wu.empty else None
    ws = fenster(sahm, r, -12, 12)
    ws = ws[ws >= 0.5]
    sa = ws.index[0] if not ws.empty else None
    wc = fenster(cliu, r, -36, 0)
    ch = wc.idxmax() if not wc.empty else None
    wi = fenster(cpij, r, -36, 12)
    ih = wi.idxmax() if not wi.empty else None
    wk = fenster(corej, r, -36, 12)
    kh = wk.idxmax() if not wk.empty else None
    out(f"{r.strftime('%Y-%m'):<10}{f(ab(a2, r), am_rand(a2, r, -36))}{f(ab(e2, r))}{f(ab(a3, r), am_rand(a3, r, -36))}{f(ab(e3, r))}"
        f"{f(ab(zh, r), am_rand(zh, r, -36))}{f(ab(le, r))}{f(ab(senk, r))}{f(ab(ah, r), am_rand(ah, r, -36))}"
        f"{f(ab(alt, r), am_rand(alt, r, -36))}{f(ab(sa, r))}{f(ab(ch, r), am_rand(ch, r, -36))}{f(ab(ih, r), am_rand(ih, r, -36))}"
        f"{f(ab(kh, r), am_rand(kh, r, -36))}")
out("  (lErh nur ab 1988, weil die Zielsatzreihe 1985 beginnt und das Fenster 36 Monate zurueckreicht)")
for r in rstart:
    w = fenster(ff, r, -36, 0)
    wi = fenster(cpij, r, -36, 12)
    out(f"  {r.strftime('%Y-%m')}: Leitzinshoch {w.max():.2f} %, Inflationshoch {wi.max():.1f} %")

out()
out("Inversionen 10J-3M (Monatsmittel < 0) und ob binnen 24 Monaten nach Beginn eine Rezession begann:")
neg = k3 < 0
st = k3[neg & ~neg.shift(1, fill_value=False)].index
en = k3[~neg & neg.shift(1, fill_value=False)].index
INV = []
for a in st:
    b = en[en > a]
    b = b[0] if len(b) else None
    INV.append(a)
    folg = [r for r in REZ if a <= r <= a + pd.DateOffset(months=24)]
    out(f"  {a.strftime('%Y-%m')} bis {(b - pd.DateOffset(months=1)).strftime('%Y-%m') if b is not None else 'offen'}"
        f" (tiefstes Monatsmittel {k3[a:(b or k3.index[-1])].min():+.2f}) -> "
        + (f"Rezession {folg[0].strftime('%Y-%m')} (nach {ab(folg[0], a)} Monaten)" if folg else
           ("keine binnen 24 Monaten" if a + pd.DateOffset(months=24) <= SCHNITT else "Frist laeuft noch")))

out()
out("Sahm-Ausloeser (erster Monat >= 0,5 nach einem Monat < 0,5) und ob binnen 12 Monaten davor/danach eine Rezession begann:")
sa = sahm.dropna()
an = sa[(sa >= 0.5) & (sa.shift(1) < 0.5)].index
for t in an:
    if t < pd.Timestamp("1960-06-01"):
        continue
    nahe = [r for r in REZ if t - pd.DateOffset(months=12) <= r <= t + pd.DateOffset(months=12)]
    out(f"  {t.strftime('%Y-%m')} ({sa[t]:.2f}) -> " + (f"Rezession {nahe[0].strftime('%Y-%m')}" if nahe else
                                                       ("KEINE Rezession binnen 12 Monaten" if t + pd.DateOffset(months=12) <= SCHNITT
                                                        else "Frist laeuft noch")))

# ---------------- TEIL B ----------------
out()
out("TEIL B - Geldmenge -> Inflation: Inflationshoch (CPI-Jahresrate >= 5 %, hoechster Wert in +-24 Monaten) und das hoechste M2-Wachstum")
out("         in den 36 Monaten davor (R = am Fensterrand). Anschauung, kein Beleg.")
c = cpij.dropna()
for t, v in c.items():
    if v < 5:
        continue
    w = c[t - pd.DateOffset(months=24): t + pd.DateOffset(months=24)]
    if v < w.max() or t != w.idxmax():
        continue
    wm = m2j[t - pd.DateOffset(months=36): t].dropna()
    if wm.empty:
        continue
    rand = ab(t, wm.idxmax()) == 36
    out(f"  Inflationshoch {t.strftime('%Y-%m')} {v:4.1f} %  <-  M2-Hoch {wm.idxmax().strftime('%Y-%m')} {wm.max():4.1f} %  "
        f"(Abstand {ab(t, wm.idxmax())} Monate{' R' if rand else ''})")
mm = m2j["2022":"2024"]
out(f"  M2 2022-24: tiefste Jahresrate {mm.min():+.1f} % ({mm.idxmin().strftime('%Y-%m')}); CPI-Jahresrate in dieser Zeit min "
    f"{cpij['2022':'2024'].min():.1f} %")

# ---------------- TEIL C ----------------
out()
out("TEIL C - Konjunkturphase je Region (OECD-CLI, Vier-Phasen-Schema; Monatswert bekannt ab Folgemonat + 15 Tage).")
out("  Achtung: Historie mit dem HEUTIGEN Stand der Reihe - der CLI wird rueckwirkend ueberarbeitet; frueher bekannte Werte wichen ab.")


def phase(x):
    d = x.diff()
    p = pd.Series(np.where(x >= 100, np.where(d >= 0, "Aufschwung", "Abschwaechung"),
                           np.where(d < 0, "Abschwung", "Erholung")), index=x.index)
    return p.where(d.notna())


def regionen(q):
    rg = {k: roh(v, q) for k, v in CLI.items()}
    rg["Eurozone"] = pd.concat([rg["DEU"], rg["FRA"], rg["ITA"]], axis=1).dropna().mean(axis=1)
    return rg


reg = regionen(None)
PH = {}
for k in ["USA", "Eurozone", "Japan", "China", "GB", "G7"]:
    p = phase(reg[k])
    PH[k] = p
    q = p["1999":].value_counts(normalize=True) * 100
    flips = int((p["1999":] != p["1999":].shift()).sum())
    out(f"  {k:<9} ab 1999: " + ", ".join(f"{n} {q.get(n, 0):.0f} %" for n in ["Aufschwung", "Abschwaechung", "Abschwung", "Erholung"])
        + f"; Phasenwechsel {flips}")

# ---------------- TEIL D ----------------
out()
out("TEIL D - Geldpolitik (E-280, Fassung 2) x Konjunkturphase der Region, taeglich ab 1999 (CLI ab Bekanntwerden).")
MONATLICH = ("IRSTCI01JPM156N", "IRSTCI01GBM156N", "IRSTCI01CHM156N", "INTDSRCNM193N", "JPNASSETS")


def reihe7(n):
    x = f7[f7.reihe == n].drop_duplicates("datum").set_index("datum")["wert"].sort_index()
    if n in MONATLICH:
        x.index = x.index + pd.DateOffset(months=2)
    if n == "WALCL":
        x.index = x.index + pd.Timedelta(days=1)       # Mittwochsstand, erscheint donnerstags
    if n == "ECBASSETSW":
        x.index = x.index + pd.Timedelta(days=4)       # Freitagsstand, erscheint dienstags
    return x


TAG = pd.date_range("1997-01-01", SCHNITT, freq="D")    # ab 1997 gerechnet, ausgewertet ab 1999 (Randfehler vermieden)


def taeglich(x):
    return x.reindex(x.index.union(TAG)).ffill().reindex(TAG)


fed = taeglich(pd.concat([reihe7("DFEDTAR")[:"2008-12-15"], reihe7("DFEDTARU")["2008-12-16":]]))
ZINS = {"Fed": fed, "EZB": taeglich(reihe7("ECBDFR")), "BoJ": taeglich(reihe7("IRSTCI01JPM156N")), "BoE": taeglich(reihe7("IUDSOIA"))}
BIL = {"Fed": reihe7("WALCL"), "EZB": reihe7("ECBASSETSW"), "BoJ": reihe7("JPNASSETS")}


def zustand_geld(nb):
    """Regel aus geldpolitik_risiko_beschreibung.py (E-280, Fassung 2), unveraendert; liefert auch die Bilanzrichtung."""
    z = ZINS[nb]
    d91 = (z - z.shift(91)).round(6)
    sig = pd.Series(np.where(d91 >= 0.10, 1.0, np.where(d91 <= -0.10, -1.0, np.nan)), index=TAG)
    dz1 = z.diff().round(6)
    start = sig.notna() & ((sig != sig.shift()) | sig.shift().isna())
    weiter = sig.notna() & (dz1.abs() >= 0.05) & (np.sign(dz1) == sig)
    ev = sig.where(start | weiter)
    letzte = ev.ffill(limit=365)
    zr = letzte.fillna(0.0).where(d91.notna())
    if nb in BIL:
        b = BIL[nb]
        lag = 12 if nb == "BoJ" else 52
        g = taeglich(b / b.shift(lag) - 1)
        br = pd.Series(np.where(g >= 0.05, 1, np.where(g <= -0.05, -1, 0)), index=TAG).where(g.notna())
    else:
        br = pd.Series(np.nan, index=TAG)
    ges = []
    for a, b_ in zip(zr.values, br.values):
        if np.isnan(a):
            ges.append(None)
            continue
        b_ = 0 if np.isnan(b_) else b_
        bb = -b_
        if a == 0 and bb == 0:
            ges.append("neutral")
        elif a != 0 and bb != 0 and a != bb:
            ges.append("gemischt")
        else:
            ges.append("Straffung" if (a or bb) > 0 else "Lockerung")
    return pd.Series(ges, index=TAG), dz1, br


def phase_taeglich(p):
    p = p.copy()
    p.index = p.index + pd.DateOffset(months=1) + pd.Timedelta(days=15)
    return p.reindex(p.index.union(TAG)).ffill().reindex(TAG)


PAAR = {"Fed": "USA", "EZB": "Eurozone", "BoJ": "Japan", "BoE": "GB"}
AB = pd.Timestamp("1999-04-02")
GEG, FEDSTART = {}, []
for nb, rg in PAAR.items():
    g, dz1, br = zustand_geld(nb)
    p = phase_taeglich(PH[rg])
    ok = g.notna() & p.notna() & (g.index >= AB)
    tab = pd.crosstab(g[ok], p[ok], normalize=True) * 100
    out(f"  {nb} x {rg}: Anteil der Tage in % (Zeilen Geldpolitik, Spalten Phase), {ok.sum()} Tage ab {g[ok].index[0].date()}")
    cols = [c for c in ["Aufschwung", "Abschwaechung", "Abschwung", "Erholung"] if c in tab.columns]
    out("    " + f"{'':<10}" + "".join(f"{c:>14}" for c in cols))
    for zl in ["Straffung", "neutral", "gemischt", "Lockerung"]:
        if zl in tab.index:
            out("    " + f"{zl:<10}" + "".join(f"{tab.loc[zl, c]:>14.1f}" for c in cols))
    geg = ok & (g == "Straffung") & p.isin(["Abschwaechung", "Abschwung"])
    GEG[nb] = (geg, g, p)
    sel = geg.astype(int)
    st_ = sel[(sel == 1) & (sel.shift(1, fill_value=0) == 0)].index
    en_ = sel[(sel == 0) & (sel.shift(1, fill_value=0) == 1)].index
    out(f"    Gegenlauf {geg[ok].mean() * 100:.1f} % der Tage; Strecken >= 60 Tage (Straffung waehrend Abschwaechung/Abschwung):")
    n = 0
    for a in st_:
        b = en_[en_ > a]
        b = b[0] - pd.Timedelta(days=1) if len(b) else SCHNITT
        dauer = (b - a).days + 1
        if dauer < 60:
            continue
        n += 1
        schritte = int((dz1[a:b] >= 0.05).sum()) if nb != "BoE" else int((dz1[a:b] >= 0.15).sum())
        abbau = bool((br[a:b] == -1).any())
        zusatz = ""
        if nb == "Fed":
            FEDSTART.append(a)
            folg = [r for r in REZ if a <= r <= a + pd.DateOffset(months=24)]
            frist = a + pd.DateOffset(months=24) <= SCHNITT
            zusatz = (f" -> US-Rezession {folg[0].strftime('%Y-%m')}" + (" (Corona, aeusserer Schock)" if folg[0].year == 2020 else "")
                      if folg else (" -> keine US-Rezession binnen 24 Monaten" if frist else " -> Frist (24 Monate) laeuft noch"))
        anteil_ab = (p[a:b] == "Abschwung").mean() * 100
        out(f"      {a.date()} bis {b.date()} ({dauer} T; davon Abschwung {anteil_ab:.0f} %; Zinserhoehungen darin {schritte}"
            f"{'; Bilanzabbau' if abbau else ''}){zusatz}")
    if n == 0:
        out("      keine")
    nach = ok & (g == "Lockerung") & (p == "Aufschwung")
    out(f"    Nachzuegler (Lockerung im Aufschwung): {nach.sum()} Tage = {nach.sum() / ok.sum() * 100:.1f} % der Tage")
out("  (Zinserhoehungen: Tage mit Anstieg >= 0,05 Pp; BoE/SONIA >= 0,15 Pp wegen Tagesrauschen; BoJ ueber Monatswert, grob)")

# ---------------- TEIL E ----------------
out()
out("TEIL E - Stand am 30.11.2026 im ECHTZEITSTAND (ALFRED: so, wie am 30.11. veroeffentlicht; keine spaeteren Revisionen):")
regS = regionen(st8)
PHS = {}
for k in ["USA", "Eurozone", "Japan", "China", "GB", "G7"]:
    x = regS[k].dropna()
    p = phase(x).dropna()
    PHS[k] = p
    folge = " > ".join(f"{v}" for v in p.iloc[-6:].values)
    dauer = 1
    while dauer < len(p) and p.iloc[-1 - dauer] == p.iloc[-1]:
        dauer += 1
    out(f"  {k:<9} CLI {x.iloc[-1]:.3f} (Stand {x.index[-1].strftime('%Y-%m')}; Vormonat {x.iloc[-2]:.3f}, Abstand {x.iloc[-1] - x.iloc[-2]:+.3f})"
        f" Phase {p.iloc[-1]} seit {dauer} Monaten; letzte 6: {folge}")
emz = {}
for k, v in EM.items():
    p = phase(roh(v, st8)).dropna()
    emz[k] = p.iloc[-1]
out("  Schwellenlaender je Phase: " + ", ".join(f"{n}: " + "/".join(k for k, v in emz.items() if v == n)
                                             for n in ["Aufschwung", "Abschwaechung", "Abschwung", "Erholung"] if n in emz.values()))
mehr = pd.Series(list(emz.values())).value_counts()
out("  UEBER REGION (Regel R, je Kennzeichnung): Schweiz KONJUNKTUR -> Eurozone (Hauptabnehmer): " + PHS["Eurozone"].iloc[-1]
    + " (SNB-Geldpolitik nie ueber Region: Luecke). Schwellenlaender gesamt: "
    + (f"{mehr.index[0]} ({mehr.iloc[0]} von {len(emz)})" if mehr.iloc[0] >= 4 else
       "UNEINHEITLICH (" + ", ".join(f"{k} {v}" for k, v in mehr.items()) + f" von {len(emz)}; Mehrheit = mind. 4)"))
for nb, rg in PAAR.items():
    g = GEG[nb][1]
    ps = phase_taeglich(PHS[rg])
    gl = g.iloc[-1] == "Straffung" and ps.iloc[-1] in ("Abschwaechung", "Abschwung")
    seit = ""
    if gl:
        s_ = ((g == "Straffung") & ps.isin(["Abschwaechung", "Abschwung"])).astype(int)
        beg = s_[(s_ == 1) & (s_.shift(1, fill_value=0) == 0)].index[-1]
        seit = f" seit {beg.date()}"
    out(f"  {nb}: Geldpolitik {g.iloc[-1]}, Phase {rg} {ps.iloc[-1]} -> " + (f"GEGENLAUF{seit}" if gl else "kein Gegenlauf"))

out()
out("  Zinskurve je Region = 10-J-Rendite (Monatsmittel, OECD; bekannt ab Folgemonat + 20 T) minus Leitzins am Monatsende:")
LEIT = {"Eurozone (DE 10 J - EZB-Einlagensatz)": ("IRLTLT01DEM156N", taeglich(reihe7("ECBDFR"))),
        "GB (10 J - SONIA)": ("IRLTLT01GBM156N", taeglich(reihe7("IUDSOIA"))),
        "Japan (10 J - Tagesgeld)": ("IRLTLT01JPM156N", taeglich(reihe7("IRSTCI01JPM156N")))}
for name, (r10, lz) in LEIT.items():
    x = roh(r10, st8).dropna()
    x = x[(x.index + pd.DateOffset(months=1) + pd.Timedelta(days=20)) <= SCHNITT]
    sp = pd.Series([x[t] - lz.asof(t + pd.offsets.MonthEnd(0)) for t in x.index[-4:]], index=x.index[-4:])
    out(f"    {name:<40} {sp.iloc[-1]:+.2f} Pp (Stand {sp.index[-1].strftime('%Y-%m')}; 3 Mon. davor {sp.iloc[-4]:+.2f})")
out("    Schweiz: keine taugliche Reihe (CLI bei FRED seit 11/2022 still, SNB-Leitzins untauglich, E-280) - Luecke")

out()
out("  USA-Begleitfakten im Echtzeitstand 30.11. (Spalte 'Stand' = Beobachtungsdatum; 'vor 3 M' / 'vor 1 J' kalendergenau):")


def zeige(n, name, fmt):
    x = roh(n, st8).dropna()
    out(f"    {name:<46} {fmt(x):>30}   Stand {x.index[-1].date()}")


def vor(x, **kw):
    return x.asof(x.index[-1] - pd.DateOffset(**kw))


def mj(x):
    return jrate(x).dropna()


zeige("T10Y3M", "Zinskurve 10J-3M (Pp)", lambda s: f"{s.iloc[-1]:+.2f} (vor 3 M {vor(s, months=3):+.2f})")
zeige("T10Y2Y", "Zinskurve 10J-2J (Pp)", lambda s: f"{s.iloc[-1]:+.2f} (vor 3 M {vor(s, months=3):+.2f})")
zeige("DGS2", "Rendite 2 J (%)", lambda s: f"{s.iloc[-1]:.2f} (vor 3 M {vor(s, months=3):.2f})")
zeige("DGS10", "Rendite 10 J (%)", lambda s: f"{s.iloc[-1]:.2f} (vor 3 M {vor(s, months=3):.2f})")
zeige("T10YIE", "Inflationserwartung 10 J (Breakeven %)", lambda s: f"{s.iloc[-1]:.2f} (vor 3 M {vor(s, months=3):.2f})")
zeige("NFCI", "Finanzbedingungen NFCI (>0 = straffer)", lambda s: f"{s.iloc[-1]:+.2f} (vor 3 M {vor(s, months=3):+.2f})")
zeige("STLFSI4", "Finanzstress STLFSI4 (>0 = Stress)", lambda s: f"{s.iloc[-1]:+.2f} (vor 3 M {vor(s, months=3):+.2f})")
zeige("DRTSCILM", "Kreditumfrage: Banken mit strengeren Standards %", lambda s: f"{s.iloc[-1]:+.1f} (vor 1 J {vor(s, months=12):+.1f})")
zeige("ICSA", "Erstantraege 4-W-Mittel", lambda s: f"{s.rolling(4).mean().iloc[-1]:,.0f} (52-W-Tief {s.rolling(4).mean().iloc[-52:].min():,.0f})")
zeige("PERMIT", "Baugenehmigungen, Jahresrate %", lambda s: f"{mj(s).iloc[-1]:+.1f}")
zeige("NEWORDER", "Neuauftraege Kapitalgueter, Jahresrate %", lambda s: f"{mj(s).iloc[-1]:+.1f}")
zeige("AWHMAN", "Wochenstunden Industrie", lambda s: f"{s.iloc[-1]:.1f} (vor 1 J {vor(s, months=12):.1f})")
zeige("SAHMREALTIME", "Sahm-Regel (>= 0,5 = Ausloeser)", lambda s: f"{s.iloc[-1]:.2f}")
zeige("UNRATE", "Arbeitslosenquote %", lambda s: f"{s.iloc[-1]:.1f} (Tief 36 M {s[s.index[-1] - pd.DateOffset(months=36):].min():.1f})")
zeige("PAYEMS", "Beschaeftigung, Zuwachs 3-M-Mittel (Tsd.)", lambda s: f"{(s.iloc[-1] - vor(s, months=3)) / 3:+.0f}")
zeige("INDPRO", "Industrieproduktion, Jahresrate %", lambda s: f"{mj(s).iloc[-1]:+.1f}")
zeige("CPIAUCSL", "Inflation CPI, Jahresrate % (letzte berechenbare)", lambda s: f"{mj(s).iloc[-1]:.1f} ({mj(s).index[-1].strftime('%Y-%m')})")
zeige("CPILFESL", "Kerninflation CPI, Jahresrate % (letzte ber.)", lambda s: f"{mj(s).iloc[-1]:.1f} ({mj(s).index[-1].strftime('%Y-%m')})")
zeige("CPIAUCSL", "Inflation CPI, 3-Monats-Rate annualisiert %", lambda s: f"{((s.iloc[-1] / vor(s, months=3)) ** 4 - 1) * 100:.1f}")
zeige("PCEPILFE", "Kern-PCE, Jahresrate %", lambda s: f"{mj(s).iloc[-1]:.1f}")
zeige("M2SL", "Geldmenge M2, Jahresrate %", lambda s: f"{mj(s).iloc[-1]:+.1f}")
zeige("BUSLOANS", "Unternehmenskredite, Jahresrate %", lambda s: f"{mj(s).iloc[-1]:+.1f}")
zeige("WALCL", "Fed-Bilanz, Rate zum Vorjahr %", lambda s: f"{(s.iloc[-1] / vor(s, years=1) - 1) * 100:+.1f}")
nl_w = roh("WALCL", st8)
nl_t = roh("WTREGEN", st8).reindex(nl_w.index, method="ffill")
nl_r = roh("RRPONTSYD", st8).reindex(nl_w.index, method="ffill") * 1000
nl = ((nl_w - nl_t - nl_r) / 1000).dropna()
out(f"    {'Nettoliquiditaet (Bilanz - TGA - RRP), Mrd. USD':<46} {f'{nl.iloc[-1]:,.0f} (vor 1 J {vor(nl, years=1):,.0f})':>30}   Stand {nl.index[-1].date()}")
zeige("DTWEXBGS", "Dollar breit, zum Vorjahr %", lambda s: f"{(s.iloc[-1] / vor(s, years=1) - 1) * 100:+.1f}")
zeige("DEXJPUS", "Yen je Dollar", lambda s: f"{s.iloc[-1]:.1f} (vor 3 M {vor(s, months=3):.1f})")
zeige("DCOILWTICO", "Oel WTI, zum Vorjahr %", lambda s: f"{(s.iloc[-1] / vor(s, years=1) - 1) * 100:+.1f}")
zeige("PCOPPUSDM", "Kupfer, Jahresrate %", lambda s: f"{mj(s).iloc[-1]:+.1f}")
zeige("NASDAQCOM", "Nasdaq, Abstand zum 200-T-Schnitt %", lambda s: f"{(s.iloc[-1] / s.iloc[-200:].mean() - 1) * 100:+.1f}")

# ---------------- TEIL F ----------------
out()
out("TEIL F - Was die Maerkte 3/6/12 Monate NACH dem Beginn taten (nur Daten bis 30.11.; Aktien/Gold/BTC aus messdaten.db bis 09/2026).")
out("         Aufzaehlung ohne Folgerung; Anleihen = TLT (lange US-Staatsanleihen), Rendite = Veraenderung der 10-J-Rendite in Pp.")
con = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
kurs = pd.read_sql("SELECT symbol, date, close FROM price_history_ohlc WHERE symbol IN ('SPY','TLT','GLD','BTC')", con, parse_dates=["date"])
con.close()
KURS = {s: g.set_index("date")["close"].sort_index() for s, g in kurs.groupby("symbol")}
KURS["Nasdaq"] = roh("NASDAQCOM")
KURS["Dollar"] = roh("DTWEXBGS")
KURS["Oel"] = roh("DCOILWTICO")
d10 = roh("DGS10")


def nachher(x, t, m, diff=False):
    if x.empty or t < x.index[0] or t + pd.DateOffset(months=m) > x.index[-1]:
        return "     -"
    a, b = x.asof(t), x.asof(t + pd.DateOffset(months=m))
    if pd.isna(a) or pd.isna(b) or a <= 0 and not diff:
        return "     -"
    return f"{b - a:+6.2f}" if diff else f"{(b / a - 1) * 100:+6.1f}"


def zeile_f(t):
    teile = []
    for nm in ["Nasdaq", "SPY", "TLT", "GLD", "BTC", "Dollar", "Oel"]:
        teile.append(nm + " " + "/".join(nachher(KURS[nm], t, m).strip() for m in (3, 6, 12)))
    teile.append("Rendite10J " + "/".join(nachher(d10, t, m, diff=True).strip() for m in (3, 6, 12)))
    return " | ".join(teile)


out("  Fed-Gegenlauf, Beginn (Strecken >= 60 T):")
for t in FEDSTART:
    out(f"    {t.date()}: " + zeile_f(t))
out("  Inversion 10J-3M, Beginn (Monatsanfang):")
for t in INV:
    out(f"    {t.date()}: " + zeile_f(t))

# ---------------- TEIL H ----------------
out()
out("TEIL H - DATENAUSKUNFT FUER K (keine Machbarkeitszeile nach E-265): Bloecke der GANZEN Kursgeschichte je Asset und Horizont,")
out("         Block = max(15 T, 3 x H), abgeschnitten wie messnorm. Das ist nur eine OBERGRENZE - E-265 zaehlt Bloecke MIT FALL (Teil G, 'ep').")
HOR = [("1T", 1, 1.4), ("5T", 5, 7.0), ("1M", pd.DateOffset(months=1), 30.4), ("3M", pd.DateOffset(months=3), 91.3),
       ("6M", pd.DateOffset(months=6), 182.6), ("12M", pd.DateOffset(months=12), 365.25)]
ASSETS = ["Nasdaq", "SPY", "TLT", "GLD", "BTC", "Dollar", "Oel"]
KURS["Oel"] = KURS["Oel"].where(KURS["Oel"] > 0)          # negativer WTI-Schluss 20.04.2020 ausgeschlossen
out("    " + f"{'Asset':<8}{'von':>12}{'bis':>12}{'Jahre':>7}" + "".join(f"{h:>8}" for h, _, _ in HOR))
for a in ASSETS:
    x = KURS[a].dropna()
    x = x[x.index <= SCHNITT]
    tage = (x.index[-1] - x.index[0]).days
    bl = [tage // max(15.0, 3 * d) for _, _, d in HOR]
    out("    " + f"{a:<8}{str(x.index[0].date()):>12}{str(x.index[-1].date()):>12}{tage / 365.25:>7.1f}"
        + "".join(f"{b:>7.0f}{'!' if b < 20 else ' '}" for b in bl))
out("    (! = unter 20 Bloecken schon in der ganzen Geschichte. 1T/5T = Handelstage des Assets, BTC = Kalendertage.)")

# ---------------- TEIL G ----------------
out()
out("TEIL G - KURSVERLAUF NACH EREIGNIS/ZUSTAND. Rueckblick-Bewertung nach E-277 (Stufe Bewertung), UNGEPRUEFT: keine Messung nach")
out("         Messnorm, keine Nullwelt, kein Band. Kein Befund, keine Begruendung (Regel 4), keine Aussage fuer die Zukunft.")
out("         Der Vergleich Fall/Basis PRUEFT NICHTS - kein Feld ist als 'drueckt' oder 'drueckt nicht' zu lesen.")
out("         Je Feld: n Stichtage/ep unabhaengige Episoden (Abstand > H) | Median Rendite Fall/Basis | Anteil < 0 Fall/Basis |")
out("         Median tiefster Schluss Fall/Basis (min 0). [J] Kalenderjahre, [g] Anteil des groessten Jahres an n (1M).")


def wirkung(x, t, off):
    i = x.index.searchsorted(t, side="right") - 1
    if i < 0:
        return None
    a = x.iloc[i]
    if isinstance(off, int):
        if i + off >= len(x):
            return None
        w = x.iloc[i + 1: i + off + 1]
        e = x.iloc[i + off]
    else:
        if t + off > x.index[-1]:
            return None
        w = x[(x.index > t) & (x.index <= t + off)]
        e = x.asof(t + off)
    if pd.isna(a) or a <= 0 or w.empty or pd.isna(e):
        return None
    return (e / a - 1) * 100, min(0.0, (w.min() / a - 1) * 100)


def handelstag(t):
    i = nas.index.searchsorted(t)
    return nas.index[i] if i < len(nas) else None


MONERSTE = [handelstag(m) for m in pd.date_range("1971-02-01", SCHNITT, freq="MS")]
MONERSTE = [m for m in MONERSTE if m is not None]
nas200 = nas.rolling(200).mean()
vortag = lambda s, t: s[s.index < t].iloc[-1] if (s.index < t).any() else np.nan


# FRED datiert DFEDTARU ab 03/2017 auf den WIRKSAMKEITSTAG (Donnerstag nach der FOMC-Ankuendigung am Mittwoch), davor auf den
# Entscheidungstag. Bezug ist einheitlich der ANKUENDIGUNGSTAG: ab 2017-03 einen Handelstag zurueck (Befund der Nachrechnung 16.12.).
def ankuendigung(t):
    if t < pd.Timestamp("2017-03-01"):
        return t
    vor = nas.index[nas.index < t]
    return vor[-1]


ANGEKUENDIGT = pd.Timestamp("1994-02-04")     # vorher gab die Fed Zielsatzaenderungen nicht bekannt - kein "bekannt am"
erh_tage = [ankuendigung(t) for t in erh if ANGEKUENDIGT <= t <= SCHNITT]
E1 = [t for t in erh_tage if vortag(nas, t) < vortag(nas200, t)]
E2 = [t for t in erh_tage if vortag(nas, t) >= vortag(nas200, t)]
k3t = roh("T10Y3M")
E3 = [t for t in erh_tage if vortag(k3t, t) < 0]
gF, _, _ = zustand_geld("Fed")
gegF = GEG["Fed"][0]
z_str = lambda t: (t - pd.Timedelta(days=1)) in gF.index and gF[t - pd.Timedelta(days=1)] == "Straffung"
schwach = lambda t: vortag(nas, t) < vortag(nas200, t)
ab99 = [m for m in MONERSTE if m >= AB]
Z1 = [m for m in ab99 if z_str(m)]
Z2 = [m for m in Z1 if schwach(m)]
Z3 = [m for m in ab99 if bool(gegF.get(m - pd.Timedelta(days=1), False))]
Z4 = [m for m in MONERSTE if m >= pd.Timestamp("1982-02-01") and vortag(k3t, m) < 0]
FAELLE = [("E1 Erhoehung, Markt schwach", E1), ("E2 Erhoehung, Markt stark", E2), ("E3 Erhoehung, Kurve invertiert", E3),
          ("Z1 Fed-Straffung", Z1), ("Z2 Straffung + Markt schwach", Z2), ("Z3 Fed-Gegenlauf", Z3), ("Z4 Kurve invertiert", Z4)]


def ohne_rezession(t):
    if t + pd.DateOffset(months=24) > SCHNITT:
        return False                              # Frist offen - weder mit noch ohne
    return not any(t <= r <= t + pd.DateOffset(months=24) for r in REZ)


def zeile(x, tage, basis):
    teile = []
    for h, off, d in HOR:
        r = [(t, wirkung(x, t, off)) for t in tage]
        r = [(t, v) for t, v in r if v is not None]
        b = [wirkung(x, t, off) for t in basis]
        b = np.array([v for v in b if v is not None])
        if not r or not len(b):
            teile.append(f"{h} -")
            continue
        a = np.array([v for _, v in r])
        ts = [t for t, _ in r]
        ep = 1 + sum((ts[k] - ts[k - 1]).days > d for k in range(1, len(ts)))
        teile.append(f"{h} {len(a)}/{ep}ep {np.median(a[:, 0]):+.1f}/{np.median(b[:, 0]):+.1f} "
                     f"{(a[:, 0] < 0).mean() * 100:.0f}/{(b[:, 0] < 0).mean() * 100:.0f} {np.median(a[:, 1]):.1f}/{np.median(b[:, 1]):.1f}")
    return " | ".join(teile)


for name, tage in FAELLE:
    if not tage:
        out(f"  {name}: keine Stichtage")
        continue
    jahre = sorted({t.year for t in tage})
    out(f"  {name}: {len(tage)} Stichtage in {len(jahre)} Kalenderjahren ({tage[0].strftime('%Y-%m')} bis {tage[-1].strftime('%Y-%m')})")
    basis = [m for m in MONERSTE if tage[0] <= m <= tage[-1]]       # Basis = Zeitraum DES FALLS (erster bis letzter Stichtag)
    for a in ASSETS:
        x = KURS[a].dropna()
        g1 = [t for t in tage if wirkung(x, t, pd.DateOffset(months=1)) is not None]
        jx = pd.Series([t.year for t in g1]).value_counts()
        kopf = f"[{len(jx):>2} J, g {jx.iloc[0] / len(g1) * 100:3.0f} %]" if len(g1) else "[ 0 J]"
        out(f"    {a:<7}{kopf} " + zeile(x, tage, basis))
    oR = [t for t in tage if ohne_rezession(t)]
    if oR and len(oR) < len(tage):
        out(f"    Nasdaq nur Stichtage OHNE US-Rezession binnen 24 M ({len(oR)} von {len(tage)}; NACHTRAEGLICHE Einteilung, als Bedingung"
            f" nicht verwendbar): " + zeile(KURS["Nasdaq"].dropna(), oR, basis))
out("  Basis = alle Monatsersten im Zeitraum des Falls (erster bis letzter Stichtag); sie enthaelt die Fall-Tage selbst (verwaessert).")
out("  Erhoehungen ab 04.02.1994 (vorher nicht angekuendigt), Bezug = Schluss am ANKUENDIGUNGSTAG (die Reaktion am Tag ist nicht")
out("  enthalten), 'schwach' = Nasdaq am Vortag unter seinem 200-T-Schnitt. Z3 nutzt den heutigen (revidierten) CLI - Vorgriff durch")
out("  Revision moeglich; Z1 ruht auf E-280 Fassung 2 (nach dem ersten Blick gesetzt). Stichtage ueberlappen: 'Anteil < 0' ist keine")
out("  Wahrscheinlichkeit. Die Stichtage werden nicht mit Datum ausgegeben (Muster E-258/E-265).")

with open(AUS, "w", encoding="utf-8") as fh:
    fh.write("\n".join(Z) + "\n")

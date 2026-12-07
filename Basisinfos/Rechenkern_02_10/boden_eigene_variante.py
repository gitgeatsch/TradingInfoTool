"""Bodenbereich BTC - die eigene Variante beschreiben (Scheideweg-Voranalyse §27.14, Siegel ae48e8a8; E-229).

    python Basisinfos/Rechenkern_02_10/boden_eigene_variante.py

BESCHREIBUNG, keine Messung (E-216): keine Nullwelt, kein Urteil "traegt". Alle Groessen stehen in §27.14 und werden hier nur umgesetzt.
Nur lesend (mode=ro): data/_spot/coinmetrics.db, data/messdaten.db, data/funding_historie.db, data/onchain_historie.db,
data/tradinginfotool.db (macro_snapshot, am Desktop - am NB ist diese Datei die Produktion). Kein Netz, kein LLM, kein Betriebscode,
schreibt nur die eigene Ausgabe boden_eigene_variante.txt neben dieses Skript.

AUSLEGUNG, festgelegt VOR dem ersten Lauf (in §27.14 nicht genau bestimmt):
  - Fenster je Ereignis fuer Frage 1/3: Tief -180 T bis Tief +90 T; "erstes Anzeigen" = erster Tag im Fenster.
  - Episode (Frage 2): zusammenhaengende An-Tage, neue Episode nach > 30 T ohne An; "ausserhalb" = Episodenbeginn in keinem Ereignisfenster.
  - Perzentile der neuen Marken: wachsendes Fenster ab dem ersten Wert der jeweiligen Reihe, mindestens 365 Werte (q unveraendert ab 2013, E-64).
  - Umsatz: Binance-Tageskerze BTC (volume x close = USD) / eigener 365-T-Median (mindestens 180 Werte); Tage 2022-07-01 bis 2023-03-31
    (Nullgebuehr-Phase) vor Median und Perzentil auf "nicht verfuegbar" gesetzt.
  - Zaehlung: Umsatz, Funding, Breite, Fear & Greed, aktive Adressen (der Sturz ist die Regel selbst, nicht Teil der Zaehlung).
  - Boden-Zielzone AZ-4: Log-Log-Regression wie indicators/calculations.py::compute_btc_log_regression_risk (hier nachgerechnet,
    Historie je Tag auf den Tag gekuerzt), Band = min/max von BTC_CYCLE_BOTTOM_DEVIATIONS_STD x (1 - 0,15 Reifegrad-Daempfer);
    OHNE Aktien-/VIX-Overlay (keine Historie dafuer). "Zeigt an" = Kurs <= obere Zonenkante. Monatlich gerechnet (Monatsende),
    dazwischen gehalten - Rechenzeit.
  - Korrelation (Frage 4): Spearman der stetigen Groessen auf gemeinsamen Tagen ab 2020-03-01.
NACHTRAG NACH GEGENPRUEFUNG (07.12., nur Auswertung, keine Groesse des Siegels geaendert):
  - AZ-4 beide Zeilen: "in der Zone" (Wortlaut des Siegels) und "Kurs <= obere Kante" (meine erste Auslegung, Abweichung vom Siegel).
  - Zaehlung in beiden Fassungen: 4 Marken (Umsatz, Funding, Breite, F&G - wie E-229/K45) und 5 Marken (dazu aktive Adressen - wie Tabelle §27.14).
  - Frage 1: erster An-Tag im Fenster UND letzter Episodenbeginn bis zum Tief (die Fenster 2022-06/2022-11 ueberlappen);
    "<=-180" = am Fensteranfang schon an (links zensiert); "n.v. bis +X" = Marke wird erst im Fenster verfuegbar; Umsatz 2022-11 = "offen".
  - Frage 4: paarweise Spearman (listenweise haette 07.2022-09.2023 gestrichen).
  - Ereignisdaten = CoinMetrics-Schlusskurs-Minimum (2020-03-12, 2022-11-09); §8.4 nennt Binance-Tiefs (2020-03-13, 2022-11-21).
"""
import os
import sqlite3

import numpy as np
import pandas as pd

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
AUS = os.path.join("Basisinfos", "Rechenkern_02_10", "boden_eigene_variante.txt")
ZEILEN = []


def out(s=""):
    ZEILEN.append(s)
    print(s)


def ro(p):
    return sqlite3.connect("file:%s?mode=ro" % p.replace("\\", "/"), uri=True)


# ---------------- Daten ----------------
c = ro("data/_spot/coinmetrics.db")
cm = pd.read_sql("SELECT tag, PriceUSD AS kurs, CapMVRVCur AS mvrv FROM tag WHERE asset='btc' ORDER BY tag", c, parse_dates=["tag"]).set_index("tag")
c.close()
p = cm["kurs"].asfreq("D").ffill()
mvrv = cm["mvrv"].asfreq("D").ffill()
IDX = p.index
AB = pd.Timestamp("2013-01-01")

c = ro("data/messdaten.db")
k = pd.read_sql("SELECT symbol, date, close, volume FROM price_history_ohlc WHERE assetklasse='krypto' AND currency='USD'", c, parse_dates=["date"])
c.close()
btc_b = k[k.symbol == "BTC"].set_index("date").sort_index()
K = k.pivot(index="date", columns="symbol", values="close").sort_index().asfreq("D")

c = ro("data/funding_historie.db")
fund = pd.read_sql("SELECT datum, wert FROM funding WHERE symbol='BTC' ORDER BY datum", c, parse_dates=["datum"]).set_index("datum")["wert"]
c.close()
c = ro("data/onchain_historie.db")
adr = pd.read_sql("SELECT datum, wert FROM adractcnt WHERE symbol='BTC' ORDER BY datum", c, parse_dates=["datum"]).set_index("datum")["wert"]
c.close()
c = ro("data/tradinginfotool.db")
fg = pd.read_sql("SELECT date, fear_greed_value AS w FROM macro_snapshot WHERE fear_greed_value IS NOT NULL ORDER BY date", c, parse_dates=["date"])
c.close()
fg = fg.groupby("date")["w"].last()


def pct_eigen(x):
    """Perzentil im wachsenden Fenster ab dem ersten Wert, mindestens 365 Werte."""
    x = x.dropna()
    return x.expanding(min_periods=365).rank(pct=True).reindex(IDX)


def pct_ab2013(x):
    x = x[x.index >= AB]
    return x.expanding(min_periods=365).rank(pct=True).reindex(IDX)


# ---------------- Bausteine ----------------
lr = np.log(p).diff()
dd = p / p.cummax() - 1
vol = lr.rolling(365, min_periods=300).std() * np.sqrt(365)
s1400 = p.rolling(1400, min_periods=1400).mean()
teile = [pct_ab2013(mvrv), 1 - pct_ab2013(-dd / vol), pct_ab2013(p / s1400)]
verf = sum(t.notna().astype(int) for t in teile)
q = (sum(t.fillna(0) for t in teile) / verf).where(verf >= 2)

s200 = p.rolling(200, min_periods=200).mean()
s365 = p.rolling(365, min_periods=365).mean()
s550 = p.rolling(550, min_periods=550).mean()
mayer = p / s200
jahr = p / s365
kanal = p / s550

sig = lr.rolling(365, min_periods=300).std().shift(1)
z_tag = lr / sig
z_woche = np.log(p / p.shift(7)) / (sig * np.sqrt(7))

um = (btc_b["volume"] * btc_b["close"]).asfreq("D")
um[(um.index >= "2022-07-01") & (um.index <= "2023-03-31")] = np.nan
um_rel = um / um.rolling(365, min_periods=180).median()

s50 = K.rolling(50, min_periods=40).mean()
gueltig = s50.notna().sum(axis=1)
breite = ((K > s50) & s50.notna()).sum(axis=1) / gueltig.where(gueltig >= 50)

adr_d = adr.asfreq("D")
adr_rel = adr_d.rolling(30, min_periods=25).mean() / adr_d.rolling(365, min_periods=300).mean()


# Boden-Zielzone AZ-4 (nachgerechnet, monatlich)
GEN = pd.Timestamp("2009-01-03")
BAND = (-1.16, -0.78, -1.26)
DAEMPFER = 0.15
az_ober = pd.Series(np.nan, index=IDX)
az_unter = pd.Series(np.nan, index=IDX)
az_dev = pd.Series(np.nan, index=IDX)
xs_all = np.log10((IDX - GEN).days.values.astype(float))
ys_all = np.log10(p.values)
monatsenden = IDX[(IDX >= "2013-01-01")][IDX[(IDX >= "2013-01-01")].is_month_end]
for t in monatsenden:
    n = IDX.get_loc(t) + 1
    xs, ys = xs_all[:n], ys_all[:n]
    ok = np.isfinite(ys)  # fuehrende Tage ohne CoinMetrics-Kurs (wie 'Preise <= 0 herausgefiltert' im Original)
    xs, ys = xs[ok], ys[ok]
    sl, ic = np.polyfit(xs, ys, 1)
    res = ys - (sl * xs + ic)
    sd = res.std()
    pred = 10 ** (sl * xs[-1] + ic)
    kanten = [e * (1 - DAEMPFER) for e in BAND]
    az_ober[t] = pred * 10 ** (max(kanten) * sd)
    az_unter[t] = pred * 10 ** (min(kanten) * sd)
    az_dev[t] = res[-1] / sd
az_ober = az_ober.ffill()
az_unter = az_unter.ffill()
an = {}
an["q <= 0,20"] = q <= 0.20
an["q <= 0,10"] = q <= 0.10
an["q <= 0,05"] = q <= 0.05
an["Kurs < 200-W-Schnitt"] = p < s1400
an["Kurs < Realized Price"] = mvrv < 1
an["Mayer <= 10. Pz"] = pct_eigen(mayer) <= 0.10
an["1-Jahres-Schnitt <= 10. Pz"] = pct_eigen(jahr) <= 0.10
an["Kanal unter /1,5"] = kanal < 1 / 1.5
an["Kanal unter /2"] = kanal < 0.5
an["Sturz <= -3 sigma"] = (z_tag <= -3) | (z_woche <= -3)
kap = {}
kap["Umsatz >= 90. Pz"] = pct_eigen(um_rel) >= 0.90
kap["Funding <= 10. Pz"] = pct_eigen(fund.asfreq("D")) <= 0.10
kap["Breite <= 10. Pz"] = pct_eigen(breite) <= 0.10
kap["Fear & Greed <= 10. Pz"] = pct_eigen(fg.asfreq("D")) <= 0.10
kap["aktive Adressen <= 10. Pz"] = pct_eigen(adr_rel) <= 0.10
verfuegbar = {"Umsatz >= 90. Pz": pct_eigen(um_rel).notna(), "Funding <= 10. Pz": pct_eigen(fund.asfreq("D")).notna(),
              "Breite <= 10. Pz": pct_eigen(breite).notna(), "Fear & Greed <= 10. Pz": pct_eigen(fg.asfreq("D")).notna(),
              "aktive Adressen <= 10. Pz": pct_eigen(adr_rel).notna()}
for kname, s in kap.items():
    an[kname] = s
VIER = ["Umsatz >= 90. Pz", "Funding <= 10. Pz", "Breite <= 10. Pz", "Fear & Greed <= 10. Pz"]
k_an = sum(kap[n].fillna(False).astype(int) for n in kap)
k_n = sum(verfuegbar[n].astype(int) for n in kap)
k4_an = sum(kap[n].fillna(False).astype(int) for n in VIER)
k4_n = sum(verfuegbar[n].astype(int) for n in VIER)
an["Zaehlung4 >= 1 von n (ohne Adressen)"] = (k4_an >= 1) & (k4_n >= 1)
an["Zaehlung4 >= 2 von n (ohne Adressen)"] = (k4_an >= 2) & (k4_n >= 2)
an["Zaehlung5 >= 1 von n (mit Adressen)"] = (k_an >= 1) & (k_n >= 1)
an["Zaehlung5 >= 2 von n (mit Adressen)"] = (k_an >= 2) & (k_n >= 2)
verfuegbar["Zaehlung4 >= 1 von n (ohne Adressen)"] = verfuegbar["Zaehlung4 >= 2 von n (ohne Adressen)"] = k4_n >= 1
verfuegbar["Zaehlung5 >= 1 von n (mit Adressen)"] = verfuegbar["Zaehlung5 >= 2 von n (mit Adressen)"] = k_n >= 1
an["AZ-4 Kurs in der Zone (Siegel)"] = (p <= az_ober) & (p >= az_unter)
an["AZ-4 Kurs <= obere Kante (Abweichung)"] = p <= az_ober
an["REGEL E-229: Sturz und q(Vortag) <= 0,20"] = an["Sturz <= -3 sigma"] & (q.shift(1) <= 0.20)
for n_ in an:
    an[n_] = an[n_].reindex(IDX).fillna(False).astype(bool)

BOEDEN = ["2015-01-14", "2018-12-15", "2020-03-12", "2021-07-20", "2022-11-09"]
GEGEN = ["2022-06-18", "2026-06-30"]
EREIG = [(pd.Timestamp(t), "Boden") for t in BOEDEN] + [(pd.Timestamp(t), "Gegenfall") for t in GEGEN]
VOR, NACH = 180, 90

out("BODENBEREICH BTC - EIGENE VARIANTE (Scheideweg-Voranalyse §27.14, Siegel ae48e8a8) - BESCHREIBUNG, keine Messung (E-216)")
out("Datenenden: CoinMetrics %s · Binance BTC %s · Breite %s · Funding %s · Fear & Greed %s · aktive Adressen %s" % (
    IDX.max().date(), btc_b.index.max().date(), breite.dropna().index.max().date(), fund.index.max().date(), fg.index.max().date(), adr.index.max().date()))
out("Ereignisfenster: Tief -%d T bis +%d T. Kurs = CoinMetrics-Tagesschluss. Mindestens 8. Blick auf dieselben Zyklen (E-63)." % (VOR, NACH))
out()

# ---------------- Frage 1 und 3 ----------------
out("FRAGE 1 + 3 - je Baustein und Ereignis: erster An-Tag im Fenster (Tage zum Tief) / Kurs dann ueber dem Tief ; letzter Wiederbeginn bis zum Tief (nach >= 1 Tag aus)")
out("  '-' = nicht im Fenster · 'n.v.' = Marke nicht verfuegbar · '<=-180' = am Fensteranfang schon an · 'n.v. bis +X' = erst im Fenster verfuegbar")
kopf = "%-42s" % "Baustein" + "".join("%-26s" % ("%s %s" % (t.strftime("%Y-%m"), "B" if a == "Boden" else "G")) for t, a in EREIG)
out(kopf)
for n_, s in an.items():
    zeile = "%-42s" % n_
    for t, _a in EREIG:
        w0, w1 = t - pd.Timedelta(days=VOR), t + pd.Timedelta(days=NACH)
        vf = verfuegbar[n_].reindex(IDX).fillna(False) if n_ in verfuegbar else None
        if vf is not None and not vf[w0:w1].any():
            zeile += "%-26s" % "n.v."
            continue
        if n_ == "Umsatz >= 90. Pz" and pd.Timestamp("2022-07-01") <= t <= pd.Timestamp("2023-03-31"):
            zeile += "%-26s" % "offen (Nullgebuehr)"
            continue
        zusatz = ""
        if vf is not None and not vf[w0]:
            zusatz = " (n.v. bis %+d)" % (vf[w0:w1][vf[w0:w1]].index.min() - t).days
        w = s[w0:w1]
        if w.any():
            e = w[w].index.min()
            tx = "<=-180" if (e == w.index.min() and s.get(e - pd.Timedelta(days=1), False)) else "%+4d" % (e - t).days
            beg = [d for d in w[w].index if d <= t and not s.get(d - pd.Timedelta(days=1), False)]
            letzt = ("; %+d" % (beg[-1] - t).days) if beg and beg[-1] != e else ""
            zeile += "%-26s" % ("%s T / %+3.0f %%%s%s" % (tx, 100 * (p[e] / p[t] - 1), letzt, zusatz))
        else:
            zeile += "%-26s" % ("-" + zusatz)
    out(zeile)
out("  (B = Boden §8.4 bzw. 2015-01; G = Gegenfall/Zwischentief. 'Kurs dann ueber dem Tief' = Kurs am ersten An-Tag gegen den Kurs am Tief.)")
out()

# ---------------- Frage 2 ----------------
out("FRAGE 2 - Episoden ab 2015 (neue Episode nach > 30 T ohne An): gesamt / davon Beginn ausserhalb aller Ereignisfenster / Anteil An-Tage")
fenster = [(t - pd.Timedelta(days=VOR), t + pd.Timedelta(days=NACH)) for t, _a in EREIG]
for n_, s in an.items():
    s2 = s[s.index >= "2015-01-01"]
    tage = s2[s2].index
    ep = []
    for d in tage:
        if not ep or (d - ep[-1][1]).days > 30:
            ep.append([d, d])
        else:
            ep[-1][1] = d
    aussen = [e for e in ep if not any(a0 <= e[0] <= a1 for a0, a1 in fenster)]
    basis = s2.index if n_ not in verfuegbar else s2.index[verfuegbar[n_].reindex(s2.index).fillna(False).values]
    anteil = 100 * s2.reindex(basis).mean() if len(basis) else float("nan")
    out("  %-42s %3d / %3d   %5.1f %% der verfuegbaren Tage   aussen: %s" % (
        n_, len(ep), len(aussen), anteil, ", ".join(e[0].strftime("%Y-%m") for e in aussen[:12]) + (" ..." if len(aussen) > 12 else "")))
out()

# Grundrate der Zaehlung
for nm, ser, kn in (("4 Marken", an["Zaehlung4 >= 1 von n (ohne Adressen)"], k4_n), ("5 Marken", an["Zaehlung5 >= 1 von n (mit Adressen)"], k_n)):
    gr = ser[(IDX >= "2020-03-01") & (kn.reindex(IDX) >= 3)].mean()
    out("Grundrate (%s): an %.1f %% der Tage ab 2020-03 (mindestens 3 verfuegbare Marken) zeigt mindestens eine Kapitulationsmarke an." % (nm, 100 * gr))
out()

# ---------------- Frage 4 ----------------
out("FRAGE 4 - Verwandtschaft (Spearman, Tageswerte ab 2020-03-01, PAARWEISE gemeinsame Tage); aus dem Ergebnis wird nichts gestrichen oder gewichtet")
out("  (q enthaelt MVRV und K/200W per Bau - deren hohe Werte sind teils Identitaet; Umsatz fehlt 07.2022-09.2023)")
stetig = pd.DataFrame({
    "q": q, "K/200W": p / s1400, "MVRV": mvrv, "Mayer": mayer, "K/1J": jahr, "Kanal": kanal, "Sturz-Woche": z_woche,
    "Umsatz": um_rel.reindex(IDX), "Funding": fund.asfreq("D").reindex(IDX), "Breite": breite.reindex(IDX), "F&G": fg.asfreq("D").reindex(IDX),
    "Adressen": adr_rel.reindex(IDX)})
st = stetig[stetig.index >= "2020-03-01"]
kor = st.corr(method="spearman", min_periods=200)
out("  Tage je Reihe: von %d bis %d" % (st.notna().sum().min(), st.notna().sum().max()))
out("  " + "%-12s" % "" + "".join("%9s" % c_ for c_ in kor.columns))
for r_ in kor.index:
    out("  %-12s" % r_ + "".join("%9.2f" % kor.loc[r_, c_] for c_ in kor.columns))
out()

# ---------------- Frage 5 ----------------
out("FRAGE 5 - Dollar-Grenzen am Datenende (Methode, KEINE Marktaussage); Bezugsgroessen des Vortags")
T = IDX.max()
V = T - pd.Timedelta(days=1)
rp_v = p[V] / mvrv[V]
ath_v = p[:V].max()
vol_v = vol[V]
sum1399 = p[:V].iloc[-1399:].sum()
h_mv = mvrv[(mvrv.index >= AB) & (mvrv.index <= V)].dropna().values
h_dd = (-dd / vol)[(IDX >= AB) & (IDX <= V)].dropna().values
h_200 = (p / s1400)[(IDX >= AB) & (IDX <= V)].dropna().values


def q_von(x):
    def pz(h, v):
        return (np.sum(h < v) + 1) / (len(h) + 1)
    m = x / rp_v
    d = -(min(x / ath_v, 1.0) - 1) / vol_v
    r = x / ((sum1399 + x) / 1400)
    return (pz(h_mv, m) + (1 - pz(h_dd, d)) + pz(h_200, r)) / 3


xs = np.arange(5000, 150000, 50.0)
qs = np.array([q_von(x) for x in xs])
mono = int(np.sum(np.diff(qs) < -1e-12))
out("  Datenende %s; Bezug Vortag %s: Realized Price %.0f $, Allzeithoch %.0f $, Kurs %.0f $, q am Datenende %.3f" % (
    T.date(), V.date(), rp_v, ath_v, p[T], q[T]))
out("  Monotonie-Probe q(Kurs) 5.000-150.000 $ in 50-$-Schritten: %d Verletzungen" % mono)
for stufe in (0.20, 0.10, 0.05):
    treffer = xs[qs <= stufe]
    out("  q <= %.2f bis Kurs %s" % (stufe, ("%.0f $" % treffer.max()) if len(treffer) else "nicht erreichbar"))
s550_v = p[:V].iloc[-550:].mean()
out("  Kanal (550-T-Schnitt des Vortags %.0f $): /1,5 = %.0f $ · /2 = %.0f $" % (s550_v, s550_v / 1.5, s550_v / 2))
out("  200-W-Schnitt (Vortag) %.0f $ · Mayer-Basis 200-T-Schnitt (Vortag) %.0f $ · Boden-Zielzone AZ-4 obere Kante (Monatsende) %.0f $" % (
    s1400[V], s200[V], az_ober[T]))
out("  Boden-Zielzone AZ-4 untere Kante (Monatsende) %.0f $" % az_unter[T])
out()
out("Ende. Nichts wird aus diesem Ergebnis eingestellt (§27.14: das Ergebnis aendert keine Zahl).")

with open(AUS, "w", encoding="utf-8") as f:
    f.write("\n".join(ZEILEN) + "\n")

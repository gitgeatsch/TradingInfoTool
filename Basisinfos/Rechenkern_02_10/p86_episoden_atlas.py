"""p86 Episoden-Atlas (E-306, 18.12.2026) — BESCHREIBUNG, kein Befund nach Messnorm.

Nutzer 18.12.: alle Indikatoren in der Historie von BTC und Aktien zurueckgehen, wann ein Baeren-/Bullenmarkt eingetreten ist
und warum; aktuell aehnliche Situation wie 2018?  Aussagekraft statt 100-%-Beweis.

Liest nur vorhandene Dateien (data/_ra/*.csv, data/_spot/coinmetrics.db mode=ro). Schreibt nur nach data/_ia/.
Episoden:
  BTC  nach E-278: Baerenmarkt ab -50 % vom Rekord; Tief = Minimum bis zum naechsten Rekord; Erholung +50 % vom Tief.
  Nasdaq: Baerenmarkt ab -20 % vom Hoch (gaengig, wie E-135 T3).
Indikatoren je Stichtag mit Veroeffentlichungsverzug (Monatsreihen +45 T, Wochenreihen +7 T, Tagesreihen +1 T).
"""
import os
import sqlite3
import sys

import numpy as np
import pandas as pd

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:  # noqa: BLE001
    pass

AUS = os.path.join("data", "_ia")
os.makedirs(AUS, exist_ok=True)


def fred():
    d = pd.concat([pd.read_csv(os.path.join("data", "_ra", f), parse_dates=["datum"])
                   for f in ("p73_fred.csv", "p74_fred.csv", "m7_fred.csv", "m8_fred.csv", "m9_fred.csv")])
    d = d.dropna().drop_duplicates(["reihe", "datum"], keep="last")
    return {r: g.set_index("datum").wert.sort_index() for r, g in d.groupby("reihe")}


F = fred()
IDX = pd.date_range("1971-01-01", "2026-11-30", freq="D")
MON, WOC, TAG = pd.Timedelta(days=45), pd.Timedelta(days=7), pd.Timedelta(days=1)


def tg(s, verzug):
    """auf Tagesachse, bekannt erst nach Verzug"""
    s = s.copy()
    s.index = s.index + verzug
    return s.reindex(IDX.union(s.index)).ffill().reindex(IDX)


def jj(s, verzug, tage=365):
    t = tg(s, verzug)
    return (t / t.shift(tage) - 1) * 100


# --- BTC-Kurs: CoinMetrics bis 04.10.2026, danach Coinbase (CBBTCUSD) angehaengt
c = sqlite3.connect("file:data/_spot/coinmetrics.db?mode=ro", uri=True)
cm = pd.read_sql("SELECT tag, PriceUSD, CapMVRVCur FROM tag WHERE asset='btc'", c, parse_dates=["tag"]).set_index("tag")
c.close()
btc = cm.PriceUSD.dropna()
cb = F["CBBTCUSD"]
btc = pd.concat([btc, cb[cb.index > btc.index.max()]]).sort_index()
mvrv = cm.CapMVRVCur.dropna()

# --- Indikatoren (Stand je Tag, mit Verzug)
I = pd.DataFrame(index=IDX)
I["Leitzins USA"] = tg(F["FEDFUNDS"], MON)
I["Leitzins 12M-Änderung (Pp)"] = I["Leitzins USA"] - I["Leitzins USA"].shift(365)
I["M2 USA J/J %"] = jj(F["M2SL"], MON)
I["Fed-Bilanz J/J %"] = jj(F["WALCL"], WOC)
rrp = F["RRPONTSYD"] * 1000  # Mrd -> Mio
netl = tg(F["WALCL"], WOC) - tg(F["WTREGEN"], WOC) - tg(rrp, TAG).fillna(0)
I["Netto-Liquidität 26W %"] = (netl / netl.shift(182) - 1) * 100
# G3-Bilanzen: zum laufenden Kurs und zu festem Kurs (Vorjahresmittel) -> Wechselkurseffekt
eur = tg(F["DEXUSEU"], TAG)
jpy = tg(F["DEXJPUS"], TAG)
fed_b = tg(F["WALCL"], WOC) / 1e6            # Bio USD
ezb_b = tg(F["ECBASSETSW"], WOC) / 1e6       # Bio EUR (Mio EUR -> Bio)
boj_b = tg(F["JPNASSETS"], MON) / 1e4        # 100 Mio JPY -> Bio JPY
g3_lauf = fed_b + ezb_b * eur + boj_b / jpy
eur_f = eur.rolling(365, min_periods=200).mean().shift(365)
jpy_f = jpy.rolling(365, min_periods=200).mean().shift(365)
g3_fest_jetzt = fed_b + ezb_b * eur_f + boj_b / jpy_f
g3_fest_vorj = fed_b.shift(365) + ezb_b.shift(365) * eur_f + boj_b.shift(365) / jpy_f
I["G3-Bilanzen J/J % (fester Kurs)"] = (g3_fest_jetzt / g3_fest_vorj - 1) * 100
I["G3-Bilanzen J/J % (laufender Kurs)"] = (g3_lauf / g3_lauf.shift(365) - 1) * 100
I["davon Wechselkurseffekt (Pp)"] = I["G3-Bilanzen J/J % (laufender Kurs)"] - I["G3-Bilanzen J/J % (fester Kurs)"]
I["Dollar breit J/J %"] = jj(F["DTWEXBGS"], TAG + WOC)
I["Realzins 10J (DGS10−T10YIE)"] = tg(F["DGS10"], TAG) - tg(F["T10YIE"], TAG)
I["Zinskurve 10J−3M"] = tg(F["T10Y3M"], TAG)
I["Kreditaufschlag BAA10Y"] = tg(F["BAA10Y"], TAG)
I["NFCI"] = tg(F["NFCI"], WOC)
I["VIX"] = tg(F["VIXCLS"], TAG)
I["Sahm-Regel"] = tg(F["SAHMREALTIME"], MON)
cli = tg(F["USALOLITOAASTSAM"], MON + pd.Timedelta(days=15))
I["OECD-CLI USA 6M-Änderung"] = cli - cli.shift(182)
I["Öl WTI J/J %"] = jj(F["DCOILWTICO"], TAG)
nq = tg(F["NASDAQCOM"], TAG)
I["Nasdaq über 200T"] = (nq > nq.rolling(200, min_periods=150).mean()).astype(float).where(nq.notna())
I["Nasdaq J/J %"] = (nq / nq.shift(365) - 1) * 100
I["BTC MVRV"] = tg(mvrv, TAG)
fg = pd.read_csv(os.path.join("data", "_ra", "p79_fng.csv"), parse_dates=[0])
fg = fg.set_index(fg.columns[0]).iloc[:, 0]
I["Fear & Greed"] = tg(fg, TAG)


def phasen_btc(p):
    """Rekorde, Baerenmarkt (-50 %), Tief, Erholung (+50 %), gefestigt (+100 %)"""
    p = p.dropna()
    ath = p.cummax()
    out, i, n = [], 0, len(p)
    vals, idx = p.values, p.index
    while i < n:
        # naechster Einstieg in Baerenmarkt
        dd = vals[i:] / ath.values[i:] - 1
        j = np.argmax(dd <= -0.5)
        if dd[j] > -0.5:
            break
        j += i
        top_wert = ath.values[j]
        top = p[:idx[j]].idxmax()
        # Tief bis neuer Rekord
        nach = p[idx[j]:]
        neu = nach[nach > top_wert]
        ende = neu.index[0] if len(neu) else None
        seg = p[idx[j]:ende] if ende is not None else p[idx[j]:]
        tief = seg.idxmin()
        nt = p[tief:]
        e50 = nt[nt >= p[tief] * 1.5].index
        e100 = nt[nt >= p[tief] * 2.0].index
        out.append(dict(rekord=top, rekord_kurs=round(top_wert, 2), baer_ab=idx[j], tief=tief, tief_kurs=round(p[tief], 2),
                        drawdown_pct=round((p[tief] / top_wert - 1) * 100, 1), tage_rekord_bis_tief=(tief - top).days,
                        erholung_50=e50[0] if len(e50) else None, gefestigt_100=e100[0] if len(e100) else None,
                        neuer_rekord=ende))
        if ende is None:
            break
        i = idx.get_loc(ende)
    return pd.DataFrame(out)


def phasen_aktie(p, schwelle=-0.2):
    p = p.dropna()
    out, start = [], p.index[0]
    while True:
        q = p[start:]
        ath = q.cummax()
        dd = q / ath - 1
        hit = dd[dd <= schwelle]
        if hit.empty:
            break
        ab = hit.index[0]
        top = q[:ab].idxmax()
        top_wert = q[top]
        nach = q[ab:]
        neu = nach[nach > top_wert]
        ende = neu.index[0] if len(neu) else None
        seg = q[ab:ende] if ende is not None else q[ab:]
        tief = seg.idxmin()
        out.append(dict(hoch=top, baer_ab=ab, tief=tief, drawdown_pct=round((q[tief] / top_wert - 1) * 100, 1),
                        tage_hoch_bis_tief=(tief - top).days, neues_hoch=ende))
        if ende is None:
            break
        start = ende
    return pd.DataFrame(out)


B = phasen_btc(btc)
N = phasen_aktie(F["NASDAQCOM"])
B.to_csv(os.path.join(AUS, "p86_btc_phasen.csv"), index=False)
N.to_csv(os.path.join(AUS, "p86_nasdaq_baeren.csv"), index=False)

KOLS = list(I.columns)


def stand(t):
    t = pd.Timestamp(t)
    if t > IDX[-1]:
        t = IDX[-1]
    return I.loc[t]


zeilen = []
for _, r in B.iterrows():
    for name, t in (("Rekord", r.rekord), ("Bär ab −50 %", r.baer_ab), ("Tief", r.tief), ("Erholung +50 %", r.erholung_50)):
        if t is None or pd.isna(t):
            continue
        s = stand(t)
        zeilen.append(dict(markt="BTC", episode=str(pd.Timestamp(r.rekord).date()), punkt=name, datum=str(pd.Timestamp(t).date()), **s.round(2).to_dict()))
for _, r in N.iterrows():
    if pd.Timestamp(r.hoch) < pd.Timestamp("1990-01-01"):
        pass
    for name, t in (("Hoch", r.hoch), ("Bär ab −20 %", r.baer_ab), ("Tief", r.tief)):
        s = stand(t)
        zeilen.append(dict(markt="Nasdaq", episode=str(pd.Timestamp(r.hoch).date()), punkt=name, datum=str(pd.Timestamp(t).date()), **s.round(2).to_dict()))
Z = pd.DataFrame(zeilen)
Z.to_csv(os.path.join(AUS, "p86_stand_je_punkt.csv"), index=False)

# --- Heute gegen die BTC-Zyklen: gleicher Abstand nach dem Rekord
heute = btc.index.max()
letzter_rekord = btc[:heute].idxmax()
tage_nach = (heute - letzter_rekord).days
dd_heute = btc[heute] / btc[letzter_rekord] - 1
analog = []
for _, r in B.iterrows():
    t = pd.Timestamp(r.rekord) + pd.Timedelta(days=tage_nach)
    if t >= heute or btc[:t].iloc[-1] / r.rekord_kurs - 1 > -0.2:
        continue  # Selbstzeile und Nicht-Baeren (Gegenpruefung 18.12.) ausfiltern
    analog.append(dict(zyklus=str(pd.Timestamp(r.rekord).date()), stichtag=str(t.date()),
                       drawdown_pct=round((btc[:t].iloc[-1] / r.rekord_kurs - 1) * 100, 1)))
A = pd.DataFrame(analog)

# Aehnlichkeit: z-Werte je Indikator ueber 2010-2026, Abstand ueber die gemeinsam vorhandenen Indikatoren
VERGL = ["Leitzins 12M-Änderung (Pp)", "M2 USA J/J %", "Fed-Bilanz J/J %", "Netto-Liquidität 26W %",
         "G3-Bilanzen J/J % (fester Kurs)", "Dollar breit J/J %", "Realzins 10J (DGS10−T10YIE)", "Zinskurve 10J−3M",
         "Kreditaufschlag BAA10Y", "NFCI", "VIX", "Sahm-Regel", "OECD-CLI USA 6M-Änderung", "Öl WTI J/J %", "Nasdaq J/J %", "BTC MVRV"]
ref = I.loc["2010-07-01":, VERGL]
mu, sd = ref.mean(), ref.std()
zh = (stand(heute)[VERGL] - mu) / sd
abst = []
for _, a in A.iterrows():
    za = (stand(a.stichtag)[VERGL] - mu) / sd
    m = zh.notna() & za.notna()
    abst.append(round(float(np.sqrt(((zh[m] - za[m]) ** 2).mean())), 2))
A["abstand_z"] = abst
A.to_csv(os.path.join(AUS, "p86_analoga.csv"), index=False)

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 40)
print("BTC-Phasen (E-278):")
print(B.to_string())
print("\nNasdaq-Baerenmaerkte (-20 %):")
print(N.to_string())
print(f"\nHEUTE {heute.date()}: letzter Rekord {letzter_rekord.date()} ({btc[letzter_rekord]:.0f}), {tage_nach} T danach, Abstand {dd_heute*100:.1f} %")
print(A.to_string())
print("\nStand heute gegen Analoga (Werte):")
cols = {"heute": stand(heute)[VERGL]}
for _, a in A.iterrows():
    cols[a.zyklus[:4]] = stand(a.stichtag)[VERGL]
print(pd.DataFrame(cols).round(2).to_string())

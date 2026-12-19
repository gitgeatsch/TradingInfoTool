"""p87d (19.12.2026) — BESCHREIBUNG an bekannten Zyklen, keine Messung, kein Urteil "trägt" (E-216, E-63). Nutzer 19.12.: in einem Bereich langsam bis zum
Boden kaufen, um zwei Risiken zu senken: zu früh alles investiert / zu wenig investiert, wenn der Boden schon drin ist.
Fassung 2 nach Gegenprüfung: Start, sobald q verfügbar ist (Fassung 1 begann am 01.06.2014 und blendete den Fehlstart vom Mai 2014 aus); Kauf zum
Schlusskurs des FOLGETAGS. Je Zonen-Episode (E-246: Beginn q <= 0,20, Ende q > 0,50) ein Topf = 100 % frisches Geld. Wege:
  H  heute (E-234/E-275): je 1/3 an jeder Kapitulation (E-230; neue nach > 30 T) · S  nur Stufen: je 1/3 bei q <= 0,20 / 0,10 / 0,05
  B  je 1/6 an den drei Stufen, je 1/6 an bis zu drei Kapitulationen · A  wie B, ganzer Rest bei +50 % über dem tiefsten Kurs seit Zoneneintritt
  D  wie B, halber Rest bei +50 %, der übrige Rest bei +100 % ("Erholung"/"gefestigt", Schwellen aus E-278, hier aber ab Zoneneintritt gemessen)
  W* Fassung 3, Nutzer 19.12. (weicher Übergang; Rückgänge werden kleiner; Kapitulation nur mit hohem Umsatz): an jeder der drei Stufen ein fester Teil
     (W1 1/10, W2 1/6, W3 1/4) · an jeder Kapitulation mit hohem Umsatz (Rang >= 90 % nach §27.14) die Hälfte des dann freien Gelds · Übergang: 1/3 des freien
     Gelds nach 1/4 des Wegs vom Tief (seit Zoneneintritt) zum alten Rekord, 1/2 des freien nach 1/2 des Wegs (logarithmisch, schrumpft mit dem Rückgang),
     der letzte Teil erst, wenn die Zone verlassen ist (q > 0,50, E-246). Nicht prüfbarer Umsatz (2015, Nullgebühr 2022-11) zählt NICHT; V2 = W2, zählt ihn.
     Mischformen 60 % (Nutzer 19.12. "Mischvariante von 50 und 70"): M1 gleich 20/20/20 · M2 steigend 15/20/25 · M3 fallend 25/20/15 (übrige Regeln wie W).
     Verworfen nach Blick (offen benannt): drei reine Kursmarken 1/4, 1/3, 1/2 - kauften 2014 und 04-05/2026 alles vor dem Tief.
Der Übergang wird bis 1.200 Tage nach Beginn gesucht, auch nach Ende der Zone. Dies ist mindestens der neunte Blick auf dieselben Zyklen (E-63).
Aufruf vom Projektordner: python -X utf8 Basisinfos/Rechenkern_02_10/p87d_staffel_nachzeichnung.py"""
import os
import sqlite3

import numpy as np
import pandas as pd

c = sqlite3.connect("file:data/_spot/coinmetrics.db?mode=ro", uri=True)
cm = pd.read_sql("SELECT tag, PriceUSD AS kurs, CapMVRVCur AS mvrv FROM tag WHERE asset='btc' ORDER BY tag", c, parse_dates=["tag"]).set_index("tag")
c.close()
p, mvrv = cm["kurs"].asfreq("D").ffill(), cm["mvrv"].asfreq("D").ffill()


def pct(x):
    return x[x.index >= "2013-01-01"].expanding(min_periods=365).rank(pct=True).reindex(p.index)


lr = np.log(p).diff()
vol = lr.rolling(365, min_periods=300).std() * np.sqrt(365)
teile = [pct(mvrv), 1 - pct(-(p / p.cummax() - 1) / vol), pct(p / p.rolling(1400, min_periods=1400).mean())]
n = sum(t.notna().astype(int) for t in teile)
q = (sum(t.fillna(0) for t in teile) / n).where(n >= 2)
sig = lr.rolling(365, min_periods=300).std().shift(1)
sturz = (lr / sig <= -3) | (np.log(p / p.shift(7)) / (sig * np.sqrt(7)) <= -3)
best = sturz & (q.shift(1) <= 0.20)

c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
b = pd.read_sql("SELECT date, close, volume FROM price_history_ohlc WHERE symbol='BTC' AND assetklasse='krypto' AND currency='USD' ORDER BY date", c, parse_dates=["date"]).set_index("date")
c.close()
um = (b.volume * b.close).asfreq("D")
um[(um.index >= "2022-07-01") & (um.index <= "2023-03-31")] = np.nan
um = um / um.rolling(365, min_periods=180).median()
umr = um.expanding(min_periods=365).rank(pct=True).reindex(p.index)
rek = p.cummax()

epi, start = [], None
for t in q.index[q.notna()]:
    if start is None and q[t] <= 0.20:
        start = t
    elif start is not None and q[t] > 0.50:
        epi.append((start, t, True))
        start = None
if start is not None:
    epi.append((start, q.index[-1], False))
TAG = pd.Timedelta(days=1)
MISCH = {"M1": {0.20: 0.20, 0.10: 0.20, 0.05: 0.20}, "M2": {0.20: 0.15, 0.10: 0.20, 0.05: 0.25}, "M3": {0.20: 0.25, 0.10: 0.20, 0.05: 0.15}}
print("q ab %s, Datenende %s: q = %.2f" % (q.first_valid_index().date(), q.index[-1].date(), q.iloc[-1]))


def weg(w, a, e):
    """Liste (Kauftag, Anteil, Anlass)."""
    kauf, rest, erreicht, kap, letzt, tief, halb = [], 1.0, set(), 0, None, p[a], False
    for t in p[a:a + pd.Timedelta(days=1200)].index:
        if t + TAG > p.index[-1] or rest < 1e-9:
            break
        tief = min(tief, p[t])
        anl = []
        if t <= e:
            for g in (0.20, 0.10, 0.05):
                if q[t] <= g and g not in erreicht:
                    erreicht.add(g)
                    if w != "H":
                        anl.append((MISCH[w][g] if w in MISCH else {"S": 1 / 3, "W1": 0.1, "W3": 0.25}.get(w, 1 / 6), "Stufe %.2f" % g))
            if best[t] and not (w[0] in "WVM" and (umr[t] < 0.90 or (w[0] in "WM" and np.isnan(umr[t])))):
                if (letzt is None or (t - letzt).days > 30) and kap < 3:
                    kap += 1
                    if w != "S":
                        anl.append((1 / 3 if w == "H" else (rest - sum(g for g, _ in anl)) / 2 if w[0] in "WVM" else 1 / 6, "Kapitulation"))
                letzt = t
        if w == "A" and p[t] >= 1.5 * tief:
            anl = [(rest, "Übergang")]
        if w == "D" and p[t] >= 1.5 * tief and not halb:
            halb = True
            anl.append((rest / 2, "Erholung"))
        if w == "D" and p[t] >= 2 * tief:
            anl = [(rest, "gefestigt")]
        if w[0] in "WVM" and p[t] > tief:
            x = np.log(p[t] / tief) / np.log(rek[t] / tief)
            for m, teil in ((1 / 4, 1 / 3), (1 / 2, 1 / 2)):
                if x >= m and m not in erreicht:
                    erreicht.add(m)
                    anl.append(((rest - sum(g for g, _ in anl)) * teil, "Weg %.2f" % m))
            if q[t] > 0.50:
                anl = [(rest, "Zone verlassen")]
        for g, n_ in anl:
            g = min(g, rest)
            if g > 0:
                kauf.append((t + TAG, g, n_))
                rest -= g
    return kauf


for a, e, zu in epi:
    tief = p[a:e].idxmin()
    h = p[tief:].index[p[tief:] >= 1.5 * p[tief]]
    erholt = h[0] if len(h) else None
    ende = min(tief + pd.Timedelta(days=730), p.index[-1])
    print("\nEpisode %s bis %s%s · Tief %s bei %.0f $ · +50 %% vom Tief %s" % (a.date(), e.date(), "" if zu else " (läuft, vorläufig)", tief.date(), p[tief], erholt.date() if erholt is not None else "–"))
    for w in ("H", "S", "B", "A", "D", "W1", "W2", "W3", "M1", "M2", "M3", "V2"):
        K = weg(w, a, e)
        bis = [x for x in K if x[0] <= tief]
        inv = sum(x[1] for x in bis)
        al = sum(x[1] for x in K)
        st = sum(g * p[tief] / p[t] for t, g, _ in bis) / inv - 1 if bis else np.nan
        mi = al / sum(g / p[t] for t, g, _ in K) / p[tief] - 1 if K else np.nan
        wert = sum(g * p[ende] / p[t] for t, g, _ in K if t <= ende) + 1 - sum(g for t, g, _ in K if t <= ende)
        ie = "%3.0f %%" % (100 * sum(g for t, g, _ in K if t <= erholt + TAG)) if erholt is not None else "  –"
        print("  %-2s am Tief %3.0f %% (Stand %s) · nach +50 %% %s · insgesamt %3.0f %%, Ø %s über Tief · Topf nach 24 Mon. %.2f" % (
            w, 100 * inv, "%+4.0f %%" % (100 * st) if bis else "   –", ie, 100 * al, "%+4.0f %%" % (100 * mi) if K else "–", wert))
        if w in ("A", "D", "W2", "M1", "V2"):
            for t, g, n_ in K:
                f = p[t:t + pd.Timedelta(days=365)]
                if n_ in ("Übergang", "Erholung", "gefestigt") or n_[:3] in ("Weg", "Zon") or (w[0] in "WVM" and n_ == "Kapitulation"):
                    print("       %s %s: %.0f %% zu %.0f $, danach tiefstens %+.0f %% in 12 Monaten" % (t.date(), n_, 100 * g, p[t], 100 * (f.min() / p[t] - 1)))
    r = rek[tief]
    print("  Marken des weichen Übergangs (Rekord %.0f $, Rückgang %.0f %%): %s" % (r, 100 * (1 - p[tief] / r), " · ".join("%.0f $ (%+.0f %%)" % (p[tief] * (r / p[tief]) ** m, 100 * ((r / p[tief]) ** m - 1)) for m in (1 / 4, 1 / 2))))

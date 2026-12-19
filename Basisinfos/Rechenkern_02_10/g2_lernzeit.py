"""g2 Konzeptpruefung - Q: aus welchem Zeitraum lernen? Vorab: Vorabfestlegung_Konzeptpruefung_19_12.md"""
import numpy as np, pandas as pd
from g2_basis import *
KL = {"Aktien": ["Aktien USA gesamt", "Nasdaq", "Aktien Japan", "Aktien Industrielaender ohne USA", "Aktien Schwellenlaender", "Halbleiter/KI"], "Rohstoffe": ["Oel WTI", "Gold", "Silber", "Kupfer", "Rohstoffe breit"], "Anleihen/Dollar": ["Staatsanleihen USA 10J", "Dollar breit", "Hochzinsanleihen"], "Krypto": ["Bitcoin", "Ethereum", "Altcoins (Schnitt)"]}
us = np.log(Z["Aktien USA gesamt"]); wo = (us - us.shift(5)).clip(upper=0); D = {}
for kl, ns in KL.items():
    for n in ns:
        p = Z[n]; l = np.log(p.where(p > 0)).dropna(); r = l.diff(); f = 365 if kl == "Krypto" else 252; h = round(21 * f / 252); sd = lambda k: np.log(r.rolling(round(k * f / 252)).std() * np.sqrt(f) + 1e-4); sf = r.rolling(round(63 * f / 252)).std()
        d = pd.DataFrame({"s5": sd(5), "s21": sd(21), "s63": sd(63), "ak": (wo.reindex(l.index, method="ffill") / .02), "yv": np.log(r.rolling(h).std().shift(-h) * np.sqrt(f) + 1e-4), "yr": (l.shift(-h) - l) / (sf * np.sqrt(h))}, index=l.index)
        for k in (21, 63, 126, 252): d[f"t{k}"] = np.sign(l - l.shift(round(k * f / 252)))
        D[n] = d.replace([np.inf, -np.inf], np.nan).dropna(subset=["s63", "t252"]).iloc[::5].assign(kl=kl, h=pd.Timedelta(days=32)); D[n]["ak"] = D[n].ak.fillna(0)
XV, XR = ["s5", "s21", "s63", "ak"], ["t21", "t63", "t126", "t252"]
def lauf(ziel, XS, lern, art):
    """Jaehrlich neu: Regression gemeinsam ueber die Lernmaerkte."""
    A = pd.concat([D[n].assign(n=n) for n in lern]).dropna(subset=[ziel]); o = []
    for j in range(1990, 2027):
        st = pd.Timestamp(f"{j}-01-01"); tr = A[A.index < st - pd.Timedelta(days=35)]; alt = (st - tr.index).days / 365.25
        if art in (3, 8): m = alt <= art; tr, g = tr[m], np.ones(m.sum())
        elif art == "halb": g = .5 ** (np.asarray(alt) / 5)
        else: g = np.ones(len(tr))
        if len(tr) < 150: continue
        X = np.column_stack([np.ones(len(tr)), tr[XS]]); w = np.sqrt(g)[:, None]; be = np.linalg.lstsq(X * w, tr[ziel].to_numpy() * w[:, 0], rcond=None)[0]; o.append((j, be))
    return dict(o)
def guete(ziel, XS, be, test, ab, bis=2027):
    f, y, n0 = [], [], []
    for n in test:
        d = D[n].dropna(subset=[ziel])
        for j, b in be.items():
            if ab <= j < bis: q = d[d.index.year == j]; f.append(b[0] + q[XS].to_numpy() @ b[1:]); y.append(q[ziel].to_numpy()); n0.append(q.s21.to_numpy())
    f, y, n0 = map(np.concatenate, (f, y, n0))
    if len(y) < 100: return "   –   "
    return f"{np.sqrt(np.mean((f-y)**2)):.3f}/{np.sqrt(np.mean((n0-y)**2)):.3f}" if ziel == "yv" else f"{np.corrcoef(f,y)[0,1]:+.3f}"
for ziel, XS, nm in (("yv", XV, "Schwankung naechster Monat: mittlerer Fehler (log) Modell / einfach letzte 21 Tage"), ("yr", XR, "Ertrag naechster Monat aus Trend: Korrelation Vorhersage-Ergebnis")):
    print("==", nm)
    for kl, ns in KL.items():
        for art in (3, 8, "alles", "halb"): be = lauf(ziel, XS, ns, art); print(f"  {kl:16s} Lernzeit {str(art):6s} | ab 1990 {guete(ziel,XS,be,ns,1990)} | 2008-14 {guete(ziel,XS,be,ns,2008,2015)} | 2015-19 {guete(ziel,XS,be,ns,2015,2020)} | 2020-22 {guete(ziel,XS,be,ns,2020,2023)} | 2023-26 {guete(ziel,XS,be,ns,2023)}")
        al = [n for v in KL.values() for n in v]; be = lauf(ziel, XS, al, "halb"); print(f"  {kl:16s} alle Klassen gemeinsam, halb | ab 1990 {guete(ziel,XS,be,ns,1990)} | 2008-14 {guete(ziel,XS,be,ns,2008,2015)} | 2015-19 {guete(ziel,XS,be,ns,2015,2020)} | 2020-22 {guete(ziel,XS,be,ns,2020,2023)} | 2023-26 {guete(ziel,XS,be,ns,2023)}")
us26 = D["Aktien USA gesamt"].dropna(subset=["yv"]); print("== US-Aktien: lohnt 1926?")
for a, t0 in (("ab 1926", "1926"), ("ab 1950", "1950"), ("ab 1980", "1980"), ("ab 2000", "2000")):
    for ziel, XS in (("yv", XV), ("yr", XR)):
        f, y = [], []
        for j in range(2008, 2027):
            tr = D["Aktien USA gesamt"].dropna(subset=[ziel]); tr = tr[(tr.index >= t0) & (tr.index < pd.Timestamp(f"{j}-01-01") - pd.Timedelta(days=35))]; b = np.linalg.lstsq(np.column_stack([np.ones(len(tr)), tr[XS]]), tr[ziel], rcond=None)[0]; q = D["Aktien USA gesamt"].dropna(subset=[ziel]); q = q[q.index.year == j]; f.append(b[0] + q[XS].to_numpy() @ b[1:]); y.append(q[ziel].to_numpy())
        f, y = np.concatenate(f), np.concatenate(y); print(f"  gelernt {a}, geprueft 2008-26: " + (f"Schwankung Fehler {np.sqrt(np.mean((f-y)**2)):.3f}" if ziel == "yv" else f"Ertrag Korrelation {np.corrcoef(f,y)[0,1]:+.3f}"))

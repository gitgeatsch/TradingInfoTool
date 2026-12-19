"""g2 Konzeptpruefung - W: Wirkungsketten mit Grund und Vorzeichen. Vorab: Vorabfestlegung_Konzeptpruefung_19_12.md"""
import numpy as np, pandas as pd
from g2_basis import *
rg = np.random.default_rng(3); ME = lambda x: x.resample("ME").last()[:ENDE]
def ml(n): return np.log(ME(Z[n]))
def g(n, art="d"): x = ME(IND[n]); return np.log(x) if ART[n] == "wachstum" else x
mv = IND["Bewertung MVRV Bitcoin"]
# Ursache, Wirkung, erwartetes Vorzeichen, Grund; Form: "a" Aenderung 3 Monate, "n" Stand
K = [("Kurs Nasdaq", "Bitcoin", 1, "a", "gleicher Risikoappetit"), ("Dollar breit", "Bitcoin", -1, "a", "knapper Dollar bremst"), ("Realzins 10J", "Bitcoin", -1, "a", "Zins macht zinslose Anlagen unattraktiv"),
     ("Netto-Liquiditaet USA", "Bitcoin", 1, "a", "mehr Geld sucht Anlage"), ("Geldmenge M2 USA", "Bitcoin", 1, "a", "mehr Geld"), ("VIX", "Bitcoin", -1, "a", "Stress zwingt zum Verkauf"), ("Stablecoin-Menge USD", "Bitcoin", 1, "a", "Kaufkraft im Markt"),
     ("Dollar/Yen", "Bitcoin", 1, "a", "steigender Yen loest Kredite auf"), ("Bewertung MVRV Bitcoin", "Bitcoin", -1, "n", "teuer = Gewinnmitnahme"), ("Funding BTC", "Bitcoin", -1, "n", "ueberhebelte Kaeufer"), ("Fear & Greed", "Bitcoin", -1, "n", "Uebertreibung"),
     ("Kurs Bitcoin", "Ethereum", 1, "a", "Leitwert"), ("Kurs Bitcoin", "Altcoins (Schnitt)", 1, "a", "Leitwert"), ("Altcoins zu Bitcoin", "Altcoins (Schnitt)", 1, "a", "Geld wandert in Altcoins"),
     ("Realzins 10J", "Gold", -1, "a", "Zinsverzicht"), ("Dollar breit", "Gold", -1, "a", "Preis in Dollar"), ("Zins USA 10J", "Nasdaq", -1, "a", "Abzinsung"), ("Kreditaufschlag BAA", "Aktien USA gesamt", -1, "a", "Kreditstress"),
     ("Zinskurve 10J-3M", "Aktien USA gesamt", 1, "n", "flache Kurve vor Abschwung"), ("Netto-Liquiditaet USA", "Nasdaq", 1, "a", "mehr Geld"), ("Dollar breit", "Aktien Schwellenlaender", -1, "a", "Dollarschulden"),
     ("Kupferpreis", "Aktien Schwellenlaender", 1, "a", "Weltkonjunktur"), ("Dollar breit", "Kupfer", -1, "a", "Preis in Dollar"), ("Kurs Halbleiter/KI", "Nasdaq", 1, "a", "Branche fuehrt"), ("Kreditaufschlag BAA", "Hochzinsanleihen", -1, "a", "gleicher Kredit")]
EP = [("1990", "2007"), ("2008", "2019"), ("2020", "2022"), ("2023", "2026")]
def vsc(x):                                                   # Vorzeichen-/Blocknullwelt: 6-Monats-Bloecke umordnen, auf lokale Schwankung normiert
    sd = x.rolling(12, min_periods=6).std().bfill(); z = (x / sd).to_numpy(); n = len(z); b = np.arange(n) // 6; o = z[np.argsort(rg.random(b.max() + 1)[b] * 1e6 + np.arange(n) * 1e-3)]; return o * sd.to_numpy()
co = lambda a, b: np.corrcoef(a, b)[0, 1]
R = []
for u, w, vz, form, grund in K:
    y = ml(w).diff(); x = g(u).reindex(y.index); d1 = x.diff(); f = x.diff(3) if form == "a" else x; D = pd.DataFrame(dict(y=y, d1=d1, f=f, y1=y.shift(-1), y3=y.rolling(3).sum().shift(-3), i=np.arange(len(y)))).dropna(subset=["y", "f"]); z = {}
    for nm, a, b in (("gleich", "d1", "y"), ("1M", "f", "y1"), ("3M", "f", "y3")):
        q = D[[a, b]].dropna(); rk = q.rank(); k = co(rk[a], rk[b]) * vz; yy = D.y.dropna(); nu = []
        for _ in range(500):
            s = pd.Series(vsc(yy), yy.index); t = s if b == "y" else s.shift(-1) if b == "y1" else s.rolling(3).sum().shift(-3); j = pd.DataFrame(dict(a=D[a], b=t)).dropna().rank(); nu.append(co(j.a, j.b) * vz)
        e = [(co(h[a].rank(), h[b].rank()) * vz if len(h) >= 18 else np.nan) for s, t in EP for h in [q[s:t]]]; z[nm] = (k, np.mean(np.array(nu) >= k), e, len(q))
    R.append((u, w, vz, grund, z)); f3 = lambda t: f"{t[0]:+.2f} (p {t[1]:.3f}) " + "/".join("  . " if np.isnan(v) else f"{v:+.2f}" for v in t[2])
    print(f"{u:24s}->{w:24s} erwartet {'+' if vz>0 else '-'} | gleichzeitig {f3(z['gleich'])} | Folgemonat {f3(z['1M'])} | 3 Monate {f3(z['3M'])} | n{z['1M'][3]} {grund}")
print("(Werte so gedreht, dass + = wie erwartet; Epochen 1990-2007/2008-19/2020-22/2023-26)")
for nm in ("gleich", "1M", "3M"): p_ = np.array([r[4][nm][1] for r in R]); al = [np.all(np.array([v for v in r[4][nm][2] if np.isfinite(v)]) > 0) for r in R]; print(f"{nm}: p<0,05 bei {np.sum(p_<.05)} von {len(R)} (Zufall 1,25); in allen Epochen richtig {sum(al)}; beides: {[r[0]+'->'+r[1] for r, a, q in zip(R, al, p_) if a and q < .05]}; kleinstes p mal {len(R)}: {p_.min()*len(R):.2f}")
print("\n== Bitcoin je Marktlage: Ertrag im Folgemonat (Lage am Monatsende)"); b = ml("Bitcoin"); y = b.diff().shift(-1); tb = ME(trend(Z["Bitcoin"].asfreq("D").ffill())); tn = ME(trend(Z["Nasdaq"], (21, 63, 126, 252))); li = ME(IND["Netto-Liquiditaet USA"]); lq = np.log(li).diff(3) > 0; vx = ME(IND["VIX"]); dd = ME(Z["Bitcoin"] / Z["Bitcoin"].cummax() - 1)
S = pd.DataFrame(dict(y=np.expm1(y), b=tb, n=tn, l=lq, v=vx, dd=dd))["2012":].dropna(subset=["y"])
def zl(n, m):
    q = S[m]; print(f"   {n:52s} n{len(q):4d} Mittel {q.y.mean()*100:+6.1f}% typisch {q.y.median()*100:+5.1f}% im Plus {(q.y>0).mean():.0%} schlechteste 10% {q.y.quantile(.1)*100:.0f}% | ab 2020: n{len(q['2020':])} {q['2020':].y.mean()*100:+.1f}% im Plus {(q['2020':].y>0).mean():.0%} | ab 2023: n{len(q['2023':])} {q['2023':].y.mean()*100:+.1f}%")
zl("alle Monate", S.y.notna())
for a, m in (("Bitcoin-Trend auf (3-4 von 4)", S.b >= .75), ("Bitcoin-Trend gemischt (2)", S.b == .5), ("Bitcoin-Trend ab (0-1)", S.b <= .25)):
    zl(a, m); zl("   + Aktientrend auf", m & (S.n >= .75)); zl("   + Aktientrend nicht auf", m & (S.n < .75)); zl("   + Liquiditaet steigt", m & S.l); zl("   + Liquiditaet faellt", m & ~S.l)
zl("Nahe Rekord (Rueckgang < 10 %)", S.dd > -.1); zl("Rueckgang 10-30 %", (S.dd <= -.1) & (S.dd > -.3)); zl("Rueckgang 30-50 %", (S.dd <= -.3) & (S.dd > -.5)); zl("Rueckgang ueber 50 %", S.dd <= -.5)
print("== Gleichlauf Bitcoin mit Nasdaq, Wochen, in fallenden und steigenden Aktienwochen"); w = pd.DataFrame({k: np.log(Z[v]).resample("W").last().diff() for k, v in dict(b="Bitcoin", e="Ethereum", a="Altcoins (Schnitt)", n="Nasdaq", g="Gold").items()})
for s, t in (("2012", "2016"), ("2017", "2019"), ("2020", "2022"), ("2023", "2024"), ("2025", "2026")):
    q = w[s:t]; be = lambda k, m: q[m][k].cov(q[m].n) / q[m].n.var(); st = q.n < q.n.quantile(.1); print(f"   {s}-{t}: Korrelation mit Nasdaq {q.b.corr(q.n):+.2f}, mit Gold {q.b.corr(q.g):+.2f} | Beta in Minuswochen {be('b',q.n<0):+.2f}, in Pluswochen {be('b',q.n>0):+.2f} | schlechteste 10% Aktienwochen: Nasdaq {q.n[st].mean()*100:+.1f}%, Bitcoin {q.b[st].mean()*100:+.1f}%" + (f", Altcoins {q.a[st].mean()*100:+.1f}%" if q.a.notna().sum() > 60 else ""))
print("== Altcoins und Ethereum je Bitcoin-Lage, Folgemonat"); ya, ye = [np.expm1(ml(n).diff().shift(-1)) for n in ("Altcoins (Schnitt)", "Ethereum")]; yb = np.expm1(y)
for a, m in (("Bitcoin-Trend auf", tb >= .75), ("gemischt", tb == .5), ("ab", tb <= .25)):
    print(f"   {a:20s}" + " | ".join(f"{n} n{int((m&x.notna()).sum())} Mittel {x[m].mean()*100:+.1f}% typ {x[m].median()*100:+.1f}% gegen Bitcoin {(x-yb)[m].mean()*100:+.1f}%" for n, x in (("Altcoins", ya), ("Ethereum", ye))))

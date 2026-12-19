"""g3 Ereignis und Reaktion. Vorab: Vorabfestlegung_Ereignis_Reaktion_19_12.md"""
import os, sqlite3, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from g2_basis import Z, ENDE, trend, _n
F = _n["F"]; rg = np.random.default_rng(21); BD = pd.bdate_range("1962-01-01", ENDE)
FED = """2012: 01-25 03-13 04-25 06-20 08-01 09-13 10-24 12-12; 2013: 01-30 03-20 05-01 06-19 07-31 09-18 10-30 12-18; 2014: 01-29 03-19 04-30 06-18 07-30 09-17 10-29 12-17; 2015: 01-28 03-18 04-29 06-17 07-29 09-17 10-28 12-16; 2016: 01-27 03-16 04-27 06-15 07-27 09-21 11-02 12-14; 2017: 02-01 03-15 05-03 06-14 07-26 09-20 11-01 12-13; 2018: 01-31 03-21 05-02 06-13 08-01 09-26 11-08 12-19; 2019: 01-30 03-20 05-01 06-19 07-31 09-18 10-30 12-11; 2020: 01-29 03-03 03-16 04-29 06-10 07-29 09-16 11-05 12-16; 2021: 01-27 03-17 04-28 06-16 07-28 09-22 11-03 12-15; 2022: 01-26 03-16 05-04 06-15 07-27 09-21 11-02 12-14; 2023: 02-01 03-22 05-03 06-14 07-26 09-20 11-01 12-13; 2024: 01-31 03-20 05-01 06-12 07-31 09-18 11-07 12-18; 2025: 01-29 03-19 05-07 06-18 07-30 09-17 10-29 12-10; 2026: 01-28 03-18 04-29 06-17 07-29 09-16 10-28"""   # 15.03.2020 war Sonntag -> erster Handelstag 16.03.
FED = pd.DatetimeIndex([f"{j.strip()}-{d}" for t in FED.split(";") for j, ds in [t.split(":")] for d in ds.split()])
SCHRITT = {**{d: .25 for d in "2015-12-16 2016-12-14 2017-03-15 2017-06-14 2017-12-13 2018-03-21 2018-06-13 2018-09-26 2018-12-19 2022-03-16 2023-02-01 2023-03-22 2023-05-03 2023-07-26 2026-09-16".split()}, **{d: .5 for d in ("2022-05-04", "2022-12-14")}, **{d: .75 for d in "2022-06-15 2022-07-27 2022-09-21 2022-11-02".split()},
           **{d: -.25 for d in "2019-07-31 2019-09-18 2019-10-30 2024-11-07 2024-12-18 2025-09-17 2025-10-29 2025-12-10".split()}, "2020-03-03": -.5, "2024-09-18": -.5, "2020-03-16": -1.}   # federalreserve.gov openmarket.htm, dort je Folgetag
def bt(s): return s[~s.index.duplicated()].reindex(s.index.union(BD)).ffill(limit=7).reindex(BD)
MK = {n: bt(Z[n]) for n in ("Bitcoin", "Ethereum", "Altcoins (Schnitt)", "Nasdaq", "Aktien USA gesamt", "Aktien Schwellenlaender", "Halbleiter/KI", "Gold", "Kupfer", "Oel WTI", "Staatsanleihen USA 10J")}
R = pd.DataFrame({n: np.log(p.where(p > 0)).diff() for n, p in MK.items()}); SD = R.rolling(60, min_periods=40).std().shift(1); L = R.cumsum()
def vor(h, s=1): return L.shift(-s - h) - L.shift(-s)                     # ab Schluss Tag s
def dz(x, log=False): d = (np.log(x) if log else x).diff(); d = d.where(d.abs() > 0) if False else d; return d / d.rolling(60, min_periods=40).std().shift(1)
f = lambda k: bt(F[k]); z2 = dz(f("DGS2")); zus = R["Aktien USA gesamt"] / SD["Aktien USA gesamt"]; stu = f("DFEDTARU").combine_first(f("DFEDTAR"))
def ab(flag, k=5):
    o, lz = [], -999
    for i in np.where(np.asarray(flag, bool))[0]:
        if i - lz >= k: o.append(i)
        lz = i if i - lz >= k else lz
    return np.array(o, int)
def zeile(i, n, s=1):
    t = []
    for h in (5, 20, 60):
        x = vor(h, s)[n]; g = x.dropna(); a = x.iloc[i].dropna(); a = a[a.index >= g.index[0]]; b = g[g.index >= a.index[0]] if len(a) else g; t.append(f"{h}T {np.expm1(a.mean())*100:+.1f}% ({(a>0).sum()}/{len(a)}, sonst {(b>0).mean():.0%})")
    return " | ".join(t)
if __name__ == "__main__":
    print("== E1 Fed-Entscheide", len(FED)); i = BD.get_indexer(FED); assert (i >= 0).all()
    akt = np.array([SCHRITT.get(str(d.date()), 0.) for d in FED]); assert sum(x != 0 for x in akt) == len(SCHRITT); su = z2.to_numpy()[i]; print("   Schritte:", {a: int((np.round(akt, 2) == a).sum()) for a in np.unique(np.round(akt, 2))}, "| Ueberraschung straffer/erwartet/lockerer", (su >= .5).sum(), (np.abs(su) < .5).sum(), (su <= -.5).sum())
    for nm, m in (("Erhoehung", akt > 0), ("Pause", akt == 0), ("Senkung", akt < 0), ("Ueberraschung straffer", su >= .5), ("wie erwartet", np.abs(su) < .5), ("Ueberraschung lockerer", su <= -.5), ("Erhoehung + straffer", (akt > 0) & (su >= .5)), ("Erhoehung + lockerer", (akt > 0) & (su <= -.5)), ("Pause + straffer", (akt == 0) & (su >= .5)), ("Pause + lockerer", (akt == 0) & (su <= -.5)), ("Senkung + straffer", (akt < 0) & (su >= .5)), ("Senkung + lockerer", (akt < 0) & (su <= -.5))):
        print(f"  {nm:24s} n{m.sum()}")
        for n in ("Bitcoin", "Ethereum", "Nasdaq", "Gold"):
            d0 = R[n].iloc[i[m]].dropna(); d1 = R[n].shift(-1).iloc[i[m]].dropna(); print(f"      {n:10s} Tag {d0.mean()*100:+.1f}% ({(d0>0).sum()}/{len(d0)}) Folgetag {d1.mean()*100:+.1f}% ({(d1>0).sum()}/{len(d1)}) | ab Folgetag-Schluss {zeile(i[m], n)}")
    print("  Erklaerung der Reaktion (Tag + Folgetag, in Schwankungen): Rang mit Schritt | mit Ueberraschung; p aus 2.000 Vertauschungen")
    for n in MK:
        y = ((R[n] + R[n].shift(-1)) / SD[n]).to_numpy()[i]; rk = lambda a, b: (lambda q: np.corrcoef(pd.Series(a[q]).rank(), pd.Series(b[q]).rank())[0, 1])(np.isfinite(a) & np.isfinite(b)); pp = lambda a: np.mean([abs(rk(rg.permutation(a), y)) >= abs(rk(a, y)) for _ in range(2000)]); sp = [rk(su[q], y[q]) for q in (FED.year < 2020, FED.year >= 2020)]; print(f"      {n:26s} Schritt {rk(akt, y):+.2f} (p {pp(akt):.3f}) | Ueberraschung {rk(su, y):+.2f} (p {pp(su):.3f}) vor/ab 2020 {sp[0]:+.2f}/{sp[1]:+.2f} | Vorlauf 5T {rk(su, (vor(5)/SD).to_numpy()[i, list(MK).index(n)]):+.2f} 20T {rk(su, (vor(20)/SD).to_numpy()[i, list(MK).index(n)]):+.2f}")
    print("== E2 Zinsschocks ab 1976"); ART = {"Straffung (Zins hoch, Aktien runter)": (z2 >= 1.5) & (zus <= -.5), "Wachstum (beide hoch)": (z2 >= 1.5) & (zus >= .5), "Wachstumsangst (beide runter)": (z2 <= -1.5) & (zus <= -.5), "Lockerung (Zins runter, Aktien hoch)": (z2 <= -1.5) & (zus >= .5)}
    bt_ = Z["Bitcoin"].asfreq("D").ffill(); dd = bt_ / bt_.cummax() - 1; seit = (bt_.index - pd.DatetimeIndex(bt_.index.to_series().where(dd == 0).ffill())).days; BL = pd.Series(np.where((dd <= -.4) & (seit < 365), 0, np.where(dd <= -.4, 1, 2)), bt_.index).reindex(BD).to_numpy(); ri = np.sign((stu - stu.shift(126)).to_numpy())
    for a, fl in ART.items():
        e = ab(fl); print(f"  {a}: {len(e)} Ereignisse")
        for n in MK: d0 = R[n].iloc[e].dropna(); print(f"      {n:26s} Tag {d0.mean()*100:+.1f}% ({(d0>0).sum()}/{len(d0)}) | {zeile(e, n)} | seit 2015: {zeile(e[BD[e] >= '2015'], n)}")
        print("    E4 Bitcoin/Ethereum je Lage und Zinsrichtung")
        for nm, m in [(x, BL[e] == k) for k, x in enumerate(("Absturz", "Bodenphase", "uebrig"))] + [("Fed strafft", (ri[e] > 0) & (BD[e] >= "2012")), ("Fed lockert", (ri[e] < 0) & (BD[e] >= "2012")), ("Fed ruht", (ri[e] == 0) & (BD[e] >= "2012"))]:
            if m.sum() >= 4: print(f"      {nm:12s} n{m.sum():3d} Bitcoin {zeile(e[m], 'Bitcoin')} || Ethereum {zeile(e[m], 'Ethereum')}")
    print("== E3 Breite"); IV = {"Zins 2J": z2, "Zins 10J": dz(f("DGS10")), "Realzins 10J": dz(f("DGS10") - f("T10YIE")), "Inflationserwartung": dz(f("T10YIE")), "Zinskurve": dz(f("T10Y2Y")), "VIX": dz(f("VIXCLS"), True), "Kreditaufschlag": dz(f("BAA10Y")), "Dollar": dz(f("DTWEXBGS"), True), "Dollar/Yen": dz(f("DEXJPUS"), True), "Dollar/Yuan": dz(f("DEXCHUS"), True), "Euro": dz(f("DEXUSEU"), True)}
    for n in ("Oel WTI", "Gold", "Kupfer", "Aktien USA gesamt", "Halbleiter/KI", "Aktien Schwellenlaender", "Bitcoin"): IV["Kurs " + n] = R[n] / SD[n]
    from g2_basis import IND
    for n in ("Stablecoin-Menge USD", "Funding BTC", "Erwartete Schwankung DVOL BTC"): IV[n] = dz(bt(IND[n]))
    Y = {h: (vor(h) / (SD * np.sqrt(h))) for h in (1, 5, 20)}; Y[0] = R / SD; EV = {(k, v): ab((x >= 2) if v > 0 else (x <= -2)) for k, x in IV.items() for v in (1, -1)}; N = len(BD); B = 1000; res = []; mx = {h: np.zeros(B) for h in (1, 5, 20)}
    for (k, v), e in EV.items():
        if len(e) < 20: continue
        s0 = IV[k].first_valid_index(); lo = BD.get_loc(s0) + 60; e = e[e >= lo]; sh = rg.integers(250, N - lo - 250, B)
        for h in (0, 1, 5, 20):
            A = Y[h].to_numpy(); m = np.nanmean(A[e], 0); n_ = np.isfinite(A[e]).sum(0); G = np.nanmean(A[lo:], 0); W = np.stack([np.nanmean(A[lo + (e - lo + s) % (N - lo)], 0) for s in sh])
            for j, mk in enumerate(MK):
                if n_[j] < 20 or k == "Kurs " + mk and h == 0: continue
                w = W[:, j]; sd = np.nanstd(w); zz = (m[j] - np.nanmean(w)) / sd; aj = A[e, j]; q = BD[e]; yr = q[np.isfinite(aj)]; mi = yr[len(yr) // 2]; res.append((k, "hoch" if v > 0 else "runter", mk, h, n_[j], m[j] - G[j], zz, np.mean(np.abs(w - np.nanmean(w)) >= abs(m[j] - np.nanmean(w))), np.nanmean(aj[q < mi]) - G[j], np.nanmean(aj[q >= mi]) - G[j], (aj[np.isfinite(aj)] > 0).mean(), (A[lo:, j][np.isfinite(A[lo:, j])] > 0).mean()))
                if h: mx[h] = np.maximum(mx[h], np.nan_to_num(np.abs(w - np.nanmean(w)) / sd))
    E = pd.DataFrame(res, columns="Schock Richtung Markt h n eff z p H1 H2 plus grund".split()); os.makedirs("data/_g3", exist_ok=True); E.to_csv("data/_g3/breite.csv", index=False)
    for h in (0, 1, 5, 20):
        q = E[E.h == h]; st = (np.sign(q.H1) == np.sign(q.H2)); print(f"  Horizont {h}: {len(q)} Felder, p<0,05: {(q.p<.05).sum()} (Zufall {len(q)*.05:.0f}), davon in beiden Haelften gleich {((q.p<.05)&st).sum()}; beide Haelften gleich ueberhaupt {st.mean():.0%}" + (f"; groesste |z| {q.z.abs().max():.1f}, Zufall 95% {np.percentile(mx[h],95):.1f}, p {np.mean(mx[h]>=q.z.abs().max()):.3f}" if h else ""))
        if h: print(q[(q.p < .05) & st].sort_values("p").head(25).to_string(index=False, float_format=lambda x: f"{x:+.2f}"))
    print("  selber Tag, Bitcoin:"); print(E[(E.h == 0) & (E.Markt == "Bitcoin")].sort_values("eff").to_string(index=False, float_format=lambda x: f"{x:+.2f}"))
    print("== E5 trifft die Wahrscheinlichkeit zu? ab 2015"); AL = {**{k: ab(x) for k, x in ART.items()}, **{f"{k} {'hoch' if v>0 else 'runter'}": e for (k, v), e in EV.items()}}
    for h in (5, 20):
        for gr, ms in (("Krypto", ["Bitcoin", "Ethereum", "Altcoins (Schnitt)"]), ("Aktien", ["Nasdaq", "Aktien USA gesamt", "Aktien Schwellenlaender", "Halbleiter/KI"]), ("Rohstoffe/Anleihen", ["Gold", "Kupfer", "Oel WTI", "Staatsanleihen USA 10J"])):
            o = []
            for mk in ms:
                x = (vor(h)[mk] > 0).where(vor(h)[mk].notna()); xv = x.to_numpy(float); cs, cn = np.nancumsum(xv), np.cumsum(np.isfinite(xv))
                for a, e in AL.items():
                    for pos in e[BD[e] >= "2015"]:
                        if not np.isfinite(xv[pos]): continue
                        c = pos - h - 2; g = cs[c] / max(cn[c], 1)
                        if cn[c] < 250: continue
                        fr = e[e <= c]; y_ = xv[fr]; y_ = y_[np.isfinite(y_)]; n = len(y_); o.append((BD[pos], (y_.sum() + 20 * g) / (n + 20), g, xv[pos], n))
            o = pd.DataFrame(o, columns=["d", "p", "g", "y", "n"]); bs = ((o.p - o.y) ** 2).mean(); bg = ((o.g - o.y) ** 2).mean(); D = ((o.g - o.y) ** 2 - (o.p - o.y) ** 2).groupby(o.d.dt.to_period("Q")).sum(); b = [D.sample(frac=1, replace=True, random_state=r).sum() / len(o) for r in range(2000)]; t = o[(o.p - o.g).abs() >= .05]; tr = ((t.p > t.g) == (t.y == 1)).mean()
            print(f"  {gr:18s} {h:2d} T: {len(o)} Faelle, Brier {bs:.4f} gegen Grundquote {bg:.4f}, Gewinn {(bg-bs)*1e4:+.1f}e-4 [{np.percentile(b,2.5)*1e4:+.1f};{np.percentile(b,97.5)*1e4:+.1f}] | deutliche Abweichung (>= 5 Punkte) {len(t)}: " + " ".join(f"gesagt {q.p.mean():.0%} eingetreten {q.y.mean():.0%} (Grund {q.g.mean():.0%}, n{len(q)})" for _, q in t.groupby(t.p > t.g)))
    print("== E6 Erster Schritt nach sechs Monaten ohne Schritt in diese Richtung, ab 1985 (nicht jeder ist eine Zinswende)"); d = stu.diff().fillna(0); ho, ru = np.where(d > 0)[0], np.where(d < 0)[0]
    for nm, e in (("erste Erhoehung", [x for q, x in zip(np.r_[-999, ho], ho) if x - q >= 126]), ("erste Senkung", [x for q, x in zip(np.r_[-999, ru], ru) if x - q >= 126])):
        e = np.array(e); print(f"  {nm}:", [str(BD[x].date()) for x in e])
        for n in ("Bitcoin", "Nasdaq", "Aktien USA gesamt", "Halbleiter/KI", "Gold", "Staatsanleihen USA 10J", "Kupfer", "Oel WTI"): print(f"      {n:24s} " + " | ".join(f"{mo}M typ {np.expm1(a.median())*100:+.0f}% ({(a>0).sum()}/{len(a)}, sonst {(g>0).mean():.0%}, schlechtester {np.expm1(a.min())*100:+.0f}%)" for mo, h in ((3, 63), (6, 126), (12, 252)) for g in [vor(h, 0)[n].dropna()] for a in [vor(h, 0)[n].iloc[e].dropna()] if len(a)))
    print("== E7 Schwankung danach: Betrag 5 Tage / uebliche, 1 = wie immer"); A5 = (vor(5) / (SD * np.sqrt(5))).abs(); G5 = A5.mean()
    for a, e in [("Fed alle", i), ("Fed ueberraschend", i[np.abs(su) >= .5]), ("Fed wie erwartet", i[np.abs(su) < .5])] + [(a, ab(x)) for a, x in ART.items()] + [("VIX hoch", EV[("VIX", 1)]), ("Bitcoin runter", EV[("Kurs Bitcoin", -1)]), ("Bitcoin hoch", EV[("Kurs Bitcoin", 1)])]: print(f"  {a:38s} " + " ".join(f"{n.split()[0]} {A5[n].iloc[e].mean()/G5[n]:.2f}" for n in ("Bitcoin", "Ethereum", "Nasdaq", "Gold", "Oel WTI")))

"""g4 Teil G: wohin geht das Geld. Vorab: Vorabfestlegung_Geldfluss_Geruest_19_12.md"""
from g4_basis import *
rg = np.random.default_rng(44); N = len(BD); z2 = f("DGS2"); vix = f("VIXCLS"); d20 = L - L.shift(20); n20 = L.shift(-21) - L.shift(-1); n60 = L.shift(-61) - L.shift(-1); KL = list(P)
def ab(flag, k=20):
    o, lz = [], -999
    for i in np.where(np.asarray(flag, bool))[0]:
        if i - lz >= k: o.append(i); lz = i
    return np.array(o, int)
def tafel(nm, fl, lo="1990"):
    e = ab(fl); e = e[BD[e] >= lo]; print(f"  -- {nm}: {len(e)} Fenster | je Jahr " + " ".join(f"{j}:{n}" for j, n in pd.Series(BD[e].year).value_counts().sort_index().items()))
    for k in KL:
        o = []
        for lab, X in (("im Fenster", d20), ("20T danach", n20), ("60T danach", n60)):
            x = X[k]; a = x.iloc[e].dropna(); 
            if len(a) < 5: o.append(f"{lab} n{len(a)}"); continue
            s0 = BD.get_loc(x.first_valid_index()); ee = e[e >= s0]; w = x.to_numpy()[s0:]; m = len(w); sh = rg.integers(120, m - 120, 1000); g = np.array([np.nanmean(w[(ee - s0 + s) % m] > 0) for s in sh]); t = (a > 0).mean(); al = x.dropna(); p = np.mean(abs(g - g.mean()) >= abs(t - g.mean())); o.append(f"{lab} {np.expm1(a.median())*100:+5.1f}% {(a>0).sum():3d}/{len(a):<3d} sonst {(al>0).mean():.0%} p{p:.2f}")
        print(f"     {k:20s} " + " | ".join(o))
print("== G1 Gleichlauf Bitcoin je Jahr, Wochenertraege"); W = L.resample("W-FRI").last().diff()
for j in range(2013, 2027): q = W.loc[str(j)]; print("  ", j, " ".join(f"{k} {q['Bitcoin'].corr(q[k]):+.2f}" for k in ("Nasdaq", "Halbleiter/KI", "Gold", "Dollar", "Anleihen 10J", "Oel") if q[k].notna().sum() > 25))
print("   Quartale 2025/26 mit Nasdaq/Gold:", {str(k): (round(v["Bitcoin"].corr(v["Nasdaq"]), 2), round(v["Bitcoin"].corr(v["Gold"]), 2)) for k, v in W.loc["2025":].groupby(W.loc["2025":].index.to_period("Q"))})
print("== G2 Schwaeche nur bei KI/Technik gegen breite Schwaeche"); rel = d20["Halbleiter/KI"] - d20["US gleichgewichtet"]; gl = d20["US gleichgewichtet"]
tafel("nur KI schwach (Halbleiter >= 6 Punkte schlechter, Markt haelt)", (rel <= -.06) & (gl >= -.02), "2003"); tafel("davon ab 2020", (rel <= -.06) & (gl >= -.02), "2020"); tafel("breite Schwaeche (gleichgewichtet <= -5 %)", gl <= -.05, "2003"); tafel("KI sehr stark (Halbleiter >= 6 Punkte besser)", rel >= .06, "2003")
rn = (L["Halbleiter/KI"] - L["US gleichgewichtet"]).resample("W-FRI").last().diff(4); bw = L["Bitcoin"].resample("W-FRI").last(); gw = L["Gold"].resample("W-FRI").last()
for nm, y in (("Bitcoin", bw), ("Gold", gw)): print("   Rangzusammenhang KI-Vorsprung 4 Wochen mit", nm, "gleichzeitig / naechste 4 Wochen:", {v: (round(rn.loc[v:].corr(y.diff(4).loc[v:], method="spearman"), 2), round(rn.loc[v:].corr(y.shift(-4).loc[v:] - y.loc[v:], method="spearman"), 2)) for v in ("2013", "2020", "2023")})
print("== G3 Ursache einer Aktienschwaeche (Nasdaq 20 T <= -6 %)"); na = d20["Nasdaq"] <= -.06; dz = z2 - z2.shift(20)
for nm, m in (("Zinsschreck", dz >= .15), ("Wachstumsangst", dz <= -.15), ("gemischt", dz.abs() < .15), ("Panik VIX >= 30", vix >= 30), ("ohne Panik VIX < 30", vix < 30)): tafel(nm, na & m)
print("== G4 alles faellt zugleich"); A = d20[["US-Aktien", "Anleihen 10J", "Gold", "Bitcoin"]]; al = (A < 0).all(axis=1) & A.notna().all(axis=1); gu = A.notna().all(axis=1); print(f"   Anteil der Tage {al[gu].mean():.1%}; je Jahr", (al[gu].groupby(BD[gu].year).mean() * 100).round(0).astype(int).to_dict()); di = d20["Dollar"]
for nm, x in (("2J-Rendite 20 T", dz), ("Dollar 20 T", di * 100), ("VIX", vix), ("2J minus 60-T", z2 - z2.shift(60))): print(f"   {nm:18s} bei Flucht {x[al & gu].median():+.2f} | sonst {x[~al & gu].median():+.2f}")
tafel("Flucht in Cash", al & gu, "2011")
print("== G5 Umfeld in vier Feldern, Folgemonat"); ME = pd.Series(BD, BD).groupby(BD.to_period("M")).max().to_numpy(); ix = BD.get_indexer(ME); zu = (z2.shift(1) - z2.shift(64)).to_numpy()[ix] > 0; ta = (L["US-Aktien"].shift(1) > np.log(P["US-Aktien"].rolling(200).mean().shift(1))).to_numpy()[ix]; gu_ = P["US-Aktien"].rolling(200).mean().notna().to_numpy()[ix]; ln = L.ffill(limit=5).to_numpy()[ix]; Y = pd.DataFrame(ln[1:] - ln[:-1], index=BD[ix][:-1], columns=KL); zu, ta, gu_ = zu[:-1], ta[:-1], gu_[:-1]
FE = np.where(~gu_, -1, zu * 1 + ta * 2); NA = {0: "Zins faellt, Aktien schwach", 1: "Zins steigt, Aktien schwach", 2: "Zins faellt, Aktien stark", 3: "Zins steigt, Aktien stark"}
def z_(fe):
    o = np.zeros((4, len(KL)))
    for q in range(4):
        m = (fe == q)[:, None] & Y.notna().to_numpy(); v = np.where(m, Y, np.nan); g = np.nanmean(Y.to_numpy(), 0); n = m.sum(0); o[q] = np.where(n >= 12, (np.nanmean(v, 0) - g) / (np.nanstd(Y.to_numpy(), 0) / np.sqrt(np.maximum(n, 1))), 0)
    return o
z = z_(FE); NU = np.array([abs(z_(np.roll(FE, s))).max() for s in rg.integers(12, len(FE) - 12, 1000)]); print("   groesstes |z|", abs(z).max().round(2), "Zufall 95 %", np.percentile(NU, 95).round(2), "p", np.mean(NU >= abs(z).max()))
for q in range(4):
    print("  --", NA[q], (FE == q).sum(), "Monate")
    for j, k in enumerate(KL):
        y = Y[k][FE == q].dropna(); g = Y[k].dropna(); mi = g.index[len(g) // 2]
        if len(y) >= 12: print(f"     {k:20s} Mittel {y.mean()*100:+5.2f}% (sonst {g.mean()*100:+.2f}) positiv {(y>0).sum()}/{len(y)} (sonst {(g>0).mean():.0%}) z {z[q,j]:+.1f} Haelften {(y[:mi].mean()-g[:mi].mean())*100:+.1f}/{(y[mi:].mean()-g[mi:].mean())*100:+.1f}")

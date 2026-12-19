"""g1 Grossatlas - Auswertung A bis D ueber alle Zielmaerkte."""
import glob, numpy as np, pandas as pd
R = sorted((pd.read_pickle(f) for f in glob.glob("data/_g1/atlas_*.pkl")), key=lambda r: r["name"])
ges = 0
print("A/B: Zellen mit |z|>3 echt gegen Nullwelten (Median/95%), Maximum echt gegen 95%-Null")
for art in ("Ertrag", "Risiko"):
    print("==", art)
    for r in R:
        o = []
        for h in (1, 5, 21, 63, 126):
            if (art, h) not in r["nullz"]: continue
            a = r["A"]; a = a[(a.art == art) & (a.h == h) & a.ok]; nz = r["nullz"][(art, h)]
            if not len(a): o.append(f"{h}T: zu kurz"); continue
            ges += len(a); z = a.z.abs(); nc = (np.abs(nz) > 3).sum(0); mx = np.nanmax(np.abs(nz), 0)
            t = (z > 3).sum() > np.percentile(nc, 95) and z.max() > np.percentile(mx, 95)
            o.append(f"{h}T: {(z>3).sum()}/{len(a)} ({np.median(nc):.0f}/{np.percentile(nc,95):.0f}) max {z.max():.1f}/{np.percentile(mx,95):.1f}{' TRAEGT' if t else ''}")
        print(f"  {r['name']:34s}", " | ".join(o))
print("Einzelzellen gesamt", ges, "| Paare gesamt", sum(r["n_paare"] for r in R))
print("\nC: Paare |z|>4 echt gegen Null-95%, Maximum")
for r in R:
    t = r["paar_zahl"] > np.percentile(r["paar_zahl_null"], 95) and r["paar_max"] > np.percentile(r["paar_max_null"], 95)
    print(f"  {r['name']:34s}{r['paar_zahl']:7d} ({np.median(r['paar_zahl_null']):.0f}/{np.percentile(r['paar_zahl_null'],95):.0f}) max {r['paar_max']:.1f}/{np.percentile(r['paar_max_null'],95):.1f}{' TRAEGT' if t else ''}")
print("\nD: Gleichlauf der Wirkungen zwischen Epochen (Rangkorrelation ueber alle Merkmale; Null 5/50/95%)")
for r in R:
    for g in r["GL"]: print(f"  {r['name']:34s}{g[0]:7s}{g[1]:>10s} -> {g[2]:10s} n{g[3]:4d} {g[4]:+.2f} gleiches Vorzeichen {g[5]:.0%}  Null {g[6]:+.2f}/{g[7]:+.2f}/{g[8]:+.2f}")
print("\nStaerkste Zellen je Markt (Ertrag, ok)")
for r in R:
    a = r["A"]; a = a[a.ok]
    for art in ("Ertrag", "Risiko"):
        b = a[a.art == art].copy(); b["az"] = b.z.abs(); b = b.sort_values("az", ascending=False).drop_duplicates("reihe").head(6)
        print(f"  {r['name'][:26]:26s} {art}: " + "; ".join(f"{x.reihe} {x.form} {x.h}T k{x.korr:+.2f} z{x.z:+.1f}" for x in b.itertuples()))
print("\nStaerkste Paare"); 
for r in R: print(" ", r["name"], [(a[0] + " " + a[1] + " " + a[2], b[0] + " " + b[1] + " " + b[2], round(z, 1), f"{e*100:+.1f}%", n) for a, b, z, e, n in r["PA"][:2]])

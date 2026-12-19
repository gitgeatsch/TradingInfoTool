"""g3 E10 Lage -> Aktien 20 Tage an nicht verwendeten Daten. Vorab: Vorabfestlegung_Ereignis_Reaktion_19_12.md Nachtrag 2"""
import numpy as np, pandas as pd
import g3_ereignis as g
rg = np.random.default_rng(41); J = g.bt(g.Z["Aktien Japan"]); E = g.bt(g.Z["Aktien Industrielaender ohne USA"]); V = g.vor(20)
fw = lambda p: (lambda l: l.shift(-21) - l.shift(-1))(np.log(p)); Y = {"Aktien USA": V["Aktien USA gesamt"], "Nasdaq": V["Nasdaq"], "Schwellenlaender": V["Aktien Schwellenlaender"], "Halbleiter": V["Halbleiter/KI"], "Japan": fw(J), "Industrielaender o. USA": fw(E)}
z = g.f("DGS2"); X = {"2J-Rendite 3 Monate": z - z.shift(63), "Bitcoin-Trend": sum(np.sign(g.L["Bitcoin"] - g.L["Bitcoin"].shift(k)) for k in (21, 63, 126, 252)) / 4}
def test(nx, ny, a, b):
    d = pd.DataFrame({"x": X[nx], "y": Y[ny]})[a:b].dropna()
    if len(d) < 600: return
    x, y = d.x.rank(pct=True).to_numpy(), (d.y > 0).astype(float).to_numpy(); k = np.corrcoef(x, y)[0, 1]; n = len(x); nu = np.array([np.corrcoef(np.roll(x, s), y)[0, 1] for s in rg.integers(min(500, n // 4), n - min(500, n // 4), 1000)]); B = n // 60; bl = [np.arange(i * 60, i * 60 + 60) for i in range(B)]; bs = [np.corrcoef(x[q], y[q])[0, 1] for _ in range(1000) for q in [np.concatenate([bl[i] for i in rg.integers(0, B, B)])]]
    t = pd.cut(x, [0, 1/3, 2/3, 1], labels=["tief", "mitte", "hoch"]); m = pd.Series(y).groupby(t, observed=True).mean(); r = d.y.groupby(np.asarray(t), observed=True).mean() * 100
    print(f"   {nx:22s}-> {ny:24s}{a}-{b}: Anteil steigend tief/mitte/hoch " + "/".join(f"{v:.0%}" for v in m) + f" | Ertrag " + "/".join(f"{r.get(v, np.nan):+.1f}%" for v in ("tief", "mitte", "hoch")) + f" | Zusammenhang {k:+.3f} [{np.percentile(bs,2.5):+.3f};{np.percentile(bs,97.5):+.3f}] p {np.mean(abs(nu-nu.mean())>=abs(k-nu.mean())):.3f} ({B} Bloecke)")
print("== gesehen 2015-2026"); [test(nx, ny, "2015", "2026") for nx in X for ny in ("Aktien USA", "Nasdaq", "Schwellenlaender", "Halbleiter")]
print("== (a) nicht verwendet: 1977-2014"); [test("2J-Rendite 3 Monate", ny, a, b) for ny in ("Aktien USA", "Nasdaq") for a, b in (("1977", "2014"), ("1977", "1989"), ("1990", "1999"), ("2000", "2009"), ("2010", "2014"))]
print("== (b) nicht verwendete Maerkte"); [test(nx, ny, a, "2026") for nx in X for ny in ("Japan", "Industrielaender o. USA") for a in ("2015",)]; [test("2J-Rendite 3 Monate", ny, "1990", "2014") for ny in ("Japan", "Industrielaender o. USA", "Schwellenlaender", "Halbleiter")]

"""g7 Wale auf 30 Tagen (E-329, Vorabfestlegung Geldfluss Nachtrag 8). Liest nur. Urteil H30 bis 30.11.2026, danach nur Beschreibung (E-200)."""
import json, re, sqlite3, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import p102_wale_basis as B
rg = np.random.default_rng(71); ENDE = pd.Timestamp("2026-11-30")
D = pd.DataFrame(json.load(open("data/_g7w/cm_fluss.json"))); D["t"] = pd.to_datetime(D.time.str[:10]); num = lambda a, m: pd.to_numeric(D[D.asset == a].set_index("t")[m], errors="coerce").sort_index()
con = B.ro(); from datetime import date, timedelta
TG = [date(2019, 1, 1) + timedelta(days=i) for i in range((date(2026, 10, 28) - date(2019, 1, 1)).days + 1)]
si = sqlite3.connect("file:data/_sichten/sichten.db?mode=ro", uri=True)
R = {}; PX = {}
for a, s in (("btc", "BTC"), ("eth", "ETH")):
    p = num(a, "PriceUSD"); PX[s] = p; net = (num(a, "FlowOutExNtv") - num(a, "FlowInExNtv")) / num(a, "SplyCur"); R[("A Boersenabfluss", s)] = net.rolling(30).sum()[{"BTC": "2013", "ETH": "2017"}[s]:] * 100
    g, r = B.fluss(con, s + "USDT", "spot", TG)[.05]; bw = B.bewegung(B.kurse(con, s + "USDT"), TG); ix = pd.DatetimeIndex(TG)
    R[("B Grosskaeufe E", s)] = pd.Series(B.residuum(g, r, bw), ix).rolling(30, min_periods=25).mean() * 100; R[("(b) Grosskaeufe roh", s)] = pd.Series(g, ix).rolling(30, min_periods=25).mean() * 100
    q = pd.read_sql("select datum,wert from reihe where quelle='coinbase_praemie' and symbol=?", si, params=[s], parse_dates=["datum"]).drop_duplicates("datum").set_index("datum").wert; R[("C Coinbase-Aufschlag", s)] = q.rolling(30, min_periods=25).mean()
def stat(l, y): return np.nanmean(y[l == 1]) - np.nanmean(y[l == -1])
def lab(x):
    rk = x.rolling(730, min_periods=365).rank(pct=True); return pd.Series(np.where(rk.isna(), np.nan, np.where(rk > .8, 1., np.where(rk < .2, -1., 0.))), x.index), rk
print("30-Tage-Groesse, oberstes minus unterstes Fuenftel, Ertrag ab Folgetag (Prozentpunkte, log)"); RK = {}
for (n, s), x in R.items():
    L, rk = lab(x); RK[n, s] = rk; lp = np.log(PX[s]); bew = (lp - lp.shift(30)).reindex(L.index); z = []
    for h in (30, 90):
        y = (lp.shift(-1 - h) - lp.shift(-1)).reindex(L.index); y[y.index > ENDE - pd.Timedelta(days=h + 1)] = np.nan; m = L.notna() & y.notna() & bew.notna(); l, yy, b = L[m].to_numpy(), y[m].to_numpy(), bew[m].to_numpy(); d = stat(l, yy); N = len(l); v = rg.integers(90, N - 90, 2000); w = np.array([stat(np.roll(l, k), yy) for k in v]); p = np.mean(np.abs(w - w.mean()) >= abs(d - w.mean()))
        X = np.column_stack([np.ones(N), b]); e = yy - X @ np.linalg.lstsq(X, yy, rcond=None)[0]; J = L[m].index.year; jz = [(j, stat(l[J == j], yy[J == j])) for j in sorted(set(J)) if (l[J == j] == 1).sum() > 15 and (l[J == j] == -1).sum() > 15]; ep = lambda q: np.mean(yy[q] > 0) if q.sum() else np.nan
        z.append(f"H{h}: {d*100:+.1f} (p {p:.3f}, Bloecke {N/max(15,3*h):.0f}), ohne Kursbewegung {stat(l,e)*100:+.1f}, im Plus oben {ep(l==1):.0%} unten {ep(l==-1):.0%} alle {np.mean(yy>0):.0%}" + (f", Jahre positiv {sum(q>0 for _,q in jz)}/{len(jz)} [{' '.join(f'{j%100}:{q*100:+.0f}' for j,q in jz)}]" if h == 30 else ""))
    print(f"{n:22s}{s} ab {L.first_valid_index():%m/%y} | " + " | ".join(z) + f" | Zusammenhang mit letzter Kursbewegung {pd.concat([x, bew], axis=1).corr().iloc[0,1]:+.2f}")
print("== Stand an den Tiefs (Rang in den letzten zwei Jahren, 1 = staerkster Kauf/Abfluss)")
for nm, t in (("Tief 14.01.2015", "2015-01-14"), ("Tief 15.12.2018", "2018-12-15"), ("Corona 12.03.2020", "2020-03-12"), ("Tief 21.11.2022", "2022-11-21"), ("30.09.2026", "2026-09-30"), ("26.10.2026", "2026-10-26"), ("30.11.2026", "2026-11-30"), ("18.12.2026", "2026-12-18")):
    print(f"   {nm}: " + " | ".join(f"{n[:18]} {s} {RK[n,s].get(pd.Timestamp(t)):.2f}" for n, s in RK if RK[n, s].get(pd.Timestamp(t)) == RK[n, s].get(pd.Timestamp(t)) and RK[n, s].get(pd.Timestamp(t)) is not None))
for s, a in (("BTC", "btc"), ("ETH", "eth")):
    n = (num(a, "FlowOutExNtv") - num(a, "FlowInExNtv")); e = num(a, "SplyExNtv"); print(f"   {s} Netto-Abfluss in {s}, letzte Wochen:", " ".join(f"{i:%d.%m.}:{v:+.0f}" for i, v in n["2026-10-26":].resample("W").sum().items()), "| Boersenbestand", " ".join(f"{i}:{e[i]:.0f}" for i in ("2026-09-30", "2026-11-30", "2026-12-05", "2026-12-18")))
print("== Empfindlichkeit (nach dem ersten Blick, nur Beschreibung): Tagesfluss auf die Spanne der letzten 365 Tage (2. bis 98. Perzentil) gekappt, damit Boersenumzuege und Hacks nicht als Kauf zaehlen")
for a, s, ab in (("btc", "BTC", "2013"), ("eth", "ETH", "2017")):
    n = (num(a, "FlowOutExNtv") - num(a, "FlowInExNtv")) / num(a, "SplyCur"); q = n.shift().rolling(365, min_periods=180); k = n.clip(q.quantile(.02), q.quantile(.98)).rolling(30).sum()[ab:]
    L, rk = lab(k); lp = np.log(PX[s]); y = (lp.shift(-31) - lp.shift(-1)).reindex(L.index); y[y.index > ENDE - pd.Timedelta(days=31)] = np.nan; m = L.notna() & y.notna(); l, yy = L[m].to_numpy(), y[m].to_numpy(); d = stat(l, yy); N = len(l); w = np.array([stat(np.roll(l, i), yy) for i in rg.integers(90, N - 90, 2000)])
    print(f"   {s}: H30 {d*100:+.1f} (p {np.mean(np.abs(w-w.mean())>=abs(d-w.mean())):.3f}), Rang 30.11. {rk['2026-11-30']:.2f}, 18.12. {rk['2026-12-18']:.2f} | an den Tiefs " + " ".join(f"{t[:4]}:{rk.get(pd.Timestamp(t), np.nan):.2f}" for t in ("2015-01-14", "2018-12-15", "2020-03-12", "2022-11-21")))

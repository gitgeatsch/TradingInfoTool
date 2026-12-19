"""g1 Grossatlas - Messung L: langsame Lage (Stimmen Bitcoin) x schneller Einstieg (gelernte Long-Regeln). Vorab: Nachtrag 8."""
import re, yaml, numpy as np, pandas as pd
from r1_diagnose import RASTER, spanne
T = pd.read_pickle("data/_g1/stimmen.pkl"); B = T[T.n == "Bitcoin"].s; rg = np.random.default_rng(8)
wl = set(re.findall(r"symbol:\s*['\"]?([A-Z0-9]+)", open("Basisinfos/config.yaml", encoding="utf-8").read()))
def nach(C, h): e = np.full_like(C, np.nan); e[:-h - 1] = C[h + 1:] / C[1:-h] - 1; return np.clip(e, -.9, 1.5)
def lauf(nm, S, C, R, sy):
    y = {h: nach(C, h) for h in (24, 72)}; mo = R.to_period("M").astype("int64").to_numpy(); GM = {g: np.unique(np.where(mo == g)[0] // 24) for g in np.unique(mo)}
    S = S.copy(); S["b"] = B.reindex(R.normalize()[S.t] - pd.Timedelta(days=2)).to_numpy(); S["wl"] = S.sy.isin(wl); S["j"] = R.year[S.t]; mk = np.nanmean(nach(C, 24), 1)
    def z(n, q):
        if len(q) < 40: return print(f"  {n:26s} n{len(q)} zu wenig")
        o = []
        for h in (24, 72):
            x = y[h][q.t, q.c]; ok = np.isfinite(x); a, b = spanne(x[ok], q.tag.to_numpy()[ok]); d = np.unique(q.tag); W = []
            for _ in range(200): zt = {i: rg.choice(GM[mo[min(i * 24, len(mo) - 1)]]) for i in d}; t = np.minimum(q.tag.map(zt).to_numpy() * 24 + q.t.to_numpy() % 24, len(C) - 74); W.append(np.nanmean(y[h][t, q.c]))
            o.append(f"{h}h {x[ok].mean()*100:+.2f}% [{a*100:+.2f};{b*100:+.2f}] Zufallstage {np.mean(W)*100:+.2f} 95% {np.percentile(W,95)*100:+.2f}")
        g = q.assign(e=y[24][q.t, q.c]).groupby("j").e.agg(["mean", "size"]); print(f"  {n:26s} n{len(q):5d} Tage {q.tag.nunique():3d} | " + " | ".join(o) + f" | gegen Markt {np.nanmean(y[24][q.t,q.c]-mk[q.t])*100:+.2f}% | " + " ".join(f"{j}:{r['mean']*100:+.2f}%({int(r['size'])})" for j, r in g.iterrows()))
    print("==", nm); z("alle", S); z("Bitcoin < 10 %", S[S.b < .1]); z("Bitcoin 10-25 %", S[(S.b >= .1) & (S.b < .25)]); z("Bitcoin >= 25 %", S[S.b >= .25]); z("  davon Watchlist", S[(S.b >= .25) & S.wl]); print("  Stimmen fehlen", S.b.isna().sum())
P = np.load("data/_r1/panel.npz"); sy = list(P["symbole"]); L = pd.read_pickle("data/_g1/signale_long.pkl"); L["sy"] = [sy[c] for c in L.c]; lauf("2023-06 bis 2026-08", L, P["c"], RASTER, sy)
A = np.load("data/_g1/alt_c.npz"); S = pd.read_pickle("data/_g1/signale_alt.pkl"); S["sy"] = S.sy.str.replace(r"USDT?$", "", regex=True); lauf("2019-06 bis 2021-11 (ungesehen)", S, A["c"], pd.date_range("2019-06-01", "2021-12-03 23:00", freq="h"), None)

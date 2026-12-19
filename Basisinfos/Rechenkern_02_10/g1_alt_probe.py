"""g1 Grossatlas - Messung J3: (a) Episoden, (b) haeufigste gelernte Long-Regeln unveraendert auf Stundenkursen 06/2019-11/2021. Vorab: Nachtrag 6."""
import warnings; warnings.filterwarnings("ignore")
import sqlite3, numpy as np, pandas as pd, g1_stundenvorrat as G
from r1_diagnose import spanne
H = G.NB * G.NF; OK_F = {"ohne"} | {f"{a} {b}" for a in ("Bitcoin 24h", "Bitcoin 7T", "Bitcoin 30T", "Bitcoin zu 200T", "Marktbreite 24h", "Bitcoin-Schwankung") for b in ("hoch", "niedrig")}
OHNE = ("Funding", "Kontrakte", "Kaeufer", "Aufschlag", "Top-Trader")
w = pd.Series([i for m in G.mon for i in np.argsort(-G.noten(m)[:H])[:68]]).value_counts(); w = [i for i in w.index if G.NAMEN[i][2] in OK_F and not G.NAMEN[i][0].startswith(OHNE)][:30]
print("Regeln:", [f"{G.NAMEN[i][0]} | {G.NAMEN[i][2]}" for i in w])
k = pd.read_sql("select symbol,stunde,high,close,volumen from stundenkurse where stunde<'2021-12-04'", sqlite3.connect("file:data/_hist/stundenkurse.db?mode=ro", uri=True)); RS = pd.date_range("2019-06-01", "2021-12-03 23:00", freq="h")
k["stunde"] = pd.to_datetime(k.stunde); M = {a: k.pivot(index="stunde", columns="symbol", values=a).reindex(RS) for a in ("close", "high", "volumen")}; sy = [s for s in M["close"].columns]; C = M["close"].where(M["close"] > 0).to_numpy(np.float64); T, N = C.shape; bt = [i for i, s in enumerate(sy) if s.startswith("BTC")][0]
L = np.log(C); lag, roll = G.lag, G.roll; r1 = L - lag(L, 1); sd = roll(r1, 720, "std"); R = {h: (L - lag(L, h)) / (sd * np.sqrt(h)) for h in (6, 12, 24, 72, 168)}; tr = L - lag(L, 720); rel = {h: R[h] - np.nanmedian(R[h], 1)[:, None] for h in (24, 168)}
hh = np.log(M["high"].to_numpy(np.float64)); h7 = L >= lag(roll(hh, 168, "max"), 1); h30 = L >= lag(roll(hh, 720, "max"), 1); V = M["volumen"].to_numpy(np.float64); vs = roll(V, 24) / roll(V, 720); ruhe = roll(r1, 24, "std") / sd
Z = {"Schwung 6h": R[6] > 1.5, "Schwung 12h": R[12] > 1.5, "Schwung 24h": R[24] > 1.5, "Schwung 24h stark": R[24] > 2.5, "Schwung 3T": R[72] > 1.5, "Schwung 7T": R[168] > 1.5, "Ausbruch 7T": h7, "Ausbruch 30T": h30, "Ausbruch 30T mit Umsatz": h30 & (vs > 1.5),
     "Ruecksetzer 24h": (R[24] < -1.5) & (tr > 0), "Ruecksetzer 3T": (R[72] < -1.5) & (tr > 0), "Ruecksetzer 6h": (R[6] < -1.5) & (tr > 0), "Uebertreibung 24h": R[24] < -2.5, "Uebertreibung 3T": R[72] < -2.5, "Uebertreibung 7T": R[168] < -2.5, "Erholung nach 3T": (R[72] < -2) & (R[6] > .5),
     "Erholung nach 7T": (R[168] < -2) & (R[12] > 1), "Staerker als Markt 24h": rel[24] > 1.5, "Staerker als Markt 7T": rel[168] > 1.5, "Schwaecher als Markt 24h": rel[24] < -1.5, "Ausbruch aus Ruhe": (ruhe < .6) & h7, "Umsatz springt, Kurs steigt": (vs > 2) & (R[24] > .5), "Stiller Anstieg": (vs < .7) & (R[72] > .5)}
gut = np.isfinite(L) & np.isfinite(tr) & np.isfinite(sd); b = pd.Series(L[:, bt]).ffill(); X = {"Bitcoin 24h": (b.diff(24), 0), "Bitcoin 7T": (b.diff(168), 0), "Bitcoin 30T": (b.diff(720), 0), "Bitcoin zu 200T": (b - b.rolling(4800).mean(), 0), "Marktbreite 24h": (np.nanmean(np.where(gut, R[24] > 0, np.nan), 1), .5),
     "Bitcoin-Schwankung": (pd.Series(r1[:, bt]).rolling(168).std().rolling(8760, min_periods=1500).rank(pct=True), .5)}
def filt(n):
    if n == "ohne": return np.ones(T, bool)
    a, s = n.rsplit(" ", 1); x, g = X[a]; x = np.asarray(x, float); return x > g if s == "hoch" else x < g
st = np.zeros((T, N), np.float32)
for i in w: st += np.where(gut, Z[G.NAMEN[i][0]], False) & filt(G.NAMEN[i][2])[:, None]
st /= len(w); y = {}
for h in (24, 72): e = np.full_like(C, np.nan); e[:-h - 1] = C[h + 1:] / C[1:-h] - 1; y[h] = np.clip(e, -.9, 1.5)
ti, co = np.where(st >= .25); S = []; lz = {}
for t, c in sorted(zip(ti, co)):
    if t - lz.get(c, -99) >= 24 and t < T - 74: S.append((t, c)); lz[c] = t
S = pd.DataFrame(S, columns=["t", "c"]); S["e"] = y[24][S.t, S.c]; S["e72"] = y[72][S.t, S.c]; S = S.dropna(); S["tag"] = S.t // 24; S["j"] = RS.year[S.t]; t = S.t.to_numpy(); S["davor"] = np.searchsorted(t, t) - np.searchsorted(t, t - 24); mo = RS.to_period("M").astype("int64").to_numpy(); rg = np.random.default_rng(2)
def zufall(q, h): return [np.nanmean([np.nanmean(y[h][rg.choice(np.where(mo == g)[0], n), c]) for g, n, c in gr]) for _ in range(1)]
GM = {g: np.where(mo == g)[0] for g in np.unique(mo)}
def aus(n, q):
    if len(q) < 30: return print(n, len(q), "zu wenig")
    a, b_ = spanne(q.e.to_numpy(), q.tag.to_numpy()); z = [np.nanmean(y[24][np.minimum([rg.choice(GM[g]) for g in mo[q.t]], T - 74), q.c]) for _ in range(40)]
    print(f" {n:24s} n{len(q):6d} Tage {q.tag.nunique():4d} je Signal {q.e.mean()*100:+.2f}% [{a*100:+.2f};{b_*100:+.2f}] Zufallsstunde gleicher Monat {np.mean(z)*100:+.2f}% (max {max(z)*100:+.2f}) 72h {q.e72.mean()*100:+.2f}% |", {int(j): f"{g.e.mean()*100:+.2f}% ({len(g)})" for j, g in q.groupby("j")})
print("Coins", N, "Zeitraum", RS[0], RS[-1]); aus("alle Signale", S); aus("davor 24h 0-10", S[S.davor <= 10]); aus("davor 24h > 12", S[S.davor > 12])
gr = 30 * N / G.N; ep = []; lz = -999                                                  # Schwelle im selben Verhaeltnis zur Zahl der Coins
for x in np.unique(S[S.davor > gr].t):
    if x - lz >= 72: ep.append(x)
    lz = x
print("Episoden", len(ep), "Schwelle", round(gr, 1))
for s in ("BTC", "ETH"):
    c = [i for i, q in enumerate(sy) if q.startswith(s)][0]
    for h in (24, 72):
        z = y[h][ep, c]; z = z[np.isfinite(z)]; bo = [rg.choice(z, len(z)).mean() for _ in range(3000)]; zz = [np.nanmean([y[h][min(rg.choice(GM[mo[x]]), T - 74), c] for x in ep]) for _ in range(300)]
        print(f" {s} {h} h n{len(z)} {z.mean()*100:+.2f}% [{np.percentile(bo,2.5)*100:+.2f};{np.percentile(bo,97.5)*100:+.2f}] im Plus {(z>0).mean():.0%} Zufall {np.mean(zz)*100:+.2f}% 97,5% {np.percentile(zz,97.5)*100:+.2f}%")
S["sy"] = [sy[c] for c in S.c]; S["tagdat"] = RS.normalize()[S.t]; S.to_pickle("data/_g1/signale_alt.pkl"); np.savez("data/_g1/alt_c.npz", c=C, sy=np.array(sy))

"""g6 Coins mit Nutzen: wer stirbt, was trennt. Vorab: Vorabfestlegung_Geldfluss_Geruest_19_12.md Nachtrag 5"""
import sqlite3, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from g2_basis import Z
rg = np.random.default_rng(51); c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True); q = pd.read_sql("select symbol s,date d,close c from price_history_ohlc where assetklasse='krypto'", c, parse_dates=["d"]).drop_duplicates(["s", "d"]); C = q.pivot(index="d", columns="s", values="c").astype(float); C = C.where(C > 0); EN = C.index.max(); B = Z["Bitcoin"]; B = B[~B.index.duplicated()].reindex(C.index).ffill()
ST = {"USDC", "BUSD", "TUSD", "USDP", "FDUSD", "PAX", "DAI", "EUR", "AEUR", "EURI", "USD1", "USDE", "GBP", "AUD", "UST", "USTC", "SUSD", "PAXG", "XUSD", "BFUSD", "USDS", "USDSB", "XAUT", "WBTC", "WBETH", "BNSOL", "RLUSD", "U", "BTC"}; K = [s for s in C if s not in ST]
print("== N1 Coins ohne Stabile:", len(K), "| Messbasis bis", EN.date()); rows = []
for s in K:
    x = C[s].dropna(); a, e = x.index[0], x.index[-1]; weg = e < EN - pd.Timedelta(days=10)
    if a <= C.index[0] + pd.Timedelta(days=30) and False: continue
    for j in (1, 2, 3, 4, 5):
        t = a + pd.Timedelta(days=365 * j)
        if t > EN: break
        y = x[:t].iloc[-1]; tot = weg and e < t; rows.append(dict(s=s, a=a.year, j=j, weg=tot, tief=y <= .1 * x[:t].max(), btc=(y / x.iloc[0]) < B[min(t, e)] / B[a], plus=y > x.iloc[0] and not tot, m=y / x.iloc[0] - 1))
N = pd.DataFrame(rows)
for j, g in N.groupby("j"): print(f"   nach {j} Jahr(en): {len(g)} Coins | eingestellt {g.weg.mean():.0%} | > 90 % unter Hoch {g.tief.mean():.0%} | eines davon {(g.weg|g.tief).mean():.0%} | schlechter als Bitcoin {g.btc.mean():.0%} | ueber Startkurs {g.plus.mean():.0%} | typisch {g.m.median()*100:+.0f}%")
print("   je Jahrgang nach 2 Jahren:", {int(a): f"{len(g)} Coins, tot oder >90% unter Hoch {(g.weg|g.tief).mean():.0%}, schlechter als Bitcoin {g.btc.mean():.0%}" for a, g in N[N.j == 2].groupby("a")})
L = C.ffill().iloc[-1]; nochda = [s for s in K if C[s].last_valid_index() >= EN - pd.Timedelta(days=10)]; hi = C.max(); print(f"   Stand {EN:%d.%m.%Y}: noch gehandelt {len(nochda)} von {len(K)}; davon > 90 % unter Hoch {np.mean([C[s].dropna().iloc[-1] <= .1*hi[s] for s in nochda]):.0%}, > 50 % darunter {np.mean([C[s].dropna().iloc[-1] <= .5*hi[s] for s in nochda]):.0%}")
o = sqlite3.connect("file:data/onchain_historie.db?mode=ro", uri=True); rd = lambda t: pd.read_sql(f"select symbol s,datum d,wert w from {t}", o, parse_dates=["d"]).drop_duplicates(["s", "d"]).pivot(index="d", columns="s", values="w").astype(float)
SP, AD = rd("splycur"), rd("adractcnt"); AD = AD.rolling(30, min_periods=20).mean(); sy = [s for s in SP if s in C and s not in ST]; print("== N2/N3 Coins mit Menge/Adressen:", len(sy)); DT = [d for d in pd.date_range("2018-07-01", "2025-07-01", freq="6MS") if d.month in (1, 7)]; alle = []
for d in DT:
    for s in sy:
        z = d + pd.Timedelta(days=365); p0 = C[s].asof(d) if C[s].first_valid_index() <= d and C[s].last_valid_index() >= d else np.nan
        if p0 != p0: continue
        p1 = C[s][:z].dropna().iloc[-1]; g = lambda X: (X[s].asof(d) / X[s].asof(d - pd.Timedelta(days=365)) - 1) if s in X and X[s].first_valid_index() is not None and X[s].first_valid_index() <= d - pd.Timedelta(days=365) else np.nan; alle.append(dict(d=d, s=s, r=p1 / p0 - 1, b=B.asof(z) / B.asof(d) - 1, menge=g(SP), adr=g(AD), mom=p0 / C[s].asof(d - pd.Timedelta(days=365)) - 1))
A = pd.DataFrame(alle); A["rel"] = np.log1p(A.r.clip(lower=-.999)) - A.groupby("d").r.transform(lambda x: np.log1p(x.clip(lower=-.999)).median()); A["gb"] = A.r > A.b
for nm, sp in (("Mengenwachstum", "menge"), ("Adressenwachstum", "adr"), ("Kurs Vorjahr (Vergleich)", "mom")):
    D = A.dropna(subset=[sp]); D = D[D.groupby("d").s.transform("size") >= 12]; D["t"] = D.groupby("d")[sp].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=False)); print(f"   {nm}: {len(D)} Faelle, {D.d.nunique()} Stichtage, {D.s.nunique()} Coins")
    for t, g in D.groupby("t"): print(f"      Drittel {int(t)+1}: {sp} typisch {g[sp].median()*100:+.0f}% | naechstes Jahr typisch {g.r.median()*100:+.0f}% | besser als Coin-Mitte {(g.rel>0).mean():.0%} von {len(g)} | besser als Bitcoin {g.gb.mean():.0%} | mehr als 80 % Verlust {(g.r<=-.8).mean():.0%}")
    e = D.groupby(["d", "t"]).rel.mean().unstack(); dif = (e[0] - e[2]).dropna(); sgn = [np.mean(rg.choice([-1, 1], len(dif)) * dif) for _ in range(4000)]; print(f"      unten minus oben je Stichtag: {np.mean(dif)*100:+.0f} Punkte (log), in {(dif>0).sum()} von {len(dif)} Stichtagen besser, p {np.mean(np.abs(sgn)>=abs(dif.mean())):.2f} (Jahresfenster ueberlappen: wirklich unabhaengig nur rund {len(dif)//2})")
print("   geringstes Mengenwachstum zuletzt:", ", ".join(f"{r.s} {r.menge*100:+.0f}%" for r in A[A.d == A.d.max()].sort_values("menge").head(10).itertuples()), "| groesstes:", ", ".join(f"{r.s} {r.menge*100:+.0f}%" for r in A[A.d == A.d.max()].sort_values("menge").dropna().tail(8).itertuples()))

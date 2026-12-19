"""g6 N4: Einnahmen fuer Halter (DefiLlama, offizielle Schnittstelle, einmaliger Abruf) gegen die spaetere Entwicklung. Vorab: Nachtrag 5 (N4)"""
import json, sqlite3, time, urllib.request, pathlib, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np, pandas as pd
from g2_basis import Z
O = pathlib.Path("data/_g4/llama"); H = {"User-Agent": "python-urllib (private research)"}; g = lambda u: json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=90))
KETTE = {"ethereum": "ETH", "bsc": "BNB", "solana": "SOL", "avalanche": "AVAX", "tron": "TRX", "polygon": "POL", "near": "NEAR", "fantom": "FTM", "sonic": "S", "algorand": "ALGO", "cardano": "ADA", "injective": "INJ", "sui": "SUI", "aptos": "APT", "sei": "SEI", "arbitrum": "ARB", "optimism": "OP", "ton": "TON", "filecoin": "FIL", "hedera": "HBAR", "stellar": "XLM", "ripple": "XRP", "celo": "CELO", "cronos": "CRO", "mantle": "MNT", "berachain": "BERA", "kaia": "KAIA", "multiversx": "EGLD", "bittensor": "TAO", "chainlink-staking": "LINK", "render-network-bme": "RENDER", "hyperliquid-l1": "HYPE", "immutable-zkevm": "IMX", "akash": "AKT", "akash-network": "AKT", "monad": "MON", "ronin": "RONIN", "near-intents": "NEAR", "pyth-pro": "PYTH", "litecoin": "LTC", "bitcoin": "BTC", "dogecoin": "DOGE"}
if not (O / "reihen.json").exists():
    pr = g("https://api.llama.fi/protocols"); sid = {str(p["id"]): p for p in pr}; pa = {}
    for p in pr:
        if p.get("parentProtocol") and p.get("symbol") not in (None, "-"): pa.setdefault(p["parentProtocol"], []).append(p["symbol"].upper())
    c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True); K = {r[0] for r in c.execute("select distinct symbol from price_history_ohlc where assetklasse='krypto'")} | {"HYPE", "MORPHO", "SUPRA", "AERO", "MON", "KAS", "BRETT", "CANTON", "ASTER"}
    ueb = {"PUMP.FUN": "PUMP"}; M = {}
    for x in json.load(open(O / "overview.json"))["dailyHoldersRevenue"]:
        if not (x.get("totalAllTime") or 0) > 0: continue
        s = KETTE.get(x["slug"]) or (sid.get(str(x.get("defillamaId")), {}).get("symbol") or "").upper()
        if (not s or s == "-") and x.get("parentProtocol") in pa: s = max(set(pa[x["parentProtocol"]]), key=pa[x["parentProtocol"]].count)
        if s in K: M.setdefault(s, []).append(x["slug"])
    L = [(s, l) for s, v in M.items() for l in v]; print("Coins mit Reihe:", len(M), "Abrufe:", len(L), flush=True)
    def hole(a):
        for k in range(4):
            try: return a[0], a[1], g(f"https://api.llama.fi/summary/fees/{a[1]}?dataType=dailyHoldersRevenue").get("totalDataChart") or []
            except Exception as e: time.sleep(3 * (k + 1)); f = str(e)[:80]
        return a[0], a[1], f
    with ThreadPoolExecutor(3) as ex: res = list(ex.map(hole, L))
    print("gescheitert:", [(a, b, c_) for a, b, c_ in res if isinstance(c_, str)][:10]); json.dump([r for r in res if not isinstance(r[2], str)], open(O / "reihen.json", "w"))
RR = {}
for s, l, d in json.load(open(O / "reihen.json")):
    if d: x = pd.Series([float(v or 0) for _, v in d], pd.to_datetime([t for t, _ in d], unit="s").normalize()); RR.setdefault(s, []).append(x[~x.index.duplicated()])
tage = pd.date_range("2020-01-01", "2026-09-20"); E = pd.DataFrame({s: sum(x.reindex(tage).fillna(0) for x in v) for s, v in RR.items()}); E = E.clip(upper=E.rolling(90, min_periods=20).median() * 25 + 1e5); J = E.rolling(90, min_periods=60).sum() * 365 / 90
c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True); q = pd.read_sql("select symbol s,date d,close c from price_history_ohlc where assetklasse='krypto'", c, parse_dates=["d"]).drop_duplicates(["s", "d"]); C = q.pivot(index="d", columns="s", values="c").astype(float); C = C.where(C > 0); B = Z["Bitcoin"]; B = B[~B.index.duplicated()].reindex(C.index).ffill(); from g6_nutzen_stabil import ST
K = [s for s in C if s not in ST]; rg = np.random.default_rng(52); rows = []
for h in (180, 365):
    for d in pd.date_range("2021-01-01", "2026-07-01", freq="QS"):
        z = d + pd.Timedelta(days=h)
        if z > C.index.max(): continue
        p0 = C.loc[d]; ok = [s for s in K if p0[s] == p0[s]]; p1 = C[ok][:z].ffill().iloc[-1]; r = p1 / p0[ok] - 1; lr = np.log1p(r.clip(lower=-.999)); b = B[z] / B[d] - 1
        for s in ok: rows.append((h, d, s, r[s], lr[s] - lr.median(), r[s] > b, J[s].asof(d) if s in J else 0.))
A = pd.DataFrame(rows, columns="h d s r rel gb ein".split()); A["A"] = A.ein >= 1e6
for h, D in A.groupby("h"):
    for per, u in (("gesamt", D), ("2021-22", D[D.d < "2023"]), ("ab 2023", D[D.d >= "2023"])):
        a, b = u[u.A], u[~u.A]
        if len(a) < 10: continue
        print(f"   {h} T {per:8s}: mit Einnahmen {len(a)} Faelle/{a.s.nunique()} Coins/{a.d.nunique()} Stichtage: typisch {a.r.median()*100:+.0f}%, besser als Coin-Mitte {(a.rel>0).mean():.0%}, besser als Bitcoin {a.gb.mean():.0%}, > 80 % Verlust {(a.r<=-.8).mean():.0%} || ohne {len(b)}: {b.r.median()*100:+.0f}%, {(b.rel>0).mean():.0%}, {b.gb.mean():.0%}, {(b.r<=-.8).mean():.0%}")
    T = D.pivot_table(index="d", columns="s", values="rel"); G = D.pivot_table(index="d", columns="s", values="A", aggfunc="max").reindex_like(T).fillna(0).astype(bool); V = T.to_numpy(); M_ = G.to_numpy(); st = lambda m: np.nanmean(np.array([np.nanmean(V[i][m[i]]) - np.nanmean(V[i][~m[i]]) for i in range(len(V)) if (m[i] & ~np.isnan(V[i])).sum() >= 3])); ist = st(M_); W = []
    for _ in range(1000): W.append(st(M_[:, rg.permutation(M_.shape[1])]))
    dd = np.array([np.nanmean(V[i][M_[i]]) - np.nanmean(V[i][~M_[i]]) for i in range(len(V)) if (M_[i] & ~np.isnan(V[i])).sum() >= 3]); print(f"      Vorsprung je Stichtag {ist*100:+.0f} Punkte (log), in {(dd>0).sum()} von {len(dd)} Stichtagen; Zufallszuordnung p {np.mean(np.abs(W)>=abs(ist)):.3f}")
WL = "BTC ETH SOL MORPHO UNI IMX SEI SUI XDC BRETT IO TAO SUPRA VIRTUAL LINK AERO QNT HYPE HBAR ASTER AVAX INJ RENDER NEAR KAIA BIO MON APT FLOKI ALGO PLUME KAS W CANTON S ONDO AKT TURBO GRIFFAIN AIOZ CAT BEAMX MORPHO XLM BNB KAITO XNO".split(); l = J.iloc[-5]; J2 = {s: l.get(s, np.nan) for s in dict.fromkeys(WL)}; print("   Einnahmen fuer Halter je Jahr (Stand Sept.):", {s: (f"{v/1e6:.1f} Mio" if v == v and v > 5e4 else "keine erfasst") for s, v in J2.items()})

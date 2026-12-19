"""g6 Bestandsaufnahme heute: Coins mit messbarer Nutzung (E-328, Nachtrag 6/7). Tatsachen, keine Empfehlung und kein Rang fuer Signale."""
import json, sqlite3, urllib.request, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
H = {"User-Agent": "python-urllib (private research)"}; g = lambda u: json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=60)); L = lambda f: json.load(open(f"data/_g4/llama/{f}.json"))
t = pd.date_range("2024-01-01", "2026-12-18")
def lies(f):
    R = {}
    for s, l, d in L(f):
        if d: x = pd.Series([max(float(v or 0), 0) for _, v in d], pd.to_datetime([a for a, _ in d], unit="s").normalize()); R.setdefault(s, []).append(x[~x.index.duplicated()].reindex(t))
    return pd.DataFrame({s: pd.concat(x, axis=1).sum(axis=1, min_count=1) for s, x in R.items()})
G, E = lies("gebuehren"), lies("reihen"); j = lambda X, a, b: X[a:b].mean() * 365 / 1e6; g90, g90v = j(G, "2026-09-20", "2026-12-18"), j(G, "2025-09-20", "2025-12-18"); e90 = j(E, "2026-09-20", "2026-12-18")
px = {x["symbol"]: float(x["price"]) for x in g("https://data-api.binance.vision/api/v3/ticker/price")}; nb = sqlite3.connect("file:data/_g4/nb/nb_2026-12-19.db?mode=ro", uri=True); um = pd.read_sql("select symbol s,datum d,wert w from umlaufmenge", sqlite3.connect("file:data/umlaufmenge_cg.db?mode=ro", uri=True), parse_dates=["d"]).drop_duplicates(["s", "d"]).pivot(index="d", columns="s", values="w"); pc = pd.read_sql("select symbol s,market_cap_usd m,fetched_at f from price_cache where market_cap_usd>0 order by f", nb).drop_duplicates("s", keep="last").set_index("s").m
mp = {}; [mp.__setitem__(p["symbol"].upper(), max(mp.get(p["symbol"].upper(), 0), p.get("mcap") or 0)) for p in L("protocols") if p.get("symbol") and p.get("mcap")]
C = pd.read_sql("select symbol s,date d,close c from price_history_ohlc where assetklasse='krypto'", sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True), parse_dates=["d"]).drop_duplicates(["s", "d"]).pivot(index="d", columns="s", values="c"); kat = {r[0] for r in nb.execute("select symbol from bitpanda_katalog where gruppe in ('coin','token')")}; NH = pd.read_sql("select symbol s,date d,close c from price_history_ohlc where currency='USD'", nb, parse_dates=["d"]).drop_duplicates(["s", "d"]).pivot(index="d", columns="s", values="c"); wl = set(NH)
r = []
for s in sorted(set(G) | set(E)):
    p = px.get(s + "USDT") or (NH[s].dropna().iloc[-1] if s in NH else np.nan); m = mp.get(s) or 0
    if not m and s in um and p == p: m = um[s].dropna().iloc[-1] * p
    if not m: m = pc.get(s, np.nan)
    mw = (um[s].dropna().iloc[-1] / um[s].dropna().iloc[0] - 1) if s in um and um[s].notna().sum() > 300 else np.nan; h = max(C[s].max() if s in C else 0, NH[s].max() if s in NH else 0) or np.nan; p3 = C[s].get(pd.Timestamp("2026-09-20"), np.nan) if s in C else (NH[s].get(pd.Timestamp("2026-09-20"), np.nan) if s in NH else np.nan)
    r.append(dict(coin=s, gebuehren=g90.get(s, np.nan), vorjahr=g90v.get(s, np.nan), halter=e90.get(s, 0.), mcap=m / 1e6, menge=mw * 100, hoch=(p / h - 1) * 100, seit20_9=(p / p3 - 1) * 100, bitpanda=s in kat, wl=s in wl))
D = pd.DataFrame(r).set_index("coin"); D["halter_rendite"] = D.halter / D.mcap * 100; D["wachstum"] = (D.gebuehren / D.vorjahr - 1) * 100; D = D[(D.gebuehren >= 5) | (D.halter >= 1) | D.wl]; pd.set_option("display.width", 230); b = (px["BTCUSDT"] / C["BTC"][pd.Timestamp("2026-09-20")] - 1) * 100; print("Bitcoin seit 20.09.:", round(b), "% | jetzt", px["BTCUSDT"], "| Coins:", len(D)); D["netto"] = D.halter_rendite - D.menge
D = D.sort_values("gebuehren", ascending=False); D.round(1).to_csv("data/_g4/nutzung_heute.csv"); print(D[(D.gebuehren >= 5) | (D.halter >= 1)].round(1).to_string()); print("Watchlist ohne nennenswerte Gebuehren (< 1 Mio $/Jahr) oder ohne Daten:", ", ".join(f"{s} {D.gebuehren[s]:.2f}" for s in D.index if D.wl[s] and not D.gebuehren[s] >= 1), "| gar nicht in der Quelle:", sorted(s for s in wl if s in kat and s not in G and s not in E))

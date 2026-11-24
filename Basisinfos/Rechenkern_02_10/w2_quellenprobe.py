"""W-II Voranalyse: Quellenproben (je eine Abfrage, Listen/Metadaten, nichts gespeichert außer dieser Ausgabe).
Abdeckung gegen Menge b (2.435 REGEL0-Einstiege, Symbole)."""
import json, re, sys, urllib.request
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
M = r"D:\CLAUDE_Projects\SoftwareProjekte\TradingInfoTool\Basisinfos\Rechenkern_02_10\g7_stufe3_menge_b.csv"
E = pd.read_csv(M, sep=";")
syms = set(E.symbol)
print("Menge b:", len(E), "Einstiege,", len(syms), "Symbole")


def get(url, head=False):
    req = urllib.request.Request(url, method="HEAD" if head else "GET", headers={"User-Agent": "probe/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, (b"" if head else r.read())
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception as e:  # noqa
        return str(e)[:80], b""


def deckung(name, basis):
    s = {x for x in syms if x in basis}
    n = E.symbol.isin(s).sum()
    print(f"  {name}: {len(s)} von {len(syms)} Symbolen, {n} von {len(E)} Einstiegen ({100*n/len(E):.1f} %)")
    for t in ("2025-12", "2026-03", "2026-06", "2026-09"):
        pass
    return s


# 1 Upbit KRW
st, b = get("https://api.upbit.com/v1/market/all")
up = {m["market"].split("-")[1] for m in json.loads(b) if m["market"].startswith("KRW-")} if st == 200 else set()
print("Upbit market/all:", st, len(up), "KRW-Märkte")
s_up = deckung("Upbit KRW", up)
st, b = get("https://api.upbit.com/v1/candles/days?market=KRW-ARB&to=2025-12-02T00:00:00&count=1")
print("  Upbit Tageskerze KRW-ARB vor 2025-12-02:", st, b[:160])
st, b = get("https://api.upbit.com/v1/candles/minutes/60?market=KRW-ARB&to=2025-12-02T00:00:00&count=1")
print("  Upbit Stundenkerze KRW-ARB vor 2025-12-02:", st, b[:160])

# 2 Bithumb KRW
st, b = get("https://api.bithumb.com/v1/market/all")
bt = {m["market"].split("-")[1] for m in json.loads(b) if m["market"].startswith("KRW-")} if st == 200 else set()
print("Bithumb market/all:", st, len(bt))
s_bt = deckung("Bithumb KRW", bt)
deckung("Upbit oder Bithumb", up | bt)

# 3 Coinbase USD
st, b = get("https://api.exchange.coinbase.com/products")
cb = {p["base_currency"] for p in json.loads(b) if p.get("quote_currency") in ("USD", "USDC", "USDT")} if st == 200 else set()
print("Coinbase products:", st, len(cb))
deckung("Coinbase USD", cb)
st, b = get("https://api.exchange.coinbase.com/products/ARB-USD/candles?granularity=3600&start=2025-12-01T00:00:00Z&end=2025-12-01T03:00:00Z")
print("  Coinbase Stundenkerzen ARB-USD 2025-12-01:", st, b[:160])

# 4 Binance UM-Perpetuals (bookDepth-Archiv)
st, b = get("https://fapi.binance.com/fapi/v1/exchangeInfo")
um = set()
if st == 200:
    for s in json.loads(b)["symbols"]:
        if s.get("contractType") == "PERPETUAL" and s.get("quoteAsset") == "USDT":
            um.add(re.sub(r"^1000+", "", s["baseAsset"]))
print("Binance UM exchangeInfo:", st, len(um), "USDT-Perps (laufend)")
deckung("Binance UM-Perp (laufend gelistet)", um)
for sym, tag in (("ARBUSDT", "2025-12-02"), ("ARBUSDT", "2026-10-15"), ("BEAMXUSDT", "2026-10-15"), ("ARBUSDT", "2026-11-20")):
    u = f"https://data.binance.vision/data/futures/um/daily/bookDepth/{sym}/{sym}-bookDepth-{tag}.zip"
    print(f"  bookDepth {sym} {tag}: HEAD", get(u, head=True)[0])
for sym, tag in (("ARBUSDT", "2026-10-15"),):
    u = f"https://data.binance.vision/data/futures/um/daily/metrics/{sym}/{sym}-metrics-{tag}.zip"
    print(f"  metrics {sym} {tag}: HEAD", get(u, head=True)[0])

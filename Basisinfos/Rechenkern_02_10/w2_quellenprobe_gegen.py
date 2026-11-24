"""Gegenprüfung W-II: ist gleicher Ticker dieselbe Münze? Preisverhältnis Korea/Coinbase gegen Binance (aktuell, je eine Sammelabfrage)."""
import json, random, re, sys, urllib.request
import numpy as np, pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
E = pd.read_csv(r"D:\CLAUDE_Projects\SoftwareProjekte\TradingInfoTool\Basisinfos\Rechenkern_02_10\g7_stufe3_menge_b.csv", sep=";")
syms = set(E.symbol)
g = lambda u: json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "probe/1.0"}), timeout=40).read())

bn = {}
for t in g("https://fapi.binance.com/fapi/v1/ticker/price"):
    s = t["symbol"]
    if s.endswith("USDT"):
        b = s[:-4]; m = re.match(r"^(1000+)(.*)$", b)
        if m: bn.setdefault(m.group(2), float(t["price"]) / int(m.group(1)))
        else: bn[b] = float(t["price"])
for t in g("https://api.binance.com/api/v3/ticker/price"):
    s = t["symbol"]
    if s.endswith("USDT") and float(t["price"]) > 0:
        bn.setdefault(s[:-4], float(t["price"]))


def korea(name, base):
    mk = [m["market"] for m in g(base + "/v1/market/all") if m["market"].startswith("KRW-")]
    ziel = [m for m in mk if m.split("-")[1] in syms and m.split("-")[1] in bn]
    px = {}
    for i in range(0, len(ziel), 100):
        for t in g(base + "/v1/ticker?markets=" + ",".join(ziel[i:i + 100])):
            px[t["market"].split("-")[1]] = float(t["trade_price"])
    usdt = float(g(base + "/v1/ticker?markets=KRW-USDT")[0]["trade_price"])
    r = pd.Series({k: v / usdt / bn[k] for k, v in px.items()})
    aus = r[(r < 0.8) | (r > 1.25)]
    print(f"{name}: {len(r)} Symbole verglichen, Median {r.median():.4f}, P5 {r.quantile(.05):.4f}, P95 {r.quantile(.95):.4f}, "
          f"ausserhalb 0,8–1,25: {len(aus)} {dict(aus.round(3))}")
    return set(aus.index)


a1 = korea("Upbit", "https://api.upbit.com")
a2 = korea("Bithumb", "https://api.bithumb.com")
cb = [p["id"] for p in g("https://api.exchange.coinbase.com/products") if p.get("quote_currency") == "USD" and p["base_currency"] in syms and p["base_currency"] in bn]
random.seed(1); stp = random.sample(cb, min(40, len(cb)))
r = {}
for pid in stp:
    try: r[pid.split("-")[0]] = float(g(f"https://api.exchange.coinbase.com/products/{pid}/ticker")["price"]) / bn[pid.split("-")[0]]
    except Exception: pass
r = pd.Series(r); aus = r[(r < 0.8) | (r > 1.25)]
print(f"Coinbase (Stichprobe {len(r)} von {len(cb)}): Median {r.median():.4f}, P5 {r.quantile(.05):.4f}, P95 {r.quantile(.95):.4f}, ausserhalb: {len(aus)} {dict(aus.round(3))}")
bad = a1 | a2
print("Einstiege mit Korea-Ticker anderer Münze (Upbit oder Bithumb):", int(E.symbol.isin(bad).sum()))

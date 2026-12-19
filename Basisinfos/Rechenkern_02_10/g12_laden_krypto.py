"""g12 Freie Krypto-Reihen laden (E-330) nach data/_ind/krypto. bitview | markt | rest | bitfinex. Quellen und Auslegung: Indikatorenliste §8. Schreibt keine Datenbank."""
import csv, hashlib, io, json, os, sys, time, urllib.error, urllib.request as u
from datetime import date, datetime, timedelta, timezone
import pandas as pd
O = "data/_ind/krypto/"; os.makedirs(O, exist_ok=True); H = {"User-Agent": "private-research-script/1.0 (non-commercial)"}
def g(l, pause=1.2):
    for k in range(4):
        try:
            with u.urlopen(u.Request(l, headers=H), timeout=90) as r: b = r.read()
            time.sleep(pause); return b
        except urllib.error.HTTPError as e:
            if e.code != 429: raise
            time.sleep(30 * (k + 1))
    raise RuntimeError("429 " + l)
def ab(n, d, quelle):
    d.to_csv(O + n, index=False); b = open(O + n, "rb").read()
    with open("data/_ind/herkunft.csv", "a", newline="", encoding="utf-8") as f: csv.writer(f).writerow(["krypto/" + n, quelle, time.strftime("%Y-%m-%d %H:%M"), len(b), hashlib.sha256(b).hexdigest()[:16], 200, f"{len(d)} Zeilen"])
    print(n, len(d), "Zeilen", flush=True)
BV = "lth_supply lth_supply_share supply_in_loss_share sopr_24h adjusted_sopr_24h sopr_1m lth_sopr_1m sth_sopr_1m sth_realized_price sth_mvrv lth_mvrv mvrv mvrv_z puell_multiple realized_cap realized_price realized_loss_sum_1m realized_profit_sum_1m net_realized_pnl_sum_1m balance_100_to_1k_btc_supply balance_1k_to_10k_btc_supply balance_10k_to_100k_btc_supply coindays_destroyed nupl price".split()
was = sys.argv[1]
if was == "bitview":
    R = {}
    for s in BV: j = json.loads(g(f"https://bitview.space/api/series/{s}/day1")); R[s] = pd.Series(j["data"], pd.date_range("2009-01-01", periods=len(j["data"])) + pd.Timedelta(days=j["start"]))
    d = pd.DataFrame(R); d.insert(0, "datum", d.index); ab("bitview.csv", d, "https://bitview.space/api/series/{name}/day1")
if was == "markt":
    T = []; t = date(2019, 6, 5)
    while t <= date(2026, 12, 16):
        b = g(f"https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=*&metrics=CapMrktEstUSD,PriceUSD,CapMVRVCur&frequency=1d&start_time={t}&end_time={t}&page_size=5000&ignore_unsupported_errors=true&ignore_forbidden_errors=true&format=csv", .6); T.append(pd.read_csv(io.BytesIO(b))); t += timedelta(days=7)
    d = pd.concat(T); d["time"] = d.time.str[:10]; ab("marktwert_woche.csv", d, "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics CapMrktEstUSD")
if was == "rest":
    def v(n, f):
        try: f()
        except Exception as e: print(n, "FEHLER", e, flush=True)
    def zins(): d = pd.DataFrame(json.loads(g("https://api-pub.bitfinex.com/v2/candles/trade:1D:fUSD:p2/hist?limit=10000&sort=1")), columns=["ms", "auf", "schluss", "hoch", "tief", "umsatz"]); ab("bitfinex_leihzins.csv", d, "https://api-pub.bitfinex.com/v2/candles/trade:1D:fUSD:p2/hist")
    def wiki(): ab("wikipedia.csv", pd.concat([pd.DataFrame(json.loads(g(f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{a}/daily/20150701/20261218"))["items"])[["article", "timestamp", "views"]] for a in ("Bitcoin", "Ethereum", "Cryptocurrency", "Recession", "Inflation")]), "https://wikimedia.org/api/rest_v1/metrics/pageviews")
    def korea():
        T = []; to = ""
        while True:
            j = json.loads(g("https://api.upbit.com/v1/candles/days?market=KRW-BTC&count=200" + (f"&to={to}" if to else ""), .5))
            if not j: break
            T += j; to = j[-1]["candle_date_time_utc"] + "Z"
            if len(j) < 200: break
        ab("upbit_btc.csv", pd.DataFrame(T)[["candle_date_time_utc", "trade_price"]], "https://api.upbit.com/v1/candles/days?market=KRW-BTC")
        for c in ("KRW", "USD"): d = pd.read_csv(io.BytesIO(g(f"https://data-api.ecb.europa.eu/service/data/EXR/D.{c}.EUR.SP00.A?format=csvdata&startPeriod=2013-01-01"))); ab(f"ezb_{c}.csv", d[["TIME_PERIOD", "OBS_VALUE"]], f"EZB EXR D.{c}.EUR.SP00.A")
    def etf():
        for n, p in (("btc", "bitcoin-etf-flow-all-data"), ("eth", "ethereum-etf-flow-all-data"), ("sol", "sol")): b = g(f"https://farside.co.uk/{p}/"); t = max(pd.read_html(io.BytesIO(b)), key=len); t.columns = [" ".join(map(str, c)) if isinstance(c, tuple) else str(c) for c in t.columns]; ab(f"etf_{n}.csv", t, f"https://farside.co.uk/{p}/")
    for n, f in (("Leihzins", zins), ("Wikipedia", wiki), ("Korea", korea), ("ETF", etf)): v(n, f)
if was == "bitfinex":
    for a in ("BTC",):
        T = []
        for tt in pd.date_range("2016-11-09", "2026-12-16", freq="14D"):
            z = [tt]
            for s in ("long", "short"): j = json.loads(g(f"https://api-pub.bitfinex.com/v2/stats1/pos.size:1m:t{a}USD:{s}/hist?limit=1&sort=1&start={int(tt.timestamp()*1000)}", 4.2)); z.append(j[0][1] if j else None)
            T.append(z)
        ab(f"bitfinex_positionen_{a}.csv", pd.DataFrame(T, columns=["datum", "long", "short"]), "https://api-pub.bitfinex.com/v2/stats1/pos.size:1m")

import json, sqlite3, sys, urllib.request
import pandas as pd, numpy as np
sys.stdout.reconfigure(encoding="utf-8")
R = r"D:\CLAUDE_Projects\SoftwareProjekte\TradingInfoTool"
E = pd.read_csv(R + r"\Basisinfos\Rechenkern_02_10\g7_stufe3_menge_b.csv", sep=";")
d = pd.to_datetime(E.stunde) - pd.to_datetime(E.signalstunde)
print("stunde - signalstunde:", d.value_counts().to_dict())
# Zeitkonvention: ertrag24 aus close(stunde) -> close(stunde+24)?
Z = pd.read_csv(R + r"\data\_g7\regel0\stufe3_zielgroesse_b.csv", sep=";").dropna(subset=["ertrag24"])
con = sqlite3.connect("file:%s?mode=ro" % (R + r"\data\_g7\kurse\stundenkurse.db").replace("\\", "/"), uri=True)
ok = n = 0
for _, r in Z.sample(40, random_state=1).iterrows():
    k = dict(con.execute("SELECT stunde, close FROM stundenkurse WHERE symbol=? AND stunde IN (?,?)",
                         (r.symbol, r.stunde, str(pd.Timestamp(r.stunde) + pd.Timedelta(hours=24))[:16])).fetchall())
    if len(k) == 2:
        n += 1; v = list(k.values()); ok += abs(k[max(k)] / k[min(k)] - 1 - r.ertrag24) < 1e-9
print("ertrag24 = close(stunde+24)/close(stunde)-1 auf Spot-Stichprobe:", ok, "von", n)
print("stunde-Format Beispiel:", con.execute("SELECT stunde FROM stundenkurse LIMIT 1").fetchone())
# (B) Symbol-Tage
E["tag_sig"] = E.signalstunde.str[:10]
print("Symbol-Tage der Signalstunde (alle Menge b):", E[["symbol", "tag_sig"]].drop_duplicates().shape[0])
g = lambda u: json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "probe/1.0"}), timeout=30).read())
print("Coinbase USDT-USD:", [p["id"] for p in g("https://api.exchange.coinbase.com/products") if p["id"] == "USDT-USD"])
c = g("https://api.exchange.coinbase.com/products/USDT-USD/candles?granularity=3600&start=2025-12-01T00:00:00Z&end=2025-12-13T11:00:00Z")
print("  Coinbase 300er-Fenster:", len(c), "Kerzen, erste Zeit", pd.to_datetime(c[-1][0], unit="s"))
for name, base in (("Upbit", "https://api.upbit.com"),):
    k = g(base + "/v1/candles/minutes/60?market=KRW-USDT&to=2025-12-02T20:00:00Z&count=200")
    print(f"  {name} KRW-USDT count=200 to=...20:00Z: {len(k)} Kerzen, juengste utc {k[0]['candle_date_time_utc']} kst {k[0].get('candle_date_time_kst')}")
for q in ("to=2025-12-02T20:00:00Z", "to=2025-12-02%2020:00:00"):
    k = g("https://api.bithumb.com/v1/candles/minutes/60?market=KRW-USDT&" + q + "&count=200")
    print("  Bithumb KRW-USDT", q, ":", (len(k), k[0]["candle_date_time_utc"]) if isinstance(k, list) else k)

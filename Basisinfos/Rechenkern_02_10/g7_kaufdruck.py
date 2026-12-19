"""g7 Kaufdruck am Binance-Spot (E-329): Kaeufe minus Verkaeufe der aktiven Seite in % des Umsatzes. Live von data-api.binance.vision, nur Beschreibung."""
import json, urllib.request as u, pandas as pd
g = lambda x: json.load(u.urlopen(u.Request(x, headers={"User-Agent": "python-urllib"}), timeout=60)); heute = pd.Timestamp.now("UTC").tz_localize(None).normalize()
for s in ("BTCUSDT", "ETHUSDT", "SOLUSDT"):
    k = pd.DataFrame(g(f"https://data-api.binance.vision/api/v3/klines?symbol={s}&interval=1d&limit=1000")).astype(float); k.index = pd.to_datetime(k[0], unit="ms"); k = k[k.index < heute]; q, n = k[7], 2 * k[10] - k[7]
    r = (n.rolling(14).sum() / q.rolling(14).sum()).rank(pct=True); w = (n[-49:].resample("W").sum() / q[-49:].resample("W").sum() * 100)
    print(s, "Stand", k.index[-1].date(), "| je Woche %", " ".join(f"{i:%d.%m.}:{v:+.1f}" for i, v in w.items()), "| 14 Tage", f"{n[-14:].sum()/q[-14:].sum()*100:+.1f} %", "Rang in 1.000 Tagen", round(r.iloc[-1], 2))

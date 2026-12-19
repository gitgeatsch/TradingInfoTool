"""g2 Konzeptpruefung - gemeinsame Daten. Rohreihen aus g1_daten (nur der Teil vor den Formen, ohne Schreiben), Bodenmass q wie p87d."""
import os, sqlite3, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
_t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "g1_daten.py"), encoding="utf-8").read(); _n = {}; exec(_t[:_t.index("# Formen:")], _n)
IND = {k: v[0].astype(float) for k, v in _n["IND"].items()}; ART = {k: v[1] for k, v in _n["IND"].items()}; Z = _n["Z"]; ENDE = _n["ENDE"]
HALV = [pd.Timestamp(x) for x in ("2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20")]


def bodenmass(a):
    """q aus p87d: Mittel der Perzentile MVRV, Rueckgang/Schwankung, Kurs/200-Wochen. Nach 04.10.2026 MVRV mit festem Realized Price fortgeschrieben."""
    c = pd.read_sql("select tag,PriceUSD k,CapMVRVCur m from tag where asset=?", sqlite3.connect("file:data/_spot/coinmetrics.db?mode=ro", uri=True), params=[a], parse_dates=["tag"]).set_index("tag")
    p = Z[{"btc": "Bitcoin", "eth": "Ethereum"}[a]].asfreq("D").ffill(); rp = (c.k / c.m).reindex(p.index).ffill(); mv = p / rp; s0 = "2013-01-01" if a == "btc" else str(p.index[0].date())
    pct = lambda x: x[x.index >= s0].expanding(min_periods=365).rank(pct=True).reindex(p.index)
    v = np.log(p).diff().rolling(365, min_periods=300).std() * np.sqrt(365); t = [pct(mv), 1 - pct(-(p / p.cummax() - 1) / v), pct(p / p.rolling(1400, min_periods=1400).mean())]
    n = sum(x.notna().astype(int) for x in t); return p, (sum(x.fillna(0) for x in t) / n).where(n >= 2), mv, rp
def trend(p, tage=(30, 91, 182, 365)): l = np.log(p); t = sum((l > l.shift(x)).astype(float) for x in tage) / 4; t[l.shift(tage[-1]).isna()] = np.nan; return t

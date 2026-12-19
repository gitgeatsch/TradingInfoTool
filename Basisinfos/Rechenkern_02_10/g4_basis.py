"""g4 gemeinsame Kurse je Anlageklasse auf Geschaeftstagen (ohne Vorgriff, ETF ohne Ausschuettungen)."""
import sqlite3, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from g2_basis import Z, ENDE, _n
F = _n["F"]; BD = pd.bdate_range("1990-01-01", ENDE); _c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True)
def bt(s): return s[~s.index.duplicated()].reindex(s.index.union(BD)).ffill(limit=7).reindex(BD)
def etf(s): q = pd.read_sql("select date,close from price_history_ohlc where symbol=? order by date", _c, params=[s], parse_dates=["date"]); return bt(q.drop_duplicates("date", keep="last").set_index("date").close)
f = lambda k: bt(F[k]); _r = [bt(Z["Bitcoin"])]
CASH = (1 + F["FEDFUNDS"].reindex(BD.union(F["FEDFUNDS"].index)).ffill().reindex(BD).shift(1) / 100 / 252).cumprod(); _d = pd.concat([etf(s).pct_change(fill_method=None) for s in ("XLP", "XLU", "XLV")], axis=1).mean(axis=1, skipna=False)
def kette(a, b): r = np.log(a).diff().combine_first(np.log(b).diff()); s = r.first_valid_index(); return np.exp(r[s:].fillna(0).cumsum()).reindex(BD).where(a.notna() | b.notna())
P = pd.DataFrame({"Cash": CASH, "Anleihen 10J": bt(Z["Staatsanleihen USA 10J"]), "Dollar": f("DTWEXBGS"), "Gold": etf("GLD"), "Rohstoffe breit": etf("DBC"), "Oel": bt(Z["Oel WTI"]), "US-Aktien": etf("SPY"), "Nasdaq": f("NASDAQCOM"), "Halbleiter/KI": etf("SMH"), "US gleichgewichtet": etf("RSP"), "Defensive Branchen": (1 + _d).cumprod().where(_d.notna()),
     "Energieaktien": etf("XLE"), "Welt-Aktien": etf("VT"), "Schwellenlaender": etf("EEM"), "Bitcoin": bt(Z["Bitcoin"]), "Ethereum": bt(Z["Ethereum"]), "Altcoins": bt(Z["Altcoins (Schnitt)"])})
L = np.log(P.where(P > 0)); R = L.diff()

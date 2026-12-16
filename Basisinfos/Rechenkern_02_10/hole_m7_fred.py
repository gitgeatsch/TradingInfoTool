"""Einmaliger Abruf der Reihen fuer M §7 (Geldpolitik/Risikoappetit) ueber die FRED-API des Projekts - Schreiber von data/_ra/m7_fred.csv.
    python Basisinfos/Rechenkern_02_10/hole_m7_fred.py
Gelaufen am 16.12.2026. FRED ist GRUEN (M §4.1), kostenfrei, offizielle API; Schluessel aus .env (FRED_API_KEY), wie im Betrieb.
Rechte Dritter je Reihe (vor jedem Betriebseinsatz pruefen): OECD (IRSTCI01*, IRSTCB01*), Bank of England (IUDSOIA, BOERUKM),
Cboe (VIXCLS), Moody's (BAA10Y), IMF (INTDSRCNM193N); amtlich frei: Fed (DFEDTAR, DFEDTARU), EZB (ECBDFR).
Geholt, aber NICHT verwendet (enden frueh): BOERUKM (bis 2017), IRSTCB01JPM156N, IRSTCB01CNM156N (bis 2023).
"""
import os
import time

import pandas as pd
import requests
from dotenv import load_dotenv

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
load_dotenv(".env")
REIHEN = ["ECBDFR", "IRSTCI01JPM156N", "IRSTCI01GBM156N", "IRSTCI01CHM156N", "DFEDTARU", "DFEDTAR", "VIXCLS", "BAA10Y",
          "INTDSRCNM193N", "IRSTCB01JPM156N", "IRSTCB01CNM156N", "BOERUKM", "IUDSOIA"]
zeilen = []
for s in REIHEN:
    r = requests.get("https://api.stlouisfed.org/fred/series/observations",
                     params={"series_id": s, "api_key": os.environ["FRED_API_KEY"], "file_type": "json", "observation_start": "1985-01-01"},
                     timeout=60)
    r.raise_for_status()
    zeilen += [(s, o["date"], float(o["value"])) for o in r.json()["observations"] if o["value"] not in (".", "")]
    time.sleep(0.5)
pd.DataFrame(zeilen, columns=["reihe", "datum", "wert"]).to_csv(os.path.join("data", "_ra", "m7_fred.csv"), index=False)

"""Einmaliger Abruf der Reihen fuer den M-Rest (Wirkungsbild nachpruefen, Empfindlichkeit je Asset) ueber die FRED-API des Projekts -
Schreiber von data/_ra/m9_fred.csv und data/_ra/m9_cpi_termine.csv.
    python Basisinfos/Rechenkern_02_10/hole_m9_fred.py
Gelaufen am 16.12.2026. FRED ist GRUEN (M §4.1), kostenfrei, offizielle API; Schluessel aus .env (FRED_API_KEY), wie im Betrieb;
derselbe Weg wie hole_m7/m8 (robots.txt und Bedingungen dort geprueft). Hart geschnitten am 30.11.2026. Nur lokal, nie committen.
Rechte Dritter je Reihe (vor jedem Betriebseinsatz pruefen): Nikkei (NIKKEI225), Cboe (VIXCLS), Coinbase (CBBTCUSD, CBETHUSD),
S&P Dow Jones (SP500, nur rund 10 Jahre), OECD (IRLTLT01ITM156N); amtlich frei: Fed H.10 (DEX*), BLS (CPI-Termine, release 10).
"""
import os
import time

import pandas as pd
import requests
from dotenv import load_dotenv

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
load_dotenv(".env")
REIHEN = ["NIKKEI225", "VIXCLS", "CBBTCUSD", "CBETHUSD", "DEXSZUS", "DEXUSEU", "DEXUSUK", "DEXCHUS", "IRLTLT01ITM156N", "SP500"]
SCHNITT = "2026-11-30"
zeilen, fehlt = [], []
for s in REIHEN:
    par = {"series_id": s, "api_key": os.environ["FRED_API_KEY"], "file_type": "json", "observation_start": "1990-01-01",
           "observation_end": SCHNITT}
    r = requests.get("https://api.stlouisfed.org/fred/series/observations", params=par, timeout=60)
    if r.status_code != 200:
        fehlt.append(f"{s}: HTTP {r.status_code}")
        continue
    obs = [(s, o["date"], float(o["value"])) for o in r.json()["observations"] if o["value"] not in (".", "")]
    if not obs:
        fehlt.append(f"{s}: leer")
    zeilen += obs
    time.sleep(0.5)
pd.DataFrame(zeilen, columns=["reihe", "datum", "wert"]).to_csv(os.path.join("data", "_ra", "m9_fred.csv"), index=False)
# CPI-Veroeffentlichungstage (BLS, FRED release 10), 2023 bis zum Schnitt
par = {"release_id": 10, "api_key": os.environ["FRED_API_KEY"], "file_type": "json", "realtime_start": "2023-01-01",
       "realtime_end": SCHNITT, "include_release_dates_with_no_data": "false", "limit": 1000}
r = requests.get("https://api.stlouisfed.org/fred/release/dates", params=par, timeout=60)
if r.status_code == 200:
    d = [x["date"] for x in r.json().get("release_dates", []) if "2023-01-01" <= x["date"] <= SCHNITT]
    pd.DataFrame({"datum": sorted(set(d))}).to_csv(os.path.join("data", "_ra", "m9_cpi_termine.csv"), index=False)
else:
    fehlt.append(f"CPI-Termine: HTTP {r.status_code}")
print("geholt:", len(zeilen), "Zeilen; fehlt:", fehlt)

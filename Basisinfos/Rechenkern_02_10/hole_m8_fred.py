"""Einmaliger Abruf der Reihen fuer M §8 (Vor- und Nachlaeufer) ueber die FRED-API des Projekts - Schreiber von data/_ra/m8_fred.csv.
    python Basisinfos/Rechenkern_02_10/hole_m8_fred.py
Gelaufen am 16.12.2026. FRED ist GRUEN (M §4.1), kostenfrei, offizielle API; Schluessel aus .env (FRED_API_KEY), wie im Betrieb.
Eingestellt (enden 2022-11): EA19-, CHE- und OECD-gesamt-CLI; EA20 gibt es bei FRED nicht - Eurozone daher ueber DEU/FRA/ITA.
Nicht vorhandene oder eingestellte Reihen werden uebersprungen und in data/_ra/m8_fred_fehlt.txt vermerkt.
Zwei Ablagen: m8_fred.csv = heutiger Stand (Historie, rueckwirkend revidiert); m8_fred_stand3011.csv = Echtzeitstand am 30.11.2026
(ALFRED; fuer "Stand am 30.11." - ohne Revisionen nach dem Schnitt). Beide nur lokal, nie committen (Drittdaten).
Rechte Dritter je Reihe (vor jedem Betriebseinsatz pruefen): OECD (*LOLITO*, IRLTLT01*), IMF (PCOPPUSDM), Chicago Fed (NFCI),
St. Louis Fed (STLFSI4), Nasdaq (NASDAQCOM), NBER (USREC), EIA (DCOILWTICO); amtlich frei: Fed/US-Treasury/US-Arbeitsstatistik
(Bureau of Labor Statistics)/BEA/Census (uebrige, auch SAHMREALTIME als Fed-Ableitung).
"""
import os
import time

import pandas as pd
import requests
from dotenv import load_dotenv

os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
load_dotenv(".env")
REIHEN = [
    # USA Zinskurve und Zinsen
    "T10Y3M", "T10Y2Y", "DGS10", "DGS2", "FEDFUNDS",
    # USA Konjunktur: Vor-, Gleich-, Nachlaeufer
    "USREC", "SAHMREALTIME", "UNRATE", "ICSA", "PERMIT", "INDPRO", "PAYEMS", "AWHMAN", "NEWORDER",
    # Inflation
    "CPIAUCSL", "CPILFESL", "PCEPILFE", "T10YIE",
    # Geld, Kredit, Finanzbedingungen
    "M2SL", "NFCI", "STLFSI4", "BUSLOANS", "WALCL",
    # Maerkte
    "NASDAQCOM", "DTWEXBGS", "PCOPPUSDM",
    # OECD-Fruehindikatoren (CLI) je Region, und Langfristzinsen
    "USALOLITOAASTSAM", "EA19LOLITOAASTSAM", "JPNLOLITOAASTSAM", "CHNLOLITOAASTSAM", "GBRLOLITOAASTSAM",
    "CHELOLITOAASTSAM", "OECDLOLITOAASTSAM", "G7LOLITOAASTSAM", "DEULOLITOAASTSAM", "FRALOLITOAASTSAM", "ITALOLITOAASTSAM",
    "INDLOLITOAASTSAM", "BRALOLITOAASTSAM", "KORLOLITOAASTSAM", "MEXLOLITOAASTSAM", "ZAFLOLITOAASTSAM", "IDNLOLITOAASTSAM",
    "TURLOLITOAASTSAM", "IRLTLT01EZM156N", "IRLTLT01JPM156N", "IRLTLT01GBM156N", "IRLTLT01DEM156N",
    # nach der Regelpruefung 16.12. ergaenzt: US-Kreditumfrage, Nettoliquiditaet, Yen, Oel
    "DRTSCILM", "WTREGEN", "RRPONTSYD", "DEXJPUS", "DCOILWTICO",
]
# Echtzeitstand: dieselben Reihen so, wie sie am 30.11.2026 bekannt waren (ALFRED, realtime_start = realtime_end = 30.11.)
STAND = "2026-11-30"
zeilen, stand, fehlt = [], [], []
for s in REIHEN:
    for ziel, extra in ((zeilen, {}), (stand, {"realtime_start": STAND, "realtime_end": STAND, "observation_start": "2015-01-01"})):
        par = {"series_id": s, "api_key": os.environ["FRED_API_KEY"], "file_type": "json", "observation_start": "1960-01-01",
               "observation_end": STAND}
        par.update(extra)
        r = requests.get("https://api.stlouisfed.org/fred/series/observations", params=par, timeout=60)
        if r.status_code != 200:
            fehlt.append(f"{s} {'Stand 30.11.' if extra else 'heute'}: HTTP {r.status_code}")
            continue
        obs = [(s, o["date"], float(o["value"])) for o in r.json()["observations"] if o["value"] not in (".", "")]
        if not obs:
            fehlt.append(f"{s} {'Stand 30.11.' if extra else 'heute'}: leer")
        ziel += obs
        time.sleep(0.5)
pd.DataFrame(zeilen, columns=["reihe", "datum", "wert"]).to_csv(os.path.join("data", "_ra", "m8_fred.csv"), index=False)
pd.DataFrame(stand, columns=["reihe", "datum", "wert"]).to_csv(os.path.join("data", "_ra", "m8_fred_stand3011.csv"), index=False)
with open(os.path.join("data", "_ra", "m8_fred_fehlt.txt"), "w", encoding="utf-8") as f:
    f.write("\n".join(fehlt) + "\n")
print("geholt:", len(zeilen), "Zeilen; fehlt:", fehlt)

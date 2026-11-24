"""W-II L-A — ZWEITER WEG für das Merkmal x_A (Vorabfestlegung W-II §2, §9). Unabhängig von w2_lade_preisabstand.py:
eigenes Einlesen der Rohantworten (datetime statt pandas-Zeitstempel), Binance-Schluss per eigener SQL-Abfrage je Fenster,
Abgleich über Wörterbücher statt reindex, Median per statistics. Kein Netz, kein Ertrag.

    python w2_preisabstand_gegen.py
"""
import json
import math
import os
import sqlite3
import statistics
import sys
from datetime import datetime, timedelta, timezone

import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
HIER = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HIER))
AB = os.path.join(PROJ, "data", "_w2", "preisabstand")
ROH = os.path.join(AB, "roh")
KOPIE = os.path.join(PROJ, "data", "_g7", "kurse")
TXT = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    TXT.append(s)


def lies(b, f):
    with open(f, encoding="utf-8") as fh:
        d = json.load(fh)
    out = {}
    for k in d:
        if b == "coinbase":
            t = datetime.fromtimestamp(int(k[0]), tz=timezone.utc).replace(tzinfo=None)
            out.setdefault(t, float(k[4]))
        else:
            t = datetime.fromisoformat(k["candle_date_time_utc"])
            out.setdefault(t, float(k["trade_price"]))
    return out


def main():
    X = pd.read_csv(os.path.join(AB, "x_a.csv"), sep=";")
    fx = {b: lies(b, os.path.join(ROH, "fx_%s.json" % b)) for b in ("upbit", "bithumb", "coinbase")}
    con = {f: sqlite3.connect("file:%s?mode=ro" % os.path.join(KOPIE, f).replace("\\", "/"), uri=True)
           for f in ("stundenkurse.db", "stundenkurse_alle.db")}
    spot = {r[0] for r in con["stundenkurse.db"].execute("SELECT DISTINCT symbol FROM stundenkurse")}
    diffs, gleich_gueltig, n = [], 0, 0
    abw = []
    for _, r in X.iterrows():
        sig = datetime.strptime(r.signalstunde, "%Y-%m-%d %H:%M")
        von = sig - timedelta(hours=168)
        c = con["stundenkurse.db" if r.symbol in spot else "stundenkurse_alle.db"]
        bn = {datetime.strptime(t, "%Y-%m-%d %H:%M"): v for t, v in c.execute(
            "SELECT stunde, close FROM stundenkurse WHERE symbol=? AND stunde BETWEEN ? AND ?",
            (r.symbol, von.strftime("%Y-%m-%d %H:%M"), sig.strftime("%Y-%m-%d %H:%M"))) if v}
        devs = []
        for b in ("upbit", "bithumb", "coinbase"):
            f = os.path.join(ROH, b, "%s_%s.json" % (r.symbol, sig.strftime("%Y%m%d%H")))
            if not os.path.exists(f):
                continue
            k = lies(b, f)
            def pb(t):
                if t in k and t in fx[b] and t in bn and k[t] > 0 and fx[b][t] > 0 and bn[t] > 0:
                    return math.log(k[t] / fx[b][t] / bn[t])
                return None
            vor = [v for v in (pb(von + timedelta(hours=i)) for i in range(168)) if v is not None]
            jetzt = pb(sig)
            if jetzt is None or len(vor) < 84:
                continue
            med = statistics.median(vor)
            if abs(med) >= math.log(1.25):
                continue
            devs.append(jetzt - med)
        x2 = sum(devs) / len(devs) if devs else None
        n += 1
        g1 = not pd.isna(r.x_a)
        if g1 == (x2 is not None):
            gleich_gueltig += 1
        else:
            abw.append((r.symbol, r.signalstunde, r.x_a, x2))
        if g1 and x2 is not None:
            diffs.append(abs(r.x_a - x2))
    p("Zweiter Weg x_A: %d Einstiege · gültig gleich bei %d · abweichende Gültigkeit %d · größte Abweichung im Wert %.2e"
      % (n, gleich_gueltig, len(abw), max(diffs) if diffs else float("nan")))
    for a in abw[:10]:
        p("  abweichend:", a)
    with open(os.path.join(HIER, "w2_preisabstand_gegen.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(TXT) + "\n")


if __name__ == "__main__":
    main()

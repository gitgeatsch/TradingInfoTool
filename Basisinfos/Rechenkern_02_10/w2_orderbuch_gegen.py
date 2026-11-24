"""W-II L-B — ZWEITER WEG für das Merkmal x_B (Vorabfestlegung W-II §3, §9). Unabhängig von w2_lade_orderbuch.py:
eigenes Einlesen der Zips mit dem csv-Modul (kein pandas), Zeitfenster per datetime, Schieflage je Aufnahme aus einem
Wörterbuch {Zeitstempel: {Stufe: notional}}, Mittel per statistics. Dazu ein dritter Blick: SHA-256 einer Zufallsstichprobe
gegen die .CHECKSUM-Dateien des Archivs (frisch abgefragt). Kein Ertrag.

    python w2_orderbuch_gegen.py
"""
import csv
import hashlib
import io
import math
import os
import random
import statistics
import sys
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timedelta

sys.stdout.reconfigure(encoding="utf-8")
HIER = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HIER))
AB = os.path.join(PROJ, "data", "_w2", "bookdepth")
TXT = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    TXT.append(s)


def x_b(zpfad, sig):
    bis = sig + timedelta(hours=1)
    buch = {}
    with zipfile.ZipFile(zpfad) as z:
        with z.open(z.namelist()[0]) as fh:
            for row in csv.DictReader(io.TextIOWrapper(fh, encoding="utf-8")):
                t = datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S")
                if sig <= t < bis:
                    st = float(row["percentage"])
                    if st in (-2.0, -1.0, 1.0, 2.0):   # E-186: nur ±1/±2, die Zusatzstufe ±0,2 wird nicht gelesen
                        buch.setdefault(t, {})[int(st)] = float(row["notional"])
    werte = []
    for t, b in buch.items():
        if all(b.get(k, 0) > 0 for k in (-2, -1, 1, 2)):
            i1 = (b[-1] - b[1]) / (b[-1] + b[1])
            i2 = (b[-2] - b[2]) / (b[-2] + b[2])
            werte.append((i1 + i2) / 2)
    return (statistics.fmean(werte) if len(werte) >= 30 else None), len(werte)


def main():
    if "--nur-pruefsummen" not in sys.argv:
        zweiter_weg()
    pruefsummen()
    name = "w2_orderbuch_gegen.txt" if "--nur-pruefsummen" not in sys.argv else "w2_orderbuch_pruefsummen.txt"
    with open(os.path.join(HIER, name), "w", encoding="utf-8") as fh:
        fh.write("\n".join(TXT) + "\n")


def zweiter_weg():
    with open(os.path.join(AB, "x_b.csv"), encoding="utf-8") as fh:
        X = list(csv.DictReader(fh, delimiter=";"))
    n = gleich = 0
    abw, diffs, naufn = [], [], 0
    for r in X:
        n += 1
        x1 = float(r["x_b"]) if r["x_b"] not in ("", "nan") else None
        x2 = None
        if r["perp"]:
            sig = datetime.strptime(r["signalstunde"], "%Y-%m-%d %H:%M")
            f = os.path.join(AB, "%s-bookDepth-%s.zip" % (r["perp"], sig.strftime("%Y-%m-%d")))
            if os.path.exists(f):
                x2, na = x_b(f, sig)
                if r.get("n_aufn") not in (None, "", "nan") and int(float(r["n_aufn"])) != na:
                    naufn += 1
        if (x1 is None) == (x2 is None):
            gleich += 1
            if x1 is not None:
                diffs.append(abs(x1 - x2))
        else:
            abw.append((r["symbol"], r["signalstunde"], x1, x2))
    p("Zweiter Weg x_B: %d Einstiege · Gültigkeit gleich bei %d · abweichend %d · Zahl gültiger Aufnahmen abweichend %d · "
      "größte Abweichung im Wert %.2e" % (n, gleich, len(abw), naufn, max(diffs) if diffs else float("nan")))
    for a in abw[:10]:
        p("  abweichend:", a)



def pruefsummen():
    """Dritter Blick: Prüfsummen des Archivs, Stichprobe 40 Dateien, frisch abgefragt."""
    zips = sorted(f for f in os.listdir(AB) if f.endswith(".zip"))
    random.seed(23)
    stp = random.sample(zips, min(40, len(zips)))
    ok = 0
    for f in stp:
        perp = f.split("-bookDepth-")[0]
        url = "https://data.binance.vision/data/futures/um/daily/bookDepth/%s/%s.CHECKSUM" % (urllib.parse.quote(perp), urllib.parse.quote(f))
        soll = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "w2-gegen/1.0"}), timeout=60).read().decode().split()[0]
        ist = hashlib.sha256(open(os.path.join(AB, f), "rb").read()).hexdigest()
        ok += int(soll == ist)
        if soll != ist:
            p("  Prüfsumme abweichend:", f)
    p("Dritter Blick: SHA-256 gegen .CHECKSUM des Archivs (frisch): %d von %d stimmen" % (ok, len(stp)))


if __name__ == "__main__":
    main()

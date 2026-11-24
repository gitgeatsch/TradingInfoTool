"""W-II L-B — Formatabweichung der bookDepth-Dateien messen (Vorabfestlegung §3: abweichendes Format -> anhalten, vorlegen).
Nur das Format und das Merkmal-Umfeld (I_1 je Datei über den ganzen Tag), KEIN Ertrag, keine Signalstunde.

    python w2_orderbuch_format.py
"""
import os
import sys
import zipfile

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
HIER = os.path.dirname(os.path.abspath(__file__))
AB = os.path.join(os.path.dirname(os.path.dirname(HIER)), "data", "_w2", "bookdepth")
TXT = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    TXT.append(s)


fs = sorted(f for f in os.listdir(AB) if f.endswith(".zip"))
zeilen, bad, tot, i1 = [], 0, 0, {True: [], False: []}
for f in fs:
    with zipfile.ZipFile(os.path.join(AB, f)) as z:
        D = pd.read_csv(z.open(z.namelist()[0]))
    tag = f.split("-bookDepth-")[1][:10]
    m02 = D[D.percentage.abs() == 0.2]
    zeilen.append((f, tag, tuple(sorted(D.percentage.unique())), list(D.columns) == ["timestamp", "percentage", "depth", "notional"],
                   D.timestamp.nunique(), m02.timestamp.nunique(), m02.timestamp.min() if len(m02) else ""))
    W = D.pivot_table(index="timestamp", columns="percentage", values="depth", aggfunc="first").dropna()
    st = [s for s in (0.2, 1, 2, 3, 4, 5) if s in W]
    k = W[[-s for s in st]].to_numpy()
    v = W[st].to_numpy()
    bad += int((~((np.diff(k, axis=1) >= 0).all(1) & (np.diff(v, axis=1) >= 0).all(1))).sum())
    tot += len(W)
    N = D.pivot_table(index="timestamp", columns="percentage", values="notional", aggfunc="first").dropna()
    i1[0.2 in N].append(float(((N[-1] - N[1]) / (N[-1] + N[1])).mean()))
R = pd.DataFrame(zeilen, columns=["f", "tag", "stufen", "spalten_ok", "n_aufn", "n_aufn_02", "erste_02"])
p("Dateien %d · Spalten wie festgelegt: %d" % (len(R), int(R.spalten_ok.sum())))
for st, n in R.stufen.value_counts().items():
    p("  Stufen %s: %d Dateien" % ([float(x) for x in st], n))
X = R[R.n_aufn_02 > 0]
p("±0,2 vorhanden: %d Dateien, Tage %s – %s · früheste Aufnahme mit ±0,2: %s" % (len(X), X.tag.min(), X.tag.max(), X.erste_02.min()))
p("  letzter Tag ohne ±0,2: %s · Tage mit beiden Formaten in einer Datei: %s" % (
    R[R.n_aufn_02 == 0].tag.max(), sorted(R[(R.n_aufn_02 > 0) & (R.n_aufn_02 < R.n_aufn)].tag.unique())))
p("  je Monat Dateien mit ±0,2 / alle: " + " · ".join("%s %d/%d" % (m, int((g.n_aufn_02 > 0).sum()), len(g))
                                                     for m, g in R.groupby(R.tag.str[:7])))
p("Kumuliert (je Seite steigt die Tiefe mit dem Abstand, einschließlich ±0,2): %d Aufnahmen, davon NICHT kumuliert %d" % (tot, bad))
for k, nm in ((False, "ohne ±0,2"), (True, "mit ±0,2")):
    a = np.array(i1[k])
    p("I_1 (±1 %%) Tagesmittel je Datei %-9s n %4d · P5 %+.4f · Median %+.4f · P95 %+.4f" % (nm, len(a), *np.percentile(a, [5, 50, 95])))
with open(os.path.join(HIER, "w2_orderbuch_format.txt"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(TXT) + "\n")

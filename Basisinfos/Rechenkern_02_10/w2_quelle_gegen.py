"""ZWEITER WEG zu w2_quelle.py — unabhängig gerechnet (csv-Modul für die Mengen, eigene SQL für ertrag_s, Ränge per pandas/scipy
statt argsort, Nullwelt über einen gestapelten Rahmen statt Matrixindex, Holm über die sortierte p-Liste).
  1. Hauptmenge je Kandidat neu aus den CSV-Dateien (csv-Modul) -> gleiche Zeilen wie das Hauptwerkzeug?
  2. ertrag_s für beide Hauptmengen neu aus den Kursen (Schluss +24 h, σ 60 Tageslog-Erträge vor dem Einstiegstag) gegen B5
  3. S per Tagesschleife (scipy.stats.rankdata, höchstes x +0,5) auf einem PLATZHALTER gegen das Hauptwerkzeug
  4. Platzhalter-Nullwelt eigener Bauart: p eines Platzhalters, 2.000 Ziehungen, gegen das Hauptwerkzeug (Unterschied im Zufallsband?)
  5. Holm eigener Bauart gegen das Hauptwerkzeug auf 20.000 zufälligen p-Paaren
  6. Selbsttest G-Handel eigener Bauart (300 Ziehungen, Nullwelt 200): je Kandidat und Familie
  Ohne --messung nie das echte Merkmal gegen den Ertrag.
    python w2_quelle_gegen.py [--messung | --genau]   (--genau: Schritt 6 mit 1.000 Ziehungen, neuer Startwert)
"""
import csv
import math
import os
import sqlite3
import sys
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
from scipy.stats import rankdata

HIER = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HIER))
K = os.path.join(PROJ, "data", "_g7", "kurse")
SPERRE = os.path.join(PROJ, "data", "_g7", "regel0", "w2_quelle_MESSUNG_GELAUFEN.txt")
OUT = []


def p(s):
    print(s, flush=True); OUT.append(s)


def lies(f):
    with open(f, encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter=";"))


def menge_neu(spalte, datei):
    """Hauptmenge per csv-Modul: Merkmal endlich, ertrag_s vorhanden, Tage mit ≥ 2."""
    ziel = {(r["symbol"], r["stunde"]): r for r in lies(os.path.join(PROJ, "data", "_g7", "regel0", "stufe3_zielgroesse_b.csv"))}
    merk = {(r["symbol"], r["stunde"]): r[spalte] for r in lies(datei)}
    zeilen = []
    for r in lies(os.path.join(HIER, "g7_stufe3_menge_b.csv")):
        k = (r["symbol"], r["stunde"])
        x, z = merk.get(k, ""), ziel[k]["ertrag_s"]
        if x not in ("", "nan") and math.isfinite(float(x)) and z not in ("", "nan"):
            zeilen.append({"symbol": k[0], "stunde": k[1], "tag": ziel[k]["tag"], "x": float(x), "z": float(z)})
    je_tag = {}
    for r in zeilen:
        je_tag[r["tag"]] = je_tag.get(r["tag"], 0) + 1
    return pd.DataFrame([r for r in zeilen if je_tag[r["tag"]] >= 2]).sort_values(["tag", "symbol"]).reset_index(drop=True)


def ertrag_neu(S):
    c_mb = sqlite3.connect("file:%s?mode=ro" % os.path.join(K, "stundenkurse.db").replace("\\", "/"), uri=True)
    c_al = sqlite3.connect("file:%s?mode=ro" % os.path.join(K, "stundenkurse_alle.db").replace("\\", "/"), uri=True)
    ab = []
    for sym, g in S.groupby("symbol"):
        c = c_mb if c_mb.execute("SELECT 1 FROM stundenkurse WHERE symbol=? LIMIT 1", (sym,)).fetchone() else c_al
        rows = dict(c.execute("SELECT stunde, close FROM stundenkurse WHERE symbol=? AND stunde >= '2025-08-01'", (sym,)).fetchall())
        tage = {}
        for st_, cl in sorted(rows.items()):
            tage[st_[:10]] = cl
        tl = sorted(tage)
        for st, es in zip(g.stunde, g.z):
            t = datetime.strptime(st, "%Y-%m-%d %H:%M")
            p0, p24 = rows.get(st), rows.get((t + timedelta(hours=24)).strftime("%Y-%m-%d %H:%M"))
            kal = pd.date_range(tl[0], st[:10], freq="D")[:-1]
            werte = [tage.get(d.strftime("%Y-%m-%d"), np.nan) for d in kal]
            lr = np.diff(np.log(np.array(werte, float)))[-60:]
            sig = float(np.std(lr, ddof=1)) if len(lr) == 60 and np.all(np.isfinite(lr)) else np.nan
            neu = math.log(p24 / p0) / sig if (p0 and p24 and sig) else np.nan
            ab.append(abs(neu - es) if np.isfinite(neu) else np.inf)
    return np.array(ab)


def S_schleife(S, x):
    num = den = 0.0
    z = S.z.to_numpy()
    for _t, ix in S.groupby("tag").indices.items():
        n = len(ix); q = (rankdata(x[ix]) - 1) / (n - 1) - 0.5
        e = z[ix] - z[ix].mean()
        num += (q * e).sum(); den += (q * q).sum()
    return num / den


def S_stapel(S, X):
    """S für viele Merkmale (Zeilen von X) über einen gestapelten Rahmen und groupby-Rang."""
    m, n = X.shape
    tag = np.tile(pd.factorize(S.tag)[0], m)
    zeile = np.repeat(np.arange(m), n)
    D = pd.DataFrame({"r": zeile, "t": tag, "x": X.ravel()})
    g = D.groupby(["r", "t"]).x
    q = (g.rank(method="first").to_numpy() - 1) / (g.transform("size").to_numpy() - 1) - 0.5
    e = S.z.to_numpy() - S.groupby("tag").z.transform("mean").to_numpy()
    Q = q.reshape(m, n)
    return (Q @ e) / (Q * Q).sum(axis=1)


def null_eigen(S, x, rng, m):
    """Platzhalter eigener Bauart: Niveau je Asset als Wörterbuch, Zuordnung per rng.permutation je Ziehung, Vorzeichen je Asset."""
    syms = sorted(S.symbol.unique())
    niv = pd.Series(x).groupby(S.symbol.to_numpy()).mean()
    d = x - niv.loc[S.symbol].to_numpy()
    X = np.empty((m, len(x)))
    for i in range(m):
        neu = dict(zip(syms, niv.loc[syms].to_numpy()[rng.permutation(len(syms))]))
        vz = dict(zip(syms, rng.choice([-1.0, 1.0], size=len(syms))))
        X[i] = [neu[s] + vz[s] * dd for s, dd in zip(S.symbol, d)]
    return X


def holm_eigen(pv):
    """pv: {name: p}. Sortiert aufsteigend, Schwellen 0,05/2, 0,05/1; Abbruch beim ersten Nicht-Verwerfen."""
    r = {k: False for k in pv}
    for j, (k, v) in enumerate(sorted(pv.items(), key=lambda kv: (kv[1], kv[0]))):
        if v <= 0.05 / (len(pv) - j):
            r[k] = True
        else:
            break
    return r


def main():
    mess = "--messung" in sys.argv
    if mess and not os.path.exists(SPERRE):
        sys.exit("--messung erst NACH der Messung des Hauptwerkzeugs")
    sys.path.insert(0, HIER)
    import w2_quelle as W
    rng = np.random.default_rng(777)
    E = W.lade()
    M = {"A": menge_neu("x_a", W.XA), "B": menge_neu("x_b", W.XB)}
    for k in W.KAND:
        H = W.hauptmenge(E, W.SPALTE[k])
        gleich = set(zip(H.symbol, H.stunde)) == set(zip(M[k].symbol, M[k].stunde))
        dx = float(np.max(np.abs(H.x.to_numpy() - M[k].x.to_numpy()))) if gleich else float("nan")
        p("1  %s Hauptmenge gleich: %s (%d gegen %d) · Merkmal größte Abweichung %.1e · Tage %d · Blöcke %d" % (
            W.NAME[k], gleich, len(M[k]), len(H), dx, M[k].tag.nunique(), W.bloecke(M[k].tag)))
    for k in W.KAND:
        ab = ertrag_neu(M[k])
        p("2  %s ertrag_s neu aus den Kursen: %d Zeilen · gleich (< 1e-9) %d · größte Abweichung %.1e" % (
            W.NAME[k], len(ab), int((ab < 1e-9).sum()), float(ab.max())))
    for k in W.KAND:
        S = M[k]
        A = W.Anlage(W.hauptmenge(E, W.SPALTE[k]))
        x = S.x.to_numpy() if mess else rng.normal(size=len(S))
        s1, s2, s3 = S_schleife(S, x), float(A.S(x, S.z.to_numpy())[0]), float(S_stapel(S, x[None, :])[0])
        p("3  %s S (%s): Schleife %+.6f · Stapel %+.6f · Hauptwerkzeug %+.6f" % (W.NAME[k], "ECHTES MERKMAL" if mess else "Platzhalter",
                                                                             s1, s3, s2))
        n1 = S_stapel(S, null_eigen(S, x, rng, 2000))
        n2 = A.S(A.null_platzhalter(x, rng, 2000), S.z.to_numpy())
        p1, p2 = float((n1 >= s1).mean()), float((n2 >= s2).mean())
        se = math.sqrt(max(p1 * (1 - p1), 1e-4) / 2000 * 2)
        p("4  %s Platzhalter-Null eigener Bauart: Mitte %+.4f P95 %+.4f p %.4f · Hauptwerkzeug Mitte %+.4f P95 %+.4f p %.4f · Unterschied p %.4f (≈ %.1f SE)"
          % (W.NAME[k], n1.mean(), np.percentile(n1, 95), p1, n2.mean(), np.percentile(n2, 95), p2, abs(p1 - p2), abs(p1 - p2) / se))
    P = rng.random((20000, 2)) * 0.08
    abw = sum(holm_eigen({"A": a, "B": b}) != W.holm(a, b) for a, b in P)
    p("5  Holm eigener Bauart gegen Hauptwerkzeug auf 20.000 p-Paaren: abweichend %d" % abw)
    if not mess:
        N, Mn = (1000, 200) if "--genau" in sys.argv else (300, 200)
        if "--genau" in sys.argv:
            rng = np.random.default_rng(778)
        f = {"A": 0, "B": 0, "fam": 0}
        for _ in range(N):
            pv = {}
            for k in W.KAND:
                S = M[k]
                xg = rng.normal(size=len(S))
                s0 = S_stapel(S, xg[None, :])[0]
                pv[k] = float((S_stapel(S, null_eigen(S, xg, rng, Mn)) >= s0).mean())
                f[k] += pv[k] <= 0.025
            f["fam"] += any(holm_eigen(pv).values())
        p("6  Selbsttest G-Handel eigener Bauart (%d Ziehungen, Nullwelt %d): (A) %.1f %% · (B) %.1f %% · Familie %.1f %%  (Soll 2,5 / 2,5 / 5; "
          "Zufallsband ±%.1f / ±%.1f / ±%.1f Pp)" % (N, Mn, 100 * f["A"] / N, 100 * f["B"] / N, 100 * f["fam"] / N,
                                                        196 * math.sqrt(0.025 * 0.975 / N), 196 * math.sqrt(0.025 * 0.975 / N), 196 * math.sqrt(0.05 * 0.95 / N)))
    with open(os.path.join(HIER, "w2_quelle_gegen%s.txt" % ("_messung" if mess else "_genau" if "--genau" in sys.argv else "")), "w",
              encoding="utf-8") as f_:
        f_.write("\n".join(OUT) + "\n")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()

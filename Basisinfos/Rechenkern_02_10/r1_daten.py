# -*- coding: utf-8 -*-
"""r1_daten - Panel fuer Regel1 (Vorabfestlegung_Regel1_19_12.md). Nur lesend auf den Messbasen; schreibt data/_r1/panel.npz.
Coins: stundenkurse.db + eingestellte (eingestellt_historie.db). Stundenraster 2021-12-01 bis 2026-08-31 23:00 (UTC).
Alle Merkmale sind zum SCHLUSS der Stunde t bekannt; Tageswerte (Funding, Lage) stammen vom VORTAG oder frueher."""
import sqlite3, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd

W = Path(__file__).resolve().parents[2]; D = W / "data"
RASTER = pd.date_range("2021-12-01", "2026-08-31 23:00", freq="h"); POS = {s: i for i, s in enumerate(RASTER.strftime("%Y-%m-%d %H:%M"))}
KEIN = "('kein_krypto')"


def ro(n): return sqlite3.connect(f"file:{(D / n).as_posix()}?mode=ro", uri=True, check_same_thread=False)


def lies(db, sql): return pd.read_sql(sql, ro(db))


def lade():
    ein = "eingestellt_historie.db"; weg = set(lies(ein, f"select symbol from symbole where art in {KEIN}").symbol)
    auf = {
        "k1": ("stundenkurse.db", "select symbol,stunde,high,low,close,volumen from stundenkurse where stunde>='2021-12-01' and stunde<'2026-09-01'"),
        "k2": (ein, "select symbol,stunde,high,low,close,volumen,quelle from stundenkurse where stunde<'2026-09-01'"),
        "f1": ("richtung_historie.db", "select symbol,stunde,quelle,quote_volumen q,kauf_quote kq from fluss"),
        "f2": (ein, "select symbol,stunde,quelle,quote_volumen q,kauf_quote kq from fluss"),
        "p1": ("richtung_historie.db", "select symbol,stunde,close p from premium"), "p2": (ein, "select symbol,stunde,close p from premium"),
        "t1": ("terminmarkt_historie.db", "select symbol,stunde,oi,oi_wert,top_summe_verh ts,konten_verh kv,taker_verh tv from terminmarkt where stunde<'2026-09-01'"),
        "t2": (ein, "select symbol,stunde,oi,oi_wert,top_summe_verh ts,konten_verh kv,taker_verh tv from terminmarkt where stunde<'2026-09-01'"),
        "u1": ("funding_historie.db", "select symbol,datum,wert from funding"), "u2": (ein, "select symbol,datum,wert from funding")}
    with ThreadPoolExecutor(5) as ex: r = dict(zip(auf, ex.map(lambda a: lies(*a), auf.values())))
    def zus(a, b, schl=("symbol", "stunde")):
        x = pd.concat([r[a], r[b][~r[b].symbol.isin(weg)]], ignore_index=True)
        if "quelle" in x: x = x.sort_values("quelle", kind="stable", na_position="first")
        return x.drop_duplicates(list(schl))
    return zus("k1", "k2"), zus("f1", "f2"), zus("p1", "p2"), zus("t1", "t2"), zus("u1", "u2", ("symbol", "datum"))


def main():
    k, f, p, t, u = lade()
    ende = lies("eingestellt_historie.db", "select symbol,echtes_ende from symbole where art='eingestellt'").set_index("symbol").echtes_ende.to_dict()
    sy = sorted(k.symbol.unique()); J = {s: j for j, s in enumerate(sy)}; T, N = len(RASTER), len(sy)
    def matrix(x, sp):
        m = np.full((T, N), np.nan, np.float32); i = x.stunde.map(POS); j = x.symbol.map(J); ok = i.notna() & j.notna()
        m[i[ok].astype(int), j[ok].astype(int)] = x.loc[ok, sp].astype(np.float32); return m
    M = {"c": matrix(k, "close"), "h": matrix(k, "high"), "l": matrix(k, "low"), "v": matrix(k, "volumen")}
    for s, e in ende.items():                                        # nach dem echten Ende steht kein Kurs mehr
        if s in J and e:
            z = int(np.searchsorted(RASTER.values, np.datetime64(pd.Timestamp(e)))) + 1
            for x in M.values(): x[z:, J[s]] = np.nan
    M["c"][M["c"] <= 0] = np.nan
    M["q"] = matrix(f, "q"); M["kq"] = matrix(f, "kq"); M["p"] = matrix(p, "p")
    for a in ("oi", "ts", "kv", "tv"): M[a] = matrix(t, a)
    fu = u[u.symbol.isin(J)].pivot(index="datum", columns="symbol", values="wert").reindex(columns=sy); fu.index = pd.to_datetime(fu.index)
    tage = pd.date_range(RASTER[0].normalize(), RASTER[-1].normalize()); fu = fu.reindex(tage).shift(1)          # Vortag
    M["fu"] = np.repeat(fu.to_numpy(np.float32), 24, axis=0)
    np.savez(D / "_r1/panel.npz", symbole=np.array(sy), **M)
    print(T, N, {a: round(float(np.isfinite(x).mean()), 3) for a, x in M.items()})


if __name__ == "__main__": main()

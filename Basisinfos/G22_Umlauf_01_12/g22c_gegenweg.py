"""Gegenweg G22 Strom C (01.12.2026): ohne die B4-Klasse, direkt aus umlaufmenge_cg.db und Binance-Tagesschluessen (messdaten.db),
beide nur lesend. Frage: wie stark aendert sich der Marktwert-RANG am Vormonat (t-1M, t-2M), wenn statt des Umlaufs am Vormonat der Umlauf
am Stichtag t genommen wird? Gezaehlt: Wechsel ueber die Grenzen 30 (H) und 100 (M) - nur sie zaehlen fuer die Klasse."""
import sqlite3

import pandas as pd

B = r"D:\CLAUDE_Projects\SoftwareProjekte\TradingInfoTool\data"
cu = sqlite3.connect("file:%s/umlaufmenge_cg.db?mode=ro" % B.replace("\\", "/"), uri=True)
u = pd.read_sql("SELECT symbol, datum, wert FROM umlaufmenge", cu)
cu.close()
u["datum"] = pd.to_datetime(u.datum.str[:10])
U = u.pivot_table(index="datum", columns="symbol", values="wert", aggfunc="last").sort_index()

cm = sqlite3.connect("file:%s/messdaten.db?mode=ro" % B.replace("\\", "/"), uri=True)
tabs = [r[0] for r in cm.execute("SELECT name FROM sqlite_master WHERE type='table'")]
print("Tabellen messdaten:", tabs[:12])
cols = {t: [r[1] for r in cm.execute("PRAGMA table_info(%s)" % t)] for t in tabs}
kt = next(t for t in tabs if {"symbol", "close"} <= set(cols[t]) and any(c in cols[t] for c in ("datum", "date", "open_time", "tag")))
dc = next(c for c in ("datum", "date", "tag", "open_time") if c in cols[kt])
print("Kurstabelle", kt, "Datumsspalte", dc)
syms = list(U.columns)
q = "SELECT symbol, %s AS d, close FROM %s WHERE symbol IN (%s) AND %s >= '2025-09-01'" % (dc, kt, ",".join("?" * len(syms)), dc)
k = pd.read_sql(q, cm, params=syms)
cm.close()
if pd.api.types.is_numeric_dtype(k.d):
    k["d"] = pd.to_datetime(k.d, unit="ms")
k["d"] = pd.to_datetime(k.d).dt.normalize()
K = k.pivot_table(index="d", columns="symbol", values="close", aggfunc="last").sort_index()


def asof(s, t, tol=7):
    r = U[s].loc[:t].dropna()
    if not len(r) or (t - r.index[-1]).days > tol:
        return None
    return r.iloc[-1]


def klasse(rang):
    return "H" if rang <= 30 else ("M" if rang <= 100 else "S")


ges = [0, 0]
for t in pd.date_range("2025-12-01", "2026-09-01", freq="MS"):
    for vor in (1, 2):
        m = t - pd.DateOffset(months=vor)
        if m not in K.index:
            continue
        echt, ersatz = {}, {}
        for s in syms:
            p = K.at[m, s] if s in K.columns else None
            if p is None or p != p:
                continue
            a, b = asof(s, m), asof(s, t)
            if a is not None and b is not None:
                echt[s], ersatz[s] = a * p, b * p
        r1 = pd.Series(echt).rank(ascending=False)
        r2 = pd.Series(ersatz).rank(ascending=False)
        wechsel = [s for s in r1.index if klasse(r1[s]) != klasse(r2[s])]
        ges[0] += len(r1)
        ges[1] += len(wechsel)
        print("%s t-%dM: %d Coins · Klassengrenze 30/100 gewechselt %d %s" % (t.date(), vor, len(r1), len(wechsel), wechsel[:8]))
print("SUMME: %d Coin-Vormonate · Grenzwechsel %d (%.2f %%)" % (ges[0], ges[1], 100.0 * ges[1] / max(ges[0], 1)))

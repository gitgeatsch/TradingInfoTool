"""g5 Praxistest des Geruests (E-328): eingefrorene Regeln auf neue Tage ab 01.12.2026 anwenden und fortschreiben. NUR LESEND auf die Notebook-Kopie.

    python -X utf8 Basisinfos/Rechenkern_02_10/g5_praxis.py <Pfad NB-Kopie.db>

Ablage data/_g4/praxis/protokoll.csv: je Tag und Wert genau eine Zeile, Altes wird nie geaendert (weicht eine Neuberechnung ab, kommt eine Meldung).
Keine Empfehlung, keine Mail: es wird nur festgehalten, was das Geruest an diesem Tag gesagt haette - und spaeter, was daraus wurde."""
import hashlib, sqlite3, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[2]; ORD = ROOT / "data/_g4/praxis"; START = pd.Timestamp("2026-12-01"); REGEL = dict(hor=(21, 63, 126, 252), fen=60, boden=.6, boden_tage=365, eigen=.7, markt=.3, sd=-2.5, fall=.15)
KERN = ("BTC", "ETH", "SOL"); KEIN = {"EURCV", "BW", "GOOGL", "PLTR", "ROL", "VST", "OD7C", "OD7H", "OD7L", "OD7N", "AMZN", "MSFT", "XOM"}
def kurse(pfad):
    nb = sqlite3.connect(f"file:{Path(pfad).as_posix()}?mode=ro", uri=True); q = pd.read_sql("select symbol s,currency w,date d,close c from price_history_ohlc where date>='2016-01-01'", nb, parse_dates=["d"]).drop_duplicates(["s", "w", "d"])
    u = q[q.w == "USD"].pivot(index="d", columns="s", values="c"); e = q[q.w == "EUR"].pivot(index="d", columns="s", values="c"); nb.close(); return u.where(u > 0), e.where(e > 0)
def anteil(p, krypto):
    """wie g5_geruest.anteil(v='H3'), aber je Tag; Kalendertage bei Krypto -> Geschaeftstage, damit die Fenster dieselben sind"""
    p = p.dropna(); p = p[p.index.dayofweek < 5]; l = np.log(p); r = l.diff(); h = REGEL["hor"]; tr = sum((l > l.shift(k)).astype(float) for k in h) / len(h); vol = r.rolling(REGEL["fen"], min_periods=50).std(); ge = (vol.rolling(756, min_periods=252).median() / vol).clip(upper=1.)
    hi = p.rolling(2600, min_periods=250).max(); i = pd.Series(np.arange(len(p)), p.index); s = i - i.where(p >= hi).ffill(); bo = (p <= REGEL["boden"] * hi) & (s >= 252); gu = l.shift(252).notna() & ge.notna()
    return pd.DataFrame({"trend": tr, "gefahr": ge, "boden": bo & krypto, "anteil": (ge * tr.where(~(bo & krypto), tr.clip(lower=.5))).where(gu)})
def main(pfad):
    u, e = kurse(pfad); zl = []; kr = [s for s in u if s not in KEIN and not s.startswith("_")]
    for s in kr + [x for x in e if x not in kr and x != "EURCV"]:
        p = u[s] if s in kr else e[s]; a = anteil(p, s in kr)[START:]; zl += [dict(tag=t, wert=s, art="anteil", klasse="krypto" if s in kr else "andere", kurs=p[t], trend=x.trend, gefahr=x.gefahr, boden=bool(x.boden), anteil=x.anteil) for t, x in a.iterrows() if x.anteil == x.anteil]
    k = np.log(u[kr]); X = k - k.shift(5); med = X.median(axis=1); sd = k.diff().rolling(60, min_periods=45).std().shift(5) * np.sqrt(5)
    for t in X[START:].index:
        for s in kr:
            x = X.at[t, s]
            if x == x and x <= REGEL["sd"] * sd.at[t, s] and x <= np.log(1 - REGEL["fall"]): ei = 1 - med[t] / x; zl.append(dict(tag=t, wert=s, art="einbruch", klasse="krypto", kurs=u.at[t, s], trend=np.expm1(x), gefahr=ei, boden=False, anteil=1. if ei >= REGEL["eigen"] else 0. if ei <= REGEL["markt"] else .5))
    neu = pd.DataFrame(zl); code = hashlib.sha256(Path(__file__).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:12]; neu["regelstand"] = code; neu["tag"] = neu.tag.dt.strftime("%Y-%m-%d"); ORD.mkdir(parents=True, exist_ok=True); z = ORD / "protokoll.csv"
    if z.exists():
        alt = pd.read_csv(z); m = neu.merge(alt, on=["tag", "wert", "art"], how="left", suffixes=("", "_alt")); ab = m[m.anteil_alt.notna() & ((m.anteil - m.anteil_alt).abs() > .02)]; print("abweichende Altzeilen:", len(ab)); 
        if set(alt.regelstand) != {code}: print("ACHTUNG: Regelstand geaendert", set(alt.regelstand), "->", code)
        neu = pd.concat([alt, m[m.anteil_alt.isna()][neu.columns]])
    neu.to_csv(z, index=False); print("Regelstand", code, "| Zeilen", len(neu), "| Tage", neu.tag.min(), "bis", neu.tag.max()); return neu, u, e
if __name__ == "__main__":
    n, u, e = main(sys.argv[1]); a = n[n.art == "anteil"]; l = a[a.tag == a.tag.max()].set_index("wert"); print("Anteil heute:", {s: f"{l.anteil[s]:.0%}" for s in KERN if s in l.index}, "| Coins Mittel", f"{l[l.klasse=='krypto'].anteil.mean():.0%}")
    for s in KERN:
        w = a[a.wert == s].assign(t=lambda d: pd.to_datetime(d.tag)).set_index("t").anteil; p = u[s][START - pd.Timedelta(days=1):]; w = w.reindex(p.index).ffill().bfill(); r = p.pct_change(); g = (1 + (w.shift(1).bfill() * r).fillna(0)).prod() - 1; print(f"   {s}: Halten {p.iloc[-1]/p.iloc[0]-1:+.1%}, Geruest {g:+.1%}, Anteil je Tag {w.iloc[::4].round(2).tolist()}")
    b = n[n.art == "einbruch"]; print("Einbrueche seit 01.12.:", b.groupby(b.anteil.map({1.: "eigene Ursache", .5: "gemischt", 0.: "Markt"})).wert.nunique().to_dict())
    for nm, v in (("eigene Ursache", 1.), ("gemischt", .5)): print("  ", nm + ":", ", ".join(f"{x.wert} {x.tag[5:]} ({x.trend:+.0%}, eigen {x.gefahr:.0%})" for x in b[b.anteil == v].drop_duplicates("wert").itertuples()))

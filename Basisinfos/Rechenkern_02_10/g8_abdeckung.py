"""g8 Abdeckung der Indikatoren je Bitcoin-Zyklus (E-329). Beschreibung, keine Messung. Rang in den letzten fuenf Jahren, 0 = tief, 100 = hoch."""
import pandas as pd, numpy as np
P = pd.read_pickle("data/_g1/panel.pkl"); M = P["M"]
TOP = ["2013-12-04", "2017-12-16", "2021-11-08", "2025-10-06"]; TIEF = ["2011-11-18", "2015-01-14", "2018-12-15", "2022-11-21"]; HEUTE = "2026-11-30"
Z = []
for n in dict.fromkeys(a for a, _ in M.columns):
    f = "Niveau" if (n, "Niveau") in M.columns else "Aenderung 12 M"; s = M[(n, f)]; w = lambda t: s.get(pd.Timestamp(t), np.nan)
    a = [w(t) for t in TOP]; b = [w(t) for t in TIEF]; ok = [(x, y) for x, y in zip(a, b) if x == x and y == y]
    fa, fb = [x for x in a if x == x], [x for x in b if x == x]
    trennt = "ja" if len(fa) >= 3 and len(fb) >= 3 and (min(fa) > max(fb) or max(fa) < min(fb)) else ("nein" if len(fa) >= 3 and len(fb) >= 3 else "zu kurz")
    Z.append(dict(Indikator=n, Form=f, ab=f"{s.first_valid_index():%m/%Y}", **{f"Hoch {t[:4]}": x for t, x in zip(TOP, a)}, **{f"Tief {t[:4]}": x for t, x in zip(TIEF, b)}, heute=w(HEUTE), trennt=trennt))
T = pd.DataFrame(Z); k = [c for c in T if c[:4] in ("Hoch", "Tief") or c == "heute"]; T[k] = (T[k] * 100 + 50).round()
T.to_csv("data/_g7w/abdeckung.csv", index=False); print(T.drop(columns="Form").to_string(index=False, na_rep="-", float_format=lambda v: f"{v:.0f}"))
print("trennt Hoch und Tief vollstaendig:", T.trennt.value_counts().to_dict())
# Wie oft passiert das aus Zufall? alle acht Tage gemeinsam verschoben
rg = np.random.default_rng(3); t8 = [pd.Timestamp(t) for t in TOP + TIEF]; n0 = []
S = {r.Indikator: M[(r.Indikator, r.Form)] for r in T.itertuples()}; G = [n for n, s in S.items() if T.set_index("Indikator").trennt[n] != "zu kurz"]
for _ in range(500):
    d = pd.Timedelta(days=int(rg.integers(-300, 301))) if False else None
    tg = [pd.Timestamp("2011-09-01") + pd.Timedelta(days=int(x)) for x in np.sort(rg.integers(0, 5400, 8))]; h, l = tg[1::2], tg[0::2]; c = 0
    for n in G:
        a = [x for x in (S[n].get(t, np.nan) for t in h) if x == x]; b = [x for x in (S[n].get(t, np.nan) for t in l) if x == x]
        c += len(a) >= 3 and len(b) >= 3 and (min(a) > max(b) or max(a) < min(b))
    n0.append(c)
print("pruefbar", len(G), "| trennt", (T.trennt == "ja").sum(), "| Zufall Mittel", np.mean(n0), "95 %", np.percentile(n0, 95), "| Anteil Zufall gleich gut", np.mean(np.array(n0) >= (T.trennt == "ja").sum()))

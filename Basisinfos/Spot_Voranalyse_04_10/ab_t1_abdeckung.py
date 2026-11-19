"""Abdeckung T1 (dein heutiger Alt-Teil) über die Zeit: Anteil des heutigen Alt-Gewichts mit Kurs in der Messbasis. Nur Zählung."""
import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ab_geruest as G  # noqa: E402

X = G.lade()
z = [r for r in json.load(open(os.path.join("data", "_aufteilung", "bestand.json"), encoding="utf-8"))["zeilen"]
     if r["klasse"] == "krypto" and r["symbol"] != "BTC"]
tot = sum(r["wert_eur"] for r in z)
g = {r["symbol"]: r["wert_eur"] / tot for r in z}
erst = {s: (X["eth_usd"].first_valid_index() if s == "ETH" else (X["Kc"][s].first_valid_index() if s in X["Kc"] else None)) for s in g}
ohne = [s for s, e in erst.items() if e is None]
print("Alt-Teil: %d Werte · ohne Kursreihe: %s (%.1f %% des Alt-Gewichts)" % (len(g), ", ".join(ohne), 100 * sum(g[s] for s in ohne)))
for tag in ("2019-09-01", "2020-10-01", "2021-01-01", "2021-07-01", "2022-01-01", "2023-01-01", "2024-01-01", "2024-07-01", "2024-11-21", "2025-07-15"):
    t = pd.Timestamp(tag)
    print("  %s: %.0f %% des heutigen Alt-Gewichts mit Kurs" % (tag, 100 * sum(v for s, v in g.items() if erst[s] is not None and erst[s] <= t)))
for schwelle in (0.5, 0.6, 0.8):
    for t in pd.date_range("2017-08-01", G.ENDE):
        if sum(v for s, v in g.items() if erst[s] is not None and erst[s] <= t) >= schwelle:
            print("  ≥ %.0f %% ab %s · halbjährliche Starts mit ≥ 24 Monaten bis 2026-09-20: %d" % (
                100 * schwelle, t.date(), len([s for s in pd.date_range(t, "2024-09-20", freq="6MS")])))
            break

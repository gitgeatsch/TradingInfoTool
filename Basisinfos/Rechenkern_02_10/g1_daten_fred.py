"""Nur der Lader der vorhandenen Zins- und Konjunkturreihen aus g1_daten (ohne das grosse Panel zu bauen)."""
import pandas as pd
ENDE = pd.Timestamp("2026-11-30")
d = pd.concat([pd.read_csv(f"data/_ra/{f}.csv", parse_dates=["datum"]) for f in ("p73_fred", "p74_fred", "m7_fred", "m8_fred", "m9_fred")]).dropna().drop_duplicates(["reihe", "datum"], keep="last")
F = {r: g.set_index("datum").wert.sort_index()[:ENDE] for r, g in d.groupby("reihe")}

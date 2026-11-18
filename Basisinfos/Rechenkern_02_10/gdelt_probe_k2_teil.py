# -*- coding: utf-8 -*-
"""GDELT-PROBE K2 AUF DEN GEHOLTEN TOENEN (17.11.2026): das Rueckspiel je Ton gab nach 20 Versuchen auf (aktien, fed geholt;
krypto, konflikt 18x 429). Liest data/_sichten/gdelt_probe_rueckspiel_teil.json, rechnet K2 mit GA.auswerten nur fuer diese Toene.
Nur Auskunft - das Urteil der Probe steht schon an K1 (HAELT NICHT). Schreibt nichts ausser der Umleitung von Hand."""
import json, os, sys
sys.path.insert(0, r"D:\CLAUDE_Projects\SoftwareProjekte\TradingInfoTool\Basisinfos\Rechenkern_02_10")
import gdelt_probe_auswertung as GA
t = json.load(open(GA.RUECKSPIEL.replace(".json", "_teil.json"), encoding="utf-8"))
R = {ton: dict(map(tuple, v["werte"])) for ton, v in t["toene"].items()}
gef = sorted(f for f in os.listdir(GA.PROBE_ORDNER) if f.startswith("gdelt_probe_") and f.endswith(".jsonl"))
st, z = GA.lade_probe(os.path.join(GA.PROBE_ORDNER, gef[0]))
r = GA.auswerten(st, z, GA.historie(), R)
K = r["K"]
print("Toene im Rueckspiel:", sorted(R), "· K1 ok", r["k1_ok"], "· K3 ok", r["k3_ok"])
for (ton, mass), g in K.groupby(["ton", "mass"]):
    print("  %-7s %-8s gleich %d/%d (%.0f %%)" % (ton, mass, (g.klasse_live == g.klasse_rueck).sum(), len(g), 100 * (g.klasse_live == g.klasse_rueck).mean()))
print("je Mass:", r["k2"])
ab = K[K.klasse_live != K.klasse_rueck]
print(ab.to_string()[:1500] if len(ab) else "keine Abweichung")

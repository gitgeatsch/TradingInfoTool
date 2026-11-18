# -*- coding: utf-8 -*-
"""GDELT-PROBE: RÜCKSPIEL JE TON NACHHOLEN (K2, nur Auskunft) — am Desktop, NACH dem Probeende. 17.11.2026.

    python -X utf8 Basisinfos/Rechenkern_02_10/gdelt_probe_rueckspiel_je_ton.py [--frist 2026-11-18T12:00] [--max 20]

Warum (Nutzer 17.11.: *„Je Ton nachholen“*): ``gdelt_probe_auswertung.py --rueckspiel`` braucht alle vier Töne in EINEM Lauf und
verwirft bei einer Sperre alles. Bei ~19 % Erfolg je Anfrage (Probe: 80 von 412) gelingt das kaum. Hier wird jeder Ton EINZELN
geholt, ein geholter Ton bleibt in einer Zwischendatei, nur fehlende werden wiederholt.

⚠️ Derselbe Weg wie dort: ``SQ.gdelt_ton(abfrage, ab, bis)`` mit ab = Probestart − 14 Tage, bis = Probeende + 1 Tag
(``ab``/``bis`` aus ``hole_rueckspiel`` abgeleitet, nicht abgeschrieben). Das Ergebnis geht in dieselbe Datei im selben Format
(``RUECKSPIEL``) — die Auswertung liest sie unverändert. Schreibt NUR ``data/_sichten/gdelt_probe_rueckspiel*.json``.
Abstand zwischen Tönen ``SQ.GDELT_ABSTAND_S``, nach einem Durchgang mit Lücke 60 min Pause. Deckel: ``--max`` Tonversuche
(je höchstens 2 Anfragen) und ``--frist``.
"""
from __future__ import annotations

import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import gdelt_probe_auswertung as GA  # noqa: E402

SQ = GA.SQ
TEIL = GA.RUECKSPIEL.replace(".json", "_teil.json")
PAUSE_DURCHGANG_S = 3600


def fenster(st: dict) -> tuple:
    """Wie ``GA.hole_rueckspiel``: 14-T-Vorlauf vor dem Start bis einschließlich Probeende."""
    ende = datetime.fromisoformat(st["ende"])
    ab = (datetime.fromisoformat(st["ts"]).date() - timedelta(days=SQ.LAUFEND_TAGE)).isoformat()
    return ab, (ende.date() + timedelta(days=1)).isoformat(), ende


def lies_teil(ab: str, bis: str) -> dict:
    if not os.path.exists(TEIL):
        return {}
    with open(TEIL, encoding="utf-8") as f:
        t = json.load(f)
    if (t.get("ab"), t.get("bis")) != (ab, bis):
        raise SystemExit("Zwischendatei %s hat ein anderes Fenster %s..%s - nicht still mischen" % (TEIL, t.get("ab"), t.get("bis")))
    return t["toene"]


def schreibe(pfad: str, inhalt: dict) -> None:
    tmp = pfad + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(inhalt, f)
    os.replace(tmp, pfad)


def main(a: list) -> int:
    frist = datetime.fromisoformat(a[a.index("--frist") + 1]).replace(tzinfo=timezone.utc) if "--frist" in a else \
        datetime.now(timezone.utc) + timedelta(hours=26)
    maxv = int(a[a.index("--max") + 1]) if "--max" in a else 20
    pfad = GA.PROBE_ORDNER
    gef = sorted(f for f in os.listdir(pfad) if f.startswith("gdelt_probe_") and f.endswith(".jsonl"))
    st, _ = GA.lade_probe(os.path.join(pfad, gef[0]))
    ab, bis, ende = fenster(st)
    if datetime.now(timezone.utc) < ende:
        raise SystemExit("Probe läuft noch bis %s" % st["ende"])
    toene = lies_teil(ab, bis)
    print("Fenster %s .. %s (ausschließlich) · schon geholt: %s" % (ab, bis, sorted(toene) or "keiner"), flush=True)
    versuche, erster = 0, True
    while True:
        fehlt = [t for t in SQ.GDELT if t not in toene]
        if not fehlt:
            break
        for ton in fehlt:
            if versuche >= maxv or datetime.now(timezone.utc) >= frist:
                print("AUFGEGEBEN: %d Tonversuche, fehlen %s" % (versuche, [t for t in SQ.GDELT if t not in toene]), flush=True)
                return 1
            if not erster:
                time.sleep(SQ.GDELT_ABSTAND_S)
            erster = False
            versuche += 1
            jetzt = datetime.now(timezone.utc).isoformat(timespec="seconds")
            try:
                w = [(d, v) for d, v, _, _ in SQ.gdelt_ton(SQ.GDELT[ton], ab, bis)]
            except RuntimeError as e:
                print("  %s %-8s ✖ %s" % (jetzt, ton, str(e)[:90]), flush=True)
                continue
            toene[ton] = {"geholt": jetzt, "werte": w}
            schreibe(TEIL, {"ab": ab, "bis": bis, "toene": toene})
            print("  %s %-8s ✔ %d Tage (%s .. %s)" % (jetzt, ton, len(w), w[0][0] if w else "-", w[-1][0] if w else "-"), flush=True)
        if any(t not in toene for t in SQ.GDELT):
            time.sleep(PAUSE_DURCHGANG_S)
    schreibe(GA.RUECKSPIEL, {"geholt": max(x["geholt"] for x in toene.values()), "ab": ab, "bis": bis, "je_ton": True,
                             "werte": {t: toene[t]["werte"] for t in SQ.GDELT}})
    print("FERTIG: alle vier Töne nach %d Tonversuchen -> %s" % (versuche, GA.RUECKSPIEL), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

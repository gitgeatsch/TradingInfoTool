"""p87c (E-315, 19.12.2026) — FORMPROBE, keine Messung: Antwort je STRATEGIE und BETRAGSHÖHE statt "dafür/dagegen".
Anlass Nutzer 19.12.: "das kommt auf die Strategie an - verkaufen ist zu spät, kaufen ja mittlere Beträge, kaufen hohe Beträge NEIN - wenn es nicht
der boden bzw. Kapitulation ist ... der Markt darf einem nicht uninvestiert davonlaufen."
Fassung 2 nach Gegenprüfung: Arm A nur Fakten · Arm B Ziel der Strategie, das die Antwort des Nutzers weitgehend VORGIBT (geleitet) · Arm C neutrales Ziel
ohne Hinweis auf Abstufung, Reserve oder Davonlaufen. Nur Arm C zeigt einen eigenen Beitrag. B6 berichtigt (3 von 7 Startjahren, 0,82 bis 1,21).
Rohantworten: data/_ik/p87c_roh.json. Aufruf vom Projektordner: python -X utf8 Basisinfos/Rechenkern_02_10/p87c_strategie_probe.py"""
import collections
import concurrent.futures as cf
import json
import os
import random
import sys
import time

import requests
from dotenv import dotenv_values

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p87_standardfragen_probe as P  # noqa: E402

F = {k: v for k, v in P.fakten().items() if k != "B4"}
F["B5"] = "Eine Kapitulation (Kurssturz um ein Vielfaches der üblichen Schwankung auf tiefem Niveau) liegt derzeit nicht als bestätigt vor."
F["B6"] = "Gemessen: Wer sein ganzes Kapital zurückhielt und auf tiefe Kurse wartete, lag in 3 von 7 Startjahren vor einem regelmäßigen Käufer (0,82- bis 1,21-Faches)."
F["B7"] = "Nach Erreichen einer tiefen Zone fiel Bitcoin in 2 von 4 Fällen noch einmal um mehr als 20 %."
ZIEL = {"A": "", "B": ("Strategie: langfristiger Aufbau der Kernposition über mehrere Jahre. Ziel: bei tiefen Kursen mehr kaufen als bei hohen, nie ganz ohne "
                       "Position sein, falls der Markt davonläuft, und eine Reserve für seltene Tiefpunkte behalten.\n"),
        "C": "Strategie: langfristiger Aufbau einer Kernposition über mehrere Jahre. Ziel: am Ende möglichst viel Wert je eingesetztem Euro.\n"}
HAND = ("verkaufen", "halten", "kaufen_klein", "kaufen_mittel", "kaufen_hoch")
KEY = dotenv_values(".env").get("GEMINI_API_KEY_2")


def eine(arm):
    fak = random.sample(list(F.items()), len(F))
    t = ("Wert: Bitcoin, Spot ohne Hebel. Stand 30.11.2026.\n" + ZIEL[arm] +
         "Beurteile jede Handlung einzeln aus den Fakten: %s. 'passt' = ja | nein | bedingt; bei 'bedingt' die Bedingung nennen. "
         "Beträge sind relativ zu dem Geld gemeint, das für diese Strategie vorgesehen ist.\n"
         'Nur JSON: {"verkaufen":{"passt":"","warum":"","fakten":[]}, "halten":{...}, "kaufen_klein":{...}, "kaufen_mittel":{...}, "kaufen_hoch":{...}}. '
         "warum: ein einfacher deutscher Satz, keine Zahl, die nicht in den Fakten steht.\n\nFakten:\n" % ", ".join(HAND) + "\n".join("%s: %s" % x for x in fak))
    for _ in range(4):
        r = requests.post(P.GEM, headers={"Authorization": "Bearer %s" % KEY}, timeout=120,
                          json={"model": "gemini-3.5-flash-lite", "temperature": 0.7, "reasoning_effort": "low", "response_format": {"type": "json_object"},
                                "messages": [{"role": "user", "content": t}]})
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(20)
            continue
        break
    r.raise_for_status()
    a = json.loads(r.json()["choices"][0]["message"]["content"])
    while isinstance(a, list):                              # Formfehler: Antwort in einer Liste
        a = a[0] if len(a) == 1 else {k: v for e in a for k, v in e.items()}
    return a


ROH = {}
for arm in "ABC":
    with cf.ThreadPoolExecutor(5) as ex:
        A = list(ex.map(lambda _: eine(arm), range(10)))
    ROH[arm] = A
    print("\nArm %s (%s)" % (arm, {"A": "nur Fakten", "B": "Fakten + Ziel, geleitet", "C": "Fakten + neutrales Ziel"}[arm]))
    for h in HAND:
        print("  %-14s %s" % (h, dict(collections.Counter((a.get(h) or {}).get("passt", "fehlt") for a in A))))
    for a in A[:2]:
        for h in HAND:
            print("     %-14s %-8s %s" % (h, a[h].get("passt"), a[h].get("warum")))
        print()
json.dump(ROH, open(os.path.join("data", "_ik", "p87c_roh.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

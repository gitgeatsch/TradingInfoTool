"""p87b (E-315, 19.12.2026) — FORMPROBE: enge Textfrage (strenger / gleich / lockerer als die vorige Mitteilung) statt freier Deutung.
Je Modell 10 Durchgänge, Reihenfolge der Antwortmöglichkeiten gemischt. Zählt nur die Wiederholbarkeit und ob die Textstelle wörtlich vorkommt.
Liest data/_ik/fomc_*.txt. Aufruf: python -X utf8 Basisinfos/Rechenkern_02_10/p87b_textfrage_probe.py"""
import collections
import json
import os
import random
import sys
import time

import requests
from dotenv import dotenv_values

sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import p87_standardfragen_probe as P  # noqa: E402

F = P.fakten()
ENV = dotenv_values(".env")
norm = lambda t: " ".join(t.lower().replace("‑", "-").replace("–", "-").split()).strip(" .\"'")
for wahl in ("flash-lite", "gptoss"):
    modell, url, schl = P.MODELLE[wahl]
    z, wort = collections.Counter(), collections.Counter()
    for _ in range(10):
        art = ["strenger", "gleich", "lockerer"]
        random.shuffle(art)
        t = ("Vergleiche zwei Mitteilungen der US-Notenbank. Frage 1: Was wurde beschlossen (erhoeht|unveraendert|gesenkt)? Frage 2: Wie klingt der AUSBLICK "
             "auf die nächsten Sitzungen in der neuen Mitteilung gegenüber der vorigen: %s? 'strenger' heißt: höhere Zinsen werden wahrscheinlicher dargestellt.\n"
             'Antworte nur als JSON {"beschluss":"","ausblick":"","stelle":"wörtliches englisches Zitat aus der neuen Mitteilung, höchstens 25 Wörter"}\n\n'
             "Vorige: %s\n\nNeue: %s" % (" | ".join(art), F["T1"], F["T2"]))
        for _v in range(4):
            r = requests.post(url, headers={"Authorization": "Bearer %s" % ENV.get(schl)}, timeout=120,
                              json={"model": modell, "temperature": 0.7, "reasoning_effort": "low", "response_format": {"type": "json_object"},
                                    "messages": [{"role": "user", "content": t}]})
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(20)
                continue
            break
        a = json.loads(r.json()["choices"][0]["message"]["content"])
        z[(a.get("beschluss"), a.get("ausblick"))] += 1
        wort[norm(a.get("stelle") or "?") in norm(F["T2"])] += 1
    print(wahl, dict(z), "Zitat wörtlich:", dict(wort))

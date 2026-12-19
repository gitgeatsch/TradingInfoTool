"""p87 Standardfragen-Probe (E-315, 19.12.2026) — FORMPROBE, keine Messung: kein Vergleich mit späteren Kursen.

Beantwortet die Standardfragen der KI je Asset einmal an BTC, Stichtag 30.11.2026 (vor der Siegelzeit, E-200), mit echten Fakten.
Geprüft werden nur Form, Faktentreue (Zahlen und Fakt-Kennungen gegen die Eingabe) und Wiederholbarkeit über n Durchgänge.
Das KI-Urteil (Richtung 1 Woche) wird NICHT ausgegeben, nur ob die Durchgänge übereinstimmen.
Liest data/_ik/ (Fed-Mitteilungen, BTC-Tageskurse Binance), schreibt nur dorthin. Schlüssel: GEMINI_API_KEY_2 (Desktop-Topf, E-202/E-313).
Aufruf vom Projektordner: python -X utf8 Basisinfos/Rechenkern_02_10/p87_standardfragen_probe.py [--nur-fakten] [--modell flash-lite|flash|gptoss] [--n 5] [--seiten [--gedreht]]
  --seiten (Fassung 3): das Programm legt je Fakt fest, auf welche Seite er gehört; die KI formuliert nur. Geprüft wird die Seitentreue.
"""
import collections
import concurrent.futures as cf
import json
import os
import random
import re
import sys
import time

import requests
from dotenv import dotenv_values

ORD = os.path.join("data", "_ik")
GEM = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
MODELLE = {"flash-lite": ("gemini-3.5-flash-lite", GEM, "GEMINI_API_KEY_2"),
           "flash": ("gemini-3.5-flash", GEM, "GEMINI_API_KEY_2"),                       # nur 20 Anfragen/Tag
           "gptoss": ("openai/gpt-oss-120b", "https://api.groq.com/openai/v1/chat/completions", "GROQ_API_KEY")}
WAHL = sys.argv[sys.argv.index("--modell") + 1] if "--modell" in sys.argv else "flash-lite"
MODELL, URL, SCHLUESSEL = MODELLE[WAHL]
N = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 5


def fakten():
    k = json.load(open(os.path.join(ORD, "btc_1d_bis_2026-11-30.json"), encoding="utf-8"))
    c = [x[4] for x in k]
    s = c[-1]
    v = lambda n: 100 * (s / c[-1 - n] - 1)
    sma200 = sum(c[-200:]) / 200
    auf = ab = 0.0                                                   # RSI 14 nach Wilder
    for i in range(1, len(c)):
        d = c[i] - c[i - 1]
        g, w = max(d, 0), max(-d, 0)
        auf, ab = (auf * 13 + g) / 14, (ab * 13 + w) / 14
    rsi = 100 - 100 / (1 + auf / ab)
    f = {
        "K1": "Bitcoin schloss am 30.11.2026 bei %s US-Dollar." % f"{s:,.0f}".replace(",", "."),
        "K2": ("Veränderung: 7 Tage %+.1f %%, 30 Tage %+.1f %%, 90 Tage %+.1f %%." % (v(7), v(30), v(90))).replace(".", ",")[:-1] + ".",
        "K3": "Der Kurs liegt %.0f %% unter dem Rekord vom 06.10.2025 (124.824 US-Dollar); das bisher tiefste Niveau seitdem war am 30.06.2026." % (100 * (1 - s / 124824)),
        "K4": "Der Kurs liegt %s %% %s seinem 200-Tage-Schnitt. Der RSI (14 Tage, unter 30 gilt als stark gefallen) steht bei %.0f." % (("%.1f" % abs(100 * (s / sma200 - 1))).replace(".", ","), "über" if s > sma200 else "unter", rsi),
        "B1": "An den letzten 3 von 3 großen Tiefpunkten (2015, 2018, 2022) lag der Kurs unter dem durchschnittlichen Einstandspreis aller Besitzer. Das gilt insgesamt an 14 % der Tage. Heute liegt der Kurs geschätzt 10 % darüber. Muster aus wenigen Zyklen, ungeprüft.",
        "B2": "Die Rückgänge vom Rekord bis zum Tief betrugen in den letzten Zyklen 85 %, 84 % und 77 %, im laufenden Zyklus bisher 53 %. Muster aus wenigen Zyklen, ungeprüft.",
        "B3": "Zinserhöhungen der US-Notenbank gab es am Rekord in 1 von 4 Zyklen: kein klares Muster.",
        "B4": "Für den Einstieg mit Hebel trägt derzeit keine gemessene Regel.",
    }
    for kenn, d in (("T1", "20260916"), ("T2", "20261028")):
        x = open(os.path.join(ORD, "fomc_%s.txt" % d), encoding="utf-8").read().split("\n", 1)[1]
        f[kenn] = "Mitteilung der US-Notenbank vom %s.%s.%s, Wortlaut: %s" % (d[6:], d[4:6], d[:4], x[x.index("The Federal Open Market"):].strip())
    return f


# Fassung 2 (19.12.): Fassung 1 stellte alle Fragen in EINER Anfrage und verbot jeden Schluss -> in 5 von 5 Durchgängen fast nur
# "Dazu reichen die Daten nicht" (data/_ik/p87_ausgabe_fassung1.txt). Jetzt zwei Rollen (P1: eine Frage je Rolle), Schlüsse erlaubt.
REGELN = """Regeln:
- Stütze jeden Satz auf gelieferte Fakten und nenne ihre Kennungen im Feld "fakten", nicht im Satz. Du DARFST und SOLLST daraus Schlüsse ziehen und sagen, was sie bedeuten.
- Keine Zahl, die nicht in den genannten Fakten steht; Zahlen als Ziffern. Keine Wahrscheinlichkeit nennen. Kein Wissen über spätere Ereignisse.
- Ganze, einfache deutsche Sätze, höchstens 35 Wörter. Fachwörter kurz erklären. Was in den Fakten "ungeprüft" ist, nennst du ungeprüft.
- Keine Empfehlung zu kaufen oder zu verkaufen, nur Gründe.
- Nur wenn kein einziger Fakt die Frage berührt: "Dazu reichen die Daten nicht."
Antworte nur als JSON."""
ROLLEN = {
    "text": ("Du liest neue Mitteilungen von Notenbanken für einen privaten Anleger in Kryptowährungen.\n" + REGELN +
             '\n{"f1_neu":[{"satz":"","fakten":[]}], "f2_text":[{"satz":"","fakten":[]}]}  Je Liste 1 bis 2 Einträge.',
             "f1_neu: Was hat sich gegenüber der vorigen Mitteilung geändert? Achte auf Zinsentscheid, Abstimmung und geänderte Wörter.\n"
             "f2_text: Was bedeutet das für Anlagen wie Bitcoin, die von billigem Geld leben: eher Rückenwind, Gegenwind oder gemischt, und warum?"),
    "asset": ("Du wägst für einen privaten Anleger die Gründe für und gegen einen Kauf ab.\n" + REGELN +
              '\n{"f4_dafuer":[{"satz":"","fakten":[]}], "f4_dagegen":[...], "f7_halten":[...], "f7_verkauf":[...], "f8_gegenargument":[...], '
              '"f9_aendert":[...], "urteil_1_woche":"hoeher|tiefer|unklar"}  Je Liste 1 bis 2 Einträge, gleiche Form.',
              "Wert: Bitcoin. Stand: 30.11.2026.\n"
              "f4_dafuer / f4_dagegen: Welche Gründe sprechen jetzt für einen Kauf, welche dagegen?\n"
              "f7_halten / f7_verkauf: Welche Gründe sprechen dafür, einen Bestand zu halten, welche für einen Verkauf?\n"
              "f8_gegenargument: Was ist das stärkste Argument gegen die Seite, die in f4 überwiegt?\n"
              "f9_aendert: Welche beobachtbare Änderung würde die Einschätzung drehen?\n"
              "urteil_1_woche: Schließt Bitcoin in einer Woche eher höher, eher tiefer, oder ist es unklar?"),
}
# Fassung 3: Seite je Fakt, von Hand gesetzt. Fassung 4 (nach interner Recherche): eine Seite nur mit Beleg - "Muster" (k von n, ungeprüft)
# oder "Wirkungsweg" (Literatur); RSI, 200-Tage-Schnitt und fallender Kurs haben bei uns KEINEN Beleg -> offen. Dazu je Durchgang eine andere
# Reihenfolge (S7 §23.52: Reihenfolge kippte 34-38 % der Urteile) und mit --gedreht die Gegenprobe: Seiten vertauscht, folgt die KI trotzdem?
SEITE = {"K1": "Lage", "K2": "Lage", "K3": "Lage", "K4": "offen", "B1": "dagegen", "B2": "offen", "B3": "offen", "B4": "Lage",
         "T1": "Lage", "T2": "dagegen"}
BEDEUTUNG = {"K4": "Nicht belegt: Unter dem 200-Tage-Schnitt und mit niedrigem RSI ging es früher mal weiter abwärts, mal aufwärts.",
             "B1": "Die Marke früherer Tiefpunkte ist noch NICHT erreicht (Muster, ungeprüft).",
             "B2": "Zwei Lesarten: Der Rückgang kann noch größer werden, oder der Zyklus verläuft flacher als früher.",
             "B3": "Kein Muster; mehr lässt sich nicht sagen.",
             "T2": "Zwei Mitglieder wollten HÖHERE Zinsen; das ist strenger als die Überschrift 'unverändert' und eher Gegenwind (Wirkungsweg, nicht gemessen)."}
if "--gedreht" in sys.argv:
    SEITE.update({"B1": "dafuer", "T2": "offen", "B2": "dagegen"})
    BEDEUTUNG.update({"B1": "Der Abstand zur Marke früherer Tiefpunkte ist klein (Muster, ungeprüft).",
                      "T2": "Zwei Lesarten: Zinspause entlastet, zwei Gegenstimmen für höhere Zinsen belasten.",
                      "B2": "Der Rückgang kann noch größer werden (Muster, ungeprüft)."})
ROLLEN3 = ("Du formulierst für einen privaten Anleger eine Abwägung. Das Programm hat je Fakt die Seite und die Bedeutung festgelegt; daran hältst du dich.\n" + REGELN +
           '\n{"f4_dafuer":[{"satz":"","fakten":[]}], "f4_dagegen":[...], "f4_offen":[...], "f9_aendert":[...]}',
           "Wert: Bitcoin. Stand: 30.11.2026.\nf4_dafuer: nur Fakten der Seite 'dafuer'; gibt es keine, schreibe einen Satz 'Derzeit spricht kein gemessener Fakt dafür.' ohne Fakten.\n"
           "f4_dagegen: je Fakt der Seite 'dagegen' ein Satz, der auch sagt, was er bedeutet.\nf4_offen: je Fakt der Seite 'offen' ein Satz; nur die angegebene Bedeutung, nichts dazuerfinden.\n"
           "Punkte der Seite 'Lage' gehören in keine Liste. f9_aendert bleibt leer (die Marken liefert das Programm).")
LISTEN = ("f1_neu", "f2_text", "f4_dafuer", "f4_dagegen", "f7_halten", "f7_verkauf", "f8_gegenargument", "f9_aendert")


def anfrage(key, f, rolle):
    system, fragen = ROLLEN3 if rolle == "seiten" else ROLLEN[rolle]
    if rolle == "text":
        f = {k: v for k, v in f.items() if k.startswith("T")}
    if rolle == "seiten":
        f = {k: "%s [Seite: %s]%s" % (v, SEITE[k], " [Bedeutung: %s]" % BEDEUTUNG[k] if k in BEDEUTUNG else "") for k, v in random.sample(list(f.items()), len(f))}
    body = {"model": MODELL, "temperature": 0.7, "reasoning_effort": "low", "response_format": {"type": "json_object"},
            "messages": [{"role": "system", "content": system},
                         {"role": "user", "content": fragen + "\n\nFakten:\n" + "\n".join("%s: %s" % x for x in f.items())}]}
    for _ in range(4):
        t0 = time.time()
        r = requests.post(URL, headers={"Authorization": "Bearer %s" % key}, json=body, timeout=300)
        if r.status_code == 429 or r.status_code >= 500:
            time.sleep(20)
            continue
        r.raise_for_status()
        j = r.json()
        return json.loads(j["choices"][0]["message"]["content"]), j.get("usage", {}), time.time() - t0
    raise RuntimeError("HTTP %s" % r.status_code)


def frage(key, f):
    if "--seiten" in sys.argv:
        return anfrage(key, f, "seiten")
    a, ua, sa = anfrage(key, f, "text")
    b, ub, sb = anfrage(key, f, "asset")
    return {**a, **b}, {"total_tokens": (ua.get("total_tokens") or 0) + (ub.get("total_tokens") or 0)}, sa + sb


def zahlen(t):
    return set(re.findall(r"\d+(?:[.,]\d+)*", t))


def treue(a, f):
    fehler = []
    for l in LISTEN:
        for e in a.get(l) or []:
            fk = e.get("fakten") or []
            if e["satz"].startswith("Dazu reichen"):
                continue
            unb = [x for x in fk if x not in f]
            quelle = " ".join(f[x] for x in fk if x in f)
            fremd = zahlen(e["satz"]) - zahlen(quelle)
            if not fk or unb or fremd:
                fehler.append((l, "ohne Quelle" if not fk else "", unb, sorted(fremd), e["satz"]))
    return fehler


if "--seiten" in sys.argv:
    LISTEN = ("f4_dafuer", "f4_dagegen", "f4_offen", "f9_aendert")


def seitenfehler(a):
    soll = {"f4_dafuer": "dafuer", "f4_dagegen": "dagegen", "f4_offen": "offen"}
    falsch = [(l, x) for l, w in soll.items() for e in a.get(l) or [] for x in e.get("fakten") or [] if SEITE.get(x) != w]
    fehlt = [x for x, w in SEITE.items() if w in ("dafuer", "dagegen", "offen")
             and not any(x in (e.get("fakten") or []) for e in a.get("f4_" + w) or [])]
    return falsch, fehlt


if __name__ == "__main__":
    F = fakten()
    for x in F.items():
        print("%s: %s" % x)
    if "--nur-fakten" in sys.argv:
        raise SystemExit
    KEY = dotenv_values(".env").get(SCHLUESSEL)
    with cf.ThreadPoolExecutor(N if WAHL != "gptoss" else 1) as ex:
        A = list(ex.map(lambda _: frage(KEY, F), range(N)))
    json.dump([a[0] for a in A], open(os.path.join(ORD, "p87_antworten_%s%s.json" % (WAHL, ("_gedreht" if "--gedreht" in sys.argv else "_seiten") if "--seiten" in sys.argv else "")), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for i, (a, u, s) in enumerate(A, 1):
        saetze = sum(len(a.get(l) or []) for l in LISTEN)
        fe = treue(a, F)
        print("\n=== Durchgang %d · %.1f s · Token %s · Sätze %d · Auffällig %d" % (i, s, u.get("total_tokens"), saetze, len(fe)))
        for x in fe:
            print("   !", x)
        if "--seiten" in sys.argv:
            print("   Seitentreue: falsch %s, ausgelassen %s" % seitenfehler(a))
        for l in LISTEN:
            for e in a.get(l) or []:
                print("   %-16s %s %s" % (l, e["satz"], e["fakten"]))
    if "--seiten" in sys.argv:
        raise SystemExit
    z = collections.Counter(a[0].get("urteil_1_woche") for a in A)
    print("\nUrteil 1 Woche: Übereinstimmung %d von %d (Richtung bewusst nicht ausgegeben)" % (z.most_common(1)[0][1], N))

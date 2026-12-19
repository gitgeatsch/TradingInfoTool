# Fachliche Entscheidungen im Hebelneubau

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Ab 27.09.2026.** Nutzervorgabe: *„ich kann diese Unterscheidungen nicht
mehr treffen — du musst hier fachlich und technisch korrekt vorgehen."*

> Dieses Blatt hält **jede fachliche Entscheidung** fest, die ich selbst
> treffe, mit Begründung und Datum. Es ist die Gegenleistung für das
> Vertrauen: nichts wird stillschweigend festgelegt.

---

## Die Grenze

| Ich entscheide | Der Nutzer entscheidet |
|---|---|
| Zielgröße, Messform, Nullwelt, Prüfungen | **Risikoappetit** — Hebel 2–5×, Risikobudget `r_min`/`r_max` |
| Reihenfolge der Messungen | **welche Assets** gehandelt werden |
| was gebaut wird und wie | **Produktivgang** |
| welcher Befund gilt und welcher fällt | **wann Schluss ist** |

⚠️ Wenn eine Frage in beide Spalten passt, lege ich sie vor — aber mit
einer **Empfehlung**, nicht als offene Wahl.

---

# E-1 · Die Zielgröße der Messung ist `E[R]`

**27.09.2026** · Messung: `messe_zielgroesse_vergleich.py`

| Zielgröße | Effekt (Cohens d) |
|---|---|
| **`E[R]` (CRV 1,5)** | **+0,402** |
| symmetrische Barriere ±1 ATR | +0,264 |
| MAE allein | +0,264 |
| MFE/MAE | +0,168 |

**Entscheidung:** `E[R]` — sie ordnet **138 % schärfer** als MFE/MAE.

**Begründung:** `E[R]` unterscheidet **drei Ausgänge** (Ziel, Stop, offen)
und bewertet den offenen Fall mit dem Zwischenstand. MFE/MAE wirft diese
Information weg. Das deckt sich mit **2.586**.

⚠️ **Was ich dabei korrigiere:** Ich hatte MFE/MAE empfohlen, weil sie
regelfrei ist. Das war ein Umweg — die Regelfreiheit nützt nichts, wenn
die Größe schlechter ordnet.

⚠️ **Der Preis, ausgewiesen statt versteckt:** `E[R]` enthält das CRV 1,5
als Regelparameter. Es wird in jeder Messung mitgenannt.

---

# E-2 · `E[R]` ist als **Zielgröße** erlaubt, als **Bewertungseingang** nicht

**27.09.2026** · Präzisierung zu 2.641

Ich hatte in 2.641 „kein Ertrag in der Bewertung" geschrieben und daraus
geschlossen, auch die **Messung** dürfe `E[R]` nicht verwenden. **Das war
zu weit gegriffen.**

| Ebene | `E[R]` |
|---|---|
| **B — Erfolgsmessung** („trägt dieses Merkmal?") | ✔ **erlaubt, und die beste Wahl** |
| **A — Bewertung** (im Betrieb, „wie gut ist diese Lage?") | ⛔ **verboten** |

**Der verbotene Fall war die Rückwärtsoptimierung** — eine Schwelle aus
der Kelly-Nullstelle ableiten (2.632/2.640, abgelöst). Nicht die
Zielgröße einer Messung.

---

# E-3 · Der Riegel sperrt alte **Messwerte**, nicht die **Rohgrößen**

**27.09.2026** · Nutzerpräzisierung: *„die alten — damit meinte ich die
Ergebnisse und Messungen der alten Regelwerke VOR dem Umbau. Spot und
Hebel war vorher ein Ablauf; Hebel ist nun ganz anders gebaut, mit
teilweise **denselben Beiträgen**."*

| gesperrt | frei |
|---|---|
| `funding_fuenftel`, `turnover_fuenftel` als **registrierte Beitragsstufen** (gemessen auf H20 / `bewegung_r`) | `funding`, `oi_aenderung`, `taker_verh` … als **Rohgrößen**, neu zu messen auf der Hebel-Lage |
| Kelly und `hebelrechnung` als **Bewertungseingang** | `E[R]` als **Zielgröße der Messung** (E-2) |

⚠️ **Mein erster Riegel war zu scharf** und hätte den Terminmarkt
komplett ausgesperrt — und der Terminmarkt *ist* die Hebelbörse.

---

# E-4 · Das Hebelsystem ist ein **Beitragssystem**

**27.09.2026** · Nutzerwarnung: *„der HEBEL ist ein Beitragssystem und
KEIN Blocksystem."*

⚠️ **Der Neubauplan vom 25.09. schreibt `A ∧ B ∧ ¬C` — „keine Summe,
kein gemeinsames Fünftel". Das ist Block-Logik.** Hier steht Aussage
gegen Aussage.

**Entscheidung:** Die **Nutzervorgabe gewinnt** — gebaut wird ein
Beitragssystem mit Stufen je Fünftel, wie `funding_fuenftel` es
vormacht. `A ∧ B ∧ ¬C` bleibt die **Testform** der Messung (die Rollen
werden getrennt geprüft), nicht die **Bauform** des Systems.

**Begründung:** Ein Blocksystem kann keine Hebelhöhe erzeugen — es sagt
nur ja oder nein. Die Vorgabe *„je besser das Chance-Risiko-Verhältnis,
desto höher der Hebel"* verlangt eine **stetige** Größe. Und
`messe_a_faktoren.py` gibt bereits alle **fünf Fünftelwerte** aus, ist
also auf Beiträge ausgelegt.

---

# E-5 · Rolle A wird nicht neu gebaut

**27.09.2026**

`messe_a_faktoren.py` (26.09.) enthält alle sieben Faktoren bereits:
`rsi_aenderung`, `rsi_umkehr`, `ema_lage`, `ema_steigung`,
`ema_abstand_atr`, `bandenge`, `trendstruktur`.

**Entscheidung:** vorhandenes Werkzeug laufen lassen statt neu bauen.

⚠️ **Es hat keinen Befund** — gebaut, aber nie ausgewertet. Das wird
nachgeholt.

---

# E-6 · Der Horizont für den Hebel ist **24 Stunden**

**27.09.2026** · Befund 2.646 · Nutzervorgabe: *„alte Festlegungen zum
Vergleich ja, aber **dimensionieren und Festlegungen für NEUEN Hebel**"*

⛔ **Der Mangel:** `HORIZONT_JE_LAGE` führte Zahlen **ohne Einheit**. Spot
in Handelstagen (20/90), Hebel mit `3` — gemeint waren 3 Handelstage
= 72 Stunden. **Alle Hebelmessungen laufen auf Stundenkerzen mit H6 und
H24.** `warne_horizont` schlug nie sinnvoll an, weil die Einheit fehlte.

**Entscheidung:** `("hebel","einstieg")` und `("hebel","swing")` auf
**24 Stunden**, und eine eigene Tabelle `HORIZONT_EINHEIT_JE_LAGE`.

**Begründung:** gemessen in 2.642 über sechs Fenster (6–120 h),
Zielgröße MFE/MAE in ATR, Maß Cohens d. Optimum bei H12–H24; d(MAE)
fällt von 0,521 auf 0,264 bei H120. Gewählt ist die obere Kante.

**Die alten Werte bleiben als Vergleich im Quelltext:**

| | |
|---|---|
| 3 Handelstage = **72 h** | Betriebsannahme (2.513) |
| 0,30 Tage = **7,2 h** | reale Median-Haltedauer, 188 Positionen (2.493) |
| H3 = **3 h** | Auflösungsmedian der Messgeometrie (2.591) |

⚠️ **H24 ist das Messfenster, nicht die Haltedauer.** Die
Positionsführung darf weiter 0–5 Tage laufen.

---

# E-7 · Die A-Faktoren tragen nicht — der Neubau braucht etwas anderes

**27.09.2026** · Befund 2.645

Einzeln: kein Merkmal von null zu trennen (Effekt 10–60× kleiner als der
Tagesfehler). In Kombination: das Band war um **Faktor 1,9 zu lax**; mit
Bestes-von-32 halten 2 von 6, beide mit `E[R]` ≈ 0. Zeitstabil ist
**keine** (höchstens 3 von 5 Jahren).

⭐ **Was bleibt:** 20 Treffer bei 64 Versuchen gegen 6,4 erwartete
(p < 0,0001) — **Signal ist da, aber nicht in einzelnen Zellen
isolierbar**.

**Entscheidung:** Rolle A gilt mit den vorhandenen Merkmalen als
**nicht lösbar**. Was als Nächstes zu prüfen ist, lege ich dem Nutzer
vor — es ist eine Richtungsfrage, keine Messfrage.

---

# E-8 · Spot im Umbau — was gilt, und mehr nicht

**27.09.2026** · Nutzervorgaben wörtlich, in zwei Nachrichten:

> *„Spot Quellen sind nicht irrelevant für sich, sondern diese wurden für
> H20 optimiert und vermessen – d.h. nur die Anwendung ist auf Hebel zu
> dimensionieren – kurzer intensiver Handel. […] Auch Spot muss später
> neu gebaut werden, wenn Hebel in der ganzen Ablaufkette funktioniert.
> Ein Detail: die Prüfung für Spot und Hebel soll weiterhin gleichzeitig
> erfolgen (aber zwei unterschiedliche Prüfungen, ein Gewinner) – mehr
> gibt es zu Spot im ganzen Umbau nicht zu sagen."*
>
> *„Wichtige Korrektur: Spot in der heutigen Form ist für Hebel tot."*

| | gilt |
|---|---|
| **Spot-Quellen** | **nicht irrelevant** — für H20 optimiert und vermessen. Nur die **Anwendung** wird auf den Hebel dimensioniert (kurzer, intensiver Handel) |
| **Spot in der heutigen Form** (Code und Produktion) | für den Hebel **tot** |
| **Spot später** | wird selbst **neu gebaut**, wenn der Hebel in der ganzen Ablaufkette funktioniert |
| **Prüfzeitpunkt** | Spot und Hebel werden **gleichzeitig** geprüft — **zwei unterschiedliche Prüfungen, ein Gewinner** |

⚠️ **Das korrigiert einen Satz im Hauptplan:** *„`funding` und `turnover`
… Spot-Quellen, hier irrelevant"*. Irrelevant sind die Spot-**Messwerte**
(Riegel, E-3), nicht die **Quellen**.

⚠️ **Folge für das Standblatt:** `BEITRAGSLAGE` führt je Merkmal die
Spot-Vermessung als Information (`spot`) und fragt beim Betrieb nach der
**Quelle**, nicht nach dem heutigen Sammler — Nutzerhinweis 27.09.:
*„der aktuelle Betriebscode ist veraltet."* (2.652-beitragslage-nachgezogen)

---

# E-9 · Die Karenz ist eine Achse — Regelwerk und Code ziehen nach

**27.09.2026** · Nutzerentscheidung E1/E2 der Voranalyse zur Beitragslage.

Die Achsenregel stand seit 2.650 fest (Nutzereinwand: *„bin mir nicht
sicher, ob du dies nur für die Messung als Annahme siehst oder wir gute
Signale kappen"*). Das Regelwerk (§ 2) und `REGELWERK` im Code führten
trotzdem weiter einen **Filter** („muss mindestens 3 Stunden Karenz
überleben").

**Entscheidung:** Bewertung 1 gilt bei **k = 0** (Betriebsfall). Der
**Vorlauf** (k > 0) ist ein **eigenes Feld** je Merkmal — er zeigt das
Optimum („Lage **vor** der Bewegung"), ohne einen Träger beim
sofortigen Einstieg zu kappen.

---

# E-10 · Marktmerkmale gegen die GEMEINSAME Nullwelt — und W11 auch für die Ränder

**28.09.2026** · fachliche Entscheidung, gemessen begründet (2.673, 2.675).

**Anlass:** gegen die Zeitverschiebung **je Asset** kam der Marktanteil von
funding mit z 40 bis 118 heraus. Die Verschiebung je Asset zerstört die
**Gleichzeitigkeit** — alle Assets sehen am selben Tag dieselbe
Marktlage, und genau die trägt das Merkmal. Die Nullwelt war damit zu eng,
nicht das Merkmal zu stark.

**Entscheidung:**

| | |
|---|---|
| Merkmal **je Asset** (Tag/Phase ≥ 0,5) | Zeitverschiebung je Asset |
| **Marktmerkmal** (`_markt`, zur selben Stunde für alle gleich) | **gemeinsame** Verschiebung — derselbe Versatz für alle Assets (die K3-Methode) |
| Merkmal mit Tag/Phase **< 0,5** | nach W11 geteilt — und zwar für die **Kurve und für die Ränder**. Die Ränder in *voll* und *termin* (funding, premium, konten_verh, top_konten_verh) zählen nicht; es gelten die `_markt`- und `_eigen`-Läufe |

⚠️ **Was daraus folgt:** Marktmerkmale haben nur so viele unabhängige
Fälle, wie es **Markttage** gibt. Ihre Auflösung ist grob (~0,08 am Rand,
Regeltest 2.675) — ein Marktsignal ist nur nachweisbar, **weil** es groß
ist. Die Asset-Bedingung (≥ 60 % der Assets) sagt bei ihnen nichts.

---

# E-11 · Eine Bestätigung zählt gegen den VERSATZ, nicht gegen null

**28.09.2026** · fachliche Entscheidung aus dem Regeltest (2.675).
⚠️ Sie **ändert kein vorab festgelegtes Urteil** — sie ordnet es ein.

**Anlass:** Zufallsränder haben in der Prüfzeit ein Dq von **+0,009**
(unverzerrt:1, 37 von 40 positiv) bzw. **+0,013** (bestand, 40 von 40),
Streuung 0,005. Die Prüfzeit liegt insgesamt über ihrem 12-Monats-Normal.
*Gleiches Vorzeichen in der Prüfung* ist damit für einen **positiven**
Rand fast umsonst zu haben — und für eine **Sperre** schwerer.
Bei Markträndern streuen Prüfzeit und 2022 mit 0,034 bis 0,038.

**Entscheidung:** ein Träger heißt **unabhängig bestätigt**, wenn sein Dq
in der Prüfzeit den Versatz der Zufallsränder **klar** übersteigt (je
Asset um ein Mehrfaches der Streuung 0,005; am Markt gemessen an 0,035).
Sonst: *trägt nach der Regel, ohne unabhängige Bestätigung*. So steht es
bei oi_aenderung, funding_markt und konten_verh_markt.

➤ **In die nächste Vorabfestlegung** gehört das als Bedingung, nicht als
Nachtrag: der Versatz wird im selben Lauf mitgerechnet (Zufallsmerkmale
laufen mit), die Prüfzeit-Bedingung lautet *über dem Versatz*.

---

# E-12 · K7 zählt am BUCH je Symbol, nicht an den Importer-Positionen

**28.09.2026** · fachliche Entscheidung beim Bau von K7 (2.679).
⚠️ Sie **ändert kein Kriterium** (J5/J6) — sie korrigiert die Zähleinheit.

**Anlass:** 278 von 315 Schlussbuchungen sind Teilschließungen; der Importer schließt bei jeder ab. Nur 15 von 188 Positionen zahlen den summierten Kredit zurück. Das Buch je Symbol geht dagegen auf (Menge und Kredit exakt auf 0, 37 Abschnitte).

**Entscheidung:** Einheit ist der Abschnitt des Buchs (Kredit von 0 bis 0); er endet, sobald der Kredit unter 1 € fällt (Staubreste zählen sonst als Unterdeckung). Der Lauf auf den Importer-Positionen bleibt als ungültiger Beleg liegen.

---

# E-13 · Die Wahrheit über Liquidationen kommt aus der GEBÜHR, gerechnet mit dem Alter der Posten

**28.09.2026** · fachliche Entscheidung aus R1 der K7-Voranalyse; der Nutzer erinnert sich nicht.

**Anlass:** Mit dem Alter der Posten trifft das Gebührenmodell 0,30 + 0,18 × Tage die Teilschließungen auf −0,01 Punkte; sieben Schlüsse liegen bei +0,97 bis +1,05 (1-%-Zwangsgebühr), alle übrigen bei höchstens +0,01. Die Gebühr hängt nicht an den Kursreihen, die K7 vergleicht.

**Entscheidung:** K7 rechnet **beide** Fassungen — vorab (4 geführte) und korrigiert (7 aus der Gebühr) — und weist beide aus. Das Urteil (J6) ist in beiden gleich.

---

# E-14 · J10 nimmt die STUNDEN des 10./11.10.2025 heraus, nicht ganze Abschnitte

**28.09.2026** · Korrektur der eigenen ersten Umsetzung.

**Entscheidung:** Ein Crash-Fall **endet** am 10./11.10.; in der Ansicht *ohne* fallen diese Abschnitte weg und bei allen anderen die Stunden dieser zwei Tage. Die erste Fassung hatte TAO/87 und SUI/54 (begonnen am 10.10. abends, liquidiert am 22.10. und 03.11.) als Crash gezählt.

---

# E-15 · Markpreis: ein Monat mit mehr als 1 % Abstand zum Spot ist ein anderes Instrument

**28.09.2026** · Datenentscheidung beim Laden (H9).

**Anlass:** Unter Vorgängernamen läuft im Archiv ein anderer Kontrakt weiter (A←EOS, KAIA←KLAY, S←FTM, RENDER←RNDR, POL←MATIC). Die Monatsmediane |Markpreis/Spot − 1| haben eine Lücke zwischen 0,53 % und 1,15 %.

**Entscheidung:** Grenze 1 % je Monat, gesperrte Monate zählen als fehlend (`hole_markpreis.py --sperre`). Im Markpreis-Modus von K6 kommen Einstieg und Tief aus **derselben** Reihe.

---

# E-16 · Die Rollen wirken auf verschiedene Ausgaben — keine Gewichte auf das Signal

**29.09.2026** · fachliche Prüfung auf Nutzerauftrag (*du musst prüfen und gegenprüfen, ob der Vorschlag halten kann*).

**Befund:** B (Bewegungserwartung) ist richtungslos (2.655: Spiegel 1,02–1,07; vola fällt als Richtung) und vergrößert Anstieg **und** Rückgang (2.655/2.662), in ATR kaum (2.667). C (ema_abstand) setzt sich nach oben fort (2.655), aber mit größerem Rückgang (2.642).

**Entscheidung:** A entscheidet **ob** (Signal), B **wie weit** (Potential, Geometrie), C mit der ATR **wie viel Hebel** (Bewertung 2). Umgesetzt im bestehenden `ROLLEN`/`KANDIDATEN`.

---

# E-17 · *Losfahren aus dem Stand* zuerst — die früheren Messungen waren verdeckt

**29.09.2026** · Korrektur meiner eigenen Empfehlung (*zurückstellen*), auf Nutzerfrage.

**Begründung:** 2.650/2.657/2.665 liefen über alle Anker, auch die fahrenden; rsi verdeckt die Lage (2.682/2.683). Vor der Messung R-R11 auf 2.665 und 2.657.

---

# E-18 · Der Sweet Spot wird als KURVE über den bisherigen Anstieg gemessen

**29.09.2026** · Nutzeranalogie *0 auf 20* fachlich eingeordnet: Stand, Anfahren, Fahrt; die Achse ist der bisherige Anstieg in eigener ATR (A4) — als Kurve, keine vorgegebene Schwelle.

---

# E-19 · PBO nur bei angeglichenem Auswahlanteil

**29.09.2026** · eigener Fehler in F3 der K5-Folge: die Varianten hatten verschiedene Anteile; die PBO-Werte (0,03–0,64) sind nicht auswertbar. Jede künftige PBO-Rechnung wählt je Variante denselben Anteil.


---

# E-20 · Beitrag, Kontext, Gewicht, Sperre — prüfbare Begriffe

**29.09.2026** · Nutzer *„präziser werden … mehrere Messungen, um das zu belegen"*, P1–P8 abgestimmt. **Beitrag** je Asset verschieden · **Kontext** für alle gleich, verschiebt alle Anker · **Gewicht** verändert, wie viel ein Beitrag wert ist (Zuwachs im selben Zustand) · **Sperre** nur bei Umkehr. Der Wirkort (A / C / D) wird gemessen.

---

# E-21 · Urteil ab 2024, 2022 nur Gegenprobe

**29.09.2026** · Nutzer *„der Markt hat sich seit 2021 massiv geändert … Fokus ab 2023 bzw. 2024"*. Fallzahl wird **nie** mit alten Jahren aufgefüllt; 2022 prüft nur, ob eine Regel dort **kippt**.

---

# E-22 · Das Wetter bleibt Auskunft (Abbruchregel)

**29.09.2026** · W2 (2.686): als Gewicht ab 2024 nicht nachweisbar (+0,029, Nullwelt P90 +0,112). Nach der vorab festgelegten Abbruchregel die letzte Wettermessung (Nutzer: *keine Messungen ohne Nutzen*).

---

# E-23 · Die Schwelle gehört auf die Summe — Kern zuerst

**29.09.2026** · Nutzer: *„wie können wir das festlegen, ohne die LAGE der ANDEREN Beiträge zu kennen?"* K5 ist zurückgestellt, bis die Summe steht. Stattdessen der **Kern** (Bewertung 1 = rsi, Bewertung 2 = ATR) Ende zu Ende als Test: Schritt 1 Bestätigung (2.688), Schritt 2 H0 (2.689), Schritt 3 Simulation.

---

# E-24 · Zahlen werden gemessen, nicht gewählt

**29.09.2026** · Nutzer: *„deine Wahl ist wie immer keine Wahl"*. Schwellen und Parameter per **vorab festgelegter Regel** auf dem Wahlzeitraum, **einmal** auf ungesehener Zeit bestätigt (so s = +0,035). Der Nutzer entscheidet nur Ziel, Risikobereitschaft (Veto) und Betrieb.

---

# E-25 · Fällt ein Schritt: Lösung, nicht *widerlegt*

**29.09.2026** · Nutzer: *„an der Messung herumschrauben NEIN — aber Fehler oder eine Aussage zum Ergebnis und mögliche Lösungen JA, MUSS."* Fehler prüfen, Annahmen **messen**, Aussage zum Ergebnis, Lösung als neue Vorabfestlegung.

---

# E-26 · Chance und Risiko im selben Fenster — das Fenster ist eine Achse

**29.09.2026** · Nutzer: *„Hebel ist kurz, schnell, hoch — hier entscheiden Stunden … es geht um das ZEITFENSTER."* H0 über 6 / 12 / 24 h (2.689). Befund: der Kern ist ein **Tageshandel** (+5 % im Median nach 19–20 h) — Haltedauer und Ziel werden in Schritt 3 gemessen.

---

# E-27 · Die Liquidationsgrenze wird in der Simulation gemessen (Vorschlag)

**29.09.2026** · Nutzer: *„ich stelle das Risiko über den Hebel ein … ich hoffe, das ergibt sich aus der Messung für Schritt 3."* Vorschlag für die Voranalyse Schritt 3: jede Grenze (0,5 / 1 / 2 / 5 %) simulieren, gewählt nach vorab festgelegter Regel (größtes Kontowachstum nach Kosten, bei Gleichstand die vorsichtigere); das Risikomodell bleibt nur aus der Liquidation kalibriert; Nutzer-Veto möglich.


---

# E-28 · Bewertung 1 = Ereignis + Potential-Summe; die Chance ist Auskunft, der Spiegel ist Pflicht

**30.09.2026** · Nutzer-Ja zu L4 Q1 (`Voranalyse_L4_Summe_30_09.md`).
- **Warum:** Die Glieder, die tragen (ema_abstand_atr, volumenschub, Ruhe 48 h), heben das **Potential** und nicht die Chance (2.692). Auf der Chance summiert fielen sie heraus.
- **Die Form:** Der Kern bleibt das **Ereignis** (*ob*), die **Summe** misst das erwartete Potential (*wie weit*, Rolle B), und die Schwelle wird per Regel gemessen.
- **Die Absicherung:** das Regelwerk 2.657/2.662, *mehr Potential ist oft nur mehr Bewegung*. Das Potential zählt nur, wenn der **Spiegel** hält: Das Ereignis oben muss stärker zunehmen als das Ereignis unten (L4-5, vor der Rechnung festgelegt).


**Nachtrag 30.09. (2.693):** Die Bedingung ist **nicht erfüllt**. Der Spiegel fällt in 4 von 4 Mengen. E-28 greift damit **nicht**,
und Bewertung 1 bleibt **Ereignis (Kern + Ruhe 48 h) + Chance**. Die Potential-Glieder (Wucht) sind Rolle B und gehen in die
Positionsführung und die Hebelstufe. Es ist keine neue Entscheidung nötig: E-28 hatte diese Bedingung von Anfang an.


---

# E-29 · Spiegelprobe ist Pflicht bei jedem Potential- oder Bewegungsmaß

**30.09.2026** · Aus 2.693. Die Wucht hob das Potential in 4/4 Mengen, und erst der Spiegel (+5 % binnen 24 h gegen −5 % binnen
24 h) zeigte, dass es **mehr Bewegung in beide Richtungen** ist. Das Maß *Rückgang vor dem Hoch* sieht den Rückgang nach dem Hoch
nicht. ➤ Ab jetzt läuft der Spiegel bei jeder Messung mit, die Potential, MFE oder eine Bewegungsgröße hebt, als **Urteilsbedingung**.

---

# E-30 · Urteil auf den unverzerrten Mengen; bestand ist Auskunft, wenn die Mengen auseinanderlaufen

**30.09.2026** · Aus 2.694. Nur bestand gewann (×1,23), die drei unverzerrten Mengen verloren (×0,63..×0,68). Der Rohvorteil liegt in
bestand fast doppelt so hoch, weil dort die **eingestellten** Paare fehlen (2.668/2.669). ➤ Die Regel ≥ 3/4 bleibt. Laufen bestand
und unverzerrt auseinander, gilt das Urteil der **unverzerrten** Mengen, und bestand wird als überlebensverzerrt ausgewiesen.

---

# E-31 · Untere Grenzen in v̂ gelten nur in der Menge, auf der sie gemessen sind

**30.09.2026** · Aus 2.695. Der Vorsprung v̂ kommt je Menge aus eigenen rollierenden Modellen und eigenem geschrumpftem Normal. Die
Kanten der *Tiefe davor* aus bestand 2024 trennten in unverzerrt:1 **335 gegen 5.326** Einstiege. ➤ Kandidaten, die aus v̂
abgeleitet sind, bekommen Kanten **je Menge** (auf deren 2024) oder werden nur in bestand beurteilt. Die Kern-Schwelle s ist kaum
berührt (Einstiege je Menge 10.534–11.844). Für den Betrieb heißt das: dieselbe Grundgesamtheit wie in der Messung.

---

# E-32 · Begriff „Kern-Short“ (Nutzer 30.09.)

**30.09.2026** · Nutzer: *„bitte abgrenzen zur Short-Strategie Krypto, damit keine Verwechslung passiert."* ➤ Der Messarm W3 heißt
ausschließlich **Kern-Short**. Er ist **nicht** die SHORT-Richtung der heutigen Betriebssignale und **nicht** die Absicherung mit
Short-Produkten (`agent/absicherung_fakten.py`). Beide bleiben unberührt. Den Namen *Short-Strategie* verwendet der Neubau nicht.


---

# E-33 · REGEL0 als festgeschriebene Ausgangslage; A und B, nicht C/D/E (Nutzer 30.09.)

**30.09.2026** · Nutzer: *„A und B sind Optionen, die ohnehin sinnvoll sind. C, D, E sehe ich aktuell gar nicht als Option für unseren
Umbau … eine REGEL0 mit allen korrekten Parametern festschreiben und mit allen zur Verfügung stehenden Mitteln das Regelwerk
optimieren und ausreizen."*
- **REGEL0** ist der Nullstand. Jede Optimierung wird gegen REGEL0 gemessen (R-R11: erst reproduzieren).
- Der Entwurf steht in `Basisinfos/REGEL0_Hebel_Entwurf_30_09.md` und wird erst nach Nutzer-Ja festgeschrieben.
- Der Vorwärtstest (M1-2 Teil B) ist zurückgestellt. Die Regel K_IG < 1 bleibt eingefroren, aber ohne laufenden Auftrag.


---

# E-34 · Optionen R und L; Einordnung zur Produktion (Nutzer 30.09. abends)

**30.09.2026** · Nutzer: *„Ja, R und L in den Plan aufnehmen."* Dazu:
- *„Die Konzentrationen sind marktgetrieben … in der Praxis irrelevant. Es wird eine von mir selektierte Assetliste gehebelt. Die Anzahl
  und Auswahl der Signale nehme ich vor."* ➤ Die **Ballung** der Signale und der **Rückgang** des Simulationskontos, das *jedes* Signal
  gleichzeitig handelt, sind **kein** Grund gegen den Einsatz. Das ist eine Eigenschaft der Messanlage und nicht des Betriebs. Mein Punkt 2 aus der
  Einschätzung zur Produktionsreife ist **zurückgenommen**.
- *„Der Beleg kann nur in Produktion erfolgen … aktuell haben wir ein nicht funktionierendes System — wenn dieses durch ein ‚nicht 100
  Prozent optimales' ersetzt wird, ist es ein Erfolg. Das bedeutet nicht, dass es sofort eingesetzt werden soll, aber die
  Rahmenbedingungen lassen es nicht zu, es zu perfektionieren."* ➤ Der Maßstab ist **besser als heute und ehrlich belegt**, nicht perfekt.
- **Messbar nachzuziehen (Vorschlag):** REGEL0 auf der **Hebel-Assetliste des Nutzers** (`asset_hebel_settings`, nur lesend), damit die
  Grundgesamtheit dem Betrieb entspricht.

- **Nachtrag (Nutzer 30.09. spät):** *„Bei 3. zu den Mindestbedingungen reden wir noch einmal, wenn wir zu diesem Schritt kommen. Ich denke,
  wir können und müssen die bestehende Hebel- und Spot-Achse (laut Plan) ersetzen, ein Parallelbetrieb wird schwierig. Nach der
  Assetliste gehen wir nach deinem korrigierten Plan und REGEL0 (auf REGEL1 etc.) vor."* ➤ Der Schattenbetrieb ist **nicht** gesetzt.
  Die Mindestbedingungen werden beim Schritt Betrieb abgestimmt.


---

# E-35 · Labor-only ist FAIL — die Betriebsprüfung gehört in jeden Schritt (Nutzer 30.09.)

**30.09.2026** · Nutzer: *„Wenn wir eine Lösung haben, die nur am Desktop im Labor funktioniert, ist es ein FAIL."*
➤ Eine Regel ist erst dann fertig, wenn sie **am Notebook** mit den dort verfügbaren Daten, derselben Grundgesamtheit und ohne
Handgriff am Desktop dieselben Signale erzeugt. Jede Voranalyse und jede REGELn bekommt die Betriebsprüfung B1–B9
(`Plan_Hebel_fuenf_Phasen_27_09.md` (Abschnitt PLAN UND VORGEHEN AB 30.09.)). Ein monatliches Training am Desktop mit Übergabe von Hand ist ebenfalls FAIL.


---

# E-36 · REGEL0 festgeschrieben (Nutzer 01.10.2026)

**01.10.2026** · Nutzer: *„Ja, REGEL0 festschreiben, prüfen und gegenprüfen."*
- **REGEL0** = Kern (rsi-Ersteintritt s = +0,035, Ruhe 48 h, Einstieg 1 h später, eigenes Normal ab 240 h, J) · Hebel (ATR, Grenze 2 %, Markpreis) · Erfolgsmessung (24 h ohne Ziel und Stop, Bitpanda-Kosten).
- Die Grundlage: 2.688–2.699, der Showstopper Mindesthistorie behoben (2.698), die Schwelle auf der vollständigen Menge bestätigt (2.699).
- Festgeschrieben im Dokument `REGEL0_Hebel_Entwurf_30_09.md` (Dateiname historisch) und im Code `hebel_neubau.REGEL0`. Die Wache prüft die Referenzzahlen gegen die Belege.

**Nachtrag 25.10.2026 (E-141, Prüfbericht):** Die Tagesblock-Bedingung B6 prüfte gegen 0 statt gegen den Versatz (E-11). Gegen das Nullmittel hätten unverzerrt:2 und :3 nicht bestanden (2 von 4). Die REGEL0 war damit schon bei der Festschreibung nicht voll bestätigt; heute ist sie durch E-139 überholt.

---

# E-37 · BTC in die REGEL0 aufgenommen (Nutzer 01.10.2026)

**01.10.2026** · Nutzer: *„Ja, BTC aufnehmen."* Grundlage 2.701: technisch sauber (die übrigen bitgleich), statistisch nicht nachweisbar (~30 Signale je Jahr),
wirtschaftlich unschädlich (Konto um null, keine Liquidation).
- BTC ist **handelbares Asset** der REGEL0, mit dem Vermerk **nicht nachgewiesen, unschädlich**.
- Modell, Marktmitte und ATR-Training bleiben **ohne** BTC (`--mit-btc`). Die REGEL0-Referenz gilt ab jetzt mit BTC (`hebel_neubau.REGEL0`, Belege `Basisinfos/BTC_01_10/`).


---

# E-38 · A abgeschlossen (nicht bestätigt), weiter mit B (Nutzer 01.10.2026)

**01.10.2026** · Nutzer: *„deine Empfehlung – A, dann B, und eigentlich kannst du, wenn es passt, die Ursache für die Verluste behandeln – aber du bist hier der Experte."*
Dazu: *„die Minus-Trades und die Marktphasen sind ohnehin ein eigenes Thema und können nicht vollends durch eine einfache mathematische Rechnung gelöst werden."*
- **A ist abgeschlossen** (2.702, 0/4). Keine weitere Ursachenmessung zu A auf 2025–26. Die REGEL0 bleibt 24 h ohne Stop.
- **Nächster Schritt B** (M1-3 Kern stabilisieren), Entwurf `Voranalyse_B_Kern_stabilisieren_01_10.md`. Die Ursache der Verluste geht als **Auskunft** (Teil 0) hinein, wo sie zu B passt.
- **Marktphasen** (Regime, Verlusthandel im Gegenwind) bleiben ein **eigenes Thema** (R), nicht durch eine einfache Rechnung zu lösen.

---

# E-39 · B vorläufig geschlossen, weiter mit L (Nutzer 01.10.2026)

**01.10.2026** · Nutzer: *„Zu B: ja, vorläufig schließen. Die 2x als max. Hebel ist eigenartig, lassen wir es so stehen. Ja, Voranalyse L."*
- **B** (2.703) ist **vorläufig geschlossen**. F0 bleibt. Das Springen des Signalangebots bleibt eine bekannte Eigenschaft und ist kein Verlusttreiber.
- **Stufe 2x** (nur bei sehr hoher ATR gewählt, in 4/4 Mengen roh negativ, 25–98 Handel): Die Beobachtung bleibt **stehen**, es gibt **keine** Regel daraus.
- **Nächster Schritt L** (Liquidität). Vor dem Entwurf gibt es ein Gespräch über die offenen Grundfragen.


---

# E-40 · Datenbasis: alles halten, was Binance stündlich führt (Nutzer 01.10.2026, O11)

**01.10.2026** · Nutzer: *„Wir benötigen die notwendige Datenbasis … eine Selektion auf bestimmte Assets ist nicht sehr sinnvoll"* ·
*„wir nehmen alles, was es gibt, vor allem, wenn es im Bestand ist"* · *„Ja wie empfohlen"* (Frage 4) · *„AIOZ und XDC nehmen wir aktuell in Kauf"*.
- **Alles halten statt nach Listen nachladen:** alle Krypto-Assets mit Binance-Stundenkursen (Spot oder Futures, je Asset die **längere** Historie), in **eigenen**
  Dateien `data/stundenkurse_alle.db` und `data/markpreis_alle.db`. Die Messbasis bleibt unberührt.
- **Futures nur als Kursquelle**, gehandelt wird bei Bitpanda. Gleichwertigkeit gemessen (2.705).
- **Zuordnung Bitpanda → Binance** in **einer** Tabelle `Basisinfos/symbol_zuordnung.csv` (nur Ausnahmen) mit Preisprüfung. Eine **Kollision** (anderer Coin unter gleichem Kürzel)
  wird **gesperrt** (2.707).
- **Frage 4: bewerten, nicht trainieren** (wie BTC E-37). Das Modell, die Marktmitte und das ATR-Training bleiben bei der Messbasis (116), damit die REGEL0 für alle bisherigen Assets **bitgleich** bleibt.
  Die neuen Assets tragen nachweislich (2.706).
- Die **Lernmenge per Regel** (O12) ist ein eigener, späterer Schritt (Nutzer: *„die müssen wir stabil über die Zeit hinbekommen"*).

# E-41 · Nächster Schritt: Schritt 7, die Betriebsvorbereitung am Notebook (Nutzer 02.10.2026)

**02.10.2026** · Nutzer: *„Ja, 1. wie von dir empfohlen."* Die Alternativen O12 (Lernmenge per Regel) und die umgekehrte Liquidität als Gewicht (2.704) bleiben offen.
- Inhalt: Stundenkurse und Markpreise am Notebook (Historie übertragen, dann laufend nachladen), Monatstraining als Job, R-R11 am Notebook gegen die REGEL0-Belege,
  täglicher Katalog- und Preisabgleich mit Meldung, Mail, Mindestbedingungen (Nutzer: *„reden wir, wenn wir zu diesem Schritt kommen“*).
- Zuerst eine **Voranalyse** zur Abstimmung (Ist-Stand am Notebook, Leser und Schreiber, Risiken). Gebaut wird nach dem Ja.


---

# E-42 · Schritt 7: Umfang, Rollen, Datenübertragung, Betriebsparameter (Nutzer 02.10.2026)

**02.10.2026** · Nutzer: *„Ja, F1 bis F2 wie vorgeschlagen"* · *„rascher Einsatz am NB, würde eine fertige und geprüfte Datei auf das NB per USB kopieren"* ·
*„Dateien sind am NB und korrekt"* · *„Ja, so eintragen, Fortsetzung als REGEL1-Kandidat aufnehmen – die Themen Positionsführung und Ausstieg sind ohnehin im Plan
zu berücksichtigen – nur echte offene Positionen."*
- **F1:** Die REGEL0 ersetzt **nur den Hebel**. Die Rollen-Kette schlägt keinen Hebel mehr vor, ihre Spot-Entscheidungen laufen weiter.
- **F2:** Die REGEL0 **löst aus**, die LLM-Rollen prüfen und kommentieren nur.
- **F3:** Die Historie (vier Datenbanken, 2,7 GB) kam **per USB** ans Notebook, mit SHA-256-Prüfsummen auf beiden Seiten (`pruefe_uebertragung.py`). Laufend lädt ein **eigener Nachlader** im Betrieb.
- **Betriebsparameter der REGEL0** (ohne neue Zahl): Prüfzeitpunkt jede volle Stunde, alle Assets. **Kein eigener Cooldown**, die Ruhe 48 h wirkt je Asset (gemessen mindestens 49 h, Median 6,8 Tage).
- **REGEL1-Kandidaten** (O13): Fortsetzung als Einstiegstyp · Positionsführung und Ausstieg **nur für echte offene Positionen**.
- **F4** (Mindestbedingungen, versionierte Regeln, offene Punkte 4–7) ist noch im Gespräch.


---

# E-43 · Schritt 7, F4 Punkt für Punkt (Nutzer 02.10.2026)

**02.10.2026** · Nutzer: *„Punkte 1 bis 5 müssen wir Schritt für Schritt durchgehen. 1. Ja, aber bei kritischen Punkten ist eine Änderung unter der Woche auch zulässig.
2. Ja, als START in der ersten Phase für M1 der Einstiegskette – die echten und korrekten Ausstiegsmails und Regeln über die Positionsführung müssen nachgelagert korrekt
umgesetzt werden. 3. Hier gibt es schon Deckel und Altbestand, das müssen wir analysieren und festlegen. 4. Ja, aber nicht bei allen Assets, ist zu vernachlässigen.
5. Wieder ein eigener großer Punkt, ich möchte die alte und falsche SPOT-Kette nach dem Hebel ersetzen, und somit kann diese vorerst stillgelegt werden. Du musst nur
einplanen, dass die Einstiege gleichzeitig geprüft werden, aber später eigenständig bewertet werden – je Strategie ein eigener Pfad für die Ablaufkette."*
- **1 Versionierte Regeln:** Live läuft eine festgeschriebene Fassung, gewechselt wird zu festgelegten Zeitpunkten mit Freigabe. **Ausnahme:** Kritische Punkte dürfen auch unter der Woche geändert werden (neue Version, Vermerk).
- **2 Ausstieg (Start M1):** Ausstiegszeit in der Einstiegsmail und eine Erinnerung nach 24 h. Die echten Ausstiegsmails und Regeln zur Positionsführung kommen nachgelagert (O13).
- **3 Positionsgröße:** offen. Bestehende Deckel und Altbestand werden **analysiert**, dann festgelegt.
- **4 Hebelstufen 2/3/5x:** gedeckelt auf das, was das Asset bei Bitpanda erlaubt. Dass nicht jedes Asset alle anbietet, ist vernachlässigbar.
- **5 Spot:** Die alte Spot-Kette wird **nach dem Hebel ersetzt** und kann **vorerst stillgelegt** werden. **Architektur:** gemeinsame stündliche Einstiegsprüfung, **je Strategie ein eigener Bewertungspfad und eine eigene Ablaufkette** (Hebel = REGEL0, Spot später eigene Regel).


---

# E-44 · Positionsgröße der REGEL0: Startwerte, jederzeit anpassbar (Nutzer 02.10.2026)

**02.10.2026** · Nutzer: *„Müssen wir dies final festlegen? Kapitalschutz ist meine Angelegenheit und sollte nicht im Mittelpunkt stehen. Wenn das System funktioniert,
kann man nachschärfen."* · *„Mach einen Vorschlag für je Trade von 300 bis 800 Euro max. Einsatz, für max. 4 Trades gleichzeitig"* · *„Ja, so als Startwerte eintragen …
baue es so, dass dies einfach und flexibel angepasst werden kann bei Bedarf."*
- **Gleicher Positionswert je Trade 1.500 €.** Der Einsatz folgt aus der Hebelstufe der REGEL0: 5x → 300 €, 3x → 500 €, 2x → 750 €, begrenzt auf 300–800 €.
- **Richtwert 4 gleichzeitig, keine Sperre:** Ab dem fünften Trade vermerkt die Mail *Richtwert erreicht*, das Signal kommt trotzdem (gemessen: 41 % der Signale der Hebel-Liste kamen bei schon 4 offenen und waren nicht schlechter).
- Der alte **Gesamtdeckel** (3 % Risiko bis zum Stop) gilt für die REGEL0 nicht (sie hat keinen Stop).
- **Anpassbar** in `Basisinfos/regel0_betrieb.yaml` (bewusst nicht in `config.yaml`, die am Notebook lokal abweicht), Rechnung `agent/regel0_groesse.py`, bewacht von `pruefe_pakete.py --paket Regel0Betrieb` (prüft das Verhalten, nicht die Werte).

*(Muss/Soll/Kann der Zeile Hebel Long, **E-249**: die **Rechnung** der Positionsgröße mit anpassbaren Werten ist Muss; die REGEL0-Ausgestaltung (gleicher Positionswert, Richtwert ohne Sperre) geht mit REGEL0 zu **R**.)*

*(Nachtrag 18.12., **E-296**: Ort der Werte wird **mit dem Bau in P3** (Maske nach R) die Einstellungs-Ablage **am NB**, änderbar aus der App; die Datei liefert dann nur den Startwert, eine spätere Dateiänderung meldet die Prüfung, `pruefe_pakete.py --paket Regel0Betrieb` wird umgebaut. **Bis dahin gilt die Datei.** Die Werte bleiben deine Sache, kein neuer Deckel.)*

# E-45 · S7-2 Betriebsrechnung: Teil 0, Grundgesamtheit, ein Rechenkern, Signalkreis (Nutzer 02.10.2026)

**02.10.2026** · Nutzer: *„Ja F-a bis F-d wie vorgeschlagen, prüfen und gegenprüfen – das Thema Einstiege und Anzahl der Signale müssen wir als eigenen und
längeren Punkt behandeln – aktuell sind es nicht so viele Assets mit Hebelschalter, denke ich. Aber das solltest du über den NB-Export ohnehin feststellen können."*
- **F-a Teil 0:** Die Wirkung des Vorgriffs in der Schrumpfung (B-1) wird **gemessen**, mit der kausalen Fassung K (Vormonat) und der vorab festgelegten Regel aus
  `Voranalyse_Schritt7_Betrieb_02_10.md` §12.3.
- **F-b Grundgesamtheit:** Der Betrieb trainiert auf **bestand** (die 116 der Messbasis), bewertet werden zusätzlich BTC und die Listen. Das gilt bis O12.
- **F-c:** S7-2 und S7-3 sind **ein Rechenkern** (`agent/regel0_rechnung.py`).
- **F-d Signalkreis:** Signale kommen nur für Assets mit **eingeschaltetem Hebel-Schalter**. Bewertet werden alle mit Daten, als Auskunft.
  NB-Export 02.10. 12:42: **25 von 44** Einträgen an (Opt-in, ohne Eintrag = aus).
- **Eigener, längerer Punkt O18:** Einstiege und Signalanzahl. Er wird **nicht** in S7-2 entschieden.
- **Nachtrag 02.10. (Teil 0, 2.708):** Die Regel aus F-a ist in **4 von 4** Mengen erfüllt (3 bitgleich, unverzerrt:3 98,7 %, Betriebsreferenz bitgleich).
  Damit gilt **REGEL0.1** (kausale Schrumpfung aus dem Vormonat) als Fassung für den Betrieb. Das ist **keine neue Nutzerentscheidung**, sondern die Folge der vorab
  festgelegten Regel.
*(Hebel-Liste neben dem Urteil: **E-260** (HL5) — die F-d-Liste vom NB wird als Auskunft neben dem Hebel-Urteil ausgewertet, mit Zufallslisten; ab 03.10. die jeweils gültige Liste aus `hebel_schalter`.)*

# E-46 · S7-4: die REGEL0 in der Mail, der alte Hebelweg aus (Nutzer 03.10.2026)

**03.10.2026** · Nutzer: *„Ja S7-2b so vorbereiten … aber ich möchte sehr rasch in Produktion damit, am besten sofort"* und *„Ja D1 bis D4 wie vorgeschlagen,
prüfen und gegenprüfen"*.
- **D1 (B-9):** Die Signalmail kommt **sofort** mit der **vorläufigen** Stufe. Weicht die endgültige ab (rund 1,6 %), folgt eine kurze **Korrektur**.
- **D2:** Die Hebelstufen je Asset bei Bitpanda sind noch nicht als Daten da. Die Mail nennt die REGEL0-Stufe mit dem Hinweis, das Bitpanda-Angebot zu prüfen.
- **D3:** **kein** Kommentar der LLM-Rollen in dieser Fassung (F2 kommt in der zweiten).
- **D4:** **Testwoche** bis 10.10. als Vermerk in Betreff und Text (E-43). **O18** behoben: Die Migration der Hebel-Schalter läuft nur einmal, ohne Eintrag gilt *aus*.
- Mit S7-4 gilt F1 vollständig: **Neue Hebel-Einstiege kommen nur noch aus der REGEL0.** Schalter `alter_hebelweg_aus` in `Basisinfos/regel0_betrieb.yaml`.
*(Hebel-Liste: **E-260** (HL5) — die stille Migration der Schalter bis 03.10. (O18) begründet den Vermerk „rückschauverzerrt“ für die Zeit davor mit.)*

---

# E-47 · S7-5: neue Listings, Preisabgleich, gesperrte Kürzel (Nutzer 03.10.2026)

**03.10.2026** · Nutzer: *„Ja F-1 bis F-5 wie vorgeschlagen, prüfen und gegenprüfen"* (`Voranalyse_Schritt7_Betrieb_02_10.md` §16).
- **F-1:** S7-5a bis S7-5d werden gebaut. Neu gelistete Binance-Paare kommen am NB **täglich** in `stundenkurse_alle.db`/`markpreis_alle.db`, nie in die Messbasis. Vor jeder Signalmail werden die Kurse von Bitpanda und Binance verglichen, ab 5 % geht keine Mail raus. Gesperrte Kürzel gelten für alle Mengen. Der Teilexport zeigt, was nicht gemailt wurde.
- **F-2:** Ist der Ticker nicht erreichbar, geht die Mail **trotzdem** raus, mit dem Vermerk *Kurs nicht gegengeprüft*.
- **F-3:** Tokenisierte Aktien und Wrapped Token **bleiben** in der Datenbasis, ohne Aufzählungsliste. In der Signalbilanz werden sie getrennt ausgewiesen.
- **F-4:** Die Neuaufnahme läuft täglich, ab 02:00 UTC im Stundenjob, vor dem Nachladen.
- **F-5:** S7-5 kommt ans NB **nach** den Kontrollen K-S7-3/K-S7-4. Am 03.10. ist K-S7-3 bestanden und K-S7-4 fehlerfrei; die erste REGEL0-Mail steht noch aus.
- Gegenprüfung `Basisinfos/Rechenkern_02_10/pruefe_s75.py` 15/15. Wache `--paket Regel0Betrieb` 26/26.

---

# E-48 · Stop-Nachzieh-Sammelmail: Spot-Positionsführung, bleibt an, kein Doppelversand (Nutzer 03.10.2026)

**03.10.2026** · Nutzer: *„ok zu SN1 bis 4 — Abschalten nicht zwingend notwendig, da geringe Anzahl an Mails kommt, und dann vergisst man den Punkt nicht"* (`Voranalyse_Schritt7_Betrieb_02_10.md` §18).
- Die Mail betrifft heute **nur den Spot-Bestand** (67 von 67 Empfehlungen Spot LONG, keine Hebel). Sie wird unter **O14 Spot-Positionsführung** neu entworfen: je Position, nur echter Bestand, Regel nach heutigem Standard.
- Sie bleibt bis dahin **an** und wird nicht verdichtet.
- Der **doppelte Versand** an Neustart-Tagen ist behoben: Nachgeholt wird nur, wenn die Uhrzeit heute schon vorbei ist (`nachholen_jetzt`).

---

# E-49 · Der Hebel-Tab zeigt die REGEL0 (Nutzer 03.10.2026)

**03.10.2026** · Nutzer: *„In der GUI gibt es einen Hebel-Tab, diesen sollte man wiederverwenden, wenn möglich"* und *„Ja H-1 bis H-4 wie vorgeschlagen, prüfen und gegenprüfen"* (`Voranalyse_Schritt7_Betrieb_02_10.md` §17).
- **H-1:** Die REGEL0-Signale kommen in **dieselbe** Liste (These *REGEL0 24 h*). Das Detail ist derselbe Text wie die Mail, dazu der Mailstand. Die Ablage wird nur gelesen.
- **H-2:** *Jetzt analysieren* ist **gesperrt**, solange der alte Hebelweg aus ist, sonst entstünde von Hand ein Parallelbetrieb (F1).
- **H-3:** Bei offenen Positionen steht der REGEL0-Vermerk mit Ausstiegszeit. Das ist eine Brücke bis O13.
- **H-4:** Der Tab geht mit dem nächsten Pull ans NB. Die Oberfläche berührt weder die Rechnung noch die Mails.
- Gegenprüfung `pruefe_h17.py` 23/23. Wache `--paket Regel0Betrieb` 33/33.

---

# E-50 · Die LLM-Ebene der REGEL0 wird NEU gebaut (Nutzer 03.10.2026)

**03.10.2026** · Nutzer: *„Lege den LLM Block so an, dass wir diesen analog zur deterministischen Komponente neu konstruieren und die alte ab sofort vollständig ersetzen"* und *„sofortiger Umbau, testen, analysieren und simulieren - dann in Produktion mit eMail und Charts. Diesen Bereich können wir nicht so einfach bauen wie die REGEL0: 1. zuerst prüfen, welche Informationen jede Rolle erhalten soll, um einen sinnvollen Beitrag zu liefern, 2. wie soll dies in den Prompt - hier gab es bereits Erkenntnisse aus dem 1. Bau, 3. weitere tragende Beiträge werden nachgelagert eingebaut. Spot kann vorerst so bleiben, wenn es einfacher ist - ich brauche diesen nicht."*
- Die LLM-Ebene der REGEL0 wird **neu gebaut**. Übernommen werden die Befunde des ersten Baus, nicht der Prompt-Code. Sie löst §19 L-a bis L-f ab.
- Reihenfolge:
  1. Information je Rolle.
  2. Prompt aus den Erkenntnissen des ersten Baus.
  3. Bau im Schatten, testen und simulieren: Rückspiel mit anonymer Eingabe samt Kontaminationsprobe, gegen eine Regel auf denselben Eingaben und gegen den Zufall.
  4. Produktion mit Mail und Charts.
  5. Weitere tragende Beiträge nachgelagert, etwa Text.
- **Spot bleibt** auf der alten Rollen-Kette, bis O14 sie ablöst. Der Nutzer braucht ihn nicht.

---

# E-51 · Das Rollenmodell M3 als Startfassung des LLM-Neubaus (Nutzer 03.10.2026)

**03.10.2026** · Nutzer: *„Ja N-a bis N-h wie vorgeschlagen"*, *„Ja R-1 bis R-4 wie vorgeschlagen, prüfen und gegenprüfen. Wichtig: Das Rollenmodell soll beim Testen und Simulieren u. U. noch einmal geprüft und angepasst werden können"* (`Voranalyse_Schritt7_Betrieb_02_10.md` §20, §20.10, §20.11).
- **N-a bis N-h:**
  - Nur Information, die live für alle REGEL0-Assets und für 2025–26 in derselben Form vorliegt. Das sind Umfeld und Kurs-/Volumenstruktur.
  - Aus der REGEL0 bekommen die Rollen nur den geplanten Handel, nicht deren Bewertung.
  - Rückspiel mit Kontaminationsprobe und Vergleichsarmen.
  - Der Mail-Block geht in jedem Fall mit Messstand in die Produktion. Die Charts kommen sofort.
  - P-T (Text) und Funding nachgelagert, Modell gemini-3.5-flash-lite.
- **R-1:** Rollenmodell **M3**.
  - Markt und Trader unabhängig voneinander.
  - Der LLM-Entscheider gibt das **Gesamturteil** über den REGEL0-Handel aus den Ergebnissen der beiden. Er kippt nichts.
  - Der Gegenprüfer mit Fremdquellen kommt nachgelagert.
- **R-2:** Der Markt wird nur bei geänderten Fakten neu gefragt.
- **R-3:** Rückspiel mit fest n = 1.000 je Rolle, ohne Aufstocken.
- **R-4:** Die Spot-Kette wird vor dem Rückspiel mit einem **eigenen** Schalter angehalten, nicht über `aktiv_fuer`. Ich gebe vorher Bescheid.
- **M3 ist eine Startfassung.**
  - Das Modell steht als Rollenkatalog in einer Konfigurationsdatei, Anpassen ist eine neue Fassung.
  - Die Einstiege werden vorab in eine **Entwicklungsmenge** und eine **unberührte Bestätigungsmenge** geteilt.
  - Prüfpunkte P1 bis P4 mit vorab festgelegten Folgen. Eine Änderung am Rollenmodell selbst entscheidet der Nutzer.

---

# E-52 · Sofortfassung des LLM-Blocks geht vor der Messung in die Produktion (Nutzer 03.10.2026)

**03.10.2026** · Nutzer: *„Ok, Charts und N1 bauen, prüfen und gegenprüfen. Zur Dauer: Hier brauchen wir eine Sofortlösung (Simulation etc.), mit dieser gehen wir in die Produktion, und die adaptierte und gemessene Lösung muss später final kommen."* Nachgereicht: *„optimal wäre dann ein selbstjustierendes System."*
- Die **Sofortfassung** (Rollenmodell M3, Fassung `0.1-sofort`) geht nach dem Bau (N1, N2) und einem **Kalibrierlauf mit Simulation** in die Mail. Der Kalibrierlauf prüft P1: Antworten formgültig, Stufenverteilung, Wiederholung, Anonymität, Ende zu Ende in der gerenderten Mail.
- In der Mail steht sie ausdrücklich als **Sofortfassung, ungemessen**.
- Die **gemessene Fassung** ersetzt sie später, nach Rückspiel (N4) und Bestätigung (P3).
- Die **Charts** kommen sofort.
- *Selbstjustierend:* als Planpunkt aufgenommen (O21), zur fachlichen Prüfung. Siehe dort.

# E-53 · Fassung 0.1e: Trader mit fünf Stimmen, Entscheider ausgesetzt, Block in der Mail (Nutzer 04.10.2026)

**04.10.2026** · Nutzer: *„Ja, nur für die aktuelle Messung und Bewertung. Halte im Plan fest, dass die LLM-Stufen und der Entscheider erneut fachlich und technisch geprüft werden."*
- **M1 vorläufig:** Der Entscheider ist ausgesetzt, weil er mit nur dem Trader als Eingang ein Echo war (39 von 40). Er ist nicht gestrichen: Prompt, Code und Wache bleiben, der Rollenkatalog schaltet ihn.
- **5 Stimmen** je Rolle (P1-c 90 %), Zeitgrenze je Signal **120 s** (aus der Messung), der Block steht **in der Mail** als *Sofortfassung, ungemessen*.
- **Neuprüfung festgelegt (O22):** Die Urteilsstufen und der Entscheider werden mit dem Rückspiel N4 erneut fachlich und technisch geprüft. Vorher wird nicht optimiert, weil ohne Ausgang keine Zielgröße da ist (Voranalyse_Schritt7 §20.12.5).

# E-54 · Spot-Neubau analog dem Hebel – zuerst nur Voranalyse und Analyse (Nutzer 04.10.2026)

**04.10.2026** · Nutzer: *„Ich würde gerne den Spot-Ast neu umbauen, analog dem Hebelablauf"* und dann *„Ok, ja, vorerst nur eine Voranalyse und Analyse, damit wir die Grundlage aus fachlicher und technischer Sicht haben. Trage dies in die Planung ein."*
- Plan O23 (Inhalt V-1 bis V-6), Dokument `Voranalyse_Spot_Neubau_04_10.md`. Gebaut wird erst nach Abstimmung. Am Betrieb kommt Spot **nach** der Hebel-Umstellung (Schritt 8): Der Hebel hat Vorrang.
- Nur lesend und deterministisch am Desktop, parallel zum LLM-Rückspiel N4 (das hängt am Kontingent, nicht an der Rechenzeit).
- Die alte Spot-Kette läuft unverändert weiter. Ob sie angehalten wird, ist offen beim Nutzer.

# E-55 · Halt bei Spot; zuerst Hebel (Mails und LLM); Ausstiegserinnerung nur bei offener Hebelposition (Nutzer 04.10.2026)

**04.10.2026** · Nutzer: *„So, wir machen nun Halt bei Spot. Notiere alles bisher Vorgeschlagene in den jeweiligen Dokumentationen und im Plan, mit dem Hinweis, dass eine Totalüberarbeitung, die Machbarkeit und die offenen Punkte behandelt werden müssen. Zuerst kümmern wir uns darum, dass die Hebelfunktion – E-Mails und LLM – sauber funktioniert.“* *„Einen Punkt werden wir sofort ändern: Ausstiegsmails von nicht offenen Hebelpositionen.“*
- **Spot (O23) ist angehalten.** Die Voranalyse und alle Vorschläge stehen als **notiert, nicht abgestimmt** in `Voranalyse_Spot_Neubau_04_10.md`. Vor einer Wiederaufnahme: Totalüberarbeitung, Machbarkeit, offene Punkte. Die alte Spot-Kette läuft weiter (O24 regelt den rechtzeitigen Stopp ihrer LLM-Aufrufe).
- **Vorrang:** Die Hebelfunktion – REGEL0-Mails und LLM-Prüfblock – muss sauber laufen.
- **Ausstiegserinnerung (REGEL0, 24 h):** Sie geht nur noch, wenn bei Bitpanda eine **offene LONG-Hebelposition** in diesem Asset besteht. Fachliche Ausgestaltung (meine Entscheidung, Begründung in Voranalyse_Schritt7 §21):
  - Ist der Positionsstand **unbekannt** (Bitpanda-Abgleich veraltet ≥ 1 h, nie gelaufen, nicht lesbar), geht sie **mit Vermerk** raus. Eine fehlende Ausstiegsmeldung bei echtem Geld wiegt schwerer als eine überflüssige Mail.
  - Eine entfallene Erinnerung wird als **Fakt** abgelegt (Zeitpunkt und Grund) und **nie nachgeschickt**.

# E-56 · Neuer Aufbau der REGEL0-Signalmail (O25, M-a bis M-f; Nutzer 04.10.2026)

**04.10.2026** · Nutzer zu den Mails des Tages: *„die Infos sind nicht optimal gruppiert – USD statt Euro“*, *„nein, nicht die bisherige Form übernehmen“*, zum Vorschlag M-a bis M-f mit Spot-Hinweis: *„ja, zuerst die offensichtlichen Fehler prüfen und fixen“*.
- **Zuerst** die offensichtlichen Fehler behoben (§21.3, 335470a): Umbruch, Bildbreite, deutsche Zahlen, EUR, die falsche Liquidationslinie.
- **Dann** der Neuaufbau (§21.4): Handlung → Chart → Einschätzung → Begründung → Technik; alles Handlungsrelevante in **EUR und Ortszeit**; Fachbegriffe nur in der Technik; echtes HTML; Hinweis, wenn die alte Spot-Kette zum selben Asset gemailt hat.
- Der **Betreff bleibt**, damit Mailfilter weiter greifen. Die Korrektur- und die Erinnerungsmail sagen die Zeit ebenfalls zuerst in Ortszeit.

# E-57 · S7-7 Mindestbedingungen der Testwoche, Freigabe nur mit Ja, verpasste Stunden nachrechnen (Nutzer 04.10.2026)

**04.10.2026** · Nutzer: *„Ja, S-1 bis S-5 wie vorgeschlagen, prüfen und gegenprüfen.“* (Voranalyse_Schritt7 §22)
- **S-1 Bedingungen:**
  - T1 jede Stunde gerechnet, T2 Frische, T3 Laufzeit, T4 fehlerfrei;
  - F1 Signalmail vollständig, F2 rechtzeitig, F3 Korrektur, F4 Ausstieg, F5 R-R11 am NB;
  - L1 Prüfblock; K Mail am Handy;
  - **Auskunft** A1–A4: Signalbilanz-Summe (erwartet 19,5 je Woche, je Asset nicht prüfbar), Korrekturquote, Ertrag (in einer Woche nicht entscheidbar), Urteile der Rollen.
- **S-2 Freigabe nur mit Ja:** Schalter `testwoche_freigegeben` (Vorgabe false). Die Testwoche läuft nie still aus.
- **S-3 Fällt eine Bedingung:** beheben (kritische Punkte auch unter der Woche, E-43) und die Woche verlängern. Eine Änderung an der REGEL0 selbst startet sie neu.
- **S-4 N-1:** verpasste Signalstunden bis 3 h zurück nachrechnen, R-R11-gleich.
  - Fachlich ergänzt beim Bau: Ist der gemessene Einstieg **mehr als 1 h** vorbei, geht keine Signalmail, sondern der Vermerk *verpasst*.
  - Der freigegebene D1-Weg (Mail wenige Minuten nach dem Einstieg) bleibt und nennt die Verspätung.
- **S-5:** Am Ende der Woche liefert der Nutzer Teilexport und Ablage-Kopie, für F5 die Daten.

# E-58 · Bitpanda-Bestand ohne Watchlist-Eintrag: automatische Aufnahme erst mit dem Spot-Neubau (Nutzer 05.10.2026)

**05.10.2026** · Nutzer: *„Ja O26 wie vorgeschlagen, mit Spot-Neubau – ist ok, d.h. ich muss das Asset manuell aufnehmen?“*
- E13 (16.09.) gilt weiter: Eine Position ohne Watchlist-Eintrag kommt als Mail, **höchstens einmal am Tag**. Seit 05.10. gilt das auch über Neustarts.
- Die automatische Aufnahme kommt mit O23 (Spot-Neubau). Bis dahin: **von Hand**, wenn das Asset im System sein soll. Folgen: Es zählt im Portfoliowert, und die alte Spot-Kette analysiert es. Die REGEL0 braucht die Watchlist nicht.
- Option auf Ja: eine Liste *bewusst nicht beobachtet*, die die Mail je Asset abstellt.

# E-59 · Spot M-0 Machbarkeit parallel zum Hebel, sauber getrennt (Nutzer 05.10.2026)

**05.10.2026** · Nutzer: *„Ja, Spot M-0 Machbarkeit parallel starten, aber so, dass beide Themen Spot und Hebel sauber getrennt bleiben und alles dokumentiert, in die Zentraldokumente nachgezogen und in den Hauptplan eingetragen wird.“*
- **Trennung T-1 bis T-6** (Voranalyse_Spot §7.1): getrennte Dokumente, kein Betriebscode für Spot, getrennte Commits (`Spot M-…:` / `Hebel:`), Hebel hat Vorrang, Spot misst nur am Desktop ohne LLM-Kontingent, getrennter Memory-Abschnitt.
- **M-0** prüft nur, ob ein Spot-Pfad überhaupt nachweisbar trägt: M-0a Welches, M-0b Ob, M-0c L3. Regeln und Folgen sind **vor** der Messung festgelegt (§7.2, §7.3).
- Zur Beschleunigung von N4 (zweiter Gemini-Schlüssel) erinnere ich am Abend.

# E-60 · Spot wird neu angelegt: Klima und echte Bodenbildung (Nutzervorgabe 05.10.2026)

**05.10.2026** · Nutzer: *„Ok, Spot muss anders angelegt werden. BTC und Altcoins hatten gerade eine Trendwende, d. h. es ist erforderlich, das Wetter bzw. Klima für eine echte Bodenbildung zu erkennen.“*
- Spot fragt zuerst nach dem **Klima** und dem **Boden** (wann), nicht nach dem Querschnitt (welches). M-0 hat für das Welches nichts gefunden (§7.4).
- Vorschlag: Klima → Bodenbildung (Ereignisstudie, beschreibend) → Aufbau. Die Voranalyse kommt auf Ja, getrennt vom Hebel (E-59).

# E-61 · Spot K-1 bis K-5 als vorläufige Hypothesen (Nutzer 05.10.2026)

**05.10.2026** · Nutzer: *„Ja, lege diese als vorläufige Hypothesen fest, abhängig von den Ergebnissen.“*
- K-1 (2018–2022 bestimmen, 2026 testen), K-2 (CoinMetrics), K-3 (A Zone · B Wende · C Klima als Fakt-Ampel), K-4 (echter Boden 45 %/180 T/+50 %), K-5 (Erfolg gegen DCA mit gleichem Kapital) gelten **vorläufig**.
- Die Messung entscheidet. Eine Änderung wird **Fassung 2 mit Begründung**; Fassung 1 bleibt Maßstab (Voranalyse_Spot §8.6).

# E-62 · Spot Fassung 2: die Zone als Aufbaufenster (Nutzer 05.10.2026)

**05.10.2026** · Nutzer: *„Ja, der Vorschlag hört sich vernünftig an“* · *„Ja, prüfen und gegenprüfen.“*
- Nach §8.7: H4 Wende trug nicht, die Zone zeigte sich vorn, aber mit Vorgriff in der Vergleichsbasis.
- **Fassung 2** (Voranalyse_Spot §8.8):
  - Zone gegen alle Tage, zweiseitig;
  - fallendes Messer je Episode;
  - Aufbau gegen DCA (H5);
  - BTC als Wiederholung, ETH als teilweise unabhängige Menge, ab 2023 als Auskunft;
  - Kauf zu t+1.
- **Gemessen wird erst nach dem Ja zum Plan.** Die Folgen sind vorab festgelegt.

# E-63 · Hypothesen nicht starr, Fassung n+1 mit Begründung (Nutzer 05.10.2026)

**05.10.2026** · Nutzer (Ja zu Fassung 2): *„Ja, wir müssen an einem Punkt starten. Sollten wir während der Messungen zur Erkenntnis gelangen, dass die Annahmen und Hypothesen geändert werden müssen, dies bitte berücksichtigen. Nicht, dass wir starr an diesen festhalten.“*
- **Regel:** Zeigt eine Messung, *woran* eine Annahme scheitert, wird sie geändert (**Fassung n+1**).
- **Voraussetzungen:**
  - eine Begründung aus der Ursache, nie aus dem Wunschergebnis;
  - die alte Fassung und ihr Ergebnis bleiben stehen;
  - die Zahl der Blicke auf dieselbe Menge wird ausgewiesen;
  - auf derselben Menge ist eine Fassung n+1 **Beschreibung**, der Test kommt aus neuen Daten.
- **Ersetzt** in §8.8 die Folge *„kein neuer Anlauf auf derselben Menge“*: Ein Anlauf ist erlaubt, zählt aber nicht als Nachweis.

# E-64 · Spot Fassung 3: gewichten statt warten, Klima aus BTC, je Marktepoche (Nutzer 05.10.2026)

**05.10.2026** · Nutzer: *„Ja, da die ersten Jahre und ab 2024 markttechnisch doch etwas anders sind, müssen wir dies berücksichtigen, es gab nur wenige echte Zyklen.“*
- **Fassung 3** (Voranalyse_Spot §8.10):
  - Kaufmenge am Zuflusstag = Bargeld × (1 − q). q ist das Klima aus BTC (MVRV, Drawdown, 200 Wochen), Perzentile wachsend.
  - Gilt für BTC und ETH.
  - Epochen E1 2017–2020 · E2 2021–10.01.2024 · E3 ab ETF-Start 11.01.2024.
- **Gemessen wird erst nach dem Ja zum Plan.** Dritter Blick auf dieselben Daten, also Beschreibung; der Test ist eine laufende Mitschrift.

*(Lesart „Klima aus BTC“ ausgedehnt auf den bedingten Sparplan (E-227) und auf SOL durch E-236.)*

# E-65 · Spot nach dem Muster des Hebels — SPOT-REGEL0 (Nutzer 05.10.2026)

**05.10.2026** · Nutzer: *„Ja, die Punkte erscheinen sinnvoll, die Ausstiegsfrage für Spot (aktuelle Hebelplanung) steht ohnehin an. Unabhängig davon ist eine Mitschrift für langfristige Beobachtung sinnvoll, aber für unser Konzept und Vorhaben ungeeignet. Wir brauchen jetzt sinnvolle Lösungen, Tests und Simulationen, welche uns weiterbringen, analog des gerade umgebauten Hebels.“*
- (a) Die Klima-Ampel kommt als Fakt in die Mail, gebaut in S7.
- (b) Der Ausstieg wird mitgemessen.
- ✗ (c) Keine Mitschrift.
- **Spot wird als Ereignis je Asset auf Tagesbasis gebaut**, Schritte S1–S8 wie beim Hebel (Voranalyse_Spot §9). Das Klima wird Achse auf den Ereignissen.
- Stufe 1 wird vorab festgelegt (§9.3). **Gemessen wird nach dem Ja.**

# E-66 · Spot: G1 zuerst, offen abgestimmt — Altcoin-Spot gegen Akkumulation der Kernwerte (Nutzer 05.10.2026)

**05.10.2026** · Nutzer: *„Spot-Thema müssen wir offen diskutieren und abstimmen – das geht nicht in ein paar Zeilen: Was soll Spot zur Akkumulation der Kernwerte BTC etc. unterscheiden? Also ein Vergleich, ob die aktuelle Akkumulation überhaupt Sinn ergibt oder wir darauf aufsetzen können – eher nicht. G1 ist der erste Punkt, an dem wir starten werden und diese fachlich und technisch bewerten müssen, damit wir überhaupt etwas festlegen können. Der Zeithorizont geht von ein paar Monaten eher über 1–2 Jahre bei Altcoins Spot, und Akkumulation kann über mehrere Zyklen gehen (mit Teilverkauf, Kernwerte).“*
- **Keine Festlegung vor der Bewertung von G1.** SPOT-REGEL0 (§9) und seine Stufe 1 **ruhen**.
- **Horizonte (Nutzervorgabe):**
  - Altcoin-Spot: einige Monate bis eher 1–2 Jahre;
  - Akkumulation der Kernwerte: über mehrere Zyklen, mit Teilverkauf.
- **Die Nutzereinschätzung zur heutigen Akkumulation:** *eher nicht* tragfähig, um darauf aufzusetzen. Zu prüfen ist das im Vergleich.
- Die Diskussionsgrundlage steht in Voranalyse_Spot §10. Anschluss an den Richtungsentscheid vom 24.09. (drei Geschäfte: Hebel, Akkumulation, Spot).

# E-67 · Schalter A gesetzt, Krypto vor Multiasset, Spot-Regelwerk breiter (Nutzer 05.10.2026)

**05.10.2026** · Nutzer: *„Schalter A setzen, dann mit D1 und D2 starten. Wichtig: Wenn wir alles anhalten, brauchen wir Alternativen. Zuerst bauen wir Krypto fertig, dann die Multiasset-Schiene. Deine Anmerkung zu BTC und Altcoins finde ich gut – aber meines Erachtens ist das ein Auftrag für das Regelwerk: Welche Spotwerte, mit welcher Diversifikation bringen mehr Rendite und schlagen BTC. Schwierig – OB und WIEVIEL Rendite über Altcoins möglich ist, hängt am Zeitpunkt des Kaufes; meistens ist antizyklisch kaufen und auch korrekt verkaufen zielführend, manchmal können kurzfristige Einstiege kurz nach dem Bärenmarkt oder bei Korrekturen die bessere Wahl sein. Ich denke, wir müssen etwas breiter denken, wie wir die Probleme angehen können.“*
- **`spot_kette_angehalten: true`** (`regel0_betrieb.yaml`): Die alte Rollen-Kette läuft in **allen** Gruppen nicht mehr. REGEL0 läuft weiter, nachgewiesen mit `pruefe_r4.py`.
  - Die Wachzeile R-4 verlangte bis dahin den Stand *aus* und hätte ihn eingefroren. Sie prüft jetzt das Verhalten.
- **Reihenfolge:** zuerst **Krypto** fertig (Hebel, Akkumulation, Spot), **danach** die Multiasset-Schiene (Aktien, Rohstoffe, ETF, Absicherung).
- **Alternativen** für das Angehaltene: Plan Hebel **O27**, Voranalyse_Spot §11.6.
- **Auftrag ans Regelwerk:** Welche Spotwerte schlagen BTC, mit welcher Diversifikation? Der Zeitpunkt (antizyklisch oder früh nach Bärenmarkt und Korrektur) und der Verkauf gehören dazu. Breiter denken: das Schichtenmodell in Voranalyse_Spot §11.
- Weiter mit **D1** (Kernwerte und Gewichte) und **D2** (Teilverkauf).

# E-68 · Kernwerte BTC, ETH, SOL; Teilverkauf für den nächsten Boden und Entnahme (Nutzer 06.10.2026)

**06.10.2026** · Nutzer: *„D1 – BTC, ETH und Solana. D2 – ja b und d jedenfalls, a und c eher später, denke ich. Messplan für alle relevanten Fälle.“*
- **D1:** Kern = **BTC, ETH und SOL**. Mein Vorschlag, SOL in den Spot zu geben, ist abgelehnt. Die Gewichte werden gemessen (D1-M).
- **D2:** Teilverkauf für **(b)** Geld für den nächsten Boden und **(d)** Entnahme. (a) Risiko senken und (c) Umschichten in Altcoins kommen später.
- Messplan für alle relevanten Fälle vorab (Voranalyse_Spot §12). Gemessen wird nach dem Ja.

# E-69 · Aufbau 70/20/10 mit Ausgleich über die Raten; K1 als Hinweis in der Klima-Ampel (Nutzer 06.10.2026)

**06.10.2026** · Nutzer: *„1 ja“* (Aufbau) · *„ja, K1 als Hinweis in die Klima-Ampel aufnehmen“*
- **Aufbau der Kernwerte:**
  - BTC/ETH/SOL **70/20/10**, monatlich gleicher Betrag.
  - **Ausgleich über die Raten** (R1): kein Verkauf, steuerneutral.
  - Grundlage: Voranalyse_Spot §12.6.
- **Teilverkauf (b) und Entnahme (d):** **kein automatischer Verkauf**.
  - Die **Klima-Ampel** bekommt den Hinweis **K1** (§12.9/§12.10): *„Die starke Überhitzung kippt (q war über 0,90 und fällt unter 0,85 / 0,75 / 0,65) – Teilverkauf erwägen“*, samt der gemessenen Wirkung und dem Vorbehalt *ein Ereignis (2021)*.
  - Ebenso der Hinweis für den **Rückkauf** in der Zone (q ≤ 0,20 / 0,10 / 0,05).
  - Verkauf, Rückkauf und Entnahme entscheidet der Nutzer.
- **Gebaut wird mit dem Spot-Betrieb (S7, O27).** Bis dahin kein Betriebscode (T-2).

*(Bau durch E-148 ersetzt; „monatlich gleicher Betrag“ geändert durch E-227; K1-Verkaufshinweis zurück durch E-232 — seit E-237 nur für BTC, ETH/SOL mit K2; Rückkauf-Hinweis offen — Frage 10, Nutzerhinweis E-237/E-238: zu früher Verkauf mit Wiedereinstieg problematisch (zwei Lesarten offen); E-238: Rückkauf in der Zone oder Entnahme gleichwertig offen, nichts vorweggenommen.)*

*(Zusatzgeld am Boden nach Nutzervorgabe E-239: BTC primär, dann ETH; das Verhältnis der Positionen BTC > ETH > SOL soll grundsätzlich bleiben — welches Verhältnis gemeint ist (Positionen heute, künftige Sparpläne oder 70/20/10), ist mit E-239 nachgefragt.)*

*(E-240: gemeint sind die Positionen (L1 als Grundlage; Abwandlung durch die Schwelle offen). 70/20/10 gilt — wie schon in E-69 als Aufbau der Kernwerte — nur **im Kern**, nicht für den ganzen Kryptobereich, und ist die BTC-schwerste Ecke der Nutzer-Bänder BTC 50–70 / ETH 20–30 / SOL 10–20 % (Beispiel); ob 70/20/10 Ziel bleibt, ist offen.)*
*(Nachtrag 16.12.: Erlös eines Teilverkaufs gilt als Entnahme, kein Rückkauf-Hinweis; Wiedereinstieg offen; Tausch in EURCV als Weg — **E-270**.)*

# E-70 · Altcoin-Spot: antizyklisch am Boden kaufen und Positionen führen, direkt messen (Nutzer 06.10.2026)

**06.10.2026** · Nutzer: *„hier kann und soll nicht die Kernwert-Berechnung angewendet werden, meines Erachtens. Antizyklisch – Bodenkauf ist erforderlich, dann sollte eine massive Outperformance möglich sein; eigentlich müssen die Spot-Positionen auch geführt werden. Versuche für die Altcoins auch alternative Ansätze, wie wir damit sinnvoll umgehen können.“*
- §14.6 maß die **Grundrate** (Kauf zu jedem Zeitpunkt, ungeführt), nicht die Strategie. Die Zulassungsregel §14.3 entfällt für diese Fassung (E-63).
- Gemessen werden (Voranalyse_Spot §15):
  - der **Bodenkauf je Coin**, mit und ohne Wende;
  - der **Markt-Boden-Korb**;
  - die **Führung**: gestaffelt, Nachlauf, Zeit.
- Maßstab: BTC an denselben Tagen und eine Nullwelt. Gemessen wird nach dem Ja.

# E-71 · Altcoins: Ziel sind ASYMMETRISCHE Chance-Risiko-Verhältnisse, nicht der Durchschnitt (Nutzer 06.10.2026)

**06.10.2026** · Nutzer: *„Altcoins sind mehr als 2 Jahre gefallen und sollten einen gewissen Boden erreicht haben, und je nach Wirtschaftslage kann es auch wieder eine massive Altseason geben. Offenbar haben wir aber keine Lösung zur Thematik, wie wir die Altcoin-Diamanten finden. Ziel sollte sein, aus den unsicheren Assets jene zu identifizieren, welche ein ausgewogeneres bzw. möglichst asymmetrisches Chance-Risiko-Verhältnis aufzeigen.“*
- Zielgröße für Altcoins ist das **rechte gegen das linke Ende** je Asset (Voranalyse_Spot §19), nicht Mittel/Median gegen BTC. Ein negativer Median ist bei Diamanten-Suche kein Ausschluss.
- §14–§18 bleiben gültig für die alte Frage. A1–A6 ruhen bis zur Asymmetrie-Messung.

# E-72 · Asymmetrie: Spiegelprobe bewegungsgleich, voller Plan, Maßstab A/B/C vorab (06.10.2026; Nutzer delegiert: „du entscheidest jetzt“)

**06.10.2026** · Nutzer: *„Denke, wir sollten alle Möglichkeiten prüfen und gegenprüfen, du entscheidest jetzt. Wichtig wäre die Zielerreichung, und hier bin ich nicht sicher, ob das ein schlechter Newsletter wird oder echte Systemfunktionalität.“*
- Die Spiegelprobe *Verhältnis ≥ 1,717* (Hebel-Eichung 2.603) ist für die Asymmetrie-Messung ersetzt durch die **bewegungsgleiche Spiegelprobe** (Voranalyse_Spot §19.4). Begründung: Selbsttest (b) an 1,717 gescheitert, die feste Schwelle trennt bei 12-Monats-Fenstern nicht. Die neue Probe hatte 0 von 200 Fehlalarmen in beiden Epochen und eine Fundquote von 100 %.
- Der Maßstab *Systemfunktion / Hinweis / Newsletter* (§19.5) ist **vor** dem Ergebnis festgelegt.

# E-73 · Spot-Altcoins: Fazit §22 und W1–W7 festgehalten, VORLÄUFIG — kein Bau vor einem verständlichen Beispiel (06.10.2026)

**06.10.2026** · Nutzer: *„Ja – halte vorerst alles fest in der Doku und dem Gesamtplan. Ich kann mir noch immer nicht vorstellen, was das System leistet oder leisten soll.“*
- W1–W7 (Voranalyse_Spot §22.3) stehen als **Arbeitsstand** in Doku und Plan, **nicht** als Freigabe:
  - Watchlist als Auskunft ohne Geld mit Vorwärtsprotokoll;
  - kurze Liste;
  - keine Leistungsfilter;
  - Nachlauf-Marke als Hinweis;
  - Allokation nach 6 Monaten;
  - Bau-Voranalyse NB;
  - weitere Messungen.
- **Vor jedem Bau:** eine konkrete Beschreibung, was das System leistet. Als Beispiel des Mailabschnitts aus echten Daten und als Ablauf: was der Nutzer jeden Monat bekommt und was er damit tut (Voranalyse_Spot §22.4).

# E-74 · Spot-Altcoins: zwei Ebenen (Fortbestand vor Gelegenheit), Smallcaps wieder in der Liste, QNT als Fallbeispiel (06.10.2026)

**06.10.2026** · Nutzer: *„Ja – Quant sollte hier das Beispiel eines optimalen Kaufs am Boden und eines massiven Anstiegs als Beispiel darstellen. Bitte nimm die Smallcaps nun doch zur Liste hinzu, da Quant zu den Smallcaps zählt. Zu deinem Vorschlag – ja, finde ich gut. Das Strukturprofil werden wir noch besser gruppieren, ist aber ein guter Anfang, finde ich.“*
- **Zwei Ebenen** (Voranalyse_Spot §23.6): 1 Fortbestand (Strukturprofil, Fakten, vom Nutzer gewichtet), 2 Gelegenheit (gemessene Watchlist).
- **Smallcaps wieder in der Rangliste.** Der Entscheid *nur H/M* (§23.5) ist aufgehoben. ⚠️ Gemessen senkt die Auswahl bei S das Absturzrisiko nicht (§23.2); das wird in der Mail ausgewiesen.
- **QNT** ist das Fallbeispiel *Kauf am Boden, massiver Anstieg* (§23.7). Das Strukturprofil muss es erkennen können.
- **Voranalyse Strukturprofil** wird gestartet (§24); die Gruppierung wird später verfeinert.

# E-75 · Spot-Altcoins: Mailaufbau bestätigt; ohne Datenquellen und Abdeckungsprüfung kein Bau (07.10.2026)

**07.10.2026** · Nutzer: *„Ok, ja, Aufbau der Mail ist ok – gib mir ein echtes Beispiel der E-Mail aus. Prüfe die Datenquellen, wir haben bereits einiges angebunden; lies dich ein, was wir haben und was wir benötigen. Ohne Datenquellen und Abdeckungsprüfung bringt das System nichts. Ich bin unterwegs bis abends – schreibe alles Relevante ins Memory, Zentraldokumente und Regelwerke, dann trage alles in den Gesamtplan ein, damit nichts verloren geht.“*
- Der **Aufbau der Mail** (§26) ist bestätigt. Das echte Beispiel liegt als HTML vor (§27.1).
- **Stehende Regel:** Vor jedem Bau stehen ein **Datenquellen-Inventar** und eine **Abdeckungsprüfung** je Bedarf, mit Nachweis am NB. Ergebnis 07.10. in §27.3: Kern weitgehend da; Stammdatei (Allzeithoch, Erstdatum) und drei Abrufe fehlen (CoinGecko-Profil, DefiLlama-Gebühren, CoinMetrics); der Bestand außerhalb von Binance ist die größte Lücke.

# E-76 · LLM-Block: keine Entscheidung jetzt, die Stufe bleibt bei positiver Lösung; Analyse, wie er trennend wird (07.10.2026)

**07.10.2026** · Nutzer: *„Ja, ich schalte später XDC ab, mach bitte eine Erinnerung. Zu LLM ja, jetzt keine Entscheidung, aber die Stufe bleibt, wenn wir eine positive Lösung erreichen; hier müssen wir analysieren, wie wir das schaffen.“*
- N4 hat am Zwischenentscheid 250 *STOP-ANPASSEN* ergeben (Schritt7 §23.12).
- Der Block bleibt **Auskunft**. Die **Stufe bleibt im Aufbau**, sobald eine Fassung nach §23.7 trägt.
- Weg der Analyse A1–A4 in Schritt7 §23.13. Erst WORAN und die Frage, ob die Information überhaupt da ist; dann **ein** Hebel je Fassung, höchstens drei Fassungen.

# E-77 · Reihenfolge: Hebel A1/A2 jetzt, Spot-Bau O28 nach der Testwoche (07.10.2026)

**07.10.2026** · Nutzer: *„Ok, nur damit wir die Themen nicht vermischen: Ok, wenn du meinst, können wir Hebel A1 bzw. A2 angehen oder Spot weiter umbauen – was denkst du als Experte?“* · *„Ok, dann halte alles fest in Memory, Doku und Plan, danach A1 mit Prüfung und Gegenprüfung.“*
- Empfehlung angenommen: A1/A2 am Desktop (Vorrang Hebel, E-59). Der Spot-Betriebscode wartet bis nach der Testwoche (≥ 10.10.) und der Abstimmung O28.

# E-78 · LLM-Stufe: Ziel *besser als die Regel*, Minimum *gleich oder etwas darüber* als Bestätigung oder Gegenmeinung (07.10.2026)

**07.10.2026** · Nutzer: *„Ja, zur Grundfrage teilweise ok. Ja, Ziel wäre, dass das LLM besser trennt, aber als Minimum würde ich eher gleich oder etwas darüber ansetzen, also als Bestätigung oder Gegenmeinung. Was sagst du, wie realistisch ist es, dass das LLM besser ist?“*
- **Ziel:** Das LLM trennt besser als die Regel mit denselben Fakten.
- **Minimum für das Bleiben der Stufe:** gleich oder etwas darüber, in der Rolle **Bestätigung oder Gegenmeinung**. Messbar gefasst in Schritt7 §23.16 (M-1 bis M-3).
- A2 Teil 2 wird gemessen (Nutzer-Ja).

# E-79 · Weitere Information (Text, Ereignisse) für das LLM erlaubt; bewertet nur statistisch und nur vorwärts (07.10.2026)

**07.10.2026** · Nutzer: *„Ok, dann kurze Korrektur bzw. Klarstellung: Du kannst gerne weitere Informationen für das LLM nutzen, wenn wir diese haben. Ich frage mich nur, wie wir dies bewerten und wie das LLM dies ausgeben soll, z. B. ein neuer Partner des Assets hat investiert – die Info selbst trägt nichts, es sei denn, es erfolgt ein Kursanstieg. Wie soll das tragen?“*
- Erlaubt, wenn vorhanden. Ein Ereignis trägt nur **statistisch**: Signale mit dem Ereignistyp laufen besser als ohne.
- Ausgabe in **fester Form** (Typ, Richtung, Wesentlichkeit, Neuheit, eingepreist), in der Mail als Fakt in Worten.
- **Nur vorwärts testbar** (Kontamination, fehlende Zeitstempel). Schritt7 §23.17.

# E-80 · LLM Fassung 0.2: die A2-Kandidaten sofort als Trader-Eingabe in den Betrieb, vorwärts prüfen (07.10.2026)

**07.10.2026** · Nutzer nach A2 (§23.18): *„Ok, ja, bitte berücksichtigen, gleich die neuen Kandidaten und Quellen als LLM-Rollenbeitrag sofort einsetzen in Prod; messen und vorwärtsprüfen wird ohnehin schwer und dauert.“*
- Fassung **0.2-sofort**: Der Trader bekommt zuerst den Plan, dann die **Lage zur Signalstunde** (N-a bis N-f, neutral, ohne gemessene Richtung), den weiten Rahmen zuletzt (F3). Die Definitionen sind dieselben wie in A2 (Gegenprobe 60/60 gleich).
- **Bewusst gegen F1:** Einzeln trennt keiner der Kandidaten. Sie stehen drin, weil das LLM sie **verbinden** könnte; das zeigt nur der Vorwärtstest. Abgerechnet wird mit M-1 bis M-3.
- Am NB nicht verfügbar: Käuferanteil (N-g); Terminmarkt nur für rund 40 Werte. **Text- und Ereignisquellen gibt es noch keine.** Das ist ein eigener Punkt (Datenquellen-Inventar, E-75/E-79).
- N4 bleibt auf der **eingefrorenen 0.1e** (`regel0_llm_0_1e_n4.yaml`, Fingerabdruck unverändert). Schritt7 §23.19.


# E-81 · Fassung 0.2 rückblickend prüfen (N5) statt Schatten im Betrieb (07.10.2026)

**07.10.2026** · Nutzer: *„Bin unsicher, was gewinnen wir an tatsächlicher Erkenntnis – prüfe, ob es sich lohnt.“* → Vorlage: Der Schatten liefert in Wochen nur ein grobes Versagen; ein Rückspiel auf den 1.000 N4-Ankern beantwortet die Frage in Tagen, gepaart gegen 0.1e. Nutzer: *„Ja, prüfen und gegenprüfen.“*
- N5 nach dem Ende von N4: Kontaminationsprobe K_a, T mit Zwischenentscheiden, R_v mit vertauschten Blöcken. Kontingent mit N4 zusammen gezählt.
- Vergleich gegen die **bessere Regel, mindestens den Zufall**. Diese Korrektur wurde vor dem ersten Aufruf aus der Prüfung gewonnen: Regel F liegt 2025/26 unter dem Zufall. Schritt7 §23.20.


# E-82 · Der Entscheider bleibt vorgesehen, muss aber eigene Information bekommen (07.10.2026)

**07.10.2026** · Nutzer: *„Ich bin schon der Meinung, dass der Entscheider Sinn macht, jedoch muss dieser genau so konstruiert werden. Offenbar ist ‚der Markt stützt einen Handel‘ zu wenig und u. U. nicht die erforderliche Information. Gut, wenn es am Plan steht, dann weiter.“*
- Der Entscheider fiel 0.1c bis 0.1e nicht an der Idee, sondern an den Eingängen: Die Markt-Sicht war konstant (85 % *stützt*), mit nur dem Trader war er ein Echo (39/40).
- Neubau nach N5 (Plan O22):
  - erst die Information bestimmen, die ein Gesamturteil braucht (z. B. Gegenwind/Rückenwind für die Gegenbewegung statt *„stützt“*);
  - jede Eingangssicht muss für sich unterscheiden;
  - gemessen gegen den Trader allein, eine Zählregel und den Zufall.
- Schritt7 §23.21.


# E-83 · Binance-Ankündigung: als Fakt in die Signalmail (Bau nach der Testwoche) und als LLM-Kandidat 0.3 (Rückspiel nach N5) (07.10.2026)

**07.10.2026** · Nutzer: *„Ja, a und b, halte alles fest in den Dokumenten und Plänen.“*

**(a) Bau ab dem 10.10. (nach der Testwoche):**
- Bestandteile:
  - eigener Abrufer-Job;
  - ein Modul `agent/binance_ankuendigungen.py` für Betrieb und Messung;
  - Ablage in `regel0_signale.db` (`ankuendigung`, `signal_ereignis`);
  - Mailzeile *„Binance“* in der Einschätzung, nur bei Token- oder Futures-Delisting oder Monitoring, **nur Fakt**;
  - Vorwärtsprotokoll für alle Signale;
  - Abschnitt im Teilexport.
- Kontrolle K-ANK-1.

**(b) LLM-Kandidat für Fassung 0.3:**
- gezieltes, **gepaartes** Rückspiel (mit und ohne den anonymen Satz) auf den rund 150 REGEL0-Einstiegen mit Ereignis, nach N5;
- dazu die Kontaminationsprobe der Untermenge;
- abgerechnet nach M-3: Ändert das LLM sein Urteil, und liegt es damit richtig?

Schritt7 §23.24.


# E-84 · O29 vorbauen mit Schalter AUS (Paket P3), unter einer Bedingung (07.10.2026)

**07.10.2026** · Nutzer: *„Ja, O29 so vorbauen mit Schalter aus - wenn es Sinn macht und sich nichts mehr ändert.“*
- Ergänzt E-83: Der Bau darf **vor** dem 10.10. fertig werden, ist aber per Schalter `ankuendigung_aktiv: false` **unwirksam**. Eingeschaltet wird erst nach der Freigabe in P5.
- **Bedingung vor dem Start von P3:**
  1. P1 (NB-Prüfung) verlangt keine Änderung an `regel0_mail`, `_regel0_mails` oder der Ablage;
  2. P2 (O30) ändert den Zuschnitt von O29 nicht, z. B. durch eine bessere Quelle oder weitere Ereignisarten.
- Trifft eines davon zu, wird zuerst der Zuschnitt abgestimmt.


# E-85 · Spot: Einstieg je Asset UND Führung je Bestand; der Newsletter bleibt daneben (08.10.2026)

**08.10.2026** · Nutzer:
- *„Ein Newsletter 1× pro Monat ohne konkrete Handlungen, nur Rangfolgen mit Informationen, das ist nicht das eigentliche Ziel für den Einstieg – weil es somit keinen gibt.“*
- *„Den Newsletter-Plan nicht gänzlich verwerfen, sondern prüfen, wie wir zusätzlich sinnvolle Spot-Einstiege bewerten können.“*
- *„Der optimale Einstieg je Asset ist nur ein Teil des Paketes. Analog Hebel brauchen wir je Bestand eine Führung bzw. optimalen Ausstieg … diese Anstiege sind meist nicht dauerhaft.“*

**Festgelegt:** O31 hat zwei Teile.
- **Teil A Einstieg:** gemessen 08.10., nicht entscheidbar (Spot §29.4–§29.6).
- **Teil B Führung/Ausstieg je Bestand:** Fragen B-1 bis B-9 in Spot §29.7. Es gilt das bestehende Schema S-B/M-5/O14/O19, die Trailing-Altregel vom 04.08. wird abgelöst.
- Die Monatsübersicht (O28) bleibt daneben, als Information und nicht als Handlung.

**Korrektur der Prüfanlage (§29.5):** Ein Spot-Urteil braucht mindestens **20 Einstiege an 6 Stichtagen**. Erst dann hält die Anlage ihr Soll.


# E-86 · Spot: Zwei-Rollen-Modell (Season-Option L / Ausbruch K), Altbestand per Vorschlag je Coin (08.10.2026)

**08.10.2026** · Nutzer: *„ja finde ich nicht schlecht“* (grundsätzlich Ja mit Vorbehalt) und: *„gehe ich recht in der Annahme, dass der Altbestand nicht in die Rollen fällt – oder ist das die Übersicht mit Vorschlag?“*

**Festgelegt:**
- Zwei Rollen, beim Kauf festgelegt, kein späterer Wechsel.
  - **L:** Fortbestand-Auswahl, kein Nachlauf, Staffel, kleines Budget.
  - **K:** Erkennung (Teil C), Marke.
- Der Altbestand bekommt je Coin einen Rollen-Vorschlag des Systems; der Nutzer entscheidet. Dritte Möglichkeit *geplanter Abbau*. Die Führung startet am festen Starttag, der Einstand ist nur Anzeige.
- Teil B wird je Rolle gemessen. Spot §30.9.

**Vorbehalt des Nutzers:** Spot ist groß. Das Modell ist Grundlage, nicht Endstand.


# E-87 · Spot: Season-Ampel (L bedingt) ja, aber kalibrieren; Reihenfolge Ampel → K-H1 (H und M) → C2 Listings (08.10.2026)

**08.10.2026** · Nutzer: *„1. Ja, L-Vorschlag – aber noch kalibrieren und messen (gut, schlecht, Grenzen, Übergänge, Start Altseason ca.). 2. Werden nur Highcaps bewertet? Was ist mit Midcaps und dem Bestand mit Smallcaps? 3. Ja, wenn die Reihenfolge stimmt.“*

**Festgelegt:**
- Die Ampel wird sichtbar (App, jede Spot-Mail, Ereignis-Mail bei Zustandswechsel), aber erst nach der **Kalibrierung** §36.3.
- Die Klasse gilt nur für den **K-Einstieg**: H Hauptprüfung, M eigene Prüfung, S über C2. Führung, Rolle und Preis gelten für **jeden** Bestand.
- Die 11 Krypto-Bestände außerhalb des Binance-Spot-Universums werden über Prod-Kurse und O26 eingebunden.
- Reihenfolge §36.2. Der Hebel hat Vorrang (P5 am 10.10.).


# E-88 · H15: Hebelführung echter Positionen zuerst, Warnung bei 15 % Abstand zur Liquidation (09.10.2026)

**09.10.2026** · Nutzer: *„Ja H15 zuerst, Warnung bei 15 % Abstand“* (Anlass: die Führung echter Hebelpositionen lief seit dem Halt der Rollen-Kette am 05.10. nicht; offene BTC LONG 3× des Nutzers ohne Führung und Warnung, Schritt7 §23.29).

**Festgelegt:**
- H15 vor O29.
- Warnschwelle 15 % Abstand Kurs → geschätzte Liquidation, Stufen 15 / 10 / 5 % (fachlich gesetzt, §23.30).
- Ein Fakt zum Schutz der Position (RM-11), kein Handelssignal; Entscheidung und Handlung beim Nutzer.
- Wirksam erst nach der Freigabe der Testwoche, eine NB-Änderung zur Zeit.

*(Ausgabeort nach E-223: die H15-Mail bleibt eigene Mail als ausdrückliche **Ausnahme**, **E-248**; Stufe Information, kein Signal.)*
*(Die Ausnahme gilt auch für gehaltene Short-Positionen: **E-255** (HS1).)*


# E-89 · Spot §39 Block A abgestimmt (09.10.2026)

**09.10.2026** · Nutzer: *„A1 (a) – für K brauchen wir vorher eine Lösung, welche funktioniert, A2 – OK, A3 – wie und wo trage ich die Rolle ein, welche gibt es u. U. eine Default-Rolle ab Start, A4 – bin ich nicht glücklich, hier sollten wir soweit möglich eine Lösung finden, A5 – JA, A6 ja mit B1.“*

**Festgelegt:**
- **A1:** gemeinsamer Starttag für den Altbestand; Rollen Kern / L / Abbau; K erst mit funktionierender Lösung.
- **A2:** Rollen-Vorschlag je Coin, der Nutzer entscheidet.
- **A5:** erledigt.
- **A6:** O19 für Spot abschalten gleichzeitig mit B1.

**Offen:**
- A3 (Eintrag, Rollenliste, Default: Vorschlag §39.2 zur Abstimmung).
- A4 → **Auftrag K-Lösung** (§39.3, Kandidaten K-1 bis K-4).


# E-90 · Spot-Rollen: Kern fest, alle übrigen Krypto-Bestände automatisch L, kein Pflichteintrag (09.10.2026)

**09.10.2026** · Nutzer: *„A3 ja so“* und *„… finde ich es aktuell nicht sinnvoll, manuell einzutragen, oder?“*, Expertenmeinung zugestimmt (§39.4).
- Kern BTC/ETH/SOL fest, alle anderen Krypto-Bestände L (Default).
- Abbau nur als Vorschlag mit Preis gegen BTC.
- Der Rollen-Dialog kommt erst mit K (Stufe 2).
- Ersetzt den Default *offen* aus §39.2.


# E-91 · Spot Block B abgestimmt + Handlungsgrundsatz: jede Mail eine Handlung (09.10.2026)

**09.10.2026** · Nutzer: *„B1 ja mit Prüfung, B2 ja, B3 ja, B4 ja. Hinweis: Wir bewegen uns wieder auf den NEWSLETTER-Weg zu … ohne konkrete Ableitung auf eine Handlung finde ich diese nicht sinnvoll. Bei 30+ Assets ist das nur Arbeit.“*

- **B1** Mitnahme ×3: Übertragbarkeit auf den ganzen Bestand gemessen (Spot §39.6): **trägt** (+4,87 Pp, Rang 1,00, Gegenprobe 4/4) → gilt für den ganzen L-Bestand.
- **B2 bis B4 ja.**
- **Grundsatz:** Mail nur mit Handlung (Coin, Handlung, Frist, gemessene Begründung mit Belegstufe); der Rest im App-Tab.
- **Vorschlag zur Bestätigung** (§39.7):
  - C2 Monatsmail entfällt.
  - Futures-Start und Delisting bekommen keine eigene Mail.
  - B4 wird zur **Abbau-Reihenfolge** aus dem unteren Watchlist-Fünftel.
*(Nachtrag 16.12.: Mitnahme ×3, Upbit-Verkauf, Abbau — Heute-Stufe „Signal (Altbefund)“ bzw. „(Altbefund, selten)“, gemessen nach eigenem Vorab-Messplan, nicht nach Messnorm; Nachprüfung P3 — **E-267**.)*


# E-92 · Hebelführung: Handlung vor Warnung (09.10.2026)

**09.10.2026** · Nutzer: *„ja H15 pushen, wenn alles geprüft und gegengeprüft wurde“*. Die ganze Suite fand vor dem Push 5 rote Prüfungen.

- **Fachliche Entscheidung (eigene, nach E-91 *zuerst die Handlung*):** *LIQUIDATION NAHE* ist eine Warnung und steht **hinter** den konkreten Handlungen aus dem Plan (SCHLIESSEN, HEBEL SENKEN mit Nachschussbetrag). Die Warnstufe bleibt im Grund und im Mailschlüssel.
- HALTEN und STOP NACHZIEHEN verdrängen die Warnung nicht.
- Rangfolge: LIQUIDATION ERREICHT > SCHLIESSEN > HEBEL SENKEN > LIQUIDATION NAHE > KURS FEHLT > STOP NACHZIEHEN > HALTEN.
- Nachweis: Schritt7 §23.33 (Gegenprobe G7, 3.636 Fälle). Am NB seit 09.10. abends (`e186281`).

*(Diese Freigabe als Mail liegt vor E-223 (06.12.); die Ausnahme vom Ausgabeort ist eigens entschieden: **E-248**.)*


# E-93 · Bitpanda-Abgleich: Spot und Hebel klar getrennt; Bestand = frei + gestakt (09.10.2026)

**09.10.2026** · Nutzer:
- *„wir brauchen für die Positionsführung von SPOT und HEBEL eine klare Trennung“*
- *„diese sind gestaked und wie normale Spot-Positionen zu führen, Ausnahme ist nur ETH, dort dauert das Entstaken einige Tage“*
- *„Ja, Importer-Fix bauen, prüfen und gegenprüfen“* · *„Ja, jetzt pushen“*

- **Trennung nach Bitpanda-Wallet-Art:**
  - **Spot** = `shared-default` + `staking-service` (+ Börse) → `holdings`.
  - **Hebel** = `margin-trading` + `margin-trading-credit` → `hebel_positions`, **nie** `holdings`.
- `/portfolio` liefert bei offenem Hebel zwei Zeilen je Asset ohne Kennzeichen (Rohantwort 09.10.). Die Zuordnung läuft **über die Menge**, ohne Raten (`spot_zeile`).
- **Festlegung (eigene):** Die Spot-Kontrolle prüft **Spot gegen Spot**. Eine fehlende Hebel-Zeile ist Sache der Hebel-Kontrolle (Schritt B, offen, eigene Abstimmung).
- **Bestand = frei + gestakt.** Gestakte Werte werden wie Spot geführt; ETH-Handlungen nennen die Entstake-Dauer. Leser, die nur `quantity` zählen: Plan O37.
- Nachweis: Schritt7 §23.31/§23.32/§23.35. Am NB seit 09.10. abends (`0995cc3`).


# E-94 · Testwoche der REGEL0 freigegeben (10.10.2026)

**10.10.2026** · Nutzer, nach der Lebenszyklus- und Fachprüfung (Schritt7 §23.36/§23.37):
- *„haben wir alles im Detail geprüft – Aufnahme neuer Assets, Änderung, Wegfall, Staking, Unstaking …?“*
- dann *„emails sind am handy sehr gut zu lesen“* und *„Ja, Freigabe jetzt setzen und pushen“*.

- `testwoche_freigegeben: true`. Der Vermerk TESTWOCHE entfällt, Signale und Stufen bleiben.
- **Ausdrücklich mit:** Die REGEL0 ist technisch geprüft, nach Kosten nicht als gewinnbringend belegt. Einsätze klein; das Vorwärtsprotokoll entscheidet.
- Offen bleiben: L1/H14 (Prüfblock), O36 Schritt B (Hebel-Importer), O38 (tokenisierte Aktien im Zusatzuniversum), Unstaking nicht live beobachtet.

# E-95 · Statusseite als Lagebild des neuen Systems (P9/P9b/P9c, 10./11.10.2026)

**10.10.2026** · Nutzer: *„P9 Statusseite starten“*, *„1. ja O29 einschalten 2. ja 3. ja – so aufsetzen, dass es nie veraltet“*, nach dem Bau *„Alle Karten gefüllt, nichts fehlt“*.
- **Abgestimmt:** neue Karten Kontrollen, Hebel (H15), REGEL0 heute, Betrieb, Schalter + Bestand, Kontingente je Verbraucher, Parameter (neu); entfallen ALTE KETTE, A/B/C, Regime, Parameter alt; Multi-Asset eingeklappt. Eine Quelle mit dem Teilexport (`agent/betriebslage.py`).
- **Eigene Festlegungen (fachlich, berichtet):** Z-3 bleibt (Job `portfolio_wert` lebt, Grundfunktion) · Kontrollen-Datei `nb_kontrollen.yaml` mit vier Sicherungen · Fristen je Karte nach der Datenänderung (P9c: Hebel/Kontingente/Rollen 300 s, Betrieb/Schalter 60 s) · `db.get_latest_prices` über den Index, **bitgleich** (P9b) · O44 Liquidationsmarge aus `config.yaml`.
- Nachweis: Plan_Asset_Lebenszyklus G-P/G-Q/G-R; Schritt7 §23.40–§23.42. K-ST-1 ✔, K-ST-3 offen.

# E-96 · Thesen pausiert (P10/O42, 11.10.2026)

**11.10.2026** · Nutzer: *„Ja, P10 mit beiden Jobs bauen, prüfen und gegenprüfen – wichtig beim Umbau der jeweiligen Bereiche dies berücksichtigen“*.
- Schalter `thesen_pausiert` (regel0_betrieb.yaml): `kategorie_synthese` **und** `kategorie_vorschlaege` ruhen (kein LLM, kein Netz, keine Auto-Thesen). Daten bleiben.
- **Regel für O39:** beim Umbau jedes Multi-Asset-Bereichs den Schalter mitbedenken; vor dem Wiedereinschalten die Kandidaten prüfen (Beobachtungstage laufen weiter).
- Korrigierte Planannahme: Synthese nutzt Gemini 3.1, nicht den Prüfblock-Topf 3.5. Nachweis: Plan G-S, Schritt7 §23.43. K-TH-1 offen.

# E-97 · NB-Änderungen bündeln (11.10.2026)

**11.10.2026** · Nutzer: *„wir sollten mehr Punkte gleichzeitig am NB pullen, sonst dauert die Wartezeit zur Prüfung immer eine Stunde“*.
- Ersetzt *„eine NB-Änderung zur Zeit“*. Fertig Geprüftes geht in **einen** Pull + Neustart; jede Änderung behält eine eigene Kontrolle mit eindeutigem Merkmal; **eine** Diagnose für alle.
- **Allein** bleibt, was die Produktions-DB umschreibt oder Signale/Hebelhöhe/Mails eines laufenden Handels verändert.
- Eingetragen: Plan_Hebel (Paketplan, Regeln), Memory `feedback_nb_aenderungen_buendeln`.

# E-98 · Bündel P11 + O45: Wallet-Abgleich und Charts (11.10.2026)

**11.10.2026** · Nutzer: *„ja Bündelung ist ok – nur Hinweis zu RSI und MACD – das sollen schon Charts sein“*, Auswahl **Woche + Tag**.
- **P11:** lesende Wache, Bitpanda-Hebel-Wallets gegen `hebel_positions` (O36 Schritt B). Der Importer-Fix kommt als P11b getrennt (Schreiber).
- **O45:** Wochen- und Tageschart (Kerzen, RSI 14, MACD 12/26/9) als Bilder in der REGEL0-Signalmail und der H15-Mail. Die Spot-Mails folgen mit ihrem Bau.
- **Eigene Festlegungen (fachlich, berichtet):**
  - O45 im Bündel trotz Mailänderung, weil additiv, mit P-8 und eigener Kennung – vom Nutzer bestätigt;
  - Woche Mo–So UTC wie Binance;
  - nur abgeschlossene Kerzen, nach der Uhr;
  - gezeigt werden 104 Wochen bzw. 180 Tage;
  - Umrechnung in EUR über `eur_je_usd`;
  - Meldung erst nach zwei Läufen (Zeitversatz 15/30 min), Sperre 6 h.
- Nachweis: Plan G-T/G-U, Schritt7 §23.44.

# E-99 · Neuer Hebel-Tab (P12, 11.10.2026)

**11.10.2026** · Nutzer: *„1. bis GUI-4 doppelt lassen 2. aus der GUI entfernen“*.
- Der Hebel-Schalter steht bis GUI-4 im Hebel-Tab **und** in der Watchlist, über denselben Schreibweg.
- Der alte Hebel-Tab (Altlisten, gesperrte Analyse, Signal-Historie der alten Kette) ist aus der GUI genommen; der Code bleibt.
- **Eigene Festlegungen (fachlich, berichtet):**
  - neuer Tab als eigene Datei (die Prüfungen auf die alte bleiben gültig);
  - Filter *nur Schalter an* über den Schalter **zum Signalzeitpunkt**;
  - H15 nur bei sichtbarem Unterreiter, höchstens alle 60 s;
  - Vorgabe-Filter *7 Tage + nur Schalter an*.
- Nachweis: Plan G-V/G-W, Schritt7 §23.45.

# E-100 · Spot B1 Mitnahme ×3 gebaut (P14, 11.10.2026)

**11.10.2026** · Nutzer: *„Ja, B1 jetzt bauen, prüfen und gegenprüfen“*. Die Konzeptprüfung *„auf Herz und Nieren“* findet **vor** B3/B4/C1 statt (Vorschlag §41.7, mit dem Bauauftrag angenommen).
- Regel wie gemessen (§31, Übertragbarkeit §39.6: trägt auf dem ganzen Bestand). Kreis = alle Krypto-Bestände ohne Kern/Stablecoins (E-90), Starttag Altbestand = Inbetriebnahme (A1 a).
- **Eigene Festlegungen (fachlich, berichtet):**
  - eine Kursquelle für alle Bestände (`price_history_ohlc`, Dollar, ohne rekonstruierte Zeilen);
  - Sprung ≥ 2 × → *zu prüfen*;
  - Auslösung älter als 3 T → *verpasst*;
  - Treffer am letzten Fenstertag → keine Mitnahme (wie die Messung);
  - Job 07:10;
  - Schalter aus, bis du einschaltest;
  - Kosten D6 nur als Information, ohne Klassen-Schätzung.
- Nachweis: Spot §41.8, Schritt7 §23.46.

# E-101 · Spot B4 Abbau-Reihenfolge trägt in Dollar — Bau freigegeben (11.10.2026)

**11.10.2026** · Nutzer: *„B4 ja“*.
- B4-Vormessung (Spot §43): unteres Fünftel −12,5 Pp Dollar in 12 M gegen Zufall der Klasse (beständige Nullwelt, Rang 0,000), in jeder Klasse und jedem Jahr negativ; Gegenprobe 4/4.
- Der Selbsttest scheiterte zuerst an **meinem** Planparameter (40 Ziehungen: 5 % rechnerisch unerreichbar). Korrigiert wiederholt (200 × 1.000): **4,5 %**, bestanden.
- Bau nach §39.7 mit Belegstufe in Dollar. Vorher B4-Voranalyse mit Universum NB (§42.1) und D3.
*(Nachtrag 16.12.: Heute-Stufe „Signal (Altbefund)“, Nachprüfung P3 — **E-267**; nicht nach Messnorm gemessen, §27.30.)*

# E-102 · Spot: Einstieg je Asset mit freien Daten nicht belegbar — Befund (12.10.2026)

**12.10.2026** · Messung U2/U1 (Spot §46.4–46.6, Nutzer 11.10.: *„Messung U2/U1 laufen lassen, prüfen und gegenprüfen“*).
- Gebühren-Wachstum gegen Kurs (U2) **schadet** absolut (−4,6 Pp gegen BTC in 30 T), ist gegen Zufall derselben Klasse nicht besser (Rang 0,82).
- Stablecoins je Kette (U1) **trägt nicht** (−4,0 Pp, Rang 0,97).
- Die Anlage löst +3 Pp in ≥ 90 % auf: Es fehlt der Effekt, nicht die Auflösung.
- Zusammen mit §35, §37, §38, §40, §44, §45: **Mit freien Daten ist ab 2024 kein Einstieg je Asset belegbar.**
- Folge (vorab): Der Spot-Kauf bleibt eine Marktlage-Entscheidung (Ampel C1) mit geordneter Kandidatenliste (A3); die Führung (B1, B3, B4) trägt.
- O46 erledigt; U7, U3, U6 nur noch als Beobachtung, keine Messrunde vor dem Bau der Führung.

# E-103 · Bündel P15 Bestand-Tab + P16 Spot B3 Upbit gebaut (12.10.2026)

**12.10.2026** · Nutzer: *„Ja, den Ausbau eindeutig kennzeichnen, damit man nicht über den alten Code stolpert“*.
- **P15:** Tab *Bestand* ersetzt *Portfolio*. Der Knopf *Letzte Bewertung* (Rollen-Kette, angehalten seit 05.10.) ist **ausgebaut**. Abgelöster Code ist in `portfolio.py`, `letzte_bewertung.py`, `app.py` und im Inventurblatt gekennzeichnet; die Suite wacht darüber.
- **P16:** Upbit-KRW-Listing eines L-Bestands → Mail *„X verkaufen“* (ganze Position, ≤ 6 h). Regel wie gemessen (Teil 0: 137 gleich). Schalter `spot_upbit_aktiv` **aus**, bis du einschaltest.
- **Eigene Festlegungen (fachlich, berichtet):**
  - Startmarke beim ersten Lauf;
  - Zuordnung nur über `symbol_zuordnung` Faktor 1;
  - Futures-Start erst mit P18;
  - der Hinweis *außerhalb* richtet sich nach Binance-**Spot** — das korrigiert auch B1 (Fund der Gegenprobe G4).
- Nachweis: G-Z, Spot §47.6, Schritt7 §23.47.
*(Nachtrag 16.12.: Heute-Stufe „Signal (Altbefund, selten)“, Nachprüfung P3 — **E-267**.)*

# E-104 · Makro-Umfeld gemessen: nicht entscheidbar; Nullwelt N1 ersetzt (14.10.2026)

**14.10.2026** · Nutzer: *„JA – finde ich gut“* (Messplan §51.5, gemeinsame Makro-Grundlage, Urteil nur Krypto) · *„ja starten“* (Hauptmessung).
- **Ergebnis:** Kein Kanal ist für BTC oder Altcoins belegt (0 von 60). Das Urteil lautet *nicht entscheidbar*, weil die Auflösung nicht reicht (gepflanzt +42 % nur in 23 % gefunden). Beste Kandidaten: Netto-Liquidität kurz und Dollar kurz.
- **Eigene fachliche Festlegungen (berichtet):**
  - Die Nullwelt N1 aus dem Plan (zirkuläre Verschiebung) ist **verworfen**, weil ihr Selbsttest fiel (9 statt 0,8 Fehlalarme).
  - Ersatz ist die Surrogat-Nullwelt N2 (gemeinsame Phasen-Randomisierung der Kanäle). Sie ist bei BTC selbst noch zu großzügig; das stützt das Urteil *nicht belegt*, weil eine strengere Nullwelt nur weniger findet.
  - Das Urteil selbst (Bonferroni, Epochen, Spiegelprobe) ist **unverändert**.
  - Gegenprobe 7/7 (Mittelrang).
- **Folge (vorab):** Das Umfeld wird Fakt-Anzeige, kein Gewicht, kein Auslöser, kein Blocker. Die Kandidaten werden vorwärts beobachtet.
- **Gold:** Die Nutzerthese *Vertrauen in Fiat* ist mit den neun Kanälen nicht abgebildet. Vorschlag K10 als Auskunft, zur Abstimmung.
- Nachweis: Spot §51.7, Regelwerksmanual R-R14.

# E-105 · Währung des Vergleichs und Maßstab gewinnbringend (14.10.2026)

**14.10.2026** · Nutzer: *„für mein Fiat Euro als Vergleich, für den Markt Dollar“* · *„gewinnbringend wäre u. U. bereits, wenn man die Inflation schlägt, also nicht investiert ist“*.
- **Entschieden:** Gemessen wird in **Dollar**, bilanziert für den Nutzer in **Euro**. K10 *Vertrauen in Fiat* kommt als Messplan Fassung 2 (Markt in Dollar, Euro-Kaufkraft als Auskunft).
- **Eigene fachliche Festlegungen (berichtet):**
  - Inflation = HICP Euroraum. Risikolos = €STR, beides frei bei FRED.
  - Bilanz in log-Ertrag, denn das ist der geometrische Ertrag und enthält den Schwankungsabschlag.
  - Kosten in der Bilanz, nicht in der Bewertung (Regel 2). Steuern sind Auskunft.
- **Vorschlag, offen:**
  - *gewinnbringend* = schlägt H1 Inflation;
  - *lohnt als Auswahl* = schlägt zusätzlich BTC;
  - Rückgang und Schwankung als Auskunft.
- Nachweis: Spot §51.8.

# E-106 · Thesen und Maßstab geprüft: H-SEL-B nicht erfüllt, Maßstab Fassung 2, Umdenken vorgeschlagen (14.10.2026)

**14.10.2026** · Nutzer: *„Ja – prüfen wir diese Thesen und den Maßstab … sonst müssen wir umdenken“*.
- **K10:** Die Vorprüfung schließt die lange Messung aus. Als Fakt bleibt der Bruch Gold ~ Realzins (Beta −0,38 → +0,20).
- **Inventur** (Euro, nach Kosten, ab 2024): Keine geprüfte Regel schlägt die Inflation.
  - Universum −56 % je 12 M, beste Auswahl −49 %, Rang gegen Zufall 0,94;
  - Führung X2 −12 %; B4 sicher schlechter als Zufall.
- **Eigene fachliche Festlegung (berichtet):** Maßstab **Fassung 2** = Beleg gegen eine gleich große Zufallsauswahl + Bilanz H1/H2/H3 als Fakt. Grund: Eine Hürde allein belegt keine Auswahlfähigkeit. 12 M ab 2024 sind nur 20 überlappende Fenster.
- **Zur Entscheidung (Umdenken):**
  - U-A Altcoins: Schutz statt Auswahl;
  - U-B Anteil statt Auswahl (als Fakt mit Hürden-Bilanz);
  - U-C H-SEL-B Fassung 2 als Ausschluss, S2 Angebot zuerst.
- Nachweis: Spot §51.10, `p50_inventur.py`, `p51_k10.py`.

# E-107 · Ordnung × Regime gemessen: Schutz belegt, kein Regimeschalter (15.10.2026)

**15.10.2026** · Nutzer: *„ja machen wir so“* (Messplan §52.1 vorab, danach U-C).
- **Ergebnis:**
  - 0 von 24 Prüfungen kehren um, 0 von 12 Interaktionen sind auffällig.
  - Das untere Fünftel (B4) ist bei der typischen Münze in 4 von 6 Regimezellen sicher schlechter als Zufall.
  - Das obere Fünftel liegt überall gleichgerichtet, ist aber nicht belegt.
  - Das Niveau hängt stark am Regime: E3 Altcoins −35 % gegen BTC +24 % je 12 M.
- **Eigene fachliche Festlegungen (berichtet):** B4 bekommt **keinen** Regimeschalter (kein Umkehrbefund). Das Niveau je Regime wird Fakt-Anzeige (U-B). Selbsttest bestanden (3 von 4.800), Gegenprobe 28/28.
- **Nächster Schritt:** U-C S2 Angebot, zuerst Datenquellen-Inventar und Abdeckung (Regel *Datenquellen vor dem Bau*).
- Nachweis: Spot §52.2.

# E-108 · U-C S2 Angebot: Datenlage und Vorprüfung (15.10.2026)

**15.10.2026** · Nutzer: *„ja machen wir so“* (U-C nach Ordnung × Regime).
- **Datenquellen:** Ab 2024 gibt es keine freie Quelle (CoinGecko und Coinpaprika nur 365 T, CoinMetrics ohne die neuen Token, DefiLlama-Freigabepläne kostenpflichtig). Möglich ist der Querschnitt 09/2025 bis 09/2026.
- **Vorprüfung:**
  - Die stärkste Verwässerung liegt bei −7,4 log-Pp in 90 T (p 0,0005), die geringste bei +6,4 (p 0,002), jeweils in 6 von 6 Monaten.
  - Weder Alter noch Kursbewegung erklären es. Der Selbsttest ist bestanden.
- **Eigene fachliche Festlegungen (berichtet):**
  - Kein Urteil und keine Regel vor einem zweiten Regime; volle Messung ab 10/2027.
  - Die Datenhaltung läuft über die NB-Fortschreibung und den Desktop-Vollabruf vor 09/2027.
- **Vorschlag, offen:** *Verwässerung 90 T* als Fakt im Mouseover (Paket mit Voranalyse, am NB ab ~12/2026).
- Nachweis: Spot §53.

# E-109 · P22 Verwässerung als Fakt gebaut (15.10.2026)

**15.10.2026** · Nutzer: *„Ja, hätte gerne immer die Verwässerung auch beim Kauf … P22 bauen, prüfen und gegenprüfen.“*
- **Gebaut:** Faktenzeile in B4, B1, B3 und REGEL0 (Kauf), Statusseite, Teilexport. B4-Regel bitgleich. Prüfstand 9/9, Suite 6/6.
- **Eigene fachliche Festlegungen (berichtet):**
  - Fünftel mit Mittelrang wie in der Messung.
  - Zwischen den Stichtagen gilt der Wert **heute**, eingeordnet an den Grenzen des letzten Stichtags (Grund: TAO sprang in drei Wochen von 0 auf +18 %).
  - Keine eigene Mail.
  - „Beim Kauf“ = REGEL0, weil es eine Spot-Kaufmail nicht gibt (E-102).
  - Diagnose: zwei Lesefehler der Mengendatei behoben.
- **Offen, zur Entscheidung:** USB-Ergänzung, P22c Freigabe-Rhythmus als Fakt, P22b Coins außerhalb Binance.
- Nachweis: Spot §54.6/54.7, Schritt7 §23.49.

# E-110 · Ergänzung der NB-Mengendatei und P22c Freigabe-Rhythmus gebaut (15.10.2026)

**15.10.2026** · Nutzer: *„Ja, USB-Ergänzung bauen, P22c danach.“*
- **Ergänzung:** Übertragung über den Drive-Austauschordner statt USB (öffentliche Daten, keine Geheimnisse; USB bleibt möglich). Am NB fügt der Einspieler nur ältere Tage in die markierte Betriebskopie ein und sichert vorher. Prüfstand 7/7.
- **P22c:** Rhythmus der Freigaben als Fakt der Vergangenheit mit der rückgeprüften Trefferquote. Prüfstand 6/6.
- **Eigene fachliche Festlegungen (berichtet):**
  - Die Mail nennt die mit dem laufenden Code reproduzierte Quote (wöchentlich 77 % statt 74 % aus p55; Mindestlänge 30 T).
  - Kein Satz ohne laufenden Rhythmus.
  - „Fällig gewesen“ ab 3 T Überschreitung.
- Nachweis: Spot §54.8, §55; K-UE-1.

# E-111 · P22b Variante B gebaut; Feature-Wunsch O51 (15.10.2026)

**15.10.2026** · Nutzer:
- *„Ja, Variante B bauen, prüfen und gegenprüfen.“*
- *„Merke dir noch ein Feature für die neue oder alte Watchlist: Assets wieder entfernen und nicht nur ausmustern.“*

**Gebaut:** Coins außerhalb Binance stehen in einer eigenen Zusatztabelle. Nur die Verwässerung liest sie; B4-Klassen und turnover bleiben bitgleich. Der NB-Job holt die Historie selbst.

**Eigene fachliche Festlegungen (berichtet):**
- Stablecoins werden an der Kursruhe erkannt (dieselbe Regel wie B4), Cash-Äquivalente der Watchlist sind ausgenommen.
- Ein Abruffehler ist kein Urteil.
- Höchstens 20 Erstabrufe je Lauf.
- Die Hauptreihe hat Vorrang vor dem Zusatz.

**O51:** Watchlist-Assets entfernen statt nur ausmustern. Gemerkt, Voranalyse folgt.

Nachweis: Spot §57.1, Schritt7 §23.50, K-UZ-1.

# E-112 · Flughöhe: Termin als Fakt, Reihenfolge, W1 (a) (15.10.2026)

**15.10.2026** · Nutzer:
- *„Makro-Regime ist grundsätzlich für alle Assets relevant und sollte eine Rolle spielen.“*
- *„CPI … als Terminangabe relativ sinnfrei ohne Werte.“*
- *„W1 – warum sollten wir den Prüfblock jetzt aus der Mail entfernen?“*
- *„Entscheide du.“*

**Eigene Festlegungen (berichtet):**
- **Reihenfolge:** zuerst *Termin mit Wert* (Hebel), dann *Makro als Risiko-Bremse*; O51, W1 und die Terminzeile gebündelt zum nächsten NB-Pull.
- **W1:** Variante (a). Der Prüfblock bleibt, markiert *„gemessen: trennt nicht – nicht danach handeln“*. Er löst nichts aus, und die Messung im Betrieb läuft weiter.
- **Makro:** nicht über die Richtung, sondern als Risiko-Bremse (ungleich: nur kleiner, nie größer). Die Stärke kommt aus der Messung.
- **Ergebniserwartung durch ein LLM:** abgeraten. Die Prognosequellen werden nur auf eine freie Historie geprüft.
- **Termin** (Vorprüfung §23.53): als Fakt mit gemessenem Ausschlag in die REGEL0-Mail, **nicht** als Gewicht. Bau nach Ja.

Nachweis: Schritt7 §23.53, Plan O51–O53.

# E-113 · Bündel O52/O51/W1 gebaut; Entfernen nur ohne Bestand (15.10.2026)

**15.10.2026** · Nutzer:
- *„OK“*.
- *„Assets entfernen – ja, nur für Assets, welche nicht im Bestand sind und aus der Beobachtung fallen sollen.“*
- *„Du hast ein DB-Backup, wenn dir Daten fehlen.“*

**Festlegungen:**
- **Entfernen:** gesperrt bei Bestand (frei + gestakt) und bei offener Hebelposition. Ist die DB nicht lesbar, wird ebenfalls gesperrt.
- **Gelöscht wird nichts:** Signale, Kurse und Historie bleiben, und erneutes Hinzufügen hebt das Entfernen auf.
- Die Terminzeile ist ein **Fakt mit Messwert, kein Gate**. Das Fenster beginnt 2 h vor dem Einstieg, weil der gemessene Ausschlag 2 h dauert.
- **Fehler behoben (berichtet):** FRED lieferte bisher nie einen künftigen Termin.
- **Backup:** Die NB-Sicherungen im Austauschordner werden nur als Wegwerf-Kopie auf D: gelesen und danach gelöscht.

Nachweis: Schritt7 §23.54, Plan O51/O52, K-TM-1.

# E-114 · O54 Makro-Lage: Statusseite oben + jede Handlungsmail (15.10.2026)

**15.10.2026** · Nutzer:
- *„Ja zu O54 auf der Statusseite als Bereich oben“*;
- *„was ist mit der GUI im Bereich Regime, was ist hier geplant?“*

**Gebaut:**
- Makro-Lage lang/kurz als **Fakt**, dieselbe Rechnung wie die Messung §51.7, kein Gate.
- Ganz oben auf der Statusseite und als Zeile in REGEL0 und B1/B3/B4.

**GUI:** Der Reiter *Regime* zeigt die alte Kette (Stand 14.08.); sein Override wirkt auf nichts. Geplant (10.10., Ja) ist *Markt (Krypto)* in GUI-Stufe 2. Die Makro-Lage kommt dort als Abschnitt hinzu.

**Berichtet:**
- Fehler im eigenen Bau: Ein zu kurzer Abruf zeigte *kurz Gegenwind*, richtig ist *neutral*.
- Gefunden im Prüfstand, vor dem Commit.

Nachweis: Schritt7 §23.57/§23.58, K-ML-1.

# E-115 · P11c Hebelführung folgt dem Wallet-Abgleich; P11b als Nächstes (16.10.2026)

**16.10.2026** · Nutzer:
- *„die Hebelführung funktioniert nicht korrekt, ETH ist bereits geschlossen und BTC verringert worden“*;
- *„Ja, Schritt 1 bauen“*;
- *„ETH wurde vorgestern in der Nacht ausgestoppt und BTC gestern Nachmittag“*.

**Gebaut:** Die Hebelführung (Mail, Statusseite, GUI, Deckel) führt die Positionen gegen die Bitpanda-Wallets. Laut Wallet geschlossene werden nicht mehr gemeldet; abweichende Mengen kommen aus dem Wallet.

**Eigene Festlegungen (berichtet):**
- Korrigiert wird **nur bei frischem Wallet-Stand**, also nie gegen eine eben eröffnete Position, die das Wallet noch nicht kennt.
- Der **Kredit** kommt aus dem Wallet, wenn nur eine Position offen bleibt, sonst anteilig.
- Der **Einstand** bleibt der gespeicherte.
- Die gespeicherten Positionen werden **nicht** verändert; die Datenkorrektur gehört zu P11b.

**Nächster Schritt:** Voranalyse P11b. Bitpanda führt jede Eröffnung als eigene Teilposition (Rohbuchungen 14./15.10.).

Nachweis: Schritt7 §23.59, K-HF-W1.

# E-116 · P11b Hebelpositionen als Buch je Symbol gebaut (16.10.2026)

**16.10.2026** · Nutzer: *„Ja, mach noch zur Sicherheit eine Prüfung, ob alle Stellen im Code und laut Doku abgedeckt sind“* · *„prüfen und gegenprüfen und Doku“*.

**Gebaut:** `hebel_positions` wird aus dem Buch je Symbol der neuen Bitpanda-Schnittstelle gefüllt, eine Zeile je Lebenszyklus. Die alten 191 Zeilen sind gesichert (`hebel_positions_alt_bis_16_10`); der alte Importer läuft nur noch, solange nicht umgestellt ist.

**Eigene Festlegungen (berichtet):**
- Das ganze Buch wird bei jedem Lauf neu durchgerechnet (deterministisch, ohne Zustandsfehler).
- Geschlossene Zeilen tragen die Werte vor dem letzten Abgang.
- Der Status heißt `liquidiert`, weil er ausdrücklich von Bitpanda kommt; die alten Zeilen behalten `wahrscheinlich_liquidiert`.
- Eine unvollständige erste Historie stellt **nicht** um.

Nachweis: Schritt7 §23.60/§23.61, K-HB-1, Paket Hebelbuch.

# E-117 · W3 Regime kurz als Gewicht für REGEL0: Vorprüfung NEIN, bleibt Auskunft (16.10.2026)

**16.10.2026** · Nutzer: *„ja alle vier Zeilen sind in der Mail, weiter mit W3“*.

**Eigene Festlegungen (berichtet):**
- **Keine neue Vollmessung.** BTC 24/72/120 h (2.670) und 30 T (2.686) sind schon gemessen; dazu gilt die Abbruchregel vom 29.09. (W2 ist die letzte Wettermessung). 7 T liegt dazwischen.
- **Stattdessen eine Vorprüfung als Auskunft**, vorab festgelegt und committet (§23.62): ein Merkmal (BTC 7 T), vier Mengen, zweiseitig, Tagesblock.
- **Ergebnis:** 0 von 4 Mengen über der Weiter-Schwelle ⇒ **NEIN**. Das Vorzeichen wechselt von 2025 auf 2026 (Gegenprobe 3/3 gleich). Keine Umkehr ⇒ keine Sperre.
- **Berichtigt:** Die z-Werte in §23.52 waren naiv (−5,2 / +3,6). Mit Tagesblöcken sind es −1,8 / +1,3.
- **Folge:** Flughöhe Ebene 2 bleibt **Auskunft**. REGEL0 unverändert, keine Mail-Zeile, kein NB-Pull. Weiter mit P19 und der Hauptlinie.

Nachweis: Schritt7 §23.62, `p60_w3_vorpruefung.txt`, `p60_gegenprobe.txt`.

# E-118 · P19 Season-Ampel als Fakt gebaut, Marktscan ruht (17.10.2026)

**17.10.2026** · Nutzer: *„ok weiter mit P19 – hast du alles geprüft und gegengeprüft?“*. Abgestimmt war der Bauumfang am 14.10. (*„Ja passt vorerst“*, Spot §49.3).

**Stand-Prüfung vor dem Bau** (Spot §49.5): Voranalyse und Gegenprobe gelten weiter. Neu: DefiLlama ändert die Stablecoin-Reihe rückwirkend (Stand an 8 Tagen anders, Stufe an keinem). Die Makro-Lage (O54) holt M2 und die Netto-Liquidität schon am NB.

**Eigene Festlegungen (berichtet):**
- Die Stablecoin-Reihe wird je Lauf ganz geholt. Ein Wechsel zählt nur gegen die zuletzt **gemeldete** Stufe, sodass eine Revision keinen Scheinwechsel erzeugt.
- FRED über `makro_lage.hole_reihe` statt eines eigenen fredgraph-Nachladers.
- GUI nach dem abgestimmten Zielbild G2: Reiter **Spot** und **Markt (Krypto)**; *Regime* bleibt bis GUI-5.
- Mail-Zeile ohne Netto-Liquidität (steht als K2 schon in der Makro-Zeile).
- Mail beim Stufenwechsel gebaut, Schalter `season_ampel_aktiv` **aus**, bis O47 Schritt 2 vorliegt (§49.4). Mit Schalter aus wird ein Wechsel protokolliert und beim Einschalten **nicht** nachgeholt.
- **O43:** `marktscan.aktiv: false` (Nutzer 10.10.: *„JA“*).

Nachweis: Spot §49.5/§49.6, `p19_pruefstand.txt` 12/12, `p19_bau_gegenprobe.txt` 3/3, `p18_pruefstand.txt` 13/13, Paket SeasonAmpel; K-SP-4, K-GUI-7, K-MS-1.

# E-119 · P11d: 'nachgeholt' ist kein Fehler – eigener Betreff (17.10.2026)

**17.10.2026** · Nutzer: *„ja P11d noch bauen und mit in den Pull“*.

**Gebaut:**
- Der Stundenlauf gibt die **Art** der Meldung mit aus (`veraltet_gemeldet`, `nachholen_ausgelassen`, `nachgeholt_signale`).
- Hat die Rechnung nach einer Unterbrechung **nur** Stunden nachgeholt, heißt die Mail *„REGEL0 nachgeholt (n Std.) – Rechnung erfolgreich“* und nennt Stunden und Signale.
- **Datenbasis veraltet** oder eine **nicht nachholbare** Stunde bleiben *„Job 'regel0_rechnung' fehlgeschlagen“*, auch gemischt mit *nachgeholt*.
- Der Spam-Schutz gilt je Art getrennt: Eine Nachgeholt-Mail hält einen echten Fehler nicht zurück.

**Eigene Festlegung (berichtet):** Die Mail bleibt, wie geplant, aber als Auskunft. Die Handlung bei einem Stillstand kommt aus der Stillstandsmail (K-ALARM-2).

Nachweis: `p11d_pruefstand.txt` 7/7 (darunter der echte Fall vom 16.10. 18:30), `p11d_gegenprobe.txt` (66 NB-Läufe, 0 Abweichungen); Paket Nachgeholt; K-NG-1.

# E-120 · O21 Stufe 1 gebaut: Messstand im Betrieb, Zeile sofort in der Signalmail (17.10.2026)

**17.10.2026** · Nutzer: *„ja A1 bis A6 bauen, finde die Zeile für den Messstand sollte sofort vorhanden sein“*.

**Gebaut:** laufende Ergebnismessung jedes REGEL0-Signals (gleiche Rechnung wie die Messung), Messstand mit Spanne über Tage, echte Trades gegen ihr Signal, Prüfblock gegen den Ausgang; Statusseite, Teilexport, Diagnose; **Zeile *Messstand im Betrieb* in jeder REGEL0-Signalmail**.

**Eigene Festlegungen (berichtet):**
- **Befund und Anzeige auf dem 99-%-Band**, Befund erst ab 10 Tagen. Grund: Selbsttest – mit 95 % meldete der Befund bei einem Betrieb genau wie die Messung zu oft eine Abweichung (10 T 12,5 %); mit 99 % höchstens 4,9 %.
- Die Zeile nennt immer Signale, **Tage**, Spanne und den Satz *„ob der Vorteil die Kosten (0,48 %) schlägt, ist so erst nach Jahren entscheidbar“*, damit sie nicht genauer wirkt, als sie ist.
- Label *Messstand im Betrieb* (nicht *Messstand* – so heißt die Zeile des Prüfblocks).
- Echte Trades nur als Fakt (Signal, Verzug, Haltedauer); das Ergebnis in EUR ist Stufe 1b.

Nachweis: Schritt7 §23.64/§23.65, `o21_pruefstand.txt` 9/9, `o21_gegenprobe.txt`, Paket Messstand; K-O21-1.

# E-121 · M1 und B1/B2: gemailte Signale zuerst, Hebel-Ergebnis in EUR in der Mail – Wert zum Schlusskurs, nie „realisiert“ (17.10.2026)

**17.10.2026** · Nutzer: *„ja M1 und B1/B2 bauen, EUR-Ergebnis auch in die Mail – bei Hebel Vorsicht … der Verlust wird in Ö erst bei Verkauf in Fiat realisiert“* und das Bild *EURCV Gesamtverlust −50,64 %*.

**Gebaut:** Messstand mit den gemailten Signalen zuerst (M1); je echtem Hebel-Trade Eigenkapital, Wert zum Schlusskurs, Gebühr und Ergebnis in EUR mit den Wachen P1–P4 (B1); Statusseite, Teilexport und eine zweite Zeile *Deine Hebel-Trades* in der REGEL0-Signalmail (B2).

**Eigene Festlegungen (berichtet):**
- Das Ergebnis heißt **„Ergebnis zum Schlusskurs“**; das Wort *realisiert* kommt nicht vor, eine steuerliche Einordnung auch nicht.
- Die Zeile sagt, warum Bitpanda das Minus beim **EURCV** zeigt: Das Eigenkapital ging als EURCV hinaus, der Rest kam als Coin zurück.
- Ein Zyklus, dessen Buchungen die Wachen verletzen, bekommt **kein** Ergebnis (*NICHT berechnet*).

Nachweis: Schritt7 §23.66/§23.67, `o21_pruefstand.txt` 13/13, Paket Messstand; K-O21-2.

# E-122 · Spot-Mails: „verkaufen oder in EURCV tauschen“ (17.10.2026)

**17.10.2026** · Nutzer: *„ja zu deinem Vorschlag zum Verkauf“* (er tauscht oft in EURCV statt in Fiat zu verkaufen).

**Gebaut:** B1, B3 und B4 nennen beide Wege, *verkaufen oder in EURCV tauschen*, mit dem Satz, dass die Wahl beim Nutzer liegt und gemessen der Ausstieg aus dem Coin ist. Die Regeln sind unverändert, eine steuerliche Aussage gibt es nicht.

Nachweis: Spot §58; P14 10/10, P16 12/12, P18 13/13; K-SP-5.
*(Nachtrag 16.12.: „verkaufen oder in EURCV tauschen“ gilt auch für K1/K2-Entnahmen im Kern; Tausch löst nach Nutzerangabe in Ö keine Steuer aus — **E-270**.)*

# E-123 · E1–E3: Haltedauer als gemessener Fakt in der Positionsführung (18.10.2026)

**18.10.2026** · Nutzer: *„ja E1 bis E3 bauen“*.

**Gebaut:**
- **E1:** Die 24-h-Ausstiegserinnerung nennt den Fakt aus §23.68 und die Liquidationsnähe der Stufe.
- **E2:** Ist die Position 72 h nach dem Einstieg noch offen, kommt **einmal** eine zweite Erinnerung mit Haltedauer, H15-Führung und Fakt.
- **E3:** Die Hebelführung (H15-Mail, Statusseite, Diagnose) nennt je offener Position *„seit n h offen (Regel 24 h)“* mit dem zugehörigen REGEL0-Signal oder *„eigene Entscheidung“*.

**Eigene Festlegungen (berichtet):**
- Fakt, kein Gate.
- E2 nur nach verschickter erster Erinnerung.
- E2 entfällt endgültig bei keiner offenen Position oder wenn die Position schon vor dem Signal offen war.
- Zuordnung wie `trades()`, sekundengenau.

Nachweis: Schritt7 §23.69; `e123_pruefstand.txt` 39/39, `e123_gegenprobe.txt` 15/15 (echte NB-Kopien); Paket Haltedauer; K-HD-1.

*(Ausgabeort nach E-223, **E-248**: E1 (24-h-Erinnerung) und E2 (72-h-Erinnerung) gehen mit der REGEL0-Signalmail zu **R**; E3 steht in der H15-Mail, die als Ausnahme eigene Mail bleibt.)*

# E-124 · Season-Ampel: Mail beim Stufenwechsel eingeschaltet, Vorbehalt „zwei Zyklen“ (18.10.2026)

**18.10.2026** · Nutzer: *„ja E-124 umsetzen“*, nach O47 (Spot §59).

**Grundlage:** Der Holdout 2017/18 trägt (Season-Klima 76 % Season-Wochen, kalt 0 %, Ruhe im Absturz 2018). Einschränkungen:
- Der Beginn wird nicht genau vorab erkannt (2016/17: 19 T danach).
- Die Trennung kommt vor allem aus dem Regime.
- B3 trägt vor 2021 nichts Eigenes bei.

**Umgesetzt:**
- Schalter `season_ampel_aktiv` an (`regel0_betrieb.yaml`).
- Vorbehalt *„geprüft an zwei Zyklen (2017/18, 2020/21) – trennt Season-Phase und Bärenmarkt, erkennt den Beginn nicht genau vorab“* in Zeile, Mail, Statusseite und Reiter.
- §36.4 K4 berichtigt.

**Nicht:** keine Ampel in den REGEL0-Mails (für den Hebel nicht messbar, §59.12).

Nachweis: Spot §59.14; `p19_pruefstand.txt` 14/14, `p19_bau_gegenprobe.txt` 3/3; K-SP-6.

# E-125 · Bilanz der LLM-Komponente: kein messbarer Mehrwert auf allen geprüften Wegen (21.10.2026)

**21.10.2026** · Nutzer: *„Die LLM-Komponente sollte einen Mehrwert liefern – was wir offenbar nicht schaffen … Wenn sich das als Deadend herausstellt, brauchen wir das System so nicht weiterverfolgen. Halte alle Ergebnisse fest. Danach Recherche Grid-Trading.“*

**Festgehalten:** `Bilanz_LLM_Komponente_21_10.md`. Elf geprüfte Wege, keiner trägt:
- Urteil über Zahlen (N4, N5, A2);
- Entscheider;
- Regime als Gewicht;
- Ereignisse als Fakt (E-1);
- Asset-Nachrichten (L-C);
- Marktnachrichten (L-C2).

Der Engpass ist die **Information**, nicht das Modell. Dazu kommt ein Kontaminationsbefund: Gemini kennt 2025. Daraus folgt ein Vorbehalt für N4/N5.

**Betrieb:** unverändert, der Prüfblock bleibt markiert *„trennt nicht“*. Die Entscheidung über die Komponente und das System liegt beim Nutzer.

**Nächster Schritt:** Recherche Grid-Trading (BTC und ein Altcoin).

# E-126 · Börse und M-A: Fusion ist steuereinfach; die Trendallokation BTC ↔ EURCV trägt nicht (21.10.2026)

**21.10.2026** · Nutzer: *„recherchiere ob FUSION auch steuereinfach ist“* · *„ja M-A Voranalyse starten, Messplan vorab festlegen“* · *„ja Messplan so festlegen, prüfen gegenprüfen und doku“*

**Börse (Fakt, Bitpanda-FAQ *Tax Withholding in Austria*):**
- **„Bitpanda Fusion Trades“** stehen dort unter dem **automatischen KESt-Abzug**.
- Fusion hat *„One balance. One account.“*, eine API mit Handelsrecht und Gebühren von 0,25 % bis 0,02 % je nach Volumen der letzten 30 Tage.
- Krypto→Krypto-Tausch (auch in einen Stablecoin) ist laut FAQ *„tax-free at execution“*.
- Andere steuereinfache Anbieter (Coinfinity, 21bitcoin) bieten praktisch nur BTC; bei Bybit EU sind die Angaben widersprüchlich.
- ⇒ Für ein Grid braucht es **keine neue Börse**.

**M-A** (Spot §60, Messplan vorab c18e23f2):
- Getestet: R2, 10-Monats-Schnitt, BTC ↔ EURCV, in EUR, Teil A 2011–2016 und Teil B 2017–2026.
- Ergebnis: **trägt nicht**; S1–S4 alle nein, Gegenprobe 7/7.
- Kern ist das Verspätungsproblem aus F1:
  - Ausstieg 54–158 T nach dem Hoch (−28 bis −81 %), Wiedereinstieg 50–199 T nach dem Tief (+30 bis +176 %);
  - die Monate draußen waren im Mittel positiv;
  - schnelle Abstürze blieben ganz unberührt.
- Der Rückgang ist kleiner, aber nicht besser als bei zufällig verschobenen Phasen. Teil A kostet Ertrag (0,735).

**Betrieb:** unverändert. **Gesamtbild:** Der Regimewechsel liefert bei BTC weder schnell (2.599) noch langsam (§60) einen Zeitpunkt.

**Berichtigung 19.11.2026** (Methodenprüfung, nachgerechnet, Spot §60.7): Die Zahlen bleiben, das Urteil war zu stark. Teil A ist **nicht entscheidbar** (ein um 3 Monate verzögertes Orakel trennt dort nicht), Teil B ist **nicht trennbar** (R2 0,80 / 0,86 bei auflösender Anlage). S4 (Zickzack mit 7-Tage-Einbruch) und S1 (arithmetisch statt kumuliert; kumuliert draußen in B −29 %) waren ungültig gestellt. „Großer Teil Mechanik“ ist falsch: der Rückgang der Regel liegt deutlich über dem Median der Zufallslage.

# E-127 · Grid-Trading endet an der Größe: die Rückkehr zur Mitte ist rund zehnmal zu klein für die Gebühr (22.10.2026)

**22.10.2026** · Nutzer: *„ok, können eine kurze Prüfung machen für W-A, dann müssen wir u. U. zurück zu Alternativen oder Bestehendes noch einmal analysieren.“*

**Ergebnis** (`Recherche_Grid_Trading_21_10.md` §9 bis §9.4):
- Gemessen wurde die Varianz-Ratio der Stundenrenditen 2023-09 bis 2026-08: VR(24) BTC 0,952 · ETH 1,030 · SOL 0,918 · LINK 0,940.
- Eine eingepflanzte Rückkehr dieser Stärke bringt einem Gitter **rund 0,02–0,03 % je Ausführung**. Die Fusion-Gebühr liegt bei 0,25 %.
- Selbst bei zehnfacher Stärke (VR 0,55) wären es nur 0,18 %.
- ⇒ **Grid wird nicht weiterverfolgt.** Stufe 2 (1-Minuten-Daten) entfällt.

**Zwei Fehler der Messanlage**, beide vom Selbsttest gefunden, bevor ein Ergebnis bewertet wurde:
- Die Umordnungs-Nullwelt fixierte das Monatsende (Fassung 1 ungültig).
- Die Nullwelt mit Monatsdrift war auf das echte Ende zentriert (Fassung 2 gesperrt).
- Fassung 2b ist unverzerrt, aber für den Rang zu unscharf. Das Urteil kam deshalb über die Auflösung.

**Betrieb:** unverändert.

**Nachtrag 25.10.2026 (E-141, Prüfbericht):** Präzisierung: Fassung 1 war gesehen, bevor ihr Selbsttest lief (Gegenprobe G3). Das Urteil über die Auflösung war nicht vorab geplant; es ist robust, weil selbst die zehnfache Stärke nicht reicht.

# E-128 · Bestandsaufnahme A1: innerhalb der bestehenden Ansätze ist kein Weg offen (22.10.2026)

**22.10.2026** · Nutzer: *„ja A1 Bestandsaufnahme starten … mit Alternativen meine ich nicht nur Anpassungen der bestehenden Strategien, sondern auch neue Ansätze … aber mach zuerst die Prüfung A1.“*

**Ergebnis** (`Bestandsaufnahme_brutto_netto_22_10.md`):
- **Vor** Kosten trägt als Ertrag nur die REGEL0: unverzerrt +0,30 % je Handel gegen 0,48 % Kosten, also eine Lücke von rund 0,18 Pp.
- Keiner der Hebel schließt sie, auch nicht zusammen und auch nicht als Obergrenze in der Rückschau:
  - Fusion ohne Hebel kostet 0,50 %;
  - 12 h halten gibt −0,07..−0,11 Pp, selbst bei stündlicher Finanzierung;
  - die Sperre bei Signalflut bestenfalls −0,04 Pp;
  - beides zusammen −0,03..−0,08 Pp;
  - Informationsmonate (K_IG) und Wucht sind schon gemessen, schwach bzw. ohne Richtung.
- Die Tagesblock-Unsicherheit (±0,5 Pp) ist größer als die Lücke.
- Netto trägt nur **Mitnahme ×3** (Spot), als Schadensbegrenzung. Gegenprobe 4/4.

**Folge:** Es werden keine Anpassungen an bestehenden Strängen weiterverfolgt. Der nächste Schritt sind **neue Ansätze** (Nutzerauftrag). **Betrieb:** unverändert (REGEL0 als Vorwärtsprotokoll mit kleinen Einsätzen).

# E-129 · Recherche neue Ansätze (R-A): Belegt sind Prämien und Bremsen, kein Vorhersage-Vorteil (22.10.2026)

**22.10.2026** · Nutzer: *„ja R-A Recherche starten, prüfen, gegenprüfen und Doku – … bitte im Detail durchplanen und analysieren“*.

**Ergebnis** (`Recherche_Neue_Ansaetze_22_10.md` §5–§7; vier Recherchen, Gegenprüfung 12 Aussagen an Primärquellen, eigene Gegenrechnung):
- **Kein** Ansatz liefert einem Privatanleger einen nachweisbaren Rendite-Vorteil nach Veröffentlichung und Kosten.
  - Krypto-Carry: Prämie seit 2025 eingebrochen, bei Bitpanda nicht umsetzbar.
  - Trendfolge: TSMOM Sharpe 1,41 → 0,41 nach Veröffentlichung.
  - Faktoren nach Veröffentlichung etwa halbiert, über ETFs ≈ 0.
  - Kalendereffekte verschwunden.
  - Paarhandel und Liquiditätsgabe negativ.
- **Belegt** sind:
  - Prämien, die man **hält** (Aktien, Anleihen, Krypto-Beta, Staking);
  - **Bremsen für Rückgänge** (Trendfilter über mehrere Anlageklassen, Volatilitätssteuerung, Diversifikation);
  - niedrige Kosten und wenig Steuerreibung.
- **Engere Wahl:**
  - W1 Multi-Asset-Grundportfolio mit Trendfilter (Risiko, nicht Rendite);
  - W2 Staking-Lücke im Bestand (Fakt);
  - W3 Carry nur beobachten.
- **Nebenbefund:** Die Bitpanda-Margin-Finanzierung wird alle 4 h berechnet (Kostendokument v4.0.0). Damit ist die offene Faktfrage aus E-128 geschlossen, das Urteil bleibt.

**Zur Abstimmung:** Die Wirkung liegt im **Aufbau und in der Führung eines Portfolios**, nicht in Signalen. Das ist eine Änderung der Systemaufgabe. **Betrieb:** unverändert.

# E-130 · REGEL0-Kosten: trägt auf Kraken-Perps (Rückschau), auf Bitpanda nur der Limit-Einstieg mit Vorbehalt (23.10.2026)

**23.10.2026** · Nutzer: *„ja P-A Voranalyse starten, prüfen, gegenprüfen und Doku – ich hätte gerne noch REGEL0 weiter optimiert, bis wir auch auf BP tragen.“*

**Ergebnis** (`Voranalyse_REGEL0_Kosten_23_10.md` §3–§5, Plan vorab 82a1fe89, Gegenprobe 4/5 mit einem inhaltlichen Fehlschlag):
- **P-A Kraken Pro** (Taker 0,05 %, belegt):
  - netto **+0,18 bis +0,28 %** je Handel unverzerrt, positiv in jedem Jahr;
  - Abdeckung 47 % (API-Liste, Kriterium ≥ 50 % knapp verfehlt);
  - nicht steuereinfach, ESMA-Hebelfrage offen.
- **P-O Bitpanda:**
  - Haltedauer im 4-h-Takt und Auswahl nach Schwankung tragen nicht.
  - Der **Limit-Einstieg 1 % unter dem Schluss** liegt über 2025–26 bei +0,11 Pp, **2026 aber negativ** (3 von 4 Mengen).
  - Offene Faktfrage: Gibt es Limit-Orders bei Bitpanda-Margin?

**Betrieb:** unverändert. **Zur Abstimmung:** welcher Messplan (Wahl 2024, Bestätigung je Jahr).

**Nachtrag 25.10.2026 (E-141, Prüfbericht):** **Berichtigt:** „trägt auf Kraken-Perps“ beruht auf Punktwerten. Das Tagesblock-Band (unverzerrt −0,35 bis +0,79 %) schließt die Null ein, und die Abdeckung von 47 % liegt unter dem eigenen Kriterium von 50 %. Richtig ist **nicht entscheidbar**; nach E-139 ohne Grundlage.

# E-131 · M-L: Der Limit-Einstieg trägt auf Bitpanda nicht – REGEL0 schlägt den Markt, aber der Markt fiel (23.10.2026)

**23.10.2026** · Nutzer: *„ja Messplan M-L so festlegen, prüfen, gegenprüfen und Doku“*; Nutzer-Fakt: Bitpanda-Hebel ohne Limit-Kauf, Spot mit Limit.

**Ergebnis** (`Voranalyse_REGEL0_Kosten_23_10.md` §7–§7.2, vorab e6e30261, Fassung 1b nach Selbsttest bacc11d4, Gegenprobe 3/3):
- Auf 2024 gewählt wurde ein Limit 0,5 % unter dem Kurs.
- Bestätigung unverzerrt: 2025 ≈ 0 (−0,05 bis +0,05 %), **2026 −0,21 bis −0,27 %** je Handel.
- Das gilt auf allen Basen (Hebel, Hebel mit Schlupf, Fusion-Spot). ⇒ **trägt nicht**.

**Befund:**
- REGEL0 liegt gegenüber Zufallsstunden derselben Coins um **+0,6 Pp (2025) bzw. +0,3 Pp (2026)** vorn (Rang 1,00).
- Die Altcoins fielen aber im Mittel um −0,28 bzw. −0,13 % je 24 h. **Drift plus Kosten** zehren den Vorsprung auf.

**Betrieb:** unverändert.

**Nachtrag 25.10.2026 (E-141, Prüfbericht):** **Berichtigt:** Der Befund „REGEL0 schlägt den Markt um +0,6/+0,3 Pp, Rang 1,00“ beruht auf einer Nullwelt, die nicht tagestreu ist (30 % Fehlalarm, E-139). Je Tag gewichtet ist der Vorsprung negativ. Das Urteil „trägt nicht“ bleibt.

# E-132 · E-A: REGEL0 als Kaufzeitpunkt geplanter Spot-Käufe trägt nicht; 4-Jahres-Zyklus nur als Fakt (23.10.2026)

**23.10.2026** · Nutzer: *„ja E-A Messplan festlegen, prüfen, gegenprüfen und Doku, auf BP“*, mit vier Hinweisen (Vorwissen, BP, Zeiträume und Zyklen, Regimewechsel).

**Ergebnis** (`Voranalyse_Einstieg_EA_23_10.md`; vorab 4241f1e0, Fassung 1b nach Selbsttest 5d864b99, Ergebnis 5cc2acf0):
- Auf 2024 gewählt wurde ein Fenster von 7 Tagen.
- Gegen Zufallsstunden im selben Fenster liegt REGEL0 2025 auf Rang **0,00**, 2026 auf Rang **1,00**. Das gilt für Kern und Altcoins; die Gegenprobe mit gleicher Wartezeit (G5) bestätigt es.
- Im steigenden Regime liegt der Rang bei 0,03, im fallenden bei 0,99.
- Der Kaufvorteil ist Wartedrift. ⇒ **trägt nicht**; der Kauf am festen Tag bleibt.
- **Vorwissen bestätigt:** M-0c L3 (REGEL0 als Spot-Handel trägt nicht, der Vorsprung ist nach 72 h weg).

**Zyklus** (§6):
- Der Zeitplan hält bisher, die Form weicht ab (−54 %, 8,8 Monate, Boden nicht bestätigt).
- Das Halving als Ursache ist nicht belegt.
- ⇒ Nur als **Fakt** in die Mail, nie als Auslöser (Regel 1).

**Bilanz REGEL0 auf Bitpanda:** Kosten, Auswahl, Limit und Timing geplanter Käufe sind geprüft, und nichts trägt. Getragen hat das Signal nur als 24-h-Handel bei niedrigen Kosten (Kraken, E-130).

**Betrieb:** unverändert.

**Nachtrag 25.10.2026 (E-141, Prüfbericht):** **Berichtigt:** Die Nullwelt war nicht tagestreu, dazu kommt Pseudo-Replikation über die vier Mengen. Die Ränge 0,00/1,00 und Regime 0,03/0,99 sind überzeichnet; „Wartedrift“ und „kippt mit dem Regime“ gelten nur als Tendenz. Das Urteil „trägt nicht“ bleibt.

# E-133 · F-1 Marktfilter für REGEL0: mit 2024–26 nicht entscheidbar – selbst perfektes Timing ist nicht von Zufall zu trennen (23.10.2026)

**23.10.2026** · Nutzer: *„ja F-1 Messplan festlegen … wir sollten breiter denken … die größte Bremse ist offenbar der Gesamtmarkt … Makro und traditionelle Märkte (Nasdaq, Zinsen, Anleihen)“*.

**Ergebnis** (`Voranalyse_REGEL0_Marktfilter_23_10.md`, vorab 590bcdac):
- Sechs Filter aus dem bestehenden Schema: Makro Gesamt kurz/lang, Netto-Liquidität, Dollar, Nasdaq 200 T, BTC 200 T.
- Der **Selbsttest sperrt**: Fehlalarm 0/200 ✔, aber die Positivkontrolle (Orakel-Filter mit Zukunftswissen) erreicht nur Rang 0,92–0,94.
- Verbesserung des Orakels +0,93 Pp gegen P99 der Zufallsfilter +1,43 Pp: 22 Zustandsstrecken in 20 Monaten, Tagesnetto ±5 %.
- ⇒ **nicht entscheidbar**; die Filter sind nicht angesehen.

**Der Nutzerhinweis bleibt richtig:** Der Gesamtmarkt ist die größte Stellschraube (2.598, E-131). Nachweisbar wird er nur mit **mehr Jahren REGEL0-Handel** (Signale 2019–2023 nachrechnen, Download nötig).

**Betrieb:** unverändert.

# E-134 · H-A Voranalyse: Die REGEL0-Historie zu verlängern lohnt für große Markteffekte; Marktphasen auf zwei Ebenen; Indikator-Atlas vorgeschlagen (23.10.2026)

**23.10.2026** · Nutzer: *„ja H-A Voranalyse starten …“*, Hinweise: übergeordnete und kleinere Marktphasen unterscheiden; rückwirkend prüfen, welche Indikatoren in welchen Phasen relevant waren.

**Ergebnis** (`Voranalyse_REGEL0_Historie_23_10.md`, Gegenprobe 4/4):
- **Auflösung:** Mit 2020-06 bis 2026-08 statt 2024–26 steigt die Fundquote für einen Markteffekt von 1,0 Pp von 31 % auf 84 %. 0,5 Pp bleiben schwach (12 % → 30 %).
- **Machbar:**
  - Der Erzeuger `regel0_rechnung --ordner` arbeitet auf einem eigenen Datenordner.
  - ⚠️ Das Monatsmodell lernt fest ab 2023-01; für die Monate vor 2024 braucht es eine dokumentierte Regel. 2024–26 muss bitgleich bleiben.
  - Der Download umfasst grob 0,5–0,7 GB, frei, und braucht ein Ja.
- **Marktphasen BTC:**
  - übergeordnet 6 (4 Zyklus-Bärenmärkte, 2 Einbrüche im Bullenmarkt; der jetzige läuft noch);
  - kleiner 86 Wendepunkte 2013–2026 (24 ab 2020-06, 8 in 2024–26).

**Vorschlag V-1:** erst der **Indikator-Atlas** (Vorlauf je Indikator vor den Wendepunkten, Nullwelt Zufallsdaten, Stabilität 2013–19 gegen 2020–26), dann die REGEL0-Historie und F-1 Fassung 2 nur mit den Atlas-Kandidaten.

**Betrieb:** unverändert.

**Nachtrag 25.10.2026 (E-141, Prüfbericht):** **Berichtigt:** Die Fundquote 31 → 84 % hat ein Streuband von etwa ±9 Pp (Gegenprobe 40 → 77 %). Die Annahme „die REGEL0 feuert 2020–22“ ist durch E-136 widerlegt.

# E-135 · Indikator-Atlas: Geldausweitung ist keine Voraussetzung; kein Makrokanal läuft den BTC-Wenden voraus; Rezession ist die stärkste Größe (23.10.2026)

**23.10.2026** · Nutzer: *„ja V-1“*, mit seinen Gedanken: Geldausweitung als Voraussetzung? Rezession? Wie lange Ausweitung und Bullenmarkt? Die aktuelle Lage (Anleihen, Währungen, KI, Krisen) gesondert messen und recherchieren.

**Ergebnis** (`Messplan_Indikator_Atlas_23_10.md`, vorab ec7ce185; Selbsttest T1 bestanden; Gegenprobe 5/5):
- **T1:** einziger Kandidat **Fear & Greed** (Vorlauf 69 %/46 % und 50 %/31 %, Rang 0,97 in beiden Hälften; zum Teil aus dem Kurs berechnet). Die Makrokanäle K1–K9 und gesamt zeigen keinen Vorlauf. Nasdaq-Trend und Stablecoins laufen nach (Rang 0,00).
- **T2:** Geldausweitung ist für BTC **keine Voraussetzung** (Ränge 0,37–0,89). Der Zyklus 2022–25 (× 7,9) lief bei schrumpfenden Notenbank-Bilanzen. Ein Niveau-Unterschied bleibt bei der Netto-Liquidität (+37 % gegen +17 % über 90 T).
- **T3:**
  - Auch beim Nasdaq ist Geldausweitung keine Voraussetzung (reales M2: 82 % gegen 80 % Bullenmarkt-Monate).
  - Rezessionen kosteten den Nasdaq jedes Mal 24–68 %.
  - Die Zinskurve invertierte 2022–24 zum ersten Mal seit 1976 ohne folgende Rezession; Sahm 0,00.
- **T4:** Anleihen teilweise kritisch (10J 5,31 %, höchster Stand seit 2002), Währungen nur beim Yen und in Schwellenländern. KI-Investitionen teilweise (freier Cashflow −24 %, aber Gewinne +30 %). 2026 gibt es keine Geldflut; der Auslöser ist ein Ölschock. BTC löst sich 2026 vom Nasdaq (−26 % gegen +14 %).
  - *Nachtrag 16.12. (E-282, M §9.2, nachgerechnet nach R-R11):* Das gilt für das **Niveau über 12 Monate** (22.10.2025–22.10.2026: BTC −26,2 % gegen Nasdaq +14,4 %; im Kalenderjahr bis 23.10. nur −7,6 % gegen +11,7 %). Im **Wochentakt** lief BTC 2026 weiter mit dem Nasdaq: r +0,42, n 49, wie 2025. Die Lücke im Niveau stammt aus dem Kryptozyklus, nicht aus einem Wegfall des Gleichlaufs.

**Folge:** Kandidat vorhanden ⇒ zur Abstimmung: REGEL0-Historie 2020–23 (Download-Ja) und F-1 Fassung 2 mit Fear & Greed; dazu das Lagebild Gesamtmarkt als Fakt. **Betrieb:** unverändert.

**Nachtrag 25.10.2026 (E-141, Prüfbericht):** **Berichtigt:**
- (a) „Nasdaq und Stablecoins laufen nach“ ist falsch; die Nachlauf-Ränge 0,05/0,07 und 0,00/0,33 zeigen keinen Nachlauf.
- (b) Fear & Greed ist ein Grenzfall: erste Hälfte n = 13, Rang in der Gegenprobe 0,955.
- (c) „Geldausweitung ist keine Voraussetzung“ ist eine Beschreibung (Zyklus 2022–25 bei schrumpfenden Bilanzen), kein Messbefund; sie folgt nur aus dem Nicht-Verwerfen.

# E-136 · F-1 Fassung 2 abgebrochen: Die REGEL0 feuert 2020–22 nicht, und ihr Ergebnis 2024–26 hängt an der Länge der Datenreihen (24.10.2026)

**24.10.2026** · Nutzer: *„E1 A“* (vorgelegt: A abbrechen und Ursache messen · B formal zu Ende messen · C Plan nur 2023–26).

**Grundlage:** `Voranalyse_REGEL0_Historie_23_10.md` §6 (Plan 6623eab2), §6.1 (Auslegung 0516af21), §7. Historie 2019-06 bis Datenbeginn: Binance-Archiv, vollständig gegen REST abgeglichen.

**Befunde:**
- **Befund 1:** REGEL0 0.1 erzeugt 2020-07 bis 2022-12 **keinen** Einstieg.
  - 2022 liegt v-dach selbst im 99,9. Perzentil bei −0,43 %.
  - Die Treffer 2021 sind Datenlücken.
  - Kriterium (2) des Plans war damit nicht erfüllbar, deshalb blieb der Filter ungesehen.
- **Befund 2:** Mit der Vorgeschichte ab 2019 ergibt dieselbe Regel 2024–26 **−0,34 %** statt **+0,15 %** je Handel nach 0,48 %.
  - Nur 37,5 % der Einstiege sind gleich.
  - Die Verschiebung zeigt sich bei alten wie bei jungen Assets.
- **Gegenprobe 3/3** (`p80`).

**Entscheidung:**
- F-1 Fassung 2 ist **abgebrochen**; Fear & Greed bleibt Fakt (L6).
- **Betrieb unverändert:** REGEL0 als Vorwärtsprotokoll, mit dem Vorbehalt **„Ergebnis nicht robust gegen die Datenlänge“**. Er widerlegt die Regel nicht (R-R11), aber das Plus der Referenz hängt am Sammelbeginn je Symbol, also an der Grundgesamtheit.
- **Nächster Schritt:** Voranalyse Robustheit REGEL0. Je Baustein (Reife/Reihenbeginn, Normal, Schrumpfung, Trainingsmenge) einzeln messen, welcher den Unterschied macht.

# E-137 · Lagebild Gesamtmarkt L1–L6 als Fakt gebaut; Rezessionsampel rot nur bei Kurve UND Sahm (24.10.2026)

**24.10.2026** · Nutzer: *„E2 alle“* · *„E3 ja“* · *„E4 alle“*, mit der Frage, welche Indikatoren herangezogen wurden und warum sie fachlich die relevantesten sind (Antwort: `Voranalyse_Lagebild_Gesamtmarkt_23_10.md` §2 und §6).

**Gebaut** (§6):
- **Zeilen:** L1 Rezessionsampel, L2 Reifegrad (Nasdaq, BTC), L3 Geld, L4 Zinsen und Anleihen, L5 Öl, L6 Fear & Greed.
- **Technik:** als Erweiterung von O54 `makro_lage`, mit eigenem Fehlerpfad.
- **Orte:**
  - Statusseite (Makro-Karte);
  - eine Zeile in REGEL0-, B1-, B3-, B4- und Season-Ampel-Mails;
  - GUI *Markt (Krypto)*;
  - Diagnose;
  - Log.

**Prüfung:**
- Prüfstand `p81` 8/8, R-R11 zu p73;
- Statusseite im Browser gegen eine Kopie;
- Suite-Paket `Gesamtmarkt`.

**Ehrlich mitgeführt:** ROT kam 1982–2026 bei allen 5 Rezessionen, aber 1–3 Monate **nach** deren Beginn; dazu ein Fehlalarm 2024. Es bestätigt also, es warnt nicht vor.

**Kein Gate, kein Gewicht.** **NB:** K-GM-1 im nächsten Bündel.

**Nachtrag 24.10.2026:**
- Nutzer: *„ja HY-Aufschlag“*.
- L4 trägt den High-Yield-Aufschlag (FRED `BAMLH0A0HYM2`, nur ~3 Jahre verfügbar, deshalb nur Fakt).
- Prüfstand p81 8/8.

# E-138 · Voranalyse Robustheit REGEL0: Die Abhängigkeit sitzt im Querschnitt und an den Signaltagen; das Plus der Referenz war nie von null zu trennen (24.10.2026)

**24.10.2026** · Nutzer: *„Voranalyse Robustheit starten, prüfen gegenprüfen und doku“*. Grundlage: `Voranalyse_REGEL0_Robustheit_24_10.md`; `p82`, `p82b`, Gegenprobe `p82_gegenprobe` (zwei Aussagen berichtigt, alle drei tragend).

**Befunde:**
- **Datenbeginn:** Die Messbasis beginnt dort, wo die Terminmarktdaten beginnen (2021-12, jüngere Futures später). BTC, BNB, SOL, AVAX und XLM stehen erst ab 2023-09 drin, obwohl Binance sie seit 2019/20 führt. Das ist keine Wahl für die REGEL0.
- **Querschnitt:** Auch 23 Symbole mit streng gleicher Kursreihe haben nur 36 % gleiche Einstiege. Die Abhängigkeit kommt also aus Monatsmodell bzw. Schrumpfung:
  - Die Trainingsmenge ist Anfang 2024 lang um 45 % größer.
  - τ² ist in der Referenz in 32 von 33 Monaten 0.
- **Signaltage:** Rund 99 % der Differenz liegen an Tagen mit mehr als 20 Signalen. An ruhigen Tagen verlieren beide Fassungen (−2,0 % bzw. −0,5 % je Handel).
- **Rauschen:**
  - Das Plus der Referenz (+0,153 %) war nie von null zu trennen, Band [−0,23; +0,59].
  - Die Differenz ist je Handel deutlich, Band [−0,88; −0,17].
  - Je Tag gleich gewichtet sind es nur −0,15 % (t = −1,2).

**Folge:** Messplan R Fassung 1 zur Abstimmung (§5):
- R1 gemeinsamer Datenbeginn an sechs Startdaten;
- R2 Zerlegung in vier Bausteine, die alle zusammen die Referenz nachbilden müssen;
- Hauptgröße ist der Vorsprung gegen Zufallsstunden derselben Coins, je Handel und je Tag;
- Selbsttest vor dem ersten Blick.

**Betrieb unverändert.**

# E-139 · Messplan R: Die REGEL0 ist NICHT robust; ihr Vorsprung entsteht allein aus der Reife-Regel am Datenbeginn (24.10.2026)

**24.10.2026** · Nutzer: *„ja Messplan R festlegen, prüfen gegenprüfen und doku“*.

**Grundlage:** `Voranalyse_REGEL0_Robustheit_24_10.md` §5, §5.1 (vorab de529dc4), §6; `p83_robustheit_r.py`, Gegenprobe `p83_gegenprobe.py`.

**Selbsttest:** Der Rang gegen Zufallsstunden (p69) hat bei geballten Signalen 30 % Fehlalarm. Deshalb gilt der Tagesblock-Rang (Fehlalarm 1 %/0 %, Erkennung 81 %/97 %).

**Ergebnis:**
- **R1:** Kriterium (1) 0 von 6, Kriterium (2) 0 von 6 ⇒ **nicht robust**.
  - Z1 je Handel ist bei echtem Datenbeginn +0,12 bis +0,39 % (Rang 0,70–0,93).
  - Je Tag ist Z1 überall negativ, auch in der Referenz (−0,24 %).
- **R2:** **B1 Reife** allein bildet die Referenz zu 99,9 % nach; B2 bis B4 allein nicht.
- **Gegenprobe:** G1 und G3 bestanden. G2 kippt einen Teilrang an der Grenze, das Urteil bleibt.

**Folge:**
- Die REGEL0 0.1 hat **keinen belegten Vorsprung**.
- Ihr gemessenes Plus hängt an der Reife-Regel ab dem Beginn der Terminmarktdaten.
- **Betrieb unverändert bis zur Nutzerentscheidung über die weiteren Schritte.**

**Nachtrag 25.10.2026 (E-141, Prüfbericht):** **Geltungsbereich:** Das Urteil gilt für die Menge *bestand*; die unverzerrten Mengen sind nicht nachgerechnet. Der „Vorsprung der Referenz“ gilt nur je Handel (je Tag −0,24 %). Je Handel allein wäre Kriterium (2) 6 von 6; das 0 von 6 kommt aus der vorab festgelegten Je-Tag-Bedingung.

**Nachtrag 25.10.2026 (E-143, Abgleich mit dem Mess-Regelwerk):** Der Tagesblock-Rang in `p83` nutzte 7-Tage-Blöcke. Die Norm verlangt max(15 T, 3 × Horizont) = 15 Tage. Die Gegenprobe G2 mit 14-Tage-Blöcken gab dasselbe Urteil (nicht robust). Ein Teilrang lag an der Grenze (Start 2023-01 je Handel 0,932 → 0,956), das Gesamturteil hängt aber an der Je-Tag-Bedingung (Ränge ≤ 0,17). Das Urteil bleibt; die Abweichung ist vermerkt.
*(Datenbeginn künftig abgesichert: **E-258** — Bauregel mit Rückblick L, Deckungsprüfung, Invarianzprobe „Beginn wie Messbasis“ gegen „echter Handelsbeginn“; die Messplan-R-Einstiege ab 2019-06 bis 2021-12 sind byteweise gleich, ein Vergleich nur früher Beginne wäre blind gewesen.)*

# E-140 · REGEL0 im Betrieb vorerst unverändert; Richtung nach Gesamtbilanz R-3 (25.10.2026)

**25.10.2026** · Nutzer: *„also mit regel0 welche wir für hebel benötigen ist nicht geeignet und gemessen, hier bleibt nur vorerst alles so zu belassen. Frage 2 musst du mir genauer beschreiben - sehe hier eher eine kombination. R3 benötigen wir ohnehin“*.

**Vorgelegt war Frage 1:**
- A: weiterlaufen mit Fakt-Zeile „Vorsprung nicht belegt“;
- B: Signalmails abschalten;
- C: unverändert.

**Entschieden:** **C, vorerst unverändert.**
- Die REGEL0 ist als Hebel-Signalgeber gemessen und **nicht geeignet** (E-139).
- Die Mails laufen weiter wie bisher; der Befund steht im Regelwerksmanual und in der Spezifikation.

**Frage 2 (Richtung):** Der Nutzer sieht eher eine **Kombination** und braucht die genauere Beschreibung. **R-3 (Gesamtbilanz)** wird ohnehin gebraucht und kommt zuerst. Die Gliederung wird vorab abgestimmt.

# E-141 · Prüfbericht vor der Gesamtbilanz: Formal sauber, acht inhaltliche Stellen berichtigt, zwei frühere „trägt“ halten nicht (25.10.2026)

**25.10.2026** · Nutzer: *„… zuvor prüfe aber ob Fehler und wo Fehler passiert sind, wurden alle Prüfregeln eingehalten?“*. Grundlage: `Bilanz_Gesamt_25_10.md` Teil A. Drei unabhängige Prüfaufträge; jeder urteilsrelevante Hinweis ist an der Quelle nachgeprüft.

**Formal eingehalten:**
- Vorab-Commits vor jeder Ergebnisdatei;
- die Produktions-DB nie beschrieben;
- Nutzer-Ja vor jedem Bau und Download;
- Selbsttest vor dem ersten Blick seit 22.10.

**Inhaltlich berichtigt** (Nachträge an den Einträgen):
- E-36: B6 gegen 0 statt gegen den Versatz, 2 von 4 Mengen;
- E-130: „trägt“ → nicht entscheidbar;
- E-131/E-132: Nullwelt nicht tagestreu;
- E-134: Streuband;
- E-135: Nachlauf falsch, F&G Grenzfall, T2 nur beschreibend;
- E-139: Geltungsbereich *bestand*;
- E-127: Präzisierung.

**Neue stehende Regeln** (Bilanz A.6):
- Tagesblock-Rang bei Ballung;
- „trägt“ braucht das Band;
- Gegenprobe = zweiter Weg;
- Zwischenfassungen committen;
- Geltungsbereich im Urteilssatz.

# E-142 · Voranalyse Vorsprungs-Atlas: Der Auswahl-Vorsprung wirkt über Monate; im 24-h-Einstieg ist er zehnmal kleiner als messbar (25.10.2026)

**25.10.2026** · Nutzer:
- *„wir müssen den Vorsprung ausbauen und das ist unabhängig von den Kosten“*
- *„der Drift muss über die besseren assets und optimale Einstiege ausgeglichen werden“*
- *„ja Voranalyse Vorsprungs-Atlas starten, prüfen gegenprüfen und doku“*

**Grundlage:** `Voranalyse_Vorsprungs_Atlas_25_10.md`; `p85_atlas_voranalyse.py`, Gegenprobe `p85_gegenprobe.py` 3/3.

**Befunde:**
- **Hauptgröße** jeder weiteren Suche ist der Vorsprung gegen die Drift **ohne Kosten**; die Kosten kommen als spätere Prüfung.
- Die Auswahl (Watchlist-Ordnung) ist **belegt** (Spot §25.6, B4), aber **langsam**:
  - oberes Fünftel +12,1 Pp über 12 M ⇒ anteilig nur 0,03 Pp je 24 h;
  - messbar wären ab 0,29 Pp je Handel bzw. 0,77 Pp je Tag.
- Eine **additive** Kombination mit REGEL0-Einstiegen ist damit nicht nachweisbar, nur ein **Zusammenwirken**.
- Auch der beste Auswahl-Korb verlor gegen BTC (−7 % / −26 % in 12 M). Der Drift-Ausgleich ist eine Frage der **Monatsebene**.
- **Machbarkeit:**
  - R-R11 der Auswahl auf 19.610 Ankern gleich;
  - 95 % der Einstiege haben einen Wert (BTC/ETH/SOL nicht).
- **Eigener Fehler vor der Bewertung behoben:** Die Zufallseinteilung lief erst je Einstieg statt je Coin und Stichtag.

**Folge:** Messplan A Fassung 1 zur Abstimmung:
- A1 Zerlegung auf der Monatsebene (Auskunft);
- A2 Zusammenwirken Auswahl × Einstieg (ein Test, Referenz und Lauf A, Bestätigung 2023);
- Abbruchregel.

**Betrieb unverändert.**

# E-143 · Messplan A Teil A1: Die Auswahl schlägt ihre Gruppe (belastbar, 1 M); die Top 30 kommen BTC am nächsten; gegen BTC nichts belegt (25.10.2026)

**25.10.2026** · Nutzer:
- *„ja Messplan A festlegen, prüfen gegenprüfen und doku - immer alle Teilergebnisse mit mir Abstimmen …“*
- *„Vergleiche auch ob die top 100 Altcoins oder u.U. top 50 ggf. anders als der Gesamtmarkt gesehen werden kann.“*
- *„gehe auch vorher in unser mess Regelwerk damit wir hier keine Abweichungen haben“*

**Grundlage:** `Voranalyse_Vorsprungs_Atlas_25_10.md` §6 (vorab a5825547), §6.4 (ec3f83e4), §6.5, §7; `p86_a1_zerlegung.py`, Gegenprobe `p86_gegenprobe.py` 3/3.

**Mess-Regelwerk (§6.5):** vier Abweichungen vor der Bewertung behoben:
- Blocklänge nach `messnorm._block`;
- unter 20 Blöcken KEIN BEFUND;
- Urteilsstufen und Nullpunkt in A2;
- zirkuläre Blöcke.

Dazu ein Nachtrag zu E-139 (7- statt 15-Tage-Blöcke, Urteil bleibt).

**A1 (Auskunft):**
- **Belastbar** (1 M, 2019–2026): oberes Fünftel − Gruppe **Top 30 +3,5 Pp/M [+0,7; +7,5]**, Gesamt +1,5 [+0,3; +2,9]. Gegen BTC ist in keiner Gruppe etwas belegt.
- **Beschreibend ab 2024:** Je enger die Gruppe, desto kleiner der Drift (12 M gegen BTC: Gesamt −73, Top 100 −63, Top 50 −55, Top 30 −44 Pp).
  - Das obere Fünftel der Top 30 liegt nahe BTC (−11 Pp / 12 M, +2,4 Pp / M).
  - Kleinwerte ohne Auswahlwirkung (S +1,7).
  - Season-Ampel: in *kalt* verlieren Altcoins gegen BTC.
  - BTC-Volatilität seit 2023 etwa halb so hoch.

**Folge:**
- Abstimmung über A1, danach A2 (Auswahl × Einstieg) mit dem berichtigten Plan.
- Zusätzlich zu prüfen ist eine Fassung „Top 30, oberes Fünftel“ (Nutzer entscheidet).
- **Betrieb unverändert.**

# E-144 · Messplan A Teil A2: Auswahl × Einstieg trägt nicht bis 0,50 Pp; die Auswahl verbessert den Coin, nicht den Zeitpunkt (25.10.2026)

**25.10.2026** · Nutzer: *„… u.U. können wir dies auf Assetebene für das bestehende Portfolio nutzen und somit selektiv nur bestimmte Krypto Assets für Regel0 bzw. das System nutzen. warten wir auf die Ergebnisse“*.

**Grundlage:** `Voranalyse_Vorsprungs_Atlas_25_10.md` §6.3, §6.5, §6.6 (Fassung 1b, 85cb6098), §8; `p87_a2_auswahl_einstieg.py`, Gegenprobe `p87_gegenprobe.py` 3/3.

**Ablauf:**
- **Selbsttest Fassung 1 nicht bestanden:** Die Je-Tag-Rechnung verglich verschiedene Markttage (Nullpunkt +0,30 Pp, Fehlalarm 6 %, Erkennung 65 %).
- **Fassung 1b** rechnet je Tag als Tagesklammer und hat den Selbsttest bestanden (3 %/4 %, 99 %/83 %).

**Ergebnis:**
- D (oberes Fünftel − übrige, 24 h, ohne Kosten): Referenz +0,12/+0,03 Pp, Lauf A +0,07/+0,29 Pp; Ränge 0,53–0,89. Stufe **TRÄGT NICHT BIS 0,50 Pp**.
- 2023: KEIN BEFUND (10 Blöcke).
- Auskunft 30 T: +2,4/+2,9 Pp je Handel.

**Ursachen:**
1. Die Auswahl wirkt über Monate.
2. Der REGEL0-Zeitpunkt ist in guten Coins nicht besser.
3. 2023 ist zu klein; das war ein eigener Planungsfehler, die 20-Blöcke-Regel war nicht geprüft.

**Lösungsvorschläge zur Abstimmung:**
- **L-1 Auswahl als Asset-Filter auf Monatsebene** (Spot/Bestand, Top 30 bzw. oberes Fünftel), entspricht der Nutzeridee;
- L-2 REGEL0 nur auf gefilterte Coins (kein Vorteil belegt);
- L-3 nicht möglich.

**Betrieb unverändert.**

# E-145 · Voranalyse L-1/L-2: Kein Bestand im oberen Fünftel; Hebel nur für den Kern messbar; 2024–26 durchweg „kalt“ (25.10.2026)

**25.10.2026** · Nutzer: *„ja L-1 Voranalyse starten … auch L-2 wir brauchen auch für Hebel eine Lösung, diese kann nicht wie spot sein, auch auf mein bestehendes Portfolio prüfen und eine andere Haltedauer prüfen …“*

**Grundlage:** `Voranalyse_L1_L2_Asset_Filter_Hebel_25_10.md`; `p88_l1_l2_voranalyse.py`, Gegenprobe `p88_gegenprobe.py` 3/3.

**Befunde:**
- **Bestand:**
  - Von 31 Krypto-Werten liegen 10 in den Top 30, **keiner im oberen Fünftel**.
  - Vier liegen im unteren (SUI, TAO, KAIA, TURBO).
  - Elf liegen außerhalb der Binance-Messbasis; ihre Fünftel gibt es nur am NB.
- **L-1:**
  - Der Filterwechsel kostet 0,04–0,10 %/Monat.
  - Nach der Norm ist 30 T ab 2024 KEIN BEFUND, 7 T ab 2024 dagegen messbar.
  - Gegen BTC ist erst ab 2–3 Pp/Woche etwas erkennbar.
  - Unberührt sind die CMC-Wochen 2017–2019 (Top 200 mit eingestellten Coins).
- **L-2:**
  - Kosten 0,48/0,84/1,56/5,70 % für 24 h/72 h/7 T/30 T.
  - Messbar ist nur der Kern (276 Einstiege, MDE 0,62/1,94 Pp); die Top-30-Auswahl hat zu wenige Einstiege.
  - Die Season-Ampel stand 2024–26 zu 100 % auf „kalt“.

**Vorschläge zur Abstimmung:**
- Messplan L-1 (CMC-Holdout 2017–19, Brücke zuerst, 7 T Wochen-Stichtage, gegen die Gruppe und gegen BTC);
- Messplan L-2 RegelXY (REGEL0 nur Kern, 72/168 h, netto, Selbsttest);
- NB-Export der B4-Fünftel für die elf Werte außerhalb von Binance.

**Betrieb unverändert.**
*(**E-265** (16.12.): die grobe Auflösung nach diesem Muster ist Teil der Machbarkeitszeile; liegt sie bei ≥ 2 × der relevanten Größe, wird nicht gemessen.)*

# E-146 · L-1: Brücke CMC→Binance hält nicht (Datenlänge); L-2: Kern länger halten trägt 2024–26 nicht, 2023 stark positiv (25.10.2026)

**25.10.2026** · Nutzer:
- *„Messplan L1 und L2 zur Prüfung ok“*
- *„vorsicht - btc und eth und sol sollen auch regel0 und hebel nutzen können“* → festgelegt §8.0: Der Kern ist immer zugelassen.
- *„prüfe welche Regel für kern zählt“* → §8.4: Die Kern-Regel E-69 (Aufbau 70/20/10, K1/Rückkauf) ist **beschlossen, aber nicht gebaut**.

**Grundlage:** `Voranalyse_L1_L2_Asset_Filter_Hebel_25_10.md` §8 (vorab 43772659), §8.5 (Fassung 1b d33c1cee), §9; `p89`, `p89b`, `p90`, Gegenprobe `p90_gegenprobe` 3/3.

**L-1 Brücke:**
- Mittel 0,68 (Soll 0,8); oberes Fünftel zu 55 % gleich; ab 2024 0,80–0,84.
- Ursache: Alle drei Merkmale hängen am Beobachtungsbeginn der Quelle (Datenlänge).
- Keine Bestätigung. Lösungen L1-a (Brücke „gleiche Historie“) / L1-b (CoinMetrics-Langhistorie) / L1-c.

**L-2:**
- Selbsttest Fassung 1 sperrte (Auflösung bei 72/168 h, eigener Planungsfehler); Fassung 1b mit Auflösungskurve bestanden.
- 2024–26: **TRÄGT NICHT BIS 1,0 / 2,0 / 2,0 Pp**; netto 72/168 h negativ, gepaart −0,3 bis −0,6 Pp gegen 24 h.
- 2023 (Aufwärtsjahr): +1,5 % / +4,0 % je Handel, KEIN BEFUND (zu wenige Blöcke).
- Das Vorzeichen hängt am Regime.
- Lösung L2-a: Regime-Hebel auf dem Kern, geprüft auf langer Historie 2019–2026.

Die **Diagnose** bekommt `spot_b4_fuenftel` (K-B4-D1).

**Betrieb unverändert.**

**Nachtrag 25.10.2026 zu E-146 (Nutzer: *„Bewertung soll vorerst neutral erfolgen … Gebühren nachgelagert“*):**
- L-2 hatte netto nach Kosten als Hauptgröße. Das war ein **eigener Fehler** gegen Regel 2.
- Neutral bewertet (Voranalyse L1/L2 §9.3) ist der Vorsprung auf dem Kern bei keiner Haltedauer belegt (TRÄGT NICHT BIS 1,0 / 2,0 / 2,0 Pp).
- Längeres Halten hebt den Ertrag vor Kosten nur in Aufwärtsphasen (Drift, kein Vorsprung).
- Künftig sind Kosten ein nachgelagerter Schritt.

# E-147 · L1-a hält nicht (Binance- und CMC-Wert sind zwei Fassungen); L2-a messbar nur für R1 und nahe an E-126; Kern-Regel baubar aus bestehendem Schema (25.10.2026)

**25.10.2026** · Nutzer: *„ja L1-a, L2-a und Kern-Regel Voranalyse starten - was ist mit den andern Werten also den aussichtsreichsten TOP Werten, diese wollen wir auch hebeln bzw. wenn die Strategie für Kern funktionieren sollte wäre dies auch eine Variante für andere Hebelpositionen oder?“*

**L1-a** (vorab 2d0c00cc, Voranalyse L1/L2 §9.4/§9.5, `p89c`, `p89d`):
- Brücke Fassung 2 (≥ 730 T in beiden Quellen): 0,705 (Soll 0,8), oberes Fünftel 51 % ⇒ **hält nicht**.
- Ursache: F8 ist bei Binance das Alter seit der Listung, bei CMC seit dem ersten Top-200-Erscheinen; F2 hängt an Wochen- gegen Tageskursen und an der Listung. F1 stimmt ab 2022 (0,84–0,91).
- Vorschlag **L1-c**: CMC als eigene Messbasis, zuerst A1 auf CMC 2019–26 reproduzieren.

**L2-a** (`Voranalyse_L2a_Regime_Hebel_Kern_25_10.md`, `p91`):
- Auf der langen Historie (ab 2015) reicht die Auflösung (Orakel Rang 1,000); auf 2024–26 allein nicht (E-133).
- Fehlalarm sauber nur für **R1** BTC > 200-T-Schnitt (2 / 6 / 5 %); R2 grenzwertig, R3 3 Strecken, R4 Fehlalarm 10 %.
- ⚠️ R1 ist nahe an **E-126 M-A** (trägt nicht). Messplan-Vorschlag mit Schritt 0 = Reproduktion von E-126.
- **Top-Werte hebeln:** als **Stufe 2**, nur wenn Stufe 1 trägt (Top 30 und Top 30 im oberen Fünftel, gegen den Kern im selben Regime).

**Kern-Regel** (`Voranalyse_Kern_Regel_Bau_25_10.md`):
- Baubar aus dem bestehenden Schema: `api/onchain` (CoinMetrics), Job `externe_reihen`, `k3_gewichten.klima`.
- Heute q = 0,38 (Desktop-Stand 04.10.); K1 seit 2021 nicht scharf.
- Offene Nutzerfragen K-1 bis K-4 (Monatsrate, Tag, Altbestand, Kern aus der alten Spot-Kette); Bauumfang B-1 bis B-3.

**Betrieb unverändert.**

# E-148 · Kern-Regel nur K-4 (Kern aus der alten Spot-Kette); L1-c und L2-a vorab festgelegt (26.10.2026)

**26.10.2026** · Nutzer: *„bin noch nicht bei 70/20/10 verhältnis - aktuell einmal pro monat einen kleinen betrag pro asset, (b) nur K-4, weiter mit L1-c und L2-a“*

- **Kern-Regel:** Variante (b). Die Regel wäre ein Sparplan, den der Nutzer schon selbst führt (monatlich je Asset ein kleiner Betrag, noch nicht 70/20/10). **Nicht gebaut:** Raten-Mail, Ausgleich über die Raten, Klima-Ampel/K1 im Betrieb (B-1/B-2 entfallen). **Gebaut wird nur K-4:** BTC/ETH/SOL aus der alten Spot-Kette nehmen — zuerst die Liste, was dabei wegfällt (Rücksprache vor dem Entfernen). REGEL0 und Hebel bleiben für den Kern unberührt (§8.0).
- **L1-c:** Messplan vorab (Voranalyse L1/L2 §9.6). Vorab-Befund: 1 M auf 2017–19 hätte nur ~10 Blöcke (KEIN BEFUND per Regel) → Bestätigung auf 7 T wie §8.1; Schritt 0 = A1 auf CMC nachrechnen.
- **L2-a:** Messplan vorab (Voranalyse L2-a §7), Schritt 0 = E-126 auf dem Prüfstand nachrechnen.

**Betrieb unverändert.**

*(Streichung des K1-Verkaufshinweises aufgehoben durch E-232: Mail mit Vorbehalt + Statusseite; Sparplan geändert durch E-227; Geltung je Asset E-237: K1 BTC, K2 ETH/SOL.)*

*(Nutzer 08.12. zu den Sparplänen: *„… die Sparpläne aktuell sind 3 gleiche Beträge das soll so nicht sein …“* — Lesart: auch die Sparplan-Höhen sollen künftig dem Verhältnis BTC > ETH > SOL folgen; die Höhe setzt der Nutzer selbst, E-239.)*

# E-149 · Teilergebnisse 26.10.: L2-a Schritt 0 Halt geklärt (E-126 reproduziert, eigene Größe unscharf); L1-c Schritt 0 nicht reproduziert (A1-Top-30 nicht robust); K-4 ist Absicherung (26.10.2026)

**Grundlage:** vorab 65c5a2a9 · `p93`, `p93b`, `p92`, `p92b` · Bestandsaufnahme K-4 (Voranalyse Kern-Regel §7).

**L2-a:**
- Schritt 0 ergab „TRÄGT“ (Rang 0,961) ⇒ Halt nach Plan, Stufe 1 nicht angesehen.
- Klärung: E-126 reproduziert (draußen +0,9 % EUR, Rang 0,86). Mein Schritt 0 maß eine andere Größe (an gegen alle; in vier Fassungen positiv, Rang 0,91–0,96, nur USD-B über der Schwelle). Eigener Planungsfehler.
- Lösung zur Abstimmung: Schritt 0 Fassung 1b auf E-126s Größen (erfüllt), dann Stufe 1.

**L1-c:**
- Top 30 auf CMC +2,3 Pp [−0,3; +5,2] gegen A1 +3,5 [+0,7; +7,5] ⇒ nicht reproduziert, keine Bestätigung.
- Ursache, erster Schritt: Es liegt nicht am Wert (Binance-Fünftel auf CMC-Erträgen −0,0 Pp), sondern an Gruppe, Ertrag oder Coin-Menge.
- ⚠️ Der Top-30-Vorsprung aus E-143 ist damit **nicht robust** gegen die Abgrenzung.

**K-4:** Spot erzeugt heute keine Kern-Kaufvorschläge (Kette angehalten, B1/B3/B4 ohne Kern). K-4 = Absicherung. Fallstrick: Fällt `regel0_betrieb.yaml` aus, läuft die Kette wieder. Vorschlag: zentrale Konstante + Ausschluss nur in den Spot-Zellen.

**Betrieb unverändert.**

# E-150 · Nutzer 1a, 2a, 3a: L2-a Schritt 0 Fassung 1b + Stufe 1; L1-c Ursache zu Ende messen; K-4 bauen (26.10.2026)

**26.10.2026** · Nutzer: *„1a, 2a, 3a - prüfen gegenprüfen und doku“*
- **1a:** Schritt 0 Fassung 1b vorab (Voranalyse L2-a §9), danach Stufe 1 nach §7.
- **2a:** Ursachenmessung V0–V4 vorab (Voranalyse L1/L2 §9.8).
- **3a:** K-4 bauen: zentrale Konstante KERN, Ausschluss nur in den Spot-Zellen der Rollen-Kette, Bestandszeilen bleiben, REGEL0/Hebel unberührt, Suite-Prüfung, NB-Kontrolle im nächsten Bündel.

# E-151 · L2-a nicht entscheidbar (Selbsttest: zu wenige Regimewechsel); L1-c-Ursache: Vorgriff im Marktwert-Rang, A1-Top-30 ohne ihn NICHT TRENNBAR; Berichtigung E-149 (26.10.2026)

**L2-a** (Voranalyse L2-a §10):
- Schritt 0 Fassung 1b reproduziert (+0,87 % gegen +0,9 %).
- Selbsttest nicht bestanden: Fehlalarm BTC 6 %, ETH 9 %; Auflösung erst bei +3 Pp je Woche, die plausible Größe liegt bei ~0,65 Pp.
- Echtes Ergebnis nicht angesehen. Ursache: 72 Regimewechsel in 12 Jahren.
- Vorschlag (a): festhalten, Hebel bleibt bei REGEL0, R1 nur als Fakt.

**L1-c** (Voranalyse L1/L2 §9.9, `p92c`):
- Ursache ist die **Gruppe**, nicht Coin-Menge oder Ertrag.
- Unser Marktwert-Rang nimmt vor dem 21.09.2025 die **heutige** Umlaufmenge: ENA 2024-06 12,2 statt 1,4 Mrd, Rang 9 statt 61.
- Mit zeitrichtigem CMC-Rang: A1-Top-30 +1,9 Pp [−1,7; +6,5] ⇒ **nicht trennbar**.
- Lösung: CMC-Rang in den Messungen.

**Berichtigung E-149:** Die Aussage *„Es liegt nicht am Wert, selbst die Binance-Auswahl zeigt −0,0“* beruhte auf einem eigenen Zeitversatz: Der CMC-Ertrag begann bis zu 6 T **vor** dem Stichtag. Richtig ausgerichtet bleibt A1 auf CMC-Erträgen erhalten (+3,6).

**Betrieb unverändert** (dort ist die Umlaufmenge aktuell).

# E-152 · K-4 gebaut: keine Spot-Kauffrage der alten Kette für BTC/ETH/SOL, Hebel und REGEL0 unberührt (26.10.2026)

**26.10.2026** · Nutzer: *„3a - prüfen gegenprüfen und doku“*
- **Gebaut:** `agent/kernwerte.py` (eine Liste); `assetklassen.zellen()` sperrt die Spot-Zellen des Kerns mit Grund; `rollen_lauf.paare_aus_zellen()`: kein Rückfall auf `strategie_fuer` für den Kern, der Kern-Einstieg ist immer taktisch.
- **Unberührt:** `asset_hebel_settings`, REGEL0, Watchlist-Einträge, Anzeige von Bestand und G/V.
- **Prüfung:** Suite-Paket `Kernwerte` 10/10 mit Mutationsprobe. Sie fand eine zu schwache Prüfung, die ersetzt wurde.
- **Betrieb:** Die Kette ist angehalten, sichtbar ändert sich nichts. NB-Kontrolle K-K4-1 nach dem nächsten Pull (gebündelt).

# E-153 · L2-a festgehalten; zeitrichtiger Marktwert-Rang in den Messungen und A1 neu VORAB (26.10.2026)

**26.10.2026** · Nutzer: *„1 ja, 2 ja - prüfen gegenprüfen und doku“*
- **L2-a festgehalten:** Der Hebel bleibt bei REGEL0 (E-36/E-140). Die Marktphase BTC über/unter dem 200-T-Schnitt ist Fakt im Lagebild, kein Auslöser. Mit unseren Daten nicht entscheidbar, weil es nur 72 Regimewechsel in 12 Jahren gibt (E-151). Kein weiterer Trendfilter.
- **Zeitrichtiger Rang:** Bau und Messplan A1 neu vorab (Voranalyse Vorsprungs-Atlas §9). `mk_messung.RANG_QUELLE` hat die Vorgabe `"cmc"`, `"eigen"` dient nur dem Nachrechnen.

**Betrieb unverändert.**

# E-154 · Zeitrichtiger Marktwert-Rang gebaut; A1 neu: Der Top-30-Vorsprung war der Datenvorgriff, die Auswahl ist auf 1 Monat nirgends belastbar (26.10.2026)

**Grundlage:** vorab 04d010cd · `mk_messung.RANG_QUELLE` (Vorgabe `"cmc"`) · `p94`, Gegenprobe `p86_gegenprobe` mit beiden Rängen.

**Bau:**
- B1 bitgleich (alter Rang rechnet A1 nach).
- B2 Rangkorrelation zu CMC 0,997 (bisher 0,899).
- B3 ENA/TIA/WLD berichtigt.
- B4: 8,2 % der Anker in anderer Klasse, 2021 17 %.

**A1 neu, 1 M:** Top 30 **+1,4 Pp [−1,1; +4,3]** (war +3,5 [+0,7; +7,5]) ⇒ **nicht trennbar**. Gesamt +1,2 [+0,0; +2,3], Gegenprobe [−0,1; +2,4] ⇒ nicht belastbar. Alle Gruppen positiv, keine trennbar.

**Ersetzt E-143** (R-R11 erfüllt: Reproduktion bitgleich plus genau ein getauschter Bestandteil).

**Bleibt:** Die B4-Ordnung des Fortbestands auf 12 M (Fünftel E3 −19,4 bis +11,4).

**Nachtrag zu E-142, E-144, E-145:** Sie rechneten mit dem alten Rang (Vorgriff). Ihre Urteile „nicht trennbar / trägt nicht“ sind davon nicht nach oben verzerrt. Sie gelten mit Vorbehalt und werden nur auf Wunsch neu gerechnet.

**Betrieb unverändert.** `spot_abbau` rechnet zeitrichtig mit der CoinGecko-Historie ab 21.09.2025.

# E-155 · NB-Bündel vorbereitet; Voranalyse (b): Mit freien Daten ist die Suche nach einem Einstiegsvorsprung erschöpft (26.10.2026)

**26.10.2026** · Nutzer: *„c - prüfen gegenprüfen und doku“*

**(a) NB-Bündel:**
- 64 Commits seit dem letzten bekannten NB-Stand (Diagnose 19.10., `d3b45f94`).
- Betriebscode ändern nur das Lagebild Gesamtmarkt mit HY (E-137) und K-4 (E-152).
- `requirements.txt`, `config.yaml` und `regel0_betrieb.yaml` sind unverändert.
- Alle geänderten Betriebsmodule laden am Desktop fehlerfrei.
- Kontrollen nach Pull und Neustart: K-GM-1, K-B4-D1, K-K4-1, K-SP-6 (dazu K-O21-2, falls eine REGEL0-Signalmail kommt).

**(b) Voranalyse** (`Voranalyse_Vorsprung_Restquellen_26_10.md`):
- Alle freien Quellen der Inventare (Spot §27.2/§45, Schritt7 §23.22/§23.71/§23.72) sind gemessen.
- Neu geprüft: DefiLlama-Freigaben jetzt **kostenpflichtig (402)**; Wikipedia nur 50 Coins mit Artikel, Reihen durch Umbenennungen gekappt (bestätigt U8).
- ⇒ Kein unerschlossener freier Kandidat. Weitere Einstiegsmessungen wären Mehrfachtesten.
- **Vorschlag (a):** Suche abschließen und das Fakten- und Führungssystem weiterentwickeln. Alternativen: (b) CryptoCompare mit kostenfreiem Schlüssel; (c) Projektregel *nur kostenfrei* (Nutzerentscheidung, nicht empfohlen).

**Betrieb unverändert.**

# E-156 · Suche nach einem Einstiegsvorsprung abgeschlossen; Weiterentwicklung des Fakten- und Führungssystems, Vorschlag W-1 (26.10.2026)

**26.10.2026** · Nutzer: *„a - prüfen gegenprüfen und doku“*
- **Abgeschlossen:** die Suche nach einem Einstiegsvorsprung mit freien Daten (E-155). Neue Einstiegsmessungen nur bei **neuer Information** (neue freie Quelle oder Änderung der Projektregel durch den Nutzer).
- **Weiterentwickelt wird, was trägt:** Führung (B1/B3/B4, H15), Ordnung des Fortbestands, Lage als Fakt (`Voranalyse_Weiterentwicklung_Fuehrung_26_10.md`).
- **Im Code gefundene Lücken:** Die Diagnose führt den REGEL0-Reihenbeginn `st0` nicht, obwohl das Plus nach E-139 daran hängt (Prüfbericht A.4). Die REGEL0-Mail trägt keinen Vorbehalt „nicht robust“.
- **Vorschlag W-1:** F-1 (Diagnose `regel0_reihenbeginn`, Abgleich NB gegen Desktop) und F-2 (Fakt-Zeile in der REGEL0-Mail), in einem Bündel nach dem morgigen Export. Danach W-2 Doku-Lücken, W-3 Stilllegung der alten Kette (eigene Voranalyse).
- **Plan bereinigt:** O1/O2 erledigt; O27(2) entfällt (E-148); O31/O46 beantwortet (E-155).
- **NB-Export:** morgen nach 07:45 (nach `externe_reihen` 06:35 und Season-Ampel 07:30).

**Betrieb unverändert.**
*(Nach **E-257**: zeigt die Formenprobe eine Form als still blind, bekommt ein früheres „trägt nicht“ nur einen Vermerk zum Geltungsbereich — nur bei gleichem Rechenweg, gleicher Zielgröße, gleichem Messfenster; neu gemessen wird nur mit eigenem Nutzer-Ja, wie bei Tor 1 (E-179), nach Reproduktion, verblindet auf Daten vor dem 01.12.)*
*(**E-264** (15.12.): K reiht die neuen Kandidaten nach Ziel-Lücken, Vorrang für neue Information; die Regel hier (Einstiegsmessungen nur bei neuer Information) gilt vor jeder Reihung, auch für Kombinationen.)*

# E-157 · Ansatz 1 (REGEL0-Reife) beantwortet; Ansatz 2 (Größe nach Schwankung) Messplan V-1 zur Abstimmung; Recherche-Ergänzung: Elliott-Wellen und Chart+Makro tragen nicht, neu nur ETF-Flüsse (26.10.2026)

**26.10.2026** · Nutzer: *„beides - prüfen gegenprüfen und doku danach prüfe noch einmal auf recherchebasis …: Eliot Wellen Methode, Kombinationen chart und Makro, sonstiges“*

**Ansatz 1** (`Voranalyse_REGEL0_Reife_Vola_26_10.md` §1):
- Das eigene Normal rechnet schon rollend über ein Jahr. Der Datenbeginn wirkt nur über die Reife, also darüber, wer mitmacht.
- **Lauf A ist die datenbeginn-unabhängige Fassung**, ohne Vorsprung (E-139/E-146).
- Die Spur „Ballungstage“ hat 172–192 Tage, aber nur **27–28 getrennte Episoden** ⇒ Marktphasenfrage, nicht entscheidbar.
- **Beantwortet, keine Messung.**

**Ansatz 2** (§2): Der Hebel kommt aus der ATR, der **Positionswert ist fest 1.500 €**; das Euro-Risiko je Handel steigt mit der Schwankung. **Messplan V-1** (Positionswert ∝ 1/ATR gegen fest; Nullwelt Größen je Tag vertauscht; ~45 Blöcke) liegt **zur Abstimmung** vor. Erwartung: Bremse, keine Mehrrendite. Kern-Spot nicht (Sparplan).

**Recherche-Ergänzung** (`Recherche_Ergaenzung_26_10.md`, Abgleich mit R-A/E-129):
- Elliott-Wellen: kein objektiver Test außerhalb der Stichprobe; kodiert = Swing-Merkmal (gemessen) ⇒ nein.
- Chart+Makro als Bedingung: keine Studie; Hudson/Urquhart (selbst nachgelesen) finden für Bitcoin außerhalb der Stichprobe keine Vorhersagekraft ⇒ nein.
- Kalender, Intraday, Sessions: Regel 1 und verschwunden ⇒ nein.
- Token-Unlocks: Daten kostenpflichtig (DefiLlama 402) ⇒ nein nach Projektregel.
- **Neu und frei:** ETF-Flüsse mit Verzögerung (Farside erreichbar, ab 2024) ⇒ Stufe-0-Machbarkeit vorgeschlagen. DVOL (Deribit, frei) nur als V-1-Variante.

**Betrieb unverändert.**
*(Nach **E-258**: die Bauregel (Reife ab echtem Handelsbeginn) ergibt auf REGEL0 Lauf A — ohne Vorsprung (Lesart; Menge bestand, E-141).)*

# E-158 · V-1 Größe nach ATR: Bremse in der Richtung überall, nach Plan NICHT TRENNBAR; ETF-Flüsse nicht messbar (Fehlalarm 6 %); DVOL über V-1 hinaus vorgeschlagen (26.10.2026)

**26.10.2026** · Nutzer: *„1 ja, 2 ja, 3 ja“* · Nachtrag: *„meine Anmerkung … betrifft eigentlich die Implizite Volatilität … u.U. kann der Indikator auch für andere Assets oder Strategien genutzt werden und bringen einen Vorteil“*

**V-1** (vorab 857c9b9e; Fassungen 1b/1c vor dem ersten Blick, Ursachen gemessen):
- Fassung 1 Pflanzung je Handel (wegdiversifiziert); 1b Kriterium Mittel ÷ Schwankung hängt am Zufallsmittel; **1c bestanden**.
- **Ergebnis:**
  - Referenz: Schwankung −6 % (Rang 1,000), Rückgang −4 % (0,55).
  - Lauf A: Rückgang −16 % (Rang 0,991), Schwankung −3 % (0,91).
  - Mittel je Tag gleich.
- ⇒ **NICHT TRENNBAR**, der feste Positionswert bleibt. Die Richtung ist durchgehend eine Bremse ohne Ertragsverlust.

**ETF-Flüsse Stufe 0** (vorab c2ac58d5, Fassung 1b): Fehlalarm 6 % bei 400 Ziehungen ⇒ **nicht messbar**. Vorschlag: nur Fakt im Lagebild; Fassung 2 mit geeichter Schwelle nur auf Wunsch.

**DVOL (Nutzerhinweis):** Die implizite Volatilität ist ein Angstmaß des Optionsmarkts und kann über V-1 hinaus tragen. Sie ist verwandt mit Fear & Greed, dem einzigen Atlas-Kandidaten (E-135), dessen Messung mit F-1 F2 abbrach (E-136). Vorschlag: Stufe-0-Machbarkeit DVOL und Varianzprämie (DVOL − gemessene Schwankung) als Lage für BTC/ETH **und** als Umfeld für die REGEL0-Einstiege aller Assets, zusammen mit Fear & Greed. Download der DVOL-Historie (Deribit, frei, wenige Abfragen) braucht ein Ja.

**Betrieb unverändert.**

# E-159 · W-1 gebaut: Vorbehalt „nicht robust“ in jeder REGEL0-Mail, Reihenbeginn je Asset in der Diagnose; Teil des morgigen Pulls (26.10.2026)

**26.10.2026** · Nutzer: *„3 ja“* (die Anmerkung dazu betraf DVOL, siehe E-158).
- **Gebaut:**
  - `regel0_mail.VORBEHALT` als Zeile **Beleg** im Block EINSCHÄTZUNG;
  - Diagnose `regel0_reihenbeginn`;
  - Abgleichswerkzeug `p97` (Desktop: 635 Assets, 437 mit Beginn ab 2023-09).
- **Prüfung:** Paket `W1Reihenbeginn` 6/6 mit Mutationsprobe und Wegwerf-Ordner; keine neuen roten Prüfungen in den REGEL0- und Mail-Paketen.
- **NB:** K-R0-ST0 (Abgleich `p97 --nb`) und K-W1-MAIL. **Gebündelt in den morgigen Pull** (eine Diagnose für alle offenen Kontrollen).
- **Fakt:** BTC/SOL/BNB/AVAX/XLM sind im Betrieb seit 2024-09 reif. Der Betrieb rechnet für sie wie Lauf A (ohne belegten Vorsprung).

# E-160 · DVOL Stufe 0: Angstmaße (DVOL, Angstprämie, Fear & Greed) mit unseren Daten nicht auflösbar — zu wenige unabhängige Angstphasen (26.10.2026)

**26.10.2026** · Nutzer: *„ja DVOL Stufe 0 starten - prüfen gegenprüfen und doku“*

**Grundlage:** `Voranalyse_DVOL_Angstmass_26_10.md` (vorab d3ef63b1, Fassung 1b c853f59e); `p98`; DVOL BTC/ETH 2021-03-24 bis 2026-10-26 (Deribit, frei, 2.041 Tage je Wert, Gegenprobe 5/5).

**Fassung 1:** D1/D2 im wachsenden Fenster waren falsch definiert (eigener Fehler): Die DVOL ist strukturell gefallen (89 → 40), deshalb waren sie nur an 1–3 % der Tage an, 2024–26 an 0 %. **Fassung 1b** mit rollendem 365-T-Fenster, vor jedem Ergebnis.

**Ergebnis 1b:**
- Teil A (BTC/ETH, 7 T): kein Zustand mit Auflösung ≤ 2 Pp; Fear & Greed erst ab 3 Pp.
- Teil B (Umfeld aller REGEL0-Einstiege): selbst +1 Pp je Tag nur zu 27–52 % gefunden.
- Fehlalarm meist im Soll.
- ⇒ **nicht messbar**.

**Ursache:** zu wenige unabhängige Angstphasen (16–44 Strecken in 2024–26). Das ist dieselbe Grenze wie bei L2-a, Ballungstagen und ETF-Flüssen.

**Folge:** DVOL, Angstprämie und Fear & Greed nur als Fakt im Lagebild (DVOL-Zeile auf Wunsch). **Betrieb unverändert.**

# E-161 · Lagebild L7 „Erwartete Schwankung (DVOL)“ gebaut, als Information, kein Signal (27.10.2026)

**27.10.2026** · Nutzer: *„ok DVOL-Zeile ins Lagebild wenn sinnvoll so das ich etwas damit anfange als information“*
- **L7:**
  - die erwartete Bewegung je Tag und je 30 T (1 σ aus der DVOL);
  - der Jahresvergleich (Perzentil im rollenden Jahr);
  - die Angstprämie gegen die gemessene Schwankung;
  - ETH-DVOL;
  - Einordnung „Fakt, keine Regel (E-160)“ samt Hinweis zur Einordnung von Stop und Liquidation.
- Eigener Fehlerpfad (Deribit weg ⇒ „nicht verfügbar“). L6 auf E-160 nachgezogen.
- ⚠️ Beim Bau gefunden und vor dem Commit behoben: Der DVOL-Fehlerpfad schrieb den FRED-Schlüssel ungefiltert ins Log (nur lokale Testausgabe). Jetzt maskiert; p81 G5 prüft das Log.
- p81 9/9, Suite Gesamtmarkt/Geheimnisse/Schlüsselwache grün. NB K-DVOL-1.

**Betrieb:** neue Zeile im Lagebild, sonst unverändert.

# E-162 · W-2 Doku-Lücken geschlossen: Register E-139 bis E-160, Standblatt, Übergabe, Regelwerk Hebel, §23.76, bekannte rote Prüfungen; doppelter Punkt in den Spot-Mails behoben (27.10.2026)

**27.10.2026** · Nutzer: *„ja W-2 und W-3 Voranalyse starten, prüfen gegenprüfen und doku“*
- **Register:** 11 Befunde nachgetragen; E-143 als *abgelöst durch E-154* geführt; E-144 mit dem Vorbehalt Rang-Vorgriff.
- **Weitere Doku:** Standblatt `hebel_neubau.py`, Übergabe, Regelwerk Hebel, Schritt7 §23.76 und die Liste der bekannten roten Prüfungen im Arbeitsstand.
- **Betrieb (kosmetisch):** In B1/B3/B4/C1 kein doppelter Punkt mehr nach „Stand TT.MM.“. p81 G6 prüft es mit Mutationsprobe; NB K-W2-PUNKT.
- Suite: Register 15/15, Hebelneubau 51/51, SpotMitnahme/SpotUpbit/SpotAbbau/SeasonAmpel/Gesamtmarkt/Mailstraffung grün; p81 9/9.

# E-163 · Voranalyse W-3: Die alte Spot-Kette ist nur angehalten — ein Dateifehler schaltet sie wieder ein UND die Hebelführung ab; Vorschlag S-1 harte Sperre (27.10.2026)

**27.10.2026** · Nutzer: *„ja W-2 und W-3 Voranalyse starten, prüfen gegenprüfen und doku“* · `Voranalyse_W3_Stilllegung_alte_Kette_27_10.md`
- **Befund:**
  - Ist `regel0_betrieb.yaml` unlesbar, läuft die Rollen-Kette scharf wieder an (Vorgabe False) und A6 fällt weg.
  - Zugleich fällt **H15** aus, weil `lade()` ohne Rückfall aufgerufen wird.
  - Fehlt `rollen_kette.aktiv_fuer`, läuft der noch ältere Weg (Allocator, Batch, GUI-Knöpfe).
  - Der Wächter der Terminmarkt-Frische (für REGEL0) steht im Zweig der alten Kette.
- **Heute:** Die Kette steht; die 07:15-Mail führt nichts mehr; die Ausstiegsverfolgung der Alt-Signale läuft aus (offen 50, ~3–4 T).
- **Vorschlag S-1:** harte Sperre per Code-Konstante, unabhängig von yaml und `aktiv_fuer`; H15 robust gegen yaml-Fehler; Wächter vor jeder Verzweigung; Statusseite/GUI „stillgelegt“. Nichts Laufendes fällt weg, umkehrbar. Danach S-2 Jobs abmelden; S-3 Code entfernen nicht empfohlen.
- ~~Offen: H15-Plan für REGEL0-Positionen~~ **zurückgezogen 27.10.:** Die REGEL0 hat keinen Stop und kein Ziel; ihre 24-h-Regel führt H15 schon über `haltedauer_text` (E3). Es fehlt nichts.

**Betrieb unverändert.**

# E-164 · W-3 S-1 gebaut: alte Spot-Kette FEST stillgelegt (unabhängig von yaml und aktiv_fuer), H15 robust, Terminmarkt-Wächter vorgezogen (27.10.2026)

**27.10.2026** · Nutzer: *„ja S-1 bauen - prüfen gegenprüfen und doku“*
- **Gebaut:**
  - `rollen_job.ALTE_KETTE_STILLGELEGT = True` (umkehrbar) sperrt Umlauf, Allocator, Multi-Asset-Batch und die Knöpfe der alten Pipelines;
  - der Terminmarkt-Wächter läuft vor jeder Verzweigung;
  - H15 läuft bei unlesbarer yaml mit den Code-Vorgaben;
  - die Statusseite zeigt die Stilllegung als erste Schalter-Zeile.
- **Prüfung:**
  - `pruefe_w3_s1.py` 8/8 am Seiteneffekt, einschließlich der Umkehrbarkeit.
  - R-4, die Sofortliste und GuiKette sind auf „bei aufgehobener Sperre“ nachgezogen.
  - Neues Paket W3Stilllegung.
  - Regel0Betrieb/GuiKette ohne neuen roten Fall.
- **Fällt weg:** nichts, was heute läuft.
- **NB:** K-W3-S1.
- **Danach (S-2):** die alten Jobs einzeln abmelden, wenn die Messung der Alt-Signale fertig ist.

# E-165 · Konzept „Lagegerechte Handlung“: Signale bleiben als Auslöser, Schichten verschieben die Handlung, gemessen im gepaarten Handlungsvergleich (27.10.2026)

**27.10.2026** · Nutzer: *„ich will die SIGNALE nicht verwerfen, sondern diese sollen über mehrere Schichten anders gelagert sein … die Handlung aufgrund der passenden Gegebenheiten, das musst du primär als Ziel sehen – prüfen gegenprüfen und doku“*

**Konzept:** `Konzept_Lagegerechte_Handlung_27_10.md`.
- **Ziel:** Zu jedem Auslöser die Handlung, die zu den Gegebenheiten passt, mit Begründung je Schicht.
- **Ausgangslage** nach Ob/Welches/Wann/Wie: Die Richtung ist kaum vorhersagbar (2.599, E-133, E-139), das Risiko schon (2.681, ATR → Liquidationsgefahr). Daher bestimmen die Gegebenheiten vor allem das *Wie*.
- **Sieben Schichten:** Umfeld, Markt, Klasse, Asset, Auslöser, Ausführung, Rückkopplung. Sie sind Gewichte, keine Sperren. Nur **gemessene** Schichten verschieben die Handlung, die übrigen stehen als Fakt daneben.
- **Handlungskatalog** H0–H4 und **Leiter**, als Hypothesen vorab fachlich festzulegen.
- **Messung:** gepaarter Handlungsvergleich (gleicher Auslöser, gleicher Zeitpunkt). Der Markt fällt in der Differenz großteils heraus. Arme: A fest, B Leiter, C Zufallsleiter je Tagesblock, D Orakel. Brutto, Gebühren nachgelagert.
- **Dashboard:** dieselben Schichten, Kennzeichnung Fakt/gemessen/ungeprüft; LLM als Erklärer mit eigener Frage und Quelle je Satz.
- **Mischung:** Planung, keine Systemfunktion; das System zeigt Ist gegen Plan, Klumpen und Band.
- **Gegenprüfung:**
  - vier Regeln ✔, mit einem Vorbehalt: B4 darf den Hebel nicht verschieben (Regel 3);
  - Abgrenzung zu 2.677/2.645/E-133/V-1/E-82;
  - Quellenprüfung `p100_konzept_quellen.py`: 8 Befunde, 15 Entscheidungen und 2 Spot-Paragraphen vorhanden;
  - Außenquellen per Websuche gegengelesen.
- **Eigene Berichtigung:** Die Chat-Aussage *„Führung halbiert den Verlust“* war zu stark. Nachlauf/Notbremse sind knapp nicht bestätigt (Spot §21.6), belegt ist die Teilmitnahme L (§31.6).
- **Zur Abstimmung:** F1 Grundlage, F2 Leiter zuerst fachlich festlegen (Empfehlung), F3 Fakt-Dashboard parallel.

**Betrieb:** unverändert.
- **Nachtrag 27.10. abends (Nutzer: „1. beides … 2. nur Long, Short nachträglich als Option wie heute, 3 b, 4 a“):**
  - Beide Stränge; die REGEL0 ist nur einer von mehreren Auslösern.
  - Neuer §2a: vier Vorteilsquellen, geordnet nach Haltbarkeit in der Zukunft:
    - V1 Risiko passend zur Lage (Mechanismus, zuerst);
    - V2 Gewinner laufen lassen (größtes Potential, 2025–26 gegen 2024 umgekehrt);
    - V3 mehrere Auslöser mit eigenem Zeitmaß;
    - V4 Nicht-Handeln (getrennt ausgewiesen).
  - Haltedauer 24 h bis 5 T plus „länger, bis die Führung schließt“, höchstens etwa 14 T. Die 24 h waren nur Messfenster (E-6, 2.642) und wurden über §23.68 netto zur Betriebsregel.
  - Der Leiterentwurf §5.2 ist um Haltedauer- und Spot-Zeilen ergänzt; der Nutzer korrigiert ihn.
- **Nachtrag 28.10. (Nutzer: „streichen von nach oben etc. – unsicher bei allen Punkten“; vorher: „woher hast du die Quellen bzw. Recherche?“):**
  - Herkunftsprüfung je Leiterzeile in Konzept §5.3: eigene Befunde, Literatur (Moreira/Muir 2017, Faber 2007, Liu/Tsyvinski 2021, gegengelesen) und eigene Setzungen (alle Schwellen) getrennt ausgewiesen.
  - Festgelegt: L1, L6/L7 und L5 (ohne „nach oben“) werden **gemessen**; L2 nur **Fakt**; L3/L4 **Regeln**; L8 in den **Spot-Strang**; L9 ergibt sich aus L6/L7. Das Urteil je Zeile gibt die Messung.
  - **Zwei eigene Fehler im Entwurf:** (1) L5 „nach oben“ ohne Beleg (2.648 ist ein Ereignis, keine Handelsregel; 2.694 spricht dagegen); (2) Gegenbefund **2.702** zu L6 fehlte.
  - **Berichtigung §23.68:** 2025–26 war längeres Halten **auch brutto** schlechter (H24 +0,30 %, H168 −0,51…−0,93 %), nicht nur netto.
  - **Vorprüfung (nur Zählung):** BTC über 200-T-Schnitt hat 2025–26 im Kern vier Phasen, je Zustand ≈ 13–15 Blöcke à 21 T ⇒ **marktweiter Rückenwind nicht auflösbar** (wie ETF/DVOL/F&G); nur Auskunft. H-1b misst den Rückenwind **je Trade**.
  - Neu §6.5 H-1 (Entwurf): H-1a ATR-Stufe, H-1b Haltedauer nach eigenem Trend, H-1c kurz bei Extrem. **Offen:** Fassung „Rückenwind je Trade“ (a 50-T-Schnitt, Empfehlung · b 200-T · c Stärke gegen BTC 30 T).
- **Nachtrag 28.10. später (Nutzer: „ja a – ist sicher der kurzfristig relevantere Bereich, aber B und C finde ich nicht falsch“):** a (eigener 50-T-Schnitt) ist die Hauptfrage, b (200-T) zweiter Weg und Bedingung für TRÄGT, c (Stärke gegen BTC 30 T) Auskunft. Vorprüfung: 2025–26 ≈ 318 Tage mit beiden Zuständen (≈ 40 Blöcke à 15 T), messbar. **Berichtigung:** Die Hebelstufe hängt im Betrieb schon an der ATR (K6), deshalb misst H-1a die **Größe** nach Schwankung. **Messplan vorab:** `Basisinfos/Messplan_H1_Lagegerechte_Handlung_28_10.md`. Werkzeuge erst nach Nutzer-Ja.
- **Nachtrag 28.10. (Nutzer: „ja, bitte bauen prüfen und gegenprüfen“ · „und doku - hast du unser Konzept mit dem Gesamtplan abgeglichen bzw. adaptiert?“):** Nein, bis dahin nicht. Der Abgleich fand: **H-1a = V-1** (E-158, Bremse nicht trennbar) → **gestrichen**; **marktweiter Rückenwind = L2-a** (E-151/E-153, nicht entscheidbar) → Auskunft. H-1b (je Asset, Tagesklammer, kein Einstiegsfilter) und H-1c sind neu. **Messplan Fassung 2** vor jedem Werkzeug. Nachgezogen: `Plan_Schritt59` Nachträge 83/84, `Arbeitsstand_Schritt59` Stand 27.10. abends/28.10., `Plan_Hebel_fuenf_Phasen` Stand-Zeile 28.10.
- **Nachtrag 28.10. Ergebnis H-1 (Nutzer: „Ok prüfen und gegenprüfen“):** Messplan Fassung 4 (Log-Differenz, t-Band), Selbsttest 1.000 Welten ✔, Gegenprobe ✔. **H-1b trägt nicht** (eigener 50-T-Trend ändert den Wert längeren Haltens nicht, X 1–2 Pp); Auskunft c (Stärke gegen BTC) durchgehend negativ, nur Hinweis. **H-1c trägt nicht** nach Vorab-Regel; D6 an der Nachweisgrenze (2/4 TRÄGT, 12/12 Jahre und 8/8 zweiter Weg positiv, je Handel kein Vorteil). Zwischenfazit: Die Wie-Schicht trägt beim **Risiko** (K6), nicht beim **Ertrag**. ➤ Zur Abstimmung (Messplan §9). Register erst nach Abstimmung.
- **Nachtrag 28.10. abends (Nutzer: *„auf Basis der Durchführung sicher nicht falsch. Aber mir fehlt die Intelligenz in der Bewertung, mit statischen mathematischen Berechnungen kommen wir nicht weiter“*):** H-1 abgeschlossen, Register E-165-h1b/-h1c. Nullpunkt nicht nachträglich neu gezogen. Das Zwischenfazit „Wert nur in Risiko und Fakten“ wird **nicht** als Richtung festgeschrieben. ➤ Voranalyse `Voranalyse_Dashboard_LLM_28_10.md` (Bestandsaufnahme + LLM-Aufgaben A1–A6), Frage §8 zur Abstimmung.

# E-166 · W-3 S-2 gebaut: die Jobs der alten Kette überspringen sich (dieselbe Konstante wie S-1); Thesen und Marktscan fallen im Zweifel auf AUS (03.11.2026)

**03.11.2026** · Nutzer: *„Ok, S-2-Voranalyse angehen“* · *„Ok a und Frage 2 ja – bauen, prüfen, gegenprüfen und doku“*

**Voranalyse:** `Voranalyse_S2_Jobs_alte_Kette_03_11.md`.
- **Befund:** `lebendigkeit`, Backward-Tracking, 07:15 (Stop-Nachzieh, Führung, Ausstiegsverfolgung) und die Nachholer haben keinen Leser im neuen Betrieb.
  - Die 21 offenen Alt-Signale (HYPE 15, ASTER 5, VSN 1) tragen nach dem Messregelwerk keinen Befund.
  - Sie laufen nach den Ablaufregeln (14/45/120/90 T) erst ~24.11.–13.01. aus. W-3 §5.2 („nach 20 Handelstagen“) war zu früh.
- **Abmelden** hätte die Statusseite dauerhaft rot gefärbt (26-h-Grenze). Darum **Weg a**: Die Jobs bleiben registriert und überspringen sich.

**Gebaut:**
- `rollen_job.ALTE_KETTE_STILLGELEGT` sperrt jetzt auch `lebendigkeit_job`, `backward_tracking_job`, `ausstiegs_job` und die beiden Start-Nachholer.
- Statusseite und Diagnose zeigen „stillgelegt“.
- **Frage 2:** `thesen_pausiert()` und `VORGABE` sind im Zweifel *pausiert*. `marktscan.aktiv` hat die Vorgabe *aus*.
- `makro_analog`, `lagebild_reihen` und `externe_reihen` **bleiben** (REGEL0-LLM-Block).

**Prüfung:**
- `pruefe_w3_s2.py` **14/14** am Seiteneffekt, umkehrbar, Standard-DB sha256-gleich.
- S-1 8/8. Paket W3Stilllegung erweitert.
- **Gegenprüfung** (unabhängig): 7 Befunde, alle bearbeitet.
  - Darunter `p14_pruefstand` S9 (wäre rot gewesen).
  - Der WAL-blinde Schutz der Produktion.
  - H15 liest `signals.outcome_*` gekoppelter Hebel-Alt-Signale. Folgenlos, am NB keines offen.
- Nebenbei `o54_pruefstand` M6 (Bindestrich-Umbruch im Vergleich, nicht S-2).

**Fällt weg:** die Messung der Alt-Signale, die TVL-/Entwickler-Reihe (≈ 195 CoinGecko-Abrufe/Monat). Keine Mail, die heute ankommt.

**NB:** mit dem Bündel G8, Kontrolle K-W3-S2.

# E-167 · G14 Weg a gebaut: Kern BTC/ETH/SOL für REGEL0/Hebel abgesichert — Rückfrage, Warnzeile, Schalter-Lesefehler gemeldet (03.11.2026)

**03.11.2026** · Nutzer: *„Ok, G14-Voranalyse angehen“* · *„prüfen gegenprüfen und doku“* · *„Ok a – bauen, prüfen, gegenprüfen und doku“*

**Voranalyse:** `Voranalyse_G14_Kern_Regel_03_11.md`.
- Der Bau E-69 ist durch E-148 ersetzt (Aufbau = Sparplan des Nutzers). K-4 ist gebaut (E-152).
- Die Zulassung des Kerns ist **belegt**: 103 REGEL0-Einstiege Dez.–Okt., Schalter an, live gemailt.
- Sie war aber **nicht abgesichert**:
  - L1: Schalter per Klick ohne Rückfrage.
  - L3: keine Suite-Prüfung im neuen Betrieb.
  - L4 (Gegenprüfung): Ein Lesefehler der Schalter verschluckte eine Stunde Mails still, für alle Werte.

**Gebaut (Weg a, keine harte Sperre):**
- Rückfrage beim Ausschalten eines Kernwerts in beiden Knöpfen.
- `kern_luecke`: rot auf der Statusseite, dazu in Teilexport und Diagnose.
- L4 als Fehlermail über den bestehenden REGEL0-Weg.
- Die Kopien der Kern-Liste lesen jetzt `kernwerte.KERN`.

**Prüfung:**
- `pruefe_g14.py` **11/11** am Seiteneffekt: echte Handler, Mutationsprobe, echter `betrieb_lauf` mit kaputter Schalterdatei.
- Im Paket Kernwerte.
- Gegenprüfung: kein schwerer Befund. G8 von Textreihenfolge auf echten Lauf umgestellt, die Diagnose rechnet wie die Statusseite. Stündliche Fehlermail bei bleibendem Lesefehler bewusst gelassen.

**NB:** mit dem Bündel G8, Kontrolle K-G14-1.

# E-168 · G8 Weg b: Bündel G8a ans NB, Z-1 im REGEL0-Prüfblock mit eigener Zahlenerkennung (03.11.2026)

**03.11.2026** · Nutzer: *„ja G8 prüfen und gegenprüfen und doku“* · *„Ok b“*

**Voranalyse:** `Voranalyse_G8_NB_Buendel_03_11.md`.
- G8 wird geteilt. **G8a** geht jetzt ans NB: S-2 (E-166), G14 (E-167) und Z-1. **G8b** folgt nach G7 und dem GDELT-Urteil: B1–B6, GDELT live, S7 live und Prüfer v2.
- Weg b statt a: Z-1 kommt mit, obwohl die Spalte `ungedeckt` im Betrieb niemand liest.

**Gebaut:**
- `regel0_llm` hat eine **eigene** Zahlenerkennung: die alte Regel mit vertauschter Reihenfolge, die lange Ziffernfolge zuerst. Sie zerlegt große Zahlen nicht mehr (`71211.95` statt `712 | 11.95`).
- Die gemeinsame `gegenpruefer_rollen._ZAHL` bleibt unverändert. Die Messskripte und die G7-Reproduktion hängen daran (R-R11).
- In der Spalte `ungedeckt` steht jetzt **immer** `{"fassung": 2, "ungedeckt": [...]}`, auch wenn die Liste leer ist. Der Entscheider schreibt weiter NULL.

**Prüfung:**
- Paket **Zahlendeckung** 6/6, über den **echten Weg** `pruefe_signal` mit gestelltem Modell in eine Wegwerfablage.
- Zufallsprobe über 17.156 Zeichenfolgen ohne vierstellige Zahl: Sie liest **gleich wie vorher**.
- Fünf Mutationen erkannt.
- Echte NB-Prüfungen (Kopie 14.10., 27 Zeilen): alt = neu = gespeichert.

**Gegenprüfung:** kein schwerer Befund. Eingearbeitet:
- Die erste Fassung las auch Daten, Spannen und Tausenderpunkte anders und hatte einen Exponenten. Ersetzt durch die umgestellte alte Regel.
- Die Pfadprüfung lief per Textsuche. Ersetzt durch den echten Weg.
- K-Z1-1 auf `ergebnis IS NOT NULL` eingeschränkt.

**NB:** Bündel G8a, Kontrollen K-W3-S2, K-G14-1 und K-Z1-1.

# E-169 · Eckpunkte des Gesamtplans: drei Stufen, drei Stränge, Signale erst nach der ganzen Kette (06.11.2026)

**06.11.2026** · Nutzer: *„ok also der wichtigste ungeklärte punkt ist das Gesamtkonzept was die Signale also deterministisch und über LLM ein besseres Ergebnis liefern soll hier müssen wir gleich danach einhaken“*

**Entschieden (Vorlage F1–F4 vom 06.11.):**
- **F1 → 1:** Herkunft des Plans (Auslöser, Weggabelung, Entscheidung 28.10.) und die drei Stufen Dashboard · Bewertung · Signale samt Ausweichregel in den Gesamtplan (§1a, §4.0).
- **F2:** Spot ist **nicht** Teil der Hebel-Aufgabe (*„hat meines Erachtens nichts direkt mit unserer Hebel Aufgabe zu tun“*) — Eckpunkte jetzt für die Roadmap, Umsetzung erst, wenn Hebel trägt (G20).
- **F3:** Multiasset offen, erst wenn der Krypto-Ansatz trägt; im System gänzlich anders zu handhaben (G21).
- **F4 → ja:** Dashboard und spezifische Bewertung **unabhängig und vorgezogen** (G19).
- **Reihenfolge:** *„Krypto Regel0 Hebel alle Assets sofort und im Detail planen inkl. Dashboard … dann Krypto Spot die wesentlichen Punkte … dann dieselben wesentlichen Punkte für Multiasset“* (G18).

**Neue Vorgabe:** *„bevor wir am Notebook umsetzen, also z. B. Hebel Regel0 ändern, muss alles am Desktop gebaut und nachgewiesen sein. Dashboard und Bewertung sind ausgenommen.“* — Gesamtplan §6 *Signale erst nach der ganzen Kette*. Auslegung: die Ausnahme befreit von der ganzen Kette, nicht vom Funktionsnachweis am Desktop (*Desktop zuerst*).

**Ausweichregel:** was nicht trägt, bleibt Information in Dashboard und Mail — nie Auslöser, nie Gewicht.

**Kernaussage des Nutzers zu G18 (06.11.):** REGEL0 trägt — dafür ist eine **Erfolgsmessung** nötig —, aber *„nur für genau einen spezifischen Fall deterministisch, ohne Markt, ohne Politik etc. – das System ist zu starr, eine Regel, und uns fehlen mehrere Sichten bzw. Schichten, z. B. Marktlage ok für Kauf, Regime, etc. … und dann können in einem Fall Regel0, in einem anderen Regel1 usw. spezifische Aktionen, also Signale, auslösen; das sollte für Einstieg, Positionsführung und Ausstieg sinnvoll sein.“* → Zielbild für G18: **mehrere Regeln, je nach Lage gewählt**, statt einer starren; je Phase Einstieg · Führung · Ausstieg.

*(Maßstab der Einstufung der Zeile Hebel Long: diese Kernaussage — Plätze Einstieg, Führung, Ausstieg Muss, **E-249**.)*

# E-170 · Gesamtkonzept G18: Erfolgsmessung beschreibend, Regelwahl nach neuer Information, Katalog nach E-156, Dashboard vorgezogen (07.11.2026)

**07.11.2026** · Nutzer: *„ok - dann 1 1 1 1“* · Vorlage: [`Voranalyse_G18_Gesamtkonzept_06_11.md`](Voranalyse_G18_Gesamtkonzept_06_11.md) §9 (gegengeprüft, §10)

**Entschieden:**
- **F-A → 1 · Erfolgsmessung REGEL0 (M0):** Kriterium vorab festlegen, dann **beschreibend** auswerten — vorwärts ab 03.10. (alle Signale, gemailt, Trades in EUR), rückwärts nur Sep./Okt. 2026 (R-R11: nur das ist neu); als laufende Zeile auf Statusseite und Mail. Ein Urteil über das Niveau ist damit **nicht** möglich (MDE 1,01 Pp nach ≈ 2 Jahren, Effekt ≈ 0,55 %) — dafür gilt weiter **E-139/E-140** (brutto positiv, nicht robust). Voraussetzung: NB-Kopie von `regel0_signale.db` im Austauschordner (Prüfung gegen Kopie, nie am NB).
- **F-B → 1 · Regelwahl:** mehrere Regeln, gewählt nach **neuer Information** — Tageszustand des Markts (Sichten, G7) und Ereignisse je Asset (A1/S7). Die **langsame** Marktlage (Regime, Trend, Makro) ist nur Information (E-133, E-151: nicht nachweisbar). Schutz bleibt die **eigene ATR des Assets** (2.681); kein Deckel aus Markt oder Makro. Erweitert E-165: die Schichten wählen künftig auch **ob und welche** Regel auslöst.
- **F-C → 1 · Regel-Katalog:** Kandidaten nur aus neuer Information (E-156) — Tageszustände aus G7 Stufe 1, Ereignistypen aus A1/S7, die Spur „REGEL0 an marktweiten Tagen“ (E-138) nur auf Daten ab 25.10. Füllbar erst, wenn die ersten Sichten vollständig sind. Keine alten Kandidaten (O13, Kern-Short) ohne ausdrückliche Änderung von E-156.
- **F-D → 1 · Dashboard (G19):** B1 Befund-Karte, B2 Fakt-Sammler (ohne Wal-Fünftel), B4 Job, B5 Statusseite, B6 Prüfungen am Desktop bauen und nachweisen, dann **ein** NB-Bündel; B3 (LLM-Rolle) getrennt danach, mit zwei Modellen für A3/A4 (Ü7). Ausgenommen von *Signale erst nach der ganzen Kette* (E-169), nicht von *Desktop zuerst*.

**Reihenfolge danach:** G19 Voranalyse/Bau B1–B6 (läuft ohne G7) · F-A sobald die NB-Kopie vorliegt · F-C nach den ersten vollständigen Sichten aus G7 Stufe 1.

*(Zeile Hebel Long, **E-249**: der Platz **Regelwahl aus neuer Information** (F-B) und die **ATR-Stufe** als Teil jeder Einstiegsregel sind Muss.)*
*(Nach **E-257**: F-A (beschreibende Erfolgsmessung) kommt ins Maßstab-Register; F-C (Kombination aus einzeln Verworfenen) ist Form 3 der Formenprobe.)*
*(**E-264** (15.12.): F-C bleibt unverändert — Hebel-Einstiege nur aus neuer Information, alte Kandidaten nur mit Änderung von E-156; ZL1 reiht innerhalb dieses Rahmens.)*
*(Nachtrag 16.12.: Nutzer-Eingang „ob die Lage es zulässt“ für alle Strategien — Spannung zu F-B offen in M/F vorzulegen — **E-275**.)*
*(**E-283** (16.12.): F-B erweitert, „Ereignisroute“ — Ereignisse der Lage aus M gelten als neue Information; eine Regel darf daran auslösen oder für ein festes Fenster sperren, **erst wenn sie nach Maßstab trägt**; der Dauerzustand bleibt Information plus Bewertung, kein Deckel; Risikoseite → F3.)*

*(**E-284** (17.12.): F-B gilt auch für die Risikoseite laufender Trades — Senken/Schließen an Ereignissen, gemessen; vor Terminen nur das (E-285, E-287).)*

# E-171 · G19 nur als Unterbau: Fakt-Sammler (B2) und Job mit Protokoll (B4) jetzt; Befund-Karte und Anzeige mit B3 (07.11.2026)

**07.11.2026** · Nutzer: *„OK dann Möglichkeit1“* · Vorlage: Antwort vom 07.11. auf die Frage *„was hilft mir ‚im Geltungsbereich von E-139‘ oder ‚FOMC in 5 Tagen‘ …“* · Grundlage [`Voranalyse_G19_Dashboard_Bau_07_11.md`](Voranalyse_G19_Dashboard_Bau_07_11.md)

**Anlass:** Der Nutzer hält Fakten ohne Bewertung für nicht hilfreich (*Information ohne Handlungsableitung ist bei 30+ Assets nur Arbeit*). Befund: eine deterministische Bewertung je Asset ist dünn, weil fast nichts trägt; was trägt, läuft schon als Handlung (Mitnahme, Abbau, Upbit, ATR-Stufe). Die gewünschte spezifische Bewertung kann nur aus Ebene 3/4 kommen (Sicht-Gutachten G7, Ereignisse A1, finales LLM je Asset) — und nur, wenn G7 Stufe 2/3 zeigt, dass sie trägt.

**Entschieden (Möglichkeit 1 von 3):**
- **Jetzt:** B2 Fakt-Sammler `agent/asset_lage.py` (Eingabe des späteren Abwägungs-LLM, Fütterung §4 Block 2/3) und B4 Job mit eigener Ablage `data/asset_lage.db` (Protokoll ab Inbetriebnahme), dazu die Prüfungen aus B6 für diese beiden und ein Diagnose-Abschnitt für die NB-Kontrolle K-AL-1.
- **Keine** Mailzeilen, **keine** eigene Statusseiten-Karte jetzt.
- **Mit B3, nach G7 Stufe 2:** B1 Befund-Karte und B5 Anzeige (Statusseite, Mail) — dann mit Bewertung (Ebene 4), wenn sie trägt.
- Ändert E-170 F-D (dort: B1, B2, B4–B6 vorziehen). Nicht gewählt: G19 wie geplant (Möglichkeit 2) und ganz zurückstellen (Möglichkeit 3).

# E-172 · Ablage asset_lage.db: alles behalten, schlanker schreiben, Größe überwachen, wöchentlich sichern (07.11.2026)

**07.11.2026** · Nutzer: *„JA nimm Möglichkeit 1“* · Vorlage: Antwort vom 07.11. (drei Möglichkeiten, gemessen an der Prüfgrundlage: 416 KB an einem Tag mit ~200 Signalen, ~130 KB an einem durchschnittlichen Tag, ~50–100 MB im Jahr)

**Entschieden (Möglichkeit 1 von 3):**
- **Nichts löschen** — das Protokoll ist die einzige Grundlage einer späteren Wertmessung der Asset-Karte (Ü6/Ü8); Gelöschtes ist nicht nachholbar.
- **Schlanker:** die Signalangabe trägt nur `symbol, signalstunde, stufe_vorlaeufig, stufe, hebel_schalter, mail_signal_am` (`asset_lage.SIGNAL_FELDER`) — der Rest steht in `regel0_signale.db`.
- **Größe überwachen:** jeder Lauf vermerkt die Dateigröße (`lauf.datei_kb`); Diagnose `asset_lage.groesse` mit MB, Wachstum über 7 Tage und Warnung über **500 MB** (`GROESSE_WARNUNG_MB`) → dann neu vorlegen.
- **Sichern:** der NB-Export sichert `asset_lage.db` höchstens **einmal je Woche** nach `DB_Backups/asset_lage_<datum>.db.gz` (Online-Backup, `integrity_check`, Rotation **4** Stände, Drive-Papierkorb mitgebucht) — `extract_notebook_diagnose._asset_lage_backup`.
- Nicht gewählt: Tageskarten nur 90 Tage (Möglichkeit 2: Spot-Führung verlöre ihre Messbasis), Monatsdateien (Möglichkeit 3: mehr Code ohne Gewinn).

**Nachweis:** Paket `AssetLage` 28/28 (zwei neue Prüfpunkte E-172). **NB:** im nächsten Bündel; K-AL-2 um Größe und Sicherung ergänzt.

# E-173 · G18 M1 Regel-Katalog: Messung auf der Referenzmenge 2024-01 – 2026-08, gegen die Drift (07.11.2026)

**07.11.2026** · Nutzer: *„1 Referenzmenge“* · Vorlage: [`Voranalyse_G18_M1_Regelkatalog_07_11.md`](Voranalyse_G18_M1_Regelkatalog_07_11.md) §5, Festlegung §6

**Entschieden (Weg 1 von 2):**
- Hauptmessung auf der **Referenzmenge** (`kern48jbz_einstiege_bestand.csv`, 127 Werte, 2024-01 – 2026-08), Epochen 2024 / 2025–26 als zweiter Weg; die Betriebsmenge Dez. 25 – Okt. 26 nur als Auskunft.
- Maßstab ist der **Vorsprung gegen die Drift** je Tag (aus M0 §6). Katalog: A sechs schnelle Tageszustände (Funding, Coinbase-Prämie, offene Positionen je BTC/ETH), B drei Ereignisgruppen je Asset (nur Binance/Upbit — die Nachrichten sind über die Zeit nicht gleich dicht).
- Langsame Zustände bleiben Information (M1-1, bestätigt E-170 F-B). GDELT nicht im Katalog (K1). E-138 nur vorwärts.
- Ein Befund gilt zunächst **nur für die Referenzmenge**. Vor dem Betrieb muss er vorwärts auf der Betriebsmenge bestätigt werden (M7).
- Nicht gewählt: nur Betriebsmenge (Weg 2: zu kurz, fast sicher „kein Befund“ aus Datenlänge).
- Dazu als Arbeitsregel: **jeder Schritt prüfen → gegenprüfen → Doku** (Nutzer 07.11.).


# E-174 · G7 Stufe 3 zweistufig: Vorprüfung mit Abbruchregel vor dem langen Lauf (08.11.2026)

**08.11.2026** · Nutzer: *„können wir die Prüfung so anlegen, dass die langen läufe nur erfolgen wenn wir einen Hinweis darauf haben, dass es funktioniert. Das sind weitere Tage die vergehen und wir ggf. am Ende ohne Lösung dastehen.“* → *„1 Vorprüfung“* · Vorlage: [`Voranalyse_G7_Stufe3_finales_LLM_08_11.md`](Voranalyse_G7_Stufe3_finales_LLM_08_11.md) §4

**Entschieden (Weg 1 von 2):**
- **3a Vorprüfung** auf 1 Einstieg je Tag, bevorzugt ein gemailter (321, davon 204 aus a; festgeschrieben `g7_stufe3_vorauswahl_d3.csv`); **weiter nur, wenn p ≤ 0,40 über die ganze Vorauswahl ODER über ihren gemailten Teil** (dieselbe Statistik wie die Messung). Sonst endet Stufe 3 als „nicht trennbar“ (bzw. „verkehrt“ bei p ≥ 0,95; „nicht messbar“ bei Anteil Bedenken außerhalb 5–95 %).
- Entwurf und Hürde **aus zwei Selbsttests** nach je vorab festgelegter Regel, nicht gewählt. Fassung 2 nach der Gegenprüfung (sie fand: Fassung 1 verlor den Betriebsfall „Wirkung nur auf den gemailten“). Bei ≈ 1,4 % kommen alle geprüften Fälle zu ≥ 94 % weiter, auch der Betriebsfall (97 %); bei ≈ 0,9 % 93–94 %; ohne Wirkung endet rund die Hälfte nach 3a; der Fehlalarm sinkt (Abbruch nur für Vergeblichkeit).
- **3b** nur bei WEITER; ausgewertet auf allen 2.379 wie Messplan §11.5. Die Vorprüfung meldet nie „trägt“.
- **Nicht Teil dieser Entscheidung, zur Abstimmung:** die Vorschläge der Voranalyse zum Inhalt (A4 und Block 5 nicht in dieser Messung; Block 2 nur, was es im Rückspiel gibt, live gleich, Ü8).
- Nicht gewählt: zusätzlich ein Tor über S7/S8 vor dem Bau (Weg 2) — spart Bauarbeit, aber kaum Kalendertage, und der Signaltest aus der Kombination fiele weg.
- Gilt sinngemäß als Arbeitsregel: **lange Läufe nur nach einer Vorprüfung mit vorab bestimmter Abbruchregel** (Memory *lange Messung nur nach Vorprüfung*).
*(**E-265** (16.12.): die Machbarkeitszeile ist ein ergebnisfreier Teil vor dieser Vorprüfung; die Arbeitsregel hier bleibt.)*

# E-175 · G7 Stufe 3: Inhalt des finalen LLM — ohne A4 und Befund-Karte, Block 2 nur Rückspiel-fähig, ein Informationszeitpunkt (08.11.2026)

**08.11.2026** · Nutzer: *„Ja, alle vier“* · Vorlage: [`Voranalyse_G7_Stufe3_finales_LLM_08_11.md`](Voranalyse_G7_Stufe3_finales_LLM_08_11.md) §0 Punkte 2–5, §2

**Entschieden:**
- **A4 Gegenanwalt nicht** in der Bedenken-Messung (läuft nach dem finalen LLM, Fütterung §4). Eine eigene A4-Messung nur auf eigene Abstimmung.
- **Block 5 Befund-Karte nicht** — im Rückspiel ein Vorgriff; live ebenso nicht, bis „mit/ohne A3“ gemessen ist (Ü6, Ü8).
- **Block 2** nur Kurs-Lage (Abstand 200 T), REGEL0-Lage, Hebel-Abstand; Verwässerung, Wal-Zustand, Bestand weg — im Rückspiel und live (Ü8).
- **Block 3** ohne Schwere-Texte (Vorgriff P-1), Asset-Zuordnung um Kürzel in Klammern ergänzt; `agent/ereignisse.py` unverändert.
- **Ein Informationszeitpunkt** t = Signalstunde + 1 h für alle Blöcke; Gutachten vom Tag T erst ab T 02:00 UTC.
- **Beim Bau festgestellt und nach dieser Regel umgesetzt:** die Mengendatei trägt v̂ und Hebelstufe der **Einstiegsstunde** (eine Stunde nach t). Live geht die Mail beim Signal mit der **vorläufigen** Stufe hinaus → das finale LLM sieht die vorläufige Stufe (`g7_stufe3_stufe_vorlaeufig.py`, Gegenprobe der endgültigen 2.435/2.435; Abweichung 2,7 %) und keinen v̂-Wert.

# E-176 · A4 Gegenanwalt: entschieden wird mit dem Scheideweg, bis dahin keine Arbeit an A4 (12.11.2026)

**12.11.2026** · Nutzer: *„a) Mit dem Scheideweg“* (Vorlage im Gespräch, drei Möglichkeiten mit Auswirkung) · Anschluss an **E-175** („eigene A4-Messung nur auf eigene Abstimmung“)

**Entschieden (a von 3):**
- Über eine eigene A4-Messung wird **zusammen mit dem Scheideweg** entschieden (spätestens 30.11., Vorlage G18).
- **Trägt** das finale LLM in Stufe 3 (Messung B5, Arm HANDEL) → A4 bekommt eine eigene Voranalyse und Messung (anderes Modell Ü7, eingefrorener Prompt, Vorprüfung nach E-174). **Trägt es nicht** → A4 ruht.
- Bis dahin **keine** Arbeit an A4.
- Begründung: A4 bekommt das Ergebnis des finalen LLM als Eingabe und widerspricht ihm; ob dieses Ergebnis trägt, zeigt erst die Messung nach 3b. Vorher wäre jede A4-Arbeit auf Verdacht.
- Nicht gewählt: b) A4-Voranalyse jetzt, während 3b läuft (womöglich Arbeit für einen Aufruf ohne tragende Grundlage) · c) A4 streichen (die Idee müsste später neu vorgelegt werden).

# E-177 · GDELT-Rohdaten `data/_gdelt_roh`: behalten bis zum Scheideweg, dann löschen (12.11.2026)

**12.11.2026** · Nutzer: *„a) Bis Scheideweg, dann weg“* · Bezug: Probetag 03.11.2026 (96 GKG-Dateien, 465 MB), Befund „Rohdatenweg gangbar“ (`Voranalyse_GDELT_Rohdaten_07_11.md`)

**Entschieden (a von 3):**
- Der Ordner bleibt **bis zum Scheideweg** (spätestens 30.11.) liegen, danach wird er gelöscht.
- Begründung: Bis dahin klären die Auswertung der NB-Probe (bis 20.11.; API sperrt 245 von 299 Abrufen) und das Ergebnis von Stufe 3, ob der Rohdatenweg gebraucht wird. Solange lässt sich der Befund „gangbar“ ohne neuen Download nachrechnen (R-R11). 465 MB bei 88 GB frei auf D:.
- Gelöscht wird nach dem Scheideweg **nur nach Ansage** an den Nutzer (Memory: nie still löschen). Ein späterer Neubezug von GDELT braucht ein eigenes Ja zum Download.
- Nicht gewählt: b) jetzt löschen (jede Nachprüfung bräuchte einen neuen Download) · c) dauerhaft behalten.

# E-178 · Scheideweg Frage 1 (Fall 5, S8): kein Stufe-5-Lauf für S8, der Arm „Termin ≤ 1 T“ ohne LLM wird vorgemerkt (17.11.2026)

**17.11.2026** · Nutzer: *„c) Arm vormerken“* (Vorlage im Gespräch, drei Möglichkeiten mit Auswirkung) · Grundlage: Vorabfestlegung Scheideweg §3.2 Fall 5 und Mischregel · Zählung `Rechenkern_02_10/scheideweg_s8_zaehlung.txt` (zwei Wege, gleich)

**Entschieden (c von 3, als Vormerkung):**
- **M-S8 bleibt KEIN BEFUND**, Lesart: mit dieser Fragestellung **nicht messbar**, nicht widerlegt. Der Termin bleibt Fakt in Mail und Statusseite (O52). Am Betrieb ändert sich nichts.
- **Kein Stufe-5-Lauf für S8.** Begründung, gezählt: Das LLM urteilt fast nur vor FOMC (6 von 7 Tagen). Selbst wenn jeder Tag mit FOMC ≤ 3 T auffällig wäre, hat ein Jahr höchstens 9–10 Blöcke (2025: 9, 2024: 10, 2023: 10). Das Mindestmaß 20 ist in keinem Jahr erreichbar.
- **Vorgemerkt:** der Arm **„Termin ≤ 1 T“ ohne LLM** als mögliche eigene Vorab-Messung (R-R11), gepoolt 2023-02 bis 2026-10 (122 Tage, ≈ 71 Blöcke), gegen BTC |ertrag_s| H = 1. **Jetzt nicht gemessen.** Er kommt bei den W-Wegen als Baustein zur Sprache. Ein Ergebnis ändert den Betrieb nur, wenn F-B (E-170, kein Deckel aus Markt/Makro) ausdrücklich geändert wird.
- Damit ist die Fall-5-Frage beantwortet, als Nächstes kommt **Fall 4** (Ursachenanalyse, dann die W-Wege einzeln).
- Nicht gewählt: a) abschließen ohne Vormerkung · b) Stufe 5 nur für S8 (≈ 350 Aufrufe, laut Zählung höchstens 9 Blöcke → wieder KEIN BEFUND; Wissensstand gpt-oss-120b ungeprüft).

*(**E-283** (16.12.): die F-B-Bedingung ist für Lage-Ereignisse erfüllt (F-B Fassung 2); Termine sind schon gemessen → alter Kandidat (Riegel 4), Risikoseite → F3.)*

*(**E-285** (17.12.): vor dem Termin nur Senken/Schließen laufender Hebel-Positionen, gemessen.)*

# E-179 · E-156 geöffnet für drei Charttechnik-Fragen, Tor 1 wird vorbereitet (17.11.2026)

**17.11.2026** · Nutzer: *„a) Tor 1 jetzt“* (Vorlage im Gespräch, drei Möglichkeiten mit Auswirkung: a) jetzt öffnen, b) als W-IX/W-X im Scheideweg entscheiden, c) nicht öffnen) · Grundlage: `Voranalyse_Charttechnik_Marken_Trendfolge_17_11.md` §4 und §6 (Nutzer 17.11.: Video, Ampel, Time-Series-Momentum)

**Entschieden (a von 3):**
- **E-156 wird geöffnet — nur für die Familie aus Voranalyse §4:** Tor 1 = M-A1 Swing-Marken, M-A2 runde Zahlen (beide als Ereignisstudie gegen künstliche Marken), M-C Trendfolge 14 T → 7 T gegen die Drift; Holm m = 3. Tor 2 = M-B (die tragende Markenart an den REGEL0-Einstiegen) **nur**, wenn M-A trägt, mit eigener Vorabfestlegung.
- **Für alles andere gilt E-156 und Befund 2.650 weiter:** keine weiteren Kursmerkmale. 52-Wochen-Hoch, Volumenzonen (POC), Trendlinien, Fibonacci, Elliott sind **nicht** geöffnet.
- **Gemessen wird erst nach Freigabe** der Vorabfestlegung (`Vorabfestlegung_Charttechnik_Tor1_17_11.md`) und nach bestandenem Selbsttest. Die Messung läuft genau einmal.
- **Betrieb unverändert** (E-140). Die Ergebnisse gehen als **W-IX** (Marken) und **W-X** (Trendfolge) in den Scheideweg; der Grundsatzentscheid wartet auf sie.
- Risiko benannt (E-155: weitere Einstiegsmessungen sind Mehrfachtesten): begrenzt durch die feste Familie und die Torreihenfolge, nicht beseitigt.
- Nicht gewählt: b) erst bei den W-Wegen entscheiden (Ergebnis 1–2 Wochen später) · c) nicht öffnen (Recherche nur Auskunft).
*(Dasselbe Muster der Öffnung von E-156 gilt nach **E-257** für eine Neumessung nach der Formenprobe: nur mit eigenem Nutzer-Ja.)*

# E-180 · Tor 1: Nullpunkt aus synthetischen Welten, vorher Gegenprobe mit zweitem Generator (18.11.2026)

**18.11.2026** · Nutzer: *„a) Ja, mit Gegenprobe“* (Vorlage im Gespräch, zwei Möglichkeiten mit Auswirkung: a) Nullpunkt aus synthetischen Welten mit Gegenprobe, b) Tor 1 beenden) · Grundlage: `Vorabfestlegung_Charttechnik_Tor1_17_11.md` §10 (Selbsttest nicht bestanden, Versatz gemessen)

**Entschieden (a von 2) — Änderung der Vorabfestlegung vor jeder Messung:**
- **Nullpunkt M-A** = mittleres Δ (Abstandsklassen wie §3) in synthetischen Welten ohne echte Marken, statt 0. Unsicherheit wie vorab (gepaarter 30-T-Block-Bootstrap auf der echten Menge), dazu die Unsicherheit des Versatzes.
- **Nullpunkt M-C** = mittlerer Abstand S₀ − Bahnmittel in synthetischen Welten ohne Trendfolge (Vorzeichen zufällig, Beträge und Drift echt); Streuung aus denselben Welten (volle Menge je Welt); p normal.
- **Gegenprobe vor der Messung:** zweiter Generator je Frage — M-A „Spiegelwelten“ (Tagesrichtung je Tag für alle Assets gemeinsam zufällig gespiegelt um die Asset-Drift, Beträge und Volatilitätsfolge echt) gegen den Block-Bootstrap; M-C mit echtem Marktverlauf und nur zufälligem Asset-Rest.
- **Regel, vorab:** Gerechnet wird mit **beiden** Versätzen; „trägt“ nur, wenn unter beiden Holm-signifikant (bei M-A2 zweiseitig). Weichen die Versätze einer Frage um mehr als die halbe Auflösung ab (M-A 0,28 Pp, M-C 0,04 σ) oder hält der Fehlalarm im zweiten Generator nicht (> 6,5 %), wird **nicht** gemessen und neu vorgelegt.
- Alles Übrige der Vorabfestlegung (Daten, Ereignisse, Holm m = 3, Lesart, Auskünfte) bleibt; Messung genau einmal; Betrieb unverändert (E-140).
- Nicht gewählt: b) Tor 1 beenden (Charttechnik-Frage bliebe offen).


# E-181 · Tor 1: M-A jetzt messen, M-C später mit treuem Generator (18.11.2026)

Nutzer 18.11.: *„Ok a deine Empfehlung“* · Anlass: unabhängige Prüfung nach E-180 (Vorabfestlegung §11) — die synthetischen M-C-Welten sind nicht treu (M1), M-A ist kalibriert.

**Entschieden (a von 2):**
- M-A1 und M-A2 werden **jetzt** gemessen, genau einmal, nach Einbau der Prüferpunkte M2–M4 und SOLLTE, Probelauf auf einer synthetischen Vollwelt und erneutem Prüfer.
- Bis M-C gemessen ist, gilt für M-A **Bonferroni 0,05/3** je Frage, auch für „verkehrt“ (= erste Holm-Stufe; jede Ablehnung bleibt unter dem späteren Holm über alle drei bestehen).
- M-C wird später gemessen, mit einem neuen Generator und einer **Treueprobe** an den verschobenen Bahnen als Freigabebedingung.
- Nicht gewählt: b) alles zusammen später (M-A hätte am M-C-Generator gehangen).

# E-182 · M-C: Zielgröße ohne Asset-Mittel (18.11.2026)

Nutzer 18.11.: *„a) Zielgröße ohne Mittel“* · Anlass: Treueprobe §13 — der Generator bildet die Bindung Asset-Mittel → Anteil der +-Signale 4- bis 5-mal zu stark nach (T1 +0,07…+0,09 gegen echt +0,002); ohne Asset-Mittel passen T1 und T3.

**Entschieden (a von 3):**
- Zielgröße z_R = z minus Mittel des Abschnitts im Urteilszeitraum; S₀ unverschoben direkt gegen die Nullwelten von G-S und G-M (größeres p zählt); keine Kreisbahn mehr (Vorabfestlegung §14).
- Treueprobe T1–T3 auf z_R mit 400 Welten je Generator, Regel unverändert; fällt sie (auch nur T2) durch, keine Messung.
- Messung danach genau einmal, eigene Freigabe.
- Nicht gewählt: b) zweiter Generator mit Schiefe für die Kreisbahn (Ausgang offen, Gefahr des Probierens); c) M-C beenden.
- **Ergebnis 18.11.** (Freigabe Nutzer: *„Ja, messen“*): Treueprobe 2 × 400 bestanden, Messung genau einmal — **M-C TRÄGT NICHT** (S₀ −0,072 σ gegen Versatz −0,030 / −0,013 σ, p 0,96, Gegenrichtung 0,13, ausgeschlossen ab 0,15 σ); Gegenprüfung gleich. Tor 1 abgeschlossen, W-IX/W-X entfallen als Signalweg (Vorabfestlegung §15).

# E-183 · Endvermögen-Hinweis Trendfilter als W-XI vormerken (21.11.2026)

Nutzer 21.11.: *„Als W-Weg vormerken“* · Anlass: Voranalyse Endvermögen-Hinweis (Vorabfestlegung Trendfilter §18) — der Rang des
Endvermögens ist geeicht und hoch (BTC 0,999, ETH 0,98–1,00, Q4 F3 p ≈ 0,02), der Vorsprung liegt in der Drift; kein Befund
(gesehene Daten, nachträgliche Zielgröße, BTC ab 2023 nicht sichtbar).

**Entschieden (a von 2):**
- Der Hinweis wird als **W-XI „Trendzustand als Drift-Information“** in die Wege am Scheideweg aufgenommen
  (Voranalyse Scheideweg Fall 4 §7) und dort **mit allen anderen Wegen** entschieden.
- Keine Messung, keine Vorabfestlegung jetzt. Der Trendfilter-Lauf bleibt gesperrt (`--messung` nie wieder).
- Weiter mit W-VIII.
- Nicht gewählt: b) sofort eine Vorabfestlegung „Anteil senken, ohne die Drift zu verlieren“ entwerfen (ohne unabhängigen
  Prüfweg würde wieder auf gesehenen Daten gemessen).

# E-184 · W-VIII: vorher die Liquidität innerhalb des Tages messen (21.11.2026)

Nutzer 21.11.: *„2 Liquidität messen“* · Anlass: Voranalyse W-VIII
([`Voranalyse_W8_Auswahl_je_Tag_21_11.md`](Voranalyse_W8_Auswahl_je_Tag_21_11.md) §5) — im Rückspiel liegt je Einstieg nur
Kursinformation vollständig vor, Form b ist mit A2 Teil 2 im Kern gemessen; offen ist allein der Hinweis 2.704
(2024: geringe Liquidität hatte die bessere Chance), der auf 2025–26 nie angesehen wurde.

**Entschieden (2 von 3):**
- Vor dem Urteil über W-VIII wird die **Liquidität (USD-Volumen 24 h) innerhalb des Tages** auf den Einstiegen der Menge b
  (Dez. 2025 – Okt. 2026) gemessen: Vorabfestlegung, Selbsttest, zweiter Weg, dann **genau einmal** nach eigener Freigabe.
- Ohne LLM, kein Kontingent. Richtung aus 2024 vorab: geringe Liquidität besser (einseitig).
- Nicht gewählt: 1) W-VIII sofort als „im Kern beantwortet“ vermerken; 3) Form a als LLM-Rückspiel (322 Aufrufe).
- **Ergebnis 22.11.** (Freigabe Nutzer: *„ja - prüfen gegenprüfen und begründen mit empfehlung“*): genau einmal gemessen —
  **TRÄGT NICHT** (S −0,030 σ gegen P95 +0,091, p 0,70; zweiter Weg gleich; Größe 2024 0,5–1 % ausgeschlossen). W-VIII im Kern
  beantwortet (Vorabfestlegung §6/§7), Engpass „Information über das Asset“ → W-II.

# E-185 · W-II: Preisabstand anderer Börsen und Orderbuch-Schieflage gemeinsam messen (22.11.2026)

Nutzer 22.11.: *„1 Beide gemeinsam“* · Anlass: Voranalyse W-II
([`Voranalyse_W2_Neue_Quelle_22_11.md`](Voranalyse_W2_Neue_Quelle_22_11.md) §5) — CryptoCompare (E-155 b) ist nicht mehr kostenfrei;
frei, nie gemessen und auf Menge b abdeckend sind nur noch (A) Preisabstand Upbit/Bithumb/Coinbase gegen Binance (71 %) und
(B) Orderbuch-Schieflage aus dem Binance-Archiv `bookDepth` (92 %).

**Entschieden (1 von 4):**
- (A) und (B) in **einer** Vorabfestlegung als **feste Familie**, Holm über zwei, ein Lauf genau einmal, Messanlage wie W-VIII
  ([`Vorabfestlegung_W2_Neue_Quelle_22_11.md`](Vorabfestlegung_W2_Neue_Quelle_22_11.md)).
- Trägt keiner, ist W-II **beantwortet** — kein weiterer Kandidat ohne neue Quelle und neue Begründung.
- Jede Ladung braucht ein eigenes Ja mit Umfang und Quelle; am NB ändert sich nichts.
- Nicht gewählt: 2) nur (A); 3) nur (B); 4) W-II ohne Messung als beantwortet vermerken.

# E-186 · W-II L-B: Zusatzstufe ±0,2 % im bookDepth-Archiv — nur ±1/±2 lesen (23.11.2026)

Nutzer 23.11.: *„1 Nur ±1/±2 lesen“* · Anlass: Formatabweichung nach Vorabfestlegung W-II §3 (anhalten, vorlegen) —
seit 2026-01-15 07:01 UTC führt das Archiv zusätzlich die Stufe ±0,2 % (2.019 von 2.256 Dateien); ±1/±2 sind in jeder
Datei vorhanden und kumuliert, 0 Verstöße in 6,2 Mio. Aufnahmen ([`Vorabfestlegung_W2_Neue_Quelle_22_11.md`](Vorabfestlegung_W2_Neue_Quelle_22_11.md) §9.2).

**Entschieden (1 von 2):**
- Die Festlegung gilt wörtlich: x_B liest **nur** ±1 und ±2; die Stufe ±0,2 wird nie gelesen.
- Die Formatprüfung lässt genau zwei Stufensätze zu (±1 … ±5 und ±0,2 + ±1 … ±5) und prüft weiter Spalten und Kumulierung.
- Nicht gewählt: 2) nur Dateien ab 15.01. (−238 Dateien, ohne fachlichen Grund). Nicht angeboten: ±0,2 ins Merkmal
  (neue Definition nach Datenansicht — nur als eigener Kandidat mit eigener Festlegung).

# E-187 · Scheideweg P1 W-I: Bewertung in drei Stufen A → B → C (24.11.2026)

Nutzer 24.11.: *„ok versuchen wir mit C gestuft - A B C“* · Anlass: Scheideweg-Voranalyse §9, P1
([`Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md`](Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md)) — Vorgabe 24.11.: W-I nur mit
Aufbereitung **und** Bewertung.

**Entschieden (1 von 3, Möglichkeit C):**
- W-I wird in drei Stufen gebaut, jede erst nach der vorigen: **A** gemessene Befunde (Befund-Karte B1 aus
  [`Voranalyse_G19_Dashboard_Bau_07_11.md`](Voranalyse_G19_Dashboard_Bau_07_11.md) §3) · **B** dazu Rückblick-Statistik je Lage und
  Asset, immer gegen Schnitt und Band · **C** dazu LLM-Aufbereitung (verdichten, ordnen, Änderungen, Gegenargument).
- Die **Bewertung** kommt nur aus A und B (gemessen); das LLM bereitet auf und urteilt **nicht** über die Zukunft — sein Teil
  bleibt als ungeprüft gekennzeichnet, Zahlen prüft ein Prüfer nach.
- Jede Stufe bekommt eine eigene Voranalyse und ein eigenes Ja; am NB ändert sich mit diesem Entscheid nichts.
- Nicht gewählt: A) nur gemessene Befunde; B) A plus Rückblick-Statistik ohne LLM.
- Offen, je eigene Frage: wann Stufe A gebaut wird (vor oder nach P2), Ausgabeort, Asset-Menge, Takt.

# E-188 · Scheideweg P1 W-I: Stufe A (Befund-Karte) wird nach P2 gebaut (24.11.2026)

Nutzer 24.11.: *„deine empfehlung bitte“* → Möglichkeit 1 · Anlass: E-187, offene Frage „wann Stufe A gebaut wird“.

**Entschieden (1 von 3):**
- Stufe A wird **nach P2** (Signal-Landkarte Strategie × Phase × Asset-Klasse) gebaut; ihr Strang-Raster übernimmt die Landkarte
  statt der vier Stränge aus [`Voranalyse_G19_Dashboard_Bau_07_11.md`](Voranalyse_G19_Dashboard_Bau_07_11.md) §3.1.
- Stufe A geht erst **zusammen mit Stufe B** ans NB (am 07.11. zurückgestellt, weil Befund-Verweise ohne Bewertung nicht helfen).
- Nicht gewählt: 2) jetzt im G19-Raster bauen (Umbau nach P2 wahrscheinlich); 3) erst nach P2–P7 bauen (W-I hängt nicht am Grundsatz).

# E-189 · Scheideweg P2: L1 Hebel-Ausstieg TP/SL gepaart als W-XII vorgemerkt, L2 Short zurückgestellt (24.11.2026)

Nutzer 24.11.: *„OK - ich persönlich würde short vorerst zurücksetzen - die echte Lücke ist SPOT über einen Zyklus bw. Bärenmarkt / Bullenmarkt (z.B. 4 Jahre) wobei Zyklus mit vorsicht zu geniesen ist.“*
· Anlass: Scheideweg-Voranalyse §10, P2 erste Frage (L1) — „OK“ auf die Empfehlung 1.

**Entschieden:**
- **L1** (Hebel-Ausstieg mit Ziel UND Stop gepaart, TP/SL wie bei Bitpanda) wird als **W-XII** vorgemerkt und im Grundsatz-Durchgang
  mit allen anderen Wegen gewichtet; keine Messung, keine Vorabfestlegung jetzt.
- **L2** (Short über den Einstieg hinaus, je Klasse) wird **zurückgestellt** — kein W-Weg, keine Messung; wieder vorlegen erst, wenn
  der Nutzer es aufruft.
- Neu eingebracht vom Nutzer: **Spot über einen ganzen Zyklus** (Bär und Bulle, ~4 Jahre) als die eigentliche Lücke, mit dem Vorbehalt
  „Zyklus mit Vorsicht“ — Befundlage und Fassung als **L5** in Scheideweg-Voranalyse §11.
- Nicht gewählt für L1: sofort Voranalyse; nicht aufnehmen.

# E-190 · Scheideweg P2: L5 Spot über einen Zyklus als W-XIII „Zyklusprobe Spot“ vorgemerkt (24.11.2026)

Nutzer 24.11.: *„Als W-XIII vormerken“* · Anlass: Scheideweg-Voranalyse §11 (L5), Empfehlung 1.

**Entschieden (1 von 3):**
- **W-XIII „Zyklusprobe Spot“** wird vorgemerkt und im Grundsatz-Durchgang mit allen anderen Wegen gewichtet; keine Messung, keine
  Vorabfestlegung jetzt. Inhalt: (1) **B1 Mitnahme ×3 auf 2019–2022** (Altcoin-Saison 2021, Bär 2022) — für B1 ungesehene Jahre,
  also ein echter Test; (2) das **Spot-Gesamtsystem als ein Bestand** über einen Zyklus gegen 100 % BTC und gegen den Kern allein.
- Der Zyklus bleibt **nie Auslöser**, nur Fakt (Regel 1, E-132); geprüft wird Robustheit über die Phasen, keine Phasenerkennung.
- Nur vorwärts prüfbar und nicht Teil von W-XIII: B1-Stufe je Phase, K1 im ETF-Markt, Alt-Zyklus E3.
- Nicht gewählt: sofort Voranalyse; nicht aufnehmen.

# E-191 · Scheideweg P2: L3 Hebel je Altcoin-Klasse H/M/S als W-XIV vorgemerkt (24.11.2026)

Nutzer 24.11.: *„ja bitte vormerken“* · Anlass: Scheideweg-Voranalyse §12 (L3), Empfehlung 1.

**Entschieden (1 von 3):**
- **W-XIV „Hebel je Altcoin-Klasse H/M/S“** wird vorgemerkt und im Grundsatz-Durchgang mit allen anderen Wegen gewichtet; keine
  Messung, keine Vorabfestlegung jetzt.
- Bedingungen für eine spätere Messung (aus §12): Klasse aus **zeitrichtigem** CMC-Rang (E-151), dreifaches Testen vorab festlegen,
  2024–26 ist gepoolt gesehen (eher Beschreibung). Messbar: Top 30 allein 1.466 Einstiege, MDE 24 h 0,60 Pp.
- Nicht gewählt: sofort Voranalyse; zurückstellen wie Short.

# E-192 · Scheideweg P2: L4 Ereignis-Ausstieg als W-XV vorgemerkt (24.11.2026)

Nutzer 24.11.: *„Als W-XV vormerken“* · Anlass: Scheideweg-Voranalyse §13 (L4), Empfehlung 1.

**Entschieden (1 von 3):**
- **W-XV „Ereignis-Ausstieg“** wird vorgemerkt und im Grundsatz-Durchgang mit allen anderen Wegen gewichtet; keine Messung, keine
  Vorabfestlegung jetzt. Inhalt (§13, alle nie gemessen, mit freien Daten messbar): (1) Delisting-/Monitoring-Ankündigung → gehaltenen
  Coin verkaufen; (2) Futures-Start als Spot-Ausstieg über 30 T auf den ungesehenen Jahren 2020–2023 (R-R11); (3) B3 außerhalb der
  Stichprobe (Upbit ab 10/2017); (4) Hebel: offene Position vor CPI/FOMC schließen oder verkleinern, gemessen gegen das Risiko (nahe E-178). *Nachtrag 26.11.: Punkt 4 geht in W-IV auf (E-196).*
- B3 (E-103) läuft unverändert weiter; Punkt 3 prüft nur nach.
- Ehrlich vorab: 1 und 3 sind Schutz des Bestands, nicht Potential; 4 dient dem Risiko.
- Damit ist **P2 (Signal-Landkarte) abgeschlossen**: L1 W-XII, L2 zurückgestellt, L3 W-XIV, L4 W-XV, L5 W-XIII. Nächster Punkt P3 W-XI.
- Nicht gewählt: sofort Voranalyse; zurückstellen.

*(**E-285** (17.12.): Punkt 4 als Teil von W-IV anwendbar, sobald es trägt.)*

# E-193 · Scheideweg P3: W-XI geht mit festgelegtem Prüfweg Q5 je Wert in den Grundsatz-Durchgang (25.11.2026)

Nutzer 25.11.: *„1 Prüfweg Q5 festlegen“* · Anlass: Scheideweg-Voranalyse §14 (P3 W-XI im Detail), Empfehlung 1.

**Entschieden (1 von 3):**
- **W-XI „Trendzustand als Drift-Information“** geht als **messbare Option** in den Grundsatz-Durchgang; keine Messung, keine
  Vorabfestlegung jetzt.
- **Prüfweg festgelegt:** (a) **Q5 je Wert** (506 übrige Altcoins inkl. eingestellter, Formen F2/F3/B2/B3 wie Vorabf. Trendfilter §4,
  keine neue Form). Vorher **Positivkontrolle für den Rang des Endvermögens** bauen (gibt es bisher für keinen Teil); erreicht sie die
  Stufe nicht, ist der Weg nicht entscheidbar und das echte Ergebnis wird nicht angesehen. Zielgröße vorab: Rang des Endvermögens bzw.
  Mittelwert-Teil gegen Verschiebungen (Eichung `data/_trendfilter/ev_eichung_*`); Vergleich gegen Zufall **und** Halten/festen Anteil;
  **ab 2023 gesondert** ausgewiesen.
- Die gesperrte Reserve (SOL, Q4 F2/B2, Q5 je Wert) bleibt **für diesen Weg vorgesehen** und weiter gesperrt — nur einmal verwendbar.
- Offen gelegt: neue Assets, keine neuen Jahre (gleicher Markt wie BTC/ETH); bei BTC spricht der Messfokus ab 2023 eher dagegen.
  Der Hebel-Bezug bleibt eine eigene, nie gestellte Frage.
- Nicht gewählt: 2) nur vorwärts am NB; 3) zurückstellen.
*(Nachtrag 16.12., Lesart: W-XI beim Bau einem Spot-Alt-Typ zuzuordnen; ob Q5 oder der Typ-Maßstab urteilt, entscheidet eine eigene Vorlage, bis dahin gilt E-193 — **E-268**.)*

# E-194 · Scheideweg P4: W-VII entfällt als eigener Weg, 2025 auf gpt-oss bleibt als zweiter Weg reserviert (25.11.2026)

Nutzer 25.11.: *„was ist deine empfehllung -der lange LLM prüfeitraum schreckt mich ab“* → Empfehlung 1 → *„Ja, Möglichkeit 1
eintragen prüfen gegenprüfen“* · Anlass: Scheideweg-Voranalyse §15 (P4 W-VII im Detail).

**Entschieden (1 von 3):**
- **W-VII** („Stufe 5 auch für das Nicht-Trennbare“) **entfällt als eigener Weg** — kein Groq-Lauf auf 2025 für S1, S7 oder Stufe 3,
  keine Modellprobe. Gründe (§15): 2025 auf gpt-oss wäre eine **zweite Messung**, keine zusätzlichen Blöcke (Messplan §3, Vorabf. §1.4);
  der Engpass ist Information über das Asset und Rolle (U2/U3), nicht Stichprobe oder Zeitraum — ein anderes Modell bekäme
  dieselbe Information; ≈ 37–50 Tage Groq (ohne A4) bei geringer Aussicht.
- **Reserviert:** 2025 auf gpt-oss bleibt der **zweite Weg** (Messplan-Absicht) für eine **künftige** Rolle, die auf 2026 etwas zeigt —
  nur mit eigener Vorabfestlegung, vorheriger Positivkontrolle des Wissensstands (gpt-oss-120b bisher ungeprüft), Vorprüfung mit
  Abbruchregel (E-174) und eigenem Ja.
- **Offen vermerkt, nicht widerlegt:** U4 (Modell) und U7 (Zeitraum/Regime) für G7 bleiben ungeprüft.
- Nicht gewählt: 2) enge Modellprobe U4 (≈ 960 Aufrufe, ≈ 2,5 Wochen Groq); 3) W-VII wie in Vorabf. §4.1 (≈ 37–50 Tage Groq).

# E-195 · Scheideweg P5: W-VI entfällt, die Regel „nur kostenfrei“ bleibt; W-XVI Vorwärtsprotokolle und W-XVII Quellenprüfung vorgemerkt (26.11.2026)

Nutzer 25.11.: *„Du kannst den punkt vorlegen - aber eine Grundregel des Projektes ist ohne konstenpflichtige Daten zu arbeiten.“* →
Vorlage mit Empfehlung 3 → Nutzer 26.11.: *„3 XVI + XVII“* · Anlass: Scheideweg-Voranalyse §16 (P5 W-VI im Detail).

**Entschieden (3 von 3):**
- **W-VI** („bezahlte Daten zulassen“, E-155 c) **entfällt** — die Projektregel *nur kostenfrei* bleibt. Kostenpflichtige Quellen
  (Freigabekalender, Liquidationshistorie, Börsenbestände, Social X) nur als *„existiert, entfällt (Regel)“*.
- **W-XVI Vorwärtsprotokolle vorgemerkt:** K4 Liquidationen (Binance `!forceOrder@arr`), Upbit-Warnmerkmale, K5 Nachrichtenaufkommen
  als Zahl, Börsenbestände (CoinMetrics Community) mit eigenen Stichtags-Abzügen. **Nichts wird jetzt gebaut**; Bau erst nach dem
  Grundsatzentscheid, je Protokoll mit NB-Probe samt Lückenquote und eigenem Ja; Aussage nach Messnorm frühestens ≈ 300 Tage nach
  Bau (nicht vor Herbst 2027), nur für ein Regime. K4 sitzt in einer TN-Zelle (Hebel Long · Einstieg) → nur mit Vorabfestlegung (E-155).
- **W-XVII Quellenprüfung vorgemerkt:** Reddit über Arctic Shift und Freigaben aus der Git-Historie der offenen DefiLlama-Adapter —
  laut Inventar frei (Arctic Shift [S], rückwirkend ab 2005, ohne Verfügbarkeitszusage; Adapter-Historie nur „ggf.“ [U]), **beide nie geprüft**. Erst Voranalyse (Verfügbarkeit, Abdeckung, Zeitrichtigkeit, ohne
  Download); Messung nur mit eigener Vorabfestlegung und eigenem Ja. Literatur: Freigaben mittel (Meide-/Verkaufsseite),
  Aufmerksamkeit gegenläufig.
- **Vorbehalt vermerkt:** das W-II-Ergebnis *„keine freie, rückwirkend messbare Quelle mehr“* gilt bis zu W-XVII nur mit Vorbehalt.
- **Unberührt:** E-108 Verwässerung läuft weiter (volle Messung ab 10/2027).
- Nicht gewählt: 1) nichts vormerken; 2) nur W-XVI.

**Betrieb unverändert.** Nächster Punkt **P6 W-III/W-IV**.

*(W-XVI in der Zeile Hebel Long: **nicht** eingestuft, **E-249** — MH5 (Mitschreiben der Liquidationen Muss) nicht gewählt; es bleibt bei Bau nach dem Grundsatz mit NB-Probe und eigenem Ja.)*

# E-196 · Scheideweg P6: W-III entfällt; W-IV als Risikoweg vorgemerkt, zusammengelegt mit W-XV Punkt 4 (26.11.2026)

Nutzer 26.11.: *„W-III/W-IV vorlegen“* → Vorlage mit Empfehlung 2 → *„2 Risikoweg vormerken“* · Anlass: Scheideweg-Voranalyse §17
(P6 W-III/W-IV im Detail, gegengeprüft: drei Schlüsse des ersten Entwurfs berichtigt).

**Entschieden (2 von 3):**
- **W-III** („wann überhaupt long“ aus der Marktlage) **entfällt**: im Hebel-Teil mit der langsamen Lage **nicht entscheidbar**
  (E-133, E-147/E-151, E-136, 2.599 — Grenze ist die Zahl der Regimewechsel); im Spot-Teil **gemessen, nicht trennbar** (E-126 M-A
  Teil B, Trendfilter 20.11. B2/B3), der Rest liegt in **W-XI**; die schnellen 0c-Zustände als absolutes Timing bleiben durch die
  stehende Regel *nicht den Markt messen, sondern Beiträge je Asset* (Vorgabe 25.09.; M1-3/E-133) und F-B gesperrt. E-133 und F-B bleiben.
- **W-IV „Risikobremse aus schnellen Zuständen und Terminen“ vorgemerkt** (abgegrenzt von O53 *Makro als Risiko-Bremse*, nicht belegt) — als **Risiko**frage, nicht als Ertragsfrage: Hebelstufe oder offene Position an Tagen mit
  ungünstigem schnellem Marktzustand (Funding/Carry und weitere schnelle 0c-Zustände) **und** an Terminen (CPI/FOMC) senken bzw.
  schließen. Zielgröße: Rückgang/Liquidationsnähe **nach Abzug der ATR-Fortschreibung** (wie O53). **W-XV Punkt 4** (Hebel vor
  CPI/FOMC) geht darin auf; W-XV behält die Punkte 1–3.
- **F-B bleibt unberührt**, bis ein Befund vorliegt. Eine **Messung** ist ohne Änderung von F-B zulässig (eigene Vorabfestlegung,
  zweiseitig, Selbsttest, eigenes Ja) — das lockert Scheideweg §4.1 W-IV („nur, wenn F-B geändert wird“) für die Messung; die
  **Anwendung** im Betrieb bräuchte weiter eine ausdrückliche Änderung von F-B. Nichts wird jetzt gemessen.
- **Aussicht gemischt:** dagegen O53 (*„die ATR trägt das Makro schon mit“*), 2.681, S1 verkehrt auf `tief_s`, P-U5, Trendfilter
  §17.2; dafür 0c-Funding (2 von 3 Epochen), O53-Tendenz „Gesamt kurz“ (p 0,013, ab 2024 nicht), E-158-Richtung (schwach: eigene ATR, nicht Markt), 2.681 offen
  (3) Funding/Carry nie gemessen.
- Nicht gewählt: 1) beide entfallen; 3) F-B jetzt öffnen und W-IV messen.

**Betrieb unverändert.** Nächster Punkt **P7 W-V**.

*(Platz für W-IV: die Zeile Hebel Long hat Ziel „Signal“ auch in der Spalte Führung, **E-247** (Zuordnung zur Führung: Lesart §27.21) — die **Anwendung** braucht weiter eine Änderung von F-B; gemessen wird nicht in P2 (E-216), W-IV liegt im Rückstand des künftigen Systems (E-206/E-216).)*
*(Nachtrag 16.12.: W-IV ist der Hebel-Kandidat für den Platz Risiko quer (S-5) — **E-271**.)*

*(**E-284** (17.12.): W-IV ist anwendbar, sobald es trägt (Risikoseite folgt der Ereignisroute, nie aus dem Dauerzustand); vor dem Termin → F3.2.)*

*(**E-285** (17.12.): W-XV Punkt 4 (vor CPI/FOMC senken) ist als Teil von W-IV anwendbar, sobald es trägt.)*

# E-197 · Scheideweg P7: W-V entfällt, Haltepunkt im Grundsatzentscheid; neuer Punkt P8 „eigene Strategien“; Dashboard mit Mail als Mindestziel (28.11.2026)

Nutzer 28.11.: *„einen guten haltepunkt zu finden ist ebenfalls sehr schwer - ja eher 2. und ich glaube unsere Möglichkeiten was Strategien betrifft sind noch nicht ausgereizt. Wir haben derzeit auf existierende Strategien und literatur aufgebaut ohne dein potential vollständig auszuschöpfen. 1. prüfen welche Möglichkeiten hast du „eigene Strategien“ zu erfinden. 2. Das Dashboard als Funktionalität und mit eMail Information und mit/ohne LLM Bewertung wäre das Minimum das wir schaffen sollten.“* · Anlass: Scheideweg-Voranalyse §18 (P7 W-V im Detail, gegengeprüft: sechs Sachfehler des
ersten Entwurfs berichtigt).

**Entschieden (2 von 4), dazu zwei Vorgaben:**
- **W-V entfällt als Weg.** Im **Grundsatzentscheid** wird ein **Haltepunkt** festgelegt; am Halt gilt: Ursachenanalyse → Lösung
  (Fassung n+1) → erst dann Einfrieren als Möglichkeit, Entscheid beim Nutzer (Vorgabe 25.10.: kein Abbruch ohne Ursache und
  Lösungssuche). ⚠️ Nutzer: *ein guter Haltepunkt ist sehr schwer zu finden* — **wie** der Halt aussieht (nach welchen Wegen, woran
  erkennbar), wird im Grundsatzentscheid erarbeitet und vorgelegt, nicht hier festgelegt.
- **Neuer Punkt P8 „eigene Strategien“ vor dem Grundsatzentscheid** (Vorgabe 17.11.: alle Optionen, neue einbringen): Voranalyse,
  welche Möglichkeiten es gibt, **eigene** Strategien zu erfinden, statt nur auf existierende Strategien und Literatur aufzubauen.
  Nutzer: die Möglichkeiten sind nicht ausgereizt.
- **Mindestziel Dashboard:** das Dashboard **als Funktion**, mit **Information per Mail** und **mit und ohne LLM-Bewertung**, ist
  das Minimum, das erreicht werden soll — unabhängig vom Ausgang der Signalwege. Es ist W-I (E-187/E-188: A Befund-Karte, B
  Rückblick-Statistik, C LLM-Aufbereitung); „ohne LLM“ heißt: A und B tragen das Dashboard allein, C kommt hinzu. Der Bauzeitpunkt
  bleibt nach E-188 (Stufe A nach P2, NB erst mit Stufe B) — Stufe A ist seit P2 (24.11.) fällig und noch nicht gebaut.
- Nicht gewählt: 1) W-V entfällt ohne Halt; 3) Prüfblock aus der REGEL0-Mail (bleibt als *„trennt nicht“* gekennzeichnet, Ablösung
  stufenweise über W-I Stufe C, Nutzer 28.10.); 4) jetzt einfrieren.

**Betrieb unverändert.** Nächster Punkt **P8 eigene Strategien**, danach der Grundsatzentscheid (mit Haltepunkt).

# E-198 · Scheideweg P8: W-XVIII „eigene Strategien“ vorgemerkt, Ideenkatalog vor dem Grundsatzentscheid (28.11.2026)

Nutzer 28.11.: *„1 Katalog vor Grundsatz“* · Anlass: Scheideweg-Voranalyse §19 (P8 im Detail, gegengeprüft: sechs Sachfehler des
ersten Entwurfs berichtigt).

**Entschieden (1 von 4):**
- **W-XVIII „eigene Strategien“ vorgemerkt.** Vor dem Grundsatzentscheid entsteht ein **Katalog** von 20–40 Ideen aus E1 (Mechanismus
  zuerst), E2 (auf dem Getragenen aufbauen), E4 (Übertragung); E3 (Kombination, maschinell) nur aufgeführt. Je Idee: Mechanismus,
  Zelle (Strategie × Phase × Klasse), Daten und Zeitraum, Stand im Register, Prüfung gegen die vier Regeln, Aussicht.
- **Ohne Blick in die Daten**, nichts gemessen. Der Katalog geht als ein Weg in den Grundsatzentscheid (samt Haltepunkt, E-197);
  **gemessen wird erst danach**, je gewählter Idee mit Vorabfestlegung (zweiseitig), Selbsttest, genau einmal, Holm über die Familie.
- Für alle Stränge (Hebel und Spot); die Umsetzung bleibt an E-169 gebunden.
- W-I Stufe A (Mindestziel, E-197) hängt nicht daran und kann unabhängig gebaut werden (E-188).
- Nicht gewählt: 2) Katalog nur Hebel; 3) Katalog nach dem Grundsatz; 4) nicht vormerken.

**Betrieb unverändert.** Nächster Schritt: der Katalog (Scheideweg-Voranalyse §20), danach der Grundsatzentscheid.
*(**E-264** (15.12.): K reiht Katalog-Kandidaten nach Ziel-Lücken; Kombination nur nach E1/E2, E3 bleibt aufgeführt.)*
*(**E-265** (16.12.): Katalog-Ideen bekommen vor der Messung eine Machbarkeitszeile; in K nur aus der Datenlage der Quelle (Daten und Zeitraum), ohne Blick in die Werte.)*

# E-199 · Scheideweg, Teilentscheid REGEL0 (§3.4): R-a unverändert mit Wiedervorlage im Grundsatzentscheid (28.11.2026)

Nutzer 28.11.: *„ok bin mir nihct sicher - also 1. Wiedervorlage - nur meine Meinung dazu ohne „REGEL0 Führung also wann macht diese sinn anzuwenden“ ist diese als Signal zu riskant bzw. wirkungslos, u.U: kann man diese Verbessern oder die Signale und Regel0 werden durch ein anderes System ersetzt.“* · Anlass: Vorabfestlegung Scheideweg §3.4 (*„In Fall 4 wird R-a gegen R-b neu vorgelegt“*),
Scheideweg-Voranalyse §21 (gegengeprüft: acht Sachfehler, Empfehlung von R-b auf R-a gekippt).

**Entschieden (1 von 4):**
- **REGEL0 läuft unverändert** (Mails mit offen genannter Belegstufe, LLM-Prüfblock, Protokolle, Messarme, Erinnerungen).
- **Wiedervorlage im Grundsatzentscheid.** Dort wird mit der **Nutzermeinung** vorgelegt: *ohne „REGEL0-Führung“ — wann sie
  anzuwenden ist — ist sie als Signal zu riskant bzw. wirkungslos*; drei Äste: (a) **Führung/Anwendungsbedingung** („wann“),
  (b) **verbessern** (W-XII Ziel/Stop gepaart, W-XIV je Klasse, W-XV Ereignis-Ausstieg, W-XVIII F3), (c) **ersetzen** durch ein
  anderes System. Das entspricht der Kernaussage vom 06.11. (*mehrere Regeln je Lage statt einer starren*, Zielbild G18, E-169/E-170).
- **Fakten zur Frage „wann“, für die Wiedervorlage festgehalten:** In der Referenz gewinnt REGEL0 **nur an marktweiten Signaltagen**
  (21–60 Signale +0,31 %, über 60 +0,76 % je Handel; an ruhigen Tagen −1,97 % bzw. −0,50 %) — aber in der **langen** Fassung (Historie
  ab 2019) liegt die Höhe tiefer (21–60 −0,31 %, über 60 +0,08 %, netto; *Verlauf hält — siehe Berichtigung unten*; `Voranalyse_REGEL0_Robustheit_24_10.md`, Tabelle *Signale am Tag*). Die
  Spur **K-b marktweite Tage** (Bilanz Gesamt B.6) verlangt einen Test nur auf 2020–23 und eine Definition des „breiten Tags“, die
  **nicht** aus REGEL0 kommt. Eine Anwendungsbedingung aus der **Marktlage** bleibt durch F-B gesperrt; F-B erlaubt die Wahl aus
  **neuer** Information (Tageszustand der Sichten, Ereignisse je Asset, E-170) — die in G7/M1 bisher nicht trug.
- Der **Hebel-Schalter je Asset** in der GUI bleibt dem Nutzer jederzeit (ohne Bau, umkehrbar).
- Nicht gewählt: 2) R-a+ (Vorbehalt in den Betreff, im Kern Option A von E-140); 3) R-b Mails aus (Regelfrage *Signale erst nach
  der ganzen Kette* wäre zuerst zu klären gewesen); 4) R-c ganz aus (nicht ohne Umbau).

**Berichtigung 28.11. (Nutzer: *„finde deine Bewertung mit den Signalen 60 trägt ab 2019 nicht - das ist der falsche Schluss, warum
trägt dieser nihct mehr?“*):** Der Schluss oben *„in der langen Fassung hält das nicht“* war **falsch**, zweifach:
- **Der Verlauf hält in beiden Fassungen:** je mehr Signale am Tag, desto besser — Referenz −1,97 / −0,50 / +0,31 / +0,76 %, lang
  −1,60 / −0,57 / −0,31 / +0,08 % (1–5 / 6–20 / 21–60 / über 60 Signale). Nicht gehalten hat nur die **absolute Höhe** der Referenz.
- **Die Zahlen sind netto nach 0,48 % Kosten** (Robustheit §3.4) — die Bewertung ist nach Regel 2 **brutto**: lang dann −1,12 / −0,09 /
  +0,17 / +0,56 %.
- **Warum die Höhe abweicht** (E-138/E-139): an denselben Tagen nimmt die Referenz **andere Coins** — die Reife-Regel ab dem Beginn der
  Terminmarktdaten bestimmt den Querschnitt; die Tage selbst sind dieselben.
- **Offen und messbar:** der Verlauf ist absolut, nicht gegen die **Drift** derselben Tage (marktweite Signaltage folgen auf breite
  Rückgänge) und nicht nach Tagesblöcken (46 Tage über 60 Signale, geballt). Die „REGEL0-Führung — wann anwenden“ ist damit eine
  **offene, messbare Spur**, nicht widerlegt (dazu K-b marktweite Tage, Bilanz Gesamt B.6).

**Betrieb unverändert.** Nächster Schritt: die Rahmenentscheidungen vor dem Grundsatz (versiegelte Prüfzeit, Sammler; §20.6), dann
die Grundsatz-Vorlage (Gesamtübersicht der Wege, Haltepunkt, Wiedervorlage REGEL0).

*(Leistungsliste: die Zeile Hebel Long hat Ziel „Signal“ in allen vier Spalten, **E-247**; wie REGEL0 dort heute steht (Heute-Stufe), bleibt Frage von **R**.)*
*(Liste für **R** ergänzt durch **E-248**: Stufe und Ausgabeort der 24-h- und der 72-h-Erinnerung sowie der Korrekturmail, mit der Signalmail.)*
*(Liste für **R** ergänzt durch **E-258**: die Bauregel (Reife ab echtem Handelsbeginn) ergibt auf REGEL0 Lauf A ohne Vorsprung — Lesart, Menge bestand; Deckung BTC/SOL in der Stunden-Messbasis erst ab 2023-09.)*
*(**E-264** (15.12.): REGEL0 bleibt bei R; ein Durchstich mit REGEL0 als Anfang von P3 (ZL2) wurde nicht gewählt.)*
*(Voranalyse R, 19.12.: marktweite Signaltage folgen auf zwei schwächere Tage, in den letzten Stunden davor steigt der Markt aber schon — die Nutzerbeobachtung aus E-266 ist belegt. „Wann anwenden“ ist rechenbar, aber ohne unverbrauchte Daten nicht zu belegen: zurückgestellt. `Voranalyse_R_REGEL0_19_12.md`.)*
*(**E-266** (16.12.), Nutzerhaltung für R: *„… das liefert Regel0 aktuell nicht“* — REGEL0 gilt dem Nutzer derzeit nicht als valider Einstieg; bleibt bei R.)*
*(Nutzerbegründung 16.12. zu **E-266**, für R: *„Meine Meinung hat einen grund, da diese ansclägt wenn der breite markt kurz anestiegen ist, bisher waren diese Einstiege meines erachtens nur blinde Einstiege nach dieser Regel und hätten kaum etwas gebracht.“* — Einordnung: deckt sich mit dem Fakt oben, dass marktweite Signaltage auf breite Rückgänge folgen und REGEL0 nur dort brutto im Plus liegt; ob das mehr ist als die Drift dieser Tage, ist die offene, messbare Spur K-b. Messung erst nach E-216, nicht in P2.)*

*(**E-283** (16.12.): Ast a — eine Anwendungsbedingung aus **Lage-Ereignissen** ist zulässig, nur über Öffnung E-156 und Reproduktion inkl. E-133 → R; aus dem Dauerzustand nicht.)*

# E-200 · Versiegelte Prüfzeit ab 01.12.2026 für alle Stränge; Inventur sofort; Entwicklung verblindet (A); Bewährung im Betrieb statt Wartefrist (B) (28.11.2026)

Nutzer 28.11.: *„ja 1. - können wir machen, vorher muss ich mit dir klären wie wir vorgehen sollen da DU offenbar die Daten kennst
A) warum kannst du die bereits gemessenen Daten nicht „blind“ neu verwenden und messen? B) Die Bestätigung im Betrieb können oder
müssen wir anders anlegen 15 Jahre oder sogar 1 Jahr macht keinen sinn aktuell. Du hast schon die korrekte Einstellung - absichern ja
aber keine Wartefristen u.U. kann man an der Entwicklung schon mitte 2027 etwas bewerten.“* → Klärung A/B → *„Ja, so eintragen“* ·
Anlass: Scheideweg-Voranalyse §23 (gegengeprüft: acht Sachfehler berichtigt).

**Entschieden (1 von 5), mit Klärung A und B:**
- **Stichtag 01.12.2026 00:00 UTC, für alle Stränge.** Daten ab Stichtag dienen **nicht** zum Erfinden, Einstellen oder Auswählen neuer
  Regeln oder Szenario-Modelle; nur zum **einen** bestätigenden Test einer vorab committeten Regel (Holm über alle Prüfzeit-Tests).
  Betrieb, Mails, Statusseite, Dashboard und Phasenbild nutzen die neuen Daten unverändert. Anker vor dem Stichtag gehören zur alten
  Zeit; ihre Ausgänge danach dürfen gelesen werden. Ein Fehlschlag auf der Prüfzeit **begrenzt den Geltungsbereich**, er widerruft
  keinen registrierten Befund (R-R11, andere Epoche). Grundgesamtheit wie die Messbasis (Archiv + REST, eingestellte Paare), nie die
  NB-Betriebskopie. Die W-XI-Reserve endet vor dem Stichtag und wird nicht doppelt verbraucht. Laufende Vorwärtsmessungen (M0/F-A,
  E-108, Makro 10/2027, K-1/A4-Schatten, W-XVI) werden je Messung vorab als ausgenommen oder freigegeben geführt; **REGEL0-nahe Regeln
  sind auf der Prüfzeit nicht blind** (M0 zeigt REGEL0 täglich).
- **Inventur-Prüfung sofort:** ein Suite-Paket durchsucht alle Datenbanken am Desktop nach Daten ab Stichtag ohne Marke `_pruefzeit`
  und meldet sie (sucht statt aufzuzählen). **Datenmarke und Leser-Riegel** (Muster `_nur_betrieb`, Riegel **nur am Messleser**, 2.528,
  nie an Hole-Wegen oder am NB) folgen **vor der ersten Messung** auf der Prüfzeit, mit eigenem Ja.
- **A — Entwicklung verblindet:** Grund: verbraucht wird nicht das Datum, sondern die **Unabhängigkeit** zwischen Erfinder und Prüfdaten
  — mein Vorwissen (Kursgeschichte bis ≈ Mitte 2026) hängt an **Namen und Kalenderdaten**, das Projekt-Vorwissen an der Zahl der
  Versuche. Neue Regeln werden deshalb auf **verblindeten** Daten entwickelt (Kennungen statt Namen, relative Zeit statt Datum,
  Renditen statt Kurse, Zeitblöcke gemischt), dann committet und **einmal** auf den echten Daten gemessen (Selbsttest, Holm). Mit
  **Kontaminationsprobe** nach dem Muster N4/P-A (erkenne ich Asset oder Zeitraum aus der verblindeten Eingabe → Verblindung gebrochen).
  Grenze: Ideen, deren Kern ein Kalenderdatum ist (Marktlage, Termine), sind nicht verblindbar → andere Assetklassen, Ereignisse,
  Prüfzeit. Bau mit eigener Voranalyse und eigenem Ja.
- **B — Bewährung statt Wartefrist:** Die Umsetzung **wartet nicht** auf die Prüfzeit; sie hängt am Befund (verblindet entwickelt) und am
  Desktop-Nachweis der ganzen Kette. Im Betrieb gilt eine **Bewährung**: vorab ein **Erwartungsband** aus der Messung (Trefferquote,
  mittleres Ergebnis, Rückgang), ein **Stoppkriterium** (klar unter dem Band nach festgelegten Blöcken → abschalten oder zurückstufen),
  **monatliche Zwischenstände** auf der Statusseite und eine **Zwischenbilanz Mitte 2027** (Hebel ≈ 14 Blöcke): „im erwarteten Band“
  oder „klar darunter“ — früh **widerlegen** ja, früh **beweisen** nein. Der volle Befund nach Messnorm folgt, wenn die Blöcke reichen;
  bis dahin heißt eine Regel „im Betrieb bewährt bis …“. Für Spot mit langen Horizonten kürzere Zwischengrößen (z. B. 20 T gegen gleich
  große Zufallsauswahl). Damit ist die Zwei-Jahres-Regel (Nutzer 18.10.) eingehalten.
- Nicht gewählt: 2) nur Hebel; 3) rollierend je Regel; 4) nur Vereinbarung; 5) keine Prüfzeit.

**Gebaut 28.11. (Nutzer: *„prüfen und gegenprüfen“*):** `siegelzeit.py` + Suite-Paket **`Siegelzeit`**. ⚠️ **Name:** im Text bleibt
„versiegelte Prüfzeit“, im Code **Siegelzeit** (Marke **`_siegelzeit`**), weil „Prüfzeit“ im Befundregister schon den zurückgehaltenen
Zeitraum früherer Messungen bezeichnet (2.675). Die Inventur **durchsucht** das Projekt nach SQLite-Dateien (am Dateikopf erkannt, nicht an
der Endung) und meldet jede mit Werten ab dem Stichtag ohne Marke; gezählt werden nur Werte bis **heute** (eine Beobachtung liegt nie in
der Zukunft), Plan-/Zielspalten nie, `bekannt_ab` (auf den Abrufzeitpunkt begrenzt) vor dem Datum, Abrufzeiten nur bei Momentaufnahmen.
Erste Inventur fand fünf **Fehlalarme** (Halte-Zieldatum, Terminkalender bis 2027) → Regeln oben. **Gegenprüfung** (zweite Instanz, ≈ 40
Gegenbeispiele an Wegwerf-DBs): vier Muss-Punkte — `immutable` liest kein `-wal` (→ Datei gilt dann als **unvollständig**), englische
und weitere Zeitspalten fehlten, Suche nur nach `*.db`, zwei Selbsttests waren **immer grün** — alle behoben; dazu Preis-Spalten,
µs/ns, `DD.MM.YYYY`, Epoche als Text, `try` je Tabelle, `markiere()` mit Schutz. **Nachprüfung** derselben Instanz (Mutationstests):
drei neue Muss-Punkte — meine Textbedingung hob die Grenze „bis heute“ auf und **verdeckte** echte Beobachtungen bei gemischten Werten
(jetzt je Textform eine eigene Abfrage; Mutationstest belegt die Grenze), die Desktop-Betriebs-DB wäre ab 01.12. dauerhaft rot gewesen
(jetzt **Auskunft**, nie markierbar), `--voll` lieferte ein falsches Grün — alle behoben; dazu Abrufspalte nur als Zeitpunkt, `markiere()`
nur auf bestehende SQLite-Dateien. **Paket: 40 Prüfungen grün**, mit Gegenproben (-wal, Kürzung/Volllauf, Betriebs-DB, Seiteneffekt über
dieselbe Vergleichsfunktion, Generalprobe auf echten Daten mit Probe-Stichtag heute − 40 T: 19 Dateien gemeldet). Durchsucht: 109 SQLite-Dateien in ≈ 13 s;
Befund heute: **keine** Datei mit Daten ab dem Stichtag; Hinweis: vier liegengebliebene Rollback-Journale in `data/_teile/`.
**Grenzen** (im Modulkopf): nur SQLite (Rohdateien unter `data/` als Auskunft), Austauschordner nicht durchsucht (Streaming; NB-Kopien
tragen dort zu Recht Betriebsdaten), große Tabellen nur die jüngsten 200.000 Zeilen (`--voll` liest alles, ≈ 3 min). **Wird die Suite
nach dem 01.12. rot:** Messkopie → `markiere(pfad, grund)` (nie Produktions-DB, nie NB), sonst die Daten nicht laden.

**Betrieb unverändert.** Nächster Schritt: Commit vor dem Stichtag, dann die Voranalyse W-XIX (Marktlage außerhalb Krypto, §22), dann der
Grundsatz.

*(Bewährung als Baustein: **E-249** — Erfolgsmessung und Bewährung **je neuer Regel** sind Muss der Zeile Hebel Long; ob REGEL0 eine Bewährung bekommt, entscheidet **R**.)*
*(Hebel Short, solange nicht ausführbar: **E-252** — bewähren kann sich nur der Messstand, monatlich als Zusammenfassung auf der Statusseite; Beginn erst mit einem Erwartungsband aus der Messung.)*
*(Formenprobe nach **E-257**: nur auf Daten vor dem Stichtag, Regeltyp verblindet nach A; ein Vermerk „schließt Form X bis Größe Y nicht ein“ begrenzt den Geltungsbereich wie hier, widerruft nicht. Die Bewährung im Betrieb (B) kommt ins Maßstab-Register, Status „entschieden, nicht gebaut“.)*
*(Invarianzprobe nach **E-258**: nur Daten vor dem Stichtag, Ausgabe nur Gleichheitsmaße — keine Signallisten mit Datum, wie A.)*
*(**E-264** (15.12.): neue Kandidaten aus K werden verblindet entwickelt, soweit verblindbar (A; sonst nach der Grenze dort), und bewähren sich im Betrieb (B).)*
*(Nachtrag 16.12.: Bewährung nach B auch für lange Spot-Alt-Regeln — „Signal (lang, in Bewährung)“ bis zum Bestätigungstest — **E-269**.)*

# E-201 · YouTube-Transkripte: Weg 1 (Data API + Gemini) gewählt, Bau und Messung gesperrt bis Rechtslage und Treue geklärt sind (28.11.2026)

Nutzer 28.11.: *„ok 1 - den schlüssel und das kontingent solltest du kennen afaik. Das mit der Rechtsprüfung bzw. inhaltlichen Prüfung macht mich unsicher. Das sollte vollständig klar sein bevor wir etwas bauen oder messen. Die Transkripte sind nur für meine Verwendung und sind doch öffenlich für alle nutzer verwendbar das ist mir auch nicht klar wo die abgrenzung hier ist.“* · Anlass: Scheideweg-Voranalyse §24 (Weg, Proben, Gegenprüfung) und §24.7 (Schlüssel, Kontingent, Rechtslage).

**Entschieden:**
- **Weg 1**: Sammler mit YouTube Data API (Liste, Dauer, Filter) und Gemini-API (Transkript per YouTube-Link) für Benjamin Cowen
  (`UCRvqjQPSeaWn-uEx-w0XOIg`), Finanzmarktwelt (`UCsekpwdMv9PBCOftuuKncfw`), Balthasar Becker (`UC0J2k12Zbs_tf-f7WxVhYZg`).
- **Gesperrt, bis vollständig geklärt** (Nutzer: *„Das sollte vollständig klar sein bevor wir etwas bauen oder messen“*):
  (1) **Rechtslage** — Urheberrecht (§ 42h Abs. 6 UrhG trägt am besten), YouTube-Bedingungen, Data-API-Regeln (30 Tage), Gemini-Bedingungen;
  (2) **inhaltliche Treue** — Stichprobe durch den Nutzer (drei Minuten anhören oder mit dem YouTube-Transkript vergleichen);
  (3) **Kontingent am NB-Schlüssel** belegt; (4) **YouTube-Schlüssel** angelegt (Konto-Schritt des Nutzers; der Gemini-Schlüssel öffnet die
  Data API nicht).
- **Fund mit Projektweite:** die Gemini-Zusatzbedingungen (Fassung 12/2025) nennen *„not for consumer use“* und für den EWR *„only Paid
  Services when making API Clients available to users“* — das betrifft **alle** kostenlosen Gemini-Nutzungen des Projekts, nicht nur
  YouTube; zur eigenen Klärung vorgemerkt.
- Nicht gewählt: 2) nur RSS; 3) nur Desktop; 4) zurückstellen.

**Betrieb unverändert.** Nächster Schritt: Weg der Klärung festlegen (Erlaubnis der Kanalbetreiber, anwaltliche Prüfung, Gestaltung).

# E-202 · LLM-Prüfblock der REGEL0-Mail stillgelegt bis zu einem Ersatz der LLM-Nutzung (28.11.2026)

Nutzer 28.11.: *„ich kann fast alle Punkte nachvollziehen und finde diese ok; Wenn rechtlich keine Probleme zu erwarten sind wäre der Gemini Weg somit defakto legal wenn es keine Regelung gibt und jene Regeln die gelten sprechen nicht gegen das vorhaben - wenn ich das so richtig verstanden habe ? oder? 1. Was bedeutet gemini aus Regel0 - wenn diese nicht trägt kannst du diese vorerst ebenfalls stillegen bis wir einen ersatz für die LLM Nutzung haben z.B. YT. 2. Ein manueller Aufruf von Gemini kommt nicht in Frage dazu zahle ich nicht 100€ pro monat für Claude also deine Leistung. Die YT Transkription soll keinen Text zusammenfassen sondern aus den Videos lernen und seine Analysen und bewertungen durchführen 3. Gibt es noch rechtlich kritische Dinge oder ist alles geklärt für unsere Nutzung, was ist offen?“ — dazu: *„guter punkt - prüfe auch die LLM Fallbacks und modelle ZAI etc.“** · Anlass: Rechtslage-Dokument `Rechtslage_KI_Dienste_YouTube_28_11.docx` (Gemini-Klausel „not for consumer
use“ unklar), Prüfblock gemessen „trennt nicht“ (N5).

**Entschieden:**
- **Prüfblock aus:** `Basisinfos/regel0_llm.yaml` `mail_block: false` und `schatten: false` → `background._regel0_mails` übergibt
  `pruefung=None`; im REGEL0-Betrieb wird **Gemini nicht mehr gefragt**, die Signalmail kommt ohne Block. Wirkt mit dem **nächsten
  NB-Pull** (NB-Kontrolle **K-LLM-AUS-1**). Die Suite prüft den Zustand (Paket Regel0Betrieb, 86 grün).
- **Bis zu einem Ersatz** der LLM-Nutzung (z. B. YouTube-Wissen, E-201) — E-197 („Prüfblock bleibt, stufenweise Ablösung über W-I C“)
  ist damit für den Prüfblock überholt.
- **Ausweichwege geprüft** (Code + NB-Export 19.11.): im Betrieb ruft seit Ende Oktober **nur** der Prüfblock ein LLM auf
  (`gemini-3.5-flash-lite`); Z.ai, Mistral, OpenRouter, Groq stehen seit Anfang Oktober auf 0. Die Ausweichkette der alten Kette
  (`rollen_job.KETTE`: Gemini 3.1 → Gemini 3.5 → OpenRouter → Groq) ist durch `ALTE_KETTE_STILLGELEGT = True` (Code-Konstante, E-164/E-166)
  gesperrt; Kategorie-Synthese/-Vorschläge ruhen mit `thesen_pausiert`; Marktscan hängt an `config.yaml marktscan.aktiv` (am NB laut Export
  ohne Aufrufe); Mistral ist aus Marktscan und Synthese seit 08/2026 entfernt. ➤ Nach dem Pull ruft der NB **kein** LLM mehr auf.
- **Mistral und xAI** nicht mehr verwenden (Rechtslage ROT); ihre Schlüssel liegen noch in `.env` (Nutzer-Sache, Claude ändert `.env` nicht).
- **Desktop-Messungen** (Gemini Schlüssel 2, Groq) bleiben wie bisher; die Frage „Produktion beenden“ betraf den Betrieb.
- Klarstellung zur Frage „de facto legal“: **gesetzlich** (Urheberrecht, Strafe, Haftung) ist nichts zu erwarten; **vertraglich** spricht
  der Wortlaut der Gemini-Klausel eher gegen private Zwecke — Folge wäre die Sperre des Schlüssels, keine Rechtsfolge darüber hinaus.

**Betrieb:** ändert sich mit dem nächsten NB-Pull (Prüfblock weg). Nichts committet.

# E-203 · Binance-Ankündigungen (O29) im Betrieb abgeschaltet (28.11.2026)

Nutzer 28.11.: *„Ja, abschalten“* — auf die Vorlage Lösungsweg 1 (Voranalyse §24.10, Rechtslage-Dokument Abschnitt 11): die
robots.txt von binance.com sperrt `*/bapi/` für alle Roboter; die Ankündigungen kommen aus dieser undokumentierten
Webseiten-Schnittstelle, die offizielle Alternative (CMS-WebSocket) braucht ein Binance-Konto.

**Entschieden:**
- `Basisinfos/regel0_betrieb.yaml` `ankuendigung_aktiv: false` → `binance_ankuendigungen_job` kehrt still zurück, `lauf` ruft nichts
  ab, `mailteile_aus_ablage` liefert keine Mailzeile. Wirkt mit dem **nächsten NB-Pull** (je Lauf gelesen, kein Neustart nötig);
  NB-Kontrolle **K-ANK-AUS-1**.
- **Folge:** der Delisting-/Monitoring-Fakt fehlt in der REGEL0-Signalmail; das Vorwärtsprotokoll je Signal endet (Grundlage für W-XV
  Ereignis-Ausstieg, E-192) — die bisherige Ablage bleibt erhalten; auf der Statusseite steht der Schalter auf „aus“.
- **Wiedereinschalten nur mit neuer Entscheidung** und einer zulässigen Quelle; die Suite prüft den Stand (Paket Regel0Betrieb, E-203).
- E-83/E-84/E-94 (Bau, Regel, Einschalten 10.10.) sind damit für den Betrieb überholt; der Code bleibt.

**Betrieb:** ändert sich mit dem nächsten NB-Pull. Nichts committet.

# E-204 · Yahoo/FINRA ohne laufenden Leser abgeschaltet, Datenquellen-Schalter eingeführt (29.11.2026)

Nutzer 29.11.: *„Ja, alle fünf aus“* — auf die Vorlage Voranalyse §24.11 (Lösungswege 2 und 5 aus §24.10, Bestand je Abruf mit
Gegenprüfung): die Bedingungen von Yahoo verbieten den automatisierten Abruf, FINRA ohne Konto ist GELB bis ROT (R-R15).

**Entschieden:**
- **Neue Schalterdatei** `Basisinfos/quellen_schalter.yaml` mit Modul `quellen_schalter.py` (R-R15 Regel 5) — **je Aufruf gelesen**,
  weil `config.load_config()` bis zum Neustart zwischenspeichert. Fehlt die Datei oder ist ein Wert unklar: ROT-Quellen aus,
  Wertpapierkurse an.
- **Aus** (kein Abruf, die gespeicherten Reihen bleiben stehen): `yahoo_etf_bestand` (GLD/SLV/UNG, externe_reihen),
  `yahoo_fundamentaldaten` (5 Aktien, externe_reihen), `finra_leerverkauf` (5 Aktien, externe_reihen — G22 Weg 5),
  `yahoo_spx_historie` (^GSPC in makro_analog; BTC und FRED laufen weiter), `yahoo_screener_automatik` (GUI; der Knopf
  „Jetzt scannen“ bleibt als Handlung des Nutzers).
- **An** bis G22 Weg 3: `yahoo_wertpapierkurse` (Momentkurse 15 min, Kursreihen 05:30, Nachladen im Portfoliowert, Server-Knopf) —
  Leser Portfoliowert/Kapital.
- **Datenfrische:** abgeschaltete Quellen urteilen „aus“ und lösen keine Mail aus (etf_bestand, finra, yfinance); die Statusseite
  zeigt alle sechs Schalter.
- **Folge:** keine — keiner der fünf Abrufe hat einen laufenden fachlichen Leser (Rollen G/BC ruhen, Prüfblock E-202). Die
  Makro-Analoge rechnen ohne neue S&P-Monate (Leser nur Prüfblock und Rollen-Kette). Die Zinskurve (^TNX/^IRX) bleibt offen —
  eigene Entscheidung.
- **Schalter auch auf API-Ebene** (Gegenprüfung 29.11.): `api/finra.get_short_interest_history` und
  `api/yfinance_client.fetch_fundamentals` werfen bei Schalter aus `QuelleAus` („nicht nachgesehen“, nicht „nichts da“) — so kann
  kein Nebenweg (`positionierung._gepflegte_reihe` holt bei veralteter Reihe selbst, gesperrte Pipelines) den Schalter umgehen;
  außerhalb von `track_api_health`, damit „aus“ nicht als Ausfall zählt. Der NB-Export führt abgeschaltete Reihen unter
  `abgeschaltet`, die Statusseite zeigt, ob die Schalterdatei in Ordnung ist (`maengel()`).
- **Bekannt, nicht geändert:** ^GSPC über `compute_current_regime` (Hedge-Rekonstruktion, alte Pipelines, Marktscan) hängt an
  anderen Riegeln (E-164, `marktscan.aktiv`, `thesen_pausiert`) bzw. an Weg 3; die Makro-Analoge werden ohne neue S&P-Monate
  langsam dünner (5 statt 6 Dimensionen, Mindestwert 3).
- **Wiedereinschalten nur mit neuer Entscheidung**; die Suite prüft Stand, Seiteneffekt und Pfad (Paket Quellenschalter,
  23 Prüfungen mit Gegenproben).

**Betrieb:** wirkt mit dem **nächsten NB-Pull und einem Neustart der App** (neuer Code, nicht nur ein Schalter); NB-Kontrolle
**K-QUELLEN-AUS-1**. Nichts committet.

# E-205 · Zinskurve ^TNX/^IRX abgeschaltet, LLM-Prüfblock fail-closed (29.11.2026)

Nutzer 29.11.: *„Weg 1 abschalten“* — auf die Vorlage Voranalyse §24.12 (drei Wege: abschalten / FRED nur ab jetzt / FRED ab 2017).

**Entschieden:**
- **Siebter Datenquellen-Schalter** `yahoo_zinskurve: false` in `Basisinfos/quellen_schalter.yaml`. Kein Abruf mehr: im Job
  `lagebild_reihen` (Netto-Liquidität von FRED und Fear & Greed laufen weiter), in `lade_makro_historie_nach.hole_zinsen` (auch das
  Nachladen von Hand) und in `api/macro.get_zinskurve` (Thesen-Abgleich, Screener-Knopf → „nicht prüfbar, Quelle aus“). Die
  gespeicherte Reihe in `macro_snapshot` bleibt stehen; die Datenfrische führt die Zinskurve als „aus“, ohne Mail.
- **Kein Ersatz gebaut:** die Reihe hat keinen laufenden fachlichen Leser (Rolle A und Prüfblock ruhen, E-164/E-202); dieselben Größen
  holt `agent/makro_lage` täglich von FRED (DGS10, T10Y3M, T10Y2Y). Kommt ein Leser zurück, nimmt er FRED — eigene Entscheidung.
- **Nebenbefund behoben — fail-closed:** `agent/regel0_llm.VORGABE` `mail_block`/`schatten` jetzt `False`. Vorher lief der seit E-202
  stillgelegte Gemini-Prüfblock bei fehlender oder unlesbarer `regel0_llm.yaml` still wieder an; zudem schaltet nur ein echter
  Wahrheitswert ein (Text `'false'` wäre wahr gewesen).
- **Kopplung (Gegenprüfung R1):** `marktlage.beschreibe_makro` nimmt den jüngsten Zinswert ohne Altersgrenze. Läuft der Prüfblock
  oder Rolle A wieder an, während `yahoo_zinskurve` aus ist, bekäme die Markt-Rolle den Stand vom 28.11. als aktuell. Darum: **den
  Prüfblock nur zusammen mit einer Zinskurvenquelle wieder einschalten** — die Suite wird rot, wenn das eine ohne das andere an ist.
- **Suite:** Paket Quellenschalter 30 Prüfungen, jetzt unter `_ohne_statusbuchung` (keine Buchung in die Standard-DB). Neu:
  Seiteneffekt der Abruffunktionen und des Jobs `lagebild_reihen` (Wegwerf-DB, Attrappen; Liquidität und Fear & Greed laufen
  weiter, alte Rendite bleibt), Thesen-Abgleich, Fail-closed, Kopplung, Klartext je Schalter auf der Statusseite — je mit Gegenprobe.
- **Bekannt, nicht geändert:** der Abrufstand der Zinskurve wird von den Liquiditäts- und F&G-Zeilen mitgestempelt (schon vor
  E-205; bei abgeschalteter Quelle folgenlos, weil das Urteil „aus“ lautet). Das Nachladeskript endet bei Schalter aus mit einer
  Meldung statt Traceback.

**Betrieb:** wirkt mit dem **nächsten NB-Pull und einem Neustart der App** (zusammen mit E-202 bis E-204); NB-Kontrolle
**K-ZINS-AUS-1**. Nichts committet.


# E-206 · Neuordnung in drei Phasen: Abschließen → Grundlagen für den Grundsatz → Umbau oder Neubau (29.11.2026)

Nutzer 29.11.: *„ok das ganze ist nun etwas chaotisch - bringen wir das in struktur. 1. Alles nicht relevante bzw. kritische Punkte
beenden. Alternativen suchen und bewerten optional. 2. Wege und Messungen für Grundsatzentscheidungen 3. Entscheidung ob Umbau oder
Neubau. wie siehst du das als Experte?“* — auf die Einschätzung (Reihenfolge richtig, mit Frist für P2 und Kriterien vorab):
*„Ja, eintragen“*.

**Entschieden — die Reihenfolge im Gesamtplan §5 gilt ab jetzt in drei Phasen:**

- **P1 Abschließen** (kurz, keine Messung). Grundsatz: **stilllegen statt ersetzen** — ein Ersatz wird nur gesucht und bewertet,
  wo ein laufender Leser die Daten braucht (Muster E-204/E-205). Inhalt:
  - NB-Pull + Neustart für E-202 bis E-205, dann die Kontrollen K-LLM-AUS-1, K-ANK-AUS-1, K-QUELLEN-AUS-1, K-ZINS-AUS-1;
    dazu die G8a-Kontrollen K-W3-S2, K-G14-1 und der NB-Export für G11.
  - G22 Weg 3 (Wertpapierkurse; einziger laufender Leser: Portfoliowert) und Weg 4 (CoinGecko-Historie) — je eine Vorlage.
  - G7 abschließen (Stufen 4/5 laufen nur bei Befund in Stufe 2/3; es gab keinen).
  - G23 Kleinpunkte: Mail „Z-3 AUSGELOEST“ täglich am NB, doppeltes `paket_haltedauer`, `referenz_spy` in `bestand.py`, drei
    bekannte rote Suite-Prüfungen — je beheben oder als bekannt führen.
  - **Kein Altcode-Aufräumen vor P3**, auch nicht Weg B (Voranalyse §25): bei einem Neubau wäre die Arbeit verloren.
- **P2 Grundlagen für den Grundsatz.** Nur was die Antwort auf „Umbau oder Neubau, mit welchem Ziel“ ändern kann. **Liste und Frist
  werden vor Beginn festgelegt** (eigene Vorlage); was bis zur Frist nicht trägt, gilt als „trägt nicht“. Kandidaten:
  - W-XIX Marktlage außerhalb Krypto (Fed, Liquidität, Aktien/KI, Energie, Edelmetalle; je Horizont);
  - was heute trägt: REGEL0-Wiedervorlage (E-199), W-XI mit Q5 je Wert;
  - Zielbild: Ideenkatalog §20, W-XVIII eigene Strategien, Mindestziel Dashboard mit Mail (E-197), Eckpunkte G20/G21.
  - **In den Rückstand des künftigen Systems**, nicht in den Grundsatz: W-IV, W-XII bis W-XVII.
  - Prüfzeit ab 01.12. (E-200): entwickelt wird nur auf Daten davor.
- **P3 Umbau oder Neubau.** Die Kriterien stehen am Ende von P2 fest, bevor entschieden wird: Zielbild erfüllt (Signale je
  Strategie × Marktphase × Assetklasse, E-197; *berichtigt 05.12.: die Landkarte stammt aus E-188/§10, „Phase“ meinte dort
  Einstieg · Führung · Ausstieg — das Raster steht jetzt in E-220*) · Übernahmeanteil (27 % des Codes lebt, REGEL0-Rechnung bitgleich) · Verflechtung
  Mess-/Betriebscode (Altcode §25) · Aufwand · Risiko für den laufenden Betrieb. Dorthin auch G4, G5, G6, G8b, G10, G15 und B1/B3/B5
  aus G19.

**Fachliche Neigung (keine Entscheidung):** neuer, sauber gegliederter Rahmen (Daten · Bewertung · Signale · Dashboard/Mail), in
den die bewährten Teile übernommen werden (Datenabrufe, REGEL0-Rechnung, Bestand, Messnorm, Prüfmethodik); Parallelbetrieb am NB,
bis das Neue sich bewährt hat — kein großer Wurf auf einmal. Endgültig erst nach P2 (Regel: Grundsatz erst nach allen Optionen).

**Warnung, die zur Phase P2 gehört:** das Projekt hat sich bisher in Messungen verloren (*„wir scheitern am Potential, weil wir nur
messen“*). Darum Frist und feste Liste — sonst wird P2 zur Endlosschleife.

**Nutzerhinweis beim Start von P1 (29.11., Eingang für das Zielbild in P2, keine Entscheidung):** *„Ob die aktuelle Software weiterläuft hängt vom Ergebnis ab aber aktuell bin ich der Meinung es muss neu designt werden. Vor allem die Nutzung also was leistet das System und die Oberfläche müssen wir abstimmen - das Dashboard wäre nach meinen Vorstellungen zukünftig als Mobile app am handy die bessere Lösung für mich (nur ein Hinweis von mir).“* → in P2 zuerst **Nutzung** (was leistet das System) und **Oberfläche** abstimmen, die Variante **Dashboard am Handy** beim Grundsatz ausdrücklich vorlegen (nur kostenfreie Wege).

**Gesamtplan:** Absatz „Reihenfolge ab 29.11.2026“ über §5.1, Spalte „Nächstes“ je Zeile mit der Phase; G23 neu; G4, G7, G8, G18
gekürzt (alte Fassungen im Arbeitsstand, Stand 29.11.). Nichts committet.
*(P3 bekommt nach **E-257** ein zusätzliches Arbeitspaket vor der ersten Hebel-Messung: zeitlicher Rechenweg → Selbsttest mit Formenprobe → erste Messung.)*
*(P3 bekommt nach **E-258** dazu die Bau-Prüfung des Datenbeginns; Vorschlag der Ausgestaltung (O12): auf Ebene der Anlage vor der Formenprobe (E-257), auf Ebene der Regel vor jeder Messung.)*
*(Arbeitsweise in P2 ergänzt durch **E-263**: Rest von N gebündelt, Ausgestaltung der Messung in den Messplan P3; Liste und Frist unverändert.)*


# E-207 · Momentkurse aller Assetklassen von Bitpanda, alte Bitpanda-Schnittstelle abgelöst (29.11.2026)

Nutzer 29.11. zu G22 Weg 4 (CoinGecko): *„ok - grundsätzlich A2 aber warum Bitpanda als Lösung gibt es keine bessere und
stabilere Lösung die auch mehr probleme löst?“* → Vergleich Bitpanda/OKX/Binance (Voranalyse §24.13 Nachtrag) → *„ja so ausarbeiten -
wichtig ist das bitpanda alles liefert u.U. deckt dies nicht nur krypto sondern auch die anderen handelbaren assets ab“* → Bauplan
K1–K8 → *„Ja, so bauen“*.

**Befunde, die die Entscheidung tragen** (live 29.11., eigener Schlüssel, nur lesend; Bestandsaufnahme unabhängig gegengeprüft):
- Die neue Schnittstelle liefert über `GET /v1/tickers/{assetId}` einen Kurs in EUR für **jede Klasse** (Krypto, Aktien, ETF, ETC,
  Metalle, Indizes), gehalten oder nicht: 41 von 41 Positionen; live mit der Watchlist **64 von 64**. Gegenprobe gegen Positionswert
  40 von 41 ≤ 0,1 %; SPC −16 % ist Rundung des Positionswerts auf 0,03 EUR (alter Ticker 0,0040 = neuer).
- Bitpanda API Terms 1.2.1 (16.10.2026): Marktdatenabruf Teil des Dienstes (§ 2.1), Verbote § 5.2 (Grenze, Missbrauch, Umgehen,
  Dienste für Dritte) — kein Speicherverbot → **GRÜN** für private Nutzung. § 3.3: Schlüssel höchstens ein Jahr gültig.
- **Die alte Schnittstelle `api.bitpanda.com` wird am 31.01.2027 abgeschaltet** (Migrationsleitfaden). Im Betrieb hingen daran die
  REGEL0-Mail (`/v1/ticker`; Ausfall wäre still gewesen: Mail ohne Zuordnungsprüfung) und der Katalog (`/v3/assets`, alle 15 min).
- Der Hauptschlüssel hat laut `/v1/api-keys/current` **kein** Ablaufdatum (angelegt 2024) und die Rechte trading/transaction/
  balance — Hinweis an den Nutzer, nichts geändert.

**Entschieden und gebaut (K1–K8):**
- **K1/K2** `api/bitpanda_kurse.py`: Abruf je `asset_id`; Zuordnung Watchlist → `asset_id` über den Katalog-Tagespuffer, nur Gruppen
  der eigenen Klasse, Aliasliste aus `importer/bitpanda_bestand.SYMBOL_ALIAS`, bei Mehrdeutigkeit die gehaltene Position, sonst die
  neue Gruppe `equity_*` vor der alten (nur noch verkaufbar); bleibt es unklar: **kein Kurs, eine Meldung, nie raten**.
- **K3** `refresh_prices_job` → `_kurse_holen`: Kette **Bitpanda → OKX** (nur Krypto, `<SYMBOL>-USDT`, Nutzer: OKX als Rückfall)
  **→ CoinGecko** (nur Krypto, die danach fehlt). `price_usd` = EUR × USD je EUR aus dem Bitpanda-Kurs von USDC. Neue Spalte
  `price_cache.quelle` (bitpanda/okx/coingecko/yahoo). Der Yahoo-Job holt nur noch Wertpapiere **ohne frischen Bitpanda-Kurs**.
  Der Kurswächter stößt den Kursjob für bekannt nicht zuordenbare Assets nicht mehr alle 15 min neu an.
- **K4** Yahoo-Momentkurse ganz aus (`yahoo_wertpapierkurse`) — **noch nicht**: erst nach dem NB-Nachweis von K3, eigener Schritt
  mit Nutzer-Ja. Die Wertpapier-Tageskerzen bleiben G22 Weg 3.
- **K5** `price_cache` auf 24 h, jüngster Wert je Symbol bleibt, höchstens alle 20 h, nur am Betriebsgerät (erkannt wie der
  REGEL0-Nachlader an `terminmarkt_historie.db` = Symbolliste) — **gebaut, steht aber AUS** (`KUERZEN_AKTIV = False`): die
  Gegenprüfung fand, dass Messwerkzeuge die NB-Historie (rund fünf Monate 15-min-Kurse) über die NB-Sicherungen lesen
  (Takt, Verkaufsbasislinie, Anlass; 2.463). Löschen in der Produktion ist nicht umkehrbar → **eigene Nutzerentscheidung**.
- **K6** REGEL0-Mail `kurse_live` über die neue Schnittstelle (`SymbolKurse`, Kurse je Symbol erst beim Zugriff, `.get` wie vorher);
  ein Ausfall steht jetzt im Log.
- **K7** `api/bitpanda.get_listed_assets` liest den Katalog der neuen Schnittstelle (Tagespuffer); alter Abruf nur noch ohne
  Schlüssel oder bei Fehler, solange es ihn gibt. Gruppen `equity_*` zählen als Wertpapier.
- **K8** Ablaufdatum des Hauptschlüssels einmal je Tag von Bitpanda (nur `expires_at`, der Kurz-Token wird nicht gespeichert),
  Erinnerung 30/7/1 Tag wie beim Fusion-Schlüssel; mit dem Schlüssel des Bestandsjobs.

**Nicht in diesem Bündel:** Rückwege der alten Schnittstelle (`bestand_quelle: alt`, `_sync_alt`, Menü „Einstandspreise
berechnen“) bleiben bis P3 stehen und sind ab 31.01.2027 tot (E-206: kein Aufräumen in P1). Strom C (Umlaufmenge CoinGecko) offen.

**Geprüft:** Paket `Kursquelle` 47 Prüfungen (kein Netz, Wegwerf-DBs, je Baustein Gegenprobe; sieben Mutationen, jede an ihrer Prüfung
rot); beim Bau gefunden: der Ablaufabruf fragte im Paket `Schluesselwache` mit dem Prüfschlüssel echt bei Bitpanda und buchte die
Ampel der Standard-DB — jetzt mit dem Job-Schlüssel, im Altpaket gestellt. Live-Probe gegen eine Wegwerf-Kopie der Desktop-DB:
64/64 von Bitpanda, kein CoinGecko-Abruf, REGEL0-Abgleich BTC/SOL/CC ≤ 0,2 %, Standard-DB byteweise unverändert.
**Unabhängige Gegenprüfung des Baus:** nichts Kritisches; eingearbeitet: K5 aus (s. o.) · Abbruch nach 3 Netzfehlern in Folge
(sonst 64 × 20 s länger als der Takt) · letzter guter Wechselkurs bis 72 h, damit `price_usd` und der OKX-Rückfall im Ausfall
nicht wegfallen · Zeitstempel je Abruf · Yahoo-Takt entfällt, solange der Kursjob läuft (Neustart) · Kurswächter blendet nur
Wertpapiere aus · Katalog in fester Reihenfolge (kaufbare Gruppe zuerst) und mit Sperre · P9b-Wache mit `quelle` · Warnung nur bei
Änderung. Bewusst nicht: leere Marktkapitalisierung/Volumen treffen nur die stillgelegte Rollen-Kette und `risk_gate` (alte Kette,
E-164); GUI zeigt bei 24 h „-“. Im Katalog keine mehrdeutigen Krypto-Symbole (889, live). 
Volle Suite 3.709 Prüfungen, 2 rot (vorbestehend: Anleitung-Rückverweis, O54 FRED-Revisionen).

*(Bitpanda-MCP-Server für Claude: **E-254** — kein Nutzen für das System, dieselbe REST-Schnittstelle; Nebenfund `/v1/margin/leverage-multipliers` nach 22 e.)*

# E-208 · K4: Yahoo-Momentkurse der Wertpapiere aus, eigener Schalter `yahoo_momentkurse` (30.11.2026)

Nutzer 30.11. nach der Auswertung des NB-Exports: *„Ja, K4 bauen“* (Vorlage: K4 bauen oder den Yahoo-Takt reparieren).

**Befunde, die die Entscheidung tragen** (NB-Export 30.11. 05:00 und DB-Sicherung 30.11. 04:00, nur lesend):
- Seit dem Neustart 29.11. 21:31 kommen alle 64 Momentkurse von Bitpanda (30 von 30 Läufen, 1.919 Zeilen `quelle=bitpanda`).
- Der Yahoo-Rückfall aus E-207 lief nie: der Yahoo-Job startet 5 s nach dem Kursjob, der ~40 s braucht, und überspringt jeden Takt.
- Vor dem Neustart scheiterte Yahoo bei 7 von 17 Wertpapieren („possibly delisted“, `exchangeTimezoneName`).
- G22 baut Quellen außerhalb ihrer Bedingungen ab; mit Bitpanda gibt es für die Momentkurse einen Ersatz mit Leser.

**Gebaut:**
- Achter Quellen-Schalter `yahoo_momentkurse` in `quellen_schalter.py` (Vorgabe **aus**) und `Basisinfos/quellen_schalter.yaml` (`false`).
  Er wirkt im Job `refresh_securities_prices_job` (auch Server-Knopf „Preise“) und in der Abruffunktion
  `YFinanceClient.fetch_price_snapshots` selbst (`QuelleAus`, Gegenprüfung: kein Nebenweg am Job vorbei).
- `yahoo_wertpapierkurse` bleibt **an** und steuert nur noch die Kerzen der Wertpapiere und das Nachladen für den Portfoliowert
  (G22 Weg 3, offen). Die beiden Schalter sind im Momentkurs-Job mit UND verknüpft.
- Statusseite: „Quelle Yahoo: Momentkurse Wertpapiere (E-207 K4)“ mit „aus (Bitpanda)“; der alte Eintrag heißt „Wertpapier-Kerzen“.
- Texte nachgezogen: Docstrings `_kurse_holen`/`refresh_securities_prices_job`, Tooltip Bestand-Tab („alle Klassen von Bitpanda“).

**Folge, bewusst:** Ein Wertpapier ohne Bitpanda-Kurs bleibt sichtbar veraltet (Statusseite „Preise veraltet“); ein Wertpapier ohne
Bitpanda-Zuordnung bekommt keinen Kurs und steht heute nur als Warnung im Log (Stand 30.11.: 0 Werte betroffen) → Kleinpunkt G23
(Information nie nur ins Log). Wiedereinschalten nur mit neuer Entscheidung (R-R15 Regel 7).

**Geprüft:** Paket `Quellenschalter` 35 (neu: echte Datei → kein Momentkurs, nur Momentkurs-Schalter aus reicht, Kerzen hängen
nicht daran, API-Ebene mit Attrappe statt Netz, je mit Gegenprobe), Paket `Kursquelle` 48 (Yahoo-Prüfungen gegen eine
Wegwerf-Schalterdatei „Momentkurse an“, dazu: echte Datei → Yahoo fragt nie). Mutationen: Job ohne Schalter, Datei auf `true`,
Abruffunktion ohne Schalter — jede rot. Beim Bau gefunden: die erste Fassung der API-Prüfung hätte im Fehlerfall einen echten
Yahoo-Abruf für ein Prüfsymbol gestartet (einmal im Mutationslauf; Desktop-Ampel unverändert) → Einzelabruf jetzt Attrappe.
**Unabhängige Gegenprüfung:** kein kritischer, kein mittlerer Befund; kein Leser verliert ein Feld (Yahoo füllte bei Wertpapieren
ebenfalls nur `price_eur`/`price_usd`), kein zweiter Momentkurs-Weg, keine neue Fehlmail; eingearbeitet: Schalter auch in der
Abruffunktion, drei veraltete Texte. Volle Suite 3.715 Prüfungen, 3 rot — alle als bekannt in G23 (Anleitung-Rückverweis, O54, AERO-Messreihe aus der NB-Sicherung); Paket Standard-DB grün.
**Wirksam am NB erst nach Pull und Neustart** (NB-Kontrolle K-KURS-5).


# E-209 · K5-a: Fremddaten in `price_cache` auf 24 h kürzen, Bitpanda/OKX behalten (30.11.2026)

Nutzer 30.11.: *„weiter mit K5“* → Voranalyse §24.13 (K5-a bis K5-d) → *„K5-a: nur Fremddaten“*.

**Befunde** (NB-Sicherung 30.11. 04:00, nur lesend; Code auf zwei Wegen):
- `price_cache` am NB: 735.601 Zeilen — CoinGecko 550.509 (06.07.–29.11., § 6.2 Speichern verboten, nur 24-h-Cache § 6.1),
  Yahoo 183.173 (Wertpapiere, ROT), Bitpanda 1.919 (seit 29.11., kein Speicherverbot).
- Alle Leser im Betrieb nehmen nur den jüngsten Wert je Symbol. Historie lesen nur Desktop-Messwerkzeuge der alten Kette bzw.
  Altbestand (`phase3_takt`, `phase3_verkauf` — Befunde 2.463, 2.470; `messe_*`); Ersatz für Messungen: Binance-Stundenkurse, Tageskerzen.
- SQLite löscht nicht physisch (freie Seiten); im WAL-Modus trägt die Hauptdatei den alten Inhalt bis zum Checkpoint.

**Entschieden und gebaut:**
- `api/bitpanda_kurse.kuerze_price_cache`: löscht Zeilen älter als 24 h, deren `quelle` CoinGecko, Yahoo oder leer (vor E-207) ist;
  **Bitpanda und OKX bleiben ganz**, der **jüngste Wert je Symbol bleibt immer**. Je Symbol ein Commit (Sperre ≤ ~1 s),
  `PRAGMA secure_delete = ON` (danach zurückgesetzt), anschließend `wal_checkpoint(TRUNCATE)` (Gegenprüfung). Ohne Spalte `quelle`
  wird nichts gelöscht. `KUERZEN_AKTIV = True`; weiter nur am Betriebsgerät (Marke `terminmarkt_historie.db`), höchstens alle 20 h,
  im Kursjob nach dem Schreiben der Kurse.
- **Unwiderruflich:** die Historie Juli–November geht am NB verloren; die sieben rotierenden Sicherungen tragen sie noch bis zu
  sieben Exporte lang. 2.463/2.470 sind danach nicht mehr nachrechenbar; `phase3_verkauf` (neueste Sicherung) ändert sein Ergebnis
  still. `rollen_eingabe.umschlag` (stillgelegte Rollen-Kette) findet keine Marktkapitalisierung mehr — bei einer Wiederbelebung
  der alten Kette zu beachten.

**Geprüft:** Paket `Kursquelle` 52 (neu: Fremddaten weg, Bitpanda/OKX/jüngster bleiben; `secure_delete` am Seiteneffekt mit
Gegenprobe ohne; WAL mit Produktionsschema — Marke weder in Hauptdatei noch in `-wal`; ohne Spalte nichts). Fünf Mutationen
(ohne `secure_delete`, Quelle egal, ohne NULL-Zeilen, ohne Checkpoint, ohne `secure_delete` im WAL) — jede rot.
**Probe gegen eine Wegwerf-Kopie der NB-Sicherung:** 729.713 von 735.601 Zeilen gelöscht in 46 s, längste Sperre 1,0 s
(67 Commits), jüngster Wert je Symbol bei 65 von 65 unverändert, `quick_check` ok, Folgelauf nach 21 h 0,35 s, Sicherung
gz 189 statt 238 MB; Desktop-DB unverändert (md5).
**Unabhängige Gegenprüfung:** kein kritischer Befund (SQL, Zeitstempel, Transaktionen, Leser, Geräteerkennung geprüft);
eingearbeitet: Checkpoint im WAL und die WAL-Prüfung; dokumentiert: Umschlag der Rollen-Kette, `phase3_verkauf`; leicht und offen:
ein Fehlschlag des Kürzens steht nur im Log (G23). Volle Suite 3.719 Prüfungen, 3 rot — dieselben drei bekannten aus G23 (Anleitung-Rückverweis, O54, AERO-Messreihe); Paket Standard-DB grün.
**Wirksam am NB erst nach Pull und Neustart** (NB-Kontrolle K-KURS-6); der erste Lauf kommt mit dem ersten Kursjob danach.


# E-210 · Z3-a: Z-3-Mail nur bei neuer Information (30.11.2026)

Nutzer 30.11.: *„weiter mit Z-3“* → Voranalyse §26 (Z3-a bis Z3-e) → *„Z3-a: nur Neues“*.

**Befunde:** Z-3 ist kein Fehlalarm (Index 16.10.→28.11. −23,8 % bei vollständigen Kursen, BTC-EUR −25,3 %); die Mail kam seit dem
14.11. jeden Morgen mit derselben Aussage. RG-6 verbietet das **Abschalten** von Z-3; die Wirkung ist ein dringender Alarm, S-5
ist nicht gebaut. Spannung zu *„jede Mail eine Handlung“* (09.10.) und Regel 4.

**Entschieden und gebaut** (`agent/portfolio_historie.z3_episode`, `z3_meldungen`; `scheduler/background.portfolio_wert_job`):
- Mail nur bei **neuer Information**: erste Überschreitung einer Episode (Hoch bis nächstes Hoch) · **neues Tief** · **erneute
  Überschreitung nach einer Erholung unter die Schwelle** (Gegenprüfung: sonst bliebe ein zweiter Einbruch ohne das alte Tief bis
  zum nächsten Hoch still; die Erholung selbst wird still vermerkt, neue Tiefs zählen danach ab dem Wiedereintritt) · **Ende beim
  neuen Höchststand** (nur ein späteres Hoch — eine Neuberechnung alter Tage beendet nichts). Kein neuer Parameter.
- Täglich weiter: Statusseite (Karte Portfolio + Z-3), Log-Zeile mit Episode und tiefstem Stand, NB-Export (`z3_status`, neu mit
  `episode_zustand`).
- Zustand in `meta z3_episode` (JSON), gespeichert **nur nach erfolgreichem Versand** — scheitert er, kommt die Meldung am Folgetag.
- Mailtext: Betreff je Ereignis (AUSGELOEST / NEUES TIEF / ERNEUT UEBER DER SCHWELLE / BEENDET); die Auslösemail nennt das
  Episodentief, gegen das ein neues Tief misst; S-5 als „im System noch nicht gebaut, Frage fürs Zielbild (P2)“ benannt; erste Mail
  nach dem Deploy mit Umstellungshinweis. **RG-6 bleibt:** Schwelle 15 %, Prüfung und Alarm unverändert, nichts abgeschaltet.
- Am NB erwartet: die erste Prüfung nach dem Pull schickt **genau eine** Mail „AUSGELOEST“ (Umstellung, Tief 24,1 % am 20.11.),
  danach Ruhe bis zu einem Index unter 82,355, einem neuen Hoch über 108,45 oder einer erneuten Überschreitung nach Erholung.

**Folge, bewusst:** Pendelt der Index täglich um die Schwelle, kommt die Mail höchstens jeden zweiten Tag (statt täglich). Bei
stetigem Abrutschen kommt sie täglich — dann je mit neuer Zahl.

**Geprüft:** neues Paket `Z3Meldung` 16 (Szenarien mit Gegenprobe „alte Regel“, Erneut-Fall, Grenzfall um die Schwelle, früheres
Hoch, NB-Reihe 16.10.–28.11.; Job mit Wegwerf-DB, gestellter Config und gestelltem Versand inkl. Fehlschlag; Export-Feld; Pfad).
Fünf Mutationen (täglich melden, Zustand trotz Fehlschlag speichern, ohne Ende, ohne Erholung, Hoch rückwärts) — jede rot.
Beim Bau: eine Mutation war wegen eines Skriptfehlers zunächst nicht eingebaut (Ergebnis grün = unveränderter Code) — neu gesetzt, rot.
**Unabhängige Gegenprüfung:** ein mittlerer Befund — der stille zweite Einbruch nach Erholung — **eingearbeitet** („erneut“); dazu
eingearbeitet: Ende nur bei späterem Hoch, Episodentief in der Auslösemail, Episodenzustand im Export, Umstellungshinweis nur für
eine Episode vor dem Deploy. Offen und leicht: ein per Hand korrigierter Ausreißer kann das gemeldete Tief zu hoch lassen (gilt nur
bis zum nächsten „erneut“/Ende); Mail-Schalter aus mitten in einer Episode speichert den Zustand ohne Mail. Volle Suite 3.734 Prüfungen, 3 rot — dieselben drei bekannten aus G23; Paket Standard-DB grün.
**Wirksam am NB erst nach Pull und Neustart** (NB-Kontrolle K-Z3-1).
*(Nachtrag 16.12.: S-5 geht im Platz Risiko quer auf (nur gemessene Regel), Z-3-Mail bekommt in P3 einen Fakten-Zusatz — **E-271**.)*


# E-211 · W3-a: Wertpapier-Tageskerzen aus den eigenen Bitpanda-Kursen, Yahoo ganz aus (30.11.2026)

Nutzer 30.11.: *„weiter mit G22 Weg 3“* → Voranalyse §24.14 (W3-a bis W3-d) → *„W3-a: eigene Kerzen“*.

**Befunde:** Tageswert und Z-3-Index lesen nur `price_history_ohlc.close`; ohne Yahoo-Kerzen fielen die 17 Wertpapiere nach 4 Tagen
aus dem Index, dazu täglich eine Datenfrische-Mail und Fehlalarme „Kursangabe tot“. Bitpanda hat keinen Kursverlauf je Asset; die
eigenen 15-min-Kurse (seit E-207, behalten seit E-209) tragen eine Tagesreihe. Sprung Bitpanda gegen Yahoo-Schluss 27.11. je Wert
−0,6 bis +3,0 % (OD7C +3,0 % = Drift der alten Rekonstruktion).

**Entschieden und gebaut** (`agent/bitpanda_tageskerzen.py`; `scheduler/background._lade_wertpapier_kursreihen`):
- `quellen_schalter yahoo_wertpapierkurse` **AUS** (Datei und Vorgabe). Dann bildet der Ladeweg (05:30 und das Nachladen im
  Portfoliowert) je Wertpapier und abgeschlossenem UTC-Tag eine EUR-Kerze aus `price_cache` (nur Quelle `bitpanda`, Kurs > 0):
  erster/höchster/niedrigster/letzter Wert, Quelle `bitpanda_tag`, Nachholen ab der letzten eigenen Kerze. Kein Yahoo-Schritt
  mehr: keine Kerzen, kein SPY, keine Futures, keine Hedge-Indizes, keine Rekonstruktion, kein Kurslücken-Rückfall, keine
  Kursangaben-Prüfung. Steht der Schalter an, läuft nur Yahoo (kein Parallelbetrieb).
- Echte Yahoo-Kerzen (`gemessen`) werden nie überschrieben; **Platzhalter** (`schnappschuss`, `rekonstruiert`) ersetzt die eigene
  Kerze (Gegenprüfung).
- `tages_fx_kurse` nimmt `bitpanda_tag` aus der Wechselkurs-Ableitung (Bitpanda-EUR neben Yahoo-USD ist kein Wechselkurs); der
  Wechselkurs entsteht weiter aus den Krypto-Reihen (NB-Kopie: 37 Werte je Tag).
- Sperre in der Abruffunktion selbst: `get_full_ohlc_history` wirft `QuelleAus`, `letzter_handel` gibt None (auch Nebenwege).
- Datenfrische bei Schalter aus: keine Yahoo-Referenzen und keine `kursangaben_json`-Auswertung mehr; die Wertpapierreihe bleibt
  bewacht, mit der **Grenze 2 Kalendertage** (die eigene Kerze gibt es jeden Tag); neu **„Bitpanda-Kurs eingefroren“** — flache,
  gleiche Kerze an mehr als 5 Werktagen in Folge (Gegenstück zur alten Kursangaben-Wache 2.455), mit Handlungshinweis in der Mail.
- Logzeile je Lauf mit Namen: geschrieben, belassene Tage, Titel ohne Kurs von gestern (WARNING), unvollständige Tage (letzte Zeile
  vor 20:00 UTC). NB-Export `z3_status.bitpanda_tageskerzen` (Schalter, je Wert jüngste eigene Kerze und Anzahl). Statusseite:
  „Quelle Yahoo: Wertpapier-Kerzen (E-211 W3-a)“ = aus.

**Folgen, bewusst:** `wert_eur` springt beim Wechsel einmal; der **Z-3-Index nicht**, weil die Kerze des Vortags (29.11.) schon
von Bitpanda kommt (Probe NB-Kopie: ohne diese Kerze +0,12 % künstlicher Indexschritt). Kommt der Pull erst nach dem 05:30-Lauf,
bleibt für den 30.11. eine echte Yahoo-EUR-Kerze einzelner ETF stehen (Stufe bis ~0,9 % einmal). Die alte Yahoo-Historie vor dem
30.11. bleibt stehen (Löschen ist eine eigene Frage wie K5). GUI-Knopf „Signal berechnen“ der alten Wertpapier-Pipelines meldet
jetzt „Quelle aus“ (alte Kette ruht). Die Uhrzeit des Schlusses ist die des letzten 15-min-Abrufs, nicht ein Börsenschluss.

**Geprüft:** neues Paket `Tageskerzen` 23 (Kerzenregel, laufender Tag, fremde/Platzhalter-Kerzen, Krypto/Cash, Nachholen, Ausfall
eines Titels, unvollständige Tage, Zeitformat des Kursjobs, Tageswert liest EUR direkt, Wechselkurs mit Gegenprobe, beide
Schalterwege des Jobs, API-Sperre mit Gegenprobe, Datenfrische aus/an, Grenze, eingefroren mit Grenzfall, Verdrahtung, Export).
Vier bestehende Prüfungen des Yahoo-Wegs (Kursreihen, Kursangabe) laufen jetzt gegen eine Wegwerf-Schalterdatei „an“
(`_kerzen_schalter`) statt gegen den Datei-Stand; Quellenschalter-Soll auf „alle acht aus“. **Zwölf Mutationen**, jede rot (zwei
erst nach Nachschärfen der Prüfung: Einfriergrenze und stiller Titelausfall waren zunächst nicht getroffen). **Probe gegen die
NB-Sicherung 30.11. 04:00 (Wegwerfkopie):** 34 Kerzen für 17 Wertpapiere in 0,7 s, Wechselkurs unverändert, keine
Datenfrische-Meldung, quick_check ok. **Unabhängige Gegenprüfung:** kein hoher Befund; eingearbeitet: eingefrorener Kurs (mittel),
Platzhalter ersetzen, Grenze 2 Tage, Ausfall/unvollständig benennen, Rückfall bei Importfehler auf AUS; Betriebshinweis
„Schalterdatei und Code nur zusammen“ steht in der Pull-Anleitung (App vor dem Pull beenden). Volle Suite 3.756 Prüfungen, 3 rot — dieselben drei bekannten aus G23; Paket Standard-DB grün.
**Wirksam am NB erst nach Pull und Neustart** (NB-Kontrolle K-W3A-1).


# E-212 · P-b: CoinGecko-Umlauf nur noch als Tageswert, Verwässerung aus, Nennung „Powered by CoinGecko“ (01.12.2026)

Nutzer 01.12.: *„G22 Umlauf CoinGecko“* → Voranalyse §24.15 (Pakete P-a, P-b, P-c) → *„P-b sofort“*.

**Befunde (§24.15):** CoinGecko § 6.2 verbietet Speichern und Ableiten, erlaubt ist nur Caching (§ 6.1, 24 h). Leser des Umlaufs:
B4-Klassen (S) und Verwässerung (F, 90 T). **Gemessen** (10 Stichtage, 3.708 Coins): B4 mit nur dem Umlauf des Stichtags 0,2 %
anderes Fünftel, ganz ohne Umlauf 24,6 %; Gegenweg 0,88 % Grenzwechsel. Keine freie Ersatzquelle liefert den freien Umlauf mit
ausdrücklich erlaubtem Speichern (Recherche zwölf Anbieter).

**Entschieden und gebaut** (`agent/umlauf_cache.py`; Schalter `coingecko_umlauf_verlauf` **AUS**, Datei und Vorgabe):
- **C5 — B4 nimmt den Umlauf des Stichtags** auch für t−1M und t−2M (Ersatzregel §48.6 dauerhaft; `spot_abbau._stichtag_wert`:
  jüngster Wert bis t, höchstens 7 T alt, sonst der erste **nach** t binnen 31 T — am NB der Normalfall, Lauf am 2.–5.). ⚠️ Berührt
  Prüfregel 3 vom 26.10. (*„historischer Rang braucht die historische Größe“*): im Betrieb **kein Vorgriff** (am Stichtag bekannt),
  aber eine Näherung des Vormonatsrangs — gemessen 0,2 %. Hat weniger als die Hälfte des Universums einen Umlauf, rechnet B4
  **nicht** (bis zum 5. *wartet*, danach *fehler*, keine Mail) — sonst fiele alles still in die Umsatz-Klasse (andere Regel).
- **Kürzung am NB** (Job `externe_reihen` 06:35, nach dem Tageswert): nur in der Datei **mit Marke `_nur_betrieb`** — je Coin der
  jüngste Wert (≤ 7 T), `umlaufmenge_zusatz`/`abruf_zusatz` leer, aus dem Verlauf abgeleitete Kennzahlen der Zuordnung (Punkte,
  Sprünge) geleert; `secure_delete`, VACUUM bei der großen ersten Kürzung. `verw_universum`/`verw_grenzen` in `spot_betrieb.db`
  geleert (nur am Betriebsgerät), `abbau_fuenftel` bleibt. **Unwiderruflich** (so entschieden). Die Desktop-Messbasis (ohne Marke)
  wird nie angefasst.
- **Verwässerung aus:** jeder Eingang (`fakt`, `mailteil`, `speichere`, `stand_bestand`, `rhythmus_bestand`, B4-Mail, Statusseite,
  Dashboard, Teilexport) schweigt; der Erstabruf der Zusatz-Coins (365 T) hat einen Riegel in `umlauf_zusatz.pflege` selbst; der
  Einspieler `ergaenze_umlauf_nb` verweigert sich, der Export bietet ihn nicht mehr an. Der Code bleibt für eine neue Entscheidung.
- **Nennung „Powered by CoinGecko“** (§ 4.1.3) unter jeder Mail (Text und HTML) und am Ende der Statusseite.
- Statusseite „Quelle CoinGecko: Umlauf-Verlauf + Verwässerung (E-212)“ = aus; NB-Export `freier_umlauf.e212` (Schalter, Marke,
  Zeilen, ältester Tag, Zusatz, Ablage, Sicherungen) mit Auffälligkeit, wenn die Kopie mehr als den Tageswert hält, am Betriebsgerät
  keine Marke trägt oder Einspieler-Sicherungen mit Historie daneben liegen; Warnzeile im Log ohne Marke.

**Geprüft:** neues Paket `Umlaufcache` 24 (Kürzung mit Bytes-Nachweis, Folgetag ohne VACUUM, Schutz Messbasis, beide Schalterwege,
Ablage, B4-Stichtagswert mit Grenzen, Mehrheitsriegel, jeder Verwässerungs-Eingang aus/an, Riegel im Abruf und im Einspieler,
Mail/Statusseite, Job, Export, Prüfpfad als Mangel). **25 Mutationen, jede rot.** Probe gegen die NB-Kopie im Austauschordner
(Wegwerfkopie): 5.603 → 374 Werte (einer je Coin), integrity ok, von 1.582 gelöschten Werten keiner mehr in den Bytes; Originale
unverändert. Bestehende Prüfungen der Verwässerung (Paket Verwaesserung mit den Prüfständen P22/P22b/P22c/P22u, AssetLage) laufen
gegen eine Wegwerf-Schalterdatei mit Verlauf AN (`_schalter_an`; Prüfstände im eigenen Prozess über `TIT_PRUEF_QUELLEN_SCHALTER`,
im Betrieb ein Mangel); p22b liest den Job-Abschnitt an der neuen Einrückung; Quellenschalter-Soll auf „alle neun aus“;
`pruefstand_asset_lage` E-172: alle Sicherungsstände altern (der Name trägt den echten Tag, am 01.12. fiel einer aus dem Muster).
**Unabhängige Gegenprüfung:** 9 Befunde, eingearbeitet: Einspieler gesperrt + Export ohne Angebot (hoch), B4 nach NB-Pause (31 T +
Mehrheitsriegel), Warnung ohne Marke, Teilexport „AUS“, abgeleitete Kennzahlen, VACUUM nur bei großer Kürzung, Prüfpfad als Mangel,
Prüflücken (Bytes mit Nachkommastellen, Endmarke als Code). Volle Suite 3.779 Prüfungen, 3 rot (die bekannten: Rückverweis 260 Dokumente, O54, AERO-Messreihe), Standard-DB grün.

**Offen, eigene Fragen:** Kopien mit Historie außerhalb der Kürzung — im Austauschordner `umlauf_ergaenzung.db` (7,7 MB) und
`umlaufmenge_cg.db` (22.09.), am NB ggf. `data/umlaufmenge_cg.vor_ergaenzung_*.db` (zeigt der Export); die Desktop-Messbasis
(wie K5). Löschen nur auf Nutzer-Ja. **Wirksam am NB erst nach Pull und Neustart** (NB-Kontrolle K-UML-1).

**Nachtrag 01.12. (Nutzer: *„Ja, löschen“*):** die beiden Kopien im Austauschordner sind gelöscht (Drive-Papierkorb ~30 Tage); die Prüfstände p22u/p22, die sie lasen, stellen die NB-Kopie jetzt aus der Desktop-Reihe nach. Offen bleiben NB-Sicherungen des Einspielers (Export) und die Desktop-Messbasis.

# E-213 · G7 abgeschlossen, Ergebnisse ins Befundregister (02.12.2026)

Nutzer 02.12.: *„Ja, G7 abschließen“* → Voranalyse [`Voranalyse_G7_Messplan_02_11.md`](Voranalyse_G7_Messplan_02_11.md) §12 → *„a: mit Register“*.

**Entschieden (a von 2):**
- **G7 ist abgeschlossen.** Stufen 0–3 gemessen, keine Sicht (S1 verkehrt, S3/S8 KEIN BEFUND, S7 nicht trennbar) und nicht das finale
  LLM (a p 0,483, b p 0,359) trägt; P-U5: die Bedenken sagen auch das Risiko `b24` nicht voraus. Stufe 4 entfällt (kein Befund in
  Stufe 2), Stufe 5 als eigener Weg entfällt (E-194), für S8 kein Lauf (E-178). S2/S4 waren Auskunftssichten und wurden nie gegen
  Kurse gemessen.
- **Ins Befundregister** (`bestand.py`, erzeugt `REGISTER_Befunde.md`): `G7-s1`, `G7-s3`, `G7-s8`, `G7-s7`, `G7-st3-a`, `G7-st3-b`,
  `G7-pu5` — Zahlen aus den Ergebnisdateien, je mit Quelle und Basis. Damit gilt R-R11: wer eines davon umstoßen will, reproduziert
  es zuerst. Die 15 Hinweise aus 0c bleiben **nicht registriert** (Messplan §7.3).
- **Hinweise ohne Messung** (0c, S7 „nur Meldungen < 24 h“, S3-Vergleichsarm, Arm „Termin ≤ 1 T“, Funding/Carry als Risikomerkmal)
  gehen als **Eingang** in die P2-Liste; entschieden wird dort. U4 (Modell) und U7 (Zeitraum) bleiben offen vermerkt (E-194).
- **Bleibt, wie es ist:** Daten `data/_g7/` (Sicherungen auch auf Y:), Code (`agent/finales_llm.py`, `agent/gutachten_pruefer.py`,
  `g7_*`-Werkzeuge) — kein Aufräumen vor P3 (E-206). Die zwei Claude-Aufgaben der G7-Läufe sind aus und bleiben gespeichert.
- Nicht gewählt: b) nur Doku, ohne Registereintrag.

**Betrieb:** keine Änderung, kein NB-Pull nötig.

# E-214 · B1: CoinGecko-Kurshistorie `price_history` abgeschaltet und geleert (02.12.2026)

Nutzer 02.12.: *„Ja, Voranalyse“* → [`Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md`](Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md) §24.16 → *„B1 Abschalten“*.

**Anlass:** NB-Export 02.12. — Strom B (CoinGecko `market_chart` → `price_history`) war in §24.13 nur empfohlen, nie entschieden;
am NB 87.489 Zeilen (235 Coins, seit 07.2025), täglich weiter. CoinGecko § 6.2 verbietet das Speichern.

**Entschieden und gebaut (B1 von B1 / B1+C / B4):**
- Schalter `coingecko_kurshistorie: false` (`Basisinfos/quellen_schalter.yaml`, Vorgabe AUS). Sperre an der **Quelle**:
  `api/history.backfill_history` und `backfill_all` holen nichts (auch nicht über Marktscan, alte Pipeline, GUI-Knöpfe).
- Job `refresh_history`: kein Abruf; leert `price_history` am **Betriebsgerät** (`leere_price_history`: nur wenn der Schalter
  **ausdrücklich** `false` steht und die Schalterdatei keine Mängel hat — eine beim Pull fehlende Datei löscht nichts —;
  `secure_delete`, je Coin ein Commit, danach die leere Tabelle per DROP + CREATE mit identischem Schema neu — sonst blieben Reste
  aus früheren Seitenteilungen in den Bytes —, WAL-Checkpoint mit geprüftem Ergebnis; erst dann die Marke `price_history_gesaeubert_am`,
  bis dahin wiederholt jeder Lauf die Säuberung; kein VACUUM). Nach dem Start läuft er einmal sofort.
- Frische-Prüfung der Historie (Start und Staleness-Watchdog) still — sonst Nachhollauf alle 15 min (Gegenprüfung der Voranalyse).
- `main.py`: keine Erstbefüllung aus CoinGecko. GUI-Chart: Grund „abgeschaltet (E-214)“ statt „keine Daten“. Statusseite: Klartext.
  NB-Diagnose: Abschnitt `kurshistorie_e214`, Auffälligkeit, wenn am Betriebsgerät noch Zeilen stehen.
- **Desktop:** `price_history` (21.430 Zeilen bis 19.07.) am 02.12. mit derselben Funktion geleert, integrity ok.
- **Unwiderruflich:** die Historie seit 07.2025 ist nach dem ersten Lauf am NB weg; die rotierenden Sicherungen tragen sie noch bis
  zu sieben Exporte lang.

**Folgen (gemessen, §24.16):** Portfoliowert/Z-3 und Absicherungsanzeige unverändert (kein Bestand hing an `price_history`, EURCV ist
Cash-Äquivalent); täglich 128 CoinGecko-Aufrufe weniger; GUI-Chart der Krypto-Werte leer (B1+C nicht gewählt).

**Geprüft:** Paket `Kurshistorie` 20 (Sperre mit Gegenprobe AN; Leeren nur ausdrücklich AUS + Betriebsgerät, fehlende Datei löscht
nicht; `secure_delete` am Seiteneffekt im WAL-Modus — Datei und `-wal` — mit Gegenprobe; Schema/Index/integrity nach dem Neuanlegen;
Abbruch nach den DELETEs wird nachgeholt; belegter Checkpoint setzt keine Marke; Frische still mit Gegenprobe; Job leert nur am
Betriebsgerät; Sofortstart als Funktion; GUI/Diagnose/Statusseite/main als Codestelle); **12 Mutationen, jede rot**; Paket
`Quellenschalter` 35 (zehn Schalter). **Probe gegen eine Wegwerfkopie der NB-Sicherung 02.12. (WAL, endgültiger Code):** 87.489
Zeilen in 1,0 s, Marke gesetzt, integrity ok, Folgelauf 0 in 4 ms, andere Tabellen unverändert, 8 Stichproben auch in den Bytes weg.
**Unabhängige Gegenprüfung des Codes:** nichts Schweres; drei mittlere eingearbeitet (Löschen nur bei ausdrücklichem AUS,
Säuberung mit Marke und geprüftem Checkpoint, Prüfung im WAL-Modus), zwei leichte (Chart nur bei Krypto, Logtext). Bekannt, nicht
geändert: alte freie Seiten aus der Zeit VOR E-214 (am NB 26.450 Seiten, ~108 MB, vor allem aus K5-a) erreicht nur ein VACUUM —
`price_history` wurde vorher nie gelöscht, die Stichproben sind dort nicht zu finden; Textsuche statt Funktionsprüfung bleibt für
GUI, Diagnose, Statusseite und `main.py` (laufen ohne Scheduler/GUI nicht); bei einer Wiederbelebung der alten Kette meldeten
Spot-/Hebel-Pipeline „Historie veraltet“.
**Volle Suite** 3.795 Prüfungen, 4 rot: die zwei bekannten (Rückverweis Anleitung, O54), dazu zwei aus diesem Bau, beide behoben und
einzeln nachgeprüft — „Sofortstart“ lief noch gegen einen Zwischenstand (jetzt Kurshistorie 20/20), das Paket räumte mit
`rmtree(ignore_errors=True)` auf statt über `wegwerf` (jetzt Wegwerf 8/8).

**Betrieb:** wirkt am NB erst nach Pull und Neustart (NB-Kontrolle K-KH-1).

# E-215 · G23 Kleinpunkte abgeschlossen (03.12.2026)

Nutzer 02.12.: *„G23 Kleinpunkte“* (Voranalyse 02.12., entschieden 03.12.) → [`Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md`](Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md) §26 →
A *„a) Benannte Ausnahme“*, B *„a) Urteil auf Kanalebene“*, C *„a) Fehlermail mit Handlung“*.

**Ohne Entscheidung behoben (Fakt):**
- **Doppeltes `paket_haltedauer`:** die erste Definition (Befund 2.445, 11 Prüfungen) wurde seit 18.10. von der zweiten (E1–E3)
  überschrieben und lief nie → `paket_haltedauer_messung`, Paket `HaltedauerMessung` (13 grün). Neu: AST-Wache gegen doppelte
  Funktions- und Paketnamen der Suite.
- **Kandidatenregister:** `referenz_spy` stand als „nie gemessen, läuft“ → Basis 2.483-referenz, **trägt nicht**, Leser stillgelegt
  (E-164), SPY aus (E-211), Lösungsspur; `fundamental_wachstum` ebenso „läuft“ → Leser stillgelegt, Yahoo-Abruf aus (E-204), bleibt
  ungemessen. Nicht geändert: `stablecoin_kapital` nennt Rolle G/BC als Leser — `agent/positionierung` hat weitere Leser, eigene Prüfung.
- **Entfallen:** `refresh_history` je Neustart (seit E-214 kein Abruf); AERO/ASTER-Messreihe (am 02.12. nicht mehr rot).

**Entschieden und gebaut:**
- **A** Rückverweis-Prüfung (Paket `Gesamtplan`): benannte Ausnahme für **genau** `Anleitung_Probesitzung_04_11.md` (Nutzervorgabe: nie
  öffnen, nie committen); jede andere fehlende Datei bleibt rot; eine zweite Prüfung hält die Ausnahme auf genau eine Datei (am NB fehlt
  sie — beide Zustände richtig).
- **B** O54 M2: auch die ganze Historie urteilt auf **Kanalebene** — erklärt sind Stichtage mit gleichen Kanälen (Gesamtscore weicht nur
  durch die Fensterwirkung früherer Revisionen ab) oder nur revidierten abweichenden Kanälen; rot bleibt jeder nicht revidierte Kanal;
  Fensterwirkung gilt nur VOR dem vollen Fenster, und mindestens 90 % der Stichtage müssen gleich sein (sonst ginge ein Fehler der
  Gesamt-Aggregation unbegrenzt durch). Stand 03.12.: Fensterwirkung 10, Revision 1, nicht erklärt 0; Gegenprobe ohne Revisionsliste → rot.
- **C** Fehlermail mit Handlung über `_notify_job_failure` (gibt jetzt zurück, ob versendet; Sperrfrist je Aufrufer möglich):
  **Wertpapier ohne Bitpanda-Zuordnung** — nur Wertpapiere (Krypto hat OKX/CoinGecko), nur wenn sich die Liste gegenüber dem zuletzt
  **gemeldeten** Stand ändert (eigene Marke, erst nach erfolgreichem Versand gespeichert; bei Katalog-/Portfolioausfall nichts), eigener
  `try` (die Kurse bleiben unberührt); Handlung: Alias in `importer/bitpanda_bestand.SYMBOL_ALIAS`. **Kürzen fehlgeschlagen** für
  `price_cache` (K5-a) und Umlauf (E-212: Ausnahme und fehlende Marke), Sperrfrist 24 h, eigener `try`.

**Geprüft:** Pakete `HaltedauerMessung` 13, `Gesamtplan` 20, `G23Meldungen` 9, `Register` 15, O54 8/8 (Paket `Makro`); **10 Mutationen,
jede rot**. **Unabhängige Gegenprüfung:** kein harter Fehler; vier mittlere eingearbeitet (Zuordnungsmail: Katalogausfall, Verlust in der
Sperrfrist, eigener `try`; Kürzen-Mail 24 h + `try`; O54 Fensterwirkung nur vor dem vollen Fenster + 90 %-Untergrenze), leicht: AST auch
`async def`. **Volle Suite** 3.819 Prüfungen, 1 rot — Paket `Protokoll` verlangte vom 18.09. „die zwei laufenden (referenz_spy,
fundamental_wachstum) bleiben zustand offen“; der Grund (Eingabe der Rolle BC während der Basislinie) ist mit E-164 entfallen → die
Prüfung verlangt jetzt den heutigen Zustand, abgeleitet aus der Stilllegung (Protokoll 60/60). Die bekannten Rot (Rückverweis, O54) sind grün.

**Betrieb:** C wirkt am NB erst nach Pull und Neustart (NB-Kontrolle K-G23-1); A, B und das Register betreffen nur Suite und Doku.

# E-216 · P2-Zuschnitt 1 „schlank“: keine Messung in P2, W-XI ungemessen in den Grundsatz (04.12.2026)

Nutzer 04.12.: *„1 schlank“* · Anlass: Scheideweg-Voranalyse §27 (P2-Vorlage, gegengeprüft: zwei harte Fehler in Zeile R — eine
REGEL0-Messung ist in P2 nicht zulässig — und sechs mittlere, alle eingearbeitet).

**Entschieden (1 von 4) — die Liste von P2 (E-206 *„Liste und Frist werden vor Beginn festgelegt“*):**
- **N** Nutzung (Leistungsliste Muss/Soll/Kann) · **F** F-B und E-132: dürfen Regeln aus der Marktlage gewählt werden (eigene
  Entscheidung, keine Messung) · **O** Oberfläche, Dashboard am Handy (Recherche, Abstimmung, Ansicht als Entwurf, kein Bau) · **E**
  Eckpunkte G20 Spot und G21 Multiasset · **M** W-XIX Marktlage außerhalb Krypto als **Recherche und Voranalyse** — beschreibende
  Statistik, keine Hypothesenprüfung, Szenarien nur auf Daten vor 01.12. (E-200), Datenlage je Quelle zuerst · **R** REGEL0-Wiedervorlage
  (E-199) **nur als Voranalyse**: Widerspruch E-157/E-199 auflösen, „breiter Tag“ nicht aus REGEL0 (K-b), zulässiger Datenweg und
  Blockzahl (E-170 F-C: Daten ab 25.10.; K-b: 2020–23), Tabelle *Signale am Tag* reproduzieren, brutto · **K** Rang und Auswahl aus dem
  Ideenkatalog §20 / W-XVIII (gemessen erst nach dem Grundsatz, E-198) · **H** Kriterien für P3 und Haltepunkt (vorgelegt am Ende von
  P2, festgelegt im Grundsatz, E-197).
- **Keine Messung in P2.** Keine wäre entscheidbar: R ≈ 2 Blöcke auf dem Datenweg nach E-170 F-C, auf dem Weg K-b (2020–23) begrenzt
  E-157 (27–28 Episoden); W-XI braucht erst eine neue Positivkontrolle.
- **Präzisierung zu E-193** (Auswahl aus den E-206-Kandidaten): W-XI (Prüfweg Q5 je Wert) geht wie in E-193 entschieden ungemessen als
  Option in den Grundsatz, wird **nicht in P2 gemessen**, sondern
  als erste Messung nach dem Grundsatz vorgelegt; die Reserve (SOL, Q4 F2/B2, Q5 je Wert) bleibt gesperrt.
- **Mindestziel W-I Stufe A** bleibt nach E-206 in **P3** (nicht vorgezogen).
- **G7-Hinweise** (E-213) eingeordnet: 0c und S7 < 24 h → Eingang für K; Termin ≤ 1 T und Funding/Carry → W-IV (Rückstand);
  S3-Vergleichsarm → Rückstand.
- Rückstand wie E-206: W-IV, W-XII bis W-XVII; U4/U7 (E-194).
- Nicht gewählt: 1+A (Stufe A vorziehen), 2 voll (W-XI messen), 3 nur Abstimmung.

**Offen, je als eigene Frage:** Frist (Vorschlag 08.01.2027), Reihenfolge (Vorschlag N → F → O → E, M parallel, R nach N, K und H zum
Schluss). **Betrieb unverändert.**
*(M beginnt am 15.12. — **E-263**; Arbeitsweise unverändert: Recherche und Voranalyse, keine Messung.)*
*(K hat seit **E-264** eine Reihungsregel: Ziel-Lücken, darin neue Information und Kombination zuerst, höchstens zwei Vorhaben gleichzeitig.)*

# E-217 · P2-Frist: Freitag, 08.01.2027 (04.12.2026)

Nutzer 04.12.: *„ok dein vorschlag sollte passen - warum genau haben wir die frist?“* · Anlass: Scheideweg-Voranalyse §27.4.

**Entschieden (a von 3):** P2 (Liste E-216) endet am **Freitag, 08.01.2027**. Was bis dahin nicht trägt, gilt **für den Grundsatz** als
„trägt nicht“ (E-206); unfertige Recherche oder Voranalyse geht mit dem erreichten Stand in den Grundsatz.

**Warum es die Frist gibt** (Erläuterung auf die Nutzerfrage, aus E-206 — kein eigener Entscheid):
- **Anlass:** Nutzer 29.11. *„ok das ganze ist nun etwas chaotisch - bringen wir das in struktur“*; die Frist war Teil der Einschätzung,
  die mit *„Ja, eintragen“* angenommen wurde.
- **Grund:** das Projekt hat sich bisher in Messungen verloren (*„wir scheitern am Potential, weil wir nur messen“*). Ohne festes Ende
  erzeugt jede Antwort eine neue Frage — P2 würde zur Endlosschleife, und der Grundsatz (Umbau oder Neubau) käme nie.
- **Wirkung:** die Frist macht aus offener Forschung eine **Entscheidungsgrundlage mit Stichtag** und verhindert, dass das Ziel während
  der Arbeit verschoben wird (Liste und Frist **vor** Beginn, wie Vorabfestlegungen bei Messungen).
- **Grenze — was sie NICHT bedeutet:** „trägt nicht“ am Stichtag heißt *trägt nicht für den Grundsatz*, **nicht verworfen**. Die Regel
  *kein Abbruch ohne Ursache und Lösungssuche* (Nutzer 25.10.) bleibt: ein Punkt, der nicht fertig wird, geht mit Stand und Grund in den
  Grundsatz bzw. in den Rückstand und kann in P3 wieder aufgenommen werden.

Nicht gewählt: b 23.12.2026 (ohne Puffer), c 31.01.2027 (mehr Raum für die Schleife). **Offen:** Reihenfolge. **Betrieb unverändert.**

# E-218 · P2-Reihenfolge: N → F → O → E, M parallel, R nach N, K und H zum Schluss (04.12.2026)

Nutzer 04.12.: *„Ja, so“* · Anlass: Scheideweg-Voranalyse §27.5.

**Entschieden (a von 2):** **N** Nutzung → **F** F-B-Frage → **O** Oberfläche → **E** Eckpunkte G20/G21; **M** W-XIX-Recherche
parallel dazu (keine Abhängigkeit); **R** REGEL0-Voranalyse nach N (die Leistungsliste sagt, wofür REGEL0 gebraucht würde); **K**
Katalog-Auswahl und **H** Kriterien P3 + Haltepunkt zum Schluss, vor der Frist 08.01.2027 (E-217). Grund: Nutzerhinweis E-206
(*in P2 zuerst Nutzung und Oberfläche*).

Nicht gewählt: b Marktlage zuerst. **Damit ist P2 vollständig festgelegt (E-216 Liste, E-217 Frist, E-218 Reihenfolge).** Nächster
Schritt: **N Nutzung** — Vorlage Frage für Frage. **Betrieb unverändert.** *(Stellung von F und M geändert durch E-219.)*

# E-219 · P2-Reihenfolge geändert: M sofort parallel, F erst nach einem M-Zwischenstand (05.12.2026)

Nutzer 05.12.: *„Ja, F nach M“* · Anlass: Prüfung 05.12. auf die Nutzerfrage *„prüfe und empfehle ob die Nutzung der beste erste
punkt ist“* (Scheideweg-Voranalyse §27.5, eigene Durchsicht + unabhängige zweite Instanz).

**Befund, der die Entscheidung trägt:** F braucht M. Die F-B-Frage war ursprünglich Teil der W-XIX-Voranalyse (§22: *„Lösungswege,
F-B-Frage) kommt **vor** dem Grundsatz“*); E-218 nannte M *„keine Abhängigkeit“* — das gilt nur in eine Richtung. Ein F-Entscheid vor
einem M-Zwischenstand könnte durch M wieder geöffnet werden (z. B. Ereignisroute FOMC/CPI).

**Entschieden (ändert E-218):** **N** Nutzung → **O** Oberfläche → **E** Eckpunkte G20/G21 → **F** F-B-Frage, sobald ein
**M-Zwischenstand** vorliegt; **M** W-XIX-Recherche beginnt **sofort parallel** zu N; **R** nach N, **K** und **H** zum Schluss — wie
E-218, Frist 08.01.2027 (E-217) unverändert.

**Arbeitsweise in N (aus derselben Prüfung, kein eigener Entscheid):** erste Frage in N ist, was „Phase“ meint (E-206 *„Marktphase“*
gegen Einstieg · Führung · Ausstieg vom 24.11.); die Leistungsliste wird neutral zu F formuliert, Punkte mit Regelwahl aus der
Marktlage tragen den Vermerk **„hängt an F“**; N legt Muss/Soll/Kann je Strang fest, E nur die Eckpunkte darüber hinaus; M baut auf
§20.1 (Recherche 28.11.) auf.

Nicht gewählt: E-218 unverändert (F direkt nach N). **Betrieb unverändert.**
*(**E-283** (16.12., Nutzer „Weiter mit F“): F kommt nun doch vor O und E — M ist abgeschlossen (E-282), damit gilt wieder die Reihenfolge aus E-218.)*
*(Nachtrag 15.12.: M war bis dahin nicht begonnen; Beginn mit **E-263**. Reihenfolge unverändert.)*

# E-220 · N Frage 1: „Phase“ = Handlungsphase UND Marktphase; Marktphase = Kryptophase + Makrolage (05.12.2026)

Nutzer 05.12.: *„finde option B etwas stimmiger“* (A/B), dann *„V1 Krypto + Makro“* · Anlass: Scheideweg-Voranalyse §27.6 (erster
Entwurf gegengeprüft, 3 harte + 4 mittlere Fehler eingearbeitet).

**Entschieden:**
- **B (statt A):** das Raster der Leistungsliste ist **Strategie × Handlungsphase (Einstieg · Führung · Ausstieg) × Assetklasse ×
  Marktphase**. Je Strategie zählt nur die passende Marktphase; eingetragen wird je Marktphase nur, **wo die Leistung abweicht**.
- **V1 (statt V2/V3):** „Marktphase“ besteht aus zwei gleichrangigen Kennzeichnungen:
  - **Kryptophase** — Krypto-Gesamtmarkt, BTC als Leitwert, über den **Kursrückgang vom Rekord**, nie über den Halving-Kalender
    (Regel 1, E-132); Zustände Aufwärts · Bärenmarkt · Übergang (Boden/Erholung, braucht eine eigene Definition; Schwellen aus M).
  - **Makrolage** — alles außer Krypto (Nutzer 28.11.); **Geldpolitik** Straffung · neutral · Lockerung, **Risikoappetit** Risk-on ·
    Risk-off; Treiber vollständig nach §27.6 (Fed/Zins, Liquidität/Dollar, Treasury-Finanzierung, Aktien/KI, Volatilität/Kredit,
    Bankenstress, Immobilien, Yen-Carry, Energie/Geopolitik, Edelmetalle, Stablecoins). **Regionen** sind Herkunft der Treiber,
    keine eigene Achse.
- **Je Horizont:** Spot ↔ Kryptophase + Makrolage; Hebel (≤ 24 h) ↔ **Tageszustand und Ereignisse** (auch Makro-Termine FOMC, CPI,
  BoJ, QRA), die langsamen Phasen dort nur als Information (E-151/E-153 BTC-Regimefilter, E-133 Makrofilter für REGEL0 nicht
  entscheidbar, E-170 F-B). ⚠️ Tageszustand und Ereignisse gehören **nicht** zur Definition der Marktphase — sie sind „neue
  Information“ (E-170 F-B); beim Hebel trägt die Marktphasen-Achse darum nur die Information, die Zelle füllen Tageszustand und Ereignisse.
- **Stellung:** die Marktphase ist ein **Fakt** im Phasenbild (Dashboard, Mail) — keine Begründung (Regel 4), keine Vorhersage
  (2.599). Ob sie **Regeln wählen** darf, entscheidet **F** (E-219); bis dahin Vermerk **„hängt an F“**. Die Makrolage wird **je
  Ereignis** gemessen, nicht je Zyklus (§22).
- Kann-Zusätze: Volatilitätsregime, Breite, BTC-Dominanz (Niveau über CMC-Wochen ab 2017 erst zu prüfen; 2.672), Kopplung
  BTC–Nasdaq (E-135 T4). Stand heute laut §27.6: Bärenmarkt ≈ −53 %, Straffung, Risk-off.

Nicht gewählt: A (Phase = nur Handlungsphase, Marktphase nur Information) · V2 nur Kryptophase (widerspricht 28.11.) · V3 nur
Makrolage (Kryptozyklus fiele heraus). Berichtigt dabei: E-206 P3-Kriterium (Landkarte aus E-188, nicht E-197). Nächster Schritt:
**N, Frage 2.** **Betrieb unverändert.**
*(Nachtrag 16.12.: Makrolage **regional und global** — je Notenbank, Fiskal/Politik, Kredit, Aktien, Risikoappetit; Zustände Schock/Krise und Liquiditätsflut; ersetzt „Regionen keine eigene Achse, EU nachrangig“ — Nutzervorgabe, **E-277**.)*
*(Nachtrag 16.12.: Die Standzeile „Bärenmarkt ≈ −53 %“ ist überholt — Tief 05.–08.12. rund −68 %, am 16.12. rund −65 % vom ATH 06.10.2025; Lage je Region in M §4.)*
*(Nachtrag 16.12.: Übergang definiert — **E-278** (Bärenmarkt ab −50 % vom Rekord; Übergang in zwei Stufen „Erholung“ +50 % und „gefestigt“ +100 % vom Tief; bestätigt am neuen Rekord; Vorgaben, widersprechbar).)*
*(Nachtrag 16.12.: Geldpolitik je Notenbank und Risikoappetit je Region definiert — **E-280** (Zinsrichtung der jüngsten Bewegung + Bilanz, gemischt bei Gegenlauf; Risk-on/off = 200-T-Linie und Schwankungsdrittel); Zustand je Region am Datenende: Fed, EZB, BoJ, BoE straffen.)*
*(Nachtrag 16.12.: Vor- und Nachläufer der Makrolage je Region und global eingeordnet, drei Arten Nachlauf, jeder Fakt mit „bekannt am“ — **E-281**.)*

*(**E-283** (16.12.): „hängt an F“ beantwortet — Regelwahl nur über Ereignisse der Lage, Dauerzustand Information + Bewertung.)*

# E-221 · N Frage 2: Strategie-Achse — Hebel Long · Spot Kern · Spot Alt; Short und Multiasset sichtbar; Ereignis und Risiko quer (06.12.2026)

Nutzer 06.12.: *„S1 Kern/Alt getrennt“* · Anlass: Scheideweg-Voranalyse §27.7 (eigene Durchsicht + unabhängige zweite Instanz).

**Entschieden (S1 von 3):**
- **Zeilen der Leistungsliste:** **Hebel Long** (REGEL0) · **Spot Kern** (BTC/ETH/SOL) · **Spot Alt**. Kern und Alt bleiben getrennt,
  weil dort Verschiedenes trägt (Alt: B1 Mitnahme ×3 trägt E-91, gebaut E-100; B4 Abbau E-101/E-107; Kern: keine Regel, Sparplan beim Nutzer E-148).
- **Sichtbar, ohne aktive Zelle:** **Hebel Short** mit Vermerk „zurückgestellt“ (E-189) · **Multiasset** als Platzhalter, Inhalt in
  E (G21, E-169 F3).
- **Quer zu allen Zeilen, keine eigene Zeile:** **Ereignis** (Auslösertyp: Spot Alt B3 E-103, Hebel Makro-Termine E-220) und
  **Risiko** (Z-3, W-IV). W-XIII ist eine Prüfung von Spot (E-190), W-XVIII eine Quelle für Kandidaten (E-197, Auswahl in K).

Nicht gewählt: S2 drei Stränge Hebel · Spot · Multiasset (Kern und Alt vermischt) · S3 Ereignis als eigene Zeile (doppelt zu E-220
und F). E-169 F2 (Spot-Umsetzung erst, wenn Hebel trägt) bleibt unberührt — sie betrifft die Umsetzung, nicht die Leistungsliste.
Nächster Schritt: **N, Frage 3 (Assetklasse).** **Betrieb unverändert.**
*(Nachtrag 16.12.: „B1 Mitnahme ×3 trägt“ und „B4 Abbau“ — nach eigenem Vorab-Messplan, nicht nach Messnorm; Heute-Stufe „Signal (Altbefund)“, Nachprüfung P3 — **E-267**.)*
*(Nachtrag 16.12.: Risiko quer nimmt S-5 auf; Füllung nur durch gemessene Regel — **E-271**.)*

# E-222 · N Frage 3: Assetklasse je Zeile (A1); Hebel Short wird aktive Zeile mit Richtungsschalter (06.12.2026)

Nutzer 06.12.: *„ok nehmen wir A1 - füge für short einen Schalter hinzu bzw. berücksichtige short Trading bei Krypto es scheint als
dass Bitpanda bis Ende 2026 short für Krypto erlauben wird.“* · Anlass: Scheideweg-Voranalyse §27.8 (gegengeprüft).

**Entschieden — A1 (von 3):** „Assetklasse“ ist je Zeile der Geltungsbereich, in dem gemessen wird bzw. der Betrieb läuft:
Hebel Long **Kern BTC/ETH/SOL · Altcoins gepoolt**, darunter H/M/S als W-XIV vorgemerkt (CMC-Rang, E-191) ·
Spot Kern **eine Klasse** · Spot Alt **H · M · S** nach B4 (`agent/spot_abbau.py`, Ersatz Umsatz-Klasse) · Multiasset (Platzhalter)
nach dem bestehenden Schema `config.py` **Aktien · ETF · Rohstoffe/Metalle**. Einzelasset ist keine Achse; Bewertung je Asset samt
Gründen in der Mail (Regel 3). Nicht gewählt: A2 nur große Klassen · A3 zwei Achsen Klasse und Größe.

**Entschieden — Short (Nutzervorgabe, ändert E-221 und hebt die Zurückstellung aus E-189 für die Leistungsliste auf):**
- **Hebel Short** ist eine **aktive Zeile** der Leistungsliste (nicht mehr nur „zurückgestellt“). Klassen: *Vorschlag* wie Hebel Long
  (Kern · gepoolt; W-XIV betraf nur Long) — in N beim Füllen zu bestätigen.
- **Richtungsschalter als Anforderung** (Stufe Muss/Soll/Kann folgt in N): das künftige System führt Long und Short getrennt schaltbar. **Ein Schalter besteht schon** und wird
  übernommen, nicht neu erfunden: `budget_allocator.hebel_richtung_modus` = `beide` | `nur_long` (`config.py` Z. 719, GUI
  `ui/app.py` Z. 311–322, Stellung heute `nur_long`; fehlt der Schlüssel, gilt `beide`; Befund 2.447-schalter). ⚠️ **Heute ohne
  Wirkung:** er sitzt am Versand der Rollen-Kette (`agent/rollen_lauf.py`) und im alten Weg (`scheduler/background.py`) — beide
  stillgelegt (`ALTE_KETTE_STILLGELEGT = True`, E-164) — sowie als GUI-Filter (`ui/hebel_view.py`). REGEL0 liest ihn nicht und
  erzeugt nur Long (`agent/regel0_mail.py`). *Folgerung (eigene, nicht vom Nutzer):* im neuen System gilt er für jede Hebel-Regel;
  ob es eine Stellung `nur_short` braucht, wird beim Bau entschieden.
- **Ausführbarkeit ist ein Fakt, kein Urteil:** RM-10 (Regelwerksmanual): *„Long und Short (Short nur beratend, Bitpanda kann es noch nicht ausführen)“*. Die Bitpanda-Hilfeseite
  *Margin Trading* nennt Short als *„future update“* (06.12. nachgesehen, ohne Datum); einen Start für Krypto-Short **im Jahr 2026**
  konnte ich nicht bestätigen. Stellung bis dahin `nur_long`.
- **Messstand Short:** Einstieg trägt nicht, aber echte Richtung (2.696); Führung/Ausstieg nie gemessen. Gemessen wird nicht in P2
  (E-216), sondern im Grundsatz-Durchgang bzw. P3. **Unberührt:** E-170 F-C (keine alten Kandidaten wie **Kern-Short** E-32 ohne
  Änderung von E-156) und die Mess-Sperre für `richtung='short'` in `messnorm.Lage` — ob Short-Kandidaten in den Katalog kommen, ist K.

**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **N, Frage 4.**

*(Ziel-Stufe der Zeile Hebel Long: **E-247** — „Signal“ in allen vier Spalten, für beide Klassen; Klassen und Richtungsschalter von Hebel Short bleiben offen (Zeile Hebel Short).)*
*(Klassen der Zeile Hebel Short: **E-250** — wie Hebel Long, Kern · gepoolt (KS1); der Richtungsschalter bleibt offen (22 f).)*
*(Ziel-Stufe der Zeile Hebel Short: **E-251** — „Signal“ in allen vier Spalten (ZK1).)*
*(Solange Short nicht ausführbar ist: **E-252** — mitschreiben, keine Mail, Anzeige nur auf Abruf; `nur_long` mit der Bedeutung vom 05.08. (CS3).)*
*(Prüfmaßstab der Zeile Hebel Short: **E-253** — derselbe wie Hebel Long, gespiegelt (PS1).)*
*(H15 für gehaltene Short-Positionen: **E-255** — HS1; der Weg der Positionen wird in P3 richtungsfähig.)*
*(Stufe des Richtungsschalters: **E-256** — Muss (SH1); `nur_short` bleibt beim Bau.)*

# E-223 · N Frage 4: Leistung je Zelle = Ziel-Stufe + Heute-Stufe + Muss/Soll/Kann + Prüfmaßstab + ausführbar (L1) (06.12.2026)

Nutzer 06.12.: *„L1 Ziel + Heute“* · Anlass: Scheideweg-Voranalyse §27.9 (gegengeprüft).

**Entschieden — L1 (von 3):** jede Zelle der Leistungsliste (Raster E-220–E-222) trägt fünf Angaben:

| Angabe | Inhalt |
|---|---|
| **Ziel-Stufe** | was die Zelle im Zielbild liefern soll: **Signal** (Auslöser mit gemessener Begründung) · **Bewertung** (Potential, Rückblick-Statistik, ohne Auslöser) · **Information** (Fakten, Phasenbild) · leer. Das Ziel darf „Signal“ sein, auch wenn heute nichts trägt (Nutzer 24.11.: *„…kann ich nicht sagen das System wird ohne Signale auskommen“*) |
| **Heute-Stufe** | was am ersten Tag geliefert wird — Signal **nur**, wo es nach Messnorm trägt; sonst nach der Ausweichregel Bewertung oder Information (E-169, Stufen E-187), nie Auslöser, nie Gewicht |
| **Muss / Soll / Kann** | Muss = ohne das erfüllt kein Umbau/Neubau das Zielbild (P3-Kriterium E-206) · Soll = gehört zum Zielbild, darf später kommen · Kann = nur bei geringem Aufwand (Fassung aus §27.9, mit L1 übernommen) |
| **Prüfmaßstab** | woran „trägt“ gemessen wird: **Messnorm** (`messnorm`); laufende Signale werden zusätzlich beschreibend verfolgt (Erfolgsmessung E-170 F-A — kein Urteil über das Niveau) |
| **ausführbar** | ja/nein als **Fakt**, kein Urteil — z. B. Hebel Short: nein, solange Bitpanda kein Krypto-Short anbietet (E-222) |

- **Ausgabeort:** Bewertung und Information erscheinen **nie als eigene Mail und nie nur in der GUI** — als Zusatz einer Handlungsmail
  oder auf Statusseite/Dashboard (Nutzervorgaben *jede Mail eine Handlung*, *Information nie nur in die GUI*; E-197 mit und ohne LLM).
- **Wirkung auf P3:** *„Zielbild erfüllt“* (E-206) wird zweistufig prüfbar — **Rahmen** (Ziel-Stufen; *Folgerung, nicht vorgelegt:* alle Muss-Zellen vorgesehen) und
  **Inhalt heute** (Heute-Stufen, Prüfmaßstab je Zelle).
- **Offen, beim Füllen zu setzen:** die Stufe des Richtungsschalters (E-222) und die Klassen von Hebel Short.

Nicht gewählt: L2 nur Muss/Soll/Kann (offen, ob Signal oder Information gemeint ist — Zielbild nicht prüfbar) · L3 nur Heute-Stufe
(fast jede Zelle Information, offene Zellen ohne Ziel; widerspricht 24.11.). **Kein Code geändert. Betrieb unverändert.** Nächster
Schritt: **N, Frage 5.**

*(Ausnahmen vom Ausgabeort für die Zeile Spot Kern: E-228 Wechselmail, E-232 K1-Verkaufshinweis, E-235 Zusatzgeld-Hinweis „bereithalten“, E-237 K2-Verkaufshinweis ETH/SOL.)*
*Nachtrag 09.12.:* für die seltenen Hinweise der Zeile Spot Kern **ergänzt durch E-242** — eigener Ereignis-Maßstab, Stufe „Signal (Ereignis)“; die Messnorm bleibt für alle übrigen Zellen.
*(Erste gesetzte Ziel-Stufe: **E-244** — Zeile Spot Kern, „Signal (Ereignis)“ für alle fünf Hinweis-Gruppen.)*
*(Erste Muss/Soll/Kann-Einstufung: **E-245** — Zeile Spot Kern, alles Muss (MS6).)*
*(Ziel-Stufe der Zeile Hebel Long: **E-247** — „Signal“ (Messnorm, Messfenster je Regel) in allen vier Spalten (ZH1).)*
*(Ausnahme vom Ausgabeort für die Zeile Hebel Long: **E-248** — die H15-Hebelführung; die 72-h-Erinnerung geht mit der 24-h-Erinnerung zu R.)*
*(Muss/Soll/Kann der Zeile Hebel Long: **E-249** (MH1, alles Muss — Plätze und verallgemeinerte Bausteine; REGEL0-Form zu R).)*
*(Klassen der Zeile Hebel Short: **E-250** — Kern · gepoolt (KS1); Richtungsschalter offen (22 f).)*
*(Ziel-Stufe der Zeile Hebel Short: **E-251** — „Signal“ in allen vier Spalten (ZK1); ausführbar nein bleibt eigene Angabe.)*
*(Ausgabe, solange Short nicht ausführbar ist: **E-252** — keine neue Ausnahme vom Ausgabeort; mitschreiben, Anzeige nur auf Abruf (CS3).)*
*(Prüfmaßstab der Zeile Hebel Short: **E-253** — wie Hebel Long, gespiegelt; Niveau-Freigabe und Messnorm oder B1–B7 als gemeinsame Frage für beide Richtungen vorgemerkt.)*
*(Gestalt der Messnorm für Hebel-Regeln: **E-257** — Messnorm-Regeln mit Nullwelt in der Zeit, Formenprobe im Selbsttest, Maßstäbe als Register (MA6b); Prüfmaßstab bleibt die Messnorm.)*
*(H15 für gehaltene Short-Positionen: **E-255** — dieselbe Ausnahme vom Ausgabeort wie E-248, auf Short erstreckt; keine weitere (HS1).)*
*(Muss/Soll/Kann der Zeile Hebel Short: **E-256** — alles Muss samt Richtungsschalter (SH1); Ausführbarkeit bleibt eigene Angabe.)*
*(Für die Hebel-Zellen ergänzt durch **E-262** (NF1): „Signal“ verlangt dort neben dem Tragen nach Messnorm eine Niveau-Freigabe brutto — Ergebnis je Handel in ATR im Schnitt über null.)*
*(**E-263**: der Prüfmaßstab je Zelle bleibt Frage von N; nur seine Ausgestaltung geht in den Messplan P3.)*
*(Nachtrag 16.12.: Ausnahme bei der Heute-Stufe für die laufenden Spot-Alt-Regeln — „Signal (Altbefund)“ mit Vorbehalt, Nachprüfung P3: **E-267**.)*
*(Nachtrag 16.12.: weitere gekennzeichnete Stufen für Spot Alt: „Signal (lang, in Bewährung)“ und „Signal (lang)“ — **E-269**.)*
*(Nachtrag 16.12.: Erweiterung der Ausnahme E-235 (Zeile Spot Kern): „einsetzen (weitere Kapitulation)“ als eigene Mail — **E-276**.)*

*(**E-286** (17.12.): Inhalt für alle Lage-Ereignisse festgelegt (Information + Bewertung, auch ohne Regel); der Ausgabeort bleibt wie hier, eine eigene Mail ist Frage F8 → **E-286**.)*

# E-224 · N Frage 5: „Meiden“ ist eigene Handlungsphase vor dem Einstieg (M1) (06.12.2026)

Nutzer 06.12.: *„M1 eigene Spalte“* · Anlass: Scheideweg-Voranalyse §27.10 (gegengeprüft).

**Entschieden — M1 (von 5):** die Handlungsphase der Leistungsliste hat vier Spalten: **Meiden · Einstieg · Führung · Ausstieg**.
- **Meiden** = eine Lage, in der ein Einstieg unterbleiben soll (Kaufsperre), **ohne** Bestand. Verkaufen oder Abbauen eines Bestands
  (B1, B3, B4) steht in Führung/Ausstieg (*eigene Abgrenzung für das Raster*; bisheriger Sprachgebrauch „Führung“, E-102; G18 §8 für B1/B4).
- **Wirkung eines Meide-Eintrags:** er **unterdrückt** einen Einstieg nur, wenn seine Heute-Stufe **Signal** ist; als Bewertung/
  Information **kennzeichnet** er nur (E-169: nie Auslöser, nie Gewicht). Keine eigene Mail über Werte, die man nicht hält —
  Zusatz der Einstiegsmail und Statusseite.
- **Platz, nicht Inhalt:** registriert ist auf dieser Seite nur `oi_aenderung` als Einstiegssperre — trägt nach dem Messstandard,
  registriert auf `bewegung_r` H20 = **20 Handelstage** (dort auf H5 = 5 Tage nicht tragend, Kandidatenregister 06.09.); auf `barriere` trägt sie im Richtungskanal H1–H5 Tage (D3); auf der **24-h-Stundengeometrie ohne Befund** (2.665); live war sie Sperre im alten Weg (stillgelegt, E-164), beim Hebel R3-nah
  (Querschnitts-Fünftel). Dazu **als Befund, nicht registriert:** funding Vortag ≥ P95 als Sperre (2.665; 2022 nicht prüfbar, 2.666).
  Ob dort etwas trägt, ist F/K und die Messung im Grundsatz. Die Katalogideen mit Zelle „Meide“ (§20.2/§20.3) kommen in die Spalte Meiden.
- **Beim Füllen:** Spot Kern — ein Meide-Eintrag wäre *Sparrate aussetzen* (berührt E-148, E-132).

Nicht gewählt: M2 Unterzeile „Sperre“ im Einstieg · M3 quer wie Risiko · M4 „Abwehrseite“ Meiden + Ausstieg · M5 später festlegen.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **N, Frage 6 (Hebel-Horizont).**

*(Ausnahme von der Meide-Regel für die Zeile Spot Kern: E-228 Wechselmail.)*
*(Gewicht steigt mit **E-244**: „aussetzen“ hat Ziel „Signal (Ereignis)“; wirksam erst über die Heute-Stufe, offen nach E-242.)*
*(Zeile Hebel Long: Meiden hat Ziel „Signal“, **E-247** — eine Sperre wird damit erst möglich; wirksam erst über die Heute-Stufe.)*
*(Zeile Hebel Long: der Platz Meiden ist **Muss**, **E-249** — Platz, nicht Inhalt.)*
*(Zeile Hebel Short: Meiden hat Ziel „Signal“, **E-251** (ZK1) — eine Short-Sperre unterdrückt erst mit Heute-Stufe Signal.)*
*(Zeile Hebel Short: der Platz Meiden ist **Muss**, **E-256** (SH1) — Platz, nicht Inhalt.)*

# E-225 · N Frage 6: Hebel-Messfenster je Regel vorab (Vorgabe 24 h, bis 5 T), Haltedauer aus dem Ausstieg der Regel (HZ1) (06.12.2026)

Nutzer 06.12.: *„HZ1 je Regel vorab“* · Anlass: Scheideweg-Voranalyse §27.11 (gegengeprüft).

**Entschieden — HZ1 (von 4):**
- **Zwei Größen, getrennt:** das **Messfenster** ist der Prüfmaßstab einer Hebel-Zelle (E-223); die **Haltedauer** gehört zu Führung
  und Ausstieg der Regel (E-170 F-B übernimmt G18 §4). So schon E-6: *„H24 ist das Messfenster, nicht die Haltedauer.“*
- **Messfenster je Hebel-Regel, vor der Messung im Messplan festgelegt:** Vorgabe **24 h** (E-6), Obergrenze **5 Tage** (E-6:
  Positionsführung 0–5 Tage; auf einem Zeitraum von ≈ 1 Jahr ist nur bis H = 5 messbar, G7-Messplan G7-1). Eine Ereignis- oder
  Meide-Regel darf ein längeres Fenster haben, wenn es vorab festgelegt ist. Kein Suchen des besten Fensters nach dem Blick (Suchpreis).
- **Haltedauer je Regel aus ihrem Ausstieg.** REGEL0 bleibt bei 24 h Messfenster und 24 h Haltedauer (Betriebsregel Schritt7 §23.68,
  `regel0_messstand.REGEL_H = 24`). TP/SL gepaart (W-XII, E-189) und Ereignis-Ausstieg (W-XV, E-192) haben Platz.
- **Haltedauer über 24 h heißt: eigene ATR-Hebelstufe** für die Liquidation binnen **der Haltedauer** (*Klarstellung nach Gegenprüfung:
  die Liquidationsgefahr hängt an der Haltedauer, nicht am Messfenster*) — die Betriebsstufe (`regel0_rechnung.hebel_anker`, Modell
  K6/2.681) zielt auf die erste Liquidation binnen 24 h. Die Liquidationsgefahr ist Schutz und Teil der Regel; die Kosten längeren
  Haltens bleiben nachgelagert (Regel 2) und stehen als Fakt in der Mail (Schritt7 §23.68).
- **Im Raster:** eine Hebel-Zeile je Richtung, keine Teilung kurz/mehrtägig; der Prüfmaßstab einer Hebel-Zelle nennt ihr Messfenster
  (*„trägt auf H = …“*). G18 §8 *„24 h bis Tage“* bleibt als Rahmen, E-6 unverändert. Regel 1 ist nicht berührt (eine Haltedauer ist
  ein Ausstieg, kein Einstiegsauslöser).

Nicht gewählt: HZ2 Messfenster fest 24 h · HZ3 Messfenster und Haltedauer fest 24 h · HZ4 zwei Hebel-Zeilen kurz/mehrtägig.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **N, Frage 7 (Spot Kern: wo steht der Sparplan).**

*(Ziel-Stufe „Signal“ der Zeile Hebel Long nach Messnorm mit Messfenster je Regel: **E-247**; ein Ausstieg, der Teil der Einstiegsregel ist, wird mit ihr gemessen und trägt ihre Stufe (Lesart §27.21).)*
*(Zeile Hebel Long, **E-249**: ATR-Stufe als Teil jeder Einstiegsregel und Haltedauer als Teil der Regel sind Muss; eine eigene Stufe für längere Haltedauer ist Bau.)*
*(Zeile Hebel Short, **E-253**: Messfenster je Regel gilt gespiegelt auch für Short.)*
*(Zeile Hebel Short, **E-256**: ATR-Stufe für Short (Liquidation über dem Kurs) als Teil jeder Short-Einstiegsregel ist Muss; ihre Werte sind Messung.)*
*(Prüfmaßstab einer Hebel-Zelle mit Messfenster je Regel: Gestalt festgelegt in **E-257** (Messnorm in der Zeit).)*
*(Neben dem Messfenster nennt jede Hebel-Regel nach **E-258** ihren Rückblick L — wie weit sie zurückschaut; er bestimmt Deckungsprüfung und Invarianzprobe.)*
*(Größe neben dem Urteil: **E-259** (ZA1) — MAE im Messfenster ist nicht das Risiko über die Haltedauer; als Pflichtauskunft ausgewiesen, mit diesem Vorbehalt.)*

# E-226 · N Frage 7: Spot Kern — Sparplan bleibt Grundlinie, am Boden zusätzlich investieren (K2, Lesart); Einstiegszelle „gewichteter Kauf am Boden“ (07.12.2026)

Nutzer 07.12.: *„…hier sollte maximales DCA erfolgen also gewichteter kauf am Boden.“* · auf die Frage *„Woher soll das Mehr am Boden
kommen?“* (Knöpfe: „K2 Zusatzgeld“, im Knopf empfohlen / „K1 Umverteilen“): *„ja stärker investieren“* — **als K2 gelesen** (nicht
eindeutig: ein „ja“ auf eine Entweder-oder-Frage). Anlass: Scheideweg-Voranalyse §27.12.

**Entschieden — K2 (Lesart):**
- **Der Sparplan** bleibt beim Nutzer, Grundlinie und Nullpunkt der Zeile Spot Kern, keine Zelle; keine Raten-Mail (E-148). Dass die Rate
  selbst gleich bleibt, folgt aus der Lesart K2 — der Nutzer sprach auch von DCA *„primär in einem tiefen Bärenmarkt“*; das wäre K1-nah
  und ist bei Gelegenheit zu bestätigen.
- **Einstiegszelle Spot Kern:** *gewichteter Kauf am Boden* mit **zusätzlichem Geld** (Reserve), über den Sparplan hinaus.
- **Ziel-Stufe „Signal“** ist *Einordnung* aus §27.12 (passt zur Vorgabe 24.11.), vom Nutzer **nicht eigens bestätigt**. Heute-Stufe,
  Muss/Soll/Kann und ausführbar beim Füllen (E-223). ⚠️ Unter der Messnorm ist ein Bodenkauf nicht nachweisbar (§27.13) — ob ein
  eigener Prüfmaßstab für seltene Ereignisse gelten soll, ist eine eigene Frage.
- **Vergleich je Herkunft der Reserve** (offen, wie die Herkunft): frisch verfügbares Geld → ein Euro am Boden gegen einen Euro an
  beliebigen Tagen (ersetzt für diese Zelle K-5, E-61) — ⚠️ **das ist schon gemessen** (Spot §8.9 F2-H1, seit 2017 *nicht gestützt*);
  Reserve aus dem Teilverkauf (E-68 D2 (b) *„Geld für den nächsten Boden“*, Rückkauf E-69) → Teilverkauf und Rückkauf gegen Halten
  (Spot §12.9, hängt an einem Ereignis); wartendes Geld → Wartekosten (F2). Nicht DCA mit gleichem Kapital — das wäre Umverteilen
  (= Fassung 3, E-64), gemessen, trägt nicht (Spot §8.11).
- **Auslöser ist die Lage (Boden), nie der Kalender** (Regel 1); der 4-Jahres-Rhythmus bleibt Fakt (E-132, E-190).
- **Beim Füllen offen:** Herkunft und Einsatz der Reserve (auf einmal oder gestaffelt; Messer-Risiko F2-H2).

*Berichtigung nach Gegenprüfung (07.12.):* in §27.12 stand, K2 sei *„die andere Frage“* und ungemessen — falsch; die Frage „Euro am
Boden gegen Euro an beliebigen Tagen“ ist F2-H1. Neu prüfbar ist sie nur **vorwärts** (Boden 2026 ff.) oder teilweise auf ETH.

Nicht gewählt: K1 umverteilen · SP1b Ziel-Stufen aller Zellen sofort · SP2 Sparplan als Zelle · SP3 nur Information · SP4 keine Zeile
Spot Kern. **Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **N, Frage 8 (woran das System den Boden erkennt).**

*(Sparplan und Herkunft geändert durch E-227 und E-231: Sparplan bedingt; Pause-Raten werden umverteilt statt K2, Vergleich für sie DCA mit gleichem Kapital. Lesart K2 für Zusatzgeld vom Nutzer bestätigt durch E-233.)*

**Nachtrag 07.12.2026 — Nutzerbild, noch NICHT entschieden:** *„ich stelle mir das so vor - für dich zur info BTC war am 04.12.26 bei ca 41K Dollar sparpläne laufen nicht im bullenmarkt weiter bzw. durch z.B. kaufen und DCA bis max 70 k und in seltenen Absturzphasen, das maximum herausholen.“*
- **Was das Bild sagt:** der Sparplan selbst wird **bedingt** — er pausiert im Bullenmarkt, läuft unter einer Obergrenze (Beispielzahl
  70.000 $, keine Prüfvorgabe) und holt in seltenen Absturzphasen das Maximum heraus. **Offen bleibt, woher das Mehr kommt** (ausgesetzte
  Raten · zusätzliches Geld · ausgesetzte Raten bleiben außerhalb); die Lesart K2 ist damit weder bestätigt noch widerlegt.
- **Das widerspricht E-226 oben:** dort ist der Sparplan *keine Zelle* und *keine Raten-Mail* (E-148), SP2 *„Sparplan als Zelle“* nicht
  gewählt. Ein bedingter Sparplan steht in Meiden (aussetzen) und Einstieg (darunter, Maximum im Absturz) — so schon in E-224 als
  *„Sparrate aussetzen“* vorgesehen — und braucht eine Mail beim Wechsel (berührt E-148). Darum eigene Entscheidung (**E-227**) nach
  Nutzerbestätigung; Vorlage §27.13 b.
- **Gemessen dazu** (Spot §8.9, §8.11): die **Pause** entspricht Fassung 2 (*warten*; Wartekosten — BTC Start 2017: Zufallszonen 0,59 ×,
  echte Zone 0,82 × DCA), die **Stufen am Zuflusstag** Fassung 3 (*gewichten*; BTC 3 von 8 Starts, ETF-Markt 0,985). **Beide tragen
  nicht** gegen DCA mit gleichem Kapital; Ursache: das Klima war in den stärksten Anstiegsjahren am teuersten (q 2017 0,90 · 2021 0,79 ·
  2024 0,65). Bleiben die ausgesetzten Raten außerhalb, ist der Maßstab F2-H1 — ebenfalls nicht gestützt. Eine weitere Kaufregel auf
  denselben Daten wäre Fassung 4, also Beschreibung (E-63); gemessen wird nicht in P2 (E-216).

*(Gewichtung des Zusatzgelds je Asset in der Einstiegszelle: Nutzervorgabe E-239 — primär BTC, dann ETH; Verteilung nachgefragt.)*
*Nachtrag 09.12.:* „eigener Prüfmaßstab für seltene Ereignisse“ — **beantwortet durch E-242** (Ereignis-Maßstab, eigene Stufe).
*Nachtrag 09.12.:* „wartendes Geld → Wartekosten (F2)“ ist **kein Maßstab** mehr, nur ausgewiesen — E-242, Nachtrag.
*(Für die Pause-Raten wirken die Wartekosten nach E-243 über die Freigabe wieder als Hürde.)*
*(Ziel-Stufe „Signal“ — vom Nutzer bestätigt durch **E-244** (ZS1) **in der Form „Signal (Ereignis)“** (E-242), nicht als Messnorm-Signal; für alle fünf Hinweis-Gruppen der Zeile.)*
*(Muss/Soll/Kann der Zeile Spot Kern: **E-245** — alles Muss.)*

# E-227 · N Frage 8 a: der Sparplan Spot Kern wird bedingt — Pause im Bullenmarkt, Maximum im Absturz (P1) (07.12.2026)

Nutzer 07.12.: *„P1 ja, bedingt“* · Anlass: Scheideweg-Voranalyse §27.13 b; Nutzerbild: *„sparpläne laufen nicht im bullenmarkt weiter
bzw. durch z.B. kaufen und DCA bis max 70 k und in seltenen Absturzphasen, das maximum herausholen.“*

**Entschieden — P1 (von 3):**
- **Der Sparplan Spot Kern ist bedingt** und steht damit in den Zellen der Zeile: **Meiden** = Rate aussetzen im Bullenmarkt · **Einstieg**
  = Rate unter der Grenze, **Maximum im Absturz** (der gewichtete Kauf am Boden aus E-226).
- **Nullpunkt** der Zeile bleibt **DCA ohne Bedingung** (regelmäßiges Kaufen). Der **Prüfmaßstab ist offen** — die Messnorm gibt bei
  H = 180 T nie einen Befund (§27.13); die Vergleiche je Herkunft der Reserve aus E-226 gelten weiter, bis sie geklärt ist.
- **Mail nur beim Wechsel** — aussetzen · wieder aufnehmen · Maximum —, sonst Statusseite (E-223, *jede Mail eine Handlung*). Keine Mail
  je Rate.
- **Ändert E-226** (dort: Sparplan *keine Zelle*, SP2 nicht gewählt; die Lesart K2 *„mit zusätzlichem Geld“* ruht, bis die Herkunft
  geklärt ist), **E-148** (keine Raten-Mail; Klima-Ampel im Betrieb nicht gebaut — jede Fassung von 8 b braucht ein Lagemaß im Betrieb)
  und **E-69** (*„monatlich gleicher Betrag“*). Berührt E-132 (Kaufzeitpunkte Kern tragen nicht, so schon E-224). Die Ausführung bleibt
  beim Nutzer (E-148: Sparplan, *„den der Nutzer schon selbst führt“*; E-69).
- **Heute-Stufe ehrlich:** die verwandten Messungen tragen nicht — Fassung 2 (*warten*) und Fassung 3 (*gewichten*) gegen DCA mit
  gleichem Kapital (Spot §8.9, §8.11). Die Pause *nur im Bullenmarkt* selbst ist **ungemessen**; dass sie weniger Wartekosten hat, ist
  Vermutung. Neu prüfbar nur vorwärts (E-63), nicht in P2 (E-216). Das steht in der Zelle, nicht verdeckt.
- **Regel 1:** auslösen darf nur die Lage, der Ratentermin ist der Zuflusstag (Spot §8.10).
- **Offen:** woran Pause und Absturz hängen (Frage 8 b; wählt 8 b die Marktphase, gilt *„hängt an F“*, E-220/E-219) · woher das Mehr im
  Absturz kommt (ausgesetzte Raten · zusätzliches Geld · ausgesetzte Raten bleiben außerhalb) · was mit dem Geld in der Pause geschieht
  · ob die BTC-Grenze auch die ETH- und SOL-Pläne steuert · Prüfmaßstab für seltene Ereignisse.
- ⚠️ **Offen, nach Gegenprüfung (07.12.) — die Wechselmail:** laut E-224 *unterdrückt* ein Meide-Eintrag nur, wenn seine Heute-Stufe
  **Signal** ist; laut E-223 erscheinen Bewertung und Information *„nie als eigene Mail“*. Die Heute-Stufe hier ist nicht Signal (s. o.).
  Eine eigene Mail beim Wechsel ist damit eine **Ausnahme** von E-223/E-224 — das stand in der Vorlage P1 nicht; Nutzerfrage §27.13 c.

Nicht gewählt: P2 E-226 unverändert · P3 Pause nur als Information.
*Berichtigt 07.12. nach Gegenprüfung: Prüfmaßstab, „Ändert“, Heute-Stufe, Offen-Liste; Wechselmail als offene Frage.*
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **§27.13 c Wechselmail, dann N Frage 8 b.**

*(Offen-Punkt „was mit dem Geld in der Pause geschieht“ beantwortet durch E-231: sammeln und am Boden einsetzen. „Woher das Mehr kommt“ beantwortet durch E-231 und E-233 (Zusatzgeld ja) — ob der Teilverkaufs-Erlös (E-232) dazukommt: Frage 10; „K2 ruht“ beendet durch E-233.)*

*(Offen „ob die BTC-Grenze auch die ETH- und SOL-Pläne steuert“: ja, E-236 — eine Wechselmail für alle drei, je Asset der eigene Stand als Fakt.)*
*Nachtrag 09.12.:* Prüfmaßstab — **beantwortet durch E-242**.
*Nachtrag 09.12.:* Prüfmaßstab der Pause-Raten — **E-243** (W7 F); der Nullpunkt DCA ohne Bedingung ist dort die Freigabe-Schwelle.
*(Nachtrag 16.12.: Pause-Maß = q, still bis zur Freigabe W7 F (AN3s) — **E-272**.)*
*(Geändert durch **E-317**, 19.12.: Kaufstufen kaufen jetzt selbst.)*

# E-228 · §27.13 c: Wechselmail des bedingten Sparplans als Hinweis mit Vorbehalt — ausdrückliche Ausnahme von E-223/E-224 (WM1) (07.12.2026)

Nutzer 07.12.: *„ja WM1 mit vorbehalt - wichtig wäre die bestätigung über eine kapitulation welche bisher in fast allen bärenmärkten der fall war - dies ist zwar keine 100 prozentige sicherheit aber ziel sollte sein den Bodenbereich sauber einzugrenzen.“*

**Entschieden — WM1 (von 2):**
- Beim **Wechsel** des bedingten Sparplans (aussetzen · wieder aufnehmen · Maximum, E-227) kommt eine **eigene Mail als Hinweis mit
  Vorbehalt** (*„gemessen nicht belegt“*) — in der Form wie der K1-Hinweis aus E-69 (dort in der Klima-Ampel, hier als eigene Mail).
  Keine Mail je Rate; die Ausführung bleibt beim Nutzer.
- **Lesart:** *„mit vorbehalt“* = der Vorbehalt in der Mail; der Wechsel **„Maximum“** wartet auf die **Kapitulationsbestätigung** aus
  Frage 8 b (so folgt es aus dem Nachsatz des Nutzers).
- **Ausdrückliche Ausnahme** für die Zeile Spot Kern von E-223 (Bewertung/Information *„nie als eigene Mail“*) und E-224 (Meiden
  unterdrückt nur bei Heute-Stufe Signal). Sonst gelten beide unverändert.
- **Nutzervorgabe zum Bodenmaß** (geht in Frage 8 b, §27.13 d): der Bodenbereich soll **sauber eingegrenzt** werden, mit **Bestätigung
  über eine Kapitulation**, wie sie *„in fast allen Bärenmärkten“* vorlag — *„keine 100 prozentige Sicherheit“*.

Nicht gewählt: WM2 nur Statusseite und Zusatz.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **N, Frage 8 b (Bodenbereich mit Kapitulation, §27.13 d).**

*(Inhalt der Wechselmail „Maximum“ erweitert um den Zusatzgeld-Hinweis „einsetzen“: E-233/E-234, Ort E-235 — keine neue Ausnahme.)*

*(Eine Wechselmail für alle drei Sparpläne BTC/ETH/SOL, Inhalt erweitert um den Stand je Asset als Fakt: E-236 — keine neue Ausnahme.)*

*(Inhalt der Wechselmail erweitert um die Bilanz der vergangenen Episoden in Einheiten gegen DCA, zerlegt in Timing und Wartekosten: E-243 — keine neue Ausnahme.)*
*(Zusatz „einsetzen“ der Wechselmail „Maximum“: dazu die Erinnerung ans Nachfüllen des bereitgehaltenen Geldes, **E-246**.)*
*(Nachtrag 16.12.: für „aussetzen“/„wieder aufnehmen“ gilt der Hinweis mit Vorbehalt erst nach der Freigabe — Abweichung **E-272**.)*
*(Geändert durch **E-317**, 19.12.: neue Mail-Anlässe.)*

# E-229 · N Frage 8 b: Bodenbereich Spot Kern — Zone und Sturz entscheiden, Kapitulationsmarken zählen sichtbar mit, Stufen in Dollar und Kanal auf der Statusseite (KM6) (07.12.2026)

Nutzer 07.12.: *„KM6 und Kanal - die Quelle kenne ich nicht ggf. wurde das nachgebaut wie du gesagt hast. Denke du solltest unsere eigene Variante prüfen und die wichtigsten Marken, Durchschnitte, etc. berücksichtigen“* · Anlass: Scheideweg-Voranalyse §27.13 d–f (gegengeprüft).

**Entschieden — KM6 (von 3):**
- **Regel:** der Bodenbereich wird durch die **Zone** (Klima q, E-64; Stufen q ≤ 0,20 / 0,10 / 0,05 — als Rückkauf-Hinweis aus E-69,
  als Kaufstufen des bedingten Sparplans aus E-227) eingegrenzt; eine **Kapitulation** = Kurssturz in Einheiten der eigenen Schwankung **in der Zone** bestätigt ihn und gibt die übrigen
  Stufen frei — **gestaffelt**, weil das Tief noch folgen kann (KB1). Der Wechsel „Maximum“ aus E-228 folgt daraus (Lesart E-228);
  welcher Topf an q und welcher an der Bestätigung hängt, bleibt offen.
- **Kapitulationsmarken zählen sichtbar mit:** gleich gewichtete Zählung „k von n verfügbaren“ (Umsatz, Funding, Breite, Fear & Greed),
  einheitliche Grenze gegen die eigene Geschichte, **in jeder Mail**, vorwärts mitgeschrieben; **sperrt nichts**, bis sie vorwärts belegt
  ist (§27.13 e).
- **Statusseite:** (1) die **q-Stufen als Dollar-Grenzen** (Kurs, bei dem q mit den Bezugsgrößen des Vortags die Stufe erreicht);
  (2) der **Kanal** aus dem Nutzerbild als Nachbau — einfacher Schnitt 550 T, Bänder ÷/× 1,5 und ÷/× 2 —, gekennzeichnet *„fremd, im
  Nachhinein gesetzt“*, ab jetzt mitgeschrieben. Die Wechselmail (E-228) nennt die Stufen in Dollar und den Stand im Kanal.
- **Kanal als Messkandidat** (Katalog §20.7, K44; Kapitulationszählung K45): Nachbau mit Vorbehalt; auf den bekannten Zyklen nur Beschreibung (E-63); 2026 zählt nicht als
  unabhängiger Test (das Nutzerbild reicht bis ≈ Mitte Nov. 2026).
- **Auftrag** (Nutzer): die **eigene Variante prüfen** — die wichtigsten Marken und Durchschnitte berücksichtigen → Vorabfestlegung
  §27.14 (in P2 nur Beschreibung, E-216; Prüfzeit nach E-200).
- **Offen:** Töpfe (E-69 Rückkauf aus der Teilverkaufs-Reserve gegen E-227 Maximum des Sparplans) · Geschichte am NB (kein
  CoinMetrics-Lader, 550 T > 500 T Betriebskopie, Funding dort nur Symbolliste) · robots.txt und Bedingungen (CoinMetrics, Fear & Greed)
  · ETH/SOL · Herkunft des Mehr · Prüfmaßstab für seltene Ereignisse · Quelle des Bildes.
- *Berichtigt 07.12. nach Gegenprüfung:* „Maximum damit bestimmt“ als Lesart gekennzeichnet, Offen-Liste ergänzt, Kaufstufen auf E-227.

Nicht gewählt: KM5 (Kanal nur Messkandidat) · KM7 (Kanal ersetzt die Zone). Quelle des Bildes: dem Nutzer nicht bekannt.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **§27.14 Vorabfestlegung der eigenen Variante (Freigabe).**

*(Offen „Herkunft des Mehr“ beantwortet durch E-231 (Pause-Raten) und E-233 (Zusatzgeld); Töpfe samt Teilverkaufs-Erlös (E-232) bleiben Frage 10. „Welcher Topf an q, welcher an der Bestätigung“: für das Zusatzgeld zum Teil durch E-234 — „bereithalten“ an der Zone, „einsetzen“ an der Bestätigung; Menge je Stufe offen.)*

*(Offen „ETH/SOL“: Steuerung der Sparpläne durch die BTC-Lage, E-236; K1 und Zusatzgeld je Asset: 11 b, 11 c — K1/K2 E-237, Zusatzgeld E-239.)*
*Nachtrag 09.12.:* Prüfmaßstab der Bodenregel — **beantwortet durch E-242**; der Einsatz der Pause-Raten an der Bodenregel wird nach **E-243** gemessen.
*(Muss/Soll/Kann: **E-245** (MS6) — Kapitulationsmarken samt Mitschreiben, Dollar-Stufen und Kanal sind Muss; Muss heißt vorsehen, nicht sperren und nicht vertrauen. Die Offen-Punkte „Geschichte am NB“ und „robots.txt und Bedingungen (CoinMetrics …)“ sind dort als Vorbedingungen **V2** und **V1** (Coin Metrics) für P3 gefasst; Fear & Greed dort als Quellenangabe (Bauanforderung).)*
*(Nachtrag 16.12.: weitere Teile nur an weiteren Kapitulationen derselben Episode (D-a) — **E-275**.)*
*(Geändert durch **E-317**, 19.12.: Umsatz wird Bedingung der echten Kapitulation.)*

# E-230 · Bodenregel E-229 bleibt in Fassung 1 — kein Nachjustieren nach dem Blick auf 2018 (07.12.2026)

Nutzer 07.12.: *„Fassung 1 bleibt“* · Anlass: Scheideweg-Voranalyse §27.14 Ergebnis (Siegel ae48e8a8, gegengeprüft).

**Entschieden:**
- Die Bestätigungsregel aus E-229 — **Sturz ≤ −3 σ an einem Tag, an dem das q des Vortags ≤ 0,20 ist** — bleibt **unverändert**, auch
  wenn sie 2018 knapp nicht anzeigte (19.11. q des Vortags 0,274; 20.11. 0,218; 24.11. Sturz −2,98 σ). Eine Änderung nach diesem Blick
  wäre Anpassung an die bekannte Stichprobe (E-63, Siegel §27.14: *„das Ergebnis ändert keine Zahl“*).
- 2018 hätte die **Staffel über q** trotzdem gegriffen (q ≤ 0,20 25 T, ≤ 0,10 8 T vor dem Tief); die Bestätigung betrifft nur die
  übrigen Stufen und das „Maximum“ (E-228).
- Eine Fassung 2 ist damit nicht ausgeschlossen, aber nur mit **Ursachenbegründung** und **neuen Daten** prüfbar (E-63; vorwärts, E-200 B).

Nicht gewählt: Fassung 2 jetzt vorlegen.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: offene Punkte aus E-229 (Töpfe, ETH/SOL, Herkunft des Mehr,
Prüfmaßstab), dann das Füllen der Zellen.
*(Nachtrag 16.12.: für die Pause-Raten gilt S-b1 — erst ab Bestätigung; ohne Bestätigung bleibt das Geld sidelined, keine Rest-Regel; die 2018-Begründung trägt für sie nicht mehr — **E-273**.)*
*(Geändert durch **E-317**, 19.12.: Bodenregel Fassung 2 mit Umsatz.)*

# E-231 · N Frage 9 a: Raten, die im Bullenmarkt pausieren, sammeln sich und werden am Boden eingesetzt (A1) (07.12.2026)

Nutzer 07.12.: *„ja A1“* · Vorlage: Scheideweg-Voranalyse §27.15 (gegengeprüft; drei Schalter 9 a/9 b/9 c).

**Entschieden:**
- Die Raten, die der bedingte Sparplan im Bullenmarkt **aussetzt** (E-227), **sammeln sich** und werden **am Boden eingesetzt** — über die
  q-Stufen und die Kapitulationsbestätigung (E-229, Fassung 1 nach E-230; **was an den Stufen und was an der Bestätigung hängt, bleibt
  offen — Frage 10**). Das System gibt **Hinweise**, Ausführung beim Nutzer; wo das Geld wartet, entscheidet der Nutzer (Kosten/Steuer
  nachgelagert, Regel 2).
- **Wartekosten entstehen im System** (anders als bei A2): das gesammelte Geld ist im Bullenmarkt nicht investiert.
- **Vergleich der Zelle:** bedingter Plan gegen **DCA ohne Bedingung bei gleichem eingezahltem Kapital** (Nullpunkt E-227). Beim
  Messplan festzulegen: Zielgröße, Bewertung des am Stichtag noch wartenden Geldes, Regel für nicht eingesetzte Reste (z. B.
  12-Monats-Regel wie Spot §12.11).
- **Begründung aus Aufbau und Nutzerbild, nicht aus Messung:** die Pause selbst ist **ungemessen**; verwandt tragen **Fassung 2** (*das
  ganze Kapital wartet auf die Zone*; BTC Start 2017 0,82 × DCA, §8.9) und **Fassung 3** (*Rate gewichten*; BTC 3 von 8, §8.11) nicht.
  Das steht als **Heute-Stufe** ehrlich in der Zelle; in P2 wird nicht gemessen (E-216), vorwärts erst nach dem Bau (E-200 B).
- Die **Größe** des Topfs hängt an der **Pause-Regel** (offen; Vorschlag Rang q, AN3, §27.13 b/d).

**Ändert E-226** (für die Pause-Raten): (i) *„ja stärker investieren“* ist hier **Umverteilen über die Zeit, K1-nah** (vgl. Lesart
„K1 Umverteilen“ in E-226), nicht Lesart K2; (ii) die Einstiegszelle *„mit zusätzlichem Geld (Reserve), über den Sparplan hinaus“* gilt
für diese Raten nicht — sie speist sich aus den gesammelten Raten; (iii) der Vergleich ist für diese Raten **DCA mit gleichem Kapital** —
entgegen E-226 (*„nicht DCA mit gleichem Kapital — das wäre Umverteilen (= Fassung 3) … trägt nicht“*); das ist bewusst so, die
Heute-Stufe sagt es. Ob am Boden **zusätzlich** Geld von außen kommt (Lesart K2), bleibt offen (**9 c**).
**Beantwortet aus E-227:** Offen-Punkt *„was mit dem Geld in der Pause geschieht“* — erledigt; *„woher das Mehr kommt“* — zum Teil
(9 b, 9 c offen). *„K2 ruht, bis die Herkunft geklärt ist“* gilt nur noch für das Zusatzgeld (9 c); *„Vergleiche je Herkunft aus E-226
gelten weiter“* ist für die Pause-Raten durch den Vergleich oben ersetzt. E-229 „Offen: Herkunft des Mehr“ ist damit nur zum Teil erledigt.

Nicht gewählt: A2 (Pause-Raten bleiben außen vor).
*Gegenprüfung 07.12. eingearbeitet:* Wartekosten als eigene Wirkung, Fassung 3, Umkehr des E-226-Vergleichs benannt, Aufteilung Stufen/
Bestätigung offen (Frage 10), Rückverweise in E-226/E-227.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **9 b** (gibt das System wieder einen K1-Teilverkaufs-Hinweis? — nach
Gegenprüfung neu geschnitten, der Topf ging in Frage 10; entschieden in E-232), dann 9 c, dann Fragen 10–12.

*(9 c entschieden in E-233: am Boden auch Zusatzgeld von außen, Lesart K2 dafür bestätigt; die Einstiegszelle „mit zusätzlichem Geld“
gilt für das Zusatzgeld wieder.)*

*(Nutzer 08.12. (E-239): *„Einzig BTC soll zur kapitulation und tiefen bärenmarkt primär akkumuliert werden und dann eth“* — ob das auch für die gesammelten Pause-Raten gilt, ist offen; Topf je Asset oder gemeinsam bleibt Frage 10.)*
*Nachtrag 09.12.:* Wartekosten nur ausgewiesen, kein Maßstab (E-242, Nachtrag); ob der Vergleich der Pause-Raten gegen DCA am Endvermögen so bleibt, ist **Frage 12 a**.
*(Frage 12 a entschieden in E-243: der DCA-Vergleich (iii) bleibt — als Freigabe; dazu urteilt der Rang gegen eine Paar-Nullwelt. Damit wirken die Wartekosten für die Pause-Raten über die Freigabe als Hürde — die Zeile oben gilt für sie nur noch für das Timing-Urteil.)*
*(Nachtrag 16.12.: bis zur Freigabe sammeln sich keine Pause-Raten (Pause still) — **E-272**.)*
*(Nachtrag 16.12.: Einsatz der Pause-Raten erst ab Bestätigung, ohne Rest-Regel — **E-273**.)*
*(Nachtrag 16.12.: Pause-Raten je Asset — **E-274**.)*

# E-232 · N Frage 9 b: der Teilverkaufs-Hinweis K1 kommt zurück — als Mail mit Vorbehalt und auf der Statusseite (07.12.2026)

Nutzer 07.12.: *„Mail und Statusseite wäre mein Ansatz - warum keine Mailempfehlung von deiner Seite?“* → nach Abwägung
*„ja, Mail und Statusseite als E-232“* · Vorlage: Scheideweg-Voranalyse §27.15, 9 b (gegengeprüft; meine Empfehlung war I2 nur
Statusseite, nach der Nutzerfrage auf Mail + Statusseite geändert).

**Entschieden:**
- Der **Verkaufsteil** des Hinweises K1 (Spot §12.11, Zeile „K1-Hinweis Verkauf“) kommt zurück: q war in diesem Zyklus über 0,90 und
  fällt unter **0,85 / 0,75 / 0,65** → *„Starke Überhitzung kippt — Teilverkauf erwägen (je ein Zehntel)“*. Jede Stufe einmal je Zyklus;
  **wieder scharf erst nach einer Zone (q ≤ 0,20) und erneutem q über 0,90** (Spot §12.8/§12.10; Zyklus = von Zone zu Zone). Der
  **Rückkauf-Hinweis** kommt damit **nicht** mit — er ist Frage 10.
- **Mail** beim Unterschreiten jeder Stufe (höchstens drei je Zyklus; fallen Stufen auf einen Tag, eine Sammelmail — beim Bau) **und
  Statusseite** (K1 scharf seit …, Stufen, Stand) — beides als **Hinweis mit Vorbehalt**, in der Form wie E-228. Die Ausführung bleibt
  beim Nutzer (E-69).
- **Vorbehalt in jeder Mail:** nach der vorab festen Regel **nicht stimmig** (Spot §12.9, BTC 3 von 6, ETH 3 von 5); beschrieben **samt
  Rückkauf in der Zone nach E-69** nie spürbar schlechter als Halten, 2017/2021 bis +16 % Stück — im Kern **ein** Ereignis (2021); bei
  **Entnahme** statt Rückkauf kostet K1 (dK1 BTC 0,66 · 0,85 · 0,90 · 0,99 · 1,00 · 1,00); **Frühauslösung** 06./11.01.2017 auf einen kurzen
  Ausschlag, danach keine Stufen für das Hoch 12/2017 (§12.8); seit 2023 bis 04.10.2026 kein Auslösen. Der genaue Mailtext folgt nach
  Frage 10 (welcher Rückkauf gilt, bestimmt, welche Zahlen zutreffen).
- **Ausdrückliche zweite Ausnahme** für die Zeile Spot Kern von **E-223** (Ausgabeort: Bewertung/Information *„nie als eigene Mail“*) —
  wie E-228. **E-224** liefert nur die Spalte **Führung/Ausstieg** (dessen Signal-Bedingung gilt für Meide-Einträge, hier nicht berührt).
  Begründung: ein Teilverkauf ist eine **Handlung** (*„jede Mail eine Handlung“*), betrifft einen gehaltenen Bestand, ist das Gegenstück
  zur Wechselmail (Verkauf oben statt Kauf unten), selten (bisher 2017, 2021), und auf der Statusseite allein ginge er unter.
- **Ändert E-148** in diesem Punkt: K1 wurde dort mit der Klima-Ampel gestrichen; die Streichung des Verkaufshinweises ist aufgehoben
  (das Lagemaß q kommt ohnehin über E-227/E-229). **Neue Zelle** der Zeile Spot Kern: Führung/Ausstieg.
- **Heute-Stufe:** Bewertung (Rückblick-Beschreibung, nicht stimmig) — kein Auslöser; Ziel-Stufe und Muss/Soll/Kann beim Füllen der
  Zellen (E-223). Gemessen wird in P2 nicht (E-216), vorwärts erst nach dem Bau (E-200 B).

**Offen:** Rückkauf und wohin der Erlös geht (ein Topf mit den Pause-Raten oder Rückkauf nach E-69 — **Frage 10**) · Geltung je Asset
(auf welchen Bestand sich „je ein Zehntel“ bezieht, eigener Hinweis für ETH/SOL — **Frage 11**; §12.9 ETH 1,10 · 1,15 · 1,02 · 1,00 · 1,00,
SOL 1,03 · 1,03 · 1,00 · 1,00) · der Zustand „scharf in diesem Zyklus“ braucht die q-Geschichte am NB (wie E-229) · Mailtext beim Bau.
*Gegenprüfung 07.12. eingearbeitet:* Wiederscharf nach Zone (§12.8), Ausnahme nur von E-223 (E-224 liefert die Spalte), nur
Verkaufsteil, Vorbehalt samt Rückkauf/Entnahme, Heute-Stufe in E-223-Begriffen, Geltung je Asset, Rückverweise.

Nicht gewählt: I1 kein Hinweis (E-148 bleibt) · I2 nur Statusseite (meine erste Empfehlung).
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **9 c** (kommt am Boden zusätzliches Geld von außen dazu? —
entschieden in E-233: ja), dann Fragen 10–12.

*(Geltung je Asset entschieden in E-237: K1 nur noch für BTC; ETH und SOL bekommen den K2-Hinweis aus derselben BTC-Lage, je ein Zehntel des eigenen Bestands; Ausnahme um die K2-Anlässe erweitert. Der K1-Vorbehalt *„samt Rückkauf … nie spürbar schlechter“* stützt sich auf den Rückkauf —
Nutzerhinweis E-237/E-238, Mailtext mit Frage 10.)*
*(Ziel-Stufe: **E-244** — „Signal (Ereignis)“; Muss/Soll/Kann: **E-245** — Muss.)*
*(Was „eine Zone“ für „wieder scharf“ heißt (ein kurzer Pendeltag?), ist beim Bau offen; Kandidat ist die Episodenregel aus **E-246**.)*
*(Nachtrag 16.12.: Vorbehalt mit den Entnahme-Zahlen (bei langen Starts Gewinnsicherung mit Preis); BTC vollständiger Ausstieg offen — **E-270**.)*

# E-233 · N Frage 9 c: am Boden legt das System auch zusätzliches Geld von außen nahe (C1) — Lesart K2 für Zusatzgeld bestätigt (07.12.2026)

Nutzer 07.12.: *„Sehr gute Entscheidung JA C1- da es u.U. bei starken unvorhersehbaren Kursverlusten zusätzliche Mittel erforderlich
sein können.“* · Vorlage: Scheideweg-Voranalyse §27.15, 9 c (gegengeprüft; meine Empfehlung C1, aus Nutzerwunsch und Aufbau, nicht aus
Messung — die Messung spricht weder klar dafür noch dagegen).

**Entschieden:**
- Am Boden legt das System **neben den gesammelten Pause-Raten** (E-231) auch **zusätzliches Geld von außen** nahe — **ohne Betrag**, als
  **Hinweis mit Vorbehalt**. Ob Geld da ist, wie viel und ob es eingesetzt wird, entscheidet der Nutzer; die Ausführung bleibt bei ihm
  (E-69). Wo das Geld bis dahin liegt, ist seine Sache (Kosten/Steuer nachgelagert, Regel 2).
- **Bestätigt die Lesart K2 aus E-226 für Zusatzgeld** — neben dem Umverteilen der Pause-Raten (E-231). Die Einstiegszelle *„mit
  zusätzlichem Geld (Reserve), über den Sparplan hinaus“* (E-226) gilt damit **für das Zusatzgeld** wieder (E-231 (ii) hatte sie nur für
  die Pause-Raten ausgesetzt).
- **Begründung des Nutzers:** bei starken, unvorhersehbaren Kursverlusten können zusätzliche Mittel nötig sein. Das passt zum
  **ausgewiesenen Risiko** in F2-H2 (kein Kriterium: BTC nach dem Zoneneintritt weitere −20 % in 2 von 4 Episoden — 2018 −30 %, 2022 −46 %;
  ETH in 8 von 11); **gestützt** ist dort nur, dass der Kurs nach 365 T meist über dem Einstieg lag (BTC 3 von 4, ETH 6 von 9). F2-H2
  begründet eher die **Staffel** als das Zusatzgeld. Es ist eine Begründung aus Vorsicht und Aufbau, **kein Nachweis**, dass ein Euro am
  Boden mehr bringt.
- **Vorbehalt in jedem Hinweis** (verwandt gemessen, Spot §8.9; A-Zone = 2 von 3 Bestandteilen im extremen Fünftel, nicht gleich q ≤ 0,20,
  ohne die q-Staffel nach E-229 und ohne Sturz): ein Euro in der Zone gegen einen Euro an beliebigen Tagen (F2-H1) ist seit 2017 **nicht gestützt** (BTC
  180 T +19 Pp, Rang 0,65 · 365 T +9 Pp, 0,60; ETH −69 Pp, 0,33 · −244 Pp, 0,23); ab 2023 nur Auskunft (BTC +37 / +67 Pp, je 0,94; ETH
  +71 Pp, 1,00 · +6 Pp, 0,49). **Fallendes Messer:** nach dem Zoneneintritt fiel BTC in 2 von 4 Episoden noch um mehr als 20 % (2018 −30 %, 2022 −46 %),
  ETH in 8 von 11. Wer Geld eigens für die Zone zurücklegt, trägt **Wartekosten** (F2-H3, Aufbau V2 gegen DCA: BTC vorn in 3 von 7
  Startjahren, 0,82 bis 1,21; Start 2017 0,82 ×, Zufallszonen 0,59 ×).
  Gesamtbild Spot §8.11: *regelmäßig kaufen ist nicht zu schlagen.* Der genaue Text folgt nach Frage 10.
- **Bis zu drei Geldquellen** der Einstiegszelle, **je mit eigenem Vergleich:** Pause-Raten gegen DCA ohne Bedingung bei gleichem Kapital
  (E-231) · **Zusatzgeld je Euro gegen einen Euro an beliebigen Tagen** (F2-H1; ersetzt **für das Zusatzgeld** K-5, wie E-226 — für die Pause-Raten gilt DCA mit gleichem Kapital weiter, E-231) · Teilverkaufs-Erlös
  gegen Halten (falls Frage 10 ihn eigens führt). Der Prüfmaßstab (**Frage 12**) muss alle drei abdecken. Je Euro nachrechenbar; Betrag
  und Befolgung kennt das System nur durch **Eintrag** des Nutzers.
- **Heute-Stufe:** Bewertung (nicht gestützt) — kein Auslöser; Ziel-Stufe und Muss/Soll/Kann beim Füllen der Zellen (E-223). Gemessen
  wird in P2 nicht (E-216), vorwärts erst nach dem Bau (E-200 B).

**Beantwortet / ändert:** E-226 Lesart K2 (*„nicht eindeutig“*) — **für Zusatzgeld vom Nutzer bestätigt** · E-227 *„K2 ruht, bis die
Herkunft geklärt ist“* — beendet; Offen-Punkt *„woher das Mehr im Absturz kommt“* — beantwortet (Pause-Raten E-231, Zusatzgeld E-233; ob
der Teilverkaufs-Erlös aus E-232 dazukommt: Frage 10) · E-229 *„Offen: Herkunft des Mehr“* — ebenso · E-231 *„Ob am Boden **zusätzlich**
Geld von außen kommt (…), bleibt offen (**9 c**)“* — beantwortet · E-226 *„Beim Füllen offen: Herkunft und Einsatz der Reserve“* — Herkunft
beantwortet, **Einsatz** (auf einmal oder gestaffelt) bleibt Frage 10.

**Offen:** **wo und wann** der Hinweis erscheint (Zusatz der Wechselmail E-228 — erweitert deren Inhalt um eine zweite Handlung — oder
Statusseite; an der Bestätigung oder an einer q-Stufe; 2018 hätte die Bestätigung nicht angezeigt, E-230) → **Frage 10** · Geltung je
Asset (ETH F2-H1 seit 2017 deutlich negativ) → **Frage 11** · Prüfmaßstab → **Frage 12**.
**Für Frage 10 vorgemerkt** (Lesart der Nutzerbegründung, nicht entschieden): Zusatzgeld als **Reserve für ein tieferes Tief** — also
eher an den späteren Stufen bzw. nach der Bestätigung als auf einmal beim Zoneneintritt (Risiko F2-H2; Staffel KB1, E-229) — **oder**
schlicht mehr Menge am Boden; Frage 10 legt beide gleichwertig vor. Nachteil „nach der Bestätigung“: 2018 hätte sie nicht angezeigt (E-230),
Zusatzgeld wäre nie nahegelegt worden. Eingang dazu: Nutzerbild „dynamisches DCA nach Risk Score“ (§27.15; fremd, im Nachhinein geeicht).

Nicht gewählt: C2 (nein; K2 aus E-226 aufgehoben).
*Gegenprüfung 07.12. eingearbeitet:* fallendes Messer in den Vorbehalt; F2-H2 „gestützt“ richtig wiedergegeben (Nutzergrund passt zum
Risiko, wird nicht davon gestützt); K-5 nur für das Zusatzgeld; „weder klar dafür noch dagegen“; A-Zone und Staffel genauer; Wartekosten
mit Spanne; Auslassung im E-231-Zitat gekennzeichnet; E-226 „Einsatz der Reserve“ → Frage 10; Vormerkung mit zweiter Lesart und Nachteil 2018.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **Frage 10** (Töpfe: ein oder zwei; Rückkauf/Erlös; was an den q-Stufen,
was an der Bestätigung hängt; wo und wann der Zusatzgeld-Hinweis kommt), dann Fragen 11–12, dann die Zellen.

*(Das **Wann** des Zusatzgeld-Hinweises entschieden in E-234: „bereithalten“ beim Zoneneintritt, „einsetzen“ an der Bestätigung; das Wo in E-235 (eigene Mail „bereithalten“, „einsetzen“ in der Wechselmail). Töpfe und Rest von Frage 10 später, Nutzer: *„Erst 10 klein“*.)*

*(Geltung je Asset in E-239: „einsetzen“ zeigt nach Nutzervorgabe primär auf BTC, dann ETH; Verteilung und SOL nachgefragt.)*
*Nachtrag 09.12.:* Prüfmaßstab (Frage 12) — **beantwortet durch E-242**, je Geldquelle mit ihrem Vergleich.
*(Ziel-Stufe: **E-244** — „Signal (Ereignis)“; Muss/Soll/Kann: **E-245** — Muss.)*

# E-234 · N Frage 10 a: der Zusatzgeld-Hinweis kommt zweistufig — „bereithalten“ beim Eintritt in die Zone, „einsetzen“ an der Bestätigung (W2) (07.12.2026)

Nutzer 07.12.: *„W2 zweistufig“* · vorher *„Erst 10 klein“* (von Frage 10 nur das Stück zum Zusatzgeld-Hinweis jetzt, die Töpfe später) ·
Vorlage: Scheideweg-Voranalyse §27.15, 10 a (gegengeprüft; meine Empfehlung W2, aus den Nutzerworten und dem Aufbau, nicht aus Messung).

**Entschieden — W2 (von 5):**
- Der Zusatzgeld-Hinweis aus **E-233** kommt in **zwei Stufen**:
  - **„bereithalten“** beim **Eintritt in die Zone** (q ≤ 0,20) — **je Episode**; *Setzung:* neue Episode nach mehr als 30 T außerhalb
    der Zone — das ist die Zählkonvention der Beschreibung §27.14, beim Füllen der Zellen zu bestätigen;
  - **„einsetzen“** an der **Kapitulationsbestätigung** (E-229 in Fassung 1, E-230: Sturz — Tages- oder 7-Tage-Rendite ≤ −3 σ — an einem
    Tag, an dem das q des Vortags ≤ 0,20 ist; §27.14).
- **Geregelt ist nur der Zeitpunkt der Hinweise** — nicht Menge, Staffel oder Topf (Frage 10, später) und nicht der Ort (Mail oder
  Statusseite: **10 b**). Das System nennt **keinen Betrag** und **führt nichts aus**; ob, wie viel und wo das Geld bereitliegt, entscheidet
  der Nutzer. Der Vorbehalt aus E-233 steht bei beiden Hinweisen.
- **Begründung aus den Nutzerworten und dem Aufbau, nicht aus Messung:** *„Wichtig ist, dass Fiat auf der Börse ist falls der Fall
  eintritt“* (dass daraus ein Systemhinweis folgt, ist Lesart; vom Nutzer mit W2 gewählt) · *„Es kann auch Bärenmärkte ohne Kapitulation
  geben, dann bleibt u.U. Geld Sidelined für später“* — ohne Bestätigung bleibt das Geld bereit, aber ungenutzt (2018).
- **Beschreibung dazu** (§27.14, BTC ab 2015, nach dem Blick, Daten bis 04.10.2026): der **Vorlauf** soll Zeit geben, das Fiat
  bereitzustellen (eine Überweisung braucht Zeit; wie viel, nicht geprüft) — von „bereithalten“ bis zum Tief 2015 −172 T, 2018 −25 T,
  **2020 kein Vorlauf** (+0 T), 2022 −175 T (durch das Fenster abgeschnitten; die Episode begann schon 11.05.2022, ≈ −182 T).
  **Bestätigung:** 2015 −1 T, 2018 **keine**, 2020 +1 T; **2022 zweimal** — zuerst am **13.06.2022** (Zwischentief = Gegenfall 2022-06; zum Tief
  09.11. −149 T, Kurs +42 % darüber, danach noch rund −30 %), dann −1 T vor dem Tief. **Fehlhinweise „bereithalten“:** 2 von 8
  Zonenepisoden außerhalb aller Ereignisfenster (2023-05, 2023-08); dazu 2026 im Fenster eines Gegenfalls (vorläufig). **Die Bestätigung
  ist kein Tief-Beweis:** 3 von 6 Episoden der Regel an keinem Boden (2015-08; Gegenfälle 2022-06, 2026-06 vorläufig).
- **„Je Episode“** statt einer Wiederscharf-Regel wie bei K1 (erst nach q über 0,90): laut Spot §12.9 kam q seit 2023 nie über 0,90
  (Daten bis 04.10.2026); eine Regel genau wie K1 hätte die Zonenepisode 2026 daher nicht gemeldet (**Folgerung, nicht gerechnet**; eine
  mildere Bedingung ist damit nicht widerlegt).
- **Wartekosten** (F2-H3) sind eine Ertragsgröße, keine Gebühr — sie entstehen, sobald der Nutzer Geld eigens zurückhält; liegt es auf
  der Börse, kommt das **Verwahrrisiko** dazu (Nutzer: FTX). Beides gehört in den Vorbehalt bzw. die Beschreibung, nicht in den Auslöser.
- **Heute-Stufe:** Bewertung — kein Auslöser; Ziel-Stufe und Muss/Soll/Kann beim Füllen (E-223). Keine Messung in P2 (E-216), vorwärts
  nach dem Bau (E-200 B).

**Legt fest (aus Frage 10, nur für das Zusatzgeld):** „einsetzen“ kommt **an der Bestätigung**, nicht schon an q ≤ 0,10 / 0,05 (W3 nicht
gewählt); **wie viel danach je Stufe** eingesetzt wird, bleibt Frage 10 (Eingang „dynamisches DCA“, §27.15). Für die Pause-Raten bleibt die
Aufteilung offen (E-231). **Beantwortet aus E-233:** *„wo und wann der Hinweis erscheint“* — das **Wann**; das Wo ist 10 b.
**Offen:** **10 b** — „bereithalten“ ist ein **neuer Anlass**: als Mail wäre das eine **dritte Ausnahme von E-223** oder eine Erweiterung
von E-228; nur auf der Statusseite geht der Vorlauf leicht verloren; „einsetzen“ passt zum bestehenden Anlass „Maximum“ der Wechselmail
(E-228) · **Ende von „bereit“**, wenn keine Kapitulation kommt (Rest-Regel, Frage 10) · **„einsetzen“ einmal je Zonenepisode oder bei jeder
Bestätigung?** — innerhalb einer Episode gab es zwei (2022: Juni und November; 2015: Januar am Boden, August nicht); bei „einmal“ hätte
2022 der Hinweis bei +42 % über dem Tief gestanden (Frage 10, Menge je Zeitpunkt) · Geltung je Asset (Frage 11) · Prüfmaßstab (Frage 12)
· die q-Geschichte am NB (wie E-229).

Nicht gewählt: W1 ein Hinweis an der Bestätigung · W3 einsetzen schon an q ≤ 0,10 / 0,05 · W4 bereithalten mit „wieder aufnehmen“ ·
W5 Bestätigung, sonst ersatzweise q ≤ 0,10.
*Gegenprüfung 07.12. eingearbeitet:* „nicht an den q-Stufen“ auf W3 begrenzt (Menge je Stufe bleibt Frage 10); erste Bestätigung 2022 =
Gegenfall 2022-06 (13.06.), zweite −1 T; offen „einmal oder je Bestätigung“; 30 T als Setzung; K1-Schluss aus §12.9 belegt und als
Folgerung gekennzeichnet; Fehlhinweis 2026 im Gegenfall-Fenster; Zweck des Vorlaufs, 2020 ohne Vorlauf; Sturz Tag oder 7 Tage;
Episodenbeginn 2022 11.05.; Rückverweis in E-229.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **10 b** (wo erscheinen die beiden Hinweise?), danach Frage 11 ETH/SOL,
Frage 12 Prüfmaßstab, die Zellen; Töpfe (Rest von Frage 10) später.

*(10 b entschieden in E-235: „bereithalten“ als eigene Mail mit Vorbehalt + Statusseite, „einsetzen“ als Zusatz der Wechselmail „Maximum“ + Statusseite.)*

*(Geltung je Asset: Zusatzgeld E-239 — primär BTC, dann ETH; dass die Mail „bereithalten“ nennt, für welche Assets „einsetzen“ gilt, ist offen — vorgeschlagen in §27.17.)*
*(Ziel-Stufe: **E-244** — „Signal (Ereignis)“; Muss/Soll/Kann: **E-245** — Muss.)*
*(Setzung „neue Episode nach mehr als 30 T außerhalb der Zone“ beim Füllen **ersetzt** durch **E-246** (EP6): neue Episode erst, wenn q dazwischen über 0,50 war; dazu Nachfüll-Erinnerung im Zusatz „einsetzen“.)*
*(Nachtrag 16.12.: W2 gilt auch für die Pause-Raten — **E-273**.)*
*(Geändert durch **E-317**, 19.12.: einsetzen schon an den Stufen.)*
*(Dazu **E-318**, 19.12.: gilt wieder für die Cashreserve, der Stufenkauf läuft daneben.)*

# E-235 · N Frage 10 b: „bereithalten“ als eigene Mail mit Vorbehalt + Statusseite, „einsetzen“ als Zusatz der Wechselmail „Maximum“ + Statusseite (O1) (08.12.2026)

Nutzer 08.12.: *„O1 Mail + Statusseite“* · Vorlage: Scheideweg-Voranalyse §27.15, 10 b (gegengeprüft; meine Empfehlung O1, aus Zweck
und Aufbau, nicht aus Messung).

**Entschieden — O1 (von 6):**
- **„bereithalten“** (E-234: Eintritt in die Zone q ≤ 0,20, je Episode) kommt als **eigene Mail** — *Hinweis mit Vorbehalt* (E-233),
  höchstens **eine je Zonenepisode** — und auf der **Statusseite** (*Hinweis „bereithalten“ seit …*).
- **„einsetzen“** (E-234: Kapitulationsbestätigung) kommt als **Zusatz der Wechselmail „Maximum“** (E-228; erweitert deren Inhalt um
  eine zweite Handlung, **keine neue Ausnahme**) und auf der **Statusseite** (*Hinweis „einsetzen“ am …*).
- *Absicherung:* fallen Zoneneintritt und Bestätigung doch auf **einen** Tag, kommt **eine Sammelmail** (wie E-232). Bisher nie
  (2020 +0 T / +1 T — zwei Mails an zwei aufeinanderfolgenden Tagen); nach E-230 verlangt die Bestätigung das q des **Vortags** ≤ 0,20,
  am ersten Zonentag liegt es darüber — auf welches q sich der Zoneneintritt bezieht, ist beim Bau zu klären.
- **Dritte ausdrückliche Ausnahme** für die Zeile Spot Kern von **E-223** (Bewertung/Information *„nie als eigene Mail“*), nach E-228
  und E-232. Begründung **ähnlich** E-232: eine **Handlung** des Nutzers (Fiat bereitstellen, Überweisung braucht Zeit — der Zweck des
  Vorlaufs aus E-234), **selten** (Beschreibung §27.14: 8 Zonenepisoden seit Mitte 2014, ≈ 0,7 je Jahr), ginge auf der Statusseite allein
  unter. Anders als E-232 kein Kauf oder Verkauf, sondern eine vorbereitende Überweisung. Datenstand der Beschreibung: bis 04.10.2026.
- **Form:** Hinweis mit Vorbehalt, **kein Signal** (Heute-Stufe Bewertung); **kein Betrag**, **keine Ausführung**. Die Statusseite nennt
  **Hinweise**, nicht die Ausführung — Befolgung kennt das System nur durch Eintrag des Nutzers (E-233). Der Zoneneintritt ist ein
  **Fakt**; er löst einen Hinweis aus, keine Handlung des Systems (Regel 4 nicht berührt; Gebühren und Regel 2 ebenso nicht).
  *Lesart von E-229:* die Kapitulationszählung „k von n“ steht *„in jeder Mail“* (nicht auf der Statusseite), also auch in der Mail
  „bereithalten“ — E-229 legte das fest, als es nur die Wechselmail gab; ob es auch für die K1-Mails (E-232) gilt, beim Bau.
- **Bewusst in Kauf genommen** (Vorlage, Nachteile O1): (a) E-223 wird weiter ausgehöhlt — die Zeile Spot Kern trägt jetzt aussetzen ·
  wieder aufnehmen · Maximum · bis zu drei K1-Mails · „bereithalten“; (b) **Fehlhinweise per Mail** — in 3 von 8 Zonenepisoden kein
  Boden (2023-05, 2023-08; 2026 im Fenster eines Gegenfalls, vorläufig); (c) wer auf die Mail hin früh bereitstellt (Vorlauf bis rund
  6 Monate — 2015 −172 T, 2022 ab Episodenbeginn ≈ −182 T), trägt länger **Wartekosten** und, liegt das Geld auf der Börse, **Verwahrrisiko** (FTX). (b) und (c) gehören
  in den **Vorbehalt** der Mail; der genaue Text folgt beim Bau.
- **Heute-Stufe:** Bewertung — kein Auslöser; Ziel-Stufe und Muss/Soll/Kann beim Füllen (E-223). Keine Messung in P2 (E-216), vorwärts
  nach dem Bau (E-200 B).

**Beantwortet:** E-234 *„Offen: 10 b“* · E-233 *„wo und wann der Hinweis erscheint“* — jetzt beides (Wann E-234, Wo E-235).
**Offen (Rest von Frage 10, später):** kommt „einsetzen“ **je Bestätigung** und gilt „Maximum“ bis dahin fort (*Annahme*, nicht
entschieden), gibt es beim zweiten Mal keinen Wechsel — dann ist zu entscheiden, ob diese Ausnahme auf eine eigene Mail „einsetzen“
erweitert wird · **Ende von „bereit“** und ob es eine Mail bekommt · macht Frage 10 den Zoneneintritt zum **Sparplan-Wechsel**
(Pause-Raten an q ≤ 0,20), fällt „bereithalten“ in **diese** Wechselmail und die dritte Ausnahme wird gegenstandslos · Mailtext beim
Bau · Geltung je Asset (Hinweise heute nur aus BTC-q, **Frage 11**) · Prüfmaßstab (**Frage 12**) · q-Geschichte am NB (wie E-229).

Nicht gewählt: O2 „bereithalten“ nur Statusseite · O3 Zusatz der nächsten Spot-Kern-Mail · O4 beide nur Statusseite · O5 beide als
eigene Mail · O6 zurückstellen bis Frage 10.
*Gegenprüfung 08.12. eingearbeitet:* Rückverweis in E-228; Sammelmail als Absicherung (q des Vortags, beim Bau); Vorlauf 2022 ab
Episodenbeginn; Datenstand; Zählung „k von n“ als Lesart; Fakt/Regel 4 ausdrücklich.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **Frage 11** (ETH/SOL), dann Frage 12 Prüfmaßstab, die Zellen; Töpfe
(Rest von Frage 10) später.

*(11 a entschieden in E-236: die BTC-Lage steuert alle drei Sparpläne, die Wechselmail zeigt je Asset den eigenen Stand als Fakt.)*

*(Geltung je Asset: E-239.)*
*(Ziel-Stufe: **E-244** — „Signal (Ereignis)“; Muss/Soll/Kann: **E-245** — Muss.)*
*(Episodenregel: **E-246** — auf den bekannten Daten 5 Zonen-Episoden statt 8, 0 statt 2 ohne Boden; die Zahlen hier (8 Episoden, ≈ 0,7 je Jahr) galten für die 30-T-Setzung.)*
*(Nachtrag 16.12.: „einsetzen“ an weiterer Kapitulation als eigene Mail mit Vorbehalt + Statusseite — die hier offen gelassene Erweiterung, **E-276**.)*
*(Nachtrag 16.12.: „Maximum“ ist ein Ereignis (Einsatz an der Kapitulation), kein Dauerzustand — die Annahme „gilt fort“ entfällt, V34 — **E-277**.)*
*(Geändert durch **E-317**, 19.12.: „bereithalten“ geht in der ersten Stufe auf.)*
*(Dazu **E-318**, 19.12.: „bereithalten“ bleibt, jetzt für die Cashreserve.)*

# E-236 · N Frage 11 a: die BTC-Lage steuert alle drei Sparpläne Spot Kern; die Wechselmail zeigt je Asset den eigenen Stand als Fakt (G1+) (08.12.2026)

Nutzer 08.12.: *„G1+ BTC + Fakt je Asset“* · Vorlage: Scheideweg-Voranalyse §27.16, 11 a (gegengeprüft; meine Empfehlung G1+, aus der
Lesart von E-64, dem Nutzerwort „sparpläne“ und dem Aufbau, nicht aus Messung).

**Entschieden — G1+ (von 7):**
- Die **BTC-Lage** — Klima q aus BTC (E-64), Zone, Kapitulationsbestätigung (E-229 in Fassung 1, E-230), Pause · wieder aufnehmen ·
  Maximum (E-227) — steuert die bedingten Sparpläne **BTC, ETH und SOL gemeinsam**. **Eine** Wechselmail (E-228) für alle drei.
- Dazu nennt die Wechselmail **je Asset den eigenen Stand als Fakt** — Rückgang vom eigenen Hoch, Stand gegen das eigene Tief des Zyklus
  bisher —, **ohne dass er etwas auslöst**. Information als Zusatz einer Handlungsmail (E-223), **keine neue Ausnahme**. Die genauen Größen
  folgen beim Bau. Die Entscheidung je Asset bleibt beim Nutzer; das System nennt keinen Betrag und führt nichts aus.
- **Begründung aus Lesart und Aufbau, nicht aus Messung:** Spot §8.10 *„Das Klima ist der Markt“* (E-64, dort für Fassung 3, BTC und ETH);
  Nutzerbild E-227 *„sparpläne“* in der Mehrzahl (Lesart: alle drei). **Gemessen:** ETH mit BTC-Klima (F3) gegen DCA 4 von 8, nicht stimmig
  — wie BTC; die Messung trennt BTC-Lage und eigene Lage für ETH nicht (eigenes q 0,94–1,04); SOL für den Einstieg ungemessen.
- **Bewusst in Kauf genommen** (Beschreibung nach dem Blick, §27.16; Daten bis 04.10./20.09.2026): die Tiefs von ETH und SOL liegen nicht
  immer bei BTC — 2018 und 2020 am selben Tag, **2022 ETH 144 T früher, SOL 50 T später**; an den BTC-Bestätigungen 2022 lag SOL +197 % /
  +153 % über dem **späteren** eigenen Tief (29.12.2022) und fiel danach noch −66 % / −60 % (SOL: ein Bärenmarkt, n = 1). Dieses asset-eigene Risiko wird durch den
  Fakt je Asset **sichtbar, nicht geregelt**; *Lesart (wie E-235):* es gehört in den Vorbehalt der Mail — beim Bau.
- **Heute-Stufe:** Bewertung — kein Auslöser; Ziel-Stufe und Muss/Soll/Kann beim Füllen (E-223). Keine Messung in P2 (E-216), vorwärts
  nach dem Bau (E-200 B). Dollar-Grenzen und Kanal (E-229) bleiben BTC-Kurse.
- **Regel 3:** kein Asset wird abgeurteilt — es geht um die Herkunft des Auslösers.

**Ändert / beantwortet:** **E-64** — die Lesart *„Klima aus BTC“* gilt jetzt auch für den **bedingten Sparplan** (E-227) und für **SOL**
(bisher Fassung 3, BTC und ETH) · **E-227** offen *„ob die BTC-Grenze auch die ETH- und SOL-Pläne steuert“* — ja · **E-229** offen „ETH/SOL“
— für die Steuerung der Sparpläne beantwortet (11 b, 11 c offen) · **E-228** — eine Wechselmail für alle drei Pläne, Inhalt um den Fakt je Asset erweitert (keine neue Ausnahme) · **E-234/E-235** *„Geltung je Asset (Frage 11)“* — der Zeitpunkt für ETH/SOL ist durch „Legt fest“ unten gebunden, das Ob bleibt 11 c.
**Legt fest (für 11 c):** gibt 11 c den Zusatzgeld-Hinweis auch für ETH/SOL, kommen „bereithalten“/„einsetzen“ dort zum **BTC-Zeitpunkt**
(E-234) — **ob** er für ETH/SOL gilt, bleibt 11 c. K1 je Asset bleibt 11 b.
**Offen:** **11 b** (K1 je Asset) · **11 c** (Zusatzgeld je Asset) · Topf je Asset oder gemeinsam (Rest von Frage 10, später) · die Größen
des Fakts je Asset und ob er auch auf die Statusseite kommt (beim Bau) · Datenlage am NB für „eigenes Hoch/Tief des Zyklus“ — Betriebskopie
500 T, wie die q-Geschichte E-229; *nachgeschlagen 08.12., nur lesend:* Zyklushoch SOL 18.01.2025, ETH 22.08.2025, BTC 06.10.2025 — das
SOL-Hoch liegt schon heute mehr als 500 T zurück ·
Prüfmaßstab (Frage 12).

*Gegenprüfung 08.12. eingearbeitet:* Rückverweis und Eintrag E-228; „späteres“ Tief 29.12.2022; Vorbehalt als Lesart; E-234/E-235
unter „beantwortet“; Regel 3; Statusseite beim Bau; Zyklushochs und 500-T-Grenze nachgeschlagen.
Nicht gewählt: G1 ohne Fakt je Asset · G2 eigene Lage je Asset · G3 Zone BTC, Bestätigung eigener Sturz · G4 nur BTC bedingt · G5 BTC und
ETH bedingt, SOL unbedingt · G0 zurückstellen.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **11 b** (K1 je Asset), dann 11 c, Frage 12, die Zellen; Töpfe später.

*(11 b entschieden in E-237: K1 für BTC, K2 für ETH und SOL, je ein Zehntel des eigenen Bestands, mit offenem Vorbehalt in jeder Mail.)*

*(E-241: „Legt fest“ bestätigt — auch das Zusatzgeld kommt für alle drei an der BTC-Bestätigung; ein eigener Zeitpunkt je Asset geht als Eingang in die Messung, P3.)*

*(11 c in E-239: Zusatzgeld „einsetzen“ nach Nutzervorgabe primär BTC, dann ETH — zum BTC-Zeitpunkt wie hier festgelegt; Verteilung und SOL nachgefragt; ob „primär BTC“ auch den Wechsel „Maximum“ aller drei Pläne betrifft, ist offen.)*
*(Ziel-Stufe: **E-244** — „Signal (Ereignis)“; Muss/Soll/Kann: **E-245** — Muss.)*
*(Nachtrag 16.12.: Topf je Asset — **E-274**.)*

# E-237 · N Frage 11 b: K1 für BTC, K2 für ETH und SOL — mit offenem Vorbehalt in jeder Mail (V3+) (08.12.2026)

Nutzer 08.12.: *„ok V3 mit Vorbehalt - bin der Meinung der Rückkauf ist mir zu riskant wenn es darum geht zu früh zu verkaufen.“* · vorher
*„Wäre eher für V3 - welche Nachteile ergeben sich daraus, wo wäre der Vorteil von V1?“* · Vorlage: Scheideweg-Voranalyse §27.16, 11 b samt
Nachtrag zur Nutzerfrage (gegengeprüft; meine erste Empfehlung V1 aus dem Aufbau, nach der Gegenprüfung des Nachtrags V3+). *Lesart:*
„V3 mit Vorbehalt“ = Option V3+ des Nachtrags.

**Entschieden — V3+ (von 7):**
- **BTC:** der K1-Hinweis wie E-232 (scharf nach Überhitzung, Fall unter 0,85 / 0,75 / 0,65; Schwelle ≥ oder > 0,90 beim Bau).
- **ETH und SOL:** der **K2-Hinweis** (Spot §12.8): scharf, sobald das **BTC-q** in diesem Zyklus 0,80 erreicht; *„Überhitzung lässt nach —
  Teilverkauf erwägen“* beim Fall **0,10 / 0,20 / 0,30 unter das Zyklushoch von q**; jede Stufe einmal je Zyklus, wieder scharf erst nach einer
  Zone (q ≤ 0,20). Auslöser bleibt die **BTC-Lage** (E-236) — zwei Schwellen aus derselben Lage.
- **„Je ein Zehntel“** bezieht sich auf den **eigenen Bestand je Asset** (frei + gestakt), wie gemessen (§12.3). Kein Betrag in Euro, keine
  Ausführung — Verkauf entscheidet der Nutzer.
- **Ort:** Mail mit Vorbehalt + Statusseite, wie E-232 — **Erweiterung der Ausnahme E-232** um die K2-Anlässe für ETH/SOL. Je Regel höchstens
  drei Hinweise je Zyklus (drei Stufen); fallen K1- und K2-Stufen auf einen Tag, eine Sammelmail. Mailtage je Zyklus damit bis zu sechs (2021
  wären es vier gewesen — Signaltage 21.01., 15.05., 16.05., 19.05., ausgeführt jeweils am Folgetag).
- **Vorbehalt in jeder K2-Mail** (der Nutzer hat V3 ausdrücklich *mit Vorbehalt* gewählt): (a) **zweiter Blick**, insgesamt **nicht stimmig**;
  das Vorab-Kriterium (BTC **und** ETH) ist erst nach dem Ergebnis je Asset aufgeteilt — ETH allein 5 von 5, SOL Auskunft 4 von 4; die Starts
  sind nicht unabhängig (alle enthalten 2024–26); die ETH-Höhe 1,86 (Start 2017) beruht auf **einem** Verkauf (30.01.2018); (b) der Vorteil 2024–26 kam aus der **Schwäche von ETH/SOL gegen BTC**, nicht aus dem
  Zeitpunkt — an denselben Tagen kostete K2 bei BTC 2–7 % Stück; (c) **früh verkauft:** K2 verkaufte ETH 01/2017 bei rund 10 $ und SOL 01/2021
  bei rund 3 $, beide stiegen danach um ein Vielfaches — **ob billiger zurückgekauft werden kann, ist offen**; das Risiko trägt der Nutzer
  (Nutzerhinweis unten); dazu das **unfertige Ende** — am Stichtag warteten bei ETH 9 %, bei SOL 30 % des Eingezahlten (Median der Starts) auf
  den Rückkauf (Rest nach 12 Monaten, Frist 06.02.2027); (d) **Regel 3 offen:** die **Nähe zum Asset-Vorurteil bleibt**, weil der Vorteil im ETF-Markt aus relativer Schwäche
  von ETH/SOL kam; 2017/18 und 2021 lag K2 auch ohne sie vorn. Gemessen war die BTC-Lage mit der **früher auslösenden Schwelle 0,80** bei
  ETH/SOL in jedem Start ≥ K1, mit Rückkauf und mit Entnahme. Datenstand: bis 04.10. bzw. SOL 20.09.2026. Genauer Text beim Bau.
- **Heute-Stufe:** Bewertung — kein Auslöser; Ziel-Stufe und Muss/Soll/Kann beim Füllen (E-223). Keine Messung in P2 (E-216), vorwärts nach
  dem Bau (E-200 B).

**Nutzerhinweis zum Rückkauf** (wörtlich oben; *Lesart, nicht entschieden*): der **Rückkauf** nach einem frühen Verkauf ist dem Nutzer
**zu riskant** — der Hinweis soll das Risiko des zu frühen Verkaufs nicht kleinreden. Daraus folgt hier nur der Vorbehalt (c). *Zweite Lesart,
ebenso naheliegend:* der Vorbehalt richtet sich gegen das **frühe Verkaufen an sich** — K2 verkauft früher und öfter (neun statt fünf
Verkaufstage seit 2017) und hängt stärker am Rückkauf. Dann spräche der Satz eher gegen K2; der Nutzer hat V3 trotzdem gewählt. Für beide
Lesarten hält die Wahl: auch mit **Entnahme** statt Rückkauf liegt K2 bei ETH/SOL in jedem Start ≥ K1 (dK2 ETH 0,92–1,02 gegen dK1 0,91–1,00;
SOL 0,97–1,09 gegen 0,87–1,00). **Nachgefragt 08.12.** (Nutzer: *„ich meine früh verkaufen und dann wieder einsteigen - das kann meines erachtens nur sinn machen, wenn der Markt eine offensichtliche schwächephase z.B. nur ein kurzer black swan, sonstiges Ereignis "voerher" kennt und dann wieder weiter unten einsteigt. Als problematisch sehe ich einen zu frühen verkauf und dann wiedereinstieg. Wie siehst du das ?“*): gemeint ist **Verkaufen und Wiedereinsteigen** — sinnvoll nur, wenn man
eine Schwächephase vorher kennt; problematisch ist der **zu frühe Verkauf mit** späterem Wiedereinstieg. **Teilweise geklärt (Lesart):** offen
bleibt, ob den Nutzer eher der frühe Verkauf oder der Rückkauf stört. Gemessen **repariert der Rückkauf in der Zone** den frühen Verkauf (BTC K1
Start 2015: 0,99 mit Rückkauf, 0,66 mit Entnahme) — eine Entnahme schreibt ihn fest. **E-237 bleibt (E-238, R1)**; der Hinweis geht als Eingang in
Frage 10 (§27.16, Nachtrag 2). **Für Frage 10
vorgemerkt:** ob überhaupt ein Rückkauf-Hinweis kommt (E-69 Rückkauf in der Zone) oder der Erlös als **Entnahme** gilt (dK2 ETH 0,92–1,02,
SOL 0,97–1,09; dK1 BTC bis 0,66), und welches Gewicht der Rückkauf in den Zahlen der Mail bekommt — beide Lesarten gleichwertig vorlegen. Der Hinweis trifft auch den **K1-Vorbehalt aus E-232** (*„samt Rückkauf … nie spürbar
schlechter“* stützt sich auf den Rückkauf) — für den Mailtext und Frage 10 vorgemerkt.

**Ändert / beantwortet:** **E-232** — K1 gilt nur noch für **BTC**; offen *„auf welchen Bestand sich ‚je ein Zehntel‘ bezieht, eigener Hinweis
für ETH/SOL“* beantwortet (eigener Bestand; ETH/SOL mit K2); die Ausnahme von E-223 erweitert; die Grenze *„höchstens drei je Zyklus“* gilt jetzt **je Regel** (K1 drei, K2 drei, zusammen bis
zu sechs Mailtage — in V3+ stand „eigene Grenze beim Bau“, hier festgelegt) · **E-236** offen *„K1 je Asset“* beantwortet.
**Offen:** Rückkauf oder Entnahme samt Erlös/Topf (**Frage 10**, mit dem Nutzerhinweis oben) · Fakt je Asset auch in der K1/K2-Mail (wie
E-236, beim Bau) · Schwelle K1 ≥ oder > 0,90 (beim Bau) · Datenlage am NB: q-Geschichte samt **Zyklushoch von q** (wie E-229/E-232) · **11 c**
(Zusatzgeld je Asset) · Prüfmaßstab (**Frage 12**).

*Gegenprüfung 08.12. eingearbeitet:* Regel 3 offen statt erledigt; Grenze je Regel unter „Ändert“; Rückverweise in E-223, E-69, E-148;
zweite Lesart des Nutzersatzes; „V3 mit Vorbehalt“ = V3+ als Lesart; Signaltage; ETH 1,86 ein Verkauf; unfertiges Ende; Datenstand; K1-Vorbehalt
aus E-232 für Frage 10 vorgemerkt.
Nicht gewählt: V1 K1 für alle drei (meine erste Empfehlung) · V3 ohne ausdrücklichen Vorbehalt · V2 nur BTC · V5 BTC und ETH · V6 K2 nur
Statusseite · V0 zurückstellen. *Erwogen, nicht vorgelegt:* K2 für alle drei; Zehntel des Kern-Gesamtwerts; eigenes q je Asset.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **11 c** (Zusatzgeld je Asset), dann Frage 12, die Zellen; Töpfe später.

*(Nach dem Nutzerhinweis zu „früh verkaufen und wieder einsteigen“ bestätigt: E-238 — E-237 bleibt, Rückkauf oder Entnahme bleibt für Frage 10 gleichwertig offen.)*

*(Offen „11 c“ beantwortet durch E-239 — Verteilung und SOL nachgefragt.)*
*(Ziel-Stufe: **E-244** — „Signal (Ereignis)“; Muss/Soll/Kann: **E-245** — Muss.)*
*(Was „eine Zone“ für „wieder scharf“ heißt (ein kurzer Pendeltag?), ist beim Bau offen; Kandidat ist die Episodenregel aus **E-246**.)*
*(Nachtrag 16.12.: K2-Erlös gilt als Entnahme, kein Rückkauf-Hinweis; Wiedereinstieg offen — **E-270**.)*

# E-238 · N Frage 11 b, Nachtrag 2: E-237 bleibt — Rückkauf oder Entnahme bleibt für Frage 10 gleichwertig offen (R1) (08.12.2026)

Nutzer 08.12.: *„R1 E-237 bleibt“* · Anlass: Nutzerhinweis nach E-237 (*„ich meine früh verkaufen und dann wieder einsteigen … Als
problematisch sehe ich einen zu frühen verkauf und dann wiedereinstieg. Wie siehst du das ?“*) · Vorlage: Scheideweg-Voranalyse §27.16,
Nachtrag 2 (gegengeprüft; meine erste Fassung hatte Entnahme empfohlen und das Nutzerwort zu bequem gelesen — berichtigt, Empfehlung R1).

**Entschieden — R1 (von 3):**
- **E-237 bleibt unverändert:** K1 für BTC, K2 für ETH und SOL, je ein Zehntel des eigenen Bestands, Vorbehalt (a)–(d) in jeder K2-Mail.
- **Rückkauf oder Entnahme bleibt für Frage 10 gleichwertig offen** — wie in E-232 und E-237 vorgemerkt (der Rückkauf in der Zone nach E-69
  ist eine der beiden Möglichkeiten); nichts wird vorweggenommen.
- **Der Nutzerhinweis geht als Eingang in Frage 10**, samt der Sicht aus Nachtrag 2 (*Fachmeinung auf gemessenen Fakten, keine neue
  Messung, nicht entschieden*): (i) Verkauf mit Wiedereinstieg sind zwei Zeitpunkt-Wetten, Vorwissen über Schwächephasen gibt es nicht
  (Black Swan nicht messbar; Befund 2.599 nur übertragen); (ii) gemessen hat aber gerade der Rückkauf in der Zone die frühen Verkäufe
  repariert — regelbasiert, ohne Vorwissen (BTC K1 Start 2015: 0,99 mit Rückkauf,
  0,66 mit Entnahme; ETH K2 Start 2017: 1,86 gegen 0,92); mit Entnahme schlägt K1 bei BTC das Halten in keinem Start; (iii) das Risiko des
  Rückkaufs ist, dass nach einer Überhitzung **keine Zone** kommt — dann wird nach 12 Monaten womöglich teurer gekauft; (iv) ein Erlös im Topf
  „bereithalten/einsetzen“ (E-231, E-233–E-235) wäre ein verdeckter Rückkauf; (v) *Folgerung, beide Seiten:* stört den Nutzer eher **der
  frühe Verkauf**, passen weniger und spätere Verkaufshinweise (V1-artig); stört ihn eher **der Wiedereinstieg**, kostet die Entnahme genau
  dort, wo zu früh verkauft wurde. Welche Lesart gilt, bleibt offen.
- **Bewusst hingenommen:** K2 verkauft für ETH/SOL früher und öfter (neun statt fünf Verkaufstage seit 2017) — genau das, was der Nutzer
  problematisch nennt. Vorbehalt (c) in E-237 nennt die frühen Verkäufe; „öfter“ (neun statt fünf) beim Bau in den Mailtext.

**Ändert:** nichts an E-237 und E-69 in der Sache; in E-237 „Geklärt“ → „Nachgefragt“ + „Teilweise geklärt (Lesart)“, Ausgang „E-237 bleibt
(E-238, R1)“; Einschübe in E-69 und E-232.
**Offen:** Rückkauf oder Entnahme samt Erlös/Topf und Gewicht des Rückkaufs in den Zahlen der Mail (**Frage 10**, beide gleichwertig
vorlegen; der K1-Vorbehalt aus E-232 stützt sich auf den Rückkauf) · **11 c** (Zusatzgeld je Asset) · Prüfmaßstab (**Frage 12**).
Nicht gewählt: R2 11 b neu vorlegen (V1/V2/V5) · R3 Entnahme schon jetzt vormerken (ändert E-69, schreibt den frühen Verkauf fest).
*Gegenprüfung 08.12. eingearbeitet:* E-69-Einschub ohne vorweggenommene Lesart; Sicht als Fachmeinung gekennzeichnet, beide Seiten der
Folgerung (v); „vorgemerkt“ in E-232/E-237 statt E-69; Vorbehalt (c) nennt nur die frühen Verkäufe; Einschub E-232.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **11 c** (Zusatzgeld je Asset), dann Frage 12, die Zellen; Töpfe später.

*(Offen „11 c“ beantwortet durch E-239 — Verteilung und SOL nachgefragt.)*
*(Berichtigung 16.12., §27.30 30 d: Sicht (iii) war falsch gelesen — die 12-Monats-Frist läuft ab dem **ersten Rückkauf in der Zone**; kommt keine Zone, **wartet** das Geld, es wird nie blind nachgekauft (Code `d2_fassung2.py` Z. 47, 68). Das Risiko des Rückkaufs ist das Warten (K2: ETH 9 %, SOL 30 % am Stichtag) und dass „in der Zone“ nicht „unter dem Verkaufskurs“ heißt. Die 21 % in §27.16 gehörten zu K2 auf BTC; unter K1 wartet 0 %.)*
*(Frage 10 entschieden 16.12.: RE2 Entnahme → **E-270**.)*

# E-239 · N Frage 11 c: Zusatzgeld am Boden — primär BTC, dann ETH; nicht nach den gleichen Sparplan-Beträgen (Z1 abgewandelt, Nutzervorgabe; Verteilung nachgefragt) (08.12.2026)

Nutzer 08.12.: *„ja wie Z1 - aber die Sparpläne aktuell sind 3 gleiche Beträge das soll so nicht sein - btc größte position aktuell eth und dann SOL, das Verhältnis soll grundsätzlich so bleiben. Einzig BTC soll zur kapitulation und tiefen bärenmarkt primär akkumuliert werden und dann eth, soll  - andere Altcoins nur selektiv, dies kann sich im laufe der nächsten Jahre (Bullenmarkt) ändern - stärker auf bestimmte altcoins wenn es der Markt zulässt.“* · Vorlage: Scheideweg-Voranalyse §27.17 samt Nachträgen (gegengeprüft; meine Empfehlung Z1 *„im Verhältnis deiner
Sparpläne“* — der Nutzer übernimmt die Richtung, aber **nicht** die heutigen gleichen Sparplan-Beträge als Maßstab).

**Entschieden (wörtlich gedeckt):**
- Der Hinweis **„Zusatzgeld einsetzen“** (E-233; an der Kapitulationsbestätigung, E-234; in der Wechselmail „Maximum“, E-235; zum
  BTC-Zeitpunkt, E-236) zeigt **primär auf BTC, dann auf ETH** — *„Einzig BTC soll zur kapitulation und tiefen bärenmarkt primär akkumuliert
  werden und dann eth“*.
- **Nicht** nach den heutigen Sparplan-Beträgen: *„die Sparpläne aktuell sind 3 gleiche Beträge das soll so nicht sein“*.
- Die Positionen stehen **BTC > ETH > SOL**, und *„das Verhältnis soll grundsätzlich so bleiben“*.
- **Kein Betrag** (E-233); die Mail zeigt je Asset den Stand als Fakt (E-236). Ausführung beim Nutzer. Begründung: Nutzervorgabe, **nicht
  aus Messung**. Heute-Stufe **Bewertung**, kein Auslöser; keine Messung in P2 (E-216).

**Folgerung und Lesart (nicht vom Nutzer gesagt, aus der Gegenprüfung):**
- Die Mail kennzeichnet die Gewichtung als **„deine Vorgabe“**, nicht als Urteil des Systems — die Beschreibung §27.17 stützt einen
  BTC-Vorrang nicht (2020 und 2022-06 lag ETH vorn; n klein).
- *Regel 3:* Spot, nicht Hebel (der Asset-Rang ist nur beim Hebel ausgeschlossen); die Gewichtung ist der **Aufbau des Nutzers** (wie das
  Zielverhältnis 70/20/10, E-69), **keine Bewertung des Systems**; „grundsätzlich“ lässt Änderung zu.

**Nachgefragt (eine Frage, §27.17 Nachtrag 2):** wie das Zusatzgeld verteilt wird — und damit SOL. Mehrere Wörter sind mehrdeutig:
(i) *„… und dann eth, soll  - andere Altcoins nur selektiv“* — *„soll“* ist vermutlich **„SOL“** (Autokorrektur; dann: BTC, dann ETH, dann
SOL; andere Altcoins selektiv); (ii) *„das Verhältnis“* — das der **Positionen heute** (Bestand) oder eine **Rangfolge**; liest man es als
heutige Anteile, kann es von **70/20/10** (E-69) abweichen, das laut E-148 noch nicht erreicht ist. (iii) *„primär“*: **Gewichtung** (der
größte Teil), **Reihenfolge** (erst BTC, dann ETH) oder **Zeitpunkt** (BTC vor allem am Boden akkumulieren — so schon in E-226: DCA *„primär in
einem tiefen Bärenmarkt“*); (iv) *„Einzig“*: Abgrenzung gegen die *„anderen Altcoins“* oder Mehrgewicht für BTC gegenüber dem gewohnten Verhältnis.
**Lesarten, nicht entschieden:** *„3 gleiche Beträge … soll so nicht sein“* kann auch heißen, dass die **Sparplan-Höhen** künftig der
Rangfolge folgen — die setzt der Nutzer selbst bei Bitpanda (Eingang Zelle Spot Kern · Einstieg, E-226/E-227) · *„zur kapitulation und tiefen
bärenmarkt“* kann **alles Geld am Boden** meinen — auch die gesammelten **Pause-Raten** (E-231) und den Wechsel **„Maximum“** aller drei Pläne
(E-227/E-236) — offen, mit den Töpfen (Frage 10).
**Eingang Spot Alt (nicht entschieden):** *„andere Altcoins nur selektiv, dies kann sich im laufe der nächsten Jahre (Bullenmarkt) ändern -
stärker auf bestimmte altcoins wenn es der Markt zulässt“* — Zeile **Spot Alt** (E-221) × Marktphase (E-220), beim Füllen der Zellen;
verwandt E-70 (Altcoin-Spot antizyklisch am Boden).

**Ändert / beantwortet:** E-233 *„Geltung je Asset → Frage 11“* · E-236 *„11 c offen“* · E-237/E-238 *„Offen: 11 c“* · E-229 *„Zusatzgeld je
Asset: 11 c“* — beantwortet in der Richtung (Verteilung nachgefragt). E-69 und E-148 bleiben; Einschübe dort und in E-226, E-231, E-234, E-235.
**Offen:** Verteilung und SOL (nachgefragt) · ob die Mail das Verhältnis als Zahl aus dem Bestand nennt (kein Betrag; beim Bau, Bestand
bekannt, E-237; `is_savings`, Datenvorbehalt E-207) · die Mail **„bereithalten“** nennt, für welche Assets „einsetzen“ gilt (§27.17) · ob „primär
BTC“ auch Pause-Raten und „Maximum“ betrifft, Töpfe, „einmal je Episode oder je Bestätigung“ (**Frage 10**) · Prüfmaßstab (**Frage 12**: Zuordnung
des Zusatzgelds je Asset über Eintrag des Nutzers).
Nicht gewählt: Z1 wörtlich (gleiche Sparplan-Beträge) · Z4 Ausgleich · Z5 Drittel · Z6 ohne Aufteilung · Z7 nur BTC · Z0 zurückstellen.
*Offen über die Nachfrage:* Z1 mit künftigen Sparplan-Beträgen, Z2 (nach Bestand), Z3 (70/20/10) und Z8 (ohne SOL).
*Gegenprüfung 08.12. eingearbeitet:* „soll“ vermutlich SOL — Empfehlung nicht mehr „aus dem Wortlaut“ gegen SOL; „Verhältnis“ nicht zu
„Rangfolge“ verkürzt, Z2 offen, Spannung zu E-69 benannt; Zitat „änderbar“ gehörte zu den Altcoins; „keine Verhältniszahl“ aus Entschieden
genommen; „primär“ statt „zuerst“; Geltungsbereich Pause-Raten/Maximum als Lesart; Mail kennzeichnet „deine Vorgabe“; Rückverweise E-226,
E-229, E-231, E-234, E-235; „bereithalten“ nennt die Assets. *Nachprüfung:* Folgerungen aus „Entschieden“ gelöst; „primär“ als Zeitpunkt
und „Einzig“ ergänzt; Lesarten künftige Sparpläne und 70/20/10 in die Nachfrage.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: die Nachfrage zur Verteilung, dann **Frage 12** (Prüfmaßstab), die Zellen; Töpfe später.

*(Verteilung beantwortet durch E-240: L1 als Grundlage — im Verhältnis der Positionen, SOL dabei, Abwandlung durch die Schwelle offen; Bänder im Kern als Nutzerbeispiel; „eigene dynamische Schwelle“ nachgefragt.)* *(Endgültig E-241: L1 innerhalb der Bänder (M1), am BTC-Tag.)*
*(Nachtrag 16.12.: „primär BTC“ gilt nicht gesondert für Pause-Raten/Maximum; wirkt über Sparplan-Höhen und Zusatzgeld — **E-274**.)*

# E-240 · N Frage 11 c, Nachfrage: Verhältnis der Positionen (L1) als Grundlage; Bänder im Kern als Nutzerbeispiel; 70/20/10 gilt nur im Kern; „eigene dynamische Schwelle“ nachgefragt (08.12.2026)

Nutzer 08.12.: *„ja - L1 wie positionen - ich hätte gerne eine eigene dynamische Schwelle da meiner meinung nach nicht alle drei gleichzeitig bzw. unterschiedlich gekauft werden z.B. verhältnis nur der Kern - btc ca 70 -50%, eth 20-30, SOL 10 -20% - die restlichen Altcoin Positionen können z.B. sein Kern (btc,eth,sol) 35% und weitere Altcoins für den Kryptobereich. Das ist ca. der aktuelle Stand - btc als 70% Anteil für ganz krypto werde ich nicht schaffen hier müsste massiv mehr kapital in btc gehen und das wird sich im aktuellen Bullenmarkt u.U nihct finanziell ausgehen bzw. ist die Zeit für die Akkumulation zu gering.“* · Vorlage: Scheideweg-Voranalyse §27.17, Nachtrag 2 (gegengeprüft; meine Empfehlung L1).

**Entschieden (wörtlich gedeckt):**
- **L1 als Grundlage:** das Verhältnis aus E-239 ist das **der Positionen** — Wert je Asset in Euro zum Tageskurs, Bestand frei + gestakt
  (so in Nachtrag 2 vorgelegt); das System kennt die Zahl (E-237). Der Nutzer will L1 **sogleich um eine „eigene dynamische Schwelle“
  ergänzen — ob und wie sie L1 abwandelt, ist offen** (§27.17 Nachtrag 3).
- **Das Verhältnis gilt nur im Kern:** *„verhältnis nur der Kern“* · *„btc als 70% Anteil für ganz krypto werde ich nicht schaffen“*.
- *Rahmen (E-216, E-223, E-233, E-239), nicht Nutzerwort:* kein Betrag, Ausführung beim Nutzer, die Mail kennzeichnet die Gewichtung als **„deine Vorgabe“** (E-239); Heute-Stufe
  **Bewertung**, kein Auslöser; keine Messung in P2 (E-216).

**Festgehalten (Nutzerangabe bzw. Beispiel, nicht entschieden):**
- **Bänder im Kern** (*„z.B.“*): *„btc ca 70 -50%, eth 20-30, SOL 10 -20%“* — BTC 50–70, ETH 20–30, SOL 10–20 %. Die BTC-Spanne ist
  **fallend** geschrieben (70 → 50), ETH und SOL steigend; ob das eine Richtung andeutet (von 70/20/10 nach 50/30/20), ist offen.
- **Kryptobereich** (*„z.B.“*): Kern (BTC, ETH, SOL) ca. **35 %**, der Rest **weitere Altcoins**.
- *„Das ist ca. der aktuelle Stand“* — mehrdeutig: der Kern-Anteil, die Bänder oder beides. Nicht nachgerechnet; ob die Anteile heute im
  Band liegen, ist beim Bau ein **Fakt** aus dem Bestand.
- **Begründung des Nutzers:** BTC auf 70 % des ganzen Kryptobereichs bräuchte *„massiv mehr kapital“*, und das *„wird sich im aktuellen
  Bullenmarkt u.U nihct finanziell ausgehen bzw. ist die Zeit für die Akkumulation zu gering“* — eine **Kapital- und Zeitgrenze**,
  eingeschränkt durch *„u.U.“*.

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **SOL gehört zur Verteilung** — der Nutzer gibt SOL ein Band im Kern; die Lesart *„soll“ = SOL* aus E-239 trägt. L3 (ohne SOL) und L4
  (SOL nach Ermessen) sind gegenstandslos.
- **Die Bänder sind in einer Richtung stimmig:** liegen ETH (20–30) und SOL (10–20) im Band, liegt BTC als Rest auf 100 % von selbst in
  50–70 — umgekehrt nicht (z. B. 60/35/5). **70/20/10 (E-69) ist der einzige Punkt mit BTC 70 — die BTC-schwerste Ecke**, 50/30/20 die
  BTC-leichteste; bei *„ca.“* gilt das nur ungefähr. *Ob 70/20/10 Ziel bleibt oder die Bänder es ablösen, hat der Nutzer nicht gesagt.*
- **Aufteilung, keine Bewertung:** die Bänder sind der Aufbau des Nutzers (wie 70/20/10; Regel 3 betrifft beim Spot das Asset-Vorurteil,
  nicht die eigene Aufteilung) — keine Signalschwelle; die Stehregel *„eine Schwelle ist Messung, keine Nutzerwahl“* gilt für Schwellen
  einer **Bewertung**. Eine Aufteilung aber, die **mit der Marktphase wandert** (Bullenmarkt → 50/30/20), wäre eine Aussage über künftiges
  Potential — eine Bewertung, zu messen.
- **„Aktueller Bullenmarkt“** ist die Einschätzung des Nutzers, kein Zustand des Systems (der Marktzustand ist nicht vorab erkennbar); das
  System führte am 05.06.2026 eine BTC-Bestätigung (§27.14/§27.17, Gegenfall, vorläufig) — den heutigen q-Stand habe ich nicht nachgesehen.
  Die **Kapitalgrenze** wirkt gegen jede Form, die das Zusatzgeld stark zu BTC zieht.
- **Kern 35 % / weitere Altcoins:** das Zusatzgeld (11 c) bleibt im Kern; die weiteren Altcoins sind Zeile **Spot Alt** (E-221; E-239:
  *„andere Altcoins nur selektiv“*) — Eingang dort.

**Nachgefragt (eine Vorfrage, §27.17 Nachtrag 3):** was die **„eigene dynamische Schwelle“** steuern soll — *„da meiner meinung nach nicht
alle drei gleichzeitig bzw. unterschiedlich gekauft werden“*: die **Menge** (wer wie viel bekommt), den **Zeitpunkt** je Asset oder beides.
Ohne Messung entscheidbar sind die Menge und beim Zeitpunkt nur das eigene Ermessen (T3); ein Zeitpunkt aus einer Regel (T1,
T2) wäre eine Bewertung (Messung erst nach P2). Vorgelegt V1–V4 und V0.

**Beantwortet / bestätigt:** **E-239** *„Verteilung und SOL nachgefragt“* — L1 als Grundlage, SOL dabei; die Form über die Schwelle
nachgefragt · **E-69** bestätigt — 70/20/10 ist der Aufbau der **Kernwerte**, nicht des ganzen Kryptobereichs; Einschub dort.
**Offen:** die dynamische Schwelle (nachgefragt) · ob 70/20/10 Ziel bleibt oder die Bänder es ablösen · Ausgleich über die Raten (E-69, nicht
gebaut, E-148) und Sparplan-Höhen gegen die Bänder (Eingang Zelle Spot Kern · Einstieg) · ob K1/K2-Verkäufe (E-232, E-237) die Bänder
beachten (Frage 10) · Kern-Anteil am Kryptobereich und weitere Altcoins (Spot Alt, E-221) · Pause-Raten, „Maximum“, Töpfe (Frage 10) ·
Prüfmaßstab (Frage 12).
Nicht gewählt: L2 BTC-Übergewicht · L3 ohne SOL · L4 SOL nach Ermessen · L5 wie die künftigen Sparpläne · L6 70/20/10 · L0 zurückstellen.
*Hinweis:* eine Mengenform, die am Boden auf 70/20/10 ausgleicht, entspräche Z4 und L6 und würde L1 in diesem Eintrag ändern.
*Gegenprüfung 08.12. eingearbeitet:* L1 als Grundlage statt ohne Vorbehalt; Bänder, Kern 35 % und *„ca. der aktuelle Stand“* aus
„Entschieden“ in „Festgehalten“, letzteres als mehrdeutig; Schlusssatz vollständig samt *„u.U.“*, *„im aktuellen Bullenmarkt“* und
Zeitgrenze; Nutzereinschätzung Bullenmarkt gegen Systemzustand; fallende Schreibweise der BTC-Spanne; Arithmetik nur in eine Richtung;
E-69 „bestätigt“ statt „ändert“; wandernde Aufteilung als Bewertung; meine erste Empfehlung (Ausgleich auf 70/20/10) verworfen.
*Nachprüfung:* T3 ohne Messung entscheidbar; Rahmen gekennzeichnet; Rückverweise in E-69 und E-239 mit „als Grundlage“.
*(Nutzerfrage 08.12. zur Vorfrage: *„… V2 ist aber ebenfalls eine gute lösung … Kannst du beide gegenüberstellen bzw. können wir eine BESSERE Variante berechnen oder bestimmen?“* — gegenübergestellt in §27.17 Nachtrag 4; „besser“ heute nicht berechenbar (sechs Bestätigungen in rund vier Episoden, Messstandard < 20 Blöcke = KEIN BEFUND); vorgelegt Paket A = V1 + M1 (Empfehlung), B = V3a (ETH/SOL-Tag nach Ermessen, Übergang), C = V3c (halb jetzt, halb bereit).)*

*(Nachgefragt „dynamische Schwelle“ beantwortet durch E-241: Paket A — am BTC-Tag, verteilt nach Positionen innerhalb der Bänder; Bandzahlen als Arbeitswerte.)*
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: ~~die Vorfrage zur Schwelle, dann die Form~~ → entschieden in E-241; weiter
**Frage 12** (Prüfmaßstab), die Zellen; Töpfe später.
*(Bestand je Asset als Rechengröße: Muss, **E-245**.)*

# E-241 · N Frage 11 c, dynamische Schwelle: Paket A — Zusatzgeld am BTC-Tag, verteilt nach deinen Bändern (V1 + M1); die Zeitfrage geht in die Messung (08.12.2026)

Nutzer 08.12.: *„Paket A“* · vorher *„ja hätte vorerst auch die menge gesagt , V2 ist aber ebenfalls eine gute lösung da diese etwas
flexibler auf meine Ansprüche zu sein scheint. Kannst du beide gegenüberstellen bzw. können wir eine BESSERE Variante berechnen oder
bestimmen?“* · Vorlage: Scheideweg-Voranalyse §27.17, Nachtrag 3 und 4 (gegengeprüft; meine Empfehlung A).

**Entschieden — Paket A (von A, B, C, andere Form, V4, V0):**
- **Zeitpunkt:** „Zusatzgeld einsetzen“ kommt für BTC, ETH und SOL **gemeinsam an der BTC-Bestätigung** — E-236 („Legt fest“) bleibt;
  in der Wechselmail „Maximum“ (E-235), mit dem Stand je Asset als Fakt (E-236).
- **Menge (M1, „L1 innerhalb der Bänder“):** verteilt **im Verhältnis der Positionen** (Wert in Euro, Bestand frei + gestakt, E-240); ein
  Asset **an oder über** seiner Obergrenze bekommt nichts, eines **unter** seiner Untergrenze zuerst, bis es die Grenze erreicht.
- *Rahmen (E-216, E-233, E-239):* **kein Betrag** — die Mail nennt nur die **Richtung**; ob eine Lücke geschlossen wird, hängt an deinem Betrag. Ausführung beim
  Nutzer; die Mail kennzeichnet die Gewichtung als **„deine Vorgabe“** (E-239). Heute-Stufe **Bewertung**, kein Auslöser; keine Messung in
  P2 (E-216).
- **Die Zeitfrage** (*„nicht gleichzeitig“*) geht als **Eingang in die Messung**: eine Zeitregel wie T2 (eigener Sturz eines Assets, solange
  BTC in der Zone) im **Querschnitt der Altcoins** (Phase P3, Zeile Spot Alt, verwandt E-70) — findet die Vorprüfung genug unabhängige
  Episoden und trägt sie, kommt sie als Regel dazu.

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **Bandzahlen:** M1 braucht Zahlen; deine Beispielwerte aus E-240 (BTC 50–70, ETH 20–30, SOL 10–20 %) gelten als **Arbeitswerte**, bis
  du sie änderst — ausdrücklich bestätigt hast du sie nicht (*„z.B.“*). Ob 70/20/10 daneben Ziel bleibt, ist weiter offen.
- **Restverteilung:** fällt ein Asset an der Obergrenze heraus, verteilen sich die übrigen nach ihren Positionen untereinander; bei mehreren
  unter der Untergrenze zuerst anteilig zu ihren Lücken — Genaueres beim Bau.
- **Bewusst hingenommen** (aus Nachtrag 3/4, Vorbehalt in der Mail beim Bau): (a) *„gleichzeitig“* bleibt vorerst offen — 2022 hätte SOL an
  der ersten Bestätigung mitgekauft (danach −67 %, n = 1); (b) nach einem Absturz rutscht das stärker gefallene Asset unter die Untergrenze
  und bekommt zuerst — im Ergebnis eine Gewichtung nach dem Rückgang; (c) fallen ETH/SOL stärker, kann BTC die Obergrenze erreichen und
  bekommt dann nichts — gegen *„primär BTC“* (E-239); beides folgt aus **deinen** Bändern, nicht aus einem Urteil des Systems;
  (d) **liegen alle drei im Band** (laut dir ca. heute), **ist A gleich L1** — die Schwelle greift nur am Rand der Bänder.
- **„Besser“ war nicht berechenbar** (Nachtrag 4): sechs Bestätigungen in rund vier Episoden, 2018 keine; Messstandard unter 20 Blöcken
  KEIN BEFUND. A ist **bestimmt** aus deinen Worten (*„vorerst … die menge“*) und dem Aufbau, nicht gemessen.
- *Regel 3:* Spot, eigene Aufteilung des Nutzers — kein Asset-Vorurteil. *Regel 4:* der Anteil je Asset ist ein Fakt, er **verteilt** nur,
  was die BTC-Bestätigung (Bewertung) auslöst.

**Beantwortet:** **E-240** *„Nachgefragt: dynamische Schwelle“* — Menge über die Bänder (M1), Zeitpunkt bleibt BTC · **E-239** *„Verteilung“*
— endgültig: L1 innerhalb der Bänder · **E-236** „Legt fest“ — bestätigt, auch für das Zusatzgeld.
**Offen:** **einmal je Episode oder je Bestätigung** (Frage 10; je Bestätigung hätte A auch 08/2015 und 2022 zweimal eingesetzt) · ob
70/20/10 Ziel bleibt · Ausgleich über die Raten und Sparplan-Höhen gegen die Bänder (Zelle Spot Kern · Einstieg) · K1/K2 gegen die Bänder
(Frage 10) · **Bandzahlen bestätigen** (vor dem Betrieb) und bei *„ca.“* harte Grenze oder Toleranz · **Restverteilung** genau (beim Bau;
etwa BTC und ETH an der Obergrenze → alles an SOL) · ob die Anteile heute im Band liegen (Fakt beim Bau, E-240) · ob die Mail die Anteile je
Asset als Zahl nennt (beim Bau; Bestand bekannt, E-237) · *Datenvorbehalt:* M1 braucht den Bestand laufend — beim Bau prüfen, ob er an der
alten Bitpanda-API hängt (endet 31.01.2027, E-207) · Pause-Raten, „Maximum“, Töpfe (**Frage 10**) · Kern-Anteil und weitere Altcoins (Spot
Alt, E-221) · die Zeitfrage als Messung (P3) · Prüfmaßstab (**Frage 12**: Zuordnung je Euro über die Regel möglich).
Nicht gewählt: Paket B (ETH/SOL-Tag nach Ermessen — kein Signal) · Paket C (halb jetzt, halb bereit) · andere Form (T1/T2, M2/M3) · V4 nur
Fakt · V0 zurückstellen.
*Gegenprüfung 08.12. eingearbeitet:* Nachteil (d) „im Normalfall gleich L1“; Rahmen gekennzeichnet; Offen ergänzt um Bandzahlen,
Restverteilung, Fakt „im Band“, Datenvorbehalt Bestand, Frage 10, Spot Alt; Rückverweise E-239/E-240 nachgezogen.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **Frage 12** (Prüfmaßstab), dann die Zellen; Töpfe (Frage 10) später.
*Nachtrag 09.12.:* Frage 12 entschieden → **E-242** (Ereignis-Maßstab, eigene Stufe „Signal (Ereignis)“).
*(Bestand je Asset und Zusatzgeld einsetzen: Muss, **E-245**.)*
*(Nachtrag 16.12.: „einsetzen“ kommt bei jeder Bestätigung (Wann); Menge beim Nutzer — **E-275**.)*

# E-242 · N Frage 12: für die seltenen Hinweise der Zeile Spot Kern beginnt der Messplan mit einem eigenen Ereignis-Maßstab — Stufe „Signal (Ereignis)“ (09.12.2026)

Nutzer 09.12.: *„C Ereignis-Maßstab“* · Vorlage: Scheideweg-Voranalyse §27.18 (zweimal gegengeprüft; meine Empfehlung C).
**Ergänzt E-223** (Prüfmaßstab und Stufen) für die Zeile Spot Kern — dort war Signal nur, *„wo es nach Messnorm trägt“*.

**Entschieden — C (von A, B, C, D, 0), im Wortlaut der Vorlage:**
- Für die **seltenen Hinweise der Zeile Spot Kern** — Einstieg („Maximum“ samt Pause-Raten, Zusatzgeld bereithalten/einsetzen), Meiden
  (Sparplan aussetzen/wieder aufnehmen), Führung/Ausstieg (Teilverkauf K1/K2, ein Rückkauf, falls Frage 10 ihn führt) — beginnt der
  Messplan mit einem **eigenen Ereignis-Maßstab** nach Spot §8.2: Regel **vorab** und mechanisch festgelegt · den **Zustand** bewerten ·
  gegen **DCA mit gleichem Kapital am Endvermögen** · **Fehlalarmquote und Verzögerung** ausgewiesen.
- Auf **unabhängigen** Daten: Ereignisse **in der Prüfzeit**, **ETH teilweise** und Bärenmärkte **anderer Märkte**, normiert (E-200 A:
  *„andere Assetklassen, Ereignisse, Prüfzeit“*).
- Trägt er, heißt der Hinweis **„Signal (Ereignis-Maßstab)“** — eine eigene, gekennzeichnete Stufe, getrennt vom Messnorm-Signal.
  *Name:* in der Zelle kurz **„Signal (Ereignis)“**, in der Mail lang „Signal (Ereignis-Maßstab)“.

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **Vergleich je Hinweis:** „gegen DCA mit gleichem Kapital“ passt wörtlich nur für die **Pause-Raten** (E-231). Für die übrigen gilt der
  Vergleich ihrer Geldquelle (E-233): Zusatzgeld — ein Euro am Boden gegen einen Euro an beliebigen Tagen (F2-H1; E-226: *„Nicht DCA mit
  gleichem Kapital“*) · Teilverkauf K1/K2 — gegen **Halten**, abhängig von Rückkauf oder Entnahme (Frage 10) · „aussetzen“ — **Wartekosten** *(kein Maßstab, nur ausgewiesen — Nachtrag 09.12.; beurteilt über die Pause-Raten)*
  · „bereithalten“ — **Fehlhinweise**. Endvermögen **brutto**, Gebühren nachgelagert (Regel 2).
- **Messnorm unverändert:** für alle übrigen Zellen bleibt der Prüfmaßstab die Messnorm (E-223); sie wird nicht gelockert (kein Befund
  unter 20 Blöcken). „Signal (Ereignis)“ ist **weicher**: bei 4–8 Ereignissen belegt es nur die **Richtung** (Spot §8.3) — die Mail sagt das
  jedes Mal.
- ⚠️ **Was die unabhängigen Daten wirklich prüfen** (die ehrliche Grenze von C):
  - die **ganze** Regel (mit q-Zone) nur auf **Ereignissen der Prüfzeit** — und die kommen selten; bis zum ersten „Signal (Ereignis)“ für
    die ganze Regel können **Jahre** vergehen. Mein *„ohne Wartefrist“* in der Empfehlung galt für die ganze Regel nur eingeschränkt;
  - **andere Märkte** prüfen nur **Bausteine** (Drawdown in Streuungseinheiten, Sturz, 200-W-Schnitt) — die q-Zone braucht On-Chain-Daten,
    die es dort nicht gibt; auf langen Reihen ist für solche Bausteine vielleicht sogar die Messnorm erreichbar (*ungeprüft, Datenlage
    vorab*);
  - **ETH** löst die Hinweise über die BTC-Lage aus (E-236/E-237) und liefert dafür **keine eigenen Ereignisse** — nur für eigene
    ETH-Bausteine; *„ETH und Altcoins sind keine unabhängigen Zyklen“* (Spot §8.2).
- **2026 zählt nicht als unabhängiges Prüfzeit-Ereignis:** der Absturz begann in der alten Zeit und ist durch deine Angabe (BTC ≈ 41.000 $
  am 04.12.) **nicht blind** (§27.13 d, §27.18).
- **Die alten Krypto-Zyklen zählen nicht als Beleg** (mindestens acht Blicke, §27.14; E-63) — auf ihnen ist der Maßstab Beschreibung.
- **R-R11:** der Ereignis-Maßstab **widerruft keinen registrierten Befund** (z. B. F2-H1 *„seit 2017 nicht gestützt“*, Spot §8.9/§8.11);
  Ergebnisse auf anderen Daten **begrenzen oder erweitern den Geltungsbereich** (wie E-200); die Mail nennt beides.
- **Heute ändert sich nichts:** die Hinweise bleiben **Bewertung mit Vorbehalt**, bis der Maßstab gemessen ist; gemessen wird in **P3**
  (E-216). Die Ziel-Stufe der Zellen setzt das Füllen der Zellen (E-223); C macht „Signal (Ereignis)“ dort **erreichbar**.
- *Regel 3:* je Hinweis, kein Asset-Vorurteil. *Regel 4:* nur ein vorab festgelegter Auslöser kann „Signal (Ereignis)“ werden, kein Fakt.

**Beantwortet:** E-233 *„Der Prüfmaßstab (Frage 12) muss alle drei abdecken“* — je Geldquelle mit ihrem Vergleich · E-226 *„ob ein eigener
Prüfmaßstab für seltene Ereignisse gelten soll, ist eine eigene Frage“* — ja, als eigene Stufe · E-227 *„Der Prüfmaßstab ist offen“* — C ·
E-229/E-230 Prüfmaßstab der Bodenregel — C · E-241 Prüfmaßstab — C.
**Offen — vor dem Messplan festzulegen:**
- **Regeln:** Pause- und Wiederaufnahme-Regel (E-231: Vorschlag Rang q, AN3) · was an den q-Stufen und was an der Bestätigung hängt ·
  einmal je Episode oder je Bestätigung (E-241) · Rückkauf und ob der Erlös eigens geführt wird (Frage 10, E-238).
- **Messanlage:** Zeitpunkt des **einen** bestätigenden Prüfzeit-Tests und Holm über alle Prüfzeit-Tests (E-200) · Datenmarke und
  Leser-Riegel (E-200, eigenes Ja) · **Nullwelt und Selbsttest** des Ereignis-Maßstabs vor dem ersten Blick (Messstandard) · Mindestzahl
  unabhängiger Ereignisse und die Schwelle für „trägt“ (Messung, nicht Setzung).
- **Daten:** welche anderen Märkte und Quellen (Datenquellen-Inventar mit Abdeckung, nur kostenfrei, robots.txt; Yahoo aus, E-204) ·
  Übertragung **vorab** festlegen (Index, Streuungsfenster, Ersatz für q) · **Kontaminationsprobe** für ETH **und** die anderen Märkte
  (E-200 A; 2000/2008/2020 sind bekannt) · ob in der Prüfzeit schon eine Bestätigung lag (ungeprüft, nicht blind).
- **Je Geldquelle:** Zielgröße, Bewertung des wartenden Geldes, Reste (E-231) · Wartekosten beim Aussetzen *(kein Maßstab — Nachtrag 09.12.)* · Fehlhinweise bei
  „bereithalten“.
- **Stufen:** zählt „Signal (Ereignis)“ als Signal im Sinn von **E-224** (Meide-Eintrag unterdrückt nur bei Heute-Stufe Signal) — wichtig für
  „Sparplan aussetzen“ · was bei „trägt nicht“ folgt (Fassung n+1 mit Ursachenbegründung) · D (Bewährung) später, sobald es ein Band aus der
  Messung gibt · B (Teile nach der Messnorm) als Ergänzung möglich.
Nicht gewählt: A (Messnorm auf der ganzen Regel — Nachweis erst in Jahrzehnten) · B (Teile — belegt den Hinweis selbst nicht) · D
(Bewährung ohne Befund — Band und Stopp wären Setzungen) · 0 (zurückstellen).
*Gegenprüfung 09.12. eingearbeitet:* Vergleich je Hinweis als Lesart statt im Entschieden-Block; „Messnorm für die übrigen Zellen“ als
Folgerung; Ergänzung von E-223 benannt, Rückverweise in E-223, E-226, E-227, E-229, E-233; ehrliche Grenze (ganze Regel nur auf der
Prüfzeit, andere Märkte nur Bausteine, ETH ohne eigene Ereignisse); 2026 nicht blind; R-R11; Offen um Regeln, Messanlage (E-200, Selbsttest),
Kontamination, E-224 ergänzt; Name der Stufe vereinheitlicht; Zitate wörtlich.
**Nachtrag 09.12. — Nutzer bestätigt C samt Grenze, Wartekosten:** *„ja - ok die Wartekosten sehe ich etwas unkitischer du kannst diese
berücksichtigen aber nicht in der rechnung als maßstab anwenden.“*
- **C bleibt**, mit der ehrlichen Grenze (ganze Regel nur auf Prüfzeit-Ereignissen, Jahre).
- **Wartekosten:** *berücksichtigen, aber nicht in der Rechnung als Maßstab* — kein eigener Vergleich, keine Hürde, kein Abzug im Urteil
  „trägt / trägt nicht“. Damit entfallen oben *„aussetzen — Wartekosten“* und im Offen *„Wartekosten beim Aussetzen“* als Maßstab.
- *Lesart (nicht vom Nutzer gesagt):* „berücksichtigen“ = **ausweisen** — in der Mail im Vorbehalt (wie schon E-233–E-235) und im
  Messbericht; auf der Statusseite nur als *Vorschlag* (dort nicht entschieden). Gilt für alle Wartekosten, die als **eigener** Maßstab
  infrage kämen (Aussetzen, bereitgehaltenes Zusatzgeld); beim Zusatzgeld ändert sich faktisch nichts — sein Vergleich F2-H1 enthält keine
  Wartekosten. „Aussetzen“ bekommt keinen eigenen Maßstab; es wird über den Vergleich der Pause-Raten beurteilt.
- **R-R11:** F2-H3 (Wartekosten gemessen) bleibt gültig und im Vorbehalt — nur sein Gebrauch als Maßstab entfällt; „unkritischer“ ist eine
  Bewertung des Nutzers, kein Widerruf. Wartekosten sind keine Gebühr (E-234) — Regel 2 ist nicht berührt.
- ⚠️ **Offen als eigene Frage (Frage 12 a, Vorlage folgt):** der Vergleich der **Pause-Raten** ist nach E-231/E-227 *gegen DCA mit gleichem
  Kapital am Endvermögen* — und genau das misst F2-H3 als Wartekosten (Aufbau V2 gegen DCA). Bleibt er so, stehen die Wartekosten dort
  **voll in der Rechnung**. Möglichkeiten: b1 wie bisher · b2 Urteil über die Einstiegsgüte je eingesetztem Euro, Endvermögen nur
  ausgewiesen (berührt E-227/E-231) · b3 Endvermögen zerlegt in Einstiegsvorteil und Wartekosten, Urteil nur über den Einstiegsvorteil.
  *Gegenprüfung 09.12.:* meine erste Fassung hatte b1 still als Lesart gesetzt.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: das **Füllen der Zellen** (Zeile Spot Kern zuerst); Töpfe, Rückkauf,
Entnahme (Frage 10) später.

*(Frage 12 a entschieden in **E-243**: W7 F — Paar-Nullwelt urteilt über das Timing, DCA gibt frei. **Nimmt diesen Nachtrag für die Pause-Raten in der Wirkung zurück:** „keine Hürde, kein Abzug im Urteil“ gilt dort nicht mehr — über die Freigabe sind die Wartekosten eine Hürde; im Timing-Urteil stehen sie nicht. Für alles andere gilt der Nachtrag weiter. b1/b2/b3 beantwortet: W7 F = b1 + b3.)*
*(Ziel-Stufe der Zellen gesetzt durch **E-244** (ZS1): „Signal (Ereignis)“ für alle fünf Hinweis-Gruppen; Rückkauf mit Frage 10.)*
*(Zählbasis für die Fehlhinweise von „bereithalten“: Zonen-Episoden nach **E-246** — auf den bekannten Daten 5 statt 8.)*
*(Ins Maßstab-Register nach **E-257** — Status „entschieden, nicht gebaut“; Nullwelt und Selbsttest offen.)*
*(**E-263**: die Punkte „vor dem Messplan festzulegen“ stehen auf der Liste für den Messplan P3.)*
*(**E-265** (16.12.): für Zellen mit diesem Ereignis-Maßstab ist die Machbarkeitszeile nur Auskunft, kein Stopp.)*
*(Nachtrag 16.12.: Ereignis-Maßstab auch für seltene Spot-Alt-Regeln (Upbit-Verkauf, Delisting, F2) — **E-268**.)*

# E-243 · N Frage 12 a: die Pause-Raten werden auf einer Paar-Nullwelt am Endvermögen gemessen, DCA gibt frei (W7 F) (09.12.2026)

Nutzer 09.12.: *„ja nehmen wir W7F“* · Anlass: Scheideweg-Voranalyse §27.19 Runde 2 (zweimal gegengeprüft); Nutzerwunsch *„können wir
das zusammenführen optimales timing auf optimalem niveau“*. Meine Empfehlung in Runde 2 war an eine Bedingung gehängt; nach der Rückfrage
*„du hast keine Empfehlung abgegeben oder?“* klar **W7 F** — die Pause hat die Folge Nicht-Kaufen, die echte Alternative ist DCA; gegenüber
W7 geht keine Information verloren; die Wartekosten wirken nur an einer Stelle.

*In Klartext:* die Regel muss zweierlei zeigen — dass ihr Pausieren und Nachkaufen **besser getroffen** hat als zufälliges Pausieren
gleicher Art, und dass am Ende **mindestens so viele Coins** da sind wie beim normalen Weiterkaufen.

**Entschieden — W7 F:**
- **Zielgröße:** die Pause-Raten — Pause **und** Einsatz zusammen — am Endvermögen, gerechnet als **Einheiten** (Coins).
- **Urteil über das Timing:** Rang des echten Plans gegen eine **Paar-Nullwelt** (derselbe Plan mit zufälligen Pausen und Einsätzen gleicher
  Länge und Ballung, d. h. gleicher Zahl und Staffel der Einsatztage). Die Wartekosten heben sich darin auf — beide Seiten warten gleich.
- **Stufe:** „Signal (Ereignis)“ (E-242) erst, wenn **beides** gilt — der Rang schlägt auf den **Prüfzeit-Ereignissen** den Zufall **und**
  die Regel hat in Summe **nicht weniger Einheiten** als DCA mit gleichem eingezahltem Kapital (**Freigabe**). Schwelle der Freigabe ist
  **DCA selbst** (Nullpunkt der Zeile, E-227) — kein Band zu setzen. Die Stufe hängt an der **Regel**, nicht am einzelnen Hinweis — sie gilt
  damit für alle Hinweise der Pause-Raten (aussetzen, wieder aufnehmen, Maximum).
- **Ausweis:** in der Mail die Bilanz der vergangenen Episoden — Unterschied in **Einheiten** gegen DCA (nicht das Verhältnis, das mit dem
  Enddatum wandert), zerlegt in Timing und Wartekosten.

**Folgerung und Lesart:**
- **Niveau = Timing − Wartekosten** — per Definition, auf der Summe, gegen den **Mittelwert** der Paar-Nullwelt in Logarithmen; die
  Wartekosten sind aus derselben kurzen Prüfzeit geschätzt, also stichprobenabhängig; das Timing-**Urteil** fällt über den **Rang**, nicht
  über diese Differenz. Die Freigabe heißt also: *das Timing muss seine Wartekosten verdienen*.
- **Schließt die Lücke aus W3:** falls „Signal (Ereignis)“ nach E-224 das Kaufen unterdrückt (offen), dann nur, wenn das Pausieren gegen
  DCA nicht verloren hat.
- **Nimmt den Nachtrag zu E-242 für die Pause-Raten in der Wirkung zurück:** *„keine Hürde, kein Abzug im Urteil“* gilt dort nicht mehr —
  über die Freigabe sind die Wartekosten eine Hürde (Niveau ≥ DCA heißt Timing ≥ Wartekosten); im Timing-Urteil (Rang) stehen sie nicht.
  Für alles andere gilt der Nachtrag weiter. Die Vorlage hat das genannt (Bewertung: Vorgabe ✘); gewählt hat der Nutzer danach.
- **Beantwortet** E-242, Nachtrag, Frage 12 a (b1/b2/b3): W7 F = **b1 + b3** (W7 = b3).
- **Hält E-231 (iii)** — die Rolle wechselt vom alleinigen Vergleich zur **Freigabe-Bedingung**, ergänzt um den Zufallstest (W7 F = W1 +
  W7); ebenso der Baustein *„gegen DCA mit gleichem Kapital am Endvermögen“* aus C (E-242). Die Zielgröße aus E-231 (*„beim Messplan
  festzulegen“*) ist damit festgelegt (Endvermögen in Einheiten); Stichtag und Reste bleiben offen.
- **„Aussetzen“** bekommt keinen eigenen Maßstab; es wird über die Pause-Raten beurteilt (Lesart im Nachtrag zu E-242 bleibt).
- Die Freigabe kann die Fehlalarme **gegenüber W7 (Rang allein)** nicht erhöhen — ein Signal muss beide Bedingungen bestehen. Zusatzgeld
  (F2-H1) und Teilverkauf (gegen Halten) **unverändert**. R-R11: F2-H3 bleibt gültig.
- *Lesart:* scheitert nur die Freigabe, steht in der Mail als Bewertung mit Vorbehalt *„Timing besser als Zufall, verdient seine
  Wartekosten nicht“*. Gemeint ist die **Wechselmail** (E-228). Die Bilanz zählt nur Prüfzeit-Episoden als Beleg; ältere Zyklen stehen
  dort nur als Beschreibung, gekennzeichnet (E-242).
- **Ehrliche Grenze:** seltener ein Signal als ohne Freigabe; ein Pechfall weniger Episoden kann ein echtes Timing sperren; gemessen nur
  auf Prüfzeit-Ereignissen (E-242). Verwandtes Beispiel, kein Beleg: F2 BTC Start 2017 (Auskunft, ganzes Kapital) — Zone 0,82 × DCA gegen
  Zufall im Median 0,59 ×, Rang 0,885 (über dem Zufall, nicht gesichert, unter DCA).

**Offen — vor dem Messplan festzulegen:**
- **Paar-Nullwelt:** Art der Zufallspaare (Ballung, eine Bestätigung je Episode, Rang über Blöcke) und **Selbsttest vor dem ersten
  Blick**; sie braucht die Pause-/Wiederaufnahme-Regel (für „gleiche Länge“) und die Aufteilung auf q-Stufen und Bestätigung (für die
  Staffel; E-231, Frage 10) · Schwelle des Rangs für „schlägt den Zufall“ und Mindestzahl der Episoden (Messung, nicht Setzung) · Holm
  über die Prüfzeit-Tests (E-200).
- **Einheiten-Vergleich:** Stichtag und Reste-Regel (E-231) · gilt nur, wenn die Raten in **dasselbe** Asset zurückgehen (Topf je Asset
  oder gemeinsam: Frage 10, E-239) und dazwischen nichts verkauft wird — **der Teilverkauf K1/K2 (E-232, E-237) ist ein solcher Verkauf;
  wie er im Vergleich behandelt wird, ist offen (Frage 10, E-238)**.
- **Stufen:** ob „Signal (Ereignis)“ nach **E-224** das Kaufen unterdrückt (offen, E-242). Die übrigen Offen-Punkte aus E-242 (Messanlage,
  Daten) gelten weiter.
Nicht gewählt: W7 (Niveau nur Auskunft) · W6 (= W4 mit Band null) · W1 · W2 · W3 · W4 · W5 · W0.
*Gegenprüfung 09.12. (nach Neustart) eingearbeitet:* Lesart „scheitert nur die Freigabe“ aus dem Entschieden-Block genommen; Lücke aus
W3 als Wirkung ergänzt; Weg zur Empfehlung im Kopf; Nachtrag zu E-242 „nimmt zurück“ statt „ändert“, betroffener Satz genannt; b1/b2/b3
beantwortet; Rollenwechsel E-231 (iii), Zielgröße festgelegt; Fehlalarme gegenüber W7; Gleichung gegen Mittelwert, Urteil über Rang,
stichprobenabhängig; Teilverkauf als Verkauf; Offen um Nullwelt-Voraussetzungen, Rangschwelle, Holm; Wechselmail; Klartext; Rückverweise
in E-226, E-227, E-228, E-229, E-231, E-242 nachgezogen.
**Kein Code geändert. Betrieb unverändert.** Heute ändert sich nichts — gemessen wird in P3 (E-216). Nächster Schritt: das **Füllen der
Zellen** (Zeile Spot Kern zuerst); Frage 10 später.
*(Ziel-Stufe der Pause-Raten — eine Gruppe, Stufe je Regel: „Signal (Ereignis)“, **E-244**.)*
*(Bilanz der Episoden: Muss, **E-245**.)*
*(Die Zonen-Episode für „bereithalten“ legt **E-246** fest; die Episodendefinition der Paar-Nullwelt („eine Bestätigung je Episode“) bleibt hier offen und ist davon getrennt.)*
*(Ins Maßstab-Register nach **E-257** — Status „entschieden, nicht gebaut“; Nullwelt und Selbsttest offen.)*
*(Dieselbe Form für den Hebel: **E-262** (NF1) — der Vorsprung urteilt, das Niveau brutto gibt als Punktwert frei.)*
*(**E-263**: die Punkte „vor dem Messplan festzulegen“ stehen auf der Liste für den Messplan P3.)*
*(Nachtrag 16.12.: W7 F gibt die Pause frei, vorher ist sie still — **E-272**.)*
*(Nachtrag 16.12.: Raten gehen ins selbe Asset zurück (T-a) — Einheiten-Vergleich gilt — **E-274**.)*

# E-244 · N Zellen füllen, Frage 20 a: Ziel-Stufe „Signal (Ereignis)“ für alle fünf Hinweis-Gruppen der Zeile Spot Kern (ZS1) (11.12.2026)

Nutzer 11.12.: *„ZS1 alle Signal“* · Anlass: Scheideweg-Voranalyse §27.20, 20 a (zweimal gegengeprüft).

**Entschieden — ZS1 (von ZS1, ZS4, ZS2, ZS0):**
- **Ziel-Stufe „Signal (Ereignis)“** (E-242) für die **fünf Hinweis-Gruppen** der Zeile Spot Kern: **Pause-Raten** (aussetzen · wieder
  aufnehmen · Maximum — gemeinsam, die Stufe hängt an der Regel, E-243) · **Zusatzgeld bereithalten** · **Zusatzgeld einsetzen** ·
  **Teilverkauf K1** (BTC) · **Teilverkauf K2** (ETH, SOL).
- **Ziel** heißt: die Gruppe **darf** „Signal (Ereignis)“ werden, sobald sie auf Prüfzeit-Ereignissen trägt. **Heute** bleibt jede Gruppe
  **Bewertung mit Vorbehalt**.

**Folgerung und Lesart:**
- **Grundlage:** Nutzer 24.11. — Signale bleiben Ziel, *„…kann ich nicht sagen das System wird ohne Signale auskommen“*.
- **Prüfmaßstab je Gruppe** (Folgerung aus E-242/E-243, dort Lesart): Pause-Raten W7 F · bereithalten Fehlhinweise (**Schwelle offen**,
  E-242) · einsetzen ein Euro am Boden gegen einen Euro an beliebigen Tagen (F2-H1) · K1/K2 gegen Halten, abhängig von Rückkauf oder
  Entnahme (Frage 10).
- **Bestätigt** das Ziel „Signal“ aus E-226 (dort nur Einordnung) **in der Form „Signal (Ereignis)“** (E-242) — nicht als Messnorm-Signal;
  setzt, was E-242 dem Füllen überließ (*„Die Ziel-Stufe der Zellen setzt das Füllen der Zellen“*). Erste gesetzte Ziel-Stufe der Leistungsliste.
- **P3** sieht je Gruppe eine Messung vor — fünf auf seltenen Ereignissen; die meisten bleiben lange Bewertung (ehrliche Grenze E-242).
- **K2:** die Nähe zu Regel 3 bleibt als Vorbehalt (d) in jeder K2-Mail (E-237); das Ziel ändert ihn nicht.
- **Nicht Teil dieser Entscheidung:** begleitende Information bleibt Information; die **Kapitulationsmarken** bleiben nach E-229
  (*„sperrt nichts, bis sie vorwärts belegt ist“*) — eine Rolle als Bedingung wäre eine eigene Frage; der **Rückkauf** bekommt seine
  Ziel-Stufe mit Frage 10.
- ⚠️ **Gewicht von E-224 steigt:** E-224 unterdrückt nur bei **Heute-Stufe** Signal — die Ziel-Stufe allein bewirkt nichts. Die offene
  Frage aus E-242 (*zählt „Signal (Ereignis)“ als Signal im Sinn von E-224*) wird wirksam, sobald die Heute-Stufe von „aussetzen“ in P3
  „Signal (Ereignis)“ erreicht; abgesichert durch die Freigabe aus E-243 (nur, wenn das Pausieren gegen DCA nicht verloren hat). Sie bleibt offen.

Nicht gewählt: ZS4 (K2 Ziel Bewertung) · ZS2 (Signal nur für Pause-Raten und einsetzen) · ZS0 (zurückstellen).
*Gegenprüfung 11.12. eingearbeitet:* Prüfmaßstäbe aus dem Entschieden-Block in die Lesart (wie bei E-242), „bereithalten“ Schwelle offen; „Signal (Ereignis)“ statt Messnorm-Signal bei der Bestätigung von E-226; E-224 wirkt erst über die Heute-Stufe; Grundlage 24.11.; Rückverweise in E-223, E-224, E-243 ergänzt.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **20 b — Muss/Soll/Kann je Eintrag.**
*(Muss/Soll/Kann der Zeile: **E-245** (MS6, alles Muss).)*
*(Nachtrag 16.12.: Kapitulationsmarken als Bedingung = K-Kandidat, Messung P3; keine N-Frage — V35, **E-277**.)*

# E-245 · N Zellen füllen, Frage 20 b: Zeile Spot Kern — alles Muss (MS6) (12.12.2026)

Nutzer 12.12.: *„MS6 alles Muss“* · vorher die Nachfrage *„Prüfe ob und wie ‚alles muss‘ aus aktueller sicht machbar sind und bereits
jetzt entschieden werden können …“* · Anlass: Scheideweg-Voranalyse §27.20, 20 b samt Nachfrage Machbarkeit (beide gegengeprüft).

**Entschieden — MS6 (von MS1–MS6, MS0):**
- **Muss** — P3 sieht es von Anfang an vor (Maßstab 20 b: *Zielbild ohne den Eintrag erfüllt?*):
  Pause-Raten (aussetzen · wieder aufnehmen · Maximum) samt Stand des Sparplans · Bilanz der Episoden · Zusatzgeld bereithalten ·
  Zusatzgeld einsetzen · Bestand je Asset · Fakt je Asset · Teilverkauf K1 und K2 samt Status · Kapitulationsmarken samt Mitschreiben ab
  Start · **q-Stufen als Dollar-Grenzen** · **Kanal**; der **Vorbehalt** je Hinweis wie der Hinweis.
- **Soll, Kann:** leer.
- **Nicht eingestuft:** Rückkauf · Entnahme · Ausgleich über die Raten und 70/20/10 (offen, Frage 10; E-240/E-241) · Kryptophase und
  Makrolage (Phasenbild aller Zeilen, E-220).

**Folgerung und Lesart:**
- **Muss heißt vorsehen — nicht sperren, nicht vertrauen:** der Kanal bleibt *„fremd, im Nachhinein gesetzt“* und Messkandidat (K44);
  die Kapitulationsmarken *sperren nichts, bis sie vorwärts belegt sind* (E-229); die Heute-Stufe bleibt Bewertung (E-244).
- **Vorbedingungen für P3** (Folgerung aus der Nachfrage 12.12., §27.20 — gilt für MS1 und MS6 gleich; vom Nutzer nicht eigens entschieden): **V1** Nutzungsbedingungen der
  Coin-Metrics-Daten (MVRV) klären — sonst eigene Entscheidung zu q (E-64); **V2** am NB lange Tagesreihen in **eigener Datei**, auf
  derselben Vergleichsbasis wie die Messung (q, Kapitulationsmarken samt Breite über dieselbe Symbolmenge, Kanal, Fakt je Asset; Betriebskopie
  `messdaten.db` nicht verlängern); das **Mitschreiben** der Marken ab Start ist nur dann ein Beleg, wenn es von Tag 1 an gleich gerechnet
  wird wie in der Messung. An **q** hängen acht Einträge samt Bestätigung — V1/V2 gehören an den **Anfang** von P3.
- **Bauanforderungen** aus derselben Bewertung: Startzustand K1/K2 aus der q-Geschichte rekonstruieren (im ETF-Markt lag q nie über
  0,90 — K1 kann im laufenden Zyklus womöglich nie scharf werden) · dieselbe Kursquelle wie die
  Messung oder Abweichung ausweisen · Quellenangabe Fear & Greed (und ggf. Coin Metrics) in Mail **und** Statusseite · verpasste Tage
  nachrechnen.
- **NB-Leistung** ist kein Engpass (drei Assets, einmal täglich); Ausgabe über **Mail und Statusseite**, nicht die GUI.
- Ändert die Empfehlung aus 20 b (MS1) — Grund: der Auftrag „Marken, Durchschnitte“ gehört zum Zielbild (3), und der Soll-Grund „erst mit
  mehr als 500 T am NB“ entfällt mit V2.

- **Ehrliche Grenze:** P3 wird für diese Zeile umfangreich; die Soll-Stufe bleibt hier ungenutzt (Nachteil von MS6 aus 20 b).

*Gegenprüfung 12.12. eingearbeitet:* V1/V2 als Folgerung „für MS1 und MS6 gleich“ statt „jede Einstufung“; Mitschreiben gleich gerechnet und K1 ggf. nie scharf ergänzt; ehrliche Grenze; Rückverweise in E-226, E-229, E-232–E-237, E-240, E-241, E-243 nachgezogen.

Nicht gewählt: MS1 (Dollar-Stufen, Kanal Soll) · MS2 (K1/K2 mit Frage 10) · MS3 (K1/K2 Soll) · MS4 (Anzeige der Marken Soll) · MS5
(schlank) · MS0 (zurückstellen).
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **20 c — Episodenregel für „bereithalten“ (E-234).**
*(Nächster Schritt erledigt: 20 c → **E-246**.)*

# E-246 · N Zellen füllen, Frage 20 c: neue Zonen-Episode an der Lage (q dazwischen über 0,50), Nachfüll-Erinnerung im Zusatz „einsetzen“ (EP6) (12.12.2026)

Nutzer 12.12.: *„EP6 Lage + Nachfüllen“* · Anlass: Scheideweg-Voranalyse §27.20, 20 c (zweimal gegengeprüft, Zahlen unabhängig nachgerechnet).

**Entschieden — EP6 (von EP0–EP6):**
- **Neue Zonen-Episode** für „Zusatzgeld bereithalten“ erst, wenn **q seit dem letzten Hinweis über 0,50 war** (die Zone also nach einem
  deutlichen Anstieg verlassen hatte). Pendelt q nur um 0,20, kommt kein neuer Hinweis. Ersetzt die Setzung „mehr als 30 T außerhalb der
  Zone“ aus E-234.
- **Nachfüll-Erinnerung:** der Zusatz „einsetzen“ der Wechselmail „Maximum“ (E-235) enthält den Satz, das bereitgehaltene Geld ggf.
  nachzufüllen — die Zone gilt weiter. Keine zusätzliche Mail. (Häufigkeit offen, Frage 10.)

**Folgerung und Lesart:**
- **Warum zwei Teile:** der Fall, um den es beim Bereithalten geht (*„Wichtig ist, dass Fiat auf der Börse ist falls der Fall
  eintritt“*, E-234) — Geld an einer frühen Bestätigung eingesetzt, Boden später —, liegt **innerhalb** einer Zone (2022: 13.06. → 09.11.);
  keine Episodenregel deckt ihn, darum die Erinnerung im Zusatz „einsetzen“.
- **Beschreibung** (bekannte Daten ab 2015, Daten bis 04.10.2026, nach mindestens acht Blicken — keine Messung, E-63/E-216): 5 Zonen-Episoden
  (2015-01 · 2018-11 · 2020-03 · 2022-05 · 2026-02), 0 ohne Boden; unempfindlich für Grenzen von 0,35 bis 0,70. Den Abstand zur Grenze
  stützt **ein** Fall (2019 → 2020, q bis 0,72). Die Regeltypen wurden nach dem Blick vorgelegt; nur 0,50 (Mitte der Skala) nicht aus der
  Tabelle gewählt.
- **Aufbau wie K1/K2** („wieder scharf“). E-234 hatte „je Episode“ statt einer Regel wie K1 (q über 0,90) gewählt und eine mildere
  Bedingung *„damit nicht widerlegt“* genannt — 0,50 ist eine solche.
- **„Episode“** heißt hier nur die Zonen-Episode für „bereithalten“ — nicht die Episoden der Bodenregel (§27.18) und nicht die
  Pause-Episoden des Sparplans (Regel offen).
- **Ehrliche Grenze:** ein neuer Absturz nach **schwacher** Erholung (q bleibt unter 0,50) bekommt kein neues „bereithalten“ — nur die
  Wechselmail an der Bestätigung samt Nachfüll-Satz. Das System weiß nicht, ob das Geld wirklich eingesetzt wurde (nur über deinen
  Eintrag, E-233).

**Offen (mit Ort):**
- ob die Nachfüll-Erinnerung bei **jeder** Bestätigung kommt — hängt an „einsetzen einmal je Episode oder bei jeder Bestätigung“ und am
  Ende von „bereit“ (**Frage 10**); kommt „einsetzen“ nur einmal, braucht der Satz einen eigenen Anlass;
- beim Bau: **Startzustand** — ist die Regel beim Start „scharf“? aus der q-Geschichte rekonstruieren (wie K1/K2, E-245); welches q beim
  Zoneneintritt gilt (Tag oder Vortag, E-235 offen); Wortlaut des Nachfüll-Satzes und ob er auch auf der Statusseite steht (dort steht
  „einsetzen“ ebenfalls, E-235);
- beim Bau: ob dieselbe Regel klärt, was für K1/K2 *„nach einer Zone“* heißt (ein kurzer Pendeltag?), und für eine Wechselmail, falls Frage 10
  den Zoneneintritt zum Sparplan-Wechsel macht (E-235); Episodendefinition der Paar-Nullwelt (E-243); Zahlen in E-235 gelten für 30 T.

Nicht gewählt: EP1 (30 T bestätigen) · EP2 (90 T) · EP3 (Lage ohne Nachfüll-Satz) · EP4 (EP3 mit 180-T-Ersatzregel) · EP5 (neues
„bereithalten“ nach Bestätigung — 3 ohne Boden, deckt 2022 nicht) · EP0 (bis Frage 10).
*Gegenprüfung 12.12. eingearbeitet:* Häufigkeit des Nachfüll-Satzes offen; Startzustand, q Tag/Vortag, Statusseite ergänzt;
Rückverweise E-232, E-237, E-242, E-243; „Zeile gefüllt“ auf die Fragen des Füllens begrenzt.
**Kein Code geändert. Betrieb unverändert.** Damit sind die **Fragen des Füllens der Zeile Spot Kern** (20 a–20 c: E-244 bis E-246)
entschieden. **Offen bleiben** Frage 10 (Rückkauf, Entnahme/Ausstieg, Ende von „bereit“, Töpfe, „einsetzen“ einmal oder je Bestätigung,
Prüfmaßstab K1/K2) und die Punkte aus §27.20 Teil B (Pause- und Wiederaufnahme-Regel samt Marktphase, Ausgleich über die Raten und
70/20/10, Bandzahlen, ob „Signal (Ereignis)“ nach E-224 das Kaufen unterdrückt, Zeitfrage je Asset, Messanlage, Ort der Leistungsliste).
„ausführbar“ steht als Fakt in §27.20 Teil A (*ja, durch dich*, E-223).
*(**E-263**: Frage 10 und §27.20 Teil B kommen gebündelt mit der Zeile Spot Alt; „hängt an F“-Teile bleiben bis F offen.)*
*(Nachtrag 16.12.: Zonen-Episode auch für den Einsatz verwendet (Lesart); Nachfüll-Satz an jeder weiteren Bestätigung — **E-275**.)*
*(Nachtrag 16.12.: Nachfüll-Satz hat seinen eigenen Anlass in der Mail an weiterer Kapitulation — **E-276**.)*
*(Geändert durch **E-317**, 19.12.: q > 0,50 auch Auslöser des letzten Teils.)*

# E-247 · N Zellen füllen, Frage 21 a: Ziel-Stufe „Signal“ in allen vier Spalten der Zeile Hebel Long (ZH1) (12.12.2026)

Nutzer 12.12.: *„ZH1 alle Signal“* · Anlass: Scheideweg-Voranalyse §27.21, 21 a (zweimal gegengeprüft).

**Entschieden — ZH1 (von ZH1, ZH2, ZH3, ZH0):**
- **Ziel-Stufe „Signal“** in allen vier Spalten **Meiden · Einstieg · Führung · Ausstieg** der Zeile Hebel Long, für **beide Klassen**
  (Kern BTC/ETH/SOL · Altcoins gepoolt, E-222). Prüfmaßstab ist die **Messnorm** mit dem **Messfenster je Regel** (E-223, E-225).
- **Ziel** heißt: die Zelle **darf** Signal werden, sobald eine Regel dort nach Messnorm trägt. **Heute** ändert sich nichts — die
  Heute-Stufe bleibt bei dem, was nach Messnorm trägt (E-223); REGEL0 läuft unverändert (E-199).

**Folgerung und Lesart:**
- **Grundlage:** Nutzer 24.11. — Signale bleiben Ziel, *„…kann ich nicht sagen das System wird ohne Signale auskommen“*.
- **Die Bedingungen bleiben** (das Ziel ändert keine): ein Weg wird nur Signal, wenn er trägt **und** seine Bedingungen erfüllt — W-IV
  braucht für die **Anwendung** eine Änderung von F-B (F; E-196); neue Einstiegsmessungen nur bei neuer Information, alte Kandidaten wie
  O13 und Kern-Short nur mit ausdrücklicher Änderung von E-156 (E-170 F-C); Regel 3 — beim Hebel kein Asset-Rang (etwa `oi_aenderung`
  als Querschnitts-Fünftel).
- **Zuordnung** (Lesart aus §27.21, mit vorgelegt, nicht eigens entschieden): die Stufe hängt an der **Regel** (sinngemäß E-243, dort für Spot Kern entschieden); ein
  Ausstieg, der **Teil der Einstiegsregel** ist, wird mit ihr gemessen und trägt ihre Stufe — so Haltedauer und Liquidationsgrenze der
  ATR-Stufe (E-225). Eine **eigene** Ziel-Stufe braucht eine Spalte nur für Regeln, die für sich wirken: Sperre vor dem Einstieg,
  Führungsregel an einer offenen Position (W-IV), Ausstieg aus einem Zustand oder Ereignis (K2–K5). **Offen:** ob W-XII (Ziel/Stop gepaart) Teil
  einer Einstiegsregel oder eigener Ausstieg ist, und das Messdesign je Regel — beides legt der Messplan der Regel fest.
- **Geltungsbereich:** trägt eine Regel nur in einer Klasse, ist das ihr Geltungsbereich im Prüfmaßstab. Der Kern zusammen erreicht auf
  24 h die Blockzahl der Messnorm (MDE 0,62 Pp, E-145); für BTC allein blieb der Nachweis aus (2.701, rund 30 Signale im Jahr). „Messbar“
  heißt nur: die Blockzahl reicht — nicht, dass ein Effekt in der Größe von REGEL0 (rund 0,55 %, E-170 F-A) auflösbar wäre.
- **Meiden:** eine Sperre unterdrückt nur mit Heute-Stufe Signal (E-224) — erst das Ziel „Signal“ macht sie überhaupt möglich (Folgerung:
  die Heute-Stufe liegt nicht über der Ziel-Stufe).
- **P3** plant bis zu vier Arten von Messungen; welche zuerst kommt, entscheidet **K** für die Katalog-Ideen, für die W-Wege der Rückstand
  (E-206/E-216). Die Aussicht für Einstieg und Meiden ist nüchtern (G7, W-II,
  W-VIII, M1); seltene Risiko- und Termin-Regeln erreichen die Messnorm vielleicht nicht.
- **Ehrliche Grenze:** ein **Ertrags**vorteil hat in keiner Spalte getragen (E-165 Zwischenfazit, *nicht* als Richtung festgeschrieben); auf
  der 24-h-Geometrie trug bisher nur der Schutz, die ATR-Stufe (2.681). Daneben trägt `oi_aenderung` als Sperre auf längeren Fenstern
  (H20, `barriere` H1–H5), nicht auf 24 h — für Meiden zählt das, E-225 erlaubt dort längere Fenster. Das Ziel ist Rahmen, kein Versprechen.
- **Nicht Teil dieser Entscheidung:** H15-Liquidationswarnung und 72-h-Erinnerung (21 b) · Muss/Soll/Kann (21 c) · wie REGEL0 heute in
  der Liste steht (**R**) · welche Regeln die Spalten füllen (**K** und Grundsatz) · Regelwahl aus der langsamen Lage (**F**) · ob W-XII/W-IV
  O13 im Sinne von F-C berühren · Richtungsschalter (Zeile **Hebel Short**) · Werte der Positionsgröße (deine Sache, E-44).

Nicht gewählt: ZH2 (Signal nur Einstieg und Meiden — W-IV und K42 könnten nur warnen) · ZH3 (nur Einstieg — keine Sperre möglich) ·
ZH0 (zurückstellen). Erwogen, nicht vorgelegt: acht Einzelfragen je Spalte und Klasse · Kern-Einstieg Ziel „Bewertung“ (Grund entfiel: der
Kern erreicht die Blockzahl, E-145).
*Gegenprüfung 12.12. eingearbeitet:* Rückverweis E-196 (W-IV im Rückstand, nicht im Grundsatz; Führung als Lesart); Messbarkeit des Kerns
als Blockzahl statt Auflösung; ehrliche Grenze samt `oi_aenderung` und E-165-Vorbehalt; E-243 „dort für Spot Kern“; Reihenfolge K vs.
Rückstand; Meiden als Folgerung gekennzeichnet. Rückverweise in E-196, E-199, E-222, E-223, E-224, E-225.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **21 b — Ausnahmen vom Ausgabeort** (H15-Liquidationswarnung, 72-h-Erinnerung).

*(21 b entschieden: **E-248** — H15 Ausnahme vom Ausgabeort, 72-h-Erinnerung mit der 24-h-Erinnerung zu R.)*
*(21 c entschieden: **E-249** — MH1, alles Muss.)*
*(Gegenstück für Hebel Short: **E-251** — ZK1, „Signal“ in allen vier Spalten.)*
*(Prüfmaßstab Hebel Short: **E-253** — derselbe wie hier, gespiegelt; ändert er sich hier, folgt Short mit. Gemeinsame Frage (a) Messnorm oder B1–B7, (b) Niveau brutto — vorgemerkt nach 22 f, berührt diese Entscheidung.)*
*(Gemeinsame Frage (a) entschieden: **E-257** (MA6b) — „Prüfmaßstab ist die Messnorm“ gilt hier in der Gestalt Messnorm in der Zeit; „der Kern erreicht die Blockzahl“ setzt sie voraus.)*
*(Nach **E-258**: SOL steht in der Stunden-Messbasis erst ab 2023-09 — für die Wahl 2023 auf dem Kern ist Deckung nötig (Nachladen), sonst fehlt der Zeitraum ausdrücklich; berührt die Blockzahl.)*
*(Teil (b) entschieden: **E-262** (NF1) — eine Zelle wird Signal, wenn die Regel trägt **und** das Niveau brutto freigibt.)*

*(**E-284** (17.12.): die Änderung von F-B für W-IV ist erfolgt — anwendbar, sobald es trägt; vor Terminen nur Senken/Schließen (E-285, E-287).)*

# E-248 · N Zellen füllen, Frage 21 b: H15-Hebelführung bleibt eigene Mail (Ausnahme vom Ausgabeort), die 72-h-Erinnerung geht mit der 24-h-Erinnerung zu R (AG5) (13.12.2026)

Nutzer 13.12.: *„AG5 H15 jetzt, 72 h zu R“* · Anlass: Scheideweg-Voranalyse §27.21, 21 b (zweimal gegengeprüft).

**Entschieden — AG5 (von AG0–AG5):**
- **H15-Hebelführung bleibt eigene Mail** — ausdrückliche **Ausnahme vom Ausgabeort** (E-223), wie E-228/E-232/E-235/E-237 für Spot Kern.
  **Umfang:** die H15-Sammelmail mit **allen heutigen planunabhängigen Meldezuständen** (LIQUIDATION NAHE 15/10/5 %, LIQUIDATION ERREICHT,
  KURS FEHLT; die Plan-Führung siehe *Offen*) samt der
  Information darin (Finanzierung in EUR, *„seit n h offen (Regel 24 h)“*, Ergebnis, Charts); Statusseite wie heute.
- **72-h-Erinnerung** (E-123 E2): **jetzt keine Ausnahme.** Sie geht zu **R** — wie die **24-h-Erinnerung** (E-123 E1) und die
  **Korrekturmail** (E-46 D1), die schon die Vorlage dorthin ordnete (§27.21, *Nicht hier*) — und steht ausdrücklich auf dessen Liste
  (Rückverweis in E-199; Voranalyse §27.2 unter der Tabelle, zur Zeile R). Bis dahin läuft sie
  unverändert weiter (E-199) — ohne ausdrückliche Ausnahme, wie heute.

**Folgerung und Lesart:**
- **Stufe H15:** Ziel- und Heute-Stufe **Information** — ein Gegenwartsfakt (Abstand zur geschätzten Liquidation). E-88: *„Ein Fakt zum
  Schutz der Position (RM-11), kein Handelssignal; Entscheidung und Handlung beim Nutzer.“* Die Ausnahme macht H15 **nicht** zum Signal; sie löst keinen Kauf aus (Regel 4 nicht
  berührt, wie E-235).
- **Grund der Ausnahme:** eine Handlung an einem gehaltenen, gehebelten Bestand (*„Eigenkapital nachschießen, Hebel senken oder schließen: die
  Entscheidung liegt bei dir“*) gegen einen **nicht umkehrbaren** Verlust; auf der Statusseite allein ginge sie unter (Begründung wie E-232 — aber **nicht** „selten“, siehe *Ehrliche Grenze*).
  Sie gilt für **jede** echte Hebelposition, auch ohne REGEL0-Signal (*„eigene Entscheidung“*) — darum hängt sie nicht an R.
- **Abgrenzung zu E-225:** die Liquidationsgrenze der ATR-Stufe ist Schutz **am Einstieg** und Teil der Regel; H15 ist Schutz **während des
  Haltens** jeder echten Position, unabhängig von einer Regel.
- **Warum die 72-h-Erinnerung zu R:** sie liest die REGEL0-Signaltabelle, kommt nur nach verschickter 24-h-Erinnerung und gehört nach E-225 zur
  Haltedauer der Regel. Ihr Inhalt ist zum Teil Rückblick-Statistik aus §23.68 (nach der Begriffsbestimmung von E-223 Bewertung); ein Signal
  ist sie nicht. Die 72-h-Marke ist kein Signalgeber (Regel 1 nicht berührt). Eine Ausnahme jetzt hätte R vorgegriffen.
- **Die Spannung, offen benannt:** E-91 verlangt *„Mail nur mit Handlung (Coin, Handlung, Frist, gemessene Begründung mit Belegstufe)“*. H15
  hat weder Frist noch gemessene Begründung; die 15 % sind *„fachlich gesetzt“* (E-88). Die Ausnahme ist darum eine **ausdrückliche Abweichung**
  von E-223, keine Erfüllung von E-91. Die Freigabe als Mail (E-92, *„ja H15 pushen, wenn alles geprüft und gegengeprüft wurde“*) liegt vor
  E-223 und ist kein Präzedenzfall; die Rangfolge *„nach E-91 zuerst die Handlung“* in E-92 war meine Festlegung.
- **Ehrliche Grenze:** bleibt eine Position im Warnband oder fehlt der Kurs, kommt die Mail **täglich** (jede Stufe höchstens einmal je
  UTC-Tag); wie oft sie im Betrieb gemailt hat, ist nicht belegt. Sie läuft nur am NB, mit Schalter `hebelfuehrung_aktiv`; die Positionen
  kommen über den Bitpanda-Schlüssel aus der **neuen** Schnittstelle (`/v1/operations`, seit 16.10., P11b) — die Abschaltung der alten am
  31.01.2027 (E-207) trifft nur deren Rückweg.

**Offen (mit Ort):**
- **R:** Stufe und Ausgabeort von 24-h-Erinnerung, 72-h-Erinnerung und Korrekturmail, zusammen mit der Signalmail.
- **Plan-Führung** (SCHLIESSEN, HEBEL SENKEN, STOP NACHZIEHEN) in derselben Mail: bleibt an der alten Kette (stillgelegt, E-164; E-163) und
  wird bei einem Bau neu eingeordnet. Eine künftige Führungsregel mit Heute-Stufe Signal ist keine Ausnahme; wie sie sich mit der H15-Mail
  verbindet, ist **Bau**.
- **Zeile Hebel Short:** ob die Ausnahme auch dort gilt, wird dort bestätigt (technisch führt H15 Short schon).
- **Künftige Regeln:** ob eine Regel eine Erinnerung beim Überschreiten **ihrer** Haltedauer bekommt — Messplan bzw. Bau der Regel.
- **Muss/Soll/Kann:** 21 c.

Nicht gewählt: AG1 (beide als Ausnahme — Ausnahme für eine Mail, deren Grundlage R vielleicht wegnimmt) · AG2 (72 h als Zusatz der H15-Mail
und auf der Statusseite — Überschreiten nur zufällig sichtbar, greift R vor) · AG3 (keine Ausnahme — Liquidationsnähe ginge unter) · AG4
(Klasse „Gegenwartsfakt gegen nicht umkehrbaren Verlust“ — ein Anwendungsfall, weiche Grenze) · AG0 (alles zurückstellen bis R — R klärt H15 nicht).
Rückverweise in E-88, E-92, E-123, E-199, E-223, E-247.
*Gegenprüfung 13.12. eingearbeitet:* Ergänzung für R an die Zeile R (§27.2) statt in §27.5 · „planunabhängige“ Meldezustände (der Code
meldet sechs, die Plan-Führung steht unter *Offen*) · 24-h-Erinnerung und Korrekturmail als Einordnung der Vorlage gekennzeichnet · „wie
E-232, aber nicht selten“ · E-88 vollständig zitiert · Bitpanda-Weg nachgeprüft (neue Schnittstelle; alte nur Rückweg).
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **21 c — Muss/Soll/Kann je Eintrag** der Zeile Hebel Long.

*(21 c entschieden: **E-249** — H15 ist Muss der Zeile Hebel Long.)*
*(Zeile Hebel Short, 22 e: **E-255** — die Ausnahme gilt auch für gehaltene Short-Positionen (HS1); „technisch führt H15 Short schon“ gilt nur für den Rechenteil, die Positionen kommen heute nur als Long an.)*

# E-249 · N Zellen füllen, Frage 21 c: Zeile Hebel Long — alles Muss, Plätze und verallgemeinerte Bausteine (MH1) (13.12.2026)

Nutzer 13.12.: *„MH1 alles Muss“* · Anlass: Scheideweg-Voranalyse §27.21, 21 c (zweimal gegengeprüft).

**Entschieden — MH1 (von MH1–MH5, MH0):**
- **Muss** — P3 sieht es von Anfang an vor (E-223: ohne den Eintrag erfüllt kein Umbau/Neubau das Zielbild):
  - **Plätze** (Fähigkeit, Regeln zu führen, samt Ausgabe und Verfolgung; Inhalt kommt später): **Regelwahl aus neuer Information**
    (Tageszustand, Ereignisse je Asset, E-170 F-B) · **Einstieg** (Signalmail mit Handlung, gemessener Begründung samt Belegstufe und
    Chart; Haltedauer als Teil der Regel, E-225) · **Führung** · **Ausstieg** (ob W-XII dazugehört, ist offen, E-247) · **Meiden** (Sperre, unterdrückt nur mit Heute-Stufe Signal).
  - **Bausteine**, in **verallgemeinerter** Form: **ATR-Stufe** als Teil jeder Einstiegsregel (heute nur 24 h; eine eigene Stufe für längere
    Haltedauer ist Bau, E-225) · **H15-Hebelführung** samt eigener Mail
    (E-248) und Statusseite · **Positionen aus Bitpanda** · **Rechnung der Positionsgröße**, Werte anpassbar — die Werte bleiben deine Sache (E-44) · **Ausführbarkeit am
    Handelsplatz** (Kurs bei Bitpanda gegen den Messkurs; Hebelangebot als Daten oder Hinweis) · **Erfolgsmessung und Bewährung je neuer
    Regel** (Messstand, deine Hebel-Trades in EUR zum Schlusskurs, Erwartungsband, Stoppkriterium, Monatsstand, E-200 B; ob REGEL0 eine Bewährung
    bekommt, entscheidet **R**) ·
    **Hebel-Schalter je Asset** und **Kern-Absicherung**.
- **Soll, Kann:** leer.
- **Nicht eingestuft (mit Ort):** REGEL0 selbst samt ihrer Signalmail-Zeilen, Korrekturmail, 24-h- und 72-h-Erinnerung, Vorbehalt *„nicht
  robust“*, Reihenbeginn, Spur „marktweite Tage“, W-XV über Ast (b) → **R** · welche Regeln die Plätze füllen: W-IV, W-XII, W-XIV, **W-XVI**, K-Ideen,
  G7-Hinweise → Rückstand (E-195, E-206, E-216) bzw. **K** (W-XII, W-XIV auch in R Ast b) · Erinnerung bei Haltedauer einer künftigen
  Regel, Plan-Führung der alten Kette → Bau (E-248) · Regelwahl aus der langsamen Lage → **F** · Richtungsschalter → **Hebel Short** ·
  Lagebild, Makro, DVOL, Termine als Information → Phasenbild aller Zeilen (E-220).

**Folgerung und Lesart:**
- **Maßstab:** deine Kernaussage 06.11. (E-169: *„… das sollte für Einstieg, Positionsführung und Ausstieg sinnvoll sein“*) und Meiden als
  eigene Spalte (E-224, *„M1 eigene Spalte“*). **Nicht** E-247 — es setzt nur, dass jede Spalte Signal werden darf. Meiden steht nicht in
  der Kernaussage; MH2 (Meiden Soll) war die Stelle, an der anders zu entscheiden gewesen wäre.
- **Muss heißt vorsehen — nicht sperren, nicht vertrauen** (wie E-245). Die Plätze sind **Rahmen**; P3 prüft Rahmen und **Inhalt heute**
  getrennt (E-223). Heute trägt in keinem Platz eine Regel — die Heute-Stufen bleiben, wie sie sind.
- **Verallgemeinert vs. REGEL0-Form:** eingestuft ist die Fähigkeit; ihre heutige REGEL0-Form (Zeilen der REGEL0-Mail, gleicher Positionswert,
  Richtwert ohne Sperre) geht mit REGEL0 zu **R** — deine Werte bleiben deine Sache (E-44). Ausnahme: H15 und die Positionen hängen schon heute an keiner Regel.
- **Lesart (C)/(E):** dein Wort zu Kursabgleich, Schalter und Kern (E-47, E-45 F-d, E-167) galt REGEL0-Bausteinen; die Verallgemeinerung
  ist Lesart. Ebenso E-120 *„sofort“* (dort die REGEL0-Zeile).
- **Machbarkeit:** die Bausteine laufen heute am NB **nur in der REGEL0-Form** (Ausnahme H15 und Positionen); verallgemeinern ist **Bau** in
  P3. Die **Bewährung** nach E-200 B gibt es im Code **noch nicht** — ganz neu zu bauen. Die Positionen kommen seit 16.10. über die neue
  Bitpanda-Schnittstelle (`/v1/operations`, P11b); die Abschaltung der alten am 31.01.2027 (E-207) trifft nur den Rückweg `_sync_alt`.
  Hauptschlüssel laut E-207 ohne Ablaufdatum, laut Bedingungen höchstens ein Jahr (§ 3.3; Erinnerung gebaut, E-207 K8).
- **Mögliche Vorbedingung für P3** (Gegenstück zu V2, E-245): rechnet eine **gepoolte** Regel über einen Querschnitt, gilt der offene Punkt
  der Grundgesamtheit am NB (398 statt 517 Symbole); beim Hebel kein Asset-Rang (Regel 3) — ob es eine solche Regel gibt, entscheidet K.
- **W-XVI:** der Vorwärts-Beleg der Liquidationen (K4, `!forceOrder@arr`) geht verloren, solange nicht mitgeschrieben wird; ohne Zielbild-Wort
  ist das nach dem Maßstab ein Bau-Argument. Es bleibt bei E-195 (Bau nach dem Grundsatz, NB-Probe, eigenes Ja).
- **Ehrliche Grenze:** P3 baut für diese Zeile fünf leere Plätze (vier Spalten und die Regelwahl) und verallgemeinert alle Bausteine — Gerüst ohne Inhalt; die Soll-Stufe
  bleibt auch hier ungenutzt (Nachteil von MH1).

Nicht gewählt: MH2 (Meiden Soll) · MH3 (nur Einstieg Muss) · MH4 (Erfolgsmessung Soll) · MH5 (dazu Mitschreiben der Liquidationen Muss —
Abweichung vom Maßstab) · MH0 (zurückstellen bis R und K).
Rückverweise in E-44, E-169, E-170, E-195, E-200, E-223, E-224, E-225, E-247, E-248.
*Gegenprüfung 13.12. eingearbeitet:* W-XV zu R · fünf statt vier Plätze · Zusätze der Vorlage (ATR 24 h, W-XII offen, Werte deine Sache,
REGEL0-Bewährung zu R) · Rückverweis E-225. Geprüft, nicht geändert: G18-Zeile 1.486 Zeichen (Grenze 1.500 hält).
**Kein Code geändert. Betrieb unverändert.** Damit sind die **Fragen des Füllens der Zeile Hebel Long** (21 a–21 c: E-247 bis E-249)
entschieden. **Offen bleiben** R (REGEL0 samt Erinnerungen und Korrekturmail), K, F, die Zeile Hebel Short (Richtungsschalter, ob die
H15-Ausnahme dort gilt) und der Ort der fertigen Liste.

*(Zeile Hebel Short: Klassen **E-250** — Kern · gepoolt (KS1).)*
*(Richtungsschalter und Muss/Soll/Kann der Zeile Hebel Short: **E-256** — alles Muss, dieselben Plätze mit Richtung (SH1).)*
*(Größe neben dem Urteil: **E-259** (ZA1) — das Risiko über die Haltedauer deckt die ATR-Stufe, nicht die MAE-Auskunft im Messfenster.)*
*(Erfolgsmessung: **E-262** (NF1) — die Niveau-Freigabe brutto ist ein Schritt der Erfolgsmessung (Ebene B) vor der Freischaltung.)*
*(**E-263**: der Ort der fertigen Liste kommt im gebündelten Rest von N.)*

# E-250 · N Zellen füllen, Frage 22 a: Zeile Hebel Short gilt für Kern BTC/ETH/SOL · Altcoins gepoolt, wie Hebel Long (KS1) (13.12.2026)

Nutzer 13.12.: *„KS1 Kern · gepoolt“* · Anlass: Scheideweg-Voranalyse §27.22, 22 a (zweimal gegengeprüft).

**Entschieden — KS1 (von KS1, KS2, KS3, KS0):**
- Die Zeile **Hebel Short** hat dieselben Klassen wie Hebel Long: **Kern BTC/ETH/SOL · Altcoins gepoolt**. Damit ist der *Vorschlag*
  aus E-222 bestätigt; „Klasse“ heißt wie dort der Geltungsbereich, in dem gemessen wird bzw. der Betrieb läuft.
- Eine Short-Regel wird **je Klasse** gemessen und kann in einer allein tragen; wo sie trägt, legt ihre Messung fest (Geltungsbereich im
  Prüfmaßstab, wie E-247 für Long). **W-XIV (H/M/S) bleibt nur Long** (KS3 nicht gewählt; E-222: *„W-XIV betraf nur Long“*).

**Folgerung und Lesart:**
- **Messstand je Klasse:** gemessen ist bisher nur **gepoolt** (Kern-Short, 2.696: TN, echte Richtung). Für den **Kern** gibt es bei Short
  **keine** Messung; ob er die Blockzahl der Messnorm erreicht (für Long: der Kern zusammen auf 24 h ja, E-145; BTC allein Nachweis
  ausgeblieben, 2.701), ist offen. ⚠️ „Kern-Short“ (E-32) ist der gespiegelte REGEL0-Rechenkern, gepoolt gemessen — nicht diese Klasse.
- **Die Bedingungen bleiben:** messnorm-Sperre für `richtung='short'` (Zielgröße offen → 22 d), E-156/E-170 F-C (alte Kandidaten wie
  Kern-Short nur mit Änderung von E-156), ob Short-Kandidaten in den Katalog kommen (**K**), Regel 3 (beim Hebel kein Asset-Rang).
  E-189 (Short: kein W-Weg, zurückgestellt) bleibt für den Rückstand unberührt; E-222 hob die Zurückstellung nur für die Leistungsliste auf.
- **Ausführbar: nein** (Fakt, Bitpanda-Hilfe 13.12.: Short *„future update“*, ohne Datum) — eigene Angabe, berührt die Klassen nicht.

Nicht gewählt: KS2 (nur gepoolt) · KS3 (wie KS1, dazu W-XIV auch für Short) · KS0 (offen lassen, bis Bitpanda Short anbietet).
**Offen (mit Ort):** 22 b Ziel-Stufe · 22 c Ausgabe, solange nicht ausführbar · 22 d Zielgröße und messnorm-Sperre · 22 e H15 für
Short · 22 f Muss/Soll/Kann samt Richtungsschalter (§27.22).
Rückverweise in E-222, E-223, E-249.
*Gegenprüfung 13.12. eingearbeitet:* „kein neuer W-Weg“ aus dem Entschiedenen zu den Bedingungen (E-189 als stehende Zurückstellung) ·
Rückverweis in E-223 · Zeile „Offen“.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **22 b** (Ziel-Stufe je Spalte der Zeile Hebel Short).

*(22 b entschieden: **E-251** — ZK1, „Signal“ in allen vier Spalten.)*
*(22 d: **E-253** — Symmetrie mit Long entschieden; Zielgröße und Nullpunkt folgen Long, die Nullpunkt-/Niveaufrage geht in die gemeinsame Frage.)*
*(22 e/f entschieden: **E-255** (HS1), **E-256** (SH1, alles Muss samt Richtungsschalter) — die Zeile Hebel Short ist gefüllt.)*

# E-251 · N Zellen füllen, Frage 22 b: Ziel-Stufe „Signal“ in allen vier Spalten der Zeile Hebel Short (ZK1) (13.12.2026)

Nutzer 13.12.: *„ZK1 alle Signal“* · Anlass: Scheideweg-Voranalyse §27.22, 22 b (zweimal gegengeprüft).

**Entschieden — ZK1 (von ZK1, ZK2, ZK3, ZK4, ZK0):**
- **Ziel-Stufe „Signal“** in allen vier Spalten **Meiden · Einstieg · Führung · Ausstieg** der Zeile Hebel Short, für die Klassen aus
  E-250 (Kern BTC/ETH/SOL · Altcoins gepoolt).
- **Ziel** heißt: die Zelle **darf** Signal werden (wie E-247), sobald eine Short-Regel trägt und ihre Bedingungen erfüllt. **Heute** ändert
  sich nichts — die Heute-Stufe bleibt bei dem, was nach Messnorm trägt (E-223); für Short ist das nichts.

**Folgerung und Lesart:**
- **Grundlage:** Nutzer 24.11. — *„…kann ich nicht sagen das System wird ohne Signale auskommen“*; E-223 lässt das Ziel „Signal“ zu, auch
  wenn heute nichts trägt; E-247 für Long. *Nebenbeleg:* die Vorlage zu E-223 (§27.9, Option L1) dachte Ziel „Signal“ und `nur_long`
  zusammen; in den Text von E-223 ging nur *„nein, solange Bitpanda kein Krypto-Short anbietet“* ein.
- **Ziel und Ausführbarkeit bleiben getrennt** (E-223): ausführbar ist Short heute **nicht** (Bitpanda-Hilfe 13.12.: *„future update“*,
  ohne Datum). Was ein Short-Signal tut, solange es nicht ausführbar ist, entscheidet **22 c**.
- **Die Bedingungen bleiben** (das Ziel ändert keine): Prüfmaßstab ist die Messnorm (E-223, E-225), für Short **gesperrt** —
  `messnorm.Lage` lehnt `richtung='short'` ab; Zielgröße und Nullpunkt (negative Short-Drift, 2.435-richtung) → **22 d**; neue Einstiegsmessungen nur bei neuer
  Information, Kern-Short nur mit Änderung von E-156 (E-170 F-C); Short-Kandidaten in den Katalog → **K**; Regel 3 (beim Hebel kein
  Asset-Rang); E-189 (Short: kein W-Weg) bleibt für den Rückstand unberührt (E-250).
- **Zuordnung** (Lesart aus E-247 übertragen, nicht vorgelegt): die Stufe hängt an der **Regel**; ein Ausstieg, der Teil der Einstiegsregel ist, wird mit ihr
  gemessen. Eine eigene Ziel-Stufe braucht eine Spalte nur für Regeln, die für sich wirken (Sperre, Führungsregel, Ausstieg aus einem
  Zustand oder Ereignis).
- **Meiden:** eine Sperre unterdrückt nur mit Heute-Stufe Signal (E-224) — erst das Ziel „Signal“ macht sie möglich (etwa bei
  Squeeze-Gefahr; Folgerung, keine solche Regel gemessen).
- **Ehrliche Grenze:** gemessen ist nur der Einstieg gepoolt (Kern-Short, 2.696: TN, echte Richtung); Meiden, Führung und der Kern nie, der
  Ausstieg nie als Regel (alte Tagesgeometrie: die Stopweite trennt nicht, 2.435-richtung). Den einzigen auf der Hebel-Geometrie getragenen
  Schutz, die ATR-Stufe (2.681), gibt es nur für Long; die Datenquelle für H15 verwirft Short-Vorgänge
  (`importer/hebel_buch.py`). Das Ziel ist Rahmen, kein Versprechen.
- **Nicht Teil dieser Entscheidung:** 22 c (solange nicht ausführbar) · 22 d (Zielgröße, messnorm-Sperre) · 22 e (H15 für Short) ·
  22 f (Muss/Soll/Kann samt Richtungsschalter) · welche Regeln die Spalten füllen (**K** und Grundsatz) · Regelwahl aus der langsamen
  Lage (**F**) · Werte der Positionsgröße (deine Sache, E-44).

Nicht gewählt: ZK2 (Signal nur Einstieg und Ausstieg — keine Sperre möglich) · ZK3 (nur Einstieg) · ZK4 (überall „Bewertung“, bis Bitpanda
Short anbietet — vermischt Ziel und Ausführbarkeit) · ZK0 (zurückstellen — gegen E-222).
Rückverweise in E-222, E-223, E-224, E-247, E-250.
*Gegenprüfung 13.12. eingearbeitet:* Prüfmaßstab Messnorm, für Short gesperrt (nicht „nicht festgelegt“) · Ausstieg „nie als Regel“ ·
ATR-Stufe „auf der Hebel-Geometrie“ · Zuordnung als übertragene Lesart · Rückverweis E-224.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **22 c** (was ein Short-Eintrag tut, solange Short nicht ausführbar ist).

*(22 c entschieden: **E-252** — CS3, wie am 05.08.: mitschreiben, keine Mail, Anzeige nur auf Abruf.)*
*(22 d: **E-253** — Symmetrie entschieden; der Nullpunkt geht in die gemeinsame Frage; „negative Short-Drift“ gilt nur für die alte Tagesgeometrie (2.435-richtung) — auf der Hebel-Geometrie ist sie rechnerisch positiv (Spiegel von 2.597).)*
*(22 e/f entschieden: **E-255** (HS1), **E-256** (SH1, alles Muss) — Ziel „Signal“ und Einstufung sind getrennt geblieben.)*
*(Teil (b) entschieden: **E-262** (NF1) — auch Short braucht neben dem Tragen die Niveau-Freigabe brutto, in Positionsrichtung gerechnet.)*

# E-252 · N Zellen füllen, Frage 22 c: solange Short nicht ausführbar ist, wird ein Short-Eintrag mitgeschrieben, nicht gemailt, nur auf Abruf angezeigt — wie am 05.08. (CS3) (14.12.2026)

Nutzer 14.12.: *„CS3 wie am 05.08.“* · Anlass: Scheideweg-Voranalyse §27.22, 22 c (zweimal gegengeprüft).

**Entschieden — CS3 (von CS3, CS1, CS2, CS4, CS5, CS0):**
- Solange Short bei Bitpanda **nicht ausführbar** ist, wird ein Short-Eintrag, der trägt, **berechnet und mitgeschrieben** (im Hintergrund
  läuft alles), **nicht gemailt** und auf Statusseite/Dashboard **nur auf Abruf** angezeigt (Umschalter „alle“).
- Der Richtungsschalter behält die Bedeutung aus deinem Wort vom **05.08.** (Regelwerk-Entscheidungslog, Nur-Long-Umbau): *„NULL Einfluss
  auf die Funktionsweise im Hintergrund“* — SHORTs sollen lediglich nicht per E-Mail kommen und nicht in der GUI erscheinen (so im Log, dort ohne Anführungszeichen). Unter
  `nur_long` sind also nur **Versand und Standardanzeige** Long.
- Der monatliche **Bewährungsstand** (E-200 B) steht, sobald eine Bewährung läuft (siehe unten), als **Zusammenfassung** auf der Statusseite,
  nicht je Eintrag *(Lesart: das genügt E-200 B)*.
- **Keine neue Ausnahme** vom Ausgabeort (E-223) und von *jede Mail eine Handlung* (E-91).

**Folgerung und Lesart:**
- **Wann es greift:** erst, wenn eine Short-Regel nach dem Maßstab aus **22 d** trägt — frühestens in P3. **Heute** gibt es nichts
  auszugeben; der Betrieb ändert sich nicht.
- **Stellung `beide`:** dann kommen Short-Einträge als Signalmail (Teil von CS3, aus der Bedeutung vom 05.08.). *Folgerung, nicht entschieden:*
  dafür braucht es vorher H15 für Short (die Datenquelle verwirft Short heute, `importer/hebel_buch.py` → **22 e**) und einen Schutz für
  Short (die ATR-Stufe, 2.681, gibt es nur für Long).
- **Bewährung:** kann erst beginnen, wenn es ein **Erwartungsband aus der Messung** gibt (nach einem Befund mit dem Maßstab aus 22 d und dem
  Nachweis der ganzen Kette). Bewähren kann sich nur der **Messstand**; die zweite Größe aus E-249 (deine Hebel-Trades in EUR zum Schlusskurs)
  fehlt, solange Short nicht ausführbar ist. *Folgerung:* wird Short ausführbar, hat die Regel schon eine Strecke im Betrieb.
- **Wird Short ausführbar:** ein automatischer Hinweis ist nicht vorgesehen (CS5 nicht gewählt); ob und wann du den Schalter umstellst,
  bleibt deine Entscheidung.
- **Vorbehalt, offen benannt:** dein Wort vom 05.08. galt der **alten** Kette (stillgelegt, E-164), die vom 15. bis 22.08. 252 Short-Signale
  erzeugte (2.446-richtung) — in der Stellung `nur_long` ging keines hinaus (2.446-richtung, präzisiert 2.447-schalter). Damals umgesetzt
  als `_ist_email_relevante_richtung()` (`scheduler/background.py`) und Umschalter „handelbar / alle“ (`ui/hebel_view.py`). Der Schalter
  wird übernommen (E-222); seine zwei Wirkstellen (Versand, Anzeige) baut das neue System in **P3** neu.
- **Setzt den Schalter voraus:** CS3 wirkt nur mit `hebel_richtung_modus` (E-222); dessen **Stufe** Muss/Soll/Kann und ob es `nur_short`
  braucht, bleibt **22 f** bzw. Bau.
- **Nicht Teil dieser Entscheidung:** 22 d (Zielgröße, messnorm-Sperre) · 22 e (H15 für Short) · 22 f (Muss/Soll/Kann samt Schalter) ·
  ob ein Short-Eintrag als Sperre für Long taugt (eigene Messung in der Zeile Hebel Long, **K**) · Bitpanda Leverage (anderes Produkt, nicht
  vorgelegt).

Nicht gewählt: CS1 (standardmäßig angezeigt — änderte die Bedeutung von `nur_long`) · CS2 (Mail mit Vorbehalt — gegen *„nicht per E-Mail“*)
· CS4 (Fakt-Zusatz in Hebel-Long-Mails — für Long ungemessen, Regel 4) · CS5 (einmalige Mail beim Freischalten — Auslöser offen) · CS0
(erst entscheiden, wenn eine Short-Regel trägt — P3 baut ohne Vorgabe).
Rückverweise in E-200, E-222, E-223, E-251.
*Gegenprüfung 14.12. eingearbeitet:* Wort 05.08. nur im ersten Teil wörtlich · Mail unter `beide` als Teil von CS3, nur die
Voraussetzungen als Folgerung · Bewährungsstand „sobald eine Bewährung läuft“ · „in der Stellung `nur_long` ging keines hinaus“ ·
15.–22.08. · Schalter übernommen (E-222), Wirkstellen neu · CS0-Nachteil · Rückverweis in E-200.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **22 d** (Zielgröße und Prüfmaßstab Short).

*(Short bei Bitpanda: **E-254** — Bitpandas Werkzeug-Doku bestätigt *„short positions are not available yet“*.)*
*(22 d entschieden: **E-253** — PS1, Short wird mit demselben Maßstab gemessen wie Long, gespiegelt.)*
*(22 e entschieden: **E-255** — HS1, H15 auch für gehaltene Short-Positionen als Ziel festgelegt; die Reihenfolge vor `beide` bleibt Folgerung.)*
*(22 f entschieden: **E-256** — Richtungsschalter Muss (SH1); `nur_short` bleibt beim Bau.)*

# E-253 · N Zellen füllen, Frage 22 d: Short wird mit demselben Prüfmaßstab gemessen wie Hebel Long, gespiegelt (PS1) (14.12.2026)

Nutzer 14.12.: *„PS1 wie Long“* · Anlass: Scheideweg-Voranalyse §27.22, 22 d (zweimal gegengeprüft).

**Entschieden — PS1 (von PS1, PS2, PS3, PS0):**
- Eine Short-Regel wird mit **demselben Prüfmaßstab wie Hebel Long** gemessen — nach heutiger Entscheidungslage die **Messnorm** mit
  Messfenster je Regel (E-223, E-225, E-247) —, nur **gespiegelt**: Ziel **unter** dem Kurs, Stop **darüber**; Ereignis *−x % vor +x %*;
  Nullwelt in Short-Richtung.
- **Ändert sich der Maßstab für Long, folgt Short mit.** Keine Short-Sonderregel ohne gemessenen Grund in der Richtung.

**Folgerung und Lesart:**
- **Was „trägt“ heißt:** bis auf Weiteres für beide Richtungen *Vorsprung vor dem Zufall* (Bezug: Mittel der Nullwelten, nie unter null,
  `messnorm` `max(0, nullpunkt)`), **nicht** *im Plus vor Kosten*. Weder die Messnorm noch die Kriterien des Hebelneubaus (B1–B7)
  prüfen das **Niveau** (Schluss der Vorlage; den Bedarf belegt 2.597, Hebelarm Schritt 1 §5.3: *„Der Hebel braucht die NIVEAUfrage“*).
  Im Hebelneubau prüfte es die Simulation, nach Kosten (2.690 Kern, 2.703 REGEL0).
- **Drift Short:** auf der alten Tagesgeometrie negativ (2.435-richtung), auf der Hebel-Geometrie rechnerisch positiv (Spiegel von 2.597);
  ein Fensterbefund, §5.4 warnt vor Regimewette und Überlebensverzerrung.
- **Gemeinsame Frage für Hebel Long und Short — vorgemerkt, nicht entschieden** (Vorschlag aus 22 d, nach 22 f): **(a)** Messnorm oder
  Kriterien des Hebelneubaus (B1–B7; die Messnorm vergleicht Fünftel im Querschnitt, beim Hebel in Spannung zu Regel 3); **(b)**
  Niveau-Freigabe **brutto** über null (Kosten bleiben nachgelagert, Regel 2). Berührt E-247 und REGEL0 (**R**).
- **Die Sperre** (`messnorm.Lage` lehnt `richtung='short'` ab) fällt **frühestens in P3** (E-216), vor der ersten Short-Messung, mit
  Selbsttest auf der Short-Nullwelt. *Bauhinweis:* sie greift heute in den Werkzeugen des Hebelneubaus
  nicht (Kern-Short lief am 30.09. über `messe_losfahren.py`); wie sie dort ankommt, folgt aus der Antwort auf (a).
- **Was nicht im Maßstab steckt:** Finanzierungskosten (nachgelagert, Regel 2) und Liquidationsrisiko — dafür braucht Short eine eigene
  ATR-Stufe (die heutige, 2.681, gibt es nur für Long; Stufe → 22 f, sonst Bau). Ob gemessene Beiträge für Short gelten, ist nicht
  zu unterstellen (2.287; am 19.09. in `soll_ist.py` als offen notiert).
- **Die Bedingungen bleiben:** E-156, E-170 F-C (Kern-Short nur mit Änderung von E-156), **K**, Regel 3. Kein Wert wird festgelegt (kein
  `x`, kein Stop) — das tut der Messplan jeder Regel vorab.
- **Nachtrag 14.12., Klarstellung auf deine Rückfrage** (nach der Gegenprüfung; *„meinst du short soll invertiert zu long funktionieren
  oder war das anders gemeind? Es gab bereits die erkenntniss … dass die strategien nicht einfach umgekehrt gesehen werden können.“*):
  **gespiegelt ist nur der Prüfmaßstab** — wie gemessen und geurteilt wird (Ziel unter dem Kurs, Stop darüber, Nullwelt in Short-Richtung,
  dieselben Hürden). **Nicht** gespiegelt werden Regeln, Beiträge, Schwellen oder Werte: eine Short-Regel wird **eigens gefunden und eigens
  gemessen**; keine Long-Regel gilt umgedreht als Short-Regel; Symmetrie (etwa dasselbe `x` in *−x % vor +x %*) höchstens als vorab
  begründete Annahme, wie bei K1. Die Klarstellung ändert PS1 nicht. **Belege, dass Umdrehen nicht trägt:** 2.435-richtung — *„LONG UND
  SHORT VERHALTEN SICH VERSCHIEDEN“* (bei Long ein klares Stop-Maximum, bei Short trennt keine Weite) · 2.696 — der umgedrehte Long-Kern
  (dasselbe Modell, sogar die gespiegelte Long-Schwelle s = 0,035 als Annahme K1, obwohl die Voranalyse vorab riet, sie **nicht** zu
  übernehmen) hat die Bestätigung **nicht bestanden** (Tagesblock 0/4) — mit echter, aber schwacher Richtung (Nullwelt und Spiegel 4/4) ·
  2.594 — ein Merkmal wirkt je Richtung verschieden (`vola`: Lift 3,32 für große Anstiege, 1,68 für große Fälle). *Analogie, kein
  Short-Beleg:* `funding` und `oi_aenderung` wirkten für die Akkumulation umgekehrt wie für den Einstieg (2.287) — daher *„NICHT zu
  unterstellen“* (`soll_ist.py`, 19.09.); für die Haltefrage lief dagegen keiner umgekehrt (2.473). *Annahme, nicht gemessen:*
  *„Kryptomärkte fallen aber anders (schneller, mit Liquidationskaskaden)“* (Voranalyse Kern-Short, Erwartung).
- **Nicht Teil dieser Entscheidung:** der **Nullpunkt** (Teilfrage aus Teil B) — geht in die gemeinsame Frage, 22 d entschied nur die
  Symmetrie (die Vorlage sagt das offen) · die gemeinsame Frage (a)/(b) · 22 e (H15 für Short) · 22 f (Muss/Soll/Kann samt Schalter).

Nicht gewählt: PS2 (Sonderweg nur für Short: Niveau-Freigabe oder B1–B7 — beide Gründe gelten für den Hebel allgemein) · PS3 (eigener
Short-Maßstab in P3 — verschiebt die Frage, eigener Selbsttest nötig, nicht vergleichbar) · PS0 (nicht messen, bis Bitpanda Short anbietet —
E-251/E-252 liefen ins Leere, die Grundlage für Verkaufsfall 4, 2.470, bliebe offen).
Rückverweise in E-222, E-223, E-225, E-247, E-250, E-251, E-252.
*Gegenprüfung 14.12. eingearbeitet:* Rückverweise in E-250/E-251/E-252 · Nullpunkt offen als verschoben · Short-Drift je Geometrie ·
Niveau-Aussage als Schluss der Vorlage, Simulation nach Kosten · „nicht zu unterstellen“ statt neuer Zusage · „Code-Änderung mit deinem
Ja“ gestrichen · Rückverweis E-247 mit gemeinsamer Frage · Nachteile PS3/PS0 vollständig.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **22 e** (H15 für Short).

*(22 f entschieden: **E-256** — ATR-Stufe für Short ist Muss; die gemeinsame Frage Hebel Long + Short ist damit fällig.)*
*(Gemeinsame Frage (a) entschieden: **E-257** (MA6b). **Berichtigung:** „die Messnorm vergleicht Fünftel im Querschnitt“ beschreibt nur ihren Rechenweg; für Hebel-Regeln gilt die Messnorm in der Zeit. „Nie unter null (`max(0, nullpunkt)`)“ gilt für Hebel-Regeln nicht mehr — Bezug ist der Nullpunkt ohne Untergrenze 0. Die Spannung zu Regel 3 betrifft nur Querschnitts-Fünftel (K). Ort der Short-Sperre im zeitlichen Rechenweg: Bau P3, offen. Offen: (a2) Ausgangsbasis, (b) Niveau.)*
*(Die Bau-Prüfung des Datenbeginns nach **E-258** gilt für Short-Regeln ebenso.)*
*(Größe neben dem Urteil: **E-259** (ZA1) — MFE/MAE in ATR samt Nullwelt als Pflichtauskunft, für Short in Positionsrichtung gespiegelt (Lesart).)*
*(Hebel-Liste: **E-260** (HL5) — für Short offen: Ziehungsmenge der Zufallslisten (der Endpunkt liefert nur Long) und ob derselbe Schalter je Asset auch für Short gilt.)*
*(Gleiche Stunde: **E-261** (SZ1) — „Stop zuerst“ mit d je Arm und Grenzen; für Short in Positionsrichtung gespiegelt (`ausgaenge` mit `runter`).)*
*(Niveau-Freigabe: **E-262** (NF1) — auch für Short, Ergebnis je Handel in Positionsrichtung.)*


# E-254 · Zwischenschritt: der Bitpanda-MCP-Server („Plugin für Claude“) bringt dem System keinen Nutzen; Nebenfund nach 22 e (BM1) (14.12.2026)

Nutzer 14.12.: *„… prüfe ob das Plugin für Claude einen Nutzen für uns bringen kann und dann ordnen wir dies ein für unser System.“* → *„denke das Plugin
bringt keinen nutzen für uns“* → *„bm1 festhalten“* · Anlass: Scheideweg-Voranalyse §27.23 (gegengeprüft).

**Entschieden — BM1 (von BM1, BM2, BM3):**
- **Kein Einbau, kein Connector.** Der öffentliche Bitpanda-MCP-Server (`mcp.public.bitpanda.com`) ist im Kern eine Hülle um dieselbe
  REST-Schnittstelle, die das System schon direkt nutzt (E-207); er liefert keine Kursverläufe, **kann aber handeln** (`accept_quote`,
  Staking, `set_trading_limit` — *„Limits can't be changed after they're set“*). Der Fusion-MCP ist ein anderes Produkt; die Fusion-REST lesen wir schon (`api/bitpanda_fusion.py`).
- **Der Nebenfund geht nach 22 e:** `/v1/margin/leverage-multipliers` (je Asset, die **dir** verfügbaren Hebel; heute nur LONG) als
  möglicher Melder, wenn Bitpanda Short freischaltet (zu `direction`: *„SHORT is not offered on Bitpanda yet“*), und für einen Abgleich der
  Hebel-Liste (2.700) gegen Bitpanda — *Folgerung, ungeprüft*; offen, ob er dann SHORT liefert. Bau frühestens in P3. ⚠️ Ein Melder bei
  Freischaltung steht nahe an CS5, das E-252 nicht gewählt hat — in 22 e nur als Statusseite/Log, keine Mail.
- **Fakt übernommen:** Bitpandas Werkzeug-Doku: *„Bitpanda supports long margin positions only; short positions are not available yet.“*

Nicht gewählt: BM2 (Connector nur lesend in unseren Sitzungen — Konto- und Bestandsdaten gingen in die Unterhaltung, Schreibrechte bei
OAuth ungeklärt) · BM3 (MCP im Betrieb — keine Daten über REST hinaus, LLM-Rollen laufen nicht über Claude, handlungsfähiger Zugang
widerspricht *Handlung beim Nutzer*).
Rückverweise in E-207, E-252.
*Gegenprüfung 14.12. eingearbeitet:* „im Kern“ · Limits-Zitat statt „Tageslimits“ · Nutzerzitat vollständig · `direction`-Zitat ·
Abgleich Hebel-Liste · Abgrenzung zu CS5.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **22 e** (H15 für Short).

*(22 e entschieden: **E-255** — der Nebenfund steht dort als Bauhinweis (b), nur Statusseite/Log.)*
*(Der Nebenfund wird in **E-260** (HL5) zur Ziehungsmenge der Zufallslisten — „mit Hebel handelbar“; bis dahin die heute gehandelten gepoolten Werte.)*

# E-255 · N Zellen füllen, Frage 22 e: die H15-Ausnahme (eigene Mail) gilt auch für eine gehaltene Short-Position (HS1) (14.12.2026)

Nutzer 14.12.: *„HS1 ja, auch Short“* · Anlass: Scheideweg-Voranalyse §27.22, 22 e (zweimal gegengeprüft).

**Entschieden — HS1 (von HS1, HS2, HS0):**
- Die Ausnahme aus **E-248** — H15 als **eigene Mail** bei Liquidationsnähe, Stufe **Information**, kein Signal — gilt für **jede gehaltene
  Hebelposition, auch Short**. Grund wie in E-248: Handlung an einem gehaltenen, gehebelten Bestand gegen einen **nicht umkehrbaren**
  Verlust; der hängt nicht an der Richtung. Bei Short droht die Zwangsschließung, wenn der Kurs **steigt**.
- **Damit es greift**, wird der Weg der Positionen (`importer/hebel_buch.py`) so umgebaut, dass er Short-Positionen bildet (heute: Short-
  Vorgänge liegen in der Tabelle `hebel_buch_vorgang`, sofern über das Wallet `margin-trading` gebucht — das ist für Short unbelegt —, werden
  beim Bilden der Positionen mit einer Log-Warnung übergangen, Richtung fest `LONG`; auch der alte Rückweg `importer/bitpanda_margin_positions.py`
  kennt nur LONG). **Bau in P3**; bietet Bitpanda Short schon vorher an, **mit eigener Vorlage**.

**Folgerung und Lesart:**
- **Keine weitere Ausnahme** vom Ausgabeort (E-223) *(Lesart)*: es ist dieselbe Ausnahme, auf die zweite Richtung erstreckt. Die Spannung zu
  E-91 bleibt wie in E-248 benannt.
- **Heute** gibt es keine Short-Position (Bitpanda: *„short positions are not available yet“*, E-254); der Betrieb ändert sich nicht.
- **Ehrlicher Vorbehalt:** bis zum Umbau ist der Schutz nur auf dem Papier. Was heute geschähe: der Wallet-Abgleich (P11,
  `agent/hebel_wallet_abgleich.py`) würde **wahrscheinlich** die Mail *„Hebelposition passt nicht zu Bitpanda“* schicken — mit der Art
  *Wallet ohne Position* und dem Satz, H15 sei nicht verlässlich, aber mit Teilschließung als häufigster Ursache, also nur teilweise
  zutreffend. Nicht nachgewiesen; es hängt an den Wallet-Namen, die Bitpanda für Short verwenden wird. *Möglich, unbelegt:* Fehlanschlag
  des Kredit-Abgleichs (summiert Kredit-Wallets ohne Umrechnung, `agent/hebel_wallet_abgleich.py`) und eine falsch umgerechnete
  Long-Position bei Long **und** Short auf demselben Asset (Wallet-Summe je Asset, Umrechnung in `agent/hebelfuehrung.py` `_nach_wallet`) —
  beides beim Umbau mitzuprüfen. *Gut daran:* soweit Short-Vorgänge gespeichert werden, gehen sie nicht verloren — ein Umbau kann sie
  nachträglich durchrechnen.
- **Zu E-252:** H15 für Short ist jetzt als Ziel festgelegt; dass es vor `beide` stehen muss, bleibt *Folgerung* aus E-252. Die zweite (Schutz am Einstieg, ATR-Stufe nur für Long) bleibt offen (22 f bzw. Bau).
- **Berichtigt E-248:** dort stand *„technisch führt H15 Short schon“* — das gilt nur für den **Rechenteil** (`agent/hebelfuehrung.py`)
  und den Lauf ohne Richtungsfilter; eine Short-Position käme heute gar nicht bei H15 an.

**Bauhinweis für P3 (keine Entscheidung):** damit eine Short-Position nie **unbemerkt** läuft — (c) die vorhandene Log-Warnung
*„SHORT-Vorgang … nicht im Buch“* auf die Statusseite bzw. in die Abgleich-Mail (schlägt bei einer **tatsächlich gehaltenen** Short-Position
an; der genaueste) · (a) Zusatz in der Abgleich-Mail *„kann eine Short-Position sein — H15 führt sie noch nicht“* · (b)
`/v1/margin/leverage-multipliers` (E-254) als Hinweis auf eine Freischaltung — nahe an CS5 (in E-252 nicht gewählt), daher allenfalls
Statusseite oder Log, keine Mail.

**Nicht Teil dieser Entscheidung:** Liquidationsschutz **am Einstieg** (ATR-Stufe für Short, Teil der Einstiegsregel, E-225/E-249) → 22 f
bzw. Bau · die 72-h-Erinnerung (zu **R**, E-248) · Muss/Soll/Kann (22 f) · Bitpanda Leverage (anderes Produkt).

Nicht gewählt: HS2 (nur Statusseite — derselbe nicht umkehrbare Verlust ungleich behandelt, gegen den Grund von E-248; auch die Statusseite
braucht den Umbau) · HS0 (erst entscheiden, wenn Bitpanda Short anbietet — am ersten Tag offen, ob und wie gewarnt wird).
Rückverweise in E-88, E-222, E-223, E-248, E-252, E-254.
*Gegenprüfung 14.12. eingearbeitet:* Short-Vorgänge nur gespeichert, sofern über `margin-trading` gebucht · Reihenfolge vor `beide` bleibt
Folgerung · „keine weitere Ausnahme“ als Lesart · Fundstellen der Folgefehler · „gehen nicht verloren“ aus der Vorlage · Rückverweise
E-88, E-222, E-223.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **22 f** (Muss/Soll/Kann der Zeile Hebel Short samt Richtungsschalter).

*(22 f entschieden: **E-256** — Positionen und H15 für Short sind Muss (SH1), wie hier entschieden; ebenso die ATR-Stufe für Short.)*

# E-256 · N Zellen füllen, Frage 22 f: Zeile Hebel Short — alles Muss, samt Richtungsschalter; `nur_short` beim Bau (SH1) (14.12.2026)

Nutzer 14.12.: *„SH1 alles Muss“* · Anlass: Scheideweg-Voranalyse §27.22, 22 f (zweimal gegengeprüft).

**Entschieden — SH1 (von SH1, SH2, SH5, SH4, SH3, SH0):**
- **Muss** — P3 sieht es von Anfang an vor (E-223), je Eintrag mit dem Zielbild-Teil der Vorlage:
  - **Plätze mit Richtung:** Regelwahl, Einstieg, Führung, Ausstieg führen Short-Regeln — dieselben Plätze wie E-249, die Richtung als
    Angabe (A, B) · **Meiden** für Short (B über E-224).
  - **Bausteine:** **Mitschreiben und Anzeige auf Abruf** (C, E-252) · **Richtungsschalter** `hebel_richtung_modus` (`beide` · `nur_long`),
    wirkt auf Versand und Standardanzeige, nicht auf das Rechnen (A, C; übernommen nach E-222, Wirkstellen in P3 neu) · **Erfolgsmessung und
    Bewährung** je Short-Regel samt Bewährungsstand auf der Statusseite (D; deine Hebel-Trades in EUR fehlen, solange Short nicht
    ausführbar ist) · **ATR-Stufe für Short**, Liquidation über dem Kurs, Teil jeder
    Short-Einstiegsregel (F) · **Positionen aus Bitpanda und H15 für Short** (E, wie E-255: Bau in P3) · **Ausführbarkeit Short** —
    Kursabgleich, Hebelangebot als Daten oder Hinweis (G) · **Positionsgröße, Hebel-Schalter je Asset, Kern-Absicherung** für Short (G,
    *Lesart*; ob der Hebel-Schalter je Richtung getrennt sein muss: Bau).
- **Soll, Kann:** leer.
- **Nicht eingestuft (mit Ort):** Stellung `nur_short` → Bau (E-222, *Folgerung*; *„getrennt schaltbar“* spricht eher für das Zielbild — auf
  Wunsch eigene kurze Frage) · welche Short-Regeln die Plätze füllen → **K** bzw. Rückstand · Mitschreiben der Liquidationen (W-XVI K4) → wie
  MH5 (in E-249 nicht gewählt): kein Zielbild-Wort; E-195 · Erinnerungen und Korrekturmail → **R** · Regelwahl aus der langsamen Lage → **F** · Melder vor dem Umbau → Bau
  (E-255) · gemeinsame Frage Hebel Long + Short (Messnorm oder B1–B7, Niveau-Freigabe brutto) → vorgemerkt (E-253).

**Folgerung und Lesart:**
- **Maßstab:** jeder Eintrag aus einem Teil des Zielbilds (A)–(G) der Vorlage — nicht „wie Long“; E-251 setzt nur das Ziel. (B) und (G) sind
  *Lesarten* (deine Worte galten richtungsneutral bzw. REGEL0-Bausteinen).
- **Ausführbarkeit ist eigene Angabe, kein Grund für Soll** (E-223; wie in 22 b gegen ZK4, E-251). Darum bleibt der Positionsteil Muss,
  obwohl Bitpanda Short nicht anbietet.
- **Muss heißt vorsehen** (E-245, E-249). P3 prüft den Rahmen getrennt vom Inhalt heute (E-223). **Ehrlicher Preis:** Positionsweg und
  Ausführbarkeit für Short lassen sich erst mit Bitpandas Start im Betrieb prüfen (*Labor-only ist Fail*); bis eine Short-Regel trägt, sind
  die Plätze Rahmen ohne Inhalt; die ATR-Werte für Short sind ungemessen.
- **Machbarkeit:** für Short gibt es keine REGEL0-Form; übernommen werden der Rechenteil von H15 und der Schalter, alles andere ist für
  Short neu (Positionsweg, Messstand, `hebel_anker`). Die Mess-Sperre fällt frühestens in P3 (E-253).

Nicht gewählt: SH2 (Positionsteil und Ausführbarkeit Soll — änderte E-255, vermischte Einstufung und Ausführbarkeit) · SH5 (nur
Ausführbarkeit Soll — dieselbe Vermischung) · SH4 (Meiden Soll — Ziel in ZK1 bestätigt) · SH3 (nur Schalter Muss — E-189 aufgehoben, änderte E-255, CS3
ohne Strecke) · SH0 (zurückstellen — CS3 ist gerade für „nicht ausführbar“ entschieden, P3 ohne Vorgabe).
Rückverweise in E-222, E-223, E-224, E-225, E-249, E-250, E-251, E-252, E-253, E-255.
*Gegenprüfung 14.12. eingearbeitet:* Rückverweise E-224, E-225, E-250, E-251, E-253; E-222-Zeile an die richtige Stelle · Zusätze der
Vorlage (Hebel-Schalter je Richtung, Hebel-Trades in EUR, Nachteile SH3/SH0) · W-XVI-Formulierung · G18 „Short ✔“.
**Kein Code geändert. Betrieb unverändert.** Damit sind die **Fragen des Füllens der Zeile Hebel Short** (22 a–22 f: E-250 bis E-253, E-255,
E-256) entschieden. **Offen bleiben** die vorgemerkte gemeinsame Frage Hebel Long + Short (E-253), R, K, F, die Zeile Spot Alt, Frage 10
Spot Kern samt §27.20 Teil B und der Ort der fertigen Liste.
*(Erfolgsmessung Short: **E-262** (NF1) — Niveau-Freigabe brutto wie bei Long, in Positionsrichtung.)*
*(**E-263**: die offenen Punkte nach der Zeile Hebel Short kommen gebündelt.)*


# E-257 · Gemeinsame Frage Hebel Long + Short, Teil (a): Messnorm-Regeln mit Nullwelt in der Zeit, dazu eine Formenprobe im Selbsttest und die Maßstäbe als Register (MA6b) (14.12.2026)

Nutzer 14.12.: *„MA6b“* · Anlass: Scheideweg-Voranalyse §27.24 Runde 1 und Runde 2 (je zweimal gegengeprüft). Vorausgegangen die Rückfrage
zu Runde 1: *„ok M1 erscheint aus der Auswahl als besster weg - was mir hier fehlt wäre eine Alternative da wir aktuell davon ausgehen dass
die Messnorm und die Ausgangsbasis der korrekte Ansatz ist - aber was wenn wir andere Ansätze dadurch nicht prüfen bzw. ausgeschlossen
werden? Was sagst du als experte ?“*

**Entschieden — MA6b (von MA1, MA5, MA5b, MA2, MA3, MA4, MA0 aus Runde 1 und MA6, MA6a, MA6b, MA6c aus Runde 2), nach der Vorlage, gekürzt:**
- **Grundlage MA1:** eine Hebel-Regel (Long und Short, Kern und gepoolt) „trägt“ nach den **Regeln der Messnorm** — Band über Blöcke
  `max(15 T, 3 × H)` mit Prüfung der Abhängigkeit · unter 20 Blöcken KEIN BEFUND · Trennschärfe durch Pflanzung · Urteilsstufen · Zielgröße
  je Lage · Kosten 0 · Spiegelprobe auf dem Ereignis (2.603, statt B7) · Geltungsbereich im Urteilssatz (E-141) · die übrigen Regeln aus §27.24
  „die Regeln“ —, mit einer **Nullwelt in der Zeit**: dieselbe Regel zu zufälligen Zeitpunkten derselben Assets, mit erhaltener Ballung;
  eigener Selbsttest vor dem ersten Blick, auch für den Bezug — statt der gemischten Ränge des Querschnitts-Rechenwegs; den
  Querschnitts-Rechenweg gibt es weiter für Beiträge im Querschnitt.
  - **Bezug:** der **Nullpunkt selbst** (Mittel der Nullwelt); die Untergrenze 0 aus dem Querschnitt (`max(0, nullpunkt)`) wird nicht
    übernommen — in der Zeit ist der Nullpunkt bei einer Größe in R die Drift (bei `barriere` die Grundquote, dort stellt sich die Frage
    nicht), und `max(0, Drift)` wäre für Long still eine Niveau-Freigabe, für Short nicht — eine Schieflage gegen E-253. Ob ein Niveau
    verlangt wird, entscheidet (b).
  - **Ablauf Pflicht:** Wahl auf einem Fenster, **einmal ungesehen bestätigt**; **Urteil auf unverzerrt**, bestand nur Auskunft.
  - **Pflichtauskunft, keine Hürde:** Jahre und Halbjahre, je Asset, mit/ohne Black Swan, je Handel und je Tag. Keine eigene, weichere Stufe.
- **Formenprobe im Selbsttest:** der Selbsttest von MA1 pflanzt außer der gleichmäßigen Wirkung die Formen, die **still** durchfallen können —
  (1) Größe jenseits des Ziels und andere Ziel/Stop-Geometrie, (2) Wirkung nur in einem Regime, (3) Kombination —, **zweiseitig**: Fundquote je
  Form und Größe **und** Fehlalarm in Nullwelten, die die Struktur der Form tragen, aber anders gebaut sind als die eigene Nullwelt der Anlage.
  - **Prüfstand:** echte Daten **vor dem 01.12.**, Zusammenhang zerstört durch gemeinsame, gepaarte Kalenderverschiebung (Mindestabstand größer
    als Messfenster plus Block, Pflichtablauf Schritt 12); eigener Generator, unabhängig von `messnorm`, wahre Größe nachgemessen; Ballung als vorab festgelegtes Band von
    Mustern (REGEL0-Muster vor dem 01.12. und Extremfälle); künstliche Welten nur, wo eine Form es verlangt, mit Treueprobe — scheitert sie: abbrechen, nicht nachkalibrieren, die Form bleibt
    *ungeprüft*; scheitert ein Lauf an einem Parameterfehler: korrigieren, wiederholen, berichten.
  - **Vorab festgelegt:** Einheit der Zielgröße (bei `barriere` Δ-Trefferquote, Renditen umgerechnet); gepflanzt als Kurve; **blind** = Fundquote
    unter 80 % bei der fachlich relevanten Größe; Fehlalarm-Soll aus der Stufung, mindestens 1.000 Ziehungen.
  - **Für den Nutzer:** jede Hebel-Messung sagt, welche Formen sie sehen kann; zeigt die Probe eine Blindstelle, kommt eine Vorlage.
- **Maßstäbe als Register:** erzeugt aus `bestand.py`, geprüft von `pruefe_pakete.py`; Stand durch Inventur. Je Regel **ein** urteilender
  Maßstab; der Regeltyp wird verblindet bestimmt (Kennungen, relative Zeit — E-200 A), vor jedem Blick committet; die Liste steht vor der
  ersten Hebel-Messung; ein neuer Maßstab gilt nie rückwirkend; abschließend bis zu einer Änderung per Vorlage und Nutzer-Ja. B1–B7 stehen
  nur für die Gültigkeit alter Befunde darin, nicht als urteilender Maßstab für neue Regeln.
- **Verworfenes:** zeigt die Probe eine Form als still blind, bekommt ein früheres „trägt nicht“ einen **Vermerk zum Geltungsbereich**
  (*„schließt Form X bis Größe Y nicht ein“*, Muster E-200) — nur bei gleichem Rechenweg, gleicher Zielgröße, gleichem Messfenster; heute betrifft das
  wenige Hebel-Urteile (L-2, Messplan R). Kein Widerruf (R-R11). Neu gemessen wird nur mit eigenem Nutzer-Ja (Öffnung von E-156 wie E-179), nach Reproduktion, auf Daten vor dem
  01.12. verblindet; auf der Prüfzeit nur der eine Bestätigungstest (E-200, Holm).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **E-223, E-247, E-253 bleiben in der Sache:** Prüfmaßstab ist die Messnorm; E-257 legt ihre **Gestalt** für Hebel-Regeln fest.
  **Ausgenommen** die Bezug-Aussage in E-253 (*„nie unter null, `messnorm` `max(0, nullpunkt)`“*): für Hebel-Regeln gilt der Nullpunkt ohne
  Untergrenze 0 — damit ist die in E-253 offene Nullpunkt-Frage beantwortet. Die Beschreibung „Vergleich nach Fünfteln im Querschnitt“
  (Vorlage 22 d; in E-253: *„die Messnorm vergleicht Fünftel im Querschnitt“*) war zu eng — sie beschreibt den Rechenweg, nicht die Norm.
  Die Klasse Kern wird damit **rechenbar** (Blockzahl reicht; Auflösung grob, ≈ 0,6–1,0 Pp) — darauf stützt sich E-247.
- **MA5b ist nicht beschlossen** (Notbremse je Teilzeitraum; sie war kombinierbar, das Ja nennt nur MA6b). Damit gilt der ehrliche Preis aus
  MA1: **kein Regime-Schutz**, nur die Auskunft; die Antwort darauf liegt bei **F** (offen; das Regime war bisher nicht vorab erkennbar, 2.599)
  und bei (b) samt Simulation mit Verlustserie.
- **Aufwand:** mindestens 1.000 Ziehungen je Form × Größe × Klasse × Richtung — Tage an Rechenzeit, nur nach einer Vorprüfung; nie
  vollständig, nicht gepflanzte Formen bleiben ungeprüft; Reihenfolge in P3: zeitlicher Rechenweg → Selbsttest mit Formenprobe → erste
  Hebel-Messung. Ein zusätzliches Arbeitspaket vor der ersten Hebel-Messung (Frist und Kriterien von P3, E-206). Offen im Bau: wie eine Regel in der Zeit ihre
  Blöcke zählt (`messnorm` zählt nur Tage mit Werten) und der Ort der Short-Sperre (E-253).
- **Belegt still blind** ist bisher die Kombination als Kurvenmodell (2.677); die Probe macht daraus eine Karte über mehrere Formen. Der
  Grundgedanke steht schon im Hebel-Pflichtablauf (Fassung 28.09., Schritte 12, 16, 17, 25) — neu sind die Karte über mehrere Formen und das
  Register.
- **Nicht in der Probe** (keine stille Blindstelle der Messform): seltene Ereignisse (offen KEIN BEFUND; gepoolt ggf. messbar, E-178 —
  seltene Regeln wie Meiden oder Termine können so oft nicht „Signal“ werden; eine Ereignis-Stufe wie E-242 wäre eine eigene Frage) ·
  nicht-mechanische Ansätze (Signal erst als vorab feste Regel; ob die Marktlage Regeln wählt, ist **F**) · kleinere Position bei schwächerem
  Beleg (wäre eine Änderung der Stufen E-223; Positionswert ist anpassbarer Startwert, E-44/E-249).
- **Berührt R:** zeigt die Probe, dass eine REGEL0-große Wirkung auf dem Kern nicht sichtbar ist, berührt das auch **R** (REGEL0 heute).
- **Heute ändert sich nichts:** keine Messung in P2 (E-216), kein Code, Betrieb unverändert. Bau und Messung in P3.

**Nicht Teil dieser Entscheidung:** **(a2) Ausgangsbasis** (Vorschlag MA7 Basis-Gegenprobe, nur Auskunft — folgt als nächste Vorlage) ·
**(b)** Niveau-Freigabe brutto · R · K (welche Regeln; ob ein Querschnitts-Fünftel beim Hebel als Sperre zulässig ist) · F · Werte.

Nicht gewählt: MA1 ohne Probe (die stille Blindheit bliebe ungemessen, belegt 2.677) · MA6 (breite Probe — Tage zusätzlich für Formen, die die
Norm offen meldet) · MA6a (Probe ohne Register — Maßstäbe weiter verstreut) · MA6c (Register ohne Probe — die Frage bliebe unbeantwortet) ·
MA5 (Punktwert je Jahr, entscheidet im Rauschen) · MA5b (Notbremse — nicht beschlossen; Schutz schwach, Halbjahre ≈ 12 Blöcke) · MA2 (B1–B7 — kein Mindestumfang, keine Trennschärfe; ließen
REGEL0 bestehen, E-139) · MA3 (doppelte Hürde) · MA4 (Maßstab je Regel — Beliebigkeit) · MA0 (nur Querschnitt — Kern nicht messbar).
Rückverweise in E-156, E-170, E-179, E-200, E-206, E-223, E-225, E-242, E-243, E-247, E-253.
*Gegenprüfung 14.12. eingearbeitet:* „Kein Querschnitts-Fünftel“ gestrichen (Frage bleibt bei K) · Bezug-Aussage von E-253 ausdrücklich ersetzt ·
„nach der Vorlage, gekürzt“ samt Spiegelprobe und Geltungsbereich · Zusatz Drift/Grundquote · Zusage „jede Messung sagt, welche Formen sie
sieht“, Aufwand, Blockzählung, Short-Sperre, seltene Regeln, Kern rechenbar, Umfang der Vermerke · „Berührt R“ abgeschwächt · Zitatquelle
22 d · Rückverweise E-170, E-179, E-206 ergänzt, E-156/E-200 präzisiert.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **(a2) Ausgangsbasis**, danach **(b)**.
*(Teil (a2) entschieden: **E-258** (MB6) — Datenbeginn durch Bauregel, Deckungsprüfung und Invarianzprobe; Setzungen S1–S7 als eigener Abschnitt ins Register; Berichtigung B1: hängt die Ankermenge der Nullwelt in der Zeit am Datenbeginn, verschiebt sich der Nullpunkt bei gleichen Signalen — Abhilfe O1 (Ausgestaltung, Vorschlag); Reihenfolge vor der Formenprobe ebenso Vorschlag (O12).)*
*(Teil (a3) 26 a entschieden: **E-259** (ZA1) — MFE/MAE in ATR samt Nullwelt, Zeit bis MFE, Prozent nur Regel, als Pflichtauskunft neben den bestehenden; kein Band, kein zweiter Urteiler; Hinweis auf Form 1, kein Ersatz.)*
*(Teil (a3) 26 b entschieden: **E-260** (HL5) — Auswertung auf der NB-Liste mit Zufallslisten als weitere Auskunft neben dem Urteil; kein zweiter Urteiler.)*
*(Teil (a3) 26 c entschieden: **E-261** (SZ1) — „Stop zuerst“ urteilt; d je Arm und Grenzen [V − d_N, V + d_R] daneben; ein Kippen gibt einen Vermerk und eine Vorlage, kein zweiter Urteiler; das Band wird dafür zweimal mit den Ausgängen je Handel ausgewertet.)*
*(Teil (b) entschieden: **E-262** (NF1) — Niveau-Freigabe brutto als Punktwert: Ergebnis je Handel in ATR ohne Hebel im Schnitt über null; im Maßstab-Register als Freigabe, nicht als zweiter Urteiler; der Nullpunkt bleibt ohne Untergrenze.)*
*(**E-264**: die Reihenfolge in P3 bleibt; ZL1 bestimmt nur, welche Kandidaten danach zuerst gemessen werden. Absicherung gegen „hielt nicht“ nur teilweise — §27.29.)*
*(**E-265** (16.12.): erster, ergebnisfreier Teil der Vorprüfung festgelegt — Machbarkeitszeile mit zwei Stopps (< 20 Blöcke; grobe Auflösung ≥ 2 × relevante Größe); E-174 bleibt; der Selbsttest bleibt das Maß.)*
*(Nachtrag 16.12.: „nie rückwirkend“ und „keine weichere Stufe“ für Spot Alt sinngemäß angewendet — **E-267**.)*
*(Nachtrag 16.12.: Spot-Alt-Teil des Maßstab-Registers — fester Maßstab je Typ kurz / lang-welches / lang-wann / selten — **E-268**.)*
*(Nachtrag 16.12.: Ereignis-Stufe für den Hebel — „Signal (Ereignis)“ nach dem Muster E-242, Vorgabe V37 — **E-277**.)*


*(**E-283** (16.12.): F gibt **keinen** Regime-Schutz im Urteil, MA5b bleibt nicht beschlossen; eine Notbremse je Regime wäre eine eigene Vorlage (Änderung E-257). Kryptophase nur Auskunft im Messbericht, das Register bleibt.)*

# E-258 · Gemeinsame Frage Hebel Long + Short, Teil (a2): der Datenbeginn wird durch Bauregel, Deckungsprüfung und Invarianzprobe abgesichert (MB6) (15.12.2026)

Nutzer 15.12.: *„ja MB6 - mit erneuter Prüfung ob dies die beste Wahl ist oder optimiert werden kann .“* · Anlass: Scheideweg-Voranalyse
§27.25 (zweimal gegengeprüft); die verlangte erneute Prüfung lief danach unabhängig (Ergebnis unten).

**Entschieden — MB6 (von MB6, MB7, MB8, MB9, MB1, MB5, MB1h, MB3, MB4, MB0), nach der Vorlage, gekürzt:**
- **Bauregel:** jede Hebel-Regel nennt im Messplan ihren **Rückblick L** (endlich). Reife und Alter zählen ab dem **echten
  Handelsbeginn** (erster Monat bei Binance; wo die Daten das nicht hergeben, ab einem festen Kalenderdatum), nie ab der ersten Zeile
  einer Datei. Größen mit unbegrenzter Erinnerung (EMA, RSI nach Wilder) bekommen ein festes
  Einschwingfenster.
- **Deckungsprüfung:** für jedes Symbol muss die Reihe mindestens L vor dem Wahlbeginn anfangen — sonst wird nachgeladen (Download, Nutzer-Ja)
  oder der Zeitraum ausdrücklich ausgenommen und genannt. Am Notebook muss der Betrieb L je Symbol decken.
- **Invarianzprobe vor der Messung:** die Regel läuft mit dem Datenbeginn **wie in Messbasis und Betrieb** und mit dem **echten
  Handelsbeginn** — gleiche Symbole, gleiche Fenster; verlangt sind **bitgleiche Signale** in Wahl- und Urteilsfenster. Ausgegeben werden nur
  Gleichheitsmaße (Anteil gleich, Zahl, Prüfsumme), keine Signallisten mit Datum (E-200 A), nur Daten vor dem 01.12.
- **Eine Abweichung** heißt: die Regel ist nicht fertig gebaut oder ihr fehlt Vorlauf — beides wird **vor** der Messung behoben. Die Probe
  sieht keine Ergebnisse an; sie ist eine Bau-Prüfung, kein zweiter Urteiler (E-257: je Regel **ein** urteilender Maßstab).
- **Die Setzungen S1–S7** (§27.25) kommen als eigener Abschnitt — kein Maßstab — ins Register aus E-257 und werden bei jeder neuen freien
  Quelle neu vorgelegt.
- **Grenzen (aus der Vorlage):** für gepoolt gibt es vor 2021-12 keine eingestellten Werte — die Probe prüft dort den Bau, nicht die
  Überlebensfrage; der echte Handelsbeginn ist bei frühen Werten nur nach unten begrenzt bekannt (für L bis rund 13 Monate reicht das);
  Nachladen ist ein Download mit Nutzer-Ja; die Probe prüft nur den Datenbeginn, nicht Universum oder Zielgröße; Rechenzeit: Minuten.
  Was keine Möglichkeit löst: eingestellte Werte vor 2021-12, fehlende Datenarten, Werte außerhalb der Binance-Messbasis (E-145), ein Markt,
  der sich nach 2026 wieder ändert.

**Die verlangte erneute Prüfung (15.12., unabhängig; Lesart, nicht vom Nutzer gesagt):**
- **Urteil:** MB6 bleibt unter den genannten Möglichkeiten die beste; eine bessere, ungenannte fand die Prüfung nicht. Belegt: die
  Messplan-R-Einstiege ab 2019-06, 2020-06, 2021-06 und 2021-12 sind byteweise gleich, erst 2022-06 und 2023-01 weichen ab — ein Vergleich nur
  früher Beginne wäre blind, der Arm „Beginn wie Messbasis“ ist zwingend.
- **Zusammenhang, den die Vorlage nicht aussprach:** den REGEL0-Fehler beseitigt vor allem die **Deckungsprüfung samt echtem Handelsbeginn** —
  wo eine Reihe mindestens L vor dem Zeitpunkt beginnt, ist „Reife ab erster Zeile“ gleich „Reife ab Handelsbeginn“
  (`agent/regel0_rechnung.py:165`: `st - st0 >= K2.JAHR_H`). Die Probe fängt die andere Fehlerklasse: unbegrenzte Erinnerung, Kennzahlen über die
  ganze Reihe.
- **Berichtigungen zur Vorlage:**
  - **B1:** *„bei gleichen Signalen gleiches Ergebnis“* (gegen MB1) gilt nur bedingt — die Nullwelt in der Zeit (E-257) zieht aus den
    zulässigen Stunden; hängt diese Menge am Datenbeginn, verschiebt sich der Nullpunkt bei gleichen Signalen. Abhilfe O1.
  - **B2:** *„500 Tage reichen“* betrifft nur die tägliche `messdaten.db` am NB (`--behalte-tage`); die Stundenablagen am NB werden nicht
    gekürzt. Die Deckung am NB wird je tatsächlich gelesener Ablage geprüft.
  - **B3:** `eingestellt_historie.db`, `symbole.erster_monat` ist auf **2021-12** abgeschnitten (Minimum in jeder Art) — nie als echter
    Handelsbeginn verwenden.
  - **B4 (O5, mit der O2-Frage genannt):** „bitgleich“ ist mit Standard-EMA/RSI nach Wilder nicht erreichbar; darum heißt
    „Einschwingfenster“ ein aus genau [t−E, t] gerechneter Kern — die Indikatoren weichen von der Standarddefinition ab, bei großem E
    vernachlässigbar. Die andere Wahl wäre eine Toleranz bei „bitgleich“; sie versteckte echte Abweichungen.
- **Ausgestaltung im Rahmen von MB6** (Bau P3) — **Status: Vorschlag aus der erneuten Prüfung (Lesart), gilt für den Bau in P3, solange der
  Nutzer nicht widerspricht; mit der Frage zu O2 vorgelegt:**
  - **O1** die Probe vergleicht außer den Signalen auch die Ankermenge der Nullwelt und die Zielgröße im Urteilsfenster — nur Prüfsumme bzw.
    Anteil gleich, nie ein Niveau.
  - **O3** Positivkontrollen vor dem ersten Einsatz: REGEL0 0.1 auf der Messbasis ohne Deckung und eine Mutation „Median der ganzen Reihe“
    müssen rot werden, REGEL0 Lauf A grün.
  - **O4** als Prüfpaket erzwungen: ein billiges Suite-Paket (Positivkontrollen auf Wegwerfpfad; Liste der Hebel-Regeln aus dem Quelltext
    bzw. `bestand.py` abgeleitet; je Regel ein committetes Probe-Ergebnis, dessen Prüfsumme zu Regelcode und Datenstand passt — sonst rot) und
    ein Riegel im Messskript (Abbruch ohne frisches grünes Ergebnis — ein hartes Tor, Muster `lade_reihen_aus_db`). Am NB fehlt `_hist`: falls
    die Suite dort je läuft, meldet das Paket ausdrücklich „nur Desktop“, nie still grün.
  - **O5** bitgleich bleibt (Signale sind diskret); dafür heißt „Einschwingfenster“ ein aus genau [t−E, t] gerechneter Kern, Fenstersummen
    direkt statt über eine `cumsum` ab Reihenbeginn; bei Abweichung zeigt eine Diagnose den Abstand zur Schwelle als Zahl.
  - **O6** L umfasst alle Bausteine: Trainingsfenster, Querschnittsgrößen, Mindestzeilen- und Längenschwellen, Alterswerte; Zeilenzahlen
    zählen innerhalb von L, nie ab Dateibeginn.
  - **O7** beide Arme lesen über denselben Leser wie die P3-Messung, samt eingestellten Werten; dazu ein Arm mit vertauschter
    Symbolreihenfolge (heute `ORDER BY COUNT(*) DESC` in `agent/regel0_rechnung.py`).
  - **O8** echter Handelsbeginn aus dem ersten Monat der Dateiliste des Binance-Archivs je Paar und Markt (nur Metadaten; vorhandenes Werkzeug
    `liste()` in `Basisinfos/Rechenkern_02_10/p76_hist_download.py`, Option `--erster-monat`; vorher robots.txt und Bedingungen, Abruf mit
    Nutzer-Ja) — nötig nur, wenn L über den Abstand Wahlbeginn − 2021-12 hinausgeht, sonst genügt das feste Kalenderdatum; Umbenennung/Nachfolger, Wiederzulassung (etwa CVC, Lücke 3.702 h ab 2022-12-09) und Börsenwechsel
    als Setzungen ins Register.
  - **O9** Lücken mitten in der Reihe: keine Invarianz verlangt; die Deckungsprüfung prüft den Anteil vorhandener Stunden innerhalb von L —
    die Schwelle ist eine neue Setzung und kommt ins Register.
  - **O10** keine Probe am NB; für Regeln mit täglichen Betriebsdaten ein simulierter rollierender Arm am Desktop; im Betrieb die Diagnose
    `regel0_reihenbeginn` und der Abgleich p97 verallgemeinert (Beginn und Deckung je Symbol, nur lesend) — erst wenn eine Hebel-Regel live
    geht, über `nb_kontrollen.yaml`, gebündelt.
  - **O11** eine Quelltextsuche (MB9) als Vorstufe, nur als Hinweis, nie als Bestanden-Kriterium.
  - **O12** Reihenfolge zu E-257: auf Ebene der Anlage einmal **vor** der Formenprobe (Handelsbeginn-Tabelle, Deckung, Invarianz der
    Ankermenge, Positivkontrollen); auf Ebene der Regel vor jeder Messung. Die in der Formenprobe gepflanzten Regeln erfüllen selbst die Bauregel.
- **O2 Vorgriffs-Arm — Nachtrag 15.12., entschieden:** Nutzer: *„Ja, O2 aufnehmen“*. Die Invarianzprobe bekommt einen dritten Arm: an
  20–50 zufälligen Zeitpunkten t werden die Daten auf [t − L − E, t] gekürzt (Anfang **und** Ende); das Signal bei t muss bitgleich zum
  vollen Lauf sein. Gleiche Ausgabe wie die übrige Probe (nur Gleichheitsmaße, Daten vor dem 01.12.). *Wozu (Lesart):* findet Regeln, die
  Künftiges verwenden — in dieser Linie dreimal belegt: Schrumpfung aus dem laufenden Monat (B-1), Median der ganzen Reihe (2.658),
  Funding-Vorgriff (2.663, Lift 9,55 → 4,45); derselbe Test ist bei Tor 1 Pflicht (`Vorabfestlegung_Charttechnik_Tor1_17_11.md`,
  „Vorgriffsprobe“). Die Positivkontrollen (O3) bekommen eine Mutation mit Vorgriff, die rot werden muss. *Nachteil:* mehr Rechenzeit, wenn
  eine Regel je Zeitpunkt neu lernen muss. Damit prüft die Probe **Datenbeginn und Datenende**; Universum und Zielgröße weiterhin nicht.

**Folgerung (nicht vom Nutzer gesagt):** auf REGEL0 angewandt ergibt die Bauregel Lauf A — ohne Vorsprung (E-157; Menge *bestand*, E-141);
das berührt **R**. In der Stunden-Messbasis beginnen BTC, BNB, SOL, AVAX und XLM erst 2023-09; BTC und ETH sind über
`eingestellt_historie.db` ab 2021-12 gedeckt, SOL nicht — für die Wahl 2023 auf dem Kern ist Deckung nötig, berührt die Blockzahl (E-247);
bei L über rund 13 Monate fehlt auch für BTC und ETH die Deckung. Alle Ablagen enden 2026-08/09; für ein Urteil bis 30.11. muss nachgeladen
werden (Download, Nutzer-Ja). **Heute ändert sich nichts:** keine Messung in P2 (E-216), kein Code, Betrieb unverändert.

**Nicht Teil dieser Entscheidung:** O1, O3–O12 als Entscheidung (Vorschlag, s. o.) · **(a3)** Pflichtauskünfte Zielgröße (S2), Hebel-Liste (S3, Gegenbefund 2.700), Stop zuerst (S5) ·
welche Ablage die Hebel-Messbasis in P3 ist (S6, Grundgesamtheits-Regel) · **(b)** Niveau · R · K · F.

Nicht gewählt: MB7 (nur Kürzungsprobe — kaum Spielraum, braucht die Deckungsprüfung ohnehin) · MB8 (Daten verlängern — Download, NB ungelöst) ·
MB9 (nur Codeprüfung — findet indirekte Abhängigkeiten nicht; als Vorstufe O11) · MB1 (zweite Gegenmessung — Tage; was sie über MB6 hinaus
zeigte, die Ankermenge, deckt O1) · MB5 (Ertragshürde — zweiter Urteiler) · MB1h (Haltepunkt durch den Nutzer ohne festen Maßstab) · MB3
(nur festschreiben — E-139 würde wieder hinterher entdeckt) · MB4 (Setzungen einzeln neu — öffnet Stehendes ohne neue Information) · MB0
(zurückstellen — Basis passend zum Ergebnis wählbar).
Rückverweise in E-139, E-157, E-199, E-200, E-206, E-225, E-247, E-253, E-257.
*Gegenprüfung 15.12. eingearbeitet:* Ersatzdatum der Bauregel zurück · Grenzen aus der Vorlage · Status der Ausgestaltung O1, O3–O12 als
Vorschlag · O5 als Berichtigung B4 · O8 auf vorhandenes Werkzeug und nur bei großem L · O1 nur Prüfsumme · O9-Schwelle ins Register · Lauf A
als Lesart, Menge bestand · Deckung BTC/ETH/SOL genauer · Nachladen mit Ja · Gründe bei MB1, MB3, MB4, MB0 · Rückverweise E-199, E-225,
E-253 ergänzt, E-157/E-206/E-257 nachgeschärft.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **(a3)**, danach **(b)**.
*(Teil (a3) 26 a entschieden: **E-259** (ZA1) — die Setzung S2 erhält als Antwort E-259; offen 26 b (S3), 26 c (S5).)*
*(Teil (a3) 26 b entschieden: **E-260** (HL5) — die Setzung S3 erhält als Antwort E-260; offen nur noch 26 c (S5).)*
*(Teil (a3) 26 c entschieden: **E-261** (SZ1) — die Setzung S5 erhält als Antwort E-261; damit sind die Setzungen aus (a3) (S2, S3, S5) beantwortet.)*
*(Teil (b) entschieden: **E-262** (NF1).)*


# E-259 · Gemeinsame Frage Hebel Long + Short, Teil (a3) 26 a: neben jedem Hebel-Urteil stehen MFE und MAE in ATR samt Nullwelt als Pflichtauskunft (ZA1) (15.12.2026)

Nutzer 15.12.: *„ZA1“* · Anlass: Scheideweg-Voranalyse §27.26, Teilfrage 26 a (zweimal gegengeprüft).

**Entschieden — ZA1 (von ZA1, ZA1a, ZA1b, ZA1c, ZA2, ZA0), nach der Vorlage, gekürzt:**
- **Was:** als **Pflichtauskunft** nach E-257: **MFE** (größter Lauf für die Position) und **MAE** (größter Lauf gegen sie) **in ATR**, für
  die Regel **und** ihre Nullwelt nebeneinander; dazu die **Zeit bis zum MFE** (zählt beim Hebel wegen Haltedauer und Finanzierung); MFE und
  MAE zusätzlich **in Prozent nur für die Regel**, ohne Nullwelt-Vergleich, gekennzeichnet *„enthält die Schwankung“* (2.657).
- **Wie gemessen:** regelfrei (ohne Stop und Trailing, wie 2.642; Pflichtablauf Schritt 2 erlaubt MFE/MAE), im Messfenster der Regel ab dem
  Einstieg; **ATR** = Mittel der Stundenspannen der letzten 24 h, mit √24 auf einen Tag hochgerechnet (dieselbe wie Geometrie 2.597, Messung
  2.642 und Betriebsstufe), kausal bis zur **Signalstunde**; je Größe Median mit 25./75. Perzentil, **je Handel und je Tag**, **brutto**.
- **Stellung:** Auskunft, kein Urteil. **Nicht** in `messnorm.ZIELGROESSEN` (dort würde `pruefe()` sie als Urteilsgröße annehmen). Vermerk
  *„Auskunft, ungeprüft — der Selbsttest eicht `barriere`“*: kein Band, kein „trägt“-Wort, nie allein Grund einer Freischaltung. Sie gibt einen
  **Hinweis** auf Form 1 der Formenprobe (*Größe jenseits des Ziels*, E-257), ersetzt sie nicht.
- **Wo sichtbar (Rahmen §27.26):** Messbericht, Vorlage zur Freischaltung, Statusseite; in einer Signalmail nur, wo sie zur Handlung gehört —
  nie nur in der GUI.
- **Bewusste Grenzen (aus der Vorlage):** MFE ist kein Ergebnis — niemand verkauft am Hoch; MAE im Messfenster ist nicht das Risiko über die
  ganze Haltedauer (E-225; das deckt die ATR-Stufe, E-249); die Zeit bis zum MFE ist am Fensterende abgeschnitten; mehrere Zeilen je Regel. Das
  Positionsergebnis samt Regel kommt erst in der Simulation (Pflichtablauf Schritt 19).

**Nicht gewählt:** ZA1a (nur ATR — nicht in der Einheit von Liquidation und Gewinn lesbar) · ZA1b (Prozent mit Nullwelt — misst teils nur mehr
Schwankung) · ZA1c (MFE bis zum Stop — regelabhängig, Schritt 2; bei REGEL0 nicht definiert) · ZA2 (`bewegung_r` — nur Endstand, in Tagen, ohne
Stop kein R, Nullpunkt Drift berührt (b)) · ZA0 (keine Größenzahl — das übergeordnete Ziel bliebe ohne Zahl).

**Folgerung und Lesart (nicht vom Nutzer gesagt):** gilt für jede Hebel-Regel der gemeinsamen Frage (Long/Short, Kern/gepoolt, E-257); für Short
in Positionsrichtung gespiegelt (E-253) · die Setzung **S2** im Setzungs-Register (E-258) erhält als Antwort E-259 · Ablage als Auskunft, **nicht**
als Maßstab im Register (wie die Setzungen in E-258 eigener Abschnitt) · Bau in P3 (E-216).

**Nicht Teil dieser Entscheidung:** **26 b** Hebel-Liste (S3) · **26 c** gleiche Stunde (S5) · **(b)** Niveau · S6 Ablage der Messbasis · R, K, F ·
offen: ob die Schnitte der Pflichtauskünfte aus E-257 (Jahre, Halbjahre, je Asset, mit/ohne Black Swan) auch für MFE/MAE gelten — die Vorlage
nennt nur je Handel und je Tag.

*Gegenprüfung 15.12. eingearbeitet:* Mail-Satz zu „Ergebnis zum Schlusskurs“ und „Kosten“ gestrichen (nicht Vorlage, vermischte Simulation mit
echten Trades) · „Bau: Ort“ als Lesart · „ohne Ziel“ gestrichen · Nachteil „mehrere Zeilen“ ergänzt · Mail-Ort im Wortlaut der Vorlage ·
Rückverweise als Nachträge in E-225, E-249, E-253, E-257, E-258 · Abschnitte wie E-258.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **26 b Hebel-Liste**, dann **26 c**, danach **(b)**.
*(26 b entschieden: **E-260** (HL5) — Hebel-Liste als Auskunft neben dem Urteil; offen bleibt 26 c (S5).)*
*(26 c entschieden: **E-261** (SZ1) — (a3) vollständig entschieden.)*
*(Teil (b) entschieden: **E-262** (NF1) — das Ergebnis je Handel in ATR ist dort die Größe der Freigabe.)*

# E-260 · Gemeinsame Frage Hebel Long + Short, Teil (a3) 26 b: neben dem Hebel-Urteil (gepoolt) steht die Auswertung auf deiner Notebook-Liste mit Zufallslisten, ab 03.10. auf der jeweils gültigen Liste (HL5) (15.12.2026)

Nutzer 15.12.: *„HL5“* · Anlass: Scheideweg-Voranalyse §27.26, Teilfrage 26 b (zweimal gegengeprüft).

**Entschieden — HL5 (von HL5, HL1, HL2, HL3, HL4, HL0), nach der Vorlage, gekürzt:**
- **Welche Liste:** deine **Notebook-Liste** — der Schalter `asset_hebel_settings` in der Produktionsdatenbank am NB (seit S7-4 Signalkreis,
  E-45 F-d); dort stehen **25 bis 26** an (02.10. 25 von 44, 14.10. 26, 01.11. 25 von 44). **Nicht** die Desktop-Kopie (43 an, 17 davon
  nicht auf der NB-Liste; auf ihr lief 2.700). Die Liste kommt über den bestehenden NB-Export an den Desktop (`hebel_pruefung_toggles`,
  Teilexport „HEBEL-LISTE“); am NB wird nichts geschrieben.
- **Gerechnet auf der vollen Menge** — die Grundgesamtheit bleibt unverändert; **ausgewertet** auf den Assets deiner Liste mit Daten, Klasse
  gepoolt. Gezeigt werden der `barriere`-Vorsprung und die Größe aus 26 a (E-259). Die Nullwelt wird dafür **je Asset** mitgeschrieben — der
  Nullpunkt der Liste ist der ihrer Assets.
- **Zufallslisten daneben:** viele zufällige Listen **gleicher Größe**, gezogen aus den Werten, die du hättest wählen können (bei Bitpanda mit
  Hebel handelbar, mit Daten); rechnerisch aus den Ergebnissen je Asset desselben Laufs. Abweichungen in Handelszahl und Datenlänge werden
  ausgewiesen (2.700: Liste +0,87 % roh je Handel, 1.000 zufällige 25er-Listen +0,59 %, P90 +0,73).
- **Über die Zeit:** **vor dem 03.10.** die heutige Liste, gekennzeichnet *„rückschauverzerrt“*; **ab 03.10.** die jeweils gültige Liste aus
  `hebel_schalter` (`regel0_signale.db`) — ohne Rückschau, ohne zusätzlichen Export. Künftige Hebel-Signalablagen (Short) schreiben die
  Spalte ebenso.
- **Wirkung:** du siehst, wie eine Regel auf dem aussieht, was du **wirklich** handelst, wie viel davon **nur die Auswahl** ist — und ab
  Oktober ohne Rückschau.
- **Wo sichtbar (Rahmen §27.26):** Messbericht, Vorlage zur Freischaltung, Statusseite; in einer Signalmail nur, wo sie zur Handlung gehört —
  nie nur in der GUI.
- **Bewusste Grenzen (aus der Vorlage):** eine Auskunftszeile mehr; die rückschaufreie Strecke ist kurz (ab 03.10.); die Ziehungsmenge „mit
  Hebel handelbar“ braucht den Bitpanda-Endpunkt (E-254: nur Long, ungeprüft, P3) — **bis dahin die heute gehandelten gepoolten Werte**.
- **Vorbehalte (Fakten der Vorlage):** bis 03.11. konnte ein Lesefehler `hebel_schalter` still auf leer (NULL, „unbekannt“) setzen (G14);
  ohne Daten bleibt auf der Liste nur **CAT**; AKT, GRIFFAIN, HYPE, KAS liegen nur in `stundenkurse_alle.db` (Bewertung, nicht Messbasis — ob
  sie in eine Messung dürfen, klärt S6 in P3).

**Nicht gewählt:** HL1 (nur die heutige Liste — die Rückschau bliebe, obwohl der Verlauf da ist) · HL2 (ohne Zufallslisten — erwartbar
geschönt, ohne Maß dafür) · HL3 (Liste aus dem Bitpanda-Endpunkt — deine Auswahl ginge verloren; nur Long, ungeprüft) · HL4 (Messung nur auf
der Liste — ändert die Grundgesamtheit, Normal, Modell und Querschnittsgrößen verschieben sich (E-31, 2.487); die Rückschau ginge ins Urteil) ·
HL0 (keine Auskunft — offen bliebe, ob ein Befund für das gilt, was du handelst).

**Folgerung und Lesart (nicht vom Nutzer gesagt):** Auskunft, kein Urteil — wie E-259 als Pflichtauskunft nach E-257, kein zweiter Urteiler ·
gilt für jede Hebel-Regel der gemeinsamen Frage (Long/Short); **BTC, ETH, SOL** sind als Kern immer zugelassen (E-167, E-222) — die Liste wirkt
damit vor allem auf **gepoolt** · die Setzung **S3** im Setzungs-Register (E-258) erhält als Antwort E-260 · Regel 3: die Liste ist
**Information** neben dem Urteil, kein Auslöser und kein Asset-Rang · ein Teil der Liste wurde bis 03.10. von einer Migration still auf „an“
gesetzt, nicht gewählt (O18, behoben in E-46 D4) — das begründet den Vermerk *„rückschauverzerrt“* mit · ⚠️ *Grenze aus der Gegenprüfung,
ungeprüft:* `hebel_schalter` wird nur **je REGEL0-Signal** geschrieben (`agent/regel0_stundenlauf.py`). Für Signale anderer Hebel-Regeln, für
Short und für die Nullwelt ist der Listenstand damit nur **indirekt** bekannt (letzter bekannter Stand je Symbol, dazu die Stände aus den
NB-Exporten); für Assets ohne REGEL0-Signal seit 03.10. gibt es keinen Eintrag — *„ohne zusätzlichen Export“* gilt also nicht uneingeschränkt ·
Bau in P3 (E-216).

**Nicht Teil dieser Entscheidung:** **26 c** gleiche Stunde (S5) · **(b)** Niveau · S6 Ablage der Messbasis (auch: ob die vier Werte aus
`stundenkurse_alle.db` mitgemessen werden) · R, K, F · Messplan P3: Zahl der Zufallslisten, Ziehungsmenge im Einzelnen, **Rekonstruktion des
Listenstands zwischen den Signalen** · für Short: Ziehungsmenge (der Endpunkt liefert nur Long) und ob derselbe Schalter je Asset auch für Short
gilt · offen wie bei E-259: ob die Schnitte der Pflichtauskünfte aus E-257 auch hierfür gelten.

*Gegenprüfung 15.12. eingearbeitet:* Titel auf „gepoolt“ eingegrenzt · „Pflichtauskunft nach E-257“ als Lesart · Wirkung, NB-Zahlen 25/26,
„17 der 43“ ergänzt · O18 als Lesart · Grenze „`hebel_schalter` nur je REGEL0-Signal“ (am Code nachgesehen) samt offener Short-Fragen ·
Grenzen und Vorbehalte getrennt · HL4-Grund vollständig · G14 als NULL präzisiert · Rückverweise als Nachträge in E-45, E-46, E-253, E-254,
E-257, E-258, E-259.
**Kein Code geändert. Betrieb unverändert.** Nächster Schritt: **26 c gleiche Stunde**, danach **(b)**.
*(26 c entschieden: **E-261** (SZ1) — der nächste Schritt 26 c ist erledigt; weiter mit (b).)*
*(Teil (b) entschieden: **E-262** (NF1).)*

# E-261 · Gemeinsame Frage Hebel Long + Short, Teil (a3) 26 c: liegen Ziel und Stop in derselben Stunde, gilt „Stop zuerst“; daneben stehen d je Arm und die Grenzen [V − d_N, V + d_R] (SZ1) (15.12.2026)

Nutzer 15.12.: *„Ok sz1 prüfen gegenprüfen und doku“* · Anlass: Scheideweg-Voranalyse §27.26, Teilfrage 26 c (zweimal gegengeprüft).

**Entschieden — SZ1 (von SZ1, SZ1h, SZ2, SZ3, SZ4, SZ5a, SZ5b), nach der Vorlage, gekürzt:**
- ⚠️ **Anders als E-259 und E-260 betrifft S5 die urteilende Größe `barriere` selbst;** SZ1 behält den heutigen Stand.
- **Was urteilt:** wie heute **„Stop zuerst“** — berührt die Stunde, die einen Handel entscheidet, Ziel **und** Stop (*Doppelstunde*), gilt der
  Stop als zuerst erreicht (`agent/szenario_fakten.py`: *„die pessimistische Annahme“*). Verankert an der bestehenden gemeinsamen Stelle
  `messe_hebel_geometrie_neutral.ausgaenge` (Zähler `gleichstand`) und als Antwort auf die Setzung **S5** im Setzungs-Register (E-258).
- **Was daneben steht:** je Handel ein Merker *„in Doppelstunde entschieden“*; daraus **d je Arm** — d_R für die Regel, d_N für die Nullwelt —
  und die Grenzen **[V − d_N, V + d_R]** für den wahren Vorsprung V. **Kein zweiter Lauf:** `barriere` unterscheidet sich zwischen „Stop
  zuerst“ und „Ziel zuerst“ genau um d (Rechnung der Vorlage, exakt).
- **Kippt:** an einer der Grenzen fiele das Urteil in eine **andere Stufe** (TRÄGT / TRÄGT NICHT / KEIN BEFUND). **Folge:** das Urteil
  **bleibt**, es bekommt einen **Vermerk**, und du bekommst eine **Vorlage zu SZ2** (feinere Kerzen) — gebaut nur mit deinem Ja.
- **Wirkung:** heutiger Stand, einheitlich; du siehst in der Einheit des Urteils, ob es an dieser Annahme hängt.
- **Bewusste Grenzen (aus der Vorlage):** ein Merker je Handel, das Band zweimal ausgewertet; wo d groß ist, sind die Grenzen weit — dann sagt
  der Vermerk nur „offen“.
- **Wo sichtbar (Rahmen §27.26):** Messbericht, Vorlage zur Freischaltung, Statusseite — **nicht in der Mail**.
- **Fakten der Vorlage:** Stunden mit Hebel-Geometrie (2.597, rund 3,2 Mio. Anker) 0,002 % Gleichstände — dort bewegt die Regel `barriere`
  praktisch nicht. Tage 0,63 %, aufgelöst 207 Ziel zuerst gegen 195 Stop zuerst, 21 auch stündlich unklar (2.583; Wirkung auf q +0,0003). Bei
  engen Prozent-Barrieren auf Tageskerzen dreht die Regel aber das Vorzeichen (2 % Stop, 4 % Ziel: −0,240 gegen +0,309 — gepaarte Werte gegen
  einen 8-%-Stop, Long H10, keine `barriere`-Quote; im Register *„ein Hinweis, kein Befund“*; 2.435-gleichtag). *Lesart der Vorlage:* es zählt,
  wo Ziel und Stop **eng zur Stundenspanne** liegen — feste Prozent-Ereignisse, Extremstunden wie 10./11.10.2025, REGEL0 nach einer Ruhephase
  (kleine ATR, enge Barrieren, danach Unruhe). „Stop zuerst“ ist vorsichtig für die **Quote**, nicht zwingend für den **Vorsprung**.
- **Vorbehalt:** „ohne jede Annahme“ gilt **relativ zu den Stundenkerzen** — abgeschnittene Archivkerzen bleiben außen vor.

**Nicht gewählt:** SZ1h (Kippen hält das Urteil an — ein zweiter Urteiler neben dem Maßstab, gegen E-257, wie MB1h in E-258) · SZ2 (feinere
Kerzen — beide Arme gleich, praktisch Minutenkerzen für fast alles; Download, REST-Bedingungen, abgeschnittene Archivkerzen, Markpreis als
eigene Reihe; bleibt als **Folgevorlage beim Kippen**) · SZ3 (Doppelstunden heraus — nimmt die schwankungsreichsten Fälle heraus, verzerrt) ·
SZ4 (je Regel im Messplan — Beliebigkeit, wie MA4) · SZ5a („Ziel zuerst“ — zählt Schwankung als Treffer) · SZ5b (halb/halb — nach 2.583 auf
Tagesdaten nah an der Wahrheit, aber nicht vorsichtig; 50/50 nur für Tag → Stunde belegt, nicht für Stunde → Minute).

**Folgerung und Lesart (nicht vom Nutzer gesagt):** gilt für jede Hebel-Regel der gemeinsamen Frage (Long/Short, Kern/gepoolt); für Short in
Positionsrichtung gespiegelt (E-253; `ausgaenge` kennt `runter`) · der Vermerk ist **kein zweiter Urteiler**: er hält nichts an, er löst nur
eine Vorlage aus (E-257) · **d hat dieselbe Bezugsmenge und Gewichtung wie `barriere`** (alle Anker oder nur die aufgelösten, je Handel oder
je Tag) — nur weil `barriere` ein Mittel ist, ist der Unterschied exakt d · d_N über die Ziehungen der Nullwelt gemittelt wie ihr Nullpunkt; die
Grenze für den **Nullpunkt** ist damit exakt, das **Band** über Blöcke ist aber kein Mittel — für „kippt“ wird die Messnorm deshalb **zweimal mit
den Ausgängen je Handel** ausgewertet (Regel „Stop zuerst“ gegen Nullwelt „Ziel zuerst“ und umgekehrt), nicht um ein mittleres d verschoben;
das ist das „Band zweimal ausgewertet“ der Vorlage, kein neuer Lauf (am Code `ausgaenge` gegengeprüft: die Doppelstunde ist in beiden
Lesarten dieselbe Entscheidungsstunde, am Horizontende ändert sich nichts) · Liquidation am Markpreis ist in `ausgaenge` nicht abgebildet ·
Bau in P3 (E-216).

**Nicht Teil dieser Entscheidung:** **(b)** Niveau-Freigabe brutto · S6 Ablage der Messbasis · R, K, F · SZ2 selbst (nur als Vorlage beim
Kippen) · Positionsergebnis und Liquidation am Markpreis (Simulation, Pflichtablauf Schritt 19) · Messplan P3: Ablage des Merkers je Handel ·
offen wie bei E-259/E-260: ob d und die Grenzen auch je Schnitt aus E-257 gezeigt werden (Jahre, je Asset).

*Gegenprüfung 15.12. eingearbeitet:* Warnhinweis „urteilende Größe“ und Lesart „eng zur Stundenspanne“ aus der Vorlage ergänzt · 2.583 um
„21 unklar“ und q +0,0003 · 2.435-gleichtag als gepaarte Werte, „Hinweis, kein Befund“ · Rechnung am Code bestätigt; Bezugsmenge, Band über
Blöcke (zweimal auswerten statt verschieben) und Kerzenvorbehalt als Lesart · SZ5b-Vorteil · Schnitte-Frage · Rückverweise als Nachträge in
E-253, E-257, E-258, E-259, E-260.
**Kein Code geändert. Betrieb unverändert.** Mit E-259 bis E-261 ist **(a3)** vollständig entschieden. Nächster Schritt: **(b)** Niveau-Freigabe brutto.
*(Teil (b) entschieden: **E-262** (NF1) — das Ergebnis je Handel folgt „Stop zuerst“; Bezugsmenge wie das Urteil.)*

# E-262 · Gemeinsame Frage Hebel Long + Short, Teil (b): ein Hebel-Signal braucht neben dem Urteil eine Niveau-Freigabe brutto — das Ergebnis je Handel in ATR liegt im Schnitt über null, als Punktwert (NF1) (15.12.2026)

Nutzer 15.12.: *„NF1 Punktwert“* · Anlass: Scheideweg-Voranalyse §27.27 (zweimal gegengeprüft).

**Entschieden — NF1 (von NF1, NF1b, NF6, NF1k, NF1s, NF2, NF3, NF4, NF5, NF0), nach der Vorlage, gekürzt:**
- **Worum es geht:** „trägt“ (E-257) heißt *besser als der Zufall* — gegen den Nullpunkt der Nullwelt in der Zeit, also gegen die Drift des
  Fensters bzw. die Grundquote. Es heißt **nicht** *im Plus*. Auf denselben Handeln gilt **Niveau ≈ Vorsprung + Drift des Fensters**; die
  Freigabe fragt damit, ob der Vorsprung die Drift ausgleicht (Nutzer 25.10.: *„der Drift muss über die besseren Assets und optimale
  Einstiege ausgeglichen werden“*).
- **Was urteilt:** unverändert der Vorsprung nach E-257 (mit Band, Messnorm in der Zeit).
- **Was freigibt:** das **Ergebnis je Handel in ATR**, im Schnitt **über null** — als **Punktwert**, in der Form der DCA-Freigabe aus E-243
  (dort urteilt der Rang, DCA gibt frei; *„kein Band zu setzen“*). Erst wenn **beide** erfüllt sind, wird aus „trägt“ ein **„Signal“**. Im
  Maßstab-Register (E-257) steht sie als **Freigabe**, nicht als zweiter Urteiler — sie stellt eine **andere Frage** (gegen null statt gegen den
  Zufall).
- **Was „Ergebnis je Handel in ATR“ ist:** was ein Handel nach der Regel bringt (Einstieg, Stop, Ziel, Haltedauer, Ausstieg,
  Liquidationsgrenze der ATR-Stufe als Ausgang; „Stop zuerst“ nach E-261), zum Schlusskurs, geteilt durch die ATR zur Signalstunde (wie
  E-259); **ohne** Multiplikation mit dem Hebel; **brutto** — ohne Gebühren, Finanzierung, Zins (Regel 2).
- **Warum ATR:** die ATR-Stufe senkt den Hebel mit der Schwankung — das Mittel in ATR kommt dem Konto damit näher als das Mittel in Prozent,
  in dem gepoolt die schwankungsstarken Werte das Vorzeichen bestimmen.
- **Wo gerechnet:** im **selben Fenster** und auf **denselben Handeln** wie das Urteil; gewichtet **je Handel**.
- **Daneben:** dasselbe **je Tag** und **in Prozent** — weicht ein Vorzeichen ab, gibt es einen **Vermerk**.
- **Pflichtauskunft:** das **Band** des Niveaus; die **Jahre**; das **Konto mit Hebel** brutto samt Verlustserie (wie 2.690); die **Kosten**
  als eigene, nachgelagerte Zeile.
- **Scheitert nur die Freigabe:** **kein Signal**; im Messbericht und in der Vorlage zur Freischaltung *„besser als der Zufall, im Schnitt
  brutto nicht im Plus“* (in Anlehnung an die Lesart *„Bewertung mit Vorbehalt“* in E-243, die dort die Wechselmail betrifft).
- **Einordnung:** Ebene **B** (Erfolgsmessung; 2.641 erlaubt dort Erträge), nachgelagerter Schritt **vor der Freischaltung** — **nicht** in der
  Bewertung (Ebene A; Pflichtablauf Schritt 2 verbietet dort Ertrag aus einer Regel). Die Bewertung bleibt neutral und ohne Ertrag.
- **Wirkung:** ein Signal heißt *besser als der Zufall* **und** *gleicht im Prüffenster die Drift aus*; ein Fehlschlag ist lesbar (*kein
  Vorsprung* oder *kein Niveau*).
- **Bewusste Grenzen (aus der Vorlage):** liegt das wahre Niveau bei null, besteht der Punktwert durch Zufall der Stichprobe in etwa jedem
  zweiten Fall, unter schon tragenden Regeln eher öfter · im Kern ein **Filter auf das Marktfenster** — sperrt Long in fallenden Fenstern;
  Short fast nie, **soweit** die positive Short-Drift echt ist (auf der Hebel-Geometrie nur rechnerisch positiv, §5.4 Hebelarm Schritt 1:
  Kandidat für Regimewette und Überlebensverzerrung) · das Prüffenster ist Vergangenheit, der Marktzustand ist nicht vorab erkennbar (2.599) ·
  ein positives Mittel je Handel heißt mit Hebel noch nicht, dass das Konto wächst (dafür die Kontozeile) · die Simulation muss vor jeder
  Freischaltung laufen.
- **Fakten der Vorlage (Auswahl):** Vorsprung ohne Niveau — `E[R]` brutto in **0 von 60** Zellen positiv bei klarem Vorsprung im Querschnitt
  (2.597; Hebelarm Schritt 1 §5.3: *„Der Hebel braucht die NIVEAUfrage“*) · das Niveau hängt am Jahr: 2023 und 2026 positiv, 2022, 2024, 2025
  negativ (2.598) · eine Ausstiegsform kann einen echten Einstiegsvorteil ins Minus drehen (2.702) · beim **Vorsprung** gegen die Drift hat
  schon die Gewichtung je Handel/je Tag das Vorzeichen gedreht (E-139, E-141) — darum steht je Tag daneben · die Auflösung des Vorsprungs je Handel
  ist für den Kern BTC/ETH/SOL auf 24 h geplant 0,62 Pp (E-145), im Selbsttest 1,0 Pp (§27.24); für ein Band des Ergebnisses je Handel
  nicht gemessen *(berichtigt 15.12.: stand „für die Quote belegt, 0,62 Pp“ — Gegenprüfung §27.29)*. Weitere Fakten (Simulationen 2.690, 2.694, 2.700,
  2.703; Kelly-Nullstelle; deine Vorgaben vom 25.10.) in §27.27.

**Nicht gewählt:** NF1b (Band über null — gleich streng wie das Urteil, macht aber nur die Vergangenheit genauer; das Band steht als
Pflichtauskunft) · NF6 (Vorsprung plus langfristige Drift — unterstellt, dass die Zukunft der langen Drift folgt; Jahre −0,043 bis +0,026) ·
NF1k (Konto mit Hebel — im Kreis gebaut über die Hebelstufe; steht als Pflichtauskunft) · NF1s („Signal mit Vorbehalt“ — ein Hebel-Signal mit
erwartbarem Verlust vor Kosten; E-257 lässt keine weichere Stufe zu) · NF2 (Kelly-Nullstelle im Urteil — nur bei zwei Ausgängen richtig,
Ertrag in Ebene A verboten, `max(0, nullpunkt)` in E-257 nicht übernommen) · NF3 (nur Auskunft — ein Signal könnte brutto im Minus sein; wie W7
in E-243 nicht gewählt) · NF4 (netto — gegen Regel 2 und die Vorgaben vom 25.10.) · NF5 (jedes Jahr über null — das Rauschen eines Jahres
entscheidet, wie MA5 in E-257) · NF0 (offen lassen — der Messplan braucht die Antwort vorab). *Nicht vorgelegt:* Niveau je Regime (gehört zu
**F**).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- Gilt für jede Hebel-Regel der gemeinsamen Frage — Long und Short, Kern und gepoolt gleich; für Short ist das Ergebnis je Handel in
  **Positionsrichtung** gerechnet (E-253).
- **Kein zweiter Urteiler** im Sinn von E-257, MB5 (E-258) und SZ1h (E-261): jene hätten **dieselbe** Frage (Vorsprung) ein zweites Mal
  gestellt oder angehalten; die Freigabe stellt eine **andere** Frage (gegen kein Geschäft), die der Nutzer am 25.10. ausdrücklich
  *„nachgelagert“* verlangt hat. Das Urteil „trägt“ bleibt bestehen und wird ausgewiesen.
- **„Über null“ heißt echt größer als null.** E-243 verlangt *„nicht weniger“* als DCA (≥); bei einer stetigen Größe ist genau null
  praktisch ohne Bedeutung — fällt der Wert doch darauf, gibt es kein Signal (gleich viel wie kein Geschäft, aber mit Risiko).
- **Bezugsmenge:** **alle** Handel, die die Regel im Urteilsfenster auslöst, **einschließlich Zeitende-Ausgang**, je Handel gewichtet —
  unabhängig davon, welche Bezugsmenge `barriere` im Urteil bekommt (in E-261 offen: alle Anker oder nur die aufgelösten). Nur aufgelöste zu
  nehmen, würde bei kurzen Horizonten den größten Teil der Handel weglassen (H6: rund 7 % lösen auf).
- **Bauabhängigkeit:** die Liquidationsgrenze als Ausgang setzt den **Markpreis** voraus; in `messe_hebel_geometrie_neutral.ausgaenge` ist sie
  nicht abgebildet (E-261) — im Messplan P3 zu bauen; die ATR-Stufe ist Teil der Einstiegsregel (E-225, E-247).
- **Schritt 23** des Pflichtablaufs (*„keine Schwelle erst ab X“*) gilt für Achsen als Gewichte, nicht für diese Freigabe bei null (wie die
  DCA-Schwelle in E-243).
- E-257 hatte `max(0, nullpunkt)` an (b) verwiesen — mit NF1 ist das Niveau **getrennt** vom Urteil geregelt; der Nullpunkt bleibt ohne
  Untergrenze. Das ist **nicht** das alte Kriterium B6 (Tagesblock-Band über 0), das E-141 als Fehler im **Bezug des Urteils** festgestellt
  hat: NF1 ändert den Bezug des Urteils nicht.
- Kosten und Positionsgröße bleiben in Erfolgsmessung und Positionsführung (Einordnung 30.09. in 2.690), nicht in der Freigabe.
- **Heute ändert sich nichts:** keine Messung in P2 (E-216), kein Code, Betrieb unverändert; Bau in P3.

**Nicht Teil dieser Entscheidung:** welche Regeln (**K**) · Regeln je Lage (**F**) · REGEL0 heute (**R**) · Werte (Stop, Ziel, Hebelstufe) ·
Kosten und Positionsgröße · Messplan P3: Ablage der Ergebnisse je Handel, Markpreis für die Liquidationsgrenze · offen wie bei E-259 bis
E-261: ob die Freigabe auch je Schnitt aus E-257 gezeigt wird (Jahre, je Asset) — die Jahre stehen ohnehin als Pflichtauskunft.

*Gegenprüfung 15.12. eingearbeitet:* Begründung für ATR und Short-Vorbehalt (Drift nur rechnerisch positiv) aus der Vorlage ergänzt · „je Tag,
in Prozent“ von der Pflichtauskunft getrennt · E-139/E-141 dem Vorsprung zugeordnet · Auflösung E-145 · Kosten nicht unter Schritt 19 (das
ist die Simulation), sondern 2.690 · E-243 nicht wörtlich zitiert, „Bewertung mit Vorbehalt“ dort Lesart zur Wechselmail · Abweichung ≥ gegen
> null benannt · Bezugsmenge alle Handel samt Zeitende statt Verweis auf das offene E-261 · Abgrenzung zu MB5 und SZ1h · Bauabhängigkeit
Markpreis · B6 abgegrenzt · Rückverweise als Nachträge in E-223, E-243, E-247, E-249, E-251, E-253, E-256, E-257, E-258, E-259, E-260, E-261.

**Kein Code geändert. Betrieb unverändert.** Mit E-262 sind **alle Teilfragen** der gemeinsamen Frage Hebel Long + Short entschieden — (a)
E-257, (a2) E-258, (a3) E-259 bis E-261, (b) E-262. Offen bleiben Bau-Ausgestaltungen: die Schnitte-Frage (E-259 bis E-262), Ort der
Short-Sperre und Blockzählung (E-257), Ausgestaltung O1/O3–O12 (E-258). **Nächster Schritt:** R, K, F · Zeile Spot Alt · Frage 10 Spot Kern
samt §27.20 Teil B · Ort der fertigen Liste.
*(**E-263**: der nächste Schritt kommt gebündelt — Zeile Spot Alt, Frage 10 samt Teil B, Ort der Liste; M parallel.)*
*(**E-264**: §27.29 ordnet die Fehlerarten „kein Geld“ und „Bauform zerstört den Vorteil“ dieser Freigabe zu.)*
*(**E-266** (16.12.): keine feste Folge aus den Kosten (KB0), der Nutzer entscheidet je Regel; Lesart: die Kostenzeile zeigt netto je Handel ohne Hebel als Auskunft.)*

*(**E-283** (16.12.): „Niveau je Regime gehört zu F“ — beantwortet: Information (Muster E-107); eine Freigabe je Regime wäre ein Geltungsbereich (F1-c, nicht gewählt).)*

# E-263 · P2 Arbeitsweise: der Rest von N kommt gebündelt, M (W-XIX) beginnt jetzt parallel, die Ausgestaltung der Messung geht in den Messplan P3 (A) (15.12.2026)

Nutzer 15.12.: *„ja können wir gerne nach deinem Vorschlag machen - also bündeln, mir geht es nicht um die Einzelfragen oder den
Zieltermin dass schaffen wir diese woche noch. Mein Problem ist noch immer der erste Punkt mit der Zielerreichung und tragenden
Komponenten - das ist immer in meinem Fokus. Das Argument mit dem Ändern der Messungen ist zwar richtig aber bisher sind wir an allen
Methoden eigene oder sonstige Literaturvorgaben gescheitert - und das macht mir auch diesmal etwas sorgen - nur diesmal wird erst gebaut
wenn es sinn ergiebt.“* · Anlass: Rückblick nach E-262 (N seit 05.12.: 43 Einträge E-220–E-262, davon E-254 ein Zwischenschritt; M nicht
begonnen).

**Entschieden — A (von A, B), wie gefragt:**
- **Rest von N gebündelt:** Zeile Spot Alt und Frage 10 Spot Kern kommen als **eine** Vorlage. Wo die Antwort wie bei Spot Kern oder Hebel
  ausfällt, steht das als **Vorgabe** darin; gefragt wird nur, wo etwas **abweicht**.
- **Methodik-Detailfragen in den Messplan P3** statt jetzt entschieden.
- **M beginnt jetzt parallel** — W-XIX Marktlage außerhalb Krypto als Recherche und Voranalyse (E-216), wie in E-219 (*„sofort parallel“*
  zu N) beschlossen; das wird **nachgeholt**, nicht neu entschieden (seit 05.12. kein Schritt zu M, Gegenprüfung über Commits und Arbeitsstand).
- **Frist** 08.01.2027 (E-217) unverändert.

**Nutzerhaltung (wörtlich oben, festgehalten):** im Fokus stehen **Zielerreichung und tragende Komponenten**; bisher sind wir *„an allen
Methoden eigene oder sonstige Literaturvorgaben gescheitert“*; **gebaut wird erst, wenn es Sinn ergibt.**

**Nicht gewählt:** B (Rest von N Frage für Frage in gleicher Tiefe).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **Umfang des Bündels:** zur Zeile Spot Alt und Frage 10 gehören nach E-246, E-249, E-256 und E-262 auch **§27.20 Teil B** und der **Ort
  der fertigen Liste**. Dazu kommen drei Punkte, die in N bisher keinen Ort haben und im Bündel **zugeordnet** werden (N oder O): das
  **Phasenbild aller Zeilen** (Kryptophase, Makrolage; E-245/E-249 „nicht eingestuft“, Zustand „Übergang“ mit Schwellen aus M, E-220) ·
  das **Mindestziel Dashboard mit Mail, mit und ohne LLM** (W-I A/B/C, E-197; §27.2 nennt es als Inhalt von N) · **Risiko quer** (E-221;
  Z-3 läuft, W-IV offen).
- **„Hängt an F“ bleibt offen:** Teile, die die Marktphase wählen (Pause- und Wiederaufnahme-Regel samt Marktphase in Teil B; E-227
  *„hängt an F“*), werden im Bündel mit diesem Vermerk eingestuft, aber erst nach F endgültig — und F kommt nach E-219 erst nach einem
  M-Zwischenstand. „N abgeschlossen“ heißt deshalb: alles außer diesen Vermerken.
- **Grenze der Methodik-Regel:** welcher **Prüfmaßstab** für eine Zelle gilt, bleibt eine Frage von N — er ist nach E-223 eine der fünf
  Angaben je Zelle und Teil des P3-Kriteriums „Zielbild erfüllt“ (Muster E-242, E-253). In den Messplan P3 geht nur die **Ausgestaltung**
  des Maßstabs. Ebenso bleibt in N, was die **Wirkung** einer Zelle ändert (z. B. ob „Signal (Ereignis)“ nach E-224 das Kaufen unterdrückt).
  Bei Spot Alt greift die Vorgabe „wie Spot Kern“ beim Prüfmaßstab gerade **nicht** (B1/B4 sind nach Messnorm im Querschnitt gemessen,
  E-221) — dort wird gefragt.
  *(Berichtigung 16.12., §27.30: falsch — Spot-B1/-B3/-B4 sind nach **eigenen Vorab-Messplänen** gemessen (Spot §31, §38, §43),
  nicht nach der Messnorm; bei 12 M Horizont wäre der Messnorm-Block 1.095 T, ab 2024 kein ganzer Block. Gefragt wird trotzdem —
  zuerst nach der Heute-Stufe, 30 a.)*
- Die Punkte „Offen — vor dem Messplan festzulegen“ aus E-242 und E-243 stehen damit auf der **Liste für den Messplan P3**.
- Die Bündelung ändert keine Entscheidungsregel: jede **Abweichung** bleibt eine eigene Entscheidung mit Möglichkeiten, Wirkung und
  Nachteil; jede **Vorgabe** steht einzeln sichtbar in der Vorlage, damit du widersprechen kannst.
- *„das schaffen wir diese Woche noch“* lese ich als: N (ohne die F-Vermerke) in dieser Woche.
- M bleibt nach E-216 ohne Messung: beschreibende Statistik, keine Hypothesenprüfung, Szenarien nur auf Daten vor dem 01.12. (E-200),
  Datenlage je Quelle zuerst; nur kostenfreie Quellen, robots.txt und Bedingungen vor jedem automatischen Abruf.
- Reihenfolge nach E-219 unverändert: N → O → E → F (nach M-Zwischenstand); **R nach N**; K und H zum Schluss.

**Nicht Teil dieser Entscheidung:** wie mit der Sorge um tragende Komponenten umgegangen wird (eigene Vorlage).

*Gegenprüfung 15.12. eingearbeitet:* Prüfmaßstab je Zelle bleibt in N (E-223) · „hängt an F“ als offen über die Woche benannt · Phasenbild,
W-I Dashboard und Risiko quer einem Ort zugeführt · Umfang des Bündels und „diese Woche“ als Lesart · Reihenfolge nach E-219 berichtigt (R
nach N) · Zählung 43 Einträge · Rückverweise als Nachträge in E-206, E-216, E-219, E-223, E-242, E-243, E-246, E-249, E-256, E-262.

**Kein Code geändert. Betrieb unverändert.**
*(Die eigene Vorlage zur Sorge um tragende Komponenten ist §27.29; 29 a entschieden als **E-264** (ZL1).)*
*(§27.29 abgeschlossen: **E-264**, **E-265**, **E-266**.)*
*(Bündel N, 30 a entschieden 16.12.: HA1 → **E-267**.)*
*(Bündel N, 30 b entschieden 16.12.: PB1 → **E-268**.)*
*(Bündel N, 30 b2 entschieden 16.12.: ST5 → **E-269**. 30 c nach Gegenprüfung keine Frage, sondern Vorgabe **V16** (Ort der Liste, widersprechbar), §27.30.)*
*(Bündel N, 30 d entschieden 16.12.: RE2 → **E-270**.)*
*(Bündel N, 30 e → Vorgabe V17; 30 f entschieden 16.12.: KS4 → **E-271**.)*
*(Paket Spot Kern §27.31, 31 a entschieden 16.12.: AN3s → **E-272**.)*
*(Paket Spot Kern §27.31, 31 b entschieden 16.12.: S-b1 → **E-273**.)*
*(Paket Spot Kern §27.31, 31 c entschieden 16.12.: T-a → **E-274**.)*
*(Paket Spot Kern §27.31, 31 d entschieden 16.12.: D-a → **E-275**; dazu Nutzer-Eingang „Lage für alle Strategien“ für M/F.)*
*(Paket Spot Kern §27.31 geschlossen 16.12. (E-272–E-276); N geschlossen außer den F-Vermerken (E-263) → V16 Leistungsliste. Die Vorgaben V1–V18 und V20–V28 (§27.30/§27.31) gelten — zum Widerspruch gestellt, nicht widersprochen; V19 entfällt (E-273). Angelegt 16.12.: `Basisinfos/Leistungsliste.md`.)*
*(N taxativ abgeschlossen 16.12. außer den F-Vermerken — Restlücken V29–V40, Makrolage regional/global — **E-277**.)*

# E-264 · Tragende Komponenten: K reiht die neuen Kandidaten nach Ziel-Lücken, darin neue Information und Kombination zuerst (ZL1) (15.12.2026)

Nutzer 15.12.: *„ZL1 Ziel-Lücken“* · Vorlage §27.29 a (Voranalyse Scheideweg), dreimal unabhängig gegengeprüft · Anlass: E-263
(Nutzerhaltung *„Mein Problem ist noch immer der erste Punkt mit der Zielerreichung und tragenden Komponenten“*; Nutzer: *„Erst
Tragfähigkeit“*).

**Entschieden — ZL1 (von ZL1–ZL4, ZL0), wie empfohlen:**
- K reiht die **neuen** Kandidaten nach den **Zellen der Leistungsliste mit Ziel „Signal“**, für die noch kein Kandidat die ganze Kette
  bestanden hat — heute alle: Hebel Long, Hebel Short, Spot Kern (E-244, E-247, E-251); Spot Alt, sobald seine Zeile im Bündel N steht.
- Innerhalb einer Zelle Vorrang für **neue Information** (unabhängig von den ausgereizten Kurs- und Volumenmerkmalen) und **Kombination**
  (Nutzer 27.09.: *„Das System basiert grundsätzlich darauf, dass ein Beitrag selbst schwach ist, aber in Kombination der Effekt stärker ist.“*).
- Neu entwickelt **verblindet**, soweit verblindbar (E-200 A).
  *(Bestehende Regeln, nicht Teil von ZL1: Einstiegsmessungen nur bei neuer Information, E-156, beim Hebel zudem E-170 F-C; gemessen
  genau einmal, E-198; danach Bewährung, E-200 B; nicht verblindbare Ideen nach der Grenze in E-200 A: andere Assetklassen, Ereignisse,
  Prüfzeit.)*
- Höchstens **zwei** Forschungsvorhaben gleichzeitig (§20.6 Nr. 5, nur die Obergrenze; deren Folge „je Strang die Nr. 1 zuerst, F3 Hebel /
  F2 Spot“ ist offen bei K).

**Nicht gewählt:** ZL2 (erst ein Durchstich mit REGEL0 durch die neue Kette) · ZL3 (neue Information zuerst, ohne Bezug zu den Zellen) ·
ZL4 (nach der Bilanz der Seite) · ZL0 (K ohne Regel).

**Festgestellt in der Vorlage (Einordnung, nicht entschieden):**
- Die neue Kette sichert gegen vier der fünf Arten des Scheiterns ab (Kein Geld: E-262, Schritt 19, E-141 · Zu klein: E-257, E-223 · Maß
  falsch: E-257 · Bauform: E-262, E-225); gegen **„trug in der Wahl, hielt dann nicht“ nur teilweise** (ungesehene Bestätigung E-257,
  Bewährung E-200 B; kein Regime-Schutz im Urteil, MA5b nicht beschlossen).
- Mit den **vorhandenen** Kandidaten sagt die Kette sehr wahrscheinlich **nein**: der stärkste Hebel-Long-Kandidat ist REGEL0 (gesehen, R;
  nach E-258, dort Folgerung: Lauf A ohne Vorsprung, Menge *bestand*; unter der Auflösung des Kerns); Hebel Short hat keinen (2.696,
  E-253); Spot Kern wird nach dem Ereignis-Maßstab gemessen, unabhängige Fälle bringt erst die Prüfzeit (E-242). Tragend werden kann
  nur **Neues**; das ist Forschung mit offenem Ausgang. Was gilt, wenn nichts trägt, legt **H** fest (E-197: Mindestziel Dashboard mit Mail).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **Zwischen** den Zellen ist nichts entschieden. Vorschlag für K: **Hebel Long zuerst**, weil Spot erst umgesetzt wird, wenn der Hebel trägt
  (E-169 F2); das entscheidet K.
- Die Regel-3-Frage aus E-247 (Lesart) — ob ein Querschnitts-Fünftel (etwa `oi_aenderung`) beim Hebel als Sperre zulässig ist — bleibt
  **offen bei K** (§27.24, E-257).
- Marktlage-Ideen aus M tragen den Vermerk F-B und sind beim Hebel nur Information (E-170 F-B; Regel 3 nur, soweit daraus ein Asset-Rang
  würde) — ihre Stelle in K hängt an **F**.
- **Kombination** heißt in ZL1: mit neuer Information oder aus einem vorab begründeten Mechanismus (E1/E2, E-198). Maschinell gesuchte
  Kombination (E3) bleibt nach E-198 nur aufgeführt. Kombinationen aus einzeln Verworfenen nur mit Öffnung von E-156 (E-170 F-C, E-257).
  Ob die Anlage Kombinationen sieht, zeigt erst Form 3 der Formenprobe (2.677: bisher still blind).
- **W-XI** bleibt nach E-216 als erste Messung nach dem Grundsatz vorgelegt; es ist kursbasiert, also keine neue Information — ob es als
  eines der zwei Vorhaben zählt, entscheidet K.
- Nachteil, offen benannt: neue Informationsquellen sind wenige und brauchen teils Monate Sammlung.
- Die G7-Hinweise „0c und S7 < 24 h“ bleiben Eingang für K (E-216).
- REGEL0 bleibt bei **R** (E-199, E-216); ZL1 schließt einen späteren Durchstich nicht aus, macht ihn aber nicht zum Anfang von P3.
- Die Reihenfolge in P3 nach E-257 (zeitlicher Rechenweg → Selbsttest mit Formenprobe → erste Hebel-Messung) bleibt; ZL1 bestimmt nur,
  **welche** Kandidaten danach zuerst gemessen werden.
- Kosten sind **keine** Achse der Reihung (Regel 2; Einordnung 2.690 vom 30.09.: *Kosten nie in Bewertung oder Beitragsauswahl*).
- **Heute nichts:** keine Messung in P2 (E-216); K kommt am Ende von P2.

**Offen, je als eigene Frage:** 29 b (Machbarkeitszeile im Katalog vor der Vorabfestlegung) · 29 c (feste Kosten-Sperre vor dem Bau oder
Entscheidung bei der Freischaltung).

*Gegenprüfung der Vorlage (dreimal):* erster Entwurf (Tor vor jeder Messung) hätte nur gefiltert; Lenkung nach vier Achsen stützte sich
auf einen falsch gelesenen Beleg (48 h Ruhe ist ein Filter, kein Horizont), führte Kosten als Achse, las Regel 3 zu weit und war nicht
zählbar; Durchstich-Kandidat falsch zusammengesetzt (2.692 „beide oben“ = ema + volumenschub). Alles eingearbeitet; Berichtigung „0,62 Pp
auf der Quote“ → Vorsprung je Handel in E-262 und §27.27.

*Gegenprüfung E-264 (15.12.) eingearbeitet:* Regel-3-Frage richtig wiedergegeben (Querschnitts-Fünftel als Sperre) · Zitat 27.09.
wörtlich · Grenzen der Kombination (E-156, E-170 F-C, E-198, E-257, 2.677) · bestehende Regeln von ZL1 getrennt · „Einordnung“ statt
„Fakt“ · F-B statt Regel 3 · Grenze der Verblindung · W-XI · §20.6 nur Obergrenze · Rückverweise in E-156, E-170, E-198, E-199,
E-200, E-216, E-257, E-262, E-263.

**Kein Code geändert. Betrieb unverändert.**
*(29 b entschieden als **E-265** (MZ3b): Machbarkeitszeile vor jeder Messung, zwei Stopps, Ideen fallen nicht.)*
*(29 c entschieden als **E-266** (KB0): Kosten je Regel bei der Freischaltung; zuerst ein valider Einstieg.)*
*(Nachtrag 16.12., Lesart: Spot Alt Führung und Ausstieg zählen im Zielbild mit Vorbehalt (Altbefund), bleiben aber Ziel-Lücken, bis P3 sie bestätigt; Einstieg und Meiden ebenso — **E-267**.)*

*(**E-283** (16.12.): Marktlage-Ideen M-a bis M-d, K29/K40/K42 eingeordnet (Ereignis-Kandidat, Risiko-Kandidat oder Information), Reihung weiter in K.)*

# E-265 · Tragende Komponenten: Machbarkeitszeile als Inhalt der Vorprüfung, kein Messen bei zu wenig Blöcken oder klar zu grober Auflösung (MZ3b) (16.12.2026)

Nutzer 16.12.: *„MZ3b beide Stopps“* · Vorlage §27.29, Abschnitt 29 b (zweimal unabhängig gegengeprüft, einmal umgebaut) · Anlass: E-263
(*„erst gebaut wenn es sinn ergiebt“*), E-264 (K reiht nach Ziel-Lücken, höchstens zwei Vorhaben).

**Entschieden — MZ3b (von MZ3b, MZ1, MZ2, MZ4, MZ0), wie empfohlen:**
- Jede neue Idee bekommt vor der Messung eine **Machbarkeitszeile** als erster, **ergebnisfreier** Teil der **Vorprüfung** aus E-257 —
  nur Zahlen, nie ein Regelergebnis (die Arbeitsregel E-174, Vorprüfung mit vorab bestimmter Abbruchregel vor langen Läufen, bleibt
  unberührt):
  1. **Blöcke** je Urteilsfenster und Menge (Kern, gepoolt), beide Zählweisen (Tage mit Fällen, Kalenderblöcke mit Fall), bis der Bau
     nach E-257 die Zählung für Regeln in der Zeit festlegt;
  2. Verteilung der Fälle in **relativer Zeit** und je **Marktlage als verblindete Kennung**;
  3. Fälle der Prüfzeit nur **hochgerechnet** aus der Rate vor dem 01.12.;
  4. **Ausstieg** festgelegt (bei Einstiegsregeln, E-225; sonst „entfällt“);
  5. **Daten** kostenfrei, Bedingungen geprüft, am NB vorhanden oder anbindbar;
  6. grobe **Auflösung** aus Blockzahl und Streuung der Zielgröße, ohne Regelergebnis (Muster E-145).
- **Zwei Stopps:** nicht gemessen wird, wenn (1) unter **20 Blöcken** liegt **oder** (6) mindestens **doppelt so groß** ist wie die
  relevante Größe (E-257). Dazwischen wird gemessen, mit Hinweis *„knapp auflösbar“*. Die relevante Größe wird mit der Zeile festgelegt,
  vor jedem Blick.
- Der **Faktor 2** ist ein Startwert und wird im Bau geeicht; der Stopp bei (1) wirkt erst, wenn die Blockzählung für Regeln in der Zeit
  feststeht (offen im Bau nach E-257) — bis dahin beide Zahlen als Auskunft.
- Die Idee **fällt nicht**: sie wird registriert als *„ungemessen — nicht auflösbar bis …“* mit Auslöser und
  **Lösungsweg** (Zusammenlegen über Assets oder Klassen, andere Märkte, Ereignis-Stufe, längere Sammlung — neue Fälle ab 01.12. dienen
  nur dem einen Bestätigungstest).
- Für Zellen mit **Ereignis-Maßstab** (Spot Kern, E-242) ist die Zeile nur Auskunft.

**Nicht gewählt:** MZ1 (Stopp nur bei der Blockzahl) · MZ2 (nur Auskunft) · MZ4 (erwartete Wirkung als Schwelle) · MZ0 (keine Zeile).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- Beide Stopps sind **vorgezogene** bestehende Regeln — 20 Blöcke aus der Messnorm, Auflösung vor dem Urteil aus Pflichtablauf Schritt 25
  und E-257 („blind“ unter 80 % Fundquote bei der relevanten Größe). Der Selbsttest bleibt das Maß; die Zeile ersetzt ihn nicht.
- Eichung des Faktors am Abstand zwischen grober Schätzung und Selbsttest (Kern: geplant 0,62 Pp, im
  — nicht sauberen — Selbsttest des Vorläufers L-2 1,0 Pp, §27.24). Er ist eine Sicherheitsspanne für eine Schätzung, kein Urteil über
  die Idee.
- ⚠️ **Am Kern greift Stopp (6) nicht** (berichtigt nach der Gegenprüfung): ein REGEL0-großer Effekt (≈ 0,55 %) gegen eine Auflösung von
  0,62–1,0 Pp ist Faktor ≈ 1,1–1,8, also unter 2 — der Kern wäre *„knapp auflösbar“* und würde gemessen. Die Vorlage hatte behauptet,
  MZ3b fange diesen Fall ab; das stimmt nicht. Stopp (6) fängt nur **klar** zu grobe Fälle ab; der Hinweis „knapp“ macht den Fall des
  Kerns sichtbar, verhindert ihn nicht. Der Nutzer ist darauf hingewiesen.
- **Wann:** in K nur aus der Datenlage der Quelle (wie E-198 „Daten und Zeitraum“: Tage mit Daten, Zahl der Termine), ohne Blick in die
  Werte und ohne eine Regel laufen zu lassen — Blockzahl als Voranalyse wie bei R (E-216). Die Fälle einer Regel erst nach ihrer
  verblindeten Entwicklung (E-200 A), nur als Zahlen, keine Listen mit Datum (Muster E-258).
- Jahre und Halbjahre bleiben Pflichtauskunft der **Messung** (E-257), nicht der Zeile.
- „Ungemessen — nicht auflösbar bis …“ ist **kein** Befund „trägt nicht“: Vorgabe *„kein Beitrag fällt ohne Lösungssuche“*.
- Das findet nichts — es verhindert Vorhaben, die nach eigener Norm leer ausgehen müssen. Gerade neue Information hat oft wenig Historie;
  viele Ideen werden zunächst als „noch nicht messbar“ dastehen.
- **Heute nichts** außer der Regel; gezählt wird frühestens in K, gemessen in P3.

**Offen, als eigene Frage:** 29 c (Kosten vor dem Bau).

*Gegenprüfung der Vorlage (zweimal):* Blockzählung für Regeln in der Zeit offen · Sperre hätte Ereignis-Zellen getroffen · Jahre/Halbjahre
und Prüfzeit-Fälle hätten E-200 verletzt · Zählen in K nur aus der Datenlage · „blind“ ist nicht „kein Befund“ · MZ3 zunächst unfair
dargestellt, als MZ3b mit Spielraum zur Empfehlung · „anderes Messfenster“ als Lösungsweg gestrichen (beim Hebel bleibt der Block 15 T bis
H = 5 T; E-225) · Regime-Abdeckung als verblindete Kennung.

*Gegenprüfung E-265 (16.12.) eingearbeitet:* Verhältnis zu E-174 · Kern-Fall unter Faktor 2 offen benannt · Startwert und
Blockzählung unter „Entschieden“ · E-198 „Daten“ statt „Ergebnisse“ · relevante Größe vor dem Blick · Rückverweise in E-145, E-174,
E-198, E-242, E-257, E-264.

**Kein Code geändert. Betrieb unverändert.**
*(29 c entschieden als **E-266** (KB0); §27.29 damit abgeschlossen.)*
*(Nachtrag 16.12.: für lange Spot-Alt-Typen zählt die Machbarkeitszeile effektiv unabhängige Stichtage statt Blöcke, Stopp gilt sofort — **E-268**.)*

# E-266 · Tragende Komponenten: Kosten vor der Mail bleiben eine Entscheidung je Regel bei der Freischaltung (KB0) — zuerst braucht es einen validen Einstieg (16.12.2026)

Nutzer 16.12.: *„denke eher KB0 - hierfür brauchen wir einen validen einstieg, das liefert Regel0 aktuell nicht.“* · Vorlage §27.29,
Abschnitt 29 c (zweimal unabhängig gegengeprüft, Kriterium umgebaut) · Empfehlung war KB1.

**Entschieden — KB0 (von KB1, KB4, KB2, KB3, KB5, KB0), abweichend von der Empfehlung:**
- Es gibt **keine feste Folge** aus den Kosten. Die Kostenzeile steht wie nach E-262 in der Pflichtauskunft und in der Vorlage zur
  Freischaltung; der Nutzer entscheidet **je Regel**.
- **Begründung des Nutzers (wörtlich oben):** die Kostenfrage stellt sich erst, wenn es einen **validen Einstieg** gibt — und den liefert
  REGEL0 heute nicht.

**Nicht gewählt:** KB1 (keine Mail, mitschreiben, Lösungsweg, Wiedervorlage) · KB4 (Mail mit Kostenzeile, Entscheidung je Handel) · KB2
(harte Sperre) · KB3 (Sperre mit Band) · KB5 (freischalten ohne Hebel).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- E-262 gilt unverändert: Freigabe brutto als Punktwert, Kosten als eigene, nachgelagerte Zeile; NF4 bleibt abgewählt. Regel 2 bleibt
  unberührt.
- Die Vorlage zur Freischaltung soll dafür **netto je Handel ohne Hebel** zeigen (Vorschlag aus 29 c, Festlegung im Messplan P3) (mittleres Ergebnis je Handel in % des Positionswerts minus
  Bitpanda-Kosten 0,30 % + 0,18 % je Tag, auf dem ungesehenen Fenster, Kern und gepoolt) neben dem Konto mit Hebel — als **Auskunft**,
  damit die Entscheidung je Regel eine Grundlage hat. Die Definition aus 29 c wird so weiterverwendet, ohne Folge. Abweichung offen:
  E-262 rechnet „im selben Fenster wie das Urteil“, 29 c auf dem „ungesehenen Fenster“ — im Messplan P3 abzugleichen.
- Was mit einer **nicht freigeschalteten** Regel geschieht (mitschreiben, Lösungsweg, Wiedervorlage), wird je Fall in der Vorlage zur
  Freischaltung vorgeschlagen; eine feste Regel dafür gibt es nicht. Für Ideen, die gar nicht gemessen werden, gilt E-265
  („ungemessen — nicht auflösbar bis …“ mit Lösungsweg).
- Die Nutzerbegründung bestätigt die Einordnung aus §27.29: **zuerst der Einstieg** (Ziel-Lücken nach E-264, neue Kandidaten), die Kosten
  danach. REGEL0 bleibt bei R (E-199, E-216).
- Spot-Kosten: keine Entscheidung (Regel 2; Nutzer 25.10., Nachtrag zu E-146; Lesart in E-242: Gebühren nachgelagert); bei Bedarf im
  Bündel N mit der Zeile Spot Alt.
- **Heute nichts.**

**Damit ist §27.29 abgeschlossen** (29 a = E-264, 29 b = E-265, 29 c = E-266). Weiter nach E-263: das Bündel N.

*Gegenprüfung E-266 (16.12.) eingearbeitet:* Beleg Spot-Kosten (E-242/E-146 statt E-243, auch in 29 c) · „netto je Handel ohne Hebel“
als Lesart, auch in Nachträgen und Arbeitsstand · Fenster-Abweichung zu E-262 offen · Nachtrag E-199 auf die Nutzerhaltung für R · §27.29-Kopf
und E-263 ergänzt.

**Kein Code geändert. Betrieb unverändert.**
*(Begründung des Nutzers nachgereicht 16.12.: *„Meine Meinung hat einen grund, da diese ansclägt wenn der breite markt kurz anestiegen ist, bisher waren diese Einstiege meines erachtens nur blinde Einstiege nach dieser Regel und hätten kaum etwas gebracht.“* — für R festgehalten, Nachtrag in E-199.)*

# E-267 · Bündel N, 30 a: die laufenden Spot-Alt-Regeln sind Altbefund mit Vorbehalt und werden in P3 nachgeprüft (HA1) (16.12.2026)

Nutzer 16.12.: *„HA1 Altbefund + P3“* · Vorlage §27.30, Abschnitt 30 a (dreimal unabhängig gegengeprüft) · Empfehlung war HA1.

**Anlass (Fund der Vorlage):** Mitnahme ×3 (Spot-B1), Upbit-Verkauf (Spot-B3) und Abbau unteres Fünftel (Spot-B4) sind im Oktober 2026
nach **eigenen Vorab-Messplänen** gemessen (Spot §31, §38, §39.6, §42.2, §43), **nicht nach der Messnorm**. Nach der Messnorm wären
Mitnahme und Abbau gar nicht messbar (Block `max(15, 3 × H)` = 1.095 T bei 12 M; ab 2024 kein ganzer Block, nötig 20), Upbit hat zu wenig
Fälle (32). E-223 erlaubt „Signal“ als Heute-Stufe nur nach Messnorm.

**Entschieden — HA1 (von HA1, HA2, HA3, HA4, HA5):**
- **Heute-Stufe** „**Signal (Altbefund)**“ für Mitnahme ×3 und Abbau unteres Fünftel, „**Signal (Altbefund, selten)**“ für den
  Upbit-Verkauf (gegen BTC belegt, in Dollar knapp) — jeweils mit **Geltungsbereich** (ab 2024, gepoolt; Mitnahme und Abbau auf dem
  Watchlist-Universum ohne Kern, Abbau Stichtage 02/2024–09/2025, Upbit auf den Upbit-KRW-Listings von Binance-Coins) und dem Satz *„nach eigenem Vorab-Messplan Okt.
  2026, nicht nach Messnorm“*.
- **Nachprüfung im Messplan P3** nach dem Prüfmaßstab aus 30 b; jede Nachprüfung **reproduziert zuerst** den Altbefund (R-R11).
- **Ausnahme von E-223**, offen ausgewiesen: es ist eine **Kennzeichnung**, keine niedrigere Hürde (E-257: keine eigene, weichere Stufe;
  Vorbild „Signal (Ereignis)“ mit eigenem Maßstab, E-242) — gilt nur für Spot-B1/-B3/-B4; keine Stufe für neue Regeln.
- **Wirkung (HA1):** die Mails laufen unverändert; das Zielbild zählt die Regeln mit sichtbarem Vorbehalt.

**Nicht gewählt:** HA2 (Bewertung bis zur Nachprüfung, Mails nur mit Ausgabeort-Ausnahme) · HA3 (Altbefund ohne Nachprüfung) · HA4
(aussetzen) · HA5 (je Regel verschieden).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- Wo der Vorbehalt in Mail, Statusseite und Reiter erscheint, wird beim Bau (P3) festgelegt — **heute keine Änderung am Code**.
- *Lesart, widersprechbar:* Führung und Ausstieg zählen im Zielbild mit sichtbarem Vorbehalt; im Sinn von E-264 bleiben sie
  **Ziel-Lücken**, bis P3 die Altbefunde bestätigt — ob K dort neue Kandidaten sucht, entscheidet K. Einstieg und Meiden sind Ziel-Lücken,
  sofern die Ziel-Stufe der Zeile (V3) bestätigt wird. Hält ein Altbefund in P3 nicht, kommt die Regel als Vorlage zurück (Rücksprache
  vor dem Entfernen) — nicht automatisch.
- Die Mitnahme wird schwächer (2025 +3,3 Pp, Klasse M +1,2 Pp); das ist Auskunft für P3, kein Auslöser.
- E-257 („nie rückwirkend“) gilt für den Hebel; für Spot wird es hier **sinngemäß** angewendet.
- **Heute nichts.** Weiter mit 30 b (Prüfmaßstab für Spot-Alt-Regeln, auch für lange Horizonte).

*Gegenprüfung E-267 (16.12.) eingearbeitet:* Wirkung „Mails unverändert“ unter Entschieden · Stufe nur für die drei Altregeln · Stichtage Abbau · Ziel-Lücke als Lesart nach E-264 (bleibt Lücke bis P3) · Nachträge E-91 (alle drei) und E-221.

**Kein Code geändert. Betrieb unverändert.**
*(30 b entschieden 16.12.: PB1 → **E-268** — Abbau lang-welches, Mitnahme lang-wann, Upbit selten.)*

# E-268 · Bündel N, 30 b: Spot-Alt-Regeln werden nach einem festen Maßstab je Regeltyp geprüft, auch bei langem Horizont (PB1) (16.12.2026)

Nutzer 16.12.: *„PB1 Maßstab je Typ“* · Vorlage §27.30, Abschnitt 30 b (zweimal unabhängig gegengeprüft) · Empfehlung war PB1.

**Anlass:** Die Messnorm kann lange Horizonte nie urteilen (≥ 20 Blöcke zu `3 × H`, `messnorm.py` Z. 689, 826; bei 12 M ab 2019 zwei bis
drei Blöcke, schon 90 T unter 20). E-267 verlangt die Nachprüfung der Altbefunde nach dem Maßstab aus 30 b.

**Entschieden — PB1 (von PB1, PB2, PB3, PB4, PB5, PB0):** fester Maßstab je Regeltyp, als Spot-Alt-Teil des Maßstab-Registers (E-257).

| Typ | erkannt an | Maßstab |
|---|---|---|
| kurz | Messnorm hat ≥ 20 Blöcke | **Messnorm**, Querschnitt bei *welches*, in der Zeit bei *wann* (E-257) |
| lang — welches | < 20 Blöcke wegen des Horizonts; fragt, welche Bestände | **Querschnitt je Stichtag** und Klasse gegen gleich große Zufallsauswahl, **beständige Nullwelt** (Muster Abbau, Spot §43.2, §51.10) |
| lang — wann | < 20 Blöcke wegen des Horizonts; fragt, wann verkauft wird | **in der Zeit, gepaart** gegen Halten derselben Position; Nullwelt zufälliger Verkaufstag mit erhaltener Ballung (Tagesblock statt Zufallsstunde), beständig über die Stichtage; die Paarung nimmt die gemeinsame Kursbewegung heraus (Methodik Z. 1576), die Überlappung trägt die beständige Nullwelt |
| selten | < 20 Blöcke wegen zu weniger Fälle | **Ereignis-Maßstab** nach E-242/E-243 (Paar-Nullwelt, Rang urteilt) |

- **Für alle langen:** Selbsttest vor dem ersten Blick (≥ 1.000 Ziehungen, Soll aus der Stufung, Pflanzung als Auflösungskurve, Formenprobe
  Form 2 „nur ein Regime“, E-257); Pflichtauskunft je Jahr, Halbjahr, Regime, Klasse; **ein** Bestätigungstest auf dem ersten ungesehenen
  12-M-Fenster (E-200, frühestens 12/2027).
- **Riegel 1 — Horizont:** steht mit der Hypothese fest, fachlich begründet, **vor** der Typbestimmung; ihn zu ändern, um den Typ zu
  wechseln, ist unzulässig (R-R11).
- **Riegel 2 — Zählung:** die Machbarkeitszeile (E-265) zählt für lange Typen **effektiv unabhängige Stichtage** (Stichtage × Abstand ÷ H)
  und je Stichtag und Klasse eine Mindestzahl Coins; Stopp (6) rechnet mit der effektiven Zahl; Hürde vor dem Blick ist die
  Fehlalarmquote des Selbsttests; Mindestzahlen im Selbsttest geeicht, nicht gesetzt; der Stopp gilt sofort.
- **Zuordnung mechanisch** (Horizont + Frage *welches/wann* + Machbarkeitszeile), verblindet, vor dem Blick committet; Liste geschlossen,
  Änderung nur per Vorlage und Nutzer-Ja — **nicht MA4**.
- **Offen benannt:** ein langer Beleg sagt „besser als Zufall am selben Stichtag bzw. als Halten derselben Position“, nicht „hält über
  Marktphasen“ (ab 2024 rund 1,7 unabhängige Jahre) — er ist **weicher** als ein Messnorm-Urteil. Wie er heißen darf: **30 b2**. Zwei
  neue Rechenwege mit eigenem Selbsttest; das Register wird in P3 gebaut.

**Nicht gewählt:** PB2 (nur Messnorm — lange Regeln nie prüfbar) · PB3 (kürzerer Horizont als Stellvertreter) · PB4 (nur vorwärts) · PB5
(Rang des Endvermögens mit Positivkontrolle) · PB0 (offen bis P3).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- Für die Altbefunde aus E-267: Abbau → *lang-welches*; Mitnahme → *lang-wann*; Upbit-Verkauf → *selten*. Die Nachprüfung in P3
  reproduziert zuerst ihren alten Messplan (R-R11), dann den Maßstab dieses Typs. *Vermutung, nicht gemessen:* das Band der Mitnahme war zu
  eng (Blöcke zu 3 Starttagen bei 365 T, keine beständige Nullwelt).
- *Lesart, widersprechbar:* W-XI (E-193) ist beim Bau einem Typ zuzuordnen. Sein Prüfweg Q5 (Rang des Endvermögens — Muster des hier
  nicht gewählten PB5) und der Typ-Maßstab nach E-268 stehen nebeneinander; welcher urteilt, entscheidet eine eigene Vorlage, bis dahin
  gilt E-193.
- E-265 bekommt für lange Typen die Zählung aus Riegel 2; für kurze gilt es unverändert. *Lesart:* für seltene gilt wie bei Spot Kern nur
  Auskunft (E-265, letzter Punkt). *Lesart zu „der Stopp gilt sofort“:* für lange Typen wird nicht auf die offene Blockzählung aus E-265
  gewartet.
- Das Register wird in P3 gebaut (E-257); bis dahin steht dieser Teil hier und in §27.30.
- **Heute nichts.** Weiter mit 30 b2 (Stufe eines langen Belegs).

*Gegenprüfung E-268 (16.12.) eingearbeitet:* W-XI/Q5 als Lesart (Q5 = Muster des abgewählten PB5; welcher urteilt, eigene Vorlage) ·
Tabelle vollständig (Ballung, Paarung, Paar-Nullwelt) · zwei neue Rechenwege · E-265 für seltene und „Stopp sofort“ als Lesart.

**Kein Code geändert. Betrieb unverändert.**
*(30 b2 entschieden 16.12.: ST5 → **E-269** — „Signal (lang, in Bewährung)“ nach E-200 B, nach bestandenem Test „Signal (lang)“.)*

# E-269 · Bündel N, 30 b2: eine neue lange Spot-Alt-Regel löst vor ihrem Bestätigungstest als „Signal (lang, in Bewährung)“ aus (ST5) (16.12.2026)

Nutzer 16.12.: *„ST5 in Bewährung“* · Vorlage §27.30, Abschnitt 30 b2 (zweimal unabhängig gegengeprüft; Empfehlung nach der Gegenprüfung
von ST1 auf ST5 geändert) · Empfehlung war ST5.

**Vorgabe (nicht gefragt):** nach bestandenem Bestätigungstest auf dem ersten ungesehenen 12-M-Fenster (frühestens 12/2027, hergeleitet aus
E-200) heißt eine lange Regel **„Signal (lang)“** (E-257 *„einmal ungesehen bestätigt“* gilt sinngemäß (E-267); E-268 legt den einen Test fest) — weicher als ein
Messnorm-Signal, und das steht in jeder Mail.

**Entschieden — ST5 (von ST5, ST1, ST2, ST3, ST4):**
- Zwischen bestandenem Maßstab (E-268) und Bestätigungstest heißt eine lange Spot-Alt-Regel **„Signal (lang, in Bewährung)“** und darf —
  nach deiner Freischaltung (E-266) — selbst eine Handlungsmail auslösen.
- **Bewährung nach E-200 B:** vorab ein Erwartungsband aus der Messung, ein **Stoppkriterium** (klar darunter → zurückstufen auf
  Bewertung), monatliche Zwischenstände auf der Statusseite, Zwischenbilanz Mitte 2027 mit kürzeren Zwischengrößen (*z. B. 20 T gegen gleich
  große Zufallsauswahl*) — *„früh widerlegen ja, früh beweisen nein“*.
- **Wen es betrifft:** neue lange Regeln (lang-welches, lang-wann) und Mitnahme und Abbau **nach** ihrer Nachprüfung in P3; bis dahin gilt
  E-267. Der Upbit-Verkauf (Typ selten) folgt dem Ereignis-Maßstab (E-242) und ist nicht betroffen.

**Nicht gewählt:** ST1 (Bewertung bis zum Test — Wartefrist bis 12/2027 gegen E-200 B) · ST2 (gleich „Signal (lang)“ ohne Bewährung) · ST3
(höchstens Bewertung) · ST4 (je Regel bei der Freischaltung).

**Offen benannt:** die Regel löst aus, **bevor** ungesehene Daten sie bestätigt haben — die Lage, in der bisher Befunde *„trug in der Wahl,
hielt dann nicht“* (§27.29, Art 3). Der Schutz ist das Stoppkriterium; es greift erst nach einigen Monaten.

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- Erwartungsband, Stoppkriterium (Zahl der Blöcke bzw. Monate) und Zwischengrößen werden je Regel **vor der Freischaltung** aus der Messung
  festgelegt (Messplan P3), nicht danach.
- Praktisch werden neue Spot-Regeln erst umgesetzt, wenn der Hebel trägt (E-169 F2, Vorgabe V9); bis dahin betrifft E-269 vor allem
  Mitnahme und Abbau nach ihrer Nachprüfung.
- **Heute nichts.** Weiter mit 30 c (Ort der fertigen Leistungsliste).

**Kein Code geändert. Betrieb unverändert.**

# E-270 · Bündel N, 30 d (Frage 10): der Erlös eines K1/K2-Teilverkaufs wird entnommen — Wiedereinstieg offen, BTC-Ausstieg offen, Tausch in EURCV als Weg (RE2) (16.12.2026)

Nutzer 16.12.: *„ja eher RE2 - ob eine Reinvestition erfolgt ist meiner meinung nach offen da ein zyklus ca 4 jahre dauert bei spot.
Wichtig ist nur, dass bei btc u.U. ein vollständiger Verkauf / swap offen ist. Berücksichtige auch, dass in Ö noch swaps noch keine Steuer
auslösen und somit eine Möglichkeit bietet Verluste erst bei Verkauf zu realisieren aber in unserer Strategie genutzt werden kann.“* ·
Vorlage §27.30, Abschnitt 30 d (dreimal unabhängig gegengeprüft; Empfehlung zuletzt RE2).

**Entschieden — RE2 (von RE2, RE1, RE6, RE0, RE4, RE5, RE7; Nutzer: „eher“ — mit leichtem Vorbehalt):**
- Der Erlös eines K1- (BTC) oder K2-Teilverkaufs (ETH, SOL) gilt als **Entnahme**: **kein Rückkauf-Hinweis** (der Rückkauf-Teil aus E-69
  kommt nicht); die Mail nennt die Zahlen **mit Entnahme** (BTC K1 bis 0,66 bei langen Starts, ab 2021 ≈ 1,00; ETH/SOL K2 0,92–1,09) und
  sagt, dass der BTC-Hinweis bei langen Starts eine **Gewinnsicherung mit Preis** ist.
- **Wiedereinstieg offen (Nutzer):** ob und wann das Geld wieder hineingeht, ist **keine feste Regel** — ein Spot-Zyklus dauert rund vier
  Jahre. Eine Reinvestition ist damit weder verboten noch vorgesehen; sie ist eine eigene, spätere Frage.
- **BTC — vollständiger Verkauf oder Tausch offen (Nutzer):** bei BTC bleibt *„u. U. ein vollständiger Verkauf / swap“* möglich — nicht
  nur je ein Zehntel. Das ist eine **offene Leistung** der Zelle Spot Kern Führung/Ausstieg, nicht entschieden.
- **Tausch statt Verkauf (Nutzerangabe):** in Österreich lösen **Tausche** (Krypto gegen Krypto, auch in einen Stablecoin wie EURCV)
  derzeit **keine Steuer** aus; ein Verlust wird erst beim **Verkauf in Fiat** realisiert. Das soll in der Strategie **genutzt** werden
  können: die Entnahme darf ein Tausch in EURCV sein — wie schon bei den Spot-Alt-Mails (E-122: *„verkaufen oder in EURCV tauschen“*;
  E-126: Krypto→Krypto-Tausch laut Bitpanda-FAQ *„tax-free at execution“*).

**Nicht gewählt:** RE1 (Rückkauf in der Zone für alle) · RE6 (BTC Rückkauf, ETH/SOL Entnahme) · RE0 (E-237 neu öffnen) · RE4 (Topf am
Boden) · RE5 (je Fall) · RE7 (K2-Erlös nach BTC).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **Steuer bleibt nachgelagert** (Regel 2): sie geht nicht in Bewertung oder Prüfmaßstab; sie bestimmt nur den **Weg der Ausführung**
  (verkaufen oder tauschen) und steht als Auskunft in der Mail. Die Rechtslage prüfe ich nicht; maßgeblich ist deine Angabe — ändert sie
  sich, ändert sich nur der Weg, nicht die Regel. *Lesart:* „in unserer Strategie genutzt“ heißt hier nur der Weg der Ausführung; eine
  weitergehende Nutzung (z. B. der Zeitpunkt, an dem ein Verlust realisiert wird, beim Alt-Abbau) wäre eine neue Regel → K.
- **Prüfmaßstab K1/K2:** gegen Halten **mit Entnahme** (Rest + Entnommenes ÷ Halten, Wert) — damit ist der Punkt „Prüfmaßstab K1/K2“ der
  Rest-Liste festgelegt — für die Zehntel-Hinweise; ein BTC-Vollausstieg (offen) bräuchte einen eigenen Maßstab. Die Ausgestaltung kommt
  in den Messplan P3. Ein Tausch in EURCV zählt dabei wie entnommenes Geld in Dollar/Euro.
- **Paket Spot Kern:** Töpfe — der Erlös geht **vorerst** in keinen Topf (RE4 nicht gewählt); eine spätere Reinvestition, auch über einen Topf, bleibt mit
  dem Wiedereinstieg offen; Ziel-Stufe des Rückkaufs — entfällt; „K1/K2 gegen die
  Bänder“ und „bleibt 70/20/10 Ziel“ bleiben offen: eine Entnahme verschiebt das Verhältnis, der laufende Ausgleich über die Raten (E-69)
  kauft langsam nach — ungemessen.
- Die offene BTC-Leistung (vollständiger Ausstieg) und die Reinvestition kommen ins Paket Spot Kern bzw. — als neue Regel — zu K.
- **Heute nichts.**

**Kein Code geändert. Betrieb unverändert.**

*Gegenprüfung 16.12.:* treu, Zitate E-122/E-126 wörtlich; eingearbeitet: „eher“ als Vorbehalt, Lesart Steuer (nur Weg; Verlust-Zeitpunkt wäre neue Regel → K), Prüfmaßstab nur für Zehntel-Hinweise, Topf „vorerst“, Nachtrag E-237 mit „Wiedereinstieg offen“.
*(Nachtrag: Tauschweg erscheint auch im Fakten-Zusatz der Z-3-Mail — **E-271**.)*

# E-271 · Bündel N, 30 f: Kapitalschutz S-5 geht im Platz „Risiko quer“ auf, füllen darf ihn nur eine gemessene Regel; die Z-3-Mail bekommt einen Fakten-Zusatz (KS4) (16.12.2026)

Nutzer 16.12.: *„KS4 Platz + Fakten“* · Vorlage §27.30, Abschnitt 30 f (zweimal unabhängig gegengeprüft).

**Entschieden — KS4 (von KS4, KS3, KS5, KS0, KS1, KS2):**
- **S-5 wird Inhalt des bestehenden Platzes „Risiko quer“** (E-221: Z-3, W-IV). Füllen darf ihn **nur eine Regel, die nach ihrem Maßstab
  trägt** (Maßstab-Register E-257; Spot Alt E-268). Kandidaten: im Hebel **W-IV** (E-196, E-247; Betrieb bräuchte eine Änderung von F-B); im Spot heute **keiner** — eine
  messbare Drawdown-Regel wäre ein neuer Kandidat bei K, gemessen gegen Halten mit Entnahme (E-270).
- **Ein Kursverlust allein löst nichts aus.** Z-3 bleibt Alarm, unverändert (RG-6, E-210); die Handlung liegt beim Nutzer.
- **Fakten-Zusatz in der Z-3-Mail** (ohne Handlungsempfehlung): Anteile je Zeile (Hebel, Kern, Alt, Wertpapiere), offener Hebel,
  EURCV-Anteil, Tauschweg (E-270) und das Lagebild M. Gebaut in P3 (E-206); bis dahin bleibt die Mail wie heute.
- **Regelwerksmanual §10:** S-5 von „aktiv“ auf „nicht gebaut — Platz Risiko quer (E-271)“ berichtigt; Z-3-Zeile mit Verweis.

**Nicht gewählt:** KS3 (ohne Fakten-Zusatz) · KS5 (Schutz als Gewicht) · KS0 (S-5 streichen) · KS1 (Tausch-Hinweis in der Z-3-Mail) ·
KS2 (automatisch defensiv — fachlich ausgeschlossen: keine Handels-API; dazu ungemessen, gegen die Bodenlogik, nahe an F-B).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- Die Z-3-Mail bleibt ein **Alarm ohne eigene Handlung**; das bleibt eine benannte **Spannung** zu *„jede Mail eine Handlung“* (E-210; die
  Handlung ist die des Nutzers).
- Eine Schutz-Regel im Spot müsste die **Bodenlogik** (E-231, E-233: Pause-Raten am Boden einsetzen) berücksichtigen — eine
  Drawdown-Regel, die Cash aufbaut, wo Spot Kern kauft, wäre gegen diese Logik zu messen, nicht neben ihr.
- Der Fakten-Zusatz ist **Information als Zusatz einer Handlung** (Alarm), nicht Information allein.
- **S-1 bis S-4 geprüft (16.12., wie in der Vorlage zugesagt):** Sie stehen in `Basisinfos/config.yaml` Abschnitt `strategien` (alle
  `aktiv: true`), und `agent/krypto/pipeline.py` Z. 712 sowie `agent/krypto/marktscan.py` Z. 768 reichen die Namen der aktiven Einträge
  an die **alte KI-Analyse** weiter. Das gilt auch für **S-5**: dort steht `aktiv: true` mit *„automatisch aktiv bei Drawdown-Limit“* —
  die alte KI bekommt also „Kapitalschutz“ als verfügbare Strategie genannt, obwohl nichts davon gebaut ist. **Nicht geändert:** das wäre
  eine Betriebsänderung am NB (Bündelung, Rücksprache vor dem Entfernen); Vermerk für das nächste NB-Bündel bzw. P3. Der Status von
  S-1 bis S-4 im Manual bleibt, er beschreibt die alte KI-Analyse.
- **Heute nichts** außer der Berichtigung des Manuals.

**Kein Code geändert. Betrieb unverändert.**

*Gegenprüfung 16.12.:* treu, nichts Unvorgelegtes, Nachträge richtig platziert; eingearbeitet: Maßstab-Register E-257 statt nur E-268, „Spannung“ statt „Ausnahme“ (E-210), KS2-Gründe vollständig, Zusage S-1 bis S-4 eingelöst (Fund: config `strategien` S-5 `aktiv: true` geht an die alte KI-Analyse).
*(Nachtrag 16.12.: Z-3 Information, Handlung „Bestand und offene Hebel prüfen“ — Spannung gemildert, nicht aufgelöst, V31 — **E-277**.)*

*(**E-284** (17.12.): der Platz „Risiko quer“ darf im Hebel von W-IV gefüllt werden, sobald es trägt (F-B für die Risikoseite geändert).)*

# E-272 · Paket Spot Kern, 31 a: die Pause des bedingten Sparplans hängt an q und bleibt still bis zur Freigabe (AN3s) (16.12.2026)

Nutzer 16.12.: *„AN3s q, still“* · Vorlage §27.31, Abschnitt 31 a (dreimal unabhängig gegengeprüft; AN3 war seit §27.13 b nur Vorschlag).

**Entschieden — AN3s (von AN3s, AN3, AN1, P0, AN5):**
- **Maß der Pause = q** (E-64). Die Schwelle ist **Messung**: Vorabfestlegung im Messplan P3, gemessen nach **W7 F** (E-243: nicht weniger
  Einheiten als DCA mit gleichem Kapital).
- **Still bis zur Freigabe:** Bis W7 F die Pause freigibt, kommt **keine Pause-Mail**; der Sparplan läuft als DCA. Die Pause steht nur als
  Auskunft auf der Statusseite („q-Pause wäre jetzt aktiv“). Am Boden gilt unverändert, was entschieden ist: Zone, Bestätigung, Zusatzgeld
  (E-229, E-233–E-235).
- **„Hängt an F“ entfällt** für das Pause-Maß der Zeile Spot Kern.

**Nicht gewählt:** AN3 (Pause-Hinweis sofort, mit Vorbehalt) · AN1 (Kryptophase, hängt an F) · P0 (keine Pause, E-227 zurücknehmen) ·
AN5 (feste Dollargrenze); AN2/AN4/AN6 waren nur als belegt mangelhaft genannt.

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- *Lesart:* auch die Schwelle der **Wiederaufnahme** ist Messung im Messplan P3; 2024/25 sind schon angesehen — das gehört als
  Kontaminationsvermerk in die Vorabfestlegung.
- **Abweichung von E-228 für die Pause:** E-228 schickt die Wechselmail „ohnehin als Hinweis mit Vorbehalt“; für „aussetzen“ und
  „wieder aufnehmen“ gilt das bis zur Freigabe **nicht**. Für „Maximum“ am Boden und den Zusatz „einsetzen“ bleibt E-228 unverändert —
  da das „Maximum“ zur Gruppe der Pause-Raten gehört (E-243) und vor der Freigabe keine Pause-Raten entstehen, trägt die Wechselmail
  „Maximum“ bis dahin praktisch nur den Zusatz „einsetzen“ (Zusatzgeld).
- **Grund im Befund:** eine Pause an q pausiert genau in den stärksten Jahren (2017, 2021; Spot §8.11); Fassung 2 gegen DCA 0,82–1,21, vorn
  in 3 von 7 Startjahren (E-233, Spot §8.9; §8.11 betrifft Fassung 3 — die Übertragung auf die Pause ist Lesart).
- **Pause-Raten im Betrieb:** Bis zur Freigabe sammeln sich **keine** Pause-Raten (es wird nicht pausiert). Die Fragen 31 b (Zeitpunkt des
  Einsatzes) und 31 c (je Asset oder gemeinsam) betreffen deshalb bis dahin die **gemessene Regel** in P3 und den Betrieb **nach** der
  Freigabe.
- **Wirkung E-224 (V22):** die Kaufsperre der Rate durch „aussetzen“ kann frühestens mit der Freigabe greifen.
- **Machbarkeit:** Pause-Zeiten sind häufiger als Bodenereignisse, die Freigabe kann trotzdem Jahre dauern (Prüfzeit ab 01.12.2026, E-200).
- **Heute nichts.**

**Kein Code geändert. Betrieb unverändert.**

*Gegenprüfung 16.12.:* treu; eingearbeitet: Wiederaufnahme-Schwelle und Kontaminationsvermerk als Lesart, „Maximum“ vor der Freigabe = nur „einsetzen“, Beleg E-233/§8.9 statt E-226-Nachtrag.
*(Nachtrag: Einsatz der Pause-Raten nach der Freigabe: S-b1 — **E-273**.)*

# E-273 · Paket Spot Kern, 31 b: gesammelte Pause-Raten fließen erst ab der Kapitulation; ohne Kapitulation bleiben sie „sidelined“ (S-b1) (16.12.2026)

Nutzer 16.12.: *„S-b1 Kapitulation“* · Vorlage §27.31, Abschnitt 31 b (dreimal unabhängig gegengeprüft; erste Empfehlung S-e widerlegt).

**Entschieden — S-b1 (von S-b1, S-b2, S-a, S-e, S-0, S-m, S-c):**
- Gesammelte Pause-Raten (erst nach der Freigabe der Pause, E-272) werden **erst ab der Bestätigung** (Kapitulationstag, E-229/E-230)
  eingesetzt, danach gestaffelt (*Lesart:* je ⅓ nach Vorgabe V18 als Ausgangsfassung; wie Stufe 2 und 3 ausgelöst werden, hängt an 31 d).
- **Ohne Bestätigung bleibt das Geld „sidelined“** — bereit, aber ungenutzt —, bis eine kommt. **Keine Rest-Regel**, kein Kauf nach Frist.
- **Eine Regel für beides:** Pause-Raten folgen damit derselben Regel wie das Zusatzgeld (E-234: W2), samt dem Nutzerwort *„dann bleibt
  u.U. Geld Sidelined für später“*.

**Nicht gewählt:** S-b2 (mit 12-Monats-Rest) · S-a (⅓ je q-Stufe ab Zoneneintritt) · S-e (wie W5) · S-0 (zurückstellen) · S-m (zwei
Fassungen messen) · S-c (nur q-Stufen).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **Vorgabe V19 (Rest-Regel) entfällt** für die Pause-Raten (§27.31 Teil A).
- **E-230:** dessen Begründung für Fassung 1 („2018 hätte die Staffel über q trotzdem gegriffen“) trägt für die Pause-Raten nicht mehr; für
  das „Maximum“ und die Kaufstufen-Lesart von E-229 bleibt E-230 wie entschieden (die Bestätigung gibt frei).
- **Der Zoneneintritt** bleibt kein Sparplan-Wechsel; „bereithalten“ behält seine eigene Mail (dritte Ausnahme E-235).
- **W7 F** rechnet das Warten voll an (gegen DCA mit gleichem Kapital); 2018 hätte das Geld bis März 2020 gewartet (~16 Monate) — das ist
  der bewusst angenommene Preis.
- **Stufen 2 und 3** nach der Bestätigung (tiefere q-Stufe oder weitere Bestätigung; 2020 wurde q ≤ 0,10 nie erreicht) hängen an **31 d**.
- **Heute nichts.**

**Kein Code geändert. Betrieb unverändert.**

*Gegenprüfung 16.12.:* treu; eingearbeitet: Nachtrag E-230 berichtigt („ohne Bestätigung sidelined“), Staffel je ⅓ als Lesart (V18, Stufen 2/3 → 31 d).
*(Geändert durch **E-317**, 19.12.: Staffel statt nur Kapitulation; für Pause-Raten Lesart.)*
*(Dazu **E-318**, 19.12.: ohne echte Kapitulation „sidelined“ gilt wieder, für die Cashreserve.)*

# E-274 · Paket Spot Kern, 31 c: gesammelte Pause-Raten gehen ins eigene Asset zurück (T-a) (16.12.2026)

Nutzer 16.12.: *„T-a je Asset“* · Vorlage §27.31, Abschnitt 31 c (zweimal unabhängig gegengeprüft).

**Entschieden — T-a (von T-a, T-b, T-c, T-m, T-0):**
- Jede gesammelte Pause-Rate (BTC, ETH, SOL) fließt an der Bestätigung (E-273) in **ihr eigenes Asset** zurück. Das gilt auch für das
  „Maximum“, das zur Gruppe der Pause-Raten gehört (E-243/E-244).
- **W7 F bleibt wie entschieden** (E-243): Einheiten je Asset gegen DCA mit gleichem Kapital — gemessen wird die Zeitfrage, ohne Umverteilung.

**Nicht gewählt:** T-b (gemeinsam nach M1) · T-c (gemeinsam, primär BTC) · T-m (T-a messen, nach M1 betreiben) · T-0 (zurückstellen).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **„primär BTC“ (E-239)** wirkt damit über die **Sparplan-Höhen** (die du setzt; angekündigt BTC > ETH > SOL, heute drei gleiche Beträge)
  und beim **Zusatzgeld** über M1 in den Bändern (E-241). Für die Pause-Raten und das „Maximum“ gilt es nicht gesondert.
- **Topf je Asset:** die offene Frage „Topf je Asset oder gemeinsam“ (E-236, E-243) ist damit beantwortet — **je Asset**; wo das Geld wartet,
  entscheidest du (E-231; parken etwa in EURCV — Pause-Raten sind nie gekauftes Fiat, ein Tausch nach E-270 greift für sie nicht).
- Die Paar-Nullwelt von W7 F kann je Asset festgelegt werden (Messplan P3).
- **Heute nichts.**

**Kein Code geändert. Betrieb unverändert.**

*Gegenprüfung 16.12.:* treu; eingearbeitet: EURCV-Verweis berichtigt (Pause-Raten sind Fiat, kein Tausch).

# E-275 · Paket Spot Kern, 31 d: weitere Teile nur an weiteren Kapitulationen derselben Episode (D-a); dazu Nutzer-Eingang: Lage für alle Strategien (16.12.2026)

Nutzer 16.12.: *„ja denke D-a - wichtig unabhängig von der Kaufstrategie in der Kapitulation, wir müssen für alle Strategien Hebel, Spot,
etc. immer genau wissen wo und wann wir uns im Markt befinden und ob es die (Markt, Politik, Finanz-)Lage(n) es zulässt oder nicht. Zum Teil
müssen wir z.B. aus einer Kapitulation oder bei restretkiver Geldpolitik dir richtigen Schlüsse ziehen - aktuelles Beispiel BTC Bärenmarkt,
Kapitulation ist im GAnge bzw. Bodenbildung, Zinsen Fed wurden erhöht und weitere sind möglich, der Aktienbarkt bricht gerade ein. Somit
müssen wir kaufchancen korrekt nutzen. Die nächsten Schritte wären wann und wo verlassen wir den Bärenmarkt und wie wird dies bestätigt und
durch Makro etc. untermauert. btw sollten auch krisen wie z.B. Corona down und echte Finanzspritzen also massives QE ebenfalls eingeordnet
werden. 2021 war dies der eigentliche Auslöser für das btc top und Altseason.“* · Vorlage §27.31, Abschnitt 31 d (zweimal gegengeprüft).

**Entschieden — D-a (von D-a, D-h, D-b, D-x, D-c, D-t, D-d, D-m):**
- Nach der ersten Kapitulation (E-273) fließt **je ⅓ an jeder weiteren Kapitulation derselben Zonen-Episode**; was übrig bleibt, wartet als
  Reserve auf den nächsten Boden (*„Sidelined für später“*).
- Für das **Zusatzgeld** beantwortet das nur das **Wann**: „einsetzen“ kommt **bei jeder Bestätigung** (offen seit E-241/E-246); die Menge
  bleibt beim Nutzer (E-233).

**Nicht gewählt:** D-h (½/½) · D-b (tiefere q-Stufen) · D-x (Mischform) · D-c (was zuerst kommt) · D-t (Zeitstaffel) · D-d (alles an der
ersten) · D-m (zwei Fassungen messen).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **Episode** = Zonen-Episode nach E-246 (neu erst nach q über 0,50), hier auch für den Einsatz verwendet — Lesart.
- **Bewusst hingenommen:** das dritte Drittel wäre in keinem bekannten Zyklus geflossen (nie mehr als zwei Bestätigungen je Episode); 2020
  hätten ⅔ zwei Jahre gewartet. Ob der Rest in der nächsten Episode zum ersten Teil dazukommt oder neu gedrittelt wird: Messplan P3.
- Der Nachfüll-Satz aus E-246 hat seinen Anlass an jeder weiteren Bestätigung; ob er als **Mail** kommt, ist **31 e**.

**Nutzer-Eingang „Lage für alle Strategien“ — festgehalten, nichts entschieden:**
- **Anspruch:** für **alle** Zeilen (Hebel, Spot, …) muss das System wissen, **wo und wann** wir im Markt stehen und ob die Markt-, Politik-
  und Finanzlage einen Schritt **zulässt**; aus Kapitulation und Geldpolitik sind die richtigen Schlüsse zu ziehen.
- **Nächste Frage des Nutzers:** **wann und wo verlassen wir den Bärenmarkt**, wie wird das **bestätigt**, und wie durch **Makro**
  untermauert (*Lesart:* Spiegelbild der Bodenregel).
- **Einzuordnen:** Krisen (z. B. Corona-Absturz) und **massive Liquiditätsspritzen (QE)** — nach Nutzer der eigentliche Auslöser für
  BTC-Top und Altseason 2021.
- **Lageangabe des Nutzers (16.12., nicht geprüft):** BTC-Bärenmarkt, Kapitulation bzw. Bodenbildung im Gange; Fed hat Zinsen erhöht,
  weitere möglich; Aktienmarkt bricht ein. → Prüfen und einordnen ist Aufgabe von **M** (selbst recherchieren, Memory-Vorgabe 28.11.).
- **Ort:** Eingang für **M** (Lagebild, Voranalyse_M_Marktlage_15_12.md) und **F**. Der Bärenmarkt-Ausstieg ist der **Übergang** der
  Kryptophase aus **E-220** (*„Boden/Erholung, braucht eine eigene Definition; Schwellen aus M“*; ob die Phase Regeln wählen darf,
  entscheidet F) — ein Marktphasenwechsel, **nicht** die Handlungsphase „Ausstieg“ (Verkauf).
- **Schon behandelt, als Gegenstand für M (keine Widerlegung):** **E-135** — *„kein Makrokanal läuft den BTC-Wenden voraus“* (T1) und
  Geldausweitung *„keine Voraussetzung“*, Zyklus 2022–25 bei schrumpfenden Notenbank-Bilanzen (T2; nach E-141 (c) nur Beschreibung) — trifft
  genau „QE als Auslöser 2021“ und „durch Makro untermauert“. Ferner **E-132**/Regel 1 (Zyklus nur Fakt, das „wann“ nie über den Kalender),
  **W-XI** (E-183/E-193, Trendzustand als Drift-Information), **E-124** Season-Ampel (*„trennt Season-Phase und Bärenmarkt, erkennt den
  Beginn nicht genau vorab“*), E-270 (BTC-Vollausstieg und Wiedereinstieg offen).
- **Spannung, offen vorzulegen (nicht still auflösen):** *„ob die Lage es zulässt“* klingt nach einer **Sperre**. Dagegen stehen F-B
  (E-170: *„langsame Marktlage (Regime, Trend, Makro) ist nur Information (E-133, E-151: nicht nachweisbar)“*, *„kein Deckel aus Markt
  oder Makro“*), *„Achsen sind Gewichte, keine Blocker“* und *„übergeordnete Kräfte nur gewichten“*. **Je Strategie verschieden:** F-B betrifft
  die Regelwahl beim **Hebel**; beim **Spot** sind Phasen schon heute Sperren (q-Zone E-229, Pause an q E-272). Das entscheidet sich in M/F,
  nicht hier.
- **Keine Anlageberatung:** das System ordnet ein und begründet; die Handlung bleibt beim Nutzer.

**Kein Code geändert. Betrieb unverändert.**

*Gegenprüfung 16.12.:* treu, nichts zu viel entschieden; eingearbeitet: Bärenmarkt-Ausstieg = Übergang E-220 (nicht Handlungsphase Ausstieg), E-135 (T1/T2) und E-132/W-XI/E-124/E-270 verlinkt, F-B wörtlich samt „kein Deckel“ und je Strategie, „Spiegelbild“ als Lesart.
*(Nachtrag 16.12.: 31 e entschieden — Mail an weiterer Kapitulation, **E-276**.)*
*(Nachtrag 16.12.: „ob die Lage es zulässt“ je Strategie regional und global; Schock/Krise und Liquiditätsflut als Zustände — **E-277**.)*
*(Nachtrag 16.12.: Die Nutzerfrage „wann und wo verlassen wir den Bärenmarkt, wie bestätigt“ ist als Definition beantwortet — **E-278**; die Makro-Bestätigung bleibt bei F.)*

*(**E-283** (16.12.): „ob die Lage es zulässt“ wird über **Ereignisse** der Lage beantwortet; der Dauerzustand bleibt Information plus Bewertung.)*

*(Klarstellung zu **E-283**: Spot Kern — Zone/Kapitulation (E-229) und Pause an q (E-272) bleiben wie entschieden; q ist die Lage des Assets selbst (E-64), kein Dauerzustand im Sinn von F-B (eigener Maßstab E-242).)*
*(Geändert durch **E-317**, 19.12.: Hälfte des freien Gelds statt je ⅓, dazu Stufen und Übergang.)*
*(Dazu **E-318**, 19.12.: Reserve in drei Teilen, auch ohne weitere Kapitulation.)*

# E-276 · Paket Spot Kern, 31 e: „einsetzen“ an einer weiteren Kapitulation als eigene Mail mit Vorbehalt + Statusseite (E1) — Paket Spot Kern geschlossen (16.12.2026)

Nutzer 16.12.: *„E1 Mail + Statusseite“* · Vorlage §27.31, Abschnitt 31 e (zweimal gegengeprüft).

**Entschieden — E1 (von E1, E0, E3, E2, E4):**
- An jeder **weiteren** Kapitulation derselben Zonen-Episode (E-275) kommt **„einsetzen (weitere Kapitulation)“ als eigene Mail** —
  *Hinweis mit Vorbehalt* — und auf der **Statusseite**.
- **Inhalt** wie der Zusatz „einsetzen“ der Wechselmail (E-235): Kapitulationszählung „k von n“ (E-229), Stand je Asset als Fakt, der
  **Nachfüll-Satz** (E-246, *„die Zone gilt weiter“* — er hat damit seinen eigenen Anlass). Vor der Freigabe der Pause (E-272) betrifft die
  Mail nur das **Zusatzgeld** (kein Betrag, E-233); danach auch das nächste Drittel der Pause-Raten (E-275).
- **Einordnung:** die **Erweiterung**, die E-235 selbst vorsah (*„ob diese Ausnahme auf eine eigene Mail „einsetzen“ erweitert wird“*) —
  so wie E-237 die K1-Ausnahme (E-232) auf K2 erweitert hat. Die Zeile Spot Kern trägt damit an Mail-Ausnahmen von E-223: Wechselmail
  (E-228), K1/K2 (E-232/E-237), „bereithalten“ (E-235), „einsetzen (weitere Kapitulation)“ (E-276).

**Nicht gewählt:** E0 nur Statusseite · E3 weiteres Drittel als neuer Wechsel (vor der Freigabe kein Wechsel) · E2 Mail nur bei
eingetragenem Geld · E4 Zusatz der nächsten fälligen Mail (O3 aus E-235; käme zu spät).

**Folgerung und Lesart (nicht vom Nutzer gesagt):**
- **Pflicht im Vorbehalt:** 3 von 6 Kapitulationen lagen an keinem Boden; die weitere Kapitulation 2015-08 war ein **Fehlhinweis** (danach
  BTC −7 %, ETH −66 %), 2022-11 lag einen Tag vor dem Tief. Bisher ein Treffer, ein Fehlhinweis.
- *„Maximum“ gilt fort* bleibt Annahme (E-235), nicht entschieden.
- Fallen weitere Kapitulation und eine andere Spot-Kern-Mail auf einen Tag: **eine Sammelmail** (wie E-232/E-235) — beim Bau.
- Die laufende Episode 2026-02 (eine Kapitulation im Juni, vorläufig) ist genau dieser Fall; **heute nichts** (E-216, kein Betrieb vor
  der ganzen Kette).

**Paket Spot Kern §27.31 geschlossen** (31 a–e = E-272–E-276, dazu V18, V20–V28). Damit ist **N geschlossen außer den Vermerken „hängt an F“** (E-263: *„alles außer diesen Vermerken“*) (§27.30: *„N ist erst
danach geschlossen“*) → **V16:** jetzt entsteht `Basisinfos/Leistungsliste.md`.

**Kein Code geändert. Betrieb unverändert.**

*Gegenprüfung 16.12.:* treu; eingearbeitet: „N geschlossen“ auf „außer den F-Vermerken“ (E-263) eingegrenzt, Nachtrag E-223 als Erweiterung, Voranalyse-Stellen „neue/vierte Ausnahme“ berichtigt.
*(Geändert durch **E-317**, 19.12.: neue Mail-Anlässe.)*

# E-277 · N taxativ abgeschlossen: Makrolage regional und global (Nutzervorgabe, ändert E-220); Restlücken als Vorgaben V29–V40 finalisiert (16.12.2026)

Nutzer 16.12.: *„ok - ist N nun taxativ abgeschlossen - ich gebe immer nur hinweise du musst du punkte finalisieren - FED, Zinsen ist nur ein
Beispiel du musst das auf reginale und globale Ebene heben !!!!“* — und gleich danach: *„vorsicht - meine Vorgabe die gerade genannt habe geht
auch auf N!!“* · Anlass: Leistungsliste (V16) führte noch Punkte als „offen / nicht eigens gesetzt / eigene Frage, nicht gestellt“.

**Teil A — Nutzervorgabe: die Makrolage wird regional UND global geführt (ändert E-220)**
- **Regionen:** USA · Eurozone · Japan · China · Großbritannien/Schweiz · Schwellenländer (Liste offen für weitere, wo ein Treiber
  herkommt). **Global:** Weltliquidität, Dollar, Welthandel/Zölle, Geopolitik, Energie, Rohstoffe/Edelmetalle, Stablecoins.
- **Je Region dieselben Kennzeichnungen:** Geldpolitik **je Notenbank** (Fed, EZB, BoJ, PBoC, BoE, SNB, …) Straffung · neutral ·
  Lockerung, samt **Bilanz** (QE/QT); Fiskal und Politik; Konjunktur, Inflation, Arbeitsmarkt; Währung; Kredit und Banken; Aktien; Risikoappetit Risk-on · Risk-off. Die
  Treiber aus E-220 (u. a. Treasury-Finanzierung, Immobilien/China, Yen-Carry, Volatilität/Kredit, Bankenstress) **bleiben** und werden den
  Regionen bzw. Global zugeordnet. **Global** fasst sie
  zusammen und führt die übergreifenden Treiber. Fed und Zinsen sind **ein** Beispiel, nicht der Umfang.
- **Ersetzt:** in E-220 *„Regionen sind Herkunft der Treiber, keine eigene Achse“*, in §27.6 (Voranalyse) *„EU nachrangig“*. Neu: Regionen und Global
  sind die **zwei Ebenen der Makrolage**. Das **Raster** bleibt (Zeilen, vier Spalten); eingetragen wird je Marktphase weiter nur, wo die
  Leistung abweicht (E-220 B).
- **Gilt für jede Zeile:** *„ob die Lage es zulässt“* (E-275) wird je Strategie **regional und global** beurteilt; ob das sperrt oder nur
  gewichtet, entscheidet **F** (Spannung zu F-B bleibt offen vorgelegt, E-275).
- **Zustände, die dazukommen** (dein Eingang E-275: *„krisen wie z.B. Corona down und echte Finanzspritzen also massives QE ebenfalls
  eingeordnet werden“*): je Region und global die Kennzeichnung **Schock/Krise** (Corona 03/2020, Bankenstress 03/2023) und
  **Liquiditätsflut** (massives QE, 2020–21) neben Straffung · neutral · Lockerung. Definition und Schwellen → **M**.
- **Wirkungsbild je Markt** (Nutzer 16.12., nachgereicht: *„wichtig ist diese sollen je markt eine Abhängigkeit und Auswirkung zeigen -
  z.B. Japan, USA, was passiert je Assetklasse wenn diese Märkte, Politik und Finanz sich in eine Richtung entwickeln“*): je Region und
  global zeigt das Phasenbild nicht nur den **Zustand**, sondern
  - die **Richtung** (z. B. BoJ strafft, Fed lockert, China stützt, Zölle steigen),
  - die **Abhängigkeit** (Übertragungsweg: Zins, Dollar, Yen-Carry, Liquidität, Risikoappetit, Kredit),
  - die **Auswirkung je Assetklasse**: Krypto Kern, Altcoins; dazu Aktien, ETF, Rohstoffe/Metalle (Schema E-222), Anleihen und Dollar als
    Übertragungsweg.
  - **Stufe:** Bewertung (Rückblick-Statistik je Ereignis mit ehrlicher Fallzahl, E-220 *„je Ereignis gemessen“*), sonst Information —
    nie allein Begründung (Regel 4), je Assetklasse statt je Asset (Regel 3) · **Muss** (Teil des Phasenbilds, V13) · Inhalt und
    Beschreibung → **M** (in P2 beschreibend, E-216), Prüfung → **P3** · ob es sperrt oder gewichtet → **F** · ausführbar entfällt (V39).
- **Stellung unverändert:** die Marktphase ist Fakt im Phasenbild, keine Begründung (Regel 4); Information, Muss (V13).
- **Was M daraus macht:** Bestandsaufnahme der Datenquellen **je Region** (nur kostenfrei; robots/Bedingungen vor jedem Abruf) und Schritt 2
  „Lage heute“ je Region und global.

**Teil B — Restlücken, finalisiert (Vorgaben, widersprechbar wie V1–V28)**
- **V29 Season-Ampel (Spot Alt · Einstieg):** Ziel-Stufe Signal (V3) · Heute **Bewertung** (E-124) · Muss (V6) · Prüfmaßstab: fester
  Maßstab je Regeltyp (E-268); der **Typ** wird nach E-268 mechanisch und verblindet in **P3** zugeordnet, nicht hier · ausführbar ja, durch dich (V7). Mail nach V5.
- **V30 Kandidatenliste (Spot Alt · Einstieg):** Ziel-Stufe **Signal als Teil der Einstiegsregel** (V3; sie ordnet das Potential
  *„verglichen mit allem anderen“*) · Heute **Bewertung** (Zusatz der Season-Ampel-Mail, V4/V5) · Muss (V6) · Prüfmaßstab E-268, Typ in P3 ·
  ausführbar ja.
- **V31 Z-3 Drawdown-Notbremse (Risiko quer):** Ziel- und Heute-Stufe **Information** — ein Drawdown ist ein Fakt (Regel 4) · Muss (V15) ·
  kein Prüfmaßstab (kein Auslöser) · Ausgabe: die bestehende **Alarm-Mail** bleibt (geschützt RG-6, E-210, E-271); die Mail nennt als
  Handlung *Bestand und offene Hebel prüfen* — die Spannung zu *„jede Mail eine Handlung“* ist damit **gemildert, nicht aufgelöst** (bleibt
  vermerkt) · ausführbar entfällt (V39). Fakten-Zusatz = Information (E-271).
- **V32 Spot Alt · Meiden:** Ziel Signal (V3) · Heute **nichts** · Muss (V6) · Inhalt K (Ziel-Lücke, E-264); dein Eingang *„stärker auf
  bestimmte Altcoins, wenn es der Markt zulässt“* (E-239) gehört mit V36 hierher und in den Einstieg.
- **V33 Hebel Long · ausführbar:** **ja, durch dich** (Long mit Hebel bei Bitpanda); das System meldet nur (§27.21 Teil A — jetzt im Register).
- **V34 „Maximum“ ist ein Ereignis, kein Dauerzustand** (fachlich geklärt, Gegenprüfung der Frage 77 a): „Maximum“ ist der **Einsatz der
  gesammelten Pause-Raten an der Kapitulation** (E-226 *„gewichteter Kauf am Boden“*, E-243, E-272–E-275) — eine **erhöhte laufende Rate**
  ist nirgends entschieden. Es **endet mit dem Einsatz**; keine Ende-Mail (E-227 kennt keine). Weitere Drittel kommen über E-275/E-276
  (eigene Mail an jeder weiteren Kapitulation), nicht als neuer Wechsel (E-276, E3 nicht gewählt). Die Statusseite zeigt den Stand der
  Episode bis q über 0,50 (E-246). Damit entfällt die Annahme *„Maximum gilt fort“* (E-235, E-276). *„Das Maximum herausholen“* (E-227)
  tragen Pause-Raten und Zusatzgeld (E-233) gemeinsam.
- **V35 Kapitulationsmarken bleiben Information** (*„sperren nichts“*, E-229). Als **Bedingung** wären sie eine neue Regel → Kandidat
  bei **K**, gemessen in **P3** (Schwelle ist Messung). Damit ist die „eigene Frage“ aus E-244 beantwortet: keine N-Frage.
- **V36 Spot Alt × Marktphase** (dein Eingang E-239, *„beim Füllen“*): **Gewichtung** der Altcoins nach der Lage — Kryptophase und Makrolage
  regional/global — ist Ziel **Signal** in Einstieg und Meiden (V3) · Heute nichts; Träger der Information heute die **Season-Ampel** (V29) ·
  ob die Phase Regeln wählt → **F** · die Regel selbst → **K**.
- **V37 keine eigene Ereignis-Stufe für den Hebel** — E-257 bleibt (*„Keine eigene, weichere Stufe“*; Register nur per Vorlage und
  Nutzer-Ja). Seltene Termin- und Meide-Regeln werden nach **Messnorm** gemessen, **gepoolt über die Termine aller Regionen** (V38) — das
  vervielfacht die Fallzahl. Reicht die Blockzahl nicht, greift E-265 (nicht messen); der Platz bleibt Muss. Eine Ereignis-Stufe käme nur
  als eigene Vorlage.
- **V38 Hebel-Termine regional und global:** Zielbild sind die Termine **aller** Regionen — Notenbanken (Fed, EZB, BoJ, PBoC, BoE, SNB, …),
  Inflation, Arbeitsmarkt, Wachstum je Region, Staatsfinanzierung (QRA u. a.) — nicht nur FOMC/CPI/BoJ/QRA (E-220). Welche davon Regeln
  werden → **K**.
- **V39 ausführbar bei Information:** Phasenbild, Dashboard und Fakten-Zusätze sind keine Handlung — „ausführbar“ **entfällt**; Z-3 siehe V31.
- **V40 Lesarten in N gelten als Vorgaben** (widersprechbar), damit nichts offen liegt: H15 = Information (E-248) · ein Ausstieg, der Teil der
  Einstiegsregel ist, trägt deren Stufe (E-247) · Prüfmaßstäbe „bereithalten“/„einsetzen“ (E-244) und K1/K2 (E-270) · Wiederaufnahme-Schwelle ist Messung P3 (E-272) · B1/B4 Führung, B3 Ausstieg · Short-Bausteine (E-256) ·
  Vorbedingungen P3 (E-245) · Zonen-Episode auch für den Einsatz (E-275). **Nicht** darunter: die Sparplan-Höhen
  (BTC > ETH > SOL, E-274) — die setzt du selbst, sie sind keine Systemvorgabe. Der Eingang **„dynamisches DCA nach Risk Score“** (§27.15) ist
  durch E-272/E-273 erledigt (Pause und Einsatz an q).


**Nicht N, mit Ort und Grund** (bleiben in der Leistungsliste §8): R (REGEL0, E-199) · K (Regeln für die Plätze) · P3 (Messungen, Schwellen,
Register-Schlüssel) · Bau · vor Betrieb (V27) · E (Multiasset, E-221) · M (Lagebild, Datenquellen je Region) · F (Vermerke §7).

**Damit ist N taxativ abgeschlossen** — außer den Vermerken „hängt an F“ (E-263). **Kein Code geändert. Betrieb unverändert.**

*Gegenprüfung 16.12. (zweimal, dazu ein unabhängiger Lücken-Durchgang):* eingearbeitet — V37 von „Signal (Ereignis)“ auf „keine eigene Stufe, Messnorm gepoolt über Regionen“ (E-257 verbietet die weichere Stufe ohne Nutzer-Ja) · V29/V30 Typ erst in P3 (E-268 verblindet) · V30 Ziel Signal statt Bewertung (V3) · V31 Spannung nur gemildert · V34 zuerst als Nutzerfrage 77 a entworfen, nach Gegenprüfung fachlich geklärt („Maximum“ = Ereignis, keine erhöhte Rate entschieden) · V40 ohne Sparplan-Höhen · Teil A um Konjunktur/Währung und die E-220-Treiber ergänzt, „EU nachrangig“ der Quelle §27.6 zugeordnet.
*(Nachtrag 16.12.: Schock/Krise und Liquiditätsflut definiert — **E-279** (Sturz ≤ −3 σ in 5/20 Tagen je Region, Bilanzsprung, Energieschock; Flut = Bilanzwachstum ≥ 2 × Median, G3 wechselkursneutral); Rest-M: Straffung/neutral/Lockerung, Risk-on/off.)*
*(Nachtrag 16.12.: Straffung · neutral · Lockerung je Notenbank und Risk-on · Risk-off je Region definiert, Zustand je Region vergeben — **E-280**; Lücken SNB, PBoC, Schwellenländer-Notenbanken, GB/CH/China → Bau.)*

---

# E-278 · M Schritt 3: Definition der Kryptophase samt „Übergang“ — Vorgaben (16.12.2026)

Nutzer 16.12.: *„commit + push, dann weiter mit Definition Übergang“* · Anlass: E-220 (*„Übergang (Boden/Erholung, braucht eine eigene
Definition; Schwellen aus M)“*) und die Nutzerfrage *„wann und wo verlassen wir den Bärenmarkt, und wie wird das bestätigt“* (E-275) ·
Ausarbeitung: Voranalyse M §5, Werkzeug `Rechenkern_02_10/uebergang_beschreibung.py` (beschreibend, E-216; hart geschnitten 30.11.2026).

**Gesetzt als Vorgaben (fachlich finalisiert, widersprechbar):**
- **Bärenmarkt:** Tagesschluss BTC ≤ Rekord × 0,5 (**G = 50 %**, a priori aus `p72`/Memory; Kante offen: 2021 bei −50 %, 2026 bei −51 %).
  Ab da läuft eine **Bärenmarkt-Episode** mit eigenem Tief.
- **Übergang** in zwei Stufen, beide **Fakten über den Abstand zum Tief** (keine Wahl „früh gegen sicher“):
  - **„Erholung“:** Tagesschluss ≥ Tief × 1,5. Früh (2 Wochen bis 3½ Monate nach dem Tief); 4 Rückfälle in 6 Episoden ab 2013.
  - **„gefestigt“:** Tagesschluss ≥ Tief × 2. Ein Rückfall ab 2013 (2013); 3 bis 11 Monate nach dem Tief.
  - Angezeigt wird der Fakt: **„+x % vom Tief, Tief hält seit n Tagen“**. Das Wort „Übergang“ ist keine Vorhersage (Regel 4).
- **Zurückgefallen:** Tagesschluss unter dem Episodentief → wieder Bärenmarkt, Tief neu gesetzt.
- **Bestätigt (Bärenmarkt-Ausstieg):** **neuer Rekord** → Aufwärts.
- **Boden:** keine eigene Stufe. Er bleibt im Bärenmarkt als Zusatzfakt sichtbar (q-Bodenzone und Kapitulation E-229, Information V35,
  sobald q am NB läuft, V2/E-245).
- **Makro:** neben, nicht in der Definition. Tragend ist **E-220 V1** (zwei gleichrangige Kennzeichnungen), zusätzlich E-135 T1. Ob ein
  Schritt eine gleichzeitige Makro-Bestätigung braucht, entscheidet **F** (F-B, E-275).
- **Absturz im Übergang ohne neues Tief** (Corona 03/2020): bleibt Übergang. Der Schock erscheint als Schock/Krise der Makrolage (E-277).
- **Begriffe:**
  - Leitwert BTC (E-220).
  - Tagesschluss UTC. Messbasis CoinMetrics `PriceUSD`; Betrieb Binance BTC/USDT, abzugleichen.
  - Der Rekord zählt seit 18.07.2010.

**Vermerk Parameter:** Die Vorgaben sind Konventionen eines Fakts. Wird die Kryptophase in F/K **Bedingung einer Regel**, werden G, Stufen
und Bestätigung zu Parametern. Dann gilt: Auswahlregel vorab, Messung in P3, einmal Bestätigung auf der Prüfzeit (E-200; „Schwelle ist
Messung“).

**Schutz statt Verblindung (E-200 A):** Die Kryptophase ist nicht verblindbar (Kalenderdatum, Episoden vorbekannt). Darum drei
Schutzmaßnahmen:
- Schnitt am 30.11.;
- Begründung a priori, keine Wahl aus der Tabelle;
- **Commit vor der Anwendung** auf die Zeit ab 01.12.

Den Verlauf ab 01.12. kennen wir (M §4.5); er ist nicht Grundlage.

**Nicht gewählt:**
- nur eine Startregel (E-50 oder E-100), weil jede allein „früh“ oder „sicher“ opfert;
- Q (q > 0,50 nach Zone): am spätesten, 162–500 T nach dem Tief;
- J (365-T-Schnitt): fügt gegenüber „Erholung“ nichts hinzu, Rückfälle 2014 und 2018;
- Bestätigung bei Rückgang < 25 %: früher um 3–9 Wochen, aber ein Fehlhinweis 2014 und eine weitere Zahl;
- G 35 %: Korrektur 07/2017 würde Bärenmarkt;
- G 60 %: 2026 bis 04.10. kein Bärenmarkt.

**Gegenprüfung 16.12. (zweimal):**
- Nachrechnung mit eigenem Code: alle Zeilen bestätigt, Lücke 2013-04 ergänzt.
- Regelprüfung eingearbeitet:
  - „verblindet“ → nicht verblindbar, drei Schutzmaßnahmen;
  - Startregel als Vorgabe statt Zahlenwahl (Zwischenstufe);
  - Rückfälle je Episode ab 2013;
  - G-Begründung a priori, Kante offen;
  - −53 % statt −55 %;
  - Boden ausgewiesen;
  - „Bärenmarkt-Episode“ statt „Episode“ (E-246);
  - Makro-Beleg E-220 V1;
  - Rekord am NB dauerhaft speichern.

**Offen mit Ort:**
- **Bau:** Rekord, Tief, Stufe und Datum am NB dauerhaft speichern. Der Rekord vom 06.10.2025 fällt am 18.02.2027 aus der
  500-Tage-Kopie; Startwert aus der Messbasis. Binance gegen CoinMetrics abgleichen. Anzeige im Phasenbild und auf der Statusseite.
- **F/K:** eigene Mail ja/nein („Jede Mail eine Handlung“), Regelwahl durch die Phase, Makro-Bestätigung.
- **M:** Schwellen Schock/Krise und Liquiditätsflut (E-277).

**Stand am Datenende 04.10.2026:** Bärenmarkt seit 05.06.2026, Tief 30.06.2026, „Erholung“ nicht erreicht.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

---

*(**E-283/E-286** (16./17.12.): Regelwahl nur über Ereignisse (z. B. Phasenwechsel); Makro-Bestätigung (F5) als Folge erledigt; eigene Mail → F8.)*
*(Geändert durch **E-317**, 19.12.: Kaufmarken eigens; E-278 bleibt Beschreibung.)*

# E-279 · M Schritt 4: Schock/Krise und Liquiditätsflut je Region und global — Vorgaben (16.12.2026)

Nutzer 16.12.: *„commit + push, dann weiter mit Schock/Krise und Liquiditätsflut“* · Anlass: E-277 Teil A (*„Schock/Krise (Corona
03/2020, Bankenstress 03/2023) und Liquiditätsflut (massives QE, 2020–21) … Definition und Schwellen → M“*) und der Nutzereingang in
E-275 · Ausarbeitung: Voranalyse M §6, Werkzeug `Rechenkern_02_10/schock_flut_beschreibung.py` (beschreibend, E-216; hart geschnitten
30.11.2026).

**Gesetzt als Vorgaben (fachlich finalisiert, widersprechbar):**
- **Schock/Krise je Region**, gemessen als Sturz gegen die eigene Streuung (σ aus 250 vorangehenden Handelstagen):
  - **Schock:** 5-Tage-Rendite ≤ −3 σ.
  - **Krise:** 20-Tage-Rendite ≤ −3 σ, oder **Bilanzsprung der Fed** (Wochenzunahme ≥ Mittel + 3 σ der 52 Vorwochen).
  - **Energieschock:** Ölpreis 5- oder 20-Tage-Rendite ≥ +3 σ.
  - **Ende:** 20 Handelstage ohne Auslöser.
  - **Leitreihen:** USA `SPY` (Unterzeilen Kredit `HYG`, Banken `XLF`), Eurozone `EZU`, Japan `EWJ`, Schwellenländer `EEM`.
  - **Global:** Zahl der Regionen im Zustand (von 4); Herkunft = Region des ersten Auslösers.
  - **Anzeige:** der Fakt *„20-Tage-Rendite −x %, y σ“*.
- **Liquiditätsflut:** Wachstum über 52 Wochen ≥ 2 × Median aller bisherigen Raten, kausal und nur bei positivem Median.
  - Gilt für die Fed, die EZB (in EUR), die BoJ (in JPY) und **G3 wechselkursneutral** (global).
  - US-M2 ist Begleitfakt (nur 2020–21 in 67 Jahren).
  - **Anzeige:** *„+x % in 52 Wochen, Schwelle y %“*.
- **Taxativ je Treiber** (M §6.3):
  - Dollar, Geopolitik und Zölle: kein eigener Zustand (Kanal bzw. Herkunft).
  - Stablecoins (Depeg, Mengenflut): offen → Bau/M.
  - Edelmetalle und Gas: Fassung 2.
  - GB, CH und China sowie Kredit/Banken außerhalb der USA: Datenlücke → Bau.
- **Stellung:**
  - Fakt der Makrolage (E-220 V1), keine Begründung (Regel 4).
  - Sperre, Gewicht oder Regelwahl entscheidet **F** (F-B, E-275).
  - **Vermerk Parameter** wie E-278: Als Bedingung einer Regel werden die Werte zu Parametern (Auswahlregel vorab, P3, Bestätigung auf der
    Prüfzeit). Die Fälle 2023 und 2024 zählen nicht als Bestätigung.

**Offen ausgewiesen — nach dem ersten Blick ergänzt:**
- **Vor dem Lauf** standen nur der 20-Tage-Sturz und die Flut-Regel für M2, Fed und G3 in USD.
- Der erste Lauf **verfehlte** Bankenstress 03/2023 und Yen-Carry 08/2024. Danach kamen dazu:
  - der Wochensturz (Angleichung an das Siegel §27.14, dort selbst „nach dem Blick“);
  - der Bilanzsprung (ohne Vorbild);
  - die zwei Stufen;
  - G3 wechselkursneutral (2016 lag eine Yen-Scheinflut vor);
  - der Energiekanal (Taxativität).
- Damit sind 2023 und 2024 **In-Sample**; Spannung zu E-230. Zulässig nur, weil Fakten keine Regeln sind.

**Grenzen:**
- σ wächst mit der Lage, darum **endet die Krise in der Krise** (USA 19.12.2008, Tief 03/2009 unerfasst).
- Bilanzsprung: 2 von 6 sind kein Stress (QE-Beginn 12/2012, Ultimo 12/2025).
- Energieschock: 5 von 11 sind Erholungssprünge nach Tiefs.
- Flut-Median aus der QE-Ära ab 2008: Die Flut 2008/09 ist nicht erfasst, und die Fed-Schwelle liegt heute bei nur 3,5 %.
- Abhilfe nur als Fassung 2 mit Ursache.

**Anschauung:** Die BTC-Sicht des Nutzers („QE als Auslöser 2021“) hat Gegenfälle. Die Fed-/BoJ-Flut 2013–16 deckt den Bärenmarkt
2014–15 ab, und 2022–25 stieg BTC ohne Flut. Das passt zu E-135 T1/T2.

**Gegenprüfung 16.12. (zweimal):**
- **Nachrechnung mit eigenem Code:** Kernaussagen bestätigt. Skriptfehler behoben (Enddaten, Vorgriff der Monatsreihen, G3-Ende,
  Krise-Datum).
- **Regelprüfung eingearbeitet:**
  - Nachbesserung offen;
  - „M durch“ gestrichen, Restliste;
  - Krise-Grenze;
  - Fälle 2010, 2016, 2018, 2022 ergänzt;
  - Fukushima berichtigt;
  - Flut-Gegenfälle;
  - Global nur Regionen;
  - USD-Vermerk;
  - Taxativtabelle;
  - „Bilanzsprung“ statt „Notkredite“;
  - Median-Bedingung offen;
  - V37-Satz gestrichen;
  - Yahoo-Frage für die Desktop-Historie;
  - Häufigkeit berichtigt.

**Stand am Datenende** (03.09. bzw. 21.10.2026): kein Schock und keine Krise aktiv; keine Flut (G3 −3,5 %, EZB −4 %, BoJ −10 %, Fed +2,5 % bei
Schwelle 3,5 %).

**Offen mit Ort:**
- **Bau:** Quellen am NB (Yahoo ROT; FRED-Ersatz mit Bedingungen je Reihe); EZ, EM, GB, CH, China; EZB-/BoJ-Bilanz; `WALCL` ab 2002;
  Zustände dauerhaft speichern.
- **F/K:** Mail bei Schock/Krise, Rolle in der Regelwahl.
- **M Rest:** Straffung · neutral · Lockerung und Risk-on/off definieren, Zustand je Region vergeben, Wirkungsbild-Zahlen nachprüfen,
  Empfindlichkeit je Asset.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

---

*(**E-283/E-286** (16./17.12.): Schock/Krise und Flut als Ereignisse zulässig, wenn gemessen; Information + Bewertung immer; eigene Mail → F8.)*

# E-280 · M Schritt 5: Geldpolitik (Straffung · neutral · Lockerung) je Notenbank, Risikoappetit (Risk-on · Risk-off) je Region, Zustand je Region — Vorgaben (16.12.2026)

Nutzer 16.12.: *„commit + push, dann weiter mit Straffung/neutral/Lockerung und Risk-on/off“* · Anlass: E-220 (Makrolage: Geldpolitik,
Risikoappetit), E-277 Teil A (je Notenbank/Region und global) · Ausarbeitung: Voranalyse M §7, Werkzeuge
`Rechenkern_02_10/geldpolitik_risiko_beschreibung.py` und `hole_m7_fred.py` (beschreibend, E-216; hart geschnitten 30.11.2026).

**Gesetzt als Vorgaben (fachlich finalisiert, widersprechbar):**
- **Geldpolitik je Notenbank:**
  - **Zins:** Richtung der jüngsten Bewegung ≥ 0,10 Pp binnen 91 Tagen, gültig höchstens 365 Tage ab dem Schritt; sonst neutral.
  - **Bilanz:** 52 Wochen ≥ +5 % Ausweitung, ≤ −5 % Abbau, sonst flach.
  - **Gesamt:** die gerichtete Seite; beide neutral → neutral; gegenläufig → **gemischt**.
  - **Global:** Zahl der Notenbanken je Zustand.
  - **Reihen:** Fed-Zielsatz, EZB-Einlagensatz (amtlich, täglich); BoJ (OECD-Tagesgeld, +2 Monate Verzug); BoE (SONIA); Bilanzen Fed,
    EZB, BoJ.
  - **Lücken → Bau:** SNB (Reihe untauglich), PBoC, Notenbanken der Schwellenländer.
- **Risikoappetit je Region** (Leitreihen wie E-279):
  - **Risk-on:** über dem 200-T-Schnitt **und** 20-T-Schwankung im unteren Drittel des 5-J-Fensters.
  - **Risk-off:** unter 200 T **und** oberes Drittel.
  - sonst neutral.
  - **Global:** Zahl der Regionen.
  - **Begleitfakt USA:** VIX/`BAA10Y` (K9/K6).
  - **Taxativ:** Dollar, Yen und Gold sind Begleitfakt; Krypto bewusst nicht (E-220).
- **Zustand je Region am Datenende** (erledigt §4.7):
  - Fed, EZB, BoJ und BoE **straffen alle vier** (zuletzt so 09/2006–06/2007); Bilanzen flach bzw. BoJ im Abbau; keine Flut.
  - Kein Schock; Risikoappetit am 03.09. USA/EZ Risk-on, Japan/EM neutral.
  - Für November ist der Risikoappetit nicht feststellbar (Kursdaten enden 03.09.; VIX 30.11. oberes Drittel).
- **Stellung:**
  - Fakt der Makrolage (E-220 V1), keine Begründung (Regel 4); Rolle entscheidet **F** (F-B, E-275).
  - **Vermerk Parameter** wie E-278/E-279. Der Fall Fed/BoE 2026 zählt nicht als Bestätigung.

**Offen ausgewiesen — nach dem ersten Blick geändert (Fassung 2 mit Ursache):**
- **Fassung 1** (Nettoänderung über 12 Monate) zeigte Fed und BoE am Datenende „neutral“ trotz frischer Erhöhung. Die Nettoänderung
  hinkt bei schneller Umkehr nach.
- **Neu:** jüngste Bewegung; BoE über SONIA statt OECD-Monatswert; PBoC gestrichen. **In-Sample**, Spannung zu E-230.
- Zulässig nur, weil Fakten keine Regeln sind.
- Fassung 2 kippt schon bei einem einzelnen Gegenschritt.

**Bestand:**
- `makro_lage` (K1–K9, nur USA): Drittelung übernommen.
- `kategorie_thesen.py:323` hat eine **eigene Risk-on/off-Regel** (Bärenmarkt oder VIX > 30, nur USA). Zwei Wahrheiten → beim Bau
  angleichen oder als Altbestand kennzeichnen (Rücksprache).

**Gegenprüfung 16.12. (zweimal):**
- **Nachrechnung mit eigenem Code:** Kernaussagen bestätigt. Behoben: Fed „gemischt“ 08–10/2019 ergänzt, Japan Risk-off 17,6 %.
  Skriptfehler behoben:
  - Alter der Zinsbewegung ab dem Schritt (war bis 456 Tage);
  - Rundung an der Schwelle (EZB-Senkung 09/2019 fehlte);
  - Ausgabe „Zins 12 M“ aus Fassung 1 entfernt;
  - toten Code entfernt.
- **Regelprüfung eingearbeitet:**
  - zweites Bestandsschema benannt;
  - Fassung 2 vollständig offen;
  - Satz „frühere Fälle gingen einer Krise voraus“ gestrichen, globale Zeiträume vollständig aus der Ausgabe;
  - Flut ≠ Ausweitung;
  - BoJ 1,04 % (Verzug);
  - Lücken mit Ort, „weltweit“ → „alle vier rechenbaren“;
  - Taxativtabelle Risikoappetit;
  - Risk-off-Gleichzeitigkeit vollständig;
  - Rechte Dritter je Reihe, Schreiber `hole_m7_fred.py`;
  - Restliste vollständig.

**Offen mit Ort:**
- **Bau:** Leitzinsen am NB über FRED, Zustände speichern, Kursdaten nach Yahoo-ROT, amtliche Leitzinsen SNB/PBoC/Schwellenländer,
  Leitreihen GB/CH/China, `kategorie_thesen`.
- **F:** Rolle in der Regelwahl, Mail.
- **M Rest:**
  - Wirkungsbild-Zahlen prüfen, Empfindlichkeit je Asset;
  - Leerstellen der Abdeckungsmatrix, Stablecoins;
  - Termine je Region, Yahoo-ROT Desktop-Historie.

**Kein Code im Betrieb geändert. Betrieb unverändert.**
*(Nachtrag 16.12.: Geldpolitik je Notenbank mit der Konjunkturphase der Region verbunden — **E-281** (Gegenlauf = Straffung während Abschwächung/Abschwung nach OECD-CLI); Stand 30.11. im Echtzeitstand: nur die BoJ im Gegenlauf (knapp), Fed, EZB und BoE straffen im Aufschwung.)*

*(**E-283/E-286** (16./17.12.): Zustandswechsel als Ereignisse zulässig, wenn gemessen; Dauerzustand Information + Bewertung; eigene Mail → F8.)*

# E-281 · M Schritt 6: Vor- und Nachläufer je Region und global, Abhängigkeit Geldpolitik × Konjunkturphase („Gegenlauf“) — Vorgaben (16.12.2026)

Nutzer 16.12.: *„vergiss auch nicht dass einige Parameter nachlaufen also z. B. M2 oder die FED meist zu spät reagiert … Welche das sind
und wie diese anzuwenden sind musst du erheben und analysieren. Diese sind in Abhängigkeit zu bringen um eine Aussage für die Zukunft
bzw. Marktentwicklung zu geben.“* · Verallgemeinert nach E-277 (je Region und global, jede Größe der Makrolage) · Ausarbeitung:
Voranalyse M §8, Werkzeuge `Rechenkern_02_10/vorlauf_nachlauf_beschreibung.py` und `hole_m8_fred.py` (beschreibend, E-216; hart
geschnitten 30.11.2026; Regeln A–D vor dem ersten Lauf, danach unverändert — Ergänzungen und Fehlerbehebungen offen in M §8).

**Gesetzt als Vorgaben (fachlich finalisiert, widersprechbar):**
- **Drei Arten Nachlauf, getrennt geführt:** Veröffentlichungsverzug (wann bekannt), Wirkungsverzug (wann folgt eine andere Größe),
  Reaktionsverzug (wann reagiert die Notenbank). **Jeder Lage-Fakt trägt sein „bekannt am“, und gilt im Echtzeitstand** (so, wie an
  dem Tag veröffentlicht — nie der später revidierte Wert).
- **Taxative Einordnung** je Größe × Ziel (Konjunktur, Inflation, Aktien, Krypto) × Region als Vorläufer / Gleichläufer / Nachläufer,
  mit Spanne, Quelle und Lücke (M §8.2). Eine Größe kann je Ziel verschieden laufen (M2: Vorläufer der Inflation nur bei extremem
  Wachstum, Nachläufer der Notenbank).
- **Konjunkturphase je Region** = Vier-Phasen-Schema der OECD für den CLI (über/unter 100 × steigend/fallend: Aufschwung,
  Abschwächung, Abschwung, Erholung). Eigene Festlegungen: Eurozone = ungewichtetes Mittel DEU/FRA/ITA, Schwellenländer = die sieben bei
  FRED laufenden, global = G7; bekannt ab Folgemonat + 15 Tage.
- **Abhängigkeit:** Geldpolitik (E-280) × Konjunkturphase, alle acht Felder benannt (M §8.4). **Gegenlauf** = Straffungszustand bei
  fallendem Frühindikator (Abschwächung oder Abschwung); **Nachzügler** = Lockerung im Aufschwung.
- **Anwendung je Zeile:** Hebel Long/Short (24 h bis 5 T, E-225) nur mit **täglich** bekannten Größen (Kurve, Renditen, Dollar, BAA,
  Inflationserwartung, Termine), Wöchentliches/Monatliches nur als Information (F-B); Spot Kern/Alt mit Konjunkturphase, Gegenlauf,
  Inversion, China-Kredit; Multiasset dazu Zinsüberraschung, Ölschock, Dollar; M2/Nettoliquidität nur Begleitfakt.
- **Stand 30.11.2026 (Echtzeitstand):**
  - USA, Eurozone, GB, G7 im **Aufschwung**; Japan **Abschwächung** (knapp, −0,02); China Abschwung (11 Monate).
  - **Gegenlauf nur bei der BoJ (seit 16.10.2026).** Fed, EZB, BoE straffen im Aufschwung. Zinskurven je Region alle positiv; flacher
    werden USA und Japan.
  - USA: Finanz-Größen in drei Monaten straffer (10J–3M +0,83 → +0,61, 2 J +0,49 Pp, Stress −0,83 → −0,07, Nasdaq −2,8 % unter 200 T);
    Real-Vorläufer fest; **Inflation 3,7 %** (09/2026, Kern 2,6 %; 3-Monats-Rate 5,7 %; Öl +39 %), Inflationserwartung sinkend
    (2,31 → 2,15). Deine Lageangabe deckt sich für die Finanzseite und die Fed-Reaktion auf einen Nachläufer, nicht für die Realseite.
- **Stellung:** Fakten der Makrolage (E-220 V1), keine Begründung (Regel 4); Rolle (gewichten/sperren) entscheidet **F** (F-B,
  E-275). **Vermerk Parameter** wie E-278–E-280; das OECD-Schema wird nicht angepasst.

**Die Aussage für die Zukunft — Grenze, offen:**
- **Eigene Rückschau** (vor 01.12., Aufzählung): nach 7 Fed-Gegenläufen lag der Nasdaq 12 Monate später einmal deutlich tiefer (2000),
  nach 9 Inversionen zweimal (1989, 2000); sonst gleich oder höher. Fed-Gegenlauf → Rezession binnen 24 Monaten: **2 Treffer,
  4 Fehlschläge, 1 nicht zuordenbar (Corona)**; echte Erhöhungsserien im Gegenlauf (2004/05, 2022/23) blieben ohne Rezession.
- **Lesart der Literatur** je Region (nicht gemessen): Zinsschritte wirken auf die Aktivität nach 12–24 Monaten, auf die
  Finanzbedingungen sofort; Schwellenländer Tiefpunkt rund 18 Monate nach US-Straffung.
- **Eine Rezessionsprognose ist nicht belegbar:** Block = 3 × Horizont → bei 24 Monaten rund 9 Blöcke seit 1970 → **auf Dauer kein
  Befund**. Inversion, Gegenlauf, Sahm-Regel und M2 haben je einen großen Fehlschlag nach 2020.
- **Messbar wäre die Wirkung der Zustände auf die Kurse je Asset und Horizont** — Weg über **K** (E-264) mit Machbarkeitszeile (E-265);
  Spot-BTC voraussichtlich kein Befund (rund 12 Blöcke); Spannung zu E-220 („je Ereignis, nicht je Zyklus“) vor einer Messung klären.
  „Finanz-Vorläufer kippen“ als Zustand ist **nicht** gesetzt (wäre nach dem Blick).

**Gegenprüfung 16.12. (zweimal):**
- **Nachrechnung mit eigenem Code:** Teil A (72 Zellen), Inversionen, Teil B, Gegenlauf-Anteile und -Strecken bestätigt. **Fehler
  gefunden und behoben:**
  - **Inflation 4,1 % war falsch** — zeilenweise Jahresrate über eine Datenlücke (US-Oktoberwert 2025 nie veröffentlicht); richtig
    3,7 % (09/2026). Jahresraten jetzt nach Datum. Der Betrieb (`makro_analog`) rechnet nach Datum, E-279/E-280 sind nicht betroffen.
  - Leitzinshoch auf Plateaus ein Rauschwert → Spalte „letzte Erhöhung“; Satz zu 2008 berichtigt.
  - Randfehler 1999, Bilanzverzug, Nenner Nachzügler, Randwerte gekennzeichnet, Spannen ohne Überlappung (9–23 statt 9–35).
- **Regelprüfung eingearbeitet:**
  - **Echtzeitstand** statt heutigem Stand (Dezember-Revisionen flossen ein) — **GB ist danach nicht im Gegenlauf**;
  - „Bestätigt“ durch „deckt sich / deckt sich nicht“ ersetzt, Nachträge nach dem Blick offen ausgewiesen;
  - Verallgemeinerung: Zinskurve je Region, Schweiz-Lücke, Zukunft je Region, Ziel Aktien (Zinsüberraschung), Kreditumfrage,
    Inflationserwartung, Nettoliquidität, Yen, Öl;
  - Rückschau Teil F und das „Warum“ zu 2022–24;
  - Messbarkeit über Blöcke, Weg über K, Hebel-Horizont nach E-225, Anwendung je Strategie;
  - Sahm-Fehlsignale 1976/2024, M2-Fehlschlag 2023 belegt, Fed 2021 als Beispiel;
  - Gegenlauf = Straffungszustand (Erhöhungen je Strecke gezählt), Matrix mit acht Feldern;
  - Widerspruch zu §4.2/§4.6 als Nachtrag, Fed-Datum 09.12. in §7.3;
  - Quellenliste §8.8, Begriffskasten, Rechte Dritter angeglichen, Drittdaten nur lokal.

**Offen mit Ort:**
- **Bau:** FRED-Reihen am NB samt Verzug und Echtzeitstand; CLI Eurozone/Schweiz beim OECD; KOF; EZB-Datenportal (reales M1, BLS, CISS);
  China-Kreditimpuls, PBoC, Immobilien; Fiskal; robots.txt/Bedingungen vor Abruf. Nicht frei: LEI, ISM, PMI, EMBI.
- **Altwerkzeuge** `p73`/`p74`/`p81` auf zeilenweise Jahresraten prüfen (Lücke 10/2025).
- **F:** Rolle in der Regelwahl, Mail. **K:** „Finanz-Vorläufer“ als neue Idee.
- **M Rest:** unverändert §7.4 Punkte 1–6.

**Nachtrag 16.12. — Nutzerhinweis:** *„ja auf die messbaren bzw. relevanten Punkte beziehen – auch wenn keine Rezession kommt drückt es
auf den Markt und wirkt sich aus. Wenn einzelne Länder ohne hoher Relevanz keine Daten haben kann man u.U. über Regionen gehen.“*
- **Zielgröße der Zukunftsaussage = Wirkung auf die Kurse je Asset und Horizont, nicht die Rezession** (Vorgabe). Damit wird messbar,
  was vorher „kein Befund“ war — kurz (1 T bis 1 M) auf Aktien, Öl, Dollar; BTC ab 3 M und alles über 12 M bleibt kein Befund.
- **Kursverlauf nach Fed-Erhöhung und Straffung** (M §8.6, Teil G; Rückblick-Bewertung nach E-277, ungeprüft, kein Befund): Bei
  Straffung in einen schwachen Markt und im Gegenlauf lagen Aktien in den ersten Tagen bis Wochen unter der Basis und fielen über 3 M
  tiefer — **auch ohne Rezession**; nach 12 M lagen sie meist über der Basis. Öl lag 3–12 M deutlich darunter. Eine Erhöhung in einen
  **starken** Markt ging mit schwächeren Aktien nach 1 und 12 M einher. 1–13 unabhängige Episoden je Feld ab 3 M; BTC-Bild = Kryptozyklus.
- **Kandidaten für K** (alle „gesehen 16.12.“): M-a Notenbank-Termin/Zinsüberraschung gepoolt (1 T–5 T, Hebel), M-b Straffung/Gegenlauf
  (5 T–1 M), M-c Kurve (1–3 M), M-d Öl nach Straffung/Inversion (3 M). Spannung zu E-220 bei den Zuständen offen.
- **Regel R — Region statt Land:** eigene Zeile nur für USD, EUR, JPY, GBP, CNY, CHF (fehlen dort Daten = Lücke); alle übrigen über die
  Region **je Kennzeichnung** (Konjunktur/Geldpolitik getrennt, Tabelle M §8.4); Schwellenländer-Mehrheit = mindestens 4 von 7, sonst
  „uneinheitlich“ (30.11.: uneinheitlich — Schwelle nach dem Blick gesetzt, offen).
- **Gegenprüfung zweimal:** Nachrechnung mit eigenem Code (alle 245 Felder bestätigt) und Regelprüfung. Behoben: Fed-Zielsatz ab 03/2017
  bei FRED auf den Wirksamkeitstag datiert → einheitlich Ankündigungstag; Erhöhungen vor 02/1994 nicht angekündigt → ab 04.02.1994;
  Basis = Zeitraum des Falls; Horizonte 1 T/5 T (E-225); Episoden und Anteil des größten Jahres je Feld; Datumsliste entfernt;
  Teil H ist Datenauskunft für K, keine Machbarkeitszeile. Offen ausgewiesen: „schwach“ = 200-T-Linie als dritte Definition neben E-280
  (nach dem Blick); Z3 mit revidiertem CLI; Z1 auf E-280 Fassung 2.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

*(**E-283** (16.12.): die Spannung zu E-220 („je Ereignis, nicht je Zyklus“) ist beantwortet: gemessen wird je Ereignis (F12).)*

# E-282 · M Schritt 7 „M-Rest“: Wirkungsbild nachgeprüft, Gleichlauf je Asset, Lückenregel, Stablecoins, Termine, Yahoo-ROT — M abgeschlossen (16.12.2026)

**Nutzerauftrag 16.12.:** *„M-Rest abschließen“* — die sechs Punkte aus M §7.4. Ausgearbeitet in `Voranalyse_M_Marktlage_15_12.md` §9,
Werkzeug `Rechenkern_02_10/m_rest_beschreibung.py` (Fassung 2). Es ist eine Beschreibung nach E-216, kein Befund und keine Freischaltung.
Alle Kurse liegen vor dem 01.12.2026 (E-200).

**Festgelegt (Vorgaben, widersprechbar):**
1. **Wirkungsbild nachgeprüft (§4.6 berichtigt):**
   - 27 Zeilen decken sich.
   - **Berichtigt:** BTC am 12.03.2020 fiel −39,5 % (Binance) bzw. −37,4 % (Coinbase), nicht −25 bis −27 %.
   - **Nicht prüfbar (11 Zeilen):**
     - Intraday-Angaben: VIX 65, EUR/CHF −30 %, GBP 1,035;
     - andere Größen: DXY statt breiter Dollar, Anleihen weltweit;
     - nicht im Projekt: BTC-Dominanz, CSI 300, Euro Stoxx 50;
     - BoJ 12/2025 und 09/2026: nur der Monat ist nachgerechnet, nicht der Termintag.
   - **Präzisiert:**
     - Fed-Bilanz-Hoch nach dem BTC-Top;
     - S&P 2022 −18 % = Gesamtrendite;
     - Rohstoffe 2022 = Index;
     - USDC gegen USDT.
   - **Neu:** Brexit, ETF (IBIT) und Altcoins je Episode, nur Werte mit Kurs an beiden Enden; 182 von 516 sind eingestellt.
   - Kein Übertragungsweg ist dadurch geprüft.
2. **Gleichlauf je Asset (K29, K40, K42):** wöchentlich r und Beta je Jahr, gepoolt ab 2023, Band ±0,27 je Jahr.
   - BTC–Nasdaq gepoolt +0,27, Beta 0,67. ETH 1,05, SOL 1,14.
   - Altcoin-Beta (Median) liegt meist über dem von BTC.
   - Netto-Liq wechselt das Vorzeichen.
   - An Termintagen bewegt sich Krypto am Tagesschluss kaum stärker (BTC FOMC 1,12x, CPI 0,91x). Aktien bewegen sich stärker (SPY FOMC 1,55x). Die Wirkung liegt in Stunden (p59).
   - **E-135 T4 erhält einen Nachtrag:** Niveau, nicht Wochentakt.
   - Verbotene Lesarten stehen in M §9.2.
   - K29, K40 und K42 sind **„gesehen 16.12.“** markiert.
3. **Lückenregel:** Jede Lücke ist je Kennzeichnung × Region genau einer Art zugeordnet: (i) Bau mit freier Quelle, (ii) Lücke mit Ersatzgröße oder (iii) Regel R.
   - Im Phasenbild steht immer sichtbar „Lücke“.
   - Die Zuordnung je Lücke steht in M §9.3.
   - Die Konjunktur für Japan und die Schwellenländer ist über den OECD-CLI geschlossen.
   - Yen-Positionierung: CFTC-Finanzterminbericht, ein anderer Datensatz als `api/cftc_cot.py`.
4. **Stablecoins:**
   - Depeg = Unterart von Schock/Krise: Tagesschluss gegen USD ≤ 0,98.
   - Mengenflut und -schwund werden über DefiLlama gemessen, wie die Flut in E-279.
   - MiCA gilt als Fakt der Eurozone.
   - Orte: M (Definition), Bau (Speichern), F (Rolle), K (Regel).
5. **Termine je Region:**
   - Jahreskalender von Hand im Code, aus den Primärquellen, mit Uhrzeit UTC und „bekannt am“.
   - FRED-Datentermine nur gefiltert.
   - **„Datenlücke als P3-Vorbedingung“ gilt je Kandidat über E-265 Punkt 5, nicht pauschal.** Pauschal gelten nur die Anzeige „Lücke“ und vor dem Betrieb (V27) die Abdeckung der Regionen, die F nutzt.
6. **Yahoo-ROT:**
   - **Fakt:** Die Wertpapierreihen der Messbasis stammen aus yfinance (`lade_messreihen.py`). Sie tragen fälschlich `quelle = 'binance_mess'`.
   - **Vorgabe:** kein neuer Abruf; der Bestand bleibt lokal als „ROT-Herkunft“.
   - Er dient nur als Beschreibung und Gegenprobe. Er ist nie alleinige Grundlage einer Freischaltung, nie im Betrieb, nie veröffentlicht.
   - Wer Wertpapierkurse braucht, nennt eine freie Quelle (FRED, Bitpanda, Emittent).
7. **Rechte Dritter (M §9.7):** Rohreihen bleiben lokal; in Dokumenten stehen nur abgeleitete Kennzahlen.

**Damit ist M abgeschlossen und bereit für F.** Offen an F: F-B. Offen an K: M-a–M-d sowie K29, K40, K42.

**Gegenprüfung zweimal:**
- **Nachrechnung mit eigenem Code:** Teil W und S2 bestätigt.
- **Gefunden und behoben:**
  - Einheitenfehler RRP (Mrd. statt Mio.); die Netto-Liq-Werte des ersten Laufs sind ungültig;
  - sieben Kürzel als Aktie und Krypto vermischt;
  - Fiat-Paare und verpackte Werte als Altcoins gezählt;
  - Flut-Fenster am Intraday- statt am Schlusstief;
  - S2 mit Krypto-Wochenenden im Nenner (BTC FOMC 1,36x → 1,12x, CPI 1,11x → 0,91x);
  - zwei CPI-Revisionstage.
- **Regelprüfung:**
  - Urteilsformen „deckt sich / deckt sich NICHT / nicht prüfbar“;
  - Grenzangaben werden als Grenzen gelesen;
  - Intraday-Angaben und andere Größen gelten als nicht prüfbar;
  - Auswahlzeilen sind gestrichen („stärkster Treiber je Jahr“, Beta-Quotient);
  - Band und gepoolter Zeitraum ergänzt;
  - BTC und IBIT im selben Fenster;
  - Vorgaben 3–6 je Kandidat statt pauschal.
- **Selbst nachgerechnet:** T4 (Niveau und Wochentakt).
- **Fakten gelesen:** Herkunft der Wertpapierreihen und CFTC-Datensatz.

**Offen mit Ort:**
- **Bau:**
  - Quellen aus M §9.3 (CISS/BLS, Tankan, fiscaldata, HOUST/PERMIT, SOFR/WRESBAL, CFTC-Finanzterminbericht JPY);
  - Stablecoin-Depeg gegen USD mit Datum;
  - Terminkalender je Region;
  - Kennung `quelle` der Wertpapierreihen richtigstellen (Rücksprache).
- **Von Hand:** Yahoo-Bedingungen zur Weiternutzung gespeicherter Daten nachlesen; BoJ-Termintage aus der Primärquelle.
- **K:** K29, K40, K42 mit historischer Klasse (E-222, `umlaufmenge_cg.db`), vollständigen Größen nach E-277 und dem 13-Wochen-Horizont.
- **Altwerkzeuge:** `p73`, `p74`, `p81` (Lücke CPI 10/2025) weiterhin nicht geprüft.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

*(**E-283/E-286** (16./17.12.): „Offen an F: F-B“ beantwortet (Ereignisroute); Stablecoins: Depeg als Ereignis, Mengen wöchentlich → beim Hebel Information; eigene Mail → F8.)*

# E-283 · F1: Ereignisroute — Ereignisse der Lage gelten als neue Information, der Dauerzustand bleibt Information und Bewertung; F vor O und E (16.12.2026)

**Nutzer 16.12.:** *„F1-b Ereignisroute“*. Vorlage: `Voranalyse_F_Regelwahl_16_12.md` §5, Fassung 2, nach Regelprüfung. Fassung 1
hatte „Geltungsbereich im Dauerzustand“ empfohlen; die Regelprüfung hat das widerlegt, weil E-133 genau diese Form geprüft hat.
Optionen: a F-B bleibt · **b Ereignisroute** · c Geltungsbereich im Dauerzustand · d nur Bewertung · e zurückstellen.

**Entschieden (b von 5):** F-B (E-170) wird **erweitert**. Die übrigen Teile von F-B bleiben unverändert: Sichten/G7, A1/S7, „Erweitert
E-165: die Schichten wählen auch ob und welche Regel“, Begründung E-133/E-151.

> **F-B, Fassung 2:**
> - **Regelwahl:** mehrere Regeln, gewählt nach **neuer Information**. Dazu gehören:
>   - der Tageszustand des Markts;
>   - Ereignisse je Asset;
>   - **Ereignisse der Lage aus M** (E-278 bis E-282), jeweils mit „bekannt am“ samt Uhrzeit UTC: Zustandswechsel der Kryptophase und
>     der Makrolage je Region und global, Termine aller Regionen (V38), Schock/Krise, Depeg, Kapitulation (E-229).
> - **Wirkung:** Eine Regel darf an einem solchen Ereignis **auslösen** oder für ein **vorab festes Fenster sperren**. Gilt erst, wenn sie
>   nach ihrem Maßstab trägt: beim Hebel Messnorm gepoolt über die Ereignisse (V37) und Niveau-Freigabe (E-262); im Spot nach dem Maßstab
>   der Zeile (E-242, E-268).
> - **Dauerzustand:** Die langsame Lage (Regime, Trend, Makro) bleibt **Information** plus **Bewertung** (Rückblick je Ereignis mit
>   Fallzahl, E-223/E-277). **Du gewichtest.** Kein Deckel aus dem Dauerzustand auf Auslösung und Einstieg.
> - **Schutz:** bleibt die eigene ATR des Assets (2.681). Die **Risikoseite** (Lage → Hebelstufe, Verkleinern, Schließen) entscheidet
>   **F3** — auch, ob sie aus dem Dauerzustand wirken darf.
> - **Alarme** ohne Messung (wie Z-3) sind Information: → F3/F8.

**Termin und Takt (Regel 1, E-132 bleibt):**
- Ein Termin ist ein datiertes Ereignis. Auslöser ist die **neue Information am Termin**: Entscheid, Überraschung, veröffentlichter Wert,
  bekannt am mit Uhrzeit. Das Datum ist nur die Ausführungszeit (Belege E-220, E-221, V38; Scheideweg K5/R1).
- Eine Regel „an jedem Termin“ ohne Inhaltsbedingung bleibt nahe am Takt.
- Ob **rein periodische** Termine (Funding-Abrechnung, Optionsverfall) Ereignis oder Takt sind, bleibt deine Entscheidung (Scheideweg E1)
  → K, sobald ein solcher Kandidat ansteht.

**Deine Haltungen:**
- Die Haltung vom **01.10.** (kein Deckel und keine Signalregel aus Makro) **bleibt für den Dauerzustand**. Für **Lage-Ereignisse ist sie
  mit F1-b bewusst geöffnet** — nur gemessen.
- Die Kernaussage vom 06.11. wird über Ereignisse erfüllt.
- E-220 „je Ereignis gemessen, nicht je Zyklus“ ist eingehalten. Damit ist die Spannung aus E-281 beantwortet (F12).

**Riegel (Vorgaben, folgen aus stehenden Regeln):**
1. **Parameter:** Die Schwellen der Lage werden als Bedingung zu Parametern mit Auswahlregel vorab (E-278 bis E-282). Nachbesserungen nach
   dem Blick zählen nicht als Bestätigung (E-279, E-280; E-281 EM-Mehrheit 4 von 7 und „schwach“ = 200 T).
2. **Selbsttest:** mit Nullwelt in der Zeit **samt Ballung** vor dem ersten Blick (E-257), dazu die Formenprobe.
3. **Informationszeitpunkt:**
   - „bekannt am“ mit Uhrzeit UTC, im Echtzeitstand (E-281);
   - Ertrag erst **nach** dem Informationszeitpunkt (Prüfregel 26.10.);
   - kein Tageswert am Stundenanker desselben Tages;
   - beim Hebel nur **täglich** bekannte Größen. Wöchentliches und Monatliches (Bilanz, Flut, CLI, Gegenlauf) ist dort Information.
4. **Alte Kandidaten** „an Ereignis Y“ (REGEL0, Kern-Short, schon gemessene Termine O52/G7-S8/p59; dazu der nur vorgemerkte Arm E-178): nur über die Öffnung von
   E-156 durch dich, mit Reproduktion (R-R11, bei REGEL0 einschließlich E-133).
5. **Verblindung:** Lage- und Termin-Ideen sind nicht verblindbar (E-200 A). Die Wege sind andere Assetklassen, Ereignisse und die
   Prüfzeit. Für die Kryptophase gelten die Schutzmaßnahmen aus E-278. „Gesehen 16.12.“ (E-281, E-282) wird mitgeführt.
6. **Mehrfachtest:** Die Zahl der geprüften Ereignistypen wird je Messplan ausgewiesen; auf der Prüfzeit gilt Holm über alle Tests (E-200).
7. **Regel 3:** Die Lage ist marktweit. Beim Hebel ordnet sie **nie je Asset** (Beta, Gleichlauf, Reaktion je Asset).
8. **Gepaarter Vergleich** (2.556, E-165): „Regel B statt A nach Ereignis“ und „Sperre im Fenster“ werden im Fenster gegen außerhalb
   gemessen. Eine Sperre lohnt nur bei Umkehr.
9. **Fenstergrenze:** Gezählt werden **unabhängige Ereignisse**, nicht Tage im Fenster. Ein Fenster, das den Zustand im Wesentlichen
   abdeckt, ist ein Geltungsbereich (F1-c, **nicht gewählt**). So bleibt die Ereignisroute keine Hintertür.
10. **Machbarkeitszeile E-265:** Gezählt werden Blöcke **mit Fällen**. Ereignisse mehrerer Regionen im selben Block zählen einmal. Dazu
    kommt der zweite Stopp (Auflösung).

**Folgen für die übrigen F-Fragen (Vorgaben, widersprechbar):**
- **F2 Hebel Long/Short:**
  - Regelwahl aus Lage-Ereignissen ist zulässig; der Dauerzustand bleibt Information.
  - Short an Lage-Ereignissen ist zulässig. „Short nur im Bärenmarkt“ als Dauerzustand nicht (§27.22). Kern-Short ist ein alter Kandidat
    (Riegel 4, E-253).
  - Niveau je Regime ist Information (E-262 „gehört zu F“, Muster E-107); eine Freigabe je Regime wäre F1-c.
  - **Regime-Schutz im Urteil:** E-257 bleibt (MA5b nicht beschlossen). F gibt damit **keinen** Regime-Schutz. Eine Notbremse je Regime
    wäre eine Änderung von E-257 und braucht eine eigene Vorlage. Eine Sperre ab einem Ereignis (z. B. Eintritt Bärenmarkt) ginge über K.
  - Die Kryptophase steht als **Auskunft im Messbericht und in der Mail**. Das Maßstab-Register ändert sich nicht.
- **F4 Spot Alt:**
  - Ein Wechsel der Kryptophase ist als Ereignis zulässig, aber **praktisch leer**: Im Messfokus kommt er 1–2 Mal vor, nicht regional
    poolbar → Stopp E-265.
  - Kein Regimeschalter im Dauerzustand (V10 bleibt).
  - V36 „Gewichtung nach der Lage“ = Einstieg/Meiden als Ereignis-Kandidat in K oder Bewertung. Die Größe ist F3. Vorbehalt G20/E.
- **F5 Makro-Bestätigung der Schritte (alle Strategien):** Eine Bestätigung aus dem **Dauerzustand** wäre ein Deckel und ist nach F1-b
  **nicht zulässig**. Ein Makro-**Ereignis** als Zusatzbedingung eines Schritts ist ein Kandidat in K. Der Makrostand steht als Information
  daneben (E-220 V1). **F5 ist damit erledigt, keine eigene Frage mehr.**
- **F6 Phasenbild und Wirkungsbild:** Information plus Bewertung. Ihre Ereignisse dürfen Regel-Kandidaten werden (→ K).
- **F7 Ideen aus M** (alle „gesehen 16.12.“, gereiht in K nach Ziel-Lücken E-264):
  - **M-a** (Notenbank-Termin/Zinsüberraschung): Ereignis-Kandidat. Termine sind schon gemessen (O52, G7-S8 kein Befund) → Riegel 4, Arm E-178.
  - **K42** (Reaktion an Termintagen): **Risiko-Kandidat mit W-IV** (F3), nicht je Asset ordnend (Regel 3).
  - **M-b:** nur der **Zinsschritt am Ankündigungstag** (Fed, EZB amtlich täglich; BoE über SONIA; BoJ erst mit amtlicher Reihe = Bau). Die
    Bilanzseite und der Gegenlauf (monatlich) sind beim Hebel Information, im Spot zulässig (E-281).
  - **M-c** (Kurve kehrt sich um bzw. entinvertiert) und **M-d** (Öl nach Straffung/Inversion): beide ereignisbasiert. M-c hat Horizont 1–3 M,
    gilt also nur im Spot und hat rund 9 Inversionen (Stopp E-265 wahrscheinlich). M-d zielt auf Öl → Multiasset/E.
  - **K29/K40** (Gleichlauf) und „Finanz-Vorläufer“: Information bzw. Bewertung.
- **F9 Regionen:**
  - Ereignisse aller Regionen nach Regel R (E-281): eigene Zeile für USD/EUR/JPY/GBP/CNY/CHF, übrige über die Region. Die Kryptophase ist
    nicht regional.
  - Vor dem Betrieb (Ort „vor Betrieb“, Leistungsliste §8; Inhalt E-282 Punkt 5): Abdeckung je **genutzter** Region nachweisen.
- **F10 REGEL0:**
  - Eine Anwendungsbedingung aus Lage-Ereignissen ist **nur über Riegel 4** zulässig (Öffnung E-156, Reproduktion inkl. E-133; REGEL0-nahe
    Regeln sind auf der Prüfzeit nicht blind, E-200) → Wiedervorlage in **R** (E-199 Ast a).
  - Aus dem Dauerzustand nicht.
  - REGEL0 als Spot-Kaufzeitpunkt bleibt verworfen (E-132).
- **F11 Sperren aus Tageszuständen** (`oi_aenderung`, funding, E-224): → **K**. „Neue Information“ nach F-B ist nicht dasselbe wie nach
  E-156: K prüft E-156/F-C und die Regel-3-Frage „Querschnitts-Fünftel als Sperre“ (E-264).
- **F12:** erledigt (siehe oben).

**Noch offen in F:** **F3** Risikoseite (W-IV, K42, Schock/Depeg/Flut als Regel oder Alarm) und **F8** Mail und Statusseite je Kennzeichnung.
F13 Multiasset → E.

**Nicht in F entschieden, offen mit Ort:**
- Regime-Schutz im Hebel-Urteil → eigene Vorlage nur auf Wunsch (E-257).
- Periodische Termine Ereignis oder Takt → K (Scheideweg E1).
- Öffnungen von E-156 für REGEL0 und Kern-Short → R bzw. K.

**Reihenfolge (ändert E-219):** F kommt **vor O und E** (Nutzer 16.12.: *„Weiter mit F“*). Das kehrt zu E-218 zurück: E-219 hatte F nur
wegen M nach hinten geschoben, und M ist abgeschlossen (E-282). O übernimmt die Darstellung (V13), E die Zeile Multiasset (G21) und den
Vorbehalt G20.

*Gegenprüfung 16.12.* (Regelprüfung, nur lesend), eingearbeitet:
- Haltung 01.10. nur für den Dauerzustand.
- Risikoseite samt Dauerzustand an F3; F5 als Folge erledigt; Alarm → F3/F8.
- Übrige F-B-Teile unverändert.
- Regime-Schutz und Pflichtauskunft nicht durch F geändert.
- U-B → E-262/E-107; V27 → „vor Betrieb“; Termin/Takt neu belegt.
- K42 → Risiko; M-b nur Zinsschritt; M-c/M-d gleich behandelt.
- F4 praktisch leer; F10 nur über Riegel 4; F11 mit Vorbehalt E-156.
- Riegel 7–10 ergänzt; Riegel 3, 5, 6 erweitert.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

*(**E-284** (17.12.): F3 entschieden → **E-284** (Risikoseite wie Ereignisroute).)*

*(**E-285** (17.12.): der Satz „Termin und Takt“ ist präzisiert: für Senken/Schließen laufender Hebel-Positionen darf der angekündigte Termin schon vor dem Inhalt wirken, nur gemessen → **E-285**.)*

*(**E-286** (17.12.): Information + Bewertung liegen zu **jedem** Ereignis vor, nicht nur im Dauerzustand → **E-286** (Vorgabe aus Nutzer-Hinweis).)*

*(**E-287** (17.12.): periodische Krypto-Termine eingeordnet: Monats-/Quartalsverfall wie E-285, Tägliches/Wöchentliches/Abrechnung = Takt → **E-287**.)*

*(Klarstellung (Gegenprüfung 17.12.): Spot Kern — Zone/Kapitulation (E-229) und Pause an q (E-272) bleiben; q ist die Lage des Assets (E-64), kein Regime/Trend/Makro, also kein „Dauerzustand“ im Sinn von F-B Fassung 2.)*

# E-284 · F3: Die Risikoseite laufender Trades folgt der Ereignisroute — Senken oder Schließen an Ereignissen nur, wenn gemessen; nie aus dem Dauerzustand (17.12.2026)

**Nutzer 17.12.:** *„F3-b Ereignisroute“*. Vorlage: `Voranalyse_F_Regelwahl_16_12.md` §7, Fassung 2 nach Regelprüfung. Optionen: a gesperrt ·
**b wie Ereignisroute** · c auch aus dem Dauerzustand · d nur Bewertung · e zurückstellen.

**Entschieden (b von 5):** F-B Fassung 2 (E-283) gilt auch auf der **Risikoseite**:
- **Was erlaubt ist:** An einem **Lage-Ereignis** oder einem **schnellen Tageszustand** darf eine Regel empfehlen, eine **laufende** Position zu
  senken oder zu schließen bzw. die Hebelstufe zu senken. Das gilt für Hebel Long und Short, im Spot für die Größe (V36).
- **Wann es gilt:** erst, wenn die Regel **trägt**:
  - **Gepaarter Handlungsvergleich** (E-165): Risiko gesenkt **gegen** verlorene Chance, brutto. Kosten für Schließen und Wiedereröffnen
    kommen nachgelagert (Regel 2).
  - **Nach Abzug der ATR-Fortschreibung** (O53, E-196).
  - Riegel 1–10 aus E-283 gelten.
- **Nie aus dem Dauerzustand** (Bärenmarkt, Straffung, Risk-off als Zustand).
- **Entscheidung und Handlung bleiben bei dir** (E-44, H15/E-248; keine Handels-API, E-271 KS2). Das System **empfiehlt** nur.
- **Deine Haltung vom 01.10.** („in den laufenden Trades selbst bewerten“) ist damit **für laufende Trades an Ereignissen geöffnet**, nur
  gemessen. Für den Dauerzustand bleibt sie.
- **W-IV** (E-196, mit W-XV Punkt 4) wird **anwendbar, sobald es trägt**, und füllt dann den Platz „Risiko quer“ (E-271) in der Spalte Führung
  (E-247). Bis dahin ändert sich **nichts**.

**Vorgaben (folgen aus stehenden Regeln):**
- **Termine:** sind schon gemessen (O52, G7-S8, p59; Arm E-178 nur vorgemerkt) und damit alte Kandidaten. Nur über die Öffnung von E-156 durch dich, mit
  Reproduktion (Riegel 4).
- **Schnelle Tageszustände** (Funding/Carry): Kandidaten über K (F11).
- **Wöchentliches** (Flut, Stablecoin-Mengen, Bilanzsprung): beim Hebel nur Information (Riegel 3).
- **Spot:** Eine Schutz- oder Größenregel ist ein Kandidat in K, gemessen gegen Halten mit Entnahme bzw. die Bodenlogik (E-270, E-271).
- **Ein Fenster „ab Wechsel in Risk-off“** wird schnell zum Dauerzustand (Episode ≈ 22 Handelstage) → Riegel 9.
- **Aussicht ehrlich gemischt:** 2.681 fand über die ATR hinaus nichts; p59 F2 hat den Termin als Gewicht nicht belegt; seltene Regeln
  erreichen die Messnorm vielleicht nicht (E-247).

**Nicht entschieden:**
- **F3.2** — darf eine Risikoregel **vor** einem angekündigten Termin wirken, ohne dessen Inhalt zu kennen? Eigene Frage.
- Welche Ereignisse Risiko-Kandidaten werden → K.
- Der Messplan W-IV samt eigenem Ja → P3.
- Ausgabeort (Mail, H15, Statusseite) → F8/O.
- W-IV ↔ O13 (E-247) → K.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

*(**E-285** (17.12.): F3.2 entschieden → **E-285** (vor dem Termin nur Senken/Schließen laufender Hebel-Positionen).)*

# E-285 · F3.2: Ein angekündigter Termin darf schon vor seinem Inhalt zum Senken oder Schließen laufender Hebel-Positionen raten — nur gemessen, kein Meiden, kein Auslöser, nicht Spot (17.12.2026)

**Nutzer 17.12.:** *„T-b vorher nur senken“*. Vorlage: `Voranalyse_F_Regelwahl_16_12.md` §8, Fassung 2 nach Regelprüfung. Optionen: a erst nach dem
Inhalt · **b vorher nur Senken/Schließen** · b weit (zusätzlich Meiden) · c vorher auch Auslöser · d je Terminart in K · e zurückstellen.

**Entschieden (b von 6):**
- Ein **angekündigter Makro-Termin** darf in einem **vorab festen Fenster** vor seinem Inhalt eine **Risikoregel** tragen: Er darf zum
  **Senken oder Schließen laufender Hebel-Positionen** raten, Long und Short.
- Das gilt erst, wenn die Regel **trägt** (Maßstab E-284: gepaarter Handlungsvergleich brutto, Abzug ATR-Fortschreibung, Riegel E-283).
- **Nicht erlaubt:**
  - **Meiden** (keine neue Position vor dem Termin): bleibt Einstiegsseite nach E-283/E-224 und braucht eine Inhaltsbedingung. Gemessen ist es
    schon (p59 F2, nicht belegt).
  - **Auslöser** vor dem Inhalt: Die Richtung ist unbekannt. Die Drift vor FOMC ist in den USA seit 2015 verschwunden (Kalender-K5, Recherche 22.10.).
  - **Spot**: Ein 2-h-Ausschlag ist dort unerheblich; E-148/E-132.
- **Präzisiert E-283 „Termin und Takt“:**
  - Für Senken/Schließen laufender Hebel-Positionen darf der **angekündigte** Termin ohne Inhalt wirken, denn vorab bekannt ist die
    **Schwankung** (p59 F1).
  - Für alles andere bleibt die neue Information am Termin der Auslöser.
- **Lesart bestätigt:** Dein Satz vom 15.10. (*„Terminangabe relativ sinnfrei ohne Werte“*) betrifft die **Richtung**, nicht die Schwankung.
- **W-XV Punkt 4** (in W-IV) ist damit anwendbar, **sobald es trägt**. O52 bleibt unverändert.

**Riegel (Vorgaben, zusätzlich zu E-283/E-284):**
- **Fenster:** Obergrenze ≤ 1 T, widersprechbar. Fenster und Geometrie → P3.
- **Messung:** stündlich; Zielgröße Liquidationsnähe/MAE wie W-IV, nicht die Tagesrendite. Ausführung von Hand mit realistischer Vorlaufzeit
  (H15, keine Handels-API).
- **Nullwelt:** dieselbe Uhrzeit an Werktagen ohne Termin; Selbsttest mit Ballung (Riegel 2); Holm über Terminarten × Handlungen × Fenster
  (Riegel 6).
- **Abdeckung:** Der Anteil der Werktage im Fenster wird ausgewiesen und begrenzt (Riegel 9). Termine mehrerer Regionen im selben Block zählen
  einmal (Riegel 10). Marktweit, kein Senken nach Beta (Regel 3).
- **Kalender:**
  - der damals geltende Kalender; Uhrzeit UTC je Region samt Sommer-/Winterzeit;
  - außerplanmäßige Sitzungen haben kein Vorfenster und laufen über Schock/Ereignis (E-279);
  - die FOMC-Liste (`agent/cycles.py`, bis 12/2027 vorläufig) braucht **jährliche Pflege**.
- **Datenlage:** Zielbild alle Regionen (V38). **Erhoben ist heute nur die USA**; die übrigen Kalender sind Bau. Abdeckung je genutzter Region
  vor dem Betrieb (F9).
- **Alte Kandidaten:** Termine sind gesehen und gemessen → Riegel 4/5. Eine Bestätigung auf der Prüfzeit braucht grob ein Jahr.
- **Aussicht nüchtern:** 2.681 und p59 F2 sprechen dagegen, die Auflösung ist gering (~100 Termine).

**Nicht entschieden:**
- **F3.3** — periodische Krypto-Termine (Optionsverfall, Funding-Abrechnung), Scheideweg E1.
- Ob W-IV trägt → P3 mit eigenem Ja.
- Einzelne Termine → K.
- Ausgabeort → F8/O.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

*(**E-287** (17.12.): gilt auch für den Monats- und Quartalsverfall der Optionen → **E-287**.)*

# E-286 · Vorgabe aus Nutzer-Hinweis: Zu jedem Ereignis liegen Information und Bewertung vor — die Handlung entscheidet der Nutzer (17.12.2026)

**Nutzer 17.12.:** *„wichtig ist das die Information und die Bewertung vorliegen - was zu tun ist kann ich dann entscheiden.“* Hinweis, als
**Vorgabe** finalisiert (widersprechbar), Fassung nach Regelprüfung. Wortlaut: `Voranalyse_F_Regelwahl_16_12.md` §9.1.

**Vorgabe:**
- **Zu jedem Ereignis** der Lage, Termine eingeschlossen, liegen **Information** (was, wann mit Uhrzeit, Größe) und **Bewertung** (Rückblick mit
  Fallzahl, E-223/E-277, „ungeprüft“) vor.
  - Das gilt **auch ohne tragende Regel**.
  - Reine Takt-Zeitpunkte bekommen keine eigene Bewertung.
  - Damit wird E-283 erweitert, das Information und Bewertung nur für den Dauerzustand verlangt hatte.
- **Wie bewertet wird:**
  - je Assetklasse (E-277); je Asset nur als Information (E-282); beim Hebel nie je Asset ordnend (Regel 3);
  - Fallzahl immer genannt; unter einer in P3 vorab gesetzten Grenze heißt es „zu wenige Fälle, keine Bewertung“; fehlt eine Quelle, gilt
    die Lückenregel (M §9.3).
- **Lücken ehrlich ausweisen:** Termine außerhalb der USA, Kryptophasen-Wechsel, Schock/Depeg, BoJ-Zinsschritt, Wöchentliches, Verfallsgröße,
  Funding je Abrechnung, Altcoin-Stunden vor 2023.
- **Entstehung:** am Desktop als feste Werte mit „gemessen bis“ (Muster O52). Bau in P3; in P2 wird nichts gerechnet (E-216).
- **Rolle einer Regel:**
  - Eine Regel ist **Empfehlung**, die Handlung ist deine (wie E-283 bis E-285).
  - Eine Sperre bleibt sichtbar („unterdrückt wegen …“).
  - **Das Ziel bleibt Signal** (E-223, E-247, E-251; Nutzer 24.11.). F3-b und T-b gelten unverändert.
- **Ausgabeort** bleibt E-223: Zusatz in einer Handlungsmail oder Statusseite. Eine **eigene** Mail wäre eine Ausnahme und bleibt die Frage in
  **F8**.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

*(**E-288** (17.12.): erweitert um die **Auswirkung** je Strategie, Horizont und Kombination, Gesamtmenge der Ereignisse L1–L12 taxativ.)*

# E-287 · F3.3: Monats- und Quartalsverfall der Optionen zählen wie ein Makro-Termin (E-285); tägliche/wöchentliche Verfälle und Funding-Abrechnungen sind Takt (17.12.2026)

**Nutzer 17.12.:** *„ja eher wie K-b“* (gemeint ist K-b′, die einzige K-b-Fassung der Vorlage). Vorlage: `Voranalyse_F_Regelwahl_16_12.md` §9.2,
Fassung 2 nach Regelprüfung. Optionen: K-a nur Information + Bewertung · **K-b′ wie E-285** · K-d je Kandidat in K · (K-c nicht zulässig).

**Dazu der Nutzer:** *„bin mir hier z.B. nicht sicher ob es eine Entscheidung ist oder fachlich eine eindeutige Einordnung des Themas geben
sollte.“*

**Was davon Einordnung und was Entscheidung war (nachträglich sauber getrennt):**
- **Fachliche Einordnung, eindeutig (Vorgabe):**
  - Ob ein periodischer Termin Ereignis oder Takt ist, hängt an **Häufigkeit** (Riegel 9) und **vorab gemessener Schwankung**, nicht an
    „Inhalt oder Uhrzeit“.
  - Tägliche und wöchentliche Verfälle sowie Funding-Abrechnungen alle 8 h sind **Takt** (Regel 1, Riegel 9).
  - Funding-Höhe und Größe der offenen Kontrakte sind **Tageszustände** → K (F11).
  - Ein Monats- oder Quartalsverfall gleicht in Häufigkeit und Ankündigung einem CPI-Termin. Nach E-285 folgt die **Gleichbehandlung**.
- **Echte Entscheidung war nur der Rest:** ob für den Monatsverfall die Tür zu einer Messung offen steht (K-b′), obwohl dort **keine Schwankung
  gemessen** ist (bei Makro-Terminen: p59 F1). Oder ob er nur Information + Bewertung bleibt (K-a). Beide Seiten hatten gleich viel für sich.

**Entschieden (K-b′):**
- Der **Monats- und Quartalsverfall** (Deribit, nach Kalender, ohne Größenbedingung) zählt wie ein angekündigter Makro-Termin nach E-285. Vor ihm
  darf eine **gemessene** Regel zum **Senken oder Schließen laufender Hebel-Positionen** raten. Kein Meiden, kein Auslöser, nicht Spot.
- **Information + Bewertung** immer (E-286).
- **Messbar ohne neue Daten:** Die Verfallstage sind bekannt; Stundenkurse ab 2023 geben rund 47 Monatsverfälle, also über 20 Blöcke. Kein alter
  Kandidat (nie gemessen, Riegel 4 greift nicht).
- **Riegel:**
  - **K15 klären vor jeder Messung um 08:00 UTC**: Verfall und Funding-Abrechnung fallen dort zusammen, und Tagesmerkmale kleben an Stunden
    (2.666).
  - Nullwelt 08:00 UTC an Tagen ohne Monatsverfall.
  - Offen für P3: nur BTC/ETH-Positionen oder alle (marktweit).
  - Die Riegel aus E-283 bis E-285 gelten.
- **Ehrlich:** Es ist nichts gemessen, die Literatur hält Kalendereffekte für abgeschöpft (Recherche 26.10., Scheideweg E1). Vor einer Messung
  ändert sich nichts.
- **Bestand berichtigt:** `agent/anlass_kalender.py` zeigte den Verfall nur bis zum Halt der Spot-Kette (05.10.). **Heute steht er in keiner Mail**,
  und aufgezeichnet wird nichts. Für Information + Bewertung nach E-286 ist das ein Bau in P3.

**Arbeitsweise ab jetzt** (Nutzer 17.12.: *„diese immer sauber fachlich aufbereiten“*): Jede Vorlage weist je Punkt aus, ob er **fachliche
Einordnung** (folgt aus Regeln und Befunden → Vorgabe, widersprechbar) oder **echte Entscheidung** ist (mehrere fachlich vertretbare Wege → Frage).
Gefragt wird nur das Zweite.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

# E-288 · Vorgabe aus Nutzer-Hinweis: Jede Lageänderung wird auf ihre Auswirkung eingeordnet — je Strategie, Horizont und Kombination, beide Seiten, Gesamtmenge taxativ (17.12.2026)

**Nutzer 17.12.** (zu F8): *„… jede lageänderung oder Alarm kann eine potentielle Änderung der Strategie bedeuten. Wichtig wäre hier die korrekte
Bewertung von Ereignis zur Auswirkung. … je nach Zeithorizont und Kombination. z.B. Schock Krise ist auch eine Chance, Spot kauf oder Enthebeln,
kurzfiristige, mittelfristige bzw. längerfristige Liquiditätsaussichten, etc. die Gesamtmenge musst du kennen.“*

Hinweis, als **Vorgabe** finalisiert (widersprechbar), Fassung nach Regelprüfung. Wortlaut und Tabellen: `Voranalyse_F_Regelwahl_16_12.md` §11.1–§11.5.
Erweitert **E-286** (Information + Bewertung je Ereignis) um die **Auswirkung**.

**Vorgabe:**
- **Gesamtmenge der Ereignisse** L1–L12 (§11.1):
  - Kryptophase · Krypto-Sturz · Zone/Kapitulation · Schock/Krise/Energieschock · Liquiditätsflut;
  - Geldpolitik (Zustand, Zinsschritt, Bilanz) · Risikoappetit · Konjunktur/Gegenlauf/Nachzügler · Zinskurve;
  - Stablecoin (USD-Depeg, EURCV-Depeg, Mengen) · Termine · Season-Ampel.
  - **Alle übrigen Kennzeichnungen** aus M sind mit Grund und Ort zugeordnet (kein Ereignis bis M-Nachtrag/K): Fiskal/Politik/Zölle/Geopolitik
    nur als Herkunft eines Schocks; Inflation/Arbeitsmarkt/Wachstum als Wechsel K; Kanal-Richtungen, Kredit außerhalb USA, ETF-Flüsse, Hacks,
    MiCA → M-Nachtrag/K; Halving = Takt.
- **Horizonte** (§11.2), Informationszeitpunkt und Wirkung getrennt:
  - kurz: Hebel, nur Ereignisse, nur täglich Bekanntes;
  - mittel: Spot Alt, Multiasset;
  - lang: Spot Kern, Spot Alt B1/B4.
- **Liquiditätsaussicht** kurz/mittel/lang: kurz und mittel Information + Bewertung, lang nur Information (E-281: ab 3 M kein Befund).
- **Handlungsarten je Strategie** taxativ (§11.3). Short heute nicht ausführbar, also keine Mail. Multiasset → E.
- **Beide Seiten:** Jedes Ereignis wird auf Risiko **und** Chance je Strategie und Horizont eingeordnet (z. B. Schock: kurz enthebeln, lang Spot-Chance,
  **wenn** die eigene Regel auslöst).
- **Kombinationen** (§11.4):
  - stufenweise, Regel vorab: alle Achsen bzw. eine feste Achse, nie die auffälligste;
  - gezählt werden unabhängige Episoden bzw. Blöcke;
  - Nullpunkt ist die Drift;
  - benannte Kombinationen sind „gesehen 17.12.“ (E-200 A), nur Bewertung.
- **In der Ausgabe** steht je Strategie der **Stand der Regel**, kein „kaufen“ aus einem Fakt (Regel 4). Signal nur, wo getragen. Die Handlung liegt bei dir.
- **Quellen:** Yahoo-Reihen (ROT) nie im Betrieb und nie als Bewertung; für Schock/Krise und Risikoappetit wird eine freie Quelle gebaut (P3).
- **Ausgabe, fachlich vorgegeben** (§11.6):
  - Phasenbild immer;
  - sofortiger Alarm bei Z-3 und bei kurz wirkenden Ereignissen mit offener Hebel-Position; EURCV-Depeg nach Muster Z-3 (Lesart, Definition fehlt);
  - keine Mail aus Meiden-Zeilen und für Short;
  - die Fallzahl entscheidet nie über die Mail;
  - kein Doppelversand.
  - §10.2 Punkte 2 und 3 sind ersetzt.

**Offen als Nutzerfrage F8 (§11.6):** welche Lageänderungen eine eigene Lage-Mail bekommen (A-c keine · A-a seltene große · A-b auch häufige Wechsel).

**Kein Code im Betrieb geändert. Betrieb unverändert.**

*(**E-289** (17.12.): F8 entschieden A-a, Kumulation als L13/Ausgabeanlass, F abgeschlossen.)*

# E-289 · F8 entschieden: eigene Lage-Mail bei seltenen großen Ereignissen (A-a); Kumulation als Lesart; F abgeschlossen; Leitlinie „einordnen statt Regel abbilden“ (17.12.2026)

**Nutzer 17.12.:** *„ok  A-a eher selten und groß, bei Kumulation von kleineren Ereignissen welche zu einer neubewertung führen sollten oder
fachlich als wichtige Auswirkung einzustufen sind wäre meiner Meinung nach auch eine relevante Information.“* — und als Hinweis *„damit es nicht
vergessen wird“*: das System soll *„eine intelligente Komponente (Ziel) mitbringen … keine stumpfe abbildung von Regeln und Parametern … (siehe Trichter,
regel0)“*. Fassung nach Regelprüfung; Volltext: `Voranalyse_F_Regelwahl_16_12.md` §11.7, §11.8.

**Teil A — Entscheidung (Nutzer): A-a.** Eine eigene, gebündelte Lage-Mail (Ausnahme von E-223) kommt bei:
- Schock, Krise und Energieschock;
- Krypto-Sturz;
- Wechsel der Kryptophase;
- Flut Beginn/Ende;
- marktweitem Depeg großer USD-Stablecoins;
- Zustandswechsel der Geldpolitik (nicht jeder Zinsschritt);
- Gegenlauf Beginn/Ende;
- Kurvenumkehr.

Je Strategie zeigt sie Auswirkung und Stand der Regel. Der EURCV-Depeg und Z-3 bleiben sofortiger Alarm (E-288). Die Menge (~10–20 Maildays) ist
geschätzt und wird beim Bau gezählt. Die Spannung zu „jede Mail eine Handlung“ ist gemildert, nicht aufgelöst; mit A-a angenommen (wie V31).

**Teil B — Lesart (widersprechbar): Kumulation ist ebenfalls Anlass.**
- **K-1 Breite = L13:**
  - Ereignis ist der Übertritt eines Anteils gleichgerichteter kleiner Wechsel über eine Grenze, mit Hysterese, Mindestfrist und begrenztem Anteil der
    Tage über der Grenze.
  - Baut auf den Zählungen aus E-279/E-280 auf; „bekannt am“ = spätestes „bekannt am“ im Echtzeitstand.
  - Beim Hebel nur Information.
  - Grund ist die Nutzervorgabe; die Wende-These ist ungeprüft, das Beispiel 2022 „gesehen“.
  - Parameter vorab in P3, Holm; ein Signal nur über K.
  - Ausdrücklich eine **Hilfsgröße**: Breite ist nicht Größe der Auswirkung.
- **K-2 Neubewertung:**
  - Nur Ausgabeanlass, ohne Bewertung und ohne Weg zum Regelkandidaten.
  - Anlass ist ein Wechsel der überwiegenden Seite je Strategie × Horizont, bei mindestens 2 beteiligten kleinen Ereignissen, außerhalb des Bands, mit
    Hysterese. Stufenwechsel lösen nichts aus.
  - **Nicht baubar**, bis die Zusammenführung definiert ist (P3).
- **Menge:** Kumulationsanlässe zusammen höchstens in der Größenordnung von A-a, gezählt ohne Blick auf Kurse; sonst wird der Nutzer gefragt.

**Teil C — Leitlinie für P3 (Hinweis, keine Entscheidung):**
- Das System soll **einordnen** statt Regeln abzubilden. Das ist verwandt mit 28.10. und 06.11. und geht darüber hinaus.
- **Spannung offen:**
  - G7 (abgeschlossen 02.12.): Sicht-Gutachten und finales LLM tragen auf diesen Fragen nicht; U4/U7 sind offen.
  - Gesamtplan §3: LLM-Urteile über dieselben Zahlen trennen nicht.
  - E-187: Das LLM urteilt nicht über die Zukunft.
- **Bis P3:** LLM-Urteile sind Information, bis eine Messung trägt. Ob eine intelligente Komponente einordnet oder auslöst, entscheidet P3 mit eigener
  Messung. **Vorgemerkte Nutzerfrage für P3:** Öffnung von E-187.
- **Prüffrage an jede Vorlage:** *bildet das nur eine Regel ab, oder ordnet es ein?*
- Das Urteil zu Trichter/REGEL0 geht als Eingang an **R** (E-199, F10).

**F ist abgeschlossen** (E-283–E-289). **Nächste Punkte:** O, E; R (Wiedervorlage REGEL0 nach F10); K/H zuletzt (E-218/E-219/E-283). Die M-Nachträge
aus F stehen gesammelt in der Leistungsliste §8.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

# E-290 · Vorgabe aus Nutzer-Hinweis: eigener P2-Block **IK — wie und wann eine intelligente Komponente (LLM u. a.) eingesetzt wird**, mit Literaturstand; ergänzt E-216 (17.12.2026)

**Nutzer 17.12.:** *„ok - weiter mit O - zu deiner Anmerkung intelligente Komponente - hier ist für mich nicht nur das Thema einem LLM Fragen zu
stellen, auch der Ansatz sollte geprüft werden wie und wann ein LLM eingesetzt werden kann. Das sollte u.U. ein eigener Block sein - z.B. Dashboard -
Makro Bewertung, Signale, Risiko, Abhängigkeiten bewerten, Warscheinlichkeiten, etc. Hier sollte es auch bereits Literatur und weitere Erkenntnisse
geben.“*

Hinweis, als **Vorgabe** finalisiert (widersprechbar), Fassung nach Regelprüfung.

- **Neuer Block IK in P2.**
  - **Ergänzt E-216** (P2-Liste vor Beginn); die Frist E-217 (08.01.2027) bleibt. Was dann unfertig ist, geht mit Stand in den Grundsatz.
  - Name „IK“, weil „I“ mit Gesamtplan §4.0 „Stufe I“ und I1–I3 vom 28.10. kollidiert.
- **Frage:** Wo bringt eine intelligente Komponente einen **belegbaren** Beitrag, in welcher Einsatzart, unter welchen Bedingungen? Das ist mehr als „einem
  LLM Fragen stellen“; das ist nur **eine** Einsatzart.
- **Startliste, taxativ erst nach Abgleich** mit der Recherche und dem Schema vom 28.10. (`Voranalyse_Dashboard_LLM_28_10.md`: I1–I3, A1–A6, P1–P9).
  Abgeleitet wird sie aus: Leistungsliste (Zeilen × Spalten + Quer) + Forschungsseite + Ausgabe (Dashboard, Mail, Dialog) + Betrieb.
  - **Bereiche:**
    - Dashboard/Aufbereitung
    - Makro-Bewertung regional/global
    - Lage-Ereignisse und Auswirkung (E-288)
    - Kumulation/Zusammenführung (E-289 K-2)
    - Abhängigkeiten/Wirkungsketten (E-277)
    - **Potential je Asset im Querschnitt** (übergeordnetes Ziel)
    - Signale je Strategie (Einstieg, Führung, Ausstieg)
    - Risiko
    - Wahrscheinlichkeiten
    - Gewichtung/Allokation (V36, E-240)
    - Kandidaten und Forschung (K, Messplan P3)
    - Rückschau/Bewährung
    - Plausibilität der Daten
    - Mail
  - **Einsatzarten:**
    - aufbereiten
    - Text → Struktur (Ereigniserkennung; A1 Ereignis-Leser schon gebaut, G7-S7 gemessen)
    - Befund-Gedächtnis (A3)
    - einordnen
    - begründen/erklären
    - Dialog/Antwort auf deine Frage
    - Ideen und Kandidaten erzeugen (W-XVIII)
    - Gegenstimme
    - Wahrscheinlichkeit schätzen
    - Prognose mit anderen Modellen (Zeitreihen)
    - auslösen
- **Spannung, offen vorgelegt:** „Wahrscheinlichkeit schätzen“ widerspricht dem Prinzip P3 vom 28.10. (*das LLM nennt keine eigene Wahrscheinlichkeit*)
  und E-187. Die Spannung wird in IK aufgelöst, nicht hier.
- **Eigene Befunde als Eingang:**
  - G7 (abgeschlossen 02.12.; Sichten und finales LLM tragen auf diesen Fragen nicht, U4/U7 offen)
  - Kontamination/Wissenshorizont
  - Kontingent je Modell
  - nur kostenfreie Modelle
  - E-187
  - W-I
  - **E-202** (Prüfblock still „bis zu einem Ersatz der LLM-Nutzung“; IK ist dieser Ort)
  - Inventar der LLM-Rollen im heutigen Betrieb
- **Literaturstand** (`Recherche_LLM_Einsatz_17_12.md`, 41 Quellen, Angaben zum Teil nur aus Abstracts, vor Verwendung an der Quelle prüfen):
  - Die Literatur **stützt G7**: Ein LLM-Urteil über dieselben Zahlen bzw. LLM-Handelsagenten tragen auf breiter Basis nicht.
  - **Kontamination** ist schärfer als angenommen: Ein Hinweis zum Stichtag im Prompt reicht nicht.
  - Belegt ist **Text → Struktur mit anschließender Messung**: Notenbank-Tonmaß, EZB-Ereignisindex (Wahrscheinlichkeit × Schwere).
  - **Ensemble-Wahrscheinlichkeiten** für Ereignisfragen sind nahe an Profi-Niveau, für Kursrichtungen nicht belegt.
  - Belegte Grenzen: Nichtdeterminismus, Prompt-Abhängigkeit, Übervertrauen in Erklärungen.
- **Was IK entscheidet:** je Bereich × Einsatzart, **ob und mit welchem Prüfweg** etwas in den Messplan P3 kommt, und was **ohne Messung** als „ungeprüft“
  zulässig ist (Stufe C nach E-187).
  - Ob eine Komponente **einordnet oder auslöst** (Öffnung E-187), bleibt eine Grundsatzfrage an dich **unter Messvorbehalt** (E-289 C, Gesamtplan
    §4.0, E-216).
- **Form:** Recherche + Voranalyse + Abstimmung, keine Messung.
- **Stellung:**
  - **nach O** (O lässt Plätze je Bereich, OB6);
  - **vor R, K und H**, weil IK Eingang ist für R (Urteil Trichter/REGEL0, E-289 C), für K (Text → Struktur als neue Information, E-264) und für H (Rolle
    in der Architektur);
  - **zu E unabhängig**.
- **Reihenfolge P2:** N ✔ → M ✔ → F ✔ → O → IK → E · R · K/H zuletzt.
- **Ändert die Antwort „Umbau oder Neubau, mit welchem Ziel“ (E-206)?** Ja.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

# E-291 · O: Das Dashboard wird eine native Android-App (Flutter); Verbindung über Tailscale, Tunnel später in der App; Bau in P3 (17.12.2026)

**Nutzer 17.12.:** *„Native App (Flutter)“*. Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §3.5–§3.7. Vorher der Eingang:
*„komfortable Android App wo die unterschiedlichen Bereiche und Dateils ersichtlich sind … Statusseite … überladen … all in One Lösung … eigener
Tunnel ohne zusatzsoftware“*, und *„gmail nur nebenbei“*.

**Entschieden (OB1):** Das Dashboard wird eine **native Android-App mit Flutter**. Die Web-App bleibt Rückfall, falls der Bau in P3 hakt.

**Fachlich vorgegeben dazu** (§3.6, widersprechbar):
- Kein selbst gebauter Tunnel und kein eigener VpnService, weil Android eine VPN-App je Profil zulässt und ein eigenes Protokoll ein Sicherheitsrisiko ist.
- Die Verbindung läuft über **Tailscale**:
  - **Stufe 1:** über die vorhandene Tailscale-App;
  - **Stufe 2 (Kann):** Tailscale **in die App eingebettet**, erst wenn das Paket stabil bzw. offiziell ist und ein eigener Dauertest am Handy hält.
- **Gliederung** Übersicht → Bereich → Detail, abgestimmt als Entwurf in O (OB10).
- **Mail** bleibt Archiv und Rückfall (Z-3 RG-6); Hauptkanal der Benachrichtigung wird die App (OB2).
- **Bau in P3** (E-206, E-216); Installation per ADB vom Desktop; Werkzeuge kostenfrei (Android Studio, Flutter).
- Der Aufwand von **~8–14 Sitzungen** ist geschätzt, nicht belegt.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

# E-292 · O: Benachrichtigungen der App über Google FCM, Inhalt nur Art + Kurztitel (17.12.2026)

**Nutzer 17.12.:** *„Google FCM“*. Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §3.8.

**Entschieden (OB2):** Die App wird über **Google Firebase Cloud Messaging** benachrichtigt (kostenloses Firebase-Projekt mit Google-Konto, kein
Gmail-Postfach, Play-Dienste am Handy). Damit kommt ein Alarm auch an, wenn der Tunnel gerade nicht steht.

**Fachlich vorgegeben dazu** (§3.8, widersprechbar):
- Eine Benachrichtigung enthält nur **Art und Kurztitel**, keine Bestände und keine Beträge; die Details lädt die App über den Tunnel.
- Benachrichtigt wird genau, was eine Mail bekommt (E-223/E-288/E-289), nie mehr. Je Art gibt es eine Kennung für Ton und Wichtigkeit am Handy.
- Die Mail läuft parallel als Archiv und Rückfall.
- Bau in P3. **Schlüssel** (berichtigt 17.12. nach Gegenprüfung):
  - Am NB liegt das **Dienstkonto-JSON** (privater Schlüssel, FCM v1) außerhalb des Repos bzw. in `.gitignore`. In `.env` steht nur der Pfad dazu.
  - Das Dienstkonto hat nur das Senderecht für FCM.
  - Die Datei wird wie `.env` nie zwischen den Geräten übertragen und erscheint nie in Export oder Log.
  - `google-services.json` am Handy ist kein Geheimnis; ihr API-Key wird auf die App beschränkt (Paketname + SHA-1).
  - Das Geräte-Token wird über den Tunnel ans NB gemeldet und nur dort gespeichert, nicht in Exporten.
  - Die Kennung je Art wird als **Android-Benachrichtigungskanal** umgesetzt; Alarme mit hoher Priorität.

**Nachtrag 17.12. (Nutzerfrage „sofort sichtbar, Asset-Daten, Einstellungen — über FCM?“, Voranalyse O §3.9):** FCM ist **nur die Klingel**. Dashboard-Inhalte, Asset-Daten und Einstellungen laufen über die **direkte Verbindung App ↔ NB im Tunnel**: Live-Verbindung bei offener App (Änderungen in Sekunden), letzter Stand mit „keine Verbindung“-Hinweis ohne Tunnel. Jede Einstellungsänderung braucht Anmeldung, Rückfrage alt → neu, Prüfung am NB, Protokoll und Rücknahme; kein Handel. Welche Einstellungen die App bekommt, wird je Einstellung nach dem Inventar OB11 entschieden.

**Kein Code im Betrieb geändert. Betrieb unverändert.**

---

# E-293 · O: Das Lage-Dashboard wird ein eigener Reiter „Lage“ — die App hat vier Reiter (17.12.2026)

**Nutzer 17.12.:** *„Eigener Reiter Lage“*. Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §4.6 (Fassung 2 nach Gegenprüfung).

**Entschieden (OB14):** Die App hat unten **vier Reiter**: Übersicht · **Lage** · Assets · Einstellungen. Die Lage-Kopfzeile und die Kachel 4 bleiben als Einstieg und führen in den Reiter.

**Inhalt des Reiters** — das ist keine Entscheidung, sondern fachlich vorgegeben in §4.6:
1. **Kryptophase** nach E-278: Weg bis „Aufwärts“, „Tief hält seit n Tagen“ und Rückfall-Abstand.
2. **Wechsel je Lage-Größe** L1–L13 (F §11.1):
   - je Zeile alle Nachbarzustände, symmetrisch;
   - nur die Bedingungen, die sich ändern müssen;
   - „bekannt am“ und Lücke an Ort und Stelle.
3. **Wirkungsbild je Assetklasse** (E-277, E-288): Median, Drift, Band und n; Befund nur nach Messnorm. Anleihen und Dollar erscheinen als Kanal.
4. **Episoden seit 2013** aus M §5.3, einzeln und ohne Quote.

**Grund:** Die Lage ist die Eingangsgröße aller Strategien (Regime vor Lage des Assets). Das vollständige Dashboard ist zu groß für das Detail einer Kachel.

**Nicht entschieden:**
- **OB15**, die Bedeutung der Farben (F-a oder F-b);
- der Bau, der in P3 kommt.

Am Betrieb ändert sich nichts.

---

# E-294 · O: Farbe heißt Bewertung je Strategie — Grün Chance, Rot Risiko, Grau kein Befund (17.12.2026)

**Nutzer 17.12.:** *„F-a Bewertung“*. Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §4.6, OB15.

**Entschieden (OB15 = F-a):** Rot und Grün tragen in der App eine **Bewertung je Strategie**:
- **Grün = Chance**, **Rot = Risiko** für die jeweilige Strategie und den Horizont (E-288);
- beides **nur**, wenn die Messnorm einen Befund zulässt (mindestens 20 Blöcke) und das Band die Drift ausschließt;
- **Grau = kein Befund**. Das ist heute der Regelfall, weil die Fallzahlen klein sind.

**Fachlich folgt daraus — das ist keine weitere Entscheidung:**
1. Der **Wechselfortschritt** einer Lage-Größe (L1–L13) ist ein Fakt. Er erscheint als **neutraler blauer Balken** mit Abstandstext, nie in Wertungsfarbe.
2. **Gelb ist keine Wertungsstufe.** Die Season-Ampel behält ihre eigenen Stufennamen (kalt · Vorlauf · ungewohnt · Season-Klima · Überhitzung · Ende) mit Muster statt Ampelfarbe.
3. Die **Kachelfarbe** zeigt weiter nur den Zustand der Kachel: neue Meldung · veraltet · Fehler (§4.1).
4. Neben jeder Farbe steht der Text mit Median, Drift, Band und n. Die Farbe allein trägt nie eine Aussage.
5. Grün ist **keine Handlungsanweisung**. Was zu tun ist, entscheidest du (E-286).
6. **Kursrichtung ist ein Fakt.** Kerzen im Chart und die Tagesänderung in der Liste bekommen kein Rot/Grün, sondern eine neutrale Form (gefüllt/hohl, ▲/▼).
7. **Beim Hebel** kommt die Farbe nur aus der gemessenen Bewertung des Trades und aus täglich Bekanntem (E-283 Riegel 3), **nie aus einem Asset-Rang** (Regel 3).
8. Die Farbe kommt **nur aus Code und Messung**, nie aus der „Einordnung (ungeprüft)“ des LLM (E-187).
9. Das gilt für Lage **und** Potential gleich: beide sind Bewertungen, beide färben sich nur mit Band.

**Grund:** Eine Fortschrittsfarbe (F-b) liest sich als „gut“ oder „schlecht“, obwohl sie nur die Nähe zu einem Wechsel zeigt. Das wäre ein verstecktes Urteil, das Regel 4 verletzt (ein Fakt ist keine Begründung). Ob derselbe Wechsel Chance oder Risiko ist, hängt von der Strategie ab.

**Probeansicht:** Fassung 3 zeigte F-a schon im Lage-Reiter, färbte aber die Kursrichtung (Kerzen, 24h-Änderung) noch rot/grün. Fassung 4 macht sie neutral (Punkt 6) und streicht „Vorschlag“ in der Farblegende (Befund der Gegenprüfung 17.12.).

**Nicht entschieden:** der Bau, der in P3 kommt.

Am Betrieb ändert sich nichts.

---

# E-295 · O: Mail-Gestaltung (OB7) — Kennung vor dem heutigen Betreff; Systemmeldungen immer als Mail, Klingel nur bei Aufgabe (S-c) (18.12.2026)

**Nutzer 18.12.:** *„S-c Klingel bei Aufgabe“*. Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §5 (Fassung 2, zweimal gegengeprüft).

**Entschieden (OB7-S = S-c):** Jede Systemstörung geht weiter als **[SYSTEM]-Mail** (Archiv). **Klingeln** tut sie nur, wenn
- du etwas tun musst (Schlüssel, Bestand passt nicht, Zuordnung fehlt, Kontingent, zurückgehaltenes REGEL0-Signal), **oder**
- die Störung den **nächsten regulären Lauf überdauert**.

Sonst liegt sie still in der App (Systemzustand, OB13) und im Postfach. Keine Information verlässt die Mail.
- **Folge, ehrlich:** Bei Tagesjobs (z. B. Datenfrische) heißt „überdauert den nächsten Lauf“: bis zu 24 Stunden bis zur Klingel.
- **Lesarten, auf denen S-c ruht (widersprechbar):** *„jede Mail eine Handlung“* greift seit der App als Hauptkanal bei der **Klingel**, die Mail ist Archiv; und „benachrichtigt wird **genau**, was eine Mail bekommt“ (E-292) heißt **Obergrenze** — ohne diese Lesart wäre S-c nicht zulässig.

**Mit übernommen — fachlich vorgegeben in §5.2, nicht widersprochen:**
1. **Kennungen** vorn im Betreff, der heutige Betreff bleibt dahinter (E-56): **[ALARM]** · **[HANDLUNG]** · **[LAGE]** · **[SYSTEM]** · **[ENTWARNUNG]** (leise). Die Kennung sagt die Dringlichkeit, nicht die Stufe; kein „[SIGNAL]“ (Regel 4, OB5).
2. **„Schutz blind“:** jede Störung, die bei **offener Hebel-Position** den Schutz blind macht, ist [ALARM]; ohne offene Position [SYSTEM].
3. **Aufbau nach E-56** für alle Mails mit Handlung (Lesart): Handlung → Chart → Einschätzung (= Einordnung aus IK, bis IK den Platz ändert) → Begründung → Technik.
4. **[LAGE]-Mail** höchstens einmal je Tag, nur an Tagen mit Ereignis, nach dem Datenlauf am Morgen; Uhrzeit = Einstellung (OB11). Zugestellt gilt ein Ereignis nur mit vollständiger Auswirkung je Strategie.
5. **Kein Doppelversand** (§5.2 Nr. 5): ein Ereignis eine Mail; die Ursache nennt ihre Folgen; Sperren dauerhaft; Wiederholung nur bei neuer Information; H15 und REGEL0-Erinnerungen bleiben getrennt (E-248).
6. **Reihenfolge** [ALARM] → [HANDLUNG] → [LAGE] → [SYSTEM]; in Hebel-Sammelmails nie nach Rang (Regel 3).
7. **Klingel ≤ Mail** (Lesart von E-292: „genau“ = Obergrenze); Mails eines Laufs klingeln einmal; [ALARM] immer einzeln. Prozentwerte des Portfolios nicht im Klingeltext.
8. **Farbe** in der Mail nach E-294; **Z-3** bleibt geschützt (RG-6) und fällt nie unter S-c oder „Ursache vor Folge“.
9. Zuordnung der 30 heute erreichbaren Mailarten und der Stop-Nachzieh-Mail (#31, Altbestand; *berichtigt 18.12.: wegen S-2 nicht erreichbar*): §5.4.

**Nicht entschieden:**
- die Zählung der Systemmails je Monat (kommt gebündelt mit der nächsten NB-Diagnose; nur Information, S-c ist umkehrbar);
- der Verbleib der 13 stillgelegten Mailarten und der Stop-Nachzieh-Mail → **OB12** (Rücksprache);
- der Bau, der in P3 kommt.

Am Betrieb ändert sich nichts.

---

# E-296 · O: Deine Betriebswahlen sind in der App änderbar (OB11-W = W-a); Einstellungen in fünf Klassen, eine Quelle am NB (18.12.2026)

**Nutzer 18.12.:** *„W-a Alle“*. Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §6 (Fassung 2, zweimal gegengeprüft).

**Entschieden (OB11-W = W-a):** In der App änderbar ist alles aus **K3 „deine Betriebswahl“**:
1. Schalter je Asset je Strategie (heute Hebel Long; künftig Short je Asset und Richtungsschalter, E-222/E-256);
2. Watchlist: aufnehmen (nur mit Stammsatz am NB), bearbeiten samt Zuordnung je Asset, entfernen (gesperrt bei Bestand oder offener Hebel-Position);
3. Werte der Positionsgröße (E-44) — Maske erst nach **R** (E-249); die Werte bleiben deine Sache, kein neuer Deckel;
4. Strategie **ausschalten** (Betriebsschalter `spot_*_aktiv`, `season_ampel_aktiv`) — *berichtigt 18.12. (Inventar OB12): die Einschränkung „B1 erst nach Entkopplung des A6-Filters“ entfällt — der Filter liegt hinter der Stilllegung S-2 (E-166) und wird nie erreicht; die Stop-Nachzieh-Mail kann nicht gehen. Die Kopplung zählt nur, falls S-2 je zurückgenommen würde → OB12.* Die Rücknahme eines Ausschaltens stellt nur den geprüften Zustand her und ist erlaubt; ein **neues Einschalten** bleibt K4. Stummschalten (K2, nur Klingel) ≠ Ausschalten (K3) ≠ Einschalten (K4);
5. künftige Eingaben, sobald gebaut: Bänder im Kern (E-240/E-241), Spot-Rolle je Bestand (E-89/E-90).

**Mit übernommen — fachlich vorgegeben in §6.2, nicht widersprochen:**
- **Fünf Klassen:** K1 Anzeige (frei) · K2 Benachrichtigung (Ton/stumm je Kennung, je Strategie innerhalb [HANDLUNG] als Lesart aus §5.2 Nr. 1; stumm nie Mail, nie [ALARM], die App warnt, wenn Android den ALARM-Kanal abschaltet; Uhrzeit der [LAGE]-Mail am NB, nach dem Datenlauf, mit dem Schutz unten) · K3 deine Betriebswahl (oben) ·
  K4 Regelwerk und Schutz **nur lesend** (Z-3-Schwelle, kein Abschalten, RG-6; Mail an/aus gesamt; Liquidationswarnung E-88 und H15 E-249; Hebelstufe; Strategie einschalten; Messnorm) ·
  K5 Zugang und Technik **nicht in der App** (Schlüssel, Mail-Empfänger, Quellen, LLM-Rollen, Listen Symbolzuordnung/Kategorien, alte Kette).
- **Eine Quelle am NB** (Änderung am Ort aus E-44, Nachtrag dort): Einstellungs-Ablage am NB hat Vorrang, die Datei liefert den Startwert, eine spätere Dateiänderung meldet die Prüfung; Prüfung je Wert wie gebaut (`agent/regel0_groesse.lade`); Werte und Protokoll in der NB-Diagnose; `pruefe_pakete.py --paket Regel0Betrieb` wird umgebaut. Auch die Desktop-GUI schreibt künftig über diese Schnittstelle. *(Nachtrag 18.12., E-298: bis zum Abbau der tkinter-GUI.)*
- **Bestand nur aus Bitpanda** (frei + gestakt, Fiat aus dem Abgleich), keine Handeingabe in der App.
- **„Umgesetzt?“ wird zugeordnet**, wo die Regel ein Fenster hat (E-120 für Hebel Long); ob bei mehreren Kandidaten gefragt wird statt „jüngstes Signal“ (Änderung an E-120) → R.
- **Schutz je Änderung:** Tunnel mit Anmeldung, Rückfrage alt → neu, Prüfung am NB, Protokoll, Rücknahme mit einem Tipp, kein Handel (V33), Kernwert-Rückfrage; **geschrieben wird erst nach §3.3 Nr. 4** (Port lokal, POST-Schutz, neues Token) und K-O-1.

**Nicht entschieden:** OB11-A (Aktion „Bitpanda-Abgleich jetzt“); Faktfrage, ob alle Bestände bei Bitpanda liegen; Zuordnungsfenster für B4/Sparplan (wäre ein neuer Parameter, beim Bau bzw. in R/K); Faktfrage Sparplan-Höhen (E-274) beim Bau, sonst Eingabe in K3 (5); der Bau in P3.

Am Betrieb ändert sich nichts.

---

# E-297 · O: Aktion „Bitpanda-Abgleich jetzt“ in der App (OB11-A = A-ja) — OB11 abgeschlossen (18.12.2026)

**Nutzer 18.12.:** *„A-ja“*. Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §6.4.

**Entschieden:** Die App bekommt die Aktion **„Bitpanda-Abgleich jetzt“**. Sie stößt den Abgleich an, der heute im Takt läuft (Bestand und Fiat alle
30 min, Hebel-Positionen und H15 alle 15 min).

**Fachlich vorgegeben — mit übernommen:**
1. Gleiche Art wie die bestehende Aktion „Kurse abrufen“: löst nur den vorhandenen Lauf aus, **ändert keinen Wert**, keine Eingabe.
2. Sperrfrist gegen Mehrfachtipp (technisch, kein Regelparameter); läuft gerade ein Abgleich, sagt die App das statt einen zweiten zu starten.
3. Rückgänge wie im Takt: der Bestand folgt Bitpanda; ein Rückgang ohne Verkaufsbuchung wird gemeldet und nicht als Umsetzung eines Signals verbucht (E10, `importer/bitpanda_bestand.py`).
4. Schutz wie jede Aktion aus der App: Tunnel mit Anmeldung, Protokoll; **erst nach §3.3 Nr. 4** (Port lokal, POST-Schutz, neues Token) und K-O-1; kein Handel (V33).
5. Die Aktionen der App: die drei wirksamen von heute (Kurse abrufen, Job-Sperre lösen, App neu starten) + diese; „Marktscan“ → OB12.

*(Nr. 3 berichtigt bei der Gegenprüfung 18.12.: „nie still übernommen“ stimmte nur für den alten Bestandsweg.)*

**Damit ist OB11 abgeschlossen** (E-296 + E-297). Faktfrage, ob alle Bestände bei Bitpanda liegen: **✔ beantwortet 18.12.** (*„aktuell liegt der Bestand
bei Bitpanda“*) — keine Eingabe für Bestände außerhalb; ändert sich das, kommt sie als Eingabe in K3. Bau in P3. Am Betrieb ändert sich nichts.

---

# E-298 · O: Am Desktop dieselbe App als Web-App (PWA) in Edge mit FCM-Web-Push — „wenn gut aufgebaut“; Betrieb am NB künftig ohne Fenster (OB12-D = D-a) (18.12.2026)

**Nutzer 18.12.:** *„ja WEB App wenn diese gut aufgebaut ist. Prüfe erneut ob dies die optimale Lösung ist.“* Dazu die Faktfrage aus OB11: *„aktuell
liegt der Bestand bei Bitpanda“* (in E-297 nachgetragen). Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §7 (Fassung 2, zweimal gegengeprüft); die
erbetene Nachprüfung steht in §7.4 und **bestätigt D-a** (Stand Dezember 2026, Herstellerdoku).

**Entschieden (OB12-D = D-a):** Am Desktop ist die Oberfläche **dieselbe Flutter-App als Web-App**, installiert als **PWA in Edge**. Die
Desktop-Benachrichtigung kommt über **denselben FCM-Weg** wie am Handy (Web-Push; E-292/E-295 gelten: Kennung, Klingel ≤ Mail, [ALARM] einzeln, keine
Beträge). Damit ist die CLAUDE.md-Anforderung „Desktop-Benachrichtigungen“ laut Herstellerdoku umsetzbar (belegt erst mit Abnahme 6). Handy und Desktop klingeln dann beide; stumm je Gerät in K2; sperrt der Browser oder Windows die Meldungen, warnt die Oberfläche (wie E-296 K2). Mehraufwand ~1–2 Sitzungen (geschätzt). Die Web-App ist zugleich der Rückfall aus E-291.

**Deine Bedingung „gut aufgebaut“ wird so eingelöst (§7.4, fachlich vorgegeben — widersprechbar, vorgelegt mit der Eintragung 18.12.):**
1. Edge-PWA mit WebAssembly-Build; Edge-Hintergrundmodus (Edge läuft dauerhaft im Hintergrund). Ob das Fenster beim Anmelden selbst aufgeht, ist deine Edge-Einstellung.
2. Ein eigener Service Worker für FCM und den Zwischenspeicher der App-Hülle, dazu der letzte Datenstand lokal mit Zeitstempel (Nachtrag E-292); Ressourcen und Schriften lokal ausliefern.
3. Plattformneutraler Code — der Rückfall Windows-Programm bleibt eine Bauvariante.
4. Charts mit `fl_chart` (MIT, ohne Registrierung); nicht Syncfusion (Gratis-Lizenz prüft über LinkedIn-/Xing-Profil — unnötige Datenweitergabe).
5. Zugang wie §3.3 Nr. 4: NB-Port nur lokal, Tailscale Serve mit HTTPS, neutrale Namen vor dem Einschalten (Geräte- und Tailnet-Name stehen im öffentlichen
   Zertifikatsprotokoll; kein Zugriff von außen); Schreibaktionen zusätzlich über `Tailscale-User-Login` (verschärft gegenüber §3.3 Nr. 4, dort Alternative; Token bleibt).
- **Abnahme in P3** nach den neun Prüfungen in §7.4 (Laden, Chart/Liste, Layout, Bedienung, Adressen, Push, NB weg, Schreiben, Update). Die Schwellen
  legen fest, was „gut“ heißt — **deine Entscheidung OB12-G (§7.5), offen**; fachlich gesetzt nur 16 ms.
- **Rückfall:** einzelner Punkt scheitert → gezielt beheben. Scheitern Push (6) oder NB weg (7) grundsätzlich → **Rücksprache**; Empfehlung dann
  Windows-Programm aus demselben Code (D-b); scheitert Flutter insgesamt → Empfehlung schlanke Weboberfläche — ebenfalls nach Rücksprache.

**Mit übernommen — fachlich vorgegeben in §7.2:**
- **Betrieb am NB künftig ohne Fenster:** Scheduler und Statusseite als Hintergrundprozess **unter dem bestehenden Watchdog** (kein Windows-Dienst, kein
  Auto-Restart, Tray bleibt — Nutzerentscheidung 13.07.); Watchdog misst den Herzschlag des Schedulers. Gebaut **zusammen mit dem Abbau der
  tkinter-GUI** (nach Bewährung der neuen Oberfläche **und Rücksprache**); bis dahin bleibt die Prozessstruktur unverändert.
- **Nichts vor P3** (E-206); bei Umbau je Posten Rücksprache, bei Neubau nur Gewähltes übernehmen; zuerst Abhängigkeiten lösen.
- **Alte Bewertungen** (Marktscan, Regime, Thesen, alte Signale, alter Akkumulations-Schalter, Multi-Asset-Batch, Screener) kommen nicht ins Zielbild,
  solange kein Befund trägt; Fakt-Teile haben Ersatz. Multiasset im Zielbild → E (E-221).
- **Falls S-2 je zurückgenommen wird:** vorher A6 von B1 entkoppeln.
- **Fund F2** („Jetzt scannen“ umgeht `marktscan.aktiv` und schreibt in die DB): Behebung im **nächsten NB-Bündel** samt Paket GuiKette; bis dahin am
  NB-Fenster nicht klicken.
- **Fund F1** (Stop-Nachzieh-Mail wegen S-2 nicht erreichbar): E-295 Nr. 9 und E-296 Nr. 4 berichtigt.

**Nachträge:** E-296 („auch die Desktop-GUI schreibt künftig über diese Schnittstelle“) gilt nur bis zum Abbau der tkinter-GUI. `CLAUDE.md`
(tkinter, Desktop-Benachrichtigung) mit Hinweis auf das Zielbild ergänzt.

**Nicht entschieden:** ~~OB12-G~~ (→ E-299: G-a); ob der Import von `Assets.xlsx` noch gebraucht wird (Rücksprache vor dem Entfernen); der Bau in P3. Am Betrieb ändert sich nichts.

---

# E-299 · O: Abnahme-Schwellen der Web-App wie vorgeschlagen (OB12-G = G-a) — OB12 abgeschlossen (18.12.2026)

**Nutzer 18.12.:** *„G-a wie vorgeschlagen“*. Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §7.4/§7.5.

**Entschieden:** „Gut aufgebaut“ (Bedingung zu E-298) heißt: die Web-App besteht in P3 die neun Prüfungen aus §7.4 mit diesen Schwellen:

| # | Prüfung | Schwelle |
|---|---|---|
| 1 | Laden über den Tunnel | erster Aufruf bedienbar ≤ 3 s, folgende ≤ 1 s; WebAssembly aktiv |
| 2 | Chart und Liste | 1.000 Kerzen + 3 Indikatoren verschieben/zoomen flüssig (95 % der Bilder ≤ 16 ms); 100 Assets ruckelfrei, Sortieren/Filtern < 0,1 s |
| 3 | Layout | Liste und Detail nebeneinander bei 1280 und 1920 px Breite, Windows-Skalierung 125 % und 150 %, nichts abgeschnitten |
| 4 | Bedienung | Tastatur (Tab, Enter/Esc, Pfeile), Suche in der App (Strg+F des Browsers findet nichts), Mausrad, Tooltip im Chart, Begründungen markier- und kopierbar |
| 5 | Adressen | jede Ansicht eigene Adresse; F5, Zurück/Vor; Klick auf die Benachrichtigung öffnet die richtige Ansicht |
| 6 | Push | Fenster zu: 10 von 10 Meldungen ≤ 60 s; nach Windows-Neustart ohne Öffnen ebenso; Verhalten bei „Nicht stören“ beschrieben |
| 7 | NB weg | Hülle und letzter Datenstand laden aus dem Speicher, „Stand vor x min, keine Verbindung“, Schreiben gesperrt, nach Rückkehr nichts doppelt ausgeführt |
| 8 | Schreiben | Prüfung über `Tailscale-User-Login`, Rückfrage alt → neu, Quittung (E-296) |
| 9 | Update | nach einem Update am NB beim nächsten Start die neue Fassung, kein Mischstand |

**Fachlich dazu (aus E-298):** einzelner Punkt scheitert → gezielt beheben; scheitern 6 oder 7 grundsätzlich → **Rücksprache** (Empfehlung dann
Windows-Programm aus demselben Code). Die Abnahme ist eine **technische** Prüfung im Bau, keine Messung nach Messnorm (E-216 bleibt unberührt).

**Damit ist OB12 abgeschlossen** (E-298 + E-299). Offen in O: OB13 (offline, NB-Ausfall), K-O-1 (WLAN-Fakt). Am Betrieb ändert sich nichts.

---

# E-300 · O: Externer Wächter bei NB-Ausfall = Wächter-Skript im Google-Konto (OB13-W = W-b) (18.12.2026)

**Nutzer 18.12.:** *„W-b Google-Skript“*. Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §8 (Fassung 2 nach Gegenprüfung).

**Anlass:** Fällt das NB oder die Anwendung aus, meldet heute keine Stelle den Ausfall, solange er dauert; die Stillstand-Mail kommt erst nach dem
Neustart (03./04.12.: 30,3 h, erst danach erfahren). Ein totes NB kann seinen Ausfall nicht selbst melden.

**Entschieden:** Den Ausfall des NB meldet ein **Google-Apps-Script im Google-Konto, über das das NB schon mailt**:
- das NB schickt aus einem **Scheduler-Job** ein Lebenszeichen an eine geheime Adresse des Skripts (Web-App; kein Schlüssel am NB); Inhalt nur
  Zeitpunkt und „Hebel offen ja/nein“ — keine Bestände, Beträge oder Texte;
- das Skript prüft alle 5 min das Alter des letzten Lebenszeichens und mailt bei Ausbleiben — Kennung **[ALARM]**, wenn beim letzten Lebenszeichen ein
  Hebel offen war, sonst **[SYSTEM]** (E-295);
- **ein Ausfall, eine Meldung:** keine Erinnerungen, keine „wieder da“-Meldung; die Stillstand-Mail nach dem Neustart bleibt der Abschluss (nennt
  „extern gemeldet um …“) — begründete Ausnahme zu „ein Ereignis, eine Mail“ (O §5.2 Nr. 5), weil der Absender unabhängig sein muss;
- **planmäßiges Beenden** (Pull, USB-Kopie, Urlaub) meldet das NB beim Skript ab — kein Fehlalarm bei Wartung; stürzt das Programm ab, meldet der
  Watchdog es dem Skript sofort statt selbst zu mailen;
- **Schwelle** höchstens 45 min (wie die Stillstand-Mail heute), so kurz wie die Wartungslücken erlauben — gemessen beim Bau aus dem
  Laufzeitprotokoll;
- Meldung per **Mail** (FCM-Klingel siehe Präzisierung Nr. 5; der FCM-Schlüssel des NB verlässt das NB nie, E-292).

**Fachlich dazu (O §8.2, gilt unabhängig von der Wahl):** „Stand vor x min“ an jedem Bereich der App mit NB-Zeitstempel; Postausgang mit Nachsenden
(setzt die Sperre der Mailart, abgelaufene [HANDLUNG] als „Frist abgelaufen“); dauerhaft scheiternder Mailversand → [SYSTEM]-Klingel; freier
Speicher wird geprüft; NB-Kontrolle **K-OB13-1** (Energieoptionen, nur lesen).

**Grenzen (bekannt, hingenommen):** Google gibt keine Zusage für die Pünktlichkeit der Zeitauslöser; das Skript (~50 Zeilen) liegt in deinem Konto und
wird mitgepflegt; von außen ist „NB tot“ nicht von „Internet am NB weg“ zu unterscheiden. Fällt der Wächter selbst aus, bleibt die App-Anzeige
„Stand vor x min“ der zweite Weg.

**Wer was tut:** das Skript legst **du** in deinem Konto an (Vorlage und Anleitung kommen beim Bau); Claude legt keine Konten an und sieht keine
Zugangsdaten. **Bau in P3**; am Betrieb ändert sich jetzt nichts.

**Präzisiert nach Gegenprüfung (18.12., fachlich, keine neue Wahl):**
1. **Kennung des Abschlusses:** hat der Wächter gemeldet, trägt die Stillstand-Mail nach dem Neustart **[ENTWARNUNG]** und klingelt nicht; [ALARM]
   trägt sie nur, wenn der Wächter **nicht** gemeldet hat (sonst klingelt derselbe Ausfall zweimal laut).
2. **Abschluss auch ohne Prozesslücke:** war nur das Internet am NB weg (Prozess lief durch), gibt es keine Stillstand-Mail — dann schickt das NB nach
   Rückkehr des Netzes über den Postausgang eine leise **[ENTWARNUNG]** „extern gemeldet um …, Netz zurück um …“.
3. **Abmeldung nur ausdrücklich und mit Ablauf:** abgemeldet wird nur durch eine bewusste Handlung („Wartung bis …“), nie über den Exit-Code oder das
   Herunterfahren (sonst blieben Fenster-Schließen und Update-Neustart stumm, wie 03./04.12.); ohne Ablaufzeit keine Abmeldung.
4. **Die Adresse des Skripts ist ein Geheimnis** wie `.env` (wer sie kennt, kann Lebenszeichen fälschen): nie in Export, Log oder Repo. Absendername
   neutral.
5. **FCM-Klingel aus dem Skript** bräuchte ein eigenes Dienstkonto bzw. Cloud-Projekt (zweites Geheimnis) — eine eigene Entscheidung beim Bau; bis
   dahin meldet der Wächter per **Mail**. Der Mail-Wächter bleibt in einem eigenen, einfachen Skript.
6. **Gemeinsame Abhängigkeit:** wird das Google-Konto gesperrt, fallen Mail vom NB und Wächter zugleich aus — hingenommen; die App-Anzeige „Stand vor x
   min“ bleibt der zweite Weg. Bis zur Mail vergehen Schwelle + bis 5 min Prüfraster.

**Nicht entschieden:** OB13-S (startet das Programm nach einem Windows-Neustart von selbst?), K-O-1 (WLAN-Fakt), K-OB13-1 (Energieoptionen).

---

# E-301 · O: Fernzugang auf das NB = bestehender Chrome Remote Desktop (OB13-S1) (18.12.2026)

**Nutzer 18.12.:** *„Ein Fernzugriff ist jedenfalls erforderlich und aktuell ist dies bereits über Chrome umgesetzt.“* Vorlage:
`Voranalyse_O_Oberflaeche_17_12.md` §8.4.1 (Fassung 3).

**Berichtigung:** Fassung 2 der Vorlage schlug Windows-Remotedesktop im Tailnet vor und übersah, dass Chrome Remote Desktop seit 16.07.2026 am NB
eingerichtet ist (Regelwerksmanual, Memory). Die Option entfällt.

**Entschieden:** Fernzugang zum NB ist **erforderlich**; er ist **derzeit Chrome Remote Desktop** (seit 16.07., Vollzugriff auf den Bildschirm);
daneben die Statusseite über Tailscale.

**Fachlich dazu:** Kommt ein Alarm des Wächters (E-300), wird darüber gehandelt: anmelden, nach Absturz „Neu starten“ im Tray. Sitzungen **trennen,
nie abmelden** (Abmelden beendet Watchdog und Programm); sperren (Win+L) ist unschädlich. Belegt ist die Verbindung bis zum Windows-Anmeldebildschirm
(Google-Cloud-Anleitung) und der Host als Windows-Dienst (Chromium); am T440 unbelegt ist, ob er nach Neustart zuverlässig „online“ kommt. Chrome Remote Desktop hängt wie Mail und Wächter am
Google-Konto — gemeinsame Abhängigkeit, hingenommen; die Statusseite über Tailscale bleibt unabhängig. Daher Lesepunkte und **Probe in K-OB13-1**. Im Standby ist das NB nicht erreichbar (K-OB13-1). Am Betrieb
ändert sich nichts.

**Offen:** OB13-S2 (Autostart nach Windows-Neustart), K-O-1, K-OB13-1.

---

# E-302 · O: Programm startet bei deiner Anmeldung von selbst (OB13-S2 = S2-b) — OB13 abgeschlossen (18.12.2026)

**Nutzer 18.12.:** *„S2-b Autostart“*. Vorlage: `Voranalyse_O_Oberflaeche_17_12.md` §8.4.2 (Fassung 3, gegengeprüft).

**Entschieden:** Eine Verknüpfung zum Watchdog kommt in den **Autostart-Ordner** von Windows: meldest du dich an — am NB oder per Chrome Remote Desktop
(E-301) —, startet das Programm von selbst. Keine automatische Anmeldung, keine gespeicherten Anmeldedaten.

**Fachlich dazu (O §8.4):** die Haltung vom 13.07. bleibt — kein Dienst, kein Neustart nach Absturz, nichts „bei Fehler neu starten“; kein Start ohne
Anmeldung. Die Verknüpfung legst **du** an, sinnvoll **mit dem PID-Fix in P3** (die PID-Datei bleibt nach jedem Neustart liegen und kann einen Start
still verhindern; dazu die Startfehler-Mail vor dem Fehlerfenster). Legst du sie früher an: nach jeder Anmeldung Tray grün prüfen. Nach einem
Update-Neustart läuft das Programm erst nach deiner Anmeldung; ab P3 meldet der Wächter (E-300) die Lücke, bis dahin die Stillstand-Mail danach.
Scheitert die Chrome-Remote-Desktop-Probe in K-OB13-1, lege ich S2-c/S2-d als **Ergänzung** vor.

**Damit ist OB13 abgeschlossen** (E-300–E-302) und **alle in O vorzulegenden Entscheidungen sind getroffen** (E-291–E-302). Beim Bau vorgemerkt:
FCM-Klingel des Wächters (E-300 Nr. 5); bedingt: Folgefrage aus K-O-1 (Bindung der Statusseite, nächstes NB-Bündel oder P3), S2-c/S2-d nur bei
gescheiterter Probe. Offen bleiben die Fakten K-O-1 und K-OB13-1 (fällig 08.01.2027). Am Betrieb ändert sich jetzt nichts. Nächster Block: IK (E-290).

---

# E-303 · IK: Alle drei LLM-Messungen in den Messplan P3 (IK-1 = M-a) (18.12.2026)

**Nutzer 18.12.:** *„M-a alle drei, denke hier ist luft nach oben hast du eigentlich alle relevanten Indikatoren für das dashboard und die
Abhängigkeiten identifiziert?“* Vorlage: `Voranalyse_IK_Intelligente_Komponente_18_12.md` §4.1 (Fassung 2, gegen- und nachgeprüft).

**Entschieden:** In den Messplan P3 kommen **L1 Notenbank-Ton** (Klassifikation; Vorlauf vor Wendepunkten nur Hinweis, solange nicht auflösbar),
**L2 Ereignisindex** samt Risiko-Wächter (A2) und Kumulations-Erkennung (Zielzelle K-1), beide Ränder, und **L3 Ensemble-Wahrscheinlichkeiten für
Ereignisfragen** — L3 nur, wenn IK-2 die Lesart bestätigt.

**Fachlich dazu (§4.1):** L4 Treue und L5 Stabilität laufen für jede Stufe-C-Rolle mit; L6 nur, wenn billig. Die **Reihenfolge** reiht K nach
Ziel-Lücken (E-264). Beim P3-Start bekommt jede Messung die volle Machbarkeitszeile (E-265); was nicht auflösbar ist, wird „ungemessen — nicht
auflösbar bis …“, nicht verworfen. Prompts und Kodierung werden vor der Messung committet (E-200 A). Keine Messung in P2 (E-216).

**Nutzer-Hinweis „Luft nach oben“ + Frage nach allen relevanten Indikatoren und Abhängigkeiten:** wird als eigener Prüfschritt behandelt
(Lückenanalyse Dashboard-Indikatoren und Abhängigkeiten gegen eine Referenzmenge, Voranalyse IK §8).

**Offen in IK:** IK-2 (Ensemble-Wahrscheinlichkeit, Lesart), IK-3 (Gemini bei unklarer Lage), IK-4 (Dialog in der App).

---

# E-304 · IK-5 = Z-a: Zusammenhangs-Analyst mit Prüfpflicht; Nutzervorgabe Indikator-Auswahl je Horizont (18.12.2026)

**Nutzer 18.12.:** *„ja Z-a - wichtig ist jedenfalls es müssen relevante Indikatoren wie Geldmenge und Ausweitung mit den anderen Faktoren
korrellieren oder nicht, BTC und Krypto hängen aktuell jedenfalls stark an der verfügbaren Geldmenge und dem Umfeld. Wenn wir das nicht schaffen ist
auch das Dashboard mit Bewertung nicht umsetzbar - hier rede ich noch nicht von kauf oder verkaufssignalen. Wie bereits angemerkt sollen die
Indikatoren und Bewertung (Regeln und LLM?) die möglichkeit bieten den aktuellen, kurzfristigen, mittelfristigen und längeren Zeitraum in die
"Zukunft"(Wahrscheinlichkeit) zu sehen. Bei größeren Änderungen müssen diese angepasst werden. Du musst aus tausenden von Indikatoren etc. jene finden
die wir benötigen diese in Abhängigkeit bringen (fachlich) und ob wir diese kostenfrei und rechtlich unproblematisch nutzen können. Wo stehen wir hier
- was sagt der Experte?“* Vorlage: `Voranalyse_IK_Intelligente_Komponente_18_12.md` §8.5.

**Entschieden (IK-5 = Z-a):** Bei jedem vom Bruch-Wächter gemessenen Bruch nennt ein Zusammenhangs-Analyst (LLM) 2–4 Ursachen-Hypothesen mit Quelle
je Aussage, dafür und dagegen, Kennung „Einordnung (ungeprüft)“; je Hypothese ein Folgeereignis aus **vorab festgelegten Ereignisklassen**, mit
Zeitstempel festgeschrieben. Der Messplan P3 aus E-303 wird um **P3-L7** (Treffer der Hypothesen, vorwärts ab P3-Start, Block = Episode) erweitert;
Maß Trefferquote gegen Basisrate oder Brier je nach IK-2. Keine Wahrscheinlichkeit gezeigt, bevor P3-L7 trägt (E-187). Nachtrag zu N/O (neue
Leistung). Erwartung: Urteil nach etwa 2–4 Jahren.

**Nutzervorgabe (bindend, als Auftrag):**
1. Die relevanten Indikatoren — ausdrücklich Geldmenge/Liquidität und ihre Ausweitung — sind **im Zusammenhang** mit den übrigen Faktoren zu prüfen
   (korrelieren sie oder nicht), nicht einzeln.
2. Ohne das ist das **Dashboard mit Bewertung** nicht umsetzbar — unabhängig von Kauf-/Verkaufssignalen.
3. Indikatoren und Bewertung (Regeln und ggf. LLM) sollen je **Horizont aktuell / kurz / mittel / lang** eine Aussage in die Zukunft als
   **Wahrscheinlichkeit** ermöglichen; bei größeren Änderungen werden sie **angepasst**.
4. Aus der Gesamtmenge sind die **benötigten** Indikatoren zu finden, **fachlich in Abhängigkeit** zu bringen und auf **kostenfreie und rechtlich
   unproblematische** Nutzung zu prüfen.

**Folge:** Auftrag für einen eigenen Arbeitsschritt (Indikator-Architektur), siehe Arbeitsstand 18.12.; Reihenfolge zur Abstimmung.

---

# E-305 · Indikator-Architektur vor IK-2 (18.12.2026)

**Nutzer 18.12.:** *„ja IK-2 - denke es macht sinn hier vorher Klarheit zu schaffen“* — auf die Frage, ob der Arbeitsschritt Indikator-Architektur
jetzt (vor IK-2, Empfehlung) oder nach IK-2 bis IK-4 beginnt. Gelesen als: **jetzt, vor IK-2** — erst Klarheit über die Indikatoren, dann die
Wahrscheinlichkeitsfrage IK-2 (Lesart im Chat genannt, widersprechbar).

**Entschieden:** Der Arbeitsschritt Indikator-Architektur (Auftrag E-304) läuft jetzt, noch in P2, ohne Messung (E-216): Auswahlkriterien,
Abhängigkeitskarte je Horizont mit globaler Liquidität im Zentrum, Rechtsprüfung je Reihe, Machbarkeit je Horizont (Vorzählung), Ergebnis in den
Messplan P3. IK-2 bis IK-4 folgen danach.

---

# E-306 · Episoden-Atlas jetzt, Aussagekraft statt 100-%-Beweis für das Dashboard (18.12.2026)

**Nutzer 18.12. (während der Indikator-Architektur):** *„Wenn du den Zusammenhang mit der Geldmenge nicht nachweisen kannst dann gehe die gesamten
Indikatoren in der Historie von btc und Aktien, ETF zurück und messe die Nachweise wann ein Bärenmarkt / Bullenmarkt eingetreten ist und warum
aktuell haben wir eine ähnliche Situation wie 2018. Du versuchst immer alles auf 100 Prozent zu messen das ist aufgrund der Komplexität nicht
sinnvoll. Gewisse Regeln und Kalkulationen sollte jedenfalls eine Aussagekraft haben. Wenn wir 1+1 =2 bei der Messung suchen wird das nichts.“*

**Entschieden (Nutzervorgabe):**
1. **Episoden-Atlas jetzt** als **Beschreibung** (wie E-135 T3, M §9 — keine Messung im Sinn der Messnorm, daher mit E-216 verträglich): alle
   BTC-Phasen (E-278) und Nasdaq-Bärenmärkte (−20 %), je Rekord/Bärbeginn/Tief/Erholung der Stand aller Ebenen E1–E7, dazu der Vergleich heute
   gegen die früheren Zyklen (insbesondere 2018). Werkzeug `Rechenkern_02_10/p86_episoden_atlas.py`, Ausgabe `data/_ia/`.
2. **Für das Dashboard gilt Aussagekraft, nicht Beweis:** Aussagen werden nach **Stufen der Aussagekraft** ausgewiesen (Voranalyse IA §10.1) — die
   Messnorm bleibt der Maßstab für **Auslösung** (Signale, Hebel), nicht für die **Einordnung**.

**Grenze (fachlich, unverändert):** Ein Muster aus 3–4 Zyklen ist Information mit Fallzahl und Gegenfällen, keine Wahrscheinlichkeit (Messnorm
< 20 Blöcke); der Takt (Halving, Zyklusdauer) ist nie Signalgeber (Regel 1).

---

# E-307 · IA-R1 = R-a: FRED wird über Urquellen abgelöst, keine Anfrage an die Fed (18.12.2026)

**Nutzer 18.12.:** *„urquellen ja - eine Anfrage an die FED ist überschießend und finde ich sinnbefreit. Unabhängig davon wird das Projekt mühsamer
und schwieriger, gibt es noch freie und offene Quellen als Alternative. Wenn wir die wichtigsten Daten zur Abdeckung der Märkte nicht kostenfrei ohne
Aufwand erhalten brauchen wir nicht weitermachen. Gilt analog für Binance.“*

**Entschieden:** IA-R1 = **R-a** (Voranalyse IA §7.2): Urquellen laut Quellenkarte §6.4, **keine** Anfrage an die St. Louis Fed; jeder Abruf mit
Abrufdatum. **Nutzervorgabe (Abbruchkriterium):** Die wichtigsten Daten zur Abdeckung der Märkte müssen **kostenfrei und ohne nennenswerten
Aufwand** erreichbar sein — sonst wird das Projekt nicht fortgesetzt; gilt ebenso für Binance. Daraus folgt der Arbeitsschritt **Abdeckungsurteil
je Kernbedarf** (freie/offene Alternativen, Krypto-Daten samt Binance, Rechtslage EU/AT) vor IK-2.

---

# E-308 · Abdeckung reicht — das Projekt wird fortgesetzt (18.12.2026)

**Vorlage:** Abdeckungsurteil IA §6.5/§6.6 (Makro sauber und kostenfrei; Krypto über Binance mit den ausdrücklich angebotenen Schnittstellen, Bybit
als Zweitquelle und Ausfallplan; einmaliger Umbau der Abrufe in P3; offene Lücken Umlaufmenge breit, Bitpanda-Bedingungen/Historie, tägliche
Indexstände/VIX, KI-Klausel je Quelle). **Nutzer 18.12.:** *„Ja, weitermachen“* — das Abbruchkriterium aus E-307 ist nicht erfüllt.

**Folgen:** Weiter in P2 mit IK-2; die Befunde im Betrieb (EZB-Kennung, `/bapi`-Ankündigungen, CoinGecko-Speichern, yfinance ohne Schalter) ins
nächste NB-Bündel; die offenen Lücken als K-Punkte vor P3.

---

# E-309 · IK-2: W-a verworfen — Stichprobenmessung (rückblickend), sonst W-b (18.12.2026)

Nutzer 18.12.: *„nein W a ist keine option wenn wir so lange keinen nutzen haben. Wenn dann sollten wir eine Stichprobenmessung machen wenn dies
technisch und zeitlich möglich ist. Sonst wäre eher W b eine Option.“* · Anlass: IK §4.2.1 (W-a/W-b/W-c).

**Entschieden:** IK-2 = **Ja, mit Stichprobenmessung** statt Warten. **Machbarkeit fachlich festgestellt** (IK §4.2.2 Fassung 2, gegengeprüft):
rückblickend Okt. 2025 – Nov. 2026 (nach dem Wissensstand von gpt-oss-120b + qwen auf Groq, vor der Siegelzeit), alle Zinstermine Fed/EZB/BoE/BoJ +
Makrofragen fester Form je Region (~120–150 Fragen); **entscheidbar nur mit den Makrofragen** (Termine allein 11–18 Blöcke = kein Befund);
Lagebild aus OECD/Eurostat/ONS (FRED/ALFRED fallen weg); geprüft nur „LLM + Lagebild“ ohne Nachrichten; Katalog und Prompt vorab festgeschrieben
(E-63); Stichtag = Vortag (Block 15 T); Termine allein = Stufe B (E-306); Bau ~1 Woche + Lauf ~4–10 Tage. **Folgen:** trägt → Anzeige Stufe A/B; trägt nicht → keine LLM-Zahl aus diesem Aufbau; kein Befund → Vorlage
vor dem Lauf. **Offen:** Zeitpunkt (E-216; E-200 Grenze A verlangt dein eigenes Ja).

---

# E-310 · IK-2: Zeitpunkt der Stichprobe — erste Messung in P3 (18.12.2026)

Nutzer 18.12.: *„Erste Messung in P3“* · Anlass: offener Punkt aus E-309 (IK §4.2.2), Optionen „Erste Messung in P3“ (Empfehlung) / „Jetzt in P2“.

**Entschieden:** Die IK-2-Stichprobe läuft **in P3, nicht in P2**. **Stelle in P3** (Gegenprüfung): W-XI bleibt nach E-216/E-264 „erste Messung nach dem Grundsatz“, die Reihenfolge legt **K** fest (E-264, höchstens zwei Vorhaben gleichzeitig) — Vorschlag an K: die Stichprobe **vorrangig, neben W-XI** als eines der zwei Vorhaben (kleiner Bau, Ergebnis entscheidet P3-L3). **E-216 bleibt unberührt** (keine Messung in P2), die P2-Frist
**08.01.2027 hält**; E, R, K/H folgen in P2 wie geplant. Die Lagebild-Quellen (OECD/Eurostat/ONS, Termine EZB/BoE/BoJ) werden **in P3 einmal**
gebaut, nicht in P2 vorgezogen. **Folgen:** Ergebnis frühestens etwa Ende Jänner, **realistisch Februar 2027** — P3 beginnt mit dem Grundsatzentscheid (E-206, E-198), davor kommen Vorprüfungen, Quellenbedingungen (e-Stat, robots je Notenbank), Festschreibung und Selbsttest; dann Bau ~1 Woche + Lauf 4–10 Tage; bis dahin
zeigt das Dashboard für Ereignisfragen **keine LLM-Zahl** (nur Grundquote/Rückblick, Stufe B). **Vor dem Bau:** Vorprüfungen (Positivkontrolle der Modellhorizonte auf Zins-/Makrofragen, qwen-Verfügbarkeit und -Topf, Stand Mistral) —
sie bestimmen Prüffenster und Katalog. **Vor dem Lauf** vorzulegen und festzuschreiben: Fragenkatalog, Prompt, Lagebild, Stichtag (Vortag), die
Folge bei „kein Befund“ (W-b oder Grundquote). **E-200 Grenze A:** dein Ja zur Stichprobe liegt mit E-309/E-310 vor; die Festschreibung vor dem
Lauf ist die letzte Freigabe — **außer** die Vorprüfungen verkürzen das Fenster unter 20 Blöcke (dann neue Vorlage, E-265) oder Lagebild-Abrufe
berühren die Prüfzeit ab 01.12.2026 (dann Werte kappen bzw. Datenmarke mit eigenem Ja, E-200).

---

# E-311 · Marktanzeige: Markterwartung vor Zinsterminen als Satz, Zahl klein darunter (18.12.2026)

Nutzer 18.12.: *„die Auskunft soll ja für mich als Grundlage Dienen und möglichst anschaulich sein … kannst du das nicht besser textuell
formulieren?“*, danach auf den Textvorschlag: *„Ja, als Satz“* · Anlass: IK §4.2.3 (Nachtrag N/O), Formen P-a/P-b/P-c.

**Entschieden:** Die eingepreiste Zinserwartung je Notenbank erscheint in Kachel 6 „Termine“ als **ganzer Satz**, die **Zahl klein darunter**
(eingepreiste Änderung in Prozentpunkten, „grobe Schätzung“, Stand = Handelstag). P-a/P-b/P-c (reine Zahlenformen) entfallen.
Mit vorgelegt, nicht gewählt: nur der Satz ohne Zahl (knapp und deutlich sähen gleich aus).

**Fachlich vorgegeben:** Sätze nach **festen Regeln aus der Zahl**, nicht durch ein LLM; Abstufungen (keine Änderung erwartet · unentschieden ·
überwiegend · fest · mehr als ein Schritt) mit Richtung, eigene Satzform für Summen („bis Juni“), Grenzen **vor dem Bau** begründet festgeschrieben; zu grob → der Satz sagt das. Der Satz beschreibt die Erwartung des
Marktes: **Fakt** (keine Stufe nach E-306), Kennung „marktimpliziert, enthält Prämien“, keine Prognose des Systems, nie Auslöser, keine
Wertungsfarbe; ersetzt nicht die Bewertung je Termin (E-286). EZB nur „bis <Monat>“, nie je Sitzung; BoJ erst nach geprüften
Quellenbedingungen. Dass vor allem die **Überraschung** bewegt, ist für Aktien Literatur (M §8), für Krypto **nicht gemessen** (Kandidat M-a, K).
Rechenweg, Quellen, Datenstand, Grenzen je Notenbank: IK §4.2.3. Bau in P3.

**Nachtrag zu E-309/E-310 (18.12.):** Groq schließt wie Gemini „consumer use“ aus; die Modelle der Stichprobe (gpt-oss-120b, qwen über Groq) stehen
damit unter Vorbehalt von IK-3. Der Wissenshorizont von gpt-oss-120b ist nur Anbieterangabe (30.06.2024), nicht gemessen. Mistral entfällt.

---

# E-312 · IK-3 = K-a: KI-Dienste mit unklaren Bedingungen (Gemini, Groq) ganz meiden (18.12.2026)

Nutzer 18.12.: *„Ganz meiden“* · Anlass: IK §4.3 Fassung 2 (K-a ganz meiden / K-b nur für Messungen / K-c auch im Betrieb).

⛔ **Nicht in Kraft getreten, ersetzt durch E-313 (19.12.).** Verlauf: **Angehalten (Nutzer 18.12.):** *„kurzer stop warum gemini meiden und was ist die Alternative ?“* — gilt erst nach erneuter Bestätigung. Danach: *„bevor wir eine Entscheidung treffen zu gemini - welche die bisher beste Variante war. Open Router
haben wir bereits mit anderen Alternativen geprüft und dokumentiert - wenn du eine bessere Lösung als Gemini findest können wir gerne wechseln.“*
→ Bis zur Entscheidung gilt weiter **E-202**; der Vergleich steht in IK §4.3.1. Alles unten ist die **angehaltene** Fassung.

**Entschieden:** Das neue System **und** neue Messungen nutzen keine KI-Dienste mit unklaren Bedingungen. Betroffen: **Gemini**, **Groq** (beide
*„not for consumer use“*) und, solange unklar, **Z.ai** (Klausel 05.12.2026). Zulässige Wege: **lokal am Desktop** (RTX 3090, offene Modelle unter
Apache 2.0), **OpenRouter** (Gratismodelle, 1.000 Anfragen/Tag), **Cloudflare Workers AI** erst nach gelesenem Hauptvertrag.

**Ersetzt:** E-202, Punkt *„Desktop-Messungen (Gemini Schlüssel 2, Groq) bleiben wie bisher“*. Vorhandene Messergebnisse behalten ihre Gültigkeit
(R-R11); nicht mehr zulässig sind **neue** Abrufe.

**Folgen:**
- **IK-2-Stichprobe (E-309/E-310):** nicht über Groq. Kandidaten lokal gpt-oss-20b und qwen3.8-27b (4-Bit), dazu OpenRouter-Gratismodelle bzw.
  Cloudflare gpt-oss-120b. **Vor dem Bau:** Wissenshorizont je Modell (20b nie gemessen), Lesegüte gegen die Handeinordnung, danach Prüffenster und
  Blöcke neu zählen; unter 20 Blöcken neue Vorlage (E-265).
- **YouTube (E-201):** der Weg über Gemini bleibt gesperrt; er braucht eine eigene Ausnahme des Nutzers.
- **Betrieb:** unverändert, das NB ruft seit E-202 kein LLM auf. Die Schlüssel in `.env` fasst Claude nicht an; Code-Anbindungen werden in P3 nach
  Rücksprache entfernt (Umbau-Regel).
- Vorgaben IK §4.3 Nr. 1–5 gelten (Modellwahl durch Messung, gleiches Modell in Messung und Betrieb, keine Bestände an Dienste, funktionsfähig ohne LLM).
- Downloads (~32 GB, Ablage D:) und Programme erst in P3 mit eigenem Ja.

---

# E-313 · IK-3 = G-a: Gemini bleibt, bis etwas Besseres gemessen ist; LLM nur mit nachgewiesenem Nutzen; kein LLM auf Notebook oder PC (19.12.2026)

Nutzer 19.12.: *„Gemini bis wir etwas besseres messen bzw. wenn wir kein LLM nutzen wenn kein Nutzen gegeben ist. Am Notebook kann kein LLM laufen. Der PC
bleibt nur Entwicklung.“* · Anlass: Vergleich IK §4.3.1 (G-a / G-b). **Ersetzt E-312** (war angehalten, nie in Kraft).

**Entschieden:**
1. **Gemini bleibt** das geplante Modell (heute 3.5-flash-lite). Gewechselt wird nur bei **gemessen Besserem**; gleich gut
   genügt als **Reserve**. Für das Lesen von Meldungen gelten dieselben 60 + 110 Titel; andere Aufgaben brauchen ihre eigene Messung (IK §4.3 Nr. 1).
2. **LLM nur mit Nutzen:** Ist kein Nutzen gegeben, wird kein LLM eingesetzt; es bleibt bei der Fassung ohne LLM.
3. **Kein LLM läuft auf eigenen Geräten im Betrieb.** Das Notebook ist zu schwach, der PC ist nur Entwicklung.

**Meine Lesart (widersprechbar):** „Am Notebook kann kein LLM laufen“ meint das Modell selbst. Das Notebook darf einen Dienst wie Gemini über das Netz
fragen — sonst wäre Gemini im Betrieb gar nicht nutzbar. „Nutzen“ lese ich als: mehr als dieselbe Anzeige ohne LLM; wie das geprüft wird (unten), ist
meine Ausgestaltung. Nicht betroffen sind Komponenten **außer** LLM (kleine Klassifikatoren, Lernverfahren, IK §3.2) und das **Ansehen** der App am PC (E-298).

**Folgen (fachlich):**
- **Lokale Modelle scheiden auch als Herausforderer aus** (gemessen wird nur, was später laufen kann); der Download (~32 GB) entfällt. Herausforderer:
  OpenRouter-Gratismodelle; Cloudflare erst nach gelesenem Hauptvertrag. Reserve bei einer Sperre wird, wer mindestens gleich gut liest.
- **Keine Betriebsaufgabe am PC:** IK §4.3 Nr. 2 (Tagestexte und Analyst am Desktop, Übergabedatei) entfällt. Jede Rolle im Betrieb fragt vom Notebook aus
  oder gibt es nicht; das gilt auch für den Ereignis-Leser, der bisher nur am PC lief.
- **Nutzenprüfung je Rolle (P3):** gemessene Rollen gegen die Fassung ohne KI (Grundquote, einfache Regel); Erklär-Rollen gegen den festen Satz aus dem
  Code, an denselben Fällen, ohne dass der Nutzer weiß, welcher Text von wem ist. Umfang und Schwelle stehen vor dem ersten Blick fest.
  „Stufe C ohne Messung zulässig“ (IK §2, §3) heißt damit: **keine Trefferquote nötig, aber Nutzenprüfung und Treue vor dem Betrieb**.
- **Zusammenhangs-Analyst (E-304):** Er hat keine Fassung ohne LLM zum Vergleich, und sein Urteil (P3-L7) entsteht erst aus einem Archiv über Jahre. E-304
  bleibt bestehen; ob er ab P3-Start **still mitschreibt** (ohne Anzeige) oder erst gar nicht anläuft, lege ich beim P3-Start eigens vor.
- **IK-2-Stichprobe (E-309/E-310):** Was mit Groq gemessen wird, gilt nur für Groq. Für den Betrieb muss Gemini mitgemessen werden; sein Wissen endet erst
  ~Okt./Nov. 2025. Mit Puffer bleiben rund 11–12 Monate, höchstens 22–24 Blöcke, belegt geschätzt **16–17, also unter 20**. Nach heutiger Schätzung wäre das
  nach der Messnorm **kein Befund** (Stufe A); möglich bliebe Stufe B (k von n mit Grundquote, E-306). Vor dem Bau neu zählen und **neu vorlegen** (E-265).
- **E-202 gilt weiter:** Das Notebook ruft bis zur Umstellung in P3 kein LLM auf; Einschalten nur nach Nutzenprüfung, Prüfung der Bedingungen und eigenem Ja.
  Desktop-Messungen mit Gemini (Schlüssel 2) und Groq bleiben erlaubt (Entwicklung). **YouTube bleibt gesperrt** (E-201).
- **Restrisiko:** Googles Bedingungen bleiben unklar; bei einer Sperre fehlen KI-Texte, Signale und Schutz laufen weiter.

---

# E-314 · Nutzervorgabe: Die KI soll bei der Bewertung für Kauf und Verkauf unterstützen; Fragefunktion (D-a bis D-c) zurückgezogen (19.12.2026)

Nutzer 19.12.: *„Verstehe deinen Vorschlag für vorbereitete Fragen ohne KI nicht vollständig. Was bringt mir das genau im Betrieb und für meinen Handel? Dein
Beispiel - Regelxy lief zuletzt um 9 Uhr ist für mich kein Anwendungsfall. Die KI soll mich bei der Bewertung der Daten,Indikatoren und der Wahrscheinlichkeit
in der Zukunft für Handel, kauf, verkauf unterstützen.“*

**Vorgabe (Nutzer):** Die KI soll bei der **Bewertung** von Daten und Indikatoren und bei der **Wahrscheinlichkeit** für Handel, Kauf und Verkauf
unterstützen. Bestätigt E-304 Nr. 3 und das übergeordnete Ziel.

**Meine Lesart (widersprechbar):** Das ist der Maßstab für jede KI-Funktion, auch beim Halten eines Bestands. Die Frage „Soll die App Fragen beantworten?“
ziehe ich deshalb zurück und plane keine Fragefunktion; Auskünfte zum Systemzustand bleiben in Kachel 8.

**Folge:**
- An ihre Stelle tritt das **Handelsblatt je Asset** (IK §4.4 Fassung 4): Ausblick je Horizont, dafür und dagegen, was die Einschätzung kippen würde, was die
  KI aus Texten beiträgt.
- **Offen, beim Nutzer:** wie weit die KI gehen darf (U-a Information liefern und abwägen, die Messung rechnet die Wahrscheinlichkeit · U-b zusätzlich ein
  eigenes Kauf-/Verkaufsurteil testen · U-c das Urteil sofort zeigen). Das zieht die in E-289 Teil C für P3 vorgemerkte Frage nach der Öffnung von E-187 vor.

---

# E-315 · IK-4 = U-b: volle Nutzung der KI als Test; das System beantwortet Standardfragen selbständig; Antworten je Strategie und Betragshöhe (19.12.2026)

Nutzer 19.12.: *„Vollständige Nutzung testen bzw. Designen - wir können mit zB 10 Standardfragen als Vorgabe starten, eigene Texte und Fragen in der App würde ich
nicht oder selten nutzen, das System soll vor allem autonom liefern.“* · dazu: *„Wenn sinnvoll lasse auch bereits bekannte und gemessene Informationen einfließen damit
sparen wir Zeit …“* · und: *„wie bereits angemerkt du kannst nicht 1+1 zusammenzählen z.B. nur ein Beispiel: realisierter Preis btc, kaufen, verkaufen, halten? das kommt auf die Strategie
an - verkaufen ist zu spät, kaufen ja mittlere Beträge, kaufen hohe Beträge  NEIN - wenn es nicht der boden bzw. Kapitulation ist - es hängt davon ab was man möchte und der Markt darf einem
nicht uninvestiert davonlaufen.“* · Vorlage: IK §4.4.

**Entschieden:**
1. **Volle Nutzung wird entworfen und getestet.** Meine Lesart: das ist U-b, also auch die Abwägung und ein eigenes Urteil der KI, gezeigt erst bei Nachweis.
2. **Das System liefert selbständig** Antworten auf feste Standardfragen („z. B. 10“ ist ein Startwert, keine Grenze).
3. **Eigene Fragen in der App** würde er *„nicht oder selten“* nutzen. Meine Lesart: nicht im ersten Bau.
4. **Vorhandene Messungen werden genutzt**, nichts wird doppelt gemessen (IK §4.4.6).

**Nutzervorgabe (Grundsatz, der realisierte Preis ist nur das Beispiel):** Kein Punkt spricht für sich „dafür“ oder „dagegen“. Die Antwort hängt an der **Strategie**, an der **Handlung** und an der
**Höhe des Betrags**; das Risiko, **nicht investiert zu sein**, zählt mit. *Lesart:* Punkte werden im Blatt nie ungemessen zusammengezählt.

**Folge (fachlich, widersprechbar):**
- **Öffnet für den Test** E-187 (das LLM urteilt nicht über die Zukunft) sowie IK §2 Nr. 1 und 4, §3.1 Zeile 6 und 9, §4.2.1 Nr. 1. **Nicht geöffnet:** Auslösen (P8, E-289 C), Anzeige des Richtungsurteils ohne Nachweis.
- Handelsblatt: Antworten je Strategie × Handlung mit Betragshöhe (§4.4.3), zehn Standardfragen (§4.4.4), selbständiger Ablauf (§4.4.5), Test T1 Texte → T2 Einwand und Antwort zur Handlung → T3 Richtung (§4.4.7). Die Antwort zur
  Handlung kommt aus einer Regeltabelle je Strategie; die KI antwortet still mit, bis sie nachweislich besser ist.
- E-313 gilt weiter: ohne nachgewiesenen Nutzen tritt die feste Regeltabelle an die Stelle der KI. E-202, E-216, E-200, E-264 und E-265 gelten; in P2 wird nicht gemessen, nichts gebaut.
- Bestände gehen nie an einen Dienst; gefragt wird für alle beobachteten Werte.
- **Formprobe** (`p87`, `p87b`, `p87c`, keine Messung; ein Wert, ein Tag): Mit neutralem Ziel sagte Gemini von sich aus „nicht verkaufen“ (10 von 10) und „keinen hohen Betrag“ (8 von 10), beim mittleren
  Betrag legte es sich nicht fest. Beim Ton der US-Notenbank schwankte gpt-oss, und 7 von 10 seiner Zitate waren nicht wörtlich → der Ton braucht erst die handgeprüfte Menge (L1).
- Gegenprüfung: 9 Muss behoben (u. a. geleitete Probe, einseitige Zahl zum Warten, Prüfversprechen beim mittleren Betrag).

*(Die offene Frage zum „mittleren Betrag“ ist durch E-316 neu gefasst.)*

---

# E-316 · Nutzervorgabe: Spot Kern kauft langsam in Stufen bis zum Boden; Maßstab sind zwei Risiken — zu früh alles investiert, zu wenig investiert (19.12.2026)

Nutzer 19.12.: *„Wir haben doch die Bereiche bzw. Stufen sollte das dort nicht abgebildet werden mit den mittleren Beträgen? Es geht darum langsam bei Spot bis zum Boden zu kaufen in einem Bereich zu
kaufen - sicherheit da man den echten Boden selten treffen kann. Risiko verringern für: zu früh alles investiert - kein Geld für tiefere Kurse oder zu wenig investiert Boden war bereits drinnen und
kurse steigen wieder Übergang Bullenmarkt und man ist auf der Seitenlinie.“* · Anlass: IK §4.4.8 Fassung 1 (MB-a bis MB-c), zurückgezogen.

**Vorgabe (Nutzer):** Spot kauft langsam in einem Bereich bis zum Boden. Zu verringern sind beide Risiken: kein Geld mehr für tiefere Kurse, und an der Seitenlinie stehen, wenn der Markt wieder steigt.

**Meine Lesart (widersprechbar):** Die mittleren Beträge gehören auf die vorhandenen Stufen q ≤ 0,20 / 0,10 / 0,05 (E-229). Das gilt für frisches Geld und, falls es sie nach der Freigabe gibt, für die gesammelten Raten.

**Widerspruch, offen benannt:** E-234 (Zusatzgeld „einsetzen“ erst an der Kapitulation), E-273 (Pause-Raten erst ab der Kapitulation, sonst „sidelined“) und E-275 (weitere Teile nur an weiteren Kapitulationen)
gelten, bis der Nutzer die Frage unten beantwortet. Die Nachzeichnung (`p87d`, Beschreibung, keine Messung): Mit der heutigen Regel wäre 2018/19 nichts investiert worden.

**Entschieden durch E-317** (Stufen mit weichem Übergang). Vorgelegt war: ST-d Stufen, Kapitulation und Rest in zwei Schritten im Übergang (Empfehlung) · ST-b Stufen und Kapitulation · ST-c wie am 16.12. Danach: Größe der Teile.

*Gegenprüfung 19.12.:* 7 Muss behoben. Das Startdatum der ersten Rechnung blendete den Fehlstart vom Mai 2014 aus; die erste Empfehlung (Rest auf einmal) hätte dort am Tief kein Geld mehr gehabt und ist verworfen.

---

# E-317 · Spot Kern: Stufen mit weichem Übergang; Marken schrumpfen mit den Rückgängen; echte Kapitulation nur mit hohem Volumen (19.12.2026)

Nutzer 19.12.: *„stufen mit weichem übergang - ein Fehler bei dir 100 Prozent gibt es nicht. Die Rückgänge bei btc wurden immer kleiner das ist zu berücksichtigen. Echte Kapitulationen sind durch hohes Volumen
gekennzeichnet ohne dieses ist es keine echte Kapitulation.“* · Vorlage: IK §4.4.8 Fassung 3 (E-316).

**Entschieden (Nutzer):**
- Spot Kern kauft in **Stufen** (q ≤ 0,20 / 0,10 / 0,05), an **echten Kapitulationen** und in einem **weichen Übergang**.
- Die kleiner werdenden Rückgänge von BTC sind zu berücksichtigen.
- **Ohne hohes Volumen keine echte Kapitulation.**

**Meine Lesart (widersprechbar):** „100 Prozent gibt es nicht“ meint die Marke „100 % über dem Tief“; sie läge heute fast am alten Rekord. Für die zweite mögliche Lesart („nie zu 100 % investiert“) gilt: Das letzte Geld bleibt frei, bis die
tiefe Zone verlassen ist.

**Fachlich ausgearbeitet (widersprechbar, IK §4.4.8):** Übergang nach einem Viertel und nach der Hälfte des logarithmischen Wegs vom Tief zum alten Rekord, letzter Teil bei q > 0,50 (E-246; nach Blick gesetzt, in P3 zu prüfen). Bodenregel
**Fassung 2:** Sturz ≤ −3 σ, q des Vortags ≤ 0,20 **und** Umsatz ≥ 90. Perzentil nach §27.14 (dort am 07.12. vorab gesetzt). An jeder echten Kapitulation die Hälfte des noch freien Gelds.

**Geändert:**
- E-229: „sperrt nichts“ gilt **für den Umsatz** nicht mehr; die Zählung „k von n“ ist ohne ihn neu festzulegen.
- E-230: Fassung 1 ohne Volumen. Die geforderte Begründung ist die Fachvorgabe des Nutzers, nicht 2018; geprüft werden kann sie nur an neuen Daten.
- E-234: „einsetzen“ erst an der Kapitulation. E-275 und V18: je ⅓ nur an Kapitulationen.
- E-273 (Pause-Raten erst ab der Kapitulation, keine Rest-Regel) — *dass die Staffel auch für Pause-Raten gilt, ist meine Lesart.*
- E-228, E-235, E-276: neue Mail-Anlässe an Stufen und Wegmarken; „bereithalten“ geht in der ersten Stufe auf.
- E-246: q > 0,50 ist jetzt auch der Auslöser für den letzten Teil.
- E-278 bleibt als **Beschreibung** der Marktphase („Erholung“ +50 %, „gefestigt“ +100 % vom Tief). Der weiche Übergang beim Kaufen hat eigene Marken. Ob die Beschreibung ebenfalls mitschrumpfen soll, ist fachlich nachzuziehen.
- E-233 bleibt: Das System nennt Teile, der Betrag bleibt beim Nutzer.

**Folge:** Der 05.06.2026 war nach der vorab gesetzten Grenze keine echte Kapitulation; gegen das letzte Jahr gemessen wäre er eine. Die Definition von „hoch“ ist in P3 vorab festzulegen.

**Grenzen:** Beschreibung an fünf bekannten Phasen, keine Messung (E-63, E-216); 2015 ohne Umsatzdaten, November 2022 gestört. Prüfung in P3 (E-242), womöglich erst in Jahren belegt. Es gibt heute keinen Code dafür; der Betrieb bleibt unverändert.

**Anteil der drei Stufen:** vorgelegt 30 / 50 / 75 %. Nutzer 19.12.: *„Eine Mischvariante von 50 und 70 ausarbeiten“* → 60 %. Aufteilung GM-1/2/3 vorgelegt, überholt durch **E-318** (zwei Töpfe).

*Gegenprüfung 19.12.:* Zahlen reproduziert, 9 Muss zum Text behoben. Nach Nutzerangabe (04.12., rund 41.000 $) ist Bitcoin nach dem Datenende weiter gefallen; nichts wurde daran eingestellt (E-200).
*(Dazu **E-318**, 19.12.: Geldfluss ersetzt durch zwei Töpfe.)*

---

# E-318 · Spot Kern: zwei getrennte Töpfe — Stufenkauf ohne Kapitulation, eigene Cashreserve für die Bodenbildung nach einer echten Kapitulation (19.12.2026)

Nutzer 19.12.: *„Bin mir unsicher da die Varianten sehr ähnlich sind - bin der Meinung, dass man ohne Kapitulation bereits gut investiert sein sollte - die Kapitulation könnte schwach oder gar nihct eintreten - weiters ist die
Bodenbildung aus der Kapitulation ein längerer Prozess und sollte aus einer eigenen definierten Cashreserve erfolgen.“* · Vorlage: IK §4.4.8, Nachtrag Mischvariante.

**Entschieden (Nutzer):**
- Ohne Kapitulation soll man bereits **gut investiert** sein; sie kann schwach sein oder ausbleiben.
- Die **Bodenbildung nach der Kapitulation** ist ein längerer Prozess und wird aus einer **eigenen, definierten Cashreserve** gekauft.

**Fachlich ausgearbeitet (widersprechbar, IK §4.4.9):** Topf 1 je ein Drittel an q ≤ 0,20 / 0,10 / 0,05, Freigebliebenes über den weichen Übergang (E-317). Topf 2 in drei gleichen Teilen: echte Kapitulation, dann die nächsten
zwei der Ereignisse zweites Tief (oder weitere echte Kapitulation) · ein Viertel · die Hälfte des Wegs. Ohne echte Kapitulation bleibt Topf 2 unangetastet. Abweichung von der Nutzervorgabe 12.07.2026 (20/30/50 in der alten Kette): gleiche Teile.

**Ändert E-317:** „Hälfte des noch freien Gelds“ an der Kapitulation und die gemeinsamen Anteile entfallen; „das letzte Geld bleibt frei, bis die tiefe Zone verlassen ist“ gilt nur noch für den Rest von Topf 1; „fehlt die Kapitulation, kauft der Übergang“
gilt **nicht** für die Reserve. Definition der echten Kapitulation und Wegmarken bleiben. **Stellt für Topf 2 wieder her:** E-234, E-235 („bereithalten“, jetzt für die Reserve), E-273/E-275 (ohne Kapitulation „sidelined“). Aus E-275 geändert: Teile
auch ohne weitere Kapitulation. RM-4 bleibt getrennt.

**Konflikt mit E-316, offen benannt:** Ohne echte Kapitulation bleibt die Reserve auch im neuen Bullenmarkt draußen (streng gezählt in vier von fünf Phasen). Folgt aus den Nutzerworten vom 07.12. und 16.12.; jederzeit widersprechbar.

**Größe der Reserve:** vorgelegt 20 / 30 (Empfehlung) / 40 % → entschieden in **E-319: rund 20 %**. Beschreibung, keine Messung (E-63, E-216); Prüfung in P3 (E-242). Kein Code, Betrieb unverändert.

*Gegenprüfung 19.12.:* Zahlen reproduziert, 6 Muss behoben; Regel für Teil 2 und 3 geändert (Fassung 1 hing an einer 30-Tage-Frist, also am Kalender, und war 2020 nach 24 Tagen leer).

---

# E-319 · Spot Kern: Cashreserve für Kapitulation und Bodenbildung rund 20 % des Gelds für den Bodenkauf (19.12.2026)

Nutzer 19.12.: *„Kapitulation bzw. Boden ca. 20 Prozent wäre ausreichend denke ich“* · Vorlage: IK §4.4.9 (E-318).

**Entschieden:** Topf 2 (Cashreserve) **rund 20 %**, damit Topf 1 (Stufenkauf mit weichem Übergang) rund 80 %. Meine Empfehlung war 30 %.

**Was daraus folgt (in runden Anteilen am Geld für den Bodenkauf, nie Euro, E-233):** je Stufe rund 27 %, je Teil der Reserve rund 7 %. Ohne echte Kapitulation bleiben rund 20 % draußen, auch im neuen Bullenmarkt. Am Boden bleibt weniger Geld für eine
lange Bodenbildung; das ist der angenommene Preis. Beschreibung, keine Messung; die Regel geht als Ausgangsfassung in den Messplan P3 (E-242). Es ist eine Risikowahl des Nutzers, keine gemessene Schwelle.

**Kein Code geändert. Betrieb unverändert.**

---

# E-320 · Block E: Eckpunkte Multiasset (G21) und Rest Spot (G20) als Vorgabe; Zweck der Signale offen (19.12.2026)

Nutzer 19.12.: *„Ja, weitermachen“* · dazu: *„immer prüfen gegenprüfen und in die doku, plan und regelwerksdokumente“* · Vorlage: [`Voranalyse_E_Eckpunkte_19_12.md`](Voranalyse_E_Eckpunkte_19_12.md) (unabhängig gegengeprüft, 8 Muss und 12 Soll eingearbeitet).

**Fachlich festgelegt (widersprechbar, keine Nutzerentscheidung):**
- **Klassen** Aktien · Themen-ETF · Gold/Silber · Kupfer/Erdgas. **Absicherung** (inverse ETF) ist keine eigene Strategie, sondern gehört zu „Risiko quer“ (Abweichung von E-67).
- **Ziel-Stufe** Signal in allen vier Handlungsphasen (Nutzer 24.11.), **Heute-Stufe** Information. Führung vorhandener Werte vor Einstieg. Horizont rund ein Monat, länger nur Information. Frage **wann**, keine Rangliste. Vorerst kein Hebel-Strang.
- **Daten:** Messen mit den Branchen der Datenbibliothek Kenneth French, PAXG, Weltbank und EIA; Betrieb mit Bitpanda. Die Binance-Kontrakte auf Aktien und Rohstoffe (seit 11.12.2025) sind Gegenprobe. Bitpanda-Kerzen beginnen am 30.11.2026 und dürfen nur bestätigen (E-200).
- **Messbar** im vereinbarten Fenster ab 2018: 1 Monat 36 Blöcke, 3 Monate 12 = kein Befund.
- **Umsetzung** erst, wenn Krypto trägt (E-67, E-169), im Rahmen von höchstens zwei Vorhaben (E-264).
- **Rest Spot, Ausgangsfassung:** Zusatzgeld und Pause-Raten teilen sich im selben Verhältnis auf beide Töpfe (rund 80 zu 20); eine übrige Reserve wird am nächsten Boden neu gedrittelt (Prüfung in P3, E-275); Erlös aus Teilverkäufen bleibt offen (E-270).

*(Nachtrag 19.12.: (1) beantwortet durch **E-321**: Ertrag, nur steuereinfache Werte.)*

**Offen beim Nutzer:** (1) **Zweck der Multiasset-Signale** — E-a mehr Ertrag · **E-b weniger Rückgang (Empfehlung)**, Voranalyse E §6; greift die nie entschiedene engere Wahl W1 aus E-129 auf. (2) danach: eigene Mails für Stufen, Wegmarken und zweites Tief (neue Ausnahmen von E-223).

**Dabei nachgezogen:** Spot Kern (E-227 bis E-319) und die Rolle der KI (E-303 bis E-315) standen nicht im Regelwerksmanual; jetzt §13. **Kein Code geändert. Betrieb unverändert.**

---

# E-321 · Multiasset: nur steuereinfache Bitpanda-Werte, Zweck Ertrag, Sparplan wo sinnvoll (19.12.2026)

Nutzer 19.12.: *„ok zuerst korrektur - nur steuereinfache BP Assets: Aktien, ETF und Rohstoffe ohne echte Metalle mit Einlage. Die eher sicheren Werte sollen auf Ertrag gehen, ggf. auch mit Sparplänen wenn sinnvoll. Krypto ist am riskantesten mit hohem Potential hier hast du als Experte die korrekten Informatinen wo grundsätzlich stabil Investiert werde kann und wo sehr hohes Risiko besteht.“* · Vorlage: [`Voranalyse_E_Eckpunkte_19_12.md`](Voranalyse_E_Eckpunkte_19_12.md) §6 (unabhängig gegengeprüft).

**Entschieden (Nutzer):**
- **Nur steuereinfache Werte** aus dem Wertpapierbereich von Bitpanda. Bitpanda Metals scheiden aus; *Lesart:* auch Wertpapiere mit physisch hinterlegtem Metall. Gold (OD7H) und Silber (OD7N) der Watchlist bleiben, sie sind Wertpapiere auf Terminkontrakte.
- **Zweck: Ertrag** (Lesart: Wertzuwachs samt Ausschüttungen) bei den **eher sicheren** Werten. Für Einzelaktien, Themen, Kupfer und Silber ist damit nichts weiter entschieden. Die Wahl E-a/E-b aus E-320 ist damit beantwortet; die Trendbremse bleibt nur ein möglicher Kandidat für „Risiko quer“.
- **Sparplan**, wo fachlich sinnvoll.

**Fachlich festgelegt (vom Nutzer übertragen, widersprechbar):**
- **Risikostufen:** 0 ruhig (Geldmarkt, kurze Anleihen) · 1 Grundlage (breite Aktien Welt/USA; Gold als Ergänzung) · 2 erhöht (Regionen, Nasdaq, Kupfer, Silber) · 3 hoch (Minen, Themen, Einzelaktien) · 4 sehr hoch (BTC, ETH, BNB, XRP) · 5 extrem (SOL und übrige Altcoins) · nicht zum Halten (Erdgas, inverse ETF, Hebel). Beschreibung, keine Messung, keine Schwelle, kein Asset-Urteil für Signale (Regel 3).
- **Sparplan sinnvoll** nur für einen breiten Aktien-ETF, besser 15 bis 20 Jahre (nach zehn Jahren blieb die Kaufkraft in 85 bis 89 % der Fälle erhalten), Gold höchstens als kleiner Zusatz; nicht für Themen, Einzelaktien, Erdgas, Absicherung. Er läuft durch, keine Raten-Mail, keine Pause (Regel 1). Für Krypto gilt weiter E-227/E-272.
- **Prüfung eines Signals** (Stufe 2 und 3): besser als Halten derselben Klasse; der Welt-ETF ist nur Auskunft. Die Grundlage ist eine Ausnahme vom Ziel „Signal je Klasse“ (24.11.): dort ist Halten die Antwort.
- **Rückgangsalarm 15 %** bleibt auf dem Gesamtbestand; er stoppt keinen Sparplan (E-271).
- Belegt ist Ertrag aus dem Halten, nicht aus dem Handeln (E-129).

*(Nachtrag 19.12.: beantwortet durch **E-322**: G-a Welt-ETF.)*

**Offen beim Nutzer:** stabile Grundlage — G-a Welt-ETF mit Sparplan (Empfehlung) · G-b gemischt mit ruhigem Teil · G-c keine, Voranalyse E §7. In der Watchlist steht heute kein breiter Aktien-ETF.

**Kein Code geändert. Betrieb unverändert.**

---

# E-322 · Multiasset: ein breiter Welt-ETF wird die stabile Grundlage (G-a) (19.12.2026)

Nutzer 19.12.: *„Welt-ETF“* · Vorlage: [`Voranalyse_E_Eckpunkte_19_12.md`](Voranalyse_E_Eckpunkte_19_12.md) §7.

**Entschieden — G-a (von 3):** Neben Krypto bekommt das System **einen breiten Aktien-ETF auf die ganze Welt** als stabile Grundlage, mit Sparplan.

**Folgerungen (fachlich, widersprechbar):**
- Er wird **gehalten**; kein Signal, keine Raten-Mail, keine Pause. Das System zeigt Stand und Lage (E-321). Er ist Auskunft zum Vergleich, keine Prüfung für andere Klassen.
- **Angenommener Preis:** Rückgang seit 2018 bis 34 %, 2008/09 rund 56 %; Erholung 5 bis 7 Jahre. Der Alarm bei 15 % auf dem Gesamtbestand bleibt und stoppt den Sparplan nicht (E-271).
- **Beim Nutzer:** Produkt, Rate, Anteil und Beginn. Vor der Aufnahme prüfen: steuereinfach, Meldefonds, ausschüttend oder thesaurierend, kein hinterlegtes Metall.
- **Aufnahme ins System** in P3 mit dem gebündelten Notebook-Paket; die Watchlist bleibt bis dahin unverändert.

Nicht gewählt: G-b gemischt mit ruhigem Teil (jederzeit nachholbar) · G-c keine Grundlage. **Kein Code geändert. Betrieb unverändert.**

*(Nachtrag 19.12.: beantwortet durch **E-323**: ML-a.)*

**Offen beim Nutzer (letzte Frage von Block E):** eigene Mail für jeden Kaufschritt am Boden bei Spot Kern — ML-a jeder Schritt (Empfehlung) · ML-b nur Anfang und Kapitulation, Voranalyse E §5.1.

---

# E-323 · Spot Kern: eigene Mail für jeden Kaufschritt am Boden (ML-a); Block E abgeschlossen (19.12.2026)

Nutzer 19.12.: *„Jeder Kaufschritt“* · Vorlage: [`Voranalyse_E_Eckpunkte_19_12.md`](Voranalyse_E_Eckpunkte_19_12.md) §5.1.

**Entschieden — ML-a (von 2):** Jeder Kaufschritt der zwei Töpfe (E-317, E-318) bekommt eine **eigene Mail** als Hinweis mit Vorbehalt und steht auf der Statusseite: die drei Stufen, die Wegmarken ein Viertel und die Hälfte, das Verlassen der Zone,
die echte Kapitulation, das zweite Tief. **Vierte ausdrückliche Ausnahme von E-223** in dieser Zeile, nach E-228, E-232/E-237 und E-235/E-276.

**Fachlich festgelegt (widersprechbar):** eine Mail für BTC, ETH und SOL gemeinsam (E-236) · Anlässe am selben Tag in einer Sammelmail · Kennung [HANDLUNG], dieselbe Meldung klingelt in der App (E-292) · nennt Anlass, Topf, Teil und was danach frei ist, **nie einen Betrag** (E-233) ·
„bereithalten“ für die Reserve steht in der Mail der ersten Stufe · Vorbehalt: gemessen nicht belegt; 2014 alle drei Stufen neun Monate vor dem Tief.

**Größenordnung** (Nachzeichnung p87f, Beschreibung bis 04.10.2026): 3 bis 6 Mails je Tiefphase, 17 bis 23 seit 2014.

**Block E (G20, G21) ist damit abgeschlossen.** Nicht gewählt: ML-b nur Anfang und Kapitulation. Kein Code geändert, Betrieb unverändert. **Nächster Block: R (Rolle REGEL0).**

---

# E-324 · REGEL0 wird sofort ersetzt, nicht erst nach P3: Schwachpunkte aufarbeiten, selektiver und lageabhängiger Hebel (19.12.2026)

Nutzer 19.12.: *„Wir benötigen eine saubere Aufarbeitung der Schwachpunkte von Regel0 und einen SOFORTIGEN und verbesserten Ersatz, das bedeutet nicht, dass Regel0 vollständig falsch ist sondern hier sind mehrere Parameter relevant, 1. der gesamte Markt ist bereits gestiegen, das sehe ich selbst. 2. Die neuen Regeln sollen
selektiv einen Hebel erzeugen wie vorgesehen aber je nach Lage, Markt, Politik und Finanzen, etc. … Das System soll intelligent und dynamisch funktionieren und du willst mir einfache Kalkulationen mit einem simplen Regelwerk verkaufen.“*

**Entschieden (Nutzervorgabe):** Ersatz jetzt; selektiv; abhängig von Lage, Markt, Politik, Finanzen. Die Frage RZ-a/b/c (Voranalyse R §4) ist damit überholt.
**Meine Lesart (widersprechbar):** öffnet für dieses Vorhaben E-216 (keine Messung in P2), E-156 (nur neue Information) und E-170 F-B (Lage nur Information). Nicht geöffnet: Messnorm, E-200 (Daten ab 01.12.), E-313 (KI nur mit Nutzen), Regeln 1 bis 4.

**Gemessen am selben Tag** ([`Voranalyse_R`](Voranalyse_R_REGEL0_19_12.md) §6 bis §9, [`Vorabfestlegung`](Vorabfestlegung_Regel1_19_12.md) §8 und §10; vier Prüfdurchgänge):
- REGEL0: +0,66 % je Signal vor Kosten, davon +0,57 % Markt, +0,09 % Coin-Auswahl. Ein einzelnes Signal ist nichts wert.
- Lineares Modell aus Lage, Politik, Finanzen und Coin sowie „der Markt dreht“: **tragen nicht**.
- Coin-Auswahl mit lernendem Modell: bestes Zehntel +0,36 % [+0,23; +0,50] je 72 h gegen den Markt, über allen 20 Zufallswelten; nur relativ, vor Kosten kein eigener Ertrag, am Marktsignal kein Zusatznutzen. → **Auskunft**, kein Signal.
- Breites Anschlagen bei angespannten Aktienmärkten, BTC/ETH/SOL, 24 h: +1,51 % / +1,23 % vor Kosten — **Hinweis, kein Beleg** (Vorabkriterium verfehlt, September und Oktober 2026 ohne Stütze).

**Offen beim Nutzer:** wie der Ersatz REGEL0 ablöst (ER-a sofort, Mail als Hinweis ohne Hebelstufe, bräuchte eine Ausnahme von E-223 · ER-b erst still, Empfehlung des Prüfers · ER-c nebeneinander). Kein Code geändert, Betrieb unverändert.

---

# E-325 · „Marktsignal mit Lage“ abgelehnt; gefordert ist ein dynamisches Grundkonzept je Anlageklasse auf breiter Messung (19.12.2026)

Nutzer 19.12.: *„hast du alle u.U. tausende von INdikatoren und Marklagen gemessen … Du nimmst immer meine Beispiele her - ein Beispiel ist eines von vielen also du musst selbst den rest Evaluieren … wenn alles gestiegen ist - eine Info dass ich mit irgendeinem Asset einsteigen soll - ist das dein Ernst
… du hast mir noch immer kein Grundkonzept für den Ersatz der statischen Regel für eine dynamische und Marktflexible je Assetklasse und Lösung erstellt.“*

**Entschieden (Nutzervorgabe):** ER-a, ER-b und ER-c sind vom Tisch, der Entwurf in Voranalyse R §8 ist überholt. Kein Einstiegshinweis, der nur auf einem bereits gelaufenen Anstieg beruht. Statt einer Regel ein dynamisches System je Anlageklasse. Beispiele des Nutzers sind Beispiele; die Breite ist meine Aufgabe.

**Dazu gemessen:** Großatlas A bis M ([`Vorabfestlegung_Grossatlas`](Vorabfestlegung_Grossatlas_19_12.md)): 47.536 Einzelzusammenhänge, 4,4 Mio. Paare, 1.044 Tagesregeln, 2.700 Stundenregeln, tiefster Stand (M). Ergebnis und Konzept: [`Grundkonzept_Dynamische_Regeln`](Grundkonzept_Dynamische_Regeln_19_12.md).

**Offen beim Nutzer:** Freigabe, die ersten beiden Schritte (§8: Gefahr, Trend und Stärke je Asset; Regelvorrat Krypto im Wettbewerb mit REGEL0 und fester Trendregel) am Desktop zu bauen.

**Nach unabhängiger Prüfung (8 Muss eingearbeitet):** Gefahr ist erkennbar, Richtung nicht belegt; Trend ist eine Tendenz; „lernend besser als starr“ nicht gezeigt; einziger Hebel-Hinweis ist der Marktrückprall nach breiten Abverkäufen, seit 2025 verblasst. Ein belegtes selektives Hebelsignal ist nicht gelungen. Kein Code im Betrieb geändert, REGEL0 unverändert.

---

# E-326 · Das Konzept wird in Stufen gebaut; die Methode ist zu finden, nicht das Beispiel nachzubauen (19.12.2026)

Nutzer 19.12.: *„das muss in mehrere Stufen funktionieren … das Konzept sauber und ausreichend prüfen … Wie stark und warum (ob überhaupt) wirkt der btc 4 Jahreszyklus und wie wenden wir diesen an … Der REGELVORRAT - ist und war wieder nur ein Beispiel von mir eigentlich sollst du eine funktionierende Methode finden … „dort wo diese TRAGEN und WARUM““*

**Entschieden (Nutzervorgabe):** Stufenaufbau; alte Zeiträume zum Lernen nur mit Vorbehalt; nur sinnvolle Zusammenhänge; Zyklus auf Stärke, Ursache und Anwendung prüfen; der Regelvorrat ist kein Ziel an sich.

**Gemessen und unabhängig nachgerechnet** ([Plan und Ergebnis](Vorabfestlegung_Konzeptpruefung_19_12.md)):
- Regelwahl je Lage, Menge je Lage, Ähnlichkeit mit früheren Zuständen: **kein Nachweis** eines Vorteils gegen den einfachen Trend, in keiner Klasse. Sichtbar wären nur sehr große Vorteile.
- Gefahr: belegt. Ertrag: nur bei Krypto schwach lernbar, im Kern der Trend.
- 4-Jahres-Zyklus: **Hinweis**. Halving und US-Wahlzyklus sind nicht trennbar. Bodenphase (über 40 % unter dem Hoch, Hoch mindestens ein Jahr her): 3 von 4 Zyklen im Plus nach 180 Tagen, Grundquote 65 %.
- Am Boden Spot statt Hebel: Hebel 2 über 180 Tage bei Bitcoin je nach Zyklus bis 27 % Totalverluste, bei Ethereum bis 45 %.
- Einziger Vorlauf unter 25 Ketten: fallender Dollar → Bitcoin, Hinweis, ab 2023 nicht belegt.
- Hebel-Einstieg beim Trendwechsel und nach Zwangsverkauf: trägt nicht.

**Konzept:** [`Grundkonzept_Dynamische_Regeln`](Grundkonzept_Dynamische_Regeln_19_12.md) Fassung 3 mit den Stufen Lage · Umfeld · Trend · Gefahr · Auslöser und laufender Kontrolle.

**Offen beim Nutzer:** Fassung 3 als Grundlage für P3, mit Spot-Kaufstufen als erstem Signal und Hebel-Auslösern im stillen Wettbewerb. Kein Code geändert, REGEL0 unverändert.

---

# E-327 · Reihenfolge Krypto Spot → Multiasset → Hebel nur, wenn er funktioniert; nicht der Termin zählt, sondern die Reaktion (19.12.2026)

Nutzer 19.12.: *„1. aktuell ist die primäre Investition über Krypto Spot, dann Multiasset und dann Hebel nur wenn diese "funktionieren". Zusatzinfo auf BP können auch Aktien und andere Assets gehebelt werden,ist aber aktuell keine Thema. 2. Der Nachweis ob Hebel funktioniert wird meines Erachtens auch nach 300 Tagen nicht erfolgen - du musst alle relevanten Muster und Parameter, Indikatoren und Abhängigkeiten kennen um darauf zu reagieren. … wie reagiert der Markt darauf bzw. wie "warscheinlich" reagiert dieser. Der Termin selbst ist irrelevant als Info.“*

**Entschieden (Nutzervorgabe):**
- Reihenfolge Krypto Spot → Multiasset → Hebel. Löst die Reihenfolge aus E-169 ab (Hebel zuerst, Spot erst danach).
- Hebel nur, wenn er funktioniert. Hebel auf Aktien und andere Assets bei Bitpanda ist derzeit kein Thema.
- Warten auf einen Nachweis nach 300 Tagen ist kein Weg.
- Termine allein sind keine Information; verlangt sind Ausgang, Reaktion und Wahrscheinlichkeit. Die Fed ist ein Beispiel.

**Meine Lesart (widersprechbar):** Damit ist das Grundkonzept in Stufen die Grundlage für P3, mit den Spot-Kaufstufen als erstem Signal.

**Gemessen und unabhängig nachgerechnet** ([Plan und Ergebnis](Vorabfestlegung_Ereignis_Reaktion_19_12.md)): 120 Fed-Entscheide ab 2012, Zinsschocks ab 1976, 21 Größen gegen 11 Märkte, Stunden nach Fed und US-Inflation.
- Die **Überraschung** erklärt die Reaktion am selben Tag, der Zinsschritt nicht. Gold stieg bei strafferer Überraschung in 10 von 42, bei lockerer in 44 von 54 Fällen; Bitcoin ab 06/2019 in 9 von 22 und 17 von 26.
- **Danach** kein belegter Vorsprung, weder nach Stunden noch nach 5 oder 20 Tagen; 346 weitere Fassungen des Prüfers ohne Treffer aus Ereignissen.
- Zusatzfund „fallende 2J-Rendite → Aktien“ an nicht verwendeten Jahren (1977 bis 2014) und Märkten geprüft: **nicht bestätigt**.

**Folge:** Reaktionstabellen kommen als Szenario und Erklärung in die Stufe Umfeld. Kein Auslöser. Konzept Fassung 4.

**Offen beim Nutzer:** ob die REGEL0-Mails bis zu einem funktionierenden Auslöser ruhen (Rechnung, Protokoll und Führung offener Hebelpositionen laufen weiter). E-199 hielt sie unverändert. Kein Code geändert.

---

# E-328 · REGEL0-Einstiegsmails enden; Gerüst sofort in die Praxisprüfung; Coins nach echtem Nutzen (19.12.2026)

Nutzer 19.12.: *„ja hebelmails mit Regel0 können vorerst beendet werden. … DU / WIR brauchen ein Tragfähiges Gerüst … Dann muss das System SOFORT in der Praxis geprüft werden“* · *„ich habe neue Assets warum hast du das nihct erwähnt, berücksichtigt MSCI World, ....?“* · *„eine Auswahl und Bewertung … welche primär Assets mit tatsächlichem Nutzen für die Investoren bevorzugt“* · *„vor 2025 und der Wallstreet, Blackrock der Markt ein Spielcasino war jeder Müll ist gestiegen“*

**Entschieden (Nutzervorgabe):**
- REGEL0-Einstiegsmails aus, bis ein Auslöser funktioniert. Rechnung, Aufzeichnung und Führung offener Hebelpositionen laufen weiter. Ändert E-199.
- Das Gerüst wird ab sofort in der Praxis geprüft, ohne Mails.
- Auswahl bevorzugt Coins mit echtem Nutzen; Begründung aus heutigen Tatsachen, nicht aus der Zeit vor 2025.
- Beispiele des Nutzers sind zu vervollständigen; das Warum ist zu klären.

**Gemessen, zweimal unabhängig nachgerechnet** ([Plan und Ergebnis](Vorabfestlegung_Geldfluss_Geruest_19_12.md), [Grundkonzept Fassung 5](Grundkonzept_Dynamische_Regeln_19_12.md) §3.6, §3.7):
- Schwache KI-Aktien: Geld ging in Energie, Rohstoffe, defensive Aktien; Zufluss zu Bitcoin **nicht belegt** (16 von 32).
- Altcoins laufen derzeit besser, weil **Bitcoin** einen eigenen Schock hatte (Quantenwarnung 02.12., ETF-Abflüsse, Zwangsverkäufe). In früheren Fällen gab es keine belegte Fortsetzung.
- Großer Coin bricht aus eigener Ursache ein: danach meist weiter schwach (28 von 97 besser als der typische Coin).
- Gerüst: Schutz (Rückgang −30 statt −54 %), kein Ertragsbringer (nach Kosten 24 statt 31 % je Jahr; seit 2023 ist Halten besser).
- Coins besser als Bitcoin: 83 % (2021), seit 2022 je Kalenderjahr 3 bis 22 %; kurze Altcoin-Phasen gab es weiter (08 bis 12/2024: 80 %). Große genutzte Coins liefen seit 2022 besser als gleich große ungenutzte, aber nur SOL schlug Bitcoin (Hinweis).
- Heute am klarsten: HYPE (735 Mio. $ im Jahr an Halter), dann TRX, UNI, LINK, AERO, BNB; ETH und SOL als größte Plattformen mit wenig Ertrag für Halter. MORPHO und ONDO haben keine eigenen Einnahmen.

**Gebaut (Desktop, noch nicht am Notebook):** Schalter `regel0_mail_aktiv=false` in `regel0_betrieb.yaml` samt Anzeige und Prüfungen (K-R0M-1) · sechs gehaltene Positionen in der Watchlist: EUNL, AMZN, MSFT, XOM, OOEA, UNI (K-WL-6) · Praxisprotokoll `g5_praxis.py` (nur lesend auf der NB-Kopie).

**Mein Fehler:** Die sechs Positionen standen seit 16.12. im NB-Log als „ohne Watchlist-Eintrag“; ich hatte nur Watchlist gegen Watchlist verglichen.

**Vorschlag (widersprechbar):** Gruppe D („kein messbarer Nutzen“) bekommt keine Kaufhinweise; Prüfung je Quartal, kein Dauerurteil (Regel 3).

---

# E-329 · Indikatorenliste für das Gerüst, Wale, Welt-ETF-Sparplan läuft schon (19.12.2026)

Nutzer 19.12.: *„bitte auch die Wal-käufe, Verkäufe berücksichtigen diese starten gerade wieder. … Hier brauchen wir eine nahezu taxative Liste sonst kannst du die Historie nicht vergleichen. Wie gehst du hier vor? Hinweis zu MSCI World - ja ist bereits ein Sparplan.“*

**Vorgelegt:** [Indikatorenliste](Indikatorenliste_Geruest_19_12.md) mit 12 Bereichen und 102 Zeilen (Historie, abgedeckte Bitcoin-Zyklen, Quelle, bisheriges Ergebnis, Rolle), 32 Leitwerte, Vergleichsverfahren in sieben Punkten.

**Nutzertatsache:** Der Welt-ETF (EUNL) läuft bereits als Sparplan. E-322 ist damit umgesetzt, offen nur die Anzeige im System.

**Gemessen, unabhängig nachgerechnet** ([Nachtrag 8](Vorabfestlegung_Geldfluss_Geruest_19_12.md), `g7_wale_monat.py`, `g7_kaufdruck.py`, `g8_abdeckung.py`):
- Wale auf 30 Tage: Börsenabfluss, Großkäufe, Coinbase-Aufschlag bei Bitcoin und Ethereum **nicht belegt** (kleinstes p 0,10; nur sehr große Wirkungen wären sichtbar).
- Der Rekordabfluss vom 10. und 11.12. (393.000 Bitcoin) ist überwiegend ein Börsenumzug wegen des Quantenrisikos, kein Kaufbeweis. Ethereum fließt seit Mitte November auf die Börsen.
- An allen vier Bitcoin-Hochs anders als an allen vier Tiefs: 12 von 72 Reihen (drei bis vier unabhängige; gleichzeitig, kein Vorlauf). Ende November war das Umfeld gemischt.

**Folge:** Wal-Daten sind Auskunft mit Umzugshinweis, kein Auslöser. Fonds-Positionen (CFTC) sind der neue Kandidat. Kein Code im Betrieb geändert.

**Offen beim Nutzer:** Download der fehlenden freien Reihen (Liste §6) → erledigt mit E-330.

---

# E-330 · Freie Indikatorreihen geladen und gemessen, Maßstab für Datenquellen (19.12.2026)

Nutzer 19.12.: *„ja herunterladen - prüfen gegenprüfen und doku, sowie Recherche dort wo notwendig, z.B. welche Indikatoren gibt es, welche benötigen wir und wo erhalten wir diese kostenfrei und rechtlich unproblematisch (unklare Regelungen zählen hier nicht dazu, das ist ein Versäumnis des Anbieters bzw. kannst du diese auslegen).“*

**Entschieden (Nutzer):** Fehlende oder unklare Nutzungsregeln sperren eine Quelle nicht, ich lege sie aus. Ausdrückliche Verbote und technische Sperren gelten weiter.

**Getan (nur Desktop, `data/_ind/`):** 106 Reihen aus rund 20 freien Quellen geladen und auf die Bekanntgabe datiert. Quellenkarte mit Regel und Auslegung: [Indikatorenliste](Indikatorenliste_Geruest_19_12.md) §8. Skripte `g9_laden.py` bis `g13_halter.py`.

**Gemessen** ([Nachtrag 9](Vorabfestlegung_Geldfluss_Geruest_19_12.md)):
- Vorhersage der nächsten 30 Tage (Bitcoin, Nasdaq, Gold): 610 Tests, keiner belegt.
- Positionen der großen Vermögensverwalter in Bitcoin-Terminkontrakten: kein Beleg (p 0,81 und 0,95).
- Bitcoin-Wenden: sieben von 81 Reihen ohne Kurs trennen alle Hochs von allen Tiefs, alle messen Risikobereitschaft (p 0,07, Hinweis).
- Bitcoin-Halter (neu, frei, ab 2010): Es liegen so viele Coins im Verlust wie an früheren Tiefs; der Kurs liegt erst knapp unter den Einstandspreisen. Von sechs geprüften Zeichen lagen nur zwei nach einem Jahr in allen vier Zyklen im Plus, vier kamen 2014 zu früh (−27 bis −45 % nach einem Jahr). Hinweis für Kaufen in Schritten.
- **Unabhängig nachgerechnet:** alle Messungen bestätigt, zehn Muss-Punkte im Text behoben.

**Berichtigt gegenüber E-329:** Langzeithalter, Coins im Verlust und große Adressen sind doch frei. CFTC-Bitcoin beginnt 04/2018.

**Folge:** Kein neuer Auslöser. Stressindex OFR ersetzt den VIX, der Kreditaufschlag der Fed den bisherigen. Kein Code im Betrieb geändert; der tägliche Betrieb mit Alterswarnung gehört in P3.

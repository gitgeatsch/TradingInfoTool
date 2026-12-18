# Voranalyse Scheideweg Fall 4 — warum trägt nichts? Ursachen und Prüfplan (17.11.2026)

> Zurück zum laufenden Plan: [`Gesamtplan.md`](Gesamtplan.md) · Grundlage: [`Vorabfestlegung_Scheideweg_Ende_November_08_11.md`](Vorabfestlegung_Scheideweg_Ende_November_08_11.md)
> §3.2 Fall 4 · E-178 (S8, Fall 5 erledigt) · Nutzer 17.11.: *„ein Grundsatzentscheid erfolgt erst wenn wir alle Optionen geprüft
> haben … auch neue Optionen und Möglichkeiten in die Diskussion bringen“*

**Stand: gerechnet und gegengerechnet am 17.11. (§5); W-Wege einzeln §9–§19 bis 28.11. (E-187–E-198), Katalog W-XVIII §20, REGEL0-Teilentscheid §21, Auftrag Marktlage §22, Prüfzeit §23, YouTube §24, Nutzer: *„ja alle Punkte mit P-U5“*.** Die Ursachenanalyse kommt vor den W-Wegen, weil eine
belegte Ursache den Kreis der sinnvollen Wege ändern kann (Vorabfestlegung §4.2). Ein Teil der Ursachen lässt sich mit den
**vorhandenen Daten** prüfen, ohne LLM-Aufrufe und ohne neue Messung gegen eine registrierte Hypothese.

## 0. Das Ergebnis in sechs Sätzen

1. Gemessen ist: M-S7 nicht trennbar, M-St3 trägt nicht (a p 0,48, b p 0,36), S3 und S8 KEIN BEFUND; davor E-155/E-156, M1, N5,
   H-1 ohne Befund.
2. ⚠️ **S1 ist nach der Lesart von §3.1 „verkehrt“, nicht nur „trägt nicht“:** Statistik +0,209 über P95 (+0,165), p 0,988, und der
   Vergleichsarm **ohne LLM** liegt mit +0,214 gleich. Am 07.11. stand „trägt nicht“, mit dem Vermerk „entgegen der Frage“;
   die Kategorie „verkehrt“ wurde erst am 08.11. festgelegt. Am Fall ändert das nichts (verkehrt gehört zu Fall 4), wohl aber an den Ursachen (U10).
3. Zehn Ursachen kommen in Frage (§1). U8 und U9 sind weitgehend geklärt, U4 und U7 nur mit LLM-Aufrufen oder einem anderen Zeitraum
   prüfbar.
4. **Sechs Prüfungen auf vorhandenen Daten** (§2), zusammen etwa 1,5–2 Tage. Keine davon ist eine neue Messung, alle sind **Auskunft**.
5. Die zwei wichtigsten zuerst: **P-U6** (wie viel Streuung bleibt innerhalb eines Tages, also für eine Auswahl je Einstieg?) und
   **P-U1** (welche Wirkungsgröße ist ausgeschlossen?). Sie entscheiden, ob ein Filter auf REGEL0-Einstiegen grundsätzlich etwas
   bringen *kann*.
6. Erst danach die W-Wege, einzeln.

## 1. Die Ursachen

| # | Ursache (Hypothese) | Was schon belegt ist | Stand |
|---|---|---|---|
| **U1** | **Die Messung ist zu klein.** „Nicht trennbar“ verdeckt eine Wirkung unterhalb der Auflösung | Auflösung: S1 0,2 σ zu 66 %, 0,3 σ zu 90 % · S7 0,2 σ zu 71 % · St3 a sicher erst ab ≈ 1,3 % je Handel, 3a ab ≈ 0,9 % · die G7-Selbsttests liegen nahe am Soll (S1/S3 4,3–5,9 % Fehlalarm, Stufe 3 2,9–4,8 %) | **offen** — nie in eine **ausgeschlossene Größe** übersetzt |
| **U2** | **Die Eingänge tragen zu wenig.** Das LLM kann nur gewichten, was es bekommt | 0c: Zustände \|ρ\| 0,07–0,23 nur für die Marktrichtung · M1 0/9 · E-155/E-156 · Urteil 2 bei S7: das LLM bringt nicht mehr als die Typ-Regel · N5 Ursache 3 | **weitgehend belegt**, für Stufe 3 offen: worauf stützt das finale LLM seine Bedenken? (Erste Zeile der Ablage begründet mit dem „übergeordneten Trend“ — Trendlogik wie in N5) |
| **U3** | **Das Urteil ist fast konstant.** Ein Urteil, das fast immer gleich ausfällt, kann wenig trennen | St3 Bedenken 0/1/2 = 552/1.785/42 (≥ 1 bei 77–79 %) · S8 auffällig 2 % · S3 nur eine Phase · N5: Pessimismus 43–52 % „dagegen“ | **offen** für Stufe 3: ist die Bedenken-Stufe eine **Tagesstimmung** oder je Asset verschieden? |
| U4 | Das Modell ist zu schwach (flash-lite), oder das Urteil **rauscht** (N5 Ursache 4: 5/5 einig nur 34–45 %) | Stufe 3 hat einen Aufruf je Einstieg, keine Wiederholungen | **nur mit LLM-Aufrufen prüfbar** → ein Lösungsweg, keine Ursachenprüfung |
| **U5** | **Falsche Zielgröße.** Der Prompt fragt nach **Risiko** („bedenken 1 = vorsichtiger: die Abwägung ergibt ein erhöhtes Risiko für die Wette“), gemessen wurde der **Mittelwert** nach 24 h | Mit Hebel zählt die Strecke bis zur Liquidation, nicht nur der Schluss | **offen** — der stärkste Kandidat unter den Zielgrößen |
| **U6** | **Die Grundmenge lässt keinen Platz.** Die REGEL0-Einstiege laufen wie der Markt (M0 D3 −0,08 %), der 24-h-Ertrag ist vor allem **Tag** — dann kann eine Auswahl je Einstieg wenig gewinnen | Arm TAG trägt nicht (a −0,033, b +0,003) · Regime 12× wichtiger als die Lage (Memory) | **offen** — nie zerlegt |
| U7 | Zeitraum und Regime | G7: Dez. 2025 – Okt. 2026; M1 lief dagegen auf 2024-01 bis 2026-08 (E-173). Epochen bringen kein gleiches Ergebnis (Memory) | für G7 nur mit einem anderen Zeitraum prüfbar (Stufe 5 / W-VII) |
| U8 | Fehler in Anlage oder Daten | Selbsttests mit gepflanzter Wirkung gefunden · alle Messungen auf zweitem Weg gegengerechnet · Vorgriff 0 · Eingaben unverändert 0. ⚠️ Das prüft Anlage und Rechnung, **nicht** ob die Zielgröße die richtige Frage stellt (→ U5) | **weitgehend geklärt** |
| U9 | Das LLM kennt die Wette nicht | Der Prompt des finalen LLM nennt sie wörtlich („Gegenbewegung nach einem Rückgang … genau 24 Stunden“, `agent/finales_llm.py`) | **geklärt** für Stufe 3; ob es sie **übersetzt**, zeigt P-U2 |
| **U10** | **Das Vorzeichen.** Bei einer Wette auf die Gegenbewegung kündigen Warnzeichen eher die Erholung an — „auffällig“ und „Bedenken“ zeigen dann in die **falsche Richtung** | S1 verkehrt, **auch ohne LLM** (+0,214) · N5 verkehrt (dagegen −2,60/−3,95 Pp) · St3 a: mit Bedenken um Haaresbreite besser (+0,010, im Band) · N5 Ursache 3: Richtung wechselt mit dem Regime | **offen** — nie zusammengestellt |

## 2. Prüfplan — nur vorhandene Daten, keine LLM-Aufrufe

| Prüfung | Frage | Wie | Daten | Aufwand | Was ein Ergebnis für die W-Wege bedeutet |
|---|---|---|---|---|---|
| **P-U6** | Wie viel Streuung des 24-h-Ertrags bleibt **innerhalb eines Tages**, also für eine Auswahl je Einstieg? | Zuerst die Arme TAG und EINSTIEG aus B5 wiederverwenden. Dann Zerlegung `ertrag_s` (und roh) in Tagesmittel und Abweichung, Menge b, **mit Korrektur für kleine Gruppen** (2–11 Einstiege je Tag, ICC); ausgewiesen wird auch die **absolute** Streuung innerhalb des Tages. Zweiter Weg: gemischtes Modell bzw. von Hand | `stufe3_zielgroesse_b.csv` | 2–3 h | Ist die Streuung innerhalb des Tages klein → eine Auswahl je Einstieg kann wenig gewinnen; Wege auf **Tagesebene** oder mit anderem Ziel gewinnen Gewicht |
| **P-U1** | Welche Wirkung ist **ausgeschlossen**? | Je Messung die Grenze aus der **Auflösungskurve mit gepflanzter Wirkung** (Selbsttests), nicht aus „Statistik + Band“. St3 in **% je Handel**, S1 (Breite `tief_s`) und S7 in σ. Die Relevanzschwelle wird **vorab** begründet, und zwar **gegen die Drift** (M0-Regel), nicht gegen das Rohmittel D1 | Selbsttests und Messausgaben `g7_*`, Zielgröße | 3 h | Grenze **über** der Relevanzschwelle → „zu klein gemessen“ ist eine echte Ursache, mehr Daten wären ein Lösungsweg. Grenze **darunter** → eine relevante Wirkung ist ausgeschlossen, mehr Daten lohnen nicht |
| **P-U3** | Ist die Bedenken-Stufe eine Tagesstimmung? | Anteil der Streuung der Bedenken, die der Tag erklärt (gleiche Korrektur wie P-U6); Tage mit gemischten Urteilen zählen | `finales_llm.db` (mode=ro) | 1–2 h | Tagesstimmung → das LLM urteilt über den **Markt**, nicht über das Asset (vgl. Fall 1-Tag) |
| **P-U2** | Worauf stützt das LLM seine Bedenken? | Gezählt: welche Kennungen (`gruende[].beleg`: Kurs-Lage, REGEL0-Lage, S1–S8, Meldungen) je Bedenken-Stufe genannt werden; Stichprobe der Begründungen lesen (Trendlogik?) | `finales_llm.db` | 2–3 h | Stützt es sich auf Eingänge, die nachweislich nicht tragen → Ursache Information, nicht Urteil; Lösung nur über **neue** Information (W-II) oder eine andere Rolle |
| **P-U5** | Sagen Bedenken das **Risiko**? | **Hauptgröße vorab festgelegt:** `b24` (−5 % vor +5 % binnen 24 h, wie in der REGEL0-Messung), Bedenken ≥ 1 gegen nein, Kreisbahn wie B5, einseitig oben, Menge a und b. Die Festlegung wird **vor dem Blick** im Arbeitsstand eingetragen | `stufe3_zielgroesse_b.csv` (enthält `b24`), `finales_llm.db` | 2 h | Trägt das als Hinweis **und** ist die Bedenken-Stufe keine Tagesstimmung (P-U3) → mögliche Rolle im **Schutz je Asset**; braucht eigene Vorab-Messung (R-R11) und zweiten Weg. Ist sie eine Tagesstimmung, wäre die Schutzrolle ein **Deckel aus dem Markt** (E-170 F-B) und ausgeschlossen |
| **P-U10** | Zeigen die Urteile durchgehend in die Gegenrichtung? | **Nur zusammengestellt**, kein neuer Blick gegen den Kurs: Vorzeichen und Lage im Band aller vorhandenen Messungen (S1 mit/ohne LLM, S7, St3 a/b, N5, N4, M1) | vorhandene Ausgaben | 1–2 h | Durchgehend verkehrt → die **Umkehrung** wäre ein Kandidat für eine **eigene** Vorab-Messung (neuer Weg, nicht beiläufig); vereinzelt → Zufall/Regime |

**Regeln für diese Prüfungen (vorab):**
- Alles ist **Auskunft** und wird nie hochgestuft. Ein Treffer ist höchstens ein Hinweis für eine **eigene** Vorab-Messung (R-R11).
- **P-U5 ist der einzige neue Blick gegen den Kurs** mit denselben Urteilen. `b24` hängt eng mit `ertrag_s` zusammen, ist also
  keine unabhängige Zweitprüfung von B5. Das steht beim Ergebnis dabei.
- Jede Prüfung bekommt einen **zweiten Weg** (andere Rechnung, gleiche Zahl) und die Doku im Arbeitsstand.
- Nur lesend: `finales_llm.db`, Zielgrößen mit `mode=ro`; Ausgaben nur nach `Rechenkern_02_10/`.
- Keine Änderung an Prompts, Eingaben, Messung B5, `g7_stufe3_anlage.py`; `--messung` wird nicht ausgeführt.

## 3. Was danach kommt

1. Ergebnisse der Prüfungen, je Ursache: belegt / nicht belegt / nicht prüfbar.
2. **Lösungssuche je belegter Ursache** — daraus können neue Wege entstehen (W-VIII ff.).
3. Die W-Wege einzeln, laufend zur Abstimmung (W-I bis W-VII und die neuen), jeweils mit dem, was die Ursachen dazu sagen.
4. Der Grundsatzentscheid erst, wenn alle Wege geprüft sind.

## 4. Gegenprüfung (17.11.2026, unabhängig, nur lesend)

Ein Prüfer ohne Beteiligung am Entwurf hat jede Faktenangabe gegen die Quellen geprüft. Die Muss-Punkte habe ich an der Quelle
nachgeprüft (`g7_stufe2_s1s3.txt` Z. 5, Stufe 1 §4.3, `agent/finales_llm.py` Z. 275–277, `g7_regel0_betrieb.py` Z. 204–205) und
bestätigt. Eingearbeitet:

| Punkt | Befund | geändert |
|---|---|---|
| Muss 1 | „Selbsttest 08.09.: 1 % statt 5 %“ falsch: 08.09. war 0/50; 1/100 stammt vom 20.09. aus der messnorm-Anlage. Die G7-Selbsttests liegen nahe am Soll | U1 |
| Muss 2 | S1 ist nach §3.1 „verkehrt“ (p 0,988 über P95), auch der Vergleichsarm | §0 Satz 2, U10 |
| Soll | fehlende Ursachen Vorzeichen und Urteilsrauschen · U5 stärker (Prompt fragt nach Risiko) · P-U5 ohne festgelegte Hauptgröße, `b24` vorhanden, Bezug zu F-B fehlte · P-U1 Relevanz gegen die Drift, Grenze aus der Auflösungskurve, S1/S7 nicht in % · P-U6 Korrektur kleiner Gruppen, absolute Streuung, B5-Arme zuerst · U7 M1 auf 2024–2026 · Aufwand zu knapp · U8 nur „weitgehend“ | alle eingearbeitet (U10 und P-U10 neu, U4 erweitert) |
| bestätigt | M-St3-Zahlen, S8/S3, M1, M0 D3, 0c, N5, Auflösungen, Zeitraum, Vorgriff 0, Dateien und Spalten (`urteil` 2.379 Zeilen, `felder` mit `gruende[].beleg`; Zielgröße 2.435 Zeilen mit `b24`) | – |

## 5. Ergebnis — 17.11.2026 (`Rechenkern_02_10/scheideweg_fall4_ursachen.py` → `.txt`, Werkzeug `9e78889de3587541`)

Festlegung vor dem Rechnen im Arbeitsstand (Stand 17.11. abends). **Zuerst reproduziert (R-R11):** B5 a +0,0102 p 0,483 · b −0,0333
p 0,359 — gleich `g7_stufe3_messung.txt`. **Gegengerechnet** auf zweitem Weg (nur Standardbibliothek, ohne Modul, ohne numpy/pandas, ohne
Kenntnis dieses Werkzeugs): alle Zahlen gleich, siehe §5.2.

### 5.1 Je Ursache

| # | Ergebnis | Urteil |
|---|---|---|
| **P-U6** Tag gegen Einstieg | Menge b: Streuung `ertrag_s` 1,10 σ, davon **zwischen Tagen 0,58 σ, innerhalb des Tages 0,93 σ** — Tagesanteil 28 % (roh `ertrag24`: 16 %, innerhalb 6,5 %). Menge a: Tagesanteil 43 % (roh 36 %). Median 6 Einstiege je Tag, 313 von 321 Tagen mit ≥ 2 | **U6 nicht belegt.** Innerhalb eines Tages bleibt viel Streuung — eine Auswahl je Einstieg hätte Platz. Die perfekte Auswahl je Tag (Orakel) trennt **−1,30 σ** (b) bzw. **−1,10 σ** (a) |
| **P-U1** ausgeschlossen | Gefunden mit ≥ 80 %: b ab **0,2 σ ≈ 0,94 %** je Handel (G-Handel 98 %, G-Tag 79 %) = **15 % der Orakel-Trennung**; a ab **0,3 σ ≈ 1,27 %** (91 % / 72 %) = 27 %. **Nicht** ausgeschlossen: 0,1 σ ≈ 0,47 % (b 60 % / 34 %). S1/S7: ab 0,3 σ (90 % / 93 %) | **U1 teilweise belegt.** Eine Wirkung in der Größe des ganzen REGEL0-Bands gegen die Drift (D3 [−0,53; +0,37] %) bliebe unentdeckt. Größere Wirkungen (≥ 0,9 % je Handel auf b) sind ausgeschlossen |
| **P-U3** Tagesstimmung | Tag erklärt **32 %** der Streuung der Bedenken (b; Nullwelt aus 200 Mischungen: Mittel 0,4 %, P95 1,7 %), a 29 % (Null P95 4,8 %). Tage mit ≥ 2 Einstiegen: 44 % (b) einheitlich, 56 % gemischt. Bedenken 0/1/2 = 552/1.785/42 | **U3 belegt, teilweise.** Die Bedenken sind zu einem guten Teil eine **Tagesstimmung** und fast konstant (77 % ≥ 1); der Rest ist je Asset verschieden |
| **P-U2** Gründe | Je 100 Urteile: Stufe 1 stützt sich auf **S1 76**, S2 31, S7 28, S3 20, S4 15, S8 14 — **Kurs-Lage 2, REGEL0-Lage 1, Meldungen 4**. Stufe 0 auf **Hebel-Abstand 74** und S3 73. Stufe 2 (42) auf **Meldungen 81** (z. B. Delisting). Trendwörter selten (2–3 je 100), anders als in N5 | **U2 belegt.** Das finale LLM begründet Bedenken überwiegend mit **Marktsichten**, am meisten mit **S1 — der Sicht, die selbst verkehrt liegt**. Asset-Information nutzt es kaum, außer bei harten Meldungen (Stufe 2) |
| **P-U5** Risiko `b24` | b: 0,219 / 0,219, Stat +0,0003, Band −0,043/+0,046, p oben 0,484. a: 0,131 / 0,161, Stat −0,031, p oben 0,783 | **U5 nicht belegt.** Bedenken sagen das Risiko „−5 % vor +5 %“ nicht voraus; auf a liefen die mit Bedenken sogar seltener in −5 % |
| **P-U10** Vorzeichen | verkehrt: S1 (mit und ohne LLM), N5. Richtige Seite im Band: S7, S8, St3 b, M1 B. Falsche Seite im Band: S7w, St3 a | **U10 nicht durchgehend.** Keine systematische Umkehr; S1 verkehrt hängt an den **Zuständen**, nicht am LLM (Vergleichsarm +0,214) |
| U4, U7 | nicht geprüft (LLM-Aufrufe bzw. anderer Zeitraum nötig) | offen |
| U8, U9 | – | weitgehend geklärt / geklärt |

**Das Bild in drei Sätzen:**
1. Für eine Auswahl unter den REGEL0-Einstiegen ist **Platz** da (innerhalb des Tages 0,93 σ), und die Messung hätte jede Wirkung ab
   15 % (b) bzw. 27 % (a) der perfekten Auswahl gefunden.
2. Das finale LLM nutzt diesen Platz kaum: Es urteilt zu einem Drittel über den **Tag** und begründet mit **Marktsichten** (vor allem
   S1), die selbst nicht tragen; Asset-Information zieht es nur bei harten Meldungen heran.
3. Der Engpass liegt damit bei der **Information über das Asset zum Einstieg** und bei der **Rolle** (was das LLM bekommt und
   beurteilen soll), nicht an Anlage, Daten, Wette oder Zielgröße. Kleine Wirkungen um 0,5 % je Handel bleiben offen (U1).

⚠️ Das sind **Auskünfte**: P-U2 zählt, was das LLM **sagt**, nicht was es **kausal** treibt; P-U5 war ein neuer Blick gegen den Kurs.
Kein Ergebnis wird hochgestuft. Was daraus für die Wege folgt, gehört in die W-Vorlagen (§3), nicht hierher.

### 5.2 Gegenrechnung (zweiter Weg)

| Größe | Werkzeug | zweiter Weg |
|---|---|---|
| n / Tage / Anteil a, b | 903/204/0,787 · 2.379/321/0,768 | gleich |
| ICC `ertrag_s` a / b | 43,4 % / 28,2 % | 0,4341 / 0,2817 |
| ICC `ertrag24` a / b | 35,7 % / 15,6 % | 0,3566 / 0,1558 |
| ICC u a / b | 28,8 % / 31,6 % | 0,2884 / 0,3163 |
| innerhalb `ertrag_s` a / b | 0,849 / 0,933 σ | 0,8491 / 0,9329 |
| Orakel je Tag `ertrag_s` a / b | −1,097 / −1,303 σ | −1,0970 / −1,3025 |
| Orakel roh a / b | −4,93 / −7,66 % (sortiert nach `ertrag24`) | −4,8 / −7,1 % (sortiert nach `ertrag_s`) — **Definitionsunterschied**, kein Fehler: der zweite Weg wählt nach der normierten Größe |
| P-U5 a / b | Stat −0,0307 / +0,0003 · P95 +0,0612 / +0,0456 · p oben 0,783 / 0,484 | gleich auf 4 Stellen, gleiche Zahl Verschiebungen (203 / 320) |
| P-U2 Belege je Stufe | Tabelle §5.1 | alle 11 Zeilen gleich (auch die leere Kennung 0,1) |

## 6. Lösungssuche je belegter Ursache — 19.11.2026 (Vorlage, nichts gemessen, nichts entschieden)

| belegte Ursache | was daraus als Lösung folgt |
|---|---|
| **U2** das finale LLM begründet mit Marktsichten (S1 76 je 100), kaum mit Asset-Information | Marktsichten **aus** der Eingabe; nur Information über **dieses** Asset |
| **U3** ein Drittel der Bedenken ist Tagesstimmung | Rolle so stellen, dass der Tag **nicht** urteilen kann: **Vergleich der Einstiege desselben Tages** |
| **U6 nicht belegt** — innerhalb des Tages 0,93 σ, perfekte Auswahl −1,30 σ (b) | Platz ist da; die Frage *„welcher der heutigen Einstiege ist besser“* ist drift-frei (Tagesklammer) und mit Regel 3 vereinbar (Querschnitt) |
| **U1 teilweise** — gefunden ab 0,2 σ ≈ 0,94 % je Handel (b) | eine Auswahl-Messung auf b hätte dieselbe Auflösung; Wirkungen um 0,5 % bleiben auch dort offen |
| U4 (Rauschen, Modell) offen | als Variante: mehrere Stimmen je Einstieg, Modell vor dem Prüfzeitraum (Kontamination) |

**Daraus neu: W-VIII Auswahl je Tag mit Asset-Information.** Unter den REGEL0-Einstiegen eines Tages wird gereiht, nur nach
Information über das Asset (keine S1–S8, kein Markt). Zwei Formen: **a)** LLM reiht die Einstiege des Tages gegeneinander;
**b)** deterministisch aus registrierten Asset-Beiträgen (welche schon auf REGEL0-Einstiegen gemessen sind, klärt die Voranalyse;
M1 prüfte Markt-Tageszustände und Börsenereignisse, 0/9). Offen und vor jeder Messung zu klären: **welche Asset-Information im
Rückspiel überhaupt vorliegt** (E-175 hat Block 2 auf Kurs-Lage, REGEL0-Lage, Hebel-Abstand gekürzt), Kontingent und Modell
(nur vor dem Prüfzeitraum: gpt-oss-120b, ministral-8b), Laufzeit.

## 7. Neuer Weg W-XI — Trendzustand als Drift-Information (vorgemerkt 21.11.2026, E-183; nichts gemessen)

Quelle: Voranalyse Endvermögen-Hinweis, [`Vorabfestlegung_Trendfilter_je_Asset_19_11.md`](Vorabfestlegung_Trendfilter_je_Asset_19_11.md)
§18. Nutzer 21.11.: *„Als W-Weg vormerken“*.

| | |
|---|---|
| **Die Frage** | Trägt der Trendzustand eines Assets (50-Tage-Linie, 28-Tage-Ertrag, BTC-Zustand) Information über seine **Drift** — so, dass man den **Anteil senken kann, ohne die Drift zu verlieren**? Strang 2 (Spot-Führung); ob daraus etwas für REGEL0/Hebel folgt (Richtung), ist **nur eine Frage**, nicht belegt |
| **Was dafür spricht (Hinweis, kein Befund)** | Rang des Endvermögens gegen zufällige Draußen-Zeiten gleicher Länge: BTC 0,999, ETH 0,98–1,00, Q4 F3 p ≈ 0,02 (B3 p ≈ 0,10). **Geeicht**: ohne Trend nahezu gleichverteilt (1.000 Welten, mit und ohne Drift, ≥ 0,99 in ≤ 1,1 %). Der Vorsprung liegt im **Mittelwert-Teil** (draußen steigt der Kurs im Saldo nicht), nicht in der Schwankung; trägt 1–5 Tage Verspätung |
| **Was dagegen spricht** | Zielgröße **nachträglich** gewählt, Daten **gesehen**, mehrere Blickwinkel. **BTC ab 2023 nicht mehr sichtbar** (0,94 / 0,73 des Haltens; Messfokus ab 2023/2024). BTC zu 57–58 % aus drei Jahren (2011, 2013, 2021). Die **Tiefe** senkt der Filter nicht besser als der Zufall (§17) |
| **Abgrenzung W-X (M-C, trägt nicht, 18.11.)** | M-C fragte gepoolt über 498 Assets, ob die 14-T-Richtung die nächsten 7 T **ohne Asset-Mittel** vorhersagt (E-182) — die Drift war dort mit Absicht herausgenommen. W-XI fragt nach genau dieser Drift **im eigenen Zeitverlauf** je Asset. M-C widerlegt W-XI nicht; die Voranalyse Charttechnik §9.9 (Berichtigung 19.11.) hielt fest: *die absolute Zeitreihen-Frage ist damit nicht beantwortet*. Der Einwand Huang u. a. (Drift × Volatilitätsphasen erzeugt scheinbare Trendfolge) ist für den Rang hier geprüft: in der Driftwelt mit echten Beträgen bleibt der Rang gleichverteilt |
| **Vor jeder Messung zu klären** | 1. **Unabhängiger Prüfweg** — in Krypto fehlt er sauber: ungesehen sind nur SOL und Q4 F2/B2 je Wert (wenig Daten; die Positivkontrolle der Tiefe fiel dort), Q5 ist über die Q6-Auskunft teilweise gesehen; Vorwärtsdaten am NB brauchen Jahre; andere Anlageklassen wären Strang 3. 2. **Zielgröße vorab**: Rang des Endvermögens bzw. Mittelwert-Teil gegen Verschiebungen (Eichung liegt vor, `data/_trendfilter/ev_eichung_*`). 3. **Vergleich**: gegen zufälligen Zeitpunkt **und** gegen Halten bzw. festen Anteil. 4. **Geltung ab 2023** gesondert. 5. Bezug zur Aufteilung (63–70 % BTC) |
| **Stand** | **vorgemerkt** — wird mit allen anderen Wegen am Scheideweg entschieden (Grundsatzentscheid erst nach allen Optionen) |

## 8. W-VIII — Voranalyse 21.11.2026 (nichts gemessen)

Ausgearbeitet in [`Voranalyse_W8_Auswahl_je_Tag_21_11.md`](Voranalyse_W8_Auswahl_je_Tag_21_11.md): im Rückspiel liegt für jeden Einstieg
nur Kursinformation vor (andere Quellen 9–57 %, Meldungen 12 %); Form b ist mit A2 Teil 2 (zwölf Zahlen innerhalb des Tages, 0
bestätigt), H-1, Wale und Atlas im Kern schon gemessen; Form a hätte kaum Asset-Information. **Korrektur zu §6:** für Dez. 2025 –
Okt. 2026 ist gemini-3.5-flash-lite sauber (Horizont Okt./Nov. 2025) — die Beschränkung auf gpt-oss-120b/ministral-8b war pauschal
übertragen. Entscheidung offen (Vorlage §5).

**E-184 / Ergebnis 22.11.:** Liquidität innerhalb des Tages auf 1.682 Spot-Einstiegen gemessen, genau einmal — **trägt nicht**
(S −0,030 σ, P95 +0,091, p 0,70; Größe 2024 ausgeschlossen). ➤ **W-VIII im Kern beantwortet**, Engpass „Information über das
Asset“ → W-II ([`Vorabfestlegung_W8_Liquiditaet_je_Tag_21_11.md`](Vorabfestlegung_W8_Liquiditaet_je_Tag_21_11.md) §7).

**W-II Voranalyse 22.11.:** CryptoCompare entfällt (nicht mehr frei); zwei freie, nie gemessene Quellen decken Menge b — Preisabstand
anderer Börsen (71 %) und Orderbuch-Schieflage (92 %); Empfehlung beide als feste Familie
([`Voranalyse_W2_Neue_Quelle_22_11.md`](Voranalyse_W2_Neue_Quelle_22_11.md)). **Entschieden E-185:** beide gemeinsam, Holm über zwei — [`Vorabfestlegung_W2_Neue_Quelle_22_11.md`](Vorabfestlegung_W2_Neue_Quelle_22_11.md).

**Ergebnis 23.11.:** beide geladen, Selbsttest bestanden, genau einmal gemessen — **(A) trägt nicht** (S +0,016 σ, p 0,385), **(B) trägt
nicht** (S −0,014 σ, p 0,603); zweiter und dritter Weg gleich. ➤ **W-II beantwortet** (Vorabfestlegung §9.4/§7): Die freie Information
über das Asset ist erschöpft — nach LLM, Charttechnik, Trendfilter, Liquidität jetzt auch Preisabstand und Orderbuch. Zurück an den
Scheideweg; vorgemerkt bleibt W-XI (E-183).

## 9. Die Wege einzeln vorlegen — Nutzervorgabe 24.11.2026 und Reihenfolge

**Nutzer 24.11.:** *„lege die Punkte vor aber wir müssen zu jedem Punkt reden und in Details gehen - W-I bringt etwas aber nur wenn die
Informationen aufbereitet und sinnvoll Bewertet werden, bei den Signalen müssen wir genauer unterscheiden auf Assetebene auch je
strategie und somit kann ich nicht sagen das System wird ohne Signale auskommen“*

| Folge | |
|---|---|
| W-I | nur als **Informations- und Bewertungssystem**: Aufbereitung **und** Bewertung, nicht eine Faktenliste |
| Signale | bleiben Ziel; die Suche wird **feiner geschnitten**: Strategie × Phase (Einstieg, Führung, Ausstieg) × Asset-Klasse |
| W-V | passt nicht zur Vorgabe (kein System ohne Signale) — wird nur noch der Vollständigkeit halber kurz vorgelegt |

**Reihenfolge der Punkte, je einzeln im Gespräch:** P1 W-I (Aufbereitung und Bewertung) · P2 Signal-Landkarte je Strategie, Phase und
Asset-Klasse (was gemessen, was nie gemessen — Zellen vor der Vorlage einzeln am Register geprüft) · P3 W-XI · P4 W-VII · P5 W-VI ·
P6 W-III/W-IV · P7 W-V · danach der Grundsatzentscheid.

**P1, erste Frage (24.11. vorgelegt):** welche Art Bewertung W-I tragen soll — A nur gemessene Befunde (Befund-Karte) · B dazu
Rückblick-Statistik je Lage und Asset gegen Schnitt und Band · C dazu LLM-Aufbereitung (verdichten, ordnen, Änderungen), als
ungeprüft gekennzeichnet.

**Entschieden E-187** (Nutzer 24.11.: *„ok versuchen wir mit C gestuft - A B C“*): C in drei Stufen A → B → C, jede mit eigener
Voranalyse und eigenem Ja; die Bewertung kommt nur aus A und B, das LLM bereitet auf. **P1, zweite Frage (24.11. vorgelegt):** wann
Stufe A gebaut wird — nach P2 (Raster der Karte = Signal-Landkarte) · jetzt im G19-Raster · erst nach P2–P7.
**Entschieden E-188** (Nutzer 24.11.: *„deine empfehlung bitte“*): Stufe A nach P2, im Raster der Signal-Landkarte; ans NB erst mit Stufe B.

## 10. P2 — Signal-Landkarte: Strategie × Phase × Asset-Klasse (24.11.2026)

**Weg:** eigener Entwurf aus Bilanz (Teil B), E-n, Register und G18 §1.4/§5 · **Gegenprüfung:** zweite Instanz füllt dasselbe Raster
ohne meine Urteile aus denselben Quellen; drei Abweichungen an der Quelle nachgeprüft und übernommen (Hebel-Ziel 2.690; Hebel auf
BTC/ETH/SOL getrennt gemessen E-145/E-146/2.701/E-151; B1 je Klasse Spot §47-Tabelle Z. 3802).

⚠️ **Begriffsfalle:** „Kern“ heißt beim Hebel der **Regelkern** (rsi-Ersteintritt, E-36), gemessen über die Messbasis (116–127 Werte,
überwiegend Altcoins) — **„gepoolt“ heißt beim Hebel praktisch „Altcoins“**. „Kern“ beim Spot sind BTC/ETH/SOL (E-148).

Kürzel: **T** trägt · **TN** trägt nicht · **NE** nicht entscheidbar · **F** Fakt · **NIE** nie gemessen

| Strategie · Phase | BTC/ETH/SOL | Altcoins H/M/S getrennt | gepoolt (beim Hebel ≈ Altcoins) |
|---|---|---|---|
| Hebel Long · Einstieg | NE: BTC ~30 Signale/Jahr (2.701); 24 h KEIN BEFUND (E-145) | **NIE** — messbar: Top 30 hat 1.466 Einstiege / 434 Tage 2024–26, MDE 24 h 0,60 Pp (L1/L2-Voranalyse §4; zu wenige nur „Top 30 & oberes Fünftel“, 116) · *berichtigt 24.11.* | TN: REGEL0 nicht robust (E-136/E-139), M1 0/9 (E-173), G7 St. 3 (E-174), Tor 1 (E-181), W-VIII (E-184), W-II (§9.4 Vorabf.) |
| Hebel Long · Führung | TN: länger halten (E-146); NE: Regime-Hebel (E-151) | **NIE** | T Schutz: ATR-Stufe (2.681) · TN: nachgezogener Stop 0/4 (2.702), Haltedauer (E-165), Größe nach ATR (E-158) · F: > 24 h kostet 0,3–0,4 %/T, 2024 umgekehrt (E-123, §23.68) |
| Hebel Long · Ausstieg | **NIE** eigens | **NIE** | TN **einzeln**: Ziel +3/+5 % schlechter als ohne (2.690), fester Stop −5/−8 % ≈ 0 (§23.68) · **Ziel UND Stop gepaart (TP/SL): NIE** (G18 M5, Hebel-Phase 5) |
| Hebel Short · Einstieg | **NIE** | **NIE** | TN, aber **echte Richtung** 4/4 über Nullwelt und Spiegel (2.696) |
| Hebel Short · Führung / Ausstieg | **NIE** | **NIE** | **NIE** |
| Spot Kern · Einstieg | TN: Kaufzeitpunkte (E-59–E-64, E-132) · **Grundlage:** regelmäßig 70/20/10 (E-68/69, E-148) | – | – |
| Spot Kern · Führung | TN/NE: Trendallokation (E-126), Trendfilter BTC/ETH nicht trennbar, SOL NE ([Vorabf. Trendfilter](Vorabfestlegung_Trendfilter_je_Asset_19_11.md), E-183) · Aufteilung BTC:Alts nur Beschreibung | – | – |
| Spot Kern · Ausstieg | TN: Teilverkauf D2 (Spot §12.9) · F: K1 als Hinweis (E-69) | – | – |
| Spot Alt · Einstieg | – | TN/NE: U1/U2/O31 (E-85, E-102), Auswahl (E-154) · T nur **Ordnung** des Fortbestands (E3 +13,9 Pp, E-71–E-74), findet Ausbrüche nicht | TN: REGEL0 als Kaufzeitpunkt (E-132) |
| Spot Alt · Führung | – | **T: B4 Abbau** unteres Fünftel (E-101, E-107) · TN/NE: Trendfilter (Q4/Q5) | TN: Inventur (E-105/106) · F: Season-Ampel (E-124) |
| Spot Alt · Ausstieg | – | **T: B1 Mitnahme ×3** (E-91, E-100): H +8,7 · M −3,2 · S +7,8 Pp | – |
| Ereignis · Einstieg | NE: Termin ≤ 1 T, Arm vorgemerkt (E-178) | TN: Futures-Start; Upbit-Listing **schadet** (Spot §38) | TN: S7 (G7 St. 2), Ankündigungen an REGEL0-Einstiegen (M1 Teil B) |
| Ereignis · Führung / Ausstieg | **NIE** | F/an: B3 Upbit-Listing → verkaufen (E-103) | Delisting/Monitoring nur Fakt; eigene Regel **NIE** |

**Was die Karte zeigt:**
1. **Getragen** wird nur in Führung und Ausstieg — beim Spot-Altcoin (B1, B4) und als Schutz beim Hebel (ATR). **Kein Einstieg** trägt, in keiner Zelle.
2. **Nie gemessen** sind: (L1) Hebel-Ausstieg mit **Ziel und Stop gepaart** (TP/SL bei Bitpanda) · (L2) **Short** über den Einstieg
   hinaus und je Klasse · (L3) Hebel je Altcoin-Klasse H/M/S · (L4) Ereignis-Regeln mit **eigener** Führung/Ausstieg (außer B3).
3. **Grenzen:** je Asset 2–3 Einstiege (Median) → keine Messung je Einzelasset, nur je Klasse; Regel 3: beim Hebel kein Asset-Rang —
   eine **Klasse** ist ein Geltungsbereich, kein Rang. Ein Ausstieg kann aus einem Einstieg ohne Vorsprung keinen machen; er kann
   Verteilung und Risiko ändern (Ziel allein und Stop allein trugen nicht).

**P2, erste Frage (24.11. vorgelegt):** L1 Hebel-Ausstieg TP/SL gepaart — als W-Weg vormerken (W-XII) · sofort Voranalyse · nicht aufnehmen.

**Entschieden E-189 (24.11.):** L1 als **W-XII** vorgemerkt; **L2 Short zurückgestellt** (Nutzer). Neu vom Nutzer: *„die echte Lücke ist SPOT über einen Zyklus … wobei Zyklus mit vorsicht zu geniesen ist“* → §11 (L5).

## 11. L5 — Spot über einen ganzen Zyklus (24.11.2026, nichts entschieden)

**Weg:** eigene Durchsicht (Spot-Voranalyse §8, §10.8, §12, §15, §31, §39.6, §43, §52.2, §60; E-69, E-107, E-126, E-132; Befund 2.599) · **Gegenprüfung:** zweite Instanz, eigene Lesart derselben Quellen, 7 Behauptungen → 4 bestätigt, 1 teilweise widerlegt (B4, s. u.), an der Quelle nachgesehen und übernommen.

**Über Zyklen gemessen — getragen hat davon nichts als Regel:**

| Was | Zeitraum | Ergebnis | Quelle |
|---|---|---|---|
| Kern: Kauf nach Klima (Zone, Wende, gewichten) | 2017–2026, Böden 2018/2020/2021/2022 + 2026 vorläufig | beschreibt die Lage (Zone 3 von 4), **keine Kaufregel schlägt regelmäßiges Kaufen** (F2 3/7, F3 3/8, Nullwelt Start 2017 Rang 0,000) | Spot §8.7/8.9/8.11 |
| Kern: Teilverkauf beim Kippen (K1/K2) | Starts 2015–2024 | nicht belegt; K1 bis 1,16, hängt an **einem** Ereignis (2021); im ETF-Markt nie ausgelöst | §12.9, E-69 (Hinweis) |
| Kern: Trendallokation BTC ↔ EURCV | 2011–2026 | Teil A nicht entscheidbar, Teil B nicht trennbar | §60, E-126 |
| Kern: Verhältnis 70/20/10 · Aufteilung BTC:Alts | Starts 10.2020–2024 | Median 1,00 × BTC · kleinstes tragbares 63–70 % BTC | §12.6 · Vorabf. Aufteilung 19.11. |
| Trendfilter je Asset | BTC ab 2010, ETH ab 2016, Alt-Kohorte ab 2019-09 | nirgends nachgewiesen (Endvermögen-Hinweis = W-XI) | Vorabf. Trendfilter, E-183 |
| Alt: Grundrate je Epoche | E1 2019–20 · E2 2021–23 · E3 ab 2024 | typischer Altcoin verliert in **jeder** Epoche; Korb nur E1 positiv (wenige ×50–×500) | §10.8 |
| Alt: Boden + Zyklus-Halten X6 (bis 1.095 T) | E2, E3 | keine der 9 trägt; **E3 offen 53–82 %**, X6 kann dort noch nicht urteilen | §15.10 |
| **B4** Abbau unteres Fünftel | Stichtage **2019-01 bis 2025-09** | **trägt regime-unabhängig** (Z1 log: E2 −20,5, E3 −29,7, BTC über/unter 200 T, 90 T steigt); Dollar-Form §43 in E2 nur Rang 0,225 | §52.2, E-107 |

**Die Grenze ist prinzipiell (2.599, E-132 §6):** die effektive Stichprobe ist die Zahl der Zyklen/Regimewechsel (BTC 3–4, Altcoins mit Daten ab 2019 etwa 1,5), nicht die der Tage; der Zyklus darf **nie Auslöser** sein (Regel 1), nur Fakt. ⇒ „Zyklus mit Vorsicht“ ist gemessen richtig. **Aber:** ob eine Regel **über alle Phasen** trägt, braucht keine Phasenerkennung — das ist eine Robustheitsfrage und messbar.

**Wirklich nie gemessen:**
1. **B1 Mitnahme ×3 auf 2019–2022** (Altcoin-Saison 2021, Bär 2022). Geplant als Auskunft (§31.3), im Code ausgeschlossen (`fb_messung.py` Z. 119 `t >= 2023-01-01`, `fb_uebertrag.py` ab 2024). Datenbasis reicht ab 2019. Die Frage: schadet die Mitnahme in einer Saison, weil der Kurs nach ×3 weiterläuft? ⭐ **Diese Jahre sind für B1 ungesehen — ein echter Test, keine Beschreibung.**
2. **Das Spot-Gesamtsystem als EIN Bestand über einen Zyklus** (70/20/10 + Altcoin-Anteil + B1 + B4 + Klima-Hinweise) gegen 100 % BTC und gegen Kern allein. Nirgends gefunden.
3. **B1 mit Stufe je Phase** (§31.8: nur vorwärts) · **K1 im ETF-Markt** (nie ausgelöst) · **Alt-Zyklus E3** (nicht abgeschlossen) — alle drei nur **vorwärts** prüfbar, nicht jetzt.

**L5, Frage (24.11. vorgelegt):** als W-XIII „Zyklusprobe Spot“ (Punkte 1 und 2) vormerken · sofort Voranalyse · nicht aufnehmen.

**Entschieden E-190 (24.11.):** L5 als **W-XIII „Zyklusprobe Spot“** vorgemerkt (Punkte 1 und 2).

## 12. L3 — Hebel je Altcoin-Klasse H/M/S (24.11.2026, nichts entschieden)

**Berichtigung zur Landkarte §10:** dort stand „Top 30 zu wenige Einstiege (E-145)“. An der Quelle (L1/L2-Voranalyse §4) gilt das nur
für **„Top 30 & oberes Fünftel“** (116 Einstiege, MDE 24 h 2,44 Pp). **Top 30 allein: 1.466 Einstiege an 434 Tagen 2024–26, MDE 24 h
0,60 Pp** — so fein wie alle 10.732 Einstiege (0,49) und wie der Kern BTC/ETH/SOL (0,62). ⇒ L3 ist **messbar**, mindestens für H.

**Was schon nahe dran gemessen ist:**
- gepoolt (≈ M/S, weil die Messbasis überwiegend Altcoins sind): REGEL0 nicht robust (E-136/E-139: das Plus kam aus der Reife-Regel),
  rund ein Dutzend weitere Wege TN.
- A1-Rang **innerhalb** Top 30 (L1-c, E-151): mit zeitrichtigem CMC-Rang +1,9 Pp [−1,7; +6,5] → nicht trennbar. Das ist **Auswahl
  in** der Klasse, nicht REGEL0 **je** Klasse.
- Symbolauswahl nach eigener Vorjahresdrift wird kausal **schlechter** (2.598) — eine Klasse nach Marktwert ist aber keine Drift-Auswahl.

**Bedingungen, falls gemessen wird:** Klasse aus **zeitrichtigem** Rang (CMC, E-151 — sonst Vorgriff wie bei ENA); drei Klassen =
dreifaches Testen (vorab Bonferroni oder eine Hypothese); die Einstiege 2024–26 sind gepoolt schon gesehen → je Klasse eher
**Beschreibung**, ein echter Test bräuchte ungesehene Jahre (`data/_hist` ab 2019, E-136 — dort erzeugt REGEL0 2020–22 aber kaum Einstiege).
Regel 3 bleibt gewahrt: die Klasse ist Geltungsbereich, kein Asset-Rang.

**Aussicht ehrlich:** gering — das Regime wiegt zwölfmal mehr als die Lage (2.598), und gepoolt trägt kein Einstieg. Ein Unterschied
zwischen den Klassen ist trotzdem nie gefragt worden, und die Nutzervorgabe vom 24.11. verlangt Signale je Asset-Klasse.

**L3, Frage (24.11. vorgelegt):** als W-XIV vormerken · sofort Voranalyse · zurückstellen wie Short.

**Entschieden E-191 (24.11.):** L3 als **W-XIV** vorgemerkt.

**Stand P2 am 24.11. (Sitzungsende):** L1 = W-XII (E-189) · L2 Short zurückgestellt (E-189) · L5 = W-XIII (E-190) · L3 = W-XIV (E-191) ·
**offen: L4** Ereignis-Regeln mit eigener Führung/Ausstieg (außer B3) — nächste Frage; danach P3 W-XI, P4 W-VII, P5 W-VI, P6 W-III/W-IV,
P7 W-V, dann Grundsatzentscheid über alle W-Wege (vorgemerkt: W-XI E-183, W-XII, W-XIII, W-XIV). Stufe A von W-I wird nach P2 gebaut (E-188).

## 13. L4 — Ereignis-Regeln mit eigener Führung/Ausstieg (24.11.2026 nach Neustart)

**Weg:** eigene Durchsicht (Spot §38, §39.7, §42.2, §47.1, §53/§54; Schritt7 E-1 §2.4xx, §23.53/§23.56; E-83, E-103, E-108–E-112, E-178)
· **Gegenprüfung:** zweite Instanz, 6 Behauptungen → alle bestätigt, zwei Ergänzungen an der Quelle nachgesehen und übernommen
(B3 in Dollar knapp; Delisting-Zählung).

**Was es gibt:**

| Ereignis | gemessen als | Ergebnis | Betrieb |
|---|---|---|---|
| Upbit-KRW-Listing | Kauf +4 h, 7 T (§38.4) → als Halten umgedeutet (§47.1) | gegen BTC −10,0 Pp, **schadet** (0,014) · in Dollar −8,5 %, 25 von 32 fallen, Bootstrap **0,043 = knapp über 0,025** · 2024 +17,4 % (n 4) (§42.2) | **B3** gebaut: ganze Position verkaufen (E-103, Schalter) |
| Futures-Start | Kauf +4 h, 7 T | −6,2 Pp, Bootstrap 0,26 → TN · **30 T −20,1 Pp nur Auskunft** | nur Zusatz in der Abbau-Zeile |
| Token-Delisting / Monitoring | **Einstiegsfilter** an REGEL0 24 h (Schritt7 E-1) | 2 von 4 Mengen; Token-Delisting −0,9 bis −6,1 %, aber nur 17–24 Fälle | nur Fakt (E-83) |
| Makro-Termin CPI/FOMC | Einstieg im 24-h-Fenster (§23.53) | +6,07 Pp, p 0,39, nicht belegt | Fakt (O52); Arm „Termin ≤ 1 T“ vorgemerkt (E-178) |
| Verwässerung | 90-T-**Zustand** im Querschnitt (§53) | −7,4 log-Pp (p 0,0005), Betriebsform −3,8 (p 0,055); Ereignisform nur −2,9 Auskunft | Fakt (E-109/E-110); Regel erst ab 10/2027 (E-108) |
| Nachrichten (S7, M1 B) | Einstieg/Marke | TN / hält Holm nicht | – |

**Nie gemessen — mit freien Daten messbar:**
1. **Delisting-/Monitoring-Ankündigung → gehaltenen Coin verkaufen** (+4 h gegen Halten bis Einstellung oder 30 T): 67 Token-Delistings,
   55 Monitoring seit 06/2023, Kurse eingestellter Coins vorhanden. E-1 maß nur Einstiege.
2. **Futures-Start als Spot-Ausstieg über 30 T auf ungesehenen Jahren 2020–2023** (Katalog bis 11/2019, Tageskurse `data/_hist`): die
   −20,1 Pp sind gesehen, nach R-R11 hilft nur ein neuer Zeitraum.
3. **B3 außerhalb der Stichprobe** (Upbit-Archiv ab 10/2017, Kurse ab 2019): Dollar-Beleg knapp, 2024 umgekehrt.
4. **Hebel: offene Position vor CPI/FOMC schließen oder verkleinern** — gegen das **Risiko** (tiefster Stand, Stop-Treffer), nicht
   gegen E[R]; ~100 Termine 2023–2026 → Auflösung gering. Nahe am vorgemerkten Arm E-178.

**Nicht messbar / erst später:** Freigabe-Termin als Ausstieg (ab 10/2027, E-108) · Futures-Delisting bei offener Hebelposition (≤ 8 Fälle)
· Nachrichten als Ausstieg (Dichte vor/nach 2023 ungleich, LLM-Kontamination) · Freigabepläne (kostenpflichtig).

**Aussicht ehrlich:** Punkt 1 und 3 betreffen **Schutz des Bestands** (selten, ~1 Fall im Jahr je Bestand), nicht Potential; Punkt 2
hat die größte Wirkung (−20 Pp), ist aber nur mit alten Jahren prüfbar; Punkt 4 dient dem Risiko, kaum der Rendite.

**L4, Frage (24.11. vorgelegt):** als W-XV „Ereignis-Ausstieg“ (Punkte 1–4) vormerken · sofort Voranalyse · zurückstellen.

**Entschieden E-192** (Nutzer 24.11.: *„Als W-XV vormerken“*): **W-XV „Ereignis-Ausstieg“** mit den Punkten 1–4 vorgemerkt, im
Grundsatz-Durchgang gewichtet; keine Messung, keine Vorabfestlegung jetzt. B3 läuft unverändert weiter. Damit ist **P2 abgeschlossen**
(L1 W-XII, L2 zurückgestellt, L3 W-XIV, L4 W-XV, L5 W-XIII); nächster Punkt **P3 W-XI**.

## 14. P3 — W-XI Trendzustand als Drift-Information, im Detail (25.11.2026)

**Weg:** eigene Durchsicht (Vorabf. Trendfilter §2, §8, §9, §17, §18; §7 hier; E-126, E-182, E-183; Befund 2.599; Kandidat `schnitt50`;
Spot §60.7) · **Gegenprüfung:** zweite Instanz, 8 Behauptungen → 6 bestätigt, 2 teilweise (Hebel-Bezug, F1), keine widerlegt; beide
an der Quelle nachgesehen und übernommen, dazu drei Ergänzungen (effektive Zahl der Verschiebungen, Positivkontrolle, Q4-Lesart).

**Was W-XI ist:** In Zeiten, in denen die Trendregel (50-T-Linie F2, 4-Wochen-Momentum F3, BTC-Zustand B2/B3) „draußen“ ist, steigt
der Kurs im Saldo nicht; zufällig gelegte Draußen-Zeiten gleicher Länge verpassen dagegen die halbe Drift (Vorabf. Trendfilter §18.2).
Das wäre eine **Bewertung** (über das, was kommt) — belegt ist es nur als **Hinweis**, nicht als Befund.

**Wo es in der Landkarte (§10) sitzt:**

| Zelle | Bezug |
|---|---|
| Spot Kern · Führung (BTC/ETH) | Hauptort: Anteil senken, wenn draußen, ohne die Drift zu verlieren |
| Spot Alt · Führung (große Altcoins) | schwächer (Q4 F3 p ≈ 0,02, B3 p ≈ 0,10; „über Halten heißt hier vor allem: Halten fiel“, §18.5). Daneben trägt B4 — das misst den **Abstand zum Mittel der eigenen Klasse** (Querschnitt, ohne Marktdrift), W-XI die **absolute** Drift; eine Überlappung ist nirgends gemessen |
| Hebel | **nicht belegt, nicht ausgeschlossen** (§7: „nur eine Frage“). Nahe dran: 2.599 marktweit, `btc_trend` H6/H24 H0 nicht widerlegt, aber stärkstes echtes Merkmal (Hinweis); M-C gepoolt ohne Asset-Mittel TN (E-182), widerlegt W-XI aber nicht; `schnitt50` nur als Ersatz für `schnitt` gefallen, Zustand offen |

**Was dafür spricht:** geeicht gegen Welten ohne Trend (BTC/ETH 1.000, Q4 200 Welten; Mittel 0,48–0,50), Rang BTC 0,999, ETH 0,983–0,996;
Vorsprung aus dem Mittelwert-Teil (Rang 0,98–1,00), nicht aus der Schwankung; robust gegen 1–5 Tage Verspätung; gegengeprüft.
F1 (= E-126 R2) zeigt dieselbe Richtung schwächer (Teil B 1,40 × Halten, draußen kumuliert −29 %, nicht trennbar, Spot §60.7).

**Was dagegen spricht:**
1. **Im Messfokus ab 2023 bei BTC nicht sichtbar:** Endvermögen ÷ Halten ab 2023 0,94 / 0,73 (Rang 0,94 / 0,81), ab 2024 1,16 / 0,74
   (Rang 0,86 / 0,44). BTC ist der Hauptteil des Spot-Bestands.
2. ETH bleibt ab 2023/2024 über Halten (1,35–2,72), aber Rang nur 0,74–0,98; bei den großen Altcoins fällt der Rang mit späterem
   Eintritt (ab 2024 0,58 / 0,46).
3. **Effektive Stichprobe klein:** BTC zu 57–58 % aus drei Jahren (2011, 2013, 2021); unabhängige Verschiebungen ≈ 5–10 statt 94
   (Spot §60.7) — das relativiert einen Rang 0,999. Das Endvermögen springt je Tag Verzögerung um Faktor 2–4; nur Rang bzw.
   Mittelwert-Teil taugen als Größe.
4. Zielgröße nachträglich gewählt, Daten gesehen, mehrere Blickwinkel; familienweit bis ~40 % Chance auf einen Scheinbefund (§9 dort).
5. Die **Tiefe** senkt der Filter nicht besser als der Zufall (§17). Der Nutzen wäre „Ertrag wie Halten bei weniger Zeit im Markt“,
   nicht „weniger Absturz als Zufall“. Netto (Fakt, nicht Urteil): BTC F2 2,17 / 1,49, ETH F2 0,80 × Halten.
6. **Eine Positivkontrolle für den Rang des Endvermögens gibt es für keinen Teil** — §18.1 ist nur die Fehlalarm-Eichung.

**Der Kern: ein unabhängiger Prüfweg (Vorbedingung jeder Messung, §7 Punkt 1; E-183 hat die Messung ohne ihn verworfen):**

| Weg | ungesehen? | Größe | Haken |
|---|---|---|---|
| **a) Q5 je Wert** (506 übrige Altcoins, mit eingestellten) | je Wert ja; als Bestand über Q6 teilweise gesehen | groß | neue Assets, **keine neuen Jahre** (gleicher Markt wie BTC/ETH); Positivkontrolle der Tiefe versagte dort (Orakel p 0,089–0,100), eine für das Endvermögen ist erst zu bauen |
| **b) SOL · Q4 F2/B2** | ja | klein (1 Wert; F2/B2 auf denselben Werten wie F3/B3 → stark gekoppelt) | schwach unabhängig |
| **c) vorwärts am NB** | ja, echt | ab heute | Jahre bis zu einer Aussage |
| **d) andere Anlageklassen** | ja | groß | prüft den Mechanismus, nicht Krypto; Strang 3 offen |

⚠️ Die gesperrte Reserve (SOL, Q4 F2/B2, Q5 je Wert) ist **nur einmal** verwendbar.

**Aussicht ehrlich:** Für BTC, den Hauptteil, spricht der Messfokus ab 2023 eher dagegen; für ETH und die Altcoins ist es offen. Ein
Signal (Spot-Führung „Anteil senken“) wäre frühestens nach einem bestandenen unabhängigen Weg begründet — und für den Hebel ist es eine
eigene, nie gestellte Frage.

**P3, Frage (25.11. vorgelegt):** wie W-XI in den Grundsatz-Durchgang geht — 1 mit festgelegtem Prüfweg (a: Q5 je Wert, vorher
Positivkontrolle für das Endvermögen, ab 2023 gesondert) · 2 nur vorwärts am NB (Reserve bleibt unangetastet) · 3 zurückstellen.

**Entschieden E-193** (Nutzer 25.11.: *„1 Prüfweg Q5 festlegen“*): W-XI geht als **messbare Option** in den Grundsatz-Durchgang,
Prüfweg a) Q5 je Wert mit vorheriger Positivkontrolle für das Endvermögen, ab 2023 gesondert; Reserve bleibt dafür gesperrt. Nichts
gemessen. Nächster Punkt **P4 W-VII**.

## 15. P4 — W-VII Stufe 5 (2025 auf gpt-oss) auch für das Nicht-Trennbare, im Detail (25.11.2026)

**Weg:** eigene Durchsicht (Vorabf. Scheideweg Ende November §1.4, §3, §4.1; G7-Messplan §3, §4, G7-4, G7-6, §7.4, §9.3; §1, §5, §6, §8
hier; E-173–E-178, E-185) · **Gegenprüfung:** zweite Instanz, 8 Behauptungen → 6 bestätigt, 2 teilweise (U7 „einziger Weg“ zu stark;
Wissensstand gpt-oss **ungeprüft**), drei Ergänzungen an der Quelle nachgesehen und übernommen (Pooling, L-C2, Aufwand ohne A4).

**Was W-VII ist:** die G7-Messungen, die nicht trennten (S1, S7, Stufe 3), ein zweites Mal auf **2025** mit **Groq gpt-oss-120b** — „um aus
‚nicht trennbar‘ eine Aussage zu machen“ (§4.1). Im Messplan war Stufe 5 dagegen nur der **zweite Weg für das, was trug** (und für H 7/10
bei S2/S4), wegen des Aufwands.

**Landkarte (§10):** Hebel Long · Einstieg · gepoolt (REGEL0 + LLM-Urteil). Nichts für Spot, nichts je Klasse.

**Was dafür spricht:**
- Es ist der vorgesehene Weg zu **U7** (Zeitraum/Regime) für G7 — G7 lief nur Dez. 2025 – Okt. 2026 (M1 dagegen 2024-01 bis 2026-08).
- gpt-oss liegt nach Angabe vor 2025 (06/2024, eher 09/2023) — 2025 wäre kontaminationsfrei, **falls** die Positivkontrolle das bestätigt.
- U4 (Modell zu schwach, flash-lite) würde mitgeprüft.

**Was dagegen spricht:**
1. **Kein Mehr an Blöcken, sondern eine zweite Messung.** Zwei Modelle, zwei Zeiträume werden getrennt ausgewiesen, kein gleiches Ergebnis
   erwartet (Messplan §3; Vorabf. §1.4 „ein Modell, ein Zeitraum“). Die Auflösung von 2026 wird dadurch **nicht** feiner; es entsteht eine
   eigene Messung mit eigener, kleinerer Stichprobe (Stufe 3 nur 3 Einstiege je Tag; Volllauf 4.466 Einstiege ≈ 78 Tage Groq, „nicht machbar“).
2. **Die Ursachen sprechen gegen den Nutzen** (§5.1): das finale LLM begründet mit Marktsichten (S1 76 je 100), ein Drittel ist
   Tagesstimmung (U3), S1 verkehrt **auch ohne LLM**; Engpass ist **Information über das Asset und Rolle**, nicht Stichprobe oder Zeitraum.
   Ein anderes Modell mit denselben Eingaben bekommt dieselbe Information. Und die freie Asset-Information ist erschöpft (§8, W-II).
3. Große Wirkungen sind schon ausgeschlossen: ab ≈ 0,94 % je Handel (b, Handelsarm 98 %); offen bleibt nur ≈ 0,5 %.
4. Mit gpt-oss schon gemessen: **L-C2** auf 497 Tagen trägt nicht (Lift 0,88 [0,19–1,71]).
5. **Wissensstand gpt-oss-120b nicht geprüft** (G7-Messplan §7.4, §9.3; E-178) — Pflicht vor jedem Lauf, und die Probe prüft Kurs-,
   nicht Ereigniswissen.
6. **Aufwand:** ohne A4 (ruht, E-176) grob **37–50 Tage** Groq (Sichten 10–20, Nachrichten 2025 13–16, finales LLM 14); 200.000 Token/Tag.
   Lange Läufe nur nach Vorprüfung mit Abbruchregel (E-174). Prompts und Eingaben bleiben eingefroren.

**Möglichkeiten:**

| | Was | Auswirkung |
|---|---|---|
| **1** | W-VII **entfällt als eigener Weg**; 2025 auf gpt-oss bleibt als **zweiter Weg reserviert** für eine Rolle, die auf 2026 etwas zeigt (Messplan-Absicht) | keine Groq-Wochen jetzt; U4/U7 bleiben offen (als Fakt vermerkt); eine Option weniger im Grundsatz |
| **2** | enge **Modellprobe (U4)**: finales LLM mit gpt-oss auf **denselben** Einstiegen Dez. 2025 – Okt. 2026, gleiche Eingaben, nach Positivkontrolle und Vorprüfung; ≈ 3 je Tag ≈ 960 Aufrufe ≈ 2,5 Wochen Groq | klärt nur, ob ein anderes Modell mit derselben Information anders urteilt; Aussicht gering (U2); gröbere Auflösung als 0,94 % |
| **3** | W-VII **wie in §4.1**: S1, S7, Stufe 3 auf 2025 mit gpt-oss als eigene Messung | ≈ 37–50 Tage Groq, Ergebnis frühestens Januar/Februar; beantwortet U7, Aussicht gering |

**P4, Frage (25.11. vorgelegt):** 1 entfällt, als zweiter Weg reserviert · 2 enge Modellprobe · 3 wie geplant.

**Entschieden E-194** (Nutzer 25.11.: *„der lange LLM prüfeitraum schreckt mich ab“* → *„Ja, Möglichkeit 1 eintragen“*): **W-VII
entfällt als eigener Weg**; 2025 auf gpt-oss bleibt als **zweiter Weg reserviert** für eine künftige Rolle, die auf 2026 etwas zeigt
(eigene Vorabfestlegung, Wissensprobe, Vorprüfung, eigenes Ja). U4/U7 offen vermerkt, nicht widerlegt. Kein Groq-Lauf. Nächster Punkt
**P5 W-VI**.

## 16. P5 — W-VI Regel „nur kostenfrei“ ändern, im Detail (25.11.2026)

**Weg:** eigene Durchsicht (E-155/E-156, E-108, Restquellen 26.10. §2/§3/§5, Schritt7-Betrieb K1–K5 mit Literatur, W-II-Voranalyse
§0/§2, Dashboard-LLM-Inventar, Scheideweg §4.1, `messnorm`) · **Gegenprüfung:** zweite Instanz, alle Zeilen an der Quelle und an der
Binance-Doku → 4 Fehler, 9 Ungenauigkeiten, 6 fehlende Punkte; Kernpunkte nachgelesen und eingearbeitet (u. a. „einziger Rest K4“
falsch, Zelle W-XII/W-XIV falsch, E-108 und Arctic Shift fehlten, Stream meldet die *größte* statt die letzte Liquidation).

**Nutzervorgabe 25.11.:** *„eine Grundregel des Projektes ist ohne konstenpflichtige Daten zu arbeiten“* — die Regel steht. **W-VI
als Regeländerung ist damit keine Option.** Zu klären bleibt nur, was innerhalb der Regel noch offen ist.

**Was W-VI geöffnet hätte** (nur als *„existiert, entfällt (Regel)“*): Freigabekalender (DefiLlama 402, Tokenomist/The Tie/Messari
auf Anfrage), Liquidationshistorie (CoinGlass 29 $/Monat), Börsenbestände, Social X. Erwartung laut Literatur (Schritt7 Betrieb):
**Freigaben mittel** (Keyrock, > 16.000 Ereignisse, 90 % drücken den Kurs, ab ≈ 30 T vorher — Meide-/Verkaufsseite) · Liquidationen
**unklar** (keine Studie misst eine Umkehr außerhalb der Stichprobe) · Aufmerksamkeit **gegenläufig** (Fortsetzung, Gegenwind für REGEL0).

**Was innerhalb der Regel noch offen ist — mehr als bisher geführt:**

| Weg | frei? | rückwirkend? | Stand | Zelle |
|---|---|---|---|---|
| **E-108 Verwässerung** (Mengenänderung) | ✔ | Querschnitt 09/2025–09/2026 | Vorprüfung stark (−7,4 log-Pp/90 T, p 0,0005, 6/6 Monate); **läuft**, volle Messung ab 10/2027 | Spot Meiden/Führung |
| **K4 Liquidationen** (Binance `!forceOrder@arr`) | ✔ ohne Schlüssel (Market-Stream) | ✘ nur vorwärts | **nie gebaut**; meldet je Symbol nur die **größte** Liquidation je 1.000 ms → Kaskaden untererfasst; seit 23.04.2026 Pfad `/market/` Pflicht, Verbindung 24 h; nur Binance-USDT-M | Hebel Long · Einstieg (innerhalb REGEL0, TN-Zelle → Mehrfachtesten, E-155) · Schutz nahe W-XV 4 |
| **Upbit-Warnmerkmale** | ✔ | ✘ nur vorwärts | in W-II genannt, nie gebaut | Ereignis/Ausstieg (wie B3) |
| **K5 Nachrichtenaufkommen** (Free Crypto News) | ✔ | ✘ nur letzte Wochen | nie gebaut, Lizenz offen | Einstieg, als Zahl ohne LLM |
| **Börsenbestände** (CoinMetrics Community) | ✔ | ✘ nicht zeitrichtig (Neuberechnung 04/2026) | nur als Fakt eingebaut; vorwärts nur mit eigenen Stichtags-Abzügen; BTC-nah | Fakt |
| **Reddit über Arctic Shift** | ✔ laut Inventar [S] | ✔ ab 2005 [S] | **nie geprüft**, keine Verfügbarkeitszusage; Widerspruch zum W-II-Inventar („X/Reddit kostenpflichtig oder keine Schnittstelle“) | Einstieg; Literatur gegenläufig |
| **Freigaben über die Git-Historie der offenen DefiLlama-Adapter** | ✔ [U] | nur „ggf.“ [U] | **nie geprüft** | Spot Meiden (K3 frei) |
| Santiment Social | ✔ | ◐ | 30 T Verzug → für den Betrieb unbrauchbar | – |

⚠️ **Folgen für Bisheriges:** W-II (*„keine freie, rückwirkend messbare Quelle mehr“*) gilt nur mit Vorbehalt — Arctic Shift und die
Adapter-Historie sind nie geprüft. Jeder Vorwärtsweg braucht vor dem Bau eine **NB-Probe mit Lückenquote** (Präzedenz: GDELT live
31–38 % statt ≤ 10 %) und liefert nach Messnorm (Block 15 T, ≥ 20 Blöcke) frühestens **≈ 300 Tage** nach Bau eine Aussage, also
nicht vor Herbst 2027 — und nur für **ein** Regime (E-108: kein Urteil vor einem zweiten).

**Möglichkeiten:**

| | Was | Auswirkung |
|---|---|---|
| **1** | W-VI **entfällt**, Regel bleibt; nichts vormerken | E-108 läuft ohnehin; die übrigen freien Wege stehen nur hier im Abschnitt, der Grundsatz sieht sie nicht als Option |
| **2** | W-VI entfällt; die **Vorwärtsprotokolle** (K4, Upbit-Warnmerkmale, K5, Börsenbestände-Stichtag) als **W-XVI** vormerken | nichts wird gebaut; Bau erst nach dem Grundsatz, mit NB-Probe und eigenem Ja; Aussagen frühestens Herbst 2027 |
| **3** | wie 2, dazu die **zwei rückwirkenden Ungeprüften** (Arctic Shift, Adapter-Historie) als **W-XVII Quellenprüfung** vormerken | wie 2; dazu ein Weg mit Aussicht **vor** 2027 — erst Verfügbarkeit, Abdeckung, Zeitrichtigkeit (Voranalyse, ohne Download), Messung nur mit eigener Vorabfestlegung; Risiko Mehrfachtesten (E-155), Literatur zu Social gegenläufig |

**P5, Frage (25.11. vorgelegt):** 1 nichts vormerken · 2 W-XVI Vorwärtsprotokolle · 3 W-XVI + W-XVII Quellenprüfung.

**Entschieden E-195** (Nutzer 26.11.: *„3 XVI + XVII“*): **W-VI entfällt**, die Regel *nur kostenfrei* bleibt. **W-XVI
Vorwärtsprotokolle** (K4, Upbit-Warnmerkmale, K5, Börsenbestände-Stichtag) und **W-XVII Quellenprüfung** (Arctic Shift,
DefiLlama-Adapter-Historie) vorgemerkt — nichts gebaut, nichts geladen; je eigenes Ja. Nächster Punkt **P6 W-III/W-IV**.

## 17. P6 — W-III Marktzeitpunkt und W-IV Bremse aus Tageszuständen, im Detail (26.11.2026)

**Weg:** eigene Durchsicht (Scheideweg §1.3/§3.2/§4.1/§4.2; E-124, E-126, E-133–E-136, E-147, E-151, E-158, E-170 F-B, E-173, E-182,
E-192, E-193; O53 Schritt7 §23.56; 2.598, 2.599, 2.681; hier §1, §5.1, §10, §14) · **Gegenprüfung:** zweite Instanz, alle Zeilen an
der Quelle → Zahlen stimmten, **drei Schlüsse nicht**: W-III pauschal „nicht beantwortbar“; M1 und St3 messen gegen Drift/Ertrag,
W-IV ist eine **Risiko**frage; O53, Trendfilter 20.11. und die Belege **für** W-IV fehlten. Kernpunkte an der Quelle nachgelesen
(O53, E-147, Fall 3, 2.681, 2.599) und eingearbeitet.

**Die Wege (Scheideweg §4.1):** **W-III** die 0c-Hinweise oder die langsame Lage als Regel „wann überhaupt long“ — gesperrt durch
E-133 und E-170 F-B (langsame Lage nur Information), Aufwand Wochen, *„würde den Markt messen, nicht das Asset (M1-3)“*. **W-IV** die
0c-Hinweise als Bremse für die Hebelstufe — gesperrt durch F-B (*„kein Deckel aus Markt oder Makro“*, Schutz ist die eigene ATR,
2.681), ≈ 2 Tage.

**Was „0c-Hinweise“ sind:** der Vergleichsarm ohne LLM aus G7 Stufe 0 (1.458 Tests, 2021–26, 3 Epochen): **15 Hinweise** (Befunde nach Vorab-Regel, nicht registriert), vor allem
auf **tiefere Rückgänge der Breite** (Funding ETH/BTC hoch, BTC/ETH und Aktien weit über dem 200-T-Schnitt, NFCI, GDELT-Ton Aktien
gegenläufig); |ρ| 0,07–0,23; keine registrierten Kandidaten. Rund die Hälfte sind **langsame** Zustände; von den schnellen ist nur
Funding gemessen (M1, gegen die Drift).

**W-III nach Bereichen:**

| Bereich | Stand |
|---|---|
| Hebel/REGEL0, langsame Lage | **nicht entscheidbar**: auf 2024–26 besteht selbst ein Orakel die Positivkontrolle nicht (E-133, Rang 0,92–0,94). Auf der langen Historie reicht die Auflösung (E-147, Orakel 1,000), aber Selbsttest/Fehlalarm halten nicht (E-151) und REGEL0 erzeugt 2020-07 bis 2022-12 keinen Einstieg (E-136). Grenze ist die Zahl der Regimewechsel (2.599; `btc_trend` dort *unentschieden*, nicht ausgeschlossen). ⚠️ die Marktfilter-Voranalyse zu E-133: *„ausdrücklich nicht ‚trägt nicht‘. Der Gesamtmarkt kann der Hebel sein“* |
| Spot, lange Historie | **gemessen, nicht trennbar**: E-126 M-A Teil B (2017–26), Trendfilter 20.11. B2/B3 („BTC steuert alle“); der Rest liegt in **W-XI** (Führung, Prüfweg Q5). Season-Ampel läuft als Information/Mail, an zwei Zyklen geprüft, für den Hebel nicht messbar (E-124) |
| schnelle 0c-Zustände als absolutes „wann long“ | **nie gemessen** — gesperrt durch **Entscheidung** und stehende Regel (*nicht den Markt messen, sondern Beiträge je Asset*, Vorgabe 25.09.; M1-3/E-133; F-B), nicht weil unmessbar |
| Trendzustand für den Hebel | nie gestellt (E-193); hätte dieselbe Grenze der Regimewechsel |

**W-IV ist eine Risikofrage** — Zielgröße wäre der Rückgang/die Liquidationsnähe **nach Abzug der ATR-Fortschreibung** (wie O53),
nicht E[R].

| spricht dagegen | spricht dafür |
|---|---|
| **O53** (15.10.): Makro als Risikobremse gegen die eigene 30-T-Schwankung — **nicht belegt**; *„die ATR trägt das Makro schon mit“*, übrig bleibt der Wechselmoment, davon zu wenige | 0c: Funding hoch → tieferer Rückgang der Breite (2 von 3 Epochen) |
| **2.681**: Risikokurven (Volumenschub, OI-Änderung, EMA-Abstand) bringen nichts über die ATR | O53 „Gesamt kurz“: tiefster Stand +0,063 (p 0,013) — Tendenz, ab 2024 nicht |
| **S1 verkehrt** (p 0,988, auch ohne LLM) auf `tief_s`: nach „auffälligen“ Tagen fiel die Breite **flacher** | **E-158**: Größe nach ATR — Richtung überall Bremse **ohne Ertragsverlust** (nach Plan nicht trennbar) |
| **P-U5**: Bedenken sagen das Risiko b24 nicht voraus | 2.681 offen: **Funding/Carry als Risikomerkmal** und Stresstag-Deckel nie gemessen |
| Trendfilter §17.2: ein Volatilitäts-/fester Anteil senkt die Tiefe besser als der Zeitpunkt | (schwach) K6/2.681: das „Wie“ trägt beim **Risiko** — aber über die eigene ATR; H-1: nicht beim Ertrag |

⚠️ **W-XV Punkt 4** (Hebel vor CPI/FOMC schließen) hat **denselben F-B-Konflikt** (Scheideweg Fall 3: niedrigere Hebelstufe an
Termintagen wäre ein Deckel aus Makro).

**Möglichkeiten:**

| | Was | Auswirkung |
|---|---|---|
| **1** | W-III und W-IV **entfallen**; E-133 und F-B bleiben | Marktlage bleibt Information, kein Deckel; die schnellen 0c-Hinweise bleiben ungemessen; W-XV Punkt 4 bleibt vorgemerkt, Konflikt mit F-B vermerkt |
| **2** | W-III entfällt; **W-IV als Risikoweg vormerken**, zusammengelegt mit **W-XV Punkt 4** (schnelle Zustände wie Funding/Carry + Termine, Zielgröße Risiko nach ATR); F-B bleibt, bis ein Befund vorliegt | nichts wird jetzt gemessen; der Grundsatz sieht die eine offene Risikofrage; Messung nur mit Vorabfestlegung und eigenem Ja; Aussicht gemischt (O53/2.681 dagegen) |
| **3** | W-III entfällt; **F-B jetzt öffnen** und W-IV einmal messen (≈ 2 Tage) | ändert eine abgestimmte Entscheidung vor dem Grundsatz; nur eine Messung, beide Richtungen |

W-III als eigene Messung lege ich nicht vor: im Hebel-Teil ist sie nicht entscheidbar, im Spot-Teil gemessen (Rest in W-XI).

**P6, Frage (26.11. vorgelegt):** 1 beide entfallen · 2 W-IV als Risikoweg vormerken (mit W-XV 4) · 3 F-B öffnen und messen.

**Entschieden E-196** (Nutzer 26.11.: *„2 Risikoweg vormerken“*): **W-III entfällt**; **W-IV „Risikobremse aus schnellen Zuständen und Terminen“ vorgemerkt** (nicht O53) als
Risikofrage (schnelle Zustände wie Funding/Carry und Termine CPI/FOMC, Zielgröße Risiko nach ATR), **W-XV Punkt 4 geht darin auf**.
F-B bleibt bis zu einem Befund unberührt; nichts gemessen. Nächster Punkt **P7 W-V**.

## 18. P7 — W-V einfrieren, im Detail (28.11.2026)

**Weg:** eigene Durchsicht (Scheideweg §3/§4.1/§4.2/§7; Bilanz LLM §1–§2; Gesamtplan §1a, §2, §5.2, §6; hier §5, §9, §10, §13;
E-108, E-136, E-169, E-178, E-183, E-187–E-196; Nutzer 18.10., 21.10., 25.10., 28.10., 17.11., 24.11.) · **Gegenprüfung:** zweite
Instanz, jede Zeile an der Quelle → Zitate und Zahlen stimmten, **sechs Sachfehler**: „REGEL0 einziges Signal“ (B1, B3, B4, H15 lösen
auch aus); die Zwei-Jahres-Regel falsch gelesen; W-XVI „kostet keine Arbeit“ (nicht gebaut, E-195); A1 bei W-XV ohne Beleg; der Satz
vom 21.10. zu eng gelesen; W-I ist entschieden, nicht vorgemerkt, und der Arm E-178 fehlte. Dazu: Betriebsliste unvollständig,
Landkartenzellen einseitig, eine naheliegende Option fehlte (Prüfblock aus der Mail). An der Quelle nachgelesen, alles eingearbeitet.

**Warum ausführlich:** §9 sah für W-V nur eine kurze Vorlage vor. Die Vorgabe vom 17.11. (*neue Optionen einbringen*) und zwei neue
Möglichkeiten (Haltepunkt, Prüfblock) rechtfertigen die Länge.

**Der Weg (Scheideweg §4.1):** *„Betrieb auf das reduzieren, was schon läuft; keine Mess- und Bauarbeit mehr“* — Aufwand keiner,
*„sinnvoll, wenn für dich nur Signale zählen“*. Grundlage ist der Satz vom 21.10.: *„Die LLM-Komponente sollte hier einen Mehrwert
und Nutzen liefern – was wir offenbar nicht schaffen … Wenn sich das als Deadend herausstellt, brauchen wir das System so nicht
weiterverfolgen.“* **Bedingung** war das LLM, die **Folge** das System — gelesen als Weggabelung *„Ende?“* (Gesamtplan §1a) und am
28.10. mit Weg a beantwortet (Dashboard und Bewertung, *„Intelligenz in der Bewertung“*). Am 08.11. war W-V einer der zwei Wege, die
*„ehrlich in Frage kommen“* (§4.2).

**Was sich seither geändert hat:**

| Datum | | Folge für W-V |
|---|---|---|
| 17.11. | Nutzer: Grundsatz erst nach **allen** Optionen, neue einbringen (Scheideweg §7) | „W-I oder W-V“ ist keine Vorauswahl mehr |
| 24.11. | Nutzer: *„… kann ich nicht sagen das System wird ohne Signale auskommen“*; Signale bleiben Ziel, feiner geschnitten (§9) | W-V als Ende der Signalsuche passt nicht mehr — so in §9 vermerkt |
| 24.–26.11. | W-I **entschieden** (gestuft A–B–C, E-187/E-188, hängt nicht am Grundsatz); **vorgemerkt** W-IV (E-196), W-XI (E-183, Prüfweg E-193), W-XII–W-XV (E-189–E-192), W-XVI/W-XVII (E-195); dazu Arm „Termin ≤ 1 T“ (E-178) | ein entschiedener Weg und acht vorgemerkte, kein leerer Tisch |

**Was bei W-V liefe und was ruhte:**

| liefe weiter (Gesamtplan §2) | ruhte |
|---|---|
| **REGEL0** mit Mails — ⚠️ Vorwärtsprotokoll **mit Vorbehalt** (E-136, hängt an der Datenlänge) | W-I Stufe A–C — Stufe A ist **noch nicht gebaut** (E-188); E-187/E-188 wären aufgehoben |
| LLM-Prüfblock in der REGEL0-Mail, gemessen *„trennt nicht“* (N5) | G19-Unterbau bleibt mit Schalter aus — das Dashboard bleibt halbfertig (§4.1) |
| H15 Hebelführung mit 24-h-/72-h-Erinnerung; Spot **B1** Mitnahme, **B3** Upbit-Listing, **B4** Abbau-Fünftel; Season-Ampel | W-IV, W-XI–W-XV ungemessen; Arm E-178 ungemessen |
| Ankündigungen, Makro-Lage K1–K9, Lagebild L1–L7, DVOL, Termine, Verwässerung (E-108, volle Messung ab 10/2027) als Fakt; Statusseite | W-XVI nicht gebaut; W-XVII ungeprüft |

⚠️ W-V hieße also **nicht** „ohne Signale“: Führung und Ausstieg laufen (B1 und B4 tragen, H15 ist Schutz). Aber **REGEL0 bliebe das
einzige Einstiegssignal — und das ist das, dessen Vorsprung nicht belegt ist.**

**Was für W-V spricht:**
1. Die Bilanz ist ernst: Kein Einstieg trägt, in keiner Zelle (§10). Freie Asset-Information ist bis W-XVII erschöpft (W-II, E-185ff.).
   Das LLM trennt nicht (N5, G7 Stufe 3); bei den Sichten trug keine — S1 sogar **verkehrt**, auch ohne LLM; S3, S8 KEIN BEFUND.
2. Die eigene Diagnose: *„Die Information ist der Engpass, nicht die Rechnung“* (Gesamtplan §3). Die vorgemerkten Regelwege bringen
   größtenteils **keine** neue Information.
3. Kostet nichts, und alles ist dokumentiert; jeder Weg kann wieder aufgenommen werden.

**Was dagegen spricht:**
1. Die Vorgabe vom 24.11. (Signale bleiben Ziel) — W-V ist genau das, was sie ausschließt.
2. Nutzer 25.10.: *„Bevor wir abbrechen muss es einen grund geben und wenn es diesen gibt immer eine Loesung suchen.“* Die Ursachen aus
   Fall 4 sind gerechnet (§5); die vorgemerkten Wege **sind** die Lösungssuche. Vor ihnen einzufrieren hieße, sie nicht zu prüfen.
3. Die nie gemessenen Zellen (§10) brauchen keine neue Quelle — aber ihre Aussicht ist **ehrlich gering**: L1 ein Ausstieg macht aus
   einem Einstieg ohne Vorsprung keinen (§10, Punkt 3); L3 eher Beschreibung (§12); L4 Punkte 1 und 3 sind Schutz, nicht Potential
   (§13); L5 offen (§11). L2 Short ist zurückgestellt (E-189). Das spricht gegen W-V nur so weit, wie diese Fragen nie gestellt wurden.
4. Das Dashboard bliebe halbfertig, die entschiedene W-I-Stufung (E-187/E-188) wäre aufgehoben.

**Neue Möglichkeit A — ein Haltepunkt, vorab festgelegt:** Was an W-V richtig ist, ist ein **Ende**, das nicht von selbst kommt. Der
Scheideweg selbst war schon so ein Halt (§3 Fall 4 → Ursachenanalyse → W-Wege); neu wäre nur, ihn **vor** den nächsten Wegen
festzulegen: im Grundsatzentscheid steht, **nach welchen** Wegen der nächste Halt kommt. ⚠️ Damit er keine verkappte Abbruchregel wird
(25.10.), gilt am Halt die Reihenfolge **Ursachenanalyse → Lösung (Fassung n+1) → erst dann Einfrieren als Möglichkeit**, und du
entscheidest. W-XVI, falls gebaut, liefe über einen Halt hinweg weiter; sein **Bau** kostet aber Arbeit (E-195: je Protokoll NB-Probe
und eigenes Ja), und eine Aussage gibt es frühestens ≈ 300 Tage danach — das ist nach dem Nutzerwort vom 18.10. (*„eine 'Lösung'
eines Problems in 2 Jahren ist keine“*) höchstens ein Nebenstrang, nie der Weg, an dem der Halt hängt.

**Neue Möglichkeit B — der Prüfblock aus der REGEL0-Mail:** der einzige Teil der LLM-Komponente, der **heute im Betrieb** läuft, ist
der Trader-Prüfblock, gemessen *„trennt nicht“*. Ihn herauszunehmen wäre das Einfrieren **genau dort, wofür der Satz vom 21.10. gesagt
war**. Dafür: Nutzer 18.10. (eine Komponente, die nicht trägt, nicht beobachten, sondern die Aufgabe neu dimensionieren); die Mail
wird kürzer und trägt keine ungemessene Stimme. Dagegen: Nutzer 28.10. *beide Blöcke, stufenweise Ablösung* — die Ablösung ist W-I
Stufe C; der Block ist als *„trennt nicht“* gekennzeichnet und schadet nicht nachweislich. Eine Änderung am NB (Bündel, eigenes Ja).

**Möglichkeiten:**

| | Was | Auswirkung |
|---|---|---|
| **1** | W-V **entfällt** | der Grundsatzentscheid wählt aus den acht vorgemerkten Wegen (W-I läuft ohnehin); ein Ende ist nicht festgelegt |
| **2** | W-V entfällt als Weg; **im Grundsatzentscheid wird ein Haltepunkt festgelegt** (nach welchen Wegen; dort Ursache → Lösung → erst dann Einfrieren, dein Entscheid) | Arbeit geht weiter, aber mit vorab gesetztem Halt; Einfrieren bleibt als Ausgang am Halt erhalten |
| **3** | W-V entfällt als Weg; **der LLM-Prüfblock wird aus der REGEL0-Mail genommen**, sobald das nächste NB-Bündel geht | einziger heutiger Betriebsteil des LLM fällt weg; weicht von *„stufenweise Ablösung“* (28.10.) ab; ohne Haltepunkt |
| **4** | W-V **jetzt** | Betrieb wie oben, REGEL0 bleibt einziges Einstiegssignal; acht Wege ruhen, E-187/E-188 aufgehoben, Dashboard halbfertig; widerspricht der Vorgabe vom 24.11. |

**Empfehlung: 2.** Sie nimmt aus W-V das Richtige — einen Halt, der nicht von selbst kommt — und hält die Vorgaben vom 24.11. und
25.10. ein. 1 lässt das Ende offen. 3 ist eine eigene Frage über die Mail (sie kann am Halt oder mit W-I Stufe C erneut kommen) und
setzt keinen Halt. 4 widerspricht deiner Vorgabe.

**P7, Frage (28.11. vorgelegt):** 1 entfällt · 2 entfällt + Haltepunkt im Grundsatz · 3 entfällt + Prüfblock aus der Mail · 4 jetzt einfrieren.

**Entschieden E-197** (Nutzer 28.11.: *„einen guten haltepunkt zu finden ist ebenfalls sehr schwer - ja eher 2.“*): **W-V entfällt**,
im Grundsatzentscheid wird ein **Haltepunkt** erarbeitet (Ursache → Lösung → erst dann Einfrieren). Dazu zwei Vorgaben: **P8 „eigene
Strategien“** vor dem Grundsatz (*„unsere Möglichkeiten was Strategien betrifft sind noch nicht ausgereizt“*) und als **Mindestziel**
das Dashboard als Funktion mit Mail-Information, mit und ohne LLM-Bewertung (= W-I, E-187/E-188). Nächster Punkt **P8**.

## 19. P8 — Eigene Strategien erfinden: welche Möglichkeiten gibt es? (28.11.2026, nichts entschieden)

**Weg:** Bestand aller gemessenen Strategiefamilien, erhoben von einer zweiten Instanz (REGISTER Kandidaten/Befunde/Fakten, Bilanz
Gesamt, Bilanz LLM, Recherche 22.10./26.10., hier §10–§18), Kernstellen an der Quelle nachgelesen (Bauplan Hebel 27.09. Punkt 6,
Recherche 26.10. §5.2, Bilanz Gesamt B.6) · **Gegenprüfung:** dritte Instanz, jede Zeile an der Quelle → **sechs Sachfehler**:
`turnover` fehlte; „2020–23 unverbraucht“ zu breit (dort schon Messbasis, B4, E-126, 0c, A1 — und mir selbst bekannt); die Rotation
stützte sich auf ein „oberes Fünftel“, das **nicht belegt** ist (E-107); DVOL ist gemessen (E-160); die Tageszeit wurde am 28.09.
am Rand geprüft; das Spot-Gesamtsystem ist schon W-XIII. Dazu: B1/B4 sind Schadensbegrenzung, nicht Vorsprung; Grid nicht mit Kosten
begründen (Regel 2); Fehlalarmquote zu niedrig angesetzt; Nein-Option und „nur Hebel“ fehlten. An der Quelle nachgelesen (E-107,
E-160, K1-Wirkungskurven §11c, E-190), alles eingearbeitet.

**Nutzervorgabe 28.11. (E-197):** *„Wir haben derzeit auf existierende Strategien und literatur aufgebaut ohne dein potential
vollständig auszuschöpfen. 1. prüfen welche Möglichkeiten hast du „eigene Strategien“ zu erfinden.“*

**Was hier „eigene Strategie“ heißt:** eine Regel, deren Begründung wir **selbst herleiten** — aus einem Mechanismus (wer muss wann
handeln, und warum) oder aus einer Zusammensetzung, die es so nicht gibt — statt eine Regel aus der Literatur nachzumessen.

### 19.1 Ausgangslage — was gemessen ist, nach Mechanismus

| Familie | Ergebnis |
|---|---|
| Trend/Momentum je Asset (Zeitreihe), Trendfilter, Trendallokation | trägt nicht; Trendfilter nur Hinweis (→ W-XI) |
| Mittelwertrückkehr (REGEL0 rsi-Ersteintritt, Grid) | REGEL0 nicht robust (E-136/E-139); Grid: brutto kaum Rückkehr zur Mitte (E-127) |
| Terminmarkt (Funding, OI, Long-/Top-/Taker-Anteile), Wale | im Register „trägt“ nur auf dem H20-Querschnitt der Messbasis vor REGEL0: `funding` (an der Nachweisgrenze, kippt in 1 von 3 Saaten), `oi_aenderung`; ihr Einsatzort war die alte, stillgelegte Kette (E-164). Rest trägt nicht |
| On-Chain/Umlauf | `turnover` im Register „trägt“ (H20-Querschnitt, 66 Symbole); übrige trägt nicht; `schnitt` offen (zu 4/5 Auswahlartefakt) |
| Stablecoins, Makro, Sentiment/Nachrichten/GDELT, Angstmaße (DVOL, E-160: zu wenige unabhängige Angstphasen), LLM-Urteile | trägt nicht, nicht auflösbar oder nur Fakt |
| Liquidität, Orderbuch, Preisabstand, Charttechnik | trägt nicht (W-VIII, W-II, Tor 1) |
| Lead-Lag BTC → Altcoins (2.601) | widerlegt — ist Beta, umgekehrt Momentum |
| Ereignisse (Upbit-Listing, Futures-Start, Delisting, Verwässerung) | gemischt: Upbit-Listing **schadet** → B3; Rest Auskunft/offen |
| **Querschnitt und Ausstieg** | ✔ **B1** Mitnahme ×3, ✔ **B4** Abbau unteres Fünftel (das **obere** Fünftel: gleichgerichtet, **nicht belegt**, E-107), ✔ Watchlist-Ordnung (ordnet den Fortbestand, kein Kaufsignal), ✔ ATR (Schutz), Season-Ampel trägt auf dem Holdout (bleibt Fakt, E-124) |

**Das Muster:** Was trägt, liegt im **Querschnitt** und auf der **Meide- und Ausstiegsseite** — als **Schadensbegrenzung**, nicht als
Rendite-Vorsprung (Bilanz Gesamt B.3). Im **Zeitpunkt des Einstiegs** trägt nichts (§10 Punkt 1). Und fast alles Gemessene stammt
aus der Literatur oder aus Lehrbuch-Indikatoren.

**Nie oder nur in der Literatur geprüft** (Suche über alle Dokumente): Strukturbrüche · Optionsverfall **als Ereignis** und der
DVOL-Skew (`optionsmarkt_dvol_skew` nie gemessen) · die Funding-Abrechnung alle 8 h · die **Spanne am 00:00-UTC-Anker** (Bauplan
Hebel 27.09. Punkt 6: Nullband springt um 3,6 Pp, *„Effekt oder Artefakt der Tagesgrenze?“* — ungeklärt; die Tageszeit wurde am 28.09.
nur am Rand geprüft: Uhrzeiteffekt klein, kein Artefakt der Ankeruhrzeit, keine Erklärung, K1-Wirkungskurven §11c; Kalender K5 am
22.10. aus der Literatur verworfen) · ETF-Flüsse nur Machbarkeit (Fehlalarm 6 % > 5 %; Fassung 2 nie gemacht, E-158 „nur auf Wunsch“;
dieselbe Grenze wie DVOL, E-160) · Paare/Spread (bräuchte Short) · Korrelations-/Dispersionsregime · Kandidaten ohne jede Messung:
`stablecoin_kapital`, `referenz_spy`, `fundamental_wachstum`. Das **Spot-Gesamtsystem** 70/20/10 + B1 + B4 ist nie gemessen, aber
**schon vorgemerkt** (W-XIII Punkt 2, E-190).

### 19.2 Was ich beitragen kann — und wo die Grenze liegt

| kann | Grenze |
|---|---|
| **Mechanismen herleiten**: Zwangsflüsse, Abrechnungs- und Verfallstermine, Regeln von Börsen und Produkten, Verhalten bestimmter Marktteilnehmer | ⚠️ **Ich kenne die Kursgeschichte bis etwa Mitte 2026** — auch 2020–23 (Saison 2021, Bär 2022). Eine „Erfindung“ kann unbewusst Rückschau sein; für mich als Erfinder ist kein Zeitraum davor ein Blindtest. Abhilfe: die Begründung muss aus dem Mechanismus kommen und **vor** jedem Blick in die Daten festgelegt sein. Ungesehen ist für mich erst die Zeit ab etwa Juli 2026 — ≈ 5 Monate, höchstens ≈ 10 Blöcke zu 15 T, also allein **kein Befund**; und auch diese Monate sind im Projekt teils schon gemessen (G7 bis Okt. 2026) |
| **Übertragen** aus anderen Märkten und Fachgebieten | Was in Aktien trägt, kann in Krypto fehlen (Epochen, Marktstruktur) |
| **Viele Varianten schnell bauen und prüfen** (Code, Selbsttest, Nullwelt) | ⚠️ **Jede weitere Idee auf denselben Daten erhöht die Fehlalarme**: gemessen ≈ 1–6 % je Test (Selbsttest 20.09. 1 %, W-II 23.11. ≈ 3–6 %), zweiseitig mehr — 40 Ideen liefern also mehrere Zufallstreffer. Pflicht: Familie vorab festlegen, Holm über die Familie, ein Prüfteil, den die Idee noch nicht gesehen hat |
| **Kombinieren** (Nutzervorgabe 27.09.: *Einzelbeitrag schwach – die Kombination ist die Anwendung*) | Kombinationen sind der Ort der stärksten Überanpassung |

**Unverbraucht ist wenig:** die Reserve (SOL, Q4 F2/B2, Q5 je Wert — **für W-XI** reserviert, nur einmal verwendbar); 2020–22/23 nur
für **Familien, die dort noch nicht gemessen sind** (z. B. REGEL0 — dort keine Einstiege 2020-07 bis 2022-12, E-136 —, B1, Futures-
Start); Messbasis, B4, Trendallokation (E-126), 0c-Tests und A1 haben diese Jahre schon benutzt. Datenreichweite: Stundenkurse aller
Assets ab 2023, Funding ≈ 6,3 Jahre, Tageskurse der Altcoin-Breite ab 2019 (BTC ab 2010, ETH ab 2016). Dazu alles ab heute vorwärts.

### 19.3 Die Wege, eigene Strategien zu finden

| | Weg | Beispiele (nie gemessen) | Daten | Aussicht | Haken |
|---|---|---|---|---|---|
| **E1** | **Mechanismus zuerst** — *wer muss wann handeln?* | Funding-Abrechnung alle 8 h (Druck davor/danach); Optionsverfall (Freitag, Quartal) als Ereignis; die 00:00-UTC-Spanne (erst klären: Effekt oder Artefakt) | frei, vorhanden | mittel — strukturelle Flüsse sind der klassische Ort für Vorsprung; die großen sind aber bekannt und abgeschöpft; Ereignisse mit wenigen unabhängigen Fällen stoßen an dieselbe Grenze wie DVOL/ETF (E-160) | Regeln an einer **Uhrzeit** stehen nahe an Regel 1 (*der Takt ist nie Signalgeber*) — ob ein Abrechnungs- oder Verfallstermin ein **Ereignis** ist und kein Takt, entscheidest du |
| **E2** | **Auf dem Getragenen aufbauen** (Meide-/Ausstiegsseite) | B4 weiterdenken: **wohin** das Abgebaute geht (Kern, Bargeld, Rest des Korbs) — ob gemessen, im Katalog zu prüfen; weitere Meide-Regeln nach demselben Muster (schwaches Fünftel früher erkennen) | vorhanden | am besten begründet, aber als **Schadensbegrenzung**, nicht als Einstieg; das obere Fünftel trägt nicht (E-107) | **Spot**: Umsetzung nach E-169 erst, wenn Hebel trägt (Messung nicht gesperrt). Beim **Hebel**: keine Auslösung oder Stufe aus einem Asset-Rang (Regel 3); Auswahl nach Rang ist gemessen und nicht belastbar (E-151/E-154) |
| **E3** | **Kombination schwacher Teile**, maschinell gesucht (Regelbaum über Zustände: Terminmarkt, Richtung, Umlauf, Lage) | — | vorhanden | gering bis mittel: die Einzelzahlen tragen kaum (\|ρ\| ≤ 0,15) und wechseln mit dem Regime (Bilanz LLM Nr. 6); die alte Kette war eine feste Kombination und trug nicht | höchste Überanpassungsgefahr; braucht einen Prüfteil, den es kaum noch gibt — deshalb im Katalog nur **aufgeführt**, Messung nur mit eigener Voranalyse |
| **E4** | **Übertragen** aus anderen Märkten | Drift nach Ereignissen (wie nach Quartalszahlen bei Aktien) nach Binance-Ankündigungen; Korrelations-/Dispersionsregime als Lage; Rebalancing-Prämie zwischen schwach korrelierten Werten | vorhanden | gering bis mittel | Rebalancing lebt von Rückkehr zur Mitte — die war beim Grid brutto kaum da (E-127), die Mehrrendite ist in der Literatur nicht belegt (Recherche 22.10. M3); Ereignis-Drift überschneidet W-XV |

**Kein Weg:** das LLM selbst als Strategie-Erfinder im Rückspiel — gemessen trennt es nicht (G7), und es kennt die Geschichte
(Kontamination). Als **Ideengeber vor dem Blick** (E1–E4) ist es genau das, was hier vorgeschlagen wird.

### 19.4 Wie es ablaufen würde

1. **Katalog, vorab und ohne Blick in die Daten:** 20–40 Ideen aus E1, E2, E4 (E3 nur aufgeführt) — je Idee Mechanismus, Zelle
   (Strategie × Phase × Klasse), Daten und Zeitraum, Stand im Register (gemessen?), Prüfung gegen die vier Regeln, Aussicht. Dauer
   ≈ 1–2 Tage, nichts gemessen.
2. **Grundsatzentscheid** mit dem Katalog als einem der Wege (samt Haltepunkt, E-197).
3. **Danach** je gewählter Idee Vorabfestlegung (zweiseitig), Selbsttest, **genau einmal** messen, Holm über die ganze Familie.
4. **Parallel und unabhängig:** W-I Stufe A (Mindestziel Dashboard, E-197) ist seit P2 fällig und hängt nicht am Grundsatz (E-188).

### 19.5 Möglichkeiten

| | Was | Auswirkung |
|---|---|---|
| **1** | **W-XVIII „eigene Strategien“** vormerken, **Katalog für alle Stränge vor dem Grundsatzentscheid**; Messungen erst danach | der Grundsatz (samt Haltepunkt) sieht konkrete Ideen; er verschiebt sich um ≈ 1–2 Tage; nichts wird gemessen |
| **2** | wie 1, aber **Katalog nur für Strang 1** (Hebel), Spot-Ideen später | folgt der Reihenfolge E-169; kürzer — aber E2 (das am besten Begründete) ist fast nur Spot und fiele heraus |
| **3** | W-XVIII vormerken, Katalog **nach** dem Grundsatzentscheid | Grundsatz sofort; er entscheidet aber, ohne die Ideen zu kennen — der Haltepunkt müsste sie blind einplanen. E-197 (P8 vor dem Grundsatz) wäre mit dieser Voranalyse erfüllt, der Katalog selbst käme danach |
| **4** | W-XVIII **nicht** vormerken, direkt zum Grundsatz | die Frage „eigene Strategien“ bliebe mit dieser Voranalyse beantwortet, aber ohne Ideen; widerspricht deiner Einschätzung *„noch nicht ausgereizt“* |

**Empfehlung: 1.** Deine Regel vom 17.11. (Grundsatz erst nach allen Optionen) und der Haltepunkt hängen davon ab, wie viele und
welche Ideen es gibt. Der Katalog kostet nur Durchsicht — keine Messung, keinen Prüfteil. W-I Stufe A kann unabhängig davon gebaut
werden.

**P8, Frage (28.11. vorgelegt):** 1 Katalog alle Stränge vor dem Grundsatz · 2 nur Hebel · 3 Katalog danach · 4 nicht vormerken.

**Entschieden E-198** (Nutzer 28.11.: *„1 Katalog vor Grundsatz“*): **W-XVIII „eigene Strategien“ vorgemerkt**; der Katalog (E1, E2, E4;
E3 nur aufgeführt) entsteht **vor** dem Grundsatzentscheid, ohne Blick in die Daten; gemessen wird erst danach. Katalog: §20.

## 20. W-XVIII — Katalog eigener Strategien (28.11.2026, ohne Blick in die Daten, nichts gemessen)

**Grundlage:** E-198. **Ohne Blick in die Daten** heißt: nur Tabellenstrukturen und Zählungen von Ankündigungstiteln angesehen,
keine Kurse, keine Ergebnisse. **Gegenprüfung 1** (zweite Instanz, Stand je Idee an Register, Befunden, Voranalysen): **neun
Sachfehler** — K2 ist die Stundenform des tragenden `oi_aenderung`; K1 ohne A2-Belege; K19 mit falscher Datenquelle (P22b ist keine
Kursquelle, CoinGecko nur 365 T); K22 ging von B4 als Momentum aus — B4 ist **Tiefe unter dem Hoch, Tage seit dem Hoch, Alter**;
K18/K22 sind Zustandsschalter ohne Umkehr (E-107: 0 von 24); K25 falsch bezogen; K13/K14 schon verworfen; K21 doppelt; §20.5 zitierte
E-151/E-154 ungenau. Dazu fünf fehlende Ideen. Kernstellen an der Quelle nachgelesen (Spot-Neubau §43 B4-Regel, `oi_aenderung`, C2-c),
alles eingearbeitet. **Nachgezogen** nach Nutzervorgabe 28.11.: E5 Marktphase über alle Assetklassen und die **Tiefe** je Idee.
**Gegenprüfung 2** (dritte Instanz, Marktzahlen per Websuche): **sechs Sachfehler** — `referenz_spy` ist **gemessen** und trägt
nicht (2.483-referenz; das Kandidatenblatt irrt, `bestand.py`); K29 hat einen bekannten Konstruktionshaken (die Zeit steckt nur im
Vorzeichen des Treibers, 2.601); K29 berührt F-B und M; Brent-Hoch falsch datiert; im Phasenbild fehlte der Haupttreiber
(Fed-Straffung, Dollar), „Entschuldung“ war ungedeckt; die Rangfolge widersprach E-169. Fed-Erhöhung 16.09. per Websuche
nachgeprüft, `referenz_spy` und den Ankündigungszeitraum an der Quelle — alles eingearbeitet. **Nachgezogen** nach Nutzervorgabe
28.11.: Liquidität (§20.3) und meine eigene Bewertung des Bedarfs (§20.6).

**Nutzervorgabe 28.11.:** *„deine Erfindungen sollen nicht alles einfache 2 Minuten berechnungen sein sondern wenn ein Ansatz gute
aussichten hat muss auch entsprechende recherche analyse und messung reinfließen. Vor allem die aktuellle Markphase ist intressant über
alle Assetklassen. BTC, ALT sowie Makro, Politik, Edelmetalle - gold und silber hatten ATH, ÖL und Energie diese hängen zusammen und
Tech ist durch die Zirkelfinanzierung der KI im Sinkflug.“*

**Spalten:**

| | |
|---|---|
| **Herkunft** | **H** selbst hergeleitet · **P** Trader-Praxis, ungemessen — ich kenne Anekdoten, *ob es funktioniert hat*: Rückschaugefahr hoch · **L** aus der Literatur anderer Märkte |
| **Regeln** | R1 Takt nie Signalgeber · R2 brutto · R3 kein Asset-Rang beim Hebel (Schwellen selbstbezogen je Asset) · R4 Fakt ist keine Begründung · M *nicht den Markt messen, sondern je Asset* (25.09.) · F-B kein Deckel aus Markt/Makro (E-170) · Z *Zustandsschalter lohnt nur bei Umkehr* |
| **Tiefe** | **S** Schnellprüfung: vorhandene Daten, eine Messung, Tage · **A** Analyse: Daten aufbereiten oder laden, Selbsttest, ≈ 1–2 Wochen · **F** Forschungsvorhaben: Recherche (Literatur, Mechanismus), neue Daten, Voranalyse, Vorabfestlegung, Messung, zweiter Weg — Wochen |
| **Familie** | Ideen einer Familie werden **gemeinsam** vorab festgelegt und mit **einem** Holm geprüft — sonst zählt jeder Versuch doppelt |

**Datenlage (Struktur angesehen):** Stundenkurse aller Assets mit Volumen ab 2023 · Käufervolumen und **Zahl der Abschlüsse**
stündlich (2023-01 bis 2026-08; am NB nicht als Historie, live über Binance-Kerzen) · Premium und Markpreis stündlich · OI und
Long-/Top-/Taker-Verhältnisse stündlich, 122 Symbole (Binance liefert OI nur ≈ 30 T rückwirkend — am NB nur live) · **Funding nur als
Tageswert**; der Verlauf je Abrechnung liegt frei auf data.binance.vision (nicht geladen, Download nur auf Ja) · Binance-Ankündigungen
ab 01/2023 (Titelzählung: Launchpool 48, HODLer 73, Megadrop 8, Seed Tag 71, Monitoring 28, Margin ≈ 1.056, Wallet/Token-Umstellung
517, neue Listings 1.222; Katalog 48 *neue Listings* reicht in `_c2` bis 2017 zurück) · Upbit-Archiv ab 10/2017 · eingestellte Werte ·
**Assetklassen schon im Projekt:** `_sichten/sichten.db` (S3 NDX, SOXX; S4 Dollar, Gold, Brent; 5-J-Fenster), Rohstoffe in `messdaten.db`
(Gold, Silber, WTI, Brent — nur am Desktop), FRED in `makro_lage` (u. a. NASDAQCOM, DCOILBRENTEU, DTWEXBGS, VIXCLS, Netto-Liquidität);
Gold, Silber und SOX frei nur über Yahoo.

### 20.1 Die aktuelle Marktphase über alle Assetklassen (Recherche 28.11.)

Nachrichtenquellen, Zahlen **gerundet und uneinheitlich**, keine geprüften Marktdaten:

| | Ende November 2026 |
|---|---|
| Gold | Rekord ≈ 5.590–5.600 USD am 28./29.01.2026; Tief ≈ 3.520 am 20.11. (≈ −37 %, 12- bis 15-Monats-Tief, Quellen uneins); 27.11. ≈ 3.640 |
| Silber | Rekord Januar 2026 (≈ 115–122, Quellen uneins); Tief ≈ 41 am 24.11., heute ≈ 41–44 (≈ −64 %) |
| Öl | Brent-Jahreshoch ≈ 126 (im Handel) am 30.04. im US-Iran-Krieg mit Störung bei Hormus; 30.10. ≈ 112; Ende Nov. ≈ 92–95, −15 % im Monat, ≈ +50 % zum Vorjahr; Gespräche USA–Iran |
| Tech/KI | Nasdaq 100 in der Korrektur (≈ −10 % Anfang Nov.; Angaben bis −20 % nicht belegt), **Halbleiter (SOX) im Bärenmarkt** (≈ −24 %); Zweifel an der Finanzierung des KI-Ausbaus, die Kreisgeschäfte um Nvidia lösen sich (Bloomberg 25.11.) |
| **Zins, Dollar, Politik** | Fed erhöhte am **16.09.** erstmals seit 2023 auf 3,75–4,00 %, eine weitere Erhöhung 2026 projiziert (FOMC 08./09.12.); neue US-Zölle, heiße Inflationszahl; laut Gegenprüfung (nicht nachgeprüft): Dollar auf 19-Monats-Hoch, 10-J-Rendite 4,9–5,3 %, systematischer Risikoabbau (Volatilitäts-Steuerung, Trendfonds) |
| BTC | ≈ 59.000, bisheriges Tief ≈ 55.100–55.700 am 21.11., ≈ −53 % vom Rekord (≈ 126.000, Okt. 2025), November ≈ −23 % |
| Altcoins | fallen stärker (ETH ≈ 1.640, SOL ≈ 68); BTC-Dominanz ≈ 58 %; Abflüsse aus BTC- und ETH-ETFs |
| Termine | 30.11. MSCI streicht **Strategy und Metaplanet** aus den Indizes (Prüfung „nicht operativ“, veröffentlicht 11.11.), Monatsschluss · 08./09.12. FOMC |

⚠️ **Berichtigung:** Gold und Silber **hatten** ihre Rekorde im **Januar** — heute stehen sie weit darunter. **Lesart:** eine
**Straffung** (die Fed erhöht wieder, Inflation durch Öl und Zölle) mit starkem Dollar und **systematischem Risikoabbau**. Der Fall ist
**gestaffelt** — BTC fällt seit Oktober 2025, Edelmetalle seit Ende Januar, Tech seit dem Oktober-Rekord —, erst im **November** fällt
fast alles **gemeinsam**. BTC hatte sich 2026 vom Nasdaq gelöst (E-135 T4).

**Was gemessen ist und wo die Grenze liegt:** Makro-Umfeld 0 von 60 (O49, 14.10.) — wegen der **Auflösung** (BTC ≈ drei Zyklen in
13 Jahren; *„mehr Kanäle helfen nicht, nur mehr Zeit“*); Gold K10: Bezug zum Realzins seit 2022 gebrochen (E-106). Die heutige Phase
ist **ein** Fall. ➤ Als **Zeitpunkt des ganzen Marktes** ist sie nicht messbar (M, E-160, 2.599). **Messbar** wird sie, wenn die
Frage **je Asset** gestellt wird: viele Kryptowerte reagieren **verschieden stark** auf denselben Treiber — das gibt Auflösung aus dem
**Querschnitt**. Neu ist das für **Aktien, Gold, Öl, Zins und Liquidität**: je Asset gemessen ist bisher nur das **Beta zu BTC**
(Spot-Neubau U5, Nachzieher); `referenz_spy` ist gemessen und **trägt nicht**, weil relative Stärke den Markt am selben Tag für alle
Werte wegkürzt (2.483-referenz) — eine **Empfindlichkeit** kürzt sich nicht weg.

⚠️ **Der Haken, den das Projekt schon kennt (2.601):** Treiberbewegung × Empfindlichkeit ist an einem Tag für alle Werte *Konstante ×
Empfindlichkeit* — der **Rang** kommt aus dem Querschnitt, die **Zeit** aber nur aus dem **Vorzeichen des Treibers**. Drei Fälle:
gleichzeitiger Treiber → keine Vorhersage (man müsste den Nasdaq vorhersagen); Treiber als Phase → wenige Episoden, dieselbe Grenze wie
E-104/E-160; Treiber mit Vorlauf → marktweit keiner gefunden (E-135). ➤ **Als Signal** ist F1 deshalb schwach; **als Information** —
*wie stark hängen meine Werte an dem, was gerade fällt* — und als **Risiko** ist sie wertvoll. Pflicht in jeder Messung: Empfindlichkeit
**nach Abzug des BTC-Betas** (sonst misst sie Schwankung, 2.601) und ein **Versatz** zwischen Aktienschluss (16:00 ET) und Krypto-Anker
(00:00 UTC), dazu die Wochenenden (Vorgriff, Regel *Tageswert an Stundenanker*).

### 20.2 Die Familien

| Fam. | Nr | Idee | Mechanismus | Herk. | Zelle | Daten | Regeln | Stand (Gegenprüfung 1) | Aussicht | Tiefe |
|---|---|---|---|---|---|---|---|---|---|---|
| **F1 Marktphase je Asset** | K29 | **Treiber-Empfindlichkeit je Asset** | jeder Kryptowert hängt verschieden stark an Tech/Halbleitern, Gold, Öl, Dollar; gemessen wird, ob die **vorher** geschätzte Empfindlichkeit die **spätere** Bewegung ordnet, wenn der Treiber sich bewegt | H/L | Spot Alt · Führung/Meide · **Dashboard/Risiko** | im Projekt (sichten.db, messdaten, FRED); Treiber **vorab fest**: Tech/SOX, Gold, Öl, Dollar, Zins 2 J, VIX | ⚠️ F-B, M; Z formal erfüllt; Hebel nur Information (R3) | nie gegen Aktien/Gold/Öl je Asset; nur BTC-Beta; `referenz_spy` trägt nicht (2.483) · **gesehen 16.12.** (M §9.2: Gleichlauf/Termintage beschrieben, K-Frage ungeprüft) | als **Signal gering–mittel** (Zeit nur aus dem Treiber); als **Information/Risiko hoch** | **F** |
| | K30 | **KI-Sektor in Krypto** | KI-Token und Rechenzentrums-Werte hängen an derselben Erzählung wie Nvidia; löst sich die KI-Finanzierung, trifft es sie zuerst | H | Spot Alt · Meide | Sektorzuordnung (CoinGecko-Kategorien frei) — ⚠️ nur in **heutiger** Fassung, rückblickend Auslese | wie K29 | nie gemessen | gering, wenige Werte | in K29 |
| | K40 | **Liquiditäts-Empfindlichkeit je Asset** | der beste Makro-Kanal (Netto-Liquidität K2) wirkt nicht auf alle Werte gleich (§20.3) | H/L | Spot Alt · Führung/Meide · Dashboard | FRED WALCL, WTREGEN, RRPONTSYD (frei, Schlüssel am NB) | wie K29 | nie (K2 nur als Marktzeitpunkt) · **gesehen 16.12.** (M §9.2: Gleichlauf/Termintage beschrieben, K-Frage ungeprüft) | wie K29; stärkster Makro-Kanal | in F1 |
| | K42 | **Reaktion je Asset an FOMC- und CPI-Tagen** | die frühere Reaktion eines Werts auf Zinstermine sagt seine nächste **Stärke** voraus (die Richtung hängt an der Überraschung) | H | Hebel/Spot · **Risiko** | Termine (`agent/cycles`, FRED), Kurse ✓; ≈ 60–70 Termine seit 2023 | Ereignis, nicht Takt (O52, E-178) | nie je Asset; Überschneidung **W-IV** · **gesehen 16.12.** (M §9.2: Gleichlauf/Termintage beschrieben, K-Frage ungeprüft) | mittel als Risiko | in F1, mit W-IV |
| | K32 | **Energie → Mining** | teure Energie und fallender Kurs drücken den Minerertrag → Verkäufe, Abschalten | P | BTC · Spot Kern | Hashrate frei (blockchain.com, mempool), Energie FRED | ✓ | nie | gering — wenige Zyklen, Folklore | A |
| | K34 | **Treasury-Firmen und Indizes** | fällt der Börsenwert von BTC-Haltern unter den Bestand, kaufen sie nicht mehr oder verkaufen; **am 30.11. streicht MSCI Strategy und Metaplanet** | H | BTC · Risiko/Fakt | Bestände öffentlich — freie Quelle zu prüfen | ⚠️ M | nie | gering, wenige Ereignisse | Recherche zuerst |
| **F2 Börsen-Ereignisse je Asset** | K8 | **Launchpool/HODLer/Megadrop** | Empfänger verkaufen nach Verteilung und Listing → Angebotsdruck in den ersten Wochen | P/H | Spot Einstieg · Hebel Long · **Meide** | Ankündigungen ✓; Blindteil nur **vor 2024** (Katalog ab 11/2019, Tageskurse ab 2019) | ✓ | verwandt, **gesehen**: C2-c Binance-Listing Median −16,9 % (ab 2024), junge Werte −73 % auf 365 T, Alter F8 in B4, Reife E-139; Launchpool eigens nie | gering–mittel — Folklore, fast Teilmenge von C2-c: gemessen wird nur der **Zuwachs über C2-c** | **F** |
| | K36 | **Upbit-Warnhinweis** (유의종목) | koreanische Kleinanleger verkaufen, oft folgt das Delisting | H/P | Spot · Ausstieg/Meide | Upbit-Archiv ✓ | ✓ | nie (gemessen nur Upbit-**Listings**, B3) | **mittel** | in F2 |
| | K37 | **Liquiditätsschwund vor Monitoring** | Binance prüft die Liquidität; fällt der Umsatz dauerhaft unter die eigene Gewohnheit, droht Monitoring/Delisting | H | Spot · Ausstieg/Meide (Frühstufe vor W-XV) | Stundenkurse, eingestellte Werte, Ankündigungen ✓ | ✓ selbstbezogen | nie; Gegenpol 2.704 (geringe Liquidität war bei REGEL0 günstig) | mittel | in F2 |
| | K9 | **Margin-Aufnahme/-Entfernung** | Margin erlaubt Leerverkauf und Hebel → Druck; Entfernung oft Vorstufe zum Delisting | H | Spot · Ausstieg/Meide | Ankündigungen ✓ | ✓ | nie (Margin-Delisting in Katalog 161, E-1, W-XV) | gering–mittel | in F2 |
| | K10 | **Seed Tag gesetzt/entfernt, Drift danach** | Kennzeichen „hohes Risiko“; der Markt verarbeitet es langsam | H/L | Spot · Führung | Ankündigungen ✓ | ✓ | nie; Monitoring-Drift ist W-XV | gering | in F2 |
| | K11 | **Wallet-Sperre** | Ein-/Auszahlung gestoppt → Abgleich zwischen Börsen gesperrt → Überdehnung | P | Hebel · Einstieg/Ausstieg | Ankündigungen ✓ | ✓ | nie; verwandt W-II Preisabstand (trägt nicht) | gering | in F2 |
| | K19 | **Binance-Listing eines gehaltenen Werts** | wie B3 (Upbit-Listing schadet) | P/L | Spot · Ausstieg | ⚠️ Kurse **vor** dem Listing fehlen (CoinGecko frei nur 365 T) → andere Börsen, **W-XVII** | ✓ | verwandt B3 E-103, C2-c (danach) | mittel, aber Daten fehlen | erst W-XVII |
| | K43 | **Spot-ETF-Antrag oder -Start je Altcoin** | neue Nachfrage über Fonds; der Antrag als Erwartung, der Start als „verkaufe die Nachricht“ | P | Spot · Führung · Ereignis | SEC EDGAR (`api/sec_edgar.py`) frei | ✓ | nie | gering, wenige Fälle | in F2 |
| **F3 Hebel-Aufbau stündlich** | K1 | **OI-Einbruch mit Kursrutsch** | Zwangsschließungen → Überschießen → Rückkehr | P | Hebel · Einstieg Long | OI + Stundenkurse ✓ (Messung); am NB live | ✓ selbstbezogen | verwandt: A2 (OI 24 h, Fall 6/24 h, Kapitulation — nicht gewählt); Liquidationen geben laut Literatur kein Vorlaufsignal | gering–mittel | **A** |
| | K2 | **OI-Aufbau mit Kurs und hohem Premium** | gehebelte Longs gestapelt → anfällig | P | Hebel · Meide/Ausstieg | ✓ | ✓ | **Stundenform von `oi_aenderung`** (trägt als Sperre H20, nicht H5), 2.665, 2.660, 2.675 — gesehen | gering | in F3 |
| | K38 | **die übrigen Quadranten** Kurs × OI | Kurs steigt bei fallendem OI (Shorts decken ein, schwache Fortsetzung) · Kurs fällt bei steigendem OI (neue Shorts, Treibstoff für einen Squeeze) | P | Hebel · Einstieg/Meide | ✓ | ✓ | nie als Quadranten | gering–mittel | in F3 |
| | K39 | **Bargeld- oder Hebel-getriebener Anstieg** | steigt der Kurs bei niedrigem Premium, kaufen Bargeldkäufer; bei hohem Premium und OI-Aufbau kauft Hebel, der wieder abgebaut werden muss | P/H | Hebel · Einstieg/Meide | Premium, OI, Käufervolumen ✓ | ✓ | verwandt 2.665 (Premium), A2 N-a (Premium trägt nicht) | gering–mittel | in F3 |
| **F4 Funding-Mechanik** | K3 | **Funding am Deckel** | Ausgleich über Funding endet, Premium läuft frei | H | Hebel · Meide/Ausstieg | Abrechnungsverlauf (Download); Deckel nur aktuell frei | ✓ | verwandt: `funding` (trägt, Nachweisgrenze), 2.665 (Funding Vortag ≥ P95 als Sperre hält), 2.666, `funding_extrem`, A2 N-f | gering | **A** |
| | K4 | **Funding-Intervall umgestellt** | die Börse verkürzt das Intervall, wenn Funding am Deckel klebt → meldet selbst Überfüllung | H | Hebel · Meide/Ausstieg | aus den Abrechnungszeitstempeln ablesbar (Download) | ✓ | nie | unbekannt, wenige Fälle | in F4 |
| | K5 | **Funding-Abrechnungsstunde** | bei hohem Funding schließen Longs vor der Abrechnung | P | Hebel · Ausstieg | Download | R1: wie CPI/FOMC (O52, E-178) ist die Stunde **Ausführungszeit**, das Signal die Funding-Höhe | nie; Sessionseffekte am 26.10. aus der Literatur verworfen | gering | in F4 |
| **F5 Fluss-Struktur** | K6 | **Absorption** | starker Verkaufsüberhang der Taker, der Kurs fällt nicht → passive Käufer nehmen auf | P | Hebel/Spot · Einstieg | Käufervolumen ✓ | ✓ | verwandt 2.665 (Käuferanteil 1/6/24 h begleitet die Bewegung, U-förmig), A2 N-g | gering | **A** |
| | K7 | **Größe je Abschluss** | große Abschlüsse = große Akteure; viele kleine bei fallender Größe = später Zulauf der Kleinanleger (Meide) — nur mit Käuferanteil zusammen | P/H | Spot/Hebel · Einstieg/Meide | `fluss.trades` ✓ | ✓ | nie (Wale G16 mit Sweeps: auf Altcoins nicht trennbar; `volumenschub`) | gering | in F5 |
| **F6 Meideseite Spot** | K16 | **wohin das B4-Abgebaute geht** | Kern, Bargeld oder Rest des Korbs | H | Spot Alt · Führung | ✓ | ✓ | nie — aber durch die Drift vorgezeichnet (Altcoins verlieren gegen BTC in jeder Epoche außer E1, E-107) | gering | **S** |
| | K17 | **B4 früher erkennen** | Abrutschen laufend statt am Stichtag → Kaufsperre | H | Spot Alt · Meide | ✓ | ✓ | nie — B4-Merkmale ändern sich langsam; A3 kauft ohnehin nur oben (E-102) | gering | S |
| | K18 | **Geltung nach Streuung** | Querschnittsregeln wirken nur, wenn Altcoins auseinanderlaufen | L | Spot Alt · Führung | ✓ | ⚠️ Z: Zustandsschalter ohne Umkehr (E-107: 0 von 24) | nie | gering | S |
| **Einzeln** | K23 | **Long-only-Paarrückkehr** | ein Wert fällt ohne Nachricht stark gegen seine Gruppe | L | Hebel · Einstieg | ✓ | ✓ | verwandt: ohne Short bleibt nur Rotation = Querschnittsauswahl (gemessen, 26.10.), 2.601 | gering | A |
| | K24 | **Kern-Rebalancing im Band** | BTC/ETH zurück auf Zielanteil, wenn die Abweichung ein Band verlässt | L | Spot Kern · Führung | ✓ | ✓ | vorgesehen, nie gemessen (Konzept 27.10.); Mehrrendite in der Literatur nicht belegt (Recherche 22.10. M3); Grid brutto kaum Rückkehr (E-127) | gering | S |
| | K33 | **Wochenend-Schocks** | Krypto ist am Wochenende der **einzige offene Markt** — politische Schocks (Zölle) werden zuerst dort gehandelt; Montag bestätigt oder korrigiert der Aktienmarkt | H | Hebel · je Asset | Ereigniszeiten (GDELT erst nach dem Scheideweg, E-177; Nachrichten 2025–26 ✓) | Ereignis, nicht Takt | nie | gering–mittel | F |
| | K15 | **00:00-UTC-Spanne klären** | Effekt oder Artefakt? Kandidat für das Artefakt: Tagesmerkmale wechseln um 00:00 UTC und binden Episoden an diese Stunde (2.666) | H | Prüfidee | ✓ | — | offen (2.635, K1-Wirkungskurven §11c) | Klärung | S |

**Weitergereicht:** K20 B1-Mitnahme auf den Hebel → **W-XII** · K26 Gleichlauf-Sprung und K31 Entschuldungsphase als Risiko →
**W-IV** · K35 „Gold führt BTC“ → nur **Dashboard-Fakt** (K10-Vorprüfung: Bezug gebrochen, ein Zyklus) · K21 Drift nach Ankündigungen
→ in K10 und W-XV · K27 Jahresend-Verkäufe: nicht messbar (≈ 7 Jahreswechsel ab 2019).

**E3 nur aufgeführt:** K28 Regelbaum über Zustände, maschinell — nur mit eigener Voranalyse (Prüfteil, Zahl der Versuche vorab
begrenzt).

### 20.3 Liquidität (Nutzervorgabe 28.11.)

**Nutzer 28.11.:** *„bitte die Liquidität nicht vergessen aktuell haben wir ein Liquditätsproblem - also du musst auch selbst bewerten
was wir benötigen nicht nur meine Vorgaben für die Planung heranziehen.“*

**Zwei Bedeutungen, die das Projekt getrennt hält:**

| | was | gemessen |
|---|---|---|
| **Geld-Liquidität** (Makro) | Netto-Liquidität der Fed (Bilanz − Treasury-Konto − Reverse Repo, K2), Geldmenge M2 (K1), Finanzierungsbedingungen NFCI (K7) | Makro-Umfeld 14.10.: **Netto-Liquidität kurz war der beste Kanal** — BTC 90 T +28 % (p 0,006), Altkorb gegen BTC +23 % (p 0,010), als **einziger** Kanal mit gleichem Vorzeichen in allen Zielen und Epochen; trotzdem **nicht entscheidbar** (Auflösung: ≈ drei Zyklen). Nachmessung ab 10/2027 vorgemerkt. Läuft als **Fakt** (K2 auf der Statusseite) |
| **Markt-Liquidität** (je Asset) | Umsatz, Orderbuchtiefe, Spanne | `amihud` trägt nicht; W-VIII Auswahl nach Liquidität je Tag trägt nicht (E-184); W-II Orderbuch trägt nicht; 2.704: geringe Liquidität war bei REGEL0 sogar günstig |

**Die Lage heute** (Recherche 28.11., nur Sekundärquellen, ungeprüft gegen H.4.1): Bankreserven ≈ 3,0 Bio. USD, Repo-Aufschläge zuletzt
enger, die Fed hat ihre reserve-erhöhenden Käufe vom 16.11. bis 11.12. **ausgesetzt**, Abflüsse ins Treasury-Konto an Abrechnungstagen;
die Repo-Fazilität kaum genutzt. ➤ Im **Geldmarkt** ist akuter Stress damit nicht belegt; die Knappheit zeigt sich in den
**Risikomärkten** — Zinserhöhung, starker Dollar, ETF-Abflüsse, Risikoabbau über alle Assetklassen (§20.1). Den eigenen Stand von K2
zeigt die Statusseite am NB; am Desktop fehlt der FRED-Schlüssel (Probelauf 28.11. mit Wegwerfpfad, kein Seiteneffekt).

| Fam. | Nr | Idee | Mechanismus | Herk. | Zelle | Daten | Regeln | Stand | Aussicht | Tiefe |
|---|---|---|---|---|---|---|---|---|---|---|
| F1 | K40 | **Liquiditäts-Empfindlichkeit je Asset** (Zeile in §20.2) | ob die **vorher** geschätzte Empfindlichkeit je Asset die **spätere** Bewegung ordnet, wenn K2 dreht | H/L | Spot Alt · Führung/Meide · Dashboard | FRED (frei, Schlüssel am NB) | ⚠️ F-B, M (wie K29) | nie | als Signal gering–mittel (wenige K2-Wenden), als Information hoch | **F** |
| F6 | K41 | **Stress-Liquidität je Asset** | in einer Abwärtsphase fallen Werte mit dünnem Handel stärker und erholen sich langsamer | L | Spot Alt · Meide/Führung | Umsatz, Spanne ✓ | ⚠️ Z: bedingt auf eine Stressphase = Zustandsschalter, lohnt nur bei **Umkehr** | verwandt `amihud`, W-VIII, 2.704 (dort umgekehrt) | gering–mittel | A |

### 20.4 Erwogen und nicht aufgenommen

| Idee | Grund |
|---|---|
| K13 Wochenend-Rückkehr, K14 CME-Lücke | am 22.10./26.10. verworfen (Literatur widersprüchlich, „ohne seriöse Methode“, R1) |
| K22 Momentum-Absturz als B4-Pause | falsche Annahme: B4 ist kein Momentum (Tiefe, Tage seit dem Hoch, Alter) |
| K25 Strukturbruch je Asset | nur Fakt (R4), kein Mechanismus für eine Richtung |
| Watchlist-Ordnung als Filter für REGEL0-Einstiege | R3: beim Hebel keine Auswahl aus einem Asset-Rang |
| Halving, Zyklusphase als Auslöser | R1, E-132 |
| Short-Strategien | L2 zurückgestellt (E-189) |
| Alpha-Aufnahme vor dem Binance-Listing | vor dem Listing keine Kurse |
| bezahlte Quellen | Regel *nur kostenfrei* (E-195) |
| das LLM als Erfinder im Rückspiel | gemessen trennt es nicht (G7), kontaminiert |

### 20.5 Lesart — wo Recherche, Analyse und Messung sich lohnen

Gemessen werden darf alles; die **Umsetzung** bleibt an E-169 gebunden (Spot erst, wenn der Hebel trägt). Deshalb je Strang:

| Strang | Rang | Familie | Warum | Tiefe |
|---|---|---|---|---|
| **1 Hebel** | 1 | **F3 Hebel-Aufbau stündlich** | Vorrang des Strangs; eigene Mechanismen (Quadranten, Bargeld- oder Hebel-Anstieg); aber die Tagesform ist gesehen, die Literatur gibt Liquidationen kein Vorlaufsignal | A |
| | 2 | **K42 + K31 als Risiko**, zusammen mit **W-IV** | die Frage, die die heutige Phase stellt: Risiko an Zinsterminen und in einer gemeinsamen Abwärtsbewegung | A |
| | 3 | F4 Funding-Mechanik, F5 Fluss-Struktur | eigen, aber nahe an Gemessenem, das nicht trug | A |
| **2 Spot** | 1 | **F2 Börsen-Ereignisse** (vor allem K36 Upbit-Warnhinweis, K37 Liquiditätsschwund vor Monitoring) | Mechanismen mit **Zwangs- oder Strukturverkäufern**, viele Ereignisse je Asset, **Meideseite** — dort trägt bisher etwas (B3 ist ein Ereignis dieser Art); nie gemessen | **F** |
| | 2 | **F1 Marktphase je Asset** (K29, K40, K30) | als **Signal** schwach (Zeit nur aus dem Treiber), als **Information und Risiko** stark — und genau das braucht das Mindestziel | **F** |
| | 3 | F6, Einzelne | Aussicht gering; als Schnellprüfung möglich | S/A |

⚠️ **Ehrlich:** Keine Idee hat eine **belegte** gute Aussicht. Am besten begründet sind **Meide- und Ausstiegsregeln** (F2) und
**Information über das Risiko** (F1, K42) — nicht ein neuer Einstieg. Die Aussicht ist meine Einschätzung **vor** jedem Datenblick; bei
P-Ideen ist sie durch mein Vorwissen gefärbt.

**Für das Mindestziel (E-197):** Das **Phasenbild über alle Assetklassen** (Treiber, Liquidität, Gleichlauf, Empfindlichkeit der
gehaltenen Werte) ist als **Fakt** sofort ein Baustein für W-I Stufe A/B, als LLM-Aufbereitung für Stufe C — ohne Messung. Signale
**für Gold, Öl oder Tech selbst** wären Strang 3 (offen bis Krypto trägt, E-169).

### 20.6 Was wir aus meiner Sicht brauchen — über die Vorgaben hinaus

| # | Bedarf | Warum | Folge für den Plan |
|---|---|---|---|
| **1** | **Das Mindestziel zuerst liefern** | W-I Stufe A ist seit 24.11. fällig und ungebaut. In einer Phase, in der fast alles gemeinsam fällt, ist ein **Phasenbild** — Liquidität, Treiber, Gleichlauf, Empfindlichkeit der gehaltenen Werte — das Nützlichste, was das System kurzfristig geben kann, und es braucht **keine** Messung | Stufe A **parallel** zu W-XVIII, nicht danach |
| **2** | **Eine versiegelte Prüfzeit ab jetzt** | Alles bis heute ist gesehen — vom Projekt und von mir. Ohne eine Zeit, die **niemand** für Ideen oder Feinschliff benutzt, bleibt jeder W-XVIII-Befund Rückschau. Vorschlag: Daten ab einem Stichtag (z. B. 01.12.2026) nur für den **einen** bestätigenden Test, technisch wie eine Sperrdatei | kostet nur Disziplin; eine Aussage nach Messnorm frühestens nach ≈ 300 Tagen — als **Bestätigung**, nicht als Lösung (Nutzer 18.10.) |
| **3** | ~~Jetzt sammeln, was rückwärts verschwindet~~ **berichtigt 28.11. (§23 Fakt 1): OI und Long/Short liegen im Binance-Archiv ab 2021 — die Begründung entfällt; rückwärts verschwinden nur Umlaufmenge (365 T), RSS, Liquidationen** | Binance liefert OI und Long-/Short-Verhältnisse nur ≈ 30 Tage rückwirkend; Käufervolumen und Abschlüsse liegen am NB nicht als Historie. Jeder Monat ohne Sammlung ist **für immer** weg — für F3/F5, für die versiegelte Prüfzeit und für W-XVI | ein Sammler am NB (eigenes Ja, NB-Bündel), unabhängig vom Grundsatz |
| **4** | **Risiko vor Ertrag in dieser Phase** | REGEL0 löst Long-Einstiege in einem Markt aus, der gemeinsam fällt; der Schutz ist die ATR. W-IV (Risikobremse), K42 und K31 beantworten genau die Frage, die die Phase stellt | W-IV im Grundsatz **hoch** gewichten |
| **5** | **Fokus: höchstens zwei Forschungsvorhaben gleichzeitig** | jede Idee kostet Holm-Spielraum und Aufmerksamkeit; dreißig halb geprüfte Ideen sind schlechter als zwei gründlich geprüfte | je Strang die Nr. 1 zuerst (F3 Hebel, F2 Spot), F1 als Information ins Mindestziel |
| **6** | **Ein Kandidat für den Haltepunkt** (E-197) — ⚠️ **berichtigt 28.11. (§23):** nicht „auf der versiegelten Prüfzeit“ (das wäre ein Tor ab Herbst 2027, Zwei-Jahres-Regel); Halt und Umsetzung hängen an Messungen auf vorhandenen Daten | ein Halt, der an Ergebnissen hängt statt an einem Datum: *nach den beiden ersten Vorhaben (F3, F2) auf der versiegelten Prüfzeit* — trägt keines, folgt die Ursachenanalyse | zur Erarbeitung im Grundsatz, nicht festgelegt |

⚠️ Bedarf 2 und 3 verlangen **Geduld**: ein bestätigender Test auf der versiegelten Zeit ist frühestens im Herbst 2027 möglich. Das ist
nach deinem Wort vom 18.10. **keine Lösung** — es ist die **Absicherung**, dass das, was wir vorher auf gesehenen Daten finden, nicht
Rückschau ist.

**Quellen der Recherche 28.11.:** [Admiral Markets](https://admiralmarkets.com/analytics/traders-blog/why-is-silver-going-down-november-2026) ·
[Rio Times](https://www.riotimesonline.com/gold-silver-precious-metals-friday-november-27-2026/) ·
[originalpricing](https://originalpricing.com/gold-price-november-2026/) ·
[Bloomberg](https://www.bloomberg.com/news/newsletters/2026-11-25/the-us-stock-selloff-is-unravelling-the-ai-trade-s-circular-deals) ·
[Schwab](https://www.schwab.com/learn/story/market-volatility) ·
[Business Recorder](https://www.brecorder.com/news/40450784/nasdaq-sinks-as-ai-rout-fresh-trump-tariffs-spook-wall-st) ·
[CNBC](https://www.cnbc.com/2026/11/25/nvidia-ai-stock-tech-selloff.html) ·
[crypto.news](https://crypto.news/altcoins-lose-408b-memecoins-bitcoin-price-decline/) ·
[FinScans](https://finscans.com/news/2026/11/25/bitcoin-slips-below-59000-as-altcoins-lead-8-market-decline) ·
[cryptonews.net](https://cryptonews.net/news/analytics/33792714/) ·
[Trading Economics Brent](https://tradingeconomics.com/commodity/brent-crude-oil) ·
[FRED DCOILBRENTEU](https://fred.stlouisfed.org/series/DCOILBRENTEU) ·
[Kotak Neo](https://www.kotakneo.com/news/commodities/oil-price-today-24-november-2026-brent-falls-below-90-us-iran-talks-supply-risks/) ·
[Euronews 30.04.](https://www.euronews.com/business/2026/04/30/oil-temporarily-surges-above-126-per-barrel-as-us-iran-conflict-seemingly-intensifies) ·
[Webull SOX](https://www.webull.com/news/15939186383319040) ·
[247wallst](https://247wallst.com/investing/2026/11/03/the-nasdaq-100-is-now-officially-in-a-correction/) ·
[The Block MSCI](https://theblock.co/news/markets/2026-11-11-strategy-metaplanet-lose-msci-index-membership-november-reshuffle-438437) ·
[Fox Business Fed 16.09.](https://www.foxbusiness.com/economy/federal-reserve-interest-rate-decision-september-16-2026) ·
[Federal Reserve 16.09.](https://federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm)

**Quellen Liquidität:** [Market Architect](https://marketarchitectcapitalresearch.substack.com/p/the-next-repo-spike-wont-look-like) ·
[Au79 14.11.](https://martyau79.substack.com/p/14nov2026-traditional-markets-and) ·
[Au79 11.11.](https://martyau79.substack.com/p/11nov2026-traditional-markets-and) ·
[Au79 07.11.](https://martyau79.substack.com/p/07nov2026-traditional-markets-and)

### 20.7 Nachträge aus N (07.12.2026, nichts gemessen — K44 schon an den Daten angesehen, §27.13 f; Form verkürzt)

| # | Idee | Kern | Zelle | Daten | Stand |
|---|---|---|---|---|---|
| K44 | **Kanal (Nachbau aus dem Nutzerbild)** | Kurs ÷ einfacher 550-Tage-Schnitt, Bänder ÷ 1,5 und ÷ 2; an den Bärenmarkt-Tiefs 2015/2018/2022 beschreibend 0,39–0,45 | Spot Kern · Einstieg (Boden) | Kurs ✓ (am NB fehlen 50 T) | Messkandidat, E-229; Beschreibung §27.14; 2026 kein Test |
| K45 | **Kapitulationszählung** | k von n verfügbaren Marken (Umsatz, Funding, Breite, Fear & Greed) am Zehntel der eigenen Geschichte, neben dem Sturz in der Zone | Spot Kern · Einstieg (Bestätigung) | Umsatz ab 2017, F&G ab 2018, Funding ab 2019, Breite ab 2020 | sichtbar, sperrt nichts bis vorwärts belegt, E-229; §27.14 |

## 21. Teilentscheid REGEL0 am Scheideweg (Vorabfestlegung §3.4), im Detail (28.11.2026, nichts entschieden)

**Weg:** eigene Durchsicht (Vorabfestlegung Scheideweg §1, §3.2–§3.4; E-136, E-138, E-139, E-140, E-141, E-169, E-170 F-B, E-197;
`Voranalyse_REGEL0_Robustheit_24_10.md`; `agent/regel0_mail.py`, `regel0_stundenlauf.py`, `hebelfuehrung.py`, `betriebslage.py`;
`Basisinfos/regel0_betrieb.yaml`) · **Gegenprüfung:** zweite Instanz an Code und Quellen → **acht Sachfehler, die Empfehlung kippt**:
(1) mein Bündel-Argument drehte E-138 um — das Plus der REGEL0 entsteht **gerade** an Tagen mit vielen Signalen; (2) *jede Mail eine
Handlung* stützt R-a (Belegstufe offen nennen, trotzdem als Handlung); (3) R-b mit der Phase zu begründen wäre selbst ein Deckel aus
der Marktlage (F-B); (4) bei R-b geht mehr verloren als gesagt; (5) die Zahl der Signale je Tag zeigt die Statusseite schon; (6) einen
Schalter je Asset **gibt es** (GUI); (7) R-a+ ist großteils schon da und im Kern Option A von E-140; (8) die Regelfrage war zu eng
gelesen. Kernstellen an der Quelle nachgelesen (Robustheit, Tabelle *Signale am Tag*, Memory *jede Mail eine Handlung*,
`regel0_mail.versende`, `regel0_stundenlauf._hebel_schalter`), alles eingearbeitet.

**Warum jetzt:** Die Vorabfestlegung legt fest: *„Vorschlag: R-a in Fall 1. In Fall 4 wird R-a gegen R-b neu vorgelegt.“* Fall 4 liegt
seit 17.11. vor; vorgelegt wurde es noch nicht.

**Was über REGEL0 feststeht:**

| | |
|---|---|
| Messung | **kein belegter Vorsprung** (E-139): nicht robust gegen den Datenbeginn (0 von 6, aus der vorab festgelegten **Je-Tag**-Bedingung; je Handel wäre es 6 von 6, E-141); Geltungsbereich Menge *bestand*; das Plus entsteht allein aus der Reife-Regel; je Tag auch in der Referenz −0,24 %; 2020-07 bis 2022-12 kein Einstieg (E-136) |
| Wann sie gewinnt | **nur an marktweiten Signaltagen**: 21–60 Signale +0,31 %, über 60 +0,76 % je Handel; an ruhigen Tagen −1,97 % (1–5) bzw. −0,50 % (6–20) (Robustheit, Tabelle *Signale am Tag*) |
| Beiträge auf den Einstiegen | M1: 0 von 9 trägt (M1 §7); finales LLM trennt nicht (G7 Stufe 3); LLM-Prüfblock trennt nicht, eher verkehrt (N5) |
| Betrieb | Oktober gegen die Drift −0,08 % (M0 D3, 29 Tage, Auskunft); Vorwärtszeile seit 25.10. ≈ 2 Blöcke, KEIN BEFUND |
| Mail heute | Betreff *„REGEL0 Hebel LONG … Einstieg …“*; Vorbehalt *„NICHT robust …“* in der Zeile **Beleg** (seit 26.10.); LLM-Prüfblock; als Fakt Makro K1–K9, Lagebild mit Netto-Liquidität, Termine im Handelsfenster, Ankündigungen, Verwässerung |
| Nutzer 25.10. (E-140) | *„also mit regel0 welche wir für hebel benötigen ist nicht geeignet und gemessen, hier bleibt nur vorerst alles so zu belassen“* — C (unverändert) statt A (Fakt-Zeile) oder B (Mails aus) |

**Was seit dem 25.10. neu ist:** über **REGEL0 selbst** nichts außer M0 D3 (so schon §3.4). Neu ist **Fall 4**: auch alles, was sie
verbessern sollte, trägt nicht (LLM, Sichten, Charttechnik, Trendfilter, Liquidität, Preisabstand, Orderbuch). Die **Marktphase**
(§20.1) ist **kein** Argument in diesem Entscheid — weder dafür noch dagegen: sie als Grund zu nehmen wäre ein Deckel aus der Marktlage
(F-B, E-170).

**Was bei R-b verloren ginge und was bliebe** (Code nachgelesen):

| verloren | bleibt |
|---|---|
| das Protokoll des **LLM-Prüfblocks** (läuft nur für gemailte Signale) — E-197 hat ihn gerade behalten, Ablösung stufenweise über W-I C | die Rechnung, `regel0_signale.db`, die Vorwärtszeile E-138 |
| die M0-Arme „gemailt“ und „deine Hebel-Trades“, der Zuwachs der Menge a von M-St3 | H15 Hebelführung (`hebelfuehrung_aktiv`) |
| Korrektur-, 24-h- und 72-h-Erinnerungsmails | Statusseite mit der Zahl der Signale je Tag (gibt es schon) |
| die Fakten in der Mail (Makro, Termine, Ankündigungen, Verwässerung) zum Zeitpunkt des Signals | Ankündigungs-Protokoll (eigener Job), `asset_lage` |

**Die Möglichkeiten:**

| | Was | Auswirkung | Haken |
|---|---|---|---|
| **1** | **R-a, mit Wiedervorlage im Grundsatz**: unverändert, die Frage kommt im Grundsatzentscheid wieder, wenn feststeht, ob W-XII, W-XIV, W-XV auf REGEL0 aufbauen | Betrieb wie heute; Protokolle und Messarme laufen weiter; nichts zu bauen | ein Handlungsaufruf ohne belegten Vorsprung bleibt — mit offen genannter Belegstufe |
| **2** | **R-a+**: der Vorbehalt rückt in den Betreff und an den Anfang; neu dazu nur die Phase über alle Assetklassen und der nächste Zinstermin außerhalb des Handelsfensters | du siehst beim Öffnen, was belegt ist | im Kern **Option A von E-140** (am 25.10. nicht gewählt); Makro, Lagebild und Termine stehen schon drin; Bau, Beispiel der Ausgabe vorab, Desktop-Nachweis, NB-Bündel |
| **3** | **R-b**: Signalmails aus, Rechnung und Protokoll laufen weiter | kein Handlungsaufruf ohne Beleg | verliert, was oben steht; **Bau** (Schalter in `versende`, eigener Vermerk statt „verpasst“, Entscheid über den Prüfblock im Schatten, Prüfstand, NB-Kontrolle, NB-Bündel); ⚠️ **Regelfrage zuerst** (unten) |
| **4** | **R-c**: REGEL0 ganz aus | Messstand und Vorwärtszeilen enden | nicht ohne Umbau: am Nachlader (stündlich, NB) hängen Kursdateien, `asset_lage`, Kursreaktion, Ereignisse, Indikator-Chart, Ankündigungen, Statusseite; die Hebelführung liest die Haltedauer |

**Jederzeit möglich, ohne Bau:** der **Hebel-Schalter je Asset** in der GUI (`hebel_pruefung_erlaubt`) — Mails gehen nur für Assets mit
Schalter an; sofort umkehrbar. Nebenwirkung: diese Assets fehlen in der Statusseiten-Liste und im M0-Arm „gemailt“. Das ist **deine**
Bedienung, kein Systementscheid.

**Die Regelfrage zu R-b** (nur, wenn du R-b willst — dann als **eigene** Entscheidung zuerst): Der Gesamtplan sagt *„eine Änderung an
**Signalen** (z. B. REGEL0, Hebel, Spot) geht erst an den NB, wenn alles am Desktop gebaut und nachgewiesen ist“* (E-169). **Wörtlich**
ist Abschalten eine Änderung → R-b erst nach der ganzen Kette. **Nach dem Zweck** (keine ungeprüften neuen Signale) fügt Abschalten
keines hinzu → R-b nach Desktop-Nachweis des Schalters. §3.4 lässt das offen.

**Empfehlung: 1 — R-a mit Wiedervorlage im Grundsatz.** Über REGEL0 selbst ist seit deinem Entscheid vom 25.10. nichts Neues bekannt;
die Mail nennt die Belegstufe offen, wie es die Mail-Regel verlangt; R-b kostet Protokolle, die E-197 gerade behalten hat, und liefe
nach dem Wortlaut der Regel erst nach der ganzen Kette. Ob REGEL0 bleibt, hängt sinnvoll am Grundsatz: W-XII (Ziel/Stop gepaart),
W-XIV (je Klasse) und W-XV (Ereignis-Ausstieg) könnten auf ihr aufbauen. ⚠️ Das ist eine Entscheidung über den **Betrieb des
Systems**, keine Anlageberatung; was du mit deinen Positionen tust, entscheidest du.

**Teilentscheid, Frage (28.11. vorgelegt):** 1 R-a mit Wiedervorlage · 2 R-a+ · 3 R-b (Regelfrage zuerst) · 4 R-c.

**Entschieden E-199** (Nutzer 28.11.: *„ok bin mir nihct sicher - also 1. Wiedervorlage“*): **R-a unverändert, Wiedervorlage im
Grundsatzentscheid** — mit der Nutzermeinung: *ohne „REGEL0-Führung“ (wann anwenden) ist sie als Signal zu riskant bzw. wirkungslos;
verbessern oder durch ein anderes System ersetzen.* Fakten zur Frage „wann“ in E-199 — **berichtigt 28.11.:** der Verlauf *je mehr Signale am Tag,
desto besser* hält in **beiden** Fassungen, nur die absolute Höhe nicht; gegen die Drift ungemessen → offene, messbare Spur.

## 22. Nutzervorgabe 28.11.: Marktlage außerhalb Krypto — Auftrag (nichts entschieden)

**Nutzer 28.11.:** *„Warum nicht aus der Marktlage?- genau das ist m.E. der Fehler du musst die neue Information selbst suchen bzw.
analysieren - ich verstehe hier unter Marklage nicht Krypto - sondern alles andere, was entzieht BTC liqudität und kursanstiege, was ist
2025 und 2026 passiert dass der Markt heute so ist, welche politische, finanziellen, wirtschaftlichen Faktoren pushen Krypto und BTC und
welche drücken und dies brauchen wir nicht nur für 24h sondern bei Hebel kurzfristig und bei spot über längere Zeitäume z.b. aktuell btc
Bärenmarkt - wie lange kann man kaufen, wie weit fällt btc noch und wann und wie lange braucht btc bis zum nächsten ATH auf basis der
aktuellen und zukünftigen Datenlage.“*

**Gegenprüfung** (mit §23): drei Sachfehler im ersten Entwurf — nur die **Netto-Liquidität** (nicht auch der Dollar) hatte überall
dasselbe Vorzeichen; der **Indikator-Atlas E-135** (23.10.) fehlte, obwohl du damals fast dasselbe verlangt hast; **E-133** fehlte als
stärkster Beleg. Eingearbeitet.

| | |
|---|---|
| **Was schon gemessen ist** | **Makro-Umfeld** (Spot §51, 14.10.): 0 von 60 — Grund **Auflösung** (≈ drei BTC-Zyklen; *„mehr Kanäle helfen nicht, nur mehr Zeit“*); einziger Kanal mit gleichem Vorzeichen in allen Zielen und Epochen: **Netto-Liquidität kurz**; Dollar kurz Zweitkandidat nur auf BTC 90 T. **Indikator-Atlas E-135** (23.10., dein Auftrag *Geldausweitung, Rezession, Dauer des Bullenmarkts, „aktuelle Lage gesondert messen und recherchieren“*): **kein Makrokanal läuft den BTC-Wenden voraus** (T1); T4 Recherche zur damaligen Lage. **E-133**: selbst ein **Orakel** (perfekte Kenntnis der langsamen Lage) bestand die Positivkontrolle nicht (Rang 0,92–0,94) — der stärkste Beleg, dass es an der **Auflösung** liegt, nicht an fehlender Wirkung. **E-134** Marktphasen (6 übergeordnete, 86 Wendepunkte) und **E-132 §6** Zyklus-Statistik — die vorhandene Basis für die Bärenmarkt-Fragen |
| **Mein Fehler** | Ich habe F-B (E-170) und die Vorgabe vom 25.09. wie eine **Denksperre** benutzt. F-B sperrt die **Anwendung**, nicht die Messung (E-196), und ist selbst mit der Auflösung begründet (E-133/E-151). Die Vorgabe vom 25.09. weist den Marktzustand der Frage **„ob und wie viel“** zu — weil ein Marktzustand keine Assets **trennt** —, sie verbietet ihn nicht. Ein Auflösungsproblem ist ein **Lösungsproblem** |
| **Der Auftrag** | (1) **Ursachen 2025/2026** selbst recherchieren und ordnen: was hat BTC Liquidität und Anstieg entzogen, was hat getrieben (Fed, Liquidität, Dollar, Politik/Zölle/Krieg, Energie, Aktien/KI, Edelmetalle, Fonds- und Treasury-Flüsse). (2) **je Horizont**: Hebel kurzfristig, Spot über Monate und Zyklus. (3) **Bärenmarkt**: wie lange, wie tief, wie lange bis zum nächsten Rekord — als Rückblick-Statistik und Szenario mit ehrlicher Fallzahl, auf Basis von E-132/E-134 |
| **Was anders sein muss als E-135** | E-135 fragte nach **Vorlauf vor den Wenden** (wenige Fälle). Lösungswege: **Ereignisse** statt Phasen (FOMC/CPI, Liquiditätswenden — viele Fälle); **lange Historien und andere Assetklassen** (Gold, Nasdaq, Öl, Dollar seit Jahrzehnten) für den **Mechanismus**; **Querschnitt je Asset** (F1) für die Frage „welche“; **Szenarien** statt Punktprognose. `agent/krypto/makro_analog.py` (Analog-Monate seit 1946/1962, laufender Altbestands-Job, nie gemessen) liefert für BTC **bewusst kein Aggregat** — drei Zyklen wären „Pseudo-Statistik“; aggregiert wird nur der S&P 500 |
| **Zu entscheiden** | F-B (E-170, *kein Deckel aus Markt oder Makro* — für die **Anwendung**) und E-132 (*Zyklus nie Auslöser*) gelten, bis du sie änderst. Die Voranalyse legt vor, welche Änderung nötig wäre und mit welcher Auswirkung — als eigene Entscheidung |
| **Laufende Datenlage** | das **Phasenbild als Fakt** (Dashboard, Mail) nutzt die laufenden Daten — das ist Betrieb; **Regeln oder Szenario-Modelle aus Daten ab dem Stichtag zu entwickeln** wäre durch die Prüfzeit (§23) gesperrt |
| **Keine Anlageberatung** | „wie lange kann man kaufen“ beantworte ich als **Statistik und Szenario**, nicht als Empfehlung; die Entscheidung bleibt bei dir |

**Nachtrag 28.11. — Prüffrage des Nutzers:** *„hast du den Immobilienmarkt auch berücksichtigt?“* — **Nein.** Weder im Katalog §20
noch hier. Mit ihm fehlten weitere Treiber, die je **Ereignis** (viele Fälle, Termine bekannt) statt je Phase messbar wären; sie gehören
in die Voranalyse W-XIX:

| Treiber | Mechanismus zu Krypto | freie Daten (zu prüfen) |
|---|---|---|
| **Immobilien** | Hypothekenzins folgt der 10-J-Rendite; Gewerbeimmobilien-Kredite belasten Regionalbanken (Bankenstress 2023); Chinas Immobilienkrise → Stützung durch die PBoC → Liquidität | FRED: Case-Shiller, Baubeginne, 30-J-Hypothekenzins (wöchentlich), Kreditausfälle; REIT-Index (Yahoo); China 70-Städte-Preise (NBS) |
| **Yen-Carry-Trade** | billiges Yen-Geld finanziert Risikoanlagen; steigt der Yen oder der BoJ-Zins, wird abgebaut — Krypto fällt mit (Beispiel August 2024) | USD/JPY, BoJ-Termine, Japan-Renditen |
| **Treasury-Finanzierung** | Quartals-Refinanzierung (QRA), Steuertermine (April), Treasury-Konto → Bankreserven → Liquidität | Treasury/FRED (WTREGEN schon in K2), Termine öffentlich |
| **Bankenstress** | Einlagenabfluss, Notfazilitäten → BTC als Gegenpol oder mit abgestraft | FRED (Fed-Fazilitäten), Bankindex (Yahoo) |
| **Stablecoins als T-Bill-Nachfrager** | Stablecoin-Wachstum = Nachfrage nach kurzen US-Anleihen und Krypto-Liquidität zugleich | Stablecoin-Reihen (vorhanden, lückig) |

Selbstkritik zur Rückmeldung *„fast nichts Neues“*: Der Katalog §20 ordnete überwiegend **bekannte** Mechanismen; die
assetklassen-übergreifenden Ketten (Immobilien → Banken → Liquidität, Yen → Carry → Krypto, Treasury → Reserven) fehlten. Die
Voranalyse W-XIX setzt dort an — je **Ereignis** messbar, nicht je Zyklus.

**Einordnung:** neuer Weg **W-XIX „Marktlage außerhalb Krypto“**; die Voranalyse (Recherche 2025/2026, Zyklus-Statistik auf E-132/E-134,
Lösungswege, F-B-Frage) kommt **vor** dem Grundsatz und stützt zugleich das Mindestziel (Phasenbild).

## 23. Versiegelte Prüfzeit (§20.6 Bedarf 2), im Detail (28.11.2026, nichts entschieden)

**Weg:** eigene Durchsicht (§19.2, §20.6; `messnorm.py` Block max(15 T, 3 × H), Blöcke = Tage ÷ Block, < 20 kein Befund; R-R11;
CLAUDE.md *Prüfungen ohne Seiteneffekt, Bedingung im Helfer, Aufzählung veraltet*; Befund 2.528 *Riegel nur am Messleser*; Memory
*ein Schutz, den niemand ausführt, ist keiner*, *2-Jahres-Lösung keine Option*, *bestehendes Schema zuerst*) · **Gegenprüfung:** zweite
Instanz, Datenbanken nur Schema/Höchstdatum gelesen → **acht Sachfehler**: OI und Long/Short **verschwinden nicht** (Archiv ab 2021,
`hole_terminmarkt_historie.py`); am Desktop liegen Daten **bis 02.11.** (G7-Kurskopie), nicht nur bis 01.10.; W-II reichte nur bis
29.10.; „Querschnitt hilft“ widerspricht der Messnorm (Blöcke zählen Tage, nicht Assets); der Riegel an Hole-Funktionen hätte den
**Betrieb stillgelegt** (2.528); „≈ 1 Tag“ und „am Desktop heute nichts“ nicht haltbar — Daten nach dem Stichtag kommen regelmäßig
herüber (NB-Kopien für M0, NB-Export, G7-Kurskopien). Dazu laufende Vorwärtsmessungen, R-R11, die Zwei-Jahres-Regel beim Haltepunkt,
fehlende Möglichkeiten. Kernstellen nachgeprüft (`hole_terminmarkt_historie.py`, 2.528, G7-Kurskopie bis 2026-11-02 06:00), alles
eingearbeitet.

**Wozu:** Alles bis heute ist gesehen — vom Projekt und von mir (Wissensstand bis etwa Mitte 2026, Recherche 28.11. über den November).
Eine Regel, die auf gesehenen Daten entsteht und dort geprüft wird, bleibt **Rückschau**. Die Prüfzeit ist ein Zeitraum, den **niemand**
zum Erfinden, Einstellen oder Auswählen benutzt — nur für den **einen** bestätigenden Test einer vorab festgelegten Regel.

**Was „versiegelt“ heißt — und was nicht:**

| erlaubt | nicht erlaubt |
|---|---|
| Betrieb mit allen neuen Daten (REGEL0, Spot B1/B3/B4, Hebelführung, Mails, Statusseite, Dashboard, Phasenbild) | eine **neue** Regel oder ein Szenario-Modell auf Daten ab Stichtag entwickeln, einstellen oder auswählen |
| du und ich sehen den Markt, lesen Nachrichten | ein Messleser lädt Daten ab Stichtag **ohne** committete Vorabfestlegung |
| eine vor ihrem Test committete Regel **einmal** auf der Prüfzeit messen (Holm über alle Prüfzeit-Tests) | dieselbe Regel nachstellen und erneut messen |
| Messungen auf gesehenen Daten gehen weiter — mit Rückschau-Vorbehalt | — |

**Die Fakten, die die Form bestimmen:**

1. **Fast alles lässt sich später holen.** Kerzen (REST gilt, Archiv teils abgeschnitten) und **OI samt Long/Short-Verhältnissen** liegen
   im Binance-Archiv rückwirkend ab 2021 (5 Minuten). **Rückwärts verschwinden** nur: CoinGecko-Umlaufmenge (365 T, E-108),
   RSS-Meldungen, Liquidationen (nur Websocket); DefiLlama und FRED werden **nachträglich revidiert** (FRED-Stände nur über ALFRED). ➤ Die
   Prüfzeit muss also fast nichts sammeln, nur **nicht ansehen**. ⚠️ Damit **entfällt** die Begründung des Sammlers in §20.6 Bedarf 3
   (*„OI nur 30 Tage“* war falsch — der Fehler steht auch in §20 Datenlage und W8).
2. **Daten nach dem Stichtag kommen regelmäßig auf den Desktop**: NB-Kopie `regel0_signale.db` für M0, NB-Export, G7-Kurskopien (die
   jüngste reicht bis 02.11.). Ein Riegel ist also **bald** nötig, nicht erst „irgendwann“.
3. **Die Zeit bis zur Aussage hängt allein an den Tagen**: Blöcke = Tage ÷ max(15 T, 3 × H) — **mehr Assets bringen keine Blöcke**.
   Hebel (H ≤ 5 T): ≥ 300 Tage → frühestens **Herbst 2027**. Spot-Einstieg H = 20 T: Block 60 T → ≈ **3,3 Jahre**. Spot H = 90 T: ≈ **15
   Jahre**. ➤ Für Spot ist die Prüfzeit **keine** praktikable Bestätigung.
4. **Laufende Vorwärtsmessungen kollidieren:** M0/F-A zeigt REGEL0-Ergebnisse täglich in der Mail; dazu E-108 Verwässerung (10/2027),
   Makro-Nachmessung (10/2027), K-1/A4-Schatten, W-XVI. ➤ **REGEL0-nahe Regeln** (E-199 Äste a/b, K-b marktweite Tage) sind auf der
   Prüfzeit **nicht blind**. Je Messung vorab: ausgenommen oder Freigabe.
5. **Horizont am Rand:** ein Einstieg vor dem Stichtag braucht Daten bis Anker + H → getrennt festlegen: **Anker** vor dem Stichtag
   gehören zur alten Zeit, **Kurse danach** dürfen nur für deren Ausgang gelesen werden.

**Was ein Fehlschlag bedeutet (R-R11):** Die Prüfzeit ist eine **andere Epoche**. Ein Fehlschlag dort **widerruft** keinen registrierten
Befund, er begrenzt seinen **Geltungsbereich** — vorab so festzulegen. Grundgesamtheit wie in der Messbasis: Archiv plus REST,
**einschließlich eingestellter Paare** — nie die NB-Betriebskopie (398 statt 517 Symbole). Die **W-XI-Reserve** (SOL, Q4 F2/B2, Q5 je Wert)
endet an einem festen Datum vor dem Stichtag und wird nicht doppelt verbraucht.

**Zwei-Jahres-Regel (Nutzer 18.10.):** Die Prüfzeit ist **Absicherung, keine Lösung** — aber nur, solange **nichts auf sie wartet**.
⚠️ Mein Haltepunkt-Kandidat in §20.6 Bedarf 6 (*„auf der versiegelten Prüfzeit“*) hätte genau das getan: ein Tor ab Herbst 2027. **Berichtigt:**
Haltepunkt und Umsetzung hängen an den Messungen auf den vorhandenen Daten; die Prüfzeit bestätigt später.

**Der Stichtag — warum nicht früher:** Der Oktober ist gemessen (M0 D3 bis 31.10., G7 Stufe 1 bis Oktober), der November teilweise
(M0 D1 mit Kopie vom 07.11., G7-Kurskopie bis 02.11.) und von mir am 28.11. recherchiert. **01.12.2026 00:00 UTC** ist der früheste
saubere Stichtag.

**Der Riegel — auf der Datenebene, nach bestehendem Muster:**

| Teil | Muster | Aufwand |
|---|---|---|
| **Inventur-Prüfung**: ein Suite-Paket **durchsucht** alle `*.db` am Desktop nach Höchstdatum ≥ Stichtag ohne Marke → rot (sucht statt aufzuzählen, Prüfregel 4) | wie die Standard-DB-Prüfung | Stunden |
| **Datenmarke** `_pruefzeit`: Daten ab Stichtag nur in markierten Dateien; die **Messleser** brechen darauf ab, außer eine Freigabe nennt Regel und Commit der Vorabfestlegung | `_nur_betrieb` / `_nur_messbasis` (Riegel nur am Messleser, 2.528) | Tage — `lade_reihen_aus_db` in 35 Dateien, 169 Skripte öffnen SQLite direkt |
| **Genau einmal** je Regel | `MESSUNG_GELAUFEN.txt` (Tor 1), Sperrdatei `w2_quelle.py` | gering |
| **nie** an Hole-Wegen oder am NB | 2.528: ein Riegel an beiden legte den Betrieb still | — |

**Möglichkeiten:**

| | Was | Auswirkung |
|---|---|---|
| **1** | **Stichtag 01.12.2026 für alle Stränge jetzt festlegen** (Commit vor dem Stichtag) **und die Inventur-Prüfung sofort bauen**; Datenmarke und Leser-Riegel vor der ersten Messung auf der Prüfzeit | die Prüfzeit beginnt sauber und ist vom ersten Tag an **überwacht** (die Suite meldet jede unmarkierte Datei danach); Bau: Stunden, eigenes Ja |
| **2** | wie 1, aber **nur für den Hebel** | ehrlich zu Fakt 3 (Spot bräuchte Jahre); Spot-Regeln bleiben Rückschau oder brauchen einen anderen Prüfteil (unbenutzte Familien auf 2020–23) |
| **3** | **rollierend je Regel**: jede Regel prüft auf der Zeit **ab dem Commit ihrer eigenen** Vorabfestlegung; kein gemeinsamer Stichtag | einfacher (kein Siegel über Monate), aber jede Regel verliert die Zeit zwischen heute und ihrem Commit |
| **4** | Stichtag nur als **Vereinbarung** (Commit), kein Bau | billig, aber Daten nach dem Stichtag kommen ohnehin auf den Desktop — *ein Schutz, den niemand ausführt, ist keiner* |
| **5** | **keine** Prüfzeit | jeder neue Befund bleibt Rückschau, auch aus W-XVIII und W-XIX |

**Empfehlung: 1.** Der Stichtag ist in drei Tagen nicht mehr sauber zu setzen; die Inventur kostet Stunden und macht ihn prüfbar; die
Datenmarke braucht es erst vor der ersten Messung. Für **Spot** ist die Prüfzeit nach Fakt 3 eine Ergänzung, keine Bestätigung — das
spricht für **2**, wenn du den Aufwand auf den Hebel begrenzen willst.

**Prüfzeit, Frage (28.11. vorgelegt):** 1 Stichtag für alle + Inventur jetzt · 2 nur Hebel · 3 rollierend je Regel · 4 nur Vereinbarung · 5 keine.

**Entschieden E-200** (Nutzer 28.11.: *„ja 1.“*, nach Klärung A/B *„Ja, so eintragen“*): **Stichtag 01.12.2026 für alle Stränge**,
**Inventur sofort**, Datenmarke und Leser-Riegel vor der ersten Messung; **A** Entwicklung auf verblindeten Daten mit Kontaminationsprobe;
**B** Bewährung im Betrieb (Erwartungsband, Stoppkriterium, monatliche Zwischenstände, Zwischenbilanz Mitte 2027) statt Wartefrist.

## 24. W-XVII erweitert: YouTube-Transkripte ausgewählter Kanäle — Weg über Google, kostenfrei, erprobt (28.11.2026, nichts entschieden)

**Nutzer 28.11.:** *„youtube vorerst selektive Kanäle mit dem Vorteil dass mehrere Informatinen gesammelt vorhanden sind sowie prüfe ob
wir wenn wir ab sofort sammeln (Welcher kostenfreier weg?) diese einfach historisieren am Notebook (text, speicherplatz?) bzw. die Frage ist
ob wir die quelldaten noch benötigen?“* — und: *„der RSS ohne Inhalt ist m.E. kein Wert also brauchen wir Transkripte den Inhalt. Was ist
das problem und wie können wir es legal umschiffen damit es stabil funktioniert - u.U. recherchieren? ALSO folgende Kanäle sehe ich in der
engeren Wahl - Benjamin Cowen (btc) dann Finanzmarktwelt.de , Balthasar Becker.“* (Becker: *„https://www.youtube.com/@balthasarbecker“*)

**Weg:** Recherche (Gemini-Dokumentation und -Bedingungen, YouTube-Bedingungen und Data API, Berichte 2025/26) und **Proben am Desktop**
(28.11., Schlüssel 2; nichts im Projekt geschrieben; YouTube-Einwilligung im eingebauten Browser **abgelehnt**, nur die Kanal-ID gelesen)
· **Gegenprüfung:** zweite Instanz an offiziellen Quellen und den Probedateien → **sechs Sachfehler**: Bedingungen verharmlost, RSS als
„offiziell“ und als Archivweg falsch, Kontingent nicht belegt, Wortzahlen uneinheitlich, 98,5 % überdeutet, `captions.download` ungenau.
Dazu belegte Gemini-Ausfälle 2025/26, `finishReason`, Dauer vorab, Shorts/Livestreams, Siegelzeit am Desktop. Alles eingearbeitet.

### 24.1 Das Problem

| | |
|---|---|
| YouTube Data API, Untertitel | `captions.download` verlangt das **Recht, das Video zu bearbeiten** (OAuth) — für fremde Kanäle kein offizieller Transkript-Abruf |
| Inoffizielle Bibliotheken (`youtube-transcript-api`, `yt-dlp`) | die YouTube-Nutzungsbedingungen **untersagen ausdrücklich** den Zugriff mit automatisierten Mitteln (Roboter, Scraper) und das Herunterladen, außer mit schriftlicher Erlaubnis oder soweit das Gesetz es erlaubt. Technisch an Rechenzentrums-Adressen 2026 oft gesperrt; am Heimanschluss liefe es eher — **der tragende Grund dagegen sind die Bedingungen**, nicht die Technik |
| Ton laden und selbst transkribieren | dasselbe Verbot (Herunterladen), dazu am NB zu langsam |
| RSS des Kanals (`feeds/videos.xml`) | von YouTube ausgeliefert, aber **nicht dokumentiert, ohne Zusicherung** (zeitweise 404 seit 12/2025 gemeldet); nur die **letzten 15 Videos** (Becker: 5 Tage); Beschreibung bei Cowen eine Vorlage (immer 1.083 Zeichen) — **kein Inhalt, kein Archiv** |

### 24.2 Der Weg über Google: Video-Funktion der Gemini-API + YouTube Data API

- **Gemini-API, YouTube-Link als Eingabe** — eine Funktion von Google selbst („Video understanding“), Stand **Vorschau**, kostenlos;
  im kostenlosen Kontingent **höchstens 8 Stunden YouTube-Video je Tag**, nur **öffentliche** Videos. Bei niedriger Auflösung ≈ 100 Token
  je Sekunde; Obergrenze je Anfrage ≈ 3 Stunden (1 Mio. Token). Die Gemini-Zusatzbedingungen beschränken das Speichern eigener Ausgaben
  nicht; bei kostenloser Nutzung darf Google Ein- und Ausgaben verwenden (bei öffentlichen Videos unkritisch).
- **YouTube Data API** (offiziell, kostenloser API-Schlüssel, Tageskontingent in Einheiten): `playlistItems.list` liefert die **vollständige**
  Video-Liste eines Kanals (Archiv, keine Lücke bei mehr als 15 Videos), `videos.list` die **Dauer** und ob es ein **Livestream** ist — erst
  damit greift ein Tagesdeckel. Den Schlüssel müsstest **du** in deinem Google-Konto anlegen (Konto-Sache, nicht meine).

**Proben 28.11. (Desktop, Schlüssel 2):**

| Probe | Ergebnis |
|---|---|
| Cowen *„Bitcoin: Dubious Speculation“* (27.11.), `gemini-3.5-flash-lite`, niedrige Auflösung | 3.132 Wörter (nach Leerzeichen), 19 s, ≈ 102.000 Token Eingang ≈ 17 Minuten Video; Anfang und Ende vollständig |
| dasselbe Video mit `gemini-3.5-flash` | 3.138 Wörter (gleich gezählt); **Wortfolge zu 98,5 % gleich** — das belegt **Wiederholbarkeit in derselben Modellfamilie**, nicht **Treue**: gemeinsame Hörfehler oder Auslassungen fielen nicht auf |
| Finanzmarktwelt *„Fed, Zinsen, Kredit …“* (27.11., deutsch) | 3.963 Wörter, 45 s, wörtlich bis zu „äh“ |
| Kanäle | Cowen `UCRvqjQPSeaWn-uEx-w0XOIg` (15 Videos in 16 Tagen) · Finanzmarktwelt `UCsekpwdMv9PBCOftuuKncfw` (15 in 9 Tagen) · Becker `UC0J2k12Zbs_tf-f7WxVhYZg` (15 in 5 Tagen — Shorts zu prüfen) |

**Treue unabhängig prüfen** (vor dem Bau): an einer Stichprobe drei zufällige Minuten **selbst anhören** oder mit dem auf YouTube
angezeigten Transkript von Hand vergleichen — das ist ein Blick von dir, kein automatischer Abruf.

**Last:** ≈ 5,6 Videos je Tag; bei ≈ 20 Minuten ≈ 1,9 Stunden Video — unter 8 Stunden. ⚠️ **Nicht belegt** ist das Kontingent am
**Schlüssel 1** (NB): Google wendet Grenzen je Projekt **und** Modell an und veröffentlicht für `flash-lite` keine Werte; je Video fallen
100.000–360.000 Token an — Token je Minute und die Zählung der 8 Stunden sind **vor** dem Bau am Schlüssel zu belegen (Regel *Kontingent je
Modell belegen*). Belegt ist nur: `flash-lite` ≥ 480 Aufrufe/Tag am Schlüssel 2.

### 24.3 Am NB sammeln und historisieren — Speicher und Quelldaten

| | |
|---|---|
| Speicher | Proben 16–25 KB Text je Video → ≈ 6 Videos/Tag ≈ 45 MB im Jahr, komprimiert ≈ 15 MB — vernachlässigbar |
| Quelldaten behalten? | **Ja.** (1) **Nachrechenbarkeit** (R-R11): Auswertungen ändern sich mit Prompt und Modell; (2) **Stand zum Zeitpunkt**: Videos werden gelöscht oder geändert — nur die eigene Sammlung zeigt, was damals gesagt wurde; (3) die versiegelte Prüfzeit (E-200) braucht genau diese Daten unberührt |
| Form | eigene Datei (nie die Produktions-DB): je Video Kanal, Titel, **veröffentlicht** (UTC, aus `published`, nicht `updated`), **geholt**, Dauer, Livestream ja/nein, Transkript (komprimiert), Modell, Prompt-Prüfsumme, Token, `finishReason` |
| Archiv | über die Data API vollständig auflistbar und mit Gemini nachholbar (Cowen seit 2019, Wochen bei 8 Stunden/Tag). ⚠️ **Überlebensverzerrt**: gelöschte Videos fehlen — genau der Mangel, den die laufende Sammlung vermeidet. Transkribieren ist von der Kontamination nicht betroffen, das **Auswerten** schon |

### 24.4 Was der Sammler können muss (Belege 2025/26)

- **Fremd-Transkript erkennen:** Von 12/2025 bis etwa 08/2026 waren junge Videos über die Gemini-API teils nicht abrufbar, mit leeren
  Antworten und **teils Transkripten eines fremden Videos** → prüfen, ob Titel und Inhalt zusammenpassen; bei Fehlern später wiederholen.
- **`finishReason` auswerten:** `MAX_TOKENS` = abgeschnitten (lange deutsche Videos, ≈ 200 Wörter/Minute), `RECITATION` = blockiert.
- **Vorher filtern** (Data API): Dauer, Livestreams (laufend/angekündigt), Shorts, Mitgliedervideos (nicht öffentlich → schlagen fehl).
- **Tagesdeckel** und nächtlicher Lauf — der Schlüssel teilt sich den Topf mit dem LLM-Prüfblock am NB.

### 24.5 Grenzen

- **Vorschau-Funktion:** Google kann sie ändern; fällt sie weg, bleibt die Liste (Data API), Transkripte lassen sich nachholen, solange die
  Videos online sind. Ein bezahlter Weg bleibt ausgeschlossen (Regel *nur kostenfrei*).
- **„Legal“ heißt hier:** der Weg über Googles eigene Schnittstellen statt Umgehung der YouTube-Bedingungen. Speichern ist eine
  Vervielfältigung; für die **eigene, nicht kommerzielle Auswertung** kommen in Österreich vermutlich eigener Gebrauch (§ 42 UrhG) und
  Text- und Data-Mining (§ 42h UrhG) in Frage — das ist **keine Rechtsprüfung**. Nie veröffentlichen oder weitergeben.
- **Wert:** Nachrichten und LLM-Urteile darüber trugen bisher nicht (E-125, L-C, G7). YouTube ist zuerst **Information** für das
  Phasenbild (Mindestziel) und eine **neue Quelle** — Meinungen bestimmter Analysten, rückwirkend messbar —, erst nach Messung ein Beitrag.
- **Siegelzeit (E-200):** am NB Betrieb; jede Datei am Desktop mit Daten ab 01.12. braucht die Marke `_siegelzeit` (auch eine, die der
  Desktop selbst anlegt).

### 24.6 Möglichkeiten

| | Was | Auswirkung |
|---|---|---|
| **1** | **Sammler bauen**: Data API (dein kostenloser Schlüssel) für Liste, Dauer, Filter + Gemini-Transkript + Prüfungen (Fremd-Transkript, `finishReason`), eigene Datei, Tagesdeckel. Vorher: **Kontingent am NB-Schlüssel belegen**, **Treue-Stichprobe** (du hörst drei Minuten an). Desktop zuerst, Prüfstand, dann NB-Bündel mit eigenem Ja; **Archiv** später mit eigener Entscheidung | ab Bau jeden Tag Transkripte der drei Kanäle, historisiert, vollständig gelistet |
| **2** | wie 1, aber **ohne Data-API-Schlüssel** (nur RSS) | kein Konto-Schritt für dich; aber keine Dauer vorab (Deckel nur nachträglich), kein Archiv, Lücke, wenn der Feed ausfällt |
| **3** | wie 1, aber **zuerst nur am Desktop** sammeln | kein NB-Eingriff; Lücken, wenn der Desktop aus ist (über die Data API nachholbar); Datei braucht die Siegelzeit-Marke |
| **4** | zurückstellen bis nach dem Grundsatz | nichts zu bauen; gelöschte Videos gehen verloren |

**Empfehlung: 1.** Der Weg geht über Googles eigene Schnittstellen, ist kostenfrei und erprobt; ohne die Data API fehlen Dauer und Archiv.
Die zwei Vorbedingungen (Kontingent belegt, Treue-Stichprobe) kosten wenig und verhindern, dass wir etwas Unbelegtes in Betrieb nehmen.

**Quellen:** [Gemini Video understanding](https://ai.google.dev/gemini-api/docs/video-understanding) ·
[Gemini Additional Terms](https://ai.google.dev/gemini-api/terms) · [Gemini Rate limits](https://ai.google.dev/gemini-api/docs/rate-limits) ·
[YouTube Nutzungsbedingungen](https://www.youtube.com/t/terms) ·
[captions.download](https://developers.google.com/youtube/v3/docs/captions/download) ·
[Gemini-Forum: junge YouTube-Videos nicht abrufbar](https://discuss.ai.google.dev/t/recent-youtube-videos-inaccessible-via-gemini-3-flash-preview-api/114076) ·
[Gemini-Forum: RSS 404](https://discuss.ai.google.dev/t/youtube-rss-feed-endpoint-returns-404-errors/113379) ·
[Gemini-Forum: RECITATION](https://discuss.ai.google.dev/t/recitation-error-issue-w-audio/57825) ·
[youtube-transcript-api Issue 593](https://github.com/jdepoix/youtube-transcript-api/issues/593)

### 24.7 Nachtrag 28.11. — Schlüssel, Kontingent und Rechtslage (Nutzer: *„ok 1 - den schlüssel und das kontingent solltest du kennen afaik. Das mit der Rechtsprüfung bzw. inhaltlichen Prüfung macht mich unsicher. Das sollte vollständig klar sein bevor wir etwas bauen oder messen. Die Transkripte sind nur für meine Verwendung und sind doch öffenlich für alle nutzer verwendbar das ist mir auch nicht klar wo die abgrenzung hier ist.“*)

**Schlüssel:** Der Gemini-Schlüssel öffnet die YouTube Data API **nicht** (Probe: *„API keys are not supported by this API“*); ein
YouTube-Schlüssel ist im Projekt nicht vorhanden — er wäre in der Google Cloud Console anzulegen (Konto-Schritt des Nutzers).
**Kontingent:** belegt ist `flash-lite` am Desktop-Schlüssel (≥ 480 Aufrufe/Tag; am 28.11. drei Video-Aufrufe mit 102.000–145.000 Token
ohne Abweisung); am **NB-Schlüssel** sind Token je Minute und die Zählung der 8 Stunden **nicht** belegt — der Schlüssel ist dort Betrieb
und am Desktop tabu.

**Die Abgrenzung „öffentlich“ gegen „verwendbar“:**

| | |
|---|---|
| **Öffentlich** heißt | jeder darf das Video **ansehen und anhören** — für den persönlichen, nicht kommerziellen Gebrauch (YouTube-Bedingungen). Das ist eine Erlaubnis zum **Schauen**, nicht zum **Kopieren** |
| **Frei** ist, was du **daraus weißt** | Fakten, Kursziele, Meinungen, Ideen sind nicht geschützt — eine Anlageentscheidung nach einem Video ist völlig frei |
| **Geschützt** ist die **Form** | der **Wortlaut** eines längeren Kommentars ist ein Sprachwerk; ein gespeichertes **Volltranskript** ist eine **Vervielfältigung** und braucht eine Erlaubnis — vom Gesetz oder vom Rechteinhaber |

**Die vier Ebenen** (Recherche an Primärquellen und Gegenprüfung, 28.11.; **keine Rechtsberatung**):

| Ebene | trägt | kritisch | offen |
|---|---|---|---|
| **Urheberrecht AT** | **§ 42h Abs. 6 UrhG**: *jedermann* darf zum **eigenen Gebrauch** vervielfältigen, um automatisiert auszuwerten — ohne Bedingung „nicht kommerziell“ —, bei rechtmäßigem Zugang, solange kein **maschinenlesbarer** Vorbehalt besteht; aufbewahren, solange für die Auswertung nötig. YouTube-robots.txt: kein Vorbehalt | nie weitergeben oder veröffentlichen | ein Vorbehalt der **Kanalbetreiber** selbst; Volltext gegen bloß extrahierte Aussagen; § 42 Abs. 4 („mittelbar kommerziell“) ist die schwächere Stütze; keine österreichische Rechtsprechung (DE: OLG Hamburg 10.12.2025 zu § 44b, nicht rechtskräftig) |
| **YouTube-Bedingungen** | kein eigener Zugriff auf YouTube — **Google** verarbeitet das Video über die Gemini-API | eigenes Scrapen/Herunterladen verboten | ob das Speichern eines von Google erzeugten Transkripts erfasst ist; Reichweite von „soweit gesetzlich zulässig“ |
| **YouTube Data API** | Videoliste, Dauer | Titel, Beschreibungen u. ä. höchstens **30 Tage** speichern (Developer Policies III.E.4), dann auffrischen oder löschen | ob die Pflichten für einen Ein-Personen-Client gelten |
| **Gemini-Bedingungen** | YouTube-Link-Eingabe für öffentliche Videos; Ausgaben gehören dem Nutzer | Fassung 12/2025: *„not for consumer use“*; im EWR *„only Paid Services when making API Clients available to users“* | ⚠️ **betrifft das ganze Projekt**, nicht nur YouTube — Gemini läuft seit Wochen kostenlos (Prüfblock, G7, A1). Ob ein Privatnutzer, der niemandem einen Client bereitstellt, darunter fällt, ist Auslegung; ob die aktuelle Fassung (23.03.2026) beide Sätze wörtlich weiterführt, ist nur von einer Instanz gelesen |

**Was die Unsicherheit beseitigen würde:** (a) **schriftliche Erlaubnis** der drei Kanalbetreiber (Entwurf von mir, senden würdest du);
(b) kurze **anwaltliche Prüfung** (Urheber- und IT-Recht); (c) **Gestaltung**: Data-API-Metadaten nicht dauerhaft speichern, Transkripte nur
intern und zweckgebunden. Ein bezahlter Gemini-Tarif bleibt ausgeschlossen (Regel *nur kostenfrei*).

**Entschieden E-201** (siehe Entscheidungen): Weg 1, aber **kein Bau und keine Messung**, bevor Rechtslage und Treue geklärt sind.

### 24.8 Klärung der vier Ebenen (28.11.2026; Nutzer: *„OK das waren nun mehrere Ebenen und überall offene Fragen - also zu 1. prüfe zuerst ob und wie wir die Verarbeitung unkritisch als lesen oder hören durchführen können. 2. das solltest du prüfen 3. nicht ganz greifbar aber offenbar lösbar 4. Das ist mir nun absolut unklar - bitte erklären bzw. klarstellen - gemini kann doch frei von allen nutzern bzw. konsumenten genutzt werden. Wenn ich das in meiner Lösung nutze bin ich auch einfacher Konsument oder wie ist das zu verstehen - bitte klären.“*)

**Weg:** zwei Recherchen an Primärquellen (RIS/OGH, YouTube-Bedingungen, `robots.txt`, Developer Policies, Gemini-Zusatzbedingungen
samt Archivfassungen, Billing-FAQ, Google-Forum), Kernaussagen selbst gegengeprüft (`robots.txt` abgerufen; Billing-FAQ; Archivfassung
12/2025). **Keine Rechtsberatung.**

⚠️ **Eigener Fehler:** YouTubes `robots.txt` sperrt **`/feeds/videos.xml` für alle Programme** (`User-agent: *`). Meine RSS-Proben am
28.11. (rund ein Dutzend Abrufe) liefen gegen diese Vorgabe; ebenso drei automatische Abrufe der Kanalseiten. Ab sofort **kein RSS** und
kein eigener Abruf von YouTube-Seiten. Lehre: vor jedem automatischen Abruf einer fremden Seite `robots.txt` und Bedingungen prüfen.

| | Frage | Ergebnis |
|---|---|---|
| **1** | Geht es „wie Lesen oder Hören“? | **Ja, mit einer Gestaltung.** Gemini (Google) verarbeitet das Video; zurück kommen **nur Aussagen in eigenen Worten** (Prognose, Begründung, Stimmung, Horizont, Asset) — **kein Wortlaut, kein Ton, kein Bild**. Inhalt, Fakten, Meinungen und Ideen sind **nicht geschützt**, nur die Form (OGH 4 Ob 112/23h „Yesterday“, RS0076830; DE: BGH „Perlentaucher“ I ZR 12/08 — Zusammenfassung in eigenen Worten ist freie Benutzung). Damit **urheberrechtlich klar unkritisch**, solange keine prägenden Formulierungen übernommen werden → Regel im Prompt: keine wörtlichen Zitate über wenige Wörter. **Preis:** kein Volltext zum Nachrechnen — dafür Prompt, Modell und Prüfsumme speichern; neu auswerten lässt sich, solange das Video online ist |
| **2** | YouTube-Bedingungen | Sie verbieten eigenes Kopieren, Herunterladen und **automatisierten Zugriff**; ein Verbot, **Informationen** aus Videos zu speichern oder auszuwerten, steht nicht darin. Über Gemini ruft **Google** das Video ab, nicht du — ein eigener automatisierter Zugriff liegt nicht vor (Auslegung). „Persönlicher, nicht kommerzieller Gebrauch“ ist nicht definiert; private Geldanlage ohne Weitergabe ist eher persönlich (Auslegung). **Die Videoliste** darf nicht per RSS oder Seitenabruf entstehen (`robots.txt`) → nur über die **Data API** |
| **3** | Data API | **Lösbar:** Liste und Dauer über die API; Video-IDs und Titel aus der API **höchstens 30 Tage**, dann **auffrischen** (`videos.list`, 1 Einheit je 50 IDs — prüft zugleich, ob das Video noch online ist) oder löschen (Developer Policies III.E.4.d). Eigene Aussagen aus Gemini sind **keine** API-Daten. Formal verlangt: kurze eigene Nutzungsbedingungen und Datenschutzerklärung (III.A), Audit-Vorbehalt (III.H) — auch für einen Ein-Personen-Client keine Ausnahme. YouTube-Schlüssel: Konto-Schritt des Nutzers |
| **4** | Gemini: Konsument oder Entwickler? | siehe unten — **unklar, betrifft das ganze Projekt** |

**Zu 4, in einfachen Worten:**

| | |
|---|---|
| Zwei Produkte | Die **Gemini-App** (gemini.google.com) ist das **Verbraucherprodukt** — frei für alle, eigene Bedingungen. Die **Gemini-API** mit Schlüssel aus AI Studio ist das **Entwicklerprodukt** — beim Anlegen des Schlüssels gelten die Google-APIs-Bedingungen und die Gemini-Zusatzbedingungen. Wer die API in einem eigenen Programm nutzt, ist vertraglich **Entwickler**, nicht „einfacher Konsument“ |
| Die Klausel seit 18.12.2025 | Die API ist für Entwickler *„for professional or business purposes, not for consumer use“* — **„consumer“ ist nicht definiert**. Ein Programm nur für die **eigene** Geldanlage hat einen **privaten** Zweck — genau das könnte als „consumer use“ gelten. **Unklar, eher heikel** |
| Die EWR-Klausel seit 14.05.2024 | nur bezahlte Dienste, *„when making API Clients available to users“* in EWR/CH/UK — **„users“ ist nicht definiert**; trifft eher den, der sein Programm **anderen** anbietet → bei reiner Eigennutzung **eher nicht** (Auslegung) |
| Was dafür spricht | Google bejaht in der Billing-FAQ ausdrücklich die **kostenlose Nutzung im EWR**; Österreich steht auf der Liste der Regionen; im EWR gelten für das Gratiskontingent die Datenregeln der bezahlten Dienste |
| Was es nicht löst | ein bezahlter Tarif (≥ 10 USD Vorauszahlung) — verstößt gegen *nur kostenfrei* und klärt die Zweck-Frage nicht; Forenantworten — Google gibt dort ausdrücklich keine Rechtsauskunft (Anfrage vom 03.11.2026 ohne Klärung) |
| Reichweite | **alle** kostenlosen Gemini-Nutzungen des Projekts seit Wochen (LLM-Prüfblock am NB, G7, A1) — nicht nur YouTube |
| Klarheit schaffen könnten | eine **schriftliche Anfrage an Google** (Antwort ungewiss) oder eine **anwaltliche Prüfung**; sonst bleibt es eine **bewusste Entscheidung** des Nutzers |

**Quellen:** [RIS UrhG](https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10001848) ·
[OGH 4 Ob 112/23h](https://www.ris.bka.gv.at/Dokumente/Justiz/JJT_20231219_OGH0002_0040OB00112_23H0000_000/JJT_20231219_OGH0002_0040OB00112_23H0000_000.html) ·
[Perlentaucher](https://www.rechtslupe.de/wirtschaftsrecht/perlentaucher-abstracts-auf-der-website-324261) ·
[YouTube-Bedingungen](https://www.youtube.com/t/terms?gl=AT&hl=de) · [YouTube robots.txt](https://www.youtube.com/robots.txt) ·
[Developer Policies](https://developers.google.com/youtube/terms/developer-policies) ·
[Gemini-Zusatzbedingungen](https://aistudio.google.com/docs/terms) ·
[Archiv 12/2025](https://ai.google.dev/gemini-api/terms-archive/terms_12_18_25) ·
[Billing-FAQ](https://ai.google.dev/gemini-api/docs/billing) · [Regionen](https://aistudio.google.com/docs/available-regions) ·
[Google APIs Terms](https://developers.google.com/terms) ·
[Forum 03.11.2026](https://discuss.ai.google.dev/t/request-for-clarification-does-the-not-for-consumer-use-restriction-in-the-gemini-api-terms-prohibit-a-single-individuals-personal-non-commercial-ai-orchestration-tool/197973)

### 24.9 Detailrecherche und Stand schriftlich (28.11.2026; Nutzer: *„ja wie gehen wir damit um - gute Frage aber nur aus meiner Intuition wie kann es sein, dass KI und alles herum durch jeden genutzt wird aber so essentielle Fragestellungen nicht auffindbar sind - gehe zu allen offenen Punkten in die Detailrecherche zur Klärung wenn alle Punkte geklärt sind halte den Stand zu den Wichtigen Punkten schriftlich in einem eigenen Word file fest. Jetzt über einzelanfragen welche u.U. keine Antwort erwarten lassen z.B. an google bringen wenig finde ich - wenn es kritisch sein sollte beenden wir alle Abfragen in der Produktion.“ — dazu: *„bereite gleicheitig deine empfehlungen vor und lösungswege welche keinen aufwand erzeugen“**)

Drei Recherchen an Primärquellen (Gemini-Bedingungen samt Archiv und Recht AT/EU; YouTube-Bedingungen, Data API, robots.txt; die
übrigen KI-Anbieter), Zusammenführung, **unabhängige Gegenprüfung** an den Primärquellen (alle tragenden Aussagen bestätigt; vier
Korrekturen: § 42h deckt nur eine **vorübergehende** Kopie und ist vertraglich nicht geschützt → Volltranskript ROT bis GELB; OpenRouter
schwächer formuliert; ein Zitat belegt; Datenschutz, Altersgrenzen, III.A präzisiert). **Stand schriftlich:**
[`Rechtslage_KI_Dienste_YouTube_28_11.docx`](Rechtslage_KI_Dienste_YouTube_28_11.docx) (6 Seiten: Ampel, YouTube/Urheberrecht,
robots.txt, Data API, Gemini Entwickler/Konsument, Nutzung im Projekt, offene Punkte, Entscheidungen, **Empfehlungen ohne Aufwand**,
Quellen).

**Kern:** kritisch im Sinn von Haftung oder Strafe ist nichts — die schärfste Folge ist eine Sperre des Schlüssels; **klar außerhalb**
der Bedingungen sind **Mistral** (APIs nur für Geschäftskunden) und **xAI**; **Gemini und Groq** („not for consumer use“) bleiben
**unklar**; **Z.ai und OpenRouter** sehen Privatpersonen vor. Geprüft: fällt Gemini aus, läuft die REGEL0-Mail weiter („PRÜFUNG …
nicht verfügbar“). YouTube: Googles Verbraucher-App Gemini fasst Videos offiziell zusammen — der aufwandslose, rechtlich klarste Weg.

### 24.10 Groq, YouTube ohne Data API, Datenquellen (28.11.2026; Nutzer: *„fast - also zuerst die rechtlichen punkte. Der punkt groq betrifft uns doch nicht mehr oder ? 2. laufend die Erneuerung ist mühsam, gibt es brauchbare und nutzbare alternativen dazu also zu dieser api? offenbar ist das ein punkt der zu etwaigen Verpflichtungen führt. Ich als Privatperson habe nicht die Möglichkeiten einer Firma. JA die Datenquellen sollen auch geprüft werden, wir hatten das Thema bereits zu den LLMs und Datenquellen aber nicht so komprimiert.“ — dazu: *„auch gleich deine Empfehlung und Lösungen berücksichtigen“**)

**Groq:** weder im Betrieb noch in laufenden Messungen genutzt; nur als zweiter Weg reserviert (2025 auf gpt-oss, E-194) — betrifft uns
erst, wenn dieser Weg genutzt wird.

**YouTube ohne Data API:** kein sauberer Weg. Podcast-Feed zu Cowen inoffiziell, Feed von finanzmarktwelt.de per robots.txt gesperrt,
YouTube verschickt seit 2020 keine Benachrichtigungs-Mails, Grounding mit Google Search verbietet das Auswerten. Ergänzend: die
Gratis-Newsletter von Becker und Finanzmarktwelt im eigenen Postfach. Bei der Data API läuft die 30-Tage-Auffrischung **automatisch im
Programm**; die einzige Pflicht ist **einmalig** eine kurze öffentliche Seite (Datenschutz, Nutzungsbedingungen). Bau bleibt gesperrt (E-201).

**Datenquellen** (Bedingungen, Lizenzen, robots.txt von ~30 Quellen; Datenendpunkte nicht abgerufen; Gegenprüfung an den
Primärquellen). Regel: dokumentierte offizielle API → deren Bedingungen; undokumentierte Webseiten-Schnittstelle → Webseiten-Bedingungen
und robots.txt. Folge fast überall nur Sperre (Ausnahme DefiLlama Ziffer 14, bis 100.000 USD je Verstoß — regelkonform genutzt).

| Einstufung | Quellen |
|---|---|
| **ROT im Betrieb** | **Yahoo/yfinance** (automatisierter Abruf verboten, robots.txt der Abruf-Hosts sperrt alles) · **Binance-Ankündigungen** `/bapi/` (robots.txt) |
| ROT bis GELB | **CoinGecko** § 6.2 (Speichern/Ableiten verboten außer Caching § 6.1) — betrifft Desktop-Historie **und Betrieb** |
| GELB bis ROT | **FINRA** (ohne Konto über die Webseiten-Schnittstelle) |
| GELB | Binance REST, Binance Vision im Betrieb, Kraken § 11.5, Upbit, Bybit/Coinbase/Deribit (nicht prüfbar), FRED ICE-BofA, DefiLlama, blockchain.com, Eastmoney, Farside |
| GRÜN | OKX § 9.4, Bitpanda (eigener Schlüssel), FRED, EIA, CFTC, EZB, BoJ, SEC (User-Agent-Pflicht), CoinMetrics Community, alternative.me, GDELT, Finnhub, mempool |

**Yahoo im Betrieb** (Code gelesen, Gegenprüfung mit drei Korrekturen eingearbeitet): Momentkurse der 17 Wertpapiere (15 min),
Tageskerzen + Referenzreihen + Kurslücken + Ticker-Gültigkeit (05:30), Fundamentaldaten + ETF-Anteile (06:35), S&P-500-Historie in
makro_analog (06:30), **Zinskurve ^TNX/^IRX in lagebild_reihen (06:40)**, Portfoliowert-Nachladen (bedingt), Screener-Automatik im
NB-GUI (Start + 60 min; **Wert 0 ist eine Dauerschleife, kein Aus**). **Kein Abruf hat einen Schalter.** Die REGEL0-Mail hängt erst
**nach dem E-202-Pull** nicht mehr an Yahoo (bis dahin Leitmärkte, Zinskurve, S&P-Monatsreihe in der Markt-Rolle). Fällt Yahoo nur
weg → tägliche Datenfrische-Alarme (Kursreihe, yfinance, Zinskurve, lange Sicht).

**Ersatz für Wertpapierkurse** (Bedingungen gelesen): Bitpanda eigenes Konto GRÜN (nur gehaltene Titel; Abruf läuft alle 30 min,
Speicherung als Kurs fehlt); Twelve Data Basic GELB eher grün (800/Tag, 3 Märkte, Speichern für interne Nutzung § 2.2(a),
Speicherdauer offen, keine Fundamentaldaten); Tiingo-Gratisstufe ROT (§ 1.6(a) Speicherverbot); Alpha Vantage GELB (25/Tag); Stooq ROT
(robots.txt); FMP/Finnhub-Kurse nicht bewertbar.

**CoinGecko — Korrektur:** der Betrieb hält **nicht** nur 14 Tage. Die NB-Kopie der Umlaufmenge wächst täglich ohne Kürzung (seit 22.09.),
neue Zusatz-Coins mit 365 Tagen (`umlauf_zusatz`), und `refresh_history` legt die CoinGecko-Kurshistorie in der Produktions-DB ab.

**Lösungswege (Empfehlung):**

| # | Punkt | Lösungsweg | Aufwand |
|---|---|---|---|
| 1 | Binance-Ankündigungen | `regel0_betrieb.yaml` `ankuendigung_aktiv: false` (Schalter vorhanden, Job ruft dann nichts ab). Folge: Delisting-Fakt in der Mail und das Vorwärtsprotokoll je Signal (Grundlage W-XV) enden | eine Zeile |
| 2 | Yahoo Stufe 1 | Fundamentaldaten, ETF-Anteile, Screener-Automatik einstellen (Leser ruhen); Zinskurve auf FRED DGS10/T10Y3M (im Code schon angebunden); S&P-500-Historie nach E-202 einstellen; Datenfrische-Grenzen mitziehen | klein (Code) |
| 3 | Yahoo Stufe 2 | Kurse gehaltener Titel aus Bitpanda `/portfolio`, Tageswert fortschreiben; Indizes über FRED; nicht gehaltene Titel über Twelve Data Basic oder nur bei Bestand | mittel (Voranalyse, Bau) |
| 4 | CoinGecko | Aufbewahrung auf ein kurzes Fenster begrenzen (was § 6.1 zulässt, klären), Historie aus CoinMetrics Community bzw. Binance — Voranalyse mit Abdeckungsmessung | mittel |
| 5 | FINRA | abschalten (kleine Codeänderung; liest nur die ruhende Rolle G) oder eigenes Gratiskonto | klein |
| 6/7 | SEC, übrige GELB | unverändert, Limits einhalten, nichts weitergeben | keiner |

1, 2 und 5 passen mit E-202 in **einen** NB-Pull; 3 und 4 je eine Voranalyse. ➤ **Lösungsweg 1 entschieden 28.11. (E-203, Nutzer: *„Ja, abschalten“*).** Stand schriftlich: Rechtslage-Dokument Abschnitte 10–12
(10 Seiten). **Nichts entschieden, nichts gebaut.**

### 24.11 Vorbereitung Wege 2 und 5 — Bestand je Abruf (28.11.2026; Nutzer: *„Ja, vorbereiten“*)

Code gelesen, Gegenprüfung durch eine zweite, unabhängige Instanz (Datei:Zeile belegt), nichts ausgeführt. **Korrektur zu §24.10:**
„7 Abrufe“ sind **7 Einstiege** mit **mindestens 13 Abrufarten** (allein `refresh_aktien_ohlc` 7). **Keiner** hat einen Schalter
(`jit_historie_refresh_aktiv` wirkt nur auf die stillgelegten Pipelines).

| Einstieg | Abruf | laufender fachlicher Leser | Weg |
|---|---|---|---|
| `externe_reihen` 06:35 | ETF-Stückzahl GLD/SLV/UNG (`.info`) | **keiner** (Rolle G, Rollen-Kette aus) | 2 |
| `externe_reihen` 06:35 | Fundamentaldaten 5 Aktien (`.info`, `.calendar`) | **keiner** (Rolle BC, aus) | 2 |
| `externe_reihen` 06:35 | FINRA Leerverkauf 5 Aktien (`api.finra.org`) | **keiner** (Rolle G, aus) | 5 |
| `makro_analog` 06:30 | ^GSPC Vollhistorie → `makro_historie_monat.spx_*` | **keiner** (nur Prüfblock E-202 und Rollen-Kette); FRED-Teil läuft weiter | 2 |
| `lagebild_reihen` 06:40 | ^TNX/^IRX → `macro_snapshot` | **keiner** (nur Prüfblock); dieselben Größen holt `makro_lage` schon von FRED (DGS10, T10Y3M) | 2 |
| GUI-Screener Start + 60 min | `yf.screen` (3 Listen), dazu je nach Thesen Zinskurve/DXY/Indizes/FINRA | nur die GUI-Liste | 2 |
| `refresh_securities_prices` 15 min | Momentkurs 17 Wertpapiere | **ja**: Portfoliowert/Kapital (Rolle K), Bestand-Tab, Statusseite | 3 |
| `refresh_aktien_ohlc` 05:30 | Tageskerzen, SPY, Futures, Hedge-Indizes, Währung, Kurslücken, Ticker-Gültigkeit | **ja** (Portfoliowert); SPY/Futures nur Prüfblock | 3 |
| `portfolio_wert` 06:30 | Nachladen bei fehlendem Tageskurs | **ja** | 3 |
| Server `POST /api/refresh-prices` | wie Momentkurs, nur von Hand | — | 3 |

Nicht im Betrieb (gesperrt): `multi_asset_batch`, Rollen-Umlauf, Marktscan, Kategorie-Jobs, `sichten_quellen`, `lade_messreihen`
(nur Krypto), Krypto-Ersatzweg über yfinance (nicht verdrahtet), `asset_quality` (GUI-Knopf).

**Nebenbefunde:** (1) `yfinance` wird in fünf Modulen beim Laden importiert — eine Deinstallation bricht den App-Start, abgeschaltet wird
an den Aufrufstellen. (2) Die Zinskurve kann still sterben: die Liquiditätszeilen frischen `fetched_at` mit auf, nach 6 Tagen entsteht
nur ein Log-Urteil, keine Mail. (3) Veraltete Wertpapierkurse lösen keine Mail aus (Totalausfall verlangt alle Kurse veraltet) — für
Weg 3 wichtig. (4) `track_api_health("yfinance")` erfasst nicht alle Abrufe; die Statusseite zeigt nur einen Teil.

**Ersatz Zinskurve:** FRED DGS10 entspricht ^TNX, DTB3 (Diskontbasis) liegt näher an ^IRX als DGS3MO; FRED ist rund einen Handelstag
später. Der Upsert überschreibt nur das 120-Tage-Fenster — ohne Vollersatz entstünde ein Quellenbruch in derselben Reihe (R-R11).

**Vorlage:** Bündel „ohne laufenden Leser“ (ETF-Stückzahl, Fundamentaldaten, FINRA, S&P-Historie, Screener-Automatik) je mit
eigenem Schalter aus, Datenfrische und Statusseite zeigen „aus“ statt Alarm; danach die Zinskurve als eigene Entscheidung; Stufe 2
(Kurse) bleibt Weg 3. ➤ **Entschieden 29.11. (E-204, Nutzer: *„Ja, alle fünf aus“*)** — gebaut mit Schalterdatei
`quellen_schalter.yaml`, Paket Quellenschalter; offen: Zinskurve, Weg 3, Weg 4.

### 24.12 Zinskurve ^TNX/^IRX — Leser und Ersatz (29.11.2026; Nutzer: *„erst zinskurve“*)

Code gelesen, Gegenprüfung durch eine zweite, unabhängige Instanz (Datei:Zeile), nichts ausgeführt.

| | Befund |
|---|---|
| **Abruf** | `lagebild_reihen` 06:40 und beim Start → `lade_makro_historie_nach.hole_zinsen` (120 Tage, Yahoo) → `macro_snapshot.rendite_10j_pct/rendite_kurz_pct`; ohne Schalter. Dazu live `api/macro.get_zinskurve` nur für Kategorie-Thesen „Finanzen“ |
| **Leser** | `rollen_eingabe.lade_makro` → Rolle A (Rollen-Kette, aus: `spot_kette_angehalten`) und `regel0_llm.markt_eingabe` (Prüfblock, aus seit E-202: `mail_block`/`schatten` false). `get_zinskurve`: Kategorie-Jobs ruhen (`thesen_pausiert`), offen nur der Screener-Knopf. **Kein laufender fachlicher Leser** |
| **Einzig aktiv** | Datenfrische (Quelle `zinskurve`, 6 Tage) — Überwachung, kein Leser; wer abschaltet, muss sie mitnehmen (sonst Veraltet-Meldung) |
| **Gleiche Größen von FRED** | `makro_lage` holt täglich (06:35) DGS10, T10Y3M, T10Y2Y, DGS2 — Grundlage der Rezessionsampel in der REGEL0-Mail. Gleichwertig, nicht bitgleich (^IRX = 13-Wochen-Satz, T10Y3M = konstante 3 Monate) |

**Nebenbefunde:** (1) `regel0_llm.lade()` fällt bei fehlender oder unlesbarer `regel0_llm.yaml` auf `mail_block: True, schatten: True`
zurück (`regel0_llm.py:44`) — **fail-open**: der stillgelegte Prüfblock liefe dann still wieder an. (2) Beschriftung „10J minus 2J“
(`thesen_view.py:40`, `kategorie_vorschlaege.py:185`), gerechnet wird 10J minus 13W.

**Möglichkeiten:**

| # | Weg | Auswirkung | Aufwand |
|---|---|---|---|
| **1** | **abschalten** (Schalter `yahoo_zinskurve` aus, auch in `get_zinskurve`; Datenfrische „aus“) | Reihe steht ab dem Pull still; kein laufender Leser verliert etwas; kommt ein Leser zurück, nimmt er FRED | klein, Muster E-204 |
| 2 | FRED nur ab jetzt in dieselbe Spalte | Quellenbruch in einer Reihe (R-R11), für keinen Leser | klein bis mittel |
| 3 | FRED ab 2017 voll ersetzen | saubere Reihe, für keinen Leser; Abgleich ^TNX/DGS10, ^IRX/DTB3 nötig | mittel |

**Empfehlung 1** (Kriterium „ohne Aufwand“, kein Leser; vor dem Grundsatz §25 nichts für ruhende Leser bauen). Den Fail-open (1) im
selben Zug schließen: fehlende Datei → Prüfblock aus. ➤ **Entschieden 29.11. (E-205, Nutzer: *„Weg 1 abschalten“*)** — Schalter
`yahoo_zinskurve`, Fail-open geschlossen, Prüfblock nur mit Zinskurvenquelle wieder an; Paket Quellenschalter 30 Prüfungen.

### 24.13 Weg 4: CoinGecko — was der Betrieb holt, speichert und wofür (29.11.2026; Nutzer: *„Ja, Weg 4“*)

**Rechtslage** (API Terms, Stand 05.09.2025, gelesen 29.11.; eigene Lesart, keine Rechtsberatung): § 6.2 verbietet, Daten zu
speichern, zu kopieren oder *„derive from“*, außer wie ausdrücklich erlaubt. Erlaubt ist nur Caching nach § 6.1 mit der Auflage,
den Cache **mindestens alle 24 Stunden** zu erneuern; CoinGecko rät generell davon ab. Die Regeln gelten **unabhängig vom Plan**
(4.1.1), also auch für den kostenfreien Demo-Schlüssel. Pflicht ist die Nennung *„Powered by CoinGecko“* (4.1.3) — sie fehlt heute
in Mail und Statusseite. Eine verbindliche Auskunft gibt nur CoinGecko selbst (Support-Anfrage, 14.10). Historische
Umlaufmengen gibt es bei CoinGecko nur im Enterprise-Plan; wir sammeln sie deshalb selbst — genau das ist das Speichern nach § 6.2.

**Bestand im laufenden Betrieb** (Code gelesen; unabhängig gegengeprüft, beide Wege gleich; Rolle S = entscheidet über eine
Handlungsmail, F = Faktzeile, A = Anzeige):

| # | Datenstrom | Abruf | Speicher | Leser live | Rolle |
|---|---|---|---|---|---|
| A | Momentkurse USD/EUR (`/simple/price`) | `refresh_prices_job`, alle 15 min | `price_cache`, **nie gekürzt** (10.10.: 428.505 Zeilen) | Hebelführung H15: Liquidationsabstand und Warnmail (`positionsfuehrung.kurs_mit_stand`) · B3/B4-Mail Wert in EUR · Statusseite, GUI | **S** · F · A |
| B | Tageshistorie (`market_chart`, 365 T) | `refresh_history_job`, 24 h | `price_history`, **nie gekürzt** | Portfoliowert/Z-3 nur für Lücken — die Börsen-OHLC deckt 41 von 42 Symbolen | S (nur der Rest) |
| C | Freier Umlauf (`/coins/markets`) | `externe_reihen` 06:35, `hole_umlaufmenge_cg.taeglich` | `umlaufmenge_cg.db`, je Tag +1 Punkt, **nie gekürzt** | **Spot B4**: Klassen H/M/S nach Marktwert = Umlauf × Kurs an t, t−1M, t−2M · Verwässerung (90 T) in REGEL0-, B1-, B3-, B4-Mail · Season-Ampel | **S** · F · A |
| C2 | Umlauf-Zusatz (Coins außerhalb Binance) | im selben Job, 365 T beim Erstabruf | `umlaufmenge_zusatz` | nur Verwässerung | F |
| – | BTC-Dominanz, Markets/Trending/ATH/OHLC | alte Kette, Marktscan | — | ruhen | – |
| I | `/search` (ID-Zuordnung) | GUI, Bitpanda-Import, Hebel-Positionsabgleich bei neuem Symbol | Watchlist `coingecko_id` | — | A |

**Nicht betroffen:** die REGEL0-Rechnung (nur Binance-Stunden- und Markpreise); B1 und B3 lösen aus Börsen-OHLC bzw. Upbit aus.

**Was davon gegen § 6 steht:** A und B nur, weil nie gekürzt wird — ein 24-h-Fenster wäre Caching. **C ist der eigentliche Fall:**
B4 braucht den Umlauf von drei Monatsstichtagen, die Verwässerung 90 Tage. Das ist dauerhafte Speicherung und Ableitung.

**Wege je Datenstrom:**

| Strom | Weg | Auswirkung | Aufwand |
|---|---|---|---|
| A | **A1 Kürzen** auf 24 h (jüngster Wert je Symbol bleibt) | erfüllt § 6.1; alle Leser nehmen ohnehin den jüngsten Wert (geprüft: `positionsfuehrung`, `absicherung_fakten`, Statusseite) | klein |
| A | **A2 Bitpanda-Ticker** (GRÜN, kein Schlüssel; REGEL0 nutzt ihn schon) für Kurse, CoinGecko nur noch für Werte ohne Bitpanda-Kurs, gekürzt wie A1 | Liquidationsabstand und Wert in EUR **zu dem Kurs, zu dem du handelst** — fachlich richtiger. Abdeckung der Watchlist am NB nachzuweisen | mittel |
| B | **B1 Abschalten** und `price_history` löschen | Portfoliowert verliert die CoinGecko-Lückenfüllung (1 von 42 Symbolen) | klein |
| B | **B2 Eigene Tagesreihe** aus dem Bitpanda-Kurs für Coins ohne Börsenpaar | die Lücke bleibt geschlossen, ab jetzt, ohne Rückwärtshistorie | klein bis mittel |
| C | **C1 Anfrage an CoinGecko** (schreibst du; Entwurf von mir): private, nicht weitergegebene Speicherung der Umlaufmenge erlauben? Bis zur Antwort bleibt alles, mit Nennung „Powered by CoinGecko“ | löst alles, wenn ja; bis dahin bleibt das Risiko ROT bis GELB bestehen | klein |
| C | **C2 Ersatzquelle** mit erlaubter Speicherung (freie Umlaufmenge) suchen, Bedingungen und Abdeckung am NB prüfen | gleichwertig nur, wenn sie den **freien** Umlauf liefert — CoinMetrics SplyCur ist die Gesamtausgabe (andere Größe, 66 Symbole) | mittel bis groß |
| C | **C3 B4 ohne Umlauf**: Klassen nur nach Umsatz (die Ersatzregel steht schon im Code), Verwässerung entfällt | **Regeländerung an B4** — neu zu messen (R-R9); Verwässerung fällt als Fakt in fünf Mails weg | mittel + Messung |
| C | **C4 Bis P3 lassen**, Risiko ausdrücklich tragen, mit Nennung | nichts bricht; die Frage geht in den Neubau | keiner |

**Empfehlung:**
- **A2**, mit A1 als Rückfall. Das Kürzen allein ist billig. Der Bitpanda-Kurs ist zusätzlich der richtigere für Hebel und Bestand.
- **B1**. Die Lücke betrifft ein Symbol; B2 nur, wenn das Symbol gehalten wird.
- **C1 jetzt**, dazu die Nennung. **C3 nicht jetzt:** eine Regeländerung an einem laufenden Signal ist Arbeit für P2/P3, nicht fürs
  Abschließen. Kommt ein Nein oder keine Antwort, geht C mit C2/C3 in das Zielbild (P2) — nicht als Ad-hoc-Ersatz.

Nichts entschieden, nichts gebaut.

**Nachtrag 29.11. — welche Kursquelle für A2?** (Nutzer: *„grundsätzlich A2 aber warum Bitpanda … gibt es keine bessere und
stabilere Lösung“*, *„du nanntest kurz OKX“*). Je ein Abruf am Desktop, Liste = `price_cache` der Desktop-DB (lesend), am NB nachzuweisen:

| Quelle | Rechtsampel §24.11 | Krypto der Kursliste (42) | Bestand Krypto (24) | Eigenart |
|---|---|---|---|---|
| Bitpanda-Ticker `api.bitpanda.com/v1/ticker` (ohne Schlüssel) | **nicht eigens bewertet** (GRÜN gilt für „eigener Schlüssel“) | **41** (fehlt CANTON) | 23 | EUR direkt, Handelskurs; **alte, abgekündigte Schnittstelle** (2.455-cash-messbar, kein Datum); auf der neuen nicht vorhanden (Probe 401) |
| Bitpanda-Konto `api.public.bitpanda.com/v1/portfolio` (eigener Schlüssel) | GRÜN | nur Gehaltenes | alle | EUR-Wert je Position **auch für Aktien, ETF, Metalle** (2.455) — deckt damit auch Weg 3 für den Portfoliowert |
| OKX `/api/v5/market/tickers` | **GRÜN** (§ 9.4) | 29 | 17 | dokumentiert, schlüssellos, schon im Betrieb (Open Interest); meist USDT, 273 von 503 mit EUR-Paar; nicht der Handelskurs |
| Binance `/api/v3/ticker/price` | GELB | 31 | 17 | USDT; trägt heute die REGEL0-Rechnung |

Keine Börse liefert den freien Umlauf — Strom C bleibt C1/C2. **Folgerung:** Bitpanda in zwei Teilen (Konto für alles Gehaltene,
Ticker für Watchlist und Hebel-Basiswert), **OKX als Rückfall**, CoinGecko nur noch 24-h-Zwischenspeicher für den Rest. Vor dem
Bau zu klären: Bedingungen des schlüssellosen Tickers; ob die neue API einen Kurs-Endpunkt hat. Randbefund für P2: die
REGEL0-Rechnung hängt an Binance REST (GELB); OKX wäre die einzige GRÜNE Börse.

**A2 ausgearbeitet (29.11.; Nutzer: *„ja so ausarbeiten - wichtig ist das bitpanda alles liefert u.U. deckt dies nicht nur krypto
sondern auch die anderen handelbaren assets ab“*).** Live geprüft mit eigenem Schlüssel (nur lesend, ohne Projekt-Import, kein
Schreibzugriff); Bestandsaufnahme unabhängig gegengeprüft (Leser `price_cache`, Laufzeitnutzer der alten Schnittstelle, USD-Bedarf).

- **Neue Schnittstelle liefert alles:** `GET /v1/tickers/{assetId}` (Doku, Stand 09.11.2026) — Kurs in EUR für **jede Klasse**:
  41 von 41 gehaltenen Positionen (Krypto, Aktien, ETF, ETC, Metalle), Stichprobe nicht gehaltener Werte in allen 14 Katalog-Gruppen
  ebenso. Gegenprobe Kurs gegen Positionswert/Menge: 40 von 41 innerhalb 0,1 %, **SPC −16 %** (vor dem Bau klären). Abrufgrenze 50/s
  (Gruppe `read`); Bedarf ~62 Abrufe je 15 min. Zuordnung der Kursliste 55 von 55 (Alias CC, IS0C, VST-US; Mehrdeutige wie ALGO
  Coin/Aktie über die Gruppe).
- **Bedingungen** API Terms 1.2.1 (16.10.2026, gelesen): Marktdatenabruf ist Teil des Dienstes (§ 2.1); verboten nur Überschreiten
  der Grenze, Missbrauch, Umgehen, **Dienste für Dritte** (§ 5.2) — kein Speicherverbot → **GRÜN** für private Nutzung.
  ⚠️ **§ 3.3: jeder Schlüssel gilt höchstens ein Jahr** (bisher: „Hauptschlüssel ohne Ablauf“).
- ⚠️⚠️ **Die alte Schnittstelle `api.bitpanda.com` wird am 31.01.2027 abgeschaltet** (Migrationsleitfaden). Aktiv genutzt:
  REGEL0-Mail `kurse_live` `/v1/ticker` (fällt **still** durch: Mail ohne Zuordnungsprüfung, ohne Kurs EUR) · `hebel_screening_job`
  `/v3/assets` alle 15 min (Neuaufnahme von Hebelsymbolen) · GUI. Nur Rückweg: `bestand_quelle: alt`, `_sync_alt`, Menü
  „Einstandspreise berechnen“. Bestand und Hebel-Abgleich laufen schon über die neue.

**Bauplan (ein Bündel, ein NB-Pull):**

| # | Baustein | Inhalt |
|---|---|---|
| K1 | Abruf | `hole_ticker` in `api/bitpanda_public.py` (Schlüssel, 429, Ampel, Maskierung vorhanden) |
| K2 | Zuordnung | Watchlist → `asset_id` über `bitpanda_katalog` (Tagespuffer), Gruppe nach Assetklasse, `SYMBOL_ALIAS`, bei Mehrdeutigkeit die gehaltene Position; sonst **kein Kurs + Meldung**, nie raten; der Wächter für veraltete Kurse kennt den Fall (kein 15-min-Neustoß) |
| K3 | Kursjob | `refresh_prices_job` holt alle Klassen von Bitpanda; `price_usd` = EUR-Kurs × USD je EUR aus dem Bitpanda-Kurs von USDC; neue Spalte `quelle`. Rückfall Krypto: OKX, dann CoinGecko; Wertpapiere ohne Rückfall (Yahoo ROT) → „veraltet“ sichtbar. Knopf GUI und `/api/refresh-prices` mit |
| K4 | Yahoo-Momentkurse aus | `yahoo_wertpapierkurse` aus, **nach** NB-Nachweis K3 (eigener kleiner Schritt); EURCV-Kopplung entfällt. Wertpapier-Tageskerzen bleiben Weg 3 |
| K5 | Kürzen | `price_cache` auf 24 h, jüngster Wert je Symbol bleibt — **nur am NB** (Desktop-Messskripte lesen die Historie) |
| K6 | REGEL0-Mail | `kurse_live` auf die neue Schnittstelle; Zuordnungsprüfung mit USD aus USDC; Ausfall **mit Logeintrag** statt still |
| K7 | Katalog | `get_listed_assets` liest `bitpanda_katalog` statt `/v3/assets` — eine Stelle, Aufrufer unverändert |
| K8 | Schlüsselablauf | Ablaufdatum aus `/v1/api-keys/current`, Erinnerung 30/7/1 Tag auch für `BITPANDA_API_KEY` |

Nicht jetzt (P1: kein Aufräumen): Rückwege `alt` bleiben bis P3 stehen, ab 31.01.2027 tot. CoinGecko-Kurse danach nur Rückfall;
Strom C (Umlauf) unverändert offen. Prüfung: Suite-Paket mit gestellten Antworten, Wegwerf-DB, Gegenproben je Prüfung; Live-Probe
gegen Wegwerf-DB; NB-Kontrollen (Anteil `quelle=bitpanda`, Zeilenzahl, REGEL0-Abgleich, keine Yahoo-Kursabrufe nach K4).

**Gebaut 29.11. (E-207; Nutzer: *„Ja, so bauen“*):** K1–K3, K6–K8 wie oben; K4 folgt nach dem NB-Nachweis; **K5 gebaut, steht AUS** — die Gegenprüfung fand, dass Messwerkzeuge die NB-Historie in `price_cache` über die NB-Sicherungen lesen; das Löschen ist eine eigene Nutzerentscheidung. Dazu aus der Gegenprüfung: Abbruch nach 3 Netzfehlern, Ersatz-Wechselkurs bis 72 h, Zeitstempel je Abruf, Yahoo wartet auf den laufenden Kursjob, Katalog mit Sperre und fester Reihenfolge. SPC −16 % war Rundung des Positionswerts (0,03 EUR).

**K4 gebaut 30.11. (E-208; Nutzer: *„Ja, K4 bauen“*):** NB-Export 30.11. belegt K3 (64/64 von Bitpanda) und zeigt, dass der Yahoo-Rückfall wegen des Takts nie lief; Yahoo-Momentkurse daher mit eigenem Schalter `yahoo_momentkurse` aus, die Kerzen (`yahoo_wertpapierkurse`) bleiben bis Weg 3.

**K5 Voranalyse 30.11. (Nutzer: *„weiter mit K5“*)** — gemessen an der NB-Sicherung 30.11. 04:00 (nur lesend, Kopie auf D:, danach entfernt):

| Teil von `price_cache` am NB | Zeilen | Zeitraum | Symbole | Bedingungen |
|---|---|---|---|---|
| CoinGecko (vor E-207, `coingecko_id` gesetzt) | 550.509 | 06.07.–29.11. | 48 | § 6.2 Speichern verboten, nur 24-h-Cache (§ 6.1) |
| Yahoo (vor E-207, Wertpapiere) | 183.173 | 10.07.–29.11. | 17 | ROT (automatisierter Abruf verboten) |
| Bitpanda (seit E-207) | 1.919 | ab 29.11. 21:30 | 64 | kein Speicherverbot (API Terms § 5.2) |

Gesamt 735.601 Zeilen, grob 95 MB der 900-MB-Datei; Bitpanda wächst um ~6.100 Zeilen/Tag (~0,8 MB/Tag, ~290 MB/Jahr).
**Leser** (Code, zwei Wege — Textsuche und alle DB-Helfer): im Betrieb lesen **alle nur den jüngsten Wert je Symbol**
(`get_latest_prices`, `positionsfuehrung.kurs_mit_stand`, `absicherung_fakten`, `asset_lage`, `yfinance_krypto_fallback`,
`rollen_eingabe` Kurs/Wechselkurs); einzige Ausnahme `rollen_eingabe` Umschlag (Marktkapitalisierung-Fenster) — stillgelegte
Rollen-Kette, und Bitpanda füllt die Felder ohnehin nicht. **Historie** nutzen nur Desktop-Messwerkzeuge über die NB-Sicherungen:
`phase3_takt`, `phase3_verkauf` (Befunde 2.463, 2.470-verkauf-basislinie — alte Kette), `messe_auswahl_historie`,
`messe_tagewahl_je_symbol`, `messe_verkaufsseite` (Altbestand), `messe_coingecko_gegen_binance` (Norm; Frage CoinGecko gegen
Binance, entfällt mit CoinGecko). Die Suite-Pakete dazu rechnen auf gestellten Daten (kein Bruch). Ersatz für künftige
Messungen: Binance-Stundenkurse (`stundenkurse_alle.db`, 537 Assets) und Tageskerzen (`price_history_ohlc`).
⚠️ **Technisch:** SQLite löscht nicht physisch — gelöschte Zeilen bleiben in freien Seiten und damit in jeder Sicherung, bis sie
überschrieben werden (`secure_delete` am NB aus). Wirkliches Löschen braucht `PRAGMA secure_delete = ON` in der löschenden
Verbindung. Die sieben rotierenden Sicherungen im Austauschordner tragen die Historie noch bis zu sieben Exporte lang.

| Weg | Was | Auswirkung |
|---|---|---|
| **K5-a** | nur Fremddaten mit Speicherverbot kürzen (CoinGecko, Yahoo, jeweils jüngster Wert je Symbol bleibt), Bitpanda und OKX behalten; mit `secure_delete` | Rechtslage CoinGecko/Yahoo bereinigt; eine erlaubte 15-min-Historie zum Handelskurs wächst ab 29.11. (~290 MB/Jahr, Verdichtung später möglich); die Alt-Historie Juli–November ist **unwiderruflich** weg (nach 7 Exporten auch aus den Sicherungen); 2.463/2.470 nicht mehr nachrechenbar |
| **K5-b** | alles auf 24 h (wie gebaut), mit `secure_delete` | wie K5-a, zusätzlich keine eigene Kurshistorie im Betrieb; die Datei bleibt klein |
| **K5-c** | nicht kürzen, bis P3 | nichts geht verloren; der Verstoß gegen CoinGecko § 6.2 und die Yahoo-Bestände bleiben (wachsen nicht mehr, CoinGecko nur noch Rückfall) |
| **K5-d** | Historie vorher am Desktop archivieren, dann kürzen | verschiebt die Speicherung nur auf den Desktop — derselbe Verstoß, daher kein echter Weg |

**Empfehlung K5-a.** Nichts im Betrieb liest die Historie, die betroffenen Befunde gehören zur stillgelegten alten Kette, und für
Messungen gibt es Ersatz. Die Bitpanda-Reihe ist erlaubt und der richtige Kurs; ihr Wachstum ist tragbar und später verdichtbar.
Nichts entschieden, nichts gebaut.

**Entschieden und gebaut 30.11. (E-209; Nutzer: *„K5-a: nur Fremddaten“*):** K5-a mit `secure_delete` und WAL-Checkpoint (Gegenprüfung); Probe gegen eine Wegwerf-Kopie der NB-Sicherung: 729.713 Zeilen in 46 s, jüngster Wert je Symbol unverändert. Wirksam nach dem NB-Pull.

### 24.14 Weg 3: Tageskerzen der Wertpapiere ohne Yahoo (30.11.2026; Nutzer: *„weiter mit G22 Weg 3“*)

**Rechtslage:** Yahoo/yfinance ist ROT (automatisierter Abruf verboten, robots.txt, §24.10). Nach E-208 holt Yahoo noch die
**Tageskerzen** (`refresh_aktien_ohlc` 05:30, Schalter `yahoo_wertpapierkurse`).

**Bitpanda hat keinen Kursverlauf:** die neue Schnittstelle kennt nur den aktuellen Kurs je Asset (`/v1/tickers/{assetId}`) und
`/v1/portfolio-history` (Verlauf des ganzen Depots, nicht je Asset); Docs `docs.public.bitpanda.com` gelesen 30.11.

**Was Yahoo heute holt** (Code, Bestandsaufnahme mit Datei:Zeile): Kerzen der Aktien (immer voll, Währung fest USD), Themen-ETF
(Notierungswährung je Lauf über `fast_info`), SPY-Referenz, Rohstoff-Futures SI/GC/HG/NG (für die Rekonstruktion der ETC OD7x),
Hedge-Indizes ^GSPC/^NDX (für die Rekonstruktion von DBPK/3QSS), Kurslücken (`letzter_handel`), Ticker-Gültigkeit
(`meta.kursangaben_json`); dazu das Nachladen im Portfoliowert-Job.

**Wer das im Betrieb liest:**

| Leser | liest | Folge, wenn Yahoo ohne Ersatz aus wäre |
|---|---|---|
| **Tageswert / Z-3-Index** (`schreibe_tageswert`) | **nur `price_history_ohlc.close`** (EUR direkt, sonst USD × Tages-FX), nie `price_cache` | 4 Tage still fortgeschrieben (0 % Rendite), danach „ohne Kurs“: der Index rechnet die Wertpapiere heraus — **ihre Bewegung fehlt Z-3 dauerhaft**; unter 80 % Abdeckung wird kein Tag geschrieben |
| Statusseite Z-3-Karte | letzte Wertzeile gegen den Portfoliowert aus `price_cache` | ab Tag 5 rot „Symbole ohne Kurs“ |
| Statusseite Hedge-Wirksamkeit | 90 Tage Kerzen der Bestände | still verflacht |
| **Datenfrische** | `MAX(date)` je Wertpapier, SPY, Futures, Hedge-Index; Ticker-Gültigkeit | ab dem 4. Werktag **täglich eine Fehlermail**; nach 5 Handelstagen zusätzlich **Fehlalarm** „Kursangabe tot … Ticker umstellen“ für jeden Wert |
| Spot B1/B3/B4, Season-Ampel, Asset-Lage, GUI, REGEL0 | Krypto bzw. `price_cache` | unberührt |

→ **Abschalten allein ist kein Weg.** Es braucht eine Tagesreihe, die der Tageswert liest.

**Ersatz, der schon läuft:** seit E-207 holt Bitpanda alle 15 min die Kurse **aller 17 Wertpapiere in EUR**, und seit E-209 bleiben
diese Zeilen in `price_cache` (kein Speicherverbot). Daraus lässt sich je Tag eine eigene Kerze bilden (erster, höchster,
niedrigster, letzter Wert des UTC-Tages) — in EUR, zum Handelskurs, ohne Wechselkurs. Für OD7x, DBPK, 3QSS liefert Bitpanda den
echten Kurs, die Rekonstruktion über Futures/Indizes entfällt.

| Weg | Was | Auswirkung |
|---|---|---|
| **W3-a** | **eigene Tageskerzen aus den Bitpanda-Kursen** (`price_history_ohlc`, EUR, Quelle `bitpanda_tag`), dann Yahoo-Kerzen samt SPY, Futures, Hedge-Indizes, Lücken-/Ticker-Abfrage aus; Datenfrische auf die neue Reihe; Rekonstruktionen entfallen | **Yahoo ganz aus dem Betrieb** (G22 ROT erledigt); Portfoliowert und Z-3 zum Handelskurs in EUR; einmaliger kleiner Sprung beim Quellwechsel (Yahoo-Schluss gegen Bitpanda-Tagesende); Reihe beginnt am 30.11. (Montag), davor bleibt Yahoo; Aufwand **mittel** (eine Sitzung, ein NB-Pull) |
| **W3-b** | Twelve Data Basic (Konto und Schlüssel nötig, GELB eher grün, 800/Tag) | echte Börsenkerzen, aber eine **neue fremde Quelle** samt Konto; Speicherdauer in den Bedingungen offen; mehr Aufwand, kein fachlicher Vorteil gegenüber dem Handelskurs |
| **W3-c** | Yahoo-Kerzen bis P3 behalten | nichts zu bauen; der ROT-Abruf bleibt im Betrieb |
| **W3-d** | Yahoo aus ohne Ersatz | Wertpapiere fallen aus dem Z-3-Index, tägliche Datenfrische-Mails, Fehlalarme — **kein Weg** |

⚠️ **Für den Bau zu beachten (W3-a):** (1) Der Tageswert leitet den Tages-Wechselkurs aus Symbolen mit **EUR- und USD-Reihe am
selben Tag** ab — eine Bitpanda-EUR-Kerze neben einer Yahoo-USD-Kerze desselben Titels würde den Wechselkurs verfälschen. Deshalb
kein Parallelbetrieb ohne Ausschluss: die Bitpanda-Kerzen gehen nicht in die Wechselkurs-Ableitung, oder Yahoo endet am selben Tag.
(2) Ein Tag zählt erst, wenn er vorbei ist; fehlende Tage (Ausfall) werden aus `price_cache` nachgeholt, solange die Zeilen da sind.
(3) Wochenende/Feiertag: Bitpanda zeigt dann den letzten Kurs — die Kerze ist flach, das ist richtig. (4) Die alte Yahoo-Historie in
`price_history_ohlc` (vor 30.11.) bleibt stehen; ob sie gelöscht wird, ist eine eigene Frage wie K5.

**Empfehlung W3-a**, Yahoo-Kerzen am Tag der ersten Bitpanda-Kerze aus (kein Parallelbetrieb, wegen (1)); Nachweis wie bei K3/K4 im
NB-Export. Nichts entschieden, nichts gebaut.

**Entschieden und gebaut 30.11. (E-211; Nutzer: *„W3-a: eigene Kerzen“*):** wie oben; aus der Gegenprüfung dazu: Platzhalter-Kerzen (Schnappschuss, Rekonstruktion) werden ersetzt, Datenfrische-Grenze 2 Kalendertage, „Bitpanda-Kurs eingefroren“ als Ersatz der Kursangaben-Wache. Wirksam nach dem NB-Pull.

### 24.15 Strom C: der freie Umlauf von CoinGecko — was ihn braucht, was er braucht, Ersatz (01.12.2026; Nutzer: *„G22 Umlauf CoinGecko“*)

**Ausgangslage** (§24.13): § 6.2 der CoinGecko-Bedingungen verbietet Speichern und Ableiten außer 24-h-Caching (§ 6.1). Der Job
`externe_reihen` (06:35) hängt je Tag einen Wert an `data/umlaufmenge_cg.db` (NB seit 08.09.2026, nie gekürzt); `umlauf_zusatz` holt
für Coins außerhalb Binance beim Erstabruf 365 Tage. Die Nennung *„Powered by CoinGecko“* (4.1.3) fehlt bis heute in Mail und
Statusseite (Suche im Code: kein Treffer).

**Wer liest den Umlauf** (Code gelesen 01.12.):

| Leser | wofür | braucht | Rolle |
|---|---|---|---|
| **Spot B4** (`spot_abbau.Wert.klassen`, läuft seit 14.10.) | Klasse H/M/S nach Marktwert-Rang (Umlauf × Schluss) an t, t−1M, t−2M; ohne Umlauf gilt die Umsatz-Klasse | Umlauf **am Stichtag** (Ersatzregel §48.6 nimmt ihn auch für die Vormonate) | **S** |
| **Verwässerung** (`verwaesserung`, P22) | Umlauf heute gegen vor 90 Tagen, Fünftel in der B4-Klasse; Faktzeile in REGEL0-Signal (*„beim Kauf“*, Nutzer 15.10.), B1, B3, B4 und Statusseite; Ablage `verw_universum` je Stichtag | **90 Tage Reihe** je Coin, täglich (Mails zwischen den Stichtagen lesen den Wert *heute*) | F |
| Dashboard `asset_lage` | Verwässerung als Fakt | wie oben | A (Schalter aus) |
| `turnover`/`umschlag_frei` | nicht im Betrieb (`live_groesse`); `turnover` live rechnet mit Coin Metrics `SplyCur`, nicht CoinGecko | — | — |

**Gemessen 01.12. — wie stark hängt B4 an der gespeicherten Historie?** (Messbasis Desktop bis 20.09.2026, nur lesend, alle drei
Datenbanken vorher/nachher prüfsummengleich; `G22_Umlauf_01_12/g22c_b4_umlauf.py` → `.txt`). Bezug = B4 wie gemessen und betrieben
(volle CoinGecko-Reihe). Alle zehn Monatsstichtage 12/2025–09/2026, 3.708 Stichtag-Coins:

| Variante | anderes Fünftel | andere Klasse | Wechsel am unteren Fünftel (= Mail) |
|---|---|---|---|
| **V1 nur der Umlauf des Stichtags** (auch für t−1M, t−2M) | **6 (0,2 %)** — 8 von 10 Stichtagen **0** | 2 | 2 (beide 12/2025) |
| **V2 ganz ohne Umlauf** (Umsatz-Klasse = Weg C3) | **912 (24,6 %)** | 759 | 192 (≈ 19 je Stichtag) |

**Gegenweg** (`g22c_gegenweg.py`, ohne die B4-Klasse, direkt aus Umlauf und Binance-Schluss): Marktwert-Rang am Vormonat mit dem
Umlauf des Vormonats gegen den des Stichtags — **64 von 7.310 (0,88 %)** springen über eine der Grenzen 30/100; für die Klasse zählt
nur die 30 an t−1M/t−2M, daher in B4 nur 2 Klassenwechsel. Stimmig mit §48.6 (01.08./01.09.: 0 Abweichungen).

⇒ **B4 braucht keine Umlauf-Historie**, nur den Wert am Stichtag — das ist mit einem 24-h-Zwischenspeicher zu haben.
⇒ **Ohne Umlauf ist B4 eine andere Regel** (jedes vierte Fünftel anders) — C3 bleibt Neubau-Arbeit (P2/P3), nicht P1.
⇒ **Die Verwässerung braucht die Historie** (90 T) — mit CoinGecko geht das nur mit Erlaubnis.

**Ersatzquellen** (Recherche 01.12., nur Bedingungs- und Dokuseiten, je Quelle höchstens ein Probeabruf; [V] = an der Primärseite
geprüft): **keine kostenlose Quelle** liefert den freien Umlauf für ~350 Binance-Werte **und** erlaubt das Speichern ausdrücklich.

| Quelle | Umlauf | Speichern | Urteil |
|---|---|---|---|
| Coin Metrics Community (CC BY-NC 4.0) | nein — `SplyCur` = ausgegebene Menge, 139 Werte; `SplyFF` nicht in Community [V] | erlaubt (nicht kommerziell, mit Namensnennung) | GRÜN Lizenz, ROT Größe/Abdeckung |
| Mobula (Schlüssel, 10.000 Credits/Monat) | `circulating_supply`, nur aktuell [V] | Bedingungen schweigen (*„personal or commercial purposes“*) [V] | GRÜN/GELB; Abdeckung Binance-Kleinwerte ungeprüft; täglich 350 Werte ≈ 10.500 Credits/Monat (knapp drüber) |
| LiveCoinWatch (Schlüssel) | `circulatingSupply` [V] | schweigen; Link auf jeder Anzeige Pflicht [V] | GELB |
| Coinranking (Schlüssel) | aktuell frei [V] | Löschpflicht bei Vertragsende (§ 8.3b) [V] | GELB |
| CoinLore (ohne Schlüssel) | `csupply` [V] | Nutzungsbedingungen verbieten Bots und Kopieren [V] | GELB/ROT |
| CoinPaprika frei | im Free-Plan **kein** Umlauf-Feld [V] | — | ROT |
| CoinCap, CoinDesk/CryptoCompare (frei seit 21.05.2026 eingestellt), Börsen-APIs, DefiLlama | — | verboten bzw. Feld fehlt [V] | ROT |
| CoinMarketCap Basic, SoSoValue, CryptoRank, Messari | teils | Vertragstext nicht lesbar | GELB, ungeprüft |

⚠️ Jeder Quellenwechsel ändert die **Messgröße**: B4 (E-101) und die Verwässerung (§54.1, +5,8 Pp) sind mit dem CoinGecko-Umlauf
gemessen; die Anbieter zählen den Umlauf verschieden (Sperren, Treasury). Vor einem Wechsel: Abdeckung am NB und R-R11 (Fünftel und
Befund auf der neuen Quelle reproduzieren).

**Wege, getrennt nach den beiden Lesern** (eine Entscheidung je Frage):

*Frage C-B4 — die B4-Klassen:*

| Weg | was | Auswirkung | Aufwand |
|---|---|---|---|
| **C5 Stichtag-Wert als 24-h-Zwischenspeicher** (neu, gemessen) | B4 nimmt nur den jüngsten Umlauf (Ersatzregel §48.6 dauerhaft); der Job überschreibt je Tag den Vortageswert statt anzuhängen | B4 praktisch unverändert (0,2 % anderes Fünftel, 2 Mail-Wechsel in 10 Monaten); das *Speichern* ist erledigt; die **Ableitung** (gespeicherte Fünftel in `spot_betrieb.db`) bleibt GELB | klein (Job, `spot_abbau.umlauf`, Prüfpaket, NB-Kontrolle) |
| C2 Ersatzquelle (Mobula) | B4 auf Mobula-Umlauf | nichts ausdrücklich erlaubt, nur nicht verboten; Abdeckung und R-R11 erst messen | mittel bis groß |
| C3 Umsatz-Klasse | kein Umlauf mehr | **andere Regel** (24,6 %) — R-R9, neu messen | P2/P3 |
| C4 lassen bis P3 | nichts | Risiko ROT bis GELB bleibt und wächst (je Tag +1 Punkt je Coin) | keiner |

*Frage C-V — die Verwässerung* (folgt nach C-B4): **V1** Anfrage an CoinGecko (du schreibst, Entwurf von mir; bis zur Antwort bleibt
die Reihe), **V2** Verwässerung aus der Mail nehmen (Faktzeile fällt in 4 Mails und auf der Statusseite weg; der Wunsch vom 15.10.
*„immer die Verwässerung auch beim Kauf“* ginge verloren), **V3** eigene Reihe aus Mobula (GELB, Abdeckung + Nachmessung §54.1),
**V4** Coin Metrics `SplyCur` (GRÜN, aber andere Größe und ≤ 139 Werte, Nachmessung). Dazu unabhängig von beiden: **die Nennung
„Powered by CoinGecko“**, solange irgendein CoinGecko-Wert läuft (Kurs-Rückfall, `/search`, Umlauf) — Pflicht, klein.

**Die beiden Fragen hängen zusammen:** C5 allein spart kein Speichern, solange die Verwässerung 90 Tage liest — die Reihe am NB
kann erst schrumpfen, wenn C-V entschieden ist. Deshalb als **ein** Entscheid mit drei Paketen:

| Paket | jetzt | danach | Auswirkung |
|---|---|---|---|
| **P-a Anfrage mit Frist** (Empfehlung) | Nennung „Powered by CoinGecko“ in Mail und Statusseite; C5 bauen (B4 hängt nur noch am Tageswert); Anfrage an CoinGecko (du schickst, Entwurf von mir) | **Frist 31.12.2026**: ohne schriftliches Ja Verwässerung aus (V2) und NB-Reihe auf den jüngsten Wert kürzen (unwiderruflich); die Verwässerung geht mit V3/V4 ins Zielbild (P2) | bis 31.12. bleibt das Risiko, aber mit Ende; B4 unverändert; Faktzeile bleibt bis dahin |
| P-b sofort sauber | Nennung, C5, Verwässerung aus, NB-Reihe kürzen | — | Speichern sofort beendet; Faktzeile *„beim Kauf“* fällt sofort weg; Kürzung unwiderruflich |
| P-c lassen bis P3 | nur die Nennung | Frage geht in den Neubau | nichts bricht; Speichern und Ableiten laufen weiter und wachsen |

**Empfehlung P-a:** Die Anfrage kostet nichts und kann alles lösen; C5 ist gemessen wirkungslos auf B4 und macht B4 unabhängig von der
Antwort; die Frist verhindert, dass ein Schweigen zum Dauerzustand wird (P1 = Abschließen). Mobula (V3) ist nicht besser gestellt
als CoinGecko mit Anfrage — nur nicht ausdrücklich verboten — und kostete eine Nachmessung.

Nichts entschieden, nichts gebaut.

**Entschieden und gebaut 01.12. (E-212; Nutzer: *„P-b sofort“*):** P-b wie oben. Aus der Gegenprüfung dazu: B4 nimmt einen Umlauf bis 31 T nach dem Stichtag (NB-Pause) und rechnet nicht, wenn die Mehrheit keinen hat; der Einspieler der Historie ist gesperrt; abgeleitete Kennzahlen der Zuordnung geleert. Offen: Historien-Kopien im Austauschordner und am NB, Desktop-Messbasis (wie K5). Wirksam nach dem NB-Pull.

### 24.16 Strom B: die CoinGecko-Tageshistorie `price_history` (02.12.2026; Nutzer: *„Ja, Voranalyse“*)

**Anlass:** NB-Export 02.12. — in §24.13 war für Strom B **B1 Abschalten** empfohlen, entschieden wurde nur Strom A (K5-a, E-209:
`price_cache`) und Strom C (E-212). `price_history` wächst weiter. CoinGecko § 6.2 verbietet das Speichern, § 6.1 erlaubt nur einen
24-h-Zwischenspeicher.

**Bestand (gemessen):**

| | NB (Sicherung 02.12. 05:07, nur lesend auf D:, danach entfernt) | Desktop (`data/tradinginfotool.db`, nur lesend) |
|---|---|---|
| Zeilen · Coins | **87.489** · 235 | 21.430 · 60 |
| Zeitraum | 07.07.2025 – 01.12.2026, letzter Abruf 01.12. 00:04 UTC | 07.07.2025 – 19.07.2026 (seither kein Schreiber) |
| Schreiber | `refresh_history_job` täglich (`api/history.backfill_all`, `market_chart` USD + EUR je Coin = 2 Aufrufe × 64), Erstbefüllung beim Start (`main.py`), Nachhollauf durch den Staleness-Watchdog | – |

**Leser — im Code gesucht (`get_price_history`, `FROM price_history`), je gegen den Betrieb gehalten:**

| Leser | läuft am NB? | Wirkung einer leeren Tabelle |
|---|---|---|
| `portfolio_historie._eur_kurse_je_symbol` → `schreibe_tageswert` (**Portfoliowert, Z-3-Index**), `compute_hedge_wirksamkeit` (Statusseite) | **ja** — aber nur **Lückenfüller** nach `price_history_ohlc` | **keine messbare:** von 39 Beständen hatte in 14 Tagen nur **EURCV** Kurse allein aus `price_history` — und EURCV ist Cash-Äquivalent (zählt 1,0). Die Lücken der Wertpapiere (3–4 Tage) sind Wochenenden, nicht `price_history` ⚠️ §24.13 („nur `price_history_ohlc.close`“) war hier **ungenau** |
| `ui/charts.py` (GUI-Reiter Chart) | ja, wenn die GUI geöffnet wird | **Chart leer** („Keine historischen Daten verfügbar“) — einziger echter Verlust |
| `marktscan`, Backward-Tracking (Spot/Hebel), `pipeline`/`hebel_pipeline` (BTC-Relativwert) | **nein** — Log: „Marktscan deaktiviert“, „Backward-Tracking übersprungen – alte Kette stillgelegt (E-166)“, „Hebel-Screening deaktiviert“ | keine; bei einer Wiederbelebung der alten Kette fehlten ihnen die Reihen |
| `marktrang.schnitte()` (dritte Quelle) | nur über die alte Rollenkette (`rollen_lauf`) | keine |
| `agent/datenfrische.py` | prüft `price_history` **nicht** | keine Datenfrische-Mail |

**Ersatz für den Chart, gemessen:** 45 von 46 Krypto-Werten der Watchlist haben am NB eigene Börsenkerzen in `price_history_ohlc`
mit ≥ 200 Tagen und frisch (Ausnahme AERO, 139 Tage).

**Wege:**

| | Inhalt | Auswirkung | Aufwand |
|---|---|---|---|
| **B1 (Empfehlung)** | Schalter `coingecko_kurshistorie` (aus) in `quellen_schalter.yaml`: kein `refresh_history`, keine Erstbefüllung, **keine Frische-Prüfung der Historie** (Start und Staleness-Watchdog setzen sonst bei leerer Tabelle alle 15 min einen Nachhollauf an); `price_history` am **Betriebsgerät** leeren (`secure_delete`, wie E-209/E-212); **Desktop** ebenso; der Chart zeigt statt „keine Daten“ den Grund (abgeschaltet, E-n) | erfüllt § 6; täglich 128 CoinGecko-Aufrufe weniger; Portfoliowert/Z-3 unverändert (gemessen); **GUI-Chart der Krypto-Werte leer** | klein |
| B1+C | wie B1, dazu der GUI-Chart aus `price_history_ohlc` (eigene Börsenkerzen, 45/46) | wie B1, aber der Chart bleibt — aus Daten ohne Speicherverbot | klein bis mittel (GUI-Code, Prüfung) |
| B3 | Kürzen auf 24 h statt Abschalten | Aufrufe laufen weiter für einen Wert, den niemand braucht; Chart trotzdem leer | – (kein sinnvoller Weg) |
| B4 | bis P3 lassen | Verstoß bleibt und wächst täglich (~64 Zeilen, je Watchlist-Coin eine) | keiner |

**Gegenprüfung** (unabhängig, nur Code, ohne meine Schlüsse im Auftrag): dieselben Schreiber und Leser, dieselbe Lage der Schalter
(marktscan/hebel_screening aus, alte Kette stillgelegt), Z-3 nur Lückenfüller, Datenfrische unabhängig, Chart leer. **Neu und
eingearbeitet:** der Staleness-Watchdog (`_history_data_is_stale`, alle 15 min) und die Startprüfung würden bei leerer Tabelle
dauernd `refresh_history` nachholen — B1 muss diese Prüfung mit abschalten. Die Frage der Gegenprüfung „wie viele Bestände hängen
nur an `price_history`?“ ist oben gemessen: keiner außer EURCV (Cash-Äquivalent). `marktrang.schnitte()` wird außer von der
stillgelegten Rollenkette nicht gerufen (`potential.py` liest nur `UMSCHLAG_GROESSEN`).

**Unwiderruflich bei B1/B1+C:** die Historie seit 07.2025 ist danach am NB weg; die rotierenden Sicherungen tragen sie noch bis zu
sieben Exporte lang. Nachrechnen alter Befunde mit `price_history` geht danach nur aus Börsenkerzen (Messbasis).

**Entschieden 02.12.2026: B1** (Nutzer: *„B1 Abschalten“*) → **E-214**, gebaut: Schalter `coingecko_kurshistorie` aus, Sperre in
`api/history`, Job leert am Betriebsgerät (`secure_delete` + Neuanlage der leeren Tabelle), Frische still, keine Erstbefüllung,
Chart mit Grund, Diagnose `kurshistorie_e214`; Desktop-Tabelle geleert. Paket `Kurshistorie`, NB-Kontrolle K-KH-1.

## 25. Altcode-Bestandsaufnahme — und die Frage Umbau oder Neubau (29.11.2026)

Nutzer 29.11.: *„nach dem Punkt Datenquellen abschalten sollten wir uns überlegen ob ein weiterer Umbau des Systems sinnvoll ist oder wir
eine vollständig neue Entwicklung in eine neue Zielrichtung mit einem echten Dashboard bauen sollten. Neuer Punkt: Mittlerweile haben wir
mehr altcode als funktionalität, prüfe im Detail ob das erforderlich ist und wie hoch der Aufwand ist.“*

**Verfahren:** drei Wege, nur gelesen. (1) eigener Import-Graph (`ast`, auch Importe in Funktionen und `__import__`) ab `main.py`,
`monitor/watchdog.py`, `extract_notebook_diagnose.py`; (2) **unabhängige Gegenprüfung** mit eigenem Graphen plus Text-, Start- und
Lesekanten (`subprocess`, `spec_from_file_location`, Dateinamen als Text, Globs) und Wortsuche je unerreichtem Modul; (3) das vorhandene
`zeige_modulkarte.py --tot`. Dazu je Job die Sperren und ihr Wert am NB (Export 19.11., Log 72 h). (1) und (2) stimmen überein
(237 Betriebsmodule, 128.396 bzw. 128.137 Zeilen — die Differenz ist eine Datei mit Kontaktangabe, die (2) nicht geöffnet hat).
(3) nennt dieselben toten Paketmodule; `remote/server` meldet sie fälschlich (bedingter Import in `main.py:406`).

### 25.1 Bestand: 1.373 Python-Dateien, 405.733 Zeilen

| Schicht | Module | Zeilen | Anteil |
|---|---|---|---|
| **Betrieb, lebend** (ohne gesperrte Zweige, Modulebene) | 204 | 110.966 | 27 % |
| Betrieb, nur über **gesperrte** Zweige erreichbar | 33 | 17.430 | 4 % |
| **nur Prüfsuite** (Import) | 70 | 73.112 | 18 % — davon `pruefe_pakete.py` 35.901 |
| nur von der Suite **gestartet oder als Text gelesen** | 71 | ~17.900 | 4 % |
| **von nichts erreicht** | 995 | 186.367 | **46 %** — Wurzel 557 (124.783), Basisinfos 427 (59.298), Pakete 11 (2.286) |

⚠️ „Lebend“ ist eine **Obergrenze**: tote Funktionen in lebenden Modulen sind nicht gezählt (z. B. `backward_tracking.py` 6.129 Zeilen,
nur noch von `hebelfuehrung` teilweise benutzt; in `background.py` die Mailhelfer der alten Kette). Die Wurzel hat **688 Dateien** in
einem Ordner (messe_ 217, pruefe_ 154, phase4_ 53, teste_ 44).

### 25.2 Was der Betrieb am NB heute wirklich tut

**Arbeiten:** Kurse (CoinGecko, Kraken/Binance-Kerzen, Wertpapiere), Bitpanda-Bestand und Hebel-Positionsabgleich mit H15-Führung,
Terminmarkt, Betriebsreihen, Makro-Lage und Season-Ampel, Spot-Mitnahme/Upbit/Abbau, REGEL0 stündlich mit Mail (Rechnung als eigener
Prozess), Portfoliowert, Datenfrische, Statusseite, NB-Export. **Leerlauf** (läuft an, kehrt zurück): `multi_asset_batch`,
`lebendigkeit`, `marktscan`, `marktscan_backward_tracking`, `ausstiegs_empfehlungen`, `backward_tracking`, `asset_lage(_signal)`,
`kategorie_vorschlaege`, `kategorie_synthese`; `hebel_screening` nur noch Abgleich. **Läuft, niemand liest:** `makro_analog`, Teile von
`externe_reihen`. GUI: Signale, Marktscan, Schwerpunkte zeigen nur alte Daten, Regime eingefroren (14.08.).

Nebenbefund aus dem Export 19.11.: am NB geht täglich die Mail „Z-3 AUSGELOEST“ (Portfoliowert) — eine Handlung, die niemand abruft?
Zu klären beim nächsten NB-Export.

### 25.3 Ist der Altcode erforderlich?

| Teil | erforderlich? | Grund |
|---|---|---|
| Betrieb, lebend | ja | trägt REGEL0, Spot-Jobs, Bestand, Mail |
| gesperrte Zweige (alte Kette, Rollen, Marktscan, Kategorie) | **nein für den Betrieb** — nur, wenn E-164/E-166 je zurückgenommen würden | Sperren stehen seit Oktober/November |
| registrierte Messwerkzeuge (316 unerreichte im `REGISTER_Werkzeuge`, 291 Befundquellen in `bestand.py`) | **nur für die Reproduktion (R-R11)** — nicht im Arbeitsbaum, ein Git-Stand genügt | ein Befund muss nachrechenbar bleiben |
| 116 Wurzelskripte weder im Register noch in `bestand.py` (23.223 Zeilen: teste_ 44, phase4_ 9 …) | **nein** | Einmalproben |
| 11 tote Paketmodule (Szenario-Stufe, Ausschuss-Suche, zwei Fallbacks, `marktbreite`) und `ui/hebel_view.py` (von keiner GUI eingebunden) | **nein** | ohne Aufrufer, zwei laut Kopf „abgelöst 12.08.“ |

⚠️ **Strukturbefund — Mess- und Betriebscode sind verflochten:** der stündliche REGEL0-Lauf importiert auf Modulebene
`messe_e2_beitraege`, `messe_k1_schritt2b_kombination`, `messe_e3_vorwaerts`, `messe_losfahren`, `messe_k6_hebelstufe`
(`agent/regel0_rechnung.py:36–41, 290`), transitiv `hebel_neubau`; `betriebslage` zieht `messnorm`. 13 der 28 Wurzelmodule im Betrieb
sind Messskripte. Ein Aufräumen, das nach Präfix verschiebt, bricht den Betrieb.

### 25.4 Aufwand je Weg (Schätzung in Sitzungen zu einigen Stunden)

| # | Weg | Auswirkung | Aufwand | Risiko |
|---|---|---|---|---|
| A | nichts tun | Suite (163 Pakete, 3.656 Prüfungen) und 688-Dateien-Wurzel bleiben; jede Suche trifft Altbestand | 0 | Fehlgriffe wie am 06.09. (falsche Basis) bleiben wahrscheinlich |
| B | **Einmalproben entfernen** (116 Skripte und 12 tote Module), Git-Marke davor | Wurzel −17 %, nichts Registriertes betroffen | **klein** (½ Sitzung; Suite muss grün bleiben, 4 Querimporte prüfen) | gering |
| C | **Messwerkzeuge archivieren** (Wurzel und Basisinfos nach `archiv/`, Git-Marke) | Arbeitsbaum rund −45 %; `scanne_werkzeuge`, Pakete Abbildung/Register, 40 Textpfade und 26 Starts der Suite, CLAUDE.md-Zahlen nachziehen; 93 Skripte mit `__file__`-Pfaden und 142 mit relativen Pfaden laufen nur noch aus der Marke | **mittel** (2–3 Sitzungen) | R-R11 nur noch über die Marke; Suite-Prüfungen werden still schwächer (dynamische Importe liefern `None`) |
| D | **gesperrte Betriebszweige entfernen** (33 Module, Jobs, Mailhelfer, 3–4 GUI-Tabs, zugehörige Suite-Pakete) | Betrieb rund −15 bis −25 %, Statusseite und Export ohne Leerlauf-Jobs | **groß** (4–6 Sitzungen; je Teil Rücksprache vor dem Entfernen) | eine Grundfunktion bricht leicht (Querverweise, Export-Abschnitte); NB-Pull und Kontrolle je Schritt |
| E | **entflechten** Mess- und Betriebscode (REGEL0-Rechnung als eigenes Modul, ohne `messe_*`) | Voraussetzung für C ohne Bruch | **mittel** (2 Sitzungen; Bitgleichheit der REGEL0-Rechnung nachweisen) | die Signale dürfen sich nicht ändern |

### 25.5 Bezug zur Grundsatzfrage Umbau oder Neubau

Bei einem **Neubau** (neue Zielrichtung, echtes Dashboard) entfallen D und E weitgehend: der Neubau übernimmt nur, was er braucht
(REGEL0-Rechnung, Datenabrufe, Bestand), der Altbestand bleibt über die Marke lesbar. Bei einem **Umbau** sind E, dann D, dann C der Weg.
**Empfehlung:** jetzt höchstens **B** (klein, unabhängig vom Grundsatz); C, D und E erst **mit** dem Grundsatz entscheiden. Reihenfolge
laut Nutzer: Zinskurve → Datenquellen Wege 3/4 → W-XIX → **Grundsatz Umbau oder Neubau** (mit diesem Befund als Grundlage).
**Nichts entschieden, nichts gebaut.**

## 26. Z-3 Drawdown-Notbremse — tägliche Mail ohne Handlung (30.11.2026; Nutzer: *„weiter mit Z-3“*)

**Befund (NB-Export und NB-Sicherung 30.11.):** Z-3 ist **kein Fehlalarm** — der mengenkonstante Portfolio-Index fiel vom 16.10.
(108,4) bis 28.11. (82,7) um **23,8 %**, an jedem Tag mit vollständigen Kursen; BTC verlor in EUR 25,3 %. Die Schwelle 15 %
(`ziele.max_drawdown_prozent`) ist seit dem 14.11. überschritten, die Mail kommt seither **jeden Morgen 06:30 mit derselben Aussage**.

**Was Z-3 ist** (Spezifikation, Regelwerksmanual): Z-3/RM-7 „Bei zu großem Gesamtverlust Kapitalschutz-Modus S-5 **erwägen**“;
das System führt nie selbst aus, Schutzregeln wirken als **dringender Alarm** (Spezifikation Kap. 2). **RG-6:** kein Override —
weder Nutzer noch KI — darf Z-3 **abschalten**. Der Code verzichtet bewusst auf einen Cooldown („ein anhaltender Drawdown IST die
Meldung wert, jeden Tag“, `portfolio_wert_job`, August). **S-5 ist nicht gebaut** — die Mail empfiehlt eine Handlung, die es im
System nicht gibt. Z-3 steht zusätzlich täglich auf der Statusseite (Karte Portfolio + Z-3).

**Spannung mit den späteren Regeln:** *„Jede Mail eine Handlung“* (Nutzer 09.10.) und Regel 4 (*ein Fakt ist keine Begründung*) —
ein Rückschlag ist ein Fakt über die Vergangenheit; die zweite bis n-te Mail derselben Episode trägt keine neue Information.

| Weg | Was | Auswirkung |
|---|---|---|
| **Z3-a** | Mail **nur bei neuer Information:** erste Überschreitung einer Episode, jedes **neue Tief** (größter Rückschlag wächst), Ende der Episode beim **neuen Höchststand**; täglich weiter auf der Statusseite | ohne neuen Parameter; Schwelle und Alarm bleiben (RG-6 nicht berührt, nichts wird abgeschaltet); heute käme keine Mail, solange der Index über dem Tief vom 20.11. bleibt; bei einem stetigen Abrutschen kommt sie weiter täglich — dann mit neuer Zahl |
| **Z3-b** | eigene Mail entfällt, Z-3 als **Zeile in jeder Handlungsmail** (REGEL0, Spot) und auf der Statusseite | keine Einzelmail mehr; die Lage steht dort, wo gehandelt wird — **schwächt aber den „dringenden Alarm“** und berührt RG-6 → nur mit ausdrücklicher Änderung von RG-6 |
| **Z3-c** | seltener (z. B. wöchentlich) | Wiederholung bleibt, nur seltener; braucht einen gewählten Takt (Regel 1: der Takt ist kein Signalgeber) |
| **Z3-d** | unverändert täglich | nichts zu bauen; die Mail bleibt Arbeit ohne Handlung |
| **Z3-e** | Z-3 abschalten | **verstößt gegen RG-6** — nur mit Aufhebung von RG-6; kein Weg in P1 |

**Beispiel Z3-a** (Betreff und Kernsatz):
- *Z-3 AUSGELOEST: Rückschlag 15,2 % vom Hoch 16.10. — Schwelle 15 %* (erste Überschreitung)
- *Z-3 NEUES TIEF: Rückschlag 26,1 % (bisher tiefster Stand 24,1 % am 20.11.)*
- *Z-3 BEENDET: neuer Höchststand des Index, Rückschlag 0 %*

**Was eine echte Handlung wäre** (für P2, nicht jetzt): eine **gemessene** Wirkung des Drawdowns auf die Strategien — z. B. ob
REGEL0-Hebel oder Spot-Einstiege in tiefen Rückschlägen anders laufen. Das ist eine Regel- und Messfrage (R-R9), keine
Mailfrage; S-5 als Begriff gehört in das Zielbild (Katalog §20). Kein Anlageratschlag.

**Empfehlung Z3-a.** Der Alarm bleibt hart und kommt bei jeder Verschlechterung — nur die Wiederholung ohne neue Zahl entfällt.
Nichts entschieden, nichts gebaut.

**Entschieden und gebaut 30.11. (E-210; Nutzer: *„Z3-a: nur Neues“*):** wie oben, dazu aus der Gegenprüfung *erneut über der Schwelle nach einer Erholung* — sonst bliebe ein zweiter Einbruch ohne das alte Tief still. Wirksam nach dem NB-Pull.

## 26. G23 Kleinpunkte zum Abschluss von P1 (02.12.2026; Nutzer: *„G23 Kleinpunkte“*)

Je Punkt am Code bzw. an der Suite festgestellt (volle Suite 02.12., 3.795 Prüfungen); „beheben“ oder „als bekannt führen“ (E-206).

| # | Punkt | Befund (geprüft) | Vorschlag |
|---|---|---|---|
| K1 | ✔ Z-3-Mail täglich | erledigt mit E-210 (K-Z3-1 läuft) | – |
| K2 | doppeltes `paket_haltedauer` | `pruefe_pakete.py` definiert die Funktion **zweimal** (Z. 21620 Befund 2.445 „Haltedauer der Mail gegen die eigenen Reihen“, Z. 22945 E1–E3 Positionsführung); die zweite überschreibt die erste — **11 Prüfungen laufen seit 18.10. nie**. Einzeln ausgeführt: **11/11 grün** | **beheben** (Fakt): die erste als `paket_haltedauer_messung`, Paket `HaltedauerMessung` |
| K3 | `referenz_spy` in `bestand.py` | Kandidatenregister: *„basis KEINE – nie gemessen“, „live … LAEUFT, ungemessen“, zustand offen* — dabei gemessen 20.09. (**2.483-referenz: trägt nicht**, rangidentisch zur Kursrendite), der Leser `rollen_eingabe` (Rolle BC, alte Kette) ist stillgelegt (E-164), SPY kommt seit E-211 nicht mehr | **beheben** (Fakt): Basis 2.483-referenz, zustand „traegt nicht“, live „stillgelegt (E-164), SPY aus (E-211)“ |
| K4 | `refresh_history` verschiebt sich je Neustart | entfällt: der Job holt seit E-214 nichts mehr | – |
| K5 | rote Prüfung AERO/ASTER-Messreihe | in der Suite 02.12. **nicht mehr rot** (erledigt sich mit der Datenlänge) | – |
| K6 | rote Prüfung Rückverweis „260 Dokumente“ | einzig fehlend: `Anleitung_Probesitzung_04_11.md` — **gesperrte Datei** (Nutzervorgabe: nie öffnen, nie committen; nicht im Repo). Die Prüfung kann sie nie grün sehen | **Entscheidung A** |
| K7 | rote Prüfung O54 (M2) | Langzeitquote 166/175 (94,9 %) unter 95 %. Gegengerechnet 02.12.: an allen **11** abweichenden Stichtagen (2012/13, 2022-04) sind **alle Einzelkanäle gleich**, nur „Gesamt“ weicht um eine Stufe ab — der Gesamtscore wird über ein Fenster der Vorjahre gerangt, frühere FRED-Revisionen wirken dort nach. **Kein Rechenfehler.** Das volle Fenster (ab 13.02.2026) ist 8/8 gleich | **Entscheidung B** |
| K8 | Wertpapier ohne Bitpanda-Zuordnung: nur Log | `merke_ohne_zuordnung` + `logger.warning` bei geänderter Liste; ein Wertpapier ohne Zuordnung bekommt keinen Kurs (Stand 02.12.: 0 betroffen) | **Entscheidung C** |
| K9 | Fehlschlag des Kürzens (K5-a `price_cache`) nur im Log | `logger.exception("price_cache kuerzen fehlgeschlagen")` ohne Meldung; gleiche Art: Umlauf-Kürzung E-212 (Warnung im Log, Diagnose zeigt es). E-214 meldet per Fehlermail | **Entscheidung C** (gleiche Frage) |

**Entscheidung A — Rückverweis der gesperrten Anleitung**

| | Inhalt | Auswirkung |
|---|---|---|
| **a (Empfehlung)** | die Prüfung kennt die gesperrte Datei als **benannte Ausnahme** (Name + Grund „Nutzervorgabe: nie öffnen“), jede andere fehlende Datei bleibt rot | Suite grün; die Ausnahme ist sichtbar und gilt nur für diese eine Datei |
| b | du setzt den Verweis selbst in die Datei | die Prüfung bleibt unverändert und wird grün; die Datei ändert sich |
| c | als bekannt rot lassen | jede Suite zeigt weiter ein bekanntes Rot — verdeckt neue |

**Entscheidung B — O54 Langzeitvergleich**

| | Inhalt | Auswirkung |
|---|---|---|
| **a (Empfehlung)** | M2 urteilt in der ganzen Historie wie im vollen Fenster **auf Kanalebene**: ein Stichtag gilt als erklärt, wenn alle Kanäle gleich sind (Gesamt weicht nur durch die Fensterwirkung) oder nur revidierte Kanäle abweichen; rot bleibt jeder Stichtag mit einem **nicht revidierten** abweichenden Kanal | Suite grün; ein echter Rechenfehler in einem Kanal fällt weiter auf; die Quote steht als Auskunft daneben |
| b | als bekannt rot lassen | wie A c |

**Entscheidung C — Meldungen, die heute nur im Log stehen (K8, K9)**

| | Inhalt | Auswirkung |
|---|---|---|
| **a (Empfehlung)** | über den bestehenden Fehlermail-Weg (`_notify_job_failure`, mit Sperrfrist): Wertpapier ohne Bitpanda-Zuordnung **nur bei geänderter Liste** mit Handlung „Zuordnung prüfen“; Kürzen fehlgeschlagen (K5-a) mit Handlung „Log/Export prüfen“ | jede Mail ist eine Handlung; keine Flut (nur Änderung bzw. Fehlschlag, Sperrfrist) |
| b | nur Statusseite (Zeile in der Betriebskarte) | sichtbar nur beim Hinsehen |
| c | als bekannt führen | bleibt nur im Log (Regel „Information nie nur ins Log“ verletzt) |

**Entschieden 03.12.2026: A a, B a, C a** (Nutzer) → **E-215**, gebaut mit K2/K3; Pakete `HaltedauerMessung`, `G23Meldungen`, O54 neu
gefasst; NB-Kontrolle K-G23-1.

## 27. P2-Vorlage — Liste und Frist (04.12.2026, nichts entschieden)

**Anlass:** E-206 — *„Liste und Frist werden vor Beginn festgelegt (eigene Vorlage); was bis zur Frist nicht trägt, gilt als ‚trägt
nicht‘.“* Nutzer 04.12. (Chat): *„… dann weiter“* nach dem NB-Export. **Gegenprüfung 04.12.** (zweite Instanz an den Quellen): zwei
harte Fehler in Zeile R (Messung in P2 nicht zulässig: E-170 F-C, K-b, E-157; E-200 falsch wiedergegeben), sechs mittlere (R nur Ast a,
Ort von W-XI offen, W-I Stufe A fehlte, F-B-Frage fehlte, Prüfzeit bei M fehlte, G7-Hinweise unvollständig), sieben leichte — alle
eingearbeitet, die Kernstellen an der Quelle nachgelesen.

⚠️ **Begriff:** „P2“ meint hier die **Phase** aus E-206 (29.11.), nicht den Scheideweg-**Punkt** P2 vom 24.11. (Signal-Landkarte), auf
den sich E-188/E-197 beziehen.

### 27.1 P1 — Stand

| Teil aus E-206 | Stand |
|---|---|
| NB-Pull E-202–E-205, Kontrollen K-LLM-AUS-1, K-ANK-AUS-1, K-QUELLEN-AUS-1, K-ZINS-AUS-1 | ✔ (30.11. und 04.12.; bei K-LLM-AUS-1/K-ANK-AUS-1 der Mailteil per Nachbau, die Statusseite nicht gesehen) |
| G8a-Kontrollen K-W3-S2, K-G14-1 · G11 | K-W3-S2 ✔ · **K-G14-1 nur noch dein Blick** (Statusseite ohne rote Zeile „Kernwert ohne REGEL0/Hebel“; GUI: Klick auf den Hebel-Schalter von BTC fragt nach, mit Nein abbrechen) · G11 entfällt (E-212) |
| G22 Weg 3 und Weg 4 | ✔ E-207–E-209, E-211, E-212, E-214 (am NB nachgewiesen bis 04.12.) |
| G7 abschließen | ✔ E-213 |
| G23 Kleinpunkte | ✔ E-210, E-215 (am NB nachgewiesen 04.12.) |

**P1 ist abgeschlossen bis auf K-G14-1 (dein Blick)** — K-G14-1 steht selbst in der E-206-Liste. Offen bleiben außerdem K-BLICK-1 (Statusseite, Teilexport, echte Mail aus den Kontrollen vom 04.12.) und die Ereignis-Kontrollen, die erst
bei einem Ereignis prüfbar sind (u. a. K-SP-5, K-DA-1, K-AL-2; Liste nur in `nb_kontrollen.yaml`). Am NB dazu: Stillstand
**03.12. 07:46 → 04.12. 14:02 (Log-Lücke 30,3 h; die Mail nennt 30.6)** — falls die App für den Pull beendet war, gehört das hierher; und täglich je eine Mail
„Position ohne Watchlist-Eintrag“ für MSFT, XOM, UNI (deine Entscheidung, ob sie in die Watchlist kommen).

### 27.2 Die Kandidaten — und ob sie die Antwort „Umbau oder Neubau, mit welchem Ziel“ ändern

Prüffrage je Zeile (E-206: *„Nur was die Antwort auf ‚Umbau oder Neubau, mit welchem Ziel‘ ändern kann“*). Wenn nicht: Rückstand oder P3.

| # | Kandidat (Quelle) | Was beantwortet wird | Form | ändert die Antwort? | Aufwand (Sitzungen) |
|---|---|---|---|---|---|
| **N** | **Nutzung** — was leistet das System (E-206 Nutzerhinweis, E-197, E-169) | Leistungsliste Muss/Soll/Kann: Signale je Strategie × Phase × Assetklasse, Mindestziel Dashboard + Mail mit/ohne LLM (W-I A/B/C), die drei Stränge | Abstimmung, Frage für Frage, keine Messung | **ja, am stärksten** — sie ist das Ziel, an dem Umbau und Neubau gemessen werden | 2 |
| **F** | **F-B und E-132 — dürfen Regeln aus der Marktlage gewählt werden?** (§22 „Zu entscheiden“, E-170 F-B) | welche Änderung von F-B (*kein Deckel aus Markt oder Makro*) und E-132 (*Zyklus nie Auslöser*) nötig wäre, mit welcher Auswirkung — eigene Entscheidung | Vorlage + Entscheidung, keine Messung | **ja** — sie bestimmt, ob „mehrere Regeln je Lage“ (E-169) aus der Marktlage wählen dürfen | 1 · **entschieden E-283–E-289, abgeschlossen** (Voranalyse F) |
| **O** | **Oberfläche** — Dashboard am Handy (E-206 Nutzerhinweis) | Form: Statusseite wie heute · Web-App vom NB über Tailscale (am Handy wie eine App, kostenfrei) · native App · Mail allein · Messenger-Bot (Bedingungen zu prüfen) — je Aufwand, Kosten 0, Sicherheit | Recherche + Abstimmung + Ansicht als Entwurf (kein Bau) | **ja** — eine Handy-Oberfläche verlangt einen sauberen Datenteil, der heute in GUI, Statusseite und Mails verstreut ist | 1–2 |
| **E** | **Eckpunkte Spot (G20) und Multiasset (G21)** (E-169, G18 §8) | was die beiden Stränge im Zielbild leisten sollen — nur Eckpunkte, keine Regeln | Abstimmung | **ja** — sie bestimmen, wie breit der Rahmen wird | 1 |
| **M** | **W-XIX Marktlage außerhalb Krypto** (§22, Nutzervorgabe 28.11.) | Ursachen 2025/26 geordnet, je Horizont (Hebel kurz, Spot Zyklus); Bärenmarkt-Statistik auf E-132/E-134; Ereignis-Ketten (Fed/CPI, Yen-Carry, Treasury, Immobilien, Banken, Stablecoins) | **Recherche + Voranalyse**, Datenlage je Quelle zuerst (Bedingungen, robots.txt; Yahoo ist aus, E-204/E-211); **beschreibende Statistik, keine Hypothesenprüfung**; Szenarien nur auf Daten **vor 01.12.** (E-200, §22) | **teilweise** — das Phasenbild ist Inhalt des Mindestziels (Fakt, ohne Messung); welche Ereignisse messbar sind, geht als Liste in P3 | 3–4 |
| **R** | **REGEL0-Wiedervorlage** (E-199) | Ast a „wann anwenden“ — **als Voranalyse, nicht als Messung:** (1) Widerspruch E-157 (*„Ballungstage … nur 27–28 getrennte Episoden ⇒ Marktphasenfrage, nicht entscheidbar“*) gegen E-199 (*„offene, messbare Spur“*) auflösen; (2) Definition „breiter Tag“ **nicht aus REGEL0** (K-b); (3) Datenweg und Blockzahl: E-170 F-C erlaubt die Spur nur **auf Daten ab 25.10.** (bis 30.11. ≈ 37 Tage ≈ 2 Blöcke → KEIN BEFUND sicher), K-b nur **2020–23**; (4) Tabelle *Signale am Tag* zuerst reproduzieren (R-R11), **brutto** (Regel 2) | Voranalyse; eine Messung erst, wenn sie ≥ 20 Blöcke auf einem zulässigen Datenweg zeigt (eigene Vorabfestlegung, Selbsttest mit Ballung, eigenes Ja). ⚠️ REGEL0-nahe Regeln sind **auf der Prüfzeit nicht blind** (E-200, M0) — keine saubere Bestätigung möglich | **teilweise (nur Ast a)** — Ast b braucht W-XII/W-XIV/W-XV (Rückstand) und W-XVIII F3 (gemessen erst nach dem Grundsatz); die REGEL0-**Rechnung** zählt nach E-206 ohnehin zu den übernommenen Teilen | 1 |
| **K** | **Ideenkatalog §20 / W-XVIII** (E-198) | Rang und Auswahl der Vorhaben, mit denen das neue System beginnt (Vorschlag §20.6: F3 Hebel-Aufbau, F2 Börsen-Ereignisse; §20.6 Bedarf 5 schlägt höchstens **zwei gleichzeitig** vor — ein Vorschlag, kein Entscheid) | nur Rang und Auswahl; **gemessen wird erst nach dem Grundsatz** (E-198) | **ja, als Auswahl** (was das neue System zuerst können muss) | 1 |
| **H** | **Kriterien für P3 und Haltepunkt** (E-206, E-197) | Zielbild erfüllt · Übernahmeanteil · Verflechtung Mess-/Betriebscode · Aufwand · Risiko für den Betrieb; dazu der Halt: **vorgelegt am Ende von P2, festgelegt im Grundsatz**; am Halt gilt Ursachenanalyse → Lösung (Fassung n+1) → erst dann Einfrieren als Möglichkeit, Entscheid bei dir (E-197) | Abstimmung am Ende von P2 | **ja** — ohne sie ist P3 nicht entscheidbar | 1 |
| **Q** | **W-XI mit Prüfweg Q5 je Wert** (E-193) | Trendzustand als Drift-Information im Spot; vorher **Positivkontrolle für den Rang des Endvermögens** (gibt es noch nicht) — erreicht sie die Stufe nicht, ist der Weg nicht entscheidbar und das echte Ergebnis wird **nicht angesehen**; ab 2023 gesondert | Messung; Reserve (SOL, Q4 F2/B2, Q5 je Wert) nur einmal nutzbar, endet vor dem Stichtag | **nein** — ein Befund ändert eine Spot-Regel, nicht die Bauform | 3–5 |

*Ergänzt 17.12. (E-290):* neuer Block **IK** — wie und wann eine intelligente Komponente (LLM u. a.) eingesetzt wird; Recherche + Voranalyse, keine Messung; nach O, vor R/K/H; ändert die Antwort: ja. Zeile **O** läuft (`Voranalyse_O_Oberflaeche_17_12.md`).

*Ergänzt 13.12. (E-248) zur Zeile **R**:* dazu gehören Stufe und Ausgabeort der **24-h-Erinnerung**, der **72-h-Erinnerung** und der
**Korrekturmail** — zusammen mit der Signalmail; bis dahin laufen sie unverändert (E-199).

**Der Ort von Q — Präzisierung zu E-193** (*„geht als **messbare Option** in den Grundsatz-Durchgang; keine Messung, keine
Vorabfestlegung jetzt“*): Q geht wie entschieden **ungemessen als Option in den Grundsatz**; E-206 hatte W-XI zusätzlich als
P2-Kandidaten genannt — in Zuschnitt 1 und 3 wird es **nicht in P2 gemessen**, sondern als erste Messung nach dem Grundsatz vorgelegt;
die Reserve bleibt gesperrt.

**Mindestziel W-I Stufe A** (Befund-Karte): E-197 nannte sie *„seit P2 (24.11.) fällig und noch nicht gebaut“*, E-198 *„kann
unabhängig gebaut werden“*, §20.6 Bedarf 1 *„Mindestziel zuerst“* — E-206 legte danach B1 (= Stufe A) aus G19 **nach P3**. Damit gilt
heute: das Mindestziel kommt **erst in P3**. Ein **Vorziehen** von Stufe A in P2 ist als eigene Alternative vorgelegt (27.3, Zuschnitt
1+A) — mit dem Haken, dass bei einem Neubau Bauarbeit am alten Rahmen verloren sein kann (Grund des E-206-Satzes *kein Altcode-Aufräumen
vor P3*).

**In den Rückstand, nicht in P2** (wie E-206): W-IV, W-XII bis W-XVII; U4/U7 (E-194). **Die fünf G7-Hinweise ohne Messung** (E-213:
0c-Zustände, S7 nur Meldungen < 24 h, S3-Vergleichsarm, Arm „Termin ≤ 1 T“, Funding/Carry als Risikomerkmal) werden in P2 **je
eingeordnet**, nicht gemessen: 0c und S7 < 24 h → Eingang für **K** (neue Information, F-B-konform); Termin ≤ 1 T und Funding/Carry →
**W-IV** (Rückstand, Risikoweg E-196); S3-Vergleichsarm → Rückstand (G7-Methodik, kein eigener Weg).

### 27.3 Zuschnitte

| | Liste | Aufwand | Auswirkung |
|---|---|---|---|
| **1 (Empfehlung) schlank** | N, F, O, E, M (ohne Messung), R (Voranalyse), K, H — Q als Option in den Grundsatz, ungemessen | ≈ 11–13 Sitzungen | alles, was die Antwort ändert; **keine** Messung in P2 (keine wäre entscheidbar: R ≈ 2 Blöcke, Q braucht erst eine neue Positivkontrolle) |
| 1+A | wie 1, dazu **W-I Stufe A** (Befund-Karte) als erstes Stück Mindestziel | ≈ 14–16 | du bekommst früher etwas Nutzbares; Bau am heutigen Rahmen — bei einem Neubau teils verloren |
| 2 voll | wie 1, dazu **Q gemessen** (mit neuer Positivkontrolle) | ≈ 14–18 | genau die Gefahr aus E-206 (*„wir scheitern … weil wir nur messen“*); Q ändert die Bauform nicht |
| 3 nur Abstimmung | N, F, O, E, K, H | ≈ 7–8 | am schnellsten; M und R wandern nach P3 — entschieden wird dann ohne Phasenbild und ohne geklärte REGEL0-Spur |

**Entschieden 04.12.2026: Zuschnitt 1 „schlank“** (Nutzer: *„1 schlank“*) → **E-216**. Frist und Reihenfolge folgen je als eigene Frage.

### 27.4 Frist (eigene Entscheidung nach dem Zuschnitt)

Vorschlag zu Zuschnitt 1: **Freitag, 08.01.2027** — ≈ 5 Wochen, mit Puffer für die Feiertage. Was bis dahin nicht trägt, gilt als
„trägt nicht“ (E-206); unfertige Recherche geht mit dem erreichten Stand in den Grundsatz. Alternativen: 23.12.2026 (knapp, ohne
Puffer) · 31.01.2027.

**Entschieden 04.12.2026: 08.01.2027** (Nutzer: *„ok dein vorschlag sollte passen“*) → **E-217**, dort auch das Warum der Frist und ihre
Grenze („trägt nicht“ heißt *für den Grundsatz*, nicht verworfen).

### 27.5 Reihenfolge (eigene Entscheidung nach der Frist)

Vorschlag: **N → F → O → E** zuerst (E-206 Nutzerhinweis: in P2 zuerst Nutzung und Oberfläche), **M** als Recherche parallel dazu
(keine Abhängigkeit), **R** nach N (die Leistungsliste sagt, wofür REGEL0 gebraucht würde), **K** und **H** zum Schluss.

Gegenvorschlag (im Chat vorgelegt): **b** Marktlage zuerst.

**Entschieden 04.12.2026: so** (Nutzer: *„Ja, so“*) → **E-218**. P2 ist damit festgelegt (E-216 bis E-218); nächster Schritt N.

**Prüfung 05.12.2026 — ist N der beste erste Punkt?** (Nutzer: *„prüfe und empfehle ob die Nutzung der beste erste punkt ist“*;
eigene Durchsicht + unabhängige zweite Instanz an den Quellen, beide mit demselben Kernergebnis, Kernstellen nachgelesen):

- **N bleibt zuerst.** N ist die Wurzel: O, E, R, K und H brauchen die Leistungsliste als Eingang; dazu der Nutzerhinweis E-206
  (*„Vor allem die Nutzung also was leistet das System“*).
- **Befund 1 — „Phase“ ist mehrdeutig:** E-206 (P3-Kriterium) schreibt *„Strategie × Marktphase × Assetklasse, E-197“*; die
  Signal-Landkarte und die Nutzervorgabe 24.11. meinen **Einstieg · Führung · Ausstieg**; dazu Projektphasen P1–P3 und G15
  Hebel-Phasen. Liest man „Marktphase“, setzt N ein Ja bei F voraus → **erste Frage in N: was „Phase“ meint.**
- **Befund 2 — „Lage“ ist doppelt belegt:** E-169 *„mehrere Regeln, je nach Lage gewählt“* gegen E-170 F-B *„langsame Marktlage … nur
  Information“*. → Die Leistungsliste wird **neutral zu F** formuliert; Punkte, die eine Regelwahl aus der Marktlage voraussetzen,
  tragen den Vermerk **„hängt an F“** (sonst Nacharbeit nach F).
- **Befund 3 — F braucht M:** die F-B-Frage war ursprünglich Teil der W-XIX-Voranalyse (§22: *„Lösungswege, F-B-Frage) kommt
  **vor** dem Grundsatz“*); E-218 nennt M *„keine Abhängigkeit“* — das gilt nur in eine Richtung (M braucht nichts, F braucht M).
  Wird F vor einem M-Zwischenstand entschieden, kann M den Entscheid wieder öffnen (z. B. Ereignisroute FOMC/CPI).
  → **Vorlage an den Nutzer:** M sofort parallel beginnen und F erst nach einem M-Zwischenstand (Reihenfolge N → O → E → F) —
  eine Änderung von E-218, daher eigene Entscheidung.
  **Entschieden 05.12.2026** (Nutzer: *„Ja, F nach M“*) → **E-219**: N → O → E → F (F nach M-Zwischenstand), M sofort parallel.
  *(Nachtrag **E-283** (16.12.): F vor O und E — zurück zu E-218, weil M abgeschlossen ist; F1–F3.3 = E-283–E-287.)*
- **Überschneidungen:** N ↔ E (N enthält „die drei Stränge“ → N legt Muss/Soll/Kann je Strang fest, E nur die Eckpunkte darüber
  hinaus); M ↔ K (§20.1 Marktphase-Recherche 28.11., K29/K40 → M baut darauf auf); R ↔ F (E-157 *„Marktphasenfrage“*).
- **Nicht geprüft:** Voranalyse G18 §8 und §20.6 im vollen Wortlaut, Wortlaut E-187/E-188, verfügbare Sitzungen bis 08.01.

⚠️ **Keine Anlageberatung:** Alles hier betrifft Bau und Betrieb des Systems; was du mit deinen Positionen tust, entscheidest du.

### 27.6 N, Frage 1 — was „Phase“ und „Marktphase“ meinen (Vorlage 05.12.2026, nichts entschieden)

**Anlass:** Nutzer 05.12. zu A/B: *„finde option B etwas stimmiger“* — und: *„von welcher reden wir Makro? Gesamtmarkt, Finanzmarkt,
Regionen, Zinsen, etc. denke hier müssen wir schärfen und definieren“*. **Gegenprüfung** (zweite Instanz an den Quellen) des ersten
Entwurfs: drei harte Fehler, vier mittlere, alle eingearbeitet und an der Quelle nachgelesen —
(1) „Krypto-Welle 86 Wendepunkte → Statistik möglich“ war überholt: E-151 *„72 Regimewechsel in 12 Jahren“*, E-153 *„Fakt im Lagebild,
kein Auslöser … Kein weiterer Trendfilter“*; ab 2023 nur ≈ 10 Wenden; (2) „Rezession stärkste Größe“ gilt laut E-135 T3 für den
**Nasdaq**, nicht für BTC; (3) „≈ 3 Zyklen“ sind **BTC**-Zyklen, keine Makrozyklen; (4) Makro nur als „Treiber“ mit dem
Auflösungsargument wäre genau der Reflex, den du am 28.11. gerügt hast (§22: *„Ein Auflösungsproblem ist ein Lösungsproblem“*);
(5) Treiberliste ohne Immobilien, Treasury-Finanzierung, Bankenstress (Nachtrag §22); (6) Hebel ↔ Welle passt nicht (Trade ≤ 24 h, die
Welle ist dort konstant = Regimefilter, Fall L2-a); (7) „kausal“ ist durch 2.599 nicht gestützt — die Phase ist **Fakt**, keine Begründung.

**Drei Fragen, die die Definition beantwortet:** wessen Phase · welcher Horizont · wann bekannt.

**Vorschlag V1 — „Marktphase“ besteht aus zwei gleichrangigen Kennzeichnungen:**

| Kennzeichnung | Bezug | Zustände (Vorschlag, Schwellen aus M) | heute (Recherche §20.1, gerundet) |
|---|---|---|---|
| **Kryptophase** | Krypto-Gesamtmarkt, BTC als Leitwert; definiert über den **Kursrückgang** vom Rekord, nie über den Halving-Kalender (Regel 1, E-132) | Aufwärts · Bärenmarkt · Übergang (Boden/Erholung — braucht eine eigene Definition) | Bärenmarkt seit 06.10.2025, ≈ −53 % |
| **Makrolage** | alles außer Krypto (Nutzer 28.11.) | **Geldpolitik:** Straffung · neutral · Lockerung — **Risikoappetit:** Risk-on · Risk-off | Straffung (Fed erhöhte 16.09.), Risk-off (systematischer Risikoabbau) |

**Treiber der Makrolage** (vollständige Liste, Quelle §20/§22): Fed/Zins, Netto-Liquidität/Dollar, Treasury-Finanzierung (QRA,
Treasury-Konto), Aktien/KI (Nasdaq, SOX), Volatilität/Kredit (VIX, Spreads), Bankenstress, Immobilien (US-Hypothekenzins, Gewerbe,
China), Yen-Carry (USD/JPY, BoJ), Energie/Geopolitik (Öl, Krieg, Zölle), Edelmetalle, Stablecoins als T-Bill-Nachfrager.
**Regionen** sind **keine eigene Achse**, sondern Herkunft dieser Treiber (USA: Fed, ETF, Dollar · Japan: BoJ, Yen · China: Immobilien,
PBoC · EU nachrangig); freie Daten je Region sind vorhanden (§22). *(Ersetzt 16.12. durch E-277: Makrolage regional und global, keine Region nachrangig.)*

**Je Horizont:**

| Strategie | Phase, die passt | langsame Phasen |
|---|---|---|
| **Spot** (Monate, Zyklus) | Kryptophase + Makrolage | — |
| **Hebel** (≤ 24 h) | **Tageszustand** (G7-Sichten) und **Ereignisse** — auch Makro-Termine (FOMC, CPI, BoJ, QRA) | nur als **Information** (E-151/E-153: Regimefilter nicht entscheidbar) |

**Was sie ist und was nicht:** ein **Fakt** im Phasenbild (Dashboard, Mail) — keine Begründung (Regel 4), keine Vorhersage
(2.599: nicht vorab erkennbar; Erkennung nur mit Verzug). Ob sie **Regeln wählen** darf, entscheidet **F** (nach M-Zwischenstand,
E-219); bis dahin Vermerk „hängt an F“. Gemessen wird die Makrolage **je Ereignis** (viele Fälle), nicht je Zyklus (§22 Lösungswege).

**Beschreibende Zusatzkennzeichen (Kann):** Volatilitätsregime, Breite, BTC-Dominanz (Niveau über CMC-Wochen ab 2017 zu prüfen;
2.672: keine belegte Sperre), Kopplung BTC–Nasdaq (E-135 T4: *„BTC löst sich 2026 vom Nasdaq“*).

**Folge für Option B (das Raster):** Strategie × Handlungsphase × Assetklasse × Marktphase — je Strategie nur die passende Phase;
in N wird je Marktphase nur eingetragen, **wo die Leistung abweicht** (z. B. Bärenmarkt: Dauer/Tiefe als Rückblick-Statistik;
Straffung: Terminkalender), sonst wird das Raster zu groß.

**Alternativen:** V2 nur Kryptophase (Makro nur Treiber — erster Entwurf, widerspricht 28.11.) · V3 nur Makrolage (die Signale betreffen
Krypto-Assets; der Kryptozyklus fiele heraus).

**Entschieden 05.12.2026:** B (Raster Strategie × Handlungsphase × Assetklasse × Marktphase) und **V1** (Kryptophase +
Makrolage) → **E-220**. Option A (im Chat vorgelegt, hier zur Nachprüfbarkeit): *Phase heißt Einstieg · Führung · Ausstieg;
das Raster ist Strategie × Handlungsphase × Assetklasse, die Marktphase erscheint nur als Information (Phasenbild).*
Nachgeschärft nach Gegenprüfung: beim Hebel füllen Tageszustand und Ereignisse die Zelle, sie gehören nicht zur Definition der
Marktphase (E-170 F-B „neue Information“); Beleg „Makrolage beim Hebel nur Information“ zusätzlich E-133. Nächster Schritt: N, Frage 2.

### 27.7 N, Frage 2 — welche Strategien bilden die Strategie-Achse (Vorlage 05.12.2026, nichts entschieden)

**Weg:** eigene Durchsicht + unabhängige zweite Instanz (eigener Entwurf aus §10, §11, §20, E-148, E-169, E-189, E-190, E-197, G20/G21);
Kernaussagen an der Quelle nachgelesen (E-169 F2/F3, E-190).

| Kandidat | Horizont | Belegstand | Nutzerstand |
|---|---|---|---|
| **Hebel Long** (REGEL0) | Stunden bis 24 h | Einstieg TN/NE (E-139, E-173, E-181, E-184, E-213) · Schutz ATR trägt (2.681) · TP/SL gepaart NIE (W-XII) | Strang 1 zuerst (E-169); läuft, Wiedervorlage E-199 |
| **Hebel Short** | ≤ 24 h | Einstieg TN, echte Richtung (2.696) · Führung/Ausstieg NIE | **zurückgestellt** (E-189) |
| **Spot Kern** BTC/ETH/SOL | Monate–Jahre | Kaufzeitpunkte TN (E-59–E-64, E-132) · Trendallokation NE (E-126) | Sparplan führt der Nutzer (E-148, K-4); immer zugelassen |
| **Spot Alt** | Wochen–Monate | Einstieg TN, Ordnung T · **B4 Abbau T** (E-107) · **B1 Mitnahme ×3 T** (E-100) | läuft; Umsetzung erst, wenn Hebel trägt (E-169 F2, G20) |
| **Multiasset** | je Klasse | keine Messbasis; Kurse aller Klassen erst ab E-207 | offen, „gänzlich anders zu handhaben“ (E-169 F3, G21) |

**Keine eigene Zeile:** **Ereignis** ist ein Auslösertyp quer zu den Strategien (Spot Alt: B3 Upbit-Listing E-103; Hebel: Makro-Termine,
E-220) · **Risiko** (Z-3, W-IV) liegt quer · **W-XIII** prüft Spot über einen Zyklus (Robustheit, E-190), ist keine eigene Strategie ·
**eigene Strategien** (W-XVIII, E-197) sind eine Quelle für Kandidaten, die in vorhandene Zellen fallen (Auswahl in K).

**Möglichkeiten:**
- **S1 (Empfehlung):** Zeilen Hebel Long · Spot Kern · Spot Alt; Hebel Short sichtbar als „zurückgestellt“; Multiasset als Platzhalter
  (Inhalt in E); Ereignis und Risiko quer. *Wirkung:* gleicher Schnitt wie die Landkarte §10 — die vorhandenen Belege lassen sich
  direkt einsortieren; Kern und Alt bleiben getrennt, weil dort Verschiedenes trägt (Alt: B1/B4; Kern: nichts als Regel).
- **S2:** die drei Stränge aus E-169: Hebel · Spot · Multiasset. *Wirkung:* schlanker, aber Spot mischt Kern (Takt-nah) und Alt (B1/B4
  tragen) in einer Zelle — was trägt, verwischt.
- **S3:** wie S1, dazu Ereignis als eigene Zeile (wie §10). *Wirkung:* doppelt mit der Hebel-Zelle (E-220) und der F-Frage (E-170 F-B).

**Für später notiert (nicht Teil dieser Frage):** „Assetklasse“ ist doppelt belegt (Krypto-Klassen Kern/Alt H/M/S gegen G21
Aktien/ETF/Metalle) → Frage 3 · der Sparplan ist ein Takt und darum kein Signal (Regel 1) · Hebel-Horizont uneinheitlich (G18 §8
„24 h bis Tage“ gegen ≤ 24 h) · „Meide“/„Risiko“ aus §20 passen nicht in Einstieg/Führung/Ausstieg · E-169 F2 (Spot erst, wenn Hebel
trägt) betrifft die Umsetzung, nicht die Leistungsliste.

**Entschieden 06.12.2026:** **S1** → **E-221**. Nächster Schritt: N, Frage 3 (Assetklasse).

### 27.8 N, Frage 3 — was „Assetklasse“ auf der Achse meint (Vorlage 06.12.2026, nichts entschieden)

**Weg:** eigener Entwurf, Gegenprüfung durch zweite Instanz an den Quellen (sechs Berichtigungen eingearbeitet, an der Quelle
nachgelesen: `agent/spot_abbau.py` Z. 8–16, `api/bitpanda_kurse.py` Z. 73, `config.py` Z. 72).

**Das Problem:** das Wort ist doppelt belegt — in der Landkarte §10 meint es **Krypto-Klassen** (BTC/ETH/SOL · Altcoins ·
gepoolt), bei G21 die **großen Klassen**. Für diese gibt es schon ein Schema im Code: `config.py` `assetklasse: krypto | aktien |
etf | rohstoffe` (vom Betrieb genutzt). Bitpanda zählt die Gruppe `index` zu **Krypto** (`api/bitpanda_kurse.py` Z. 73).

**Was feststeht und nicht zur Wahl steht:**
- **H/M/S beim Spot** ist im Betrieb definiert (`agent/spot_abbau.py`, B4): Marktwert-Rang (Umlauf × Schluss) **innerhalb des
  B4-Universums** (Binance-Spot + gehaltene Coins außerhalb Binance, ohne Kern, Stablecoins, Sonderwerte) — **H** Rang ≤ 30 an t, t−1M
  und t−2M und ≥ 730 Tage seit dem ersten Kurs · **M** ≤ 100 · **S** Rest; **ohne Umlauf gilt die Umsatz-Klasse**; seit E-212 der
  Umlauf des Stichtags auch für die Vormonate.
- **Beim Hebel ist anders gemessen worden:** Kern · Top 30 (CMC-Rang, zeitrichtig, E-151) · gepoolt (≈ Altcoins, dort liegt fast der
  ganze Befund, §10). H/M/S beim Hebel ist nur **vorgemerkt** (W-XIV, E-191, nach CMC-Rang — andere Quelle, anderes Universum als B4).
- **Einzelasset ist keine Achse:** je Asset 2–3 Einstiege im Median (§10 Punkt 3). Die Bewertung **je Asset samt Gründen** gehört in
  die Mail (Regel 3: dort erwünscht). **Regel 3:** die Klasse ist Geltungsbereich, kein Asset-Rang.

**Möglichkeiten:**
- **A1 (Empfehlung) — je Zeile der Geltungsbereich, in dem dort gemessen wird bzw. der Betrieb läuft:**

  | Zeile | Klassen |
  |---|---|
  | Hebel Long | Kern BTC/ETH/SOL · Altcoins gepoolt (der Befund) · darunter H/M/S als W-XIV vorgemerkt (CMC-Rang) |
  | Spot Kern | eine Klasse |
  | Spot Alt | H · M · S nach B4 (Umsatz-Klasse als Ersatz) |
  | Multiasset (Platzhalter) | bestehendes Schema: Aktien · ETF · Rohstoffe/Metalle — Inhalt in E |

  *Wirkung:* knüpft an das an, was gemessen ist (Hebel) und was läuft (Spot B4, Schema `config.py`); die Leistungsliste kann
  ausdrücken, dass eine Regel je Klasse verschieden wirkt — z. B. B1 Mitnahme ×3: H +8,7 · M −3,2 · S +7,8 Pp (Spot-Voranalyse §31.6;
  ⚠️ gemessen mit Umlauf Stufe 3, Vorgriff vor 21.09.2025 — nur Beschreibung).
- **A2 — nur die großen Klassen** (Krypto · Aktien · ETF · Rohstoffe): Krypto ist **eine** Klasse. *Wirkung:* einfacher, aber Kern
  gegen Altcoins und H/M/S sind nicht mehr ausdrückbar; W-XIV hätte keine Zelle.
- **A3 — zwei getrennte Achsen:** Klasse (Krypto · Aktien · …) **und** Größe (Kern · H · M · S). *Wirkung:* begrifflich am saubersten,
  aber das Raster wächst; für Multiasset gibt es nur Momentwerte der Größe (Yahoo `marketCap`, ohne Historie, Abschaltung geplant K4)
  — die Achse bliebe dort praktisch leer.

**Entschieden 06.12.2026:** **A1** → **E-222**; dazu Nutzervorgabe Short: Hebel Short wird aktive Zeile mit Richtungsschalter (bestehender
Schalter `hebel_richtung_modus` wird übernommen; Bitpanda-Krypto-Short für 2026 nicht bestätigt, Hilfeseite: „future update“).

### 27.9 N, Frage 4 — was in einer Zelle „Leistung“ heißt (Vorlage 06.12.2026, entschieden: L1 → E-223)

**Warum vor dem Füllen:** das Raster steht (E-220–E-222). Bevor Zellen gefüllt werden, muss feststehen, **was** eine Zelle verspricht —
sonst ist das P3-Kriterium *„Zielbild erfüllt“* (E-206) nicht prüfbar.

**Was es schon gibt (nicht zur Wahl):**
- **Drei Stufen der Bewertung** (E-187): A gemessene Befunde · B Rückblick-Statistik je Lage und Asset gegen Schnitt und Band ·
  C LLM-Aufbereitung (ungeprüft gekennzeichnet, urteilt nicht über die Zukunft).
- **Ausweichregel** (E-169): was nicht trägt, bleibt Information in Dashboard und Mail — nie Auslöser, nie Gewicht.
- **Nutzer 24.11.:** Signale bleiben Ziel, feiner je Strategie und Assetebene; *„…kann ich nicht sagen das System wird ohne Signale auskommen“*. **E-197 (28.11.):**
  Mindestziel Dashboard als Funktion, mit Information per Mail, **mit und ohne LLM-Bewertung**.
- **CLAUDE.md:** *„Ein Fakt ist kein Signal“*; Regel 4 *„Ein Fakt ist keine Begründung“*. **Nutzervorgaben:** *jede Mail eine
  Handlung* (Information nur als Zusatz einer Handlung) · *Information nie nur in die GUI* (Mail-Zusatz oder Statusseite).

**Leistungsstufen einer Zelle:** **Signal** (Auslöser mit gemessener Begründung) · **Bewertung** (Potential, Rückblick-Statistik —
ohne Auslöser) · **Information** (Fakten, Phasenbild) · leer. ⚠️ Bewertung und Information erscheinen **nie als eigene Mail und nie
nur in der GUI** — als Zusatz einer Handlungsmail oder auf der Statusseite/Dashboard.

**Möglichkeiten:**
- **L1 (Empfehlung) — je Zelle ZIEL-Stufe und HEUTE-Stufe, dazu Muss/Soll/Kann, Prüfmaßstab und „ausführbar“:** das Ziel darf „Signal“ sein, auch wenn heute nichts
  trägt; bis es trägt, liefert die Zelle nach der Ausweichregel Bewertung oder Information (E-169, E-187). *Wirkung:* Signale bleiben sichtbar als
  Ziel (24.11.), und zugleich ist ablesbar, was am ersten Tag geliefert wird — P3 kann beides prüfen (Rahmen für das Ziel, Inhalt
  für heute). Je Zelle steht dazu, **woran** „trägt“ gemessen wird (Messnorm; laufende Signale zusätzlich beschreibend, E-170 F-A — kein Urteil) und ob sie **ausführbar** ist
  (Hebel Short: nein, solange Bitpanda kein Krypto-Short anbietet — Ziel „Signal“ und Stellung `nur_long` passen so zusammen).
- **L2 — nur Muss/Soll/Kann je Zelle**, die Stufe ergibt sich später aus der Messung. *Wirkung:* knapper, aber offen, ob in einer Zelle
  ein Signal oder nur Information gemeint ist — „Zielbild erfüllt“ bleibt unprüfbar.
- **L3 — nur die HEUTE-Stufe** (Signal nur, wo es trägt). *Wirkung:* ehrlich, aber fast jede Zelle wäre Information; getragen sind
  heute nur Spot Alt B1/B4, der ATR-Schutz beim Hebel und die **Ordnung** des Fortbestands bei Spot Alt (E3, §10 Tabelle) — Signale
  gäbe es, aber nicht das Ziel vom 24.11. (*feiner je Strategie und Assetebene*); offene Zellen hätten keinen Rahmen.

**Muss/Soll/Kann (Vorschlag, gilt für alle Möglichkeiten):** **Muss** = ohne das erfüllt kein Umbau/Neubau das Zielbild (P3-Kriterium) ·
**Soll** = gehört zum Zielbild, darf später kommen · **Kann** = nur wenn Aufwand gering.

**Entschieden 06.12.2026:** **L1** → **E-223** (Nutzer: *„L1 Ziel + Heute“*); die Muss/Soll/Kann-Fassung oben ist mit übernommen.
Nächster Schritt: N, Frage 5.

### 27.10 N, Frage 5 — braucht die Handlungsphase ein „Meiden“? (Vorlage 06.12.2026, gegengeprüft, entschieden: M1 → E-224)

**Warum jetzt:** offen aus §27.7 (*„Meide“/„Risiko“ aus §20 passen nicht in Einstieg/Führung/Ausstieg*). **Risiko** ist erledigt — es
läuft quer (E-221). **Meiden** nicht: der Katalog führt es in der Spalte *Zelle* bei vielen Ideen (§20.2: K2, K3, K4, K7, K8, K9, K17,
K29, K30, K36, K37, K38, K39, K40; §20.3: K41). §19.1 (nach Bilanz Gesamt B.3): *was trägt, liegt im Querschnitt und auf der
Meide- und Ausstiegsseite — als **Schadensbegrenzung**, nicht als Rendite-Vorsprung*; *im Zeitpunkt des Einstiegs trägt nichts*.
Mit L1 (E-223) braucht jede Zelle **eine** Heute-Stufe — darum muss vor dem Füllen klar sein, wo „nicht einsteigen“ steht.

**Was „Meiden“ heißt:** eine Lage, in der ein Einstieg **unterbleiben** soll (Kaufsperre), **ohne** dass ein Bestand da ist.
*Eigene Abgrenzung für das Raster:* wer einen Bestand verkauft oder abbaut, steht in Führung/Ausstieg (B3 Upbit-Listing → „X
verkaufen“, E-103; B4 Abbau; B1 Mitnahme) — der bisherige Sprachgebrauch fasst B1/B3/B4 als **„Führung“** (E-102, G18 §8); die
Ordnung des Fortbestands ist Information, kein Kaufsignal (§19.1).

**Was auf der Meideseite heute belegt ist — ehrlich:** was laut §19.1 trägt (B1, B4, Ordnung, ATR), liegt auf Führung, Ausstieg und
Schutz, **nicht** bei einer Kaufsperre ohne Bestand. Dort gibt es genau eine registrierte Regel: **`oi_aenderung`** — Register
*trägt*, nach dem Messstandard (letzte Messung 11.09.), registriert auf `bewegung_r` H20 = **20 Handelstage** (dort auf H5 = 5 Tage nicht tragend, Kandidatenregister 06.09.); auf `barriere` trägt sie im Richtungskanal H1–H5 Tage (D3); auf der **24-h-Stundengeometrie ohne Befund** (2.665) — *Berichtigung 06.12. nach Gegenprüfung zu §27.11: H20/H5 sind Tage*; live war sie Einstiegssperre im alten Weg (`agent/rollen_gate.py`:
*sperrt das OBERSTE Fünftel · nur Einstieg · nicht bei Bestand*). Dazu **funding Vortag ≥ P95** als Sperre (2.665, hält; Prüfung
außerhalb des Suchzeitraums fehlt, 2022 nicht prüfbar, 2.666). **Grenzen:** 20 Handelstage gegen das Hebel-Messfenster 24 h (auf
24 h ohne Befund) · die alte Kette ist stillgelegt (E-164) · ein Querschnitts-Fünftel ist beim Hebel R3-nah (Schwellen selbstbezogen je
Asset, §20 Regeln). Eine Meide-Spalte schafft also den **Platz**, nicht den Inhalt — ob dort etwas trägt, ist F/K und die Messung im
Grundsatz.

**Für jede Möglichkeit gilt:** ein Meide-Eintrag **unterdrückt** einen Einstieg nur, wenn seine Heute-Stufe **Signal** ist; als
Bewertung/Information **kennzeichnet** er nur (E-169: nie Auslöser, nie Gewicht). Er ist keine eigene Mail über Werte, die man nicht
hält — Zusatz der Einstiegsmail und Statusseite.

**Möglichkeiten:**
- **M1 (Empfehlung) — Meiden als eigene Handlungsphase vor dem Einstieg:** Meiden · Einstieg · Führung · Ausstieg. *Wirkung:* der
  Katalog nennt „Meide“ schon als eigene Zelle — die Ideen lassen sich ohne Umbenennung einsortieren; die Einstiegszelle bleibt bei
  *„wann handeln“*, Ziel- und Heute-Stufe bleiben je Zelle eindeutig. Das Raster wächst um eine Spalte.
- **M2 — Einstieg mit zwei Unterzeilen „Auslöser“ und „Sperre“**, jede mit eigener Ziel- und Heute-Stufe. *Wirkung:* inhaltlich
  fast gleich wie M1, keine neue Spalte; die Sperre ist an den Einstieg gebunden (wo es keine Einstiegsregel gibt, z. B. Spot Kern,
  hängt sie in der Luft), und die Katalogspalte „Meide“ müsste übersetzt werden.
- **M3 — Meiden quer wie Risiko** (keine Spalte, je Zeile ein Vermerk). *Wirkung:* keine Ziel-Stufe je Strategie; die Ideen sind aber
  strategiegebunden (Hebel: OI, Funding; Spot Alt: Upbit-Warnhinweis, Liquiditätsschwund) — passt schlecht.
- **M4 — „Abwehrseite“: Meiden und Ausstieg zusammen** (Gruppierung wie §19.1). *Wirkung:* weniger Spalten, aber eine Zelle mischt
  Handlungen mit Bestand (verkaufen, eigene Mail) und ohne Bestand (nur Zusatz) — und Heute-Stufen, die verschieden sind (B3/B4
  tragen, Kaufsperre kaum).
- **M5 — jetzt nicht festlegen**, beim Füllen bzw. in K entscheiden. *Wirkung:* das Füllen beginnt sofort, aber die Frage kommt beim
  ersten Katalogeintrag „Meide“ wieder, dann ohne Raster.

**Beim Füllen zu beachten:** beim Spot Kern wäre ein Meide-Eintrag eine Handlung (*Sparrate aussetzen*) — das berührt E-148 (Raten-Mail
und Klima-Ampel nicht gebaut) und E-132 (Kaufzeitpunkte Kern tragen nicht).

**Danach noch offen vor dem Füllen** (aus §27.7): Hebel-Horizont (G18 §8 *„24 h bis Tage“* gegen REGEL0 24 h) · Spot Kern: der
Sparplan ist ein Takt und darum kein Signal (Regel 1, E-148).

**Entschieden 06.12.2026:** **M1** → **E-224** (Nutzer: *„M1 eigene Spalte“*). Handlungsphase: Meiden · Einstieg · Führung · Ausstieg.

### 27.11 N, Frage 6 — der Horizont der Hebel-Zeilen (Vorlage 06.12.2026, gegengeprüft, entschieden: HZ1 → E-225)

**Warum jetzt:** offen aus §27.7 (G18 §8 *„24 h bis Tage“* gegen ≤ 24 h). Ohne Horizont ist der Prüfmaßstab einer Hebel-Zelle
(E-223) nicht bestimmt — „trägt“ heißt immer „trägt auf Horizont H“.

**Zwei Größen, die bisher vermischt wurden (Gegenprüfung):**
- **Messfenster** = über welchen Zeitraum nach dem Einstieg gemessen wird, ob die Regel trägt → der **Prüfmaßstab** der Zelle.
- **Haltedauer** = wie lange die Position im Betrieb offen bleibt → gehört zu **Führung und Ausstieg** der Regel.

**Was feststeht:**
- **E-6 (27.09.):** das Hebel-**Messfenster** ist **24 Stunden** (sechs Fenster 6–120 h gemessen, Optimum H12–H24, obere Kante
  gewählt). Wörtlich: *„H24 ist das Messfenster, nicht die Haltedauer. Die Positionsführung darf weiter 0–5 Tage laufen.“* Dazu
  Nutzervorgabe (2.642): der Horizont ist *kein Eingang der Bewertung, sondern ein Messfenster*.
- **REGEL0 im Betrieb:** Haltedauer 24 h ohne Ziel und Stop — Betriebsregel über Schritt7 §23.68, nicht aus E-6 (G18 §1;
  `agent/regel0_mail.py`, `regel0_messstand.REGEL_H = 24`). Erinnerungen bei 24 h und 72 h (E-123).
- **E-170 F-B übernimmt G18 §4:** *Führung und Ausstieg je Regel* — *„REGEL0: 24 h; Ereignisregel: eigener Ausstieg“*. Vorgemerkt:
  TP/SL gepaart W-XII (E-189), Ereignis-Ausstieg W-XV (E-192).
- **Länger halten, gemessen (§23.68, als Fakt in der Mail):** 2025–26 kostete jeder weitere Tag über 24 h 0,3–0,4 %, 2024 umgekehrt —
  *vorab nicht erkennbar*. **Liquidationsnähe bei 5x:** 0,4–0,6 % der Einstiege binnen 24 h, **12–13 % binnen 7 Tagen**; die
  ATR-Hebelstufe zielt auf die *„erste Liquidation binnen 24 h“* (`agent/regel0_rechnung.py`, Modell K6/2.681) — eine mehrtägige Regel braucht eine eigene Stufe.
- **Messbarkeit:** Blöcke = Tage ÷ max(15 T, 3×H); auf einem Zeitraum von ≈ 1 Jahr ist beim Hebel nur bis **H = 5 Tage** messbar, mit zwei Zeiträumen bis H = 7–10 (G7-Messplan G7-1; *Berichtigung 06.12. nach Gegenprüfung: vorher absolut formuliert*).

**Möglichkeiten:**
- **HZ1 (Empfehlung) — Messfenster je Regel, vorab im Messplan festgelegt, Vorgabe 24 h, Obergrenze 5 Tage; Haltedauer je Regel aus
  ihrem Ausstieg:** REGEL0 bleibt 24/24 h; eine Ereignis- oder Meide-Regel darf ein längeres Fenster haben, wenn es **vor** der
  Messung festgelegt ist (kein Suchen des besten H — Suchpreis). Mehrtägig heißt: eigene ATR-Stufe für die Liquidation binnen H.
  *Wirkung:* setzt E-6 (Messfenster ≠ Haltedauer) und E-170/G18 §4 zusammen um; G18 §8 *„24 h bis Tage“* bleibt als Rahmen;
  Ereignisregeln, W-XII und W-XV haben Platz. Kosten längeren Haltens bleiben nachgelagert (Regel 2), die Liquidationsgefahr ist
  dagegen Schutz und Teil der Regel.
- **HZ2 — Messfenster fest 24 h für alle Hebel-Regeln, Haltedauer je Regel:** E-6 wörtlich plus G18 §4. *Wirkung:* einheitlich, alle
  bisherigen Hebel-Messungen passen; eine Regel, deren Wirkung sich über Tage entfaltet (z. B. Ereignisse, OI-Aufbau: auf 24 h ohne
  Befund, auf 1–5 Tagen im Richtungskanal tragend), würde am falschen Fenster gemessen.
- **HZ3 — Messfenster und Haltedauer fest 24 h (die REGEL0-Form für alle):** *Wirkung:* am einfachsten; **ändert E-170/G18 §4**
  (Ereignisregel mit eigenem Ausstieg) und widerspricht E-6 (*Führung 0–5 Tage*); G18 §8 *„bis Tage“* wäre zu streichen.
- **HZ4 — zwei Hebel-Zeilen „kurz (≤ 24 h)“ und „mehrtägig (bis 5 T)“:** *Wirkung:* der Unterschied ist sichtbar, aber das Raster
  wächst um zwei Zeilen (Long und Short), die mehrtägige wäre heute fast leer; inhaltlich leistet HZ1 dasselbe je Zelle.

Regel 1 ist nicht berührt: eine Haltedauer ist eine Ausstiegsregel, kein Einstiegsauslöser.

**Danach offen vor dem Füllen:** Spot Kern — der Sparplan ist ein Takt und darum kein Signal (Regel 1, E-148).

**Entschieden 06.12.2026:** **HZ1** → **E-225** (Nutzer: *„HZ1 je Regel vorab“*). Messfenster je Regel vorab (Vorgabe 24 h, bis 5 T),
Haltedauer aus dem Ausstieg der Regel; Haltedauer über 24 h = eigene ATR-Stufe (Liquidation binnen der Haltedauer).

### 27.12 N, Frage 7 — Spot Kern: wo steht der Sparplan im Raster? (Vorlage 06.12.2026, gegengeprüft, entschieden: K2 (Lesart) → E-226)

**Warum jetzt:** offen aus §27.7 (*„der Sparplan ist ein Takt und darum kein Signal (Regel 1)“*). Die Zeile Spot Kern steht (E-221,
eine Klasse E-222). Ohne Klärung würde beim Füllen der Sparplan selbst als Einstieg eingetragen.

**Was feststeht:**
- **Regel 1:** der Takt ist nie Signalgeber (Verstoß: *„alle 14 Tage kaufen“*). Für den Spot abgestimmt (Spot §8.10, E-64): *„Der
  Kauftag ist der **Zuflusstag**, also eine Kapitaltatsache. Das Klima bestimmt nur das **Wie viel**.“* — eine Lage, die am
  Ratentermin wirkt, verletzt Regel 1 nicht.
- **Der Sparplan läuft beim Nutzer** — monatlich je Asset ein kleiner Betrag, noch nicht 70/20/10 (E-148). **Nicht gebaut:** Raten-Mail,
  Ausgleich über die Raten, Klima-Ampel/K1 im Betrieb. Gebaut nur K-4 = Kern aus der alten Spot-Kette (E-148, gebaut E-152; *nicht*
  das K-4 „echter Boden“ aus E-61). Für REGEL0 und Hebel ist der Kern immer zugelassen.
- **Kaufseite, gemessen:** gegen regelmäßiges Kaufen gewinnt **keine** Klima-Regel — weder Warten (F2) noch Gewichten der Rate nach dem
  Klima (F3: BTC in 3 von 8 Starts ≥ DCA, ETH in 4 von 8; Nullwelt Start 2017 Rang 0,000, Start 2021 0,75), alle Epochen (Spot §8.11).
  Spot §10.2: *„Regelmäßiges Kaufen ist damit die **begründete Grundlage** der Kaufseite“*. Drei Blicke auf dieselben Daten — eine
  weitere Kaufregel dort wäre Kurvenanpassung; ein neuer Anlauf braucht *neue Daten* oder *eine andere Frage* (§8.11). REGEL0 als
  Kaufzeitpunkt geplanter Käufe trägt nicht (E-132); die Trendallokation BTC ↔ EURCV trägt nicht (E-126).
- **Verkaufsseite:** K1 (*„Die starke Überhitzung kippt (…) – Teilverkauf erwägen“*) und der Rückkauf in der Zone sind als **Hinweis**
  beschlossen, nie automatisch (E-69). Gemessen über 2–3 Zyklen, die Wirkung hängt praktisch an **einem** Ereignis (2021) (Spot §12.9).
  Nicht gebaut (E-148). K1 im ETF-Markt ist nur vorwärts prüfbar, nicht Teil von W-XIII (E-190). Der Zyklus bleibt Fakt (E-132).
- **Messbarkeit:** unter der Messnorm braucht der Spot lange Prüfzeiten (Spot-Einstieg H = 20 T ≈ 3,3 Jahre, H = 90 T ≈ 15 Jahre, §23).
- **Vorgaben:** je Zelle Ziel- und Heute-Stufe, Prüfmaßstab Messnorm (E-223); *„…kann ich nicht sagen das System wird ohne Signale
  auskommen“* (24.11.); Spot braucht Einstieg **und** Führung je Bestand (08.10., E-85); Spot K-5: *Erfolg gegen DCA mit gleichem
  Kapital* (E-61).

**Lesart (Folgerung, keine Entscheidung):** der Sparplan ist weder Signal noch Zelle, sondern der **Nullpunkt** der Zeile — so wie beim
Hebel die Drift. Prüfmaßstab bleibt die Messnorm (E-223); verglichen wird gegen **regelmäßiges Kaufen mit gleichem Kapital** (K-5), bei
Führung und Ausstieg gegen **Halten ohne Verkauf** (so gemessen in Spot §12.9).

**Möglichkeiten:**
- **SP1 (Empfehlung) — Sparplan als Grundlinie und Nullpunkt, außerhalb der Zellen:** der Nutzer führt ihn weiter, das System meldet ihn
  nicht (keine Raten-Mail, E-148). Die Zellen der Zeile tragen nur, was das System **über den Sparplan hinaus** begründen soll —
  Meiden: Rate aussetzen oder verringern · Einstieg: Zusatzkauf · Führung: Gewichtung BTC/ETH/SOL · Ausstieg: Teilverkauf und Rückkauf
  (K1). Ziel-Stufen erst beim Füllen. *Wirkung:* Regel 1 gewahrt; der Kern kann ein Signal-Ziel haben — realistisch am ehesten im
  Ausstieg (K1 offen). Meiden/Einstieg über das **Klima** sind der gemessene Weg F2/F3 (trägt nicht, dreimal angesehen) — dort nur mit
  **neuer Information**, nicht mit dem Klima. Unter der Messnorm ist ein Kern-Signal auf Sicht kaum erreichbar (Prüfzeit Jahre). Ein
  Meide- oder Einstiegssignal zur Rate wäre faktisch eine bedingte Raten-Mail und berührt E-148 (so schon E-224).
- **SP1b — wie SP1, aber Ziel-Stufen jetzt festlegen:** Meiden und Einstieg Ziel **Information** (gemessen, drei Blicke), Führung und
  Ausstieg Ziel **Signal** (K1, Gewichtung offen). *Wirkung:* ehrlicher Rahmen sofort; legt aber vor dem Füllen fest, was E-223 dem
  Füllen zuordnet, und schließt ein Kauf-Signal mit neuer Information vorab aus.
- **SP2 — Sparplan als Einstiegszelle („Nutzerhandlung“), die Lage gewichtet die Rate am Termin** (Fassung 3, E-64). *Wirkung:* bildet
  ab, was der Nutzer tut; mit Regel 1 vereinbar (Takt = Zufluss, §8.10). Aber der Nullpunkt steht selbst in der Zelle — der Vergleich
  gegen das regelmäßige Kaufen fehlt, und das Gewichten ist gemessen und schlägt es nicht (§8.11): die Zelle hätte heute ein Ziel ohne
  Weg.
- **SP3 — Spot Kern nur Information** (Ziel-Stufe Information in allen Zellen): Klima, Zyklus, K1 als Fakt, nie ein Signal. *Wirkung:*
  am einfachsten, deckt sich mit E-69 (K1 nur Hinweis), E-148 und Spot §8.11 (*„Das Ob bleibt beim Nutzer“*); das System behält
  Signale über Hebel und Spot Alt. Schließt aber für den Kern ein Signal-Ziel aus, auch für die offene Verkaufsseite (K1).
- **SP4 — keine Zeile Spot Kern;** der Kern nur in den Hebel-Zeilen, der Sparplan ganz außerhalb. *Wirkung:* kleineres Raster; ändert
  E-221 (S1) und E-222; Teilverkauf (E-68 D2) und Rückkauf (E-69) hätten keinen Platz.

**Nutzer 07.12.2026** (Frage nicht verstanden, dazu die fachliche Haltung): *„denke der Sparplan DCA sollte vor allem primär in einem
tiefen bärenmarkt - siehe aktuell erfolgen sind gerade vor tagen in einen bodenbereich gefallen hier sollte maximales DCA erfolgen also
gewichteter kauf am Boden.“*

**Einordnung (nichts entschieden):** damit ist die Raster-Frage inhaltlich beantwortet — der gewichtete Bodenkauf ist die
**Einstiegszelle** der Zeile Spot Kern, über den Sparplan hinaus, Ziel **Signal** (Form SP1). Offen ist, **woher das Mehr am Boden
kommt**, denn davon hängt der Prüfmaßstab ab:
- **K1 umverteilen** — gleiche Summe, in teuren Zeiten weniger, am Boden mehr: das ist **Fassung 3** (E-64), Maßstab DCA mit gleichem
  Kapital — gemessen, trägt nicht. *Woran* (Spot §8.11): das Klima war in den stärksten Anstiegsjahren am teuersten (2017 q 0,90 bei
  +1296 %, 2021, 2024) und hielt dort Geld zurück; am Boden 2022 kaufte es viel, während der Kurs weiter fiel. Der Trend über ein Jahr
  ist bei Krypto stärker als die Rückkehr zum Mittel; das Klima gewinnt nur an den seltenen Wendepunkten.
- **K2 zusätzliches Geld am Boden** — die Rate läuft unverändert weiter, am Boden kommt eine **Reserve** dazu (z. B. aus dem
  Teilverkauf bei Überhitzung, E-68 D2 (b) *„Geld für den nächsten Boden“*, Rückkauf E-69). Maßstab: ein Euro am Boden gegen einen
  Euro an beliebigen Tagen. Bisher nur der Zonen-Ertrag gemessen (F2-H1, seit 2017 nicht gestützt: BTC 180 T +19 Pp Rang 0,65; ab
  2023 als Auskunft +37 Pp Rang 0,94) und das Messer-Risiko (F2-H2: nach Zonenbeginn bei BTC in 2 von 4 Episoden noch −20 % und mehr).
  *Berichtigung 07.12. nach Gegenprüfung:* das ist **nicht** die „andere Frage“ aus §8.11 — „Euro am Boden gegen Euro an beliebigen
  Tagen“ ist genau F2-H1, gemessen und nicht gestützt; neu prüfbar nur vorwärts. Gemessen wird nicht in P2 (E-216).
- Was feststeht: das Klima **beschreibt** die Böden gut (Zone an den echten Böden 3 von 4, auch 2026; §8.11) — als Fakt in der Mail.

**Danach:** alle aus §27.7 offenen Punkte sind entschieden — das Füllen der Zellen beginnt (je Zeile, Belege aus §10 und §20).

**Entschieden 07.12.2026:** **K2** (als K2 gelesen) → **E-226** (Nutzer: *„ja stärker investieren“*). Sparplan = Grundlinie; Einstiegszelle
Spot Kern = gewichteter Kauf am Boden mit zusätzlichem Geld; Ziel Signal nur als Einordnung; Vergleich je Herkunft der Reserve.

### 27.13 N, Frage 8 — woran erkennt das System den Boden? (Vorlage 07.12.2026, gegengeprüft; neu gefasst in §27.13 b, nichts entschieden)

Nutzer 07.12.: *„wie messen wir den boden es gibt hier realised und weitere marken die man anwenden kann um die bodennähe zu messen -
der Zeitraum bisher war 4 Jahre je Zyklus was sich ändern könnte aber die Bodenbereiche sollte das System kennen.“*

**Warum jetzt:** die Einstiegszelle aus E-226 braucht ein Bodenmaß; ohne es ist die Zelle nicht prüfbar.

**Was das System schon kennt — zwei Bodenmaße** (Spot-Voranalyse, 05./06.10.2026; gemessen, im Betrieb nicht gebaut, E-148):
- **Zone A** (§8.6): A1 MVRV-Perzentil ≤ 20 % · A2 Drawdown vom Allzeithoch in Einheiten der Jahresschwankung, Perzentil ≥ 80 % · A3
  Kurs ÷ 200-Wochen-Schnitt, Perzentil ≤ 20 % · *Zone an* = 2 von 3. Perzentile im **wachsenden Fenster** ab 2013, keine festen Schwellen.
- **Klima q** (§8.10, E-64): Mittel derselben drei Perzentile, 0 = billig wie nie. Darauf der beschlossene **Rückkauf in der Zone**
  (E-69, Spot §12, Fall b2): **gestaffelt, ⅓ bei q ≤ 0,20 / 0,10 / 0,05**, Rest nach 12 Monaten ohne tiefere Stufe — als Hinweis.
- **Der realisierte Preis steckt in beiden:** MVRV = Marktwert ÷ realisierter Marktwert = Kurs ÷ Realized Price (CoinMetrics frei,
  `CapMVRVCur`; Realized Price = `PriceUSD` ÷ MVRV).
- **Wende B und Klima-Ampel** (§8.3/§8.6): B1 Breitensprung · B2 über dem 200-Tage-Schnitt mit steigender Steigung · B3 höheres Tief;
  Ampel *Kapitulation · Bodenbildung läuft · Wende bestätigt · Aufwärtstrend · überhitzt*.
- **Geltung:** das Klima kommt aus BTC und gilt für den ganzen Kern (E-64; ETH mit eigenem q gleichwertig, 0,94–1,04). Daten am Desktop
  nur BTC/ETH (`data/_spot/coinmetrics.db`, Stand **04.10.2026**); **SOL ohne MVRV**. Am NB fehlt die CoinMetrics-Historie ab 2013
  (für A1–A3), die Betriebskopie hat 500 Tage (Spot §10.4).

**Was gemessen ist — ehrlich:**
- **Böden** aus den Daten gefunden (§8.7): 15.12.2018 · 12.03.2020 · 20.07.2021 · 09.11.2022 · 30.06.2026 *vorläufig*. Zone an bei
  **3 von 4** (nicht 07.2021, Zwischentief). ⚠️ **Boden 2026 offen:** laut §20.1 (Recherche 28.11., Nachrichtenzahlen, ungeprüft) lag
  das Tief bei ≈ 55.100–55.700 $ am **21.11.** — unter dem Schluss vom 30.06. (58.525 $) und binnen 180 Tagen; der 30.06. wäre dann ein
  Zwischentief. Ob die Zone heute an ist, ist **ungeprüft** (Daten bis 04.10.; Nachladen = Abruf, Nutzerentscheid).
- **Die Frage von E-226 ist gemessen** (§8.9 **F2-H1**, Zone-Tage gegen alle Tage seit 2017): **nicht gestützt** — BTC 180 T +19 Pp
  (Rang 0,65), 365 T +9 Pp (0,60); ETH −69 Pp (0,33) und −244 Pp (0,23). Ab 2023 als Auskunft BTC +37/+67 Pp (0,94).
  Die höheren Zahlen aus §8.7 (2018 +152 Pp … 2026 +36 Pp) rechnen im Zyklusfenster „Tief ±365 T“ — **mit Vorgriff** (E-62).
- **Fallendes Messer** (F2-H2): nach Zonenbeginn bei BTC in 2 von 4 Episoden noch −20 % und mehr (2018 −30 %, 2022 −46 %), bei ETH in
  8 von 11. 2021: eine Zone im Juni 2022 kostete −23 % über 180 T (§8.7).
- **Wende:** 3 von 4 binnen 120 T, dann 30–78 T und +46 bis +99 % nach dem Tief; 2018 erst nach 154 T; 2026 nach 65 T bei +39 %.
  Fehlalarm 2 von 11. Folgeertrag an Wendetagen nur in 1 von 4 über dem aller Tage (H4).
- **Feste Schwellen 2026:** MVRV < 1 und Kurs unter Realized Price (~53.100 $) haben **nicht** ausgelöst (MVRV 1,10, §8.2). Der
  **200-Wochen-Schnitt wurde dagegen unterschritten** (30.06.: Kurs ÷ 200-W-Schnitt 0,94; nachgerechnet 07.12. aus `coinmetrics.db`).
  Drawdown −54 % statt −77 bis −87 % an den Zyklusböden 2018/2022. Laut §8.2/§16.1: feste Schwellen veralten, Ausschläge (Pi Cycle,
  MVRV, Mayer, Puell) werden je Zyklus kleiner — Quelle ist **ein** nicht begutachteter Text (arXiv 2607.26188), der zugleich die
  Halving-Zeitstruktur für stabil hält und einen Boden 05.10.–16.11.2026 vorhersagt (Auskunft).
- **Mehrfachtesten:** drei Blicke auf dieselben Zyklen (§8.11); ein neuer Lauf dort ist Beschreibung (E-63). Unabhängig nur **vorwärts**
  (Boden 2026 ff.) und teilweise ETH.
- ⚠️ **Messnorm:** bei H = 180 T ist ein Block 540 T — weniger als 20 Blöcke, also **nie ein Befund**. Ein Ziel „Signal“ (E-226) ist mit der
  Messnorm für den Bodenkauf **nicht erreichbar**; die Heute-Stufe bliebe Bewertung oder Information — außer es gilt ein eigener
  Prüfmaßstab für seltene Ereignisse (Ereignis vorab, Zustand bewerten, einen Zyklus auslassen, §8.2). Das ist eine **eigene Frage**.

**Weitere Marken** (Nutzerhinweis „und weitere“), nach Datenlage (`api/onchain.py`, geprüft 08.07.2026):
- **aus freien Daten herleitbar:** Realized Price (Kurs ÷ MVRV) · NUPL = 1 − 1/MVRV — als Perzentil **gleich A1**, bringt nichts Neues ·
  Mayer-Multiple (Kurs ÷ 200-Tage-Schnitt, aus dem Kurs).
- **Lücke ohne Ersatz:** SOPR.
- **ungeprüft:** Realized Price der Kurz- und Langfristhalter, Puell, Hash Ribbons — Datenquellen-Inventar vor jedem Bau, nur kostenfrei,
  robots.txt und Bedingungen vorab.

**Möglichkeiten:**
- **BM1 (Empfehlung) — die q-Stufen aus E-69 sind das Bodenmaß für Einstieg und Rückkauf:** ⅓ bei q ≤ 0,20 / 0,10 / 0,05; q enthält den
  Realized Price (über MVRV), Drawdown und 200-W-Schnitt; weitere Marken nur als zusätzliche Bestandteile im selben Perzentil-Schema
  (Kandidaten in den Katalog §20, Datenlage vorab). *Wirkung:* **ein** Bodenmaß im System statt zwei; schließt an den beschlossenen
  Rückkauf an (passt zur Reserve aus dem Teilverkauf); die Staffel mildert das Messer-Risiko; Lage statt Kalender, kein fester Wert.
  Dagegen: als Euro-am-Boden-Regel ungemessen; der Teilverkauf-Rückkauf hängt an einem Ereignis (§12.9); nachweisbar nur vorwärts.
- **BM2 — Zone A (2 von 3) als Bodenmaß:** wie in §8.6. *Wirkung:* die einfachere An/Aus-Aussage, an 3 von 4 Böden an; aber gemessen und
  **nicht gestützt** (F2-H1), keine Staffel, und neben den q-Stufen des Rückkaufs ein zweites Bodenmaß.
- **BM3 — klassische feste Schwellen** (Kurs unter Realized Price, MVRV < 1, 200-Wochen-Schnitt unterschritten). *Wirkung:* verständlich,
  verbreitet; 2026 hätten Realized Price und MVRV **nicht**, der 200-W-Schnitt **schon** ausgelöst; Schwellen sind an 3–4 Zyklen angepasst.
- **BM4 — Bodenfenster aus dem 4-Jahres-Zyklus** (Zeit seit Halving oder Hoch). *Wirkung:* einfach; der Kalender wäre Auslöser —
  verstößt gegen Regel 1 und bricht, wenn sich der Rhythmus ändert. Zulässig nur als Fakt in der Mail.
- **BM5 — Zone und Wende gestaffelt:** ein Teil der Reserve in der Zone, der Rest bei bestätigter Wende (vgl. F2-V3). *Wirkung:* mildert
  das Messer-Risiko; der Wende-Teil kommt 30–78 T und +46 bis +99 % nach dem Tief (H4: 1 von 4). Nur bei der Wende zu kaufen wäre kein
  Bodenkauf mehr.

**Danach offen:** (1) **Prüfmaßstab für seltene Ereignisse** — sonst bleibt „Signal“ beim Bodenkauf unerreichbar · (2) Herkunft und
Einsatz der Reserve (beim Füllen) · (3) die Lesart K2 kurz bestätigen (E-226).

#### 27.13 b Neufassung nach dem Nutzerbild (07.12.2026, gegengeprüft, nichts entschieden)

Nutzer 07.12.: *„ich stelle mir das so vor - für dich zur info BTC war am 04.12.26 bei ca 41K Dollar sparpläne laufen nicht im bullenmarkt weiter bzw. durch z.B. kaufen und DCA bis max 70 k und in seltenen Absturzphasen, das maximum herausholen.“*

**Was sich damit ändert:** der Sparplan selbst wird bedingt — das widerspricht E-226 (Sparplan *keine Zelle*, *keine Raten-Mail* E-148,
SP2 nicht gewählt). Darum zuerst **Frage 8 a** (bedingter Sparplan ja/nein), danach **Frage 8 b** (woran Pause und Absturz hängen).
Offen bleibt zusätzlich, woher das Mehr im Absturz kommt (ausgesetzte Raten · zusätzliches Geld · ausgesetzte Raten bleiben außerhalb).

**Zahlen** (`data/_spot/coinmetrics.db`, nur lesend, nachgerechnet und gegengerechnet 07.12.; Daten bis **04.10.2026**):
- Realized Price am 04.10. ≈ **53.700 $**. 70.000 $ ≈ 1,30 × Realized Price ≈ 1,06 × 200-Wochen-Schnitt ≈ −44 % vom Rekord (124.824 $,
  06.10.2025). 41.000 $ (04.12., Nutzerangabe, nicht nachgeprüft) wären **bei unverändertem Realized Price** ≈ 0,76 × (im Absturz kann er
  sinken). §27.13 nannte das Tief vom 21.11. (≈ 55 k, §20.1) — laut Nutzerangabe (41 k am 04.12.) überholt; der Boden 2026 ist offen.
- **MVRV-Tief an den Böden:** 2015 0,56 · 2018 0,69 · 2020 0,88 · 2022 0,75 · Juni 2026 1,10 — keine stetige Folge.
- **MVRV am Kurshoch:** 2013 4,72 · 2017 4,43 · 11.2021 2,85 · 12.2024 2,68 · 10.2025 2,29 — die Hochs werden deutlich kleiner.
- **Tage mit MVRV ≤ 1,3:** seit 2015 27 %, seit 2023 nur **17 %** (≤ 1,0: 14 % · ≤ 0,8: 2,6 % seit 2015). Rückwirkend hätte 1,3 × die
  Pause schon am **17.03.2023 bei 27.450 $** begonnen.
- Realized Price am Boden 2022 ≈ 20.900 $ — eine feste Dollargrenze verliert ihren Sinn von Zyklus zu Zyklus.

**Gemessen** (Spot §8.9, §8.11): Pause ≈ Fassung 2 (warten), Stufen am Zuflusstag ≈ Fassung 3 (gewichten) — **beide tragen nicht** gegen
DCA mit gleichem Kapital; Ursache: in den stärksten Anstiegsjahren war es am teuersten (q 2017 0,90, 2021 0,79, 2024 0,65), dort hätte die
Pause Geld zurückgehalten. Ob ein breiteres Fenster weniger Wartekosten hat, ist **Vermutung** (seit 2023 ist es kaum breiter). Neu
prüfbar nur vorwärts (E-63); nicht in P2 (E-216).

**Frage 8 a — soll der Sparplan selbst bedingt werden?** — *entschieden 07.12.: **P1** → **E-227** (Nutzer: „P1 ja, bedingt“)*
- **P1 (Empfehlung) — ja, als E-227:** Meiden = Rate aussetzen im Bullenmarkt · Einstieg = Rate darunter, Maximum im Absturz (E-224 sah
  *„Sparrate aussetzen“* schon vor). Nullpunkt bleibt **DCA ohne Bedingung**. Eine Mail nur beim **Wechsel** (aussetzen · wieder
  aufnehmen · Maximum), sonst Statusseite (E-223, *jede Mail eine Handlung*). *Wirkung:* bildet die Nutzerstrategie ab; ändert E-226
  und E-148 (bedingte Raten-Mail); Heute-Stufe ehrlich: gemessen trägt die Pause nicht — das steht in der Zelle.
- **P2 — nein, E-226 bleibt:** Sparplan unverändert, nur der Bodenkauf zusätzlich. *Wirkung:* nichts ändert sich an E-148; das Nutzerbild
  „Pause im Bullenmarkt“ hat keinen Platz.
- **P3 — die Pause als Information:** das System zeigt Phase und Grenzen auf der Statusseite, aussetzen entscheidet der Nutzer selbst.
  *Wirkung:* E-148 bleibt (keine Raten-Mail); kein Signal für die Pause, nur für das Maximum im Absturz (E-226).

#### 27.13 c Die Wechselmail (Vorlage 07.12.2026, nach Gegenprüfung von E-227, entschieden: WM1 → E-228)

**Warum:** E-227 sieht eine eigene Mail beim Wechsel vor (aussetzen · wieder aufnehmen · Maximum). Laut **E-224** unterdrückt ein
Meide-Eintrag einen Einstieg nur, wenn seine Heute-Stufe **Signal** ist; laut **E-223** erscheinen Bewertung und Information *„nie als
eigene Mail“* (Ausweichregel E-169: nie Auslöser). Die Heute-Stufe der Pause ist **nicht** Signal (verwandte Messungen tragen nicht, die
Pause selbst ist ungemessen). Das stand in der Vorlage P1 nicht.

**Möglichkeiten:**
- **WM1 (Empfehlung) — Ausnahme für Spot Kern, ausdrücklich:** eigene Mail beim Wechsel als **Hinweis mit Vorbehalt** (*„gemessen nicht
  belegt“*), wie der K1-Hinweis aus E-69; der Nutzer führt die Rate ohnehin selbst. *Wirkung:* bildet E-227 so ab, wie entschieden; die
  Ausnahme von E-223/E-224 steht offen in E-227; keine Mail je Rate, nur beim Wechsel (selten).
- **WM2 — Regel bleibt:** der Wechsel steht auf der Statusseite und als Zusatz der nächsten Handlungsmail; eine eigene Mail erst, wenn die
  Heute-Stufe vorwärts Signal erreicht. *Wirkung:* E-223/E-224 unverändert; ein Wechsel kann bis zur nächsten Handlungsmail unbemerkt
  bleiben (bei einer Monatsrate meist rechtzeitig, aber nicht sicher).

**Entschieden 07.12.2026:** **WM1** → **E-228** (Nutzer: *„ja WM1 mit vorbehalt“*).

**Frage 8 b — woran hängen Pause und Absturz?** (nach 8 c; nach Gegenprüfung neu gefasst) — *ergänzt durch §27.13 d*

Für alle gilt: **kein Wert ist in P2 messbar** (E-216), und die Messnorm gibt bei 4–5 Zyklen nie einen Befund. Die Grenzwerte entstehen
als **Beschreibung** auf der Historie (E-63) und werden vorwärts geprüft; die Heute-Stufe bleibt bis dahin Information. 70.000 $ und 1,3
sind Beispielzahlen, keine Prüfvorgabe. Am NB gibt es **keinen MVRV-Lader** (Spot Z. 3019) — jede MVRV- oder q-Fassung braucht ihn;
q dazu die Historie ab 2013 (`coinmetrics.db`, 860 KB, einmalig kopierbar).

- **AN3 (Empfehlung) — q für Pause und Absturz** (Rang im wachsenden Fenster, E-64; Absturz an den Rückkauf-Stufen ⅓ bei q ≤ 0,20 /
  0,10 / 0,05 aus E-69). *Wirkung:* das einzige Maß, das schon beschlossen und gemessen ist (F3) — die Heute-Stufe ist bekannt; passt
  sich den schrumpfenden Ausschlägen selbst an; ein Lagemaß, keine Regelwahl aus der Marktphase, hängt also nicht an F. Dagegen: im
  ETF-Markt lag q selten hoch (Mittel 2024 0,65, 2025 0,69; nie über 0,90) — eine Pause griffe dort selten; die Rückkauf-Stufen b2 waren
  gemessen nicht besser als Halten (BTC 0,87–1,01, Spot §12.6).
- **AN1 — Pause an der Kryptophase aus E-220, Absturz an den q-Stufen.** *Wirkung:* „Bullenmarkt“ als Wort; aber **hängt an F**
  (E-220/E-219), die Kryptophase hat **noch keine Schwellen** (aus M) — heute nicht bestimmbar; „Aufwärts“ über den Rückgang vom Rekord
  heißt nahe am Rekord, nicht „über 70 k“ (70 k = −44 %). Der q-Teil braucht dieselbe Historie wie AN3.
- **AN2 — Vielfaches des Realized Price** (Pause über k ×, Maximum unter 1 × und tiefer). *Wirkung:* anschaulich, in Dollar umrechenbar;
  feste Vielfache veralten (Hochs 4,72 → 2,29); „unter 1 ×“ hätte 2026 bis 04.10. nicht ausgelöst (Tief 1,10; seit 2023 nur 0,9 % der Tage
  ≤ 1,0) — BM3-Familie.
- **AN4 — 200-Wochen-Schnitt** (Pause über k ×). *Wirkung:* aus dem Kurs, braucht aber 1.400 Tage (NB-Betriebskopie hat 500); 2026 an 25
  Tagen unterschritten, am Boden 2018 **nicht** (Tief 1,005) — als Absturzmaß hätte es diesen Boden verpasst.
- **AN5 — feste Dollargrenze.** *Wirkung:* am einfachsten; ist von Grund auf eine Nutzerwahl (gegen *„Schwelle ist Messung“*) und muss je
  Zyklus nachgeführt werden.
- **AN6 — Mayer-Multiple** (Kurs ÷ 200-Tage-Schnitt). *Wirkung:* aus 500 Tagen am NB rechenbar, ohne CoinMetrics; misst eher den Trend
  als die Bewertung, Schwellen ebenfalls fest.
- Ausgeschlossen: Kalender (Regel 1, BM4).

**Auch offen:** gilt die BTC-Grenze für ETH und SOL (Klima aus BTC, E-64; SOL ohne MVRV) · Prüfmaßstab für seltene Ereignisse · was mit
dem Geld in der Pause geschieht.

#### 27.13 d Frage 8 b mit Kapitulation — wie wird der Bodenbereich eingegrenzt? (Vorlage 07.12.2026, gegengeprüft, nichts entschieden)

Nutzer 07.12.: *„ja WM1 mit vorbehalt - wichtig wäre die bestätigung über eine kapitulation welche bisher in fast allen bärenmärkten der fall war - dies ist zwar keine 100 prozentige sicherheit aber ziel sollte sein den Bodenbereich sauber einzugrenzen.“*

**Was „Kapitulation“ im System bisher heißt:** die Klima-Ampel nennt *Kapitulation* = A an, B2 und B3 aus (Spot §8.6) — ein **Zustand**,
kein Ereignis. Beim Hebel war Kapitulation als Umsatzspitze im Stundenfall gemessen (Schritt7 §23.18, N-b, −4,0 Pp, nicht gewählt) —
anderer Horizont. Ein Kapitulations-**Ereignis** für den Spot-Boden ist **nicht gemessen**.

**Beschreibung auf der Historie** (`data/_spot/coinmetrics.db`, nur lesend, 07.12., von der Gegenprüfung unabhängig nachgerechnet; Daten
bis 04.10.2026; **nachträglich, keine Prüfung, die Grenze 3 σ ist nach dem Blick gesetzt**). *Sturz* = Tagesrendite oder 7-Tage-Rendite
≤ −3 σ, σ = Standardabweichung der log-Tagesrenditen der 365 Tage davor (Woche × √7). Seit 2015:

| Bedingung | Episoden (Abstand > 30 T) |
|---|---|
| Sturz allein | **28** — viele mitten im Zyklus (2021, Juni 2026 …) |
| Sturz **und** Kurs unter dem Realized Price (MVRV < 1) | **6** — alle in Bärenphasen (Tabelle) |
| Sturz in der q-Zone (q ≤ 0,20), ohne MVRV-Schwelle (*nur Gegenprüfung*) | **9** (dazu 2022-05, 2026-02, 2026-06); bei q ≤ 0,10: 5 |

| erster Auslösetag (Sturz und MVRV < 1) | MVRV an dem Tag | danach noch bis zum Tief |
|---|---|---|
| 13.01.2015 | 0,71 | −22 % |
| 18.08.2015 | 0,77 | −3 % |
| 19.11.2018 | 0,98 | **−34 %** |
| 12.03.2020 | 0,88 | 0 % |
| 13.06.2022 | 0,96 | **−29 %** |
| 08.11.2022 | 0,88 | −15 % |

- **Die Beobachtung des Nutzers hält beschreibend:** die Bärenmärkte 2015, 2018, 2022 und der Sturz 2020 hatten eine Kapitulation in
  diesem Sinn; das Zwischentief 2021 und das Tief Juni 2026 (bis 04.10.) nicht. Nach der Bodendefinition §8.4 (Böden 2018, 2020, 2021,
  2022) ist das **3 von 4** — dieselbe Zahl wie „Zone an 3 von 4“.
- **Sie grenzt die Bärenphase ein, nicht das Tief:** 2018 ging es nach dem ersten Auslösetag noch −34 %, 2022 noch −29 % weiter. Ein
  „Maximum“ auf einmal wäre dort zu früh verbraucht → **die Staffel nach der Bestätigung ist Pflicht**, nicht Kann.
- **MVRV < 1 ist eine feste Schwelle** — die Art, die bei BM3/AN2 als veraltend abgelehnt ist (Tiefs 0,56 · 0,69 · 0,88 · 0,75 · 2026
  1,10). An 96 % der Tage mit MVRV < 1 lag q ohnehin ≤ 0,20; ein relatives Maß (q-Stufe) leistet fast dasselbe, ohne festen Wert.
- **Zusammenspiel mit E-69:** im Juni 2026 lag q bei 0,07–0,08 — die Rückkauf-Hinweise hätten schon ausgelöst, eine MVRV-<-1-Bedingung
  nicht. Ohne Klärung widersprächen sich die Mails.
- ⚠️ **Vorwärtstest:** die Daten enden am 04.10.; laut Nutzer lag BTC am 04.12. bei ≈ 41.000 $ (bei unverändertem Realized Price ≈ 0,76 ×).
  Werden die Grenzwerte erst **nach** dem Nachladen gesetzt, ist der Boden 2026 als einziger unabhängiger Test verbraucht. → Grenzwerte
  **vor** dem Nachladen als Beschreibungsregel festschreiben, oder ausdrücklich festhalten, dass 2026 nicht als Test zählt.
- **Weitere Merkmale** (Kandidaten, Datenlage vorab): Umsatzspitze, Funding stark negativ und OI-Einbruch, Liquidationen (Binance erst
  ≈ 2019/2020), Marktbreite (erst ab 2020, steckt schon in B1), Miner-Kapitulation (Hash Ribbons, ungeprüft). SOPR ist nicht frei.

**Möglichkeiten (Absturz und Maximum; die Pause bleibt beim Rang q, AN3, als Vorschlag):**
- **KB1 (Empfehlung) — Zone und Kapitulation, relativ:** die Rückkauf-/Kaufstufen nach q (E-69) laufen als Staffel weiter; die
  **Kapitulation** = Sturz ≥ k σ **in der q-Zone** bestätigt den Bodenbereich und gibt die **übrigen Stufen** frei — gestaffelt, weil das
  Tief noch folgen kann. MVRV < 1 steht als Fakt in der Mail. *Wirkung:* bildet die Nutzervorgabe ab, ohne feste Schwelle; E-69 bleibt
  ohne Widerspruch; beschreibend 9 Episoden seit 2015 (bei q ≤ 0,10: 5), davon auch 2022-05, 2026-02, 2026-06 — es löst öfter aus als
  KB2. Grenzwerte (k σ, q-Stufen) sind Messung und werden vor dem Nachladen festgeschrieben.
- **KB2 — Sturz und Kurs unter dem Realized Price (MVRV < 1):** *Wirkung:* am schärfsten auf die Bärenphasen (6 Episoden seit 2015, alle
  im Bärenmarkt), anschaulich; aber feste Schwelle (veraltet, wenn die Tiefs steigen), bis 04.10.2026 nicht ausgelöst, und Widerspruch zu
  den E-69-Stufen, der geregelt werden müsste.
- **KB3 — MVRV < 1 allein:** *Wirkung:* einfach; breit (14 % der Tage seit 2015, oft Monate), feste Schwelle.
- **KB4 — Sturz allein:** *Wirkung:* aus dem Kurs allein; 28 Episoden seit 2015, viele mitten im Zyklus — grenzt nicht ein.
- **KB5 — ohne Kapitulation, nur q** (AN3): *Wirkung:* ein Maß, schon beschlossen; die Nutzervorgabe hätte keinen Platz.

**Danach offen:** Grenzwerte festschreiben (vor dem Nachladen) · weitere Kapitulationsmerkmale in den Katalog §20 · ETH/SOL · Herkunft des
Mehr · Prüfmaßstab für seltene Ereignisse · robots.txt und Bedingungen der CoinMetrics-Schnittstelle vor dem Bau eines NB-Laders.

#### 27.13 e Kombination aus Zone und den wichtigsten Marken (Vorlage 07.12.2026, gegengeprüft, nichts entschieden)

Nutzer 07.12.: *„Stelle mir eine kombination aus der Zone und den wichtigsten Marken vor.“* (Antwort auf §27.13 d, keine Wahl KB1–KB5.)

**Datenlage je Marke für BTC** (am Desktop nur lesend nachgesehen 07.12., gegengeprüft). *Böden* = §8.7: 2018-12, 2020-03, 2022-11, dazu
2015-01; *Gegenfälle* = Sturz ohne Kapitulation: 2021-07, 2026-06 (der einzige unabhängige Test).

| Gruppe | Marke | Quelle (frei) | ab | Böden | Gegenfälle |
|---|---|---|---|---|---|
| **Bewertung** (= Zone, q) | Kurs ÷ Realized Price (MVRV-Rang) · Kurs ÷ 200-W-Schnitt · Rückgang in σ | CoinMetrics `coinmetrics.db` | 2011 (200 W: 2014; Rang 2015 dünn) | alle | beide |
| **Kapitulation** | Kurssturz Tag/Woche in σ | Kurs | 2011 | alle | beide |
| | Umsatzspitze (Vorbehalt: Binance wuchs 2017/18 stark) | `messdaten.db` | 08.2017 | 2018, 2020, 2022 | beide |
| | Funding stark negativ | `funding_historie.db` | 09.2019 | 2020, 2022 | beide |
| | Marktbreite (steckt auch in B1, der Wende) | `messdaten.db`; `altcap.db` ab 2010 (nur heutige Werte → Grundgesamtheit verzerrt) | belastbar 2020 | 2020, 2022 | beide |
| | Fear & Greed | `tradinginfotool.db` (alternative.me) | 02.2018 | 2018, 2020, 2022 | beide |
| | OI / Taker (marktweit Altcoins) | `terminmarkt_historie.db` | BTC 09.2023 · Alt 12.2021 | (2022 marktweit) | 2026 |
| | aktive Adressen · DVOL · ETF-Flüsse | `onchain_historie.db` 2013 · `_dvol` 2021 · `_etf` nur 2026 | — | teils | teils |
| | Miner (Hash Ribbons, Puell) | CoinMetrics, nicht geladen (K-2 geplant), **ungeprüft** | — | — | — |
| *keine Historie / nicht frei* | Liquidationen · SOPR · Realized Price je Halterdauer | — | — | — | — |

**Was daraus folgt:**
- Nur **Zone und Sturz** decken alle Böden ab, auch 2015. Jede Zusatzmarke deckt 2–3 Böden, dafür beide Gegenfälle.
- **Jede Grenze ist eine freie Größe.** Eine Zählregel ist auch eine Gewichtung (gleiche Gewichte plus Schwelle); ihre Grenzen wären an
  denselben 2–4 Böden angepasst wie Gewichte. Ihr Vorteil ist nur: **weniger freie Größen, vorab und einheitlich gesetzt** — z. B. für
  jede Marke dasselbe Perzentil der eigenen Geschichte, festgeschrieben **vor** dem Nachladen nach dem 04.10. (§27.13 d).
- Eine Und-Bedingung liefert eine **Teilmenge** von KB1 (≤ 9 Episoden). Ob dabei vor allem **Fehlalarme** wegfallen, ist ungezählt und nur
  an 2–4 Böden und den Gegenfällen zählbar.
- **Spannung zu „Achsen sind Gewichte, keine Blocker“:** eine Zusatzmarke als Ja/Nein-Freigabe *sperrt* den Rest der Staffel. Das ist nur
  zulässig, wenn es offen gewählt wird; *„Einzelbeitrag schwach, die Kombination ist die Anwendung“* spricht eher für eine abgestufte,
  sichtbare Kombination.
- **Am NB** fehlt für „gegen die eigene Geschichte“ die Geschichte (Funding nur Symbolliste, Betriebskopie 500 Tage, Breite über 398
  statt 517 Symbole, kein MVRV-Lader). Nichts davon in P2 messbar (E-216).

**Möglichkeiten:**
- **KM5 (Empfehlung) — Zone und Sturz entscheiden; die Kapitulationsmarken zählen sichtbar mit:** Regel wie KB1 (Sturz in der q-Zone,
  Staffel). Dazu eine **gleich gewichtete Zählung „k von n verfügbaren“** Kapitulationsmarken (Umsatz, Funding, Breite als Rang, Fear &
  Greed), jede mit derselben Perzentilgrenze, **vor dem Nachladen festgeschrieben**; sie steht in jeder Mail und wird ab dem Boden 2026
  **vorwärts mitgeschrieben, ohne Nachjustieren**. Sperren darf sie erst, wenn sie vorwärts belegt ist. *Wirkung:* die Kombination ist
  sichtbar und wird ehrlich geprüft; keine ungemessene Sperre; alle Böden einschließlich 2015 bleiben beschreibbar.
- **KM1 — Zone + Sturz + mindestens eine Zusatzmarke als Freigabe:** *Wirkung:* die Kombination entscheidet sofort mit; aber auf der
  Historie bestätigt sie 2015 **nie** (keine Zusatzmarke), 2018 nur über den Umsatz, ab 2020 über drei Marken — je Boden ungleich streng;
  bei Ausfall einer Quelle ist offen, ob „fehlt“ als „nicht erfüllt“ zählt; die Grenzen sind an 2–4 Böden angepasst; eine ungemessene
  Sperre.
- **KM2 — gleich gewichteter Rang-Mittelwert der Kapitulationsmarken** (gebaut wie q, E-64), Freigabe ab einer Stufe. *Wirkung:* keine
  geschätzten Gewichte, abgestuft statt Ja/Nein; eine freie Grenze; Historie wie KM1 nur ab 2017/2019.
- **KM3 — alle Marken müssen zustimmen.** *Wirkung:* am strengsten; hängt an der kürzesten Reihe (Funding ab 2019); fällt eine Quelle aus,
  bestätigt nichts mehr.
- **KM4 — Zone und Sturz entscheiden, die Marken stehen nur als Text in der Mail** (= KB1). *Wirkung:* am einfachsten; die Marken
  werden nicht gezählt und nicht vorwärts geprüft.

**Danach offen:** je Topf festlegen, was an q und was an der Bestätigung hängt (E-69 Rückkauf aus der Teilverkaufs-Reserve gegen E-227
Maximum des Sparplans, E-228) · die Grenzen (vor dem Nachladen) · Geschichte am NB · Fear & Greed und ETF-Flüsse: robots.txt und
Bedingungen vor automatischem Abruf · ETH/SOL · Herkunft des Mehr · Prüfmaßstab für seltene Ereignisse.

#### 27.13 f Bildbeispiel des Nutzers: Kanal mit Stufen — Analyse, Messkandidat, verbesserter Vorschlag (07.12.2026, gegengeprüft, entschieden: KM6 + Kanal → E-229)

Nutzer 07.12. (mit Bild, BTC-Langfristchart): *„anbei ein beispiel der Stufen bitte analysieren und danach für die messung vorsehen und
den Vorschlag verbessern“*. Das Bild liegt nicht im Repo (Nutzeranhang); Titel und Quelle stehen nicht darauf.

**Was das Bild zeigt:** BTC auf logarithmischer Achse ab ≈ Okt./Nov. 2013 bis ≈ **Mitte November 2026**, Kerzen mit Dochten; eine weiße
**Mittellinie**, je Seite zwei **Bänder** in fester Breite. Markiert: die Tiefs **2015, 2018, 2022 und 2026** am unteren violetten Band —
die Dochte 2015/2018/2022 reichen etwas darunter. Nicht markiert: der Docht März 2020 (berührte das Band auch) und das Zwischentief 2021.
Nach oben: 2013, 2017 und April 2021 weit über dem oberen Band, Nov. 2021 am Band, **2025 innerhalb** — die Ausschläge nach oben schrumpfen
(wie die MVRV-Hochs, §27.13 b).

**Bauart — aus dem Bild nachgebaut (Gegenprüfung über Pixel, von mir an den Daten nachgerechnet):**
- Die Mittellinie ist ein **einfacher gleitender Schnitt über ≈ 550 Tage** (≈ 1,5 Jahre), **kausal**: sie dreht ≈ ½ Jahr nach den
  Kurswenden (Wendepunkte im Bild bei 06.2022, 11.2023, 05.2026 = Wendepunkte des 550-T-Schnitts; zentrierte Schnitte passen nicht).
  Die Wellen sind **nicht** periodisch (Abstände 3,95 / 3,45 / 3,6 Jahre) — **kein Zyklusmodell**, kein Kalender.
- Die Bänder sind **runde feste Vielfache**: **÷ 1,5 und × 1,5** (blau), **÷ 2 und × 2** (violett).
- **Kurs ÷ 550-T-Schnitt** (Tagesschluss, `coinmetrics.db`, nur lesend):

| 2015-01 | 2018-12 | 2022-06 | 2022-11 | 2020-03 | *2021-07* | 2026-06 | 2026-10-04 |
|---|---|---|---|---|---|---|---|
| 0,39 | 0,45 | 0,43 | 0,42 | 0,69 (Docht ≈ 0,53) | *1,27* | 0,63 | 0,97 |

- An den **Bärenmarkt-Tiefs 2015, 2018, 2022** lag der Kurs **gleichmäßig bei 0,39–0,45** — unter dem ÷-2-Band, ohne Trend. Das markierte
  Tief **2026** ist **nicht** der 30.06. (dort am blauen Band, 0,63), sondern der Sturz nach dem 04.10. bis ans violette Band (≈ 0,50 laut
  Bild). Der 550-T-Schnitt lag am 04.10. bei ≈ 88.800 $.
- *Berichtigt nach Gegenprüfung:* die erste Fassung hatte mit einem Log-Schnitt über 365 T gerechnet (Tiefs 0,36 → 0,66 „steigend“) und
  daraus „nachträglich gelegt / nicht kausal“ gefolgert — das war die falsche Bauart und der falsche Punkt 2026. **Nachträglich ist nur
  die Auswahl** der markierten Berührungen (2020 nicht markiert) und die Wahl der Länge durch den Autor, der die Tiefs kannte.
- **Einordnung:** der Kanal steht zwischen **Mayer-Multiple** (Kurs ÷ 200-Tage-Schnitt, AN6) und **A3** (Kurs ÷ 200-W-Schnitt), näher an
  Mayer (Korrelation der Log-Verhältnisse seit 2015: 0,89 bzw. 0,83, Gegenprüfung).
- ⚠️ **Das Bild enthält Kurse nach dem 04.10.** — für den Kanal zählt **2026 nicht** als unabhängiger Test (§27.13 d).

**Für die Messung vorgesehen — Kandidat „Kanal (Nachbau)“** (Katalog §20, Grundsatz/P3; in P2 nicht gemessen, E-216):
- **Bauart aus dem Nachbau der Linie, nicht aus Erträgen:** einfacher Schnitt **550 T**, Bänder **÷ 1,5 und ÷ 2 fest** (so, wie das Bild
  sie zeigt — die Länge stammt aus der Linie, nicht aus einer Suche über Erträge; R-R11: erst nachbauen, dann prüfen).
- **Vorbehalt:** im Nachhinein von Dritten gesetzt; auf den bekannten Zyklen ist jede Auswertung **Beschreibung** (E-63); **2026 zählt
  nicht**; ein Test ist erst **vorwärts ab dem nächsten Zyklus** möglich.
- **NB:** 550 T sind mehr als die 500 T der Betriebskopie — für den Betrieb fehlen dort 50 Tage Kurs.

**Dollar-Grenzen der q-Stufen** (für KM6): q ist so gebaut, wie es heute gerechnet wird, **nicht streng monoton** im Tageskurs (σ und
Allzeithoch enthalten den heutigen Tag, das MVRV leicht den Tagesumsatz). Darum: **Dollar-Grenze = der Kurs, bei dem q mit den
Bezugsgrößen des Vortags** (Realized Price, σ, 200-W-Summe, Allzeithoch) **die Stufe erreicht**, numerisch gesucht. Probe der Methode am
04.10.2026 (Gegenprüfung, **keine Marktaussage**): q ≤ 0,20 / 0,10 / 0,05 bei ≈ 70.000 / 62.000 / 53.750 $. Die Bänder springen mit den
Perzentilen; es sind drei Bestandteile, keine glatten Vielfachen.

**Möglichkeiten (verbessern KM5 aus §27.13 e):**
- **KM6 (Empfehlung) — KM5 plus zwei Bilder auf der Statusseite:** Regel wie KM5 (Zone und Sturz entscheiden, Kapitulationsmarken zählen
  sichtbar mit). Die Statusseite zeigt (1) die **q-Stufen als Dollar-Grenzen** (Bezugsgrößen des Vortags) und (2) den **nachgebauten Kanal**
  (550 T, ÷ 1,5, ÷ 2) als Information, gekennzeichnet *„fremd, im Nachhinein gesetzt“*, vorwärts mitgeschrieben. Die Wechselmail (E-228)
  nennt die Stufen in Dollar und den Stand im Kanal. *Wirkung:* der Nutzer sieht den Bodenbereich in Dollar und im gewohnten Kanal; keine
  neue Regel ohne Messung; der Kanal wird ab jetzt ehrlich beobachtet. Braucht die Historie ab 2013 (q) bzw. 550 T (Kanal) im Betrieb.
- **KM5 unverändert, der Kanal nur als Messkandidat:** *Wirkung:* weniger Bau; die Stufen bleiben Zahlen (q), der Kanal ist nicht sichtbar.
- **KM7 — der Kanal ersetzt die Zone als Stufenmaß** (÷ 1,5 = Stufe, ÷ 2 = Maximum). *Wirkung:* am anschaulichsten, an den drei
  Bärenmarkt-Tiefs beschreibend gleichmäßig (0,39–0,45); aber von einem Dritten im Nachhinein gelegt, 2026 kein unabhängiger Test, feste
  Bänder (nach oben schrumpfen die Ausschläge schon), und die beschlossene Zone (E-69) wäre ersetzt.

**Danach offen:** wie §27.13 e (Töpfe, Grenzen vor dem Nachladen, Geschichte am NB, ETH/SOL, Herkunft des Mehr, Prüfmaßstab) · die Quelle
des Bildes (dann genau deren Bauart).

**Entschieden 07.12.2026:** **KM6 und Kanal** → **E-229** (Nutzer: *„KM6 und Kanal“*; Quelle des Bildes unbekannt).

### 27.14 Vorabfestlegung: Bodenbereich BTC — die eigene Variante beschreiben (Vorlage 07.12.2026, gegengeprüft, nichts entschieden, nichts gelaufen)

Nutzer 07.12.: *„KM6 und Kanal - die Quelle kenne ich nicht ggf. wurde das nachgebaut wie du gesagt hast. Denke du solltest unsere eigene Variante prüfen und die wichtigsten Marken, Durchschnitte, etc. berücksichtigen“*

**Rahmen, der gilt:**
- **E-216:** keine Messung in P2 — zulässig ist **Beschreibung** (Tabellen, Zählungen), kein Urteil „trägt“, keine Nullwelt.
- **E-200 A:** neue Regeln werden verblindet entwickelt. BTC-Zyklen mit bekannten Daten sind **nicht verblindbar** (die Grenze nennt
  E-200 selbst). Darum wird auf diesen Daten **nichts eingestellt**: alle Größen stehen unten fest, die Tabelle wird **mit der Freigabe
  committet — vor dem Lauf und vor jedem Nachladen**. **Das Ergebnis ändert keine Zahl**; eine Änderung wäre Fassung n+1 mit Begründung (E-63).
- **E-63:** Blicke auf dieselben Zyklen bisher: Spot §8.7–§8.11, §27.13 b–f — dies ist mindestens der **achte**. Alles darauf ist Beschreibung.
- **Prüfzeit (E-200):** Daten ab 01.12.2026 dienen nicht zum Einstellen. Ein Test mit Prüfgröße und Holm ist bei 0–1 Boden auf der Prüfzeit
  nicht möglich — der Nachweis läuft als **Bewährung im Betrieb (E-200 B)**: die festgeschriebene Regel wird ab 01.12. vorwärts
  mitgeschrieben. ⚠️ Kontamination: Nutzerangabe BTC ≈ 41.000 $ am 04.12., Nutzerbild bis ≈ Mitte Nov. 2026, §27.13 b rechnete daraus ≈ 0,76 ×.
- **Der Abschnitt 04.10.–30.11.2026** ist alte Zeit, aber durch das Nutzerbild und mein Vorwissen nicht blind — er zählt **nur als
  Beschreibung, nicht als Test**.
- **Kein Kalender, kein Asset-Rang beim Hebel** (Regel 1, 3); nur kostenfreie Quellen.

**Datenstand je Quelle (am Desktop, nur lesend) — der Lauf nutzt ihn, ohne nachzuladen:**

| Quelle | Inhalt | bis |
|---|---|---|
| `data/_spot/coinmetrics.db` | Kurs (PriceUSD), MVRV | 04.10.2026 |
| `data/messdaten.db` | BTC-Tageskerzen (Binance), Breite | 20.09.2026 |
| `data/funding_historie.db` | Funding BTC | 31.08.2026 |
| `data/tradinginfotool.db` `macro_snapshot` | Fear & Greed (ab 02.2018) | 12.08.2026 |
| `data/onchain_historie.db` | aktive Adressen BTC (ab 2013) | 28.08.2026 |

Ein Nachladen bis 30.11. braucht je Quelle ein eigenes Ja, vorab robots.txt und Bedingungen, ein hartes Enddatum 30.11.2026, die
Marke `_siegelzeit` und eine **neue Datei oder Kopie** (die Basis von §8.7–§27.13 bleibt reproduzierbar, R-R11) — nicht Teil dieser Freigabe.

**Die eigene Variante — alle Größen jetzt festgelegt.** *Setzung* = ohne Ableitung gewählt, offen ausgewiesen.

| Gruppe | Baustein | „zeigt an“, wenn … | Herkunft der Zahl |
|---|---|---|---|
| **Bewertung** | Klima q (E-64, Rechnung wie dort) | q ≤ 0,20 / 0,10 / 0,05 | E-69 |
| | 200-Wochen-Schnitt einzeln | Kurs < Schnitt | Fakt (klassische Marke) |
| | Realized Price | Kurs < Realized Price (MVRV < 1) | Fakt |
| **Durchschnitte** | Mayer (Kurs ÷ 200-T-Schnitt) | ≤ 10. Perzentil der eigenen Geschichte | *Setzung* (Zehntel) |
| | 1-Jahres-Schnitt (Kurs ÷ 365-T-Schnitt) | ≤ 10. Perzentil | *Setzung* (Zehntel) |
| | Kanal (Kurs ÷ 550-T-Schnitt) | unter ÷ 1,5 **und** getrennt unter ÷ 2 | Nachbau der Linie (§27.13 f) |
| **Kapitulation** | Sturz | Tages- oder 7-Tage-Rendite ≤ −3 σ (σ: log-Tagesrenditen der 365 T bis zum Vortag, Woche × √7) | *nach dem Blick gesetzt* (§27.13 d) |
| | Umsatz | USD-Umsatz (Binance `volume` × `close`) ÷ eigener 365-T-Median ≥ 90. Perzentil | *Setzung*; der Bezug auf den eigenen Median dämpft Stufen im Börsenumsatz; **07.2022–03.2023 nicht auswertbar** (Nullgebühr-Phase, Umsatz ×2–4) — Boden 2022-11 für den Umsatz offen |
| | Funding | Tageswert ≤ 10. Perzentil | *Setzung* |
| | Breite | Anteil über dem 50-T-Schnitt (wie B1 in `k1_klima_studie.py`, ≥ 50 Reihen, eingestellte Werte drin) ≤ 10. Perzentil | *Setzung*; Schema wie B1 |
| | Fear & Greed | ≤ 10. Perzentil | *Setzung* |
| | aktive Adressen | 30-T-Mittel ÷ 365-T-Mittel ≤ 10. Perzentil | *Setzung* |
| | Zählung | k von n verfügbaren Kapitulationsmarken **am selben Tag** | — |
| **eigener Bestand** | Boden-Zielzone AZ-4 (`agent/krypto/regime.py::_boden_zielzone`, Log-Regression, 12.07.2026) | Kurs in der Zone | ⚠️ an 2015-01, 2018-12, 2022-11 angepasst (`BTC_CYCLE_BOTTOM_DEVIATIONS_STD`) — Beschreibung dort **zirkulär**; nur, wenn ohne Änderung am Betriebscode nachrechenbar, sonst nur genannt |
| **Regel (E-229)** | Bestätigung | Sturz an einem Tag, an dem das **q des Vortags** ≤ 0,20 ist | E-229 (Vortag, damit der Sturz sein q nicht selbst in die Zone zieht) |

- **Perzentile:** wachsendes Fenster, **Mindestgeschichte 365 Tage**; davor gilt die Marke als *nicht verfügbar*.
- **Kurs:** CoinMetrics `PriceUSD` (Tagesschluss) für alles außer dem Umsatz.
- **Grundrate:** vier Marken am Zehntel zeigen, wenn unabhängig, an ≈ 34 % der Tage mindestens eine an — die Zählung ist nur mit dem
  Sturz in der Zone aussagekräftig.
- **Nicht aufgenommen:** Pi Cycle (an 2 Böden angepasst, eine Hochmarke, Spot §8.2) · Hash Ribbons und Puell (nicht geladen, K-2; Abruf mit
  eigenem Ja) · SOPR und Realized Price je Halterdauer (nicht frei) · Realized Price als Vielfaches-Band (AN2, feste Vielfache) · OI/Taker
  (BTC erst ab 09.2023).

**Ereignisse:** Böden nach §8.4: **2018-12, 2020-03, 2021-07** (Zwischentief im Bullenmarkt), **2022-11**; dazu **2015-01** (vor der
§8.4-Datenlage). **Gegenfälle / Zwischentiefs:** 2022-06, 2026-06 (vorläufig, 30.06.).

**Fragen (Beschreibung, BTC, ab 2015 bis zum jeweiligen Datenende):**
1. **Je Baustein und Ereignis:** zeigt er an? Wie viele Tage vor bzw. nach dem Tief zum ersten Mal?
2. **Außerhalb der Ereignisse:** wie viele Episoden (Abstand > 30 T) je Baustein und für die Regel?
3. **Abstand zum Tief:** wie weit lag der Kurs beim ersten Anzeigen noch über dem späteren Tief?
4. **Verwandtschaft:** Korrelation der Tageswerte — **aus dem Ergebnis wird nichts gestrichen oder gewichtet**.
5. **Dollar-Grenzen am Datenende** (04.10.): q-Stufen (Bezugsgrößen des Vortags) und Kanal-Bänder — Methode, keine Marktaussage.

**Nicht gefragt:** Erträge gegen DCA (gemessen, F2/F3), Gewichte, Suche über Längen oder Grenzen.

**Ablauf nach der Freigabe:** (1) Commit dieser Tabelle (Siegel) · (2) Skript `Basisinfos/Rechenkern_02_10/boden_eigene_variante.py`,
liest nur (`mode=ro`), schreibt nur seine Ausgabe `…/boden_eigene_variante.txt` · (3) Ergebnis als Beschreibung hier, mit Gegenprüfung ·
(4) ab 01.12.2026 Bewährung im Betrieb erst nach dem Bau (P3).

#### 27.14 Ergebnis (07.12.2026, Beschreibung — keine Messung, kein Urteil „trägt“; gegengeprüft)

Nutzer 07.12.: *„Ja, Commit + Lauf“* · Siegel **ae48e8a8** vor dem Lauf · Skript und Ausgabe `Basisinfos/Rechenkern_02_10/boden_eigene_variante.py`
/ `.txt` · Daten bis 04.10. (Kurs), 20.09. (Binance), 31.08. (Funding), 12.08. (Fear & Greed), 28.08. (Adressen) · mindestens der 8. Blick
auf dieselben Zyklen (E-63). Eine zweite Instanz hat Kernzahlen unabhängig nachgerechnet (eigene Ränge, ohne Projektmodule): gleich.

**Auswertungs-Berichtigungen nach Gegenprüfung (keine Größe des Siegels geändert):** AZ-4 hatte ich zuerst als „Kurs ≤ obere Kante“
ausgelegt — das weicht vom Siegel („in der Zone“) ab; jetzt **beide Zeilen**. Die Zählung steht in **beiden Fassungen** (4 Marken wie
E-229/K45, 5 mit aktiven Adressen wie die Tabelle — das Siegel war hier mehrdeutig). Frage 1 zeigt zusätzlich den letzten Wiederbeginn bis
zum Tief (die Fenster 2022-06/2022-11 überlappen), links zensierte Werte (`<=-180`) und „n.v. bis +X“. Korrelation paarweise.

**Was die Beschreibung zeigt:**

| Baustein | Episoden ab 2015 / davon außerhalb der Ereignisse | Anteil Tage | an den Ereignissen |
|---|---|---|---|
| q ≤ 0,20 | 8 / 2 (2023) | 21,5 % | früh: meist 145–175 T vor dem Tief, Kurs noch +36 bis +239 % darüber |
| q ≤ 0,10 · ≤ 0,05 | 7 / 3 · 4 / 1 | 11,5 % · 4,2 % | näher am Tief (2018: −8 T, +6 %) |
| Kurs < Realized Price | **4 / 0** | 14,0 % | 2015, 2018, 2020, 2022 — nie 2021, nicht bis 04.10.2026 |
| Kanal unter ÷ 2 | **4 / 0** | 5,9 % | 2015 −1 T, 2018 −9 T, 2022-11 −1 T (Wiederbeginn) — nicht 2020 (Tagesschluss), nicht 2021 |
| Kanal unter ÷ 1,5 · 1-Jahres-Schnitt | 4 / 0 · 4 / 0 | 14,7 % · 9,1 % | breiter, früher |
| 200-W-Schnitt · Mayer | 7 / 3 · 10 / 2 | 8,8 % · 8,4 % | Mayer schlägt schon im Abwärtslauf an |
| Sturz ≤ −3 σ | 28 / 16 | 1,4 % | allein ohne Eingrenzung |
| Umsatz · Funding · Breite · F&G · Adressen | 14/10 · 15/9 · 15/8 · 14/6 · 10/8 | 6–20 % | jede einzeln oft außerhalb |
| Zählung ≥ 1 (4 · 5 Marken) | 21/14 · 27/20 | 23,7 % · 33,0 % | Grundrate ab 2020: 26,8 % · 34,6 % — allein ohne Aussage |
| Zählung ≥ 2 (4 · 5 Marken) | 12/5 · 13/6 | 4,5 % | seltener, aber auch 2024/2025 außerhalb |
| AZ-4 in der Zone (Siegel) | 7 / 1 | 25,1 % | breite, monatelange Episoden; an 2015 und 2022 lag der Kurs **unter** der Zone |
| **Regel E-229** (Sturz, q des Vortags ≤ 0,20) | **6 / 1** (2015-08) | **0,5 %** | 2015-01 (−1 T), 2020-03, 2022-06, 2022-11 (−1 T), 2026-06 (Gegenfall); **2018 nicht** |

- **2018 verfehlt die Regel knapp an beiden Grenzen:** 19.11. Sturz −3,23 σ, aber q des Vortags 0,274; 20.11. Woche −3,04 σ, q des Vortags
  0,218; 24.11. Woche −2,98 σ bei q 0,175. Die Staffel über q hätte 2018 trotzdem gegriffen (q ≤ 0,20 −25 T, ≤ 0,10 −8 T).
- **Verwandtschaft:** die Bewertungs- und Durchschnittsmarken (q, MVRV, 200 W, 1 Jahr, Kanal) laufen eng zusammen (Spearman 0,69–0,98) —
  eine gemeinsame Achse, keine unabhängigen Bestätigungen. Sturz, Umsatz, Breite und Adressen hängen kaum daran (≤ 0,53).
- **Dollar-Grenzen am 04.10.** (Methode, keine Marktaussage; Bezugsgrößen des Vortags, q in 50-$-Schritten ohne Monotonie-Verletzung):
  q ≤ 0,20 / 0,10 / 0,05 bei ≈ **70.000 / 62.100 / 53.950 $** (1,30 / 1,16 / 1,01 × Realized Price 53.680 $) · Kanal ÷ 1,5 / ÷ 2 bei
  **59.172 / 44.379 $** · 200-W-Schnitt 66.043 $ · AZ-4-Zone 67.522–89.612 $.

**Lesart (beschreibend):** „Kurs unter dem Realized Price“ und „Kanal unter ÷ 2“ grenzen auf diesen Zyklen am engsten auf Bärenmarkt-Böden
ein (je 4 Episoden, keine außerhalb) — als feste Schwellen mit den bekannten Vorbehalten. q ≤ 0,20 zeigt früh an; die tieferen q-Stufen
liegen näher am Tief — die Staffel ist berechtigt. Die Kapitulationsmarken einzeln und gezählt grenzen nicht ein; nur zusammen mit dem
Sturz in der Zone wird es selten. „Trifft 4 von 5 Böden“ wäre überzogen: der Sturz ist nach dem Blick gesetzt, die Grenzen liegen knapp,
und es sind 3–4 Bärenmärkte. AZ-4 eignet sich nicht als Zeitmarke. **Nichts wird daraus eingestellt** (Siegel).

**Entschieden 07.12.2026:** **Fassung 1 bleibt** → **E-230** (Nutzer: *„Fassung 1 bleibt“*). Kein Nachjustieren nach dem Blick auf 2018.

### 27.15 N, Frage 9 und 10 a/b — woher kommt das Mehr im Absturz, und wann und wo kommt der Zusatzgeld-Hinweis? (Vorlage 07.12.2026, gegengeprüft; 9 a → E-231, 9 b → E-232, 9 c → E-233, 10 a → E-234, 10 b → E-235)

**Warum jetzt:** von den vier offenen Punkten aus E-229 (Töpfe · ETH/SOL · Herkunft · Prüfmaßstab) **vorgezogen**, weil die Herkunft den
Vergleich der Einstiegszelle (E-226) bestimmt und die Töpfe-Frage danach kleiner wird. Nach Gegenprüfung **in drei Schalter zerlegt** —
je eine Entscheidung (9 a, 9 b, 9 c).

**Was feststeht:**
- **E-227:** der Sparplan **pausiert** im Bullenmarkt; offen blieb, was mit den ausgesetzten Raten geschieht. Die **Pause-Regel** selbst ist
  noch offen (Vorschlag: Rang q, §27.13 d) — davon hängt ab, wie groß ein Topf aus Pause-Raten würde.
- **E-68 D2 (b)** *„Geld für den nächsten Boden“* und **E-69:** Teilverkauf, wenn die starke Überhitzung kippt (K1), und Rückkauf in der Zone
  (q ≤ 0,20 / 0,10 / 0,05, je ein Drittel, Rest nach 12 Monaten — Spot §12.11) — beides **Hinweis**, Ausführung beim Nutzer; nicht gebaut (E-148).
- **E-226:** Lesart **K2** (*„ja stärker investieren“* = zusätzliches Geld) ist *„bei Gelegenheit zu bestätigen“*; **„K1 umverteilen“ ist
  dort nicht gewählt** (Vergleich „DCA mit gleichem Kapital“ = Umverteilen = Fassung 3, trägt nicht).
- Wo geparktes Geld wartet, entscheidet der Nutzer (er tauscht oft in EURCV, E-122). Steuer und Kosten sind nachgelagert, kein Wahlkriterium (Regel 2).
- **Gemessen, nur verwandt** (Spot-Voranalyse; dieselben Zyklen; der Prüfmaßstab für seltene Ereignisse ist offen):
  - **Die Pause nur im Bullenmarkt ist ungemessen** (E-227). Verwandt: Fassung 2 — *das ganze Kapital wartet auf die Zone* — trägt nicht
    (BTC Start 2017: Zufallszonen 0,59 ×, echte Zone 0,82 × DCA; vorn in 3 von 7 Starts, §8.9). Fassung 3 — *Rate gewichten, immer kaufen* —
    trägt nicht (BTC 3 von 8, §8.11).
  - **Teilverkauf:** Fassung 1 (bei *überhitzt*) BTC 0,87 · 1,00 · 1,01 · 0,98 · 0,98 · 1,00 Stück ÷ Halten, zu früh (§12.6). **K1** (beim
    *Kippen*, E-69) BTC 0,99 · 1,16 · 1,14 · 1,01 · 1,00 · 1,00 — nie spürbar schlechter, 2017/2021 bis +16 %, nach der Regel nicht stimmig,
    praktisch **ein** Ereignis (2021); Verkäufe nur 2017 und 2021, **seit 2023 bis 04.10.2026 keiner** (§12.9).
  - **Euro in der Zone gegen Euro an beliebigen Tagen** (F2-H1): seit 2017 nicht gestützt (BTC 180 T +19 Pp Rang 0,65, 365 T +9 Pp; ETH
    −69/−244 Pp); ab 2023 als Auskunft BTC +37 Pp (Rang 0,94) — gemessen an Zonentagen, nicht am Boden nach E-229 (Zone + Sturz).

**9 a — was geschieht mit den Raten, die im Bullenmarkt pausieren?**
- **A1 (Empfehlung, aus Aufbau und Nutzerbild, nicht aus Messung) — sie sammeln sich und werden am Boden eingesetzt** (über die Stufen und
  die Bestätigung). *Wirkung:* entspricht *„sparpläne laufen nicht im bullenmarkt weiter … in seltenen Absturzphasen, das maximum
  herausholen“*; **ändert E-226: das ist Umverteilen über die Zeit (K1-nah), nicht K2** — der Vergleich wird *bedingter Plan gegen DCA ohne
  Bedingung, gleiches eingezahltes Kapital* (Zielgröße, Bewertung des am Stichtag noch wartenden Geldes und die 12-Monats-Regel sind beim
  Messplan festzulegen). Wartekosten entstehen im System; die Pause selbst ist ungemessen, verwandt trägt Fassung 2 nicht. Die Größe des
  Topfs hängt an der Pause-Regel (offen).
- **A2 — sie bleiben außen vor** (das Geld bleibt beim Nutzer, z. B. für andere Zwecke). *Wirkung:* keine Wartekosten im System; das „Mehr“
  am Boden muss dann aus dem Teilverkauf (9 b) oder zusätzlichem Geld (9 c) kommen; Vergleich der Einstiegszelle: Euro in der Zone gegen
  Euro an beliebigen Tagen (F2-H1, nicht gestützt). Die Lesart K2 aus E-226 bliebe möglich.

**Entschieden 07.12.2026:** **9 a = A1** → **E-231** (Nutzer: *„ja A1“*). Pause-Raten sammeln sich und werden am Boden eingesetzt; ändert E-226 (Umverteilen statt K2 für diese Raten).

**9 b — gibt das System wieder einen Hinweis auf den Teilverkauf bei kippender Überhitzung (K1), und wo?** (Vorlage 07.12., nach
E-231; nach Gegenprüfung neu geschnitten — *wohin der Erlös geht* ist der Kern von **Frage 10** und wird dort entschieden)

*Was zu 9 b feststeht:*
- **K1-Regel** (Spot §12.10): q war in diesem Zyklus über 0,90 → fällt es unter 0,85 / 0,75 / 0,65, je **ein Zehntel** verkaufen; Rückkauf
  in der nächsten Zone je ein Drittel des wartenden Geldes bei q ≤ 0,20 / 0,10 / 0,05, Rest spätestens nach 12 Monaten. Jede Stufe löst
  nur einmal je Zyklus aus; wieder scharf erst nach einer Zone (q ≤ 0,20) und erneutem q über 0,90 (§12.8).
- **Gemessen samt diesem Rückkauf** (§12.9, Beschreibung, Stück ÷ Halten): BTC 0,99 · 1,16 · 1,14 · 1,01 · 1,00 · 1,00 · ETH 1,10 · 1,15 ·
  1,02 · 1,00 · 1,00 · SOL 1,03 · 1,03 · 1,00 · 1,00 — nie spürbar schlechter als Halten, nach der vorab festen Regel **nicht stimmig**
  (BTC 3 von 6), im Kern **ein** Ereignis (2021: verkauft 33.000–46.000 $, zurück 2022 bei 30.000–16.000 $). **Schwäche:** K1 löste
  schon am 06./11.01.2017 auf einen kurzen Ausschlag aus und hatte für das Hoch im Dezember 2017 keine Stufen mehr (§12.8). Seit 2023 bis
  04.10.2026 **kein** K1-Verkauf.
- **Status:** E-68 D2 (b) *„Geld für den nächsten Boden“* (Nutzer: *„b und d jedenfalls … Messplan für alle relevanten Fälle“*) und E-69
  (K1 als Hinweis in der Klima-Ampel) wurden beschlossen; **E-148** (Nutzer 26.10.: *„(b) nur K-4“*) hat Klima-Ampel und K1 im Betrieb
  **gestrichen**, E-167: *„der Bau E-69 ist durch E-148 ersetzt“*. E-226/E-227 nennen die Teilverkaufs-Reserve wieder als mögliche Herkunft.
- Das Lagemaß q kommt durch E-227/E-229 ohnehin in den Betrieb; K1 bräuchte zusätzlich nur die Schwellen und den Zustand „scharf in
  diesem Zyklus“ (braucht die q-Geschichte am NB — wie bei E-229 offen).
- Den Verkauf entscheidet immer der Nutzer (E-69); er kann auch **ohne** Hinweis selbst verkaufen. Steuer/Kosten nachgelagert (Regel 2).

- **I1 — kein Hinweis, E-148 bleibt.** *Wirkung:* einfachste Form, heutiger Stand, keine weitere Ausnahme von E-223. Verkauft der Nutzer
  selbst, kann der Erlös trotzdem in den Boden-Topf (Frage 10). Formal bleibt E-68 D2 (b) ohne Systemhilfe. Die einzige Teilverkaufs-Form,
  die gegen Halten nie spürbar verlor, erscheint nirgends.
- **I2 (Empfehlung) — Hinweis als Information auf der Statusseite, keine eigene Mail.** Neben den q-Stufen (E-229): *„K1 scharf seit … ·
  Stufe 0,85 unterschritten — Teilverkauf erwägen (je ein Zehntel)“* samt Beschreibung und Vorbehalt (ein Ereignis, Frühauslösung 2017,
  nicht stimmig). *Wirkung:* **ändert E-148 in diesem Punkt** (K1 kommt als Information zurück), hält E-223 (*„nie als eigene Mail“*) und
  E-224 ein — die Heute-Stufe ist nicht Signal. Wenig Zusatzbau, weil q ohnehin läuft. Nachteil: wer die Statusseite nicht ansieht,
  verpasst es. *Begründung aus Aufbau, nicht aus Messung:* ein seltener, nicht stimmiger Hinweis rechtfertigt keine zweite Mail-Ausnahme.
- **I3 — Hinweis als eigene Mail mit Vorbehalt** (wie die Wechselmail E-228). *Wirkung:* ändert E-148; **zweite ausdrückliche Ausnahme**
  von E-223 (E-224 liefert nur die Spalte); ein Verkauf gehört nach E-224 in Führung/Ausstieg — eine neue Zelle der Zeile Spot Kern. Am sichersten bemerkt.

*Für alle drei:* für den Boden 2026 ohne Unterschied (kein K1-Verkauf seit 2023); die Wahl wirkt erst in einem Zyklus mit q über 0,90.

**Entschieden 07.12.2026:** **9 b = Mail und Statusseite** (I3 samt Statusseite) → **E-232** (Nutzer: *„Mail und Statusseite wäre mein Ansatz - warum keine Mailempfehlung von deiner Seite?“* → *„ja, Mail und Statusseite als E-232“*). Meine Empfehlung I2 war zu vorsichtig: der Hinweis ist eine Handlung, das Gegenstück zur Wechselmail E-228 und selten. Nur der Verkaufsteil (Rückkauf → Frage 10); wieder scharf nach einer Zone; zweite ausdrückliche Ausnahme von **E-223** (E-224 liefert nur die Spalte Führung/Ausstieg); ändert E-148; Vorbehalt samt Rückkauf/Entnahme, Mailtext nach Frage 10; Geltung je Asset → Frage 11.

*Gegenprüfung 07.12. (9 b) eingearbeitet:* erste Fassung fragte nach dem Topf (B1/B2/B3) und hätte dabei Frage 10 (E-229: „E-69 Rückkauf
aus der Teilverkaufs-Reserve gegen E-227 Maximum“) vorweggenommen und die Rückkehr des K1-Hinweises samt Mail-Ausnahme nur als Wirkung
mitentschieden — jetzt eigene Frage 9 b, Topf in Frage 10; Status E-148 (gestrichen, nicht nur „nicht gebaut“), Frühauslösung 2017,
ETH/SOL ergänzt; B3 war schlechtgeredet („gegen den Nutzerwunsch“) — gestrichen. **Für Frage 10 vorgemerkt:** ein oder zwei Töpfe; bei
einem Topf hängt der Rückkauf an der Bodenregel statt an E-69 (2018 hätte die Bestätigung nicht angezeigt, die q-Staffel schon,
E-230) → Fassung n+1 ohne Ursachenbegründung (E-63); Topf je Asset oder gemeinsam (Frage 11).

**9 c — soll das System am Boden auch zusätzliches Geld von außen nahelegen (Lesart K2)?** (Vorlage 07.12., nach E-231/E-232;
nach Gegenprüfung auf **ja/nein** beschränkt — **wo und wann** der Hinweis erscheint, hängt an Frage 10)

*Was zu 9 c feststeht:*
- **E-226** las *„ja stärker investieren“* als **K2** (zusätzliches Geld) — *nicht eindeutig*; der Knopf „K2 Zusatzgeld“ war meine
  Empfehlung. E-227 ließ K2 ruhen; **E-231** hat für die Pause-Raten **Umverteilen** gewählt und K2 an 9 c gegeben. Nutzerworte in beide
  Richtungen: *„maximales DCA … gewichteter Kauf am Boden“*, *„in seltenen Absturzphasen, das maximum herausholen“* (trägt schon A1,
  E-231) — und DCA *„primär in einem tiefen Bärenmarkt“* (K1-nah).
- **Gemessen, nur verwandt** (Spot §8.9; Zone dort = A-Zone, 2 von 3 Bestandteilen im extremen Fünftel — verwandt mit q ≤ 0,20, nicht
  gleich; ohne die q-Staffel nach E-229 und ohne Sturz):
  - **F2-H1** ein Euro in der Zone gegen einen Euro an beliebigen Tagen: seit 2017 **nicht gestützt** (BTC 180 T +19 Pp, Rang 0,65 · 365 T
    +9 Pp, 0,60; ETH −69 Pp, 0,33 · −244 Pp, 0,23); ab 2023 als Auskunft BTC +37 Pp (0,94) · +67 Pp (0,94), ETH +71 Pp (1,00) · +6 Pp (0,49).
  - **F2-H2** fallendes Messer: **gestützt** heißt dort: Kurs nach 365 T über dem Einstieg (BTC 3 von 4, ETH 6 von 9); als **Risiko**
    ausgewiesen (kein Kriterium): BTC nach dem Zoneneintritt weitere −20 % in 2 von 4 Episoden (2018 −30 %, 2022 −46 %), ETH in 8 von 11.
  - **F2-H3** wer Geld für die Zone anspart, trägt **Wartekosten**: BTC Start 2017 0,82 × DCA (Zufallszonen 0,59 ×), vorn in 3 von 7
    (0,82 bis 1,21; V2 kaufte gestaffelt 1/30 des Bargelds je Zonentag).
  - Gesamtbild Spot §8.11: *regelmäßig kaufen ist nicht zu schlagen.*
- Ob Geld von außen **da ist** und wie viel, weiß nur der Nutzer; er kann jederzeit selbst mehr investieren.

- **C1 (Empfehlung, aus Nutzerwunsch und Aufbau, nicht aus Messung — die Messung spricht weder klar dafür noch dagegen) — ja.** Am Boden
  legt das System neben den gesammelten Pause-Raten auch **zusätzliches Geld** nahe, ohne Betrag, mit Vorbehalt (F2-H1 seit 2017 nicht
  gestützt, fallendes Messer, Wartekosten falls der Nutzer dafür Geld zurücklegt). *Wirkung:* bestätigt die Lesart K2 aus E-226 **für
  Zusatzgeld** (neben dem Umverteilen, E-231); die Einstiegszelle hat dann bis zu **drei** Geldquellen mit je eigenem Vergleich —
  Pause-Raten gegen DCA bei gleichem Kapital (E-231), Zusatzgeld je Euro gegen einen Euro an beliebigen Tagen (F2-H1), Teilverkaufs-Erlös
  gegen Halten (falls Frage 10 ihn eigens führt) — der Prüfmaßstab (Frage 12) muss das abdecken. Je Euro nachrechenbar; Betrag und ob
  der Hinweis befolgt wurde, kennt das System nur durch Eintrag. **Wo und wann** der Hinweis erscheint (Zusatz der Wechselmail E-228 —
  das erweitert deren Inhalt um eine zweite Handlung — oder Statusseite; an der Bestätigung oder an einer q-Stufe; 2018 hätte die
  Bestätigung nicht angezeigt, E-230): **Frage 10**. Heute-Stufe Bewertung (nicht gestützt); Ziel-Stufe und Muss/Soll/Kann beim Füllen
  (E-223). Geltung je Asset (ETH F2-H1 deutlich negativ): **Frage 11**.
- **C2 — nein.** *Wirkung:* das Mehr am Boden kommt nur aus den gesammelten Pause-Raten (E-231) und ggf. dem Teilverkaufs-Erlös
  (Frage 10); **die Lesart K2 aus E-226 ist aufgehoben** — die Einstiegszelle *„mit zusätzlichem Geld (Reserve)“* gilt nicht mehr.
  Entspricht dem gemessenen Stand (F2-H1 nicht gestützt, *regelmäßig kaufen nicht zu schlagen*); weniger Geldquellen und Vergleiche;
  die Wechselmail bleibt, wie sie ist. Der Nutzer kann trotzdem selbst mehr investieren — das System legt es nur nicht nahe.

**Entschieden 07.12.2026:** **9 c = C1** → **E-233** (Nutzer: *„Sehr gute Entscheidung JA C1- da es u.U. bei starken unvorhersehbaren Kursverlusten zusätzliche Mittel erforderlich sein können.“*). Am Boden auch Zusatzgeld von außen, ohne Betrag, mit Vorbehalt; Lesart K2 aus E-226 für Zusatzgeld bestätigt; drei Geldquellen mit je eigenem Vergleich; wo/wann → Frage 10, je Asset → Frage 11. **Für Frage 10 vorgemerkt** (Lesart der Nutzerbegründung, nicht entschieden): Zusatzgeld als Reserve für ein tieferes Tief — eher an späteren Stufen bzw. nach der Bestätigung als auf einmal beim Zoneneintritt (Risiko F2-H2) — **oder** schlicht mehr Menge am Boden; Frage 10 legt beide Lesarten gleichwertig vor. Nachteil „nach der Bestätigung“: 2018 hätte sie nicht angezeigt (E-230), dann wäre nie Zusatzgeld nahegelegt worden.
*Gegenprüfung 07.12. (E-233) eingearbeitet:* fallendes Messer in den Vorbehalt; „gestützt“ bei F2-H2 heißt „nach 365 T im Plus“, die −20 % sind ausgewiesenes Risiko — die Nutzerbegründung passt dazu, wird davon nicht gestützt; K-5 nur für das Zusatzgeld ersetzt; „weder klar dafür noch dagegen“ aufgenommen; A-Zone „extremes Fünftel“, F2-H3 war gestaffelt; Wartekosten mit Spanne; Vormerkung mit zweiter Lesart und Nachteil 2018.

**Eingang für Frage 10 — „dynamisches DCA nach Risk Score“** (Nutzerbild 07.12., Nutzer: *„ja, als Eingang für Frage 10 vermerken“*):
fremdes Bild aus einem Video, Risikowert 0–1 mit BTC-Kurs bis ≈ 2020; **Kaufbänder** unter 0,4 in Zehnteln (je tiefer, desto mehr),
**Verkaufsbänder** über 0,6 in Zehnteln (je höher, desto mehr). ⚠️ **Fremd, im Nachhinein geeicht** (die Hochs 2011/2013/2017 treffen
≈ 1,0; Formel unbekannt) — wie der Kanal in E-229. *Messstand dazu:* die **dauernde** Gewichtung ist Fassung 3 (V3, Kauf = Bargeld ×
(1 − q), Spot §8.10/§8.11) — BTC 3 von 8 Starts, Start 2017 0,76 ×, ETF-Markt 0,985 ×, Nullwelt Start 2017 Rang 0,000; trägt nicht
(Klima am teuersten in den stärksten Jahren). Verkaufen **beim Steigen** in die Bänder = Teilverkauf „überhitzt“ (Spot §12.6, b2 BTC
Start 2015 0,87 · 2017 1,00 × Halten; zu früh, der Rückkauf lag meist über dem Verkaufspreis); beim **Kippen** (K1, E-232) nie spürbar schlechter. *Wofür es in Frage 10 dient:* als Form, **wie viel an welcher
q-Stufe** eingesetzt wird (z. B. festes Vielfaches je Stufe, nach unten wachsend) — für Pause-Raten und Zusatzgeld (E-231, E-233), nur
**innerhalb** der Bodenzone. Keine neue Kaufregel (wäre Fassung 4 = Beschreibung, E-63); in P2 keine Messung (E-216).
*Nachtrag Nutzer 07.12.:* Quelle des Bildes ist eine Darstellung von **Cryptoverse**, die die Historie vergleicht; *„bisher hat jeder
Zyklus eine Art Kapitulation im Zyklus gesehen - meist News getrieben oder BlackSwan FTX“*. Dazu: *„Töpfe - können wir gerne später machen
sogar viel später … die Töpfe können über 4 Jahre massiv variieren. Wichtig ist, dass Fiat auf der Börse ist falls der Fall eintritt. Es
kann auch Bärenmärkte ohne Kapitulation geben, dann bleibt u.U. Geld Sidelined für später.“* — Bereitschaft des Geldes liegt beim Nutzer;
ein Bärenmarkt ohne Bestätigung lässt nach E-229/E-230 die q-Staffel greifen, der Rest wartet (12-Monats-Regel offen). Reihenfolge: Nutzer *„Erst 10 klein“* —
von Frage 10 nur das Stück zum Zusatzgeld-Hinweis jetzt (10 a, 10 b), die Töpfe später.

**10 a — wann erscheint der Zusatzgeld-Hinweis (E-233)?** (Vorlage 07.12., gegengeprüft; *wo* — Mail oder Statusseite — folgt als
10 b; **10 a regelt nur den Zeitpunkt des Hinweises**, nicht Menge, Staffel oder Topf — „einmal“ heißt *ein Hinweis*, nicht *auf einmal
einsetzen*; E-233: Einsatz auf einmal oder gestaffelt bleibt Frage 10)

*Was zu 10 a feststeht:*
- **E-228:** Wechselmail bei *aussetzen · wieder aufnehmen · Maximum*; das **„Maximum“ wartet auf die Kapitulationsbestätigung** (Lesart
  E-228). **E-229** (Fassung 1, E-230: Sturz ≤ −3 σ an einem Tag mit q des Vortags ≤ 0,20): die Zone grenzt ein, die Bestätigung gibt die
  übrigen Stufen frei, gestaffelt; **welcher Topf an q und welcher an der Bestätigung hängt, ist offen** (E-229; für die Pause-Raten
  E-231 — Frage 10).
- **E-233:** Zusatzgeld ohne Betrag, Hinweis mit Vorbehalt; Heute-Stufe Bewertung. Vormerkung: *Reserve für ein tieferes Tief* **oder**
  *mehr Menge am Boden*.
- **Nutzer 07.12.:** *„Wichtig ist, dass Fiat auf der Börse ist falls der Fall eintritt“* · *„Es kann auch Bärenmärkte ohne Kapitulation
  geben, dann bleibt u.U. Geld Sidelined für später“* · bisher hatte *jeder Zyklus eine Art Kapitulation*.
- **Beschreibung §27.14** (BTC ab 2015, Rohausgabe `boden_eigene_variante.txt`, nach dem Blick, keine Messung; Tage zum Tief / Kurs
  über dem Tief; erster An-Tag im Fenster −180 bis +90 T):

  | Boden | q ≤ 0,20 | q ≤ 0,10 | Regel E-229, erster An-Tag (letzter Wiederbeginn) |
  |---|---|---|---|
  | 2015-01 | −172 T / +239 % | −153 T / +188 % | −1 T / +28 % |
  | 2018-12 | −25 T / +36 % | −8 T / +6 % | **zeigt nicht an** |
  | 2020-03 | +0 T | — | +1 T / +13 % |
  | 2022-11 | −175 T / +83 % | −149 T / +42 % | **−149 T / +42 %** (−1 T) |

  *Nachtrag nach Gegenprüfung von E-234:* die erste Bestätigung 2022 (13.06.2022) ist **derselbe Tag** wie der Gegenfall 2022-06 (dort −5 T
  vor dem Zwischentief) — kein zusätzliches Ereignis; die zweite kam −1 T vor dem Tief 09.11.

  - **Die Bestätigung ist kein Tief-Beweis:** von 6 Episoden der Regel lagen 3 an keinem Boden — 2015-08 außerhalb aller Fenster,
    2022-06 und 2026-06 als *Gegenfälle/Zwischentiefs* geführt (§27.14; 2026-06 vorläufig, Daten bis 04.10.).
  - q ≤ 0,20: 8 Episoden (neue Episode nach > 30 T aus), davon 2 außerhalb aller Ereignisfenster (2023-05, 2023-08).
- Geld von der Bank auf die Börse braucht Zeit (Überweisung) — wie viel, nicht geprüft. **Wartekosten** (F2-H3) sind eine Ertragsgröße,
  keine Gebühr: sie entstehen, sobald der Nutzer Geld eigens zurückhält — bei jeder Möglichkeit. Liegt das Geld auf der Börse, kommt das
  **Verwahrrisiko** dazu (der Nutzer nennt selbst FTX); wo es liegt, entscheidet der Nutzer.

- **W1 — ein Hinweis an der Bestätigung** (zusammen mit dem „Maximum“ der Wechselmail, E-228). *Wirkung:* passt in einen **bestehenden**
  Mail-Anlass (keine neue Ausnahme, 10 b klein); **ohne Kapitulation kein Zusatzgeld** — es bleibt sidelined (Nutzerwort); 2018 nie. Vorlauf
  wechselhaft: 2015 −1 T, 2020 +1 T, 2022 −149 T (danach fiel der Kurs noch rund 30 %). *Legt fest (Frage 10):* das Zusatzgeld hängt an
  der Bestätigung.
- **W2 (Empfehlung, aus den Nutzerworten und dem Aufbau, nicht aus Messung) — zwei Hinweise: „bereithalten“ beim Eintritt in die Zone
  (q ≤ 0,20, je Episode), „einsetzen“ an der Bestätigung.** *Wirkung:* **Vorlauf** an 3 von 4 Böden — 2015 −172 T, 2022 −175 T, 2018 knapp
  (−25 T), 2020 keiner (+0 T) — Zeit, das Fiat bereitzustellen. *Lesart:* dass aus *„Fiat auf der Börse … falls der Fall eintritt“* ein
  Systemhinweis folgen soll, ist meine Lesart; das Wort selbst legt die Bereitschaft zum Nutzer. Ohne Kapitulation bleibt das Geld bereit,
  aber ungenutzt (*sidelined*; 2018). **Fehlhinweise:** 2 von 8 Zonenepisoden außerhalb aller Ereignisfenster (2023). *Je Episode*, weil
  eine Wiederscharf-Regel wie bei K1 (erst nach q über 0,90) 2026 keinen Hinweis gegeben hätte — seit 2023 kein K1-Verkauf (§12.9),
  also kein q über 0,90. **Neuer Anlass** „bereithalten“ — wird er eine Mail (10 b), ist das eine **dritte Ausnahme von E-223** oder eine
  Erweiterung von E-228; nur Statusseite → der Vorlauf geht leicht verloren. *Legt fest (Frage 10):* Einsatz an der Bestätigung; braucht
  ein **Ende** von „bereit“, wenn keine Kapitulation kommt (Rest-Regel).
- **W3 — „einsetzen“ schon an den tieferen q-Stufen (≤ 0,10 / ≤ 0,05), die Bestätigung gibt den Rest frei** (die Staffel wie in E-229
  beschrieben; für die Pause-Raten ist das noch offen, E-231). *Wirkung:* greift **auch ohne Kapitulation** (2018: q ≤ 0,10 −8 T / +6 %);
  passt zur Lesart *mehr Menge am Boden*. **Fallendes Messer an den Stufen:** 2015 q ≤ 0,10 bei +188 % über dem Tief, 2022 bei +42 %.
  Neue Anlässe je Stufe (10 b wie bei W2). *Legt fest (Frage 10):* für das Zusatzgeld, was an den q-Stufen hängt.
- **W4 — „bereithalten“ als Zusatz der Wechselmail „wieder aufnehmen“, „einsetzen“ an der Bestätigung.** *Wirkung:* Vorlauf **ohne
  neuen Mail-Anlass**; wann „wieder aufnehmen“ kommt, hängt an der **offenen Pause-Regel** (Vorschlag Rang q, §27.13) — der Vorlauf ist
  heute nicht beschreibbar. *Legt fest:* wie W2.
- **W5 — „einsetzen“ an der Bestätigung; kommt keine, ersatzweise an q ≤ 0,10.** *Wirkung:* fängt 2018 ab (−8 T); **widerspricht dem
  Nutzerwort** *„dann bleibt u.U. Geld Sidelined“*; in den übrigen Zyklen kommt q ≤ 0,10 vor der Bestätigung (2015 −153 T, 2022 gleichauf)
  — die Ersatzregel braucht eine Frist, ab wann „keine Bestätigung“ gilt (neue Schwelle). *Legt fest:* beides aus Frage 10 zum Teil.

*Für alle:* das System nennt **keinen Betrag** und **führt nichts aus**; der Vorbehalt aus E-233 steht bei jedem Hinweis; fallendes
Messer bei jeder Möglichkeit (nach der ersten Bestätigung 2022 noch rund −30 %). Die Lesart *Reserve für ein tieferes Tief* (gestaffelt
**nach** der Bestätigung) ist eine Frage der Menge je Zeitpunkt — Frage 10, nicht 10 a. Geltung je Asset → Frage 11; Prüfmaßstab → 12.

**Entschieden 07.12.2026:** **10 a = W2** → **E-234** (Nutzer: *„W2 zweistufig“*). „Bereithalten“ beim Zoneneintritt (je Episode), „einsetzen“ an der Bestätigung; nur der Zeitpunkt; wo → **10 b** (neuer Anlass „bereithalten“: dritte Ausnahme von E-223 oder Statusseite); Ende von „bereit“ → Frage 10.

*Gegenprüfung 07.12. (10 a) eingearbeitet:* Vorlauf je Boden statt „meist Monate“ (2018 −25 T, 2020 +0 T); erster An-Tag der Regel 2022
−149 T statt nur −1 T; 2022-06 als Gegenfall, „kein Tief-Beweis“ für alle; „außerhalb aller Ereignisfenster“; Messer aus §27.14 statt
A-Zone; „wie bei den Pause-Raten“ war nicht gedeckt; Vorgriff und Kopplung an 10 b je Möglichkeit; Nutzerwort als Lesart; Verwahrrisiko;
Wartekosten nicht „nachgelagert“; W4/W5 ergänzt; Satz mit dem Kurs vom 04.12. (Prüfzeit) gestrichen.

**10 b — wo erscheinen „bereithalten“ und „einsetzen“ (E-234)?** (Vorlage 08.12., gegengeprüft, entschieden: O1 → E-235; regelt nur den
**Ort** — Mail, Statusseite oder beides —, nicht Text, Menge oder Topf)

*In Klartext:* Soll dich das System **per Mail** erinnern, Geld auf die Börse zu legen, wenn BTC in die Bodenzone fällt — oder genügt
die **Statusseite**? Und kommt „jetzt einsetzen“ in die Mail, die an diesem Tag ohnehin kommt (Wechsel des Sparplans auf „Maximum“)?

*Was zu 10 b feststeht:*
- **E-223 Ausgabeort:** Bewertung und Information *„nie als eigene Mail und nie nur in der GUI“* — als Zusatz einer Handlungsmail oder
  auf Statusseite/Dashboard. Heute-Stufe beider Hinweise: **Bewertung** (E-233, E-234). Eine eigene Mail ist also eine **Ausnahme**.
  Jede Mail hier ist ein **Hinweis mit Vorbehalt, kein Signal** (wie E-228): der Zoneneintritt ist ein Fakt, kein Auslöser einer Handlung
  des Systems; Gebühren und Regel 2 sind nicht berührt.
- **Bisherige Ausnahmen der Zeile Spot Kern:** **E-228** Wechselmail (*aussetzen · wieder aufnehmen · Maximum*; „Maximum“ wartet auf die
  Bestätigung) · **E-232** K1-Teilverkauf (Mail + Statusseite; Begründung dort: eine **Handlung** an einem gehaltenen Bestand, Gegenstück
  zur Wechselmail, selten, ginge auf der Statusseite allein unter). Beide als *Hinweis mit Vorbehalt*, Ausführung beim Nutzer.
- **Statusseite soll laut E-229 zeigen** (beschlossen, nicht gebaut): q-Stufen als Dollar-Grenzen und den Kanal. Ob die Zone erreicht ist,
  wäre dort also ablesbar — nur nicht als Hinweis „Geld bereitstellen“. Die Kapitulationsmarken „k von n“ stehen laut E-229 **in jeder
  Mail**, nicht auf der Statusseite.
- **„einsetzen“** fällt auf **denselben Auslöser** wie der Wechsel „Maximum“ (Bestätigung, Lesart E-228) — dafür gibt es **schon** einen
  Mail-Anlass; E-233 nannte das *„erweitert deren Inhalt um eine zweite Handlung“*.
- **„bereithalten“** (Zoneneintritt q ≤ 0,20, je Episode) hat **keinen** bestehenden Mail-Anlass: ob der Zoneneintritt selbst einen
  Sparplan-Wechsel auslöst (Pause-Raten an den q-Stufen, E-231), ist offen (Frage 10).
- **Häufigkeit** (Beschreibung §27.14, BTC, Episoden seit Mitte 2014 bis 04.10.2026): q ≤ 0,20 in **8 Episoden** (≈ 0,7 je Jahr), davon 2
  außerhalb aller Ereignisfenster (2023-05, 2023-08) und 2026 im Fenster eines Gegenfalls (vorläufig) — **an keinem Boden also 3 von 8**
  (2026 vorläufig); Bestätigungen in 6 Episoden, 3 an keinem Boden.
- **Zweck des Vorlaufs** (E-234): Zeit, das Fiat bereitzustellen — eine **Handlung** des Nutzers (Überweisung), kein bloßer Zustand.
  Vorlauf je Boden 2015 −172 T, 2018 −25 T, 2020 +0 T, 2022 −175 T (Episodenbeginn ≈ −182 T).

- **O1 (Empfehlung, aus Zweck und Aufbau, nicht aus Messung) — „bereithalten“ als eigene Mail + Statusseite; „einsetzen“ als Zusatz der
  Wechselmail „Maximum“ + Statusseite.** *Was du merkst:* eine Mail, wenn BTC in die Zone fällt, und an der Bestätigung steht in der
  Wechselmail zusätzlich der Zusatzgeld-Hinweis. *Wirkung:* der Vorlauf erreicht den Nutzer, auch wenn er die Statusseite nicht ansieht;
  höchstens **eine Mail je Zonenepisode** (bisher ≈ 0,7 je Jahr). **Dritte ausdrückliche Ausnahme von E-223** für die Zeile Spot Kern —
  mit **ähnlicher** Begründung wie E-232 (Handlung, selten, ginge sonst unter; anders als dort kein Kauf/Verkauf, sondern eine
  vorbereitende Überweisung). „einsetzen“ braucht **keine** neue Ausnahme (E-228 erweitert). Statusseite: *Hinweis „bereithalten“ seit …*
  bzw. *Hinweis „einsetzen“ am …* (ob ausgeführt wurde, weiß das System nur durch Eintrag des Nutzers, E-233). Zoneneintritt und
  Bestätigung kamen bisher nie am selben Tag (2020: +0 T / +1 T — **zwei Mails an zwei Tagen**); fallen sie doch zusammen, eine Sammelmail
  (wie E-232). *Nachteile:* (a) **E-223 wird weiter ausgehöhlt** — die Zeile Spot Kern trägt dann aussetzen · wieder aufnehmen · Maximum ·
  bis zu drei K1-Mails · „bereithalten“; (b) **Fehlhinweise per Mail:** in 3 von 8 Episoden kein Boden — 2023 hätte der Nutzer zweimal
  umsonst Geld bereitgestellt; (c) mit einer Mail stellt der Nutzer das Geld eher **früh** bereit (Vorlauf bis rund 6 Monate — 2015 −172 T,
  2022 ab Episodenbeginn ≈ −182 T) — liegt es dann auf der Börse, trägt es länger **Wartekosten** und **Verwahrrisiko** (FTX). Bei O2/O4 ist das schwächer.
- **O2 — „bereithalten“ nur Statusseite; „einsetzen“ als Zusatz der Wechselmail „Maximum“ + Statusseite.** *Was du merkst:* keine Mail beim
  Zoneneintritt; die Statusseite zeigt den Hinweis, die Wechselmail an der Bestätigung nennt das Zusatzgeld. *Wirkung:* **keine** neue
  Ausnahme, E-223 bleibt wie es ist; der Vorlauf hängt daran, dass der Nutzer die Statusseite ansieht — der Zweck von W2 geht **leicht
  verloren**; ohne Ansicht wird der Nutzer erst an der Bestätigung erreicht (wie W1 in 10 a, nicht gewählt). Mit deutlicher Markierung
  auf der Statusseite oder später als Mitteilung der Mobile App (Neudesign 29.11., nicht entschieden) wäre der Nachteil kleiner.
- **O3 — „bereithalten“ als Zusatz der nächsten Mail der Zeile Spot Kern, sonst Statusseite; „einsetzen“ wie O1.** *Was du merkst:* den
  Hinweis erst, wenn ohnehin eine Spot-Kern-Mail kommt. *Wirkung:* keine neue Ausnahme; **wann** der Hinweis ankommt, hängt an einem fremden
  Anlass — heute kommt am Zoneneintritt keine Spot-Kern-Mail sicher (Wechsel „wieder aufnehmen“ hängt an der **offenen Pause-Regel**,
  K1-Mails kommen oben, nicht unten). Der Vorlauf ist damit heute nicht beschreibbar (wie W4 in 10 a). Legt nebenbei nahe, dass Frage 10
  den Zoneneintritt zum Wechsel-Anlass macht.
- **O4 — beide nur Statusseite.** *Was du merkst:* keine Mail zum Zusatzgeld, auch nicht an der Bestätigung. *Wirkung:* keine Ausnahme;
  die Wechselmail „Maximum“ nennt dann nur die Pause-Raten, das Zusatzgeld nicht — obwohl beides am selben Tag ansteht; Vorlauf wie O2.
  Am weitesten weg vom Nutzerwort *„Fiat auf der Börse … falls der Fall eintritt“*.
- **O5 — beide als eigene Mail** (auch „einsetzen“ getrennt von der Wechselmail). *Was du merkst:* an der Bestätigung zwei Mails am selben
  Tag. *Wirkung:* „einsetzen“ würde eine **vierte** Ausnahme statt einer Erweiterung von E-228. Kein Vorteil gegenüber O1 erkennbar — der
  Vollständigkeit halber genannt.
- **O6 — 10 b zurückstellen, bis Frage 10 klärt, ob der Zoneneintritt ein Sparplan-Wechsel wird.** *Was du merkst:* jetzt nichts. *Wirkung:*
  wird der Zoneneintritt ein Wechsel (Pause-Raten an q ≤ 0,20), fällt „bereithalten“ ohne neue Ausnahme in **diese** Wechselmail; wird er
  es nicht, kommt 10 b mit den Optionen O1–O4 wieder. Nachteil: der Ort bleibt bis zu den Töpfen offen, die der Nutzer *„viel später“*
  behandeln will — gegen *„Erst 10 klein“*.

*Für alle:* **Vorbehalt aus E-233** in jedem Hinweis (Mail und Statusseite); **kein Betrag**, keine Ausführung; Heute-Stufe Bewertung.
Kopplungen an **Frage 10** (später): (i) kommt **„einsetzen“ je Bestätigung** (2022: Juni und November), gibt es beim zweiten Mal —
*Annahme:* „Maximum“ gilt bis dahin fort (wie lange es gilt, ist nicht entschieden) — **keinen Wechsel** „Maximum“ mehr; dann braucht
„einsetzen“ einen eigenen Anlass (bei O1 eine Erweiterung der Ausnahme, bei O2/O4 nur Statusseite); (ii) ob das **Ende von „bereit“**
eine Mail bekommt, wird mit der Ende-Regel entschieden; (iii) macht Frage 10 den Zoneneintritt zum Sparplan-Wechsel, fällt „bereithalten“
in **diese** Wechselmail und die dritte Ausnahme aus O1 wird gegenstandslos. Geltung je Asset (Hinweise heute nur aus BTC-q) → Frage 11;
Prüfmaßstab → Frage 12. Gemessen wird in P2 nicht (E-216). **Kein Code, Betrieb unverändert.**

**Entschieden 08.12.2026:** **10 b = O1** → **E-235** (Nutzer: *„O1 Mail + Statusseite“*). „Bereithalten“ als eigene Mail mit Vorbehalt (dritte Ausnahme von E-223) + Statusseite; „einsetzen“ als Zusatz der Wechselmail „Maximum“ + Statusseite; Nachteile (Aushöhlung E-223, Fehlhinweise, Wartekosten/Verwahrrisiko) in Kauf genommen, (b)/(c) in den Vorbehalt.

*Gegenprüfung 08.12. (10 b) eingearbeitet:* „ohne Boden“ 3 von 8 statt 2; Statusseite „soll zeigen“, Zählung „k von n“ steht in jeder
Mail, nicht dort; Nachteile von O1 (Aushöhlung E-223, Fehlhinweise per Mail, Wartekosten/Verwahrrisiko durch frühes Bereitstellen);
Statusseite nennt Hinweise, nicht Ausführung; Begründung nur „ähnlich“ E-232; O6 ergänzt; Kopplung (i) als Annahme; Episoden seit Mitte
2014; 2020 zwei Mails an zwei Tagen; „Hinweis mit Vorbehalt, kein Signal“; Klartext-Frage und „Was du merkst“ je Option.

*Gegenprüfung 07.12. (9 c) eingearbeitet:* erste Fassung band Ort und Auslöser des Hinweises (Mailtext „Boden bestätigt — Pause-Raten
einsetzen“) mit ein und nahm damit Frage 10 vorweg → auf ja/nein beschränkt; alle vier Werte ab 2023, A-Zone ≠ q-Zone, fallendes Messer
und Wartekosten ergänzt, Nutzerworte beider Richtungen, drei Geldquellen an Frage 10 gekoppelt, „nicht nachrechenbar“ berichtigt,
Vorteile von C2 ergänzt, Geltung je Asset → Frage 11.

**Danach:** Frage 10 Töpfe (ein oder zwei Töpfe — Erlös eines Teilverkaufs zu den Pause-Raten oder Rückkauf nach E-69; was hängt an den q-Stufen, was an der Bestätigung) · Frage 11 ETH/SOL · Frage 12
Prüfmaßstab für seltene Ereignisse.

*Gegenprüfung 07.12. eingearbeitet:* die Pause war als gemessen dargestellt (E-227: ungemessen) — berichtigt; die erste Empfehlung „ein Topf“
hätte die Lesart K2 nebenbei entschieden — jetzt offen als Wirkung von A1 („ändert E-226“); EURCV aus der Empfehlung genommen, Steuer als
nachgelagert; drei Schalter statt vier gemischter Möglichkeiten; Vergleich je Möglichkeit ergänzt; Drittel nach Spot §12.11.

### 27.16 N, Frage 11 — gelten die Regeln der Zeile Spot Kern auch für ETH und SOL? (Vorlage 08.12.2026, gegengeprüft; 11 a → E-236, 11 b → E-237, Nachtrag 2 → E-238)

*In Klartext:* Bisher ist alles aus **BTC** gebaut — Klima q, Zone, Kapitulationsbestätigung, Dollar-Grenzen. Du führst aber je einen
Sparplan für **BTC, ETH und SOL** (E-148). Frage 11 klärt, was davon für ETH und SOL gilt. Sie hat drei Teile, **je eine Entscheidung**:
**11 a** welche Lage steuert die Sparpläne ETH und SOL (Pause, Maximum) · **11 b** der K1-Teilverkaufs-Hinweis je Asset (E-232) ·
**11 c** der Zusatzgeld-Hinweis je Asset (E-233 bis E-235). Hier liegt **11 a** vor; 11 b und 11 c folgen, weil sie auf 11 a aufbauen.
Ob die gesammelten Pause-Raten je Asset oder gemeinsam liegen, ist eine **Topf**-Frage — mit dem Rest von Frage 10 später.

**11 a — welche Lage steuert die Sparpläne ETH und SOL?**

*Was feststeht:*
- **E-64** (Entscheidungstext 05.10., zur **Fassung 3** *gewichten*, die nicht stimmig war): *„q ist das Klima aus BTC … Gilt für BTC und
  ETH“*; Spot §8.10: *„q stammt immer von BTC, auch für ETH-Käufe: Das Klima ist der Markt.“* Grund (Spot §8.9): ETH-eigene Perzentile
  standen bis 2019 auf ein bis drei Jahren und **meldeten 2018 zu früh** (erste ETH-Zone bei 474–789 $, danach −86 %); **ab 2019 war ETH mit
  eigener Zone unauffällig** (+0 / −29 Pp). Dass E-64 auch den **bedingten Sparplan** (E-227) steuert, ist eine **Lesart**, keine Entscheidung.
  SOL gab es damals im Kern noch nicht (Kern BTC/ETH/SOL erst E-68, 06.10.).
- **E-227** offen: *„ob die BTC-Grenze auch die ETH- und SOL-Pläne steuert“*. Nutzerbild dort: *„sparpläne laufen nicht im bullenmarkt
  weiter bzw. durch z.B. kaufen und DCA bis max 70 k“* — „sparpläne“ steht in der Mehrzahl (*Lesart:* alle drei gemeint), die Grenze 70 k
  ist ein **BTC**-Kurs.
- **Gemessen, verwandt (Spot §8.9/§8.11, seit 2017):** ETH mit **BTC-Klima** (Fassung 3) gegen DCA 4 von 8 Startjahren, E1 0,54 · E2 0,94 ·
  E3 1,02 — **nicht stimmig**, wie bei BTC; ETH mit **eigenem** q im selben Bereich (0,94–1,04, Auskunft) — **die Messung trennt BTC-Lage
  und eigene Lage für ETH nicht.** ETH-eigene A-Zone (F2): F2-H1 seit 2017 −69 / −244 Pp, fallendes Messer 8 von 11. **SOL:** für den
  **Einstieg** keine Klima-Messung; für den **Ausstieg** wurde K1 mit BTC-q schon auf SOL gemessen (§12.3/§12.9; Teil 11 b).
- **Datenlage:** CoinMetrics (MVRV, Umlauf) am Desktop **nur BTC und ETH** (`data/_spot/coinmetrics.db`); SOL nur Kurse ab 11.08.2020
  (`messdaten.db`, Messbasis). Ein SOL-eigenes q hätte aus Kursen **2 von 3 Bestandteilen** (Rückgang vom Hoch, Abstand zum
  200-Wochen-Schnitt — dieser erst ab etwa 06.2024), ohne MVRV, auf kurzer Perzentilbasis wie ETH 2018. Am NB fehlt die q-Geschichte
  schon für BTC (E-229 offen).
- **Die Bodenregel E-229/§27.14 ist nur für BTC beschrieben.** *Beschreibung nach dem Blick, keine Messung (08.12., nur lesend; Kurse bis
  04.10. bzw. SOL 20.09.2026; Fenster 2018-01 bis 2019-06 · 2020-02 bis 2020-04 · 2022-01 bis 2023-06 · 2025-10 bis 2026-10; für SOL
  ein Bärenmarkt, n = 1):* Tiefs je Bärenmarkt —

  | | BTC | ETH | SOL |
  |---|---|---|---|
  | 2018 | 15.12.2018 | **15.12.2018** (gleicher Tag) | — (Daten ab 08.2020) |
  | 2020 | 12.03.2020 | **12.03.2020** (gleicher Tag) | — |
  | 2022 | 09.11.2022 | **18.06.2022** (5 T nach der ersten BTC-Bestätigung, 144 T vor dem BTC-Tief) | **29.12.2022** (nach FTX, 50 T nach dem BTC-Tief) |
  | 2026 *(vorläufig)* | 30.06.2026 | 06.06.2026 | 06.06.2026 |

  An den BTC-Bestätigungen 2022: **ETH** am 13.06. +20 % über seinem Tief, danach noch −17 % bis 18.06.; am 08.11. +34 %, danach −18 % am
  09.11. — unter das Juni-Tief ging ETH bis Mitte 2023 nicht mehr. **SOL** am 13.06. +197 %, danach noch −66 %; am 08.11. +153 %, danach −60 %.
  2018 zeigte die BTC-Regel nicht an (E-230).

*Je Option: was du merkst · Wirkung · was sie für 11 b / 11 c schon festlegt.*
- **G1 — die BTC-Lage steuert alle drei Sparpläne gemeinsam.** Pause, wieder aufnehmen, Maximum, Zone und Bestätigung aus BTC, für BTC,
  ETH und SOL; **eine** Wechselmail für alle drei. *Merkst:* ein Zustand, eine Mail, drei Pläne. *Wirkung:* führt die Lesart von E-64
  (*„das Klima ist der Markt“*) fort und dehnt sie auf SOL aus; keine neue Datenquelle, keine neue Regel. **Nachteile:** die Tiefs von ETH und
  SOL liegen nicht immer bei BTC — 2018 und 2020 am selben Tag, 2022 ETH 144 T früher, SOL 50 T später; Pause-Raten in SOL wären 2022 bei
  +153 % bis +197 % über dem späteren Tief eingesetzt worden (ein **asset-eigenes** Risiko); für ETH nicht stimmig (wie BTC), für SOL
  ungemessen; stützt sich auf eine Lesart. *Legt fest:* der **Zeitpunkt** von „bereithalten“/„einsetzen“ wäre für ETH/SOL derselbe wie für
  BTC — **ob** der Zusatzgeld-Hinweis für ETH/SOL gilt, bleibt 11 c; K1 bleibt 11 b.
- **G1+ (Empfehlung, aus der Lesart von E-64, dem Nutzerwort „sparpläne“ und dem Aufbau, nicht aus Messung) — wie G1, dazu zeigt die
  Wechselmail je Asset den eigenen Stand als Fakt** (Rückgang vom eigenen Hoch, Stand gegen das eigene Tief des Zyklus bisher), **ohne dass er
  etwas auslöst**. *Merkst:* eine Mail, drei Pläne, je Asset eine Zeile *„ETH −x % vom Hoch“*. *Wirkung:* wie G1; der Nachteil „SOL/ETH
  laufen anders“ wird **sichtbar**, nicht geregelt — die Entscheidung je Asset bleibt bei dir. Information als Zusatz einer Handlungsmail
  (E-223, keine neue Ausnahme). *Legt fest:* wie G1.
- **G2 — jede Münze ihre eigene Lage** (eigenes q, eigene Zone, eigene Bestätigung). *Merkst:* drei Zustände, bis zu drei Wechselmails an
  verschiedenen Tagen. *Wirkung:* träfe das eigene Tief vielleicht eher (2022 ETH Juni, SOL Dezember) — **beschrieben ist das nicht**; für ETH
  trennt die Messung es nicht von G1 (0,94–1,04 gegen BTC-q), seit 2019 unauffällig; **ändert die Lesart von E-64**; SOL nur 2 von 3
  Bestandteilen auf kurzer Basis; drei neue Bodenregeln wären Fassung n+1 (E-63), nur Beschreibung, in P2 nicht (E-216). Jede weitere
  Wechselmail fällt unter die bestehende Ausnahme E-228, macht aber mehr Mails. *Legt fest:* eigene Zeitpunkte für 11 c.
- **G3 — Zone aus BTC, Bestätigung aus dem eigenen Sturz** (Tages-/7-Tage-Rendite ≤ −3 σ **des Assets** an einem Tag mit BTC-q des Vortags
  ≤ 0,20). *Merkst:* gemeinsame Bereitschaft, „Maximum“ je Asset an eigenen Tagen. *Wirkung:* behält die BTC-Zone, reagiert auf eigene
  Kapitulation (SOL/FTX); keine neue Quelle (eigene Schwankung aus `messdaten.db`); **neue Regel ohne Beschreibung** (E-63), in P2 nicht zu
  klären; mehr Wechselmails. *Legt fest:* „bereithalten“ gemeinsam, „einsetzen“ je Asset (11 c).
- **G4 — nur der BTC-Plan ist bedingt, ETH und SOL laufen als gewöhnlicher Sparplan weiter.** *Merkst:* Wechselmails nur für BTC. *Wirkung:*
  am nächsten an der Messung (*regelmäßig kaufen ist nicht zu schlagen*; ETH mit BTC-Klima F3 4 von 8, nicht stimmig); **gegen die Lesart**
  „sparpläne“ (Mehrzahl) und gegen die Lesart von E-64 für ETH; Pause-Raten nur aus BTC — weniger Geld am Boden. *Legt fest:* für ETH/SOL
  keinen Wechsel-Anlass — ein Zusatzgeld-Hinweis dort bräuchte in 11 c einen eigenen oder keinen.
- **G5 — BTC und ETH bedingt nach BTC-Lage (E-64 wörtlich), SOL läuft unbedingt weiter.** *Merkst:* eine Wechselmail für BTC und ETH.
  *Wirkung:* hält den Wortlaut von E-64 ein, ohne ihn auf SOL auszudehnen (SOL ungemessen, kurze Geschichte, 2022 −60/−66 % nach den
  BTC-Bestätigungen); SOL ohne Pause/Maximum. *Legt fest:* für SOL wie G4, für ETH wie G1.
- **G0 — zurückstellen: ETH und SOL laufen vorläufig unbedingt, bis die BTC-Regel vorwärts gelaufen ist** (E-200 B). *Merkst:* vorerst wie
  G4. *Wirkung:* nichts wird ohne Beleg ausgedehnt; vorwärts belegt ist frühestens nach dem nächsten Boden — das kann Jahre dauern und
  P2 endet am 08.01.2027 (E-217); die Frage kommt dann wieder. *Legt fest:* nichts.

*Für alle:* kein Betrag, keine Ausführung, Hinweis mit Vorbehalt (E-228); Heute-Stufe Bewertung; Dollar-Grenzen und Kanal (E-229) bleiben
BTC-Kurse. Keine Messung in P2 (E-216); vorwärts nach dem Bau (E-200 B). Regel 3: keine Option urteilt ein Asset ab — es geht um die
Herkunft des Auslösers.
**Danach:** 11 b (K1 je Asset; Spot §12.9 maß K1 mit BTC-q auf ETH 1,10 · 1,15 · 1,02 · 1,00 · 1,00 und SOL 1,03 · 1,03 · 1,00 · 1,00) ·
11 c (Zusatzgeld je Asset) · Frage 12 Prüfmaßstab. **Kein Code, Betrieb unverändert.**

**Entschieden 08.12.2026:** **11 a = G1+** → **E-236** (Nutzer: *„G1+ BTC + Fakt je Asset“*). Die BTC-Lage steuert alle drei Sparpläne gemeinsam, eine Wechselmail; je Asset der eigene Stand (Rückgang vom Hoch, Stand gegen das Tief des Zyklus) als Fakt ohne Auslöser; Abweichungen der Tiefs (2022) in Kauf genommen und sichtbar gemacht. Weiter: 11 b.

*Gegenprüfung 08.12. (11 a) eingearbeitet:* „danach kein tieferes“ bei ETH falsch (−17 % / −18 %, nur das Juni-Tief hielt); SOL −66 % ab
13.06.; Zitat „Klima ist der Markt“ aus Spot §8.10, nicht E-64; E-64 ist Entscheidungstext zur Fassung 3, Ausdehnung auf E-227 als Lesart;
SOL-eigenes q mit 2 von 3 Bestandteilen möglich, G3 ohne neue Quelle; ETH ab 2019 unauffällig, Messung trennt G1/G2 nicht; G4 mit F3
statt F2-H1; K1 auf SOL schon gemessen; G0 und G1+ ergänzt; Nachteile G1 vervollständigt; je Option „legt fest“ für 11 b/11 c;
„Beschreibung nach dem Blick“ mit Fenstern und n = 1; „sparpläne“ als Lesart.

**11 b — gilt der K1-Teilverkaufs-Hinweis (E-232) auch für ETH und SOL, und auf welchen Bestand bezieht sich „je ein Zehntel“?**
(Vorlage 08.12., gegengeprüft, nichts entschieden; regelt nur die **Geltung je Asset** — Rückkauf, Erlös und Töpfe bleiben Frage 10,
Mailtext beim Bau)

*In Klartext:* Wenn die starke Überhitzung kippt (BTC-q war in diesem Zyklus bei 0,90 oder darüber und fällt unter 0,85 / 0,75 / 0,65),
kommt ein Hinweis „Teilverkauf erwägen, je ein Zehntel“. Soll er auch für deine ETH- und SOL-Bestände gelten — und wenn ja, nach welcher Regel?

*Was feststeht:*
- **E-232:** K1-Verkaufsteil kommt zurück, Mail mit Vorbehalt + Statusseite, höchstens drei Mails je Zyklus (Sammelmail bei gleichem Tag),
  wieder scharf erst nach einer Zone und erneuter Überhitzung; offen *„auf welchen Bestand sich ‚je ein Zehntel‘ bezieht, eigener Hinweis
  für ETH/SOL“*. **E-236:** die **BTC-Lage** steuert die drei **Sparpläne**; die Wechselmail zeigt je Asset den eigenen Stand als Fakt;
  K1 je Asset hat E-236 ausdrücklich offen gelassen.
- **Gemessen (Spot §12.3/§12.8/§12.9, Beleg `d2_fassung2.txt`; Beschreibung, zweiter Blick auf 2–3 Zyklen; Daten bis 04.10. bzw. SOL
  20.09.2026):** Auslöser war das **BTC-q für alle drei Werte**; Verkauf **10 % des eigenen Bestands** je Stufe; Zufluss **nie unterbrochen**;
  Rückkauf gestaffelt in der Zone (q ≤ 0,20 / 0,10 / 0,05, Rest nach 12 Monaten). „Stimmig“ vorab: Stück ÷ Halten > 1 bei **BTC und ETH**
  in ≥ 2/3 der Starts und Start 2024 nicht unter 0,95; **SOL nur Auskunft** (kurze Reihe). *Lesehilfe:* ein Wert über 1 heißt am Ende
  **mehr Stück** als ohne Verkauf; gezählt wird ungerundet (> 1).

  | Stück am Ende ÷ nie verkaufen | BTC (2015/17/19/21/23/24) | ETH (2017/19/21/23/24) | SOL (2020/21/23/24) |
  |---|---|---|---|
  | **K1** (scharf ab 0,90, Fall unter 0,85/0,75/0,65) | 0,99 · 1,16 · 1,14 · 1,01 · 1,00 · 1,00 — **3 von 6** | 1,10 · 1,15 · 1,02 · 1,00 · 1,00 — **3 von 5** | 1,03 · 1,03 · 1,00 · 1,00 — 2 von 4 (Auskunft) |
  | K2 (scharf ab 0,80, Fall 0,10/0,20/0,30 unter das Zyklushoch von q) | 1,10 · 1,15 · 1,04 · 0,93 · 0,94 · 0,98 — **3 von 6** | **1,86** · 1,20 · 1,05 · 1,01 · 1,00 (1,003) — **5 von 5** | 1,16 · 1,15 · 1,09 · 1,02 — 4 von 4 (Auskunft) |
  | Entnahme dK1 (Rest + Entnommenes ÷ Halten) | 0,66 · 0,85 · 0,90 · 0,99 · 1,00 · 1,00 | 0,91 · 0,97 · 1,00 · 1,00 · 1,00 | 0,87 · 0,93 · 1,00 · 1,00 |
  | Entnahme dK2 | 0,62 · 0,77 · 0,84 · 0,93 · 0,95 · 0,98 | 0,92 · 1,00 · 1,02 · 1,01 · 1,00 | 0,97 · 1,03 · 1,09 · 1,02 |
  | Geld am Stichtag noch wartend (K1 / K2) | 0 % / 21 % | 0 % / 9 % | 0 % / 30 % |

  **K1** ist mit Rückkauf bei keinem Asset spürbar schlechter als Halten (Minimum BTC 0,99, ETH und SOL 1,00) und hängt im Kern an **einem**
  Ereignis (2021: 21.01./16.05./19.05.); die **Frühauslösung** 06./11.01.2017 (kurzer Ausschlag) kostete beim BTC-Start 2015 und ließ für das Hoch
  12/2017 keine Stufe übrig. **Seit 2023 löste K1 nie aus** (Daten bis 04.10.2026): im ETF-Markt erreichte q höchstens 0,86 (§12.1).
  **K2** verkaufte 2017 und 2021 fast gleichzeitig mit K1 (Signaltage 2021: 21.01./15.05./19.05., §12.8; ausgeführt am Folgetag), dazu
  30.01.2018 und 2024 (19.03./01.05./05.08.). Nach dem Vorab-Kriterium **nicht stimmig**, weil BTC nur 3 von 6; **ETH allein** erfüllt es (5 von 5, 2024 knapp 1,003),
  SOL als Auskunft 4 von 4. Die ETH-Höhe 1,86 (Start 2017) kommt aus **einem** Verkauf (30.01.2018); die Starts 2019–2024 liegen auch ohne ihn über 1.
- **Bestand = frei + gestakt** (Projektregel); ob und wie gestakte Teile vor einem Verkauf frei werden, ist Ausführung beim Nutzer.
  Steuer und Gebühren nachgelagert (Regel 2).

*Je Option: was du merkst · Wirkung · was sie festlegt.*
- **V1 (Empfehlung, aus E-232, der Lesart von E-236 und der gemessenen Form, nicht aus einem Befund) — K1 gilt für alle drei, ausgelöst vom
  BTC-q, je ein Zehntel des eigenen Bestands je Asset.** *Merkst:* dieselbe K1-Mail (höchstens drei je Zyklus) nennt BTC, ETH und SOL mit je
  einem Zehntel. *Wirkung:* **gleicher Auslöser und gleicher Verkaufsteil wie gemessen** (§12.3); Zufluss (heute bedingt, E-227/E-231) und
  Rückkauf (Frage 10) weichen ab bzw. sind offen. Keine weiteren Mails, keine neue Ausnahme (E-232 deckt sie); passt zur Lesart von E-236
  (eine Lage für alle drei). Vorbehalt je Asset: nicht stimmig (BTC 3 von 6, ETH 3 von 5, SOL Auskunft 2 von 4), mit Rückkauf nie spürbar
  schlechter, bei Entnahme ein Preis (ETH dK1 bis 0,91, SOL bis 0,87). **Nachteile:** im ETF-Markt bisher **stumm** (seit 2023 kein Auslösen)
  — für alle drei; Frühauslösung 2017; die Hochs der drei liegen nicht beisammen (2025: SOL 18.01., ETH 22.08., BTC 06.10.; E-236) — ein
  BTC-Auslöser trifft das Hoch von ETH/SOL nicht gezielt. *Legt fest:* Bezug „je ein Zehntel“ = eigener Bestand je Asset. Ob die K1-Mail —
  wie die Wechselmail nach E-236 — den eigenen Stand je Asset als Fakt zeigt, wäre eine Erweiterung von E-236: **naheliegend, beim Bau**.
- **V2 — K1 nur für BTC; ETH und SOL ohne Verkaufshinweis.** *Merkst:* K1-Mail nennt nur BTC. *Wirkung:* weniger Hinweise, nichts Unbelegtes
  für ETH/SOL (ETH ist mit 3 von 5 ebenso wenig stimmig wie BTC); **weicht von der Lesart von E-236 ab** (eine Lage für alle drei); Gewinne aus
  einer Überhitzung bei ETH/SOL werden nicht angesprochen, obwohl K1 dort gemessen nie spürbar schlechter war. *Legt fest:* Bezug = BTC-Bestand.
- **V5 — K1 für BTC und ETH, SOL ohne Verkaufshinweis** (wie G5 in 11 a). *Merkst:* K1-Mail nennt BTC und ETH. *Wirkung:* bleibt im Geltungsbereich
  des Vorab-Kriteriums (BTC und ETH; SOL war nur Auskunft); SOL ohne Hinweis, obwohl dort K1 nie schlechter war (2 von 4, Auskunft); weicht für
  SOL von der Lesart von E-236 ab. *Legt fest:* Bezug = eigener Bestand BTC und ETH.
- **V3 — K1 für BTC, K2 für ETH und SOL** (scharf ab BTC-q 0,80, Verkauf beim Fall 0,10/0,20/0,30 unter das Zyklushoch von q). *Merkst:* für
  BTC wie V1; für ETH/SOL ein eigener Hinweis an anderen Tagen, häufiger (2024 dreimal). *Wirkung:* die **einzige** gemessene Form, die für
  **ETH** das Vorab-Kriterium erfüllt (5 von 5; SOL als Auskunft 4 von 4) und die **im ETF-Markt überhaupt auslöst**; Entnahme ist bei ETH/SOL
  mit K2 günstiger als mit K1 (dK2 ETH 0,92–1,02, SOL 0,97–1,09). **Aber:** zweiter Blick auf dieselben Daten (Fassung n+1 nur Beschreibung,
  E-63); das gemeinsame Kriterium (BTC **und** ETH) nachträglich **je Asset** aufzuteilen ist selbst eine Wahl nach dem Blick; K2 hängt stärker am
  **Rückkauf** (Frage 10; am Stichtag warteten bei ETH 9 %, SOL 30 %); **neue Mail-Anlässe** für ETH/SOL — Erweiterung der Ausnahme E-232.
  *Legt fest:* eigene Regel je Asset-Gruppe, Bezug eigener Bestand.
- **V0 — zurückstellen bis Frage 10 (Rückkauf).** *Merkst:* vorerst K1 wie E-232, ohne Aussage zu ETH/SOL. *Wirkung:* die Zahlen hängen am
  Rückkauf (mit Rückkauf ≥ 0,99, mit Entnahme bis 0,87); die Geltung je Asset selbst hängt nicht daran. Frage 10 kommt *„viel später“*.

*Erwogen, nicht vorgelegt:* **ein Zehntel des Kern-Gesamtwerts aus dem übergewichteten Asset** — ungemessen, braucht ein Zielverhältnis, das
du heute nicht führst (E-148), und nähme die Topf- und Ausgleichsfrage aus Frage 10 vorweg · **eigenes q je Asset für den Ausstieg** — neue
Regel ohne Beschreibung (E-63), für SOL nur 2 von 3 Bestandteilen (§27.16, 11 a).

*Für alle:* Hinweis mit Vorbehalt, kein Betrag in Euro, keine Ausführung; Heute-Stufe Bewertung; keine Messung in P2 (E-216); Steuer und
Gebühren nachgelagert (Regel 2); Regel 3 — kein Asset wird abgeurteilt, es geht um Geltung und Auslöser. **Beim Bau festzulegen:** scharf bei
q **≥** 0,90 (so gemessen, §12.8; im Januar 2017 genau 0,90) — E-232 schreibt „über 0,90“. **Danach:** 11 c (Zusatzgeld je Asset), Frage 12.
**Kein Code, Betrieb unverändert.**

*Gegenprüfung 08.12. (11 b) eingearbeitet:* ETH K2 5 von 5 (ungerundet 1,003, nicht 4 von 5); K1 hängt an 2021, 2017 war Frühauslösung;
V1 nicht „genau die gemessene Form“ (Zufluss bedingt, Rückkauf offen); V2 mit Vorteilen, E-236 als Lesart; V3 mit Wartegeld je Asset (ETH 9 %,
SOL 30 %), dK2 günstiger, Nachteil „Kriterium nachträglich je Asset“; V5 ergänzt; Nachteile V1 (Frühauslösung, Hochs nicht beisammen); Fakt je
Asset in der K1-Mail als Erweiterung von E-236; Datenstand; K2-Daten 2021; Schwelle ≥ 0,90; V4 als „erwogen“, weil es Frage 10 vorwegnähme;
Lesehilfe.

*Nutzerfrage 08.12. zu 11 b:* *„Wäre eher für V3 - welche Nachteile ergeben sich daraus, wo wäre der Vorteil von V1?“* (nichts entschieden;
Antwort gegengeprüft)

*Was die Messung zu V1 gegen V3 sagt (Beleg `d2_fassung2.txt`):* für **BTC** sind V1 und V3 gleich (beide K1). Für **ETH und SOL liegt K2 in
jedem Startjahr auf oder über K1** — mit Rückkauf (ETH 1,86 / 1,20 / 1,05 / 1,01 / 1,003 gegen 1,10 / 1,15 / 1,02 / 1,00 / 1,00; SOL 1,16 / 1,15 /
1,09 / 1,02 gegen 1,03 / 1,03 / 1,00 / 1,00) und mit Entnahme (dK2 ETH 0,92–1,02 gegen dK1 0,91–1,00; SOL 0,97–1,09 gegen 0,87–1,00). *„Nie
spürbar schlechter als Halten“* gilt für beide. **Die Messung spricht für ETH/SOL nicht gegen V3** — die Nachteile von V3 liegen in der
Belastbarkeit und im Aufbau, nicht im gemessenen Ergebnis.

*Woher der Vorteil von K2 im ETF-Markt kommt (Beleg und Kurse, nur lesend; Daten bis 04.10. bzw. SOL 20.09.2026; Beschreibung nach dem
Blick):* K2 verkaufte 2024 bei **allen drei an denselben Tagen** (BTC-q; ausgeführt 20.03./02.05./06.08.2024) — BTC bei 67.848 / 59.170 /
56.047 $ (Mittel ≈ 61.000), ETH bei 3.519 / 2.989 / 2.459 $ (≈ 2.990), SOL bei 192 / 138 / 144 $ (≈ 158). Zurückgekauft wurde nach dem Messplan
an zwei Tagen (q ≤ 0,20 am 06.02.2026, q ≤ 0,10 am 06.06.2026; die Stufe 0,05 kam nicht, ein Drittel wartet noch): BTC 70.648 / 60.772 $
(≈ 65.700, **teurer** als verkauft), ETH 2.064 / 1.565 $ (≈ 1.810, rund −39 %), SOL 87,5 / 62,2 $ (≈ 75, rund −53 %). ETH/BTC fiel dazwischen von
0,044–0,052 auf 0,026–0,029, SOL/BTC von 0,0023–0,0028 auf 0,0010–0,0012. **Derselbe Auslöser kostete bei BTC 2–7 % Stück** (Starts 2021–2024:
0,93 · 0,94 · 0,98) und brachte bei ETH/SOL ein Plus — weil **ETH und SOL von 2024 bis 2026 deutlich stärker fielen als BTC**. Der Vorteil im
ETF-Markt ist also **eine** Episode relativer Schwäche gegen BTC, nicht ein besseres Timing des Auslösers.

*Nachteile von V3:*
1. **Belastbarkeit:** zweiter Blick (E-63); das gemeinsame Kriterium BTC **und** ETH wird erst nach dem Ergebnis je Asset aufgeteilt; das
   ETH-„5 von 5“ ruht auf drei Episoden (2017/18, 2021, 2024–26), und die fünf Starts sind **nicht unabhängig** — alle enthalten 2024–26, die
   Starts 2023 und 2024 **nur** diese (dort knapp über 1: ETH 1,01 / 1,003; SOL 1,09 / 1,02 als Auskunft). SOL: ein Zyklus, kurze Reihe.
2. **Der Vorteil 2024–26 ist relative Schwäche, kein Timing** (s. o.): folgt ETH/SOL künftig BTC oder läuft besser, verkauft K2 an denselben
   Tagen ohne Vorteil — wie bei BTC 2024.
3. **Regel 3:** wer K2 nur für ETH/SOL wählt, **weil** sie zuletzt schwächer liefen, rückt nahe an ein Asset-Vorurteil — das gehört offen
   in den Vorbehalt.
4. **Unfertiges Ende:** am Stichtag warteten bei ETH 9 %, bei SOL 30 % des Eingezahlten (Median der Starts) auf den Rückkauf (Stufe 0,05 kam
   nicht; Rest nach 12 Monaten, Frist 06.02.2027) — die Zahlen der jüngeren Starts sind nicht abgeschlossen. Der Rückkauf ist Frage 10.
5. **Mehr Hinweise, zwei Regeln:** seit 2017 neun K2-Verkaufstage gegen fünf K1-Tage (sechs Stufen); zusätzliche Tage 30.01.2018,
   **15.05.2021** (K1: 16.05.) und dreimal 2024. 2021 gäbe es damit **vier** Mailtage — mehr als E-232 erlaubt (höchstens drei je Zyklus);
   eigene Mail-Anlässe für ETH/SOL sind eine **Erweiterung der Ausnahme E-232**. Die Mail trägt zwei Regeln (BTC „kippt stark“, ETH/SOL
   „lässt nach“); E-236 (eine Lage) bleibt gewahrt, weil beide aus dem BTC-q kommen. Mehr Verkäufe heißt mehr Ausführung beim Nutzer.

*Gemeinsam für V1 und V3:* **frühe Verkäufe in langen Anstiegen** — die Frühauslösung 06./11.01.2017 verkaufte ETH bei rund 10 $ (K1 drei
Stufen, K2 zwei), am 21.01.2021 verkauften beide SOL bei rund 3,3 $; beide Werte stiegen danach um ein Vielfaches. **Abhängig vom Rückkauf**
sind beide: mit Entnahme statt Rückkauf kostet auch K1 (dK1 BTC bis 0,66, ETH 0,91, SOL 0,87; so schon E-232).

*Vorteile von V1:*
1. **Eine Regel, ein Auslöser, eine Mail** für alle drei — wie E-232 entschieden, ohne Erweiterung der Ausnahme, höchstens drei Mails je Zyklus.
2. **Kein Aufteilen nach dem Blick:** dieselbe Regel, die für BTC gilt; keine Nähe zu Regel 3.
3. **Abgeschlossene Ereignisse:** die K1-Verkäufe 2021 sind 2022 zurückgekauft (am Stichtag 0 % wartend); kein unfertiges Ende.
4. **Selten:** bisher 2017 (Frühauslösung) und 2021.
*Nachteil V1:* im ETF-Markt bisher **stumm** — die Episode 2024–26 hätte V1 nicht angesprochen; und für ETH/SOL gemessen in keinem Start
besser als K2.

*Weitere Möglichkeiten aus der Nutzerfrage:*
- **V3+ — V3 mit ausdrücklichem Vorbehalt in der Mail:** *„der Vorteil 2024–26 kam aus der Schwäche von ETH/SOL gegen BTC, nicht aus dem
  Zeitpunkt; zweiter Blick, nicht stimmig“*; dazu eine eigene Grenze für die Zahl der ETH/SOL-Hinweise je Zyklus (beim Bau). *Wirkung:* wie V3,
  die Nachteile 1–3 stehen offen in jeder Mail.
- **V6 — V1 per Mail, dazu K2 für ETH/SOL nur als Hinweis auf der Statusseite** (kein Mail-Anlass). *Wirkung:* die Beobachtung aus 2024–26 bleibt
  sichtbar und wird vorwärts mitgeschrieben (E-200 B; braucht die q-Geschichte am NB, in E-232 offen), ohne neue Mail-Ausnahme; **Nachteil:**
  ein Verkaufshinweis ist eine Handlung — nur auf der Statusseite geht er leicht unter (Begründung von E-232).
- *Erwogen:* **K2 für alle drei** — eine Regel, keine Aufteilung; aber BTC 2021–2024 bei 0,93–0,98 und insgesamt 3 von 6.

*Meine Empfehlung nach dieser Gegenprüfung:* **V3+** (vorher V1) — V3 war in der ersten Fassung zu schwach dargestellt; V1 bleibt richtig,
wenn eine einzige, strenge Regel wichtiger ist als ein Hinweis, der im heutigen Markt auslöst.

*Gegenprüfung 08.12. (Nutzerfrage) eingearbeitet:* frühe Verkäufe treffen V1 ebenso (gemeinsam geführt); V1 ist nicht „unabhängig vom
Rückkauf“ (dK1); K2 ≥ K1 für ETH/SOL in jedem Start ergänzt; „2017 Frühauslösung“; Steuer aus der Nachteil-Liste genommen (Regel 2);
Rückkauf an den Messplan-Tagen statt Median; BTC „kostete 2–7 %“; „des Eingezahlten, Median der Starts“; 15.05.2021 und vier Mailtage 2021;
Starts nicht unabhängig; Regel 3 bei V3; V3+ und „K2 für alle drei“ ergänzt.

**Entschieden 08.12.2026:** **11 b = V3+** → **E-237** (Nutzer: *„ok V3 mit Vorbehalt - bin der Meinung der Rückkauf ist mir zu riskant wenn es darum geht zu früh zu verkaufen.“*). K1 für BTC, K2 für ETH und SOL aus derselben BTC-Lage, je ein Zehntel des eigenen Bestands; Mail mit offenem Vorbehalt (zweiter Blick, relative Schwäche statt Timing, früh verkauft — Rückkauf offen, Regel 3) + Statusseite; Ausnahme E-232 erweitert. Nutzerhinweis zum Rückkauf für Frage 10 vorgemerkt. Weiter: 11 c.

*Nachtrag 2 zu 11 b — Nutzerhinweis 08.12. nach E-237:* *„ich meine früh verkaufen und dann wieder einsteigen - das kann meines erachtens nur sinn machen, wenn der Markt eine offensichtliche schwächephase z.B. nur ein kurzer black swan, sonstiges Ereignis "voerher" kennt und dann wieder weiter unten einsteigt. Als problematisch sehe ich einen zu frühen verkauf und dann wiedereinstieg. Wie siehst du das ?“* (gegengeprüft; **entschieden R1 → E-238**)

*Meine Sicht (Fachmeinung, gestützt auf gemessene Fakten, keine neue Messung; nach Gegenprüfung neu gefasst):*
- **Ein Verkauf mit Wiedereinstieg sind zwei Zeitpunkt-Wetten** — Ausstieg und Einstieg müssen beide stimmen. Gemessen: auf Krypto ist der
  **Trend über ein Jahr stärker als die Rückkehr zum Mittel**; das Klima gewinnt nur an den seltenen **Wendepunkten** (Spot §8.11). K1/K2
  hingen an ein bis drei Episoden; die frühen Verkäufe (ETH 01/2017 bei rund 10 $, SOL 01/2021 bei rund 3 $) zeigen genau den Fall des Nutzers.
- **„Vorher kennen“ geht nicht:** Black Swans haben keine Vorlaufsignale (stehende Regel 29.09.: nicht messbar, nur Störfaktor). Auch der
  Marktzustand war im Hebel-Neubau nicht vorab erkennbar (Befund 2.599, Stunden-Horizont — auf Spot-Zyklen **übertragen**, nicht gemessen).
  Termine (Notenbank, Halving) kennt man vorher, ihre **Richtung** nicht.
- **Aber — und das widerspricht der Intuition zum Teil:** in den gemessenen Fällen hat **gerade der Wiedereinstieg** den zu frühen Verkauf
  **repariert**. Der Rückkauf brauchte kein Vorwissen: er wartete regelbasiert auf die nächste Zone (q ≤ 0,20 / 0,10 / 0,05). Mit Rückkauf war
  K1/K2 nie spürbar schlechter als Halten; mit **Entnahme** (Verkauf ohne Wiedereinstieg) wird der frühe Verkauf **festgeschrieben**: BTC K1
  Start 2015 0,99 mit Rückkauf gegen **0,66** mit Entnahme; ETH K2 Start 2017 1,86 Stück gegen 0,92. Mit Entnahme schlägt K1 bei BTC das Halten
  in **keinem** Start (bestenfalls 1,00) — der gemessene Vorteil bis +16 % kam **ganz** aus dem Rückkauf.
- **Die Annahme dahinter:** nach jeder Überhitzung kam bisher eine Zone (2017 → 2018, 2021 → 2022, 2024 → 2026). Kommt keine, wartet das Geld;
  nach 12 Monaten wird der Rest gekauft — dann womöglich teurer. Das ist das eigentliche Risiko des Wiedereinstiegs.
- **Folgerung (Lesart, nicht entschieden):** stört den Nutzer **der zu frühe Verkauf**, ist die passende Antwort **weniger und spätere
  Verkaufshinweise** (V1: nur bei starker Überhitzung — K2 verkauft früher und öfter); stört ihn **der Wiedereinstieg**, kostet die Entnahme genau
  dort, wo zu früh verkauft wurde. Fließt ein Erlös in den Topf „bereithalten/einsetzen“ (E-231, E-233–E-235), ist das ein **verdeckter Rückkauf**.

*Was daraus zu entscheiden ist (eine Frage):*
- **R1 (Empfehlung) — E-237 bleibt; Rückkauf oder Entnahme bleibt für Frage 10 gleichwertig offen** (wie in E-232 und E-237; der Rückkauf in der Zone nach E-69 ist eine der beiden Möglichkeiten), der Nutzerhinweis
  geht als Eingang hinein. *Wirkung:* nichts wird vorweggenommen; der Wiedereinstieg bleibt regelbasiert (Zone), kein Vorwissen nötig; die
  gemessene Reparatur früher Verkäufe bleibt möglich. *Nachteil:* K2 verkauft für ETH/SOL früher und öfter — genau das, was der Nutzer
  problematisch nennt; Vorbehalt (c) nennt die frühen Verkäufe, „öfter“ (neun statt fünf) gehört beim Bau in den Mailtext.
- **R2 — 11 b neu vorlegen mit der Klärung** (V1: K1 für alle drei, seltener und später; V2: ETH/SOL ohne Verkaufshinweis; V5). *Wirkung:* weniger
  frühe Verkäufe für ETH/SOL (bei V2 gar keine Hinweise); E-237 würde ersetzt; im ETF-Markt bisher stumm.
- **R3 — E-237 bleibt; für Frage 10 vormerken: Erlös als Entnahme, kein Rückkauf-Hinweis** (ändert E-69). *Wirkung:* keine Wiedereinstiegs-Wette;
  aber der frühe Verkauf wird festgeschrieben (BTC dK1 bis 0,66, ETH dK2 bis 0,92, SOL dK2 bis 0,97); K1 schlägt bei BTC das Halten dann nie;
  nimmt Frage 10 vorweg.

*Gegenprüfung 08.12. (Nachtrag 2) eingearbeitet:* erste Fassung las das Nutzerwort zu bequem („trifft den Rückkauf, nicht E-237“) und empfahl
Entnahme — die schreibt den frühen Verkauf aber fest; die erste Empfehlung (Entnahme) hätte Frage 10 und E-69 vorweggenommen; Nachteil „K1 schlägt Halten mit Entnahme nie“
ergänzt; verdeckter Rückkauf über den Topf; Befund 2.599 als Übertragung; „Geklärt“ in E-237 auf „teilweise geklärt (Lesart)“.

**Entschieden 08.12.2026:** **R1** (Nutzer: *„R1 E-237 bleibt“*) → **E-238**. E-237 bleibt; Rückkauf oder Entnahme bleibt für Frage 10 gleichwertig
offen, der Nutzerhinweis und die Sicht oben gehen dort als Eingang ein. Weiter mit **11 c** (Zusatzgeld je Asset).

### 27.17 N, Frage 11 c — gilt der Zusatzgeld-Hinweis auch für ETH und SOL, und wie verteilt? (Vorlage 08.12.2026, gegengeprüft; 11 c → E-239, Verteilung L1 → E-240, Schwelle Paket A → E-241)

*In Klartext:* Am Boden legt das System **zusätzliches Geld von außen** nahe (E-233) — „bereithalten“ beim Eintritt in die Zone,
„einsetzen“ an der Kapitulationsbestätigung (E-234), beides zum **BTC-Zeitpunkt** (E-236). Offen ist: **worauf** zeigt „einsetzen“ —
nur BTC, alle drei, und in welchem Verhältnis? Das System nennt weiter **keinen Betrag** und führt nichts aus.

*Was zu 11 c feststeht:*
- **„bereithalten“ ist asset-neutral** (*Lesart*): bereitgestellt wird Fiat auf der Börse (E-234: *„Fiat auf der Börse“*), noch kein Asset.
  11 c betrifft im Kern **„einsetzen“** — aber *wie viel* Fiat du bereitstellst, hängt mit 11 c zusammen (nur BTC = eher weniger); die Mail
  „bereithalten“ sollte deshalb sagen, für welche Assets „einsetzen“ später gilt. Ob K2-Erlöse aus ETH/SOL (E-237) als dasselbe Fiat bereitliegen,
  grenzt Frage 10 vom „Geld von außen“ ab.
- **Zeitpunkt gebunden:** gilt der Hinweis für ETH/SOL, dann zum BTC-Zeitpunkt (E-236 „Legt fest“) — in der **Wechselmail „Maximum“**, die
  alle drei Sparpläne umstellt und je Asset den eigenen Stand als Fakt zeigt (E-235, E-236). E-236 legt **nur den Zeitpunkt** fest; **ob** der
  Hinweis für ETH/SOL gilt, ist 11 c. **Wo die gesammelten Pause-Raten liegen** (je Asset oder gemeinsam) ist **offen** — Topf-Frage, Rest
  von Frage 10 (E-236 offen; E-231: *wo das Geld wartet, entscheidet der Nutzer*). 11 c entscheidet sie nicht.
- **Dein Aufbau heute** (E-148, 26.10.): *„bin noch nicht bei 70/20/10 verhältnis - aktuell einmal pro monat einen kleinen betrag pro
  asset, …“*. Das Zielverhältnis 70/20/10 (E-69) ist beschlossen; der **Bau** wurde durch E-148 ersetzt, *„monatlich gleicher Betrag“*
  durch E-227 geändert; der **Ausgleich über die Raten** ist **nicht gebaut** (E-148).
- **Was das System über dein Verhältnis wissen kann:** der **Bestand je Asset** (frei + gestakt) ist bekannt (E-237). Die Bitpanda-API
  liefert je Kauf das Merkmal **`is_savings`** (Sparplan-Kauf; `api/bitpanda.py`), heute nur im Handskript `extract_bitpanda_transaktionen.py`
  gelesen, im Betrieb nicht gespeichert — das **Verhältnis deiner Sparplan-Käufe** wäre damit als **Fakt ableitbar**. *Datenvorbehalt:*
  die alte Bitpanda-API endet am 31.01.2027 (E-207).
- **Gemessen, verwandt** (E-233, Spot §8.9/§8.11) — ⚠️ **mit der ETH-eigenen A-Zone**, nicht mit der BTC-Lage, die E-236 entschieden hat:
  ein Euro in der Zone gegen einen Euro an beliebigen Tagen (F2-H1, 180 T / 365 T) seit 2017 BTC +19 / +9 Pp (Rang 0,65 / 0,60, nicht
  gestützt), ETH −69 / −244 Pp (0,33 / 0,23) — das ETH-Minus kommt vor allem aus der **zu frühen ETH-Zone 2018** auf kurzer Vorgeschichte;
  **ab 2019 war ETH mit eigener Zone unauffällig** (+0 / −29 Pp, §8.9). Ab 2023 nur Auskunft (BTC +37 / +67, ETH +71 / +6 Pp). Fallendes
  Messer (weitere −20 % nach dem Zoneneintritt): BTC 2 von 4, ETH 8 von 11 (eigene Zone); gestützt nur: nach 365 T meist über dem Einstieg
  (BTC 3 von 4, ETH 6 von 9, F2-H2). **Mit BTC-Klima** (F3): ETH gegen DCA 4 von 8 Startjahren — **nicht stimmig, wie BTC** (§27.16).
  **SOL:** keine Klima-Messung.
- **Beschreibung nach dem Blick, keine Messung** (08.12., nur lesend; `Rechenkern_02_10/zusatzgeld_je_asset_11c.py` / `.txt`; Regel E-229
  unverändert aus dem Skript zu §27.14; Kurse bis 04.10. bzw. SOL 20.09.2026; eine zweite Instanz hat alle Werte unabhängig nachgerechnet:
  gleich). Je **Bestätigung** (neuer Hinweis nach mehr als 30 T ohne Regeltag), **ab dem Schlusskurs des Folgetags t+1** — der früheste
  handelbare Kurs (Spot §8.8: *„Jeder Kauf erfolgt zum Schlusskurs von t+1“*): weiteres Minimum in 365 T · Kursfaktor nach 365 T —

  | Bestätigung (t) | BTC | ETH | SOL |
  |---|---|---|---|
  | 13.01.2015 | +0 % · ×2,45 | — | — |
  | 18.08.2015 *(an keinem Boden)* | −7 % · ×2,52 | −66 % · ×8,67 *(ETH drei Wochen alt)* | — |
  | 13.03.2020 | −3 % · ×11,64 | −10 % · ×15,35 | — |
  | 13.06.2022 *(Gegenfall)* | −29 % · ×1,14 | −18 % · ×1,37 | **−67 %** · **×0,49** |
  | 08.11.2022 | +0 % · ×2,33 | +0 % · ×1,94 | −32 % · ×3,22 |
  | 05.06.2026 *(Gegenfall, vorläufig)* | −4 % · n. v. | +0 % · n. v. | +0 % · n. v. *(nur 106–120 T Daten)* |

  ⚠️ **Die Zahlen hängen an einem Tag:** ab dem Kurs **des Bestätigungstags t** (nicht handelbar, die Bestätigung kennt man erst nach dem
  Schluss) stehen 2015-01 BTC −22 % · ×1,93, 2022-11 BTC −15 % · ×1,93, ETH −18 % · ×1,42, **SOL −60 % · ×1,77** (FTX: SOL −42 % vom 08. auf
  den 09.11.2022). *Lesart (beschreibend):* **kein Asset liegt durchgehend vorn** — 2020 und 2022-06 ETH vor BTC; 2022-11 je nach Tag
  BTC oder SOL vorn. **SOL fiel 2022 nach der ersten BTC-Bestätigung um weitere 67 %**, nach der zweiten um 32 % — beide Minima am selben Tag
  (29.12.2022, 50 T nach dem BTC-Tief): **ein Bärenmarkt, ein Tief, n = 1**. ETH fiel danach um bis zu 18 %, ähnlich BTC. Kein Befund.

*Möglichkeiten — eine Entscheidung; was du merkst · Wirkung · Nachteil:*
- **Z1 (Empfehlung, aus Aufbau und Vorentscheidungen, nicht aus Messung) — alle drei, im Verhältnis deiner eigenen Sparpläne.** *Was du
  merkst:* die Wechselmail „Maximum“ sagt *„Zusatzgeld einsetzen — verteilt wie deine Sparpläne BTC/ETH/SOL“* und nennt das Verhältnis als
  **Fakt** (abgeleitet aus deinen Sparplan-Käufen, `is_savings`; solange nicht gebaut oder nach dem 31.01.2027 nicht lieferbar: nur der
  Wortlaut), darunter je Asset der Stand (E-236). *Wirkung:* folgt deiner tatsächlichen Aufteilung — heute je Asset ein kleiner Betrag, mit
  70/20/10 dann diese; **das System reiht kein Asset** (Regel 3), die Aufteilung kommt von dir; Regel 2 nicht berührt. *Nachteil:* der
  SOL-Anteil trägt das tiefere Nachfallen (2022, n = 1); ohne abgeleitetes Verhältnis kann der Prüfmaßstab (Frage 12, E-233 *„je Euro
  nachrechenbar“*) das Zusatzgeld nur über deinen **Eintrag je Asset** zuordnen; die Ableitung braucht Bau und hängt an der Bitpanda-API.
- **Z2 — alle drei nach deinem Bestand je Asset** (symmetrisch zu E-237, *„je ein Zehntel des eigenen Bestands“*). *Wirkung:* das System kennt
  die Zahl schon; erhält deine heutige Gewichtung. *Nachteil:* friert die Gewichtung ein, die du nach E-148 erst aufbaust; nach einem
  Bärenmarkt hat das stärker gefallene Asset den kleineren Anteil — es bekommt **weniger**.
- **Z3 — alle drei im Zielverhältnis 70/20/10 (E-69).** *Wirkung:* schiebt den Aufbau Richtung Ziel; klare Zahl. *Nachteil:* du bist laut
  E-148 noch nicht dort — die Mail nennt ein Verhältnis, das du heute nicht führst; nimmt vorweg, wann du 70/20/10 erreichen willst.
- **Z4 — Ausgleich auf 70/20/10:** zuerst in das Asset, das am weitesten unter seinem Zielanteil liegt. *Wirkung:* „nachfüllen“ ohne
  Asset-Urteil, wie der Ausgleich in E-69; *Lesart:* aus dem Zielverhältnis heraus träfe das nach einem Bärenmarkt meist das stärker
  gefallene (2022: ETH/SOL) — du startest aber nicht im Zielverhältnis. *Nachteil:* der Ausgleich ist **nicht gebaut** (E-148); nimmt die
  Ausgleichs- und Topf-Frage aus Frage 10 vorweg; bündelt das Geld womöglich dort, wo am stärksten nachgefallen wurde (SOL 2022-06: ×0,49).
- **Z5 — gleich verteilt, je ein Drittel.** *Wirkung:* einfach, ohne Verhältniszahl, kein Asset-Urteil. *Nachteil:* passt weder zu deinem
  Aufbau noch zu 70/20/10; gibt SOL denselben Anteil wie BTC.
- **Z6 — ein Hinweis ohne Aufteilung, mit Stand je Asset; die Aufteilung entscheidest du.** *Wirkung:* nichts vorgegeben. *Nachteil:* die
  Handlung bleibt halb offen („wohin?“) — schwächer gegen *„jede Mail eine Handlung“*; Zuordnung für Frage 12 nur über Eintrag.
- **Z7 — nur BTC.** *Wirkung:* einfach; meidet das SOL-Nachfallen 2022. *Nachteil:* 2020 und 2022-06 lag ETH vorn; nahe am
  **Asset-Vorurteil** (Regel 3), wenn ETH/SOL dauerhaft ausgeschlossen bleiben; die ETH-Messung gegen die Zone betrifft die ETH-eigene Zone,
  nicht die BTC-Lage.
- **Z8 — BTC und ETH, SOL nicht.** *Wirkung:* lässt das stärkste Nachfallen weg. *Nachteil:* SOL aus **einem** Tief (n = 1, FTX)
  ausgeschlossen — Regel 3; für SOL gibt es keine Klima-Messung, weder dafür noch dagegen.
- **Z0 — zurückstellen bis zu den Töpfen (Rest von Frage 10).** *Wirkung:* entscheidet zusammen mit „ein oder zwei Töpfe“. *Nachteil:* bis
  dahin sagt „einsetzen“ nicht, wohin; die Töpfe kommen laut dir *„viel später“*.

*Erwogen, nicht vorgelegt:* ein eigener Zeitpunkt je Asset (durch E-236 „Legt fest“ ausgeschlossen) · Gewichtung nach dem Fakt je Asset,
etwa dem Rückgang vom eigenen Hoch (ein Fakt als Auslöser — Regel 4; eine neue Regel nach dem Blick — E-63).

*Für alle:* **Vorbehalt aus E-233** im Hinweis, bei ETH/SOL ergänzt um den **Stand je Asset** und das Nachfallen (SOL 2022, n = 1); **kein
Betrag**, keine Ausführung; Heute-Stufe **Bewertung**. Gemessen wird in P2 nicht (E-216). Ob „einsetzen“ einmal je Episode oder je
Bestätigung kommt, und wo Pause-Raten und Zusatzgeld liegen (Töpfe), bleibt Frage 10. **Kein Code, Betrieb unverändert.**

*Gegenprüfung 08.12. (11 c) eingearbeitet:* ETH-Messung als ETH-eigene Zone gekennzeichnet, F3 ergänzt, ab 2019 unauffällig; Pause-Raten
je Plan als offene Topf-Frage statt feststehend; Tabelle ab t+1 (handelbar), Werte ab t als Abhängigkeit vom Tag; SOL n = 1 statt 2;
Z5-alt „weicht von E-236 ab“ gestrichen (E-236 legt nur den Zeitpunkt fest); „Verhältnis kennt nur der Nutzer“ berichtigt (`is_savings`,
Bestand; E-207); Optionen Bestand und Drittel ergänzt, „erwogen“; E-233-Zahlen vervollständigt; Folgen von „bereithalten asset-neutral“;
Status 70/20/10 und Z4 als Lesart; E-148-Zitat mit „…“.

**Entschieden 08.12.2026:** **Z1 abgewandelt** → **E-239** (Nutzer: *„ja wie Z1 - aber die Sparpläne aktuell sind 3 gleiche Beträge das soll so nicht sein - btc größte position aktuell eth und dann SOL, das Verhältnis soll grundsätzlich so bleiben. Einzig BTC soll zur kapitulation und tiefen bärenmarkt primär akkumuliert werden und dann eth, soll  - andere Altcoins nur selektiv, dies kann sich im laufe der nächsten Jahre (Bullenmarkt) ändern - stärker auf bestimmte altcoins wenn es der Markt zulässt.“*). „Zusatzgeld einsetzen“ zeigt **primär auf BTC, dann auf ETH**;
**nicht** nach den heutigen gleichen Sparplan-Beträgen; die Positionen BTC > ETH > SOL, *„das Verhältnis soll grundsätzlich so bleiben“*.
Kein Betrag; die Mail kennzeichnet die Gewichtung als **deine Vorgabe**. **Verteilung nachgefragt** (Nachtrag 2).

*Nachtrag 2 — wie wird das Zusatzgeld verteilt, und was gilt für SOL? (eine Frage; Vorlage 08.12., gegengeprüft; **entschieden L1 → E-240**)*
Mehrere Wörter sind mehrdeutig: *„… und dann eth, soll  - andere Altcoins nur selektiv“* — *„soll“* ist vermutlich **„SOL“**; *„das
Verhältnis“* — das der **Positionen heute**, deiner **künftigen Sparpläne**, **70/20/10** oder nur die **Rangfolge**; *„primär“* —
**Gewichtung**, **Reihenfolge** oder **Zeitpunkt** (BTC vor allem am Boden; so schon E-226: DCA *„primär in einem tiefen Bärenmarkt“*);
*„Einzig“* — Abgrenzung gegen die *„anderen Altcoins“* oder **Mehrgewicht** für BTC. Je Lesart: *was du merkst · Wirkung · Nachteil*.
- **L1 (Empfehlung, wenn „soll“ = SOL und „primär“/„Einzig“ als Zeitpunkt und Abgrenzung gegen Altcoins gelesen werden) — im Verhältnis
  deiner Positionen** (Wert je Asset in Euro zum Tageskurs, Bestand frei + gestakt; = Z2). *Was du merkst:* *„Zusatzgeld einsetzen — primär BTC, dann ETH, dann SOL, im Verhältnis deiner Positionen (deine Vorgabe)“*, die
  Anteile als Fakt aus dem Bestand, kein Betrag. *Wirkung:* BTC als größte Position bekommt am meisten — *„primär“*; das Verhältnis *„bleibt“*;
  das System kennt die Zahl schon (E-237). *Nachteil:* friert die heutige Gewichtung ein — liegt sie neben 70/20/10 (E-69), zieht das
  Zusatzgeld nicht Richtung Ziel; das stärker gefallene Asset bekommt nach einem Bärenmarkt anteilig weniger; SOL trägt anteilig das
  Nachfallen (2022 ab der ersten Bestätigung −67 %, n = 1).
- **L2 — BTC über seinem Anteil (Übergewicht am Boden), dann ETH, SOL zuletzt.** *Was du merkst:* *„… vor allem BTC, dann ETH, wenig SOL“*.
  *Wirkung:* *„primär“* stärker als in L1; der BTC-Anteil wächst nach jedem Boden — gestützt, wenn *„Einzig“* Mehrgewicht meint;
  *„grundsätzlich“* lässt diese Abweichung zu. *Nachteil:* das Verhältnis verschiebt sich zu BTC; *„über dem Anteil“* ist ohne Zahl unbestimmt (eine Zahl wäre eine neue Vorgabe von dir); die Beschreibung stützt den Vorrang nicht (2020, 2022-06
  ETH vor BTC).
- **L3 — „soll“ ist nicht SOL: nur BTC, dann ETH; SOL bekommt am Boden kein Zusatzgeld** (= Z8). *Was du merkst:* *„… zuerst BTC, dann
  ETH“*, SOL nur als Fakt. *Wirkung:* das Nachfallen 2022 wird nicht verstärkt. *Nachteil:* der SOL-Anteil sinkt nach jedem Boden — gegen
  *„das Verhältnis soll … so bleiben“*; die Erholung danach fehlt — mit Einschränkung: ×3,22 gilt ab dem Tag nach der **zweiten**
  Bestätigung 2022 (ab dem Bestätigungstag ×1,77; kommt „einsetzen“ nur einmal je Episode, Frage 10, läge der Zeitpunkt am 13.06.2022: ×0,49);
  Regel-3-nah, tragbar nur als **deine** Entscheidung.
- **L4 — SOL zählt zu den „anderen Altcoins, nur selektiv“:** BTC, dann ETH fest; SOL nach eigenem Ermessen. *Was du merkst:* *„… primär BTC,
  dann ETH; SOL nach deinem Ermessen“*, SOL mit Stand als Fakt. *Wirkung:* nichts für SOL festgelegt; passt zur Altcoin-Haltung. *Nachteil:* die
  Handlung für SOL bleibt offen; SOL ist aber Kern (E-68, immer zugelassen).
- **L5 — wie deine Sparpläne, nachdem du sie nach BTC > ETH > SOL eingestellt hast** (Z1 mit künftigen Beträgen; die wörtlichste Lesart von
  *„ja wie Z1 - aber … 3 gleiche Beträge … soll so nicht sein“*). *Was du merkst:* *„… verteilt wie deine Sparpläne“*, das Verhältnis aus deinen
  Sparplan-Käufen als Fakt. *Wirkung:* Zusatzgeld und Raten folgen derselben Aufteilung, die du selbst setzt. *Nachteil:* bis du die Sparpläne
  änderst, gilt das gleiche Drittel; die Ableitung braucht Bau (`is_savings`) und hängt an der alten Bitpanda-API (endet 31.01.2027, E-207).
- **L6 — im Zielverhältnis 70/20/10** (E-69; = Z3). *Was du merkst:* *„… 70/20/10“*. *Wirkung:* klare Zahl, BTC primär. *Nachteil:* laut E-148
  bist du noch nicht dort — die Mail nennt ein Verhältnis, das du heute nicht führst.
- **L0 — zurückstellen bis zu den Töpfen** (Frage 10). *Was du merkst:* „einsetzen“ ohne Verteilung. *Wirkung:* entscheidet mit den Töpfen.
  *Nachteil:* bis dahin sagt „einsetzen“ nicht, wie verteilt; die Töpfe kommen *„viel später“*.
*Erwogen, nicht vorgelegt:* Reihenfolge „erst BTC auffüllen, dann ETH“ — braucht ein Ziel zum Auffüllen und ist dann der Ausgleich (Z4).

*Gegenprüfung 08.12. (E-239) eingearbeitet:* erste Fassung las *„soll“* nicht als SOL und empfahl „SOL kein Zusatzgeld“ aus einem gekürzten
Zitat — berichtigt; „Verhältnis“ nicht auf „Rangfolge“ verkürzt; L-Optionen im gleichen Format; Einschränkungen zu ×3,22; L4 und L0 ergänzt. *Nachprüfung:* L5 (künftige Sparpläne), L6 (70/20/10),
„primär“ als Zeitpunkt (E-226), „Einzig“ als mehrdeutig, L2 gestärkt, L1 Wert in Euro.

**Entschieden 08.12.2026 (Nachtrag 2):** **L1 als Grundlage** → **E-240** (Nutzer: *„ja - L1 wie positionen - ich hätte gerne eine eigene dynamische Schwelle da meiner meinung nach nicht alle drei gleichzeitig bzw. unterschiedlich gekauft werden z.B. verhältnis nur der Kern - btc ca 70 -50%, eth 20-30, SOL 10 -20% - die restlichen Altcoin Positionen können z.B. sein Kern (btc,eth,sol) 35% und weitere Altcoins für den Kryptobereich. Das ist ca. der aktuelle Stand - btc als 70% Anteil für ganz krypto werde ich nicht schaffen hier müsste massiv mehr kapital in btc gehen und das wird sich im aktuellen Bullenmarkt u.U nihct finanziell ausgehen bzw. ist die Zeit für die Akkumulation zu gering.“*). Verhältnis = **Positionen** (Wert in Euro),
SOL dabei, nur im Kern; Bänder BTC 50–70 / ETH 20–30 / SOL 10–20 % und Kern ca. 35 % des Kryptobereichs als **Beispiel**; wie die
„eigene dynamische Schwelle“ L1 abwandelt, ist offen (Nachtrag 3).

*Nachtrag 3 — die „eigene dynamische Schwelle“: Vorfrage, was soll sie steuern? (eine Frage; Vorlage 08.12., gegengeprüft, nichts entschieden)*

*In Klartext:* Du möchtest — so lese ich es — am Boden nicht immer alle drei im festen Verhältnis kaufen. Vor der Form steht eine Vorfrage: soll die Schwelle
die **Menge** steuern (wer wie viel bekommt), den **Zeitpunkt** je Asset (wann) oder beides? Entschieden wird jetzt **nur die Vorfrage**;
die Formen je Antwort stehen darunter zur Orientierung. Das System nennt weiter **keinen Betrag**.

*Wie die Wörter gelesen werden können:* *„eigene“* — eine eigene Schwelle nur für das Zusatzgeld, eine **je Asset** oder eine **von dir
gesetzte** · *„dynamisch“* — (a) folgt den heutigen Anteilen gegen dein Band, (b) wandert mit der Marktphase, (c) folgt dem eigenen Stand je
Asset, etwa dem Rückgang vom Hoch · *„nicht alle drei gleichzeitig bzw. unterschiedlich gekauft“* — beschreibend (die Tiefs kamen zu
verschiedenen Zeiten) oder als Vorgabe; *„gleichzeitig“* zielt auf den **Zeitpunkt**, *„unterschiedlich“* auf die **Menge** · die BTC-Spanne
ist fallend geschrieben (*„70 -50“*) — vielleicht eine Richtung, vielleicht nur Tippen.

*Was feststeht:*
- **Deine Bänder** (Beispiel): BTC 50–70, ETH 20–30, SOL 10–20 % des Kerns. Liegen ETH und SOL im Band, liegt BTC von selbst in 50–70
  (umgekehrt nicht). **70/20/10 ist die BTC-schwerste Ecke**, 50/30/20 die BTC-leichteste.
- **Die Anteile kennt das System** aus dem Bestand (Wert in Euro, E-237, L1). Eine Mengenregel über die Bänder ist eine **Rechnung**, keine
  Bewertung — sie braucht keine Messung, aber Bau. *Abgrenzung zu Regel 4 (Lesart):* ein Anteil gegen **deine eigene Aufteilung** ist
  Aufbau des Portfolios; ein Rückgang vom Hoch wäre verdeckt eine Aussage über das Potential (darum in §27.17 nicht vorgelegt). Formen, die
  das stärker Gefallene auffüllen, wirken im Ergebnis aber ähnlich — bei der Form als Nachteil genannt.
- **Ohne Betrag** (E-233) sagt jede Mengenform nur die **Richtung**, nicht wie weit: ob eine Lücke geschlossen oder überschritten wird, hängt
  am Betrag. *Möglich:* du trägst den Betrag ein, die Statusseite rechnet die Aufteilung.
- **Zeitpunkt heute:** die BTC-Lage für alle drei (E-236 „Legt fest“). Die Tiefs lagen 2018 und 2020 am selben Tag, **2022 ETH 144 T früher,
  SOL 50 T später** (E-236); ab den BTC-Bestätigungen 2022 fielen (ab t+1, Tabelle oben) BTC bis −29 %, ETH bis −18 %, **SOL −67 % / −32 %**
  (n = 1). „Nicht gleichzeitig“ ist also in **einem** Bärenmarkt beschrieben, nicht gemessen.
- **Gemessen:** ETH mit **eigener** Zone (F2-H1) seit 2017 −69 / −244 Pp, ab 2019 unauffällig; ETH mit **BTC-Klima** (F3) gegen DCA 4 von
  8 Startjahren, nicht stimmig — diese Messung trennt BTC-Lage und eigene Lage für ETH nicht (eigenes q 0,94–1,04, E-236); **SOL
  ungemessen**. Ein eigener Zeitpunkt je Asset wäre eine **Bewertung** — nach der Stehregel *„eine Schwelle ist Messung“* zu messen; in P2
  wird nicht gemessen (E-216), vorwärts erst nach dem Bau (E-200 B). **Ohne Messung entscheidbar sind die Menge und beim Zeitpunkt nur T3 (dein Ermessen); T1 unterstellt, dass ETH/SOL später
  tiefer liegen, T2 ist eine eigene Lage — beide wären zu messen.**
- **Deine Kapital- und Zeitgrenze** (E-240): jede Form, die das Zusatzgeld stark zu BTC zieht, läuft gegen sie.

*Vorfrage — Möglichkeiten; was du merkst · Wirkung · Nachteil:*
- **V1 (Empfehlung: ohne Messung entscheidbar, E-236 bleibt) — die Menge; der Zeitpunkt bleibt der BTC-Zeitpunkt (E-236).** *Was du
  merkst:* weiter **ein** „einsetzen“-Hinweis in der Wechselmail „Maximum“; er nennt, wie das Zusatzgeld verteilt wird (Richtung, kein Betrag).
  *Wirkung:* ohne Messung entscheidbar — es ist deine Aufteilung; E-236 bleibt; danach eine Frage zur Form (M1–M3). Den Zeitpunkt je Asset
  merke ich als Eingang für die Messung nach P2 vor. *Nachteil:* dein erstes Wort *„gleichzeitig“* zielt auf den Zeitpunkt — V1 stellt genau das
  zurück; ob dann wirklich nicht immer alle drei kaufen, hängt an der Form (bei M1 meist doch).
- **V2 — der Zeitpunkt; die Menge nach L1.** *Was du merkst:* je nach Form „einsetzen“ für ETH/SOL an einem anderen Tag als für BTC.
  *Wirkung:* trifft *„nicht gleichzeitig“*. *Nachteil:* T2 ist eine Bewertung ohne Messung (vor dem Betrieb zu messen), T1 stützt sich auf
  eine Beschreibung mit n = 1; danach eine Frage zur Form (T1–T3). Mit T3 wäre V2 heute ohne Messung entscheidbar.
- **V3 — beides.** *Wirkung:* deckt beide Wörter. *Nachteil:* zwei Folgefragen; die Zeitseite wie V2 (mit T3 ohne Messung).
- **V4 — keine Regel, Band und Stand nur als Fakt in der Mail.** *Was du merkst:* die Mail zeigt je Asset den Anteil gegen dein Band,
  verteilt nach L1; du entscheidest. *Wirkung:* außer dem Fakt nichts zu bauen. *Nachteil:* keine dynamische Schwelle — dein Wunsch
  bliebe offen.
- **V0 — zurückstellen bis zu den Töpfen und Zellen** (Frage 10). *Was du merkst:* „einsetzen“ nach L1 im festen Verhältnis. *Wirkung:*
  entscheidet mit den Töpfen. *Nachteil:* die kommen laut dir *„viel später“*.

*Zur Orientierung — die Formen je Antwort (jetzt nicht zu entscheiden; je Form: was sich gegen L1 ändert):*
- **M1 — L1 innerhalb der Bänder:** nach Positionen; ein Asset **an oder über** seiner Obergrenze bekommt nichts, eines **unter** seiner
  Untergrenze zuerst. *Gegen L1:* nur am Rand anders — die treueste Form. *Nachteil:* liegen alle im Band, werden **alle drei im festen
  Verhältnis** gekauft — falls du das vermeiden willst; nach einem Absturz rutscht das stärker gefallene Asset unter die Untergrenze und
  bekommt zuerst (2022: SOL) — gegen *„primär BTC“*, im Ergebnis eine Gewichtung nach dem Rückgang. Fallen ETH/SOL stärker, kann BTC die
  Obergrenze 70 % erreichen — dann bekommt **BTC nichts**. *Unterfall:* nur die BTC-Grenzen beachten.
- **M2 — am Boden auf 70/20/10 ausgleichen:** Geld an die Assets unter 70/20/10, anteilig zur Lücke. *Gegen L1:* **ersetzt** die
  Verteilung nach Positionen — entspricht **Z4 und L6** (nicht gewählt, E-239/E-240); wählst du es, änderst du E-240. *Rechenbeispiel
  (erfundene Zahlen):* Kern 60/25/15 → nur BTC liegt unter seinem Bodenziel → **alles an BTC**. *Nachteil:* solange ETH/SOL über 20/10 %
  liegen, bekommt nur BTC etwas — **SOL kann über mehrere Böden leer ausgehen**, gegen *„SOL gehört dazu“*; zieht BTC hoch — gegen deine
  Kapital- und Zeitgrenze; fallen ETH/SOL stärker, gehen die Lücken an sie; nimmt dein *„z.B.“* als feste Zahl.
- **M3 — BTC zuerst bis 70 % des Kerns, danach nach L1.** *Gegen L1:* BTC-Vorrang bis zur Obergrenze. *Nachteil:* wie M2 meist nur BTC und
  gegen die Kapitalgrenze; ETH/SOL erst ab BTC 70 %.
- **T1 — ETH/SOL an späteren BTC-Bestätigungen derselben Episode:** erste Bestätigung BTC, weitere ETH/SOL (Menge nach L1 oder M1–M3).
  *Wirkung:* bleibt beim BTC-Zeitpunkt (E-236 bleibt), keine neue Lage. *Nachteil:* Episoden mit nur einer Bestätigung (2020) lassen
  ETH/SOL leer ausgehen; hängt an Frage 10 (*„einmal je Episode oder je Bestätigung“*); stützt sich nur auf 2022 (SOL −67 % nach der ersten,
  −32 % nach der zweiten; n = 1) — ohne Messung nur deine Vorgabe.
- **T2 — eigene Bestätigung je Asset:** „einsetzen“ für ETH/SOL am **eigenen** Sturz ≤ −3σ, solange BTC in der Zone ist (wie G3, in E-236
  nicht gewählt). *Nachteil:* hebt E-236 „Legt fest“ für das Zusatzgeld auf; Bewertung ohne Messung (ETH gemischt, SOL ungemessen); bis zu
  drei „einsetzen“-Mails (Erweiterung der Ausnahme von E-223).
- **T3 — BTC am BTC-Zeitpunkt, ETH/SOL nach deinem Ermessen** mit dem Stand je Asset als Fakt. *Nachteil:* die Handlung für ETH/SOL bleibt
  halb offen.

*Erwogen, nicht vorgelegt:* Gewichtung nach dem Rückgang vom Hoch (ein Fakt als Auslöser — Regel 4, wie §27.17) · Staffelung nach festem
Abstand, etwa ETH vier Wochen nach BTC (der Takt als Signalgeber — Regel 1) · eine Aufteilung, die mit der Marktphase wandert (eine
Bewertung; der Marktzustand ist nicht vorab erkennbar; Eingang Sparplan und Spot Alt, zu messen).

*Für alle:* **kein Betrag**; Vorbehalt aus E-233; *„deine Vorgabe“*; deine Zahlen bleiben **Beispiel**, bis du sie bei der Form bestätigst.
Ob 70/20/10 Ziel bleibt, Sparplan-Höhen und Ausgleich über die Raten gegen die Bänder, K1/K2 gegen die Bänder (Frage 10) sind **nicht** Teil
dieser Frage. Gemessen wird in P2 nicht (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfung 08.12. (Nachtrag 3) eingearbeitet:* meine erste Fassung empfahl den Ausgleich auf 70/20/10 (heute M2) — das las L1 um, holte
Z4/L6 zurück, führte im eigenen Beispiel zu „nur BTC“ und lief gegen die Kapitalgrenze; verworfen. Statt einer gemischten Frage (Menge und
Zeitpunkt kombinierbar) jetzt **eine Vorfrage**; Lesarten von „eigene“ und „dynamisch“; T1 (spätere BTC-Bestätigungen) und T3 neu;
die Reihenfolge-Form rechnerisch neu gefasst (M3); Grenze „ohne Betrag nur Richtung“; Abgrenzung Regel 4; Messquellen F2-H1 und F3 getrennt;
Rechenbeispiel als erfunden gekennzeichnet; „erwogen“ ergänzt. *Nachprüfung:* nicht „nur die Menge ist entscheidbar“ — T3 ist
es auch; Vorgabe-Lesart nicht als Tatsache; V1-Nachteil „gleichzeitig“ ehrlich; M1: BTC an der Obergrenze bekommt nichts, Unterfall.

*Nachtrag 4 — V1 gegen V2, und gibt es eine bessere Variante? (Nutzerfrage 08.12.; Vorlage, gegengeprüft, nichts entschieden)*
Nutzer 08.12.: *„ja hätte vorerst auch die menge gesagt , V2 ist aber ebenfalls eine gute lösung da diese etwas flexibler auf meine
Ansprüche zu sein scheint. Kannst du beide gegenüberstellen bzw. können wir eine BESSERE Variante berechnen oder bestimmen?“*

*Lässt sich „besser“ berechnen? — heute nicht (aus dem Messstandard, keine Meinung):*
- Die Grundlage wären die **Kapitulationsbestätigungen** von BTC: seit 2015 sechs (2026 vorläufig), je zwei in **einer** Episode 2015
  (01 und 08, die zweite an keinem Boden) und 2022; **2018 keine**; ETH ab 2015-08, SOL nur 2022 (n = 1).
- **Unabhängig vom Horizont** sind das sechs Ereignisse in rund vier Episoden — weit unter jeder Befundgrenze. **Dazu der Messstandard**
  (`messnorm`): unter 20 Blöcken **KEIN BEFUND** — *„bei 5 Blöcken 19,5 % Fehlalarme statt 5 %“*; der Block ist `max(15, 3 × Horizont)`
  (und je Messung nachzuprüfen, `pruefe_block`), beim Horizont 365 T also rund drei Jahre — seit 2015 rund **vier** Blöcke.
- Wer nach dem Blick auf diese wenigen Böden die Variante nimmt, die dort am besten aussah, **misst nichts, er passt an** (E-63; kleine
  Läufe täuschen). In P2 wird ohnehin nicht gemessen (E-216).
- **Bestimmen** lässt sich dagegen, welche Variante **zu deinen Worten und zum Aufbau** am besten passt — und welche **später messbar** wäre.
  *Lesart, Eingang P3:* eine Zeitregel wie T2 (eigener Sturz eines Assets, solange BTC in der Zone) ließe sich im **Querschnitt vieler
  Altcoins** messen statt nur an ETH/SOL (Zeile Spot Alt, verwandt E-70) — mehr Fälle, aber die Zeitblöcke bleiben wenige; ob das reicht,
  wäre vorab zu prüfen — vor allem, wie viele **unabhängige** Episoden es je Altcoin gibt (die Böden bleiben dieselben vier, gemeinsame
  Böden sind nicht unabhängig).

*Gegenüberstellung (beschreibend, aus E-236, E-240, §27.17):*

| | **V1 — Menge** (Zeitpunkt = BTC-Bestätigung) | **V2 — Zeitpunkt** (Menge nach L1) |
|---|---|---|
| Was du merkst | **eine** „einsetzen“-Mail an der BTC-Bestätigung; sie nennt die Verteilung (Richtung, kein Betrag) | BTC an der Bestätigung; ETH/SOL an einem anderen Tag — **T1** spätere BTC-Bestätigung, **T2** eigener Sturz, **T3** dein Ermessen |
| deine Worte | *„unterschiedlich“* ✔ · *„gleichzeitig“* ✖ | *„gleichzeitig“* ✔ · *„unterschiedlich“* nur über L1 |
| Messung nötig | nein — Rechnung aus dem Bestand | T3 nein · T1 und T2 ja |
| E-236 (BTC-Zeitpunkt) | bleibt | T1, T3 bleiben · T2 hebt auf |
| Spielraum für dich | gering — die Regel rechnet, du führst aus | T3 groß (du wählst den Tag) · T1/T2 fest |
| *„Jede Mail eine Handlung“* | vollständig | T1/T2 vollständig · T3 für ETH/SOL halb offen |
| Prüfmaßstab (Frage 12) | je Euro über die Regel zuordenbar | T1/T2 ebenso · T3 nur über deinen Eintrag |
| Mails je Episode | eine | T1 bis zu zwei (2022) · T2 bis zu drei · T3 eine + Statusseite |
| Kapitalgrenze (E-240) | M1 neutral · M2/M3 ziehen zu BTC | wie L1 |
| 2022 (SOL −67 % nach der 1. Bestätigung, ab t+1) | M1 kauft SOL mit, unter der Untergrenze sogar zuerst | T1/T3 können warten (T1: 2. Bestätigung SOL noch −32 %) |
| 2020 (eine Bestätigung; ETH danach −10 %, nach 365 T ×15,35) | kauft BTC und ETH sofort (SOL gab es noch nicht) | T1: ETH geht **leer** aus · T3: Warten hätte wenig gebracht und viel riskiert |
| 2015 (zwei Bestätigungen) | kauft an der ersten (ETH gab es noch nicht) | T1: ETH-Tag 18.08.2015 — ETH drei Wochen alt, danach −66 % |
| 2018 (keine Bestätigung) | kein „einsetzen“ | kein „einsetzen“ |

*Zur Spalte V1:* gerechnet mit „einsetzen“ **einmal je Episode**; ob es **je Bestätigung** kommt, ist offen (Frage 10) — dann hätte V1
auch am 18.08.2015 eingesetzt (BTC und ETH, ETH danach −66 %) und 2022 zweimal. Dass 01/2015 und 08/2015 (sieben Monate auseinander, die
zweite an keinem Boden) **eine** Episode sind, ist eine Lesart.

*Warum V2 flexibler wirkt:* nur in der Form **T3** — dort entscheidest du den Tag für ETH/SOL. T1 und T2 sind ebenso feste Regeln wie V1;
sie wären außerdem zu messen. **Der Preis der Flexibilität:** für den ETH/SOL-Tag gibt das System dann **kein Signal** — es erinnert nur.

*Die Pakete, die sich bestimmen lassen (je Paket: was du merkst · Wirkung · Nachteil; M1–M3 und T1–T3 sind die Formen aus Nachtrag 3 —
nicht das M1-Kriterium aus CLAUDE.md, nicht L1-c aus E-148):*
- **Paket A = V1 + M1 — Menge nach deinen Bändern, alles am BTC-Tag (Empfehlung „vorerst“, wie dein erstes Wort).** *Was du merkst:* eine Mail
  an der BTC-Bestätigung: *„Zusatzgeld einsetzen — verteilt nach deinen Bändern“*, je Asset mit dem Stand als Fakt, kein Betrag. *Wirkung:*
  heute **vollständig** entscheidbar; jede Mail eine vollständige Handlung; ein Signal für alle drei; Prüfmaßstab je Euro über die Regel;
  E-236 bleibt; *„unterschiedlich“* gedeckt. *Nachteil:* *„gleichzeitig“* ungedeckt — 2022 hätte SOL an der ersten Bestätigung mitgekauft
  (danach −67 %); M1-Nachteile (SOL unter der Untergrenze zuerst, BTC an der Obergrenze nichts). *Ausgang:* die Zeitfrage geht als
  **Eingang in die Messung** (T2 im Querschnitt, P3); findet die Vorprüfung genug unabhängige Episoden und trägt sie, kommt sie als Regel dazu.
- **Paket B = V3a — Menge nach Band, ETH/SOL-Teil zum Tag deiner Wahl (Übergang).** *Was du merkst:* an der BTC-Bestätigung *„BTC-Teil jetzt
  einsetzen; ETH- und SOL-Teil bereit — du wählst den Tag“*, Stand je Asset als Fakt; die Statusseite zeigt den offenen Teil, weitere
  BTC-Bestätigungen derselben Episode nennen ihn neutral erneut (*„dein ETH/SOL-Teil liegt noch bereit“* — kein Zeitpunkt-Urteil).
  *Wirkung:* beide Wörter gedeckt; flexibel; keine neue Bewertung des Systems; E-236 bleibt. *Nachteil:* (a) für den ETH/SOL-Tag **kein
  Signal** — gegen *„Signale bleiben Ziel“*, tragbar nur als **ausdrücklicher Übergang** bis zur Messung (wie der Ausgang von A); (b) ob Warten
  besser ist, belegt niemand (2020 nein, 2022 SOL ja; n klein); (c) die Erinnerung an einer weiteren Bestätigung wirkt wie ein weicher T1 —
  der ist ungemessen; (d) Handlung für ETH/SOL halb offen; (e) der Teil kann **liegen bleiben** (Wartekosten, Verwahrrisiko wie 10 b) — ein
  **zweiter Bereit-Zustand** neben „bereithalten“, vergrößert die Topf-Frage; braucht das Ende von „bereit“ (Frage 10); (f) offen, ob der
  ETH/SOL-Teil am Bestätigungstag **festgeschrieben** oder am Einsatztag **neu gerechnet** wird (dann wäre SOL 2022 tiefer unter der
  Untergrenze); (g) Prüfmaßstab für ETH/SOL nur über deinen Eintrag; M1-Nachteile bleiben.
- **Paket C = V3c — wie B, aber ein fester Teil von ETH/SOL schon am BTC-Tag** (den Bruchteil, etwa die Hälfte, setzt du). *Was du merkst:* *„BTC-Teil
  und die Hälfte des ETH/SOL-Teils jetzt; die andere Hälfte bereit — du wählst den Tag“*. *Wirkung:* mildert beide beschriebenen
  Fehlerfälle — 2020 (Warten hätte verpasst) und 2022 (zu früh gekauft); ein Signal für alle drei bleibt, nur der Rest ist Ermessen; keine
  Bewertung, kein Takt. *Nachteil:* der Bruchteil ist eine **Setzung** ohne Begründung aus Daten; die Nachteile von B gelten für die
  bereit gehaltene Hälfte; mehr Bau.
- *Erwogen:* **V1 + M2/M3** (ziehen zu BTC, gegen die Kapitalgrenze; M2 = Z4/L6) · **V3b = M1 + T1** (fest an der nächsten Bestätigung —
  2020 leer, nur aus 2022 abgeleitet, zu messen) · **T2** (eigener Sturz je Asset — zu messen, hebt E-236 auf).

*Möglichkeiten — eine Entscheidung (ersetzt die Vorfrage aus Nachtrag 3):* **A (Empfehlung)** · **B** · **C** · **andere Form** (T1/T2, M2/M3 —
zu messen bzw. zieht zu BTC; dann eine Folgefrage) · **V4** nur Fakt · **V0** zurückstellen.
*Warum A:* heute ohne Messung **vollständig** entscheidbar, ein Signal für alle drei, *„vorerst die Menge“* ist dein eigenes Wort; die
Zeitfrage geht nicht verloren, sondern in die Messung. *Wenn dir der Spielraum wichtiger ist als ein vollständiges Signal:* **C** vor B —
es behält für alle drei ein Signal und lässt nur den Rest offen.

*Für alle:* **kein Betrag**; Vorbehalt aus E-233; *„deine Vorgabe“*; deine Bänder bleiben Beispiel, bis du sie bestätigst. Gemessen wird in
P2 nicht (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfung 08.12. (Nachtrag 4) eingearbeitet:* meine erste Fassung empfahl V3a und führte nur sie als Paket aus — für den ETH/SOL-Tag
gibt sie **kein Signal**; jetzt als Übergang (Paket B), daneben gleich ausgeführt Paket A (V1 + M1) und neu Paket C (halb jetzt, halb bereit);
Empfehlung A; Pakete A/B/C statt P1–P3 (Verwechslung mit den Phasen). Begründung „nicht berechenbar“ zuerst aus der Zahl der Ereignisse, dann aus der Blockzahl; 2015 zwei Bestätigungen, 2018
keine, 2020 SOL ohne Daten; T1/T2 „ebenso fest wie V1“; Erinnerung neutral; Festschreiben oder Neurechnen offen; zweiter Bereit-Zustand.
*Nachprüfung:* Spalte V1 „einmal je Episode“ gekennzeichnet, 2015 als eine Episode = Lesart; Kürzel M1/L1 abgegrenzt; Ausgang von A an
die Vorprüfung gebunden; Sammeloption „andere Form“ mit Folgefrage.

**Entschieden 08.12.2026 (Nachtrag 4):** **Paket A** → **E-241** (Nutzer: *„Paket A“*). „Zusatzgeld einsetzen“ für alle drei an der
BTC-Bestätigung (E-236 bleibt), verteilt nach Positionen innerhalb der Bänder (M1); Bandzahlen aus E-240 als Arbeitswerte; die Zeitfrage
geht als Eingang in die Messung (P3, Querschnitt der Altcoins).

### 27.18 N, Frage 12 — womit beginnt der Messplan für die seltenen Hinweise der Zeile Spot Kern, und welcher Beleg darf dort „Signal“ heißen? (Vorlage 09.12.2026, zweimal gegengeprüft; entschieden: C → E-242)

*In Klartext:* Die Zeile Spot Kern hat jetzt Hinweise, die **selten** kommen. Für sie liefert unser Messstandard auf absehbare Zeit **kein**
Urteil — es gibt zu wenige Fälle. Frage 12: **Womit beginnt der Messplan für diese Hinweise, und welcher Beleg darf dort „Signal“ heißen — die
Messnorm auf der ganzen Regel, die Messnorm auf Teilen der Regel, oder ein eigener Ereignis-Maßstab?** *Nicht* gefragt ist die **Ziel-Stufe** der Zellen: sie wird beim Füllen der Zellen gesetzt; „Signal“ darf Ziel sein,
auch wenn heute nichts trägt (E-223, Nutzer 24.11.).

*Begriffe:* **Block** = ein zusammenhängender Zeitabschnitt; die Messnorm teilt die Daten in Blöcke, damit voneinander abhängige Tage nicht
als viele unabhängige Fälle zählen · **Befund** = ein Urteil der Messnorm („trägt“ / „trägt nicht“) · **Erwartungsband** = vorab
festgelegter Bereich, in dem die Ergebnisse im Betrieb liegen sollten · **Endvermögen** = was am Ende in Euro da ist · **Zustand
bewerten** = alle Tage zählen, an denen ein Hinweis „an“ war, nicht nur den einen Tag.

*Welche seltenen Hinweise es betrifft* (Heute-Stufe überall **Bewertung**, kein Auslöser):
- **Einstieg:** „Maximum“ an der Kapitulationsbestätigung samt gesammelter Pause-Raten (E-227, E-231) · Zusatzgeld „bereithalten“ beim
  Zoneneintritt, „einsetzen“ an der Bestätigung (E-233–E-235, E-241).
- **Meiden:** Sparplan aussetzen im Bullenmarkt und wieder aufnehmen (E-227/E-228).
- **Führung/Ausstieg:** Teilverkauf K1 (BTC) und K2 (ETH/SOL) (E-232, E-237) · ein **Rückkauf**, falls Frage 10 ihn führt.
- *Auslöser* sind **Regeln des Systems** (q-Stufen E-64/E-69, Sturz ≤ −3σ in der Zone E-229/E-230, K1/K2-Schwellen Spot §12) — gerade sie
  bräuchten einen Beleg. Nur die **Verteilung je Asset** ist deine Vorgabe (E-239, E-241).

*Was feststeht:*
- **Was verglichen wird — festgelegt bis auf Teile** (E-231, E-233): Pause-Raten gegen **DCA ohne Bedingung mit gleichem Kapital** ·
  Zusatzgeld **ein Euro am Boden gegen einen Euro an beliebigen Tagen** · Teilverkaufs-Erlös gegen **Halten**, je Euro nachrechenbar über
  deinen **Eintrag**. *Noch offen:* bei den Pause-Raten Zielgröße, Bewertung des am Stichtag wartenden Geldes und Regel für Reste (E-231,
  Messplan); beim Erlös, ob er eigens geführt wird und ob **Rückkauf oder Entnahme** gilt (Frage 10, E-238) — der Vergleich hängt daran
  (BTC K1 Start 2015: 0,99 mit Rückkauf, 0,66 mit Entnahme); für „aussetzen“ die **Wartekosten**; für „bereithalten“ die Fehlhinweise. Diese
  Teile kommen mit Frage 10 und dem Messplan. **Frage 12 betrifft den Maßstab, der darüber urteilt.**
- **Prüfmaßstab heute** (E-223): die **Messnorm** (`messnorm`); laufende Signale werden zusätzlich **beschreibend** verfolgt (E-170 F-A) —
  *Lesart:* das gilt ebenso für die Hinweise.
- **Warum die Messnorm hier nicht urteilt (Fakt):** unter 20 Blöcken **KEIN BEFUND** — *„bei 5 Blöcken 19,5 % Fehlalarme statt 5 %“*:
  weniger Blöcke heißt **mehr Fehlalarme**. Der Block ist `max(15, 3 × Horizont)` — bei 180 T 540 T, bei 365 T rund drei Jahre. Von 2015
  bis zum Datenende (04.10.2026) sind das **sieben bis acht bzw. drei bis vier** Blöcke; vorwärts kommt einer alle **eineinhalb bis drei
  Jahre** dazu — 20 Blöcke erst in rund **19 bzw. 48 Jahren**.
- **Wenige Ereignisse:** sechs Episoden der Bodenregel seit 2015 (2015-01, 2015-08, 2020-03, 2022-06, 2022-11, 2026-06), davon **drei an
  einem Boden** (2015-01, 2020-03, 2022-11), drei an keinem; **2018 keine** (§27.14, E-234). K1 (BTC): 01/2017 (früh ausgelöst) und 2021; K2
  (ETH/SOL): neun Verkaufstage seit 2017, auch 2018 und 2024–26 (E-237, E-238).
- **Die alten Zyklen sind verbraucht:** mindestens **acht** Blicke auf dieselben Böden (§27.14; E-63) — ein neuer Lauf dort ist
  Beschreibung, kein Beleg. **Verblinden** (E-200 A) hilft bei Böden kaum: ein Absturz um −50 bis −80 % ist auch ohne Namen und Datum
  erkennbar (*Lesart*; eine Kontaminationsprobe nach E-200 A würde es prüfen).
- **Prüfzeit** (E-200): ab **01.12.2026**; Daten danach nur für **einen** bestätigenden Test einer vorab festgelegten Regel. Der Absturz 2026
  **begann in der alten Zeit und reicht in die Prüfzeit** (deine Angabe: BTC ≈ 41.000 $ am 04.12., unter dem recherchierten Tief vom 21.11.);
  die Episode 2026-06 ist Beschreibung (Gegenfall, vorläufig). Ob in der Prüfzeit schon eine Bestätigung lag, ist **ungeprüft** (Daten bis
  04.10.) und durch deine Angabe **nicht blind**. **Ein unbelastetes Ereignis ganz in der Prüfzeit steht noch aus.**
- **Was die Literatur bei 4–8 Ereignissen rät** (Spot §8.2, Recherche): Ereignis **vorab** und mechanisch festlegen · den **Zustand**
  bewerten · **einen Zyklus auslassen** · gegen **DCA mit gleichem Kapital am Endvermögen** · Fehlalarmquote und Verzögerung ausweisen ·
  ETH und Altcoins sind **keine** unabhängigen Zyklen. Ehrliche Erwartung (Spot §8.3): *„Ein Nachweis im Sinne unseres Messstandards ist
  bei 4–8 Ereignissen nicht erreichbar, nur die Wirkungsrichtung.“*
- **Bewährung im Betrieb** (E-200 B, von dir entschieden): *„Die Umsetzung wartet nicht auf die Prüfzeit; sie hängt am Befund … Im Betrieb
  gilt eine Bewährung: vorab ein Erwartungsband aus der Messung …, ein Stoppkriterium …, monatliche Zwischenstände … und eine
  Zwischenbilanz Mitte 2027 … früh widerlegen ja, früh beweisen nein … bis dahin heißt eine Regel ‚im Betrieb bewährt bis …‘. Für Spot mit
  langen Horizonten kürzere Zwischengrößen (z. B. 20 T gegen gleich große Zufallsauswahl). Damit ist die Zwei-Jahres-Regel (Nutzer 18.10.)
  eingehalten.“* — Sie setzt einen **Befund** voraus; für die Hinweise der Zeile Spot Kern gibt es keinen.
- **Deine Vorgaben:** *„… somit kann ich nicht sagen das System wird ohne Signale auskommen“* (24.11.) · *„eine ‚Lösung‘ eines Problems in 2
  Jahren ist keine – das hatten wir schon, das ist keine Option für mich“* (18.10.). Gemessen an beiden: **nur die Messnorm** hieße für diese
  Hinweise ein Nachweis erst in Jahrzehnten.
- *Fachlich beantwortbar ist nur ein Teil:* **dass** die Messnorm hier nicht urteilt, ist Fakt. **Welchen** anderen Beleg man gelten lässt
  und wie er heißt, ist eine Grundsatzwahl.

*Möglichkeiten — eine Entscheidung: womit beginnt der Messplan, und was darf dort „Signal“ heißen?* (was du merkst · Wirkung · Nachteil;
B, C und D lassen sich später ergänzen)
- **A — Messnorm auf der ganzen Regel.** *Was du merkst:* nichts Neues; die Hinweise bleiben Bewertung mit Vorbehalt. *Wirkung:* kein neuer
  Begriff; die Ziel-Stufe bleibt, was das Füllen der Zellen setzt. *Nachteil:* ein Nachweis käme erst in Jahrzehnten — gemessen an deiner
  Vorgabe 18.10. **kein Weg**; die Hinweise bleiben auf absehbare Zeit ohne Signal (24.11.).
- **B — Messnorm auf Teilen der Regel (Bausteinen).** Die Regel wird in Teile zerlegt, die oft vorkommen — z. B. *„Sturz ≤ −3σ“* auf kurzen
  Horizonten. *Was du merkst:* trägt ein Teil, steht er als **belegter Teil** in der Mail (*„dieser Teil ist belegt“*); der Hinweis selbst
  bleibt Bewertung. *Wirkung:* die volle Strenge der Messnorm. *Nachteil:* (a) **20 Blöcke gibt es nur auf kurzen Horizonten ohne die
  Bedingung „in der Zone“** — bei H ≤ 20 T ist ein Block höchstens 60 T, seit 2015 rund 70 Blöcke; ein Teil **mit** Zonenbedingung fällt
  immer in dieselben sechs bis acht BTC-Zonenepisoden, und **mehr Altcoins am selben Tag ergeben keinen Block mehr** (Zeitblöcke; vgl.
  *„Nullwelt bei geballten Signalen“*) — ob ein Teil in der Zone je 20 Blöcke erreicht, ist vor der Messung zu zählen; (b) belegt wird damit
  vor allem ein **allgemeiner** Baustein, nicht der Bodenhinweis — andere Messgeometrie als im Betrieb (*„Messgeometrie ist nicht
  Betrieb“*); (c) Sturz ≤ −3σ und die q-Grenzen wurden **nach dem Blick** gesetzt (§27.14) — auf der BTC-Historie nur Beschreibung (E-63);
  zählen würde ein Test auf nicht angesehenen Daten (Altcoins, Prüfzeit); (d) **„belegter Teil“** ist eine neue Kennzeichnung, kein
  Auslöser (E-223: Signal = *„Auslöser mit gemessener Begründung“*). *Angelehnt* an E-200 B (dort *„kürzere Zwischengrößen“* für die
  Bewährung im Betrieb) und E-241 (Querschnitt — dort an die Bedingung *„findet die Vorprüfung genug unabhängige Episoden“* gebunden).
- **C (Empfehlung) — ein eigener Ereignis-Maßstab nach Spot §8.2, mit eigener Stufe „Signal (Ereignis)“.** Regel vorab festgelegt, Zustand
  bewertet, gegen DCA mit gleichem Kapital am Endvermögen, Fehlalarm und Verzögerung ausgewiesen — auf **unabhängigen** Daten: Ereignisse
  **in der Prüfzeit**, **ETH teilweise** (E-226/§27.13: *„unabhängig nur vorwärts … und teilweise ETH“*) und Bärenmärkte **anderer Märkte**
  (Aktienindizes, Edelmetalle; E-200 A nennt *„andere Assetklassen, Ereignisse, Prüfzeit“* als Weg für nicht verblindbare Ideen). *Was du
  merkst:* trägt es, heißt der Hinweis *„Signal (Ereignis-Maßstab)“*, getrennt vom Messnorm-Signal. *Wirkung:* der einzige Weg, der die
  **ganze** Regel prüft — also den Hinweis selbst; auf langen Reihen anderer Märkte (Jahrzehnte) könnte für übertragbare Teile (Drawdown in
  Streuungseinheiten, Sturz, 200-W-Schnitt) sogar die Messnorm erreichbar sein — *ungeprüft, Datenlage vorab*. *Nachteil:* ein **zweiter,
  weicherer** Signal-Begriff — bei 4–8 Ereignissen belegt er nur die Richtung (Spot §8.3); andere Märkte nur **normiert** übertragbar, ihre
  Epochen sind andere, die q-Zone braucht On-Chain-Daten, die es dort nicht gibt; Datenquellen-Inventar vorab (nur kostenfrei, robots.txt;
  Yahoo ist aus, E-204); unbelastete Prüfzeit-Ereignisse kommen selten.
- **D — Bewährung im Betrieb auch ohne vorherigen Befund** (E-200 B sinngemäß erweitert). Je Hinweis vorab ein Erwartungsband, monatliche
  Zwischenstände, Zwischenbilanz, Stopp; der Hinweis heißt *„im Betrieb bewährt bis …“*. *Was du merkst:* eine Bewährungszeile auf der
  Statusseite. *Wirkung:* nutzt laufende Ereignisse sofort; nach E-200 B vereinbar mit der Regel vom 18.10. *Nachteil:* E-200 B verlangt das
  Band **aus der Messung** — hier gäbe es nur die verbrauchten Zyklen, Band und Stopp wären **Setzungen**; bei seltenen Ereignissen kann sie
  höchstens **widerlegen**; was ein Stopp bei einem Hinweis bewirkt, der schon Bewertung ist, ist offen; „bewährt“ ist kein Befund.
- **0 — zurückstellen bis P3.** *Was du merkst:* jetzt nichts; die Zellen der Zeile Spot Kern bleiben ohne Prüfmaßstab. *Wirkung:* entscheidet
  mit dem Grundsatz. *Nachteil:* Frage 12 war Voraussetzung für das Füllen der Zellen.

*Meine Empfehlung:* **C** — aus dem Messstandard und deinen Vorgaben, nicht aus Messung: C ist der einzige Weg, der den **Hinweis selbst**
prüft und in absehbarer Zeit zu einem Signal führen kann (24.11.), ohne Wartefrist (18.10.); der Preis ist ein **weicherer, eigens
gekennzeichneter** Signal-Begriff, der bei wenigen Ereignissen nur die Richtung belegt. B behält die volle Strenge, belegt aber nach
Zählung der Blöcke vor allem **allgemeine Teile** ohne die Zonenbedingung — ein Signal für den Hinweis gibt B nicht. *Wenn dir ein
einziger, strenger Signal-Begriff wichtiger ist:* **B** (oder A). **D** passt als spätere Ergänzung, sobald es ein Band aus einer Messung gibt.
*Erwogen, nicht vorgelegt:* alte Krypto-Zyklen neu messen (verbraucht, E-63) · Verblinden (Böden erkennbar) · die Messnorm für seltene
Ereignisse lockern, etwa weniger als 20 Blöcke zulassen (mehr Fehlalarme, *„bei 5 Blöcken 19,5 %“*) · die Ziel-Stufe hier schon setzen
(gehört zum Füllen der Zellen, E-223, E-232, E-237).

*Für alle:* **laufend beschreibend verfolgt** (E-223, E-170 F-A) — je Hinweis und je Geldquelle mit dem festgelegten Vergleich, je Euro über
deinen Eintrag, auf der Statusseite; das ist Information, kein Beleg. **Kein Betrag**, keine Ausführung durch das System. Gemessen wird in
P2 nicht (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfung 09.12. eingearbeitet:* meine erste Fassung empfahl „nur Messnorm, Ziel-Stufe Bewertung“ — das verband zwei Entscheidungen,
nahm das Füllen der Zellen vorweg und hätte deine Vorgabe vom 24.11. für Spot Kern geändert, ohne es zu sagen; die Frage betrifft jetzt nur
den Maßstab. Die Begründung „wie am 08.09.“ war falsch (damals Stabilisierung der Messanlage, kein gesenkter Maßstab) — ersetzt durch die
Fehlalarmquote. E-200 B vollständig zitiert, die Regel vom 18.10. auf alle Wege angewendet. Berichtigt: 2026 liegt nicht in der Prüfzeit;
sechs Episoden, drei an keinem Boden; K1/K2-Tage; mindestens acht Blicke; Blockzahlen. Ergänzt: Meiden, „bereithalten“, Rückkauf; offene
Teile der Vergleiche; Auslöser sind Systemregeln; C mit Prüfzeit, ETH teilweise, E-200 A, normierter Übertragung; Begriffe erklärt.
*Nachprüfung 09.12.:* B — der Querschnitt vermehrt Fälle, nicht Zeitblöcke; 20 Blöcke nur auf kurzen Horizonten ohne Zonenbedingung;
Bausteine nach dem Blick gesetzt; „belegter Teil“ ist neu; E-200 B/E-241 nur „angelehnt“. Damit belegt B den Hinweis selbst nicht —
**Empfehlung von B auf C geändert**. Absturz 2026 reicht in die Prüfzeit (Nutzerangabe 04.12.), nicht blind. Titel und Frage auf eine Form.

**Entschieden 09.12.2026:** **C — eigener Ereignis-Maßstab** mit Stufe „Signal (Ereignis)“ → **E-242**. Heute ändert sich nichts (Hinweise
bleiben Bewertung mit Vorbehalt); gemessen wird in P3 auf unabhängigen Daten (Prüfzeit, ETH teilweise, andere Märkte normiert). Nächster
Schritt: das Füllen der Zellen. *Ehrliche Grenze (Gegenprüfung):* die **ganze** Regel ist nur auf Ereignissen der Prüfzeit
prüfbar (selten, Jahre); andere Märkte prüfen Bausteine, ETH hat für diese Hinweise keine eigenen Ereignisse; 2026 zählt nicht (nicht blind).
**Bestätigt 09.12.:** C bleibt samt Grenze; **Wartekosten** werden ausgewiesen, aber **nicht als Maßstab** in der Rechnung angesetzt (E-242, Nachtrag). Offen: **Frage 12 a** — ob der Vergleich der Pause-Raten gegen DCA am Endvermögen so bleibt (dort stecken die Wartekosten voll drin).

### 27.19 N, Frage 12 a — woran werden die gesammelten Pause-Raten gemessen? (Vorlage 09.12.2026, gegengeprüft; Runde 2: Zusammenführung, gegengeprüft; entschieden: W7 F → E-243)

*In Klartext:* Du hast am 09.12. gesagt, die Wartekosten sollen **berücksichtigt, aber nicht als Maßstab** in der Rechnung stehen
(E-242, Nachtrag). Für die **gesammelten Pause-Raten** gilt bisher der Vergleich *„bedingter Plan gegen DCA ohne Bedingung bei gleichem
eingezahltem Kapital“* (E-231, Nullpunkt E-227) — und **der enthält die Wartekosten voll**. Ob deine Vorgabe auch diesen Vergleich meint,
ist **meine Lesart, nicht deine Aussage**: du hast im selben Satz C bestätigt, und C nennt *„gegen DCA mit gleichem Kapital am
Endvermögen“*. Frage 12 a: **Wogegen werden die Pause-Raten gemessen — und wird der Einsatz am Boden getrennt von der Pause selbst
beurteilt?**

*Begriffe:* **Pause-Raten** = Raten, die im Bullenmarkt ausgesetzt, gesammelt und am Boden eingesetzt werden (E-231) — sie haben **zwei
Hälften**: die **Pause** (nicht kaufen, solange q hoch ist) und den **Einsatz** (kaufen am Boden) · **Wartekosten** = der **mittlere**
Kursanstieg, den nicht investiertes Geld verpasst (F2-H3; Ertragsgröße, keine Gebühr, E-234) — im Einzelfall kann der Kurs auch fallen ·
**Nullwelt** = dieselbe Regel mit **zufälligen** Zeitpunkten; zeigt, was ohne Können herauskäme · **Niveau** = schlägt der Plan die echte
Alternative (DCA)? · **Timing** = schlägt er den Zufall?

*Was feststeht:*
- **Rechnung:** Endvermögen = Einheiten × Endkurs. Ist alles Geld bis zum Stichtag eingesetzt und dazwischen nichts verkauft, vergleicht
  der DCA-Vergleich nur, wie viele Einheiten ein Euro am Boden gegenüber demselben Euro am **Ratentag** kauft (Einstiegskurs als Σ € ÷ Σ
  Einheiten). Darin stecken **Wartekosten und Timing ungetrennt**. *„Einstiegskurs je Euro gegen den Ratentag“* ist darum dasselbe wie
  der DCA-Vergleich, keine eigene Möglichkeit.
- **Bei der Pause sind Warten und Timing nicht trennbar:** gerade bei hohem q zu warten war in den stärksten Jahren der Fehler — *„Das
  Klima war in den stärksten Anstiegsjahren am teuersten (2017, 2021, 2024)“*, *„Der Trend über ein Jahr ist bei Krypto stärker als die
  Rückkehr zum Mittel“* (Spot §8.11). Trennbar ist nur der **Einsatz**.
- **Projektgrundsatz:** *„Der Nullpunkt von E[R] ist die Drift“* — Drift heißt dort **Halten**; für die Pause-Raten ist das **DCA**. Und:
  *„wer den Maßstab wechselt, wechselt die Frage“* — Niveau (gegen DCA) und Timing (gegen Zufall) sind **zwei Fragen**.
- **Was die verbrauchten Zyklen zeigen (Beschreibung, kein Befund, alle schon angesehen):**
  - F2 (das **ganze** Kapital wartet auf die Zone), Start 2017: BTC **0,82 × DCA** (Spanne der sieben Startjahre 0,82 bis 1,21, vorn in 3
    von 7); Zufallszonen gleicher **Länge** im Median 0,59 ×, 95. Perzentil 0,85, **Rang 0,885** (Auskunft) · ETH 0,39 × gegen 0,47 ×,
    **Rang 0,290** — die ETH-Zone lag **hinter** dem Zufall (Spot §8.9; `k2_zone_aufbau.txt`).
  - **F2-H1** (ein Euro in der Zone gegen einen Euro an beliebigen Tagen — **verwandt** mit der Timing-Frage des Einsatzes; gemessen auf
    der A-Zone, nicht auf q ≤ 0,20 mit Bestätigung, vgl. E-233): BTC Rang 0,65 / 0,60, ETH 0,33 /
    0,23 — **nicht gestützt**.
  - **F3-H3** (Nullwelt des q-Klimas, das Maß der Pause): Start 2017 **Rang 0,000** — das echte Klima war die schlechteste aller
    Verschiebungen; Start 2021 0,75.
  - → **Keine der verwandten Messungen trug**; W5 und die Pause der Pause-Raten selbst wurden nie gerechnet. Der Maßstab wird darum **nicht** nach dem erwarteten Ergebnis gewählt
    (E-63), sondern nach der Frage, die er beantworten soll.
- **Jede Nullwelt hier** muss die **Ballung** behalten (Zahl und Staffel der Einsatztage, eine Bestätigung je Episode), über **Blöcke**
  ranken und **vor dem ersten Blick** selbstgetestet werden (sonst Fehlalarme bis 30 % statt 5 %). Gemessen wird in P3, nicht in P2
  (E-216).

*Möglichkeiten — eine Entscheidung: wogegen werden die Pause-Raten gemessen?* (was du merkst · Wirkung · Nachteil)
- **W1 — wie bisher: gegen DCA mit gleichem Kapital am Endvermögen** (E-231), gelesen so: die Wartekosten stecken darin als Teil der
  Wirklichkeit, **ohne eigene Hürde**. *Was du merkst:* nichts Neues; eine Zahl „gegen regelmäßiges Kaufen“. *Wirkung:* beantwortet die
  **Niveau-Frage** *„lohnt sich Pausieren und Sammeln insgesamt?“*, Pause und Einsatz zusammen; Nullpunkt E-227 trägt weiter; ein Baustein
  aus Spot §8.2 (*„gegen DCA mit gleichem Kapital am Endvermögen“*). *Nachteil:* die Wartekosten **bestimmen das Urteil mit** — wenn
  deine Vorgabe das ausschließen wollte, verfehlt W1 sie; Timing und Warten bleiben ungetrennt.
- **W2 — nur den Einsatz messen, wie das Zusatzgeld:** ein Euro am Einsatztag gegen einen Euro an **beliebigen Tagen**, fester Horizont,
  den Zustand bewerten (Art F2-H1, Spot §8.2). DCA wird ausgewiesen, urteilt nicht. *Was du merkst:* „Einsatz gegen Zufallstag: …“
  (Urteil) und „gegen regelmäßiges Kaufen: …“ (Information) — ein „Signal (Ereignis)“ kann dann auch bei einem Plan stehen, der **weniger**
  Endvermögen bringt als Weiterkaufen. *Wirkung:* enthält von der Bauart her **kein Warten**; dieselbe Nullwelt wie beim Zusatzgeld, ein
  registrierter Ausgangswert (F2-H1). *Nachteil:* die **Pause** bekommt **keinen Maßstab** — „aussetzen“ kann nie „Signal (Ereignis)“
  werden und bleibt Bewertung (E-242 Nachtrag: *„aussetzen“ über die Pause-Raten*); **dreht E-231 (iii) zurück**, das am 07.12. *„bewusst“*
  DCA gewählt hatte; der Nullpunkt E-227 wird für die Pause-Raten reine Anzeige.
- **W3 — getrennt: Einsatz wie W2, die Pause gegen zufällige Pausen.** Die Pause wird gemessen wie F2-H1, nur umgekehrt: der **Folgeertrag
  der ausgesetzten Ratentage** (was eine Rate an diesem Tag über einen festen Horizont gebracht hätte) gegen **alle Tage**, **zweiseitig**,
  mit einer Nullwelt aus **verschobenen Pausenreihen** (gleiche Ballung, Rang über Blöcke). *Was du merkst:* zwei Urteile — „Einsatz gegen
  Zufallstag“ und „Pause gegen zufällige Pausen“ — und DCA als Information. ⚠️ Wird „aussetzen“ zum „Signal (Ereignis)“, **unterdrückt es
  nach E-224 das Kaufen** — und das, weil die Pause zufällige Pausen schlägt, **nicht** weil sie DCA schlägt. *Wirkung:* **beide Hälften**
  werden beurteilt, **sauber getrennt** (die Pause-Messung enthält den Einsatz nicht, die Einsatz-Messung nicht die Pause); **kein Warten
  in der Rechnung** — der Folgeertrag je Tag braucht kein wartendes Geld; „aussetzen“ **kann** ein „Signal (Ereignis)“ werden. *Nachteil:*
  zwei Messungen, zwei Nullwelten, zwei Selbsttests; die Pause kann auch **umgekehrt** ausfallen (F3-H3 Start 2017: Rang 0,000 — die
  echten Pausentage waren die besten Kauftage); Horizont und Verschiebung vorab festzulegen; dreht E-231 (iii) zurück wie W2.
- **W4 — zwei Stufen: Timing urteilt, DCA als Niveau-Bedingung.** „Signal (Ereignis)“ nur, wenn Einsatz und Pause den Zufall schlagen (wie W3)
  **und** der Plan gegen DCA nicht um mehr als ein vorab gemessenes Band schlechter ist. *Was du merkst:* wie W3, dazu ein „nicht schlechter
  als regelmäßiges Kaufen um mehr als …“. *Wirkung:* beantwortet beide Fragen (Grundsatz: Niveau zählt für eine Handlung). *Nachteil:* die
  Wartekosten werden über das Band **wieder eine Bedingung** — gegen deine Vorgabe in meiner Lesart; das Band muss gemessen werden, nicht
  gesetzt (*Schwelle ist Messung*); am strengsten, am seltensten ein Signal.
- **W5 — Einsatz an der Bestätigung gegen dieselben Raten, verteilt über die Zone** (vom Zoneneintritt bis zur Bestätigung). *Was du
  merkst:* „Bestätigung gegen Kaufen über die Zone: …“. *Wirkung:* prüft **direkt die Kapitulationsbestätigung**, die du verlangt hast
  (E-228); das Warten bis zur Zone ist auf beiden Seiten gleich. *Nachteil:* setzt den Einsatz an der Bestätigung voraus — ob die
  Pause-Raten an den q-Stufen oder an der Bestätigung hängen, ist **noch offen** (E-231, Frage 10); zwischen Zoneneintritt und Bestätigung
  ist das Warten nicht gleich; die Pause bleibt ohne Maßstab.
- **W0 — zurückstellen bis zum Messplan in P3.** *Was du merkst:* jetzt nichts. *Wirkung:* entscheidet, wenn Pause-Regel und Frage 10
  stehen. *Nachteil:* E-231 und E-242 bleiben in der offenen Lesart stehen.

*Meine Empfehlung:* **W3** — aus deiner Vorgabe (in meiner Lesart) und dem Aufbau, nicht aus Messung: W3 beurteilt **beide** Hälften
getrennt, nimmt die Wartekosten aus dem Urteil, ohne sie zu verstecken (DCA bleibt sichtbar), und lässt „aussetzen“ die Möglichkeit eines
Signals (*„Signale bleiben Ziel“*, 24.11.). *Warum vor W4, obwohl für eine Handlung das Niveau zählt (Grundsatz oben):* W4 macht die
Wartekosten über das Band wieder zur Bedingung — das widerspricht deiner Vorgabe **in meiner Lesart**; ist diese Lesart falsch, ist **W4**
die bessere Wahl. Ehrlich: ein Pause-Signal unter W3 kann das Kaufen unterdrücken, ohne dass belegt ist, dass es DCA schlägt; W3 kostet
zwei Messanlagen. *Einfacher:* **W2**, wenn dir genügt, dass nur der Einsatz ein Signal werden kann. *Wenn die Wartekosten doch mitzählen
sollen:* **W1** (oder W4 mit Band).
*Erwogen, nicht vorgelegt:* „Endvermögen zerlegen in Einstiegsvorteil und Wartekosten“ — braucht eine Annahme über den mittleren Anstieg;
W2/W3 brauchen einen gleichwertigen Bezug (Fenster der Zufallstage, Art der Verschiebung) — kein Vorzug, darum in W2/W3 aufgegangen ·
**W1 urteilt, die Nullwelt erklärt nur** (Aufbau von F2) — das ist W1 mit Zusatzauskunft, keine eigene Wahl · den Nullpunkt der Zeile
(E-227) ändern — nicht gefragt.

*Für alle:* gilt nur für die **Pause-Raten**; Zusatzgeld (F2-H1, enthält keine Wartekosten) und Teilverkauf (gegen Halten) unverändert.
F2-H3 bleibt als Befund gültig (R-R11). Unter W2, W3 und W5 hat der Baustein *„gegen DCA mit gleichem Kapital am Endvermögen“* aus C (E-242) für
die Pause-Raten **keine urteilende Anwendung** mehr — er bleibt Information. Kein Betrag, keine Messung in P2 (E-216). **Kein Code,
Betrieb unverändert.**

*Gegenprüfung 09.12. eingearbeitet:* meine erste Fassung empfahl „zufällige Tage nach gleicher Wartezeit“ — das war nicht baubar (gleiche
Wartezeit = derselbe Tag) und ließ die Pause ohne Maßstab; der Projektgrundsatz war gegen seinen Sinn angeführt (Drift = Halten = DCA);
„wörtlich deine Vorgabe“ war Lesart; die Belege waren einseitig (ETH hinter dem Zufall, F2-H1 und F3-H3 fehlten) und das Ergebnis-Argument
gegen W1 träfe jede Möglichkeit; „Zufallszonen gleicher Länge“ falsch als „gleiche Wartezeit“ gelesen; W3 (Zone) unfair dargestellt.
*Nachprüfung 09.12.:* Pause-Nullwelt in W3 neu (Folgeertrag der Pausentage, zweiseitig — trennt die Hälften wirklich); Folge eines
Pause-Signals über E-224; W3 vor W4 begründet; W4 auf W3 festgelegt; „keine der verwandten Messungen“; F2-H1 „verwandt“; W2, W3, W5.
Neu: Trennung Pause/Einsatz (W3), zwei Stufen (W4), Einsatz wie Zusatzgeld (W2), Ballung und Selbsttest, Folgen für E-231/E-242.

*Runde 2 (09.12.) — Nutzer: „hätte beides gesehen, können wir das zusammenführen, optimales Timing auf optimalem Niveau — was wäre
deine Empfehlung und warum, mache eine Bewertung dazu“.* *Lesart:* „Niveau“ wie in Runde 1 = **gegen DCA** (nicht ein Preisniveau wie
die 70.000 $ aus dem Nutzerbild in E-226).

*Der Zusammenhang, der das Zusammenführen erlaubt:* je ausgesetzter Rate ist der Unterschied zu DCA die Kursänderung zwischen
**Ratentag** und **Einsatztag** (fällt der Kurs dazwischen, kauft derselbe Euro mehr Einheiten). Eine **Paar-Nullwelt** — derselbe Plan
mit **zufälligen** Pausen und Einsätzen gleicher Länge und Ballung — zeigt, was Pausieren **ohne Können** im Mittel kostet: das sind die
**Wartekosten**. Was der echte Plan darüber hinaus bringt, ist das **Timing**. Auf der Summe gerechnet (Niveau = ln(Einheiten Plan ÷
Einheiten DCA), Wartekosten = −Mittelwert desselben Logarithmus über die Zufallspaare) gilt **per Definition**:
> **Niveau = Timing − Wartekosten.**

„Optimales Timing auf optimalem Niveau“ heißt damit: **das Timing muss echt sein und seine Wartekosten verdienen.** ⚠️ Das gilt genau für
das Timing **dieser einen Nullwelt** — nicht für die Timing-Messungen aus W3 (fester Horizont, Hälften getrennt).
*Dazu:* ist alles gesammelte Geld eingesetzt, kaufen danach beide gleich — der Unterschied in **Einheiten** bleibt fest bis zur nächsten
Pause; ob der Plan vor DCA liegt, steht am **letzten Einsatztag** fest. Das **Verhältnis** der Endvermögen dagegen (etwa „0,82 × DCA“)
wandert mit dem Enddatum — darum gehört in die Mail der Unterschied in Einheiten. Gilt nur, wenn dazwischen nichts verkauft wird, die
Raten in **dasselbe** Asset zurückgehen (Topf je Asset oder gemeinsam: Frage 10, E-239) und die Reste-Regel steht (E-231).

*Neue Möglichkeiten:*
- **W7 — eine Paar-Nullwelt am Endvermögen.** Der echte Plan (Pause **und** Einsatz zusammen) wird gegen zufällige Pausen und Einsätze
  gleicher Länge und Ballung gerangt; **der Rang urteilt**. Das DCA-Ergebnis (Unterschied in Einheiten) steht daneben als **Auskunft**, mit
  der Zerlegung. Das ist **b3** aus dem Nachtrag zu E-242 (*Endvermögen zerlegt, Urteil nur über den Einstiegsvorteil*). *Was du merkst:*
  ein Urteil „Plan gegen zufälliges Pausieren“ und daneben „gegen Weiterkaufen: … Einheiten mehr/weniger, davon Timing …, Wartekosten …“.
  *Wirkung:* die Wartekosten **heben sich im Urteil auf** (beide Seiten warten gleich) — dein Nachtrag vom 09.12. bleibt ganz; **eine**
  Zielgröße, **eine** Nullwelt, **ein** Selbsttest; „aussetzen“ wird **über die Pause-Raten** beurteilt, wie der Nachtrag es liest.
  *Nachteil:* Pause und Einsatz werden **nicht getrennt** beurteilt — man sieht nicht, welche Hälfte trägt; die Lücke aus W3 bleibt: ein
  Signal kann stehen, obwohl der Plan gegen DCA verliert; E-231 (iii) wird für die Pause-Raten Auskunft (wie unter W3); die Nullwelt
  muss die Ballung wahren (F2 sagt nur „gleicher Länge“); E-231 (iii) und der Baustein *„gegen DCA …“* aus E-242 urteilen für die
  Pause-Raten nicht mehr, sie werden Auskunft (wie unter W3) — fair dazu: b3 stand im Nachtrag zu E-242 ausdrücklich als Möglichkeit.
- **W7 F — wie W7, das Niveau gibt frei.** Die Regel bekommt die Stufe „Signal (Ereignis)“ erst, wenn sie auf den **Prüfzeit-Ereignissen**
  zufälliges Pausieren schlägt (Rang, wie W7) **und** in Summe **nicht weniger Einheiten** hat als DCA. In der Mail steht die Bilanz der
  vergangenen Episoden — die Freigabe hängt an der **Regel**, nicht am einzelnen Hinweis (der steht erst Jahre später fest). *Was du
  merkst:* wie W7; ein Signal heißt dann: *besser als Zufall* **und** *nicht schlechter als Weiterkaufen*. *Wirkung:* schließt die Lücke
  aus W3 — **falls** „Signal (Ereignis)“ als Signal im Sinn von E-224 zählt und damit das Kaufen unterdrückt (**offen**, E-242), dann nur,
  wenn das Pausieren gegen DCA nicht verloren hat; die zusätzliche Bedingung kann die Fehlalarme **nicht erhöhen** (ein Signal muss beide
  bestehen); E-231 (iii) und der Baustein *„gegen DCA mit gleichem Kapital am Endvermögen“* aus C (E-242) **bleiben — als Bedingung**.
  *Nachteil:* die Freigabe **ist** eine Hürde für die Wartekosten (Niveau ≥ 0 heißt Timing ≥ Wartekosten) — das **nimmt deinen Nachtrag
  vom 09.12. in der Wirkung zurück**; die Schwelle ist DCA selbst (Band null): sie ist **keine Setzung**, sondern die Alternative, die du
  sonst tätest (Nullpunkt der Zeile, E-227), fängt aber das **Rauschen** weniger Episoden nicht ab — ein Pechfall kann ein echtes Timing
  sperren; seltener ein Signal als W7 — am Niveau strenger als W4 (Band null), insgesamt mit W4 nicht vergleichbar (anderer Timing-Test).
  *Kurz:* W7 F ist **W1 und W7 zusammen** — der bisherige Vergleich (E-231) plus ein Zufallstest; darum hält es E-231 (iii) und trifft dafür
  den Nachtrag.
- **W6 — wie W3, das Niveau gibt frei** (= **W4 mit Band null**): Hälften getrennt (zwei Nullwelten) plus Freigabe wie W7 F. Gegen W7 F:
  man sieht, welche Hälfte trägt, aber zwei Nullwelten, und die Gleichung oben gilt für sein Timing nicht.
  *Erwogen:* die Freigabe **nur** für „aussetzen“ (W6 b) — nur die Pause unterdrückt Kaufen, der Einsatz ist Zeitwahl über schon
  gesammeltes Geld. Die Freigabe entscheidet über die **Stufe**, nicht darüber, ob pausiert wird (die Pause läuft nach E-227 weiter,
  als Bewertung mit Vorbehalt) — unter W6 b behielte der Einsatz die Signalchance von W3. Passt nur zu W3/W6 (getrennte Hälften), nicht
  zu W7/W7 F; als Feinheit von W6 nicht eigens vorgelegt. Zusatzgeld bleibt in allen
  Fällen unverändert (F2-H1, ohne Wartekosten).

*Bewertung* (✔ erfüllt · ~ zum Teil · ✘ nicht; aus dem Aufbau, nicht gemessen; W1 = Punktwert gegen DCA wie E-231):

| Kriterium | W1 | W3 | W4 | W6 | **W7** | **W7 F** |
|---|---|---|---|---|---|---|
| Schutz vor Zufall | ✘ Punktwert — in einer fallenden Prüfzeit schlägt auch zufälliges Pausieren DCA | ✔ zwei Nullwelten | ✔ höchstens wie W3 | ✔ höchstens wie W3 | ✔ eine Nullwelt | ✔ höchstens wie W7 |
| Lohnt sich gegen Weiterkaufen | ~ Punktwert | ✘ nur sichtbar | ~ bis zum Band | ~ Punktwert | ✘ nur sichtbar | ~ Punktwert |
| Chance auf ein Signal (geordnet nur W6 ≤ W4 ≤ W3 und W7 F ≤ W7) | ✔ höher als W6/W7 F, ungeschützt | ✔ | ~ | ✘ höchstens wie W4 | ✔ | ✘ höchstens wie W7 |
| Pause unterdrückt Kauf nur mit DCA-Beleg (falls E-224 greift) | ✔ | ✘ | ~ | ✔ | ✘ | ✔ |
| Hälften getrennt beurteilt | ✘ | ✔ | ✔ | ✔ | ✘ | ✘ |
| Frei zu wählende Größen | Stichtag, Reste-Regel (E-231) | Horizont, Verschiebung | dazu ein Band (zu messen) | wie W3 | Art der Zufallspaare | wie W7 |
| Deine Vorgabe 09.12. | ✘ | ✔ | ✘ | ✘ Band null ist die Hürde | ✔ Wartekosten heben sich auf | ✘ Freigabe ist die Hürde |
| Ändert Entschiedenes | Nachtrag 09.12. zurück | E-231 (iii) und E-242-Baustein zurück (DCA wird Auskunft); „aussetzen“ bekommt einen eigenen Maßstab — gegen die Lesart im Nachtrag | Nachtrag zurück; eigener Maßstab für „aussetzen“ | wie W4 | E-231 (iii) und E-242-Baustein zurück (DCA wird Auskunft); b3 stand im Nachtrag als Möglichkeit | Nachtrag zurück |
| Aufwand | ✔ eine Rechnung | ~ zwei Nullwelten | ✘ zwei + Bandmessung | ~ zwei + DCA | ✔ eine Nullwelt | ✔ eine + DCA (vorhanden) |

*Was die verbrauchten Zyklen dazu zeigen (Beschreibung, verwandt, kein Befund, schon angesehen):* F2 BTC Start 2017 — Zufallszonen gleicher
Länge im Median 0,59 × DCA, die echte Zone 0,82 ×, Rang 0,885 (`k2_zone_aufbau.txt`): die Zone lag **über dem Median des Zufalls, nicht
gesichert**, und 18 % unter DCA. Grob ein **Beispiel** für „über dem Zufall, unter dem Weiterkaufen“ — kein Beleg (ganzes Kapital,
Verhältnisse und Mediane, Ballung offen; unter W3 hätte es ohnehin kein Signal gegeben). ETH: 0,39 × gegen 0,47 × — weder noch.

*„Optimal“ ohne Optimieren:* q-Grenze, Einsatzstaffel oder Horizont an die alten Zyklen anzupassen wäre Suche auf **verbrauchten** Daten
(mindestens acht Blicke, §27.14; neu prüfbar nur vorwärts, E-63). „Optimal“ heißt hier: **der richtige Maßstab, vorab festgelegt** — nicht
die beste Einstellung nach dem Blick. Ob überhaupt ein Signal kommt, zeigen erst Prüfzeit-Ereignisse (E-242, ehrliche Grenze).

*Meine Empfehlung Runde 2:* **W7 F**, wenn du wirklich **beides** willst — es führt auf **einer** Größe zusammen: das Timing muss den
Zufall schlagen, und dieselbe Rechnung zeigt, ob es seine Wartekosten verdient (nicht unter DCA). Eine Nullwelt, ein Selbsttest, die
Gleichung gilt genau; die Lücke aus W3 ist zu; die Fehlalarme steigen nicht. **Der Preis:** seltener ein Signal als W7, ein Pechfall kann
sperren — und es nimmt deinen Nachtrag vom 09.12. in der Wirkung zurück, weil die Wartekosten wieder eine Hürde sind. *Wenn der Nachtrag
gelten soll:* **W7** — ebenfalls zusammengeführt, das Niveau steht nur in der Mail. **W7 vor W3/W6**, weil nur dort Timing und Niveau auf
**derselben** Zielgröße liegen und die Gleichung genau gilt (unter W3/W6 misst das Timing eine andere Größe als das Niveau); dazu eine
Nullwelt, kein Horizont. W3/W6 nur, wenn du wissen willst, **welche Hälfte** trägt. Auch W7 ändert Entschiedenes: E-231 (iii) und der
E-242-Baustein werden Auskunft.
*Erwogen, nicht vorgelegt:* **W8 „jede Entscheidung mit ihrer Alternative“** (Pause gegen sofort Kaufen = Niveau, Einsatz gegen anderen
Tag = Timing) — die Pause hinge an einem Punktwert ohne Zufallsschutz · „Niveau als Kennzeichen“ — das ist W3/W7.
*Berichtigt gegenüber Runde 1:* die Zerlegung braucht **keine gesetzte** Annahme über den mittleren Anstieg — er wird aus der Nullwelt
geschätzt (aus derselben, kurzen Prüfzeit, also stichprobenabhängig); darum jetzt als W7 vorgelegt.
*Gegenprüfung 09.12. eingearbeitet:* erste Fassung empfahl W6 und nannte es neu — es ist W4 mit Band null; „dreht nichts zurück“ war
falsch (Nachtrag); W6 bei der Vorgabe zu milde, Chancen W4/W6 vertauscht, W1 widersprüchlich; die Paar-Nullwelt (b3) fehlte als eigene
Möglichkeit; E-224 als offen statt fest; Freigabe je Regel, nicht je Hinweis; Gleichung „per Definition“ und nur für ihre eigene
Nullwelt; Einheiten statt Verhältnis; F2 nur als Beispiel; Suchpreis-Beleg. *Nachprüfung 09.12.:* „strenger als W4/am seltensten“ nur am Niveau;
Chancen nur teilweise geordnet; „Ändert Entschiedenes“ für W3 und W7 gleich formuliert, E-242-Baustein ergänzt; eigener Maßstab für
„aussetzen“ unter W3/W4/W6; W6 b richtig begründet; W7 vor W3/W6 aus derselben Zielgröße begründet; „W7 F = W1 + W7“.

**Entschieden 09.12.2026:** *„ja nehmen wir W7F“* — Paar-Nullwelt am Endvermögen urteilt über das Timing, DCA (Einheiten, gleiches Kapital) gibt
frei, je Regel auf den Prüfzeit-Ereignissen → **E-243**. Vorher gefragt: *„du hast keine Empfehlung abgegeben oder?“* — meine Empfehlung war
an eine Bedingung gehängt; danach klar W7 F (Pause hat die Folge Nicht-Kaufen, die echte Alternative ist DCA; gegenüber W7 geht keine
Information verloren; Wartekosten nur an einer Stelle).

### 27.20 N, Zellen füllen — Zeile Spot Kern (Vorlage 11.12.2026, gegengeprüft; 20 a entschieden: ZS1 → E-244; 20 b: MS6 → E-245; 20 c: EP6 → E-246 — Fragen des Füllens entschieden)

*In Klartext:* Die Leistungsliste ist ein Raster: Zeilen = Strategien (E-221/E-222), Spalten = Handlungsphasen **Meiden · Einstieg ·
Führung · Ausstieg** (E-224), dazu je Zeile die Assetklasse und — nur wo die Leistung abweicht — die Marktphase (E-220). Jede Zelle trägt
fünf Angaben (E-223): **Ziel-Stufe · Heute-Stufe · Muss/Soll/Kann · Prüfmaßstab · ausführbar**. Für die Zeile **Spot Kern** ist der
**Inhalt** in E-226 bis E-243 entschieden; **Teil A** trägt ihn zusammen (nichts Neues). **Teil B** sind die Fragen, die das Füllen
selbst stellt — **eine nach der anderen**, beginnend mit der Ziel-Stufe (20 a).

*Legende:* **q** = BTC-Klima von 0 (billig) bis 1 (überhitzt), E-64 · **σ** = die übliche Schwankung · **Zone** = q ≤ 0,20 ·
**Bestätigung** = Kapitulation: Tages- oder 7-Tage-Rendite ≤ −3 σ an einem Tag mit q des Vortags ≤ 0,20 (E-229/E-230) · **W7 F** = besser
als zufälliges Pausieren **und** am Ende nicht weniger Coins als normales Weiterkaufen (E-243) · **F2-H1** = ein Euro am Boden gegen einen
Euro an einem beliebigen Tag · **Signal (Ereignis)** = eigene Stufe für die seltenen Hinweise dieser Zeile, wenn sie auf Prüfzeit-Ereignissen
tragen (E-242).

#### Teil A — die Zeile, wie sie entschieden ist

*Für die ganze Zeile:*
- **Assetklasse:** eine Klasse — BTC, ETH, SOL (E-222). **Auslöser ist die BTC-Lage** für alle drei; die Wechselmail nennt je Asset den
  eigenen Stand als Fakt (E-236). Beim Teilverkauf zwei Schwellen **aus derselben BTC-Lage**: K1 für BTC, K2 für ETH/SOL (E-237).
- **Marktphase:** die entschiedenen Auslöser hängen an der **Lage** (q, Sturz in der Zone — E-229/E-230), nicht an der Kennzeichnung
  Kryptophase/Makrolage; die Bedingung aus E-227 (*„wählt 8 b die Marktphase, gilt hängt an F“*) ist nicht eingetreten. ⚠️ **Offen:** die
  Pause- und Wiederaufnahme-Regel — wählt sie die Kryptophase („Bullenmarkt“), gilt für Meiden/Wiederaufnahme doch *„hängt an F“*.
  Kryptophase und Makrolage stehen als **Fakt** in Mail und Phasenbild (E-220); eine eigene Regel je Marktphase gibt es nicht.
- **Nullpunkt:** DCA ohne Bedingung (E-227). **Prüfmaßstab** der Hinweise: eigener **Ereignis-Maßstab** (E-242) — Prüfzeit-Ereignisse,
  ETH teilweise, andere Märkte nur als Bausteine; je Hinweis der Vergleich seiner Geldquelle (Tabelle). Die Messnorm bleibt für alle
  übrigen Zellen.
- **Heute-Stufe** aller Hinweise: **Bewertung** — Hinweis mit Vorbehalt, kein Auslöser (E-242; je in E-227, E-232–E-237).
- **ausführbar:** **ja, durch dich** — Spot-Kauf/-Verkauf bei Bitpanda; das System nennt keinen Betrag und führt nichts aus (E-148, E-233,
  E-237). *Fakt, kein Urteil.*
- **Ausgabeort:** Ausnahmen von E-223 für diese Zeile — Wechselmail (E-228), K1-/K2-Mail (E-232/E-237), Mail „bereithalten“ (E-235);
  alles Übrige als Zusatz einer dieser Mails oder auf der Statusseite.

*Hinweise (Handlungen):*

| Spalte | Eintrag | Auslöser · Ort | Prüfmaßstab | Quelle |
|---|---|---|---|---|
| **Meiden** | **Sparrate aussetzen** — die Raten sammeln sich | Pause-Regel (**offen**; Vorschlag Rang q, AN3) · Wechselmail | W7 F (E-243) | E-227, E-228, E-231 |
| **Einstieg** | **Rate wieder aufnehmen** — „unter der Grenze“; 70.000 $ war eine **Beispielzahl** im Nutzerbild, keine Vorgabe | Wiederaufnahme-Regel (**offen**) · Wechselmail | W7 F (E-243) | E-226 Nachtrag, E-227, E-228 |
| Einstieg | **Maximum im Absturz** — die gesammelten Pause-Raten über die q-Stufen 0,20 / 0,10 / 0,05 und die Bestätigung; **was an den Stufen und was an der Bestätigung hängt, ist offen** (Frage 10) | q-Stufen + Bestätigung · Wechselmail „Maximum“ | W7 F (E-243) | E-227, E-229–E-231 |
| Einstieg | **Zusatzgeld bereithalten** — je Episode; *Setzung:* neue Episode nach mehr als 30 T außerhalb der Zone (**beim Füllen zu bestätigen**, E-234) | Eintritt in die Zone · eigene Mail + Statusseite | Fehlhinweise (E-242) | E-233–E-235 |
| Einstieg | **Zusatzgeld einsetzen** — für alle drei an der BTC-Bestätigung, verteilt nach Positionen innerhalb der Bänder (Arbeitswerte BTC 50–70, ETH 20–30, SOL 10–20 %; Restverteilung E-241) | Bestätigung · Zusatz der Wechselmail „Maximum“ | ein Euro am Boden gegen einen Euro an beliebigen Tagen (F2-H1; E-233, E-242) | E-234, E-235, E-239–E-241 |
| Einstieg | *Ausgleich über die Raten* (E-69), Sparplan-Höhen gegen die Bänder, ob 70/20/10 Ziel bleibt | **offen** | — | E-239, E-240, E-241 |
| **Führung** | **Teilverkauf K1 (BTC)** — scharf nach Überhitzung (q ≥ bzw. > 0,90, beim Bau), Hinweis beim Fall unter 0,85 / 0,75 / 0,65, jede Stufe einmal je Zyklus, wieder scharf nach Zone und erneutem q über 0,90; je ein Zehntel des eigenen Bestands | Mail mit Vorbehalt + Statusseite | gegen Halten, abhängig von Rückkauf oder Entnahme (Frage 10; E-242) | E-232, E-237, E-238 |
| Führung | **Teilverkauf K2 (ETH, SOL)** — scharf, sobald BTC-q im Zyklus 0,80 erreicht; Hinweis beim Fall 0,10 / 0,20 / 0,30 unter das Zyklushoch von q, je Stufe einmal je Zyklus, wieder scharf nach einer Zone; je ein Zehntel des eigenen Bestands | Mail mit Vorbehalt (a)–(d) + Statusseite | wie K1 | E-237, E-238 |
| Führung | *Rückkauf* nach K1/K2 | **offen** (Frage 10) | — | E-232, E-238, E-242 |
| **Ausstieg** | *kein Eintrag entschieden* — Entnahme **offen** (Frage 10); E-69: kein automatischer Verkauf | — | — | E-69, E-238 |

*Zuordnung, die ich gesetzt habe (zur Kenntnis):* der Teilverkauf steht in **Führung** (E-224: Abbau eines Bestands in Führung/Ausstieg;
Sprachgebrauch wie Spot Alt B1); **„wieder aufnehmen“** steht in **Einstieg** nach E-227 (*„Einstieg = Rate unter der Grenze“*) — E-242
fasst es in seiner Aufzählung unter Meiden; der Inhalt ist derselbe.

*Begleitende Information (keine eigene Handlung; steht bei der Mail, die sie trägt, oder auf der Statusseite):*

| Eintrag | gehört zu · Ort | Prüfmaßstab | Quelle |
|---|---|---|---|
| **Kapitulationsmarken „k von n“** (Umsatz, Funding, Breite, Fear & Greed) — sperrt nichts, **bis** sie vorwärts belegt ist | Wechselmail; „bereithalten“ (Lesart E-235); K1/K2-Mails beim Bau | vorwärts mitgeschrieben (K45) | E-229 |
| **q-Stufen als Dollar-Grenzen** | Statusseite; Wechselmail | — (Umrechnung) | E-229 |
| **Kanal** (Nachbau 550 T, Bänder ÷/× 1,5 und 2) — *„fremd, im Nachhinein gesetzt“* | Statusseite; Stand in der Wechselmail | Messkandidat K44, nur vorwärts | E-229 |
| **Fakt je Asset** — Rückgang vom eigenen Hoch, Stand gegen das eigene Tief des Zyklus | Wechselmail (Statusseite offen) | — (Fakt) | E-236 |
| **Bestand je Asset** (Position in Euro, frei + gestakt) — Rechengröße für „einsetzen“; ob die Mail die Anteile als Zahl nennt, beim Bau | Einstieg / Zusatzgeld | — (Fakt) | E-240, E-241 |
| **K1/K2-Status** (scharf seit …, Stufen, Stand) — *Lesart:* an Stelle der Klima-Ampel (E-148/E-232); deren Rückkauf-Hinweis ist offen | Statusseite (Führung) | — | E-232, E-237 |
| **Bilanz der vergangenen Episoden** in Einheiten gegen DCA, zerlegt in Timing und Wartekosten | Wechselmail | — (Ausweis zu W7 F) | E-243 |
| **Vorbehalte je Hinweis** (Fehlhinweise, Wartekosten, Verwahrrisiko, Risiko je Asset, (a)–(d)) | die jeweilige Mail | — | E-232–E-237, E-241 |
| **Kryptophase und Makrolage** | Phasenbild, Mail | — (Fakt) | E-220 |

#### Teil B — was das Füllen selbst entscheidet (eine Frage nach der anderen)

- **20 a — Ziel-Stufe je Eintrag** (jetzt, unten).
- **20 b — Muss / Soll / Kann je Eintrag** (danach; legt fest, woran P3 *„Zielbild erfüllt“* misst — Muss = im neuen System
  **vorgesehen**, *Folgerung aus E-223, nicht vorgelegt*).
- **20 c — die Setzung „neue Episode nach mehr als 30 T außerhalb der Zone“** bestätigen (E-234 verlangt das beim Füllen).
- *Nicht hier (offen, mit Ort):* Pause-/Wiederaufnahme-Regel · Töpfe, Aufteilung Stufen/Bestätigung, Rückkauf, Entnahme, Ende von
  „bereit“, einmal je Episode oder je Bestätigung (Frage 10) · Ausgleich über die Raten und 70/20/10 · Bandzahlen · ob „Signal (Ereignis)“
  nach E-224 das Kaufen unterdrückt (E-242) · Zeitfrage je Asset (Messung P3) · Messanlage, Daten, Selbsttest (E-242/E-243) · wo die
  fertige Leistungsliste steht (beim Abschluss von N).

#### 20 a — welche Ziel-Stufe haben die Einträge der Zeile Spot Kern?

*Was feststeht:* E-242 macht „Signal (Ereignis)“ für **alle** Hinweise dieser Zeile **erreichbar** (aussetzen, wieder aufnehmen, Maximum,
bereithalten, einsetzen, K1/K2, ein Rückkauf) — *„Die Ziel-Stufe der Zellen setzt das Füllen der Zellen (E-223)“*. **Ziel** heißt: der
Eintrag **darf** Signal werden, sobald er auf Prüfzeit-Ereignissen trägt; **heute** bleibt alles Bewertung. Deine Vorgabe vom 24.11.:
Signale bleiben Ziel, *„…kann ich nicht sagen das System wird ohne Signale auskommen“*. In E-226 war „Signal“ als Ziel nur Einordnung,
von dir nicht eigens bestätigt.

*Vorab, damit die Zählung stimmt:* nach E-243 hängt die Stufe an der **Regel** — aussetzen, wieder aufnehmen und Maximum werden
**gemeinsam** als Pause-Raten gemessen und können nur gemeinsam Signal werden. Es sind also **fünf** Hinweis-Gruppen: Pause-Raten ·
bereithalten · einsetzen · K1 · K2. Der **Rückkauf** bekommt seine Ziel-Stufe mit Frage 10. Die **Kapitulationsmarken** sind nicht Teil
dieser Frage: sie bleiben, wie E-229 sagt, Information, die *„nichts sperrt, bis sie vorwärts belegt ist“* — eine spätere Rolle als
Bedingung wäre Teil der Regel „Maximum“ und eine eigene Frage.

*Möglichkeiten* (was du merkst · Wirkung · Nachteil):
- **ZS1 — Ziel „Signal (Ereignis)“ für alle fünf.** *Was du merkst:* heute nichts; später kann jede Gruppe, die auf Prüfzeit-Ereignissen
  trägt, „Signal (Ereignis)“ heißen. *Wirkung:* deckt sich mit 24.11. und nutzt E-242 voll. *Nachteil:* P3 plant fünf Messungen auf
  seltenen Ereignissen vor — die meisten werden lange Bewertung bleiben; für K2 kommt die Nähe zu Regel 3 dazu (Vorbehalt (d), E-237).
- **ZS4 — wie ZS1, aber K2 Ziel „Bewertung“** (K1 bleibt Ziel Signal). *Wirkung:* K2 bleibt, wie du es gewählt hast, ein Hinweis *mit
  Vorbehalt* — sein Vorteil kam aus der relativen Schwäche von ETH/SOL, nahe an Regel 3 (Vorbehalt (d)); vier Messungen. *Nachteil:*
  K2 könnte nie Signal werden, ohne dass du die Zelle neu öffnest.
- **ZS2 — Ziel „Signal (Ereignis)“ nur für die Geld-Hinweise** (Pause-Raten, einsetzen); **bereithalten, K1, K2 Ziel „Bewertung“.**
  *Wirkung:* zwei Messungen; „bereithalten“ ist ein Vorlauf (Fiat bereitstellen), kein Kauf; K1/K2 bleiben Hinweise mit Vorbehalt.
  *Nachteil:* nutzt die mit E-242 geschaffene Möglichkeit für drei Gruppen nicht — anheben ginge später, aber nur durch neues Öffnen der Zelle.
- **ZS0 — zurückstellen** bis Frage 10. *Nachteil:* Frage 10 ändert die Ziel-Stufe kaum; sie berührt K1/K2 (ihr Maßstab hängt an Rückkauf
  oder Entnahme) und möglicherweise „bereithalten“ (geht in der Wechselmail auf, falls der Zoneneintritt ein Sparplan-Wechsel wird, E-235).

*Meine Empfehlung:* **ZS1.** Ein Ziel kostet heute nichts — die Heute-Stufe bleibt Bewertung —, in P3 je Ziel eine Messung; es hält offen,
was du am 24.11. verlangt hast, und E-242 wurde gewählt, damit diese Hinweise Signal **werden können**. *Wenn dir K2 zu nah an einem
Asset-Urteil ist:* **ZS4** — das ist die ehrliche Mitte.
*Erwogen, nicht vorgelegt:* die Kapitulationsmarken als eigener Auslöser mit Ziel Signal — sie wären eine zweite Regel neben der
Bestätigung und rührten an E-230 (Fassung 1, kein Nachjustieren).
Kein Betrag, keine Messung in P2 (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfung 11.12. eingearbeitet:* erste Fassung legte Ziel-Stufe und Muss/Soll/Kann in **einer** Frage vor und nannte die Ziel-Stufe
„Folgerung, keine Wahl“ — gegen E-242 (*„setzt das Füllen der Zellen“*); K2-Auslöser fehlte (Fall 0,10/0,20/0,30 unter das Zyklushoch);
„Teilverkauf als Ausnahme der BTC-Lage“ falsch; Prüfmaßstab „bereithalten“ = Fehlhinweise, nicht F2-H1; Aufteilung Stufen/Bestätigung als
entschieden dargestellt; 30-T-Setzung, Ausgleich über die Raten, Rückkauf-Platzhalter, K1/K2-Status, Vorbehalte, Makrolage fehlten; „Stand
je Asset“ vermischte Fakt (E-236) und Bestand (E-240/E-241); Spalte „quer“ gibt es nicht; „Ausstieg: Kern wird nicht ganz verkauft“ war
nicht entschieden; Marktphasen-Aussage nun bedingt; Zitat E-234 und Muss-Quelle (Folgerung aus E-223) berichtigt — Muss/Soll/Kann wird in
20 b neu vorgelegt (u. a. Begründung „heute nicht stimmig“ passt nicht zu „vorgesehen“, Kanal von dir gewählt, K1 Muss/K2 Soll als
weitere Möglichkeit). *Nachprüfung 11.12.:* fünf Hinweis-Gruppen statt „sieben“ (Stufe je Regel, E-243); Kapitulationsmarken aus 20 a genommen (eigene Frage, Wortlaut E-229); ZS4 (K2 Bewertung) ergänzt; ZS2/ZS0 fairer; Ort der Marken, Phasenbild, Klima-Ampel als Lesart, K1-Wiederscharf, Quellen.

**Entschieden 11.12.2026 (20 a):** *„ZS1 alle Signal“* — Ziel „Signal (Ereignis)“ für alle fünf Hinweis-Gruppen → **E-244**.

#### 20 b — Muss, Soll oder Kann: was muss das neue System für die Zeile Spot Kern von Anfang an enthalten? (Vorlage 11.12.2026, gegengeprüft; entschieden 12.12.: MS6 → E-245)

*In Klartext:* **Muss** = ohne den Eintrag ist das Zielbild nicht erfüllt — P3 baut ihn **von Anfang an** ein · **Soll** = gewollt, aber das
Zielbild ist auch ohne ihn erfüllt — er darf in einer **zweiten Ausbaustufe** kommen · **Kann** = nur bei geringem Aufwand (E-223,
Fassung §27.9). Gefragt ist also nicht, was heute trägt (das tut nichts davon), und auch nicht, was die **Ausgestaltung** ist (die kommt
zum Teil erst aus Frage 10 — vor P3).

*Das Zielbild der Zeile, aus deinen eigenen Worten:* (1) der **bedingte Sparplan** — *„sparpläne laufen nicht im bullenmarkt weiter …
in seltenen Absturzphasen, das maximum herausholen“* (E-227), mit Sammeln der Raten (E-231); (2) **Fiat bereit und Zusatzgeld am Boden**
— *„Wichtig ist, dass Fiat auf der Börse ist falls der Fall eintritt“* (E-234; dass daraus ein Systemhinweis folgt, war Lesart, von dir
mit W2/O1 gewählt); (3) den **Boden sauber eingrenzen**, *„wichtig wäre die bestätigung über eine kapitulation“* (E-228), dazu dein Auftrag *„die
wichtigsten Marken, Durchschnitte, etc. berücksichtigen“* (E-229 — er meint Kursmarken und Durchschnitte, also Dollar-Stufen und Kanal);
(4) **Führung je Bestand** — *„[a]nalog Hebel brauchen wir je Bestand eine Führung bzw. optimalen Ausstieg“* (E-85, 08.10., damals für Spot
allgemein; *Lesart:* gilt auch für den Kern — für den Kern hattest du die Führung in E-148 weggelassen und mit E-232/E-237 zurückgeholt,
samt Mail und Statusseite).

*Mein Vorschlag (MS1), am Maßstab „Zielbild ohne den Eintrag erfüllt?“:*

| Eintrag | Vorschlag | Grund |
|---|---|---|
| **Pause-Raten** (aussetzen · wieder aufnehmen · Maximum) samt **Stand des Sparplans** auf der Statusseite | **Muss** | Zielbild (1) |
| **Bilanz der Episoden** (E-243) | **Muss** | Teil (1): steht im Entschieden-Block von E-243 und zeigt, ob die Freigabe der Pause-Raten erfüllt ist |
| **Zusatzgeld bereithalten** | **Muss** | Zielbild (2) |
| **Zusatzgeld einsetzen** | **Muss** | Zielbild (2); ohne einsetzen ist bereithalten sinnlos |
| **Bestand je Asset** (Position in Euro — womit „einsetzen nach Positionen“ rechnet) | **Muss** | ohne ihn kein Einsetzen nach E-241; ⚠️ Datenvorbehalt: alte Bitpanda-API endet 31.01.2027 (E-207) |
| **Fakt je Asset** (Rückgang vom eigenen Hoch, Stand zum eigenen Tief) | **Muss** | Teil (1)/(2): er ist die Bedingung, unter der die BTC-Lage auch ETH und SOL steuern darf — das Risiko wird *„sichtbar, nicht geregelt“* (E-236, „G1+“). Anders als Dollar-Stufen und Kanal ist er nicht Lesehilfe zur Regel, sondern macht ihre bewusst hingenommene Schwäche je Asset sichtbar |
| **Teilverkauf K1** (BTC) und **K2** (ETH, SOL) samt Status auf der Statusseite | **Muss** | Zielbild (4) — sie sind die **einzige** Führung der Zeile; wohin der Erlös geht (Rückkauf oder Entnahme), ist Ausgestaltung (Frage 10) |
| **Kapitulationsmarken** „k von n“ — Zählung **und** Mitschreiben ab Start | **Muss** | belegbar nur **vorwärts** (K45) — was nicht ab Start mitgeschrieben wird, fehlt im Beleg für immer; ohne den Beleg kann die Bestätigung (Teil (3)) nie geschärft werden. *Muss heißt vorsehen, nicht sperren* — die Rolle bleibt nach E-229 |
| **Vorbehalt je Hinweis** | **wie der Hinweis** | jeder Hinweis ist als *Hinweis mit Vorbehalt* entschieden (E-228, E-232–E-237; wörtlich *„in jeder Mail“* bei E-232/E-237) |
| **q-Stufen als Dollar-Grenzen** | **Soll** | Lesehilfe; die Regel arbeitet mit q, das Zielbild geht ohne |
| **Kanal** (Nachbau, *„fremd, im Nachhinein gesetzt“*) | **Soll** | von dir gewählt (*„KM6 und Kanal“*) und vom Auftrag (3) am deutlichsten gemeint — aber die Regel arbeitet ohne; ein Nachbau aus Kursen, **nachrechenbar**, solange 550 T / 1,5 / 2 unverändert bleiben (Siegel 07.12.), und am NB erst mit mehr als 500 T Kursgeschichte — ein späterer Bau verliert dann nichts. ⚠️ E-229 sieht den *„Stand im Kanal“* in der Wechselmail vor; bei Soll fehlt er dort anfangs |
| *nicht eingestuft:* Rückkauf · Entnahme (Ausstieg) · Ausgleich über die Raten und 70/20/10 | — | offen (Frage 10; E-240/E-241) |
| *nicht eingestuft:* Kryptophase und Makrolage | — | Phasenbild **aller** Zeilen (E-220) |

*Kann bleibt leer:* jeder Eintrag ist eine Wahl von dir — Kann hieße, eine Wahl herabzustufen. Am ehesten käme der Kanal infrage (Aufwand:
550 T Geschichte, am NB liegen 500 T, E-229).

*Möglichkeiten — eine Entscheidung: übernimmst du die Einstufung?* (was du merkst · Wirkung · Nachteil)
- **MS1 — wie vorgeschlagen** (*Empfehlung*). *Was du merkst:* nichts am Betrieb; P3 muss die ganze Zeile außer Dollar-Stufen und Kanal von
  Anfang an vorsehen. *Wirkung:* deckt alle vier Teile deines Zielbilds. *Nachteil:* fast alles ist Muss — die Unterscheidung trägt hier
  nur der kleine Soll-Rest; P3 wird für diese Zeile umfangreich.
- **MS2 — wie MS1, aber K1/K2 „Einstufung mit Frage 10“.** *Wirkung:* K1/K2 werden zusammen mit Rückkauf oder Entnahme eingestuft.
  *Nachteil:* deine Vorgabe „Führung je Bestand“ (E-85) hängt dann an einer späteren Frage, obwohl die Einstufung nicht von der
  Ausgestaltung abhängt.
- **MS3 — wie MS1, aber K1/K2 Soll.** *Wirkung:* Führung darf in der zweiten Ausbaustufe kommen; P3 kleiner. *Nachteil:* gegen E-85 und
  E-232 — sinngemäß hast du am 08.10. gesagt: der Einstieg allein ist nur ein Teil des Pakets, die Führung gehört dazu.
- **MS4 — wie MS1, aber die Kapitulationsmarken Soll, nur das Mitschreiben Muss.** *Wirkung:* der Beleg geht nicht verloren, die Anzeige
  kann später kommen. *Nachteil:* die Zählung fehlt anfangs in der Wechselmail; die Bestätigung selbst (dein *„wichtig“*) bleibt, sie steckt in der Sturz-Regel.
- **MS5 — schlank: nur Pause-Raten, Zusatzgeld und Bestand Muss**, alles andere Soll. *Wirkung:* kleinste Pflicht. *Nachteil:* Führung,
  Kapitulation und der Fakt je Asset — drei Teile deines Bildes — wären keine Pflicht.
- **MS6 — alles Muss** (dazu Dollar-Stufen und Kanal). *Wirkung:* die Wechselmail ist von Anfang an vollständig, wie E-229 sie
  beschreibt; dein Auftrag „Marken, Durchschnitte“ ist Pflicht. *Nachteil:* P3 noch größer; braucht am NB mehr als 500 T Kursgeschichte
  für den Kanal; die Soll-Stufe bleibt in dieser Zeile ungenutzt.
- **MS0 — alles zurückstellen bis Frage 10.** *Nachteil:* die **Einstufung** hängt nicht an Frage 10, nur die Ausgestaltung (Töpfe,
  Stufen/Bestätigung, Rückkauf/Entnahme) — die Einträge würden ohne Grund warten.

*Meine Empfehlung:* **MS1.** Der Maßstab ist dein Zielbild, und das hast du in vier Teilen selbst beschrieben; jeder Muss-Eintrag gehört
zu einem davon. Dass fast alles Muss wird, ist kein Fehler der Einstufung, sondern ehrlich: die Zeile ist **aus deinen Wahlen** gebaut.
*Wenn dir die vollständige Wechselmail ab Start wichtig ist:* **MS6**. *Wenn P3 kleiner beginnen soll:* **MS4** (nur die Anzeige der Marken verschoben, der Beleg bleibt) — nicht MS3, denn Führung je Bestand
ist eine stehende Vorgabe von dir.
Kein Betrag, keine Messung in P2 (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfung 11.12. eingearbeitet:* meine erste Fassung mischte drei Maßstäbe (Kern · gewählt · „geht auch ohne“) — jetzt einer:
*Zielbild ohne den Eintrag erfüllt?*; K1/K2 standen auf Soll wegen „Gegenstück fehlt“ — das ist Entscheidungsstand, nicht Rang, und galt
auch für Muss-Einträge; deine Vorgabe 08.10. „Führung je Bestand“ (E-85) fehlte; Bilanz stand auf Soll aus einem Heute-Grund; Kanal-
und Marken-Begründung ohne die Folge des Vorwärts-Belegs; „in jeder Mail“ nicht für jeden Hinweis wörtlich; MS0 falsch („hängen nicht an
Frage 10“); Rückkauf, Ausgleich, Entnahme und Stand des Sparplans fehlten; MS2 (mit Frage 10) und MS4 (Mitschreiben Muss) neu. *Nachprüfung 11.12.:* Zielbild (4) als Lesart über E-85, für den Kern belegt mit E-232/E-237; Auftrag „Marken, Durchschnitte“ dem Kanal und den Dollar-Stufen zugeordnet, Marken mit dem Vorwärts-Beleg begründet; Fakt je Asset und Bilanz einem Zielbild-Teil zugeordnet („sichtbar, nicht geregelt“); Kanal mit zwei Bedingungen; MS6 (alles Muss) ergänzt; „vorsehen, nicht sperren“.

#### 20 b, Nachfrage: ist „alles Muss“ (MS6) heute machbar und schon entscheidbar? (Prüfung 12.12.2026, gegengeprüft, nichts entschieden)

Nutzer 12.12.: *„Prüfe ob und wie ‚alles muss‘ aus aktueller sicht machbar sind und bereits jetzt entschieden werden können.
Datengrundlage-Messungen, Umsetzung in Applikation/Dashboard und eMail … ob das NB die Aufgaben stemmen kann.“*

**Kernsatz:** Alles ist mit freien Daten und kleinem Bau machbar, und das Notebook (NB) schafft es mit großem Abstand. Offen sind
**zwei Vorbedingungen**, die für MS1 und MS6 **gleich** gelten: **V1** die Nutzungsbedingungen der Coin-Metrics-Daten (MVRV) und **V2**
eine **lange Kursgeschichte am NB**, gerechnet auf derselben Vergleichsbasis wie die Messung. Heute läuft von der Zeile Spot Kern im
Betrieb **nichts** — kein q, keine Wechselmail; alles ist Bau in P3.

*Je Eintrag* (✔ machbar · ⚠ machbar mit Vorarbeit · ✗ heute nicht rechenbar):

| Eintrag | braucht | am NB heute | Stand |
|---|---|---|---|
| **q** (BTC-Klima; E-64, §27.13) — trägt Pause-Raten, bereithalten, K1, K2, Dollar-Stufen **und die Bestätigung** | MVRV-Perzentil, Rückgang/Schwankung, Kurs zum 1.400-Tage-Schnitt; Perzentile über die **eigene Geschichte ab 2013** | BTC täglich nur 500 Tage, stündlich ab 2023-09; **kein MVRV** (der alte Tagesabruf hängt an der stillgelegten Kette) | **✗** — auf 500 Tagen gar nicht rechenbar; braucht V1 + V2 |
| **Bestätigung** (Sturz ≤ −3 σ an einem Tag mit q des Vortags ≤ 0,20) | Sturzteil: 365 Tage Schwankung · **q** | Sturzteil ✔; q fehlt | **wie q** — damit auch „Zusatzgeld einsetzen“ |
| **Bestand je Asset** | Positionen | ✔ über die neue Bitpanda-Schnittstelle seit 16.09. (Schritt 61); 31.01.2027 trifft nur den alten Rückweg | ✔ — Hinweis: Schlüssel laut Bedingungen höchstens ein Jahr (§ 3.3), Überwachung K8 gebaut |
| **Fakt je Asset** | Hoch und Tief des Zyklus je Asset | BTC (Hoch 06.10.2025) und ETH (24.08.2025) knapp in 500 Tagen; **SOL-Hoch 19.01.2025 liegt schon außerhalb** | ⚠ — braucht V2 |
| **Kapitulationsmarken** + Mitschreiben | je Marke das Perzentil der **eigenen Geschichte** (§27.14): Umsatz = Umsatz / eigener 365-Tage-Median, Funding, Breite, Fear & Greed | Fear & Greed täglich, ab 2018 ✔ · Umsatz: auf 500 Tagen **nicht rechenbar** · Funding nur Symbolliste · **Breite über 398 statt 517 Symbole** | ⚠/✗ — braucht V2 **und** eine Breite auf derselben Symbolmenge wie die Messung |
| **Kanal** (550 Tage) | BTC täglich ≥ 550 Tage | 500 Tage | ⚠ (klein) — mit V2 erledigt |
| **Dollar-Stufen** | q umkehren | hängt an q | wie q |
| **Bilanz der Episoden** | Kurse + Regel, in Einheiten gegen DCA | ✔ | ✔ — leer bis zur ersten Prüfzeit-Episode |
| **Stand des Sparplans · K1/K2-Status** | Statusseite | ✔ besteht (`remote/status.py` über `agent/betriebslage.py`) | ✔ |
| **Mails** (Wechselmail, bereithalten, K1/K2) | Mailweg | ✔ besteht (REGEL0-, Season-Mail) | ✔ |

*V1 — Coin Metrics (MVRV).* Kostenfrei gibt es MVRV nur über die Coin Metrics Community API. Im Betrieb läuft Coin Metrics heute für
Börsenfluss und Umlauf (`externe_reihen`); **MVRV wird nicht abgerufen**. Geprüft 12.12.: robots.txt **fehlt** (404, also kein Verbot);
Coin Metrics gehört zu **Talos**, die Nutzungsbedingungen (Lizenz, Speichern, Abrufgrenze) liegen hinter einem Login — **ungeklärt**
(früher, soweit bekannt, CC BY-NC: nur nicht-kommerziell, mit Quellenangabe). Die Geschichte ab 2010 liegt am Desktop schon vor
(`coinmetrics.db`, 860 KB) und wäre einmalig kopierbar; V1 betrifft vor allem den **laufenden** Abruf und das Speichern.
*Auswege, falls die Bedingungen nicht passen:* Kursteile aus Binance-Tageskerzen ab 2017 → „wachsend“ beginnt 2017 statt 2013 =
**anderes q**, nach R-R11 erst reproduzieren; oder q ohne MVRV → **ändert E-64**. Beides wäre eine eigene Entscheidung.

*V2 — lange Geschichte, gleiche Vergleichsbasis.* Ein Perzentil sagt nur etwas im Vergleich zu seiner Geschichte. Rechnet der Betrieb
auf 500 Tagen und die Messung auf zehn Jahren, ist es ein **anderer Wert** — sinngemäß die stehende Regel *„Betrieb und Messung dieselbe
Grundgesamtheit“* (dort für die Symbolmenge; bei der **Breite** trifft sie wörtlich: 398 statt 517 Symbole). Darum:
- eine **eigene Datei** am NB mit langen Tagesreihen für BTC/ETH/SOL, Funding und die Markenreihen — **nicht** die Betriebskopie
  `messdaten.db` verlängern (das änderte deren Grundgesamtheit und verwischte die Marke `_nur_betrieb`; sonst mit
  `messe_grundgesamtheit.py` nachmessen);
- **dieselbe Kursquelle** wie in der Messung (Coin Metrics `PriceUSD`) oder die Abweichung zu Binance ausweisen — betrifft σ, Kanal,
  Dollar-Stufen;
- das **Mitschreiben** der Marken ab Start ist nur dann ein Beleg, wenn es von Tag 1 an **gleich gerechnet** wird wie in der Messung.

*Weitere Bauanforderungen, die beim Prüfen auffielen:*
- **Startzustand K1/K2:** „scharf“ und „Zyklushoch von q“ müssen beim Start aus der q-Geschichte seit der letzten Zone rekonstruiert
  werden. Im ETF-Markt lag q laut §27.13 b nie über 0,90 — K1 kann im laufenden Zyklus womöglich nie scharf werden.
- **Quellenangabe:** Fear & Greed verlangt sie („alternative.me“) — in Mail **und** Statusseite; Coin Metrics wohl ebenso (V1).
- **Ausfall des NB am Tag des seltenen Ereignisses:** die Regel arbeitet mit Tagesdaten und „q des Vortags“, ist also nachrechenbar.
  Muster: Fortsetzen ab dem letzten Stand wie `regel0_nachlader`, dazu `misfire_grace_time`/`coalesce` im Scheduler.

*Datengrundlage für die Messungen (P3):* am **Desktop** vorhanden — `coinmetrics.db` (BTC-Kurs und MVRV ab 2010), Messbasis samt
eingestellter Werte, Funding-, Kurs- und Stundenreihen. Die Messungen hängen nicht an Muss; ehrliche Grenze bleibt: wenige Ereignisse,
„Signal (Ereignis)“ belegt nur die Richtung (E-242).

*Kann das NB das tragen?* **Ja.** Das NB (i5-4300U, 8 GB, kein lokales LLM) rechnet schon stündlich über 537 Assets
(`regel0_nachlader`) und täglich die Betriebskopie. Die Zeile Spot Kern ist **drei Assets, einmal am Tag**: eine Handvoll Abrufe,
Sekunden Rechenzeit, wenige MB. Das Risiko ist die **Verfügbarkeit**, nicht die Leistung (siehe Nachholen).

*Applikation/Dashboard:* nach deiner Regel *„Information nie nur in die GUI“* tragen **Mail und Statusseite** die Zeile; die
tkinter-Oberfläche ist dafür nicht nötig; das Dashboard der Zukunft (Mobile App, 29.11.) ist eine eigene Frage.

*Antwort auf deine Frage:*
- **Machbar:** ja **unter V1** (sonst eigene Entscheidung zu q) und **mit V2**. Kein Eintrag ist an der Leistung des NB begrenzt.
- **Schon entscheidbar:** ja, **als Anforderung** — V1 und V2 betreffen MS1 und MS6 gleich und ändern die Einstufung nicht.

*Meine Empfehlung ändert sich — von MS1 auf* **MS6 (alles Muss)**, *ausdrücklich als Änderung gegenüber 20 b:* (a) 20 b selbst ordnet
deinen Auftrag *„die wichtigsten Marken, Durchschnitte, etc. berücksichtigen“* dem Zielbild-Teil (3) zu — und zwar gerade Dollar-Stufen
und Kanal; nach dem eigenen Maßstab „Zielbild ohne den Eintrag erfüllt?“ sind sie damit Muss. (b) Der Soll-Grund aus 20 b („am NB erst
mit mehr als 500 Tagen“) fällt weg, weil V2 die lange Reihe ohnehin bringen muss. **Muss heißt nicht Vertrauen:** der Kanal bleibt
*„fremd, im Nachhinein gesetzt“* und Messkandidat (K44), die Kapitulationsmarken *sperren nichts* (E-229). Und das **wirkliche** Risiko
der Zeile ist nicht Muss oder Soll, sondern **q** — daran hängen acht Einträge samt Bestätigung. V1 und V2 gehören an den **Anfang** von P3.

*Gegenprüfung 12.12. eingearbeitet:* Bestätigung hängt an q (erste Fassung: ✔); Kapitulationsmarken auf 500 Tagen nicht rechenbar,
Breite 398 statt 517 Symbole (erste Fassung: ✔); SOL-Zyklushoch schon außerhalb; MVRV wird im Betrieb **nicht** abgerufen; Bestand
kommt seit Schritt 61, nicht aus E-207; q auf 500 Tagen gar nicht rechenbar; Grundgesamtheit „sinngemäß“; Wechsel MS1 → MS6 nach dem
20-b-Maßstab begründet statt mit Aufwand; „machbar“ an V1 gebunden; Nachhol-Muster berichtigt; Startzustand K1/K2, Kursquelle,
Betriebskopie nicht verlängern, Quellenangabe auf der Statusseite ergänzt.

**Entschieden 12.12.2026 (20 b):** *„MS6 alles Muss“* → **E-245** (Vorbedingungen V1/V2 für P3 als Folgerung).

#### 20 c — wann darf „Zusatzgeld bereithalten“ wieder kommen? (Vorlage 12.12.2026, gegengeprüft; entschieden 12.12.: EP6 → E-246)

*In Klartext:* „Zusatzgeld bereithalten“ kommt, wenn BTC **in die Zone** fällt (Klima q ≤ 0,20), und zwar **einmal je Episode**
(E-234); E-235 legt *höchstens eine Mail je Zonenepisode* fest. q pendelt aber um die Grenze: seit 2015 gab es **35 Eintritte** in die
Zone, 16 davon weit weg von jedem Boden. Es braucht also eine Regel, **wann eine neue Episode beginnt** — d. h. wann der Hinweis
**wieder** kommen darf. E-234 hat dafür gesetzt: *„neue Episode nach mehr als 30 T außerhalb der Zone — das ist die Zählkonvention der
Beschreibung §27.14, beim Füllen der Zellen zu bestätigen“*. Das ist diese Frage.

*Was sie nicht regelt:* wann das bereitgehaltene Geld **wieder frei** ist (Ende von „bereit“) und ob „einsetzen“ einmal je Episode oder
bei jeder Bestätigung kommt — beides Frage 10. *„Episode“ heißt hier nur die **Zonen-Episode** für „bereithalten“* — nicht die 6 Episoden
der Bodenregel (§27.18) und nicht die Pause-Episoden des Sparplans (deren Regel ist offen; *Lesart:* nach ihnen zählt die Bilanz, E-243).

*Beschreibung auf den bekannten Daten* (BTC ab 2015, q wie §27.14, Daten bis 04.10.2026; nach mindestens acht Blicken auf dieselben
Zyklen — **Beschreibung, keine Messung**, E-63/E-216). „Ohne Boden“ = Beginn weit weg von jedem Boden oder Zwischentief (nicht im
Fenster 180 Tage davor bis 90 Tage danach):

| Regel: neue Episode, wenn … | Episoden | ohne Boden | Beginn |
|---|---|---|---|
| jeder Eintritt | 35 | 16 | — |
| mehr als 7 / 14 Tage außerhalb | 12 / 9 | 4 / 3 | bei 7 T dazu 2015-08, 2019-04, 2022-06, 2026-03 |
| **mehr als 30 Tage außerhalb** (Setzung E-234; = §27.14) | **8** | **2** | 2015-01 · 2018-11 · 2020-03 · 2022-05 · **2023-05** · **2023-08** · 2026-02 · 2026-06 |
| mehr als 60 / 90 / 180 Tage | 5 | 0 | 2015-01 · 2018-11 · 2020-03 · 2022-05 · 2026-02 |
| mehr als 365 Tage | 4 | 0 | ohne 2020-03 |
| **q dazwischen über 0,50** (gleich für 0,35 bis 0,70) | 5 | 0 | wie 60 T |
| q dazwischen über 0,30 | 6 | 0 | dazu 2026-06 |
| q dazwischen über 0,90 (wie K1) | 3 | 0 | 2020-03 verschmilzt mit 2018-11, 2026 mit 2022 |
| q über 0,50 — oder Wiedereintritt nach einer Bestätigung (ab 1 Tag außerhalb) | 9 | 3 (2015-08, 2015-10, 2023-05) | dazu 2015-08, 2015-10, 2020-03-22, 2023-05 |
| dasselbe, Wiedereintritt erst nach mehr als 30 Tagen | 6 | 1 (2023-05) | dazu 2023-05 |

*Was die Zahlen zeigen:*
- Die Wiederholungen bei 30 T sind **Rückkehren in die Zone, nachdem q kaum gestiegen war** (dazwischen höchstens 0,28–0,32). 2023-05 hing
  am Zufall der Tageszahl: 57 Tage Abstand — bei 30 T ein neuer Hinweis, bei 60 T keiner.
- **2026-06 ist kein Fehlhinweis:** dort kam die einzige Bestätigung des Jahres (05./06.06.). Ob dann ein zweites „bereithalten“ nötig
  war, hängt daran, ob das Geld aus 2026-02 noch bereitlag — Frage 10.
- **Zeit- und Lageregel trennen die Daten nicht** (60–180 T und „q über 0,50“ ergeben dieselben 5). Die Wahl ist eine **Frage des
  Begriffs**, nicht der Zahlen. Den einzigen Abstand zur Grenze liefert **ein** Fall (2019→2020: q stieg bis 0,72; 316 Tage zwischen den Zonen).
- ⚠️ Die **Regeltypen** (Lage statt Zeit, „nach einer Bestätigung“) werden nach dem Blick auf diese Daten vorgelegt; nur die Zahl 0,50
  (Mitte der Skala) ist nicht aus der Tabelle gewählt.
- **Prüfmaßstab** für „bereithalten“ sind die **Fehlhinweise** (E-242) — die Spalte „ohne Boden“ ist ihr Rückblick-Gegenstück.
- **Der teure Fall** ist „einsetzen“, nachdem das bereitgehaltene Geld schon verbraucht war: 2022 kam die erste Bestätigung am 13.06., der
  Boden erst am 09.11. — **innerhalb derselben Zone**. Keine Episodenregel kann das abdecken, weil dazwischen kein neuer Eintritt liegt.

*Möglichkeiten* (was du merkst · Wirkung · Nachteil):
- **EP1 — 30 Tage bestätigen** (wie gesetzt). *Was du merkst:* ein neuer Hinweis, wenn q mehr als 30 Tage über 0,20 war. *Wirkung:*
  einfach; deckt sich mit §27.14 und den Zahlen in E-235 (8 Episoden, ≈ 0,7 je Jahr). *Nachteil:* 2 Fehlhinweise auf den bekannten Daten
  (2023); ob ein Hinweis kommt, hängt an einer Tageszahl; der teure Fall bleibt offen.
- **EP2 — 90 Tage.** *Wirkung:* 5 Episoden, 0 Fehlhinweise. *Nachteil:* ein neuer Absturz binnen 90 Tagen nach einer Zone bekäme keinen
  Hinweis — auf den bekannten Daten nicht eingetreten (316 Tage Abstand); der teure Fall bleibt offen.
- **EP3 — Lage statt Zeit: neue Episode erst, wenn q dazwischen über 0,50 war** (nach einem deutlichen Anstieg). *Wirkung:* 5 Episoden,
  0 Fehlhinweise; gleicher Aufbau wie K1/K2 (*„wieder scharf“* = wieder bereit, einen Hinweis zu geben); keine Tageszahl. *Nachteil:* ein
  neuer Absturz nach **schwacher** Erholung (q bleibt unter 0,50) bekäme keinen Hinweis; der teure Fall bleibt offen. E-234 hatte „je
  Episode“ *statt* einer Regel wie K1 (q über 0,90) gewählt und festgehalten, eine mildere Bedingung sei *„damit nicht widerlegt“*.
- **EP6 — EP3, und der Zusatz „einsetzen“ der Wechselmail erinnert ans Nachfüllen** („das bereitgehaltene Geld ggf. nachfüllen — die
  Zone gilt weiter“). *Was du merkst:* wie EP3, dazu bei jeder Bestätigung der Satz zum Nachfüllen. *Wirkung:* deckt den teuren Fall
  **auch innerhalb der Zone** (2022: zwischen 13.06. und 09.11.); **keine** zusätzliche Mail, keine neuen Fehlhinweise, die Ausnahmen aus
  E-235 bleiben. *Nachteil:* ob die Erinnerung bei **jeder** Bestätigung kommt, hängt an Frage 10 („einsetzen“ einmal je Episode oder
  bei jeder Bestätigung) — kommt „einsetzen“ nur einmal, braucht der Satz einen eigenen Anlass; das System weiß nicht, ob du das Geld
  wirklich eingesetzt hast (nur über deinen Eintrag, E-233).
- **EP5 — EP3, und zusätzlich ein neues „bereithalten“ beim Wiedereintritt nach einer Bestätigung.** *Wirkung:* 9 Episoden.
  *Nachteil:* **3 Fehlhinweise** — mehr als jede Zeit- oder Lageregel ab 30 Tagen (2 bzw. 0); 2020-03-22 kam 10 Tage nach dem ersten
  Hinweis mitten im selben Absturz; den teuren Fall 2022 deckt es **nicht** (kein Wiedereintritt). Mit „Wiedereintritt erst nach mehr als
  30 Tagen“: 6 Episoden, 1 Fehlhinweis, 2022 ebenso nicht gedeckt.
- **EP4 — EP3 mit Ersatzregel: oder mehr als 180 Tage vergangen.** *Wirkung:* deckt einen flachen Markt ab, in dem q nie über 0,50
  kommt. *Nachteil:* wieder eine Tageszahl, wenn auch als Ausnahme; auf den bekannten Daten gleich EP3.
- **EP0 — offenlassen bis Frage 10.** *Wirkung:* Beginn und Ende von „bereit“ in **einer** Frage — sie hängen zusammen. *Nachteil:*
  die Zählung bleibt bis dahin die Setzung 30 Tage.

*Meine Empfehlung:* **EP6.** Die Episodenregel selbst wird am besten an der **Lage** festgemacht (EP3): ein Hinweis je deutlichem
Abschwung, keiner, wenn q nur um die Grenze pendelt — auf den bekannten Daten ohne Fehlhinweis, und Fehlhinweise sind der Prüfmaßstab.
Den Fall, um den es dir mit *„Wichtig ist, dass Fiat auf der Börse ist falls der Fall eintritt“* geht — Geld schon eingesetzt, der
Boden kommt erst später —, kann **keine** Episodenregel abdecken, weil er innerhalb der Zone liegt; er gehört in den Zusatz „einsetzen“,
der dann ohnehin geschrieben wird. So kommt keine Mail ohne Handlung dazu. *Meine erste Empfehlung EP5 halte ich nicht:* sie bringt mehr
Fehlhinweise und deckt 2022 gerade nicht. *Wenn dir die einfachste Regel lieber ist:* **EP1**. Vorwärts entscheiden die
Prüfzeit-Ereignisse (E-200, E-242).

*Wechselwirkungen, die beim Bau zu klären sind (nicht Teil dieser Frage):* K2 wird *„wieder scharf nach einer Zone“*, K1 *„nach Zone und
erneutem q über 0,90“* — ob ein kurzer Pendeltag schon „eine Zone“ ist, sollte dieselbe Episodenregel beantworten; ebenso, falls Frage 10 den Zoneneintritt zum Sparplan-Wechsel
macht (E-235); die Paar-Nullwelt aus E-243 braucht eine Episodendefinition; die Zahlen in E-235 (8 Episoden, 3 von 8 Fehlhinweise)
ändern sich mit der Wahl.
Kein Betrag, keine Messung in P2 (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfung 12.12. eingearbeitet:* „jeder Eintritt“ war 925 (Zonentage) statt 35 Eintritte; Spanne 0,28–0,32; unempfindlich 0,35–0,70,
365 T und 0,90 ergänzt; „verworfen/ausdrücklich offengelassen“ an E-234 angeglichen; Regel 1 nicht gegen EP1 gewendet; EP2-Einwand als
„nicht eingetreten“; EP3 mit demselben Risiko und „einsetzen ohne bereithalten“; 2026-06 kein Fehlhinweis; EP5 (nach Bestätigung) neu;
drei Bedeutungen von „Episode“ getrennt; E-235 und Wechselwirkungen ergänzt. Zahlen unabhängig nachgerechnet. *Nachprüfung 12.12.:*
Empfehlung EP5 zurückgenommen (3 Fehlhinweise, deckt den teuren Fall 2022 nicht — er liegt innerhalb der Zone) → **EP6** (Erinnerung im
Zusatz „einsetzen“); Prüfmaßstab Fehlhinweise ausdrücklich; Bedingung „ab 1 Tag“ und 30-T-Variante; 0,90-Zeile; K1 in den Wechselwirkungen.

**Entschieden 12.12.2026 (20 c):** *„EP6 Lage + Nachfüllen“* → **E-246**. Damit sind die **Fragen des Füllens der Zeile Spot Kern** entschieden (Ziel-Stufe E-244, Muss/Soll/Kann E-245, Episodenregel E-246). Offen bleiben Frage 10 (Rückkauf, Entnahme/Ausstieg, Ende von „bereit“, Töpfe, Prüfmaßstab K1/K2) und die Punkte aus Teil B (Pause-/Wiederaufnahme-Regel samt Marktphase, Ausgleich und 70/20/10, Bandzahlen, E-224, Zeitfrage je Asset, Messanlage, Ort der Leistungsliste).

### 27.21 N, Zellen füllen — Zeile Hebel Long (Vorlage 12.12.2026, zweimal gegengeprüft; 21 a entschieden: ZH1 → E-247; 21 b entschieden: AG5 → E-248; 21 c entschieden: MH1 → E-249)

*In Klartext:* Das Raster ist dasselbe wie in §27.20: Zeilen = Strategien (E-221/E-222), Spalten **Meiden · Einstieg · Führung · Ausstieg**
(E-224), je Zelle fünf Angaben (E-223). **Anders als bei Spot Kern** ist für Hebel Long kaum **Inhalt** entschieden. Der einzige laufende
Auslöser ist REGEL0. Er ist **nicht robust**, sein Vorsprung ist nicht belegt (E-139/E-140), und er wird im Grundsatz **wieder vorgelegt**
(E-199; Punkt R nach N). Was die Zeile **später** auslöst, entscheiden K (Auswahl), R und der Grundsatz. Das Füllen setzt hier darum vor allem
den **Rahmen**: welches Ziel jede Spalte hat und was das neue System von Anfang an können muss. **Teil A** trägt zusammen, was entschieden ist
und heute läuft (nichts Neues). **Teil B** sind die Fragen des Füllens, eine nach der anderen.

*Legende:* **Messnorm** = Messstandard im Code (`messnorm`: Block max(15 T, 3 × H), < 20 Blöcke KEIN BEFUND, Nullpunkt aus Nullwelten) ·
**Messfenster H** = Zeitraum, auf dem eine Hebel-Regel gemessen wird, je Regel vorab, Vorgabe 24 h, höchstens 5 T; eine Ereignis- oder Meide-Regel darf ein längeres, vorab festgelegtes Fenster haben (E-225) · **ATR-Stufe** =
Hebelstufe aus der eigenen Schwankung des Assets gegen die Liquidation binnen der Haltedauer (Modell K6, 2.681) · **H15** = Hebelführung echter
Positionen mit Liquidationswarnung (E-88/E-92) · **Prüfzeit** = Daten ab 01.12.2026, nur für den einen bestätigenden Test (E-200) ·
**TN / NE / NIE** = trägt nicht / nicht entscheidbar / nie gemessen.

#### Teil A — die Zeile, wie sie entschieden ist und heute läuft

*Für die ganze Zeile:*
- **Assetklasse:** **Kern BTC/ETH/SOL · Altcoins gepoolt** (E-222). Darunter ist H/M/S als **W-XIV** vorgemerkt (E-191). Der Kern ist für
  REGEL0/Hebel zugelassen und abgesichert, mit Rückfrage und Warnzeile, ohne harte Sperre (E-167). Gerechnet wird nur für Assets mit
  eingeschaltetem **Hebel-Schalter**. Dieser Schalter bleibt dein Mittel, jederzeit und umkehrbar (E-45, E-199).
- **Marktphase:** beim Hebel füllen **Tageszustand und Ereignisse** die Zelle, auch Makro-Termine FOMC/CPI. Kryptophase und Makrolage
  stehen nur als **Information** daneben (E-220; E-133, E-151, E-170 F-B: *kein Deckel aus Markt oder Makro*). Eine Regelwahl aus der
  langsamen Lage **hängt an F** (E-219).
- **Prüfmaßstab:** die **Messnorm** mit dem **Messfenster je Regel** (E-223, E-225); der Ereignis-Maßstab gilt nur für Spot Kern (E-242).
  ⚠️ **Grenzen:** die Messnorm zählt **Blöcke**, nicht Einstiege. Gepoolte Einstiegsregeln auf den Entwicklungsdaten erreichen sie, der
  **Kern BTC/ETH/SOL zusammen** auf 24 h ebenfalls (276 Einstiege, MDE 0,62 Pp, E-145; *die Landkarte §10 schreibt dort „24 h KEIN BEFUND
  (E-145)“ — nach E-145 gilt KEIN BEFUND erst für 30 T*). Nicht nachweisbar ist **BTC allein**, mit rund 30 Signalen im Jahr (2.701). Seltene
  Ereignis- und Risikoregeln erreichen die Messnorm vielleicht nicht: rund 60–100 Termine seit 2023 (§13, §20.2 K42) bei geringer Auflösung,
  §20.2 K4 mit wenigen Fällen. REGEL0-nahe Regeln sind auf
  der Prüfzeit **nicht blind** (E-200). Ein bestätigender Test auf der Prüfzeit ist frühestens nach rund 300 Tagen möglich (§20.6). Statt einer Wartefrist gilt Bewährung, eine Zwischenbilanz ist Mitte 2027 möglich (E-200 B).
- **Neue Information als Bedingung:** neue **Einstiegs**messungen nur bei neuer Information (E-156). Der Regel-Katalog nimmt keine alten
  Kandidaten ohne ausdrückliche Änderung von E-156 auf, genannt sind **O13** (Fortsetzung als Einstiegstyp, Positionsführung und Ausstieg
  echter Positionen, E-42/E-43) und Kern-Short (E-170 F-C). E-156 entwickelt nur die **bestehende** Führung weiter: *„Weiterentwickelt wird, was
  trägt: Führung (B1/B3/B4, H15) …“*. ⚠️ **Offen:** ob W-XII und W-IV (E-189/E-196) als ausdrückliche Änderung im Sinne von F-C gelten.
- **Haltedauer:** aus dem **Ausstieg der Regel**. REGEL0 hat 24 h Messfenster und 24 h Haltedauer. Länger halten heißt eine eigene ATR-Stufe
  für die Haltedauer. Die **Liquidationsgrenze der ATR-Stufe** ist Schutz und **Teil der Regel** (E-225).
- **ausführbar:** **ja, durch dich**, als Long mit Hebel bei Bitpanda (Margin). Das System rechnet und meldet nur und erteilt keinen Auftrag (P-7, Spezifikation „advisory-only“).
  Die Hebelstufen je Asset bei Bitpanda liegen nicht als Daten vor; die Mail nennt die REGEL0-Stufe mit dem Hinweis, das Angebot zu prüfen
  (E-46 D2). *Fakt, kein Urteil.*
- **Richtungsschalter** (E-222): `hebel_richtung_modus`, heute `nur_long`, **ohne Wirkung** auf REGEL0. Seine Stufe M/S/K ist offen (E-223).
  *Vorschlag:* in der Zeile **Hebel Short** setzen, dort hat er Wirkung.

*Was heute läuft (Betrieb unverändert, E-199):*

| Spalte | Eintrag heute | Auslöser · Ort | Quelle |
|---|---|---|---|
| **Meiden** | *nichts im Betrieb.* `oi_aenderung` war Sperre im **alten** Weg (stillgelegt, E-164) | — | E-224 |
| **Einstieg** | **REGEL0-Signal**: rsi-Ersteintritt, Ruhe 48 h, Einstieg 1 h später, ATR-Stufe, Markpreis | Stundenlauf, nur bei eingeschaltetem Hebel-Schalter · **Signalmail** mit Vorbehalt *„nicht robust“* (E-159), Preisabgleich Bitpanda/Binance (E-47), Chart, Lagebild Gesamtmarkt, Termin (O52), Hinweis auf eine Spot-Mail der **alten** Kette zum selben Asset (E-56; seit E-164 faktisch leer) · **Korrekturmail**, wenn die endgültige Stufe abweicht (E-46 D1) · ohne LLM-Prüfblock (E-202) und ohne Ankündigungs-Fakt (E-203), je ab dem NB-Pull danach | E-36, E-37, E-46, E-139, E-140, E-159, E-199 |
| Einstieg | **Positionsgröße** in der Signalmail: gleicher Positionswert 1.500 €, Einsatz 300–800 € aus der Stufe, **Richtwert 4 gleichzeitig** ohne Sperre. Die **Werte** sind deine Sache, die **Rechnung** ist eine Leistung | `regel0_betrieb.yaml` | E-44 |
| **Führung** | **H15 Liquidationswarnung**: LIQUIDATION NAHE (15/10/5 %), LIQUIDATION ERREICHT, KURS FEHLT; Finanzierung in EUR als Information; *„seit n h offen (Regel 24 h)“* | gegen die Bitpanda-Wallets (E-115/E-116) · **eigene Mail** (Ausnahme vom Ausgabeort, E-248) + Statusseite | E-88, E-92, E-115, E-123 E3 |
| Führung | *Plan-Führung* SCHLIESSEN · HEBEL SENKEN · STOP NACHZIEHEN. Sie **greift bei REGEL0-Trades nicht**, denn sie braucht ein Hebelsignal der alten Rollen-Kette mit Stop und Ziel. E-163: *„Die REGEL0 hat keinen Stop und kein Ziel; ihre 24-h-Regel führt H15 schon über `haltedauer_text` (E3). Es fehlt nichts.“* | — | E-36, E-163, Code `agent/hebelfuehrung.py` |
| Führung | **72-h-Erinnerung**: einmal, wenn die Position 72 h nach dem Einstieg noch offen ist, mit dem Text *„schließen oder bewusst weiter halten“*. Sie kommt nur nach verschickter erster Erinnerung und entfällt, wenn die Position schon vor dem Signal offen war | eigene Mail | E-123 E2 |
| **Ausstieg** | **24-h-Erinnerung „Ausstieg fällig“**: nur bei offener Long-Position in diesem Asset; ist der Stand unbekannt, geht sie mit Vermerk; Fakt aus §23.68 | eigene Mail | E-43, E-55, E-123 E1 |

*Begleitende Information (bei der Mail, die sie trägt, oder auf der Statusseite):* **Messstand im Betrieb** (E-120, E-170 F-A) · **Deine
Hebel-Trades** in EUR **zum Schlusskurs**, nie „realisiert“ (E-121) · **Vorbehalt „nicht robust“** in der Signalmail, Reihenbeginn je Asset in der Diagnose (E-159) ·
**Lagebild Gesamtmarkt** mit Makro-Lage und DVOL, dazu **Termine** FOMC/CPI (E-114, E-161, O52) · **Kern-Lücke** rot auf der Statusseite (E-167).

*Was gemessen ist — je Spalte (Landkarte §10, nachgezogen):*

| Spalte | Kern BTC/ETH/SOL | gepoolt |
|---|---|---|
| Meiden | NIE | `oi_aenderung`: registriert auf `bewegung_r` **H20 = 20 Handelstage**, auf H5 TN; auf `barriere` im Richtungskanal H1–H5 T **trägt** (D3); auf der 24-h-Stundengeometrie **ohne Befund** (2.665); als Querschnitts-Fünftel beim Hebel **nahe an Regel 3** · funding Vortag ≥ P95 als Sperre: Befund, **nicht registriert** (2.665/2.666) |
| Einstieg | BTC allein NE (2.701) · Kern zusammen auf 24 h messbar (E-145), als Einstieg eigens **NIE** | TN: REGEL0 nicht robust (E-139), M1 0/9 (E-173), G7 inkl. finalem LLM (E-213; S2/S4 nie gegen Kurse), Tor 1 (E-181), W-VIII (E-184), W-II · NE: Marktfilter (E-133) · Vorprüfung NEIN: Regime kurz als **Gewicht** für REGEL0 (E-117) |
| Führung | TN: länger halten (E-146) · NE: Regime-Hebel (E-151) | TN: nachgezogener Stop 0/4 (2.702), Haltedauer nach Trend/Extrem (E-165 H-1b/H-1c), Größe nach ATR nicht trennbar (E-158) · F: über 24 h kostet 0,3–0,4 %/T (E-123, §23.68) |
| Ausstieg | NIE eigens | TN einzeln: Ziel +3/+5 % schlechter als ohne (2.690), fester Stop ≈ 0 (§23.68) · **Ziel und Stop gepaart: NIE** (W-XII) |

**Auf der Hebel-Geometrie (24 h) hat bisher nur der Schutz getragen**, nämlich die ATR-Stufe (2.681). Daneben trägt `oi_aenderung` als Sperre auf
längeren Fenstern (H20, `barriere` H1–H5), nicht auf 24 h. Sie wird **am Einstieg** gesetzt und ist nach E-225 Teil
der Regel. Die Landkarte §10 führt sie noch unter „Führung“, das ist vor E-225 entstanden. Ein **Ertrags**vorteil hat in keiner Spalte getragen
(E-165 Zwischenfazit, *nicht* als Richtung festgeschrieben).

*Vorgemerkt für diese Zeile (ungemessen). Die W-Wege liegen im **Rückstand des künftigen Systems**, nicht im Grundsatz (E-206, E-216). Die
K-Ideen werden in **K** ausgewählt:*

| Spalte | Weg / Idee | Quelle |
|---|---|---|
| Meiden | K8 Launchpool/HODLer/Megadrop (Angebotsdruck) · K2 OI-Aufbau mit hohem Premium · K3/K4 Funding am Deckel, Intervall umgestellt · K38/K39 Kurs × OI, Bargeld oder Hebel · K7 Größe je Abschluss | §20.2 F2–F5 |
| Einstieg | Familie **F3 Hebel-Aufbau** (§20.6 Bedarf 5: *„je Strang die Nr. 1 zuerst (F3 Hebel …)“* — ein Vorschlag, kein Entscheid, §27.2 K), darin K1 OI-Einbruch mit Kursrutsch, K38/K39 · K6 Absorption · K11 Wallet-Sperre · K23 Paarrückkehr · K33 Wochenend-Schocks (§20.2 ohne Phase, *Zuordnung von mir*) · **W-XVI** Vorwärtsprotokoll Liquidationen (E-195) · G7-Hinweise 0c und S7 < 24 h als Eingang für K (E-213, §27.2) · REGEL0-Spur „marktweite Tage“ (R, nur als Voranalyse) | §20.2, E-195, E-199 |
| Führung | **W-IV Risikobremse**: Stufe senken oder schließen an ungünstigen schnellen Zuständen und an Terminen, Zielgröße **Risiko**. Eine Messung ist ohne Änderung von F-B zulässig, die **Anwendung** bräuchte sie. Aussicht „gemischt“ (E-196). „Hebelstufe senken“ kann schon am Einstieg greifen; W-IV hier unter Führung ist *Lesart*. §20.6 Bedarf 4 schlägt vor, W-IV hoch zu gewichten (Vorschlag) · K42 Reaktion an FOMC/CPI | E-196, §20.2 |
| Ausstieg | **W-XII** Ziel und Stop gepaart (E-189) · K2/K3/K4 (auch Ausstieg) · §20.2 K5 Funding-Abrechnungsstunde · K11 · *W-XV:* die Punkte 1–3 sind laut §13 **Spot**-Ausstiege, Punkt 4 (Hebel vor CPI/FOMC) ging in W-IV auf. Zum Hebel gehört W-XV nur über E-199 Ast (b) | E-189, E-192, E-196 |
| Klasse | **W-XIV** Hebel je Altcoin-Klasse H/M/S | E-191 |

#### Teil B — was das Füllen selbst entscheidet (eine Frage nach der anderen)

- **21 a — Ziel-Stufe je Spalte** (jetzt, unten).
- **21 b — Ausnahmen vom Ausgabeort.** Nach E-223 erscheinen Bewertung und Information **nie als eigene Mail**. Als eigene Mails laufen aber
  die **H15-Liquidationswarnung** und die **72-h-Erinnerung**. Ihre Stufe ist *Folgerung:* **Information**: sie beschreiben die Gegenwart
  (Abstand zur Liquidation; *„ein anderer Handel als der gemessene“*) und sagen nichts über das, was kommt; H15 ist Schutz nach RM-11 *(berichtigt in der
  Vorlage 21 b unten: der Inhalt der 72-h-Erinnerung ist zum Teil Rückblick-Statistik, nach E-223 Bewertung)*. Die
  **24-h-Erinnerung** und die **Korrekturmail** gehören dagegen zur Regel bzw. zur Signalmail und haben deren Stufe → mit der Signalmail zu R.
  Für Spot Kern sind solche Ausnahmen entschieden (E-228, E-232, E-235, E-237), für Hebel Long noch keine. Die **Signalmail** selbst gehört
  nicht hierher, sondern zu R (unten).
- **21 c — Muss / Soll / Kann je Eintrag** (Teil A und die vorgemerkten Plätze, auch die Rechnung der Positionsgröße).
- *Nicht hier (offen, mit Ort):* **wie REGEL0 in der Liste steht.** Nach E-223 ist die Heute-Stufe nur dort „Signal“, wo es nach Messnorm
  trägt, E-139 sagt „nicht robust“. Dagegen läuft der Betrieb unverändert als Signalmail (E-199). Das gehört zu **R** (Wiedervorlage, nach N).
  Weiter offen: welche Regeln die Spalten füllen (**K** und Grundsatz) · Regelwahl aus der langsamen Lage (**F**) · ob W-XII/W-IV O13 im Sinne von
  F-C berühren · Richtungsschalter (Zeile **Hebel Short**) · Positionsgröße und Richtwert als **Werte** bleiben deine Sache (E-44) · wo die
  fertige Liste steht (Abschluss von N).

#### 21 a — welches Ziel hat jede Spalte der Zeile Hebel Long?

*Was feststeht:* E-223 lässt „Signal“ als **Ziel** zu, auch wenn heute nichts trägt. Deine Vorgabe vom 24.11.: *„…kann ich nicht sagen
das System wird ohne Signale auskommen“* (Signale bleiben Ziel, je Strategie × Phase × Assetklasse). **Ziel** heißt: die Zelle **darf** Signal
werden, sobald eine Regel dort nach Messnorm trägt. **Heute** ändert sich nichts. Die Wahl gilt für **beide Klassen** (Kern und gepoolt). Trägt
eine Regel nur in einer Klasse, ist das ihr Geltungsbereich im Prüfmaßstab.

*Zuordnung, die ich gesetzt habe (Lesart, zur Kenntnis; ein Einspruch dagegen wäre eine eigene Frage):* sinngemäß nach E-243 (dort für Spot Kern
entschieden) hängt die Stufe an der **Regel**, nach E-225 gehören Haltedauer und Liquidationsgrenze der ATR-Stufe zur Regel. Ein Ausstieg, der **Teil der Einstiegsregel** ist, wird mit ihr gemessen und trägt ihre Stufe, etwa REGEL0 nach
24 h mit ihrer ATR-Stufe. Eine **eigene** Ziel-Stufe braucht eine Spalte nur für Regeln, die **für sich** wirken: eine Sperre vor dem Einstieg
(Meiden), eine Führungsregel an einer offenen Position (W-IV), einen Ausstieg aus einem Zustand oder Ereignis (K2–K5). **Offen bleibt**, ob
**W-XII** (Ziel/Stop gepaart) Teil einer Einstiegsregel ist oder eigener Ausstieg gegen den 24-h-Ausstieg. Das entscheidet ihr Messplan.
**Wie** gemessen wird (Vorabfestlegung, Arme mit Zufalls-/Nullwelt nach E-165, Zielgröße Ertrag brutto oder Risiko), legt der Messplan der
jeweiligen Regel fest, nicht diese Frage. Die **H15-Liquidationswarnung** ist nicht Teil dieser Frage (21 b).

*Möglichkeiten* (was du merkst · Wirkung · Nachteil):
- **ZH1 — Ziel „Signal“ in allen vier Spalten** (Messnorm, Messfenster je Regel). *Was du merkst:* heute nichts. *Wirkung:* jeder vorgemerkte
  Weg kann Signal werden, **wenn** er trägt **und** seine Bedingungen erfüllt sind: F-B-Änderung für die Anwendung von W-IV, neue Information
  (E-156/F-C), Regel 3 (z. B. bei `oi_aenderung` als Querschnitts-Fünftel). *Nachteil:* P3 plant bis zu vier Arten von Messungen. Die Aussicht für
  Einstieg und Meiden ist nach G7, W-II, W-VIII und M1 nüchtern; seltene Risikoregeln an Terminen erreichen die Messnorm vielleicht nicht.
- **ZH2 — Einstieg und Meiden Ziel „Signal“; Führung und Ausstieg nur als Teil der Einstiegsregel.** *Wirkung:* ein Signal entsteht nur am
  Einstieg oder als Sperre davor. Eigenständige Führungs- und Ausstiegsregeln bleiben Bewertung oder Information. *Nachteil:* **W-IV** (Risikobremse) und K42
  könnten an einer offenen Position nur **warnen**, nie auslösen. Gerade beim Risiko hat der Hebel einen Mechanismus: die Richtung ist kaum
  vorhersagbar, das Risiko schon (2.681, E-165).
- **ZH3 — nur Einstieg Ziel „Signal“, Meiden/Führung/Ausstieg Ziel „Bewertung“.** *Wirkung:* das kleinste Ziel, eine Messart. *Nachteil:* eine
  Meide-Regel unterdrückt nach E-224 nur als Signal. Mit Ziel „Bewertung“ kann **keine Sperre** je wirken, dazu der Nachteil von ZH2.
- **ZH0 — zurückstellen bis K/R/Grundsatz.** *Nachteil:* N ist die Wurzel; O, E, R, K und H brauchen die Liste. Ohne Ziel fehlt P3 der Rahmen
  für *„Zielbild erfüllt“* (E-206, E-223).

*Meine Empfehlung:* **ZH1.** Ein Ziel kostet heute nichts, denn die Heute-Stufe bleibt bei dem, was nach Messnorm trägt. ZH1 hält offen, was du
am 24.11. verlangt hast. Es gibt **W-IV**, dem Risikoweg mit Mechanismus, einen Platz, an dem er auslösen dürfte, sofern F-B für die Anwendung geändert wird (F) und er
trägt. Und es lässt eine
**Meide-Sperre** überhaupt erst zu (E-224). Die nüchterne Aussicht für Einstieg und Meiden spricht für Vorsicht in **K** bei der Frage, welche
Messung zuerst kommt, nicht für ein kleineres Ziel.
*Erwogen, nicht vorgelegt:* je Spalte und Klasse einzeln (acht Einzelfragen), zu kleinteilig für ein Ziel, das heute nichts auslöst · im Kern
Einstieg Ziel „Bewertung“: der Kern ist auf 24 h messbar (E-145), nur BTC allein nicht — der Grund entfällt.
Kein Betrag, keine Messung in P2 (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfung 12.12. eingearbeitet:* erste Fassung begründete ZH1 mit „in der Führung hat getragen (ATR-Stufe)“ — die ATR-Stufe wird am
Einstieg gesetzt und ist nach E-225 Teil der Regel; W-XV 1–3 sind Spot-Ausstiege (§13); die W-Wege liegen im Rückstand, nicht im Grundsatz
(E-206/E-216); F-C sperrt auch O13; Meide-Stand ohne D3/R3-Nähe; W-XII-Zuordnung und Messdesign waren ungekennzeichnete Setzungen; Liste
„trägt nicht“ ungenau; Korrekturmail fehlte; 72-h-Erinnerung ist E-123 E2. *Nachprüfung 12.12.:* der Kern BTC/ETH/SOL ist auf 24 h messbar
(E-145), nicht auflösbar ist nur BTC allein — ZH4 entfiel; 24-h-Erinnerung und Korrekturmail gehören zur Signalmail (R), nicht zu 21 b; „nur der
Schutz trug“ auf 24 h eingegrenzt; E-156 vollständig zitiert; W-IV in der Empfehlung an F-B gebunden; Kleineres (Fenster > 5 T für Meide-Regeln,
K-Nummern, Spot-Hinweis der alten Kette, Pull-Zeitpunkt E-202/E-203).

**Entschieden 12.12.2026 (21 a):** *„ZH1 alle Signal“* — Ziel „Signal“ (Messnorm, Messfenster je Regel) in allen vier Spalten der Zeile Hebel Long, für beide Klassen → **E-247**. Heute ändert sich nichts; die Bedingungen der Wege (F-B für die Anwendung von W-IV, E-156/F-C, Regel 3) bleiben. Die Zuordnung (Ausstieg als Teil der Einstiegsregel trägt deren Stufe) steht dort als Lesart. Nächste Frage: **21 b**.

#### 21 b — dürfen die H15-Liquidationswarnung und die 72-h-Erinnerung eigene Mails bleiben? (Vorlage 12.12.2026, gegengeprüft)

*Was feststeht:* Nach E-223 erscheinen Bewertung und Information **nie als eigene Mail** und nie nur in der GUI, sondern als Zusatz einer
Handlungsmail oder auf Statusseite/Dashboard. Für Spot Kern hast du Ausnahmen **ausdrücklich** entschieden (E-228, E-232, E-235, E-237),
E-232 mit der Begründung: eine **Handlung** an einem gehaltenen Bestand, selten, und *„auf der Statusseite allein ginge er unter“*. Für Hebel
Long gibt es noch keine. Heute laufen dort zwei Mails, die nach E-223 **kein Signal** sind:

| Mail | Was sie sagt | Wann | Quelle |
|---|---|---|---|
| **H15 Hebelführung** | LIQUIDATION NAHE (Abstand 15 / 10 / 5 %), LIQUIDATION ERREICHT (*„wahrscheinlich aufgelöst – in der Bitpanda-App prüfen“*), KURS FEHLT; die Handlung *„Eigenkapital nachschießen, Hebel senken oder schließen: die Entscheidung liegt bei dir“*; dazu Finanzierung in EUR (Information), *„seit n h offen (Regel 24 h)“*, Ergebnis, Charts; *„Ausführung manuell über die Bitpanda-App“*, die Liquidation ist eine vorsichtige Schätzung | Lauf alle 15 min gegen die Bitpanda-Wallets (nur am NB, mit Bitpanda-Schlüssel und Schalter `hebelfuehrung_aktiv`); **eine** Sammelmail für alle Positionen; jede Stufe höchstens einmal je Tag — **bleibt eine Position im Warnband oder fehlt der Kurs, kommt die Mail täglich**; für **jede echte Hebelposition**, auch ohne REGEL0-Signal (*„eigene Entscheidung“*), technisch auch Short | E-88, E-92, E-115, E-123 E3, `agent/hebelfuehrung.py` |
| **72-h-Erinnerung** | *„Position läuft über die Regel … schließen – oder bewusst weiter halten (das ist dann ein anderer Handel als der gemessene)“*; Rückblick-Fakten aus §23.68 (Haltekosten über 24 h, Liquidationsnähe der Stufe binnen 24 h / 7 T), H15-Stand | **einmal** je REGEL0-Signal, nur nach verschickter 24-h-Erinnerung; bei offener Position **oder unbekanntem Stand** (dann mit Vermerk); entfällt, wenn die Position schon vor dem Signal offen war. Liest die REGEL0-Signaltabelle | E-123 E2, `agent/regel0_mail.py` |

*Wie sie einzuordnen sind (Folgerung, mit vorgelegt):*
- **H15:** Ziel- **und** Heute-Stufe **Information**. Sie beschreibt die Gegenwart (Abstand zur geschätzten Liquidation) und sagt nichts über
  das, was kommt. E-88: *„Ein Fakt zum Schutz der Position (RM-11), kein Handelssignal.“* Abgrenzung zu E-225: die Liquidationsgrenze der
  ATR-Stufe ist Schutz **am Einstieg** und Teil der Regel; H15 ist Schutz **während des Haltens** jeder echten Position, unabhängig von einer Regel.
- **72-h-Erinnerung:** Auslöser ist ein Fakt (72 h vorbei, Position offen); der Inhalt sind zum Teil **gemessene Rückblick-Fakten**, nach der
  Begriffsbestimmung von E-223 Bewertung. In jedem Fall **kein Signal** — die Ausgabeort-Regel ist berührt. Die 72-h-Marke ist eine Zeitmarke,
  aber kein Signalgeber (Regel 1 nicht berührt): sie löst nur einen Hinweis zur Haltedauer der Regel aus (E-225).
- Das Ziel „Signal“ der Spalte Führung (E-247) gilt für **Regeln** an einer offenen Position (etwa W-IV); E-247 klammert diese beiden Mails
  ausdrücklich aus (an 21 b verwiesen).

*Die Spannung, offen benannt:* Die Prüffrage im Projekt sagt *„ein Fakt ist kein Signal, er gehört in die Mail, nicht in die Auslösung“*,
und E-91 verlangt *„Mail nur mit Handlung (Coin, Handlung, Frist, gemessene Begründung mit Belegstufe)“*. H15 hat weder Frist noch gemessene
Begründung; die 15 % sind *„fachlich gesetzt“* (E-88). Für eine Ausnahme spricht: du hast H15 am Tag von E-91 als Mail freigegeben (E-92:
*„ja H15 pushen, wenn alles geprüft und gegengeprüft wurde“*; die Rangfolge *„nach E-91 zuerst die Handlung“* war dort **meine** Festlegung).
E-223 kam erst später (06.12.) — die Freigabe ist also kein Präzedenzfall für eine Ausnahme von E-223. H15 nennt eine Handlung an einem gehaltenen Bestand, löst **keinen Kauf** aus (Regel 4
nicht berührt, wie E-235), und eine Liquidation ist **nicht umkehrbar**.

*Nicht hier:* die **24-h-Erinnerung** und die **Korrekturmail** gehören zur REGEL0-Signalmail (**R**). Die **Plan-Führung** (SCHLIESSEN,
HEBEL SENKEN, STOP NACHZIEHEN) steht in derselben H15-Mail, greift aber nur mit einem Plan der alten Kette (stillgelegt, E-164; E-163). Eine
künftige Führungsregel mit Heute-Stufe Signal wäre ohnehin keine Ausnahme; wie sie sich mit der H15-Mail verbindet, ist **Bau**. Ob H15 auch
für die Zeile **Hebel Short** als Ausnahme gilt, wird dort bestätigt (technisch führt sie Short schon).

*Möglichkeiten* (was du merkst · Wirkung · Nachteil):
- **AG5 (neu) — H15 jetzt als ausdrückliche Ausnahme von E-223; die 72-h-Erinnerung geht mit der 24-h-Erinnerung zu R.** *Was du merkst:*
  nichts, beide laufen weiter (E-199). *Wirkung:* die Ausnahme gilt für die Mail, die **jede** echte Position schützt; über die 72-h-Erinnerung
  wird dort entschieden, wo über ihre Grundlage entschieden wird — sie liest REGEL0-Signale, kommt nur nach der 24-h-Erinnerung und gehört
  nach E-225 zur Haltedauer der Regel. *Umfang:* die Ausnahme gilt für die H15-Sammelmail mit **allen heutigen Meldezuständen** (LIQUIDATION NAHE, LIQUIDATION ERREICHT,
  KURS FEHLT); die Plan-Führung darin bleibt an der alten Kette (stillgelegt) und wird bei einem Bau neu eingeordnet. *Nachteil:* die
  72-h-Erinnerung bleibt bis R ohne Einordnung und läuft so lange **ohne** ausdrückliche Ausnahme weiter, wie heute — und wann R kommt, ist
  offen („nach N“). Sie muss darum ausdrücklich auf die Liste für R (E-Eintrag, Gesamtplan), sonst geht sie verloren. Ob eine **künftige**
  Regel eine Erinnerung beim Überschreiten **ihrer** Haltedauer bekommt, gehört zu deren Messplan bzw. Bau.
- **AG1 — beide bleiben eigene Mails, als ausdrückliche Ausnahme von E-223** (wie E-228/E-232). *Was du merkst:* nichts. *Wirkung:* P3 sieht
  beide vor. *Nachteil:* eine Ausnahme für eine Mail, deren Grundlage R vielleicht wegnimmt; die Trennung 24 h (zu R) / 72 h (Ausnahme jetzt)
  wäre zu begründen — sie ist dünn, denn beide hängen am selben Signal.
- **AG2 — nur H15 eigene Mail; die 72-h-Erinnerung wird Zusatz** der H15-Mail (wenn eine geht) und steht auf der Statusseite (dort steht
  *„seit n h offen (Regel 24 h)“* schon, E-123 E3). *Wirkung:* höchstens eine Mail weniger je REGEL0-Trade, der über 72 h offen bleibt.
  *Nachteil:* das Überschreiten der Haltedauer sähest du nur zufällig; die Handlung *„schließen oder bewusst halten“* hätte keinen eigenen
  Anstoß. Und es greift R vor.
- **AG3 — keine Ausnahme: beide nur Zusatz oder Statusseite.** *Nachteil:* eine Liquidationsnähe ginge unter, bis zufällig eine andere
  Handlungsmail kommt; das widerspricht dem **Zweck** von E-88 (Anlass war eine Position *„ohne Führung und Warnung“*) und RM-11. Der
  Vollständigkeit halber genannt.
- **AG4 — statt Einzelausnahmen eine Klasse:** *„Gegenwartsfakt gegen einen nicht umkehrbaren Verlust an einer offenen echten Position“* darf
  eigene Mail sein. *Wirkung:* heute nur H15; ein künftiger Fakt dieser Art bräuchte keine eigene Ausnahme. *Nachteil:* die Grenze hält nur,
  solange „Fakt“ streng ausgelegt wird — eine Bewertung über das, was kommt (etwa eine ungemessene Risikobremse W-IV), könnte sich darunter
  schieben; benannte Einzelausnahmen sind leichter zu prüfen. Einen zweiten Anwendungsfall gibt es heute nicht.
- **AG0 — alles zurückstellen bis R.** *Nachteil:* H15 hängt nicht an REGEL0, sie schützt **jede** echte Position; R klärt die Frage für H15 nicht.

*Meine Empfehlung:* **AG5.** H15 ist der klare Fall: eine Handlung an einem gehaltenen, gehebelten Bestand, gegen einen **nicht umkehrbaren**
Verlust (bei LIQUIDATION NAHE), von dir als Mail freigegeben (E-92) — auf der Statusseite allein ginge sie unter. Die Ausnahme ehrlich benannt: bei anhaltender
Lage kommt sie täglich, auch bei fehlendem Kurs; wie oft sie im Betrieb gemailt hat, ist nicht belegt. Die 72-h-Erinnerung dagegen gehört zu
REGEL0 wie die 24-h-Erinnerung; eine Ausnahme dafür jetzt würde R vorgreifen. Gegenüber AG4: ein einziger Anwendungsfall rechtfertigt keine Klasse.
Kein Betrag, keine Messung in P2 (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfung 12.12. eingearbeitet:* 72-h-Erinnerung geht auch bei unbekanntem Stand und entfällt bei Position vor dem Signal; ihr Inhalt ist
zum Teil Rückblick-Statistik (nach E-223 Bewertung), nicht „sagt nichts über das, was kommt“; neue Option AG5 (72 h zu R) — Empfehlung von AG1
auf AG5 geändert; „selten“ für H15 gestrichen (täglich bei anhaltender Lage, KURS FEHLT); Spannung zu „Fakt ist kein Signal“/E-91 offen
benannt samt E-92; H15 führt technisch auch Short; AG4 enger gefasst; „widerspricht dem Zweck von E-88“; Ziel- und Heute-Stufe getrennt,
Abgrenzung zu E-225; Regel 1 bei der 72-h-Marke. *Nachprüfung 12.12.:* „nach E-91 zuerst die Handlung“ war meine Festlegung in E-92, nicht
dein Wort, und E-92 liegt vor E-223; E-247 klammert aus (statt „nimmt aus“); Umfang der AG5-Ausnahme (alle heutigen Meldezustände); AG5-Nachteil
ergänzt (R-Zeitpunkt offen, 72 h auf die Liste für R, künftige Regeln); NB/Bitpanda-Schlüssel als Laufbedingung.

**Entschieden 13.12.2026 (21 b):** *„AG5 H15 jetzt, 72 h zu R“* — die **H15-Hebelführung** bleibt eigene Mail als ausdrückliche Ausnahme vom
Ausgabeort (E-223), mit allen heutigen Meldezuständen; die **72-h-Erinnerung** geht mit der 24-h-Erinnerung und der Korrekturmail zu **R** und
läuft bis dahin unverändert → **E-248**. Die Spannung zu E-91 steht dort offen benannt. Nächste Frage: **21 c**.

#### 21 c — Muss, Soll oder Kann: was muss das neue System für die Zeile Hebel Long von Anfang an enthalten? (Vorlage 13.12.2026, zweimal gegengeprüft)

*In Klartext* (E-223): **Muss** = ohne den Eintrag erfüllt kein Umbau/Neubau das Zielbild (P3-Kriterium E-206) — P3 sieht ihn **von
Anfang an** vor · **Soll** = gehört zum Zielbild, darf **später** kommen (zweite Ausbaustufe) · **Kann** = nur bei geringem Aufwand.
Wie in E-245: **Muss heißt vorsehen — nicht sperren, nicht vertrauen.** Gefragt ist nicht, was heute trägt, und nicht, **welche Regel**
einen Platz füllt (das entscheiden K, R und der Grundsatz). ⚠️ **E-247 entscheidet das nicht vorweg:** es setzt nur, dass jede Spalte
Signal werden **darf**; Muss/Soll/Kann hat es ausdrücklich hierher verwiesen.

*Zwei Arten von Einträgen:*
- **Plätze** je Spalte — die Fähigkeit, dort Regeln zu führen, samt Ausgabe und Verfolgung. Ihr **Inhalt** kommt später. P3 prüft nach
  E-223 den **Rahmen** getrennt vom **Inhalt heute** (*„alle Muss-Zellen vorgesehen“* steht dort als Folgerung, nicht vorgelegt).
- **Bausteine** — regelübergreifend gemeint, **heute aber nur in der REGEL0-Form gebaut** (Größe, Kursabgleich, ATR-Stufe 24 h,
  Messstand, Schalter). Eingestuft wird die **verallgemeinerte Fähigkeit**; die REGEL0-Form (ihre Zeilen in der REGEL0-Mail, ihre Werte)
  geht mit REGEL0 zu **R**. Ausnahme: H15 hängt schon heute an keiner Regel.

*Das Zielbild der Zeile — aus deinen Worten und Entscheidungen* (Nutzerwort in Anführung; Text der Entscheidung als solcher gekennzeichnet):
- **(A) mehrere Regeln für Einstieg, Führung, Ausstieg** — deine Kernaussage 06.11.: *„… in einem Fall Regel0, in einem anderen Regel1
  usw. spezifische Aktionen, also Signale, auslösen; das sollte für Einstieg, Positionsführung und Ausstieg sinnvoll sein“* (E-169) ·
  **Meiden** als eigene Handlungsphase: *„M1 eigene Spalte“* (E-224 — sie setzt das Raster, nicht die Einstufung).
- **(B) Schutz — am Einstieg und für echte Positionen** — *„Ja H15 zuerst, Warnung bei 15 % Abstand“* (E-88), *„AG5 H15 jetzt …“* (E-248); Schutz aus der
  eigenen Schwankung: E-170 F-B, Text der Entscheidung *„Schutz bleibt die eigene ATR des Assets“* (dein Wort: *„1 1 1 1“*).
- **(C) ausführbar durch dich bei Bitpanda, Größe anpassbar** (*Lesart:* dein Wort galt REGEL0-Bausteinen, hier verallgemeinert) — *„baue es so, dass dies einfach und flexibel angepasst werden kann“*
  (E-44); Kursabgleich *„Ja F-1 bis F-5 wie vorgeschlagen“* (E-47); P-7: das System meldet, du handelst.
- **(D) Erfolgsmessung und Bewährung** — Kernaussage 06.11. (E-169, Text der Entscheidung): REGEL0 trägt, *dafür ist eine
  Erfolgsmessung nötig*; *„… finde die Zeile für den Messstand sollte sofort vorhanden sein“* (E-120); *„EUR-Ergebnis auch in die Mail“*
  (E-121); *„… aber keine Wartefristen …“* → Bewährung im Betrieb (E-200 B). Für jede Regel: E-223 (*„laufende Signale werden
  zusätzlich beschreibend verfolgt“*).
- **(E) deine Steuerung** (*Lesart* wie bei (C)) — Hebel-Schalter je Asset (E-45 F-d, *„Ja F-a bis F-d wie vorgeschlagen“*; E-199, Text der Entscheidung: er
  *„bleibt dem Nutzer jederzeit (ohne Bau, umkehrbar)“*), der Kern zugelassen und abgesichert (E-167, *„Ok a – bauen …“*).

*Mein Vorschlag (MH1) — jeder Grund stützt sich nur auf einen Zielbild-Teil:*

| Eintrag | Art | Vorschlag | Grund |
|---|---|---|---|
| **Regelwahl aus neuer Information:** welche Regel in welcher Lage auslöst — Tageszustand des Markts, Ereignisse je Asset (E-170 F-B); welche Sichten, entscheidet K | Platz | **Muss** | (A), *„in einem Fall Regel0, in einem anderen Regel1“* |
| **Einstieg:** Einstiegsregeln je Lage, Signalmail mit Handlung, gemessener Begründung samt Belegstufe (E-91) und Chart; Haltedauer als Teil der Regel (E-225) | Platz | **Muss** | (A), Nutzerwort „Einstieg“ |
| **Führung:** Regel an einer offenen Position (vorgemerkt etwa W-IV) | Platz | **Muss** | (A), Nutzerwort „Positionsführung“ |
| **Ausstieg:** eigener Ausstieg aus Zustand oder Ereignis (K2–K5; ob W-XII dazugehört, ist offen, E-247) | Platz | **Muss** | (A), Nutzerwort „Ausstieg“ |
| **Meiden:** Sperre vor dem Einstieg — unterdrückt nur mit Heute-Stufe Signal (E-224) | Platz | **Muss** | (A) über E-224 — du hast Meiden als volle Spalte gewählt. ⚠️ In deiner Kernaussage vom 06.11. steht Meiden **nicht** — **die Stelle, an der du hier am ehesten anders entscheiden kannst (MH2).** Kein Vergleich mit Spot Kern: dort ist „aussetzen“ Inhalt mit eigenem Zielbild-Wort (E-227/E-231), hier ist Meiden ein leerer Platz |
| **ATR-Stufe:** Hebelstufe und Liquidationsgrenze aus der eigenen Schwankung des Assets, als Teil **jeder** Einstiegsregel (E-225) | Baustein | **Muss** | (B). Heute nur 24 h (`hebel_anker`); für eine längere Haltedauer fordert E-225 eine eigene Stufe — Bau |
| **H15-Hebelführung** samt eigener Mail (Ausnahme E-248) und Statusseite | Baustein | **Muss** | (B); gilt **jeder** echten Position, auch ohne Signal |
| **Positionen aus Bitpanda:** Buch je Symbol, Wallet-Abgleich, Spot und Hebel getrennt (E-93, E-115, E-116, P11b) | Baustein | **Muss** | (B) — ohne sie keine H15; zugleich Voraussetzung für das Ergebnis in EUR (D) |
| **Rechnung der Positionsgröße**, Werte in einer Datei anpassbar | Baustein | **Muss** | (C). Die **Werte** bleiben deine Sache (E-44). Die REGEL0-Ausgestaltung (gleicher Positionswert, Richtwert ohne Sperre — der Deckel entfiel, weil REGEL0 keinen Stop hat) geht zu R |
| **Ausführbarkeit am Handelsplatz:** Kurs bei Bitpanda gegen den Messkurs geprüft (heute E-47: ab 5 % keine Mail) und Hebelangebot berücksichtigt — als Daten oder, solange sie fehlen, als Hinweis (heute E-46 D2) | Baustein | **Muss** | (C) |
| **Erfolgsmessung und Bewährung je neuer Regel:** Messstand je Signal (E-120), deine Hebel-Trades in EUR **zum Schlusskurs** (E-121), Erwartungsband, Stoppkriterium, monatlicher Zwischenstand auf der Statusseite (E-200 B) | Baustein | **Muss** | (D). Ob REGEL0 eine Bewährung bekommt, entscheidet **R** |
| **Hebel-Schalter je Asset** und **Kern-Absicherung** (Rückfrage, Warnzeile, Kern-Lücke rot auf der Statusseite) | Baustein | **Muss** | (E) |
| *nicht eingestuft:* **REGEL0 selbst** — ihre Signalmail-Zeilen (auch Messstand, *Deine Hebel-Trades*, Größe, Kursabgleich in der REGEL0-Form), Korrekturmail, 24-h- und 72-h-Erinnerung, Vorbehalt *„nicht robust“* und Reihenbeginn je Asset (E-159), die Spur „marktweite Tage“, W-XV über Ast (b) | — | — | **R** (E-199, E-248) |
| *nicht eingestuft:* welche Regeln die Plätze füllen — W-IV, W-XII (auch in R Ast b), W-XVI (Vorwärtsprotokolle; siehe MH5), K-Ideen, G7-Hinweise 0c/S7 · W-XIV (Klassen H/M/S — betrifft die Klassenachse; auch in R Ast b) | — | — | Rückstand des künftigen Systems (E-195, E-206, E-216) bzw. **K** |
| *nicht eingestuft:* Erinnerung beim Überschreiten der Haltedauer einer **künftigen** Regel · Plan-Führung der alten Kette | — | — | Messplan bzw. Bau der Regel; Plan-Führung beim Bau neu einordnen (E-248) |
| *nicht eingestuft:* Regelwahl aus der langsamen Lage · Richtungsschalter | — | — | **F** · Zeile **Hebel Short** |
| *nicht eingestuft:* Lagebild Gesamtmarkt, Makro-Lage, DVOL, Termine als **Information** | — | — | Phasenbild **aller** Zeilen (E-220); Termine als **Eingang** einer Regel (K42, W-IV) sind Inhalt eines Platzes |

*Soll und Kann bleiben im Vorschlag leer.* Am ehesten Soll wäre der Platz **Meiden** (MH2) — er steht nicht in deiner Kernaussage.

*Die Spannung bei W-XVI, offen benannt:* bei Spot Kern wurde das **Mitschreiben** der Kapitulationsmarken Muss — die Vorlage 20 b begründete
es mit dem Vorwärts-Beleg (K45), getragen war es vom Zielbild-Teil *„wichtig wäre die bestätigung über eine kapitulation“* (E-228). Für die
**Liquidationen** (W-XVI, Protokoll K4: Binance `!forceOrder@arr`, E-195) gilt der Vorwärts-Beleg ebenso — was nicht ab Start mitgeschrieben
wird, fehlt für immer —, aber es gibt **kein** Zielbild-Wort von dir dazu; nach dem Maßstab ist „fehlt für immer“ hier ein Bau-Argument.
Dazu hat E-195 entschieden: *Bau erst nach dem Grundsatzentscheid, je Protokoll mit NB-Probe samt Lückenquote und eigenem Ja*; K4 sitzt in
einer TN-Zelle und braucht eine Vorabfestlegung. Darum im Vorschlag nicht eingestuft — als Option MH5, ausdrücklich als Abweichung vom Maßstab.

*Machbarkeit (wie die Nachfrage zu 20 b, vorab beantwortet):*
- Die Bausteine **laufen heute am NB nur in der REGEL0-Form** (Ausnahme H15 und die Positionen); sie für jede künftige Regel zu
  verallgemeinern ist **Bau** in P3. Die **Bewährung** nach E-200 B (Erwartungsband, Stoppkriterium, Monatsstand) gibt es noch **gar
  nicht** — sie ist ganz neu zu bauen. Die Plätze brauchen keine Daten, bis eine Regel sie füllt.
- **Bitpanda:** die Positionen kommen seit 16.10. über die **neue** Schnittstelle (`/v1/operations`, `importer/hebel_buch.py`); die
  Abschaltung der alten am 31.01.2027 (E-207) trifft nur den Rückweg `_sync_alt`. Der heutige Hauptschlüssel hat laut E-207 **kein**
  Ablaufdatum; die Bedingungen erlauben höchstens ein Jahr (§ 3.3) — die Erinnerung dazu ist gebaut (E-207 K8).
- ⚠️ **Mögliche Vorbedingung für P3** (Gegenstück zu V2): rechnet eine **gepoolte** Regel über einen Querschnitt, gilt der offene Punkt der
  Grundgesamtheit am NB (398 statt 517 Symbole im Rang; CLAUDE.md, *Betriebskopie ist keine Messbasis*). Beim Hebel kein Asset-Rang
  (Regel 3) — ob es eine solche Regel gibt, entscheidet erst K.

*Möglichkeiten — eine Entscheidung: übernimmst du die Einstufung?* (was du merkst · Wirkung · Nachteil)
- **MH1 — wie vorgeschlagen, alles Muss** (*Empfehlung*). *Was du merkst:* nichts am Betrieb; P3 sieht alle vier Plätze und alle
  Bausteine in verallgemeinerter Form von Anfang an vor. *Wirkung:* der Rahmen ist ab Start vollständig; jede Regel, die später trägt,
  findet ihren Platz, ihre Messung und ihren Schutz. *Nachteil:* P3 baut vier Plätze, für die heute keine Regel trägt, und
  verallgemeinert alle Bausteine — Gerüst ohne Inhalt; die Soll-Stufe bleibt auch hier ungenutzt.
- **MH2 — wie MH1, aber der Platz Meiden Soll.** *Wirkung:* P3 beginnt mit Einstieg, Führung, Ausstieg und dem Schutz; die Sperre kommt
  in der zweiten Stufe. Gestützt darauf, dass Meiden nicht in deiner Kernaussage vom 06.11. steht. *Nachteil:* die Spalte, die du
  als eigene Phase gewählt hast (E-224), käme erst später; eine Sperre (vorgemerkt etwa `oi_aenderung`) hätte anfangs keinen Platz.
- **MH3 — nur der Platz Einstieg Muss**, Meiden, Führung und Ausstieg Soll. *Wirkung:* kleinster Rahmen; das Ziel „Signal“ (E-247)
  bleibt, die Plätze kommen später. *Nachteil:* gegen deine Kernaussage (*„für Einstieg, Positionsführung und Ausstieg“*); W-IV und
  W-XII hätten bis zur zweiten Stufe keinen Platz.
- **MH4 — wie MH1, aber Erfolgsmessung und Bewährung Soll.** *Wirkung:* P3 kleiner. *Nachteil:* gegen E-200 B — eine neue Regel liefe ohne
  Erwartungsband und Stoppkriterium; E-120 (*„sofort“*) galt der REGEL0-Zeile, verallgemeinert ist es Lesart.
- **MH5 — wie MH1, dazu das Mitschreiben der Liquidationen (W-XVI K4) Muss.** *Wirkung:* der vorwärts-only-Beleg beginnt mit P3 und geht
  nicht verloren — wie die Kapitulationsmarken bei Spot Kern. *Nachteil:* Abweichung vom Maßstab (kein Zielbild-Wort);
  greift dem Rückstand (E-206) und E-195 vor — NB-Probe und eigenes Ja blieben nötig, Muss hieße nur: P3 sieht es vor.
- **MH0 — zurückstellen bis R und K.** *Nachteil:* die **Einstufung** hängt nicht daran, welche Regel einen Platz füllt; H15 und die
  Positionen hängen gar nicht an R — sie würden ohne Grund warten.

*Meine Empfehlung:* **MH1.** Einstieg, Führung und Ausstieg stehen in deiner eigenen Kernaussage; Meiden hast du als volle Spalte gewählt
(E-224); jeder Baustein gehört zu einem der Teile (B)–(E). Die Plätze sind **Rahmen**, nicht Inhalt — das
prüft P3 getrennt. *Wenn P3 kleiner beginnen soll:* **MH2** (nur Meiden später) — die eine Spalte, die deine Kernaussage nicht nennt.
*Wenn dir der Beleg der Liquidationen wichtig ist:* **MH5.**
Kein Betrag, keine Messung in P2 (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfung 13.12. eingearbeitet:* Maßstab war zirkulär (E-247 setzt nur das Ziel, nicht die Einstufung) — jetzt aus E-169 (Nutzerwort)
und E-224; Soll-Definition nach E-223 (*„gehört zum Zielbild, darf später kommen“*); „aus deinen Worten“ getrennt von Text der
Entscheidung (E-88-Anlass, E-170 F-B, E-199); kein unterstelltes Motiv zu ZH1; ATR-Stufe nicht doppelt und nicht „an keiner Regel“
(E-225); Gründe aus dem heutigen Stand (2.681) und aus der Angabe „ausführbar“ gestrichen; Grenze zu R: verallgemeinerte Fähigkeit hier,
REGEL0-Form zu R; Machbarkeit: alle Bausteine nur in REGEL0-Form; E-200 B in die Erfolgsmessung; W-XVI-Spannung und MH5 neu; MH2 jetzt
„Meiden Soll“; MH3 nicht mehr „entspricht ZH3“; Umbau-Argument gestrichen (unbelegt); Hauptschlüssel ohne Ablauf; Grundgesamtheit am NB. *Nachprüfung 13.12.:* Bewährung
(E-200 B) gibt es noch nicht im Code; „je neuer Regel“, REGEL0-Bewährung zu R; W-XVI-Spannung richtig belegt (E-228, nicht E-245),
MH5 als Abweichung vom Maßstab; Spot-Kern-Vergleich bei Meiden gestrichen, MH2 nur auf die Kernaussage gestützt; (C)/(E) als Lesart;
Positionsgröße ohne REGEL0-Ausgestaltung; Ausführbarkeit verallgemeinert; W-XII/W-XIV auch in R Ast b; Regelwahl aus neuer Information
als Platz; (B) Schutz am Einstieg; E-116; K4 eindeutig; K8 „gebaut“.

**Entschieden 13.12.2026 (21 c):** *„MH1 alles Muss“* — alle fünf Plätze (Regelwahl aus neuer Information, Einstieg, Führung, Ausstieg,
Meiden) und alle Bausteine in verallgemeinerter Form sind Muss, Soll und Kann leer; die REGEL0-Form geht mit REGEL0 zu **R** → **E-249**.
Damit sind die Fragen des Füllens der Zeile Hebel Long (21 a–21 c, E-247 bis E-249) entschieden.

### 27.22 N, Zellen füllen — Zeile Hebel Short (Vorlage 13.12.2026, zweimal gegengeprüft; 22 a entschieden: KS1 → E-250; 22 b entschieden: ZK1 → E-251; 22 c entschieden: CS3 → E-252; 22 d entschieden: PS1 → E-253; 22 e entschieden: HS1 → E-255; 22 f entschieden: SH1 → E-256)

*In Klartext:* Dasselbe Raster wie in §27.20/§27.21 (Spalten **Meiden · Einstieg · Führung · Ausstieg**, E-224; je Zelle fünf Angaben, E-223).
Hebel Short ist seit E-222 eine **aktive Zeile** (Text der Entscheidung) — auf deinen Hinweis *„füge für short einen Schalter hinzu bzw.
berücksichtige short Trading bei Krypto …“*. Anders als bei Hebel Long **läuft hier nichts**, kein einziger Short-Auslöser, und **ausführbar
ist Short heute nicht**. Das Füllen setzt darum nur den **Rahmen**. **Teil A** trägt zusammen, was entschieden, gemessen und gebaut ist
(nichts Neues), **Teil B** sind die Fragen des Füllens, eine nach der anderen.

*Legende:* wie §27.21 (Messnorm, Messfenster H, ATR-Stufe, H15, Prüfzeit, TN/NE/NIE). ⚠️ **„Kern-Short“** (E-32, 2.696) heißt der
**Short-Arm des REGEL0-Rechenkerns** (rsi-Modell gespiegelt), gemessen **gepoolt** auf vier Mengen der Messbasis — **nicht** die Klasse
Kern BTC/ETH/SOL. E-32 grenzt diesen Messarm ab gegen die Short-Richtung der Betriebssignale und gegen die Absicherung mit Short-Produkten
(`agent/absicherung_fakten.py` — dort Index-ETPs; Erläuterung, nicht E-32).

#### Teil A — die Zeile, wie sie entschieden ist und heute steht

*Für die ganze Zeile:*
- **Geschichte:** 06.09. *„short ist generell noch offen.“* · E-165 (27.10.): *„… nur Long, Short nachträglich als Option wie heute …“* ·
  E-189 (24.11.): *„ich persönlich würde short vorerst zurücksetzen - die echte Lücke ist SPOT über einen Zyklus …“* · E-221 führte die
  Zeile mit Vermerk „zurückgestellt“ · **E-222 (06.12.) macht sie aktiv** und hebt die Zurückstellung für die Leistungsliste auf.
- **Assetklasse:** *Vorschlag* aus E-222: wie Hebel Long **Kern BTC/ETH/SOL · Altcoins gepoolt**; W-XIV (H/M/S) betraf nur Long. Beim
  Füllen zu bestätigen (E-222, E-223) → **22 a**.
- **Marktphase:** wie bei Hebel Long — Tageszustand und Ereignisse füllen die Zelle, Kryptophase und Makrolage nur Information (E-220,
  E-170 F-B: *kein Deckel aus Markt oder Makro*); Regelwahl aus der langsamen Lage hängt an **F**. ⚠️ **Spannung, offen benannt:** Kern-Short
  war als Arm gedacht, der **immer** läuft und im Gegenwind arbeitet — *„ohne das Regime vorher erkennen zu müssen“* (Voranalyse Kern-Short §1).
  Die alte LLM-Kette dagegen wählte die Richtung wie eine **Regime-Wette** (im steigenden Markt LONG−SHORT +1,744 R, im fallenden −0,133 R,
  Intervall schließt 0 ein; Regelwerksmanual, Auskunft). Eine Short-Regel, die nur in einer Marktphase trägt, stößt an F-B.
- **Prüfmaßstab:** die Messnorm mit Messfenster je Regel (E-223, E-225) — ⚠️ **für Short heute gesperrt:** `messnorm.Lage` lehnt
  `richtung='short'` ab, die Meldung im Code: *„SHORT ist noch nicht geklaert - null Signale in der Produktion, Zielgroesse offen. Erst
  festlegen, dann messen.“* Dahinter dein Hinweis vom 06.09. (oben). Wer die Zielgröße festlegt und wann, ist **nicht entschieden** → **22 d**.
  Dazu: der **Nullpunkt** ist die Drift (Projektregel) — ein zufälliger Short-Einstieg verlor im Mittel (−0,033 / −0,039 / −0,025 R auf
  H5/H10/H20 bei 8 % Stop, 2.435-richtung, alte Tagesgeometrie).
- **Neue Information als Bedingung:** neue Einstiegsmessungen nur bei neuer Information (E-156); **Kern-Short** als alter Kandidat nur mit
  ausdrücklicher Änderung von E-156 (E-170 F-C); ob Short-Kandidaten in den Katalog kommen, entscheidet **K** (E-222).
- **ausführbar: nein** (Fakt). Bitpanda-Hilfe *Margin Trading for Cryptocurrencies*, am **13.12.2026** nachgesehen: *„Not yet … Short selling will
  be added in a future update.“* — derzeit nur Long, ohne Datum. Dein Hinweis vom 06.12. (*„bis Ende 2026“*) ist damit bisher nicht bestätigt.
  Die Bitpanda-Produktseite *Margin Trading* (13.12. gelesen) nennt eine Short-Richtung nur im **getrennten** Produkt *Bitpanda Leverage*
  (L-Token-Short) — kein Margin-Short. RM-10 (Regelwerksmanual, Stand der **alten** Kette 22.08.): *„Long und Short (Short nur beratend,
  Bitpanda kann es noch nicht ausführen)“*. *Fakt, kein Urteil, keine Empfehlung.*
- **Richtungsschalter** (E-222, *Anforderung*): `hebel_richtung_modus` = `beide` | `nur_long`, Stellung `nur_long`, heute **ohne Wirkung**
  (sitzt nur in der stillgelegten alten Kette und als GUI-Filter; REGEL0 liest ihn nicht). Stufe Muss/Soll/Kann **offen** (E-222, E-223) —
  ⚠️ der Arbeitsstand vom 06.12. schreibt „als Muss“; das ist ungenau. Ob es `nur_short` braucht: Bau.

*Was heute läuft:* **nichts.** REGEL0 erzeugt nur Long; die alte Kette, die vom 15. bis 22.08. 252 Short-Signale erzeugte (2.446-richtung;
seit 22.08. keines mehr — die Code-Meldung „null Signale“ vom 06.09. meint die neue Kette), ist stillgelegt (E-164). *Was gebaut ist und was fehlt:*
- **H15** führt Short **im Code** vollständig (Richtung, Liquidation über dem Kurs, Text, `max_safe_hebel` für Short). ⚠️ **Aber die
  Datenquelle verwirft Short:** `importer/hebel_buch.py` eröffnet nur bei `margin_trading_open_long`, schreibt `richtung="LONG"` fest und
  überspringt jeden Short-Vorgang (*„Bitpanda bietet kein Short; nicht im Buch“*); ebenso `agent/regel0_messstand.py`. Eine echte
  Short-Position bei Bitpanda käme heute **nicht** in H15 an — Bau, sobald Bitpanda Short anbietet (der Vorgangstyp ist erst dann bekannt).
- **ATR-Stufe** — der einzige Schutz, der auf der Hebel-Geometrie getragen hat (2.681) — gibt es **nur für Long** (`hebel_anker` kennt kein
  Short). Die gespiegelte Tabelle (Kern-Short Schritt 2: Liquidationsrisiko short) wurde nie begonnen.

*Was gemessen ist — je Spalte (Landkarte §10):*

| Spalte | Kern BTC/ETH/SOL | gepoolt |
|---|---|---|
| Meiden | NIE (Spalte entstand nach der Landkarte) | NIE |
| Einstieg | NIE | **TN, aber echte Richtung** — Kern-Short (rsi gespiegelt, 2025-01 bis 2026-08, 4 Mengen): Tagesblock 0/4, aber über dem P90 der Nullwelt 4/4 und Spiegel 4/4 (2.696); Halbjahre gegenläufig; u. a. flaches rsi-Modell in 8 von 20 Monaten |
| Führung | NIE | NIE |
| Ausstieg | NIE | NIE als Regel · *alte Tagesgeometrie:* ein fester Stop trennt bei Short nicht — die Stopweite ist flach (2.435-richtung, 2.437-atr) |

*Vorgemerkt (ungemessen; W-Wege im Rückstand, K-Ideen für K).* *Lesart* — im Katalog stehen sie unter „Hebel“, nicht eigens unter Short:
K38 Kurs × OI (*„neue Shorts, Treibstoff für einen Squeeze“*) · F4 Funding K3/K4 · W-XVI Liquidationen (Bau nach dem Grundsatz, E-195/E-249) ·
Kern-Short Schritt 2 (gespiegelte ATR-Tabelle). *Unter „nie geprüft“ (§20), nicht vorgemerkt:* Paare/Spread *„bräuchte Short“*.

#### Teil B — was das Füllen selbst entscheidet (eine Frage nach der anderen)

- **22 a — Klassen** bestätigen (Vorschlag E-222: Kern · gepoolt) — *jetzt, unten*. Sie stehen vorn, weil die Ziel-Stufe für sie gilt.
- **22 b — Ziel-Stufe je Spalte** (vorbereitet, unten).
- **22 c — solange Short nicht ausführbar ist:** was geschieht mit einem Short-Eintrag, der trägt — Mail „beratend“ (wie RM-10 in der alten
  Kette), nur Statusseite, oder gar nicht? (berührt *jede Mail eine Handlung*, E-91).
- **22 d — Zielgröße und Prüfmaßstab Short:** wann und von wem wird die messnorm-Sperre aufgehoben — vor jeder Short-Messung (*Vorschlag:*
  in P3), mit welchem Nullpunkt (die negative Short-Drift)?
- **22 e — H15 für Short:** gilt die Ausnahme vom Ausgabeort (E-248) auch hier? Mit dem Fakt, dass die Datenquelle Short heute verwirft.
- **22 f — Muss/Soll/Kann je Eintrag**, darin die **Stufe des Richtungsschalters** (E-223 nennt sie eigens; hier als eigener Eintrag).
- *Nicht hier (offen, mit Ort):* ob Short-Kandidaten in den Katalog kommen (**K**, Bedingung E-170 F-C) · Regelwahl aus der langsamen Lage
  (**F**) · Werte der Positionsgröße (deine Sache, E-44).

#### 22 a — für welche Klassen gilt die Zeile Hebel Short?

*Was feststeht:* Nach E-222 ist die Klasse je Zeile *„der Geltungsbereich, in dem gemessen wird bzw. der Betrieb läuft“*. Für Short hat
E-222 **vorgeschlagen**, die Klassen von Hebel Long zu übernehmen, und das Bestätigen hierher verwiesen. Gemessen ist bisher nur
**gepoolt** (Kern-Short, 2.696); für Long erreicht der Kern BTC/ETH/SOL zusammen auf 24 h die Blockzahl der Messnorm (E-145); für BTC allein blieb
der Nachweis aus (2.701) — für Short ist beides nie geprüft.

*Möglichkeiten* (Wirkung · Nachteil; **was du merkst: bei allen nichts, Betrieb unverändert**):
- **KS1 — wie Hebel Long: Kern BTC/ETH/SOL · Altcoins gepoolt** — *Empfehlung.* *Wirkung:* beide Richtungen haben
  denselben Geltungsbereich; eine Short-Regel wird je Klasse gemessen und kann in einer allein tragen. *Nachteil:* für den Kern gibt es bei
  Short noch keine Messung; ob er die Blockzahl erreicht, ist offen.
- **KS2 — nur gepoolt.** *Wirkung:* eine Klasse, die bisher einzige gemessene. *Nachteil:* eine Short-Regel nur auf BTC/ETH/SOL hätte keinen
  eigenen Geltungsbereich; anders als bei Long ohne Grund in der Richtung.
- **KS3 — wie KS1, dazu W-XIV (H/M/S) auch für Short vormerken.** *Wirkung:* Short bekommt dieselbe Feinteilung, die für Long im Rückstand
  liegt. *Nachteil:* E-222 hat W-XIV ausdrücklich auf Long begrenzt (*„W-XIV
  betraf nur Long“*); ein neuer W-Weg berührt E-189 (dort für Short: kein W-Weg) und den Rückstand (E-206) — und W-XIV ist für Long nicht
  einmal gemessen.
- **KS0 — offen lassen**, bis Bitpanda Short anbietet. *Nachteil:* die übrigen Fragen (Ziel, Muss/Soll/Kann) hätten keinen Geltungsbereich.

*Meine Empfehlung:* **KS1** — der Vorschlag aus E-222, gleich wie bei Long; wo eine Short-Regel trägt, legt dann ihre Messung fest
(Geltungsbereich im Prüfmaßstab, wie E-247 für Long). Kein Betrag, keine Messung in P2 (E-216). **Kein Code, Betrieb unverändert.**

**Entschieden 13.12.2026 (22 a):** *„KS1 Kern · gepoolt“* — die Zeile Hebel Short gilt wie Hebel Long für Kern BTC/ETH/SOL ·
Altcoins gepoolt; W-XIV bleibt nur Long → **E-250**. Weiter mit 22 b.

#### 22 b — welches Ziel hat jede Spalte der Zeile Hebel Short?

*Was feststeht:* Das Ziel sagt, was eine Zelle **im Zielbild** liefern **soll** (E-223) — „Signal“ auch dann, wenn heute nichts trägt (E-223; 24.11.:
*„…kann ich nicht sagen das System wird ohne Signale auskommen“*). Es ändert **heute nichts**: die Heute-Stufe bleibt bei dem, was nach
Messnorm trägt — hier nichts. Das Ziel hebt **keine** Bedingung auf: messnorm-Sperre, E-156/E-170 F-C, K, Regel 3 bleiben. Ausführbarkeit
ist eine **eigene** Angabe (Fakt); was mit einem Signal geschieht, das du nicht ausführen kannst, ist **22 c**. Schon die Vorlage zu E-223
schrieb (§27.9, Vorlagentext): *„Hebel Short: nein, solange Bitpanda kein Krypto-Short anbietet — Ziel ‚Signal‘ und Stellung `nur_long`
passen so zusammen“*.

*Möglichkeiten* (Wirkung · Nachteil; **was du merkst: bei allen nichts, Betrieb unverändert**):
- **ZK1 — „Signal“ in allen vier Spalten**, für die Klassen aus 22 a (wie E-247 für Long) — *Empfehlung.* *Wirkung:* die Zelle **darf**
  Signal werden (wie E-247): jede Short-Regel, die später trägt (Maßstab nach 22 d) und ihre Bedingungen erfüllt — in jeder Phase. *Nachteil:* das Ziel liegt
  hier noch weiter vom Heute als bei Long — nur der Einstieg gemessen, Zielgröße gesperrt, nicht ausführbar, ATR-Schutz nur für Long; es ist
  Rahmen, kein Versprechen.
- **ZK2 — „Signal“ nur im Einstieg und Ausstieg**, Meiden und Führung „Bewertung“. *Wirkung:* kleineres Ziel; Short-Positionen würden über
  H15 (Information) und den Ausstieg der Regel geführt. *Nachteil:* eine Sperre (etwa Squeeze-Gefahr) könnte nie unterdrücken (E-224).
- **ZK3 — „Signal“ nur im Einstieg.** *Nachteil:* keine Sperre, keine Führungs- oder Ausstiegsregel als Signal — bei Short liegt die
  Liquidation **über** dem Kurs, und ein Squeeze kann schnell gehen *(Folgerung aus der Geometrie, nicht gemessen)*.
- **ZK4 — Ziel „Bewertung“ in allen Spalten**, bis Bitpanda Short anbietet; dann neu vorlegen. *Wirkung:* das Ziel folgt der Ausführbarkeit.
  *Nachteil:* vermischt Ziel und Ausführbarkeit, die E-223 getrennt hat; braucht eine Wiedervorlage.
- **ZK0 — zurückstellen**, bis Bitpanda Short anbietet. *Nachteil:* gegen E-222 (aktive Zeile); P3 hätte für Short keinen Rahmen.

*Meine Empfehlung:* **ZK1.** Ein Ziel „Signal“ ist nach E-223 zulässig, auch wenn heute nichts trägt; so hast du es am 24.11. und für Long
(E-247) gewollt. *Nebenbeleg:* schon die Vorlage zu E-223 (Option L1) dachte Ziel „Signal“ und `nur_long` zusammen — in den Text der
Entscheidung ging davon nur „nein, solange Bitpanda kein Krypto-Short anbietet“ ein. Die Ausführbarkeit klärt 22 c.
Kein Betrag, keine Messung in P2 (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfung 13.12. eingearbeitet:* messnorm-Zitat ist die Code-Meldung, dein Wort vom 06.09. eigens · E-32 richtig wiedergegeben
(Abgrenzung gegen Betriebs-Short und Absicherungs-ETPs), Leverage-Angabe mit Quelle · 2.435-richtung getrennt (Drift = Nullpunkt; Stopweite
unter Ausstieg, alte Geometrie) · Empfehlung ohne „gleich gebaut“ und ohne unterstelltes Motiv, gestützt auf E-223, 24.11., E-247 und §27.9 ·
Klassen vor die Ziel-Stufe · Prüfmaßstab/Zielgröße als eigene Frage 22 d · ATR-Stufe nur Long, `hebel_buch` schreibt LONG fest · Spannung
Kern-Short „immer“ gegen Regime-Wette/F-B · Katalog-Zuordnung als Lesart · RM-10 als Stand der alten Kette. *Nachprüfung 13.12.:*
BTC allein „Nachweis ausgeblieben“ statt Blockzahl · Ziel „soll“ (E-223) / „darf“ (E-247) · 252 Signale = 2.446-richtung, alte Kette ·
KS3-Nachteil mit E-222/E-189 · „was du merkst“ einmal für alle · §27.9 nur Nebenbeleg · Maßstab nach 22 d · 8 % Stop · Paare/Spread „nie
geprüft“ · Index-ETPs als Erläuterung.

**Entschieden 13.12.2026 (22 b):** *„ZK1 alle Signal“* — Ziel-Stufe „Signal“ in allen vier Spalten der Zeile Hebel Short, für die
Klassen aus E-250; ausführbar bleibt eigene Angabe (nein) → **E-251**. Weiter mit 22 c.

#### 22 c — was tut ein Short-Eintrag, solange Short bei Bitpanda nicht ausführbar ist? (zweimal gegengeprüft)

*Was feststeht:*
- **Ausführbar: nein** (Fakt; Bitpanda-Hilfe 13.12.: *„future update“*, ohne Datum). Das Ziel „Signal“ steht (E-251); die Ausführbarkeit
  ist eine eigene Angabe (E-223).
- **Ausgabeort** (E-223): **Bewertung und Information** erscheinen nie als eigene Mail und nie nur in der GUI — als Zusatz einer
  Handlungsmail oder auf **Statusseite/Dashboard**. Grundsatz E-91 (dein Wort 09.10.: *„… ohne konkrete Ableitung auf eine Handlung finde
  ich diese nicht sinnvoll. Bei 30+ Assets ist das nur Arbeit.“*): Mail nur mit Handlung (Coin, Handlung, Frist, gemessene Begründung mit
  Belegstufe). Ausnahmen gab es nur eigens entschieden (Spot Kern E-228, E-232, E-235, E-237; Hebel Long E-248).
- **Dein Wort zum Schalter, 05.08.** (Regelwerk-Entscheidungslog, Nur-Long-Umbau): der Schalter soll *„NULL Einfluss auf die Funktionsweise
  im Hintergrund“* haben — SHORTs sollen lediglich nicht per E-Mail kommen und nicht in der GUI erscheinen (so im Log, dort ohne Anführungszeichen). Umgesetzt: kein Versand,
  Short-Zeilen in der Anzeige ausgeblendet, sichtbar über den Umschalter „alle“. Mit `nur_long` wäre keine Short-Mail hinausgegangen
  (2.446-richtung, präzisiert 14.09.). ⚠️ Das galt der **alten** Kette (stillgelegt, E-164).
- **Bewährung** (E-200 B): jede neue Regel im Betrieb bekommt ein Erwartungsband **aus der Messung**, ein Stoppkriterium und monatliche
  Zwischenstände auf der Statusseite; für Hebel Long ist das Muss (E-249).
- **Wann die Frage greift:** erst, wenn eine Short-Regel nach dem Maßstab aus 22 d trägt — frühestens in P3. Bis dahin gibt es nichts
  auszugeben. Die Antwort legt fest, **was das Zielbild dann vorsieht**.

*Möglichkeiten* (Wirkung · Nachteil; **was du merkst, heute: nichts, Betrieb unverändert**):
- **CS3 — wie am 05.08.: berechnen und mitschreiben, keine Mail, Anzeige nur auf Abruf** (Umschalter „alle“ auf Statusseite/Dashboard),
  bis Short ausführbar ist — *Empfehlung.* *Wirkung:* `nur_long` behält die Bedeutung, die du ihm gegeben hast — im Hintergrund läuft alles,
  nur Versand und Standardanzeige sind Long. Der monatliche Bewährungsstand (E-200 B) steht als Zusammenfassung auf der Statusseite,
  nicht je Eintrag *(Lesart: das genügt E-200 B)*. Stellst du auf `beide`, kommen Short-Einträge als Signalmail — dafür braucht es dann
  H15 für Short (die Datenquelle verwirft Short heute, 22 e) und einen Schutz für Short (die ATR-Stufe gibt es nur für Long).
  *Nachteil:* eine Short-Lage siehst du nur, wenn du umschaltest; dein Wort vom 05.08. galt der alten Kette mit ihren vielen Short-Signalen
  (252 in einer Woche).
- **CS1 — wie CS3, aber standardmäßig angezeigt** (je Asset, mit Begründung, gekennzeichnet *„bei Bitpanda nicht ausführbar“*). *Wirkung:*
  du siehst Short-Lagen auf Statusseite/Dashboard, ohne umzuschalten. *Nachteil:* ändert die Bedeutung von `nur_long` gegenüber deinem
  Wort vom 05.08. (dort: *„nicht in der GUI erscheinen“*); ein Short-Eintrag erreicht dich trotzdem nicht von selbst.
- **CS2 — Mail mit Vorbehalt** *„bei Bitpanda nicht ausführbar“*. *Wirkung:* du erfährst jede Short-Lage sofort. *Nachteil:* gegen dein
  Wort vom 05.08. (*„nicht per E-Mail“*). *Lesart:* ein Signal, das du nicht ausführen kannst, ist keine Handlung im Sinne von E-91 —
  formal erfüllt es dessen Teile. Folgt man der Lesart, bräuchte es eine Ausnahme wie E-248; deren Grund (Handlung an einem **gehaltenen**,
  gehebelten Bestand gegen einen nicht umkehrbaren Verlust) fehlt hier.
- **CS4 — wie CS3 oder CS1, dazu als Fakt-Zusatz in Hebel-Long-Mails** (*„für dieses Asset trägt gerade ein Short-Eintrag“*). *Wirkung:*
  die Gegenrichtung erreicht dich dort, wo du ohnehin handelst. *Nachteil:* Information zu einem **Long**-Signal, die für Long nicht gemessen
  ist — sie könnte wie eine Sperre wirken, ohne als Meiden-Regel zu tragen (Regel 4). Ob ein Short-Eintrag als Long-Sperre taugt, wäre eine
  eigene Messung in der Zeile Hebel Long (**K**).
- **CS5 — wie CS3, dazu eine einmalige Mail, sobald Short ausführbar wird** — mit dem Stand der Mitschrift und der Handlung *„Schalter
  umstellen?“*. *Wirkung:* die eine Mail hat eine echte Handlung (E-91 eingehalten); du entscheidest mit Zahlen. *Nachteil:* der Auslöser ist
  offen. Die genutzte Schnittstelle (`/v1/operations`) liefert nur gebuchte Vorgänge — ein Short würde erst nach einem Short, den du selbst
  eröffnet hast, erkannt (und heute verworfen, `importer/hebel_buch.py`); andere Endpunkte ungeprüft. Ein automatischer Abruf der
  Bitpanda-Hilfe bräuchte vorher die Prüfung von robots.txt und Bedingungen. Am einfachsten: du meldest es selbst — dann braucht es die
  Mail kaum.
- **CS0 — erst entscheiden, wenn eine Short-Regel trägt.** *Wirkung:* keine Festlegung vor dem Bedarf; womöglich bietet Bitpanda dann
  Short schon an. *Nachteil:* P3 baut ohne Vorgabe; ob eine nicht ausführbare Regel als „im Betrieb“ zählt (Bewährung, E-200 B), bliebe offen.
- *Bewusst nicht vorgelegt:* Short über **Bitpanda Leverage** (L-Token-Short) — anderes Produkt, andere Geometrie; es zu nennen wäre eine
  Produktempfehlung. Eine Sammelmail — das wäre der Newsletter-Weg, den E-91 ausschließt.

*Zur Bewährung (gilt für alle Möglichkeiten außer CS0 gleich):* Mitschreiben kann die Bewährung (E-200 B) erst beginnen, wenn es ein
**Erwartungsband aus der Messung** gibt — also nach einem Befund mit dem Maßstab aus 22 d und dem Nachweis der ganzen Kette. Bewähren kann
sich nur der **Messstand**; die zweite Größe aus E-249 (deine Hebel-Trades in EUR zum Schlusskurs) fehlt, solange Short nicht ausführbar
ist. *Folgerung, nicht gemessen:* wird Short ausführbar, hat die Regel dann schon eine Strecke im Betrieb, statt bei null anzufangen.

*Meine Empfehlung:* **CS3.** Es ist dein eigenes Wort vom 05.08. zum Schalter — *„NULL Einfluss … im Hintergrund“*, kein Versand, keine
Standardanzeige — und es hält *jede Mail eine Handlung* ein, ohne neue Ausnahme. Dass dein Wort der alten Kette galt, ist der ehrliche
Vorbehalt; willst du Short-Lagen ohne Umschalten sehen, ist **CS1** der Weg. Kein Betrag, keine Messung in P2 (E-216). **Kein Code,
Betrieb unverändert.**

*Gegenprüfungen 13.12. eingearbeitet:* die 252 Short-Signale wurden nicht gemailt · „beratend“ (RM-10, Stand 14.07.) heißt „führt nie selbst
aus“ — durch dein Wort vom 05.08. überholt · CS2-Nachteil als Lesart · Bewährung für alle gleich, nur mit Band aus der Messung, nur der
Messstand · CS3 neu gefasst nach deinem Wort vom 05.08. (vorher fälschlich als „nicht anzeigen“) und damit **Empfehlung statt CS1** ·
CS5 neu (einmalige Mail), Auslöser präzisiert · kein unterstelltes Motiv · „frühestens in P3“ · Statusseite/Dashboard.

**Entschieden 14.12.2026 (22 c):** *„CS3 wie am 05.08.“* — solange Short nicht ausführbar ist, wird ein Short-Eintrag berechnet und
mitgeschrieben, nicht gemailt und nur auf Abruf angezeigt (Umschalter „alle“); `nur_long` behält die Bedeutung vom 05.08., keine neue
Ausnahme vom Ausgabeort → **E-252**. Weiter mit 22 d.

#### 22 d — wird Short mit demselben Maßstab gemessen wie Long? (zweimal gegengeprüft)

*Begriffe in einer Zeile:* **Nullwelt** — dieselbe Regel, an zufälligen Zeitpunkten ausgelöst (wie gut wäre Raten gewesen?); **P90** —
der Wert, den nur jede zehnte Zufallsziehung übertrifft · **Drift** — was ein zufälliger Trade dieser Richtung im Mittel bringt ·
**brutto** — vor Kosten · **Vorsprung** — besser als die Nullwelt · **Niveau** — besser als *kein Geschäft*, also brutto über null ·
**Tagesblock-Bootstrap** — Unsicherheitsband, das ganze Tage zusammen zieht; *untere Grenze > 0* heißt: auch im ungünstigen Rand positiv ·
**Spiegelprobe** — dieselbe Messung auf das Gegen-Ereignis, damit eine bloße Bewegung nicht als Richtung durchgeht.

*Was feststeht:*
- **Zwei Short-Sperren** (Begriffe aus `soll_ist.py`, präzisiert auf deine Rückfrage 19.09.): (1) die **Handelbarkeits-Sperre**
  `nur_long` — nur Mail und Anzeige, geregelt durch **E-252**; (2) die **Mess-Sperre**: `messnorm.Lage` lehnt `richtung='short'` ab
  (*„SHORT ist noch nicht geklaert - null Signale in der Produktion, Zielgroesse offen. Erst festlegen, dann messen.“*), dahinter dein
  Wort vom 06.09. *„short ist generell noch offen.“* 22 d betrifft nur (2).
- ⚠️ **Die Mess-Sperre greift nur in einem der Messwege.** Rund 60 Werkzeuge nutzen `messnorm.Lage`; **keines** des Hebelneubaus
  (`messe_losfahren.py`, `messe_hebel_*`, `simuliere_*` — sie holen aus `messnorm` nur die Zahl der Ziehungen und die Standardzeile).
  Kern-Short (abgestimmt 30.09., S1–S5 und K1) lief mit `messe_losfahren.py --kern --short` — nach der Sperre vom 06.09. (Fakt).
- **Zwei Maßstäbe im Projekt, offen benannt:**
  - **Messnorm** — so steht es für den Hebel in E-223/E-247 (entschieden): Bezug ist das **Mittel** der Nullwelten, aber nie unter null
    (im Code `max(0, nullpunkt)`); Zielgröße hebel × einstieg `barriere` (Ziel vor Stop), Messfenster 24 h. Ihr Kern ist ein Vergleich
    nach **Fünfteln im Querschnitt** — beim Hebel in Spannung zu Regel 3 (E-247 nennt das „Querschnitts-Fünftel“ als Beispiel).
  - **Kriterien des Hebelneubaus** — so wurden der Kern (B1–B6, 2.688) und Kern-Short (dazu B7 Spiegel) tatsächlich gemessen: Ereignis
    (Kern-Short: *−5 % vor +5 % binnen 24 h*) gegen ein geschätztes Normal (B1: über dem Normal in 2025 **und** 2026), über dem **P90**
    der Nullwelt (B2), untere Grenze im Tagesblock > 0 (B6). Ergebnis Kern-Short 2.696: B6 0/4, B2 und B7 4/4.
- **Vorsprung ist nicht Niveau** (2.597, Hebelarm Schritt 1 §5.3): auf der Hebel-Geometrie war `E[R]` brutto in **0 von 60** Zellen positiv,
  obwohl das beste Fünftel einen Vorsprung hatte. Dort steht: *„Der Hebel braucht die NIVEAUfrage“* — gegen *kein Geschäft* ist der
  Maßstab null, nicht die Drift. **Keiner der beiden Maßstäbe prüft das Niveau.** Im Hebelneubau tat es ein eigener Schritt, die
  **Simulation**, und sie urteilte **nach Kosten**: der Kern (24 h Ruhe) hatte brutto einen Vorteil von +0,12 bis +0,33 % je Handel, erst
  die Kosten machten den Verlust (2.690); REGEL0 (Kern, 48 h Ruhe, J) war ohne Kosten in 4/4 Mengen positiv (2.703). ⚠️ Die
  Niveaufrage gilt für **beide** Richtungen.
- **Drift Short:** auf der alten Tagesgeometrie verlor ein zufälliger Short (−0,033 / −0,039 / −0,025 R auf H5/H10/H20 bei 8 % Stop,
  2.435-richtung). Auf der Hebel-Geometrie ist sie nicht eigens gemessen, aber rechnerisch das Spiegelbild der Long-Drift — und die war
  dort in jeder Zelle negativ (−0,0014 bis −0,0210, 2.597); brutto also **positiv**. §5.4 nennt die Spiegelrichtung deshalb *„die erste, die
  eine Niveauchance hat“* und warnt im nächsten Absatz vor **Regimewette und Überlebensverzerrung**. Die Drift ist ein **Fensterbefund**
  (§7) — in einem anderen Marktfenster eine andere Zahl.
- **Am 19.09. als offen notiert** (`soll_ist.py`): die Zielgröße (*„fuer Short sind Finanzierungskosten und Liquidationsrisiko andere“*),
  die handelbare Umsetzung, und ob gemessene Beiträge für Short gelten — nach 2.287 *„NICHT zu unterstellen“*.
- **Stehende Regeln:** Selbsttest **vor dem ersten Blick** bei jeder neuen Nullwelt; Spiegelprobe auf dem **Ereignis** (2.603); keine
  Messung in P2 (E-216).

*Was 22 d entscheidet — und was nicht:* nur die **Symmetrie** — misst Short mit demselben Maßstab wie Long, oder anders? Die Teilfragen
aus Teil B, *„mit welchem Nullpunkt?“* und ob ein Niveau verlangt wird, gelten für den Hebel in **beiden** Richtungen; ich schlage sie
unten als **gemeinsame Frage** vor. Ehrlich gesagt: damit verschiebt 22 d einen Teil dessen, was Teil B hier angekündigt hatte.

*Möglichkeiten* (Wirkung · Nachteil; **was du merkst, heute: nichts, Betrieb unverändert**):
- **PS1 — Short wie Long, gespiegelt** — *Empfehlung.* Short bekommt **denselben** Prüfmaßstab wie Hebel Long — nach heutiger
  Entscheidungslage die **Messnorm** (E-247) — nur gespiegelt: Ziel **unter** dem Kurs, Stop **darüber**; Ereignis *−x % vor +x %*;
  Nullwelt in Short-Richtung; Messfenster je Regel (E-225). Ändert die gemeinsame Frage den Maßstab für Long, folgt Short mit.
  *Wirkung:* Long und Short gleich streng und vergleichbar; keine Short-Sonderregel ohne gemessenen Grund. *Nachteil:* bis zur
  gemeinsamen Frage heißt „trägt“ für beide nur *Vorsprung vor dem Zufall*, nicht *im Plus vor Kosten*; Finanzierung und Liquidation
  stecken nicht im Maßstab (Kosten nachgelagert, Regel 2; Liquidation über eine eigene ATR-Stufe für Short, 22 f / Bau).
- **PS2 — Short bekommt schon jetzt einen Sonderweg.** Zwei Varianten: **(i)** zusätzlich eine **Niveau-Freigabe** — Muster E-243: dort
  muss die Regel den Zufall **und** die echte Alternative schlagen; beim Hebel ist die Alternative *kein Geschäft*, also brutto über null;
  **(ii)** die **Kriterien des Hebelneubaus** statt Messnorm (so ist Kern-Short schon gemessen; P90 statt Mittel, Tagesblock > 0).
  *Wirkung:* (i) ein Short-Signal hieße zugleich *im Plus vor Kosten* und trüge der Sorge vor einer Regimewette Rechnung; (ii) knüpft an
  die vorhandene Messung an. *Nachteil:* beide Gründe gelten für den Hebel **allgemein** — Short würde strenger bzw. anders gemessen als
  Long, ohne Grund in der Richtung.
- **PS3 — eigener Short-Maßstab, in P3 mit eigener Voranalyse.** *Wirkung:* Short-Eigenheiten (Squeeze, Liquidationskaskaden, schnellere
  Fälle) können in die Zielgröße. *Nachteil:* verschiebt die Frage ganz; eigener Selbsttest nötig; Long und Short nicht vergleichbar.
- **PS0 — Short wird nicht gemessen, bis Bitpanda Short anbietet.** *Wirkung:* keine Messarbeit für etwas Nicht-Ausführbares. *Nachteil:*
  E-251 (Ziel „Signal“) und E-252 (mitschreiben) laufen ins Leere; die Grundlage für *„der Kurs fällt gleich“* (Verkaufsfall 4, 2.470)
  bliebe offen. ⚠️ Im Hebelneubau ist das kein Code-Riegel, nur eine Abmachung.

*Neu eingebracht — die gemeinsame Frage für Hebel Long und Short* (Vorschlag: nach 22 f, dann für beide Zeilen): **(a)** gilt für den
Hebel die Messnorm oder die Kriterien des Hebelneubaus (mit der Spannung der Fünftel zu Regel 3)? **(b)** braucht ein Hebel-Signal eine
Niveau-Freigabe — **brutto** über null (§5.3; Kosten bleiben nachgelagert, Regel 2)? Beides stand bisher nicht als Frage; es berührt
E-247 und REGEL0 (**R**). PS2 (i) und (ii) wären diese Fragen, nur für Short beantwortet.

*Für alle gleich:* die Bedingungen bleiben (E-156, E-170 F-C, **K**, Regel 3); kein Wert wird festgelegt (kein `x`, kein Stop) — das tut
der Messplan jeder Regel vorab. Die Sperre fällt **frühestens in P3** (E-216), vor der ersten Short-Messung, mit Selbsttest auf der
Short-Nullwelt. *Bauhinweis für P3:* sie muss auch die Werkzeuge des Hebelneubaus erreichen — sonst ist sie ein Schutz, den niemand
ausführt; wie, folgt aus der Antwort auf (a).

*Meine Empfehlung:* **PS1.** Die Gründe hinter PS2 sind berechtigt, aber sie gelten für den Hebel in **beiden** Richtungen — sie gehören
in die gemeinsame Frage, nicht in eine Short-Sonderregel. Der ehrliche Vorbehalt: bis die gemeinsame Frage beantwortet ist, heißt
„trägt“ *Vorsprung vor dem Zufall*, nicht *Geld vor Kosten*. Keine Messung in P2 (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfungen 14.12. eingearbeitet:* Vorsprung gegen Niveau (§5.3) als Kern der Sache, nicht als Gegenargument · Short-Drift auf der
Hebel-Geometrie rechnerisch positiv (vorher fälschlich „negativ“) · Messnorm-Bezug `max(0, nullpunkt)` · zwei Maßstäbe offen benannt
(Messnorm gegen B1–B7; B7 nur bei Kern-Short) · „schon einmal so angewandt“ gestrichen · 2.690 (Kern) und 2.703 (REGEL0) getrennt ·
rund 60 statt 30 Werkzeuge · Muster E-243 genau · gemeinsame Frage neu eingebracht, Teil-B-Verschiebung offen gesagt · Optionen nach
Symmetrie gegliedert · Sperre: Zeitpunkt aus E-216, Ort als Bauhinweis · Begriffe erklärt.

**Entschieden 14.12.2026 (22 d):** *„PS1 wie Long“* — Short wird mit demselben Prüfmaßstab gemessen wie Hebel Long (heute Messnorm),
gespiegelt; ändert sich der Maßstab für Long, folgt Short mit → **E-253**. Die gemeinsame Frage (a) Messnorm oder B1–B7, (b) Niveau-Freigabe
brutto ist **vorgemerkt** (nach 22 f). Weiter mit 22 e.
*Klarstellung 14.12. auf deine Rückfrage:* gespiegelt ist nur der **Prüfmaßstab**, nicht die Regel — eine Short-Regel wird eigens
gefunden und gemessen. Belege: Long und Short verhalten sich verschieden (2.435-richtung); der umgedrehte Long-Kern bestand die Bestätigung
nicht (2.696); ein Merkmal wirkt je Richtung verschieden (2.594); Beiträge sind nicht zu unterstellen (Analogie 2.287). Eingetragen in **E-253**.

### 27.23 Zwischenschritt: der Bitpanda-MCP-Server für Claude — Nutzen und Einordnung (14.12.2026, gegengeprüft; **entschieden: BM1 → E-254**; deine Einschätzung: *„denke das Plugin bringt keinen nutzen für uns“*)

*Anlass:* dein Hinweis 14.12. *„… prüfe ob das Plugin für Claude einen Nutzen für uns bringen kann und dann ordnen wir dies ein für unser
System.“* Gelesen
(einmalig, von Hand, nicht automatisch): `docs.public.bitpanda.com` (mcp-getting-started, mcp-tools, api-and-mcp-rate-limits), Bitpanda-Labs-
Beitrag 13.02.2026, GitHub `bitpanda-labs/bitpanda-public-api-mcp` (archiviert 05.08.2026), Seiten zu *Bitpanda Fusion MCP*. Die Kernfakten
wurden auf der Tool-Seite unabhängig nachgelesen.

*Was es ist:*
- **Öffentlicher Server** `mcp.public.bitpanda.com`, von Bitpanda gehostet; Kosten nennt die Doku keine;
  Anmeldung mit dem Bitpanda-API-Schlüssel (`x-api-key`, mcp-getting-started); OAuth nennt nur die Werkzeug-Seite, beim Werkzeug
  `get_api_key_info` (*„for example through the Claude connector“*). 21 Werkzeuge.
  Er ist im Kern eine **Hülle um dieselbe REST-Schnittstelle**, die unser System schon nutzt (`/v1/operations`, `/v1/tickers`,
  `/v1/portfolio`, `/v1/assets`, dazu `/v1/api-keys/current` für die Schlüsselwache; E-207, P11b). Die alte `api.bitpanda.com` läuft bis
  31.01.2027 (E-207).
- **Er kann handeln.** `request_for_quote` / `accept_quote` (*„…and execute the trade“*, Scope `trading-write`), `earn_stake`/`earn_unstake`,
  `set_card_funding_assets`, `set_trading_limit` (*„Limits can't be changed after they're set“*). ⚠️ Die archivierte README sagt
  „read-only“ — veraltet.
- **Keine historischen Kurse**, nur der aktuelle Kurs je Asset (`get_ticker`); `get_portfolio_history` ist der Depotwert, keine Kursreihe.
- **Short:** Werkzeug `get_margin_leverage_multipliers` (verfügbare Hebel je Asset, Parameter `direction`): *„Bitpanda supports long
  margin positions only; short positions are not available yet.“* — zu `direction`: *„SHORT is not offered on Bitpanda yet“*. Bestätigt
  den Fakt aus §27.22 (Bitpanda-Hilfe 13.12.). Laut Rate-Limit-Seite liegt dahinter der REST-Pfad `/v1/margin/leverage-multipliers`;
  unser System nutzt ihn **nicht**.
- **Bitpanda Fusion MCP** (`mcp.fusion.bitpanda.com`): ein **anderes Produkt** — Krypto-Handelsplattform mit gebündelter Liquidität,
  Orders setzen und stornieren, eigener Fusion-Schlüssel; Margin oder Short dort nicht belegt. Die **Fusion-REST** nutzen wir schon lesend
  (`api/bitpanda_fusion.py`: offene Kauforders als gebundenes Cash, 2.455-cash-gebaut); der Fusion-MCP bringt darüber hinaus nichts.

*Einordnung für unser System:*
- **Betrieb am NB:** kein Gewinn. Der MCP ist für Chat-Assistenten gebaut; unser Python ruft dieselben Endpunkte direkt und geprüft auf
  (E-207). Eine zusätzliche Schicht brächte Abhängigkeit, keine Daten. Die **LLM-Rollen** laufen über kostenfreie Modelle, nicht über
  Claude — sie könnten den Server nicht nutzen, und ein handlungsfähiger Zugang widerspräche *„Entscheidung und Handlung beim Nutzer“*.
- **Zwei Funde, die wir ohne MCP nutzen können:** (1) der Short-Fakt aus Bitpandas eigener Werkzeug-Doku; (2) der Endpunkt
  `/v1/margin/leverage-multipliers` — liefert je Asset (`margin_asset_id` Pflicht), welche Hebel **dir** zur Verfügung stehen (*„Only the
  multipliers available to you are returned“*). *Folgerung, ungeprüft:* ein möglicher **Melder, wenn Bitpanda Short freischaltet** — offen,
  ob er dann SHORT liefert (heute kein gültiger Wert) — und ein **Abgleich** der Hebel-Liste (2.700, deine Betriebsliste) gegen Bitpanda.
  Beides **Bau in P3**; eine Live-Prüfung ginge mit dem Hauptschlüssel (Scope `trading`, E-207), nur lesend. Der Melder gehört zu **22 e**.
- **In unseren Sitzungen** (Claude Code / Desktop): nachsehen ohne Skript — Bestände, Vorgänge, Kurse. Bedingungen: ein **eigener
  Schlüssel nur mit Lese-Scopes** (ohne `trading-write`, `earn-write`, `card-write`), den **du**
  anlegst und einträgst; ob OAuth über den Claude-Connector Schreibrechte mitgibt, steht nicht in der Doku. ⚠️ Bestände und Vorgänge
  gingen dann in die Unterhaltung (Datenschutz; deine Regel: keine Bestandsmengen nennen). Handeln über Claude bleibt ausgeschlossen.

*Möglichkeiten* (Wirkung · Nachteil; **Betrieb bei allen unverändert**):
- **BM1 — Plugin: kein Nutzen; der Nebenfund geht nach 22 e** — *Empfehlung, deckt sich mit deiner Einschätzung.* Kein Connector, kein
  Einbau. Der Short-Fakt steht in §27.22/§27.23; `/v1/margin/leverage-multipliers` wird in 22 e als möglicher Melder geführt.
  *Wirkung:* keine neue Abhängigkeit, nichts geht verloren. *Nachteil:* keiner erkennbar.
- **BM2 — dazu der Connector in unseren Sitzungen, nur lesend** — *nicht empfohlen.* *Wirkung:* Bestände, Vorgänge, Kurse live im
  Gespräch. *Nachteil:* deine Konto- und Bestandsdaten gingen in die Unterhaltung; Schreibrechte bei OAuth ungeklärt; nur mit eigenem
  Schlüssel ohne Schreib-Scopes, den du anlegst.
- **BM3 — der MCP als Zugang im Betrieb** (statt REST oder für LLM-Rollen) — *nicht empfohlen.* *Nachteil:* keine Daten über REST hinaus,
  eine Schicht mehr; die LLM-Rollen laufen über Gemini, OpenRouter, Mistral, nicht über Claude; ein handlungsfähiger Zugang im Betrieb
  widerspricht *Handlung beim Nutzer*.

*Meine Empfehlung:* **BM1.** Was der Server Neues zeigt, sind zwei Fakten, keine Daten; beide haben wir. **Kein Code, Betrieb
unverändert.**
*Gegenprüfung 14.12. eingearbeitet:* Fusion-REST nutzen wir schon (`api/bitpanda_fusion.py`) · OAuth-Fundstelle genau · Lese-Scopes
„ohne `*-write`“ · `/v1/api-keys/current` ergänzt · Melder-Folgerung eingeschränkt (eigenes Konto, SHORT heute ungültig, je Asset) ·
Hebel-Liste: Abgleich statt Quelle · BM0 entfiel (in der Sache gleich BM1).

**Entschieden 14.12.2026:** *„bm1 festhalten“* — das Plugin bringt dem System keinen Nutzen; Nebenfund `/v1/margin/leverage-multipliers`
nach 22 e → **E-254**.

#### 22 e — gilt die H15-Ausnahme (eigene Mail) auch für eine gehaltene Short-Position? (zweimal gegengeprüft)

*In Klartext:* Short heißt: mit Hebel auf **fallende** Kurse setzen. Die Zwangsschließung (Liquidation) droht hier, wenn der Kurs
**steigt**. H15 ist die Mail, die bei einer **gehaltenen** Hebelposition warnt, wenn sie der Liquidation nahekommt. Die Frage ist,
ob diese Warnung auch für eine Short-Position gelten soll — sobald du eine halten kannst.

*Was feststeht:*
- **E-248** (13.12.): H15 bleibt eigene Mail — Ausnahme vom Ausgabeort (E-223), Stufe **Information**, kein Signal. Grund: eine Handlung
  an einem **gehaltenen**, gehebelten Bestand gegen einen **nicht umkehrbaren** Verlust; gilt für **jede echte Hebelposition**. Die
  Spannung zu E-91 (keine Frist, keine gemessene Begründung) benennt E-248 offen. E-248 ließ offen: *„Zeile Hebel Short: ob die Ausnahme
  auch dort gilt, wird dort bestätigt (technisch führt H15 Short schon).“*
- **Heute gibt es keine Short-Position** (Bitpanda: Short *„not available yet“*, E-254). Die Frage legt das Zielbild fest.
- **Der Rechenteil von H15 kann Short** (`agent/hebelfuehrung.py`: Liquidation **über** dem Kurs, Meldetext, `max_safe_hebel` für Short);
  der H15-Lauf hat **keinen Richtungsfilter** — der Filter gilt nur für Signal-Mails, nicht für offene Positionen (`scheduler/background.py`,
  Kommentar beim Filter; ebenso die Anzeige, `ui/hebel_view.py`).
- ⚠️ **Aber eine Short-Position käme heute nicht bei H15 an.** Der Weg, auf dem Positionen aus deinen Bitpanda-Vorgängen entstehen
  (`importer/hebel_buch.py`), legt Short-Vorgänge zwar im Buch ab, **übergeht** sie aber beim Bilden der Positionen (mit einer Warnung im
  Log: *„SHORT-Vorgang … - Bitpanda bietet kein Short; nicht im Buch“*); eröffnet wird nur bei `margin_trading_open_long`, die Richtung
  ist fest `LONG`. Auch der alte Rückweg (`importer/bitpanda_margin_positions.py`) kennt nur LONG. *Gut daran:* die Vorgänge gehen nicht
  verloren — ein Umbau kann sie nachträglich durchrechnen.
- **Was heute geschähe:** der Wallet-Abgleich (P11, `agent/hebel_wallet_abgleich.py` — er vergleicht Bitpandas Hebel-Wallets mit den
  Positionen) würde **wahrscheinlich** melden: Mail *„Hebelposition passt nicht zu Bitpanda“*, mit der Art *Wallet ohne Position* und dem
  Satz, H15 sei nicht verlässlich — als häufigste Ursache nennt sie aber eine Teilschließung, also nur **teilweise** zutreffend.
  Nachgewiesen ist das nicht; es hängt an den Wallet-Namen, die Bitpanda für Short verwenden wird. *Möglich, unbelegt:* der
  Kredit-Abgleich summiert alle Kredit-Wallets ohne Umrechnung und könnte bei einem Short-Kredit in einem anderen Asset falsch anschlagen;
  bei Long **und** Short auf demselben Asset könnte die Wallet-Korrektur die Long-Position falsch umrechnen.
- **Der Richtungsschalter berührt H15 nicht.** E-252 regelt Short-**Einträge** (Signale). Eine **gehaltene** Position ist etwas anderes.
  Aus E-252 (*Folgerung, nicht entschieden*): bevor der Schalter auf `beide` (Short-Signale per Mail) geht, braucht es H15 für Short.
- **Bau steht nicht auf der P2-Liste** (E-206, E-216); ein Umbau ist P3.

*Möglichkeiten* (Wirkung · Nachteil; **was du merkst, heute: nichts, Betrieb unverändert**):
- **HS1 — ja, die Ausnahme gilt auch für Short-Positionen** — *Empfehlung.* Der Weg der Positionen wird so umgebaut, dass er Short
  annimmt (P3, oder — falls Bitpanda Short vor P3 anbietet — mit eigener Vorlage). *Wirkung:* gleicher Schutz aus gleichem Grund; ein
  Short-Signal unter `beide` hätte seinen Schutz. *Nachteil:* bis zum Umbau führt H15 eine Short-Position nicht; du bekämst höchstens die
  nur teilweise zutreffende Abgleich-Mail (und womöglich die zwei Folgefehler oben).
- **HS2 — nein, Short-Positionen nur auf der Statusseite.** *Wirkung:* keine Ausnahme mehr als nötig. *Nachteil:* derselbe nicht
  umkehrbare Verlust würde ungleich behandelt — gegen den Grund von E-248; auch die Statusseite braucht den umgebauten Weg der Positionen.
- **HS0 — erst entscheiden, wenn Bitpanda Short anbietet.** *Wirkung:* keine Festlegung vor dem Bedarf. *Nachteil:* am ersten Tag wäre
  offen, ob und wie gewarnt wird; dieselben Lücken wie bei HS1, aber ohne Ziel.

*Bauhinweis für P3 (keine Entscheidung hier):* drei Kandidaten, damit eine Short-Position nie **unbemerkt** läuft —
(c) **der genaueste:** die vorhandene Warnung *„SHORT-Vorgang … nicht im Buch“* aus dem Log auf die Statusseite bzw. in die Abgleich-Mail —
schlägt bei einer **tatsächlich gehaltenen** Short-Position an; (a) in der Abgleich-Mail der Zusatz *„kann eine Short-Position sein —
H15 führt sie noch nicht“*; (b) `/v1/margin/leverage-multipliers` (E-254) als Hinweis, dass Bitpanda Short freigeschaltet hat —
⚠️ inhaltlich nahe an CS5, das in E-252 **nicht** gewählt ist (*„ein automatischer Hinweis ist nicht vorgesehen“*); daher allenfalls auf
der Statusseite oder im Log, keine Mail; offen, ob er dann SHORT liefert.

*Nicht hier:* Liquidationsschutz **am Einstieg** (ATR-Stufe für Short, Teil der Einstiegsregel, E-225/E-249) → 22 f bzw. Bau ·
die 72-h-Erinnerung (zu **R**, E-248) · Bitpanda Leverage (anderes Produkt).

*Meine Empfehlung:* **HS1.** Der Grund von E-248 — gehaltenes Geld gegen einen nicht umkehrbaren Verlust — hängt nicht an der Richtung.
Der ehrliche Vorbehalt: bis zum Umbau ist der Schutz nur auf dem Papier; Kandidat (c) sorgt dafür, dass das nicht unbemerkt bleibt.
**Kein Code, Betrieb unverändert.**

*Gegenprüfungen 14.12. eingearbeitet:* Abgleich P11 meldet wahrscheinlich, nur teilweise irreführend (statt „nur ein Logeintrag“) ·
Hinweis nicht in der H15-Mail möglich, Melder als Bauhinweis statt Option · Bau steht nicht auf der P2-Liste · eine Entscheidung (Geltung)
statt zwei · Short-Vorgänge liegen im Buch · alter Rückweg nur LONG · Kandidat (c) neu, (b) gegen CS5 abgegrenzt · zwei mögliche
Folgefehler · Laien-Einstieg.

**Entschieden 14.12.2026 (22 e):** *„HS1 ja, auch Short“* — die H15-Ausnahme gilt auch für gehaltene Short-Positionen; der
Weg der Positionen wird in P3 umgebaut (vorher nur mit eigener Vorlage, falls Bitpanda Short früher anbietet). → **E-255**.

#### 22 f — Muss, Soll oder Kann: was muss das neue System für die Zeile Hebel Short von Anfang an enthalten — samt Richtungsschalter? (Vorlage 14.12.2026, zweimal gegengeprüft)

*In Klartext* (E-223, wie 21 c): **Muss** = ohne den Eintrag erfüllt kein Umbau/Neubau das Zielbild — P3 sieht ihn **von Anfang an** vor ·
**Soll** = gehört zum Zielbild, darf **später** kommen (zweite Ausbaustufe) · **Kann** = nur bei geringem Aufwand. **Muss heißt vorsehen —
nicht sperren, nicht vertrauen** (E-245, E-249). Gefragt ist nicht, was heute trägt (bei Short: nichts), nicht, welche Regel einen Platz
füllt (K), und **nicht, ob Short ausführbar ist** — das ist eine eigene der fünf Angaben je Zelle (E-223); sie mit der Einstufung zu
vermischen, war schon in 22 b der Grund gegen ZK4 (E-251). Zwei Arten von Einträgen wie in 21 c: **Plätze** — die Fähigkeit des Systems,
in einer Spalte Regeln zu führen, samt Ausgabe und Verfolgung (die Regel selbst kommt später) — und **Bausteine**, die jede Regel braucht.
⚠️ **E-251 (Ziel Signal) entscheidet das nicht vorweg** — es setzt nur, dass jede Spalte Signal werden darf (wie E-247 bei 21 c).

*Das Zielbild der Zeile — aus deinen Worten und Entscheidungen* (Nutzerwort in Anführung; Text der Entscheidung als solcher gekennzeichnet):
- **(A) Short berücksichtigen, mit Schalter** — *„… füge für short einen Schalter hinzu bzw. berücksichtige short Trading bei Krypto …“*
  (E-222); Text der Entscheidung: *„das künftige System führt Long und Short getrennt schaltbar“*. Davor E-189 (24.11.): *„ich persönlich
  würde short vorerst zurücksetzen - die echte Lücke ist SPOT über einen Zyklus …“* — von E-222 für die Leistungsliste aufgehoben.
- **(B) Regeln für Einstieg, Führung, Ausstieg** — deine Kernaussage 06.11. (*„… das sollte für Einstieg, Positionsführung und Ausstieg
  sinnvoll sein“*, E-169) *(Lesart: sie nennt keine Richtung, gilt also auch für Short)* · **Meiden** als eigene Spalte (E-224, *„M1 eigene
  Spalte“*). Für Short hast du Meiden als **Ziel** gewählt (*„ZK1 alle Signal“*, E-251) — ein Wort zur **Einstufung** gibt es nicht.
- **(C) solange nicht ausführbar: mitschreiben, keine Mail, auf Abruf** (E-252, *„CS3 wie am 05.08.“*).
- **(D) gemessen mit dem Maßstab von Long, gespiegelt — Regeln eigens gefunden** (E-253, *„PS1 wie Long“* samt Klarstellung) · für jede
  Regel Text der Entscheidung E-223: *„laufende Signale werden zusätzlich beschreibend verfolgt“*.
- **(E) Schutz für gehaltene Short-Positionen** (E-255, *„HS1 ja, auch Short“*; dort entschieden: *Bau in P3*).
- **(F) Schutz am Einstieg aus der eigenen Schwankung** — Text der Entscheidung E-170 F-B: *„Schutz bleibt die eigene ATR des Assets“* (dein
  Wort: *„1 1 1 1“*); ATR-Stufe als Teil jeder Einstiegsregel (E-225). E-255 hat den Schutz am Einstieg für Short hierher verwiesen.
- **(G) ausführbar durch dich, Größe anpassbar, deine Steuerung** *(Lesart wie in 21 c: deine Worte galten REGEL0-Bausteinen, hier auf Short
  erstreckt)* — *„baue es so, dass dies einfach und flexibel angepasst werden kann“* (E-44); Kursabgleich *„Ja F-1 bis F-5 wie vorgeschlagen“*
  (E-47); Hebel-Schalter je Asset (E-45 F-d); Kern zugelassen und abgesichert (E-167).

*Mein Vorschlag (SH1) — jeder Grund stützt sich nur auf einen Zielbild-Teil:*

| Eintrag | Art | Vorschlag | Grund |
|---|---|---|---|
| **Plätze mit Richtung:** Regelwahl (welche Regel in welcher Lage auslöst), Einstieg, Führung, Ausstieg führen Short-Regeln — dieselben Plätze wie E-249, die Richtung als Angabe | Platz | **Muss** | (A), (B) |
| **Platz Meiden** für Short (Sperre vor einem Short-Einstieg) | Platz | **Muss** | (B) über E-224 — **die Stelle, an der du am ehesten anders entscheidest (SH4)** |
| **Mitschreiben und Anzeige auf Abruf:** Short-Einträge berechnet und verfolgt, Statusseite/Dashboard nur unter „alle“ | Baustein | **Muss** | (C) |
| **Richtungsschalter** `hebel_richtung_modus` (`beide` · `nur_long`), wirkt auf Versand und Standardanzeige, nicht auf das Rechnen | Baustein | **Muss** | (A) *„einen Schalter“*; (C) wirkt nur mit ihm (E-252). Besteht (`config.py`, `ui/app.py`), wird übernommen (E-222); seine zwei Wirkstellen baut P3 neu |
| **Erfolgsmessung und Bewährung** je Short-Regel: Messstand, Erwartungsband, Stoppkriterium, Monatsstand (E-200 B), Bewährungsstand als Zusammenfassung auf der Statusseite (E-252) | Baustein | **Muss** | (D). Deine Hebel-Trades in EUR fehlen, solange Short nicht ausführbar ist |
| **ATR-Stufe für Short:** Hebelstufe und Liquidationsgrenze **über** dem Kurs aus der eigenen Schwankung, Teil jeder Short-Einstiegsregel | Baustein | **Muss** | (F) |
| **Positionen aus Bitpanda für Short** und **H15 für Short** (Umbau des Positionswegs) | Baustein | **Muss** | (E) — und so in E-255 entschieden (*Bau in P3*) |
| **Ausführbarkeit Short:** Kurs bei Bitpanda gegen den Messkurs; Hebelangebot Short als Daten (`/v1/margin/leverage-multipliers`, E-254) oder Hinweis | Baustein | **Muss** | (G) |
| **Positionsgröße, Hebel-Schalter je Asset, Kern-Absicherung** (Rückfrage, Warnzeile, Kern-Lücke rot) für Short | Baustein | **Muss** | (G) *(Lesart)*; ob der Hebel-Schalter je Richtung getrennt sein muss: Bau |
| *nicht eingestuft:* Stellung **`nur_short`** | — | — | Bau, wie E-222 (*Folgerung*). ⚠️ *„getrennt schaltbar“* (Text der Entscheidung) spricht eher dafür, dass sie zum Zielbild gehört — willst du sie eingestuft haben, ist das eine eigene kurze Frage |
| *nicht eingestuft:* welche Short-Regeln die Plätze füllen (Kern-Short nur mit Änderung von E-156, E-170 F-C; K38 Kurs × OI, F4 Funding, W-XVI Liquidationen) | — | — | **K** bzw. Rückstand (E-195, E-206, E-216) |
| *nicht eingestuft:* **Mitschreiben der Liquidationen** (Binance-Protokoll, W-XVI K4) — bei Short läge die Gefahr eines Squeeze (Kurs schießt hoch, Shorts werden zwangsgeschlossen) nahe | — | — | wie MH5 (in E-249 nicht gewählt): kein Zielbild-Wort; E-195 (Bau nach dem Grundsatz, NB-Probe, eigenes Ja) |
| *nicht eingestuft:* Erinnerungen (24 h, 72 h) und Korrekturmail | — | — | **R** (E-248, E-255) |
| *nicht eingestuft:* Regelwahl aus der langsamen Lage — eine Short-Regel, die nur im fallenden Markt trägt, wäre eine Wette auf die Marktphase (Spannung zu *kein Deckel aus Markt oder Makro*, E-170 F-B) | — | — | **F** |
| *nicht eingestuft:* gemeinsame Frage Hebel Long + Short — (a) Messnorm oder B1–B7, (b) Niveau-Freigabe brutto | — | — | vorgemerkt nach 22 f (E-253) |
| *nicht eingestuft:* Melder für eine gehaltene Short-Position vor dem Umbau (Bauhinweise (a)–(c), E-255) | — | — | Bau |

*Soll und Kann bleiben im Vorschlag leer* — Soll am ehesten der Platz Meiden (SH4).

*Machbarkeit und Prüfbarkeit — Fakten zur Angabe „ausführbar“, kein Grund für die Einstufung:*
- Für Short gibt es **keine REGEL0-Form**. Übernommen werden der Rechenteil von H15 (kann Short, E-255) und der Schalter (E-222); alles
  andere ist für Short neu: Positionsweg (`importer/hebel_buch.py` schreibt `richtung="LONG"` fest), Messstand (`agent/regel0_messstand.py`
  überspringt Short), ATR-Stufe (`hebel_anker` in `agent/regel0_rechnung.py` prüft die Liquidation nur unter dem Tief).
- Die Mess-Sperre für Short (`messnorm.Lage`) fällt frühestens in P3, vor der ersten Short-Messung, mit Selbsttest (E-253). Bis eine Regel
  trägt, sind die Plätze **Rahmen ohne Inhalt**; die ATR-Werte für Short sind ungemessen (gespiegelte Tabelle, Kern-Short Schritt 2, nie
  begonnen).
- ⚠️ **Positionsweg und Ausführbarkeit für Short lassen sich vor Bitpandas Start nicht im Betrieb prüfen** — Bitpanda bietet Short nicht an
  (Hilfeseite *„future update“*, ohne Datum, E-222; Werkzeug-Doku *„not available yet“*, E-254), offen ist, über welche Wallets es bucht
  (E-255). P3 prüft den **Rahmen** getrennt vom **Inhalt heute** (E-223); dass Labor-Prüfung hier nicht als bestanden gilt (*Labor-only ist
  Fail*), heißt *(Lesart)*: P3 kann diese Teile **vorsehen**, ihr Betriebsnachweis folgt mit Bitpandas Start.

*Möglichkeiten — eine Entscheidung: welche Einstufung übernimmst du?* (was du merkst · Wirkung · Nachteil; **heute merkst du nichts, Betrieb
unverändert**)
- **SH1 — wie vorgeschlagen, alles Muss** (*Empfehlung*). *Wirkung:* P3 baut das Hebelsystem für Short von Anfang an mit — Plätze,
  Mitschreiben, Schalter, Messung, Schutz am Einstieg und für Positionen, Ausführbarkeit; deckt sich mit E-255 (*Bau in P3*). *Nachteil:*
  Gerüst ohne Inhalt; der Positionsteil und die Ausführbarkeit bleiben bis zu Bitpandas Start im Betrieb ungeprüft.
- **SH2 — wie SH1, aber Positionsweg/H15 Short und Ausführbarkeit Short Soll.** *Wirkung:* P3 beginnt mit dem, was an Signalen hängt; der
  Positionsteil kommt in der zweiten Stufe mit Bitpandas Start. *Nachteil:* **ändert E-255** (dort *Bau in P3*); begründet die Einstufung mit
  der Ausführbarkeit — genau die Vermischung, die du in 22 b verworfen hast; Short einschalten (`beide`) ginge erst nach der zweiten Stufe
  (E-252, *Folgerung*).
- **SH5 — wie SH1, nur die Ausführbarkeit Short Soll.** *Wirkung:* E-255 bleibt unberührt; Kursabgleich und Hebelangebot Short kommen später.
  *Nachteil:* dieselbe Vermischung wie SH2, im Kleinen; vor `beide` bräuchte es sie trotzdem.
- **SH4 — wie SH1, aber der Platz Meiden Soll.** *Wirkung:* P3 beginnt bei Short mit Einstieg, Führung, Ausstieg. *Nachteil:* die Spalte, die
  du für alle Zeilen gewählt (E-224) und für Short als Ziel bestätigt hast (ZK1), käme später — gestützt nur darauf, dass ein Wort zur
  Einstufung fehlt.
- **SH3 — nur der Schalter Muss, der Rest der Zeile Soll.** *Wirkung:* kleinstes P3, gestützt auf E-189 (*„die echte Lücke ist SPOT“*).
  *Nachteil:* E-189 ist für die Leistungsliste aufgehoben (E-222); ändert E-255; das Mitschreiben (CS3) begänne erst in der zweiten Stufe —
  ohne Strecke im Betrieb, wenn Bitpanda startet.
- **SH0 — zurückstellen, bis Bitpanda Short anbietet.** *Nachteil:* CS3 ist gerade für den Fall „nicht ausführbar“ entschieden; P3 baute
  ohne Vorgabe.

*Meine Empfehlung:* **SH1.** Jeder Eintrag stützt sich auf einen Teil deines Zielbilds; die Ausführbarkeit ist eine eigene Angabe und kein
Grund, etwas später einzuplanen — und den Positionsteil hast du in E-255 schon für P3 entschieden. Der ehrliche Preis: ein Gerüst, dessen
Positionsteil erst mit Bitpandas Start im Betrieb geprüft werden kann. *Wenn P3 bei Short kleiner beginnen soll:* **SH4** (nur Meiden
später).
Keine Messung in P2 (E-216). **Kein Code, Betrieb unverändert.**

*Gegenprüfungen 14.12. eingearbeitet:* Maßstab nicht mehr „wie Long“, jeder Grund aus einem Zielbild-Teil, (F) Schutz am Einstieg und (G)
Ausführbarkeit/Steuerung als Lesart ergänzt · Gründe aus heutigem Stand, Bauaufwand und Prüfbarkeit gestrichen (Ausführbarkeit ist eigene
Angabe, E-223/E-251) · kein unterstelltes Motiv · „vor `beide`“ als Folgerung · Quelle „ohne Datum“ E-222 · Meiden: Ziel bestätigt (ZK1), Wort
zur Einstufung fehlt · Machbarkeit (keine REGEL0-Form, H15-Rechenteil und Schalter übernommen) · `nur_short` beim Bau, als mögliche eigene
Frage · R-, W-XVI- und F-Zeile · SH2 „ändert E-255“ · SH5 neu · Fachwörter erklärt. *Zwischenstand:* die erste Neufassung hatte SH2
empfohlen — die zweite Prüfung zeigte, dass sie Einstufung und Ausführbarkeit vermischt und E-255 ändert.

**Entschieden 14.12.2026 (22 f):** *„SH1 alles Muss“* — alle Plätze mit Richtung, Mitschreiben, Richtungsschalter, Erfolgsmessung,
ATR-Stufe, Positionen/H15 und Ausführbarkeit für Short sind Muss; Soll und Kann leer; `nur_short` beim Bau → **E-256**. Damit sind die
Fragen des Füllens der Zeile Hebel Short (22 a–22 f) entschieden.

### 27.24 Gemeinsame Frage Hebel Long + Short, Teil (a): nach welchen Regeln „trägt“ eine Hebel-Regel — Messnorm oder B1–B7? (14.12.2026, zweimal gegengeprüft; Runde 2 auf deine Rückfrage, zweimal gegengeprüft; **entschieden: MA6b → E-257**)

*Begriffe:* **Messnorm** — das Mess-Regelwerk des Projekts (`messnorm.py`, seit 06.09., Standard 09.09.) · **B1–B7** — die Kriterien,
mit denen der Hebelneubau sein Einstiegssignal bestätigt hat · ⚠️ **zweimal „Kern“:** der **Signal-Kern** ist das rsi-Ersteintritts-Signal
über **alle** Assets (2.688), aus dem REGEL0 wurde; die **Klasse Kern** ist BTC/ETH/SOL (E-222) — „Kern“ ohne Zusatz meint hier die Klasse ·
**Nullwelt** — dieselbe Messung ohne echten Zusammenhang (wie gut wäre Raten gewesen?) · **Nullpunkt** — das Mittel der Nullwelten ·
**P90** — der Wert, den nur jede zehnte Nullwelt übertrifft · **Block** — Stück zusammenhängender Tage, das beim Unsicherheitsband
gemeinsam gezogen wird · **Trennschärfe** — die kleinste eingepflanzte Wirkung, die die Anlage in mindestens 4 von 5 Ziehungen findet ·
**KEIN BEFUND** — die Messung hätte eine Wirkung dieser Größe gar nicht sehen können · **Ballung** — Signale, die sich an wenigen
Markttagen häufen · **unverzerrt** — Assetmengen samt eingestellter Werte (ohne Überlebensauswahl), **bestand** — nach heutigem Bestand.

*Was feststeht:*
- **Entschieden ist:** Prüfmaßstab jeder Zelle ist die **Messnorm** (E-223; Ausnahme die seltenen Hinweise Spot Kern, E-242); für Hebel
  Long mit **Messfenster je Regel** (E-225, E-247); Short folgt gespiegelt (E-253). (a) fragt also, ob es dabei bleibt und **in welcher
  Gestalt** — und, wie in 22 d angekündigt, **gegen welchen Nullpunkt**.
- **Berichtigung meiner Vorlage 22 d:** dort habe ich die Messnorm mit ihrem **Querschnitts-Rechenweg** gleichgesetzt (*„Ihr Kern ist ein
  Vergleich nach Fünfteln im Querschnitt“*, so auch in E-253). Das war zu eng. Der Modulkopf von `messnorm.py` nennt die Norm als Regeln
  „Z bis W“ — darunter **N: „NULLKONTROLLE auf derselben Struktur“**; der Rechenweg ist eine Umsetzung davon:
  - **die Regeln:** Zielgröße je Lage (Hebel-Einstieg: `barriere`, Ziel vor Stop, als Mittel) · Menge mit Dosis-Wirkung · Kalendertag als
    Klammer · Kosten 0 (Regel 2) · Band über Blöcke `max(15 T, 3 × H)` mit Prüfung der Abhängigkeit · unter **20 Blöcken KEIN BEFUND** ·
    Nullkontrolle, Bezug **Nullpunkt** · **Trennschärfe** durch Pflanzung · Urteilsstufen · Pflichtangaben; dazu die stehenden Messregeln
    (Selbsttest **vor dem ersten Blick** bei jeder neuen Nullwelt, je Handel **und** je Tag, Geltungsbereich im Urteilssatz E-141,
    Spiegelprobe auf dem Ereignis 2.603).
  - **der Rechenweg** `messnorm.pruefe`: eine **Beitragsmessung im Querschnitt** — je Kalendertag die freien Werte gegen alle, das obere
    (oder untere) **Fünftel** nach einer Kennzahl gesperrt (`messe_regel_wirksamkeit.wirkung`, Grenze 0,80); die Nullwelt mischt die Ränge
    je Tag. *Fakt:* bei drei Werten je Tag bleiben zwei frei, der Rechenweg braucht drei — **die Klasse Kern fällt Tag für Tag heraus**;
    für die gepoolten Altcoins ist er rechenbar.
  - Die **Selbsttests** (2.204, 2.485) und die Eichung des Bezugs „Nullpunkt“ (2,7 % Fehlalarm bei 2,5 % Soll) liefen auf dem Querschnitt
    mit gemischten Rängen (`messnorm_auswahl.pruefe_auswahl`). Für eine andere Nullwelt gelten sie nicht von selbst.
- **B1–B7** (Voranalyse Kern-Short §3) — B1 über dem Normal (dem erwarteten Ergebnis ohne Signal) in **2025 und 2026 je einzeln** · B2
  über dem **P90** der Nullwelt · B3 B1 und B2 in ≥ 3 von 4 Mengen, laufen bestand und unverzerrt auseinander, **gilt unverzerrt** (E-30)
  · B4 ≥ 60 % der Assets (mit ≥ 20 Einstiegen) über dem Normal · B5 mit/ohne 10./11.10.2025 · B6 **Tagesblock**-Band, untere Grenze > 0 ·
  B7 Spiegel (nur Kern-Short). Dazu der Ablauf: **Wahl auf 2024, einmal ungesehen bestätigt** auf 2025-01..2026-08, mit R-R11-Reproduktion.
  Die Nullwelt ist schon **zeitlich** (rollierende Modelle auf verschobenem rsi je Asset).
- **Was B1–B7 geleistet haben — und was nicht:**
  - **Regime:** der Signal-Kern **bestand B1** (2025 +0,024..+0,034) — und war trotzdem Juli–Dezember 2025 überwiegend negativ (2.688);
    das Hebelkonto verlor genau dort (2.694: *„Verlust sitzt im Regime: Juli-Dezember 2025 x0,56..x0,80“*). Eine Hürde je
    **Kalenderjahr** hat den Regime-Schaden nicht verhindert. Vorab erkennbar ist das Regime bisher nicht (2.599).
  - **Robustheit:** REGEL0 bestand B1–B7 und erwies sich danach als **nicht robust** — der Vorsprung kam allein aus der Reife-Regel am
    Datenbeginn (E-139); als Hebel-Signalgeber *„nicht geeignet“* (E-140). B1–B7 haben das nicht erkannt; gefunden hat es Messplan R mit
    Tagesblock-Rang und **je Tag** (beide Kriterien 0 von 6).
  - **Bezug:** gegen den Nullpunkt statt gegen 0 hätten unverzerrt:2 und :3 schon bei der Festschreibung nicht bestanden (E-36-Nachtrag,
    E-141). *Was daraus für REGEL0 heute folgt, ist Frage **R**.*
- **Vorläufer der Messnorm in der Zeit:** L-2 (25.10., `p90`) — Nullwelt aus Zufallsstunden derselben Coins, Tagesblock-Band gegen den
  Nullpunkt, ≥ 20 Blöcke, Trennschärfe als Auflösungskurve, Urteilsstufen. ⚠️ Kein sauberer: das „trägt“ verlangte zusätzlich *netto über
  0* (wegen Regel 2 nachträglich berichtigt), und der **Selbsttest** prüfte die Ballung nicht (Zufallsstunden statt Zufallsregeln mit
  erhaltener Ballung, wie seit Messplan R verlangt, `p83`). Auflösung auf der Klasse Kern, 24 h: geplant 0,62 Pp, im Selbsttest 1,0 Pp —
  ein REGEL0-großer Effekt (rund 0,55 %) ist **nicht sicher** auflösbar (E-247).

| | Messnorm | B1–B7 |
|---|---|---|
| Bezug | **unterer Rand** des Bands über dem **Nullpunkt** | **Punktwert** über **P90** (B2) und Tagesblock-Band über **0** (B6 — von E-141 als Fehler festgestellt). *Welche Prüfung strenger ist, ist ohne Messung nicht zu sagen.* |
| Mindestumfang | **< 20 Blöcke → KEIN BEFUND** | für das Urteil keiner |
| Trennschärfe | Pflicht — trennt *trägt nicht* von *nicht sichtbar* | keine |
| Wahl / Bestätigung | nicht geregelt (Messplan je Regel) | Wahl 2024, **einmal ungesehen** bestätigt |
| Jahre | getrennt **ausweisen** — dein Wort 30.10.: *„… die Erwartung dass diese das gleiche Ergebnis liefern sollen ist nicht realistisch. Das gilt m.E. fuer alle Messungen …“* | **Hürde** je Jahr (B1) |
| Mengen | Geltungsbereich im Urteilssatz | Hürde ≥ 3/4, **Urteil auf unverzerrt** (B3) |
| je Asset | — | Hürde (B4) |
| Spiegel | Spiegelprobe auf dem Ereignis | B7 |

- **R-R11:** was unter B1–B7 gemessen ist (2.688, 2.696) und die Simulationen unter eigenen Kriterien (2.690, 2.703) bleiben in ihrem
  Maßstab gültig. Ein Wechsel des Maßstabs widerruft nichts.

*Was (a) entscheidet:* nach welchen Regeln eine Hebel-Regel in P3 „trägt“ — Long und Short, Kern und gepoolt (E-222, E-250) — **und
gegen welchen Bezug** (Nullpunkt, P90 oder 0). Es **berührt** E-247 (dessen Lesart *„der Kern erreicht die Blockzahl der Messnorm“* setzt
die zeitliche Form schon voraus) und E-253 (die Beschreibung „Fünftel im Querschnitt“ bekäme einen Nachtrag).
*Was nicht:* ob zusätzlich ein Niveau verlangt wird (**(b)**, folgt) · REGEL0 heute (**R**) · welche Regeln gemessen werden (**K**) · ob ein
Querschnitts-Fünftel (etwa `oi_aenderung`, die einzige registrierte Sperre, E-224) beim Hebel als Sperre zulässig ist — die Regel-3-Frage
aus E-247 (Lesart), bleibt bei **K** · Werte (kein `x`, kein Stop). **Heute: nichts** — keine Messung in P2 (E-216), kein Code, Betrieb
unverändert.

*Möglichkeiten* (Wirkung · Nachteil · was es für dich heißt):
- **MA1 — die Messnorm-Regeln, mit einer Nullwelt in der Zeit** — *Empfehlung; als Möglichkeit neu, Vorläufer L-2 (`p90`) und Messplan R
  (`p83`).* Es bleibt bei der Messnorm, präzisiert für Hebel-Regeln:
  - **Nullwelt:** dieselbe Regel zu zufälligen Zeitpunkten derselben Assets, mit erhaltener Ballung; eigener Selbsttest vor dem ersten
    Blick, auch für den Bezug. Den Querschnitts-Rechenweg gibt es weiter für Beiträge im Querschnitt.
  - **Bezug:** der **Nullpunkt selbst** — das Band muss über dem Mittel der Nullwelt liegen. Die Untergrenze 0 aus dem Querschnitt
    (`max(0, nullpunkt)`) wird **nicht** übernommen: in der Zeit ist der Nullpunkt bei einer Größe in R die Drift (bei `barriere` die Grundquote, dort stellt sich die Frage nicht), und `max(0, Drift)` wäre für Long (Drift
    negativ, 2.597) still eine Niveau-Freigabe, für Short nicht — eine Schieflage gegen E-253. Ob ein Niveau verlangt wird, entscheidet (b).
  - **Ablauf:** Wahl auf einem Fenster, **einmal ungesehen bestätigt** (von B1–B7 übernommen, Pflicht); **Urteil auf unverzerrt**, bestand
    nur Auskunft (B3, Grundgesamtheit-Regel).
  - **Pflichtauskunft**, keine Hürde: Jahre und Halbjahre (B1), je Asset (B4), mit/ohne Black Swan (B5), je Handel und je Tag.
  - Anders als E-242 **keine** eigene, weichere Stufe.
  *Wirkung:* ein Maßstab im ganzen Projekt, symmetrisch für Long und Short; *nicht sichtbar* und *trägt nicht* werden getrennt; die Klasse
  Kern wird **rechenbar** (Blockzahl reicht; Auflösung grob, ≈ 0,6–1,0 Pp); für Regeln in der Zeit entfällt die Spannung zu Regel 3.
  *Nachteil:* (1) **kein Regime-Schutz:** eine Regel kann „Signal“ werden, die in einem Halbjahr verloren hätte — Regeln je Lage (**F**)
  sind offen, und das Regime war bisher nicht vorab erkennbar (2.599); bis dahin bleibt nur die Auskunft, der Schutz liegt bei (b) und
  bei der Simulation mit Verlustserie (wie 2.690/2.694); (2) **Bau in P3:** die zeitliche Form gibt es nur in einzelnen Messskripten,
  nicht als ein Rechenweg in `messnorm` — Ausgangspunkt `p90` plus Ballungs-Selbsttest nach `p83`; offen, wie eine Regel in der Zeit ihre
  Blöcke zählt (`messnorm` zählt nur Tage mit Werten); dazu der Ort der Short-Sperre (E-253); (3) **seltene Regeln** (Meiden, Termine)
  bleiben oft KEIN BEFUND und können so nicht „Signal“ werden (E-247 warnt davor) — eine Ereignis-Stufe wie E-242 wäre eine eigene Frage,
  wenn eine solche Regel ansteht; (4) Ergebnisse unter B1–B7 sind nicht unmittelbar vergleichbar (R-R11).
  *Für dich:* ein Signal kann kommen, obwohl die Regel in einem Halbjahr verloren hätte — die Mail sagt es dir.
- **MA5 — wie MA1, dazu „nicht schlechter als Raten“ je Jahr (Punktwert)** — *neu eingebracht.* Der Punktwert muss in jedem Jahr des
  Prüffensters den Nullpunkt erreichen. *Wirkung:* nimmt den Gedanken von B1 auf — und ist **strenger** als B1, weil der Nullpunkt in der
  Prüfzeit über 0 lag (+0,013..+0,017, 2.688). *Nachteil:* eine Punktwert-Hürde ohne Band entscheidet im Rauschen — ein volles Jahr hat
  höchstens ≈ 24 Blöcke, ein Teiljahr oder eine seltene Regel weniger (L-2 2023: 7–10 Blöcke); „Jahr“ ist eine Kalendergrenze, kein
  Regime — den Gegenwind im 2. Halbjahr 2025 hätte sie so wenig gefangen wie B1; Spannung zu deinem Wort vom 30.10. (*Lesart:* du sprachst
  von 2022 gegen 2026, ich wende es auf Jahre im selben Prüffenster an). *Für dich:* weniger Signale, ohne dass die gefährlichen Halbjahre
  sicher wegfallen.
- **MA5b — wie MA1, dazu „nicht nachweislich schädlich“ je Teilzeitraum (mit Band)** — *neu eingebracht.* In keinem Halbjahr oder Jahr mit
  ≥ 20 Blöcken darf das **ganze Band unter** dem Nullpunkt liegen. *Wirkung:* sperrt nur, was in einem Abschnitt belegt schadet — nicht im
  Rauschen. *Nachteil:* bei breiten Bändern fällt fast nie etwas durch, der Schutz ist schwach; Halbjahre erreichen 20 Blöcke kaum
  (≈ 12). *Für dich:* praktisch wie MA1, mit einer Notbremse für den klaren Fall.
- **MA2 — B1–B7 statt der Messnorm, für den ganzen Hebel.** *Wirkung:* knüpft unmittelbar an die Messungen des Signal-Kerns (2.688) und
  Kern-Short (2.696) an; Wahl und ungesehene Bestätigung sind eingebaut. *Nachteil:* B1–B7 haben REGEL0 bestehen lassen, die sich danach
  als nicht robust erwies (E-139), und den Gegenwind 2025 durchgelassen (2.688/2.694); kein Mindestumfang, keine Trennschärfe; B6 gegen 0
  schon einmal als Fehler aufgefallen (E-141); zwei Maßstäbe im Projekt, deren Urteile nicht vergleichbar sind — gegen das Nutzerwort im
  Modulkopf (06.09.: *„… Regeln und Standards haben, die eine saubere Abgrenzung erlauben …“*); E-223, E-247, E-253 wären zu ändern.
  *Für dich:* Urteile wie bisher im Hebelneubau — mit denselben blinden Flecken.
- **MA3 — beides als Hürde** (Messnorm **und** B1–B7). *Wirkung:* was besteht, hat beide bestanden. *Nachteil:* B1 je Jahr ist unter der
  Messnorm oft nicht entscheidbar (≤ 24 Blöcke je Jahr), B2/B6 prüfen den Bezug noch einmal anders — doppelte Hürde, kaum eine Regel kann
  bestehen; den Regime-Schaden 2025 hätte es trotzdem nicht verhindert. *Für dich:* sehr wahrscheinlich nie ein Hebel-Signal.
- **MA4 — je Regel im Messplan wählen** (P3). *Wirkung:* jede Regel bekommt die Form, die zu ihr passt. *Nachteil:* die Wahl des Maßstabs
  je Regel ist die Beliebigkeit, gegen die die Messnorm gebaut wurde (*„Elf Messungen in zwei Tagen haben elf Mal die Grundlage neu
  gewaehlt“*); Long und Short nur zufällig vergleichbar. *Für dich:* jedes Urteil braucht eine eigene Begründung des Maßstabs.
- **MA0 — die Messnorm nur im heutigen Rechenweg** (Querschnitts-Fünftel). *Wirkung:* kein neuer Rechenweg, die Selbsttests gelten.
  *Nachteil:* die Klasse Kern ist nicht messbar, eine Regel in der Zeit wie REGEL0 nicht abbildbar; Hebel-Signale gingen nur aus Fünfteln
  der gepoolten Altcoins hervor, nahe an Regel 3 (E-247, Lesart); widerspricht der Lesart von E-247. *Für dich:* für BTC/ETH/SOL nie ein
  Hebel-Signal.

*Meine Empfehlung:* **MA1.** Die Messnorm-Regeln sind das, was das Projekt aus den Fehlern im September und Oktober gelernt hat:
**Mindestumfang** und **Trennschärfe** fehlen in B1–B7, ihr Bezug (B6 gegen 0) war schon einmal falsch, und die beiden Schwächen, die B1–B7
nicht gefunden haben (REGEL0 nicht robust, Gegenwind 2025), fand erst die Prüfung je Tag mit Tagesblock-Rang. Was an B1–B7 gut ist — Wahl
und ungesehene Bestätigung, Urteil auf unverzerrt — übernimmt MA1 als **Pflicht**; Jahre, je Asset und Spiegel bleiben sichtbar. Der ehrliche
Preis ist das **Regime**: MA1 sperrt eine regimeabhängige Regel nicht, es zeigt sie — eine Hürde je Kalenderjahr (MA5, auch B1) hätte 2025
aber ebenso wenig gefangen. Wer eine Notbremse für den klaren Fall will, wählt **MA5b**. **Was du merkst, heute: nichts.** Kein Code,
Betrieb unverändert. Danach: Teil **(b)** (Niveau-Freigabe brutto).

*Gegenprüfungen 14.12. eingearbeitet:* Messnorm als Regeln und Rechenweg statt „Fünftel im Querschnitt“ (Berichtigung 22 d, Modulkopf N) · zwei Bedeutungen von „Kern“ getrennt · Regime als Hauptschwäche von MA1 offen, F offen und Regime nicht vorab erkennbar (2.599) · B1 hat den Gegenwind 2025 nicht verhindert (2.688/2.694), REGEL0 bestand B1–B7 und war nicht robust (E-139/E-140) · MA5 strenger als B1 (Nullpunkt über 0), MA5b gebändert neu · Bezug: Nullpunkt ohne Untergrenze 0, sonst Niveau-Freigabe für Long (b) · Urteil auf unverzerrt, Wahl/ungesehene Bestätigung als Pflicht · L-2 als Vorläufer mit Mängeln (netto, Selbsttest ohne Ballung) · Kern „rechenbar“, Auflösung grob · seltene Regeln und Blockzählung als Nachteil · Regel 3 nur „nahe/Spannung“ (Lesart E-247), Fünftel-Sperre bei K · 30.10. als Lesart · Berührung E-247/E-253/R benannt.

#### 27.24 Runde 2 — was Messnorm und Ausgangsbasis nicht sehen (Vorlage 14.12.2026, zweimal gegengeprüft)

Deine Rückfrage 14.12.: *„ok M1 erscheint aus der Auswahl als besster weg - was mir hier fehlt wäre eine Alternative da wir aktuell davon
ausgehen dass die Messnorm und die Ausgangsbasis der korrekte Ansatz ist - aber was wenn wir andere Ansätze dadurch nicht prüfen bzw.
ausgeschlossen werden? Was sagst du als experte ?“*

**In einem Satz:** wir verstecken bekannte Wirkungen verschiedener Art in alten Daten und zählen, wie oft die Messung sie findet — und wie
oft sie etwas meldet, wo nichts ist. Das beantwortet die Hälfte *Messnorm*; die Hälfte *Ausgangsbasis* (welche Daten, welche Länge,
welches Universum) prüft keine Messanlage — dafür steht unten eine eigene Folgefrage **(a2)**.

*Begriffe:* **Sichtbarkeitskarte** — je Form und Größe einer Wirkung: wie oft findet die Anlage sie, wie oft meldet sie fälschlich etwas
(Beispiel: *„Wirkung nur im Gegenwind, Größe +2 Pp Trefferquote: zu 40 % gefunden, 3 % Fehlalarm“*) · **still blind** — die Anlage sagt
„trägt nicht“, obwohl sie die Wirkung gar nicht hätte sehen können (offen blind ist dagegen KEIN BEFUND — das meldet sie selbst) ·
**Regeltyp** — eine Einordnung allein aus der Regeldefinition (etwa Richtung, Messfenster), die festlegt, welcher Maßstab urteilt ·
**Treueprobe** — prüft, ob eine künstliche Welt die echten Daten nachbildet · **Holm** — hebt die Hürde an, wenn mehrere Tests laufen.

*Was feststeht:*
- **Die Messnorm meldet ihre Grenzen offen** — für die Formen, die eingepflanzt wurden (KEIN BEFUND, TRÄGT NICHT BIS X). Für Formen, die
  nie eingepflanzt wurden, weiß niemand, ob sie sie sähe. Sie gilt als eher übervorsichtig (2.485: 1 von 100 Fehlalarmen bei 5 % Soll —
  gemessen auf einer Kunstwelt, Querschnitt).
- **Der Grundgedanke ist im Hebel-Pflichtablauf schon Pflicht** (`Regelwerk_Hebel_Bewertung_27_09.md`, Fassung 28.09.): Nullwelt durch
  Zeitverschiebung, gemeinsam für Marktmerkmale (Schritt 12) · Positivkontrolle in eine **wirkungslose, zeitverschobene Kopie** (16) ·
  Regeltest mit Zufallsmerkmalen und gepflanzter Wirkung vor der Verwendung (17) · Schritt 25: *„sonst ist trägt nicht ein Befund über die
  Messform, nicht über den Beitrag“*. MA1 übernimmt davon den eigenen Selbsttest. **Neu wäre nur:** eine Karte über **mehrere Formen**
  statt einer, und eine **Liste** der Maßstäbe.
- **Einzelne Formen sind schon mit Fehlalarm und Fundquote geprüft:** gleichmäßige Verschiebung (2.204) · Ballung (Messplan R, `p83`:
  Zufallsstunden 30 % Fehlalarm, Tagesblock-Rang 1 %, E-139) · Regime (E-151) · Regeltest (2.675). Eine **systematische** Karte fehlt.
- **Belegte stille Blindstelle:** die Kombination als Kurvenmodell (K1 Schritt 2) fand eine Wirkung erst ab +0,16, gesucht waren
  +0,03…+0,06 — *„trägt nicht“* war ein Befund über die Messform (2.677, Schritt 25).
- **Künstliche Welten sind gefährlich:** eine war **sechsmal präziser** als die Wirklichkeit (2.212) — eine zu glatte Welt zeigt zu
  **wenig** Blindstellen; der bessere Prüfstand sind die echten Daten, gemischt (2.213). `selbsttest_welt.py` verbietet darum, mit der
  eigenen `pflanze` der Norm zu prüfen (*„prüft den Mechanismus mit sich selbst“*).
- **Maßstäbe gibt es schon mehrere** — Stand nach Durchsicht, keine Inventur:

| Maßstab | gebaut | geeicht (Fehlalarm + Fundquote) |
|---|---|---|
| Messnorm-Rechenweg im Querschnitt (Selbsttests über `messnorm_auswahl.pruefe_auswahl`) · `verbilligung` · Randmaßstab (`messnorm_rand.py`, 2.118) | ja | ja (2.204; 2.485 nur Fehlalarm) |
| Hebel-Pflichtablauf (Fassung 28.09.) · Messplan R (`p83`) | ja | ja (Regeltest 2.675; Ballung E-139) |
| synthetische Welten mit Treueprobe, Tor 1 (E-180–E-182; Trendfolge M-C: **trägt nicht**) | ja | ja |
| B1–B7 des Hebelneubaus | ja | **nein** (keine Trennschärfe, kein Mindestumfang — Runde 1); gültig nur für ihre alten Befunde (R-R11) |
| beschreibende Erfolgsmessung (E-170 F-A, `g18_m0_erfolgsmessung.py`) | Skript | beschreibend, kein Urteil |
| Ereignis-Maßstab Spot Kern (E-242) · Paar-Nullwelt (E-243) · Bewährung im Betrieb (E-200 B) | nein (entschieden) | offen |
| zeitliche Messnorm für Hebel-Regeln (MA1) | Vorläufer `p90`, `p83` | vorgeschlagen |

*Die Formen, die MA1 still übersehen könnte* (Einschätzung; die Probe soll sie messen):

| # | Form | warum | Stand | berührt |
|---|---|---|---|---|
| 1 | **Größe und Geometrie** | `barriere` zählt *Ziel vor Stop* (Code: *„blind fuer 'wieviel ist zu holen'“*): blind für die Größe **jenseits** des Ziels, für eine Wirkung bei **anderer** Ziel/Stop-Geometrie, und grob, weil Ja/Nein. *Nicht* blind für wenig Treffer mit großem Ziel — die Nullwelt rechnet mit derselben Zielregel¹ | als Auskunft teils abgedeckt (Pflichtablauf Schritte 4 und 14: Lift, Rand); Trailing bewusst draußen (2.656) | **(b)**, Führung/Ausstieg (E-224) |
| 2 | **nur in einem Regime** | über das Fenster verdünnt | L2-a nicht entscheidbar — 72 Regimewechsel in 12 Jahren, Auflösung erst +3 Pp/Woche (E-151) | **F**, Datenmenge |
| 3 | **Kombination** | messbar als eine Regel (2.121), aber das Kurvenmodell war zu grob (2.677); und Kombinationen aus **einzeln Verworfenen** entstehen nie (E-156, E-170 F-C). Dein Wort 27.09.: *„Das System basiert grundsätzlich darauf, dass ein Beitrag selbst schwach ist, aber in Kombination der Effekt stärker ist.“* | belegt still blind (2.677) | **K** |

¹ *Berichtigt meine Antwort im Gespräch vom 14.12.*

*Nicht in der Probe, weil keine stille Blindstelle der Messform:* **seltene Ereignisse** (Kaskaden, Termine) — unter 20 Blöcken meldet die
Norm **offen** KEIN BEFUND; gepoolt kann es reichen (Termin ≤ 1 T: ≈ 71 Blöcke, Arm vorgemerkt, E-178); sonst nur mehr oder unabhängige
Daten (E-200 A, Weg wie E-242) · **nicht-mechanische Ansätze** — „Signal“ erst, wenn sie als vorab feste Regel vorliegen; die langsame Lage
ist heute Information (E-170 F-B); ob die Marktlage Regeln wählt, ist **F** · **kleinere Position bei schwächerem Beleg** — der gleiche
Positionswert ist ein anpassbarer Startwert (E-44, zu R über E-249); eine Abstufung nach Beleg wäre eine Änderung der Stufen (E-223), keine
Frage des Maßstabs.

*Die Möglichkeiten zur Messform* (kombinierbar mit MA5b wie MA1; die Möglichkeiten aus Runde 1 gelten unverändert):
- **MA6b — MA1, dazu eine Formenprobe im ohnehin nötigen Selbsttest, und die Maßstäbe als Register** — *neu eingebracht, Empfehlung.*
  - **Formenprobe:** der Selbsttest, den MA1 vor dem ersten Blick ohnehin braucht, pflanzt nicht nur eine gleichmäßige Wirkung, sondern
    auch die Formen **1–3** — **zweiseitig**: Fundquote je Form und Größe **und** Fehlalarm in Nullwelten, die die Struktur der Form tragen,
    aber **anders gebaut sind als die eigene Nullwelt der Anlage** (sonst prüft sie sich selbst, wie die 30 % bei der Ballung zeigen).
  - **Prüfstand:** echte Daten **vor dem 01.12.**, der echte Zusammenhang zerstört durch eine **gemeinsame, gepaarte Kalenderverschiebung**
    (Schritt 12; Mindestabstand größer als Messfenster plus Block); die Formen baut ein **eigener Generator**, unabhängig von `messnorm`,
    ihre wahre Größe wird nachgemessen. Die Ballung als vorab festgelegtes **Band von Mustern** (REGEL0-Muster vor dem 01.12. und
    Extremfälle). Künstliche Welten nur, wo eine Form es verlangt (Regimelänge), mit Treueprobe. Scheitert die Treue: **abbrechen, nicht
    nachkalibrieren** (2.212) — die Form bleibt in der Karte *ungeprüft*. Scheitert ein Lauf an **meinem** Parameterfehler: korrigieren,
    wiederholen, berichten (deine Vorgabe 11.10.).
  - **Vorab festgelegt:** die Einheit ist die der Zielgröße (bei `barriere` Δ-Trefferquote; Renditen wie REGEL0 ≈ 0,55 % werden umgerechnet);
    gepflanzt als Kurve; **blind** = Fundquote unter 80 % bei der fachlich relevanten Größe; Fehlalarm-Soll aus der Stufung, mindestens
    1.000 Ziehungen.
  - **Register statt Handliste:** die Maßstäbe kommen als **erzeugtes Register** aus `bestand.py`, geprüft von `pruefe_pakete.py`, wie die
    übrigen Register; Stand durch Inventur. Je Regel **ein** urteilender Maßstab; der **Regeltyp** wird verblindet bestimmt (Kennungen,
    relative Zeit — E-200 A), vor jedem Blick committet, die Liste steht vor der ersten Hebel-Messung; ein neuer Maßstab gilt nie rückwirkend
    für schon Gemessenes; die Liste ist abschließend bis zu einer Änderung per Vorlage und deinem Ja. B1–B7 stehen nur für die Gültigkeit
    alter Befunde darin, nicht als urteilender Maßstab für neue Regeln.
  - **Was mit Verworfenem geschieht:** zeigt die Karte eine Form als still blind, bekommt ein früheres „trägt nicht“ einen **Vermerk zum
    Geltungsbereich** (*„schließt Form X bis Größe Y nicht ein“*, Muster E-200) — **nur**, wenn es mit demselben Rechenweg, derselben
    Zielgröße und demselben Messfenster gefällt wurde; heute betrifft das wenige Hebel-Urteile (L-2, Messplan R). Kein Widerruf (R-R11).
    Neu gemessen wird nur mit deinem eigenen Ja (Öffnung von E-156 wie E-179), nach Reproduktion (R-R11), auf Daten vor dem 01.12. verblindet;
    auf der Prüfzeit nur der **eine** Bestätigungstest (E-200, Holm).
  *Wirkung:* deine Frage bekommt für die Messform je Form eine gemessene Antwort; die Probe nutzt den Selbsttest, der ohnehin kommt; die
  Maßstäbe werden sichtbar und bewacht. *Nachteil:* Rechenzeit — mindestens 1.000 Ziehungen je Form × Größe × Klasse × Richtung, auf echten
  Daten mit Tagesblock: **Tage**, nur nach einer Vorprüfung (zum Vergleich: 2.485 brauchte für 100 Ziehungen auf Kunstwelten rund 1,1 h);
  Reihenfolge erst zeitlicher Rechenweg, dann Probe, dann erste Messung — ein zusätzliches Arbeitspaket vor der ersten Hebel-Messung (Frist
  und Kriterien von P3, E-206); nie vollständig — nicht gepflanzte Formen bleiben ungeprüft; zeigt die Karte, dass eine REGEL0-große Wirkung
  auf dem Kern nicht sichtbar ist, berührt das auch **R**. *Für dich:* MA1 als Regel; jede Hebel-Messung sagt, welche Formen sie sehen kann;
  zeigt die Probe eine Blindstelle, bekommst du eine Vorlage.
- **MA6 — wie MA6b, aber eine eigene, breite Probe** über weitere Formen und alle Maßstäbe der Liste, unabhängig vom Selbsttest. *Wirkung:*
  breiter. *Nachteil:* deutlich mehr Rechenzeit, für Formen, die offen KEIN BEFUND melden oder nicht zur Messform gehören (oben).
- **MA6a — nur die Formenprobe, kein Register.** *Wirkung:* weniger Bauaufwand. *Nachteil:* neue Maßstäbe entstehen weiter verstreut,
  ihr Status bleibt unklar (wie heute bei E-242/E-243).
- **MA6c — nur das Register, keine Probe.** *Wirkung:* Ordnung ohne Rechenzeit. *Nachteil:* die Frage *„wird etwas ausgeschlossen?“*
  bleibt unbeantwortet.

*Die Hälfte Ausgangsbasis — eigene Folgefrage (a2), gleich nach dieser:* die bewussten Setzungen (*Lesart*, was damit ausgeschlossen sein
kann) — nur **kostenfreie** Quellen, vor allem Kursdaten (E-155/E-156; Orderbuch, Liquidationen, bezahlte On-Chain fehlen) · **Universum**
= Binance-Messbasis (11 von 31 Bestandswerten außerhalb, E-145) · **Datenlänge** ab etwa 2023 (REGEL0 hing am Datenbeginn, E-139) · Klasse
Kern = **3 Assets** als Geltungsbereich (Auflösung ≈ 0,6–1,0 Pp in Rendite) · **Kosten 0** (Regel 2, gewollt) · Short gespiegelt nur im
Prüfmaßstab (*„schnellere Fälle“* ist Annahme, E-253). Vorschlag für (a2): **MA7 „Basis-Gegenprobe“** — jedes Hebel-Urteil zusätzlich auf
einer **vorab festgelegten zweiten Basis**, wo die Daten es tragen (längere Historie für den Kern; `bewegung_r` oder MFE neben `barriere`),
**nur als Pflichtauskunft, nie als Hürde**; die Setzungen bei jeder neuen freien Quelle neu vorlegen, auch vorwärts (etwa ein freier
Liquidationsstrom, nach robots.txt und Bedingungen). *Wirkung:* eine Abhängigkeit von der Basis wird sichtbar, bevor sie schadet — E-139
fand sie erst hinterher. *Nachteil:* mehr Läufe; Mehrfachtesten bleibt nur gebannt, solange es Auskunft bleibt. Ich lege (a2) mit allen
Möglichkeiten vor, sobald (a) entschieden ist.

*Meine Empfehlung für (a):* **MA6b.** Deine Frage trifft: die Messnorm prüft, ob **wir uns täuschen**, nicht, ob **sie uns etwas
vorenthält** — und dass das passiert, ist belegt (2.677). MA6b misst genau die Formen, die still durchfallen können, im Selbsttest, der
ohnehin kommt, und macht die Maßstäbe zu einem bewachten Register. Die breite Probe (MA6) kostet Tage für Formen, die die Norm ohnehin offen
meldet. **Was du merkst, heute: nichts** — kein Code, keine Messung in P2 (E-216), Betrieb unverändert.

*Gegenprüfungen 14.12. eingearbeitet (Runde 2):* Ausgangsbasis als eigene Folgefrage (a2) mit MA7 · Maßstäbe mit Status gebaut/geeicht, B1–B7 nicht geeicht, nur für alte Befunde · Vorläufer im Hebel-Pflichtablauf (Schritte 12, 16, 17, 25) — neu nur Karte über mehrere Formen und Register · Kombination belegt still blind (2.677) · Kunstwelt-Gefahr 2.212/2.213, eigener Generator, Prüfstand echte Daten vor 01.12. · zweiseitig (Fehlalarm in anders gebauten Nullwelten) · seltene Ereignisse offen KEIN BEFUND, nicht in der Probe (E-178 gepoolt ≈ 71 Blöcke) · nicht-mechanisch: F offen · Positionsgröße Startwert (E-44, E-249) · Vermerk nur bei gleichem Rechenweg, kein Widerruf · Regeltyp verblindet und committet · Register aus bestand.py · Aufwand Tage, Vorprüfung, R und E-206 berührt · MA6b schlank neu, MA6c · `barriere`-Berichtigung meiner Gesprächsantwort.

**Entschieden 14.12.2026 (a):** *„MA6b“* — Messnorm-Regeln mit Nullwelt in der Zeit (Bezug der Nullpunkt ohne Untergrenze 0, ungesehene Bestätigung und Urteil auf unverzerrt Pflicht), dazu die Formenprobe 1–3 im Selbsttest (zweiseitig, echte Daten vor dem 01.12.) und die Maßstäbe als Register → **E-257**. MA5b ist nicht beschlossen. Weiter mit **(a2) Ausgangsbasis**, danach **(b)**.

### 27.25 Gemeinsame Frage Hebel Long + Short, Teil (a2): die Ausgangsbasis — wie wird verhindert, dass ein Urteil am Datenbeginn hängt? (Vorlage 15.12.2026, zweimal gegengeprüft; **entschieden: MB6 → E-258**)

**Worum es geht:** E-257 legt fest, **wie** eine Hebel-Regel geprüft wird. Offen ist die andere Hälfte deiner Rückfrage vom 14.12.
(*„… da wir aktuell davon ausgehen dass die Messnorm und die Ausgangsbasis der korrekte Ansatz ist …“*): **worauf** gemessen wird. Ich habe
die Setzungen der Ausgangsbasis durchgesehen (Tabelle unten). Eine davon hat nachweislich schon ein Ergebnis gemacht: der **Datenbeginn**.
Darum geht es in dieser Frage. Die Pflichtauskünfte zur Zielgröße und zur handelbaren Menge folgen als eigene kurze Frage **(a3)**.

**In einem Satz:** eine Regel darf nur rechnen, was sie aus einem fest bemessenen Rückblick kennt — und eine schnelle Probe zeigt vor jeder
Messung, ob ihre Signale gleich bleiben, wenn die Daten früher oder später beginnen.

*Begriffe:* **Setzung** — eine bewusste Festlegung, gewählt, nicht gemessen · **Datenbeginn** — ab wann die Kursreihe eines Assets in unserer
Datei steht (nicht, ab wann es gehandelt wird) · **Reife-Regel** — bei REGEL0 zählt ein Asset erst ein Jahr nach der ersten Zeile seiner
Datei mit · **Rückblick** — wie weit eine Regel in die Vergangenheit schaut (etwa ein Jahr für die Reife, einige Wochen für einen RSI) ·
**Wahl-/Urteilsfenster** — 2023 wird gewählt, ab 2024 geurteilt · **Kern** BTC/ETH/SOL, **gepoolt** alle übrigen Kryptowerte zusammen.

*Was feststeht (Fakten):*
- **Der Datenbeginn hat schon einmal ein Ergebnis gemacht.** Dieselbe REGEL0, dasselbe Urteilsfenster 2024-01 bis 2026-08, derselbe
  Lernbeginn 2023-01 — nur die Kursreihen beginnen früher (ab 2019, „Lauf A“): **−0,34 %** statt **+0,15 %** je Handel, beides netto nach
  0,48 % Kosten; nur 37,5 % gleiche Einstiege (E-136). Schon das Plus war nicht von null zu trennen (Band −0,23 bis +0,59 %, E-138). Ursache:
  die Reife-Regel zählte ab der ersten Zeile der Datei, und die Datei begann mit den Terminmarktdaten (2021-12; BTC, BNB, SOL, AVAX, XLM erst
  2023-09, E-138) — sie bestimmte, wer mitmacht (E-139: allein 99,9 % der Referenz). In Lauf A ist jeder Wert reif, sobald er ein Jahr bei
  Binance gehandelt wurde — dort hat REGEL0 **keinen** Vorsprung (E-157). Entdeckt wurde das **hinterher**.
- **Messplan R hat sechs Datenbeginne gerechnet** (2019-06 bis 2023-01): die Einstiege ab 2019-06, 2020-06, 2021-06 und 2021-12 sind
  **byteweise gleich**; erst 2022-06 und 2023-01 weichen ab (`data/_hist/einstiege_R1_*.csv`, heute nachgesehen). Ein Vergleich nur
  früher Beginne hätte REGEL0 also durchgelassen — gefunden wurde der Fall durch den Vergleich **„Beginn wie in der Messbasis“ gegen „echter
  Handelsbeginn“**.
- **Die Daten:**
  - Stunden-Messbasis `data/stundenkurse.db` und die lange Reihe `data/_hist/stundenkurse.db` haben **dieselben 116 Symbole**; bei **93**
    beginnt die lange Reihe früher, vor 2022 bei **54** (BTC, ETH ab 2019-06, SOL ab 2020-08). Alle 116 werden noch gehandelt.
  - **Eingestellte Werte:** `data/eingestellt_historie.db`, **143 Symbole stündlich 2021-12 bis 2026-08** (Marke `_nur_messbasis`). Vor
    2021-12 gibt es keine.
  - **SOL** steht in der Stunden-Messbasis erst ab 2023-09 — für die Wahl 2023 auf dem Kern fehlt es dort (in der langen Reihe ab 2020-08).
  - **Alle Ablagen enden 2026-08/09.** Für ein Urteil bis 30.11. muss ohnehin nachgeladen werden (Download, dein Ja).
- **Am Notebook** läuft eine rollierende Betriebskopie (500 Tage, deine Vorgabe 20.09.: *„die Trennung ist erforderlich“*); die Regel
  *Betrieb und Messung dieselbe Grundgesamtheit* besteht seit 20.09. (CLAUDE.md).
- **Deine Vorgaben zur Zeit:** Wahl 2023, Urteil ab 2024, ältere Jahre nur Auskunft und nie zum Auffüllen (29.09., 08.10.); Epochen getrennt
  zeigen, kein gleiches Ergebnis erwarten (30.10.). Ab 01.12.2026 Prüfzeit, nur der eine Bestätigungstest (E-200).

*Die Setzungen der Hebel-Messung im Überblick* (Spalte 3 ist Lesart):

| # | Setzung heute | was verborgen bleiben kann | wohin |
|---|---|---|---|
| S1 | **Datenbeginn** je Symbol = erste Zeile der Datei | Regel hängt an der Datei statt am Markt (E-136/E-139) | **diese Frage (a2)** |
| S2 | **Zielgröße** `barriere` (Ziel vor Stop, Ja/Nein) | wie viel zu holen ist (Code: *„blind fuer 'wieviel ist zu holen'“*) | **(a3)** Pflichtauskunft |
| S3 | **Universum gepoolt** = Binance-Messbasis samt eingestellten Werten | wie es auf deiner Hebel-Liste aussieht (Auswahl trägt selbst, 2.700) | **(a3)** Pflichtauskunft |
| S4 | **Kursquelle** Binance, **Handelsplatz** Bitpanda | Abweichung bei Dochten (Stop, Liquidation) | Fakt: Bitpanda-Kurse seit 29.11. im Kursjob (E-207; 15 min, ohne Hoch/Tief; bleibt nur, solange das Kürzen K5 aus ist) |
| S5 | **Stundenkerzen**; Ziel und Stop in derselben Stunde | Reihenfolge in der Stunde unbekannt | **(a3)** — heute gilt im Code schon *„der STOP als zuerst erreicht“* (`agent/szenario_fakten.py`) |
| S6 | **welche Ablage** die Hebel-Messbasis in P3 ist (`stundenkurse.db`, `eingestellt_historie.db`, `stundenkurse_alle.db`, `_hist`) | eine andere Grundgesamtheit als im Betrieb | **Bau P3**, nach der Grundgesamtheits-Regel |
| S7 | **bleiben unverändert:** Epoche (Wahl 2023/Urteil 2024) · nur kostenfreie Quellen (Weg vorwärts: Liquidationen mitschreiben, W-XVI K4, offen) · Kosten 0 samt Finanzierung, Funding, Spread (Regel 2) · Messfenster je Regel (E-225) · Spotkurse · Kern = 3 Assets (E-222) · Short nur im Prüfmaßstab gespiegelt (E-253) | — | stehen; Gründe ins Register |

*Die Möglichkeiten für S1:*
- **MB6 — Bauregel mit Deckungsprüfung und Invarianzprobe** — *neu eingebracht, Empfehlung.*
  - **Bauregel:** jede Regel nennt im Messplan ihren **Rückblick L** (endlich). Reife und Alter zählen ab dem **echten Handelsbeginn** (erster
    Monat bei Binance; wo die Daten das nicht hergeben, ab einem festen Kalenderdatum), nie ab der ersten Zeile einer Datei. Größen mit
    unbegrenzter Erinnerung (EMA, RSI nach Wilder) bekommen ein festes Einschwingfenster.
  - **Deckungsprüfung:** für jedes Symbol muss die Reihe mindestens L vor dem Wahlbeginn anfangen — sonst wird nachgeladen oder der Zeitraum
    ausdrücklich ausgenommen und genannt. Am Notebook muss die Betriebskopie L je Symbol decken (500 Tage reichen bei L ≤ rund ein Jahr).
  - **Invarianzprobe vor der Messung:** die Regel läuft zweimal — Datenbeginn **wie in Messbasis und Betrieb** gegen **echter Handelsbeginn**
    (lange Reihe), gleiche Symbole, gleiche Fenster. Verlangt sind **bitgleiche Signale** in Wahl- und Urteilsfenster. Ausgegeben werden nur
    Gleichheitsmaße (Anteil gleich, Zahl, Prüfsumme), keine Signallisten mit Datum (E-200 A), nur Daten vor 01.12. Rechenzeit: Minuten.
  - **Was eine Abweichung heißt:** die Regel ist **nicht fertig gebaut** (sie hängt an der Datei) oder ihr fehlt Vorlauf — beides wird vor der
    Messung behoben. Die Probe sieht keine Ergebnisse an; sie ist eine Bau-Prüfung wie ein Test, kein zweites Urteil über den Ertrag.
  *Wirkung:* trifft den Fall E-139 an der Ursache — auf REGEL0 angewandt ergibt die Bauregel genau Lauf A; billig; kein zweiter Urteiler
  neben „je Regel **ein** urteilender Maßstab“ (E-257). *Nachteil:* für gepoolt gibt es vor 2021-12 keine eingestellten Werte — die Probe
  prüft dort den Bau, nicht die Überlebensfrage; der echte Handelsbeginn ist bei Werten, die vor 2019-06 bzw. 2021-12 starteten, nur nach
  unten begrenzt bekannt (für L bis rund 13 Monate reicht das); Nachladen ist ein Download mit deinem Ja; die Probe prüft nur den Datenbeginn,
  nicht Universum oder Zielgröße.
- **MB7 — nur Kürzungsprobe:** auf der vorhandenen Messbasis den Datenbeginn je Symbol **später** setzen und die Signale vergleichen.
  *Wirkung:* kein Download, eingestellte Werte sind dabei. *Nachteil:* kaum Spielraum — die Messbasis beginnt 2021-12, bei Wahl 2023 und L = 1 Jahr
  bleibt rund ein Monat; Werte, deren Datei zu spät beginnt (SOL 2023-09), erkennt erst eine Deckungsprüfung — ohne sie bliebe der
  REGEL0-Fall unentdeckt.
- **MB8 — Daten statt Regel:** die Messbasis einmal auf den echten Handelsbeginn verlängern, wie Lauf A. *Wirkung:* das Problem verschwindet
  an der Quelle. *Nachteil:* Download; ein Riegel ist nötig, damit alte Jahre nicht ins Urteil rutschen; für den Betrieb am NB ist nichts
  gelöst; eine Regel mit unbegrenzter Erinnerung hinge dann am neuen Beginn.
- **MB9 — nur Bauregel, im Code geprüft** (ein Prüfpaket sucht, ob eine Regel die erste Zeile oder den Reihenbeginn liest). *Wirkung:* am
  billigsten. *Nachteil:* nur so gut wie die Suche; indirekte Abhängigkeiten (Normal, Trainingsmenge, Schrumpfung über den Querschnitt — bei
  REGEL0 alle beteiligt, E-138) findet sie nicht.
- **MB1 — zweite Basis als Gegenmessung** (MA7 aus Runde 2): die ganze Messung samt Nullwelt zusätzlich ab dem echten Handelsbeginn, als
  Auskunft. *Wirkung:* zeigt auch Ertragsunterschiede. *Nachteil:* doppelte Messzeit — Tage; bei gleichen Signalen gleiches Ergebnis, also
  kaum mehr als MB6; für gepoolt ohne eingestellte Werte vor 2021-12.
- **MB5 — Datenbeginn als Ertragshürde** (wie Messplan R): eine Regel trägt nur, wenn sie auf allen Datenbeginnen trägt. *Wirkung:* am
  strengsten. *Nachteil:* zweiter Urteiler, mehr Tests senken die Fundquote, Tage Rechenzeit. *Lesart:* dein Einwand vom 30.10. (kein gleiches
  Ergebnis über Epochen erwarten) trifft hier nicht — es ist dasselbe Urteilsfenster, eine Abweichung kommt aus der Konstruktion.
- **MB1h — wie MB1, eine Abweichung hält die Regel bis zu deinem Entscheid an.** *Wirkung:* du entscheidest jeden Fall. *Nachteil:* eine
  Hürde durch dich ohne festen Maßstab. *Lesart:* im einzigen Vorfall hast du die Mails weiterlaufen lassen (E-140 C), zugleich aber
  *„nicht geeignet“* festgehalten — ein Beleg für deine Haltung im Einzelfall ist das nicht.
- **MB3 — nur festschreiben** (Register), keine Probe. *Wirkung:* Ordnung ohne Aufwand. *Nachteil:* E-139 würde wieder hinterher entdeckt.
- **MB4 — Setzungen einzeln neu vorlegen.** *Wirkung:* jede wird bewusst bestätigt. *Nachteil:* öffnet stehende Entscheidungen ohne neue
  Information; keine zeigt, ob ein Urteil an ihr hängt.
- **MB0 — zurückstellen bis P3.** *Wirkung:* keine Festlegung jetzt. *Nachteil:* P3 startet ohne Vorgabe; die Basis könnte passend zum
  Ergebnis gewählt werden.

*In jeder Möglichkeit außer MB0:* die Setzungen S1–S7 kommen als eigener Abschnitt (kein Maßstab) ins Register aus E-257 und werden bei jeder
neuen freien Quelle neu vorgelegt.

*Was keine Möglichkeit löst:* eingestellte Werte vor 2021-12; fehlende Datenarten (nur über neue freie Quellen); Werte außerhalb der
Binance-Messbasis (11 von 31 Bestandswerten, E-145); ein Markt, der sich nach 2026 wieder ändert.

*Berührt:* **R** (die Bauregel auf REGEL0 ergibt Lauf A, ohne Vorsprung) · **E-257** (Register; die Probe kommt vor die Formenprobe, Arbeitspaket
P3) · **(a3)** Pflichtauskünfte, folgt · **(b)** Niveau · **E-206** Frist und Kriterien von P3 · **E-247** (SOL fehlt in der Wahl 2023 der
Messbasis — Blockzahl des Kerns).

*Meine Empfehlung:* **MB6.** Der belegte Fall war eine Konstruktionsfrage, keine Marktfrage. Die Bauregel beseitigt die Ursache, die
Deckungsprüfung die Datenlücke, die Probe weist beides in Minuten nach — ohne zweiten Urteiler und ohne Tage Rechenzeit. MB7 hat kaum
Spielraum und braucht die Deckungsprüfung ohnehin, MB9 findet nur einen Teil.
**Was du merkst, heute: nichts** — kein Code, keine Messung in P2 (E-216), Betrieb unverändert.

*Gegenprüfungen 15.12. eingearbeitet:* Frage auf den Datenbeginn eingegrenzt, Zielgröße/handelbare Menge/Stunden-Reihenfolge nach (a3) · E-136-Zahlen als netto gekennzeichnet, E-138-Band · R1-Einstiege 2019-06 bis 2021-12 byteweise gleich → Pflichtarm „Beginn wie Messbasis und Betrieb“ · Schwelle bitgleich, endlicher Rückblick L, Einschwingfenster, Deckungsprüfung statt Fehlalarm aus Datenlücke · 116/93/54 Symbole, eingestellte Werte 2021-12 bis 2026-08 (143), SOL in der Messbasis erst 2023-09, alle Ablagen enden 2026-08/09 · S9 „Datenbeginn wie Desktop“ ersetzt durch Deckung des Rückblicks am NB · `messe_grundgesamtheit.py` gestrichen · S3 mit Gegenbefund 2.700 · Stop zuerst besteht schon · MB7, MB8, MB9 neu, MB1h als Lesart · nur Gleichheitsmaße (E-200 A).

**Entschieden 15.12.2026 (a2):** *„ja MB6 - mit erneuter Prüfung ob dies die beste Wahl ist oder optimiert werden kann .“* → **E-258**. Die erneute Prüfung bestätigt MB6 als beste der Möglichkeiten; drei Berichtigungen (Ankermenge der Nullwelt, 500 Tage nur für die tägliche Datei, `erster_monat` abgeschnitten) stehen in E-258, dazu als **Vorschlag** (gilt für den Bau in P3, solange du nicht widersprichst) elf Punkte der Ausgestaltung; O5 ist als Berichtigung B4 geführt (Einschwingfenster als abgeschnittener Kern, damit „bitgleich“ erreichbar ist). Eine Erweiterung des Umfangs — **O2 Vorgriffs-Arm** (Daten auch am Ende kürzen) — wird eigens vorgelegt. Danach **(a3)**, dann **(b)**.

**Nachtrag 15.12.2026, O2:** *„Ja, O2 aufnehmen“* — die Invarianzprobe kürzt an 20–50 Zeitpunkten auch das **Datenende**; das Signal muss bitgleich bleiben (Vorgriffs-Arm, in E-258 nachgetragen). Weiter mit **(a3)**, dann **(b)**.

---

### 27.26 Gemeinsame Frage Hebel Long + Short, Teil (a3): Größe, Hebel-Liste, gleiche Stunde (Vorlage 15.12.2026, zweimal gegengeprüft; **26 a entschieden: ZA1 → E-259; 26 b entschieden: HL5 → E-260; 26 c entschieden: SZ1 → E-261**)

**Worum es geht:** (a) legt fest, wie geurteilt wird (E-257), (a2), wie der Datenbeginn abgesichert wird (E-258). Offen sind drei Setzungen
aus §27.25: **S2** welche Größe zeigt, wie viel zu holen ist · **S3** wie deine Hebel-Liste gezeigt wird · **S5** was zählt, wenn Ziel und
Stop in derselben Stunde liegen. 26 a und 26 b sind **Auskünfte** neben dem Urteil; **26 c betrifft die urteilende Größe selbst**. Drei
Teilfragen, eine Entscheidung je Antwort, nacheinander vorgelegt.

*Wo du die Auskünfte siehst:* im Messbericht, in der Vorlage zur Freischaltung einer Regel und auf der Statusseite; in einer Signalmail nur,
wo sie zur Handlung gehören (26 a, 26 b) — nie nur in der GUI. 26 c gehört nicht in die Mail.

*Begriffe:* **Pflichtauskunft** — steht immer neben dem Urteil, entscheidet nicht · **ATR** — die übliche Schwankung eines Assets: Mittel der
Stundenspannen der letzten 24 h, mit √24 auf einen Tag hochgerechnet (dieselbe ATR wie Geometrie 2.597, Messung 2.642 und Betriebsstufe) ·
**MFE** — der größte Lauf **für** die Position im Messfenster · **MAE** — der größte Lauf **gegen** sie · **Nullwelt** — dieselbe Regel zu
zufälligen Zeitpunkten derselben Assets, mit erhaltener Ballung (E-257) · **Doppelstunde** — die Stunde, die einen Handel entscheidet, und in
der Ziel **und** Stop berührt werden.

---

#### 26 a — Welche Größe zeigt, wie viel zu holen ist?

*Fakten:*
- Die urteilende Größe beim Hebel ist `barriere` (*Ziel vor Stop*, Trefferquote). Der Code: *„blind fuer 'wieviel ist zu holen'“*.
  Wahrscheinlichkeiten stehen schon als Pflicht da (Pflichtablauf Schritt 4: *„Lift und P(Ziel zuerst), P(Rückgang zuerst)“*) — es fehlt
  eine Zahl zur **Größe**.
- **Deine Vorgabe 27.09.** (2.642): *„sei nur vorsichtig mit ERTRAG - u.U. nimmt man Kursanstieg oder eine andere Groesse, die korrekter
  ist.“* Daraufhin wurden MFE und MAE regelfrei in ATR gemessen, ohne Stop und Trailing: eine ausgewählte Lage fiel im Mittel **0,75 ATR**
  gegen sich (Zufall 1,08) und stieg **0,65 ATR** (Zufall 0,45) — die Lage wirkte stärker auf das Risiko als auf die Chance, stabil in allen
  fünf Jahren. Bis zum Höchstpunkt dauerte es **länger** als beim Zufall (12,70 gegen 11,49 h).
- Pflichtablauf Schritt 2: *„Kein Trailing, kein Stop, kein Ertrag aus einer Regel“* in der Zielgröße; erlaubt *„feste Barrieren, MFE/MAE oder
  Ereignisse“*. Das Positionsergebnis samt Regel kommt erst in der Simulation (Schritt 19).
- **Einheiten im Projekt:** die lageneutrale Geometrie steht in ATR (2.597), andere Ereignisse in Prozent (q5 *„+5 % vor −5 % binnen 24 h“*,
  E-253 *„−x % vor +x %“*), die Liquidation in Prozent; REGEL0 hat weder Ziel noch Stop. Prozent-Vergleiche sind durch die Schwankung verzerrt:
  wer in unruhigen Stunden einsteigt, sieht in Prozent schon deshalb „besser“ aus (2.657).
- `bewegung_r` (*„Rendite in R nach H Tagen, BARRIERENFREI“*, Median) steht in der geschlossenen Liste der Zielgrößen und wird dort als
  Urteilsgröße angenommen.

*Möglichkeiten:*
- **ZA1 — MFE und MAE in ATR, Regel und Nullwelt nebeneinander; dazu die Zeit bis zum MFE; in Prozent nur für die Regel** — *Empfehlung.*
  Regelfrei, im Messfenster der Regel, ab dem Einstieg, ATR kausal bis zur Signalstunde; je Größe Median mit 25./75. Perzentil, je Handel und je
  Tag, brutto. Die Prozentwerte stehen ohne Nullwelt-Vergleich, gekennzeichnet *„enthält die Schwankung“*. Geführt als Pflichtauskunft nach E-257,
  **nicht** in der Liste der Zielgrößen, mit dem Vermerk *„Auskunft, ungeprüft — der Selbsttest eicht `barriere`“*: kein Band, kein
  „trägt“-Wort, nie allein Grund einer Freischaltung. *Wirkung:* beantwortet *„wie viel ist zu holen, wie viel steht dagegen“* in der Einheit, in
  der Lagen verglichen werden (2.642), und in Prozent die Einheit von Liquidation und Gewinn; die Zeit zählt beim Hebel wegen Haltedauer und
  Finanzierung; gibt einen Hinweis auf Form 1 der Formenprobe (*Größe jenseits des Ziels*, E-257), ersetzt sie nicht. *Nachteil:* MFE ist kein
  Ergebnis — niemand verkauft am Hoch; MAE im Messfenster ist nicht das Risiko über die ganze Haltedauer (E-225; das deckt die ATR-Stufe, E-249);
  die Zeit bis zum MFE ist am Fensterende abgeschnitten; mehrere Zeilen je Regel.
- **ZA1a — nur in ATR.** *Wirkung:* knapper, wie 2.642. *Nachteil:* nicht direkt in der Einheit von Liquidation und Gewinn lesbar.
- **ZA1b — in ATR und Prozent, beide mit Nullwelt.** *Nachteil:* der Prozent-Vergleich mit der Nullwelt misst teils nur mehr Schwankung (2.657).
- **ZA1c — MFE bis zum Stop** (*„mit dieser Regel erreichbar“*). *Wirkung:* näher an der Position. *Nachteil:* hängt an der Regel — Schritt 2
  verbietet das in der Zielgröße; bei REGEL0 ohne Stop nicht definiert.
- **ZA2 — `bewegung_r`** (besteht schon). *Wirkung:* kein neues Feld. *Nachteil:* nur der Endstand, nicht der Weg — beim Hebel mit Stop und
  Liquidation zählt der Weg; definiert in Tagen, das Hebel-Fenster läuft in Stunden; ohne Stop ist R nicht definiert; ihr Nullpunkt in der Zeit
  ist die Drift — das berührt **(b)**.
- **ZA0 — keine Größenzahl.** *Nachteil:* *„wie viel ist zu holen“* — das übergeordnete Ziel — bleibt ohne Zahl neben dem Urteil.

---

#### 26 b — Wie wird deine Hebel-Liste gezeigt?

*Fakten:*
- **Die Liste:** der Schalter `asset_hebel_settings` in der Produktionsdatenbank am Notebook; er bestimmt seit S7-4, wer REGEL0-Hebelmails
  bekommt (E-45 F-d; dein Wort 12.08.: *„nur dort Signale erzeugen, wo ich das selektiv möchte“*).
- ⚠️ **Am Notebook stehen 25 bis 26 Assets an** (02.10. 25 von 44, 14.10. 26, 01.11. 25 von 44; NB-Export). **Die Desktop-Kopie hat 43 an** —
  und **2.700 lief auf dieser Desktop-Liste**, nicht auf deiner. 17 der 43 stehen nicht auf der NB-Liste.
- **Datenlage der NB-Liste:** AKT, CAT, GRIFFAIN, HYPE, KAS fehlen in der Messbasis; vier davon liegen stündlich in `stundenkurse_alle.db`
  (seit 01.10., Bewertung, nicht Messbasis — ob sie in eine Messung dürfen, klärt S6 in P3). Ohne Daten bleibt nur **CAT**.
- **BTC, ETH, SOL** sind Klasse Kern, immer zugelassen (E-167, E-222). *Lesart:* die Liste wirkt damit vor allem auf **gepoolt**.
- **Es gibt schon einen datierten Verlauf:** seit 03.10. schreibt `agent/regel0_stundenlauf.py` den Schalterzustand **je Signal** mit (Spalte
  `hebel_schalter` in `regel0_signale.db`, Symbol und Signalstunde). Vorbehalt: bis 03.11. konnte ein Lesefehler ihn still auf leer setzen (G14).
  Für die Zeit davor gibt es nur dokumentierte Stände; die Tabelle selbst hat keinen Zeitstempel (2.612). *Lesart:* ein Teil der Liste wurde bis
  03.10. von einer Migration still auf „an“ gesetzt (O18), nicht gewählt.
- **Prüfung in 2.700** (Desktop-Liste): REGEL0 sah gut aus (+0,87 % roh je Handel) — aber **die Auswahl trägt selbst**: die übrigen 87 Assets
  +0,50 %, 1.000 zufällige 25er-Listen +0,59 % (P90 +0,73), nur 0,4 % erreichen die Liste; dazu Rückschau, weil die Liste die **heutige** ist.

*Möglichkeiten:*
- **HL5 — Auswertung auf deiner NB-Liste mit Zufallslisten; ab 03.10. auf der jeweils gültigen Liste aus der Signalablage** — *neu eingebracht,
  Empfehlung.*
  - Gerechnet auf der vollen Menge (Grundgesamtheit unverändert), **ausgewertet** auf den Assets deiner Liste mit Daten, Klasse gepoolt;
    gezeigt werden der `barriere`-Vorsprung und die Größe aus 26 a. Die Nullwelt wird dafür **je Asset** mitgeschrieben — der Nullpunkt der
    Liste ist der ihrer Assets.
  - Daneben viele zufällige Listen gleicher Größe, gezogen aus den Werten, die du hättest wählen können (bei Bitpanda mit Hebel handelbar,
    mit Daten); rechnerisch aus den Ergebnissen je Asset desselben Laufs. Abweichungen in Handelszahl und Datenlänge werden ausgewiesen.
  - Vor dem 03.10.: heutige Liste, gekennzeichnet *„rückschauverzerrt“*. **Ab 03.10.:** die jeweils gültige Liste aus `hebel_schalter` — ohne
    Rückschau, ohne zusätzlichen Export, am NB wird nichts geschrieben. Künftige Hebel-Signalablagen (Short) schreiben die Spalte ebenso.
  - Die Liste selbst kommt über den bestehenden NB-Export an den Desktop (`hebel_pruefung_toggles`, Teilexport „HEBEL-LISTE“).
  *Wirkung:* du siehst, wie eine Regel auf dem aussieht, was du **wirklich** handelst, wie viel davon nur die Auswahl ist — und ab Oktober ohne
  Rückschau. *Nachteil:* eine Auskunftszeile mehr; die rückschaufreie Strecke ist kurz (ab 03.10.); die Ziehungsmenge „mit Hebel handelbar“
  braucht den Bitpanda-Endpunkt (E-254: nur Long, ungeprüft, P3) — bis dahin die heute gehandelten gepoolten Werte.
- **HL1 — wie HL5, nur mit der heutigen Liste.** *Nachteil:* die Rückschau bleibt, obwohl der Verlauf schon da ist.
- **HL2 — nur Auswertung auf der Liste**, ohne Zufallslisten. *Nachteil:* erwartbar geschönt, ohne Maß dafür — genau, was 2.700 erst in der
  Gegenprüfung fand.
- **HL3 — Liste aus dem Bitpanda-Endpunkt** statt aus deinen Schaltern. *Wirkung:* zeigt, was handelbar ist. *Nachteil:* deine Auswahl ginge
  verloren; nur Long, ungeprüft (E-254).
- **HL4 — Messung nur auf der Liste.** *Nachteil:* ändert die Grundgesamtheit — Normal, Modell und Querschnittsgrößen verschieben sich (E-31,
  2.487); die Rückschau ginge ins Urteil — nicht empfohlen.
- **HL0 — keine Auskunft zur Liste.** *Nachteil:* du siehst nicht, ob ein Befund für das gilt, was du handelst.

---

#### 26 c — Was zählt, wenn Ziel und Stop in derselben Stunde liegen?

⚠️ *Diese Frage betrifft die **urteilende** Größe `barriere`. Die Empfehlung behält den heutigen Stand; andere Wahlen können Urteile bewegen.*

*Fakten:*
- Eine Stundenkerze hat Hoch und Tief ohne Zeitstempel — die Reihenfolge darin ist unbekannt.
- **Heutiger Stand:** „Stop zuerst“ — `agent/szenario_fakten.py`: *„gilt der STOP als zuerst erreicht - die pessimistische Annahme. Andernfalls
  wuerde jeder volatile Tag als Gewinn gezaehlt“*; ebenso das Backward-Tracking und zahlreiche Messskripte. Faktisch gemeinsame Stelle für
  Stunden ist `messe_hebel_geometrie_neutral.ausgaenge` (Stop zuerst, mit Zähler `gleichstand`), für Tage `messe_zielregel.ergebnisse`. Daneben
  rechnen `messe_drift_absolut.py` und `pruefe_stopweite_gegen.py` beide Lesarten.
- **Gemessen auf Stunden, Hebel-Geometrie (2.597, rund 3,2 Mio. Anker):** Gleichstände **0,002 %** der Fälle. Bei dieser Geometrie bewegt die
  Regel `barriere` praktisch nicht.
- **Gemessen auf Tagen:** 0,63 % Gleichstände, aufgelöst 207-mal Ziel zuerst, 195-mal Stop zuerst (2.583). **Aber** bei engen Prozent-Barrieren
  auf Tageskerzen dreht die Regel das Vorzeichen (2 % Stop, 4 % Ziel: −0,240 gegen +0,309; 2.435-gleichtag).
- *Lesart:* „Stop zuerst“ kann Urteile bewegen, wenn Ziel und Stop **eng zur Stundenspanne** liegen — feste Prozent-Ereignisse, Extremstunden wie
  10./11.10.2025. Beispiel REGEL0: nach Ruhe ist die ATR klein, die Barrieren eng — wird es danach unruhig, häufen sich Doppelstunden.
- *Rechnung (exakt):* `barriere` unterscheidet sich zwischen „Stop zuerst“ und „Ziel zuerst“ genau um **d**, den Anteil der Handel, die in einer
  Doppelstunde entschieden werden. Mit d je Arm (Regel d_R, Nullwelt d_N) liegt der wahre Vorsprung V **ohne jede Annahme** zwischen
  **V − d_N** und **V + d_R**. „Stop zuerst“ ist vorsichtig für die Quote, nicht zwingend für den Vorsprung.

*Möglichkeiten:*
- **SZ1 — „Stop zuerst“ urteilt; daneben d je Arm und daraus die Grenzen [V − d_N, V + d_R]** — *Empfehlung.* Verankert an der bestehenden
  Stelle `ausgaenge` und ins Setzungs-Register (E-258); je Handel ein Merker „in Doppelstunde entschieden“, kein zweiter Lauf. **Kippt** heißt:
  an einer der Grenzen fiele das Urteil in eine andere Stufe (TRÄGT / TRÄGT NICHT / KEIN BEFUND). *Folge:* das Urteil bleibt, es bekommt einen
  Vermerk, und du bekommst eine Vorlage zu SZ2 — gebaut nur mit deinem Ja. *Wirkung:* heutiger Stand, einheitlich, und du siehst in der Einheit
  des Urteils, ob es an der Regel hängt. *Nachteil:* ein Merker je Handel, das Band zweimal ausgewertet; die Grenzen können weit sein, wo d groß
  ist — dann sagt der Vermerk nur „offen“.
- **SZ1h — wie SZ1, aber ein Kippen hält das Urteil an.** *Nachteil:* ein zweiter Urteiler neben dem Maßstab — gegen E-257 *„je Regel ein
  urteilender Maßstab“*, wie das nicht gewählte MB1h (E-258).
- **SZ2 — feinere Kerzen für die Doppelstunden.** *Wirkung:* löst die Reihenfolge auf. *Nachteil:* muss **beide** Arme gleich behandeln — praktisch
  Minutenkerzen für fast alles; das Archiv liefert Tages- oder Monatsdateien je Paar, einzelne Stunden nur über REST (dessen Bedingungen gelten);
  Archivkerzen können abgeschnitten sein; die Liquidation läuft am Markpreis, eine eigene Reihe. Download, robots.txt, Bedingungen, dein Ja.
- **SZ3 — Doppelstunden aus der Wertung nehmen.** *Nachteil:* nimmt die schwankungsreichsten Fälle heraus — verzerrt.
- **SZ4 — je Regel im Messplan festlegen.** *Nachteil:* Beliebigkeit (wie MA4, E-257).
- **SZ5a — „Ziel zuerst“.** *Nachteil:* zählt Schwankung als Treffer, die Quote wird zu hoch.
- **SZ5b — halb/halb.** *Wirkung:* liegt nach 2.583 auf Tagesdaten nah an der Wahrheit. *Nachteil:* nicht vorsichtig; 50/50 ist nur für den
  Schritt Tag → Stunde belegt, nicht für Stunde → Minute.

---

*Berührt:* **E-257** (Pflichtauskünfte, ein urteilender Maßstab, Formenprobe Form 1) · **E-258** (Setzungs-Register) · **(b)** Niveau (ZA2:
Drift als Nullpunkt) · **S6** Ablage der Hebel-Messbasis · Regel 2 (brutto) · Regel 3 (Information je Asset ja, Asset-Rang als Auslöser nein).

*Meine Empfehlung:* **ZA1 · HL5 · SZ1.** Alle drei bauen auf Bestehendem auf (2.642, 2.700, `hebel_schalter`, `ausgaenge`). **Was du merkst,
heute: nichts** — kein Code, keine Messung in P2 (E-216), Betrieb unverändert.

*Gegenprüfung (zweimal, unabhängig):* Runde 1 fand — S5 betrifft die urteilende Größe; die Lesart zur Nullwelt war einseitig; 2.583 und
2.435-gleichtag fehlten, ebenso die vorhandenen Spannen-Skripte; ATR war nicht die einzige Einheit; Liste über die Zeit, Mailort. Runde 2 fand —
**die 43er-Liste war die Desktop-Kopie, am NB stehen 25/26 an, und 2.700 lief auf der Desktop-Liste**; der datierte Verlauf liegt schon in
`hebel_schalter` (seit 03.10.); „Stop zuerst“ gegen „Ziel zuerst“ unterscheidet sich exakt um d, also kein zweiter Lauf nötig; die einzige
Stundenmessung mit Hebel-Geometrie (2.597, 0,002 %) fehlte; „kippt“ war nicht definiert. Alles eingearbeitet.

**Entschieden 15.12.2026 (26 a):** *„ZA1“* → **E-259** — MFE und MAE in ATR, Regel und Nullwelt nebeneinander, Zeit bis zum MFE, in Prozent nur für die Regel; Pflichtauskunft, nicht Zielgröße, *„ungeprüft“*. Offen bleibt, ob die Schnitte der Pflichtauskünfte aus E-257 (Jahre, je Asset, Black Swan) auch hierfür gelten. Weiter mit **26 b**, dann **26 c**.

**Entschieden 15.12.2026 (26 b):** *„HL5“* → **E-260** — Auswertung auf deiner NB-Liste (25/26 an), gerechnet auf der vollen Menge, mit Zufallslisten gleicher Größe; vor dem 03.10. die heutige Liste (*„rückschauverzerrt“*), ab 03.10. die jeweils gültige aus `hebel_schalter`. Gegenprüfung fand eine Grenze: `hebel_schalter` wird nur je REGEL0-Signal geschrieben — für andere Regeln, Short und Nullwelt ist der Listenstand nur indirekt bekannt; die Rekonstruktion zwischen den Signalen geht in den Messplan P3. Weiter mit **26 c**.

**Entschieden 15.12.2026 (26 c):** *„Ok sz1 prüfen gegenprüfen und doku“* → **E-261** — „Stop zuerst“ urteilt weiter; je Handel ein Merker „in Doppelstunde entschieden“, daraus d je Arm und die Grenzen [V − d_N, V + d_R]; kippt das Urteil an einer Grenze, bekommt es einen Vermerk und du eine Vorlage zu SZ2. Gegenprüfung bestätigte die Rechnung am Code (`ausgaenge`) und präzisierte: d mit derselben Bezugsmenge wie `barriere`; für das Band über Blöcke wird die Messnorm zweimal mit den Ausgängen je Handel ausgewertet, nicht um ein mittleres d verschoben. **Damit ist (a3) vollständig entschieden (E-259 bis E-261).** Weiter mit **(b)** Niveau-Freigabe brutto.

---

### 27.27 Gemeinsame Frage Hebel Long + Short, Teil (b): braucht ein Hebel-Signal eine Niveau-Bedingung brutto? (Vorlage 15.12.2026, zweimal gegengeprüft; **entschieden 15.12.: NF1 → E-262**)

**Worum es geht:** (a) hat entschieden, **wann eine Hebel-Regel trägt**: ihr Band liegt über dem Nullpunkt ihrer Nullwelt in der Zeit
(E-257). Dieser Nullpunkt ist das, was dieselbe Regel zu **zufälligen Zeitpunkten** desselben Assets im Schnitt brachte — in Risikoeinheiten
die **Drift** des Marktfensters, bei `barriere` die **Grundquote**. „Trägt“ heißt damit *besser als der Zufall* — **nicht** *im Plus*. (b)
fragt: Muss eine Hebel-Regel **zusätzlich** im Schnitt **brutto im Plus** liegen, bevor sie „Signal“ wird? Brutto heißt: ohne Gebühren,
Finanzierung und Zins (Regel 2; der Zins auf EURCV ist eine Vergleichsgröße und steht mit den Kosten nachgelagert).

*Begriffe:*
- **Vorsprung** — die Regel gegen ihre Nullwelt · **Niveau** — die Regel gegen **kein Geschäft**, also gegen null.
- **Freigabe** — eine zweite Bedingung neben dem Urteil, die eine **andere Frage** stellt (gegen null statt gegen den Zufall); erst wenn beide
  erfüllt sind, wird aus „trägt“ ein „Signal“. So in E-243 gewählt (*„Rang urteilt, DCA gibt frei“*); im Maßstab-Register (E-257) steht sie
  als Freigabe, nicht als zweiter Urteiler.
- **Ergebnis je Handel in ATR** — was ein Handel nach der Regel bringt (Einstieg, Stop, Ziel, Haltedauer, Ausstieg, Liquidationsgrenze der
  ATR-Stufe als Ausgang; „Stop zuerst“, E-261), zum Schlusskurs, geteilt durch die **ATR** zur Signalstunde (Mittel der Stundenspannen der
  letzten 24 h × √24, wie E-259); **ohne** Multiplikation mit dem Hebel.
- **Band** — die Spanne, in der der wahre Wert mit 95 % liegt, über Tagesblöcke wie in der Messnorm · **unverzerrt, ungesehen bestätigt** —
  mit eingestellten Werten gerechnet, auf einem Zeitraum, der bei der Wahl der Regel nicht angesehen wurde (E-257).

*Die wichtigste Einsicht vorab:* auf denselben Handeln gilt **Niveau ≈ Vorsprung + Drift des Fensters**. Eine Niveau-Bedingung fragt also:
*reicht der Vorsprung der Regel, um die Drift des Markts auszugleichen?* — genau dein Satz vom 25.10.: *„der Drift muss über die besseren
Assets und optimale Einstiege ausgeglichen werden“*. Sie sperrt nur, wo die Drift **gegen** die Positionsrichtung den Vorsprung übersteigt —
bei Long in fallenden Fenstern; bei Short mit positiver Drift praktisch nie.

*Fakten:*
- **Vorsprung ist nicht Niveau (2.597, Hebelarm Schritt 1 §5.3):** das beste Fünftel hatte einen klaren Vorsprung im **Querschnitt** (gegen
  die Drift; nicht die Nullwelt in der Zeit aus E-257), trotzdem war `E[R]` **brutto in 0 von 60 Zellen positiv** (bester Wert −0,0034 R).
  Dort: *„Der Hebel braucht die NIVEAUfrage … gegen ‚kein Geschäft‘ ist der Maßstab null, nicht die Drift.“* Die Long-Drift war in jeder
  Zelle negativ (§5.4: −0,0014 bis −0,0210 R; §7 nennt −0,003 bis −0,012).
- **Das Niveau hängt am Marktfenster (2.598):** `E[R]` brutto je Jahr (CRV 1,5, H6/H24): 2022 −0,0143/−0,0430 · **2023 +0,0083/+0,0256** ·
  2024 −0,0006/−0,0063 · 2025 −0,0076/−0,0228 · **2026 +0,0014/+0,0040** — *„Das Regime ist zwölfmal wichtiger als die Lage.“* Der
  Marktzustand ist nicht vorab erkennbar (2.599).
- **Die Regel als Ganzes kann den Vorteil kippen (2.702):** die Einstiege trugen über der Nullwelt (4/4), ein nachgezogener Stop drehte den
  Rohvorteil je Handel von +0,33…+0,58 % auf **−0,24…−0,35 %**.
- **Simulationen im Hebelneubau (brutto je Handel, Positionswert):** Kern 24 h Ruhe unverzerrt +0,12…+0,17 %, bestand +0,33 % (2.690); Ruhe
  48 h unverzerrt +0,29…+0,31 %, bestand +0,57 % — das Konto verlor trotzdem in 3 von 4 Mengen, wegen der Kosten (0,48 % je Tageshandel; 2.694).
  REGEL0 2025–26 ohne Kosten in **4 von 4** Mengen positiv (2.703); auf der Hebel-Liste +0,87 % roh, mit Rückschau-Vorbehalt (2.700).
- **Gewichtung kann das Vorzeichen drehen:** REGEL0, Vorsprung gegen die Drift, je Handel +0,12…+0,39 % (echter Datenbeginn), je Tag überall
  negativ (Referenz −0,24 %; E-139, E-141).
- **Auflösung:** der Kern erreicht auf 24 h die Blockzahl der Messnorm, kleinster nachweisbarer **Vorsprung je Handel** geplant 0,62 Pp (E-145,
  E-245), im Selbsttest 1,0 Pp (§27.24) *(berichtigt 15.12.: stand „0,62 Pp auf der Quote“)*; für ein Band des Ergebnisses je Handel ist sie nicht gemessen.
- **Keiner der bisherigen Maßstäbe prüft das Niveau** (Messnorm, B1–B7; §27.22). E-257 hat `max(0, nullpunkt)` nicht übernommen (für Long
  still eine Niveau-Freigabe, für Short nicht) und die Frage an (b) verwiesen.
- **Short:** Drift auf der alten Tagesgeometrie negativ (2.435-richtung), auf der Hebel-Geometrie rechnerisch **positiv** — §5.4: Kandidat für
  **Regimewette und Überlebensverzerrung**.
- **Kelly-Nullstelle:** 1/(1 + CRV) ist dieselbe Null wie `E[R]` = 0, aber nur bei genau zwei Ausgängen; als Bewertungseingang (Ebene A)
  verboten (2.641, `hebel_neubau.py`); in 2.597 lag die Quote über ihr (0,4210 gegen 0,4000), `E[R]` brutto dort aber bei −0,0042 — bei H6
  lösen nur etwa 7 % der Anker auf.
- **Deine Vorgaben:** *„wir müssen den Vorsprung ausbauen und das ist unabhängig von den Kosten“* (25.10.) · *„die Einstiege und Bewertung soll
  vorerst neutral erfolgen, ob ein Trade sich lohnt und wie sich die Gebühren auswirken ist nachgelagert zu bewerten“* (25.10. nachts) ·
  *„DIE BEWERTUNG MUSS NEUTRAL OHNE ERTRAG erfolgen — der Ertrag oder Positionsgröße ist NACH der Bewertung relevant“* (2.641: Ebene A
  Bewertung, B Erfolgsmessung, C Betrieb).
- **Einordnung:** der Pflichtablauf verbietet Ertrag aus einer Regel in der **Bewertung** (Schritt 2) und fragt in der **Simulation** nur
  *„mit der Regel anders als ohne“* (Schritt 19; `Regelwerk_Hebel_Bewertung_27_09.md`). Eine Niveau-Bedingung gehört deshalb **nicht** in die
  Bewertung, sondern als **nachgelagerter Schritt** in die Erfolgsmessung (Ebene B), vor der Freischaltung — sie fragt, *ob es sich lohnt*,
  aber brutto. Schritt 23 (*„keine Schwelle erst ab X, kein Schnitt“*) gilt für Achsen wie Alter und A4 als Gewichte; eine Freigabe bei null
  ist von anderer Art, wie die DCA-Schwelle in E-243.

*Was (b) entscheidet:* ob und wie ein Niveau verlangt wird — Long und Short, Kern und gepoolt gleich. *Was nicht:* REGEL0 heute (**R**) ·
welche Regeln (**K**) · Regeln je Lage (**F**) · Werte (kein Stop, kein Ziel, keine Hebelstufe). **Heute: nichts** — keine Messung in P2
(E-216), kein Code, Betrieb unverändert.

*Möglichkeiten* (Wirkung · Nachteil):
- **NF1 — Freigabe als Punktwert: das Ergebnis je Handel in ATR liegt im Schnitt über null** — *Empfehlung.*
  - Der Vorsprung **urteilt** (E-257, mit Band); das Niveau **gibt frei** — als Punktwert, wie die DCA-Schwelle in E-243.
  - Im **selben Fenster** und auf **denselben Handeln** wie das Urteil. **In ATR**, weil die ATR-Stufe den Hebel mit der Schwankung senkt — das
    Mittel in ATR kommt dem Konto damit näher als das Mittel in Prozent, in dem gepoolt die schwankungsstarken Werte das Vorzeichen bestimmen.
  - Gewichtet **je Handel**; **je Tag** und **in Prozent** stehen daneben — weicht ein Vorzeichen ab, gibt es einen Vermerk.
  - **Pflichtauskunft:** das Band des Niveaus, die Jahre, das **Konto mit Hebel** brutto (samt Verlustserie, wie 2.690), Kosten als eigene,
    nachgelagerte Zeile.
  - **Scheitert nur die Freigabe:** kein Signal; im Messbericht und in der Vorlage zur Freischaltung *„besser als der Zufall, im Schnitt brutto
    nicht im Plus“* (wie E-243 *„Bewertung mit Vorbehalt“*).
  *Wirkung:* ein Signal heißt *besser als der Zufall* **und** *gleicht im Prüffenster die Drift aus*; ein Fehlschlag ist lesbar (*kein
  Vorsprung* oder *kein Niveau*); folgt der Form, die du in E-243 gewählt hast; einfach.
  *Nachteil:* liegt das wahre Niveau bei null, besteht der Punktwert durch Zufall der Stichprobe in etwa jedem zweiten Fall, unter schon
  tragenden Regeln eher öfter; **im Kern ist sie ein Filter auf das Marktfenster** — sie sperrt Long in fallenden Fenstern und Short fast nie,
  und das Prüffenster ist Vergangenheit (2.599); ein positives Mittel je Handel heißt mit Hebel noch nicht, dass das Konto wächst (dafür die
  Kontozeile); die Simulation muss vor jeder Freischaltung laufen.
- **NF1b — wie NF1, aber mit Band:** die **untere Grenze** des Niveau-Bandes liegt über null; sonst *„Niveau offen“* oder *„Niveau negativ“*,
  kein Signal. Selbsttest vor dem ersten Blick: Ergebnisse je Handel auf Mittel null zentriert und über Blöcke neu gezogen (keine künstliche
  Kurswelt), Soll aus der Stufung, mindestens 1.000 Ziehungen (E-257). *Wirkung:* Fehlfreigabe begrenzt — gleich streng wie das Urteil.
  *Nachteil:* scheitert schon, wenn die untere Grenze des Vorsprungs die Drift nicht deckt — wie oft, ist nicht gemessen; ein Selbsttest
  mehr; ein Band auf einer Größe, die am Fenster hängt, gibt Genauigkeit über die Vergangenheit, nicht über das nächste Fenster.
- **NF6 — Vorsprung plus langfristige Drift über null** (*neu*): statt der Drift des Prüffensters die Drift über viele Jahre und Marktphasen,
  mit eingestellten Werten. *Wirkung:* trennt die Bedingung vom einzelnen Marktfenster. *Nachteil:* unterstellt, dass die Zukunft der
  langfristigen Drift folgt — 2.598 zeigt Jahre von −0,043 bis +0,026; misst nicht mehr *gegen kein Geschäft* im wirklichen Fenster; eine
  Setzung mehr (welcher Zeitraum).
- **NF1k — Freigabe am Konto mit Hebel** (Logwachstum, wie 2.690). *Wirkung:* misst, was am Ende zählt, samt Schwankungsverlust.
  *Nachteil:* hängt an der Hebelstufe, die nicht entschieden ist und aus der Wahrscheinlichkeit des Handels kommt — die Bedingung wäre im Kreis
  gebaut; eine Zahl je Fenster. In NF1 steht sie als Pflichtauskunft.
- **NF1s — eigene Stufe „Signal mit Vorbehalt“:** besteht nur der Vorsprung, kommt trotzdem eine Signalmail, mit Vermerk. *Wirkung:* mehr
  Signale. *Nachteil:* ein Hebel-Signal mit erwartbarem Verlust vor Kosten; E-257: *„keine eigene, weichere Stufe“*; gegen *„jede Mail eine
  Handlung“*.
- **NF2 — Niveau im Urteil selbst** (Bezug der Quote: das Größere aus Grundquote und Kelly-Nullstelle). *Wirkung:* ein Maßstab, kein neues
  Feld. *Nachteil:* nur bei genau zwei Ausgängen richtig — nicht bei Zeitende, Trailing, Liquidation, Kurslücken; REGEL0 hat keine; Ertrag in
  Ebene A (verboten, 2.641); es ist `max(0, nullpunkt)` auf der Quote, in E-257 verworfen; vermischt Vorsprung und Niveau.
- **NF3 — Niveau nur als Pflichtauskunft.** *Wirkung:* mehr Signale, das Niveau steht dabei. *Nachteil:* ein Signal kann brutto im Minus sein
  — genau der Fall aus §5.3, der Hebel vervielfacht ihn (2.690); in E-243 hast du dieselbe Form (W7) nicht gewählt.
- **NF4 — Niveau nach Kosten (netto).** *Wirkung:* fragt direkt nach Geld. *Nachteil:* gegen Regel 2 und deine Vorgaben vom 25.10.; Kosten
  gehören als eigene Zeile in Erfolgsmessung und Positionsführung (2.690).
- **NF5 — Niveau in jedem Jahr über null.** *Wirkung:* Schutz gegen ein gutes Gesamtbild aus einem einzigen Jahr. *Nachteil:* Punktwert je
  Jahr entscheidet im Rauschen — wie das nicht gewählte MA5 (E-257); nach 2.598 fiele fast jede Long-Regel an 2022.
- *Nicht vorgelegt:* **Niveau je Regime** — der Marktzustand ist nicht vorab erkennbar (2.599); das gehört zu **F**.
- **NF0 — offen lassen bis P3.** *Wirkung:* keine Festlegung jetzt. *Nachteil:* der Messplan jeder Hebel-Regel braucht die Antwort vorab;
  bis dahin heißt „Signal“ nur *Vorsprung*.

*Berührt:* E-243 · E-247/E-251 · E-249 · E-253 · E-257 · E-259 · E-261 · **R** · Regel 2 · 2.641.

*Meine Empfehlung:* **NF1.** Sie stellt genau deine Frage — *gleicht die Regel die Drift aus?* —, ohne Kosten und ohne Ertrag in die
Bewertung zu tragen, in der Form, die du in E-243 gewählt hast. Gegen NF1b spricht nicht die Strenge, sondern dass ein Band hier nur die
Vergangenheit genauer macht: das Niveau hängt am Marktfenster, und das nächste ist ein anderes. Das Band steht deshalb als Pflichtauskunft
daneben. **Was du merkst, heute: nichts.**

*Gegenprüfung (zweimal, unabhängig):* Runde 1 (Fakten und Konzept getrennt) fand — Hebelstufe in der Freigabe wäre im Kreis gebaut (jetzt ohne
Hebel); Prozent lässt gepoolt die schwankungsstarken Werte entscheiden (jetzt ATR); das Niveau hängt am Marktfenster (2.598) und NF6 fehlte;
deine Vorgabe *„nachgelagert zu bewerten“* und 2.641 (Ebenen) fehlten — die Bedingung ist Ebene B; Pflichtablauf-Quelle berichtigt; E-243 war
ein **Punktwert**, W7 (nur Auskunft) nicht gewählt; Kelly-Nullstelle als Bewertungseingang verboten; 2.702, Gewichtung je Handel/je Tag. Runde
2 fand — *Niveau ≈ Vorsprung + Drift*, die Bedingung ist im Kern ein Fensterfilter (jetzt vorn); E-139 betrifft den Vorsprung, E-170 F-A nicht
den Kern (jetzt E-145); „kaum Signale“ bei NF1b war nicht belegt; Liquidationsgrenze als Ausgang (E-225); Fehlschlag nach E-243 geregelt;
NF1s gegen E-257; Schritt 23 abgewogen; Wirkung bei NF2–NF5/NF0 ergänzt. Alles eingearbeitet.

**Entschieden 15.12.2026:** Nutzer *„NF1 Punktwert“* → **E-262**. Der Vorsprung urteilt (E-257); das Niveau gibt als Punktwert frei —
Ergebnis je Handel in ATR (ohne Hebel, brutto, alle Handel samt Zeitende, je Handel gewichtet) im Schnitt über null; je Tag und in Prozent
daneben mit Vermerk; Band, Jahre, Konto mit Hebel und Kosten als Pflichtauskunft; scheitert nur die Freigabe, kein Signal. Gegenprüfung
des Eintrags eingearbeitet (u. a. Short-Vorbehalt, Bezugsmenge, ≥ gegen > null, Abgrenzung MB5/SZ1h/B6, Markpreis als Bauabhängigkeit).
Damit sind alle Teilfragen der gemeinsamen Frage Hebel Long + Short entschieden (E-257 bis E-262).

---

### 27.28 Rest von P2 — Arbeitsweise (15.12.2026, entschieden: A → E-263)

Nach E-262 vorgelegt (ohne eigene Vorlage, in der Antwort): N hat seit 05.12. 43 Einträge gebraucht (E-220–E-262); M ist entgegen
E-219 nicht begonnen; §27.24–§27.27 waren im Kern Messplan P3. **A** (gewählt): Rest von N gebündelt mit Vorgaben „wie Spot Kern/Hebel“
und Fragen nur bei Abweichungen, Ausgestaltung der Messung in den Messplan P3, M parallel. **B** (nicht gewählt): Frage für Frage.

**Entschieden 15.12.2026:** Nutzer *„ja können wir gerne nach deinem Vorschlag machen - also bündeln …“* → **E-263**. Das Bündel umfasst
Zeile Spot Alt, Frage 10 samt §27.20 Teil B, Ort der Liste, dazu die Zuordnung von Phasenbild aller Zeilen, Mindestziel Dashboard (W-I)
und Risiko quer; „hängt an F“-Teile bleiben bis F offen; der Prüfmaßstab je Zelle bleibt Frage von N (E-223). Gegenprüfung eingearbeitet.
**Nutzerhaltung:** Fokus Zielerreichung und tragende Komponenten; *„nur diesmal wird erst gebaut wenn es sinn ergiebt“*.

---

### 27.29 Tragende Komponenten: woran wir gescheitert sind und wie K die neuen Kandidaten reiht (Vorlage 15.12.2026, dreimal gegengeprüft; 29 a entschieden 15.12.: ZL1 → E-264; 29 b: MZ3b → E-265; 29 c: KB0 → E-266 — abgeschlossen)

**Worum es geht:** Du hast am 15.12. gesagt: *„Mein Problem ist noch immer der erste Punkt mit der Zielerreichung und tragenden
Komponenten“*; bisher seien wir *„an allen Methoden eigene oder sonstige Literaturvorgaben gescheitert“*, und *„nur diesmal wird erst
gebaut wenn es sinn ergiebt“* (E-263). Diese Vorlage sagt, **woran** wir gescheitert sind, was davon **schon abgesichert** ist, was das
für die **vorhandenen** Kandidaten heißt — und fragt dann **eine** Sache: wie K die **neuen** Kandidaten reiht (**29 a**). Zwei kleinere
Folgefragen (29 b, 29 c) stehen am Ende.

*Woran wir gescheitert sind — fünf Arten:*

| | Art | Beleg in Klartext |
|---|---|---|
| **1** | **Besser als der Zufall, aber kein Geld** | Hebelarm Schritt 1: klarer Vorsprung, aber brutto in 0 von 60 Zellen im Plus (2.597). Kern-Richtung beim Hebel (rsi-Ersteintritt, alle Assets): Vorteil je Handel +0,12 bis +0,17 % gegen 0,48 % Kosten eines Tageshandels (2.690); mit dem Filter „48 h Ruhe“ (die REGEL0-Form) +0,29 bis +0,31 %, die Lücke halbiert sich, das Hebelkonto verliert trotzdem in 3 von 4 Mengen (2.694) |
| **2** | **Zu klein, um gesehen zu werden** („blind“, nicht „ausgeschlossen“) | Auf den REGEL0-Einstiegen sieht die Anlage sicher erst ab ≈ 0,94 % je Handel; ein REGEL0-großer Effekt (≈ 0,5 %) bliebe unentdeckt — größere Wirkungen sind dort aber **ausgeschlossen** (§5.1 P-U1). Auf dem Kern BTC/ETH/SOL ist ein REGEL0-großer Effekt ebenfalls nicht sicher auflösbar (§27.24) |
| **3** | **Trug in der Wahl, hielt dann nicht** (Regime, Epoche, Überanpassung) | Auf 2024 gewählte Ausstiegsform 72 h mit Stop: ungesehen 0 von 4 (2.702). rsi-Ersteintritt: ungesehen 4 von 4, aber stark regimeabhängig, 2. Halbjahr 2025 negativ (2.688). REGEL0 hängt an der Datenlänge (E-136, E-139). Niveau je Jahr von −0,043 bis +0,026 R (2.598); der Marktzustand ist nicht vorab erkennbar (2.599) |
| **4** | **Das Maß war falsch gebaut** | das alte Kriterium B6 als Bezug des Urteils (E-141) |
| **5** | **Die Bauform zerstört den Vorteil** | 2.702: die Einstiege tragen weiter über der Nullwelt, die gewählte Ausstiegsform (72 h, Stop 1,5 ATR) dreht den Vorteil je Handel von +0,33…+0,58 % auf −0,24…−0,35 % (ob Haltedauer oder Stop, ist nicht getrennt) |

Dazu zwei Einordnungen: Was trägt, trägt bisher im **Querschnitt** und auf der **Meide- und Ausstiegsseite** (B1, B4, ATR, B3) — als
**Schadensbegrenzung, nicht als Rendite-Vorsprung** (§19.1); im Einstiegszeitpunkt hat nichts nach Messnorm gehalten. Und Literatur
verliert außerhalb der Stichprobe: bei US-Aktien im Mittel rund ein Viertel, nach der Veröffentlichung gut die Hälfte (McLean/Pontiff 2016;
Aktien, nicht Krypto) — ein Teil des Scheiterns war **erwartbar**, ein völliges Verschwinden erklärt das aber nicht.

*Was davon schon abgesichert ist — „erst bauen, wenn es Sinn ergibt“ steht großteils schon fest:*

| Art | Absicherung |
|---|---|
| 1 | Niveau-Freigabe brutto (E-262); Simulation samt Kontozeile und Kosten vor jeder Freischaltung (Pflichtablauf Schritt 19, E-262); Vorlage zur Freischaltung (E-261, E-262) und dein Ja vor jedem Bau (E-141) |
| 2 | Selbsttest mit Auflösungskurve vor dem ersten Blick, „blind“ bei Fundquote unter 80 % (E-257); Messnorm mit Trennschärfe für jede Zelle (E-223), Ereignisse nach E-242 |
| 3 | **nur teilweise:** Wahl auf einem Fenster, einmal **ungesehen** bestätigt (E-257); im Betrieb Bewährung mit Erwartungsband, Stoppkriterium, Zwischenbilanz Mitte 2027 (E-200 B); neue Regeln verblindet entwickelt (E-200 A). Einen Regime-Schutz im Urteil gibt es **nicht** (MA5b nicht beschlossen, E-257) |
| 4 | Formenprobe 1–3 im Selbsttest, Maßstab-Register; B1–B7 nur noch für die Gültigkeit alter Befunde (E-257) |
| 5 | Niveau-Freigabe über den **ganzen** Handel samt Stop, Ziel, Haltedauer und Ausstieg (E-262; Haltedauer aus dem Ausstieg der Regel, E-225) |

*Was das für die vorhandenen Kandidaten heißt — ehrlich:*
- **Hebel Long:** der stärkste vorhandene Kandidat ist **REGEL0** (rsi-Ersteintritt mit 48 h Ruhe). Er ist **gesehen**, er gehört zu **R**,
  nach der neuen Bauregel zeigt er auf einem Lauf **keinen Vorsprung** (E-258, Lesart), sein Vorteil liegt unter der Auflösung des Kerns,
  und eine Neumessung bräuchte die Öffnung von E-156 (E-170 F-C). Durch die neue Kette käme er sehr wahrscheinlich **nicht**.
- **Hebel Short:** kein Kandidat — der umgedrehte Kern trug nicht (2.696, E-253).
- **Spot Kern:** die Hinweise werden nach dem Ereignis-Maßstab gemessen; unabhängige Fälle bringt erst die Prüfzeit (E-242).
- ⚠️ **Daraus folgt der Kern deiner Sorge:** mit dem, was wir **haben**, wird die neue Kette sehr wahrscheinlich **nein** sagen. Eine
  tragende Komponente kann nur aus **neuen** Kandidaten kommen — neue Information (für Hebel-Einstiege ohnehin Pflicht, E-156, E-170 F-C),
  verblindet entwickelt (E-200 A), einmal gemessen, dann Bewährung (E-200 B). Das ist Forschung mit **offenem Ausgang**; was gilt, wenn
  nichts trägt, legt **H** fest (E-197: das Mindestziel Dashboard mit Mail bleibt).

---

#### 29 a — Wie reiht K die neuen Kandidaten?

E-216 legt für K nur *„Rang und Auswahl aus dem Ideenkatalog“* fest, kein Kriterium; der Katalog führt je Idee meine **Aussicht**
(§20.5: *„Keine Idee hat eine belegte gute Aussicht“*).

- **ZL1 — nach Ziel-Lücken, innerhalb jeder Lücke neue Information und Kombination zuerst** — *Empfehlung.*
  - K reiht nach den **Zellen mit Ziel „Signal“**, für die kein Kandidat die ganze Kette bestanden hat — heute alle: Hebel Long, Hebel
    Short, Spot Kern (E-244, E-247, E-251); Spot Alt, sobald seine Zeile im Bündel N steht.
  - Innerhalb einer Zelle Vorrang für **neue Information** (unabhängig von den ausgereizten Kurs- und Volumenmerkmalen) und
    **Kombination** (deine Vorgabe 27.09.: *„Das System basiert grundsätzlich darauf, dass ein Beitrag selbst schwach ist, aber in Kombination der Effekt stärker ist.“*); verblindet entwickelt (E-200 A).
  - Höchstens **zwei** Vorhaben gleichzeitig (§20.6, Bedarf 5).
  *Wirkung:* K richtet sich nach dem Ziel — Signale je Zelle — statt nach meiner Einschätzung; die Suche geht dorthin, wo nach der eigenen
  Ursachenanalyse der Engpass liegt (Information über das Asset, §5.1).
  *Nachteil:* alle Signal-Zellen sind Lücken — die Reihung **zwischen** den Zellen bleibt offen (Vorschlag: Hebel Long zuerst, E-169:
  Spot wird erst umgesetzt, wenn der Hebel trägt); neue Informationsquellen sind wenige und brauchen teils Monate Sammlung; die
  Marktlage-Ideen aus M tragen den Vermerk F-B und sind beim Hebel nur Information (E-170 F-B) — sie hängen an **F**; offener Ausgang.
- **ZL2 — erst ein Durchstich mit REGEL0**, ob die Kette überhaupt *ja* sagen kann. *Wirkung:* testet die Kette an echten Daten.
  *Nachteil:* sehr wahrscheinlich *nein* (siehe oben), damit wenig Erkenntnis; das ist **R**; braucht die Öffnung von E-156; das ungesehene
  Fenster aus E-257 gibt es nur in der Prüfzeit — es würde den einen Bestätigungstest verbrauchen.
- **ZL3 — neue Information zuerst, unabhängig von den Zellen** (Marktlage je Asset aus M, Börsen-Ereignisse F2). *Wirkung:* setzt direkt am
  Engpass an. *Nachteil:* nicht am Ziel ausgerichtet; Marktlage-Ideen hängen an F.
- **ZL4 — nach der Bilanz der Seite** (dort suchen, wo bisher etwas trug). *Nachteil:* die Register haben kein Feld „Seite“ — die Zählung wäre
  eine Zuordnung von Hand; die Messnorm war für den Querschnitt geeicht; was trägt, ist Schadensbegrenzung — ein Rückzug darauf
  widerspricht deiner Vorgabe, den Vorsprung auszubauen.
- **ZL0 — K ohne Regel.** *Nachteil:* die Reihung bleibt meine Einschätzung.

**Entschieden 15.12. — ZL1** (Nutzer: *„ZL1 Ziel-Lücken“*) → **E-264**.

*Empfehlung 29 a:* **ZL1.** Sie richtet K auf das Ziel aus und auf das, was nach unserer eigenen Analyse fehlt — neue Information. Sie
verspricht kein Ergebnis; das kann ehrlich niemand. **Heute: nichts** — keine Messung in P2 (E-216); K kommt am Ende von P2.

*Berührt:* E-156 · E-169 · E-170 F-C · E-197 · E-198 · E-200 · E-216 (K, H) · E-223 · E-244/E-247/E-251 · E-257 · E-258 · E-262 · E-263 ·
R · F · Regel 3.

---

*Folgefragen nach 29 a (kurz, noch nicht zur Entscheidung):*
- **29 b — Machbarkeitszeile im Katalog:** für Hebel-Regeln ist die Vorab-Prüfung Pflicht (E-257, Schritt 25), für jede Zelle gilt die
  Messnorm (E-223). Offen ist nur, ob Katalog-Ideen **vor** der Vorabfestlegung eine kurze Zeile bekommen (Relevanzgröße, erwartete
  Auflösung, Regime-Abdeckung, Prüfdaten). Vermutlich klein.
- **29 c — Kosten vor dem Bau:** heute sind die Kosten Pflichtauskunft, entschieden wird bei der Freischaltung durch dich (E-262, E-141).
  Offen ist, ob eine Regel, die netto Geld verliert, **automatisch** nicht gebaut wird (feste Sperre) — das käme in der Wirkung dem
  abgewählten NF4 nahe, nur an späterer Stelle (Erfolgsmessung und Positionsführung, nicht Bewertung). Lösungsweg dazu: eine andere
  Kostenbasis (2.690 L1, vertagt).

*Gegenprüfung (dreimal, unabhängig):* Runde 1 (Fakten und Konzept getrennt) — der erste Entwurf (ein Tor mit drei Fragen vor jeder Messung)
hätte nur gefiltert, die Auflösungsprüfung ist für Hebel-Regeln schon Pflicht (Schritt 17/25, E-257), die häufigste Fehlerart fehlte,
„Positivkontrolle“ ist im Projekt anders belegt, 0,62 Pp war Vorsprung je Handel (nicht Quote; berichtigt in E-262 und §27.27). Runde 2 — die
Lenkung nach vier Achsen stützte sich auf einen falsch gelesenen Beleg (48 h Ruhe ist ein Filter, kein Horizont), widersprach der Einordnung
vom 30.09. (Kosten nie in die Beitragsauswahl), las Regel 3 zu weit und war nicht zählbar. Runde 3 — der Durchstich-Kandidat war falsch
zusammengesetzt (2.692 „beide oben“ ist ema + volumenschub), der stärkste ist REGEL0 und damit R, E-156, E-258; Absicherungstabelle
berichtigt (Art 3 nur teilweise, Art 5 über E-262; Ja vor dem Bau E-141). Alles eingearbeitet.

#### 29 b — Machbarkeitszeile: was vor der Messung einer neuen Idee feststehen muss (Vorlage 15.12.2026, zweimal gegengeprüft; entschieden 16.12.: MZ3b → E-265)

**Die Frage:** Soll eine Idee, die nach unserer Norm sicher **kein Urteil** liefern kann, gar nicht erst gemessen werden — und gilt das
auch, wenn sie nur **zu ungenau** wäre, um einen Effekt der gesuchten Größe zu sehen?

*Was es schon gibt:*
- Unter **20 Blöcken** gibt die Messnorm keinen Befund. Bei einer 24-h-Regel ist ein Block 15 Tage; 20 Blöcke sind also rund 300 Tage
  **mit Fällen** (Messnorm).
- Vor dem Selbsttest ist eine **Vorprüfung** Pflicht, ihr Inhalt ist nicht festgelegt. „Blind“ heißt: Fundquote unter 80 % bei der
  vorab festgelegten relevanten Größe (E-257, Pflichtablauf Schritt 25).
- Datenquellen mit NB-Nachweis vor jedem Bau (Vorgabe 07.10.).
- Der Katalog führt keine Spalte für Fallzahl, Blöcke oder Auflösung (E-198).

*Ehrlich vorweg:* das findet nichts. Es verhindert Vorhaben, die nach unserer eigenen Norm leer ausgehen müssen. Gerade der Kern zeigt,
dass genug Blöcke nicht reichen: er hat sie (E-145), sieht einen REGEL0-großen Effekt aber trotzdem nicht sicher (§27.29, Art 2).
Neue Information hat oft wenig Historie — viele Ideen werden als „noch nicht messbar“ dastehen.

*Die Zeile (Inhalt der Vorprüfung, nur Zahlen, nie ein Regelergebnis):*
1. **Blöcke** je Urteilsfenster und Menge (Kern, gepoolt), beide Zählweisen (Tage mit Fällen, Kalenderblöcke mit Fall), bis der Bau
   nach E-257 die Zählung für Regeln in der Zeit festlegt.
2. Verteilung der Fälle in **relativer Zeit** und je **Marktlage als verblindete Kennung** (Regime-Abdeckung) — Jahre und Halbjahre
   erst in der Messung (E-257, E-200 A).
3. Fälle der Prüfzeit nur **hochgerechnet** aus der Rate vor dem 01.12. (E-200).
4. **Ausstieg** festgelegt, bei Einstiegsregeln (E-225); sonst „entfällt“.
5. **Daten** kostenfrei, Bedingungen geprüft, am NB vorhanden oder anbindbar.
6. Grobe **Auflösung** aus Blockzahl und Streuung der Zielgröße, ohne Regelergebnis (Muster E-145): *„sieht sicher erst ab X“*.

*Wann:* in **K** nur aus der Datenlage der Quelle (Tage mit Daten, Zahl der Termine), ohne eine Regel laufen zu lassen — Blockzahl als
Voranalyse wie bei R (E-216), der Katalog bleibt ohne Blick in die Ergebnisse (E-198). Die Fälle einer Regel erst nach ihrer
verblindeten Entwicklung, nur als Zahlen, keine Listen mit Datum (Muster E-258).

**Möglichkeiten:**

- **MZ3b — Stopp bei zu wenig Blöcken oder klar zu grober Auflösung** — *Empfehlung.*
  Nicht gemessen wird, wenn (1) unter 20 Blöcken liegt **oder** (6) mindestens **doppelt so groß** ist wie die relevante Größe.
  Dazwischen wird gemessen, mit Hinweis *„knapp auflösbar“*. Die Idee fällt nicht: sie wird registriert als *„ungemessen — nicht
  auflösbar bis …“* mit Auslöser und **Lösungsweg** (Zusammenlegen über Assets oder Klassen, andere Märkte, Ereignis-Stufe, längere
  Sammlung — neue Fälle ab 01.12. dienen nur dem einen Bestätigungstest). Für Zellen mit Ereignis-Maßstab (Spot Kern, E-242) ist alles
  nur Auskunft.
  *Wirkung:* fängt beide bekannten Leerläufe vor der Messung ab — „kein Befund“ und „zu klein, um gesehen zu werden“. Beides sind nur
  **vorgezogene** bestehende Regeln (20 Blöcke, Schritt 25). Ein Fehlstopp kostet Zeit, keine Idee.
  *Nachteil:* die grobe Auflösung ist eine Schätzung. Der Faktor 2 ist vorläufig und wird im Bau geeicht am Abstand zwischen Schätzung und
  Selbsttest (Kern: geplant 0,62 Pp, im Selbsttest des Vorläufers L-2 1,0 Pp — dieser war nach §27.24 kein sauberer, die
  Richtung aber: die Schätzung war eher zu optimistisch). Die Sperre bei (1) wirkt erst, wenn die
  Blockzählung feststeht.
- **MZ1 — Stopp nur bei zu wenig Blöcken**, die Auflösung als Auskunft. *Wirkung:* nur die harte Norm entscheidet, keine Schätzung.
  *Nachteil:* eine Idee wie der Kern mit genug Blöcken, aber zu grober Auflösung läuft trotzdem in eine tagelange Messung mit
  vorhersehbar „blind“.
- **MZ2 — Zeile nur als Auskunft.** *Wirkung:* volle Sicht, keine neue Regel. *Nachteil:* auch eine Idee mit 8 Blöcken wird gemessen.
- **MZ4 — erwartete Wirkung als Schwelle** („nur messen, wenn X % zu erwarten“). *Wirkung:* filtert am schärfsten. *Nachteil:* eine
  **Bewertung** vor dem Datenblick, gefärbt durch mein Vorwissen (E-200 A).
- **MZ0 — keine Zeile.** *Wirkung:* nichts Neues. *Nachteil:* der Mangel zeigt sich erst nach Vorabfestlegung und Selbsttest.

**Entschieden 16.12. — MZ3b** (Nutzer: *„MZ3b beide Stopps“*) → **E-265**. ⚠️ *Berichtigt nach der Gegenprüfung von E-265:* am Kern greift Stopp (6) **nicht** (Faktor ≈ 1,1–1,8 < 2) — er wäre
„knapp auflösbar“ und würde gemessen; „fängt beide Leerläufe ab“ gilt nur für **klar** zu grobe Fälle. Verhältnis zu E-174: die Zeile ist ein
ergebnisfreier Teil vor der Vorprüfung, E-174 bleibt.

*Empfehlung 29 b:* **MZ3b** — beide Stopps sind bestehende Regeln, nur früher angewandt; nichts fällt, alles bekommt einen Lösungsweg.
**Heute nichts** außer der Regel.

*Berührt:* E-145 · E-198 · E-200 · E-216 · E-225 · E-242 · E-257 · E-258 · E-264 · Messnorm · Pflichtablauf Schritt 25.

*Gegenprüfung (zweimal):* Blockzählung für Regeln in der Zeit offen — beide Zählweisen · Sperre hätte Ereignis-Zellen getroffen — dort
Auskunft · Jahre/Halbjahre und Prüfzeit-Fälle hätten E-200 verletzt — relative Zeit, Hochrechnung · Zählen in K nur aus der Datenlage
(E-198, E-200 A) · „blind“ ist nicht „kein Befund“ · MZ3 war unfair dargestellt — als MZ3b mit Spielraum zur Empfehlung geworden ·
„anderes Messfenster“ als Lösungsweg gestrichen (beim Hebel bleibt der Block 15 T bis H = 5 T, und E-225 verbietet die Suche nach dem
Blick) · Regime-Abdeckung als verblindete Kennung ergänzt.

#### 29 c — Kosten vor der Mail: was mit einer Hebel-Regel geschieht, die brutto trägt, aber nach Kosten je Handel verliert (Vorlage 16.12.2026, zweimal gegengeprüft; entschieden 16.12.: KB0 → E-266)

**Die Frage:** Eine Hebel-Regel hat das Urteil (E-257) und die Freigabe brutto (E-262) bestanden. Nach den echten Bitpanda-Kosten bleibt
je Handel aber **nichts** übrig. Geht dann eine Signal-Mail hinaus — oder nicht?

*Was schon feststeht:*
- Die Bewertung ist neutral; Kosten gehören nur in Erfolgsmessung und Positionsführung (Einordnung 30.09., 2.690). Dein Wortlaut dazu:
  *„die Börse ist kein Thema, erst mit Eröffnen des Trades und der Positionsführung wird es eines“* (30.09.).
- Netto als **Freigabe** (NF4) und das Konto mit Hebel als Freigabe (NF1k) sind abgewählt (E-262); die Kosten stehen als eigene,
  nachgelagerte Zeile in der Pflichtauskunft; vor jeder Verwendung im Betrieb läuft die Simulation auf ungesehenen Monaten (Pflichtablauf
  Schritt 19); vor jedem Bau gibst du dein Ja (E-141).
- ⚠️ **Offen benannt:** jede Sperre nach Kosten kommt in der **Wirkung** dem abgewählten NF4 nahe. Der Unterschied: das **Signal** bleibt
  brutto bewertet und freigegeben (Ebene B); die Kosten entscheiden nur, ob **gehandelt** wird — also an der Stelle, die du am 30.09.
  genannt hast.

*Warum die Frage nicht theoretisch ist:* beim rsi-Ersteintritt auf allen Assets (2.690) schlug das Signal den Zufall klar, der Vorteil je
Handel lag 2025–26 aber bei +0,12 bis +0,33 % gegen 0,48 % Kosten eines Tageshandels — das Hebelkonto verlor in 4 von 4 Mengen. Weniger
Hebel verkleinert den Verlust, dreht aber das Vorzeichen nicht (Lesart aus 2.690; dort lag auch Spot ohne Hebel nur um null). 2024 lag
derselbe Vorteil bei +0,95 % — das Niveau hängt am Marktfenster.

*Das Kriterium (für jede Möglichkeit mit Sperre gleich):* **netto je Handel ohne Hebel** — mittleres Ergebnis je Handel in % des
Positionswerts, brutto, **minus** die Kosten je Handel bei Bitpanda (0,30 % + 0,18 % je Tag Haltedauer, 2.679); auf dem **ungesehenen**
Fenster und **denselben Handeln** wie Urteil und Freigabe (E-257, E-262), Kern und gepoolt je für sich (E-247, E-250). Es hängt nicht an der
Hebelstufe (anders als ein Konto). Hebel Short: gilt erst, wenn Short bei Bitpanda handelbar ist; bis dahin regelt E-252 (keine Mail).

**Möglichkeiten:**

- **KB1 — netto je Handel nicht über null: keine Mail, aber mitschreiben** — *Empfehlung.*
  Die Regel wird mitgeschrieben (Protokoll, Anzeige auf Statusseite und Dashboard **auf Abruf**, wie Hebel Short nach E-252), registriert
  als *„trägt brutto, bei Bitpanda netto nicht nutzbar“*, mit **Lösungsweg** (andere Kostenbasis, 2.690 L1, Phase 4/5 · längeres Halten ohne
  Hebel als eigene Regel, L3 · ein zweiter tragender Beitrag in Kombination, L4) und **Auslöser** für die Wiedervorlage (Kostenbasis ändert
  sich, oder der monatliche Bewährungsstand nach E-200 B zeigt netto je Handel über null → Vorlage an dich). Die Zelle bleibt **Ziel-Lücke**
  im Sinne von E-264, mit Vermerk „brutto erreicht“.
  *Wirkung:* keine Handlung, die nach Kosten im Prüffenster Geld verlor; das Gefundene bleibt erhalten und zuschaltbar.
  *Nachteil:* nähert sich NF4 in der Wirkung (siehe oben); es ist ein Wert aus der Vergangenheit — in einer besseren Marktphase sperrt KB1
  mit, bis der Auslöser greift; ohne Mail gibt es keine echten Handel in EUR als zweite Bewährungsgröße, nur die mitgeschriebene.
- **KB4 — Mail mit Kostenzeile**, du entscheidest je Handel. *Wirkung:* nichts wird automatisch zurückgehalten. *Nachteil:* eine Mail, deren
  Handlung im Schnitt Geld verlor — ähnelt den nicht gewählten Formen „Signal mit Vorbehalt“ (NF1s, E-262) und „Mail mit Vorbehalt“
  (CS2, E-252).
- **KB2 — harte Sperre:** gar nicht gebaut, nur registriert mit Lösungsweg. *Wirkung:* kein Bauaufwand. *Nachteil:* keine Betriebsdaten;
  ändert sich die Kostenbasis, beginnt der Bau von vorn.
- **KB3 — Sperre mit Band:** netto auch am unteren Rand des Bands über null. *Wirkung:* am strengsten. *Nachteil:* strenger als die Freigabe
  selbst (dort Punktwert, die Band-Form NF1b ist abgewählt) — Kosten würden schärfer urteilen als die Bewertung.
- **KB5 — freischalten ohne Hebel.** *Nachteil:* das ist eine andere Regel in einer anderen Zelle (Spot), mit eigener Messung — gehört in
  den Lösungsweg (L3), nicht in diese Frage.
- **KB0 — wie heute:** die Kostenzeile steht in der Vorlage zur Freischaltung, du entscheidest je Regel. *Wirkung:* keine neue Regel; weil
  du jede Freischaltung ohnehin bestätigst, ist der Unterschied zu KB1 im Alltag klein. *Nachteil:* keine feste Linie; was mit einer nicht
  freigeschalteten Regel geschieht (mitschreiben, Lösungsweg, Wiedervorlage), bleibt ungeregelt.

**Entschieden 16.12. — KB0**, abweichend von der Empfehlung (Nutzer: *„denke eher KB0 - hierfür brauchen wir einen validen einstieg, das
liefert Regel0 aktuell nicht.“*) → **E-266**. Damit ist §27.29 abgeschlossen.

*Empfehlung 29 c:* **KB1** — das Signal bleibt brutto bewertet, die Kosten entscheiden nur über die Handlung, und nichts geht verloren:
mitgeschrieben, mit Lösungsweg und Wiedervorlage. **Heute nichts**; gilt ab der ersten Freischaltung in P3.

*Geltungsbereich:* Hebel Long (Short erst, wenn handelbar). Eine Entscheidung zu Spot-Kosten gibt es nicht (Regel 2; Nutzer 25.10., Nachtrag zu E-146; Lesart in E-242: Gebühren nachgelagert);
sie wäre im Bündel N mit der Zeile Spot Alt zu stellen.

*Berührt:* E-141 · E-200 B · E-243 · E-247 · E-250 · E-252 · E-257 · E-262 (NF1b, NF1k, NF1s, NF4) · E-264 · E-265 · 2.598 · 2.679 · 2.690 ·
Einordnung 30.09. · Pflichtablauf Schritt 19.

*Gegenprüfung (zweimal):* Kriterium vom Konto mit Hebel (= abgewähltes NF1k netto) auf **netto je Handel ohne Hebel** umgestellt und
vollständig definiert (Fenster, Kosten, Mengen, Short) · Nähe zu NF4 offen benannt, 30.09. wörtlich als Beleg · „weniger Hebel hilft nicht“
als Lesart eingeschränkt · „sicher Geld kostet“ gestrichen (Niveau hängt am Fenster) · KB4 und KB5 ergänzt · Zielerreichung, Bewährung und
Wiedervorlage geklärt · KB3 und KB0 fair dargestellt · E-252 „auf Abruf“ · Ja vor dem Bau nur E-141 · Titel „vor der Mail“.

### 27.30 Bündel N: Zeile Spot Alt, Rest von Frage 10, Ort der Liste, Zuordnung von Phasenbild, Dashboard und Risiko (Vorlage 16.12.2026, dreimal gegengeprüft; 30 a entschieden 16.12.: HA1 → E-267; 30 b entschieden 16.12.: PB1 → E-268; 30 b2 entschieden 16.12.: ST5 → E-269; 30 c → Vorgabe V16; 30 d entschieden 16.12.: RE2 → E-270; 30 e → Vorgabe V17; 30 f entschieden 16.12.: KS4 → E-271)

**Worum es geht:** E-263 bündelt den Rest von N in **eine** Vorlage. Wo die Antwort wie bei Spot Kern oder Hebel ausfällt, steht sie als
**Vorgabe** in Teil A — jeder kannst du einzeln widersprechen. Gefragt wird nur, wo etwas **abweicht** (Teil B), eine Frage je Antwort.
Heute wird nichts gebaut und nichts gemessen (E-216).

⚠️ **Fund beim Vorbereiten (Gegenprüfung, nachgerechnet):** Die drei laufenden Spot-Alt-Regeln — Mitnahme ×3 (Spot-B1), Upbit-Verkauf
(Spot-B3), Abbau unteres Fünftel (Spot-B4) — sind **nicht nach der Messnorm** gemessen, sondern im Oktober nach **eigenen Vorab-Messplänen**
(Spot §31, §38, §39.6, §42.2, §43: 200 Nullwelt-Ziehungen, eigene Schwellen). Nach der Messnorm wären sie **gar nicht messbar**: der Block ist
`max(15 T, 3 × H)` (`messnorm.py` Z. 826), bei 12 Monaten Horizont (Mitnahme, Abbau) also **1.095 Tage** — ab 2024 nicht einmal **ein** Block,
mit Daten ab 2019 zwei bis drei; nötig sind 20 (Z. 689). Beim Upbit-Verkauf (7 T) wäre der Block nur 21 T — dort fehlen die **Fälle** (32). Die Lesart in E-263 *„B1/B4 sind nach Messnorm im Querschnitt gemessen“* ist damit **falsch** (wird dort
berichtigt). Folge: E-223 erlaubt die Heute-Stufe „Signal“ nur *„wo es nach Messnorm trägt“* — das trifft bei Spot Alt **heute nichts**.
Deshalb ist das die erste Frage (30 a).

#### Teil B — die Abweichungen, eine je Antwort

| | Frage | warum gefragt |
|---|---|---|
| **30 a** | **Heute-Stufe der laufenden Spot-Alt-Regeln** (Spot-B1, -B3, -B4): als Altbefund „Signal“ mit Vorbehalt — oder „Bewertung“? Und wird nachgeprüft? | E-223 verlangt Messnorm; die Regeln laufen seit Oktober |
| **30 b** | **Prüfmaßstab für Spot-Alt-Regeln** — auch für lange Horizonte (12 M), die die Messnorm nicht messen kann | weder Ereignis-Maßstab (Kern) noch Messnorm in der Zeit (Hebel) passt allein |
| ~~30 c~~ | Ort der fertigen Leistungsliste — **nach Gegenprüfung Vorgabe V16** (unten) | fachlich beantwortbar |
| **30 d** | Frage 10 im Kern: Erlös eines Teilverkaufs (K1/K2) — **Rückkauf** in den Bestand oder **Entnahme**? (dein Hinweis: *„der Rückkauf ist mir zu riskant wenn es darum geht zu früh zu verkaufen“*) | E-238 R1: gleichwertig offen |
| **30 e** | **Wohin der Erlös von Spot Alt geht** (Spot-B1/-B3/-B4 sagen *verkaufen*, nicht *wohin*; Spot §42.4 „B-6“) — Gegenstück zu 30 d | offen, nie gestellt |
| **30 f** | **Kapitalschutz-Modus S-5** (nicht gebaut): ins Zielbild? | E-210: *„Frage fürs Zielbild (P2)“* |
| danach | **Paket Spot Kern** (Rest Frage 10, unten), als eine Vorlage mit Vorschlag | N ist erst danach geschlossen |

#### Teil A — Vorgaben

*Zeile Spot Alt (alle Krypto-Bestände außer BTC/ETH/SOL):*
- **V1 Klassen** H · M · S nach Abbau (Spot-B4) (E-222). Geurteilt wurde gepoolt, je Klasse nur Auskunft (Mitnahme in M +1,2 Pp) — der
  Geltungsbereich gehört in jeden Urteilssatz (E-141).
- **V2 Spalten** Meiden · Einstieg · Führung · Ausstieg (E-224); Upbit-Verkauf ist Ausstieg, Auslöser Ereignis (E-221).
- **V3 Ziel-Stufe** „Signal“ in allen vier Spalten — wie Hebel Long/Short (E-223: *„das Ziel darf ‚Signal‘ sein, auch wenn heute nichts
  trägt“*; E-247, E-251).
- **V4 Einstieg = Rolle K: leer, bis eine Lösung funktioniert** (E-89/E-90; Spot §42.5). Mit freien Daten ist ab 2024 kein Einstieg je Asset
  belegbar (E-102); auch K-1/K-2 (Rally-Einstieg nach Dominanz-Spitze) ist gemessen: nicht entscheidbar, nur Vorwärtsprotokoll, *„kein Weg zum
  Signal“* (Spot §44.7). Der Spot-Kauf bleibt eine Marktlage-Entscheidung (Season-Ampel)
  mit geordneter Kandidatenliste.
- **V5 Season-Ampel-Mail — neue Ausnahme nach dem Muster der Wechselmail im Kern** (E-228 gilt *„für die Zeile Spot Kern“*): die Mail kommt
  nur beim Wechsel in eine Stufe mit Handlung — Vorlauf, Season-Klima, Überhitzung, Ende (z. B. *„L aufbauen: Kandidaten …“* oder *„kein
  Neuaufbau“*; `agent/season_ampel.py`) —, ist also eine **Handlungsmail** auf Heute-Stufe **Bewertung** (geprüft an zwei Zyklen, E-124).
  Läuft seit 18.10.; die Ausnahme hält fest, was läuft. *Widersprechbar* — sonst entfiele die Mail (Rücksprache vor dem Entfernen).
- **V6 alles Muss — „vorsehen, nicht sperren, nicht vertrauen“** (E-245, E-249, E-256). Plätze: Meiden, Einstieg (Rolle K), Führung, Ausstieg,
  Season-Ampel, Kandidatenliste.
- **V7 ausführbar:** ja, durch dich (Spot bei Bitpanda) — je Bestand vor dem Bau als Fakt prüfen; gemessen ist die Kurswirkung, nicht die
  Handelbarkeit bei Bitpanda (Spot §39.5).
- **V8 Kosten:** Regel 2 — nie Urteilsgröße; Spot-B1/-B3/-B4 sind freigeschaltet, bei der Mitnahme stehen die Kosten nur als Information in der
  Mail (E-100). Für neue Spot-Regeln gilt E-266 sinngemäß (du entscheidest je Regel bei der Freischaltung; Spot-Kosten E-146, E-242).
- **V9 Umsetzung:** neue Spot-Regeln erst, wenn der Hebel trägt (E-169 F2); Spot-B1/-B3/-B4 und die Season-Ampel **laufen weiter**. *Wirkung:*
  trägt der Hebel nicht, bleibt Spot Alt bei diesen vier.
- **V10 Marktphase:** Regelwahl aus der Kryptophase **hängt an F** (E-170 F-B, E-220, E-263); Abbau hat keinen Regimeschalter (E-107); bei der
  Mitnahme hängt die beste Stufe an der Marktphase (Spot §31.7) — Auskunft, kein Schalter.
- **V11 Grundgesamtheit:** Watchlist-Universum am NB vor jeder Querschnittsregel prüfen (Spot §42.1; §43 Teil G: 2,7 % Fünftelwechsel).
- **V12 vorgemerkt, nicht eingestuft:** W-XI (Trendzustand als Drift-Information für die 506 übrigen Altcoins, Prüfweg Q5 festgelegt, E-193) ·
  W-XV (Delisting, Futures-Start, Upbit außerhalb der Stichprobe, E-192) · F2 Börsen-Ereignisse auf der Meideseite (§20.5) — alle bei K.

*Zuordnung von Phasenbild, Dashboard, Risiko (E-263):*
- **V13 Phasenbild aller Zeilen:** Inhalt und Stufe in **N**, Darstellung in **O** (§27.2, E-216). *Lesart, widersprechbar:* Kryptophase und
  Makrolage als **Information, Muss**, weil das Phasenbild Inhalt des Mindestziels ist (§27.2, E-197); die Zusätze (Volatilitätsregime, Breite,
  Dominanz, Kopplung BTC–Nasdaq) bleiben **Kann** (E-220). Definition „Übergang“ aus M; Regelwahl daraus hängt an F.
- **V14 Mindestziel Dashboard mit Mail, mit und ohne LLM:** **Muss** (E-197: *„das Minimum … unabhängig vom Ausgang der Signalwege“*). A
  Befund-Karte und B Rückblick tragen die Bewertung, C (LLM) bereitet auf und urteilt nicht (E-187). Stufe A war nach E-188 ab 24.11. fällig; mit E-206/E-216 (Bau erst P3) verschoben. Form und Gerät in O.
- **V15 Risiko quer:** Z-3 Drawdown-Notbremse **Muss** (RG-6 schützt Z-3, RM-1, RM-5); W-IV Risikobremse bleibt Rückstand bei K, Anwendung
  braucht F-B (E-196). Offen nur S-5 → 30 f. *(Vermerk: Regelwerksmanual §10 führt S-5 noch als „aktiv“ — widerspricht E-210, wird berichtigt.)*

*Zielerreichung (E-263/E-264), offen:* Einstieg und Meiden von Spot Alt werden mit dieser Zeile **Ziel-Lücken** (E-264); füllen kann sie nur
neue Information. Mit V9, dem Vorschlag „Hebel zuerst“ und höchstens zwei Vorhaben kommen sie **zuletzt** dran. Führung und Ausstieg
tragen heute nur nach eigenem Vorab-Messplan — 30 a.

*Rest von Frage 10 (Spot Kern) — wohin er geht:*
- **Paket Spot Kern nach 30 d** (eine Vorlage mit Vorschlag): Töpfe (einer oder zwei, je Asset oder gemeinsam) · Ziel-Stufe des Rückkaufs
  (E-244) · Prüfmaßstab K1/K2 gegen Halten · K1/K2 gegen die Bänder, Ausgleich über die Raten, bleibt 70/20/10 Ziel (E-240) · Teilverkauf im
  Einheitenvergleich W7 F (E-243) — *diese hängen an 30 d.* Ohne Abhängigkeit, im selben Paket: Pause- und Wiederaufnahme-Regel (Vorschlag
  Rang q, AN3; hängt an F nur, wenn sie die Kryptophase wählt) · Aufteilung q-Stufen/Bestätigung, Menge je Stufe, auf einmal oder gestaffelt
  (E-231, E-233, E-234) · einmal je Episode oder je Bestätigung, davon die Häufigkeit der Nachfüll-Erinnerung (E-241, E-246) · Ende von
  „bereit“ (E-235) · Zoneneintritt als Sparplan-Wechsel · „primär BTC“ auch für die Pause-Raten (E-239) · ob „Signal (Ereignis)“ das Kaufen
  unterdrückt (E-224; bleibt N laut E-263).
- **Messplan P3:** Messanlage, Daten, Selbsttest (E-242/E-243) · Zeitfrage je Asset (E-241) · Ausgestaltung der Maßstäbe.
- **vor dem Betrieb:** Bandzahlen, harte Grenze oder Toleranz (E-241).

---

#### 30 a — Heute-Stufe der laufenden Spot-Alt-Regeln

*Was gemessen ist (Oktober 2026, ab 2024, gepoolt; Mitnahme und Abbau auf dem Watchlist-Universum ohne Kern, Abbau Stichtage 02/2024–09/2025;
Upbit auf allen Upbit-KRW-Listings von Binance-Coins):*

| Regel | Ergebnis | Maßstab damals |
|---|---|---|
| Mitnahme ×3 (Spot-B1) | +4,87 Pp gegen Halten, Bootstrap/Rang 1,00, Gegenprobe 4/4; schwächer werdend: 2025 +3,3 Pp, Klasse M +1,2 | Nullwelt: zufällige Positionen desselben Starttags mit zufälligem Verkaufstag (Spot §31, §39.6) |
| Abbau unteres Fünftel (Spot-B4) | −12,5 Pp in 12 M gegen Zufall der Klasse, Rang 0,000, Selbsttest 4,5 % | beständige Nullwelt: Zufallsfünftel derselben Klasse und desselben Stichtags, Zufallszahl je Coin über alle Stichtage gleich (200); Selbsttest 200 × 1.000 (Spot §43) |
| Upbit-Verkauf (Spot-B3) | Halten nach dem Listing gegen BTC −10,0 Pp in 7 T, Bootstrap 0,014, Rang 0,00 → **schadet** (also: verkaufen); Halter-Sicht in Dollar: fiel in 25 von 32, −8,5 %, Bootstrap 0,043 (knapp über 0,025); rund ein Fall im Jahr | dieselbe Stunde, zufällige Coins derselben Klasse (200) (Spot §38.2, §38.4, §42.2) |

Nach der Messnorm ist **keine** davon prüfbar (12 M → Block 1.095 T; Upbit: 32 Fälle). E-257 sagt für den Hebel: ein neuer Maßstab gilt
**nie rückwirkend**, alte Befunde bleiben unter ihrem alten Maßstab gültig — für Spot gilt das nur sinngemäß. E-223 sagt: Heute-Stufe
„Signal“ nur nach Messnorm. Beides gilt; es widerspricht sich hier. Und die Belege sind **verschieden stark**.

- **HA1 — Altbefund mit Vorbehalt, Nachprüfung in P3** — *Empfehlung.* Heute-Stufe **„Signal (Altbefund)“** für Mitnahme und Abbau, Upbit
  **„Signal (Altbefund, selten)“** — gegen BTC belegt, in Dollar knapp — mit Geltungsbereich (ab 2024, ohne Kern, gepoolt) und dem Satz *„nach eigenem Vorab-Messplan
  Okt. 2026, nicht nach Messnorm“*. Im Messplan P3 nachgeprüft nach dem Maßstab aus 30 b, **zuerst reproduziert** (R-R11).
  *Wirkung:* die Mails laufen unverändert; das Zielbild zählt sie mit sichtbarem Vorbehalt; P3 klärt, ob sie halten.
  *Nachteil:* eine Ausnahme von E-223 — die einzigen „tragenden“ Regeln des Systems tragen nicht nach Messnorm; das muss offen dastehen.
  „Signal (Altbefund)“ ist eine **Kennzeichnung**, keine niedrigere Hürde (E-257 lässt *„keine eigene, weichere Stufe“* zu; Vorbild ist
  „Signal (Ereignis)“ mit eigenem Maßstab, E-242).
- **HA2 — Bewertung bis zur Nachprüfung.** *Wirkung:* E-223 bleibt ausnahmslos bei der Stufe. Weil eine Bewertung *nie als eigene Mail* und
  *nie Auslöser* ist (E-223), laufen die drei Mails nur mit einer **Ausgabeort-Ausnahme** wie im Kern (E-228, E-232, E-235, E-237) weiter.
  *Nachteil:* Führung und Ausstieg von Spot Alt werden Ziel-Lücken, obwohl Befunde vorliegen; da die Messnorm 12 M nie messen kann, bleibt es
  bei „Bewertung“, bis 30 b einen Weg gibt.
- **HA3 — Altbefund ohne Nachprüfung.** *Wirkung:* kein Aufwand in P3. *Nachteil:* der Messstand von Oktober bleibt ungeprüft gegen die
  heutige Anlage; Upbit lag in Dollar schon damals knapp über der Schwelle, die Mitnahme wird schwächer.
- **HA5 — je Regel verschieden:** Mitnahme und Abbau wie HA1; Upbit als Bewertung oder nach einem Ereignis-Maßstab wie E-242 (wenige Fälle).
  *Wirkung:* die Stufe folgt der Stärke des Belegs. *Nachteil:* drei Regeln, zwei Behandlungen; Upbit bräuchte als Bewertung die
  Ausgabeort-Ausnahme aus HA2.
- **HA4 — aussetzen bis zur Nachprüfung.** *Wirkung:* nichts läuft ohne Messnorm. *Nachteil:* nimmt die einzigen gemessenen Spot-Handlungen aus
  dem Betrieb (Rücksprache vor dem Entfernen); kein Befund spricht gegen sie — nur die Mitnahme wird schwächer (2025 +3,3 Pp, Klasse M +1,2).

*Empfehlung 30 a:* **HA1** — die Befunde sind echt, aber nach einem anderen Maßstab; das gehört sichtbar in die Stufe und in P3 geprüft.
**Heute nichts** (keine Änderung an den Mails).

**Entschieden 16.12.:** *„HA1 Altbefund + P3“* → **E-267** — „Signal (Altbefund)“ mit Geltungsbereich und Vorbehalt, Nachprüfung P3 nach
dem Maßstab aus 30 b, zuerst reproduziert; Mails unverändert.

*Berührt:* E-89/E-90 · E-101 · E-102 · E-124 · E-141 · E-193 · E-197 · E-210 · E-220–E-224 · E-228 · E-257 · E-263 · E-264 · Spot §31, §38, §39.6,
§42, §43.

*Gegenprüfung 16.12. (dreimal, eingearbeitet):* Fund „nicht nach Messnorm“ von zwei Prüfern unabhängig gefunden und nachgerechnet
(`messnorm.py` Z. 689, 826) · Upbit-Urteil gegen BTC „schadet“ statt nur Dollar-Sicht · Nullwelten je Regel nach Spot §31.5, §38.2, §43.2 ·
K-1/K-2 gemessen (§44.7) · Season-Ampel als **neue** Ausnahme nach Muster E-228, alle vier Stufen · HA2 braucht Ausgabeort-Ausnahme · HA5 je
Regel ergänzt · E-257 nur sinngemäß, „keine weichere Stufe“ · Ort der Liste als Frage statt Vorgabe · Rest Frage 10 vollständig, Bandzahlen
vor dem Betrieb · Phasenbild „Muss“ als Lesart · Z-3 = Drawdown-Notbremse · Erlös Spot Alt (B-6) als Frage · Zielerreichung offen benannt.

---

#### 30 b — Nach welchem Maßstab wird eine Spot-Alt-Regel geprüft — auch bei 12 Monaten Horizont?

*In einem Satz:* die Messnorm kann Regeln mit langem Horizont nie beurteilen; 30 b legt fest, **womit** sie stattdessen geprüft werden. Wie
das Ergebnis dann **heißen** darf (Signal oder Bewertung), ist die nächste Frage **30 b2** — eine Entscheidung je Antwort.

*Warum gefragt wird:* E-267 verlangt, die drei Altbefunde in P3 **nach dem Maßstab aus 30 b** nachzuprüfen; neue Spot-Alt-Regeln brauchen
ihn vor dem ersten Blick. Die Messnorm verlangt mindestens 20 Blöcke über die Zeit, Block `3 × H` (`messnorm.py` Z. 689, 826). Bei 12 M
sind das ab 2019 zwei bis drei Blöcke; selbst mit Block = 1 × H wären es nur rund 6–7. Schon H 90 T (die eingetragene Spot-Akkumulation)
liegt nach der Norm unter 20 (Block 270 T: ab 2019 ≈ 10, ab 2024 ≈ 3). Der Faktor 3 ist nur für H 5–20 T gemessen; eine Regel für lange
Horizonte gibt es weder in `messnorm.py` noch in den F-Nummern. Blöcke verkleinern, um mehr zu bekommen, verbietet die Methodik (2.95).

*Was die Quellen schon anlegen:* Spot §51.10 (zu E-106): *„rund 1,7 unabhängige Jahre … Belegen lässt sich nur der Querschnitt (gegen
Zufall am selben Stichtag)“*. Der **Abbau**-Messplan (Spot §43.2) löst überlappende 12-M-Fenster mit einer **beständigen Nullwelt** — jeder
Coin bekommt **eine** Zufallszahl für alle Stichtage, damit die Überlappung auch in der Nullwelt steckt; Messung 200 Ziehungen, Selbsttest
200 Zufallswerte × 1.000 Ziehungen (Erstlauf mit 40 nicht bestanden, E-101); die einfache Nullwelt war *„fast halb so breit“*, also zu eng.
Die **Mitnahme** (Spot §31.3) lief gepaart gegen Halten, aber mit Blöcken zu 3 Starttagen bei 365 T Fenster und ohne beständige Nullwelt —
*Vermutung, nicht gemessen: ihr Band war zu eng (Methodik 2.95: Block länger als die Abhängigkeit); ob Rang 1,00 hält, klärt die
Reproduktion in P3.*

**Spot Alt hat vier Arten von Regeln:**

| Typ | woran erkannt | Beispiele |
|---|---|---|
| kurz | Messnorm hat ≥ 20 Blöcke | künftige Regeln mit Tagen bis Wochen |
| lang — *welches* Asset | < 20 Blöcke wegen des **Horizonts**; fragt, welche Bestände | Abbau unteres Fünftel (12 M) |
| lang — *wann* | < 20 Blöcke wegen des **Horizonts**; fragt, wann eine Position verkauft wird | Mitnahme ×3 (12 M), W-XI Trend (zu prüfen) |
| selten | < 20 Blöcke wegen zu weniger **Fälle** | Upbit-Verkauf (32 Fälle), Delisting, Börsen-Ereignisse F2 |

- **PB1 — fester Maßstab je Typ, als Spot-Alt-Teil des Maßstab-Registers (E-257)** — *Empfehlung.*
  - **kurz → Messnorm**, wie sie ist (Querschnitt bei *welches*, in der Zeit bei *wann* — E-257).
  - **lang-welches → Querschnitt je Stichtag mit beständiger Nullwelt** (Muster Abbau, Spot §51.10): je Stichtag und Klasse gegen eine
    gleich große Zufallsauswahl.
  - **lang-wann → in der Zeit, gepaart:** Verkauf nach Regel gegen Halten **derselben** Position; Nullwelt = zufälliger Verkaufstag **mit
    erhaltener Ballung** (die ×3-Auslöser häufen sich in Rallyes — Tagesblock statt Zufallsstunde); beständig über die Stichtage. Die
    Paarung nimmt die gemeinsame Kursbewegung heraus (Methodik Z. 1576); die Überlappung zwischen Stichtagen bleibt — die trägt die
    beständige Nullwelt.
  - **selten → Ereignis-Maßstab** nach E-242/E-243 (Paar-Nullwelt, Rang urteilt).
  - **Für alle langen:** Selbsttest vor dem ersten Blick mit ≥ 1.000 Ziehungen, Soll aus der Stufung, Pflanzung als Auflösungskurve, Formenprobe
    Form 2 „nur ein Regime“ (E-257); Pflichtauskunft je Jahr, Halbjahr, Regime, Klasse; **ein** Bestätigungstest auf dem ersten ungesehenen
    12-M-Fenster (E-200, frühestens 12/2027).
  - **Zwei Riegel gegen Hintertüren:**
    1. *Horizont:* er steht mit der Hypothese fest, fachlich begründet, **vor** der Typbestimmung; ihn zu ändern, um den Typ zu wechseln, ist
       unzulässig (wie PB3, R-R11).
    2. *Zählung:* die Machbarkeitszeile (E-265) zählt für lange Typen **effektiv unabhängige Stichtage** (Stichtage × Abstand ÷ H) und je
       Stichtag und Klasse eine Mindestzahl Coins; der Auflösungs-Stopp (6) rechnet mit dieser effektiven Zahl; Hürde vor dem Blick ist die
       Fehlalarmquote des Selbsttests. Die Mindestzahlen werden im Selbsttest geeicht, nicht gesetzt; der Stopp gilt sofort.
  - **Zuordnung mechanisch** (Horizont + Frage *welches/wann* + Machbarkeitszeile), verblindet, vor dem Blick committet. Anders als **MA4**
    (Maßstab je Regel frei gewählt, in E-257 als Beliebigkeit abgewählt) ist die Liste geschlossen; ändern nur per Vorlage und dein Ja.
  *Wirkung:* jede Spot-Alt-Regel hat ihren Maßstab, bevor jemand in die Daten schaut; die Altbefunde sind in P3 nachprüfbar (R-R11) — Abbau
  fast unverändert, Mitnahme mit beständiger Nullwelt, Ballung und ehrlicherem Band.
  *Nachteil:* ein langer Beleg sagt **„besser als Zufall am selben Stichtag bzw. als Halten derselben Position“**, nicht **„hält über
  Marktphasen“** — dafür gibt es ab 2024 nur rund 1,7 unabhängige Jahre. Er ist damit **weicher** als ein Messnorm-Urteil (wie „Signal
  (Ereignis)“ nach E-242 auch); wie er heißen darf, entscheidet 30 b2. Zwei neue Rechenwege mit eigenem Selbsttest; das Register wird in P3
  gebaut; E-265 bekommt für lange Typen eine eigene Zählung.
- **PB2 — nur die Messnorm.** Lange und seltene Regeln bleiben *„ungemessen — nicht auflösbar“* (E-265). *Wirkung:* ein Maßstab für alles.
  *Nachteil:* keine Spot-Alt-Regel mit 12 M kann je geprüft werden; die Nachprüfung aus E-267 ist **nicht durchführbar** — die Altbefunde
  blieben für immer Altbefunde.
- **PB3 — kürzerer Horizont als Stellvertreter** (z. B. 30 oder 90 T, dann Messnorm). *Wirkung:* Messnorm bleibt. *Nachteil:* misst eine
  **andere** Regel (R-R11); schon 90 T liegen nach der Norm unter 20 Blöcken.
- **PB4 — nur vorwärts** (Bewährung im Betrieb, E-200 B; später E-Werte, Methodik Z. 1588). *Wirkung:* nur ungesehene Daten urteilen.
  *Nachteil:* das erste ungesehene 12-M-Fenster endet frühestens 12/2027; bis dahin nur Zwischengrößen (E-200 B: *z. B. 20 T gegen gleich
  große Zufallsauswahl*, Zwischenbilanz Mitte 2027 — *„früh widerlegen ja, früh beweisen nein“*); E-Werte sind nicht gebaut.
- **PB5 — Rang des Endvermögens mit Positivkontrolle** (Muster W-XI Q5, E-193). *Wirkung:* misst, was am Ende im Depot steht. *Nachteil:* die
  Positivkontrolle *„gibt es bisher für keinen Teil“*; auch das Endvermögen hat nur 1,7 unabhängige Jahre.
- **PB0 — offen bis P3.** *Nachteil:* E-267 verweist auf einen Maßstab, den es nicht gibt; die Wahl fiele erst beim Messplan — nahe an MA4.

*Empfehlung 30 b:* **PB1** — der einzige Weg, auf dem lange Spot-Regeln überhaupt geprüft werden können; er schreibt fest, was der Abbau
schon richtig gemacht hat, und schließt die zwei Hintertüren. Dass ein solcher Beleg weicher ist, steht offen da und wird in 30 b2
entschieden. **Heute nichts.**

**Entschieden 16.12.:** *„PB1 Maßstab je Typ“* → **E-268** — Abbau lang-welches, Mitnahme lang-wann, Upbit selten; Riegel Horizont
und Zählung; Stufe eines langen Belegs → 30 b2.

*Danach 30 b2 (Vorschau):* wie heißt ein bestandener langer Beleg — „Signal (Querschnitt)“ gleich, „Bewertung“ bis zum bestandenen
ungesehenen Bestätigungstest und dann „Signal“, oder höchstens „Bewertung“? Die Altbefunde behalten in jedem Fall ihren Status aus E-267.

*Berührt:* E-101 · E-106 · E-193 · E-200 · E-223 · E-242 · E-243 · E-257 · E-265 · E-267 · Spot §31.3, §38.2, §43.2, §51.10 · Methodik 2.95,
Z. 1576, Z. 1588.

*Gegenprüfung 16.12. (zweimal, eingearbeitet):* H 90 nach der Norm statt nach 1 × H · Methodik Z. 1576 nicht als Lösung der
Stichtags-Überlappung · „weicher“ offen benannt (E-242 nennt sich selbst weicher) und die Stufe als eigene Frage 30 b2 ausgegliedert ·
Mitnahme fragt *wann* → in der Zeit, gepaart, mit Ballung · Riegel gegen freie Horizontwahl und aufgeblähte Stichtagszählung · rund 6–7
Blöcke · Methodik 2.95 statt 2.47 für das Bootstrap-Band · Selbsttest-Zahlen Abbau genauer · E-200 B Zwischengrößen bei PB4 · Zitat
§51.10 statt E-106.

---

#### 30 b2 — Darf eine neue lange Spot-Alt-Regel vor ihrem Bestätigungstest selbst eine Mail auslösen?

*In einem Satz:* eine lange Regel kann den Maßstab aus E-268 in den alten Daten bestehen; der Test auf **ungesehenen** Daten ist aber
frühestens **12/2027** möglich (hergeleitet aus E-200: Prüfzeit ab 01.12.2026 plus 12 M, und nur, wenn die Regel vorher committet war).
Was gilt **dazwischen**?

*Was schon feststeht (Vorgabe, nicht gefragt):*
- Nach bestandenem Bestätigungstest heißt sie **„Signal (lang)“** — E-257 *„einmal ungesehen bestätigt“* gilt sinngemäß (E-267), E-268 legt
  den einen Test fest. „Signal (lang)“ bleibt weicher als ein Messnorm-Signal (ein Fenster, nicht über Marktphasen) und sagt das in jeder Mail.
- **Wen es betrifft:** neue lange Regeln (Typ lang-welches, lang-wann) und — **nach** ihrer Nachprüfung in P3 — Mitnahme und Abbau. Bis zur
  Nachprüfung bleiben die Altbefunde bei E-267. Der Upbit-Verkauf ist Typ *selten* und folgt dem Ereignis-Maßstab (E-242) — nicht Teil von 30 b2.
- **Praktisch** werden neue Spot-Regeln ohnehin erst umgesetzt, wenn der Hebel trägt (E-169 F2, Vorgabe V9).
- „Darf auslösen“ heißt: eigene Handlungsmail. Eine Bewertung kommt nur als Zusatz einer Handlungsmail oder auf die Statusseite (E-223),
  außer es gibt eine eigene Ausgabeort-Ausnahme (wie E-228, Vorgabe V5).

*Die Möglichkeiten:*

- **ST5 — „Signal (lang, in Bewährung)“** — *Empfehlung.*
  Ab bestandenem Maßstab **und** deiner Freischaltung (E-266) löst sie aus, mit **Bewährung nach E-200 B**: vorab ein Erwartungsband,
  ein Stoppkriterium (klar darunter → zurückstufen auf Bewertung), monatliche Zwischenstände auf der Statusseite, Zwischenbilanz Mitte 2027
  mit kürzeren Zwischengrößen (*z. B. 20 T gegen gleich große Zufallsauswahl*) — *„früh widerlegen ja, früh beweisen nein“*. Nach
  bestandenem Bestätigungstest: „Signal (lang)“.
  *Wirkung:* keine Wartefrist (deine Vorgabe 28.11.: *„absichern ja aber keine Wartefristen“*); dieselbe Logik wie bei HA1 für die
  Altbefunde — handeln mit sichtbarem Vorbehalt, laufend überwacht. Nach ihrer Nachprüfung würden Mitnahme und Abbau ebenso geführt.
  *Nachteil:* sie löst aus, **bevor** ungesehene Daten sie bestätigt haben — genau die Lage, in der bisher Befunde *„trug in der Wahl, hielt dann nicht“*
  (§27.29, Art 3). Der Schutz ist das Stoppkriterium; es greift erst nach einigen Monaten.
- **ST1 — „Bewertung“ bis zum Bestätigungstest, dann „Signal (lang)“.**
  *Wirkung:* ausgelöst wird nur, was auf ungesehenen Daten gehalten hat — die strengste Antwort auf „hielt nicht“; nahe an E-242, das
  unabhängige Daten verlangt.
  *Nachteil:* eine **Wartefrist bis 12/2027** — gegen E-200 B (*„Bewährung statt Wartefrist“*). **Ungleich:** eine neue, strenger geprüfte
  Regel stünde unter den Altbefunden (die du mit HA1 handeln lässt; HA2 „Bewertung bis zur Nachprüfung“ hast du abgelehnt). Und bei
  Verkäufen gibt es oft keine Handlungsmail, an die die Bewertung angehängt werden kann — sie stünde dann nur auf der Statusseite.
- **ST2 — gleich „Signal (lang)“** auf den alten Daten, ohne Bewährung.
  *Wirkung:* löst nach bestandenem Maßstab und Freischaltung sofort voll aus.
  *Nachteil:* anders als E-242, das unabhängige Daten verlangt; kein Stoppkriterium; „Signal (lang)“ ohne den Test, der es definiert.
- **ST3 — höchstens „Bewertung“**, auch nach dem Bestätigungstest.
  *Wirkung:* E-223 ohne Ausnahme. *Nachteil:* lange Spot-Alt-Regeln werden **nie** Auslöser; das Ziel „Signal“ der Zeile (V3) wäre für
  Führung und Ausstieg mit langem Horizont unerreichbar.
- **ST4 — je Regel bei der Freischaltung.** *Wirkung:* Einzelfall mit allen Zahlen. *Nachteil:* die Stufe hinge am bekannten Ergebnis —
  die Beliebigkeit, gegen die das Register gebaut wurde (MA4, E-257).

*Empfehlung 30 b2:* **ST5** — sie folgt deiner Vorgabe „keine Wartefristen“ und derselben Logik wie HA1, und die Bewährung mit Stopp ist die
Absicherung, die E-200 B dafür vorsieht. Wer die strengste Absicherung will, nimmt ST1 und akzeptiert die Wartefrist bis 12/2027.
**Heute nichts.**

**Entschieden 16.12.:** *„ST5 in Bewährung“* → **E-269** — „Signal (lang, in Bewährung)“ mit Erwartungsband, Stopp und
Zwischenbilanz nach E-200 B; nach bestandenem Test „Signal (lang)“.

*Berührt:* E-169 · E-200 · E-223 · E-228 · E-242 · E-257 · E-266 · E-267 · E-268 · §27.29.

*Gegenprüfung 16.12. (zweimal, eingearbeitet):* ST5 ergänzt (Bewährung nach E-200 B) und empfohlen statt ST1 — ST1 wäre eine Wartefrist
gegen E-200 B und gegen die Logik von HA1 · ST2 nicht „wie E-242“ (E-242 verlangt unabhängige Daten) · „Signal (lang)“ nach dem Test als
Vorgabe, offen nur die Stufe dazwischen · Altbefunde nur bis zur Nachprüfung bei E-267, Upbit nicht betroffen · „eigene Mail“ nur ohne
Ausgabeort-Ausnahme · 12/2027 als hergeleitet · Verkäufe ohne Trägermail · §27.29 Art 3 statt E-141.

---

#### 30 c → Vorgabe V16: Ort der fertigen Leistungsliste (16.12.2026, zweimal gegengeprüft — keine Nutzerfrage)

Die Gegenprüfung zeigte: die Frage ist **fachlich beantwortbar** — die anderen Orte scheiden nach stehenden Regeln aus. Deshalb Vorgabe,
widersprechbar (wie V1–V15):

- **V16:** beim Abschluss von N entsteht `Basisinfos/Leistungsliste.md` — je Zeile und Spalte die fünf Angaben (E-223); der **Prüfmaßstab
  nur als Verweis** auf E-Eintrag bzw. Register-Schlüssel, nicht wiederholt (eine Quelle). Im Gesamtplan verlinkt, Rückverweis, über
  `dokumente.py` im REGISTER_Dokumente. In **P3** wird sie zur Datenquelle in `bestand.py` mit erzeugtem `REGISTER_Leistungsliste.md` und
  Suite-Prüfung — die Liste geht **je Zelle**, das Maßstab-Register **je Regel** (E-257); die Liste verweist auf dessen Schlüssel, keine
  zweite Kopie. Ab dann nie von Hand.
- *Grenze bis P3:* die Suite prüft nur den Rückverweis, nicht den Inhalt gegen die E-Einträge.

**Nicht gewählt, mit Grund:** gleich erzeugtes Register (OL1 — in P2 wird nicht gebaut, E-206; Register erst in P3, E-268) · dauerhaft von
Hand (OL2 — Register werden *„nie von Hand“* geführt, CLAUDE.md) · Verbleib in §27.20–§27.30 und E-221–E-269 (OL3 — verstreut; verstreute
Angaben waren der Anlass der Register am 06.09.: drei Kandidaten auf falscher Basis gemessen, `schnitt` mit `schnitt50` verwechselt) ·
Abschnitt im Gesamtplan (OL4 — ≤ 1.500 Zeichen je Zeile, ≤ 25.000 gesamt, heute rund 600 frei) · YAML jetzt (schlechter lesbar; der
Umbau in P3 bleibt) · Arbeitsstand (ist Verlauf, kein Zustand) · Excel (kein Diff, keine Suite, am Handy schlecht).

---

#### 30 d — Frage 10 im Kern: was geschieht mit dem Erlös eines Teilverkaufs (K1/K2) — Rückkauf oder Entnahme?

*In einem Satz:* K1 (BTC) und K2 (ETH, SOL) melden *„Teilverkauf erwägen (je ein Zehntel)“*, wenn die Überhitzung kippt (E-232, E-237).
Offen ist seit E-238, was danach mit dem Geld geschieht. Davon hängen ab: die Zahlen im Vorbehalt jeder K1/K2-Mail, ob ein
Rückkauf-Hinweis kommt, der Prüfmaßstab K1/K2 und die Töpfe. *(q = Klima-Lage 0 bis 1; „Zone“ = q ≤ 0,20, also eine tiefe, kalte Lage.)*

*Dein Hinweis (E-237/E-238, wörtlich):* *„bin der Meinung der Rückkauf ist mir zu riskant wenn es darum geht zu früh zu verkaufen“* — und:
*„früh verkaufen und dann wieder einsteigen - das kann meines erachtens nur sinn machen, wenn der Markt eine offensichtliche schwächephase
z.B. nur ein kurzer black swan, sonstiges Ereignis "voerher" kennt und dann wieder weiter unten einsteigt. Als problematisch sehe ich einen
zu frühen verkauf und dann wiedereinstieg.“*
Zwei Lesarten (E-238 v), gleichwertig: stört dich **der frühe Verkauf** — oder **der Wiedereinstieg**? Und: die Schwäche **vorher kennen**
kann keine Regel (E-238 i).

*Was gemessen ist* (Spot §12.9/§12.10; Rückblick, im Kern **ein** Ereignis 2021, nach der Vorab-Regel nicht stimmig; 1,00 = wie Halten):

| | Rückkauf in der Zone — Stück ÷ Halten | Entnahme — (Rest + Entnommenes) ÷ Halten, Wert |
|---|---|---|
| BTC K1 (Start 2015 · 17 · 19 · 21 · 23 · 24) | 0,99 · 1,16 · 1,14 · 1,01 · 1,00 · 1,00 | 0,66 · 0,85 · 0,90 · 0,99 · 1,00 · 1,00 — in **keinem** Start über Halten |
| ETH K2 (2017 · 19 · 21 · 23 · 24) | 1,86 · 1,20 · 1,05 · 1,01 · 1,00 (1,86 beruht auf **einem** Verkauf 30.01.2018) | 0,92 · 1,00 · 1,02 · 1,01 · 1,00 |
| SOL K2 (2020 · 21 · 23 · 24) | 1,16 · 1,15 · 1,09 · 1,02 | 0,97 · 1,03 · 1,09 · 1,02 |

- **So läuft der gemessene Rückkauf** (E-69, Spot §12.10): das Geld **wartet**, bis die Zone kommt; dann je ein Drittel bei q ≤ 0,20 / 0,10 /
  0,05, der Rest spätestens 12 Monate **nach dem ersten Rückkauf in der Zone**. Kommt keine Zone, wartet das Geld — es wird **nie** blind
  nachgekauft. *(Berichtigung: E-238 (iii) und §27.16 lasen „nach 12 Monaten teurer kaufen, wenn keine Zone kommt“ — das stimmt nicht.)*
- **Warten kostet Zeit:** am Stichtag warteten unter K2 bei ETH 9 %, bei SOL 30 % des Eingezahlten auf den Rückkauf; unter K1 bei BTC 0 %.
- **„Weiter unten“ ist nicht gesichert:** die Zone heißt „tiefer in der Lage“, nicht „unter deinem Verkaufskurs“ — K2 auf BTC (nur Auskunft)
  verkaufte 2024 bei 56.000–68.000 $ und kaufte 2026 in der Zone bei 60.000–70.000 $ zurück.
- **Entnahme** sichert echtes Geld (BTC K1 ab 2015: das 4,7-Fache des Eingezahlten entnommen) und kostet auf lange Sicht; bei Starts ab
  2021 fast nichts.
- **Steuer:** Auskunft, nicht in den Zahlen (brutto, Regel 2). Jeder Teilverkauf kann steuerpflichtig sein — in allen Möglichkeiten gleich;
  ein Rückkauf macht ihn nicht rückgängig.

*Die Möglichkeiten — Antwort z. B. „RE2“:*

- **RE2 — Entnahme für alle** — *Empfehlung.*
  *Wirkung:* kein Wiedereinstieg, keine zweite Zeitpunkt-Entscheidung, kein jahrelang wartendes Geld; echtes Geld gesichert. Im Messfokus
  (Starts ab 2021) kostet die Entnahme bei **allen drei** fast nichts (BTC 0,99 · 1,00 · 1,00; ETH/SOL 1,00–1,09). Keine Trennung nach Assets.
  *Nachteil:* bei den langen Starts schlägt K1 bei BTC das Halten in **keinem** Start (2015: 0,66) — der BTC-Hinweis ist dann eine
  Gewinnsicherung mit Preis; das muss jede Mail sagen. Wiederholt sich ein Zyklus wie 2021, kostet sie gegenüber dem Rückkauf. Das
  Verhältnis 70/20/10 verschiebt sich; der laufende Ausgleich über die Raten (E-69) kauft dann langsam nach — ohne Zeitpunkt-Wette, aber
  ungemessen (gemessen wurde je Asset ohne Ausgleich).
- **RE1 — Rückkauf in der Zone für alle** (E-69, die einzige so gemessene Fassung; auf sie stützt sich der K1-Vorbehalt aus E-232).
  *Wirkung:* in den Rückblicken nie spürbar schlechter als Halten (BTC 2015: 0,99, sonst ≥ 1,00); die Mailzahlen stehen.
  *Nachteil:* genau der Wiedereinstieg, den du *„zu riskant“* nennst, bei allen drei; Geld wartet womöglich Jahre (SOL 30 %); „in der Zone“
  heißt nicht „billiger als verkauft“. Der Vorteil hängt an den Starts 2015–2019 und im Kern an einem Ereignis (2021).
- **RE6 — K1 (BTC) mit Rückkauf in der Zone, K2 (ETH/SOL) mit Entnahme.**
  *Wirkung:* der Rückkauf bleibt nur dort, wo die Entnahme bei langen Starts am meisten kostet (BTC); bei ETH/SOL kein Wiedereinstieg.
  *Nachteil:* die Trennung deckt sich 1:1 mit den Assets — der billige Preis der Entnahme bei ETH/SOL kommt vom Asset (ihre Schwäche gegen
  BTC), nicht von der Regel; die Nähe zum Asset-Vorurteil bleibt offen (Regel 3, E-237 d). Der Wiedereinstieg bleibt gerade bei der größten
  Position; zwei Zahlenreihen in den Mails.
- **RE0 — der frühe Verkauf selbst stört:** dann nicht 30 d, sondern **E-237 neu öffnen** (weniger und spätere Verkaufshinweise, V1-artig,
  oder gar keiner wie früher E-148). *Wirkung:* setzt an der Ursache an, wenn das deine Lesart ist. *Nachteil:* öffnet eine entschiedene
  Frage; 30 d ruht bis dahin.
- **RE4 — Erlös in den Topf „bereithalten/einsetzen“** (Boden nach Zone + Kapitulation). *Nachteil:* ein verdeckter Rückkauf mit anderem
  Zeitpunkt als gemessen; nimmt die Topf-Frage vorweg.
- **RE5 — du entscheidest je Fall,** die Mail zeigt beide Zahlen. *Nachteil:* der Prüfmaßstab K1/K2 lässt sich nicht festlegen; zwei
  Zahlenreihen in jeder Mail.
- **RE7 — K2-Erlös nach BTC umschichten.** *Wirkung:* passt zu „primär BTC“ (E-239). *Nachteil:* nicht gemessen; widerspricht dem Aufbau
  ohne Verkauf (E-69 R1) und kommt dem Asset-Vorurteil nahe (Regel 3).
- *Erwogen, nicht aufgenommen:* Rückkauf nur in der Zone ohne 12-Monats-Rest (unterscheidet sich von RE1 nur, wenn die Zone kommt, 0,10/0,05
  aber nicht) · Kursbedingung „unter dem Verkaufskurs“ (ein Fakt als Auslöser, Regel 4).

*Empfehlung 30 d:* **RE2** — sie nimmt deinen Einwand gegen den Wiedereinstieg ernst, braucht keine Trennung nach Assets, und im Messfokus
ab 2021 kostet sie bei allen drei fast nichts. Der Vorteil des Rückkaufs liegt in den langen Starts und im Kern in **einem** Ereignis
(2021). Wer diesen Vorteil behalten will, nimmt **RE1**; stört dich eher der frühe Verkauf, ist **RE0** die ehrlichere Antwort.
**Heute nichts.**

*Danach:* das Paket Spot Kern (Töpfe, Ziel-Stufe des Rückkaufs, Prüfmaßstab K1/K2, Pause-Regel u. a.) als eine Vorlage mit Vorschlag.

*Berührt:* E-69 · E-148 · E-229 · E-231–E-239 · E-243 · E-244 · E-246 · Spot §12.3, §12.9, §12.10.

*Gegenprüfung 16.12. (zweimal, eingearbeitet):* Nutzerzitat vollständig („vorher kennen“), zwei Lesarten (v) mit RE0 · 12-Monats-Frist ab
dem ersten Rückkauf in der Zone, ohne Zone wartet das Geld — E-238 (iii) berichtigt · 21 % gehörten zu K2 auf BTC, K1 0 % · Tabelle
vollständig (SOL/ETH mit Rückkauf), Stück statt Wert · 4,7-Fache (dK1) statt 5,4 (Fassung 1) · „weiter unten“ nicht gesichert (Gegenbeleg
2024/26) · RE3 (ohne Rest) nur erwogen, RE6 und RE7 ergänzt · Steuerzeile.
*Dritte Prüfung 16.12.:* RE1 nicht „überall ≥ Halten“ (BTC 2015 0,99) · RE6 deckt sich mit den Assets (Regel 3 offen) · Entnahme verschiebt
70/20/10 (Ausgleich über die Raten kauft nach) · im Messfokus ab 2021 kostet Entnahme bei allen drei fast nichts → Empfehlung von RE6 auf **RE2**.

*Entschieden 16.12.:* **RE2** (Nutzer: *„ja eher RE2“*) → **E-270**. Dazu vom Nutzer: Reinvestition offen (Spot-Zyklus ~4 Jahre), bei BTC
u. U. vollständiger Verkauf/Tausch offen, Tausch in EURCV löst in Ö keine Steuer aus und darf genutzt werden (Lesart: Weg der Ausführung).

---

#### 30 e → Vorgabe V17: wohin der Erlös von Spot Alt geht (16.12.2026)

Mit E-270 fällt die Antwort **wie im Kern** aus. Nach E-263 ist das deshalb eine **Vorgabe**, der du widersprechen kannst. V17 **überträgt** die
Lesart von E-270 (dort nur für K1/K2) auf Spot Alt:

- **V17:** Der Erlös aus Mitnahme ×3, den Verkaufsanlässen B3 (Upbit-Listing, Futures-Start, Delisting) und dem Abbau gilt als **Entnahme**.
  So ist er in allen Messungen gerechnet: *„In allen Messungen liegt der Erlös in Dollar still“* (Spot §42.4).
- Die Mails nennen schon heute beide Wege, *„verkaufen oder in EURCV tauschen“* (E-122). Ein Tausch löst nach deiner Angabe in Österreich
  keine Steuer aus (E-270). Beim **Abbau** wird meist mit Verlust verkauft, und deine Angabe wirkt dort in **beide** Richtungen: ein Verkauf
  in Fiat realisiert den Verlust, ein Tausch in EURCV schiebt ihn auf. Das steht als Auskunft in der Mail, ohne Empfehlung (Regel 2).
- Ob und wohin **reinvestiert** wird, bleibt offen wie im Kern. Messbar wäre der Erlös in BTC statt in Dollar (Spot §42.4), gemessen ist
  das nicht. Es bleibt eine Messidee bei K.
- Die Entnahme verschiebt den Alt-Anteil im Aufbau 70/20/10 (E-69). Der Ausgleich über die Raten kauft dann langsam nach; das ist ungemessen.
- *Wirkung:* Am Betrieb ändert sich nichts. Spot Alt und Kern folgen derselben Logik.
- *Wogegen du widersprechen könntest:* wenn der Spot-Alt-Erlös z. B. grundsätzlich in BTC oder in den Kern gehen soll. Das wäre eine neue,
  ungemessene Regel.

---

#### 30 f — Kapitalschutz S-5: was wird aus ihm?

*In einem Satz:*
- **Z-3 (Drawdown-Notbremse)** meldet, wenn das ganze Portfolio mehr als 15 % unter seinem Hoch liegt. Gerechnet wird mengenkonstant, Zu- und
  Verkäufe sind herausgerechnet; Wertpapiere gehören dazu. Z-3 ist ein Alarm, keine Automatik, denn es gibt keine Handels-API. Z-3 bleibt
  unantastbar (RG-6, E-210).
- **S-5** sollte bestimmen, was danach geschieht: *„Kapitalschutz — defensiv, hohe Cash-Quote, automatisch bei Drawdown“*
  (Regelwerksmanual §10).
- S-5 ist **nie gebaut** worden. Die Z-3-Mail sagt das seit E-210 selbst.
- Das Manual führt S-5 als „aktiv“. Das ist falsch und wird berichtigt; S-1 bis S-4 prüfe ich dabei mit.
- Einen **Platz** gibt es schon: **„Risiko quer“** zu allen Zeilen (E-221: Z-3, W-IV). Offen ist nur, was S-5 darin sein soll.

*Was dagegen spricht, S-5 so zu bauen, wie es im Manual steht:*
- **Die Regel ist ungemessen.** Dass ein Fakt auslöst, ist nicht das Problem; auch ein ATR-Stopp tut das. Das Problem: Für „−15 % → mehr Cash“
  gibt es keinen Beleg, dass es besser ist als Halten (Regel 4: ein Fakt ist keine Begründung).
- **Es widerspricht der Bodenlogik von Spot Kern.** Dort werden Pause-Raten gesammelt und am Boden eingesetzt (E-231, E-233). S-5 würde im
  Drawdown das Gegenteil tun: Cash aufbauen, wo Spot Kern kaufen will.
- **Ausführen tust du** (E-69, E-232).
- **Einen gemessenen Schutzkandidaten gibt es nur für den Hebel.** W-IV senkt die Hebelstufe oder schließt die Position an ungünstigen schnellen
  Zuständen und Terminen (E-196, auch Führung Hebel Long E-247). Messen ist ohne F-B-Änderung zulässig, für den Betrieb bräuchte es eine
  Änderung von F-B (die langsame Marktlage ist nur Information, E-170). Für Spot Kern und Spot Alt gibt es **keinen** Kandidaten.
- **Was heute schon schützt:**
  - die ATR-Stufe je Einstieg (E-225, E-249)
  - H15 im Hebel (E-248, E-255)
  - die Vorbehalte am Boden (E-233)
  - Z-3 als Alarm

*Die Möglichkeiten — Antwort z. B. „KS4“:*

- **KS4 — KS3, dazu ein Fakten-Zusatz in der Z-3-Mail** — *Empfehlung.*
  - Wie KS3. Dazu nennt die Z-3-Mail ohne Handlungsempfehlung, was du für deine Entscheidung brauchst: Anteile je Zeile (Hebel, Kern, Alt,
    Wertpapiere), offenen Hebel, EURCV-Anteil, den Tauschweg und das Lagebild M.
  - *Wirkung:* Der Alarm wird brauchbar, ohne dass eine ungemessene Regel handelt. Gebaut wird erst in P3.
  - *Nachteil:* Die Mail bleibt ein Alarm ohne Handlung. Das passt nur knapp zu *„jede Mail eine Handlung“*; die Handlung bist du.
- **KS3 — S-5 geht im Platz „Risiko quer“ auf; füllen darf ihn nur eine gemessene Regel.**
  - Für den Hebel ist W-IV der Kandidat. Für Spot wäre ein neuer Kandidat eine messbare Drawdown-Regel bei K, gemessen gegen Halten mit
    Entnahme (wie E-270).
  - Bis dahin bleibt Z-3 der Alarm, und die Handlung liegt bei dir.
  - Im Manual wird S-5 zu „Platz Risiko quer, nicht gebaut“.
  - *Wirkung:* Z-1 *„Kapitalerhalt vor Gewinn“* behält ein Gegenstück. Ein Kursverlust allein löst nichts aus.
  - *Nachteil:* Bis eine Regel gemessen ist und trägt, schützt nichts automatisch. Die Aussicht von W-IV ist gemischt (E-196), und für Spot gibt
    es noch keinen Kandidaten.
- **KS5 — Schutz als Gewicht statt als Verkauf.**
  - Im Drawdown werden Hebelstufe oder Positionsgröße neuer Einstiege kleiner. Das passt zu „Achsen sind Gewichte, keine Blocker“.
  - *Nachteil:* Auch das ist ungemessen. Im Spot widerspricht es der Bodenlogik, weil es dort kleiner kauft, wo E-231 mehr kaufen will.
- **KS0 — S-5 streichen.** Z-3 bleibt Alarm, die Handlung bei dir.
  - *Wirkung:* ehrlich zum heutigen Stand.
  - *Nachteil:* Z-1 hat im Katalog kein Gegenstück mehr. W-IV behält seinen Ort (E-221, E-247). Das Streichen eines Grundsatzes braucht deine
    Zustimmung (Rücksprache vor dem Entfernen).
- **KS1 — Z-3-Mail mit Schutz-Hinweis**, z. B. *„Anteil X in EURCV tauschen erwägen“*.
  - *Nachteil:* Der Hinweis wäre eine ungemessene Regel mit ungemessener Menge. Bei der Trendallokation BTC↔EURCV kam der Ausstieg 54 bis 158
    Tage nach dem Hoch, und sie trug nicht (E-126).
- **KS2 — S-5 wie im Manual, automatisch defensiv.**
  - *Nachteil:* Es gibt keine Handels-API, du führst aus. Die Regel ist ungemessen, widerspricht der Bodenlogik und liegt nahe an F-B. Fachlich
    ist sie ausgeschlossen.

*Empfehlung 30 f:* **KS4.** Der Kapitalschutz bleibt im Zielbild (Platz „Risiko quer“), füllen darf ihn nur eine gemessene Regel. Bis dahin macht
die Z-3-Mail dich mit Fakten handlungsfähig, ohne dass ein Kursverlust allein etwas auslöst. **Heute nichts**, außer der Berichtigung des
Manuals beim nächsten Doku-Schritt.

*Berührt:* E-69 · E-126 · E-170 F-B · E-196 · E-210 · E-211 · E-221 · E-225 · E-231/E-233 · E-247 · E-270 · Regelwerksmanual Z-1, Z-3, §10, RG-6.

*Gegenprüfung 16.12. (zweimal, eingearbeitet):*
- Platz „Risiko quer“ besteht schon (E-221). W-IV gilt nur für den Hebel, für Spot gibt es keinen Kandidaten.
- Widerspruch zur Bodenlogik ergänzt; Regel 4 genauer gefasst (ungemessen, nicht „Fakt löst aus“).
- KS4 und KS5 ergänzt.
- KS1-Beleg aus E-126 statt einer unbelegten Aussage.
- V17: B3 vollständig, BTC als Messvariante, Steuer beim Abbau in beide Richtungen, 70/20/10.

*Entschieden 16.12.:* **KS4** (Nutzer: *„KS4 Platz + Fakten“*) → **E-271**. Manual §10 und Z-3-Zeile berichtigt. Fund beim Prüfen von S-1 bis S-4:
`config.yaml` `strategien` führt S-5 als `aktiv: true`, die alte KI-Analyse bekommt den Namen genannt — Vermerk fürs NB-Bündel/P3.

---

### 27.31 Paket Spot Kern — der Rest von Frage 10 und §27.20 Teil B, eine Vorlage (16.12.2026; 31 a entschieden: AN3s → E-272; 31 b entschieden: S-b1 → E-273; 31 c entschieden: T-a → E-274; 31 d entschieden: D-a → E-275; 31 e entschieden: E1 → E-276 — Paket geschlossen)

*Warum jetzt:* Es ist die letzte Vorlage des Bündels N (E-263). Danach ist N für Spot Kern geschlossen. Was bleibt, gehört in den Messplan P3,
den Bau oder „vor dem Betrieb“. *Nichts wird gemessen* (E-216), *nichts gebaut* (E-206).

*Ehrlich zum Ziel* (E-264, E-265):
- Das Paket schließt die Ziel-Lücken **Einstieg** (Wann fließt das gesammelte Geld?) und **Führung** (Pause, Bänder) der Zeile Spot Kern, aber
  nur als **Bauplan**. Ob es trägt, zeigt erst P3.
- Der bedingte Sparplan in dieser Form ist **ungemessen** (E-227). Verwandte Formen trugen nicht: Pause ≈ Fassung 2 (gegen DCA 0,82 bis
  1,21, vorn in 3 von 7 Startjahren), Gewichten ≈ Fassung 3.
- **Machbarkeit:** 5 Zonen-Episoden nach E-246 in 2015–2026, also etwa ein Boden-Ereignis alle zwei Jahre. Ein „Signal (Ereignis)“ für den Boden ist
  damit erst nach Jahren Prüfzeit möglich (E-242, ehrliche Grenze).
- **Was die Freigabe leistet und was nicht:** W7 F verlangt *nicht weniger Einheiten als DCA mit gleichem Kapital* (E-243). Sie verhindert nur,
  dass eine nicht tragende Pause zum **Signal** wird. Als **Hinweis mit Vorbehalt** käme die Pause-Mail nach E-228 trotzdem, über Jahre bis
  zur Prüfzeit, und ob du pausierst, entscheidest du.

*Kurz erklärt:*
- **q** = Klima-Lage von BTC, 0 bis 1 (E-64).
- **Zone** = q ≤ 0,20, mit den Stufen 0,20 / 0,10 / 0,05.
- **Bestätigung** = Kapitulationstag: Tages- oder 7-Tage-Rendite ≤ −3 σ, q am Vortag ≤ 0,20 (E-229/E-230/E-234).
- **Pause-Raten** = Sparraten, die im Bullenmarkt nicht gekauft, sondern gesammelt und am Boden eingesetzt werden (E-231).
- **K1/K2** = die Teilverkaufs-Hinweise (BTC bzw. ETH/SOL).
- **W7 F** = der Prüfmaßstab der Pause-Raten (gegen DCA, in Einheiten).
- **Bänder** = BTC 50–70 %, ETH 20–30 %, SOL 10–20 % (Arbeitswerte, E-241).

**Erledigt durch E-270/E-271:**
- Rückkauf-Topf und Ziel-Stufe des Rückkaufs entfallen; der Erlös geht **vorerst** in keinen Topf.
- Der Prüfmaßstab K1/K2 ist festgelegt: gegen Halten mit Entnahme.

#### Teil A — Vorgaben (fachlich beantwortbar; du kannst jeder widersprechen)

- **V18 — Menge je Stufe ⅓ als Ausgangsfassung.** Das ist die einzige Form, die gemessen wurde (Rückkauf b2), aber **nicht als tragend**:
  gegen Halten lag b2 bei 0,87–1,01. „Gestaffelt“ ist durch E-229 entschieden. Für das Zusatzgeld bleibt die Menge offen; du setzt keinen
  Betrag (E-233).
- ~~**V19 — Rest-Regel der Pause-Raten am Zoneneintritt verankert:**~~ *(entfällt mit 31 b = S-b1, E-273: ohne Bestätigung bleibt das Geld sidelined)* ~~Der Rest wird spätestens 12 Monate nach dem **ersten Zonentag** eingesetzt.~~
  ~~So lief die Frist auch im gemessenen b2 (`t1`). Ohne Zone wartet das Geld. Die genaue Fassung kommt in den Messplan P3.~~
- **V20 — W7 F misst die Pause-Raten ohne Teilverkauf.** K1/K2 werden getrennt gemessen, die Kombination ist nur Auskunft. Grund: Stufe und
  Maßstab gelten je Gruppe (E-243, E-244).
- **V21 — Die Bänder in der K1/K2-Mail sind ein Fakt, keine Sperre.** Die Mail nennt den Anteil vor und nach dem Zehntel. Eine Sperre wäre
  eine neue, ungemessene Regel und käme zu K.
- **V22 — Wirkung von E-224** (das entscheidet einen Punkt, den E-244 als offen führt): „Signal (Ereignis)“ zählt in der Zeile Spot Kern
  als Signal im Sinn von E-224, mit der Freigabe aus E-243.
  - Der Meide-Eintrag der Zeile ist *„Sparrate aussetzen“*. Erreicht „aussetzen“ mit Freigabe die Stufe „Signal (Ereignis)“, wird die Pause
    zur **Kaufsperre der Rate**, statt nur Hinweis zu sein (E-243, „Lücke aus W3“).
  - „einsetzen“ wird davon nicht unterdrückt.
- **V23 — Ende von „bereit“:** Es endet, wenn q über 0,50 steigt (Episodengrenze E-246). Es steht nur auf der Statusseite, eine Mail gibt es
  nicht. *Folge:* Nach einem Bärenmarkt ohne Kapitulation (wie 2018) kann bereitgehaltenes Geld monatelang ohne Mail auf der Börse liegen
  (Verwahrrisiko, FTX). Willst du dafür eine Mail, widersprich.
- **V24 — BTC-Vollausstieg (E-270):** Er bekommt einen **Platz** in der Spalte Ausstieg, mit der Stufe Muss. Das ist eine Erweiterung von
  E-245 (alles Muss). Der Inhalt ist eine neue Regel bei K, mit eigenem Maßstab gegen Halten mit Entnahme und gemessen gegen die Bodenlogik
  (wie E-271). *Auskunft:* höchstens ein Ereignis je Zyklus, also vermutlich lange nicht messbar.
- **V25 — Reinvestition:** kein Eintrag, nur ein Vermerk bei K (du hast sie offen gelassen, E-270).
- **V26 — In P3 kein Ausgleich über die Raten** (so steht es schon in E-148). Die Raten sind deine Sparplan-Beträge; die Höhe setzt du selbst,
  künftig nach BTC > ETH > SOL (E-148-Nachtrag, E-239).
- **V27 — Später:** Die Bandzahlen, die Frage harte Grenze oder Toleranz und die Frage, ob 70/20/10 Ziel bleibt, kommen vor dem Betrieb.
  E-241 nennt das für die Bandzahlen selbst. Für die Messung sind die Bänder Arbeitswerte.
- **V28 — Bauliste:** Darauf steht zum Beispiel, dass „bereithalten“ nennt, für welche Assets „einsetzen“ gilt. In den Messplan P3 gehören:
  - die Zeitfrage je Asset (E-241)
  - Messanlage, Daten und Selbsttest (E-242/E-243)
  - die Vorbedingungen V1/V2 (q am NB, E-245)

#### Teil B — Fragen an dich (eine nach der anderen)

| # | Frage |
|---|---|
| **31 a** | Woran hängt die **Pause** im Bullenmarkt: an q, an der Kryptophase — oder gar keine Pause? |
| 31 b | Pause-Raten: Einsatz **ab Zoneneintritt** an den q-Stufen oder erst **ab der Bestätigung**? |
| 31 c | Pause-Raten **je Asset** oder **gemeinsam** (gilt „primär BTC“ auch für sie)? „Gemeinsam“ hieße, E-243 zu ändern (Einheiten gelten nur fürs selbe Asset) |
| 31 d | Was löst nach der ersten Kapitulation die **weiteren Teile** aus (damit: „einsetzen“ einmal oder je Bestätigung)? |
| 31 e | „einsetzen“ ab der zweiten Kapitulation als **eigene Mail** (Erweiterung der Ausnahme E-235) oder nur Statusseite? |

*Hängt an 31 a:* Bei „keine Pause“ entfallen 31 b und 31 c (es gibt dann keine Pause-Raten).

---

#### 31 a — Woran hängt die Pause im Bullenmarkt?

*In einem Satz:* Du hast den Sparplan **bedingt** gemacht: Pause im Bullenmarkt, Maximum im Absturz (E-227, Nutzerbild *„DCA bis max 70 k“*).
Für das Maximum am Boden ist entschieden, woran es hängt (Zone + Kapitulation, E-229). Für die **Pause** nicht. Vorgeschlagen war q (AN3, §27.13 b),
entschieden ist es nie.

*Was die Daten zeigen* (Beschreibung, keine Messung — 2024/25 sind dabei schon angesehen, also kein „vor dem ersten Blick“ mehr):
- **q war in den stärksten Anstiegsjahren am höchsten:** im Mittel 2017 0,90, 2021 0,79, 2024 0,65, 2025 0,69.
- **Im ETF-Markt** lag q **nie** über 0,90 (höchstens 0,86 / 0,84) und nur an 45 (2024) bzw. 53 (2025) Tagen bei 0,80 oder mehr. Mit einer hohen Schwelle hätte die Pause also
  fast nie gegriffen; der Sparplan wäre nahezu DCA gewesen.
- **Verwandte Pausen trugen nicht:** Fassung 2 kam gegen DCA auf 0,82 bis 1,21 (vorn in 3 von 7 Startjahren; BTC Start 2017 0,82 ×,
  Zufallszonen 0,59 ×). **Ursache:** Eine Pause an q pausiert genau in den stärksten Jahren (2017, 2021); *„der Trend war stärker als die
  Rückkehr zum Mittel“* (Spot §8.11). Die Pause **nur im Bullenmarkt** ist ungemessen (E-227).

*Die Möglichkeiten — Antwort z. B. „AN3s“:*

- **AN3s — Pause an q, aber still bis zur Freigabe** — *Empfehlung.*
  - Die Schwelle wird in P3 vorab festgelegt und nach W7 F gemessen.
  - **Bis zur Freigabe kommt keine Pause-Mail:** Der Sparplan läuft als DCA, am Boden gelten Zone, Bestätigung und Zusatzgeld wie entschieden.
    Die Pause erscheint nur auf der Statusseite als Auskunft („q-Pause wäre jetzt aktiv“).
  - *Wirkung:*
    - Deine Wahl „bedingt“ (E-227) bleibt, und gemessen wird sie mit dem einzigen Maß, das heute festlegbar ist und für Zone, Bestätigung und
      K1/K2 schon beschlossen ist.
    - Es kommt kein unbelegter Pause-Hinweis in genau den Jahren, in denen Pausen bisher kosteten.
    - Hängt nicht an F.
  - *Nachteil:*
    - Weicht für die Pause von E-228 ab (dort: Wechselmail kommt ohnehin als Hinweis mit Vorbehalt).
    - Bis zur Freigabe, womöglich Jahre, pausiert praktisch nichts.
    - Dein „Bullenmarkt“ wird nur als q abgebildet, und q war im ETF-Markt selten hoch.
- **AN3 — Pause an q, Mail wie E-228** (Hinweis mit Vorbehalt schon vor der Freigabe).
  - *Wirkung:* wie vorgeschlagen seit §27.13 b; du bekommst die Pause gleich als Hinweis.
  - *Nachteil:* Der Hauptnachteil: Eine Pause an q pausiert genau in den stärksten Jahren (2017, 2021). Das ist die belegte Ursache, warum
    Fassung 2 und 3 nicht trugen. Folgst du dem Hinweis, trägst du dieses Risiko über Jahre ohne Beleg.
- **AN1 — Pause an der Kryptophase** („Bullenmarkt“ wörtlich, aus dem Lagebild M).
  - *Wirkung:* trifft dein Wort am genauesten.
  - *Nachteil:*
    - Die Kryptophase hat noch keine Schwellen (M ist erst begonnen) — „hängt an F“, der Punkt bleibt bis F offen.
    - Die langsame Marktlage war bisher nirgends nachweisbar (E-133, E-151).
- **P0 — keine Pause:** Du nimmst „bedingt“ (E-227) zurück.
  - *Wirkung:*
    - Folgt dem Befund, dass Pausen bisher nicht trugen.
    - Der Sparplan läuft als DCA. Am Boden bleiben nur Zusatzgeld „bereithalten“ und „einsetzen“ (E-233, E-234).
    - 31 b und 31 c entfallen.
  - *Nachteil:* Mit der Pause fallen weg:
    - die Pause-Raten und das „Maximum“ (sie gehören zur Gruppe aussetzen · wieder aufnehmen · Maximum, E-244);
    - E-231 (sammeln, am Boden einsetzen);
    - W7 F hat keinen Gegenstand mehr;
    - die Muss-Einträge „Pause-Raten“ und „Bilanz der Episoden“ (E-245);
    - die Wechselmail aus E-228, bis auf den Zusatz „einsetzen“.
- **AN5 — feste Dollargrenze** (z. B. Pause über einem Kurs).
  - *Nachteil:* Die Zahl wäre deine Wahl, keine Messung, und veraltet mit jedem Zyklus. Ähnlich AN2, AN4 und AN6 (Realized Price,
    200-Wochen-Schnitt, Mayer-Multiple): Jedes dieser Maße hat einen belegten Mangel (§27.13 b).

*Empfehlung 31 a:* **AN3s.** Deine Wahl „bedingt“ bleibt und wird mit dem einzigen festlegbaren Maß gemessen. Bis die Messung sie trägt, kommt
kein Pause-Hinweis in Jahren, in denen Pausen bisher kosteten. Willst du den Hinweis gleich, ist **AN3** richtig, mit dem genannten Risiko.
Willst du dein „Bullenmarkt“ wörtlich, ist **AN1** richtig. Hältst du nach dem Befund gar keine Pause für sinnvoll, ist **P0** ehrlich. **Heute nichts.**

*Berührt:* E-64 · E-133/E-151 · E-227 · E-229 · E-231 · E-243 · E-263 · E-264 · E-265 · §27.13 b · Spot §12.1.

*Gegenprüfung 16.12. (zweimal, eingearbeitet):*
- Das Pause-Maß war als Vorgabe verdeckt und ist jetzt Frage 31 a (AN3 nie entschieden), samt der Tatsache, dass q im ETF-Markt selten hoch war.
- V27 eingeengt; Ausgleich über die Raten als V26 (in P3 kein Ausgleich).
- „einsetzen einmal oder je Bestätigung“ ist eine offene Frage (31 d).
- Rest-Regel am Zoneneintritt verankert (sonst greift sie bei „ab Bestätigung“ 2018 nie).
- Wirkung von E-224 konkret benannt.
- Ziel-Lücke und Machbarkeit (E-264/E-265) ergänzt; b2 „gemessen, nicht tragend“.
- *Dritte Prüfung:*
  - Die Freigabe schützt nicht vor dem Hinweis mit Vorbehalt (E-228/E-243); daraus wurde die neue Möglichkeit AN3s.
  - V22: Meide-Eintrag ist „Sparrate aussetzen“, und V22 entscheidet einen in E-244 offenen Punkt.
  - P0 nimmt E-227 zurück; Maximum = Pause-Raten, nicht Zusatzgeld.
  - Hauptnachteil von AN3 ergänzt (pausiert in den stärksten Jahren).
  - Fassung 2 als Spanne angegeben.
- *Für 31 b vorgemerkt:* E-230 („die Bestätigung betrifft nur die übrigen Stufen und das Maximum“) · Nutzerwort zur Kapitulation (E-228) und
  Wahl W2 beim Zusatzgeld (E-234) · Option S-e (ab Bestätigung, ersatzweise ab q ≤ 0,10) · Messertiefe nach Zoneneintritt (−30 % 2018,
  −46 % 2022, E-233) · Regel 4 (Zoneneintritt ist ein Fakt, E-235) · 2026-06 als sechste Bestätigung (vorläufig).

*Entschieden 16.12. (31 a):* **AN3s** (Nutzer: *„AN3s q, still“*) → **E-272**: Pause an q, Schwelle Messung P3, still bis zur Freigabe W7 F; bis dahin DCA, Pause nur als Auskunft auf der Statusseite.

---

#### 31 b — Gesammelte Pause-Raten: Einsatz ab Zoneneintritt oder erst ab der Bestätigung?

*In einem Satz:* Mit E-272 sammeln sich Pause-Raten erst **nach** der Freigabe. 31 b legt fest, **welche Einsatzregel** P3 misst und danach
betrieben wird. Fließt das erste Drittel schon, wenn q in die Zone fällt, oder erst, wenn eine Kapitulation sie bestätigt? *Vor P3 hängt nichts
davon ab*; deshalb gibt es auch die Möglichkeit, die Frage zurückzustellen.

*Was entschieden ist — es zieht in zwei Richtungen:*
- **Für „erst an q“:**
  - **E-229:** die Zonenstufen als *„Kaufstufen des bedingten Sparplans“*; die Kapitulation *„gibt die übrigen Stufen frei — gestaffelt“*.
  - **E-230:** *„die Bestätigung betrifft nur die übrigen Stufen und das „Maximum““*; 2018 hätte die Staffel über q gegriffen.
- **Für „erst an der Bestätigung“:**
  - **Dein Wort (E-228):** *„wichtig wäre die bestätigung über eine kapitulation“*.
  - **Deine Wahl beim Zusatzgeld (E-234):** **W2** — „bereithalten“ an der Zone, „einsetzen“ erst an der Bestätigung. Nicht gewählt hast du dort W3
    (schon bei q ≤ 0,10 / 0,05) und W5 (Bestätigung, sonst ersatzweise q ≤ 0,10).
  - Zum Fall ohne Kapitulation hast du gesagt: *„dann bleibt u.U. Geld Sidelined für später“*. Laut E-234 heißt das: *„bleibt bereit, aber
    ungenutzt“*. Heute hast du ergänzt, ein Zyklus dauere rund 4 Jahre.
- **E-229 selbst lässt offen**, *„welcher Topf an q und welcher an der Bestätigung hängt“*.

*Was die Daten zeigen* (Beschreibung bekannter Zyklen, keine Messung; `Rechenkern_02_10/boden_eigene_variante.txt`, §27.14):

| Episode | q ≤ 0,20 erreicht | q ≤ 0,10 erreicht | Bestätigung |
|---|---|---|---|
| 2015 | 172 T vor dem Tief, danach noch −71 % | 153 T vorher (Kurs +188 % über dem Tief) | 1 T vorher, am Boden |
| 2018 | 25 T vorher, danach −26 % | 8 T vorher | **keine** |
| 2020 | am Tief | nie | 1 T danach |
| 2022 | ≈ 175 T vorher, danach −45 % | 149 T vorher | 149 T vorher (13.06., +42 % über dem Tief; Zwischentief 2022-06), dann 1 T vorher (08.11.) |
| 2026-06 (Gegenfall, vorläufig; Bezug ist ein Zwischentief, kein Tief) | 145 T vorher (+8 %) | 25 T vorher | am selben Tag wie q ≤ 0,10 (25 T vorher) |

Die Bestätigung ist **kein Tief-Beweis**: in 3 von 6 Fällen lag sie an keinem Boden.

*Die Möglichkeiten — Antwort z. B. „S-b1“:*

- **S-b1 — alles erst ab der Bestätigung; ohne Bestätigung bleibt das Geld „sidelined“, bis eine kommt** — *Empfehlung.*
  - *Wirkung:*
    - **Eine Regel für beides:** Pause-Raten und Zusatzgeld folgen genau deiner Wahl W2 samt deinem „Sidelined für später“. Es gibt **keine**
      Rest-Regel und keinen blinden Kauf nach Frist; die Vorgabe V19 entfällt dann für die Pause-Raten.
    - 2015 fließt nichts 150 bis 170 Tage zu früh, sondern erst am Boden.
    - 2018 hätte das Geld bis zur Bestätigung im März 2020 gewartet. Die kam einen Tag nach dem Corona-Tief.
  - *Nachteil:*
    - Das Geld kann lange warten (2018 → 2020 rund 16 Monate). Der Prüfmaßstab W7 F misst gegen DCA mit gleichem Kapital und rechnet dieses
      Warten voll an.
    - Damit fällt der Grund, aus dem in E-230 die Fassung 1 blieb: Dort hieß es, 2018 hätte die Staffel über q trotzdem gegriffen. Unter S-b1
      greift sie 2018 nicht.
    - Auch die Bestätigung schützt nicht vor dem fallenden Messer: 2022 kam die erste bei +42 % über dem Tief.
    - Wie die Stufen 2 und 3 nach der Bestätigung ausgelöst werden (tiefere q-Stufe oder weitere Bestätigung; 2020 wurde q ≤ 0,10 nie
      erreicht), hängt an 31 d.
- **S-b2 — wie S-b1, aber mit der Rest-Regel V19:** spätestens 12 Monate nach dem ersten Zonentag (2018: etwa 11/2019).
  - *Wirkung:* Das Geld wartet höchstens ein Jahr.
  - *Nachteil:* Der Rest-Kauf ist ein Kauf nach Frist ohne Ereignis, also genau das, was „Sidelined für später“ nicht wollte. Pause-Raten und
    Zusatzgeld folgen dann verschiedenen Regeln.
- **S-a — ⅓ je q-Stufe ab Zoneneintritt; die Bestätigung gibt den Rest frei.**
  - *Wirkung:* liest E-229/E-230 am wörtlichsten, hält am wenigsten Geld zurück und greift 2018 rechtzeitig. Der Zoneneintritt wird zum
    Sparplan-Wechsel, die dritte Mail-Ausnahme aus E-235 entfällt.
  - *Nachteil:* Das erste Drittel fließt 2015 und 2022 rund 150 bis 175 Tage vor dem Tief, danach fiel der Kurs noch um 45 bis 71 %. Es
    weicht von deiner Wahl beim Zusatzgeld ab.
- **S-e — ab der Bestätigung, ersatzweise ab q ≤ 0,10** (wie W5).
  - *Wirkung:* deckt 2018.
  - *Nachteil:* 2015 kauft es bei +188 % über dem Tief, 2022 am selben Tag wie die Bestätigung. Gegenüber S-a gewinnt es kaum etwas. Beim
    Zusatzgeld hast du genau diese Form nicht gewählt.
- **S-0 — zurückstellen:** Die Fassung wird im Messplan P3 vor dem Blick festgelegt.
  - *Wirkung:* Nichts hängt vor P3 daran.
  - *Nachteil:* Die Wirkung einer Zelle bleibt nach E-263 eigentlich in N. Die Frage kommt in P3 wieder, ohne neue Daten.
- **S-m — zwei Fassungen vorab festlegen (z. B. S-b und S-a), P3 misst beide mit Korrektur.**
  - *Wirkung:* Die Messung entscheidet.
  - *Nachteil:* Bei etwa einem Boden-Ereignis alle zwei Jahre teilt sich die ohnehin kleine Trennschärfe; eine Freigabe rückt weiter weg
    (E-265).
- **S-c — nur q-Stufen; die Bestätigung ist bloß Information.**
  - *Wirkung:* die einfachste Regel, ohne Warten auf ein Ereignis.
  - *Nachteil:* nimmt der Bestätigung die Rolle aus E-229 (Freigabe der übrigen Stufen).

*Alle Möglichkeiten sind ungemessen*; keine löst vor der Freigabe nach W7 F etwas aus (E-272).

*Empfehlung 31 b:* **S-b1.** Pause-Raten und Zusatzgeld folgen derselben Regel, die du beim Zusatzgeld gewählt hast, samt deinem „Sidelined für
später“. Der Preis ist wartendes Geld, und das rechnet W7 F ehrlich an. Ist dir ein Jahr Warten genug, nimm **S-b2**. Willst du die wörtliche
Lesart von E-229/E-230, nimm **S-a**. **Heute nichts.**

*Berührt:* E-228 · E-229 · E-230 · E-231 · E-234 · E-235 · E-246 · E-263 · E-265 · E-272 · V18/V19 · §27.14.

*Gegenprüfung 16.12. (zweimal, eingearbeitet):*
- Der erste Entwurf empfahl S-e mit dem Grund „wie deine Wahl W2“. Das war falsch: S-e entspricht W5, also der beim Zusatzgeld **nicht** gewählten
  Form. Neue Empfehlung: S-b.
- Tabelle „was zuerst kommt“ aus `boden_eigene_variante.txt` ergänzt.
- S-b-Nachteil nach V19 berichtigt (11/2019, nicht 2020).
- *Dritte Prüfung:*
  - „Sidelined“ heißt „bereit, aber ungenutzt“, nicht Rest-Regel. Deshalb ist S-b geteilt: S-b1 ohne Rest-Regel (Empfehlung), S-b2 mit.
  - Bruch mit der Begründung von E-230 als Nachteil ergänzt.
  - Zeile 2026-06 berichtigt.
  - Stufen 2/3 → 31 d.
- Regel-4-Einwand gestrichen (traf alle Möglichkeiten gleich).
- Kurstiefen ab q ≤ 0,20 aus §27.14 statt der A-Zone.
- S-0 und S-m ergänzt; S-c mit Wirkung.

*Entschieden 16.12. (31 b):* **S-b1** (Nutzer: *„S-b1 Kapitulation“*) → **E-273**: Pause-Raten erst ab Bestätigung, ohne Bestätigung sidelined, keine Rest-Regel (V19 entfällt).

---

#### 31 c — Gesammelte Pause-Raten: zurück ins eigene Asset oder gemeinsam verteilt wie das Zusatzgeld?

*Vorweg das Praktische:* Setzt du die Sparplan-Höhen wie angekündigt nach BTC > ETH > SOL (heute sind es drei gleiche Beträge, E-239), wirkt
„primär BTC“ schon über die Ratenhöhe. Dann unterscheiden sich die Möglichkeiten im Ergebnis vor allem **am Rand der Bänder** (E-241 d). *Das ist
eine Lesart, gerechnet ist es nicht.*

*In einem Satz:* Pausieren die drei Sparpläne (an BTC-q, nach der Freigabe, E-272), sammeln sich die Raten von BTC, ETH und SOL. An der
BTC-Bestätigung fließen sie gemeinsam zurück (E-236, E-273). Offen ist, **wohin**. Damit entscheidet 31 c auch über das „Maximum“, das zur
Gruppe der Pause-Raten gehört (E-243/E-244).

*Was entschieden ist:*
- **Zusatzgeld (E-241, M1):** verteilt im Verhältnis deiner Positionen, begrenzt durch die Bänder. Ein Asset an der Obergrenze bekommt nichts
  (auch BTC, E-241 c), eines unter der Untergrenze zuerst.
- **Dein Wort (E-239):** *„Einzig BTC soll zur kapitulation und tiefen bärenmarkt primär akkumuliert werden und dann eth“*. Ob das auch die
  Pause-Raten und das „Maximum“ meint, ist ausdrücklich offen. Bisher gilt es nur beim Zusatzgeld, und genau das ist diese Frage.
- **Der Prüfmaßstab W7 F (E-243)** misst in **Einheiten**. Das gilt nur, *„wenn die Raten in dasselbe Asset zurückgehen und dazwischen nichts
  verkauft wird“*.

*Messbar ist sauber nur T-a. Welche Verteilung du willst, ist dein Aufbau.*

*Die Möglichkeiten — Antwort z. B. „T-a“:*

- **T-a — je Asset: jede gesammelte Rate geht in ihr eigenes Asset zurück** — *Empfehlung.*
  - *Wirkung:* W7 F misst genau die Zeitfrage (pausieren und am Boden einsetzen gegen DCA), ohne dass eine Umverteilung mitspielt. Deine
    Aufteilung steuerst du über die Sparplan-Höhen.
  - *Nachteil:* Am Boden gelten zwei Verteilregeln (Zusatzgeld nach M1, Pause-Raten nach deinen Plänen). Ein stärker gefallenes ETH oder SOL
    bekommt nur seine eigenen Raten.
- **T-b — gemeinsam, verteilt wie das Zusatzgeld (M1).**
  - *Wirkung:* eine Verteilregel für alles Geld am Boden.
  - *Nachteil:* E-243 muss geändert werden; W7 F rechnet dann in **Wert**. Die Freigabe gegen DCA mischt Zeitpunkt und Umverteilung. Das Rang-Urteil
    bleibt weitgehend sauber, wenn die noch nicht festgelegte Paar-Nullwelt dieselbe M1-Verteilung anwendet.
- **T-c — gemeinsam, primär BTC unabhängig von den Bändern.**
  - *Wirkung:* nimmt E-239 am wörtlichsten.
  - *Nachteil:* wie T-b, dazu ein BTC-Übergewicht über deine Bänder hinaus. Beim Verhältnis hast du die Bänder gewählt, nicht „BTC zuerst“
    (E-240 L1, E-239).
- **T-m — T-a messen, im Betrieb aber nach M1 verteilen.**
  - *Nachteil:* Messung und Betrieb fallen auseinander; gemessen wäre etwas anderes als das, was läuft (stehende Regel „Messgeometrie ist nicht
    Betrieb“). Davon rate ich ab.
- **T-0 — zurückstellen bis zum Messplan P3.**
  - *Wirkung:* Vor der Freigabe der Pause hängt nichts daran.
  - *Nachteil:* Der Einheiten-Vergleich von W7 F bleibt unbestimmt, und der Messplan kann nicht fertig werden.

*Empfehlung 31 c:* **T-a.** Die Pause-Raten beantworten eine Zeitfrage, und die lässt sich nur messen, wenn das Geld im selben Asset bleibt.
„primär BTC“ steuerst du dann über die Sparplan-Höhen und beim Zusatzgeld über die Bänder. Willst du am Boden eine Verteilregel für alles Geld,
ist **T-b** richtig, mit dem Preis einer unschärferen Messung. **Heute nichts.**

*Berührt:* E-148 · E-231 · E-236 · E-239 · E-240 · E-241 · E-243 · E-244 · E-272 · E-273.

*Gegenprüfung 16.12. (zweimal, eingearbeitet):*
- „BTC > ETH > SOL“ ist Lesart (heute drei gleiche Beträge).
- M1 heißt „Positionen in den Bändern“, nicht „primär BTC“.
- „primär BTC“ bei den Pause-Raten ist offen, genau diese Frage.
- Paar-Nullwelt „festlegen“ statt „neu bauen“; Zitat E-243 vollständig.
- Grundlage E-236 ergänzt; „Maximum“ wird mit entschieden.
- T-m genannt und abgeraten; praktischer Unterschied an den Anfang gestellt.

*Entschieden 16.12. (31 c):* **T-a** (Nutzer: *„T-a je Asset“*) → **E-274**: jede Pause-Rate (auch das „Maximum“) ins eigene Asset; W7 F in Einheiten bleibt.

---

#### 31 d — Nach der ersten Kapitulation: Was löst die weiteren Teile der Pause-Raten aus?

*In einem Satz:* Mit E-273 fließen gesammelte Pause-Raten erst an einer Kapitulation (Bestätigung), und zwar gestaffelt (E-229: *„weil das
Tief noch folgen kann“*). Offen ist, **was die weiteren Teile auslöst**.
- Für das **Zusatzgeld** beantwortet 31 d nur das **Wann**: ob „einsetzen“ einmal oder bei jeder Bestätigung kommt (E-241). Die **Menge**
  bleibt dort deine Sache (E-233), du setzt keinen Betrag.
- Bei D-b und D-d bleibt die Frage „einmal oder je Bestätigung“ fürs Zusatzgeld offen.

*Zwei Begriffe, damit nichts verwechselt wird:*
- **Zonen-Episode (E-246):** neu erst, wenn q dazwischen über 0,50 war. E-246 hat sie nur für „bereithalten“ festgelegt. Sie hier auch für den
  Einsatz zu nutzen, ist eine **Lesart**. Danach gab es 5 Episoden (2015-01 · 2018-11 · 2020-03 · 2022-05 · 2026-02, die noch läuft;
  q am 04.10.2026: 0,38).
- **Bestätigungen:** 6 in knapp 12 Jahren (2015 zwei, 2020 eine, 2022 zwei, 2026-06 eine, vorläufig); 3 davon lagen an keinem Boden. **Mehr als
  zwei in einer Episode gab es nie.**

*Was die bekannten Zyklen zeigen* (Beschreibung, keine Messung, immer dieselben Zyklen, E-63; `boden_eigene_variante.txt`):
- **2015:** Bestätigungen im Januar (1 Tag vor dem Tief) und im August (an keinem Boden, BTC danach −7 %). q ≤ 0,10 und ≤ 0,05 waren schon vor
  dem Januar erreicht.
- **2018:** keine Bestätigung. Alles bleibt sidelined.
- **2020:** eine Bestätigung, 1 Tag nach dem Tief. q ≤ 0,10 wurde nie erreicht.
- **2022:** 13.06. (+42 % über dem Tief, am selben Tag q ≤ 0,10) und 08.11. (1 Tag vor dem Tief). q ≤ 0,05 am Tief (09.11.).
- **2026 (läuft):** eine Bestätigung am 05./06.06. (vorläufig), am selben Tag q ≤ 0,10; q ≤ 0,05 bisher nie.

*Die Möglichkeiten — Antwort z. B. „D-a“:*

- **D-a — je ⅓ an jeder weiteren Kapitulation derselben Episode; was übrig bleibt, wartet auf die nächste Episode** — *Empfehlung.*
  - So sähe es aus: 2015 ⅓ Jan., ⅓ Aug. · 2020 ⅓ · 2022 ⅓ Juni, ⅓ Nov. · 2026 bisher ⅓ Juni.
  - *Wirkung:*
    - Es kaufen nur Kapitulationen. Das folgt deinem Wort (*„wichtig wäre die bestätigung über eine kapitulation“*, E-228) und deiner Wahl S-b1.
    - Keine neue Zahl.
    - Der Rest ist eine Reserve für den nächsten Boden, *„Sidelined für später“*.
  - *Nachteil:*
    - **Das dritte Drittel wäre in keinem bekannten Zyklus geflossen**, weil es nie mehr als zwei Bestätigungen gab. Höchstens ⅔ kommen
      je Episode zum Einsatz.
    - 2020 hätten ⅔ zwei Jahre gewartet.
    - 2015 floss das zweite Drittel an einer Bestätigung ohne Boden.
    - *Lesart:* Ob der Rest in der nächsten Episode zum ersten Teil dazukommt oder neu gedrittelt wird, regelt der Messplan P3.
- **D-h — halbe-halbe: ½ an der ersten, ½ an der zweiten Kapitulation derselben Episode.**
  - *Wirkung:* Bei bisher höchstens zwei Bestätigungen kann alles Geld fließen (2015, 2022).
  - *Nachteil:*
    - Das ändert die Vorgabe V18 (⅓ ist die einzige gemessene Form).
    - Die Hälfte ist an genau den bekannten Zyklen abgelesen (E-63).
    - 2015 flösse die Hälfte an einer Bestätigung ohne Boden.
- **D-b — je ⅓ an der nächsten tieferen q-Stufe (0,10, dann 0,05); eine schon erreichte Stufe zählt sofort.**
  - *Wirkung:* An den bekannten Zyklen sieht es am besten aus (2015 alles am Boden, 2022 das letzte Drittel am Tief).
  - *Nachteil:*
    - Genau der Blick auf dieselben Zyklen (E-63), kein Beleg.
    - Nach der ersten Kapitulation kaufen q-Stufen statt Kapitulationen.
    - 2022 flössen ⅔ schon im Juni bei +42 %.
- **D-x — Mischform:** das zweite Drittel an einer weiteren Kapitulation, das dritte an einer tieferen q-Stufe.
  - *Nachteil:* zwei Auslösertypen; ebenfalls an denselben Zyklen gebaut.
- **D-c — was zuerst kommt: weitere Kapitulation oder tiefere q-Stufe.**
  - *Nachteil:* 2022 flössen ⅔ im Juni.
- **D-t — Zeitstaffel nach der Kapitulation:** ⅓ sofort, der Rest nach einer festen Zahl Wochen.
  - *Nachteil:* eine neue Zahl. Und der Takt würde mitentscheiden, wann gekauft wird, nahe an Regel 1 (*„der Takt ist nie Signalgeber“*).
- **D-d — alles an der ersten Kapitulation.**
  - *Nachteil:* widerspricht E-229 („gestaffelt“); 2022 flösse alles bei +42 %.
- **D-m — D-a und D-b vorab festlegen und in P3 beide messen.**
  - *Nachteil:* Die ohnehin kleine Trennschärfe teilt sich (E-265).

*Empfehlung 31 d:* **D-a.** Es bleibt bei einem einzigen Auslösertyp, der Kapitulation, ohne neue Zahl. Was nicht fließt, wird Reserve für den
nächsten Boden. Ist dir wichtiger, dass in einer Episode möglichst alles fließt, ist **D-h** die Alternative; der Preis ist eine Zahl, die an
den bekannten Zyklen abgelesen ist. **Heute nichts.**

*Danach (31 e):* Kommt „einsetzen“ ab der zweiten Kapitulation als **eigene Mail**? Das wäre die Erweiterung, die E-235 offen ließ (berichtigt 16.12.; vorher hier „neue, vierte Ausnahme“); E-235
nennt „einsetzen“ ausdrücklich *keine neue Ausnahme*. Die Alternative ist nur die Statusseite. Davon hängt ab, ob der Nachfüll-Satz aus E-246
(gewählt für den Fall „früh eingesetzt, Boden später“, 2022: 13.06. → 09.11.) eine Mail bekommt.

*Berührt:* E-63 · E-223 · E-228 · E-229 · E-233 · E-234 · E-235 · E-241 · E-246 · E-265 · E-273 · E-274 · V18.

*Gegenprüfung 16.12. (zweimal, eingearbeitet):*
- Beim Zusatzgeld beantwortet 31 d nur das Wann, nicht die Menge.
- Der Episodenbegriff ist Lesart; 2026 ergänzt.
- Nachteil „drittes Drittel nie geflossen“ ergänzt.
- D-h, D-x und D-t ergänzt.
- 31 e geschärft (nach Gegenprüfung 31 e: die Erweiterung, die E-235 vorsah); Nachfüll-Satz richtig zitiert.

*Entschieden 16.12. (31 d):* **D-a** (Nutzer: *„ja denke D-a“*, dazu Eingang „Lage für alle Strategien“ → M §2) → **E-275**.

---

#### 31 e — „einsetzen“ an einer weiteren Kapitulation: Mail oder nur Statusseite?

*In einem Satz:* An der **ersten** Kapitulation einer Episode kommt „einsetzen“ als Zusatz der Wechselmail „Maximum“ (E-235). Mit D-a (E-275)
kommt es an jeder **weiteren** Kapitulation derselben Episode wieder. Vor der Freigabe der Pause (E-272) betrifft das nur das **Zusatzgeld**,
danach auch das nächste Drittel der Pause-Raten. E-235 hat genau diese Frage offen gelassen: *„ob diese Ausnahme auf eine eigene Mail
„einsetzen“ erweitert wird“*. Und dazu notiert: *„Maximum“ gilt fort* (eine **Annahme**, nicht entschieden).

*Was entschieden ist:*
- **E-223:** Bewertung und Information kommen *„nie als eigene Mail“*, und *„nie nur in der GUI“*: Statusseite oder Zusatz einer Handlungsmail
  sind erlaubt.
- **Ausnahmen für die Zeile Spot Kern:**
  - die Wechselmail (E-228);
  - die K1-Mail (E-232, um K2 erweitert in E-237);
  - „bereithalten“ (E-235).

  „einsetzen“ läuft heute als Zusatz der Wechselmail und ist *„keine neue Ausnahme“* (E-235).
- **E-246:** Der Nachfüll-Satz (*„die Zone gilt weiter“*) steht im Zusatz „einsetzen“, *„keine zusätzliche Mail“*. Weiter heißt es dort:
  *„kommt „einsetzen“ nur einmal, braucht der Satz einen eigenen Anlass“*. Mit D-a hat er diesen Anlass jetzt.

*Was die bekannten Zyklen zeigen* (Beschreibung): Eine weitere Kapitulation in derselben Episode gab es zweimal.
- **2015** im August, an **keinem** Boden: BTC danach −7 %, ETH −66 %.
- **2022** am 08.11., einen Tag vor dem Tief.

Bisher also **ein Treffer und ein Fehlhinweis**. Die Episode 2026 läuft noch (eine Kapitulation im Juni, q am 04.10. bei 0,38); eine weitere
Kapitulation wäre genau dieser Fall.

*Die Möglichkeiten — Antwort z. B. „E1“:*

- **E1 — Mail „einsetzen (weitere Kapitulation)“ als Hinweis mit Vorbehalt, dazu die Statusseite** — *Empfehlung.*
  - Das ist die Erweiterung, die E-235 selbst vorgesehen hat (so wie E-237 die K1-Ausnahme auf K2 erweitert hat).
  - Inhalt wie im Zusatz der Wechselmail: Kapitulationszählung, Stand je Asset als Fakt, Nachfüll-Satz. Vor der Freigabe nur fürs Zusatzgeld.
  - *Wirkung:*
    - Es ist eine Handlung (kaufen).
    - Der Tag, der 2022 am Boden lag, käme nicht nur auf der Statusseite an.
    - Selten, bisher höchstens einmal je Episode.
  - *Nachteil:*
    - Eine weitere Mail-Ausnahme in der Zeile Spot Kern.
    - 2015 wäre es ein Fehlhinweis gewesen (danach ETH −66 %). Der Vorbehalt in der Mail muss das sagen: 3 von 6 Kapitulationen lagen an keinem
      Boden.
- **E0 — nur Statusseite** („einsetzen am …“).
  - *Wirkung:* E-223 bleibt wie es ist; die Statusseite ist ein erlaubter Weg.
  - *Nachteil:* Ein Hinweis auf eine Handlung am Tag selbst geht unter, wenn du die Seite an dem Tag nicht öffnest.
- **E3 — jedes weitere Drittel gilt als neuer Wechsel („Maximum, Teil 2“)**, dann trägt die Wechselmail aus E-228 den Hinweis.
  - *Wirkung:* keine neue Ausnahme; der Weg ist derselbe wie an der ersten Kapitulation.
  - *Nachteil:*
    - Vor der Freigabe gibt es keine Pause-Raten und damit keinen Wechsel. Für das Zusatzgeld bliebe die Frage offen.
    - Im Ergebnis ist es dieselbe Mail wie E1, nur anders eingeordnet.
- **E2 — Mail nur, wenn Geld bereitsteht** (Pause-Raten nach der Freigabe oder eingetragenes Zusatzgeld), sonst Statusseite.
  - *Nachteil:* Das Zusatzgeld kennt das System nur über deinen Eintrag (E-233). Ohne Eintrag kommt keine Mail, auch wenn du Geld bereit hast.
- **E4 — als Zusatz der nächsten ohnehin fälligen Mail** (das war O3 in E-235, nicht gewählt).
  - *Nachteil:* Am Boden steht keine Spot-Kern-Mail an; der Hinweis käme zu spät.

*Empfehlung 31 e:* **E1.** Die Erweiterung ist eng (selten, eine Handlung, Hinweis mit Vorbehalt), und eine Kapitulation am Boden gehört in eine
Mail. Der Fehlhinweis von 2015 steht ehrlich als Vorbehalt darin. **Heute nichts.**

*Danach:* Das Paket Spot Kern ist mit 31 e geschlossen. Was bleibt, geht in den Messplan P3, in den Bau oder ist eine Frage „vor dem Betrieb“ (V27).

*Berührt:* E-223 · E-228 · E-232 · E-233 · E-235 · E-237 · E-246 · E-272 · E-275.

*Gegenprüfung 16.12. (zweimal, eingearbeitet):*
- E1 ist die Erweiterung, die E-235 vorgesehen hat, keine „vierte Ausnahme“.
- „Maximum gilt fort“ ist Annahme.
- E3 (weiteres Drittel als Wechsel) und E4 (O3) ergänzt.
- Fehlhinweis 2015 und die laufende Episode 2026 ergänzt.
- E0-Nachteil richtiggestellt (die Statusseite ist erlaubt).
- E-246-Zitate vollständig.

*Entschieden 16.12. (31 e):* **E1** (Nutzer: *„E1 Mail + Statusseite“*) → **E-276**. **Paket Spot Kern geschlossen**; N geschlossen außer den Vermerken „hängt an F“ (E-263) → V16 Leistungsliste.

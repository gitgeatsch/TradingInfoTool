# Voranalyse Scheideweg Fall 4 — warum trägt nichts? Ursachen und Prüfplan (17.11.2026)

> Zurück zum laufenden Plan: [`Gesamtplan.md`](Gesamtplan.md) · Grundlage: [`Vorabfestlegung_Scheideweg_Ende_November_08_11.md`](Vorabfestlegung_Scheideweg_Ende_November_08_11.md)
> §3.2 Fall 4 · E-178 (S8, Fall 5 erledigt) · Nutzer 17.11.: *„ein Grundsatzentscheid erfolgt erst wenn wir alle Optionen geprüft
> haben … auch neue Optionen und Möglichkeiten in die Diskussion bringen“*

**Stand: gerechnet und gegengerechnet am 17.11. (§5); W-Wege einzeln §9–§17 bis 26.11. (E-187–E-196), Nutzer: *„ja alle Punkte mit P-U5“*.** Die Ursachenanalyse kommt vor den W-Wegen, weil eine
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

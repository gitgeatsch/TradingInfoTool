# Voranalyse Scheideweg Fall 4 — warum trägt nichts? Ursachen und Prüfplan (17.11.2026)

> Zurück zum laufenden Plan: [`Gesamtplan.md`](Gesamtplan.md) · Grundlage: [`Vorabfestlegung_Scheideweg_Ende_November_08_11.md`](Vorabfestlegung_Scheideweg_Ende_November_08_11.md)
> §3.2 Fall 4 · E-178 (S8, Fall 5 erledigt) · Nutzer 17.11.: *„ein Grundsatzentscheid erfolgt erst wenn wir alle Optionen geprüft
> haben … auch neue Optionen und Möglichkeiten in die Diskussion bringen“*

**Stand: gerechnet und gegengerechnet am 17.11. (§5), Nutzer: *„ja alle Punkte mit P-U5“*.** Die Ursachenanalyse kommt vor den W-Wegen, weil eine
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




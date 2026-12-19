# IK — Wie und wann eine intelligente Komponente eingesetzt wird: Voranalyse (ab 18.12.2026)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md). Auftrag: **E-290**. Literatur: [`Recherche_LLM_Einsatz_17_12.md`](Recherche_LLM_Einsatz_17_12.md).
> Vorbefunde: [`Bilanz_LLM_Komponente_21_10.md`](Bilanz_LLM_Komponente_21_10.md), [`Voranalyse_Dashboard_LLM_28_10.md`](Voranalyse_Dashboard_LLM_28_10.md),
> [`Voranalyse_G7_Stufe3_finales_LLM_08_11.md`](Voranalyse_G7_Stufe3_finales_LLM_08_11.md). Vorgänger in P2: [`Voranalyse_O_Oberflaeche_17_12.md`](Voranalyse_O_Oberflaeche_17_12.md) (O abgeschlossen, E-302).

**Fassung 2 nach Gegenprüfung und Nachprüfung, 18.12.2026.** Kein Bau, keine Messung (E-216); Recherche, Voranalyse, Abstimmung.
*Gegenprüfung Fassung 1 → 2: 9 Muss-Befunde eingearbeitet — drei verdeckte Wahlen in §2 (Wahrscheinlichkeit, Gemini-Folge, Prüfblock-Ersatz) sind
jetzt Fragen an dich; §3 hat eine Restregel und die „dagegen“-Zellen; Regel 3 war falsch herangezogen (F-227); IK-1 legt nur die **Menge** fest, die
Reihenfolge geht an K (E-264), mit Machbarkeitszeile (E-265); ergänzt: Folge für E-206, Eingang für R/K/H, Komponenten außer LLM; §1.5 Nr. 4 berichtigt.*

**Auftrag (Nutzer 17.12., E-290):** *„… nicht nur das Thema einem LLM Fragen zu stellen, auch der Ansatz sollte geprüft werden wie und wann ein LLM
eingesetzt werden kann … z.B. Dashboard - Makro Bewertung, Signale, Risiko, Abhängigkeiten bewerten, Warscheinlichkeiten, etc. Hier sollte es auch
bereits Literatur und weitere Erkenntnisse geben.“*

**Was IK entscheidet (E-290):** je **Bereich × Einsatzart**, **ob** und mit welchem **Prüfweg** etwas in den Messplan P3 kommt, und was **ohne
Messung** als „ungeprüft“ zulässig ist (Stufe C nach E-187). Die **Reihenfolge** im Messplan legt K fest (E-264). Ob eine Komponente **einordnet oder
auslöst**, bleibt die vorgemerkte Grundsatzfrage an dich **unter Messvorbehalt** in P3 (E-289 C). Dazu ausdrücklich: *„intelligente Komponente (LLM
u. a.)“* — §3.2 behandelt die Komponenten außer LLM.

---

## §1 Bestand (18.12., nur gelesen)

### 1.1 Im Betrieb am NB ruft heute **kein** LLM auf

Gemessen, nicht nur aus dem Code: NB-Export 04.12. `llm_aufrufe_heute` = 0 bei allen Anbietern, `llm_kontingent` leer (K-LLM-AUS-1, erfüllt 04.12.).
Für den 18.12. selbst bestätigt das erst der nächste Export. Die Jobs mit LLM-Bezug laufen im Takt, steigen aber **vor** dem Modellaufruf aus:

| Job | Warum kein Aufruf |
|---|---|
| REGEL0-Prüfblock (stündlich :05) | `regel0_llm.yaml` `mail_block`/`schatten` = false (E-202), fail-closed |
| Hebel-Screening (15 min) | `ALTE_KETTE_STILLGELEGT = True` (fest im Code, E-164/E-166) |
| Multi-Asset-Batch (Mo–Fr 9/19 Uhr) | dito |
| Thesen/Kategorie-Synthese (06:15) | `thesen_pausiert: true`, fail-closed |
| Marktscan-Rückverfolgung (07:00) | `marktscan.aktiv: false`, fail-closed |

Claude/Anthropic wird nirgends aufgerufen. Regime, REGEL0-Rechnung, Spot B1/B3/B4, Season-Ampel, H15 und alle Mailtexte sind **deterministisch**.
Statusseite und GUI haben **keinen** Dialog mit einem Modell.

### 1.2 Gebaut, aber still

| Rolle | rein → raus | Wirkung, wenn eingeschaltet |
|---|---|---|
| REGEL0-Prüfblock (MARKT, TRADER ×5; ENTSCHEIDER aus) | geplanter LONG + Lage → stützt/neutral/dagegen | **einordnen**, kippt nichts |
| Rollen-Kette A (Analyst) | Makro-/Leitmarkt-Fakten → Lagebild je Klasse | einordnen |
| Rollen-Kette BC (Trader) | Fakten je Asset → KAUFEN/HALTEN/VERKAUFEN | ⚠️ **löst aus** (Signal + Mail, `betriebsart: scharf`) |
| Rolle G (Z.ai Zweitmeinung) | Urteil + Fakten → Einwand | Vermerk, kein Veto |
| alte Spot-, Hebel-, Multi-Asset-Kette | Indikatoren/Fakten → Signal | ⚠️ **löst aus** |
| Marktscan-Begründung, Thesen | Kandidat/Thesen → Text, Rangfolge | aufbereiten, **löst Mails aus** (Kaufkandidaten-Mail, „schneller Wechsel“) |
| A1 Ereignis-Leser (`agent/ereignisse.py`) | Meldungen → Ereigniszeilen | einordnen; **nur Desktop**, nicht im Betrieb |
| G7 Sichten + finales LLM | Zustände → Gutachten/Bedenkenstufe | Rückspiel am Desktop; Live-Fassung nicht gebaut |

### 1.3 Eigene Vorbefunde

- **Elf Wege (Bilanz 21.10.):** keiner bringt einen messbaren Mehrwert für REGEL0. Querschnitt: *Engpass ist die Information, nicht das Modell*;
  das LLM neigt zur Warnung (Pessimismus 43–52 %); das Urteil rauscht (5/5 Stimmen einig nur 34–45 %); L-C (Asset-Nachrichten): 43 von 112 Assets nie
  genannt, 94 % der Nennungen außerhalb der Top 50; L-C2 (Marktnachrichten) trägt nicht.
- **G7 (abgeschlossen 02.12., E-213):** Sichten und finales LLM tragen nicht (G7-st3 p 0,483/0,359; Bedenken ≥ 1 bei 77–79 %, auch Risiko b24 nicht
  vorhergesagt); G7-S7 (Ereignisse je Asset) nicht trennbar, LLM nicht besser als die Typ-Regel. **Offen, nicht widerlegt:** U4 (Modell zu schwach
  oder Urteil rauscht), U7 (Zeitraum/Regime).
- **A1 Ereignis-Leser** ist der eine gebaute Weg **Text → Struktur**: Prompt 3, 25.561 Ereignisse; gemini-3.5-flash liest so gut wie gpt-oss (Typ 85
  gegen 77 %).
- **Schema 28.10.** (Weg „a“, ohne E-Nummer): Leitsatz *„Das LLM erzeugt Information, die Messung bestimmt ihren Wert.“* Aufgaben A1–A6, Bauprinzipien
  P1–P9; P3 wörtlich: *„Das LLM nennt keine eigene Wahrscheinlichkeit. Zahlen kommen nur aus der Messung.“* P8: *keine Rolle ändert ein Signal, solange
  ihre Prüfung nicht trägt.*
- **GDELT** (freie Nachrichten-Ereignisdatenbank) ist geprobt (`GDELT_Probe`, E-177); das GDELT-Urteil steht noch aus (G8b).

### 1.4 Literatur (Recherche 17.12., §9) — die Linie

> **Ein LLM lohnt sich dort, wo es neue Information aus Text in eine messbare Form bringt oder dem Menschen Gemessenes erklärt. Es lohnt sich nicht
> dort, wo es dieselben Zahlen noch einmal beurteilt oder selbst handelt.**

Stark belegt: Notenbanktexte einordnen, Ereignisse aus Nachrichten erkennen (Abwärtsrisiko). Mittel: Text → Merkmal für ein Messmodell,
Aufbereitung (Risiko Übervertrauen/erfundene Zahlen), Ensemble-Wahrscheinlichkeiten für **Ereignisfragen**. Schwach: Regimewechsel aus Text,
Kausalketten/Stressszenarien, Volatilität mit Basismodell. **Dagegen:** Rendite/Richtung mit Zeitreihen-Basismodellen, LLM-Gutachten über dieselben
Zahlen (deckt sich mit G7), autonome Handelsagenten, in Worten genannte Sicherheit als Wahrscheinlichkeit, Rückspiel mit Modell im Trainingszeitraum.
Außer LLM: klassische Lernverfahren (CatBoost/LightGBM) schlagen Zeitreihen-Basismodelle (Recherche §5).

### 1.5 Auffälligkeiten im Bestand

1. **Ein Schalter ist fail-open — mit Absicht:** `spot_kette_angehalten` liefert bei Lesefehler False (`agent/regel0_groesse.py` 156–162), bewusst
   so gebaut (Docstring `regel0_groesse.py` 157 f.: *„ein stiller Halt der Produktion wäre der schlimmere Fehler“*; R-4 für diesen Schalter), von der Suite geprüft (`pruefe_pakete.py` ~33229). Mit
   `betriebsart: scharf` liefe die Rollen-Kette BC bei zurückgesetzter Code-Konstante und unlesbarer `regel0_betrieb.yaml` **scharf mit Mails**.
   Heute schützt die Konstante.
2. **Der Prüfblock lässt sich mit einem einzigen YAML-Wert wieder einschalten** (stündlich neu gelesen, Client bleibt verdrahtet).
3. **Mehrere gebaute Rollen lösten selbst eine Handlung aus** (BC, alte Ketten, Mails aus Marktscan/Thesen) — würden nach einer Reaktivierung wieder
   Signale oder Mails geben.
4. **`pruefe_produktion_nb.py` macht echte LLM-Aufrufe** (je einen an Gemini und OpenRouter) mit dem NB-Schlüssel und schreibt den Aufrufzähler über
   `db.get_connection()` in die **Produktions-DB**. Die Methodik schreibt es **nach jedem Deployment** vor (`Test_und_Verifikationsmethodik.md`
   ~3497–3500). Wer sich daran hält, bricht K-LLM-AUS-1 (0 Aufrufe) und „Produktion nie beschreiben“.
5. **Die Diagnose misst überwiegend die tote Kette;** den Nachweis „0 Aufrufe“ tragen nur `llm_aufrufe_heute` und `llm_kontingent`. Der Zähler des
   Prüfblocks fehlt im Export.
6. **Konfigurationsreste:** `agent.ai_provider: groq`, `regime.bestimmung: hybrid` („KI-Override“, nie gebaut), `multi_asset_batch.aktiv: true`,
   Mistral als „dritte Stufe“ (seit 07.08. kostenpflichtig, 402).
7. **Gemini-Bedingungen (E-201, zur Klärung vorgemerkt):** die Zusatzbedingungen 12/2025 nennen *„not for consumer use“* und im EWR *„only Paid
   Services when making API Clients available to users“* — betrifft **alle** kostenlosen Gemini-Rollen. E-202 schätzt die Folge als Sperre des
   Schlüssels ein, nicht als Rechtsfolge.
8. **Kontingente sind kleiner als 28.10. angenommen:** gemini-3.5-flash 20/Tag, flash-lite ≥ 480 belegt, Groq 200.000 Token/Tag; P7 ist teils überholt.

---

## §2 Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. **Die Linie:** eine intelligente Komponente wird eingesetzt als **Messinstrument** (Text → Struktur, danach gemessen) und als **Erklärer** (dir
   Gemessenes aufbereiten). **Nicht** als Urteil über dieselben Zahlen wie die Regel und **nicht** als autonomer Händler (G7 + Literatur + E-187,
   übereinstimmend). Ob zusätzlich ein Ensemble Wahrscheinlichkeiten für Ereignisfragen schätzen darf, ist **deine** Frage IK-2; ob ein LLM Ursachen-Hypothesen zu gemessenen Brüchen aufstellt (über „Erklärer“ hinaus), ist **deine** Frage IK-5.
2. **Die Bewertung kommt aus der Messung** (Befund-Karte, Rückblick mit Fallzahl, E-187 Stufen A/B, E-286). Was das LLM beiträgt, trägt die Kennung
   **„Einordnung (ungeprüft)“**, bis seine Prüfung trägt (P5, OB6). Jeder Bereich ist **funktionsfähig ohne LLM**; fällt eine Komponente aus, ist das
   sichtbar gekennzeichnet (V14) — auch dort, wo später eine gemessene Komponente trägt.
3. **Auslösen nie, solange keine Prüfung trägt** (P8, Gesamtplan §4.0 Ausweichregel). „Einordnen oder auslösen“ stellt sich erst nach einer tragenden
   Messung in P3 (E-289 C).
4. **Bis P3 ist jeder LLM-Beitrag Stufe C (Aufbereitung, Gegenargument) oder Text → Struktur** (E-187, E-289 C). Das gilt auch für den **Ersatz des
   Prüfblocks** (E-202): bis P3 kommt kein Prüfblock im alten Sinn („stützt/spricht dagegen“) zurück (N5: trennt nicht). Ob der Ersatz **später selbst
   bewertet** — dein Wunsch aus E-202, das LLM solle *„aus den Videos lernen und seine Analysen und Bewertungen durchführen“* — ist die vorgemerkte
   Grundsatzfrage aus E-289 C, in P3 unter Messvorbehalt. YouTube bleibt bis zur Klärung der Rechtslage gesperrt (E-201).
5. **Jede Rolle nach den Bauprinzipien 28.10.:** eine Frage je Rolle, die Wette ist bekannt; JSON mit Quelle je Aussage; Protokoll mit Zeitstempel;
   **Kontingent je Modell belegt**; **nur kostenfreie Modelle**; Rückspiel nur mit Modell, dessen Wissen **vor** dem Prüfzeitraum endet, mit
   Positivkontrolle; Prüfungen sonst **nach dem Wissensstichtag des geprüften Modells** mit Nullwelt, Selbsttest und Stabilitätsprobe. Weil der
   Entwickler (Claude) die Zeit bis etwa Mitte 2026 kennt (E-200 A: kalenderbezogene Ideen sind nicht verblindbar), werden Prompts und Kodierung **vor**
   der Messung committet, und Fälle aus der Prüfzeit zählen nur als Bestätigung (E-265 Nr. 3). **Stimmen:** wo ein Anteil gebraucht wird,
   mehrere Ziehungen (das Rauschen ist gemessen, P9 erfüllt); wo ein Text gebraucht wird, eine Stimme mit Temperatur 0.
6. **Vor jedem Betriebseinsatz eines Anbieters werden seine Bedingungen geprüft** (wie robots.txt vor einem Abruf). Was bei **unklarer** Lage für Gemini
   folgt, ist entschieden: Gemini bleibt, bis etwas Besseres gemessen ist (E-313).
7. **Alte, handlungs- oder mailauslösende LLM-Wege** (Rollen-Kette BC, alte Spot-/Hebel-/Multi-Asset-Kette, Marktscan-Begründung, Thesen) kommen
   **ohne tragenden Befund nicht zurück**; entfernt werden sie in P3 erst **nach Rücksprache** (Umbau-Regel).
8. **Zwei Schutzänderungen ins nächste NB-Bündel** (Betriebsänderung, gebündelt, Rücksprache beim Bündel):
   - `spot_kette_angehalten` **fail-closed**: der Grund für fail-open (kein stiller Halt der laufenden Produktion) ist seit E-164 weggefallen — es gibt
     keine laufende Kette mehr, die still halten könnte; der verbleibende Fehlerfall wäre ein scharfer Lauf mit Mails. Die Suite-Prüfung wird
     mitgezogen.
   - `pruefe_produktion_nb.py` **sperren** (nicht umbiegen): auch mit `--ohne-aufrufe` öffnet es über `db.get_connection()` die Produktions-DB als
     **Schreibverbindung** („Produktion nie beschreiben“), und seine Teile prüfen den stillgelegten Allocator und Zähler der toten Kette; mit Aufrufen
     bricht es K-LLM-AUS-1. Was es noch Nützliches zeigt (Code-Stand, Zähler), liefert der NB-Export schon. Die Routine-Vorgabe in der Methodik wird
     zurückgenommen. Dazu der Prüfblock-Zähler in den Export.
9. **Erklärer haben einen eigenen Maßstab:** keine Trefferquote, sondern **Treue** — Zahlen, Kennungen und Zitate **100 %** gegen die Quelle (maschinell,
   P3-L4); für sinngemäße Aussagen setzt die Messung in P3 das Soll — und dein Urteil zum Nutzen. Eine Treue unter dem Soll sperrt die Rolle.
10. **Grenzen, die feststehen:** am NB kein lokales **großes** LLM (8 GB; belegt für gpt-oss-20b, 28.10.) — kleine Klassifikatoren (z. B. FinBERT) sind
    nicht geprüft; für Altcoins gibt es kaum Nachrichten (L-C), Text → Struktur hilft dort strukturell wenig, eher bei Makro, Kern und
    Börsen-Ereignissen; Claude selbst kennt Kurse bis etwa Mitte 2026 — kein Zeitraum davor ist für Claude ein Blindtest.
11. **Zweiseitig messen:** Wo ein Ereignis- oder Tonmaß gemessen wird, werden **beide Ränder** gemessen (Risiko **und** Chance, E-288; Vorab-Messplan
    zweiseitig); die Erwartung der Literatur („eher unten“) steht als Vorgabe dabei, nicht als Einschränkung.

---

**Nachtrag E-315 (19.12.):** Für den **Test** sind geöffnet: §2 Nr. 1 und Nr. 4, §3.1 Zeile 6 („Abwägung“) und Zeile 9 (eigene Richtung), §4.2.1 Nr. 1. Geöffnet heißt: erheben, archivieren, prüfen. Auslösen bleibt ausgeschlossen (§2 Nr. 3). Einzelheiten §4.4.3 bis §4.4.8.

**Nachtrag E-313 (19.12.), gilt für §2, §3 und §8:** Wo „C“ oder „ohne Messung zulässig“ steht, heißt das: keine Trefferquote nötig, aber **vor dem Betrieb
Nutzenprüfung gegen die Fassung ohne LLM** und Treue. Kein LLM läuft auf Notebook oder PC; alle Rollen fragen einen Dienst vom Notebook aus.

## §3 Bereich × Einsatzart

### 3.1 LLM (taxativ über die 14 Bereiche und 11 Einsatzarten aus E-290)

Legende: **M** = in den Messplan P3 (Prüfweg genannt) · **C** = ohne Messung zulässig als „Einordnung (ungeprüft)“, Treue-Pflicht · **–** = nicht
(mit Grund) · **K** = Kandidatenquelle für K, gemessen über die Messnorm.

**Die Matrix ist fachlich vorgegeben** (aus §2, Literatur und Vorbefunden; widersprechbar). Deine Wahl betrifft nur die mit IK-1 bis IK-5 markierten
Zellen. **Restregel:** jede **nicht genannte** Zelle Bereich × Einsatzart ist **„–“**, weil sie entweder ein Urteil über dieselben Zahlen wäre (G7, Literatur
dagegen), eine eigene Zukunftsaussage des LLM (E-187) oder auslösen ohne tragende Prüfung (P8).

| # | Bereich | Einsatzart | Stufe | Prüfweg / Grund |
|---|---|---|---|---|
| 1 | Dashboard/Aufbereitung | aufbereiten, erklären, Änderungen zeigen | **C** | Treue (L4), Stabilität (L5) |
| 2 | Makro regional/global | Notenbank-Ton aus Texten | **M** | P3-L1 |
| | | einordnen der Lage in Worten | **C** | Bewertung bleibt E-277–E-281 |
| | | Ensemble-Wahrscheinlichkeit für Termin-Ausgänge | **M** oder **–** | hängt an IK-2 (P3-L3) |
| 3 | Lage-Ereignisse und Auswirkung (E-288) | Ereignisse aus Nachrichten erkennen (Art, Region, Schwere) | **M** | P3-L2, beide Ränder; zuerst L-C2 reproduzieren (R-R11) |
| | | Auswirkung je Strategie × Horizont erklären | **C** | die Auswirkung selbst ist Rückblick mit Fallzahl (E-286) |
| 4 | Kumulation (E-289 K-1/K-2) | mehrere kleine Ereignisse zusammenfassen | **C** | Neubewertung nur Ausgabeanlass |
| | | erkennen, ob eine Kumulation *„fachlich als wichtige Auswirkung einzustufen“* ist | **M als Teil von L2** | Zielzelle **K-1** (Breite = L13, ein Lagefall mit Regelweg); für K-2 nur C, weil K-2 nach E-289 bloß Ausgabeanlass ist |
| 5 | Abhängigkeiten/Wirkungsketten | Kausalkette erzählen | **C** | Erklärhilfe, nicht wiederholbar (Literatur schwach) |
| | | Regimewechsel-Kandidaten aus Text vorschlagen | **K** | LLM schlägt vor, Statistik prüft |
| | | **Zusammenhangs-Analyst:** bricht ein gewohnter Zusammenhang (Bruch-Wächter, §8.3), 2–4 Ursachen-Hypothesen mit Quellen, dafür und dagegen | **C** oder **–**, hängt an **IK-5** | §8 |
| 6 | Potential je Asset im Querschnitt | Urteil über das Asset (Rang, Zukunft) | **–** | G7 + Literatur dagegen. *(Regel 3 verbietet den Querschnitt nicht — F-227; der Grund ist allein die Messung.)* |
| | | Lagebild je Asset: Fakten **dafür und dagegen**, ohne Prognose (A5/I3) | **C** | **bewusst verkürzt** gegenüber A5 vom 28.10. („Einschätzung“): eine Abwägung mit Urteil wäre N5 noch einmal; Format „dafür und dagegen“ gegen Übervertrauen |
| | | Text → Merkmal je Asset als Beitrag | **K** | nur über Messnorm; Altcoin-Textmangel (L-C) |
| 7 | Signale je Strategie | auslösen | **–** | §2 Nr. 3 (P8) |
| | | LLM-Gutachten über dieselben Zahlen wie die Regel | **–** | G7-st3, N5, Literatur dagegen |
| | | Rendite/Richtung mit Zeitreihen-Basismodell | **–** | Literatur dagegen (auch vorab registriert) |
| | | Gegenargument mit Fakten (A4), als **dafür und dagegen** | **C** | E-187 C schließt „Gegenargument“ ein (löst E-176 ab); nach N5 beidseitig |
| 8 | Risiko | Risiko-Wächter: Ereignisse der letzten 72 h gegen offene Positionen (A2) | **M als Teil von L2** | Erkennungsquote, dann Ereignisstudie auf denselben Ereignissen |
| | | Stressszenarien erzählen | **C** | Erklärhilfe, keine Bewertung (Literatur schwach) |
| | | Volatilität mit Zeitreihen-Basismodell | **M** (niedrig) | P3-L6 Negativkontrolle, nur wenn billig |
| 9 | Wahrscheinlichkeiten | Ensemble-Anteil für Ereignisfragen | **M** oder **–** | IK-2 (P3-L3, Brier gegen Basisrate) |
| | | eigene Wahrscheinlichkeit für Kurs, Richtung, Asset; in Worten genannte Sicherheit | **–** | P3 28.10., E-187, Literatur dagegen |
| 10 | Gewichtung/Allokation (V36, E-240) | LLM-Gewicht | **–** | Gewicht nur aus Messung (§4.0); beim Hebel kein Asset-Rang |
| 11 | Kandidaten und Forschung | Ideen und Kandidaten erzeugen (W-XVIII) | **K** | Machbarkeitszeile E-265; Blindtest-Grenze §2 Nr. 10 |
| 12 | Rückschau/Bewährung | Befund-Gedächtnis: passende Befunde zur Lage nennen (A3) | **C** | Treue 100 %; die deterministische Befund-Karte (Stufe A) geht vor |
| 13 | Plausibilität der Daten | LLM-Prüfung von Zahlenreihen | **–** | deterministische Prüfungen sind genauer und billiger; für Ereignisse aus Text übernehmen L5 und die Prüfstichprobe die Plausibilität |
| 14 | Mail | aufbereiten, Zusatztext | **C** | Kennung „ungeprüft“, Treue; Mail vollständig ohne LLM; Wächter (E-300) bleibt deterministisch |
| (+) | Dialog: Antwort auf deine Frage | erklären mit Quellen | **C** oder **–** | **keine V-Nummer** — zurückgezogen (E-314), keine Fragefunktion |

**Einsatzarten aus E-290, abgedeckt:** aufbereiten (1, 4, 14) · Text → Struktur (2, 3, 4, 8) · Befund-Gedächtnis (12) · einordnen (2, 3, 6) ·
begründen/erklären (1, 3, 5, 8, 14) · Dialog (+) · Ideen/Kandidaten (5, 6, 11) · Gegenstimme (7) · Wahrscheinlichkeit (2, 9) · Prognose mit
Zeitreihenmodellen (7 –, 8 M niedrig) · auslösen (7 –).

### 3.2 Komponenten außer LLM („LLM u. a.“)

| Komponente | wofür | Einordnung |
|---|---|---|
| Lernverfahren als **Kombinierer** (z. B. Gradient Boosting) | mehrere Beiträge zu einer Einschätzung zusammenführen | **K/H**: Prüfweg über die Messnorm (Selbsttest, Nullwelt, Epochen); passt zu „die Kombination ist die Anwendung“ (E-264) und „einordnen statt Regel abbilden“ (E-289 C) — die **Bauart** entscheidet H, die **Messung** K |
| Regime-/Zustandsmodelle (z. B. Hidden Markov) | Lageübergänge statt fester Schwellen | **K**: gegen die Definitionen aus M (E-278–E-281) zu messen; R-R11 gilt |
| Bayes-Aktualisierung | Befund schrittweise mit neuen Fällen fortschreiben | **H**: Rechenweg der Befund-Karte (Stufe A/B), keine eigene Messfrage |
| kleine Text-Klassifikatoren (z. B. FinBERT) | Text → Struktur ohne großes LLM, ggf. am NB | **K**, als Vergleichsarm zu L1/L2 |

---

## §4 Deine Entscheidungen (einzeln; Reihenfolge der Vorlage: IK-1 ✔ → IK-5 ✔ → *Indikator-Architektur (E-305)* → IK-2 ✔ (E-309/E-310) → IK-3 ✔ (E-313) → IK-4 ✔ U-b (E-315))

### 4.1 Entscheidung 1 — IK-1: Welche LLM-Messungen kommen in den Messplan P3? ✔ **M-a (E-303, 18.12.)**

**Fachlich gesetzt (kein Teil der Wahl):** **L4 Treue** und **L5 Stabilität** sind Pflicht für jede Stufe-C-Rolle — sie laufen mit, nicht als eigener
Platz. **L6** (Zeitreihen-Basismodell) nur, wenn billig; die Literatur erwartet „nein“. **Zu L2 gehören** der Risiko-Wächter (A2) und die
Kumulations-Erkennung (Zielzelle K-1) — sie nutzen dieselben Ereignisse. Die **Reihenfolge** reiht K nach Ziel-Lücken (E-264).

**Vorzählung (Blöcke und Daten — nur der Datenteil der Machbarkeitszeile nach E-265; die übrigen Punkte samt relevanter Größe folgen beim
P3-Start; Zahlen geschätzt):** Prüffenster = nach dem Wissensstichtag des geprüften Modells (für gemini flash-lite ~Okt./Nov. 2025; mit einem anderen
Modell nach IK-3 verschiebt es sich) und vor der Siegelzeit (01.12.2026, E-200) → **etwa Dez. 2025 bis Nov. 2026, rund 12 Monate**.

| Messung | Was gezählt wird | geschätzt | Machbarkeit |
|---|---|---|---|
| **L1 Notenbank-Ton** | (a) Klassifikation gegen handgeprüfte Menge · (b) Vorlauf vor Wendepunkten | (a) Dutzende Texte je Monat · (b) **wenige Wendepunkte** je Notenbank | (a) messbar · (b) **nicht auflösbar** (< 20) — bliebe Hinweis |
| **L2 Ereignisindex** | Tage mit Rand-Bewegung (beide Ränder) gegen Index, Tagesblöcke ≥ 15 T | ~24 Blöcke; Schock-Ereignisse nach E-279 nur eine Handvoll | Tagesrand: **knapp an der Grenze 20**; Schock-Ereignisse allein: nicht auflösbar. Nachrichtenquelle: GDELT (Urteil offen) |
| **L3 Ereignisfragen** | Termin-Ausgänge der großen Notenbanken (je ~8/Jahr) + weitere Makro-Termine | ~50–60 Fragen | **am ehesten messbar** (Brier je Frage); Fragen am selben Termin hängen zusammen → Blockung je Termin; Maßstab eher die **Markterwartung** (z. B. Zinsterminkurse) als die Basisrate — hängt an IK-2 |

| Option | was in den Messplan | Auswirkung |
|---|---|---|
| **M-a alle drei** *(Empfehlung)* ✔ **gewählt** | L1, L2, L3 (L3 nur, wenn IK-2 = ja) | jede bekommt ihren Platz; K reiht sie, die Machbarkeitszeile stoppt beim Start, was nicht auflösbar ist (E-265: die Idee fällt nicht, sie wird „ungemessen — nicht auflösbar bis …“). Der einzige belegte Weg zu **neuer Information** bleibt offen |
| M-b nur die gut messbaren | L1(a) Klassifikation + L3 | sicherer, weniger Aufwand; aber L2 — das stärkste Feld der Literatur und genau die Ereignisroute (F) samt Schutz laufender Hebel — fiele vorab weg |
| M-c keine LLM-Messung in P3 | nur Stufe C | spart Kontingent und Bauzeit; IK bliebe reine Aufbereitung; neue Information aus Text bliebe ungeprüft |

**Empfehlung M-a:** Das Ziel ist neue Information, der Engpass ist die Information (Bilanz 21.10.). Ob eine Messung auflösbar ist, entscheidet die
Machbarkeitszeile beim Start — nicht eine Vorab-Streichung.

### 4.2 Entscheidung 2 — IK-2: Darf ein Ensemble Wahrscheinlichkeiten für Ereignisfragen schätzen? *(nach IK-1)* — ✔ Stichprobe in P3 (E-309/E-310)

E-290 nennt das eine **Spannung**: P3 vom 28.10. sagt wörtlich *„Das LLM nennt keine eigene Wahrscheinlichkeit. Zahlen kommen nur aus der Messung“*,
E-187 schließt ein Urteil über die Zukunft aus. Die Literatur belegt Ensemble-Anteile **nur** für Ereignisfragen (Termin-, Politik-, Makro-Ausgang),
nicht für Kurse. Meine **Lesart**: ein nachkalibrierter Anteil über Ziehungen, **erst gezeigt, wenn seine Messung nach dem Stichtag trägt**, ist keine
Öffnung von E-187, weil die Zahl aus der Messung kommt. Ob du diese Lesart übernimmst, ist deine Entscheidung (wird nach IK-1 vorgelegt).

#### 4.2.1 Ausarbeitung IK-2 (18.12., nach IA E-305–E-308; Fassung 2 nach Gegenprüfung: 4 Muss, 4 Hinweise behoben)

**Neu seit der ersten Fassung:** (1) Die Wahrscheinlichkeit je Horizont, die du verlangst (E-304), hat jetzt eine Ordnung — **Stufen der Aussagekraft
A–D** (E-306). (2) Markt-implizite Wahrscheinlichkeiten für Ereignisse wurden an der Quelle geprüft (18.12., Bedingungen gelesen):

| Quelle | liefert | Bedingungen | Urteil |
|---|---|---|---|
| **BoE OIS-Kurve** (`oisddata.zip`) | eingepreister BoE-Zinspfad; je Sitzung selbst rechnen | Open Government Licence | ✔ |
| EZB-Zinskurve (Forwards) | grober Pfad, mit Laufzeitprämie, keine Sitzungsauflösung | frei mit Quelle | ◐ grob |
| T-Bills / SOFR (NY Fed, Treasury) | Fed-Pfad selbst abgeleitet | gemeinfrei | ◐ grob |
| Atlanta Fed Market Probability Tracker | Verteilung des 3-Monats-SOFR **je Quartal** (nicht je Sitzung); Daten von der CME | Kopie nur ohne Gewinn + Quelle, **keine abgeleiteten Werke**; *„The Bank cannot grant permission to use copyrighted material“* → ob die KI-Klausel der CME durchschlägt, offen | ◐ nur Anzeige wie geliefert |
| Polymarket | Politik, Makro, Fed-Sitzungen, aufgelöste Märkte | §4.2 verbietet *„data mining tools, robots, crawlers“* und Mitschreiben ohne schriftliche Zustimmung | ✗ automatisch (nur ansehen) |
| CME FedWatch · Kalshi · Good Judgment · Metaculus | — | kostenpflichtig bzw. Speichern/KI-Bewertung verboten (CME 06/2026: ML/KI *„strictly prohibited“*) | ✗ |
| Deribit-Optionen (Krypto) | „BTC über X am Verfall“ selbst rechnen | Bedingungen nicht gelesen (403) | offen |

**Folge:** Eine saubere, frei speicherbare **Fed-Wahrscheinlichkeit je Sitzung gibt es nicht**; BoE ✔, EZB/Fed nur grob. Ein Marktmaßstab für die
LLM-Prüfung steht damit nur für einen Teil der Fragen zur Verfügung — meist bleibt die **Basisrate** der Maßstab. Marktpreise sind
**marktimpliziert** (risikoneutral, mit Prämien), keine „ehrliche“ Wahrscheinlichkeit.

**Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar):**
1. **Wahrscheinlichkeiten für Kurse und Horizonte** (E-304) kommen **nie** aus dem LLM, sondern aus Messung (Stufe A) bzw. Rückblick mit Fallzahl
   (Stufe B) — Literatur §4 („nicht belegt“ für Kursrichtung) und G7 übereinstimmend. IK-2 betrifft nur **Ereignisfragen** (Termin-, Politik-,
   Makro-Ausgang).
2. **Prüfung P3-L3, falls ja:** Brier je Frage gegen die Basisrate und — wo frei vorhanden — gegen den Marktpreis; zusätzlich das **Mittel aus Markt
   und Ensemble** (Schoenegger: gemittelt besser als jedes allein); Blockung je Termin; nur Fragen, die **nach dem Wissensstichtag** des Modells
   aufgelöst werden; jede Schätzung mit Zeitstempel festgeschrieben; jeder Modellwechsel (IK-3) setzt das Prüffenster neu. **Vor jeder Quelle die
   KI-Klausel prüfen** (IA §6.6 Nr. 4).
3. **Ohne Nachrichtenabruf** liegen LLM-Schätzungen nahe am Zufall (Halawi) → ein Ja setzt einen freien Nachrichtenzugang voraus (GDELT-Urteil offen).

**Deine Entscheidung IK-2 — darf ein LLM-Ensemble Wahrscheinlichkeiten für Ereignisfragen schätzen?**

| Option | Auswirkung |
|---|---|
| **W-a Ja, erst nach Messung sichtbar** *(Empfehlung)* | Ensemble schätzt Ereignisfragen, Schätzungen gehen ins Archiv und in P3-L3; **angezeigt erst, wenn die Messung trägt** (Stufe A). Wahrt E-187 in der Lesart aus §4.2 (die Zahl, die du siehst, kommt aus der Messung) — streng gelesen ist auch eine archivierte Schätzung ein Urteil über die Zukunft. Kosten: Bau (Fragenkatalog, Archiv, Auswertung), Kontingent (mehrere Ziehungen × mehrere kostenfreie Modelle), hängt an IK-3 und am Nachrichtenzugang. Dauer bis zur ersten sichtbaren Zahl: **mindestens 2 Jahre, Vorzählung offen** |
| W-b Ja, sofort als „ungeprüft“ | wie W-a, aber die Zahl erscheint gleich mit Kennung „Lesart, ungeprüft“ (Stufe D). **Stützt sich auf E-306** (Aussagekraft statt Beweis bei der Einordnung). Risiko: eine Prozentzahl wirkt wie ein Befund (Literatur: genannte Wahrscheinlichkeiten sind überzuversichtlich); **öffnet E-187** in der strengen Lesart. Gleiche Kosten wie W-a |
| W-c Nein | keine LLM-Wahrscheinlichkeiten; P3-L3 entfällt (E-303: L3 nur bei Ja); P3-L7 wird mit Trefferquote statt Brier gemessen (E-304). Spart Bau und Kontingent; Ereignis-Wahrscheinlichkeiten nur aus Basisrate/Rückblick |

#### 4.2.2 Nutzer 18.12.: W-a verworfen → Stichprobenmessung, sonst W-b (E-309) — Machbarkeit

Nutzer: *„nein W a ist keine option wenn wir so lange keinen nutzen haben. Wenn dann sollten wir eine Stichprobenmessung machen wenn dies technisch
und zeitlich möglich ist. Sonst wäre eher W b eine Option.“*

**Machbarkeit (fachlich, aus Bestand und Messungen; Fassung 2 nach Gegenprüfung: 5 Muss, 5 Hinweise eingearbeitet):**

| Punkt | Befund |
|---|---|
| **Rückblick statt Warten** | Gemessen wird **rückblickend** auf Ereignisse, die **nach dem Wissensstand** der Modelle und **vor der Siegelzeit** (01.12.2026, E-200) aufgelöst wurden — die Modelle kennen den Ausgang nicht. Kein Warten auf neue Termine |
| **Modelle** (Horizonte gemessen 19.10., `p66_horizont.py`, nur an BTC-Kursen) | **gpt-oss-120b (Groq)** Wissen bis ~Mitte 2024 (**Anbieterangabe** 30.06.2024; unsere Messung gab nur 1 von 11 Antworten → nicht belegt) · **qwen3.8-27b (Groq)** bis ~Aug. 2025 (Puffer dünn: 15.08.2025 noch zu nah) · gemini-flash-lite bis ~Okt./Nov. 2025 (Bedingungen offen, IK-3). **Cerebras ist seit 17.08.2026 nicht mehr frei** (Anbindung gelöscht). Mistral: kein Gratiszugang mehr (18.12.). **Berichtigt 18.12.:** Groq trägt dieselbe Verbraucher-Klausel wie Gemini → die **Modelle stehen unter Vorbehalt von IK-3** (§4.3); Prüffenster, Blöcke und Dauer danach neu zählen. **Vor dem Bau:** Positivkontrolle der Horizonte auf **Zins- und Makrofragen**, Verfügbarkeit qwen bei Groq |
| **Prüffenster** | **Okt. 2025 – Nov. 2026, rund 14 Monate** (Start nach qwen-Horizont mit Puffer) |
| **Blöcke** (Messnorm: Kalenderblock max(15 T, 3×H), `messnorm.py`) | 14 Monate → **höchstens ~28 Blöcke**. Die ~35 Zinstermine Fed/EZB/BoE/BoJ liegen oft in derselben Woche → **allein nur ~11–18 Blöcke = kein Befund**. **≥ 20 Blöcke nur mit den monatlichen Makrofragen**, deren Veröffentlichungen über den Monat verteilt liegen (US/EZ/GB/JP Inflation und Arbeitslosigkeit) → fast jeder 15-T-Block belegt (20 von höchstens 28 — wenig Puffer). ⚠ Gilt nur mit **Stichtag = Vortag** des Ausgangs (H = 1 T → Block 15 T); bei H = 7 T nur ~20, bei H = 14 T ~10 Blöcke → H wird vorab festgeschrieben. **Maßstab nach E-306:** Stufe A (Messnorm) nur mit Makrofragen; die Termine allein ergeben **Stufe B** (k von n samt Grundquote) — für die Anzeige brauchbar, nicht „unbrauchbar“ |
| **Fragen ohne Auswahl** | **alle** Zinstermine der vier Notenbanken + Makrofragen fester Form je Region („Inflation J/J über Vormonat?“, „Arbeitslosenquote steigt?“) → ~120–150 Fragen. Fragenkatalog, Prompt, Lagebild, Stichtag (Vortag) und die Folge bei „kein Befund“ werden **vor** dem Lauf festgeschrieben (E-63: die Menge trägt nur **einen** Test) |
| **Lagebild am Stichtag und Ausgang** (FRED/ALFRED fallen mit E-307 weg) | Inflation J/J **unbereinigt** (praktisch nicht revidiert → Echtzeitproblem klein): OECD ✔, Eurostat ✔, ONS ✔ (OGL), Japan e-Stat (Bedingungen offen); Arbeitslosenquote wird leicht revidiert → Grenzfälle ±0,1 kennzeichnen; „bekannt am“ aus den **Veröffentlichungskalendern** der Ämter (E-281), da OECD-Reihen keine Stände je Termin haben; US-Echtzeitstände nur Philadelphia-Fed RTDSM ◐. Zinsentscheide aus den Pressemitteilungen der Notenbanken (robots/Bedingungen je Seite prüfen). **Termine EZB/BoE/BoJ fehlen im Bestand** (nur FOMC in `agent/cycles.py`) → anzulegen. Grober Marktpfad: T-Bills, BoE-OIS ✔ |
| **Nachrichten** | Geprüft wird **nur „LLM + Lagebild am Stichtag“** — ohne Nachrichtenabruf (GDELT braucht ein eigenes Ja, E-177). Das Urteil gilt nur für diesen Aufbau, und der Betrieb bekommt genau diese Eingabe. LLM **mit** Nachrichten bliebe ungeprüft |
| **Maßstab** | Brier gegen **Grundquote** und „wie zuletzt“ (naiv); Nullwelt durch Vertauschen der Ausgänge **je Block**, Selbsttest vor dem ersten Blick; Mittel Markt+Ensemble nur Auskunft (Markt nur BoE) |
| **Kontingent / Dauer** (geschätzt) | Groq gpt-oss ~200.000 Token/Tag; ~150 Fragen × 3 Ziehungen × ~1.500 Token ≈ 0,7 Mio. → **~4 Tage** für gpt-oss (mit 5 Ziehungen/längerem Prompt bis ~10 Tage); qwen-Topf vorher belegen. **Bau rund 1 Woche** (Termine EZB/BoE/BoJ, Lagebild-Quellen, Fragenkatalog, Brier-Auswertung; nutzbar aus dem Bestand nur der Rahmen von `kalibrier_llm.py` und `p66_horizont.py`) → **zusammen 2–3 Wochen** |
| **Ehrlich vorab** | Zinsentscheide sind meist vorhersehbar, die Makrorichtung nahe Münzwurf → kleine Unterschiede; „trägt nicht“ oder „kein Befund“ sind realistische Ausgänge |
| **E-200 Grenze A** | Termine lassen sich nicht verblinden, und mein eigenes Wissen reicht bis Mitte 2026 → der Fragenkatalog entsteht **regelgebunden ohne Auswahl**, die Auswertung automatisch; die Stichprobe braucht nach E-200 **dein eigenes Ja** (diese Vorlage) |

**Ergebnis: technisch machbar, zeitlich 2–3 Wochen** — aber **nur mit den Makrofragen** entscheidbar (Termine allein: kein Befund). Damit gilt nach
deiner Vorgabe die Stichprobe, nicht W-b.

**Fachlich vorgegeben (widersprechbar):**
1. **„Trägt“** (Ensemble schlägt Grundquote/naiv im Band) → LLM-Zahlen mit Stufe A bzw. B (k von n samt Grundquote), laufend weiter festgeschrieben
   und nachgemessen.
2. **„Trägt nicht“** → keine LLM-Zahl **aus diesem Aufbau**, angezeigt wird die Grundquote (eine gemessen schlechtere Zahl wäre irreführend).
3. Was bei **„kein Befund“** gilt (W-b oder Grundquote), lege ich dir **vor dem Lauf** vor (Vorab-Festschreibung, E-63) — nicht jetzt.

**Entschieden (E-310, Nutzer 18.12.: *„Erste Messung in P3“*):** die Stichprobe läuft **in P3, nicht in P2** — E-216 und die P2-Frist
08.01.2027 bleiben unberührt; Lagebild-Quellen und Termine EZB/BoE/BoJ werden in P3 einmal gebaut. Die Stelle in P3 legt K fest (E-264; W-XI
bleibt nach E-216 erste Messung nach dem Grundsatz) — Vorschlag an K: vorrangig, neben W-XI als eines der zwei Vorhaben. Ergebnis frühestens
Ende Jänner, **realistisch Februar 2027** (P3 beginnt mit dem Grundsatzentscheid); bis dahin keine LLM-Zahl für Ereignisfragen. **Vor dem Bau** die
Vorprüfungen (Modellhorizonte auf Zins-/Makrofragen, qwen, Mistral), **vor dem Lauf** Katalog, Prompt, Lagebild, Stichtag und Folge bei „kein
Befund“ vorlegen und festschreiben; fällt das Fenster unter 20 Blöcke, neue Vorlage (E-265).

⚠️ **Nachtrag E-313 (19.12.):** Im Betrieb ist Gemini vorgesehen, also muss Gemini in die Stichprobe. Das Fenster schrumpft auf ~11–12 Monate, belegt geschätzt
**16–17 Blöcke, unter 20** → nach heutiger Schätzung Stufe A nicht erreichbar, höchstens Stufe B. Vor dem Bau neu zählen und neu vorlegen (E-265). Lokale
Modelle entfallen.

**Danach als eigene Frage (nicht Teil von IK-2):** ob die **markt-implizierten Wahrscheinlichkeiten** (BoE-OIS, grober Fed-/EZB-Pfad, Atlanta-Tracker
wie geliefert) als neue Leistung im Lage-Reiter und in der Termin-Mail angezeigt werden — Nachtrag zu N/O (M §7.1 führt den eingepreisten Zinspfad
bisher als Begleitfakt). → ausgearbeitet in §4.2.3.

#### 4.2.3 Marktanzeige: eingepreiste Zinserwartung je Notenbank (18.12., Nachtrag N/O; Fassung 3 nach zwei Gegenprüfungen: 6 + 2 Muss eingearbeitet)

**Bestand (vor jedem neuen Schema gesucht):** Der eingepreiste Zinspfad ist **schon** vorgesehen — M §7.1: *„Der eingepreiste Zinspfad (2-J-Rendite,
K4) bleibt Begleitfakt“*; F §11.1/§11.4 und M §9.3: Erwartung über **2-J-Rendite minus Zielsatz**, weil Fed-Funds-Futures nicht frei sind; O Kachel 6
„Termine“: je Termin Information + Bewertung (E-286), die Lage-Mail zeigt Termine nur als Vorschau (F §11.6 Nr. 3). **Neu** sind also nur
genauere Quellen und Rechenweg je Notenbank — Nr. 2 **ersetzt** den Ersatz „2-J-Rendite minus Zielsatz“ aus M §9.3/F §11.4 — und die **Form** der Anzeige. Ein eigenes Mail-Format („Termin-Mail“) gibt es nicht und braucht es nicht.

**Quellen je Notenbank** (Recht aus §4.2.1 und IA §6.4; Güte getrennt):

| Notenbank | Kurve (Erwartung) | Anker (Ist-Satz, keine Erwartung) | Recht | Güte |
|---|---|---|---|---|
| **BoE** | OIS-Kurve der BoE (`oisddata.zip`); geschätzt und **geglättet**, Stützstellen je Monat → je Sitzung durch Interpolation | SONIA | ✔ OGL; robots.txt (gelesen 18.12.) sperrt nur `/boeapps/database/ShowChart.asp`, `/boeapps/database/_iadb-FromShowColumns.asp`, `/boeapps/iadb`, `/boeapps/titan`, `/error`, `/forms`, `/mfsd`, `/search`, `/test-folder` — **nicht** die Zinskurven-Dateien; die Sperre in IA §6.2 betrifft die IADB | geglättet: je Sitzung nur **verschmiert** (Sprung auf Nachbarmonate verteilt) |
| **Fed** | Treasury Daily Bill Rates 4/6/8/13/17/26/52 W und Par-Kurve 1–6 M (gemeinfrei) — **keine** saubere freie Alternative: SOFR/EFFR sind Ist-Sätze, Umfragen (SPD/SMP) erscheinen erst nach der Sitzung, Term SOFR und FedWatch sind CME (✗) — geprüft | EFFR, SOFR (NY Fed ✔) | ✔ | grob (Bill-Angebot, Schuldenobergrenze, Monats-/Steuertermine); je Sitzung nur bis ~6 M (danach nur 52 W) |
| **EZB** | EZB-Zinskurve AAA (Svensson, ab 3 M) | €STR | ◐ (eigene Programmkennung) | grob; **nur Summe bis Datum**, nie je Sitzung (glatte Kurve ohne Sprünge; Knappheits-/Sicherheitsprämie: AAA lag 2022/23 deutlich unter €STR) |
| **BoJ** | JGB-Renditen des Finanzministeriums Japan (MoF), **1 J** als kurzer Stützpunkt — in IA §6.4 nachzutragen | unbesicherte Call Rate (BoJ ✔) | vor dem Bau prüfen; bis dahin keine Anzeige | grob |
| Atlanta-Tracker, CME, Polymarket, Kalshi | — | — | ✗ — **geändert gegenüber §4.2.1** (dort Atlanta ◐ „wie geliefert“): nicht „rechtlich unproblematisch“ (E-304), KI-Klausel der CME offen | — |

**Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar):**
1. Die Marktpreisung ist ein **Fakt über die Gegenwart** (was der Markt heute einpreist), keine Aussage des Systems und **keine Stufe** nach E-306:
   **nie Auslöser, nie Begründung** (Regel 4), **keine Wertungsfarbe** (E-294) → neutral grau, Kennung **„marktimpliziert, enthält Prämien“**.
   Sie ist **Information** im Sinne von E-286 und ersetzt nicht die **Bewertung** je Termin (Rückblick mit Fallzahl).
2. **Rechenweg:** Einpreisung je Sitzung = **Forward nach der Sitzung minus Forward davor, innerhalb derselben Kurve und Zinskonvention** — nicht
   eine Rendite minus Leitzins. Grund: eine 3-M-Rendite ist der **Durchschnitt** über die Laufzeit (eine Senkung Ende Jänner steckt in einer Bill bis
   Mitte März nur etwa zur Hälfte), und der Abstand Rendite–Leitzins enthält Basis und Konvention (Treasury 365 gegen EFFR 360: bei 4 % rund
   0,05 Pp ≈ 20 % eines Schritts). Bis zu einem Datum = **Summe der Sprünge je Sitzung** (= Forward nach der letzten Sitzung bis zum Datum minus Forward der laufenden Periode). **Je Sitzung** nur, wo die Kurve Sprünge abbilden kann: Fed bis ~6 M; BoE nur verschmiert; **EZB nie** (glatte Svensson-Kurve) → dort nur die Summe. Ist-Sätze nur als Anker. Die **2-J-Rendite** (Laufzeitprämie)
   bleibt Begleitfakt nach M §7.1, nicht Teil dieser Anzeige.
3. **Datenstand:** Einpreisung = Stand zum **Handelsschluss am Vortag** (passt zu Stichtag = Vortag, §4.2.2), angezeigt mit **Datenstand
   (Handelstag)**, nicht Abrufdatum; Wochenende/Feiertag: letzter Handelstag mit Datum (Anleihen handeln nicht rund um die Uhr). Alle vier
   entscheiden vor Tagesschluss (Fed 14:00 ET, BoE 12:00 UK, EZB 14:15 MEZ, BoJ Tokioter Mittag) → der Tageswert des Termintags enthält den
   Entscheid schon. Veröffentlichungsverzug je Quelle ausweisen (Treasury abends US-Zeit → im NB-Morgenlauf Stand Vortag; BoE-Dateien verzögert).
4. **Nach dem Termin:** gezeigt wird die **Änderung des kurzen Forwards am Termintag** (Termintag minus Vortag; übliches Maß, Kuttner 2001,
   Gürkaynak/Sack/Swanson 2005) — Prämien heben sich dabei weitgehend auf; Kennung „enthält auch andere Nachrichten des Tages“. **Für die Messung
   von M-a in K** ist das nur ein **Vorschlag**: Maß und historische Tiefe je Quelle (M-a stützt sich auf Fed seit 1994; die BoE-OIS-Reihe beginnt
   später) entscheidet K mit eigener Vorlage. Der Bau dient beidem, wenn K dieses Maß wählt.
5. **Ort:** Kachel 6 „Termine“ je anstehendem Termin und die Termin-Vorschau der Lage-Mail. Die Lage-Mail kommt nur an Tagen mit Ereignis
   (E-289 A-a, O §5) → die Einpreisung steht **praktisch nur in Kachel 6**. Für Werte je Sitzung braucht es die Terminkalender EZB/BoE/BoJ (fehlen
   im Bestand, Bau in P3, E-310).
6. Die Marktpreisung geht **nicht als Maßstab** in die IK-2-Stichprobe ein, außer BoE (§4.2.2: Mittel Markt+Ensemble nur Auskunft).

**Deine Entscheidung — in welcher Form wird die Einpreisung gezeigt?** (Beispiele mit fiktivem Datum)

| Option | Auswirkung |
|---|---|
| P-a nur Prozentpunkte | *„Fed einschließlich Sitzung 17.03.: −0,18 Pp (grob)“*. Einheitlich für alle, keine Scheingenauigkeit. Ob dahinter ein 0,50-Schritt oder zwei 0,25-Schritte stehen, ist nicht ablesbar — **gilt für P-c genauso** |
| P-c Prozentpunkte + Viertelpunkte *(damals empfohlen)* | *„Fed einschließlich Sitzung 17.03.: −0,18 Pp ≈ 0,7 Viertelpunkte (grob)“*. Reine **Lesehilfe** (P-a geteilt durch 0,25, keine zusätzliche Information); der **Viertelpunkt ist feste Maßeinheit** für alle vier und behauptet keinen „üblichen Schritt“ (die BoJ ging 2024/25 in 0,10/0,15/0,25, M §7.1). Einheitlich, über mehrere Sitzungen lesbar („≈ 1,4 Viertelpunkte bis Juni“), **ohne Prozentzahl** — liest sich nicht wie eine Prognose |
| P-b zusätzlich Prozent je Sitzung, nur BoE | wie P-a, dazu *„BoE-Sitzung: Senkung zu ~72 % eingepreist“* mit Kennung „Marktpreis, keine Prognose des Systems“. Anschaulicher, aber **uneinheitlich** (die Fed bekommt keine Prozentzahl) und eine Prozentzahl im Dashboard **liest sich wie eine Prognose**; gilt nur unter fünf Annahmen (eine Sitzung im Abschnitt, zwei Ausgänge 0/−0,25, risikoneutral mit Prämie, Forward-Differenz, und die BoE-Kurve ist geglättet → je Sitzung verschmiert). Dass das E-306 berührt, ist meine **Lesart** (IA §10.1: Stufe B „keine Prozentzahl als Prognose“) — ein gekennzeichneter Marktpreis gehört streng genommen zu keiner Stufe |

**Entschieden (E-311, Nutzer 18.12.: *„Ja, als Satz“*):** keine der Zahlenformen, sondern ein **ganzer Satz** mit der **Zahl klein darunter** — z. B.
*„Der Markt rechnet überwiegend mit einer Senkung um 0,25 Prozentpunkte. Eine Senkung wäre also keine große Überraschung, eine Pause schon
eher.“* / *„Eingepreist: −0,18 von −0,25 Prozentpunkten · grobe Schätzung · Stand 16. März“*. Regelbasiert (kein LLM), Abstufungen: keine
Änderung erwartet · unentschieden · überwiegend · fest · mehr als ein Schritt, jeweils mit Richtung (Senkung/Erhöhung); Summen („bis Juni“) mit eigener
Satzform; Grenzen vor dem Bau begründet festschreiben. „von −0,25“ meint den im Satz genannten Schritt, nicht einen üblichen. Kennung
„marktimpliziert, enthält Prämien“. Ist die Schätzung zu grob, sagt der Satz das.
EZB nur „bis <Monat>“.

### 4.3 Entscheidung 3 — IK-3: Nutzen wir KI-Dienste mit unklaren Bedingungen (Gemini, Groq)? ✔ **G-a (E-313, 19.12.)** *(Fassung 2, 18.12., nach Gegenprüfung: 7 Muss eingearbeitet)*

**Neu seit der ersten Fassung:** (1) Die Bedingungen wurden am 18.12. neu gelesen. **Groq trägt dieselbe Klausel wie Gemini** (*„not for consumer
use“*) → die Frage gilt beiden. (2) Es gibt inzwischen **Wege ohne diese Klausel**, darunter einen bisher übersehenen: Ein lokales Modell wurde nur
für das **Notebook** geprüft (8 GB, scheidet aus), der **Desktop** hat aber eine **RTX 3090 mit 24 GB** und 32 GB RAM.

| Weg | Bedingungen (gelesen 18.12.) | Grenze | Urteil |
|---|---|---|---|
| **Lokal am Desktop** | offene Modelle, **Apache 2.0**; keine Nutzungsbeschränkung auf den Modellseiten; Ollama lokal kostenlos | gpt-oss-20b 14 GB ✔ · qwen3.8-27b 4-Bit 18 GB (knapp, kurzer Kontext, nacheinander laden) · gpt-oss-120b (65 GB) passt nicht · nur wenn der Desktop läuft · Download ~32 GB, Ablage auf D: | ⛔ entfällt (E-313: PC nur Entwicklung) |
| **OpenRouter**, Gratismodelle, auch vom Notebook | Einzelkonten erlaubt, keine Verbraucher-Sperre (31.08.2026) | **1.000 Anfragen/Tag** (10-$-Kauf 08.08.), 20/min; Gratismodelle wechseln (gpt-oss nicht mehr dabei, heute u. a. gemma-4-31b, nemotron, glm-5.3); Ausfälle bei großen Prompts (08.08. gemessen) | ✔ |
| Cloudflare Workers AI (gpt-oss-120b) | in den AI-Bedingungen keine Verbraucher-Sperre gefunden, **Hauptvertrag noch zu lesen**; Konto nötig | ~0,2 Mio. Token/Tag frei | Kandidat |
| **Gemini** Gratis | *„for professional or business purposes, not for consumer use“*; Gratisnutzung im EWR laut Google-FAQ erlaubt | flash 20, flash-lite ≥ 480/Tag | ◐ unklar; Folge praktisch nur Sperre des Schlüssels |
| **Groq** Gratis | *„not for consumer use“* (22.06.2026) | am 28.10. gemessen 1.000 Anfragen/Tag, Seite nennt heute 100; qwen nur „Preview“ | ◐ unklar, wie Gemini |
| Z.ai Gratis | Privatpersonen erlaubt; **neu** (05.12.2026) verboten für Dienste mit Fachprüfung, genannt *„investment and financial management“* | — | ◐ (28.11. noch ✔) |
| Mistral · Cerebras · xAI | kein Gratiszugang bzw. nur Geschäftskunden | — | ✗ |

**Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar):**
1. **Welches Modell welche Aufgabe übernimmt, entscheidet die Messung** (Lesegüte gegen die **Handeinordnung**, Wissenshorizont mit
   Positivkontrolle, Treue). Im Betrieb läuft **dasselbe** Modell, das gemessen wurde; für gemessene Rollen gibt es keinen stillen Ersatz, sondern
   „noch nicht eingeordnet“.
2. ⛔ *überholt durch E-313: keine Betriebsaufgabe am Desktop, jede Rolle fragt vom Notebook aus oder entfällt.* **Aufteilung nach Dringlichkeit:** Rund um die Uhr gebrauchte Rollen (Risiko-Wächter, Ereignis-Leser, später ein Dialog) brauchen einen Weg vom
   Notebook → OpenRouter (oder Cloudflare). Tagestexte, Zusammenhangs-Analyst und Messungen dürfen am Desktop laufen; die Übergabe an das Notebook
   geht über eine eigene Datei, nie in die Produktions-DB. Aufwand kommt in die P3-Planung.
3. Jeder Bereich bleibt **ohne LLM voll funktionsfähig** (§2 Nr. 2); Signale, Schutz und Kennzahlen hängen nie daran.
4. **Keine Bestände** und keine personenbezogenen Daten an Dienste; der Abgleich mit offenen Positionen läuft lokal in Regeln.
5. Modellfassung festhalten (lokal: Prüfsumme und Programmversion); jeder Wechsel setzt das Prüffenster neu.

**Deine Entscheidung:**

| Option | Auswirkung |
|---|---|
| **K-a Ganz meiden** *(Empfehlung)* | Neues System und Messungen nur über Wege mit klaren Bedingungen. Kein Risiko einer plötzlichen Sperre, Maßstab „rechtlich unproblematisch“ (E-304) gewahrt, und gemessen wird gleich das Modell, das später läuft. **Preis:** E-202 (Gemini/Groq für Desktop-Messungen) endet; die IK-2-Stichprobe bekommt andere Modelle (Horizont neu messen, gpt-oss-120b nur falls Cloudflare geht); das Lernen aus **YouTube-Videos** geht nur mit Gemini und bliebe damit zu, es sei denn, du machst dafür später eine eigene Ausnahme (E-201) |
| K-b Nur für Messungen | Stand von heute (E-202): am Desktop messen ja, im Betrieb nein. Das größere Modell bleibt für die Stichprobe. **Preis:** Was mit einem Groq-Modell gemessen ist, gilt im Betrieb nur, wenn dasselbe Modell anderswo läuft; sonst wird zweimal gemessen |
| K-c Auch im Betrieb | Alle Wege offen, auch YouTube. **Preis:** Der Schlüssel kann jederzeit gesperrt, das Kontingent gekürzt werden; die Bedingungen bleiben unklar (rechtliche Folgen darüber hinaus sind nicht zu erwarten, Rechtslage 28.11.) |

⛔ **Überholt (E-313, 19.12.): gewählt wurde G-a, §4.3.1.** Verlauf: zuvor gewählt, dann angehalten (E-312, *„Ganz meiden“*): K-a. Würde ersetzen: E-202 für Desktop-Messungen; alte Messergebnisse bleiben gültig. Die
Stichprobe (§4.2.2) läuft nicht über Groq; Modelle, Fenster und Blöcke vor dem Bau neu bestimmen. YouTube bleibt gesperrt (E-201).

#### 4.3.1 Neuer Vergleich nach Nutzereinwand (18.12., gegengeprüft an den Rohausgaben)

Nutzer: *„… gemini - welche die bisher beste Variante war. Open Router haben wir bereits … geprüft und dokumentiert - wenn du eine bessere Lösung als
Gemini findest können wir gerne wechseln.“*

| Aufgabe | Gemini | Alternative, selbst gemessen | Beleg |
|---|---|---|---|
| Nachrichten einordnen (60, Handeinordnung) | 3.5-flash-lite: Typ 82 %, relevant 93 %, Fehlalarm/Verlust 3/1 · 3.5-flash: 85 %, 90 %, 3/3 (nur 20/Tag) | gpt-oss-120b (Groq) 77 %, 90 %, 2/4 — Unterschied **nicht belegt** (p ≥ 0,18) | `zeit_voranalyse_r.txt`, `_r_2.txt`, `a1_validierung3.txt` |
| Börsentitel einordnen (110) | flash-lite Typ **99 richtig** | gpt-oss-120b **59 richtig** — je Schicht p ≤ 0,008 | `zeit_voranalyse_rb.txt` |
| Großer Prompt (Form gültig) | 5/5, 5,5 s | OpenRouter: nemotron-120b 16/20, 47,9 s, mit striktem Schema 5/5, 20,8 s; laguna-xs 15/20, 26 s — Güte nicht trennbar, **Tempo klar** | `Messungen_LLM_Anbieter_08_08/` |
| Rückblick vor Dez. 2025 | **ungeeignet** (kennt Kurse bis ~Okt. 2025) | gpt-oss-120b laut Anbieter bis Mitte 2024, bei uns nicht belegt (1 von 11 Antworten) | `p66_horizont` |

**Befund:** Einen nachweislich besseren kostenlosen Ersatz gibt es nicht; nach Güte ist ein Wechsel nicht begründbar. **Am Lesetest nie gemessen:** alle
lokalen Modelle (gpt-oss-20b, qwen3.8-27b, gemma-4) und alle OpenRouter-Gratismodelle (gemma-4-31b lieferte am 02.11. nur Fehler). Eine öffentliche
Rangliste (Artificial Analysis, 18.12.) weist für flash-lite und diese Kandidaten keinen vergleichbaren Wert aus. flash-lite liegt bei zwei
Vorabgrenzen genau am Rand (Fehlalarm 3, Wiederholung 57/60).

| Option | Auswirkung |
|---|---|
| **G-a Gemini bleibt, bis etwas Besseres gemessen ist** *(Empfehlung)* | P3 wird mit Gemini flash-lite geplant. Herausforderer (~~lokal~~ entfällt nach E-313, OpenRouter) lesen dieselben 60 + 110 Titel; gewechselt wird nur bei gemessen Besserem; wer mindestens gleich gut liest, ist Reserve bei einer Sperre *(nach E-313 geschärft)*. Groq nur für Rückblicke vor Dez. 2025. **Preis:** die Bedingungen bleiben unklar; die KI-Teile können bei einer Sperre ausfallen, Signale und Schutz nicht |
| G-b Erst vergleichen, dann festlegen | Lesetest vorziehen: Ausnahme von *„keine Messung in P2“* (E-216), für lokale Modelle ~32 GB Download mit eigenem Ja. Die Entscheidung fällt dann mit Zahlen, P2 dauert länger |

YouTube bleibt in beiden Fällen nach E-201 gesperrt, bis Rechtslage, Treue, Kontingent und Schlüssel geklärt sind. 

✔ **Entschieden: G-a (E-313, Nutzer 19.12.):** *„Gemini bis wir etwas besseres messen bzw. wenn wir kein LLM nutzen wenn kein Nutzen gegeben ist. Am Notebook
kann kein LLM laufen. Der PC bleibt nur Entwicklung.“* Damit scheiden **lokale Modelle ganz aus** (auch als Herausforderer), der Desktop übernimmt keine
Betriebsaufgabe, und jede LLM-Rolle muss vor dem Betrieb **mehr bringen als die Fassung ohne LLM**. Folgen im Einzelnen: E-313.

### 4.3a Entscheidung 5 — IK-5: Zusammenhangs-Analyst *(als nächste vorgelegt, 18.12.; ausgearbeitet in §8.5; unabhängig von IK-2)*

### 4.4 Entscheidung 4 — IK-4: Wie weit darf die KI bei der Bewertung für Kauf und Verkauf gehen? ✔ **U-b, volle Nutzung als Test, selbständig mit Standardfragen (E-315, 19.12.)** — Ausarbeitung §4.4.3 ff.

**Nutzer 19.12. (E-314):** *„Was bringt mir das genau im Betrieb und für meinen Handel? … Die KI soll mich bei der Bewertung der Daten,Indikatoren und der
Wahrscheinlichkeit in der Zukunft für Handel, kauf, verkauf unterstützen.“* Die Fassungen 1 und 2 (Fragefunktion, D-a bis D-c) sind damit zurückgezogen.

#### 4.4.1 Das Handelsblatt je Asset (fachlich vorgegeben, widersprechbar; Nachtrag zu O, Asset-Karte V14)

Je Asset und Handlung (Einstieg · Halten/Führen · Verkauf) eine Seite in ganzen Sätzen (E-311), auch als Zusatz in der Signalmail:

| Teil | Inhalt | Woher |
|---|---|---|
| 1 Ausblick | **kurz** (bis 1 Monat): Wahrscheinlichkeit mit Band, sobald eine Messung trägt, sonst „kein Befund“ · **mittel** (3–6 Monate): Krypto „in k von n Fällen“ mit Grundquote, Aktien Wahrscheinlichkeit möglich · **lang**: Szenarien | Messung, IA §5, Stufen A–D (E-306) |
| 2 Dafür und dagegen | je Punkt: Zustand, wie oft er früher voranging, wie oft er ohnehin herrscht | Messung; Auswahl und Gewichtung in Worten: KI |
| 3 Was die Einschätzung kippt | beobachtbare Marken | Definitionen aus M, gemessene Schwellen |
| 4 Was die Zahlen nicht zeigen | Nachrichten, Notenbanktexte, gebrochene Zusammenhänge (E-304) | **KI**, mit Quelle |

*(Das Beispiel ist durch §4.4.3 überholt: „dafür/dagegen“ ohne Strategie und Betrag reicht nicht, Nutzer 19.12.)*
**Beispiel mit echten Zahlen (Stand 30.11.2026, IA §10; zeigt die Form, ist keine Empfehlung):** *Bitcoin, Zusatzkauf?*
- **Lage:** rund 59.300 $, 52 % unter dem Rekord, wieder nahe am Tief vom Juni.
- **Dagegen:** An den letzten drei großen Tiefpunkten lag der Kurs unter dem durchschnittlichen Einstandspreis aller Besitzer (3 von 3; das gilt sonst nur an
  14 % der Tage). Heute liegt er geschätzt noch rund 10 % darüber.
- **Dafür:** Die Rückgänge wurden von Zyklus zu Zyklus kleiner (−85, −84, −77 %, jetzt bisher −53 %).
- **Ohne klares Muster:** Die US-Notenbank erhöht die Zinsen (am Rekord in 1 von 4 Zyklen), der Realzins ist höher als an allen früheren Wendepunkten, Öl ist
  42 % teurer als vor einem Jahr, die Konjunktur steigt. Geldmenge und Liquidität sind gemischt (US-Geldmenge +5,9 %, Notenbankbilanzen −3,0 %).
- **Was die Einschätzung ändert:** Für einen Kauf spräche ein Kurs unter dem Einstandspreis aller Besitzer oder eine Erholung um 50 % vom Tief (rund
  87.800 $). Dagegen spräche ein neues Tief, ohne dass diese Bewertungsmarke erreicht ist.
- **Beitrag der KI (erfunden, zeigt die Form):** *„Die letzte Mitteilung der US-Notenbank klingt strenger als die vorige: Sie nennt die Ölpreise erstmals als
  dauerhaftes Risiko. Dieser Punkt steckt in keiner der Zahlen oben. Dagegen spricht, dass zwei Mitglieder für eine Pause stimmten.“* Mit Quelle je Satz.
- **Wahrscheinlichkeit:** für Monate keine Prozentzahl, es gibt nur drei bis vier vergleichbare Zyklen. *(Muster nach dem Blick gewählt → „ungeprüft“.)*

**Ehrlicher Stand heute:** Für Hebel-Einstiege trägt keine Regel (E-247); Spot Kern hat Hinweise mit Vorbehalt, Spot Alt drei Verkaufsregeln als Altbefund.
Das Blatt würde beim kurzen Ausblick also zunächst meist „kein Befund“ zeigen. Füllen können es nur die Messungen in P3 (IA-1 bis IA-4, L1, L2).

#### 4.4.2 Was die KI dabei tut

| Aufgabe | Stand |
|---|---|
| Notenbanktexte und Nachrichten in messbare Größen übersetzen — neue Information, die im Kurs allein nicht steckt | beschlossen (E-303, L1/L2) |
| Wahrscheinlichkeit für Termine (Zinsentscheid, Inflation) schätzen | Stichprobe beschlossen (E-310), mit Gemini neu vorzulegen (E-313) |
| Erklären, warum ein gewohnter Zusammenhang bricht | beschlossen (E-304) |
| Das aus Texten Gelesene **in die Wahrscheinlichkeit einrechnen**, wenn es sie nachweislich verbessert | Kandidat K (§3.1 Zeile 6), über die Messnorm |
| Dafür und dagegen abwägen, Gegenargument | zulässig (§3.1 Zeile 6, 7), nach Nutzenprüfung (E-313) |
| **Ein eigenes Urteil abgeben: Kurs in einer Woche eher höher, eher tiefer oder unklar** | **als Test geöffnet (E-315)**; Anzeige erst bei Nachweis |

**Was dazu belegt ist:** Beim Hebel (24 Stunden) trennte das KI-Urteil gute und schlechte Einstiege nicht; wo es abriet, lief es in N5 sogar besser; auch das
finale LLM mit Makro- und Nachrichtensichten trug nicht (G7, E-213); N4/N5 mit Vorbehalt, weil Gemini 2025 kannte (Bilanz §3). **Spot wurde schon ausgewertet:**
868 Kaufsignale der alten KI-Kette (14.07.–03.10.2026) liefen nach 7 Tagen nur +0,4 % besser als dieselben Assets zur selben Stunde, unabhängig gezählt
+0,50 % ± 0,56 → **kein Vorteil** (`Voranalyse_Spot_Neubau_04_10.md` §2.1); nach 224 Verkäufen stieg der Kurs in 5 Tagen im Schnitt weiter (`2.458-protokoll-4`,
Zählung ohne Norm); bei der Hebel-Richtung lag die KI hinter jeder einfachen Regel (27,7 % nach 7 Kerzen, `Arbeitsstand_Deadloop_09_08.md`). Grenze: ein Regime,
wenige Monate, nicht nach Messnorm. Die Literatur belegt bei Aktien einen kleinen Nutzen aus **Nachrichtentexten**, für Krypto nichts Belastbares, und spricht
gegen selbst handelnde KI (Recherche §1, §6). **Nicht gemessen:** ein Urteil mit der neuen Information aus L1/L2 nach Messnorm.

**Machbarkeit eines Tests des eigenen Urteils (geschätzt):** Horizont 1 Woche → Block 21 Tage. Mit gpt-oss-120b (Wissen laut Anbieter bis Mitte 2024, Nachweis
fehlt) Jan. 2025 – Nov. 2026 = rund 23 Monate, höchstens ~33 Blöcke: messbar. Mit **Gemini** nur höchstens ~16–17 Blöcke: **kein Befund** → das geplante
Betriebsmodell ließe sich so vorerst nicht freigeben. Ab 2 Wochen Horizont auch mit gpt-oss unter 20. Die Woche ist gewählt, weil sie messbar ist, nicht weil sie
der Spot-Horizont wäre. Fachliche Reihenfolge: **erst nach L1/L2**; tragen die nicht, entfällt der Test, weil er dann nur N5 wiederholt. Volle Machbarkeitszeile
(E-265, Blöcke mit Fall) und eigenes Ja (E-200) vor dem Lauf.

| Option | Auswirkung |
|---|---|
| **U-a KI liefert Information und wägt ab, die Messung rechnet die Wahrscheinlichkeit** *(Empfehlung)* | Die KI liest Texte und macht daraus Messgrößen. Verbessern sie die Wahrscheinlichkeit nachweislich, rechnen wir sie ein; sonst bleiben sie Auskunft. Dazu nennt sie Für und Wider mit Quelle. **So wirkt die KI auf Kauf und Verkauf, aber prüfbar.** E-187 bleibt. **Preis:** kein eigenes „kaufen/verkaufen“ der KI; die Wahrscheinlichkeit kommt erst mit den Messungen in P3 |
| U-b Zusätzlich ein eigenes Urteil der KI testen ✔ **gewählt (E-315)** | Wie U-a, dazu ein Rückblick: Trifft ihr „eher höher / eher tiefer“ für eine Woche besser als die Messung allein? Gezeigt nur bei Nachweis. **Preis:** Bau und Kontingent, belegt einen von zwei Plätzen (E-264), erst nach L1/L2; messbar nur mit dem Groq-Modell; nach den bisherigen Ergebnissen eher kein Treffer. Öffnet E-187, §2 Nr. 1 und §4.2.1 Nr. 1 — streng gelesen schon durch den Test |
| U-c Urteil sofort zeigen, Trefferquote läuft mit | Ab Start im Blatt, gekennzeichnet „ungeprüft“ (Stufe D, E-306). **Preis:** Du siehst ein Urteil, das bisher nicht zwischen guten und schlechten Einstiegen trennte; widerspricht E-313 (Nutzen zuerst) |

**Empfehlung U-a, weil** der Engpass nachweislich die Information ist und nicht das Urteil (Bilanz §3): Überall, wo die KI über dieselben Zahlen urteilte, brachte
sie nichts. U-b lässt sich nachholen, sobald L1/L2 tragen. In allen Fällen: kein Auslöser ohne tragende Messung, Handlung bei dir, Bestände gehen an keinen Dienst.

#### 4.4.3 Nutzerhinweis 19.12.: Die Antwort hängt an der Strategie und am Betrag (fachlich vorgegeben, widersprechbar)

**Nutzer 19.12.:** *„du kannst nicht 1+1 zusammenzählen z.B. nur ein Beispiel: realisierter Preis btc, kaufen, verkaufen, halten? das kommt auf die Strategie an
- verkaufen ist zu spät, kaufen ja mittlere Beträge, kaufen hohe Beträge  NEIN - wenn es nicht der boden bzw. Kapitulation ist - es hängt davon ab was man
möchte und der Markt darf einem nicht uninvestiert davonlaufen.“*

**Folge:** Ein Punkt hat keine feste Seite. Das Handelsblatt antwortet deshalb **je Strategie** und **je Handlung mit Betragshöhe**: verkaufen · halten · klein ·
mittel · hoch kaufen, jeweils *passt / passt nicht / nur wenn …*. Das Risiko, **nicht investiert zu sein**, ist ein eigener Punkt. *Lesart:* Punkte werden im Blatt
nie gezählt oder addiert (so schon G19 §3.1). Eine **gemessene** Kombination über die Messnorm bleibt möglich (E-264, §4.4.2).

| Strategie | Welche Antworten es gibt | Was dazu schon entschieden oder gemessen ist |
|---|---|---|
| **Spot Kern** (BTC, ETH, SOL) | verkaufen · halten · laufende Rate · mittlerer Betrag · Reserve einsetzen | Teilverkauf nur oben (K1/K2, E-237), also unten „zu spät“ · Reserve erst an der Kapitulation (E-234) · ganz warten lag nur in 3 von 7 Startjahren vorn (0,82- bis 1,21-faches von regelmäßigem Kaufen, Spot §8.9) · nach Eintritt in die tiefe Zone der damaligen Messung (A-Zone, nicht gleich q ≤ 0,20) bei BTC in 2 von 4 Fällen weitere −20 % und mehr (E-233) · **mittlerer Betrag: an den Stufen der tiefen Zone** (q ≤ 0,20 / 0,10 / 0,05, E-229) → offen in §4.4.8 |
| **Spot Alt** | nicht kaufen · selektiv klein · halten · Gewinn mitnehmen · abbauen · verkaufen | kein belegter Einstieg mit freien Daten (E-102) · Mitnahme B1, Listing B3, Abbau B4 = Altbefund, Nachprüfung in P3 (E-267) · „andere Altcoins nur selektiv“ (E-239) |
| **Hebel Long/Short** | nicht einsteigen · einsteigen · Stop nachziehen · verkleinern · schließen | kein Einstieg trägt (E-247, E-251); **Short derzeit nicht ausführbar** (E-250) · Größe aus der Schwankung (ATR), nie aus einem Asset-Rang (Regel 3) · „nicht investiert sein“ ist hier **kein** Argument |
| **Multiasset** | Platzhalter wie in der Leistungsliste | füllt sich mit der Zeile |

**Das Beispiel noch einmal (Bitcoin, Spot Kern, 30.11.2026, Kurs geschätzt 10 % über dem realisierten Preis). Die Antworten sind deine Vorgabe, kein Befund des Systems:**
- *Verkaufen: zu spät.* Dazu passt, dass unsere Teilverkaufs-Hinweise nur im überhitzten Markt kommen (K1/K2, mit Vorbehalt).
- *Laufende Rate: ja, der Markt soll dir nicht davonlaufen.* Ganz zu warten lag nur in 3 von 7 Startjahren vorn.
- *Mittlerer Betrag: ja.* Dafür gibt es die Stufen der tiefen Zone, sie lösen heute aber keinen Kauf aus (§4.4.8). Das Risiko dazu: In 2 von 4 Fällen fiel Bitcoin aus einer tiefen Zone noch einmal um mehr als 20 %.
- *Hoher Betrag: nein, solange keine Kapitulation bestätigt ist.* So ist es schon geregelt (E-234, E-273).

Ob der Kurs an diesem Tag in der Zone q ≤ 0,20 lag, ist hier nicht nachgerechnet; im Betrieb steht es dabei.

#### 4.4.4 Die zehn Standardfragen, die das System von sich aus beantwortet (fachlich vorgegeben, widersprechbar; „10“ ist deine Beispielzahl)

| # | Frage | Wer antwortet | Was wir schon haben | Was fehlt |
|---|---|---|---|---|
| 1 | **Was hat sich geändert, das für deinen Handel zählt?** | Programm vergleicht, KI fasst zusammen | Lage-Definitionen M, `zustaende.py` (Desktop) | Vergleich gegen gestern |
| 2 | **Passt jetzt ein Kauf, und in welcher Höhe?** (je Strategie, §4.4.3) | **Programm** aus einer Regeltabelle je Strategie (deine Vorgaben und unsere Regeln, je gekennzeichnet); die KI antwortet **still** mit, sichtbar erst bei Nachweis (T2) | Regeln Spot Kern, `asset_lage.py` (Schalter aus) | Regeltabelle je Strategie |
| 3 | **Soll ein Bestand gehalten, verkleinert oder verkauft werden?** | wie 2 | K1/K2, B1, B3, B4, H15 | Anbindung |
| 4 | **Wie ging es in ähnlichen Lagen weiter?** (kurz, mittel, lang) | nur Programm | Atlas (E-306): „k von n“ mit Grundquote; Krypto mittel ergibt 12 bzw. 6 Blöcke, also keine Prozentzahl | IA-1 bis IA-3 für kurz |
| 5 | **Was ist der stärkste Einwand?** | KI, nur aus gelieferten Fakten | Format aus `sichten_gutachten.py` | Nutzenprüfung |
| 6 | **Ab welcher Marke ändert sich die Einschätzung?** | nur Programm | q-Stufen in Dollar, Phasenwechsel (E-278), Stops | Marken je Strategie sammeln |
| 7 | **Wie ist die Lage außerhalb von Krypto, je Region, und was heißt das?** | Programm, KI verbindet | Wirkungsbild M, E-277 bis E-282 | Urquellen statt FRED (E-307) |
| 8 | **Was steht neu in Nachrichten und Notenbanktexten, das in keiner Zahl steckt?** | **KI** | `ereignisse.py` (82 % Typ richtig), L1/L2 beschlossen (E-303) | Handgeprüfte Vergleichsmenge (§4.4.6) |
| 9 | **Welche Termine kommen, und was könnten sie auslösen?** | Programm; KI-Wahrscheinlichkeit nur nach Stichprobe (E-310) | `termin_fakt.py`: 2 h nach FOMC 2,28-fache, nach US-Inflation 1,83-fache Bewegung, keine Richtung | Termine der anderen Regionen |
| 10 | **Wo ist im Vergleich am meisten zu holen?** | nur Programm | Querschnitts-Beiträge (Nachweisgrenze) | tragende Messung; **nie** Auswahl beim Hebel (Regel 3) |

Jede Antwort trägt ihre Stufe A bis D (E-306). Wo nichts trägt, steht der Satz „Dazu haben wir keinen belastbaren Befund“, vom Programm und nicht von der KI.
**Eigene Fragen in der App** kommen nicht in den ersten Bau (Nutzer: *„nicht oder selten“*).

#### 4.4.5 So läuft es selbständig (fachlich vorgegeben, widersprechbar)

1. Das Notebook rechnet die Fakten (täglich nach Tagesschluss; Termine und Nachrichten, wenn sie eintreffen) und vergleicht sie mit dem letzten Stand. Der Takt löst nie etwas aus (Regel 1).
2. **Nur wenn sich ein Fakt, eine Marke oder ein Text wesentlich geändert hat,** geht eine Anfrage an Gemini. Sonst gilt die alte Antwort mit ihrem Datum.
3. Die KI antwortet in festem Format, jede Aussage mit Quelle. Das Programm prüft jede Zahl und jedes Zitat. Fällt eine Aussage durch, erscheint der feste Satz ohne KI.
4. **Ausgabe:** immer im Handelsblatt der App. Eine Signal- oder Hinweismail bekommt die Antworten 2 bis 6 als Zusatz. Eine eigene Mail nur für KI-Text gibt es nicht (jede Mail eine Handlung);
   ändert sich die Antwort auf Frage 2 oder 3, markiert die Kachel das als neu.
5. **Nie an Gemini:** was du besitzt, wie viel und zu welchem Einstand. Gefragt wird immer für alle beobachteten Werte, der Abgleich mit deinem Bestand passiert nur am Notebook. Die
   Strategie wird allgemein beschrieben, ohne Beträge.
6. **Kontingent:** flash-lite hielt ≥ 480 Anfragen am Tag (belegt, Oktober). Nachrichten brauchen davon den größeren Teil (25 Titel je Anfrage). Vor dem Bau neu messen.
7. Fällt die KI aus, bleiben alle Programm-Antworten stehen (V14). Einschalten erst nach der Umstellung in P3 mit eigenem Ja (E-202).

#### 4.4.6 Formprobe 19.12. (`p87`, `p87b`, `p87c`; Bitcoin, Stand 30.11.2026, zwei echte Fed-Mitteilungen) — keine Messung

Geprüft wurden nur Form, Zahlentreue und Wiederholbarkeit, kein späterer Kurs (E-216, E-200). Ein Wert, ein Tag, 5 bis 10 Durchgänge.

| Probe | Ergebnis | Folge für den Bau |
|---|---|---|
| Alle Schlüsse verboten | fast nur „Dazu reichen die Daten nicht“ (5 von 5) | zu eng gestellt |
| Frei „dafür/dagegen“ | Zahlen bis auf zwei Rundungen und einen verkürzten Leitzins („3 bis 4“ statt 3¾ bis 4 %) richtig; der Kursfakt mit RSI und 200-Tage-Schnitt stand auf beiden Seiten | so nicht bauen |
| Programm gibt die Seite vor, Reihenfolge gemischt | 10 von 10 ohne Seitenfehler; mit drei vertauschten Seiten 9 von 10 (einmal fehlte der einzige Punkt „dafür“) | die KI folgt der Vorgabe, formuliert dann aber nur; das kann auch ein fester Satz |
| **Je Handlung und Betrag, nur Fakten** | verkaufen „bedingt“ 9, „nein“ 1 · mittel „bedingt“ 10 · hoch „nein“ 9, „bedingt“ 1 | ohne Ziel weicht sie beim Verkaufen aus |
| **… mit neutralem Ziel** („langfristiger Aufbau, möglichst viel Wert je Euro“) | verkaufen „nein“ 10 · mittel „bedingt“ 10 · hoch „nein“ 8, „bedingt“ 2 | **von sich aus** nahe an deiner Antwort beim Verkaufen und beim hohen Betrag; beim mittleren legt sie sich nicht fest |
| … mit einem Ziel, das deine Antwort fast vorgibt | verkaufen „nein“ 10 · mittel „ja“ 7, „bedingt“ 3 · hoch „bedingt“ 7, „nein“ 3 | geleitet, zeigt keinen eigenen Beitrag |
| Fed-Text: Ausblick strenger oder lockerer als zuvor? | Gemini 10 von 10 „lockerer“ (gerade nach einer Erhöhung), gpt-oss 5 lockerer, 4 strenger, 1 gleich; bei gpt-oss waren 7 von 10 Zitaten nicht wörtlich. Im Text stimmten zwei Mitglieder für **höhere** Zinsen | Was richtig ist, steht nicht fest. Beschluss, Abstimmung und geänderte Sätze liest das **Programm** heraus; der Ton erst, wenn L1 ihn gegen eine handgeprüfte Menge besteht |

**Vorbehalt:** Die Betragsstufen und die Fakten zu Kapitulation, Warten und weiterem Rückgang habe ich **nach** deinem Hinweis ausgewählt. Die Probe zeigt, dass Gemini eine Strategie beachten kann, nicht dass es richtig liegt. „Halten“ war mit
jedem Ziel 10 von 10 „bedingt“. Erste Fassung der Strategieprobe: `p87c_ausgabe_fassung1.txt` (Fakt zum Warten einseitig, nach Gegenprüfung berichtigt). Die Wochenurteile aus `p87` liegen in `data/_ik/` und werden
**nicht** gegen Kurse ab Dezember ausgewertet (E-200).

**Was wir nicht noch einmal messen (interne Recherche 19.12.):** KI-Urteil aus denselben Kurszahlen beim Hebel (N4, N5, G7-st3) und Spot (868 Käufe) ohne Vorteil · Entscheider plappert nach
(39 von 40, S7 §20.12.3) · Reihenfolge kippt 34–38 % der Urteile (S7 §23.52) · eine Wertung im Faktensatz verschiebt das Urteil (Deadloop §11, 25 Fälle) · Absturzwarnung aus Nachrichten ohne Wert (Lift 0,88, Spanne 0,19 bis 1,71, S7 §23.75)
· Zahlentreue hoch (1 Verstoß auf 2.694 Angaben, G7 Stufe 1) · Lesemodell und Kontingent (Laufzeit §2, §6). Daraus folgt für den Bau: Reihenfolge mischen, mehrere Ziehungen, keine Wertung im Faktensatz.

#### 4.4.7 Der Test (P3, E-315)

| Teil | Frage | Vergleich ohne KI | Regel |
|---|---|---|---|
| **T1 Texte** (= L1/L2, beschlossen) | Liest die KI Texte richtig, und bringt das neue Information? | handgeprüfte Menge; Grundquote | zuerst |
| **T2a Einwand und Zusammenfassung** (Frage 1, 5, 7) | Hilft dir der KI-Text mehr als der feste Satz? | dieselben Fälle, du weißt nicht, welcher Text von wem ist; Treue und Wiederholbarkeit mit gemischter Reihenfolge | Umfang und Schwelle vorab |
| **T2b Antwort zur Handlung** (Frage 2, 3) | Ist die KI-Antwort besser als die Regeltabelle? | Regeltabelle je Strategie, Grundquote | ein **Urteil**, also Trefferprüfung, nicht nur Gefallen. Für Spot Kern gibt es dafür auf Jahre zu wenige Fälle → dort gilt die Regeltabelle |
| **T3 Richtung** (*eher höher / tiefer / unklar* in einer Woche) | Trifft die KI besser als die Messung allein? | Grundquote, einfache Regel | **nur mit den Texten aus T1**, sonst wiederholt es N5; vorab festgelegt: ein Urteil je Wert, ein Horizont |

- **T3 rückblickend** nur mit gpt-oss-120b (höchstens ~33 Blöcke); **für Gemini höchstens ~16–17, also kein Befund** (§4.4.2). Ein Treffer mit gpt-oss gibt Gemini nicht frei. Vorher die Zitattreue von gpt-oss prüfen (§4.4.6).
- **Still mitschreiben:** Ab P3-Start kann das System die Antwort zu T3 mit Zeitstempel ablegen. Das kostet kaum Kontingent, du siehst sie aber nicht. Das lege ich beim P3-Start zusammen mit dem Analysten (E-304) vor.
- **Ohne Nachweis** bleiben T2b und T3 unsichtbar, und statt T2a erscheint der feste Satz (E-313). Das Handelsblatt gibt es in jedem Fall.
- Reihung durch K (E-264), Machbarkeitszeile (E-265) und eigenes Ja (E-200) vor jedem Lauf.

#### 4.4.8 Die Kaufstufen bis zum Boden (Spot Kern; Fassung 4 nach E-317)

**Entschieden (Nutzer 19.12.):** *„stufen mit weichem übergang - ein Fehler bei dir 100 Prozent gibt es nicht. Die Rückgänge bei btc wurden immer kleiner das ist zu berücksichtigen. Echte Kapitulationen sind
durch hohes Volumen gekennzeichnet ohne dieses ist es keine echte Kapitulation.“* Vorgeschichte und Widerspruch zu E-234, E-273, E-275: E-316. Fassungen 1 bis 3 (MB-a bis MB-c, ST-a bis ST-d) sind überholt.

**1. Die Rückgänge werden kleiner — feste Prozentmarken nach oben sind falsch.** Rückgang vom Rekord bis zum Tief: 2015 85 % · 2018 84 % · 2022 77 % · 2026 53 % (Stand 04.10.; bis 30.11. kein tieferer Tagesschluss). Die Marke „100 % über dem Tief“ läge damit bei
rund 117.000 $, fast am alten Rekord (124.824 $). Die Marken des Übergangs werden deshalb als **Teil des Wegs vom Tief zurück zum alten Rekord** gesetzt (in gleichen Prozentschritten, also logarithmisch). Sie schrumpfen mit dem Rückgang:

| | 2018 | 2022 | 2026 (Tief 58.525 $, vorläufig) |
|---|---|---|---|
| ein Viertel des Wegs | +58 % | +44 % | +21 % = rund 70.700 $ |
| die Hälfte des Wegs | +148 % | +107 % | +46 % = rund 85.500 $ |

⚠️ **Nach deiner Angabe stand Bitcoin am 04.12. bei etwa 41.000 $** (nicht nachgeprüft). Dann wären es 67 % Rückgang, und die Marken lägen bei rund 54.200 $ und 71.500 $. An der Regel wird daran nichts eingestellt (E-200).

Die **tiefste Stufe** (q ≤ 0,05) wurde 2020 und 2026 (bis 04.10.) nicht erreicht. Ihr Teil bleibt dann frei und geht in den Übergang.

*(Geldfluss überholt durch §4.4.9; die Marken gelten.)* **2. Nie alles ausgegeben, solange die tiefe Zone nicht verlassen ist.** Der Übergang kauft in drei weichen Schritten: ein Drittel des freien Gelds nach einem Viertel des Wegs, die Hälfte des dann freien nach der Hälfte des Wegs, der letzte
Teil erst, wenn die tiefe Zone verlassen ist (q > 0,50, E-246). Grund: Reine Kursmarken hätten 2014 alles und 2026 rund 89 % vor dem Tief ausgegeben. *Diese Bremse ist nach dem Blick auf die Nachzeichnung gesetzt (mindestens der neunte Blick auf dieselben Zyklen, E-63) und in P3 zu prüfen.*
Jede Wegmarke kauft nur einmal je Tiefphase, auch wenn danach ein neues Tief kommt. Eine neue Kapitulation zählt erst nach mehr als 30 Tagen ohne weiteren Sturz, höchstens drei je Tiefphase.
**Schwäche:** Der Übergang kaufte 2014 zweimal in falsche Erholungen. 2026 kaufte er im April und September; nach deiner Angabe fiel Bitcoin danach erneut deutlich. Ob die frühen Schritte mehr nützen als schaden, ist die erste Frage an P3.

**3. Echte Kapitulation = Absturz in der tiefen Zone UND hohes Volumen.** Das ändert die Bodenregel (E-229/E-230: bisher ohne Volumen, es zählte nur sichtbar mit). Umsatz an den bekannten Abstürzen (Binance, gegen den üblichen Umsatz des Jahres):

| Absturz | Umsatz | Rang in der eigenen Geschichte (§27.14, hoch ab 90 %) | Rang im letzten Jahr | Echte Kapitulation nach der vorab gesetzten Grenze? |
|---|---|---|---|---|
| Jänner und August 2015 | keine Daten bei uns | – | – | nicht prüfbar |
| 13.03.2020 | 6,3-mal so hoch | 95 % | 100 % | **ja** |
| 13.06.2022 | 2,8-mal | 82 % | 99 % | nein |
| 08.11.2022 | 3,0-mal, gestört (Binance ohne Gebühren) | nicht bestimmbar | 100 % | offen |
| 05.02.2026 | 3,8-mal | 91 % | 99 % | nein: Volumen ja, aber die tiefe Zone begann erst an diesem Tag |
| 05.06.2026 | 2,2-mal | 80 % | 95 % | nein; die bisherige Regel sagte ja |

⚠️ **Das Urteil hängt an der Definition von „hoch“:** Gegen das letzte Jahr gemessen wären alle prüfbaren Tage hoch gewesen, auch der 05.06.2026.

Was „hoch“ heißt, ist eine Messfrage für P3, keine Nutzerwahl. Bis dahin gilt die am 07.12. vorab gesetzte Grenze (90. Perzentil). Die übrigen Marken (Funding, Breite, Fear & Greed) zählen weiter nur mit.
Am Notebook ist dieser Rang auf 500 Tagen nicht rechenbar; die Umsatzgeschichte muss mitgeliefert werden (P3). ETH und SOL folgen der BTC-Lage (E-236).

**Folge:** Echte Kapitulationen werden selten: 2020 eine, 2018 und 2026 (bis 04.10.) keine, 2015 und November 2022 nicht prüfbar. *(Überholt durch §4.4.9:)* Kommt eine, fließt dort der hohe Betrag: **die Hälfte des noch freien Gelds** (Vorschlag, ungemessen; ersetzt „je ⅓“ aus V18, E-273, E-275). Fehlt sie, kauft der Übergang.

*(Überholt durch §4.4.9, nicht bauen:)* **Deine Entscheidung — wie viel gehört auf die drei Stufen zusammen?** (Der Rest wartet auf eine echte Kapitulation oder den Übergang. Anteile am frischen Geld, nie Euro.)

| Investiert **am Tief → nach 50 % Anstieg** (`p87d` Fassung 3, Beschreibung, keine Messung) | GT-a 30 % (je ein Zehntel) | **GT-b 50 % (je ein Sechstel)** | GT-c 75 % (je ein Viertel) |
|---|---|---|---|
| 2014/15 | 77 → 77 % | 83 → 83 % | 92 → 92 % |
| 2018/19 | 20 → 30 % | 33 → 50 % | 50 → 75 % |
| 2020 | 0 → 70 % | 0 → 72 % | 0 → 75 % |
| 2022/23 (November nicht als Kapitulation gezählt) | 20 → 53 % | 33 → 67 % | 50 → 83 % |
| 2026 (läuft, bis 04.10.) | 50 % | 61 % | 75 % |
| Topf 24 Monate nach dem Tief, 2014 · 2018 · 2020 · 2022 (Einsatz = 1) | 1,57 · 3,51 · 6,10 · 2,75 | 1,65 · 4,00 · 6,16 · 2,96 | 1,75 · 4,61 · 6,23 · 3,22 |
| Wirkung | viel Reserve für tiefere Kurse und die Kapitulation, öfter Seitenlinie | Mitte zwischen beiden Risiken | früher dabei, wenig Reserve, wenn es noch tiefer geht |

**Empfehlung GT-b, weil** nach den Stufen die Hälfte für tiefere Kurse und die echte Kapitulation bleibt und trotzdem in jeder abgeschlossenen Phase nach dem Anstieg mindestens die Hälfte investiert war. **Gegen GT-b spricht:** GT-c lag nach
24 Monaten in jeder Phase vorn. Das ist zu erwarten, weil der Kurs nach jedem Tief stieg; es belegt nichts (kein Nachweis für mehr Ertrag, F2-H1, E-233). Wer erwartet, dass die Rückgänge weiter kleiner werden, braucht weniger Reserve und
liegt eher bei GT-c. Schwäche aller drei: 2014 waren am Tief 77 bis 92 % ausgegeben, bei einem Stand von rund −65 %. Nachgezeichnet ist nur Bitcoin.

**Nachtrag 19.12. — Mischvariante, überholt durch §4.4.9 (Nutzer: *„Eine Mischvariante von 50 und 70 ausarbeiten“*).** Lesart: zusammen 60 % auf die drei Stufen, 40 % bleiben für echte Kapitulation und Übergang. GT-a bis GT-c sind damit überholt.

| Investiert am Tief → nach 50 % Anstieg (`p87d`, Beschreibung) | GM-1 gleich 20 / 20 / 20 | **GM-2 steigend 15 / 20 / 25** | GM-3 fallend 25 / 20 / 15 |
|---|---|---|---|
| 2014/15 | 87 → 87 % | 87 → 87 % | 87 → 87 % |
| 2018/19 | 40 → 60 % | 35 → 60 % | 45 → 60 % |
| 2020 | 0 → 73 % | 0 → 72 % | 0 → 75 % |
| 2022/23 | 40 → 73 % | 35 → 73 % | 45 → 73 % |
| 2026 (bis 04.10.) | 67 % | 63 % | 70 % |
| Topf nach 24 Monaten 2014 · 2018 · 2020 · 2022 | 1,69 · 4,24 · 6,19 · 3,06 | 1,71 · 4,32 · 6,14 · 3,15 | 1,68 · 4,17 · 6,23 · 2,98 |

**Vorschlag GM-2, weil** der Teil wächst, je tiefer der Kurs steht: Das folgt direkt aus dem Ziel „nicht zu früh alles“. **Die Nachzeichnung entscheidet es nicht**, die Unterschiede sind klein und beruhen auf denselben wenigen Phasen (E-63).

Ablauf mit GM-2 (frisches Geld = 100 %):
- Erste Stufe 15 %, zweite 20 %, dritte 25 %.
- Echte Kapitulation: die Hälfte des dann noch freien Gelds, zum Beispiel nach zwei Stufen 32,5 %.
- Übergang: ein Drittel des freien Gelds nach einem Viertel des Wegs, die Hälfte des dann freien nach der Hälfte des Wegs, der Rest beim Verlassen der tiefen Zone.
- Bleibt die dritte Stufe aus (2020, 2026 bis 04.10.), sind über die Stufen höchstens 35 % gekauft. Ihre 25 % gehen an Kapitulation und Übergang. Das ist der Preis gegenüber GM-3.

*Anteile von Hand aus den Regeln nachgerechnet (alle fünf Phasen, GM-2), gleich mit dem Skript. Topf-Werte nur aus dem Skript.*

#### 4.4.9 Zwei getrennte Töpfe: Stufenkauf und Cashreserve (E-318) — ersetzt Aufteilung und Geldfluss in §4.4.8

**Nutzer 19.12.:** *„Bin mir unsicher da die Varianten sehr ähnlich sind - bin der Meinung, dass man ohne Kapitulation bereits gut investiert sein sollte - die Kapitulation könnte schwach oder gar nihct eintreten - weiters ist die
Bodenbildung aus der Kapitulation ein längerer Prozess und sollte aus einer eigenen definierten Cashreserve erfolgen.“*

**Folge (ausgearbeitet, widersprechbar):** Nicht ein Topf mit 60 zu 40, sondern zwei Töpfe, die einander nicht anrühren. Die Frage GM-1/2/3 entfällt. Aus §4.4.8 gelten weiter: Wegmarken (Nr. 1), je Marke ein Kauf (Nr. 2), echte Kapitulation
(Nr. 3). Entfallen: „letzter Teil erst nach der Zone“ für alles Geld (gilt nur noch für den Rest von Topf 1) und „Hälfte des noch freien Gelds“.

**Topf 1 — Stufenkauf (braucht keine Kapitulation).** Je ein Drittel an den drei Stufen der tiefen Zone. Was frei bleibt, weil eine Stufe nicht erreicht wird, kauft der weiche Übergang: ein Drittel davon nach einem Viertel des Wegs zum
alten Rekord, die Hälfte des dann freien nach der Hälfte des Wegs, der Rest beim Verlassen der Zone. Gleich große Teile, weil die Verteilung kaum etwas änderte und für die Tiefe jetzt die Reserve da ist.

**Topf 2 — Cashreserve für die Bodenbildung (nur nach einer echten Kapitulation).** Drei gleiche Teile über den ganzen Prozess, ausgelöst durch Ereignisse und nicht durch den Kalender (Regel 1):
1. am Tag nach der echten Kapitulation;
2. und 3. an den nächsten zwei dieser Ereignisse, was zuerst kommt:
   - **zweites Tief:** neuer tiefster Schlusskurs seit der Kapitulation, nachdem der Kurs dazwischen schon über dem Kapitulationstag schloss; oder eine weitere echte Kapitulation;
   - **ein Viertel** des Wegs vom Tief zum alten Rekord ist geschafft;
   - **die Hälfte** des Wegs ist geschafft.

Ohne echte Kapitulation bleibt die Reserve unangetastet und wartet auf den nächsten Boden (wie E-273/E-275, *„Sidelined für später“*). Falsche Erholungen **vor** einer Kapitulation können sie nicht verbrauchen. Danach schon: 2015 hätte
(wenn das Volumen zählt) ein Teil am 04.03. zu 273 $ gekauft, später fiel der Kurs auf 212 $. Das „zweite Tief“ kann auch schon nach wenigen Tagen kommen (Juni 2022: nach drei). Beides ist Frage an P3.

**Dauer der Bodenbildung** (Bitcoin, Beschreibung; alle sechs Abstürze nach der alten Bodenregel ohne Volumen): zuletzt höchstens 10 % über dem Kurs des Absturztags stand Bitcoin nach 272 Tagen (Jänner 2015), 47 (August 2015), 16 (März 2020),
275 (Juni 2022), 122 (November 2022) und 74 Tagen (Juni 2026, Stand 04.10.). In allen sechs Fällen kam danach noch ein tieferer Schlusskurs, nach Juni 2022 um 29 % und erst fünf Monate später. Deine Beobachtung trifft meist zu.

**Frühere eigene Vorgabe:** Am 12.07.2026 war für die alte Kette eine Reserve in drei Runden mit 20/30/50 % gesetzt (Regelwerksmanual, AZ-4 Baustein 3). Übernommen sind die drei Runden; gleiche Teile statt deiner damaligen 20/30/50 (Abweichung!), weil die späteren
Teile hier oft nicht tiefer, sondern in der Erholung kaufen. Das Reserve-Minimum RM-4 ist ein Sicherheitsgeld und **nicht** Teil dieses Topfs.

**Nachzeichnung** (`p87f` Fassung 2, Beschreibung, keine Messung, mindestens der neunte Blick auf dieselben Zyklen, E-63; Anteil am gesamten Geld für den Bodenkauf, **am Tief → nach 50 % Anstieg**; streng = nur nachweislich hohes Volumen zählt):

| Tiefphase | Reserve 20 % | **Reserve 30 %** | Reserve 40 % | Reserve eingesetzt? |
|---|---|---|---|---|
| 2014/15 | 80 → 80 % | 70 → 70 % | 60 → 60 % | nein; Volumen nicht prüfbar (zählt es: 80 → 80 % bei 30 %) |
| 2018/19 | 53 → 80 % | 47 → 70 % | 40 → 60 % | nein, keine Kapitulation in der Zone |
| 2020 | 0 → 58 % | 0 → 59 % | 0 → 60 % | ja, ganz (letzter Teil am 08.05.) |
| 2022/23 | 53 → 80 % | 47 → 70 % | 40 → 60 % | nein; November nicht prüfbar (zählt er: 57 → 90 % bei 30 %) |
| 2026 (bis 04.10.) | 71 % | 62 % | 53 % | nein, Volumen im Juni nach der vorläufigen Grenze zu schwach |

**Preis, offen benannt:** Bleibt die echte Kapitulation aus, steht die Reserve **auch im neuen Bullenmarkt an der Seitenlinie** (E-316, dein zweites Risiko). Streng gezählt war das in vier von fünf Phasen so. Das ist deine Entscheidung vom 07.12. und
16.12. und passt zu „ohne Kapitulation bereits gut investiert“; die Größe der Reserve ist damit zugleich der Anteil, der dann draußen bleibt. Topf 1 kann schon Monate vor dem Tief ganz ausgegeben sein (2014 neun Monate vorher). Kein Beleg für
mehr Ertrag (F2-H1, F2-H3, E-233).

✔ **Entschieden (E-319, 19.12.): rund 20 % Reserve** (RG-a), 80 % Stufenkauf. Nutzer: *„Kapitulation bzw. Boden ca. 20 Prozent wäre ausreichend denke ich“*.

**Vorgelegt war — wie groß ist die Reserve am Geld für den Bodenkauf?** Sie ist zugleich der Teil, der ohne Kapitulation draußen bleibt.
- RG-a 20 %: ohne Kapitulation am Ende zu 80 % investiert; wenig Geld für einen langen Boden.
- **RG-b 30 % (Empfehlung):** ohne Kapitulation am Ende zu 70 % investiert (am Tief selbst waren es 2018 und 2022 erst 47 %); drei Teile von je 10 % für den Boden.
- RG-c 40 %: viel Geld für einen langen Boden; ohne Kapitulation bleiben 40 % draußen.

**Empfehlung RG-b, weil** du ohne Kapitulation gut investiert sein willst und die 70 % in deiner Spanne „50 und 70“ oben liegen (Lesart). Die Nachzeichnung entscheidet das nicht. Beträge nennt das System nie (E-233).

*(Nachtrag E-320, 19.12.: Geldzuordnung und Restreserve haben eine Ausgangsfassung, die Mails sind eine Nutzerfrage, siehe [Voranalyse E](Voranalyse_E_Eckpunkte_19_12.md) §5.)* **Beim Ausarbeiten noch offen:** welches Geld in welchen Topf gehört (Pause-Raten, Zusatzgeld, Erlös aus Teilverkäufen) · ob eine Restreserve am nächsten Boden neu gedrittelt wird (E-275) · Mail-Anlässe für Stufen,
zweites Tief und Wegmarken (E-276 deckt nur weitere Kapitulationen).

---

## §5 Folge für „Umbau oder Neubau“ (E-206) — E-290: *„Ändert die Antwort …? Ja.“*

| bleibt im Neubau (Baustein) | wird Altcode (Rücksprache vor dem Entfernen) |
|---|---|
| A1 Ereignis-Leser (Text → Struktur, Prompt 3) | Rollen-Kette A/BC, Rolle G (Zweitmeinung) |
| Schema-Prüfung der LLM-Ausgabe (JSON, Quelle je Aussage) | alte Spot-, Hebel-, Multi-Asset-Kette samt Gegenprüfung |
| Kontingentwächter je Modell, Aufrufzähler `llm_aufrufe_heute` | REGEL0-Prüfblock (MARKT/TRADER), Kanarienvogel |
| Kennung „Einordnung (ungeprüft)“ und Platz je Bereich (OB6) | Marktscan-Begründung, Thesen/Kategorie-Synthese |
| — | `finales_llm` / Sichten als Live-Weg (bleibt Rückspiel-Werkzeug) |
| — | `api/local_model.py`, `agent.ai_provider: lokal` (nie gebaute lokale Ebene, E-313) |

**Folge:** Die LLM-Schicht wird im Neubau **neu geschnitten** — schmal (Leser, Erklärer, ggf. Ensemble), nicht als Entscheiderkette. Das spricht für
Neubau dieser Schicht; die Grundsatzfrage E-206 bleibt beim Grundsatz.

## §6 Eingang für R, K und H (E-290)

- **R (Urteil Trichter/REGEL0, E-289 C):** ein LLM-Urteil über REGEL0-Einstiege ist **„–“** (G7-st3, N5); Einordnung kommt nur über Lage-Ereignisse
  (Ereignisroute) und Stufe C.
- **K:** die M-Zeilen sind Kandidaten mit Zielzelle — L2 → Risiko/Führung laufender Hebel (E-284/E-285) und Ereignisroute (E-283); L1 → Makro-Wechsel
  (E-280); L3 → Termin-Regel (E-285, E-287); Kumulations-Erkennung → K-1. Dazu die K-Zeilen aus §3.1 und §3.2. **Signale bleiben das Ziel**
  (W-I, Nutzer 24.11.): jede M-Zeile muss auf eine Signal-Zelle zielen, sonst ist sie nur Aufbereitung.
- **H:** Architekturrolle der Schicht: Leser vor der Messung, Erklärer nach der Messung, **nicht in der Auslösung, solange keine Prüfung trägt**
  (die Grundsatzfrage E-289 C bleibt offen); Kombinierer und Bayes-Rechenweg (§3.2)
  als Bauarten.

## §7 Nicht hier entschieden

- „Einordnen oder auslösen“ und ob der Prüfblock-Ersatz später selbst bewertet (E-289 C) — P3, nach tragender Messung.
- Bauweise und Modellwahl je Rolle — P3, nach Kontingent- und Bedingungsprüfung.
- Weg der Klärung der Gemini-Bedingungen (E-201).
- U4/U7 aus G7 — bleiben offen vermerkt (E-194).
- GDELT-Urteil (G8b).
- Bruch-Wächter als Ereignis (F-L14, Nachtrag M/F) — P3, nach Messung von Schwelle und Selbsttest.

---

## §8 Alle Indikatoren und Abhängigkeiten? — Lückenanalyse und das Nicht-Zählbare (18.12.2026, nach E-303)

**Nutzer 18.12.:** *„denke hier ist luft nach oben hast du eigentlich alle relevanten Indikatoren für das dashboard und die Abhängigkeiten
identifiziert?“* — und: *„wir reden von unmengen an Indikatoren und komplexen zusammenhängen. Ein beispiel china kauft laufend gold aber der Preis
fällt, weil diese gerade ein eigenes system aufbauen, so etwas kannst du nicht zählen oder in einen algorithmus bringen.“*

**Ehrliche Antwort:** Nein — bisher nur gegen die eigenen Festlegungen (N, M, F, O) geprüft, nie gegen eine unabhängige Referenz. Das ist jetzt
nachgeholt: Bestandsinventar (≈ 75 Größen, 22 Wirkungsketten, mit Fundstellen; Inventar nicht in dieses Dokument übernommen — die Größen stehen
in M §2–§9, F §11, O §4) gegen eine Referenzmenge aus Notenbank-, BIS-, IWF- und
begutachteter Literatur (≈ 50 Größen, 10 Ketten) sowie eine Recherche zum Nicht-Zählbaren (Narrative, Strukturbrüche, LLM). Quellen und Gütestufen
stehen in §8.6.

### 8.1 Was die Literatur zu den Zusammenhängen sagt

- **Fast alle Ketten Makro → Krypto sind nur gemischt belegt und regimeabhängig** (Geldpolitik: Bundesbank DP 41/2021 gegen NY-Fed SR 1052;
  Liquidität/M2: nur Branchenstudien (X), Bruch ab Ende 2025; Dollar: Korrelation ≈ −0,16 monatlich 2017–2026, regimeabhängig (X); Realzins: Gold
  seit 2022 gebrochen). Das deckt sich mit den eigenen Messungen: Makrokanäle K1–K9 → BTC 0 von 60 (E-104), kein Makrokanal läuft den BTC-Wenden
  voraus (E-135/E-141). Belegt sind
  nur: Gleichlauf mit Aktien seit 2020 (IWF, 0,01 → 0,36), **hoher Hebel/Carry vor Crashs** (BIS WP 1087), Krypto-Momentum und Aufmerksamkeit
  (Liu/Tsyvinski, RFS 2021), JPY-Carry-Abbau als Einzelereignis (BIS Bulletin 90).
- **Zusammenhänge brechen nachweislich** — dein Beispiel ist genau so ein Fall, und das Projekt hat diesen Bruch selbst gesehen (E-106, M:35): Gold lief 2008–2022 gegen den Realzins, seit dem Ukraine-Krieg ist
  das aufgehoben; Notenbanken stellen > 20 % der Nachfrage, ein Teil der Käufe ist **nicht gemeldet und nur geschätzt** (EZB IRE-Kasten 06/2025,
  Banque de France 09/2024). Laut WGC (Praxis, nur Suchauszug) ist die Nachfrage der Notenbanken preissensitiv — dann wäre „kaufen, Preis fällt“ kein Widerspruch
  (Lesart).
  *Die konkrete Ursache „eigenes System“ ist in den gefundenen Quellen nicht belegt — genau das ist der Fall für eine Hypothese, nicht für eine Regel.*
- **Text und Narrative tragen Information über die Zahlen hinaus** (begutachtet: Bybee/Kelly/Manela/Xiu JF 2024, Larsen/Thorsrud 2019, Andre u. a.
  ReStud 2026; BIS WP 1294 mit LLM) — am stärksten als **Index auf Aggregatebene**, nicht als Einzelsignal.
- **Ein LLM erklärt Bewegungen nachträglich sehr gut** (Kelly/Su/Zhang 2026, Preprint: 30–40 % der Renditen) — **das ist die Gefahr**: eine plausible Erklärung
  hinterher beweist nichts. LLM-Begründungen können den wahren Treiber verschweigen (Turpin u. a., NeurIPS 2023); als Makro-Gutachter ist ein LLM zu
  optimistisch und streut zu wenig (IWF WP 2026/035: *„not a substitute for expert judgment“*). Dass ein LLM Brüche **früher** erkennt, ist nur ein
  Preprint; Kausalgraphen aus Text sind Methodenbau ohne Handelsnachweis.
- **Methodisch begründet (nicht als Ganzes belegt — zur LLM-Bruchdeutung gibt es nur einen Preprint): Statistik findet den Bruch → LLM deutet und
  schlägt Ursachen vor → die Hypothese wird vor dem Ausgang festgeschrieben und später geprüft** (Brier, Ablation, Modell vor dem Prüfzeitraum,
  Namen anonymisiert — die Bausteine sind einzeln belegt, eine Arbeit mit allen zusammen gibt es nicht).

### 8.2 Lückenliste (Bestand gegen Referenz)

**Umfang:** taxativ über die Referenzmenge; Lücken, die M schon führt, werden **nicht wiederholt** — Immobilien und Leitreihe China (M:1547, M:612),
Gas Fassung 2 (M:702), Fiskal/QRA/EMBI (M §9.3), Hacks/MiCA/Börsenausfälle (F:603). Bezeichnungen: **F-L1–L13** = Ereignisse (F §11),
**P3-L1–L7** = Messungen dieses Dokuments.

| # | Lücke | Referenz / Beleg | freie Quelle | Einordnung |
|---|---|---|---|---|
| G1 | **Unsicherheits-Textindizes** EPU (USA täglich; EU, UK, JP, CN, global monatlich), GPR (täglich, je Land), TPU (Zölle); dazu GSCPI (Lieferketten) und CPB-Welthandel (beide M:207 „schließbar, nicht geladen“) | begutachtet (QJE 2016, AER 2022, JME 2020); Krypto gemischt | policyuncertainty.com, FRED `USEPUINDXD`, matteoiacoviello.com | **Zuordnung nach der Lückenregel M** (M:207 nennt sie, §9.3 ordnet sie nicht zu) — fertige Text→Struktur-Messung **ohne eigenes LLM**, Vergleichsarm für P3-L2; deckt Politik/Zölle/Geopolitik je Region, die in M nur „Herkunft eines Schocks“ sind |
| G2 | **Stressindizes** außer NFCI: STLFSI4, OFR FSI (täglich, US/übrige Industrieländer/Schwellenländer), EZB CISS (auch US, CN), Excess Bond Premium | Notenbanken; EBP begutachtet (AER 2012) | FRED, financialresearch.gov, EZB-Portal | CISS steht schon als Bau (M:1539), STLFSI4 genannt (M:197, M:1010); **neu** OFR FSI und EBP — schließt „Kredit/Stress außerhalb der USA“ (M-Nachtrag aus F) zum Teil; Quelle für F-L4 ohne Yahoo |
| G3 | **Geldmarktstress** SOFR − IORB, Swaplinien | Praxis/Notenbank | FRED `SOFR`, `IORB`, `SWPT` | SOFR, WRESBAL, RPONTSYD stehen schon als Bau (M:1548); **neu** IORB und Swaplinien |
| G4 | **Krypto-Hebelstand als Anzeige:** Funding/Basis, Open Interest, Liquidationen | ein Notenbank-Arbeitspapier (N: BIS WP 1087, hohe Carry vor Crashs); eigener Bestand: `funding` trägt als Beitrag, `funding_extrem` nicht (REGISTER_Kandidaten) | Börsen-APIs (Liquidationen nur live, Historie kostenpflichtig) | **Anzeige** im Reiter Märkte/Hebel, **nicht** in der Lage-Kachel (F:606, Tageszustand → K); Liquidationen mitschreiben wäre Bau P3 |
| G5 | **Aufmerksamkeit/Momentum** (Suchvolumen) | **belegt** (RFS 2021, Stichprobe vor 2020) | Google Trends (Bedingungen prüfen) | **K-Kandidat** (kein Lagebegriff) |
| G6 | **Notenbank-Goldkäufe, Reservewährungsanteile** (dein Beispiel) | EZB/BdF | WGC (Nutzung eingeschränkt), IMF COFER (quartalsweise, freiwillig gemeldet) | **Information** für die Lage Edelmetalle/Multiasset; Nachlauf 2 Monate bis Quartale, Revisionen — kein Auslöser |
| G7 | **Yen-Carry** USDJPY + CFTC-Positionierung | Einzelereignis belegt | FRED `DEXJPUS`, CFTC | steht schon als Bau (M:1550) — bleibt |
| G8 | **Spot-ETF-Flüsse** | gemischt (Fluss folgt eher dem Kurs) | Farside ohne API (Bedingungen prüfen) | M-Nachtrag aus F, Quelle offen |
| G9 | **Bruch-Wächter für Zusammenhänge** (vorhanden ist nur der Kann-Zusatz „Kopplung BTC–Nasdaq“, keine Wechselregel, F:604, Leistungsliste:191) | Bruchtests begutachtet (Bai/Perron datiert im Nachhinein; Echtzeit braucht laufende Überwachung, z. B. CUSUM); eigener Befund Gold/Realzins (E-106) | aus vorhandenen Reihen | **Ausweitung des Kann-Zusatzes, Information**, §8.3 |
| G10 | **Nur proprietär — bleibt Lücke:** DXY (Ersatz Broad Dollar), MOVE, Cross-Currency-Basis, PMI/LEI, Fed-Funds-Futures, Liquidationshistorie; HY-Aufschlag nur 3 Jahre | — | — | Anzeige „Lücke“ (E-265 P5); Ersatz wo genannt |
| G11 | **Intern blockiert:** Yahoo ROT → F-L4 (Schock) und F-L7 (Risikoappetit) haben im Betrieb keine erlaubte Quelle; Aktien-Leitreihen still seit 27.11. | — | G2 als Ersatz für Stress; USA über FRED `SP500`/`NASDAQCOM` (Rechte prüfen); **regionale Leitreihen (EZU, EWJ, EEM) ersetzt FRED nicht** — offen | **Bau P3**, Vorbedingung für F-L4/F-L7 |
| G12 | **Dashboard-Abgleich O:** K1–K9 (Rücken-/Gegenwind), Rezessionsampel, Reifegrad, Geld, Öl, DVOL (teils im Kann-Zusatz Volatilität), Laufzeitprämie, HY-Aufschlag laufen heute auf der Statusseite, sind in O §4.6 nicht zugeordnet | Umbau-Regel „prüfen was fehlt“ | vorhanden | **O-Nachtrag**: zuordnen, nichts fällt weg |
| G13 | **Dreifache Bezeichnung** L1–L7 (Lagebild `makro_lage.py`), L1–L13 (Ereignisse, F §11), L1–L7 (Messungen IK) | — | — | in diesem Dokument ab §8 als F-L / P3-L geführt; im Bau umbenennen |
| G14 | **Farbe der Rezessionsampel** (Rot ohne Band) gegen E-294 | — | — | folgt aus E-294: Grau/neutral, bis ein Befund mit Band vorliegt |
| G15 | **Wirkungsketten (a)–(f) alle ungeprüft**; Literatur meist „gemischt“ | §8.1 | — | bleiben **Information mit Kennung „Lesart“**; Prüfung über K (Ereignisstudie) — und ihr Bruch über G9 |
| G16 | **On-Chain** über MVRV hinaus (realisierter Verlust, Supply in Loss, Börsenreserven, Hashprice) | unbelegt (nur Anbieterstudien); MVRV läuft schon in der q-Bodenzone | Coin Metrics Community (teilweise), sonst kostenpflichtig | Information, soweit frei; K-Kandidat; Rest bleibt Lücke |
| G17 | **Sammelzeile China** (dein Beispiel) | — | G1 (EPU China), G2 (CISS China), G6 (Goldkäufe) decken einen Teil | Kredit/TSF, Immobilien, Leitreihe, PBoC-Bilanz bleiben Lücke laut M (M:814–817, M:1366, M:1547) |

### 8.3 Drei Schichten: was zählbar ist und was nicht

| Schicht | Frage | Wer | Stufe |
|---|---|---|---|
| **1 Zählbar: Zustand** | Wo stehen Zinsen, Liquidität, Stress, Phase …? | Rechnung (M, F) | Information + Bewertung aus Messung |
| **2 Zählbar: dass ein Zusammenhang bricht** | Läuft, was sonst gemeinsam läuft, gerade anders? (Gold gegen Realzins, BTC gegen Nasdaq, Dollar gegen Risiko …) | **Bruch-Wächter** (G9): rollierender Gleichlauf gegen seinen eigenen Normalbereich, Bruchtest; deterministisch | Information („Zusammenhang X weicht seit … ab“); Ereignis erst als F-L14-Nachtrag nach Messung |
| **3 Nicht zählbar: warum** | Was steckt dahinter, und was hieße das je Strategie? | **Zusammenhangs-Analyst** (LLM): liest Quellen, nennt 2–4 Ursachen-Hypothesen mit Quelle je Aussage, dafür und dagegen, und je Hypothese ein **prüfbares Folgeereignis aus vorab festgelegten Ereignisklassen** („wenn H1 stimmt, dann bis … Z“) | „Einordnung (ungeprüft)“ — **mit Zeitstempel festgeschrieben, bevor der Ausgang bekannt ist**; keine Wahrscheinlichkeit, bevor P3-L7 trägt |

**Bruch-Wächter (Schicht 2) — Grenzen:** sein „Normalbereich“ ist eine Schwelle und kommt aus einer Messung in P3; weil viele Paare zugleich
überwacht werden, braucht er **vor dem ersten Blick einen Selbsttest mit Fehlalarmquote**; laufende Überwachung schlägt spät an und hat
Fehlalarme. Anzeige ohne Wertungsfarbe (E-294). Bis dahin ist er Information, kein Ereignis — ein Ereignis wäre ein F-L14 und damit ein Nachtrag
zu M und F.

**Warum diese Trennung:** Schicht 2 schützt vor dem in der Literatur beschriebenen Fehler — das LLM erfindet keinen Bruch, es erklärt einen gemessenen. Schicht 3
liefert genau das, was du beschreibst (Einordnung des Nicht-Zählbaren), ohne dass eine Erzählung ein Signal auslöst. Das Festschreiben vor dem
Ausgang ist der methodisch begründete Schutz (Bausteine einzeln belegt) gegen die nachträgliche Plausibilität.

### 8.4 Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. **G1 und die neuen Teile von G2/G3** (OFR FSI, EBP, IORB, Swaplinien) werden nach der Lückenregel M zugeordnet, G3/G7 bleiben Bau wie in M §9.3; vor jedem automatischen Abruf robots.txt und Bedingungen (stehende Regel);
   Bewertung nur über K. Sie füllen Lücken, die M selbst offen ausweist (Politik je Region, Stress außerhalb der USA, L4 ohne Yahoo).
2. **G4, G12** gehen als **O-Nachtrag** ins Dashboard (Anzeige, keine Auslösung); **G5, G16** als K-Kandidat; **G6, G8** als Information mit Quellenvorbehalt.
3. **G9 Bruch-Wächter** als **Information** = Ausweitung des bestehenden Kann-Zusatzes „Kopplung BTC–Nasdaq“ auf die Wirkungsketten aus M (a)–(f)
   und §8.1 (Paare aus dem Bestand, nicht aus Vorlieben). Ob er je zum Ereignis wird, entscheidet eine Messung in P3 (Schwelle, Selbsttest) — dann
   als Nachtrag zu M/F.
4. **G13, G14** folgen aus Bestand und E-294.
5. **Die Anzahl bleibt beherrschbar:** Das Dashboard zeigt nicht alle Reihen gleichrangig, sondern **Zustände und Änderungen** (E-288/E-289); die
   Einzelreihen liegen eine Ebene tiefer. „Unmengen an Indikatoren“ heißt für die Anzeige: Verdichtung nach Wirkung, nicht Vollständigkeit auf
   der ersten Seite.

### 8.5 Deine Entscheidung IK-5 — der Zusammenhangs-Analyst ✔ **Z-a (E-304, 18.12.)**

⚠️ **Nachtrag E-313:** Ein LLM braucht jetzt vorher einen Nutzen, das Urteil über den Analysten entsteht aber erst aus seinem Archiv. Ob er ab P3-Start still
mitschreibt (ohne Anzeige) oder nicht anläuft, wird beim P3-Start eigens vorgelegt.

⚠️ **Eine neue Leistung:** O §4.6 Nr. 7 und E-187 C erlauben dem LLM bisher Verdichtung, Ordnung, Änderungen und Gegenargument. Ursachen-Hypothesen
mit Folgeereignis gehen darüber hinaus — **Z-a und Z-b sind ein Nachtrag zu N/O** (wie IK-4). Das Folgeereignis ist eine bedingte Aussage über die
Zukunft; mit E-187 verträglich nur, weil es **festgeschrieben und geprüft, aber nicht als Bewertung gezeigt** wird, bevor P3-L7 trägt.

**Machbarkeit (Vorzählung, geschätzt):** P3-L7 misst **vorwärts ab P3-Start** (kein Rückspiel — die Ursachen sind danach bekannt). Block = eine
Bruch-Episode (ihre 2–4 Hypothesen hängen zusammen). Geschätzt **5–10 Episoden je Jahr** (6–10 überwachte Paare aus den Wirkungsketten, je
höchstens etwa ein Bruch je Jahr) → 20 Blöcke nach **etwa 2–4 Jahren**, bei weniger Brüchen länger; bis dahin nach E-265 *„ungemessen — nicht
auflösbar bis …“*. Kontingent: gering (Brüche sind selten; je Episode ein Lauf mit wenigen Ziehungen).

| Option | Auswirkung |
|---|---|
| **Z-a mit Prüfpflicht** *(Empfehlung)* ✔ **gewählt** | Schicht 3 als Stufe C; jede Hypothese mit Folgeereignis aus **vorab festgelegten Ereignisklassen** wird festgeschrieben; P3-L7 = **Trefferquote** gegen die Basisrate der Klasse (ohne IK-2) bzw. Brier (wenn IK-2 = ja). Das Archiv wächst ab dem ersten Tag; ein Urteil gibt es realistisch erst nach 2–4 Jahren. **Nachteile:** Bau (Ereignisklassen, Archiv, Auswertung), Kontingent, Gefahr des Übervertrauens trotz Kennung. **Erweitert den Messplan aus E-303** um P3-L7; Zielzelle: Einordnung je Strategie nach E-288 → Führung laufender Hebel (E-284) und Spot-Einordnung |
| Z-b nur Einordnung | Wie Z-a festgeschrieben, aber **ohne Auswertung in P3**. Weniger Bau; die Einordnung bleibt „ungeprüft“, eine Auswertung ist später aus dem Archiv nachholbar |
| Z-c kein Analyst | Nur Schicht 2: das Dashboard zeigt den Bruch, das Warum bleibt bei dir. Kein Nachtrag zu N/O, kein Kontingent, keine Halluzinationsgefahr — die Einordnung, die du vermisst, fehlt |

**Empfehlung Z-a, weil:** dein Hinweis genau die Einordnung des Nicht-Zählbaren verlangt, und eine Einordnung ohne Festschreiben und Auswertung
nie zeigen kann, ob sie mehr weiß als der Zufall — die lange Dauer spricht für einen frühen Start, nicht dagegen.

**Abhängigkeiten:** das **Maß** von P3-L7 hängt an IK-2 (Trefferquote oder Brier), die Wahl selbst nicht; Modell und Bedingungen (IK-3),
Nachrichtenquelle (GDELT-Urteil G8b), Kontingent — beim Bau.

### 8.6 Quellen (Webrecherche 18.12., nur Abstracts/Auszüge gelesen; B begutachtet · N Notenbank/IWF/BIS · P Preprint · X Praxis)

- Gold/Notenbanken: WGC Zentralbankstatistik und Outlook (X, nur Auszug, „preissensitiv“) https://www.gold.org/goldhub/data/monthly-central-bank-statistics ·
  „> 20 % der Nachfrage“ aus dem EZB-Kasten · Bruch Gold/Realzins: EZB IRE-Kasten 06/2025 (N) https://ecb.europa.eu/press/other-publications/ire/focus/html/ecb.irebox202506_01~f93400a4aa.en.html ·
  Banque de France Eco Notepad 365 (N) https://www.banque-france.fr/en/publications-and-statistics/publications/how-can-we-account-increase-price-gold
- Narrative/Text: Bybee u. a. JF 2024 (B) https://www.nber.org/papers/w29344 · Larsen/Thorsrud JoE 2019 (B) · Andre u. a. ReStud 2026 (B) ·
  BIS WP 1294 (N) https://www.bis.org/publ/work1294.htm · Gegenbefund Gueta u. a. NAACL Findings 2025 (B, marginal)
- LLM erklärt nachträglich: Kelly/Su/Zhang NBER WP 35885 (P) https://econpapers.repec.org/RePEc:nbr:nberwo:35885 · Turpin u. a. NeurIPS 2023 (B)
  https://arxiv.org/abs/2305.04388 · IWF WP 2026/035 (N) · Fed FEDS 2025-044 (N, Vorgriff/Revisionen) · ForecastBench ICLR 2025 (B)
- Brüche: Bai/Perron 1998 (B) · Ang/Timmermann 2012 (B) · Pesaran/Timmermann 2007 (B) · LLM-Bruchdeutung arXiv 2605.30363 (P)
- Makro → Krypto: Dollar ≈ −0,16 (X) https://cryptoslate.com/does-a-weaker-dollar-drive-bitcoin-price-now/ · M2-Bruch (X)
  https://www.cfbenchmarks.com/blog/the-m2-bitcoin-relationship-what-the-data-actually-shows · IWF GFS-Note 2022 (N) · BIS WP 1087 (N) https://www.bis.org/publ/work1087.htm · Liu/Tsyvinski RFS 2021 (B) · BIS Bulletin 90 (N) ·
  Bundesbank DP 41/2021 (N) · NY Fed SR 1052 (N) · Griffin/Shams JF 2020 (B)
- Indizes: EPU https://www.policyuncertainty.com · GPR/TPU https://www.matteoiacoviello.com/gpr.htm · OFR FSI https://financialresearch.gov/financial-stress-index ·
  EZB CISS https://data.ecb.europa.eu/data/datasets/CISS · HY-Aufschlag auf FRED nur 3 Jahre (Lizenz ICE, seit 04/2026)
- Datengrundlagen Gold/Reserven: WGC Zentralbankstatistik (Nutzung eingeschränkt) · IMF COFER — Bedingungen nicht geprüft


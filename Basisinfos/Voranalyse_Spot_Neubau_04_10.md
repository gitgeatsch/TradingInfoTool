# Voranalyse Spot-Neubau — die Grundlage aus fachlicher und technischer Sicht

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**04.10.2026** · E-54, Plan Hebel **O23** (dazu O14, O19, O24) · Nutzer: *„Ich würde gerne den Spot-Ast neu umbauen, analog dem Hebelablauf“* — *„vorerst nur eine Voranalyse und Analyse, damit wir die Grundlage aus fachlicher und technischer Sicht haben“*.

> ▶ **05.10.2026: M-0 Machbarkeit gestartet, parallel zum Hebel und sauber getrennt (E-59, §7).** Vorher:
> ⏸⏸ **ANGEHALTEN am 04.10.2026 (Nutzer, E-55):** *„So, wir machen nun Halt bei Spot. Notiere alles bisher Vorgeschlagene in den jeweiligen Dokumentationen und im Plan, mit dem Hinweis, dass eine Totalüberarbeitung, die Machbarkeit und die offenen Punkte behandelt werden müssen. Zuerst kümmern wir uns darum, dass die Hebelfunktion – E-Mails und LLM – sauber funktioniert.“*
> Damit gilt: Alles hier Vorgeschlagene (S-a bis S-d, Messreihe M-1 bis M-5, die Nebenbefunde) ist **notiert, nicht abgestimmt**.
> Vor einer Wiederaufnahme sind drei Dinge zu behandeln: **(1) Totalüberarbeitung** – der Spot-Ast wird nicht ausgebessert, sondern
> neu gedacht (Ist-Kette §1 zeigt: das Urteil liegt beim LLM, die Regel fehlt). **(2) Machbarkeit** – ob ein Spot-Pfad mit unseren
> Daten überhaupt nachweisbar trägt (§2.2: das *Ob* entscheidet, §4.3: auf 90 Tagen nur ~11 unabhängige Fenster und 2–4
> Regimewechsel ab 2024). **(3) Die offenen Punkte** – §5 und die Liste in Plan O23.
>
> **Rahmen:** nur lesend. Keine Betriebsänderung, NB-Daten nur als Kopie (`nb_0310.db`, Sicherung 03.10. 05:20), Standard-DB `mode=ro`. Die alte Spot-Kette läuft **unverändert** weiter; wann ihre LLM-Aufrufe gestoppt werden, regelt O24. Belege: `Basisinfos/Spot_Voranalyse_04_10/`.

---

## 0. Zwischenfazit zum Ziel — vorab

| | |
|---|---|
| **Ziel** | je Asset eine neutrale, begründete Aussage über das **Potential** — für Spot auf **längerem** Horizont (Nutzer: *Hebel kurzfristig, Spot längerfristig*) |
| **Was die alte Kette tut** | Das **LLM** (Rolle BC) entscheidet KAUFEN/NACHKAUFEN, gestützt auf einen Faktentext, der den Bestand *im Plus/Minus* nennt. Ein deterministisches Potential aus `funding` und `turnover` (Altbestand H20) lässt durch oder sperrt. **Eine Regel für NACHKAUFEN gibt es nicht** (§1) |
| **Was gemessen ist (§2)** | Die Live-Signale (Juli bis Oktober 2026) wählen den Zeitpunkt **nicht besser als Zufall** (gegen dieselben Assets zur selben Stunde +0,4 %, null eingeschlossen). Die Kaufregel *unter dem 200-Tage-Schnitt* hat 2025 und 2026 in **73–74 %** der Fälle weiter verloren (−23 % bzw. −17 % in 90 Tagen) und keinen Boden gefunden. **Deine Beobachtung vom 25.09. ist damit gemessen** |
| ⭐ **Der Kern** | Das Problem ist nicht, **welches** Asset gekauft wird, sondern **ob**. 2025/26 hat **jeder** Kauf verloren, auch ein zufälliger (−17 % bis −27 % in 90 Tagen). Gegen die anderen Assets ist die Auswahl fast Zufall. Ein Spot-Neubau, der die **Frage nach dem Ob** nicht beantwortet oder ausdrücklich dir überlässt, wiederholt den Fehler |
| **Was NICHT folgt** | Dass Spot unmöglich ist. 2024 trug *unter dem Schnitt* (+2,4 %, bei −30 % sogar +20 % in 90 Tagen). Es ist **regimeabhängig** — genau das, was 2.598/2.599 für den Hebel gemessen haben |

---

## 1. V-1 Ist-Kette Spot — wer rechnet, urteilt, schreibt, liest

**Takt:** Job `hebel_screening` (Name historisch), alle 15 min → `fuehre_umlauf` → je Gruppe `fuehre_bereich` → `rollen_lauf.fuehre_lauf` (`scheduler/background.py:4352`, `scheduler/rollen_job.py:402/447`, `agent/rollen_lauf.py:275`). Alle fünf Gruppen sind umgestellt (`config.yaml` `rollen_kette.aktiv_fuer`, `betriebsart: scharf`); der alte Budget-Allocator ist aus.

**Ein Spot-Signal entsteht so** (`rollen_lauf._ein_asset`, :1284; Trichter `rollen_gate.py:67`):

| Stufe | wer | was |
|---|---|---|
| Fakten, Schalter, Anlass | deterministisch | `rollen_eingabe.baue_fall`, Nutzerschalter, gleicher Fakten-Fingerabdruck sperrt |
| Auswahl | deterministisch | `auswahl.waehle` k = 2 nach 250-Tage-Entwicklung; **Bestand kommt immer durch** |
| Terminmarkt, Cooldown | deterministisch | `oi_fuenftel ≥ 4` sperrt (nur ohne Bestand), Cooldown je Strategie (Krypto 12 h) |
| Lagebild | **LLM Rolle A** | höchstens alle 3 h |
| ⭐ **Urteil** | **LLM Rolle BC** | KAUFEN / NACHKAUFEN / REDUZIEREN / VERKAUFEN / NICHTS_TUN (`rolle_trader.py:158`) |
| Geometrie | deterministisch | Stop ≥ 2,0 ATR, Verlustanteil 6 %, Beträge, Töpfe |
| Entscheider („Stufe 11“) | deterministisch | `potential.rechne` → `wahrscheinlichkeit`: Basisrate + Zuschlag aus **funding**- und **turnover**-Fünftel (`wahrscheinlichkeit.py:406/454`), Schwelle 0,060 R; `schnitt` trägt nichts bei |
| Gegenprüfung | **LLM Rolle G** (Z.ai) | nur Terminmarkt-Positionierung, nachgelagert |
| Mail | | Einstiegsmail je Signal; Verkäufe in die **Sammelmail** je Lauf |

⚠️ **NACHKAUFEN entscheidet allein das LLM** — anhand des Satzes *„X ist im Bestand … im Plus/Minus (…%)“* (`lagebeschreibung.py:107`). Das ist **Regel 4** (*ein Fakt ist keine Begründung*) in der Form, die wir verboten haben. Danach gilt dieselbe Potentialschwelle wie für KAUFEN, aber Auswahl- und Terminmarktsperre entfallen beim Bestand.

**Akkumulation:** Zellen `einstieg` und `akkumulation` für die DCA-Assets (BTC/ETH/SOL) existieren. Die Akkumulationszelle fällt immer an `lage_gesperrt` (kein Beitrag mit `strategien=("akkumulation",)`), die taktische Zelle an der Geometrie (kein Hebel, seit S7-4 immer). **Ergebnis: null Akkumulations-Kaufsignale** (wie 2.540). ⚠️ Möglicher Doppelverbuchungsfehler: beide Zellen können denselben VERKAUFEN-Befund zweimal in die Sammelmail geben (aus dem Code, nicht nachgewiesen).

**Bestand und Führung:**

| | Takt | |
|---|---|---|
| Verkaufs-/Bestands-Sammelmail | je Lauf (15 min) | `verkaufsrechnung.sammel_mail`, innerhalb der Kette |
| Hebelführung **echter** Positionen | je Lauf | `hebelfuehrung.sammel_mail`, **innerhalb der Kette** (`rollen_lauf.py:981`) |
| Stop-Nachzieh-Sammelmail | 07:15 | `ausstiegs_job`, **unabhängig** von der Kette; Trailing +1,0 R / 1,0 R (Altbestand 04.08.). ⚠️ zieht auch für **Spot** Stops nach, obwohl *Spot hat keinen Stop* entschieden ist (`verkaufsrechnung.py:27`) — Teil von O19 |
| Backward-Tracking | 06:00 | Ausgänge in `signals`/`hebel_signals` |

**LLM:** Rolle A und BC über die Kette gemini-3.1 → **gemini-3.5** → OpenRouter → Groq (`rollen_job.py:206`), Wechsel bei 90 %. Rolle G über Z.ai. **Der REGEL0-Prüfblock nutzt denselben Client auf gemini-3.5** — beide teilen den Topf, sobald 3.1 erschöpft ist (O24).

**Der Schalter `spot_kette_angehalten` (R-4)** wird **je Umlauf** gelesen, wirkt also ab dem nächsten 15-min-Takt. Er hält an: Rollen A/BC/G aller Gruppen, Einstiegs- und Verkaufs-Sammelmails, **auch die Hebelführungs-Mail echter Hebelpositionen**. Er hält **nicht** an: Bitpanda-Abgleich, Stop-Nachzieh-Mail 07:15, Backward-Tracking, Marktscan-Mails, REGEL0 samt Prüfblock.

⚠️⚠️ **Für eine spätere Stilllegung:** Die REGEL0 hängt am Code der Kette — `regel0_llm` importiert `rollen_eingabe`, `lagebeschreibung`, `marktlage`, `gegenpruefer_rollen` (`agent/regel0_llm.py:155/235/373`). **Wer diese Module stilllegt, bricht die REGEL0.** Tabellen, die nur die Kette schreibt und nur Diagnose liest: `lagebilder`, `gate_durchlaessigkeit`, `zellen_lauf`, `auswahl_schatten`, `anlass_beobachtung`, `vorfilter_schatten`. `signals` hat viele Leser (UI-Tabs, Hebel-Tab, 07:15-Job, Trefferbilanz, Töpfe, Diagnose).

---

## 2. V-2 Kauft Spot in den Verlust nach? — gemessen

### 2.1 Die Live-Signale (`v2_nachkauf_messen.py`, Beleg `.txt`)

868 Kaufsignale (KAUFEN, NACHKAUFEN, ERÖFFNEN; Krypto; erstes je Symbol, Aktion und Tag) an 40 Assets, **14.07. bis 03.10.2026** — ältere Spot-Signale gibt es nicht. Einstieg zum Schlusskurs der Folgestunde.

| | 7 Tage | 14 Tage | 28 Tage |
|---|---|---|---|
| roh (Median) | +5,0 % | +5,3 % | +10,9 % |
| ⭐ gegen **dieselben Watchlist-Assets zur selben Stunde** | **+0,4 %** | **+0,4 %** | |
| unabhängig gezählt (Symbol-Wochen) | +0,50 % ± 0,56 (162) | +0,55 % ± 0,84 (144) | |
| Lage im 15-Tage-Bereich (0 Boden; Zufall 0,42) | Median **0,36** | | |

➤ **Kein Nachteil, kein Vorteil.** Die Rohwerte kommen aus dem steigenden Markt August/September. NACHKAUFEN liegt bei 0,39 — praktisch Zufall. ⚠️ Ein Regime, drei Monate: das sagt nichts über einen fallenden Markt.

### 2.2 Das Rückspiel *unter dem 200-Tage-Schnitt* 2024–2026 (`v2b_unter_schnitt_rueckspiel.py`)

Die Messbasis (116 Assets, eingestellte eingeschlossen), Tageskurse, ohne LLM. *unter dem Schnitt* ist das Akkumulationsmaß (`schnitt`/`UNTER_SMA`) und die einzige deterministische „Nachkauf“-Regel im Haus.

| Kauf, 90 Tage danach | 2024 | 2025 | 2026 |
|---|---|---|---|
| **jeder Tag** (Zufallskauf) | −11,6 %, 61 % im Minus | **−27,2 %, 77 %** | **−17,0 %, 73 %** |
| **unter dem Schnitt** | +2,4 %, 48 % | **−23,2 %, 74 %** | **−16,5 %, 73 %** |
| **30 % darunter** | +20,4 %, 30 % | −17,8 %, 69 % | −15,1 %, 70 % |
| **50 % darunter** | +32,1 %, 17 % | −18,0 %, 65 % | −9,1 %, 63 % |
| **30 % darüber** | −32,7 %, 80 % | −46,3 %, 97 % | −25,2 %, 85 % |
| Rang gegen die anderen Assets desselben Tages, *unter* minus *jeder Tag* | 30 T +0,02 · 90 T ±0 | 30 T +0,01 · 90 T ±0 | 30 T +0,01 · 90 T +0,01 |
| Lage (0 = Boden), *unter* gegen *jeder Tag* | 0,32 gegen 0,39 | 0,36 gegen 0,40 | 0,36 gegen 0,37 |

BTC unter dem Schnitt, 90 Tage: 2024 +55 %, **2025 −20 % (64 % im Minus)**, **2026 −10 % (64 %)**.

**Was gemessen ist:**
1. ✔ **Deine Beobachtung trifft zu — absolut.** 2025 und 2026 hat ein Kauf unter dem Schnitt in drei von vier Fällen weiter verloren, auch tief darunter.
2. **Einen Boden findet die Regel nicht.** Die Lage ist kaum tiefer als zufällig.
3. **Gegen die anderen Assets** wählt sie auf 30 Tage etwas besser, auf 90 Tage nicht.
4. ✔ **Die Ausschlussseite hält:** *weit darüber* ist 2025/26 schlechter (2026 Rang 0,31, deutlich). Als **Sperre** trägt der Schnitt, als **Kaufsignal** nicht.
5. ⭐ **Die Frage nach dem Ob entscheidet:** Der Zufallskauf verlor 2025/26 genauso. Das ist das Regime (Faktor 12, 2.598) — und es ist **nicht vorab erkennbar** (2.599).

⚠️ Vorbehalte: Tagesrang auf Asset-Monaten (überlappende 90-Tage-Fenster, der Standardfehler ist eher zu klein). Ab 2024 gemessen (Messfokus). 2026 reicht nur bis Ende Juni (90 Tage vor Datenende). Es ist ein **Rückspiel einer Einzelregel**, nicht der Kette.

---

## 3. V-3 Die Wette — was Spot sein soll

Spot ist **nicht ein** Geschäft, sondern drei Pfade (E-43: gemeinsam prüfen, je Strategie eigener Pfad):

| Pfad | Frage | Horizont | Stand |
|---|---|---|---|
| **S-E Einstieg** | Wann und welches Asset kaufen? | Tage bis Wochen | alte Kette ≈ Zufall (§2.1) |
| **S-A Akkumulation** | Bestand über Monate aufbauen — wann innerhalb? | Monate (H90) | Maß *schnitt* trägt nur als Sperre (§2.2); null Signale im Betrieb |
| **S-B Bestand und Ausstieg** | Halten, reduzieren, verkaufen? | laufend | Trailing Altbestand, Spot-Stop widersprüchlich (O19) |

**Die Frage nach dem Ob liegt quer über allen dreien** und ist die eigentliche Entscheidung (§5, S-b).

Wörtlich der Maßstab vom 23.09.: *„Spot ist als eigenes größeres fachliches Thema zu behandeln. Warum: ohne sinnvolle Strategie als **langfristiges Investment** kommen die Signale ohne Sinn und Ziel (Kauf und Verkauf).“*

---

## 4. V-4 und V-5 Was trägt, was kostet, was ist messbar

### 4.1 Befundlage (Recherche, Fundstellen in REGISTER_* und Befunden)

⚠️ Alle Spot-Messungen vor dem Hebelneubau gelten **nur als Vergleich, nicht als Grundlage** (Nutzer 26.09.). Die Rohgrößen sind frei, die Stufen gesperrt (E-3, E-8).

| Merkmal | Befund | für den Neubau |
|---|---|---|
| **turnover** | H20 +0,0616 R, trägt (2.535/2.537); Akkumulation H90 +0,035 unter Vorbehalt | Kandidat (Querschnitt), **ab 2024 neu messen** |
| **funding** | H20 +0,0246 R, kippt in Saaten; Akkumulation **umgekehrt** (2.287) | Kandidat mit Vorbehalt |
| **schnitt** | Akkumulation +0,047 (Permutation, 2.286), als Sperre +0,040 (2.159); als Einstieg Auswahlartefakt (2.222) | ✔ **Sperre**, bestätigt in §2.2 |
| **oi_aenderung** | ohne gesperrtes Fünftel null (2.576); Akkumulation umgekehrt | Sperre prüfen |
| **REGEL0-Kern als Spot 1x** | Wahl 2024: 72 h +0,218, besser als jeder Hebel (2.690); 2025/26 nur 24 h gemessen (+0,02..+0,03) | ⭐ **L3 nie gemessen** — der billigste Kandidat, die Betriebstechnik steht |
| rsi, momentum, vola u. a. | auf H20 ✖ oder Auswahl | nicht neu aufnehmen ohne Grund |
| ema_abstand, Käuferanteil | nur Hebel | für Spot nie gemessen |

### 4.2 Kosten Bitpanda Spot — **nicht belegt**

Im Umlauf sind 0,30 %, 1,0 % (`_KOSTEN_SPOT_JE_SEITE` im Code), 1,03 % (Median `vsn_fee`, nur 348 von 3.578 Trades) und 1,50 % je Seite (Brokerspread, Betriebssatz). Der Spread ist **nie gemessen**. Bei einem Rohvorteil von wenigen Zehntelprozent entscheidet der Satz über jede Erfolgsmessung. ➤ **Fachlich lösbar:** aus dem echten Bitpanda-Buch (`Notebook_Analysedaten/bitpanda_transaktionen.json`) den Ausführungskurs gegen den Binance-Kurs derselben Stunde halten. Regel 2 bleibt: Kosten nur in der **Erfolgsmessung**, nie in der Bewertung.

### 4.3 Datenlage, Grundgesamtheit, Fallzahl

| | |
|---|---|
| Daten am NB | ✔ Stundenkurse aller Binance-Assets laufend (`regel0_nachlader`), Messbasis-Kopie — für S-E und S-A reicht das (E-35). Funding/turnover am NB nur Symbolliste, Werte live |
| Grundgesamtheit | dieselbe wie die REGEL0 (unverzerrt, eingestellte eingeschlossen, E-30) — nie beiläufig ändern |
| **Fallzahl ab 2024** (unabhängige Fenster je Asset) | 24 h ~1.000 · 72 h ~330 · 20 Tage ~50 · **90 Tage ~11** — und nur **2–4 Regimewechsel** |
| Folge | Auf langen Horizonten ist nur die **Querschnittsfrage** (welches Asset, Tagesrang/Permutation) messbar. Die **Niveaufrage** (überhaupt kaufen?) ist mit unseren Daten **kaum entscheidbar** — das ist ein Fakt über die Daten, kein Urteil |

---

## 5. V-6 Zur Abstimmung — nur was bei dir liegt

Fachlich beantwortet und **keine** Frage an dich: der Horizont wird als **Achse** gemessen (24 h, 72 h, 120 h, 20 Tage, 90 Tage), nicht gesetzt. Gewählt wird auf 2024, bestätigt auf 2025/26 in vier Mengen, gegen die tagestreue Nullwelt, je Asset, mit Spiegel. Gemessen wird mit dem **Tagesrang** statt mit Mitteln (die Mittel sind hier von der rechten Schiefe verzerrt, §2.2). Der Kostensatz wird aus dem Buch **gemessen** (§4.2).

| # | Frage | Vorschlag |
|---|---|---|
| **S-a** | **Was soll Spot für dich sein?** (a) aktiver Spot-Handel über Tage bis Wochen, (b) langfristiger Aufbau (Akkumulation, Halten über Monate, Kaufzeitpunkt innerhalb), (c) beides als getrennte Pfade | **(c), mit (b) als Hauptpfad.** Das entspricht deinem *„langfristiges Investment“* vom 23.09. S-E wird nur über den billigen Kandidaten L3 (REGEL0-Kern ohne Hebel, länger gehalten) geprüft |
| **S-b** | ⭐ **Wer beantwortet das Ob?** (1) Das System versucht, ein Ob zu messen (Regime-Kontext, O10/R). (2) Das System beantwortet nur **welches und wann innerhalb**, und das Regime steht als **Fakt** in der Mail (BTC unter dem Schnitt, Marktbreite …). **Wie viel** investiert ist, entscheidest du | **(2), mit (1) als Messung im Hintergrund.** Begründung: 2.599 (nicht vorab erkennbar), 2–4 Regimewechsel ab 2024, und deine stehende Vorgabe: *„übergeordnete Kräfte nur gewichten — der Nutzer bewertet selbst“*. Ein System, das 2025 automatisch weiter nachgekauft hätte, ist genau der Fehler |
| **S-c** | **Reihenfolge der Messungen** (alle am Desktop, ohne LLM, parallel zu N4) | M-1 Kostensatz aus dem Buch → M-2 **L3** (Kern 1x auf 72 h/120 h/20 T) → M-3 Akkumulation **ab 2024 unter der Norm** (schnitt als Sperre, turnover, funding, Tagesrang) → M-4 Querschnitt Einstieg auf Wochen → M-5 Bestand und Ausstieg (O19, Trailing K-2). Je Messung eine Voranalyse und ein Zwischenfazit |
| **S-d** | **Der Betrieb** | erst nach der Hebel-Umstellung (Schritt 8); bis dahin läuft die alte Kette, ihre LLM-Aufrufe stoppt O24 rechtzeitig. ⚠️ Beim Anhalten steht auch die Hebelführungs-Mail **echter** Positionen still (§1) — vorher in die REGEL0-Seite verlegen oder bewusst hinnehmen |

**Nebenbefunde (nicht Teil des Neubaus, notiert):** Die Stop-Nachzieh-Mail zieht Spot-Stops nach, obwohl Spot keinen Stop hat (O19). Akkumulation kann Verkäufe doppelt buchen (zu prüfen). Der Kommentar in `regel0_betrieb.yaml` *„wirkt nach dem Neustart“* ist ungenau — der Schalter wirkt ab dem nächsten Umlauf.

---

## 6. Belege

| Datei | Inhalt |
|---|---|
| `Spot_Voranalyse_04_10/v2_nachkauf_messen.py` / `.txt` | §2.1, Live-Signale gegen den weiteren Verlauf |
| `Spot_Voranalyse_04_10/v2b_unter_schnitt_rueckspiel.py` / `.txt` | §2.2, Rückspiel 2024–2026. ⚠️ Erste Fassung zählte Lücken als „nicht im Minus“ (pandas 3: `stack()` behält NaN) und maß mit Mitteln, die schon beim Zufallskauf +3 bis +10 % ergaben — beides behoben, die Zahlen oben sind die korrigierten |
| Recherchen V-1 und V-4 | Fundstellen im Text (Datei:Zeile, Befundnummern) |

## 7. M-0 Machbarkeit — Messplan, vorab festgelegt (05.10.2026; E-59)

Nutzer 05.10.: *„Ja, Spot M-0 Machbarkeit parallel starten, aber so, dass beide Themen Spot und Hebel sauber getrennt bleiben und alles dokumentiert, in die Zentraldokumente nachgezogen und in den Hauptplan eingetragen wird.“*

**Frage:** Ist ein Spot-Pfad mit unseren Daten **überhaupt nachweisbar** tragfähig? Das wird entschieden, bevor irgendetwas gebaut wird (Plan O23: Totalüberarbeitung, Machbarkeit, offene Punkte).

### 7.1 Trennung Hebel / Spot (gilt ab jetzt)

| # | Regel | Woran man es sieht |
|---|---|---|
| T-1 | **Dokumente getrennt.** Hebel: `Voranalyse_Schritt7_Betrieb_02_10.md`, Plan O7/O16/O20–O25. Spot: `Voranalyse_Spot_Neubau_04_10.md`, Plan **O23** (dazu O26). Kein Spot-Inhalt im Hebel-Dokument und umgekehrt, nur Querverweise | jede Spot-Zeile hat O23 im Bezug |
| T-2 | **Kein Betriebscode für Spot** (`agent/`, `scheduler/`, `ui/`, `api/`, `importer/`), bis der Hebel freigegeben (Schritt 8) und der Spot-Bau abgestimmt ist. Spot misst nur mit Skripten unter `Basisinfos/Spot_Voranalyse_04_10/` | `git diff` eines Spot-Schritts berührt nur diesen Ordner und die Spot-Doku |
| T-3 | **Getrennte Commits** mit Präfix `Spot M-…:` bzw. `Hebel:` | Commit-Liste |
| T-4 | **Hebel hat Vorrang.** Ein NB-Befund, ein Mailfehler oder eine Kontrolle unterbricht Spot sofort. Vor jedem Spot-Schritt sehe ich die offenen Hebel-Pflichten durch (Arbeitsstand: Abschnitt HEBEL-PFLICHTEN) | Arbeitsstand |
| T-5 | **Spot misst nur am Desktop**, nur lesend gegen die Messbasis. Kein NB-Zugriff, kein LLM-Kontingent (das gehört N4 und dem Live-Block) | Skripte öffnen `mode=ro`, kein Netz |
| T-6 | **Memory getrennt:** Der Arbeitsstand führt einen eigenen Abschnitt SPOT-STRANG neben dem Hebel | Memory |

### 7.2 Die drei Teilfragen und ihre Regeln — VOR der Messung festgelegt

Gemeinsam für alle drei:
- **Urteil ab 2024** (Messfokus); 2022/23 werden nicht gerechnet.
- **Wahl auf 2024, Bestätigung auf 2025 und 2026**, je Jahr getrennt.
- Messbasis 116 Assets, eingestellte eingeschlossen, Tageskurs 23:00 UTC, nur lesend.
- **Mehrfachtesten ausgewiesen:** Die Zahl der Tests und die dabei zu erwartenden Zufallstreffer stehen im Ergebnis.

| | Frage | Maß | **tragfähig, wenn** |
|---|---|---|---|
| **M-0a** Welches (Querschnitt) | Ordnet ein Merkmal, welches Asset in den nächsten 20 bzw. 90 Tagen besser läuft? Kandidaten nur aus Kursen: Abstand zum 200-Tage-Schnitt, Momentum 60 und 250 Tage, rsi 14 Tage, Schwankung 30 Tage, Volumen relativ zu 30 Tagen. Das sind 6 Merkmale × 2 Horizonte = 12 Tests, also ~0,6 Zufallstreffer erwartet | Tagesrang des Ertrags (0 = schlechtestes, 1 = bestes Asset), **oberes minus unteres Fünftel**, gemittelt über Asset-Monate. Nullwelt: das Merkmal je Asset **zirkulär verschoben** (40 Verschübe ≥ 60 Tage) | 2024 über dem 95. Perzentil der Nullwelt **und** 2025 wie 2026 mit gleichem Vorzeichen, mindestens eines davon über dem 95. Perzentil |
| **M-0b** Ob (Niveau) | Sagt ein marktweites Merkmal am Monatsende den Ertrag eines Zufallskaufs im Folgemonat voraus? Kandidaten: BTC-Abstand zum Schnitt, Marktbreite (Anteil der Assets über dem Schnitt), Median-Momentum 60 Tage | Spearman zwischen Merkmal und Median-Ertrag aller Assets der nächsten 30 Tage, nicht überlappende Monate ab 2024 (~32). Nullwelt: Blockverschub | p < 0,05 gegen die Nullwelt **und** dasselbe Vorzeichen in beiden Hälften. ⚠️ Bei ~32 Monaten erkennt die Messung erst Korrelationen ab etwa 0,35; das wird mit ausgewiesen |
| **M-0c** L3 | Trägt der REGEL0-Einstieg **ohne Hebel und länger gehalten** (72 h, 120 h, 20 Tage)? | Einstiege aus der Referenz (`kern48jbz_einstiege_bestand.csv`, 2024–2026), Rang des Ertrags gegen Zufallsstunden derselben Assets im selben Monat | Rang 2024 über dem 95. Perzentil des Zufalls **und** 2025, 2026 gleiches Vorzeichen, mindestens eines über dem 95. Perzentil |

### 7.3 Was aus dem Ergebnis folgt — ebenfalls vorab

| Ergebnis | Folge |
|---|---|
| ein M-0a- **oder** M-0c-Kandidat trägt | Spot ist **machbar als Auswahl** (welches Asset, wann innerhalb). Weiter mit M-1 (Kosten) bis M-5 |
| M-0b trägt nicht | Das *Ob* bleibt bei dir (S-b), wie vorgeschlagen. Das ist kein Abbruchgrund |
| M-0b trägt | eigener Vorschlag zum *Ob*, getrennt zur Abstimmung |
| **nichts** trägt | Spot ist mit unseren Daten **nicht nachweisbar**. Der Spot-Ast schrumpft auf Bestand und Ausstieg (S-B) und deine eigene Investitionsquote; keine Spot-Signale |

### 7.4 Ergebnis M-0 (05.10.2026; Beleg `Spot_Voranalyse_04_10/m0_machbarkeit.py` / `.txt`, Messplan Commit 0e776be)

**Nach dem vorab festgelegten Plan trägt KEIN Kandidat:** Welches nein · Ob nein · L3 nein.

| | Ergebnis |
|---|---|
| **M-0a Welches** | 0 von 12. Abstand zum Schnitt, Momentum 60/250, rsi 14, Volumen relativ: alle in mindestens einem Jahr unter der Nullwelt oder mit wechselndem Vorzeichen |
| **M-0b Ob** | 0 von 3 (BTC-Abstand ρ −0,27, p 0,11; Marktbreite ρ −0,12; Median-Momentum ρ +0,08). Mit ~30 Monaten erst ab ρ ≈ 0,3–0,56 nachweisbar |
| **M-0c L3** | 72 h und 120 h **unter** dem Zufall (Rang 0,488–0,498); 480 h 2025/2026 knapp darüber (0,517 / 0,512 bei N95 0,508), 2024 nicht (0,502 bei N95 0,511) → trägt nicht |

**Folge nach §7.3:** *Spot ist mit unseren Daten als Auswahl nicht nachweisbar.* Der Spot-Ast schrumpft auf Bestand und Ausstieg (S-B) und deine eigene Investitionsquote; keine Spot-Signale. Das *Ob* bleibt bei dir.

⚠️ **Eine Auffälligkeit, ehrlich eingeordnet – niedrige Schwankung:**
- `schwankung30` liegt in **allen drei Jahren und auf 20 wie 90 Tagen am unteren Rand** der Nullwelt. Ruhige Assets liefen im Tagesrang besser als schwankungsreiche (20 T: −0,105 / −0,174 / −0,068; 90 T: −0,212 / −0,191 / −0,067).
- Der Messplan hatte nur den **oberen** Rand als Erfolg festgelegt. Das war eine Schwäche meines Plans: Er war einseitig, ohne dass die Richtung fachlich vorgegeben war.
- **Nachträglich umgedeutet wird es nicht** (Mehrfachtesten).
- Fachlich liegt eine Erklärung nahe: 2024–26 war für Altcoins überwiegend fallend, ruhige Assets fallen weniger und stehen im Rang oben. Das wäre ein **Effekt des Regimes**, kein dauerhafter Vorteil. Das ist zu **messen**, nicht anzunehmen.

**Vorschlag M-0d – Bestätigung, wieder vorab festgelegt** (zur Abstimmung):
1. **Unabhängige Menge:** dieselbe Regel (unteres Schwankungsfünftel minus oberes, Tagesrang, 20/90 T) auf den **~420 Assets außerhalb der Messbasis** (`stundenkurse_alle.db`, ab 2024). Diese Assets hat M-0 nie gesehen.
2. **Spiegel nach Marktrichtung:** getrennt nach Monaten mit steigendem und fallendem Median-Ertrag. Trägt es nur in fallenden Monaten, ist es das Regime, kein Spot-Vorteil.
3. **tragfähig**, wenn auf der unabhängigen Menge 2024, 2025 und 2026 je über der Nullwelt (zweiseitig, Richtung jetzt festgelegt: niedrig besser) **und** in steigenden **wie** fallenden Monaten gleichgerichtet.

### 7.5 Nutzervorgabe 05.10.: Spot neu anlegen – Klima und echte Bodenbildung (E-60)

Nutzer: *„Ok, Spot muss anders angelegt werden. BTC und Altcoins hatten gerade eine Trendwende, d. h. es ist erforderlich, das Wetter bzw. Klima für eine echte Bodenbildung zu erkennen.“*

**Fakt aus der NB-Kopie (05.10. 04:00 UTC):**
- BTC: Tief 30.06. bei 58.600, am 04.10. bei 86.500 (+48 %), 21 % über dem 200-Tage-Schnitt (06.08.: −9 %).
- Anteil der Assets über dem 50-Tage-Schnitt: 22 % (06.08.) → 91 % (21.08.) → 97 % (04.10.).
- Anteil über dem 200-Tage-Schnitt: 11 % → 84 %.
- M-0 hat fast nur die fallende Phase gesehen.

**Vorschlag zur Anlage (zur Abstimmung):**
1. **Klima** (marktweit, Fakten): Marktbreite, BTC gegen Schnitt und Steigung, Breitensprünge, Abstand zum Hoch, Schwankungsregime.
2. **Bodenbildung** (Ereignis): „echter Boden“ vorab und rückblickend festlegen. Dann eine **Ereignisstudie** seit 2021: echte Böden gegen Erholungen im fallenden Markt.
3. **Handlung:** Aufbau (Akkumulation), erst wenn 2 trägt.

**Ehrlich vorab:**
- Nur etwa 4–8 echte Böden seit 2021. Ebene 2 wird deshalb eine **beschreibende Auskunft** („erfüllt seit …; von N Lagen hielten M“), kein statistisch nachgewiesenes Signal (2.599).
- Das *Ob* bleibt beim Nutzer (S-b, *übergeordnete Kräfte nur gewichten*).
- Ein Boden ist erst mit Verzögerung bestätigt.

**Vorher das Bestehende lesen:** 2.599, 2.685 Losfahren, 2.686 Wetter, 2.697 Gegenwind (K_IG), O10 Marktphasen.

**M-0d** (niedrige Schwankung) wird nicht eigens gerechnet. Nach der Wende spricht viel für ein Regime; es geht in Ebene 1 auf.

## 8. Voranalyse Spot: Klima und echte Bodenbildung — antizyklisch über längere Zeiträume (05.10.2026; E-60)

Nutzer 05.10.: *„Ok, wir können langsam mit Spot anfangen. Führe nicht nur interne, sondern auch externe Recherche durch: wie können wir das über längere Zeiträume antizyklisch abbilden?“*

Getrennt vom Hebel (E-59, T-1 bis T-6). Gemessen wird hier noch **nichts**: Das ist die Grundlage zur Abstimmung.

### 8.1 Was im Projekt schon dazu existiert (interne Recherche)

| | Stand |
|---|---|
| Marktzustand, Regime | **nur auf Stundenhorizonten für den Hebel gemessen** (2.598, 2.599 H6/H24; Wetter 2.686 und Gegenwind 2.697 auf 24 h). Auf Wochen bis Monate gibt es nur drei Messungen: Kap. 114 (20/60/120 T, „stumm“), Sentiment 12.7, M-0b. Keine hat etwas nachgewiesen |
| ⭐ Deine Vorgabe 27.08. | *„Fehler ist, Kern-Assets über den Fear zu kaufen – der Markt ist über Monate im Fear. Es muss eine **strukturelle Bodenbildung** sein.“* Dazu `Definition_Boden_gehalten_27_08.md` (*Boden gehalten*, Dow/Wyckoff, **höheres Tief**). Vorab festgelegt, **nie gemessen** |
| Akkumulation | Antizyklisch kaufen half nur, wenn das Regime drehte. Die Tagewahl *unter dem Schnitt* schlug den quotengleichen Zufall in 91 % / 83 % der Fenster (23.08.), im Rückspiel 2025/26 verlor aber jeder Kauf (§2.2). Für BTC/ETH war das Maß nie tragend |
| Fear & Greed | Fear ist ein Dauerzustand (100 Phasen, längste 151 Tage, 27.08.). Extreme Angst hatte auf 10 Tagen **nicht** den behaupteten Vorteil (12.7) |
| Nie gemessen | eine Ereignisstudie „echter Boden gegen Erholung im fallenden Markt“ · Regime rekonstruiert mit Positivkontrolle 2018-12, 2022-11, 08/2026 · Bewertung on-chain (MVRV) mit Historie · Breitensprünge auf Wochen und Monaten |

**Daten im Haus:**
- BTC und ETH täglich **ab 2017-08** (`messdaten.db`, 527 Symbole).
- Funding ab 2019, Terminmarkt stündlich ab 2021-12.
- Fear & Greed ab 2018-02.
- On-chain nur Umlaufmenge und aktive Adressen; MVRV ohne Historie.

**Abgedeckte Tiefs:**

| Tief | Rückgang |
|---|---|
| 2018-12 | −84 % |
| 2020-03 | −73 % |
| 2021-07 | −54 % (Tagestief 20.07.2021) |
| 2022-11 | −78 % |
| 2026-07 | −54 % |

Dazu die Korrekturen 2024-08 und 2025-04 (je etwa −33 %).

### 8.2 Was außerhalb dazu bekannt ist (externe Recherche, Quellen im Recherchebericht)

1. ⭐ **2026 ist der erste echte Test außerhalb der Stichprobe – und die klassischen Schwellen haben nicht ausgelöst.** Am Tief 30.06. lag MVRV bei **1,10**; der Realized Price (~53.100) wurde **nicht** unterschritten. Ich habe das an den Rohdaten der freien CoinMetrics-Schnittstelle selbst nachgeprüft. Auch der Drawdown blieb bei −54 % statt −77 bis −87 %. ➤ **Feste Schwellen aus 3–4 Zyklen sind überangepasst**; belastbarer sind relative Lagemaße (Perzentil im wachsenden Fenster) mit Bestätigung über Trend und Breite.
2. **Belegt:**
   - **Trendfolge** (Kurs gegen gleitenden Schnitt) sagt BTC-Renditen vorher und mindert die Drawdowns (Detzel u. a. 2021).
   - Faber (10-Monats-Schnitt): Der Kern ist **Drawdown-Vermeidung, nicht Mehrrendite**.
   - **MVRV-Regeln** mit einer Fachstudie (Grobys u. a. 2026): nur 3 Einstiege, Schwellen im Nachhinein gesetzt.
   - Fear & Greed hat keine Vorhersagekraft außerhalb der Stichprobe.
   - Markov-Regime sagen nicht zuverlässig vorher (Kirby 2023), das deckt sich mit 2.599.
   - Value Averaging ist eine Rückschau-Verzerrung (Hayley).
3. **Praktikerwissen ohne Studie:** Marktbreite (Anteil über 50/200-Tage-Schnitt, unter 30 % gilt als Kapitulation) und Breitensprünge nach Zweig-Art; bei Aktien umstritten. Pi Cycle ist an 2 Böden angepasst und wird **nicht** verwendet. Hash Ribbons und Puell lassen nach.
4. **Methodik bei 4–8 Ereignissen:**
   - Ereignis vorab und mechanisch festlegen.
   - Den **Zustand** bewerten (Folgerenditen an allen Tagen mit „an“), nicht den Bodentag.
   - Einen Zyklus auslassen (Schwellen aus den früheren, Test am nächsten).
   - Gegen **DCA mit gleichem Kapital am Endvermögen** messen.
   - Fehlalarmquote und Verzögerung ausweisen.
   - ETH und Altcoins sind **keine** unabhängigen Zyklen.

### 8.3 Vorschlag: drei Stufen, als FAKT-Ampel, nicht als Kaufsignal

| Stufe | Frage | Messgrößen (alle aus freien Daten, kausal) |
|---|---|---|
| **A Zone** – ist es billig? | Liegt der Markt tief gegen seine eigene Kostenbasis und Geschichte? | BTC-MVRV als **Perzentil im wachsenden Fenster** (CoinMetrics frei) · Drawdown vom Hoch **in Einheiten der eigenen Schwankung** · Abstand zum 200-Wochen-Schnitt |
| **B Wende** – ist der Boden **strukturell**? | Hat der Markt gedreht, statt nur zu erholen? | **Breitensprung** (Anteil der Grundgesamtheit über dem 50-Tage-Schnitt von unter 30 % auf über 80 % binnen 20 Tagen; eingestellte Werte bleiben drin) · BTC zurück über dem 200-Tage-Schnitt **mit steigender Steigung** · **höheres Tief** nach Dow/Wyckoff (deine Definition vom 27.08.) |
| **C Klima** | Zustand in Worten | *Kapitulation* (A an, B aus) · *Bodenbildung läuft* (A an, B teilweise) · *Wende bestätigt* (B voll) · *Aufwärtstrend* · *überhitzt* (A am oberen Rand) |

**Was daraus wird:**
- Eine **Klima-Auskunft** in Tab und Mail. Das *Ob* bleibt bei dir (S-b; *übergeordnete Kräfte nur gewichten*).
- Erst wenn die Ereignisstudie es trägt: eine **Aufbauregel** (Akkumulation) für die Kernwerte, gemessen gegen DCA mit gleichem Kapital.

**Ehrliche Erwartung (Literatur und eigene Befunde):**
- Eher **geringere Drawdowns und bessere Kapitalbindung** als eine nachweisbar höhere Rendite.
- Ein **Nachweis** im Sinne unseres Messstandards ist bei 4–8 Ereignissen nicht erreichbar, nur die Wirkungsrichtung.
- Ein Boden ist erst mit Verzögerung bestätigt; ein Teil des Anstiegs ist dann schon gelaufen.

**Heute (Fakt, 04.10.):**
- Stufe B wäre seit etwa dem **21.08.** erfüllt (Breite über dem 50-Tage-Schnitt 22 % → 91 % in 15 Tagen; BTC 21 % über dem 200-Tage-Schnitt).
- Stufe A war am Tief **knapp nicht** erfüllt: MVRV 1,10, Realized Price nicht unterschritten.

### 8.4 Ereignisdefinition „echter Boden“ — Vorschlag, VOR jeder Messung festzulegen

Ein **echter Boden** ist ein Tagestief von BTC, das alle drei Bedingungen erfüllt:
1. Es liegt mindestens **45 %** unter dem vorherigen Allzeithoch.
2. In den **180 Tagen** danach folgt kein tieferes Tief.
3. Innerhalb von **365 Tagen** liegt der Kurs mindestens **+50 %** über dem Tief.

**Mechanisch erfüllt:**

| Tief | Status |
|---|---|
| 2018-12 | erfüllt |
| 2020-03 | erfüllt |
| 2021-07 | erfüllt |
| 2022-11 | erfüllt |
| **2026-07** | Bedingung 2 erst am **2026-12-28** prüfbar; +48 % sind heute erreicht |

**An den BTC-Tagesdaten geprüft (05.10.):** 2018-12-15 (−83 %, +315 % in 365 T), 2020-03-13 (−80 %, +1.518 %), 2021-07-20 (−54 %, +131 %), 2022-11-21 (−77 %, +145 %). Alle vier erfüllen alle drei Bedingungen, keines hatte binnen 180 Tagen ein tieferes Tief. Die Definition trennt also die bekannten Böden; ob sie Fehlalarme ausschließt, zeigt erst die Studie.

**Gegenstück:** Eine *Erholung im fallenden Markt* ist jede Phase, in der Stufe B kurz auslöste und danach ein tieferes Tief folgte. Sie ergibt die **Fehlalarmquote**.

### 8.5 Zur Abstimmung (nur, was bei dir liegt)

| # | Frage | Vorschlag |
|---|---|---|
| **K-1** | **Messfenster:** Deine Regel E-21 sagt *Urteil ab 2023/24, Fallzahl nie mit alten Jahren auffüllen*. Ab 2024 gibt es aber genau **einen** echten Boden | Ausnahme **nur für die Bodenstudie**: Die Zyklen 2018–2022 **bestimmen** die Schwellen, **2026 ist der Test**. Alles getrennt ausgewiesen, nie zusammengezählt |
| **K-2** | **Neue Datenquelle:** CoinMetrics Community (frei, ohne Schlüssel, nichtkommerzielle Lizenz) für BTC- und ETH-MVRV, Ausgabe und Hashrate | ja: einmal die Historie am Desktop laden, später am NB laufend (E-35) |
| **K-3** | **Aufbau** A Zone · B Wende · C Klima als **Fakt-Ampel** | ja, wie in §8.3 |
| **K-4** | **Ereignis „echter Boden“** wie in §8.4 (45 % / 180 Tage / +50 %) | ja, vor jeder Messung festgeschrieben |
| **K-5** | **Erfolgsmaß** einer späteren Aufbauregel: Endvermögen gegen DCA mit gleichem Kapital, dazu der größte Drawdown | ja; Mehrrendite wird **nicht** versprochen |

⚠️ **Spannung zu einer älteren Vorgabe:** Am 25.09. hast du gesagt *„nicht den Markt messen, sondern Beiträge je Asset“*. Das Klima **ist** Markt. Die Notiz selbst erlaubt Marktzustände *„in die Mail als Information oder als Sperre“*. Mein Vorschlag hält sich daran: Das Klima ist Auskunft und Gewicht, kein Auslöser je Asset. Wenn du es anders siehst, ist das K-3.

### 8.6 K-1 bis K-5 als vorläufige Hypothesen — Messplan Fassung 1, VOR der Messung (05.10.2026; E-61)

Nutzer 05.10.: *„Ja, lege diese als vorläufige Hypothesen fest, abhängig von den Ergebnissen.“*

**Versionsregel:** Ändert ein Ergebnis eine Hypothese, entsteht **Fassung 2 mit Begründung**. Fassung 1 bleibt als Maßstab stehen und wird nie still angepasst (Mehrfachtesten).

**Daten:**
- BTC täglich aus **CoinMetrics Community** (Kurs, MVRV, Umlaufmenge ab 2010; einmal geladen nach `data/_spot/coinmetrics.db`, Lizenz CC BY-NC, privat).
- Marktbreite aus allen Krypto-Reihen in `messdaten.db` (Binance täglich, eingestellte eingeschlossen). **Erst ab 2020**, weil vorher weniger als 50 Reihen vorliegen. 2018 läuft deshalb ohne Breite.
- **Zyklen** (K-1): Z1 2018-12 · Z2 2020-03 · Z3 2021-07 · Z4 2022-11 **bestimmen** · **Z5 2026-07 ist der Test**. Alles getrennt ausgewiesen.

**Zustände — kausal, täglich, ohne angepasste Schwellen** (Perzentile im **wachsenden** Fenster ab 2013, nie über die ganze Reihe):

| | Bedingung |
|---|---|
| A1 | MVRV-Perzentil ≤ 20 % |
| A2 | Drawdown vom Allzeithoch in Einheiten der Jahresschwankung (σ der Tagesrenditen über 365 T × √365), Perzentil ≥ 80 % |
| A3 | Kurs / 200-Wochen-Schnitt, Perzentil ≤ 20 % |
| **A Zone an** | mindestens 2 von 3 |
| B1 | Breitensprung: Anteil über dem 50-Tage-Schnitt von ≤ 30 % auf ≥ 80 % binnen 20 Tagen; gilt danach 60 Tage (ab 2020) |
| B2 | BTC über dem 200-Tage-Schnitt **und** der Schnitt höher als vor 20 Tagen |
| B3 | **höheres Tief** (Dow, G5 vom 27.08.): Tief der letzten 30 Tage über dem Tief der 60 Tage davor |
| **B Wende an** | B2 und B3, dazu B1, wo die Breite vorliegt |
| **C Klima** | *Kapitulation* = A an, B2 und B3 aus · *Bodenbildung läuft* = A an und (B2 oder B3) · *Wende bestätigt* = B an · *Aufwärtstrend* = B2 ohne A · *überhitzt* = MVRV-Perzentil ≥ 90 % |

**Die Hypothesen** (Fassung 1). Die Richtung ist fachlich vorgegeben (*Zone* = billig, *Wende* = besser), deshalb einseitig. Die Gegenrichtung wird mit ausgewiesen.

| # | Hypothese | gilt als gestützt, wenn |
|---|---|---|
| **H1 Zone** | Am echten Boden ist A an | in ±30 Tagen um das Tief in **≥ 3 von 4** Bestimmungszyklen; Z5 berichtet |
| **H2 Wende** | Nach jedem echten Boden schaltet B ein | binnen 120 Tagen in ≥ 3 von 4; **Verzögerung** in Tagen und **verpasster Anstieg** in % vom Tief berichtet |
| **H3 Fehlalarm** | B schaltet selten im fallenden Markt ein | Anteil der B-Einschaltungen, nach denen binnen 180 T ein Tief **20 % unter** dem Einschaltkurs folgt, ≤ 1/3 |
| **H4 Klima trägt** | Nach *Wende bestätigt* läuft BTC besser als an einem beliebigen Tag | 180-Tage-Folgeertrag an B-Tagen über dem aller Tage, in ≥ 3 von 4 Zyklen. Nullwelt: Zustandsreihe zirkulär verschoben (200×), Perzentil als **Auskunft** |
| H5 (K-5, später) | Eine Aufbauregel auf dem Klima schlägt DCA mit gleichem Kapital | Endvermögen und größter Drawdown. Erst, wenn H1–H4 tragen |

**Echter Boden** nach K-4: mindestens 45 % unter dem Hoch, 180 T kein tieferes Tief, +50 % in 365 T. Z1–Z4 sind an den Daten geprüft (§8.4).

**Ehrlich:** Bei 4 Bestimmungszyklen ist ein Nachweis nicht erreichbar. „Gestützt“ heißt Wirkungsrichtung, Fehlalarm und Verzögerung **beschrieben**, nicht bewiesen.

### 8.7 Ergebnis Fassung 1 (05.10.2026, nach dem vorab festen Plan §8.6)

Beleg: `Spot_Voranalyse_04_10/k1_klima_studie.py` → `k1_klima_studie.txt`. Daten: CoinMetrics bis 04.10.2026, Breite aus `messdaten.db` bis 20.09.2026 (nur lesend). Nichts nachgestellt.

**Auslegung, vor dem ersten Lauf im Skriptkopf festgelegt** (im Plan nicht genau bestimmt): Kurs = CoinMetrics-Tagesschluss · Zyklusfenster für H4 = Tief ±365 T · eine B-Einschaltung = erster B-Tag nach ≥ 10 Tagen ohne B · Breite nur bei ≥ 50 Reihen.

**Echte Böden** (K-4, aus den Daten gefunden, nicht vorgegeben): 15.12.2018 · 12.03.2020 · 20.07.2021 · 09.11.2022 · **30.06.2026 vorläufig** (180-Tage-Bedingung erst am 27.12.2026 prüfbar). Deckt sich mit Z1–Z5.

| | Ergebnis Bestimmung Z1–Z4 | Z5 2026 (Test) | Urteil Fassung 1 |
|---|---|---|---|
| **H1 Zone** | A an in **3 von 4**; nicht 2021-07 (Zwischentief im Bullenmarkt, MVRV 1,54 = Perzentil 40 %) | **A an** (alle drei, MVRV 1,10) | **gestützt** |
| **H2 Wende** | B binnen 120 T in **3 von 4**: 2020 nach 57 T (+99 % vom Tief), 2021 nach 30 T (+57 %), 2022 nach 78 T (+46 %); 2018 erst nach 154 T (18.05.2019) | B an **03.09.2026**, nach 65 T, **+39 %** vom Tief | **gestützt** |
| **H3 Fehlalarm** | **2 von 11** Einschaltungen (18 %): 07.03.2018 (−41 %), 19.08.2021 (−25 %) | 03.09.2026 offen bis 02.03.2027 | **gestützt** |
| **H4 Klima trägt** | 180-T-Folgeertrag an B-Tagen über dem aller Tage nur in **1 von 4** (2022: +18 Pp; 2018 −41, 2020 −55, 2021 −26 Pp); Nullwelt-Rang 0,12–0,67, nirgends auffällig | nicht messbar (Ertrag reicht nur bis 07.04.2026, also vor dem Tief) | **nicht gestützt** |

**Auskunft — keine Hypothese der Fassung 1**, die Gegenrichtung nach §8.6: derselbe Vergleich für **A-Tage (Zone)**: 2018 **+152 Pp** (Rang 1,00) · 2020 +37 Pp (0,71) · 2021 **−69 Pp** (0,34; die A-Tage im Juni 2022 lagen vor dem letzten Abverkauf) · 2022 **+28 Pp** (0,99) · 2026 +36 Pp (1,00; A-Tage Feb.–Apr. 2026, vor dem Tief).

**Klima heute (04.10.2026, Fakt):** *Wende bestätigt* seit 03.09. · Zone aus (MVRV 1,61 = Perzentil 45 %) · B1 nur noch aus dem 60-Tage-Nachlauf, weil die Breite in `messdaten.db` am 20.09. endet.

**Gegenprobe** (unabhängige Schleifenrechnung, scratchpad): Einschalttage von B2/B3 am 08.05.2020, 26.01.2023 und 03.09.2026 gleich, MVRV-Perzentil am Tief 2026 0,149 / 2022 0,010 / 2021 0,402 gleich, die fünf Tiefs als Minimum ihres Zeitraums gleich.

#### Was daraus folgt — und was nicht

- **Die Wende erkennt man, aber sie ist nicht das Potential.** B kommt verlässlich und selten falsch (H2, H3), doch im Mittel **30–78 Tage und +46 % bis +99 % nach dem Tief**. Wer erst bei der Wende kauft, hat nach dem Zyklusfenster nicht mehr als an einem beliebigen Tag (H4).
- **Das Potential lag in der Zone** — antizyklisch, wie vom Nutzer vorgegeben (E-60). ⚠️ Das ist **Auskunft**, kein Befund: dieselben 4 Zyklen, nachträglich angesehen. 2021 zeigt die Gefahr: eine Zone mitten im Abwärtsmarkt (Juni 2022) kostete −23 % über 180 T.
- **Nicht** folgt: eine Aufbauregel. H5 (gegen DCA) ist nach §8.6 erst zulässig, wenn H1–H4 tragen. H4 trägt nicht.
- **Eine Fassung 2 auf der Zone** wäre auf denselben Zyklen **kein unabhängiger Test**. Unabhängig bleiben nur Z5 (die Zone Feb.–Jun. 2026 wird ab Ende 2026 messbar) und eine zweite Menge, etwa **ETH mit eigenem MVRV** (CoinMetrics ab 2015, liegt schon in `coinmetrics.db`); ETH ist stark mit BTC verbunden, also nur teilweise unabhängig.

### 8.8 Messplan FASSUNG 2 — die Zone als Aufbaufenster, VOR der Messung (05.10.2026; E-62)

Nutzer 05.10.: *„Ja, prüfen und gegenprüfen.“* (auf den Vorschlag nach §8.7). **Gemessen wird erst nach dem Ja zu diesem Plan.**

**Begründung der Fassung 2** (Versionsregel §8.6): H4 trug nicht (die Wende kommt zu spät). Die Auskunft zeigte die Zone vorn, **aber auf einem Vergleich mit Vorgriff**: die Basis waren die Tage um das *bekannte* Tief. Fassung 2 beseitigt den Vorgriff, prüft zweiseitig und führt direkt auf die Zielfrage K-5 (Aufbau gegen DCA). Die Zustände A1–A3 bleiben **unverändert** aus Fassung 1, es gibt keine neue Schwelle.

#### Was unabhängig ist und was nicht

| Menge | Status |
|---|---|
| **BTC 2017–2022** | **Wiederholung**, kein Test. Die Zone-Tage dort sind in §8.7 schon angesehen |
| **ETH** | **teilweise unabhängig**. Folgeerträge nie angesehen; eigene Böden 2022-06, 2023-10, 2025-04 (nicht die von BTC); stark mit BTC verbunden |
| **ab 2023** (Messfokus) | Auskunft getrennt ausgewiesen; ein Nachweis ist dort mit 2–3 Episoden nicht erreichbar |
| **H5 Aufbau gegen DCA** | für **beide** Assets bisher **nie gerechnet** |

#### Daten und Zustände

- CoinMetrics täglich, BTC und ETH (`data/_spot/coinmetrics.db`, nur lesend), Messbeginn **01.01.2017** für beide.
- **A Zone = mindestens 2 der verfügbaren, mindestens 2** von A1–A3. Verfügbar sind (Vorprüfung, keine Erträge):
  - BTC: A1 und A2 ab 12.2013, A3 ab 05.2015;
  - ETH: A1 ab 08.2016, A2 ab 06.2017, **A3 erst ab 06.2020**. Vorher gilt bei ETH A1 und A2.
- ⚠️ **ETH vor 2019 hat eine kurze Vorgeschichte:** Die wachsenden Perzentile stehen dort auf ein bis drei Jahren. Ausgewiesen wird *ETH gesamt* (zählt) und *ETH ab 2019* (Auskunft).
- **Episode** = Folge von A-Tagen; eine Lücke von ≥ 30 Tagen trennt.
- Vorprüfung, rein aus A, ohne Erträge:
  - BTC 6 Episoden: 11.2018, 03.2020, 05.2022–03.2023, 05–10.2023, 02–04.2026, 06–08.2026; 2024 und 2025 keine.
  - ETH 11 Episoden, darunter 03–04.2018 und 05.2018–05.2019 (der Fall *fallendes Messer*), 2025-03 und 2026.
- **Ohne Vorgriff:**
  - A am Tag t ist erst nach dessen Schluss bekannt; MVRV erscheint am Folgetag. **Jeder Kauf erfolgt zum Schlusskurs von t+1.**
  - Die **Vergleichsbasis sind alle Tage desselben Zeitraums**, nie ein Fenster um ein bekanntes Tief.

#### Die Hypothesen der Fassung 2

| # | Frage | Messung | gilt als gestützt, wenn |
|---|---|---|---|
| **F2-H1 Zone-Ertrag** | Bringt Kaufen in der Zone mehr als an einem beliebigen Tag? | Folgeertrag ab t+1 über **180 und 365 T**, A-Tage gegen alle Tage seit 2017. **Zweiseitig**: Nullwelt aus 200 zirkulären Verschiebungen der A-Reihe, Rang ≥ 0,95 = besser, ≤ 0,05 = **umgekehrt** | Rang ≥ 0,95 in **≥ 3 von 4** Tests (2 Assets × 2 Horizonte) **und** keiner umgekehrt |
| **F2-H2 fallendes Messer** | Wie oft fällt der Kurs nach Zonenbeginn noch deutlich? | Je Episode (Einstieg t+1 nach dem ersten A-Tag): tiefster Kurs binnen 365 T, Anteil mit weiteren −20 %, Kurs nach 365 T | Kurs nach 365 T über dem Einstieg in **≥ 2/3** der Episoden mit vollem Fenster. Der weitere Rückgang wird **immer** berichtet (Risiko für Doku und Mail) |
| **F2-H3 = H5 Aufbau gegen DCA** | Schlägt ein Aufbau in der Zone regelmäßiges Kaufen mit **gleichem Kapital**? | Siehe Regel unten. **Startjahre 2017 bis 2023** (je 01.01.), Ende 04.10.2026 | **Hauptvariante V2** hat mehr Endvermögen als DCA in **≥ 5 von 7** Startjahren, **je Asset und für beide** |

**Aufbauregel, vorab und ohne Stellschraube aus den Ergebnissen:**
- **Zufluss:** 1 Einheit am Monatsersten bei beiden Varianten. Der Zufluss ist Kapital, kein Signal (Regel 1).
- **DCA:** Kauf am Monatsersten zum Schlusskurs.
- **V2 Zone gestaffelt (zählt):**
  - Der Zufluss geht ins Bargeld.
  - War A am Tag t an, wird am Tag t+1 **1/30 des Bargelds** gekauft. Das sind gut 60 % des Bargelds nach einem Monat Zone. Wegen F2-H2 kein Alles-auf-einmal.
- **V1 alles beim Zonenbeginn** (Auskunft): Das ganze Bargeld geht in den ersten Kauf einer Episode, danach fließt jeder Zufluss in der Zone sofort.
- **V3 V2 plus Wende** (Auskunft): Das Restbargeld wird bei jeder B-Einschaltung gekauft. Nur BTC, weil B auf BTC definiert ist (Breite, B2, B3).
- **Für alle Varianten:**
  - Es wird nie verkauft; der Ausstieg ist eine eigene Frage (M-5).
  - Bargeld bringt 0 % Zins, das benachteiligt die Zone bewusst.
  - Gebühren zählen nicht (Regel 2); die Zahl der Käufe wird ausgewiesen.

**Ausgewiesen je Asset und Startjahr:**
- Endvermögen V1, V2, V3 gegen DCA;
- **Anteil der Monatsenden mit V2 ≥ DCA**, weil das Endvermögen am Enddatum hängt;
- größter Rückgang des Gesamtvermögens (Bestand plus Bargeld);
- durchschnittlicher Einstand;
- ungenutztes Bargeld am Ende;
- Nullwelt-Rang der V2 bei Start 2017 (A zirkulär verschoben, 200×; Auskunft).

#### Folgen, vorab festgelegt

| Ergebnis | Folge |
|---|---|
| F2-H1 **und** F2-H3 gestützt | Klima-Zone wird **Aufbaugrundlage**. Nächster Schritt: Voranalyse der Fakt-Ampel samt Aufbauregel für den Betrieb (Schritt-8-Weg, T-2 erst nach Abstimmung); F2-H2 kommt als Risikotext in Mail und Doku |
| nur eines davon | Kein Aufbau. Die Klima-Ampel bleibt als **Fakt in der Mail**; der Nutzer entscheidet das Ob |
| keines, oder etwas umgekehrt | Spot über das Klima ist so **nicht nachweisbar**; das wird festgehalten. Kein neuer Anlauf auf derselben Menge (Mehrfachtesten) |

**Ehrlich:**
- 2 Assets mit 6 bzw. 11 Episoden, 2 Horizonte, 3 Varianten. „Gestützt“ heißt **beschrieben und stimmig**, nicht bewiesen.
- Die Tage überlappen. Die Nullwelt mit zirkulärer Verschiebung trägt das, die wirkliche Fallzahl sind die **Episoden**.

**Gegenprüfung dieses Plans (05.10., vor jeder Ertragsrechnung):**
- **Vorgriff:**
  - Kauf zu t+1 statt t. Beim Gegenprüfen gefunden: der Schlusskurs von t ist bei der Entscheidung noch nicht bekannt.
  - Vergleichsbasis ohne Fenster um ein bekanntes Tief.
- **Verfügbarkeit:** A3 fehlt ETH bis 06.2020. Deshalb „mindestens 2 der verfügbaren“.
- **Kurze ETH-Vorgeschichte** ausgewiesen.
- **Zweiseitig:** Rang ≤ 0,05 heißt umgekehrt; F2-H2 deckt den Fall 2018/2022 ab.
- **Enddatum:** Anteil der Monatsenden.
- **Startpunkt:** 7 Startjahre.
- **Regeln 1–4:** Takt und Zufluss sind kein Signal, keine Gebühren, kein Asset-Rang. Die Zone ist ein Fakt; bewertet wird **was danach kam**.
- **Grenze:** Der Plan prüft das Klima für BTC und ETH. Welches Altcoin, ist eine eigene Frage, und M-0 fand dort nichts.

### 8.9 Ergebnis Fassung 2 (05.10.2026, nach dem vorab festen Plan §8.8)

Nutzer 05.10. (Ja zum Plan, E-63): *„Ja, wir müssen an einem Punkt starten. Sollten wir während der Messungen zur Erkenntnis gelangen, dass die Annahmen und Hypothesen geändert werden müssen, dies bitte berücksichtigen. Nicht, dass wir starr an diesen festhalten.“*

Beleg: `Spot_Voranalyse_04_10/k2_zone_aufbau.py` → `k2_zone_aufbau.txt`.

**Gegenprobe:** Eine unabhängige Schleife über Kalendertage ergibt für V2 und DCA bei Start 2017 dieselben Werte (BTC 906,6 / 1.110,4 = 0,82). Die Kurse am Ende passen zu 86,5 k.

| | BTC | ETH | Urteil nach §8.8 |
|---|---|---|---|
| **F2-H1 Zone-Ertrag** seit 2017 | 180 T +19 Pp (Rang 0,65) · 365 T +9 Pp (0,60) | 180 T −69 Pp (0,33) · 365 T −244 Pp (0,23) | **nicht gestützt** (0 von 4 besser, keiner umgekehrt) |
| *ab 2023 (Auskunft)* | *+37 Pp (0,94) · +67 Pp (0,94)* | *+71 Pp (**1,00**) · +6 Pp (0,49)* | — |
| **F2-H2 fallendes Messer** | 3 von 4 Episoden nach 365 T im Plus; **weitere −20 % in 2 von 4** (2018: −30 %, 2022: −46 %) | 6 von 9 im Plus; **weitere −20 % in 8 von 11**, 2018 dreimal −86 bis −90 % | **gestützt**, das Risiko ist groß |
| **F2-H3 Aufbau V2 gegen DCA** | V2 vorn in **3 von 7** Startjahren (0,82 bis 1,21) | **3 von 7** (0,39 bis 1,35) | **nicht gestützt** |

**Folge nach dem vorab festen Plan:** Spot über das Klima ist **in dieser Form** nicht nachweisbar. Das wird so festgehalten.

#### WORAN es liegt — an den Kapitalflüssen nachgesehen (Gegenprobe, Start 2017)

1. **Warten kostet mehr, als gutes Timing bringt.** Zufallszonen gleicher Länge erreichen nur das **0,59-Fache (BTC)** bzw. **0,47-Fache (ETH)** von DCA. Jedes Warten auf ein Fenster verliert in einem Asset, das langfristig steigt. Die echte BTC-Zone liegt mit 0,82 **über** dem Zufall (Rang 0,885), aber unter DCA. ⇒ Die Annahme *„das ganze Kapital wartet auf die Zone“* ist die Ursache, nicht die Zone selbst.
2. **Die günstigste Gelegenheit wurde verpasst.** BTC im März 2020: Die Zone dauerte 12 Tage, mit der 1/30-Staffel flossen nur 4,2 Einheiten. Das gesparte Geld aus 2020–2022 (43,6 Einheiten) ging erst 05.2022–03.2023 hinein, zum Mittel 22,7 k, und dort lag das *fallende Messer* (−46 %).
3. **ETH mit kurzer Vorgeschichte meldet zu früh.** Die erste Zone kam 2018 bei 474–789 $, danach −86 %. Den Anstieg 2017 von 8 $ auf 700 $ hat die Zone ganz verpasst (Start 2017: 0,39). Ab 2019 ist ETH unauffällig (+0 / −29 Pp).
4. **Auskunft:** Der größte Rückgang ist bei V2 in allen 14 Läufen kleiner (BTC 2020: −54 % gegen −84 %). Das ist teilweise **mechanisch**, weil Bargeld gehalten wird, also kein Befund.

#### Was daraus für die Annahmen folgt (E-63: nicht starr)

| Annahme bisher | Erkenntnis | Vorschlag Fassung 3 |
|---|---|---|
| Die Zone ist ein **Fenster**, außerhalb wird nicht gekauft | Die Wartekosten dominieren (Punkt 1) | **Gewichten statt warten**, wie bei den Achsen (*Gewichte, keine Blocker*): Es wird immer gekauft, in der Zone mehr. Der Anteil folgt stetig dem MVRV-Perzentil, ohne neue Schwelle |
| Jedes Asset hat **sein eigenes** Klima | ETH-Perzentile auf 1–3 Jahren melden falsch (Punkt 3) | **Das Klima kommt aus BTC**, der längsten Reihe, und gilt als Marktklima für jeden Kauf (ETH, später Altcoins) |
| Staffel 1/30 je Zonentag | Kurze Episoden lassen Kapital liegen (Punkt 2) | Entfällt mit dem Gewichten |

⚠️ **Ehrlich zum Mehrfachtesten:** Fassung 3 wäre der **dritte Blick auf dieselben Daten**. Ihr Ergebnis ist eine **Beschreibung**. Ein unabhängiger Test entsteht erst **ab heute**, wenn die Regel laufend mitgeschrieben wird, oder auf anderen Assets. Die Ergebnisse von Fassung 1 und 2 bleiben stehen.

### 8.10 Messplan FASSUNG 3 — gewichten statt warten, Klima aus BTC, je Marktepoche (05.10.2026, VOR der Messung; E-63/E-64)

Nutzer 05.10.: *„Ja, da die ersten Jahre und ab 2024 markttechnisch doch etwas anders sind, müssen wir dies berücksichtigen, es gab nur wenige echte Zyklen.“* **Gemessen wird erst nach dem Ja zu diesem Plan.**

**Begründung** (E-63, aus der Ursache in §8.9):
- Fassung 2 scheiterte an den **Wartekosten**: Das ganze Kapital wartete auf die Zone.
- ETH meldete wegen der **kurzen Vorgeschichte** zu früh.
- Fassung 3 ändert genau diese zwei Annahmen und ergänzt die **Marktepochen**, die du genannt hast.
- ⚠️ Das ist der **dritte Blick** auf dieselben Daten. Das Ergebnis ist **Beschreibung**, der Test kommt aus neuen Daten.

#### Marktepochen — nach Fakten geschnitten, nicht nach Ergebnissen

| Epoche | Zeitraum | Warum die Grenze | Echte Böden darin |
|---|---|---|---|
| **E1 Frühzeit** | 2017 – 2020 | Privatanleger-Markt, wenige Assets, extreme Zyklen. Nutzer: *Markt seit 2021 massiv verändert* | 2018-12, 2020-03 |
| **E2 Übergang** | 2021 – 10.01.2024 | Einstieg der Institutionen, DeFi, Absturz 2022 | 2021-07, 2022-11 |
| **E3 ETF-Markt** | ab 11.01.2024 (erster Handelstag der BTC-Spot-ETFs; ETH-ETF ab 23.07.2024) | Neuer Käuferkreis, anderes Angebot. **Messfokus** | 2026-06 (vorläufig) |

⚠️ **Je Epoche 2, 2 und 1 Zyklen.** Ein Nachweis ist in keiner Epoche erreichbar. Ausgewiesen wird je Epoche **beschreibend**, damit sichtbar wird, ob die Regel in **allen** Epochen in dieselbe Richtung wirkt.

#### Das Klima-Gewicht q (aus BTC, für jeden Kauf)

- **Drei Bestandteile**, wie A1–A3: MVRV-Perzentil, 1 − Perzentil des Drawdowns in Vola-Einheiten, Perzentil des Abstands zum 200-Wochen-Schnitt.
- **q** = Mittel der verfügbaren Bestandteile, mindestens 2. 0 heißt billig wie nie, 1 heißt teuer wie nie.
- Perzentile wie bisher **im wachsenden Fenster ab 2013**. Alle drei liegen ab 05.2015 vor.
- **q stammt immer von BTC**, auch für ETH-Käufe: Das Klima ist der Markt.

**Formwahl wachsend gegen rollend — in der Vorprüfung gegengeprüft, ohne Erträge:**
- Meine Vermutung war, dass ein rollendes 4-Jahres-Fenster dem Regimewechsel besser folgt; die MVRV-Tiefs stiegen von 0,56 über 0,69, 0,88 und 0,78 auf 1,10.
- **Sie hält nicht:**
  - Rollend wäre E3 seltener billig (8 % der Tage mit q ≤ 0,2 gegen 12 %) und häufiger teuer (19 % gegen 10 %).
  - Der Grund: das 4-Jahres-Fenster enthält die tiefen Werte von 2022.
- Deshalb bleibt es **unverändert wachsend**: ein Freiheitsgrad weniger. Rollend wird nur als Auskunft ausgewiesen.

#### Die Regel V3 — gleiche Kauftage wie DCA, nur die Menge folgt dem Klima

- **Zufluss:** 1 Einheit am Monatsersten ins Bargeld.
- **Kauf am Monatsersten:** Bargeld × (1 − q des Vortags), zum Schlusskurs.
- **Begrenzte Wartekosten:** Das Bargeld pendelt sich bei q/(1 − q) Monatsraten ein, also 1 bei q = 0,5 und 9 bei q = 0,9. In Fassung 2 lagen bei BTC 2024–2025 dagegen 33 Raten still.
- **Vorprüfung:** Der mittlere Kaufanteil liegt je Epoche bei 0,43 / 0,57 / 0,46.
- **Regel 1:** Der Kauftag ist der **Zuflusstag**, also eine Kapitaltatsache. Das Klima bestimmt nur das **Wie viel**. Der Takt ist kein Signalgeber.
- Wie bisher: nie verkaufen, Bargeld 0 % Zins, keine Gebühren (Regel 2).

#### Die Fragen und wann sie als *stimmig* gelten (vorab)

| # | Frage | stimmig, wenn |
|---|---|---|
| **F3-H1 Vermögen** | Schlägt V3 regelmäßiges Kaufen bei gleichem Kapital? Startjahre **2017 bis 2023 plus 11.01.2024**, also 8 Starts. Ende 04.10.2026 | V3 ≥ DCA in **≥ 6 von 8** Starts, **für BTC und für ETH** (beide mit BTC-Klima) |
| **F3-H2 Epochen** | Wirkt es in jeder Epoche in dieselbe Richtung? Je Epoche Start am Epochenbeginn; Vermögen am Epochenende **und** am 04.10.2026 | V3/DCA ≥ 1 in **allen drei** Epochen, je Asset, am 04.10.2026. Der Wert am Epochenende wird mit ausgewiesen, weil er am Zyklusstand hängt |
| **F3-H3 Nullwelt** | Kommt der Vorteil vom **Klima** oder nur vom Mechanismus? q-Reihe zirkulär verschoben, 200×, mindestens 365 T Abstand, Start 2017 und 2021 | Rang **≥ 0,90** bei beiden Starts, BTC. Es sind wenige Zyklen, deshalb nicht 0,95; das wird so ausgewiesen |
| **F3-H4 Risiko** | Größter Rückgang von Vermögen ÷ Eingezahltem | immer ausgewiesen, kein Kriterium |

**Ausgewiesen, aber kein Kriterium:**
- durchschnittlicher Einstand. Er ist **teils mechanisch**, weil ein niedriges MVRV mit einem niedrigen Kurs einhergeht.
- Bargeld am Ende;
- Anteil der Monatsenden mit V3 ≥ DCA.

**Auskunft:** rollendes Fenster · ETH mit **eigenem** q (zeigt, was das BTC-Klima bringt) · V2 aus Fassung 2 zum Vergleich.

#### Folgen, vorab festgelegt

| Ergebnis | Folge |
|---|---|
| F3-H1 **und** F3-H3 stimmig, F3-H2 in E3 nicht gegenläufig | **Kandidat**. Nächster Schritt ist eine **laufende Mitschrift** ab dem nächsten Monatsersten: ein Schattenbuch am Desktop, kein Betriebscode (T-2, T-5). Sie ist der unabhängige Test. Parallel kommt die Voranalyse der Klima-Ampel für die Mail. Den Betrieb gibt es erst mit Belegen aus der Mitschrift; das Tempo bestimmt der Nutzer |
| nur teilweise stimmig | Nach E-63 **WORAN messen** und berichten; die Klima-Ampel bleibt als Fakt in der Mail |
| nichts stimmig oder E3 gegenläufig | Spot über das Klima ist **für den heutigen Markt** nicht belegt. Das wird so festgehalten; die Ampel bleibt als Fakt |

**Gegenprüfung des Plans (05.10., vor jeder Ertragsrechnung):**
- **Vorgriff:** q stammt vom Vortag des Kaufs; ETH nutzt das BTC-q desselben Tages.
- **Epochengrenzen** aus Fakten (ETF-Handelsbeginn, Nutzeraussage 2021), nicht aus Ergebnissen.
- **Formwahl** rollend gegen wachsend an der Vorprüfung entschieden; die eigene Vermutung ist widerlegt und festgehalten.
- **Wartekosten** jetzt mathematisch begrenzt.
- **Regeln 1–4** geprüft: Takt = Zufluss, keine Gebühren, kein Asset-Rang, q ist ein Fakt.
- **Mehrfachtesten:** dritter Blick, ausgewiesen.
- **Wenige Zyklen** (2/2/1): Die Schwelle der Nullwelt ist offen auf 0,90 gesenkt, der Grund steht dabei.

### 8.11 Ergebnis Fassung 3 (05.10.2026, nach dem vorab festen Plan §8.10) — und das Gesamtbild aus drei Fassungen

Nutzer 05.10.: *„ok, besser wird es vorläufig nicht — ja, starten wir mit Messungen.“*

Beleg: `Spot_Voranalyse_04_10/k3_gewichten.py` → `.txt`.

**Gegenprobe** (`k3_gegenprobe.py`, eigene Monatsschleife): 0,760 / 1,009 / 1,010 gleich.

| | BTC | ETH (BTC-Klima) | Urteil |
|---|---|---|---|
| **F3-H1 Vermögen**, 8 Starts | V3 ≥ DCA in **3 von 8**. Spanne 0,76 (Start 2017) bis 1,01, sonst 0,97–1,01 | **4 von 8**. 0,56 (2017) bis 1,02 | **nicht stimmig** |
| **F3-H2 Epochen** (am 04.10.2026) | E1 **0,72** · E2 1,01 · E3 **0,985** | E1 **0,54** · E2 0,94 · E3 1,02 | **nicht stimmig** |
| **F3-H3 Nullwelt** | Start 2017: Rang **0,000**, das echte Klima war das **schlechteste** aller Verschiebungen · Start 2021: 0,75 | — | **nicht stimmig** |
| F3-H4 Rückgang | V3 gleich oder bis 7 Pp kleiner | gleich oder bis 8 Pp kleiner | Auskunft |

**Auskunft:**
- Das rollende Fenster ändert nichts (gleiche Richtung, ±0,02).
- ETH mit eigenem q liegt im selben Bereich (0,94–1,04).

**Folge nach dem vorab festen Plan:** Spot über das Klima ist **für den heutigen Markt nicht belegt**. Die Klima-Ampel bleibt als **Fakt** für die Mail.

#### WORAN — an den Jahreswerten nachgesehen (Gegenprobe)

| Jahr | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|
| Klima q (Mittel) | **0,90** | 0,49 | 0,33 | 0,50 | **0,79** | 0,28 | 0,21 | **0,65** | 0,69 | 0,23 |
| BTC im Jahr | **+1296 %** | −73 % | +88 % | +305 % | **+58 %** | −65 % | +154 % | **+112 %** | −7 % | −2 % |

- Das Klima war in den **stärksten Anstiegsjahren am teuersten** (2017, 2021, 2024) und kaufte dort wenig. In den fallenden Jahren war es billig (2022) und kaufte viel, **während der Kurs weiter fiel**.
- **Der Trend über ein Jahr ist bei Krypto stärker als die Rückkehr zum Mittel.** Das Klima gewinnt nur **an den Wendepunkten**, und die sind selten. Genau das hat der Nutzer mit den *wenigen echten Zyklen* angesprochen.
- **Der Hebel ist klein**, solange immer gekauft wird: V3 verschiebt nur gut eine Monatsrate. Wirkung hat er nur in Dauerlagen, und dort ist sie negativ (2017).

#### Das Gesamtbild aus drei Fassungen (F1 §8.7 · F2 §8.9 · F3 hier)

| Was trägt | Was nicht trägt |
|---|---|
| Das Klima **beschreibt** die Lage gut: Zone an den echten Böden 3 von 4, auch 2026; Wende verlässlich, Fehlalarm 2 von 11 | **Keine Kaufregel** auf dem Klima schlägt regelmäßiges Kaufen: weder warten (F2) noch gewichten (F3), weder BTC noch ETH, in keiner Epoche verlässlich |
| Nach Zonenbeginn war der Kurs ein Jahr später meist im Plus (F2-H2) | Die Wende kommt 30–78 Tage und +46 bis +99 % nach dem Tief (F1) |
| Im ETF-Markt (E3) ist alles **neutral**: BTC 0,985, ETH 1,02 | Ein Vorteil zeigt sich nur bei Starts in fallenden Märkten (2018, 2022), und dann nur 1–2 % |

**Was daraus fürs Ziel folgt:**
- Spot-**Aufbau** als Regel: **regelmäßig kaufen** ist mit den vorhandenen Daten nicht zu schlagen.
- Das Klima gehört als **Fakt-Ampel in die Mail** (*Kapitulation · Bodenbildung · Wende bestätigt · Aufwärtstrend · überhitzt*), samt Bewertungsgründen. **Das Ob bleibt beim Nutzer** (E-55 S-b).

⚠️ **Mehrfachtesten:** drei Blicke auf dieselben Daten. Eine **Fassung 4 einer Kaufregel** auf dieser Menge wäre Kurvenanpassung. Ein neuer Anlauf braucht **neue Daten** (laufend ab heute) oder eine **andere Frage**.

**Offen für die Abstimmung, nicht gemessen:**
- (a) Die Klima-Ampel als Mail-Fakt — Voranalyse, wo und wie (T-2: Betriebscode erst nach Abstimmung).
- (b) Die **andere Frage** M-5 Ausstieg: Taugt *überhitzt* zum **Teilverkauf**? Das ist eine neue Frage, aber dieselbe Trend-Gefahr (2017).
- (c) Eine laufende Mitschrift der Ampel ab dem nächsten Monatsersten als unabhängige Beobachtung.

## 9. SPOT-REGEL0 — der Spot-Neubau nach dem Muster des Hebels (05.10.2026; E-65)

Nutzer 05.10.: *„Ja, die Punkte erscheinen sinnvoll, die Ausstiegsfrage für Spot (aktuelle Hebelplanung) steht ohnehin an. Unabhängig davon ist eine Mitschrift für langfristige Beobachtung sinnvoll, aber für unser Konzept und Vorhaben ungeeignet. Wir brauchen jetzt sinnvolle Lösungen, Tests und Simulationen, welche uns weiterbringen, analog des gerade umgebauten Hebels.“*

**Abgestimmt:**
- (a) Die Klima-Ampel kommt als Fakt in die Mail; sie wird mit Schritt S7 gebaut.
- (b) Die Ausstiegsfrage wird **mitgemessen**, nicht nachgelagert.
- ✗ (c) Die Mitschrift ist für das Vorhaben ungeeignet. Sie entfällt; höchstens später als Langzeitbeobachtung.

### 9.1 Warum der Hebel trug und das Klima nicht — die Lehre für den Bau

| | Klima (§8, F1–F3) | Hebel (REGEL0) |
|---|---|---|
| Einheit | ein **Marktzyklus** | ein **Ereignis je Asset** |
| Fallzahl | 4–5 Zyklen, nicht messbar | Tausende je Jahr: Nullwelt, je Asset, Zeitstabilität möglich |
| Wahl / Bestätigung | unmöglich zu trennen | Wahl auf **2024**, **einmal** bestätigt auf 2025–26 (E-21/E-24) |

**Folge:**
- Spot wird wie der Hebel gebaut: ein **Ereignis je Asset auf Tagesbasis**, gehalten **Tage bis Wochen**, Einstieg **und Ausstieg** als Paar.
- Das Klima wird **Achse** (Gewicht, kein Blocker) **auf** den Ereignissen. Dort lässt sich seine Wirkung messen, weil jedes Ereignis einen eigenen Klimawert hat.
- F3 hat gezeigt: *der Trend über ein Jahr schlägt die Rückkehr zum Mittel*. Deshalb kommt eine **Trend-Familie** neben die Rückgang-Familie (die Wette des Hebels).

**Vorprüfung, keine Erträge:** `messdaten.db`, Krypto, 526 Symbole ab 06.2022, eingestellte eingeschlossen.

| Familie | 2023 | 2024 | 2025 | 2026 (bis 20.09.) | Assets 2024 |
|---|---|---|---|---|---|
| **T** Trendwende: Schluss über S50 nach ≥ 20 T darunter, Ruhe 20 T | 1.225 | 1.254 | 1.195 | 1.188 | 415 |
| T′ Spiegel: Schluss unter S50 nach ≥ 20 T darüber | 842 | 1.203 | 800 | 452 | 414 |
| **R** Rückgang: Tages-RSI14 < 30, Ersteintritt nach ≥ 10 T, Ruhe 10 T | 888 | 1.068 | 1.962 | 1.062 | 404 |
| R′ Spiegel: RSI14 > 70, Ersteintritt | 1.438 | 1.230 | 786 | 737 | 417 |

Das sind rund **1.000–2.000 Ereignisse je Familie und Jahr**, also genug für die sechs Prüfungen.

### 9.2 Der Plan — dieselben Schritte wie beim Hebel (Plan_Hebel, Abschnitt 1)

| # | Schritt | Inhalt |
|---|---|---|
| **S1** | **Stufe 1 Vorprüfung** (unten, vorab) | Trägt eine Familie mit einem Ausstieg auf 2024 über der Nullwelt, **und** ihr Spiegel nicht? Kurzer Lauf auf vollen Daten (*lange Messung nur nach Vorprüfung*) |
| **S2** | **Stufe 2 voll**, nur für Zellen, die S1 bestehen | Einmal bestätigt auf 2025 und 2026 getrennt; je Asset; Weglassprobe (ohne BTC/ETH, ohne die 10 größten); Mehrfachtesten; Spiegelprobe auf dem Ereignis (Lift, Schwelle **1,717**); Klima-Achse und Marktbreite als **Gewicht** |
| **S3** | SPOT-REGEL0 **festschreiben** | Parameter und Referenzzahlen, eine Konstante im Code, Wache |
| **S4** | **Betriebsprüfung B1–B9** (E-35) | Tageskerzen am NB aus `stundenkurse_alle.db` (laufend, Job `regel0_nachlader`) gegen die Messbasis: **R-R11 der Tagesschlüsse**; Bitpanda-Spotliste; Kosten (M-1) |
| **S5** | Messung auf **deiner Spot-Liste** (Bitpanda-Bestand) | analog 2.700 |
| **S6** | **REGEL1 … n** | Ausstiegsform (Trailing, Teilverkauf bei *überhitzt*, = M-5), Positionsgröße aus dem Klima, Nachkauf |
| **S7** | Betriebsvorbereitung | Mail samt **Klima-Ampel** (a), Tab, LLM-Rolle (kennt die Wette, P1-Lehre), Testwoche, F5 analog |
| **S8** | Umstellung | ersetzt die alte Spot-Kette, kein Parallelbetrieb; O24 stoppt rechtzeitig die alten LLM-Aufrufe |

Es gelten die Trennungsregeln T-1 bis T-6 (Spot am Desktop, kein Betriebscode bis S7, Hebel hat Vorrang).

### 9.3 Messplan Stufe 1 — VOR dem Lauf festgelegt

- **Messbasis:** `messdaten.db`, Krypto, eingestellte eingeschlossen (unverzerrt, 2.669). Nur lesend. Ereignisse **2024** (Wahljahr); 2025–26 wird in S1 **nicht** angesehen.
- **Ereignisse:**
  - T, T′, R, R′ wie in der Tabelle oben; Ruhe je Asset.
  - **Einstieg zum Schluss von t+1**: der Tagesschluss von t ist erst danach bekannt.
- **Ausstiege, vier je Familie:**
  - fest nach **10, 20, 60 T**;
  - **Bruch**: erster Schluss unter S50, höchstens 120 T;
  - bei R: erster Schluss über S50, höchstens 120 T (*Gegenbewegung erreicht*).
- **Zielgröße — Vorteil je Handel:**
  - log-Ertrag des Handels minus Mittel der **Nullwelt**: 20 Zufallseinstiege **desselben Assets im selben Monat** mit derselben Ausstiegsregel. Damit fällt die **Drift** heraus (Nullpunkt = Drift).
  - Tagesklammer: erst je Tag gemittelt, dann über die Tage.
- **Bestehen (eine Zelle = Familie × Ausstieg, 4 × 4 = 16 Zellen, für den Spiegel nur zur Gegenprobe):**
  1. Vorteil > 95. Perzentil der Nullwelt-Verteilung (200 Ziehungen der Zufallseinstiege) **und**
  2. Der Spiegel derselben Zelle ist **nicht ebenso** über seiner Nullwelt. Sonst wäre es Bewegung, nicht Richtung.
- **Mehrfachtesten:** 8 echte Zellen bei 5 % lassen **~0,4 Zufallstreffer** erwarten. Eine einzelne bestandene Zelle ist deshalb nur ein **Kandidat für S2**, kein Befund.
- **Kosten:** Ausgewiesen werden der **Rohvorteil** und die **Kostenschwelle**, bei der er null wird. Der Bitpanda-Spotsatz ist nicht belegt (M-1).
- **Auskunft:** Zahl der Handel, je Asset der Anteil positiver Vorteile, mittlere Haltedauer.
- **Folge, vorab:**
  - Mindestens eine Zelle besteht: **S2** für genau diese Zellen.
  - Keine besteht: **WORAN messen** (E-63, Ursache vor Form), z. B. Dauer, Klima, Marktbreite. Ein Anlauf auf dieselben 2024-Daten zählt dann nur noch als Beschreibung.

### 9.4 Korrektur meines Vorschlags §9 (05.10.2026, E-66)

- Die Haltedauern in §9.3 (10, 20, 60 T, höchstens 120 T) **passen nicht** zu deinem Horizont (Altcoins: Monate bis 1–2 Jahre). Ich habe das Muster des Hebels übernommen, ohne den Horizont zu prüfen.
- Ein Ereignis-Ansatz auf diesem Horizont hat ein anderes Fallzahlproblem (§10.4). SPOT-REGEL0 und Stufe 1 **ruhen**, bis G1 entschieden ist.

## 10. G1 — Was unterscheidet Spot von der Akkumulation? Diskussionsgrundlage (05.10.2026; E-66)

Nutzer 05.10.: *„Spot-Thema müssen wir offen diskutieren und abstimmen – das geht nicht in ein paar Zeilen: Was soll Spot zur Akkumulation der Kernwerte BTC etc. unterscheiden? Also ein Vergleich, ob die aktuelle Akkumulation überhaupt Sinn ergibt oder wir darauf aufsetzen können – eher nicht. G1 ist der erste Punkt, an dem wir starten werden und diese fachlich und technisch bewerten müssen, damit wir überhaupt etwas festlegen können. Der Zeithorizont geht von ein paar Monaten eher über 1–2 Jahre bei Altcoins Spot, und Akkumulation kann über mehrere Zyklen gehen (mit Teilverkauf, Kernwerte).“*

**Wozu dieser Abschnitt:**
- Er ist **keine Vorlage zum Abhaken**, sondern die fachliche und technische Grundlage für ein Gespräch.
- Er knüpft an den **Richtungsentscheid vom 24.09.** an (`Konzept_Hebel_als_eigenes_Geschaeft_24_09.md`, Befund 2.577): **drei Geschäfte**, Hebel, Akkumulation, Spot, in dieser Reihenfolge. Die *Lage* = (Instrument, Strategie) ist Eingang, nicht Ausgang.
- Akkumulation ist dort eine **Strategie**, Spot ein **Instrument mit eigener Absicht**. Das ist das bestehende Schema, kein neues.

### 10.1 Die zwei Geschäfte nebeneinander

| | **Akkumulation (Kernwerte)** | **Spot (Altcoins)** |
|---|---|---|
| Zweck | Vermögen über **mehrere Zyklen** aufbauen und halten | **Mehrertrag** in einer begrenzten Zeit |
| Assets | wenige Kernwerte (BTC, ETH; SOL zu klären) | viele, wechselnd; viele werden eingestellt |
| Horizont (Nutzer) | mehrere Zyklen, Jahre | einige Monate bis 1–2 Jahre |
| Einstieg | laufend, der Zufluss ist Kapital (Regel 1) | ein **Anlass** (Lage, Wende, Ereignis) |
| Ausstieg | **Teilverkauf** in Überhitzung, Rest bleibt | **Ausstieg** am Ziel oder bei Bruch, Position ganz zu |
| Risiko | Drawdown −75 bis −85 % je Zyklus, aber Erholung bisher immer | **Totalverlust** möglich; Überlebensverzerrung |
| richtiger Maßstab | **regelmäßiges Kaufen** desselben Kernwerts mit gleichem Kapital | ⭐ **BTC halten** im selben Zeitraum: Spot lohnt nur, wenn es den Kernwert schlägt. In USD reicht nicht |
| Fallzahl für eine Messung | 4–5 Zyklen → **beschreibend** (F1–F3) | viele Assets, aber auf 1–2 Jahre **wenige unabhängige Zeitfenster** (§10.4) |
| Rolle des Klimas | Teilverkauf (*überhitzt*) und Fakt in der Mail | **Achse**: ob Altcoins überhaupt laufen (Breite, Altcoin-Saison) |
| Wer entscheidet wie viel | der Nutzer (S-b) | der Nutzer; das System liefert *welches* und *wann* |

⚠️ **Der wichtigste Unterschied ist der Maßstab.** Akkumulation muss nur regelmäßiges Kaufen erreichen oder knapp schlagen. Spot muss **den Kernwert schlagen**, sonst wäre dasselbe Geld in BTC besser aufgehoben. Damit ist Spot die strengere Frage.

### 10.2 Wie steht die heutige Akkumulation? (fachlich)

| Ebene | Befund | Quelle |
|---|---|---|
| **im System** | Die Akkumulationszelle fällt **immer** an `lage_gesperrt` und liefert **null Kaufsignale**. Die taktische Zelle scheitert an der Geometrie | V-1 §1, 2.540 |
| **Kaufseite fachlich** | Gegen regelmäßiges Kaufen gewinnt **keine** Klima-Regel (F2 warten, F3 gewichten; BTC und ETH; alle Epochen). Regelmäßiges Kaufen ist damit die **begründete Grundlage** der Kaufseite | §8.9, §8.11 |
| **Verkaufsseite** | **ungemessen.** Teilverkauf über Zyklen ist die offene Frage, und genau dort könnte die Akkumulation über regelmäßiges Kaufen hinauskommen | M-5, §8.11 (b) |
| **dein tatsächliches Kaufen** | **ungemessen.** Wie deine Käufe aus dem Bitpanda-Buch gegen regelmäßiges Kaufen dastehen, weiß ich nicht | Vorschlag G1-M1 |
| Stop-Nachzieh 07:15 | zieht auch für Spot-Bestand Stops nach, obwohl *Spot hat keinen Stop* entschieden ist | O19 |

**Meine Einschätzung zu *„eher nicht“*:** Als **System** gibt es heute keine Akkumulation, auf die man aufsetzen könnte. Als **Kaufregel** ist regelmäßiges Kaufen gemessen nicht zu schlagen; das ist eine Grundlage, aber noch kein Geschäft. Was fehlt, sind der **Teilverkauf** und die **Gewichtung der Kernwerte**.

### 10.3 Wie steht Altcoin-Spot? (fachlich)

| | Befund | Was er für deinen Horizont sagt |
|---|---|---|
| alte Kette | kauft seit 2025 nur in den Verlust nach (V-2) | ersetzen |
| M-0 Querschnitt | 6 Merkmale × 20/90 T: nichts trägt; *niedrige Schwankung* lag umgekehrt am unteren Rand (Auskunft) | gemessen **kürzer** als dein Horizont |
| M-0 L3 | REGEL0-Einstieg 72/120/480 h: nichts | ebenfalls kürzer |
| F3 | Der Trend über ein Jahr schlägt die Rückkehr zum Mittel (BTC) | spricht für **Trendfolge** über Monate, nicht für antizyklisches Altcoin-Kaufen |
| **Grundrate Altcoin gegen BTC** über 6–24 Monate | ⭐ **ungemessen.** Bekannt aus der Recherche: die Mehrheit der Altcoins verliert über Jahre gegen BTC, viele werden eingestellt | das ist die **erste** Frage: Gibt es überhaupt etwas zu holen? |

### 10.4 Technische Bewertung

| | Akkumulation | Spot (Altcoins) |
|---|---|---|
| **Messdaten** | BTC/ETH täglich ab 2010/2015 (CoinMetrics, Desktop), Klima vorhanden | `messdaten.db` täglich ab 2017, 537 Symbole **mit eingestellten**: nötig gegen die Überlebensverzerrung |
| **Fallzahl** | 4–5 Zyklen, eine Regel ist nur beschreibbar | Auf 1–2 Jahre gibt es seit 2019 je Asset nur 3–7 **unabhängige** Fenster. Altcoins laufen gemeinsam, deshalb ist die wirkliche Fallzahl die Zahl der **Marktphasen**, nicht der Assets. ⚠️ Dasselbe Problem wie beim Klima, nur abgeschwächt |
| **Betrieb am NB** | Kurse ✔; MVRV/Klima am NB **ungeprüft** (CoinMetrics ist dort nur für Börsenflüsse angebunden) | Die Betriebskopie `messdaten.db` hat nur **500 Tage**; Merkmale über 200 Wochen fehlen dort. Die Stundenkurse ab 2023 laufen laufend ✔ |
| **Kosten** | gering je Jahr (wenige Käufe) | bei Monaten Haltedauer nachrangig; Bitpanda-Spotsatz trotzdem unbelegt (M-1) |
| **Bestand und Teilverkauf** | Bitpanda-Bestand und Einstand werden abgeglichen ✔ | dto. |
| **Ablösung der alten Kette** | R-4 vorhanden (Umfang A/B offen) | dto. |

### 10.5 Die Punkte für unser Gespräch (offen, keine Ja/Nein-Fragen)

| # | Punkt | worum es geht |
|---|---|---|
| D1 | **Welche Kernwerte**, und mit welchem Gewicht? | BTC allein, BTC+ETH, SOL dazu? Fester Mix oder gewichtet? |
| D2 | **Was soll der Teilverkauf leisten?** | Gewinne sichern, Risiko senken, Geld für den nächsten Boden bereitlegen oder in Altcoins umschichten? Davon hängt ab, **woran** er gemessen wird |
| D3 | **Soll Spot BTC schlagen müssen?** | ⭐ Mein Vorschlag: ja, als Maßstab. Sonst ist es Risiko ohne Mehrwert |
| D4 | **Darf Altcoin-Spot ganz entfallen**, wenn die Grundrate gegen BTC nichts hergibt? | eine ehrliche Option, die vorab feststehen sollte |
| D5 | **Kapital je Geschäft** | Töpfe heute: Spot 4.000, Hebel 3.000 EUR. Hat die Akkumulation einen eigenen Topf? |
| D6 | **Deine Rolle** | Ob und wie viel bei dir (S-b). Was genau soll das System liefern: Ampel, Kandidaten, Teilverkaufs-Hinweis? |

### 10.6 Messungen, die G1 fachlich entscheidbar machen — Vorschlag, nicht gestartet

| # | Messung | beantwortet | Aufwand |
|---|---|---|---|
| **G1-M1** | **Deine Akkumulation aus dem Bitpanda-Buch** gegen regelmäßiges Kaufen mit gleichem Kapital und Zeitraum, dazu die tatsächlichen Kosten (= M-1) | *ergibt die heutige Akkumulation Sinn?* (dein *eher nicht*) | klein, Desktop |
| **G1-M2** | **Grundrate Altcoins gegen BTC** über 90/180/365/730 T: Verteilung, Anteil besser als BTC, Totalverluste; mit eingestellten Werten, je Epoche (E1/E2/E3) | *gibt es bei Altcoin-Spot überhaupt etwas zu holen?* | klein, Desktop |
| **G1-M3** | **Teilverkauf über Zyklen** bei BTC/ETH: z. B. ein Anteil bei *überhitzt*, Rückkauf in der Zone, gegen reines Halten. Beschreibend, 4–5 Zyklen | *bringt der Teilverkauf etwas, und wie viel kostet er im Aufwärtstrend?* | mittel |
| **G1-M4** | **Fallzahl auf deinem Horizont:** wie viele unabhängige Phasen tragen eine Spot-Regel auf 6–24 Monate | *ist eine Spot-Regel überhaupt messbar, oder bleibt nur Beschreibung?* | klein |

**Reihenfolge:** M1 und M2 zuerst. Sie sind schnell und rein **beschreibend**, mit kleinem Mehrfachtest-Risiko. Je nach Ergebnis M3 und M4. Jede bekommt vorher einen Messplan zur Abstimmung (Pflichtablauf).

### 10.7 Messplan G1-M1 und G1-M2 — VOR dem Lauf festgelegt (05.10.2026; Nutzer: *„zuerst G1-M1 und M2 messen, prüfen und gegenprüfen“*)

Beide Messungen sind **beschreibend**: Es wird keine Regel gewählt und keine Schwelle gesetzt. Gemessen wird nur am Desktop und nur lesend.

#### G1-M1 — dein tatsächliches Handeln aus dem Bitpanda-Buch

- **Daten:**
  - `Austauschordner/Notebook_Analysedaten/bitpanda_transaktionen.json` (Spot-Trades 13.09.2024 bis 01.08.2026, 6.149, alle in EUR). ⚠️ August bis Oktober 2026 fehlen; die Datei ist vom 03.08.
  - Kurse: Kraken EUR täglich (`tradinginfotool.db`, bis 19.07.2026); danach CoinMetrics USD × Wechselkurs vom 19.07.; für Altcoins `messdaten.db` USD.
- **Stichtag** 01.08.2026 (letzter Trade).
- **Menge:**
  - Mengen aus den Trades (Käufe − Verkäufe); Staking, Belohnungen und Umbuchungen zählen nicht, weil ihnen kein Geldfluss gegenübersteht.
  - Stablecoins (EURCV, EURC, USDC, USDT …) sind ausgenommen.
  - Werte ohne Kursreihe (Aktien, ETF, nicht bei Binance gelistete) werden nur gezählt (Anzahl, EUR-Umsatz).
- **Teil A — Kernwerte BTC und ETH:**
  - **A1 Kaufqualität:** EUR-gewichteter Durchschnittskaufpreis ÷ Durchschnittspreis bei täglich gleichem Betrag im selben Zeitraum (harmonisches Mittel der Tagesschlüsse vom ersten bis letzten Kauf). < 1 heißt billiger gekauft als regelmäßiges Kaufen.
  - **Nullwelt:** dieselben Beträge an zufälligen Tagen desselben Zeitraums, 1.000-mal; ausgewiesen wird der Rang.
  - **A2 Verkaufsqualität:** EUR-gewichteter Durchschnittsverkaufspreis ÷ arithmetisches Mittel der Tagesschlüsse im Verkaufszeitraum (> 1 heißt teurer verkauft). Dazu *Halten statt Verkaufen*: Wert der verkauften Menge am Stichtag gegen den Erlös.
  - **A3 Ergebnis:** Ergebnis in EUR (Erlöse + Bestandswert − Käufe) gegen zwei Gegenwelten:
    - (i) *dieselben Käufe, nie verkauft*;
    - (ii) *regelmäßiges Kaufen*: dasselbe **Netto**kapital (Käufe − Verkäufe, falls > 0) gleichmäßig monatlich vom ersten Monat bis zum Stichtag.
- **Teil B — Altcoin-Spot gegen BTC, je Coin mit Kursreihe:**
  - Methode **PME** (*public market equivalent*, Kaplan/Schoar): Jeder Geldfluss wird am selben Tag in BTC gespiegelt. Ein Kauf von x EUR Coin entspricht einem Kauf von x EUR BTC, ein Verkauf einem Verkauf von x EUR BTC.
  - **Vorteil gegen BTC** = Ergebnis Coin − Ergebnis BTC-Spiegel.
  - Restbestand zum Stichtagskurs. Fehlt der Kurs, gilt der letzte eigene Tradepreis; das wird gezählt und ausgewiesen.
  - Ausgewiesen werden die Summe, der Anteil der Coins vor BTC und die 10 größten Beiträge in beide Richtungen.
- **Kosten (M-1):**
  - Tradepreis ÷ Tagesschluss − 1, getrennt nach Kauf und Verkauf, Median und Quartile, für BTC, ETH und alle Kraken-EUR-Werte.
  - Geschätzte **Kosten je Hin- und Rückweg** = Median beim Kauf − Median beim Verkauf. Die Tagesbewegung mittelt sich über viele Trades heraus; das ist eine Schätzung mit Streuung.

#### G1-M2 — Grundrate Altcoins gegen BTC

- **Daten:** `messdaten.db`, Krypto, USD, **mit eingestellten Werten** (unverzerrt), 2017–2026-09-20.
- **Ausgenommen:**
  - BTC selbst;
  - Stablecoins: Median der täglichen Bewegung unter 0,2 %;
  - Hebeltoken mit den Endungen UP, DOWN, BULL, BEAR.
- **Starts:** jeder Monatserste ab 01.2019. **Horizonte:** 90, 180, 365, 730 T.
- **Je Coin mit Kurs am Start:** relativer Ertrag gegen BTC = (P(t+h)/P(t)) ÷ (BTC(t+h)/BTC(t)) − 1.
  - Endet die Reihe vor t+h (eingestellt), gilt der **letzte Kurs** und das Ereignis wird gezählt. Das ist eher zu günstig für den Coin, weil Einstellungen oft nahe null erfolgen.
- **Ausgewiesen je Epoche (E1 Start 2019–2020 · E2 2021 bis 10.01.2024 · E3 ab 11.01.2024) und Horizont:**
  - Median des relativen Ertrags;
  - Anteil vor BTC;
  - Ertrag eines gleich gewichteten Korbs aller Altcoins gegen BTC (Mittel je Start, dann Median über die Starts);
  - Anteil mit −50 % und −90 % in USD;
  - Anteil eingestellt;
  - **Zahl unabhängiger Starts** (nicht überlappend: Abstand ≥ h).
- **Auskunft:**
  - ETH getrennt;
  - nur die liquidere Hälfte (30-T-Umsatz am Start über dem Median);
  - nur deine gehandelten Coins.

#### Was daraus folgt (vorab)

- **M1 und M2 sind die Faktenbasis für das Gespräch G1** (D1–D6). Sie entscheiden nichts automatisch.
- **G1-M2 an die Frage D4 geknüpft:** Liegt der Anteil vor BTC auf 365 und 730 T in **allen drei** Epochen unter 50 % **und** der Korb-Median unter 0, dann gibt es **als Grundrate** bei Altcoin-Spot nichts zu holen. Ein Spot-Weg müsste dann eine Auswahl nachweisen, die diese Grundrate deutlich schlägt; sonst gilt D4 (Spot entfällt) als ernsthafte Option.

### 10.8 Ergebnis G1-M1 und G1-M2 (05.10.2026, nach dem vorab festen Plan §10.7)

Belege `Spot_Voranalyse_04_10/g1_m1_eigenes_handeln.py` / `g1_m2_grundrate_altcoins.py`, jeweils mit `.txt`, dazu die Gegenproben `g1_m1_gegenprobe.py` und `g1_m2_gegenprobe.py`.

#### Zwei Datenbefunde beim Prüfen (vor der Auswertung behoben)

1. **Die Liste `trades` enthält die Hebel-Eröffnungen.** Bei BTC sind 39 von 79 „Käufen“ in Wahrheit `margin_trading.open`. Maßgeblich ist deshalb `transaktionen`, nur Kauf und Verkauf **ohne** Margin-Markierung; das schließt 3.908 Hebelbuchungen aus.
2. **Coins aus geschlossenen Hebelpositionen** werden danach als **normale** Verkäufe gebucht: netto aus Spot TAO −68, LINK −622, SUI −3.495. Für Coins, die je gehebelt wurden (BTC, ETH und 9 Altcoins), sind Verkäufe und Restmengen **nicht belastbar**. Belastbar sind dort nur die Kaufqualität und die 50 Coins, die **nie** gehebelt wurden.
- ⚠️ Das berührt den bekannten Importer-Befund 2.679 (Hebelpositionen falsch eingeteilt): Aus den Bitpanda-Daten lassen sich Spot und Hebel **nicht** über die Markierung allein trennen.

#### G1-M1 — dein Handeln (13.09.2024 bis 01.08.2026)

| | Ergebnis | belastbar? |
|---|---|---|
| **BTC Kaufqualität** | 40 Spot-Käufe zu Ø 58.647 EUR gegen 76.149 EUR bei täglich gleichem Betrag: **0,770**. Zufallstage: Median 1,01, **Rang 0,00**, besser als jeder Zufallszug | ✔ |
| **ETH Kaufqualität** | 30 Käufe zu Ø 2.687 gegen 2.260 EUR: **1,189**, Rang 0,98, schlechter als fast jeder Zufallszug | ✔ |
| **SOL Kaufqualität** | 1,003, Rang 0,44: neutral | ✔ |
| BTC/ETH Verkäufe und Ergebnis | enthalten Hebel-Schließungen | ✗ |
| **Altcoin-Spot gegen BTC** (PME, 50 nie gehebelte Coins, Käufe 77.694 EUR) | Ergebnis **−46.573 EUR**; dieselben Geldflüsse in BTC **−16.525 EUR**; **Vorteil gegen BTC −30.048 EUR**. Nur **6 von 50** Coins vor BTC (nach Volumen 7 %) | ✔ (6 mit Notbewertung) |
| Auskunft Stichtag 20.09. | Vorteil gegen BTC **−39.463 EUR** (Restmengen unverändert angenommen) | Auskunft |
| ohne Kursreihe | 68 Coins, 34.875 EUR Umsatz (DEAI, TAI, ORAI …), nicht bewertet | — |
| **Kosten (M-1)** | Hin- und Rückweg: **BTC 0,56–0,81 %**, **Altcoins 2,48–2,49 %** (gegen Tagesschluss bzw. Tagesmitte, n 693/502). ETH ist unsicher (−0,51 / +2,76 %, n 29/42) | ✔ als Schätzung |

**Gegenprobe:** A1 BTC unabhängig 0,770. PME für XLM, KAS, APT und INJ am 13.07. gleich: +391/+390, −1.585, −1.638, −1.392 EUR.

#### G1-M2 — Grundrate Altcoins gegen BTC (525 Altcoins, davon 186 eingestellt)

| Epoche | 365 T: Median · vor BTC · Korb | 730 T: Median · vor BTC · Korb | unabh. Starts 365/730 |
|---|---|---|---|
| **E1 2019–2020** | −10,5 % · 46 % · **+72,8 %** | −7,3 % · 48 % · **+726 %** | 2 / 1 |
| **E2 2021–10.01.2024** | −45,8 % · 17 % · −27,0 % | −74,9 % · 8 % · −58,0 % | 4 / 2 |
| **E3 ab 11.01.2024** | **−67,1 % · 6 % · −56,8 %** | **−86,4 % · 4 % · −72,0 %** | 2 / 1 |

- **Auskunft:**
  - Die liquidere Hälfte zeigt dasselbe Bild.
  - Deine gehandelten Coins liegen etwas besser, aber E3 365 T: 10 % vor BTC, Korb −46,9 %.
  - ETH gegen BTC: E1 vorn (+56 % / +146 %), E2 −13 % / −33 %, E3 −8 % / −42 % (0 von 8 vor BTC auf 730 T).
- **Gegenprobe:**
  - Starts 2022-01-01 (298 Coins, −51,0 %, 13 % vor BTC) und 2024-02-01 (366 Coins, −65,3 %, 6 %) unabhängig gleich.
  - Der positive E1-Korb kommt aus wenigen Extremgewinnern der Altcoin-Saison 2021 (FTM ×515, MATIC ×190, DOGE ×113 …). Er bleibt **ohne** die drei Coins mit Verdacht auf Token-Umstellung (COCOS ×5.322, DREP, NPXS) positiv (+27,5 % / +117 %). Mit dem **Median** statt dem Mittel im Korb ist er negativ (−25,8 % / −8,9 %).
- **Folge nach der vorab festen Regel:** **NEIN, 4 von 6 Zellen.** E1 erfüllt die Bedingung nicht, weil ihr Korb positiv ist. Formal schließt die Grundrate Altcoin-Spot damit nicht aus.
- ⚠️ **Ehrlich dazu:** Nach der stehenden Vorgabe *Messfokus ab 2023/2024, ältere Jahre nur Auskunft* wäre E1 nur Auskunft. Dann wäre die Bedingung in **allen** übrigen Zellen erfüllt (E2, E3). Die Regel ist vorab so festgelegt, wie sie steht; die Lesart gehört ins Gespräch G1.

#### Was daraus für G1 folgt — und was nicht

| | |
|---|---|
| **Der typische Altcoin verliert gegen BTC** | in **jeder** Epoche und auf **jedem** Horizont, im ETF-Markt (E3) massiv: nach einem Jahr nur 6 % vor BTC, nach zwei Jahren 4 % |
| **Gewinn nur als Lotterie** | Ein breiter Korb schlug BTC nur 2019–2021, getragen von wenigen 50- bis 500-fachen Gewinnern. Seit 2021 verliert selbst der Korb |
| **Dein Altcoin-Spot** | hat gegen dieselben Geldflüsse in BTC rund **30.000 EUR** verloren; 6 von 50 Coins lagen vorn. Dazu kommen rund **2,5 %** Kosten je Hin- und Rückweg |
| **Deine BTC-Käufe** | ⭐ waren **gut getimt** (0,77, besser als jeder Zufallszug), deine ETH-Käufe schlecht (1,19). Für die Akkumulation heißt das: Das Kaufen der Kernwerte kann **schlechter oder besser** als regelmäßiges Kaufen laufen, je nach Wert |
| ⚠️ **Nicht** folgt | dass Altcoin-Spot **nie** trägt: E3 ist im Grunde **eine** Marktphase (1–2 unabhängige Fenster). Eine neue Altcoin-Saison ist nicht ausgeschlossen, aber **nicht belegt** |
| ⚠️ **Nicht** belastbar | deine BTC/ETH-**Verkäufe** und Ergebnisse, weil sie mit dem Hebel vermischt sind; die Daten nach dem 01.08. fehlen |

## 11. Breiter denken — das Schichtenmodell für Krypto-Spot und Akkumulation (05.10.2026; E-67)

Nutzer 05.10.: *„Schalter A setzen, dann mit D1 und D2 starten. Wichtig: Wenn wir alles anhalten, brauchen wir Alternativen. Zuerst bauen wir Krypto fertig, dann die Multiasset-Schiene. Deine Anmerkung zu BTC und Altcoins finde ich gut – aber meines Erachtens ist das ein Auftrag für das Regelwerk: Welche Spotwerte, mit welcher Diversifikation bringen mehr Rendite und schlagen BTC. Schwierig – OB und WIEVIEL Rendite über Altcoins möglich ist, hängt am Zeitpunkt des Kaufes; meistens ist antizyklisch kaufen und auch korrekt verkaufen zielführend, manchmal können kurzfristige Einstiege kurz nach dem Bärenmarkt oder bei Korrekturen die bessere Wahl sein. Ich denke, wir müssen etwas breiter denken, wie wir die Probleme angehen können.“*

### 11.1 Meine Einschätzung als Fachmann

**Du hast recht, und unsere Messungen stützen das:**
- Die Grundrate der Altcoins hängt stark an der **Marktphase**: Ein Korb lag 2019–2020 vorn, 2021–2026 klar hinten (§10.8).
- Beim Hebel war das **Regime zwölfmal wichtiger als die Lage** (2.598).
- Ob es bei Altcoins etwas zu holen gibt, entscheidet also zuerst **das Wann**, erst danach **das Welche**.

**Die Schwierigkeit, ehrlich:**
- Phasen sind **selten**. Seit 2019 gab es eine echte Altcoin-Saison, und der Marktzustand war vorab nicht besser als Zufall zu erkennen (2.599).
- Das Klima erkennt den Boden, meldet die Wende aber erst 30–78 Tage später (§8.7).
- **Eine Regel, die die Phase vorhersagt, ist mit unseren Daten nicht belegbar.**

**Daraus folgt der Ansatz: zwei Arten von Fragen trennen.**

| | Fragen **über die Phase** | Fragen **innerhalb einer Phase** |
|---|---|---|
| Beispiele | Beginnt eine Altcoin-Saison? Ist das der Boden? | Welche Coins? Wie breit streuen? Antizyklisch oder nach der Korrektur einsteigen? Wann verkaufen? |
| Fallzahl | wenige Phasen | **viele**: Hunderte Coins × viele Tage je Phase |
| Behandlung | **Fakt und Ampel**, du gewichtest (S-b, *übergeordnete Kräfte gewichten*) | **messbar**, mit Nullwelt, je Phase getrennt, Maßstab **BTC halten** |

### 11.2 Das Schichtenmodell — Vorschlag für das Spot-Regelwerk Krypto

| Schicht | Frage | Messbarkeit | bisheriger Stand |
|---|---|---|---|
| **S1 Klima und Phase** | BTC-Zyklus (Zone, Wende, überhitzt) und **Altcoin-Phase** (BTC-Dominanz im Trend, ETH/BTC, Breite) | beschreibend, Fakt | Klima gebaut (§8); Altcoin-Phase noch nicht |
| **S2 Akkumulation der Kernwerte** | D1 welche und wie gewichtet, D2 Teilverkauf | wenige Zyklen, beschreibend; Kaufseite gemessen | regelmäßiges Kaufen ist nicht zu schlagen (F2/F3); deine BTC-Käufe 0,77 |
| **S3 Auswahl der Altcoins** | Welche schlagen BTC **innerhalb** der Phase: relative Stärke gegen BTC, Liquidität, Überleben? | **gut messbar** (Querschnitt je Phase) | M-0 auf 20/90 T nichts; auf deinem Horizont ungemessen |
| **S4 Einstiegsform** | (a) antizyklisch in der Zone · (b) **früh nach Bärenmarkt oder Korrektur im Aufwärtstrend** (deine Idee) · (c) Ereignis je Asset | gut messbar als Ereignis × Phase | (a) gemessen ohne Auswahl; (b) ungemessen |
| **S5 Ausstieg und Teilverkauf** | Bei Altcoins **entscheidend**, weil die Gewinne sonst zurückgegeben werden (E2/E3) | messbar je Ereignis | ungemessen |
| **S6 Streuung und Größe** | Die Gewinne kamen als **Lotterie**, von wenigen 100- bis 500-fachen Coins: viele kleine Positionen mit konsequentem Ausstieg oder wenige große? | gut messbar (Korb-Simulation) | ungemessen |

⭐ **Der Kern für Altcoin-Spot ist die Verbindung S3 × S4 × S5 × S6 innerhalb einer Phase**, gemessen gegen BTC halten nach Kosten (~2,5 % je Hin- und Rückweg). Das ist wie beim Hebel: *der Einzelbeitrag ist schwach, die Kombination ist die Anwendung*.

### 11.3 Reihenfolge (Nutzer: Krypto zuerst, dann Multiasset)

1. **S2 Akkumulation (D1, D2):** jetzt im Gespräch.
2. **S1 Altcoin-Phase** als Fakt dazubauen: BTC-Dominanz, ETH/BTC, Breite. Die Daten sind da.
3. **S3–S6 gemeinsam** als Korb-Simulation je Phase (E1/E2/E3 getrennt), mit eingestellten Werten, Kosten und Maßstab BTC.
   - Erst das zeigt, ob deine Einstiegsform (b) und eine Streuung die Grundrate schlagen.
   - Ein Messplan dafür kommt vorab zur Abstimmung.
4. Danach die **Multiasset-Schiene**.

### 11.4 Alternativen für die angehaltene Kette (O27)

| weggefallen (Schalter A) | Ersatz |
|---|---|
| Krypto KAUFEN/NACHKAUFEN | **bewusst nichts.** NACHKAUFEN war gemessen schädlich (V-2), dein Altcoin-Spot −30.048 EUR gegen BTC |
| Krypto-Verkaufs- und Bestands-Sammelmail | ⭐ **Übergangsvorschlag: eine Fakt-Mail *Bestand und Klima*** (täglich oder wöchentlich). Inhalt: Klima-Ampel BTC (Zone, Wende, überhitzt), Kernwerte (MVRV-Perzentil, Abstand zum Hoch), jeder Altcoin im Bestand **gegen BTC seit Kauf**. **Kein Auslöser**, nur Fakt. Baubedarf: MVRV am NB (CoinMetrics ist dort für Börsenflüsse schon angebunden) |
| Führung echter Hebelpositionen (alte Kette) | Für REGEL0-Trades gibt es die Ausstiegserinnerung. **Manuelle** Hebelpositionen außerhalb der REGEL0 haben bis O13 keine Führungsmail; heute ist keine offen |
| Aktien, Rohstoffe, ETF, Absicherung | ruhen bis zur Multiasset-Schiene. Bitpanda-Abgleich und Stop-Nachzieh 07:15 laufen weiter |

### 11.5 Einstieg in D1 und D2 — die Fakten, die wir haben

**D1 — welche Kernwerte, wie gewichtet?**

| Fakt | Quelle |
|---|---|
| ETH gegen BTC: 2019–2020 vorn (365 T +56 %, 730 T +146 %), **seit 2021 hinten** (E2 −13/−33 %, E3 −8/−42 %, 0 von 8 Starts vorn auf 730 T) | G1-M2 |
| Deine Kaufqualität: BTC **0,77** (sehr gut), ETH **1,19** (schlecht), SOL 1,00 | G1-M1 |
| Dein Bestand am 01.08.: BTC 0,05, ETH 0,96 (überwiegend gestakt), SOL 5,9 (gestakt) | Bitpanda |

- **Mögliche Formen:** (i) nur BTC · (ii) BTC und ETH fest, z. B. 70/30 · (iii) BTC, ETH, SOL · (iv) dynamisch nach relativer Stärke (dann ist es schon Auswahl, S3).
- ⚠️ Seit 2021 hat BTC allein alles andere geschlagen. Das ist **eine** Phase; eine Gewichtung von ETH oder SOL ist deshalb eine **Bewertung, kein Fakt**.

**D2 — was soll der Teilverkauf leisten?** Der Zweck bestimmt den Maßstab:

| Zweck | Maßstab |
|---|---|
| (a) Risiko senken | kleinerer größter Rückgang bei vertretbarem Ertragsverzicht |
| (b) Geld für den nächsten Boden | Endbestand **in BTC-Stück** (mehr Stück durch Rückkauf in der Zone) |
| (c) Umschichten in Altcoins in einer Altcoin-Saison | Ertrag gegen BTC halten (S1 × S3) |
| (d) Gewinne entnehmen | gesicherter EUR-Betrag |

⚠️ Aus F3 bekannt: *überhitzt* kam 2017, 2021 und 2024 **früh**; danach stieg der Kurs weiter. Ein Teilverkauf muss deshalb **gestaffelt** sein. Ein Rückkauf in der Zone ist Teil der Regel, nicht nachgelagert.

## 12. Messplan D1-M und D2-M — Kernwerte und Teilverkauf, VOR der Messung (06.10.2026; E-68)

Nutzer 06.10.: *„D1 – BTC, ETH und Solana. D2 – ja b und d jedenfalls, a und c eher später, denke ich. Messplan für alle relevanten Fälle.“*

### 12.1 Vorprüfung (keine Erträge; `Spot_Voranalyse_04_10/d_vorpruefung.py`)

- **Kurse:** BTC und ETH aus CoinMetrics (ab 2010 bzw. 07.2015, bis 04.10.2026); SOL aus `messdaten.db` (ab **11.08.2020**, bis 20.09.2026).
- **Klima q (BTC, wie F3)**, Tage über der Stufe:

| Jahr | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| max q | 0,49 | 0,86 | **0,98** | 0,92 | 0,72 | 0,92 | **0,97** | 0,66 | 0,49 | 0,86 | 0,84 | 0,49 |
| Tage ≥ 0,80 / 0,90 / 0,95 | 0 | 6/0/0 | **325/171/72** | 14/2/0 | 0 | 43/6/0 | **175/77/14** | 0 | 0 | 45/0/0 | 53/0/0 | 0 |
| Tage ≤ 0,20 (Zone) | 263 | 0 | 0 | 42 | 105 | 9 | 0 | 215 | 175 | 0 | 0 | 116 |

⚠️ **Im ETF-Markt (2024–25) kam q nie über 0,86.** Stufen ab 0,90 hätten dort nie ausgelöst. Deshalb gehört eine Variante **nur mit der ersten Stufe** in den Plan. Die 0,80 aus 2020 lag vor dem Anstieg 2021, das ist das bekannte Risiko *zu früh*.

### 12.2 D1-M — Gewichtung der Kernwerte (Aufbau durch regelmäßiges Kaufen, gemessen nicht schlagbar, F2/F3)

| | |
|---|---|
| **Zeitraum** | gemeinsam ab **01.09.2020** (SOL) bis 20.09.2026. Auskunft: BTC/ETH ab 2017 |
| **Mischungen** | **M0** 100 % BTC (Maßstab) · **M1** je ⅓ · **M2** 70/20/10 (etwa nach Marktgewicht) · **M3** 50/30/20 · **M4** 50/50/0 (nur BTC/ETH, Bezug) |
| **Ausgleich** | **R0** nie ausgleichen (Zufluss nach Zielmix) · **R1** über die Zuflüsse: die neue Rate geht in den untergewichteten Wert, **ohne Verkauf** (steuerneutral) · **R2** jährlich auf den Zielmix, **mit** Verkauf |
| **Zufluss** | 1 Einheit am Monatsersten; keine Gebühren (Regel 2) |
| **Startjahre** | 01.09.2020, 2021, 2022, 2023, 11.01.2024 (ETF-Markt) |
| **Ausgewiesen** | Endvermögen ÷ M0 · größter Rückgang (Vermögen ÷ eingezahlt) · Anteil Monatsenden ≥ M0 · Zahl der Verkäufe (R2) |
| **Empfehlungsregel (vorab)** | Die Mischung mit dem höchsten **Median** von Endvermögen ÷ M0 über die Starts, **sofern** ihr Median-Rückgang höchstens 5 Pp schlechter ist als bei M0. Bei Gleichstand die einfachere (R0 vor R1 vor R2) |

### 12.3 D2-M — Teilverkauf (b) und Entnahme (d), je Kernwert

| | |
|---|---|
| **Auslöser** | Klima q aus **BTC** (F3, wachsend) für **alle drei** Werte; bekannt am Tagesschluss t, ausgeführt zum Schluss t+1 |
| **Stufen** | 0,80 / 0,90 / 0,95. Jede Stufe löst **einmal je Zyklus** aus; erneut erst nach einer Zone (q ≤ 0,20) |
| **Zufluss** | 1 Einheit am Monatsersten, nie unterbrochen (wie D1) |
| **Gegenwelt H0** | dieselben Käufe, nie verkaufen |

**Die Fälle:**

| Fall | Verkauf | Rückkauf |
|---|---|---|
| **b1** | 10 % des Bestands je Stufe | alles bei der ersten Zone (q ≤ 0,20) |
| **b2** | 10 % je Stufe | gestaffelt: ⅓ bei q ≤ 0,20 / 0,10 / 0,05; der Rest nach 12 Monaten ohne tiefere Stufe (damit das Geld nicht unbegrenzt liegt, F2) |
| **b3** | 20 % je Stufe | wie b2 |
| **b4** | **nur Stufe 0,80**, 20 % | wie b2 (der Fall des ETF-Markts) |
| **d1** | 10 % je Stufe | **kein Rückkauf**: Entnahme |
| **d2** | 20 % je Stufe | Entnahme |

| | |
|---|---|
| **Zeiträume, Starts** | BTC ab 2015 (Starts 2015, 2017, 2019, 2021, 2023, 11.01.2024) · ETH ab 2017 (2017, 2019, 2021, 2023, 2024) · SOL ab 09.2020 (2020-09, 2021, 2023, 2024) |
| **Ausgewiesen (b)** | ⭐ **Endbestand in Stück ÷ H0** (das Ziel von b) · Endvermögen ÷ H0 · größter Rückgang · ungenutztes Geld am Ende · Verkäufe und Rückkäufe · Stück ÷ H0 **am Ende jeder Zone** (je Zyklus) |
| **Ausgewiesen (d)** | entnommener Betrag · Restbestand plus Entnahme ÷ H0 (was die Entnahme gekostet hat) · Anteil des Eingezahlten zurückgeholt · größter Rückgang |
| **Auskunft** | realisierte Gewinne je Verkauf (für deine Steuerprüfung; die Steuer selbst rechne ich nicht) · D1 × D2: die nach D1 empfohlene Mischung mit b2 |
| **stimmig (b), vorab** | Stück ÷ H0 > 1 bei **BTC und ETH** in **≥ 2/3** der Starts **und** beim Start 11.01.2024 nicht unter 0,95. SOL nur Auskunft (kurze Reihe) |
| **(d)** | kein stimmig/nicht: Die Entnahme entscheidest du; die Messung zeigt den **Preis** |

### 12.4 Ehrlich vorab

- **Wenige Zyklen:** BTC hat Hochs 2017, 2021 und 2024/25, ETH zwei, SOL einen. Das ist **Beschreibung**, kein Nachweis.
- **Mehrfachtesten:** Es ist der vierte Blick auf das BTC-Klima, aber eine **andere Frage** (Ausstieg statt Einstieg). Die Stufen sind vorab fest und werden nicht nachgestellt.
- **Stichtag:** Die Reihe endet im Herbst 2026 nach einer Zone (02.–08.2026). Varianten mit Rückkauf sind dadurch eher **begünstigt**; das wird ausgewiesen (Ergebnis auch zum Ende jeder Zone).
- (a) Risiko senken und (c) Umschichten folgen später (E-68).

### 12.5 Änderungen am Messplan VOR der Messung (06.10.2026; Nutzer: *„möchte hier BTC, ETH und SOL in einem sinnvollen Verhältnis“* · *„ja, mit deinem Vorschlag können wir starten“*)

| | vorher (§12.2) | jetzt | Grund |
|---|---|---|---|
| Mischungen | M1 ⅓ · M2 70/20/10 · M3 50/30/20 · M4 50/50/0 | **V1** ⅓ · **V2** 70/20/10 (BTC-lastig) · **V3** 50/30/20 · **V4 nach Schwankung** | M4 entfällt, weil SOL dazugehört (E-68). V4 ist das einzige Verhältnis, das aus den Daten kommt statt aus einer Meinung |
| V4 Regel | — | Gewicht je Wert ∝ 1 / Schwankung der Tagesrenditen der **letzten 365 Tage** (mindestens 30 Tage) am Vortag des Kaufs; neu bei jedem Kauf; kausal | Wer stärker schwankt, bekommt weniger |
| erster Start D1 | 01.09.2020 | **01.10.2020** | V4 braucht ≥ 30 Tage SOL-Historie (SOL ab 11.08.2020) |
| Maßstab | M0 100 % BTC | unverändert, **nur als Maßstab** | |

D2-M bleibt wie §12.3.

### 12.6 Ergebnis D1-M und D2-M (06.10.2026, nach dem vorab festen Plan §12 und §12.5)

Beleg `Spot_Voranalyse_04_10/d_kern_teilverkauf.py` → `.txt`.

**Gegenprobe** (`d_gegenprobe.py`, eigene einfache Schleife): D1 V2 R0 ab 2021 = **1,00** und D2 BTC b1 ab 2017 = **0,950**, beide gleich.

#### D1 — Verhältnis BTC/ETH/SOL (Endvermögen ÷ 100 % BTC; Ende 20.09.2026)

| Fall | Start 10.2020 | 2021 | 2022 | 2023 | 11.01.2024 | **Median** | größter Rückgang (Median; BTC −59 %) |
|---|---|---|---|---|---|---|---|
| V1 ⅓ je, nie ausgleichen | 1,43 | 1,13 | 0,91 | 0,98 | 0,91 | 0,98 | −75 % |
| V1, Ausgleich über Raten | 1,52 | 1,17 | 0,97 | 1,01 | 0,92 | 1,01 | −73 % |
| V1, jährlich ausgleichen | 2,09 | 1,78 | 1,06 | 1,03 | 0,90 | 1,06 | −73 % |
| **V2 70/20/10**, nie | 1,10 | 1,00 | 0,94 | 0,97 | 0,96 | 0,97 | −63 % |
| **V2**, über Raten | 1,20 | 1,03 | 0,97 | 0,99 | 0,98 | 0,99 | −62 % |
| **V2**, jährlich | 1,37 | 1,24 | 1,00 | 0,99 | 0,96 | **1,00** | **−62 %** |
| V3 50/30/20, jährlich | 1,70 | 1,48 | 1,02 | 1,00 | 0,93 | 1,02 | −67 % |
| V4 nach Schwankung (heute 43/30/27), jährlich | 1,57 | 1,46 | 1,00 | 0,97 | 0,92 | 1,00 | −68 % |

- **Nach der vorab festen Regel: V2 70/20/10 mit jährlichem Ausgleich.** Der Median liegt bei 1,00 × BTC, der Rückgang nur 3 Pp über BTC. Alle Mischungen mit mehr ETH/SOL fallen heraus, weil ihr Rückgang mehr als 5 Pp schlechter ist.
- **V2 über die Raten** (steuerneutral, ohne Verkauf) liegt praktisch gleichauf (0,99, −62 %). Der Unterschied kommt nur aus den Starts vor 2021.
- **Kein Verhältnis schlägt BTC seit 2022:** Bei Starts 2022–2024 liegen alle Mischungen bei 0,89–1,06. Der Vorteil früher Starts kommt aus **einer** Phase, dem Anstieg von SOL und ETH 2021.

#### D2 — Teilverkauf (b): Stück am Ende ÷ nie verkaufen

| | BTC (Starts 2015 / 17 / 19 / 21 / 23 / 24) | ETH (2017 / 19 / 21 / 23 / 24) | SOL (2020 / 21 / 23 / 24) |
|---|---|---|---|
| b1 10 %, alles zurück | 0,81 · 0,95 · 0,98 · 0,99 · 1,00 · 1,00 | 0,87 · 0,93 · 1,04 · 1,03 · 1,01 | 0,92 · 0,97 · 1,03 · 1,01 |
| b2 10 %, gestaffelt | 0,87 · 1,00 · 1,01 · 0,98 · 0,98 · 1,00 | 0,89 · 0,93 · 1,02 · 1,01 · 1,00 | 0,90 · 0,95 · 1,01 · 1,00 |
| b3 20 %, gestaffelt | 0,74 · 0,97 · 1,00 · 0,95 · 0,96 · 0,99 | 0,80 · 0,87 · 1,03 · 1,03 · 1,01 | 0,81 · 0,91 · 1,02 · 1,00 |
| b4 nur Stufe 0,80, 20 % | 0,78 · 0,89 · 0,91 · 0,95 · 0,96 · 0,99 | 0,89 · 0,95 · 1,04 · 1,03 · 1,01 | 0,97 · 0,98 · 1,02 · 1,00 |

- **Nach der vorab festen Regel: kein Fall stimmig.** Der Teilverkauf nach dem BTC-Klima bringt **nicht verlässlich mehr Stück**.
- **WORAN, an den Zyklen nachgesehen (b2, BTC ab 2015):**
  - Verkauft wurde **12/2016 bei ~900 $** (Stufe 0,80), zurückgekauft 2018/19 bei 3.000–4.000 $: danach 0,84.
  - Verkauft **11/2020 bei ~18.000 $**, zurückgekauft 2022 bei 30.000 bis 16.000 $: danach 0,69, nach 2023 0,90.
  - Verkauft **03/2024 bei ~67.000 $**, zurückgekauft 2026 bei ~65.000 $: 0,87.
  - ⇒ **„Überhitzt“ kommt zu früh**, wie schon in F3. Der Kurs steigt danach meist noch stark, der Rückkauf in der nächsten Zone liegt **über** dem Verkaufspreis.
- **Im ETF-Markt** (Start 2024) ist alles neutral (0,99–1,01). Es gab nur eine Stufe (0,80) und einen Rückkauf.
- **Größter Rückgang:** etwas kleiner als beim Halten (z. B. BTC −76 % gegen −79 %), weil Geld wartet. Das ist teils mechanisch.

#### D2 — Entnahme (d): Rest plus Entnommenes ÷ nie verkaufen

| | BTC (2015 / 17 / 19 / 21 / 23 / 24) | ETH (2017 / 19 / 21 / 23 / 24) | SOL (2020 / 21 / 23 / 24) |
|---|---|---|---|
| d1 10 % je Stufe | 0,62 · 0,78 · 0,86 · 0,98 · 0,99 · 1,00 | 0,76 · 0,87 · 1,01 · 1,01 · 1,00 | 0,89 · 0,94 · 1,01 · 1,00 |
| entnommen (in % des Eingezahlten) | 544 % · 116 % · 50 % · 12 % · 7 % · 1 % | 183 % · 69 % · 11 % · 6 % · 1 % | 55 % · 32 % · 16 % · 1 % |
| d2 20 % je Stufe | 0,38 · 0,62 · 0,75 · 0,95 · 0,97 · 0,99 | 0,58 · 0,75 · 1,02 · 1,02 · 1,01 | 0,80 · 0,90 · 1,02 · 1,00 |

- **Entnahme kostet auf lange Sicht viel Ertrag, sichert aber echtes Geld:** Ab 2015 wurden beim BTC das **5,4-Fache des Eingezahlten** entnommen, dafür lag das Gesamtergebnis 38 % unter Halten. Bei Starts ab 2021 kostet sie fast nichts (0,98–1,00).
- **Ob entnommen wird, entscheidest du** (E-68). Die Messung zeigt den **Preis**.

#### Zwischenfazit zum Ziel

| | Ergebnis | Folge |
|---|---|---|
| **D1** | **70/20/10 (BTC/ETH/SOL)** ist das gemessen sinnvolle Verhältnis: so gut wie BTC allein, ETH und SOL sind dabei, und das Zusatzrisiko ist gering (+3 Pp). Ausgleich über die Raten ist steuerneutral und fast gleich gut | Vorschlag für den Aufbau: 70/20/10, **Ausgleich über die Raten** (R1) statt jährlichem Verkauf; der Unterschied von 0,01 rechtfertigt keine Verkäufe und Steuern |
| **D2 (b)** | **nicht belegt.** Der Auslöser „überhitzt“ kommt zu früh | Nach E-63: WORAN = Zeitpunkt. Eine **Fassung 2** müsste später verkaufen, z. B. erst, wenn q von über 0,90 wieder **fällt** (die Überhitzung kippt). ⚠️ Das wäre ein zweiter Blick auf dieselben 2–3 Zyklen und damit nur Beschreibung |
| **D2 (d)** | Kosten und gesicherter Betrag sind jetzt bekannt | deine Entscheidung; das System kann den Zeitpunkt als **Fakt** melden (Klima-Ampel *überhitzt*) |

### 12.7 Regeln und Funktionsweise — in Klartext (für den Nutzer)

**1. Woher die Zahl „Klima q“ kommt**
- Täglich aus BTC berechnet, aus drei Zutaten:
  - **MVRV:** Kurs gegen den Durchschnittseinstand aller BTC-Halter;
  - der **Abstand zum bisherigen Hoch**;
  - der **Abstand zum 200-Wochen-Schnitt**.
- Jede Zutat wird mit **allen Tagen seit 2013** verglichen (Perzentil). q ist der Mittelwert der drei.
- **q = 0,80** heißt: *teurer als an 80 % aller bisherigen Tage*. **q = 0,20** heißt: *billiger als an 80 % aller Tage*.
- q ist am Abend eines Tages bekannt; gehandelt wird **am nächsten Tag** zum Tagesschluss. So gibt es keinen Blick in die Zukunft.

**2. Aufbau (D1)**
- Jeden Monatsersten wird **derselbe Betrag** investiert.
- Er wird nach dem Zielverhältnis auf BTC, ETH und SOL verteilt. Gemessen ist **70/20/10** als sinnvolles Verhältnis.
- **Ausgleich über die Raten:** Hat sich ein Anteil durch Kursbewegungen vom Ziel entfernt, geht die neue Rate zuerst in den Wert, der zu wenig hat. **Verkauft wird dabei nie.**

**3. Teilverkauf (D2b) — so war er gemessen, und so hätte er gewirkt**
- **Verkauf:**
  - Steigt q über **0,80**, dann über **0,90**, dann über **0,95**, wird jedes Mal ein Teil des Bestands verkauft (10 % oder 20 %).
  - Jede Stufe nur **einmal je Zyklus**. Wieder scharf wird sie erst nach der nächsten Zone (q ≤ 0,20).
- **Rückkauf:** in der Zone, entweder auf einmal (b1) oder in drei Teilen bei q ≤ 0,20 / 0,10 / 0,05 (b2–b4). Was nach 12 Monaten noch übrig ist, wird gekauft.
- **Ergebnis:** In der Vergangenheit hätte das **weniger** Coins gebracht, weil zu früh verkauft wurde.

**4. Entnahme (D2d)**
- Gleiche Verkaufsstufen, aber das Geld bleibt draußen.
- Gemessen ist, wie viel du entnimmst und was es gegenüber Halten kostet.

**5. Was in den Zahlen NICHT enthalten ist**
- **Gebühren und Steuern** (Regel 2). Jeder Verkauf kann bei dir steuerpflichtig sein; die realisierten Gewinne je Verkauf stehen im Beleg.
- **Zinsen** auf wartendes Geld (0 %).
- Die Daten **nach dem 20.09.2026** (SOL) bzw. 04.10.2026 (BTC, ETH).

**6. Wie belastbar das ist**
- **Wenige Zyklen:** BTC 3, ETH 2, SOL 1–2. Alles ist **Beschreibung**, kein Nachweis für die Zukunft.
- **Rückschau:** Das Verhältnis 70/20/10 war in der Vergangenheit sinnvoll. Ob ETH und SOL künftig mithalten, sagt es nicht.

### 12.8 Messplan D2 Fassung 2 — verkaufen, wenn die Überhitzung KIPPT, VOR der Messung (06.10.2026; Nutzer: *„1 ja, 2 Fassung 2 messen, prüfen und gegenprüfen“*)

**Abgestimmt:** Aufbau **70/20/10** mit **Ausgleich über die Raten** (R1).

**Begründung der Fassung 2** (E-63, aus der Ursache in §12.6): *„Überhitzt“ kommt zu früh.* Fassung 2 verkauft erst, wenn q nach der Überhitzung **wieder fällt**. Alles andere bleibt wie §12.3: Rückkauf gestaffelt wie b2, Zufluss, Ausführung t+1, Maßstab H0, Kriterium *stimmig*.

| Fall | scharf ab | Verkauf (je 10 % des Bestands) |
|---|---|---|
| **K1** | q ≥ 0,90 | beim Fall unter 0,85 · 0,75 · 0,65 |
| **K2** | q ≥ 0,80 | beim Fall 0,10 · 0,20 · 0,30 unter das **Zyklushoch von q** |
| dK1 / dK2 | wie K1/K2 | Entnahme statt Rückkauf (Preis der Entnahme mit späterem Zeitpunkt) |
| Auskunft | — | K1/K2 mit 20 % je Stufe |

Wieder scharf werden die Stufen erst nach einer Zone (q ≤ 0,20), wie in Fassung 1.

**Vorprüfung, nur Klima und Datum** (`d2f2_vorpruefung.py`):
- **K1** verkauft 06./11.01.2017 und 21.01. / 16.05. / 19.05.2021.
- **K2** verkauft 06.01. / 11.01.2017 und 30.01.2018, dann 21.01. / 15.05. / 19.05.2021, dann 19.03. / 01.05. / 05.08.2024.

⚠️ **Offen, und vor der Messung bekannt:**
- Beide verkaufen schon im **Januar 2017** (kurzer Ausschlag im Dezember 2016). Weil jede Stufe nur einmal je Zyklus auslöst, bleibt für das Hoch im Dezember 2017 nichts übrig.
- Die Regeln werden **nicht** nachgestellt, um bekannte Hochs zu treffen; das wäre Kurvenanpassung mit Wissen aus der Zukunft.
- **Zweiter Blick** auf dieselben 2–3 Zyklen: Das Ergebnis ist **Beschreibung**.

### 12.9 Ergebnis D2 Fassung 2 — Verkauf beim Kippen (06.10.2026, nach §12.8)

Beleg `Spot_Voranalyse_04_10/d2_fassung2.py` → `.txt`.

**Gegenprobe** (`d2f2_gegenprobe.py`, eigene Schleife): BTC K1 ab 2017 = **1,164**, ETH K2 ab 2019 = **1,203**, beide gleich.

**(b) Stück am Ende ÷ nie verkaufen:**

| | BTC (2015 / 17 / 19 / 21 / 23 / 24) | ETH (2017 / 19 / 21 / 23 / 24) | SOL (2020 / 21 / 23 / 24) |
|---|---|---|---|
| Fassung 1 b2 (zum Vergleich) | 0,87 · 1,00 · 1,01 · 0,98 · 0,98 · 1,00 | 0,89 · 0,93 · 1,02 · 1,01 · 1,00 | 0,90 · 0,95 · 1,01 · 1,00 |
| **K1** (ab 0,90, Fall unter 0,85/0,75/0,65) | 0,99 · **1,16** · **1,14** · 1,01 · 1,00 · 1,00 | **1,10** · **1,15** · 1,02 · 1,00 · 1,00 | 1,03 · 1,03 · 1,00 · 1,00 |
| **K2** (ab 0,80, Fall unter das Zyklushoch) | 1,10 · 1,15 · 1,04 · 0,93 · 0,94 · 0,98 | **1,86** · 1,20 · 1,05 · 1,01 · 1,00 | 1,16 · 1,15 · 1,09 · 1,02 |

- **Nach der vorab festen Regel: beide nicht stimmig.**
  - **K1:** BTC liegt nur in 3 von 6 Starts über 1. Bei den Starts 2023 und 2024 gab es **keinen Verkauf** (q kam nie über 0,90), Ergebnis genau 1,000. ETH 3 von 5.
  - **K2:** ETH ✔ und SOL ✔, aber BTC 3 von 6. Die jüngeren Starts liegen bei 0,93–0,98.
- **Im Vergleich zu Fassung 1 deutlich besser:**
  - **K1** ist nie spürbar schlechter als Halten (BTC schlechtestenfalls 0,99) und in den Zyklen 2017/2021 bis zu 16 % besser.
  - K1 handelt **selten**: nur bei echter, starker Überhitzung. Sonst ist es dasselbe wie Halten.
- **WORAN K2:**
  - Im ETF-Markt verkaufte K2 03.–08.2024 bei 68.000 / 59.000 / 56.000 $. Zurückgekauft wurde 2026 bei ~60.000–70.000 $, also kein Vorteil.
  - Am Stichtag warten noch **21 %** des Eingezahlten auf den Rückkauf (zweite Zone ≤ 0,05 kam nicht, Frist 02/2027). Das unfertige Ende drückt die jüngeren Starts.
- **2017:** Beide verkauften im **Januar 2017** (kurzer Ausschlag). Beim Start 2015 kostete das, bei späteren Starts kaum, weil der Bestand damals klein war.

**(d) Entnahme mit dem späteren Zeitpunkt, Rest + Entnommenes ÷ Halten:**

| | BTC | ETH | SOL |
|---|---|---|---|
| Fassung 1 d1 | 0,62 · 0,78 · 0,86 · 0,98 · 0,99 · 1,00 | 0,76 · 0,87 · 1,01 · 1,01 · 1,00 | 0,89 · 0,94 · 1,01 · 1,00 |
| **dK1** | 0,66 · 0,85 · 0,90 · 0,99 · 1,00 · 1,00 | 0,91 · 0,97 · 1,00 · 1,00 · 1,00 | 0,87 · 0,93 · 1,00 · 1,00 |
| **dK2** | 0,62 · 0,77 · 0,84 · 0,93 · 0,95 · 0,98 | 0,92 · 1,00 · 1,02 · 1,01 · 1,00 | 0,97 · 1,03 · 1,09 · 1,02 |

Mit dem späteren Zeitpunkt (dK1) kostet die Entnahme **weniger** als in Fassung 1.

#### Zwischenfazit

| | |
|---|---|
| **Ergebnis** | Die Ursache aus Fassung 1 (zu früh) war richtig erkannt: Verkaufen beim **Kippen** hilft deutlich, vor allem K1. **Nach der vorab festen Regel ist es trotzdem nicht belegt**, weil BTC nicht in 2/3 der Starts vorne liegt |
| ⚠️ **Ehrlich** | zweiter Blick auf dieselben 2–3 Zyklen. Das Ergebnis von K1 hängt praktisch an **einem** Ereignis: 2021 verkauft bei 33.000–46.000 $, zurückgekauft 2022 bei 30.000–16.000 $ |
| **Was daraus folgt** | K1 als **Hinweis** statt als Regel: *„Die Überhitzung kippt, Teilverkauf erwägen“* als Fakt in der Mail, samt der gemessenen Wirkung. Den Verkauf entscheidest du (passt zu (d)). Automatisch handeln lässt sich das nicht begründen |
| **Was NICHT folgt** | K2 im ETF-Markt: Das Klima erreicht dort keine starke Überhitzung, die Verkäufe 2024 brachten nichts |

### 12.10 Regeln in Klartext — Ergänzung Fassung 2 (für den Nutzer)

- **K1 *„die starke Überhitzung kippt“***
  - Das Klima q steigt einmal über **0,90**: Das ist starke Überhitzung, bisher nur 2017 und 2021. Ab dann gilt K1 als *scharf*.
  - Fällt q danach unter **0,85**, wird ein Zehntel verkauft. Ein weiteres Zehntel bei **0,75**, ein drittes bei **0,65**.
  - Zurückgekauft wird in der nächsten Zone in drei Teilen: bei q ≤ 0,20 / 0,10 / 0,05, der Rest spätestens nach 12 Monaten.
  - Danach ist K1 erst wieder scharf, wenn q erneut über 0,90 steigt.
- **K2 *„die Überhitzung lässt nach“***
  - Scharf ab **0,80**.
  - Verkauf je ein Zehntel, wenn q 0,10 / 0,20 / 0,30 unter seinem **bisherigen Höchstwert im Zyklus** liegt.
- **Was beide NICHT tun:** im Voraus wissen, ob das Hoch schon da war. Sie reagieren erst auf den Rückgang, deshalb verkaufen sie nie ganz oben.

### 12.11 Abgestimmt (06.10.2026; E-69)

**Aufbau:** 70/20/10 mit Ausgleich über die Raten.

**Klima-Ampel in der Mail (Inhalt für den Bau in S7):**

| Feld | Inhalt |
|---|---|
| Ampel | *Kapitulation · Bodenbildung · Wende bestätigt · Aufwärtstrend · überhitzt* (§8.3), mit q und den drei Zutaten |
| **K1-Hinweis Verkauf** | sobald q in diesem Zyklus über 0,90 war und unter 0,85 / 0,75 / 0,65 fällt: *„Starke Überhitzung kippt – Teilverkauf erwägen (je ein Zehntel)“*; dazu die gemessene Wirkung (bis +16 % Stück 2017/2021, sonst wie Halten) und der Vorbehalt *im Wesentlichen ein Ereignis (2021)* |
| **Hinweis Rückkauf** | in der Zone q ≤ 0,20 / 0,10 / 0,05: *„Rückkauf erwägen (je ein Drittel des wartenden Geldes)“*; nach 12 Monaten *„Rest kaufen“* |
| Aufbau | Zielverhältnis 70/20/10, Abweichung je Wert, Vorschlag für die nächste Rate (Ausgleich über die Raten) |

Kein Auslöser, keine automatische Handlung: Die Entscheidung bleibt beim Nutzer.

## 13. Messplan S1 — die Altcoin-Phase als Fakt, VOR der Messung (06.10.2026; Nutzer: *„Messplan für S1 vorbereiten, prüfen und gegenprüfen“*)

**Zweck:** Für Altcoin-Spot braucht es zuerst einen **Fakt**: *Ist der Markt gerade in einer Altcoin-Phase?* Er ist **kein Auslöser** (§11.1: Fragen über die Phase haben wenige Fälle). Er gehört in die Klima-Ampel, und **du gewichtest** ihn.

### 13.1 Vorprüfung (`Spot_Voranalyse_04_10/s1_vorpruefung.py`, keine Messung der Vorhersagekraft)

- ⚠️ *Korrektur 08.10. (§32.1): BTCDOM liegt stündlich ab 2023 in `richtung_historie.db` (Befund 2.661).* — ⛔ **Für die BTC-Dominanz gibt es keine Historie:** am Desktop nur 10 Tage (07/2026), eine freie Langzeitquelle fehlt (CoinGecko nur in der Bezahlversion). Sie bleibt **ungeeicht**: im Betrieb höchstens als Tageswert in der Mail.
- **Universum:** `messdaten.db` mit eingestellten Werten, 82 Altcoins (2019), 181 (2020), 295 bis 457 (2021–2025). Gemessen wird **ab 2019**.
- **Korb:** die 50 umsatzstärksten Altcoins (30-Tage-Umsatz in USD am Monatsersten), gleich gewichtet, monatlich neu, ohne BTC und Stablecoins, eingestellte bis zum letzten Kurs.
- **Ereignis „echte Altcoin-Phase“** (wie K-4, per Definition rückblickend): Der Korb schlägt BTC in den **folgenden 90 Tagen** um **mindestens 25 Pp**. Episoden mit Lücke unter 30 Tagen werden verbunden, Mindestdauer 7 Tage.

| Phase | Dauer | bester Vorsprung |
|---|---|---|
| 10.04. – 17.06.2020 | 68 T | +88 % |
| 12.11.2020 – 23.03.2021 | 131 T | +156 % |
| 11.05. – 15.06.2022 | 35 T | +50 % |
| 16. – 25.10.2023 | 9 T | +39 % |
| **2024 – 2026 (ETF-Markt)** | **keine** | — |

### 13.2 Die Kandidaten-Fakten (vorab, alle kausal, nur aus Kursen)

| # | Fakt | Tage *an* je Jahr 2019 · 2020 · … · 2026 |
|---|---|---|
| **F1** | ETH/BTC über seinem **steigenden** 200-Tage-Schnitt | 0 · 266 · 303 · 135 · 20 · 17 · 139 · 38 |
| **F2** | **Altseason-Breite:** ≥ 75 % der Top 50 schlugen BTC in den **letzten** 90 Tagen (die gängige Definition des „Altcoin Season Index“) | 0 · 28 · 79 · 37 · 0 · 10 · 16 · 0 |
| **F3** | Korb/BTC über seinem **steigenden** 200-Tage-Schnitt | 0 · 141 · 132 · 0 · 0 · 19 · 0 · 0 |
| **F4** | mindestens 2 von F1–F3 | — |
| Kontext | BTC-Klima q (Auskunft: in welchem BTC-Zustand liefen die Phasen?) | — |

### 13.3 Die Fragen (Beschreibung, wie F1 H1–H3)

| # | Frage | stimmig, wenn |
|---|---|---|
| **S1-H1 Deckung** | Ist der Fakt **während** einer Phase an? | an in ≥ 50 % der Phasentage, in ≥ 2 der 3 Phasen mit ≥ 30 Tagen |
| **S1-H2 Verzögerung** | Wie spät schaltet er nach Phasenbeginn ein, und wie viel Vorsprung ist bis dahin schon verpasst? | ausgewiesen |
| **S1-H3 Fehlalarm** | Wie oft ist er **außerhalb** jeder Phase an (±30 T Puffer)? | ≤ 50 % seiner An-Tage |
| S1-H4 Wirkung | Korb gegen BTC in den 90 T nach jedem Einschalten | **Auskunft** (zu wenige Phasen für ein Urteil) |
| zweiseitig | Gegenrichtung: Fakt aus, obwohl Phase | ausgewiesen |

**Folge, vorab:**
- Der Fakt mit der besten Kombination aus Deckung und wenig Fehlalarm kommt **als Fakt** in die Klima-Ampel.
- Erfüllt keiner H1 und H3, bekommt die Ampel **keine** Altcoin-Phase, nur die Breite als Zahl.

**Betriebsprüfung (vorab):** F1–F3 lassen sich am NB aus den laufend nachgeladenen Stundenkursen rechnen (`stundenkurse.db` / `stundenkurse_alle.db`, ab 2023, 537 Werte). Das reicht für 200 + 90 Tage. Die BTC-Dominanz kommt live aus `macro_snapshot`, ungeeicht.

**Gegenprobe:** Korb-Index für einen Monat und Breite für einen Tag, unabhängig nachgerechnet.

⚠️ **Ehrlich:**
- 3–4 Phasen, **alle vor dem ETF-Markt**. Für den heutigen Markt kann S1 **nicht** bestätigt werden; dort gab es keine Phase.
- S1 liefert eine **Beschreibung** der Vergangenheit und einen Fakt für die Mail, keine Vorhersage.

### 13.4 Ergebnis S1 (06.10.2026, nach §13)

Beleg `Spot_Voranalyse_04_10/s1_messung.py` → `.txt`.

**Gegenprobe** (`s1_gegenprobe.py`, direkt aus SQL): Korb-Rendite Januar 2021 **+63,89 %**, Breite am 29.03.2021 **0,848**, beide gleich.

**Zwei Umsetzungsfehler, vor der Bewertung behoben** (die Regel blieb unverändert):
1. Die Verzögerung H2 zählte einen An-Tag *vor* der Phase als „eingeschaltet“, auch wenn der Fakt während der Phase aus war.
2. Die Breite F2 zählte Coins ohne Kurs vor 90 Tagen als „schlägt BTC nicht“. Das drückte die Breite gerade bei vielen neuen Listings (2021).

| Fakt | Deckung 2020-04 · 2020-11 · 2022-05 | Einschalten | Fehlalarm (an außerhalb) | Korb gegen BTC in den 90 T nach dem Einschalten (Auskunft) |
|---|---|---|---|---|
| **F1** ETH/BTC über steigendem 200-T-Schnitt | **87 % · 55 %** · 0 % | 2020-04 schon an, 2020-11 nach 1 T | **74 %** ✗ | Median **−15 %**, 3 von 11 positiv |
| **F2** Altseason-Breite ≥ 75 % | 0 % · 1 % · 0 % | 2020-11 erst **nach 131 T** (+45 % verpasst) | 86 % ✗ | Median **−32 %**, 1 von 6 positiv |
| F3 Korb/BTC über steigendem 200-T-Schnitt | 32 % · 0 % · 0 % | 2020-04 nach 7 T | 80 % ✗ | Median −9 %, 2 von 7 |
| F4 mind. 2 von 3 | 32 % · 0 % · 0 % | — | 80 % ✗ | Median −5 %, 3 von 7 |

- **Nach der vorab festen Regel: kein Fakt erfüllt Deckung (H1) und Fehlalarm (H3).** F1 deckt zwei Phasen, ist aber zu drei Vierteln **außerhalb** einer Phase an.
- **Folge (vorab):** Die Klima-Ampel zeigt **nur die Altseason-Breite als Zahl**, keine Altcoin-Phase. Heute (20.09.2026): 51 % der Top 50 schlugen BTC in 90 T.
- **Auskunft, kein Befund (wenige Fälle):** Eine **hohe** Breite war eher ein **Endsignal**. Nach dem Einschalten von F2 lag der Korb in 5 von 6 Fällen 90 T später **hinter** BTC (Median −32 %). Der bekannte „Altcoin Season Index“ blickt 90 T zurück und kommt damit zu spät.
- **BTC-Klima in den Phasen:** 0,43 · 0,89 · 0,20 · 0,22. Die Phasen kamen in **jedem** BTC-Zustand; kein Zusammenhang.

#### Zwischenfazit für Altcoin-Spot

| | |
|---|---|
| **Die Phase ist nicht rechtzeitig erkennbar** | Mit Kursfakten lässt sich eine Altcoin-Phase nicht so anzeigen, dass sie hilft: entweder ständiger Fehlalarm (F1) oder zu spät (F2). Seit 2024 gab es keine Phase |
| **Was folgt** | Ein Altcoin-Weg muss **innerhalb** des Marktes tragen, unabhängig davon, ob eine Phase gerade erkennbar ist: Auswahl, Einstieg, Ausstieg und Streuung (S3–S6). Dort gibt es viele Fälle |
| **Nutzerhinweis 06.10.** | *„die Assets unterteilen und die Ergebnisse bewerten, z. B. stabile Highcaps wie LINK im Vergleich zu riskanten Smallcaps“* → kommt in den Messplan S3–S6 (§14) |

## 14. Messplan S3–S6 — Altcoin-Spot je Asset-Klasse, VOR der Messung (06.10.2026; Nutzer: *„die Assets unterteilen und die Ergebnisse bewerten, z. B. stabile Highcaps wie LINK im Vergleich zu riskanten Smallcaps“* · *„Messplan S3–S6 vorbereiten, prüfen und gegenprüfen“*)

### 14.1 Vorprüfung (`Spot_Voranalyse_04_10/s3_vorpruefung.py`, keine Erträge)

| Jahr (Juli) | Altcoins mit Kurs | Top 20 · 21–100 · 101+ | ≥ 2 Jahre gelistet | LINK nach 30-T-Umsatz |
|---|---|---|---|---|
| 2019 | 41 | 20 · 21 · 0 | 0 | 6 |
| 2020 | 105 | 20 · 80 · 5 | 13 | 5 |
| 2021 | 228 | 20 · 80 · 128 | 41 | 9 |
| 2022 | 318 | 20 · 80 · 218 | 99 | 11 |
| 2023 | 339 | 20 · 80 · 239 | 202 | 22 |
| 2024 | 380 | 20 · 80 · 280 | 279 | **34** |
| 2025 | 405 | 20 · 80 · 305 | 261 | 18 |
| 2026 | 361 | 20 · 80 · 261 | 268 | 16 |

**Befunde:**
- **Kein Marktwert über die Jahre:** Die Umlaufmenge gibt es erst ab 09/2025. Größe heißt deshalb **Umsatz**.
- **Der Rang schwankt stark:** LINK lag auf Platz 5–34. Deshalb ein **90-T-Umsatz** und eine Stabilitätsbedingung.
- **19 Sonder-Tokens** in den Daten: Fiat (EUR, AEUR, EURI, GBP, AUD), Gold (PAXG), Wrapped (WBTC, WBETH, BNSOL) und Stablecoins. Sie werden **ausgeschlossen**. „EUR“ stand sonst unter den Highcaps.
- **Smallcaps und das Alter** sind erst **ab 2021** sinnvoll; davor gibt es zu wenige Coins und keine 2-Jahres-Historie.

### 14.2 Universum und Klassen (vorab, am Monatsersten, nur mit Daten bis zum Vortag)

- **Universum:** alle Altcoins in `messdaten.db` **mit eingestellten**. Ohne BTC, ohne die Kernwerte ETH und SOL (Auskunft getrennt), ohne Stablecoins, Fiat, Gold und Wrapped.

| Klasse | Regel |
|---|---|
| **H stabile Highcaps** | 90-T-Umsatzrang **≤ 30 an drei Monatsersten in Folge** **und** ≥ 2 Jahre Kurs |
| **M Midcaps** | Rang 31–100 (90-T-Umsatz), nicht H |
| **S Smallcaps** | Rang ≥ 101 |
| quer (Auskunft) | **Alter** ≥ 2 J / 1–2 J / < 1 J · **Schwankung** (90 T) in Dritteln |

### 14.3 Stufe 1 — Grundrate gegen BTC je Klasse (beschreibend)

- **Messung:** wie G1-M2 (§10.7), getrennt je Klasse.
  - Relativer Ertrag gegen BTC über **90 / 180 / 365 T**.
  - Kennzahlen: Median, Anteil vor BTC, **Korb** (gleich gewichtet, Median über die Starts) und **Median-Korb**, Anteil mit −90 %, Anteil eingestellt.
- **Starts:** monatlich, getrennt nach **E2** (2021 bis 10.01.2024) und **E3** (ab 11.01.2024). E1 nur Auskunft (Messfokus).
- **Auskunft:** LINK einzeln; ETH und SOL gegen BTC; Querklassen Alter und Schwankung.
- **Zulässig für Stufe 2, vorab:** Der Korb der Klasse liegt in **E3** auf 180 **oder** 365 T im Median **höchstens 10 Pp hinter BTC**.
  - Begründung: Auswahl- und Ausstiegsregeln bringen erfahrungsgemäß einige Prozentpunkte, nicht Dutzende. Dazu kommen rund 2,5 % Kosten je Hin- und Rückweg.
  - **Ist keine Klasse zulässig:** D4 kommt zur Vorlage (Altcoin-Spot entfällt bzw. nur Auskunft), mit dem WORAN je Klasse.

### 14.4 Stufe 2 — Regeln innerhalb der zulässigen Klassen (Rahmen vorab; der genaue Plan kommt nach Stufe 1 zur Abstimmung)

| Schicht | Kandidaten (höchstens 12 Kombinationen) |
|---|---|
| **S3 Auswahl** | relative Stärke gegen BTC (90 T, stärkste) · Gegenbewegung (90 T, schwächste) · Spiegel der jeweils anderen |
| **S4 Einstieg** | sofort am Monatsersten · **nach Korrektur im Aufwärtstrend** (≥ 20 % unter dem 30-T-Hoch bei steigendem 200-T-Schnitt; Nutzeridee) |
| **S5 Ausstieg** | 365 T halten · Trendbruch (Schluss unter dem 200-T-Schnitt) · Nachlauf −35 % vom Hoch |
| **S6 Streuung** | 5 / 10 / 20 Coins gleich gewichtet (Auskunft) |

- **Simulation:** monatlicher Zufluss; dieselben Geldflüsse in BTC als Maßstab (PME, §10.7); **Kosten 1,25 % je Kauf und je Verkauf** in der **Erfolgsmessung** (Ebene B, nicht in der Bewertung); eingestellte bis zum letzten Kurs.
- **Wahl auf E2, einmal bestätigt auf E3** (wie beim Hebel E-21/E-24).
- **Nullwelt:** zufällige Auswahl aus derselben Klasse, gleiche Zahl und Zeitpunkte, 200 Ziehungen.
- **Trägt:** in E3 nach Kosten **vor BTC** **und** Nullwelt-Rang ≥ 0,95. Sonst D4.

### 14.5 Gegenprüfung des Plans (vor jeder Ertragsrechnung)

| | |
|---|---|
| Vorgriff | Klassen nur aus Daten bis zum Vortag; Umsatz rückblickend 90 T; der Einstieg zum Schluss des Folgetags |
| Überleben | eingestellte im Universum (186 von 525, G1-M2) |
| Sonder-Tokens | 19 ausgeschlossen (sonst stünde „EUR“ unter den Highcaps) |
| Größenmaß | Umsatz statt Marktwert (kein Marktwert vor 09/2025); Stabilität über drei Monate |
| Mehrfachtesten | Stufe 1 beschreibend (3 Klassen × 3 Horizonte × 2 Epochen); Stufe 2 höchstens 12 Kombinationen, eine Bestätigung |
| Messfokus | E2 wählt, E3 bestätigt; E1 nur Auskunft |
| **Betrieb (B-Punkte)** | Klassen sind am NB aus `stundenkurse_alle.db` rechenbar (Umsatz ✔, ab 2023; das Alter ≥ 2 J erst ab 2025 aus eigenen Daten). ⚠️ **Gehandelt wird bei Bitpanda:** Im Betrieb zählt nur, was dort handelbar ist (Katalog am NB). In Stufe 2 als Auskunft prüfen |

### 14.6 Ergebnis Stufe 1 — Grundrate je Klasse (06.10.2026, nach §14.3)

Beleg `Spot_Voranalyse_04_10/s3_stufe1.py` → `.txt`.

**Gegenprobe** (`s3_gegenprobe.py`, direkt aus SQL): Klasse H am 01.03.2024 mit **14 Coins** (ADA, AVAX, BNB, DOGE, DOT, FIL, INJ, LINK, MATIC, NEAR, RUNE, SHIB, TRB, XRP), 180-T-Korb **−27,90 %** gegen BTC, gleich.
- ⚠️ **Beim ersten Vergleich wich sie ab** (10 statt 14 Coins). Die Ursache war eine **Auslegung**, kein Rechenfehler.
  - Das Hauptskript rankt einen Coin erst ab 30 Tagen Umsatz (stand vor dem Lauf im Code, war aber nicht beschrieben). Die Gegenprobe rankte auch Neulistungen mit wenigen Hype-Tagen (DYM, PIXEL, PORTAL, STRK).
  - Für ein **Größenmaß** ist die 30-Tage-Regel richtig. Sie ist jetzt dokumentiert, die Gegenprobe nutzt sie ebenfalls.

**Korb gegen BTC** (gleich gewichtet, Median über die Starts):

| Klasse | E2 2021–23: 180 T · 365 T | **E3 ETF-Markt: 180 T · 365 T** | E3 365 T: vor BTC · −90 % · eingestellt |
|---|---|---|---|
| **H stabile Highcaps** | −14 % · −22 % | **−16 % · −29 %** | 18 % · 0 % · 6 % |
| M Midcaps | −21 % · −37 % | −36 % · −58 % | 6 % · 7 % · 5 % |
| S Smallcaps | −8 % · −26 % | −35 % · −62 % | 5 % · 8 % · 18 % |

- **Nach der vorab festen Regel: keine Klasse zulässig.** Die Grenze war höchstens −10 % in E3 auf 180 oder 365 T. Am nächsten liegen die stabilen Highcaps mit −16 % (180 T).
- **Das Gefälle ist eindeutig:** größer, älter und ruhiger verliert weniger.
  - E3 365 T nach Alter: ab 2 J −53 %, 1–2 J −68 %, < 1 J −73 %.
  - Nach Schwankung: ruhig −49 %, mittel −62 %, wild −66 %.
  - Gegen BTC liegt trotzdem **jede** Klasse hinten.
- **Auskunft:**
  - **LINK** E3 365 T **−28 %** (3 von 20 Starts vor BTC).
  - ETH −8 % (5/20), SOL −29 % (0/20).
  - LINK war in E2 und E3 fast immer Klasse H.

#### D4 zur Vorlage — mit dem WORAN je Klasse

| | |
|---|---|
| **WORAN** | Im ETF-Markt floss das Geld in **BTC**. Das zeigt sich in **allen** Klassen, nicht nur bei riskanten Werten: selbst stabile Highcaps wie LINK verloren über ein Jahr rund 30 % gegen BTC. Bei Smallcaps kommen Totalverluste und Einstellungen dazu (18 % eingestellt) |
| **Was eine Auswahlregel leisten müsste** | aus −16 % bis −62 % Grundrate **plus** 2,5 % Kosten je Hin- und Rückweg einen Vorsprung machen. Das ist ein Mehrfaches dessen, was Regeln sonst bringen |
| **Wo es Altcoin-Chancen gibt** | ⭐ **kurzfristig über den Hebel:** Die REGEL0 bewertet stündlich 636 Werte, darunter fast alle Altcoins, über 24 h. Dort ist der Vorteil gemessen |

## 15. Messplan Altcoin-Spot Fassung 2 — antizyklisch kaufen und Positionen führen, VOR der Messung (06.10.2026; E-70)

Nutzer 06.10.: *„hier kann und soll nicht die Kernwert-Berechnung angewendet werden, meines Erachtens. Antizyklisch – Bodenkauf ist erforderlich, dann sollte eine massive Outperformance möglich sein; eigentlich müssen die Spot-Positionen auch geführt werden. Versuche für die Altcoins auch alternative Ansätze, wie wir damit sinnvoll umgehen können.“*

### 15.1 Warum Fassung 2 (E-63)

- §14.6 hat die **Grundrate** gemessen: Kauf an jedem Monatsersten, auch am Hoch, ungeführt gehalten. Das ist der Maßstab *zufälliger Zeitpunkt*, **nicht** die Strategie des Nutzers.
- Die Zulassungsregel („höchstens −10 Pp“) unterstellte, eine Regel bringe nur wenige Pp. Für **Bodenkauf mit Positionsführung** gilt das nicht: Sie vermeidet die schlechten Einstiege und sichert Gewinne.
- ⇒ Die Strategie wird **direkt** gemessen. Die Zulassungsregel aus §14.3 **entfällt** für diese Fassung.
- Lehre: Eine Grundrate taugt nicht als Filter für eine **Zeitpunkt**-Strategie.

### 15.2 Vorprüfung (`Spot_Voranalyse_04_10/a2_vorpruefung.py`, nur Zahl der Ereignisse)

| Ansatz | Ereignisse je Jahr 2020 · 21 · 22 · 23 · 24 · 25 · 26 (H/M/S) |
|---|---|
| **A** Boden je Coin: ≥ 75 % unter dem 365-T-Hoch, dann **Wende** (Schluss über dem 50-T-Schnitt nach ≥ 60 T darunter), Ruhe 180 T je Coin | 9 · 89 · 328 · 140 · 69 · 280 · 379 (meist M/S; H 0–9 je Jahr) |
| **B** Markt-Boden: Korb kaufen in der BTC-Zone (q ≤ 0,20) | 7 Episoden: 2018/19 · 03/2020 · 05/2022–03/2023 · 2023 (2) · 2026 (2) |
| D Trendfolge Coin/BTC über steigendem 200-T-Schnitt | 0–15 je Jahr → **nur Auskunft** |

### 15.3 Die Fälle (vorab, höchstens 15 Kombinationen)

| Einstieg | Klassen | Ausstieg |
|---|---|---|
| **A1** Boden je Coin mit Wende (Kauf zum Schluss t+1) | H, M, S | X1, X2, X3 |
| **A2** Boden je Coin **ohne** Wende: erster Tag ≥ 75 % unter dem Hoch (*fallendes Messer*, Vergleich zu A1) | M, S | X2 |
| **B** Markt-Boden: am ersten Zonentag jeder Episode ein gleich gewichteter Korb der Klasse | H, M | X1, X2 |

**Positionsführung (Ausstieg) — vorab:**

| | Regel |
|---|---|
| **X1 gestaffelt** | ⅓ verkaufen bei **+100 %**, ⅓ bei **+200 %**; der Rest mit Nachlauf −35 % vom Hoch seit Einstieg. Höchstens 730 T |
| **X2 Nachlauf** | Verkauf, wenn der Kurs **35 % unter sein Hoch seit Einstieg** fällt; **Notbremse −50 %** vom Einstieg. Höchstens 730 T |
| **X3 Zeit** | 365 T halten, ungeführt (Bezug: Bodenkauf **ohne** Führung) |

### 15.4 Messung

- **Je Handel:** Ertrag nach Kosten (1,25 % je Kauf und Verkauf; Smallcaps zusätzlich mit 3 % je Seite als Auskunft) **gegen BTC**, gekauft und verkauft an **denselben Tagen**. ⇒ *Vorteil gegen BTC*.
- **Nullwelt:** 20 zufällige Einstiegstage **desselben Coins im selben Kalenderjahr**, gleiche Ausstiegsregel. ⇒ Wie viel bringt der **Zeitpunkt** Boden?
- **Tagesklammer:** Handel am selben Tag zuerst gemittelt, damit ein Crashtag mit 50 Ereignissen nicht 50-fach zählt.
- **Eingestellte:** Ausstieg zum letzten Kurs. **Offene** Handel am Datenende werden zum letzten Kurs bewertet und als *offen* gezählt.
- **Ausgewiesen:**
  - Median und Mittel des Vorteils gegen BTC;
  - Anteil mit ≥ +100 % (*massive Outperformance*) und mit ≤ −50 %;
  - mittlere Haltedauer, Anteil offen;
  - Nullwelt-Rang;
  - je **Klasse** und **Epoche**.

### 15.5 Wann es trägt (vorab)

- **Wahl auf E2** (Einstiege 2021 bis 10.01.2024), **Bestätigung einmal auf E3** (ab 11.01.2024). E1 nur Auskunft.
- **Trägt** heißt: in **E2 und E3** Median **und** Mittel des Vorteils gegen BTC nach Kosten **> 0** **und** Nullwelt-Rang ≥ 0,95.
- **Mehrfachtesten:** 15 Kombinationen. Erst die Forderung *beide Epochen* hält Zufallstreffer klein.
- **Folge:**
  - Trägt eine Kombination: Voranalyse für den Betrieb (Signal je Coin, Führung in der Mail, Bitpanda-Katalog, Betriebsprüfung).
  - Trägt keine: WORAN je Ansatz, dann D4 zur Vorlage.

### 15.6 Gegenprüfung des Plans

| | |
|---|---|
| Vorgriff | Hoch, Schnitt und Wende nur aus Daten bis zum Tag t; Kauf zum Schluss t+1 |
| Überleben | eingestellte enthalten; gerade bei −75 % sterben viele Coins |
| Kosten | im Ertrag des Handels; bei Smallcaps mit höherer Annahme als Auskunft |
| Vergleich | BTC zu denselben Tagen (der faire Maßstab: BTC ist am Boden ebenfalls billig) |
| Fallzahl | A: Hunderte Ereignisse je Jahr. B: nur 7 Episoden, also Beschreibung |
| Betrieb | Tageskerzen aus `stundenkurse_alle.db` am NB (ab 2023, 365-T-Hoch ✔); Bitpanda-Handelbarkeit als Auskunft |

### 15.7 Ergebnis Altcoin Fassung 2 (06.10.2026, nach §15) — und WORAN

Belege:
- `Spot_Voranalyse_04_10/a2_messung.py` → `.txt`
- Gegenprobe `a2_gegenprobe.py`: 15 von 15 Handeln gleich
- Ursache `a2_woran.py` → `.txt`

Nutzer vor der Messung: *„müssen jedenfalls die Altcoin-Strategie so weit wie möglich optimieren, sehen wir, was die Messungen bringen“*.

**Korrigiert vor der Bewertung:** Die Kennzahl *eingestellt* zählte Coins, die irgendwann innerhalb von 730 T nach dem Kauf eingestellt wurden, auch wenn der Handel längst beendet war. Richtig ist nur ein **erzwungenes** Ende durch Einstellung. Alle anderen Zahlen sind unverändert.

**Vorteil gegen BTC (an denselben Tagen, nach Kosten; Tagesklammer Mittel / Median):**

| Fall | E2 2021–23 | E3 ETF-Markt | E3: ≥ +100 % gg. BTC · Haltedauer | Nullwelt-Rang E2/E3 |
|---|---|---|---|---|
| A1 Boden + Wende · H · X1/X2 | +22 % / +16 % (n 15) | −6 % / −3 % (n 11) | 0 % · 47 T | 0,64 / 0,49 |
| A1 · M · X1 | −2 % / −10 % | −11 % / −14 % | 0 % · 51 T | 0,47 / 0,43 |
| A1 · S · X1 | +6 % / −7 % | −13 % / −17 % | 1 % · 51 T | **1,00** / 0,82 |
| A1 · M/S · X3 (365 T ungeführt) | −36 / −24 % | −31 / −32 % | ≤ 1 % · 230–250 T | — |
| A2 fallendes Messer · M/S · X2 | −11 % / −18 % | −14 bis −17 % | 1 % | 0,00 / 0,36–0,57 |
| B Markt-Boden-Korb · H/M | −0 bis −10 % | −7 bis −11 % | 2–3 % | ≤ 0,81 / 0,00 |

- **Nach der vorab festen Regel: keine Kombination trägt.**
- **E1 (2019–2020)** zeigte die *massive Outperformance*: A1 · M · X3 +238 % im Mittel; der Markt-Boden-Korb 03/2020 +47 bis +75 % gegen BTC. Das ist **eine** Phase (Altcoin-Saison 2021).
- **Die Führung hilft deutlich** gegenüber ungeführtem Halten (X1/X2 statt X3: +20 bis +40 Pp). Das reicht aber nicht über BTC.
- **Der Zeitpunkt Boden ist besser als Zufall** (A1 · S: Rang 1,00 in E2): Die Wende trennt. Gegen BTC verliert der Coin trotzdem, weil die Grundrate stärker zieht.
- **Wende abwarten** ist besser als ins fallende Messer greifen (A2: Rang 0,00 in E2).

**WORAN** (A1 · M/S · X2, 1.258 Handel):

| | E2 | E3 |
|---|---|---|
| Ausstieg nach (Median) | 56 T | 41 T |
| **größter Gewinn vor dem Ausstieg** (Median) | **+39 %**; ≥ +50 % in 40 % der Handel | **+16 %**; ≥ +50 % in 18 % |
| Coin gegen BTC in den 180 T **nach** dem Ausstieg | **−28 %** | **−36 %** |
| Wende auch gegen BTC (Coin/BTC über 50-T) | hilft nicht (Mittel −5 % gegen +6 %) | hilft nicht |
| BTC im Aufwärtstrend als Filter | hilft nicht | schadet (−21 % gegen −11 %) |

⇒ **Nach dem Boden kommt eine kurze Erholung, dann fällt der Coin gegen BTC weiter.**
- Der Nachlauf von −35 % gibt die Erholung zurück, das Ziel +100 % wird selten erreicht.
- **Länger halten wäre schlechter**, nicht besser.

### 15.8 Vorschlag Fassung 3 — die Erholung nach dem Boden mitnehmen (begründet aus §15.7, E-63)

| | |
|---|---|
| **Gedanke** | Altcoin-Spot nicht als *Halten bis zur Altcoin-Saison*, sondern als **Gegenbewegung über Wochen**: Bodenkauf mit Wende (A1, der Zeitpunkt trennt) und **schnelle Gewinnmitnahme**, bevor die Erholung verpufft. Das ist dieselbe Wette wie die REGEL0, nur auf Tagesbasis, ohne Hebel, über Wochen |
| **X4** | die Hälfte bei **+30 %**, der Rest bei **+60 %**; Nachlauf −20 % vom Hoch; höchstens 120 T |
| **X5** | ganz bei **+40 %**; Stop −25 % vom Einstieg; höchstens 90 T |
| **Klassen** | H, M, S |
| **Messung, Regel** | wie §15.4/§15.5: gegen BTC an denselben Tagen, Nullwelt, Kosten, Tagesklammer, E2 wählt, E3 bestätigt einmal |
| ⚠️ **Ehrlich** | Die Gewinnziele sind aus dem **E2**-MFE abgeleitet (+39 %), nicht nachgestellt. **E3 ist nicht mehr ganz unberührt**: Sein MFE (+16 %) ist jetzt bekannt. Es ist der dritte Blick auf die Altcoin-Daten, also **Beschreibung**. Der echte Test wäre vorwärts |

### 15.9 Messplan Altcoin Fassung 3 — Swing UND Zyklus, VOR der Messung (06.10.2026; Nutzer: *„die Zeiträume sind eng … ein Zyklus ist länger als ein Kalenderjahr“* · *„Ja“*)

**Einstieg:** A1 Boden je Coin mit Wende (§15.3). Er trennt nachweislich besser als Zufall, das fallende Messer (A2) nicht. Klassen H, M, S.

| Ausstieg | Regel | höchstens |
|---|---|---|
| **X4 Swing gestaffelt** | ½ bei Schluss ≥ **+30 %**, Rest bei ≥ **+60 %**; Nachlauf −20 % vom Hoch seit Einstieg auf den Rest | 120 T |
| **X5 Swing einfach** | alles bei Schluss ≥ **+40 %**; Stop bei Schluss ≤ **−25 %** vom Einstieg | 90 T |
| **X6 Zyklus** | Halten, bis das **Klima** endet: BTC-Klima war nach dem Einstieg über **0,80** und fällt **0,10** unter sein Zyklushoch (K2-Regel) **oder** die Altseason-Breite (Top 50 gegen BTC über 90 T, §13.4) erreicht **75 %** (das Endsignal aus S1) | **1.095 T** |

Alle Ausstiege werden am Folgetag zum Schluss ausgeführt.

**Nullwelten** (beide, je Ereignis 20 Zufallseinstiege desselben Coins, gleiche Ausstiegsregel):
- **N1:** im selben Kalenderjahr (wie Fassung 2);
- **N2 Zyklus:** im Abstand von bis zu **±365 Tagen** um das Ereignis. Sie zeigt, ob der Boden im **Zyklus** besser lag.

**Trägt (vorab):** in **E2 und E3** Mittel **und** Median des Vorteils gegen BTC (Tagesklammer, nach Kosten) > 0 **und** Rang ≥ 0,95 in **N1 und N2**.

**Sonst wie §15.4:**
- Kosten 1,25 % je Seite (BTC 0,4 %);
- eingestellte bis zum letzten Kurs;
- **offene** Handel am Datenende werden zum letzten Kurs bewertet und getrennt ausgewiesen.

⚠️ **Ehrlich:**
- Die Ziele von X4/X5 kommen aus dem E2-MFE (+39 %). Der E3-MFE (+16 %) ist bekannt.
- X6 hat nur **etwa zwei** Zyklen, und der ETF-Zyklus ist **nicht abgeschlossen**; viele E3-Handel sind offen.
- Es ist der dritte Blick auf die Altcoin-Daten: **Beschreibung**.

### 15.10 Ergebnis Altcoin Fassung 3 (06.10.2026, nach §15.9) — und WORAN

Belege:
- `Spot_Voranalyse_04_10/a3_messung.py` → `.txt`
- Gegenprobe `a3_gegenprobe.py` → `.txt`: 15 von 15 Handeln gleich (eigene Schleife direkt aus SQL), dazu die Ausstiegsgründe von X6

**Vorteil gegen BTC (an denselben Tagen, nach Kosten; Tagesklammer Mittel / Median; Rang N1 / N2):**

| Fall | E2 2021–23 | E3 ETF-Markt | E3: Coin selbst (Median) · offen |
|---|---|---|---|
| H · X4 gestaffelt | **+21 % / +16 %** · 0,99 / 0,95 (n 15) | −1 % / −1 % · 0,63 / 0,53 (n 11) | +4 % · 36 % |
| H · X5 +40/−25 | **+23 % / +24 %** · 0,93 / 1,00 | −3 % / −3 % · 0,43 / 0,33 | +3 % · 36 % |
| H · X6 Zyklus | −0 % / +2 % · 0,57 / 0,69 | +2 % / +0 % · 0,74 / 0,60 | +4 % · **82 %** |
| M · X4 / X5 | +2 % / −0 % · +0 % / −5 % · Rang 0,83–0,94 | −4 % / −10 % · −3 % / −8 % | −13 % / −24 % |
| M · X6 | +4 % / −5 % · 0,67 / 0,67 | **−15 % / −14 %** · 0,12 / 0,12 | −12 % · 59 % |
| S · X4 / X5 | +6 % / +1 % · +4 % / −3 % · Rang **1,00 / 1,00** | −7 % / −11 % · −11 % / −14 % · Rang 0,08–0,28 | −14 % / −25 % |
| S · X6 | +10 % / −0 % · 0,81 / 0,99 | **−16 % / −19 %** · 0,54 / 0,27 | −15 % · 53 % |

- **Nach der vorab festen Regel: keine der 9 Kombinationen trägt.**
- **Nächster Kandidat:** Highcaps mit Swing (H · X4/X5). In E2 ist der Vorteil gegen BTC deutlich, der Rang 0,93–1,00. In E3 liegt er bei null: n 11, davon 36 % noch offen.
- **Länger halten (X6) hilft nicht.** In E2 ist es schlechter als der Swing, in E3 bei M/S am schlechtesten.

**WORAN:**

| | |
|---|---|
| **Der Bruch ist die EPOCHE, nicht die Regel** | Drei Fassungen, ein Muster. In E2 schlägt der Bodenzeitpunkt den Zufall (S: Rang 1,00 mit jeder Führung). In E3 fällt er **unter** den Zufall (S · X4: 0,08). Nach dem Boden mit Wende fällt der Coin in E3 **auch absolut** (M/S Median −13 bis −25 %), während BTC ±0 % macht. Die *Wende über den 50-T-Schnitt* ist in E3 bei M/S kein Boden mehr |
| **X6 ist kein Zyklus-Halten geworden** | Ausstiegsgründe X6 (alle Klassen): **E2** Breite 451 · K2 89 · Frist/Ende 17. **E3** Frist/Ende **450** · K2 210 · Breite 67. In E2 löst die Altseason-Breite schon bei **kurzen** Alt-Rallyes aus (90-T-Fenster; Halten 152–182 T im Mittel). In E3 ist der Zyklus **nicht abgeschlossen**: 53–82 % der Handel sind offen. ⇒ X6 kann für E3 **noch nicht** urteilen |
| **Highcaps sind die Ausnahme, aber dünn** | 15 bzw. 11 Ereignisse an 9 bzw. 10 Tagen. Das reicht nicht für eine Regel |

**Zwischenfazit zum Ziel (Potential je Asset und Handlung):**
- Ein Altcoin-Spot-Signal *Boden mit Wende* hatte 2021–23 Potential gegen BTC (Highcaps deutlich, Smallcaps im Zeitpunkt).
- Im ETF-Markt hat es das bisher **nicht**. Dort ist BTC der bessere Spot-Wert.
- Ein Betriebssignal folgt daraus **nicht**.
- Was bleibt: **Auskunft** in der Mail (Boden + Wende als Fakt neben dem Klima) und die Wiedervorlage vorwärts, sobald der ETF-Zyklus abgeschlossen ist (X6 offen).

**Messbare Ursache für E3 (Vorschlag, noch nicht gemessen):** Verwässerung durch Token-Freigaben.
- `umlaufmenge_cg.db` hat Tageswerte erst ab 21.09.2025.
- Messbar sind damit nur A1-Ereignisse ab etwa 03/2026, mit 180-T-Wachstum **vor** dem Ereignis.
- Das wäre der vierte Blick auf die Daten: **Beschreibung**.

## 16. Makro-Liquidität, Verwässerung und externe Recherche — Voranalyse und Messplan VOR der Messung (06.10.2026)

Nutzer 06.10.: *„Denke, du solltest noch wichtige Makrodaten wie Liquiditätsausweitung etc. heranziehen und eine externe Recherche zu unseren Themen durchführen.“*

⚠️ **Stehende Vorgabe (01.10.):** Übergeordnete Kräfte werden nur **gewichtet**, sie werden **kein Signal und kein Blocker**. Liquidität kommt deshalb höchstens als **Gewicht** in die Klima-Ampel und als **Auskunft** in die Mail.

**Prüffrage:** Hat das Merkmal zur selben Stunde für zwei Assets verschiedene Werte?
- **Nein** bei der Liquidität: Sie ist eine Zeitachse, und deren Fallzahl ist die Zahl der Phasenwechsel (2.599).
- **Ja** bei der Verwässerung: Sie ist ein Kandidat je Asset.

### 16.1 Externe Recherche — was zu unseren Befunden passt

| Thema | Quelle | Aussage | Bezug zu uns |
|---|---|---|---|
| **Altseason nach dem ETF** | Bybit × Block Scholes | Frühere Zyklen: BTC-Dominanz von > 80 % auf < 32 %, Alt-Marktwert ×6–7. 2024 blieb die Dominanz trotz neuer BTC-Hochs fast flach. ETH hat die Führungsrolle verloren (ETH/BTC 0,03 gegen 0,08 im letzten Zyklus). Mögliche Ursache: Kapital in Spot-ETFs **gebunden**, die Rotation fällt aus | **deckt §15.10:** Der Bruch ist die Epoche E3 |
| **M2 und BTC** | CF Benchmarks (monatlich 2000–02/2026) | 4-Jahres-Korrelation 0,4–0,6; R² 0,71–0,90 im Jahr 2022. **2025/26 entkoppelt:** M2 +12 %, BTC −12 %, R² auf 0,59, Abstand zum Modellwert 46 % | Liquidität erklärt **nicht** stabil, gerade in E3 nicht |
| **„M2 führt BTC um 10–13 Wochen“** | Au79, Netliquidity, arXiv 2607.26188 | Verbreitete Faustregel; als Artefakt **einer** Epoche kritisiert | Verzögerung nur als Auskunft, nicht als Hauptarm |
| **Indikatoren verfallen** | arXiv 2607.26188 („Bitcoin Runs on a Clock“) | Pi Cycle, **MVRV**, Mayer, Puell: Ausschläge werden von Zyklus zu Zyklus kleiner, feste Schwellen veralten. Die Halving-Zeitstruktur sei stabil. **Vorab-Prognose: Boden 05.10.–16.11.2026** | Unser Klima nutzt MVRV, aber als Perzentil im wachsenden Fenster, nicht als feste Schwelle. Die Prognose ist **Auskunft** (ein Autor, nicht begutachtet); sie ist jetzt überprüfbar |
| **Token-Freigaben** | Keyrock (16.000 Freigaben, 40 Tokens) | 90 % drücken den Kurs. Wirkung beginnt **30 T vorher**. Große Freigaben (> 5 % des Umlaufs): Median −8 bis −15 %. **Team-Freigaben −25 %**, Ökosystem +1 % | Ursache für E3 plausibel: 2024er Tokens starteten mit im Schnitt **12 % Umlauf** zum vollen Wert |
| **Querschnitt Krypto** | Liu, Tsyvinski, Wu (NBER 25882); Studie zu Größe und Umsatz | **Momentum** über 1–4 Wochen trägt im Querschnitt. Kleine, illiquide Coins zeigen **kurzfristige Umkehr**, große und liquide Momentum | Unser Bodenkauf ist eine **Umkehr**-Wette über Wochen. Die Literatur spricht für Umkehr nur kurz und nur bei Kleinen, sonst für **Momentum** → mögliche Fassung 4 |
| **Altseason-Auslöser** | Acheron, Block Scholes | ETH/BTC über dem 250-T-Schnitt, Dominanz unter dem 250-T-Schnitt, wachsender Stablecoin-Umlauf, Zinssenkungen | Stablecoins: siehe 16.2 |

### 16.2 Vorprüfung Datenlage (`l1_vorpruefung.py` → `.txt`, nur Datenlage)

Quellen ohne Schlüssel, live:
- FRED `fredgraph.csv`: WALCL, WTREGEN, RRPONTSYD, M2SL, bis 30.09.2026;
- DefiLlama: Stablecoins gesamt, bis 06.10.2026.

| | |
|---|---|
| **Netto-Liquidität USA** (Fed-Bilanz − TGA − RRP) | heute **5,78 Bio. USD**, RRP praktisch leer (0,012 Bio.). 13-W-Änderung ab 2019: steigend in **52 %** (E2) und **48 %** (E3) der Zeit; **14** bzw. **27** Vorzeichenwechsel ⇒ als Zeitachse **messbar**, mit zirkulärer Nullwelt |
| **Stablecoin-Umlauf** (91-T-Änderung) | E2 nur **2** Wechsel; E3 zu **89 %** steigend, 4 Wechsel ⇒ als Zeitachse **nicht messbar**, nur Auskunft. ⚠️ **Fakt dazu:** In E3 wuchs der Stablecoin-Umlauf fast durchgehend, und die Altcoins fielen trotzdem gegen BTC (§15.10). Die Faustregel *Stablecoins steigen → Alts steigen* hat in E3 **nicht** gegolten |
| **Verwässerung** (Umlaufmenge 180 T vor dem Ereignis) | Coin Metrics `splycur` 66 Coins ab 2013 (eher ältere Coins); CoinGecko `umlaufmenge_cg` ab 21.09.2025. A1-Ereignisse mit Wert: **E2 86** (H 6, M 28, S 52), **E3 209** (H 6, M 31, S 172) |

### 16.3 Messplan (vorab; Einstieg A1, Ausstiege X4/X5 wie §15.9; Vergleich, Kosten und Tagesklammer wie §15.4)

| | Frage | Zustand / Gruppe | Trägt (vorab) |
|---|---|---|---|
| **L1** | Bringt der Bodenkauf bei **steigender** Netto-Liquidität mehr gegen BTC? | 13-W-Änderung des **zuletzt veröffentlichten** Wochenwerts am Ereignistag (Mittwochswert gilt ab Freitag): steigend gegen fallend. Klassen **gepoolt**, je Klasse Auskunft. Verzögerung 13 W nur als Auskunft | Unterschied (steigend − fallend) **> 0 in E2 und E3** und Rang **≥ 0,95** gegen 200 **zirkuläre Verschiebungen** der Liquiditätsreihe (mindestens 26 W). Je X4 und X5 |
| **L2** | Stablecoin-Umlauf | — | **nur Auskunft** (zu wenige Wechsel) |
| **L3** | Bringt **geringe Verwässerung** mehr gegen BTC? (Kandidat je Asset) | Umlaufwachstum 180 T vor dem Ereignis, Hälften am Median **je Epoche**. Wachstum > +300 % oder Sprung > 50 % an einem Tag gilt als Datenfehler (Token-Umstellung): ausgeschlossen und ausgewiesen; bei CoinGecko nur `urteil = ok` | niedrig − hoch **> 0 in E2 und E3**, Rang **≥ 0,95** gegen 200 Permutationen des Wachstums innerhalb der Epoche. Je X4 und X5 |
| **L4** | **Kern:** Liquidität als zusätzliches **Gewicht** zum BTC-Klima? | BTC-Folgeertrag 180 T je Tag, nach Klima-Drittel (q) × Liquidität steigend/fallend | in E2 und E3 je Klima-Drittel steigend − fallend > 0 **und** Rang ≥ 0,95 (zirkulär, wie L1). Sonst bleibt die Liquidität Auskunft in der Ampel |

- **Mehrfachtesten:** 5 Hauptfragen (L1 ×2, L3 ×2, L4). Die Forderung *beide Epochen* gilt überall.
- **Folge:**
  - Trägt eines davon, kommt es als **Gewicht** in die Ampel bzw. ins Altcoin-Signal; Voranalyse vor dem Bau.
  - Trägt nichts, geht die Liquidität als **Fakt** in die Ampel und die Mail; die Altcoins gehen nach D4.

⚠️ **Ehrlich:**
- Es ist der vierte Blick auf die Altcoin-Ereignisse: **Beschreibung**.
- Bei L3 ist die Fallzahl in E2 klein (86), und Coin Metrics deckt eher Überlebende ab.
- L4 überschneidet sich mit der Klima-Messung K3 (gleiche Tage).
- **Möglicher nächster Schritt aus der Recherche, kein Teil dieses Plans:** Fassung 4 **Momentum** statt Umkehr (Querschnitt der H/M-Coins gegen BTC), eigener Plan nach diesem Ergebnis.

### 16.4 Ergebnis L1–L4 (06.10.2026, nach §16.3) — und WORAN

Belege:
- `Spot_Voranalyse_04_10/l_messung.py` → `.txt`
- Gegenprobe `l_gegenprobe.py` → `.txt`, eigener Rechenweg:
  - Liquiditätszustand 1.295 von 1.295 gleich;
  - Umlaufwachstum 8 von 8 gleich;
  - L1-Unterschied E2/E3 gleich;
  - L4 *q Mitte* E2/E3 gleich.

⚠️ In E1 steht bei L1 *Rang 0,00*, weil alle Ereignisse in steigende Liquidität fielen. Dort ist kein Vergleich möglich; E1 ist ohnehin nur Auskunft.

**Nach der vorab festen Regel trägt keine der fünf Fragen.**

| | E2 2021–23 | E3 ETF-Markt | Urteil |
|---|---|---|---|
| **L1** Liquidität × Bodenkauf, X4 | steigend +15,6 % gegen fallend +2,6 % gg. BTC · **+12,9 Pp, Rang 0,97** (nur 70 von 557 Ereignissen in steigender Liquidität) | −6,8 % gegen −7,8 % · +1,0 Pp, Rang **0,57** | trägt nicht (E3) |
| **L1** X5 | +11,0 Pp, Rang 0,94 | +1,3 Pp, Rang 0,56 | trägt nicht |
| **L2** Stablecoins (Auskunft) | steigend +2,6 % · fallend +5,4 % | steigend **−9,3 %** · fallend −0,2 % | Faustregel in **beiden** Epochen **umgekehrt** |
| **L3** geringe gegen hohe Verwässerung, X4 | +3,7 Pp, Rang 0,81 (n 85) | **−8,6 Pp**, Rang 0,04 (n 191, 15 Datenfehler aus) | trägt nicht; in E3 eher umgekehrt |
| **L3** X5 | +4,7 Pp, Rang 0,73 | −8,0 Pp, Rang 0,08 | trägt nicht |
| **L4** Kern BTC 180 T, *q Mitte* | **+68,7 Pp**, Rang 0,91 | +20,9 Pp, Rang 0,58 | trägt nicht |
| **L4** *q billig* / *q teuer* | −1,0 Pp (0,56) / nicht beurteilbar (fast nur steigend) | nicht beurteilbar (54 Tage, alle steigend) / **−14,0 Pp** (0,27) | trägt nicht. Auskunft E1 2019/20: steigende Liquidität ging **schlechter** aus (−87 / −58 Pp) |

**WORAN:**

| | |
|---|---|
| **Liquidität wirkte 2021–23, im ETF-Markt nicht** | Das passt genau zur Recherche (CF Benchmarks: 2025/26 entkoppelt). Ein Gewicht, das in der laufenden Epoche nichts trennt, verbessert die Ampel nicht. In E2 hängt der Effekt zudem an **70** Ereignissen in wenigen Phasen |
| **Stablecoins: das Gegenteil der Faustregel** | Wachsender Stablecoin-Umlauf ging in **beiden** Epochen mit **schlechteren** Bodenkäufen einher. Wenige Phasen, also keine Regel, aber die Faustregel ist für uns widerlegt |
| **Die Verwässerung ist mit unseren Daten NICHT messbar** | Coin Metrics zeigt bei **45 von 85** (E2) bzw. **29 von 48** (E3) Ereignissen **keine** Veränderung in 180 T. Vermutlich zählt die Reihe bei vertragsgebundenen Tokens die ausgegebene Menge, und Freigaben aus Sperrverträgen sieht sie nicht (nicht geprüft). CoinGecko gibt es erst ab 09/2025. **Und:** Keyrock misst **bevorstehende** Freigaben (Wirkung ab 30 T vorher), wir die **vergangene** Ausweitung. Das ist eine andere Frage. ⇒ **Verworfen, weil:** kein historischer Freigabekalender. **Neu prüfen, falls** ein Freigabekalender (z. B. Tokenomist) mit Historie verfügbar ist |
| **Kern: Liquidität ändert das Klima-Urteil nicht stabil** | Das Vorzeichen wechselt zwischen den Epochen (E1 negativ, E2 und E3 *Mitte* positiv, E3 *teuer* negativ) |

**Zwischenfazit zum Ziel:**
- Die Makro-Liquidität **rettet** den Altcoin-Spot nicht. Sie **bestätigt** den Bruch im ETF-Markt: 2021–23 hing der Erfolg des Bodenkaufs an der Liquidität, seit 2024 nicht mehr.
- **Für den Betrieb:**
  - Netto-Liquidität (Stand und 13-W-Richtung) und Stablecoin-Umlauf kommen als **Fakt** in die Klima-Ampel und die Mail, ohne Gewicht (Vorgabe 01.10.).
  - Am Kern-Aufbau 70/20/10 mit R1 ändert sich nichts.
- **Nächster Schritt (Nutzer):**
  - entweder Fassung 4 **Momentum** statt Umkehr (Literatur §16.1), eigener Plan;
  - oder D4: Altcoin-Spot ruht als Regel, Auskunft in der Mail, Wiedervorlage vorwärts.

## 17. Messplan Altcoin Fassung 4 — Momentum statt Umkehr, VOR der Messung (06.10.2026; Nutzer: *„Ok, messe alles durch und stimmen die Punkte danach ab“*)

**Warum Fassung 4 (E-63):**
- Drei Fassungen *Bodenkauf* (eine Umkehr-Wette) tragen nicht (§15.7, §15.10).
- Die Literatur (§16.1) findet im Krypto-Querschnitt **Momentum**. Eine Umkehr gibt es nur kurz und nur bei kleinen, illiquiden Coins.
- ⇒ Die Gegenhypothese wird gemessen: **Stärke kaufen statt Schwäche.**

| Fall | Regel | Klassen |
|---|---|---|
| **M1 Querschnitt 4 W** | Am Monatsersten t: Rang der Coins der Klasse nach Ertrag **gegen BTC** über 28 T. Kauf des **oberen Fünftels** (mindestens 2), gleich gewichtet, Schluss t+1; Verkauf nach 28 T | H, M, S |
| **M2 Querschnitt 12 W** | wie M1, Rückblick **84 T** | H, M, S |
| **M3 Trend gegen BTC je Coin** | Kauf, wenn Coin/BTC über seinen 50-T-Schnitt schließt **und** der 28-T-Ertrag gegen BTC > 0 ist (Signal t, Kauf t+1). Verkauf, wenn Coin/BTC unter den 50-T-Schnitt schließt (t+1), höchstens 365 T. Neuer Kauf erst nach dem Verkauf | H, M, S |
| *M0 Auskunft* | Literatur 1 W: Rückblick 7 T, Halten 7 T, wöchentlich, **brutto und netto** | H, M |

**Maßstab und Kosten (wie §15.4):**
- Vorteil gegen BTC an denselben Tagen; Coin 1,25 % je Seite, BTC 0,4 %.
- Bei M1/M2 voller Umschlag je Monat. Als Auskunft kommt **brutto** dazu, damit Signal und Kosten getrennt sichtbar sind.
- Eingestellte bis zum letzten Kurs.
- Klasse am Monatsersten wie §14; gerankt werden nur Coins mit Kurs an t und t−Rückblick.

**Nullwelten:**
- **M1/M2:** am selben Monatsersten **zufällig** gleich viele Coins derselben Klasse, 200 Ziehungen. Die Frage: Bringt die **Auswahl** etwas?
- **M3:** 20 Zufallseinstiege desselben Coins im selben Kalenderjahr, gleiche Ausstiegsregel (N1 wie §15.4).

**Statistik:**
- M1/M2: Vorteil je Monat (Portfolio), Mittel und Median über die Monate.
- M3: Tagesklammer je Einstiegstag.

**Trägt (vorab):** in **E2 und E3** Mittel **und** Median > 0 **und** Rang ≥ 0,95.
- 9 Fälle (M1–M3 × H/M/S). M0 und E1 nur Auskunft.

**Folge:**
- Trägt ein Fall: Voranalyse für den Betrieb (Signal je Monat, Bitpanda-Katalog, Betriebsprüfung).
- Trägt keiner: WORAN, dann Abstimmung über D4.

⚠️ **Ehrlich:**
- Es ist der fünfte Blick auf die Altcoin-Daten seit §14: **Beschreibung**.
- M1/M2 haben je Epoche nur rund 36 bzw. 32 Monate.
- Die Ränge vergleichen Coins untereinander (Regel 3 erlaubt den Querschnitt). Ein **Hebel** folgt daraus nie (Regel 3).

### 17.1 Ergebnis Fassung 4 Momentum (06.10.2026, nach §17) — und WORAN

Belege:
- `Spot_Voranalyse_04_10/m4_messung.py` → `.txt`
- Gegenprobe `m4_gegenprobe.py` → `.txt`: 10 von 10 gleich; vier Monatsportfolios (Auswahl und Ertrag) und sechs Trend-Handel mit eigener Schleife direkt aus SQL

**Vorteil gegen BTC nach Kosten (M1/M2 je Monat, M3 je Handel mit Tagesklammer):**

| Fall | E2 Mittel / Median · Rang | E3 Mittel / Median · Rang | E3 brutto · ganze Klasse |
|---|---|---|---|
| M1 4 W · H | −3,4 / −5,3 % · 0,14 | −1,9 / −2,7 % · **0,95** | −0,3 % · **−4,6 %** je Monat |
| M1 · M | +0,5 / −6,9 % · 0,65 | −10,0 / −12,9 % · 0,03 | −8,4 % · −8,2 % |
| M1 · S | +3,0 / −6,5 % · 0,86 | −8,9 / −8,1 % · **0,00** | −7,3 % · −7,0 % |
| M2 12 W · H/M/S | −1,4 bis +2,8 % / Median ≤ −2,4 % | −2,4 bis −8,6 % · Rang 0,02–0,92 | −0,8 bis −7,0 % |
| M3 Trend · H | +1,5 / −4,1 % · 0,44 | −1,7 / −4,3 % · 0,93 | −0,1 % |
| M3 · M | +0,9 / −5,0 % · 0,29 | −5,5 / −6,4 % · **0,00** | −3,9 % |
| M3 · S | +2,5 / −4,8 % · **1,00** | −4,9 / −5,8 % · **0,00** | −3,3 % |
| *M0 1 W (Auskunft)* | H −1,1 % · M −1,1 % (brutto +0,6 %) | H −2,0 % · M −3,7 % (Rang 0,01) | brutto −0,3 / −2,1 % |

- **Nach der vorab festen Regel: keiner der 9 Fälle trägt.**
- **M3:** Die Haltedauer liegt bei nur 8–14 T, und nur 14–23 % der Handel schlagen BTC.

**WORAN:**

| | |
|---|---|
| **Im ETF-Markt dreht Momentum bei M/S ins Gegenteil** | Ausgewählte Stärke ist **schlechter** als eine Zufallsauswahl (Rang 0,00–0,03). Stärke bei Mid- und Smallcaps kehrt um. Das ist der Gegenbefund zu §15: Dort war der Boden *besser als Zufall* (E2), aber gegen BTC verloren. Hier ist es weder das eine noch das andere |
| **Highcaps: Auswahl hilft, gegen BTC reicht es nicht** | In E3 liegt die ganze H-Klasse im Mittel bei **−4,6 % je Monat** gegen BTC. Die Momentum-Auswahl verliert nur −1,9 % (Rang 0,95), aber sie verliert |
| **Nicht die Kosten, die Grundrate** | Schon **brutto** ist E3 bei M/S negativ (−3 bis −8 %). Kosten verschlimmern, entscheiden aber nicht |
| **Literatur (1 W) bei uns nicht nachweisbar** | brutto +0,6 % in E2, negativ in E3. Die Befunde aus 2014–2018 gelten im ETF-Markt nicht mehr |

## 18. Gesamtbild Altcoin-Spot nach vier Fassungen und der Makro-Messung — Punkte zur Abstimmung (06.10.2026)

**Was jetzt feststeht** (§14.6, §15.7, §15.10, §16.4, §17.1; je mit Gegenprobe):

| | |
|---|---|
| **Grundrate** | Im ETF-Markt verliert **jede** Altcoin-Klasse gegen BTC: Highcaps −16 %/−29 % (§14.6), je Monat H −4,6 %, M −8 %, S −7 % (§17.1) |
| **Zeitpunkt** | Umkehr (Bodenkauf, 3 Fassungen) und Stärke (Momentum, 3 Formen) überwinden die Grundrate nicht. Mit Führung, ohne Führung, kurz, über den Zyklus |
| **Makro** | Liquidität trennte 2021–23, im ETF-Markt nicht. Stablecoins sind umgekehrt zur Faustregel. Die Verwässerung ist mit unseren Daten nicht messbar |
| **2021–23** | Es gab Potential: Highcaps-Swing +21/+23 % gg. BTC, Liquidität +13 Pp. Diese Lage besteht seit 2024 **nicht** |
| **Ehrlich** | Es sind viele Blicke auf dieselben Daten. Die Ergebnisse sind **Beschreibung**, sie stimmen aber in **einer** Richtung überein |

**Zur Abstimmung:**

| # | Punkt | Vorschlag |
|---|---|---|
| **A1** | Altcoin-Spot als **Regel** | **D4: ruht.** Kein Kauf- oder Verkaufssignal für Altcoins im Spot |
| **A2** | **Vorwärtstest** statt weiterer Rückblicke | Ab jetzt werden Boden + Wende (A1/X5) und die Momentum-Auswahl der Highcaps (M1-H) **protokolliert**, ohne Geld, als Fakt in der Ampel. Abrechnung nach 6 und 12 Monaten gegen BTC. Das ist der einzige saubere Test (E-63) |
| **A3** | **Wiedervorlage** mit Auslöser statt Kalender (Regel 1) | erneute Messung, sobald (a) die Altseason-Breite ≥ 75 % erreicht oder (b) Liquidität und BTC wieder gleichlaufen. Spätestens ist die Abrechnung aus A2 der Anlass |
| **A4** | **Klima-Ampel und Fakt-Mail** (S7/O27, Ersatz für die angehaltene Kette) | als Fakten ohne Gewicht: BTC-Klima q mit K1-Hinweis und Rückkauf-Hinweis, Netto-Liquidität (Stand + 13-W-Richtung), Stablecoin-Umlauf, Altseason-Breite, BTC-Dominanz, Protokoll aus A2. Danach als nächster **Bau**: Voranalyse, dann Betriebsprüfung am NB |
| **A5** | **Kern** | unverändert: 70/20/10 (BTC/ETH/SOL) mit Ausgleich über die Raten (R1), K1 als Hinweis |
| **A6** | **Verwässerung** | verworfen, bis ein Freigabekalender mit Historie verfügbar ist; Quelle prüfen nur auf Wunsch |

### 18.1 Begriffsklärung „ETF-Markt“ (06.10.2026; Nutzer: *„es hört sich an, als ob wir ETF traden“*)

- **„ETF-Markt“ ist nur der Name der Epoche E3:** der Zeitraum **ab 11.01.2024**, dem ersten Handelstag der US-Spot-ETFs auf BTC.
- **Gehandelt und gemessen werden ausschließlich Coins** (Kurse aus `messdaten.db`, Kosten wie Bitpanda), **keine ETFs**.
- **Gemessen ist nur:** Ab 2024 verhalten sich die Altcoins gegen BTC anders als 2021–23.
- **Nicht gemessen ist, dass die ETFs die Ursache sind.** Das ist eine Vermutung aus der Recherche (Block Scholes, §16.1: Kapital in BTC-ETFs gebunden). Andere Ursachen sind ebenso möglich, etwa mehr neue Tokens mit kleinem Umlauf, Memecoins oder die Zinslage.
- **Ab jetzt** steht in neuen Texten **„E3 (ab 2024)“** statt „ETF-Markt“, damit der Name keine Ursache unterstellt. Ältere Abschnitte bleiben unverändert und sind so zu lesen.

## 19. Neue Zielgröße Altcoins: ASYMMETRIE statt Durchschnitt (06.10.2026; E-71)

Nutzer 06.10.: *„Altcoins sind mehr als 2 Jahre gefallen und sollten einen gewissen Boden erreicht haben, und je nach Wirtschaftslage kann es auch wieder eine massive Altseason geben. Offenbar haben wir aber keine Lösung zur Thematik, wie wir die Altcoin-Diamanten finden. Ziel sollte sein, aus den unsicheren Assets jene zu identifizieren, welche ein ausgewogeneres bzw. möglichst asymmetrisches Chance-Risiko-Verhältnis aufzeigen.“*

**Was das an §14–§18 ändert:**
- Die vier Fassungen fragten: *Schlägt eine Regel BTC im **Mittel und Median**?*
- Diamanten zu finden ist eine Frage nach dem **rechten Ende**: wenige große Gewinner, viele Verlierer. Bei einer solchen Verteilung ist der **Median von Natur aus negativ**.
- ⇒ Die Forderung *Median > 0* hätte jede Diamanten-Strategie **schon vom Aufbau her** verworfen. Die Ergebnisse §14–§18 bleiben gültig, beantworten aber **diese** Frage nicht.
- A1–A6 (§18) ruhen bis zur Asymmetrie-Messung. Unabhängig davon gilt: Der Kern bleibt unverändert, Liquidität und Stablecoins sind Fakt.

**Fakt Lage heute** (Auskunft, keine Bewertung — Regel 4; Klasse am Monatsersten, Median je Coin):

| Stichtag | Klasse | Abstand zum Allzeithoch | gegen BTC | Hoch vor |
|---|---|---|---|---|
| 01.01.2023 (Boden davor) | H / M / S | −89 / −93 / −93 % | −73 / −81 / −84 % | 20 / 16 / 18 Monaten |
| **20.09.2026** | H / M / S | **−83 / −95 / −97 %** | **−90 / −96 / −98 %** | **44 / 31 / 56 Monaten** |

⇒ Die Altcoins stehen heute **tiefer und länger** unter dem Hoch als am Boden 2023, gegen BTC deutlich tiefer. Das ist ein **Fakt**. Ob daraus ein Boden folgt, ist eine Bewertung und erst zu messen.

**Weg (Vorschlag, Voranalyse folgt nach Ja):**

| | |
|---|---|
| **Zielgröße** | je Asset und Monatserstem über 12 und 24 Monate: **rechtes Ende** (Anteil ≥ ×3 bzw. ≥ ×2 des Einstiegs, höchster Stand) gegen **linkes Ende** (Anteil ≤ −70 %, eingestellt). Zusätzlich das Ergebnis eines **Korbs** kleiner gleicher Einsätze gegen BTC |
| **Merkmale je Asset** (Querschnitt, Regel 3) | Tiefe und Dauer des Absturzes · **Basisbildung** (Schwankung zusammengezogen; Bezug Spot M-0) · Widerstandskraft (hielt das Tief, fiel weniger als die Klasse) · Umsatz hält trotz Kursverfall · Alter/Überleben · TVL gegen Kurs (188 Protokolle) · aktive Adressen (66 Coins) · Positionierung (Funding, Terminmarkt) |
| **Nullwelt** | Merkmal innerhalb desselben Datums vertauscht |
| ⚠️ **Grenze** | Es gibt nur **zwei** Alt-Aufschwünge in den Daten (2019–21 und 2023/24). In E3 (ab 2024) ist noch keiner abgeschlossen. ⇒ Das Ergebnis ist **Beschreibung**; ein Vorwärtsprotokoll gehört dazu |

### 19.1 Vorprüfung Asymmetrie (`as_vorpruefung.py` → `.txt`; nur Grundrate und Datenlage, kein Merkmalsschnitt)

**Zielgröße je Coin und Monatserstem** (Kauf am Schluss t+1):
- **R2 / R3:** Der höchste Schluss im Fenster erreicht das Zwei- bzw. Dreifache des Einstiegs; das ist das **Potential**.
- **L:** Der tiefste Schluss liegt bei −70 % oder tiefer, **oder** der Coin wird eingestellt.

**Grundrate, Fenster 12 Monate:**

| Epoche | Klasse | Paare / Anker | R2 | R3 | L | davon eingestellt | Endwert Median | Korb gg. BTC |
|---|---|---|---|---|---|---|---|---|
| E1 2019–20 | H / M / S | 96 · 1.464 · 156 | 100 / 79 / 97 % | 93 / 68 / 94 % | 0 / 12 / 10 % | 0 / 3 / 10 % | +304 / +184 / +395 % | +50 / +67 / +99 % |
| E2 2021–23 | H / M / S | 493 · 3.207 · 6.794 (37 Anker) | **35 / 36 / 40 %** | 16 / 19 / 21 % | 21 / 38 / 31 % | 1 / 5 / 8 % | −14 / −39 / −21 % | −11 / −3 / −7 % |
| E3 ab 2024 | H / M / S | 251 · 1.748 · 5.472 (20 Anker) | **25 / 21 / 22 %** | 9 / 7 / 7 % | **30 / 61 / 57 %** | 6 / 4 / 18 % | −45 / −67 / −65 % | −28 / −58 / −57 % |

**24 Monate:**
- In E3 gibt es nur **8** Anker ⇒ nur Auskunft.
- In E2: R2 44–52 %, L 35–62 %.

⇒ **Auch in E3 (ab 2024) verdoppelt sich jeder vierte bis fünfte Coin binnen 12 Monaten zeitweise.** Das rechte Ende ist also vorhanden.

Gleichzeitig enden 57–61 % der Mid- und Smallcaps bei −70 % oder eingestellt. Die Frage ist also, ob ein Merkmal das rechte Ende **anhebt** und das linke **senkt**.

**Datenlage der Merkmalsquellen** (Coin-Anker mit Werten über [t−180, t], 12 Monate):

| Quelle | E2 | E3 | Folge |
|---|---|---|---|
| Kurs und Umsatz | alle | alle | Hauptmerkmale |
| TVL (188 Protokolle) | 20 % (2.092) | 30 % (2.274) | Teilmenge, eigene Nullwelt |
| Aktive Adressen (66 Coins) | 18 % (1.839) | 12 % (926) | Teilmenge, eigene Nullwelt |
| Funding | 29 % (3.054) | 49 % (3.693) | Teilmenge, eigene Nullwelt |
| Terminmarkt OI | 8 % | 18 % | **nur Auskunft** (ab 12/2021) |

**Gegenprobe der Vorprüfung** (`as_gegenprobe_vorpruefung.py` → `.txt`): 12 zufällige Coin-Anker mit eigener Schleife direkt aus SQL, R2/R3/L/eingestellt **12 von 12 gleich**.

### 19.2 Messplan Asymmetrie (vorab)

**Merkmale.**
- Alle Werte sind am Tag t bekannt.
- Gerankt wird je Stichtag **innerhalb der Klasse**.
- Die Richtung ist fachlich **nicht** vorgegeben ⇒ **zweiseitig**: Geprüft werden das oberste **und** das unterste Fünftel.

| # | Merkmal | Definition |
|---|---|---|
| F1 | Tiefe | Schluss t / Allzeithoch bis t − 1 |
| F2 | Dauer | Tage seit dem Allzeithoch |
| F3 | Schwankung | Standardabweichung der Tagesrenditen über 90 T |
| F4 | Basisbildung | Schwankung 90 T / Schwankung 365 T |
| F5 | Abstand zum Tief | Schluss t / 365-T-Tief − 1 |
| F6 | Stärke in der Klasse | 180-T-Ertrag minus Median der Klasse |
| F7 | Umsatzverlauf | mittlerer Umsatz 90 T / 365 T |
| F8 | Alter | Tage seit dem ersten Kurs |
| F9 | TVL gegen Kurs | log(TVL t / t−180) − log(Kurs t / t−180) · Teilmenge |
| F10 | Aktive Adressen | log(30-T-Mittel t / 30-T-Mittel t−180) · Teilmenge |
| F11 | Funding | Mittel der 30 T vor t · Teilmenge |
| *F12* | *OI-Änderung 90 T* | *nur Auskunft* |

**Statistik je Merkmal und Seite (Fünftel):**
- **Saldo** = Anteil R2 − Anteil L im Fünftel, abzüglich desselben Saldos der **ganzen Klasse am selben Stichtag**.
- Erst gemittelt je Stichtag (Klassen nach Paarzahl gewichtet), dann über die Stichtage.
- Ausgewiesen werden zusätzlich:
  - R2-Überschuss und L-Überschuss getrennt, dazu R3;
  - Korb des Fünftels gegen BTC und gegen den Korb der ganzen Klasse;
  - alle fünf Fünftel (Dosis-Wirkung);
  - je Klasse und je Jahr.

**Nullwelt:** das Merkmal innerhalb von Stichtag und Klasse vertauscht, 200 Ziehungen. Bei F9–F11 nur innerhalb der Teilmenge.

**Trägt (vorab), alle drei Bedingungen:**
1. Saldo-Überschuss > 0 in **E2 und E3**, mit Rang ≥ **0,975** in beiden (zweiseitig 5 %).
2. **Spiegelprobe** (stehende Regel 2.603): Lift(R2) / Lift(D2) ≥ **1,717** in E2 und E3. D2 ist das gespiegelte Ereignis *tiefster Schluss ≤ −50 % oder eingestellt*; ×2 und ÷2 sind auf der Log-Skala gleich weit. Ohne diese Probe ist *mehr Potential* nur *mehr Bewegung*.
3. **Je Asset:** Die R2-Treffer des Fünftels stammen in jeder Epoche aus mindestens **10 verschiedenen Coins** (keine Ein-Coin-Geschichte).

**Mehrfachtesten:**
- 11 Merkmale × 2 Seiten = 22 Tests.
- Bei unabhängigen Tests und *beide Epochen bei 0,975* liegt der Fehlalarm je Test bei etwa 0,06 %, für die Familie bei etwa 1,4 %.

**Stufe 2, Kombination** (Einzelbeitrag schwach, die Kombination ist die Anwendung):
- Merkmale, deren eine Seite in **E2** Rang ≥ 0,90 **und** die Spiegelprobe besteht, werden zu einem **Wert** zusammengefasst: Mittel der richtungsgerechten Perzentile innerhalb der Klasse.
- Die Auswahl fällt nur auf E2.
- Das oberste Fünftel des Werts wird **einmal auf E3** geprüft, mit Saldo-Rang ≥ 0,95 und Spiegelprobe.
- Dazu als Auskunft: der Korb gegen BTC.

**Selbsttest der Anlage, vor dem Hauptlauf:**
- (a) 40 **Zufallsmerkmale** durch dieselbe Anlage. Erwartet sind höchstens 2,5 % je Epoche über 0,975, und kein einziges *trägt* in beiden.
- (b) Ein **gepflanztes** Merkmal = R2-Ausgang · 0,3 + Normalrauschen muss *tragen*.
- Fällt (a) oder (b) durch, wird nicht gemessen; erst die Anlage reparieren.

**Die sechs Prüfungen vor jeder Meldung:**
- Nullwelt;
- Zeitstabilität (je Jahr);
- **Weglassprobe**: ohne die 5 Coins mit dem größten Beitrag;
- Mehrfachtesten;
- Ebene: Klasse;
- je Asset.

**Folge:**
- Trägt ein Merkmal oder die Kombination: Voranalyse *Diamanten-Kandidaten* für die Ampel. Gemeint ist eine Liste je Monat mit Begründung als **Auskunft**, mit kleinem Einsatz je Coin, und dazu das Vorwärtsprotokoll.
- Trägt nichts: WORAN, dann Abstimmung.

### 19.3 Gegenprüfung des Plans

| | |
|---|---|
| **Vorgriff** | Alle Merkmale nutzen nur Daten bis t. Umsatz `U90` ist schon um einen Tag verschoben (s3_stufe1), das Allzeithoch reicht bis t, der Kauf erfolgt zum Schluss t+1. TVL, Adressen und Funding gelten am Tag ihres Datums ⚠️; ob das der Veröffentlichungstag ist, wird im Lauf je Quelle ausgewiesen (Tageswert an Stundenanker war schon einmal ein Vorgriff, hier ist die Auflösung Tag gegen Monat) |
| **Überleben** | Eingestellte zählen ins **linke** Ende. Genau das ist bei Smallcaps das Risiko |
| **Grundgesamtheit** | wie §14 (Universum ohne Stablecoins, Sondertokens, BTC/ETH/SOL), Klasse am Stichtag. Nicht verändert |
| **Überlappung** | 12-Monats-Fenster an Monatsersten überlappen. Die Nullwelt vertauscht innerhalb des Stichtags, die Zeitstruktur bleibt erhalten |
| **Fallzahl** | E2 37 und E3 20 Stichtage. H hat nur 13–20 Coins je Stichtag, also 3–4 im Fünftel ⇒ H vor allem gepoolt, je Klasse Auskunft |
| **Ehrlich** | Zwei Alt-Aufschwünge in den Daten. E1 (2019–20) war ein Aufschwung, in dem fast **alles** stieg; dort trennt kein Merkmal, also nur Auskunft. Es ist **Beschreibung**; das Vorwärtsprotokoll ist der eigentliche Test |

## 20. Monatlicher MACD der Altcoins — Messplan VOR der Messung (06.10.2026)

Nutzer 06.10.: *„Prüfe den monatlichen MACD bei den Altcoins – dies war erst 3-mal der Fall und jedes Mal Altseason.“*

**Einordnung:**
- Ein Marktsignal mit **drei** Fällen ist eine **Zeitachse** mit drei Beobachtungen. Eine Nullwelt kann darüber nicht entscheiden (2.599).
- ⇒ Das Ergebnis ist **nur Auskunft**: Wann trat das Signal auf, was folgte, und gab es **Fehlsignale**?
- Gewichtet wird höchstens, wie Makro (Vorgabe 01.10.).

**Daten:**
- CoinMetrics Community API (frei, ohne Schlüssel), Tageswert `CapMrktCurUSD` aller 135 dort geführten Assets.
- Daraus ohne BTC, Stablecoins, Wrapped/Bridge-Tokens und Doppelzählungen (bnb_eth, flow_native, wnxm, leo-Zweitnetz) ein **Altcoin-Marktwert**.
- Schreibt **nur** nach `data/_spot/altcap.db` (Messdatei des Spot-Strangs).
- ⚠️ SOL, TON, HYPE und andere fehlen bei CoinMetrics. Der Index ist also ein Näherungswert, vor allem für die Zeit ab 2021.

**Reihen (alle Auskunft):**

| | |
|---|---|
| **I1** | Altcoin-Marktwert in USD (mit ETH, ähnlich TOTAL2) |
| **I2** | I1 / BTC-Marktwert |
| **I3** | ohne ETH, in USD (ähnlich OTHERS) |
| **I4** | I3 / BTC-Marktwert |

**Signal:**
- MACD(12, 26, 9) auf **Monatsschlüssen**; gilt am Monatsende, Handel ab dem Folgemonat.
- **S:** MACD-Linie kreuzt die Signallinie nach oben.
- **N:** MACD-Linie kreuzt die Nulllinie nach oben.
- Die ersten 35 Monate je Reihe sind Einschwingzeit und werden nicht gewertet.

**Was folgte**, je Signal 3, 6 und 12 Monate danach:
- I1 und I2;
- höchster Stand von I2 in 12 Monaten;
- **Altseason** (vorab):
  - I2 steigt binnen 12 Monaten um **≥ +50 %** gegenüber dem Signalmonat;
  - zusätzlich ab 2018 die Breite aus §13.4: ≥ 75 % der Top 50 schlagen BTC über 90 T.

**Vergleich:**
- alle Monate ohne Signal (Grundrate);
- Zählung der **Fehlsignale**, also Signale ohne folgende Altseason.

**Heute:** Wo stehen MACD und Signallinie jeder Reihe zum letzten Monatsschluss?

### 20.1 Ergebnis monatlicher MACD (06.10.2026, nach §20) — nur Auskunft

Belege:
- `lade_altcap.py`: CoinMetrics, 135 Assets, 347.242 Tageswerte, nach `data/_spot/altcap.db`.
- `macd_messung.py` → `.txt`.
- Gegenprobe `macd_gegenprobe.py` → `.txt`:
  - eigene EMA-Schleife: alle Kreuzungsdaten gleich;
  - Kettenindex in 85 von 86 Monaten ohne Zu- oder Abgang gleich der einfachen Summe. Der eine Monat (04/2023) weicht um 0,3 % ab, weil ein Asset dort an einzelnen Tagen den Marktwert 0 hat.

Der Index umfasst 93 Altcoins (2017: 19, 2021: 87, 2026: 70); SOL, TON und andere fehlen. Gewertet wird ab 12/2016.

| Reihe · Signal | Signale (Monat) | danach Altseason (Alt/BTC ≥ +50 % binnen 12 M) |
|---|---|---|
| **I3 ohne ETH, USD · MACD über Null** (am nächsten an *OTHERS*) | **3:** 03/2017 · 12/2020 · **11/2024** | **JA · JA · nein** (11/2024: Alt/BTC 12 M −23 %, Höchststand nur +21 %) |
| I1 mit ETH, USD · Signallinie | 3: 07/2020 · 11/2023 · 07/2025 | JA · nein · nein |
| I1 · Nulllinie | 2: 11/2020 · 02/2024 | JA · nein |
| I2 Alt/BTC · Signallinie | 5: 03/2017 · 07/2020 · 08/2022 · 12/2024 · 07/2025 | JA · JA · nein · nein · nein |
| I2 · Nulllinie | 1: 04/2017 | JA |
| I3 · Signallinie | 2: 07/2020 · 11/2023 | nein · nein |
| I4 ohne ETH / BTC · Signallinie | 5: 03/2017 · 08/2020 · 01/2021 · 07/2023 · 08/2024 | JA · nein · JA · nein · JA |
| I4 · Nulllinie | 1: 05/2017 | nein |

- **Grundrate:** In **25–26 %** aller Monate folgte binnen 12 Monaten eine Altseason.
- **Über alle Signale:** 2/5 (I1), 3/6 (I2), 2/5 (I3), 3/6 (I4), also rund **40–50 %**. Das ist etwas besser als die Grundrate, aber **nicht „jedes Mal“**.
- **Die Aussage „erst 3-mal, jedes Mal Altseason“** passt in unseren Daten am ehesten zu **I3, Nulllinie**: drei Signale. Die ersten beiden (2017, 2020) gingen einer Altseason voraus, das **dritte (11/2024) nicht**.
  - Die Faustregel stammt vermutlich aus der Zeit **vor** 2024.
  - Seit 2024 gab es in jeder Form **nur Fehlsignale**, außer I4 08/2024 (Höchststand +100 % gegen BTC, danach wieder abgegeben).
- ⚠️ Die Breite ≥ 75 % wird in den 12 Monaten nach fast **jedem** Signal erreicht (87–100 %). Sie trennt hier also nicht.

**Heute** (Monatsschluss 30.09.2026):

| Reihe | Lage |
|---|---|
| I1 und I3 (USD) | MACD unter Null, unter der Signallinie, Histogramm fallend |
| I2 und I4 (gegen BTC) | MACD unter Null, aber **knapp über der Signallinie** (Histogramm leicht positiv) |

**Zwischenfazit:**
- Der monatliche MACD ist mit 1–5 Fällen je Form eine **Auskunft**, kein Signal (Regime nicht vorab erkennbar, 2.599).
- Er gehört als **Fakt** in die Klima-Ampel: Stand von MACD und Signallinie für I2 und I4, letztes Kreuz.
- Die Einschränkung gehört immer dazu: Das letzte Nulllinien-Kreuz (11/2024) war ein Fehlsignal.

### 20.2 Abgleich mit der Quelle des Nutzers (06.10.2026; Bild eines X-Beitrags)

Die Behauptung: *„Der monatliche MACD bei Alts hat gerade bullisch gekreuzt. Die letzten 3 Male: 2017, 2020, 2023. Alle 3 endeten in Altcoin-Saison.“* Das Bild zeigt den Gesamtmarktwert im Monatschart, MACD(12, 26, 9), Kreuz mit der **Signallinie**.

| | Quelle | unsere Messung (I1 Signallinie, ähnlich) |
|---|---|---|
| **Signale** | 2017 · 2020 · 2023 | 03/2017 (I2–I4) · **07/2020 · 11/2023 · 07/2025** |
| **„Altcoin-Saison“** | gemeint: der Alt-Marktwert steigt **in USD** stark | 07/2020: I1 +271 % in 12 M, **BTC +275 %** · 11/2023: I1 **+116 %**, **BTC +159 %**. ⇒ In USD stark, **gegen BTC nicht** |
| **ausgelassen** | — | **07/2025:** I1 −56 % in 12 M (BTC −45 %). Das Kreuz steht in unserer Näherung, im Bild nicht. Unser Index ist ohne SOL, TON und andere; ob das Kreuz im Original-Index fehlt, ist nicht geprüft |
| **„gerade gekreuzt“** | 2026 | In unserer Näherung zum Monatsschluss 30.09. **noch nicht**: Histogramm −3,15, aber steigend seit 06/2026 (−6,80). Der **laufende** Oktober steht bei −1,78. ⚠️ Ein Kreuz auf einer **nicht abgeschlossenen** Monatskerze kann bis zum 31.10. wieder verschwinden (die letzte Periode ist nicht abgeschlossen) |
| **Grundrate** | — | In 24 % aller Monate verdoppelte sich I1 binnen 12 Monaten; Median +12 %, BTC im selben Fenster +57 % |

⇒ **Die Aussage ist in USD für 2020 und 2023 richtig**: Die Altcoins stiegen danach stark. **Gegen BTC** stimmt sie nur für 2017. Im Fenster von 12 Monaten stieg BTC 2020/21 genauso stark und 2023/24 stärker. Das Kreuz 07/2025 fehlt in der Aufzählung. Als **Fakt** für die Ampel taugt der Stand (Histogramm steigt, Kreuz nahe); als Signal mit drei Fällen nicht.

### 19.4 Selbsttest NICHT bestanden — die Spiegelschwelle 1,717 passt hier nicht; Vorschlag *bewegungsgleiche Spiegelprobe* (06.10.2026)

**Selbsttest** (`as_messung.py` → `.txt`):

| Teil | Ergebnis |
|---|---|
| (a) 80 Zufallstests | Rang ≥ 0,975 in E2 zu 2,5 %, in E3 zu 1,2 %, in beiden 0; trägt 0 ⇒ **bestanden** |
| (b) gepflanzt 0,3 · R2 + Rauschen | **sicher gefunden**: Saldo +9,1 / +9,9 Pp, Rang 1,000 / 1,000. Die Spiegelprobe verwirft es aber: 1,21 / 1,38 < 1,717 ⇒ **nicht bestanden** |

⇒ Nach Plan wird **nicht gemessen**. Die Schwelle 1,717 war für **stündliche Hebel-Ereignisse** geeicht (2.603), nicht für 12-Monats-Fenster.

**Eichung nach der Methode vom 26.09.** (`as_eichung_spiegel.py` → `.txt`): Eine **feste** Verhältnisschwelle trennt hier nicht.
- In der reinen Bewegungswelt steigt das Verhältnis mit der Stärke mit: E3 von 1,08 auf 1,48.
- Die Regel *höchstes 97,5. Perzentil* ergäbe 1,557.
- Bei dieser Schwelle fände die Probe die Richtung 0,3 nie, die Richtung 0,6 nur in E3.
- ⇒ Das ist dieselbe Falle wie am 26.09.: **Das Verhältnis vermischt Stärke und Richtung.**

**Vorschlag: bewegungsgleiche Spiegelprobe** (`as_spiegel_bewegt.py`):
- *Hebt ein Merkmal die Chance auf eine Verdopplung so stark wie reine Bewegung, dann muss es das Absturzrisiko **weniger** heben.*
- Verglichen wird mit den **200 Bewegungswelten** (f = s · (R2 + D2) + Rauschen, s von 0 bis 2,0), deren **beobachteter** Lift(R2) dem des Merkmals am nächsten liegt.
- Das Merkmal besteht, wenn sein Lift(D2) **unter dem 2,5. Perzentil** dieser Welten liegt.

| Selbsttest der Probe, je 40 Ziehungen | E2 | E3 | **beide** (das zählt für *trägt*) |
|---|---|---|---|
| Lauf 1/2: Zuordnung über den **Mittelwert** je Stärke (Gitter 0,1 bzw. 0,05) | Bewegung 5–18 % | 0–12 % | 0–5 % ⇒ zu lax je Epoche. Ursache: Ein zufällig hoher Lift wurde mit zu starker Bewegung verglichen |
| **Lauf 3: nächste Nachbarn im beobachteten Lift** (`as_spiegel_nachbarn.txt`) — reine Bewegung | 0–5 % | 0–5 % | **0 %** |
| Lauf 3 — Zufallsmerkmale | 0 % | 8 % | **0 %** |
| Lauf 3 — Richtung s 0,15 / **0,3** / 0,6 | 92 / **100** / 100 % | 75 / **100** / 100 % | 68 / **100** / 100 % |

⚠️ **Ehrlich:**
- Je Epoche schwankt die Fehlalarmquote mit 40 Ziehungen zwischen 0 und 8 %: 3 von 40 sind 7,5 %, das Band reicht bis rund 20 %.
- Entscheidend ist *beide Epochen*: **0 von 200** Bewegungs- und Zufallswelten.

**Zur Freigabe (Nutzer):** In §19.2 wird die Spiegelprobe *Verhältnis ≥ 1,717* durch die **bewegungsgleiche Spiegelprobe (Lauf 3)** ersetzt, in E2 und E3. Alles andere bleibt, wie vorab festgelegt. Danach läuft zuerst der Selbsttest (b) erneut, erst dann die Messung.

### 19.5 Entscheid und Maßstab *Systemfunktion oder Newsletter* — festgelegt VOR dem Ergebnis (06.10.2026; E-72)

Nutzer 06.10.: *„Denke, wir sollten alle Möglichkeiten prüfen und gegenprüfen, du entscheidest jetzt. Wichtig wäre die Zielerreichung, und hier bin ich nicht sicher, ob das ein schlechter Newsletter wird oder echte Systemfunktionalität.“*

**Entschieden:**
- Die bewegungsgleiche Spiegelprobe (§19.4, Lauf 3) ersetzt 1,717.
- Gemessen wird der volle Plan §19.2: alle 11 Merkmale beidseitig, die Kombination E2 → E3, 24 Monate als Auskunft.
- Der Selbsttest läuft erneut vorweg.

**Maßstab, vorab:**

| Ergebnis | Was es ist | Was gebaut wird |
|---|---|---|
| **A · Systemfunktion** | Ein Merkmal **oder** die Kombination *trägt* nach §19.2, **und** der Korb des Fünftels hat in E3 ein besseres Verhältnis aus Chance und Risiko als die Klasse (Saldo > 0, Spiegelprobe besteht) | Monatliche **Kandidatenliste** am NB, ohne Desktop-Handgriff (B1–B9). Je Coin die Begründung und ein **kleiner fester Einsatz**. **Vorwärtsprotokoll** mit Abrechnung nach 6 und 12 Monaten gegen die Klasse und gegen BTC. Erst danach Geld in nennenswerter Höhe |
| **B · Hinweis mit Vorbehalt** | Etwas trägt nur in **einer** Epoche, oder nur die Kombination in E2 | **Kein** Signal. Das Vorwärtsprotokoll läuft ohne Geld; die Entscheidung fällt nach 6 Monaten |
| **C · Newsletter** | Nichts trägt | Nur Fakten in der Ampel (Lage, MACD, Liquidität, Stablecoins), ausdrücklich **ohne** Kaufaussage. Altcoins bleiben Auskunft (D4) |

⚠️ Ein *Newsletter* ist kein Misserfolg, wenn er sich **so nennt**. Schlecht wird er erst, wenn er Fakten wie ein Signal verkauft (Regel 4).

### 19.6 Ergebnis Asymmetrie (06.10.2026, nach §19.2 mit §19.4/§19.5) — Urteil: **A · Systemfunktion, mit Vorbehalt**

**Belege:**
- `as_messung.py` → `.txt`
- Gegenprobe `as_gegenprobe.py` → `.txt`: 66 von 66 Merkmalswerten direkt aus SQL gleich, Saldo und Lifts mit pandas gleich
- Pflichtprüfungen `as_pruefungen_komb.py` → `.txt`

⚠️⚠️ **Korrigiert vor der Bewertung (mein Fehler, im Lauf gefunden):**
- `paare()` nahm auch Stichtage nach 09/2025 auf, deren 12-Monats-Fenster noch offen ist. Dort blieben nur die **später eingestellten** Coins übrig, also eine Auswahl nach der Zukunft.
- Das waren E3 mit 31 statt 20 Stichtagen und 499 Paare. Die Vorprüfung hatte es richtig.
- Die Gegenprobe fand es nicht, weil sie dieselbe Funktion nutzte. Gefunden habe ich es am Beispiel-Stichtag 08/2026, der kein volles Fenster haben kann.
- Alles wurde auf 19.681 Coin-Ankern neu gerechnet. Die Werte unten sind die korrigierten.
- ⚠️ Die Kopfzeilen im Protokoll nennen noch *1,717*. Gerechnet wurde mit der bewegungsgleichen Probe (`spiegel_ok`); die Beschriftung ist inzwischen im Code korrigiert.

**Selbsttest (korrigierte Menge):**
- (a) 80 Zufallstests: in E2 1,2 %, in E3 5,0 %, in beiden 0, trägt 0;
- (b) das gepflanzte Merkmal trägt.
- ⇒ **bestanden.**

**Was trägt (12 Monate; Saldo = Anteil *verdoppelt* − Anteil *−70 % oder eingestellt*, gegen die eigene Klasse am selben Stichtag):**

| | E2 2021–23 | E3 ab 2024 | Korb E3 gg. BTC (ganze Klasse) |
|---|---|---|---|
| **Kombination** (Wahl auf E2: **tiefer Absturz** F1 unten — korrigiert 06.10., siehe §19.7 · lange **Dauer** seit dem Hoch F2 oben · hohes **Alter** F8 oben · **TVL** wächst schneller als der Kurs F9 oben) | +11,0 Pp · Rang 1,000 · Lift R2 1,14 / D2 0,87 | **+13,2 Pp · Rang 1,000 · Lift R2 1,22 / D2 0,94**, Spiegelprobe besteht, 102 Coins | **−34 %** (−48 %) |
| **F8 Alter** allein, oberes Fünftel | +3,2 Pp · Rang 1,000 | +17,2 Pp · Rang 1,000 · R2 1,22 / D2 0,90 | −22 % (−48 %) |
| alle übrigen 20 Einzeltests | trägt nicht | | |

**Die sechs Prüfungen (Kombination):**

| | |
|---|---|
| **Nullwelt** | Rang 1,000 in beiden Epochen |
| **Dosis** | monoton. E2: −6,6 · −3,6 · −2,7 · +1,5 · +11,0 Pp. E3: −18,2 · −1,2 · −0,3 · +5,6 · +13,2 Pp. Das **unterste** Fünftel ist deutlich schlechter, die Ordnung trägt über die ganze Breite |
| **Zeitstabilität** | jedes Jahr positiv: 2019 +15 · 2020 +4 · 2021 +14 · 2022 +9 · 2023 +10 · 2024 +21 · 2025 +4 Pp. ⚠️ 2025: Lift R2 0,81, die Asymmetrie kommt dort nur aus dem **kleineren** Absturzrisiko |
| **Weglassprobe** | ohne die 5 stärksten Coins: E2 +10,4 Pp, E3 +10,3 Pp, Spiegelprobe besteht in beiden ⇒ keine Ein-Coin-Geschichte |
| **Mehrfachtesten** | 22 Einzeltests, 1 trägt (Familien-Fehlalarm vorab ≈ 1,4 %). Die Kombination ist **einmal** auf E3 geprüft |
| **Ebene / je Klasse** | H: E2 −0,1, E3 +27,9 Pp · M: E2 +14,0, E3 +27,5 Pp · S: E2 +10,3, E3 +7,9 Pp. ⇒ In der laufenden Epoche am stärksten bei **Highcaps und Midcaps** |

**Vorbehalte (gehören zu jeder Aussage):**
1. **Gegen BTC verliert auch der beste Korb in E3:** −34 % in 12 Monaten, die Klasse −48 %. Die Asymmetrie gilt **innerhalb der Altcoins**. Sie beantwortet *welche Altcoins*, nicht *Altcoins statt BTC*.
2. **Das Alter trägt mit.**
   - Die Hälfte des Kombinations-Fünftels liegt auch im obersten Alters-Fünftel.
   - Ohne F8 trägt der Rest in E3 nicht: +2,3 Pp, Rang 0,935.
   - F8 allein fällt in E2 bei der Weglassprobe (+0,7 Pp ohne DUSK, FET, WAVES, CTXC, COCOS).
   - ⇒ Die Kombination ist robuster als jedes einzelne Merkmal.
3. **Es ist der fünfte Blick auf die Altcoin-Daten.** Die Wahl fiel auf E2 und wurde einmal auf E3 bestätigt; das ist sauber, bleibt aber **Beschreibung**. Der eigentliche Test ist das Vorwärtsprotokoll.
4. **Für die Praxis zu lang:** Das Fünftel umfasst je Stichtag rund 3 Highcaps, 18 Midcaps und rund 50 Smallcaps (Beispiel 01.09.2025: ADA, LTC, UNI · ALGO, ATOM, NEAR …).

**Inhaltlich:**
- Asymmetrisch sind **etablierte Überlebende am Boden**: lange am Markt, **sehr tief gefallen** (bis 06.10. stand hier fälschlich *weniger tief*, siehe §19.7), das Hoch liegt lange zurück, die Nutzung (TVL) wächst schneller als der Kurs.
- Ihr Vorteil kommt vor allem aus dem **kleineren** linken Ende: weniger Abstürze und weniger Einstellungen.
- In E3 kommt eine höhere Chance auf eine Verdopplung dazu.

**Folge nach dem Maßstab §19.5 → A:**
- Der **Bau** einer monatlichen Kandidatenliste am NB mit Vorwärtsprotokoll ist begründet. Vor dem Bau kommt die Voranalyse des Betriebs.
- ⚠️ Für die NB-Daten (B1–B9) ist zu klären: Die Kombination braucht das **Allzeithoch** und das **erste Kursdatum** je Coin. Am NB liegen Stundenkurse erst ab 2023, also braucht es Stammdaten vom Desktop plus eine laufende Fortschreibung. Außerdem TVL am NB.
- Nicht gemessen und offen: die Wahl **innerhalb** des Fünftels, also wie lang die Liste sein soll.

**Nachtrag §19.4/§19.6:** Der Selbsttest der bewegungsgleichen Spiegelprobe (Lauf 3) wurde auf der **korrigierten** Menge (19.681 Coin-Anker) nachgerechnet (`as_spiegel_nachbarn_korr.txt`). Ergebnis in beiden Epochen:

| Welt | besteht in beiden Epochen |
|---|---|
| reine Bewegung | **0 %** |
| Zufall | **0 %** |
| Richtung s 0,3 / 0,6 | **100 %** |
| Richtung s 0,15 | 72 % |

Je Epoche liegt der Fehlalarm bei 0–5 %. Die Probe gilt damit unverändert.

### 19.7 Wie die Kandidatenliste funktioniert — Faktoren, Wirkung, Liste gegen Watchlist, Rangwechsel, Bezug zum Bestand (06.10.2026)

Nutzer 06.10.: *„Die bisherige Beschreibung der Funktionalität ist mir noch zu wenig erklärt, und welche fachlichen Faktoren nun tatsächlich zum Einsatz kommen und mit welcher Wirkung, fixe Listen vs. Watchlist, Rangänderungen über Zeit? Offenbar hat das Ganze nichts mehr mit dem Bestehenden zu tun?“*

Beleg: `as_erklaerung.py` → `.txt` (Auskunft, keine neue Hypothese).

⚠️⚠️ **Korrektur meiner Beschreibung in §19.6 und in der Meldung vom 06.10.:**
- F1 *unten* heißt **am tiefsten unter dem Allzeithoch** (F1 = Schluss / Allzeithoch − 1, das unterste Fünftel ist der größte Absturz).
- Ich hatte *weniger tief gefallen* geschrieben. Gerechnet war richtig, beschrieben falsch herum.
- Die aktuelle Liste zeigt es: 87–100 % unter dem Hoch.

**1. So entsteht die Liste (jeden Monatsersten, je Klasse H/M/S):**

| Schritt | |
|---|---|
| a | Für jeden Coin der Klasse vier Werte, alle aus Daten **bis gestern** |
| b | Jeder Wert wird in der Klasse zu einem **Rang zwischen 0 und 1**. 1 bedeutet: am stärksten in der günstigen Richtung |
| c | **Gesamtwert** = Mittel der vorhandenen Ränge. TVL gibt es nur für einen Teil der Coins; fehlt er, zählen die übrigen drei |
| d | Das **oberste Fünftel** des Gesamtwerts ist die Kandidatenliste |

**2. Die vier Faktoren und ihre Wirkung** (*Saldo* = Anteil *hat sich binnen 12 Monaten zeitweise verdoppelt* minus Anteil *−70 % oder eingestellt*, gegen die eigene Klasse am selben Stichtag):

| Faktor | günstig ist | allein E2 / E3 | Kombination OHNE ihn, E2 / E3 (mit allen: +11,0 / +13,2 Pp) | Rolle |
|---|---|---|---|---|
| **F8 Alter** | **lange am Markt** | +3,2 / **+17,2** Pp | +9,9 / **+2,3** | **der tragende Faktor im E3.** Er senkt vor allem das Absturz- und Einstellungsrisiko |
| **F1 Absturz** | **sehr tief unter dem Allzeithoch** | +6,0 / **−7,6** Pp | +6,5 / +15,8 | in E2 die Quelle der **Chance** (ohne F1 fällt der Verdopplungsanteil von +5,1 auf +0,2 Pp); in E3 **allein schädlich**, im Verbund neutral bis leicht bremsend |
| **F2 Dauer** | das Hoch liegt **lange zurück** | +3,4 / +5,4 Pp | +10,5 / +13,2 | klein, gleichgerichtet. Er hält die Liste bei *ausgebrannten* Zyklen statt bei frischen Abstürzen |
| **F9 TVL gegen Kurs** | Nutzung wächst **schneller** als der Kurs | +7,6 / +3,6 Pp | +9,9 / +10,5 | klein, nur für etwa 20 % der Coins vorhanden |

⇒ **Fachlich:** Die Liste sucht **alte Überlebende am Boden**, deren Hoch lange zurückliegt und deren Nutzung nicht mitgefallen ist.
- Sie gewinnt vor allem, weil sie **seltener abstürzt oder eingestellt wird**: Absturz −4 bis −8 Pp gegen die Klasse.
- Dazu kommt eine etwas höhere Chance auf eine Verdopplung (+5 bis +8 Pp).
- Das ist die Bodenkauf-Idee des Nutzers, aber über die **Auswahl** gelöst, nicht über den Zeitpunkt.
- ⚠️ Die Faktoren stammen aus einer Auswahl auf E2. Dass F1 in E3 allein schadet, ist ein Warnzeichen für diesen Faktor.

**3. Rangwechsel über die Zeit:**

| Klasse | im Fünftel je Monat | schon im Vormonat drin | nach 12 Monaten noch drin | Verweildauer Median / Mittel | verschiedene Coins 2019–2025 |
|---|---|---|---|---|---|
| H | 3 | 70 % | 40 % | 2 / 3,2 Monate | 19 |
| M | 16 | 75 % | 27 % | 2 / 3,8 Monate | 146 |
| S | 41 | 80 % | 43 % | 3 / 6,0 Monate | 150 |

⇒ Es ist eine **wandernde Liste mit festem Kern**. Drei Viertel bleiben von Monat zu Monat. Viele Coins sind aber nur kurz drin, und nach einem Jahr ist der größere Teil ausgetauscht.

**4. Feste Liste gegen Watchlist:**

| | E2: verdoppelt · −70 %/eingestellt (Klasse) | E3: verdoppelt · −70 %/eingestellt (Klasse) |
|---|---|---|
| **neu** ins Fünftel gekommen | 39,2 % · 40,0 % (36,7 · 41,0) | 24,3 % · 48,3 % (21,2 · 57,2) |
| **schon im Vormonat** drin | **45,8 % · 24,3 %** (39,5 · 30,6) | 27,2 % · 48,4 % (22,1 · 56,7) |

In E2 waren die **Bestätigten** (zwei Monate in Folge im Fünftel) deutlich besser, die Neuzugänge nicht besser als die Klasse. In E3 sind beide ähnlich. ⇒ Ein Hinweis, kein Befund (nicht vorab geplant): Eine **Watchlist mit Bestätigung** wäre eine eigene Messung wert.

| Form | Gemessen? | |
|---|---|---|
| **Feste Monatsliste:** alle im Fünftel kaufen, 12 Monate halten | **ja**, genau das ist §19.6 | jeden Monat eine neue Tranche, viele kleine Positionen |
| **Watchlist mit Bestätigung:** Kauf erst nach ≥ 2 Monaten im Fünftel | nein | Hinweis aus E2, siehe oben |
| **Watchlist mit Zeitpunkt:** Kauf aus der Watchlist erst bei einem Phasen-Fakt (Klima, MACD-Kreuz, Breite) | nein | Zeitpunkt-Regeln haben bisher nie getragen (§15, §17), also nur mit eigener Messung |
| **Kurze Liste:** nur die ersten k je Klasse | nein | Die Listenlänge ist offen |

**5. Bezug zum Bestehenden:**

| Baustein | Verhältnis zur Kandidatenliste |
|---|---|
| **Hebel / REGEL0** (Stunden, Futures, ATR-Schwelle) | **unberührt**. Die Liste darf den Hebel **nie** speisen; ein Asset-Rang beim Hebel ist ausgeschlossen (Regel 3). Die Stränge bleiben getrennt (T-1..T-6) |
| **Spot-Kern** BTC/ETH/SOL 70/20/10 mit R1, BTC-Klima | **unberührt**. Die Liste ist ein **Satellit** für Altcoins neben dem Kern, kein Ersatz. Gegen BTC verliert auch der beste Korb in E3 (−34 % in 12 M) |
| **alte Spot-Kette** (LLM-Rollen, NACHKAUFEN), angehalten seit E-67 | die Liste und die Klima-Ampel sind der **Ersatz** (O27): Fakten und eine gemessene Auswahl statt der LLM-Begründung *im Minus → nachkaufen* |
| **Klima-Ampel / Fakt-Mail** (A4) | beantwortet das **Wann** (Phase, als Fakt: Klima, MACD, Liquidität). Die Liste beantwortet das **Welche** |
| **gemeinsame Grundlage** | dieselben Kursdaten, dieselben Klassen H/M/S (§14), dieselben Kosten, derselbe Messstandard (Nullwelt, Selbsttest, sechs Prüfungen) und dieselben Betriebsregeln am NB |

### 19.8 Reifegrad und Gliederung — Einschätzung VOR einem Bau (06.10.2026)

Nutzer 06.10.: *„Denke, wir müssen das Thema nach Bedarf und fachlicher Einordnung aufteilen, z. B. Watchlist und Assetliste kombinieren oder was auch immer. Bist du der Meinung als Experte, dass das Thema einen Reifegrad besitzt, um fortzusetzen, und konzeptionell sauber ist?“*

**Einschätzung:**

| | Reif? | |
|---|---|---|
| **Die Messung** | **ja** | vorab festgelegt, Selbsttest, Nullwelt, Gegenprobe aus SQL, sechs Prüfungen. Monoton, jedes Jahr positiv, Weglassprobe hält. Zwei eigene Fehler wurden **vor** der Meldung bzw. bei der Erklärung gefunden und behoben (offene Fenster, Richtung von F1) |
| **Das Konzept** | **noch nicht** | In *Kandidatenliste* stecken fünf verschiedene Fragen, die bisher vermischt sind. Drei davon sind nicht gemessen |
| **Kaufsystem mit Geld** | **nein** | Das Ergebnis ist Beschreibung (fünfter Blick); gegen BTC verliert auch der beste Korb in E3. Der einzige saubere Test ist vorwärts |

**Gliederung nach fachlicher Frage:**

| # | Baustein | Frage | Stand | Art |
|---|---|---|---|---|
| **B1** | **Assetliste (Universum)** | Welche Coins kommen überhaupt in Frage? Bitpanda-handelbar, Datenqualität (Token-Umstellungen verfälschen das Allzeithoch), **tote Projekte** ausschließen (z. B. FTT), Klasse H/M/S | Regeln da (§14), Ausschluss und Datenprüfung **fehlen** | Fakten und Regeln |
| **B2** | **Watchlist (Asymmetrie-Rang)** | Welche Coins aus B1 haben das bessere Verhältnis aus Chance und Risiko? Monatlicher Rang mit Begründung je Faktor, Rangverlauf, Bestätigung | **gemessen** (§19.6); Bestätigung und Länge offen | gemessene Ordnung, **Auskunft** |
| **B3** | **Phase** (Klima-Ampel) | Ist gerade eine Lage, in der das rechte Ende häufiger ist? BTC-Klima, MACD, Liquidität, Breite | als Fakten gemessen (§16, §20). Als Signal **nicht** vorab erkennbar (2.599) | Fakt, kein Auslöser |
| **B4** | **Allokation und Einsatz** | Wie viel vom Vermögen in den Satelliten neben dem Kern? Fester kleiner Einsatz je Coin, Tranchen | **nicht gemessen**; die Höhe des Satelliten ist eine **Nutzerentscheidung** (Ziel, Risiko) | Regelwerk |
| **B5** | **Führung und Ausstieg** | Wann wird verkauft? Gemessen ist nur *12 Monate halten*. Beim Bodenkauf half die Führung deutlich (§15.7: +20–40 Pp gegen Halten) | **nicht gemessen** für die Liste | Messung nötig |

**Empfehlung (Reihenfolge):**
1. **B1 + B2 zusammen als Watchlist mit Vorwärtsprotokoll, ohne Geld**, als Abschnitt der Klima-Ampel-Mail (B3).
   - B1 liefert die *Assetliste*, B2 den Rang darin. Das ist die vom Nutzer genannte Kombination *Watchlist und Assetliste*.
   - Vorher muss der Ausschluss toter Projekte und die Datenprüfung stehen.
2. **Parallel messen** (je eigener Plan vorab): B2-Bestätigung (≥ 2 Monate im Fünftel), Listenlänge (die besten k je Klasse), B5-Führung auf der Liste.
3. **B4 erst nach 6 Monaten Vorwärtsprotokoll**, zusammen mit dem Nutzer: Satellitenanteil und Einsatz je Coin.

⇒ **Fortsetzen ja, als Watchlist und Auskunft. Kein Kaufsystem, solange B1, B4 und B5 offen sind und kein Vorwärtsergebnis vorliegt.**

## 21. Erster Wurf Watchlist: Messpläne B1, B2, B5 — VOR der Messung (06.10.2026)

Nutzer 06.10.: *„Ja, ich denke, für den ersten Wurf mit Luft nach oben können wir weiterarbeiten. Nach den Messungen machen wir ein langes Fazit und gemeinsame Abstimmung.“*

**Grundlage für alle drei:**
- Die Liste V0 ist das oberste Fünftel der Kombination aus §19.6: F1 unten, F2 oben, F8 oben, F9 oben. Je Stichtag und Klasse, 12 Monate, Anker wie §19.6.
- Wahl auf **E2**, Bestätigung **einmal auf E3**.
- Die Nullwelt ist immer eine **Zufallsauswahl gleicher Größe aus V0 in derselben Zelle**. Gefragt wird also: *Verbessert die Regel die Liste?*
- 200 Ziehungen. *Trägt* heißt: Wirkung in die erwartete Richtung in E2 **und** E3, Rang ≥ 0,95 in beiden.

### 21.1 B1 Assetliste — Ausschlussregeln

| # | Regel (am Stichtag t, Daten bis t) | Gedanke |
|---|---|---|
| **XA Restwert** | Kurs ≤ 1 % des Allzeithochs | *praktisch null*, z. B. tote Börsen-Tokens |
| **XB Umsatzschwund** | mittlerer Umsatz 90 T < 20 % des Umsatzes 365 T | das Interesse ist weg |
| **XC Mindestumsatz** | 90-T-Umsatz im untersten Zehntel der Klasse am Stichtag | nicht handelbar genug |
| **XD Datenfehler** | in der Kursreihe bis t ein Tagessprung über Faktor 5 (Token-Umstellung, Befund 29.08.) | Allzeithoch und Absturztiefe unzuverlässig |

- **Gemessen:** Saldo (verdoppelt − Absturz/eingestellt) der Liste **nach** dem Ausschluss minus Saldo von V0.
- **Nullwelt:** gleich viele Coins zufällig aus V0 entfernt.
- **Signalbilanz:** wie viele Coins je Klasse und Monat die Regel entfernt (Vorgabe 01.10.: Filter nur mit Qualitätsgewinn).
- **Auskunft:**
  - *Allzeithoch erst ab dem 31. Handelstag* (ohne Listing-Spitzen), Wirkung auf V0;
  - *heute bei Bitpanda handelbar* (nur als Fakt; Rückmessung wäre Vorgriff).

### 21.2 B2 Watchlist — Bestätigung und Länge

| # | Variante | Nullwelt |
|---|---|---|
| **V1** | im Fünftel an t **und** am Vormonat | Zufallsauswahl gleicher Größe aus V0 |
| **V2** | an t, t−1 **und** t−2 | ebenso |
| **K5 / K10** | nur die besten 5 bzw. 10 je Klasse nach Gesamtwert (nur M und S; H hat im Mittel 3) | ebenso |

**Gemessen:** Saldo, Lift R2 und D2, Korb gegen BTC und gegen V0, Zahl der Coins je Monat.

### 21.3 B5 Führung und Ausstieg (Einstieg = Mitglied von V0, Kauf zum Schluss t+1, höchstens 12 Monate, Kosten 1,25 % je Seite)

| # | Ausstieg |
|---|---|
| **X0** | 12 Monate halten (Bezug, so ist §19.6 gemessen) |
| **X1** | gestaffelt: ⅓ bei ×2, ⅓ bei ×3, Rest mit Nachlauf −35 % vom Hoch |
| **X2** | Nachlauf −35 % vom Hoch, Notbremse −50 % vom Einstieg |
| **X7a** | **Rang-Ausstieg:** Verkauf am ersten Monatsersten, an dem der Coin **nicht mehr in der oberen Hälfte** seiner Klasse liegt (Gesamtwert) |
| **X7b** | wie X7a, aber schon, wenn er **aus dem Fünftel** fällt |

- **Gemessen:** Korb-Ertrag nach Kosten je Stichtag, **gepaart** gegen X0 auf denselben Einstiegen.
- **Trägt:** Mittel **und** Median der Differenz je Stichtag > 0 in E2 und E3. Blockbootstrap über die Stichtage (Block 3, 1.000 Ziehungen): Anteil > 0 ≥ 0,95 in beiden.
- **Auskunft:** realisiert ≥ ×2, realisiert ≤ −70 %, Haltedauer, gegen BTC.
- Die Ränge für X7 stammen aus derselben Monatsrechnung, auch für Monate ohne abgeschlossenes Fenster (nur Merkmale, kein Ausgang).

### 21.4 Gegenprüfung des Plans

| | |
|---|---|
| **Vorgriff** | Alle Regeln nutzen Daten bis t. Ausnahme: der Bitpanda-Stand, deshalb nur Auskunft |
| **Mehrfachtesten** | B1 4, B2 4, B5 4 Regeln, jeweils *beide Epochen* gefordert. Ein Fehlalarm in beiden bei Rang ≥ 0,95 liegt je Regel bei etwa 0,25 % |
| **Selbsttest** | Die Anlage aus §19 ist geprüft. Für B5 wird X0 gegen sich selbst gerechnet (Differenz muss 0 sein); eine Zufallsregel *Ausstieg nach zufälliger Monatszahl* darf nicht tragen |
| **Ehrlich** | Sechster Blick auf die Altcoin-Daten: **Beschreibung**. Das Vorwärtsprotokoll bleibt der eigentliche Test |

### 21.5 Nachtrag zum Plan B5, VOR dem ersten Lauf (06.10.2026)

- **Verzerrung im Plan erkannt:** In E3 verliert *12 Monate halten* im Mittel −48 % gegen BTC bzw. −45 bis −65 % absolut (§19.1).
  - Jede Regel, die früher verkauft, schlägt X0 dann schon, weil sie **kürzer** im fallenden Markt ist.
  - Das ist keine Führungsleistung.
- **Zusätzliche Bedingung für *trägt* (strenger, nicht lockerer):** Die Regel muss auch eine **Zufallswelt mit derselben Haltedauer** schlagen.
  - Die Haltedauern der Regel werden innerhalb der Epoche zufällig auf die Einstiege verteilt, 200 Ziehungen.
  - Rang ≥ 0,95 in E2 und E3.
- **Selbsttest B5:** X0 gegen X0 ergibt 0. Eine Zufallsregel *Verkauf nach zufälliger Monatszahl 1–12* darf unter der vollen Bedingung **nicht** tragen.
- Bei X7 zählt ein Monat **ohne** Rangwert (Merkmal fehlt) als *halten*.

### 21.6 Ergebnis erster Wurf Watchlist (06.10.2026, nach §21 mit §21.5)

**Belege:**
- `wl_messung.py` → `.txt`
- Gegenprobe `wl_gegenprobe.py` → `.txt`: 28 von 28 gleich
  - B5-Ausstiege und B1-Flags direkt aus SQL;
  - ⚠️ G3 (Bestätigung) liest dieselbe Monatstabelle und prüft damit nur die Nachschlagelogik.

**Selbsttest B5:** X0 gegen X0 ergibt 0. Der Zufallsausstieg trägt nicht: gleiche Dauer Rang 0,04 / 0,03.

**B1 Ausschlussregeln — keine trägt, keine schadet nennenswert:**

| Regel | entfernt E2 / E3 | Wirkung E2 / E3 (Rang) |
|---|---|---|
| XA Restwert (≤ 1 % des Allzeithochs) | 2 % / 5 % | −0,0 (0,43) / −0,6 Pp (0,08) |
| XB Umsatzschwund | 3 % / 1 % | −0,1 / +0,1 Pp |
| XC Mindestumsatz (unterstes Zehntel) | 11 % / 13 % | −0,8 (0,04) / −0,3 Pp |
| XD Datenfehler (Sprung > ×5) | 0 % / 1 % | −0,0 / +0,6 Pp (1,00) |

**Auskunft:**
- Allzeithoch erst ab dem 31. Tag: Saldo E3 +15,2 statt +13,2 Pp, 89–92 % der Liste gleich.
- **Bitpanda:** 64 der 67 Coins der aktuellen Liste sind gelistet.

⇒ *Tote Projekte* lassen sich mit diesen Fakten **nicht** vom Rest unterscheiden. FTT verhielt sich im Mittel wie die übrigen Listenmitglieder.

**B2 Bestätigung und Länge — keine trägt, kurze Listen deuten in die gute Richtung:**

| Variante | E2 Wirkung (Rang) | E3 Wirkung (Rang) | je Monat | E3 Absturz/eingestellt (V0 48,4 %) |
|---|---|---|---|---|
| V1 bestätigt (Vormonat) | +2,1 Pp (0,99) | +0,6 Pp (0,84) | 47 / 65 | 48,1 % |
| V2 bestätigt (2 Vormonate) | +2,4 Pp (0,93) | +0,6 Pp (0,73) | 41 / 58 | 47,5 % |
| **K10** (beste 10 je Klasse M, S) | **+5,1 Pp (1,00)** | **+4,2 Pp (0,90)** | 23 / 23 | **41,4 %** |
| K5 (beste 5 je Klasse) | +2,0 Pp (0,79) | +6,1 Pp (0,91) | 13 / 13 | 37,1 % |

**B5 Führung und Ausstieg** (Korb je Stichtag nach Kosten; BTC an denselben Tagen):

| Regel | E2 Korb (BTC) · gg. X0 Mittel / Median · Bootstrap · gleiche Dauer | E3 Korb (BTC) · gg. X0 · Bootstrap · gleiche Dauer | Urteil |
|---|---|---|---|
| X0 12 Monate halten | +29,7 % (+36,0 %) | **−42,0 %** (+21,9 %) | Bezug |
| X1 gestaffelt | +23,4 % · −6,3 / +23,3 Pp · 0,73 · 0,78 | **+0,1 %** · +42,1 / +42,3 Pp · 1,00 · 1,00 | E2 nein |
| **X2 Nachlauf −35 % / Notbremse −50 %** | **+31,8 %** (+14,8 %) · +2,1 / +20,7 Pp · **0,81** · **0,99** | **−4,0 %** (+13,6 %) · +38,0 / +41,3 Pp · 1,00 · 1,00 | **knapp nein** (nur Bootstrap E2 0,81) |
| X7a Rang-Ausstieg (obere Hälfte) | +43,7 % · +14,0 / +4,9 Pp · 0,99 · 1,00 | −39,5 % · +2,5 Pp · 1,00 · **0,00** | E3 nein |
| X7b Rang-Ausstieg (Fünftel) | +28,1 % · −1,6 / +17,9 Pp · 0,82 · 0,55 | −25,7 % · +16,3 Pp · 1,00 · 0,80 | nein |
| *Zufall (Selbsttest)* | gleiche Dauer 0,04 | 0,03 | richtig *nein* |

⇒ **Die Führung ist der größte Hebel im ganzen Strang.**
- Mit Nachlauf (X2) wird aus dem E3-Korb **−4 % statt −42 %**: kein Absturz ≤ −70 % mehr, statt 34 %.
- In E2 liegt X2 gleichauf bis besser als Halten (Median +21 Pp, Mittel +2 Pp).
- Der Mittelwert in E2 ist schwach, weil der Nachlauf in der Altseason 2021 die großen Läufe früh beendet.
- **Nach der vorab festen Regel trägt X2 knapp nicht** (Bootstrap E2 0,81 < 0,95).
- Gegen BTC liegt auch der geführte Korb in E3 darunter (−4 % gegen +14 %).

## 22. FAZIT Spot-Altcoins nach allen Messungen des 06.10.2026 — zur gemeinsamen Abstimmung

### 22.1 Was wir heute gelernt haben (alles mit Gegenprobe)

| # | Frage | Antwort | Beleg |
|---|---|---|---|
| 1 | Schlägt eine **Zeitpunkt-Regel** (Boden, Momentum, Zyklus) BTC im Mittel? | **nein**, in keiner Form, seit 2024 schon gar nicht | §15–§17 |
| 2 | Hilft **Makro** (Liquidität, Stablecoins, MACD)? | 2021–23 ja, **seit 2024 nicht**. Stablecoins umgekehrt zur Faustregel, der MACD hatte 07/2025 ein Fehlsignal | §16, §20 |
| 3 | Gibt es Altcoins mit **asymmetrischem** Chance-Risiko-Verhältnis? | **ja**: alte Überlebende am Boden. Saldo E3 +13 Pp gegen die Klasse, monoton, jedes Jahr positiv | §19.6 |
| 4 | Woher kommt der Vorteil? | vor allem **weniger Absturz und Einstellung**, dazu eine etwas höhere Chance auf eine Verdopplung. Das **Alter** trägt am meisten | §19.7 |
| 5 | Lassen sich **tote Projekte** ausfiltern? | mit Kurs- und Umsatzfakten **nicht** | §21.6 B1 |
| 6 | Hilft **Bestätigung** oder eine **kurze** Liste? | Bestätigung nicht; eine kurze Liste deutet in die gute Richtung (K10: E3 +4,2 Pp, Rang 0,90) | §21.6 B2 |
| 7 | Hilft **Führung**? | **stark**: Nachlauf −35 % macht E3 aus −42 % zu −4 %. Nach der strengen Regel knapp nicht bestätigt (E2) | §21.6 B5 |
| 8 | Schlägt das **BTC**? | **nein, nicht seit 2024**: weder gehalten noch geführt. Es beantwortet *welche Altcoins und wie führen*, nicht *Altcoins statt BTC* | §19.6, §21.6 |

### 22.2 Was daraus folgt — das System im ersten Wurf

| Baustein | Vorschlag | Status |
|---|---|---|
| **B1 Assetliste** | Klassen H/M/S wie §14. Als **Betriebsfakten**: bei Bitpanda handelbar, Datenfehler-Ausschluss, Allzeithoch erst ab dem 31. Tag (Hygiene, gemessen neutral) | Fakten |
| **B2 Watchlist** | Kombination aus Alter, Absturz, Dauer und TVL; monatlicher Rang je Klasse mit Begründung je Faktor. **Kurze Form:** alle H + die besten 10 je M und S (rund 23 Coins) | gemessen (§19.6); die Länge ist Hinweis |
| **B3 Phase** | BTC-Klima, MACD-Stand, Netto-Liquidität, Stablecoins, Breite **als Fakt** in derselben Mail | Fakt |
| **B5 Führung** | für jede Watchlist-Position die **Nachlauf-Marke** (−35 % vom Hoch seit Kauf, Notbremse −50 %) als **Hinweis** | Hinweis, knapp nicht bestätigt |
| **B4 Allokation** | **offen, Nutzerentscheidung** nach dem Vorwärtsprotokoll: Anteil des Satelliten neben dem Kern, fester kleiner Einsatz je Coin | offen |
| **Vorwärtsprotokoll** | ab dem nächsten Monatsersten: Liste, Rang und Begründung protokolliert, **ohne Geld**. Abgerechnet nach 6 und 12 Monaten gegen die Klasse und gegen BTC, gehalten **und** geführt (X0, X2). Abrechnungsregel vorab wie §19.2 / §21 | einziger sauberer Test |

### 22.3 Zur Abstimmung

| # | Punkt | Empfehlung |
|---|---|---|
| **W1** | Watchlist als **Auskunft** in der Klima-Ampel-Mail, mit Vorwärtsprotokoll, **ohne Geld** | ja |
| **W2** | Listenform | **kurz** (H alle + M/S je 10): praktisch handhabbar, Messung zeigt in die gute Richtung |
| **W3** | Filter | keine Leistungsfilter (keiner trägt); nur die Betriebsfakten aus B1 |
| **W4** | Führung | **Nachlauf-Marke X2** als Hinweis je Position; das Protokoll führt X0 und X2 nebeneinander |
| **W5** | Allokation (B4) | nach 6 Monaten Protokoll gemeinsam entscheiden |
| **W6** | Bau | Voranalyse Betrieb am NB: Stammdaten Allzeithoch und Erstdatum vom Desktop, laufend fortgeschrieben; TVL am NB; monatlicher Job; Mailabschnitt; Betriebsprüfung B1–B9 |
| **W7** | Weitere Messungen | mit Luft nach oben: X2-Varianten (Nachlauf −25 / −45 %), Listenlänge feiner, ein Freigabekalender für die Verwässerung, falls eine Quelle gefunden wird |

⚠️ **Was nicht folgt:**
- Kein Kaufsignal.
- Kein Hebel aus dieser Liste (Regel 3).
- Keine Änderung am Kern 70/20/10.
- Keine Aussage, dass Altcoins BTC schlagen.

### 22.4 Was das System leistet — am Beispiel aus echten Daten (06.10.2026; E-73)

Nutzer 06.10.: *„Ich kann mir noch immer nicht vorstellen, was das System leistet oder leisten soll.“*

Beleg: `beispiel_watchlist_mail.py` → `.txt`, Stichtag 01.09.2026, Datenstand 20.09.2026. Nur Anschauung, kein Signal.

**In einem Satz:** Einmal im Monat sagt das System, **welche Altcoins** gerade das bessere Verhältnis aus Chance und Risiko haben und **warum**. Für jeden Coin nennt es, **ab wo** man ihn wieder verkaufen würde. Es führt Buch, ob das stimmt. **Kaufen** tut es nicht, und es rät auch nicht dazu.

**Ablauf je Monat:**

| Wer | Was |
|---|---|
| **System, am Monatsersten** | 1. Phase als Fakten (BTC-Klima, Breite, Liquidität, MACD). 2. Rang aller Altcoins je Klasse aus den vier Faktoren. 3. Kurze Liste: alle Highcaps im obersten Fünftel und die besten 10 je Mid- und Smallcap. 4. Je Coin die Begründung (vier Teilränge), seit wann in der Liste, neu oder herausgefallen. 5. Je Coin die Nachlauf-Marke. 6. Das Protokoll: wie sich die Liste seit dem letzten Mal gegen ihre Klasse und gegen BTC entwickelt hat |
| **Nutzer** | liest, entscheidet selbst, ob und was er kauft (B4 ist offen). Bei gehaltenen Coins sieht er die Marke, unter der der Nachlauf verkaufen würde |
| **System, laufend** | schreibt die Marke täglich fort und meldet als Fakt, wenn ein Kurs sie unterschreitet |
| **nach 6 und 12 Monaten** | Abrechnung des Protokolls: Liste gegen Klasse und gegen BTC, gehalten und geführt. Erst dann wird über Geld (B4) entschieden |

**Auszug aus dem Beispiel:**
- **Phase:** BTC-Klima 0,33 (Grenze billig/mittel) · Breite 51 % · Netto-Liquidität 5,78 Bio. USD, 13 Wochen fallend (−1,0 %) · MACD unter Null, Kreuz nahe.
- **Highcaps:** LTC (0,81: Alter 8,7 J, 87 % unter dem Hoch, Hoch vor 64 Monaten, seit 6 Monaten in der Liste) · ADA (0,78) · DOGE (0,72, neu) · FET (0,67, neu).
- **Midcaps:** FIL · CHZ · STRAX · CELO · COTI · ICP · ATOM · ALGO · ALICE · ONG.
- **Smallcaps:** ONT · NEO · SNX · AUDIO · SKL · ZIL · BAND · HOT · WIN · ONE.
- **Herausgefallen:** DASH, ETC, FIDA, GALA, ICX, SLP, THETA, UNI, ZEN.
- **Nachlauf-Marke**, Beispiel LTC: Kauf am 02.09. bei 49,69, heute +15 %, Marke 37,88 (−34 % von heute), Notbremse 24,84.
- **Protokoll nach 18 Tagen** (vor Kosten; nur Anschauung, keine Aussage):

  | | Liste | ganze Klasse | BTC |
  |---|---|---|---|
  | H | +10 % | +21 % | +4 % |
  | M | +15 % | +13 % | +4 % |
  | S | **+63 %** | +19 % | +4 % |

⚠️⚠️ **Was das Beispiel an Lücken zeigt (vor einem Bau zu beheben):**
1. **ONE (+464 % in 18 Tagen)** ist in `symbol_zuordnung.csv` **gesperrt** (Kollision mit dem gleichnamigen Bitpanda-Asset, +23,76 %). **AUDIO** (wie MBL und ONE) ist bei den Markpreisen als *fremdes Instrument* gesperrt (2.705, `markpreis_alle.db`), steht aber nicht in der csv. Der Smallcap-Wert +63 % hängt an ONE. ⇒ B1 braucht als **Pflicht** beide Sperrlisten (gesperrt = nicht in die Liste) und eine Plausibilitätsprüfung extremer Kurssprünge.
2. *NEU* bezog sich auf die **kurze** Liste, nicht auf das Fünftel. Deshalb steht bei ZIL und WIN zugleich *neu* und *seit 6 Monaten*. ⇒ getrennt beschriften: *neu im Fünftel* und *neu unter den besten 10*.
3. Viele Werte zeigen *100 % unter dem Hoch* (gerundet ≥ 99,5 %). Bei Allzeithochs aus den ersten Handelstagen ist das Allzeithoch ab dem 31. Tag sauberer (§21.6 Auskunft).
4. TVL gibt es nur für wenige Coins der kurzen Liste.

**Was es leistet, und was nicht:**

| leistet | leistet nicht |
|---|---|
| Aus über 300 Altcoins monatlich rund 23 mit nachweislich besserem Chance-Risiko-Verhältnis als ihre Klasse, **begründet** | sagt nicht, **ob** man Altcoins kaufen soll statt BTC; seit 2024 hat BTC jede Altcoin-Auswahl geschlagen |
| eine Verkaufsmarke je Coin, die in der Rückmessung die großen Abstürze verhindert hätte | keine Garantie; der Nachlauf ist knapp nicht bestätigt |
| ein ehrliches Vorwärtsprotokoll, an dem nach 6 und 12 Monaten entschieden wird | keinen Kaufzeitpunkt (Phase nur als Fakt) |

## 23. Nutzer-Rückmeldung zum Beispiel: Bestand, Smallcaps, Lesbarkeit, inhaltliche Bewertung (06.10.2026)

Nutzer 06.10.:
1. *„Kennzeichen im Bitpanda-Bestand wird benötigt.“*
2. *„Bin unsicher, ob das System bei Smallcaps überhaupt Sinn macht.“*
3. *„Ranking und eine reine Faktenliste je Asset ohne Bewertungsschema ist viel Lesen mit zu vielen Zahlenwerten.“*
4. *„Prüfe, ob man je Asset auch eine inhaltliche Bewertung zusammenbringen kann. Das Problem bei Krypto ist, die wenigsten Assets haben einen echten Nutzen, z. B. ETH, und somit auch höheres Potential bzw. ein geringeres Risiko, dass das Asset stirbt. Kann man diesen Aspekt sinnvoll integrieren, ohne dass man auf wertlose News angewiesen ist?“*

### 23.1 Bestand

- Die Tabelle `holdings` gibt es. Am Desktop ist sie eine **alte Kopie** (19.07.2026, 28 Symbole); der aktuelle Stand liegt am NB.
- ⇒ Im Bau liest der Mailabschnitt den Bestand am NB, **nur lesend** (`mode=ro`).
- Er zeigt:
  - je Listen-Coin das Kennzeichen *im Bestand*;
  - einen eigenen Block *deine gehaltenen Altcoins*: Einstufung und Rang in der Klasse, auch wenn sie nicht in der Liste stehen (z. B. LINK, XLM, QNT, KAS), samt Nachlauf-Marke.

### 23.2 Smallcaps — gemessen schon beantwortet (§19.6, `as_pruefungen_komb.txt`)

| Klasse | Saldo E3 gegen die Klasse | Lift verdoppelt / Absturz | Korb E3 (Klasse) |
|---|---|---|---|
| H | **+27,9 Pp** | 1,53 / **0,74** | −0 % (−28 %) |
| M | **+27,5 Pp** | 1,36 / **0,85** | −44 % (−58 %) |
| **S** | +7,9 Pp | 1,15 / **0,98** | **−57 % (−56 %)** |

⇒ Bei **Smallcaps** senkt die Auswahl das Absturzrisiko **nicht** (0,98), und der Korb ist nicht besser als die Klasse. Dazu sitzen dort die Datenfehler (ONE, AUDIO). **Vorschlag: Smallcaps raus**, die Watchlist nur für H und M.

### 23.3 Lesbarkeit — Bewertungsschema statt Zahlenliste

Je Coin **eine Zeile**: Stufe · Begründung in Worten · Status. Die Zahlen kommen in einen Anhang.

```
★★★ FIL      Midcap · alt, sehr tief gefallen, Hoch lange her            · Marke ok (−35 %)
★★  LTC      Highcap · sehr alt, Hoch lange her · Nutzung gering         · im Bestand · Marke ok
★★  ATOM     Midcap · sehr alt · Nutzung 4,5 Mio. USD Gebühren/Jahr      · NEU · Marke ok
```

- **Stufe:**
  - ★★★ Wert im obersten Zehntel der Klasse;
  - ★★ übriges oberstes Fünftel;
  - ★ Bestand außerhalb der Liste (nur bei gehaltenen Coins).
- **Begründung:** die zwei bis drei Faktoren mit dem höchsten Teilrang, in Worten.
- **Status:** im Bestand · neu · Marke ok / nahe (< 10 %) / unterschritten.

### 23.4 Inhaltliche Bewertung ohne News — Vorprüfung (`nutzen_vorpruefung.py` → `.txt`, Daten nach `data/_spot/gebuehren.db`)

**Gedanke:** Echten Nutzen kann man messen, ohne Nachrichten zu lesen. **Gebühren** sind das, was Nutzer für die Nutzung **bezahlen**.

| Quelle (frei) | was sie sagt | Historie |
|---|---|---|
| **DefiLlama Gebühren** | tatsächliche Nachfrage nach der Blockchain oder dem Protokoll (BNB 788, LDO 616, POL 365, ARB 322 Mio. USD im Jahr; LTC 0,5, DOGE 0,1) | ETH ab 2015; die meisten Coins erst ab 2023/24 |
| DefiLlama Einnahmen für Tokenhalter | ob der **Token** etwas davon hat | wie oben (noch nicht geladen) |
| TVL, aktive Adressen | Nutzung (schon gemessen: F9, F10) | Teilmengen |
| Kategorie (CoinGecko: Meme, Gaming, L1, DeFi …) | ob es überhaupt einen Nutzen **gibt** | nur der heutige Stand |

**Abdeckung:**
- Zum 01.09.2026 haben **H 18 von 20, M 55 von 80**, S 102 von 232 eine Gebührenreihe.
- Je Stichtag mit 180 T Vorlauf:
  - 2022: H 2/12 · M 6/88;
  - 2024: H 6/12 · M 16/88;
  - 2026: H 12/18 · M 33/82.
- ⚠️ **Mehrdeutig** (ein Kürzel, mehrere Protokolle), also noch nicht zugeordnet: unter anderem **AAVE, UNI, LINK, COMP, CRV, SNX, JUP**. Lösbar über die CoinGecko-ID, die für 407 Symbole schon vorliegt (`umlaufmenge_cg.abruf_symbol`).

**Folge für die Messung:**
- Mit Wahl auf E2 und Bestätigung auf E3 ist ein Gebührenfaktor **nicht** prüfbar; die Historie beginnt dafür zu spät.
- Möglich sind:
  - (a) Nutzung als **Fakt** in der Begründungszeile, ohne Gewicht;
  - (b) eine **Beschreibung** auf E3, ob Coins mit hohen und wachsenden Gebühren seltener abstürzen;
  - (c) der Vorwärtstest.
- Die Kategorie *Meme ohne Nutzen* kann als Fakt mitlaufen. Ob sie das Absturzrisiko trennt, ist mit dem heutigen Stand auf E2/E3 als Auskunft messbar; dabei ist der Vorgriff zu prüfen.

### 23.5 Nutzer-Entscheide und was *Nutzen* genau heißt (06.10.2026)

Nutzer 06.10.:
1. *„Der Bestand und Neuzugänge (alle) – die Rangliste dann ohne Small- und Ultrasmallcaps“*
2. *„Ja, Schema ist nicht schlecht, bei den Zahlen im Anhang ja Kriterium mit Skala, was warum gut oder schlecht“*
3. *„Kategorien passt auch – aber der Nutzen, den du mir schilderst, ist noch unklar: Was meinst du hier genau je Asset, die Information von Total Value Locked oder etwas anderes?“*

**Festgehalten (vorläufig, E-73):**
- **Rangliste nur H und M.**
- Der Block **Bestand** zeigt **alle** gehaltenen Coins und alle **Neuzugänge**, auch Smallcaps. ⚠️ Auslegung zu bestätigen: *Neuzugänge* = neu in den Bestand gekommene Coins.
- **Schema** mit Sternen und Worten.
- Im **Anhang** je Kriterium eine **Skala**: welcher Bereich günstig oder ungünstig ist und **warum** (aus der gemessenen Dosis-Wirkung).
- **Kategorie** als Fakt.

**Was *Nutzen* je Asset heißen kann — drei Größen, nicht dasselbe** (Beleg: Abfrage 06.10., DefiLlama; Marktwert = Umlaufmenge × Kurs 20.09.):

| Größe | was sie misst | Vergleich | Falle |
|---|---|---|---|
| **TVL** (Total Value Locked) | wie viel Geld in einem Protokoll oder auf einer Blockchain **geparkt** ist | Kundeneinlagen einer Bank | sagt nicht, ob jemand **bezahlt**; durch Belohnungsprogramme aufblasbar, oft doppelt gezählt. Beispiel: Bei BNB stehen 174 Mrd. USD; das sind die Bestände der Börse Binance, keine Nutzung der Blockchain |
| **Gebühren** | was Nutzer **tatsächlich bezahlen**, um die Blockchain oder App zu nutzen | **Umsatz** eines Unternehmens | enthält zum Teil durchgereichte Erträge. Beispiel: LDO 616 Mio. USD sind überwiegend Staking-Erträge, die an die Einleger gehen |
| **Halter-Einnahmen** | der Teil der Gebühren, der **beim Token ankommt** (Rückkauf, Verbrennen, Ausschüttung an Staker) | **Gewinn bzw. Dividende** | die meisten Tokens erhalten nichts davon. Dann ist der Token ein Stimmrecht, kein Anteil |

| Coin | Gebühren 365 T | Trend (180 T gegen 180 T davor) | Halter-Einnahmen 365 T | Marktwert | Marktwert / Gebühren |
|---|---|---|---|---|---|
| ETH | 4.631 Mio. USD | −28 % | 325 Mio. | 315 Mrd. | 68× |
| BNB | 788 Mio. | −17 % | 71 Mio. | 100 Mrd. | 127× |
| AVAX | 125 Mio. | −27 % | 23 Mio. | 4,2 Mrd. | 34× |
| TRX | 83 Mio. | +36 % | 0,7 Mio. | 32 Mrd. | 390× |
| ADA | 8,3 Mio. | −29 % | 0,7 Mio. | 8,3 Mrd. | 996× |
| ATOM | 4,5 Mio. | −71 % | ~0 | 0,9 Mrd. | 204× |
| LTC | 0,5 Mio. | −21 % | ~0 | 4,4 Mrd. | 8.603× |
| DOGE | 0,1 Mio. | −40 % | ~0 | 13,3 Mrd. | 92.570× |

**Vorgeschlagenes Nutzen-Kriterium** (Fakt in der Zeile, Zahlen im Anhang, ohne Gewicht bis zur Messung §23.4 b):
- **Nutzung vorhanden:** Gebühren der letzten 365 T über einer Mindesthöhe.
- **Trend:** Gebühren steigend oder fallend.
- **Wert beim Token:** Halter-Einnahmen ja/nein und Marktwert je Dollar Halter-Einnahmen. Das entspricht einem Kurs-Gewinn-Verhältnis.
- **Kategorie:** Meme, Gaming, Blockchain, DeFi …

Beispielzeile:
```
★★ ADA  Highcap · sehr alt, Hoch lange her · Nutzung gering (8 Mio. $/Jahr, fallend), Token erhält wenig
```

### 23.6 Der Prüfstein Quant — wo das System heute zu kurz greift (06.10.2026)

Nutzer 06.10.: *„Neu in den Bestand gekaufte Coins, aber ja, diese könnten natürlich auch Neuemissionen sein. Zum Schema: ja gut, aber etwas zu kurz, z. B. was ist ‚Token erhält wenig'? … Der Punkt ist eher: Wenn die Adaption der Wallstreet und Tokenisierung Fahrt aufnimmt, werden nur bestimmte Assets dauerhaft Bestand haben. Siehe Quant – der Coin galt als tot, hat aber begrenzte Tokenanzahl, alles ausgegeben. Ich fürchte, hier sind wir nicht weit genug bzw. ist der Weg noch nicht klar.“*

**Festgehalten:**
- *Neuzugänge* sind neu gekaufte Coins. Sind sie zu jung für einen Rang, erscheinen sie mit Fakten und dem Vermerk *zu jung für eine Einstufung*.
- Das Schema bekommt **ganze Sätze** statt Kürzeln (Beispiel unten).

**QNT, nachgesehen** (Beleg: Abfrage 06.10., messdaten, CoinGecko):

| | |
|---|---|
| Kurs | Allzeithoch 394,9 (09/2021), heute 64,2 (**−84 %**). Die Klasse liegt im Median bei −97 % bis −99 % |
| Angebot | **14,54 von 14,61 Mio. ausgegeben (99,5 %), Höchstmenge fest** ⇒ praktisch keine künftige Verwässerung |
| Kategorien | Infrastructure, **Real World Assets (RWA)**, Coinbase 50 Index |
| im System | Klasse **S** (Binance-Umsatzrang über 100) ⇒ nach dem Entscheid *ohne Smallcaps* **gar nicht in der Rangliste**. In der Klasse nur Perzentil 0,43, weil QNT **weniger tief** gefallen ist als die anderen |

⇒ Das System hätte QNT **nicht** hervorgehoben. Der Grund liegt in **drei Lücken**:
1. **Klasse nach Binance-Umsatz statt nach Marktwert.** Für einen Spot-Anleger bei Bitpanda zählt die Größe des Projekts, nicht der Umsatz an einer Börse. QNT ist nach Marktwert deutlich größer als nach Binance-Umsatz.
2. **Alter ab dem Binance-Listing** (QNT 07/2021), nicht ab dem Projektstart (2018). Das echte Alter fehlt als Stammdatum.
3. **Angebot und Tokenisierung fehlen ganz:** feste, voll ausgegebene Menge, RWA- und Institutionsbezug. Genau das ist die These des Nutzers zum Fortbestand.

**Einordnung:**
- *Welche Assets haben dauerhaft Bestand, wenn Wall Street und Tokenisierung Fahrt aufnehmen?* Das ist eine These über einen **Strukturwandel, der erst kommt**. Mit den Kursen der Vergangenheit lässt sie sich nicht beweisen (Regime nicht vorab erkennbar, 2.599).
- Das ist aber kein Grund, sie wegzulassen. Nach der Vorgabe vom 01.10. werden übergeordnete Kräfte **gewichtet**, und **der Nutzer** gewichtet sie.
- ⇒ Es braucht eine **zweite Ebene** neben der gemessenen.

**Vorschlag: zwei Ebenen**

| Ebene | Frage | Inhalt | Art |
|---|---|---|---|
| **1 · Fortbestand (Strukturprofil)** | Hat das Asset das Zeug, dauerhaft zu bestehen? | **Angebot:** Höchstmenge fest, % ausgegeben, künftige Verwässerung · **Nutzung:** Gebühren, Halter-Einnahmen, Trend · **Institution/Tokenisierung:** RWA-Kategorie, RWA-Volumen auf der eigenen Blockchain, ETF/ETP vorhanden, Index-Aufnahme · **echtes Alter** (Projektstart) · **Größe nach Marktwert** · Kategorie | **Fakten-Profil, vom Nutzer gewichtet.** Teilweise messbar als Auskunft (z. B. ob eine feste, voll ausgegebene Menge seltener abstürzt) |
| **2 · Gelegenheit (Watchlist)** | Steht dieses Asset **gerade** günstig? | der gemessene Asymmetrie-Rang (§19.6) und die Nachlauf-Marke | gemessen |

Zusammen: zuerst Ebene 1, dann Ebene 2. *Ein Asset mit gutem Strukturprofil, das gerade asymmetrisch steht.*

**Beispiel einer Zeile mit ganzen Sätzen** (QNT, mit den Fakten von oben):

> **QNT** (nach Marktwert Midcap) · *Fortbestand:* Die Gesamtmenge ist fest und zu 99,5 % ausgegeben; es kommen kaum neue Tokens auf den Markt. Kategorie Tokenisierung realer Werte (RWA). Gebühren sind bei DefiLlama nicht erfasst; der Nutzen liegt außerhalb öffentlicher Blockchains und ist damit nicht messbar. · *Gelegenheit:* 84 % unter dem Hoch von 2021. Es ist weniger tief gefallen als vergleichbare Coins, was im gemessenen Rang eher gegen eine Aufnahme spricht. · *Marke:* …

⇒ **Der Weg ist noch nicht klar. Der Nutzer hat recht:**
- Ebene 2 ist gemessen; Ebene 1 fehlt.
- Nächster Schritt: eine **Voranalyse Strukturprofil**. Welche Fakten gibt es frei und mit welcher Historie (CoinGecko: Angebot, Kategorien, Projektstart; DefiLlama: Gebühren, RWA; ETF/ETP-Liste)? Welche lassen sich als Auskunft messen? Und die Klasseneinteilung nach Marktwert statt nach Binance-Umsatz neu rechnen.

### 23.7 Fallbeispiel QNT — Kauf am Boden, massiver Anstieg (06.10.2026; E-74)

Beleg: Abfrage 06.10. auf `messdaten.db` und `beispiel_watchlist_mail.monat()`.

| | |
|---|---|
| Hoch | 394,9 $ am 10.09.2021 |
| **Boden** | **44,4 $ am 16.06.2022** (−89 %) |
| **Anstieg** | **209,9 $ am 17.10.2022 = ×4,73 in vier Monaten**; BTC im selben Zeitraum ×0,96 |
| danach | 2023 um 100–150 $, heute 64 $ |

**Was die gemessene Watchlist (Ebene 2) am Boden gezeigt hätte:**

| Stichtag | Klasse | Perzentil in der Klasse | Teilränge Alter / Absturz / Dauer | 12-M-Hoch danach |
|---|---|---|---|---|
| 01.06.2022 | S | **0,22** | 0,30 / 0,20 / 0,33 | ×3,13 |
| 01.07.2022 | S | **0,21** | 0,32 / 0,21 / 0,36 | **×4,00** |

⇒ QNT stand am Boden im **untersten** Fünftel und wäre **aussortiert** worden. Zwei Gründe:
- auf Binance erst seit 07/2021, also *jung*;
- **weniger tief** gefallen als die anderen Coins.

Die gemessenen Faktoren beschreiben den **Durchschnitt** (alte Überlebende am Boden stürzen seltener ab). QNT ist ein **Qualitätsfall**, den sie nicht sehen.

**Was das Strukturprofil (Ebene 1) für QNT zeigen müsste:**
- feste Gesamtmenge, praktisch voll ausgegeben;
- Kategorie Tokenisierung (RWA) und Infrastruktur;
- Projektstart 2018 statt Binance 2021;
- Marktwert-Klasse statt Umsatz-Klasse;
- **Widerstandskraft:** fiel weniger als die Klasse.

⚠️ **Ehrlich:**
- Ein Einzelfall begründet keine Regel (*Kleine Läufe täuschen*); QNT ist ein **Prüfstein**, kein Beweis.
- Im Mittel waren *weniger tief gefallene* Coins **schlechter** (F1 oben: E2 −7,8, E3 −2,2 Pp).
- Ob das Strukturprofil den Unterschied macht, muss eine Messung zeigen. Dabei darf QNT nicht die Messung bestimmen.

**Nachlauf am Beispiel:**
- Kauf Juni/Juli 2022 bei rund 52–67 $; Marke −35 % vom Hoch 209,9 ⇒ Verkauf bei rund 136 $ im November 2022, also **×2 bis ×2,6**.
- 12 Monate halten hätte ×1,7 bis ×2,1 gebracht.

## 24. Voranalyse Strukturprofil (Ebene 1) — Datenlage (06.10.2026; E-74)

Beleg: `sp_vorpruefung.py` → `.txt`, Daten nach `data/_spot/strukturprofil.db`. Ergebnis folgt in §24.1.

### 24.1 Ergebnis Datenlage Strukturprofil (06.10.2026)

**Abdeckung (Universum zum 01.09.2026: 332 Altcoins):**

| Fakt | Quelle | Abdeckung | Historie |
|---|---|---|---|
| Marktwert | CoinGecko | 312 | frei nur 365 T. Länger: CoinMetrics (93 Altcoins), sonst eigene Rechnung Umlauf × Kurs |
| Höchstmenge, Anteil ausgegeben, FDV / Marktwert | CoinGecko | 223 mit fester Höchstmenge | nur **heute**; Umlaufmenge ab 09/2025 (`umlaufmenge_cg`), CoinMetrics 66 Coins ab 2013 |
| Kategorien (Meme 29, RWA 18, L1 68, DeFi 86 …) | CoinGecko | 332 | nur heute |
| Projektstart | CoinGecko | **nur 40** | — ⇒ das *echte Alter* bleibt eine Lücke |
| Gebühren, Halter-Einnahmen | DefiLlama | 121 (§23.4) | meist erst ab 2023/24 |
| RWA-Volumen je Blockchain | DefiLlama | Ethereum 2,52 · Solana 0,60 · Arbitrum 0,37 · Avalanche 0,18 · Algorand 0,13 Mrd. USD … | heute (Verlauf je Protokoll abrufbar) |

**Klasse nach Binance-Umsatz gegen Klasse nach Marktwert:**

| Umsatz \ Marktwert | H | M | S | ohne |
|---|---|---|---|---|
| **H** | 19 | 1 | 0 | 0 |
| **M** | 10 | 26 | **42** | 2 |
| **S** | 1 | **43** | 170 | 18 |

⇒ **Fast die Hälfte der Midcaps und Smallcaps steht nach Marktwert in einer anderen Klasse.**
- **QNT: Umsatz-Klasse S, nach Marktwert Rang 16 ⇒ Highcap** (3,81 Mrd. USD; feste Menge, 100 % ausgegeben, FDV/Marktwert 1,00).
- Ebenso HBAR (M → H), ONDO (M → H).
- ⇒ **Für Spot bei Bitpanda ist der Marktwert die richtige Klassengrundlage.** Der Binance-Umsatz stammt aus dem Hebel-Strang.

**Angebot je Marktwert-Klasse** (heute): feste Höchstmenge H 77 % · M 66 % · S 73 %. Median ausgegeben 82–89 %. *Viel kommt noch* (FDV/Marktwert > 1,5): H 20 % · M 24 % · S 29 %.

**Folgen:**
1. **Betrieb:** Klasse nach Marktwert ist am NB machbar (CoinGecko `markets`, eine Abfrage je 250 Coins).
2. **Messung:** Die gemessene Watchlist (§19.6) beruht auf **Umsatz-Klassen**. Für Marktwert-Klassen in der Vergangenheit fehlt eine freie Historie. Möglich ist eine **Näherung** aus heutiger Umlaufmenge × damaligem Kurs (Vorbehalt: Coins mit späteren großen Freigaben wirken früher zu groß) oder CoinMetrics für 93 Altcoins.
3. **Strukturprofil, erste Gruppierung** (wird verfeinert):
   - A **Angebot**: fest, % ausgegeben, FDV/Marktwert;
   - B **Nutzung**: Gebühren, Halter-Einnahmen, Trend;
   - C **Institution und Tokenisierung**: RWA-Kategorie, RWA-Volumen der eigenen Blockchain, ETF/ETP, Indexaufnahme (z. B. Coinbase 50);
   - D **Bestand**: Alter, Widerstandskraft gegen die Klasse;
   - E **Kategorie**: Meme, Gaming, L1, DeFi, Infrastruktur.
4. **Messbar als Auskunft** (mit Vorgriffsvorbehalt, weil die Fakten von heute stammen): Stürzen Coins mit fester, voll ausgegebener Menge, mit Nutzung, mit RWA-Kategorie bzw. ohne Meme-Kategorie seltener ab, und verdoppeln sie sich häufiger?

## 25. Messplan Marktwert-Klassen, Strukturprofil und Prüfstein QNT — VOR der Messung (06.10.2026)

Nutzer 06.10.: *„Ja, Messplan vorbereiten, prüfen und gegenprüfen.“*

### 25.1 Vorprüfung: Taugt die Näherung *Marktwert(t) = Umlauf heute × Kurs(t)*? (`mw_naeherung_pruefung.py` → `.txt`)

Verglichen mit dem echten Marktwert von CoinMetrics an 16–40 Coins je Stichtag:

| Stichtag | n | Rangkorrelation | Abweichung Median | andere Klasse |
|---|---|---|---|---|
| 01.01.2020 | 16 | 0,96 | 26 % | 25 % |
| 01.01.2021 | 30 | 0,97 | 22 % | 20 % |
| 01.06.2022 | 36 | 0,95 | 17 % | 11 % |
| 01.01.2024 | 36 | 0,84 | 15 % | 17 % |
| 01.01.2026 | 35 | 0,90 | 6 % | 11 % |

- Ausreißer: KNC ×18 (Token-Umstellung), XVG ×0,01, XLM ×0,33, GNO ×0,26. Das sind Unterschiede in der **Definition** der Umlaufmenge zwischen CoinMetrics und CoinGecko, nicht nur Näherungsfehler.
- ⇒ **Brauchbar als Näherung.** Die Rangfolge stimmt weitgehend; rund 10–25 % der Coins stehen an einem Stichtag in einer anderen Klasse.
- ⚠️ Geprüft nur an älteren, großen Coins; bei jungen Coins mit späteren Freigaben ist die Näherung schlechter (sie wirken früher zu groß).

### 25.2 Teil 1 — Watchlist auf Marktwert-Klassen

| | |
|---|---|
| **Marktwert** | Umlauf heute (CoinGecko) × Schluss t. Wo CoinMetrics eine Umlaufmenge zu t hat (66 Coins), gilt die echte |
| ⚠️ **Überlebensverzerrung** | **Eingestellte** Coins haben heute bei CoinGecko keinen Umlauf. Ohne Gegenmaßnahme fielen sie heraus, und genau sie sind das linke Ende. ⇒ Coins **ohne** Umlauf behalten ihre **Umsatz-Klasse** als Ersatz (Ersatzklasse). Ihr Anteil wird je Epoche ausgewiesen |
| **Klassen** | Rang nach Marktwert unter den Altcoins des Universums (ohne BTC, ETH, SOL und Stablecoins wie §14): H Rang 1–30 an t, t−1 und t−2 und ≥ 730 T Kurs · M Rang ≤ 100 (oder ≤ 30 ohne H) · S übrige |
| **Kombination** | **unverändert** aus §19.6 (F1 unten, F2 oben, F8 oben, F9 oben). Keine neue Auswahl, damit es eine Prüfung bleibt und keine neue Suche |
| **Trägt** | wie §19.2/§19.4: Saldo > 0 und Rang ≥ 0,975 in E2 **und** E3, bewegungsgleiche Spiegelprobe besteht, ≥ 10 Coins mit R2. Selbsttest (a)/(b) läuft auf den neuen Zellen erneut vorweg |
| **Ausgewiesen** | je Klasse, Dosis, Weglassprobe, Zeitstabilität, Korb gegen BTC und gegen die Klasse; Wechsel der Klassenbesetzung gegenüber den Umsatz-Klassen |

### 25.3 Teil 2 — Strukturprofil A–E als Auskunft

| Gruppe | Fakt (Stand **heute**) | Vergleich in der Zelle |
|---|---|---|
| A Angebot | Höchstmenge fest · ausgegeben ≥ 90 % · FDV/Marktwert ≤ 1,2 | mit gegen ohne |
| B Nutzung | Gebühren ≥ 1 Mio. $ in den 365 T vor t (DefiLlama, Historie) · Halter-Einnahmen > 0 | mit gegen ohne, nur Stichtage mit Daten (meist E3) |
| C Institution | Kategorie RWA · Coinbase-50-Index | mit gegen ohne |
| D Bestand | Widerstandskraft: Rückgang kleiner als der Median der Klasse | Fünftel (= F1 oben, §19.6) |
| E Kategorie | Meme · L1 · DeFi · Infrastruktur · Gaming · KI | je Kategorie gegen den Rest |

- **Statistik:** Anteil verdoppelt (R2), Anteil Absturz/eingestellt (L), Saldo und Lift gegen die Zelle.
- **Nullwelt:** das Merkmal innerhalb der Zelle vertauscht, 200 Ziehungen.
- **Vergleich nur unter Coins MIT Fakt.** Fehlt der Fakt (häufig bei eingestellten Coins), zählt der Coin nicht als *ohne*, sonst misst man Überleben statt Fakt. Der Anteil fehlender Fakten wird je Epoche ausgewiesen.
- ⚠️ **Kein Urteil *trägt*.** Die Fakten stammen von heute (Vorgriff: Kategorien und Angebot kennt man nur für Coins, die es noch gibt). Hervorgehoben wird *deutlich*, wenn Rang ≥ 0,975 in E2 und E3 und die Spiegelprobe besteht.

### 25.4 Teil 3 — Prüfstein QNT (Anschauung, keine Regel)

- Für 04/2022 bis 12/2022: Klasse nach Marktwert, Rang in der Watchlist (Marktwert-Klassen), die Profil-Fakten A–E.
- Frage: Hätte die Verbindung *gutes Profil + Rang* QNT am Boden gezeigt? QNT bestimmt **keine** Schwelle und keine Auswahl.

### 25.5 Gegenprüfung des Plans

| | |
|---|---|
| **Vorgriff** | Teil 1: der Umlauf von heute (Näherung, §25.1 geprüft). Teil 2: alle Fakten von heute ⇒ nur Auskunft. Gebühren mit echter Historie bis t−1 |
| **Überleben** | Ersatzklasse für Coins ohne Umlauf (Teil 1); Vergleich nur mit Fakt (Teil 2); Anteile ausgewiesen |
| **Grundgesamtheit** | Das Universum bleibt wie §14, nur die **Einteilung** ändert sich. Die Wirkung wird gemessen (Kreuztabelle je Epoche), nicht angenommen |
| **Mehrfachtesten** | Teil 1 ist **ein** Test (unveränderte Kombination). Teil 2 ist Auskunft (rund 14 Fakten), *deutlich* verlangt beide Epochen |
| **Reproduktion (R-R11)** | Vor Teil 1 wird §19.6 mit den **Umsatz-Klassen** bitgleich reproduziert (Saldo E2 +11,0, E3 +13,2 Pp). Erst dann wird die Einteilung getauscht |
| **Gegenprobe** | Marktwert und Klasse für 10 Coins von Hand; Saldo eines Fakts mit pandas; QNT-Werte direkt aus SQL |
| **Ehrlich** | Siebter Blick auf die Altcoin-Daten: Beschreibung. Teil 2 ist mit dem Vorgriff belastet. Der eigentliche Test bleibt vorwärts |

### 25.6 Ergebnis Messung §25 (06.10.2026)

**Belege:**
- `mk_messung.py` → `.txt`
- Gegenprobe `mk_gegenprobe.py` → `.txt`: 11 von 11 gleich (Marktwert, Rang und Klasse für 10 Fälle direkt aus SQL; Saldo eines Fakts mit pandas)

**Teil 0 (R-R11):** §19.6 reproduziert: E2 +0,1098, E3 +0,1319.

**Teil 1 — Watchlist auf Marktwert-Klassen: TRÄGT.**

| | E2 2021–23 | E3 ab 2024 |
|---|---|---|
| Saldo gegen die Klasse · Rang | **+10,4 Pp · 1,000** | **+14,4 Pp · 1,000** |
| Lift verdoppelt / Absturz | 1,12 / 0,86 | 1,24 / 0,93 |
| Spiegelprobe bewegungsgleich | besteht | besteht |
| Korb gg. BTC (Klasse) | −7 % (−12 %) | −26 % (−45 %) |

- **Selbsttest auf den neuen Zellen bestanden.**
- **Dosis** monoton: E3 −16,4 · −6,1 · +2,8 · +4,6 · +14,4 Pp.
- **Weglassprobe** hält: E2 +9,9, E3 +10,2 Pp.
- **Jedes Jahr positiv**, 2019–2025.

| Klasse (Marktwert) | E3 Saldo | Lift verdoppelt / Absturz | Korb E3 (Klasse) |
|---|---|---|---|
| H | **+21,0 Pp** | 1,29 / **0,83** | −4 % (−24 %) |
| M | **+26,5 Pp** | 1,47 / **0,88** | −17 % (−50 %) |
| S | +9,4 Pp | 1,16 / 0,96 | −55 % (−59 %) |

⚠️ **Vorbehalte:**
- **Ersatzklasse 30–39 %:** So viele Coins haben heute bei CoinGecko keinen Umlauf; meist sind sie eingestellt oder klein. Sie stehen mit ihrer Umsatz-Klasse in der Messung. Die Marktwert-Einteilung gilt also voll nur für etwa zwei Drittel.
- **Smallcaps** bleiben auch nach Marktwert schwach (Absturz 0,96).
- **QNT im Juni 2022:** CoinMetrics nennt 24,4 Mio. Umlauf, CoinGecko heute 14,6 Mio. Die Quellen definieren den Umlauf verschieden.

**Teil 2 — Strukturprofil (Auskunft; die Fakten stammen von heute, außer Gebühren und Halter-Einnahmen):**

| Fakt | E2 Saldo (Rang) | E3 Saldo (Rang) | Urteil |
|---|---|---|---|
| A1 Höchstmenge fest | +0,6 (0,82) | +0,8 (0,92) | neutral |
| A2 ausgegeben ≥ 90 % | −0,3 (0,32) | +1,5 (0,94) | neutral |
| A3 FDV/Marktwert ≤ 1,2 | +0,2 (0,74) | +4,1 (1,00) | nur E3 |
| B1 Gebühren ≥ 1 Mio. $/J | −11,9 (0,00; nur 4 % bekannt) | −3,2 (0,01) | **deutlich ungünstig** (wenige Fälle) |
| B2 Halter-Einnahmen > 0 | — | +3,6 (0,95; 7 % bekannt) | zu wenig Daten |
| **C1 Kategorie RWA** | **+8,8 (1,00)** | **+14,2 (1,00)** | **deutlich günstig** (11 bzw. 13 Coins) |
| **C2 Coinbase 50 Index** | **+15,3 (1,00)** | **+13,3 (1,00)** | **deutlich günstig** — ⚠️ starker Vorgriff, siehe unten |
| D1 Widerstand (fiel weniger) | −3,0 (0,00) | −2,3 (0,01) | **deutlich ungünstig** (wie F1 oben) |
| E1 Meme | +2,4 (0,67) | **−15,1 (0,01)** | ungünstig in E3 |
| E2 Layer 1 | +10,6 (1,00) | +0,8 (0,69) | nur E2 |
| E3 DeFi | −9,5 (0,00) | +11,3 (1,00) | **dreht** |
| E4 Infrastruktur | +8,6 (1,00) | −4,5 (0,03) | **dreht** |
| E5 Gaming | +4,5 (0,94) | **−23,8 (0,00)** | ungünstig in E3 |
| E6 KI | +10,8 (1,00) | **−18,2 (0,00)** | **dreht** |

**Einordnung Teil 2:**
1. **Der Vorgriff ist bei C2 am stärksten.** In den Coinbase-50-Index kommt, wer **heute** groß und erfolgreich ist. Damit misst das Merkmal zu einem guten Teil das spätere Ergebnis. ⇒ **Kein Beleg.**
2. **RWA** ist günstig in beiden Epochen. Die Fallzahl ist klein (11–13 Coins), und die Kategorie ist heute vergeben: Wer heute als RWA gilt, hat das Thema überlebt. ⇒ **Hinweis, kein Beleg.**
3. **Angebot (fest, voll ausgegeben)** war in der Vergangenheit **neutral**. Die These *begrenzte Menge schützt* ist mit den Kursen bis heute nicht bestätigt, aber auch nicht widerlegt; der Strukturwandel kommt laut These erst.
4. **Gebühren** wirkten eher **ungünstig**, bei wenigen Fällen. Eine mögliche Ursache sind Freigabe-lastige L2- und DeFi-Tokens (ARB, OP …); das ist **nicht** gemessen.
5. **Kategorien drehen zwischen den Epochen** (DeFi, KI, Infrastruktur). Das sind Moden, keine Qualität. Nur Meme und Gaming waren in E3 klar ungünstig.

**Teil 3 — QNT (Anschauung):**
- Nach Marktwert in 2022 **Midcap** (Rang 47 → 37 → 16 bis 11/2022).
- **Watchlist-Perzentil am Boden 0,26–0,28**, also auch mit Marktwert-Klassen **nicht** im Fünftel.
- **Strukturprofil am Boden:** Höchstmenge fest, voll ausgegeben, FDV/Marktwert ≤ 1,2, RWA, Coinbase 50, Infrastruktur, Widerstand.
- ⇒ Das **Profil** hätte QNT hervorgehoben, die **Watchlist** nicht. Genau dafür ist die Ebene 1 da.

**Zwischenfazit zum Ziel:**
- **Ebene 2 (Gelegenheit)** steht jetzt auf der richtigen Grundlage: Marktwert-Klassen, trägt, am stärksten bei H und M.
- **Ebene 1 (Fortbestand)** lässt sich mit der Vergangenheit nur begrenzt prüfen:
  - Die günstigsten Fakten (RWA, Coinbase 50) sind vom Vorgriff belastet.
  - Das Angebot war neutral, und die Kategorien wechseln mit den Moden.
  - ⇒ Ebene 1 bleibt ein **Fakten-Profil, das der Nutzer gewichtet** (Vorgabe 01.10.). In der Mail wird kenntlich gemacht, welche Fakten in der Vergangenheit **neutral**, **günstig mit Vorbehalt** oder **ungünstig** waren.
- Der echte Test der Nutzer-These *Fortbestand bei Tokenisierung* ist **vorwärts**: Das Protokoll führt das Profil je Coin mit.

## 26. Mailentwurf mit beiden Ebenen (07.10.2026)

Nutzer 06.10.: *„Ja, Mailentwurf mit beiden Ebenen vorbereiten, prüfen und gegenprüfen.“*

**Belege:**
- `mail_entwurf.py` → **`mail_entwurf_beide_ebenen.md`** (Stichtag 01.09.2026, Kurse bis 20.09.2026, Bestand aus der Desktop-Kopie vom 19.07.2026)
- Gegenprobe `mail_gegenprobe.py` → `.txt`: **19 von 19 gleich**. Sie liest den erzeugten Text und rechnet aus SQL nach:
  - keine gesperrten Symbole in der Liste;
  - alle Krypto-Bestände im Bestand-Block;
  - Klasse je Abschnitt;
  - 6 Verkaufsmarken;
  - Profil- und Gebührenwerte;
  - Sprache: kein Kaufaufruf, deutsche Zahlen.

**Aufbau:**
1. Lesehilfe.
2. Phase (Fakten).
3. **Dein Bestand**: alle Krypto-Bestände; Kern gesondert; je Coin Einstufung oder Grund, warum keine; Fortbestand in Sätzen.
4. **Rangliste** nach Marktwert-Klassen: H alle im obersten Fünftel, M und S je die besten 10. Je Coin Sterne, *Gelegenheit* in Worten, seit wann im Fünftel, *neu im Fünftel* bzw. *neu unter den besten 10*, *Fortbestand* mit der Einordnung aus §25.6 und die Verkaufsmarke.
5. Protokoll.
6. **Anhang mit Skalen.**

**Beim Prüfen gefunden und behoben (vor der Gegenprobe):**
- Zahlen mit Punkt und in e-Schreibweise.
- Der irreführende Satz *öffentliche Blockchains*.
- *0,00 Mio. $*.
- Fehlender Warnhinweis bei FTT (kein Strukturprofil).
- AUDIO doppelt unter *nicht mehr* und *gesperrt*.
- Pauschaler Grund bei Bestand-Coins außerhalb des Universums.

**Offene Punkte für den Bau** (aus dem Entwurf sichtbar geworden):
1. **Kursquelle für Bestand-Coins ohne Binance-Spot:** KAS, MORPHO, SUPRA und BRETT enden in den Desktop-Messdaten am 19.08.2026; CANTON läuft als CC an den Futures. Am NB braucht es dafür den Bitpanda-Ticker oder CoinGecko.
2. **Profil-Zuordnung über eine Tabelle statt Kürzelsuche.** CANTON und SUPRA wurden nicht gefunden; mehrdeutige Gebühren-Kürzel (UNI, LINK) sind offen.
3. **Smallcaps:** Fast alle der besten 10 stehen im obersten Zehntel (★★★). Die Sterne trennen dort nicht; das ist mit dem Nutzer zu klären.
4. **QNT** erscheint mit *100 % ausgegeben* (99,5 %, gerundet).
5. Neuzugänge kommen im Betrieb aus dem Bitpanda-Abgleich (im Entwurf Platzhalter).

## 27. Echtes Beispiel der E-Mail und Prüfung der Datenquellen mit Abdeckung (07.10.2026; E-75)

Nutzer 07.10.: *„Ok, ja, Aufbau der Mail ist ok – gib mir ein echtes Beispiel der E-Mail aus. Prüfe die Datenquellen, wir haben bereits einiges angebunden; lies dich ein, was wir haben und was wir benötigen. Ohne Datenquellen und Abdeckungsprüfung bringt das System nichts. Ich bin unterwegs bis abends – schreibe alles Relevante ins Memory, Zentraldokumente und Regelwerke, dann trage alles in den Gesamtplan ein, damit nichts verloren geht.“*

### 27.1 Echtes Beispiel der E-Mail

`mail_beispiel_html.py` → **`mail_beispiel_altcoins.html`**:
- im Stil der REGEL0-Mail (`agent/regel0_mail._als_html`: Inline-CSS, 680 px, Abschnittsüberschriften, Tabellen);
- Betreff *Altcoins September · Fortbestand und Gelegenheit · Watchlist 26 Coins, Bestand 11*;
- am Handy (375 px) im Browser geprüft;
- **nicht versendet.**

Der Inhalt ist der gegengeprüfte Entwurf (§26, 19/19). Der Nutzer hat den Aufbau bestätigt: *„Aufbau der Mail ist ok“*.

### 27.2 Inventar der angebundenen Datenquellen (gelesen am Code, 07.10.)

**Am NB im Betrieb (Scheduler `scheduler/background.py`, Jobs ab Zeile 5110):**

| Job | Takt | Quelle | Ziel |
|---|---|---|---|
| refresh_prices | 15 min | CoinGecko `/simple/price` | Prod `price_cache` (Kurs, Marktwert) |
| refresh_ohlc | 24 h | Kraken OHLC, Rückfall Binance/Bybit | Prod `price_history_ohlc` (auch Nicht-Binance-Coins) |
| marktscan | 04:00 / 16:00 | CoinGecko `/coins/markets` | Prod `marktscan_candidates` (Marktwert, Volumen, Alter geschätzt) |
| lebendigkeit | 03:20 | DefiLlama `/protocols`, `/v2/chains` (TVL-Tageswert); CoinGecko Commits | Prod `lebendigkeit_beobachtung` |
| externe_reihen | 06:35 | CoinMetrics SplyCur; **CoinGecko Umlauf** (`hole_umlaufmenge_cg.taeglich`); DefiLlama Stablecoins; Deribit; CFTC | Prod `externe_reihe`, **`umlaufmenge_cg.db`** (Betriebskopie) |
| lagebild_reihen | 06:40 | **FRED Netto-Liquidität**, Zinsen, Fear & Greed | Prod `macro_snapshot` |
| betriebsreihen | 03:30 | Binance Spot 1d (TRADING + BREAK) | `messdaten.db` **Betriebskopie 500 T** (`_nur_betrieb`) |
| regel0_nachlader | stündlich | Binance Spot/Futures klines, Markpreise | `stundenkurse*.db`, `markpreis*.db` |
| bitpanda_holdings | 30 min | Bitpanda Public API (Schlüssel `BITPANDA_API_KEY`) | Prod **`holdings`** |
| portfolio_wert | 06:30 | — | Prod `portfolio_wert_historie` (`mengen_json` täglich, daraus **Neuzugänge**) |
| Mail | — | Gmail SMTP | `api/email_notify.send_notification_email` |

**Nur am Desktop, von Hand:**
- volle Messbasis (`lade_messreihen.py`, 1,5 GB);
- `hole_tvl_historie.py` (TVL-Verlauf);
- `hole_fremdreihen.py` (Funding, aktive Adressen);
- volle `umlaufmenge_cg.db`.

**Nur in den Spot-Voranalyse-Skripten:** CoinMetrics PriceUSD/MVRV/Marktwert (`coinmetrics.db`, `altcap.db`), **DefiLlama Gebühren und Halter-Einnahmen** (`gebuehren.db`), **CoinGecko Höchstmenge, FDV, Kategorien** (`strukturprofil.db`). Im Betriebscode gibt es sie **nicht**.

### 27.3 Abdeckungsprüfung (`Abfrage 07.10.`, Universum 01.09.2026: 332 Altcoins, Marktwert-Klassen)

| Bedarf der Watchlist | Quelle | im Betrieb angebunden? | Abdeckung (Desktop gemessen) | Lücke / Maßnahme |
|---|---|---|---|---|
| Tageskurs je Altcoin | Binance Spot (`betriebsreihen`) | ✔ NB | **332/332** | — |
| Umlaufmenge → Marktwert-Klasse | CoinGecko (`externe_reihen` → `umlaufmenge_cg.db`) | ✔ NB | **324/332 (98 %)**, Zuordnung 332/332 | 8 Smallcaps ohne Urteil *ok* |
| Allzeithoch, Datum des Hochs, Erstdatum (F1, F2, F8) | volle Kursgeschichte | ✘ NB hat nur **500 T** Betriebskopie | 308/332 brauchen mehr als 500 T | **Stammdatei vom Desktop** (Allzeithoch, Datum, erster Kurs je Coin) per Repo oder USB, am NB täglich fortgeschrieben (neues Hoch → überschreiben) |
| Umsatz 90/365 T (F7, Klassen-Ersatz) | Binance Volumen | ✔ NB (500 T reichen) | 332/332 | — |
| TVL-Verlauf (F9) | DefiLlama | ◐ NB nur Tageswert in `lebendigkeit_beobachtung` | Zuordnung 124/332 (37 %) | prüfen, ob der Tagesverlauf am NB ≥ 180 T reicht; sonst Teilmenge/Desktop-Stammdaten |
| Höchstmenge, FDV, Kategorien (Ebene 1 A, C, E) | CoinGecko `/coins/markets`, `/coins/{id}` | ✘ | **312/332 (94 %)** im Spot-Skript | **monatlicher Abruf am NB** (rund 330 Abfragen; Kontingent 10.000/Monat, gedrosselt) |
| Gebühren, Halter-Einnahmen (Ebene 1 B) | DefiLlama | ✘ | **121/332 (36 %)**; mehrdeutige Kürzel (UNI, LINK, AAVE …) offen | monatlicher Abruf am NB, Zuordnung über die CoinGecko-ID |
| Sperrlisten | `symbol_zuordnung.csv`, Markpreis-Sperre | ✔ Repo/Code | — | beide Listen zusammenführen |
| **Bestand** | Bitpanda (`bitpanda_holdings`) | ✔ NB | 12 Krypto-Positionen (Desktop-Kopie 19.07.) | — |
| **Kurs für Bestand ohne Binance-Spot** | Prod `price_history_ohlc` (Kraken/Bybit), `price_cache` (CoinGecko) | ✔ NB | **7 von 12** ohne Binance-Spot: KAS, MORPHO, BRETT, SUPRA, MON, CANTON, ASTER | Einstufung aus Prod-Kursen rechnen (Universum bleibt Binance; diese Coins nur im Bestand-Block) |
| CoinGecko-ID für Bestand | `abruf_symbol`, config-Watchlist, Prod `price_cache.coingecko_id` | ✔ teilweise | **6 von 12 ohne ID** in `abruf_symbol` | über `price_cache.coingecko_id` (am NB) ergänzen; sonst Zuordnungstabelle |
| Neuzugänge | `portfolio_wert_historie.mengen_json` | ✔ NB | — | Tagesvergleich der Mengen |
| Phase: Netto-Liquidität, Stablecoins | FRED, DefiLlama | ✔ NB | — | — |
| Phase: BTC-Klima (MVRV) | CoinMetrics | ✘ (nur Spot-Skript) | — | Lader am NB (frei, ohne Schlüssel) |
| Phase: Altseason-Breite | Binance-Kurse | ✔ NB (rechenbar) | — | Rechnung einbauen |
| Phase: MACD der Altcoins | CoinMetrics-Marktwerte (`altcap.db`) | ✘ | 93 Altcoins | Lader am NB oder Index aus Umlauf × Kurs |
| Vorwärtsprotokoll | — | ✘ | — | eigene Tabelle/Datei; Schreiber nur der Monatsjob |
| Versand | Gmail SMTP | ✔ | — | neuer Mailtyp |

**Ergebnis:**
- Für den **Kern der Watchlist** (Kurse, Klassen, Rang) sind die Daten am NB **weitgehend da**. Es fehlt eine **Stammdatei** für Allzeithoch und Erstdatum.
- Für **Ebene 1** fehlen im Betrieb **drei Abrufe**: CoinGecko-Profil monatlich, DefiLlama-Gebühren monatlich, CoinMetrics MVRV/Marktwerte täglich.
- **Der Bestand ist die größte Lücke.** 7 von 12 Positionen liegen außerhalb des Binance-Universums. Sie brauchen Prod-Kurse und eine ID-Zuordnung.
- ⚠️ **Am NB nicht nachgewiesen.** Es gibt keinen aktuellen NB-Export, und die Desktop-Prod-Kopie ist vom 19.07. ⇒ Vor dem Bau eine **Betriebsprüfung B1–B9** mit sparsamem Teilexport: Tabellen `lebendigkeit_beobachtung` (Verlaufslänge), `price_history_ohlc` (Nicht-Binance-Coins), `price_cache.coingecko_id`, `umlaufmenge_cg.db` (Frische).
- ⚠️ **Widerspruch in CLAUDE.md:** Die Messbasis-Tabelle sagt *messdaten.db am NB fehlt – mit Absicht*, der Job `betriebsreihen` schreibt dort aber seit 20.09. eine **Betriebskopie** (500 T, `_nur_betrieb`). Beides stimmt im Sinn von *keine Messbasis*; die Zeile ist missverständlich. ⇒ **Dem Nutzer zur Korrektur vorgelegt**, nicht selbst geändert.

### 27.4 KORREKTUR zum Bestand und nächste Schritte für den Weiterbau (07.10.2026)

Nutzer 07.10.: *„Ja, CLAUDE.md korrigieren, falls erforderlich – du hast meinen Bestand bereits mit Kursen abgeglichen, MORPHO, CANTON etc. sollten auch Kurse haben, soweit mir bekannt. Jetzt machen wir Pause, halte alles fest und die nächsten Schritte für den Weiterbau; u. U. sollten wir einen NB-Export full starten davor.“* · *„Hinweis: es gibt bereits eine Übersetzungstabelle für die Symbole bei Hebel.“*

⚠️⚠️ **Korrektur zu §27.3:** Die Bestand-Coins haben **Kurse und CoinGecko-IDs**. Ich hatte nur das Binance-Spot-Universum und die Umlauf-Zuordnung (`abruf_symbol`) abgefragt, nicht die Produktion.

| Coin | Prod `price_history_ohlc` (täglich, Job `refresh_ohlc`) | Prod `price_cache` (15 min) | `stundenkurse_alle` |
|---|---|---|---|
| KAS | ✔ seit 2023 (Bybit/gemessen) | kaspa | ✔ |
| MORPHO | ✔ seit 2024 (Binance/gemessen) | morpho | — |
| BRETT | ✔ seit 2024 (Bybit) | based-brett | ✔ |
| SUPRA | ✔ seit 2024 (Bybit) | supra | — |
| MON | ✔ seit 2025 | monad | ✔ |
| ASTER | ✔ seit 2025 | aster-2 | ✔ |
| CANTON | — | canton-network | ✔ als **CC** (Futures) |

Stand der Desktop-Kopie: Prod-OHLC bis 19.08.; am NB laufend.

- ⇒ Die Lücke ist **kleiner** als in §27.3 beschrieben. Diese Coins liegen nur außerhalb des **Binance-Spot-Universums der Rangliste**.
- Ihre Einstufung wird aus den **Prod-Kursen** gerechnet, ihr Marktwert aus `price_cache`.
- **Übersetzungstabelle:** `Basisinfos/symbol_zuordnung.csv` (Bitpanda ↔ Binance, z. B. CANTON → CC) wird im Hebel-Strang schon genutzt (`agent/regel0_rechnung.py`, `agent/regel0_stundenlauf.py`). Die Watchlist nutzt **dieselbe** Tabelle, dazu `price_cache.coingecko_id` für CoinGecko. **Keine neue Tabelle.**

**CLAUDE.md korrigiert (Nutzer-Ja 07.10.):**
- Die Zeile `messdaten.db` am NB nennt jetzt die Betriebskopie (500 T Binance-Spot, Job `betriebsreihen` 03:30, `_nur_betrieb`, keine Messbasis).
- Bei `umlaufmenge_cg.db` steht jetzt die tägliche Fortschreibung durch `externe_reihen`.

**Nächste Schritte für den Weiterbau (O28), in dieser Reihenfolge:**

| # | Schritt | Wo | Nachweis |
|---|---|---|---|
| **W0** | **NB-Export.** Empfehlung: der **Teilexport** `python nb_teilexport_betriebsdaten.py`; er ist für die Betriebsprüfung B1–B9 gebaut, nur lesend und leicht. Er zeigt Datenbanken, Tabellen, Zeitauflösung und Historie: `lebendigkeit_beobachtung` (TVL-Verlauf), `price_history_ohlc` und `price_cache` (Bestand außerhalb Binance), `umlaufmenge_cg.db` (Frische), `holdings`, `portfolio_wert_historie`. Der **volle** Export (`extract_notebook_diagnose.py`, rund 295 MB) belastet den Betrieb und ist nur nötig, wenn Logs oder Mailverläufe gebraucht werden — **Entscheidung beim Nutzer** | NB | Datei `nb_betriebsdaten_T440.txt` im Austauschordner |
| W1 | Abdeckung **am NB** gegen §27.3 nachweisen; Lücken neu bewerten | Desktop, aus W0 | Tabelle *Bedarf → am NB → Abdeckung* |
| W2 | **Stammdatei** Allzeithoch, Datum des Hochs, erster Kurs je Coin aus der vollen Messbasis (Desktop), ins Repo; am NB täglich fortschreiben (neues Hoch → überschreiben) | Desktop → Repo → NB | Prüfung gegen die volle Messbasis |
| W3 | **Abrufe am NB:** CoinGecko-Profil monatlich (Höchstmenge, FDV, Kategorien; rund 330 Abfragen im Kontingent), DefiLlama-Gebühren und Halter-Einnahmen monatlich (Zuordnung über die CoinGecko-ID), CoinMetrics täglich (MVRV, Marktwerte für BTC-Klima und MACD) | NB-Job | Wache und Seiteneffekt-Nachweis |
| W4 | **Bestand-Einstufung** aus Prod-Kursen für Coins außerhalb Binance-Spot; Übersetzung über `symbol_zuordnung.csv`; Sperrlisten (csv + Markpreis-Sperre) zusammenführen | Code | Gegenprobe wie §26 |
| W5 | **Vorwärtsprotokoll:** eigene Datei/Tabelle; Schreiber nur der Monatsjob | Code | — |
| W6 | **Monatsjob + Mail** (Inhalt `mail_entwurf.py`, Darstellung `mail_beispiel_html.py`) | Code | Prüfstand mit echter config.yaml |
| W7 | **Betriebsprüfung B1–B9** am NB; dann Pull, Neustart, Export nach ~30 min | NB | Kontrollen K-WL-1… |

⚠️ **Für Hebel und Spot gilt weiter:** Der Hebel hat Vorrang (Testwoche bis 10.10., N4). Die Watchlist ist Spot-Strang (T-1..T-6) und **kein** Kaufsignal.

### 27.5 W0/W1 — Abdeckung AM NB nachgewiesen (Teilexport 07.10.2026 07:19, `nb_betriebsdaten_T440.txt`, *SCHLUSS: vollständig*)

Nutzer 07.10.: *„Teilexport am NB erledigt, prüfe die Abdeckung und noch alle offenen Punkte beim Hebel.“*

| Bedarf (§27.3) | am NB vorgefunden | Urteil |
|---|---|---|
| Tageskurse Binance-Spot | `messdaten.db` Betriebskopie (`_nur_betrieb`): **532 Symbole**, 2019-02-14 bis 2026-10-07, rund 488.000 Zeilen, Stand heute | ✔. ⚠️ Die Spanne reicht weiter zurück als 500 T (im Mittel rund 900 Zeilen je Symbol). Ob das Allzeithoch je Coin vollständig drin ist, zeigt der Export nicht ⇒ **W2 Stammdatei bleibt**, sie ist auch die robustere Lösung |
| Umlaufmenge → Marktwert-Klasse | `umlaufmenge_cg.db`: **374 Symbole**, 08.09. bis **07.10.** (täglich frisch), Zuordnung `abruf_symbol` 407 | ✔ |
| Marktwert direkt | Prod `marktscan_candidates` **955 Symbole** mit `market_cap_usd` (CoinGecko, zweimal täglich) | ✔ zusätzliche Quelle, Gegenprobe zu Umlauf × Kurs |
| Bestand | Prod `holdings` **39 Symbole** mit Menge > 0. Krypto u. a.: ALGO, ASTER, AVAX, BEAMX, BIO, BRETT, BTC, CANTON, ETH, INJ, KAIA, KAS, LINK, MON, MORPHO, PLUME, QNT, SOL, SUPRA, TURBO, XDC, XLM; dazu ETC/ETF/Aktien | ✔. Die Desktop-Kopie (12 Krypto) ist **veraltet**; im Betrieb rund 22 Krypto-Positionen |
| Kurse Bestand außerhalb Binance | Prod `price_history_ohlc` **67 Symbole** (bis 06.10.), `price_cache` **61 Symbole** (Watchlist + Bestand) | ✔ |
| Neuzugänge | `portfolio_wert_historie` 08.05. bis 06.10. (`mengen_json`) | ✔ |
| TVL-Verlauf (F9) | Prod `lebendigkeit_beobachtung` **203 Symbole**, rund 8.450 Zeilen (im Mittel ~42 je Symbol); Zeitspanne im Export **nicht** ausgewiesen | ◐ für eine 180-T-Änderung vermutlich zu kurz ⇒ **W3:** DefiLlama-Protokollverlauf monatlich (ein Abruf je Protokoll liefert den ganzen Verlauf) |
| Höchstmenge, FDV, Kategorien | — | ✘ wie erwartet ⇒ W3 CoinGecko monatlich. Kontingent messbar über `api_call_kontingent(_taeglich)` |
| Gebühren, Halter-Einnahmen | — | ✘ ⇒ W3 DefiLlama monatlich |
| Phase: Stablecoins, Liquidität | `externe_reihe` 7.087 Zeilen ab 2017, `macro_snapshot` bis 07.10. | ✔ |
| Phase: BTC-Klima (MVRV), MACD | — | ✘ ⇒ W3 CoinMetrics täglich |
| `tvl_historie.db`, Spot-Messdateien (`data/_spot/*`) | nicht am NB | wie erwartet (Desktop) |

**Ergebnis W1:**
- Der **Kern** der Watchlist (Kurse, Klasse, Rang, Bestand, Neuzugänge, Liquidität, Stablecoins) ist **am NB nachgewiesen**.
- **Offen bleiben:**
  - W2 Stammdatei Allzeithoch und Erstdatum;
  - W3 drei Abrufe (CoinGecko-Profil, DefiLlama-Gebühren und TVL-Verlauf, CoinMetrics).
- **Neu:** Der Bestand ist am NB fast doppelt so groß wie in der Desktop-Kopie. Der Bestand-Block muss rund 22 Krypto-Positionen tragen; XDC und PLUME liegen dort ebenfalls außerhalb von Binance-Spot.


## 28. O28 Bauumfang — Vorlage zur Abstimmung (08.10.2026, Paket P4, nur Papier)

Nutzer 08.10.: *„Ja, P4 vorbereiten, prüfen und gegenprüfen.“* Dazu der Entscheid zu O26: *„… ich habe CT wie auch XDC manuell hinzugefügt; wenn wir das automatisieren können analog Hebel, wäre das gut. Es muss sauber und stabil über die unterschiedlichen Symbole je Datenquelle funktionieren.“*

⚠️ **Regeln für diesen Bau:**
- **T-2:** Spot-Betriebscode erst, wenn der Hebel freigegeben **und** dieser Umfang abgestimmt ist, also frühestens nach dem 10.10.
- **Hebel hat Vorrang** (T-4). **Eine NB-Änderung zur Zeit**, nicht parallel zu O29.
- **Nur kostenfreie Quellen** (Projektregel). Alle unten genannten sind frei.
- Die Watchlist-Mail ist **Information, kein Kaufsignal** (Regel 4); ihr Takt ist kein Signalgeber (Regel 1).

### 28.1 Was das System liefert

Die Monatsmail **„Altcoins: Fortbestand und Gelegenheit“**, Aufbau bestätigt (§26, E-75):
1. Lesehilfe, Phase.
2. **Dein Bestand**: alle Krypto-Positionen und Neuzugänge, mit Einstufung oder Grund, warum keine.
3. **Rangliste** nach Marktwert-Klassen H/M/S.
4. Protokoll, Anhang mit Skalen.

Dazu **O26**: Neue Bitpanda-Bestände kommen von selbst in die Watchlist.

### 28.2 Bausteine — Stufe 1 (Kern) und Stufe 2 (Ebene 1 Strukturprofil)

| # | Baustein | Daten am NB (Nachweis §27.5 / 08.10.) | neu zu bauen | Prüfung | Stufe |
|---|---|---|---|---|---|
| **W2** | **Stammdatei** Allzeithoch, Datum des Hochs, erster Kurs je Coin | Betriebskopie `messdaten.db` reicht nicht sicher (≥ 500 T, Hoch oft früher) | einmal aus der vollen Messbasis (Desktop) ins Repo; am NB täglich fortschreiben (neues Hoch → überschreiben) | gegen die volle Messbasis, alle 332 Coins | 1 |
| **W4** | **Bestand-Einstufung**, auch außerhalb Binance-Spot | ✔ Prod `price_history_ohlc` und `price_cache` (alle 25 Krypto-Bestände mit CoinGecko-ID; Kurs fehlt nur beim neuen CT) | Einstufung aus Prod-Kursen; Übersetzung `symbol_zuordnung.csv` (eine Tabelle für Hebel und Spot); Sperrlisten zusammenführen | Gegenprobe wie §26, an allen Beständen | 1 |
| **W8 = O26** | **Automatische Aufnahme** neuer Bitpanda-Bestände in die Watchlist (Regeln §28.4) | ✔ `holdings`, `bitpanda_wallet_saldo` (asset_id), `bitpanda_katalog` (Gruppe), `price_cache` | Aufnahme über die **Asset-ID**, nicht über das Kürzel; ersetzt die tägliche Warnmail *„Position ohne Watchlist-Eintrag“* | Gegenprobe an allen 40 Beständen und den Fällen CT, XDC, BIO, CANTON | 1 |
| **W5** | **Vorwärtsprotokoll** der Watchlist (welcher Coin stand wann wo, Folge nach 3/6/12 Monaten) | — | eigene Tabelle; Schreiber nur der Monatsjob | Seiteneffekt | 1 |
| **W6** | **Monatsjob und Mail** (Inhalt `mail_entwurf.py`, Darstellung `mail_beispiel_html.py`) | ✔ Kern: Kurse, Klasse (`umlaufmenge_cg.db`), Rang, Bestand, Neuzugänge, Phase Liquidität/Stablecoins | Job, Mailtyp, Abschnitte | Prüfstand mit echter `config.yaml` | 1 |
| W3a | **CoinMetrics** täglich: BTC-Klima (MVRV), Marktwerte für den MACD | ✘ | Lader (frei, ohne Schlüssel) | Wache, Seiteneffekt | 2 |
| W3b | **CoinGecko-Profil** monatlich: Höchstmenge, FDV, Kategorien | ✘ | ~330 Abrufe im Monat (Kontingent 10.000, gedrosselt) | Seiteneffekt | 2 |
| **W3t** | **DefiLlama TVL-Verlauf** je Protokoll (ein freier Abruf liefert den ganzen Verlauf) — ⚠️ **Korrektur 08.10.: gehört in Stufe 1**, denn F9 (*Nutzung wächst schneller als der Kurs*) ist eines der **vier Merkmale der gemessenen Rangliste** (F1, F2, F8, F9; `as_messung.txt`) | ◐ nur Tageswert (`lebendigkeit_beobachtung`, ~42 Werte je Symbol) | Zuordnung Protokoll ↔ Coin über die CoinGecko-ID | gegen `tvl_historie.db` der Messung | **1** |
| W3c | **DefiLlama** monatlich: Gebühren, Halter-Einnahmen (nur Auskunft im Fortbestand) | ✘ | Zuordnung über die CoinGecko-ID | Seiteneffekt | 2 |
| **W7** | **Betriebsprüfung** B1–B9 am NB, dann Pull, Neustart, Export | — | — | Kontrollen K-WL-1… | je Stufe |

**Grundsatz der Trennung (Korrektur 08.10.):**
- **Stufe 1** enthält **alles, was in die Bewertung eingeht**: die vier Merkmale der Rangliste einschließlich TVL-Verlauf, die Klasse, den Bestand und die Marke.
- **Stufe 2** enthält **nur Auskunft**: das Strukturprofil (Ebene 1 A–E), BTC-Klima und MACD in der Phase.
- So rechnet der Betrieb von Anfang an **dieselbe** Rangliste wie die Messung. Die Auskunftsstellen stehen bis Stufe 2 als *„noch nicht angebunden“* da.

### 28.3 Aufwand und Reihenfolge (Schätzung)

| | Inhalt | Aufwand | NB-Änderungen |
|---|---|---|---|
| Stufe 1 | W2 → W3t → W4 → W8 (O26) → W5 → W6 → W7 | etwa 3 Arbeitstage am Desktop | **eine** (Pull + Neustart, dann Kontrolle) |
| Stufe 2 | W3a → W3b → W3c → W7 | etwa 1–2 Arbeitstage | eine |

### 28.4 O26 — die Brücke der Symbolwelten (Befund an der NB-Sicherung 08.10. 06:31)

**Bestand:** 40 Positionen mit Menge > 0, davon **25 Krypto** (Gruppe *coin* oder *token*), der Rest Aktien, ETF und ETC.

| Befund | Fälle | Folge für die Regel |
|---|---|---|
| **Gleiches Kürzel, anderes Asset** | **BIO** steht im Bitpanda-Katalog als **Aktie** *und* als Token. Der Bestand ist der Token (CoinGecko `bio-protocol`, Binance BIO) | Zuordnung **über die Asset-ID** (`bitpanda_wallet_saldo.asset_id` → `bitpanda_katalog`), nie über das Kürzel. ⚠️ Die Hebel-Aufnahme (`auto_add_unknown_hebel_symbols`) sucht über das Kürzel; dieselbe Lücke ist dort möglich (zum Hebel-Strang gemeldet) |
| **Anderer Name bei Binance** | CANTON → CC (Futures), CAT → 1000CAT | nur über `symbol_zuordnung.csv` (eine Tabelle), nie Namensgleichheit allein |
| **Kein Binance-Spot** | XDC, SUPRA, VSN, EURCV, CANTON | Kurs aus Prod (`price_history_ohlc`, `price_cache`); nur im Bestand-Block, nicht in der Rangliste (Grundgesamtheit bleibt Binance) |
| **Neu und noch ohne Prod-Kurshistorie** | **CT** (CoinGecko `concrete`; Binance führt ein CT) | **Preisabgleich** Bitpanda ↔ CoinGecko ↔ Binance vor der Aufnahme; bei Abweichung > 2 % keine Binance-Zuordnung |
| CoinGecko-ID | alle 25 Krypto-Bestände haben eine in `price_cache` | — |

**Regeln für die automatische Aufnahme (Vorschlag):**
1. **Nur Krypto:** Gruppe *coin* oder *token* laut Katalog **zur Asset-ID**.
2. **CoinGecko-ID:**
   - zuerst aus `price_cache`;
   - sonst Namenssuche (wie beim Hebel), aber **nur bei genau einem Treffer** und mit **Preisabgleich** gegen Bitpanda (≤ 2 %).
3. **Binance-Zuordnung:**
   - zuerst `symbol_zuordnung.csv`;
   - sonst gleiches Kürzel **mit Preisabgleich** (≤ 2 %);
   - sonst keine (der Coin steht nur im Bestand-Block).
4. **Bei Zweifel** (mehrere Treffer, Preisabweichung, Gruppe unklar): **nicht** aufnehmen, sondern **einmal** melden mit Grund (*„manuell prüfen“*). Gesperrte Kürzel bleiben gesperrt.
5. Aufgenommen mit `rolle=taktisch`, `beobachtungsstatus=beobachtung` wie beim Hebel; die Mail vermerkt *„neu aufgenommen“*.
6. **Gegenprobe vor dem Bau:**
   - Die Regel nachträglich auf alle 40 Bestände anwenden. Sie muss für die 25 Krypto-Werte dieselben IDs liefern wie heute in `price_cache`, die 15 übrigen ablehnen und BIO dem Token zuordnen.

### 28.5 Zur Abstimmung (Nutzer)

| | Frage | Empfehlung |
|---|---|---|
| U1 | Umfang: **Stufe 1 zuerst**, Stufe 2 danach — oder beides in einem Bau? | **Stufe 1 zuerst**: Der Kern ist am NB nachgewiesen, und die Mail kommt früher |
| U2 | O26 wie §28.4 (Asset-ID, Preisabgleich ≤ 2 %, bei Zweifel melden statt aufnehmen)? | ja |
| U3 | Takt: Monatsmail (wie entworfen); neue Bestände werden **sofort** aufgenommen, erscheinen aber erst in der nächsten Monatsmail | ja |

**Fachlich, also von mir zu lösen und nicht abzustimmen:** Bei den Smallcaps trennen die Sterne nicht, weil fast alle im obersten Zehntel liegen (§26, offener Punkt 3). Das wird in W6 per Messung entschieden (Rang innerhalb der Klasse statt fester Zehntel).

### 28.6 Gegenprüfung dieser Vorlage
- **Daten am NB:** Kurse, Klasse, Rang, Bestand und Neuzugänge sind am Teilexport vom 07.10. nachgewiesen (§27.5); Bestand, IDs und Prod-Kurse an der Sicherung vom 08.10. (§28.4).
- **Kostenfrei:** Binance, CoinGecko (Demo-Kontingent, schon genutzt), DefiLlama, CoinMetrics Community: ✔ alle frei.
- **Keine neue Übersetzungstabelle:** `symbol_zuordnung.csv` ist die eine Tabelle (Nutzerhinweis 07.10.). ✔
- **T-1 bis T-6:** Spot-Doku hier und Plan O28/O26; kein Spot-Code in diesem Paket. ✔
- **Offen und genannt:** Preisabgleich CT, BIO-Lücke im Hebel-Weg.


### 28.7 Entscheidungsgrundlage U1–U3 im Detail (08.10.2026)

Nutzer 08.10.: *„Ja, gib mir alle U1 bis U3 Details für die Entscheidung – was sind genau die Monatsmails, keine Signale je Asset? Halte alles fest in Plan und Doku.“*

#### Was die Monatsmail ist — und was nicht

**Sie ist eine Übersicht mit Bewertung je Asset, aber kein Signal mit Zeitpunkt.**

| | Monatsmail Altcoins (Spot) | zum Vergleich: REGEL0-Mail (Hebel) |
|---|---|---|
| Frage | *Welche Altcoins haben auf 6–12 Monate ein günstiges Chance-Risiko-Verhältnis?* | *Lohnt dieser Kauf in den nächsten 24 Stunden?* |
| je Asset | **Rang in seiner Marktwert-Klasse** (★★★ oberstes Zehntel, ★★ übriges oberstes Fünftel), *Gelegenheit* in Worten, *Fortbestand* als Fakten, die **Marke** | Kauf JETZT, Hebelstufe, Ausstieg nach 24 h |
| Zeitpunkt | keiner; der Monatserste ist nur der **Berichtstag** (Regel 1: der Takt ist kein Signalgeber) | die Signalstunde |
| Wer handelt | du, mit der Mail als Grundlage | du, nach der Signalmail |

**Warum keine Signale mit Zeitpunkt:**
- Für Spot-Altcoins wurden **Zeitpunkt-Regeln** gemessen: wann kaufen nach Lage, Makro, Liquidität, MACD, Momentum (§7, §16, §20 u. a.).
- **Keine schlug BTC.** Was trägt, ist die **Auswahl**: Coins im obersten Fünftel ihrer Klasse hatten über 12 Monate häufiger eine Verdopplung und seltener einen Absturz. Der Saldo liegt in E3 bei **+14,4 Pp** gegen die eigene Klasse, bei H **+21,0**, bei M **+26,5**, bei S nur **+9,4** (§25.6).
- Der Horizont ist **12 Monate**. Darauf passt ein Monatsbericht; eine Stundenauslösung würde dort einen Zeitpunkt vortäuschen, der nicht gemessen ist.

**Inhalt Monat für Monat** (Aufbau bestätigt §26, Beispiel `mail_beispiel_altcoins.html`):
1. **Lesehilfe:** die zwei Ebenen *Fortbestand* (Fakten, du gewichtest) und *Gelegenheit* (gemessener Rang); die Sterne; die Marke.
2. **Phase**, nur Fakten: Altseason-Breite, Netto-Liquidität, Stablecoins. BTC-Klima und MACD kommen ab Stufe 2.
3. **Dein Bestand:** jede Krypto-Position und jeder Neuzugang. Je Coin steht der Rang in der Klasse oder der Grund, warum keiner (zu jung, kein Binance-Spot …), dazu die Fakten des Fortbestands. BTC/ETH/SOL stehen als Kern gesondert.
4. **Rangliste:** Highcaps alle im obersten Fünftel, Mid- und Smallcaps je die besten 10. Je Coin: Sterne, seit wann im Fünftel, *neu im Fünftel* bzw. *neu unter den besten 10*, Fortbestand und die **Marke**.
5. **Nicht mehr in der Liste** und **wegen Datensperre ausgeschlossen**.
6. **Protokoll:** Jede Liste wird gegen ihre Klasse und gegen BTC mitgeschrieben; abgerechnet wird nach 6 und 12 Monaten.
7. **Anhang mit Skalen:** welches Kriterium günstig oder ungünstig war, und warum.

**Die Marke** ist der gemessene Ausstieg des Protokolls: 35 % unter dem Höchststand seit dem Kauf, mindestens aber die Hälfte des Kaufkurses. In der Mail steht sie als Wert mit dem heutigen Abstand (*„ok“* oder *„unterschritten“*). **Sie löst nichts aus.** Bis das Protokoll nach 6 und 12 Monaten abgerechnet ist, wird über Geld nicht nach Regel entschieden (§26).

#### U1 — Umfang des ersten Baus

| Option | Inhalt | Für | Gegen |
|---|---|---|---|
| **A Stufe 1, danach Stufe 2** (Empfehlung) | Stufe 1 = alles, was in die **Bewertung** eingeht: Stammdatei Allzeithoch (W2), **TVL-Verlauf (W3t)**, Bestand-Einstufung (W4), O26 (W8), Protokoll (W5), Monatsjob und Mail (W6), Betriebsprüfung (W7). Stufe 2 = **Auskunft**: Strukturprofil, BTC-Klima, MACD | die Mail kommt früher; die Rangliste ist von Anfang an **dieselbe wie gemessen**; eine NB-Änderung je Stufe | der Fortbestand steht bis Stufe 2 nur teilweise da (Alter, Abstand zum Hoch; ohne Höchstmenge, FDV, Kategorien, Gebühren) |
| B Stufe 1 und 2 in einem Bau | alles auf einmal | eine einzige NB-Änderung | ~1–2 Tage später, ein größerer Pull mit mehr Fehlerstellen |
| C nur Stufe 1 | Stufe 2 entfällt | am wenigsten Aufwand | dein Wunsch nach einer *inhaltlichen* Bewertung (Fortbestand, z. B. Höchstmenge wie bei QNT) bliebe unerfüllt |

**Folge von A:**
- Erster Monatsbericht nach dem Bau von Stufe 1, etwa 3 Arbeitstage nach dem Start (frühestens ab dem 10.10., nach der Freigabe Hebel, T-2), dann nächster Monatserster oder einmalig sofort.
- Stufe 2 folgt etwa 1–2 Tage später, als eigene NB-Änderung.

#### U2 — Regeln der automatischen Aufnahme (O26)

| Option | Ablauf | Risiko |
|---|---|---|
| **A streng** (Empfehlung) | (1) Asset über die **Bitpanda-Asset-ID** bestimmen, nicht über das Kürzel; (2) nur Gruppe *coin* oder *token*; (3) CoinGecko-ID aus `price_cache`, sonst Namenssuche mit **genau einem Treffer** und **Preisabgleich**; (4) Binance aus `symbol_zuordnung.csv`, sonst gleiches Kürzel **mit Preisabgleich**, sonst keine; (5) bei Zweifel **nicht** aufnehmen, sondern **einmal** melden *„manuell prüfen: Grund“* | gering. Im Zweifel macht es eine Meldung, nie eine falsche Aufnahme |
| B wie beim Hebel | Kürzel-Suche im Bitpanda-Katalog, Namenssuche bei CoinGecko | **BIO** würde womöglich der **Aktie** zugeordnet (Kürzel doppelt); ein falscher Binance-Kurs ginge in Rang und Marke ein |
| C weiter von Hand | wie heute (CT, XDC) | Aufwand bei dir; die Warnmail kommt täglich |

**Was A mit dem heutigen Bestand täte** (geprüft an der NB-Sicherung 08.10.):

| Fall | Ergebnis |
|---|---|
| BIO | Asset-ID → Token *Bio Protocol*, CoinGecko `bio-protocol`, Binance BIO ✔ |
| CT | CoinGecko `concrete`; Binance-CT nur nach Preisabgleich, sonst nur im Bestand-Block |
| XDC, SUPRA, VSN, EURCV | aufgenommen, kein Binance-Spot ⇒ nur im Bestand-Block (Prod-Kurse) |
| CANTON | aufgenommen, Binance über die Tabelle als CC (Futures) |
| Aktien, ETF, ETC (15) | nicht aufgenommen (Gruppe) |

**Die Schwelle des Preisabgleichs** (Vorschlag ≤ 2 %) wird nach unserer Regel **gemessen, nicht gewählt**: vor dem Bau die Abweichungen Bitpanda ↔ CoinGecko ↔ Binance an allen Beständen, Schwelle über der normalen Streuung. Abzustimmen ist nur das Prinzip.

Gleichzeitig wird die Hebel-Aufnahme (H13) auf **dieselbe** Regel umgestellt: **eine** Zuordnung für Hebel und Spot.

#### U3 — Takt und Hinweise zwischendurch

| Option | Inhalt | Für | Gegen |
|---|---|---|---|
| **A Monatsmail** (Empfehlung), O26-Aufnahme sofort und still | Rang, Bestand und Neuzugänge einmal im Monat; ein neuer Bestand wird sofort aufgenommen und steht in der nächsten Mail als *„neu aufgenommen“* | passt zum 12-Monats-Horizont; keine Scheinaktualität | ein Neukauf am 2. erscheint erst am nächsten Monatsersten |
| A+ wie A, dazu ein **Sofort-Hinweis nur bei Fakten zum Bestand** | Binance kündigt für einen **gehaltenen** Coin ein Delisting an oder setzt ein Monitoring-Kennzeichen (Daten aus O29); oder O26 meldet *„manuell prüfen“* | wichtige Fakten zum Bestand kommen rechtzeitig, ohne neue Bewertung | eine zusätzliche Mailart; das Delisting eines gehaltenen Coins ist selten, aber teuer |
| B wöchentlich | Rangliste jede Woche | häufiger Überblick | der Rang ändert sich wöchentlich kaum; mehr Lesen ohne neue Information |

**Empfehlung A+:** Der Sofort-Hinweis zum Delisting eines **gehaltenen** Coins nutzt die O29-Daten. Er ist ein **Fakt** und kein Signal (Regel 4: kein Auslöser, du entscheidest).

#### Was nach deiner Entscheidung geschieht
1. Eintrag als **E-85** und in Plan **O28/O26**.
2. **Bau ab dem 10.10.** nach der Freigabe Hebel und nach P5 (O29 einschalten), in der Reihenfolge von U1.
3. Vor dem Bau: **Messung der Preisabgleich-Schwelle** (U2) und **Gegenprobe O26** an allen 40 Beständen.


## 29. Spot-EINSTIEG auf der Watchlist — Vorprüfung und Messplan VOR der Messung (08.10.2026)

Nutzer 08.10.:
- *„Also meine Meinung zur Spot-Lösung: Ein Newsletter 1× pro Monat ohne konkrete Handlungen, nur Rangfolgen mit Informationen, das ist nicht das eigentliche Ziel für den Einstieg – weil es somit keinen gibt.“*
- *„Ja, Messplan vorbereiten, prüfen und gegenprüfen – den Newsletter-Plan nicht gänzlich verwerfen, sondern prüfen, wie wir zusätzlich sinnvolle Spot-Einstiege bewerten können.“*

**Die Frage:** Gibt es auf der Watchlist eine **Einstiegsregel** (wann, welcher Coin, wie aussteigen), die **BTC schlägt**? Gemessen gegen BTC, weil das die Alternative ist: Wer keine Altcoins kauft, hält den Kern.

**Was schon gilt (R-R11):**
- Die Auswahl trägt gegen die eigene Klasse (§25.6).
- Die Führung X2 (= Marke: Nachlauf −35 % vom Hoch seit Kauf, Notbremse −50 % vom Kauf) machte aus dem E3-Korb −4 % statt −42 %, nach der strengen Regel *knapp nicht bestätigt* (§21.6 B5).
- **BTC schlug seit 2024 weder Halten noch Führen** (§22, Punkt 8).
- Zeitpunkt-Regeln ohne Watchlist (Lage, Makro, Liquidität, Momentum, MACD) schlugen BTC nicht.

### 29.1 Vorprüfung (Stufe 1) — nur die Wahl-Epoche E2, von E3 nur Anzahlen

`ein_vorpruefung.py` → `.txt`, Gegenprobe `ein_vorpruefung_gegenprobe.py` **52/52** (Ausstieg mit zweiter Umsetzung, Breite mit eigener Rangrechnung, E-c-Einstiege, **E3 ohne Ertragszahl**).

| Arm | Regel | E2 Einstiege | E2 gegen BTC Mittel / Median | Anteil > BTC | E3 Einstiege (nur Anzahl) |
|---|---|---|---|---|---|
| KL | ein beliebiger Coin der Klasse (Vergleich) | 10.494 | +2,7 % / −15,8 % | 28 % | 7.471 |
| A0 | im obersten Fünftel (= die Liste der Monatsmail) | 2.133 | +5,5 % / −13,5 % | 29 % | 1.519 |
| E-a | **Eintritt** ins Fünftel | 367 | +4,9 % / −12,6 % | 31 % | 183 |
| **E-b** | E-a **und Phase offen** (Altseason-Breite ≥ 50 %) | **143** | **+17,6 % / −6,6 %** | **43 %** | **28** |
| E-c | E-a und Relativstärke (30 T besser als BTC, binnen 60 T) | 345 | +5,5 % / −12,9 % | 30 % | 156 |

**Was die Vorprüfung zeigt:**
1. **Ausgestiegen wird fast immer über die Marke** (98–100 %), im Median nach 38–68 Tagen. Altcoins fallen fast immer irgendwann 35 % unter ihr Hoch.
2. **Nur das Phasen-Tor (E-b) verschiebt das Bild deutlich:** Median −6,6 % statt −13 %, 43 % statt 30 % schlagen BTC. Eintritt (E-a) und Relativstärke (E-c) allein bringen kaum etwas gegenüber A0.
3. ⚠️ **In E3 war die Phase selten offen:** Die Breite stand nur an **15 %** der Stichtage auf ≥ 50 % (E2: 30 %). E-b hat in E3 nur **28 Einstiege**. Ob das für eine Bestätigung reicht, ist offen. Das legt der Plan unten vorab fest.

### 29.2 Messplan (vorab festgelegt; Rechnung `ein_messung.py`, Desktop, nur lesend)

| | Festlegung |
|---|---|
| Grundlage | wie §25.6: Marktwert-Klassen, Kombination F1 unten / F2 oben / F8 oben / F9 oben, oberes Fünftel = Perzentil in der Zelle > 0,8, monatliche Stichtage, eingestellte Coins eingeschlossen; Kauf zum Schluss des Folgetags |
| **Haupt-Hypothese** | **E-b:** Eintritt ins oberste Fünftel **bei offener Phase** (Altseason-Breite ≥ 50 % am Stichtag: Anteil der 50 größten Altcoins nach Marktwert mit 90-T-Ertrag über BTC) |
| Ausstieg | **X2 = die Marke** (wie §21.6); Auskunft dazu **X0** 12 Monate halten |
| Zielgröße | Ertrag **gegen BTC** über dieselbe Haltedauer, (1 + r_Coin) / (1 + r_BTC) − 1, brutto (Kosten beiderseits gleich; netto mit 1 % je Seite als Auskunft, `kosten_belegt=False`) |
| Gewichtung | je Stichtag der Korb (Mittel seiner Einstiege), dann Mittel über die Stichtage (wie B5) |
| **Teil 0 (R-R11)** | §21.6 B5 X2 mit dieser Ausstiegsumsetzung nachrechnen (Korb nach Kosten 1,25 % je Seite: E2 +31,8 %, E3 −4,0 %); Abweichung > 1 Pp **bricht ab** |
| **Trägt** (E3, alle Bedingungen) | (1) Mittel der Stichtag-Körbe gegen BTC **> 0**, Block-Bootstrap über Stichtage (2.000) **≥ 95 %** über null; (2) **besser als die Zufallswelt** *gleiche Stichtage mit offener Phase, zufällige Coins derselben Klasse, gleicher Ausstieg* (200 Ziehungen, Rang ≥ 0,95); (3) **mindestens 20 Einstiege an mindestens 4 Stichtagen** |
| **Nicht entscheidbar** | wenn (3) fehlt. ⇒ Das Ergebnis steht als Beschreibung da, und E-b geht ins **Vorwärtsprotokoll** |
| Auskunft | E-a, E-c, A0, KL mit denselben Kennzahlen; E-b gegen E-a (bringt das Tor etwas?); je Klasse H/M/S; Jahre 2024/2025; Weglassprobe ohne die 5 größten Gewinner; Asymmetrie (realisiert ≥ ×2 gegen ≤ −50 %); X0 statt X2 |
| Selbsttest | (a) **Zufalls-Tor**: dieselbe Zahl offener Stichtage zufällig verteilt, 100 Welten → Fehlalarm ≤ 5 %; (b) **gepflanzt**: nur Einstiege mit späterem Ertrag über BTC → muss tragen |
| Mehrfachtesten | **eine** Haupt-Hypothese; alle anderen Arme sind Auskunft |

### 29.3 Was aus jedem Ergebnis folgt (vorab)

| Ergebnis | Folge für Spot und die Mail |
|---|---|
| **trägt** | Aus der Watchlist wird ein **Einstiegssignal je Coin**: *„Eintritt ins oberste Fünftel bei offener Phase → Kauf; Marke X; Ausstieg über die Marke.“* Es kommt als **Ereignis-Mail**, sobald es eintritt, mit Größe nach deinen Startwerten. Die Monatsübersicht bleibt daneben |
| **nicht entscheidbar** (wahrscheinlich, 28 Fälle) | Die Monatsmail bekommt den Abschnitt **„Einstiegskandidaten“** mit dem Phasen-Tor als **Fakt** (*Phase offen / zu*) und den Eintritten ins Fünftel. Jeder E-b-Eintritt wird ab sofort **vorwärts protokolliert**; Prüfung, sobald 20 neue Fälle da sind |
| **trägt nicht** | Ein Altcoin-Einstieg gegen BTC ist **nicht belegt**. Die Handlung ist dann der **Kern** (Akkumulation, G1 §10 offen); die Mail bleibt Beobachtung mit Vorwärtsprotokoll |

⚠️ **Ehrliche Erwartung:**
- E3 war für Altcoins gegen BTC ein **durchgehend fallender** Markt (Korb der Klasse −45 %).
- Die Phase war nur an 15 % der Stichtage offen. Am wahrscheinlichsten ist **„nicht entscheidbar“**.
- Das Phasen-Tor ist trotzdem die richtige Spur. Die Vorgabe des Nutzers (*„massive Altseason möglich“*) ist genau die Lage, in der das Tor aufgeht. Für diesen Fall braucht es die Regel **fertig und protokolliert**, bevor er eintritt.

### 29.4 Ergebnis der Messung (08.10.2026, nach dem Plan §29.2)

⚠️ **ÜBERHOLT am 08.10. nachmittags (§30.1/§30.3):** Nach drei Datenkorrekturen an den Umlaufmengen hat E3 **34 Einstiege an 4 Stichtagen** (−23,9 % gegen BTC). Das vorab festgelegte Urteil ist damit **TRÄGT NICHT** statt *nicht entscheidbar*; die Folge ist praktisch dieselbe. Die Zahlen unten sind der Stand vor der Korrektur.

`ein_messung.py` → `.txt` (2 min, Kurse bis 20.09.2026). Gegenprobe `ein_messung_gegenprobe.py` **11/11**: Anzahlen, alle 186 E-b-Anker mit einer zweiten Umsetzung der Marke, Korb neu gemittelt, Erwartung der Zufallswelt analytisch, Kostenformel, Tor an 80 Stichtagen, X0.

**Teil 0 (R-R11):** B5 X2 mit dem alten Werkzeug `wl_messung.b5` genau reproduziert: E2 **+31,8 %**, E3 **−4,0 %**. Die Marke dieser Messung liefert an **4.001 von 4.001** B5-Käufen denselben Ausstiegstag wie `a2_messung.ausstieg('X2')`.

**Haupt-Hypothese E-b** (Eintritt ins Fünftel bei Altseason-Breite ≥ 50 %, Ausstieg X2, gegen BTC):

| | E2 (Wahl) | E3 (Bestätigung) |
|---|---|---|
| Einstiege / Stichtage | 143 / 11 | **28 / 3** (01.02.2024, 01.03.2024, 01.12.2024) |
| Korb gegen BTC (Median der Körbe) | +21,7 % (+3,0 %) | **−28,6 %** (−31,1 %) |
| Anteil > BTC | 43 % | **0 %** |
| Bootstrap · Rang gegen Zufallswelt | 0,87 · **0,66** | 0,00 · 0,03 |
| Zufallswelt-Erwartung (H4) | +20,4 % | −17,8 % |
| netto (Coin 1,25 %, BTC 0,4 % je Seite wie B5) | +19,7 % | −29,8 % |
| X0 (12 Monate halten) statt X2 | −5,5 % | −54,3 % |

⇒ **URTEIL nach Plan: NICHT ENTSCHEIDBAR** — Bedingung (3) fehlt (3 Stichtage statt ≥ 4).

**Was die Zahlen beschreiben (kein Test, nur Beschreibung):**
1. **In E3 schlug kein einziger E-b-Einstieg BTC.** Alle 28 lagen in den drei kurzen Öffnungen 2024 und waren schlechter als zufällige Coins derselben Klasse an denselben Tagen (−28,6 % gegen −17,8 %).
2. **In E2 kommt der Vorteil aus dem ZEITPUNKT, nicht aus der Auswahl:**
   - Zufällige Coins der Klasse an denselben offenen Tagen erreichen +20,4 %, E-b +21,7 % (Rang 0,66).
   - Die Phase wirkt, die Watchlist-Auswahl innerhalb der Phase bringt nichts Messbares.
3. **Getragen von 2021:**
   - 2021: +38,3 % (116 Einstiege); 2022: −14,2 %; Jänner 2024: −39,0 %.
   - Ohne die 5 größten Gewinner (ANKR, DOGE, NKN, DENT, CTXC) bleiben +6,4 %.
4. **Die Führung trägt wieder den größten Teil:** X2 statt Halten bringt bei E-b +27 Pp (E2) und +26 Pp (E3), wie in B5.
5. Die anderen Arme liegen in E3 alle unter BTC (KL −17,5 %, A0 −12,5 %, E-a −10,7 %, E-c −14,0 %). Eintritt (E-a) und Relativstärke (E-c) bringen gegenüber A0 auch in E2 nichts.

**Selbsttest:**
- (b) gepflanzt: **erkannt**.
- (a) Zufalls-Tor: **Fehlalarm 22 %**, also NICHT bestanden. Ursache (Gegenprobe H7): Bei 3 Stichtagen und Blöcken zu 3 ist jede Bootstrap-Ziehung die volle Reihe, der Bootstrap kann dann nur 0 oder 1 sein.
- ⇒ Die Anlage gilt bei dieser Fallzahl nicht. Das stützt das Urteil „nicht entscheidbar“, statt es zu schwächen.

Abweichung vom Plan, offen ausgewiesen: Netto wurde mit den B5-Kosten gerechnet (Coin 1,25 %, BTC 0,4 % je Seite) statt mit pauschal 1 %. Es ist nur Auskunft und ändert kein Urteil.

### 29.5 Eichung der Prüfanlage — Mindestzahl Stichtage (nachträglich, kein Ergebnis zu E-b)

`ein_selbsttest_stichtage.py` → `.txt`. Gemessen wird der Fehlalarm des Zufalls-Tors (Bedingungen 1+2) nach der Zahl offener Stichtage, 100 Welten je Zeile:

| offene Stichtage | 3 | 4 | 6 | 8 | 12 | 16 |
|---|---|---|---|---|---|---|
| E2 | 4 % | 4 % | 1 % | 1 % | 0 % | 0 % |
| E3 | **17 %** | **7 %** | 2 % | 0 % | 0 % | 0 % |

⇒ **Die Anlage hält ihr Soll (≤ 5 %) erst ab 6 offenen Stichtagen.** Das vorab gesetzte Kriterium (3) mit ≥ 4 Stichtagen war zu locker; hier hätte es nicht gegriffen, weil E3 nur 3 hatte.

**Korrektur für alles Folgende** (Vorwärtsprotokoll, Teil B): **mindestens 20 Einstiege an mindestens 6 offenen Stichtagen.** Das ersetzt *„sobald 20 neue Fälle da sind“* in §29.3.

⚠️ **Was das zeitlich heißt:** Die Phase war in E2 an 30 %, in E3 an 15 % der Monate offen. Sechs offene Stichtage dauern im Mittel **1½ bis 3 Jahre**. Kommt die Altseason wirklich, sind sie in wenigen Monaten erreicht, weil die Öffnungen zusammenhängen (2021).

### 29.6 Zwischenfazit zum Ziel und Folge (Folge vorab §29.3: „nicht entscheidbar“)

| Frage | Antwort |
|---|---|
| Gibt es eine belegte Einstiegsregel je Coin, die BTC schlägt? | **Nein.** Nicht entscheidbar; was beschrieben wird, spricht in E3 eher **dagegen** |
| Was wirkt? | Die **Phase** (Zeitpunkt) und die **Führung** (X2). Die Auswahl innerhalb der Phase wirkt nicht messbar |
| Was folgt (vorab festgelegt)? | Die Monatsmail bekommt den Abschnitt **„Einstiegskandidaten“**: die Phase als **Fakt** (offen/zu, Breite in %) und die Eintritte ins Fünftel. Jeder E-b-Eintritt wird **vorwärts protokolliert**, Prüfung bei ≥ 20 Einstiegen an ≥ 6 offenen Stichtagen (§29.5) |
| Was folgt **nicht**? | Kein Einstiegssignal je Coin, keine Ereignis-Mail „Kauf“, keine Größe |
| Was gewinnt das Ziel? | Die ehrliche Grenze: **Mit den vorhandenen Daten ist ein Altcoin-Einstieg gegen BTC nicht belegbar.** Der greifbare Hebel im Spot ist die **Führung je Bestand** (B5, hier wieder +26 Pp in E3), und die Phase als Fakt in der Mail |

⚠️ **Der Zufallswelt-Befund ist neu und wichtig für O28:** Bei offener Phase brachte ein *beliebiger* Coin der Klasse gleich viel wie die Watchlist-Auswahl. Die Rangliste ist damit keine **Kauf**-Auswahl, sondern bleibt, was §25.6 gemessen hat: die Ordnung **innerhalb** der Klasse über alle Stichtage (Fortbestand, Gelegenheit).

### 29.7 Teil B — Führung und Ausstieg JE BESTAND (Nutzer 08.10.2026, eingeplant, Messplan folgt)

Nutzer 08.10.: *„Der optimale Einstieg je Asset ist nur ein Teil des Paketes. Analog Hebel brauchen wir je Bestand eine Führung bzw. optimalen Ausstieg. Wie du richtig angemerkt hast, sind diese Anstiege meist nicht dauerhaft.“*

**Bestehendes Schema (nicht neu erfinden):**
- S-B *Bestand und Ausstieg* (§2);
- M-5 in der Reihenfolge S-c;
- O14 Spot-Positionsführung und O19 Stop-Nachzieh-Sammelmail (Plan);
- `Bestandsaufnahme_Positionsfuehrung_26_08.md` (holdings tragen weder Stop noch These);
- B5 §21.6 (X0/X1/X2/X7).

Teil B **ersetzt** den Altbestand der Trailing-Regel vom 04.08. (+1,0 R / 1,0 R).

**Was schon gemessen ist:**

| | |
|---|---|
| X2 (Nachlauf −35 % / Notbremse −50 %) | E3-Korb −4 % statt −42 %, kein Absturz ≤ −70 % mehr; E2 Bootstrap 0,81 → *knapp nein* (§21.6) |
| hier bei E-b | +27 Pp (E2) / +26 Pp (E3) gegen Halten |
| Ausstieg | 98–100 % über die Marke, Median 38–68 T (§29.1) — Anstiege halten selten |
| X1 gestaffelt | E3 +42 Pp gegen Halten, E2 schwächer als Halten |

**Fragen für den Messplan** (Voranalyse vor dem Plan, dann Nutzer-Ja):

| # | Frage | warum |
|---|---|---|
| B-1 | **Bezugspunkt für Bestände, die nicht über das System gekauft wurden:** Kaufdatum und Einstand aus dem Bestand (Importer), Hoch seit Kauf aus den Kursen in Prod | Der Bestand ist älter als jede Regel. *Hoch seit Kauf* gilt dort ab dem echten Kauf, nicht ab heute |
| B-2 | **Nachlaufweite gemessen statt gesetzt:** Dosis-Wirkung über mehrere Weiten, je Klasse H/M/S oder in Schwankungseinheiten; Regel vorab | −35 % stammt aus dem ersten Wurf. Eine Smallcap schwankt anders als LINK |
| B-3 | **Zielgröße zweifach:** gegen **Halten** (schützt die Führung?) und gegen **BTC** (lohnt der Bestand überhaupt?) | Die Führung kann gegen Halten tragen und gegen BTC trotzdem verlieren (§29.4) |
| B-4 | **Teilverkauf** (X1) gegen ganz | E3 stark, E2 schwach: zweiseitig planen (Regel *Messplan zweiseitig*) |
| B-5 | **Phase zu** als Ausstiegsgrund (Breite fällt unter 50 %) | Es wirkt die Phase, nicht die Auswahl (§29.4) |
| B-6 | **Wohin nach dem Ausstieg?** Bargeld oder Kern | Sonst ist der Ausstieg ein Verlust gegen BTC im Aufschwung |
| B-7 | ⚠️ **Widerspruch zur Altregel *Spot hat keinen Stop*** (`verkaufsrechnung.py:27`) | X2 ist ein Nachlauf-Stop. Die Messung entscheidet; die Altregel wird abgelöst oder bestätigt, nicht stillschweigend übergangen |
| B-8 | **Datenquellen-Inventar und Abdeckung am NB** je Bestand (auch außerhalb Binance: KAS, MORPHO, BRETT, SUPRA, MON, CANTON, ASTER) | Regel *vor jedem Bau Abdeckung am NB nachweisen* |
| B-9 | **Mail:** *Marke gerissen* je Bestand als Ereignis-Mail, mit dem **gemessenen** Effekt als Begründung | Regel 4: Der Bruch der Marke ist ein Fakt. Begründung ist erst die Messung, dass Führen besser ist als Halten |

**Reihenfolge:** Voranalyse B-1 bis B-9 (Datenlage, Altregel, Bestand am NB) → Messplan vorab → Messung am Desktop → Zwischenfazit → Bau erst nach Abstimmung (T-2: nach der Hebel-Freigabe).


## 30. Situationsbewertung 2024 bis heute, Datenkorrekturen und Voranalyse Teil B (08.10.2026)

Nutzer 08.10.:
- *„Davor müssen wir die Situation bewerten. Der Markt 2021 als Maßstab war schon immer problematisch – eigentlich muss das System an die aktuellen Gegebenheiten 2024 bis heute angepasst werden, wir haben nur diese Daten.“*
- *„Der gesamte Altcoinmarkt ist in einem Abstiegstrend. Zwischen den BTC-Anstiegen können einige Altcoins auch ausbrechen. Unabhängig davon ist die Annahme weiterhin, dass in bzw. vor positiven Phasen der Altcoins eine Altseason erforderlich ist, wobei nicht alles steigen wird, sondern wir unsere Diamanten identifizieren müssen.“*
- *„Sauber auf Fehler oder Optimierung prüfen und gegenprüfen – das Thema ist komplex aufgrund der Rahmenbedingungen und der zeitlichen Faktoren.“*

⚠️ **Selbstkorrektur:** Die Regel *Messfokus ab 2023/2024* (Urteil ab 2024, Training ab 2023, Älteres nur Auskunft) gilt seit 29.09. Der Spot-Strang hat sie verletzt:
- E2 (2021 bis Jänner 2024) war die **Wahl**-Epoche für die Watchlist-Kombination (§25), für B5 (§21.6) und für O31 (§29).
- Getestet wurde zwar auf E3, gewählt aber auf dem Markt von 2021.
- Ab hier gilt die Regel auch im Spot (§30.6).

### 30.1 Prüfung auf Fehler — fünf Funde, alle behoben und in ihrer Wirkung gemessen

| # | Fund | Wirkung (gemessen) | Behebung |
|---|---|---|---|
| 1 | **Bündelfaktor fehlte** in `mk_messung.umlauf` (Befund 2.501-buendelpaare: 1000SATS, 1MBABYDOGE, 1000CHEEMS, 1000CAT handeln Bündel, die Quellen führen Einzeltoken) → Marktwert bis 10⁶ zu hoch, 1MBABYDOGE ab 2025 auf Rang 1 | E1/E2 unberührt (erst ab 2024 gelistet); E3 **1,4 %** der Klassen; Breite am 01.09.2025 0,46 → 0,50 (Tor geht auf) | Stufe 2: Menge / `hole_umlaufmenge_cg.vervielfacher` (eine Stelle, aus dem Namen) — `mk_buendel_wirkung.py` |
| 2 | **CoinMetrics-Ausreißer:** XVG ×100, KNC ×0,054, GNO ×3,8 gegen CoinGecko (XVG mit 11 Mrd Marktwert unter den Top 15) | mit Fund 3 zusammen: E2 **0,36 %**, E3 **1,9 %** der Klassen | Stufe 3: CoinMetrics nur, wenn letzter Wert / CoinGecko heute in [1/3, 3] — `mk_umlauf_pruefung.py` U1 |
| 3 | **Umlauf von HEUTE** für die Vergangenheit (342 von 384 Coins am 01.06.2025) — ein Vorgriff: Coins mit späterer Ausgabe neuer Token stehen historisch zu hoch | ab 10/2025 mit echter Historie gemessen: **3,5 %** der Klassen, Breite Juni 2026 0,46 → 0,50; für 2024 größer (U3: Umlauf wächst im Median +4,6 %/Jahr, 14 % der Coins > +50 %) | Stufe 3: CoinGecko-Historie zu t (`umlaufmenge_cg.db`, ab 21.09.2025) vor allem anderen. ⚠️ **Vor 21.09.2025 bleibt der Vorgriff** — keine freie ältere Historie |
| 4 | Lagebild L5: Führung über 365 T, Hoch über 180 T (verschiedene Fenster) | Anteil „gehalten“ verzerrt | vor der Auswertung angeglichen (180 T beide) |
| 5 | Lagebild L1 endete im März 2026 (180-T-Fenster der Ausbrüche mitbenutzt) | die letzten 5 Monate fehlten | L1 bis 08/2026 (30-T-Fenster genügt) |

**Wirkung auf registrierte Ergebnisse** (alles neu gerechnet, Gegenproben 52/52, 11/11, 55/55):

| | vorher | nach Stufe 3 | |
|---|---|---|---|
| Watchlist §25.6 E3 (oberes Fünftel, Saldo, Rang) | +14,4 Pp, 1,000 | **+13,9 Pp, 1,000**; Dosis −16,4 / −6,3 / +3,4 / +4,9 / +13,9; 2024 +20,4, 2025 +5,9 | **robust** |
| Breite offen in E3 | 15 % der Stichtage | **20 %** | |
| O31 E-b in E3 | 28 an 3 Stichtagen, −28,6 %, *nicht entscheidbar* | **34 an 4 Stichtagen, −23,9 %, 3 % > BTC, Zufallsrang 0,29 → TRÄGT NICHT** | §30.3 |
| Eichung (Fehlalarm bei k Stichtagen, E3) | 17 / 7 / 2 % bei 3 / 4 / 6 | **29 / 11 / 0 %** | Mindestzahl **6** bleibt |

### 30.2 Lagebild 2023 bis heute (`lage_e3.py` → `.txt`, Gegenprobe `lage_e3_gegenprobe.py` **55/55**) — reine Beschreibung

Grundgesamtheit wie die Watchlist (Marktwert-Klassen, eingestellte Coins eingeschlossen, ohne die Kernwerte BTC, ETH, SOL). 2023 ist Trainingsjahr, Urteil ab 2024.

**L1 Markt** (Top 100 nach Marktwert, 30-T-Ertrag gegen BTC je Monat, verkettet):

| Halbjahr | BTC | Breite offen | Altindex gleichgewichtet | marktwertgewichtet |
|---|---|---|---|---|
| 2023-H1 | +72 % | 0 von 6 | −36 % | −36 % |
| 2023-H2 | +34 % | 0 von 6 | +11 % | +9 % |
| 2024-H1 | +43 % | 3 von 6 | −39 % | −35 % |
| 2024-H2 | +53 % | 1 von 6 | −11 % | +21 % |
| 2025-H1 | +9 % | 0 von 6 | −59 % | −35 % |
| 2025-H2 | −16 % | 2 von 6 | −22 % | +10 % |
| 2026-H1 | −26 % | 1 von 6 | −15 % | −11 % |
| 2026 Jul–Aug | +31 % | 0 von 2 | −13 % | −5 % |
| **ab 2024** | **+94 %** | **7 von 32** | **−87 %** | **−52 %** |

Dazu ETH/BTC −41 %, SOL/BTC −47 % (Kern, Auskunft).

**L2 Ausbrüche** („Diamant“ = Coin verdoppelt sich **gegen BTC** binnen 180 T):

| | 2023 (Training) | ab 2024 |
|---|---|---|
| Quote je Coin und Monat | 13,9 % | **8,1 %** (H 6,6 · M 6,6 · S 8,8 %) |
| verschiedene Coins | 156 | **238** |
| Hoch erreicht nach (Median) | 113 T | **85 T** |
| nach 180 T noch ≥ ×2 | 19–30 % | **14–20 %** |
| Rückgabe vom Hoch (Median) | 41–57 % | **55–62 %** |
| junge Coins (< 1 Jahr Kurs) | | Quote 10,1 % gegen 7,8 %; 20 % der Ausbrecher |

Größte seit 2024: DEXE und ZEC ×24, TUT ×21, SYN ×15, BNX ×13, PEPE ×11, OM ×11.

**L3 Lage am Stichtag → Ausbruchsquote ab 2024:**

| | Stichtage | Quote | Median Ende gegen BTC |
|---|---|---|---|
| BTC 90 T fällt, Breite zu | 10 | 9,3 % | −32 % |
| BTC 90 T steigt, Breite offen | 6 | 8,2 % | **−50 %** |
| BTC 90 T steigt, Breite zu | 11 | 7,1 % | −44 % |
| Rückschau: BTC im Fenster < −10 % / ±10 % / > +10 % | 9 / 3 / 15 | 8,6 / 5,1 / 8,4 % | |

**L4 Waren die Ausbrecher vorab in der Watchlist?**

| | Quote im Fünftel | außerhalb | Lift |
|---|---|---|---|
| 2023 | 9,6 % | 15,0 % | 0,64 |
| **ab 2024** | 8,1 % | 8,2 % | **0,99** (H 9,2/5,8 · M 8,8/6,1 · S 7,7/9,0) |

⚠️ **Kein Widerspruch zu §25.6.** Die Watchlist wurde auf *absolute* Verdopplung binnen 365 T gegen *Absturz* gemessen (Saldo R2 − L). Hier geht es um *Verdopplung gegen BTC* binnen 180 T. Die Watchlist ordnet **Fortbestand** (weniger Absturz), nicht **Ausbruch**.

**L5 Was hält die Führung X2 (180 T, gegen BTC)?**

| ab 2024 | n | X2 Median / Mittel | > BTC | Halten 180 T Median / Mittel | Vielfaches vom Hoch gehalten |
|---|---|---|---|---|---|
| Ausbrecher | 828 | **+39 % / +58 %** | 73 % | +7 % / +44 % | 0,57 |
| übrige | 9.333 | −25 % / −22 % | 10 % | −43 % / −41 % | 0,65 |
| **alle** | 10.161 | **−24 % / −16 %** | **15 %** | −41 % / −34 % | 0,64 |

### 30.3 O31 nach der Korrektur — formales Urteil und Bewertung

- **Vorab-Regel §29.2:** ≥ 20 Einstiege an ≥ 4 Stichtagen sind jetzt erfüllt (34 an 4). Korb −23,9 % gegen BTC, Bootstrap 0,00 → **TRÄGT NICHT**.
- **Eichung §29.5:** Bei 4 Stichtagen liegt der Fehlalarm bei 11 %. Das schwächt nur ein *positives* Urteil. Ein negatives an 4 Stichtagen hat wenig Trennschärfe; einen kleinen echten Vorteil könnte es übersehen.
- **Bewertung:** *Nicht bestätigt, und in allem Beschriebenen negativ* (E3 3 % > BTC, in E2 nur Zeitpunkt statt Auswahl, 2021 trägt alles).
- **Folge:** Die Folgen „trägt nicht“ und „nicht entscheidbar“ (§29.3) fallen praktisch zusammen: **kein Kaufsignal**, Phase als Fakt in der Mail, Vorwärtsprotokoll bis ≥ 20 Einstiege an ≥ 6 offenen Stichtagen.

### 30.4 Bewertung der Annahmen des Nutzers gegen die Daten 2024 bis heute

| Annahme | Daten ab 2024 | Bewertung |
|---|---|---|
| Der Altcoin-Markt ist im **Abstiegstrend** | Altindex gegen BTC −87 % gleichgewichtet, −52 % marktwertgewichtet; ETH −41 %, SOL −47 % | **bestätigt — stärker als gedacht**, bei Smallcaps am stärksten |
| Zwischen BTC-Anstiegen **brechen einige aus** | 8,1 % je Coin und Monat, 238 Coins | **bestätigt** — aber **unabhängig von der BTC-Lage** (7–9 % in jeder Lage), und **selten dauerhaft** (nach 180 T noch 14–20 %, Rückgabe 55–62 %) |
| Es braucht eine **positive Phase / Altseason** | Breite nur an 7 von 32 Stichtagen offen, immer kurz; Käufe bei offener Phase endeten **schlechter** (−50 %) | **mit unseren Daten nicht prüfbar**: Seit 2024 gab es keine Altseason. Die Annahme ist weder belegt noch widerlegt; die kurzen Öffnungen waren Strohfeuer |
| Wir müssen die **Diamanten identifizieren** | Watchlist Lift 0,99; Lage, Phase, Eintritt, Relativstärke trennen nicht | **offen — bisher ohne Werkzeug.** Was wir haben, ordnet Fortbestand, nicht Ausbruch |
| (ergänzt) Die **Führung** hilft | Ausbrecher +39 % statt +7 % (Median), alle −24 % statt −41 % | **bestätigt** — sie halbiert den Verlust. Gegen BTC bleibt ein Altcoin-Kauf ohne Erkennung trotzdem im Minus (15 % > BTC) |

⇒ **Das Gesamtbild 2024 bis heute:**
- Ein Altcoin-Kauf schlägt BTC nur, wenn man einen **Ausbrecher** erwischt (8 % je Monat) **und** ihn führt.
- Die Führung haben wir, gemessen.
- Die Erkennung haben wir nicht.
- Ohne Erkennung bleibt der Erwartungswert gegen BTC klar negativ, mit Führung halb so schlimm.

### 30.5 Zeitliche Faktoren — was die Fenster an Daten kosten

| Fenster | letzter auswertbarer Stichtag | Monate ab 2024 |
|---|---|---|
| 30 T (Markt) | 08/2026 | 32 |
| 180 T (Ausbruch, Führung) | 03/2026 | 27 |
| 365 T (§25, O31) | 09/2025 | 21 |

⇒ Je länger das Fenster, desto weniger der ohnehin knappen Jahre 2024+.
- **Teil B misst deshalb mit höchstens 180 T.** Die Haltedauer bei Ausstieg über die Marke liegt im Median bei 34–85 T, das passt.
- **Anker täglich statt monatlich**, gebündelt nach Monat für den Bootstrap. Damit kommen mehr Fälle zusammen, ohne die Abhängigkeit zu verstecken.
- **Neue Monate sind der einzige Weg zu mehr Fallzahl.** Jede Regel geht ab Bau ins Vorwärtsprotokoll.

### 30.6 Methodische Folgen für den Spot-Strang (ab sofort)

| | bisher | ab jetzt |
|---|---|---|
| Wahl einer Regel / Schwelle | E2 (2021–01/2024) | **2023** (Training) |
| Urteil | E3 | **ab 2024** — und weil diese Jahre schon beschrieben sind: neue Hypothesen auf 2024+ nur als **Beschreibung**, Test **vorwärts** (Regel *Hypothesen nicht starr*) |
| 2021/2022 | Wahl-Epoche | nur Auskunft, gekennzeichnet |
| Watchlist-Kombination | auf E2 gewählt | **bleibt**, denn ihr E3-Test ist echt außerhalb der Wahl und hält nach Korrektur (+13,9 Pp). Eine Neuwahl auf 2023 wäre Fassung n+1 und bräuchte Vorwärtsdaten |
| Umlauf | heute | Stufe 3 (Historie, Riegel); der Vorgriff vor 21.09.2025 steht als **Grenze** in jedem Ergebnis |

### 30.7 Voranalyse Teil B — Führung und Ausstieg je Bestand (Fragen aus §29.7, mit Ist-Stand)

**Bestand am NB** (Diagnose 08.10. 08:31):
- **46** Positionen mit Menge, **44** mit Einstand (`holdings.avg_buy_price_eur`, gleitender Durchschnitt aus den Bitpanda-Käufen), **24** in der Binance-Kursbasis.
- Außerhalb liegen vor allem Aktien und ETFs (3QSS, CEBS, OD7…, nicht Teil des Krypto-Spots) und EURCV (Stablecoin).
- An Krypto liegen außerhalb ASTER, CANTON, CT, MON, XDC; BW, ROL, VSN und VST sind zu klären. Kurse dazu in Prod (`price_history_ohlc`), am NB nachzuweisen (B-8).

| # | Frage | Ist-Stand (geprüft 08.10.) | für den Messplan |
|---|---|---|---|
| B-1 | Bezugspunkt *Hoch seit Kauf* | **Kein Kaufdatum abgelegt.** `holdings` trägt nur Menge und Einstand. Die Buchungen liest `importer/bitpanda_bestand.py` bei jedem Abgleich über die Schnittstelle, legt sie aber nicht ab. Der Export vom 03.08. hat **3.463 Käufe mit Datum und Preis** (89 Coins, ab 13.09.2024) | Messung braucht es nicht (Marktdaten). **Betrieb braucht eine Kaufablage am NB** (kostenfrei, eigene Schnittstelle) |
| B-2 | Nachlaufweite gemessen | X2 (−35 % / −50 %) stammt aus dem ersten Wurf, gewählt auf E2 | Dosis-Wirkung über mehrere Weiten, zusätzlich in Schwankungseinheiten; **Wahl auf 2023, Urteil ab 2024**, Regel vorab, zweiseitig |
| B-3 | Zielgröße | L5: Führung schlägt Halten deutlich, gegen BTC bleibt sie negativ | **drei** Bezüge ausweisen: gegen Halten (schützt die Führung?), gegen BTC (lohnt der Altcoin?), gegen Bargeld (absolut) |
| B-4 | Teilverkauf | X1 in E3 stark, in E2 schwach | Variante im selben Plan, zweiseitig |
| B-5 | *Phase zu* als Ausstieg | Die Phase war seit 2024 nur an 7 von 32 Stichtagen offen | nur Auskunft. Als Regel greift sie zu selten |
| B-6 | Wohin nach dem Ausstieg | — | Bargeld oder BTC; beides ausweisen |
| B-7 | Altregel *Spot hat keinen Stop* | `agent/verkaufsrechnung.py`: *beim Spot ist die Positionsgröße die einzige Risikosteuerung* (Nutzerangabe 14.08.). Der `ausstiegs_job` zieht Stops **je Signal** nach (O19); `agent/positionsfuehrung.py` beschreibt **eine Position je Symbol** (27.08.) | Die Messung entscheidet. Der Bau setzt auf `positionsfuehrung` auf, nicht auf den Signalweg |
| B-8 | Abdeckung am NB | 24 von ~30 Krypto-Beständen in der Binance-Kursbasis; die übrigen in Prod | vor dem Bau am NB nachweisen (Teilexport) |
| B-9 | Mail | — | *Marke gerissen* je Bestand, Begründung = gemessener Effekt |
| **B-10** (neu) | **Einstieg in die Führung mitten in einer Position** | Viele Bestände liegen tief unter Einstand. Mit *Hoch seit Kauf* wäre die Marke bei vielen **schon gerissen**, sobald die Führung startet | Der Messplan muss den echten Fall messen: Führung **beginnt an einem beliebigen Tag** einer laufenden Position, nicht nur am Kauftag. Er braucht eine Regel für den Start (z. B. *Hoch ab Start* gegen *Hoch seit Kauf*) |
| **B-11** (neu) | **Zeitfenster** | §30.5 | höchstens 180 T, Anker täglich, Bootstrap nach Monat, 2023 Wahl / ab 2024 Urteil |

### 30.8 Zwischenfazit zum Ziel

| | |
|---|---|
| **Ziel** | Spot: Einstieg je Asset und Führung je Bestand, gemessen gegen BTC |
| **Stand** | Einstieg: *nicht belegt* (O31). Führung: *wirkt deutlich* (L5, B5). Erkennung der Diamanten: *kein Werkzeug* (L4) |
| **Test oder Betrieb** | alles Desktop, nur lesend; nichts am NB geändert |
| **Was folgt** | Teil B Messplan (B-1 bis B-11) zur Abstimmung. Die Erkennung von Ausbrüchen ist eine **eigene** Frage (Teil C), siehe die Punkte zur Abstimmung |
| **Was nicht folgt** | kein Kaufsignal; keine Aussage, dass eine Altseason kommt oder nicht kommt |

### 30.9 Zwei-Rollen-Modell für Spot (Nutzer 08.10.2026: *„ja finde ich nicht schlecht“*, grundsätzlich Ja mit Vorbehalt; E-86)

Nutzer 08.10.:
- *„SPOT ist ein großes Thema – 1. optimaler Einstieg für neue oder bestehende Assets und Positionen (langfristig und selten Altrally/Season, kurzfristig Einzelausbrüche, bestimmte Trends).“*
- *„2. Positionsführung für den Bestand erforderlich; ob die einzelnen Käufe und Verkäufe hier noch relevant sind, ist zu prüfen, u. U. erst bei den neuen Assets.“*
- *„3. Ausstieg ähnlich komplex wie Einstieg: lange halten bis zur möglichen Gewinnschwelle (Rally oder Season), kurze starke Anstiege und Gewinnmitnahmen.“*

**Grundsatz:** Zwei Horizonte, zwei Rollen. Die Rolle wird **beim Kauf** festgelegt und **nicht nachträglich gewechselt**. Sonst wird ein Kurzfrist-Verlust zur „Langfrist-Anlage“ umgedeutet, oder eine Season-Option fliegt am Nachlauf heraus, bevor die Season kommt.

| | **Rolle L — Season-Option** | **Rolle K — Ausbruch** |
|---|---|---|
| Wette | eine Altseason kommt, und dieser Coin überlebt bis dahin | dieser Coin läuft jetzt, für Wochen |
| Einstieg | Tranchen, billig, kein Takt-Signal; Auswahl über **Fortbestand** (Watchlist §25.6) | nur mit Erkennung (**Teil C**, offen) |
| Führung | **kein Nachlauf-Stop.** Das Risiko steuert die Größe; die Altregel *Spot ohne Stop* gilt hier | **Marke** (Nachlauf), gemessen wirksam (§30.2 L5) |
| Ausstieg | gestaffelte Mitnahme bei Vielfachen (X1), Rest in der Season | Marke gerissen → raus |
| Größe | kleines, festes Budget, das jahrelang hinter BTC liegen darf | je Handel begrenzt |
| messbar | Fortbestand und Staffel ja; den **Season-Zeitpunkt nicht** (seit 2024 keine Season) | Führung ja (Teil B); Einstieg ab Teil C, belegbar nur vorwärts |

**Altbestand:**
- Auch der Altbestand fällt in die Rollen. Das System schlägt **je Coin** eine Rolle vor, mit Begründung; **der Nutzer entscheidet**.
- Dazu kommt eine dritte Möglichkeit, nur für den Altbestand: **„passt in keine Rolle → geplanter Abbau nach Regel“**, etwa bei schlechtem Fortbestand und ohne laufenden Ausbruch.
- Die Führung startet an einem **festen Starttag** mit *Hoch ab Start*.
- Einstand und alte Einzelkäufe dienen nur der Anzeige und der G/V, **nicht der Entscheidung** (Regel 4). Damit entfällt für den Altbestand die Kaufablage aus B-1. Erst bei neuen Positionen rechnet das System ab dem eigenen Kauf.
- **Erwartung:** Der Großteil wird L oder Abbau; K nur bei einem echten laufenden Ausbruch.

**Ausstieg „bis zur Gewinnschwelle“ — Bewertung:**
- Gewinnschwelle = Einstand ist dieselbe Denkfalle wie beim Einstieg (Regel 2 und 4).
- Statt dessen für L: Staffel bei Vielfachen.
- **Auskunft, die vorher gemessen wird:** Wie viele Positionen erreichten 2024+ ihren Einstand überhaupt wieder, und nach wie langer Zeit?

**Reihenfolge (ersetzt §30.7 Reihenfolge):**
1. Teil B Messplan **je Rolle**:
   - K: Nachlauf-Weite (Dosis-Wirkung), Teilverkauf.
   - L: Staffel, Rückkehr zum Einstand als Auskunft, Führung ab Start statt ab Kauf.
   - Wahl 2023, Urteil ab 2024, ≤ 180 T, wo möglich.
2. **Übersicht Altbestand je Coin:** Fortbestand-Rang, Abstand zum Hoch, läuft gerade ein Ausbruch, Abdeckung am NB, Rollen-Vorschlag in ganzen Sätzen → Nutzerentscheidung.
3. **Teil C** Ausbruch erkennen.

**Beim Nutzer bleiben:** Rollen-Zuteilung je Coin, Budget L gegen K, Freigaben.


## 31. Teil B — Führung und Ausstieg je Rolle: Vorprüfung und Messplan VOR der Messung (08.10.2026)

Nutzer 08.10.: *„Ja, Messplan vorbereiten, prüfen und gegenprüfen – eine Korrektur bitte, wenn das möglich und sinnvoll ist: Den Einstandspreis oder neue ATH werden nur ganz wenige Assets erreichen, hier benötigen wir ein anderes Kriterium. Was sagt der Experte?“*

### 31.1 Vorprüfung (Stufe 1) — wie oft wird welches Kriterium erreicht?

`fb_vorpruefung.py` → `.txt`, Gegenprobe `fb_vorpruefung_gegenprobe.py` **48/48**.

Grundgesamtheit wie die Watchlist (Umlauf Stufe 3), monatliche **Starttage** mit 365-T-Fenster. Der Starttag ist kein Kauf, sondern der Tag, an dem die Führung beginnt (Altbestand, §30.9). L-Kandidat = oberstes Fünftel der Watchlist (Fortbestand).

**A) Nutzeraussage, binnen 365 T wieder erreicht:**

| | n | Allzeithoch | Einstand-Stellvertreter 12 M / 6 M (nur Positionen im Minus) | Abstand zum Hoch am Start (Median) |
|---|---|---|---|---|
| 2023 alle / L-Kandidaten | 3.923 / 799 | 9,6 % / **0,9 %** | 52 % / 84 % · 57 % / 90 % | 91 % / 95 % |
| **ab 2024** alle / L-Kandidaten | 7.819 / 1.593 | **5,5 % / 1,1 %** | **37 % / 41 % · 42 % / 46 %** | 87 % / 95 % |

⇒ **Allzeithoch: Die Aussage ist klar bestätigt** (1–5 %).
⇒ **Einstand: Er hängt an der Tiefe.** Ein Kurs von vor 6–12 Monaten kam ab 2024 bei rund 40 % der Verlustpositionen binnen eines Jahres zurück. Wer nahe am Hoch gekauft hat, ist im Fall *Allzeithoch* (1–5 %).

⚠️ **Korrektur vor der Auswertung:** Der Stellvertreter galt anfangs auch dann, wenn er *unter* dem Start lag. Am ersten Tag galt er dann schon als „erreicht“, und das ergab 64 %. Jetzt zählen nur Positionen im Minus (G3).

**B) Die Kandidaten, nur Wahl-Epoche 2023** (Anteil erreicht · Tage bis dahin; L-Kandidaten; H / M / S):

| Kriterium | alle | L-Kandidaten | H / M / S |
|---|---|---|---|
| Z1 ×1,5 ab Start | 79 % · 113 T | 85 % | 76 / 75 / 82 % |
| Z1 ×2 | 59 % · 153 T | 65 % | 57 / 53 / 63 % |
| Z1 ×3 | 31 % · 184 T | 30 % | 27 / 27 / 33 % |
| Z2 25 % des Absturzes zurück | 31 % · 150 T | **7,6 %** | 35 / 35 / 29 % |
| Z2 50 % | 18 % · 158 T | **1,8 %** | 8 / 26 / 15 % |
| Z3 +50 % gegen BTC ab Start | 37 % · 100 T | 35 % | 30 / 33 / 39 % |
| Z3 +100 % | 19 % · 123 T | 16 % | 11 / 17 / 22 % |
| Z4 1 Schwankungseinheit | 76 % · 102 T | 82 % | 79 / 69 / 79 % |
| Z4 2 | 51 % · 150 T | 57 % | 60 / 43 / 54 % |
| Z4 3 | 29 % · 162 T | 33 % | 39 / 23 / 32 % |

⇒ **Z2 fällt heraus**, bevor gemessen wird. Nach −95 % heißt *25 % zurück* etwa das Fünffache ab Start. Z2 hängt damit doch am Allzeithoch.
⇒ Erreichbar und damit messbar sind **Z1, Z3 und Z4**.

**C) Fallzahl ab 2024 (nur Anzahlen):**
- L: 1.593 Kandidaten an 21 Starttagen.
- K-Stellvertreter (siehe unten): 2.733 Einstiege in 27 Monaten, dazu 907 Einstiege 2023 in 12 Monaten.
- Beides liegt über der Mindestzahl ≥ 20 an ≥ 6 (§29.5).

### 31.2 Expertensicht: welches Kriterium statt Einstand und Allzeithoch

- **Einstand und Allzeithoch blicken zurück.** Der Markt kennt beide nicht, und als Ziel sind sie nach −90 % kaum erreichbar (Regel 2/4).
- **Ein Ausstiegskriterium misst die Bewegung ab dem Start.** Drei Formen bleiben:
  - Z1: **Vielfaches ab Start**, einfach, aber für jede Klasse gleich streng.
  - Z3: **Vorsprung gegen BTC ab Start**. Das ist die eigentliche Frage *lohnt der Altcoin?*.
  - Z4: **Schwankungseinheiten**. Sie machen LINK und eine Smallcap vergleichbar, analog zur absoluten Schwelle in ATR beim Hebel.
- **Welches davon trägt, ist eine Messung, keine Wahl.** Gewählt wird auf 2023, geurteilt ab 2024.

### 31.3 Messplan (vorab festgelegt; Rechnung `fb_messung.py`, Desktop, nur lesend)

| | Festlegung |
|---|---|
| Grundlage | Watchlist-Grundgesamtheit (Umlauf Stufe 3, eingestellte Coins eingeschlossen, ohne BTC/ETH/SOL); Kurse bis 20.09.2026; brutto (Regel 2), netto als Auskunft |
| Epochen | **Wahl 2023**, **Urteil ab 2024** (Regel *Messfokus*); 2021/2022 nur Auskunft |
| Mindestzahl | ≥ 20 Fälle an ≥ 6 Stichtagen bzw. Monaten (§29.5), sonst *nicht entscheidbar* |
| Mehrfachtesten | **je Rolle EINE Hypothese** (die auf 2023 gewählte); alle anderen Stufen nur Auskunft |

**Teil 0 (R-R11), beide Rollen:**
- Lagebild L5 nachrechnen (X2, 180 T, ab 2024): Ausbrecher Median +39,2 %, alle −23,9 % gegen BTC.
- B5 X2 (+31,8 % / −4,0 %) mit derselben Ausstiegsumsetzung.
- Eine Abweichung > 1 Pp **bricht ab**.

**Rolle L — Season-Option, kein Nachlauf:**

| | |
|---|---|
| Anker | monatliche Starttage, **L-Kandidaten** (oberstes Fünftel); alle Coins als Auskunft |
| Regel | **Teilmitnahme 50 %** am Tag nach dem ersten Erreichen des Kriteriums, Rest bis zum Fensterende (365 T); eingestellt → letzter Kurs |
| Kandidaten | Z1 ×1,5 / ×2 / ×3 · Z3 +50 / +100 % · Z4 1 / 2 / 3 σ (8 Stufen); dazu **X1 gestaffelt** (§21.6) als Vergleich |
| Zielgröße | Ergebnis der Regel **minus Halten** über dasselbe Fenster (schützt die Mitnahme?); dazu gegen BTC und absolut (Auskunft) |
| **Nullwelt** | **gleicher Coin, gleicher Anteil, Verkaufstag zufällig** aus der Verteilung der Auslösetage derselben Stufe (200). Damit misst die Probe den *Zeitpunkt aus dem Kriterium* und nicht nur „früher verkaufen“. Im fallenden Markt schlägt jeder frühe Verkauf das Halten |
| **Wahl auf 2023** | die Stufe mit dem größten Korb (Regel − Halten) **und** Rang gegen die Nullwelt ≥ 0,90; bei Gleichstand (± 1 Pp) die einfachere (Z1 vor Z3 vor Z4); erfüllt keine Stufe die Bedingung → **keine Wahl, L ohne Mitnahme-Regel** |
| **Trägt (ab 2024)** | (1) Korb > 0 und Block-Bootstrap über Starttage (2.000, Blöcke zu 3) ≥ 0,95; (2) Rang gegen die Nullwelt ≥ 0,95; (3) Mindestzahl |
| zweiseitig | liegt der Korb ab 2024 mit Bootstrap ≤ 0,05 **unter** Halten → *Mitnahme schadet*, wird ausgewiesen |

**Rolle K — Ausbruch, Marke:**

| | |
|---|---|
| Anker | **Stellvertreter-Einstieg**, bis Teil C einen echten liefert: erster Tag, an dem Coin/BTC ≥ 1,3 × sein 30-T-Tief liegt, danach 30 T Sperre je Coin; nur Coins der Grundgesamtheit im Monat; Kauf zum Schluss des Folgetags |
| Regel | **Nachlauf w** vom Hoch seit Kauf, Notbremse −50 % vom Kauf, Verkauf am Folgetag, höchstens 180 T |
| Kandidaten | w = 15 / 20 / 25 / 30 / 35 / 45 % · in Schwankungseinheiten w = k × σ30 × √30 mit k = 1 / 1,5 / 2 / 3 · Teilverkauf: ½ bei +50 %, Rest mit w = 35 % (11 Stufen) |
| Zielgröße | Ergebnis **minus Halten 180 T**; dazu gegen BTC (Auskunft) |
| **Nullwelt** | gleicher Coin, Verkauf an einem zufälligen Tag aus der Verteilung der Haltedauern derselben Stufe (200) |
| **Wahl auf 2023** | wie Rolle L (größter Korb, Rang ≥ 0,90, Gleichstand → feste Weite vor Schwankungseinheit vor Teilverkauf) |
| **Trägt (ab 2024)** | wie Rolle L; Bootstrap über **Monate** als Blöcke |
| zweiseitig | wie Rolle L |

**Auskunft (beide Rollen):**
- je Klasse H/M/S; Jahre 2024 / 2025 (/ 2026 bei K);
- Weglassprobe ohne die 5 größten Beiträge;
- Dosis-Wirkung über alle Stufen ab 2024, **erst nach** dem Urteil gedruckt;
- netto (Coin 1,25 %, BTC 0,4 % je Seite);
- Rückkehr zum Einstand (§31.1 A).

**Selbsttest (beide Rollen):**
- (a) **Zufalls-Kriterium:** Auslösung an zufälligen Tagen statt am Kriterium, 100 Welten → Fehlalarm ≤ 5 %.
- (b) **gepflanzt:** Auslösung am wahren Hoch des Fensters → muss tragen.
- Besteht (a) nicht → das Urteil gilt nicht.

### 31.4 Was aus jedem Ergebnis folgt (vorab)

| Ergebnis | Rolle L | Rolle K |
|---|---|---|
| **trägt** | Die gewählte Stufe wird zur **Mitnahme-Regel je L-Bestand**: *„Ziel erreicht → die Hälfte verkaufen“*, Begründung = gemessener Effekt gegen Halten und gegen den Zufall | Die gewählte Weite wird die **Marke für K-Positionen** (ersetzt die gesetzten −35 %) |
| **nicht entscheidbar** | Vorwärtsprotokoll der Auslösungen; Mail zeigt die Ziele als **Fakt** | Vorwärtsprotokoll; X2 bleibt Auskunft |
| **trägt nicht** | L **ohne** Mitnahme-Regel: nur Größe, Fortbestand und Season-Fakt (Breite). Die Season-Entscheidung bleibt beim Nutzer | Keine gemessene Weite. Die Marke X2 bleibt beschriebene Praxis (B5, L5), aber ohne Nachweis gegen den Zufall |
| **schadet** | ausdrücklich in die Mail: *Mitnahme bei diesem Ziel war schlechter als Halten* | entsprechend |

⚠️ **Ehrliche Erwartung, vorab:**
- 2023 war ein steigendes Jahr, ab 2024 fiel der Markt. Die Wahl auf 2023 kann daher **hohe** Ziele bevorzugen, die ab 2024 selten erreicht werden.
- Das ist der Preis der Regel *Wahl 2023 / Urteil ab 2024*. Die Dosis-Wirkung macht es sichtbar.
- Für K erwarte ich, dass die Führung trägt (L5).
- Für L ist es offen. Im fallenden Markt ist **jeder** Verkauf besser als Halten; erst die Nullwelt zeigt, ob das *Kriterium* den Zeitpunkt besser trifft als der Zufall.

### 31.5 Korrektur der Nullwelt Rolle L VOR der Messung (08.10.2026)

**Gefunden beim Ausarbeiten von `fb_messung.py`, vor dem ersten Lauf:** Die Nullwelt aus §31.3 (*gleicher Coin, Verkaufstag zufällig*) ist **trivial zu schlagen**. Der Auslösetag liegt per Bauart auf erhöhtem Kurs (das Ziel ist erreicht), ein zufälliger Tag desselben Coins im Schnitt darunter. Das ist ein Vorgriff in der Nullprobe selbst.

**Die richtige Frage:** Fällt ein Coin **nach** dem Auslösen stärker zurück als ein **beliebiger** Coin im selben Markt? Im fallenden Markt schlägt jeder Verkauf das Halten; die Nullwelt muss genau diesen Markteffekt abziehen.

**Haupt-Nullwelt Rolle L ab jetzt:** **zufällige L-Positionen desselben Starttags**, gleich viele wie ausgelöst, Verkaufstag aus der Verteilung der Auslösetage derselben Stufe (200). Die Form *gleicher Coin* läuft als Auskunft mit. Rolle K ist nicht betroffen: Der Ausstieg über die Marke liegt nach einem Rückgang, nicht auf einem ausgewählten Hoch. Dort bleibt die Nullwelt wie geplant.


### 31.6 Ergebnis der Messung Teil B (08.10.2026, nach §31.3/§31.5)

`fb_messung.py` → `.txt` (erster Lauf `fb_messung_lauf1.txt`), Gegenprobe `fb_messung_gegenprobe.py` **8/8**:
- L-Auslösung und d an 40 Ankern mit pandas neu;
- Körbe neu gemittelt;
- Wahlregel beider Rollen neu angewendet;
- K-Ausstieg an 40 Ankern mit zweiter Marke;
- K-Einstiege an 20 Stichproben;
- Reihenfolge Urteil vor Dosis.

**Teil 0 (R-R11):** genau reproduziert. Lagebild L5: +39,2 % / −23,9 %, an allen Ankern gleich. B5 X2: +31,8 / −4,0 %, Ausstiegstag gleich an 4.001 von 4.001.

**⚠️ Ein Fehler der Anlage, vom Selbsttest gefunden (erster Lauf):**
- Fehlalarm 13 % in Rolle L. Nach der Regel galt das Urteil damit **nicht**.
- Ursache: Die Nullwelt setzte einen Zufallstag hinter dem Ende eines eingestellten Coins auf den letzten Tag (d = 0). Der Zufall war dadurch schwächer als eine echte Regel, die nur zu Lebzeiten auslösen kann.
- **Behoben:** Zufallstage nur innerhalb der Lebensdauer, für beide Rollen und den K-Selbsttest gleich.
- Danach Fehlalarm **4 %** (L) und **0 %** (K). Das Urteil von L blieb gleich, K ebenso.
- Randfall (Gegenprobe F4): Löst die Marke am Tag 180 aus, wird am Tag 181 verkauft, wie im alten Werkzeug. Das betrifft 6 von 2.656 Fällen.

**Rolle L — Teilmitnahme 50 %:**

| | |
|---|---|
| Wahl 2023 | alle Stufen Rang ≥ 0,99; größter Korb **Z1 ×3** (+9,9 Pp) → gewählt |
| **Urteil ab 2024, Z1 ×3** | 146 Auslösungen an 21 Starttagen · Korb **+5,5 Pp** gegen Halten · Bootstrap 1,00 · Rang 1,00 → **TRÄGT** |
| Selbsttest | (a) Fehlalarm 4 % ✔ · (b) gepflanzt erkannt ✔ |
| je Klasse / Jahr | H +8,7 · M −3,2 · S +7,8 Pp · 2024 +8,9 · **2025 +1,0** Pp |
| Weglassprobe (5 Coins) | +3,4 Pp |
| gegen BTC (Median) | Regel −61,0 % · Halten −61,3 % |
| **Dosis ab 2024** (Auskunft) | ×1,5 **+15,2** · ×2 +12,3 · ×3 +5,5 · BTC +50 % +10,1 · +100 % +6,1 · 1 σ +12,9 · 2 σ +8,0 · 3 σ +3,5 — **alle Rang 1,00** |

**Rolle K — Nachlauf (Stellvertreter-Einstieg):**

| | |
|---|---|
| Wahl 2023 | jeder Nachlauf **schlechter** als Halten (w 15 % −28,9 Pp … w 45 % −4,2 Pp); 2023 stieg der Markt. Gewählt **k 3** (+0,4 Pp; Haltedauer im Median 180 T = praktisch nie ausgestiegen) |
| **Urteil ab 2024, k 3** | n 2.656 in 27 Monaten · Korb +3,4 Pp · Bootstrap 0,97 · **Rang 0,00** → **TRÄGT NICHT** |
| Selbsttest | (a) 0 % ✔ · (b) erkannt ✔ |
| **Dosis ab 2024** (Auskunft) | w 15 % **+31,2** (Rang 0,24, 10 T) · w 20 % +29,4 (0,11) · w 25 % +27,8 (0,18) · w 30 % +25,1 (0,04) · w 35 % +21,4 (0,00, 39 T) · w 45 % +14,2 (0,00) · k 1 … k 3 (0,00) · Teilverkauf +23,6 (0,15) |

### 31.7 Was das heißt — und was es an früheren Aussagen korrigiert

1. **Gewinnmitnahme nach starkem Anstieg hat echten Zeitwert (Rolle L).**
   - Wer nach einem ×3 ab Start die Hälfte verkauft, liegt besser als Halten und besser als der Zufall.
   - Starke Anstiege geben im Markt seit 2024 viel zurück, und der Verkauf nach dem Anstieg trifft genau das. Das gilt auf jeder Stufe (Dosis), am stärksten bei **niedrigen** Zielen.
   - ⚠️ 2025 ist die Wirkung schwach (+1,0 Pp), in Klasse M negativ. Sie wird kleiner.
2. **Die Wahl auf 2023 hat in beiden Rollen die falsche Stufe gefunden.** 2023 stieg der Markt: Hohe Ziele und kein Nachlauf waren dort besser. Ab 2024 fiel er: Niedrige Ziele und enger Nachlauf sind besser. Das war die vorab genannte Gefahr, und sie ist eingetreten. ⇒ **Die beste Stufe hängt an der Marktphase.** Eine feste Zahl, die über beide Phasen trägt, ist mit einem Aufwärtsjahr zum Wählen nicht zu finden.
3. **⚠️ Die Marke selbst hat KEINEN Zeitwert (Rolle K). Das korrigiert §30.2 L5 und §21.6 B5.**
   - Gegen Halten bringt der Nachlauf ab 2024 viel (+14 bis +31 Pp).
   - Ein **Ausstieg an einem zufälligen Tag mit derselben Haltedauer** bringt aber **genauso viel oder mehr** (Rang 0,00 bis 0,24).
   - Was wirkt, ist die **kurze Haltedauer im fallenden Markt**, nicht der Zeitpunkt, den die Marke wählt.
   - Die Aussage *„die Führung halbiert den Verlust“* stimmt gegen Halten. Sie ist aber **kein Beleg für die Marke**: Eine Zeitgrenze leistet dasselbe.
4. **Rolle L bleibt teuer:** L-Kandidaten verloren ab 2024 im Median **−61 %** gegen BTC binnen eines Jahres. Die Mitnahme ändert daran im Median nichts, weil nur 9 % auslösen. Sie hebt den Schnitt, nicht den Normalfall.

### 31.8 Folgen (vorab §31.4) und offene Punkte

| | Folge |
|---|---|
| **Rolle L trägt** | Mitnahme-Regel je L-Bestand: *„×3 ab Start erreicht → die Hälfte verkaufen“*. Begründung = gemessen: +5,5 Pp gegen Halten, besser als der Zufall. ⚠️ Mit Hinweis: Niedrigere Ziele waren ab 2024 besser (Dosis). Die Stufe wird **nicht** nachträglich getauscht (R-R11, Hypothesen nicht starr); eine Fassung n+1 braucht Vorwärtsdaten |
| **Rolle K trägt nicht** | keine gemessene Weite. Die Marke X2 bleibt beschriebene Praxis **ohne Nachweis gegen den Zufall** |
| **neu (Fassung n+1, nur vorwärts):** | **Zeitgrenze für K** (z. B. höchstens 2–6 Wochen halten). Auf 2024+ nur Beschreibung, denn diese Daten sind verbraucht. **Phasenabhängige Stufe** (enge Führung bei fallendem, weite bei steigendem Altmarkt) gehört zur Frage *wann entsteht eine Altrally* (§32) |


## 32. Fachprüfung des Spot-Konzepts und Voranalyse Ebenen / Zeithorizonte / Alt-Rally (08.10.2026)

Nutzer 08.10.:
- *„Versuche zu erheben, unter welchen Marktbedingungen eine Altrally entsteht. Wir müssen versuchen, auf mehreren Ebenen zu denken – inkl. Zeithorizonte je Spot-Strategie.“*
- *„Hast du das aktuelle Konzept auf Herz und Nieren geprüft, ALS FACHEXPERTE – wo sind Lücken? Hypothese und Lösungskonzept, fachlich, technisch, Datenabdeckung etc.?“*

### 32.1 Vorprüfung (`v32_vorpruefung.py` → `.txt`, Gegenprobe `v32_gegenprobe.py` **8/8**)

Nur lesend. Der Bitpanda-Katalog stammt aus einer **Kopie** der Prod-Sicherung vom 08.10. 06:31 (mode=ro, im Scratchpad). Einziger Abruf nach außen: FRED EUR/USD (frei).

**A) Datenquellen-Inventar:**

| Kandidat | Desktop | Auflösung | NB |
|---|---|---|---|
| BTC-Dominanz **BTCDOM** (Binance-Index) | **2023-01 bis 2026-08**, 32.136 Stunden | stündlich | **fehlt** (richtung_historie mit Absicht nur Desktop); frei nachladbar (Binance BTCDOMUSDT) |
| BTC-Dominanz CoinGecko | 10 Tage (07/2026) | täglich | live in `macro_snapshot`, ungeeicht; Historie nur kostenpflichtig |
| Kurse: ETH/BTC, BTC-Lage, Altindex, Breite | 2017-08 bis 2026-09, 537 Werte | täglich | Betriebskopie 500 T + Stundenkurse ab 2023: reicht für 90/200 T |
| Umlauf (Marktwert) | Historie ab 21.09.2025 | täglich | 14 T + täglich fortgeschrieben |
| Funding Altcoins | 2019-09 bis 2026-08, 302 Symbole | 8 h | nur Symbolliste; live `open_interest_snapshot` |
| Open Interest | 2021-12 bis 2026-08, 100 Symbole | täglich | nur Symbolliste; live |
| Fear & Greed | 2018-02 bis 2026-08 | täglich | live |
| Makro monatlich (Zins, DXY, 10J, CPI, Öl, SPX) | bis 2026-07 | monatlich | vorhanden |
| Netto-Liquidität FED, Stablecoin-Umlauf | nur live abgerufen (FRED, DefiLlama, frei) | wöchentlich / täglich | **nicht abgelegt** |

⚠️ **Korrektur zu S1 (§13.1):** Dort stand *„für die BTC-Dominanz gibt es keine Historie“*. Seit 27.09. liegt aber BTCDOM stündlich ab 2023 in `richtung_historie.db` (Befund 2.661).

**B) Alt-Rally-Episoden ab 2023 (Ebene 2).**
- Index: Top 100 nach Marktwert ohne BTC/ETH/SOL, täglich gegen BTC.
- Episode: ≥ +15 % über dem 60-T-Tief.
- **Seit 01/2023 fiel der Index gegen BTC von 1,02 auf 0,31** (marktwertgewichtet) bzw. auf 0,11 (gleichgewichtet).

| Tief → Hoch (marktwertgewichtet) | Dauer | Anstieg | 90 T nach dem Hoch | am Tief: BTC 90 T | BTC unter Hoch | ETH/BTC 30 T | **BTCDOM 30 T** | Breite |
|---|---|---|---|---|---|---|---|---|
| 28.06. → 20.07.2023 | 22 T | +26 % | −22 % | +7 % | 55 % | −11 % | **+18,8 %** | 0,06 |
| 25.10. → 28.12.2023 | 64 T | +26 % | −13 % | +18 % | 49 % | −14 % | **+15,9 %** | 0,29 |
| 04.11. → 07.12.2024 | 33 T | **+68 %** | −29 % | +21 % | 7 % | −9 % | **+9,6 %** | 0,29 |
| 06.02. → 02.03.2025 | 24 T | +18 % | −27 % | +26 % | 9 % | −20 % | **+26,0 %** | 0,43 |
| 26.06. → 21.07.2025 | 25 T | +38 % | −13 % | +27 % | 4 % | −8 % | **+9,4 %** | 0,19 |
| 04.05. → 03.06.2026 | 30 T | +17 % | −12 % | +5 % | 36 % | −4 % | **+8,7 %** | 0,30 |

Gleichgewichtet sind es 11 Episoden (+15 bis +63 %), alle danach ebenfalls im Minus.

**Was die Tabelle beschreibt (6 Fälle, nur Beschreibung, das Tief ist erst im Rückblick bekannt):**
1. **Jede Alt-Rally seit 2023 dauerte 3 bis 9 Wochen und war 90 T nach dem Hoch wieder abgegeben** (−12 bis −29 %).
2. **Vor jedem Tief war die BTC-Dominanz stark gestiegen** (+9 bis +26 % in 30 T), ETH/BTC fiel fast immer, und die Breite war niedrig (0,06–0,43).
   - Die Rallyes begannen also **nach einer Dominanz-Spitze**, als Gegenbewegung.
   - Das übliche Bild (BTC steigt → Dominanz fällt → ETH führt) passt **nicht**.
3. BTC stieg vor dem Tief fast immer (+5 bis +27 % in 90 T). In 2024–25 lag BTC nahe seinem Hoch (4–9 %).
4. ⚠️ **Wie oft dieselbe Lage OHNE folgende Rally auftrat, ist offen** (Basisrate, Fehlalarm). Erst das sagt, ob die Lage etwas trennt (vgl. S1: F1 deckte die Phasen, war aber zu 74 % Fehlalarm).

**C) Lücke Handelbarkeit (Bitpanda-Katalog heute):**
- 843 Krypto-Werte.
- **Watchlist-Grundgesamtheit 303 von 332 (91 %)**: H 24/24, M 73/76, S 206/232.
- Ausbrecher ab 2024: 212 von 238 (89 %). Es fehlt u. a. **DEXE**, der größte.
- ⚠️ Das ist der Katalog von heute, für die Vergangenheit also eine Obergrenze.

**D) Lücke Kosten** — Bitpanda-Handel aus dem Export 03.08.:
- Vergleich gegen den Binance-Stundenschluss zur Handelsstunde, umgerechnet über EUR/USD.
- 2.880 von 3.550 Handeln fanden einen Binance-Kurs. Die übrigen liegen in einer anderen Symbolwelt (O26).

| Klasse | Kauf Median | Verkauf Median | **halbe Spanne je Seite** | bisher angenommen |
|---|---|---|---|---|
| H | +0,69 % | −0,03 % | **0,36 %** | 1,25 % |
| M | +1,35 % | −0,41 % | **0,88 %** | 1,25 % |
| **S** | +2,78 % | −3,62 % | **3,20 %** | 1,25 % |
| alle | +1,28 % | −0,38 % | 0,83 % | |

⇒ **Smallcaps kosten bei Bitpanda gut das 2½-fache der Annahme**, ein Hin- und Rückweg also rund 6,4 %. Highcaps sind billiger als angenommen.

### 32.2 Fachprüfung — die Lücken des Konzepts

**Fachlich (Hypothese und Lösung):**

| # | Lücke | Wirkung | Schwere | was tun |
|---|---|---|---|---|
| F1 | **Rolle L hat keinen Preis.** Die Season-Option kostet im Median **−61 % gegen BTC im Jahr** (§31.6), doch es fehlt jede Rechnung, wie groß und wie bald eine Season sein müsste, damit L sich lohnt | L ist heute ein Glaubenssatz mit hohen laufenden Kosten | **hoch** | Kosten-Nutzen-Rechnung der Option: Kosten je Jahr gegen Szenarien (2020/21: +156 % in 131 T); daraus Budget und Höchstdauer. Das Budget entscheidest du |
| F2 | **Season nicht prüfbar:** seit 2024 keine Season; alle L-Regeln stammen aus einem fallenden Altmarkt | Was in der Season gilt, wissen wir nicht | hoch | ehrlich als Grenze führen; Season-Fakten vorwärts protokollieren |
| F3 | **Horizont-Bruch L:** L heißt Jahre, gemessen wurde 365 T. Ob ein Coin *bis zur nächsten Season überlebt* (Delisting O29, Einstellung), ist nicht gemessen | Auswahl für L ungeprüft auf ihren eigentlichen Zweck | mittel | Fortbestand über 2–3 Jahre auf 2021–2023 als Auskunft; Delisting-Sperre für L |
| F4 | **Rolle K hat keinen Einstieg** (Teil C offen) | K ist heute leer | hoch | Teil C |
| F5 | **Die beste Führung dreht mit der Phase** (§31.7): niedrige Ziele und kurze Haltedauer ab 2024, das Gegenteil 2023 | Eine feste Regel ist in einer der Phasen falsch | **hoch** | **Ebene 2** (§32.3): Erkennt man die Phase auch nur grob, kann die Stufe umschalten |
| F6 | **Kosten der Smallcaps 3,2 % je Seite** statt 1,25 % | Kurze Handel in S rechnen sich nur bei großen Bewegungen; bisherige Nettozahlen für S sind zu günstig | **hoch** | Kosten je Klasse in alle Nettorechnungen; K in S nur mit Mindestbewegung |
| F7 | **Maßstab:** Alles wird gegen BTC gemessen. Der Kern selbst verlor aber: ETH −41 %, SOL −47 % gegen BTC | Was „Kern“ ist, steht unter Druck | mittel | Akkumulation G1 (§10, offen) |
| F8 | **Klumpenrisiko:** Altcoins laufen zusammen; L als Korb ist kaum Streuung | Risiko je Rolle nicht begrenzt | mittel | Risikobudget je Rolle (Anteil am Gesamtvermögen) |

**Methodisch:**

| # | Lücke | was tun |
|---|---|---|
| M1 | **Mehrfachtesten über den ganzen Spot-Strang:** seit 04.10. über 15 Messpläne, 2 tragen (§25.6 Watchlist, §31 L-Mitnahme) | Buchführung je Strang; jedes „trägt“ mit diesem Vorbehalt, Vorwärtsprotokoll als eigentlicher Beleg |
| M2 | **Ein Regime:** Ab 2024 fällt der Altmarkt durchgehend, das Wahljahr 2023 stieg. Kein Ergebnis ist über Phasen hinweg geprüft | Ebene 2 als Achse; Ergebnisse je Phase ausweisen |
| M3 | Umlauf vor 21.09.2025 von heute (Vorgriff) | als Grenze geführt (§30.1) |
| M4 | K-Stellvertreter-Einstieg ist kein echter Einstieg | Teil C |
| M5 | Lage am Tief ist Rückschau | Basisrate und Fehlalarm messen (§32.4) |

**Technisch und Betrieb (Regel *Labor-only ist FAIL*):**

| # | Lücke | was tun |
|---|---|---|
| T1 | **Alles läuft am Desktop.** Im Betrieb gibt es für Spot nur die alte, falsche Kette und die Stop-Mail je Signal (O19) | Bau erst nach Abstimmung (T-2), mit Betriebsprüfung B1–B9 |
| T2 | **Daten am NB fehlen:** BTCDOM, Netto-Liquidität, Stablecoins, Stammdatei Allzeithoch/Erstdatum (W2), CoinGecko-Profil (W3); Funding/OI nur live | Nachlader (alle frei); W2/W3 aus O28 |
| T3 | **Datenmodell:** Der Bestand hat weder Rolle noch Starttag; `positionsfuehrung` liest nur | Spalten Rolle/Starttag; Zuteilung durch dich |
| T4 | **Symbolbrücke** Bitpanda ↔ Binance fehlt (O26): 19 % der Bitpanda-Handel ohne Binance-Kurs | O26 |
| T5 | Mail für Mitnahme, Rollen und Phase fehlt | mit O28 |

### 32.3 Ebenen und Zeithorizonte je Spot-Strategie (Stand nach den Messungen)

| Ebene | Horizont | was wir wissen | Strategie | Führung |
|---|---|---|---|---|
| **1 Season** | Monate–Jahre | 4 Phasen 2019–2023, **keine seit 2024**; Kursfakten zu spät oder Dauer-Fehlalarm (S1); Liquidität wirkte nur 2021–23 (§16) | **L** Season-Option | Mitnahme bei Vielfachen (×3 trägt, §31.6), sonst halten; Budget begrenzt (F1) |
| **2 Alt-Rally** | **3–9 Wochen** | 6 Rallyes seit 2023, **alle binnen 90 T abgegeben**; Beginn nach einer **Dominanz-Spitze** (§32.1 B) | taktisch für L und K: *in der Rally mitnehmen* | kurze Haltedauer, niedrige Ziele (Dosis §31.6 ab 2024) |
| **3 Einzelausbruch** | Tage–Wochen | 8 % der Coins je Monat, selten dauerhaft (§30.2); Marke ohne Zeitwert, es wirkt die Haltedauer (§31.7) | **K** | Zeitgrenze (vorwärts), Kosten je Klasse (F6) |

### 32.4 Hypothesen für Ebene 2 — vorab, aus der Beschreibung (noch kein Test)

| # | Hypothese | Messfrage |
|---|---|---|
| H-R1 | **Umkehr nach Dominanz-Spitze:** Eine Alt-Rally folgt auf einen starken BTCDOM-Anstieg (≥ +9 % in 30 T) | Wie oft folgte auf diese Lage binnen 30 T eine Rally (Treffer), wie oft nicht (**Fehlalarm, Basisrate**)? |
| H-R2 | dazu ETH/BTC fällt und die Breite ist tief (< 0,3) | verbessert die Kombination die Trennung? |
| H-R3 | BTC liegt nahe seinem Hoch (< 10 % darunter) | trennt das 2024–25 von 2023? |
| H-R4 | **Eine Rally hält 3–9 Wochen:** Mitnahme nach X Wochen oder Y % schlägt Halten | auf L- und K-Positionen in den Episoden |

⚠️ **Ehrlich, vorab:**
- 6 Ereignisse (marktwert) bzw. 11 (gleich) reichen für **keine** Regel mit Nachweis.
- Machbar sind: (1) die **Fehlalarmquote** der Lage über alle 1.268 Tage seit 2023. Ist die Lage oft ohne Rally da, trennt sie nicht, und das Thema ist erledigt. (2) Sonst geht die Lage als **Fakt** in die Mail (*„Dominanz-Spitze: Rallyes folgten 6 von 6 Mal, Fehlalarm X %“*) und ins Vorwärtsprotokoll.
- Wahl 2023, Urteil ab 2024, wo es geht. Mit 2 bzw. 4 Episoden je Seite ist auch das nur Beschreibung.

### 32.5 Zwischenfazit zum Ziel

| | |
|---|---|
| **Ziel** | Spot: Einstieg und Führung je Rolle, phasengerecht, gegen BTC |
| **Stand** | L-Mitnahme trägt (§31). K ohne Einstieg. Die Phase (Ebene 2) ist der fehlende Schalter: Ihre Rallyes sind kurz und beginnen nach Dominanz-Spitzen. Ob das vorab trennt, ist offen |
| **Neu sichtbar** | Kosten der Smallcaps 3,2 % je Seite (F6); die Season-Option hat keinen Preis (F1) |
| **Test oder Betrieb** | Desktop, nur lesend; Prod nur als Kopie gelesen |
| **Was folgt** | Messplan §33 Ebene 2 (H-R1–H-R4, Basisrate zuerst), dazu die Kosten-Nutzen-Rechnung von L (F1). Nutzerabstimmung |
| **Was nicht folgt** | keine Phasen-Regel aus 6 Fällen; kein Bau |


## 33. Ebene 2 und 1: Ereignisanalyse mit Markt- und Makro-Einordnung, Kosten-Nutzen der Season-Option — Plan VOR der Rechnung (08.10.2026)

Nutzer 08.10.: *„Damit wir diese Fehlalarme u. U. richtig einordnen, diese auch mit den notwendigen Marktdaten und der Makrolage bewerten – einfach stures Messen ohne Erkenntnisse bringt uns nicht weiter. Z. B. Altseason 2020 und 2021: Corona-Krise, Gelddrucken, dann massiver Anstieg des gesamten Kryptomarkts. Es lässt sich nicht trivial messen, aber u. U. finden wir eine Lösung oder Ansätze in Kombination.“*

**Haltung, vorab:**
- Makro und Krisen werden **eingeordnet und gewichtet**, nicht zum Auslöser gemacht (Regel *übergeordnete Kräfte nur gewichten*, 01.10.).
- Black Swans werden ausgewiesen, nicht modelliert.
- Ergebnis ist **Erkenntnis und eine Hypothese für das Vorwärtsprotokoll**, keine Regel. Dafür sind die Fälle zu wenige.

### 33.1 Teil 1 — Ebene 2: Dominanz-Spitze, Treffer und Fehlalarme mit Einordnung (2023-01 bis 2026-08)

| | Festlegung |
|---|---|
| Lage | **BTCDOM-Anstieg in 30 T ≥ Schwelle**; Schwellen 5 / 8,7 / 12 / 15 % (Dosis; 8,7 % ist der kleinste Wert an den 6 Tiefs von §32.1, also aus der Rückschau und offen so benannt) |
| Signal | erster Tag einer Lage; Tage mit Lage, die weniger als 14 T auseinanderliegen, gehören zu einem Signal |
| Treffer | ein Rally-Tief (§32.1 B, marktwertgewichtet) liegt zwischen 10 T vor und 45 T nach dem Signal; sonst **Fehlalarm** |
| Einordnung je Signal (Stand am Signaltag, nur bekannte Werte) | **Markt:** BTC 90 T · BTC unter Hoch · ETH/BTC 30 T · Breite (Top 50, 90 T) · Funding Altcoins (Median 7 T) · OI Altcoins 30 T · Fear & Greed. **Makro:** Netto-Liquidität FED 13 W · Stablecoin-Umlauf 30 T · Leitzins (Richtung 90 T) · Dollar (DXY-Ersatz 30 T) · S&P 500 30 T · 10J-Rendite 30 T |
| Kombination | Jedes Merkmal am Median aller Signale geteilt; alle **Paare** und ihre 4 Felder; „trennt“ = ein Feld mit allen Treffern und höchstens einem Fehlalarm, oder umgekehrt |
| **Zufallskontrolle** | dieselbe Suche auf 1.000-mal **vertauschten** Treffer-Kennzeichen. Wie oft findet der Zufall ein ebenso gutes Paar? Nur ein Paar, das seltener als 5 % vom Zufall erreicht wird, gilt als **Ansatz** |
| Ausgabe | **jedes** Signal mit Einordnung (nicht nur das beste Paar); dazu die Ereignis-Chronik als **Kontext** (Wahl, Zinsschritte, ETF, Zölle; nur gesicherte Daten, gekennzeichnet, nicht gemessen) |

### 33.2 Teil 2 — Ebene 1: Was trug die Seasons 2020/21? (2019 bis 2026, Beschreibung)

- Die 4 Phasen aus S1 (§13.1) und das ganze Jahrzehnt je Quartal werden mit Makro und Markt beschrieben:
  - Netto-Liquidität und M2-Wachstum (FRED);
  - Leitzins;
  - Stablecoin-Wachstum;
  - BTC-Jahresertrag;
  - ETH/BTC;
  - Altindex gegen BTC.
- Frage: **Gab es eine Kombination, die in den Season-Quartalen vorlag und sonst selten?** Zum Beispiel Liquidität steigt **und** BTC stark **und** Stablecoins wachsen.
- ⚠️ Das sind nur 2–4 Phasen, alle vor 2024. Ergebnis ist eine **Beschreibung**, die zeigt, worauf man vorwärts achten muss.

### 33.3 Teil 3 — F1: Kosten-Nutzen der Season-Option (Rolle L)

| | Festlegung |
|---|---|
| Kosten je Jahr | Korb der L-Kandidaten (oberstes Fünftel) gegen BTC über 365 T, ab 2024; mit und ohne Mitnahme ×3 (§31.6); Kosten je Klasse aus §32.1 D (Kauf + Verkauf) |
| Nutzen | Vorsprung des L-Korbs gegen BTC **in** den Seasons 2020-04 und 2020-11 bis 2021-03 (E1/E2, Auskunft) |
| Break-even | Höchstdauer T, bis zu der eine Season mit dem Vorsprung G die laufenden Kosten c ausgleicht: (1 + G) · (1 − c)^T ≥ 1 |
| Folge | Budget und Höchstdauer für L als **Vorlage**; die Entscheidung bleibt beim Nutzer |

**Was aus allem folgt (vorab):**
- Trennt ein Paar besser als der Zufall → Hypothese **H-R** für das Vorwärtsprotokoll und als **Fakt mit Einordnung** in die Mail.
- Trennt keines → die Dominanz-Spitze kommt höchstens als Fakt mit ihrer Fehlalarmquote in die Mail.
- Teil 2 und 3 liefern die Grundlage für die Entscheidung *Rolle L ja/nein, wie groß, wie lange*.


### 33.4 Ergebnis (08.10.2026, nach §33.1–33.3)

`e33_analyse.py` → `.txt` (erster Lauf `e33_analyse_lauf1.txt`), Gegenprobe `e33_gegenprobe.py` **6/6**:
- Signale direkt aus SQL;
- Treffer-Zuordnung;
- Zeitpunkttreue an 8 Signalen;
- Paar-Suche;
- Kosten;
- Basisrate.

**Drei Korrekturen vor der Bewertung, nach dem ersten Lauf** (die Regeln blieben unverändert):
1. **Basisrate ergänzt.** Ohne sie war die Fehlalarmquote nicht einzuordnen.
2. **Season-Quartale** werden jetzt nach *Phase + 90 T* beschriftet. Die S1-Phasen sind Einstiegszeiträume. Daneben steht der **gleichgewichtete** Index, weil die Marktwertgewichte vor 2025 durch den Umlauf von heute verzerrt sind.
3. **Season-Vorsprung als Median:** Im Mittel stand COCOS mit **+145.025 %**, eine Token-Umstellung (bekannter Datenfehler).

**Teil 1 — Ebene 2, Dominanz-Spitze:**

| Schwelle BTCDOM 30 T | Signale | Treffer | Fehlalarm | Rallyes erfasst |
|---|---|---|---|---|
| 5 % | 19 | 7 | 63 % | 6 von 6 |
| **8,7 %** | **16** | **7** | **56 %** | **6 von 6** |
| 12 % | 13 | 5 | 62 % | 4 von 6 |
| 15 % | 10 | 4 | 60 % | 3 von 6 |

- **Gegen die Basisrate:**
  - Ein **beliebiger** Tag liegt in **27 %** der Fälle vor einer Rally, ein Signaltag in **44 %**. Das ist ein **Lift von 1,65**.
  - Zufällige Signaltage (gleich viele, gleicher Abstand) erreichen das nur in **2 %** von 2.000 Welten.
  - ⚠️ Die Schwelle 8,7 % stammt aus der Rückschau. Alle Schwellen liegen aber mit 37–44 % über der Basisrate.
- **Einordnung der Fehlalarme mit Markt und Makro:**
  - Die Paar-Suche über 13 Merkmale und 78 Paare findet das beste Paar (Youden 0,60). Der **Zufall erreicht das in 44 %** der Vertauschungen. ⇒ **Keine Kombination trennt Treffer von Fehlalarmen besser als der Zufall.**
  - Beschreibend fallen die Fehlalarme in zwei Gruppen:
    - **BTC-geführte Institutionen-Rallyes** (ETF-Zulassung 12/2023 bis 03/2024: BTC +32 bis +71 % in 90 T, Fear & Greed 71–81). Das Geld floss in BTC, und die Dominanz stieg weiter.
    - **Schocks** (SVB 03/2023, Yen-Carry 08/2024, Liquidationswelle 10/2025, Bärenmarkt 02/2026 mit Fear & Greed 14).
  - Treffer gab es aber **auch** bei starkem BTC (12/2024, 01/2025). Die Gruppen sind also Erzählung, keine Trennung.

**Teil 2 — Ebene 1, Seasons 2019–2026 je Quartal:**
- Season-Quartale (9) gegen die übrigen (21), im Mittel:
  - Alt/BTC gleichgewichtet +29 % gegen −14 %;
  - BTC +38 % gegen +11 %;
  - M2 J/J +13 % gegen +4 %;
  - Stablecoins +47 % gegen +21 %;
  - Netto-Liquidität +3 % gegen +1 %.
- **Die Kombination aus der Erzählung 2020/21:** *BTC > +20 % im Quartal UND M2 > +5 % J/J UND Stablecoins > +10 % im Quartal*. Die Schwellen wurden vor dem Lauf im Code festgelegt, nicht gefittet.
  - Sie war **an in 4 Quartalen**: 2020Q2, 2020Q4, 2021Q1, 2021Q3. Alle 4 waren starke Altcoin-Quartale (3 Season, 2021Q3 gleichgewichtet +26 %).
  - **Seit 2022 nie mehr.**
- **Heute (2026Q3):** M2 wieder **+5,7 %** J/J (seit 2026Q2 über 5 %), BTC **+34 %** im Quartal, **Stablecoins −1 %** ⇒ **2 von 3 Bedingungen erfüllt**. Es fehlt das frische Geld *im Kryptomarkt*.
- ⚠️ Das ist im Grunde **ein** Zyklus (2020/21). Belegt ist das nicht; es ist eine **Beobachtungs-Hypothese H-S** für vorwärts.

**Teil 3 — F1, Kosten-Nutzen der Season-Option:**

| | |
|---|---|
| Kosten ab 2024 (L-Korb gegen BTC) | **−45 % je Jahr** (Korb), je Position im Median −61 %; Mitnahme ×3 lindert auf −42 % |
| Season 2020-04 bis 06 (Einstieg) | L-Korb Median **+6 %** gegen BTC, alle der Klassen +19 % |
| Season 2020-11 bis 2021-03 | L-Korb Median **+121 %** gegen BTC (gestutzt +140 %), alle der Klassen +54 % |
| **Break-even** (Kosten M, Hin und Rück 1,8 %) | eine Season wie 2020/21 darf höchstens **1,3 Jahre** auf sich warten lassen; eine wie 2020-04 nur **0,1 Jahre** |

### 33.5 Was das heißt — fachlich

1. **Ebene 2 hat einen echten, schwachen Hinweis.** Nach einer Dominanz-Spitze ist eine Gegenbewegung der Altcoins wahrscheinlicher (Lift 1,65).
   - Er ist **kein Auslöser**: Mehr als die Hälfte sind Fehlalarme, und keine Markt- oder Makrogröße sortiert sie aus.
   - Die Rallyes dauern zudem 3–9 Wochen und werden wieder abgegeben.
   - ⇒ Als **Fakt in die Mail** (*„Dominanz-Spitze: in 7 von 16 Fällen folgte binnen 45 T eine Alt-Rally, sonst in 27 % der Tage“*) und als **Schalter für die Führung**: In dieser Lage kurz halten und niedrige Ziele setzen (§31.6 Dosis).
2. **Ebene 1: Ihre Erzählung (Corona, Gelddrucken) ist in den Daten sichtbar.**
   - Die großen Altcoin-Quartale kamen, als **BTC stark lief UND die Geldmenge kräftig wuchs UND frisches Geld als Stablecoins in den Kryptomarkt floss**.
   - Seit 2022 war das nie gleichzeitig erfüllt. Heute sind 2 von 3 Bedingungen da.
3. **⚠️ Die Season-Option L ist als DAUER-Bestand im heutigen Markt zu teuer.**
   - −45 % gegen BTC je Jahr bedeuten: Selbst eine Season wie 2020/21 gleicht das nur aus, wenn sie binnen ~1,3 Jahren kommt.
   - ⇒ **Vorschlag zur Abstimmung:** Rolle L wird **bedingt**. Aufgebaut wird sie, wenn sich die Ebene-1-Bedingungen einstellen (Fakt-Kombination, von dir gewichtet), nicht als Dauerbestand.
   - Bis dahin kostet jeder gehaltene L-Coin laufend gegen BTC. Das gehört **in Zahlen** in die Mail.
4. **Für den Altbestand** folgt daraus, dass *halten als Season-Option* einen Preis hat, der heute rund −45 % gegen BTC im Jahr beträgt. Die Zuteilung je Coin (L / K / Abbau) bleibt deine Entscheidung; das System zeigt künftig diesen Preis.

**Was NICHT folgt:**
- keine Regel aus 6 Rallyes oder einem Zyklus;
- keine Vorhersage, ob die Season kommt;
- kein Bau.


## 34. „Rolle L bedingt“ — Schritt für Schritt, sichtbar statt im Hintergrund (Vorschlag zur Abstimmung, 08.10.2026)

Nutzer 08.10.: *„Schritt für Schritt, was genau ist L bedingt? Wenn es nur im Hintergrund läuft, ist es nicht sehr sinnvoll, und man sollte die Bedingungen und deren Änderungen laufend sehen, oder?“* — **Ja.** Eine Bedingung, die niemand sieht, ist wertlos, vor allem bei Ebene 1, wo du gewichtest.

**1. Was es heißt:**
- Rolle L (Season-Option) wird **nicht dauernd** gehalten.
- Aufbau und Haltung richten sich nach dem **Stand der Season-Ampel**.
- Grund: Im heutigen Klima kostet L rund −45 % gegen BTC im Jahr (§33.4).

**2. Die Season-Ampel — drei Bedingungen, laufend sichtbar:**

| | Bedingung | Schwelle | Quelle / Takt | heute |
|---|---|---|---|---|
| B1 | **BTC stark** | Ertrag 91 T > +20 % | Kurse, täglich | +34 % ✔ |
| B2 | **Geldmenge wächst** | M2 J/J > +5 % | FRED (frei), monatlich, ~1 Monat Verzug | +5,7 % ✔ |
| B3 | **frisches Geld im Kryptomarkt** | Stablecoin-Umlauf 91 T > +10 % | DefiLlama (frei), täglich | −1 % ✗ |
| Kontext | Dominanz-Spitze (Ebene 2) · Breite (≥ 75 % eher **Endsignal**, S1) · Netto-Liquidität · Fear & Greed | — | — | — |

Je Bedingung siehst du den **Wert**, die **Schwelle**, die **Richtung** (steigt/fällt) und den **Verlauf** der letzten 12 Monate, dazu den Gesamtstand **X von 3**.

**3. Die Stufen (Vorschlag; das Gewicht liegt bei dir):**

| Stand | Bedeutung | Vorschlag des Systems |
|---|---|---|
| 0–1 von 3 | kein Season-Klima | keine neuen L-Käufe; jeder L-Bestand zeigt seinen **laufenden Preis gegen BTC**; Abbau je Coin entscheidest du |
| **2 von 3 (heute)** | Klima baut sich auf | L-Kandidatenliste aktuell halten (Fortbestand, bei Bitpanda handelbar, Kosten je Klasse); höchstens eine erste kleine Tranche, wenn du willst |
| 3 von 3 | Season-Klima | Aufbau in Tranchen auf L-Kandidaten; Mitnahme ×3 je Position aktiv (§31.6) |
| Ende | eine Bedingung fällt weg **oder** Breite ≥ 75 % | kein Neuaufbau, Mitnahme straffen |

**4. Wo du es siehst:**
- im **App-Tab** mit Verlauf;
- **oben in jeder Spot-Mail**;
- als **Ereignis-Mail, sobald sich der Stand ändert** (z. B. 2 → 3 oder 3 → 2).

So siehst du jede Änderung sofort. Der Takt ist dabei kein Signalgeber (Regel 1), denn die Mail kommt beim Zustandswechsel.

**5. Was gemessen ist und was nicht:**
- B1–B3 stammen aus **einem** Zyklus (2020/21) und waren seit 2022 nie gleichzeitig erfüllt.
- Die Schwellen stammen aus der Erzählung und sind nicht optimiert; die Stufen sind ein Vorschlag.
- Die Ampel ist ein **Fakt** (Regel 4). Die Handlung je Stufe schlägt das System vor, freigeben musst du sie.
- Jeder Zustandswechsel wird **vorwärts protokolliert**.

**6. Was der Betrieb braucht (Datenabdeckung):**
- B1 aus den Kursen ist am NB vorhanden.
- B2 (FRED) und B3 (DefiLlama) brauchen je einen kleinen **Nachlader**, beide frei.
- Für den Kontext: BTCDOM (Binance, frei).

## 35. Teil C — Ausbruch früh erkennen: Voranalyse und Vorprüfung (08.10.2026)

**Wohin gehört Teil C?**
- **Rolle K** (Ebene 3, Einzelausbruch, Tage–Wochen): Ohne Erkennung hat K keinen Einstieg.
- **Nebenbei Rolle L:** Im Season-Klima (3 von 3) ist die Frage *welche Coins* dieselbe Diamanten-Frage.

### 35.1 Frage und Vorgehen

- An welchem Tag zeigt ein Merkmal **je Coin**, dass er in den nächsten 30 T **gegen BTC läuft** (×1,3), und nicht nur, dass er sich **bewegt** (Spiegelprobe: Absturz ≤ 1/1,3)?
- Gewählt wird auf 2023 (bis 01.12.2023), geurteilt ab 2024; dort vorerst nur Anzahlen.
- `tc_vorpruefung.py` → `.txt` (mit `--kombi`), Gegenprobe `tc_gegenprobe.py` **4/4**.

### 35.2 Ergebnis der Vorprüfung (nur 2023)

- 2023: 108.529 Coin-Tage; Lauf 12,5 %, Absturz 15,2 %.
- Ab 2024 (nur Anzahl): 354.693 Coin-Tage, 48.119 Lauf-Ereignisse, 480 Coins.

| Merkmal (oberes Fünftel) | Lift Lauf | Lift Absturz | **Richtung** | Abdeckung 2023 / ab 2024 |
|---|---|---|---|---|
| Relativstärke 7 T / 30 T | 1,33 / 1,32 | 1,39 / 1,42 | **0,96 / 0,93** | 100 % |
| Umsatzschub 7/90 T | 1,31 | 1,38 | **0,95** | 99 % |
| neues 90-T-Hoch | 1,10 | 1,10 | **1,00** | 99 % |
| Schwankung 90 T | 1,35 | 1,63 | 0,83 | 99 % |
| Käuferanteil 7 T · Funding 7 T · OI 30 T | — | — | 0,92 · 0,85 · 0,86 | 15/26 % · 37/66 % · 14/23 % |
| *unteres Fünftel:* niedrige Schwankung · tief gefallen · wenig Käufer | | | **1,22 · 1,14 · 1,30** | |

⇒ **Kein Kurs-, Umsatz- oder Terminmarktmerkmal zeigt für sich die Richtung.** Läufe und Abstürze kündigen sich gleich an (Bewegung). Richtung gibt es nur **defensiv**, und das ist das Fortbestand-Muster der Watchlist.

**Kombinationen und Klassen (84 Felder, Median der Richtung 0,91, oberes Zehntel ab 1,18 — ausgewählt, kein Nachweis):**

| | Richtung | n | Ende 30 T gegen alle |
|---|---|---|---|
| **„Ruhiger Boden“:** tief gefallen UND niedrige Schwankung | **1,90** | 2.720 | +2,3 Pp |
| „Erwachen vom Boden“: Relativstärke 30 T oben UND tief gefallen | 1,23 (Lauf 1,58 / Absturz 1,29) | 2.978 | **+4,4 Pp** |
| schwach 30 T UND neues 90-T-Hoch | 2,07 | 628 | +2,1 Pp |
| **Momentum je Klasse** (oberes Fünftel) | **H:** rs30 1,84 · Umsatzschub 1,96 · 90-T-Hoch 1,74 · **M:** 1,05–1,11 · **S:** 0,83–0,90 | | |

⇒ **Momentum trägt Richtung nur bei großen Coins (H).** Bei Smallcaps ist ein Anstieg eher Pump & Dump.

### 35.3 Fachliche Folgerung

1. **Rolle K in Smallcaps ist mit unseren Daten nicht begründbar.** Es gibt kein Richtungsmerkmal, und die Kosten liegen bei 3,2 % je Seite (§32.1 D). Das betrifft 206 der 303 bei Bitpanda handelbaren Watchlist-Coins.
2. **Ein K-Kandidat mit Substanz:** **Momentum in Highcaps** (Relativstärke 30 T oder Umsatzschub, oberes Fünftel, Klasse H, eventuell M). Er passt zur Literatur (Momentum ist bei liquiden Werten stabiler), die Kosten sind niedrig (H 0,36 % je Seite), und die Haltedauer kurz (§31.7).
3. **„Ruhiger Boden“ gehört eher zu L:** Er beschreibt Coins, die tief gefallen und ruhig sind, mit weniger Absturz. Das ist ein Kandidat für die L-Auswahl im Season-Klima.
4. **Externe Auslöser** (Börsen-Listings bei Binance, Upbit, Coinbase; Nachrichten, O30 K5) sind vermutlich die eigentlichen Treiber von Smallcap-Ausbrüchen. Sie stecken in keinem Kursmerkmal. Datenlage: O29 nur Delisting-Arten; die Listing-Ankündigungen von Binance gibt es über dieselbe freie Schnittstelle. ⇒ Teil C2 als eigene Voranalyse.

### 35.4 Vorschlag Messplan §36 (wird nach Nutzer-Ja vorab festgelegt)

| | |
|---|---|
| **K-H1 (Haupt)** | Klasse H (+ M als Auskunft), Relativstärke 30 T oberes Fünftel am Tag → Kauf am Folgetag; **Zeitgrenze 30 T** (Marke X2 nur Auskunft); gegen BTC; Kosten je Klasse; Nullwelt zufällige Coins derselben Klasse am selben Tag; Spiegelprobe; Mindestzahl ≥ 20 an ≥ 6 Monaten; **Urteil ab 2024** (das Merkmal ist auf 2023 gewählt) |
| Auskunft | Umsatzschub und 90-T-Hoch in H; „Ruhiger Boden“ für L; „Erwachen vom Boden“; je Jahr 2024/2025/2026 |
| C2 (eigene Voranalyse) | Listings und Ankündigungen als Auslöser (Binance frei; Upbit/Coinbase zu prüfen) |


## 36. Klassen, Bestand und Reihenfolge — und Plan zur Kalibrierung der Season-Ampel VOR der Messung (08.10.2026, E-87)

Nutzer 08.10.:
- *„1. Ja, L-Vorschlag – aber noch kalibrieren und messen: Einteilung, was ist gut, schlecht, welche Grenzen und Übergänge gibt es, z. B. Start Altseason (ca.).“*
- *„2. Bitte noch genauer – werden nur Highcaps bewertet? Oder sollten wir das anders angehen, was ist mit Midcaps, was ist mit dem Bestand mit Smallcaps, diese fallen durch?“*
- *„Ja zu 3., wenn die Reihenfolge stimmt – prüfen und gegenprüfen.“*

### 36.1 Zu 2: Was je Klasse gilt — niemand fällt durch

Die Klasse entscheidet nur über den **K-Einstieg**. **Führung, Rolle und Preis gelten für jeden Bestand.**

| | H (Highcaps) | M (Midcaps) | S (Smallcaps) |
|---|---|---|---|
| **K-Einstieg** (Teil C) | Momentum trägt Richtung (1,74–1,96) → **K-H1 Hauptprüfung** | schwach (1,05–1,11) → **eigene zweite Prüfung** im selben Plan | Momentum umgekehrt (0,83–0,90) → **kein** Momentum-Einstieg; Weg über **C2 Listings** und als Auskunft „Erwachen vom Boden“ |
| **Führung** (Teil B) | Mitnahme ×3: +8,7 Pp | **−3,2 Pp** (schadet eher) | **+7,8 Pp** |
| **Rolle L** | Auswahl Fortbestand; Ampel | ebenso | ebenso; „Ruhiger Boden“ als L-Kandidat |
| Kosten je Seite (Bitpanda) | 0,36 % | 0,88 % | 3,20 % |

**Dein Bestand (NB 08.10.):**
- Kern: BTC, ETH, SOL.
- **H 8:** AVAX, BNB, LINK, NEAR, QNT, SUI, TAO, XLM.
- **M 4:** ALGO, INJ, KAIA, SEI.
- **S 3:** BEAMX, BIO, TURBO.
- **⚠️ Außerhalb des Messuniversums (nicht im Binance-Spot) 11 Krypto-Bestände:** HYPE, KAS, MORPHO, BRETT, SUPRA, PLUME, ASTER, CANTON, CT, MON, XDC. Nach weltweitem Marktwert sind darunter Mid- und Highcaps.
- Für sie gelten Führung und Preis genauso: Sie brauchen nur Kurse, und die liegen in Prod. Die **Klasse** müsste aus dem CoinGecko-Marktwert kommen (`price_cache`), über O26.
- ⇒ Die eigentliche Lücke sind nicht die Smallcaps, sondern diese 11 außerhalb.

### 36.2 Zu 3: Reihenfolge, geprüft

| # | Paket | warum hier |
|---|---|---|
| **1** | **Kalibrierung der Season-Ampel** (§36.3) | entscheidet über Rolle L und damit über den größten Teil des Altbestands (Preis −45 %/Jahr); Nutzer-Ja liegt vor; braucht nur vorhandene Daten |
| **2** | **K-H1 Momentum H, dazu M** (§37) | braucht Kosten (§32.1 D, da) und Zeitgrenze (§31.7, da); kann die Ampel als Kontext nutzen |
| **3** | **C2 Listings als Auslöser** (§38) | der größte Aufwand (Listing-Katalog von Binance laden, frei; Upbit/Coinbase prüfen); einziger Weg zu K in Smallcaps |

⚠️ **Hebel hat Vorrang (T-1..T-6):** Am 10.10. kommt P5 (Testwoche, Freigabe, O29 einschalten). Das Spot-Paket ruht dann.

### 36.3 Plan Kalibrierung Season-Ampel (vorab; Rechnung `am_kalibrierung.py`, Desktop, nur lesend)

| | Festlegung |
|---|---|
| **Wahrheit (Rückschau)** | Season-Tag = S1-Korb (Top 50 nach Umsatz, gleich gewichtet, ohne Umlauf, also ohne Vorgriff) schlägt BTC in den **folgenden** 90 T um ≥ 25 Pp; Season-Episoden wie S1 (≥ 7 T, Lücken < 30 T verbunden); **Season-Start** = erster Tag einer Episode |
| Bedingungen (am Tag bekannt) | B1 BTC 91 T · B2 M2 J/J (+35 T Verzug) · B3 Stablecoins 91 T; Kontext: Breite (S1) · ETH/BTC 91 T · Netto-Liquidität 13 W · Fear & Greed |
| Zeitraum | 2019-04 bis Ende der Wahrheit (90 T vor Kursende) |
| **K1 gut/schlecht je Bedingung** | Fünftel über den Zeitraum → Anteil Season-Tage je Fünftel, Lift gegen die Basisrate; *gut* = Lift ≥ 1,5, *schlecht* = Lift ≤ 0,5 |
| **K2 Stand X von 3** | mit den Vorschlagsschwellen (20 / 5 / 10 %): Anteil Season-Tage und Tage je Stand; **Leave-one-out** über die Episoden: bleibt die Ordnung 0 < 1 < 2 < 3? |
| **K3 Grenzen = Plateau, nicht Maximum** | jede Schwelle in Stufen variieren (B1 10–30 %, B2 3–7 %, B3 5–20 %). Eine Schwelle gilt als gut gesetzt, wenn ihre **Nachbarn ähnlich** abschneiden. Gewählt wird **nicht** das Maximum (zu wenige Seasons) |
| **K4 Übergänge und Start** | je Episode: wann jede Bedingung zuletzt einschaltete (**Vorlauf** in Tagen), Stand am Start, wann der Stand fiel, Breite am Ende (≥ 75 % Endsignal?) |
| **K5 Fehlalarm-Zeiten** | Abschnitte mit 3 von 3 über ≥ 14 T ohne Season in den folgenden 90 T, mit Einordnung |
| Gegenprobe | eigener Rechenweg für Wahrheit, Stand und K1 |
| **Folge** | eine **kalibrierte Einteilung** (gut / Übergang / schlecht, Grenzen, *Start Altseason ca.* = gemessener Vorlauf) als **Vorlage**. ⚠️ Es sind 2–4 Episoden, davon praktisch ein Zyklus. Das ist Beschreibung mit Stabilitätsprobe, kein Nachweis; vorwärts protokolliert |


### 36.4 Ergebnis der Kalibrierung (08.10.2026, nach §36.3)

`am_kalibrierung.py` → `.txt` (Muster mit `AM_MODUS=--muster`), Gegenprobe `am_gegenprobe.py` **7/7**.

Zeitraum 2019-04 bis 2026-06: 2.639 Tage, davon 7,5 % Season-Tage, in 4 Episoden. Davon sind zwei echte Seasons (2020-04, 2020-11 bis 2021-03); 2022-05 und 2023-10 waren Gegenbewegungen im Bärenmarkt.

⚠️ **Ein Umsetzungsfehler, vor der Bewertung behoben:** Die Zeile *Ampel heute* zählte den Stand mit `+` auf numpy-Wahrheitswerten, und das ist ein **ODER**. Sie meldete 1 statt 2 von 3. Die Auswertung K2 rechnete mit ganzen Zahlen und war richtig (Gegenprobe A1). Zwei Abweichungen der Gegenprobe lagen in der Gegenprobe selbst (Grenzregel der Fünftel).

**K2 Stand X von 3:**

| Stand | Tage | Season-Tage | Lift |
|---|---|---|---|
| 0 von 3 | 27,5 % | 1,2 % | 0,16 |
| 1 von 3 | 23,8 % | 3,8 % | 0,51 |
| 2 von 3 | 32,3 % | 6,3 % | 0,84 |
| **3 von 3** | 16,3 % | **26,0 %** | **3,45** |

⚠️ **Leave-one-out:** Ohne 2020/21 fällt 3 von 3 auf 2,7 %. **Die Ampel trägt über einen einzigen Zyklus.** Die zwei Bärenmarkt-Gegenbewegungen zeigte sie mit Stand 1 bzw. 0 richtig **nicht** als Season.

**K2b Welche Bedingungen an sind — der Übergang:**

| Muster | Tage | Season-Tage |
|---|---|---|
| keine | 727 | 1,2 % |
| **nur BTC stark** | 295 | **0,0 %** |
| **BTC + Stablecoins, M2 fehlt** | 297 | **0,0 %** |
| nur Geld (M2 oder Stablecoins) | 334 | 7,2 % |
| **nur Geld (M2 UND Stablecoins), BTC noch schwach** | 556 | **9,7 %** (2020) |
| **alle drei** | 430 | **26,0 %** (2020, 2021) |
| **BTC + M2, Stablecoins fehlen = HEUTE** | **0** | — **nie dagewesen** |

⇒ **Die Reihenfolge zählt:**
- **Zuerst das Geld** (Geldmenge und Stablecoins wachsen, oft Monate vorher), **dann** die BTC-Stärke: Das ist der Season-Vorlauf.
- BTC-Stärke **ohne** Geld führte **nie** zu einer Season (2019, Spätphase 2021).

**K3 Grenzen:**
- Alle drei Schwellen liegen auf einem **Plateau**: B1 10–30 %, B2 3–7 %, B3 5–20 % liefern ähnliche Ergebnisse (Season-Anteil bei 3/3 18–34 %, erfasst 55–58 % der Season-Tage).
- ⇒ Die Vorschlagsschwellen 20 / 5 / 10 % stehen **nicht auf einer Messerschneide** und bleiben.

**K1 gut / schlecht je Bedingung** (oberes bzw. unteres Fünftel):

| | gut (Lift ≥ 1,5) | schlecht (Lift ≤ 0,5) |
|---|---|---|
| BTC 91 T | > +49 % (2,6) | +18 bis +49 % (0,2) |
| M2 J/J | > +12,6 % (3,7) | unter +5,3 % (0,0–0,2) |
| Stablecoins 91 T | > +53 % (3,1) | −1 bis +19 % (0,0–0,1) |
| **Netto-Liquidität FED 13 W** | **> +4,4 % (4,2), stärkste Einzelgröße** | −3 bis +4 % (0,0–0,2) |
| Fear & Greed | > 72 (2,5) | 25–40 und 54–72 (0,4) |
| **Breite** | **< 0,2 (1,7): Seasons starten aus niedriger Breite** | **> 0,6 (0,3): Endsignal** |
| ETH/BTC 91 T | trennt nicht | — |

**K4 Übergänge und Start:**
- **2020-11 (die große Season):**
  - M2 war 466 T, Stablecoins 574 T vorher an.
  - **BTC-Stärke kam als letzte dazu, 12 T vor dem Start.**
  - Der Stand fiel erst im Mai 2021; die Breite am Ende lag bei 0,82.
- **2020-04:** Stand 2 am Start (Geld an, BTC nach dem Corona-Crash noch schwach), BTC kam 58 T später dazu. Breite am Ende 0,60.
- ⇒ ***Start Altseason (ca.)*** = **das Geld ist seit Monaten an, und BTC-Stärke kommt dazu** (Wechsel auf 3 von 3).
- ⚠️ **BERICHTIGT 18.10.2026 (O47 Schritt 0, §59.5):** Mit vollständigen Stablecoins (DefiLlama fehlt vor 2020-10 die Omni-Kette) war B3 vor 2020-04 nur **28 T** an (nicht 357 T) und vor 2020-11 **244 T** (nicht 573 T). Der Vorlauf vor 2020-04 entstand erst nach dem Corona-Crash. *„Seit Monaten“* gilt nur für 2020-11.
- ⇒ ***Ende*** = Breite ≥ 0,6–0,8 (Überhitzung). Danach kann 3 von 3 noch Monate an bleiben (2021-08 bis 11: Fehlalarm in der Spätphase).

**K5 Fehlalarme (3/3 ≥ 14 T ohne Season):**
- 2019-08: BTC +106 %, eine reine BTC-Rally, Breite 0,05.
- 2021-08 bis 2021-11: Spätphase nach der Season, Breite 0,47–0,57.

**Ampel heute (Kurse bis 20.09.2026):**

| | Wert | Schwelle | vor 30 T |
|---|---|---|---|
| B1 BTC 91 T | **+27,2 %** ✔ | 20 % | +3,7 % (gerade erst eingeschaltet) |
| B2 M2 J/J | **+5,7 %** ✔ (knapp) | 5 % | +5,4 % |
| B3 Stablecoins 91 T | **−1,3 %** ✗ | 10 % | −4,4 % (steigt) |
| Breite | 0,51 (mittel) | | |

⇒ **Stand 2 von 3, aber im falschen Muster:**
- BTC läuft, das Geld ist schwach: M2 nur knapp über der Schwelle (2020: über +20 %), und es kommen **keine** Stablecoins zu.
- Diese Lage gab es seit 2019 nie. Die nächsten Verwandten (nur BTC; BTC + Stablecoins) führten **nie** zu einer Season.
- **Fachlich ist das kein Season-Vorlauf.**

### 36.5 Die kalibrierte Einteilung (Vorlage für die Ampel)

| Stufe | Muster | Bedeutung | Vorschlag Rolle L |
|---|---|---|---|
| **kalt** | 0–1 von 3 **oder** nur BTC **oder** BTC + Stablecoins ohne M2 | keine Season-Grundlage | kein Aufbau; laufender Preis je L-Bestand sichtbar |
| **Vorlauf** | **Geld an (M2 und Stablecoins), BTC noch schwach** | die Grundlage entsteht (2020) | Kandidatenliste bereit, erste kleine Tranche möglich |
| **Season-Klima** | **alle drei**, Breite noch < 0,6 | Season wahrscheinlich (26 % der Tage) | Aufbau in Tranchen, Mitnahme ×3 |
| **Überhitzung / Ende** | Breite ≥ 0,6 oder eine Bedingung fällt | Season endet | kein Neuaufbau, Mitnahme straffen |
| **ungewohnt** | Muster ohne Vorbild (heute: BTC + M2, keine Stablecoins) | keine Erfahrung | wie *kalt*, mit Hinweis |

⚠️ **Grenzen dieser Einteilung:**
- ein Zyklus (Leave-one-out bricht);
- Schwellen auf einem Plateau, aber nicht statistisch belegt;
- Netto-Liquidität wäre die stärkste Einzelgröße und gehört als **vierte Bedingung in Fassung n+1** (vorwärts zu prüfen, nicht jetzt nachträglich eingebaut).

Jeder Wechsel der Stufe wird vorwärts protokolliert.


## 37. Messplan K-H1 — Momentum-Einstieg je Klasse (Rolle K), VOR der Messung (08.10.2026)

Nutzer 08.10.: *„Ja, Messplan §37 vorbereiten, prüfen und gegenprüfen.“*

**Frage:** Bringt ein Kauf von Coins, die gegen BTC gerade **stark** sind, in den folgenden 30 T **mehr als BTC** und **mehr als ein beliebiger Coin derselben Klasse** am selben Tag? Und bleibt nach den Bitpanda-Kosten etwas übrig?

**Woher die Hypothese stammt:** aus der Vorprüfung §35 (2023). Dort hatte Momentum nur in Highcaps Richtung (H 1,84, M 1,05, S 0,83). Sie ist auf 2023 **gewählt**, aus 84 Feldern, also mit Auswahlrisiko. Das **Urteil** fällt deshalb ausschließlich ab 2024.

### 37.1 Prüfung und Gegenprüfung des Plans (`k37_machbarkeit.py` → `.txt`, Gegenprobe `k37_gegenprobe.py` **12/12**)

| | Ergebnis |
|---|---|
| **Teil 0 (R-R11)** | Vorprüfung exakt reproduziert: Richtung H **1,838** · M **1,050** · S **0,831** |
| Einstiege H (nur Anzahlen) | 2023: 114 in 11 Monaten, 27 Coins · **ab 2024: 344 in 32 Monaten, 36 Coins** |
| Einstiege M | 2023: 512 in 12 Monaten · **ab 2024: 1.211 in 32 Monaten, 208 Coins** |
| Nullwelt-Vorrat (Coins derselben Klasse ohne Signal) | H mindestens 7, im Median 15 je Tag · M mindestens 49 |
| bei Bitpanda handelbar | H 99 %, M 94 % |
| Gegenprobe | zweite Umsetzung (Tag für Tag statt Coin für Coin): dieselben Einstiege; keine überlappenden Haltezeiten; Bedingung am Signaltag immer erfüllt |

⇒ Mindestzahl (≥ 20 an ≥ 6 Monaten, §29.5) ist in beiden Klassen weit erfüllt.

### 37.2 Festlegungen (vorab; Rechnung `k37_messung.py`, Desktop, nur lesend)

| | Festlegung |
|---|---|
| Grundgesamtheit | Watchlist-Klassen des Monats (Umlauf Stufe 3), ohne BTC/ETH/SOL; Kurse bis 20.09.2026 |
| **Signal** | am Tagesschluss d: Relativstärke gegen BTC über 30 T im **oberen Fünftel** des Tagesquerschnitts (≥ 30 Coins mit Wert) **und** Klasse H bzw. M |
| Einstieg | Kauf zum Schluss d + 1 |
| **Ausstieg** | **Zeitgrenze 30 T** (Schluss d + 31); eingestellt → letzter Kurs. Die Zeitgrenze, weil die Marke keinen Zeitwert hat (§31.7) |
| Sperre | je Coin keine neue Position, solange eine offen ist |
| Zielgröße | Ertrag **gegen BTC** über dieselbe Haltedauer, (1 + r_Coin) / (1 + r_BTC) − 1, **brutto** (Regel 2) |
| Kosten (getrennt ausgewiesen) | Hin und Rück H **0,72 %**, M **1,76 %** (§32.1 D, aus deinen Bitpanda-Handeln) |
| Gewichtung | je Monat der Korb (Mittel seiner Einstiege), dann Mittel über die Monate |
| **Hypothesen** | **zwei**: K-H1-H (Haupt) und K-H1-M. **Mehrfachtesten:** je Prüfung Schwelle 0,975 statt 0,95 (Bonferroni) |
| **Trägt (ab 2024), je Klasse** | (1) Korb > 0, Block-Bootstrap über Monate (2.000, Blöcke zu 3) ≥ 0,975; (2) **Nullwelt:** an denselben Einstiegstagen gleich viele **zufällige Coins derselben Klasse ohne Signal**, gleicher Ausstieg (200), Rang ≥ 0,975; (3) **Spiegelprobe:** Richtung = (Anteil Läufe ×1,3 / Anteil Abstürze ≤ 1/1,3) der Einstiege geteilt durch dasselbe der Nullwelt > 1; (4) ≥ 20 Einstiege an ≥ 6 Monaten |
| zweiseitig | Korb < 0 und Bootstrap ≤ 0,025 → **SCHADET** (Momentum kehrt um) |
| **Lohnt nach Kosten** | zusätzlich zum Urteil: Korb **minus** Kosten der Klasse > 0 |
| Selbsttest | (a) Zufalls-Signal: gleich viele zufällige Coins der Klasse je Tag als „Signal“, 100 Welten → Fehlalarm ≤ 2,5 %; (b) gepflanzt: nur Einstiege mit späterem Vorsprung ≥ +10 % → muss tragen. Besteht (a) nicht → das Urteil gilt nicht |
| Auskunft (nach dem Urteil) | Jahre 2024/2025/2026; BTC-Lage am Signaltag (BTC 90 T steigt/fällt); Dominanz-Spitze (§33); Zeitgrenze 15 / 60 T; Marke X2; Umsatzschub und 90-T-Hoch statt Relativstärke; Weglassprobe ohne die 5 größten Beiträge; nur Bitpanda-handelbare Coins; **S** als Gegenprobe der Richtung (erwartet: schadet oder trägt nicht) |

### 37.3 Was aus jedem Ergebnis folgt (vorab)

| Ergebnis je Klasse | Folge |
|---|---|
| **trägt und lohnt nach Kosten** | **K-Einstiegssignal für diese Klasse:** Ereignis-Mail *„Momentum-Einstieg <Coin>: gegen BTC im oberen Fünftel; Ausstieg nach 30 T; gemessen: +x Pp gegen BTC, besser als Zufall“*, kleine Größe, Vorwärtsprotokoll. Bau erst nach Abstimmung (T-2) |
| **trägt, aber die Kosten fressen es** | kein Signal (wie der Kern, *verliert an den Kosten*); Auskunft in der Mail |
| **nicht entscheidbar** | Vorwärtsprotokoll |
| **trägt nicht / schadet** | kein Momentum-Einstieg in dieser Klasse; C2 (Listings) gewinnt an Gewicht |

⚠️ **Ehrliche Erwartung, vorab:**
- In H ist die Richtung 2023 deutlich (1,84). Seit 2024 fällt der Altmarkt aber durchgehend gegen BTC (−87 %, §30.2).
- Momentum *gegen* einen fallenden Gesamtmarkt kann tragen (relative Stärke), muss es aber nicht.
- Für M erwarte ich eher *trägt nicht*.


### 37.4 Ergebnis der Messung (08.10.2026, nach §37.2)

`k37_messung.py` → `.txt`, Gegenprobe `k37_messung_gegenprobe.py` **10/10**:
- Ertrag je Einstieg mit eigener Kursauswahl;
- Korb;
- Nullwelt **analytisch** (H −1,80 / M −6,15 Pp gegen gezogen −1,72 / −6,20);
- Spiegelprobe;
- Kosten.

Teil 0 bestanden; Selbsttest in beiden Klassen bestanden (Fehlalarm 0 %, gepflanzt erkannt).

| ab 2024 | Einstiege | Korb gegen BTC | Bootstrap | **Rang gegen Zufall derselben Klasse** | Spiegel | nach Kosten | **Urteil (vorab)** |
|---|---|---|---|---|---|---|---|
| **H** (Haupt) | 344 in 32 Monaten | −1,1 Pp | 0,28 | 0,72 (Zufall −1,7 Pp) | 0,76 | −1,8 Pp | **TRÄGT NICHT** |
| **M** | 1.211 | −6,2 Pp | 0,00 | **0,47** (Zufall −6,2 Pp) | 1,03 | −8,0 Pp | **SCHADET** (formal) |
| S (Gegenprobe) | 3.316 | −7,0 Pp | 0,00 | **0,00** | 0,83 | — | SCHADET |

**Was das heißt:**
1. **H: Die Richtung von 2023 (1,84) hielt ab 2024 nicht.** Momentum-Coins lagen nur unwesentlich besser als zufällige Highcaps (Rang 0,72) und stürzten häufiger ab (Spiegel 0,76). Die Wahl auf einem steigenden Jahr hat wieder nicht übertragen (wie §31.7).
2. **M: „Schadet“ heißt hier nicht, dass Momentum umkehrt.** Der Zufall derselben Klasse liegt genauso tief (Rang 0,47). Es ist die **ganze Klasse**, die gegen BTC verliert (−6 % je 30 T). Das vorab festgelegte Urteil bleibt, die Ursache ist die Klasse.
3. **S: Hier kehrt Momentum wirklich um.** Momentum-Coins liegen schlechter als **jeder** zufällige Smallcap (Rang 0,00). Das bestätigt *Pump & Dump*.
4. **Kürzer ist besser** (M: 15 T −2,8 / 30 T −6,2 / 60 T −11,8 Pp). Wer im fallenden Altmarkt länger hält, verliert mehr gegen BTC (wie §31.7).

**Auskunft (nach dem Urteil, Teilmengen, kein Test):**
- In H lagen Einstiege bei **fallendem BTC** bei +4,4 Pp (n 146), bei steigendem BTC bei −1,3 Pp.
- Einstiege nach einer **Dominanz-Spitze** (§33) lagen bei **+6,3 Pp** (n 71), sonst bei −0,8 Pp.
- Das passt zu §33: Nach einer Dominanz-Spitze erholen sich Altcoins eher, und die starken Highcaps zuerst.
- ⇒ Hypothese für Fassung n+1: *„H-Momentum nur nach Dominanz-Spitze“*. Auf 2024+ ist sie gefunden, also nur vorwärts prüfbar.

### 37.5 Folge (vorab §37.3) und Stand Rolle K

| | Folge |
|---|---|
| H trägt nicht | **kein Momentum-Einstieg in H** |
| M, S | kein Momentum-Einstieg; in S ausdrücklich nicht (Umkehr) |
| Rolle K insgesamt | **Mit Kurs-, Umsatz- und Terminmarktdaten gibt es ab 2024 in keiner Klasse einen belegten K-Einstieg.** K bleibt leer. Der stärkste Hinweis ist der **Kontext** Dominanz-Spitze (Ebene 2) für Highcaps; er geht ins Vorwärtsprotokoll |
| Nächster Schritt | **C2 Listings** als Auslöser (§38), der einzige noch offene Weg zu K, vor allem bei Smallcaps |


## 38. C2 — Börsen-Ankündigungen als Auslöser (Rolle K): Datenlage und Messplan VOR der Messung (08.10.2026)

Nutzer 08.10.: *„Ja, Messung laufen lassen, prüfen und gegenprüfen.“* (zu C2) — Plan vorab festgelegt und committet, dann gemessen.

### 38.1 Datenlage (geprüft, alle Quellen frei)

| Quelle | Inhalt | Tiefe | Schnittstelle |
|---|---|---|---|
| **Binance** Katalog 48 *New Cryptocurrency Listing* | Spot-Listings, **Futures-Starts** (Perpetual), neue Paare, Launchpool, Airdrops | 2.000 Meldungen bis **11/2019** | `cms/article/list` (wie E-1/O29), ohne Schlüssel |
| **Upbit** Kategorie *trade* | **neue Handelsunterstützung** (신규 거래지원, mit Markt KRW/BTC/USDT), Warnhinweise | 785 Meldungen bis **10/2017** | `api-manager.upbit.com/api/v1/announcements`, ohne Schlüssel |
| Stundenkurse | 537 + 116 Werte | ab 2023-01; **BTC stündlich erst ab 09/2023** | `stundenkurse(_alle).db` (Desktop und NB) |

⚠️ **Was messbar ist und was nicht:**
- Für ein **Binance-Spot-Listing** gibt es *vor* dem Listing keinen Binance-Kurs. Messbar ist nur *„nach dem Listing kaufen“* (Auskunft).
- Messbar mit Kursen *vor und nach* der Meldung sind **Futures-Starts** (der Coin handelt schon auf Binance Spot) und **Upbit-Listings** von Coins, die schon auf Binance handeln.
- **Coinbase** hat keine freie Listing-Historie: nicht Teil dieser Messung.

### 38.2 Festlegungen (vorab; `c2_lade.py` lädt nach `data/_c2/`, `c2_messung.py` rechnet, Desktop, nur lesend)

| | Festlegung |
|---|---|
| **C2-a (Haupt)** | **Binance Futures-Start:** Titel *„Binance Futures Will Launch … XYZUSDT … Perpetual“*; jedes genannte Kürzel (1000er-Vorsatz entfernt) mit Binance-Spot-Stundenkurs **≥ 90 T vor** der Meldung |
| **C2-b (Haupt)** | **Upbit-Listing:** Titel mit *신규 거래지원* und Markt *KRW*; Kürzel aus den Klammern; Coin mit Binance-Spot-Stundenkurs ≥ 90 T vor der Meldung |
| C2-c (Auskunft) | Binance-Spot-Listing *„Binance Will List … (XYZ)“*: Kauf 4 h nach dem ersten Binance-Kurs |
| **Einstieg** | Schluss der Stunde, die **4 h nach der Veröffentlichung** beginnt. Das ist realistisch bei Handel von Hand über Bitpanda. Auskunft: +1 h, +24 h; dazu der **verpasste** Ertrag von der Meldung bis +4 h |
| **Ausstieg** | **Zeitgrenze 7 T** (168 h); Auskunft 1 / 3 / 30 T |
| Zielgröße | Ertrag **gegen BTC** über dieselben Stunden, brutto; Kosten getrennt je Klasse (§32.1 D) |
| Klasse | Watchlist-Marktwert-Klasse des Monats; ohne Klasse → *unklassiert* (Kosten wie S) |
| Gewichtung | je Monat der Korb (Mittel seiner Ereignisse), dann über die Monate |
| **Nullwelt** | dieselbe Stunde, gleich viele **zufällige Coins derselben Klasse** ohne Meldung, gleicher Ein- und Ausstieg (200) |
| **Trägt (ab 2024), je Hypothese** | (1) Korb > 0, Block-Bootstrap über Monate ≥ 0,975 (**Bonferroni**, 2 Hypothesen); (2) Rang gegen die Nullwelt ≥ 0,975; (3) Spiegelprobe: Richtung (Lauf ≥ +15 % / Absturz ≤ −15 % gegen BTC binnen 7 T) gegen die Nullwelt > 1; (4) ≥ 20 Ereignisse an ≥ 6 Monaten |
| zweiseitig | Korb < 0 und Bootstrap ≤ 0,025 → **SCHADET** („sell the news“) |
| Lohnt nach Kosten | Korb minus Kosten der Klasse > 0 |
| Selbsttest | (a) Zufalls-Ereignis: gleich viele zufällige Stunden je Monat und zufällige Coins → Fehlalarm ≤ 2,5 %; (b) gepflanzt → muss tragen |
| 2023 | nur Auskunft (Training; BTC stündlich erst ab 09/2023) |

### 38.3 Was aus jedem Ergebnis folgt (vorab)

| Ergebnis | Folge |
|---|---|
| **trägt und lohnt** | **K-Signal „Listing“:** Ereignis-Mail binnen der Stunde (*„<Coin>: Futures-Start / Upbit-Listing; gemessen +x Pp gegen BTC in 7 T, besser als Zufall; Ausstieg nach 7 T“*). Abrufer stündlich am NB (Binance vorhanden über O29, Upbit neu, beide frei); Bau nach Abstimmung |
| trägt, frisst Kosten | kein Signal; die Meldung kommt als **Fakt** in die Mail (wie O29) |
| schadet | als Fakt mit Warnung (*„nach solchen Meldungen fiel der Coin gegen BTC“*); wichtig für den Bestand |
| nicht entscheidbar / trägt nicht | Vorwärtsprotokoll; Rolle K bleibt leer |


### 38.4 Ergebnis (08.10.2026, nach §38.2)

- `c2_lade.py`: 2.279 Binance- und 785 Upbit-Meldungen nach `data/_c2/`.
- ⚠️ **Korrektur am Lader vor der Messung:** Das Ende des Binance-Katalogs kommt als *leere Katalogliste* (`catalogs: []`) und galt zunächst als Fehler. Es wird jetzt ausdrücklich erkannt; echte Fehlantworten brechen weiter ab.
- `c2_messung.py` → `.txt`, Gegenprobe `c2_gegenprobe.py` **6/6**: Kürzel im Titel, Ertrag direkt aus SQL, Korb, *verpasst*, Klasse.

**Wer in die Messung kam (ab 2024):**

| | Meldungen | ohne Binance-Spot | Spot jünger als 90 T | gemessen |
|---|---|---|---|---|
| Futures-Start | 342 | 110 | 188 | **44** |
| Upbit-Listing (KRW) | 137 | 30 | 75 | **32** |

⇒ Ein Futures-Start begleitet meist ein **frisches** Listing. Gemessen werden die Fälle, in denen er einen schon gehandelten Coin trifft.

| ab 2024, Kauf 4 h nach der Meldung, 7 T | Korb gegen BTC | Bootstrap | **Rang gegen Zufall der Klasse** | Spiegel | verpasst bis +4 h (Median / Mittel) | **Urteil** |
|---|---|---|---|---|---|---|
| **C2-a Futures-Start** | −6,2 Pp | 0,26 | **0,00** (Zufall −2,6) | 0,72 (Absturz 64 %) | +1,6 % / +6,8 % | **TRÄGT NICHT** |
| **C2-b Upbit-Listing** | **−10,0 Pp** | 0,014 | **0,00** (Zufall −0,5) | **0,28** (Absturz 56 %) | **+12,0 % / +24,5 %** | **SCHADET** |
| C2-c Binance-Spot-Listing (Auskunft) | Mittel −8,4 % / Median **−16,9 %** | | | | | |

- Selbsttest (a) in beiden Fällen bestanden (0 %).
- (b) war nicht prüfbar: Es gab zu wenige Ereignisse mit ≥ +5 % (6 bzw. 2). Das schwächt nur ein positives Urteil, und keines ist positiv.
- Auskunft Futures-Start: Verzögerung und Haltedauer ändern nichts (+1 h −8,0 · +24 h −4,3 · 30 T **−20,1 Pp**).
- Auskunft Upbit: (+1 h −9,9 · 30 T −15,6 Pp).

### 38.5 Was das heißt

1. **Ankündigungen sind kein Kaufsignal, sondern das Gegenteil.**
   - Wer nach einer Meldung kauft, liegt nach 7 T schlechter als mit einem zufälligen Coin derselben Klasse, in beiden Fällen (Rang 0,00).
   - Bei **Upbit** ist der Anstieg nach 4 h schon gelaufen (Median **+12 %**, Mittel +24,5 %), danach wird er abgegeben: *sell the news*.
2. **Für deinen Bestand ist das eine nützliche Erkenntnis.**
   - **Ein Upbit-Listing eines gehaltenen Coins ist eine Verkaufsgelegenheit:** In den ersten Stunden +12 % (Median), danach −10 Pp gegen BTC in 7 T.
   - Ein **Futures-Start** auf einen gehaltenen Coin ging im Mittel mit −20 Pp gegen BTC in 30 T einher (mehr Leerverkäufer).
   - ⇒ Beide gehören als **Fakt mit Warnung** in die Bestandsmail. Die Erweiterung von O29 (heute nur Delisting, Monitoring) bleibt bei frei verfügbaren Quellen.
3. **Rolle K bleibt leer.**
   - Mit Kurs-, Umsatz-, Terminmarkt- und Ankündigungsdaten gibt es ab 2024 **keinen** belegten Einstieg für Einzelausbrüche.
   - Was es gibt, sind **Verkaufsanlässe** (Upbit, Futures-Start) und Mitnahme-Regeln.

### 38.6 Gesamtbild Spot nach §29–§38 (Stand 08.10.2026)

| | gemessen | Folge |
|---|---|---|
| **Einstieg Rolle K** | Momentum (§37), Ankündigungen (§38), Kursmerkmale (§35): **nichts trägt** | K ruht; Vorwärtsprotokoll H-Momentum nach Dominanz-Spitze |
| **Einstieg Rolle L** | Season-Ampel kalibriert (§36), Watchlist-Fortbestand (§25.6) | L **bedingt** über die Ampel; heute *ungewohnt* (BTC + M2 ohne Stablecoins) → kein Aufbau |
| **Führung** | Mitnahme ×3 trägt (§31); Marke ohne Zeitwert, kurze Haltedauer wirkt | Mitnahme je L-Bestand; kurze Haltedauer |
| **Bestand** | Preis −45 %/Jahr gegen BTC (§33); Upbit-Listing und Futures-Start als **Verkaufsanlass** (§38) | Fakten mit Warnung in die Bestandsmail; Rolle je Coin durch dich |
| **Daten / Betrieb** | Nachlader M2, Stablecoins, BTCDOM, Binance-Katalog 48, Upbit, alle frei; O26 für 11 Bestände außerhalb Binance | Bau nach Abstimmung (T-2, nach Hebel P5) |


## 39. Bauumfang Spot — Vorlage zur Abstimmung Punkt für Punkt (09.10.2026; ersetzt den Zuschnitt von O28 §28)

Nutzer 08.10.: *„Ja, Bauumfang Spot vorbereiten, prüfen und gegenprüfen. Hinweis: mit mir Punkt für Punkt abstimmen, auch was mit den Einstiegen ist und den Rollen.“*

**Grundsatz:**
- Gebaut wird nur, was **gemessen trägt** oder ein **Fakt** ist.
- Was nicht trägt, wird **nicht** gebaut, auch nicht „zur Sicherheit“.
- Jeder Punkt nennt seine Grundlage, die Datenlage am NB und den Anschluss an bestehenden Code (Regel *bestehendes Schema zuerst*).
- Bau erst **nach Hebel P5 (10.10.)** und nach deinem Ja je Punkt (T-2).

**Was sich gegenüber §28 ändert:**
- Die Monatsmail bleibt, wird aber zur **Bestandsmail mit Rollen, Preis und Ampel**.
- Neu dazu: **Ereignis-Mails** (Stufenwechsel, Mitnahme, Verkaufsanlass).
- **Kein** Einstiegssignal für Einzelcoins (gemessen: nichts trägt).

### Block A — Rollen und Einstiege

| # | Inhalt | Grundlage | NB-Daten | Anschluss | Aufwand |
|---|---|---|---|---|---|
| **A1** | **Rollen im Bestand:** je Coin *Kern / L Season-Option / Abbau* (K ruht), dazu **Starttag** der Führung. Zuteilung durch dich, das System schlägt vor | §30.9 E-86, §34, §36.1 | `holdings` vorhanden, **ohne** Rolle und Starttag | Spalten an `holdings` (additiv) oder eigene Tabelle `spot_rolle`; App-Tab zum Setzen | mittel |
| **A2** | **Rollen-Vorschlag je Coin** (einmalig jetzt, dann monatlich): Klasse, Fortbestand-Rang, Abstand zum Hoch, laufender Preis gegen BTC, Verkaufsanlässe → Vorschlag *L* oder *Abbau* mit Begründung in ganzen Sätzen | §25.6, §33.4, §38.5 | Kurse ✔ (Binance-Bestand), Prod-Kurse ✔ (11 außerhalb), Klasse über O26 (D5) | neu `agent/spot_rollen.py`, liest nur | mittel |
| **A3** | **Einstieg Rolle L = Stufe der Season-Ampel**, kein Coin-Signal. Bei *Vorlauf* / *Season-Klima*: Kandidatenliste (Watchlist-Fortbestand, bei Bitpanda handelbar, Kosten je Klasse), Aufbau in Tranchen auf deine Freigabe | §36.4–36.5 | siehe C1/D1 | Kandidatenliste aus der Watchlist (W6) | klein |
| **A4** | **Einstieg Rolle K: keiner.** Gemessen §35, §37, §38. Nur ein **Schatten-Protokoll** der Hypothese *H-Momentum nach Dominanz-Spitze* (§37.4), ohne Mail | §37.5, §38.6 | Kurse ✔, BTCDOM ✘ (D1) | Vorwärtsprotokoll (D7) | klein |
| A5 | ~~alte Spot-Kette stilllegen~~ — **erledigt** seit 05.10. (`spot_kette_angehalten: true`, E-67) | — | — | — | — |
| **A6** | **O19:** Die Stop-Nachzieh-Sammelmail **je Signal** für Spot wird durch B1 ersetzt und für Spot abgeschaltet. Der Hebel bleibt unberührt. *Wer schreibt/liest noch?* wird vor dem Abschalten geprüft | §31.7 (Marke ohne Zeitwert), O19 | — | `ausstiegs_job` | klein |

### Block B — Führung und Bestand

| # | Inhalt | Grundlage | NB-Daten | Anschluss | Aufwand |
|---|---|---|---|---|---|
| **B1** | **Mitnahme ×3 je L-Position:** Kurs ≥ 3 × Kurs am Starttag → Ereignis-Mail *„Hälfte verkaufen“* mit gemessener Begründung (+5,5 Pp gegen Halten, besser als Zufall; Hinweis: niedrigere Ziele waren ab 2024 besser, die Stufe wird nicht nachträglich getauscht) | §31.6 | Kurse ✔ | `agent/positionsfuehrung.py` (eine Position je Symbol) | klein |
| **B2** | **Laufender Preis je Bestand** gegen BTC (30 / 90 / 365 T) und für L der Jahrespreis im Klima (≈ −45 %) | §33.4 | Kurse ✔ | `positionsfuehrung` | klein |
| **B3** | **Verkaufsanlässe je gehaltenem Coin, sofort per Mail:** Upbit-Listing (*erste Stunden +12 %, danach −10 Pp in 7 T*), Futures-Start (*−20 Pp in 30 T*), Delisting/Monitoring (O29) | §38.4–38.5, E-1 | O29-Abruf ✔ (Kataloge 161/49), Katalog 48 ✘, Upbit ✘ (D2) | `agent/binance_ankuendigungen.py` erweitern | mittel |
| **B4** | **Abbau:** keine gemessene Regel. Vorschlag: Verkauf beim nächsten Verkaufsanlass (B3) oder in Tranchen; du entscheidest je Coin | — (offen) | — | — | klein |

### Block C — Fakten und Mails

| # | Inhalt | Grundlage | NB-Daten | Anschluss | Aufwand |
|---|---|---|---|---|---|
| **C1** | **Season-Ampel** (B1 BTC 91 T, B2 M2 J/J, B3 Stablecoins 91 T; Kontext Breite, Dominanz-Spitze, Netto-Liquidität): Stufe *kalt / Vorlauf / Season-Klima / Überhitzung / ungewohnt*, Verlauf 12 Monate, im App-Tab und oben in jeder Spot-Mail; **Ereignis-Mail bei Stufenwechsel** | §34, §36.4–36.5 | BTC ✔; M2 in `macro_snapshot` ✔ (Verlauf zu prüfen); Stablecoins nur Momentanwert ✘ (D1) | neu `agent/season_ampel.py` | mittel |
| **C2** | **Bestandsmail monatlich** (statt der reinen Watchlist-Mail): je Coin Rolle, Klasse, Preis, Fortbestand, Mitnahme-Stand; dazu Watchlist je Klasse als Information | §28 W6, §29.6 | ✔ | Mail-Entwurf §26/§27 | mittel |
| **C3** | **Dominanz-Spitze als Fakt** (*„in 7 von 16 Fällen folgte binnen 45 T eine Alt-Rally, sonst in 27 % der Tage“*) | §33.4 | BTCDOM ✘ (D1) | in C1 | klein |

### Block D — Daten und Betrieb

| # | Inhalt | NB heute | was zu tun ist (alles frei) | Aufwand |
|---|---|---|---|---|
| **D1** | Nachlader **Stablecoin-Verlauf** (DefiLlama `stablecoincharts/all`, ein Abruf, ganzer Verlauf), **BTCDOM** (Binance-Futures-Kerzen), M2-Verlauf (FRED, wie `api/macro.py`) | Stablecoins nur Momentanwert (`externe_reihe`), BTCDOM ✘ | täglicher Job, Ablage wie `externe_reihe` | klein |
| **D2** | **Ankündigungen:** Binance-Katalog 48 in den O29-Abruf, **Upbit** neu (freie Schnittstelle) | O29 ✔ (161/49) | stündlich, Ablage wie O29 | mittel |
| **D3** | **Stammdatei** Allzeithoch, Datum des Hochs, erster Kurs (W2) | Betriebskopie nur 500 T ✘ | einmal aus der Messbasis, am NB fortschreiben | klein |
| **D4** | **TVL-Verlauf** (W3t, Merkmal F9 der Rangliste) | ✘ | DefiLlama, monatlich | klein |
| **D5** | **O26 Brücke** über die Asset-ID (11 Bestände außerhalb Binance; Klasse aus dem CoinGecko-Marktwert) | Katalog, Salden, `price_cache` ✔ | wie §28.4 | mittel |
| **D6** | **Kosten je Klasse** als Konstanten (H 0,36 / M 0,88 / S 3,20 % je Seite), jährlich aus deinen Bitpanda-Handeln nachgemessen | Export 03.08. | — | klein |
| **D7** | **Vorwärtsprotokoll:** Ampel-Wechsel, Rollen, Mitnahme-Auslösungen, Verkaufsanlässe, K-Schatten | — | eigene Tabelle | klein |
| **D8** | **Betriebsprüfung** B1–B9 am NB, Pull, Neustart, Teilexport; Kontrollen K-SP-* | — | je Block | je Block |

### Block E — was NICHT gebaut wird (gemessen)

| | warum |
|---|---|
| Einstiegssignale je Coin (Momentum, Listings, Kursmerkmale, Watchlist-Eintritt) | §29, §35, §37, §38: nichts trägt ab 2024 |
| Marke X2 als Ausstiegsregel | §31.7: kein Zeitwert gegen Zufall |
| Zeitpunkt-Regeln (Boden, MACD, Liquidität als Auslöser) | §15–§20 |
| Kostenpflichtige Quellen | Projektregel |

### Reihenfolge (Vorschlag)

| | |
|---|---|
| **Stufe 1** | A1, A2, B1, B2, B3 (mit D2), C1 (mit D1), C2, D5, D6, D7, D8 — das ist der Teil, der dir **heute** hilft: dein Bestand mit Rolle, Preis, Mitnahme, Verkaufsanlässen und Ampel |
| Stufe 2 | A3 (Kandidatenliste), A4 (Schatten), C3, D3, D4, A6 |

### 39.1 Abstimmung Block A (09.10.2026; E-89)

Nutzer 09.10.: *„A1 (a) – für K brauchen wir vorher eine Lösung, welche funktioniert. A2 – OK. A3 – wie und wo trage ich die Rolle ein, welche gibt es, u. U. eine Default-Rolle ab Start? A4 – bin ich nicht glücklich, hier sollten wir soweit möglich eine Lösung finden. A5 – JA. A6 ja mit B1.“*

| Punkt | Stand |
|---|---|
| **A1** | ✔ **(a)** gemeinsamer Starttag für den Altbestand (Tag der Inbetriebnahme), neue Käufe ab Kauftag. Rollen Kern / L / Abbau. **K erst, wenn eine Lösung funktioniert** (→ A4) |
| **A2** | ✔ Rollen-Vorschlag je Coin, du entscheidest; monatlich nur Hinweis, nie automatische Änderung |
| **A3** | ◐ Grundsatz (L nur über die Ampel) nicht widersprochen. **Offen:** wo und wie die Rolle eingetragen wird, welche Rollen es gibt, Default ab Start → Vorschlag §39.2 |
| **A4** | ⛔ *nur Schatten* reicht nicht. **Auftrag: eine funktionierende K-Lösung suchen**, soweit möglich → §39.3 |
| **A5** | ✔ nichts zu tun (alte Kette seit 05.10. aus) |
| **A6** | ✔ O19 für Spot abschalten **gleichzeitig mit B1**, vorher Leser/Schreiber prüfen |

### 39.2 Vorschlag zu A3 — Rollen eintragen, Default ab Start

| | Vorschlag |
|---|---|
| **Wo** | App, Tab *Portfolio*: Doppelklick auf die Position öffnet den vorhandenen Dialog (heute manueller Einstand, `ui/portfolio.AvgBuyPriceDialog`), erweitert um **Rolle** und **Starttag** |
| **Rollen** | **Kern** (BTC, ETH, SOL; Akkumulation) · **L Season-Option** · **Abbau** · **offen** (noch nicht entschieden) · später **K**, sobald es eine Lösung gibt (§39.3). Aktien, ETFs und Stablecoins (EURCV) bekommen keine Spot-Krypto-Rolle |
| **Default ab Start** | BTC, ETH, SOL automatisch **Kern**. Alle anderen Krypto-Bestände und jeder Neuzugang: **offen**. *Offen* wird **wie L geführt** (Mitnahme ×3, Preis gegen BTC, Verkaufsanlässe, also nur Schutz und Information) und steht in der Bestandsmail **oben** mit dem Rollen-Vorschlag (A2), bis du entscheidest |
| **Warum nicht der Vorschlag als Default** | Dann entschiede das System still für dich (A2: du entscheidest). *Offen* lässt nichts durchfallen und entscheidet nichts |
| **Starttag** | Altbestand: der gemeinsame Tag der Inbetriebnahme (A1 a); Neuzugang: der Tag, an dem der Abgleich ihn zuerst sieht; im Dialog änderbar |
| **Ablage** | eigene Tabelle `spot_rolle` (Symbol, Rolle, Starttag, gesetzt am, Quelle *Vorgabe/Nutzer*), geschrieben **nur** aus dem Dialog und beim ersten Erkennen eines Bestands (*offen*/*Kern*) |

### 39.3 Auftrag K-Lösung (A1/A4) — was noch offen ist und messbar wäre (Vorschlag, noch kein Messplan)

**Bisher gemessen, trägt nicht** (ab 2024): Kursmerkmale (§35), Momentum je Klasse (§37), Ankündigungen (§38), Watchlist-Eintritt (§29).

**Noch nicht geprüft, mit freien Daten messbar:**

| # | Idee | warum sie Aussicht hat | Datenlage | Haken |
|---|---|---|---|---|
| **K-1** | **Rally-Einstieg (Ebene 2):** nach einer **Dominanz-Spitze** die stärksten H/M-Coins kaufen, Zeitgrenze 3–6 Wochen | Die Dominanz-Spitze ist der einzige Hinweis über dem Zufall (Lift 1,65, §33); Rallyes dauern 3–9 Wochen (§32); H-Momentum nach Spitze +6,3 Pp (§37) | BTCDOM ab 2023, Kurse ✔ | nur 16 Signale seit 2023 → ein Urteil braucht Vorwärtsdaten; ein Teil ist auf 2024+ gefunden |
| **K-2** | **Gegenprobe der Rückschau auf 2023:** *H-Momentum nach Dominanz-Spitze* auf dem Jahr prüfen, auf dem es **nicht** gefunden wurde | eine unabhängige Periode, wenn auch klein | ✔ | 2023 ist ein Aufwärtsjahr, nur wenige Signale |
| **K-3** | **Ruhiger Boden als K:** tief gefallen **und** ruhig (Richtung 1,90 auf 2023, §35) mit Zeitgrenze 30 T, Urteil ab 2024 | auf 2023 gewählt, ab 2024 noch ungeprüft = sauberer Test | ✔ | eher L-artig; kann zu langsam für K sein |
| K-4 | **Kosten-bewusste Fassung:** nur Klasse H (0,36 % je Seite) | jede K-Regel scheiterte zusätzlich an den Kosten | ✔ | — |

⇒ **Vorschlag Reihenfolge:**
1. K-3: sauberer Test, schnell.
2. K-1 + K-2: der Weg mit der meisten Aussicht, aber wenig Fälle.
3. Wenn eines trägt, wird **K** eine Rolle mit eigener Führung (Zeitgrenze statt Marke, §31.7).
4. Trägt nichts, bleibt K ruhend, und der Schatten aus A4 läuft vorwärts weiter.

Messplan je Kandidat vorab, Nutzer-Ja.

### 39.4 A3 entschieden — Default L, kein Pflichteintrag (09.10.2026; E-90)

Nutzer 09.10.: *„A3 ja so“* · *„Nur zur Default-Frage als deine Expertenmeinung – nachdem wir nur Kern BTC, ETH und SOL führen (starr) und sonst nur L-Rollen haben als Backup, finde ich es aktuell nicht sinnvoll, manuell einzutragen, oder?“*

**Expertenmeinung: zugestimmt.**
- Echt zu entscheiden ist heute nur *L oder Abbau*.
- Abbau braucht keinen Eintrag: Der Verkauf bei Bitpanda **ist** die Entscheidung, und die Position verschwindet im Abgleich.

| | gilt ab jetzt (ersetzt §39.2 *Default offen*) |
|---|---|
| Kern | BTC, ETH, SOL **fest** |
| alle übrigen Krypto-Bestände und Neuzugänge | **L** automatisch, Starttag = Tag der Inbetriebnahme bzw. erster Abgleich (A1 a) |
| Abbau | nur als **Vorschlag** in der Bestandsmail (A2) mit dem **laufenden Preis gegen BTC** (L heute rund −45 %/Jahr); du handelst bei Bitpanda |
| Rollen-Dialog im Portfolio | **zurückgestellt** bis es eine zweite echte Wahl gibt (K mit Lösung) → Stufe 2 |


### 39.5 Block B — Prüfung vor der Abstimmung (09.10.2026, nach K-3)

Nutzer 09.10.: *„Ja, Block B Punkt für Punkt vorlegen“*. Jeder Punkt wurde vorher gegen die Messung und gegen den Code geprüft.

**B1 Mitnahme ×3 — nachgerechnet aus `fb_messung` (ab 2024, Z1 ×3):**

| | |
|---|---|
| Reproduktion | Korb **+5,50 Pp** genau wieder |
| was die Zahl ist | Mittel über **alle** 1.593 L-Positionen (ohne Auslösung d = 0) |
| ausgelöst | **146 = 9,2 %** (S 85 · M 40 · H 21) |
| je Auslösung gegen Halten | Mittel **+58,5 Pp** · Median **+89,1 Pp** · in 87 % besser |
| Verlauf | Verkauf im Median nach 118 T bei ×3,37; Fensterende im Median ×1,62 |
| gegen BTC (Auslösungen) | mit Regel Median +65,7 % · Halten +1,3 % |
| Erlös in der Messung | **liegt still** (Dollar, kein Wiedereinstieg). Wohin er geht, ist nicht gemessen (Frage B-6) |
| Bezug | Kurs in Dollar am **Starttag**, Fenster **365 T**, Tagesschluss, Verkauf am Folgetag |

Befunde aus der Prüfung:
1. ⚠️ **Grundgesamtheit:** Gemessen wurde auf **L-Kandidaten** (oberstes Fünftel der Watchlist, monatliche Starttage). Gelten soll es für den **ganzen Bestand** (E-90: alles außer Kern ist L).
   - Nach der stehenden Regel *Betrieb und Messung dieselbe Grundgesamtheit* ist das vor dem Bau nachzuweisen.
   - Gleiche Regel, keine neue Wahl: eine Prüfung der Übertragbarkeit, keine neue Hypothese.
2. **Fenster:** Gemessen ist eine Einheit von 365 T ab Starttag. Folgerung für den Betrieb (fachlich, keine Wahl): Läuft das Fenster ohne Auslösung ab, beginnt ein neues mit neuem Startkurs. Nach einer Mitnahme läuft der Rest bis zum Fensterende, dann ebenso ein neues Fenster.
3. ⚠️ **Lehre H15:** `agent/positionsfuehrung.py` wird heute nur aus `rollen_lauf` (seit 05.10. angehalten) und `hebelfuehrung` aufgerufen. B1 darf **nicht** an der angehaltenen Kette hängen und braucht einen eigenen Lauf.
4. 11 Bestände außerhalb Binance: Für ×3 genügen Startkurs und heutiger Kurs (`price_cache`). Gemessen sind sie nicht (keine Kurse in der Messbasis).

**B2 Preis gegen BTC:** Fakt. Für Binance-Bestände aus der Betriebskopie (500 T ✔). Für die 11 außerhalb wächst die Reihe ab dem Starttag; ein Nachladen von 365 T über CoinGecko frei (D5) ist möglich.

**B3 Verkaufsanlässe — Quellen wie gemessen (`c2_lade.py`):** Binance-Katalog **48** und die Upbit-Schnittstelle `api-manager.upbit.com/api/v1/announcements`, beide frei. O29 (`binance_ankuendigungen.py`) liest heute nur 161/49 und schreibt nur in die **REGEL0-Mail** (Hebel), nicht für den Spot-Bestand.

| Anlass | gemessen (§38.4) | Stärke als Verkaufsanlass |
|---|---|---|
| **Upbit-Listing** | 7 T −10,0 Pp gg. BTC, Bootstrap 0,014, Rang 0,00 → **SCHADET** (n 32) | **belegt**: in den ersten Stunden Median +12 %, danach Abgabe |
| Futures-Start | 7 T −6,2 Pp, Bootstrap 0,26, Rang 0,00; 30 T −20,1 Pp → **trägt nicht** (n 44) | schwächer: schlechter als Zufall derselben Klasse, aber nicht sicher unter null |
| Delisting / Monitoring | E-1 nach Vorabregel **nicht** getragen | Fakt |

- Gemessen ist der Zeitpunkt der **Meldung** (Kauf +1 h / +4 h). Der Betrieb muss mindestens stündlich abrufen.
- ⚠️ Eine Binance-Meldung gilt für **Binance**. Gehalten wird bei **Bitpanda**: Gemessen ist die Kurswirkung, nicht die Handelbarkeit bei Bitpanda.

**B4 Abbau:** keine gemessene Regel. Fakten: L kostet im Klima ≈ −45 %/Jahr gegen BTC (§33.4), ×3 löst nur in 9 % aus (oben), Kosten S 3,2 % je Seite (§32.1).

### 39.6 Block B abgestimmt (09.10.2026; E-91) und Übertragbarkeit B1 vorab

Nutzer 09.10.: *„B1 ja mit Prüfung, B2 ja, B3 ja, B4 ja. Hinweis: Wir bewegen uns wieder auf den NEWSLETTER-Weg zu. Grundsätzlich finde ich zusätzliche Information gut, aber ohne konkrete Ableitung auf eine Handlung finde ich diese nicht sinnvoll. Bei 30+ Assets ist das nur Arbeit.“*

**Übertragbarkeit B1 (vorab, `fb_uebertrag.py`, Desktop, nur lesend):**
- Regel unverändert aus §31 (Z1 ×3, 50 %, Fenster 365 T, Nullwelt, Urteil, Bootstrap); **keine neue Wahl**.
- Teil 0: das obere Fünftel muss +5,50 Pp wiedergeben, sonst Abbruch.
- **Haupt:** alle Watchlist-Coins des Starttags **ohne Kern**, ab 2024, also genau der Kreis, für den B1 im Betrieb gilt.
- Urteil wie §31.3; Selbsttest (a).
- Auskunft: nur außerhalb des oberen Fünftels; je Klasse; je Jahr.

| Ergebnis | Folge (vorab) |
|---|---|
| trägt | B1 gilt für den ganzen L-Bestand |
| trägt nicht / nicht entscheidbar | B1 nur für Coins, die am Starttag im oberen Fünftel stehen; für die übrigen keine Mitnahme-Mail |
| schadet | für die übrigen ausdrücklich keine Mitnahme |


**Ergebnis Übertragbarkeit B1** (`fb_uebertrag.py` → `.txt`, Gegenprobe `fb_uebertrag_gegenprobe.py` **4/4**: eigene Schleife je Position aus Rohkursen, Auslösung und d an allen 7.819 Positionen gleich):

| ab 2024, Z1 ×3 | Positionen | ausgelöst | Korb gg. Halten | Bootstrap / Rang | je Auslösung Median | Urteil |
|---|---|---|---|---|---|---|
| Teil 0 oberes Fünftel (§31) | 1.593 | 9,2 % | +5,50 Pp | 1,00 / 1,00 | +89 Pp | reproduziert |
| **ALLE ohne Kern (Betrieb)** | **7.819** | **7,1 %** | **+4,87 Pp** | **1,00 / 1,00** | **+97 Pp** (besser in 89 %) | **TRÄGT** |
| Auskunft: nur außerhalb des Fünftels | 6.226 | 6,6 % | +4,71 Pp | 1,00 / 1,00 | +99 Pp | trägt |

- Selbsttest (a): Fehlalarm **0 %**.
- Je Klasse: H +5,4 · M +1,2 · S +6,0 Pp. Je Jahr: 2024 +6,1 · 2025 +3,3 Pp (schwächer, wie in §31).

⇒ **Folge (vorab): B1 gilt für den ganzen L-Bestand.**

### 39.7 Neusortierung nach dem Handlungsgrundsatz (E-91)

**Grundsatz** (Nutzer 09.10.; zweites Mal nach E-85):
- Eine **Mail** enthält nur **Handlungen**: *welcher Coin · was tun · bis wann · warum (gemessen, mit Belegstufe)*.
- Alles ohne Handlung steht **nur im App-Tab** zum Nachschlagen oder als Kontext **innerhalb** einer Handlungszeile.
- Ohne Handlung gibt es **keine** Mail, auch nicht monatlich.

| Punkt | Handlung | Belegstufe | wohin |
|---|---|---|---|
| **B1 Mitnahme ×3** | *„Hälfte von X verkaufen, heute“* | **trägt** auf dem ganzen Bestand (+4,9 Pp, je Auslösung Median +97 Pp) | **Ereignis-Mail** (Tagesschluss) |
| **B3 Upbit-Listing** eines gehaltenen Coins | *„X in den nächsten Stunden verkaufen“* | **Halten schadet** (−10 Pp gg. BTC in 7 T, Rang 0,00; erste Stunden +12 %) | **Ereignis-Mail sofort** (stündlicher Abruf) |
| B3 Futures-Start | keine eigene; gehört zum Abbau (unten) | trägt nicht (Bootstrap 0,26), schlechter als Zufall der Klasse | Zusatz in der Abbau-Zeile + App; Vorwärtsprotokoll |
| B3 Delisting / Monitoring | keine eigene | E-1 nicht getragen | Zusatz in der Abbau-Zeile + App |
| **B4 Abbau** → **Abbau-Reihenfolge** | *„Wenn du abbaust: zuerst X, Y, Z“* | **abgeleitet aus der getragenen Ordnung der Watchlist** (§25.6): Der Saldo (*verdoppelt* minus *−70 % oder eingestellt*, 12 Monate) ist **gegen die Klasse** gemessen, die Fünftel summieren sich um null, die Dosis ist in **beiden** Epochen monoton → das untere Fünftel liegt darunter: **E2 −6,5 Pp · E3 −16,3 Pp**. ⚠️ Das Fünftel 1 ist **nicht eigens** gegen eine Nullwelt geprüft | **Ereignis-Mail**, wenn ein gehaltener Coin am Monatsstichtag ins untere Fünftel fällt; einmalig eine **Erstliste** bei Inbetriebnahme |
| B2 Preis gegen BTC | keine | Fakt | App + Kontext in jeder Handlungszeile |
| C1 Season-Ampel | nur beim Wechsel in *Vorlauf / Season-Klima*: *„L aufbauen: Kandidaten …“* (A3, Stufe 2) | kalibriert (§36) | App; Mail **nur** beim Wechsel in eine Stufe mit Handlung (heute: keine) |
| **C2 Monatliche Bestandsmail** | — | Newsletter | **entfällt**, ersetzt durch den App-Tab *Spot-Bestand* |
| C3 Dominanz-Spitze | — | Fakt | App (Kontext der Ampel) |

**Wirkung auf die Menge** (Schätzung aus der Messung, kein Versprechen):
- B1 löst je Coin und Jahr in rund 7 % aus. Bei 30 L-Coins sind das etwa **2 Mails im Jahr**.
- Upbit-Listings gehaltener Coins: einige wenige im Jahr.
- Abbau: Wechsel ins untere Fünftel monatlich, meist 0 bis 2 Coins.


### 39.8 Neusortierung bestätigt · Block C/D geprüft (09.10.2026)

Nutzer 09.10.: *„Ja, Neusortierung bestätigt – weiter mit Block C/D. Hinweis: Die Monatsmail wäre interessant, wenn diese eine laufende Entwicklung mit Informationen zum Bestand enthält, konkrete Informationen. Nur als Option vormerken.“* → Plan **O35** (Option, nicht im Bauumfang).

**Prüfung gegen Code und NB-Datenlage (§27.3/§27.5):**

| Befund | Wirkung |
|---|---|
| Die Abbau-Reihenfolge (B4) braucht den Watchlist-Wert = **F1 Tiefe, F2 Dauer seit Hoch, F8 Alter, F9 TVL gegen Kurs** (`wl_messung.WAHL`) | F1/F2/F8 brauchen die volle Kursgeschichte → **D3 Stammdatei ist Pflicht** (vorher Stufe 2). F9 → **D4 TVL-Verlauf** ist Pflicht, sonst rangiert der Betrieb anders als gemessen (37 % der Coins haben TVL) |
| Ampel B2 M2: Messung `fredgraph.csv?id=M2SL` mit Verzug 35 T; der Betrieb hat `api/macro.py` (FRED mit Schlüssel, M2SL) | D1: M2-Verlauf aus derselben Reihe, Verzug 35 T wie gemessen |
| Ampel B3 Stablecoins: Messung DefiLlama `stablecoincharts/all` mit Verzug 1 T; am NB schreibt `externe_reihen_job` nur den Tageswert `stablecoin_angebot_usd` | D1: Nachlader mit dem ganzen Verlauf aus **derselben** Quelle |
| BTCDOM: am NB nicht vorhanden (`richtung_historie.db` fehlt mit Absicht) | wird nur für C3 (App) und K-1 gebraucht → **Stufe 2** |
| Ampel-Mail *„L aufbauen“* braucht die Kandidatenliste A3 (bisher Stufe 2) | **A3 zieht mit C1 nach vorn**, sonst hat die Mail keine konkrete Handlung |
| Bestände außerhalb Binance (KAS, MORPHO, BRETT, SUPRA, MON, CANTON, ASTER, XDC, PLUME) | B1 über Prod-Kurse (D5). Für B4 nur **eingeordnet** in die Binance-Zellen, nicht gemessen → in der Zeile so benannt |
| Ablage | eigene Datei `data/spot_betrieb.db` (wie `regel0_signale.db`), **nicht** die Produktion; `holdings` nur lesend |


### 39.9 Block C/D abgestimmt · Messung D4 und Abdeckungsgrad vorab (09.10.2026)

Nutzer 09.10.: *„1. ja 2. ja messen, prüfen und gegenprüfen 3. ja – Abdeckungsgrad wäre jedenfalls wichtig. Das Konzept hört sich nicht schlecht an; bitte nach den Messungen und deiner fachlichen Bewertung das Konzept noch einmal mit mir auf Herz und Nieren prüfen.“*

Damit gilt: C1–C4 und D1–D8 wie §39.8, Reihenfolge 1–5.

**Messung D4 (`d4_wirkung.py`, Desktop, nur lesend, Grundlage `mk_messung` §25):**

| | Festlegung |
|---|---|
| Teil 0 (R-R11) | Dosis §25.6 mit vollem Wert (F1, F2, F8, F9) wiedergeben: E2 −6,5 · −4,0 · −0,7 · +0,3 · +10,5 / E3 −16,3 · −6,7 · +3,2 · +5,5 · +13,6 (± 0,15 Pp), sonst Abbruch |
| Wirkung | Wert **ohne F9** (F1, F2, F8). Je Epoche: Anteil der Anker mit anderem Fünftel (alle / nur Coins mit TVL); unteres Fünftel: wie viele verlassen es, wie viele kommen hinzu |
| **entscheidet** | Dosis ohne F9: Ist das **untere Fünftel in E2 und E3 das schlechteste der fünf und < 0**, trägt B4 auch ohne F9 → **D4 darf hinter B4 rücken**; die B4-Zeile sagt dann *„vorläufig ohne TVL-Merkmal“*. Sonst bleibt D4 Pflicht vor B4 |
| Auskunft | Dosis ohne F9 vollständig; Wechselanteile |

**Abdeckungsgrad (gleiches Skript):**
- **Bestand:** 23 Krypto-Bestände ohne Kern laut NB-Teilexport 09.10. 06:47 (ALGO, ASTER, AVAX, BEAMX, BIO, BRETT, CANTON, CT, INJ, KAIA, KAS, LINK, MON, MORPHO, NEAR, PLUME, QNT, SUI, SUPRA, TURBO, W, XDC, XLM).
- Je Coin am letzten Monatsstichtag: im Watchlist-Universum (Binance-Spot, Marktwert-Klasse)? Welche der vier Merkmale bekannt? Fünftel mit und ohne F9. Kurs für B1 aus Binance oder nur aus Prod (D5)?
- **Universum** ab 2024: Anteil der Anker mit F9 bekannt, mit allen vier Merkmalen bekannt.


**Ergebnis D4 und Abdeckung** (`d4_wirkung.py` → `.txt`, Gegenprobe `d4_gegenprobe.py` **5/5**: eigene Perzentile je Zelle, eigener Wert und Saldo; Fünftel an allen Ankern gleich):

| | E2 (2021–23) | E3 (ab 2024) |
|---|---|---|
| Teil 0 Dosis voller Wert | −6,5 · −4,0 · −0,7 · +0,3 · +10,5 ✔ | −16,3 · −6,7 · +3,2 · +5,5 · +13,6 ✔ |
| **Dosis ohne F9** | **−7,3** · −3,2 · −0,1 · +1,0 · +9,2 | **−17,2** · −4,7 · +3,0 · +6,0 · +12,1 |
| anderes Fünftel ohne F9 | 10,0 % (bei Coins mit TVL 40 %) | 17,1 % (bei Coins mit TVL 40 %) |
| unteres Fünftel: verlassen / neu | 88 / 88 (4,3 %) | 98 / 98 (6,6 %) |

⇒ **D4 darf hinter B4 rücken.** Das untere Fünftel bleibt in beiden Epochen das schlechteste und liegt sogar etwas tiefer. Die B4-Zeile sagt *„vorläufig ohne TVL-Merkmal“*. Am oberen Ende kostet das Weglassen etwas (E3 +12,1 statt +13,6); das betrifft B4 nicht.

**Abdeckungsgrad:**
- **Universum ab 2024:** F1/F2/F8 bekannt **92 %**, F9 nur **28 %**.
- **Bestand am Stichtag 01.09.2026, 23 Krypto-Bestände ohne Kern:**
  - **13 im Universum.** Davon 5 mit allen vier Merkmalen, 8 ohne TVL.
  - Fünftel heute: **unteres Fünftel KAIA, SUI, TURBO**; 2. Fünftel BEAMX, BIO, INJ, QNT; 3. NEAR; 4. ALGO, AVAX, LINK, W, XLM.
  - ⚠️ **10 nicht im Universum (43 %):** ASTER, BRETT, CANTON, CT, KAS, MON, MORPHO, PLUME, SUPRA, XDC. B1 läuft dort über Prod-Kurse (D5). Für B4 sind sie **nur eingeordnet, nicht gemessen**.
- ⇒ **Größte Lücke des Konzepts.** Sie ist bei der Konzeptprüfung *auf Herz und Nieren* zuerst zu klären: *Warum* fehlen sie (kein Binance-Spot, kein Umlauf, zu jung)? Und lässt sich das Universum dafür erweitern, ohne die Grundgesamtheit der Messung zu ändern?


**⚠️ KORREKTUR Abdeckung Bestand** (09.10. abends; `d4_abdeckung_bestand.py` → `.txt`):
- Die Liste oben stammte aus der Teilexport-Zeile *BESTAND (Menge > 0)*. Sie zählt nur die freie Menge, deshalb fehlten **vollständig gestakte** Werte (Schritt7 §23.31).
- Neu mit **frei + gestakt** (Prod-Sicherung 09.10. 12:35 UTC): **28 Krypto-Bestände** ohne Kern und Cash; CT ist verkauft, CAT neu.

| | |
|---|---|
| im Watchlist-Universum | **16 von 28** (alle vier Merkmale 6, ohne TVL 10) |
| **nicht** im Universum | **12:** ASTER, BRETT, CANTON, CAT, HYPE, KAS, MON, MORPHO, PLUME, SUPRA, VSN, XDC |
| unteres Fünftel (ohne F9, wie B4 vorläufig) | **KAIA, SUI, TAO, TURBO** |

- Erster Hinweis zur Ursache: **CAT** heißt bei Binance `1000CAT` (`symbol_zuordnung.csv`, Faktor 1000). Es fehlt also nur wegen des Namens.
- Die übrigen 11 werden in der Konzeptprüfung geklärt (kein Binance-Spot? kein Umlauf? zu jung?).


### 37.6 Korrektur der Einstiegsregel (09.10.2026, gefunden von der Gegenprobe zu K-3)

- `k37_machbarkeit.einstiege` sperrte *eine offene Position je Coin* nur **innerhalb einer Klasse**.
- Wechselte ein Coin im Monat die Klasse (z. B. FIL H→M, 1INCH M→S), entstand eine zweite, überlappende Position.
- **Wirkung auf §37** (nachgerechnet aus der Ablage): 11 von 1.555 Einstiegen ab 2024.
  - H −1,12 → **−0,89 Pp**, M −6,24 → **−6,22 Pp**.
  - **Das Urteil bleibt** (H trägt nicht, M formal schadet).
- Neu ist `einstiege_alle` (eine Sperre je Coin über alle Klassen, Klasse am Signaltag). Die alte Funktion bleibt, damit §37 nachrechenbar ist.

## 40. K-3 „Ruhiger Boden“ als Einstieg für Rolle K — Messplan VOR der Messung (09.10.2026)

Nutzer 09.10.: *„K-3 Messplan vorbereiten, prüfen und gegenprüfen“* (Auftrag K-Lösung, §39.3, E-89).

**Die Hypothese (auf 2023 gewählt, §35.2 Stufe 1b):**
- Ein Coin, der **tief unter seinem Allzeithoch** liegt **und** **ruhig** geworden ist (Schwankung 90 T niedrig), läuft in den nächsten 30 T häufiger gegen BTC, als er abstürzt.
- 2023: Richtung **1,90**, n 2.720, Ende 30 T +2,3 Pp gegen alle.
- **Ab 2024 nie geprüft**, also ein sauberer Test.

### 40.1 Prüfung und Gegenprüfung des Plans (`k3_machbarkeit.py` → `.txt`, Gegenprobe `k3_gegenprobe.py` **18/18**)

| | Ergebnis |
|---|---|
| **Teil 0 (R-R11)** | Vorprüfung exakt reproduziert: n **2.720** · Richtung **1,904** · Ende **+2,25 Pp** |
| Einstiege gesamt (nur Anzahlen) | 2023: 134 in 11 Monaten, 44 Coins · **ab 2024: 494 in 32 Monaten, 103 Coins** |
| je Klasse ab 2024 | H **12** (2 Coins) · M **69** (28 Monate, 16 Coins) · **S 413** (32 Monate, 93 Coins) |
| Nullwelt-Vorrat | H ≥ 18 · M ≥ 72 · S ≥ 221 Coins je Tag |
| bei Bitpanda handelbar | H 100 % · M 100 % · **S 78 %** |
| Gegenprobe | eigene Perzentile je Tag und Tagesschleife: dieselben Einstiege, **keine Überlappung über Klassen**, Bedingung am Signaltag immer erfüllt |
| ⚠️ gefunden | die Sperre je Klasse (§37.6), korrigiert vor diesem Plan |

⇒ *Ruhiger Boden* ist **fast nur ein Smallcap-Merkmal**. Die Kosten der Klasse S (6,4 % Hin und Rück, §32.1 D) werden entscheidend.

### 40.2 Festlegungen (vorab; Rechnung `k3_messung.py`, Desktop, nur lesend)

| | Festlegung |
|---|---|
| Grundgesamtheit | wie §37 (Watchlist-Klassen des Monats, Umlauf Stufe 3, ohne BTC/ETH/SOL), Kurse bis 20.09.2026 |
| **Signal** | am Tagesschluss d: Schwankung 90 T **und** Tiefe (Schluss / Allzeithoch) je im **unteren Fünftel** des Tagesquerschnitts (≥ 30 Coins mit Wert) |
| Einstieg / Ausstieg | Kauf zum Schluss d + 1 · **Zeitgrenze 30 T** · **eine Sperre je Coin über alle Klassen** · Klasse am Signaltag |
| Zielgröße | Ertrag **gegen BTC** über dieselbe Haltedauer, brutto (Regel 2); Kosten getrennt je Klasse |
| **Haupt-Hypothese** | **alle Klassen gemeinsam** (so wurde sie 2023 gefunden); je Klasse nur Auskunft |
| Gewichtung | Korb je Monat, dann Mittel über die Monate |
| Schwelle | **0,975** — die K-Suche prüft mehrere Kandidaten nacheinander (K-1 bis K-4), dazu der Strang (M1) |
| **Trägt (ab 2024)** | (1) Korb > 0, Block-Bootstrap über Monate (2.000, Blöcke zu 3) ≥ 0,975; (2) **Nullwelt**: je Einstieg ein zufälliger Coin **derselben Klasse ohne Signal am selben Tag**, gleicher Ausstieg (200), Rang ≥ 0,975; (3) **Spiegelprobe**: (Läufe ×1,3 / Abstürze ≤ 1/1,3) der Einstiege gegen dasselbe der Nullwelt > 1; (4) ≥ 20 Einstiege an ≥ 6 Monaten |
| zweiseitig | Korb < 0 und Bootstrap ≤ 0,025 → **SCHADET** |
| **Lohnt nach Kosten** | Korb minus mittlere Kosten der Einstiege (nach Klasse) > 0 |
| Selbsttest | (a) Zufalls-Signal (gleich viele zufällige Coins je Tag und Klasse) 100 Welten → Fehlalarm ≤ 2,5 %; (b) gepflanzt (nur Einstiege mit späterem Vorsprung ≥ +10 %) → muss tragen; besteht (a) nicht → Urteil gilt nicht |
| Auskunft (nach dem Urteil) | je Klasse H/M/S mit Kosten; Jahre 2024/2025/2026; Zeitgrenze 15 / 60 T; Marke X2; BTC-Lage am Signaltag; Dominanz-Spitze (§33); Weglassprobe ohne die 5 größten Beiträge; nur Bitpanda-handelbare Coins; *Ende gegen alle* wie in der Vorprüfung |

### 40.3 Was aus jedem Ergebnis folgt (vorab)

| Ergebnis | Folge |
|---|---|
| **trägt und lohnt nach Kosten** | **Rolle K bekommt einen Einstieg:** Ereignis-Mail *„Ruhiger Boden <Coin>: tief gefallen und ruhig; Ausstieg nach 30 T; gemessen +x Pp gegen BTC, besser als Zufall“*; der Rollen-Dialog (Stufe 2, E-90) wird gebaut; Bau nach Abstimmung |
| trägt brutto, die Kosten fressen es | kein K-Signal. Je Klasse ausgewiesen: Lohnt es nur in H/M, ist das eine Fassung n+1, nur vorwärts prüfbar. *Ruhiger Boden* bleibt als **Merkmal** für die L-Auswahl im Season-Klima (§35.3) |
| nicht entscheidbar | Vorwärtsprotokoll |
| trägt nicht / schadet | weiter mit **K-1 / K-2** (Rally-Einstieg nach Dominanz-Spitze) |

⚠️ **Ehrliche Erwartung, vorab:**
- 84 % der Einstiege sind Smallcaps; nach Kosten braucht es dort über 6,4 Pp Vorsprung.
- Die Vorprüfung zeigte +2,3 Pp gegen **alle** Coins (nicht gegen BTC) im Aufwärtsjahr 2023.
- Am wahrscheinlichsten ist *trägt brutto vielleicht, lohnt nicht nach Kosten*.

### 40.4 Ergebnis (09.10.2026; `k3_messung.py` → `.txt`, Gegenprobe `k3_messung_gegenprobe.py` **8/8**)

Nutzer 09.10.: *„Ja, Messung laufen lassen, prüfen und gegenprüfen“*.

| | Ergebnis |
|---|---|
| Teil 0 (R-R11) | Vorprüfung im Messskript erneut reproduziert: n 2.720, Richtung 1,904 — bestanden |
| Einstiege ab 2024 | **494** an 32 Monaten, 103 Coins (H 12 · M 69 · S 413) |
| **Korb gegen BTC** | **−3,63 Pp** (Median der Monate −4,12) · Bootstrap **0,000** |
| Nullwelt (gleiche Klasse, gleicher Tag) | **−5,91 Pp** · Rang **0,980** |
| Spiegel | **1,53** (Lauf 14 % / Absturz **16 %**; Nullwelt 15 % / **26 %**) |
| **Urteil nach §40.2** | **SCHADET** (Korb < 0, Bootstrap ≤ 0,025) |
| nach Kosten (Mittel 5,61 % Hin und Rück) | **−9,24 Pp** → lohnt nicht |
| Selbsttest | (a) Zufalls-Signal: Fehlalarm **0 %** von 100 → bestanden · (b) gepflanzt (n 77): erkannt → **das Urteil gilt** |

**Gegenprobe 8/8** (eigener Rechenweg):
- Einstiege gleich der Machbarkeit;
- Ertrag aus Rohkursen mit eigener Schleife (Abweichung 2·10⁻¹⁶);
- Korb als eigene Monatsrechnung;
- Nullwelt **analytisch** −5,888 Pp gegen 200 Ziehungen −5,91 (Standardfehler 0,08);
- Lauf und Absturz aus eigener Relativreihe (67 / 77);
- Spiegel 1,534; Kosten; Klassenzahlen.

**Auskunft (nach dem Urteil, kein Befund):**

| | |
|---|---|
| Klasse H | n 12 (2 Coins) · **+14,5 Pp** · Rang 0,88 — zu wenige |
| Klasse M | n 69 · −3,1 Pp · Rang 0,69 |
| Klasse S | n 413 · −3,6 Pp · Rang 0,97 · nach Kosten −10,0 Pp |
| je Jahr | 2024 −3,4 · 2025 −3,9 · 2026 −3,5 Pp — **gleichmäßig**, kein Ausreißerjahr |
| Zeitgrenze | 15 T −1,2 Pp · 30 T −3,6 · **60 T −9,8 Pp** — je länger, desto schlechter |
| Marke X2 | −3,9 Pp |
| BTC 90 T steigt / fällt | −4,1 / −2,4 Pp |
| nach Dominanz-Spitze | +6,3 Pp (n 109, 17 Monate) · sonst −3,2 — ⚠️ **das Mittel trägt ein einziger Monat** (10/2024, 1 Einstieg +105 %); **Median der Monate −1,5 Pp**, 9 von 17 Monaten negativ. Gleichheit mit §37 (+6,3) ist Zufall (6,25 hier, andere Einstiege) |
| Weglassprobe ohne FUN, SUN, ICP, ZEN, DGB | −5,5 Pp |
| nur Bitpanda-handelbar (n 405) | −3,5 Pp |
| **wie die Vorprüfung** (Ende 30 T gegen ALLE Coins) | **+2,68 Pp** — die Vorprüfung reproduziert sich ab 2024 |

### 40.5 Einordnung und Folge (nach §40.3, vorab festgelegt)

**Was die Zahlen sagen — zwei Aussagen, beide gemessen:**

| | |
|---|---|
| **absolut (die Frage von K)** | Ein Kauf auf *Ruhigem Boden* verliert **gegen BTC halten** 3,6 Pp in 30 T, vor Kosten. In keinem Jahr anders |
| **relativ (Ordnung)** | Er verliert **weniger als ein zufälliger Coin derselben Klasse** (−3,6 gegen −5,9; Rang 0,98). Vor allem **stürzt er seltener ab** (16 % gegen 26 %), läuft aber **nicht häufiger** (14 % gegen 15 %) |

⇒ Dasselbe Bild wie in §30 (*„die Watchlist ordnet den Fortbestand, findet aber keine Ausbrüche“*):
- *Ruhiger Boden* ist ein **Schutzmerkmal**, kein Einstieg.
- Die +2,3 Pp der Vorprüfung waren echt, aber **relativ zu allen Coins** — und alle Coins verlieren gegen BTC.

**Folge nach §40.3 (Zeile „trägt nicht / schadet“):**
1. **Kein K-Einstieg aus K-3.** Rolle K ruht weiter (E-90).
2. **Weiter mit K-1 / K-2** (Rally-Einstieg nach Dominanz-Spitze).
   - ⚠️ Die Auskunft oben (+6,3 Pp nach Dominanz-Spitze) ist **kein Vorlauf** dafür. Sie hängt an einem Einstieg, und K-1 war vor dieser Messung festgelegt (§39.3).
   - Der Messplan K-1 wird wie hier vorab geschrieben.
3. *Ruhiger Boden* als **Ordnungsmerkmal** in der L-Auswahl (weniger Absturz): Das ist eine **neue Hypothese (Fassung n+1, E-63)**.
   - Auf dieser Menge ist sie nur beschrieben.
   - Prüfbar ist sie nur vorwärts oder auf neuen Daten.
   - Sie wird **nicht** in Block B eingebaut, ohne dass das abgestimmt ist.

⚠️ **Die Erwartung vorab (§40.3) lag falsch, und zwar in die ungünstige Richtung:** Erwartet war *„trägt brutto vielleicht“*. Gemessen ist: brutto schon gegen BTC negativ. Die Kosten waren nicht das Problem.


## 41. Voranalyse P14 — Spot B1 Mitnahme ×3 (+ D6, D7, A6), 11.10.2026

Nutzer 11.10.: *„Ja, Voranalyse Spot B1 vorbereiten und vorlegen“*. Grundlage: §31 (Regel), §39.5–§39.7 (abgestimmt, E-91), Übertragbarkeit §39.6 (**trägt auf dem ganzen Bestand**, +4,87 Pp, je Auslösung Median +97 Pp, Gegenprobe 4/4). Zusätzlich gegengeprüft an der Prod-Kopie 10.10.

### 41.1 Die Regel – wie gemessen, nichts neu gewählt

| | gemessen (§31, §39.6) | Betrieb |
|---|---|---|
| Kreis | alle Watchlist-Coins ohne Kern, ab 2024 | **jeder Krypto-Bestand** (frei + gestakt > 0) außer **Kern BTC, ETH, SOL** und Stablecoins (E-90); heute rund 28 |
| Startkurs | Dollar-Tagesschluss am Starttag | dasselbe; Starttag: Altbestand = **Tag der Inbetriebnahme** (A1 a), Neuzugang = erster Abgleich |
| Auslösung | Tagesschluss ≥ **3 ×** Startkurs innerhalb **365 T** | dasselbe, einmal je Fenster |
| Handlung | Hälfte verkaufen am **Folgetag** | Mail am Morgen nach dem Tagesschluss: *„Hälfte von X verkaufen – heute“* |
| Fensterende | Einheit 365 T | ohne Auslösung: neues Fenster mit neuem Startkurs; nach der Mitnahme läuft der Rest bis zum Fensterende, dann ebenso (§39.5 Punkt 2) |

### 41.2 Datenlage am NB (gegengeprüft)

- **Kurse:** `price_history_ohlc` (Produktion, nur lesend), Dollar-Tagesschluss, täglich vom Job `refresh_ohlc` (Kraken, Rückfall Binance/Bybit).
  - Vorhanden für **alle** gehaltenen Coins, auch die 12 außerhalb des Binance-Universums (ASTER, BRETT, CANTON, CAT, HYPE, KAS, MON, MORPHO, PLUME, SUPRA, VSN, XDC).
  - Stand der Kopie: bis 10.10.
  - ⇒ **eine Quelle** für alle, keine Mischung aus Stundenkursen und `price_cache`.
- **Bestand:** `holdings` (frei + gestakt, E-93/Nutzerregel), nur lesend.
- **Ablage:** eigene Datei `data/spot_betrieb.db` (§39.8), **nicht** die Produktion. Inhalt:
  - je Coin das laufende Fenster (Start, Startkurs, Ende, Auslösung, Mail);
  - das Vorwärtsprotokoll (D7).

### 41.3 Bauweise (Vorschlag)

| Teil | Inhalt |
|---|---|
| `agent/spot_mitnahme.py` | reine Rechnung: Kreis aus `holdings` + Watchlist, Fenster anlegen/fortschreiben, Auslösung prüfen, Mailtext. Liest Produktion nur `mode=ro`, schreibt nur `spot_betrieb.db` |
| Job `spot_mitnahme_job` | **eigener** Job, täglich **07:10** Ortszeit (nach `refresh_ohlc`, vor der alten Stop-Mail 07:15). Er hängt **nicht** an der angehaltenen Rollen-Kette (Lehre H15). Nur am Betriebsgerät (`betrieb_erlaubt`) |
| Schalter | `spot_mitnahme_aktiv` in `regel0_betrieb.yaml`, Vorgabe **aus**. Gebaut und geprüft wird mit Schalter aus (das Protokoll läuft schon); eingeschaltet wird nach deinem Ja (Muster O29) |
| Mail (E-91) | Betreff *„Spot: Hälfte von X verkaufen“*. Zeilen: **was tun** (Menge = Hälfte von frei + gestakt) · **bis wann** (heute) · **warum** (Kurs ×3,1 seit Starttag; gemessen: Mitnahme schlägt Halten, je Auslösung Median +97 Pp, in 89 % besser; Belegstufe; bei Coins außerhalb Binance *„Regel auf Watchlist-Coins gemessen, dieser Coin liegt außerhalb“*) · **Kontext** (Preis gegen BTC seit Starttag, Kosten der Klasse D6, Wochen- und Tageschart O45) |
| **D6** | Kosten je Klasse als Konstanten (H 0,36 / M 0,88 / S 3,20 % je Seite). Nur Information in der Mail, **nicht** in der Auslösung (Regel 2) |
| **D7** | Vorwärtsprotokoll: Fenster angelegt, Auslösung, Mail, Fensterende, Bestand verschwunden (verkauft) |
| **A6** | Die Stop-Nachzieh-**Mail** für Spot aus, mit dem Einschalten von B1 (Nutzer: *„A6 ja mit B1“*). **Befund 11.10.:** Die tägliche Mail 07:15 besteht zu **100 %** aus alten Spot-Signalen der angehaltenen Rollen-Kette (50 von 70 offenen, Signale 23.08.–29.09., kein Hebel). Der Rest des Jobs (*Ausstiege verfolgt*, *Führung protokolliert* – K19/K20) **bleibt** |
| Sichtbarkeit | Teilexport-Abschnitt *SPOT-MITNAHME*, Betrieb-Karte der Statusseite (Job, Fenster, Auslösungen). Der App-Tab *Spot-Bestand* kommt mit GUI-3 (P15) |

### 41.4 Was B1 NICHT ist

- Kein Einstieg.
- Keine Bewertung des Coins.
- Kein Abbau (B4).
- Keine Umschichtung des Erlöses: In der Messung liegt er still (Frage B-6, nicht gemessen).
- Keine Mail ohne Handlung: An Tagen ohne Auslösung gibt es keine Mail.
- **Menge:** Laut Messung je Coin und Jahr ≈ 7 % Auslösung, bei rund 28 Coins also **etwa 2 Mails im Jahr**.

### 41.5 Risiken und Prüfpunkte

| | |
|---|---|
| Startkurs falsch (Lücke am Starttag) | Fehlt der Tagesschluss am Starttag, nimmt das System den nächsten vorhandenen Tag und **sagt es** im Protokoll. Ist seit 3 T kein Kurs da, wird nicht ausgelöst (Datenfrische) |
| Token-Umstellung / Kurssprung (Memory *Token-Umstellungen*) | Ein ×3 binnen eines Tages ohne Bewegung am Vortag wird als *zu prüfen* gekennzeichnet und **nicht** gemailt, nur protokolliert (Plausibilität, keine neue Regel) |
| Gestakt | Hälfte von frei + gestakt. Gestakte Coins sind bei Bitpanda wie Spot zu führen; ETH ist Kern und daher nicht betroffen |
| Coins außerhalb Binance | Regel angewandt, nicht auf ihnen gemessen → in der Mail so benannt |
| Grundgesamtheit | Gleich der Übertragbarkeitsmessung (alle ohne Kern); der Kreis wird **abgeleitet**, nicht aufgezählt |

### 41.6 Nachweis vorab

- **Prüfstand** an einer Wegwerf-Ablage + Kopie der NB-Sicherung, Versand abgefangen, echte `config.yaml`:
  - gestellte Kursreihen: ×3 am Tag 200 → Mail; ×2,9 → keine; Fensterende ohne Auslösung → neues Fenster mit neuem Startkurs;
  - Mitnahme + Rest bis zum Fensterende; Bestand verschwindet → Fenster zu;
  - Kurslücke am Starttag; Kurssprung ohne Vortag;
  - Kern und Stablecoin nie im Kreis; Schalter aus → Protokoll ja, Mail nein;
  - die Produktion unberührt (Prüfsumme).
- **Gegenprobe:**
  - **Teil 0 (R-R11):** Die Betriebsrechnung muss auf der Messbasis am Desktop die Übertragbarkeit **reproduzieren** (7.819 Positionen, 7,1 % Auslösung, +4,87 Pp); sonst Abbruch.
  - eigene Schleife je Coin aus Rohkursen gegen `spot_mitnahme`;
  - Kreis gegen eigenes SQL (frei + gestakt, ohne Kern/Stablecoin).
- **A6:** Leser/Schreiber der Mail geprüft; Mail weg, Messteile unverändert (K19/K20-Zähler laufen).
- Suite (neues Paket *SpotMitnahme*), ganze Suite, Zentraldokumente.
- **Am NB:** Pull + Neustart mit Schalter aus → **K-SP-1** (Protokoll legt Fenster für alle L-Bestände an, keine Mail). Danach dein Ja zum Einschalten → **K-SP-2**.

### 41.7 Zur Abstimmung

1. **Reihenfolge:** Die Konzeptprüfung *„auf Herz und Nieren“* (§39.9, Nutzer 09.10.) steht noch aus. Ihr größter Punkt ist die Abdeckungslücke (12 Bestände außerhalb des Universums); die betrifft vor allem **B4** (Abbau-Reihenfolge), kaum B1.
   - **Vorschlag:** B1 jetzt bauen (gemessen und abgestimmt), die Konzeptprüfung **vor** B3/B4/C1.
   - Oder die Konzeptprüfung zuerst?
2. Alles Übrige ist fachlich aus §31/§39 festgelegt und oben begründet.

### 41.8 P14 gebaut (11.10.2026)

Nutzer 11.10.: *„Ja, B1 jetzt bauen, prüfen und gegenprüfen“*.

**Gebaut:**
- `agent/spot_mitnahme.py`:
  - `verkaufstag` – **die** Regel, dieselbe wie `fb_messung.l_regel` *Z1 ×3*;
  - `kreis` – abgeleitet aus `holdings` und Watchlist, frei + gestakt, ohne Kern und Stablecoins;
  - `lauf` – Fenster anlegen, fortschreiben, schließen;
  - `mail`, `stand`.
- Ablage `data/spot_betrieb.db` (Fenster + Protokoll D7).
- Job `spot_mitnahme_job` täglich **07:10**, mit Nachholen beim Start, eigenständig, nur am Betriebsgerät.
- Schalter `spot_mitnahme_aktiv` (Vorgabe **aus**) in `regel0_betrieb.yaml`.
- **A6:** Mit eingeschaltetem Schalter fallen in der Stop-Nachzieh-Mail die Spot-Zeilen weg; Hebel-Zeilen, Protokoll und Verfolgung bleiben.
- Sichtbar im Teilexport (*SPOT-MITNAHME (B1)*), auf der Statusseite (Karte Betrieb, Schalterkarte) und in der Parameterliste.

**Festlegungen beim Bau (fachlich):**
- Kurse nur **echte** Dollar-Schlüsse; *rekonstruierte* Zeilen sind ausgeschlossen (heute nur OD7-Produkte).
- Sprung ≥ 2 × zum Vortag am Auslösetag → *zu prüfen*, keine Mail (Token-Umstellung).
- Auslösung älter als 3 T (Ausfall) → *verpasst*, keine Mail.
- *kein Kurs* wird nur beim Wechsel protokolliert.
- Mail E-91: was tun · bis wann · warum mit Belegstufe; Kontext: Preis gegen BTC, Kosten je Klasse (D6, nur Information), Erlös nicht gemessen; Wochen- und Tageschart (O45), wo Binance-Kurse vorliegen.

**Nachweis:**
- **Teil 0 (R-R11)** `p14_teil0.py`: Die Betriebsfunktion trifft auf der Messbasis an **allen 7.819 Positionen** denselben Verkaufstag (0 Abweichungen); 7,11 % ausgelöst, Korb +4,870 Pp, bitgleich.
- `p14_pruefstand.py` **10/10** (gestellte Reihen):
  - Kreis;
  - ×3 genau einmal (Hälfte von frei + gestakt);
  - ×2,9 nie;
  - Fensterende → neues Fenster mit neuem Startkurs, nach Mitnahme ebenso;
  - Treffer am letzten Fenstertag → keine Mitnahme;
  - Bestand weg → Fenster zu;
  - kein Kurs einmal protokolliert;
  - Sprung → zu prüfen; Ausfall → verpasst;
  - Schalter aus/an → Mail kommt nach;
  - A6 an/aus;
  - Produktion unverändert (Prüfsumme).
- `p14_gegenprobe.py` **3/3**:
  - Kreis an der NB-Kopie (27 L-Bestände) gegen eigenes SQL;
  - 27 Startkurse gegen eigenes SQL;
  - unabhängige Schleife: 40 Zufallsreihen × 800 Tage, 120 Fenster, 49 Auslösungen, 0 Abweichungen.
- Suite-Paket **SpotMitnahme** 9/9, Regel0Betrieb 85/85, GuiKette 44/44.

**Am NB:** Pull + Neustart → **K-SP-1** (Schalter aus: Fenster für alle L-Bestände, keine Mail). Danach dein Ja zum Einschalten → **K-SP-2**.


## 42. Konzeptprüfung Spot „auf Herz und Nieren“ (11.10.2026, vor B3/B4/C1)

Nutzer 09.10.: *„nach den Messungen und deiner fachlichen Bewertung das Konzept noch einmal mit mir auf Herz und Nieren prüfen“*. Nutzer 11.10.: *„Ja, Konzeptprüfung Spot vorbereiten und vorlegen“*.

Geprüft wurde jeder Baustein gegen das Ziel E-85 (*Einstieg je Asset **und** Führung je Bestand*), gegen die Datenlage am NB und gegen die stehenden Regeln (Grundgesamtheit, Messfokus ab 2024, Fakt oder Bewertung, jede Mail eine Handlung).

**Skripte** (Desktop, nur lesend):
- `kp_abdeckung_ursache.py` und `kp_abdeckung_stichtag.py` (Stichtag 01.08. und 01.09.);
- `kp_b3_upbit.py`;
- Gegenprobe `kp_gegenprobe.py` **4/4** (eigenes SQL, NB-Sicherung 11.10. 11:49).

### 42.1 Die Abdeckungslücke (§39.9) hat DREI Ursachen, nicht eine

| Gruppe | Coins | Ursache | Wirkung |
|---|---|---|---|
| **Zählfehler** | CAT | Binance führt das Bündel `1000CAT`. Es **ist** im Universum (Klasse S); das Abdeckungsskript suchte nur „CAT“ | keine Lücke |
| **eingefrorene Übernahmen** | BRETT, KAS, SUPRA, HYPE, MORPHO, PLUME | Die Messbasis führt sie als **übernommene** Reihen (`uebernehme_messreihen`, Handlauf 08.09.). Die Reihen enden am **19.08.** und veralten still (so im Docstring benannt). Am Stichtag 01.09. haben sie keinen Kurs und fallen heraus | Am **01.08.** sind **alle sechs im Universum**, und das untere Fünftel enthält **7** Bestände statt 4: **HYPE, MORPHO, PLUME** zusätzlich zu KAIA, SUI, TAO, TURBO. ⚠️ B4 hätte am NB drei Abbau-Kandidaten **still** übersehen |
| **echt außerhalb** | ASTER, MON, CANTON, VSN, XDC | Keine Binance-Spot-Reihe ≥ 400 Kerzen. ASTER: Spot seit 06.10.2025, **370 T** (ab ≈ Nov. 2026 lang genug). MON (321 T) und CANTON (91 T): nur Futures. VSN (91 T): keine Binance-Reihe. **XDC: 1.011 T** in der Produktion, aber nach dem 08.09. in den Bestand gekommen | B1 läuft für alle (Produktionskurse). Für B4 ist **XDC** nach der Übernahmeregel aufnehmbar; die anderen vier sind **zu jung** für die Merkmale |

⚠️ **Nebenbefund (Datenfehler, Grundgesamtheit):** CAT stand bis 19.08. **doppelt** in der Messbasis, als übernommene Reihe `CAT` und als Binance-Reihe `1000CAT` (Kursverhältnis genau 1.000 an 455 Tagen). Es ist ein Coin unter rund 340 und betrifft nur die Zellenperzentile. Benannt wird er trotzdem, damit die nächste B4-Messung ihn kennt.

**Lösung, aus dem bestehenden Schema abgeleitet (keine neue Wahl):**
- B4 bildet am NB das Universum aus der Betriebskopie (Binance-Spot, beide Zustände) **plus** den Produktionsreihen der gehaltenen Coins.
- Dabei gilt **dieselbe Regel**, mit der die Messbasis ihre zehn Übernahmen gebildet hat: Tagesabstand 1, ≥ 400 Kerzen, plausibel, eine Zeile je Tag.
- Damit stimmen Betrieb und Messung überein, und nichts friert ein: Die Reihen kommen täglich aus der Produktion statt aus einem Handlauf.
- ⚠️ Die **Messbasis** wird dafür **nicht** geändert (O11: *Messbasis nie erweitern*). Die Wirkung auf die Fünftel wird in der B4-Voranalyse **gemessen** (Muster `messe_grundgesamtheit`), nicht angenommen.
- Coins unter 400 Kerzen bekommen in der App die Zeile *„nicht eingeordnet – zu jung (n T)“*, und keine Mail.

### 42.2 B3 Upbit-Verkaufsanlass — seltener und schwächer als in §39.7 dargestellt

| | gemessen |
|---|---|
| **Wer kann überhaupt auslösen?** | **16 von 28** Beständen führt Upbit schon in KRW (ALGO, AVAX, BIO, CANTON, INJ, KAIA, LINK, MON, MORPHO, NEAR, PLUME, SEI, SUI, TAO, W, XLM): Für sie kann B3 **nie** mehr auslösen. Möglich bleibt es für **12** (ASTER, BEAMX, BNB, BRETT, CAT, HYPE, KAS, QNT, SUPRA, TURBO, VSN, XDC) |
| **Wie oft?** | Unter den 32 Fällen ab 2024 trafen **3** einen heutigen Bestand (BIO 10/2025, TAO 02/2026, CC 04/2026), also rund **1 im Jahr**. Alle drei sind inzwischen gelistet |
| **Halter-Sicht in Dollar** (§38.4 maß gegen BTC, aus Käufersicht) | dieselben 32 Fälle, +4 h, 7 T: Coin **−8,51 %** in Dollar, fällt in **25 von 32**, Median −9,5 %. BTC +1,3 %. Bootstrap (Korb > 0) **0,043** |
| Belegstufe | gegen BTC **schadet** (0,014). In Dollar **deutlich, aber knapp über der vorab strengen Schwelle 0,025** (Bonferroni). Je Jahr: 2024 +17,4 % (n 4), 2025 −15,5 % (n 14), 2026 −13,3 % (n 14) |

⇒ **Fachlich:**
- B3 bleibt eine **richtige** Handlung: Ein gehaltener Coin fiel nach dem Listing meist, auch in Dollar.
- Die Mail muss die Belegstufe **genau** nennen: *„gegen BTC gemessen: Halten schadet; in Dollar fiel der Coin in 25 von 32 Fällen, im Mittel −8,5 % in 7 T“*.
- Der Nutzen ist **klein**: etwa ein Fall im Jahr, und der Kreis schrumpft mit jedem Listing.
- Der Aufwand ist mittel: Upbit-Abruf stündlich und Mail binnen 4 h.

### 42.3 B4 Abbau-Reihenfolge — zwei Lücken vor dem Bau

1. **Die Zielgröße ist ein Saldo aus Ereignissen** (*verdoppelt* minus *−70 % oder eingestellt* in 12 Monaten, gegen die Klasse), **kein Ertrag**.
   - Für eine Verkaufs-Handlung zählt, was der Halter **in Dollar** verliert, wenn er hält (wie bei B1 und §42.2).
2. **Das untere Fünftel ist nicht eigens gegen eine Nullwelt geprüft** (§39.7, ⚠️ schon vermerkt).
   - Die Dosis ist monoton, aber das ist eine Ordnung, kein Urteil über das Ende.

⇒ **Vor dem Bau eine Vormessung** (Desktop, auf der bestehenden Messbasis §25/§39.9, vorab festgelegt):
- unteres Fünftel gegen Zufall derselben Klasse und desselben Stichtags;
- Zielgröße **Ertrag in Dollar über 12 Monate** (Auskunft: gegen BTC, Saldo wie bisher);
- ab 2024 urteilt, E2 nur Auskunft;
- Teil 0 reproduziert die Dosis §39.9 ohne F9.

Das ist keine neue Hypothese, sondern die Prüfung, die §39.7 offen ließ (sechs Prüfungen vor jeder Meldung). Dazu kommt die Grundgesamtheit am NB (§42.1).

### 42.4 Wohin der Erlös geht (B-6) — offen, aber kein Hindernis

- B1, B3 und B4 sagen *verkaufen*, nicht *wohin*. In allen Messungen liegt der Erlös **in Dollar still**.
- Fakt dazu: L verliert im Klima ≈ −45 %/Jahr gegen BTC (§33.4).
- Ob ein Umschichten in den Kern **besser** ist, ist nicht gemessen. Die Mails sagen deshalb nichts darüber (Fakt oder Bewertung: keine Empfehlung ohne Messung).
- Messbar wäre es auf denselben Positionen (Erlös in Dollar gegen Erlös in BTC). **Vorschlag: zurückgestellt**, bis B4 steht.

### 42.5 Das Ziel E-85 ist zur HÄLFTE erfüllt — der Einstieg je Asset fehlt

| | Stand |
|---|---|
| **Führung je Bestand** | B1 ✔ trägt (gebaut) · B3 ◐ trägt, selten · B4 ◐ ordnet, Vormessung offen · B2 Fakt |
| **Einstieg je Asset** | **keiner belegt.** L nur über die **Ampel** (C1): Das ist eine **Markt**lage, keine Asset-Aussage; die Kandidatenliste (A3) ordnet nur. K: §35, §37, §38 tragen nicht, K-3 **schadet** (§40). Offen sind nur **K-1/K-2** (Rally-Einstieg nach Dominanz-Spitze; 16 Signale seit 2023) |
| **Ampel (C1)** | trägt über **einen** Zyklus (Leave-one-out bricht). In E3 (ab 2024) gab es **keine** Season. ⚠️ Sie ist deshalb das einzige Element, das sich **grundsätzlich nicht** am Messfokus ab 2024 prüfen lässt. Das ist kein Fehler der Messung, sondern die Datenlage; sie gehört so benannt. Heute (20.09.): *ungewohnt*, also keine Handlung |

⇒ **Ehrliche Zusammenfassung:**
- Das Spot-Konzept liefert heute **Führung** (Mitnahme, Verkaufsanlässe, Abbau-Reihenfolge), aber **keinen** Kauf je Asset.
- Für den Kauf bleibt die Ampel als Marktlage und, wenn sie trägt, K-1/K-2.
- Trägt K-1/K-2 nicht, ist das gemessene Ergebnis: **Ein Einzelcoin-Einstieg ist mit freien Daten ab 2024 nicht belegbar.** Dann bleibt der Spot-Kauf eine Marktlage-Entscheidung (Ampel) mit geordneter Kandidatenliste.

### 42.6 Was sich am Plan ändert (Vorschlag)

| # | | Art |
|---|---|---|
| 1 | **B4-Vormessung** (§42.3) **vor** dem B4-Bau, mit Lösung der Grundgesamtheit (§42.1) | fachlich (sechs Prüfungen), Desktop, kein NB-Eingriff |
| 2 | **B3:** Belegstufe in der Mail wie §42.2; Nutzen ≈ 1 Fall im Jahr | Reihenfolge P16 (B3) vor P18 (B4) **zur Abstimmung** |
| 3 | **K-1/K-2 Messplan** (Einstieg je Asset, die letzte offene Spur) | zur Abstimmung |
| 4 | Abdeckungsskript: CAT als `1000CAT` über `symbol_zuordnung.csv`; Übernahmen mit Enddatum ausweisen | erledigt in `kp_abdeckung_stichtag.py` |
| 5 | Erlös B-6: zurückgestellt bis nach B4 | Vorschlag |


## 43. B4-Vormessung — unteres Fünftel gegen Zufall, Ertrag in Dollar: Messplan VOR der Messung (11.10.2026)

Nutzer 11.10.: *„Ja, zuerst B4-Vormessung, dann K-1/K-2 Messplan vorlegen – prüfen und gegenprüfen“*. Grundlage: §42.3. Das ist keine neue Hypothese; geprüft wird, was §39.7 offen ließ.

### 43.1 Die Frage

B4 sagt: *„Wenn du abbaust: zuerst X“*, sobald ein gehaltener Coin am Monatsstichtag ins **untere Fünftel** des Watchlist-Werts (ohne F9) seiner Klasse fällt.

Belegt ist bisher nur eine **Ordnung** über einen Saldo aus Ereignissen. Gefragt ist jetzt: **Verliert ein Halter mit einem Coin des unteren Fünftels in Dollar mehr als mit einem zufälligen Coin derselben Klasse am selben Stichtag?**

### 43.2 Festlegungen (vorab; Rechnung `b4_vormessung.py`, Desktop, nur lesend)

| | Festlegung |
|---|---|
| Basis | genau §39.9 (D4): `mk_messung.paare_mw(365)`, Zellen = Stichtag × Klasse (≥ 10 Coins mit Wert), Wert **ohne F9** (F1, F2, F8), Fünftel über das Perzentil in der Zelle (unten ≤ 0,2) |
| **Teil 0 (R-R11)** | Dosis ohne F9 wiedergeben: E2 −7,3 · −3,2 · −0,1 · +1,0 · +9,2 / E3 −17,2 · −4,7 · +3,0 · +6,0 · +12,1 (± 0,15 Pp), sonst Abbruch |
| **Zielgröße** | **Dollar-Ertrag des Halters über 12 Monate** ab dem Folgetag: Kurs am Fensterende ÷ Kurs am Folgetag − 1. Bei eingestellten Coins der letzte Kurs (wie `as_messung.ziel`) |
| **Abstand** | je Zelle: Mittel unteres Fünftel − Mittel aller Coins der Zelle mit Wert; Stichtag = nach Coinzahl gewichtetes Mittel seiner Zellen; Epoche = Mittel über die Stichtage (wie `bewerte`) |
| ⚠️ **Nullwelt (beständig)** | Die Fenster überlappen sich, und das untere Fünftel besteht Monat für Monat großteils aus denselben Coins. Eine Ziehung je Monat wäre deshalb **zu eng**. **Festgelegt:** je Ziehung bekommt **jeder Coin eine Zufallszahl, die über alle Stichtage gleich bleibt**; das untere Fünftel dieser Zahl je Zelle ist die Nullauswahl. 200 Ziehungen. Rang = Anteil der Ziehungen mit **kleinerem** Abstand als echt |
| **Urteil (E3, ab 2024-02)** | **SCHLECHTER** (B4 trägt), wenn Abstand < 0 **und** Rang ≤ 0,025. **BESSER**, wenn Abstand > 0 und Rang ≥ 0,975. Sonst **nicht entscheidbar** (zweiseitig) |
| E2 | nur Auskunft (Messfokus ab 2024) |
| **Selbsttest** | (a) 100 beständige Zufallswerte als „Merkmal“, jeder gegen die beständige Nullwelt (je 40 Ziehungen): Fehlalarm (SCHLECHTER oder BESSER) ≤ 5 %, sonst gilt das Urteil nicht. (b) gepflanzt: Wert = Perzentil des eigenen Dollar-Ertrags in der Zelle × 0,3 + Rauschen N(0,1), muss SCHLECHTER ergeben |
| **Auskunft** | absoluter Dollar-Ertrag unteres Fünftel / Zelle; gegen BTC; Median statt Mittel; eingestellte Coins als −100 %; je Klasse; je Jahr; Saldo wie §39.9; einfache Nullwelt (je Monat) zum Vergleich |
| **Teil G (Auskunft, §42.1)** | Universum **ohne** die 10 übernommenen Reihen (so sähe der NB ohne Lösung aus): Anteil der Anker ab 2024, die das Fünftel wechseln, gesamt und für die unteren Fünftel |
| Gegenprobe | `b4_gegenprobe.py`: Fünftel aus eigenen Perzentilen, Dollar-Ertrag aus Rohkursen (eigene Schleife), Abstand als eigene Rechnung, beständige Nullwelt mit eigenem Zufall (Rang auf ± 0,02) |

### 43.3 Was aus jedem Ergebnis folgt (vorab)

| Ergebnis (E3) | Folge |
|---|---|
| **SCHLECHTER** | B4 wird gebaut wie §39.7. Die Mail nennt die Belegstufe in Dollar (*„Coins im unteren Fünftel lagen nach 12 Monaten im Mittel x Pp unter einem zufälligen Coin ihrer Klasse“*) |
| **nicht entscheidbar** | **keine Mail** (E-91: eine Handlung braucht einen Beleg). Die Reihenfolge steht nur im App-Tab, als Ordnung gekennzeichnet; Vorwärtsprotokoll |
| **BESSER** | B4 entfällt ganz; die Saldo-Ordnung bleibt Auskunft |

### 43.4 Ergebnis (11.10.2026; `b4_vormessung.py` → `.txt`, Gegenprobe `b4_gegenprobe.py` **4/4**)

**Teil 0** bestanden: Dosis ohne F9 genau wiedergegeben (E2 −7,3 · −3,2 · −0,1 · +1,0 · +9,2 / E3 −17,2 · −4,7 · +3,0 · +6,0 · +12,1).

| ab 2024 (E3, 20 Stichtage 02/2024–09/2025, 1.474 Anker im unteren Fünftel) | |
|---|---|
| **Abstand Dollar-Ertrag 12 M** (unteres Fünftel − Zelle) | **−12,51 Pp** |
| beständige Nullwelt (200) | Mittel +0,54 · 2,5./97,5. Perzentil **−6,51 / +10,76** · **Rang 0,000** |
| einfache Nullwelt (Vergleich) | −3,53 / +4,57 · Rang 0,000. ⚠️ **Fast halb so breit**: Eine Ziehung je Monat wäre zu eng gewesen (§43.2 bestätigt) |
| **Urteil nach §43.2** | **SCHLECHTER** |
| absolut | unteres Fünftel **−60,9 %** in 12 M, Zelle −48,4 % |
| Auskunft | gegen BTC −9,62 Pp · Median-Abstand −10,40 Pp · eingestellt = −100 %: −9,79 Pp |
| je Klasse | H **−33,9** · M −16,8 · S −9,4 Pp: in jeder Klasse schlechter |
| je Jahr | 2024 −17,0 · 2025 −7,0 Pp: in beiden Jahren schlechter |
| Saldo (§39.9) | −17,2 Pp |
| E2 (Auskunft) | −11,32 Pp, aber Nullwelt −29,5 / +39,8 → Rang 0,225, nicht entscheidbar (2021 war ein Season-Jahr, Streuung riesig) |
| **Teil G** (ohne die 10 Übernahmen) | 2,7 % der Anker mit anderem Fünftel; unteres Fünftel: 1 verlässt, 72 kommen neu (die Übernahmen lagen selbst oft unten) |

**Gegenprobe 4/4:**
- Ertrag aus Rohkursen an 19.681 Ankern (Abweichung 10⁻¹⁴);
- 1.474 Anker im unteren Fünftel;
- Abstand −12,51 Pp;
- beständige Nullwelt mit eigenem Zufall: Rang 0,000, Perzentile −6,57 / +9,62.

### 43.5 Der Selbsttest — nach der Vorabregel nicht bestanden, Ursache gemessen

| | vorab (§43.2) | gemessen |
|---|---|---|
| (a) Fehlalarm, 100 Zufallswerte × **40** Ziehungen | ≤ 5 % zweiseitig | **11 von 100** → nicht bestanden |
| (b) gepflanzt 0,3 × Perzentil + N(0,1) | SCHLECHTER | −2,4 Pp → nicht entscheidbar → nicht bestanden |

⚠️ **Das war ein Fehler in MEINEM Plan, und er ist gemessen, nicht behauptet:**

| Nachtrag (Auskunft) | Ergebnis |
|---|---|
| Stufung bei 40 Ziehungen: Eine Seite schlägt an, wenn höchstens 1 von 40 Ziehungen darunter liegt, mit 2/41 = **4,9 % je Seite, zusammen 9,8 %**. Die Grenze 5 % war mit 40 Ziehungen gar nicht erreichbar | 40 Ziehungen, je Seite gezählt: **5 und 6** von 100 (erwartet 4,9 / 4,9) |
| 200 Ziehungen, 100 Zufallswerte | 10 von 100 (erwartet ≈ 6; p ≈ 0,08) — offen, darum der große Lauf |
| **groß: 200 Zufallswerte × 1.000 Ziehungen** (`b4_selbsttest_gross.py`) | **4,5 %** zweiseitig (1,5 / 3,0 %, erwartet 2,6 / 2,6) · Rang gleichverteilt, **KS p = 0,19** · bei der Strenge des echten Befunds (Rang ≤ 0,005) **0,5 %** (erwartet 0,6 %) |
| Auflösung (b): gepflanzt s = 0,3 / 1 / 2 / 4, je 10 × 200 Ziehungen | −5,4 Pp in **2/10** · **−13,1 Pp in 10/10** · −22,6 in 10/10 · −30,8 in 10/10 |

⇒ **Fachlich:**
- Die beständige Nullwelt ist **richtig geeicht**: Fehlalarm 4,5 %, Rang gleichverteilt.
- Die Anlage findet einen Effekt von **der Größe des echten Befunds** sicher (−13 Pp in 10/10).
- Die vorab gewählte Pflanzung (−2,4 Pp) lag unter der Auflösung; die Grenze 5 % war bei 40 Ziehungen rechnerisch unerreichbar.
- Der echte Befund liegt bei Rang 0 von 200. Bei der Nullwelt geschieht das mit **0,5 %** (gemessen).

⇒ **Formal:** Nach der Vorabregel *„besteht (a) nicht → das Urteil gilt nicht“* gilt das Urteil **nicht**, bis der Nutzer entscheidet. Die Vorabfestlegung wird nicht still geändert (Regel *lange Läufe*, R-R11).

**Lehre für jeden künftigen Selbsttest** (gilt ab §44):
- mindestens **1.000** Ziehungen;
- das Soll **aus der Stufung gerechnet** (je Seite (k+1)/(n+1));
- die Pflanzung auf die **Größe des erwarteten Effekts** gelegt und als Auflösungskurve gemessen, nicht als eine Stärke.

### 43.6 Entschieden (11.10.2026; E-101)

Nutzer 11.10.: *„B4 ja … was meinst du mit durchgefallen, wenn das durch falsche Parameter oder fachlich begründet ist, dann verstehe ich die Frage nicht – wurde der Test mit Korrekturen wiederholt?“*

- **Ja, wiederholt und bestanden** (§43.5): 200 × 1.000 Ziehungen, Fehlalarm 4,5 %, Rang gleichverteilt; Auflösung −13 Pp in 10/10.
- ⇒ **Urteil SCHLECHTER gilt. B4 wird gebaut wie §39.7**, mit Mail *„Wenn du abbaust: zuerst X“* und der Belegstufe in Dollar (§43.3).
- **Vor dem Bau** (B4-Voranalyse, P18) bleibt: Universum am NB nach §42.1 (Betriebskopie + Produktionsreihen der Bestände nach der Übernahmeregel), Wirkung auf die Fünftel gemessen; D3-Stammdatei.
- **Lehre** (Memory): Scheitert ein Selbsttest an **meinen** Parametern, wird er korrigiert wiederholt und das Ergebnis **berichtet**, nicht als Frage vorgelegt.


## 44. K-1/K-2 — Einstieg je Asset nach Dominanz-Spitze: Messplan VOR der Messung (11.10.2026, zur Abstimmung)

Nutzer 11.10.: *„… dann K-1/K-2 Messplan vorlegen – prüfen und gegenprüfen“*. Grundlage: Auftrag K-Lösung §39.3 (E-89), Hinweis §37.4, Lage §42.5. Es ist die **letzte offene Spur** zu einem Einstieg je Asset.

### 44.1 Die Hypothese H-DM (Fassung n+1, E-63) — und wo sie herkommt

> **Ein H-Momentum-Einstieg (Regel §37.2 unverändert) an einem Tag, an dem die BTC-Dominanz in 30 T um ≥ 8,7 % gestiegen ist, schlägt BTC und einen zufälligen Highcap desselben Tages.**

| | |
|---|---|
| gefunden | auf **2024+** als Auskunft nach dem Urteil (§37.4): +6,3 Pp gegen BTC (n 71) gegen −0,8 Pp an den übrigen Tagen |
| ⚠️ daraus folgt | **2024+ ist die Wahlmenge.** Dort ist H-DM nur **Beschreibung**, kein Test (E-63, R-R11) |
| ⚠️ zweite Verunreinigung | Das **Momentum** selbst wurde auf **2023** gewählt (§35, Richtung 1,84). Ein Test auf 2023 bevorzugt daher Momentum allgemein |
| ⚠️ dritte | Die Schwelle 8,7 % ist der kleinste Dominanz-Anstieg an den Rally-Tiefs 2023–2026 (§33.1), also auch aus der Rückschau |

⇒ **Der Test isoliert deshalb das, was NICHT auf 2023 gewählt wurde: die Bedingung Dominanz-Spitze.**
- Verglichen werden H-Momentum-Einstiege **an** Spitzen-Tagen mit H-Momentum-Einstiegen **an** den übrigen Tagen desselben Jahres.
- Die Bevorzugung von Momentum auf 2023 trifft beide Arme gleich und hebt sich auf.
- Die Schwelle läuft als **Dosis** mit (5 / 8,7 / 12 / 15 %), damit ein Ergebnis nicht an der Rückschau-Schwelle hängt.

### 44.2 Machbarkeit (gezählt, vor dem Plan; `k37_*`-Ablagen, `richtung_historie.db`; Gegenprobe `k44_machbarkeit_gegenprobe.py` **3/3**, darin Teil 0 vorab wiedergegeben: +6,28 Pp / n 71 / −0,80 Pp)

| | Einstiege H | davon an Spitzen-Tagen | Monate | Coins |
|---|---|---|---|---|
| **2023 (Urteil, K-2)** | 114 | **29** | **6** | 21 |
| 2024+ (Wahl, nur Beschreibung) | 344 | 71 | 15 | 25 |
| Auskunft M 2023 / 2024+ | 512 / 1.211 | 123 / 245 | 7 / 18 | 94 / 113 |

- BTCDOM liegt ab **2023-01** vor (Desktop `richtung_historie.db`; am NB fehlt es mit Absicht). Spitzen-Tage 2023: 75 in 8 Monaten.
- ⇒ Die Mindestzahl (≥ 20 an ≥ 6 Monaten) ist **knapp** erfüllt. Die Trennschärfe wird schwach sein. Ob die Anlage einen Effekt der Größe von 2024+ auf 29 Fällen **überhaupt finden kann**, misst der Selbsttest (b), bevor ein Urteil gilt.

### 44.3 Festlegungen (vorab; Rechnung `k44_messung.py`, Desktop, nur lesend)

| | Festlegung |
|---|---|
| Einstiege | genau §37.2 (`k37_*`-Ablagen, Klasse H, Kauf d + 1, Zeitgrenze 30 T, Sperre je Coin), Zielgröße gegen BTC brutto |
| Spitzen-Tag | BTCDOM-Tagesschluss / Schluss 30 T vorher − 1 ≥ 8,7 % am Signaltag d (am Tag bekannt) |
| **Teil 0 (R-R11)** | auf 2024+ +6,3 Pp (n 71) / −0,8 Pp wiedergeben (± 0,1), sonst Abbruch |
| **A Bedingung (Haupt)** | 2023: Korb(Spitze) − Korb(übrige Tage), je Monat der Korb wie §37.2. **Nullwelt Zeitverschiebung:** die Spitzen-Reihe 2023 kreisförmig um 1.000 zufällige Versätze von 30–335 T verschoben (erhält Zahl und Länge der Episoden), Rang = Anteil < echt |
| **B absolut** | 2023: Korb(Spitze) gegen BTC > 0, und gegen **zufällige Highcaps desselben Tages** ohne Signal (gleicher Ausstieg, **1.000** Ziehungen), Rang |
| **Urteil 2023** | **TRÄGT**: A Rang ≥ 0,975 **und** B Korb > 0 mit Rang ≥ 0,975 **und** ≥ 20 Einstiege an ≥ 6 Monaten. **SCHADET**: A Rang ≤ 0,025. Sonst **nicht entscheidbar** |
| Lohnt | Korb(Spitze) − 0,72 % (H, Hin und Rück) > 0 |
| ⚠️ **Selbsttest** (Lehre §43.5: 1.000 Ziehungen, Soll mit der Stufung gerechnet, Auflösung als Kurve) | (a) 200 Placebo-Spitzenreihen (zufällige Episoden mit derselben Zahl und Länge wie 2023), je 1.000 Ziehungen: Fehlalarm zweiseitig ≤ **8 %** (erwartet 5,2 % + 2 Standardfehler). (b) **Auflösung:** auf die Spitzen-Einstiege 2023 +x Pp gepflanzt, x = 3 / 7 / 15, je 50 Wiederholungen: Wird **x = 7** (die Größe von 2024+) in < 80 % gefunden, lautet das Urteil **„nicht entscheidbar – Auflösung reicht nicht“**, gleich was A und B zeigen |
| Auskunft | Dosis 5 / 12 / 15 %; Zeitgrenze 21 / 42 T (K-1: *3–6 Wochen*); Median der Monate und Weglassprobe ohne den stärksten Monat (Lehre §40.4: ein Monat trug das Mittel); M an Spitzen-Tagen; 2024+ als Beschreibung mit denselben Kennzahlen |
| Gegenprobe | `k44_gegenprobe.py`: Spitzen-Tage aus SQL, Einstiege gegen die Ablage, Korb als eigene Monatsrechnung, Zeitverschiebung mit eigenem Zufall (Rang ± 0,03), Ertrag aus Rohkursen |

### 44.4 Was aus jedem Ergebnis folgt (vorab)

| Ergebnis 2023 | Folge |
|---|---|
| **TRÄGT und lohnt** | **K-Einstieg H-DM** als Kandidat: Ereignis-Mail *„Einstieg <Coin> (Highcap, Momentum nach Dominanz-Spitze): Ausstieg nach 30 T; gemessen 2023 + 2024“*, kleine Größe. Voraussetzung am NB: BTCDOM-Nachlader (D1). Bau erst nach Abstimmung (T-2) |
| trägt, frisst Kosten | kein Signal; Fakt in der App |
| **nicht entscheidbar** (auch: Auflösung reicht nicht) | kein Signal. **K-1 = Vorwärtsprotokoll** (A4-Schatten) mit BTCDOM-Nachlader am NB; Urteil nach ≥ 20 neuen Spitzen-Einstiegen |
| trägt nicht / schadet | H-DM verworfen. ⇒ **Ein Einzelcoin-Einstieg ist mit freien Daten ab 2023 nicht belegt** (§42.5); K bleibt leer, Spot-Kauf = Marktlage (Ampel) mit geordneter Kandidatenliste |

⚠️ **Ehrliche Erwartung, vorab:** Mit 29 Fällen in 6 Monaten ist **„nicht entscheidbar“** am wahrscheinlichsten. Der Wert der Messung liegt darin, das **sauber** festzustellen (Auflösung gemessen), statt die Spur offen liegen zu lassen. Ein Urteil kann nur der Vorwärtsweg bringen.

### 44.5 Ergebnis (11.10.2026; `k44_messung.py` → `.txt`, Gegenprobe `k44_gegenprobe.py` **5/5**)

Nutzer 11.10.: *„K-1/K-2 messen, prüfen und gegenprüfen“*.

**Teil 0** bestanden: 2024+ Spitze +6,28 Pp (n 71) / sonst −0,80 Pp.

| 2023 (Urteil) | |
|---|---|
| Einstiege H | 114, davon **29 an Spitzen-Tagen** in 6 Monaten (Spitzen-Tage 73 in 7 Episoden) |
| **A Bedingung** | Spitze **+4,09 Pp** · übrige −1,15 Pp · **Abstand +5,24 Pp** (2024+: +7,07) · Zeitverschiebung −16,85 / +11,34 · **Rang 0,792** |
| B absolut | gegen BTC +4,09 Pp · Zufall gleicher Tag +2,64 Pp · Rang 0,711 · nach Kosten +3,37 Pp |
| Selbsttest (a) | Fehlalarm 19 von 200 (9,5 %, Soll ≤ 8 %) → nicht bestanden |
| **Selbsttest (b) Auflösung** | +3 Pp **0 %** · +7 Pp **6 %** · +15 Pp **40 %** gefunden → **reicht nicht** (Bedingung: +7 Pp in ≥ 80 %) |
| **Urteil nach §44.3** | **nicht entscheidbar – Auflösung reicht nicht** |

**Gegenprobe 5/5:**
- Spitzen-Tage aus eigenem SQL (73 / 7);
- Einstiege gleich der Ablage;
- Ertrag aus Rohkursen (Abweichung 10⁻¹⁶);
- Korb +4,09 / −1,15;
- Zeitverschiebung **vollständig** über alle 276 Versätze: Rang **0,812** (Messung 0,792).

**Auskunft (kein Test):**

| | |
|---|---|
| Dosis | 5 % +0,45 / −3,04 · 12 % +5,77 / −1,52 · 15 % +0,72 / −1,07 Pp (n 8) — keine saubere Dosis |
| Monate (Spitze) | 03 −4,4 · 04 −6,4 · **06 +19,3** · 07 −7,9 · 10 +7,3 · **11 +16,7** · Median +1,42 Pp · ohne 06/2023 +1,04 Pp |
| Zeitgrenze | 21 T +2,27 / −5,23 · 42 T −0,26 / −6,12 Pp |
| M | 2023 −3,69 / −5,28 · 2024+ −4,57 / −5,20 Pp |

### 44.6 Einordnung (fachlich)

1. **Die Richtung wiederholt sich auf 2023** (Abstand +5,2 Pp, 2024+: +7,1). Das ist ein Hinweis, kein Nachweis: Die Zeitverschiebung streut von −17 bis +11 Pp, und zwei von sechs Monaten tragen das Mittel (Median der Monate +1,4 Pp).
2. **Die Anlage kann diese Frage auf 2023 nicht beantworten.** Selbst ein doppelt so großer Effekt (+15 Pp) wird nur in 40 % gefunden. Der Grund ist die **Zahl der Spitzen-Monate** (6), nicht die Rechnung.
3. **Selbsttest (a)** (9,5 % statt ≤ 8 %) betrifft dieses Urteil nicht, denn ein *nicht entscheidbar* kann nicht falsch-positiv sein. ⚠️ Für einen späteren Vorwärtstest ist die Nullwelt neu zu eichen: Die kreisförmige Verschiebung erhält die **Abstände** der Episoden, die Placebos nicht. Vorschlag: die Nullwelt **aus Placebo-Episoden** statt aus Verschiebungen.
4. ⚠️ **Auch vorwärts gibt es in nützlicher Zeit kein Urteil** (Rechnung, keine Wahl):
   - Die Streuung der Nullwelt bei 6 Spitzen-Monaten entspricht einem Standardfehler von ≈ 7,2 Pp.
   - Um +7 Pp mit 80 % zu finden, braucht es ≈ 2,5 Pp, also ≈ **8-mal so viele Spitzen-Monate (≈ 50)**.
   - Bei ≈ 6 Spitzen-Monaten je Jahr (2023 und 2024+ gleich) sind das **≈ 8 Jahre**.

### 44.7 Folge (vorab §44.4: *nicht entscheidbar*)

| | |
|---|---|
| Signal | **kein K-Einstieg** |
| K-1 | **Vorwärtsprotokoll** (A4-Schatten), wie vorab festgelegt. Voraussetzung am NB: BTCDOM-Nachlader (D1, Stufe 2). ⚠️ Nach 44.6 Punkt 4 ist dort **in absehbarer Zeit kein Urteil** zu erwarten. Es bleibt eine Beobachtung, kein Weg zum Signal |
| **Ziel E-85 (Einstieg je Asset)** | Mit freien Daten ab 2023 **in absehbarer Zeit nicht belegbar**: K-3 schadet, §35/§37/§38 tragen nicht, H-DM ist nicht entscheidbar. Der Spot-**Kauf** bleibt eine **Marktlage**-Entscheidung (Ampel C1) mit geordneter Kandidatenliste (A3); die **Führung** (B1, B3, B4) trägt |


## 45. Prüfung der UNGEMESSENEN Indikatoren für einen Einstieg je Asset (11.10.2026)

Nutzer 11.10.: *„Ok, mach noch eine Prüfung der ungemessenen Indikatoren – merke dir, wo wir stehen, und alles in Doku und Plan.“*

**Anlass:** Nach §44.7 ist ein Einstieg je Asset mit dem bisher Gemessenen nicht belegbar.

**Vorgehen:**
- Die Quelleninventare §27.2 (Spot) und Schritt7 §23.22/§23.26 (Hebel, O30) dienen als Grundlage; es wurde kein neues Schema angelegt.
- Für jede **ungemessene** freie Quelle prüft eine Probe drei Dinge: Ist sie erreichbar? Reicht die Historie zurück? Wie viel des Universums deckt sie ab?
- **Skripte:** `kp_quellenprobe.py` → `.txt` (Universum 398 Coins am Stichtag 01.09.2025, davon 330 mit CoinGecko-ID), Nachlauf Q2/Q3 `kp_quellenprobe_q23.txt`.
- ⚠️ Im ersten Lauf ergaben Q2 und Q3 „0 Zuordnungen“: Ich hatte das Feld `gecko_id` am falschen Endpunkt gesucht. Korrigiert über `/v2/chains` und `/protocols`, danach erneut gelaufen.

### 45.1 Was schon GEMESSEN ist (Einstieg je Asset, Spot) — damit es nicht wieder vorgeschlagen wird

| Gruppe | Merkmale | wo | Ergebnis |
|---|---|---|---|
| Kurs | Relativstärke 7/30 T, Umsatzschub, neues 90-T-Hoch, Schwankung, Tiefe, Dauer seit Hoch, Basisbildung, Abstand zum Tief, Stärke in der Klasse, Umsatzverlauf, Alter | §19, §35 | Bewegung statt Richtung; Richtung nur **defensiv** (Fortbestand) |
| Terminmarkt | Käuferanteil 7 T, Funding 7/30 T, OI 30/90 T | §19 F11/F12, §35 | Richtung 0,85–0,92, trägt nicht |
| On-chain / Fundament | aktive Adressen (F10), TVL gegen Kurs (F9) | §19 | F9 ordnet den Fortbestand (Watchlist), kein Einstieg |
| Regeln | Momentum je Klasse (§37), Ruhiger Boden (§40), Dominanz-Spitze H-DM (§44), Watchlist-Eintritt (§29), antizyklisch/Momentum Fassungen 1–4 (§15, §17) | | nichts trägt ab 2024 |
| Ereignisse | Binance-Listing, Futures-Start, Upbit-Listing (§38), Delisting/Monitoring (E-1) | | Verkaufsanlässe, kein Einstieg |
| Markt (kein Beitrag je Asset) | Liquidität, Stablecoins gesamt, MACD monatlich, Dominanz | §16, §20, §33 | nur Ampel/Kontext |
| Struktur | Höchstmenge, FDV, Kategorien, Gebühren-**Niveau** | §25.3 | Auskunft |
| nicht messbar | Verwässerung (CoinMetrics sieht Freigaben nicht) | §16.4 | — |

### 45.2 Was UNGEMESSEN ist — Quellenprobe (alle frei)

| # | Indikator (je Asset) | Gedanke | Quelle · Probe | Abdeckung Universum | Historie | Einordnung |
|---|---|---|---|---|---|---|
| **U1** | **Stablecoin-Zufluss je Kette** (90 T, gegen den Kurs des Kettentokens) | Kapital fließt in die Kette, **bevor** der Token nachzieht; je Asset verschieden (Regel *Beitrag je Asset* ✔). ⚠️ Marktweit war die Stablecoin-Faustregel **umgekehrt** (§16.4); je Kette ist ungeprüft | DefiLlama `stablecoincharts/{Kette}` ✔ | **64** Kettentoken (ADA, ALGO, APT, ARB, AVAX, BNB, NEAR, INJ, KAIA, OP …) | ab ≈ 2022 | ⭐ **Kandidat** |
| **U2** | **Gebühren-Wachstum gegen Kurs** (90/180 T) | wie F9 (TVL gegen Kurs), aber mit **Nutzung statt Kapital**: Die Nutzung zieht an, der Kurs noch nicht | **schon am Desktop** `gebuehren.db` (DefiLlama) | **121** (Ketten 73, Protokolle 48) | täglich ab 2018 | ⭐ **Kandidat**, Daten liegen vor |
| **U3** | **Halter-Einnahmen** (Rückkauf/Verbrennen/Ausschüttung) Niveau und Wachstum | Der Token ist ein Anteil statt nur ein Stimmrecht | schon am Desktop `gebuehren.db` | **88** | ab 2018 | Kandidat, kleiner Kreis |
| **U4** | **MVRV je Altcoin** (Kurs gegen den Durchschnittseinstand der Halter) | Bewertung je Asset; bisher nur BTC/ETH gemessen | CoinMetrics Community ✔ (CC BY-NC) | **43** (H/M, ältere Coins) · dazu Transaktionen 45 | lang | Kandidat, nur große Coins |
| **U5** | **Beta / Korrelation zu BTC** (90 T) | Eigenständige Coins im fallenden Altmarkt; aus Kursen, kein Abruf | Messbasis ✔ | **100 %** | ab 2019 | Kandidat, billig |
| U6 | Top-Trader-Long/Short, Taker-Verhältnis (täglich) | Positionierung | Binance-Archiv `futures/um/daily/metrics` ✔ (LINK, INJ 2023 vorhanden) | Futures-Coins | ab 12/2021 | ⚠️ niedrige Erwartung: Long/Short trug im Hebel nicht (N-f 0/4), Terminmarkt zeigt Bewegung statt Richtung (§35) |
| U7 | **Nachrichtenaufkommen** je Asset gegen den eigenen Schnitt | Aufmerksamkeit führt eher zu **Fortsetzung** (Literatur O30) und würde damit zu K-Momentum passen | Free Crypto News ✔ erreichbar · Archiv, Abdeckung, Lizenz **ungeprüft** (Datenprobe K5 aus P2 nie gemacht) | ? | ab 2017 (laut Anbieter) | erst **Datenprobe** |
| U8 | Wikipedia-Seitenaufrufe | Aufmerksamkeit | Wikimedia ✔ | **≈ 8 %** (5 von 60) | ab 2015 | ✘ entfällt (Abdeckung) |
| U9 | GitHub-Aktivität | Entwicklung | Repo-Verweis bei CoinGecko 4 von 12; GitHub ohne Schlüssel 60 Abrufe/h | ≈ ⅓ | über Commit-Listen, aufwendig | zurückgestellt |
| U10 | DEX-Umsatz je Protokoll | Nutzung | DefiLlama ✔ | **8** | teils erst ab 2026 | ✘ entfällt |
| — | Token-Freigaben, Liquidationen (Historie), Börsenbestände, Social (X/Reddit), Google Trends | | kostenpflichtig oder ohne freie Schnittstelle | | | ✘ Projektregel *nur kostenfrei* (Liquidationen nur vorwärts) |

### 45.3 Einordnung (fachlich)

- **Neu ist eine Familie, die nie gemessen wurde: Nutzung und Kapitalfluss *je Kette/Protokoll* gegen den Kurs** (U1, U2, U3), dazu Bewertung je Coin (U4) und Eigenständigkeit (U5).
  - Kurs, Umsatz und Terminmarkt sind ausgeschöpft.
  - Die Fundamentaldaten wurden bisher nur als **Niveau** (Struktur) oder als **TVL** (F9) genutzt.
- ⚠️ **Ehrliche Erwartung:** Die bisherigen Fundamental-Merkmale ordneten den **Fortbestand** (defensiv), nicht den Ausbruch (§30). Möglich ist, dass auch U1 bis U4 nur defensiv wirken; dann taugen sie für L/B4, nicht für einen Einstieg.
- **Prüfregeln, die gelten:**
  - Wahl auf **2023**, Urteil **ab 2024**;
  - Spiegelprobe (Richtung statt Bewegung);
  - zweiseitig;
  - je Asset gegen die Klasse;
  - Selbsttest mit 1.000 Ziehungen und der Grenze aus der Stufung (§43.5).

### 45.4 Vorschlag (zur Abstimmung)

| Schritt | Inhalt | Aufwand |
|---|---|---|
| **1 · Stufe-1-Vorprüfung** U1, U2, U3, U4, U5 in **einem** Lauf wie §35 (`tc_vorpruefung`): Richtung (Lift Lauf ×1,3 gegen Absturz ÷1,3 in 30 T, oberes und unteres Fünftel je Klasse) **nur auf 2023**, ab 2024 nur Anzahlen | Desktop, nur lesend; Ladung U1 (64 Abrufe DefiLlama) und U4 (43 Abrufe CoinMetrics) nach `data/_spot/` | klein |
| 2 · Datenprobe U7 (Nachrichten) | Archivtiefe, Abdeckung unserer Coins 2023–2026, Lizenz | klein |
| 3 · Messplan je Kandidat mit Richtung ≥ 1,2 auf 2023 | vorab, wie §37/§44, Urteil ab 2024 | je Kandidat |
| — | U6 nur, wenn Schritt 1 etwas findet (niedrige Erwartung); U8, U10 entfallen; U9 zurückgestellt | |

Trägt nichts aus Schritt 1, gilt §44.7 ohne Vorbehalt: Ein Einstieg je Asset ist mit freien Daten nicht belegbar, und der Spot-Kauf bleibt eine Marktlage-Entscheidung.

### 45.5 Stufe-1-Vorprüfung U1–U5 — Festlegung VOR dem Lauf (11.10.2026)

Nutzer 11.10.: *„Ja, Vorprüfung U1–U5 laufen lassen, prüfen und gegenprüfen“*.

| | Festlegung |
|---|---|
| Rechnung | genau `tc_vorpruefung.py` (§35): Ziele *Lauf* (Coin/BTC ≥ ×1,3 binnen 30 T) und *Absturz* (≤ 1/1,3), Grundgesamtheit Watchlist-Klassen des Monats ohne BTC/ETH/SOL, Querschnitt je Tag |
| **Wahl** | **2023** (Signale bis 01.12.2023, damit kein Fenster in 2024 reicht). **Ab 2024 nur Abdeckung und Anzahlen**, keine Kennzahl |
| Laden (`kp46_lade.py`, frei, ohne Schlüssel) | U1: DefiLlama `stablecoincharts/{Kette}` für die 64 Kettentoken → `data/_spot/stablecoins_kette.db` · U4: CoinMetrics Community `CapMVRVCur` für die 43 Altcoins → `data/_spot/coinmetrics_alt.db`. U2/U3 liegen in `gebuehren.db`, U5 rechnet aus Kursen |
| **U1** `stab90` | log(Stablecoin-Bestand der Kette **d − 1** / d − 91) − log(Kurs d / d − 90) |
| **U2** `gebuehr90` | log(30-T-Mittel der Gebühren **d − 1** / dasselbe d − 91) − log(Kurs d / d − 90) · Auskunft `gebuehr180` |
| **U3** `halter90` | wie U2 mit den Halter-Einnahmen |
| **U4** `mvrv` | CapMVRVCur am Tag **d − 1** (Niveau) |
| **U5** `korr90` | Korrelation der Tagesrenditen mit BTC über 90 T · Auskunft `beta90` |
| Querschnitt | ≥ 30 Coins mit Merkmal (wie §35). Erreicht ein Merkmal das an weniger als der Hälfte der Tage 2023, wird es **zusätzlich** mit ≥ 15 ausgewiesen und als *kleiner Querschnitt* gekennzeichnet |
| Ausgabe je Merkmal | oberes **und** unteres Fünftel (zweiseitig): Lift Lauf, Lift Absturz, **Richtung** = Lift Lauf / Lift Absturz, Ende 30 T gegen alle, Coin-Tage im Fünftel; Richtung je Klasse H/M/S als Auskunft |
| **Kandidat für einen Messplan** | Richtung **≥ 1,2** auf einer Seite (das obere Zehntel der 84 Felder in §35 begann bei 1,18) **und** ≥ 300 Coin-Tage im Fünftel. ⚠️ Das ist eine **Auswahl**, kein Nachweis: 5 Merkmale × 2 Seiten = 10 Felder; das Urteil fällt erst in einem vorab festgelegten Plan ab 2024 |
| Gegenprobe (`kp46_gegenprobe.py`) | Merkmalswerte an je 25 zufälligen Coin-Tagen aus den **Rohquellen** mit eigener Rechnung; Richtung für zwei Merkmale mit eigener Schleife; Abdeckung aus eigenem SQL |

### 45.6 Ergebnis Stufe 1 (11.10.2026; `kp46_vorpruefung.py` → `.txt`, Gegenprobe `kp46_gegenprobe.py` **4/4**)

**Geladen** (`kp46_lade.py`, frei): Stablecoins für 64 Kettentoken (78.469 Tageswerte), MVRV für 60 Altcoins (109.709 Tageswerte), beide nach `data/_spot/`.

| Merkmal (Wahl 2023) | Abdeckung 2023 / ab 2024 | oberes Fünftel: Richtung (Lift Lauf / Absturz) | unteres Fünftel: Richtung | je Klasse (Kandidatenseite) | Urteil Stufe 1 |
|---|---|---|---|---|---|
| **U2 `gebuehr90`** Gebühren-Wachstum gegen Kurs | 41 / **117** Coins | **1,25** (1,47 / 1,18) · Ende +2,0 Pp · 1.582 Coin-Tage, 34 Coins | 0,89 · Ende −3,2 Pp | M 1,29 · S 2,55 · H zu wenige | ⭐ **Kandidat**, Richtung wie vermutet |
| **U1 `stab90`** Stablecoins je Kette gegen Kurs | 33 / 61 | 0,57 | **1,29** (1,27 / 0,99) · Ende +0,8 Pp · 1.032 Coin-Tage, 21 Coins | **S 2,08** · M 0,84 · H 0,61 | Kandidat **formal**: Richtung **gegen** die Vermutung, nur in S |
| U3 `halter90` | **12** / 60 | — | — | — | **2023 nicht prüfbar** (nie ≥ 15 Coins am Tag) |
| U4 `mvrv` | 49 / 48 | 0,94 | 0,88 | — | trägt keine Richtung |
| U5 `korr90` | 349 / 480 | 1,06 | 0,85 | — | trägt keine Richtung |
| Auskunft `beta90` | 349 / 480 | 0,94 | 0,91 | | — |
| Auskunft `gebuehr180` | 38 / 117 | 2,10 (nur 105 Tage) · bei 15 Coins 1,18 | 1,46 · bei 15 Coins 1,37 | | ⚠️ **beide** Enden > 1: nicht monoton, eher Rauschen |

**Gegenprobe 4/4:**
- Merkmalswerte an 100 zufälligen Coin-Tagen aus den Rohquellen mit eigener Rechnung, 0 Abweichungen;
- Lauf und Absturz aus Rohkursen, 0 Abweichungen;
- Richtung beider Kandidaten aus eigener Tagesschleife: 1,249 und 1,289.
- ⚠️ Im ersten Lauf der Gegenprobe zeigte G1 76 Abweichungen. Der Fehler lag in der **Gegenprobe**: Sie zog Coin-Tage ohne Merkmal, weil `stack()` in dieser pandas-Version leere Werte behält. Korrigiert; die Messung war nicht betroffen (G3 stimmte schon).

### 45.7 Einordnung (fachlich)

1. **U2 Gebühren-Wachstum gegen Kurs ist die einzige Spur mit Substanz.**
   - Die Richtung ist die vermutete: Die Nutzung zieht an, der Kurs noch nicht → Läufe häufiger.
   - Sie stimmt in M und S überein, und ab 2024 sind **117 Coins** abgedeckt; ein Test wäre also möglich.
   - ⚠️ Lift Absturz 1,18 zeigt: Ein Teil ist **Bewegung**.
2. **U1 Stablecoins je Kette** zeigt das **Gegenteil** der Vermutung (wenig Zufluss → mehr Läufe), und nur bei Smallcaps.
   - Das passt zu §16.4: Marktweit war die Stablecoin-Faustregel umgekehrt.
   - Formal ein Kandidat, fachlich schwach.
3. **Mehrfachtesten:** 2 von 10 Haupt-Feldern liegen über 1,2. In §35 lag das obere Zehntel aller 84 Felder ab 1,18.
   - 2 von 10 ist also **nicht weit über dem, was der Zufall liefert**.
   - ⇒ Das ist eine Auswahl, kein Hinweis auf einen Effekt; erst der Test ab 2024 entscheidet.
4. **MVRV je Altcoin und Beta/Korrelation zu BTC tragen keine Richtung** (0,85–1,06). Damit sind sie für den Einstieg erledigt.

### 45.8 Folge (vorab §45.5) und Vorschlag

| | |
|---|---|
| nach der Regel | **U2 oben** und **U1 unten** sind Kandidaten für einen Messplan |
| **Vorschlag** | **ein** Messplan mit **U2 `gebuehr90` oben als Haupt** und U1 unten als zweite Hypothese. Bonferroni über 2, Urteil **ab 2024**, Zielgröße 30 T gegen BTC wie §37, Nullwelt gleiche Klasse am selben Tag. Dazu die Lehren §43.5: 1.000 Ziehungen, Grenze aus der Stufung, Auflösung als Kurve; Kosten getrennt |
| ehrliche Erwartung | eher *trägt nicht*: Der Treffer liegt im Bereich der Auswahl, und ein Teil ist Bewegung |
| erledigt | U4 MVRV, U5 Korrelation/Beta (keine Richtung), U3 (2023 nicht prüfbar; ab 2024 60 Coins, aber ohne Wahlmenge nur als Beschreibung) |


## 46. Messplan U2/U1 — Einstieg je Asset aus Gebühren-Wachstum und Stablecoin-Zufluss je Kette, VOR der Messung (11.10.2026, zur Abstimmung)

Nutzer 11.10.: *„Ja, Messplan U2/U1 vorbereiten, prüfen und gegenprüfen“*. Grundlage: Stufe 1 §45.6–45.8 (Wahl 2023).

**Fragen:**
- **U2 (Haupt):** Bringt ein Kauf von Coins, deren **Gebühren in 90 T stärker gewachsen sind als ihr Kurs** (oberes Fünftel), in den folgenden 30 T mehr als BTC **und** mehr als ein zufälliger Coin derselben Klasse, der ebenfalls Gebühren hat?
- **U1:** Dasselbe für Kettentoken, deren **Stablecoin-Bestand schwächer gewachsen ist als ihr Kurs** (unteres Fünftel). Diese Seite steht **gegen** die ursprüngliche Vermutung und kommt allein aus der Zweiseitigkeit.

### 46.1 Prüfung und Gegenprüfung des Plans (`k47_machbarkeit.py` → `.txt`, Gegenprobe `k47_machbarkeit_gegenprobe.py` **6/6**)

| | U2 `gebuehr90` oben | U1 `stab90` unten |
|---|---|---|
| **Teil 0 (R-R11)** | Stufe 1 wiedergegeben: 1,249 | 1,289 |
| Einstiege 2023 (Wahl) | 78 · 9 Monate · 34 Coins | 55 · 7 Monate · 21 Coins |
| **Einstiege ab 2024 (Urteil)** | **765** · 32 Monate · **114 Coins** (H 117 · M 312 · S 336) | **433** · 29 Monate · 57 Coins (H 114 · M 197 · S 122) |
| Nullwelt-Vorrat je Tag und Klasse, **mit Merkmal**, ohne Signal | min 3 / Median 25 | min 4 / Median 15 |
| dasselbe, alle Coins der Klasse (Auskunft) | min 13 / Median 86 | min 14 / Median 76 |
| bei Bitpanda handelbar | 95 % | 96 % |

**Gegenprobe 6/6:**
- zweite Umsetzung Tag für Tag mit eigener Sperre und eigenem Perzentil: dieselben 765 / 433 Einstiege;
- keine überlappenden Haltezeiten;
- Vorrat selbst gezählt (min 6 bzw. 5 an 30 Stichproben).

⇒ Die Mindestzahl (≥ 20 an ≥ 6 Monaten) ist weit erfüllt.

### 46.2 Festlegungen (vorab; Rechnung `k47_messung.py`, Desktop, nur lesend)

| | Festlegung |
|---|---|
| Grundgesamtheit | Watchlist-Klassen des Monats ohne BTC/ETH/SOL (wie §35/§37), Kurse bis 20.09.2026 |
| **Signal** | am Tagesschluss d: Merkmal im **oberen** (U2) bzw. **unteren** (U1) Fünftel des Tagesquerschnitts (≥ 30 Coins mit Merkmal); externe Werte bis d − 1 |
| Einstieg / Ausstieg | Kauf zum Schluss d + 1, **Zeitgrenze 30 T**; eingestellt → letzter Kurs; **eine Sperre je Coin über alle Klassen** (§37.6) |
| Zielgröße | Ertrag **gegen BTC** über dieselbe Haltedauer, brutto (Regel 2) |
| Gewichtung | je Monat der Korb, dann Mittel über die Monate |
| Mehrfachtesten | zwei Hypothesen → jede Schwelle 0,975 (Bonferroni) |
| ⚠️ **Nullwelt (Haupt)** | an denselben Einstiegstagen gleich viele **zufällige Coins derselben Klasse MIT Merkmal und ohne Signal**, gleicher Ausstieg, **1.000** Ziehungen (mit Zurücklegen, wenn der Vorrat kleiner ist; der Anteil wird ausgewiesen). **Warum mit Merkmal:** Sonst misst der Vergleich *„Coins mit Gebühren gegen den Rest“* statt das **Wachstum**. Auskunft: Nullwelt aus allen Coins der Klasse |
| **TRÄGT (ab 2024), je Hypothese** | (1) Korb > 0, Block-Bootstrap über Monate (2.000, Blöcke zu 3) ≥ 0,975 · (2) Rang gegen die Nullwelt ≥ 0,975 · (3) Spiegelprobe: Richtung (Lauf ×1,3 / Absturz ÷1,3 in 30 T) der Einstiege gegen dieselbe der Nullwelt > 1 · (4) ≥ 20 Einstiege an ≥ 6 Monaten |
| zweiseitig | Korb < 0 und Bootstrap ≤ 0,025 → **SCHADET** |
| **Lohnt** | zusätzlich: Korb − Kosten der Klasse > 0 (Hin und Rück H 0,72 · M 1,76 · S 6,4 %), je Klasse ausgewiesen |
| **Selbsttest** (Lehre §43.5) | (a) 200 Zufalls-Signale: je Tag gleich viele zufällige Coins **mit Merkmal** derselben Klasse als „Signal“, je 1.000 Ziehungen → Fehlalarm *TRÄGT* ≤ **5 %** (erwartet ≤ 2,5 % aus der Stufung + 2 Standardfehler). (b) **Auflösung:** Die Erträge der echten Einstiege werden durch eine Stichprobe der Nullwelt-Erträge desselben Tages und derselben Klasse **+ x Pp** ersetzt, x = 2 / 5 / 10, je 50 Wiederholungen. Findet die Anlage **x = 5 Pp** (etwa die Kosten von Midcaps und Smallcaps) in < 80 %, lautet das Urteil *„nicht entscheidbar – Auflösung reicht nicht“* |
| Auskunft (nach dem Urteil) | Nullwelt aus allen Coins der Klasse; je Klasse; je Jahr; Zeitgrenze 15 / 60 T; Median der Monate und ohne den stärksten Monat; Weglassprobe ohne die 5 Coins mit dem größten Beitrag; nur Bitpanda-handelbar; Anteil der Einstiege mit Vorrat < 5 |
| Gegenprobe | `k47_messung_gegenprobe.py`: Ertrag aus Rohkursen, Korb als eigene Monatsrechnung, Nullwelt **analytisch** (Mittel des Vorrats je Tag) gegen gezogen, Spiegelprobe aus eigener Relativreihe |

### 46.3 Was aus jedem Ergebnis folgt (vorab)

| Ergebnis je Hypothese | Folge |
|---|---|
| **TRÄGT und lohnt** (in einer Klasse) | **K-Einstieg** für diese Klasse als Kandidat: Ereignis-Mail *„Einstieg <Coin>: Gebühren +x % in 90 T bei Kurs +y %; Ausstieg nach 30 T; gemessen ab 2024 besser als Zufall“*, kleine Größe, Vorwärtsprotokoll. **Voraussetzung am NB:** Gebühren-Nachlader (DefiLlama, frei; fehlt heute am NB, §27.3) bzw. Stablecoins je Kette. Bau erst nach Abstimmung (T-2) |
| trägt, die Kosten fressen es | kein Signal; Fakt im App-Tab |
| nicht entscheidbar (auch: Auflösung) | Vorwärtsprotokoll |
| trägt nicht / schadet | verworfen. ⇒ §44.7 gilt **ohne Vorbehalt**: Ein Einstieg je Asset ist mit freien Daten nicht belegbar |

⚠️ **Ehrliche Erwartung, vorab:** eher *trägt nicht*.
- Der Treffer in Stufe 1 liegt im Bereich der Auswahl (2 von 10 Feldern über 1,2).
- Lift Absturz 1,18 heißt: Ein Teil ist Bewegung.
- Die Kosten bei den Smallcaps (6,4 %) stellen einen hohen Anspruch.

### 46.4 Ergebnis (12.10.2026; `k47_messung.py` → `.txt`, Gegenprobe `k47_messung_gegenprobe.py` **8/8**)

Nutzer 11.10.: *„Ja, Messung U2/U1 laufen lassen, prüfen und gegenprüfen“*.

| ab 2024 | **U2 Gebühren-Wachstum, oben** | **U1 Stablecoins je Kette, unten** |
|---|---|---|
| Einstiege | 765 · 32 Monate · 114 Coins | 433 · 29 Monate · 57 Coins |
| **Korb gegen BTC** | **−4,64 Pp** (Median der Monate −5,56) · Bootstrap **0,004** | **−4,02 Pp** (−5,40) · Bootstrap 0,027 |
| Nullwelt mit Merkmal | −5,39 Pp (−6,99 / −3,69) · **Rang 0,818** | −5,83 Pp (−7,46 / −3,90) · **Rang 0,965** |
| Abstand zur Nullwelt | +0,75 Pp | +1,81 Pp |
| Spiegel | 1,19 (Lauf 14 % / Absturz 23 %; Nullwelt 12 / 23 %) | 0,99 |
| nach Kosten | −8,28 Pp | −6,81 Pp |
| Selbsttest (a) Fehlalarm | **0 von 200** ✔ | 0 von 200 ✔ |
| **Urteil nach §46.2** | **SCHADET** (formal: der Korb liegt sicher unter BTC) | **TRÄGT NICHT** |

**Auskunft:**

| | U2 | U1 |
|---|---|---|
| Nullwelt alle der Klasse | −4,70 Pp, Rang 0,53 | −5,22 Pp, Rang 0,85 |
| je Klasse | H −2,81 · M −7,53 · S −2,64 Pp | H −0,67 · M −4,20 · S −7,78 Pp |
| je Jahr | 2024 −3,70 · 2025 −7,78 · 2026 −1,34 | 2024 −1,34 · 2025 −9,82 · 2026 +1,67 |
| ohne stärksten Monat · Weglassprobe · nur Bitpanda | −5,62 · −5,40 · −4,62 | −5,59 · −6,74 · −4,04 |
| Zeitgrenze 15 / 60 T | −2,16 / −9,48 | −2,43 / −12,16 |

**Gegenprobe 8/8:**
- Ertrag aus Rohkursen an allen 765 / 433 Einstiegen (Abweichung 10⁻¹⁶);
- Korb als eigene Monatsrechnung;
- Nullwelt **analytisch** −5,39 / −5,83 Pp gleich der gezogenen;
- Lauf und Absturz an je 60 Einstiegen aus eigener Relativreihe.

### 46.5 Selbsttest (b) — Planfehler, korrigiert wiederholt (Lehre §43.5/§43.6: berichten, nicht fragen)

| | vorab (§46.2) | korrigiert (`k47_aufloesung_nachtrag.py`, 100 × 1.000) |
|---|---|---|
| Frage | +x Pp ergibt das **volle** Urteil TRÄGT (auch Korb > 0) | +x Pp wird **gegen die Nullwelt** gefunden (Rang ≥ 0,975) |
| U2 | +2 Pp 0 % · **+5 Pp 0 %** · +10 Pp 90 % | +2 Pp 59 % · **+3 Pp 92 %** · **+5 Pp 100 %** · +10 Pp 100 % |
| U1 | 0 % · 0 % · 0 % | 46 % · 90 % · 100 % · 100 % |

- **Ursache:** Die Nullwelt liegt bei −5,4 / −5,8 Pp. Ein gepflanzter Vorsprung von +5 Pp hebt den Korb deshalb nicht über null, und TRÄGT verlangt Korb > 0. Damit war der Test für x = 5 **rechnerisch unbestehbar**; er hätte die Fähigkeit der Anlage gemessen, BTC zu schlagen, nicht ihre Auflösung.
- ⇒ Die Anlage **löst** +3 Pp in ≥ 90 % auf. Das echte Ergebnis (+0,75 / +1,81 Pp) liegt **darunter**: Es fehlt nicht an Auflösung, es fehlt am Effekt.
- ⇒ Das Urteil **gilt**: U2 SCHADET, U1 TRÄGT NICHT.

### 46.6 Was das heißt (Folge vorab §46.3: *trägt nicht / schadet*)

1. **Weder Gebühren-Wachstum noch Stablecoin-Zufluss je Kette ergeben einen Einstieg.**
   - Ein Kauf verliert in 30 T **4–5 Pp gegen BTC**.
   - Ein zufälliger Coin derselben Klasse mit Merkmal verliert ähnlich viel (−5,4 / −5,8 Pp).
   - Wie in §37: Es ist der **Altmarkt**, der gegen BTC verliert. Die Merkmale schieben das um ≤ 2 Pp, zu wenig gegen die Kosten (2,8–3,6 % im Mittel).
2. **„Schadet“ bei U2** heißt nicht, dass das Merkmal umkehrt (Rang 0,82 gegen die Nullwelt). Es ist der absolute Verlust gegen BTC, den die ganze Klasse trägt.
3. **Kürzer ist besser** (15 T −2 Pp, 60 T −9 bis −12 Pp): dasselbe Muster wie in §31.7 und §37.4.
4. ⇒ **§44.7 gilt jetzt ohne Vorbehalt:** Mit den freien Daten (Kurs, Umsatz, Terminmarkt, Ankündigungen, Dominanz, TVL, Adressen, Gebühren, Stablecoins je Kette, MVRV, Korrelation) ist ab 2024 **kein Einstieg je Asset belegbar**.
   - Der Spot-**Kauf** bleibt eine **Marktlage**-Entscheidung (Ampel C1) mit geordneter Kandidatenliste (A3).
   - Die **Führung** (B1, B3, B4) trägt.
5. **Was offen bleibt** (nicht als Einstieg, sondern als Beobachtung): U7 Nachrichten (Datenprobe), U3 Halter-Einnahmen (erst ab 2024 genug Coins, ohne Wahlmenge), U6 Positionierung (niedrige Erwartung). Keines davon rechtfertigt nach diesem Gesamtbild eine weitere Messrunde **vor** dem Bau der Führung.


## 47. Voranalyse P16 — Spot B3 Upbit-Verkaufsanlass (12.10.2026, im Bündel mit P15)

Nutzer 12.10.: *„Ja, Voranalyse P15 + P16 vorbereiten, prüfen und gegenprüfen“*. Grundlage: §38.4 (gemessen), §39.7 (Handlung, E-91), §42.2 (Halter-Sicht in Dollar). P15 steht im Plan_Asset_Lebenszyklus unter **G-Y**.

**Fakten** (`p15p16_voranalyse.py`, NB-Sicherung 11.10. 11:49; Gegenprobe `p15p16_gegenprobe.py` **4/4**):

| | |
|---|---|
| Kreis heute | L-Bestände **ohne** KRW-Markt bei Upbit: **11** (ASTER, BEAMX, BNB, BRETT, CAT, HYPE, KAS, QNT, SUPRA, TURBO, VSN). Die Gegenprobe über eine zweite Schnittstelle (`/v1/ticker`) liefert dieselben 11. XDC käme am NB hinzu, wenn es dort in der Watchlist steht |
| Zuordnung | Upbit-Kürzel = Bitpanda-Symbol, außer `symbol_zuordnung.csv` mit Faktor 1 (**CANTON → CC**) |
| Archiv | 785 Meldungen 2017-10 bis 2026-10-08; nach der Regel der Messung **137 KRW-Listings, alle ab 2024**. Gegenprobe über `c2_messung.ereignisse`: 137 |
| **Häufigkeit** | ab 2024 trafen **4** Listings einen heutigen Bestand (BIO 10/2025, **MON** 11/2025, TAO 02/2026, CC 04/2026), also ≈ **1,5 im Jahr**. ⚠️ **Korrektur zu §42.2:** Dort stand 3, weil MON außerhalb der gemessenen Menge lag (kein Binance-Spot) |
| Schnittstelle | `api-manager.upbit.com/api/v1/announcements` (Kategorie *trade*) und `api.upbit.com/v1/market/all`, beide frei, ohne Schlüssel, heute erreichbar |

### 47.1 Die Regel — wie gemessen, nichts neu gewählt

| | gemessen (§38) | Betrieb |
|---|---|---|
| Ereignis | Upbit-Meldung *trade*, Titel mit *신규 거래지원* und *KRW*, Kürzel in Klammern **vor** dem Stichwort | **dieselbe** Regel (eine Funktion; Teil 0 prüft sie am Archiv: 137 gleich) |
| Zeitpunkt | Veröffentlichung (`first_listed_at`), Kauf/Bezug **+4 h** | stündlicher Abruf; Mail im nächsten Lauf nach der Meldung |
| Wirkung | 7 T **−10 Pp** gegen BTC, in Dollar **−8,5 %**, fällt in 25 von 32 | — |
| Handlung | — | **„X verkaufen – in den nächsten Stunden“**, die **ganze** Position (frei + gestakt). Gemessen ist *Halten gegen Nicht-Halten* der ganzen Position; eine Teilmenge wäre eine neue Wahl |

### 47.2 Bauweise (Vorschlag)

| Teil | Inhalt |
|---|---|
| `agent/spot_upbit.py` | reine Rechnung: `listing(titel)` (die Regel), `kreis` (= `spot_mitnahme.kreis` ohne KRW-Markt), `lauf` (Meldungen holen, neu ablegen, Fälle bilden), `mail`. Liest die Produktion nur `mode=ro`, schreibt nur `spot_betrieb.db` (Tabellen `upbit_meldung`, `upbit_lauf`, Protokoll D7) |
| Job `spot_upbit_job` | **stündlich** (Minute :40, abseits von O29 :58 und dem Nachlader :05), nur am Betriebsgerät, **eigenständig** (nicht an der Rollen-Kette, Lehre H15) |
| Fristen | Mail nur, wenn die Meldung **≤ 6 h** alt ist (gemessen +4 h, eine Stunde Abrufraster und Puffer). Älter → *verpasst*, keine Mail. **Erster Lauf** setzt eine Startmarke: alte Meldungen werden nur abgelegt |
| Schalter | `spot_upbit_aktiv` in `regel0_betrieb.yaml`, Vorgabe **aus**: Protokoll ja, Mail nein (Muster B1) |
| Mail (E-91) | Betreff *„Spot: X verkaufen (Upbit-Listing)“*. **1 Was tun:** ganze Position, in den nächsten Stunden. **2 Warum:** Belegstufe genau nach §42.2 (*„gegen BTC gemessen: Halten schadet; in Dollar fiel der Coin in 25 von 32 Fällen, im Mittel −8,5 % in 7 T“*). Für Coins **ohne** Binance-Spot (KAS, BRETT, SUPRA, VSN): *„gemessen auf Coins mit Binance-Spot, dieser liegt außerhalb“*. **3 Kontext:** Kurs seit der Meldung, Kosten D6, Wochen- und Tageschart (O45), Link zur Meldung. **4 Technik** |
| Sichtbar | Teilexport-Abschnitt *SPOT-UPBIT (B3)*, Statusseite (Betrieb-Zeile, Schalterkarte), GUI-3 Spalte *Upbit KRW* |
| **nicht in P16** | **Futures-Start** (Binance-Katalog 48): Nach §39.7 gibt es dafür keine eigene Mail, nur den Zusatz in der Abbau-Zeile → kommt mit **P18 (B4)** |

### 47.3 Risiken und Prüfpunkte

| | |
|---|---|
| Kürzel falsch zugeordnet | nur über `symbol_zuordnung` (Faktor 1); ein Listing eines **anderen** Coins mit gleichem Kürzel wäre möglich → die Mail nennt den Upbit-Titel wörtlich |
| Upbit nicht erreichbar | Fehler in `upbit_lauf`, keine Mail, scheitert nie nach außen (P-8); die Statusseite zeigt den letzten Fehler |
| Doppelte Meldung (Upbit ändert den Titel) | Schlüssel = Meldungs-ID **und** Kürzel; Mail je Kürzel einmal |
| Rückwirkung | keine auf Hebel/O29: eigene Tabellen, eigener Job, eigener Schalter |
| Grundgesamtheit | gemessen auf Coins mit Binance-Spot ≥ 90 T (32 Fälle); der Betrieb gilt für alle L-Bestände → für die Coins außerhalb in der Mail benannt (wie B1) |

### 47.4 Nachweis vorab

- **Teil 0 (R-R11):** `listing()` findet am Archiv `data/_c2` dieselben 137 Ereignisse (Kürzel und Zeit) wie `c2_messung.ereignisse`; sonst Abbruch.
- **Prüfstand** (Wegwerf-Ablage, Kopie der NB-Sicherung, Versand abgefangen, Upbit gestellt):
  - neue Meldung zu einem Kreis-Coin → **eine** Mail mit ganzer Menge;
  - Coin schon in KRW oder nicht im Bestand → nichts;
  - CANTON/CC über die Zuordnung;
  - Meldung 7 h alt → *verpasst*;
  - erster Lauf → nur Startmarke;
  - Schalter aus → Protokoll, keine Mail;
  - doppelte Meldung → einmal;
  - Upbit-Fehler → Lauf mit Fehler, kein Abbruch;
  - Produktion unverändert (Prüfsumme).
- **Gegenprobe:** eigene Regel-Umsetzung am Archiv, Kreis per eigenem SQL plus `/v1/ticker`.
- **Suite:** neues Paket *SpotUpbit*. Am NB **K-UB-1** (Schalter aus: Läufe stündlich fehlerfrei, Kreis 11–12, keine Mail), danach nach deinem Ja **K-UB-2** (eingeschaltet; erst beim echten Listing prüfbar).

### 47.5 Bündel P15 + P16 (E-97)

- **Ein Pull** für beide.
  - P15 ist reine GUI ohne Job und Mail.
  - P16 bringt einen neuen Job, aber die **Mail ist aus**, bis du einschaltest.
- Beides ist bündelbar: Keines schreibt in die Produktion oder ändert ein laufendes Signal.
- Kontrollen **K-GUI-3** und **K-UB-1** mit **einer** Diagnose.

### 47.6 P16 gebaut (12.10.2026)

**Gebaut:**
- `agent/spot_upbit.py`: `listing` (die Regel), `zuordnung`, `lauf`, `mail`, `stand`.
- Job `spot_upbit_job` stündlich :40 UTC.
- Schalter `spot_upbit_aktiv` (Vorgabe **aus**).
- Ablage `data/spot_betrieb.db` (Tabellen `upbit_meldung`, `upbit_fall`, `upbit_lauf`, Protokoll D7).
- Sichtbar: Teilexport *SPOT-UPBIT (B3)*, Statusseite (Karte Betrieb, Schalterkarte), GUI-3 Spalte *Upbit KRW*.

⚠️ **Fund der Gegenprobe G4 — betrifft auch B1:**
- Der Mail-Hinweis *„gemessen auf Coins mit Binance-Spot, dieser liegt außerhalb“* prüfte bisher `mit_regel0_daten`. Dort zählen auch reine **Futures**-Reihen (KAS, BRETT, HYPE, CC, MON); der Hinweis wäre bei diesen Coins **fälschlich weggefallen**.
- **Neu:** `betriebslage.mit_binance_spot`, also Binance-**Spot**-Tagesreihen aus `messdaten.db` (`quelle='binance_mess'`; am NB die Betriebskopie) und `stundenkurse_alle._quelle` mit `markt='spot'`.
- Gilt in **B1 und B3**. B1 ändert damit nur den Hinweistext, nicht die Auslösung.

**Nachweis:**
- **Teil 0 (R-R11)** `p16_teil0.py`: Die Betriebsregel findet am Archiv dieselben **137** Ereignisse (Kürzel und Zeit) wie `c2_messung.ereignisse`.
- `p16_pruefstand.py` **12/12** (Wegwerf-Kopie der NB-Sicherung, Upbit gestellt, Versand abgefangen):
  - Startmarke;
  - Kreis abgeleitet;
  - BEAMX-Listing → **eine** Mail mit der ganzen Menge, danach keine weitere;
  - Coin nicht im Bestand und Kern → nichts;
  - CANTON über CC;
  - 7 h alt → verpasst;
  - Schalter aus → Protokoll, eingeschaltet → Mail kommt nach;
  - Doppelmeldung einmal;
  - Upbit-Fehler → Lauf mit Fehler, kein Abbruch;
  - Stand für Statusseite/Teilexport;
  - Produktion unverändert.
- `p16_gegenprobe.py` **4/4**:
  - eigene Regel ohne regulären Ausdruck (137 gleich);
  - **echter** Upbit-Lauf auf der Kopie: Kreis ohne KRW gleich der eigenen Abfrage `/v1/ticker` (11);
  - echter Abruf mit Startmarke;
  - Binance-Spot-Hinweis gegen eigenes SQL (BEAMX, TURBO, CAT mit Spot; KAS, BRETT, SUPRA, HYPE, CANTON ohne).
- Suite-Paket **SpotUpbit** 8/8, SpotMitnahme 9/9.

**Am NB:** Pull + Neustart → **K-UB-1** (Schalter aus, ≥ 2 h). Danach dein Ja zum Einschalten → **K-UB-2** (beim ersten echten Listing).

### 47.7 B3 eingeschaltet, mit Begründung in der Mail (13.10.2026)

- Nutzer 13.10.: *„Ja, schreibe noch dazu, warum ein Upbit-Listing positiv oder negativ ist“*. Voraussetzung **K-UB-1** ist erfüllt: Läufe seit 12.10. 13:40 fehlerfrei, 12 Coins ohne KRW-Markt, keine Mail.
- **Schalter** `spot_upbit_aktiv: true`.
- **Neu in der Mail** (Abschnitt *2 Warum*), ausdrücklich als *fachliche Erklärung – gemessen ist nur der Kursverlauf* gekennzeichnet:

| | |
|---|---|
| positiv, erste Stunden | Upbit ist die größte Börse Südkoreas. Der Won-Markt öffnet den Coin für viele Privatanleger, die Nachfrage springt, oft mit Aufschlag gegenüber anderen Börsen |
| negativ, danach | Arbitrage (günstiger anderswo kaufen, in Korea verkaufen), frühe Halter nehmen den Sprung mit (*sell the news*), die Aufmerksamkeit lässt nach |
| für den Halter | Der Sprung ist die Verkaufsgelegenheit; Halten danach lag gemessen 10 Pp unter BTC |

- ⚠️ Die Gründe sind **nicht gemessen** (Regel *Erklärung ist kein Befund*). Gemessen sind nur +12 % bis +4 h und −10 Pp gegen BTC in 7 T.
- `p16_pruefstand` **12/12** (S2 prüft die Begründung und die Kennzeichnung).
- Am NB: **K-UB-2** (Ereignis).


## 48. Voranalyse P18 — Spot B4 Abbau-Reihenfolge (13.10.2026)

Nutzer 13.10.: *„Ja, Voranalyse P18 vorbereiten, prüfen und gegenprüfen“*. Grundlage sind §39.7 (Handlung), §42.1 (Grundgesamtheit am NB) und §43 (Vormessung trägt, E-101).

**Skripte** (Desktop, nur lesend; Prod-Sicherung 13.10. 15:34):
- `p18_voranalyse.py` → `.txt`: Die Betriebsrechnung ist **eigenständig nachgebaut** (Klasse `B4`, ohne `mk_messung`). Sie dient so zugleich als Gegenprobe der Messung.
- `p18_gegenprobe.py` → `.txt`: **5/5**.

### 48.1 Was B4 im Betrieb tut

| | |
|---|---|
| **Regel** | Am Monatsersten (Stichtag `t`, Tagesschluss) je Zelle *Stichtag × Marktwert-Klasse H/M/S* der Watchlist-Wert **ohne F9**: Mittel der Perzentile von F1 Tiefe unter dem Allzeithoch (unten), F2 Tage seit dem Hoch (oben), F8 Alter (oben). Ein Merkmal zählt nur in Zellen mit ≥ 10 Coins, die es haben; F1/F2 ab 180 Kerzen. **Unteres Fünftel** = Perzentil ≤ 0,2 |
| **Handlung** (§39.7) | *„Wenn du abbaust: zuerst X“*. Eine **Ereignis-Mail**, wenn ein gehaltener L-Coin am Stichtag **neu** ins untere Fünftel fällt, und einmalig eine **Erstliste** bei Inbetriebnahme |
| **Belegstufe** (§43, E-101) | Coins im unteren Fünftel lagen 12 Monate später **im Mittel 12,5 Prozentpunkte (Dollar) unter einem zufälligen Coin derselben Klasse** (ab 2024, 20 Stichtage, Rang 0,000). Je Klasse: H −33,9, M −16,8, S −9,4 Pp. *Vorläufig ohne TVL-Merkmal* |
| **nicht gemessen** | die Reihenfolge **innerhalb** des unteren Fünftels. Die Mail ordnet deshalb nicht, sondern nennt alle als gleich belegt, mit Wert in EUR und Kosten je Klasse (D6) als Fakt |
| **Kreis** | L-Bestände (frei + gestakt) wie B1/B3; Zuordnung zur Binance-Reihe über `symbol_zuordnung.csv` (CAT → 1000CAT) |
| **nicht eingeordnet** | Coins ohne Reihe ≥ 400 Kerzen (heute ASTER, CANTON, MON, VSN): Zeile in der App *„nicht eingeordnet – zu jung (n T)“*, keine Mail |

### 48.2 Gemessen und gegengeprüft

| Teil | Frage | Ergebnis |
|---|---|---|
| **0 (R-R11)** | Gibt der Nachbau dieselben Fünftel wie die Vormessung? | **(a) bitgleich: 7.471 von 7.471** Ankern (E3, 20 Stichtage). (b) Mit allen Coins, die am Stichtag einen Kurs haben, wie der Betrieb sie kennt: 99,91 %. Die Messung brauchte zusätzlich den Kurs am Folgetag (2 Anker nur im Betrieb) |
| **G1** | Gilt das auch außerhalb der Vormessung? Die **Funktionen der Messung** gegen den Nachbau | 01.08.2026: **349/349**, 01.09.2026: **332/332** Coins mit gleichem Fünftel |
| **1 (D3)** | Reicht am NB ein **Stammsatz** (Hoch, Datum des Hochs, erster Kurs, Kerzenzahl bis zum Schnitt) plus das **500-T-Fenster** der Betriebskopie? | **2.216 von 2.216** Coin-Stichtage mit gleichen F1/F2/F8. G3 mit Schnitt 300 und 700 T: ebenfalls 0 Abweichungen |
| **2 (Grundgesamtheit, §42.1)** | Betrieb = Binance-Spot + **Produktionsreihen der gehaltenen** Coins außerhalb (≥ 400 Kerzen: BRETT, HYPE, KAS, MORPHO, PLUME, SUPRA, **XDC**) statt der 10 festen Übernahmen (AIOZ, AKT, GRIFFAIN fallen weg; CAT nicht doppelt neben 1000CAT) | **01.08.** (alle Reihen da): **1 von 347** Coins mit anderem Fünftel (0,3 %), unteres Fünftel unverändert. 01.09.: 11 von 332 (3,3 %), weil die Übernahmen der Messbasis am 19.08. **eingefroren** sind. Dort ist der NB die richtigere Menge: KAIA 1 → 2, SEI 2 → 3 |
| **2b (Umlauf)** | Am NB gibt es den Umlauf nur von CoinGecko (`umlaufmenge_cg.db`); CoinMetrics und das Strukturprofil liegen nur am Desktop | 14 von 348 Coins (01.08.) ohne CoinGecko-Umlauf bekommen die Ersatzklasse wie in der Messung. Wirkung: 7 von 347 mit anderem Fünftel (2,0 %), 3 mit anderer Klasse, **unteres Fünftel unverändert** |
| **G2 (D5-Zuordnung)** | Ist der gehaltene Coin auch der Coin der Binance-Reihe? Tagesschluss der Produktion gegen die Messbasis, gleicher Tag, Median über 60 Tage | **17/17 zwischen 0,998 und 1,000** (CAT über Faktor 1.000). ⚠️ Der erste Lauf verglich den Preis-Cache vom 13.10. mit dem Schluss vom 20.09.; das meldete AVAX und NEAR fälschlich. Mein Testfehler, korrigiert |
| Übernahmen gegen Produktion | Sind die Produktionsreihen dieselben wie die Übernahmen? | Kurs bis 3,5 % (HYPE) verschieden, **Umsatz bis Faktor 4,7** (HYPE, KAS: Bybit-Zeilen in der Produktion). Auf die Fünftel wirkt das kaum (Teil 2: 0,3 %), weil die Klasse am Marktwert hängt |

**Erstliste**, Stand 01.09.2026 nach NB-Regel (Universum NB, Umlauf nur CoinGecko). Das ist der letzte Stichtag der Messbasis; der Betrieb rechnet den 01.10. selbst:
- **unteres Fünftel: HYPE, MORPHO, PLUME, SUI, TAO, TURBO, XDC** (7 von 25 eingeordneten L-Coins).
- KAIA steht knapp darüber (Perzentil 0,23), CAT 0,21, KAS 0,22.
- Nicht eingeordnet: ASTER, CANTON, MON, VSN.

⚠️ **Vorbehalt zu F8 Alter:** Es ist das Alter der **Reihe**, nicht das des Coins. Bei Coins außerhalb Binance beginnt die Reihe mit den Daten der Produktion: HYPE ab 11.07.2025, obwohl der Coin seit 11/2024 handelt. In der Messung galt dasselbe (die Übernahmen stammen aus derselben Quelle), die Regel ist also gleich. Fachlich liegt HYPE dadurch jünger, als es ist. Die Mail nennt F8 deshalb als *„Daten seit …“*.

### 48.3 Wie der NB die Daten bekommt (ohne Handgriff am Desktop, Regel *Labor-only ist FAIL*)

| Baustein | Quelle am NB | Neu |
|---|---|---|
| Kurse und Umsatz Binance-Spot | Betriebskopie `messdaten.db` (500 T, TRADING + BREAK, täglich 03:30) | – |
| **D3 Stammsatz** | **einmal** am NB die ganze Kerzenreihe je Paar bei Binance (`lade_messreihen.hole_alles`, frei, etwa 534 × 3 Abrufe); danach bei jedem Lauf mit dem 500-T-Fenster fortgeschrieben (Teil 1/G3: gleich) | Tabelle `abbau_stamm` in `spot_betrieb.db`; ein neues Paar ohne Stammsatz wird beim Lauf nachgeholt |
| gehaltene Coins außerhalb Binance | `price_history_ohlc` der Produktion, nur lesend, ≥ 400 Kerzen | – |
| Umlauf | `umlaufmenge_cg.db` (täglich 06:35) | – |
| Bestand | `holdings` frei + gestakt, Watchlist | – |

⚠️ **Gesehen am 13.10.:** Die Tageskerzen der Produktion hängen am Kraken-OHLC-Job, dessen 24-h-Takt bei jedem Neustart neu beginnt. Fehlt einem Coin außerhalb Binance der Schluss des Stichtags, kommt er in **diesem** Lauf nicht ins Universum. **Festlegung:** Der Job rechnet ab dem 2. des Monats täglich nach dem Morgenlauf, bis alle Eingänge den Schluss des Stichtags haben, höchstens bis zum 5. Danach rechnet er mit dem, was da ist, und protokolliert die Fehlenden.

### 48.4 Bauumfang (Vorschlag)

| # | Inhalt |
|---|---|
| B4-1 | `agent/spot_abbau.py`: Regel = Klasse `B4` aus `p18_voranalyse.py` (Teil 0 bitgleich), Stammsatz, Lauf, Ablage in `spot_betrieb.db` (`abbau_stamm`, `abbau_lauf`, `abbau_fuenftel`) |
| B4-2 | Job täglich 07:20 vom 2. bis 5. des Monats (siehe 48.3); Schalter `spot_abbau_aktiv` **aus** zuerst |
| B4-3 | Mail: Erstliste einmal, danach nur **neu** im unteren Fünftel. Je Coin: Handlung, Belegstufe, Fakten (Tiefe vom Hoch, Tage seit Hoch, Daten seit, Klasse, Wert in EUR, Kosten je Seite), Kontext B1/B3 |
| B4-4 | Bestand-Tab: Spalte **B4** (Fünftel 1–5 oder *nicht eingeordnet – Grund*) mit Mouseover |
| B4-5 | Statusseite, Teilexport, Kontrollen **K-SP-3** (erster Lauf, Schalter aus), **K-SP-3b** (Erstliste nach dem Einschalten) |
| B4-6 | Prüfstand am Seiteneffekt (Wegwerf-Produktion, Wegwerf-Ablage, Binance gestellt), Teil 0 im Suite-Paket |

**Nicht in P18 (fachlich entschieden):**
- **Futures-Start (Katalog 48):** trägt nicht (§39.5, Bootstrap 0,26). Er kommt als Auskunft in den Spot-Tab (P19), nicht in die Mail (E-91).
- **D4 TVL:** bleibt hinter B4 (§39.9: das untere Fünftel bleibt auch ohne F9 das schlechteste).

**Zur Entscheidung:**
- **GUI-4 *Meine Assets* (O40, Stammdaten in die DB statt `config.yaml`).** Im Plan steht O40 bei P18. B4 braucht aber den **Kurs-Stammsatz D3**, nicht O40. O40 ist ein eigener Umbau mit vielen Lesern der Watchlist, und er würde die Pull-Kollision vom 13.10. (K-WL-1) an der Wurzel lösen.
- Vorschlag: **O40 als eigenes Paket P18b** mit eigener Voranalyse, nach B4.

### 48.5 O40 geprüft: Ist die Watchlist in der Datenbank wirklich besser? (13.10.2026)

Nutzer 13.10.: *„ja – prüfe aber vorher, ob die Watchlist auch wirklich besser in der Datenbank ist oder ob wir Nachteile haben“*.

**Ist-Stand (gezählt):**
- Die Watchlist ist ein Block von 62 Einträgen in `Basisinfos/config.yaml`. Die Datei hat 1.900 Zeilen mit 30 weiteren Abschnitten (Risiko, Strategien, Marktscan, Regime …), die versioniert bleiben müssen.
- 63 Python-Dateien lesen `get_watchlist()`, davon 19 im Betrieb und 15 Mess- und Prüfskripte.
- Es gibt **fünf Schreibwege**, alle in die versionierte Datei am NB:
  - die GUI (*Asset hinzufügen*, *Bearbeiten*);
  - Marktscan;
  - Screener;
  - ⚠️ **automatisch** der Importer der Hebelpositionen (`importer/bitpanda_margin_positions.py:413`, neue Hebel-Coins).
- `config.yaml` hat 132 Commits, 9 seit dem 01.09.
- Abweichung am NB bisher: XDC (28.09.) und CT (08.10.), nachgewiesen und behoben (K-WL-1). P21 meldet jede weitere.

| | **A: ganz in die Datenbank** (O40 wie geplant) | **B: Repo-Grundliste + NB-Ergänzung** | C: wie heute + Regel |
|---|---|---|---|
| Pull-Kollision | gelöst | **gelöst**: Die Schreibwege am NB schreiben in eine **nicht versionierte** Ergänzung | bleibt (der Importer schreibt automatisch) |
| Desktop: Tests, Prüfstände, 15 Messskripte | ⚠️ verlieren ihre Quelle; sie bräuchten die Prod-Sicherung oder einen Abgleich → **Abweichung in der Gegenrichtung** | Grundliste im Repo wie heute; die Ergänzung kommt über die Diagnose (`watchlist_stammdaten`, P21) | wie heute |
| Verlauf, Prüfung, Rückweg | ⚠️ kein Git-Verlauf, kein Diff, kein Rückweg per Commit | Grundliste mit Git-Verlauf; Ergänzung mit Datum je Eintrag | Git |
| Hand-Bearbeitung (*„BEARBEITEN IN NOTEPAD++“*) | ⚠️ entfällt (nur noch über die GUI) | bleibt für die Grundliste | bleibt |
| Umbau | ⚠️ groß: 63 Leser, Migration, eine Zeit lang zwei Quellen | **klein**: eine Stelle (`get_watchlist` führt beide zusammen), fünf Schreiber umleiten | keiner |
| Automatische Aufnahme (O26), Kennzeichen *Bestand / Hebel / beobachtet* | natürlich | Ergänzung = O26-Bauvorgabe (*nie in die versionierte Datei*); *Bestand* wird zur Laufzeit aus `holdings` abgeleitet und nicht gespeichert | nein |
| Ausfall | Prod-DB = einzige Quelle (Sicherungen mehrmals täglich) | Grundliste immer da; die Ergänzung liegt in der Prod-DB | – |

⇒ **Fachliches Ergebnis:**
- A löst die Kollision, bringt aber drei echte Nachteile:
  - Der Desktop verliert seine Quelle für Tests und Messungen; das wäre dieselbe Art Abweichung, nur umgekehrt.
  - Der Git-Verlauf geht verloren.
  - Der Umbau ist groß.
- **B löst dasselbe mit einem kleinen Umbau und ohne diese Nachteile.**
- **Vorschlag P18b = Variante B:**
  - Tabelle `watchlist_ergaenzung` in der Produktion, mit Datum, Herkunft (GUI, Importer, Marktscan, O26) und dem Kennzeichen *entfernt*.
  - `get_watchlist()` liest Grundliste plus Ergänzung. Die Ergänzung ergänzt oder überschreibt; ein Eintrag mit *entfernt* blendet einen Eintrag der Grundliste aus.
  - Die fünf Schreiber schreiben nur noch dorthin.
  - Punkt 17 der Exportprüfung zeigt die Ergänzung als *„nur am NB – ins Repo übernehmen?“*. Ich übernehme sie bei Bedarf per Commit.
- O40 *Meine Assets* (Ansicht, Kennzeichen) baut darauf auf; der Bestand wird aus `holdings` abgeleitet.

### 48.6 Nachtrag beim Bau: Umlauf der Vormonate am NB (13.10.2026, `p18_teil2c.py` → `.txt`)

**Gefunden beim Bau, nicht in 48.2:**
- Die Klasse H verlangt den Marktwert-Rang an t, t−1 M und t−2 M.
- Am NB reicht die CoinGecko-Umlaufreihe nur bis etwa 08.09.2026 zurück (Betriebskopie). Für den Stichtag 01.10. fehlen dort **beide** Vormonate, für 01.11. einer.
- Teil 2b hatte am Desktop mit voller Umlauf-Historie gerechnet und das nicht gesehen.

| NB-Lage nachgestellt (CoinGecko-Umlauf nur ab t−7 T) | 01.08.2026 | 01.09.2026 |
|---|---|---|
| **ohne Ersatz** | H 24 → **0**, 16 Coins mit anderem Fünftel (4,6 %) | H 24 → **0**, 17 (5,1 %) |
| **Ersatz: Umlauf am Stichtag auch für die Vormonate** | **0 Abweichungen** | **0 Abweichungen** |

⇒ Die Ersatzregel ist **dieselbe wie in der Messung**: vor dem 21.09.2025 galt dort der Umlauf von *heute* mal der Kurs des Tages (`mk_messung.umlauf_stufe`). Gebaut wird sie so. Ab dem 01.12.2026 hat der NB die Vormonate selbst, und die Ersatzregel greift dann nicht mehr.

### 48.7 Gebaut (13.10.2026, Nutzer: *„ja“*)

| Teil | Stand |
|---|---|
| `agent/spot_abbau.py` | Regel = Klasse `Wert` (derselbe Code wie der Nachbau `p18_voranalyse.B4`); Stammsatz D3 (`abbau_stamm`: von Binance geholt, aus der Kopie oder fortgeschrieben); Lauf einmal je Stichtag, Wartezeit bis zum 5.; Ablage `abbau_lauf`, `abbau_fuenftel` in `spot_betrieb.db`; Mail; `stand`, `letzte_fuenftel` |
| Betrieb | Job `spot_abbau` täglich 07:25 und beim Start; Schalter `spot_abbau_aktiv` **aus**; Statusseite (Karte Betrieb, Schalter), Teilexport *SPOT-ABBAU (B4)*; Bestand-Tab Spalte *Abbau (B4)* mit Mouseover |
| **Prüfstand** `p18_pruefstand.py` | **12/12**, NB-Lage nachgestellt (Betriebskopie 500 T je Reihe ohne Übernahmen, Umlauf erst ab 25.07., Binance gestellt, Wegwerf-Produktion) gegen den Nachbau auf der **vollen** Messbasis: **01.08. 347/347, 01.09. 339/339** Coins mit gleichem Fünftel; Stammsatz am 01.09. **fortgeschrieben** (343, 0 neue Abrufe); Erstliste 01.08. und *neu* 01.09. (HYPE); wartet bei fehlendem Kurs und bei gescheitertem Binance-Abruf bis zum 5.; Zuordnung D5 (KAIA ×1,5 → *unsicher*); Wegwerf-Produktion und Kopie unverändert |
| ⚠️ Fehler im Bau gefunden und behoben | (1) Für ungekürzte, aber fensterlange Reihen wurde der Stammsatz nur aus dem Fenster gebildet. (2) „Gekürzt“ ist jetzt an der **Spanne** der Reihe erkannt, nicht am Datum. (3) Doppelte Tage werden verworfen, Kopie-Abfragen nur Krypto. (4) Scheitert ein Binance-Abruf, wartet der Lauf bis zum 5., statt den Coin still wegzulassen |
| ⚠️ Fehler im **Prüfstand** (nicht im Modul) | Der Bezug zählte die Übernahmen als Binance-Reihen und legte die 400-Kerzen-Grenze einmal statt je Stichtag fest (HYPE: 386 T am 01.08., 417 T am 01.09.). Korrigiert, im Code vermerkt |
| Suite-Paket **SpotAbbau** | 11/11, synthetisch: D3 (Merkmale **und** Fünftel; die Mutation *Hoch-Datum −1 T* wird gefunden), ein Lauf in einer Wegwerf-Ablage, einmal je Stichtag, nicht vor dem 2., Mail, Schalter aus, Job, Ersatzregel, Produktion nur gelesen |

**Am NB:** Pull und Neustart. Der erste Lauf rechnet sofort den Stichtag **01.10.2026** (Inbetriebnahme mitten im Monat) und holt dafür einmal etwa 340 Reihen bei Binance (frei, wenige Minuten). Kontrolle **K-SP-3**; nach deinem Ja zum Schalter **K-SP-3b** (Erstliste per Mail).

**Erster NB-Lauf und Einschalten (14.10.2026):**
- Diagnose und Teilexport: Stichtag 01.10. *fertig*, Universum 344 (H 26, M 78, S 240), 364 Stammsätze (345 von Binance), kein Fehler, keine Mail (K-SP-3 erfüllt).
- Erstliste: **HYPE, KAIA, MORPHO, PLUME, QNT, SUI, TAO, XDC**. Gegen die Desktop-Rechnung vom 01.09. fällt TURBO heraus (dort 0,18), KAIA (0,23) und QNT (0,25) kommen hinzu, alles Grenzfälle.
- Nutzer 14.10.: *„Ja B4 einschalten und pushen“* → `spot_abbau_aktiv: true`, Kontrolle **K-SP-3b**.


## 49. Voranalyse P19 — Spot C1 Season-Ampel (+ D1 Nachlader, A3 Kandidatenliste, Spot-Tab, O43) (14.10.2026)

Nutzer 14.10.: *„Ja, Voranalyse P19 vorbereiten, prüfen und gegenprüfen – zur Reihenfolge: was ist dein Vorschlag, habe keine Präferenz“*.

**Reihenfolge (Vorschlag):**
- heute die Voranalyse P19 (nur Desktop);
- mit dem N5-Ergebnis (~15.10.) **H14 zuerst**, weil der Hebel Vorrang hat (T-1 bis T-6);
- danach der Bau P19;
- wenn es zeitlich passt, H14 und P19 in einem Pull.

**Skripte** (Desktop, nur lesend; Abrufe FRED fredgraph.csv und DefiLlama frei; Prod-Sicherung 14.10. 03:29):
- `p19_voranalyse.py` → `.txt`;
- `p19_haltezeit.txt`;
- Gegenprobe `p19_gegenprobe.py` **4/4**.

### 49.1 Gemessen und gegengeprüft

| Teil | Frage | Ergebnis |
|---|---|---|
| **0 (R-R11)** | Gibt der Nachbau (Klasse `Ampel`) aus B1/B2/B3 denselben Stand wie die Kalibrierung §36.4? | **2.639 von 2.639 Tagen bitgleich** |
| Stufen §36.5 | Wie verteilen sich die Stufen? (Beschreibung, ein Zyklus) | kalt 62,6 % der Tage (Season-Anteil 2,0 %) · Vorlauf 3,6 % (2,1 %) · **Season-Klima 9,5 % (34,4 %)** · Überhitzung 6,8 % (14,4 %) · Ende 17,5 % (11,3 %); Basis 7,5 %. **Seit 2023 durchgehend *kalt*** |
| **Haltezeit** (neu) | Wie oft wechselt die Stufe? | **86 Wechsel** 2019–2022, vor allem zwischen Season-Klima, Überhitzung und Ende: ~12 Mails im Jahr. Mit Mindestdauer: 3 T → 4,2 · **7 T → 2,4** · 14 T → 1,7 Mails/Jahr, die Stufe *Vorlauf / Season-Klima* kommt weiter 27–120 T **vor** dem Season-Start. Mit 21 T bricht das: teils zu spät oder gar nicht. ⇒ **7 T** (Mitte des Plateaus 3–14 T, nicht die Grenze, Regel K3) |
| **1 Breite** | Eigener Rechenweg gegen `s1_messung`? | **bitgleich** (628 Tage ab 2025). Am NB-Universum (Kopie, ohne die 10 Übernahmen): mittlere Abweichung −0,004, größte 0,025, **1 von 628 Tagen** auf der anderen Seite von 0,6 |
| **2 Daten** | Geben frisch abgerufene Reihen (wie die Messung: M2SL +35 T, DefiLlama `stablecoincharts/all` peggedUSD +1 T, Netto-Liquidität) dieselben Werte? | **identisch** an 2.639 Tagen (keine Revision), Stand nirgends anders |
| G3 Quelle B1 | BTC aus der Produktion (Kraken USD) gegen die Messbasis (Binance USDT) | bis 1,2 Pp Abweichung der 91-T-Rendite, **an keinem Tag** eine andere Seite der Schwelle 20 %. ⇒ Der Bau rechnet B1 aus der **Betriebskopie** (Binance, dieselbe Quelle wie die Messung). Erster Gegenprobenlauf rot an **meiner** Toleranz 0,01, korrigiert |

**Ampel heute (14.10.2026):**

| | Wert | Schwelle | vor 30 T | vor 90 T |
|---|---|---|---|---|
| B1 BTC 91 T | **+28,5 %** ✔ | 20 % | +18,0 % | −15,1 % |
| B2 M2 J/J | **+5,7 %** ✔ (knapp) | 5 % | +5,7 % | +5,3 % |
| B3 Stablecoins 91 T | **+1,5 %** ✗ | 10 % | −1,3 % | −3,4 % |
| Kontext | Breite 0,53 (Messbasis bis 20.09.) · Netto-Liquidität 13 W −1,6 % · Fear & Greed 62 | | | |

⇒ **Stand 2 von 3, Stufe *ungewohnt*:**
- BTC läuft, das Geld fehlt: keine Stablecoin-Zuflüsse, M2 nur knapp über der Schwelle.
- Wie am 08.10.: Die Lage gab es seit 2019 nie, und **fachlich ist sie kein Season-Vorlauf**.
- B3 steigt (von −3,4 auf +1,5 %), ist aber weit von +10 % entfernt.

**Kandidatenliste A3** (oberes Fünftel des Watchlist-Werts ohne F9, wie B4, am 01.09.):
- 69 Coins (H 6 · M 17 · S 46), davon 67 bei Bitpanda handelbar.
- Beispiele H: ETC, LTC, ADA, DOGE, ICP, UNI · M: NEO, SNX, IOTA, THETA … · S: ONT, AUDIO, OGN …
- Belegstufe: *ordnet den Fortbestand* (§25.6/§39.9: E3 +12,1 Pp Saldo gegen die Klasse).
- ⚠️ *Tote* Projekte sind damit nicht zu erkennen (§21: FTT steht drin). Ein Einstieg je Asset ist **nicht** belegt (E-102).
- Die kurze Liste *beste 10 je Klasse* deutet in die gute Richtung (§21.6: E3 +4,2 Pp, Rang 0,90), trägt aber nicht.

### 49.2 Daten am NB (ohne Handgriff am Desktop)

| Bedingung | heute am NB | Bau |
|---|---|---|
| B1 BTC 91 T | Betriebskopie (Binance, 500 T) ✔ | aus der Kopie |
| B2 M2 J/J | nur der letzte Wert (`macro_snapshot`, FRED mit Schlüssel) ✗ | **D1:** `fredgraph.csv?id=M2SL` (frei, ohne Schlüssel, die ganze Reihe), +35 T wie gemessen |
| B3 Stablecoins 91 T | `externe_reihe` erst seit 17.08. (59 Punkte, Tageswert) ✗ | **D1:** DefiLlama `stablecoincharts/all` (ein Abruf, die ganze Reihe, peggedUSD, +1 T) wie gemessen |
| Breite | Kopie ✔; Stablecoins aus dem B4-Stammsatz (`median_absret`) | aus der Kopie (Top 50 nach Umsatz 30 T, ohne BTC und Stablecoins) |
| Kontext Netto-Liquidität | ✗ | D1: WALCL, WTREGEN, RRPONTSYD (fredgraph.csv) |
| Kontext Fear & Greed | `macro_snapshot` ✔ | – |

### 49.3 Bauumfang (Vorschlag)

| # | Inhalt |
|---|---|
| C1-1 | `agent/season_ampel.py`: Regel = Nachbau (Teil 0 bitgleich); Stufe aus dem Muster (§36.5), *Ende* = 3/3 in den letzten 90 T an und jetzt nicht; **Haltezeit 7 T**: eine neue Stufe gilt erst nach 7 Tagen in Folge |
| C1-2 | D1-Nachlader im selben Job (täglich 07:30): fünf Reihen in `spot_betrieb.db` (`ampel_reihe`); Tageswerte und Stufe in `ampel_tag`; beim ersten Lauf **rückwärts** aus Kopie und Reihen gerechnet (Verlauf, Ende-Regel, Haltezeit) |
| C1-3 | **Mail** (E-91) nur beim Wechsel der **geltenden** Stufe in eine Stufe mit Handlung: *Vorlauf* → „L-Kandidaten bereit, erste kleine Tranche möglich“; *Season-Klima* → „L aufbauen in Tranchen“; *Überhitzung/Ende* → „kein Neuaufbau“. Kandidaten **beste 10 je Klasse** (H alle), *ordnet, nicht belegt*; Schalter `season_ampel_aktiv` **aus** zuerst |
| C1-4 | Eine Zeile **Ampel** als Kontext oben in den Mails B1/B3/B4 (§34: *„oben in jeder Spot-Mail“*) |
| A3 | B4 legt am Monatsersten das **ganze** Universum ab (`abbau_universum`), nicht nur den Bestand; daraus kommt die Kandidatenliste: oberes Fünftel, bei Bitpanda handelbar, gehaltene markiert (O41: *keine Bevorzugung des Bestands*) |
| GUI | Tab **Spot-Markt**: oben die Ampel (je Bedingung Wert, Schwelle, an/aus, vor 30/90 T; Stufe seit; Kontext), Verlauf 12 Monate als kleine Grafik; unten die Kandidatenliste je Klasse; Mouseover je Spalte |
| O43 | Marktscan-Job (04/16 Uhr, CoinGecko) **ruht** per Schalter, sobald der Tab da ist (Nutzer 10.10.: *„JA“*). Der Tab *Marktscan* bleibt bis GUI-5 |
| Betrieb | Statusseite (Karte, Schalter), Teilexport *SEASON-AMPEL*, Kontrollen **K-SP-4** (Lauf, Stufe *ungewohnt*, keine Mail), **K-GUI-7** (Tab), **K-MS-1** (Marktscan ruht) |
| Prüfung | Prüfstand am Seiteneffekt (Kopie nachgestellt, Reihen gestellt): Teil 0 gegen die Kalibrierung, Haltezeit, Mail nur bei Wechsel; Suite-Paket |

**Fachlich festgelegt (nicht zur Wahl):**
- Haltezeit 7 T (Plateau).
- Ende-Regel 90 T: so lang wie die Zielgröße der Wahrheit.
- *„Mitnahme straffen“* (§34) wird **nicht** gesagt, weil es nicht gemessen ist (B1 bleibt ×3).
- Netto-Liquidität bleibt **Kontext**; als vierte Bedingung erst in Fassung n+1, vorwärts geprüft (§36.5).
- B1 aus der Kopie (G3); Breite am NB-Universum (Teil 1).

**Aufwand:** etwa ein Tag. Am NB: Pull und Neustart (Dienst und GUI).

**Abgestimmt** (Nutzer 14.10.: *„Ja passt vorerst“*): Bauumfang wie 49.3, gebaut nach H14.

**Einordnung „Seasons“** (Kalibrierung §36.4, Wahrheit = Korb Top 50 schlägt BTC in den folgenden 90 T um ≥ 25 Pp):

| Zeitraum | Länge | Einordnung |
|---|---|---|
| 04/2020 | 17 + 34 T | Season (nach dem Corona-Crash) |
| 12/2020 – 03/2021 | 95 T | **die große Season** |
| 06/2022 | 11 T | kurze Gegenbewegung im Bärenmarkt |
| 10/2023 | 8 T | kurze Gegenbewegung |

- Season-Tage je Jahr: 2019 0 % · 2020 23 % · 2021 22 % · 2022 7 % · 2023 2,5 % · **2024, 2025, 2026: 0 %**.
- Seit **März 2021** gab es keine echte Season mehr, seit **2024** nicht einmal eine kurze Gegenbewegung.
- Die Ampel steht seit 2023 durchgehend auf *kalt* bzw. heute auf *ungewohnt*.
- Das passt zum Altindex ab 2024 (−87 % gegen BTC, §30.2).

### 49.4 Die Kalibrierung auf einem Zyklus — Weg zu einer besseren Methode (14.10.2026, O47)

Nutzer 14.10.: *„die Kalibrierung auf 2020 und 2021 ist ein Problem – wenn wir eine genauere oder bessere Methode finden würden, wäre es hilfreich“*.

**Das Problem genau:**
- Die Schwellen (§36.3, K3) stammen aus der Erzählung und liegen auf einem Plateau.
- Belegt ist aber nur **ein** Zyklus: Leave-one-out bricht, ohne 2020/21 fällt 3 von 3 auf 2,7 % Season-Tage.
- Seit 2024 gibt es **keine** Season, der Messfokus ab 2024 kann die Ampel also grundsätzlich nicht prüfen (§42.5).
- Mehr Daten aus derselben Zeit helfen nicht. Die Grenze ist die **Zahl der Zyklen**, nicht die Rechenmenge (wie beim Marktzustand, Befund 2.599).

**Machbarkeit eines zweiten, unabhängigen Zyklus (geprüft 14.10., freie Quellen):**

| Bedarf | Quelle | Abdeckung |
|---|---|---|
| Altcoin-Korb 2017/18 | CoinMetrics **Community** (frei, ohne Schlüssel): PriceUSD und CapMrktCurUSD | **59 Coins** mit Tagespreis vor 10/2017 (XRP, LTC, NEO, XLM, EOS, DASH, XMR, ETC, OMG, ZEC …), 123 vor 2019. Binance-Messbasis erst ab 08/2017 mit 12 Coins |
| B3 Stablecoins | CoinMetrics USDT SplyCur | ab **2015** (DefiLlama erst ab 11/2017 und dort unvollständig) |
| B2 M2, Netto-Liquidität | FRED | Jahrzehnte |
| 2013/14 | – | nur 2–16 Coins, zu wenig |

**Vorschlag: Fassung 2 = echter Holdout auf 2017/18 (O47):**
1. **Brücke zuerst (R-R11):** Der Korb muss aus CoinMetrics kommen. Er wird nach **Marktwert** statt nach Umsatz gebildet, weil es in der Community-Schnittstelle keinen Börsenumsatz gibt. Auf 2019–2026 wird gemessen, ob dieser Korb dieselben Season-Episoden findet wie S1. Nur wenn ja, ist der Vergleich zulässig.
2. **Messplan vorab:** Wahrheit 2017/18 wie §36.3. Die Ampel wird mit den **eingefrorenen** Schwellen und Stufen aus 2020/21 gerechnet, **ohne** Neukalibrierung. Gefragt ist: Erschien *Vorlauf / Season-Klima* vor oder in der Season 12/2017–01/2018, und blieb sie im Absturz 2018 und in 2019 *kalt*?
3. **Erst danach:** mit zwei Zyklen ein Leave-one-cycle-out (jeweils auf einem kalibriert, auf dem anderen geprüft).

**Was das leisten kann:**
- eine echte Prüfung außerhalb der Stichprobe;
- danach zwei statt einem Zyklus.

**Was nicht:**
- statistische Sicherheit, denn zwei Zyklen bleiben wenig;
- 2017 war ein anderer Markt (ICO-Welle). Ein Fehlschlag kann auch daran liegen, und das gehört dann so benannt.

**Ergänzend, wenn gewünscht:** den **Mechanismus** an einem Markt mit vielen Zyklen prüfen.
- *„Erst das Geld, dann die Stärke“* lässt sich an Nebenwerten gegen Standardwerte prüfen, etwa Russell 2000 gegen S&P 500, frei über FRED und yfinance, ab 1987.
- Das stützt den Mechanismus, nicht die Krypto-Schwellen.

**Folge für P19:**
- Die Ampel wird wie §49.3 gebaut, als **Fakt-Anzeige**.
- Die Mail-Schalter bleiben **aus**, bis O47 Schritt 2 vorliegt.
- Fällt der Holdout durch, wird Fassung n+1 mit Ursachenbegründung abgestimmt (Regel *Hypothesen nicht starr*).


### 49.5 Stand-Prüfung vor dem Bau (17.10.2026)

Nutzer 16.10.: *„ok weiter mit P19 – hast du alles geprüft und gegengeprüft?“* Die Voranalyse ist vom 14.10. Vor dem Bau habe ich geprüft, was sich seitdem geändert hat (Regel *Stand prüfen vor der Umsetzung*). Grundlage: dieselben Skripte, neu gelaufen gegen die NB-Sicherung vom 16.10. 17:34 (Wegwerf-Kopie auf D:, unverändert laut SHA-256).

| Prüfung | 14.10. | 17.10. |
|---|---|---|
| Teil 0 Nachbau gegen die Kalibrierung | 2.639 / 2.639 | **2.639 / 2.639**, bitgleich |
| Teil 1 Breite eigener Weg / NB-Universum | bitgleich / 1 von 628 | **unverändert** |
| Gegenprobe G1–G4 | 4 / 4 | **4 / 4** |
| Teil 2 M2 (FRED) frisch gegen Kalibrierung | 0 Abweichungen | **0** |
| Teil 2 **Stablecoins (DefiLlama)** frisch gegen Kalibrierung | 0 Abweichungen | ⚠️ **654 Tage über 0,001, höchstens 0,0091**; Stand an **8 Tagen** anders |
| Ampel heute | 14.10.: 2 von 3, *ungewohnt* | 16.10.: B1 +28,7 % an · B2 +5,7 % an · B3 +1,6 % aus · **2 von 3, *ungewohnt*** |

**⚠️ Neu: DefiLlama hat die Stablecoin-Reihe rückwirkend geändert** (zwischen 14. und 17.10.):
- betroffen ab 05/2024; die 91-T-Rate weicht 2024 um höchstens 0,5, 2025 um 0,7 und 2026 um 0,9 Pp ab;
- der Stand wechselt an 8 Tagen, alle an der Kante 10 % (zum Beispiel 2024-06-14: 10,10 → 9,89 %);
- **die Stufe ändert sich an keinem der 2.639 Tage**, und die Season-Anteile je Stufe bleiben gleich;
- die Summe heute: 305,2 Mrd USD (am 15.10. noch 311,2 Mrd), also eine Änderung der Höhe, nicht nur des letzten Tages.

➤ **Folge für den Bau** (technisch, meine Festlegung):
1. Die Reihe wird bei jedem Lauf **ganz** geholt, nicht fortgeschrieben.
2. Die Mail löst nur aus, wenn die **geltende Stufe heute** von der **zuletzt gemeldeten** abweicht (gespeichert), nicht aus einer neu gerechneten Vergangenheit. So erzeugt eine Revision keinen Scheinwechsel.
3. Jeder Lauf hält die größte Revision gegen den Vortag fest (Statusseite, Teilexport).
4. Die Kalibrierung bleibt gültig, denn der Prüfstand rechnet Teil 0 auf ihren **eingefrorenen** Spalten.

**Neu seit 14.10.: Die Makro-Lage (O54) holt M2SL, WALCL, WTREGEN und RRPONTSYD schon am NB** (FRED-API mit Schlüssel, derselbe Verzug wie hier, bitgleich zur Messung laut `o54_pruefstand`).
➤ D1 braucht dafür **keinen eigenen** fredgraph-Nachlader. Die Ampel holt die vier Reihen über `makro_lage.hole_reihe` (derselbe Code), DefiLlama bleibt der einzige neue Abruf.
- Nachweis am NB: `api_health.defillama` ok (letzter Erfolg 16.10. 16:25, Host `stablecoins.llama.fi`, derselbe wie `stablecoincharts/all`). FRED-API: Diagnose 15.10. 11:40 (O54).

**Angeglichen an die abgestimmte GUI (G2, Plan_Asset_Lebenszyklus, 10.10.):**
- §49.3 nannte *einen* Tab *Spot-Markt*. G2 hat dafür **zwei**: **Reiter 4 *Markt (Krypto)*** (Ampel B1–B3 mit Wert, Schwelle, Stufe, Verlauf 12 Monate; Breite; Fear & Greed; Liquidität und Stablecoins; dazu die Makro-Lage, G-Z12) und **Reiter 3 *Spot*** (Einstiegs-Kandidaten).
- Der Reiter *Regime* bleibt, bis GUI-5 ihn ins Archiv nimmt (Regel *Rücksprache vor dem Entfernen*).

**Mail-Zeile:** Sie zeigt die Ampel (Stufe, B1–B3), **ohne** die Netto-Liquidität. Diese steht schon als Kanal K2 in der Makro-Zeile (O54) direkt darüber.

**Kandidatenliste A3 am NB:** B4 rechnet einmal je Monat. Das ganze Universum liegt also erst ab dem nächsten Stichtag (02.11.) vor; bis dahin zeigt der Reiter *Spot* „ab dem nächsten B4-Stichtag“.

**H14** ist seit N5 zweitrangig (§23.51) und hält P19 nicht mehr auf.

**Was gleich bleibt:**
- der Bauumfang §49.3 (C1-1 bis C1-4, A3, GUI, O43, Betrieb, Prüfung);
- Mail-Schalter **aus**, bis O47 Schritt 2 vorliegt (§49.4);
- Haltezeit 7 T, Ende-Regel 90 T, B1 aus der Betriebskopie.

Belege: `p19_voranalyse.txt` und `p19_gegenprobe.txt` (14.10.) gegen die Läufe vom 17.10. (nur Wegwerf, inhaltlich oben; die Revision einzeln nachgerechnet).

### 49.6 Gebaut (17.10.2026, Nutzer: *„ok weiter mit P19“*; Bauumfang §49.3, abgeglichen in §49.5)

| Teil | Stand |
|---|---|
| `agent/season_ampel.py` | Regel = `stand`/`muster`/`stufe`/`stufen`/`breite`/`taeglich` (derselbe Code wie der Nachbau `p19_voranalyse`); `geltend` = Haltezeit 7 T (Lauflängen-Form wie `p19_gegenprobe` G2); Daten: B1 aus der Betriebskopie, M2SL/WALCL/WTREGEN/RRPONTSYD über `makro_lage.hole_reihe`, DefiLlama bei **jedem** Lauf ganz, Fear & Greed aus der Produktion; Ablage `ampel_tag`, `ampel_lauf` (mit `revision_b3`), `ampel_meldung` in `spot_betrieb.db`; Mail-Lage nur gegen die zuletzt **gemeldete** Stufe; `zeile`, `mail`, `uebersicht` |
| A3 in `agent/spot_abbau.py` | B4 legt je Stichtag das **ganze** Universum in `abbau_universum` ab (Klasse, Perzentil, Fünftel, Bitpanda-Kürzel und -Handelbarkeit, gehalten); `kandidaten()` = oberes Fünftel, handelbar, H alle, M/S die besten 10. Die Regel B4 bleibt unberührt |
| Betrieb | Job `season_ampel` täglich 07:30 und beim Start; Schalter `season_ampel_aktiv` **aus** (bis O47 Schritt 2); Zeile *Season-Ampel* in B1/B3/B4 (unter der Makro-Zeile, ohne Netto-Liquidität); Statusseite: Abschnitt **Krypto-Markt (Season-Ampel)** direkt unter dem Makro-Umfeld (Bedingungen, vor 30/90 T, Kontext, Kandidaten, Lauf); Schalter beschriftet; Teilexport *SEASON-AMPEL (C1)*; Diagnose `season_ampel` |
| GUI (G2) | Reiter **Spot** (Einstiegs-Kandidaten mit Ampel-Kopf) und **Markt (Krypto)** (Ampel mit Wert/Schwelle/vor 30 und 90 T, Kontext, Grafik 12 Monate, Makro-Lage K1–K9) hinter *Hebel*; Mouseover je Spalte; lesen nur, wenn sichtbar (60 s). Reiter *Regime* bleibt bis GUI-5 |
| **O43** | `config.yaml` `marktscan.aktiv: false`. Mit ihm ruhen die Auto-Aufnahme MS-1, die Marktscan-Mails, die Erfolgsmessung und die Regime-Bestimmung der **alten** Kette (2.369); das neue System liest keines davon. Der Knopf *Scan* im alten Reiter *Marktscan* läuft weiter von Hand |
| **Prüfstand** `p19_pruefstand.py` | **12/12** an der NB-Lage (Betriebskopie 500 T je Reihe ohne Übernahmen, Wegwerf-Produktion 16.10. 17:34, FRED und DefiLlama einmal echt): S1 Regel 2.639/2.639 und 18 Wechsel · S2 B1/B2 bitgleich zur Kalibrierung (319 gemeinsame Tage), B3 nur Revision (0,0091), Breite 500 T gegen voll: an 1 Tag andere Seite von 0,6, Stufe roh 319/319, heute *ungewohnt* 2 von 3 · S3 Startmarke · S4 5 T Vorlauf nicht geltend · S5 10 T → fällig *Vorlauf* mit Handlung, Schalter aus → nicht nachgeholt · S6 genau eine Mail, Versandfehler → nächster Lauf · S7 Revision ohne Scheinwechsel · S8 Fehler → alter Stand mit Vermerk · S9 B1/B3/B4 mit Zeile, ohne sie unverändert · S10 Kandidaten = Voranalyse Teil 4 (69/67, H ETC LTC ADA DOGE ICP UNI) · S11 Anzeige, Statusseite, Reiter · S12 kein Seiteneffekt |
| **Gegenprobe** `p19_bau_gegenprobe.py` | **3/3** auf dem zweiten Weg: G1 Nachbau `p19_voranalyse` mit **fredgraph.csv** statt FRED-API, 409/409 Tage Stand und Stufe gleich (B2 bitgleich) · G2 Haltezeit mit der alten Zustandsmaschine 409/409 · G3 Tag für Tag 01.08.–21.09. (52 Läufe): genau ein Wechsel *kalt → ungewohnt* am 09.09. (geltend seit 08.09.), nie fällig, keine Mail |
| **Regression** `p18_pruefstand.py` | **13/13** (neu S2u: `abbau_universum` 347 Coins = Universum, Fünftel gleich der Tabelle, Kandidaten 70/67) |
| ⚠️ Fehler im **Prüfstand** (nicht im Modul) | (1) Das erste Szenario für S5/S6 nahm an, B1 bleibe über 20 %. Am 11.–16.09. fiel B1 darunter, die Rohstufe wechselte *Season-Klima ↔ Ende*, und die Haltezeit hielt die geltende Stufe richtig fest. Szenario auf den 31.07. gelegt (B1 aus, B2 an → *Vorlauf*). (2) Der B3-Testfall hatte zu wenige Felder |
| ⚠️ Fehler im **Modul**, im Prüfstand gefunden | (1) Die Mail zeigte *„Makro-Lage: Makro-Lage NICHT VERFÜGBAR“*, Vorsilbe korrigiert. (2) Die Wache des Pakets SpotAbbau verbietet `conn_prod.execute(`; der Bitpanda-Katalog wird jetzt mit `read_sql` gelesen |
| Suite | neues Paket **SeasonAmpel** 8/8 (synthetisch, ohne Netz); Makro 5/5 (Zählung 4 Makro-Zeilen: B1, B3, B4, C1), GuiKette 60/60 (Mouseover der neuen Reiter), SpotAbbau 11/11, SpotMitnahme 9/9, SpotUpbit 8/8, Verwässerung 13/13, Kontrollen, NurLesend, Laufzeit grün |

**Am NB:** Pull und Neustart (Dienst und GUI). Der erste Lauf rechnet sofort die ganze Betriebskopie (~410 Tage), setzt die Startmarke *ungewohnt* und mailt nichts. Kontrollen **K-SP-4** (Ampel), **K-GUI-7** (Reiter), **K-MS-1** (Marktscan ruht). Die Kandidaten erscheinen ab dem B4-Stichtag **02.11.**


## 50. Hypothese H-SEL — keine große Altseason mehr, aber gewinnbringende Auswahl (14.10.2026, O48)

Nutzer 14.10.: *„Ich rede nicht von mehr Daten, sondern von der Hypothese, dass es keine Altseason in dieser Größenordnung mehr geben wird, man aber dennoch gewinnbringend über selektive Altcoins investiert.“*

**Die Hypothese in zwei Teilen:**

| Teil | Aussage | prüfbar? |
|---|---|---|
| **H-SEL-A** | Eine breite Altseason wie 2020/21 kommt nicht wieder | **nicht vorab**, denn es ist eine Aussage über die Zukunft. Beobachtbar vorwärts: Ampel und Breite (P19). Die Lage ab 2024 passt dazu (0 % Season-Tage, §49.3) |
| **H-SEL-B** | Auch ohne Season lässt sich mit **ausgewählten** Altcoins Gewinn machen | **ja, und zwar genau im Messfokus ab 2024**. Eine Kalibrierung an Seasons braucht es dafür nicht |

**Was die Daten ab 2024 schon sagen (§30.2):**
- Der Markt im Ganzen: BTC +94 %, Altindex **−87 % gegen BTC** bzw. −52 % in Dollar; Alts schlagen BTC in 7 von 32 Monaten.
- Aber **Gewinner gibt es reichlich**: Je Coin und Monat verdoppelt sich ein Coin binnen 180 T gegen BTC in **8,1 %** der Fälle (238 verschiedene Coins, H 6,6 · M 6,6 · S 8,8 %).
- ⇒ H-SEL-B steht und fällt mit **einer** Frage: Lassen sich diese Gewinner **vorab** erkennen?

**Bisher geprüfte Auswahlregeln ab 2024 (alle im Spot-Strang):**

| Regel | Ergebnis ab 2024 |
|---|---|
| Watchlist oberes Fünftel (Fortbestand) + 12 M halten | Korb **−42 %** (BTC +22 %) |
| dasselbe + Führung X2 (Nachlauf −35 %) | **−4 %** (BTC +14 %): die Führung halbiert den Verlust, Gewinn entsteht nicht |
| K-H1 Momentum gegen BTC (30 T) | H −1,1 Pp: **trägt nicht**; M formal **schadet** |
| K-3 ruhiger Boden | **schadet** |
| K-1/K-2 nach Dominanz-Spitze | **nicht entscheidbar** (Auflösung reicht nicht) |
| U2 Gebühren-Wachstum | **schadet** (−4,6 Pp gegen BTC) |
| U1 Stablecoins je Kette | **trägt nicht** |
| Listings (Upbit, Futures-Start) als Einstieg | nein, nur als Verkaufsanlass (B3) |
| Watchlist unteres Fünftel | **−12,5 Pp** unter Zufall (das ist B4, also Abbau) |

⇒ **Stand:** Keine bisher geprüfte Auswahl war ab 2024 in Dollar oder gegen BTC gewinnbringend. Gemessen ist das gegen **diese** Regeln, nicht gegen die Hypothese.

**Noch nicht geprüfte Familien (mit freien Daten messbar):**

| # | Familie | Idee |
|---|---|---|
| S1 | **Sektor-Rotation** | Stärke der **Kategorie** (KI, RWA, Meme, L1 …) statt des einzelnen Coins; kaufen im stärksten Sektor |
| S2 | **Angebot** | niedrige Inflation bzw. keine großen Unlocks (FDV/Marktwert, Umlauf-Zuwachs); hohe Ausgabe drückt den Kurs |
| S3 | **Halter-Einnahmen / Rückkäufe** | Protokolle, die Einnahmen an Halter geben (bisher nur Auskunft) |
| S4 | **Widerstand in BTC-Schwäche** | Coins, die in BTC-Rückgängen weniger fallen |
| S5 | **Neu-Listing an großen Spot-Börsen** (Coinbase, Binance) mit Haltedauer über Monate | bisher nur kurz und für Upbit/Futures gemessen |
| S6 | **Kombination** der stärksten Einzelmerkmale (Regel: Einzelbeitrag schwach, die Kombination ist die Anwendung) | – |
| **S7** | **„Zuerst das Geld“ als ein Parameter unter mehreren** (Nutzer 14.10.: *„Zuerst das Geld ist auch weiter gültig, aber nicht als einziger Parameter“*) | Die Geld-Lage als **Gewicht**, nicht als Blocker (Regel *Achsen sind Gewichte*). Gefragt ist: Trägt eine Auswahl S1–S6 besser, wenn Geld fließt? Das ist **ab 2024 messbar**, weil die Geld-Lage dort schwankt: Stablecoins 91 T > 10 % an **43 %** der Tage, Netto-Liquidität 13 W steigend an **52 %**, M2 J/J > 5 % nur an 2 %, beides zusammen (M2 und Stablecoins) an 0 %. Anders als bei der Season gibt es also genug Wechsel |

**Zu entscheiden (Ziel):**
- Was heißt *gewinnbringend*: (a) **in Dollar nach Kosten > 0**, (b) **besser als BTC** (die Alternative wäre, BTC zu halten), oder (c) beides?
- Vorschlag: Urteil gegen BTC, Dollar als Auskunft daneben.

**Vorschlag O48:**
1. **Inventur:** alle bisher geprüften Regeln in **einer** Tabelle mit **derselben** Zielgröße (12 M, Dollar und gegen BTC, nach Kosten, ab 2024). Bisher sind die Zielgrößen verschieden (30 T, 12 M, Saldo).
2. **Vorprüfung** S1–S6 (kurz, volle Daten ab 2024; Stufe 1 vor jeder langen Messung).
3. Messplan vorab nur für Familien mit Aussicht.

**Folge:**
- Gilt H-SEL-A, ist die Ampel (P19) eine **Wache** (*kein breiter Aufbau*), kein Auslöser. P19 bleibt als Fakt-Anzeige sinnvoll.
- O47 (Holdout 2017/18) verliert an Gewicht. Vorschlag: zurückstellen.


## 51. Makro-Umfeld für Krypto — fachliche, messbare Grundlage: Voranalyse (14.10.2026, O49)

Nutzer 14.10.: *„Es sollte eine fachlich korrekte und messbare Grundlage geschaffen werden; dies solltest du als Fachexperte analysieren und bewerten. Langfristige und kurzfristige Makro-Aussichten, aktuelle Beispiele: Geldmengen und Ausweitung, Anleihenmärkte 2-jährig, 10 etc., Zinsen – Kapitalmarkt, Kredit? … welches Umfeld positiv, neutral oder negativ ist, um Krypto (Risikoasset) – BTC und nachgelagert die Altcoins (Hochrisiko) – das optimale Umfeld zu bewerten.“*

### 51.1 Die fachliche Grundlage: Wirkungskanäle

| Kanal | Größe (frei) | Wirkung auf BTC | auf Altcoins | Fristigkeit |
|---|---|---|---|---|
| **Menge des Geldes** | M2 J/J (FRED M2SL, 35 T Verzug) · Netto-Liquidität Fed = Bilanz − TGA − RRP (WALCL, WTREGEN, RRPONTSYD) · Stablecoin-Umlauf | steigend **+** | stärker **+** (höheres Beta) | lang (M2, 52 W) · kurz (13 W) |
| **Preis des Geldes / Diskontsatz** | Realzins 10 J (DFII10) · Rendite 10 J (DGS10) | steigend **−** (Opportunitätskosten eines ertragslosen Assets) | stärker **−** | lang (Niveau), kurz (3-M-Änderung) |
| **Zinspfad** | Rendite 2 J (DGS2, Markterwartung der Notenbank) · Leitzins (DFF) | Senkungen eingepreist **+**, Erhöhungen **−** | stärker | kurz bis mittel |
| **Zinskurve** | 10J−2J, 10J−3M (T10Y2Y, T10Y3M) | *bull steepening* (kurze Zinsen fallen) **+** · *bear steepening* (lange steigen, Laufzeitprämie) **−** · Inversion: Rezessionsrisiko voraus **−** | wie BTC | mittel bis lang |
| **Kredit und Risikobereitschaft** | Kreditaufschlag High Yield / Investment Grade (BAMLH0A0HYM2, BAMLC0A0CM) · Finanzierungsbedingungen NFCI | eng und fallend **+**, Ausweitung **−** (früher Stress) | stärker | kurz |
| **Dollar** | breiter Dollar-Index (DTWEXBGS) | steigend **−** (weltweite Liquidität knapper) | stärker | kurz bis mittel |
| **Stress** | VIX | hoch **−**; Extremstress oft vor einer Liquiditätsantwort | stärker | kurz |
| **Krypto-intern** (für Altcoins) | Stablecoins 91 T, Breite, BTC-Dominanz | – | Zufluss **+**, Dominanz steigend **−** | kurz |

⇒ **Für Altcoins** gilt dasselbe Vorzeichen wie für BTC, nur mit **höherem Beta**, und zusätzlich der krypto-interne Zufluss. Das *optimale* Umfeld ist **fallende Realzinsen + eingepreiste Senkungen (2 J fällt) + wachsende Liquidität + enge, fallende Kreditaufschläge + schwächerer Dollar**, und für Altcoins dazu **Stablecoin-Zufluss bei fallender BTC-Dominanz**.

### 51.2 Was wir dazu schon gemessen haben — und was nicht

- **§16 (06.10.):** Die Netto-Liquidität trennte Bodenkäufe **2021–23 (+12,9 Pp, Rang 0,97)**, im ETF-Markt ab 2024 **nicht** (+1,0 Pp, Rang 0,57).
  - Wachsende Stablecoins gingen in **beiden** Epochen mit **schlechteren** Bodenkäufen einher, also umgekehrt zur Faustregel.
  - Passend dazu die externe Quelle (CF Benchmarks): M2 und BTC sind 2025/26 **entkoppelt**.
- **§36.4:** Für die Seasons war die Netto-Liquidität die stärkste Einzelgröße (Lift 4,2), aber nur in **einem** Zyklus.
- **Nie gemessen:** der **Zins- und Kreditkanal** (Realzins, 2 J, 10 J, Kurve, Kreditaufschläge, NFCI, Dollar). ⇒ Das ist die Lücke.
- ⚠️ **Die Grenze bleibt dieselbe** (Befund 2.599): Makro ist eine Zeitachse, die Fallzahl ist die Zahl der **Regimewechsel**. Krypto hat seit 2013 etwa drei Zyklen; der ETF-Markt ab 2024 ist ein Bruch.

### 51.3 Stand heute (FRED, 14.10.2026; `p51_makro_stand.py` → `.txt`) — Einschätzung nach dem Lehrbuch-Vorzeichen, **nicht gemessen**

| Kanal | Wert | vor 3 M | vor 12 M | 5-J-Perzentil | Einschätzung |
|---|---|---|---|---|---|
| M2 J/J | **+5,7 %** | +5,4 % | +4,2 % | 0,82 | **positiv** (lang): die Geldmenge wächst wieder |
| Netto-Liquidität Fed | 5,87 Bio. | 5,99 | 5,78 | – | **neutral**: 13 W −2,0 %, 52 W +1,5 % |
| Leitzins | **3,88 %** | 3,62 % | 4,10 % | 0,42 | **negativ** (kurz): wieder steigend |
| Rendite 2 J | **4,80 %** | 4,21 % | 3,60 % | 0,88 | **negativ**: +120 Bp in 12 M, der Markt preist **Erhöhungen** |
| Rendite 10 J | **5,24 %** | 4,56 % | 4,14 % | **1,00 (5-J-Hoch)** | **negativ** |
| **Realzins 10 J** | **2,91 %** | 2,32 % | 1,80 % | **1,00 (5-J-Hoch)** | **stark negativ**: der wichtigste Gegenwind für ein ertragsloses Risikoasset |
| Kurve 10J−2J / 10J−3M | +0,42 / +0,95 | +0,40 / +0,74 | +0,53 / +0,03 | 0,68 / 0,84 | **negativ**: *bear steepening*, die langen Zinsen steigen schneller (Laufzeitprämie) |
| Inflationserwartung 10 J | 2,33 % | 2,25 % | 2,30 % | 0,52 | neutral: Der Anstieg ist **real**, keine Inflationsangst |
| Kreditaufschlag High Yield | 3,11 % | 2,69 % | 3,18 % | 0,58 | **neutral, kurzfristig Warnzeichen** (+42 Bp in 3 M) |
| Kreditaufschlag Investment Grade | 0,83 % | 0,78 % | 0,81 % | 0,47 | neutral |
| Finanzierungsbedingungen NFCI | −0,49 | −0,52 | −0,52 | 0,32 | **positiv**: weiter locker |
| Dollar breit | 121,6 | 120,5 | 121,1 | 0,65 | leicht negativ |
| VIX | 15,2 | 17,2 | 21,7 | 0,25 | positiv/neutral: ruhig, eher sorglos |
| Krypto: Stablecoins 91 T · BTC 91 T | +1,5 % · +28,5 % | | | | Altcoins **negativ** (kein Zufluss), BTC stark |

**Gesamtbild (Einschätzung):**
- *Die Menge des Geldes ist positiv, sein Preis negativ.* M2 wächst, die Finanzierungsbedingungen sind locker und der VIX niedrig. Dagegen stehen Realzins und 10-J-Rendite auf dem **5-Jahres-Hoch**, der Markt preist wieder **Zinserhöhungen** ein (2 J +120 Bp), und die Kurve steilt sich *von oben* auf.
- Die Kreditaufschläge weiten sich leicht: ein frühes, noch kein starkes Warnzeichen.
- ⇒ **BTC:** neutral mit deutlichem Gegenwind aus dem Zinskanal. Der starke Kurs (+28 % in 91 T) läuft **gegen** das Zinsumfeld, das passt zu *ETF-Zuflüssen als eigenem Treiber* (§16, entkoppelt).
- ⇒ **Altcoins:** **negativ**. Hohes Beta zu steigenden Realzinsen, kein Stablecoin-Zufluss. Das passt zur Season-Ampel *ungewohnt* (§49).
- ⚠️ Das ist eine **Einschätzung nach Lehrbuch**. Ob diese Vorzeichen für Krypto **ab 2024** tragen, ist **nicht** gemessen, und §16 zeigt, dass die Liquidität es im ETF-Markt **nicht** tat.

### 51.4 Die messbare Grundlage — Vorschlag Messplan Fassung 1 (wird nach Nutzer-Ja vorab festgelegt)

| | Vorschlag |
|---|---|
| **Frage** | Trennt die Einteilung *positiv / neutral / negativ* je Kanal (und zusammen) den Folgeertrag von **BTC** (90 und 180 T, Dollar) und den der **Altcoins gegen BTC** (90 T)? |
| **Merkmale (fest, klein, aus 51.1 – keine Suche)** | je Kanal **eine** Größe als Niveau (Perzentil im rollierenden 5-J-Fenster) und als 3-M-Änderung: M2 J/J · Netto-Liquidität 13 W · Realzins 10 J · Rendite 2 J · Kurve 10J−2J (mit Art der Steilheit) · HY-Aufschlag · NFCI · Dollar · VIX. Veröffentlichungsverzug eingehalten (M2 35 T, Fed wöchentlich ab Freitag, Tagesreihen +1 T) |
| **Einteilung vorab** | Vorzeichen aus dem Mechanismus (51.1), Grenzen = Drittel des 5-J-Fensters. **Nicht** optimiert (Regel *Schwelle ist Messung, keine Wahl*: das Drittel ist die vorab feste Regel) |
| **Gesamturteil** | Summe der Kanäle (−1/0/+1) mit gleichem Gewicht, **lang** (Niveau) und **kurz** (Änderung) getrennt |
| **Stichtage** | Monatserste, **nicht überlappend** für das Urteil (90-T-Ziel: jeder dritte Monat), überlappend nur als Auskunft |
| **Nullwelt** | **zirkuläre Zeitverschiebung** der Makroreihe gegen die Kursreihe (erhält die Autokorrelation beider), 1.000 Verschiebungen; Rang zweiseitig |
| **Selbsttest** | nach der Lehre §43.5: Soll aus der Stufung, 1.000 Ziehungen, Pflanzung als Auflösungskurve |
| **Epochen** | BTC ab **2013** (CoinMetrics frei) als Wahl/Beschreibung, **Urteil ab 2023** (Messfokus); Altcoins ab 2019 (Messbasis), Urteil ab 2023. ⚠️ Ab 2023 sind es nur ~11 unabhängige 90-T-Fenster: Ein *trägt* ist dort kaum zu erreichen, ein *schadet* schon |
| **Mechanismus-Probe (Vorschlag)** | Derselbe Plan an **Nasdaq-100 und Russell 2000 gegen S&P 500** ab 1990 (FRED/yfinance frei): viele Zyklen. Er zeigt, ob die **Vorzeichen** überhaupt tragen; für Krypto ist das nur Stütze, kein Beleg |
| **Sechs Prüfungen** | Nullwelt · Zeitstabilität (je Epoche) · Weglassprobe (je Kanal) · Mehrfachtesten (9 Kanäle, Bonferroni) · Ebene · Spiegelprobe |
| **Folge vorab** | Trägt ein Kanal ab 2023 (oder schadet zweiseitig): **Umfeld-Ampel** (positiv/neutral/negativ, lang und kurz) als **Gewicht** in den Mails und in H-SEL S7. Trägt nichts: nur **Fakt-Anzeige** mit der Einschätzung 51.3, gekennzeichnet als *nicht gemessen*. ⚠️ Nie ein Auslöser und nie ein Blocker (Vorgabe 01.10.: *übergeordnete Kräfte nur gewichten*) |

**Aufwand:** Vorprüfung (Stufe 1) etwa ein halber Tag, Messung danach etwa ein Tag; alles am Desktop.

### 51.5 Messplan Fassung 1 — VORAB festgelegt (14.10.2026, Nutzer: *„JA – finde ich gut“*)

**Umfang** (Nutzer: *„damit wir das Marktumfeld nicht für Aktien, ETF und Rohstoffe gesondert prüfen müssen – sinnvoll kombinieren?“*):
- Die **Makro-Grundlage** (Daten, Kanäle, Einteilung) wird **einmal** gebaut und gilt für alle Klassen; später nutzt sie auch Multi-Asset (O39).
- Ein **Urteil** gibt es jetzt nur für **Krypto**.
- Aktien sind die **Mechanismus-Probe**.
- Gold und Rohstoffe stehen nur als **Auskunft** daneben, ohne Urteil. So bleibt die Zahl der Tests klein.

**Datenlage geprüft (frei):**
- M2 ab 1959; Fed-Bilanz und TGA ab 2002; RRP ab 2003; Realzins ab 2003; 2 J ab 1976; Kurve ab 1976; NFCI ab 1971; Dollar ab 2006; VIX ab 1990.
- BTC (CoinMetrics) ab 2010; Nasdaq-100 ab 1985, Russell 2000 ab 1987, S&P 500 ab 1927; Gold-Future ab 2000; DBC ab 2006.
- ⚠️ Die ICE/BofA-Kreditaufschläge (HY, IG) gibt FRED **nur ab 10/2023** heraus (Lizenz). Ersatz ist der **Baa-Aufschlag über 10 J** (BAA10Y, ab 1986). Der HY-Aufschlag bleibt **Auskunft** zum Stand.

**Die neun Kanäle** (je eine Reihe, **lang** = Niveau, **kurz** = Änderung über 3 Monate; Verzug = ab wann der Wert bekannt ist):

| # | Kanal | Reihe | Verzug | lang (günstig, wenn …) | kurz (günstig, wenn …) |
|---|---|---|---|---|---|
| K1 | Geldmenge | M2SL → J/J-Rate | 35 T | J/J hoch | J/J steigt |
| K2 | Netto-Liquidität | WALCL − WTREGEN − RRP | 2 T (RRP 1 T) | 52-W-Änderung hoch | 13-W-Änderung hoch |
| K3 | Realzins | DFII10 | 1 T | niedrig | fällt |
| K4 | Zinspfad | DGS2 | 1 T | niedrig | fällt |
| K5 | Kurve | T10Y2Y | 1 T | steil (invertiert = ungünstig) | **Art** der Steilheit: Kurve steigt und 2 J fällt (*bull*) = +1 · Kurve steigt und 2 J steigt (*bear*) = −1 · sonst 0 |
| K6 | Kredit | BAA10Y | 1 T | eng | wird enger |
| K7 | Finanzierungsbedingungen | NFCI | 5 T | locker (niedrig) | lockert sich |
| K8 | Dollar | DTWEXBGS | 1 T | schwach | fällt (in %) |
| K9 | Stress | VIXCLS | 1 T | niedrig | fällt |

**Einteilung (fest, nicht optimiert):**
- Je Kanal und Tag wird das Perzentil der Größe im **rollierenden 5-J-Fenster** bestimmt (mindestens 3 J Daten).
- Das günstige Drittel ergibt **+1**, das ungünstige **−1**, die Mitte **0**. Die Richtung kommt aus 51.1.
- **Gesamt lang** und **Gesamt kurz** sind die Summen über die verfügbaren Kanäle, eingeteilt **ebenso** nach Dritteln ihres 5-J-Fensters.

**Zielgrößen** (ab dem Folgetag, log-Ertrag):

| Rolle | Zielgröße | Zeitraum |
|---|---|---|
| **Urteil** | T1 BTC 90 T und 180 T (Dollar) | ab 2013 |
| **Urteil** | T2 Altkorb gegen BTC 90 T (S1-Korb, Top 50 nach Umsatz) | ab 2019 |
| **Mechanismus-Probe** | M1 Nasdaq-100 / S&P 500 90 T · M2 Russell 2000 / S&P 500 90 T · M3 S&P 500 90 T | ab 2006 |
| **Auskunft** | A1 Gold 90 T · A2 DBC (breite Rohstoffe) 90 T | ab 2006 |

**Statistik:**
- **Stichtage:** Monatserste.
- **Größe je Kanal:** mittlere Zielgröße im günstigen minus im ungünstigen Drittel.
- **Nullwelt:** **zirkuläre Zeitverschiebung** der Score-Reihe gegen die Zielreihe, in Tagen (Mindestabstand 365 T zum Rand), **1.000** Verschiebungen. Sie erhält die Autokorrelation beider Reihen, deshalb dürfen sich die 90-T-Fenster überlappen. Rang zweiseitig.
- **Urteil Krypto, trägt:**
  - (1) Rang ≤ 0,0028 bzw. ≥ 0,9972 über den ganzen Zeitraum. Das ist Bonferroni über 9 Kanäle, je Seite 0,025/9; für Gesamt lang und kurz je 0,0125.
  - (2) **dasselbe Vorzeichen in jeder Epoche** E1 (bis 2020), E2 (2021–23), **E3 (ab 2024)**.
  - (3) **Spiegelprobe:** Das günstige Drittel hat mehr starke Anstiege (≥ +20 % in 90 T) und weniger starke Rückgänge (≤ −20 %) als das ungünstige. Sonst ist es nur Schwankung.
- **Schadet:** dasselbe mit umgekehrtem Vorzeichen.
- **Sonst:** *nicht entscheidbar*. Ab 2024 allein ist kein Urteil möglich (rund 11 unabhängige 90-T-Fenster); deshalb gilt E3 über das **Vorzeichen** (Zeitstabilität), so wie §16 gezeigt hat, dass ein Kanal im ETF-Markt kippen kann.
- **Selbsttest:**
  - (a) 200 Zufallsmerkmale durch **Phasen-Randomisierung** echter Makroreihen (gleiches Spektrum), gleiche Prüfung. Fehlalarm höchstens nach der Stufung bei 1.000 Verschiebungen.
  - (b) Pflanzung Ziel + β·z(Merkmal) als **Auflösungskurve**.
- **Weitere Prüfungen:** Weglassprobe (Gesamt ohne jeden Kanal) · Ebene (BTC, Altcoins, Aktien getrennt).
- **Gegenprobe:** eigener Rechenweg für Scores, Ziel und Rang.

**Vorprüfung (Stufe 1, vor der langen Messung):**
- Scores, Klassengrößen und Rohabstände je Kanal für T1/T2/M1–M3.
- Nullwelt **nur** für Gesamt lang/kurz mit 200 Verschiebungen.
- **Weiter zur Messung,** wenn mindestens ein Kanal oder Gesamt über den ganzen Zeitraum im äußeren Zehntel der Nullwelt liegt **und** in E3 dasselbe Vorzeichen hat. Sonst Bericht und Abstimmung.

**Folge vorab:** wie 51.4. Trägt ein Kanal, wird daraus eine **Umfeld-Ampel als Gewicht**; trägt keiner, bleibt es eine Fakt-Anzeige *nicht gemessen*. Nie ein Auslöser, nie ein Blocker.

### 51.6 Ergebnis der Vorprüfung (Stufe 1, 14.10.2026; `p51_vorpruefung.py` → `.txt`)

**Entscheidung nach §51.5: WEITER zur Messung.** Sieben Fälle bei Krypto liegen im äußeren Zehntel der Nullwelt (200 Verschiebungen) und haben **in E3 dasselbe Vorzeichen**:

| Ziel | Kanal | Abstand günstig − ungünstig | Rang | E1 / E2 / E3 |
|---|---|---|---|---|
| BTC 90 T | **K8 Dollar kurz** (Dollar fällt) | **+33,2 %** | 0,995 | +36,0 / +42,3 / **+16,6** |
| BTC 90 T | **Gesamt kurz** | **+28,2 %** | 0,995 | +24,7 / – / **+16,0** |
| BTC 90 T | **K2 Netto-Liquidität kurz** (13 W steigt) | +28,1 % | 0,945 | +37,3 / +21,4 / **+18,2** |
| BTC 90 T | K6 Kredit kurz (Baa-Aufschlag wird enger) | +23,1 % | 0,905 | +25,5 / +27,8 / +5,7 |
| BTC 90 T | K5 Kurve lang | **−27,1 %** | 0,035 | – / −8,9 / −23,5 |
| BTC 180 T | K5 Kurve lang | −45,9 % | 0,040 | – / −30,1 / −43,8 |
| **Altkorb gegen BTC 90 T** | **K2 Netto-Liquidität kurz** | **+23,0 %** | 1,000 | +40,2 / +18,8 / +3,3 |

**Was auffällt:**
- **Die kurzen Änderungen tragen, die Niveaus kaum.** Dollar, Netto-Liquidität und Kredit sowie *Gesamt kurz* trennen BTC in allen drei Epochen gleichgerichtet. Die **Niveaus** haben in E3 meist nur **eine** Klasse (Realzins und 2 J lagen ab 2024 fast immer im ungünstigen Drittel). Ein Urteil über E3 ist für sie daher **nicht möglich**, das ist Datenlage, kein Ergebnis.
- ⚠️ **Die Kurve wirkt umgekehrt zum Lehrbuch:** Eine **steile** Kurve ging mit **schwächerem** BTC einher (−27 %). Fachlich passt das zur *Wiederversteilung nach einer Inversion*, die typisch vor Abschwüngen auftritt (2007/08, 2020; heute: 10J−3M von 0,0 auf 0,95). Für die Messung gilt sie als möglicher Fall *schadet*.
- **Altcoins gegen BTC:** Nur die **Netto-Liquidität kurz** trägt und hält in E3 das Vorzeichen, aber schwach (+3,3). Die starken Niveau-Effekte (M2, Netto-Liquidität, 2 J, Realzins) haben in E3 keinen Vergleich.
- **Aktien (Probe):** kaum etwas in allen Epochen gleichgerichtet. Der Realzins kurz trennt den S&P 500 (+4,4 %, 0,995), E3 ist dort nicht vergleichbar.
- **Auskunft:** Gold reagiert auf **fallende 2-J-Renditen** (+4,2 %, 0,995, E3 +7,3); Rohstoffe (DBC) auf fallende Realzinsen und den Gesamtstand.
- **Stand heute:** *Gesamt lang* **günstig** (M2, Netto-Liquidität, Kredit, NFCI, VIX günstig; Realzins und 2 J ungünstig). *Gesamt kurz* **neutral**: Dollar und Netto-Liquidität kurz neutral, Kredit kurz günstig, Realzins und 2 J kurz ungünstig.
  - ⚠️ Die gemessen tragenden Kanäle sind die **kurzen**, und die stehen heute **neutral**.
  - Das korrigiert meine Lehrbuch-Einschätzung in 51.3 teilweise: Der Zins-Gegenwind ist ein **Niveau**, und Niveaus sind in E3 nicht prüfbar.

**Nächster Schritt (Stufe 2, nach dem festen Plan):**
- 1.000 Verschiebungen mit Bonferroni-Schwelle;
- Spiegelprobe;
- Selbsttest (Phasen-Randomisierung, Pflanzung als Auflösungskurve);
- Weglassprobe;
- Gegenprobe mit eigenem Rechenweg.

### 51.7 Ergebnis der Hauptmessung (Stufe 2, 14.10.2026; `p51_messung.py`, `p51_messung_n2.py`, `p51_gegenprobe.py` → `.txt`)

Nutzer 14.10.: *„ja starten“*.

**Urteil: Kein Makro-Kanal ist für Krypto belegt (TRÄGT 0, SCHADET 0 von 60 Prüfungen).** Das heißt **„nicht entscheidbar, die Auflösung reicht nicht“**, **nicht** *„trägt nicht“*: Die gemessenen Abstände sind groß, aber die Anlage kann Effekte dieser Größe mit 13 Jahren BTC nicht sicher von Zufall trennen.

**1. Die Nullwelt aus dem Plan (N1, zirkuläre Verschiebung) hat ihren Selbsttest NICHT bestanden.**
- 200 phasen-randomisierte Makroreihen gegen das echte Ziel ergaben bei BTC 90 T **9 Fehlalarme über Bonferroni, Soll 0,8**, und 18 statt 10 bei 0,025 je Seite.
- **Ursache:** Bei trägen Reihen ist der Abstand T(k) als Funktion der Verschiebung k glatt. Jede Verschiebung im breiten Gipfel gilt gegen ihre *ferne* Vergleichsmenge als extrem, die Fehlalarmquote wächst also mit der Gipfelbreite. Der Rand von 365 T verstärkt das noch.
- Unter N1 hätte *K8 Dollar kurz* (BTC 90 T) als TRÄGT gegolten (p 0,002). **Das war ein Fehlalarm der Anlage, kein Befund.**
- Das ist ein Fehler meiner Eichung, nicht der Hypothese. Korrigiert und wiederholt nach der stehenden Regel; das Urteil (Bonferroni, Epochen, Spiegelprobe) bleibt unverändert.

**2. Ersatz N2: Surrogat-Nullwelt für das Merkmal.**
- Alle 18 Kanalreihen werden **gemeinsam** phasen-randomisiert (gleiche Phasen für alle Spalten). So bleiben Spektrum und Kreuzspektrum erhalten, der Bezug zum Ziel nicht.
- Danach wird exakt gleich eingeteilt, Gesamt aus den Surrogat-Kanälen; 1.000 Surrogate.
- **Selbsttest N2 mit echten Kanälen gegen 200 synthetische Ziele** (phasen-randomisierte Tageserträge):

| Ziel | Fehlalarme über Bonferroni | Soll (Grenze) |
|---|---|---|
| Altkorb gegen BTC | **8** (bestanden) | 16 (24) |
| BTC 90 T | **44** | 16 (24) |
| BTC 180 T | **53** | 16 (24) |

- ⇒ Auch N2 ist bei BTC noch **zu großzügig**, etwa um den Faktor 1,5 bis 2,8.
- **Für das Urteil ist das unschädlich:** Eine zu großzügige Nullwelt kann nur zu *viel* finden. Wenn schon N2 nichts über die Schwelle hebt, tut es eine strengere erst recht nicht.

**3. Die stärksten Fälle (Nullwelt N2):**

| Ziel | Kanal | Abstand | p | E1 / E2 / E3 | Spiegel (auf ≥ +20 %; ab ≤ −20 %) |
|---|---|---|---|---|---|
| BTC 90 T | **K2 Netto-Liquidität kurz** | +28,1 % | 0,006 | +37 / +21 / +18 | 49 gegen 32 %; 13 gegen 22 % |
| BTC 90 T | **K8 Dollar kurz** | +33,2 % | 0,007 | +36 / +42 / +17 | 57 gegen 24 %; 7 gegen 22 % |
| BTC 90 T | Gesamt kurz | +30,7 % | 0,019 (Schwelle 0,0125) | +29 / – / +16 | 58 gegen 20 %; 12 gegen 28 % |
| BTC 180 T | K2 Netto-Liquidität kurz | +35,3 % | 0,016 | +53 / +21 / +9 | – |
| Altkorb gegen BTC 90 T | **K2 Netto-Liquidität kurz** | +23,0 % | 0,010 | +40 / +19 / +3 | 16 gegen 4 %; 23 gegen 52 % |
| Altkorb gegen BTC 90 T | K2 Netto-Liquidität lang · K4 2 J lang · K8 Dollar lang | +21 bis +23 % | 0,02–0,03 | E3 nicht prüfbar | – |

- ⚠️ **Die Kurve** (in §51.6 *umgekehrt*, −27 %) liegt unter N2 bei p 0,07. Ihr Ergebnis in der Vorprüfung kam aus der zu engen Nullwelt; es bleibt **keine** Aussage zur Kurve.
- ⭐ **Die Netto-Liquidität kurz ist der einzige Kanal mit demselben Vorzeichen bei BTC 90 T, BTC 180 T und Altkorb und in allen Epochen.** Damit ist *„Zuerst das Geld“* der beste Kandidat, aber nicht belegt.

**4. Auflösung (Selbsttest b, Pflanzung in synthetische Ziele mit echtem Kanal):**
- BTC 90 T: ein gepflanzter Abstand von **+42 % wird nur in 23 % gefunden**, mit Epochenbedingung in 7 %.
- Altkorb: +22 % in 10 %.
- Die gemessenen Abstände (+23 bis +33 %) liegen **unter** dem, was die Anlage sicher auflöst. Deshalb lautet das Urteil *nicht entscheidbar*, nicht *trägt nicht*.
- **Fachlicher Grund:** 13 Jahre BTC sind etwa drei Zyklen. Makroreihen bewegen sich langsam, deshalb gibt es nur wenige **unabhängige** Beobachtungen. **Mehr Kanäle helfen dagegen nicht**, mehr Zeit schon.

**5. Weglassprobe:** *Gesamt kurz* (BTC 90 T) bleibt ohne jeden einzelnen Kanal bei +24 bis +30 %. Er hängt an keinem Kanal allein: Das Umfeld wirkt breit, wenn es wirkt.

**6. Gegenprobe (eigener Rechenweg: Perzentil als Schleife, Ziel direkt aus dem Kurs, Monats-Verschiebung):**
- **7 von 7** Abständen gleich, wenn die Bindungen wie in der Messung als Mittelrang gezählt werden.
- Mit der Konvention „≤“ kippt bei *Netto-Liquidität kurz* ein einziger Stichtag die Klasse, und der Abstand springt von +28,1 auf +32,2 %. ⚠️ Das zeigt, wie wenige Beobachtungen hier entscheiden.

**7. Gold** (Nutzer 14.10.: *„steigt, wenn der Geldwert sinkt und das Vertrauen in Fiat schwindet, siehe den Anstieg vor 8 Monaten“*):
- **Fakt:** Gold stieg von 2.073 (01/2024) auf 4.653 $ (02/2026), **+124 %**, bei einem Realzins von **1,7 bis 2,2 %**, also im ungünstigen Drittel. Seit 02/2026 liegt Gold bei −10 % (4.165 $), der Realzins ist auf 2,9 % gestiegen.
- **Gemessen (Auskunft):** Gold 90 T reagiert auf **fallende 2-J-Renditen** (+3,9 %, p 0,023, E1 und E3 gleich). Den klassischen Realzins-Zusammenhang gibt es ab 2022 nicht mehr: Gold stieg trotz hoher Realzinsen.
- ⇒ Das passt zur These *Vertrauen und Entwertung* (Zentralbankkäufe, Staatsdefizite). Mit den neun Kanälen ist sie **nicht** abgebildet; dafür fehlt ein Vertrauenskanal.
- **Vorschlag Fassung 2, K10 „Vertrauen in Fiat“** (frei verfügbar):
  - Gold gegen Realzins (Rest der Regression, rollierend 5 J);
  - Gold in Dollar gegen Dollar-Index;
  - optional Laufzeitprämie 10 J (Kim-Wright, FRED `THREEFYTP10`).
  - Prüffrage für Krypto: **Geht ein steigender Vertrauenskanal BTC voraus („digitales Gold“)?**
  - ⚠️ Für K10 gilt dieselbe Grenze der Auflösung: Mit 13 Jahren BTC wäre auch er voraussichtlich *nicht entscheidbar*. Sinnvoll ist er als **Auskunft im Umfeld**, nicht als neue Hoffnung auf ein Urteil.

**8. Folge (vorab festgelegt, §51.4/§51.5):**
- **Keine Umfeld-Ampel als Gewicht.** Das Makro-Umfeld bleibt eine **Fakt-Anzeige** (Auskunft in der Mail bzw. auf der Statusseite): je Kanal günstig / neutral / ungünstig, mit dem Hinweis *„nicht als Wirkung belegt“*. Nie ein Auslöser, nie ein Blocker.
- **Stand heute:** *lang* günstig (Geldmenge, Netto-Liquidität, Kredit, NFCI, VIX; Realzins und 2 J ungünstig). *kurz* neutral (Netto-Liquidität und Dollar neutral, Kredit günstig, Realzins und 2 J ungünstig).
- Die beiden Kandidaten mit der größten Aussicht (Netto-Liquidität kurz, Dollar kurz) **vorwärts beobachten**. Jedes Jahr Daten mehr erhöht die Auflösung; Nachmessung frühestens 10/2027, ohne die Regel zu ändern.
- Die Makro-Grundlage (Daten, Kanäle, Einteilung) ist gebaut und gilt **klassenübergreifend**, so wie mit dem Nutzer vereinbart. Für Aktien zeigt die Probe nur kleine Effekte (Nasdaq/S&P: Netto-Liquidität kurz +2,2 %, p 0,006, alle Epochen gleich).

### 51.8 Maßstab *gewinnbringend* (O48) und K10 *Vertrauen in Fiat* (14.10.2026, Nachtrag)

**Nutzer 14.10.:**
- *„Für mein Fiat Euro als Vergleich, für den Markt Dollar.“*
- *„Gewinnbringend wäre u. U. bereits, wenn man die Inflation schlägt, also nicht investiert ist. Kannst du hier noch etwas Fachliches beitragen?“*

**1. Die Hürden-Leiter** (alles in **Euro**, log-Ertrag, Stichtag 01/2024 bis 10/2026; Quellen frei: HICP Euroraum FRED `CP0000EZ19M086NEST`, €STR `ECBESTRVOLWGTTRMDMNRT`, EUR/USD `DEXUSEU`):

| Hürde | Frage | 01/2024 → heute |
|---|---|---|
| H0 nominal > 0 | Habe ich mehr Euro? | – |
| **H1 Inflation** | Habe ich Kaufkraft gewonnen? | **+7,9 %** (HICP bis 08/2026, J/J 3,2 %) |
| **H2 risikolos verzinst** | Bin ich besser als Geld, das *nicht investiert* auf Zinsen liegt? | **+7,8 %** (€STR) |
| **H3 BTC** | Bin ich besser als die **einfachere** Krypto-Anlage? | BTC **+87 %** |
| zum Vergleich | – | Altkorb (Top 50 nach Umsatz, monatlich gewechselt) **−85 %** · Gold **+99 %** · EUR/USD +1,2 % |

**2. Was fachlich dazugehört:**
- **„Nicht investiert“ ist nicht null.** Geld auf Zinsen (€STR) hat die Inflation seit 2024 fast genau gehalten (+7,8 gegen +7,9 %). H1 und H2 liegen also zusammen, und **die Hürde ist rund 3 % im Jahr, nicht 0 %**. Unverzinstes Geld hat 7,9 % Kaufkraft verloren. ⚠️ Bankzinsen auf Tagesgeld liegen meist unter €STR; €STR ist die Obergrenze des risikolosen Ertrags.
- **Risiko kostet Rendite, auch ohne Verlustjahr.** Bei Schwankung σ ist der tatsächlich erzielte (geometrische) Ertrag rund **σ²/2 unter dem Durchschnitt**. Seit 2024:
  - BTC: σ 47 %, Abschlag rund **11 % im Jahr**, größter Rückgang −53 %;
  - Altkorb: σ 76 %, Abschlag rund **29 % im Jahr**, größter Rückgang −92 %.
  - Eine Auswahl muss diesen Abschlag erst verdienen, bevor sie die Inflation schlägt. Einzelne Altcoins schwanken noch stärker. Deshalb messen wir **log-Erträge** (das ist der geometrische Ertrag), nie Durchschnittserträge.
- **Wer Krypto-Risiko ohnehin trägt, für den ist BTC die Alternative.** Schlägt eine Altcoin-Auswahl die Inflation, aber nicht BTC, dann ist sie *gewinnbringend*, und trotzdem wäre BTC halten einfacher und besser gewesen. Ab 2024 war der Abstand gewaltig (+87 % gegen −85 %).
- **Währung:**
  - Gemessen wird **in Dollar**, weil der Markt in Dollar handelt (Nutzer).
  - Bilanziert wird **in Euro**, denn das ist das Geld des Nutzers. Seit 2024 hat das kaum Unterschied gemacht (+1,2 %), in **einzelnen Jahren** sehr wohl: 2025 stieg der Euro gegenüber dem Dollar um 14,4 %.
- **Kosten und Steuern:**
  - Regel 2 bleibt: Gebühren gehören **nicht in die Bewertung** (Signal).
  - In die **Bilanz** einer Strategie (*„war sie gewinnbringend?“*) gehören sie aber hinein, weil sie die Hürde erhöhen. Die Steuer hängt vom Wohnsitz ab und ist **Auskunft**, nicht Teil der Messung.

**3. Vorschlag zum Maßstab für H-SEL-B (zur Entscheidung):**

| Urteil | Bedingung (12 M, in Euro, nach Kosten, ab 2024) |
|---|---|
| **gewinnbringend** (Nutzerdefinition) | Auswahl schlägt **H1 Inflation**; H2 €STR daneben als Auskunft, weil fast gleich |
| **lohnt als Auswahl** | Auswahl schlägt **zusätzlich H3 BTC** |
| Auskunft | größter Rückgang, Schwankung, Zeit unter Wasser |

⇒ Beides wird ausgewiesen. Der Nutzer entscheidet, ob schon *gewinnbringend* für eine Spot-Regel reicht.
⚠️ **Zeigt die Inventur (O48 Schritt 1) wie bisher keine Regel über H1, ist H-SEL-B mit freien Daten ab 2024 nicht belegt**, gleich welche Hürde gilt.

**4. K10 „Vertrauen in Fiat“ — Messplan-Entwurf Fassung 2 (Nutzer: Euro für das eigene Geld, Dollar für den Markt):**
- **Markt (Dollar):**
  - K10a Gold gegen Realzins: Rest der rollierenden 5-J-Regression Gold ~ DFII10, *lang* = Niveau des Rests, *kurz* = 3-M-Änderung. Günstig ist steigendes Misstrauen, die Richtung wird **zweiseitig** geprüft.
  - K10b Gold gegen den Dollar-Index (Gold steigt *trotz* starken Dollars = Vertrauensverlust in Fiat allgemein).
  - Prüffrage für Krypto: **Läuft K10 BTC voraus?**
  - Einteilung, Nullwelt N2 (Surrogate, R-R14), Urteil, Selbsttest und Gegenprobe wie §51.5/§51.7.
- **Eigenes Geld (Euro), nur Auskunft:**
  - Gold in Euro;
  - HICP J/J;
  - €STR minus HICP (Realzins des Sparers; heute 2,44 − 3,2 = **−0,8 %**).
  - Das kommt in die Umfeld-Anzeige: *„Kaufkraft des Euro: …“*.
- **Stand heute:** Gold in Euro +99 % seit 01/2024, aber −5,3 % seit 02/2026, während der Realzins in Dollar von 1,9 auf 2,9 % stieg.
- ⚠️ **Erwartung vorab:** Mit 13 Jahren BTC ist auch K10 voraussichtlich *nicht entscheidbar* (Auflösung §51.7). Sein Wert liegt in der **Auskunft**.

### 51.9 Messplan K10 „Vertrauen in Fiat“ Fassung 2 — VORAB festgelegt (14.10.2026, Nutzer: *„ja – prüfen wir diese Thesen und den Maßstab“*)

**Kanäle** (Markt, in Dollar; Quellen frei: Gold-Future `GC=F` yfinance, DFII10, DTWEXBGS FRED; Verzug 1 T):

| # | Größe | lang | kurz |
|---|---|---|---|
| K10a | **Gold über dem Realzins:** Rest der rollierenden 5-J-Regression log(Gold) ~ DFII10, nur Vergangenheit | Niveau des Rests | 3-M-Änderung des Rests |
| K10b | **Gold in Weltwährung:** log(Gold × Dollar-Index) = Gold in den Fremdwährungen des Index | 52-W-Änderung | 13-W-Änderung |

**Einteilung:** wie §51.5, Drittel im rollierenden 5-J-Fenster. Die Richtung ist **zweiseitig**; als *günstig* gilt vorab steigendes Misstrauen (These „digitales Gold“), ein Vorzeichen dagegen zählt als *schadet*.

**Zielgrößen:** T1 BTC 90 T / 180 T, T2 Altkorb gegen BTC 90 T (Urteil). M3 S&P 500 90 T als Probe. Gold selbst ist **kein** Ziel, weil das zirkulär wäre.

**Nullwelt N2** (R-R14): gemeinsame Phasen-Randomisierung der vier K10-Reihen; Vorprüfung mit 200, Messung mit 1.000 Surrogaten.

**Urteil:**
- Bonferroni über **alle 11 Kanäle** (K1–K10b): je Seite 0,025/11 = **0,0023**;
- dasselbe Vorzeichen in E1, E2 und E3;
- Spiegelprobe.

**Selbsttest:** echte K10-Reihen gegen 200 synthetische Ziele (beide Richtungen nach R-R14) und Pflanzung als Auflösungskurve.

**Vorprüfung (Stufe 1):** Weiter zur Messung, wenn ein K10-Kanal bei T1 oder T2 im äußeren Zehntel der N2-Nullwelt liegt **und** in E3 dasselbe Vorzeichen hat.

**Erwartung vorab:** *nicht entscheidbar* (Auflösung §51.7).

**Auskunft Euro** (nicht gemessen, nur Anzeige): Gold in Euro, HICP J/J, €STR − HICP.

**Folge:** wie §51.7. Trägt K10, wird er Gewicht; sonst bleibt er Fakt-Anzeige.

### 51.10 Thesen und Maßstab geprüft (14.10.2026; `p51_k10.py`, `p50_inventur.py` → `.txt`)

Nutzer 14.10.: *„Ja – prüfen wir diese Thesen und den Maßstab. Sollten wir hier an die Grenzen geraten bzw. feststellen, dass diese fachlich oder technisch falsch sind, müssen wir umdenken.“*

**1. K10 *Vertrauen in Fiat* (Vorprüfung, §51.9): keine lange Messung.**
- Kein K10-Kanal liegt bei BTC oder Altkorb im äußeren Zehntel der Nullwelt N2 **und** hat in E3 dasselbe Vorzeichen.
- Bei BTC sind die Abstände klein (−15 bis +7 %). Beim Altkorb ist das Vorzeichen eher **negativ** (Gold in Weltwährung kurz −23 %, p 0,015): Steigendes Misstrauen ging mit **schwächeren Altcoins gegen BTC** einher. E3 ist dort nicht prüfbar.
- ⭐ **Der Bruch selbst ist messbar, als Fakt:** Das rollierende 5-J-Beta Gold ~ Realzins lag 2012 bei **−0,38**, 2018 bei −0,20, 01/2024 bei **0,00** und liegt heute bei **+0,20**. Gold steigt heute *mit* dem Realzins, und genau das meint die These *Vertrauen statt Zins*.
- ⚠️ **Technische Grenze:** Ein rollierender Rest „lernt“ einen neuen Zusammenhang nach einigen Jahren mit und verliert damit das Signal. Deshalb taugt das **Beta** als Anzeige, der Rest nicht.
- **Auskunft Euro heute:** Gold 3.732 €/oz (52 W +4,3 %); HICP J/J 3,2 % (08/2026); €STR 2,44 %; **Sparer-Realzins −0,8 Pp**.

**2. Inventur mit einheitlichem Maßstab** (Euro, log-Ertrag, nach Kosten; Kurse bis 20.09.2026):

| Regel | Bilanz in Euro je Einheit | über H1 Inflation | Beleg gegen Zufall |
|---|---|---|---|
| A0 alle Coins der Watchlist-Zellen, 12 M | **−56 %** je 12 M | 5 % der Stichtage | – (das ist der Markt) |
| A1 oberes Fünftel, 12 M halten | **−49 %** | 5 % | Rang **0,94**: besser als Zufall (−57 %), aber nicht belegt |
| A2 dasselbe + Führung X2 (Rest auf €STR) | **−12 %** | 25 % | – |
| A9 unteres Fünftel (B4) | **−67 %** | 0 % | Rang **0,000**: schlechter als Zufall (reproduziert §43) |
| Regel 3 Momentum, 30 T | −9 % je Einstieg | 34 % | §37: trägt nicht / schadet |
| Regel 4 ruhiger Boden, 30 T | −10 % | 29 % | §40: schadet |
| Regel 6 Gebühren-Wachstum, 30 T | −10 % | 32 % | §46: schadet |
| Regel 7 Stablecoins je Kette, 30 T | −10 % | 31 % | §46: trägt nicht |
| **Hürden** (01/2024 bis 09/2026) | H1 Inflation +7,8 % · H2 €STR +7,4 % · **BTC halten +74 %** (log +55,6) | | |

Zur Einordnung:
- A1 und A2 sind **Varianten** von Regel 1 und 2 (Marktwert- statt Umsatz-Klassen, Wert ohne F9). Sie widerlegen die Zahlen in §21 nicht (R-R11).
- **Gegenprobe Rechenweg:** 3 × 200 von 200 Einstiegen gleich dem gespeicherten `ex`.
- Regel 5 (Dominanz) hat Einstiege nur für 2023 gespeichert. Regel 8 (Listings) misst 7 T. Beide stehen nur mit ihrem Urteil in der Tabelle (§44: nicht entscheidbar; §38: trägt nicht / schadet).

**3. Ist der Maßstab richtig?**
- **Fachlich: ja, aber unvollständig.**
  - Inflation, Zins und BTC in Euro und nach Kosten sind die richtigen Hürden für die **Bilanz**.
  - Eine Hürde allein **belegt** aber keine Auswahlfähigkeit. In einem steigenden Markt schlägt sie auch der Zufall, in einem fallenden scheitert jede Auswahl daran.
  - ⇒ **Maßstab Fassung 2:**
    - (a) **Beleg** = besser als eine gleich große Zufallsauswahl aus demselben Universum (Rang);
    - (b) **Bilanz** = H1, H2 und H3 als Fakt.
  - *gewinnbringend* braucht (b) über H1. *Lohnt als Auswahl* braucht (a) **und** (b) über H3.
- **Technisch: an der Grenze.** 12 M ab 2024 ergeben nur **20 überlappende Fenster**, das sind rund 1,7 unabhängige Jahre. Die Bilanz über 12 M ist damit ein **Fakt**, kein Nachweis. Belegen lässt sich nur der Querschnitt (gegen Zufall am selben Stichtag).
- **Und der Maßstab ist nicht der Engpass:** Alle Regeln liegen deutlich unter H1: die 12-M-Regeln um 16 bis 113 log-Pp, die 30-T-Regeln um 9 bis 11 Pp je Einstieg. Ob H1, H2 oder H3 gilt, ändert **kein** Urteil.

**4. Was die Prüfung über die These H-SEL-B sagt:**
- Das Universum hat je 12 M **−56 %** in Euro verloren, während BTC stieg. Eine Auswahl müsste also rund **60 Pp über Zufall** liegen, um nur die Inflation zu schlagen.
- Die beste geprüfte Auswahl (A1) liegt **+8 Pp** über Zufall, und auch das ist nicht belegt.
- ⇒ **Mit den geprüften Regeln ist H-SEL-B nicht erfüllt, und der Abstand ist keine Frage der Feinjustierung.**
- Gemessen **wirkt** etwas anderes: die **Führung** (X2 verkleinert den Verlust von −49 auf −12 %) und der **Abbau** (B4: das untere Fünftel ist sicher schlechter als Zufall).

**5. Umdenken: Vorschlag zur Abstimmung**

| # | Ansatz | Begründung |
|---|---|---|
| U-A | **Altcoins: Schutz statt Auswahl.** Das System leistet bei Altcoins die **Führung** (B1, B3, B4, X2), keine Kaufempfehlung je Coin | gemessen trägt nur das; deckt sich mit E-102 |
| U-B | **Anteil statt Auswahl.** Die größte Stellgröße ist, *wie viel* in Altcoins, BTC oder Zinsgeld liegt, nicht *welcher* Coin. Das System zeigt den Anteil mit der Hürden-Bilanz als **Fakt** | −56 % (Altcoins) gegen +6 % (BTC, je 12 M) ist der größte Unterschied der ganzen Messreihe |
| U-C | **H-SEL-B Fassung 2: Ausschluss statt Treffer.** Zuerst **S2 Angebot** (hohe Token-Inflation und Unlocks *meiden*). Das ist der plausibelste ungeprüfte Grund für den Verfall ab 2024 und passt zu U-A | „wer verliert sicher“ ist ab 2024 messbar (B4); „wer gewinnt“ bisher nicht |
| – | Maßstab **Fassung 2** (Beleg gegen Zufall + Bilanz in Euro) gilt für jede künftige Spot-Regel | §51.10 Punkt 3 |

⚠️ Das ist **eine Systemfrage, keine Anlageempfehlung**. Welcher Anteil wofür, entscheidet der Nutzer; das System liefert die gemessene Bilanz.

## 52. Voranalyse: Auswahl und Schutz je REGIME (14.10.2026; `p52_regime_voranalyse.py` → `.txt`)

**Nutzer 14.10.:**
- *„JA, können wir so versuchen, bin mir aber nicht sicher, ob wir hier zu grob werden.“*
- *„Umkehrschluss: Wie sollen wir uns statt Gewinner zu finden vor schlechten Assets schützen, das ist im Umkehrschluss auch nicht möglich. Siehe QNT, war über Jahre tot.“*
- *„Mein Hinweis geht in die Regime-Richtung für beides. Du redest von Ausstieg, das ist schon klar.“*

**Frage:** Kippt die Ordnung der Watchlist (Wert ohne F9, Marktwert-Zellen) mit dem Regime? Wenn ja, wären weder Auswahl (oberes Fünftel) noch Schutz (unteres Fünftel) regime-unabhängig.

**Messung:**
- Größe: 12-M-Dollar-Ertrag als log, Abstand Fünftel minus eigene Zelle.
- Nullwelt: beständige Zufallszahl je Coin, 500 Ziehungen.
- Regime nur aus zum Stichtag **bekannten** Größen: Epoche, BTC über/unter 200-T-Schnitt, BTC 90 T steigend/fallend.
- Stichtage 2019–2025, 81 Monate. ⚠️ Das ist eine **Voranalyse** mit vielen Zellen: Belastbar ist nur das **Muster**, nicht die einzelne Zelle.

| Regime | Monate | oberes Fünftel − Zelle | Rang | unteres Fünftel − Zelle | Rang |
|---|---|---|---|---|---|
| alle | 81 | **+13,2** | 0,996 | **−20,9** | 0,000 |
| E1 (bis 2020) | 24 | +5,2 | 0,64 | −6,2 | 0,35 |
| E2 (2021–23) | 37 | +13,4 | 0,998 | −20,5 | 0,000 |
| E3 (ab 2024) | 20 | +17,3 | 0,990 | −29,7 | 0,000 |
| BTC über 200 T | 51 | +12,3 | 0,992 | −19,2 | 0,000 |
| BTC unter 200 T | 30 | +15,0 | 1,000 | −23,9 | 0,000 |
| BTC 90 T fällt / steigt | 31 / 50 | +13,9 / +12,8 | 0,994 / 0,998 | −21,2 / −20,8 | 0,000 / 0,000 |
| E1+E2 & BTC über 200 T (Bullenphasen) | 34 | +8,2 | 0,90 | −12,5 | 0,020 |

**Was das sagt:**
- **Die Ordnung kippt mit dem Regime nicht.** Oben schlägt die typische Münze ihre Zelle, unten verliert sie, und zwar in steigenden **und** fallenden BTC-Phasen, in E2 **und** E3. Nur E1 ist zu dünn (24 Monate, breites Band). In den Bullenphasen E1+E2 ist der Effekt **schwächer**, aber gleichgerichtet.
- ⇒ **Der Umkehrschluss gilt so nicht:** Schutz vor den Schwachen ist **gemessen** möglich, in jedem Regime mit genug Daten. QNT ist ein **Einzelfall gegen die Statistik**: Es lag 2021–2023 im unteren Fünftel und schlug 2022 BTC (12 M ab 06/2022 ×1,73 gegen BTC ×0,89). Fälle dieser Art gibt es, im Mittel verliert das untere Fünftel trotzdem sicher.
- ⭐ **Wo der Nutzer recht hat:** Das Regime bestimmt das **Niveau** aller Altcoins, und keine Ordnung entkommt ihm. In E3 gewinnt das obere Fünftel +17 Pp gegen die Zelle, liegt aber absolut bei **−49 %** (§51.10), weil die ganze Zelle fällt. **Ordnung = welche, Regime = wie viel.**
- ⚠️ **Die technische Feinheit hinter dem „zu grob“:**
  - In log (die typische Münze) ist das obere Fünftel klar besser (Rang 0,99).
  - Im gleichgewichteten **Korb** (einfacher Mittelwert, also das, was ein Halter bekommt) nur Rang 0,94 (§51.10).
  - Der Grund ist die **Schiefe**: Die wenigen extremen Gewinner liegen über alle Fünftel verstreut. Die Ordnung misst **Fortbestand**, nicht **Ausbruch**; das passt zu dem, was die Altcoin-Watchlist schon gezeigt hat (*findet Ausbrüche nicht*).
- **Grenze für das Regime selbst:** Vorab erkennbar ist es nicht belegt (Befund 2.599: Die wirksame Stichprobe ist die Zahl der Regimewechsel). Das *Wie viel* bleibt deshalb **Fakt-Anzeige** (U-B), kein Auslöser.

**Folge für U-A bis U-C** (Vorschlag):
- **U-A** (Schutz) ist bestätigt, und zwar regime-unabhängig, nicht nur im Ausstieg: Die Ordnung (B4) sagt *wer*.
- **U-B** wird präziser: **Regime × Ordnung.** Das Regime ist Anzeige für *wie viel*, die Ordnung für *welche*.
- **U-C** (S2 Angebot) bleibt der nächste Kandidat, jetzt mit Prüfung je Regime.
- **Neu:** Gewinner (Ausbruch, Schiefe) brauchen ein **eigenes** Merkmal. Fortbestand liefert sie nicht.
- Vor einem Bau: Messplan *Ordnung × Regime* vorab mit **beiden** Zielgrößen (log = typische Münze, einfacher Korb = Halterbilanz) und Bonferroni über die Regimezellen.

### 52.1 Messplan *Ordnung × Regime* Fassung 1 — VORAB festgelegt (15.10.2026, Nutzer: *„ja machen wir so“*)

**Frage:** Trennt die Ordnung der Watchlist (Wert ohne F9 in Marktwert-Zellen, = B4) in **jedem** Regime? Zweiseitig: Wirkt sie (oben besser, unten schlechter), kehrt sie sich um, oder ist es nicht entscheidbar?

**Daten:** `data/_spot/b4_vormessung.csv` (Messbasis Desktop). Monatsstichtage 2019-01 bis 2025-09, 12-M-Dollar-Ertrag, eingestellte Coins enthalten. Es ist dieselbe Basis wie §43 und §52.

**Prüfungen** (2 Auswahlen × 2 Zielgrößen × 6 Regimezellen = **24**):

| Achse | Werte |
|---|---|
| Auswahl | oberes Fünftel (p > 0,8) · unteres Fünftel (p ≤ 0,2), je gegen die **eigene Zelle** (Stichtag × Klasse) |
| Zielgröße | **Z1 typische Münze** = mittlerer log-Ertrag · **Z2 Halter-Korb** = log des gleichgewichteten einfachen Mittels |
| Regime (zum Stichtag bekannt) | BTC über / unter 200-T-Schnitt · BTC 90 T steigt / fällt · Epoche E2 / E3. E1 nur Auskunft (24 Monate) |

- **Nullwelt:** beständige Zufallszahl je Coin, Fünftel je Zelle (wie §43), **2.000** Ziehungen; p je Seite nach der Stufung.
- **Urteil je Prüfung:** Bonferroni über 24, je Seite 0,025/24 = **0,00104**.
  - *trägt* in der erwarteten Richtung (oben > Zelle, unten < Zelle);
  - *kehrt um* in der Gegenrichtung;
  - sonst *nicht entscheidbar*.
- **Kippt die Ordnung** (These des Nutzers), heißt das: in mindestens einer Regimezelle *kehrt um*, oder der Unterschied zwischen den Zellen eines Regimepaars (Interaktion) liegt außerhalb der Nullwelt. Die Interaktion ist eine Auskunft, zweiseitig, Schwelle 0,025/6 je Seite.
- **Auskunft Niveau:** mittlerer Zellertrag je Regime in Dollar und gegen BTC (*Regime = wie viel*).
- **Selbsttest:**
  - (a) 200 Zufallsmerkmale mit **Trägheit wie der echte Wert**: AR(1) je Coin über die Monate, ρ gemessen aus dem echten p9. Die Nullwelt bleibt die beständige. Das ist nicht zirkulär, weil die Merkmale sich bewegen und die Nullwelt nicht (R-R14). Soll nach der Stufung bei 0,025 je Seite sowie über Bonferroni.
  - (b) Pflanzung y + β·sd·z(Merkmal) als Auflösungskurve, je Z1 und Z2.
- **Gegenprobe:** eigener Rechenweg, eine Schleife je Zelle, für alle 24 Abstände.

⚠️ **Ehrlich zur Reihenfolge:** Die Voranalyse §52 (Z1, 500 Ziehungen) lief **vor** diesem Plan; sie gilt als Stufe 1. Gegen Anpassung an das Gesehene:
- Die Regimezellen sind **genau** die aus §52, keine neue Auswahl.
- Z2 kommt neu hinzu (aus §51.10 begründet).
- Die Schwelle ist strenger (Bonferroni 24 statt Einzelrang).

**Folge vorab:**
- *Trägt* die Ordnung in allen Regimezellen: U-A (Schutz durch B4) gilt regime-unabhängig, das Regime bleibt Anzeige für *wie viel*.
- *Kehrt* sie in einer Zelle *um*: Die Ordnung bekommt einen Regimeschalter, aber nur, wenn das Regime vorab erkennbar ist (sonst Auskunft).
- *Trägt* nur Z1, nicht Z2: Die Ordnung ist **Schutz** (Verluste meiden), keine **Rendite**-Auswahl.

### 52.2 Ergebnis *Ordnung × Regime* (15.10.2026; `p52_messung.py`, `p52_gegenprobe.py` → `.txt`)

**Kurz:**
- **Die Ordnung kehrt in keinem Regime um** (0 von 24), und **kein** Regimepaar verändert sie (Interaktion 0 von 12).
- **Belegt** ist der **Schutz**: Das untere Fünftel ist bei der typischen Münze (Z1) in **4 von 6** Regimezellen sicher schlechter als Zufall.
- Die übrigen 20 Prüfungen haben **alle dasselbe Vorzeichen**, verfehlen aber die strenge Schwelle (Bonferroni 0,00104).

| Auswahl · Ziel | über 200 T | unter 200 T | 90 T steigt | 90 T fällt | E2 | E3 |
|---|---|---|---|---|---|---|
| oben · Z1 typische Münze | +12,3 (0,009) | +15,0 (0,002) | +12,8 (0,006) | +13,9 (0,003) | +13,4 (0,002) | +17,3 (0,007) |
| oben · Z2 Halter-Korb | +6,4 (0,058) | +6,4 (0,040) | +5,9 (0,062) | +7,2 (0,030) | +7,4 (0,040) | +13,4 (0,063) |
| unten · Z1 | **−19,2 trägt** | −23,9 (0,002) | **−20,8 trägt** | −21,2 (0,003) | **−20,5 trägt** | **−29,7 trägt** |
| unten · Z2 | −22,1 (0,005) | −20,4 (0,003) | −23,7 (0,002) | −17,8 (0,010) | −15,7 (0,011) | −33,8 (0,002) |

Werte in log-Pp gegen die eigene Zelle (in Klammern p der erwarteten Seite). *trägt* = p ≤ 0,00104.

**Prüfungen der Anlage:**
- **Selbsttest (a):** 200 AR(1)-Merkmale mit der Trägheit des echten Werts (ρ 0,961) ergaben **3 Fehlalarme von 4.800** über Bonferroni (Soll 9,6) und 102 bei 0,025 (Soll 240). Die beständige Nullwelt ist eher **vorsichtig**. Bestanden.
- **Selbsttest (b), Auflösung:**
  - Z1 wird ab etwa **±32 Pp** sicher gefunden (80–100 %);
  - Effekte von ±15–20 Pp werden nur zu 13–50 % gefunden;
  - Z2 im E3 löst schlechter auf (27 % bei +24 Pp).
  - ⇒ Die *nicht entscheidbaren* Zellen liegen **an der Auflösungsgrenze**, nicht bei null.
- **Gegenprobe** (Schleife je Zelle, Regime neu aus den BTC-Kursen): **28 von 28** Abständen gleich.

**Niveau** (Auskunft, *Regime = wie viel*; mittlerer 12-M-Ertrag der Watchlist-Zelle gegen BTC, Dollar):
- BTC über 200 T: **+125 % gegen +74 %**
- BTC unter 200 T: +38 % gegen +55 %
- E2: +18 % gegen +40 %
- **E3: −35 % gegen +24 %**

⇒ Altcoins schlugen BTC nur in den frühen Aufwärtsphasen. Ab 2024 liegen sie in **jedem** BTC-Zustand darunter.

**Was das für die Nutzerfrage heißt** (*„vor schlechten Assets schützen ist im Umkehrschluss auch nicht möglich, Regime für beides“*):
1. **Schutz ist möglich und regime-unabhängig belegt** (B4, unteres Fünftel). Es ist die einzige Aussage dieser Familie, die die strenge Schwelle besteht.
2. **Die Auswahl der Besten zeigt in jedem Regime dieselbe Richtung, ist aber nicht belegt.** Im Halter-Korb ist sie halb so groß (Schiefe: Ausbrüche liegen überall).
3. **Das Regime ändert die Ordnung nicht, aber das Niveau stark.** Die Frage *wie viel Altcoins* ist wichtiger als *welche*, und sie ist vorab nicht belegbar (2.599). Deshalb wird sie als **Fakt** angezeigt (U-B).

**Folge (vorab §52.1):**
- U-A gilt regime-unabhängig: B4 bleibt, wie es läuft, ein Regimeschalter ist nicht nötig.
- U-B: Das Niveau je Regime wird Fakt-Anzeige.
- Nächster Schritt **U-C S2 Angebot** (Ausschluss), zuerst Datenquellen und Abdeckung.

## 53. U-C S2 Angebot: Datenquellen, Abdeckung und Vorprüfung (15.10.2026)

### 53.1 Datenquellen-Inventar (frei, geprüft 15.10.)

| Quelle | Größe | Zeitraum | Abdeckung | Urteil |
|---|---|---|---|---|
| CoinGecko `market_chart` (eigene `umlaufmenge_cg.db`) | Free Float = Marktwert/Preis, täglich, **sieht Unlocks** (Sprünge gezählt) | **nur 365 T** (ab 2025-09-21); am NB läuft sie täglich fort (Job `externe_reihen`) | **375** Coins mit Kurs, einschließlich 35 eingestellter (BREAK) | ✔ für die Vorprüfung; für *ab 2024* **zu kurz** |
| Coin Metrics Community `SplyCur` | Gesamtausgabe auf dem Ledger | mehrjährig | 139 Assets, davon viele Stablecoins und Wrapper. **Es fehlen** fast alle neuen Token mit Unlocks (SUI, TAO, APT, ARB, OP, TIA, JUP …) | ✘ deckt die These nicht. *Ledger* sieht keine Freigabe vorab geprägter Token |
| DefiLlama `emissions` (Freigabepläne) | Unlock-Kalender | – | – | ✘ **kostenpflichtig** (HTTP 402) |
| Coinpaprika | historische Ticker | nur 1 Jahr frei | – | ✘ wie CoinGecko |
| Freigabepläne als offener Quelltext (DefiLlama-Adapter) | – | – | Repository nicht mehr öffentlich | ✘ |

⇒ **Mit freien Daten ist S2 ab 2024 nicht messbar.** Möglich ist nur ein **Querschnitt im letzten Jahr** (09/2025 bis 09/2026, ein Regime, fallender Markt). Die Reihe wächst am NB täglich; die volle Messung lohnt frühestens ab 10/2027.

### 53.2 Vorprüfung S2 (Stufe 1) — Plan VORAB

- **Merkmal:** Angebotswachstum über 90 T, log(Free Float t / t−90).
- **Stichtage:** Monatserste 01/2026 bis 06/2026 (6). Das Ziel ist der 90-T-log-Ertrag ab t+1 aus `messdaten.db`, gegen die eigene Zelle (Stichtag × Marktwert-Drittel).
- **Auswahl:**
  - oberes Fünftel = **stärkste Verwässerung**; erwartet *schlechter* = Ausschluss trägt;
  - unteres Fünftel = geringste Verwässerung; erwartet *besser*.
  - Zweiseitig geprüft.
- **Nullwelt:** beständige Zufallszahl je Coin, 2.000 Ziehungen (§52.2 geeicht).
- **Weiter zur Messung**, wenn eine Auswahl p ≤ 0,10 hat **und** in mindestens 4 von 6 Stichtagen dasselbe Vorzeichen zeigt. Auch dann erst, wenn die Datenlage reicht (ab 10/2027).
- **Auskunft:** dasselbe für *Sprungtage* (Tage mit Angebot +5 % oder mehr an einem Tag in den 90 T davor).

### 53.3 Ergebnis der Vorprüfung S2 (15.10.2026; `p53_s2_vorpruefung.py` → `.txt`)

**WEITER, und zwar deutlich.** 6 Stichtage (01–06/2026), 2.056 Coin-Stichtage, 357 Coins, Nullwelt 2.000 beständige Ziehungen:

| Auswahl | Abstand 90 T gegen Zelle | p | Vorzeichen je Stichtag |
|---|---|---|---|
| **oberes Fünftel** (Angebot +5,6 % oder mehr in 90 T) | **−7,4 log-Pp** | **0,0005** | **6 von 6** (−4 −14 −11 −2 −6 −8) |
| unteres Fünftel (geringste Verwässerung) | **+6,4 log-Pp** | 0,002 | 6 von 6 (+6 +7 +9 +3 +6 +8) |
| Auskunft: mindestens ein Sprungtag (+5 % an einem Tag) | −2,9 log-Pp | – | – |

**Die drei Fallen geprüft:**
1. **Selbsttest:** 200 AR(1)-Merkmale mit der Trägheit des echten Rangs (ρ 0,76) ergaben 24 Alarme bei 0,05 (Soll 40) und 1 bei 0,0025 (Soll 2). Die Nullwelt ist **vorsichtig**. Bestanden.
2. **Nicht das Alter:** Angebotswachstum und Alter hängen kaum zusammen (Spearman −0,04). Innerhalb jedes Altersdrittels bleibt der Effekt: oben −5,4 / −6,8 / −1,9, unten +8,1 / +6,7 / +8,1.
3. **Nicht die vergangene Kursbewegung** (die Menge ist Marktwert/Preis): Spearman −0,10. Innerhalb jedes Kursdrittels bleibt der Effekt (oben −3,4 / −4,9 / −9,0, unten +5,0 / +3,7 / +10,4) und ist **am stärksten nach Anstiegen**. Das passt zu Verkäufen aus Freigaben in die Stärke hinein.

**Einordnung:**
- ⭐ **Das ist der erste Spot-Befund ab 2024, der in beide Richtungen trennt.** Verwässerung meiden *und* geringe Verwässerung bevorzugen zeigen gleichgerichtet in jedem Monat.
- ⚠️ **Grenze:** **ein** Jahr und **ein** Regime (fallender Markt 2026), überlappende 90-T-Fenster. Ob es im Aufwärtsmarkt gilt, ist offen; genau das war der Einwand des Nutzers. ⇒ **Kein Urteil, keine Regel**, bevor ein zweites Regime in den Daten ist.
- **Datenhaltung:**
  - Der NB schreibt die Reihe täglich fort (Job `externe_reihen`, *INSERT OR REPLACE*, kein Löschen), und zwar **mit** den in der Zwischenzeit eingestellten Coins.
  - Der Desktop holt bei Bedarf 365 T zurück (`hole_umlaufmenge_cg.py`).
  - ⚠️ Der nächste Vollabruf am Desktop muss **vor 09/2027** laufen, sonst reißt die Desktop-Reihe ab.
  - ⚠️ Die NB-Datei ist eine **Betriebskopie** (`_nur_betrieb`). Ob sie für die Messung 10/2027 herangezogen wird, ist dann zu entscheiden (Regel *Betriebskopie ist keine Messbasis*).

**Vorschlag:**
1. **Volle Messung S2 ab 10/2027**, mit dann zwei Jahren und einem Regimewechsel, so es einen gibt; dieselbe Form wie hier, Bonferroni über die Regimezellen.
2. **Bis dahin als Fakt** (nicht als Auslöser): *Verwässerung 90 T* je Watchlist- und Bestandscoin im Mouseover von Bestand und B4. Am NB ist das ab etwa 12/2026 möglich (90 T NB-Historie). Das wäre ein Paket mit Voranalyse und Ja.
3. **Desktop-Vollabruf** der Umlaufmenge vor 09/2027 in die NB-Kontrollen bzw. den Plan aufnehmen.

## 54. Voranalyse P22: Verwässerung als Fakt in Mail und Statusseite (15.10.2026; `p54_verwaesserung_voranalyse.py` → `.txt`)

**Nutzer 15.10.:**
- *„Ok, zuerst: Was wollen wir mit der Verwässerung erreichen?“*
- *„Die GUI nutze ich nur zur Wartung … Der Rest kommt alles per eMail.“*
- *„Ja, Voranalyse vorbereiten, prüfen und gegenprüfen.“*

**Ziel:** Die Verwässerung (Umlaufmenge der letzten 90 T) soll den Nutzer **dort** erreichen, wo er entscheidet: in den Mails, die ohnehin eine Handlung tragen (B4 Abbau, B1 Mitnahme, B3 Verkaufsanlass), und auf der Statusseite. Sie ist **Fakt**, kein Auslöser, keine eigene Mail und keine Begründung (Regel 4).

### 54.1 Prüfen: Gilt der Befund in der BETRIEBSFORM?

§53.3 war im Universum *alle Coins mit Mengenreihe* und in Marktwert-Dritteln gemessen. Im Betrieb rechnet B4 mit **seinem** Universum (Binance-Spot, ≥ 400 Kerzen, ≥ 30 T Umsatz, ohne Sonderwerte) und **seinen** Klassen (H ≤ 30, M ≤ 100, S Rest). Gerechnet mit **demselben Code** (`agent.spot_abbau.Wert`, Lesegrenze `_asof`):

| Form | stärkstes Fünftel | geringstes Fünftel |
|---|---|---|
| §53.3: alle Coins, Drittel | −7,4 (p 0,0005; 6/6 Monate) | +6,4 (p 0,002; 6/6) |
| B4-Universum, Drittel | −5,8 | +4,8 |
| **B4-Universum, B4-Klassen (Betrieb)** | **−3,8 (p 0,055)**; je Monat −12 −13 −4 **+3 +1 +2** | **+5,8 (p 0,015)**; je Monat +7 +6 +8 0 +4 +10 |

- ⚠️ **In der Betriebsform ist der Ausschluss nicht belegt** und kippt in den letzten drei Monaten leicht. Belegt bleibt die günstige Seite: Geringe Verwässerung lag besser.
- Der Unterschied kommt **zu etwa gleichen Teilen** aus dem Universum (B4 lässt junge, illiquide und Nicht-Binance-Coins weg; −7,4 → −5,8) und aus den Klassen (die kleine H-Klasse mit 30 Coins; −5,8 → −3,8).
- **Die Richtung ist in jeder Form gleich, die Größe hängt an der Zuschneidung.** ⇒ Das trägt einen **Fakt**, kein Gewicht.
- **Unabhängig von B4:** Verwässerung und B4-Wert hängen nicht zusammen (Spearman −0,01). Im B4-unteren Fünftel liegen 24 % des stärksten Verwässerungsfünftels (Zufall 20 %). Wo beides zusammenkommt, lag der Coin **−8,0 log-Pp** unter der Klasse (n 86), sonst −3,2 (Auskunft, kleine Zahl).
- **Gegenprüfung:** zweiter Rechenweg (Schleife je Zelle) **gleich** dem vektoriellen.

### 54.2 Abdeckung

| Liste | Coins | mit Mengenreihe | ohne |
|---|---|---|---|
| Watchlist-Grundliste (Krypto) | 46 | **31** | AIOZ, AKT, ASTER, BIO, BRETT, CANTON, CAT, EURCV, GRIFFAIN, **HYPE**, KAS, MON, SUPRA, VSN, **XDC** |
| B4-Erstliste 14.10. | 8 | 6 | **HYPE, XDC** (nicht auf Binance-Spot) |

- Heute (Desktop-Reihe bis 20.09.): TAO **+18,2 %**, MORPHO +8,0 %, PLUME +7,1 %, KAIA +2,7 %, SUI +1,7 %, QNT 0,0 %.
- ⚠️ Ein Drittel der Watchlist hat **keine** Mengenreihe. Die Reihe kennt nur Coins der Binance-Messmenge. Für Coins außerhalb (HYPE, XDC, KAS …) müsste der Tagesjob sie neu aufnehmen. Die CoinGecko-ID steht in der Watchlist, 365 T sind frei abrufbar.

### 54.3 Datenlage am NB

- Die NB-Reihe beginnt am **08.09.2026** (USB 22.09., 14 T) und wird täglich fortgeschrieben. 90 T liegen ab **07.12.2026** vor; der erste B4-Stichtag mit Verwässerung wäre der **01.01.2027**.
- **Ergänzung möglich:** Die Desktop-Reihe 21.09.2025 bis 07.09.2026 (132.145 Zeilen) per USB in die NB-Datei *einfügen* (nur Tage **vor** dem NB-Beginn, keine Überschreibung, Marke `_nur_betrieb` bleibt). Dann gibt es den Wert **sofort**, schon am B4-Stichtag 01.11.
- Beide Wege sind dieselbe Größe: Der Vollabruf nimmt Marktwert/Preis, der Tagesjob `circulating_supply`; an 119 Symbolen gemessen ist die Median-Abweichung 0,000 % (Befund im Docstring `hole_umlaufmenge_cg.taeglich`).

### 54.4 Nebenfund

Die NB-Diagnose meldet `umlaufmenge_cg.db` unter *messbasen* als **„nicht lesbar: no such column: behalte_tage“**. Ursache: `extract_notebook_diagnose.py` (Z. 3083) liest die Marke `_nur_betrieb` mit den Spalten der `messdaten`-Marke. Die Umlauf-Marke hat aber `hinweis, tage, gebaut_am`. Die Datei ist in Ordnung, die **Diagnose** ist falsch. Das wird im Paket mit behoben.

### 54.5 Bauumfang P22 (Vorschlag)

| # | Teil | Inhalt |
|---|---|---|
| V1 | B4-Lauf | je Stichtag die Verwässerung 90 T für das B4-Universum, Fünftel je B4-Klasse. Je Bestandscoin in `abbau_fuenftel` (neue Spalten `verw90`, `verw_fuenftel`). Die Regel B4 selbst bleibt **unverändert** (die Suite wacht: Teil 0 bitgleich) |
| V2 | B4-Mail | Abschnitt *Je Coin*: „Verwässerung 90 T +x % (stärkstes Fünftel)“. Dazu im Kontext **ein** Satz zur Messlage: *Fakt, nicht Teil der Regel; 2026 lag das geringste Fünftel +5,8 Pp besser (p 0,015), das stärkste −3,8 Pp (nicht belegt); ein Jahr, ein Regime* |
| V3 | B1- und B3-Mail | dieselbe Zeile aus dem letzten B4-Stichtag, wenn vorhanden |
| V4 | Statusseite | in der B4-Karte: Bestandscoins im stärksten Fünftel, mit Wert und Stichtag |
| V5 | Diagnose | Nebenfund 54.4 beheben. Neu im Teilexport: Verwässerung je Bestandscoin |
| V6 | Prüfstand und Suite | `p22_pruefstand.py` gegen eine Wegwerf-Ablage (Mail-Text, Spalten, B4 bitgleich), Suite-Paket `Verwaesserung`, NB-Kontrolle K-VW-1 |
| (V7) | Abdeckung außerhalb Binance | HYPE, XDC, KAS … in den Tagesjob aufnehmen (CoinGecko-ID aus der Watchlist, 365 T Erstabruf). **Vorschlag: als P22b danach**, weil es den Abrufjob ändert |
| (V8) | NB-Ergänzung | USB-Einfügung der Desktop-Reihe (54.3), gebündelt mit dem Pull |

**Zur Entscheidung:**
1. Umfang V1–V6 so?
2. V7 jetzt mit oder als P22b danach (Vorschlag: danach)?
3. NB: USB-Ergänzung (Wert ab 01.11.; Vorschlag) oder warten (Wert ab 01.01.2027)?

### 54.6 P22 gebaut (15.10.2026; Prüfstand `p22_pruefstand.py` 9/9, Suite-Paket `Verwaesserung` 6/6)

Nutzer 15.10.: *„Ja, hätte gerne immer die Verwässerung auch beim Kauf … P22 bauen, prüfen und gegenprüfen.“*

**Gebaut:**

| Teil | Ort | Wirkung |
|---|---|---|
| Modul | `agent/verwaesserung.py` | Wert 90 T (log, B4-Lesegrenze), Fünftel je B4-Klasse, Faktenzeile, Messlage-Satz, Statusliste |
| B4-Lauf | `spot_abbau.lauf` | schreibt am Stichtag `verw_universum` und `verw_grenzen` (eigene Tabellen); scheitert P22, läuft B4 **unverändert** weiter (Protokoll) |
| B4-Mail | Abschnitt *Je Coin* + Kontext | „Verwässerung 90 T +x % (Fünftel)“ und der Messlage-Satz |
| B1- und B3-Mail | Kontext | Wert heute, eingeordnet an den Grenzen des letzten Stichtags, + Messlage |
| **REGEL0-Signalmail** („beim Kauf“) | Einschätzung + Technik, Text und HTML | dieselbe Zeile; ein scheiternder Lieferant hält die Mail nicht auf |
| Statusseite | B4-Karte | Bestandscoins im stärksten Fünftel |
| Teilexport | Abschnitt SPOT-ABBAU | Verwässerung je Bestandscoin |
| Diagnose | `_messbasen` | Nebenfund §54.4 behoben, **dazu ein zweiter Fehler an derselben Stelle**: Die Datumsabfrage suchte die Tabelle `splycur`, die Datei hat `umlaufmenge` |

- *„Beim Kauf“*: Eine Spot-Kaufmail gibt es nicht (Einstieg je Asset ab 2024 nicht belegt, E-102). Kauf-Mails sind heute die REGEL0-Signale. Jede künftige Kaufmail nutzt `verwaesserung.mailteil`.

**Prüfstand** (Wegwerf-Ablage auf D:, NB-Lage nachgestellt, Stichtag 01.09.2026):
- **V1** B4 **bitgleich** mit und ohne P22, auch wenn P22 scheitert.
- **V2** Universum (339), Klassen, Wert und Fünftel **unabhängig nachgerechnet**. ⚠️ Der erste Bezug war rot, weil er Bindungen willkürlich brach. Viele Coins haben exakt 0 % (feste Menge); der Mittelrang folgt der Messung. Das war ein Fehler im Bezug, nicht im Modul.
- **V3–V5** Mails: mit Zeile, ohne Zeile bitgleich.
- **V6** `fakt` unabhängig gerechnet (TAO +18,2 % heute, stärkstes Fünftel H); HYPE ohne Mengenreihe; NB ohne Ergänzung meldet *„noch keine 90 Tage“*.
- **V7** Statusliste.
- **V8** Diagnose lesbar (Mengendatei `betriebskopie`, 14 T, Stand 22.09.).
- **V9** Produktion, Betriebskopie und Mengenreihe unverändert.

**Beobachtet (Auskunft):** Erstliste B4 am 01.09.:
- MORPHO +7,9 % und PLUME +11,1 % liegen im stärksten Fünftel; beide Gründe kommen zusammen.
- TAO stand am 01.09. bei 0,0 % (geringstes Fünftel), am 20.09. bei +18,2 % (stärkstes). Die Menge springt. Deshalb liest die Mail zwischen den Stichtagen den Wert **heute**.

### 54.7 Nutzerfragen 15.10.: künftige Freigabetermine und USB-Ergänzung

**Gibt es eine Quelle mit dem nächsten Ausgabetermin?**
- **Frei: nein.** Die Freigabepläne führen DefiLlama (`emissions`, kostenpflichtig, HTTP 402), Tokenomist (ehemals TokenUnlocks), CryptoRank und Messari, alle kostenpflichtig. CoinGecko und Coinpaprika liefern keine Pläne. Das offene Repository der DefiLlama-Adapter ist nicht mehr öffentlich.
- **Aber messbar aus der eigenen Reihe: der RHYTHMUS der Vergangenheit.**
  - Von 375 Coins mit Mengenreihe haben 275 mindestens einen Sprungtag (+1 % an einem Tag), 169 mindestens drei.
  - **14 haben einen monatlichen Rhythmus** (≥ 70 % der Abstände 26–35 T), zum Beispiel APT (12 Ereignisse, gleicher Kalendertag), ENA, ETHFI, SUI, IQ, SAHARA, ACE, GUN, MOVE, EIGEN.
- **Vorschlag P22c:** In der Mail steht dann zum Beispiel *„Freigaben zuletzt monatlich, zuletzt am 14.09.; bei gleichem Rhythmus wäre die nächste um den 14.10.“*. Das ist ein **Fakt über die Vergangenheit**, kein Kalender und keine Vorhersage. Bei Coins ohne Rhythmus steht nichts. ⚠️ Bei manchen endete der Rhythmus (SUI zuletzt 05/2026), deshalb die Regel „nur, wenn der letzte Abstand im Rhythmus liegt“.

**Was die USB-Ergänzung genau ist:**
- **Keine DB wird ersetzt.**
  - Die NB-Datei `umlaufmenge_cg.db` beginnt am 08.09.2026 und wird dort täglich fortgeschrieben.
  - Die Desktop-Datei hat die Tage **davor** (21.09.2025 bis 07.09.2026).
- **Ablauf:**
  - Eine kleine Datei mit **nur diesen älteren Zeilen** wird gebaut (rund 7 MB) und per USB übertragen.
  - Am NB fügt ein Skript sie **einmal** ein: nur Tage vor dem 08.09., *INSERT OR IGNORE*, vorher eine Sicherung der NB-Datei. Die Marke `_nur_betrieb` und alle NB-Tage bleiben unberührt.
- **Wirkung:** Die Verwässerung gibt es ab dem nächsten Lauf statt ab 12/2026. Der B4-Stichtag 01.11. hätte sie schon.
- **Ohne Ergänzung** kommt der Wert von selbst ab 07.12.2026 (B4: 01.01.2027). Die Mails sagen bis dahin *„noch keine 90 Tage Mengenhistorie“*.

### 54.8 Ergänzung der NB-Mengendatei gebaut (15.10.2026; `p22u_pruefstand.py` 7/7)

Nutzer 15.10.: *„Ja, USB-Ergänzung bauen, P22c danach.“*

**Weg:** Der Stick ist nicht nötig. Die Datei trägt nur öffentliche CoinGecko-Mengen, keine Geheimnisse; deshalb geht sie über den **Google-Drive-Austauschordner** (am NB `G:`). Den USB-Weg gibt es weiter: `python ergaenze_umlauf_nb.py <Pfad>`.

| Schritt | Wo | Was |
|---|---|---|
| 1 | Desktop, **erledigt 15.10.** | `baue_umlauf_ergaenzung.py` → `Claude_Austauschordner/umlauf_ergaenzung.db`: 132.145 Zeilen, 376 Symbole, 21.09.2025 bis 07.09.2026, 7,3 MB, Prüfsumme `6337f910…`; gegengeprüft |
| 2 | NB | Pull (bringt `ergaenze_umlauf_nb.py` und P22) |
| 3 | NB | `python ergaenze_umlauf_nb.py`, **einmal**; ein Neustart ist dafür nicht nötig |

**Was der Einspieler tut** (geprüft am Seiteneffekt):
- Er schreibt nur in eine Datei **mit der Marke `_nur_betrieb`**. An der Desktop-Messbasis (ohne Marke) und an `tradinginfotool.db` **bricht er ab**, die Datei bleibt bitgleich.
- Er prüft die Prüfsumme der Ergänzung; eine beschädigte Datei lehnt er ab.
- Vorher sichert er die Mengendatei per SQLite-Backup, sicher auch bei laufender App: `data/umlaufmenge_cg.vor_ergaenzung_<Zeit>.db`.
- Er fügt in **einer** Transaktion nur Tage **vor** dem ersten NB-Tag ein (*INSERT OR IGNORE*). Die NB-Tage haben danach dieselbe Prüfsumme.
- Den Vermerk schreibt er in `_ergaenzung_eingespielt`. Ein zweiter Lauf fügt 0 Zeilen ein.
- **Wirkung:** TAO am 22.09. hat vorher keine Verwässerung 90 T, nachher +18,2 %.

**Diagnose:** `messbasen → turnover` zeigt jetzt `aelteste_daten` und `ergaenzung`; daran ist der Erfolg ablesbar (K-UE-1).

**Mail-Text bis zum ersten B4-Stichtag nach dem Pull (01.11.):** Wert ja, Einordnung *„ab dem nächsten B4-Stichtag“*. Die Fünftelgrenzen entstehen erst am Stichtag; der Lauf zum 01.10. ist schon vorbei.

## 55. P22c Freigabe-Rhythmus als Fakt (15.10.2026; `p55_rhythmus_voranalyse.py`, `p22c_pruefstand.py` 6/6)

Nutzer 15.10.:
- *„Weiters ist diese nur in die Vergangenheit – gibt es keine Datenquelle, wo das nächste Datum der Ausgabe bekannt ist?“*
- *„P22c danach.“*

**Quelle für künftige Termine:** frei **keine** (§54.7). Die eigene Mengenreihe zeigt aber einen **Rhythmus der Vergangenheit**.

**Regel** (vorab in p55 festgelegt und unverändert eingebaut):
- **Ereignis:** Umlauf ≥ +1 % gegen den Vortag; Ereignistage mit ≤ 3 T Abstand zählen als eines.
- **Rhythmus:** in 365 T ≥ 4 Ereignisse; ≥ 70 % der Abstände im Band (monatlich 26–35, vierteljährlich 80–100, wöchentlich 6–8 T); die letzten zwei Abstände im Band; das letzte Ereignis höchstens Band-Ende + 5 T zurück.
- **Nächster Termin** = letztes Ereignis + Median-Abstand.

**Rückschau ohne Vorgriff** (an jedem Ereignis nur die Daten bis dahin; Treffer = das nächste echte Ereignis liegt ±3 T am abgeleiteten Termin):

| Rhythmus | Fälle | Treffer ±3 T | zum Vergleich: Zufallsdatum |
|---|---|---|---|
| monatlich | 76 | **88 %** | 21 % |
| wöchentlich | 22 | **77 %** | 22 % |
| vierteljährlich | 0 | nicht rückgeprüft | – |

- ⚠️ p55 nannte für wöchentlich 74 % von 23. Der eingebaute Code verlangt mindestens 30 T Reihe; der eine Unterschied ist XUSD (ein Stablecoin) am 22. Datentag. **Die Mail nennt die mit dem eingebauten Code reproduzierte Zahl** (Prüfstand C2).
- **Stand 22.09.:** 9 Coins mit laufendem Rhythmus: ACE, APT (um den 14.), AVA (vierteljährlich), ENA (um den 6.), ETHFI, GUN, IQ, MOVE, SAHARA. Bei 15 Coins ist ein früherer Rhythmus beendet oder unregelmäßig geworden (u. a. ARB, JUP, SUI, EIGEN); bei ihnen steht nichts.

**Gebaut** (`agent/verwaesserung.py`, an die Verwässerung angehängt; überall dort, wo P22 steht):
- Der Satz lautet zum Beispiel: *„Freigaben zuletzt monatlich (12 in 12 Monaten, je etwa +1,4 %), zuletzt am 14.09.2026; bei gleichem Rhythmus die nächste um den 14.10.2026 (rückgeschaut lag ein so abgeleiteter Termin in 88 % von 76 Fällen auf ±3 Tage richtig; Fakt aus der Vergangenheit, kein Kalender)“*.
- Ist der Termin mehr als 3 T vorbei ohne neues Ereignis: *„wäre … fällig gewesen – noch keine sichtbar“*.
- Ohne Rhythmus steht kein Satz.
- Er erscheint in der B4-, B1-, B3- und REGEL0-Mail. Auf der Statusseite und im Teilexport stehen die Bestandscoins mit Rhythmus und nächstem Termin.

**Prüfstand 6/6:**
- C1: Modul = unabhängige Schleife = p55.
- C2: Quoten mit dem Modulcode reproduziert.
- C3: Texte (laufend, überfällig, ohne, nicht rückgeprüft).
- C4: Mails mit und ohne Satz.
- C5: Statusseite.
- C6: Mengenreihe unverändert.

⚠️ **Am NB** wirkt P22c erst mit der Ergänzung (§54.8), denn ein Rhythmus braucht mehrere Monate Mengenreihe.

### 54.9 Weg der Ergänzung: Austauschordner, nicht USB (15.10.2026)

**Nutzer 15.10.:**
- *„Pull, Neustart mache ich, aber prüfen wir: Wie kommen die Daten auf das NB?“*
- *„Ok, das reicht mir, also über den Austauschordner und nicht über USB.“*

**Belegt vom Desktop aus:**
- Der Ordner `Claude_Austauschordner` wird am NB synchronisiert. Die NB-Diagnose schreibt das NB dorthin (`G:`), sie kommt am Desktop (`K:`) an.
- Desktop → NB ist über denselben Ordner schon gelaufen (Messbasis-Paket 02.09., Mengendatei 22.09.).
- Die Pfadsuche (G/K/H/E/F × „My Drive“/„Meine Ablage“) läuft am NB bereits in der Diagnose.

**Nicht vom Desktop belegbar:** dass genau diese Datei am NB vollständig angekommen ist. Deshalb wird das **am Zielgerät** nachgewiesen:
- `python ergaenze_umlauf_nb.py --nur-pruefen` (Trockenlauf, schreibt nichts) nennt Fundort, Größe, Prüfsumme, Marke, ersten NB-Tag und die Zahl der Zeilen, die neu wären. Er endet mit **BEREIT** oder **NICHT bereit**.
- Die NB-Diagnose hat dafür einen neuen Abschnitt **`austausch_eingang.umlauf_ergaenzung`** (vorhanden, Prüfsumme, erster NB-Tag, schon eingespielt, würde einfügen).
- Prüfstand `p22u` 9/9:
  - U8: Trockenlauf bitgleich, erkennt eine beschädigte Datei;
  - U9: die echte Datei im Austauschordner, so wie das NB sie findet.
- **Gegenprobe am Desktop:** Der Trockenlauf meldet *NICHT bereit*, weil die Desktop-Datei keine Marke `_nur_betrieb` trägt, und die Messbasis bleibt bitgleich. So muss es sein: Nur am NB ist das Ziel die Betriebskopie.

**Ablauf am NB:**
1. Pull
2. Neustart
3. `python ergaenze_umlauf_nb.py --nur-pruefen` → BEREIT
4. `python ergaenze_umlauf_nb.py` → IN ORDNUNG
5. Diagnose

## 56. P22b Vorbereitung: Mengenreihe für Coins außerhalb Binance (15.10.2026, Voranalyse noch NICHT gelaufen)

Nutzer 15.10.: *„Ok, bereite alles vor für den nächsten Punkt P22b – alles in das Memory und die Pläne speichern“* (Desktop-Neustart wegen Updates).

**Ziel:** Auch die Coins außerhalb der Binance-Messmenge bekommen eine Umlaufreihe, damit Verwässerung (P22) und Freigabe-Rhythmus (P22c) für sie in den Mails stehen. Heute steht bei ihnen *„keine Mengenreihe“*.

**Fakten, gesammelt am 15.10.** Watchlist-Grundliste ohne Mengenreihe (15 von 46), alle mit CoinGecko-ID in `config.yaml`:

| Symbol | CoinGecko-ID | in `abruf_symbol` |
|---|---|---|
| HYPE | hyperliquid | – (Bestand, B4-Erstliste) |
| XDC | xdce-crowd-sale | – (Bestand, B4-Erstliste) |
| KAS | kaspa | – |
| ASTER | aster-2 | – |
| AIOZ | aioz-network | – |
| AKT | akash-network | – |
| BRETT | based-brett | – |
| CAT | simon-s-cat | – |
| GRIFFAIN | griffain | – |
| SUPRA | supra | – |
| CANTON | canton-network | – |
| MON | monad | – |
| VSN | vision-3 | – |
| BIO | bio-protocol | **verworfen** (Qualitätsprüfung des Vollabrufs) |
| EURCV | societe-generale-forge-eurcv | – (Stablecoin, ausnehmen) |

**Was die Voranalyse klären muss** (vor jedem Bau; Regel *Datenquellen und Abdeckung vor dem Bau*):

1. **Datenquelle und Abdeckung:** Für jede ID 365 T `market_chart` frei abrufen (Marktwert/Preis, wie der Vollabruf). Dieselben drei Auflagen wie `hole_umlaufmenge_cg.py`: Plausibilität, Sprünge zählen, ohne ID ausweisen. Dazu Bündelfaktor und Spitzenfilter, damit es **dieselbe Größe** bleibt.
2. ⚠️⚠️ **Grundgesamtheit (stehende Regel):** Die Mengendatei hat **vier Leser**: `marktrang` (turnover), `spot_abbau` (Marktwert-Klassen H/M/S), `verwaesserung` und `datenfrische`.
   - Neue Symbole können die **B4-Klassen verschieben**: HYPE und XDC fallen heute mangels Umlauf auf die Umsatz-Klasse zurück. Mit Umlauf bekommen sie einen Marktwert-Rang, und andere Coins rücken in der H-Grenze (≤ 30) nach.
   - ⇒ **Messen statt annehmen:** Wie viele Coins wechseln Klasse und Fünftel in B4? Gemessen wird gegen die Wegwerf-Kopie, beide Zustände (mit und ohne), wie `messe_grundgesamtheit.py`.
   - Prüfen, ob `turnover` (marktrang) neue Symbole überhaupt liest oder nur die Messbasis-Symbole.
3. **Wo geschrieben wird:**
   - Am Desktop in die volle Reihe (Vollabruf, Messbasis);
   - am NB über den Tagesjob `externe_reihen` (`hole_umlaufmenge_cg.taeglich` liest `abruf_symbol` mit `urteil='ok'` und `coingecko_id`). ⇒ Neue Zeilen in `abruf_symbol`, die Historie per Ergänzung (§54.8, derselbe Weg über den Austauschordner).
   - ⚠️ Betriebskopie ≠ Messbasis: die Marke `_nur_betrieb` bleibt.
4. **Messlage:** Die Verwässerung ist auf Binance-Coins gemessen (§54.1). Für Coins außerhalb gilt sie *„angewandt, nicht auf ihnen gemessen“*; dieser Vermerk gehört in die Zeile, wie bei B1.
5. **CoinGecko-Grenze:** frei rund 30 Abrufe je Minute. 15 Coins × 1 Abruf sind unkritisch; der Tagesjob bündelt bereits.
6. **Ausnahmen:** Stablecoins (EURCV) ausnehmen; BIO zuerst prüfen, warum es verworfen wurde.

**Ablauf nach dem Neustart:**
1. Voranalyse P22b (Abruf + Abdeckung + Grundgesamtheitsmessung, gegen Kopien);
2. vorlegen;
3. nach dem Ja bauen, prüfen und gegenprüfen;
4. Ergänzung für das NB über den Austauschordner;
5. Kontrolle.

## 57. Voranalyse P22b: Ergebnis (15.10.2026; `p57_p22b_voranalyse.py` → `.txt`)

Nutzer 15.10.: *„Ja, Voranalyse P22b vorbereiten, prüfen und gegenprüfen.“*

**Teil 1 – Binance-Spot:**
- HYPE, ASTER und BIO haben heute ein USDT-Paar (TRADING); die übrigen elf nicht.
- HYPE und BIO stehen schon in der Messbasis (Kurse, als Übernahme).

**Teil 2 – Abruf und Abdeckung** (CoinGecko `market_chart` 365 T, frei; dieselbe Zerlegung wie der Vollabruf, mit Bündelfaktor):
- **13 von 14 brauchbar:** 366 Punkte, außer CANTON 341 und MON 327 (jünger), keine Lücken.
- **BIO erneut verworfen:** 223 Punkte, 143 ohne Wert, also wie beim Vollabruf 21.09. Die CoinGecko-Reihe ist lückenhaft. ⇒ bleibt draußen; die Mail sagt *„keine verlässliche Mengenreihe“*.
- EURCV als Stablecoin ausgenommen.

**Teil 3 – Grundgesamtheit B4** (stehende Regel; Stichtag 01.09.2026, NB-Lage, Prod-Sicherung 15.10. 04:42):

| | Variante A: neue Coins in **derselben** Tabelle | Variante B: **eigene Zusatztabelle** |
|---|---|---|
| Klasse gewechselt | **5**: KAS S→M, XDC S→M und dadurch **drei andere** M→S (1000CHEEMS, BAT, GLM) | 0 (per Bau) |
| B4-Fünftel gewechselt | 3 von 339 (0,9 %), im **Bestand 0**, unteres Fünftel gleich | 0 |
| Verwässerungs-Fünftel gewechselt | 6 | nur die neuen Coins kommen hinzu |
| turnover-Messbasis | **+2 Symbole** (HYPE, ASTER mit Binance-Paar), sobald die Rollen-Kette wieder läuft | unverändert |

- Kandidaten im B4-Universum: HYPE, XDC, KAS, BRETT, SUPRA, BIO. Sie kommen über den Bestand außerhalb Binance hinein und haben heute die **Umsatz-Klasse** als Ersatz.

**Teil 4 – turnover:**
- `live_groesse` = `umschlag_frei`.
- `raenge()` liest **nur** `agent/rollen_lauf.py`, also die Rollen-Kette, angehalten seit 05.10. (E-67). Heute wirkt eine Änderung dort nicht, nach dem Wiedereinschalten schon: Die Messbasis von turnover ist die Symbolliste der Mengendatei.

**Teil 5 – Vorschau** (Verwässerung 90 T bis 15.10.):
- **SUPRA +39,4 %**, CAT −7,3 % (die Menge sinkt), VSN +2,1 %, CANTON +2,0 %, AIOZ +1,5 %, ASTER +1,1 %, AKT +1,1 %, KAS +0,7 %.
- **HYPE, XDC, BRETT, MON, GRIFFAIN 0,0 %**.
- Kein laufender Freigabe-Rhythmus bei den neuen Coins.

**Gegenprobe der 0 %:**
- In der ganzen Reihe zeigen **125 von 373** Binance-Coins (34 %) in 90 T exakt 0 %. Keiner steht das ganze Jahr still; CoinGecko führt also nach, nur in Schüben.
- Wo eine zweite freie Quelle existiert (Coin Metrics, 42 ältere Coins), zeigt CoinGecko 10-mal 0 %, und Coin Metrics sieht bei **keinem** davon Wachstum über 0,5 %. Dort ist 0 % echt.
- ⚠️ Für die neuen Token (HYPE, XDC …) gibt es **keine** zweite freie Quelle. Ihr 0 % ist **nicht gegenprüfbar**.
  - ⇒ **Vorschlag:** Bei genau 0 % heißt die Zeile *„Umlaufmenge laut CoinGecko unverändert“*, nicht *„+0,0 %“*.
  - Rangkorrelation beider Quellen über alle 42: 0,26. Das ist erwartbar schwach, weil es zwei verschiedene Größen sind: Free Float gegen Ledger-Menge.

**Empfehlung: Variante B.**
- **Warum:** B4 ist auf der heutigen Grundgesamtheit gemessen (§43, §54.1). Variante A verschiebt drei **unbeteiligte** Coins in eine andere Klasse und ändert die turnover-Messbasis. Klein, aber genau das, was die Regel *Die Grundgesamtheit ist keine Stellschraube* ausschließt.
- **Bau B:**
  - **Speicher:** In `umlaufmenge_cg.db` kommen zwei eigene Tabellen, `umlaufmenge_zusatz` (symbol, datum, wert) und `abruf_zusatz` (symbol, coingecko_id, urteil). Gelesen werden sie **nur** von `agent/verwaesserung.py` (Wert, Rhythmus) und von der Verwässerungsrechnung im B4-Lauf, nie von den Marktwert-Klassen oder von turnover.
  - **Desktop:** ein Erstabruf (13 Abrufe, rund 3 min wegen der gemessenen Grenze von 5 je Minute).
  - **NB:**
    - Der Tagesjob `externe_reihen` schreibt die Zusatztabelle mit fort (dieselben IDs, ein Bündelabruf).
    - Fehlt einem Zusatz-Coin die Historie, holt der Job sie **einmal** selbst (365 T). Damit sind weder Austauschordner noch USB nötig.
  - **Zeile:** für diese Coins mit dem Vermerk *„angewandt, nicht auf ihnen gemessen“*; bei exakt 0 % *„laut CoinGecko unverändert“*.
  - **Neue Watchlist-Coins:** Wer künftig außerhalb Binance in die Watchlist kommt, wird mit seiner CoinGecko-ID automatisch Zusatz-Coin.
- **Prüfung:**
  - Prüfstand am Seiteneffekt: B4 bitgleich, turnover-Messbasis unverändert, Zusatzwerte unabhängig nachgerechnet, Mailtexte, Tagesjob mit gestelltem Abruf, Erstabruf einmalig.
  - Dazu die Suite und eine NB-Kontrolle.

### 57.1 P22b gebaut, Variante B (15.10.2026; `p22b_pruefstand.py` 8/8, `p22b_gegenprobe.py` 3/3)

Nutzer 15.10.: *„Ja, Variante B bauen, prüfen und gegenprüfen.“*

| Teil | Ort | Wirkung |
|---|---|---|
| Modul | `agent/umlauf_zusatz.py` | Tabellen `umlaufmenge_zusatz` und `abruf_zusatz` in `umlaufmenge_cg.db`. **Kandidaten** = Watchlist-Krypto mit CoinGecko-ID ohne Reihe in `umlaufmenge`, ohne Cash-Äquivalente; auch jeder künftige Coin außerhalb Binance. **Erstabruf** einmal 365 T (Zerlegung und Bündelfaktor wie der Vollabruf); Urteile `ok`, `verworfen` (< 300 Punkte), `stablecoin` (Median der täglichen Kursänderung < 0,2 %); ein Abruffehler ist **kein** Urteil, er wird wiederholt. **Tageswert** täglich in **einem** Bündelabruf (`/coins/markets`) |
| Job | `scheduler/background.py`, Job `externe_reihen` (06:35, NB) | `pflege()` nach dem bestehenden Tagesjob; scheitert nie nach außen; Logzeile *„Umlauf-Zusatz: …“* |
| Verwässerung | `agent/verwaesserung.py` | `alle_reihen` = Hauptreihe ∪ Zusatz (die Hauptreihe hat Vorrang). Zusatz-Coins tragen den Vermerk *„angewandt, nicht auf diesem Coin gemessen – außerhalb der Binance-Messmenge“*; exakt 0 % heißt *„laut CoinGecko unverändert“* |
| B4-Lauf | `agent/spot_abbau.py` | Die Verwässerung wird mit Zusatz gerechnet, die **Klassen weiter nur aus `umlaufmenge`** |
| Diagnose, Teilexport | `umlauf_zusatz` | Urteile, Zeitraum, Liste `ok` |

**Prüfstand 8/8** (gestellter Abruf, NB-Lage):
- Z1 Kandidaten: 14 Coins, ohne EURCV.
- Z2 Menge = Marktwert/Preis exakt (Abweichung 2·10⁻¹⁶); alle Urteile; `umlaufmenge` und Marke bitgleich.
- Z3 Kein zweiter Erstabruf; der Abruffehler wird wiederholt; der Tageswert kommt in einem Abruf und genau einmal je Tag.
  - ⚠️ Erster Lauf: Der Tageswert-Weg war gar nicht durchlaufen, denn der Erstabruf liefert den heutigen Tag mit. Jetzt am Folgetag geprüft.
- Z4 **B4 bitgleich** mit und ohne Zusatz (Fünftel, Lauf, Klassen). HYPE, XDC, KAS, BRETT und SUPRA bekommen eine Verwässerung.
- Z5 **turnover-Messbasis bitgleich**.
- Z6 `fakt` unabhängig gerechnet, beide Texte.
- Z7 **Pfad:** Der echte Codeabschnitt aus dem Job läuft und füllt die Tabelle.
  - Beim Bau fiel dabei auf: Im Scheduler gab es `get_watchlist` nicht; der Aufruf wäre still mit Warnung gescheitert. Korrigiert, bevor es lief.
- Z8 `stand`, Produktion unverändert.

**Gegenprobe mit echten CoinGecko-Daten** (Modul gegen den eigenen Abrufweg der Voranalyse): SUPRA +39,3 gegen +39,4 %, KAS +0,7 gegen +0,7 %, HYPE 0 gegen 0 %, also 3/3.

**Suite:**
- Das Paket `Verwaesserung` hat 13 Prüfungen, darunter neu: Die B4-Klassen und `marktrang` lesen die Zusatztabelle nie.
- Eine ältere Prüfung suchte den alten Aufruf und wurde auf die neue Form nachgezogen. Die Wache hat also gegriffen.

**Am NB:**
- Pull und Neustart. Beim nächsten Lauf von `externe_reihen` (06:35) holt der Job die 14 Coins selbst; etwa 3 min, wegen der gemessenen Grenze von 5 Abrufen je Minute.
- Kein Austauschordner, kein USB.
- Kontrolle **K-UZ-1**.

## 58. Spot-Mails: „verkaufen oder in EURCV tauschen“ (17.10.2026)

**Nutzer 17.10.:** *„ich swappe oft in Stable EURCV, da der Verlust in Ö erst bei Verkauf in Fiat realisiert wird“* · *„ja zu deinem Vorschlag zum Verkauf“*.

| Mail | vorher | jetzt |
|---|---|---|
| **B1** Mitnahme ×3 | Betreff *Spot: Hälfte von X verkaufen*; *die HÄLFTE verkaufen – heute* | Betreff *Spot: Hälfte von X verkaufen oder in EURCV tauschen*; *die HÄLFTE verkaufen oder in EURCV tauschen – heute*, dazu der Satz *„Ob in Euro (Fiat) oder in den Stablecoin EURCV, ist deine Wahl – gemessen ist der Ausstieg aus dem Coin.“* |
| **B3** Upbit | *Spot: X verkaufen (Upbit-Listing)*; *die GANZE Position verkaufen* | *Spot: X verkaufen oder in EURCV tauschen (Upbit-Listing)*; *… verkaufen oder in EURCV tauschen*, derselbe Satz |
| **B4** Abbau | *verkaufe zuerst: …* | *verkaufe oder tausche in EURCV zuerst: …* |
| gestakt | *wie Spot verkaufbar* | *wie Spot verkauf- und tauschbar* |

- Die **Regeln** sind unverändert. Gemessen ist der Ausstieg aus dem Coin in Dollar; ob der Erlös in Fiat oder in EURCV landet, ändert die Messung nicht. Eine steuerliche Aussage machen die Mails nicht.
- **Geprüft:** Prüfstände P14 10/10, P16 12/12, P18 13/13 neu gelaufen (P14 liest den Betreff – an den neuen Wortlaut angepasst); Suite SpotMitnahme 9, SpotUpbit 8, SpotAbbau 11, Mailabschnitte, Lesbar grün.
- **Am NB:** wirkt mit dem nächsten Pull. Kontrolle **K-SP-5** (nächste Spot-Mail mit neuem Wortlaut, Ereignis).

## 59. Voranalyse O47: Season-Ampel Fassung 2, Holdout 2017/18 (18.10.2026; `o47_voranalyse.py`, `o47_gegenprobe.py` → `.txt`)

**Nutzer 18.10.:** *„ja, O47 Holdout Voranalyse starten“*.

**Wozu:** Die Ampel ist auf **einem** Zyklus kalibriert (§36.4: Leave-one-out bricht). Ihre Mail beim Stufenwechsel (eine Handlung: *Vorlauf* → erste kleine Tranche, *Season-Klima* → L aufbauen) ist gebaut, ihr Schalter `season_ampel_aktiv` bleibt aber **aus, bis O47 Schritt 2 vorliegt** (§49.4, §49.6). O47 entscheidet also, ob die Ampel je etwas auslösen darf. §50 hatte vorgeschlagen, O47 zurückzustellen. Danach hat der Bau von P19 den Schalter an O47 gebunden, und die Reihenfolge Punkt 1–3 hast du angenommen.

⚠️ **Der Holdout bleibt ungesehen:** Diese Voranalyse rechnet auf 2017/18 weder die Ampel noch die Wahrheit. Sie prüft nur die Datenlage. Sonst wäre der Messplan nicht mehr vorab.

### 59.1 Datenlage (alle Quellen frei)

| | Ergebnis |
|---|---|
| **V1 CoinMetrics Community** | 1.138 Assets mit Tageskurs; vor 2017-01: **23**, vor 2017-10: **59**, vor 2019-01: 123; mit Marktwert vor 2017-10: 42 |
| **V2 Grundgesamtheit** (CMC-Top-50 ohne BTC/Stablecoins: wie viel hat CoinMetrics?) | 2017-01: **17 von 50** (88 % des Marktwerts) · 2017-10: **30** (91 %) · 2018-01-07: 34 (93 %) · 2018-06: 41 (94 %) · 2019-01: 42 (97 %). Es fehlen u. a. IOTA, Bitconnect, Bytecoin, Stratis, Ark, Komodo, NANO, VeChain, also zum Teil genau die später **toten** Coins |
| **V4 Korb aus CoinMetrics** | Alts mit Kurs **und** Marktwert: 2016-10 **13** · 2017-07 19 · 2017-10 39 · 2018-01 53. **15 von 34 Monaten unter 50** |
| **G3 CMC-Wochenaufnahmen** (`coinmarketcap.com/historical/JJJJMMTT/`) | lückenlos wöchentlich, je **200 Coins mit Kurs, Marktwert und Umsatz**, auch 2016/17, **auch die später toten** |
| **V5 B1 / B2** | BTC-Kurs (CoinMetrics) 912 Tage ohne Lücke · M2SL (FRED) 2015-06 bis 2019-03 vollständig |

⇒ **Ein Korb nur aus CoinMetrics ist für 2017 nicht tragfähig:** zu wenige Coins, und er ist überlebensverzerrt (Regel *Grundgesamtheit keine Stellschraube*). Er würde die Alts 2017/18 zu gut aussehen lassen, weil die gescheiterten fehlen. Die CMC-Wochenaufnahmen haben diesen Fehler nicht, und sie haben einen **Umsatz**. Der Korb lässt sich also nach Umsatz bilden wie S1.

### 59.2 Neu: Die Stablecoin-Reihe der Kalibrierung ist 2019/20 unvollständig

| Stichtag | DefiLlama Summe | CoinMetrics Summe | darin USDT (CM) | DefiLlama USDT einzeln |
|---|---|---|---|---|
| 2019-04-01 | 0,62 Mrd | 3,29 Mrd | 2,58 Mrd | **0,06 Mrd** |
| 2019-10-01 | 2,95 Mrd | 5,35 Mrd | 4,24 Mrd | 2,08 Mrd |
| 2020-04-01 | 5,50 Mrd | 8,34 Mrd | 6,74 Mrd | 4,28 Mrd |
| 2020-10-01 | 19,22 Mrd | 20,52 Mrd | 15,92 Mrd | 14,43 Mrd |
| 2021-04-01 | 62,76 Mrd | 63,79 Mrd | 43,74 Mrd | 42,21 Mrd |

- **Ursache (Gegenprobe G1, dritter Weg):** DefiLlama erfasst USDT auf Ethereum ab 11/2017 und auf Tron ab 04/2019, auf **Omni erst ab 05/2022**. Auf Omni lief USDT bis 2019 fast ganz. Die frühe DefiLlama-Reihe wächst deshalb zum Teil, **weil Ketten dazukommen**, nicht weil Geld zufließt.
- **B3 (91 T > 10 %) je Jahr** (G2):
  - 2019: CM an 76 %, DL an 95 % der Tage (gleich an 81 %);
  - 2020: CM 82 %, DL 100 % (gleich 82 %);
  - 2021–2023 gleich bis auf wenige Tage;
  - 2024: gleich 90 %, 2025: gleich 80 %.
- **Umgekehrt** fehlen CoinMetrics ab 2024 neuere Stablecoins (Verhältnis CM/DL 2025 0,89, 2026 0,87). **Keine Quelle ist überall vollständig.**
- **Für den Betrieb heute ändert das nichts:** Die Ampel rechnet live mit DefiLlama, und das ist seit 2021 vollständig für die USDT-Ketten. Die Lücke 2024+ liegt bei CoinMetrics.
- ⚠️ **Für die Kalibrierung schon:** Der *Vorlauf* 2020 („Stablecoins 574 T vor dem Start an“, §36.4 K4) und das Muster *nur Geld* stützen sich auf B3 2019/20, also genau auf den unvollständigen Teil. Ob die Einteilung §36.5 auf einer vollständigen Reihe hält, ist **nicht** gemessen. Das gehört vor den Holdout (Schritt 0), denn der Holdout muss mit derselben Art Reihe rechnen wie die Kalibrierung, die er prüft.

### 59.3 Was die Datenlage schon über den Holdout verrät (ohne Ampel, ohne Wahrheit)

- **B3 hatte 2016/17 einen winzigen Sockel:** 7 Mio USD (10/2016), 820 Mio (12/2017), 3,2 Mrd (12/2018). Eine 91-T-Rate über 10 % ist bei diesem Wachstum fast selbstverständlich. Im Holdout wird B3 deshalb kaum trennen.
- **2017 kam das Geld anders herein:** ICOs liefen über ETH, nicht über Stablecoins. Fällt der Holdout durch, kann das an dieser Strukturverschiebung liegen. Das wird dann so benannt (§49.4), und es ist eine Erklärung, keine Messung.

### 59.4 Messplan O47 Fassung 1 — VORAB festgelegt (18.10.2026, Nutzer: *„ja, Messplan so festlegen, Schritt 0 und 1 starten, prüfen und gegenprüfen“*)

Festgelegt **vor** dem ersten Lauf von Schritt 0 und 1 (dieser Commit). Ergänzungen, die sich aus der Umsetzung ergeben, stehen in §59.5 und sind dort als solche gekennzeichnet.
- **Schritt 0, Bezug:** Verglichen wird die geltende Stufe aus den **eingefrorenen** Spalten der Kalibrierung (`am_kalibrierung.csv`, R-R11 wie P19 Teil 0) mit derselben Rechnung, in der nur B3 durch die verkettete Reihe ersetzt ist. Zur Trennung von Revision und Quelle läuft DefiLlama frisch als dritte Fassung mit (Auskunft).
- **Schritt 1, Rangliste:** Die Wochenaufnahme enthält die Top 200 nach Marktwert. Der Umsatz-Rang wird **innerhalb** dieser 200 gebildet; Coins werden über die CMC-**ID** geführt, nicht über das Kürzel (Kürzel sind nicht eindeutig). Stablecoins: Kürzelliste und Wochenrendite im Median betragsmäßig < 0,5 %.


| Schritt | Frage | Festlegung | Urteil (zweiseitig, vorab) |
|---|---|---|---|
| **0 B3-Quelle** | Hält die Einteilung §36.5 auf einer vollständigen Stablecoin-Reihe? | B3 = CoinMetrics-Summe bis 2020-12-31, ab 2021-01-01 DefiLlama, **verkettet** am Übergangstag (die 91-T-Rate bleibt stetig); Schwellen, Stufen, Haltezeit 7 T **unverändert**; Zeitraum wie §36.4 (2019-04 bis 2026-06) | *hält*: Stufe an ≥ 95 % der Tage gleich **und** die Ordnung von K2 (Season-Anteil steigt von 0 bis 3 von 3) bleibt · *verschiebt sich*: sonst. **Beides wird berichtet**, der Holdout läuft so oder so mit den eingefrorenen Schwellen |
| **1 Brücke Korb** | Findet ein Korb aus den CMC-Wochenaufnahmen dieselben Seasons wie S1? | Top 50 nach Umsatz (Mittel der letzten 4 Wochen ≈ 30 T), ohne BTC und Stablecoins, gleich gewichtet, monatlich neu; Wochenrenditen von Sonntag zu Sonntag; Wahrheit = Korb schlägt BTC in den folgenden **13 Wochen** um ≥ 25 Pp; Zeitraum 2019-04 bis 2026-06, verglichen an denselben Sonntagen mit S1 | **zulässig**: Season ja/nein gleich an ≥ 90 % der Sonntage **und** beide großen S1-Episoden (2020-04, 2020-11) mit einer Korb-Episode, Start ± 4 Wochen **und** keine zusätzliche Episode ≥ 4 Wochen außerhalb ± 30 T · sonst **unzulässig**: Stopp, kein Holdout, Fassung n+1 |
| | fällt ein Coin binnen einer Woche aus den Top 200 | Rendite aus CoinMetrics, wenn vorhanden, sonst **−100 %** (vorsichtig) | Anteil ausgewiesen; Gegenrechnung mit 0 % |
| **2 Holdout** 2017-01 bis 2019-03 | Erkennt die **eingefrorene** Ampel die Season 2017/18 vorab, und bleibt sie im Absturz ruhig? | B1 BTC 91 T (CoinMetrics) · B2 M2 J/J +35 T (FRED) · B3 CoinMetrics-Summe · Breite aus dem Wochenkorb · Stufen §36.5 · Haltezeit 7 T · Ende-Regel 90 T; Wahrheit wie Schritt 1 (Kurse bis 2019-06) | **H1 Vorlauf:** je Holdout-Episode ≥ 4 Wochen war *Vorlauf* oder *Season-Klima* in [Start − 120 T, Start + 30 T] geltend · **H2 Ruhe:** 2018-02 bis 2019-03 *Season-Klima* an ≤ 10 % der Tage und kein Block ≥ 30 T ohne Season in den folgenden 90 T · **H3** (Auskunft) Season-Anteil je Stand 0–3 |
| | | | **trägt**: H1 in jeder Episode **und** H2 · **teilweise**: eines davon · **trägt nicht**: keines · ohne Episode ≥ 4 Wochen: *nur Ruhe geprüft* (H2 allein) |
| **3** | Leave-one-cycle-out | erst nach Schritt 2, mit zwei Zyklen | – |
| **Gegenprobe** | zweiter Weg je Schritt | Schritt 0: eigene Zustandsmaschine (wie `p19_bau_gegenprobe` G2); Schritt 1/2: Wahrheit zusätzlich aus einem **täglichen** CoinMetrics-Korb, wo ≥ 50 Coins da sind (2018-01 bis 2019-03), als Auskunft über die Wochenkörnung | – |

**Folge:**
- *trägt* → Vorschlag, den Mail-Schalter `season_ampel_aktiv` einzuschalten. Das entscheidest du.
- *teilweise* oder *trägt nicht* → die Ampel bleibt **Fakt-Anzeige**, und Fassung n+1 wird mit Ursachenbegründung abgestimmt (Regel *Hypothesen nicht starr*).
- Schritt 0 gilt unabhängig davon: *Verschiebt sich* die Einteilung, wird §36.5 mit der vollständigen Reihe neu ausgewiesen und vorgelegt, nicht still ersetzt.

**Aufwand:** etwa 510 Wochenseiten (2016-10 bis 2026-07, mit 2 s Pause rund 30 Minuten, einmalig, Ablage `data/_spot/o47_cm.db`), dann Rechnung am Desktop, nur lesend. Das NB ist nicht betroffen.

**Fachliche Festlegungen (meine, nicht zur Wahl):**
- Wochenkorb nach **Umsatz**, weil S1 nach Umsatz rangt (die Brücke prüft genau das).
- 13 Wochen statt 90 T, weil die Körnung wöchentlich ist.
- −100 % für Coins ohne Folgekurs, weil das Gegenteil (0 %) die Alts schönrechnet.
- Die Verkettung bei 2021-01-01, weil dort beide Reihen bis auf 1 % gleich sind.

### 59.5 Ergebnis Schritt 0 und 1 (18.10.2026; `o47_schritt0.py`, `o47_schritt1.py` + Gegenproben + `o47_schritt1_ursache.py` → `.txt`; Daten `o47_cmc_abruf.py`: 537 Sonntage 2016-07 bis 2026-10, je 200 Coins, 0 Fehler)

**Umsetzungsfestlegungen** (nach dem Vorab-Commit 08f61223, **vor** der Bewertung, nicht am Ergebnis gewählt):
- Ein Coin, der aus den Top 200 fällt, bekommt beim **ersten** Fehlen die CoinMetrics-Rendite oder −100 %. Danach zählt er bis zum Monatswechsel mit 0.
- Der Wochenkorb beginnt mit dem Monat 2019-04. Der Umsatz für die April-Liste kommt aus den Aufnahmen ab März 2019. Der Holdout ist damit nicht berührt.

**Schritt 0 — B3-Quelle: VERSCHIEBT SICH** (vorab: geltende Stufe ≥ 95 % gleich und Ordnung K2 bleibt)

| | K (wie kalibriert) | DLf (DefiLlama frisch) | **V (vollständig verkettet)** |
|---|---|---|---|
| R-R11 Stand aus den eingefrorenen Spalten | 2.639 / 2.639 | – | – |
| geltende Stufe gleich K | – | **100 %** (die Revision ändert nichts) | **93,7 %** (167 Tage anders, alle 2019-12 bis 2020-06) |
| B3 an 2019 / 2020 | 96 % / 100 % | 96 % / 100 % | **76 % / 82 %** |
| K2: Season-Anteil bei 0 / 1 / 2 / 3 von 3 | 1,2 / 3,8 / 6,3 / **26,0 %** | gleich | 1,2 / 3,3 / 7,1 / **26,9 %**, Ordnung **hält**, 3/3 etwas schärfer (Lift 3,56) |

**Wo es kippt:**

| Zeitraum | K | V | B3 K → V |
|---|---|---|---|
| 13.01.–12.03.2020 | Vorlauf | **kalt** | +48 % → **+3 %** |
| 19.03.–22.06.2020 | Ende | **Vorlauf** | +73 % → +62 % |

- **B3 durchgehend an vor dem Start:** 2020-04: K mindestens 357 T, **V 28 T**. 2020-11: K mindestens 573 T, **V 244 T**.
- ⇒ Den monatelangen Vorlauf **vor** der Season 2020-04 gab es mit vollständigen Daten nicht. Das Geld floss erst **nach** dem Corona-Crash zu. Für die große Season 2020-11 bleibt der Vorlauf (Season-Klima 58 T vor dem Start, B3 seit 244 T).
- Die **Einteilung** (Schwellen, Stufen) bleibt. Die **Erzählung** in §36.4 K4 (*„Stablecoins 574 T vorher an“*) ist für 2020-04 nicht haltbar und für 2020-11 zu lang.
- **Betrieb heute:** unberührt (DefiLlama ist seit 2021 vollständig).
- **Gegenprobe** (zweiter Weg: asof je Stablecoin, Stufe aus dem Wortlaut, Haltezeit als Zähler) **5/5**.
- ⚠️ **Eigener Fehler, vor der Bewertung behoben:** Die erste Fassung rechnete die 91-T-Rate nur auf dem Zeitraum selbst, die ersten 91 Tage waren leer. Die Gegenprobe verglich deshalb nur 2.548 statt 2.639 Tage. Seither prüft sie auch, dass jeder Tag vorhanden ist. Das Ergebnis blieb gleich.

**Schritt 1 — Brücke Wochenkorb: UNZULÄSSIG** (vorab: ≥ 90 % gleich, beide großen Episoden ± 28 T, keine zusätzliche)

| | Ausfall −100 % (Urteil) | Gegenrechnung 0 % | Auskunft: Korb nach Marktwert |
|---|---|---|---|
| Sonntage gleich | **96,8 %** (377) | 97,3 % | 94,2 % |
| 2020-04 (S1 ab 10.04.) | Korb ab 17.05., **+37 T** ✗ | +37 T ✗ | +37 T ✗ |
| 2020-11 (S1 ab 12.11.) | Korb ab 20.12., **+38 T** ✗ | 15.11., +3 T ✔ | +3 T ✔ |
| zusätzliche Episoden ≥ 28 T | keine | keine | keine |

- **Ausfälle:** 136 von 19.600 Coin-Wochen (0,69 %), davon 89 mit CoinMetrics-Kurs, 47 mit −100 %.
- **Gegenprobe** (zweiter Weg, Langformat mit merge; Top-50-Listen von Hand nachgezählt) **6/6**: Korbindex, Wahrheit je Sonntag und Season-Wochen gleich.

**Ursache (Auskunft, ändert das Urteil nicht):**
- **2020-04 ist kein knappes Verfehlen.** S1 lag ab 12.04. über +31 Pp, der Wochenkorb bis 03.05. zwischen −2 und +5 Pp.
- **2020-11 ist knapp:** +24,7 Pp am 15.11. bei einer Schwelle von 25 Pp. Daher trifft die Gegenrechnung.
- **Die Körbe sind verschiedene Universen:** Nur 27–39 der 50 Coins sind in beiden.
  - Im S1-Korb (Binance) stecken junge Neulistings (BAND, CHZ, ENJ, FET, COTI …).
  - Im CMC-Umsatzkorb stecken alte, umsatzstarke Coins (BSV, BTG, HT, ABBC, DCR, GRIN …), zum Teil mit aufgeblähtem Umsatz.
  - April 2020, 13 Wochen gegen BTC: **nur S1 +57 Pp**, gemeinsam +16 Pp, nur CMC +1 Pp. Nov. 2020: nur S1 +75 Pp, gemeinsam +6 Pp.
- ⇒ **Die Season-Wahrheit von S1 misst das Binance-Universum der jungen Listings.** Für 2017/18 gibt es dieses Universum nicht (Binance ab 07/2017). Ein Holdout gegen *dieselbe* Wahrheit ist mit freien Daten nicht herstellbar.
- **Nebenbefund:** Im S1-Korb stehen Fiat- und Fan-Token (EUR, GBP, JUV, PSG). Der Stablecoin-Filter von S1 (Tagesrendite im Median < 0,2 %) erkennt sie nicht. Das hat Wirkung auf die Kalibrierung, wurde aber nicht gemessen.

**Folge nach dem Messplan:** **Stopp, kein Holdout in Fassung 1.** Die Mail-Schalter der Ampel bleiben **aus**.

### 59.6 Vorschlag Fassung 2 (zur Abstimmung, mit Ursachenbegründung)

**Ursache:** Fassung 1 verlangte, dass ein anderer Korb **dieselben** Seasons findet wie S1. Das scheitert am Universum, nicht an der Ampel.

**Vorschlag F2-A (meine Empfehlung):** Die Wahrheit wird für **beide** Zeiträume aus **demselben** Wochenkorb gebildet (CMC, Top 50 nach Umsatz, wie Schritt 1). Statt der Brücke zu S1 wird geprüft, ob die **eingefrorene** Ampel auch gegen diese Wahrheit ordnet.
1. **Prüfung im Kalibrierungszeitraum 2019-04 bis 2026-06** (Ampel mit B3 V aus Schritt 0): Ordnung K2 0 < 1 < 2 < 3 von 3 **und** Lift bei 3 von 3 ≥ 2. Hält sie nicht, ist die Ampel an das Binance-Universum gebunden. Dann Stopp und Fakt-Anzeige.
2. **Holdout 2017-01 bis 2019-03** mit derselben Wahrheit, H1/H2/H3 und Urteil wie §59.4.
- Damit prüft der Holdout die **Ampel**, nicht die Übereinstimmung zweier Körbe.
- Er sagt dann: *„Erkennt die Ampel die Season der etablierten Alts?“* Ob sie die Season der jungen Listings erkennt, bleibt so offen wie heute.

**F2-B (nicht empfohlen):** Den CMC-Korb auf *junge* Coins beschränken, um Binance nachzubilden. Das wäre eine Stellschraube an der Grundgesamtheit (Regel *Grundgesamtheit keine Stellschraube*), und das Alter als Auswahl ist nicht vorab begründet.

**F2-C:** O47 beenden. Die Ampel bleibt Fakt-Anzeige, die Mail bleibt aus. §36.4 K4 wird mit Schritt 0 berichtigt.

Für alle drei gilt unabhängig davon:
- **§36.4 K4 wird berichtigt.** Mit vollständigen Daten war der Vorlauf vor 2020-04 28 T, nicht mindestens 357 T.
- Der Nebenbefund zu Fiat-Token in S1 wird als offener Punkt geführt.

### 59.7 Messplan Fassung 2 (F2-A) — VORAB festgelegt (18.10.2026, Nutzer: *„ja F2-A, prüfen, gegenprüfen und doku“*)

Festgelegt **vor** dem ersten Lauf (dieser Commit). Die Daten sind schon geladen (Schritt 1), auf dem Holdout ist noch **nichts** gerechnet.

**Wahrheit, in beiden Zeiträumen gleich:** der Wochenkorb aus Schritt 1 (CMC, Top 50 nach Umsatz in den Top 200, ohne BTC und Stablecoins, ID-geführt, gleich gewichtet, monatlich neu, Ausfall wie §59.5). Season-Woche = Korb schlägt BTC in den folgenden 13 Wochen um ≥ 25 Pp. Episoden wie S1 (Lücken < 30 T verbunden). Die Korb-Episoden aus Schritt 1 gelten unverändert.

**Ampel, eingefroren:**
- Schwellen 20 / 5 / 10 %, Stufen §36.5, Haltezeit 7 T, Ende-Regel 90 T (`agent.season_ampel`);
- B3 = verkettete Stablecoin-Reihe aus Schritt 0 (vor 2021 CoinMetrics);
- **Breite** = Anteil der Korb-Coins mit 13-Wochen-Rendite über BTC (mindestens 20 mit beiden Kursen), aus den Wochenaufnahmen, bis zur nächsten Aufnahme fortgeschrieben. In beiden Zeiträumen gleich gebildet; sie trennt nur *Season-Klima* von *Überhitzung*.

| Teil | Zeitraum | Daten | Frage | Urteil (vorab, zweiseitig) |
|---|---|---|---|---|
| **A1 Tor** | 2019-04 bis 2026-06, an den Sonntagen | B1/B2 aus `am_kalibrierung.csv` (eingefroren), B3 V | Ordnet die eingefrorene Ampel auch gegen die Wochenkorb-Wahrheit? | **besteht**: Season-Anteil steigt 0 < 1 < 2 < 3 von 3 **und** Lift bei 3 von 3 ≥ 2 · sonst **Stopp**: die Ampel ist an das Binance-Universum gebunden, kein Holdout |
| **A2 Holdout** | 2017-01-01 bis 2019-03-31 (Ampel ab 2016-10 eingeschwungen) | B1 BTC 91 T (CoinMetrics PriceUSD) · B2 M2SL J/J, +35 T (FRED fredgraph.csv) · B3 CoinMetrics-Summe, +1 T | **H1 Vorlauf:** je Episode ≥ 28 T *Vorlauf* oder *Season-Klima* geltend an mindestens einem Tag in [Start − 120 T, Start + 30 T] · **H2 Ruhe:** 2018-02-01 bis 2019-03-31 *Season-Klima* geltend an ≤ 10 % der Tage **und** kein Block ≥ 30 T *Season-Klima* ohne Season-Woche in [Blockbeginn, Blockende + 90 T] · **H3** (Auskunft) Season-Anteil je Stand 0–3 an den Sonntagen | **trägt**: H1 in jeder Episode und H2 · **teilweise**: genau eines · **trägt nicht**: keines · ohne Episode ≥ 28 T: *nur Ruhe geprüft* |

**Auskunft neben dem Urteil (ändert es nicht):**
- Ausfälle im Holdout (Anteil, mit / ohne CoinMetrics-Kurs);
- Gegenrechnung Ausfall 0 %;
- Wahrheit aus einem **täglichen** CoinMetrics-Korb (Top 50 nach Marktwert), wo ≥ 50 Coins da sind (2018-01 bis 2019-03), als Probe der Wochenkörnung;
- Lage jeder Bedingung vor jeder Episode.

**Gegenprobe:** zweiter Weg für die Holdout-Ampel (Stufe aus dem Wortlaut, Haltezeit als Zähler, B1/B2/B3 per asof) und für die Holdout-Wahrheit (Langformat wie `o47_schritt1_gegenprobe`). A1 neu gezählt.

**Folge:**
- *trägt* → Vorschlag, den Mail-Schalter einzuschalten (Nutzer-Ja);
- *teilweise* / *trägt nicht* / A1 Stopp → Fakt-Anzeige, Fassung n+1 nur mit neuer Ursache;
- ⚠️ Benannt vorab: B3 hatte 2016/17 einen winzigen Sockel, und das Geld kam 2017 über ETH/ICOs. Ein Fehlschlag kann daran liegen.

### 59.8 Ergebnis Fassung 2 (F2-A): A1 STOPP — der Holdout bleibt ungesehen (18.10.2026; `o47_f2a.py`, `o47_f2a_gegenprobe.py` → `.txt`)

**A1 Tor** (2019-04 bis 2026-06, 377 Sonntage, Wahrheit = Wochenkorb aus Schritt 1, Season-Wochen 5,8 %):

| Stand | Sonntage | Season-Wochen | Anteil [95 %] | Lift |
|---|---|---|---|---|
| 0 von 3 | 105 | 1 | 1,0 % [0,2–5,2] | 0,16 |
| 1 von 3 | 103 | 3 | **2,9 %** [1,0–8,2] | 0,50 |
| 2 von 3 | 110 | 3 | **2,7 %** [0,9–7,7] | 0,47 |
| 3 von 3 | 59 | 15 | **25,4 %** [16,1–37,8] | **4,36** |

- **Urteil (vorab: 0 < 1 < 2 < 3 und Lift 3/3 ≥ 2): STOPP.** Die Ordnung bricht zwischen 1 und 2 von 3, bei einem Gleichstand von je 3 Season-Wochen. Der Lift bei 3 von 3 ist mit 4,36 höher als in der Kalibrierung (3,45).
- **Der Holdout 2017/18 ist nicht gerechnet** und bleibt ungesehen.
- **Gegenprobe** (zweiter Weg aus den Rohspalten) **3/3**: Stand an 377 von 377 Sonntagen gleich, dieselben Zahlen, derselbe Bruch.

**Auskunft (ändert das Urteil nicht):**
- **Was die Ampel meldet, sind Stufen, nicht der Stand.** Je geltender Stufe:

  | Stufe | Sonntage | Season-Anteil | Lift |
  |---|---|---|---|
  | Season-Klima | 43 | **30,2 %** | **5,2** |
  | Vorlauf | 19 | 15,8 % | 2,7 |
  | Überhitzung | 21 | 9,5 % | 1,6 |
  | kalt | 245 | 1,6 % | 0,28 |
  | Ende | 49 | 0 % | 0 |

  Der Stand 1 von 3 und 2 von 3 fällt in der Ampel ohnehin meist unter *kalt*.
- **H1/H2 im Kalibrierungszeitraum:**
  - H1 erfüllt für die große Season 2020-12 (Season-Klima ab 65 T vor dem Wochenkorb-Start).
  - H2 würde **knapp reißen**: Season-Klima an **10,4 %** der Bärenmarkt-Tage 2021-06 bis 2023-06, gefordert sind ≤ 10 %. Ursache ist der bekannte Fehlalarm der Spätphase 2021-08 bis 2021-11 (§36.4 K5).
  - ⇒ Die Ruhe-Hürde des Holdouts wäre schon in der Stichprobe nicht sicher erfüllt.

**Einordnung:**
- Das Tor hat an einem **Stellvertreter** entschieden (Ordnung über den Stand). Den nutzt die Ampel selbst nicht, und er bricht an einem Gleichstand von 3 gegen 3 Wochen.
- Die Stufen, die die Ampel tatsächlich meldet, ordnen gegen die neue Wahrheit deutlich.
- Das ist ein **Befund über die Prüfregel**, keiner über die Ampel. Er darf das Urteil nachträglich nicht ändern.

### 59.9 Vorschlag (zur Abstimmung)

**F3 (mit Ursachenbegründung):** Das Tor A1 fällt als Bedingung weg. A1 ist ohnehin eine Stichprobe, und ein dort gewähltes Tor wäre nach Sicht der Zahlen gewählt. Es bleibt Auskunft (§59.8). Entschieden wird **allein am Holdout**, der weiter ungesehen ist, mit den Fragen aus §59.7 (H1, H2, H3) und einer Ergänzung, festgelegt **vor** dem Lauf:
- **H4:** Season-Anteil *Season-Klima* höher als *kalt*, Auskunft mit Intervall. Die Ampel meldet Stufen, also wird die Stufe geprüft.
- ⚠️ **Offen benannt:** H2 (≤ 10 %) wäre schon in der Stichprobe mit 10,4 % knapp gerissen. Die Hürde bleibt trotzdem wie vorab, keine Nachjustierung. Fällt H2 im Holdout, ist das kein Zufall, sondern dieselbe bekannte Spätphasen-Schwäche.

**F2-C:** O47 beenden. Die Ampel bleibt Fakt-Anzeige, die Mail bleibt aus. §36.4 K4 wird mit Schritt 0 berichtigt.

**Meine Empfehlung: F3.** Der Holdout ist der eigentliche Nachweis, und er ist noch unberührt. Ein weiterer Stopp an einem Stellvertreter brächte keine neue Erkenntnis.

### 59.10 Messplan Fassung 3 (F3) — VORAB festgelegt (18.10.2026, Nutzer: *„ja F3, prüfen, gegenprüfen und doku“*)

Festgelegt **vor** dem ersten Lauf auf dem Holdout (dieser Commit). Auf 2017/18 ist bis hierher **nichts** gerechnet.

- **A1** (2019–2026) wird mitgerechnet, aber **nur als Auskunft** (§59.8). Es entscheidet nicht.
- **A2 Holdout** genau wie §59.7: Zeitraum, Daten, Wahrheit (Wochenkorb), eingefrorene Ampel, H1, H2, H3, Urteilsregel *trägt / teilweise / trägt nicht / nur Ruhe geprüft*. **Keine** Änderung an den Hürden; H2 bleibt bei ≤ 10 %, obwohl es in der Stichprobe 10,4 % wären.
- **Neu H4 (Auskunft mit 95-%-Intervall, kein Urteilsteil):** an den Holdout-Sonntagen der Season-Anteil je **geltender Stufe**, und zwar ob *Season-Klima* (mit *Überhitzung*) höher liegt als *kalt*.
- **Auskunft wie §59.7:**
  - Gegenrechnung Ausfall 0 %;
  - Ausfälle mit und ohne CoinMetrics-Kurs;
  - Lage der Bedingungen vor jeder Episode;
  - **täglicher CoinMetrics-Korb** (Top 50 nach Marktwert, ohne BTC und Stablecoins, gleich gewichtet, monatlich neu, 90 T ≥ 25 Pp) von 2018-01 bis 2019-03 gegen den Wochenkorb an denselben Sonntagen.
- **Gegenprobe:** zweiter Weg für die Holdout-Ampel (B1/B2/B3 per asof aus den Rohquellen, Stufe aus dem Wortlaut, Haltezeit als Zähler, Breite neu) und für die Holdout-Wahrheit (Langformat). Verglichen werden die Stufe je Tag, die Wahrheit je Sonntag und H1/H2.
- **Folge:** *trägt* → Vorschlag, die Ampel-Mail einzuschalten (Nutzer-Ja). Sonst bleibt die Ampel Fakt-Anzeige. **O47 endet dann**, denn ein weiterer Holdout aus freien Daten ist nicht vorhanden (2013/14 hat zu wenige Coins, §49.4).

### 59.11 Ergebnis Fassung 3: der Holdout 2017/18 TRÄGT, mit drei Einschränkungen (18.10.2026; `o47_f3.py`, `o47_f3_gegenprobe.py` → `.txt`)

**Urteil (vorab §59.7/§59.10): TRÄGT.** H1 ist in beiden Episoden erfüllt, H2 ebenfalls. Die Gegenrechnung mit Ausfall 0 % kommt zum selben Urteil.

| | Holdout 2017-01 bis 2019-03 (118 Sonntage, Season-Wochen 25,4 %) |
|---|---|
| Season-Episoden (Wochenkorb) | 2017-01-01 bis 2017-05-21 (140 T) · 2017-10-08 bis 2017-12-17 (70 T) |
| geltende Stufe | 06.01.2017 Season-Klima · 29.03. Ende · 13.04. Überhitzung · **19.08. Season-Klima** · 12.12. Ende · **12.03.2018 kalt** (bis zum Ende) |
| **H1** Episode 1 | erfüllt: Vorlauf 17 T (Oktober 2016), Season-Klima ab 06.01.2017 |
| **H1** Episode 2 | erfüllt: Season-Klima ab 19.08.2017, **50 T vor** dem Start |
| **H2** Ruhe 2018-02 bis 2019-03 | Season-Klima an **0 %** der Tage, keine Fehlalarm-Blöcke |
| **H3** Stand 0 / 1 / 2 / 3 von 3 | 0 % / 0 % / 25 % / **57 %** Season-Wochen (Ordnung hält) |
| **H4** je Stufe | Season-Klima **75,9 %** [57,9–87,8] · Überhitzung 27,8 % · Ende 13,3 % · **kalt 0 %** [0–6,5] |
| Ausfälle | 73 von 7.750 Coin-Wochen (0,94 %), 66 davon mit −100 % (2017 sterben mehr Coins) |
| täglicher CoinMetrics-Korb 2018-01 bis 2019-03 | 95,4 % gleich mit dem Wochenkorb. Wenig aussagekräftig, denn in diesem Zeitraum gibt es kaum Seasons |

**Gegenprobe** (zweiter Weg; M2 über die FRED-API statt fredgraph, weil fredgraph am 18.10. nicht antwortete) **7/7**: Wahrheit an 118 Sonntagen, Breite, B1/B2/B3 an jedem Tag, geltende Stufe an 912 von 912 Tagen, Urteil.

**⚠️ Drei Einschränkungen (nach dem Lauf geprüft, sie ändern das Urteil nicht, gehören aber dazu):**
1. **Episode 1 war links abgeschnitten.** Der Wochenkorb zeigt Season schon ab dem **18.12.2016** (+40 Pp). Season-Klima galt erst **19 T danach**. Davor lagen Vorlauf (Oktober 2016), dann *kalt*, dann ab 14.11. *ungewohnt* (BTC + M2, keine Stablecoins). H1 ist auch mit dem echten Start erfüllt (+19 T liegt im Fenster bis +30 T). **Vorab erkannt** wurde diese Season aber nicht.
2. **Die Trennung kam vor allem aus dem Marktregime:** B1 an 96 % der Tage 2017 gegen 14 % 2018, B2 an 93 % gegen 0 %. **B3 war 2017 an jedem Tag an** und trennte nicht (wie vorab benannt: winziger Sockel). Belegt ist, dass die Ampel *Season-fähige Phase gegen Bärenmarkt* trennt. Nicht belegt ist, dass die Stablecoin-Bedingung dazu beiträgt.
3. **Zwei Zyklen bleiben wenig.** 2017 und 2020/21 stimmen in der Richtung überein, statistische Sicherheit ist das nicht.

**Auskunft:**
- Die Stufe *ungewohnt* (BTC + M2, keine Stablecoins), **die heutige**, gab es 2019–2026 nie. Im Holdout lag sie Mitte November bis Ende Dezember 2016 **unmittelbar vor** einer Season.
- Das ist **ein** Fall, und 2016 war der Stablecoin-Markt winzig. Es ist kein Beleg, dass *ungewohnt* heute eine Season ankündigt.

### 59.12 Die Ampel und der Hebel (Nutzer 18.10.: *„hast du die Ampel nicht auch für Hebel geprüft?“*)

**Nein, und im Messzeitraum des Hebels ist es nicht messbar:**
- Alle **10.732** REGEL0-Einstiege 2024–2026 (Menge *bestand*) fallen in die Stufe **kalt**.
- Die Ampel stand von 2023 bis 2026-06 an jedem Tag auf *kalt*, seit 09/2026 auf *ungewohnt*.
- Ein Filter, der nie umschaltet, trennt nichts.

**Dazu:**
- Die **Zeitskalen** passen nicht: Die Ampel schaut 90 T voraus und wechselt ein- bis zweimal im Jahr, die REGEL0 ist ein 24-h-Handel.
- Frühere Messungen fanden für den Hebel keinen nutzbaren Marktzustand: 2.599 (Marktzustand vorab nicht erkennbar), W3/Ebene 2 (16.10.), O53 (ATR trägt das Makro).

**Erlaubt wäre es** (Marktkontext, kein Asset-Rang, Regel 3).

**Option für später:** Schaltet die Ampel künftig um, kann der Messstand (O21) die REGEL0-Ergebnisse je Ampelstufe **vorwärts** als Auskunft ausweisen. Kein Bau jetzt.

### 59.13 Folge und Vorschlag (zur Abstimmung)

**O47 ist abgeschlossen** (§59.10: kein weiterer Holdout aus freien Daten).

**Vorschlag E-124:**
1. **Mail-Schalter `season_ampel_aktiv` einschalten.** Die Stufenwechsel-Mail mit ihrer Handlung ist gebaut: *Vorlauf* → erste kleine Tranche · *Season-Klima* → L aufbauen · *Überhitzung/Ende* → kein Neuaufbau. Gestützt ist das so:
   - Season-Klima ging in **beiden** Zyklen mit Season einher (2019–26 30 %, 2017/18 76 % der Wochen);
   - *kalt* fast nie (1,6 % / 0 %);
   - im Absturz 2018 blieb die Ampel ruhig.
2. **Vorbehalt in Mail, Statusseite und GUI neu fassen:** statt *„kalibriert auf einem Zyklus (2020/21)“* nun *„geprüft an zwei Zyklen (2017/18 außerhalb der Kalibrierung, 2020/21); trennt Season-Phase und Bärenmarkt, erkennt den Beginn nicht genau vorab“*.
3. **§36.4 K4 berichtigen:** Vorlauf vor 2020-04 nur 28 T. Bei vollständigen Stablecoins trägt B3 vor 2021 nichts Eigenes bei.

**Am NB:** Es ändert sich der Schalter in `Basisinfos/regel0_betrieb.yaml` plus der Vorbehalt-Text. Ein Pull genügt. Heute steht die Ampel auf *ungewohnt*, eine Mail käme erst beim nächsten Wechsel in eine Stufe mit Handlung.

### 59.14 E-124 umgesetzt: Ampel-Mail eingeschaltet, Vorbehalt neu (18.10.2026, Nutzer: *„ja E-124 umsetzen, prüfen, gegenprüfen und doku“*)

**Nutzer zugleich:** *„Die Ampel und die Stufen sollen einfach in den E-Mails, der Übersichtsseite und der GUI verfügbar sein – das ist bereits geplant, oder?“*
Ja, das ist seit P19 (17.10.) gebaut: Zeile *Season-Ampel* in den Spot-Mails B1/B3/B4, Abschnitt *Krypto-Markt (Season-Ampel)* auf der Statusseite, Reiter *Markt (Krypto)* und *Spot* in der GUI. **Nicht** in den REGEL0-Mails (Hebel): dort ist die Ampel nicht messbar (§59.12).

| Teil | Änderung |
|---|---|
| Schalter | `Basisinfos/regel0_betrieb.yaml` `season_ampel_aktiv: true`. Die Code-Vorgabe in `regel0_groesse.VORGABE` bleibt **aus** (sichere Rückfallstellung, falls der Eintrag fehlt) |
| Vorbehalt | `season_ampel.VORBEHALT` = *„geprüft an zwei Zyklen (2017/18, 2020/21) – trennt Season-Phase und Bärenmarkt, erkennt den Beginn nicht genau vorab“*: in der Zeile B1/B3/B4, in der Stufenwechsel-Mail, im Untertitel der Statusseite und im Reiter *Markt (Krypto)* (dort mit dem Schalter). Docstrings und Kommentare nachgezogen; *„einem Zyklus“* steht in keiner der drei Oberflächen mehr |
| §36.4 K4 | berichtigt (Vorlauf vor 2020-04 nur 28 T) |
| Mail | unverändert: nur beim Wechsel der **geltenden** Stufe in eine Stufe mit Handlung, genau einmal. Ein Wechsel aus der Zeit mit Schalter aus (vermerkt *ohne Mail*) wird **nicht** nachgeholt |

**Geprüft:**
- **P19-Prüfstand 14/14** (neu): S6 mit dem neuen Vorbehalt in der Mail, S11 Schalter an. Neu dazu:
  - **S13**: Ein Vorlauf, der bei Schalter aus fällig war, löst nach dem Einschalten keine Mail aus.
  - **S14**: Der echte Schalter aus der Datei ist an, die Code-Vorgabe aus, die Zeile trägt den neuen Vorbehalt.
- **Ohne Seiteneffekt:** Wegwerf-Produktion, Betriebskopie und Desktop-Ablage sind unverändert.
- **Gegenprobe:**
  - P19-Bau-Gegenprobe 3/3 (eigener Nachbau, 52 Tagesläufe ohne Mail);
  - **NB-Zustand aus der Diagnose 18.10.:** einzige Meldung ist die Startmarke *ungewohnt* vom 17.10. ⇒ Nach dem Pull ist nichts fällig, und es kommt **keine** Mail, bis die Ampel in *Vorlauf*, *Season-Klima*, *Überhitzung* oder *Ende* wechselt.
- **Suite:** SeasonAmpel 8, Makro 5, GuiKette 60, SpotMitnahme 9, SpotUpbit 8, SpotAbbau 11, Mailabschnitte 18, NurLesend 22 grün.

**Am NB:** Pull und Neustart. Kontrolle **K-SP-6**.

## 60. M-A — langsame Trendallokation BTC ↔ EURCV: Voranalyse und Messplan Fassung 1 (21.10.2026)

Nutzer 21.10.:
- *„ja M-A Voranalyse starten, Messplan vorab festlegen – wir haben so eine ähnliche Messung zum Teil bereits durchgeführt und ich erinnere mich, dass wir hier auch ein Problem hatten, also vorher den Vorschlag korrekt einordnen“*
- *„ich glaube bei Einstieg und Ausstieg war es problematisch, da der Regimewechsel hier nicht trug bzw. etwas voraussagen konnte.“*

**Herkunft:** E-125 (Bilanz LLM), `Recherche_Grid_Trading_21_10.md`, Vorschlag M-A (Chat 21.10.).

### 60.1 Was schon gemessen ist — und das Problem, an das der Nutzer sich erinnert

| Messung | Frage | Ergebnis | Problem |
|---|---|---|---|
| §8.7 F1 H4 | Bringt ein Einstieg bei *Wende bestätigt* mehr? Die Wende enthält u. a. BTC über dem steigenden 200-T-Schnitt | **nein** (1 von 4) | Die Wende kommt **30–78 Tage und +46 bis +99 % nach dem Tief** |
| §8.9 F2 / §8.11 F3 | Schlägt eine Kaufregel nach dem Klima das regelmäßige Kaufen? | **nein**: weder Warten noch Gewichten, weder BTC noch ETH, in keiner Epoche | WORAN: *Der Trend über ein Jahr ist stärker als die Rückkehr zum Mittel.* Drei Blicke auf dieselben Zyklen; *„Fassung 4 wäre Kurvenanpassung, ein neuer Anlauf nur mit neuen Daten oder einer ANDEREN Frage“* |
| §12.6 / §12.9 D2 | Teilverkauf bei Überhitzung | **nicht belegt** | *„überhitzt“* kommt **zu früh**; K1 hängt an einem einzigen Ereignis (2021) |
| §13.4 S1 | Ist eine Altcoin-Phase rechtzeitig erkennbar? | **nein** | Fehlalarm 74–86 % oder zu spät; seit 2024 gab es keine Phase |
| 2.599 (Hebel) | Ist der Marktzustand vorab erkennbar? | **nein** (`btc_trend` ≈ Zufallsreihe) | Die wirkliche Fallzahl ist die Zahl der **Regimewechsel** (6–10), nicht die der Anker |
| §59.11 O47 F3 | Trennt die Season-Ampel? | ja, Holdout 2017/18 | Sie erkennt den **Beginn nicht genau vorab**, und der Holdout ist damit **verbraucht** |

⇒ **Die Erinnerung stimmt.** Überall, wo der Regimewechsel einen **Zeitpunkt** liefern sollte (Einstieg, Teilverkauf, Phasenbeginn), kam er zu spät oder zu früh.

### 60.2 Mein Vorschlag M-A vom 21.10. — berichtigt

| Teil des Vorschlags | Einordnung |
|---|---|
| *„2017/18 als Holdout“* | ✘ **falsch**: durch O47 F3 bereits gesehen |
| *Altcoin-Anteil nach der Season-Ampel* | ✘ **nicht messbar**. Es gibt zwei Season-Phasen, eine davon schon gesehen. S1 fand die Phase nicht rechtzeitig, und im Messfokus ab 2024 gab es keine. **Entfällt in Fassung 1** |
| *„auf dem aufbauen, was getragen hat“* | ⚠️ zu weit gefasst: Getragen hat die **Beschreibung** der Phasen, nicht ein **Zeitpunkt** |
| **Trendfolge BTC ↔ EURCV als Allokation** | ✔ **die ANDERE Frage**, die F3 selbst nennt. Sie ist noch **nie** gemessen worden: F1–F3 waren Kaufregeln (wann und wie viel kaufen), D2 ein Verkauf nach einer Bewertung (überhitzt) |

**Was die Trendregel von den gescheiterten Zeitpunkt-Fragen unterscheidet – und warum das deren Probleme nicht aufhebt:**
- Eine Trendregel **sagt nichts voraus**. Sie läuft dem Kurs nach und nimmt den verspäteten Aus- und Wiedereinstieg in Kauf. Das 30–78-Tage-Problem aus F1 gilt **genauso**.
- Ihr einziger möglicher Nutzen: in der **langen Mitte** eines Bärenmarkts draußen zu sein (2014–15, 2018 und 2022, jeweils rund ein Jahr).
- Ob der vermiedene Verlust größer ist als die Kosten der Verspätung an beiden Enden, **ist genau das, was gemessen wird**.
- **Zustandsschalter-Regel** (23.09.): Draußen zu sein lohnt nur, wenn der Ertrag im Zustand *draußen* **negativ** ist (Umkehr). Bloß kleiner reicht nicht.

### 60.3 Zwei Grenzen, die vorab feststehen

1. **Fallzahl:** BTC hatte seit 2011 rund **fünf Bärenphasen**: 2011, 2014–15, 2018, 2022 und 2025–26 (laufend). Mit den vorhandenen Daten ist mehr als eine **Beschreibung über fünf Fälle** nicht zu erreichen. Ein Vorwärtstest über Jahre ist keine Option (Nutzer 18.10.).
2. ⚠️ **Mein eigenes Vorwissen ist eine Kontamination wie beim LLM** (§23.73 Schritt7): Ich kenne den BTC-Verlauf seit 2010. Deshalb wird **keine Regel auf unseren Daten gewählt**. Die Regelformen kommen **vorab aus der Literatur**, und es wird kein einziger Parameter gesucht.

### 60.4 Vorprüfung — nur Zustandswechsel, keine Erträge (`ma_vorpruefung.py` → `.txt`)

**Daten:** CoinMetrics BTC täglich, **2010-07-18 bis 2026-10-04**, lückenlos (`data/_spot/coinmetrics.db`); ETH ab 2015-07.

| Regel (Literatur) | erster Zustand | Wechsel je Jahr | Folge |
|---|---|---|---|
| R1 Tagesschluss über dem **200-Tage-Schnitt** | 2011-02 | 0–17 (2012: 15, 2021: 17, 2025: 17) | **Hin-und-her-Problem**: Bei den gemessenen Bitpanda-Kosten von 0,56–0,81 % je Runde (G1-M1) sind das bis rund 12 % im Jahr |
| R2 Monatsschluss über dem **10-Monats-Schnitt** (Faber 2007) | 2011-04 | **0–3** | wenige Wechsel |
| R3 **12-Monats-Momentum** > 0 (Moskowitz/Ooi/Pedersen 2012) | 2011-07 | **0–2** | wenige Wechsel |

**Formwahl (begründet, ohne Ertrag): Hauptregel R2.**
- Sie ist die gängigste Monatsform in der Literatur.
- Sie wechselt selten; die Kosten sind deshalb nachrangig (Regel 2).
- Sie reagiert schneller als R3.

R1 und R3 laufen nur als **Auskunft** mit. Für die Wahl wurde kein Ertrag angesehen.

### 60.5 Messplan Fassung 1 — VORAB festgelegt (Lauf erst nach Nutzer-Ja)

**Die Regel R2**
- Am letzten Tag des Monats: Liegt der Schluss über dem Mittel der letzten 10 Monatsschlüsse, wird BTC gehalten, sonst **EURCV**.
- Gehandelt wird zum Schluss des **Folgetags** (t+1, kein Vorgriff).
- EURCV bringt 0 % Zins. Gebühren gehen nicht in die Bewertung ein (Regel 2).

**Währung**
- Gerechnet wird in EUR: BTC-USD (CoinMetrics) geteilt durch EUR-USD (FRED `DEXUSEU`, kostenfrei, über `makro_lage.hole_reihe`).
- Es gilt der Wechselkurs desselben Tages; fehlt er, der des Vortags.
- USD als Auskunft.

**Zwei Teile, getrennt ausgewiesen**
- **A: 2011-05 bis 2016-12.** Diese Regel wurde dort nie gerechnet; vgl. aber §60.3 Punkt 2.
- **B: 2017-01 bis 2026-09.** Ab 2024 zusätzlich als Auskunft (Messfokus).

**Vergleich:** BTC halten, mit derselben Startsumme.

**Je Teil ausgewiesen**
- Endvermögen ÷ Halten
- **größter Rückgang**, Regel gegen Halten
- Zahl der Wechsel
- Anteil der Zeit draußen

**Je Bärenphase ausgewiesen** (Hoch → Tief, aus dem Kursverlauf)
- welcher Anteil des Rückgangs vermieden wurde
- die **Verspätung** beim Ausstieg (Tage und % nach dem Hoch) und beim Wiedereinstieg (Tage und % nach dem Tief); das ist das Problem aus F1
- Fehlausstiege: draußen gewesen, und beim Wiedereinstieg lag der Kurs **höher**

**Umkehr-Probe (vorab):** mittlere Monatsrendite von BTC in den Monaten *draußen*, je Teil.

**Nullwelt**
- Die Zustandsreihe von R2 wird zirkulär verschoben, um mindestens 12 Monate, über alle möglichen Verschiebungen.
- So bleiben der Anteil draußen und die Länge der Phasen gleich.
- Ausgewiesen wird der Rang der Regel bei *größter Rückgang kleiner* und bei *Endvermögen ÷ Halten*.

**Anwendungszeile** (keine Bewertung)
- netto mit den gemessenen Bitpanda-Kosten für BTC, 0,56 bzw. 0,81 % je Runde
- Hinweis (Fakt, Bitpanda-FAQ): Ein Tausch BTC → EURCV ist *„tax-free at execution“*. Eine weitere steuerliche Einordnung gibt es nicht.

**Auskunft**
- R1 und R3
- ETH mit R2 (ab 2016-06; nur teilweise unabhängig von BTC)
- Starts an jedem 01.01.: Anteil der Starts mit kleinerem Rückgang

**Wann es als stimmig gilt — vorab, zweiseitig.** Wegen der wenigen Fälle liegt die Rangschwelle bei 0,90, wie bei F3-H3.

| # | Kriterium |
|---|---|
| S1 | Umkehr: Monatsrendite *draußen* < 0, in **A und B** |
| S2 | größter Rückgang kleiner als beim Halten, Rang ≥ 0,90, in **A und B** |
| S3 | Endvermögen ÷ Halten mit Rang ≥ 0,90, in **A und B** |
| S4 | In **jeder** abgeschlossenen Bärenphase wurde ein Teil des Rückgangs vermieden (> 0) |
| umgekehrt | Rang ≤ 0,10 bei S2 oder S3 in einem der Teile |

**Folgen, vorab festgelegt**

| Ergebnis | Folge |
|---|---|
| S1–S4 stimmig | **Kandidat** für den Spot-Strang: Der Zustandswechsel *„BTC-Trend gebrochen / zurück“* wird **Handlung** in der Spot-Mail (Tausch in oder aus EURCV). Begründung ist die Messung, mit dem Vorbehalt *„beschreibend über fünf Bärenphasen, verspätet an beiden Enden“*. Die Voranalyse für den Bau folgt erst nach Abstimmung |
| S1, S2 und S4 stimmig, S3 nicht | Die Regel **senkt das Risiko und kostet Ertrag**. Sie kommt als Fakt-Zeile mit beiden Zahlen; ob du das willst, entscheidest du |
| S1 oder S4 nicht stimmig | **M-A trägt nicht** und wird so festgehalten. Dieselbe Regel wird nicht nachgestellt (Mehrfachtesten) |
| etwas umgekehrt | wie *trägt nicht*, mit WORAN |

**Gegenprüfung vorab**
- gehandelt zu t+1 statt t
- der Zustand nur aus Kursen bis zum Monatsende
- der Wechselkurs vom selben Tag
- die Bärenphasen aus dem Kursverlauf, nicht aus dem Ergebnis der Regel
- die Nullwelt mit gleicher Phasenstruktur
- Regeln 1–4:
  - Der Takt (Monatsende) ist nur der **Messzeitpunkt**; das Signal ist der Zustandswechsel.
  - Keine Gebühren in der Bewertung.
  - Kein Asset-Rang.
  - Der Zustand ist ein Fakt; bewertet wird, **was danach kam**.
- Gegenprobe nach dem Lauf: eigene Monatsschleife für Endvermögen und größten Rückgang je Teil

### 60.6 Ergebnis Fassung 1: M-A TRÄGT NICHT (21.10.2026; `ma_messung.py`, `ma_gegenprobe.py` → `.txt`)

Nutzer 21.10.: *„ja Messplan so festlegen, prüfen gegenprüfen und doku“*.

**Abweichung vor dem Lauf (kein Ergebnis angesehen):** FRED war in Wartung; es kam eine HTML-Seite *„Site Maintenance“* statt JSON. Den EUR-USD-Kurs liefert deshalb die **EZB** (Referenzkurs `EXR D.USD.EUR.SP00.A`), ebenso amtlich und kostenfrei. Auslegungen, die im Plan offen waren, stehen im Skriptkopf:
- Zustand auf dem EUR-Kurs;
- Bärenphasen im Zickzack −50 % / +100 %.

**Bärenphasen BTC in EUR:**
- 2011 (−92 %), zweimal 2013 (kurz, −71 / −57 %), 2013-12 → 2015-01 (−82 %), 2017-12 → 2018-12 (−83 %), 2019-06 → 2020-03 (−61 %), 2021-04 → 2021-07 (−53 %) und 2021-11 → 2022-11 (−74 %);
- dazu 2025-10 → 2026-06 (−52 %, **laufend**).

| | Teil A 2011-05 bis 2016 | Teil B 2017 bis 2026-09 |
|---|---|---|
| Endvermögen ÷ Halten | **0,735** | **1,401** |
| größter Rückgang Regel / Halten | −82,7 % / −92,2 % | −73,0 % / −83,0 % |
| Nullwelt-Rang Rückgang (S2) | 0,73 | 0,80 |
| Nullwelt-Rang Endvermögen (S3) | 0,91 | 0,86 |
| Rendite der Monate **draußen** (S1) | **+4,0 %** (n 23) | **+0,9 %** (n 38) |
| Wechsel · Zeit draußen | 8 · 34 % | 14 · 32 % |
| Fehlausstiege (Wiedereinstieg teurer) | 3 von 4 | 4 von 7 |

**Je Bärenphase (R2):**

| Phase | Kurs | vermieden | Ausstieg nach dem Hoch | Wiedereinstieg nach dem Tief |
|---|---|---|---|---|
| 2011 | −92 % | 12 % | 115 T, bei −81 % | 196 T, bei +176 % |
| 2013-04 (zwei kurze) | −71 / −57 % | **0 %** | in der Phase keiner | — |
| 2013-12 → 2015-01 | −82 % | 25 % | 148 T, −60 % | 199 T, +72 % |
| 2017-12 → 2018-12 | −83 % | 14 % | 106 T, −67 % | 137 T, +68 % |
| 2019-06 → 2020-03 | −61 % | 26 % | 158 T, −40 % | 50 T, +85 % |
| 2021-04 → 2021-07 | −53 % | **0 %** | in der Phase keiner | — |
| 2021-11 → 2022-11 | −74 % | **49 %** | 54 T, −28 % | 100 T, +44 % |
| *2025-10 → 2026-06 (laufend)* | *−52 %* | *41 %* | *56 T, −31 %* | *63 T, +30 %* |

**Urteil nach §60.5:** S1 nein · S2 nein · S3 nein · S4 nein (8 abgeschlossene Phasen) · nichts umgekehrt ⇒ **M-A TRÄGT NICHT.** Das wird so festgehalten; dieselbe Regel wird nicht nachgestellt.

**Gegenprobe 7/7:**
- G1: eigene Tagesschleife, Teil A und B, Endvermögen, Rückgang und Wechsel gleich.
- G2: 20 von 20 Zuständen aus Kursen nur bis zum Monatsende gleich, also kein Vorgriff.
- G3: Umkehr-Probe auf zweitem Weg.
- G4: Wechselkurs, Tagesraster ohne Lücke.
- G5: Bei allen 9 Phasen sind Hoch und Tief echte Extremwerte.
- ⚠️ Ein Fehler steckte in der Gegenprobe selbst: Im Suchmuster stand `%%` ohne Formatierung, sodass es die Zeile nie fand. Die Werte waren gleich. Vor der Bewertung behoben.

**Anwendung netto (Bitpanda 0,56 / 0,81 % je Runde):** A 0,719 / 0,712 · B 1,347 / 1,324.

**Auskunft (ändert das Urteil nicht):**
- **Kleinerer größter Rückgang in allen 15 Jahresstarts** 2012–2026, um 10 bis 32 Pp. Die Nullwelt zeigt aber: Ein großer Teil davon ist **Mechanik**. Wer ein Drittel der Zeit draußen ist, hat auch bei zufällig verschobenen Phasen einen kleineren Rückgang (Rang 0,73 / 0,80).
- **Zerbrechlich:** Wird der Zustand aus USD statt aus EUR gerechnet, wird B zu 1,631 statt 1,401. Ganz in USD wird A zu 1,022 statt 0,735; draußen in EUR verlor man 2014–15 den Anstieg des Dollars.
- **ab 2024:** 1,112, Rückgang −32 % statt −52 %, die laufende Phase zu 41 % vermieden. Das ist **eine** Phase.
- **R1** (200 Tage): A 0,434, B 0,803, 36 bzw. 82 Wechsel. **R3** (12 Monate): A 0,547, B 0,592. Beide schlechter.
- **ETH mit R2:** 0,135 gegen Halten, Rückgang gleich (−93,6 %).

#### Zwischenfazit zum Ziel

| | |
|---|---|
| **Das Problem aus F1 ist bestätigt, und es ist der Kern** | Ausgestiegen wird 54–158 Tage nach dem Hoch, wenn der Kurs schon 28–81 % gefallen ist. Wieder eingestiegen wird 50–199 Tage nach dem Tief, wenn er schon 30–176 % gestiegen ist. Die Monate draußen waren im Mittel **nicht negativ**. Die Regel verpasst einen großen Teil der Erholung, und das kostet so viel, wie sie in der Mitte des Absturzes spart |
| **Schnelle Abstürze fängt sie gar nicht** | 2013 und 2021-04 blieb sie drin (0 % vermieden) |
| **Was bleibt** | ein kleinerer größter Rückgang, aber nicht besser als zufällig verschobene Phasen gleicher Länge, und mit Ertragsverlust in Teil A. Kein Signal, kein Fakt für die Mail |
| **Für das Gesamtbild** | Damit ist auch die **langsamste** Form eines Marktzeitpunkts geprüft. Der Regimewechsel liefert bei BTC keinen Zeitpunkt, an dem sich der Bestand besser führen ließe als durch Halten, weder schnell (2.599) noch langsam (hier) |

### 60.7 Berichtigung 19.11.2026 — die Messung war richtig gerechnet, das Urteil zu stark (Methodenprüfung, nachgerechnet)

Anlass: Nutzer 19.11. *„prüfen ob wir in unserem Ansatz etwas vergessen haben oder nicht korrekt gemessen wurde“*. Unabhängige
Methodenprüfung (nur lesend) und eigene Nachrechnung mit eigenem Code (`Spot_Voranalyse_04_10/ma_positivkontrolle.py` → `.txt`, Funktionen aus `ma_messung.py`,
`coinmetrics.db` nur lesend). **Die Zahlen von §60.6 bleiben, die Lesart ändert sich.**

| | Befund | nachgerechnet |
|---|---|---|
| **Positivkontrolle fehlte** | Orakel draußen vom Hoch- bis zum Tiefmonat jeder bestätigten Phase, an beiden Enden um L Monate verzögert, gegen dieselbe Nullwelt | **Teil A:** bis L = 2 Rang 1,00 / 1,00, bei **L = 3 nur 0,78** (Rückgang) / 0,96, bei L = 4 0,62 / 0,93 und 0,82 × Halten. **Teil B:** bis L = 4 noch 0,98 / 0,95 |
| ⇒ **Teil A nicht entscheidbar** | jede Trendregel hat 2–6 Monate Verzögerung (R2: 54–199 T); Teil A hängt fast nur an der kurzen Phase 2011 | „in A **und** B“ war für jede Trendregel unerreichbar |
| ⇒ **Teil B: nicht trennbar** | die Anlage löst dort auf; R2 liegt mit 0,80 / 0,86 unter der Schwelle 0,90 | Urteil „trägt nicht“ → **„nicht trennbar“** |
| **S4 unerfüllbar** | die Zickzack-Phasen enthalten Einbrüche von Tagen (2013-04-09 → 04-16, 7 T), die keine Monatsregel fangen kann — auch das Orakel L = 0 nicht | S4 war **ungültig gestellt**; auf den vorab in §60.3 genannten langen Phasen vermeidet R2 in jeder einen Teil (12 / 25 / 14 / 49 %) |
| **S1 falsche Größe** | arithmetisches Mittel der Monatsrenditen draußen (+0,9 % in B) statt des **kumulierten** Ertrags draußen | B kumuliert draußen **−29 %** (= 1/1,401 − 1, ohne Kosten eine Identität). Die Umkehr lag in B **vor** |
| **„großer Teil Mechanik“ falsch** | Median der Nullwelt beim Rückgang −91,9 % (A) / −80,1 % (B), Halten −92,2 % / −83,0 % | das Draußensein allein erklärt 0,3 bzw. 2,9 Pp von 9,5 bzw. 10 Pp; der Rückgang der Regel liegt **deutlich über dem Median der Zufallslage**, aber 20–27 % der Verschiebungen sind ebenso gut |

**Richtige Lesart:** *R2 senkt bei BTC den größten Rückgang deutlich und mehr als eine typische zufällige Lage gleicher Länge; in
Teil B mit 1,40 × Halten; trennbar von Zufall ist das bei vier langen Bärenphasen nicht (Rang 0,80 / 0,86). Teil A ist mit dieser
Anlage nicht entscheidbar.* Offen bleiben: Nullwelt-Ränge für den Zustand aus USD (B 1,631), effektive Zahl unabhängiger
Verschiebungen (≈ 5–10 statt 94), Vergleich mit einem festen Mix gleicher mittlerer Gewichtung (≈ 68 % BTC).
Weiter verfolgt in `Vorabfestlegung_Trendfilter_Gruppen_19_11.md`.


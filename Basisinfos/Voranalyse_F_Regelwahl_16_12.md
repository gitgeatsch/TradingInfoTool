# F — Regelwahl aus der Lage: Voranalyse (ab 16.12.2026)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md). Vorgänger: [`Voranalyse_M_Marktlage_15_12.md`](Voranalyse_M_Marktlage_15_12.md) (M abgeschlossen, E-282).

**Fassung 2, 16.12.2026.** Fassung 1 empfahl „Geltungsbereich im Dauerzustand“. Die Regelprüfung hat das widerlegt (§6): E-133 hat genau
diese Form schon geprüft. Fassung 1 ist ersetzt.

**Auftrag 16.12.2026:** *„Weiter mit F“*.

**Frage von F** (Scheideweg §27.2, E-216):
> *„F-B und E-132 — dürfen Regeln aus der Marktlage gewählt werden?“*

Gemeint ist, welche Änderung von F-B (*kein Deckel aus Markt oder Makro*) und von E-132 (*Zyklus nie Auslöser*) nötig wäre. Die Frage
stellt sich **je Strategie** (E-275).

**Reihenfolge:**
- E-218 hatte festgelegt: N → F → O → E. E-219 hat F hinter O und E geschoben, **nur weil F einen M-Zwischenstand braucht**.
- M ist mit E-282 abgeschlossen. F jetzt vor O und E stellt die Reihenfolge von E-218 wieder her (auf dein „Weiter mit F“).
- **E** heißt G20 Spot und G21 Multiasset. Nach Leistungsliste §8 ist dort nur noch Multiasset offen. F4 und F5 tragen den Vorbehalt
  G20/E.
- **O** übernimmt die Darstellung (V13). F8 legt nur fest, *was* gezeigt wird.
- **R** (REGEL0, E-199) hängt an F (§2, F10).
- Die Änderung von E-219 wird mit dem ersten F-Entscheid als E-Nummer festgehalten.

**Arbeitsweise:**
- Voranalyse → Abstimmung, **eine Entscheidung je Frage**.
- Was fachlich aus Regeln und Befunden folgt, lege ich als **Vorgabe** fest (widersprechbar). Gefragt wird nur, was deine Entscheidung ist.
- **Keine Messung in P2** (E-216). Gezählt werden nur Dauer und Zahl der Zustände, **ohne Blick auf Kurse und Ergebnisse**.

---

## 1. Ausgangslage (Bestand, nur gelesen)

### 1.1 Was heute gilt — F-B (E-170, 07.11.2026), vollständig

> *„**F-B → 1 · Regelwahl:** mehrere Regeln, gewählt nach **neuer Information** — Tageszustand des Markts (Sichten, G7) und Ereignisse
> je Asset (A1/S7). Die **langsame** Marktlage (Regime, Trend, Makro) ist nur Information (E-133, E-151: nicht nachweisbar). Schutz bleibt
> die **eigene ATR des Assets** (2.681); kein Deckel aus Markt oder Makro. Erweitert E-165: die Schichten wählen künftig auch **ob und
> welche** Regel auslöst.“*

⚠ **F-B ist schon eine Antwort auf deine Kernaussage vom 06.11.:** Mehrere Regeln, und **die Wahl zwischen ihnen ist erlaubt**. Aber nur
aus **schneller** neuer Information (Tageszustand, Ereignisse), nicht aus dem langsamen Dauerzustand.

**E-132:** Der Zyklus ist nur ein Fakt. Das „Wann“ läuft nie über den Kalender (Regel 1).

**Warum F-B so steht (Befunde):**

| Beleg | Inhalt |
|---|---|
| **E-133** (23.10.) | Geprüft wurde genau **„REGEL0 nur im Filterzustand Y“**, also ein Geltungsbereich, gegen Zufallsfilter: Nasdaq 200 T, BTC 200 T, Netto-Liquidität, Dollar, Makro. Ergebnis **nicht entscheidbar**. Selbst ein Orakel-Filter mit Zukunftswissen erreicht nur Rang 0,92–0,94; die Grenze waren 22 Zustandsstrecken in 20 Monaten |
| **E-151** (26.10.) | Trendfilter L2-a: nicht entscheidbar. 72 Regimewechsel in 12 Jahren, Fehlalarm im Selbsttest 6–9 % |
| **2.599** (25.09.) | Der Marktzustand ist **nicht vorab erkennbar**. Die effektive Stichprobe ist die Zahl der **Regimewechsel** (6–10 in 4,75 Jahren), nicht die der Anker |
| **2.598** (25.09.) | Das **Regime ist zwölfmal wichtiger** als die Lage eines Assets: Jahresdrift-Spanne 0,0869 gegen Lageordnung 0,0072. Dazu kippt das Vorzeichen von E[R] − Drift mit dem Regime |
| **Formenprobe Form 2** (E-257, §27.24) | *„nur in einem Regime“* → **F**, Grenze Datenmenge |

⚠ **Der Kern der Spannung:** Das Regime ist die größte Stellschraube (2.598), aber im Dauerzustand nicht nachweisbar zu nutzen (2.599,
E-133, E-151).

### 1.2 Deine Haltungen dazu

| Datum | Wortlaut bzw. Inhalt | Bezug |
|---|---|---|
| 28.09. | *„wenn möglich sollte Bewegung und Altersachse ebenfalls kein ‚künstlicher Blocker' … werden“* | Diagnoseachsen; hier **sinngemäß übertragen** |
| 01.10. | *„… übergeordnete Kräfte, die wirken – aber dies können wir nur ‚gewichten' denke ich, das muss ich dann in den laufenden Trades selbst bewerten.“* | Makro. Daraus die stehende Anwendungsregel: *keine Signalregel und kein Deckel aus Makro/Marktwandel, höchstens Gewicht/Information, Entscheidung bei dir* |
| 27.10. | *„ich will die SIGNALE nicht verwerfen, sondern diese sollen über mehrere Schichten anders gelagert sein …“* (E-165). Konzept dazu: Schichten als Gewichte, **nur gemessene verschieben die Handlung** | Schichten |
| 06.11. | *„… das System ist zu starr eine Regel … z.B. Marktlage ok für Kauf, Regime, etc. und dann können in einem Fall Regel0 in einem anderen Regel1 usw. spezifische Aktionen also Signale auslösen“* | Kernaussage |
| 16.12. | *„… für alle Strategien Hebel, Spot, etc. immer genau wissen wo und wann wir uns im Markt befinden und ob es die (Markt, Politik, Finanz-)Lage(n) es zulässt oder nicht.“* (E-275) | Lage für alle Strategien |
| E-220 | Die Makrolage wird **je Ereignis gemessen, nicht je Zyklus** | N Frage 1 |

### 1.3 Regeln, die jede Antwort einhalten muss

| Regel | Folge für F |
|---|---|
| **Regel 4** — ein Fakt ist keine Begründung | „Risk-off“ allein begründet keine Handlung, erst eine gemessene Regel |
| **Regel 1, E-132** | Lage und Zyklus ersetzen nie den Kalender als Auslöser |
| **Regel 3** — beim Hebel kein Asset-Rang | Die Lage ist marktweit. Sie darf nicht je Asset ordnen (z. B. nach Beta, M §9.2) |
| **E-224** | Eine Meide-Sperre unterdrückt nur mit Heute-Stufe Signal |
| **Zustandsschalter-Arithmetik** (2.556) | Gilt für **jeden** Zustand, auch für einen Geltungsbereich: Eine Regel nur in Y lohnt nur, wenn sie außerhalb von Y **umkehrt**. Eine Wahl B statt A in Z verlangt einen **gepaarten** Vergleich B gegen A in Z |
| **Messnorm, E-265** | Block = max(15 T, 3 × H); gezählt werden Blöcke **mit Fällen**, mit zweitem Stopp (Auflösung); unter 20 kein Befund |
| **F-C, E-156** | Hebel-Kandidaten nur aus **neuer Information**. Eine **alte Regel in Lage Y** ist ein alter Kandidat: Vermerk, Öffnung E-156 durch dich, Reproduktion (R-R11), Verblindung |
| **E-200 A** | Was „gesehen“ ist (M-a bis M-d, K29/K40/K42), ist kein unbelasteter Kandidat. Die **Kryptophase ist nicht verblindbar** |
| **E-278 bis E-280** | Als Bedingung einer Regel werden die Lageschwellen zu **Parametern** (Auswahlregel vorab, P3). E-279 und E-280 wurden nach dem Blick nachgebessert; zulässig nur, weil **Fakten keine Regeln** sind |
| **E-281** | Beim Hebel nur **täglich bekannte** Größen; Wöchentliches und Monatliches nur als Information |
| **E-262** | Hebel-Signal = trägt nach Messnorm **und** Niveau-Freigabe brutto |

### 1.4 Wo die Lage heute schon wirkt

- **Spot Kern:** Die Kryptolage ist dort **Auslöser** (Zone, Sturz in der Zone, Kapitulation; E-229, E-230) **und Sperre** (Pause an q =
  Meiden; E-272). E-275 nennt das ausdrücklich „schon heute Sperren“. Die Lage **definiert dort das Ereignis**.
- **Spot Alt:** Season-Ampel als Bewertung (E-124). Abbau B4 **ohne** Regimeschalter, weil es keinen Umkehrbefund gab. Das Niveau je Regime
  ist Fakt-Anzeige (U-B).
- **Hebel:** Die Lage wirkt nicht. REGEL0 läuft ohne Lage; ihre Anwendungsbedingung aus der Lage bleibt durch F-B gesperrt (E-199 Ast a).

### 1.5 Was M liefert (E-278 bis E-282)

Kryptophase (E-278) · Schock/Krise und Liquiditätsflut (E-279) · Geldpolitik je Notenbank und Risikoappetit je Region (E-280) ·
Konjunkturphase und Gegenlauf mit „bekannt am“ (E-281) · Stablecoin-Depeg und Mengenflut/-schwund (E-282) · Wirkungsbild je Markt (E-277,
nachgeprüft E-282) · Gleichlauf je Asset (Information, E-282).

Jeder Zustand ist ein **Fakt der Gegenwart**, keine Vorhersage. Jeder **Wechsel** eines Zustands ist ein datiertes **Ereignis**.

---

## 2. Taxativ: die F-Fragen

Quellen: Leistungsliste §6.3/§7, E-170, E-178, E-199, E-220, E-224, E-257, E-262, E-264, E-275, E-277 bis E-282 und Scheideweg §27.

| # | Frage | Quelle |
|---|---|---|
| **F1** | **Grundsatz:** In welcher **Form** darf die Lage auf Regeln wirken? F-B und E-132 bestätigen oder ändern | E-170, E-132, §27.2, E-275 |
| F2 | **Hebel Long/Short:** Regelwahl aus der Lage. Short als Regimewette (§27.22). Regime-Schutz im Hebel-Urteil (E-257 MA1/MA5b, E-264). Niveau je Regime (E-262, §27.27) | E-220, E-249, E-256, E-257, E-262 |
| F3 | **Risiko quer:** Anwendung W-IV (E-196, E-271). Termin-Arm ≤ 1 T (E-178). Schock/Krise, Depeg, Liquiditätsflut und Stablecoin-Mengen als Alarm oder Regel (E-279, E-282). Lage auf der Risikoseite (Hebelstufe statt Auslösung) | E-178, E-196, E-271, E-279, E-282 |
| F4 | **Spot Alt:** Regelwahl aus der Kryptophase (V10), Gewichtung nach der Lage (V36). Vorbehalt G20/E | V10, V36 |
| F5 | **Makro-Bestätigung des Übergangs und der Schritte** (Übergang, „bereithalten“, Maximum, K1/K2) — **für alle Strategien**. Vorbehalt G20/E | E-275, E-278 |
| F6 | **Phasenbild und Wirkungsbild:** Dürfen Kryptophase, Makrolage und Wirkungsbild Regeln wählen, sperren oder gewichten? | E-220, V13, E-277, Leistungsliste §6.3 |
| F7 | **Ideen aus M:** Stelle von M-a bis M-d, K29/K40/K42 und „Finanz-Vorläufer“ in K, unter E-200 A („gesehen“) | E-264, E-281, E-282 |
| F8 | **Mail und Statusseite je Kennzeichnung:** eigene Mail bei Phasenwechsel, Schock/Krise oder Geldpolitik — ja oder nein. Der Satz „ob die Lage es zulässt“. Spannung zu „jede Mail eine Handlung“. Die Darstellung selbst gehört zu O | E-275, E-278 bis E-281, V13 |
| F9 | **Welche Regionen und Kennzeichnungen F nutzt** (Abdeckung vor dem Betrieb, V27) | E-282 Punkt 5 |
| F10 | **REGEL0:** Anwendungsbedingung aus der Lage (E-199 Ast a) und REGEL0 als Spot-Kaufzeitpunkt (E-132). Bindeglied **R ↔ F** | E-132, E-157, E-199 |
| F11 | **Sperren aus Tageszuständen** (`oi_aenderung`, funding): F oder K? Vorgabe: **K**, weil Tageszustand = neue Information nach F-B | E-224 |
| F12 | **Spannung zu E-220** „je Ereignis, nicht je Zyklus“: Eine Messung **je Zustand** stünde dagegen | E-220, §27.6, E-281 |
| F13 | Multiasset | **→ E** |

**Reihenfolge:** F1 zuerst; F2, F4, F6, F7, F10 und F12 folgen daraus. Danach F3 und F5 als eigene Fragen. F8, F9 und F11 werden zuletzt als
Vorgaben gesetzt.

---

## 3. Die Formen, in denen eine Lage wirken kann

| Form | Was sie tut | Was sie braucht | Belegt oder widerlegt |
|---|---|---|---|
| **Information** | steht im Phasenbild und in der Mail | nichts | heute |
| **Bewertung** (E-223, E-277) | Rückblick je Ereignis mit Fallzahl, z. B. „nach Fed-Erhöhung in einen schwachen Markt lag der Nasdaq nach 5 T in x von n Fällen tiefer“; **du gewichtest** | ehrliche Fallzahl, Vorbehalt „ungeprüft“ | Form vorhanden (M §8.6 Teil G), kein Auslöser |
| **Ereignis** | ein **Wechsel** der Lage oder ein Termin (Fed-Erhöhung, Wechsel in Risk-off, Schock, Depeg, Kapitulation) löst eine Regel aus oder sperrt sie für ein Fenster | Messung **gepoolt** über die Ereignisse aller Regionen und Notenbanken nach Messnorm (V37, V38) | **viele Fälle** statt ein bis zwei Episoden; E-220 „je Ereignis“; Muster Spot Kern (Zone, Kapitulation) |
| **Geltungsbereich / Wahl im Dauerzustand** | Regel A nur, solange Lage Y gilt; je Lage eine andere Regel | gepaarter Vergleich in Y gegen außerhalb von Y; **Umkehr** außerhalb von Y; Selbsttest mit Nullwelt in Y; Formenprobe Form 2; Niveau-Freigabe | **E-133 hat genau das geprüft: nicht entscheidbar.** Die effektive Stichprobe ist die Zahl der Episoden (2.599) |
| **Sperre im Dauerzustand** | eine sonst geltende Regel wird in Y ausgesetzt | wie Geltungsbereich, als Meide-Regel nach E-224 | wie Geltungsbereich |
| **Risikoseite** | Lage verschiebt Hebelstufe oder Größe, nicht die Auslösung | Zielgröße Risiko (die Wie-Schicht trägt beim Risiko, 2.681) | Gegenbeleg O53: Die ATR trägt das Makro schon mit; die Positionsgröße ist deine Sache (E-44) |

⚠ **Berichtigung zu Fassung 1:** Ein Geltungsbereich im Dauerzustand **umgeht** das Vorhersageproblem **nicht**.
- Sein **Nutzen** ist ein Vergleich „in Y“ gegen „außerhalb von Y“. Dessen Stichprobe ist die Zahl der Episoden.
- Die Lagen **überlappen**: Fed-Straffung 2023–24 fällt zugleich auf Übergang und Aufwärts der Kryptophase.
- Die Aussage „das Regime fällt aus der Differenz heraus“ war falsch. Nach 2.598 kippt das Vorzeichen von E[R] − Drift mit dem Regime.

**Sauber zulässig** ist die Lage dort, wo sie **das Ereignis oder den Kandidaten definiert**, nicht wo sie eine Regel ein- oder ausschaltet.

**Nicht wählbar:** Sperre, Wahl oder Gewicht **ohne Messung**. Das widerspricht Regel 4, E-224, E-165 und deiner Haltung vom 01.10.

---

## 4. Machbarkeit — Dauer und Zahl der Zustände (Messfokus 01.01.2023 bis 30.11.2026)

Nur Dauer und Anzahl, **ohne Blick auf Kurse**. Nachgerechnet von der Regelprüfung.
- **Zählweise:** Blöcke à 15 T, je Episode abgeschnitten. Das ist nur eine **Obergrenze**: E-265 zählt Blöcke **mit Fällen** der Regel.
- **Quellen:** `uebergang_beschreibung.txt` (G 50 %, endet 04.10.2026; 05.10. bis 30.11. nach M §4) und
  `geldpolitik_risiko_beschreibung.txt` (Kurse bis 03.09.2026).

**Dauerzustände** (Kalendertage, außer Risikoappetit):

| Lage | Tage | Blöcke höchstens | Episoden |
|---|---|---|---|
| Kryptophase Aufwärts | 823 | 54 | 1 |
| Übergang „Erholung“ / „gefestigt“ | 267 / 133 | 17 / 8 | je 1 |
| Kryptophase Bärenmarkt | 207 (28 + 179) | 12 | 2 (Rand) |
| Fed Straffung · gemischt · Lockerung | 702 · 454 · 274 | 46 · 30 · 18 | 2 · 1 · 1 |
| BoJ Straffung (seit 01.10.2024) | rund 790 | rund 52 | 1 |
| USA Risk-off · Risk-on · neutral (Handelstage, bis 03.09.2026) | 44 · 374 · 503 | 2 · rund 25 · rund 33 | **2 · 9 · 10** |

**Auskunft 2020–2022** (kein Messfokus): Bärenmarkt 2021 49 T und 2022 237 T · Aufwärts 203 T und 202 T (2 Episoden) · Übergang 2020 334 T
und 2021 71 T.

**Ereignisse** (je Ereignis ein Fall; gepoolt über Regionen, V37):
- Notenbank-Termine aller Regionen mit Zinsschritt;
- Zustandswechsel der Geldpolitik je Notenbank (seit 1999 Dutzende, M §7);
- Wechsel des Risikoappetits je Region (USA allein 9 + 10 + 2 Episoden seit 2023);
- Schock/Krise, Depeg, Kapitulationen (selten, darum gepoolt).
- Fallzahl und Blöcke je Kandidat erst in K/P3 (E-265).

**Was das heißt:**
- **Dauerzustände:** fast überall **eine Episode**. Die Grenze von E-133 gilt unverändert.
- **Ereignisse:** viele Fälle, auch über Regionen gepoolt. Das ist die einzige Form mit einer Stichprobe, die nicht an der Zahl der
  Episoden hängt.
- **Prüfzeit ab 01.12.2026:** Sie liegt im Bärenmarkt und in der Fed-Straffung. Ereignisse entstehen dort laufend; ein Dauerzustand
  bekommt nur eine weitere Episode.
- **Spot** (Horizont Monate): Die Messnorm schließt Dauerzustände praktisch aus (3 M → Block 270 T). Weicher ist der Typ E-268
  *lang-welches* (Querschnitt je Stichtag mit Pflichtauskunft je Regime). Der Weg über Ereignisse (wie Zone und Kapitulation) bleibt der
  tragende.

---

## 5. Entscheidung F1 — in welcher Form darf die Lage auf Regeln wirken?

✔ **Entschieden 16.12.: F1-b Ereignisroute → E-283** (F-B Fassung 2, Riegel, Folgen für F2/F4/F6/F7/F9–F12 als Vorgaben). Offen als eigene Fragen: **F3** (Risikoseite, auch aus dem Dauerzustand) und **F8**. F5 ist als Folge erledigt (Bestätigung nur über Ereignisse). Gegenprüfung von E-283 eingearbeitet (Riegel 7–10, Regime-Schutz bleibt E-257, K42 → Risiko).

| Option | Inhalt | Auswirkung |
|---|---|---|
| **F1-a** — F-B und E-132 bleiben | Wahl nur aus Tageszustand und Ereignissen **je Asset**. Makro- und Kryptolage nur Information (Spot Kern wie entschieden) | Nichts ändert sich. Makro-Termine und Zustandswechsel wären **keine** neue Information für Regeln; die Ideen aus M bleiben beim Hebel Information. „Ob die Lage es zulässt“ steht nur als Satz in der Mail |
| **F1-b** — **Ereignisroute** *(Empfehlung)* | F-B wird **erweitert**: Ereignisse der Lage aus M (Zustandswechsel, Termine aller Regionen, Schock/Krise, Depeg, Kapitulation) gelten als **neue Information**. Regeln dürfen an ihnen auslösen oder für ein vorab festes Fenster sperren, gemessen gepoolt nach Messnorm (V37). Der **Dauerzustand** bleibt Information plus Bewertung (Rückblick je Ereignis, E-277), die **du gewichtest**. Alte Kandidaten „in Lage Y“ nur über E-156 | Deine Kernaussage (06.11.) wird über **Ereignisse** erfüllt: Lage → Regel. „Kein Deckel aus Markt oder Makro“ bleibt für den Dauerzustand (01.10. bleibt). E-220 „je Ereignis“ ist eingehalten. M-a (Notenbank-Termin) und ein Teil von M-b passen; Dauerzustands-Ideen (M-c, M-d, K40 als Schalter) bleiben Information. Riegel bleiben: Parameter vorab, Selbsttest, Niveau-Freigabe, Hebel nur täglich bekannte Größen (E-281) |
| **F1-c** — Geltungsbereich/Wahl im Dauerzustand zulassen | wie Fassung 1: „Regel A in Lage Y“, mit allen Riegeln (gepaarter Vergleich, Umkehr, Nullwelt in Y, Formenprobe Form 2, Episodenzahl, E-156) | Ändert F-B **und** deine Anwendungsregel vom 01.10. (kein Deckel aus Makro). Messbar nur die breiten Lagen, fast immer **eine Episode**: Nach E-133 ist „nicht entscheidbar“ der wahrscheinliche Ausgang. Kosten: Messplätze in P3 bis zur Frist 08.01.2027 |
| **F1-d** — nur Bewertung | Keine Regel aus der Lage. Die Lage erscheint als **Bewertung je Ereignis** (Rückblick mit Fallzahl, E-223/E-277) in Mail und Statusseite; **du gewichtest** in den laufenden Trades | Genau deine Haltung vom 01.10. und die Memory-Anwendung. Mehr als F1-a (geordnete Bewertung statt Satz), weniger als F1-b (keine Ereignisregel) |
| **F1-e** — zurückstellen | F-B bleibt, Wiedervorlage nach der ersten Lage-Episode in der Prüfzeit | Kostet den Grundsatz bis zur Frist (E-217); K kann Lage-Kandidaten nicht reihen |

**Je Strategie** (E-275) wird **nach** F1 entschieden (F2 bis F5). F1 legt nur fest, welche Formen zulässig sind. Die Risikoseite (Lage →
Hebelstufe) ist F3.

**Empfehlung F1-b**, weil:
1. sie als einzige Form eine **Stichprobe aus vielen Fällen** hat (§4). Dauerzustände scheitern an der Zahl der Episoden (E-133, 2.599);
2. sie deine Kernaussage vom 06.11. **erweitert** (die Lage wählt über ihre Ereignisse) und deine Haltung vom 01.10. **einhält** (kein Deckel
   aus dem Dauerzustand, Gewichten bleibt bei dir);
3. sie E-220 entspricht („je Ereignis gemessen, nicht je Zyklus“) und das Muster weiterführt, das im Spot Kern schon gilt (Zone,
   Kapitulation);
4. nichts sich ohne Messung einschaltet und alle Riegel bleiben.

**Was F1-b nicht entscheidet:** welche Ereignisse Regeln werden (→ K, Ziel-Lücken E-264; V38), wie gemessen wird (→ P3) und die Fragen je
Strategie (F2 bis F5).

---

## 6. Gegenprüfung (16.12.2026, Regelprüfung unabhängig, nur lesend)

**In Fassung 2 eingearbeitet:**
- **Frage:** F heißt „F-B **und E-132**“.
- **Zitate:**
  - F-B vollständig, samt 2.681 und „ob und welche“.
  - 27.10. als Konzepttext gekennzeichnet, mit dem echten Zitat.
  - 06.11. vollständig.
  - Bezug 28.09. richtiggestellt (Diagnoseachsen, übertragen).
  - Anwendungsregel vom 01.10. genannt.
- **Belege:**
  - E-268 → E-265 als Ort der Fallzählung.
  - Spot Kern: Auslöser **und** Sperre.
- **Fachlich:**
  - „Regime fällt aus der Differenz heraus“ gestrichen (2.598 sagt das Gegenteil).
  - E-133 als Prüfung **genau dieser Form** wiedergegeben.
  - Zustandsschalter-Arithmetik gilt auch für den Geltungsbereich; Wahl = gepaarter Vergleich.
  - F-C/E-156-Hintertür abgeriegelt.
  - Parameter- und Verblindungsfrage (E-200 A, E-278 bis E-280).
  - E-262, E-281.
- **F-Liste:** um F9 bis F12 und Unterpunkte erweitert (E-132, Regime-Schutz, Niveau je Regime, REGEL0, Short, E-178, Wirkungsbild,
  E-220, Regionen, Liquiditätsflut/Stablecoins, Mail je Kennzeichnung, Makro-Bestätigung für alle Strategien, E-224-Sperren).
- **Zählung:**
  - Übergang in zwei Stufen.
  - Risk-off 44 Handelstage in 2 Episoden statt rund 39.
  - Quellenende genannt.
  - „Befund möglich“ → „Blöcke höchstens“.
  - Auskunft 2020–2022 berichtigt.
  - BoJ, Risk-on und neutral ergänzt.
- **Optionen:**
  - Ereignisroute, nur Bewertung, Zurückstellen und Risikoseite (→ F3) ergänzt.
  - F1-c fair gefasst (Bewertung nach E-223/E-277 → jetzt F1-d).
  - Empfehlung neu begründet.
- **Reihenfolge:** E = G20 + G21; R ↔ F; O übernimmt die Darstellung.

---

## 7. Entscheidung F3 — darf ein Lage-Ereignis auf die Risikoseite laufender Trades wirken (W-IV)?

**Fassung 2 nach Regelprüfung (16.12.).**

✔ **Entschieden 17.12.: F3-b → E-284.** Risikoseite laufender Trades wie Ereignisroute, nur gemessen, nie aus dem Dauerzustand. Offen: F3.2 (vor dem Termin), F8.

**Die Frage:** E-283 erlaubt, dass eine Regel an einem Lage-Ereignis **auslöst oder sperrt**. Das betrifft die Einstiegsseite. Ausdrücklich an F3
verwiesen ist die **Risikoseite**: Darf eine gemessene Regel an einem Ereignis empfehlen, eine **laufende** Position zu verkleinern oder zu
schließen bzw. die Hebelstufe zu senken? Das gilt für Hebel Long und Short (E-255, E-256), und im Spot für die Größe (V36, E-283 bei F4)?

**Bestand (an der Quelle nachgelesen):**

| Beleg | Inhalt | spricht |
|---|---|---|
| **E-196** | **W-IV** „Risikobremse aus schnellen Zuständen und Terminen“ ist vorgemerkt. Inhalt: Hebelstufe senken oder Position schließen an Tagen mit ungünstigem schnellem Zustand (Funding/Carry, 0c) **und** an Terminen (CPI/FOMC). Darin geht W-XV Punkt 4 auf (*Hebel vor CPI/FOMC*). Zielgröße: Rückgang/Liquidationsnähe **nach Abzug der ATR-Fortschreibung**. Eine Messung braucht ein **eigenes Ja**, die Anwendung eine Änderung von F-B. Aussicht: **gemischt** | — |
| **2.681** (◐) | Die ATR **zum Einstieg** sagt die Liquidationsgefahr voraus: 5x kalibriert, 3x geordnet, 2x zu selten. **Weitere Merkmale** (Volumenschub, OI-Änderung, EMA-Abstand) brachten nichts darüber hinaus. Funding/Carry und Stresstag-Deckel sind **nie gemessen** | dagegen |
| **O53** (15.10.) | Makro als Risikobremse gegen die eigene 30-T-Schwankung: **nicht belegt**. Gemessen nur an BTC, monatlich, Horizont 30 T (nicht 24–72 h). Die Anlage war dabei **eher blind**: +49 % wurden nur zu 15 % gefunden. *„Die ATR trägt das Makro schon mit“*. Übrig bleibt der **Wechselmoment**, und davon gibt es zu wenige. Tendenz „Gesamt kurz“: tiefster Stand p 0,013, ab 2024 nicht | dagegen, schwach |
| **p59 F2** (§23.53) | Der Termin als **Gewicht für Hebel/Stop ist nicht belegt**, blind unter ≈ 10 Pp. *„Kein Gate, kein Gewicht“* | dagegen |
| **p59 F1** (§23.53) | Die Vorprüfung war vorab geplant: In den **2 h** ab Termin schwankt BTC stärker (CPI 1,83x, FOMC 2,28x; p < 0,001; nicht registriert). Über 24 h sind es nur 1,10x. Am Tagesschluss: FOMC 1,12x, CPI **0,91x** (M §9.2) | Ausschlag kurz, gemessen ab Termin |
| **E-178** | Der Arm „Termin ≤ 1 T“ ist vorgemerkt: 122 T, ≈ 71 Blöcke, H = 1, wirksam nur mit Änderung von F-B | — |
| **Scheideweg §17** | 0c: Funding hoch → tieferer Rückgang der Breite (2 von 3 Epochen). **Dagegen** S1 verkehrt, P-U5 und Trendfilter §17.2: *„ein fester Anteil senkt die Tiefe besser als der Zeitpunkt“* | gemischt |
| **E-158** | Eine Größe nach ATR bremst ohne Ertragsverlust; nicht trennbar | dafür (ATR) |
| **2.689** | Im schwachen Regime (2025) ist der Sicherheitsabstand bei 72 h fast weg. **Pflichtfrage** | dafür, eher für F3-c |
| **E-247** | Ein getragenes W-IV wäre ein Signal in der Spalte **Führung**. Ehrliche Grenze: *Seltene Risiko- und Termin-Regeln erreichen die Messnorm vielleicht nicht.* Offen: ob W-IV O13 im Sinne von F-C berührt | — |
| **E-44, E-248, E-271** | Die Positionsgröße **rechnet** das System, die Werte sind deine Sache. Dein Satz: *„Kapitalschutz ist meine Angelegenheit und sollte nicht im Mittelpunkt stehen“*. H15: Entscheidung und Handlung liegen bei dir. Keine Handels-API (KS2). Den Platz „Risiko quer“ füllt **nur eine Regel, die trägt** | Rahmen |
| **E-165, E-247** | Risiko ist vorhersagbar **über die eigene ATR**, Richtung kaum | Rahmen |

**Was die Risikoseite verlangt (Vorgaben aus stehenden Regeln):**
- **Gepaarter Handlungsvergleich** (E-165): Risiko gesenkt **gegen** verlorene Chance, brutto. Ein reines Risikomaß ließe „senken“ fast immer
  gewinnen. Kosten für Schließen und Wiedereröffnen kommen nachgelagert (Regel 2). Ob die Niveau-Freigabe nach E-262 auch für eine
  Risikoregel gilt, klärt P3.
- **Abzug der ATR-Fortschreibung** (O53, E-196). Sonst misst man nur die ATR nach.
- **Riegel aus E-283**, besonders:
  - Riegel 4: Termine sind **schon gemessen** (O52, G7-S8, p59, Arm E-178). Das macht sie zu alten Kandidaten, nur über die Öffnung von
    E-156 durch dich und mit Reproduktion.
  - Riegel 9: Eine Risk-off-Episode dauert im Schnitt ≈ 22 Handelstage. Ein Fenster „ab Wechsel in Risk-off“ wird schnell zum Dauerzustand.
  - Riegel 3: Flut, Stablecoin-Mengen und Bilanzsprung sind wöchentlich und beim Hebel nur Information.
  - Riegel 5 und 6: E-200 A. Termine und Lage sind „gesehen“. Eine Bestätigung auf der Prüfzeit braucht bei Termintakt grob **ein Jahr**
    bis 20 Blöcke.
- **Schnelle Tageszustände** (Funding/Carry aus W-IV) sind schon nach F-B neue Information. Sie werden gleich behandelt wie Lage-Ereignisse,
  Kandidaten über K (F11).
- **Spot:** Eine Schutz- oder Größenregel ist ein Kandidat in K, gemessen gegen Halten mit Entnahme bzw. die Bodenlogik (E-270, E-271).
- **Ausgabeort** (Mail, H15, Statusseite) → F8/O.

| Option | Inhalt | Auswirkung |
|---|---|---|
| **F3-a** — Risikoseite bleibt gesperrt | Die Ereignisroute gilt nur für Einstieg und Meiden. W-IV darf gemessen, aber nicht angewendet werden | Schutz bleibt die ATR des Assets (2.681), dazu H15 (Information im Halten) und Z-3 (Alarm). Der Platz „Risiko quer“ bleibt im Hebel leer, auch wenn W-IV trägt; dann bräuchte es eine neue Entscheidung. Deine Haltung vom 01.10. bleibt ganz |
| **F3-b** — **Risikoseite wie Ereignisroute** *(Empfehlung)* | An einem Lage-Ereignis oder schnellen Tageszustand darf eine Regel empfehlen, **eine laufende Position zu senken oder zu schließen** (Hebel Long/Short; im Spot die Größe). Das gilt **erst, wenn sie trägt** (gepaarter Vergleich, Abzug ATR, Riegel E-283). Nicht aus dem Dauerzustand. Entscheidung und Handlung bleiben bei dir | Öffnet deine Haltung vom 01.10. („in den laufenden Trades selbst bewerten“) **für laufende Trades an Ereignissen**, nur gemessen; für den Dauerzustand bleibt sie. Bis eine Messung trägt, ändert sich **nichts**. Die Aussicht ist nüchtern: gemischt (E-196), p59 F2 nicht belegt, seltene Regeln erreichen die Messnorm vielleicht nicht (E-247) |
| **F3-c** — auch aus dem Dauerzustand | zusätzlich z. B. „im Risk-off oder Bärenmarkt grundsätzlich tiefere Hebelstufe“, wenn gemessen | Spricht dafür: 2.689 (schwaches Regime 2025, Abstand fast weg). Spricht dagegen: Die Stichprobe ist die Zahl der Episoden (1–2), O53 „nicht belegt“. Ändert deine Haltung vom 01.10. auch für den Dauerzustand |
| **F3-d** — nur Bewertung | Keine Risikoregel. Lage-Ereignisse kommen als **Rückblick mit Fallzahl** („nach FOMC lag die 2-h-Schwankung in x von n Fällen über …“), wie heute O52 in der REGEL0-Mail. **Du gewichtest** in den laufenden Trades | Entspricht deiner Haltung vom 01.10. und E-44 („Kapitalschutz ist meine Angelegenheit“). Kein Platz für eine gemessene Risikoregel |
| **F3-e** — zurückstellen | F-B bleibt für die Risikoseite, Wiedervorlage nach einem W-IV-Befund | Kostet nichts. Eine getragene W-IV-Regel bräuchte dann noch eine Entscheidung |

**Empfehlung F3-b**, weil:
1. sie **nichts kostet**, bis eine Messung trägt. Am Betrieb ändert sich vorher nichts;
2. sie folgerichtig zu E-283 ist. Ohne sie dürfte eine Regel an einem Ereignis zwar einsteigen, aber nicht bremsen;
3. Entscheidung und Handlung bei dir bleiben (E-44, H15); das System **empfiehlt** nur;
4. der Dauerzustand ausgeschlossen bleibt (O53, Episodenzahl).

⚠ **Ehrlich dazu:** 2.681 spricht eher **gegen** zusätzliche Risikomerkmale. p59 F2 fand keinen Termin-Effekt als Gewicht. Die Aussicht, dass
W-IV trägt, ist **gemischt**. F3-b hält die Tür offen, mehr nicht.

**Danach als eigene Frage (F3.2):** Darf eine Risikoregel **vor** einem angekündigten Termin wirken, ohne dessen Inhalt zu kennen? Das ist die
nützliche Form nach p59 (der Ausschlag liegt in den ersten 2 h) und W-XV Punkt 4. E-283 nennt so etwas aber „nahe am Takt“. Verwandt mit
Scheideweg E1.

**Was F3 nicht entscheidet:** welche Ereignisse Risiko-Kandidaten werden (→ K), den Messplan W-IV samt eigenem Ja (→ P3), den Ausgabeort (→ F8/O)
und die offene Frage W-IV ↔ O13 (E-247 → K).

---

## 8. Entscheidung F3.2 — darf ein angekündigter Termin schon VOR seinem Inhalt auf laufende Hebel-Positionen wirken? (17.12.2026)

**Fassung 2 nach Regelprüfung (17.12.).**

✔ **Entschieden 17.12.: T-b → E-285.** Vor dem Inhalt nur Senken/Schließen laufender Hebel-Positionen, nur gemessen; kein Meiden, kein Auslöser, nicht Spot; Lesart 15.10. (Richtung) bestätigt. Offen: F3.3, F8.

**Die Frage:**
- Nach E-283 ist der Auslöser eines Termins die **neue Information am Termin**. Eine Regel „an jedem Termin ohne Inhaltsbedingung“ bleibt
  **nahe am Takt**.
- Darf eine gemessene Regel trotzdem **vorher** zum Senken oder Schließen einer **laufenden Hebel-Position** raten, nur weil ein Termin
  **angekündigt** ist (z. B. „FOMC morgen 20 Uhr MEZ“)?
- Das wäre eine **ausdrückliche Präzisierung von E-283** für die Risikoseite.

**Bestand (an der Quelle gelesen):**

| Beleg | Inhalt |
|---|---|
| **p59 F1** (Schritt 7 §23.53) | In den **2 h ab** Termin schwankt BTC stärker: CPI ×1,83, Arbeitsmarkt ×1,49, FOMC ×2,28, alle ×1,80. p < 0,001, Vorprüfung, nicht registriert, **nur BTC, nur USA**. Über 24 h nur ×1,10, am Tagesschluss FOMC 1,12x, CPI 0,91x (M §9.2) |
| **14.10.** (§23.54, **ein Fall**) | −2,0 % in 2 h, davon etwa die Hälfte in 15 min. Systematisch gemessen ist nur das 2-h-Fenster |
| **p59 F2** | Termin im 24-h-Fenster eines REGEL0-Einstiegs: **nicht belegt**, blind unter ≈ 10 Pp. *„Kein Gate, kein Gewicht“*. Das Vorzeichen wechselt je Jahr |
| **p59 F3** | Die Empfindlichkeit auf die Überraschung (ΔDGS2) ist bis 2025 klar, 2026 nicht mehr erkennbar |
| **W-XV Punkt 4** (Scheideweg §13, E-192 → W-IV E-196) | *„Hebel: offene Position **vor** CPI/FOMC schließen oder verkleinern“*: gegen das Risiko (tiefster Stand, Stop-Treffer), nicht für die Rendite. ~100 Termine → **Auflösung gering** |
| **O52** (gebaut, `agent/termin_fakt.py`) | Fakt mit Wert in der REGEL0-Mail: Termin im Fenster ab 2 h vor dem Einstieg bis zum Ausstieg, Ortszeit Wien (MEZ/MESZ), Faktor je Art (1,8 / 1,5 / 2,3), Messlage 127 Termine. **Du entscheidest** |
| **E-178** | Arm „Termin ≤ 1 T“, Tagesrendite H = 1, 122 T, ≈ 71 Blöcke (USA) |
| **2.681** | Über die ATR zum Einstieg hinaus trug bisher **kein** Risikomerkmal |
| **Kalender K5** (`Recherche_Neue_Ansaetze_22_10.md` M5) | Die „Drift vor FOMC“ ist in den USA seit 2015 verschwunden → verworfen |
| **Dein Satz 15.10.** | *„CPI … als Terminangabe relativ sinnfrei ohne Werte – was soll man bewerten, wenn man weiß, in 2 Tagen ist FOMC?“* |

**Fachliche Einordnung:**
- **Kein Takt des Systems:** Ein angekündigter Makro-Termin ist eine externe, datierte Information (bekannt am = Ankündigung).
- **Was vorab bekannt ist:** nur **„die Schwankung steigt gleich“** (p59 F1), **nicht** die Richtung (F2, F3). Ob diese Schwankung **über die
  ATR hinaus** Risiko trägt, ist **offen** (2.681, ×1,10 über 24 h).
- **Daraus die Trennung:**
  - Senken oder Schließen **laufender** Positionen braucht nur die Schwankung.
  - Ein **Auslöser** bräuchte die Richtung.
  - **Meiden** (keine neue Position vor dem Termin) ist nach E-224 Einstiegsseite. Es ist schon gemessen (p59 F2, nicht belegt), und eine
    Sperre lohnt nur bei Umkehr (Riegel 8). **Meiden ist darum nicht Teil der Empfehlung.**
- **Geltungsbereich:** Hebel Long und Short. **Nicht Spot**: Ein 2-h-Ausschlag ist für Monatshorizonte unerheblich, und eine ausgesetzte Sparrate
  berührt E-148/E-132.
- ⚠ **Lesart deines Satzes vom 15.10.:** Ich lese ihn als Aussage über die **Richtung**. Dafür spricht, dass du O52 samt gemessenem Ausschlag
  mit „OK“ angenommen hast. Wörtlich spricht er eher **gegen** jede Wirkung vor dem Inhalt. Mit der Wahl von T-b bestätigst du meine Lesart.

**Riegel (Vorgaben, zusätzlich zu E-283/E-284):**
- **Fenster:** Die Obergrenze ist widersprechbar ≤ 1 T. Geometrie und Fenster setzt P3. Die Messung ist **stündlich**, Zielgröße
  Liquidationsnähe/MAE wie W-IV, nicht die Tagesrendite.
- **Ausführung von Hand** (keine Handels-API, H15): mit realistischer Vorlaufzeit messen.
- **Nullwelt:**
  - zur selben Uhrzeit an Werktagen ohne Termin (p59);
  - Selbsttest mit **Ballung** vor dem ersten Blick (Riegel 2, Termine ballen sich);
  - Holm über Terminarten × Handlungen × Fenster (Riegel 6).
- **Abdeckung:** Der **Anteil der Werktage im Fenster** wird ausgewiesen und begrenzt (Riegel 9). Sonst wird „vor jedem Termin aller Regionen“
  zum Dauerzustand. Termine mehrerer Regionen im selben Block zählen einmal (Riegel 10).
- **Regel 3:** marktweit, kein stärkeres Senken nach Beta.
- **Kalender:**
  - Kalender wie er **damals** galt, mit Uhrzeit UTC je Region samt Sommer-/Winterzeit; USA und EU stellen an verschiedenen Tagen um,
    Japan und China nicht.
  - Außerplanmäßige Sitzungen haben kein Vorfenster. Sie fallen aus Terminmenge und Nullwelt und laufen über Schock/Ereignis (E-279).
  - FOMC-Liste: `agent/cycles.py` reicht bis 12/2027 (vorläufig) und braucht **jährliche Pflege**.
- **Datenlage:** Zielbild sind alle Regionen (V38), **heute erhoben nur USA** (CPI und NFP über FRED, FOMC über die Liste). Die Kalender der
  übrigen Regionen sind Bau. Abdeckung je genutzter Region vor dem Betrieb (F9).
- **Alte Kandidaten:** Termine sind gesehen und gemessen → Riegel 4/5. Eine Bestätigung auf der Prüfzeit braucht grob ein Jahr bis 20 Blöcke.

| Option | Inhalt | Auswirkung |
|---|---|---|
| **T-a** — nur nach dem Inhalt | Regeln erst am veröffentlichten Wert bzw. Entscheid. Vorher bleibt der Termin Fakt mit Wert (O52) | Entspricht wörtlich E-283 und deinem Satz vom 15.10. W-XV Punkt 4 darf gemessen, aber **nicht angewendet** werden. Eine Risikoregel nach dem Wert käme meist zu spät |
| **T-b** — **vorher nur Senken/Schließen laufender Hebel-Positionen** *(Empfehlung)* | Ein angekündigter Termin darf in einem vorab festen Fenster eine **Risikoregel** für **laufende** Hebel-Positionen tragen. **Kein Meiden, kein Auslöser, nicht Spot.** Gilt erst, wenn gemessen (E-284). Präzisiert E-283 „Termin und Takt“ ausdrücklich | W-XV Punkt 4 bleibt als Teil von W-IV anwendbar, sobald es trägt. Bis dahin ändert sich nichts; O52 bleibt. Die Aussicht ist nüchtern: 2.681 und p59 F2 sprechen dagegen, die Auflösung ist gering |
| **T-b weit** — zusätzlich Meiden | wie T-b, dazu keine neue Position im Fenster (E-224: nur mit Heute-Stufe Signal) | Erweitert die Einstiegsseite von E-283. Meiden ist mit p59 F2 schon gemessen und nicht belegt |
| **T-c** — vorher auch Auslöser | Einstiege vor einem Termin, etwa die „Drift vor FOMC“ | Richtung ohne Inhalt, nahe am Takt. Die Drift ist in den USA seit 2015 verschwunden (K5 verworfen) |
| **T-d** — je Terminart in K | keine allgemeine Regel | Terminarten unterscheiden sich wirklich: BoJ ohne feste Uhrzeit, PBoC teils unangekündigt. K müsste dieselbe Abwägung jedes Mal neu vorlegen |
| **T-e** — zurückstellen bis zum W-IV-Befund | W-IV darf gemessen werden (E-196). Die Anwendung vor dem Termin wird erst danach entschieden | Kostet nichts. Die Frage kommt dann mit Daten wieder |

**Empfehlung T-b**, weil:
1. vorab eine Größe bekannt ist, die Schwankung (p59 F1). Ob sie über die ATR hinaus trägt, klärt **die Messung**; T-b hält dafür nur die Tür offen;
2. die Richtung vorab unbekannt ist. Deshalb kein Auslöser und kein Meiden;
3. eine Regel erst nach dem Wert zu spät käme; gemessen ist der Ausschlag in den 2 h ab Termin;
4. sich vor einer Messung nichts ändert und alle Riegel bleiben.

**Danach als eigene Frage (F3.3):** Gilt dieselbe Logik für **periodische Krypto-Termine** (Optionsverfall, Funding-Abrechnung alle 8 h)? Vorab sind
sie strukturell gleich: angekündigt, Schwankung bekannt, Richtung nicht. Scheideweg E1 legt das in deine Hand.

**Was F3.2 nicht entscheidet:** ob W-IV trägt (→ P3 mit eigenem Ja), welche Termine einzeln (→ K), Fenster und Geometrie (→ P3) und den
Ausgabeort (→ F8/O).

---

## 9. Nutzer-Hinweis 17.12. und Entscheidung F3.3 — periodische Krypto-Termine

**Fassung 2 nach Regelprüfung (17.12.).**

✔ **9.1 → E-286 (Vorgabe). 9.2 entschieden 17.12.: K-b′ → E-287** (Nutzer: „ja eher wie K-b“). Einordnung (Häufigkeit + gemessene Schwankung; Tägliches/Wöchentliches/Abrechnung = Takt; Funding-Höhe/OI → K) war fachlich eindeutig; echte Entscheidung nur „Tür zur Messung offen“. Ab jetzt trennt jede Vorlage **Einordnung** und **Entscheidung** (E-287).

### 9.1 Hinweis → Vorgabe E-286

> *„wichtig ist das die Information und die Bewertung vorliegen - was zu tun ist kann ich dann entscheiden.“* (17.12.)

Ich lese den Hinweis als Aussage über die **Ausgabe des Systems**, gültig für ganz F (Hinweise verallgemeinern, 16.12.). Festgehalten ist er als
**E-286 (Vorgabe, widersprechbar)**:

- **Zu jedem Ereignis** der Lage, Termine eingeschlossen, liegen **Information** und **Bewertung** vor:
  - Information: was, wann mit Uhrzeit, Größe.
  - Bewertung: Rückblick mit Fallzahl, E-223/E-277, Vorbehalt „ungeprüft“.
  - Das gilt **auch ohne tragende Regel**. Reine Takt-Zeitpunkte bekommen keine eigene Bewertung.
- **Bewertung je Assetklasse** (E-277); **je Asset nur als Information** (E-282). Beim Hebel ordnet sie nie je Asset (Regel 3, Riegel 7).
- **Mindestfallzahl:** Die Fallzahl wird immer genannt. Unter einer Grenze heißt es „Einzelfall/zu wenige Fälle, keine Bewertung“; die Grenze
  wird in P3 vorab gesetzt. Fehlt eine Quelle, gilt die Lückenregel (M §9.3).
- **Wo die Historie heute fehlt** (ehrlich):
  - Termine außerhalb der USA (Kalender = Bau);
  - Kryptophasen-Wechsel (1–2 Fälle);
  - Schock/Krise und Depeg (sehr wenige);
  - BoJ-Zinsschritt (Bau);
  - Wöchentliches (wenige Episoden);
  - Größe des Optionsverfalls (keine Historie);
  - Funding je Abrechnung (nicht geladen);
  - Altcoin-Stundenkurse erst ab 2023.
- **Wo die Bewertung entsteht:** am Desktop als feste Werte mit „gemessen bis“, ohne Vorgriff (Muster O52, `termin_fakt.py`). Am Notebook fehlt
  die Messbasis. Gebaut wird in P3; in P2 wird nichts gerechnet (E-216).
- **Eine Regel ist nur Empfehlung, die Handlung ist deine** (wie E-283 bis E-285).
  - Eine Sperre bleibt **sichtbar** („unterdrückt wegen …“) und wirkt nie still.
  - **Das Ziel bleibt Signal** (E-223, E-247, E-251; dein Satz 24.11.: *„kein System ohne Signale“*). F3-b und T-b gelten unverändert.
- **F8:** Der Hinweis legt den **Inhalt** fest. Der **Ausgabeort** bleibt nach E-223 der Zusatz in einer Handlungsmail oder die Statusseite.
  Eine **eigene** Mail wäre eine Ausnahme von E-223 und bleibt deine Frage in F8.

### 9.2 F3.3 — Monats- und Quartalsverfall: Ereignis wie der CPI oder Takt?

**Woher die Frage kommt:**
- Scheideweg E1 legt sie in deine Hand: *„… ein Ereignis ist und kein Takt, entscheidest du“*.
- E-283 hatte den Ort auf K gelegt, *„sobald ein solcher Kandidat ansteht“*. Der Optionsverfall hat im Katalog §20 keine K-Nummer. F3.3 holt
  die Frage deshalb nach F, damit die Linie aus E-285 einheitlich bleibt.

**Bestand (an der Quelle gelesen):**

| Beleg | Inhalt |
|---|---|
| **`agent/anlass_kalender.py`** (gebaut 20.08.) | Zeigte den Optionsverfall (Deribit, nur BTC/ETH) als Fakt, **bis die Kette am 05.10. angehalten wurde** (`spot_kette_angehalten`, E-67). **Heute steht er in keiner Mail**; die REGEL0-Mail nutzt `termin_fakt.py`, dort gibt es keinen Verfall. **Aufgezeichnet wird nichts.** „Groß“ heißt: mehr als das **Doppelte des Medians** aller Verfälle der nächsten 30 T (die täglichen eingeschlossen). Gesetzt als Anzeigeschwelle, ohne Kursmessung |
| **Deribit** | tägliche, wöchentliche, Monats- (letzter Freitag) und Quartalsverfälle, je 08:00 UTC. Die offenen Kontrakte gibt es frei nur **aktuell**. Wegen der täglichen Verfälle überschreitet der Monatsverfall die „Faktor 2“-Grenze vermutlich regelmäßig; die Größe fiele damit weitgehend mit dem Kalender zusammen |
| **Funding** | Abrechnung alle 8 h (00, 08, 16 UTC; je Symbol teils umgestellt, K4). `funding_historie.db`: **nur Tageswerte**, 302 Symbole, 2019-09 bis 2026-08, nur am Desktop. Werte je Abrechnung frei (data.binance.vision), **nicht geladen** |
| **Katalog-K5 (W-XVIII)** | Abrechnungsstunde: *„die Stunde ist Ausführungszeit, das Signal die Funding-Höhe“*. Nie gemessen, Aussicht gering. **K3** (Deckel, nur aktuell frei) gering; **K4** (Intervall umgestellt) „unbekannt, wenige Fälle“ |
| **2.665** | Funding Vortag ≥ P95 als **Sperre** (Einstiegsseite, Meiden). Befund, nicht registriert; 2022 nicht prüfbar (2.666); Funding liegt an der Nachweisgrenze |
| **K15 / 2.666** | Die Stunde 00:00 UTC ist zugleich Funding-Abrechnung und Tageswechsel. Tagesmerkmale **kleben** an dieser Stunde. Um 08:00 UTC fallen Verfall und Abrechnung zusammen |
| **Messung** | **keine** zur Schwankung um Verfall oder Abrechnung. Recherche 26.10.: Stunden-, Wochentags- und Sessionseffekte „verschwunden, Regel 1“ verworfen. E1: *„die großen sind bekannt und abgeschöpft“* |

**Einordnung:**
- **Wo die Grenze liegt:** Nicht „Inhalt gegen Uhrzeit“, sondern **Häufigkeit (Riegel 9) und gemessene Schwankung**.
  - Makro-Termine sind selten (rund 100), ihre Schwankung ist gemessen (p59 F1). Deshalb lässt E-285 sie ohne Inhalt zu.
  - Tägliche und wöchentliche Verfälle und Abrechnungen alle 8 h sind so häufig, dass ein Fenster davor zum **Dauerzustand** würde. Das ist
    Takt, **nicht zulässig**.
  - Ein **Monats- oder Quartalsverfall** ist so periodisch und so selten wie der CPI. Genau hier liegt die echte Frage.
- **Funding-Höhe und OI-Größe** sind vorab bekannte **Tageszustände** → K (F11). Sie sind kein „Inhalt am Termin“ im Sinn von E-283. Funding
  bleibt zudem über Tage hoch: Ein Fenster vor jeder Abrechnung deckt den Zustand ab (Riegel 9).
- **Messbar ohne neue Daten:** Die Verfallstage sind historisch bekannt, Stundenkurse gibt es ab 2023. Das sind rund 47 Monatsverfälle, also
  über 20 Blöcke; Quartale allein blieben unter 20. Der Verfall ist **nie gemessen**, also kein alter Kandidat (Riegel 4).

| Option | Inhalt | Auswirkung |
|---|---|---|
| **K-a** — Verfall nur Information + Bewertung | Monats- und Quartalsverfall erscheinen mit Datum, Uhrzeit und Rückblick (E-286), **ohne Regelplatz**. Funding-Höhe → K | Nüchtern: nichts gemessen, Literatur dagegen. Eine spätere Regel bräuchte eine neue Entscheidung. Dein Hinweis ist erfüllt |
| **K-b′** — **Monats-/Quartalsverfall wie E-285** *(Empfehlung, knapp)* | Der Verfall nach **Kalender** (ohne Größe) zählt wie ein Makro-Termin: vor ihm darf eine gemessene Regel zum **Senken/Schließen laufender Hebel-Positionen** raten. Kein Meiden, kein Auslöser, nicht Spot. Information + Bewertung immer (E-286). Tägliche und wöchentliche Verfälle sowie Abrechnungen bleiben Takt; Funding-Höhe → K | Gleiche Linie wie T-b. Messbar mit vorhandenen Daten (rund 47 Fälle). Vor einer Messung ändert sich nichts. Offen für P3: nur BTC/ETH-Positionen oder alle. Riegel: K15 vor jeder Messung um 08:00 klären; Nullwelt 08:00 UTC an Tagen ohne Monatsverfall |
| **K-d** — je Kandidat in K | Bestand aus E-283 | K legt dieselbe Abwägung später je Kandidat vor |
| *K-c — jeder Verfall, jede Abrechnung als Ereignis* | — | **nicht zulässig** (Regel 1, Riegel 9); nur der Vollständigkeit halber genannt |

**Empfehlung K-b′, knapp vor K-a**, weil:
1. ein Monatsverfall in Häufigkeit und Ankündigung einem CPI-Termin gleicht. Nach E-285 wäre es ungleich, ihn anders zu behandeln;
2. er **ohne neue Daten** messbar ist und kein alter Kandidat ist;
3. sich vor einer Messung nichts ändert und dein Hinweis (E-286) erfüllt ist.

⚠ **Für K-a spricht genauso viel:** Es ist nichts gemessen, und die Literatur hält Kalendereffekte für abgeschöpft. Der Unterschied ist nur, ob
die Tür für eine Messung offen bleibt.

**Was F3.3 nicht entscheidet:** Fenster, Nullwelt und Bezug (→ P3), Funding-Höhe und OI-Größe (→ K), den Ausgabeort (→ F8).

---

## 10. F8 — eigene Mail für Lage-Ereignisse? (17.12.2026, Fassung 2 nach Gegenprüfung)

Aufbau nach E-287: erst **fachlich vorgegeben** (keine Entscheidung für dich), dann **deine Entscheidung**.

### 10.1 Bestand

| Quelle | Inhalt |
|---|---|
| **E-286** | Zu jedem Ereignis liegen **Information + Bewertung** vor, auch ohne Regel. Die Handlung entscheidest du |
| **E-223** (deine Entscheidung 06.12.) | Bewertung und Information erscheinen **nie als eigene Mail und nie nur in der GUI**: als Zusatz einer Handlungsmail **oder** auf der Statusseite |
| **Ausnahmen bisher, je einzeln gefragt** | Spot Kern: Wechselmail (E-228), K1-/K2-Verkauf (E-232, E-237), „bereithalten“ (E-235), „einsetzen“ (E-276). Hebel: H15 bei Liquidationsnähe (E-248, E-255). Spot Alt: **Season-Ampel-Mail** nur beim Wechsel in eine Stufe **mit Handlung** (V5, E-124). **Gemeinsam:** selten, und jede betrifft eine Handlung an Bestand oder Plan |
| **Z-3** (E-210, E-277 V31) | Bestehender Alarm mit Handlung „Bestand und offene Hebel prüfen“. Die Spannung zu „jede Mail eine Handlung“ ist **gemildert, nicht aufgelöst** |
| **Memory** | *Jede Mail eine Handlung* · *Information nie nur in die GUI* (Statusseite gilt) |
| **Häufigkeit** (M §5 bis §7) | Kryptophasen-Wechsel: im Mittel rund 2 je Jahr, in Übergangsjahren bis 8; 4 Rückfälle in 6 Episoden (3 Episoden betroffen, 2026 offen). Schock/Krise: 0,6–1,0 Episoden je Jahr **je Reihe** (über alle Reihen mehrere), Krise seltener (USA 5-mal seit 1993). Risk-on/off USA: 21 Episoden seit 2023. Termine: Dutzende je Jahr |
| **EURCV** | Dein Bestand und das Hebel-Eigenkapital liegen in EURCV (E-270). Die Depeg-Definition aus E-282 erfasst nur große **USD**-Stablecoins (≤ 0,98 USD), **EURCV nicht** |

### 10.2 Fachlich vorgegeben (keine Entscheidung für dich)

1. **Mit tragender Regel** ist die Mail ein **Signal**, also eine Handlungsmail. F8 betrifft sie nicht.
2. **Keine eigene Mail** für **Termine**, **Risk-on/off**, **Geldpolitik**, **Konjunktur/Gegenlauf** und **Stablecoin-Mengen**. Es wären Dutzende im
   Jahr ohne Handlung („jede Mail eine Handlung“, E-223).
3. **Jede Kennzeichnung als Mail** (bisher Option M3) ist damit **nicht zulässig**.
4. **„Ob die Lage es zulässt“:** Die Mail gibt **kein Urteil** „lässt zu / lässt nicht zu“ (Regel 4, E-283). Sie zeigt Lage + Bewertung. „Unterdrückt
   wegen …“ erscheint nur bei einer **gemessenen** Ereignissperre (E-286).
5. **Wo die Information sonst steht:** Information + Bewertung zu allen Ereignissen sind im **Phasenbild der Statusseite** verfügbar (Bau P3; heute
   gibt es dort weder Kalender noch Phasenbild). Ob und wie sie in Handlungsmails stehen, entscheidet **O**.
6. **EURCV-Depeg** ist ein Ereignis an **deinem eigenen Bestand** und gehört damit in die Alarmklasse (Muster Z-3/V31). Die Definition (Bezug EUR,
   Schwelle, Quelle) fehlt noch → M-Nachtrag/Bau, Parameter P3. Ein **marktweiter** Depeg großer USD-Stablecoins ist eine Unterart von Schock
   (E-282).
7. **Kapitulation** hat ihre Mails schon (Spot Kern, E-235/E-276).

### 10.3 Deine Entscheidung — welche seltenen, großen Ereignisse bekommen eine eigene Mail?

Übrig sind **Schock/Krise** (samt marktweitem Depeg), **EURCV-Depeg**, **Wechsel der Kryptophase** und **Liquiditätsflut/QE** (dein Beispiel
16.12.). Das ist eine echte Wahl: E-223 war deine Entscheidung, jede Ausnahme wurde einzeln gefragt, und Rechtzeitigkeit gegen Mailmenge ist eine
Frage deiner Vorliebe.

| Option | Inhalt | Auswirkung |
|---|---|---|
| **M0** — keine eigene Mail | alles nur Phasenbild bzw. Zusatz (E-223 rein) | Kein Mehr an Mails. Ein Schock oder EURCV-Depeg zwischen zwei Handlungsmails steht nur auf der Statusseite |
| **M1b** — nur bei Betroffenheit | Lage-Alarm bei Schock/Krise **nur bei offener Hebel-Position**; EURCV-Depeg immer (Bestand) | Am nächsten an „jede Mail eine Handlung“ (Muster: Mails, die ohne offene Position nicht kommen). Ein Schock ohne offenen Hebel erreicht dich nur über die Statusseite |
| **M1** — **Lage-Alarm bei Schock/Krise und EURCV-Depeg** *(Empfehlung)* | eigene Mail wie Z-3: Information + Bewertung + Lage deines Bestands, Handlung **„Bestand und offene Hebel prüfen“** (V31). Keine Empfehlung ohne tragende Regel | Wenige Mails im Jahr (welche Reihen zählen → P3). Du erfährst es sofort, die Handlung bleibt deine. Phasenwechsel und Flut stehen im Phasenbild |
| **M2** — M1 + reine Informationsmail bei Phasenwechsel und Flut | zusätzlich Mail beim Wechsel der Kryptophase und bei Liquiditätsflut, Information + Bewertung je Assetklasse | Die **erste reine Informationsmail**, eine bewusste Abweichung von „jede Mail eine Handlung“: Kein Phasenwechsel hat in einer Zeile eine Handlung (Hebel: Information E-283; Spot Kern hängt an q; Spot Alt hat die Season-Ampel). Rund 2 und mehr im Jahr, mit Rückfällen (4 in 6 Episoden) |

**Empfehlung M1**, weil:
1. Schock und EURCV-Depeg die beiden Ereignisse mit **unmittelbarem Bezug zu deinem Bestand** sind. Sie folgen damit dem Muster aller bisherigen
   Ausnahmen;
2. die Handlung „Bestand und offene Hebel prüfen“ (V31) die Mail zu einer **Handlungsmail** macht, wie bei Z-3;
3. dein Satz vom 16.12. („wo und wann wir uns im Markt befinden“) und dein Hinweis vom 17.12. („vorliegen“) über das Phasenbild erfüllt sind, ohne
   reine Informationsmails;
4. Phasenwechsel ohne Handlung und mit häufigen Rückfällen sonst Fehlhinweise erzeugen würden.

**Was F8 nicht entscheidet:** Gestaltung und Zusatz in Handlungsmails (→ O), welche Schock-Reihen zählen und die EURCV-Schwelle (→ P3), Bau (→ P3).
**Nach F8 ist F abgeschlossen.**

---

## 11. Nutzer-Hinweis 17.12. zu F8 — Ereignis → Auswirkung je Horizont, Strategie und Kombination (Gesamtmenge)

**Fassung 2 nach Regelprüfung (17.12.).**

> *„Sehe hier mehrere Punkte - jede lageänderung oder Alarm kann eine potentielle Änderung der Strategie bedeuten. Wichtig wäre hier die korrekte
> Bewertung von Ereignis zur Auswirkung. JA die Informatin ist wichtig und sollte sich auf alle relevanten Punkte auswirken bzw. fachlich korrekt
> eingeordnet werden, je nach Zeithorizont und Kombination. z.B. Schock Krise ist auch eine Chance, Spot kauf oder Enthebeln, kurzfiristige,
> mittelfristige bzw. längerfristige Liquiditätsaussichten, etc. die Gesamtmenge musst du kennen.“* (17.12.)

**Lesart:**
- Der Hinweis legt den **Inhalt** fest. Jede Lageänderung wird auf ihre **Auswirkung** eingeordnet, je Strategie, Zeithorizont und Kombination, mit
  **beiden Seiten** (Risiko und Chance). Die **Gesamtmenge** ist taxativ zu führen (11.1 bis 11.5 = **Vorgabe E-288**).
- Ob dafür eine **eigene Mail** kommt (Ausnahme von E-223, in E-286 der Frage F8 vorbehalten), sagt der Hinweis nicht eindeutig → **deine Entscheidung**
  (11.6).
- **Was bleibt:**
  - Regel 4: eine Lage allein ist keine Begründung. In der Mail steht je Strategie der **Stand der Regel** (z. B. „einsetzen: nicht ausgelöst,
    q = …“), nie „kaufen“ aus einem Fakt.
  - Signal nur, wo gemessen getragen.
  - Die Handlung liegt bei dir (E-286).
  - Keine Messung in P2 (E-216), Bau P3.

### 11.1 Gesamtmenge der Ereignisse (taxativ)

Ein **Ereignis** ist ein datierter **Wechsel** mit „bekannt am“ samt Uhrzeit, oder ein angekündigter Termin. Takt ist kein Ereignis (E-287). „Definition
fehlt“ heißt: Es ist kein Ereignis, bis M es definiert (M-Nachtrag); bis dahin nur Information.

| # | Ereignis | Herkunft | Häufigkeit (ehrlich) | Datenlage |
|---|---|---|---|---|
| L1 | **Kryptophase** wechselt: Bärenmarkt-Eintritt · Erholung · gefestigt · Aufwärts (Rekord) · Rückfall | E-278 | ~2 je Jahr, in Übergangsjahren bis 8 (2013); 4 Rückfälle in 6 Episoden | ✓ ab 2013 |
| L2 | **Krypto-Sturz** (Tages- oder 7-T-Rendite ≤ −3σ; Baustein E-229/E-230, §27.14) | E-229, §27.14 | 28 Episoden seit 2015, ~2 je Jahr (z. B. FTX 11/2022, 10/2025); Grenze nach dem Blick gesetzt | ✓ |
| L3 | **Zone q / Kapitulation** (Spot Kern; Lage des Assets, nicht F-B) | E-229, E-234, E-275 | je Bärenmarkt-Episode | ✓ · **eigene Mails bestehen** (E-228–E-276) |
| L4 | **Schock** (5-T ≤ −3σ) · **Krise** (20-T ≤ −3σ oder Bilanzsprung) · **Energieschock** (Öl ≥ +3σ); Leitreihen SPY, HYG, XLF, EZU, EWJ, EEM, WTI | E-279 | 0,6–1,0 je Jahr je Reihe; Krise selten (USA 5-mal seit 1993) | Leitreihen Yahoo (ROT): **nur Gegenprobe**, für Betrieb und Bewertung freie Quelle nötig (Bau) |
| L5 | **Liquiditätsflut** Beginn/Ende | E-279 | Episoden 2010–17 (LTRO, QE3, Abenomics, PSPP) und 2020–22; 2008/09 nicht erfasst | Fed/EZB wöchentlich, BoJ monatlich mit Verzug; am NB Bau |
| L6 | **Geldpolitik** je Notenbank: Zustandswechsel (Straffung · neutral · Lockerung) · **Zinsschritt** am Ankündigungstag · **Bilanzwechsel** (Ausweitung · flach · Abbau; z. B. QT-Ende 01.12.2025) | E-280 | Zinsschritte 10–20 je Jahr über 4 NB; Zustandswechsel wenige | Fed/EZB/BoE ✓, BoJ Bau |
| L7 | **Risikoappetit** je Region wechselt (Risk-on · neutral · Risk-off) | E-280 | USA 21 Episoden seit 2023 (~5–6 je Jahr) | Yahoo (ROT) wie L4 |
| L8 | **Konjunkturphase** (OECD-CLI) je Region · **Gegenlauf** (Straffung bei fallendem CLI) · **Nachzügler** (Lockerung im Aufschwung) | E-281 | **nicht gezählt** (über 7 Regionen eher 15–30 je Jahr) | monatlich mit Verzug; Echtzeitstand je Reihe prüfen |
| L9 | **Zinskurve** kehrt sich um / entinvertiert | E-283 F7 (M-c) | ~9 Inversionen in der Historie | ✓ FRED |
| L10 | **Stablecoin:** Depeg großer USD-Stablecoins · **EURCV-Depeg** (eigener Bestand) · Mengenflut/-schwund | E-282, §10.2 | Depeg sehr selten; Mengen wöchentlich | Depeg gegen USD **Bau**; EURCV **Definition fehlt** (M-Nachtrag) |
| L11 | **Termine** aller Regionen (V38) · Monats-/Quartalsverfall | V38, E-285, E-287 | Dutzende je Jahr | USA ✓, übrige Bau |
| L12 | **Season-Ampel** wechselt die Stufe | E-124, V5 | wenige je Jahr | ✓ · **eigene Mail besteht** (V5) |
| L13 | **Kumulation K-1 (Breite)**: Übertritt eines Anteils gleichgerichteter kleiner Wechsel über eine Grenze (§11.7) | E-289 | Episoden etwa je Zyklus; Bewertung meist „zu wenige Fälle“ | baut auf L6–L10 auf |

**Zuordnung aller übrigen Kennzeichnungen aus M (E-220, E-277 Teil A) — kein eigenes Ereignis, mit Grund und Ort:**

| Kennzeichnung | Einordnung | Ort |
|---|---|---|
| Fiskal/Politik, Zölle/Welthandel, Geopolitik | kein Zustand nach E-279 §6.3; nur **Herkunft** eines Schocks (L4). **Angekündigte Termine** (Wahlen, Zollfristen, Schuldenobergrenze) fehlen in V38 | Termine → V38-Nachtrag/K; Quelle GDELT nach E-177 |
| Inflation, Arbeitsmarkt, Wachstum als **Wechsel** | keine Wechseldefinition (Fassung 2 → K). Eine Überraschung braucht Konsensdaten, die nicht frei sind; Ersatz für Zinsen: 2-J-Rendite minus Zielsatz | veröffentlichter Wert unter L11 („Inhalt am Termin“); K |
| Dollar, Yen-Carry, Edelmetalle, Energie als Richtung | keine Wechseldefinition; Wirkungsbild-Kanäle sind **Information** („nicht geprüft“, E-282) | M-Nachtrag „Kanal-Richtung“ → dann Ereignis |
| Kredit/Bankenstress außerhalb USA, China-Immobilien, Treasury-Finanzierung | Teil von L4 (Leitreihe XLF/HYG) bzw. Information; ohne eigene Definition | M-Nachtrag/K |
| ETF-Flüsse, Börsenausfälle/Hacks, Regulierung (MiCA), Halving | nicht in M | Halving: Kalender = Takt (E-132). Übrige: M-Nachtrag bzw. K; Börse/Asset → Ereignisse je Asset (A1/S7) |
| Phasenbild-Zusätze (Volatilitätsregime, Breite, Dominanz, Kopplung BTC–Nasdaq) | Kann; keine Wechselregel | O/Bau; bis dahin Information |
| Tageszustände (Funding, OI) · Ereignisse je Asset · Drawdown Z-3 | nicht Lage | F11/K · Zeilen · Alarm V31 |

### 11.2 Zeithorizonte — Informationszeitpunkt und Wirkung getrennt

| Horizont der Wirkung | Spanne | Strategien | Liquidität |
|---|---|---|---|
| **kurz** | Stunden bis Tage | **Hebel** (nur Ereignisse, nur täglich Bekanntes, E-281/E-284) | **kurzfristig:** Repo/SOFR, Reserven, Netto-Liquidität täglich, TGA/QRA (M §9.3, Bau) |
| **mittel** | Wochen bis 3 Monate | Spot Alt (Season-Ampel, Kandidaten); Multiasset (→ E) | **mittelfristig:** Flut/Bilanz, Geldpolitik je NB, Stablecoin-Mengen |
| **lang** | Monate bis Zyklus | Spot Kern; Spot Alt B1/B4 (Typ lang, E-268/E-269); Multiasset (→ E) | **längerfristig:** nur **Information** (Stand, Richtung, Vor-/Nachläufer). Ab 3 M und über 12 M ist das kein Befund (E-281), also kein Rückblick mit Fallzahl |

- Der **Informationszeitpunkt** steht je Ereignis in 11.1 (täglich, wöchentlich, monatlich, mit Verzug).
- Ein Ereignis kann auf mehreren Horizonten mit **verschiedenem Vorzeichen** wirken. Beispiel Schock: kurz Risiko (enthebeln), lang möglicherweise
  Chance (Spot Kern, **wenn** Zone/Kapitulation nach eigener Regel).
- Beim Hebel wirkt Wöchentliches und Monatliches **nur als Information**. Eine Hebelstufe aus dem Dauerzustand wäre F3-c (nicht gewählt).

### 11.3 Handlungsarten je Strategie (taxativ)

| Strategie | Handlungen, auf die ein Ereignis wirken kann | Quelle |
|---|---|---|
| **Hebel Long** | einsteigen · meiden · Ausstieg/Haltedauer · **H15** bei Liquidationsnähe · senken/schließen (enthebeln) | E-225, E-247, E-248, E-284, E-285 |
| **Hebel Short** | wie Long. **Heute nicht ausführbar** (Bitpanda), deshalb keine Mail | E-222, E-252, E-255 |
| **Spot Kern** | Sparplan aussetzen/aufnehmen (still bis zur Freigabe) · bereithalten · einsetzen (nur an der Kapitulation) · Maximum/Pause-Raten · K1/K2 Verkauf · BTC-Vollausstieg | E-228–E-237, E-272, E-273, E-276, V24 |
| **Spot Alt** | Einstieg nach Season-Ampel/Kandidaten · Meiden (V32) · B1 Mitnahme · B3 (Ereignis je Asset) · B4 Abbau · Gewicht (V36) | E-124, E-267, V29–V32, V36 |
| **Multiasset** | → E (Handlungen und Horizont offen; auch Kurzes wie Zinsüberraschung, Ölschock, E-281) | G21 |
| **Bestand quer** | Bestand und offene Hebel prüfen (V31) · W-IV „Risiko quer“ (E-284) · Tauschstrecke EURCV (E-270) | V31, E-270, E-271, E-284 |

### 11.4 Kombinationen

- **Wie eingeordnet wird:** Ein Ereignis wird **im Kontext** der Dauerzustände eingeordnet (Kryptophase, Geldpolitik, Risikoappetit, Konjunktur,
  Flut). Diese gliedern **nur die Bewertung** und schalten keine Regel (E-283; F12 „je Ereignis“ bleibt).
- **Stufen, Regel vorab:**
  1. Ereignis allein.
  2. Ereignis × Kontext: **alle** Kontextachsen werden gezeigt (oder je Ereignisart eine feste Achse, vorab), **nie die auffälligste**. Die Zahl der
     gezeigten Zellen wird ausgewiesen.
  3. Benannte Kombinationen.
- **Fallzahl:** Gezählt werden **unabhängige Episoden bzw. Blöcke mit Fällen** (2.599, E-265, Riegel 9/10), nicht Ereignisse. Die Grenze wird je Stufe
  vorab in P3 gesetzt. Darunter steht „Information, zu wenige Fälle“; die Information liegt trotzdem vor (E-286).
- **Nullpunkt:** Jede Bewertung läuft gegen die **unbedingte Drift** im selben Zeitraum und Horizont, mit Band. Sonst misst sie vor allem das Regime
  (2.598, Faktor 12).
- **Benannte Kombinationen**, fachlich begründet, aber **gesehen 17.12.** (E-200 A); nur Bewertung, als Regel nur nach Riegel 4/5 mit Bestätigung auf der
  Prüfzeit:
  - Schock in Straffung gegen in Lockerung/Flut (2022 gegen 2020);
  - Gegenlauf;
  - Kapitulation mit/ohne einsetzende Lockerung;
  - Zinsschritt gegen die Erwartung (Erwartung über 2-J-Rendite minus Zielsatz; Fed-Funds-Futures nicht frei → Bau/K; Rechenweg für die Anzeige seit 18.12. IK §4.2.3, Maß für die Messung entscheidet K);
  - Risk-off in Krypto-Aufwärts gegen in Bärenmarkt;
  - Flut-Beginn im Bärenmarkt (Gegenfälle 2013–16, M §6.2).

  Ehrlich: Bei n = 1 gegen 1 fällt die Bewertung fast immer auf Stufe 1 zurück.

### 11.5 Die Bewertung (Inhalt, Bau P3)

- **Umfang:** je Ereignis × Horizont × Assetklasse (E-277). Rückblick mit Fallzahl gegen die Drift; beide Seiten; gepoolt über Regionen, wo fachlich
  gleich (V37); im Echtzeitstand (E-281); Messbasis am Desktop als feste Werte mit „gemessen bis“ (E-286).
- **Liquiditätsaussicht** kurz, mittel, lang nach 11.2: kurz und mittel Information + Bewertung, lang nur Information.
- **Je betroffener Strategie:** Handlungsart (11.3) und **Stand der Regel**. Signal nur, wo eine Regel trägt; sonst „Bewertung: …, Handlung bei dir“. Kein
  „lässt zu / lässt nicht zu“.
- **Quellen-Riegel:** Yahoo-Reihen (ROT) nie im Betrieb und nie als Bewertung in der Mail (E-282 Punkt 6). Für L4 und L7 braucht es eine freie Quelle.

### 11.6 Ausgabe — fachlich vorgegeben und deine Entscheidung

**Fachlich vorgegeben (keine Entscheidung für dich):**
1. Inhalt 11.1 bis 11.5 liegt immer im **Phasenbild der Statusseite** vor (E-286).
2. **Alarm sofort**, nicht gebündelt: Z-3 (V31) und **kurz wirkende Ereignisse bei offener Hebel-Position** (Muster H15; Tagesbündel käme zu spät, p59:
   2 h). Der **EURCV-Depeg** gehört nach Muster Z-3 dazu; als neue Ausnahme ist er **Lesart**, die Definition fehlt.
3. **Keine Mail** aus Meiden-Zeilen (E-224) und für Short (nicht ausführbar, E-252). Termine nur als Vorschau, Wirkung vor dem Termin nach E-285/E-287.
4. Die **Fallzahl entscheidet nie, ob gemailt wird**, nur ob „Bewertung“ oder „Information, zu wenige Fälle“ erscheint. Sonst fielen gerade die seltenen
   großen Ereignisse heraus.
5. Kommt am selben Tag eine Handlungsmail, steht die Lage als **Zusatz** darin (E-223), kein Doppelversand.
6. Gestaltung, Bündelungszeit und Reihenfolge → **O**.
7. **§10.2 Punkte 2 und 3** („keine eigene Mail für Risk-on/off …“, „jede Kennzeichnung nicht zulässig“) sind **ersetzt durch 11.6**. Ob häufige Wechsel
   eine Mail bekommen, ist die Entscheidung unten.

**Deine Entscheidung — welche Lageänderungen bekommen eine eigene Lage-Mail (Ausnahme von E-223)?**
- Echte Wahl: Abwägung **Rechtzeitigkeit gegen Mailmenge**. E-223 war deine Entscheidung, und jede Ausnahme wurde einzeln gefragt.
- Die Mengen sind **grobe Schätzungen, nicht gezählt**.

| Option | Inhalt | geschätzte Menge | Auswirkung |
|---|---|---|---|
| **A-c** — keine eigene Lage-Mail | nur Alarm (Punkt 2) + Phasenbild + Zusatz in Handlungsmails | Alarme selten | E-223 bleibt rein. Ein Schock ohne offene Position erreicht dich erst mit der nächsten Handlungsmail oder über die Statusseite |
| **A-a** — **seltene große Ereignisse** *(Empfehlung)* | Lage-Mail (gebündelt) bei Schock/Krise/Energieschock, Krypto-Sturz, Wechsel der Kryptophase, Flut Beginn/Ende, Depeg, Zustandswechsel der Geldpolitik (nicht jeder Zinsschritt), Gegenlauf Beginn/Ende, Kurvenumkehr; je Strategie Auswirkung + Stand der Regel | ~10–20 Maildays im Jahr | Erfüllt „jede Lageänderung kann die Strategie ändern“ für die Ereignisse, die mehrere Strategien zugleich treffen. Häufige Wechsel (Risk-on/off, Zinsschritte, CLI) stehen im Phasenbild und als Zusatz |
| **A-b** — auch häufige Wechsel | zusätzlich Risk-on/off, jeder Zinsschritt, CLI-Phasen, Stablecoin-Mengen im Tagesbündel | ~40–70 Maildays im Jahr (1–1,5 je Woche, in Krisen täglich) | Vollständig per Mail, aber die Spannung zu „jede Mail eine Handlung“ wird größer: „Strategie prüfen“ ist die schwächste Handlung (V31) |

**Empfehlung A-a**, weil:
1. die seltenen großen Ereignisse genau die sind, die du nennst („Schock Krise … Chance … Enthebeln … Liquiditätsaussichten“);
2. sie mehrere Strategien und Horizonte zugleich treffen, also wirklich eine Strategieprüfung auslösen;
3. die häufigen Wechsel nicht verloren gehen (Phasenbild, Zusatz);
4. die Menge überschaubar bleibt.

### 11.7 Entscheidung F8 (17.12.) und Kumulation

**Fassung 2 nach Regelprüfung.**

> *„ok  A-a eher selten und groß, bei Kumulation von kleineren Ereignissen welche zu einer neubewertung führen sollten oder fachlich als wichtige
> Auswirkung einzustufen sind wäre meiner Meinung nach auch eine relevante Information.“* (17.12.)

**Entschieden (Nutzer): A-a.** Eine eigene, gebündelte Lage-Mail kommt bei:
- Schock, Krise und Energieschock;
- Krypto-Sturz;
- Wechsel der Kryptophase;
- Flut Beginn/Ende;
- **marktweitem Depeg großer USD-Stablecoins**;
- Zustandswechsel der Geldpolitik (nicht jeder Zinsschritt);
- Gegenlauf Beginn/Ende;
- Kurvenumkehr.

Der EURCV-Depeg bleibt sofortiger Alarm (§11.6 Punkt 2). Die Mailmenge (~10–20 Maildays je Jahr) ist **geschätzt**; sie wird beim Bau ohne Blick auf
Kurse **gezählt**.

**Lesart (widersprechbar): Kumulation ist ebenfalls Anlass einer Lage-Mail.** Dein Zusatz nennt zwei Kriterien. Beide sind wie folgt finalisiert.

**K-1 Breite** — ein Ereignis (L13), messbare **Hilfsgröße** für „fachlich als wichtige Auswirkung einzustufen“:
- **Was:**
  - Es baut auf den globalen Zählungen auf, die es schon gibt (E-279/E-280: Zahl der Notenbanken bzw. Regionen je Zustand). Erweitert wird nur um die
    Achsen Risikoappetit, Bilanz, Konjunktur, Zinskurve und Stablecoin-Mengen. **Kein zweites Schema.**
  - Das Ereignis ist nur der **Übertritt** des Anteils gleichgerichteter Wechsel über eine Grenze, mit **Rücksetzschwelle** (Hysterese) und
    Mindestfrist bis zum nächsten Übertritt. Der Anteil der Tage über der Grenze wird ausgewiesen und begrenzt (Muster E-285). Gezählt wird je
    Episode. So wird das Fenster kein Dauerzustand (Riegel 9).
- **Bekannt am:** das späteste „bekannt am“ der beteiligten Wechsel, im **Echtzeitstand** (E-281).
- **Hebel:** K-1 enthält wöchentliche und monatliche Achsen, beim Hebel deshalb **nur Information**. Ein Hebel-Kandidat ginge nur aus täglich bekannten
  Achsen (Riegel 3).
- **Grund:** deine Vorgabe vom 17.12., **kein Befund**.
  - Die These „gleichgerichtete kleine Wechsel kündigen eine Wende an“ ist eine **ungeprüfte Hypothese**. Das Beispiel 2022 ist „gesehen 17.12.“
    (E-200 A). Die Mail sagt nie „Wende“; sie zeigt den Fakt und die Bewertung.
  - Fenster, Achsen, Richtung und Grenze werden vorab in P3 gesetzt (Riegel 1), mit Ballung im Selbsttest (Riegel 2). Als Regelkandidat gilt Holm über
    alle Varianten (Riegel 6). Signal nur über K nach E-283.
- **Lücke, offen ausgewiesen:** „Breite“ heißt Zahl und Gleichrichtung, „wichtige Auswirkung“ heißt Größe. Wenige, nicht gleichgerichtete Ereignisse mit
  großer gemeinsamer Wirkung erfasst K-1 nicht. Das leistet nur eine Zusammenführung (K-2).

**K-2 Neubewertung** — **nur Ausgabeanlass**, kein Ereignis aus L1–L13, ohne eigene Bewertung und **ohne Weg zum Regelkandidaten**:
- **Wann:** Die überwiegende Seite (Risiko ↔ Chance) je Strategie × Horizont wechselt.
  - Daran sind **mindestens 2** kleinere Ereignisse seit dem letzten Mailanlass beteiligt.
  - Der Wechsel liegt außerhalb des Bands, und es gilt eine Hysterese.
  - **Stufenwechsel** (Information ↔ Bewertung) **lösen nichts aus**: Die Fallzahl entscheidet nie über die Mail (§11.6 Punkt 4). Ein Wechsel zum
    Signal ist ohnehin eine Handlungsmail.
- **Voraussetzung fehlt, offen ausgewiesen:** §11.5 bewertet je **Ereignis**. Eine Zusammenführung mehrerer aktiver Ereignisse zu einer „überwiegenden
  Seite je Strategie“ ist **nirgends definiert**. Sie wäre eine ungemessene Gewichtung, zulässig nur als Information (Gesamtplan §4.0). Wer sie leistet
  (Regel, Rechnung, intelligente Komponente), ist offen → **P3** (siehe 11.8). Bis dahin ist K-2 **nicht baubar**.

**Menge, Auswahlregel vorab (ohne Blick auf Kurse):** Die Kumulationsanlässe zusammen liegen höchstens in der **Größenordnung von A-a**, abgeleitet aus
deinem „eher selten“. Trifft die gezählte Menge das nicht eindeutig, wirst du gefragt.

**Spannung, wie V31:** Der Handlungsbezug der Lage-Mails ist „Strategie prüfen“, die schwächste Handlung. Die Spannung zu „jede Mail eine Handlung“ ist
**gemildert, nicht aufgelöst**; mit A-a hast du sie angenommen.

**Damit ist F8 entschieden und F abgeschlossen.**
- F1: E-283
- F2, F4–F7, F9–F12: Vorgaben in E-283
- F3: E-284, mit F3.2 = E-285 und F3.3 = E-287
- F8: E-289
- F13: → E
- Vorgaben E-286, E-288, E-289

Die dabei erzeugten **M-Nachträge** stehen gesammelt in der Leistungsliste §8:
- EURCV-Definition
- Depeg gegen USD
- Kanal-Richtung
- Kredit außerhalb der USA
- Inflation/Arbeitsmarkt als Wechsel
- V38 politische Termine
- ETF-Flüsse/Hacks/MiCA
- freie Quelle für L4/L7

### 11.8 Nutzer-Hinweis 17.12.: intelligente Komponente statt stumpfer Regelabbildung

> *„… soll das System als flexibles und dynamisches System was eine intelligente Komponente (Ziel) mitbringen soll und keine stumpfe abbildung von
> Regeln und Parametern werden das hat nichts mit KI und dynamischer Bewertung zu tun (siehe Trichter, regel0) und funktioniert auch in der Praxis
> bisher defakto nicht. Das war nur ein Hinweis von mir damit es nicht vergessen wird.“*

**Einordnung (Leitlinie für P3, keine Entscheidung):**
- **Verwandt** mit dem Nutzerwort vom 28.10. (*„mir fehlt die Intelligenz in der Bewertung“*) und der Kernaussage vom 06.11. (mehrere Regeln je Lage).
  Der Hinweis **geht darüber hinaus**: 06.11. hieß „mehrere Regeln“, 17.12. heißt „**keine** stumpfe Abbildung von Regeln und Parametern“.
- **Die Spannung, offen vorgelegt und nicht jetzt aufgelöst:**
  - Du willst eine dynamische, KI-gestützte Einordnung.
  - Der Bestand sagt:
    - G7 (abgeschlossen 02.12., gemessen 09.11. und 15.11., Messplan §12): Sicht-Gutachten und das finale LLM tragen **auf diesen Fragen** nicht. S1 ist
      verkehrt, S7 nicht trennbar, S3/S8 ohne Befund, S2/S4 nie gemessen; Modell (U4) und Zeitraum (U7) sind offen (E-194).
    - Gesamtplan §3: LLM-Urteile über **dieselben** Zahlen trennen nicht; der Engpass ist die Information.
    - E-187: Das LLM bereitet auf und begründet, es urteilt **nicht** über die Zukunft.
- **Was bis P3 gilt:**
  - LLM-Urteile sind Information, bis eine Messung trägt (Gesamtplan §4.0, Ausweichregel).
  - Ob eine intelligente Komponente in P3 selbst **einordnet** (z. B. die Zusammenführung K-2) oder gar **auslöst**, entscheidet P3 mit eigener Messung;
    die Kontamination gilt weiter. Diese Leitlinie legt das nicht fest.
  - **Vorgemerkte Nutzerfrage für P3:** Darf die Einordnung bzw. Zusammenführung durch eine intelligente Komponente erfolgen (Öffnung von E-187, eigene
    Messung)?
- **Prüffrage an jede Vorlage ab jetzt:** *bildet das nur eine Regel ab, oder ordnet es ein?*
  - Selbst angewandt: K-1 ist eine Regelabbildung (Index über Grenze) und deshalb **nur Fakt-Auslöser einer Mail**. Das Einordnende ist der Inhalt der
    Mail (Auswirkung je Strategie, beide Seiten).
- **Dein Urteil zu Trichter/REGEL0** („funktioniert in der Praxis de facto nicht“) betrifft einen laufenden Betriebsteil. Es geht als **Eingang an R**
  (REGEL0-Wiedervorlage E-199, F10).

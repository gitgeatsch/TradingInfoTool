# Vorabfestlegung Trendfilter je Asset — Fassung 2 (19.11.2026)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Stand: GEMESSEN 20.11. 16:47 (genau einmal, §17): KEINE Form trägt — 8 entscheidbar, alle NICHT TRENNBAR; 12 NICHT ENTSCHEIDBAR. NIE wieder `--messung`.** **Voranalyse Endvermögen-Hinweis 20.11. (§18): Rang GEEICHT, Hinweis hält auf dem ganzen Fenster (BTC, ETH; Q4 F3 knapp) — Information über die DRIFT, nicht über die Schwankung; bei BTC ab 2023 nicht mehr; kein Befund (gesehene Daten).** Fassung 2.2 — Selbsttest 20.11. bestanden, gegengeprüft (§16). Werkzeug gebaut, Trockenlauf und Code-Prüfung (5 MUSS) eingearbeitet (§15). Fassung 2.1 — gegengeprüft 19.11., 4 MUSS und 9 SOLLTE eingearbeitet (§13). Nichts gemessen, kein Ertrag angesehen.
Messung erst nach Freigabe durch den Nutzer.** Löst
[Entwurf 1](Vorabfestlegung_Trendfilter_Gruppen_19_11.md) ab (dort §10: in jener Form nicht messbar). Nutzer 19.11.: *„Ja a aber
bin nicht glücklich mit dem ergebnis für grosse assets vor allem wenn man bedenkt dass bei einem Ansatz von btc 70 prozent eth zB
10 sol 5 und rest 15 ist das problematisch“*.

## 0. Worum es geht, in sechs Sätzen

1. Die Frage bleibt: **Senkt eine feste Trendregel den Absturz eines Bestands — und bei welchen Werten** (BTC · große Altcoins ·
   übrige)? Das ist eine **Bremse für die Spot-Führung**, kein Potential-Signal und kein Hebel (§13).
2. Entwurf 1 scheiterte am **Korb über 2021–26**: dort gibt es nur **einen** langen Absturz, zeitgleich mit BTC. Das war eine
   Eigenschaft des Korbs und des Fensters, **nicht der Daten**.
3. **Je Asset über die ganze Reihe** sieht es anders aus (§1, nachgezählt): ETH hat seit 2015 **10** bestätigte Abstürze von −50 %,
   **4** davon nicht zeitgleich mit BTC; bei −30 % sind es 23. BTC hat 9 bzw. 28.
4. Für deine Aufteilung **70 BTC / 10 ETH / 5 SOL / 15 Rest** heißt das: **80 % des Bestands (BTC + ETH) sind in allen drei Formen
   messbar**, SOL (5 %) in zwei, der Rest über eine Kohorte von 69 großen Altcoins.
5. Neu dazu eine Möglichkeit, die genau zu dieser Aufteilung passt: **„BTC steuert alle“** — die Altcoins folgen dem Zustand von
   BTC statt dem eigenen (§4). Sechs der zehn ETH-Abstürze liefen zeitgleich mit BTC.
6. Alle **9 MUSS** und die **11 SOLLTE** der Gegenprüfung von Entwurf 1 sind eingearbeitet (Abgleich §12).

## 1. Machbarkeit (nachgezählt 19.11., nur Zählungen, keine Erträge)

Werkzeug [`Spot_Voranalyse_04_10/tg_grosswerte_machbarkeit.py`](Spot_Voranalyse_04_10/tg_grosswerte_machbarkeit.py) → `.txt`.
Abstürze = Zickzack −50 % / +100 % bzw. −30 % / +43 % auf Tagesschlüssen; „nicht zeitgleich“ = überlappt jeden BTC-Absturz
derselben Stufe zu weniger als 50 %. Blöcke = Messstandard (§7).

| Wert | Daten ab | Abstürze −50 % (nicht zeitgleich) | −30 % (nicht zeitgleich) | Blöcke F1 / F2 / F3 | messbar |
|---|---|---|---|---|---|
| **BTC** (CoinMetrics) | 2010-07 | 9 | 28 | 28 / 167 / 245 | F1, F2, F3 |
| **ETH** (CoinMetrics) | 2015-08 | 10 (4) | 23 (11) | 29 / 122 / 149 | F1, F2, F3 |
| **SOL** (Binance) | 2020-08 | 4 (2) | 18 (12) | **10** / 77 / 100 | F2, F3 · F1 **kein Befund** |
| XRP · LINK · AVAX (Beispiele) | 2018/19/20 | 4–7 (2–3) | 17–20 (7–10) | 9–18 / 73–131 / 108–168 | F2, F3 |

- **Kohorte große Altcoins** (H-Regel, §2): **69** Altcoins treten 2019-09 bis 2026-09 ein, Median 1.207 Tage beobachtet,
  zusammen **234 Asset-Jahre**. ETH tritt 2019-09 ein, SOL erst **2022-09** (vorher keine zwei Jahre Kurs). Offen gelegt: die
  730 T zählen ab dem **Binance-Start 2017-08** — ETH, BNB, LTC treten dadurch später ein, als ihre Kursgeschichte erlaubte.
  Am Eintritt steht der Kurs im Median bei 0,44 des 365-T-Hochs (Gegenprüfer, Auskunft).
- **Lesart:** F1 (10-Monats-Linie) liegt bei BTC und ETH knapp über der Grenze von 20 Blöcken, bei allen jüngeren Werten
  darunter. F2/F3 sind überall weit darüber. Das passt zur Recherche: die Krypto-Evidenz liegt bei **Tagen bis Wochen**.

## 2. Die Fragen (vorab, je eine eigene Familie)

| # | Frage | Daten, Zeitraum | Formen |
|---|---|---|---|
| **Q1** | BTC | CoinMetrics in EUR, erster Zustand bis 2026-09; F1 zusätzlich Teile A/B wie E-126 | F1, F2, F3 |
| **Q2** | ETH | CoinMetrics in EUR ab erstem Zustand (F1: 2016-06); **zweiter Weg** Binance USD ab 2017-08 | F1, F2, F3, B2, B3 |
| **Q3** | SOL (dein Bestand; **Rückschau-Auswahl**, weil heute groß — Ergebnis gilt für SOL, nicht verallgemeinerbar) | Binance USD → EUR ab 2020-08 | F2, F3, B2, B3 · F1 Auskunft |
| **Q4** | große Altcoins: **Kohorte** nach H-Regel (90-T-Umsatzrang ≤ 30 an drei Monatsersten in Folge, ≥ 730 T Kurs, Daten bis Vortag) | Binance → EUR, je Wert **ab Eintritt**, Gruppe **beim Eintritt festgehalten** (kein Abwandern der Abstürzer) | F2, F3, B2, B3 · F1 Auskunft |
| **Q5** | übrige Altcoins: Kohorte M/S beim ersten Monat mit Zustand, nie in Q4 | wie Q4, mit Einstellungen | F2, F3, B2, B3 · F1 Auskunft |
| **Q6** | **dein Bestand 70 / 10 / 5 / 15** | ab 2021-06 (alle Teile mit Zustand) | **Auskunft** (eine lange Phase) |

- Ein Wert in Q4 zählt **nicht** in Q5. ETH und SOL zählen in Q2/Q3 einzeln **und** in Q4 ab ihrem Eintritt.
- **Grundgesamtheit:** Die Regel selbst rangt nichts; nur die Kohorten-Zugehörigkeit nutzt Umsatzränge. Sie werden auf dem
  Desktop-Universum gerechnet (517 im Rang); die NB-Grundgesamtheit (398) wird als Auskunft mitgerechnet: wie viele Kohorten-Eintritte
  wechseln.

## 3. Daten und Bereinigung (vorab, Liste wird ausgewiesen)

- **BTC, ETH:** `data/_spot/coinmetrics.db` (nur lesend), EUR über `data/_spot/ma_eurusd_ezb.csv` wie E-126; USD als Auskunft.
- **Übrige:** `data/messdaten.db` (Desktop, `mode=ro`), Binance Spot USD, TRADING **und** BREAK, in EUR mit derselben Reihe
  (**eine Währung** für alle Familien).
- **Ausgeschlossen:** 19 Sonder-Tokens (`s3_stufe1.py`, BFUSD steht dort schon), 11 stabile Reihen (Median |Tagesertrag| < 0,2 %;
  Teilmenge der 19 und der stabilen zusammen: ausgewiesen), die **11 Reihen mit Status `uebernommen`** (nicht Binance).
- **Sprünge** (geprüft auf den **Rohdaten vor jedem Auffüllen**): Steigt oder fällt ein Kurs über eine Lücke von ≥ 2 Tagen um mehr als ×5, **endet die Reihe** am letzten Kurs vor
  der Lücke (bekannt: LUNA ×177.400, COCOS, DREP, SUN, QUICK, BNX, BTCST, STRAX, VIDT). Was danach kommt, ist ein neues Asset mit
  eigenem Eintritt.
- **Umbenennung und Token-Tausch** (MATIC→POL, FTM→S, EOS→A, RNDR→RENDER, AGIX/OCEAN→FET): die alte Reihe **endet am Tausch
  ohne Verlust** (nicht „eingestellt“); der Nachfolger ist ein eigenes Asset.
- **Eingestellt** nach `messreihen_status`: bis zum letzten Kurs; ist die Regel dann drin, zählt der Verlust. Auskunft mit
  **Schranke**: Endwert 0 bzw. −50 % ab dem letzten Kurs.

## 4. Formen und Vergleichsarme (vorab aus der Literatur, keine Parametersuche)

| Form | „drin“, wenn | Takt |
|---|---|---|
| **F1** 10-Monats-Linie | Monatsschluss über dem Mittel der letzten 10 Monatsschlüsse (= E-126 R2) | Monatsende |
| **F2** 50-Tage-Linie | Tagesschluss über dem Mittel der letzten 50 | täglich |
| **F3** Momentum 4 Wochen | 28-T-Ertrag > 0 | wöchentlich (Sonntag) |
| **B2 / B3** „BTC steuert alle“ | der **BTC-Zustand** nach F2 bzw. F3 entscheidet für das Asset — BTC-Kurs aus **CoinMetrics in EUR** für alle Fragen | wie F2 / F3 |

- **Ausführung** zum Schluss des Folgetags. Draußen = Bargeld 0 %.
- **Vergleichsarme** auf denselben Asset-Tagen: **Halten** · **fester Mix gleicher Exposition** (dauerhaft zum mittleren
  Drin-Anteil investiert; **Auskunft**: zeigt, wie viel allein die geringere Exposition erspart — das Urteil darüber trifft die
  Nullwelt, die den Drin-Anteil erhält) · **Volatilitätsskalierung ohne Trend** (Gewicht = Zielschwankung ÷ eigene 90-T-Schwankung, gedeckelt
  bei 1, Zielwert so, dass die mittlere Exposition der der Form gleicht) — **als Abgrenzung** (§9) · **X2** (Nachlauf −35 % /
  Notbremse −50 %, mit Wiedereinstieg nach Spot §21.3) im selben Rahmen, Auskunft.
- Warum B2/B3 und nicht B1: B1 hätte bei BTC 28 Blöcke, bei den Altcoins aber nur deren eigene, kürzere Lebensdauer.

## 5. Größen (vorab, Urteil brutto)

**Hauptgröße — Absturz als mittlere Tiefe.** Je Wert: mittlere Tiefe unter dem bisherigen Hoch des Vermögens, über alle Tage
(Mittel von V/max(V) − 1). Daraus **r = 1 − Tiefe(Regel) / Tiefe(Halten)**, der Anteil der Tiefe, den die Regel erspart.
*Warum nicht der größte Rückgang:* er ist je Wert **eine** Zahl aus **einem** Absturz (n = 1); die mittlere Tiefe nutzt jeden
Absturz. Der größte Rückgang steht als Auskunft daneben.

- **Gruppen (Q4, Q5):** **R = 1 − Σ w·Tiefe(Regel) / Σ w·Tiefe(Halten)**, w = Beobachtungsjahre — kein Mittel der Verhältnisse
  (ein Verhältnis ist nach unten unbeschränkt, wenn die Tiefe beim Halten klein ist). Die Differenz in Prozentpunkten als Auskunft.
- Weniger Exposition allein erzeugt r > 0; deshalb entscheidet **nur der Nullwelt-Rang** (Drin-Anteil bleibt dort gleich), nicht
  das Vorzeichen von r.
- **Q6:** r des Gesamtbestands 70 / 10 / 5 / 15. Rest = Q4-Kohorte ohne ETH/SOL, gleich gewichtet, **wächst mit der Kohorte**
  (Variante Rest = Q5). Je Form zwei Varianten: **jeder Teil nach eigenem Zustand** und **alle nach BTC-Zustand** (B2/B3; F1 nur
  eigener Zustand). Gewichte **monatlich zurückgesetzt** und als zweite Variante **ohne Rückgewichtung** (Drift wie im echten
  Bestand).

| # | Kriterium | |
|---|---|---|
| **K1 Absturz** | r > 0 **und** Nullwelt-Rang von r ≥ Holm-Schwelle (§8) | Hauptkriterium |
| **K2 Ertrag nicht deutlich unterlegen** | Nullwelt-Rang des Endvermögens ≥ **0,25** (die Regel liegt nicht im unteren Viertel der Zufallslagen gleicher Exposition) | eine Schranke gegen „spart Absturz, verliert Ertrag“, **keine** formale Nicht-Unterlegenheit |
| **Abgrenzung** | Nullwelt-Rang der Differenz **r(Form) − r(Volatilitätsskalierung)** ≥ 0,90 (verschoben wird der Zustand der Form, der Volatilitätsarm bleibt) | trennt „Trend“ von „Schwankungsballung“ (Kim/Tse/Wald 2016) |
| **Sperre Phasen (nur F1)** | mindestens **3 abgeschlossene** Abstürze −50 % mit **≥ 183 T** Hoch→Tief im Zeitraum, sonst NICHT ENTSCHEIDBAR | nachgezählt: BTC 4 (2011 hat nur 163 T), ETH genau 3 |

**Auskunft (kein Kriterium):** kumulierter Ertrag des Haltens in den Draußen-Tagen (die frühere K3/S1 — ohne Kosten eine
Identität, daher nur Auskunft) · größter Rückgang · Anteil der Abstürze der Formstufe (F1: −50 % mit ≥ 183 T Hoch→Tief;
F2/F3/B: −30 %), in denen ein Teil vermieden wird — nur, wenn das Orakel L = 0 sie erfüllt · Wechsel, Fehlausstiege,
Ausstiegs- und Wiedereinstiegsverspätung · bei Einstellungen: wie oft die Regel draußen war · Epochen bis 2020, E2 (2021-01 bis
2024-01), E3 (ab 2024-02) getrennt, **kein gleiches Ergebnis erwartet** · **Anwendungszeile netto** (BTC 0,56 / 0,81 % je Runde,
Altcoins 1,25 % je Seite) und Breakeven je Wechsel.

## 6. Nullwelt — zwei Wege

- **Einzelwert (Q1–Q3):** Die Zustandsreihe wird innerhalb der eigenen Reihe **zirkulär verschoben**, k von einem Block bis n −
  ein Block; Monatsformen alle k, Tagesformen in **Schritten von 7 Tagen** (vorab, Rechenzeit). Erhält Drin-Anteil und
  Wechselstruktur, zerstört nur den Zeitpunkt. p = (1 + #Verschiebungen ≥ echt) / (N + 1).
- **Gruppe (Q4, Q5) — Hauptweg:** jeder Wert wird **innerhalb seiner eigenen Lebensdauer** verschoben, mit einer **gemeinsamen
  relativen Verschiebung u** (k_i = u · L_i, auf ganze Wochen gerundet, mindestens ein Block vom Rand), u in 200 gleichen
  Schritten. So behält jeder Wert seinen eigenen Drin-Anteil; nichts wird aufgefüllt.
  *Warum nicht die gemeinsame Kalenderverschiebung:* nachgezählt (Gegenprüfer) wären bei Q4 im Mittel **36 %** der Asset-Tage
  aufzufüllen, bei 66 % der k über 30 %; ein BTC-Spender hätte zudem einen höheren Drin-Anteil als die Altcoins und verschöbe die
  Nullwelt zugunsten der Regel.
- **Gruppe — zweiter Weg:** gemeinsame Kalenderverschiebung **ohne Auffüllen** (Asset-Tage ohne verschobenen Zustand fallen in
  Regel **und** Halten heraus), Anteil ausgewiesen. Dazu für alle Fragen: Block-Bootstrap der Zustände mit der Blocklänge **je
  Form** nach §7, **dieselben Blöcke für alle Werte**, 1.000 Ziehungen. Weichen die Ränge um mehr als 0,10 ab, gilt der schlechtere.
- **Bestand (Q6):** wie Gruppe (Hauptweg u), nur Auskunft.

## 7. Messstandard

- **Block** je Wert und Form = erster Abstand, bei dem die **Autokorrelation der Position** unter 0,15 fällt, mindestens 15 T —
  **verbindlich**, so wie in §1 gezählt. *Begründung:* die Hauptgröße ist eine **Pfadgröße** (Tiefe unter dem Hoch), ihre
  Abhängigkeit kommt aus der Dauer der Zustände. Die Autokorrelation der Tages**wirkung** ist dafür das falsche Maß: sie liegt bei
  BTC F2 schon bei Abstand 1 nur bei 0,106 (selbst nachgerechnet) und gäbe 15-T-Blöcke, die die Zustände zerhacken.
  Abweichung von `messnorm._block` (dort `max(15, 3 × H)` mit Nachprüfung `pruefe_block`): die Regel hat keinen festen Horizont H;
  die Positionsdauer ist hier dessen Gegenstück und die strengere Wahl.
- **Unter 20 Blöcken: KEIN BEFUND** (nur Auskunft). Vorab absehbar: F1 bei SOL und allen Kohortenwerten. Für Gruppen zählen die
  Blöcke auf dem **Kalender**, nicht je Wert (die Werte laufen gleich).

## 8. Vor dem ersten Blick (Pflicht, je Frage und Form)

1. **R-R11:** E-126 mit dem neuen Werkzeug reproduzieren — BTC Teil B: Endvermögen **Regel ÷ Halten** 1,401, größter Rückgang
   −73,0 % (Halten −83,0 %), Ränge 0,80 / 0,86 als Anzahl von 94; **ETH** nach §60.6: 0,135 × Halten, −93,6 %. Weicht eines ab,
   wird nicht weitergerechnet.
2. **Positivkontrolle:** Orakel „draußen vom Hoch bis zum Tief jedes Absturzes der Formstufe“, an beiden Enden um **L** verzögert:
   F1 **5 Monate**, F2/B2 **25 Tage**, F3/B3 **21 Tage** (halbe Fensterlänge, bei F3 plus Wochentakt); die Kurve L = 0 … 2 × L wird
   ausgewiesen, ebenso wie viele Abstürze kürzer als L sind (bei −30 %: BTC 8 von 28, ETH 7 von 23 höchstens 25 T — dort sitzt das
   Orakel die Erholung aus, das ist gewollt). **Erreicht das Orakel bei L die strengste Holm-Stufe (α / m) nicht, ist diese
   Frage/Form NICHT ENTSCHEIDBAR** — ihr echtes Ergebnis wird nicht angesehen.
3. **Fehlalarm, zwei Welten, je 1.000:** (a) verschobene Zustände als „Regel“ — Quote K1 bestanden; (b) **Tagesvorzeichen-Welt**:
   auf **Log-Erträgen** bekommt **jeder Tag** ein zufälliges Vorzeichen, **dasselbe für alle Werte** (Schwankungsballung und
   Gleichlauf bleiben, Trend verschwindet; ein Block von mehreren Tagen würde das Momentum im Block erhalten). Soll je Form: obere
   95-%-Grenze (Clopper-Pearson) der Quote ≤ α / m. Liegt sie darüber, wird die Schwelle **vorher** angehoben; liegt sie **auch bei
   Rang 1,00** über α / m, ist die Form **NICHT ENTSCHEIDBAR**.
4. **Vorgriffsprobe:** 20 zufällige Zustände je Form aus Kursen nur bis zum Entscheidungstag nachgerechnet; Kohorten-Eintritte
   aus Umsätzen nur bis zum Vortag.

## 9. Mehrfachtest und Befunde

- **Holm je Frage** über ihre gemessenen Formen (Q1: 3, Q2: 5, Q3–Q5: 4), einseitig, **α = 0,10** wie E-126. Die Fragen sind
  getrennt (Nutzerfrage „wo ergibt es Sinn“). **Familienweit offen gelegt:** bei fünf Familien liegt die Chance auf mindestens
  einen Scheinbefund irgendwo bei bis zu rund 40 % — ein einzelnes TRÄGT in einer Familie ist deshalb mit dem zweiten Weg (Q2
  Binance, Q4 gegen Q5) zu lesen.
- **F2 wurde nach Kenntnis von R1 (200-T-Linie, E-126 Auskunft) gewählt** — offen gelegt; die 50 T kommen aus der Mitte von
  Detzel 5–100 T, nicht aus unserem Ergebnis.

| Befund je Frage und Form | Bedingung | Folge |
|---|---|---|
| **BREMSE MIT ZEITPUNKT-INFORMATION** | K1 · K2 · Abgrenzung | Kandidat für die **Spot-Führung** (Zustandswechsel als Handlung in der Spot-Mail) — Bau erst nach eigener Abstimmung |
| **BREMSE ÜBER SCHWANKUNG** | K1 · K2, Abgrenzung verfehlt | dasselbe leistet die einfachere Volatilitätsskalierung — festgehalten, Wahl bei dir |
| **SENKT RISIKO, KOSTET ERTRAG** | K1, K2 verfehlt | Fakt-Zeile mit beiden Zahlen; Entscheidung bei dir |
| **NICHT TRENNBAR** | Positivkontrolle bestanden, K1 verfehlt | mit Auflösung (bis zu welchem L trennbar) |
| **NICHT ENTSCHEIDBAR / KEIN BEFUND** | Positivkontrolle oder Fehlalarm verfehlt / < 20 Blöcke | nicht angesehen |
| **UMGEKEHRT** | Rang ≤ 0,10 bei r oder Endvermögen | wie nicht trennbar, mit WORAN |

- **Für deinen Bestand (Q6)** wird zusätzlich ausgewiesen, welcher **Gewichtsanteil** welchen Befund hat (z. B. „80 % BTC+ETH:
  …, 5 % SOL: …, 15 % Rest: …“). Das ist eine Zusammenstellung, kein eigenes Urteil.
- Die Messung läuft **genau einmal** (Marke im Ablageordner). Keine Form, kein L, keine Kohortenregel wird nach dem ersten Blick
  geändert. Betrieb unverändert.

## 10. Was ich vorher erwarte (nur aus Zählungen, kein Ertrag angesehen)

- **BTC, ETH:** entscheidbar mit F2/F3/B2/B3 sehr wahrscheinlich, mit F1 offen (knapp 28–29 Blöcke, Teil A schon in E-126 nicht).
- **SOL:** F2/F3 voraussichtlich entscheidbar, aber nur ein Wert über sechs Jahre — die Aussage bleibt schmal.
- **Kohorte große Altcoins:** 234 Asset-Jahre; entscheidbar wohl mit F2/F3/B. Ob es **trägt**, ist offen — die Literatur ist
  hier dünn (ETH kaum TSMOM bei Liu/Tsyvinski, Top-20-Ensemble bei Zarattini).
- **Übrige:** die Recherche erwartet eher Umkehr — ein UMGEKEHRT wäre kein Messfehler.

## 11. Werkzeug, Ablage, Aufwand

- `Basisinfos/Spot_Voranalyse_04_10/tg_trendfilter_je_asset.py` (Teile `--reproduktion`, `--selbsttest`, `--messung`), Gegenprobe
  `tg_gegenprobe.py` mit eigener Tagesschleife (r und Endvermögen je Frage und Form) und SQL-Gegenprobe der Kohorte an drei
  Monatsersten. Ablage `data/_trendfilter/`. Alles nur lesend.
- Aufwand: Bau und Reproduktion ≈ 1 Tag. Selbsttest **geschätzt 6–12 h Rechenzeit** (2 × 1.000 Welten × Verschiebungen × Formen;
  im Hintergrund, mit Zwischenstand) — wird nach dem Bau an einer Frage gemessen und vorgelegt, bevor er ganz läuft. Messung ≈ 1–2 h,
  Gegenprobe und Doku ≈ ½ Tag.

## 12. Abgleich mit der Gegenprüfung von Entwurf 1 (§10 dort)

| MUSS | erledigt durch |
|---|---|
| 1 Datenbrüche, Umbenennungen | §3 Sprünge, Tausch ohne Verlust |
| 2 G1/G2 nur eine Phase | Hauptgröße je Wert über die ganze Reihe, Kohorten, F2/F3 (§1, §2) |
| 3 Hauptgröße je Asset | §5 r je Wert, Gruppe als gewichtetes Mittel |
| 4 K3 ist eine Identität | K3 → Auskunft; Befundtabelle §9 |
| 5 Positivkontrolle-L je Form, Holm-Schwelle | §8.2 |
| 6 Ausstieg bei der Kalibrierung | §8.3 |
| 7 Messnorm | §7 (F1 außerhalb BTC/ETH kein Befund) |
| 8 BTC-Daten über CoinMetrics | §3, ETH ebenso |
| 9 11 Bybit-Reihen | §3 ausgeschlossen |

**SOLLTE:** Spender statt Mehrheitszustand → BTC als fester Spender (§6) · Kohorten am Eintritt (§2) · gleiche Asset-Tage für alle
Formen (§4) · Tagesvorzeichen-Welt (§8.3) · Volatilitätsarm als Abgrenzung (§5) · K2 mit Rang ≥ 0,25 (§5, nach Gegenprüfung) · Delisting-Schranke
(§3) · SOL nur nach H-Regel in Q4, einzeln als Rückschau-Auswahl gekennzeichnet (§2) · eine Währung (§3) · NB-Grundgesamtheit als
Auskunft (§2) · X2 mit Wiedereinstieg (§4).

## 13. Gegenprüfung Fassung 2 (19.11., unabhängig, nur lesend) und Einarbeitung

**Selbst nachgerechnet vom Prüfer, eigener Weg:** Abstürze −50 % BTC 9 / ETH 10 (4 nicht zeitgleich), −30 % 28 / 23 (11), BTC F2
35-T-Block → 167 Blöcke, Kohorte 69 (ETH 2019-09, SOL 2022-09), Median 1.207 T — **alles gleich**. Kohorte: 0 Reihen
`uebernommen`, 9 eingestellt. Keine Verstöße gegen Regel 1–4.

| Befund | eingearbeitet |
|---|---|
| **M1** §7 widersprüchlich: Wirkungs-Autokorrelation fällt sofort (lag 1: 0,11 / 0,04) | Block **verbindlich aus der Position**, Begründung (§7); lag 1 = 0,106 selbst nachgerechnet |
| **M2** Kalenderverschiebung mit BTC-Spender: Q4 36 % aufgefüllt, Spender mit höherem Drin-Anteil | Hauptweg **gemeinsame relative Verschiebung u** je Lebensdauer; Kalender ohne Auffüllen als zweiter Weg (§6) |
| **M3** Tagesvorzeichen-Welt unterbestimmt; Lücke zwischen α/m und 10 % | Log-Erträge, Block 1 Tag, gemeinsam; Sperre schon über α/m bei Rang 1,00 (§8.3) |
| **M4** Sperre „< 3 Phasen“ fehlte | F1: ≥ 3 abgeschlossene −50 %-Abstürze mit ≥ 183 T (§5) |
| SOLLTE: K2 Punktkriterium · Abgrenzung ohne Unsicherheit · fester Mix ohne Rolle · R schief · Bootstrap-Block · L bei F3 mild, kurze Abstürze · ETH reproduzieren · BTC-Quelle für B2/B3 · 200 Welten zu wenig, Rechenzeit · Sprünge vor ffill | alle übernommen (§3, §4, §5, §6, §8, §11) |
| KANN: „5–7“ → 4–7 · 730 T ab Binance-Start · Kohorte am Eintritt bei 0,44 des Hochs | übernommen (§1) |
| Q6: Form je Teil, Drift-Variante, Rest wächst mit Kohorte | übernommen (§5) |

## 14. Was diese Messung NICHT beantwortet

- Ob ein Trendfilter das **Potential** eines Assets anzeigt — er ist eine Bremse für einen Bestand.
- Hebel/REGEL0 — andere Frage. Multiasset (Strang 3) — vorgemerkt in Charttechnik §9.6.
- Kombination Filter + X2, asymmetrischer Wiedereinstieg, andere Fensterlängen — nur mit eigener Vorabfestlegung.

## 15. Fassung 2.2 — Bau, Trockenlauf und Code-Prüfung (19.11., vor jedem echten Ergebnis)

Nutzer 19.11.: *„Ja, beides“* (committen, dann das Trendfilter-Werkzeug bauen). Werkzeug
[`Spot_Voranalyse_04_10/tg_trendfilter_je_asset.py`](Spot_Voranalyse_04_10/tg_trendfilter_je_asset.py), Gegenprobe
[`tg_gegenprobe.py`](Spot_Voranalyse_04_10/tg_gegenprobe.py). **Kein echtes Ergebnis einer Form angesehen** — geprüft wurde nur auf
Zufalls- und Tagesvorzeichen-Welten; auf echten Kursen liefen nur R-R11 (bekannte Zahlen) und die Vorgriffsprobe.

### 15.1 Was der Trockenlauf gefunden hat

In einer **Tagesvorzeichen-Welt** (kein Trend) lag der Gruppen-Rang beim u-Weg (§6 Hauptweg) bei **0,00–0,01** für alle vier
Formen — erwartet wäre irgendwo um 0,5. Ursache: der u-Weg verschiebt jeden Wert um ein **anderes** k und zerstört so den
**Gleichlauf** der Zustände über die Werte, der in Krypto real ist; die Nullwelt wird viel zu eng (das Muster der geballten
Signale, Memory *Nullwelt bei geballten Signalen*). Die gemeinsame Kalenderverschiebung lag bei 0,10–0,15.

### 15.2 Code-Prüfung (unabhängig, nur lesend, synthetische Welten) und Einarbeitung

| Befund | eingearbeitet |
|---|---|
| **MUSS F1** Kalender-Nullwelt **ungepaart**: R echt über alle Tage, die Nullwelt über die je k verbleibenden — bei ungleich langen Werten schief (nachgerechnet: Rang ≥ 0,90 in **21 %** statt 10 %) | **gepaart**: je Verschiebung k echt **und** verschoben auf **denselben** Asset-Tagen; Rang = Anteil k mit R_null < R_echt. Gegengeprüft (eigene Welten, Gleichlauf, ungleiche Längen, 150 je Fall): Mittel **0,47–0,49**, ≥ 0,90 in **7 %** |
| **MUSS F2** Abgrenzung über die Tagesvorzeichen-Welt zerstört die Kopplung Vorzeichen–Schwankung (Hebel-Effekt): Quote **30 %** statt 10 % | **Form und Volatilitätsarm um dasselbe k gemeinsam verschoben**, Rang der Differenz ≥ 0,90. Gegengeprüft (GJR-Kurse ohne Trend, 100 Pfade je Fall): γ 0 / 0,08 / 0,15 → **2 / 5 / 6 %** (Soll ≤ 10 %) |
| **MUSS F3** Q5 warf jeden späteren Q4-Wert ganz heraus — Q5 fehlten die Aufsteiger | Q5-Fenster **endet am Vortag des Q4-Eintritts ohne Verlust** (wie ein Tausch); der Eintritt nutzt nur Umsätze bis zum Vortag |
| **MUSS F4** Q6 monatlich: der Ertrag jedes Monatsersten fehlte (Halten 1,71 statt 2,15) | Wachstum des Tages **vor** dem Zurücksetzen; Probe „Q6 Halten = Kursverhältnis“, Gegenprobe Q6 eigen **gleich** |
| **MUSS F5** Ausgabe zeigte Ergebnisse auch bei NICHT ENTSCHEIDBAR | gesperrt: dann nur Urteil und Grund; Auskünfte (Q2 zweiter Weg, Schranke, Q6) je gesperrter Form ebenso |
| SOLLTE F6 UMGEKEHRT vor K1 | UMGEKEHRT nur, wenn K1 verfehlt |
| SOLLTE F7 Fehlalarm (a) lief nie; Selbsttest ohne Mindestzahl | (a) im Selbsttest (Einzelwert 1.000, Gruppe 100 Ziehungen), Ablage; `--messung` verlangt **1.000 Welten und (a)** |
| SOLLTE F8 F1 (Auskunft) bestimmte das Fenster in Q3–Q5 | Fenster nur aus den **gemessenen** Formen; F1-Auskunft mit eigenem, späterem Fenster |
| SOLLTE F9 Gegenprobe nur teilweise unabhängig | eigenes Fenster, eigene Erträge, eigene Blocklänge (pandas), eigene gepaarte Kalender-Nullwelt (Tagesschleife), eigene Q6-Rechnung — **alles gleich** |
| SOLLTE F10 R-R11 nicht über das neue Werkzeug | R-R11 über `Wert`/`einzel`/`vermoegen` (Verschiebungen wie E-126 vorgegeben): **bestanden** |
| KANN F11 Ertrag über eine Lücke | ein Tagesertrag zählt nur, wenn auch der Vortag zählt |
| KANN F12 Einstellungs-Schranke wirkt auf die mittlere Tiefe nur ~1/n | offen gelegt; Endvermögen dazu ausgewiesen |
| KANN F13 Schwelle anheben | Kandidat auch die kleinste mögliche Stufe (Rang 1,00). ⚠️ **Offen gelegt:** mit „obere 95-%-Grenze ≤ α/m“ wird die Schwelle **auch bei genau richtig geeichter Anlage** angehoben (bei Q1 etwa höchstens 23 statt 33 Treffer je 1.000) — so in §8.3 festgelegt, bleibt so |
| KANN F14 Q6 drift ohne neue Kohortenwerte | offen gelegt (nur am ersten Tag gesetzt, Enden werden Bargeld) |
| KANN F15 Epochengrenze | E3 ab **11.01.2024** (registrierte Grenze, wie in der Aufteilung); die „ab 2024-02“ in §5 war gerundet |
| Punkt 3 NB-Grundgesamtheit | nicht berechenbar (NB-Kopie 500 T, Kohorte braucht 730 T Kurs) — in der Ausgabe offen gelegt |

### 15.3 Stand vor dem Selbsttest

- Probe **17/17**, R-R11 **bestanden** (1,401 · −73,0 % · 0,80/0,86 aus 94 · ETH 0,135 · −93,6 %), Vorgriffsprobe **100/100**, Kohorte nachgerechnet.
- Gegenprobe (Tagesvorzeichen-Welt): r/R, Endvermögen, Fenster, Erträge, Blöcke, gepaarte Nullwelt, Q6 — **gleich** (Abweichung ≤ 3e-14).
- **Laufzeit Selbsttest gemessen:** eine Welt 166 s allein (Q5 trägt 4 × 35 s: gepaarte Nullwelt mit 437 Werten und Abgrenzung).
  Verteilt auf 8 Prozesse (jede Welt mit festem eigenem Zufallsstart [2026, i], Ergebnis unabhängig von der Verteilung,
  Zwischenstand alle 10 Welten, fortsetzbar): **59 s je Welt → 1.000 Welten ≈ 16 Stunden.**
- **Probelauf 16 Welten (nur Zeit und Plausibilität, kein Urteil):** Ränge gestreut statt 0,00. Bei den Formen mit **eigenem**
  Zustand liegt der Rang im Mittel **unter 0,5** (Q5 F2 0,26, Q1 F1 0,31), bei B2/B3 um 0,5. **Lesart, vorab:** ohne Trend kauft
  eine Trendregel nahe am Hoch und steigt spät aus — sie ist dort **wirklich** schlechter als ein zufälliger Zeitpunkt
  (Mechanik, kein Fehler der Nullwelt). Für K1 (oberes Ende) macht das die Anlage vorsichtiger; ein UMGEKEHRT auf echten Kursen
  heißt entsprechend „schlechter als zufälliger Zeitpunkt“. Die Quote Rang ≤ 0,10 wird im Selbsttest je Form ausgewiesen.
- **Nächster Schritt: Fehlalarm-Selbsttest** (§8.3, 1.000 Welten, alle Fragen) — Freigabe beim Nutzer. Erst danach `--messung`
  (genau einmal, nach Freigabe).

## 16. Selbsttest (20.11., vor jedem echten Ergebnis) — bestanden

Nutzer 19.11.: *„Ja, starten“*. Lauf `--fehlalarm --welten 1000 --prozesse 8 --schreiben`, 19.11. 19:11 bis 20.11. 13:28
(18,3 h; davon Teil (a) 2,6 h auf einem Prozess). Ablage `data/_trendfilter/selbsttest_ergebnis.json`, Einzelwelten im
Zwischenstand. **Kein echtes Ergebnis einer Form angesehen.**

### 16.1 (b) Tagesvorzeichen-Welt, 1.000 Welten je Form

| Form | K1 | obere 95-%-Grenze | Soll α/m | Rang r ≤ 0,10 | Rang r im Mittel | Abgrenzung ≥ 0,90 |
|---|---|---|---|---|---|---|
| Q1 F1 · F2 · F3 | 6 · 11 · 13 | 0,012 · 0,018 · 0,021 | 0,033 | 157 · 153 · 168 | 0,39 · 0,42 · 0,43 | 0,7 · 0,5 · 1,0 % |
| Q2 F1 · F2 · F3 · B2 · B3 | 0 · 4 · 8 · 5 · 4 | 0,003 · 0,009 · 0,014 · 0,011 · 0,009 | 0,020 | 185 · 171 · 146 · 137 · 134 | 0,37 · 0,42 · 0,43 · 0,45 · 0,45 | 0,5 · 0,5 · 1,3 · 0,4 · 1,0 % |
| Q3 F2 · F3 · B2 · B3 | 6 · 5 · 7 · 8 | 0,012 · 0,011 · 0,013 · 0,014 | 0,025 | 151 · 146 · 111 · 112 | 0,43 · 0,43 · 0,47 · 0,46 | 1,0 · 1,0 · 0,9 · 0,9 % |
| Q4 F2 · F3 · B2 · B3 | 0 · 1 · 2 · 4 | 0,003 · 0,005 · 0,006 · 0,009 | 0,025 | 231 · 208 · 131 · 123 | 0,32 · 0,34 · 0,40 · 0,41 | 0,2 · 0,1 · 0,6 · 0,6 % |
| Q5 F2 · F3 · B2 · B3 | 0 · 0 · 1 · 0 | 0,003 · 0,003 · 0,005 · 0,003 | 0,025 | 324 · 263 · 104 · 87 | 0,23 · 0,27 · 0,39 · 0,40 | 0,0 · 0,0 · 0,0 · 0,1 % |

**Alle 20 Formen unter dem Soll — keine Schwelle angehoben, keine Form NICHT ENTSCHEIDBAR wegen Fehlalarm.**

### 16.2 (a) verschobene echte Zustände als „Regel“

| | 1.000 / 100 Ziehungen (Werkzeug) | exakt, jede Verschiebung einmal (Gegenprüfung) |
|---|---|---|
| Q1 F1 · F2 · F3 (Soll 0,033) | 37 · 37 · 27 je 1.000 | 24/747 · 26/794 · 26/796 = **0,032 · 0,033 · 0,033** |
| Q2 F1 · F2 · F3 · B2 · B3 (0,020) | 19 · 21 · 19 · 22 · 21 | 10/505 · 10/529 · 10/531 · 10/529 · 10/531 = **0,019–0,020** |
| Q3 F2 · F3 · B2 · B3 (0,025) | 22 · 27 · 25 · 22 | 7/298 · 7/300 · 7/298 · 7/300 = **0,023** |
| Q4 F2 · F3 · B2 · B3 (0,025) | 0 je 100 | 0 · 0 · 0 · 1 von 195 (**0,000–0,005**) |
| Q5 F2 · F3 · B2 · B3 (0,025) | 0 je 100 | 0 von 195 (kleinstes p 0,075–0,125) |

⚠️ **Offen gelegt:** mit dem Maßstab aus (b) (obere 95-%-Grenze ≤ α/m) läge (a) bei **allen 20** Formen darüber. Das ist
eine Eigenschaft des **Verfahrens**, nicht der Anlage: bei den Einzelwerten wird eine Verschiebung aus **derselben**
Nullmenge gezogen und gegen die übrigen gerangt — ihr p ist dann **per Konstruktion** gleichverteilt, die Quote liegt
**genau an** α/m (exakt durchgezählt: knapp darunter, wie es sein muss), und eine Grenze über einer Quote genau am Soll
liegt immer darüber (vgl. F13). Bei den Gruppen reichen 100 Ziehungen mit 0 Treffern nicht unter 0,025 (erst ab 119).
§8.3 hatte für (a) nur „Quote K1 bestanden“ festgelegt; **belegt ist es über die exakte Zählung**, die keine Grenze braucht.
Wirkung auf die Messung: keine (die Messung liest (a) nur als vorhanden; Schwellen kommen aus (b)).

### 16.3 Lesarten

1. **K1 (oberes Ende): die Anlage ist eher vorsichtig** — 0–1,3 % statt bis zu 2,0–3,3 % erlaubt. Ein TRÄGT ist dadurch
   schwerer, nicht leichter zu bekommen.
2. ⚠️ **UMGEKEHRT ist ohne Trend häufig:** Rang r ≤ 0,10 in **8,7–32,4 %** der Welten statt ~10 % — am höchsten bei eigenem
   Zustand in den Gruppen (Q5 F2 32 %, Q4 F2 23 %), bei den BTC-Formen 9–14 %. Der Rang liegt im Mittel bei 0,23–0,47.
   **Lesart, nicht gemessen:** eine Trendregel steigt nach Rückgängen aus und nach Anstiegen ein. Ohne Trend ändert das den
   Erwartungswert nicht, wohl aber die Form: viele kleine Fehlwechsel, seltene große Gewinne — mehr Zeit unter dem letzten
   Hoch, also eine tiefere **mittlere** Tiefe als ein zufälliger Zeitpunkt. **Folge:** ein UMGEKEHRT auf echten Kursen heißt
   „schlechter als ein zufälliger Zeitpunkt“, **kein** Beleg, dass der Markt gegen den Trend läuft. Die Folge nach §9 („wie
   nicht trennbar“) bleibt unverändert; die Ausgabe der Messung zeigt bei UMGEKEHRT jetzt die Quote dieser Form aus dem
   Selbsttest (Zusatzzeile, kein Urteil geändert, Probe danach 17/17). Der **Rang des Endvermögens** (zweiter UMGEKEHRT-Weg)
   ist im Selbsttest nicht erfasst — offen gelegt.
3. **Abgrenzung streng:** 0–1,3 % statt ~10 % — ohne Trend wird kaum je fälschlich „Zeitpunkt-Information“ ausgewiesen.

### 16.4 Gegenprüfung (eigener Weg)

| Prüfung | Ergebnis |
|---|---|
| Quoten aus den 1.000 Einzelwelten neu gezählt, eigene Clopper-Pearson-Grenze (Binomialsumme, ohne scipy) | 20 von 20 **gleich** |
| drei Welten (3, 418, 977) frisch gerechnet | alle 20 Formen **gleich**, Abweichung 0 |
| (a) Ziehfolge mit Startwert 7 nachgestellt | 37 · 37 · 27 · 19 … **gleich** |
| (a) exakt über alle Verschiebungen (Einzelwerte und Gruppen) | alle ≤ Soll (§16.2) |

Skripte und Ausgaben: `data/_trendfilter/st_*.py`, `st_*.txt`.

- **Nächster Schritt: `--messung` genau einmal — Freigabe beim Nutzer.** Danach `tg_gegenprobe.py --messung`.

## 17. Ergebnis (gemessen 20.11.2026, 16:47 — genau einmal)

Nutzer 20.11.: *„Ja, messen“* (nach Commit 3a0db074). Ausgabe `data/_trendfilter/messung.txt` (18 min), Marke
`MESSUNG_TRENDFILTER_GELAUFEN.txt`. **R-R11 am Anfang bestanden** (1,401 · −73,0 % · −83,0 % · 0,80/0,86 aus 94 · ETH 0,135 ·
−93,6 %). **Gegenprobe** (`gegenprobe_messung.txt`): r/R, Endvermögen, Blöcke, Nullwelt Q1 F2, gepaarte Kalender-Nullwelt Q4 F2,
Q6 — **alle gleich** (≤ 4e-14).

### 17.1 Urteile

| Frage | Form | Urteil | r bzw. R | Rang r | p (Holm-Schwelle) | Endverm. ÷ Halten (Rang) | Volatilitätsarm r |
|---|---|---|---|---|---|---|---|
| Q1 BTC | F1 | NICHT ENTSCHEIDBAR (Positivkontrolle) | — | | | | |
| | F2 | **NICHT TRENNBAR** | 0,320 | 0,80 | 0,199 (0,050) | 5,07 (1,00) | 0,586 |
| | F3 | **NICHT TRENNBAR** | 0,379 | 0,89 | 0,112 (0,033) | 11,49 (1,00) | 0,588 |
| Q2 ETH | F1 | NICHT ENTSCHEIDBAR (Sperre Phasen) | — | | | | |
| | F2 | **NICHT TRENNBAR** | 0,425 | 0,92 | 0,077 (0,020) | 10,62 (1,00) | 0,504 |
| | F3 | **NICHT TRENNBAR** | 0,294 | 0,79 | 0,211 (0,050) | 4,65 (0,99) | 0,488 |
| | B2 | **NICHT TRENNBAR** | 0,351 | 0,87 | 0,132 (0,025) | 5,90 (0,98) | 0,473 |
| | B3 | **NICHT TRENNBAR** | 0,334 | 0,84 | 0,165 (0,033) | 4,89 (0,99) | 0,462 |
| Q3 SOL | F2 · F3 · B2 · B3 | NICHT ENTSCHEIDBAR (Positivkontrolle; Orakel p 0,051/0,057) | — | | | | |
| Q4 große Altcoins (67) | F2 · B2 | NICHT ENTSCHEIDBAR (Positivkontrolle; Orakel p 0,0254 bei 0,025) | — | | | | |
| | F3 | **NICHT TRENNBAR** | 0,376 | 0,85 | 0,151 (0,033) | 4,72 (0,98) | 0,623 |
| | B3 | **NICHT TRENNBAR** | 0,326 | 0,91 | 0,096 (0,025) | 4,47 (0,96) | 0,507 |
| Q5 übrige (506) | alle vier | NICHT ENTSCHEIDBAR (Positivkontrolle; Orakel p 0,089–0,100) | — | | | | |

**Kein TRÄGT, kein UMGEKEHRT, keine Bremse in irgendeiner Frage.**

### 17.2 Was die Zahlen sagen (Lesart; Zahlen aus der Ausgabe, nichts nachgerechnet außer der Gegenprobe)

1. **Die Tiefe sinkt — aber nicht wegen des Zeitpunkts.** Jede entscheidbare Form senkt die mittlere Tiefe um 29–43 %
   gegenüber Halten. Eine **zufällig verschobene** Folge mit demselben Draußen-Anteil schafft das aber fast genauso oft
   (Rang 0,79–0,92, keine erreicht die Holm-Stufe). Der Gewinn kommt also **aus dem Anteil Zeit außerhalb des Marktes**, nicht
   aus dem Wann.
2. **Einfacher geht es mindestens so gut:** der Volatilitätsarm senkt die Tiefe **in jedem** entscheidbaren Fall stärker
   (r 0,46–0,62 gegen 0,29–0,43; Differenz −0,08 bis −0,27). Ein **fester Anteil** in Höhe des mittleren Drinnen-Anteils
   (Auskunft „fester Mix“) liegt bei BTC und ETH ebenfalls über den Formen (0,41–0,46). ⚠️ Beides ist **Auskunft**, nicht
   gegen eine Nullwelt geprüft.
3. ⚠️ **Hinweis, kein Befund — das Endvermögen:** der Rang des Endvermögens liegt bei **0,96–1,00** (BTC F2 5,1-fach, F3 11,5-fach
   über 15 Jahre; ETH F2 10,6-fach). Er ist **nicht** die vorab festgelegte Zielgröße (K1 = Tiefe), im Selbsttest **nicht
   geeicht** (§16.3), und er ist **auf diesen Daten gesehen** — eine Folgemessung auf denselben Kursen wäre keine unabhängige
   Bestätigung. Netto nach Kosten bleibt bei BTC F2 2,17 / 1,49, bei ETH F2 0,80 (Breakeven je Wechsel 0,54–1,44 %).
4. **Q2 zweiter Weg** (Binance ab 2017-08): Ränge 0,90–0,98 — höher als im Hauptweg (0,79–0,92), aber der zweite Weg ist nach
   §9 nur Lesehilfe **zu einem TRÄGT**; es gibt keines.
5. **Die Messanlage ist bei SOL, den übrigen Altcoins und F2/B2 der großen Altcoins blind:** selbst ein Orakel, das jeden
   Absturz kennt und nur 21–25 Tage zu spät reagiert, wäre dort nicht nachweisbar. Für diese Werte sagt die Messung **nichts**
   — weder dafür noch dagegen.
6. **F1-Auskunft (Q4/Q5):** Rang 0,12 bzw. 0,06 — die 10-Monats-Linie liegt bei den Altcoins eher **unter** dem Zufall
   (kein Kriterium, kein Urteil; Lesart der Trendregel-Mechanik §16.3).
7. **Q6 dein Bestand 70/10/5/15** (eine Phase ab 2021-06, kein Urteil): mit F2/F3 auf dem Altcoin-Teil sinkt der größte
   Rückgang von −76 % auf −36 bis −61 %, Endvermögen 1,5- bis 2,5-fach — **ohne** Nachweis, dass der Zeitpunkt dazu beiträgt
   (siehe 1).

### 17.3 Zwischenfazit zum Ziel

- **Frage des Nutzers** (*„wo ergibt ein Trendfilter Sinn“*): **nirgends nachgewiesen.** Wo die Messung entscheiden kann (BTC, ETH,
  große Altcoins mit F3/B3), ist der Filter **nicht besser als ein zufälliger Zeitpunkt** mit gleichem Draußen-Anteil.
- **Für die Spot-Führung heißt das:** ein Zustandswechsel des Trendfilters ist **keine begründete Handlung** (Regel 4: ein
  Zustand ist kein Signal). Die Tiefe lässt sich über den **Anteil** steuern — und das hat die Aufteilung (§11 der
  Aufteilungs-Vorabfestlegung: kleinstes tragbares 63–70 % BTC) schon beantwortet.
- **Offen** (Entscheidung beim Nutzer): ob der Endvermögen-Hinweis (17.2 Nr. 3) eine eigene Voranalyse bekommt — mit dem
  Vorbehalt, dass die Daten gesehen sind — oder ob es mit W-VIII weitergeht.

## 18. Voranalyse Endvermögen-Hinweis (20.11.2026 — KEINE Messung, kein Urteil, keine Vorabfestlegung)

Nutzer 20.11.: *„ja Voranalyse aber nicht nur auf btc beschränkt - diese Erweitern wenn bei btc sinnvoll“*. Skripte und
Ausgaben `data/_trendfilter/ev_*.py`, `ev_*.txt`, `ev_*.json`. **Nur schon gesehene Daten:** BTC (F2/F3), ETH (F2/F3/B2/B3),
Q4 (F3/B3). **Nicht angesehen:** SOL, Q4 F2/B2, Q5 je Wert (gesperrt nach §9; Q5 und Q4-Rest sind über die Q6-Auskunft
allerdings **als Bestand** schon gesehen, §17.2 Nr. 7). Kein Prompt, kein Betrieb, keine Schwelle berührt.

### 18.1 Eichung — der Vorbehalt „nicht geeicht“ (§16.3) ist ausgeräumt

Rang des Endvermögens gegen dieselben Verschiebungen wie in der Messung, in Welten **ohne Trend**. Tagesvorzeichen-Welt mit
Startwert [2026, i] — **dieselben Welten wie §16** (Rang r je Welt gegen den Selbsttest-Zwischenstand: Abweichung 0 in 1.000
von 1.000, je Form). Dazu für BTC eine Vorzeichen-Welt **mit** Drift (Vorzeichen auf die um den Mittelwert bereinigten
Log-Erträge, Mittelwert zurück).

| | Welten | Rang ≥ 0,96 | Rang ≥ 0,99 | Rang ≥ 0,999 (obere 95-%-Grenze) | echt (Messung) |
|---|---|---|---|---|---|
| BTC F2 · F3 ohne Drift | 1.000 | 2,9 · 2,3 % | 0,8 · 0,3 % | 0,1 · 0,0 % (0,0047 · 0,0030) | **0,999 · 0,999** |
| BTC F2 · F3 mit Drift | 1.000 | 3,7 · 2,9 % | 0,9 · 0,3 % | 0 · 0 | |
| ETH F2 · F3 · B2 · B3 | 1.000 | 3,4 · 4,4 · 4,6 · 3,0 % | 1,1 · 0,3 · 0,5 · 0,3 % | 0,1 · 0 · 0 · 0 | **0,996 · 0,989 · 0,983 · 0,987** |
| Q4 F3 · B3 (gewichteter Rang je Wert) | 200 | Mittel 0,49 · 0,46; 95. Perz. 0,71 · 0,78 | | | **0,773 (p ≈ 0,02) · 0,734 (p ≈ 0,10)** |

**Lesart:** ohne Trend ist der Rang des Endvermögens nahezu **gleichverteilt** (Mittel 0,48–0,50) — anders als der Rang der
Tiefe (§16.3: UMGEKEHRT-lastig). Ein Rang 0,98–1,00 kommt ohne Trend in **≤ 1–5 %** der Welten vor. Der Hinweis ist damit
**kein Messartefakt**. ⚠️ Er bleibt ein **Hinweis**: Zielgröße nachträglich gewählt, mehrere Blickwinkel, gesehene Daten.

### 18.2 Woraus der Vorsprung besteht — aus der DRIFT, nicht aus der Schwankung

log(Endvermögen Regel ÷ Halten) = −Σ log(1+r) über die Draußen-Tage = Mittelwert-Teil (−Σ r) + Schwankungs-Teil (Σ (r − log(1+r))).

| | Mittelwert-Teil echt / Verschiebungen (Rang) | Schwankungs-Teil echt / Verschiebungen (Rang) |
|---|---|---|
| BTC F2 · F3 | −0,54 · +0,31 / −7,0 (1,00 · 1,00) | +2,16 · +2,13 / +2,37 (0,30 · 0,25) |
| ETH F2 · F3 · B2 · B3 | +0,35 · −0,27 · −0,26 · −0,30 / −4,2 bis −4,7 (0,98–1,00) | 2,01 · 1,80 · 2,03 · 1,89 / 1,9–2,1 (0,15–0,63) |
| Q4 F3 · B3 (Summe Überschuss über die Werte) | **+55,2 · +47,4** | −7,5 · −4,0 |

**Die Regel ist draußen, wenn der Kurs im Saldo nicht steigt** (Summe der Draußen-Erträge ≈ 0); zufällig gelegte
Draußen-Zeiten gleicher Länge verpassen dagegen die halbe Drift. Die Schwankung meidet sie **nicht** besser als der Zufall.
Darum ist der **Volatilitätsarm** beim Endvermögen schwach (BTC 0,05, ETH 0,13–0,15 des Haltens, Rang 0,21–0,70) und der
**feste Mix** gleichen Anteils fast wertlos (BTC 0,04) — beim Endvermögen kehrt sich die Rangfolge aus §17.2 Nr. 2 um.
Die Differenz Form − Volatilität (gemeinsam verschoben) hat Rang 0,99–1,00.

### 18.3 Wann — eigene Nullwelt je Teilfenster (Gegenprüfung, eigener Weg)

| ab | BTC F2 | BTC F3 | ETH F2 | ETH F3 | ETH B2 | ETH B3 |
|---|---|---|---|---|---|---|
| Fensteranfang | 5,07 (1,00) | 11,49 (1,00) | 10,62 (1,00) | 4,65 (1,00) | 5,90 (0,99) | 4,89 (0,99) |
| 2014 | 2,34 (0,99) | 3,41 (1,00) | | | | |
| 2017 | 1,02 (0,96) | 1,71 (0,99) | 8,21 (0,99) | 4,22 (0,99) | 5,24 (0,99) | 6,90 (0,99) |
| 2021 | 1,76 (0,96) | 2,56 (0,99) | 1,93 (0,97) | 5,23 (1,00) | 3,38 (1,00) | 4,37 (1,00) |
| 2023 | **0,94 (0,94)** | **0,73 (0,81)** | 1,45 (0,91) | 1,59 (0,94) | 2,13 (0,97) | 1,35 (0,88) |
| 2024-01-11 | **1,16 (0,86)** | **0,74 (0,44)** | 1,57 (0,79) | 2,72 (0,98) | 2,30 (0,93) | 1,48 (0,74) |

Endvermögen ÷ Halten (Rang). **BTC:** 57–58 % der Summe aus drei Jahren (2011, 2013, 2021), 14 von 16 Jahren positiv; **ab
2023 schlägt der Filter das Halten nicht mehr**, gegen den Zufall nur F2 noch knapp. **ETH:** 7–10 von 11 Jahren positiv,
auch ab 2023/2024 über Halten (1,35–2,72). ⚠️ Kurze Teilfenster (2024: 131 Verschiebungen) sind schwach; kein Teilfenster
ist ein Urteil.

### 18.4 Verzögerung — kein Vorgriff, aber ein Endvermögen, das an einzelnen Tagen hängt

Position zusätzlich d Tage später: BTC F2 d0/1/2/3/5/10/20 = 5,07 / 12,76 / 6,31 / 6,18 / 7,14 / 1,34 / 0,59 (Rang 1,00 bis
d5, 0,99 / 0,96); F3 11,49 / 12,05 / 21,41 / 17,48 / 8,05 / 0,54 / 0,12 (Rang 1,00 bis d5, 0,96 / 0,86). ETH: Rang 0,96–0,99 bis
d3, bei d5 0,89–0,99, bei d10 0,86–0,96, bei d20 0,70–0,93.
**Der Rang trägt 1–5 Tage Verspätung** — also kein Vorgriff; das **Endvermögen** selbst springt um den Faktor 2–4 je Tag.
Für eine Aussage taugt der **Rang** (bzw. der Mittelwert-Teil), nicht die Höhe des Endvermögens.

### 18.5 Q4 große Altcoins je Wert (F3, B3)

65 Werte: Rang im Mittel 0,72 / 0,65 (gewichtet 0,77 / 0,73), Rang ≥ 0,90 bei 18 / 17, über Halten 62 / 51. Gegen 200 Welten
ohne Trend: **F3 p ≈ 0,02, B3 p ≈ 0,10.** Mit späterem Eintritt fällt der Rang (Eintritt ab 2023: 0,62 / 0,49; ab 2024:
0,58 / 0,46). „Über Halten“ heißt hier vor allem: Halten fiel.

### 18.6 Gegenprüfung (eigener Weg)

| Prüfung | Ergebnis |
|---|---|
| BTC/ETH Endvermögen, Mittelwert-Teil, Verzögerung d1/d2 mit pandas neu (eigene Zustände, eigene Zeitregel) | **gleich** (zuerst einen Tag abweichend: mein Weg führte am Entscheidungsschluss aus — korrigiert, dann gleich) |
| Q4: 5 Werte je Form neu | Endvermögen **gleich** (≤ 6e-15) nach Korrektur der ersten zwei Fenstertage (Zustand vor Fensterbeginn statt „drin“, Ursache nachgewiesen); Rang ± 0,04 (Verschiebungsbereich Tage statt Wochen) |
| Eichung: dieselben Welten wie §16 | Rang r je Welt **gleich** (1.000/1.000, alle 6 Formen) |
| Quoten neu gezählt, eigene Clopper-Pearson-Grenze (Binomialsumme) | **gleich** |
| Drift-Welt wirkt | Rang r in 995 bzw. 997 von 1.000 Welten anders als ohne Drift |

### 18.7 Zwischenfazit zum Ziel

- **Der Trendzustand trägt Information über die DRIFT** — die Richtung dessen, was kommt (eine **Bewertung**, kein Fakt):
  in Draußen-Zeiten steigt der Kurs im Saldo nicht, in zufälligen Zeiten gleicher Länge schon. Geeicht, gegengeprüft, bei
  BTC, ETH und (schwächer) den großen Altcoins, robust gegen 1–5 Tage Verspätung.
- **Das ist nicht, was §17 gemessen hat**: die Tiefe senkt er nicht besser als der Zufall (dort zählt die Schwankung). Beides
  stimmt zugleich.
- ⚠️ **Kein Befund:** nachträglich gewählte Zielgröße, mehrere Blickwinkel, gesehene Daten. Bei **BTC ab 2023 nicht mehr
  sichtbar** (Messfokus ab 2023/2024!). Ein sauberer **unabhängiger Krypto-Weg fehlt**: SOL und Q4 F2/B2 sind ungesehen, aber
  klein (die Positivkontrolle für die Tiefe fiel dort), Q5 ist über Q6 teilweise gesehen; Vorwärtsdaten am NB brauchen Jahre.
- **Für die Spot-Führung** wäre die Frage nicht „Tiefe senken“, sondern „**Anteil senken, ohne die Drift zu verlieren**“
  (Trend-Anteil ≈ 55 %: über das ganze Fenster weit über Halten, bei BTC ab 2023 etwa Halten oder darunter; ein fester Anteil
  gleicher Höhe verliert fast alles: BTC 0,04, ab 2023 0,57). Das ist eine
  **neue Frage** und braucht eine eigene Vorabfestlegung — nicht diese Messung nachgeschoben.
- **Entscheidung beim Nutzer:** als eigener W-Weg vormerken (Grundsatzentscheid erst nach allen Optionen) oder sofort eine
  Vorabfestlegung entwerfen; daneben W-VIII.
- **Entschieden 21.11. (E-183, Nutzer: *„Als W-Weg vormerken“*):** vorgemerkt als **W-XI** in der Voranalyse Scheideweg Fall 4 §7;
  keine Messung, keine Vorabfestlegung jetzt; weiter mit W-VIII.

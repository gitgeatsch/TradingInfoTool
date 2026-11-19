# Vorabfestlegung Trendfilter je Asset — Fassung 2 (19.11.2026)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Stand: FASSUNG 2.1 — gegengeprüft 19.11., 4 MUSS und 9 SOLLTE eingearbeitet (§13). Nichts gemessen, kein Ertrag angesehen.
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

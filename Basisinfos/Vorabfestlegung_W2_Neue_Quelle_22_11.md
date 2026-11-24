# Vorabfestlegung W-II — Preisabstand anderer Börsen und Orderbuch-Schieflage (22.11.2026, VOR jeder Ladung)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Auftrag:** E-185, Nutzer 22.11.: *„1 Beide gemeinsam“* · Herkunft: [`Voranalyse_W2_Neue_Quelle_22_11.md`](Voranalyse_W2_Neue_Quelle_22_11.md) §5 ·
Messanlage aus [`Vorabfestlegung_W8_Liquiditaet_je_Tag_21_11.md`](Vorabfestlegung_W8_Liquiditaet_je_Tag_21_11.md) §2–§3.
**Werkzeuge (noch nicht gebaut):** Ladung `Rechenkern_02_10/w2_lade_preisabstand.py`, `w2_lade_orderbuch.py` · Anlage, Selbsttest und
Messung `w2_quelle.py` · zweiter Weg `w2_quelle_gegen.py`.
**Stand 23.11. abends:** gemessen, genau einmal (§9.4) — **(A) und (B) tragen nicht** → W-II beantwortet (§7).
(Stand 23.11. nachmittags: beide Ladungen erledigt (§9.1, §9.2), Werkzeuge gebaut, Selbsttest bestanden (§9.3) — gemessen war nichts.)
⚠️ (Fassung 22.11.:) **Geladen ist nichts, gemessen ist nichts.** Diese Festlegung steht **vor** jeder Ladung; nichts in ihr stammt aus einem Blick der
neuen Größen gegen einen Ertrag.

## 0. In sechs Sätzen

1. Gefragt wird: **Ordnet eine Information über das Asset, die nicht aus dem Binance-Kurs stammt, die REGEL0-Einstiege desselben
   Tages?** Zwei Kandidaten, eine feste Familie: **(A) Preisabstand anderer Börsen** und **(B) Orderbuch-Schieflage**.
2. Zielgröße, Statistik und Nullwelt sind **dieselben wie W-VIII**; neu ist nur das Merkmal. Beide werden in **einem** Lauf genau
   einmal gemessen; Holm über zwei.
3. **(A)** ist die **Abweichung des Preisabstands vom eigenen Üblichen**: Wie viel teurer als sonst ist das Asset gerade an
   Upbit/Bithumb/Coinbase gegenüber Binance? Richtung: **höher → besser** (der Rückgang ist örtlich, Gegenbewegung wahrscheinlicher).
4. **(B)** ist die **Schieflage des Binance-Orderbuchs** innerhalb ±1 % und ±2 % um den Kurs. Richtung: **mehr Kaufseite → besser**.
5. Beide Merkmale stammen aus der **Signalstunde**, also aus Daten, die beim Signal vorliegen (Informationszeitpunkt wie G7 Stufe 3).
   Das ist strenger als W-VIII, mit Absicht: Der Betrieb sieht beim Signal genau das.
6. Erst nach dieser Festlegung kommen die zwei Ladungen, je mit eigenem Ja (§8). Danach folgen Selbsttest und zweiter Weg, dann die
   Messfreigabe.

## 1. Menge und Zeitpunkt

| | |
|---|---|
| Ausgang | Menge b aus G7 Stufe 3 (`g7_stufe3_menge_b.csv`): 2.435 Einstiege, 551 Symbole, 2025-12-02 – 2026-10-29 |
| Zeitpunkt | Spalten wie G7 Stufe 3 (S3-5): Kerzen tragen die **Anfangsstunde**; `signalstunde` endet zur vollen Stunde t = `stunde`, dem **Informationszeitpunkt**. Die Zielgröße beginnt erst beim Schluss der Einstiegsstunde (t + 1 h) |
| Merkmalsfenster | **nur die Signalstunde** [t − 1 h, t) — bei (A) die Stundenkerze mit Beginn `signalstunde`, bei (B) die Orderbuch-Aufnahmen mit Zeitstempel in diesem Fenster. Nichts ab t |
| Hauptmenge je Kandidat | Merkmal bekannt (§2/§3) **und** `ertrag_s` bekannt, davon nur Tage mit **≥ 2** solchen Einstiegen; Spot- **und** Terminmarkt-Einstiege gemeinsam (anders als W-VIII: das Merkmal ist kein Volumen, die Märkte sind vergleichbar) |
| Erwartete Größe (Voranalyse, nur Symbolabdeckung) | (A) ≈ 1.720 Einstiege · 292 Tage; (B) ≈ 2.241 Einstiege · 311 Tage. Die tatsächlichen Zahlen stehen erst nach der Ladung fest und werden **vor** dem Selbsttest hier nachgetragen (§9) |
| Mindestmaß | je Kandidat **≥ 20 Blöcke** (15 T, messnorm); sonst kein Urteil für diesen Kandidaten |

## 2. Merkmal (A) — Abweichung des Preisabstands

| | |
|---|---|
| Börsen | **Upbit** und **Bithumb** (KRW-Märkte) · **Coinbase** (USD-Märkte). Gleicher Ticker wie Binance (ohne 1000er-Präfix) |
| Fremdpreis | Schluss der Stundenkerze, Beginn = `signalstunde` (UTC, aus dem Antwortfeld der Börse, **nie** aus dem angefragten Zeitpunkt — Bithumb deutet `to` als KST, §10). Umrechnung in USDT **an derselben Börse, in derselben Stunde**: KRW über `KRW-USDT`, Coinbase-USD über `USDT-USD` |
| Binance-Preis | Schluss derselben Stunde aus der Reihe, auf der `ertrag_s` gerechnet ist (lokale Kopie `data/_g7/kurse`, Spot oder Terminmarkt wie in B5) |
| Abstand | p_b(h) = ln(Fremdpreis_b(h) / Binance(h)) je Stunde h |
| **Merkmal** | x_A = Mittel über die vorhandenen Börsen von **p_b(Signalstunde) − Median p_b(h)** über die **168 Stunden davor** (h < Signalstunde) |
| Warum die Abweichung, nicht der Abstand selbst | Der Abstand eines Assets hat ein festes Niveau (Kapitalverkehr Korea, Börsenbestand) — das ist eine Eigenschaft des Assets, nicht des Augenblicks. Die Wette fragt nach dem Augenblick: Ist der Rückgang **gerade jetzt** auf Binance stärker als anderswo? Das Niveau bleibt als Auskunft (§6 b) |
| Eine Börse zählt für einen Einstieg nur, wenn | (1) in der Signalstunde dort **gehandelt** wurde (Kerze vorhanden; fehlende Kerze = kein Handel, kein Fortschreiben); (2) **≥ 84** der 168 Vorstunden auf beiden Seiten vorhanden sind; (3) **Ticker-Identität:** \|Median p_b\| < ln 1,25, sonst ist es eine andere Münze oder ein abgeschotteter Markt (EDGE, KAVA an Bithumb) |
| Richtung | einseitig **oben**: höheres x_A (anderswo teurer als sonst) → besser |
| Ausschluss | keine Börse zählt → Einstieg ohne x_A |

## 3. Merkmal (B) — Orderbuch-Schieflage

| | |
|---|---|
| Quelle | Binance-Archiv `data/futures/um/daily/bookDepth/<SYM>USDT/` (Tagesdatei des Datums der Signalstunde); Terminmarkt-Buch auch für Spot-Einstiege (dasselbe Asset) — 1000er-Präfix wie in der Voranalyse |
| Erwartetes Format | `timestamp, percentage, depth, notional`; Stufen ±1 … ±5 %, kumuliert vom Kurs aus. **Weicht das Format ab** (andere Stufen, nicht kumuliert), hält das Werkzeug an und ich lege es dir vor — keine stille Anpassung |
| Schieflage je Aufnahme | I_k = (Kauf_k − Verkauf_k) / (Kauf_k + Verkauf_k) auf `notional`, für k = 1 % und 2 % |
| **Merkmal** | x_B = Mittel über alle Aufnahmen der Signalstunde von ½ (I_1 + I_2) |
| Eine Aufnahme zählt, wenn | beide Seiten auf beiden Stufen > 0 sind |
| Einstieg zählt, wenn | **≥ 30** gültige Aufnahmen in der Signalstunde (bei 30-s-Takt also mindestens ein Viertel) |
| Warum die Schieflage, nicht die Tiefe | die Tiefe hängt an der Liquidität, die in W-VIII nicht trug; neu ist nur die Richtung des Buchs. Die Tiefe bleibt Auskunft (§6 f) |
| Richtung | einseitig **oben**: höheres x_B (mehr Kaufseite) → besser |

## 4. Zielgröße, Statistik, Urteil

| | |
|---|---|
| Zielgröße | `ertrag_s` aus B5 **unverändert** (`data/_g7/regel0/stufe3_zielgroesse_b.csv`): ln(Schluss +24 h / Schluss) / σ (Std. der Tageslog-Erträge 60 T vor dem Einstiegstag) |
| Statistik | wie W-VIII: je Tag q = Rang von x auf [−0,5; +0,5] (**höchstes x +0,5**), e = `ertrag_s` minus Tagesmittel; **S = Σ q·e / Σ q²** = Unterschied in σ zwischen dem höchsten und dem niedrigsten Einstieg desselben Tages |
| Haupt-Nullwelt | **Platzhalter** wie W-VIII §3: Asset-Niveau über die Assets vertauscht, Abweichung davon je Asset mit zufälligem Vorzeichen; 2.000 Ziehungen je Kandidat. p = Anteil der Nullwelt ≥ S. **Auskunft:** Vertauschung im Tag |
| **Holm über zwei** | kleinerer p ≤ **0,025** → dieser Kandidat trägt; dann der andere bei p ≤ **0,05**. Ist der kleinere p > 0,025, trägt **keiner** |
| „trägt“ | nach Holm **und** ≥ 20 Blöcke |
| Gegenrichtung | p(unten) ≤ 0,025 — keine Aussage nach vorn, nur Vermerk |

## 5. Selbsttest und Auflösung (nach der Ladung, vor dem Blick)

| | |
|---|---|
| Generatoren | wie W-VIII: G-Asset, G-Asset+Zeit (Niveauanteil und Beharrlichkeit **aus dem jeweiligen echten Merkmal** geschätzt — Merkmal allein, ohne Ertrag), G-Handel; je auf der **echten** Hauptmenge und dem **echten** `ertrag_s` |
| Umfang | 1.000 Ziehungen, Nullwelt je Ziehung 400 |
| Soll | je Kandidat einzeln bei 0,025: ≤ 2,5 % (Toleranz 3,5 %); **die Familie** (beide Platzhalter zugleich, Holm): ≤ 5 % (Toleranz 6,5 %) |
| Bei Überschreitung | Genauigkeitslauf mit neuem Startwert und 4.000 Ziehungen wie W-VIII §3.1; erst dann Ursache und Entscheidung — die Anlage wird nicht still geändert |
| Auflösung | Pflanzung e + s·q eines Platzhalters in **einen** Kandidaten, s = 0,05 / 0,10 / 0,20 / 0,30 / 0,50 σ, 300 Ziehungen je Stärke, Fundquote **unter Holm**. Wird vor der Messfreigabe ausgewiesen |

## 6. Auskunft nach der Messung (kein Urteil, vorab festgelegt)

| | |
|---|---|
| a | (A) je Börse einzeln (Upbit, Bithumb, Coinbase) |
| b | (A) das Niveau p_b(Signalstunde) statt der Abweichung |
| c | je Kandidat: Spot- und Terminmarkt-Einstiege getrennt |
| d | je Kandidat: Halbzeiten (Dez.–Apr. / Mai–Okt.) und nur die gemailten Einstiege (Menge a) |
| e | je Kandidat: obere − untere Tageshälfte in `ertrag_s`, Ertrag 24 h roh und Chance − Spiegel (A24 − B24) |
| f | (B) Tiefe ±2 % im Verhältnis zum Umsatz 24 h, und die Schieflage nur bei ±1 % bzw. nur bei ±2 % |
| g | beide Merkmale zusammen auf den gemeinsamen Einstiegen (Rangsumme) — **nur Auskunft**, kein dritter Test |

⚠️ Was die Auskunft zeigt, ist **kein Befund** und keine neue Hypothese (sonst würde auf gesehenen Daten gesucht — vgl. W-VIII §7 e).

## 7. Was das Ergebnis bedeutet — vorab

| Ergebnis | Folge |
|---|---|
| **ein Kandidat oder beide tragen** | erste Asset-Information außerhalb des Binance-Kurses, die REGEL0-Einstiege eines Tages ordnet; Kandidat für W-VIII Form b als **Gewicht**. Vor jedem Betrieb: Erreichbarkeit am NB nachweisen, Vorwärtsprotokoll — **nur Hinweis bis zum Vorwärtstest** |
| **keiner trägt** | **W-II ist beantwortet**: Es gibt keine freie, rückwirkend messbare Quelle mehr, die das Asset neu beschreibt (Voranalyse §2). Kein weiterer Kandidat ohne neue Quelle **und** neue Begründung; zurück an den Scheideweg (§8 der Fall-4-Voranalyse) |
| **Gegenrichtung** | keine Regel daraus; Vermerk |

## 8. Die zwei Ladungen — je ein eigenes Ja

| | L-A Preisabstand | L-B Orderbuch |
|---|---|---|
| Quelle | öffentliche Schnittstellen `api.upbit.com`, `api.bithumb.com`, `api.exchange.coinbase.com` (ohne Schlüssel) | `data.binance.vision` (öffentliches Archiv, ohne Schlüssel) |
| Umfang | je Einstieg und Börse **eine** Abfrage über 169 Stundenkerzen (Upbit/Bithumb 200, Coinbase 300 je Abfrage) ≈ **4.200 Abfragen**, dazu `KRW-USDT` und `USDT-USD` für den ganzen Zeitraum ≈ 110 Abfragen; wenige MB | je Symbol-Tag eine gepackte Tagesdatei, höchstens **2.241 Dateien ≈ 1,1 GB** (0,33–0,53 MB je Datei) |
| Tempo | gedrosselt unter den Grenzen der Börsen (Upbit/Bithumb ≤ 8/s, Coinbase ≤ 5/s) → etwa 20–40 Minuten | ≤ 5 Dateien/s → etwa 15–30 Minuten |
| Ablage | `data/_w2/preisabstand/` (Rohantworten je Börse, dann eine Tabelle) | `data/_w2/bookdepth/` (Zips), Auswertung lokal in eine Tabelle |
| Was die Ladung ausgibt | Abdeckung, Ausschlüsse (Handel, Vorstunden, Ticker-Identität), Verteilung von x_A — **ohne** Ertrag | Abdeckung, Formatprüfung, Verteilung von x_B — **ohne** Ertrag |
| Berührt | nichts am NB, nicht die Produktionsdatei, kein LLM | ebenso |

Wiederholbar: beide Ladungen schreiben nur in ihren eigenen Ordner und überspringen schon Vorhandenes.

## 9. Nach der Ladung, vor dem Selbsttest

### 9.1 L-A Preisabstand — geladen 22./23.11.2026 (Freigabe Nutzer 22.11.: *„Ja, L-A laden“*)

Belege: `Rechenkern_02_10/w2_lade_preisabstand.py` → `data/_w2/preisabstand/lauf.txt` (und `w2_lade_preisabstand.txt`), Merkmal
`data/_w2/preisabstand/x_a.csv`. **Kein Ertrag angesehen** — gezählt wurde nur, ob `ertrag_s` vorhanden ist.

| | |
|---|---|
| Ladung | 4.159 Kerzenabfragen + Wechselkurse, **0 Fehler**, 45 min (Kurzprobe 5 je Börse vorher). Bithumb war beim ersten Start in Wartung (bis 22:30 UTC); das Werkzeug speichert seitdem nur Antworten, die eine Kerzenliste sind |
| Wechselkurse | KRW-USDT Upbit 8.385 h, Bithumb 8.386 h (Median 1.476) · USDT-USD Coinbase 8.276 h (Median 0,9995) |

| Börse | gelistet (Einstiege) | gültig | damals nicht gelistet | kein Handel in der Signalstunde | zu wenig Vorstunden | Ticker-Identität |
|---|---|---|---|---|---|---|
| Upbit | 1.219 | **1.060** | 147 | 6 | 2 | 4 (EDGE) |
| Bithumb | 1.604 | **1.419** | 103 | 72 | 2 | 8 (EDGE 4, SOLV 3, XVS 1) |
| Coinbase | 1.351 | **1.258** | 52 | 32 | 4 | 5 (EDGE 4, IOTX 1) |

| | |
|---|---|
| x_A bekannt | **1.618** Einstiege · Börsen je Einstieg: 1 → 336, 2 → 445, 3 → 837 (817 ohne x_A) |
| **Hauptmenge (A)** | **1.574 Einstiege · 273 Tage · 331 Assets · 23 Blöcke** (≥ 20 ✔) — Voranalyse erwartete ≈ 1.720 / 292 nach Symbolabdeckung; der Unterschied sind vor allem Assets, die damals dort noch nicht gelistet waren |
| Verteilung x_A | P5 −0,43 % · P25 −0,12 % · Median −0,01 % · P75 +0,09 % · P95 +0,43 % — schmal, wie in der Voranalyse befürchtet (Risiko 1) |
| Niveau p_b(Signalstunde) | Upbit Median −0,01 % (P5–P95 −0,42 … +0,53 %) · Bithumb −0,11 % (−1,36 … +0,35 %) · Coinbase 0,00 % (−0,30 … +0,37 %) |

**Prüfung und Gegenprüfung**

| | |
|---|---|
| Zweiter Weg (`w2_preisabstand_gegen.py`: eigenes Einlesen, datetime, SQL je Fenster, statistics.median) | Gültigkeit gleich bei **2.435 von 2.435**, größte Abweichung im Wert **1,0e-16** |
| Dritter Blick (`w2_preisabstand_stichprobe.py`, je Börse 10 Einstiege **frisch** abgefragt) | Signalstunden-Schluss gespeichert = frisch: Upbit 10/10, Bithumb 10/10, Coinbase 9/10 + 1 Fall ohne Kerze in **beiden** (ALICE, kein Handel) |
| Vorgriff | Upbit/Bithumb liefern keine Kerze nach der Signalstunde (0); Coinbase liefert aus dem Anfragefenster höchstens **+1 h** (1.271 Antworten) — verworfen, nie benutzt |
| Ticker-Identität | EDGE an allen drei Börsen verworfen (wie Voranalyse). AI, BLUR, KAVA (Voranalyse: heute ×1,28–2,1) lagen in ihren Fenstern **innerhalb** der Grenze — die heutige Abweichung entstand später. ⚠️ AI am 21.10.2026 hat an allen drei Börsen einen Median von −10 … −12 % (unter der Grenze 22 %, also gültig); die Abweichung vom eigenen Median nimmt dieses Niveau heraus. Ein Einstieg, vorab geregelt, nicht nachträglich geändert |

### 9.2 L-B Orderbuch — geladen 23.11.2026 (Freigabe Nutzer 23.11.: *„Ja, L-B laden“*) · Format angehalten (§3), entschieden E-186, ausgewertet

Belege: `Rechenkern_02_10/w2_lade_orderbuch.py` → `data/_w2/bookdepth/lauf.txt` (und `w2_lade_orderbuch.txt`), Format
`w2_orderbuch_format.py/.txt`, Prüfsummen `w2_orderbuch_gegen.py --nur-pruefsummen` → `w2_orderbuch_pruefsummen.txt`.
**Kein Ertrag angesehen, kein x_B gerechnet.**

| | |
|---|---|
| Zuordnung Asset → Perpetual | exchangeInfo, USDT, `PERPETUAL`, **jeder Status** (auch eingestellte): 659 Perpetuals · **484 von 551 Assets** · Präfix gefunden bei BONK, FLOKI, LUNC, PEPE, SHIB, XEC (je 1000…) · keine Mehrdeutigkeit |
| ⚠️ Korrektur der Zählung, VOR der Ladung | die Voranalyse zählte 2.241 Einstiege; Symbole der Menge b, die **selbst** schon das Präfix tragen (1000CAT 38, 1000000BOB 4, 1000000MOG 2, 1000RATS 2, 1000SATS 2, 1000CHEEMS 1 = **49**), fehlten dort — sie sind dasselbe Asset. Aufträge **2.290** (+2 %), Regel „dasselbe Asset“ unverändert |
| Ladung | 2.290 Aufträge, 22 min (4 Stränge, zusammen ≤ 5/s) · **2.256 Dateien, 1.108 MB, 0 Fehler** · 34 nicht im Archiv (RAD 6, FTT 5, DGB 4, STRAX 4, GLMR 3, RAY 3, SC 2, je 1: AI, BANANAS31, BNB, EPIC, KAT, NAORIS, TURBO) · 4 Abrufe scheiterten zuerst an Symbolen mit chinesischen Zeichen (Adresse nicht kodiert) — behoben, nachgeladen |
| Prüfsummen (dritter Blick) | SHA-256 von 40 zufälligen Dateien gegen die `.CHECKSUM` des Archivs, frisch: **40 von 40** |
| Nebenbei | `ARBUSDT-bookDepth-2025-12-02.zip` liegt mit im Ordner (erster Formatblick vor dem Werkzeug, kein Auftrag; wird nicht gelesen) |

**Die Formatabweichung (§3: anhalten, vorlegen)**

| | |
|---|---|
| Was | seit **2026-01-15 07:01:04 UTC** führt das Archiv eine **zusätzliche Stufe ±0,2 %** (12 statt 10 Stufen); **2.019** Dateien mit, **238** ohne (alle bis 2026-01-14) |
| Spalten | unverändert in allen 2.257 Dateien |
| Kumuliert | je Seite steigt die Tiefe mit dem Abstand **einschließlich** ±0,2: 6.241.606 Aufnahmen, **0** Verstöße — ±1 und ±2 bleiben „kumuliert vom Kurs aus“ |
| ±1 % vor/nach | I_1 als Tagesmittel je Datei (ganzer Tag, nicht die Signalstunde): ohne ±0,2 Median +0,077 (P5 −0,050, P95 +0,251) · mit ±0,2 Median +0,084 (−0,043 … +0,246) — kein Sprung erkennbar |
| Tag mit beiden Formaten | nur 2026-01-15 (innerhalb der Datei, ab 07:01) |
| Was das Merkmal braucht | nur ±1 und ±2 — beide sind in **jeder** Datei vorhanden |

**Entschieden E-186** (Nutzer 23.11.: *„1 Nur ±1/±2 lesen“*): die Festlegung gilt wörtlich, x_B liest nur ±1/±2; die
Formatprüfung lässt genau die zwei Stufensätze zu und prüft weiter Spalten und Kumulierung.

**Auswertung x_B** (`w2_lade_orderbuch.py --nur-auswerten`, Merkmal `data/_w2/bookdepth/x_b.csv`, kein Ertrag angesehen)

| | |
|---|---|
| Formatprüfung | 2.256 Dateien (2.019 mit ±0,2, nicht gelesen) · 6.240.567 vollständige Aufnahmen · unvollständig 0 · **nicht kumuliert 0** · fremdes Datum 0 · Takt 30 s |
| Ausschlüsse | kein Perpetual 145 · nicht im Archiv 34 · < 30 gültige Aufnahmen **11** — alle mit **0** Aufnahmen in der Signalstunde, Archivlücken am 2026-10-07 (6) und 2026-10-09 (5) |
| Aufnahmen je Signalstunde | P5 104 · Median 120 · P95 120 · Zeitstempel im Fenster frühestens +0:00:01, spätestens **+0:59:35** — nichts ab t |
| x_B bekannt | **2.245** Einstiege (Spot 950 · Terminmarkt 1.295) |
| **Hauptmenge (B)** | **2.208 Einstiege · 308 Tage · 470 Assets · 23 Blöcke** (≥ 20 ✔) — Voranalyse erwartete ≈ 2.241 / 311 |
| Verteilung x_B | P5 −0,078 · P25 +0,034 · Median +0,099 · P75 +0,169 · P95 +0,297 — deutlich breiter als x_A; das Buch ist im Mittel kauflastig |
| I_1 / I_2 allein | ±1 %: P5 −0,112 · Median +0,078 · P95 +0,285 · ±2 %: P5 −0,079 · Median +0,121 · P95 +0,338 · Korrelation **0,81** |

**Prüfung und Gegenprüfung**

| | |
|---|---|
| Zweiter Weg (`w2_orderbuch_gegen.py`: csv-Modul statt pandas, datetime-Fenster, Wörterbuch je Aufnahme, statistics.fmean) | Gültigkeit gleich bei **2.435 von 2.435**, Zahl gültiger Aufnahmen gleich bei allen, größte Abweichung im Wert **2,2e-16** |
| Dritter Blick | SHA-256 von 40 Zufallsdateien gegen `.CHECKSUM` des Archivs, frisch: **40 von 40** |
| Vorgriff | spätester benutzter Zeitstempel +0:59:35 nach Beginn der Signalstunde, also vor t |

**Nächster Schritt:** `w2_quelle.py` — Anlage und Selbsttest (§5) auf beiden Hauptmengen, **ohne** Blick auf den Ertrag; dann `w2_quelle_gegen.py`; dann Messfreigabe (genau einmal). → erledigt in §9.3.

### 9.3 Anlage, Selbsttest, Auflösung — 23.11.2026 (Freigabe Nutzer 23.11.: *„Ja, Selbsttest“*) · **bestanden**, Messung noch nicht freigegeben

Belege: `Rechenkern_02_10/w2_quelle.py` → `w2_quelle_anlage.txt` (1.000 Ziehungen) und `w2_quelle.py --genauigkeit` →
`w2_quelle_genauigkeit.txt` (4.000, neuer Startwert) · zweiter Weg `w2_quelle_gegen.py` → `w2_quelle_gegen.txt` (300) und
`--genau` → `w2_quelle_gegen_genau.txt` (1.000). **Kein Merkmal gegen den Ertrag gerechnet**; S nur auf Platzhaltern.

| | (A) Preisabstand | (B) Orderbuch |
|---|---|---|
| Hauptmenge | 1.574 · 273 Tage · 331 Assets · **23 Blöcke** | 2.208 · 308 Tage · 470 Assets · **23 Blöcke** |
| je Tag (Median / P90 / max) | 5 / 11 / 24 | 6 / 12 / 28 |
| Spot / Terminmarkt (`zusatz`) | 813 / 761 | 949 / 1.259 |
| Gleichstände im Tag | 0 | 0 |
| ρ(x, σ) — Merkmal gegen Merkmal | +0,01 | −0,06 |
| gemeinsam | 1.515 Einstiege, ρ(x_A, x_B) −0,06 — die zwei Kandidaten messen Verschiedenes | |

**G-Asset+Zeit — Niveauanteil und Beharrlichkeit aus dem echten Merkmal (§5).** Roh gemessen: (A) Niveauanteil 0,40, Lag-1 der
Abweichung je Asset **−0,37** · (B) 0,37 / −0,11. ⚠️ Beide Kennzahlen sind bei median 2–3 Einstiegen je Asset roh **verzerrt** (die
Abweichungen vom eigenen Mittel summieren sich zu null → Lag-1 nach unten, Niveauanteil nach oben). Darum werden b und phi so
**kalibriert**, dass der Generator auf **derselben** Anlage dieselben rohen Kennzahlen liefert (Gitter, nur Merkmal): (A) **b 0,30,
phi −0,40** (liefert 0,40 / −0,40) · (B) **b 0,15, phi 0,20** (liefert 0,36 / −0,06). (A) ist **gegenbeharrlich** — folgerichtig, x_A ist
selbst schon die Abweichung vom eigenen 168-h-Median. Als vierte Zeile (nur Auskunft, zählt nicht) läuft G-Asset+Zeit wie W-VIII (b roh, AR 0,9).

**Selbsttest** (echtes `ertrag_s`, einseitig oben, Nullwelt je Ziehung 400; Toleranz je Kandidat 3,5 %, Familie 6,5 %):

| Generator | 1.000 Ziehungen (A) / (B) / Familie | **4.000 Ziehungen, neuer Startwert** (A) / (B) / Familie |
|---|---|---|
| G-Asset (nur Niveau) | 2,6 / 1,6 / 4,2 % | 3,0 / 3,0 / 5,8 % |
| G-Asset+Zeit (kalibriert) | 3,1 / 2,9 / 5,9 % | 2,9 / 3,0 / 5,8 % |
| G-Handel (unabhängig) | 3,2 / 2,4 / 5,6 % | 3,3 / 3,2 / **6,4 %** |
| Auskunft: wie W-VIII (AR 0,9) | 2,6 / 3,1 / 5,5 % | 3,2 / 2,6 / 5,7 % |
| Auskunft: Vertauschung im Tag · Gegenrichtung | 1,7–3,4 % | 2,3–3,1 % |

➤ **Bestanden** in beiden Läufen — alle Zellen in der Toleranz. ⚠️ Aber **knapp und systematisch über dem Soll** 2,5 / 5 %. Ursache zum
größten Teil **gerechnet, nicht vermutet:** mit p = Anteil der Nullwelt ≥ S und M Ziehungen ist die exakte Fehlalarmquote eines
gültigen Tests (⌊0,025·M⌋ + 1)/(M + 1) — bei **M = 400 also 2,74 %** (Familie ≈ 5,4 %), bei M = 200 2,99 % (≈ 5,9 %), bei **M = 2.000
(der Messung) 2,55 %**. Gegen diesen Erwartungswert bleibt ein **Rest von etwa +0,3 bis +0,5 Pp** (4.000 Ziehungen: Mittel je Kandidat
3,05 % gegen 2,74 %; G-Handel Familie 6,4 % gegen 5,4 %, ≈ +2,8 SE). ⚠️ **Lesart für die Messung:** die wahre Fehlalarmquote liegt
eher bei **≈ 3 % je Kandidat und ≈ 6 % für die Familie** als bei 2,5 / 5 %. Ein p knapp unter 0,025 ist entsprechend vorsichtig zu
lesen. Vermutete Ursache des Rests (nicht gemessen): der Platzhalter vertauscht Asset-Niveaus zwischen Assets mit sehr
verschiedener Einstiegszahl (1 bis 41), deren Mittel verschieden streuen — die Vertauschung ist dann nicht ganz austauschbar.
Wie W-VIII §3.1: **an der Anlage wird nichts geändert.**

**Auflösung** (Pflanzung `ertrag_s` + s·q eines kalibrierten Platzhalters in **einen** Kandidaten, der andere unbepflanzt; 300
Ziehungen je Stärke; Fund = unter Holm verworfen):

| s (höchster − niedrigster Einstieg desselben Tages) | 0,05 σ | 0,10 σ | 0,20 σ | 0,30 σ | 0,50 σ |
|---|---|---|---|---|---|
| in (A) — σ Median 4,40 % | 11 % | 37 % | **91 %** | 100 % | 100 % |
| in (B) — σ Median 4,74 % | 15 % | 41 % | **92 %** | 100 % | 100 % |

Die Anlage findet ab **≈ 0,2 σ** (≈ 0,9 % Unterschied zwischen höchstem und niedrigstem Einstieg eines Tages, obere gegen untere
Hälfte ≈ 0,45 %) sicher — etwas schwächer als W-VIII (0,20 σ: 98 %), wegen Holm und der kleineren Menge bei (A).

**Prüfung und Gegenprüfung**

| | |
|---|---|
| Rechenwege im Hauptwerkzeug (Platzhalter) | S Matrix gegen Tagesschleife ≤ 1,2e-16 · Vertauschung im Tag bleibt im Tag · Platzhalter erhält \|Abweichung\| · höchstes x = +0,5 · Holm an sechs Handfällen richtig |
| Zweiter Weg (`w2_quelle_gegen.py`: csv-Modul, eigene SQL, scipy-Rang, gestapelter groupby-Rang, eigene Nullwelt per Wörterbuch, Holm über sortierte p-Liste) | Hauptmengen **gleich** (1.574 / 2.208), Merkmal ≤ 1,1e-16 · `ertrag_s` **neu aus den Kursen** 1.574/1.574 und 2.208/2.208 gleich (≤ 5,4e-14) · S auf drei Wegen gleich (6 Stellen) · Nullwelt eigener Bauart: p-Unterschied 0,7 bzw. 0,4 SE · Holm 0 von 20.000 Paaren abweichend |
| Selbsttest G-Handel auf dem zweiten Weg (Nullwelt 200, Erwartung 2,99 / 2,99 / ≈ 5,9 %) | 300 Ziehungen: 5,3 / 1,7 / 6,3 % · **1.000 Ziehungen, neuer Startwert: 4,0 / 2,1 / 6,0 %** — (A) liegt ≈ +1 Pp über dem exakten Erwartungswert (≈ +1,9 SE), die Familie trifft ihn. Gleiche Richtung wie der Rest im Hauptwerkzeug, keine neue Ursache |

**Nächster Schritt (Fassung 23.11. nachmittags):** Messfreigabe — `w2_quelle.py --messung` **genau einmal** (Sperrdatei), danach `w2_quelle_gegen.py --messung`.

### 9.4 Messung — 23.11.2026, genau einmal (Freigabe Nutzer 23.11.: *„Ja, messen“*) · **(A) und (B) tragen nicht**

Belege: `w2_quelle.py --messung` → `w2_quelle_messung.txt` (Start 21:19:35, Sperrdatei `data/_g7/regel0/w2_quelle_MESSUNG_GELAUFEN.txt`,
Startwert 20261125, Nullwelt 2.000) · zweiter Weg `w2_quelle_gegen.py --messung` → `w2_quelle_gegen_messung.txt` · dritter Weg
Rangkorrelation je Tag → `data/_w2/w2_quelle_dritter_weg.txt`.

| | (A) Preisabstand | (B) Orderbuch |
|---|---|---|
| Hauptmenge | 1.574 · 273 Tage · 331 Assets · 23 Blöcke | 2.208 · 308 Tage · 470 Assets · 23 Blöcke |
| **S** (höchster − niedrigster Einstieg desselben Tages) | **+0,016 σ** | **−0,014 σ** |
| Platzhalter-Null Mitte / P5 / P95 | −0,001 / −0,103 / +0,102 | +0,002 / −0,098 / +0,099 |
| **p (oben)** | **0,385** | **0,603** |
| Auskunft Vertauschung im Tag p · Gegenrichtung p(unten) | 0,406 · 0,616 | 0,598 · 0,397 |
| **Holm über zwei** (kleinerer p 0,385 > 0,025) | **TRÄGT NICHT** | **TRÄGT NICHT** |
| obere Grenze grob (S + P95 der Null) | ≈ +0,12 σ ≈ 0,5 % | ≈ +0,08 σ ≈ 0,4 % |

➤ Beide liegen **mitten in der Nullwelt**, nicht am Rand — die Lesart ≈ 3 % / ≈ 6 % aus §9.3 spielt keine Rolle. Ein Effekt von 0,2 σ
(Auflösung 91–92 %) ist für beide **ausgeschlossen**.

**Prüfung und Gegenprüfung**

| | |
|---|---|
| Zweiter Weg (echtes Merkmal) | Hauptmengen gleich, `ertrag_s` aus den Kursen gleich (≤ 5,4e-14) · S auf drei Wegen gleich: (A) +0,016408, (B) −0,014046 · Nullwelt eigener Bauart p 0,405 bzw. 0,603 (Unterschied 1,4 bzw. 0,6 SE) · Holm 0 von 20.000 abweichend |
| Dritter Weg (Rangkorrelation x gegen `ertrag_s` je Tag, Tage mit ≥ 3) | (A) Mittel +0,003 (SE 0,036) auf 229 Tagen · (B) −0,005 (SE 0,026) auf 297 Tagen — beide null |

**Auskunft §6** (kein Urteil, kein Befund, keine neue Hypothese; die Nullwelt der Teilmengen ist breiter als ±0,10):

| | |
|---|---|
| a (A) je Börse | Upbit +0,033 · Bithumb −0,002 · Coinbase +0,105 |
| b (A) Niveau statt Abweichung | +0,011 |
| c Spot / Terminmarkt | (A) −0,058 / +0,065 · (B) +0,045 / +0,061 |
| d Halbzeiten Dez–Apr / Mai–Okt · nur gemailt | (A) −0,152 / +0,135 · +0,008 — (B) +0,046 / −0,061 · +0,011 (Halbzeiten mit wechselndem Vorzeichen) |
| e obere − untere Tageshälfte | (A) `ertrag_s` +0,006 σ, Ertrag 24 h −0,00 %, A24−B24 −0,057 · (B) +0,026 σ, −0,07 %, +0,013 |
| f (B) Tiefe/Umsatz · nur ±1 % · nur ±2 % | −0,045 · −0,012 · −0,062 |
| g Rangsumme beider (1.514 Einstiege, 267 Tage) | −0,058 |

**Folge (§7, vorab):** **W-II ist beantwortet.** Es gibt keine freie, rückwirkend messbare Quelle mehr, die das Asset neu beschreibt.
Kein weiterer Kandidat ohne neue Quelle **und** neue Begründung; zurück an den Scheideweg (Fall-4-Voranalyse §8).

## 10. Prüfung und Gegenprüfung dieser Festlegung

| Prüfpunkt | Ergebnis |
|---|---|
| Zielgröße, Statistik, Nullwelt gleich W-VIII | ✔ übernommen (W-VIII §2/§3), einzige Änderung: q rangt x statt −x (Richtung je Kandidat) |
| Informationszeitpunkt | ✔ nach G7 Stufe 3 S3-5 (t = Signalstunde + 1 h = `stunde`), Merkmal nur aus [t − 1 h, t) |
| Mehrfachtesten | ✔ zwei Kandidaten vorab genannt, Holm, ein Lauf, eine Sperrdatei `data/_g7/regel0/w2_quelle_MESSUNG_GELAUFEN.txt` |
| Regel 3 (kein Asset-Vorurteil) | ✔ Rang innerhalb des Tages, Asset-Niveau in der Nullwelt; bei (A) zusätzlich nur die Abweichung vom eigenen Üblichen |
| Regel 2 (Gebühren) | ✔ nicht Teil der Zielgröße |
| Kostenfrei | ✔ alle Quellen ohne Schlüssel und ohne Abo |
| Zeitkonvention an den Daten (Probe `w2_vorabfestlegung_pruef.py`) | `stunde` − `signalstunde` = 1 h bei **2.435 von 2.435**; `ertrag24` = Schluss(`stunde` + 24 h) / Schluss(`stunde`) − 1 auf **13 von 13** Spot-Stichproben → Kerzen tragen die Anfangsstunde, die Signalkerze schließt bei t |
| Börsenabfragen (je eine Probe) | Upbit: `to=…20:00Z` liefert als jüngste Kerze 19:00 UTC (= Signalstunde), 200 Kerzen ✔ · Bithumb: `to` mit `Z` wird **abgelehnt** (400), ohne Zeitzone gilt **KST** (20:00 → jüngste 10:00 UTC) — das Werkzeug fragt in KST an und wählt nach `candle_date_time_utc` ✔ · Coinbase: `USDT-USD` vorhanden, 300 Kerzen je Abfrage ✔ · `KRW-USDT` an Upbit und Bithumb ✔ |
| Dateizahl (B) | jeder Einstieg der Menge b ist ein eigener Symbol-Tag (2.435 verschieden) → höchstens 2.241 Dateien ✔ |
| Noch offen | Format `bookDepth` (bei Ladung), Zeitgleichheit der Kerzen (Werkzeug prüft je Antwort), Erreichbarkeit am NB (erst, falls etwas trägt) |

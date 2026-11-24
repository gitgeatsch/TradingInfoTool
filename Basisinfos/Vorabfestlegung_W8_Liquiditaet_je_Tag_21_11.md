# Vorabfestlegung W-VIII Option 2 — Liquidität innerhalb des Tages (21.11.2026, VOR der Messung)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Auftrag:** E-184, Nutzer 21.11.: *„2 Liquidität messen“* · Herkunft: [`Voranalyse_W8_Auswahl_je_Tag_21_11.md`](Voranalyse_W8_Auswahl_je_Tag_21_11.md) §5 ·
Hinweis 2.704 ([`Voranalyse_L_Liquiditaet_01_10.md`](Voranalyse_L_Liquiditaet_01_10.md) §10).
**Werkzeug:** `Rechenkern_02_10/w8_liquiditaet.py` · zweiter Weg `w8_liquiditaet_gegen.py` · Ursache Selbsttest `w8_liquiditaet_ursache.py`.
⚠️ **Gemessen ist nichts.** Bis hierher wurde die Liquidität nur gegen sich selbst und gegen σ angesehen, nie gegen einen Ertrag.

## 0. In fünf Sätzen

1. Gefragt wird: **Ordnet die Liquidität (USD-Volumen 24 h) die REGEL0-Einstiege desselben Tages** — sind die dünn gehandelten besser?
2. Richtung vorab aus 2024 (2.704): **geringe Liquidität besser**, einseitig; 2025–26 ist dafür unberührt.
3. Gemessen wird auf **1.682 Spot-Einstiegen** der Menge b an 283 Tagen (23 Blöcke), Zielgröße **dieselbe wie B5** (`ertrag_s`, 24 h, σ-normiert).
4. Die Nullwelt behält die **Beharrlichkeit je Asset** (87 % der Liquiditätsstreuung ist das Niveau des Assets), damit das Glück einzelner Assets nicht als Liquiditätswirkung durchgeht.
5. Auflösung: ab **0,2 σ (≈ 0,85 %)** Unterschied zwischen dünnstem und liquidestem Einstieg zu 98 % gefunden; um 0,1 σ (≈ 0,4 %) nur zur Hälfte.

## 1. Menge

| | |
|---|---|
| Ausgang | Menge b aus G7 Stufe 3 (`g7_stufe3_menge_b.csv`): 2.435 Einstiege, 2025-12-02 – 2026-10-29 |
| ⚠️ Terminmarkt | **690** Einstiege (28 %) haben Kurse und Volumen vom **Terminmarkt** (`stundenkurse_alle.db`, `_quelle.markt = futures`). Dieses Volumen ist mit Spot-Volumen **nicht vergleichbar** (meist ein Vielfaches); im selben Tagesrang würde es den Markt messen, nicht die Liquidität. 2.704 lief nur auf Spot |
| **Hauptmenge** | Spot (1.745), Liquidität bekannt (1.745), `ertrag_s` bekannt (1.707), Tage mit ≥ 2 solchen Einstiegen: **1.682 Einstiege · 283 Tage · 363 Assets · 23 Blöcke** (15 T, messnorm; ≥ 20 nötig) |
| Je Tag | Median 5, P90 10, max 25 Einstiege |
| Liquidität | Median 1,96 Mio USD (P10 0,22, P90 56,3) · Anteil des Asset-Niveaus an der Streuung von ln L **0,87** · ρ(ln L, σ) **+0,01** |
| Terminmarkt-Einstiege | nur **Auskunft**, unter sich gerangt (§4 d) |

## 2. Merkmal, Zielgröße, Statistik

| | |
|---|---|
| Merkmal | L = Σ Volumen × Schluss über die **24 lückenlosen Stunden bis einschließlich der Einstiegsstunde** (`stunde`, deren Schluss der Einstiegskurs ist) — Definition 2.704, kausal; x = ln L |
| Zielgröße | `ertrag_s` aus B5 unverändert: ln(Schluss +24 h / Schluss) / σ (Std. der Tageslog-Erträge 60 T vor dem Einstiegstag) |
| Statistik | je Tag q = Rang von −x auf [−0,5; +0,5] (dünnster +0,5, liquidester −0,5), e = `ertrag_s` minus Tagesmittel (Tagesklammer, driftfrei); **S = Σ q·e / Σ q²** = Unterschied in σ zwischen dem dünnsten und dem liquidesten Einstieg desselben Tages |
| Richtung | einseitig **oben** (geringe Liquidität besser, 2.704) |
| „trägt“ | S **über dem 95. Perzentil** der Haupt-Nullwelt (2.000 Ziehungen) **und** ≥ 20 Blöcke. S unter dem 5. Perzentil = Gegenrichtung, keine Aussage nach vorn |

## 3. Nullwelt und Selbsttest

**Haupt-Nullwelt „Platzhalter-Liquidität“:** x* = a_π(s) + v_s · d — das Niveau a je Asset wird über die Assets **vertauscht**, die
Abweichung d vom eigenen Niveau bekommt je Asset ein **zufälliges Vorzeichen**. So hat jedes Platzhalter-Merkmal dieselbe Beharrlichkeit
wie die echte Liquidität, aber keinen Bezug zum Ertrag. **Auskunft:** Vertauschung im Tag (wie A2 Teil 2).

**Selbsttest** (Platzhalter ohne Bezug zur Zukunft auf dem **echten** `ertrag_s`; 1.000 Ziehungen, Nullwelt je Ziehung 400; Soll ≤ 5 %, Toleranz 6,5 %):

| Generator | HAUPT | im Tag (Auskunft) |
|---|---|---|
| G-Asset (nur Niveau) | 4,9 % | 4,2 % |
| G-Asset+Zeit (Niveau 0,87, AR 0,9) | 4,2 % | 4,0 % |
| G-Handel (unabhängig) | **6,6 %** ⚠ | 5,7 % |

⚠ **G-Handel lag 0,1 Pp über der Toleranz — nach der Regel nicht bestanden.** Ursache: §3.1.

**Auflösung** (Pflanzung `ertrag_s` + s·q eines Platzhalters G-Asset+Zeit, 300 Ziehungen je Stärke; σ Median 4,25 %):

| s (dünnster − liquidester) | 0,05 σ (≈ 0,21 %) | 0,10 σ (≈ 0,43 %) | 0,20 σ (≈ 0,85 %) | 0,30 σ | 0,50 σ |
|---|---|---|---|---|---|
| Fundquote | 22 % | 52 % | **98 %** | 100 % | 100 % |

Die untere Tageshälfte gegen die obere unterscheidet sich etwa um s/2.

### 3.1 Ursache G-Handel 6,6 %

Genauigkeitslauf (`w8_liquiditaet_ursache.py`, **neuer Startwert**, **4.000 Ziehungen**, Nullwelt je Ziehung 400; 95-%-Band nach Wilson):

| Generator | HAUPT | im Tag (Auskunft) |
|---|---|---|
| G-Handel | **5,30 %** (4,65–6,04) | 5,05 % (4,41–5,77) |
| G-Asset+Zeit | **5,00 %** (4,37–5,72) | 4,28 % (3,69–4,95) |

➤ **Zufall der 1.000 Ziehungen, keine Bauart.** Bei 1.000 Ziehungen streut eine wahre Rate von 5 % mit ±0,7 Pp; 6,6 % liegt darin
nahe am Rand. Mit 4.000 Ziehungen liegt G-Handel bei 5,3 %, das Band schließt 5 % ein und liegt ganz unter der Toleranz 6,5 %.
Die Anlage hält ihr Soll; an der Anlage wird **nichts geändert**. ⚠️ Festgehalten bleibt: Der erste Lauf war nach der Regel
„nicht bestanden“, freigegeben wird auf Grund dieses Genauigkeitslaufs, nicht des ersten.

## 4. Auskunft nach der Messung (kein Urteil, vorab festgelegt)

| | |
|---|---|
| a | dünne Hälfte − liquide Hälfte je Tag: `ertrag_s`, Ertrag 24 h roh, Chance − Spiegel (A24 − B24) |
| b | S innerhalb der σ-Drittel |
| c | S je Halbzeit (Dez.–Apr. / Mai–Okt.) und nur auf den gemailten Einstiegen (Menge a) |
| d | Terminmarkt-Einstiege unter sich, mit eigener Platzhalter-Nullwelt |
| e | absolute Stufen wie 2.704 (< 1 · 1–5 · 5–20 · ≥ 20 Mio USD), `ertrag_s` abzüglich Tagesmittel |

## 5. Prüfung und Gegenprüfung (vor der Messung erledigt)

| | |
|---|---|
| Zweiter Weg | Liquidität per eigener SQL-Summe (24 Zeilen Pflicht): 1.682 Zeilen, größte Abweichung 1,1e-14 · Markt gleich · Hauptmenge zeilengleich |
| R-R11 Zielgröße | `ertrag_s` aus den Kursen neu gerechnet: **1.682 von 1.682 gleich** mit B5 (Abweichung ≤ 2,5e-14) |
| Statistik | Matrix gegen Tagesschleife (scipy rankdata) auf einem Platzhalter gleich (7,6e-17 bzw. 6 Stellen) · Vertauschung im Tag ist je Zeile eine Umordnung innerhalb der Tage |
| Sperre | `--messung` legt `data/_g7/regel0/w8_liquiditaet_MESSUNG_GELAUFEN.txt` an und verweigert jeden zweiten Lauf |

## 6. Was das Ergebnis bedeutet — vorab

| Ergebnis | Folge |
|---|---|
| **trägt** | erster Asset-Beitrag innerhalb des Tages auf REGEL0-Einstiegen; Kandidat für W-VIII Form b als Gewicht — **nur Hinweis bis zum Vorwärtstest**, Spread/Ausführung bei dünnem Handel nicht gemessen (2.704 Punkt 3) |
| **trägt nicht** | W-VIII ist im Kern beantwortet (wie Option 1), mit der Liquidität als letzter geprüfter Zahlen-Spur; der Engpass „Information über das Asset“ geht zu W-II |
| **Gegenrichtung** | der Hinweis 2.704 hält auf 2025–26 nicht; keine Regel daraus |

## 7. ERGEBNIS — Messung genau einmal, 22.11.2026 07:46 (Freigabe Nutzer 22.11.: *„ja - prüfen gegenprüfen und begründen mit empfehlung“*)

Belege: `Rechenkern_02_10/w8_liquiditaet_messung.txt`, `w8_liquiditaet_gegen_messung.txt`, Sperrdatei `data/_g7/regel0/w8_liquiditaet_MESSUNG_GELAUFEN.txt`.

> **TRÄGT NICHT.** Am selben Tag liefen die dünn gehandelten Einstiege **nicht** besser als die liquiden — eher minimal schlechter,
> ganz innerhalb des Zufallsbandes. Der Hinweis 2.704 (2024) hält auf 2025–26 innerhalb des Tages nicht.

| | |
|---|---|
| Hauptmenge | 1.682 Spot-Einstiege · 283 Tage · 363 Assets · 23 Blöcke |
| **S** (dünnster − liquidester desselben Tages) | **−0,030 σ** (≈ −0,13 %) |
| Platzhalter-Nullwelt (2.000) | Mitte +0,000 · P5 −0,094 · **P95 +0,091** · p(oben) 0,70 |
| Auskunft Vertauschung im Tag | P5 −0,098 · P95 +0,096 · p(oben) 0,69 |
| Urteil | **TRÄGT NICHT** (nicht über P95); keine Gegenrichtung (nicht unter P5) |
| Was ausgeschlossen ist | ein Unterschied ≥ 0,2 σ (≈ 0,85 %) in Richtung 2024 wäre zu 98 % gefunden worden; grob liegt die obere 95-%-Grenze bei S + (P95 − Mitte) ≈ **+0,06 σ (≈ 0,26 %)**. Die Größe von 2024 (0,5–1 %) ist damit für 2025–26 innerhalb des Tages **ausgeschlossen** |

**Gegenprüfung**

| | |
|---|---|
| Zweiter Weg (eigene SQL-Summe, scipy-Rang je Tag) | S −0,029557 — gleich; Liquidität, Hauptmenge, `ertrag_s` (1.682/1.682) gleich |
| Dritter Weg (andere Statistik, nur Auskunft) | Rangkorrelation je Tag gemittelt **−0,025** (247 Tage mit ≥ 3, positiv an 45 %) · Hälften per Median −0,034 σ — dieselbe Richtung, dieselbe Größenordnung |

**Auskunft (kein Urteil, vorab festgelegt)**

| | |
|---|---|
| a | dünne − liquide Hälfte je Tag: `ertrag_s` −0,034 σ · Ertrag 24 h −0,16 % · Chance−Spiegel (A24−B24) +0,009 |
| b | σ-Drittel: niedrig −0,011 · mittel +0,022 · hoch +0,020 |
| c | Dez.–Apr. −0,056 (707) · Mai–Okt. −0,011 (975) · nur gemailt +0,020 (713) |
| d | Terminmarkt-Einstiege unter sich: −0,079 (578 Einstiege, 204 Tage), P95 +0,160, p(oben) 0,79 — ebenfalls nicht |
| e | feste Stufen (Abstand zum Tagesmittel): < 1 Mio −0,033 (636) · 1–5 Mio +0,061 (451) · 5–20 Mio −0,015 (293) · ≥ 20 Mio −0,006 (302) |

⚠️ Zu e: 1–5 Mio liegt wie 2024 am besten, aber **ohne Ordnung** (< 1 Mio schlechter als ≥ 20 Mio) und als nachträglicher Blick auf
eine von vier Stufen — **kein Befund**, keine neue Hypothese daraus (sonst würde auf gesehenen Daten gesucht).

**Folge (vorab festgelegt, §6):** W-VIII ist **im Kern beantwortet** — weder die zwölf Zahlen (A2 Teil 2) noch die Liquidität ordnen
die REGEL0-Einstiege eines Tages; im Rückspiel liegt sonst nur Kursinformation vor. Der Engpass „Information über das Asset“ geht zu **W-II**.

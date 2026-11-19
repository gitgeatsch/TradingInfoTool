# Vorabfestlegung Trendfilter je Gruppe — BTC, große Altcoins, übrige Altcoins (19.11.2026)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Stand: ENTWURF 1 — gegengeprüft, in dieser Form NICHT MESSBAR (§10). Abgelöst durch [Fassung 2 je Asset](Vorabfestlegung_Trendfilter_je_Asset_19_11.md). Nichts gemessen, kein Ertrag angesehen.** Nutzer 19.11.: *„deine Aufgabe wäre zu Unterscheiden wo
die Anwendung sinn macht - btc mit Sonderstellung danach ALTcoins eth sol usw.“* · *„a) Messplan je Gruppe“* · *„prüfen und
gegenprüfen - bevor wir das Thema abschließen musst du auch prüfen ob wir in unsem Ansatz etwas vergessen haben oder nicht korrekt
gemessen wurde, falls erforderlich gehe als Experte vorher in recherche“*.

## 0. Worum es geht, in fünf Sätzen

1. Die Frage ist **absolut, je Asset**: Senkt eine feste Trendregel („drin oder draußen“) den **Absturz** eines Bestands — und in
   welcher **Gruppe** (BTC · große Altcoins · übrige Altcoins)?
2. Bisher gemessen ist das nur für BTC und ETH mit der 10-Monats-Linie (E-126). Die Methodenprüfung vom 19.11. hat das Urteil
   berichtigt (Spot §60.7): **Teil B nicht trennbar, Teil A nicht entscheidbar**; zwei Kriterien waren ungültig gestellt.
3. Die Recherche (Charttechnik-Voranalyse §9.9) sagt: Bei Krypto liegt die Evidenz auf **Tagen bis Wochen**, nicht bei 10 Monaten;
   bei kleinen Coins eher Umkehr; Volatilitätsskalierung und Überlebensverzerrung verfälschen viele Studien.
4. Deshalb: **drei Formen** vorab aus der Literatur (10 Monate, 50 Tage, 4 Wochen), **Absturz als Hauptgröße**, Ertrag nur als
   **Nicht-Unterlegenheit**, eine **Positivkontrolle vor dem ersten Blick**, Gruppen **je Monat** neu, Delistings eingeschlossen.
5. Ergebnis ist eine Aussage für die **Spot-Führung** (Strang 2) — kein Hebel-Signal, keine Betriebsänderung (E-169, E-140).

## 1. Was vorher geprüft wurde

### 1.1 Expertenrecherche (19.11., unabhängig, Quellen in Charttechnik-Voranalyse §9.9)

| Gruppe | belegt | umstritten / unbelegt |
|---|---|---|
| BTC | SMA 5–100 T senken den Rückgang deutlich und heben die Sharpe-Ratio, **ohne** Mehrrendite (Detzel u. a. 2021 [A], bis 2017, brutto); TSMOM 1–3 Wochen (Liu/Tsyvinski 2021 [A], Bootstrap-t klein) | nach Kosten und nach 2021 unklar; **10-Monats-Filter gegen eine Nullwelt nirgends geprüft** außer E-126 |
| große Altcoins | nur ein Preprint ohne Überlebensverzerrung (Zarattini u. a. 2025 [S], Top-20, Donchian-Ensemble, **Zielvolatilität**); Momentum bei großen Coins stärker (Liu/Tsyvinski/Wu 2022 [A], Zaremba 2021 [A]) | ETH zeigt kaum TSMOM (Liu/Tsyvinski); Einzelregel je Asset über mehrere Zyklen unbelegt |
| übrige Altcoins | eher **Umkehr** (Zaremba 2021 [A], Dobrynskaya 2023 [A]); Überlebensverzerrung riesig (Ammann u. a. 2022 [S]) | absolute Trendregel **mit** Delistings: keine Studie |

### 1.2 Methodenprüfung unserer Messungen (19.11., unabhängig, Kernpunkte selbst nachgerechnet)

| bisher | Fehler | Folge für diesen Plan |
|---|---|---|
| E-126 ohne Positivkontrolle | Teil A nicht entscheidbar (Orakel 3 M verzögert: Rang 0,78) | **Positivkontrolle Pflicht** (§6) |
| S4 auf Zickzack-Phasen | 7-Tage-Einbruch 2013 unfangbar, auch fürs Orakel | **Phasen mit Mindestdauer**, Erfüllbarkeit am Orakel belegt (§5) |
| S1 arithmetisch | kumuliert draußen war −29 % | **S1 kumuliert** (§5) |
| Ertrag als Überlegenheit | eine Bremse muss nicht mehr bringen | Ertrag als **Nicht-Unterlegenheit** gegen gleiche Exposition (§5) |
| V-2b „unter gegen jeden Tag“ | Bezug zu 79–88 % die Unter-Tage selbst; Delistings binnen 90 T fehlen | Vergleich **drin gegen draußen** und gegen **gleiche Exposition**; Delistings bis zum letzten Kurs (§3) |
| gemeinsames k mit „k mod Länge“ (Entwurf) | zerstört bei ungleich langen Reihen den Gleichlauf | **Kalenderverschiebung** + zweiter Weg Block-Bootstrap mit **gleichen Blöcken für alle** (§4) |

## 2. Gruppen und Grundgesamtheit

- **Messbasis:** `data/messdaten.db` (Desktop), Binance Spot USD, TRADING **und** BREAK (eingestellte Werte), 2017-08-17 bis
  2026-09-20. Nur lesend (`mode=ro`). Ausgeschlossen: 19 Sonder-Tokens (Fiat, Gold, Wrapped, Stablecoins; Liste aus
  `s3_stufe1.py` plus BFUSD) und 11 „stabile“ Reihen (Median |Tagesertrag| < 0,2 %). Universum **519**, davon **183 eingestellt**.
- **Gruppen, zeitpunktgenau am Monatsersten** (nur Daten bis zum Vortag, Klassen wie Spot §14.2 / `s3_stufe1.klassen`):

| Gruppe | Regel | Assets je Monat 2021–26 (Machbarkeit) |
|---|---|---|
| **BTC** | BTC | 1 |
| **G1 große Altcoins** | ETH und SOL immer, dazu Klasse **H** (90-T-Umsatzrang ≤ 30 an drei Monatsersten in Folge und ≥ 2 Jahre Kurs) | Median 16 [10 … 24] mit Zustand |
| **G2 übrige Altcoins** | Klassen **M** (Rang 31–100 oder ≤ 30 ohne H) und **S** (≥ 101); M und S getrennt als Auskunft | Median 294 [79 … 356] mit Zustand |

- Ein Asset kann die Gruppe wechseln (65 waren in G1 und G2); es zählt in dem Monat für die Gruppe, in der es am Monatsersten steht.
- **Eingestellte:** bis zum letzten Kurs. Ist die Regel dann **drin**, zählt der Verlust; ist sie **draußen**, ist er vermieden.
  Ausgewiesen: wie oft die Regel bei der Einstellung draußen war.
- **Vorlauf:** ein Asset zählt erst, wenn die Form einen Zustand hat (10 Monatsschlüsse bzw. 50 / 28 Tage). Das Halten wird auf
  **denselben** Asset-Monaten verglichen; der Anteil ausgeschlossener Asset-Monate je Gruppe wird ausgewiesen.

## 3. Die Formen (vorab aus der Literatur, keine Parametersuche) und die Vergleichsarme

| Form | Zustand „drin“ | Takt | Quelle |
|---|---|---|---|
| **F1 10-Monats-Linie** | Monatsschluss über dem Mittel der letzten 10 Monatsschlüsse (inkl. laufendem Monat) | Monatsende | Faber 2007; E-126 R2 (identisch) |
| **F2 50-Tage-Linie** | Tagesschluss über dem Mittel der letzten 50 Tagesschlüsse | täglich | Detzel u. a. 2021 (SMA 5–100 T; 50 T = Mitte, vorab gewählt, nicht gesucht) |
| **F3 Zeitreihen-Momentum 4 Wochen** | 28-T-Ertrag > 0 | wöchentlich (Sonntagsschluss) | Liu/Tsyvinski 2021 (1–4 W) |

- **Ausführung** zum Schluss des Folgetags (t+1), wie E-126. Draußen = Bargeld mit 0 % (EURCV-gleich).
- **Korb je Gruppe:** gleich gewichtet, am Monatsersten neu gewichtet über die Mitglieder mit Zustand; jeder Platz ist entweder im
  Asset oder in Bargeld, nach **seinem eigenen** Zustand. Innerhalb des Monats laufen die Plätze frei (Kauf und Halten).
- **Vergleichsarme** auf denselben Asset-Monaten:
  - **Halten** (der Korb ohne Regel).
  - **Fester Mix gleicher Exposition:** derselbe Korb, aber dauerhaft zum mittleren Anteil „drin“ der Form investiert (Rest Bargeld).
    Er beantwortet, ob der Vorteil vom **Zeitpunkt** kommt oder nur von **weniger Exposition**.
  - Auskunft: **Volatilitätsskalierung ohne Trend** (Gewicht je Platz = mittlere 90-T-Schwankung der Gruppe ÷ eigene, gedeckelt bei 1)
    und **X2** (Nachlauf −35 % / Notbremse −50 %, Spot §21.3) im selben Rahmen — der Einwand Kim/Tse/Wald 2016.

## 4. Nullwelt — zwei Wege

- **Haupt: Kalenderverschiebung.** Die Zustandsmatrix (Asset × Monat bzw. Woche/Tag) wird um **k** zirkulär **auf dem gemeinsamen
  Kalender** verschoben, k = 12 … n−12 Monate (für F2/F3 in Tagen bzw. Wochen gleicher Spanne). Kommt der verschobene Zustand
  aus einer Zeit, in der das Asset noch nicht oder nicht mehr existierte, übernimmt es den **Mehrheitszustand seiner Gruppe** in
  jenem Monat (der Gleichlauf bleibt erhalten); der Anteil so gefüllter Asset-Monate wird ausgewiesen.
- **Zweiter Weg: Block-Bootstrap** der Zustandsmatrix mit **6-Monats-Blöcken**, **dieselben Blöcke für alle Assets**, 1.000
  Ziehungen. Weichen die Ränge der beiden Wege um mehr als 0,10 ab, gilt das schlechtere.
- **Ausgewiesen:** Zahl der Verschiebungen (Hauptzeitraum 69 Monate → 46) **und** die effektive Zahl unabhängiger Lagen
  (≈ n ÷ mittlere Phasenlänge, ≈ 5–10). Der Rang ist bei so wenigen unabhängigen Lagen grob — das gehört neben jede Zahl.

## 5. Größen und Kriterien je Gruppe und Form (vorab, Urteil brutto)

**Phasen** (für K4 und die Positivkontrolle): Bärenphasen des **Halten-Korbs** der Gruppe, Zickzack −50 % / +100 % auf
Tagesschlüssen, **nur Phasen mit mindestens 6 Monaten** von Hoch bis Tief; laufende zählen nicht. Aus dem Kurs, nicht aus der Regel.

| # | Kriterium | Größe |
|---|---|---|
| **K1 Absturz** | größter Rückgang des Korbs mit Regel kleiner als beim Halten **und** Nullwelt-Rang ≥ Schwelle (Holm, §7) | Hauptgröße |
| **K2 Ertrag nicht unterlegen** | Endvermögen der Regel ≥ Endvermögen des **festen Mixes gleicher Exposition** | Nicht-Unterlegenheit, nicht Überlegenheit |
| **K3 Umkehr** | **kumulierter** Ertrag des Halten-Korbs in den Plätzen „draußen“ < 0 | ersetzt das arithmetische S1 |
| **K4 jede lange Phase** | in jeder abgeschlossenen langen Phase wird ein Teil des Rückgangs vermieden (> 0) | nur gültig, wenn das Orakel L = 0 sie erfüllt |
| umgekehrt | Nullwelt-Rang ≤ 0,10 bei K1 oder Endvermögen | – |

**Auskunft (kein Kriterium):** je Asset der Median des größten Rückgangs während der Zugehörigkeit · Anteil der Asset-Spannen mit
≤ −70 % und ≤ −90 % · Zeit unter Wasser (Anteil Tage > 20 % unter dem Hoch) · Zahl der Wechsel und Fehlausstiege · Ausstiegs- und
Wiedereinstiegsverspätung je langer Phase · Epochen **E2** (2021-01 bis 2024-01) und **E3** (ab 2024-02) getrennt · Klassen M und S
getrennt · Kern ETH/SOL einzeln · **Anwendungszeile netto** (BTC 0,56 / 0,81 % je Runde; Altcoins 1,25 % je Seite) und Breakeven
je Wechsel.

## 6. Vor dem ersten Blick — Positivkontrolle und Selbsttest (Pflicht, je Gruppe)

1. **R-R11 zuerst:** E-126 Teil B (BTC in EUR, F1) mit dem neuen Werkzeug **reproduzieren** — Endvermögen 1,401, Rückgang −73,0 %,
   Ränge 0,80 / 0,86 auf 3 Stellen. Weicht es ab, wird nicht weiter gerechnet.
2. **Positivkontrolle:** Orakel „draußen vom Hoch- bis zum Tiefmonat jeder langen Phase des Halten-Korbs“, für alle Plätze der
   Gruppe, verzögert um **L = 0 … 4 Monate** an beiden Enden, auf derselben Nullwelt und denselben Kriterien. **Erreicht das Orakel
   mit L = 2 die K1-Schwelle nicht, ist diese Gruppe im Zeitraum NICHT ENTSCHEIDBAR** — ihr echtes Ergebnis wird nicht angesehen
   (wie E-151). Ausgewiesen wird die ganze Kurve L = 0 … 4.
3. **Fehlalarm:** 200 synthetische Welten — die Monatserträge **aller** Assets werden **gemeinsam** in zufälliger Monatsfolge neu
   gezogen (Querschnitt bleibt, Zeitordnung und Trend verschwinden), Formen und Nullwelt wie echt. Die Quote „K1 bestanden“ muss
   ≤ 10 % je Form liegen (Sollwert wie die Schwelle). Liegt sie darüber, wird die Schwelle **vor dem ersten Blick** so angehoben,
   dass 10 % gelten, und das wird ausgewiesen. Dasselbe für den zweiten Weg (Block-Bootstrap).
4. **Vorgriffsprobe:** 20 zufällige Zustände je Form aus Kursen nur bis zum Entscheidungstag nachgerechnet; Gruppen eines
   Monatsersten aus Umsätzen nur bis zum Vortag (wie Spot §14.5).

## 7. Zeiträume, Mehrfachtest, Lesart

- **BTC:** langer Zeitraum wie E-126 Teil B (2017-01 bis 2026-09), F1 in EUR (Reproduktion) und alle drei Formen in USD auf der
  Messbasis; das Fenster 2021–26 nur als Auskunft (eine lange Phase — voraussichtlich nicht entscheidbar).
- **G1 und G2:** Hauptzeitraum **2021-01 bis 2026-09** (Klassen erst ab 2021 sinnvoll, Spot §14.1). E2/E3 nur Auskunft; kein
  gleiches Ergebnis erwartet (Epochenregel).
- **Mehrfachtest:** Holm über die **drei Formen** je Gruppe, einseitig, α = 0,10 wie E-126 (wenige unabhängige Lagen), p = 1 − Rang.
  Die Gruppen sind **getrennte Fragen** (Nutzerfrage „wo ergibt es Sinn“) und werden einzeln ausgewiesen, nicht gemeinsam korrigiert.

| Befund je Gruppe und Form | Bedingung | Folge |
|---|---|---|
| **TRÄGT ALS BREMSE** | K1 (Holm) · K2 · K3 · K4 | Kandidat für die **Spot-Führung**: Zustandswechsel als Handlung in der Spot-Mail — Bau erst nach eigener Abstimmung (E-169) |
| **SENKT RISIKO, KOSTET ERTRAG** | K1 · K3 · K4, aber K2 nicht | Fakt-Zeile mit beiden Zahlen; ob du das willst, entscheidest du |
| **NICHT TRENNBAR** | Positivkontrolle bestanden, K1 verfehlt | festgehalten mit der Auflösung (bis zu welcher Orakel-Verspätung trennbar) |
| **NICHT ENTSCHEIDBAR** | Positivkontrolle verfehlt | Gruppe/Zeitraum nicht angesehen |
| **UMGEKEHRT** | Rang ≤ 0,10 | wie nicht trennbar, mit WORAN |

- Die Messung läuft **genau einmal** (Marke im Ablageordner). Keine Form, kein Horizont, keine Gruppengrenze wird nach dem ersten
  Blick geändert. Betrieb unverändert.

## 8. Werkzeug, Ablage, Aufwand

- Werkzeug `Basisinfos/Spot_Voranalyse_04_10/tg_trendfilter_gruppen.py` (Teile `--reproduktion`, `--selbsttest`, `--messung`),
  Gegenprobe `tg_gegenprobe.py` mit eigener Monatsschleife (Endvermögen, Rückgang je Gruppe und Form) und SQL-Gegenprobe der
  Gruppen an drei Monatsersten. Ablage `data/_trendfilter/`. Machbarkeit: `tg_machbarkeit.py` → `.txt` (nur Zählungen).
- Aufwand: Bau und Reproduktion ≈ 1 Tag, Selbsttest ≈ 2–3 h Rechenzeit, Messung ≈ 1 h, Gegenprobe und Doku ≈ ½ Tag.

## 9. Was diese Messung NICHT beantwortet

- Ob ein Trendfilter das **Potential** eines Assets anzeigt (Ziel des Systems) — er ist eine **Bremse** für einen Bestand.
- Hebel/REGEL0 (24 h) — andere Frage (E-133, L2-a).
- Multiasset (Strang 3, vorgemerkt in Charttechnik §9.6).
- Kombination Filter + X2 und asymmetrischer Wiedereinstieg — nur, wenn eine Form trägt, und dann mit eigener Vorabfestlegung.

## 10. Gegenprüfung Entwurf 1 (19.11.2026, unabhängig, nur lesend) — IN DIESER FORM NICHT MESSBAR

Kernpunkte selbst nachgeprüft (eigene, anders gebaute Rechnung, nur lesend): LUNA 2022-05-13 bei 0,00005 → 2022-05-31 bei 8,87
(alte und neue LUNA in einer Reihe) · 11 Reihen mit Status `uebernommen` (nicht Binance) · ein Top-30-Altcoin-Korb 2021–26 hat
**eine** abgeschlossene lange Bärenphase (2021-12 → 2023-09, −88 %) und eine laufende (2024-12 →, −82 %).

| # | MUSS | Folge |
|---|---|---|
| 1 | **Datenbrüche:** neun Reihen springen über Lücken um mehr als ×5 (LUNA ×177.400, COCOS, DREP, SUN, QUICK, BNX, BTCST, STRAX, VIDT); G2-Halten-Korb roh 15,44 statt bereinigt 1,19. Umbenennungen erscheinen als eingestellt (MATIC→POL, FTM→S, EOS→A, RNDR→RENDER, AGIX/OCEAN→FET) | Bereinigung vorab festlegen (Sprung > ×5 über Lücke: Reihe dort beenden; Umbenennungen verketten), Liste ausweisen |
| 2 | **G1 und G2 haben im Hauptzeitraum je nur EINE abgeschlossene lange Phase**, zeitgleich mit BTC; „5–10 effektive Lagen“ falsch, es ist ≈ 1 | Auf **Korb-Ebene ist die Gruppenfrage 2021–26 nicht entscheidbar** — unabhängig vom Rang. Regel vorab: unter 3 abgeschlossenen unabhängigen langen Phasen NICHT ENTSCHEIDBAR |
| 3 | Frage „je Asset“, Hauptgröße aber der Korb — in G2 dominiert der Marktfaktor | Hauptgröße **je Asset** (eigene Abstürze, Einstellungen), Korb nur zweiter Weg |
| 4 | K3 ist ohne Kosten identisch mit „Regel schlägt Halten“; widerspricht „Nicht-Unterlegenheit“; Befundtabelle widersprüchlich | K3 → Auskunft; Befunde: K1 + K2 = Bremse mit Zeitpunkt-Information · K1 ohne K2 = Bremse nur über Exposition |
| 5 | Positivkontrolle L = 2 Monate milder als §60.7; für F2/F3 Monate zu grob; „K1-Schwelle“ unter Holm unbestimmt | L je Form in eigener Einheit an der typischen Verzögerung (≈ n/2: F1 3–5 M, F2 3–5 W, F3 2–3 W); Schwelle = strengste Holm-Stufe |
| 6 | Kalibrierung ohne Ausstieg: bei 1–6 effektiven Lagen evtl. keine Schwelle ≤ 1,00 erreichbar | „Fehlalarm auch bei Rang 1,00 > 10 % → NICHT ENTSCHEIDBAR“; p = (1 + #≥)/(N + 1) |
| 7 | messnorm fehlt: Block-Bootstrap 6 M über 69 M ≈ 11 Blöcke < 20 → KEIN BEFUND; Block kürzer als die Zustandsdauer von F1 | Abschnitt Messnorm; Bootstrap für F1 ≥ 12 M oder nur Auskunft |
| 8 | BTC-Daten falsch angegeben: Messbasis erst ab 2017-08; Reproduktion braucht `coinmetrics.db` + `ma_eurusd_ezb.csv`; Ränge nur mit 2 Stellen veröffentlicht | BTC alle Formen auf CoinMetrics in EUR, USD Auskunft; Ränge als Anzahl von 94 |
| 9 | 11 Nicht-Binance-Reihen (Bybit u. a.) im Universum, 10 davon als „eingestellt“ gezählt (Datenzufuhr endet) | ausschließen; „eingestellt“ aus `messreihen_status` |

**SOLLTE (11):** Auffüllen der Nullwelt mit Mehrheitszustand verzerrt (gefüllt G1 12 %, G2 39 %) → fester Spender aus derselben
Gruppe · Abwanderung von Abstürzern aus G1 nach G2 → Kohorten-Auswertung (Gruppe am Einstieg festhalten) · gleiche Asset-Monate
für alle Formen · Fehlalarm-Welt zusätzlich mit zufälligem Tagesvorzeichen gemeinsam für alle (erhält Volatilitätsballung) ·
Volatilitätsarm als Abgrenzung, nicht nur Auskunft · K2 mit Unsicherheit (Rang ≥ 0,5) · Delisting-Schranke (Endwert 0 / −50 %) ·
SOL nur nach H-Regel (sonst Rückschau) · eine Währung je Familie · Betriebs-Grundgesamtheit vorab (NB 398 statt 517) · X2 braucht
Einstieg und Wiedereinstieg. **KANN:** BFUSD steht schon in `s3_stufe1.py`; die 11 stabilen sind Teilmenge der 19 (ausgeschlossen
19, nicht 30); familienweiter Fehler über drei Gruppen nennen; F2 nach Kenntnis von R1 gewählt (offenlegen); E2/E3 ohne lange Phase.

**Bestätigt:** Machbarkeitszahlen, E-126-Zahlen, Positivkontrolle, Klassenregeln, F1 = `zustand_r2`, X2-Parameter, Epochengrenzen,
Kosten der Anwendungszeile, Recherche-Zeilen; keine Verstöße gegen Regel 1 und 2.

**Stand:** Entwurf 1 wird **nicht** gemessen. Die Gruppenfrage ist auf Korb-Ebene mit 2021–26 nicht entscheidbar (eine Marktphase);
beantwortbar ist sie höchstens **je Asset** über die eigenen Abstürze — das braucht eine neue Fassung (zur Entscheidung beim Nutzer).

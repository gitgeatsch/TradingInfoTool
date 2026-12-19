# Vorabfestlegung Großatlas — alle Reihen, alle Klassen, ab Datenbeginn (19.12.2026, vor dem ersten Blick)

> Laufender Plan: [`Gesamtplan.md`](Gesamtplan.md)

**Anlass (Nutzer 19.12.):** *„hast du alle u.U. tausende von Indikatoren und Marktlagen gemessen und alle Ursachen von Schwäche oder Stärke geprüft? … Krypto von Anfang an, Aktien von Anfang an, Finanzmärkte, Geldpolitik in relevanter Zeiteinheit und alles was sich bisher geändert hat“*

**Eingang:** alle vorhandenen Reihen am Desktop, nichts ausgewählt nach Wirkung. Daten bis 30.11.2026 (E-200: ab 01.12. versiegelt). Jeder Wert gilt erst ab Veröffentlichung.

| # | Frage | Größe | Maßstab |
|---|---|---|---|
| **A** | Hängt Indikator i (Formen: Niveau, Änderung 1/3/12 Monate, je als Rang der letzten 5 Jahre) mit dem **Ertrag** danach zusammen? | Korrelation je Zielmarkt × Horizont 1, 5, 21, 63, 126 Handelstage | Nullwelt: Zielreihe kreisförmig verschoben (≥ 1 Jahr, 200 Welten); Zahl der Zellen mit abs(z) > 3 und Maximum je Welt gegen echt; nur Zellen mit ≥ 20 Blöcken max(15, 3×H) |
| **B** | dasselbe für das **Risiko** danach (Schwankung und tiefster Stand) | wie A | wie A |
| **C** | **Paare** von Zuständen (oberes/unteres Drittel × oberes/unteres Drittel) → Ertrag in 21 Tagen | mittlerer Mehrertrag gegen Durchschnitt, n ≥ 8 getrennte Phasen | Maximum und Zahl gegen dieselben Nullwelten |
| **D** | **Was hat sich geändert?** Wirkungen je Epoche | Gleichlauf der Wirkungslisten zwischen benachbarten Epochen; Vorzeichenwechsel | gegen Nullwelten |
| **E** | **Dynamisch statt starr:** ein Verfahren, das monatlich nur aus der Vergangenheit lernt und den Einsatz je Markt und Lage ändert | Ertrag je Risiko, größter Rückgang gegen „immer halten“ (gleiche Schwankung) | jeder Markt einzeln, je Epoche, Nullwelten wie A |
| **F** | **Vergleich über alle Klassen:** steht Geld dort besser, wo Lage und Stärke es sagen, als gleichverteilt? | monatliche Umschichtung über alle Märkte | gegen zufällige Zuteilung |

**Urteil:** „trägt“ nur, wenn die Zahl der Treffer **und** das Maximum über dem 95. Perzentil der Nullwelten liegen; für E und F zusätzlich gleiches Vorzeichen in allen Epochen mit Daten. Sonst Hinweis oder nichts. Vor Kosten.

**Feste Wahl für E (kein Nachstellen):** Vier Bausteine: Schwankung (Einsatz = Zielschwankung / gemessene 60-Tage-Schwankung, höchstens 1,5), Trend (Anteil der Fenster 1, 3, 6, 12 Monate mit Plus), Umfeld (gleitend gelernte Summe aller Makro-/Stress-/Liquiditätsreihen, Mittel aus Lernfenstern 3, 8 und alle Jahre, schwach gewichtet), Bewertung/Krypto-intern nur für Krypto im Umfeld. Kombination = gleicher Anteil, Einsatz 0 bis 1,5.

**Bekannte Grenzen:** Makroreihen sind teils nachträglich revidiert (CLI, NFCI, M2); CLI und NFCI gehen darum nicht in E und F ein. Politik liegt nur ab 2020 als Nachrichtenton vor. Einzelwerte von Aktien sind überlebensverzerrt, darum nur Indizes und ETFs. Widerruft kein früheres Urteil (R-R11).

## Nachtrag 1 (19.12., vor dem Blick): G — „Regel 0 bis Regel 1000“

**Nutzerfrage:** *„Regel0 bis Regel 100 oder 1000 - du hast mir noch immer kein Grundkonzept für den Ersatz der statischen Regel für eine dynamische und marktflexible je Assetklasse erstellt.“*

**Vorrat:** je Markt 29 Einstiegsregeln (Trend 8 Fenster, Ausbruch 6, Rücksetzer im Aufwärtstrend 6, Erholung nach Übertreibung nach unten 5, Ausbruch nach ruhiger Phase 4) × 36 Lagefilter (ohne Filter; eigene Schwankung, VIX, Zinsen, Realzins, Kreditaufschlag, Dollar, Öl, Aktien, Bitcoin, Netto-Liquidität, Kupfer/Gold und weitere, je hoch/niedrig) = 1.044 Regeln. Einsatz 0 oder 1 je Tag, Ertrag ab dem Folgetag.
**Auswahl (fest):** monatlich, nur Vergangenheit; Note je Regel = t-Wert des Mehrertrags gegen „halten mit gleichem mittlerem Einsatz“, gemittelt über Fenster 3 und 8 Jahre und alle Märkte der Klasse; die besten 5 % bilden gleichgewichtet den Einsatz.
**Vergleich:** immer halten · starrer Trend (aus E) · Schnitt aller 1.044 Regeln · beste Regel der Vergangenheit allein.
**Maßstab:** Ertrag je Risiko und größter Rückgang je Klasse und Epoche; „dynamisch trägt“, wenn die Auswahl in der Mehrheit der Märkte besser ist als der Schnitt aller Regeln **und** als der starre Trend, Band der Differenz ohne null.

## Nachtrag 2 (19.12., NACH dem Blick auf G, vor dem Blick auf H): hält der Krypto-Befund?

**Ergebnis G nach dem festgelegten Maßstab: trägt nicht** — die Auswahl ist nur in 7 von 17 Märkten besser als der starre Trend. Auffällig nachträglich: in Krypto 3 von 3 (stark gleichlaufend, also kein dreifacher Beleg). Darum H, ohne etwas nachzustellen (gleicher Vorrat, gleiche Auswahl):

| # | Prüfung | bestanden, wenn |
|---|---|---|
| H1 | je Klasse gegen 500 **Zufallsauswahlen** gleicher Größe (jeden Monat 52 Regeln aus denselben 1.044, eine Auswahl bleibt 12 Monate) | mittlere Güte der Klasse über dem 98,75. Perzentil (vier Klassen) |
| H2 | **Einzelcoins**, die nicht zum Lernen dienten (Binance, auch eingestellte, ab 2019, mind. 500 Tage): Auswahl aus BTC/ETH/Schnitt übertragen | Median der Güte besser als Trend, als halten und als der Schnitt aller Regeln |
| H3 | **Stimmen** = Anteil der 52 gewählten Regeln, die „ja“ sagen. Ertrag der nächsten 1, 5, 10, 21 Tage bei vielen Stimmen (≥ 50 %) gegen alle Tage, je Jahr, BTC, ETH, SOL und alle Coins | in jedem Jahr ab 2019 mehr als an gewöhnlichen Tagen; Band der Differenz (Block 63 Tage) ohne null |
| H4 | Tiefster Stand nach dem Signal | nur Auskunft (Hebeltauglichkeit) |

## Nachtrag 3 (19.12., vor dem Blick): I — trennt das Lagebild die REGEL0-Einstiege?

9.949 REGEL0-Einstiege 2024 bis 08/2026, 24 h, vor Kosten, geteilt nach den **Stimmen vom Vortag**: für Bitcoin (Marktlage) und für den Coin selbst; Stufen 0–10 %, 10–25 %, 25–50 %, ≥ 50 %. Maßstab: höchste gegen niedrigste Stufe, Band aus 15-Tage-Blöcken ohne null, gleiches Vorzeichen in 2024, 2025, 2026. Eine Teilung, kein Nachstellen.

**Ergebnis I: trennt nicht** (50 %+ gegen 0–10 % Bitcoin-Stimmen +0,05 %, Band −1,29 bis +1,24). Die langsame Lage sagt nichts über die nächsten 24 Stunden eines REGEL0-Signals.

## Nachtrag 4 (19.12., vor dem Blick): J — Regelvorrat im Stundenbereich für den Hebel

**Warum:** Die Frage „Regel 0 bis Regel 1000“ betrifft zuerst den Hebel. Daten: 253 Coins (auch eingestellte), stündlich 12/2021 bis 08/2026, dazu Funding, offene Kontrakte, Käuferanteil, Aufschlag, Top-Trader.
**Vorrat:** 30 Zustände je Coin (Schwung 6 h bis 7 T, Ausbruch, Rücksetzer, Übertreibung, Erholung, Stärke gegen den Markt, Ruhe, Funding, Kontrakte, Käuferanteil, Aufschlag, Umsatz) × 2 Richtungen (Long, Short) × 45 Lagefilter (Bitcoin, Marktbreite, VIX, Nasdaq, Dollar, Zinsen, Kredit, Liquidität, Öl, Gold, Funding, DVOL, Stablecoins, Nachrichtenton zu Fed, Konflikten, Krypto) = 2.700 Regeln.
**Auswahl (fest):** monatlich ab 06/2023, nur Vergangenheit bis zwei Tage vor Monatsbeginn; Note = t-Wert des Tagesmittels in Positionsrichtung, Mittel aus 12 und 24 Monaten, mindestens 40 Tage aktiv; beste 5 % (135 Regeln).
**Signal:** Anteil der 135 Regeln, die für Coin und Richtung „ja“ sagen, erreicht erstmals 25 % (danach 24 Stunden Ruhe je Coin und Richtung); Einstieg Schluss der Folgestunde, 24 Stunden; 72 Stunden nur Auskunft.
**Trägt, wenn:** mittlerer Ertrag vor Kosten, Tagesklammer, Band (15-Tage-Blöcke) über null · über dem 97,5. Perzentil von 300 Zufallsauswahlen · positiv in jedem Jahr · für eine Anwendung zusätzlich über 0,48 % (Kosten, nachgelagert). **Vorsicht:** Diese Stundendaten sind durch frühere Versuche (R §7) gesehen.

## Nachtrag 5 (19.12., NACH dem Blick auf J, vor dem Blick auf J2)

**Ergebnis J:** Die Auswahl nimmt **nur Short-Regeln** gegen frisch gestiegene Coins. Je Tag +1,49 % [+1,09; +1,93], jedes Jahr im Plus, weit über jeder Zufallsauswahl — aber **je Signal nur +0,06 %**: Der Vorteil sitzt an Tagen mit wenigen Signalen. Die Zahl der Signale am ganzen Tag ist Rückschau (Lehre R §9). BTC/ETH/SOL: nichts.
**J2 prüft (fest):** (a) Echtzeit: Ertrag je Signal nach Zahl der Signale in den **letzten 24 Stunden davor** (0–2, 3–10, 11–30, über 30); tragfähig, wenn die Stufe 0–2 je Signal ein Band über null hat und in jedem Jahr positiv ist. (b) **Nur Long** (heute allein ausführbar, E-250): eigene Auswahl, beste 5 % der 1.350 Long-Regeln, sonst alles gleich, gleiche Maßstäbe wie J, gleiche Stufen. (c) Wo: getrennt nach Umsatz des Coins (Drittel) und laufend/eingestellt, weil dünne Coins am wenigsten handelbar sind.

## Nachtrag 6 (19.12., NACH dem Blick auf J2, vor dem Blick auf J3)

**Ergebnis J2:** Short in Echtzeit nicht belegt (Stufe 0–2: +0,82 %, Band −0,17 bis +1,76). **Long allein: +0,70 % je Signal [+0,24; +1,16]**, gelernt werden vor allem Einstiege in breiten Abverkäufen; bei mehr als 30 Long-Signalen in den 24 Stunden davor +1,98 % [+0,94; +3,08]. Der Vorteil liegt im Markt, nicht im Coin. 2026 negativ (−0,64 %) → Maßstab „jedes Jahr positiv“ **verfehlt**.
**J3 prüft:** (a) **Episoden:** Ereignis = mehr als 30 Long-Signale in den letzten 24 Stunden, erste Stunde nach mindestens 72 Stunden Pause; Einstieg Folgestunde in BTC, ETH, SOL; 24 und 72 Stunden; je Jahr, Zufallsstunden desselben Monats, tiefster Stand. (b) **Ältere, beim Lernen nicht benutzte Daten:** die am häufigsten gewählten Long-Regeln aus Kurs, Umsatz, Bitcoin und Marktbreite (ohne Reihen, die damals fehlen), unverändert auf die Stundenkurse vor 12/2021. Bestanden, wenn der Ertrag je Signal und je Episode dort positiv ist und über Zufallsstunden liegt.

**Ergebnis J3:** Episoden in BTC/ETH/SOL (44 Fälle 2023–26, 30 Fälle 2019–21): **kein Vorteil** gegen Zufallsstunden desselben Monats. Die 30 häufigsten gelernten Long-Regeln (Rücksetzer im Aufwärtstrend) auf den ungesehenen Stunden 06/2019–11/2021, Altcoins: +3,16 % je Signal [+1,64; +4,87] gegen +1,09 % Zufallsstunde. 2023–26: +0,70 % gegen +0,21 % Zufallstage, 2026 aber −0,64 %; die zehn besten Tage tragen 69 % der Summe. → **Hinweis mit Bruch 2026**, kein Beleg.

## Nachtrag 7 (19.12.): K — Nachzeichnung „was hättest du gesehen?“ (Beschreibung, kein Nachweis)

Je Markt und Einzelcoin (BTC, ETH, SOL): **ein**, wenn die Stimmen am Tagesschluss 50 % erreichen, Einstieg Folgetag; **aus**, wenn sie unter 25 % fallen. Gezählt: Fälle je Jahr, Dauer, Ergebnis je Fall, tiefster Stand im Fall, Anteil im Plus, Zeit im Markt. Für Märkte ohne Nutzen des Regelvorrats (alles außer Krypto) dasselbe mit dem Trendanteil (ein ab 75 %, aus unter 50 %). Schwellen gesetzt, nicht gesucht.

**Ergebnis K:** Mitgehen begrenzt den Schaden (schlechtester Bitcoin-Fall −14 %), die meisten Fälle enden aber leicht im Minus, wenige große tragen alles. Gegen reines Halten seit 2019 bzw. 2023 **meist weniger Ertrag** (Bitcoin seit 2023 +77 % gegen +257 %, Ethereum +102 % gegen +38 %); 2025 nur 16 % der Coin-Fälle im Plus.

## Nachtrag 8 (19.12., NACH dem Blick auf J bis K, vor dem Blick auf L): L — langsame Lage × schneller Einstieg

**Frage (Kern des Grundkonzepts):** Werden die gelernten Long-Einstiege (Rücksetzer, J2) brauchbar, wenn die Tagesauswahl für Bitcoin (Stimmen Vortag, ein Tag Reserve) gleichzeitig **nicht gegen** den Markt steht? **Teilung (fest):** Stimmen Bitcoin < 10 %, 10–25 %, ≥ 25 %. Geprüft auf 2023–26 (J2-Signale) und auf 06/2019–11/2021 (J3b-Signale, beim Lernen ungesehen). **Trägt als Hinweis, wenn:** ≥ 25 % in beiden Zeiträumen Band über null **und** über dem 95. Perzentil von 200 Zufallstagen desselben Monats **und** besser als < 10 %. Auskunft: nur die Coins der Watchlist; nur Tage mit Markt im Minus davor.

**Ergebnis L: Maßstab verfehlt.** Bei Bitcoin-Stimmen ab 25 % +0,86 % [+0,25; +1,39] (2023–26) und +3,05 % [+1,24; +5,04] (2019–21), beide über dem 95. Perzentil der Zufallstage; aber 2019–21 **nicht** besser als bei unter 10 % (+3,20 %). Die langsame Lage als Filter ist nicht belegt.

## Nachtrag 9 (19.12., nach dem Prüfbericht, vor dem Blick): M — tiefster Stand im Tagesverlauf

Der Prüfer: „Tiefster Stand“ (Messung B) wurde nie gemessen, meine Zahlen galten nur für Schlusskurse an Tagen mit vielen Stimmen. **M:** jede sechste Stunde 12/2021 bis 08/2026, Einstieg zum Schluss der Stunde, tiefster **Stundentiefstkurs** in 24 Stunden und 5 Tagen; typisch, schlechteste 5 % und 1 %; geteilt nach der eigenen Schwankung der letzten 7 Tage (Rang im letzten Jahr, Drittel). Maßstab: Das unruhige Drittel ist in jedem Kalenderjahr gefährlicher (schlechteste 5 % tiefer) als das ruhige.

**Ergebnis M** (`data/_g1/gefahr.txt`): In 24 Stunden ist das unruhige Drittel in jedem Jahr gleich oder gefährlicher (schlechteste 5 %: Bitcoin −5 gegen −7 %, Ethereum −6/−10, SOL −8/−12, übrige Watchlist −9/−13; Ethereum 2023 gleich auf) → **trägt bis auf ein Jahr**. Über 5 Tage nicht in jedem Jahr → nur als Durchschnitt verwenden.

## Ergebnis nach unabhängiger Prüfung (19.12., eigener Code des Prüfers, Bericht `data/_g1/pruefer/bericht.md`)

| Messung | Urteil |
|---|---|
| A Ertrag | Meine Nullwelt war zu nachsichtig (rund 30 % Fehlalarm statt 5 %). Streng gerechnet bleiben ohne revidierte Reihen 12 von 67 Zellen, unter beiden Nullwelten 8; sehr klein und in der zweiten Datenhälfte fast weg |
| B Gefahr | Schwankung hält in fast allen Märkten, bei Bitcoin nur aus der eigenen Schwankung |
| C Paare | nichts (0 von 17 Märkten) |
| D Epochen | gleiches Vorzeichen: Ertrag 54 %, Gefahr 58 %, Zufall 48 bis 52 %; beim stärksten Viertel 59 gegen 60 % |
| E Trend | Tendenz: besser in 14 von 17 Märkten, Band je Markt nur 4 von 17 über null, gemeinsam +0,14 [−0,01; +0,26]; seit 2023 nur 6 von 17 |
| F über Klassen | Tendenz; über Geldmarkt 0,64 gegen 0,45; ohne Krypto und Halbleiter kein Band über null; seit 2023 kein Vorteil |
| G Regelvorrat täglich | trägt nicht; „selbst lernend besser als starr“ ist nicht gezeigt |
| H Krypto | H1 bestanden, H2 formal bestanden (aber Ertrag im Median −6,9 % je Jahr), H3 nicht bestanden. Bei gleicher Schwankung lautet der Rückgang −28/−33/−41 % gegen −42/−59/−58 % beim Halten |
| I REGEL0 nach Lage | trennt nicht |
| J, L Stundenregeln | Short nicht belegt; Long ein Hinweis auf einen Marktrückprall, keine Coin-Auswahl, seit 2025 verblasst; Lagefilter nicht belegt |

Kein Vorgriff gefunden. Datenmängel: ETF-, Nikkei- und Nasdaq-Kurse ohne Ausschüttung, Öl als Kassapreis, Reihen enden zwischen 31.08. und 30.11.2026.

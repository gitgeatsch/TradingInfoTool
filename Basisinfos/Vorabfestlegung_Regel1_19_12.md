# Vorabfestlegung Regel1 — Schwachpunkte von REGEL0 und selektiver Ersatz (19.12.2026)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md)

**Anlass, Nutzer 19.12.2026:** *„Wir benötigen eine saubere Aufarbeitung der Schwachpunkte von Regel0 und einen SOFORTIGEN und verbesserten Ersatz … 1. der gesamte Markt ist bereits gestiegen, das sehe ich selbst. 2. Die neuen Regeln sollen selektiv einen Hebel erzeugen wie vorgesehen aber je nach Lage, Markt, Politik und Finanzen, etc.“*
**Lesart:** Das öffnet für dieses Vorhaben E-216 (keine Messung in P2), E-156 (nur neue Information) und E-170 F-B (Lage nur als Information). Geschrieben **vor** dem ersten Ergebnis. Entwicklungsdaten: nur bis 31.08.2026, alle schon gesehen; nichts ab 01.12. (E-200).

## 1. Teil A — Schwachpunkte (Beschreibung)
REGEL0-Einstiege (Referenz 2024-01 bis 2026-08), Ertrag 24 h brutto ab der Einstiegsstunde, daneben der Markt (Mittel aller Coins derselben Stunde) und der Vorsprung dagegen. Zerlegt nach: Markt in den 12 h davor gestiegen/gefallen · Coin stärker/schwächer als der Markt · BTC über/unter 200-Tage-Linie · Nasdaq, Schwankung am Aktienmarkt (VIX), Funding · Jahr · Signale am Tag.

## 2. Teil B — Regel1, Aufbau
Zwei getrennte Urteile, beide jede 4. Stunde, beide müssen Ja sagen:
- **Lage-Urteil (Markt):** erwarteter 24-h-Ertrag des Gesamtmarkts aus Krypto-Markt, Terminmarkt, Aktien, Zinsen, Dollar, Liquidität, Öl, Gold und Nachrichtenton (Fed, Krypto, Aktien, Konflikt). Tageswerte nur vom **Vortag**.
- **Auswahl (Coin):** erwarteter Vorsprung gegen den Markt aus Kurs, Volumen, Käuferanteil, Funding, offenen Positionen, Premium, jeweils als Rang unter allen Coins derselben Stunde, **mit Wechselwirkung zur Lage** (dieselbe Größe darf je Lage anders wirken).
Lernen: gedämpfte lineare Modelle (Ridge), monatlich neu, nur Vergangenheit (Abstand 8 Tage). Dämpfung auf 2022–2023 gewählt. Schwelle: so, dass im Lernzeitraum 1 % der Stunden-Coin-Paare überschritten werden. Ruhe 48 h je Coin.

## 3. Prüfung
Fenster 2024-01 bis 2026-08, Menge: handelbare und **eingestellte** Coins, Umsatz mindestens 1 Mio. $ am Tag. Gleiche Haltedauer 24 h; zweite Haltedauer 72 h als Auskunft.
**Trägt**, wenn (a) Vorsprung gegen den Markt derselben Stunde über null mit 15-Tage-Block-Spanne (95 %), (b) je Tag gewichtet dasselbe Vorzeichen, (c) mindestens zwei von drei Jahren positiv, (d) Ertrag brutto über null. Sonst „trägt nicht“ oder „nicht entscheidbar“, mit Auflösung. Gegen REGEL0 wird auf gleiche Weise verglichen.
**Selbsttest:** dieselbe Anlage mit zufällig verschobenen Zielwerten (kein Zusammenhang) und mit eingepflanztem bekanntem Vorsprung.
**Grenze:** 2024–26 ist gesehen. Auch ein „trägt“ ist nur ein Kandidat; die Bestätigung liefert der stille Vorwärtslauf.

## 4. Nachtrag 1 (19.12., vor dem Ergebnis geschrieben) — „Der Markt dreht“
Anlass: Teil A zeigt, dass bei REGEL0 +0,57 von +0,66 % aus dem Gesamtmarkt kommen; Teil B (gelerntes Modell, 24 h) trägt nicht. Geprüft wird darum die Marktbewegung selbst, **ohne REGEL0 zu verwenden** (Auflage K-b):
- **Markt** = mittlerer Coin. **Schwache Tage:** Änderung von 72 bis 24 h davor unter −0,5 üblichen Schwankungen. **Dreht:** Änderung der letzten 12 h über +0,5 üblichen Schwankungen. Beides zugleich = Ereignis; danach 48 h Ruhe. Werte gesetzt, nicht gesucht.
- **Zielgröße:** Ertrag des Markts (Mittel aller Coins) und von BTC/ETH/SOL in den nächsten 24 und 72 h gegen den Durchschnitt aller Stunden desselben Jahres, brutto.
- **Ungesehen** für diese Frage: 2022 und 2023. Gesehen: 2024 bis 08/2026.
- **Trägt**, wenn auf 2022–2023 der Unterschied bei 24 h über null liegt (15-Tage-Blöcke, 95 %) und 2024–26 dasselbe Vorzeichen hat. Vergleichsarme: nur „dreht“, nur „schwache Tage“.
- **Auswahl im Ereignis (Auskunft):** stärkste gegen schwächste Coins der letzten 12 h.

## 5. Nachtrag 2 (19.12., vor dem Ergebnis geschrieben) — lernendes Baummodell, letzter Versuch dieser Runde
Nach Teil B (linear) und Nachtrag 1 (beide tragen nicht). Einwand: Ein lineares Modell sieht keine Wenn-dann-Zusammenhänge. Darum **ein** Baummodell (Entscheidungsbäume, Tiefe 4, 150 Bäume, Lernrate 0,05, mindestens 2.000 Fälle je Blatt), Merkmale: alle 23 Coin-Ränge und die 12 Lagegrößen aus Teil B. Zielgröße: **absoluter** Ertrag in üblichen Schwankungen (Markt und Auswahl gemeinsam). Vierteljährlich neu gelernt, nur Vergangenheit (8 Tage Abstand), Schwelle 1 % und Ruhe 48 h wie Teil B. Einstellungen gesetzt, keine Suche.
**Urteil** wie §3, 24 h; 72 h Auskunft. Selbsttest mit Zufallswelten (Coins vertauscht, Zeit verschoben) und gepflanztem Vorteil zuerst. Danach ist die Runde zu Ende: Jeder weitere Versuch auf denselben Daten wäre Suchen, bis etwas zufällig passt.

## 6. Nachtrag 3 (19.12., vor dem Ergebnis geschrieben) — „Breites Anschlagen“ von REGEL0
**Herkunft:** Fund der unabhängigen Gegenprüfung, also **nach dem Blick** entstanden. Ereignis: In den letzten 24 h (einschließlich dieser Stunde, vorab zählbar) gab es mindestens 21 REGEL0-Signale; danach 48 h Ruhe. Referenz 2024–26: 146 Ereignisse, Markt 24 h +0,76 % gegen den Jahresdurchschnitt [+0,27; +1,27].
**Prüfung, die es widerlegen kann:** REGEL0 scheiterte daran, dass ihr Ergebnis am Datenbeginn hängt (E-139). Darum dieselbe Auswertung mit allen gespeicherten Fassungen der Einstiegsliste (Datenbeginn 2019-06 bis 2023-01, Bausteine B1–B4) und, soweit vorhanden, auf 2023 und auf der Betriebsrechnung (andere Coin-Menge; Schwelle dort als gleicher **Anteil** der Coins).
**Hält**, wenn der Unterschied in allen Fassungen mit Datenbeginn 2019-06 bis 2021-12 über null liegt und die Spanne in mindestens der Hälfte davon null ausschließt. Sonst ist es dieselbe Schwäche wie bei REGEL0. Auch „hält“ heißt nur: Kandidat für den stillen Vorwärtslauf.

## 7. Nachtrag 4 (19.12., vor dem Ergebnis geschrieben) — „Breites Anschlagen bei angespannten Finanzmärkten“
**Herkunft:** nach dem Blick, aus 18 Aufteilungen. VIX-Rang ab 50 (Aktienmarkt schwankt stärker als üblich): BTC/ETH/SOL 24 h +1,50 % (Referenz) bzw. +1,23 % (Historie ab 2019) gegen den Jahresdurchschnitt; VIX darunter +0,20 % bzw. +0,14 %. Fachlicher Grund: Nach Verkaufsdruck in unsicheren Märkten wird Liquidität besser bezahlt (Nagel 2012, „Evaporating Liquidity“, zu Aktien; aus dem Gedächtnis zitiert, vor dem Bau nachzulesen).
**Prüfung:**
1. **Zufall über alle 18 Aufteilungen:** Ereignisse fest, alle Lagereihen gemeinsam zeitlich verschoben (1.000-mal); gezählt wird, wie oft die beste der 18 Aufteilungen mindestens so stark ist (Mittel geteilt durch Streuung des Mittels). Verlangt: höchstens 5 % in **beiden** Fassungen.
2. **Nicht angesehene Zeiträume, Regel fest** (≥ 21 bzw. gleicher Anteil, VIX-Rang ≥ 50, 24 h, BTC/ETH/SOL): 2023 (Einstiegsliste B) und 01.09. bis 31.10.2026 (Betriebsrechnung). Wenige Fälle: Ein Vorzeichen zählt als Hinweis, nicht als Beleg.
3. **Robustheit, nichts wird ausgewählt:** Schwelle 10/15/21/30/40 Signale, VIX-Rang ab 40/50/60/70, Haltedauer 12/24/48/72 h.

## 8. Ergebnisse (19.12., nach drei Durchgängen desselben unabhängigen Prüfers)

| Versuch | Ergebnis |
|---|---|
| Teil B, Lage und Coin-Auswahl linear gelernt | **trägt nicht** (24 h: −0,09 % [−0,28; +0,12]); 72-h-Zeile +0,86 % ist Zufall: über alle 12 Arme p = 0,33, zehn Tage tragen alles |
| Nachtrag 1, „der Markt dreht“ | **trägt nicht**, robust über 25 Schwellenpaare |
| Nachtrag 2, Baummodell | **kein Befund** (zuerst stand hier „trägt nicht“): Die Zielgröße war falsch gestellt. Das Modell kaufte an 21 Tagen alle Coins, ein Vorsprung war so nicht messbar (+0,01 %). Berichtigung: §9, Ergebnis §10. Selbsttest: 1 von 19 Zufallswelten nach oben, 3 nach unten; die Spannen sind bei so wenigen Tagen zu eng. Gepflanzt 7 von 8 gefunden |
| Nachtrag 3, breites Anschlagen | BTC/ETH/SOL 24 h gegen Jahresdurchschnitt +0,67 % [+0,25; +1,17] (Referenz), +0,50 % [+0,12; +0,89] (Historie ab 2019). Das Kriterium „Markt“ ist **verfehlt** (Spanne +0,36 % [−0,29; +0,96]); am Kern erfüllt, aber die vier Fassungen mit Datenbeginn 2019-06 bis 2021-12 sind **byte-gleich**, also nur eine Bestätigung. Mit Datenbeginn 2022-06 und 2023-01 schließt die Spanne null ein |
| Nachtrag 4, breites Anschlagen bei VIX-Rang ab 50 | **Vorabkriterium 1 verfehlt:** 55,5 % und 10,7 % statt höchstens 5 %; ein danach ergänzter Test auf den Unterschied gab 11,2 % und 6,3 %. **Ungesehen keine Stütze:** 2023 kein Fall, 09–10/2026 hoch +0,63 % (n 3) gegen tief +1,33 % (n 6) |

**Was für Nachtrag 4 spricht** (Gegenprüfung): gegen eine zufällige Stunde bei ebenso angespannten Märkten +1,25 % und +0,98 % (p = 0,002 und 0,014) · bleibt nach Teilen durch die übliche Schwankung · kein Vorgriff · brutto +1,51 % und +1,23 % · in jeder Teilgruppe hoch besser als tief.
**Was dagegen spricht:** Vorabkriterium verfehlt · 5 beste Ereignisse tragen 63 % und 46 % · Suche über alle Zellen 21 % und 1,8 %, über alle heute geprüften Familien grob 70 % und 9 % · das verwandte Ereignis 2022 stützt die Begründung nicht · in der Betriebsrechnung hängt es an der Schwelle. **Berichtigung:** 21 Signale sind 16,5 % der 127 gemessenen Coins, nicht 21 %. Auf 637 Coins übertragen sind das rund 105 (+1,53 % [+0,61; +2,46], 23 Fälle), nicht 134 (+1,93 %) oder 67 (+0,15 %). Ein fester Anteil war es auch in der Messung nicht, Anfang 2024 gab es nur 76 Coins mit Einstieg.
**Urteil:** auffälliger Hinweis auf gesehenen Daten, **kein Beleg**. Kandidat für die Bewährung im Betrieb. Idee und Teilung nach VIX entstanden nach dem Blick; vorab festgelegt war nur die Nachprüfung.

## 9. Nachtrag 5 (19.12., vor dem Ergebnis geschrieben) — Berichtigung des Baummodells: Coin-Auswahl
**Anlass:** Die Schlussprüfung fand einen Fehler im Entwurf von Nachtrag 2. Das Modell lernte den **absoluten** Ertrag und kaufte dadurch an 21 Tagen alle Coins gleichzeitig; eine Auswahl konnte es so nicht zeigen. Nachtrag 2 ist deshalb **kein Befund** statt „trägt nicht“. Mit der Zielgröße „Ertrag gegen den Markt“ zeigte die Gegenrechnung für das beste Zehntel der Coins je Stunde (72 h, um die Marktempfindlichkeit bereinigt) +0,36 % [+0,23; +0,50]. Diese Zahl ist also **schon gesehen**.
**Noch nicht gesehen, hier vorab festgelegt** (beste 10 % je Stunde, 2024–26, 72 h Hauptdauer):
1. **Zufall:** 20 Zufallswelten. Der echte Wert muss über allen 20 liegen.
2. **Auswahl nach Zeitpunkt oder nur bessere Coins?** Vom Ertrag je Coin wird zusätzlich sein eigener Durchschnitt desselben Jahres abgezogen. Bleibt nichts übrig, ist es eine Rangliste von Coins (beim Hebel nicht zulässig, Regel 3) und keine Aussage zum Zeitpunkt. „Trägt als Zeitpunkt-Auswahl“: Spanne über null und alle drei Jahre positiv.
3. **Anwendung zusammen mit dem Marktsignal:** an den Ereignissen aus Nachtrag 3 (mindestens 21 Signale in 24 h, Ruhe 48 h; alle und nur VIX-Rang ab 50) die besten 10 % statt BTC/ETH/SOL, 24 h und 72 h, Ertrag brutto. Brauchbar nur, wenn die Auswahl dort den Markt **und** BTC/ETH/SOL im Mittel übertrifft.
Keine weiteren Einstellungen.

## 10. Ergebnis Nachtrag 5 (Coin-Auswahl, unabhängig geprüft)

| Kriterium aus §9 | Ergebnis |
|---|---|
| 1. Zufall | **erfüllt:** bestes Zehntel +0,36 % [+0,23; +0,50] je 72 h gegen den Markt, höchste von 20 Zufallswelten +0,28 % |
| 2. Zeitpunkt statt Rangliste | **formal erfüllt** (+0,32 %, alle Jahre positiv), aber der abgezogene Jahresdurchschnitt ist Rückschau. Mit nachlaufendem Durchschnitt bleiben +0,21 % (90 Tage) und +0,19 % (365 Tage), 2025 schwach. Rund 40 % sind also schlicht bessere Coins |
| 3. Einsatz im Marktsignal | **verfehlt:** kein Mehrertrag gegenüber BTC/ETH/SOL (−0,26 bis +0,06 %, alle Spannen über null hinweg) |

**Handelbar ist die Auswahl allein nicht:** feste Einstiege, 72 h, Ertrag vor Kosten rund null [−0,65; +0,68], Kosten 1,02 %. Der Ertrag folgt fast ganz dem Markt. **Meiden:** Das schlechteste Zehntel ist auffälliger (−0,68 %), hängt aber an später eingestellten Coins (nur lebende −0,22 % [−0,45; −0,00]) und trennt auf REGEL0-Signalen nicht.
**Urteil:** belastbarster Befund des Tages, klein und nur relativ: eine Auskunft, welche Coins im Vergleich besser dastehen; kein Kaufsignal, kein Hebel-Auslöser, keine Sperre. **Damit ist die Runde zu Ende.**

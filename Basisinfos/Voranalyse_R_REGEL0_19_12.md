# Voranalyse R — Was wird aus REGEL0? (Wiedervorlage E-199)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Stand 19.12.2026 · Fassung 3a: §8 vom Nutzer abgelehnt (E-325), Nachfolger ist [`Grundkonzept_Dynamische_Regeln`](Grundkonzept_Dynamische_Regeln_19_12.md). Gültig bleiben die Befunde §6 und §7; §4 und §8 sind überholt. Kein Bau, Betrieb unverändert.** Auftrag: Zeile R in P2 (Scheideweg-Voranalyse §27.2), dazu E-248, E-249, E-266, E-283, E-289 C. Das Ergebnis ist die **Richtung für das neue System**; endgültig wird sie im Grundsatzentscheid am Ende von P2 (E-199).

---

## §1 Was REGEL0 heute tut und was sie gebracht hat

REGEL0 ist die laufende Regel für Krypto-Hebel Long. Sie rechnet stündlich für gut 630 Coins, ob ein Anstieg um 5 % binnen 24 Stunden vor einem Rückgang um 5 % wahrscheinlicher ist als für diesen Coin üblich. Grundlage ist allein der Kursverlauf der letzten Stunden (RSI). Liegt der Vorteil bei mindestens 3,5 Prozentpunkten,
entsteht ein Signal mit Hebelstufe und festem Ausstieg nach 24 Stunden; danach ruht der Coin 48 Stunden. Eine Mail kommt nur für Coins mit eingeschaltetem Hebel-Schalter.

| Stand | Zahl (vor Kosten) | Quelle |
|---|---|---|
| Betrieb 03.10. bis 07.11.2026 | 1.960 ausgewertete Signale an 34 Tagen, davon 81 gemailt (zwei bis drei am Tag) | `g18_m0_erfolgsmessung.txt` |
| Ertrag je Signal nach 24 h | +0,24 %, Spanne −1,67 bis +2,14 % | D1 |
| gegen den Markt in denselben Stunden (1.662 Signale bis 31.10.) | alle −0,08 %, Spanne −0,53 bis +0,37 % · gemailte +0,40 %, Spanne −1,18 bis +1,97 % | D3 |
| Messung 2024 bis 2026 | **kein belegter Vorsprung**; das Ergebnis hängt daran, wann die Datenreihe beginnt | E-139, Menge *bestand* (E-141); E-258 |
| REGEL0 als Kaufzeitpunkt im Spot | trägt nicht | E-132 |
| KI-Prüfblock dazu | trennte gute nicht von schlechten Signalen; seit 28.11. stillgelegt | N5, E-202 |

## §2 Deine drei Fragen aus E-199

*„ohne „REGEL0 Führung also wann macht diese sinn anzuwenden“ ist diese als Signal zu riskant bzw. wirkungslos, u.U: kann man diese Verbessern oder die Signale und Regel0 werden durch ein anderes System ersetzt.“*

### §2.1 Wann schlägt sie an? — deine Beobachtung ist belegt

Nutzer 16.12.: *„… da diese ansclägt wenn der breite markt kurz anestiegen ist, bisher waren diese Einstiege meines erachtens nur blinde Einstiege nach dieser Regel …“* Geprüft mit `Rechenkern_02_10/p89_regel0_wann_schlaegt_sie_an.py`: nur Kurse **vor** dem Signal, kein Ergebnis (Beschreibung). „Markt“ ist der mittlere Coin. In Klammern: so oft war der Markt in **allen** Stunden gestiegen.

| Markt gestiegen in den … vor dem Signal | Messung 2024 bis 08/2026 (116 Coins mit Reihe) | Betriebsrechnung 12/2025 bis 09/2026 (653 Coins) |
|---|---|---|
| letzten 3 Stunden | 65 % (48 %) | 56 % (44 %) |
| letzten 12 Stunden | **71 %** (47 %) | **60 %** (45 %) |
| letzten 24 Stunden | 57 % (46 %) | 52 % (45 %) |
| den zwei Tagen **davor** (72 bis 24 h) | 33 % (46 %) | 31 % (43 %) |
| letzten 7 Tagen | 39 % (41 %) | 36 % (39 %) |

- **In einem Satz:** REGEL0 schlägt deutlich häufiger als sonst an, wenn der Markt seit einigen Stunden steigt, oft nach zwei schwächeren Tagen, und dann bei vielen Coins gleichzeitig.
- An Tagen mit mehr als 20 Signalen ist das Muster klarer; an ruhigen Tagen fehlen die schwächeren Tage davor.
- **Nicht alles ist Markt:** Der Coin selbst stieg in den 12 Stunden davor bei rund 70 % der Signale stärker als der Markt. Bei 3 bis 4 von 10 Signalen war der Markt in den 12 Stunden gar nicht gestiegen.
- **Was daraus folgt:** Die Regel erkennt einen Anstieg, der schon läuft. Sie sagt nicht, warum er kommt oder ob er hält. Das passt zu deinem Wort „blind“.
- **E-199 ergänzt:** *„marktweite Signaltage folgen auf breite Rückgänge“* stimmt für die zwei Tage davor; in den letzten Stunden steigt der Markt bereits.

### §2.2 „Wann anwenden“ — heute nicht zu belegen, darum zurückgestellt

**Dafür spricht:** Je mehr Signale am Tag, desto besser war das Ergebnis, in beiden Fassungen. Vor Kosten je Handel:

| Signale am Tag | 1–5 | 6–20 | 21–60 | über 60 |
|---|---|---|---|---|
| Messung ab Beginn der Terminmarktdaten | −1,49 % | −0,02 % | +0,79 % | +1,24 % |
| Messung mit Historie ab 2019 | −1,12 % | −0,09 % | +0,17 % | +0,56 % |

(Aus `Voranalyse_REGEL0_Robustheit_24_10.md` §3.4, plus 0,48 % Kosten; nicht neu gerechnet. Die verlangte Reproduktion wäre der erste Schritt einer Messung, und die gibt es aus den folgenden Gründen nicht. Ob die Tage besser waren als der Markt an denselben Tagen, ist offen.)

**Dagegen:** Der Widerspruch zwischen E-157 (*nicht entscheidbar*) und E-199 (*offene, messbare Spur*) löst sich so auf: rechnen ja, belegen nein. Es fehlen Daten, an denen die Idee nicht schon entstanden ist.

| Zeitraum | Warum er nicht reicht |
|---|---|
| 2023 bis 24.10.2026 | schon gesehen; die Idee stammt aus diesen Daten |
| 07/2020 bis 12/2022 | REGEL0 erzeugt dort keinen einzigen Einstieg (E-136) |
| 25.10. bis 30.11.2026 | rund 2 unabhängige Zeitabschnitte, nötig sind 20 |
| ab 01.12.2026 | für REGEL0 kein unbefangener Prüfzeitraum, weil wir ihre Ergebnisse laufend sehen (E-200); dazu jahrelanges Warten, das du ausgeschlossen hast |

Nach der langsamen Marktlage darf sie nicht gewählt werden (E-170 F-B, E-283); nach Ereignissen der Lage dürfte sie, aber das Datenproblem bleibt. **Ergebnis: nicht widerlegt, aber zurückgestellt.** Die verwandte Idee „ein Einstieg auf den ganzen Markt an breiten Tagen“ ist eine eigene Regel ohne REGEL0 und geht als Kandidat an Block K (nur Kursdaten, bräuchte deine Öffnung von E-156).

### §2.3 Verbessern — möglich, aber auf schwachem Boden

Ziel und Stop, eigene Einstellungen je Coin-Klasse und Ausstieg bei Ereignissen (W-XII, W-XIV, W-XV) setzen einen Einstieg voraus, der etwas taugt; sonst verteilen sie Gewinne und Verluste nur anders. Neun zusätzliche Merkmale (M1, E-173) und die KI-Prüfung (E-174) haben REGEL0 nicht verbessert. Die drei Ideen bleiben bei K, für künftige Regeln.

### §2.4 Ersetzen

Passt am besten zu den Befunden. Der Platz „Einstieg Hebel“ bleibt im neuen System vorgesehen (Muss, E-249) und wird gefüllt, sobald eine Regel trägt. Eine Zusage, dass es eine gibt, kann niemand machen.

## §3 Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. **REGEL0 ist heute kein Signal.** Dafür müsste ein Vorsprung belegt sein (E-223, E-262); das ist er nicht. Vor Kosten liegt sie knapp über null; die zweite Bedingung aus E-262 (Ergebnis gemessen an der Schwankung) ist nicht gerechnet. Heute-Stufe: **Bewertung mit Vorbehalt**.
2. **Was vom Bau bleibt** (E-206, E-249), für jede künftige Regel: stündliche Rechnung, Hebelstufe aus der Schwankung des Coins, Positionsgröße mit deinen Werten (gleicher Positionswert, vier gleichzeitige Trades als Richtwert ohne Sperre, E-44), Kursabgleich mit Bitpanda, Hebel-Schalter je Coin, Kern-Absicherung, Erfolgsmessung, Signalmail mit Chart.
3. **Liquidationswarnung** hängt nicht an REGEL0 und bleibt immer (E-248).
4. **Erinnerungen nach 24 und 72 Stunden und Korrekturmail** gehören zu REGEL0 und gehen mit ihrer Mail. Ob eine künftige Regel sie braucht, wird mit dieser Regel entschieden (E-248); das gilt auch für Hebel Short. Für eigene Mails wirst du dann gefragt.
5. **Zeilen der REGEL0-Mail** (Messstand, deine Hebel-Trades, Vorbehalt, Beginn der Datenreihe): Der Messstand und deine Trades werden Teil der Erfolgsmessung jeder Regel; Vorbehalt und Reihenbeginn entfallen mit REGEL0, weil neue Regeln die Datenprüfung schon vor der Messung bestehen müssen (E-258).
6. **Zuordnung „Umgesetzt?“** (E-120): bei mehreren passenden Signalen fragt die App dich, vorbelegt ist das jüngste.
7. **Keine Bewährungszeit für REGEL0** (E-200 B): ohne Beleg gibt es kein Erwartungsband, an dem sie sich bewähren könnte.

## §4 *(überholt durch E-324 und §8)* Deine Entscheidung — was soll im neuen System aus REGEL0 werden?

| | Was du bekommst | Auswirkung |
|---|---|---|
| **RZ-a Ersetzen (Empfehlung)** | keine Mails und keine Anzeige mehr von REGEL0. Sie rechnet nur im Hintergrund mit, als Auskunft zum Vergleich | Es kann länger **keine** Hebel-Einstiegsmail geben, bis eine neue Regel trägt. Lage, Blatt je Coin und Schutz offener Positionen bekommst du trotzdem |
| **RZ-b Nur anzeigen** | keine Mail, aber ein Satz auf dem Blatt des Coins, etwa: *„REGEL0 schlägt seit 14 Uhr an. Ein Vorteil ist nicht belegt.“* | Du siehst sie, wenn du ohnehin nachschaust. Sie steht aber neben belegten Aussagen und kann dich zu einem Einstieg verleiten, für den nichts spricht |
| **RZ-c Mail als Hinweis** | Mails wie heute, im Betreff als „nicht belegt“ gekennzeichnet | zwei bis drei Mails am Tag, jede musst du selbst bewerten. Braucht eine Ausnahme von deiner Regel, dass nur eine Handlung eine Mail auslöst |

**Empfehlung RZ-a, weil** kein Vorsprung belegt ist und die Regel nur einen Anstieg meldet, der schon läuft; das zeigt dir die Lage im neuen System direkt. **Dagegen spricht:** Der Platz für Hebel-Einstiege bliebe vorerst leer, obwohl Signale dein Ziel sind.

**Nicht als Wahl angeboten:** REGEL0 weiter verbessern (§2.2, §2.3: kein unbefangener Prüfzeitraum) · auch die Rechnung streichen (spart fast nichts und nimmt den Vergleich).

**Danach, als eigene Frage:** ob die heutigen Mails am Notebook bis zum neuen System weiterlaufen. Den Hebel-Schalter je Coin kannst du jederzeit selbst ausschalten. Keine Anlageberatung.

## §5 Gegenprüfung (19.12.)

Unabhängig, mit eigenem Code: alle Zahlen der ersten Tabelle getroffen, 11 MUSS und 13 SOLL. Übernommen: überzogener Schluss *„überwiegend dieselbe Erholung des ganzen Markts“* zurückgenommen · E-199 ergänzt statt berichtigt · *„liegt nicht über null“* war falsch · *„Ast a entfällt“* → zurückgestellt · Gegenargument „Signale am Tag“ aufgenommen · 2023 ergänzt · alle Coins des Betriebs einbezogen ·
Erinnerungen und Korrekturmail nicht mehr vorgegeben · Option „nur anzeigen“ ergänzt, unfaire Option „erst verbessern“ gestrichen · Vorrang des Grundsatzentscheids genannt. Die nachgerechneten Zahlen stehen in `data/_e/p89.txt`.

## §6 Die Schwachpunkte von REGEL0, an Daten zerlegt (E-324)

9.949 Signale, 2024 bis August 2026, je 24 Stunden, vor Kosten. Werkzeug `Rechenkern_02_10/r1_diagnose.py`, unabhängig nachgerechnet.

| Schwachpunkt | Zahl |
|---|---|
| **Sie verdient am Markt, nicht am Coin.** | +0,66 % je Signal, davon **+0,57 % Markt** und +0,09 % Auswahl des Coins [−0,00; +0,18] |
| **Ein einzelnes Signal ist nichts wert.** | Solange an einem Tag höchstens 5 Signale gefallen waren: −0,06 % (2.031 Signale) |
| **Viele Signale sind eine einzige Wette.** | Fast die Hälfte der Unterschiede erklärt allein der Tag; zehn Tage tragen rund zwei Drittel des Gewinns |
| **Sie kennt die Lage nicht.** | Gleiche Regel bei stark angespannten Aktienmärkten (oberes Drittel) +1,56 %, bei ruhigen (unteres Drittel) +0,30 %; der Unterschied liegt im Markt, nicht in der Auswahl |
| **Sie meldet, was man schon sieht.** | §2.1: meist steigt der Markt seit Stunden |
| **Sie hängt am Datenbeginn.** | E-139 |

## §7 Was als Ersatz geprüft wurde

Alle Versuche stehen in der [`Vorabfestlegung`](Vorabfestlegung_Regel1_19_12.md) (Ergebnisse §8 und §10). Eingegangen sind Politik (Ton zu Fed und Konflikten), Finanzmärkte (Nasdaq, VIX, Dollar, Liquidität), Terminmarkt und 23 Coin-Größen.

- **Als Kaufsignal belegt ist nichts.** Ein lineares Modell aus Lage und Coin sowie der Wendepunkt des Markts tragen nicht.
- **Coin-Auswahl mit einem lernenden Modell: kleiner, aber echter Unterschied.** Das beste Zehntel der Coins lief in drei Tagen um 0,36 % besser als der Markt, in allen drei Jahren und besser als in allen 20 Zufallswelten. Davon sind rund 40 % schlicht die besseren Coins. Für einen Hebel reicht es nicht: Der Ertrag selbst liegt vor Kosten bei null, und am Marktsignal bringt die Auswahl gegenüber BTC, ETH und SOL nichts dazu.

**Für den Zeitpunkt bleibt ein Hinweis:** Schlägt REGEL0 bei vielen Coins zugleich an **und** sind die Aktienmärkte angespannt, stiegen BTC, ETH und SOL danach.

| 2024 bis 08/2026, 24 h, vor Kosten | Fälle | Ertrag | im Plus |
|---|---|---|---|
| breit und Aktienmärkte angespannt | 55 / 54 | +1,51 % / +1,23 % | 71 % / 76 % |
| zufällige Stunde bei angespannten Märkten | – | +0,27 % | 54 % |
| breit und Aktienmärkte ruhig | 97 / 108 | +0,27 % / +0,21 % | 61 % / 60 % |

(Referenz / Historie ab 2019.) **Kein Beleg:** Idee und Teilung nach dem Blick gefunden, eigenes Vorabkriterium verfehlt, im September und Oktober 2026 nicht bestätigt, hängt an der Schwelle.

## §8 *(überholt durch E-325)* Der Ersatz: „Marktsignal mit Lage“ (Arbeitsname REGEL1)

| Baustein | REGEL0 heute | Ersatz |
|---|---|---|
| Auslöser | jeder Coin für sich | **der Markt**: mindestens 16,5 % der gerechneten Coins binnen 24 Stunden (heute rund 105 von 637) |
| Lage | keine | entscheidet mit: Aktienmärkte angespannt (VIX höher als an der Hälfte der Tage der letzten fünf Jahre) → Hinweis; sonst ausdrücklich **„kein Hebel“** |
| Politik, Finanzen, Termine | keine | stehen als Gründe dafür und dagegen in der Mail (Fed, Konflikte, Dollar, Nasdaq, Liquidität, nächste Termine); gemessen trennen sie nicht, darum ändern sie das Ergebnis nicht |
| Auswahl | über 600 Coins | Marktsignal nur für BTC, ETH, SOL; andere Coins brachten dort nicht mehr. Die Coin-Auswahl steht als **Satz auf dem Blatt des Coins** („im Vergleich stärker, schwächer, unauffällig“), als Auskunft ohne Mail |
| Menge | 81 Mails in fünf Wochen | im Schnitt knapp 2 im Monat, aber ungleich: 2023 keine, 2024 vier, 2025 rund 20, 2026 bis August rund 31; in der Hälfte der Monate keine, längste Pause vier Monate |
| Hebel | Stufe je Coin aus der Schwankung | **keine Hebelstufe und kein Einsatz**, bis die Bewährung bestanden ist; danach aus der Schwankung wie bisher |
| Ausstieg | 24 Stunden | 24 Stunden (nach 72 Stunden war der Vorteil großteils weg) |
| Kontrolle | keine | Bewährung (E-200 B): Zwischenstand je Fall und monatlich, gegen Zufallsstunden und gegen „ruhige Märkte“ |

**Fachlich vorgegeben (widersprechbar):** Werte oben stehen fest und werden nicht nachgestellt · **Stopp:** einmalige Prüfung nach 15 Fällen (rund vier bis neun Monate), im Mittel nicht besser als eine Zufallsstunde bei angespannten Märkten → aus. Schwach: Ohne jede Wirkung überlebt die Regel diese Prüfung in fast der Hälfte der Fälle, bei echten +1,2 % würde sie in 2 bis 10 % zu Unrecht abgeschaltet (gerechnet mit Grenze null) · die Mail nennt „Hinweis, nicht belegt“ und die Gegengründe · nachweisen dauert 8 bis 46 Monate, wenn +1,2 % stimmen, bei der Hälfte viermal so lange · nach 0,48 % Kosten blieben +1,03 % / +0,75 % je Fall · schlechtester Stand in den Fällen −9,8 % (SOL), bei wenigen Fällen keine Obergrenze · KI formuliert und ordnet Nachrichten, entscheidet nicht (E-313) ·
Liquidationswarnung unverändert · Die Regel braucht die REGEL0-Rechnung weiter als Zähler.
**Vor dem Bau zu klären:** stabile, rechtlich saubere VIX-Quelle am Notebook (Yahoo fiel im September aus, `2.454-vix`; IA §6) und Vergleich der Coin-Menge am Notebook mit der Messung.

### Deine Entscheidung: Wie löst der Ersatz REGEL0 ab?

| | Was du bekommst | Auswirkung |
|---|---|---|
| **ER-a Sofort ablösen (Empfehlung)** | keine REGEL0-Einzelmails mehr, stattdessen im Schnitt knapp zwei Marktmails im Monat als Hinweis in Bewährung, ohne Hebelstufe und Einsatz | Du bekommst sofort weniger, begründete, lageabhängige Hinweise; manche Monate keinen. Risiko: Der Vorteil ist nicht belegt und kann Zufall sein. Braucht deine Ausnahme von E-223 |
| **ER-b Erst still** | keine REGEL0-Einzelmails mehr; der Ersatz läuft sichtbar auf der Statusseite, ohne Mail | Kein Geld auf einen unbelegten Hinweis, aber auch monatelang kein Hebel-Hinweis per Mail. **Das empfiehlt der unabhängige Prüfer**, weil nach unserem Maßstab nur ein belegter Vorteil eine Mail auslöst |
| **ER-c Nebeneinander** | REGEL0-Mails wie heute, der Ersatz dazu | Du verpasst nichts, bekommst aber weiter die Einzelmails, für die kein Vorteil belegt ist |

## §9 Gegenprüfung der Fassung 3

Vier Durchgänge desselben Prüfers mit eigenem Code; er hat den Hinweis zum breiten Anschlagen selbst gefunden. Kein Rechenfehler, aber zwei Entwurfsfehler von mir: Zielgröße des Baummodells (verdeckte die Auswahl) und Schwelle (21 % statt 16,5 %). Übernommen: Zahl der Signale **am ganzen Tag** ist Rückschau, nur „letzte 24 Stunden“ ist brauchbar · gleiche Dateien nicht mehrfach gezählt · verfehltes Vorabkriterium genannt · Betriebsschwelle · Vergleichsmarkt leicht zugunsten der Regel verzerrt (gegen den breiten Markt +0,02 % statt +0,09 %).

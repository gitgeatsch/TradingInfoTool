# Vorabfestlegung — Ereignis und Reaktion: Was passiert, wenn der Markt überrascht wird?

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Stand 19.12.2026 · vor dem ersten Blick geschrieben · Auftrag E-327.** Der Nutzer: Nicht der Termin zählt, sondern der Ausgang und wie wahrscheinlich der Markt wie reagiert. Fed ist ein Beispiel. Bisher gemessen waren nur Termine (p59, O52, E-282 S2); die Überraschung war Kandidat M-a und nie gemessen.
Daten bis 30.11.2026 (E-200). Beschreibende Wahrscheinlichkeiten nach E-306 mit k von n und Grundquote; Auslösung nur nach Messnorm.

## Größen
- **Überraschung der Geldpolitik:** Änderung der 2-jährigen US-Rendite am Entscheidungstag, geteilt durch ihre übliche Tagesschwankung (60 Tage davor). Straffer ≥ +0,5 · Lockerer ≤ −0,5 · dazwischen wie erwartet. Grenze: Pressekonferenz und andere Nachrichten des Tages stecken mit drin.
- **Schock:** Tagesänderung ≥ 2 übliche Schwankungen; Ereignisse derselben Art mindestens 5 Handelstage auseinander.
- **Reaktion:** am selben Tag · ab dem **Folgetag-Schluss** 1, 5, 20 und 60 Tage (handelbar). Ertrag durch übliche Schwankung, daneben in Prozent.

## Fragen
| | |
|---|---|
| **E1** | Fed-Entscheide 2012 bis 11/2026: Reaktion nach Ausgang (Erhöhung, Pause, Senkung) und nach Überraschung. Welche der beiden Größen erklärt die Reaktion? |
| **E2** | Vier Arten von Zinsschocks ab 1976 (2J-Rendite ≥ 1,5 und US-Aktien ≥ 0,5 Schwankungen am selben Tag): Straffung (Zins hoch, Aktien runter) · Wachstum (beide hoch) · Wachstumsangst (beide runter) · Lockerung (Zins runter, Aktien hoch) |
| **E3** | Breite: alle täglichen Größen (Zinsen, Inflationserwartung, Realzins, VIX, Kreditaufschlag, Dollar, Yen, Öl, Gold, Kupfer, Aktien, Halbleiter, Bitcoin, Stablecoins, Funding) je auf und ab, gegen elf Märkte. Nullwelt: Ereignisse im Kreis verschoben (≥ 250 Tage), 1.000 Ziehungen, dazu die größte Zahl über alle Felder |
| **E4** | Bitcoin und Ethereum nach E2-Schocks je Lage (Absturz, Bodenphase, übrig) und je Zinsrichtung der letzten 180 Tage |
| **E5** | **Trifft die Wahrscheinlichkeit zu?** Vorwärts: Für jede Art von Schock und Markt die bisherige Häufigkeit „steigt in 5/20 Tagen“, zur Grundquote gezogen (Gewicht n/(n+20)); geprüft ab 2015 mit Brier-Wert gegen die Grundquote und Trefferquote |
| **E6** | Große Wenden der Fed ab 1985: erste Erhöhung und erste Senkung nach mindestens 180 Tagen ohne Schritt in diese Richtung; 3, 6, 12 Monate danach, k von n gegen die Grundquote |
| **E7** | Wie stark schwankt es danach (5 Tage, Betrag) gegen übliche Tage? Verbindung zur Stufe Gefahr |

**Nutzbar als Hinweis:** gleiche Richtung in beiden Zeithälften und p < 0,05 einzeln. **Als Auslöser:** größte Zahl über alle Felder p < 0,05 und E5 besser als die Grundquote.

## Nachtrag 1 (19.12., E1 bis E7 gesehen, VOR dem Blick auf E8)
**E8 Stunden (Hebel):** Fed-Erklärung 14:00 New York (ab 06/2019) und US-Inflation 08:30 New York (ab 2023), Bitcoin, Ethereum und Mittel aller übrigen Coins mit Stundenkursen. Erste Reaktion = Ertrag der ersten 2 Stunden ab Veröffentlichung; danach Ertrag in Richtung dieser Reaktion über 6, 24, 72 Stunden. Läuft sie weiter (Mittel > 0) oder dreht sie? Band aus Ziehung ganzer Ereignisse; getrennt für große erste Reaktionen (obere Hälfte); Vergleich mit gleicher Uhrzeit an allen anderen Werktagen.
**E9 Wahrscheinlichkeit am selben Tag:** Anteil der Fed-Tage mit steigendem Kurs je Überraschung, ab 2012 und ab 2020, k von n. Das ist die Tabelle für die Anzeige.

## Nachtrag 2 (19.12., nach dem Prüfbericht, VOR dem Blick auf E10)
**E10 Lage → Aktien, 20 Tage:** Der Prüfer fand nachträglich (135 Fassungen) einen Gewinn gegen die Grundquote ab 2015, getragen vom **Bitcoin-Trend** und der **3-Monats-Änderung der 2J-Rendite**. Prüfung an nicht verwendeten Daten: (a) 2J-Änderung an US-Aktien und Nasdaq **1977 bis 2014**, je Jahrzehnt; (b) beide Größen an Aktien Japan und Industrieländer ohne USA. Anteil steigender 20-Tage-Fenster je Drittel der Lage, Vorzeichen muss dem von 2015 bis 2026 entsprechen; Band aus 60-Tage-Blöcken (Messnorm 3 × Horizont); Nullwelt: Lage im Kreis verschoben (≥ 500 Tage, 1.000 Ziehungen). **Bestätigt**, wenn (a) und (b) gleiches Vorzeichen und p < 0,05 in (a).

## Ergebnis nach unabhängiger Prüfung (19.12.)
Skripte `g3_ereignis.py`, `g3_stunden.py`, `g3_aktienlage.py`; Ausgaben `data/_g3/`; Prüfbericht `data/_g3/pruefer/bericht.md` (5 Muss, 5 Soll; eingearbeitet).

**1. Der Ausgang selbst erklärt wenig, die Überraschung viel (E1, E9).** Ob erhöht, gehalten oder gesenkt wird, hat mit der Reaktion am selben Tag keinen Zusammenhang. Die Überraschung dagegen schon:

| Überraschung am Fed-Tag | Gold | Bitcoin | US-Anleihen 10 J | Aktien Schwellenländer |
|---|---|---|---|---|
| **straffer** als erwartet | 10 von 42 gestiegen | 9 von 22 | 8 von 43 | 15 von 42 |
| **wie erwartet** | 11 von 22 | 10 von 12 | 11 von 22 | 14 von 22 |
| **lockerer** als erwartet | 44 von 54 | 17 von 26 | 50 von 55 | 39 von 54 |

Gold, Anleihen, Aktien: 2012 bis 11/2026, ganzer Tag. Bitcoin: ab 06/2019, nur die Stunden vom Entscheid bis Mitternacht UTC. Die Überraschung ist an der 2-jährigen US-Rendite gemessen und erst am Abend bekannt. Anleihen hängen rechnerisch mit an den Zinsen. Auch an Tagen ohne Fed steigt Gold bei fallenden Zinsen öfter (67 % gegen 38 % bei steigenden). Für Bitcoin ist belegt, dass „straffer“ schlecht ist, nicht dass „lockerer“ gut ist. 2012 bis 2019 gab es keinen Zusammenhang, getragen wird er vor allem von 2023 bis 2026. Kupfer und Öl zählen am Folgetag, ihr Tagesschluss liegt vor dem Entscheid.

**2. Breite (E3).** Am selben Tag sind 272 von 448 Paaren auffällig (Zufall rund 22; ein Teil ist selbstverständlich, etwa Zins gegen Anleihe). Ab dem Folgetag bleibt für 1 und 5 Tage nur Zufallsniveau. Bei 20 Tagen ist nur „starker Bitcoin-Tag, danach Bitcoin höher“ auffällig, und das stammt aus der ersten Zeithälfte (+1,27 gegen +0,06).

**3. Trifft die Wahrscheinlichkeit vorwärts zu (E5)?** Nein, kein Gewinn gegen die Grundquote bei 5 und 20 Tagen, in keiner Klasse. Der Prüfer hat 346 weitere Fassungen gerechnet (andere Schrumpfung, Kombination mehrerer Ereignisse, Ereignis mal Lage): Ereignisse bringen nie etwas. **Vorwärts bestätigt** ist nur die Tabelle für denselben Tag (geprüft ab 2016): Gold, Anleihen, Schwellenländer, Bitcoin; nicht für Ethereum, Nasdaq und US-Aktien.

**4. Stunden (E8, für den Hebel).** Die ersten zwei Stunden nach der Fed sind rund 2,4-mal so groß wie an anderen Werktagen (Bitcoin 0,94 gegen 0,39 %). Danach ist weder Weiterlaufen noch Drehen belegt, auch nicht nach US-Inflationszahlen. Vier Termine wurden nach der Prüfung berichtigt.

**5. Offener Hinweis (E1).** In den 20 Tagen nach einer Zinserhöhung stieg Bitcoin nur in 4 von 21 Fällen (sonst 57 %). Mit der Marktphase allein ist das nicht erklärt. Dagegen: Der Vergleich mit Pausen ruht fast nur auf 2015 bis 2018, Ethereum zeigt nichts (11 von 21), September 2026 lief dagegen. Nach Senkungen (4 von 11) ist nichts auffällig.

**6. Zinswenden (E6).** Die Liste enthält auch Schritte innerhalb desselben Zyklus. Echte Wenden: US-Aktien nach zwölf Monaten in 10 von 13 Fällen höher, nach Erhöhung wie nach Senkung (sonst rund 80 %). Bitcoin hat je zwei Fälle, also keine Aussage.

**7. Lage → Aktien (E10): nicht bestätigt.** Ab 2015 stiegen US-Aktien nach fallenden 2J-Renditen in 76 % der 20-Tage-Fenster, nach steigenden in 57 %. In den nicht verwendeten Jahren 1977 bis 2014: 65 gegen 59 %, p 0,15. In Japan war das Vorzeichen 1990 bis 2014 umgekehrt. Es ist eine Eigenheit der letzten zehn Jahre, keine Regel.

**Folge für das Konzept:** Die Reaktion ist bekannt und erklärbar, aber sie ist nach wenigen Stunden im Kurs. Reaktionstabellen gehören als **Einordnung** in Stufe 2; als Auslöser tragen sie nicht (Kriterium „größte Zahl und E5“ verfehlt).

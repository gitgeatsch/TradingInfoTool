# Voranalyse E — Eckpunkte Multiasset (G21) und Rest Spot (G20)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Stand 19.12.2026 · Fassung 4 (Korrektur des Nutzers: nur steuereinfache Werte, sichere Werte auf Ertrag; §6 bis §8 neu, unabhängig gegengeprüft: alle Zahlen bestätigt, 5 Muss und 12 Soll eingearbeitet) · nur Eckpunkte, kein Bau, keine Messung (E-216).** Umgesetzt wird erst, wenn der Krypto-Ansatz trägt (E-67, E-169).
Im System ist Multiasset *„gänzlich anders zu handhaben“* (Nutzer 06.11.).

---

## §1 Was schon entschieden ist

| Punkt | Stand | Quelle |
|---|---|---|
| Reihenfolge | erst Krypto, dann Aktien, Rohstoffe, ETF, Absicherung | E-67, E-169 |
| Klassen | Aktien · ETF · Rohstoffe/Metalle; kein Einzelwert als Achse | E-222 |
| Ziel | Signale je Strategie, Handlungsphase und Assetklasse; kein System ohne Signale | Nutzer 24.11. |
| Handlungsphasen | Meiden · Einstieg · Führung · Ausstieg | E-224 |
| Lage | je Region und global, dazu die Auswirkung je Assetklasse | E-277 |
| Regelwahl | nur aus Ereignissen; die langsame Lage ist Information | E-283 |
| Kurse im Betrieb | Bitpanda für alle Klassen, eigene Tageskerzen seit 30.11.2026 | E-207, E-211 |
| Yahoo | aus; alte Reihen nur Beschreibung und Gegenprobe, nie Grundlage einer Freischaltung | E-208, E-211, M §9.6 |
| Alte Kette | ruht seit E-67, ist keine Vorgabe für das Neue | E-67, O |
| Messfenster | gemeinsam ab 2018; ältere Daten nur mit Vorsicht | Nutzer, 2.170-fenster |
| Recherche neue Ansätze | belegt sind gehaltene Prämien und **Bremsen für Rückgänge**; kein nachweisbarer Mehrertrag aus Signalen nach Kosten. „Multi-Asset-Grundportfolio mit Trendfilter“ steht seit 22.10. in der engeren Wahl, nie entschieden | E-129 |

**Heute in der Watchlist: 17 Werte.** 5 Aktien (VST, PLTR, BW, ROL, GOOGL) · 4 Rohstoffe (Gold, Silber, Kupfer, Erdgas) · 6 Themen-ETF (Seltene Erden, Bioenergie,
Lebensmittel, Kupferminen, Agrar, Goldminen) · 2 Absicherungen (S&P 500 2-fach invers, Nasdaq-100 3-fach invers).

## §2 Was schon gemessen ist

- **Für die Krypto-Regeln gibt es hier keinen Beleg.** Auf Aktien wirken sie rund ein Viertel so stark (+0,015 gegen +0,059) und tragen in keiner Menge, die Messung war dort aber grob; Rohstoffe waren nicht messbar; bei Themen-ETF trug `vola` in 2 von 5 Mengen, nicht robust (2.175, 2.172-untermacht, 2.170-rohstoffe).
- **Das Maß passt nicht.** Die Krypto-Zielgröße teilt durch mindestens 5 % Kursweg. Bei Aktien, ETF und Rohstoffen greift diese Untergrenze in 97 bis 99 % der Fälle (2.172).
- **Themen-ETF sind kaum eigenständig:** 293 ETF verhalten sich wie rund 2 unabhängige Reihen, weil sie dieselben Aktien halten (2.170-etf-vorbehalt).
- **Absicherung ist eine andere Frage:** wann, nicht welcher Wert. Und sie wird am Gesamtbestand gemessen, nicht am eigenen Gewinn (2.171-frage).
- **Lage und Aktien** (Beschreibung, M §8, IA §10.5): Straffung in einen schwachen Markt ging mit schwächeren Aktien über Tage bis Wochen einher. Von 13 Aktien-Bärenmärkten seit 1973 kündigt sie kein einzelner Indikator verlässlich an.

*Vorbehalt:* 2.170 bis 2.175 beruhen auf Yahoo-Reihen (ROT, M §9.6). Sie schließen hier nichts endgültig aus, sie sagen nur: Krypto-Regeln nicht kopieren.

## §3 Freie Daten — geprüft am 19.12.2026

**Die Lücke:** Die eigenen Bitpanda-Kerzen beginnen am 30.11.2026, einen Tag vor der Prüfzeit (E-200). Sie dürfen eine Regel also nie entwickeln, nur später einmal bestätigen. Zum Entwickeln braucht es fremde Reihen:

| Quelle | Was | Historie | Bedingungen | Wofür |
|---|---|---|---|---|
| **Datenbibliothek Kenneth French** (bekannt seit 22.10., neu sind die Branchen und der Bedingungstext) | US-Gesamtmarkt und 49 Branchen, täglich, aus allen US-Börsenwerten; eingestellte Firmen plausibel enthalten, nicht ausdrücklich genannt | ab 01.07.1926 | ◐ Nutzung *„as academics would“* für Kennzahlen und Grafiken; Weitergabe verboten; widerrufbar; robots.txt frei. Ob private Handelsregeln darunterfallen, ist offen | **Messen** je Branche, nicht Betrieb |
| **Gold-Token PAXG** (Binance Spot) | Goldkurs täglich und stündlich | ab 28.08.2020, liegt bei uns | ✔ wie Krypto | Messen Gold |
| **Binance-Kontrakte auf Aktien und Rohstoffe** (neu) | 216 US-Werte samt ETF, 8 Rohstoffe: u. a. Gold, Silber, Kupfer, Erdgas, PLTR, GOOGL, VST, SPY, QQQ, Goldminen | Gold ab 11.12.2025, erste Aktie 28.01.2026, Kupfer 06.03., Erdgas 01.04., VST und Goldminen 17.08.2026 | ◐ freigegebene Schnittstelle wie bei Krypto (IA §6.5 d); Rechte der Börsen nicht geprüft | Gegenprobe; später nur Bestätigung |
| Weltbank monatlich · EIA Öl und Erdgas täglich · CFTC wöchentlich | Rohstoffe | Jahrzehnte | ✔ (IA §6.2, §6.5) | Messen Rohstoffe, Information |

**Nicht nutzbar:** Yahoo, Stooq (robots.txt sperrt) · Tiingo gratis (Speicherverbot, Scheideweg §24.11).

**Was sich damit messen lässt** (Blöcke bis 30.11.2026, mindestens 20 nötig; Obergrenzen, Fälle je Regel sind weniger, E-265):

| Reihe | bis 5 Tage | 1 Monat | 3 Monate |
|---|---|---|---|
| **US-Branchen ab 2018** (vereinbartes Fenster) | 217 | **36** | 12 — kein Befund |
| US-Branchen ab 2010 (nur mit deinem Ja zu älteren Daten) | 411 | 68 | 22 — knapp |
| Gold über PAXG ab 2020 | 152 | 25 | 8 — kein Befund |
| Rohstoffe monatlich (Weltbank) ab 2018 | — | 36 | 12 — kein Befund |
| Gold / Silber über Binance-Kontrakte | 23 / 21 | 3 — kein Befund | — |
| Aktien über Binance-Kontrakte (PLTR / GOOGL / VST) | 19 / 16 / 7 — kein Befund | — | — |

**Ergebnis:** Ein Monat ist messbar, drei Monate im vereinbarten Fenster nicht. Das ist ähnlich weit wie bei Krypto, aber mit eigenständigen Reihen (Branchen, Gold, Rohstoffe). Die 49 Branchen sind nicht 49 unabhängige Reihen; sie laufen mit dem Gesamtmarkt.

**Zuordnung** (eigene Einschätzung, Branchenschlüssel vor dem Laden prüfen): VST Versorger · PLTR, GOOGL Software · ROL Dienstleistungen · BW Maschinen oder Elektro (unsicher) · Goldminen-ETF Gold · Kupferminen-ETF Minen · Lebensmittel-ETF Lebensmittel · Agrar-ETF Landwirtschaft (passt schwach).

**Grenzen, offen benannt:**
- Branche ist nicht Einzelaktie. Für VST, PLTR, BW, ROL und GOOGL selbst gibt es keine lange freie Reihe; eine Regel gilt für die Branche, der Einzelwert kann abweichen.
- Alles nur USA; der Lebensmittel-ETF ist europäisch, der Agrar- und der Minen-ETF weltweit.
- Weltbank-Werte sind **Monatsdurchschnitte**: Veränderungen hängen dadurch künstlich zusammen und niemand konnte zu diesem Preis handeln. Der Ertrag muss nach einem ganzen Monat Abstand beginnen.
- Die Rohstoff-Papiere bilden vermutlich Terminkontrakte nach, auch Gold und Silber (Produktblatt prüfen); PAXG ist dann nur eine Näherung. Gerade beim Erdgas weicht das Papier über Monate stark vom Gaspreis ab; gemessen werden muss am handelbaren Papier oder am Kontrakt.
- Für Bioenergie und Seltene Erden fehlt eine passende lange Reihe → nur Information.

## §4 Eckpunkte je Klasse — fachlich vorgegeben, widersprechbar

| | Aktien | Themen-ETF | Gold und Silber | Kupfer und Erdgas | Absicherung (inverse ETF) |
|---|---|---|---|---|---|
| **Art** | eigene Strategie | eigene Strategie, über die Branche | eigene Strategie | eigene Strategie | **keine eigene Strategie**, gehört zu „Risiko quer“ (weicht von E-67 ab, dort Teil dieser Schiene) |
| **Horizont** | rund 1 Monat; länger nur Information | wie Aktien | rund 1 Monat | rund 1 Monat | Tage bis wenige Wochen: tägliche Anpassung kostet bei langem Halten |
| **Frage** | **Wann** (Branche gegen ihre eigene Drift), nicht „welche Aktie“ | wie Aktien | wann | wann | **wann** absichern; gemessen am Gesamtbestand |
| **Treiber** (Information, Wirkungswege) | Zins, Gewinne, Risikoappetit | dazu das Thema (KI, Energie, Agrar) | Realzins, Dollar, Notenbankkäufe; Zusammenhang Realzins seit 2022 gebrochen | Konjunktur und China; Gas: Lager, Wetter | Aktien-Bärenmarkt, Schwankung |
| **Messen mit** | French-Branchen | French-Branchen (Goldminen, Minen, Agrar, Lebensmittel, Versorger) | PAXG (Gold), Weltbank | Weltbank, EIA (Erdgas täglich) | French-Gesamtmarkt gegen Krypto-Bestand |
| **Betriebskurs** | Bitpanda | Bitpanda | Bitpanda | Bitpanda | Bitpanda |

**Ausnahme Grundlage (E-321):** Breite Aktien-ETF, Anleihen und Geldmarkt stehen nicht in dieser Tabelle. Sie werden über Jahre gehalten, ihr Ertrag kommt aus dem Halten; für sie ist kein Signal das Ziel, sondern Anzeige, Stand und Lage. Alles Folgende gilt für die **übrigen** Werte.

**Für diese Klassen gilt:**
1. **Ziel-Stufe Signal** in allen vier Handlungsphasen (Nutzer 24.11.), **Heute-Stufe Information**: keine Regel trägt.
2. **Keine Rangliste.** Mit 5 Aktien und 6 ETF gibt es im Betrieb keine Grundgesamtheit; ein Rang über andere Werte als in der Messung wäre falsch (CLAUDE.md, Grundgesamtheit). Über die Klassen hinweg wird nie gerangt (2.172).
3. **Eigenes Maß je Klasse:** Bewegung in Einheiten der eigenen üblichen Schwankung statt fester 5 %. Vor der ersten Messung mit Selbsttest (2.485).
4. **Vorerst kein Hebel-Strang.** Bitpanda bietet Hebel auch auf Aktien an (nur long, bis 20-fach, Recherche 22.10. §5.3). Solange der Hebel bei Krypto nichts trägt (E-169), kommt er hier nicht dazu; wenn du ihn willst, sag es. Die Binance-Kontrakte sind Datenquelle, kein Handelsplatz.
5. **Epochen getrennt** ausweisen, kein gleiches Ergebnis erwarten; Fenster ab 2018 wie vereinbart; ab 2023 allein ist nur Auskunft (15 Blöcke bei einem Monat).
6. **Handelszeiten:** Blöcke in Kalendertagen wie bisher, Kurse nur an Handelstagen; eine Mail außerhalb der Handelszeit nennt die nächste Möglichkeit. Bei Bitpanda Montag bis Freitag 07:30 bis 23:00 (Stand 22.10., vor dem Bau nachprüfen).
7. **Steuer und Kosten** nur Auskunft (Regel 2). Ein Verkauf mit Gewinn löst hier Steuer aus (27,5 %), auch der Wechsel von Krypto in ein Wertpapier; der steuerfreie Tausch gilt nur Krypto gegen Krypto. Keine Steuerberatung.
8. **Prüfmaßstab:** Messnorm. Die Stufe „Signal (lang, in Bewährung)“ gilt nur für Spot Alt (E-269) und wird nicht übernommen. Daten ab 01.12.2026 bleiben Prüfzeit (E-200).
9. **Reihenfolge in P3:** Multiasset beginnt erst, wenn Krypto trägt, und zählt zu den höchstens zwei Vorhaben gleichzeitig (E-264). **Ausnahme ohne Wartezeit:** Information über die Lage (M, IA) mit der Auswirkung je Klasse, sie ist Teil des Dashboards.
10. **Führung vor Einstieg:** Für vorhandene Werte hilft eine Antwort „halten, verkaufen, aufstocken“ sofort; für neue Werte fehlt zuerst die Grundlage.

**Lücken, die bleiben:** Einzelaktien (Gewinne, Bewertung, Berichtstermine: keine freie Quelle mit geprüften Bedingungen) · Europa und Schwellenländer je Branche · Verwaltung der Themen-ETF (Schließung) · Kennung der alten Yahoo-Reihen richtigstellen (M §9.6).

## §5 Rest Spot (G20)

Spot Kern und Spot Alt sind in N und E-316 bis E-319 festgelegt. Zu den zwei Töpfen blieben Ausführungsfragen:

1. **Welches Geld in welchen Topf** (Ausgangsfassung, widersprechbar): Zusatzgeld und gesammelte Pause-Raten werden gleich geteilt, rund 80 % Stufenkauf und rund 20 % Reserve. Pause-Raten gibt es erst nach der Freigabe der Pause (E-272); sie bleiben im eigenen Asset (E-274). Zusatzgeld geht zuerst in BTC, dann ETH, verteilt in den Bändern (E-239, E-241).
2. **Restreserve** (Ausgangsfassung, Prüfung in P3 wie in E-275 vorgesehen): was übrig bleibt, wird am nächsten Boden mit dem neuen Geld neu gedrittelt.
3. **Erlös aus Teilverkäufen:** bleibt Entnahme, Wiedereinstieg offen (E-270). Hier nichts vorweggenommen.
4. **Mails — eigene Frage an dich, kommt als Nächstes:** Mails für die Stufen, die Wegmarken und das zweite Tief wären neue Ausnahmen von E-223; bisher hast du jede solche Mail einzeln entschieden (E-228, E-232, E-235, E-276).
   **Gezählt** (Nachzeichnung `p87f`, Beschreibung, Daten bis 04.10.2026; Tage mit Kauf, mehrere Anlässe am selben Tag = eine Mail): 2014/15 3 bis 6 · 2018/19 3 · 2020 4 · 2022/23 3 bis 6 · 2026 bisher 4.
   Zusammen 17 bis 23 in rund zwölf Jahren; die höhere Zahl gilt, wenn Kapitulationen mitzählen, deren Umsatz nicht prüfbar war. Dazwischen liegen oft Jahre ohne Mail.

### §5.1 Deine Entscheidung — bekommst du für jeden Kaufschritt am Boden eine eigene Mail?

**Schon entschieden und hier nicht gefragt:** Mail beim Eintritt in die tiefe Zone („bereithalten“, E-235; fällt mit der ersten Stufe zusammen) und an jeder echten Kapitulation (E-235, E-276). Alles steht immer auch in der App.
**Fachlich vorgegeben:** eine Mail für BTC, ETH und SOL zusammen, weil die Lage von Bitcoin alle drei steuert (E-236) · höchstens eine am Tag · Kennung [HANDLUNG], dieselbe Meldung klingelt am Handy (E-292) · sie nennt Anlass, Teil („ein Drittel des Stufenkaufs“), Topf und was danach noch frei ist, nie einen Betrag (E-233) · mit Vorbehalt: gemessen nicht belegt, und 2014 waren alle drei Stufen neun Monate vor dem Tief gekauft.

| | Was du bekommst | Auswirkung |
|---|---|---|
| **ML-a Jeder Kaufschritt (Empfehlung)** | auch für Stufe zwei und drei, die beiden Wegmarken, das Verlassen der Zone und das zweite Tief | Drei bis sechs Mails je Tiefphase. Kein Schritt geht unter; manchmal kommen zwei an aufeinanderfolgenden Tagen (April 2014, März 2020) |
| **ML-b Nur Anfang und Kapitulation** | die übrigen Schritte stehen nur in der App | Ein bis wenige Mails je Tiefphase. Wer nicht nachsieht, versäumt Käufe: die dritte Stufe im November 2022 (rund 17.500 $) hätte nur die App gezeigt |

✔ **Entschieden (E-323, 19.12.): ML-a, jeder Kaufschritt.**

**Empfehlung ML-a, weil** jede dieser Mails eine Handlung ist, sie selten sind und der Stufenkauf nur wirkt, wenn du die Stufen auch mitbekommst. Es wäre die vierte bewilligte Ausnahme von E-223 in dieser Zeile.

## §6 Die sicheren Werte sollen Ertrag bringen (Nutzer 19.12., E-321)

*„nur steuereinfache BP Assets: Aktien, ETF und Rohstoffe ohne echte Metalle mit Einlage. Die eher sicheren Werte sollen auf Ertrag gehen, ggf. auch mit Sparplänen wenn sinnvoll. Krypto ist am riskantesten mit hohem Potential hier hast du als Experte die korrekten Informatinen wo grundsätzlich stabil Investiert werde kann und wo sehr hohes Risiko besteht.“*

**So gelesen (widersprechbar):** „Ertrag“ = Wertzuwachs samt Ausschüttungen. Es gilt für die **eher sicheren** Werte. Für Einzelaktien, Themen, Kupfer und Silber folgt daraus nur: erst halten oder kaufen auf Signal, wenn eine Regel trägt. Absicherung bleibt Schutz. Die Einordnung stabil/riskant ist fachlich übertragen, auch **innerhalb** von Krypto.

### §6.1 Welche Werte zugelassen sind

| | Werte | Warum |
|---|---|---|
| ✔ | Aktien, ETF und Rohstoff-Wertpapiere im **Wertpapierbereich** von Bitpanda (Gruppen `equity_*`) | automatischer KESt-Abzug; an den eigenen Buchungen 2026 nachgerechnet (Steuerprüfung 30.10.) |
| ✔ | auch Gold (OD7H) und Silber (OD7N): Wertpapiere auf Terminkontrakte, kein hinterlegtes Metall | dito |
| ✘ | **Bitpanda Metals** (physisch hinterlegt) | kein automatischer Abzug (Recherche 22.10. §5.3) |
| ✘ | Wertpapiere mit **physisch hinterlegtem** Metall (z. B. Xetra-Gold) | *Lesart:* auch das ist „Metall mit Einlage“; Steuerfrage in den Quellen widersprüchlich. OD7H und OD7N decken Gold und Silber ab |
| ✘ | alte Derivate (`stock`, `etf`, `etc`) | kein automatischer Abzug (Recherche 22.10. §5.3) |

Alle 17 Werte der Watchlist stehen per ISIN im Wertpapierbereich; zwei heißen dort anders (VST → VST-US, ISOC → IS0C mit Null, in `api/bitpanda.py` abgebildet). **Die Gruppe allein ist kein Filter:** `equity_complex_etc` enthält auch Hebelpapiere und physische Metalle; der Filter braucht eine eigene Liste (P3). Krypto-Indizes und Hebel-Token sind hier nicht behandelt. Bei einem neuen ETF vor der Aufnahme prüfen: Meldefonds in Österreich, ausschüttend oder thesaurierend. Keine Steuerberatung.

### §6.2 Wo ist es eher stabil, wo sehr riskant?

Skript `Rechenkern_02_10/p88_risiko_je_klasse.py`, Kurse in USD **ohne Ausschüttungen**, bis 03.09.2026 (Yahoo- und Binance-Reihen, nur Anschauung, M §9.6). **Beschreibung, keine Messung, keine Prognose, keine gemessene Grenze.** „Schwankung“ ist die übliche Schwankung in einem Jahr; „Erholung“ ist die längste Zeit unter einem alten Hoch in der ganzen Reihe.

| Stufe | Werte | Schwankung seit 2018 | größter Rückgang seit 2018 | ganze Reihe | Erholung |
|---|---|---|---|---|---|
| **0 Ruhig** | Geldmarkt · kurze Anleihen (1 bis 3 Jahre), USA | 1 % · 2 % | −1 % · −7 % | dito | Ertrag fast nur aus Zinsen |
| | Anleihen breit · sehr lange Laufzeit | 5 % · 14 % | −23 % · **−53 %** | dito | noch nicht erholt |
| **1 Grundlage** | Aktien Welt breit · USA breit | 18 % · 18 % | −34 % · −34 % | −56 % · −56 % | 5 · 7 Jahre |
| | Gold | 16 % | −26 % | −46 % | 9 Jahre; zahlt nichts aus |
| **2 Erhöht** | Europa · Schwellenländer · Nasdaq-100 | 20 bis 22 % | −36 bis −42 % | −67 bis −83 % | 13 bis 18 Jahre |
| | Basiskonsum USA (Lebensmittel-ETF nur grob ähnlich) | 15 % | −25 % | −38 % | 7 Jahre |
| | Kupfer · Silber | 24 % · 32 % | −38 % · −52 % | −58 % · −76 % | 9 · 15 Jahre |
| **3 Hoch** | Goldminen (Kupferminen, Seltene Erden, Bioenergie, Agrar: Einschätzung, keine eigene Reihe) | 38 % | −51 % | −81 % | 14 Jahre |
| | Einzelaktien, Mitte aus 256 US-Werten | 31 % | −51 % | — | 52 % haben sich seit 2018 mindestens einmal halbiert |
| | Palantir (seit 09/2020); BW nach Einschätzung ähnlich riskant | 69 % | −85 % | — | schwankt wie Krypto |
| **4 Sehr hoch** | **Bitcoin** | 64 % | −81 % | −83 % | 3 Jahre |
| | Ethereum · BNB · XRP | 86 · 89 · 99 % | −94 · −80 · −85 % | — | 3 bis 4 Jahre |
| **5 Extrem** | Solana · Chainlink · Cardano · Dogecoin | 101 bis 126 % | −90 bis −96 % | — | drei der vier noch nicht erholt |
| | **übrige Altcoins**, Mitte aus 516, auch eingestellte | 116 % | **−98 %** | — | 97 % verloren irgendwann über 80 %; viele nie erholt |
| **Nicht zum Halten** | Erdgas | 56 % | −94 % | fast −100 % | verliert beim Weiterrollen der Terminkontrakte |
| | Absicherung (invers), Hebel | — | — | Totalverlust der Position möglich | nur kurz, nur nach Regel |

Reihen ab späterem Beginn: Solana und Palantir 2020, Chainlink und Dogecoin 2019. Die 256 Aktien sind die heutige Liste; gescheiterte Firmen fehlen, das wahre Risiko ist höher.

**Was das je Strategie und Betrag heißt** (Grundsatz E-315, Einschätzung, keine Anlageberatung):

| Stufe | Strategie | Betragshöhe | heute |
|---|---|---|---|
| 0 | parken, Reserve | beliebig | kein Teil des Systems |
| 1 | viele Jahre halten, Sparplan | höher möglich | **fehlt im System** |
| 2 und 3 | Beimischung | klein bis mittel, kein einzelner Wert groß | kein Signal trägt; Information zu dem, was du hast |
| 4, Bitcoin und Ethereum | Stufenkauf bis zum Boden (Spot Kern) | Topf 80/20, gestuft | festgelegt, E-316 bis E-319 |
| 5 | Solana im Kern, übrige nur mit Ausblick auf sehr große Anstiege (E-71) | klein; Verlust des ganzen Betrags einrechnen | Spot Alt, keine Regel trägt bisher |

**Stabil heißt nicht, dass es nicht fällt.** Auch die Grundlage hat sich 2008 halbiert. Sie hat sich bisher immer erholt, weil sie aus Tausenden Firmen besteht; eine Einzelaktie oder ein Coin kann dauerhaft wertlos werden. Dass Krypto mehr Potential hat, ist eine Einschätzung; die Tabelle zeigt nur das Risiko.

**Verhältnis zu „Kapitalerhalt vor Gewinn“:** Der Alarm bei 15 % Rückgang gilt für den **Gesamtbestand** und bleibt (Z-3). Auch ein Welt-ETF allein hätte ihn seit 2018 viermal ausgelöst. Ein Kursverlust allein löst aber keine Handlung aus (E-271), also läuft ein Sparplan weiter. Wer das nicht aushält, braucht einen Anteil in Stufe 0.

### §6.3 Wann ein Sparplan sinnvoll ist

Gleicher Betrag jeden Monat in breite Aktien, jeder mögliche Startmonat, **mit** Ausschüttungen, USD, ohne Kosten und Steuer (Kenneth French, bis 08/2026). Ältere Daten als ab 2018, deshalb nur Beschreibung:

| Dauer | USA seit 1926: im Plus | schlechtester Fall aus 100 | ohne USA seit 1990: im Plus | schlechtester | **nach Inflation** im Plus (USA seit 1960 · ohne USA) | schlechtester |
|---|---|---|---|---|---|---|
| 1 Jahr | 75 % | 52 | 69 % | 62 | — | — |
| 5 Jahre | 89 % | 31 | 86 % | 66 | — | — |
| 10 Jahre | 98 % | 71 | 96 % | 85 | **85 % · 89 %** | 55 · 75 |
| 15 Jahre | knapp 100 % | 95 | 100 % | 102 | 87 % · 98 % | 70 · 84 |
| 20 Jahre | 100 % | 134 | 100 % | 151 | 99 % · 100 % | 91 · 116 |

⚠️ Die Startmonate überlappen: bei 10 Jahren nur 10 getrennte Zeiträume in den USA und 3 außerhalb, bei 20 Jahren 5 und 1. Die USA sind im Rückblick der Gewinner; in Euro sieht es je nach Wechselkurs anders aus.

**Daraus fachlich:**
- **Sinnvoll:** breiter Aktien-ETF, besser 15 bis 20 Jahre als 10. Gold höchstens als kleiner Zusatz.
- **Nicht sinnvoll:** Themen-ETF und Einzelaktien (keine Gewähr, dass sie sich erholen), Erdgas, Absicherung.
- **Kein Signal:** Der Takt ist nie Signalgeber (Regel 1). Der Sparplan läuft bei Bitpanda durch, das System pausiert ihn nicht und schickt keine Raten-Mail. Bei Krypto gilt E-227/E-272: die Pause wird still mitgeführt, bis sie freigegeben ist.
- **Prüfung eines Signals** (Stufe 2 und 3): besser als Halten **derselben Klasse**. Der Vergleich mit dem Welt-ETF ist nur Auskunft, keine Prüfung (nie über Klassen hinweg, 2.172). Belegt ist Ertrag aus dem Halten, nicht aus dem Handeln (E-129).

**Die Lücke:** In der Watchlist stand bis zum 19.12. **kein breiter Aktien-ETF** (seit E-328: EUNL). Alle sechs ETF sind Branchen oder Themen. Im Wertpapierbereich von Bitpanda gibt es breite ETF vielfach (FTSE All-World, MSCI ACWI, MSCI World; Katalog 19.12.).

## §7 Deine Entscheidung — bekommt das System eine stabile Grundlage?

Was sinnvoll ist, steht oben; ob dafür Geld in eine neue Anlage fließt, entscheidest nur du.

| | Was du davon hast | Auswirkung |
|---|---|---|
| **G-a Welt-ETF (Empfehlung)** | Ein breiter Aktien-ETF mit Sparplan als Grundlage neben Krypto | Höchster Ertrag unter den eher sicheren Werten. In einer Krise kann er sich halbieren, die Erholung dauerte bis zu 5 bis 7 Jahre |
| **G-b Gemischt** | Welt-ETF plus ruhiger Teil (Geldmarkt oder kurze Anleihen), auf Wunsch etwas Gold | Kleinere Rückgänge, passt besser zu „Kapitalerhalt vor Gewinn“. Weniger Ertrag in guten Jahren |
| **G-c Keine Grundlage** | Es bleibt bei den heutigen 17 Werten, du hältst sie wie bisher | Kein neues Geld gebunden. Der Teil, für den Ertrag aus dem Halten belegt ist, fehlt |

**Empfehlung G-a, weil** du bei den sicheren Werten Ertrag willst und ein ruhiger Teil später jederzeit dazukommen kann. **Dagegen spricht** der Rückgang: wer ihn nicht aushält und im Tief verkauft, ist mit G-b besser bedient.

✔ **Entschieden (E-322, 19.12.): G-a Welt-ETF.**

✔ **Läuft schon (E-329, 19.12.):** Nutzer: *„Hinweis zu MSCI World - ja ist bereits ein Sparplan.“* Der Welt-ETF ist EUNL (MSCI World), seit E-328 in der Watchlist. Damit ist die Grundlage da; offen ist nur noch die Anzeige im System (P3). Das System meldet dafür keine Raten und keine Signale.

Produkt, Rate und Anteil legst du selbst fest. Ein Sparplan braucht kein Signal, du könntest ihn also bei Bitpanda unabhängig vom System führen; im System erscheint der Wert erst mit dem gebündelten Notebook-Paket. **Keine Anlageberatung.**

## §8 Was nicht gewählt ist

Der Wechsel zwischen Krypto und Gold nach dem Krypto-Zyklus ist keine Option: vier Zyklen sind nie ein Befund. Die Trendbremse (E-320, E-b) bleibt ein möglicher Kandidat für „Risiko quer“. Am Betrieb ändert sich nichts.

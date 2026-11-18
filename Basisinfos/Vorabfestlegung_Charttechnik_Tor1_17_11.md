# Vorabfestlegung Charttechnik Tor 1 — Marken, runde Zahlen, Trendfolge (17.11.2026)

> Zurück zum laufenden Plan: [`Gesamtplan.md`](Gesamtplan.md) · Grundlage: [`Voranalyse_Charttechnik_Marken_Trendfolge_17_11.md`](Voranalyse_Charttechnik_Marken_Trendfolge_17_11.md) §4 ·
> Öffnung: **E-179** (Nutzer 17.11.: *„a) Tor 1 jetzt“*)

**Festgelegt, BEVOR eine Zahl der Messung angesehen wird.** Bekannt sind nur die Forschung (Voranalyse §1) und unsere alten
Messungen (Voranalyse §2). Diese Datei ist **zur Freigabe**: gerechnet wird erst nach deinem Ja, und nur nach bestandenem Selbsttest.

✔ **Freigegeben 18.11.2026** (Nutzer: *„Ja, freigeben“*). Werkzeug `Rechenkern_02_10/charttechnik_tor1.py`; Umsetzungsdetails, die hier
nicht ausgeschrieben sind, stehen vor dem ersten Blick im Kopf des Werkzeugs (u. a.: ein Ereignis zählt nur mit vollem Fenster H im Abschnitt).

## 1. Was Tor 1 beantwortet — und was nicht

| | Frage | Hypothese (EINE je Art) |
|---|---|---|
| **M-A1** | Drehen Kurse an **Swing-Marken** öfter als an erfundenen Marken? | ja → einseitig oben (Osler 2000) |
| **M-A2** | Drehen Kurse an **runden Zahlen** anders als an erfundenen Marken? | **zweiseitig** — die Forschung ist für Krypto uneins (Urquhart 2017: Häufung ohne Ertragsmuster; Fonseca: Fortsetzung nach dem Kreuzen) |
| **M-C** | Sagt die **eigene 14-Tage-Richtung** eines Assets seine nächsten 7 Tage **gegen die Drift** voraus? | ja → einseitig oben (Liu/Tsyvinski 2021) |

- Tor 1 prüft den **Mechanismus** auf der Messbasis, **nicht** unsere REGEL0-Einstiege. Das ist Tor 2 (M-B), nur für eine Markenart,
  die in Tor 1 trägt, mit eigener Vorabfestlegung.
- Am Betrieb ändert ein Ergebnis **nichts** (E-140: Signale erst nach der ganzen Kette). Die Ergebnisse gehen als **W-IX** (Marken)
  und **W-X** (Trendfolge) in den Scheideweg.
- R-R11 greift nicht: Keine der drei Fragen wurde in dieser Form gemessen (Voranalyse §2). Die alten Zahlen (Kap. 108: +4,8 Pp)
  werden **nicht** als Erwartung benutzt.

## 2. Daten — die drei offenen Punkte aus Voranalyse §4, entschieden nach den stehenden Regeln

| Punkt | Festlegung | Begründung |
|---|---|---|
| **Grundgesamtheit** | **Messbasis** `data/messdaten.db` am Desktop, `price_history_ohlc`, **Tageskerzen**, Klasse Krypto, **mit den eingestellten Werten**; nur lesend (`mode=ro`). Lader `simuliere_bremse._reihen_roh(db, "krypto", klassen_aus_db(db))`, derselbe wie `messe_h_neu.py`. Geprüft 17.11.: **538** Reihen, jede ≥ 403 Kerzen; 174 eingestellt, davon **149** mit Kerzen ab 2023. Die Stundendatei `stundenkurse_alle.db` wird in Tor 1 **nicht** benutzt | Regel *Grundgesamtheit* Nr. 4: eingestellte Werte gehören dazu. Die Stundendatei hat keine eingestellten Werte und trägt die Marke `_nur_bewertung`. Das ist **keine Wahl**, sondern die Regel |
| **Peg-Werte** | Die **15** Werte mit gebundenem Kurs (USDC, TUSD, USDP, FDUSD, USD1, XUSD, BUSD, PAX, SUSD, EUR, EURI, AEUR, GBP, AUD, PAXG) stehen **nicht** in der Hauptmenge. Die Rechnung **mit** ihnen läuft als Auskunft mit, und beide Zahlen werden nebeneinander ausgewiesen | Ihr Kurs ist an einen Bezugswert gebunden. An jeder Marke entsteht eine **mechanische** Umkehr, ohne dass der Markt dort etwas entscheidet. Die Änderung der Menge ist begründet und wird **gemessen**, nicht still gemacht (Regel *Grundgesamtheit* Nr. 1 und 2) |
| **Lücken** | Die Reihen werden an **jeder** Kalenderlücke > 1 Tag in Abschnitte getrennt. Kein Fenster (ATR, Swings, i−14, i+7, σ 60, H = 10) läuft über eine Lücke; ein Abschnitt beginnt ohne Geschichte. Betroffen ab 10/2022: FTT 311 T, USDC/TUSD/USDP 166 T, CVC 154 T, KEY 28, VIDT 9, STRAX 8, BNX 6, QUICK 4, AEUR 3. LUNA (alt/neu) wird an der Lücke 13.→31.05.2022 getrennt | Die Index-Rechnung würde sonst über Monate springen. Bei LUNA verbände sie zwei verschiedene Assets |
| **Runde Zahlen** | Raster **g = 5 · 10^(k−1)**, k = ⌊log₁₀ Schluss Vortag⌋. Beispiele: BTC 43.500 → 40.000 / 45.000 · ETH 2.300 → 2.000 / 2.500 · SOL 145 → 100 / 150 · 0,082 → 0,080 / 0,085. Der Rasterschritt liegt damit zwischen 5 % und 50 % des Kurses; die Ereignisse werden je Schrittklasse ausgewiesen | Das sind die Zahlen, die man „rund“ nennt (Osler 2003: die stärksten Häufungen bei 00 und 50). Feiner (10^(k−1)) nur als **Auskunft**, nicht in der Familie |
| **Swing-Marken: Form** | die **Produktionsform** `agent/lagebeschreibung.niveaus_werte`: Fraktal 5 Kerzen (`FENSTER_SWING = 2`), Cluster 0,3 ATR, Totzone 0,5 ATR, dann die **nächste** Marke je Seite — **ohne** Mindestzahl an Berührungen und **ohne** Gefegt-Filter. Berechnet über `messe_marken._niveaus_schnell` (Gleichheit mit der Produktion in Kap. 104/108 belegt). **Auskunft** ohne Urteil: dieselben Ereignisse nur an Marken mit ≥ 2 Berührungen | Methodik 2.74: **eine** Einstellung vorab. Gewählt ist die Form, die der Betrieb zeigt (Mail, Chart) — nur sie ließe sich in Tor 2 übertragen. „≥ 2 Berührungen“ (`messe_marken.MIN_BERUEHRUNGEN`) und „gefegt“ (Merkmal E3, Kap. 112) waren nie Produktion |
| **ATR** | einfaches 14-T-Mittel der True Range aus `_reihen_roh` (nicht Wilder). Benutzt wird stets der Wert **bis einschließlich i−1** | so liefert sie der Lader |

- **Urteilszeitraum:** Ereignisse und Signale **2023-01-01 bis Datenende** (20.09.2026) (Messfokus-Regel). Für Marken, ATR und
  14-T-Richtung wird die Geschichte davor benutzt (im selben Abschnitt). 2019–2022 nur als **Epochen-Auskunft**.
- **Vorgriffsfreiheit:** Marken, ATR, Raster und Signal kommen **nur aus Daten bis zum Schluss des Vortags**. Die Marken für Tag i
  entstehen als `_niveaus_schnell(sp, c, h, l, i−1, atr_{i−1})`. Intern wird damit `c[:i]` geschnitten, und die Swings reichen nur bis
  i−1. Der Haken `_gefegt` (Kap. 112.1) ist damit erledigt. Das wird geprüft (§6).
- **Ausgewiesen, nur als Auskunft:** Kern (BTC/ETH/SOL) und übrige; Epochen 2023 / 2024 / 2025–26 (je ≈ 12–17 Blöcke, also **unter**
  dem Mindestmaß — **kein Befund je Epoche**, und kein gleiches Ergebnis erwartet).

## 3. M-A1 und M-A2 — Ereignisstudie an Marken

| | Festlegung |
|---|---|
| **Marke am Tag i** | **Unterstützung** = nächste Marke **unter** dem Schluss von i−1, **Widerstand** = nächste **darüber**, je mit Abstand ≥ 0,5 ATR (Totzone). Nur die **nächste** je Seite. **Abstand** d = |Schluss_{i−1} − L| / ATR_{i−1} |
| **Ereignis** | Unterstützung: Tief_i ≤ L · Widerstand: Hoch_i ≥ L. **Sperre:** nach einem Ereignis je Asset, Art und Seite kein neues bis **einschließlich** des Tags, an dem sein Ausgang feststeht (höchstens H Tage) |
| **Ausgang** (auf **Schlusskursen**, ab Tag i einschließlich) | Unterstützung: **Umkehr**, sobald Schluss ≥ L + 1 ATR · **Bruch**, sobald Schluss ≤ L − 1 ATR · was zuerst kommt, binnen **H = 10 Tagen**, sonst **offen**. Widerstand spiegelbildlich. ATR = Wert von i−1 |
| **Zielgröße** | u = 1 bei Umkehr, sonst 0 (Bruch **und** offen). Auskunft: Anteil Bruch, Anteil offen |
| **Künstliche Marken (Nullwelt)** | je Asset-Tag und Seite, an dem eine echte Marke existiert: **L′ = Schluss_{i−1} ∓ d′ · ATR_{i−1}**, d′ gezogen aus den **echten Abständen** derselben Art und Seite im selben Asset und Kalenderjahr. Verworfen, wenn L′ näher als 0,3 ATR an einer echten Marke derselben Art liegt (höchstens 10 Versuche, danach entfällt sie). Gezogen wird **jeden Tag neu**, unabhängig. Gleiche Ereignis-, Sperr- und Ausgangsregel. **R = 40 Ziehungen** (Messstandard `NULL_ZIEHUNGEN`), die Umkehrquote der künstlichen Marken ist ihr Mittel |
| **Statistik** | Δ = Umkehrquote echt − Umkehrquote künstlich, **innerhalb der Abstandsklassen** d = 0,5–1 / 1–1,5 / 1,5–2,5 / > 2,5 ATR berechnet und mit dem Anteil der **echten** Ereignisse je Klasse gewichtet. Je Ereignis gleich gewichtet (gepoolt). Auskunft: je **Tag** gleich gewichtet (Ballung an Crash-Tagen) und je 30-T-Block |
| **Warum Abstandsklassen** (Gegenprüfung 17.11.) | Die echte Marke ist die **nächste** — eine verschobene künstliche läge im Mittel weiter weg, und eine weitere Marke zu berühren heißt einen größeren Tagesrutsch. Wegen der kurzfristigen Gegenbewegung hinge die Umkehrquote dann am Abstand, nicht an der Marke. Ziehung aus den echten Abständen **und** Klassen schließen das doppelt aus |
| **Band, p-Wert** | Block-Bootstrap über **30-T-Kalenderblöcke** (messnorm: max(15, 3 · H)), echt und künstlich **gepaart** je Block gezogen, 1.000 Ziehungen, feste Saat. M-A1 einseitig: p = (1 + #{Δ* ≤ 0}) / (1 + 1.000). M-A2 zweiseitig: das Doppelte des kleineren Endes. `messnorm.pruefe_block` auf der Tagesreihe von Δ mit Abstand 30 (Autokorrelation ≤ 0,15) |
| **Mindestmaß** | ≥ 20 Blöcke mit Ereignis **und** ≥ 300 echte Ereignisse, sonst KEIN BEFUND (erwartet ≈ 45 Blöcke) |

## 4. M-C — Trendfolge (Time-Series-Momentum)

| | Festlegung |
|---|---|
| **Signal** am Schluss von Tag i | s = Vorzeichen von ln(Schluss_i / Schluss_{i−14}) → **+** oder **−** (0 entfällt) |
| **Zielgröße** | z = ln(Schluss_{i+7} / Schluss_i) / σ (σ = Std. der Tageslog-Erträge des Assets über 60 Tage **bis i**) **minus das Tagesmittel** dieser Größe über alle Assets mit Zielwert an Tag i (**gegen die Drift**, M0-Regel). Auskunft: dasselbe roh in Pp und **absolut** (ohne Drift-Abzug = Markt-Timing, E-170 F-B) |
| **Statistik** (Tagesklammer) | je Tag D_i = Mittel(z \| +) − Mittel(z \| −), nur Tage mit ≥ 5 Assets je Gruppe; S = Mittel über die Tage. Auskunft: gepoolt je Asset-Tag. Kern (3 Assets) nur gepoolt als Auskunft — die Regel „≥ 5 je Gruppe“ ist dort nicht erfüllbar |
| **Was das ist** | Wegen des Abzugs der Drift ist D_i eine **Teilung des Querschnitts nach dem eigenen Vorzeichen** — verwandt mit `momentum_kurz` (09.09., Querschnitts-**Rang**, H20, „widerspricht sich über die Mengen“), aber eine andere Frage: das eigene Vorzeichen, nicht der Rang, über 7 statt 20 Tage. R-R11 greift nicht |
| **Nullwelt** (Huang-Prüfung) | **Asset-Kreisbahn:** das Signal jedes Assets wird **innerhalb seines Abschnitts im Urteilszeitraum** zyklisch um **k Tage** verschoben, gleiches k für alle, **k = 60 … 379** (320 Bahnen). Für Abschnitte kürzer als 400 Tage gilt k mod Länge. Betroffen: 15 Reihen, darunter MFT 3, BEAM 26, AION 58 und AUTO 108 Tage; ausgewiesen wird ihr Anteil an den Asset-Tagen. So behält jedes Asset seinen Anteil an +-Tagen **im Urteilszeitraum** — ein Asset, das nur „im Schnitt besser“ ist, zählt nicht als Trendfolge (Huang 2020; Regel 3) |
| **Untergrenze k = 60** | geprüft, nicht angenommen: die mittlere Autokorrelation des Signals bei Abstand 60 muss ≤ 0,15 sein; sonst wird die Untergrenze verdoppelt und das ausgewiesen. ⚠️ Die Bahnen k = 60…379 sind verzögerte Renditen über 2–12 Monate — **genau** der Horizont von klassischem TSMOM bzw. Umkehr. Das Profil S_k über k wird deshalb als Auskunft gezeigt |
| **p-Wert, Nullpunkt** | p = (1 + #{S_k ≥ S}) / (1 + 320) (einseitig oben). Nullpunkt = Mittel der Bahnen. Band für die Größe: Block-Bootstrap über **21-T-Blöcke** (max(15, 3 · 7)), 1.000 Ziehungen. `messnorm.pruefe_block` auf D_i mit Abstand 21 |
| **Mindestmaß** | ≥ 20 Blöcke, sonst KEIN BEFUND (erwartet ≈ 64) |

## 5. Mehrfachtest und Lesart — vorab

**Holm über die drei p-Werte** (M-A1, M-A2, M-C), α = 0,05: der kleinste gegen 0,05/3, der zweite gegen 0,05/2, der dritte gegen 0,05.
Gemischt ein- und zweiseitige p-Werte sind für Holm zulässig.

| Befund (Lesart Scheideweg §3.1) | Bedingung |
|---|---|
| **trägt** | Holm-signifikant in der Richtung der Hypothese **und** die Untergrenze des Bandes (M-A: 1.000 Block-Ziehungen; M-C: 21-T-Band) liegt über dem Nullpunkt **und** der zweite Weg (§6) bestätigt die Zahl **und** die Auskunftsgewichtung (je Tag bzw. gepoolt) hat dasselbe Vorzeichen **und** die Menge mit Peg-Werten hat dasselbe Vorzeichen. Geltungsbereich (Kern/übrige, Epochen) wird ausgewiesen, ist aber keine Bedingung |
| **verkehrt** | M-A1 / M-C: das **andere Ende** wäre Holm-signifikant → Ursachenanalyse wie Fall 4 |
| **roh auffällig** | p < 0,05 ohne Korrektur, aber nicht nach Holm → nur Auskunft, kein Tor 2 |
| **trägt nicht** | sonst — **mit** der Auflösung aus dem Selbsttest: „ausgeschlossen ab …“ |
| **KEIN BEFUND** | Mindestmaß verfehlt, oder `pruefe_block` meldet einen zu kurzen Block, der sich mit dem doppelten Block nicht behebt |

**Folgen, vorab:**
- M-A1 oder M-A2 **trägt** → Vorabfestlegung **Tor 2** (M-B: diese Markenart an den REGEL0-Einstiegen gegen die Drift) wird dir vorgelegt.
- M-C **trägt** → Baustein für W-X. Eine Nutzung (Spot-Führung oder Gewicht an REGEL0) braucht eine **eigene** Vorab-Messung auf
  der jeweiligen Menge. Ein 7-T-Horizont passt fachlich nicht zum 24-h-Hebel (Voranalyse §5).
- Nichts trägt → W-IX/W-X entfallen als Signalweg. Marken und runde Zahlen bleiben als **Fakt** in Mail und Statusseite möglich
  (Regel 4: ein Fakt ist kein Signal).
- Die Messung läuft **genau einmal** (wie Messung B5). Kein Nachjustieren von x, H, Raster, Form oder Zeitraum nach dem ersten Blick.

## 6. Vor dem ersten Blick — Selbsttest und zweiter Weg

| | Selbsttest | Soll |
|---|---|---|
| **M-A synthetische Welten** (die wichtigste Probe) | Pfade aus einem **stationären Block-Bootstrap** der täglichen OHLC-Relativwerte je Asset (mittlere Blocklänge 20 T). Darauf entstehen Marken nach der **Produktionsregel**, können aber nicht wirken. Ganze Messung inkl. künstlicher Marken. 200 Welten zu je 60 zufälligen Assets (Laufzeit wird im Bau gemessen; wird sie unbezahlbar, weniger Welten — ausgewiesen) | mittleres Δ innerhalb ± der halben Auflösung **und** Fehlalarm ≤ 6,5 % je Seite. Diese Probe zeigt eine Verzerrung der Nullwelt (Abstand, Gegenbewegung), die die nächste nicht zeigen kann |
| **M-A Generator-Nullwelten** | „echte“ Marken durch **eine** künstliche Ziehung ersetzt, gegen R = 40 weitere getestet — **1.000** Welten aus einem Vorrat künstlicher Sätze | Fehlalarm ≤ 5 % je Seite (Toleranz 6,5 %). Eicht nur den Bootstrap |
| **M-A Pflanzung** | an den Ereignissen der Ersatzmarken u = 0 mit Wahrscheinlichkeit q auf 1 gesetzt, q = 1 / 2 / 4 / 8 Pp (die Wirkung ist effektiv q · (1 − Grundquote), so ausgewiesen) | Auflösung = kleinste Stufe mit Fundquote ≥ 80 % **beim Holm-Niveau 0,05/3** |
| **M-C Nullwelten** | Signal durch ein um zufälliges k₀ ∈ [60, 379] verschobenes ersetzt, gegen seine eigene Bahn getestet — **1.000** Welten | Fehlalarm ≤ 5 % (Toleranz 6,5 %) |
| **M-C Asset-Vorurteil** | 20 % der Assets **immer** +, **und** auf deren z ein festes Asset-Mittel m gepflanzt (m = 0,05 σ) | **bestanden/nicht bestanden**: Fehlalarm ≤ 6,5 % — die Kreisbahn darf ein Asset-Vorurteil nicht als Trendfolge ausgeben |
| **M-C Pflanzung** | z + s an den +-Tagen, s = 0,01 / 0,02 / 0,05 / 0,10 / 0,20 σ | Auflösung beim Holm-Niveau 0,05/3 |

- **Fehlalarm über 6,5 %** oder eine Verzerrung in den synthetischen Welten → die Anlage ist nicht freigegeben. Sie wird umgebaut und
  neu vorgelegt, **bevor** die echte Zahl angesehen wird.
- **Vorgriffsprobe:** für 20 zufällige Ereignisse wird die Marke neu aus einer **auf i−1 gekürzten** Reihe berechnet. Sie muss gleich
  sein. Ebenso für das Signal und σ in M-C.
- **Zweiter Weg:** eine unabhängige, schleifenbasierte Rechnung auf 30 zufälligen Assets, die die Marken mit **`LB.niveaus_werte`
  auf gekürzten Arrays** bestimmt (nicht mit `_niveaus_schnell`), muss dieselben Ereignisse, Ausgänge und Tageswerte liefern
  (Abweichung 0 bzw. < 1e-9). Danach rechnet ein Prüfer ohne Beteiligung am Bau nach.

## 7. Werkzeug, Ablage, Aufwand

- Werkzeug `Basisinfos/Rechenkern_02_10/charttechnik_tor1.py` mit `--selbsttest` (beliebig oft) und `--messung` (genau einmal) →
  `charttechnik_tor1_selbsttest.txt`, `charttechnik_tor1.txt`. Zwischenablage `data/_charttechnik/` (nicht versioniert).
- Nur lesend auf der Messbasis. Kein Netz, keine LLM-Aufrufe, keine Kosten. Am Notebook läuft nichts.
- Laufzeit: ≈ 516.000 Asset-Tage ab 2023. Die echten Marken allein ≈ 30–45 min (`messe_marken` brauchte für 347 Reihen ≈ 30 min);
  die Markenlisten werden auf ± 3 ATR um den Kurs begrenzt (ändert keine nächste Marke). Die synthetischen Welten brauchen Stunden
  und laufen im Hintergrund.
- Aufwand: Bau ≈ 1 Tag, Selbsttest ≈ 0,5–1 Tag Rechenzeit, Messung ≈ 1 h, Gegenprüfung ≈ 0,5 Tag → **≈ 2,5–3 Tage**.

## 8. Vorher gelaufen: das Altwerkzeug `pruefe_ohne_widerstand.py` (Voranalyse §4)

**Gelaufen 17.11.2026.** Die Zwischendatei vom 30.08. gab es nicht mehr. Ich habe sie mit dem ursprünglichen Erzeuger
`messe_h_neu.py` neu gebaut, nur lesend auf der Messbasis, beide Werkzeuge **unverändert**. Wrapper und Ausgaben liegen in
`data/_charttechnik/` (`lauf_altwerkzeug.py`, `messe_h_neu_lauf.txt`, `pruefe_ohne_widerstand_lauf.txt`).

⚠️ **Nicht bitgleich zum August:** Die Messbasis hat seit 20.09. die eingestellten Werte, jetzt sind es **538** Reihen statt 523.
Ergebnis: 636.076 Anker (2018-05 bis 2026-08), davon 13.333 ohne Widerstand (2,1 %). Im August waren es 13.221 gegen 607.458.
Roh liegt der Abstand bei +0,17 R (August +0,19 R). Altbestand: Die Zielgröße ist R mit Stop/CRV-Geometrie, nicht die heutige Norm.

| Vorab-Frage (30.08.) | Ergebnis 17.11. |
|---|---|
| **V1** innerhalb der ATR-Fünftel | **fällt**: „ohne Widerstand“ häuft sich im volatilsten Fünftel (6,2 % gegen 0,6–1,9 %). Innerhalb der Fünftel 1× + nicht trennbar, 2× **umgekehrt**, 2× nicht trennbar |
| **V2** gegen Anker desselben Tags | Bewegung +0,13 R, trägt · Ziel vor Stop −0,004, nicht trennbar |
| **V3** Zeit | je Block **umgekehrt** (−0,25 R, 5 von 19 Blöcken positiv); 2018–2023 umgekehrt, 2024–26 nicht trennbar |
| **V4** Kontrollen | ⚠️ Der „Nulldatensatz“ der Positivkontrolle zeigt selbst +0,13 R. Die Kontrolle ist also **nicht sauber** gebaut, ihre Fundquote sagt nichts |

**Lesart nach der Vorabregel des Werkzeugs:** *„Volatilität — fällt in V1“*. Der Vorteil „kein Widerstand oberhalb“ ist **kein
Befund**, sondern die Zusammensetzung nach Volatilität. Je Zeitblock gerechnet kehrt er sich sogar um. Auch `messe_h_neu.py` selbst
erfüllt sein eigenes „trägt“ nicht: Der Raum nach oben in ATR hat in den Volatilitäts-Dritteln wechselnde Vorzeichen
(−0,036 / +0,014 / +0,007 R), nach seiner Regel ist er ein **Mitläufer**.

**Was das für Tor 1 heißt:**
- Es bestätigt die Lehre aus der Forschung: Marken **als Ertragsmerkmal** sind schwach, und Volatilität täuscht leicht einen Vorteil vor.
- Genau deshalb vergleicht M-A echte mit **künstlichen** Marken auf **demselben Asset-Tag** und misst in **ATR**. So geht die
  Volatilität in beide Arme gleich ein.
- R-R11 ist nicht berührt: Das Altwerkzeug stellt eine andere Frage (Ertrag nach Lage der Marke, nicht Umkehr an der Marke).

## 9. Gegenprüfung (17.11.2026, unabhängig, nur lesend)

Ein Prüfer ohne Beteiligung am Entwurf hat Code, Daten und Methodik geprüft. Ich habe jeden Muss-Punkt an der Quelle nachgesehen:
Code-Stellen gelesen, Lücken, Abschnittslängen und Peg-Werte selbst per SQL (`mode=ro`) gezählt. Alle stimmen; eingearbeitet in §2–§7.

| Muss-Punkt des Prüfers | eingearbeitet |
|---|---|
| Nullwelt M-A über den Abstand verzerrt (künstliche Marke im Mittel weiter weg als die nächste echte) | Abstand aus den echten Abständen gezogen **und** Δ in Abstandsklassen (§3) |
| Selbsttest M-A zirkulär (Vergleichsmarken aus demselben Generator) | synthetische Welten mit Produktionsmarken ohne Wirkung als wichtigste Probe (§6) |
| „jede Reihe ≥ 400 Tage“ gilt nicht im Urteilszeitraum (15 Reihen kürzer) | Kreisbahn innerhalb des Abschnitts, k mod Länge, ausgewiesen (§4) |
| Datumslücken (FTT, USDC/TUSD/USDP, CVC …; LUNA alt/neu) | Trennung an jeder Lücke > 1 Tag (§2) |
| Sachfehler: „≥ 2 Berührungen, nicht gefegt“ sind keine Produktionswerte | richtiggestellt; Produktionsform gewählt und begründet, ≥ 2 nur Auskunft (§2) |

Übernommen aus „sollte“: 1.000 Welten, R = 40, Asset-Vorurteil mit gepflanztem Asset-Mittel als bestanden/nicht bestanden,
`pruefe_block` auf den Tagesreihen, Band als Bedingung für „trägt“, M-A je Tag ausgewiesen, Epochen ausdrücklich nur Auskunft,
Soll 149 eingestellte Reihen ab 2023, zweiter Weg über `LB.niveaus_werte`, Peg-Werte (getrennt ausgewiesen), Auflösung beim
Holm-Niveau, Profil S_k. Aus „kann“: ATR benannt, Beispiel 0,082, p mit (1 + #), Sperre genau, gepaarter Bootstrap, Aufwand neu
geschätzt (≈ 2,5–3 Tage statt „Minuten“).

## 10. Selbsttest 18.11.2026 — NICHT BESTANDEN, Ursachen gemessen (keine echte Zahl gerechnet)

Werkzeug `charttechnik_tor1.py` gebaut. Gerechnet wurde **kein** Δ echt gegen künstlich und **kein** unverschobenes M-C-Signal.

| Probe | Ergebnis | Ursache / Folge |
|---|---|---|
| Zweiter Weg M-A (30 Assets) | zuerst 3 von 30 ungleich (je 1–2 Ereignisse) | ATR über Summendifferenz kippte Kursraster-Grenzfälle (Abstand genau 1,0 ATR, Ausgang genau L−A, Markenbündelung). **Behoben:** ATR in derselben Rechenfolge wie `_atr` (1.230 Stellen bitgleich). Danach **8.287 Ereignisse gleich**, Gegenprüfung auf 33 weiteren Assets (inkl. BTC/ETH/SOL) **10.642 gleich** |
| Zweiter Weg M-C | 20 Zeilen gleich, Tageswerte pandas 8,9e-16 | — |
| Selbsttest M-A (Generator, Pflanzung) | Fehlalarm 3,0/4,8 % bzw. 3,6 %, Auflösung ≤ 0,56 / 0,53 Pp | bestanden — prüft aber nur die Zählung, nicht die Nullwelt |
| **Synthetische Welten M-A** (200 × 60, ohne echte Marken) | Swing Δ **+0,52 Pp**, Fehlalarm oben **31 %**; rund Δ **−0,92 Pp**, zweiseitig **46 %** | Der Vergleich echte gegen künstliche Marke im gleichen Abstand hat einen **eingebauten Versatz**. Die Bootstrap-Streuung stimmt (0,43 gegen 0,43 Pp über die Welten) — falsch ist nur der Nullpunkt |
| Selbsttest M-C, Kreisbahn | Fehlalarm 9,3 % (Soll ≤ 6,5 %) | Die Verschiebungen hängen über ~20 k zusammen: nur **~16 unabhängige** Nullwelten — damit ist keine Kalibrierung auf 5 % nachweisbar |
| **Synthetische Welten M-C** (200, Vorzeichen zufällig, Beträge/Drift echt) | Abstand zur Kreisbahn **+0,0116 σ**; Fehlalarm Rang (vorab) **21 %**, Blockbootstrap 11 %, t-Intervall 20 % | **Drift**: ohne Drift −0,0004 ± 0,0038, mit Drift +0,0163 ± 0,0042 (je 40 Welten). Drift der Assets im Zusammenspiel mit den Volatilitätsphasen erzeugt scheinbare Trendfolge (Einwand Huang u. a.; nach Regel 3 ein Asset-Vorurteil) |

**Korrektur um den Versatz aus den synthetischen Welten** (Leave-one-out, nachgerechnet aus den gesicherten Rohdaten):
M-A1 Fehlalarm oben 3,5 % (Holm-Niveau 1,5 %), M-A2 5,5 / 6,5 % je Seite (Holm 2,0 / 2,0 %), M-C 7,0 % (Holm 2,0 %),
Asset-Vorurteil 0,5 %; M-C Fundquote beim Holm-Niveau 0,02 σ 10 %, 0,05 σ 34 %, 0,10 σ 91 %.

➤ Das ist eine **Änderung der Vorabfestlegung** (Nullpunkt aus synthetischen Welten statt künstlicher Marke bzw. Kreisbahn) und
geht vor jeder Messung zur Entscheidung an den Nutzer. Offen vor der Messung: ob der M-A-Versatz vom Generator abhängt
(Block-Bootstrap mit mittlerem Block 20 T kann echte Markenwirkung in die Nullwelt tragen) — Gegenprobe mit einem zweiten
Generator (Spiegelwelten: Tagesrichtung zufällig, Beträge echt).

Ablage: `data/_charttechnik/` (`synthetisch_roh.pkl`, `mc_synthetisch_roh.pkl`, `mc_D_verschoben_60_758.npy`, Lauf-Logs),
Ausgaben `charttechnik_tor1_pruefung.txt`, `_synthetisch.txt`, `_mc_synthetisch.txt`.

**Entschieden 18.11. (E-180, Nutzer: *„a) Ja, mit Gegenprobe“*):** Nullpunkt aus synthetischen Welten, zweiter Generator als Gegenprobe; gerechnet mit beiden Versätzen, „trägt“ nur unter beiden; bei Abweichung > halbe Auflösung oder Fehlalarm > 6,5 % im zweiten Generator keine Messung, neu vorlegen.

## 11. Gegenprobe und unabhängige Prüfung 18.11.2026 (nach E-180) — keine echte Zahl gerechnet

**Gegenprobe M-A (Spiegelwelten, 200 × 60, dieselben Assets je Welt wie im Block-Bootstrap):**

| | Versatz Block | Versatz Spiegel | Abweichung | Grenze E-180 |
|---|---|---|---|---|
| M-A1 Swing | +0,52 Pp | +0,35 Pp | 0,17 Pp | 0,28 Pp ✔ |
| M-A2 rund | −0,92 Pp | −0,66 Pp | 0,26 Pp | 0,28 Pp ✔ (knapp) |

Fehlalarm der **vollen Messregel** (p gegen jeden der beiden Versätze, das größere zählt), in den Welten jedes Generators
(Versatz der eigenen Art Leave-one-out): M-A1 oben 4,0 / 2,0 %, M-A2 zweiseitig 4,5 / 5,0 %, auf dem Holm-Niveau 1,0–2,0 %
→ **hält**. Gegen nur einen Versatz läge M-A2 zweiseitig bei 6,0–7,0 % (Block) bzw. 7,5–9,5 % (Spiegel) — erst die Regel
„beide“ macht den Test sauber. Selbsttest M-A auf dem korrigierten Bau: Fehlalarm 2,0/4,0 % bzw. 3,4 %, Auflösung ≤ 0,55 / 0,53 Pp.

**Gegenprobe M-C (Marktverlauf echt):** Versatz +0,0351 σ gegen +0,0116 σ (Abweichung 0,024 < 0,04). p jetzt als **exakter Rang**
unter den 200 Welten (Normal-Näherung gab 7,0 / 7,5 % Fehlalarm; Rang 5,0 %, Holm 1,5 %).

**Unabhängige Prüfung** (Agent, nur lesend, keine echte Zahl) — 4 MUSS, alle an der Quelle nachgerechnet:

| # | Befund | Gegenprüfung |
|---|---|---|
| **M1** | **Synthetische M-C-Welten nicht treu:** an den VERSCHOBENEN Bahnen echt S_k-Mittel **+0,002**, Streuung über k 0,035, 21-T-SE 0,028 — synthetisch **+0,046 … +0,053**, 0,017–0,025, 0,020–0,023 (je 2 Welten, beide Generatoren). Die feste Drift je Abschnitt (`emit`) wirkt ~20-mal stärker als echt; der unabhängige Vorzeichenwechsel des Asset-Rests zerstört den Gleichlauf (Sektoren) und macht die Welten zu ruhig | **bestätigt** (eigene Rechnung). Folge: Versatz +0,0116/+0,0351 ist zum Teil Kunstprodukt des Generators, der Rang-p wäre zu klein → **M-C nicht messbar mit diesen Welten** |
| M2 | Holm für „verkehrt“ mit m = 2 statt 3 | bestätigt (Code) |
| M3 | Regel „doppelter Block“ aus §5 fehlt | bestätigt (Code) |
| M4 | Abbruchregel „Fehlalarm im zweiten Generator“ nicht im Code | bestätigt; nachgerechnet s. oben — mit der vollen Regel hält M-A |

SOLLTE (übernommen): Tage vor 2019 liefen bei `_mcs_init` als negative Indizes ans Arrayende (Tagesmittel ab Mai 2025 mit 2017/18
vermischt, ~4 %); Freigabeprüfung und Marke erst nach allem Laden; Richtungsgleichheit beider Generatoren bei M-A2; Auflösung M-C
nach der beschlossenen Rang-Regel. **BFUSD** (Stablecoin) steht nicht auf der Peg-Liste — Einordnungsfehler gegenüber §2.

## 12. Messung M-A 18.11.2026 (E-181) — beide TRAGEN NICHT

**Vor dem Lauf eingebaut** (Prüfer, zweimal; jeder Punkt nachgerechnet): M2 „verkehrt“ mit m = 3 (für M-A über Bonferroni
0,05/3), M3 doppelter Block, M4 Fehlalarm-Tor im Code (beide Seiten bei M-A1), Freigabe-Tor (Selbsttest, Prüfausgabe,
Zeitstempel jünger als der Bau), Marke erst nach allem Laden und atomar, Traceback in die Ausgabe. **Neu vom Prüfer (MUSS):** der
Je-Tag-Versatz hängt an der Weltgröße (60er-Welten +0,27 gegen 9 × 60 +0,49 Pp; der gepoolte nicht) → Je-Tag-Versatz aus Gruppen von
9 Welten. Peg-Liste um BFUSD und USDSOLD ergänzt (Anteil 0,08 / 0,03 % der Ereignisse; Wirkung auf den Versatz ≤ 0,015 Pp, unter
einem halben SE — die Welten blieben). Auflösung als Spanne: Selbsttest + Lücke der Versätze. Drei Probeläufe auf einer
synthetischen Vollwelt (alle Assets, Spiegelwelt): nichts trägt, zweiter Lauf verweigert, veraltete Freigabe abgelehnt, nichts am
echten Ort geschrieben. Gemessener Codestand gesichert (`data/_charttechnik/charttechnik_tor1_messstand_ma_18_11.py`, SHA-256 in
`messstand_ma_pruefsummen.txt`).

**Ergebnis** (`charttechnik_tor1.txt`, Hauptmenge 521 Assets, ab 2023):

| | Ereignisse | Δ roh | gegen Versatz block / spiegel | p block / spiegel | größeres p | Urteil |
|---|---|---|---|---|---|---|
| **M-A1** Swing (einseitig oben) | 102.056 | +0,50 Pp | −0,02 / +0,14 Pp | 0,53 / 0,21 | **0,53** | **TRÄGT NICHT** — ausgeschlossen ab 0,55–0,72 Pp |
| **M-A2** rund (zweiseitig) | 62.086 | −0,48 Pp | +0,44 / +0,19 Pp | 0,11 / 0,51 | **0,51** | **TRÄGT NICHT** — ausgeschlossen ab 0,53–0,79 Pp („mehr Umkehr“) |

- Echte Swing-Marken verhalten sich **wie Marken in Welten, in denen Marken nicht wirken können** (Δ +0,50 gegen Versatz +0,52 / +0,35).
- Gegenrichtung M-A1 p 0,79 → nicht verkehrt. Weder roh auffällig noch nahe der Schwelle.
- **Endgültig, nicht vorläufig:** beide p liegen über 0,05 — kein späterer Holm über drei kann sie signifikant machen.
- Auskunft (kein Befund): Kern −2,2 / −1,7 Pp (900 bzw. 350 Ereignisse, Versatz dort nicht belegt); Epochen wechseln das Vorzeichen;
  je Tag gleich gewichtet +0,32 / +0,14 bzw. +0,36 / +0,17 Pp; ≥ 2 Berührungen und 1 Berührung gleiche Umkehrquote (45,1 %).

**Gegenprüfung** (eigener Weg, `data/_charttechnik/gegenpruefung_messung_ma.txt`): Zählung direkt aus den Rohereignissen mit eigenen
Schleifen → Δ **bitgleich** (+0,495692 / −0,475144 Pp); eigener Block-Bootstrap mit fünf anderen Saaten: größeres p M-A1 0,53–0,55,
M-A2 0,44–0,49 (Werkzeug 0,53 / 0,51). Klassenquoten echt gegen künstlich liegen je Klasse innerhalb ±1,6 Pp.

**Folge (vorab §5):** M-A trägt nicht → **W-IX entfällt als Signalweg**; Marken und runde Zahlen bleiben als **Fakt** in Mail und
Statusseite möglich (Regel 4). Kein Tor 2. **M-C** (Trendfolge, W-X) ist **nicht gemessen** — offen bis ein treuer Generator die
Treueprobe besteht.

## 13. M-C mit treuem Generator — vorab festgelegt 18.11.2026 (E-181), vor dem ersten Lauf

Nutzer 18.11.: *„M-C-Generator bauen“*. Ersetzt für M-C die Welten aus §10/§11; die alten Rohdaten bleiben als Historie liegen.

**Generator.** Je Welt **ein** Vorzeichen ε_t = ±1 je Kalendertag, **für alle Assets gemeinsam** (statt unabhängig je Asset-Tag):

| | Bau | erhält | zerstört |
|---|---|---|---|
| **G-S** Spiegel | r′ = μ_a + ε_t · (r − μ_a) | Beträge und Volatilitätsfolge je Asset, Gleichlauf des Querschnitts an jedem Tag (Sektoren), Asset-Mittel μ_a | Abhängigkeit der Richtung von der Vergangenheit (Asset **und** Markt) |
| **G-M** Markt echt | r′ = m_t + η_a + ε_t · (e − η_a), e = r − m_t | dazu den echten Marktverlauf m_t (Tagesmittel über die Menge) | Abhängigkeit der Asset-Richtung von der Vergangenheit |

- μ_a bzw. η_a = Mittel **im Urteilszeitraum** (Tage ab 2023 des Abschnitts) — genau das Asset-Mittel, das die Kreisbahn (§4)
  als Asset-Vorurteil ausschließt. Bisher: Mittel über den **ganzen** Abschnitt ab Notierung, mit Vorzeichen des Rests je
  Asset-Tag unabhängig (Ursachen von §11 M1).
- Tage vor 2019 werden mit eigenem Versatz indiziert (Prüfer SOLLTE §11: negative Indizes).
- Statistik, Signal, σ, Zielgröße und Bahn **unverändert** (`mc_zeilen`, `mc_vorbereiten`, `mc_stat`, K = 60 … 379).

**Treueprobe — Freigabebedingung, vor jedem Versatz angesehen.** An den **verschobenen** Bahnen k = 60 … 379, echt und in jeder
Welt gleich gerechnet:

| | Größe | warum |
|---|---|---|
| **T1** | Mittel der S_k über k | Asset-Vorurteil der Welt (§11: echt +0,002, alt +0,046 … +0,053) |
| **T2** | Streuung der S_k über k | Unruhe über die Verschiebungen (echt 0,035, alt 0,017–0,025) |
| **T3** | Mittel über k des 21-T-Standardfehlers von D_k (Blockmittel über 21-T-Blöcke, Std / √Blöcke) | Streuung des Nullpunkts in einer Welt (echt 0,028, alt 0,020–0,023) |

- **Bestanden je Generator**, wenn für **alle drei** der echte Wert unter den Welten nicht extrem liegt:
  zweiseitiger Rang p = 2 · (1 + #Welten jenseits) / (1 + W) ≥ **0,05/3**. **Beide** Generatoren müssen bestehen.
- Warum Rang: die Streuung über die Welten **ist** die Stichprobenstreuung der Größe in einer Welt echter Größe — die
  Unsicherheit beider Seiten (T2 hat nur ~16 unabhängige Verschiebungen) ist ohne Zusatzannahme drin. Ausgewiesen werden
  zusätzlich Perzentil und Verhältnis synthetisch / echt je Größe.
- **Echt wird nur an k ≥ 60 gerechnet.** Das unverschobene Signal (k = 0) rechnet niemand vor der Messung.
- Fällt sie durch: **keine Messung**; die Ursache wird gemessen und vorgelegt. Jeder weitere Generatorentwurf wird hier mit
  Ergebnis nachgetragen — kein stilles Probieren.

**Welten:** 400 je Generator (Rang-p bei 0,05/3 braucht Auflösung, Schritt 1/401). Vorher eine Laufzeit- und Codeprobe mit
8 Welten je Generator; das Urteil der Treueprobe kommt nur aus dem vollen Lauf.

**Messung M-C (danach, eigene Freigabe durch dich):** Abstand A = S₀ − Mittel der Bahn (wie §11). Je Generator Versatz =
Mittel von A über die Welten, p = (1 + #{A_w ≥ A_echt}) / (1 + W); es zählt das **größere** p. Holm über alle drei mit
den gemessenen M-A-p (0,53 / 0,51) — M-C ist damit nur bei **p ≤ 0,05/3** signifikant. „Trägt“ zusätzlich nach §5 (21-T-Band
über null gegen beide Versätze, zweiter Weg, gepoolt gleiches Vorzeichen, Menge mit Peg gleiches Vorzeichen) **und** beide
Generatoren gleiche Richtung. Tore im Code vor dem Lauf: Treueprobe bestanden; Fehlalarm der vollen Regel (Leave-one-out,
in den Welten beider Generatoren) ≤ 6,5 %; Versätze beider Generatoren weichen höchstens um die halbe Auflösung ab (E-180; §11: 0,04 σ). Auflösung aus der Pflanzung
(0,02 / 0,05 / 0,10 σ an den +-Tagen) in denselben Welten, als Spanne wie bei M-A.

**Entwurf 1, Vorprobe 18.11.2026 — NICHT TREU bei T1** (2 Welten je Generator, dann 24 zur Ursache; kein k = 0 echt, kein Versatz angesehen).
Echte T1–T3 auf zweitem Weg (pandas, eigene Verschiebung) bitgleich bestätigt: +0,0017 / 0,0350 / 0,0280.

| | T1 | Asset-Mittel-Anteil + Rest | T2 | T3 | Bindung: Anteil +-Signale an Asset-Mittel von z (Korrelation über Abschnitte) |
|---|---|---|---|---|---|
| echt | +0,0017 | +0,029 − 0,027 | 0,035 | 0,028 | **+0,18** |
| G-S | +0,084 … +0,089 | +0,122 − 0,033 | 0,029 | 0,028 | +0,82 ± 0,05 |
| G-M | +0,070 … +0,084 | +0,096 − 0,026 | 0,023–0,030 | 0,028 | +0,71 ± 0,05 |

- **Ursache, gemessen:** die Streuung der Asset-Mittel stimmt (Std von z je Abschnitt 0,43 echt gegen 0,50 / 0,42), aber im
  Generator wirkt das Mittel **an jedem Tag gleich** und bestimmt damit den Anteil der +-Signale (Korrelation +0,8). Echt
  bestimmt es ihn kaum (+0,18): das Mittel kommt aus wenigen großen Tagen (Schiefe der Tageserträge, Median **+0,43**), die
  Spiegelung macht die Tage symmetrisch. Der **Rest** stimmt (−0,027 gegen −0,031 / −0,031), ebenso T3.
- **Folge:** keine Messung mit Entwurf 1 in der festgelegten Form. Der volle Lauf mit 400 Welten ist nicht gerechnet — der
  Abstand bei T1 ist das 15-Fache der Streuung über die Welten (0,005).
- **Gemessen als Grundlage für die Entscheidung** (24 Welten je Generator): mit der Zielgröße **ohne Asset-Mittel**
  (z minus Mittel des Abschnitts im Urteilszeitraum) liegen T1 (echt −0,0269, Welten −0,031 ± 0,005) und T3 (0,0274 gegen
  0,0271 / 0,0263 ± 0,001) im Bereich der Welten, T2 nicht ganz (echt 0,0347, Welten 0,027 / 0,028 ± 0,003–0,004, echt am bzw.
  über dem Rand: die echten Bahnen haben Umkehr bei k = 60–100, die der Generator nicht hat). In diesen Welten: S₀ des Rests
  −0,035 / −0,017 (Std 0,032), Pflanzung 0,05 σ wirkt mit 0,049.
- Entschieden 18.11.: E-182, Zielgröße ohne Asset-Mittel (§14).

## 14. M-C: Zielgröße ohne Asset-Mittel — vorab festgelegt 18.11.2026 (E-182), vor dem vollen Lauf

Nutzer 18.11.: *„a) Zielgröße ohne Mittel“*. Ändert §4 (Nullwelt) und §13 (Messung); Signal, σ, Zielgröße z, Tagesklammer
(≥ 5 je Gruppe), Generatoren G-S / G-M und die Treue-Regel bleiben.

| | Festlegung |
|---|---|
| **Zielgröße** | z_R = z − Mittel von z über die Zeilen **desselben Abschnitts im Urteilszeitraum** (nach dem Abzug des Tagesmittels; Menge wie gemessen) |
| **Statistik** | S₀ = Mittel über die Tage von Mittel(z_R \| +) − Mittel(z_R \| −), **unverschoben** — keine Kreisbahn mehr |
| **Nullpunkt, p** | je Generator Versatz = Mittel von S₀ über die Welten; p = (1 + #{S₀,w ≥ S₀,echt}) / (1 + W), Gegenrichtung entsprechend; es zählt das **größere** p der beiden Generatoren |
| **Treueprobe** | T1–T3 wie §13, aber auf z_R (verschobene Bahnen k = 60 … 379, echt nie k = 0); Regel unverändert: je Größe Rang-p ≥ 0,05/3, **beide** Generatoren, alle drei Größen. Fällt T2 durch (Vorprobe: echt am Rand), wird **nicht** gemessen und neu vorgelegt |
| **Welten** | 400 je Generator, Pflanzung 0,02 / 0,05 / 0,10 / 0,15 / 0,20 σ an den +-Tagen (vor dem Abzug des Asset-Mittels gepflanzt) |
| **Tore vor der Messung** | Treueprobe bestanden; Fehlalarm der vollen Regel (Leave-one-out, Welten beider Generatoren) ≤ 6,5 % oben **und** unten; Versätze weichen höchstens um die halbe Auflösung ab |
| **trägt** | Holm über drei (M-A-p 0,53 / 0,51 gemessen → praktisch p ≤ 0,05/3) **und** 21-T-Band (Block-Bootstrap der D-Tage, 5 %-Grenze) über beiden Versätzen **und** zweiter Weg (pandas) gleich **und** gepoolt (Asset-Tage) gleiches Vorzeichen gegen den gepoolten Versatz **und** Menge mit Peg gleiches Vorzeichen **und** beide Generatoren gleiche Richtung |
| **verkehrt** | Gegenrichtung Holm-signifikant → Ursachenanalyse wie Fall 4 |
| **Auflösung** | kleinste Pflanzung mit Fundquote ≥ 80 % unter der vollen Regel beim Niveau 0,05/3, je Generator der gepflanzten Welt — als Spanne |
| **Auskunft** | Profil der Bahnen (z_R), Epochen, Kern gepoolt, roh in Pp gegen Tagesmittel und absolut; z ohne Abzug des Asset-Mittels nur als Auskunft (nicht treu, §13) |

- **Warum:** z_R entfernt genau das Asset-Vorurteil (Regel 3, Huang 2020), das die Kreisbahn ausschließen sollte. Der Teil,
  den der Generator nicht nachbildet (Bindung Asset-Mittel → Signalanteil, §13), fällt aus der Rechnung.
- **Preis:** das Asset-Mittel wird aus dem ganzen Urteilszeitraum geschätzt, also auch aus der Zukunft des Signals. Das
  erzeugt einen mechanischen Versatz (Vorprobe −0,02 … −0,035 σ) — den bilden die Generatoren nach (Rest an den verschobenen
  Bahnen echt −0,027, Welten −0,031); er geht über den Versatz heraus, nicht über eine Formel.
- Genau einmal, kein Nachjustieren nach dem ersten Blick.

**Prüfung des Messcodes 18.11. (unabhängig, nur lesend, kein k = 0 echt) — übernommen, vor dem Lauf festgelegt:**
- MUSS 1 (Welten aus einem Codestand, der vor einer Änderung gestartet war): Tor im Code — 2 Welten je Generator werden mit dem
  aktuellen Code neu gerechnet und müssen **bitgleich** mit den Rohdaten sein; Codestand vor der Messung mit SHA-256 gesichert.
- SOLLTE 2: das Fehlalarm-Tor kann mit Rang-p und Leave-one-out nicht über 5 % steigen — es prüft die Rechnung, nicht die
  Wirklichkeit. Wird so ausgewiesen; die Gültigkeit hängt an der Annahme von E-180 (wahrer Nullpunkt zwischen G-S und G-M).
- SOLLTE 3 (G-M zwingt jedem Asset Beta 1 auf; ein Generator mit echtem Beta könnte den Nullpunkt höher legen): Probe mit
  40 gepaarten Welten G-B (echtes Beta je Abschnitt, gleiches ε wie G-M). **Regel:** liegt G-B um mehr als 2 SE über dem
  höheren Versatz von G-S / G-M, wird G-B dritter Generator (400 Welten, Treueprobe, größtes p der drei); sonst ausgewiesen.
- SOLLTE 4: zweiter Weg (pandas, Abschnitte unabhängig aus Symbol und Abschnitt) **vor** der Marke als Tor — echt nur an
  k = 100, synthetisch an k = 0.
- SOLLTE 5: Probelauf der ganzen Messfunktion auf einer synthetischen Welt als „echt“ (Wegwerf-Ordner).
- SOLLTE 6: „Menge mit Peg“ wird wie bei M-A gegen den Versatz **ohne** Peg verglichen (nur Vorzeichen). Bekannte Schwäche:
  Stablecoins kehren bauartbedingt zurück und können das Vorzeichen bei einem knappen Ergebnis mechanisch kippen — dann steht
  „NICHT TRÄGT — Bedingung mit Peg verfehlt“, und das wird so gelesen.
- KANN: 1.235 synthetische Zeilen (0,25 %) an echten Nulltagen, die `mc_zeilen` echt verwirft — ausgewiesen, ohne Wirkung
  erwartet. Trägt keine Pflanzstufe bis 0,20 σ, gilt als halbe Auflösung 0,10 σ.

**Treueprobe 18.11. (400 Welten je Generator, z_R) — BESTANDEN** (`charttechnik_tor1_mc_treu.txt`, Rohdaten `mc_treu_roh.pkl`):

| | echt | G-S Median (Perzentil echt, Rang-p) | G-M Median (Perzentil echt, Rang-p) |
|---|---|---|---|
| T1 | −0,0269 | −0,0307 (79,5 %, 0,41) | −0,0303 (81,2 %, 0,38) |
| T2 | 0,0347 | 0,0275 (**97,2 %**, 0,060) | 0,0275 (**96,5 %**, 0,075) |
| T3 | 0,0274 | 0,0267 (64,5 %, 0,71) | 0,0264 (86,5 %, 0,27) |

- **Knapp bei T2:** die echte Unruhe über die Verschiebungen liegt am oberen Rand der Welten (Grenze Rang-p 0,0167) — die
  echten Bahnen haben Umkehr bei k = 60–100, die Welten nicht. T3 (Streuung des Nullpunkts bei einem Signal) passt.
- **Gegenprüfung** (pandas, eigene Verschiebung, Abschnitte aus `abs`): echte T1–T3 auf z_R und alle sechs Rang-p **exakt gleich**.
- **Reproduktion** mit dem gesicherten Codestand (3 Welten je Generator): Abweichung höchstens **1,6e-16** (Rundung je Prozess) —
  das Tor „bitgleich“ war zu streng und steht jetzt auf |Δ| < 1e-9 wie die übrigen zweiten Wege.
- **Beta-Probe G-B** (40 gepaarte Welten): +0,0003 ± 0,0034 über dem höheren Versatz (0,1 SE) → nach der Regel **kein dritter Generator**.
- **Versätze** (synthetisch): G-S −0,0299 σ, G-M −0,0125 σ, Abstand 0,0174 σ. **Auflösung 0,15 σ** in beiden (Fundquote ≥ 80 %
  unter der vollen Regel beim Niveau 0,05/3) — gröber als die vorher geschätzten ~0,10 σ; halbe Auflösung 0,075 σ > Abstand → Tor hält.
- **Probelauf** der ganzen Messfunktion auf einer synthetischen Welt (G-S Nr. 9999) im Wegwerf-Ordner: alle Tore, Vorab-Zweitweg
  (echt k = 100, synthetisch k = 0), Ausgabe, Lesart „trägt nicht“; Negativprobe (Treueprobe nicht bestanden) abgelehnt, zweiter
  Lauf verweigert, am echten Ort nichts geschrieben. Gemessener Codestand: `data/_charttechnik/charttechnik_tor1_messstand_mc_18_11.py`,
  SHA-256 in `messstand_mc_pruefsummen.txt`.
- **Die echte Zahl (k = 0) ist von niemandem gerechnet.** Messung erst nach deiner Freigabe.

## 15. Messung M-C 18.11.2026 (Nutzer: *„Ja, messen“*) — TRÄGT NICHT

Genau einmal gelaufen (21:03, Marke `data/_charttechnik/MESSUNG_MC_GELAUFEN.txt`), mit dem gesicherten Codestand (SHA-256
3c62091e… vor dem Lauf gegen `messstand_mc_pruefsummen.txt` geprüft). Alle Tore vor der Marke bestanden (Treueprobe aus den
Rohdaten neu gerechnet, Reproduktion, Fehlalarm, Versatzabstand 0,0174 < 0,075 σ, zweiter Weg vorab bei echt k = 100 und
synthetisch k = 0). Ergebnis `Rechenkern_02_10/charttechnik_tor1_mc.txt`, Ablage `messung_mc_ergebnis.pkl`.

**Grundgesamtheit:** 498 Assets, 488.459 Asset-Tage ab 2023 (ohne Peg; BFUSD nachgetragen; gebunden BNSOL/WBETH/WBTC 0,59 %).
1.333 Tage mit Wert, `pruefe_block` Abstand 21: AK −0,022 → abgeklungen, 65 Blöcke (Mindestmaß 20).

| | S₀ echt | Versatz (400 Welten) | S₀ gegen Versatz | Band 5 … 95 % | Rang-p oben | Rang-p unten |
|---|---|---|---|---|---|---|
| **G-S** | −0,0723 σ | −0,0299 σ | −0,0423 σ | −0,119 … +0,035 | 0,873 | 0,130 |
| **G-M** | −0,0723 σ | −0,0125 σ | −0,0598 σ | −0,136 … +0,018 | 0,963 | 0,040 |
| **zählt** (größeres p) | | | | | **0,963** | **0,130** |

**Holm über drei:** M-A1 p 0,5295 · M-A2 p 0,5095 · M-C p 0,9626 — nichts signifikant. Gegenrichtung M-C p 0,130 → **nicht
verkehrt**, auch nicht roh auffällig (nach der Regel zählt das größere p; nur G-M allein läge bei 0,04).
**Urteil: TRÄGT NICHT — ausgeschlossen ab 0,15 σ.** Endgültig (p oben 0,96).

- **Richtung:** das eigene 14-T-Vorzeichen zeigt eher **Umkehr** als Trendfolge (S₀ unter beiden Nullpunkten), aber innerhalb
  dessen, was Welten ohne Trendfolge auch liefern. Generatoren gleiche Richtung, gepoolt gleiche Richtung (−0,027), mit Peg
  gleiche Richtung (−0,067).
- **Auskunft (kein Befund):** alte Zielgröße z mit Asset-Mittel −0,028 σ; in Pp gegen Tagesmittel −0,14 Pp (ohne Asset-Mittel
  −0,33 Pp); Kern gepoolt +0,215 (roh, 4.056 Asset-Tage, kein Versatz belegt); Epochen 2023 −0,078 · 2024 −0,006 · **2025 −0,175** ·
  2026 −0,012 σ (Versatz gilt für den ganzen Zeitraum); Profil verschobene Bahnen 60: −0,138 · 100: −0,078 · 140: −0,025 · danach ~0.

**Gegenprüfung** (eigener Weg, `data/_charttechnik/gegenpruefung_messung_mc.py` / `.txt`): S₀ direkt aus den Bauzeilen mit pandas
(ohne `mc_vorbereiten`/`mc_rest`/`mc_stat`), Rang-p gegen die 400 S₀ je Generator aus `mc_treu_roh.pkl`, eigener Holm →
S₀ −0,0722952444, p 0,9626 / Gegenrichtung 0,1297, Holm nichts — **GLEICH** mit der Ablage.

**Folge (vorab §5):** M-A1, M-A2 und M-C tragen nicht → **W-IX und W-X entfallen als Signalweg**; Tor 1 ist abgeschlossen, kein
Tor 2. Marken, runde Zahlen und das 14-T-Vorzeichen bleiben als **Fakt** in Mail und Statusseite möglich (Regel 4). Betrieb
unverändert (E-140).

# Voranalyse Charttechnik — Unterstützung/Widerstand, runde Zahlen, Trendfolge: Forschung, eigene Vorarbeit, Messbarkeit (17.11.2026)

> Zurück zum laufenden Plan: [`Gesamtplan.md`](Gesamtplan.md) · Anlass: Nutzer 17.11.: *„Charttechnik in Kombination mit Widerständen
> [trägt] sehr wohl … Unterstützungs- und Widerstandsmarken, runde Zahlen dürften eine Rolle spielen — können wir das Thema zur
> Prüfung mit aufnehmen: Recherche ob korrekt und wie vorgegangen wird, Daten und Messungen, technische Umsetzbarkeit bei uns als
> Lösungsansatz.“* · Bezug: Scheideweg Fall 4 ([`Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md`](Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md)
> §5: Engpass = Information über das **Asset** zum Einstieg)

**Stand: Voranalyse, nichts gemessen, gegengeprüft (§8).** Kandidaten für neue Wege am Scheideweg: W-IX (Marken) und W-X
(Trendfolge) — ⚠️ gemessen wird nur nach einer **ausdrücklichen Nutzerentscheidung zu E-156** (§6).

## 0. Das Ergebnis in sechs Sätzen

1. **Die Aussage aus dem Video stimmt nur zur Hälfte:** Für Marken und runde Zahlen ist der **Mechanismus** belegt (Orders häufen
   sich dort; kleiner Umkehreffekt intraday, Beschleunigung nach Durchbruch), ein **Gewinn nach Kosten und außerhalb der
   Stichprobe kaum** — eine Bitcoin-Studie nach Kosten ist positiv (Deprez/Frömmel 2024, ohne S/R-Einzelwerte), sonst fast nur
   Bitcoin bis 2018, in der Stichprobe.
2. **Trendfolge** ist auf Futures über Monate stark belegt, in Krypto über **1–4 Wochen** mehrfach gefunden — aber auf kurzen
   Stichproben, ohne Kosten, und **nach 2021 offen**. Je Einzelwert ist sie schwach (Huang), viel davon ist Volatilitätsskalierung (Kim).
3. **Wir haben mehr davon schon gemessen, als der erste Entwurf sagte** (§2): Swing-Marken (Aug.), **Rückgang vom Jahreshoch** =
   52-Wochen-Hoch in George/Hwang-Form (29.08.: trägt nicht), Abstand zum Allzeithoch (trägt nicht), Trend 20/60/250 Tage der eigenen
   Reihe (Aug.), Querschnitts-Momentum (Sept.), Kursmerkmale auf Stunden (2.604, 2.648, 2.650); TSMOM 1–7 T wurde am 26.10. aus der
   Literatur verworfen (E-129). **Wirklich offen** sind nur: **runde Zahlen**, **Marken an den REGEL0-Einstiegen gegen die Drift**
   und **Trendfolge über Wochen auf der Messbasis mit eingestellten Werten**.
4. Es passt zum Befund aus Fall 4: Der Engpass ist **Asset-Information zum Einstieg**, und Marken sind genau das; der Mechanismus
   (Umkehr an der Marke über Stunden) passt zur **Gegenbewegungs-Wette** der REGEL0.
5. **Messbar mit vorhandenen Daten, ohne Kosten und ohne LLM:** M-A (wirken Marken überhaupt?), M-B (an REGEL0, nur wenn M-A
   trägt), M-C (Trendfolge, Messbasis mit eingestellten Werten) — ≈ 4–5 Tage. ⚠️ Aber E-156 und 2.650 haben neue Kursmerkmal-Messungen
   **beendet**: ohne deine ausdrückliche Öffnung von E-156 wird nichts davon gemessen (§6).
6. **Umsetzbar:** die Marken-Funktion läuft schon im Code (`niveaus_werte`, Vorgriffshaken §3), die Stundenkerzen laufen am NB; als
   Lösungsweg zuerst **deterministisch**, als LLM-Eingabe erst danach.

## 1. Was die Forschung sagt

Recherche 17.11. (Quellen §7; [V] Volltext gelesen, [A] nur Abstract, [S] nur Suchtreffer). Die Kernzahlen aus Osler (2000) und
Corbet et al. (2019) sind im Volltext nachgesehen (60,8 % gegen 56,2 %; Kauf−Verkauf −0,1245 %).

### 1.1 Unterstützung/Widerstand und runde Zahlen — Grundlagen (Devisen, Aktien)

| Studie | Was | Ergebnis | Grenze |
|---|---|---|---|
| **Osler 2000** [V] | veröffentlichte S/R-Marken von sechs Devisenhändlern 1996–98, Minutendaten; Abprallen = 15 min nach Annäherung noch auf derselben Seite; Nullwelt 10.000 Sätze **Zufallsmarken** | **60,8 % gegen 56,2 %** Abprallen — ein kleiner, aber durchgehender Vorsprung (16 von 16 Kombinationen, 13 signifikant), hält ≥ 1 Woche; > 70 % der Marken enden auf 0 | Gewinn nach Kosten **nicht** geprüft; die angegebene „Stärke“ der Marken sagte nichts |
| **Osler 2002/2003** [V/A] | echte Order-Daten | Gewinnmitnahmen häufen sich **auf** runden Zahlen (→ Umkehr), Stops **knapp dahinter** (→ Beschleunigung nach Durchbruch) | wirkt über **Stunden**, nicht über Tage |
| Kavajecz 2004 [A] | Orderbuch | S/R-Marken fallen mit Tiefenspitzen im Orderbuch zusammen — sie **finden** Liquidität | sagen keine Rendite voraus |
| Bhattacharya/Holden/Jacobsen 2012 [V] | > 100 Mio. US-Aktientrades | Kauf knapp unter, Verkauf knapp über runden Zahlen; Effekt wächst mit der „Rundheit“ | die so Handelnden **verlieren** rund 1 Mrd. $ im Jahr |
| Brock/Lakonishok/LeBaron 1992 [A] | Range-Ausbruch, Dow Jones 1897–1986 | Kaufsignale besser als Verkaufssignale, durch vier Nullmodelle nicht erklärt | – |
| **Sullivan/Timmermann/White 1999** [V] | 7.846 Regeln, Reality-Check gegen Data-Snooping | bis 1986 hält es; **1987–96 außerhalb der Stichprobe verschwindet es** (beste Regel p 0,32); auf S&P-Futures mit Kosten kein Vorsprung | – |
| Neely/Weller/Ulrich 2009 [S] | Devisen | Gewinne der 1970er/80er echt, Anfang der 1990er verschwunden | – |

### 1.2 Kryptowährungen

| Studie | Daten | Ergebnis | Grenze |
|---|---|---|---|
| Urquhart 2017 [A] | Bitcoin, Tage | > 10 % der Kurse enden auf ,00 (Clustering) | **kein** Renditemuster nach runden Zahlen |
| Fonseca/Pacheco/Lobão 2019/20 [V] | 6 Coins, Tage, bis 2017 | Barrieren bei 4 von 6, Bitcoin am stärksten; nach Kreuzen **von unten** positive Renditen (BTC +1,47 %/Tag) — **Fortsetzung, nicht Umkehr** | ohne Kosten, ohne Test außerhalb der Stichprobe; „hat gekreuzt“ erst im Nachhinein bekannt |
| **Corbet et al. 2019** [V] | Bitcoin **Minuten** 2014–06/2018, 20 Range-Ausbruch-Varianten (ausdrücklich S/R) | Kauf − Verkauf im Mittel **−0,1245 %**: Ausbrüche kehrten intraday eher **um**; Fazit der Autoren: keine nützlichen Signale | ohne Kosten |
| Gerritsen et al. 2020 [A] | Bitcoin, Tage 2010–19 | Range-Ausbruch schlägt Kaufen-und-Halten, v. a. in Trendphasen | Kosten fraglich |
| Hudson/Urquhart 2021 [S] | ~15.000 Regeln, 4 Coins | signifikante Vorhersagekraft in allen Klassen | außerhalb der Stichprobe nicht belegt |
| Deprez/Frömmel 2024 [A] | Bitcoin, 75.360 Regeln, **nach Kosten** und mit Mehrfachtest-Korrektur | außerhalb der Stichprobe besser als Kaufen-und-Halten, v. a. risikobereinigt | keine S/R-Einzelergebnisse im Abstract |
| Altcoins | – | außer Fonseca et al. **keine** belastbare Studie gefunden | – |

### 1.3 Urteil zur Aussage aus dem Video

> **„Charttechnik mit Widerständen trägt bewiesenermaßen“ ist so nicht haltbar. Haltbar ist: Der MECHANISMUS ist belegt, der
> GEWINN nicht.**

- **Belegt:** Orders häufen sich an runden Zahlen und bekannten Marken. Daraus folgen ein **kleiner Umkehreffekt an der Marke**
  (Devisen intraday ≈ 4–6 Pp gegen Zufallsmarken) und eine **Beschleunigung nach dem Durchbruch** — auf **Minuten bis Stunden**.
- **Kaum belegt bzw. verschwunden:** eine Handelsregel, die nach Kosten und außerhalb der Stichprobe gewinnt (Aktien nach 1986,
  Devisen ab den 1990ern). Gegenstimme für Krypto: Deprez/Frömmel 2024 (Bitcoin, nach Kosten, außerhalb der Stichprobe positiv,
  S/R nicht einzeln ausgewiesen).
- **Krypto:** gemischt — Ausbruch trägt auf Tagen 2010–19, versagt intraday 2014–18; runde Zahlen: Clustering sicher, Rendite
  umstritten; fast alles in der Stichprobe, ohne Kosten, nur Bitcoin.
- **Gegenüber Elliott-Wellen** hat das Video insofern recht, als es für Marken und runde Zahlen einen **messbaren Mechanismus** gibt.

### 1.4 Trendfolge / Time-Series-Momentum (Nutzer 17.11.: *„nimm noch die Trendfolge — Time Series Momentum Studie mit auf“*)

Kernzahlen im Volltext nachgesehen (58 Kontrakte; Liu/Tsyvinski oberstes Quintil 11,2 %/Woche; Liu/Tsyvinski/Wu 2,5–4,1 %/Woche).

| Studie | Was | Ergebnis | Grenze |
|---|---|---|---|
| **Moskowitz/Ooi/Pedersen 2012** [V] | 58 Futures (Aktienindizes, Währungen, Rohstoffe, Anleihen), Monate 1985–2009; Signal = **Vorzeichen der eigenen 12-Monats-Rendite**, 1 Monat halten, Position volatilitätsskaliert | Fortsetzung bis ≈ 1 Jahr, danach teilweise Umkehr; 12-Monats-Effekt in **allen 58** positiv; Portfolio-Sharpe > 1, am besten in Extremmärkten | brutto |
| Hurst/Ooi/Pedersen 2017 [V] | 67 Märkte, 1880–2016, Signale 1/3/12 Monate, **nach Kosten und Gebühren** | in **jedem Jahrzehnt** positiv; in 9 der 10 schwersten 60/40-Einbrüche positiv | ein Monat Verzögerung schwächt es, v. a. kurze Signale |
| **Huang/Li/Wang/Zhou 2020** [A] | 55 Assets 1985–2015 | je Asset **kaum** Vorhersagekraft; der große gepoolte t-Wert hält dem Bootstrap nicht stand; „historischer Mittelwert“ fast gleich gut | – |
| Kim/Tse/Wald 2016 [A] | dto. | der Ertrag kommt überwiegend aus der **Volatilitätsskalierung**; ohne sie ≈ Kaufen-und-Halten; 2009–2013 verschwunden | – |
| **Liu/Tsyvinski 2021** [V] | BTC 2011–05/2018, ETH, XRP; Tage, Wochen | BTC: Wochenrendite sagt **Wochen 1–3** voraus (Bootstrap-t 2,2–2,7), Woche 4 nicht; Tag 1 nicht (t 1,22); oberstes Quintil 11,2 %/Woche gegen 2,6 %; hält mit Grenzen aus den ersten 2 Jahren | ohne Kosten; vor 2018 |
| Liu/Tsyvinski/Wu 2022 [V] | **Querschnitt** (Coins gegeneinander), 2014–2018, Wochen | 1–4 Wochen 2,5–4,1 %/Woche; 8–100 Wochen nicht; untere Größenhälfte nur 0,6 % (n. s.) | ohne Kosten; Querschnitt, nicht TSMOM |
| Dobrynskaya 2023 [A] | ≈ 2.000 Coins 2014–2020 | Momentum 2–4 Wochen (am stärksten 2), **Umkehr ab ≈ 4–6 Wochen** | – |
| Grobys/Sapkota 2019 [S] · Tzouvanas et al. 2020 [S] · Han/Kang/Ryu [S] | Monate / kurz / mit Kosten | kein Querschnitts-Momentum (Monate) · nur kurzfristig · mit Kosten und Liquidationsrisiko werden viele Ergebnisse insignifikant, Gewinne v. a. im Bullenmarkt | – |
| 2022–2025 [S] | – | **keine begutachteten Belege**; Einzelquellen widersprüchlich | – |

**Urteil:** Trendfolge ist auf **breiten Futures-Portfolios über 1–12 Monate stark belegt** — als Portfolio und Krisenschutz, je
Einzelwert schwach (Huang), mit großem Anteil der Volatilitätsskalierung (Kim). **In Krypto** ist Fortsetzung über **1–4 Wochen**
mehrfach gefunden, aber auf kurzen Stichproben bis 2018/2020, meist ohne Kosten, überwiegend im Bullenmarkt; ab ≈ 1 Monat Umkehr; bei
kleinen Coins fehlt sie; **nach 2021 offen**.

### 1.5 Die Ampel aus dem Video gegen die Forschung

| Punkt | Video | Forschung | unser Urteil |
|---|---|---|---|
| horizontale Zonen & runde Zahlen | gut belegt | Häufung von Orders/Kursen **sicher**; Umkehr nur **klein** (Devisen intraday); Krypto-Ertrag nicht belegt | 🟡 eher „mit Bedingung“ |
| alte Hochs & Tiefs | gut belegt | **52-Wochen-Hoch** (George/Hwang 2004 [A], Aktien) sagt besser voraus als Momentum; Krypto **eine** Querschnittsstudie (Jia et al. 2026 [A], ≈ 1,3 %/Woche long-short); zu Tiefs und Allzeithochs kaum etwas. **Bei uns gemessen:** Rückgang vom Jahreshoch trägt nicht (29.08.), Abstand zum Allzeithoch trägt nicht (Kap. 12.8, Spot `as_messung`) | 🟡 Forschung ja, **bei uns nicht** (Altbestand; neu nur mit R-R11) |
| Trendfolge / Momentum | gut belegt | Futures 1–12 Monate ja (umstritten je Asset); Krypto 1–4 Wochen plausibel, nach 2021 und nach Kosten unbelegt. Bei uns: Trend 20 T +6,6 Pp (Kap. 12.8, Altbestand), Querschnitt trägt nicht (09.09.), TSMOM 1–7 T aus der Literatur verworfen (E-129: Sharpe 1,41 → 0,41 nach Veröffentlichung) | 🟢 Futures · 🟡 Krypto |
| Fibonacci als Bestätigung | mit Bedingung | kein eigener Beitrag belegt (Batchelor/Ramyar 2006 [S]); bei uns Methodik 2.21.4: als LLM-Text eher schädlich (Anker) | 🔴 |
| Volumenzonen (POC) | plausibel, wenig erforscht | **keine** begutachtete Studie gefunden | 🟡 unerforscht — bei uns messbar (Volumen in den Stundenkerzen) |
| Trendlinien | kaum testbar | algorithmisch möglich, kaum getan (Lo/Mamaysky/Wang 2000 [A]: Muster tragen etwas Information) | 🟡 |
| Elliott, Fibonacci allein, „90 % Trefferquote“ | Folklore | die Einstufung „Folklore“ wird gestützt; eine Trefferquote ohne Gewinn/Verlust-Verhältnis und Nullwelt sagt nichts | 🔴 |

## 2. Was wir selbst schon gemessen haben — und warum es die Frage nicht beantwortet

| Wann | Was | Ergebnis | Warum das heute nicht reicht |
|---|---|---|---|
| 20.08. (Umbauplan Kap. 104–115) | Vorfilter **H** = kein mehrfach berührter Widerstand zwischen Kurs und Ziel **und** Stop unter einer mehrfach berührten Unterstützung (Swing-Marken auf **Tageskerzen**, `agent/lagebeschreibung.niveaus_werte`) | schmal (24 Reihen, auch stopbereinigt Kap. 105) trägt nicht; breit (262 Reihen, 9.221 H-Fälle) **+4,8 Pp Trefferquote** stopbereinigt, über dem Band (Kap. 108.3), im Bärenmarkt −6,5 (108.4) — aber nur in **7 von 20** Zeitfenstern positiv, keine Beharrung, **kein Anwendungszeitpunkt** (Kap. 115); bereinigt um den Stopabstand bleibt der Quotenvorteil (Kap. 105) | **Altbestand** vor dem Messstandard (08.09.); Zielgröße war Treffer gegen den **Breakeven mit Gebühren** (heute Regel 2: Gebühren nicht in die Bewertung); anderer Handel (Stop k = 2, CRV 2, alter Hebelarm); Tageskerzen; Grundgesamtheit ohne eingestellte Werte |
| 23.07. (`agent/krypto/liquidity_zones.py`, Regelwerk-Entscheidungslog; *Nachtrag 18.11.*) | **Liquiditätszonen** = dieselben Swing-Cluster: Abprall an einer nahen, nicht gefegten Zone (3-%-Bewegung, 10 Tage) gegen eine Zufalls-Kontrollgruppe | 16 Krypto-Symbole, 2024-07 bis 2026-07, je 130 Ereignisse: **58,5 % gegen 62,3 %**, p = 0,53 — **trägt nicht**; Stufe 2 (Order Blocks/FVG) deshalb nicht gebaut | Altbestand; 16 Symbole, nur gefegt-freie Zonen, Kontrolle ohne Abstandsangleich — die Frage von M-A, aber klein. R-R11 greift nicht (andere Menge und Bauform); in der Erstfassung dieser Tabelle **fehlte** die Zeile |
| 30.08. (`pruefe_ohne_widerstand.py`) | „kein Widerstand oberhalb“ (+0,19 R im Median) — Befund oder Volatilität? | vier Fragen V1–V4 vorab (innerhalb ATR-Fünftel, gegen denselben Tag …); **Ergebnis nirgends dokumentiert** — das Werkzeug wäre laufen zu lassen | Altbestand; die Totzone 0,5 ATR geht in die Messgröße ein (Methodik 2.74) |
| 06.–15.10. (N4 Trader 0.1, N5 Trader 0.2) | Marken als **Text an das LLM** (Baustein `marken` in `regel0_llm.yaml`, in beiden Fassungen neben Struktur, langer Sicht, Schwankung, Volumen) | N4 STOP-ANPASSEN, N5 **verkehrt**; Ursachenanalyse 15.10.: der Trader urteilt nach Lehrbuch-Trendlogik | prüft das **LLM-Urteil** über ein Bündel, nicht die Marken einzeln |
| 17.11. (Fall 4) | finales LLM, Block 2 | bekam **keine** Marken (nur Kurs-Lage 200 T, REGEL0-Lage, Hebel-Abstand) | – |
| Aug. (Umbauplan Kap. 12.8, `messe_top_fakten.py`) | Fakten je eigener Reihe: Trend 20/60/250 T, Stand im Jahresbereich, Abstand zum Allzeithoch | Trend 20 T +6,6 Pp (3/4), 250 T trägt nicht; Jahresbereich ✗, Allzeithoch ✗ | Altbestand, vor dem Messstandard |
| 29.08. (`messe_lage_beitrag.py`, `Konzept_Bewertungsstufe_29_08.md`) | **Rückgang vom Jahreshoch** (Kurs/Jahreshoch − 1), Rang quer je Tag, 523 Reihen — die Form von George/Hwang | **trägt nicht** (H5/H20/H60, t 0,54/0,70/0,82) | Altbestand; neu nur mit R-R11 |
| 09.09. (`momentum`, `momentum_kurz`, REGISTER_Kandidaten) | **Querschnitts-Rang** der Kursentwicklung über 250 Tage bzw. wenige Wochen als Beitrag (H20, 536 Symbole) | **trägt nicht** — widerspricht sich über die Mengen; `momentum` ist schon die **Auswahl** (`auswahl.waehle`, 250 T) | Querschnitt, nicht TSMOM; Haltedauer H20 |
| 25.–27.09. (2.594, 2.604, 2.648, **2.650**) | Reverse-Momentum = **Lift auf ein Ereignis** (scharfer Anstieg); neun Richtungsmerkmale inkl. `ema_steigung`, `momentum_kurz`, `trendstruktur` auf H6/H24; `momentum_kurz`/`rsi` auf Assetebene für kurze hohe Anstiege | 2.604: **keines** trägt `E[R]`; 2.648 Lift auf Assetebene, aber 2.650: **kein Kursmerkmal mit Vorlauf** (≥ 3 h) — *weitere Kursmerkmale werden nicht mehr gemessen* | Horizont **Stunden**, nicht Wochen; 2.650 ist eine stehende Grenze |
| 26.10. (E-129 R-A, `Recherche_Ergaenzung_26_10.md`) | TSMOM 1–7 T mit Vola-Skalierung | **✘** aus der Literatur — Sharpe 1,41 → 0,41 nach Veröffentlichung/Futures-Einführung | Literatururteil, **nicht gemessen** |
| 23./26.10. (E-133, E-151) | langsame **Marktlage** als Filter „wann überhaupt long“ | nicht entscheidbar, selbst ein Orakel besteht die Positivkontrolle nicht | Trendfolge **auf BTC/den Markt** wäre genau das (W-III, E-170 F-B) |

⚠️ **Nie gemessen sind nur runde Zahlen und Volumenzonen** (Suche im Code und in den Dokumenten) — und **Trendfolge in der Form der
Studien** (eigenes Vorzeichen über 1–4 Wochen, Haltedauer Wochen, Messbasis mit eingestellten Werten): E-129 hat sie aus der
Literatur verworfen, nicht gemessen. Das 52-Wochen-Hoch ist **gemessen** (29.08., trägt nicht).

⚠️ **Nie gemessen ist auch:** Marken als **deterministisches Merkmal** an den **REGEL0-Einstiegen** gegen den 24-h-Ertrag **gegen
die Drift** — also genau in der Form, in der heute gemessen wird (M0/M1, Stufe 3). R-R11 greift nicht: Die neue Messung stößt
Kap. 108/115 nicht um, sie stellt eine andere Frage auf einer anderen Basis. Sie muss das sagen und darf die alten Zahlen nicht als
Vorhersage verwenden.

## 3. Daten — was da ist

| Bedarf | Quelle | Stand | Haken |
|---|---|---|---|
| Stundenkerzen OHLC | `data/stundenkurse_alle.db` (Desktop) | 537 Assets, 2023-01 bis 2026-10 | ⚠️ Marke `_nur_bewertung` (O11): **nicht Messbasis**; **keine eingestellten Werte** (alle Reihen laufen bis Okt. 2026) → Überlebensauswahl, verstößt gegen die Grundgesamtheitsregel (CLAUDE.md, Kap. 120.3) |
| Tageskerzen mit eingestellten Werten | `data/messdaten.db` (Messbasis, Desktop) `price_history_ohlc` | Binance Spot, TRADING + BREAK | Tagesauflösung |
| REGEL0-Einstiege mit Zielgröße | Menge c (20.069 Zeilen, davon 19.453 mit `ertrag_s`, Dez. 2025 – Okt. 2026, `stufe3_zielgroesse_c.csv`), Referenzmenge M1 (10.732, 127 Symbole, 2024-01 – 2026-08, `kern48jbz_einstiege_bestand.csv`) | gemessen, gegen die Drift rechenbar (M0-Regel) | Kerzen nötig; ⚠️ `stundenkurse_alle.db` endet **01.10.2026 17:00** → Menge c ab Oktober nur mit NB-Kopie, sonst bis 30.09. |
| Live am NB | `stundenkurse.db` stündlich vom Job `regel0_nachlader` | läuft | – |
| Marken-Funktion | `agent/lagebeschreibung.niveaus_werte` (Swing-Fraktale, Cluster 0,3 ATR, Totzone 0,5 ATR; ein Fraktal ist erst ab j + Fenster sichtbar) | Produktionscode, 3.120 + 1.735 Vergleiche ohne Abweichung (Kap. 104/108) | Totzone und Cluster sind Parameter der Messgröße (Methodik 2.74). ⚠️ **Vorgriffshaken:** `_swings` ist kausal, `_gefegt` liest `c[ab_index+1:]` bis zum Reihenende (Kap. 112.1: 79,0 % statt 67,3 %) → der Aufrufer muss `c[:i+1]` übergeben |
| Runde Zahlen | aus dem Kurs berechenbar (Stufen 1·10ᵏ, 5·10ᵏ, 2,5·10ᵏ in USDT) | – | Definition je Preisniveau vorab festlegen; Altcoins unter 1 $ |

**Kosten:** keine neue Quelle, kein Download, keine LLM-Aufrufe. Regel „nur kostenfrei“ unberührt.

## 4. Wie man es bei uns messen würde — Entwurf, zur Abstimmung

Zwei Fragen, getrennt — die erste beantwortet *„stimmt das?“*, die zweite *„hilft es uns?“*.

| | **M-A: Wirken Marken in Krypto überhaupt?** | **M-B: Trägt eine Marke an den REGEL0-Einstiegen?** |
|---|---|---|
| Vorbild | Ereignisstudie wie in der Forschung (§1): Häufigkeit der Umkehr an echten Marken gegen **künstliche** Marken | unsere Form seit M0/M1: Merkmal je Einstieg gegen den 24-h-Ertrag **gegen die Drift** |
| Ereignis / Menge | Stundenkerze berührt eine Marke (Swing-Unterstützung, Swing-Widerstand, runde Zahl) | REGEL0-Einstiege: Referenzmenge 2024-01 – 2026-08 (10.732), Auskunft auf Menge c (Dez. 2025 – Okt. 2026) |
| Zielgröße | Umkehr: zurück um ≥ x ATR, **bevor** die Marke um x ATR durchbrochen ist, binnen H Stunden — **x, H und Zeitebene der Marken (Stunden- oder Tagesfraktale) vorab fest**, nicht nach Sensitivität gewählt (sonst Mehrfachtest) | `ertrag_s` 24 h gegen die Drift (M0-Regel); Auskunft `a24`/`b24` |
| Nullwelt | **dieselben** Kerzen mit künstlichen Marken (gleicher Abstand zum Kurs, zufällige Niveaus) — eine Marke wirkt nur, wenn sie öfter dreht als eine erfundene | Tagesbahn wie B5/M1 |
| Merkmal (EINE Hypothese je Art, vorab) | (1) Swing-Marke · (2) runde Zahl | (1) Einstieg ≤ 1 ATR über einer mehrfach gehaltenen Unterstützung · (2) runde Zahl ≤ 1 ATR unter dem Einstieg — nur die Art, die in M-A trägt; Zeitebene der Marken vorab |
| getrennt ausgewiesen | Kern (BTC/ETH/SOL) und übrige; Epochen 2023 / 2024 / 2025–26 (kein gleiches Ergebnis erwartet) | dto. |
| vor dem ersten Blick | Selbsttest mit gepflanzter Wirkung und Nullwelten, Soll aus der Stufung | dto. |
| Mindestmaß | ≥ 20 Blöcke mit Ereignis | ≥ 20 Blöcke |

**Dazu M-C Trendfolge (TSMOM) — nach der Studie, nicht nach unserem alten Rang:**

| | **M-C: Sagt die eigene Kursrichtung eines Assets seine nächsten Wochen voraus?** |
|---|---|
| Menge | **Messbasis** `messdaten.db` am Desktop (`price_history_ohlc`, Tageskerzen, **mit eingestellten Werten** — die Grundgesamtheitsregel ist erfüllt), Kern und übrige getrennt, Epochen 2023 / 2024 / 2025–26 |
| Signal (vorab, EINES) | Vorzeichen der eigenen Rendite der letzten **14 Tage** (Liu/Tsyvinski, Dobrynskaya: am stärksten bei 1–3 Wochen) |
| Zielgröße | Rendite der folgenden **7 Tage gegen die Drift desselben Tags** (M0-Regel) — **sie allein entscheidet**. Absolut nur Auskunft: bei Krypto-Beta ist das weitgehend Markt-Timing (E-133/E-151, E-170 F-B „Trend nur Information“) |
| Nullwelt | Huang-Prüfung: Kreisbahn über **Tagesblöcke über alle Assets** statt gepooltem t-Wert; Vergleich mit dem historischen Mittelwert; Volatilitätsskalierung getrennt ausgewiesen (Kim); **Selbsttest vor dem ersten Blick** |
| Mindestmaß | Block max(15 T, 3 × H) = 21 T. Messbasis Krypto: 538 Symbole, 2017-08 bis 2026-09-20, davon **174 eingestellt** (`messreihen_status`). Fokus ab 2023 (Messfokus-Regel) ≈ 63 Blöcke; 2019–2022 als Epochen-Auskunft |
| Abgrenzung | `momentum_kurz` (09.09.) war Querschnitts-Rang auf H20 — R-R11 greift nicht, andere Frage. Auf BTC allein wäre es Markt-Timing (E-133, F-B) → nur als Auskunft |

**Regeln, die hier besonders greifen:** Regel 1 (Takt nie Signalgeber — der Wochentakt ist nur Messraster, das **Signal** ist die
Richtung) · Regel 3 (TSMOM nutzt die **eigene** Geschichte, keinen Asset-Rang → für den Hebel zulässig; Querschnitt nur für Auswahl
und Mail) · Regel 2 (brutto; Kosten nachgelagert — Han/Kang/Ryu: mit Kosten wird vieles insignifikant, das gehört in die Auskunft).

**Mehrfachtest vorab fest — Torreihenfolge statt einer offenen Familie:**
- **Tor 1:** M-A (Swing-Marke, runde Zahl) und M-C (Trendfolge) → **Holm m = 3**.
- **Tor 2:** M-B nur für die Markenart, die in M-A trägt → je Art eine Hypothese, Holm über die zugelassenen (höchstens 2).
- 52-Wochen-Hoch **nicht** in der Familie (gemessen 29.08.; neu nur mit R-R11). Volumenzonen (POC) und Trendlinien nur als spätere
  eigene Fragen — jede weitere Hypothese verschärft die Korrektur für alle.

**Reihenfolge (Vorschlag):** M-A als **Vorprüfung** (schnell, ohne REGEL0) — trägt dort nichts, ist M-B kaum aussichtsreich und wird
neu vorgelegt (Memory *lange Messung nur nach Vorprüfung*). Trägt M-A, folgt M-B.

**Offen, vor der Vorabfestlegung zu entscheiden:**
1. **Grundgesamtheit M-A:** Stundenkerzen ohne eingestellte Werte (Überlebensauswahl, nur gekennzeichnet zulässig) **oder**
   Tageskerzen der Messbasis mit eingestellten Werten (sauber, aber gröber). ⚠️ Die Stundendatei ist als „Bewertung, nicht
   Messbasis“ markiert — sie für eine Messung zu nehmen, ist selbst eine Entscheidung.
2. Definition der runden Zahlen je Preisniveau (Stufenweite relativ zum Kurs, sonst hat BTC andere Marken als ein 0,02-$-Wert).
3. Parameter der Marken (Fenster, Cluster 0,3 ATR, Totzone 0,5 ATR): **eine** Einstellung vorab, die übrigen nur als ausgewiesene
   Sensitivität (Methodik 2.74), nie als Auswahl.

**Vorher, ≈ 1 h:** `pruefe_ohne_widerstand.py` laufen lassen — sein Ergebnis aus dem August ist nirgends dokumentiert (Memory *alte
Werkzeuge laufen lassen*).

**Aufwand:** Vorabfestlegung + Selbsttests ≈ 1,5 Tage · Tor 1 (M-A, M-C) ≈ 2 Tage · Tor 2 (M-B) ≈ 1 Tag, nur wenn M-A trägt ·
Gegenprüfung ≈ 0,5–1 Tag → **≈ 4–5 Tage**, keine Kosten, keine LLM-Aufrufe.

## 5. Technische Umsetzbarkeit als Lösungsansatz

| Rolle | wie | Aufwand | Grenze |
|---|---|---|---|
| **Merkmal an REGEL0** (deterministisch) | bei jedem Einstieg Abstand zur nächsten Unterstützung/zum nächsten Widerstand in ATR, Zahl der Berührungen, nächste runde Zahl — aus `niveaus_werte` und den Stundenkerzen, die am NB ohnehin laufen | klein (Funktion vorhanden) | erst nach einer tragenden Messung; Betrieb erst nach der ganzen Kette (E-140) |
| **Fakt in Mail/Statusseite** | „nächste Unterstützung 1,2 ATR tiefer, 3-mal gehalten; runde Zahl 0,50 $ 0,8 % darunter“ | klein | ein Fakt ist kein Signal (Regel 4); erwünscht als Information |
| **Eingabe an das LLM** | Block 2 des finalen LLM um Marken ergänzen | mittel | Prompt ist **eingefroren**; eine neue Fassung braucht eine neue Messung (wie Stufe 3) und LLM-Kontingent — erst sinnvoll, wenn das Merkmal **deterministisch** trägt (U2: das LLM fügt den Zuständen bisher nichts hinzu) |
| **Ausstieg/Führung** | Ziel vor dem Widerstand, Stop unter der Unterstützung | mittel | eigene Frage; Stand Führung (E-165): Teilmitnahme L belegt, Nachlauf/Notbremse knapp nicht |
| **Trendfolge als eigenes Geschäft** (M-C trägt; absolut nur mit Änderung von F-B) | Spot/Watchlist: halten, solange die eigene 14-T-Richtung positiv ist — passt zu Strang 2 (Spot) und zur „Führung je Bestand“, **nicht** zur 24-h-Gegenbewegung der REGEL0 (die ist das Gegenteil: Umkehr) | mittel | eigener Strang, eigene Erfolgsmessung (E-169: mehrere Regeln je Lage) |
| **Trendfolge als Gewicht an REGEL0** (M-C trägt gegen die Drift) | Einstiege in Assets mit positiver 14-T-Richtung bevorzugen | klein | erst nach eigener Vorab-Messung auf den REGEL0-Einstiegen; fachlich passt ein 7-T-Horizont nicht zum 24-h-Hebel |

## 6. Einordnung am Scheideweg

Kandidaten für neue Wege: **W-IX Marken/runde Zahlen (M-A, M-B)** und **W-X Trendfolge (M-C)**.

⚠️ **Das ist keine Auslegungsfrage, sondern braucht deine ausdrückliche Entscheidung:** E-156 hat die Suche nach einem
Einstiegsvorsprung mit freien Daten **abgeschlossen** — neue Einstiegsmessungen nur bei **neuer Information**, und das heißt dort
wörtlich: eine **neue freie Quelle** oder eine **Regeländerung durch dich**. E-170 F-C: Kandidaten nur aus neuer Information. Dazu
2.650: weitere Kursmerkmale werden nicht mehr gemessen. Neue **Fragen** an vorhandene Kurse sind nach diesem Wortlaut **keine** neue
Information. Gemessen wird also nur, wenn du E-156 für diese Fragen ausdrücklich öffnest — mit dem Risiko, das E-155 benennt
(*„weitere Einstiegsmessungen wären Mehrfachtesten“*); die Torreihenfolge in §4 begrenzt es, beseitigt es aber nicht.

**Dafür spricht:** Fall 4 hat den Engpass bei der Asset-Information zum Einstieg gezeigt, und die REGEL0-Einstiege wurden **nie**
gegen Marken gemessen (M-B); runde Zahlen sind ganz neu. **Dagegen spricht:** fast alle Nachbarfragen sind bei uns schon ohne Befund
gemessen (§2), und die Forschung belegt eher den Mechanismus als einen Ertrag.

## 7. Quellen

S/R und runde Zahlen: Osler 2000, FRBNY EPR 6(2) [V] · Osler 2002, FRBNY SR 150 [V] · Osler 2003, J. Finance 58(5), doi:10.1111/1540-6261.00588 [A] ·
Kavajecz 2004, RFS 17(4) [A] · Bhattacharya/Holden/Jacobsen 2012, Mgmt. Sci. 58(2), doi:10.1287/mnsc.1110.1364 [V] · Brock/Lakonishok/LeBaron
1992, J. Finance 47(5) [A] · Sullivan/Timmermann/White 1999, J. Finance 54(5), doi:10.1111/0022-1082.00163 [V] · Neely/Weller/Ulrich 2009,
JFQA 44(2) [S] · Urquhart 2017, Econ. Letters 159, doi:10.1016/j.econlet.2017.07.035 [A] · Fonseca/Pacheco/Lobão 2019/20, Rev. Behav. Finance
12(2) [V] · Corbet/Eraslan/Lucey/Sensoy 2019, Fin. Res. Letters 31, doi:10.1016/j.frl.2019.04.027 [V] · Gerritsen et al. 2020, FRL 34 [A] ·
Hudson/Urquhart 2021, Ann. Oper. Res. 297 [S] · Deprez/Frömmel 2024, IREF 93 [A] · Chung/Bellotti 2021, arXiv:2101.07410 [A] ·
Hu/McInish/Miller/Zeng 2019, FRL 28 [A] · Lo/Mamaysky/Wang 2000, J. Finance 55(4) [A] · Batchelor/Ramyar 2006, Cass [S].

Trendfolge und Hochs: Moskowitz/Ooi/Pedersen 2012, JFE 104(2), doi:10.1016/j.jfineco.2011.11.003 [V] · Hurst/Ooi/Pedersen 2017, JPM 44(1) [V] ·
Huang/Li/Wang/Zhou 2020, JFE 135(3), doi:10.1016/j.jfineco.2019.08.004 [A] · Kim/Tse/Wald 2016, J. Fin. Markets 30 [A] · Liu/Tsyvinski
2021, RFS 34(6), doi:10.1093/rfs/hhaa113 [V] · Liu/Tsyvinski/Wu 2022, J. Finance 77(2) [V] · Dobrynskaya 2023, J. Alt. Inv. 26(1) [A] ·
Grobys/Sapkota 2019, Econ. Letters 180 [S] · Tzouvanas/Kizys/Tsend-Ayush 2020, Econ. Letters 191 [S] · Han/Kang/Ryu (Arbeitspapier) [S] ·
George/Hwang 2004, J. Finance 59(5), doi:10.1111/j.1540-6261.2004.00695.x [A] · Jia/Simkins/Yan/Zhang/Zhao 2026, JBF 182 [A].

## 8. Gegenprüfung (17.11.2026, unabhängig, nur lesend)

Ein Prüfer ohne Beteiligung am Entwurf hat Fakten, Daten und Methodik gegen die Quellen geprüft. Die Muss-Punkte habe ich an der
Quelle nachgesehen (`Konzept_Bewertungsstufe_29_08.md` Z. 589–601, Umbauplan Kap. 12.8, `Recherche_Ergaenzung_26_10.md` Z. 28,
E-165, E-170 F-C, REGISTER_Befunde 2.648/2.650) und bestätigt.

| Punkt | Befund | geändert |
|---|---|---|
| Muss 1 | „52-Wochen-Hoch nie gemessen“ falsch — 29.08. gemessen, trägt nicht; dazu Allzeithoch (Kap. 12.8, Spot) | §0, §1.5, §2, §4 (aus der Familie) |
| Muss 2 | Trendfolge schon geprüft: Kap. 12.8 Trend 20/60/250 T; TSMOM 1–7 T in E-129 aus der Literatur verworfen | §0, §1.5, §2 |
| Muss 3 | „neue Information im Sinn von E-156“ widerspricht dem Wortlaut (neue freie Quelle oder Regeländerung), E-170 F-C | §6 — jetzt ausdrückliche Nutzerentscheidung |
| Muss 4 | „E-165: Führung trägt nicht“ falsch — Teilmitnahme L belegt | §5 |
| Muss 5 | `niveaus_werte` nur halb ohne Vorgriff (`_gefegt`) | §3 |
| Muss 6 | Stundenkerzen am Desktop enden 01.10. — Menge c braucht eine NB-Kopie | §3 |
| Soll | Holm-Familie nicht fest → Torreihenfolge; 2.648/2.650 fehlten; M-C absolut = Markt-Timing → Entscheid gegen die Drift, Tagesblöcke, Selbsttest; M-A-Parameter vorab; Kap. 105/108.3/108.4 genauer; `pruefe_ohne_widerstand` laufen lassen; Deprez/Frömmel; Ampel-Wortlaut Elliott; Menge c 20.069/19.453 | alle eingearbeitet |
| bestätigt | Kap. 104–115-Zahlen, Methodik 2.74/2.21.4, `marken` in 0.1e/0.2, `momentum`-Kandidaten, 2.604, E-133/E-151/F-B, Daten (537/538 Symbole, 174 eingestellt, Referenzmenge 10.732/127), Regel-3-Zuordnung, Forschungszahlen in Stichproben (Osler, Corbet, STW p 0,322, Fonseca, Liu/Tsyvinski) | – |

# IA — Indikator-Architektur: welche Indikatoren, wie sie zusammenhängen, was je Horizont geht (ab 18.12.2026)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md). Auftrag: **E-304** (Nutzervorgabe), Reihenfolge **E-305** (vor IK-2).
> Vorgänger: [`Voranalyse_IK_Intelligente_Komponente_18_12.md`](Voranalyse_IK_Intelligente_Komponente_18_12.md) §8 (Lücken G1–G17),
> [`Voranalyse_M_Marktlage_15_12.md`](Voranalyse_M_Marktlage_15_12.md) (Definitionen E-277–E-282), [`Messplan_Indikator_Atlas_23_10.md`](Messplan_Indikator_Atlas_23_10.md) (E-135).

**Fassung 1, 18.12.2026.** P2: Recherche, Voranalyse, Abstimmung — **keine Messung** (E-216). Zahlen zu Fallzahlen sind Vorzählungen (ergebnisfrei).

**Auftrag (Nutzer 18.12., E-304, Kern):** *„es müssen relevante Indikatoren wie Geldmenge und Ausweitung mit den anderen Faktoren korrellieren oder
nicht, BTC und Krypto hängen aktuell jedenfalls stark an der verfügbaren Geldmenge und dem Umfeld. Wenn wir das nicht schaffen ist auch das
Dashboard mit Bewertung nicht umsetzbar … den aktuellen, kurzfristigen, mittelfristigen und längeren Zeitraum in die "Zukunft"(Wahrscheinlichkeit)
zu sehen. Bei größeren Änderungen müssen diese angepasst werden. Du musst aus tausenden von Indikatoren etc. jene finden die wir benötigen diese in
Abhängigkeit bringen (fachlich) und ob wir diese kostenfrei und rechtlich unproblematisch nutzen können.“*

---

## §1 Wo wir stehen (Bestand, nur gelesen)

### 1.1 Was wir zu Geldmenge und Krypto schon gemessen haben — genau gelesen

| Befund | Was er sagt | was er **nicht** sagt |
|---|---|---|
| **E-104** (14.10.) Makrokanäle K1–K9 → BTC/Altcoins | 0 von 60 belegt, Urteil **„nicht entscheidbar“**: die Anlage war zu grob (gepflanzt +42 % nur in 23 % gefunden). Beste Kandidaten: Netto-Liquidität kurz, Dollar kurz | nicht „kein Zusammenhang“ |
| **E-135 T1** (23.10.) Vorlauf vor BTC-Wenden | kein Makrokanal läuft voraus; einziger Grenzfall Fear & Greed (E-141) | nichts über Gleichlauf oder Verteilungsränder |
| **E-135 T2** Geldausweitung als Voraussetzung (US-M2, Netto-Liquidität, Bilanzen Fed + EZB + BoJ in USD) | nach E-141 nur **Beschreibung**: der Zyklus 2022–25 (× 7,9) lief bei schrumpfenden Bilanzen; Niveau-Unterschied bei der Netto-Liquidität (+37 % gegen +17 % über 90 T) | kein Messbefund in beide Richtungen |
| **M §9.2 / E-282** Gleichlauf | BTC–Nasdaq im Wochentakt 2026 r +0,42 (n 49); gepoolt +0,27; kein Vorlauf | — |

**Lesart:** Deine These *„BTC hängt an der Geldmenge“* ist **weder bestätigt noch widerlegt** — unsere Anlage konnte sie nicht auflösen. Gemessen
wurde **nie**: die Liquidität **wechselkursbereinigt** (getrennt vom Dollar), China, Breitgeld außerhalb der USA, und die Wirkung auf die
**Verteilungsränder** statt auf Wendepunkte. Genau dort setzt IA an.

### 1.2 Was die Literatur dazu sagt (Recherche 18.12., Quellen §9)

- **Belegt (begutachtet):** US-Geldpolitik treibt einen **globalen Faktor** riskanter Anlagen über Monate (Miranda-Agrippino/Rey, REStud 2020);
  der **Dollar ist der Preis der globalen Liquidität** (Bruno/Shin REStud 2015; Avdjiev u. a. AER: Insights 2019); Lockerung senkt die
  Risikoaversion nach rund 6 Monaten (Bekaert u. a. JME 2013); Finanzbedingungen verschieben vor allem den **unteren Rand** (Adrian u. a. AER 2019).
- **Nur Praxis, nicht belegt:** „Global M2 läuft BTC 10–13 Wochen voraus“ — kein Vorlauftest in der Hauptquelle, Versatz frei gewählt, Gegenbefund
  „BTC dreht zuerst“; die hohe Niveaukorrelation (0,94) zweier Trendreihen ist kein Beleg (Scheinregression, Granger/Newbold; Ferson u. a. JF 2003).
- **Wichtig für die Konstruktion:** „Global M2 in USD“ enthält mechanisch einen **umgekehrten Dollarindex** (steigt EUR/USD um 10 %, wächst Euro-M2
  in USD um 10 %, ohne neues Geld). Die BIS rechnet das heraus, die Praxisreihen nicht. *„BTC folgt Global M2“* heißt also zum Teil *„BTC folgt dem
  schwachen Dollar“*.
- **Fazit der Literatur:** Liquidität ist belegt als **Lage- und Verteilungsfaktor** über Monate (Risikoappetit, Dollar, Kredit), **nicht** als
  Zeitgeber für BTC-Wenden. Das deckt sich mit E-104/E-135.

### 1.3 Datenlage (Bestand und Recherche)

- Am NB läuft außer den USA **keine Region** (M §4.1); fremdes M2 seit 17.10. eingefroren; EZB-/BoJ-Bilanz und Wechselkurse nur am Desktop.
- **Auf FRED tot** (geprüft 18.12.): M2 Eurozone (letzter Wert 03/2017), China (08/2019), Japan (02/2017), UK-M3 (11/2023) — die OECD/IMF-Altreihen
  sind eingefroren. Aktiv: WALCL, WDTGAL, RRPONTSYD, M2SL, ECBASSETSW, JPNASSETS, DEXUSEU/DEXJPUS/DEXCHUS, DTWEXBGS, DFII10, VIXCLS, NFCI.
- **Neue Wege:** EZB-Datenportal (EZ-M2, API ohne Schlüssel), BoJ-API seit 18.02.2026, IMF-Datenportal (IFS seit 2025 auf MFS verteilt).
- **Gesperrt per robots.txt:** pbc.gov.cn (`Disallow: /`) und der CSV-Endpunkt der BoE — automatisch nicht zulässig.
- ⚠ TGA: **WDTGAL** (Mittwochsstand) nicht mit WTREGEN (Wochenschnitt) mischen; RRP in Mrd. (× 1000). Der HY-Aufschlag (ICE) hat auf FRED nur noch
  3 Jahre — Ersatz **EBP** (Fed, ab 1973, wird monatlich ganz revidiert) und NFCI.

---

## §2 Auswahlkriterien (fachlich vorgegeben)

Aus der Gesamtmenge (Bestand ≈ 75, Referenz ≈ 50, Liquidität ≈ 20 Reihen) kommt eine Reihe ins **Kernset**, wenn sie alle Kriterien erfüllt:

| # | Kriterium | Prüft |
|---|---|---|
| A1 | **Wirkungsweg** in der Abhängigkeitskarte (§3) — ohne Platz in der Karte keine Aufnahme | Fachlichkeit |
| A2 | **Beleg** mindestens Notenbank-/BIS-/IWF-Arbeit, begutachtete Literatur, eigene Messung **oder** sie ist Teil einer Definition aus M (E-277–E-282) | keine Praxis-Mythen als Kern |
| A3 | **kostenfrei** (Projektregel) | — |
| A4 | **rechtlich unproblematisch** für automatisierten privaten Abruf ohne Weitergabe (§6) | Lizenz, Bedingungen, robots.txt |
| A5 | **Echtzeitstand**: Veröffentlichungsdatum bekannt; bei revidierten Reihen Vintages (ALFRED) oder Kennung „revidiert“ | kein Vorgriff (E-281) |
| A6 | **Historie** reicht für den Horizont, für den sie gebraucht wird (§5) | Messbarkeit |
| A7 | **nicht doppelt**: je Wirkungsweg **eine Hauptreihe**, weitere nur als Unterzeile | Verdichtung statt Unmengen |

Was ausscheidet, bleibt **Information** (Unterzeile, Recherche) oder **Lücke** mit Grund — nichts verschwindet still.

---

## §3 Die Abhängigkeitskarte

### 3.1 Sieben Ebenen, von der Quelle zur Wirkung

| Ebene | Frage | Hauptreihen (Kernset-Vorschlag) |
|---|---|---|
| **E1 Liquidität (Menge)** | Wie viel Geld ist im System, und wächst es? | US-Netto-Liquidität (WALCL − WDTGAL − RRP), **G3-Bilanzen wechselkursbereinigt** (Fed + EZB + BoJ), Breitgeld je Raum in Landeswährung (US, EZ, JP; China über IMF oder Lücke), Stablecoin-Menge (Krypto-eigene Liquidität), BIS-GLI (nur lang) |
| **E2 Preis der Liquidität** | Was kostet Geld, wie knapp ist der Dollar? | Zinsrichtung je Notenbank (E-280), Realzins 10 J (DFII10), **breiter Dollar** (DTWEXBGS), **Wechselkurseffekt** der G3-Bilanzen (eigener Faktor), Zinskurve 10J–3M |
| **E3 Kredit und Stress** | Fließt Kredit, oder klemmt es? | EBP, NFCI, OFR FSI (USA + übrige Länder), EZB CISS, SOFR − IORB |
| **E4 Risikoappetit** | Nehmen Anleger Risiko? | VIX, Risk-on/off je Region (E-280: 200 T + Schwankungsdrittel), Aktien-Leitreihen |
| **E5 Konjunktur** | Wohin läuft die Wirtschaft? | OECD-CLI-Phase je Region (E-281), Sahm-Regel |
| **E6 Schocks und Politik** | Was kommt von außen? | Schock/Krise/Energie (E-279), EPU/GPR/TPU je Region, Termine (V38) |
| **E7 Krypto-intern** | Wo steht der Kryptomarkt selbst? | Kryptophase (E-278), Hebelstand (Funding, OI), DVOL, Fear & Greed, q-Bodenzone, Season-Ampel, BTC-Dominanz |

### 3.2 Die Pfeile (Wirkungswege mit Beleg)

| Weg | Richtung, Horizont | Beleg |
|---|---|---|
| **E1 → E4** | mehr Liquidität → mehr Risikoappetit, **Monate** | B (Miranda-Agrippino/Rey; Bekaert u. a.: ~6 M) |
| **E2 ↔ E1** | starker Dollar = knappe globale Liquidität, **gleichzeitig** | B (Bruno/Shin; Avdjiev u. a.) |
| **E1/E2 → E3** | Straffung → Spreads steigen, Kredit über Grenzen schrumpft, Monate | B |
| **E3 → Ränder** | Stress verschiebt den **unteren** Rand der Verteilung, kaum den oberen | B (Adrian u. a. 2019) |
| **E4 ↔ E7** | Krypto läuft seit 2020 mit Aktien (BTC–S&P 0,01 → 0,36), Spillover in beide Richtungen | N (IWF 2022/2023) |
| **E2 → BTC** | Geldpolitik wirkt je Notenbank verschieden (EZB-Straffung senkt BTC; US-Straffung uneinheitlich) | B (Karau JIMF 2023) |
| **E7 → Krypto-Ränder** | hoher Hebel/Carry vor Crashs | N (BIS WP 1087) |
| **E1 → BTC direkt** | „Global M2 führt BTC“ | **nur X** — als **Prüffrage** in die Karte, nicht als Pfeil |
| **E2 → Gold** | Realzins ↔ Gold | B bis 2021; **seit 2022 gebrochen** (Notenbankkäufe; E-106) |
| **E6 → E4** | Schock → Risk-off, Tage | eigene Definitionen E-279 |
| **E5 → Aktien lang** | Rezessionen kosteten den Nasdaq 24–68 % | eigene Beschreibung E-135 T3 |

**Anpassung bei Brüchen (Nutzervorgabe 3):** Jeder Pfeil bekommt einen **Bruch-Wächter** (IK §8.3, Schicht 2); bricht ein Weg, ordnet der
Zusammenhangs-Analyst ein (E-304); die Zahlen werden **rollierend** neu geschätzt, Fensterlänge nach Pesaran/Timmermann (Mittelung über
Fensterlängen statt einem festen Fenster).

---

## §4 Die Kernfrage des Nutzers — so wird sie messbar (Kandidaten für den Messplan P3)

| # | Frage | warum anders als E-104 | Horizont | Prüfweg |
|---|---|---|---|---|
| **IA-1** | Trägt die **echte** Liquiditätsänderung (G3 wechselkursbereinigt, US-Netto-Liquidität) für BTC/Krypto und Nasdaq — getrennt vom **Dollar**? | E-104 vermischte beides; hier zwei getrennte Faktoren | 1 T–1 M | Verteilung (Quantile/Ränder) je Zustand, **Surrogat-Nullwelt N2 nach R-R14** (träge Makroreihen; N1 fiel bei E-104 im Selbsttest), Selbsttest; **R-R11: zuerst E-104 reproduzieren** |
| **IA-2** | Verschiebt **Kreditstress** (EBP/NFCI/OFR) den **unteren Rand** bei Krypto wie bei Aktien? | E-104 maß den Mittelwert, die Literatur sagt: der Rand bewegt sich | 5 T–1 M | Quantilsvergleich, zweiseitig |
| **IA-3** | Liquidität als **Lage** (Ausweitung/Abbau, E-279/E-280) → Wahrscheinlichkeit „Kurs höher in 1 M“ je Asset | Zustand statt Wende | 1 M | bedingte Häufigkeit mit Band, kalibriert (Brier) |
| **IA-4** | Mittlerer Horizont über **Multiasset** (Nasdaq 3 M: 74 Blöcke, 6 M: 37) und Krypto nur gepoolt je Asset | BTC allein ist ab 3 M nicht messbar | 3–6 M | wie IA-3, nur wo ≥ 20 Blöcke |
| **IA-5** | Bruch-Wächter je Pfeil (Schwelle, Fehlalarm) | neu | laufend | Selbsttest vor dem ersten Blick |

Reihenfolge: K (E-264). Jede Zeile bekommt beim P3-Start die volle Machbarkeitszeile (E-265).

---

## §5 Wahrscheinlichkeit je Horizont — was ehrlich geht

Block = max(15 T, 3 × Horizont), unter 20 Blöcken kein Befund (Messnorm). Vorzählung aus M §8.6 (Obergrenzen — E-265 zählt Blöcke **mit Fall**):

| Horizont | BTC | Nasdaq / Aktien | was das Dashboard zeigt |
|---|---|---|---|
| **aktuell** | — | — | **Zustand** je Ebene E1–E7 (Fakt), Änderungen, Brüche |
| **kurz** (1 T–1 M) | 221 → 36 Blöcke | 1.359 → 223 | **Wahrscheinlichkeit mit Band**, sobald die Messung trägt (IA-1 bis IA-3) |
| **mittel** (3–6 M) | 12 / 6 — **kein Befund** | 74 / 37 | Aktien/Öl: Wahrscheinlichkeit möglich; Krypto: **Rückblick mit Fallzahl** („in 3 von 4 Fällen …“), gekennzeichnet *keine Wahrscheinlichkeit* |
| **lang** (Zyklus) | 3 | 18 (12 M, **kein Befund**) | **Szenarien** mit Rückblick und Wirkungsweg; Einordnung durch den Analysten (ungeprüft) — **nie** eine Prozentzahl |

⚠ **Überlappende Fenster täuschen:** wer 6-M-Renditen täglich rollt, hat nicht mehr Fälle, sondern dieselben öfter — die Signifikanz wird
„greatly overstated“ (Boudoukh u. a. RFS 2008). Deshalb Blöcke, nicht Tage.

---

## §6 Rechtsprüfung je Quelle (18.12., Bedingungen und robots.txt gelesen; Einordnung, keine Rechtsberatung)

**Ergänzt durch E-330 (19.12.):** neue Quellen und der Maßstab „unklare Regel = auslegen, ausdrückliches Verbot = draußen“ stehen in der [Quellenkarte](Indikatorenliste_Geruest_19_12.md) §8.

Rahmen: privat, nicht kommerziell, ein Nutzer in Österreich, automatischer Abruf, **lokale Speicherung**, keine Weitergabe. Wer eine API nutzt,
akzeptiert ihre Bedingungen als Vertrag — sie wiegen hier schwerer als das Urheberrecht (Zahlen als Fakten sind meist nicht geschützt,
Datenbanken über §§ 76c ff. UrhG; Text- und Data-Mining nach § 42h UrhG nur ohne maschinenlesbaren Vorbehalt wie robots.txt).

### 6.1 Der wichtigste Befund: FRED verbietet das Speichern

FRED-Bedingungen (fred.stlouisfed.org/legal/, Abschnitt „Prohibitions“, Buchstabe p — wörtlich gelesen): ohne vorherige schriftliche Zustimmung
der Bank darf man FRED-Inhalte nicht speichern, cachen oder archivieren und nicht in eine Datenbank übernehmen. Erlaubt ist nur Ansehen,
Herunterladen und Drucken für den persönlichen, nicht kommerziellen Gebrauch. Die API gehört nach der Begriffsbestimmung zu den „FRED Services“.

**Folge:** Das System speichert heute FRED-Reihen in SQLite (Makro-Lage, Messbasis). Das widerspricht dem Wortlaut. Realistische Folge eines
Verstoßes ist die Sperre des Schlüssels, keine Rechtsfolge (wie E-202 bei Gemini) — aber „rechtlich unproblematisch“ (E-304) ist es nicht.

**Der saubere Weg ist vorhanden:** Die meisten Kernreihen sind **Werke der US-Regierung bzw. der Notenbanken** und dort direkt abrufbar — die
FRED-Bedingungen regeln den Dienst FRED, nicht die Daten der Primärquelle.

### 6.2 Urteil je Quelle

| Quelle | Urteil | Auflage / Grund |
|---|---|---|
| **US Treasury fiscaldata** (TGA u. a.) | ✔ unproblematisch | gemeinfrei, offene API |
| **NY Fed** (RRP, GSCPI) | ✔ mit Auflage | automatischer Zugriff ausdrücklich erlaubt; ©-Hinweis |
| **Fed Board Data Download** (H.4.1 Bilanz, H.6 M2, H.10 Wechselkurse/Dollar, EBP) | ◐ befristet | gemeinfrei (Disclaimer gelesen), keine robots.txt; **Programm endet 31.03./01.07.2027**, danach XML je Veröffentlichung (§6.4) |
| **US Treasury Zinskurven** (Realzins) | ◐ voraussichtlich unproblematisch | gemeinfrei; nicht eigens geprüft |
| **CFTC COT** | ✔ | gemeinfrei; SODA-Pfad nutzen (OData per robots gesperrt) |
| **EIA** | ✔ mit Auflage | kostenloser Schlüssel (legst du an) |
| **BIS** | ✔ mit Auflage | Quellenangabe |
| **OECD** (CLI) | ✔ mit Auflage | Quellenangabe, ~60 Abrufe/Stunde; Bedingungen nur aus Suchauszug |
| **Eurostat** | ✔ mit Auflage | Quellenangabe; neuer API-Pfad |
| **BoJ** | ✔ mit Auflage | Quellenangabe; API-Hinweis (PDF) selbst lesen |
| **SNB** | ✔ mit Auflage | nur nicht kommerziell (trifft zu) |
| **EPU, GPR, TPU** | ✔ mit Auflage | CC BY 4.0, Namensnennung |
| **GDELT** | ✔ mit Auflage | Zitierung |
| **OFR FSI** | ◐ mit Auflage | Zitierempfehlung, Haftungsausschluss; robots.txt sperrt nur Nebenpfade (§6.4) |
| **alternative.me** (Fear & Greed) | ✔ mit Auflage | Quelle neben der Anzeige |
| **DefiLlama** | ✔ mit Auflage | nur die offizielle API |
| **Coin Metrics Community** | ✔ mit Auflage | CC BY-NC 4.0; einzelne Metriken werden eingestellt |
| **Bitpanda** (eigenes Konto) | ◐ voraussichtlich | API-Bedingungen (PDF) selbst lesen |
| **FRED / ALFRED** | ⚠ **unklar** | Speicherverbot §6.1; Drittreihen (ICE, Moody's, S&P) zusätzlich eingeschränkt |
| **EZB-Datenportal** | ◐ mit Auflage | Lizenz frei mit Quelle; robots.txt (gilt per 301 auch für data-api) sperrt die Kennungen python-requests, curl u. a., erlaubt `*` auf /service/ → **eigene ehrliche Programmkennung** (keine Tarnung als Browser); heutiger Betrieb sendet die gesperrte Kennung (§6.4 c4) |
| **Chicago Fed** (NFCI) | ⚠ unklar | Wiedergabe nicht zum „private gain“ — Auslegungsfrage |
| **IMF** | ⚠ unklar | automatische Massendownloads verboten; kleine gezielte Abrufe vertretbar |
| **Binance** | ◐ mit Auflage | Bedingungen gelesen (§6.5 d): private Nutzung gedeckt, robots.txt ist Vertragsbestandteil → nur `data-api.binance.vision`, `fapi`, Archiv (Backtesting); `/bapi` und `api.binance.com` nicht; MiCA-Ausfallrisiko |
| **Deribit** | ◐ | Membership Terms „personal use“ (aus Auszug, nicht an der Quelle gelesen) |
| **CoinGecko** | ⚠ unklar | Demo: Quellenangabe; Speichern nur mit 24-h-Erneuerung — Langzeit-Historie passt nicht |
| **Farside** (ETF-Flüsse) | ⚠ unklar | kein Recht eingeräumt |
| **BoE** | ✖ automatisch nein (IADB) | robots.txt sperrt den CSV-Export der IADB (`/boeapps/iadb`, `ShowChart.asp`, `_iadb-FromShowColumns.asp`) → von Hand oder über BIS; **nicht gesperrt:** die Zinskurven-Dateien (`/-/media/…/yield-curves/`, z. B. OIS), gelesen 18.12. (IK §4.2.3) |
| **PBoC** | ✖ automatisch nein | robots.txt `Disallow: /` → BIS, IMF (klein) oder von Hand |
| **WGC Goldhub** | ✖ automatisch nein | Scrapen untersagt → von Hand |
| **Google Trends** | ✖ | keine offene API → Alpha-Antrag oder von Hand |
| **Yahoo** | ✖ | bestätigt E-204 |

### 6.3 Folge für das Kernset

- **E1 Liquidität** ist **sauber baubar** aus Primärquellen: Fed Board (Bilanz, M2, Wechselkurse), fiscaldata (TGA), NY Fed (RRP), BoJ (Bilanz,
  M2), DefiLlama (Stablecoins), BIS (GLI); offen nur **EZB** (robots-Frage) und **China** (Lücke, BIS/IMF klein).
- **E2/E3/E4** über Fed Board, Treasury, OFR, BIS, OECD (Treasury-Zinskurven ◐, OECD nur Suchauszug — vor dem Bau nachlesen); NFCI und VIX nur mit
  Zitierung (über FRED → §6.1). **VIX** sind Cboe-Drittdaten; **SAHMREALTIME** ist eine eigene FRED-Reihe ohne Primärquelle (selbst aus der
  Arbeitslosenquote rechnen).
- **Fed Board** (Disclaimer am 18.12. gelesen): gemeinfrei, *„may be copied and distributed without permission“*, Quelle zitieren → ✔ **mit
  Auflage** (robots.txt vor dem Bau prüfen).
- **E7 Krypto** hängt an **Binance** (Kurse, Funding, OI) — die Bedingungen für den Betrieb sind ungeklärt; das betrifft den **ganzen heutigen
  Betrieb**, nicht nur IA.

### 6.4 Nachprüfung 18.12. (Nutzerfrage: trifft uns das in Österreich? gibt es Ersatz?) — die Quellenkarte

**Nutzer 18.12.:** *„Gibt es alternativen zu FRED, prüfe erneut ob uns das auch trifft als Privatperson in Österreich - z.B. wir dürfen in Ö kopien
machen, was liefert FRED und bekommen wir das woanders, etc. du bist der Experte für die Lösung.“* Drei unabhängige Recherchen (Recht AT/EU,
Ersatz USA, Ersatz international), je Quelle Bedingungen + robots.txt gelesen, ein Probeabruf ohne Schlüssel. **Keine Rechtsberatung.**

**a) Trifft es uns? — Ja, über den VERTRAG, nicht über das Urheberrecht.**

| Frage | Befund | Sicherheit |
|---|---|---|
| Privatkopie § 42 UrhG | gilt **nicht** für Datenbanken, deren Elemente einzeln elektronisch zugänglich sind (§ 40h, § 76d Abs 3 UrhG) | belegt (RIS) |
| Datenbankschutz für FRED in AT | nur für Hersteller aus EU/EWR bzw. über Staatsverträge (§ 99c UrhG, RL 96/9 Art. 11) — die St. Louis Fed hat ihn hier wohl **nicht**; einzelne Zahlen sind Fakten | belegt / Abkommen offen |
| Die Zahlen selbst | Fed Board, BLS, EIA, Treasury: **gemeinfrei** (17 USC 105, eigene Hinweise) | belegt |
| FRED-Bedingungen | Speicher-/Datenbankverbot ohne schriftliche Zustimmung gilt **ausdrücklich auch für gemeinfreie Reihen** und bei persönlicher Nutzung; angenommen durch Nutzung bzw. API-Schlüssel; Recht von Missouri; Folge: Lizenz endet, Zugang gesperrt, „alle Kopien vernichten“, weitere Ansprüche vorbehalten. Zusätzlich verboten: Nutzung für „development … of any software program“ (Reichweite offen) | belegt |
| Gilt so eine Klausel in der EU? | ja, bei ungeschützter Datenbank ist eine Vertragsbeschränkung zulässig (EuGH C-30/14 Ryanair) | belegt (aus zweiter Hand) |

**Folge:** Die Privatkopie hilft nicht, und „nur im Speicher rechnen“ ist wegen der Software-Klausel nur eine Auslegung. **Sauber ist: dieselbe Zahl
bei der Urquelle holen.** Und das geht — **FRED ist fast überall nur Weiterreicher.**

⚠⚠ **Gegenprüfung 18.12., an der Quelle bestätigt:** Die Fed **schafft ihr Data Download Program ab** — „Build Your Package“ seit 12.11.2026 weg,
vorgefertigte Pakete und deren Adressen enden am **31.03.2027**, die Seite am **01.07.2027**
(federalreserve.gov/datadownload, /data/ddp-retirement-frequently-asked-questions.htm). Danach bleiben **XML-Dateien je Veröffentlichung** auf den
Release-Seiten (gemeinfrei, keine robots.txt; *„XML files for each release will remain available“*, werden bei jedem Update überschrieben). Für
„automated retrieval“ verweist die Fed **selbst auf die FRED-API** — deren Bedingungen das Speichern verbieten. **Die Urquelle schickt uns also
zu FRED zurück.**

**b) Die Quellenkarte** (✔ Abruf + Speichern erlaubt · ◐ mit Auflage · ✗ kein sauberer Weg)

| Reihen heute über FRED | Urquelle / Ersatz | Urteil |
|---|---|---|
| FEDFUNDS, DFF/EFFR | **NY Fed Markets API** (EFFR täglich) | ✔ |
| DGS2, DGS10, DFII10, 3 M; T10Y2Y, T10Y3M, T10YIE selbst rechnen | **Treasury** Par Yield / Real Yield Curve (nominal ab 1990, real ab 2003) | ✔ |
| WALCL · M2SL · DTWEXBGS + DEX-Kurse · INDPRO · DRTSCILM · THREEFYTP10 · EBP | **Fed Board**: bis 31.03.2027 Data Download, danach nur **XML je Veröffentlichung** (Format/Historie je Datei vor dem Bau prüfen) bzw. Einzeldateien (Kim-Wright, EBP); DEX-Kurse auch EZB-Referenzkurse (◐) | ◐ befristet |
| RRPONTSYD, EFFR, SOFR | **NY Fed Markets API** (*„Download, store, and use Content“*) | ✔ |
| WDTGAL (TGA täglich) · Zinskurven nominal/real | **Treasury** Fiscal Data (*„free, without restriction“*) · home.treasury.gov | ✔ |
| DCOILWTICO, DCOILBRENTEU | **EIA** (gemeinfrei) | ✔ |
| STLFSI4, NFCI (◐ „not for private gain“) | **OFR Financial Stress Index** täglich, mit Teilindizes Kredit/Volatilität/Finanzierung (Zitierempfehlung, Haftungsausschluss) | ◐ |
| BAA10Y (Moody's), BAMLH0A0HYM2 (ICE) | ✗ Fremdrecht → **GZ-Spread/Excess Bond Premium** (Fed Board, monatlich ab 1973, ganze Historie wird monatlich überarbeitet) + OFR-Kredit-Teilindex (täglich). ⚠ Den HY-Aufschlag hast **du** am 24.10. gewählt — ein Ersatz ist deine Entscheidung (P3) | Ersatz = Nutzerentscheidung |
| VIXCLS (Cboe) | ✗ (*„one copy … personal“*, kein Speichern) → OFR-Volatilitäts-Teilindex oder eigene Schwankung | ✔ Ersatz |
| NASDAQCOM, SP500, NIKKEI225 | ✗ Indexrechte → ETF-Kurse über Bitpanda (E-207, Historie kurz). Der OECD-Aktienkursindex ist ein breiter Monatsindex, **kein Nasdaq-Ersatz** (§10.5 und `NASDAQ_MEDIAN_M` wären neu zu messen, R-R11) | ✗ / Ersatz mit Neumessung |
| CPIAUCSL, CPILFESL, UNRATE, PAYEMS | **BLS** gemeinfrei, aber `api.bls.gov/robots.txt` = `Disallow: /`, www.bls.gov sperrt Skripte → **✗ automatisch, solange c7 offen ist**. Bleibt: Philadelphia Fed RTDSM (◐ „research purposes“, Monatsstände), von Hand, oder Zustimmung St. Louis Fed | ✗ / ◐ |
| FRED-Veröffentlichungskalender (CPI, NFP: `anlass_kalender.py`, `sichten_quellen.termine_fred`) | BLS-Terminplan automatisch gesperrt → **Jahrestabelle von Hand** (einmal je Jahr) | ✔ von Hand |
| WTISPLC ab 1900 (`krypto/makro_analog.py`) | EIA erst ab 1986 → längere Historie nur über FRED-Zustimmung oder kürzen | ◐ |
| ALFRED-Datenstände (`sichten_quellen.fred_jahrgaenge`, 13 Sichten-Reihen) | nur RTDSM für 7 Kernreihen; frühere Stände für Nachmessungen sonst **verloren** | ◐ |
| SAHMREALTIME · USREC | selbst aus Arbeitslosenquote rechnen (Echtzeit aus RTDSM) · NBER-Daten als kleine Faktentabelle von Hand | ✔ |
| PCEPILFE · PERMIT, NEWORDER · ICSA | BEA/Census nur mit Gratis-Schlüssel (deine Registrierung) → Ersatz RTDSM PCONX; ICSA (DOL) sperrt Skripte → Hand/PDF | ◐ |
| GACDFSA066MSFRBPHI · RTDSM | Philadelphia Fed: *„informational, educational, and research purposes“* — private Analyse vertretbar | ◐ |
| EZB-Leitzinsen, -Bilanz, Euro-M2/M3, Kreditzinsen | **EZB-Datenportal** (freie Weiterverwendung mit Quelle) — robots.txt sperrt die Kennungen **python-requests, curl …**; erlaubt mit eigener ehrlicher Programmkennung · Leitzinsen auch **BIS** ✔ | ◐ |
| BoJ-Zins, -Bilanz, Japan-M2 | **BoJ-API** (seit 18.02.2026, ohne Schlüssel) | ✔ |
| BoK-, BoE-, PBoC-, SNB-Leitzins · Zentralbankbilanzen · globale Liquidität | **BIS** (*„use … is unrestricted“* mit Quelle) · SNB-API · BIS-GLI | ✔ |
| Renditen DE/IT · GB/JP · OECD-CLI je Land | **Eurostat** ✔ · **OECD** (= FRED-Urquelle; Bedingungsseite sperrt Bots → Wortlaut einmal im Browser lesen) | ✔/◐ |
| China-M2 | nur **IMF** (Einzelreihen, kein Massenabruf) | ◐ |
| BoE täglich, DBnomics, Nikkei, BoK-ECOS | robots.txt sperrt bzw. Lizenz/Schlüssel | ✗ |
| CBBTCUSD | nicht nötig (BTC über Binance/Bitpanda) | — |

**c) Was daraus folgt (fachlich):**
1. **Dauerhaft sauber ohne Konto:** NY Fed (Zinsen, RRP), Treasury (Renditen, TGA), EIA (Öl), BIS, BoJ, Eurostat, SNB; EZB mit eigener Kennung.
   **Befristet bzw. brüchig:** Fed Board (Bilanz, M2, Dollar, INDPRO) nur noch als XML je Veröffentlichung. **Kein sauberer automatischer Weg:**
   CPI/Arbeitsmarkt (BLS sperrt), Nasdaq/S&P/VIX/HY (Rechte), lange Öl-Historie, ALFRED-Stände. Die Lücke liegt also mitten im Kern (CPI).
2. **Echtzeitstand:** ALFRED entfällt. Ersatz nur RTDSM (7 Kernreihen); `fred_jahrgaenge` (13 Reihen) verliert frühere Stände — darum legt künftig
   **jeder Abruf mit Abrufdatum** ab (eigene Datenstände).
3. **Zwei Stufen:** *Stufe 1* gleiche Zahl, andere Quelle (Fed Board, NY Fed, Treasury, EIA, BoJ, BIS) — der Wert ändert sich nicht, Nachweis durch
   Gleichheitsvergleich gegen den Bestand. *Stufe 2* Ersatzgrößen (OFR statt NFCI/VIX, EBP statt BAA/HY, OECD statt Nasdaq) — ändert Werte, also
   nach den Regeln für Betriebsänderungen (messen, Signalbilanz) — und wo du die Größe gewählt hast (HY-Aufschlag 24.10.), entscheidest du.
4. **Befund im heutigen Betrieb:** `api/macro.py` ruft die EZB mit der **Standardkennung von python-requests** ab — genau diese sperrt die robots.txt
   der EZB. Gehört ins NB-Bündel (eigene, ehrliche Kennung); `sichten_quellen.py` nennt sich „Mozilla/5.0 TradingInfoTool-Sichten“ — auch dort eine
   ehrliche Kennung ohne Browser-Vorspann. Außerhalb von FRED: Dollar-Index und VIX über **yfinance** laufen ohne Quellenschalter (gegen
   E-204: `kategorie_thesen.py:249`, `krypto/pipeline.py:429`) — ebenfalls ins NB-Bündel. Eastmoney (China-LPR) nutzt einen undokumentierten Token —
   Bedingungen vor P3 prüfen.
5. Der **gespeicherte FRED-Bestand** wird nach dem Neuaufbau aus den Urquellen gelöscht (nach Rücksprache); der Episoden-Atlas §10 wird dann aus den
   Urquellen nachgerechnet; für den Nasdaq gibt es keinen gleichwertigen Ersatz (→ Zustimmung oder Neumessung).
6. **Die Anfrage an die St. Louis Fed wird damit wertvoll:** sie würde genau die Lücke schließen (CPI, Fed-Board-Reihen nach 2027, lange Historien,
   ALFRED-Stände), und die Fed selbst verweist für automatischen Abruf auf FRED.
7. **Offen, eigene Vorlage (K-Punkt): robots-Sperre auf API-Servern.** BLS (`api.bls.gov`), DBnomics und **Binance** (`api.binance.com`) sperren per
   robots.txt alles, bieten aber eine dokumentierte API für Programme an; BLS schreibt *„bot activity that doesn't conform to BLS usage policy is
   prohibited“* — das deutet darauf, dass regelkonforme Programme erlaubt sind. Ob dann die API-Bedingungen oder die robots.txt gelten, ist eine
   **Auslegung** und betrifft mit Binance den ganzen Betrieb. **Gelöst durch §6.5:** Binance bietet `data-api.binance.vision` ohne Sperre an, `fapi` sperrt nur
   Suchmaschinen, CPI kommt von der OECD — die Frage stellt sich für den Kern nicht mehr. Klar ist nur: eine Sperre bestimmter Kennungen (EZB) wird mit eigener ehrlicher Kennung eingehalten, nie durch Tarnung.

### 6.5 Abdeckungsurteil je Kernbedarf (E-307, 18.12.) — reicht „kostenfrei ohne Aufwand“?

**Nutzer 18.12.:** *„Wenn wir die wichtigsten Daten zur Abdeckung der Märkte nicht kostenfrei ohne Aufwand erhalten brauchen wir nicht
weitermachen. Gilt analog für Binance. Was hat die rechtliche Recherche ergeben wenn wir die Daten in der EU bzw. Österreich nutzen wollen?“*
Drei Recherchen (Recht EU/AT, freie Quellen Märkte/Makro, Krypto samt Binance), Bedingungen + robots.txt an der Quelle, je ein Probeabruf mit
ehrlicher Kennung. Keine Rechtsberatung.

**a) Rechtslage EU/Österreich**

| Frage | Befund | Sicherheit |
|---|---|---|
| Sind Kurse, Zinsen, Statistiken geschützt? | Kaum — es sind Fakten; Datenbankschutz nur für EU/EWR-Hersteller (§ 99c UrhG) | belegt |
| Darf ich als Privater automatisch laden und speichern? | Ja, **§ 42h Abs 6 UrhG** (Text- und Data-Mining, „jedermann … für den eigenen Gebrauch“, aufbewahren solange für die Auswertung nötig) — auch für Datenbanken (§ 76d Abs 5) — **außer** der Anbieter widerspricht maschinenlesbar (robots.txt, ggf. AGB) | belegt / robots als Vorbehalt Auslegung (OLG Hamburg 10.12.2025: Maschinenlesbarkeit nötig, nicht rechtskräftig) |
| Und gegen Vertragsbedingungen? | Schützt **nicht** — nur die Forschungsschranke (Abs 1–4) ist vertragsfest. Das FRED-Speicherverbot bleibt wirksam | belegt |
| robots.txt — Gesetz? | Nein; kein Vertrag, keine „Sicherheitsvorkehrung“ (§ 118a StGB). Wirkung vor allem als TDM-Vorbehalt | Auslegung |
| EU-Daten | **ausdrücklich frei**: Eurostat (Weiterverwendung mit Quelle), Statistik Austria (CC BY 4.0), EZB/ESZB (unverändert, mit Quelle), „hochwertige Datensätze“ der Mitgliedstaaten (DVO 2023/138: API, CC0/CC BY 4.0, seit 06/2024), IWG 2022 | belegt |

**Kurz:** In AT/EU ist das Laden und Speichern frei zugänglicher Zahlen für die eigene Analyse rechtlich weitgehend gedeckt. **Was zählt, sind die
Bedingungen des Anbieters** — darum die Quellenwahl nach Bedingungen, und die EU-Quellen sind die sichersten.

**b) Abdeckung je Kernbedarf**

| Kernbedarf | saubere, kostenfreie Quelle | Urteil |
|---|---|---|
| **Krypto Spot** (~500 Assets, stündlich, inkl. eingestellter Paare) | **Binance**: live über `data-api.binance.vision` (laut Binance-Doku Server nur für *„public market data“*, keine robots.txt, kein Schlüssel); Historie aus dem **Binance-Archiv** (CC BY-NC-SA + Vision-Bedingungen 26.08.2026, 4.1: *„algorithmic historical backtesting for purely personal non-production research“* = Messbasis). Offen: ob `data-api` zu den „associated endpoints“ des Archivs zählt (6.1 „exclusively … research purposes“) | ◐ (Bedingungen siehe d) |
| **Krypto Futures** (Funding, OI, Mark-/Indexpreis, Käuferanteil, Premium, BTCDOM) | **Binance `fapi`** (robots.txt sperrt nur Suchmaschinen); OI im Betrieb über REST statt Archiv; Ausweichquelle **Bybit** | ◐ (siehe d) |
| Krypto ohne Binance | Breite, eingestellte Paare und Käuferanteil gibt es frei **nirgends** — wäre Überlebensverzerrung (Regel Grundgesamtheit) | ✗ → Binance bleibt Kern |
| On-Chain, MVRV | **CoinMetrics Community** (CC BY-NC 4.0 laut Auszug, ohne Schlüssel; jetzt Talos, kündigt Einstellung einzelner Community-Daten an) · mempool.space | ◐ |
| Umlaufmenge breit | CoinGecko verbietet Speichern; CoinMetrics `SplyCur` für viele Assets **nicht frei** (Probe SOL: 403) | ✗ offen |
| **Laufende Markt-Liste** (Marktscan, Regime, Marktrang) | heute **CoinGecko `/api/v3` live** (robots sperrt, Bedingungen 6.1/6.2) → Ersatz aus Binance-Ticker/exchangeInfo + CoinMetrics | ◐ Umbau |
| DVOL · Fear & Greed · Stablecoins | Deribit (Membership Terms „personal use“, aus Auszug) · alternative.me (Quelle nennen) · DefiLlama-API | ✔/◐ |
| **Zinsen, Liquidität USA** | NY Fed · Treasury · Fed Board (XML ab 04/2027 ◐) | ✔ |
| **Inflation, Arbeitsmarkt USA** | **OECD-API** (Daten *„for any purpose, even for commercial use“* mit Quelle): CPI, Arbeitslosenquote; Kern-CPI ~3 M Verzug; Inflationserwartung/Nowcast Cleveland Fed (persönlich) | ✔ (Kern-CPI ◐) |
| **Notenbanken/Makro Welt** | EZB (eigene Kennung) · Eurostat · BIS · BoJ · SNB · OECD-CLI · Statistik Austria | ✔ |
| **Stress, Volatilität, Kredit** | OFR-Stressindex täglich (Teilindizes) · **EZB CISS** täglich (EA + USA) · Fed EBP monatlich | ✔ |
| Öl/Energie · Metalle/Rohstoffe | EIA täglich · Weltbank Pink Sheet monatlich (CC BY 4.0) | ✔ |
| **Aktien/ETF/Metalle täglich** | **Bitpanda** (E-207, dein Broker; API-Bedingungen-PDF ungelesen, Historienlänge K4/K5 offen); Indizes monatlich OECD; Gratis-Schlüssel Tiingo/Alpha Vantage nur als Reserve | ◐ offen |
| Nicht frei | Original-Indexstände täglich (S&P, Nasdaq, DAX, MSCI), VIX, LBMA, ICE HY/IG, Nikkei, Google Trends, AAII | ✗ — fachlicher Ersatz oben |

**d) Binance-Bedingungen selbst gelesen (18.12., über den Browser, weil die Seite den Text als PDF nachlädt):**
- **Terms of Use** (gültig ab 27.10.2026, 74 S., Metadaten „Draft“): binden *„By accessing the Binance Platform“* — also auch ohne Konto. Lizenz an
  Binance-IP nur *„for non-commercial personal or internal business use“* (Kl. 27) — **unsere Nutzung passt**. API-Zugang „subject to separate API
  terms“ (Kl. 14.1.2, bezieht sich auf das Konto). Recht: **ADGM** (Abu Dhabi), Schiedsverfahren (Kl. 37/38).
- **Prohibited Use Policy** (5.1.2026, Metadaten „Draft“), Abschnitt I: verboten sind *„bots, spiders, automated devices, programs, scripts“* zum
  Zugriff/Kopieren, **„except as expressly permitted“**, und ausdrücklich **„bypassing robot exclusion protocols“**. ⇒ Bei Binance ist **robots.txt
  Vertragsbestandteil**. Ausdrücklich erlaubt ist, was Binance als API für Programme dokumentiert: `data-api.binance.vision` (keine robots-Sperre)
  und `fapi` (sperrt nur Suchmaschinen) ✔; `api.binance.com` (robots `Disallow: /`) → auf `data-api` umstellen; **`/bapi/composite` (Ankündigungen)
  ist ein klarer Verstoß** → abschalten/ersetzen.
- **MiCA:** Binance hat keine MiCA-Zulassung und schränkt seit 01.07.2026 Dienste in der EU ein (Presse). Öffentliche Marktdaten hängen nicht am
  Konto, aber es bleibt ein **Ausfallrisiko** → Ausfallplan mit Zweitbörse **Bybit** (§6.6).

**Urteil (Fassung 2 nach Gegenprüfung):**
- **Makro: sauber und kostenfrei** — Urquellen und EU-Daten, laufend ohne Aufwand; einmaliger Umbau der Abrufe in P3.
- **Krypto: technisch ja, vertraglich weitgehend geklärt** — Binance erlaubt den Programmzugriff dort, wo es ihn anbietet; offen sind der Umfang von
  „associated endpoints“ (Vision 6.1) und das MiCA-Ausfallrisiko. **Lücken:** Umlaufmenge breit und die laufende Markt-Liste (heute CoinGecko).
- **Aktien/ETF/Metalle täglich: offen** bis Bitpanda-Bedingungen und -Historie (K4/K5) geprüft sind.
- Echter Verlust: tägliche Original-Indexstände und VIX (Ersatz ETF-Kurse, OFR/CISS), ALFRED-Stände (ab jetzt selbst sammeln).

**c) Befunde im heutigen Betrieb → NB-Bündel bzw. P3**
1. EZB-Abruf mit gesperrter python-requests-Kennung → eigene ehrliche Kennung (§6.4 c4).
2. `binance_ankuendigungen.py` nutzt die interne, per robots.txt gesperrte `/bapi/composite` → ersetzen (offizielle Ankündigungs-Quelle) oder abschalten.
3. **CoinGecko** verbietet Speichern (API-Bedingungen 6.1/6.2, Auffrischung ≤ 24 h) und sperrt `/api/v3` per robots.txt → `umlaufmenge_cg.db`, der
   Job 06:35 **und die Live-Abrufe** (`scheduler/background.py` Marktscan/Regime, `api/coingecko.py`, `agent/marktrang.py`) sind betroffen. Ersatz
   für die Umlaufmenge ist **offen** (CoinMetrics `SplyCur` nicht frei für alle Assets); jede Änderung der Menge → `messe_grundgesamtheit.py`.
4. Spot-Live von `api.binance.com` auf `data-api.binance.vision` umstellen (gleiche Endpunkte); OI im Betrieb über REST statt Archiv.
5. yfinance (Dollar, VIX) ohne Quellenschalter (E-204).

### 6.6 Alternative Börsen und Ausfallplan (Nutzer 18.12.: *„Vergiss nicht alternative Börsen zu Binance zu prüfen“*)

16 Börsen geprüft (Doku, Bedingungen, robots.txt der API-Hosts, je ein Probeabruf der Symbolliste). Ratenlimits aus der Doku, nicht nachgemessen.

| Börse | Breite (USDT-Spot) | Historie / eingestellte Paare | Käuferanteil | Funding / OI | Bedingungen | EU/MiCA | Urteil |
|---|---|---|---|---|---|---|---|
| **Bybit** | 381 (+62 USDC) | Archiv `public.bybit.com`: **1.062 Spot-Einträge (858 USDT) inkl. eingestellter** (LUNA, FTT, USTC …); Perps ab 2020 | nur aus Trade-Dateien rechenbar | Funding ganz, OI, Premium, Index | API-Bedingungen: nur kommerzielle Verwertung/Weiterverkauf verboten; „Prohibited Uses“ der Haupt-AGB **ungelesen** | Bybit EU GmbH, Wien (FMA, MiCA seit 28.05.2025) — betrifft das Konto, die Daten liefert die globale Bybit | ✔ **Zweitquelle** |
| **OKX** | 500 | Kerzen bis Notierung; Download-Seite (Trades ab 09/2021, Kerzen ab 07/2023, Funding ab 03/2022) | nur grob je Coin | Funding-API 3 M, länger per Download | API-Vertrag 9.4: nur *„personal, non-commercial trading“*, Abruf nur im für den eigenen Handel **nötigen Umfang**; **9.4(c) verbietet Marktdaten zum Trainieren/Bewerten von KI/ML** | MiCA Malta | ◐ nur Gegenprobe |
| **Gate** | **1.969** | Monats-CSV-Archiv (Kerzen, Trades ab 2018, Futures) | Long/Short-Taker je Kontrakt | OI-Historie, Funding | 2.11 „data scraping“ verboten; 1.3(h) automatisierte Aktivität „through any channel“ — ob API/Archiv ausgenommen, **offen** | MiCA Malta (Presse) | ◐ Breite |
| Kraken | 669 USD | REST 720 Kerzen, CSV-Download | Futures: CVD | Futures: Funding, OI | EEA: Scraping verboten | MiCA Irland | ◐ Gegenprobe |
| Coinbase | 497 USD, 349 eingestellte gelistet | 300 je Abruf, lang | nein | keine Perps in EU | keine Weitergabe | MiCA Luxemburg | ◐ USD-Gegenprobe |
| Bitvavo · Crypto.com · Bitfinex · MEXC | 421 EUR · 106 · 67 · 1.245 | teils | nein | teils | Datenrechte bleiben beim Anbieter / n.v. | teils | ◐ |
| Deribit | nur Derivate | lang | nein | Funding | „personal use“ | keine EU-Lizenz | ◐ BTC/ETH/SOL |
| Hyperliquid · dYdX (dezentral) | 235 · 47 aktiv | kurz bzw. ab 10/2023 | nein | Funding frei; OI-Historie nur kostenpflichtig (S3) | offen | dezentral | ◐ nur Funding-Gegenprobe |
| KuCoin · Bitget · HTX · Bitstamp | | | | | Datenbankaufbau verboten (KuCoin Art. 91) · Bot-Verbot (Bitget) · nur 2.000 Kerzen (HTX) · robots sperrt (Bitstamp) | | ✗ |

**Ergebnis:**
1. **Kein gleichwertiger Einzelersatz** — Kerzen **mit Käuferanteil** und ein Archiv **mit eingestellten Paaren** in dieser Breite hat nur Binance.
2. **Ausfallplan (falls Binance wegfällt):** **Bybit** (Archiv mit eingestellten Paaren, Perps, Funding, OI, Premium) als Kern; **Gate** für die
   Breite, sobald Kl. 1.3(h) geklärt ist; **OKX nur als Gegenprobe** (Umfangsgrenze, KI/ML-Verbot 9.4(c)). Käuferanteil dann aus Trade-Archiven selbst rechnen (kostenlos,
   zweistellige GB) oder grob je Kontrakt. BTCDOM und Dominanz selbst aus Kerzen bauen. ⚠ Eine andere Börse ist eine **andere Grundgesamtheit** →
   messen (`messe_grundgesamtheit.py`), nicht umschalten.
3. **Zweitquelle für die laufende Gegenprobe: Bybit** (größte Überschneidung, keine robots-Sperre; die EU-Zulassung sichert nur indirekt) — senkt
   das Ausfallrisiko von Binance, ohne die Messbasis zu wechseln. Vor dem Bau: „Prohibited Uses“ der Bybit-AGB lesen.
4. **Neue Prüffrage für IK (LLM):** OKX verbietet Marktdaten für KI/ML ausdrücklich; Binance hat eine eigene „AI Policy“ (ungelesen). Bevor Daten
   einem LLM vorgelegt werden (IK-1 ff.), ist **je Quelle die KI-Klausel** zu prüfen.

---

## §7 Einordnung und Entscheidung

### 7.1 Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. Kriterien A1–A7 (§2), Karte E1–E7 mit Pfeilen (§3), Horizont-Regeln (§5).
2. **Liquidität wird zweifach gerechnet**: wechselkursbereinigt (echte Ausweitung) und der Wechselkurseffekt als eigener Faktor neben dem Dollar —
   sonst misst man den Dollar zweimal. Veränderungen (13/26/52 W) und Breite, **nie Niveaus** (Scheinregression).
3. **Mittel- und Langfrist bei Krypto: keine Prozentzahl** — Rückblick mit Fallzahl bzw. Szenario; das Dashboard sagt das ausdrücklich.
4. IA-1 bis IA-5 als Kandidaten in den Messplan P3; **IA-1 erst nach Reproduktion von E-104** (R-R11).
5. Quellenangaben (Attribution) dort, wo verlangt, in App und Mail.
6. Wo robots.txt sperrt (BoE-IADB, PBoC, WGC), gibt es **keinen** automatischen Abruf — nur Ausweichquelle oder von Hand. Die BoE-Zinskurven-Dateien sind nicht gesperrt (IK §4.2.3).
7. Die ungeklärten Bedingungen (EZB, Binance, Deribit, BoJ-PDF, Bitpanda-PDF, Fed Board) werden **vor dem Bau** geklärt; Anfragen und PDFs liest
   bzw. schickst **du** (Konto-/Außenwirkung) — K-Punkt bis P3.

### 7.2 Deine Entscheidung IA-R1 — wie lösen wir FRED ab? (Fassung 3, 18.12., nach Gegenprüfung)

**Fachlich vorgegeben:** Wo eine Urquelle dauerhaft sauber ist (NY Fed, Treasury, EIA, BIS, BoJ, Eurostat, SNB, EZB mit Kennung), wird sie genommen;
jeder Abruf mit Abrufdatum; EZB-Kennung und yfinance-Schalter ins nächste NB-Bündel. **Offen ist der Rest** — CPI/Arbeitsmarkt, Fed-Board-Reihen nach
31.03.2027, lange Historien, Datenstände:

| Option | Auswirkung |
|---|---|
| **R-ab Urquellen + Anfrage** *(Empfehlung)* | Sauberes sofort über Urquellen; **du** schreibst an die St. Louis Fed (stlsFRED@stls.frb.org) und bittest um schriftliche Zustimmung für private, nicht kommerzielle lokale Speicherung ohne Weitergabe (Entwurf liefere ich). Bei Ja: der Rest bleibt bei FRED, kein Verlust (CPI, Nasdaq, Historien, ALFRED). Bei Nein: Rest über RTDSM, XML, von Hand — mit Verlusten |
| R-a nur Urquellen | Keine Anfrage. CPI nur über RTDSM (◐ „research purposes“, nur Monatsstände) oder von Hand; Fed-Board-Reihen ab 04/2027 über XML (brüchig); Nasdaq-Historie und ALFRED-Stände fallen weg, betroffene Befunde neu messen (R-R11) |
| R-c weiter wie bisher | Widerspricht „rechtlich unproblematisch“; Risiko Sperre und Pflicht, alle Kopien zu vernichten |

**Danach einzeln (nicht jetzt):** Zeitpunkt der Umstellung (erster P3-Punkt oder vorziehen) · Ersatzgrößen der Stufe 2 (u. a. dein HY-Aufschlag) ·
BEA-/Census-Gratisschlüssel (würdest du anlegen) — nur falls R-a.

**Entschieden (E-307, Nutzer 18.12.):** **R-a Urquellen, ohne Anfrage an die Fed** (*„eine Anfrage an die FED ist überschießend“*) — samt
Abbruchkriterium: ohne kostenfreie Kerndaten ohne Aufwand kein Weitermachen (gilt auch für Binance); Abdeckungsurteil §6.5, Börsen §6.6, E-308
„weitermachen“. Die Fed-Anfrage in R-ab entfällt. Die Punkte „danach einzeln“ bleiben **offen** (bei P3/K vorzulegen); für die Lagebild-Quellen
der IK-2-Stichprobe ist der Zeitpunkt mit E-310 gesetzt (in P3, nicht vorgezogen).

---

## §8 Nicht hier entschieden

- Bau und Abrufwege — P3. Reihenfolge der Messungen — K (E-264).
- Binance-Bedingungen für den Betrieb, EZB-robots — eigene Fragen nach IA-R1.
- IK-2 bis IK-4 — nach IA (E-305).

---

## §10 Episoden-Atlas: wann kamen Bären- und Bullenmärkte, und wie ähnlich ist heute 2018? (E-306, 18.12.)

**Nutzer 18.12.:** *„… gehe die gesamten Indikatoren in der Historie von btc und Aktien, ETF zurück und messe die Nachweise wann ein Bärenmarkt /
Bullenmarkt eingetreten ist und warum aktuell haben wir eine ähnliche Situation wie 2018 … Gewisse Regeln und Kalkulationen sollte jedenfalls eine
Aussagekraft haben. Wenn wir 1+1 =2 bei der Messung suchen wird das nichts.“*

**Werkzeug:** `Rechenkern_02_10/p86_episoden_atlas.py` (liest nur, schreibt nach `data/_ia/`). Daten: BTC CoinMetrics 2010–04.10.2026, danach
Coinbase (bis 30.11.2026); Makro aus den vorhandenen FRED-Abzügen (bis 30.11.2026, mit Veröffentlichungsverzug: Monat +45 T, Woche +7 T, Tag +1 T).
**Beschreibung, kein Befund nach Messnorm.** ETF: Spot-ETFs gibt es erst seit 01/2024 (kein Zyklus); als Aktienseite dient der Nasdaq (1971–2026).

### 10.1 Stufen der Aussagekraft (für das Dashboard, E-306)

| Stufe | heißt | Anzeige |
|---|---|---|
| **A gemessen** | trägt nach Messnorm (Band, Nullwelt, ≥ 20 Blöcke) | Wahrscheinlichkeit mit Band; Farbe erlaubt (E-294) |
| **B Muster** | in **k von n** Episoden (n ≥ 3), **mit Grundquote** (wie oft der Zustand ohnehin herrscht) und Gegenfällen; nach dem Blick gewählte Muster tragen „ungeprüft“ (E-63), bis sie vorab festgelegt nachgeprüft sind | Text „k von n, sonst an x % der Tage, Gegenfall …“, keine Prozentzahl als Prognose, keine Wertungsfarbe |
| **C Wirkungsweg** | in der Literatur belegt (§3.2), eigener Rückblick fehlt | Text mit Quelle |
| **D Lesart** | Einordnung/Analyst, ungeprüft | Kennung „ungeprüft“ |

### 10.2 Die BTC-Zyklen (E-278: Bärenmarkt ab −50 % vom Rekord)

| Rekord | Kurs | −50 % erreicht | Tief | Rückgang | Rekord → Tief | Erholung +50 % | neuer Rekord |
|---|---|---|---|---|---|---|---|
| 08.06.2011 | 29 | 04.07.2011 | 18.11.2011 | −92,7 % | 163 T | 11.12.2011 | 19.02.2013 |
| 04.12.2013 | 1.135 | 18.12.2013 | 14.01.2015 | −84,5 % | 406 T | 26.01.2015 | 23.02.2017 |
| **16.12.2017** | 19.641 | 01.02.2018 | 15.12.2018 | −83,8 % | 364 T | 02.04.2019 | 30.11.2020 |
| 08.11.2021 | 67.542 | 09.05.2022 | 09.11.2022 | −76,7 % | 366 T | 29.01.2023 | 04.03.2024 |
| **06.10.2025** | 124.824 | 05.06.2026 | 30.06.2026 *(bisher)* | −53,1 % | 267 T *(bisher)* | noch nicht (Oktober 2026 bis +48 %) | — |

*(Zwischenbären −50 % ohne Zyklusende: 2010, 04/2013, 04–07/2021.)* **Heute (30.11.2026): 420 Tage nach dem Rekord, −52,5 %, Kurs ≈ 59.300 —
wieder am Juni-Tief.**

### 10.3 Was die Ebenen an den Wendepunkten zeigten (die vier großen Zyklen)

| Ebene / Größe | 2013 Rekord | 2017 Rekord | 2021 Rekord | **2025 Rekord** | Muster (Stufe B) |
|---|---|---|---|---|---|
| Leitzins USA 12 M (Pp), **am Rekord** | −0,1 | **+0,8** | 0,0 (bis Tief +2,5) | **−1,0** (Lockerung) | Straffung **am Rekord 1 von 4** (2017); bis zum Tief 2 von 4 (2017, 2021) |
| G3-Bilanzen J/J (fester Kurs) | +10,1 % | +10,9 % | +16,6 % | **−5,8 %** | **erstmals ein Rekord bei schrumpfenden Bilanzen** (3 von 3 davor mit Ausweitung) |
| Netto-Liquidität 26 W | +14,7 % | +1,9 % | +5,1 % | **−6,7 %** | wie oben |
| US-M2 J/J | +6,8 % | +4,8 % | +13,2 % | +4,2 % | ohne Muster |
| Öl J/J am −50 %-Punkt | +11,9 % | +22,9 % | +68,9 % | **+52,3 %** | **4 von 4** Öl höher, 3 von 4 über +20 % — Grundquote 26 % der Tage 2013–2026 (gleichzeitig mit Inflation/Straffung — nicht getrennt) |
| Nasdaq J/J am Rekord | +34,5 % | +27,1 % | +34,3 % | +25,6 % | **4 von 4** über +20 % — Grundquote 51 % der Tage 2013–2026 |
| BTC MVRV am Rekord → am Tief | 4,5 → 0,7 | 4,1 → 0,7 | 2,7 → 0,9 | 2,3 → **1,1** | Tief **3 von 3** mit MVRV < 1 — Grundquote 14 % der Tage 2011–2026; heute ≈ 1,1 *(Schätzung 1,61 × Kursverhältnis; realisierte Kapitalisierung stabil; CoinMetrics endet 04.10.)* |
| Fear & Greed am Bärbeginn | — | — | 18 | 12 | Panik beim −50 %-Punkt (2 von 2 mit Daten) |
| Rückgang bis Tief | −84,5 % | −83,8 % | −76,7 % | −53,1 % *(bisher)* | Rückgänge werden **kleiner** (2011 −93 → −85 → −84 → −77) |
| Dauer Rekord → Tief | 406 T | 364 T | 366 T | 267 T *(bisher)* | **3 von 4** rund ein Jahr (2011: 163 T); heute 420 T seit dem Rekord — nur Information (Regel 1) |

### 10.4 Heute gegen 2018 — was ähnlich ist und was nicht

Abstand im Indikatorraum (Durchschnitt der z-Werte über 16 Größen, gleicher Abstand nach dem Rekord = 420 T): **2018/19 ist das am wenigsten
unähnliche Analogon (0,96)**, vor 2022 (1,02 für den Zwischenbär 2021, 1,27 für den Zyklus 2021) und 2015 (1,22). Der Rang hält, wenn man MVRV
weglässt oder nur eine Liquiditätsreihe nimmt (Gegenprüfung 18.12.) — aber **0,96 heißt rund eine Standardabweichung Abstand je Größe**: das ist
„am wenigsten unähnlich“, nicht „ähnlich“. *Aussagekraft B/D: 3–4 Vergleichsfälle.*

| | **ähnlich wie 2018** | **anders als 2018** |
|---|---|---|
| Zyklus | Rekord rund 18 Monate nach dem Halving, Bärenmarkt im Folgejahr (Takt — nur Information, Regel 1) | Rückgang **−53 %** statt −84 % — viel flacher |
| Stimmung/Bewertung | Panik am Bärbeginn (F&G 12 gegen 10 am Tief 2018); MVRV stark gefallen | MVRV heute ≈ 1,1, 2018 am Tief 0,7 — **noch nicht** im Bereich früherer Tiefs |
| Geldpolitik | **Straffung**: die Fed erhöht wieder (17.09.2026 auf 4,00 %, 10.12.2026 auf 4,25 %); E-280 führt die USA als „straffend“ | 2018 Straffung **+ Bilanzabbau** (Leitzins +1,0 Pp in 12 M, Fed-Bilanz −8 %); heute nach Senkungen 2025 erst die Wende (12-M-Saldo −0,2 Pp), Fed-Bilanz +2,8 %, M2 +5,9 % |
| Liquidität | Netto-Liquidität 26 W leicht negativ (−1,6 %), wie 2018 (−6,9 % am Tief) | G3 (fester Kurs) heute **−3,0 %**, 2018 noch **+9,6 → +0,9 %** (Abbau begann erst); Netto-Liquidität 52 W heute **+3,2 %** — das Vorzeichen hängt am Fenster |
| Konjunktur | — | CLI 2018 fallend (−1,1), heute **steigend** (+0,4 bis +0,9) |
| Realzins / Öl | — | Realzins heute **2,8 %** (höchster Wert aller Episoden, 2018: 0,8–1,1); Öl **+42 %** J/J (2018 Ende −14 %) |
| Aktien | — | 2018 Nasdaq-Bär (−23,6 % bis 24.12.2018); heute Nasdaq **+3 %** J/J, kein Aktien-Bär |

**Lesart (Stufe D):** *Ähnlich wie 2018* stimmt bei **Zyklus-Takt, Stimmung und der Zinswende nach oben**; bei den übrigen **Ursachen** nur teilweise —
2018 kamen Straffung und Bilanzabbau zusammen, heute steht eine junge Straffung neben dem **höchsten Realzins aller Episoden** (2,8 %) und Öl +42 %,
während M2 und Fed-Bilanz noch wachsen und die Konjunktur (CLI) steigt. Ob BTC wie
2018 bis MVRV < 1 und ~−80 % fällt oder ob der flachere Verlauf (kleiner werdende Rückgänge) hält, beantwortet der Atlas **nicht** — dafür sind
4 Zyklen zu wenig. Er zeigt, **woran man es erkennen würde**: MVRV unter 1 und der Wechsel nach E-278 (Erholung +50 % vom Tief) — **allein am Preis**;
die Dauer seit dem Rekord ist nur Information (Regel 1).

### 10.5 Aktien (Nasdaq, 13 Bärenmärkte 1973–2025)

| am Hoch vor dem Bärenmarkt | k von n | Grundquote (Anteil aller Tage) | Gegenfälle |
|---|---|---|---|
| Leitzins in 12 M ≥ +0,5 Pp gestiegen | **5 von 13** (1978, 1980, 1989, 2000, 2018) | 33 % (1972–2026) | 1981, 1983, 2020, 2024 mit Lockerung |
| Öl J/J > +20 % (Daten ab 1986) | **5 von 8** (1987, 1989, 2000, 2018, 2021) | 32 % (1987–2026) | 1998, 2020, 2024 |
| Zinskurve 10J–3M invertiert am Hoch (Daten ab 1982) | **1 von 9** (2020, knapp −0,03) | — | die Inversion kommt früher, nicht am Hoch |
| Sahm-Regel ≥ 0,5 am Hoch | 2 von 13 (1981, 1983) | — | Rezessionsbeginn folgt dem Hoch |

**Lesart:** Leitzins und Öl liegen mit 38 % bzw. 63 % über ihrer Grundquote (33 %/32 %) — Öl deutlich, Leitzins kaum. Kein einzelner
Indikator kündigt Bärenmärkte verlässlich an — **das ist dein Punkt**: es ist eine Kombination, und die Ursachen wechseln.
Das Dashboard zeigt deshalb je Ebene den Stand **und** wie oft dieser Stand in früheren Episoden vor einem Wechsel stand (Stufe B).

### 10.6 Grenzen

- **4 große BTC-Zyklen, 13 Aktien-Bären** — jede Aussage hier ist Stufe B oder D. Kein Zahlwert dieser Tabellen ist eine Wahrscheinlichkeit.
- Aktuelle Werte: MVRV geschätzt (CoinMetrics bis 04.10.; der z-Abstand rechnet noch mit 1,61 — Wirkung 0,96 → 0,95), Fear & Greed nur bis
  23.10., EZB/BoJ-Bilanz mit Monatsverzug; Makro bis 30.11.
- **Kein Echtzeitstand:** M2, CLI u. a. sind revidierte Endwerte (E-281 verlangt für die spätere Messung ALFRED-Stand); Verzug M2 45 T ist ~10 T
  zu früh. Netto-Liquidität mit WTREGEN (Wochenschnitt) wie in M — künftig WDTGAL (§1.3).
- Alle Muster wurden **nach dem Blick** gewählt → „ungeprüft“ (E-63), bis sie im Messplan P3 vorab festgelegt nachgeprüft sind.
- Die Makroreihen stammen aus FRED-Abzügen am Desktop — zur Speicherfrage §6.1.
- Episoden-Grenzen sind die Definitionen aus E-278 (BTC) und −20 % (Aktien); andere Grenzen verschieben die Termine.

---

## §9 Quellen (Webrecherche 18.12., Abstracts/Auszüge; B begutachtet · N Notenbank/IWF/BIS · P Preprint · X Praxis)

- Miranda-Agrippino/Rey REStud 2020 (B) https://www.nber.org/papers/w21722 · Bruno/Shin REStud 2015 (B) · Avdjiev/Du/Koch/Shin AER: Insights 2019 (B)
  https://www.aeaweb.org/doi/10.1257/aeri.20180322 · Bekaert/Hoerova/Lo Duca JME 2013 (B) · Adrian/Boyarchenko/Giannone AER 2019 (B)
  https://www.aeaweb.org/doi/10.1257/aer.20161923 · Karau JIMF 2023 (B) · Erb/Harvey FAJ 2013 (B) · IWF GFS-Note 2022 / WP 2023 (N)
- BIS GLI-Methodik (N) https://www.bis.org/statistics/gli/gli_methodology.pdf · CGFS 45 (N) https://www.bis.org/publ/cgfs45.htm
- Alden, „Bitcoin: A Global Liquidity Barometer“ (X) https://www.lynalden.com/bitcoin-a-global-liquidity-barometer/ · Kritik Vorlauf (X)
  https://cryptoslate.com/bitcoins-has-an-elastic-relationship-with-global-m2-money-supply-shifted-by-90-days/
- Methodik: Estrella/Mishkin (N) · Boudoukh/Richardson/Whitelaw RFS 2008 (B) https://www.nber.org/papers/w11841 · Pesaran/Timmermann JoE 2007 (B) ·
  Ferson/Sarkissian/Simin JF 2003 (B) · Fed EBP (N) https://www.federalreserve.gov/econres/notes/feds-notes/updating-the-recession-risk-and-the-excess-bond-premium-20161006.html
- Rechtsprüfung: FRED https://fred.stlouisfed.org/legal/ (Abschnitt Prohibitions, p) · fiscaldata https://fiscaldata.treasury.gov/api-documentation/ · NY Fed https://www.newyorkfed.org/privacy/termsofuse ·
  DefiLlama https://defillama.com/terms · CoinGecko https://www.coingecko.com/en/api_terms · Yahoo https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html · BoE https://www.bankofengland.co.uk/legal ·
  BIS https://data.bis.org/help/legal · WGC https://www.gold.org/terms-and-conditions · Rohtexte im Scratchpad der Sitzung (nicht im Repo)
- Daten: IMF IFS → MFS https://data.imf.org/en/news/accessing%20international%20financial%20statistics · BoJ-API https://www.boj.or.jp/en/statistics/outline/notice_2026/not260218a.htm

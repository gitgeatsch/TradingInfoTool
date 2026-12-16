# M — W-XIX Marktlage außerhalb Krypto: Voranalyse (ab 15.12.2026)

> Zurück zum laufenden Plan: [`Gesamtplan.md`](Gesamtplan.md) · Grundlage: [`Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md`](Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md) (§24.10, §27.28)

**Rahmen:** P2-Punkt M (E-216: Recherche und Voranalyse, beschreibende Statistik, keine Hypothesenprüfung, Szenarien nur auf Daten vor
01.12. nach E-200, Datenlage je Quelle zuerst; nur kostenfreie Quellen; robots.txt und Bedingungen vor jedem automatischen Abruf).
Beginn nachgeholt mit **E-263** (E-219: *„sofort parallel“* zu N, bis 15.12. nicht begonnen). Auftrag des Nutzers: Voranalyse
Scheideweg §22 (28.11.). F (F-B-Frage) kommt nach einem M-Zwischenstand (E-219).

## 1. Schritt 1 — Bestandsaufnahme: was das Projekt schon hat (15.12.2026)

**Wie erhoben:** nur lesend (Code, Dokumente, Datenbanken mit `mode=ro`, NB-Export `notebook_diagnose.json` Stand 08.12.2026); nichts
geändert, nichts aus dem Netz. **Stichproben nachgeprüft:** `quellen_schalter.yaml` (FRED ohne Schalter, Yahoo-Schalter aus), Tabellen von
`sichten.db`, kein SOFR/WRESBAL im Code. **Präzisierung:** T10YIE (Inflationserwartung) kommt in einem Messskript vor
(`Basisinfos/Spot_Voranalyse_04_10/p51_makro_stand.py:13`), nicht im Betrieb. ✔ **Gegenprüfung 15.12. gelaufen — Berichtigungen in §1.5; wo §1.5 abweicht, gilt §1.5.**

### 1.1 Vier Befunde vorab
1. **Der Betrieb am NB holt die Makrogrößen täglich, speichert aber fast keine Historie.** `agent/makro_lage.py` holt jeden Tag 13 Jahre
   FRED neu und legt nur den Tagesstand in `data/makro_lage.json` ab; Job `externe_reihen` 06:35. Laut NB-Export läuft es (Stand 08.12.,
   ohne Fehler).
2. **Die reichste Historie liegt nur am Desktop** — `data/_sichten/sichten.db` (`api/sichten_quellen.py`, letzter Lauf 01.11., Daten bis
   30.10.); am NB nicht eingebaut (Gesamtplan G8b → P3).
3. **Desktop-`tradinginfotool.db`:** `macro_snapshot` endet 12.08.2026, `makro_historie_monat` 2026-07, `externe_reihe` leer — am Desktop
   laufen die Jobs nicht.
4. **Gemessen ist bisher nur der Zeitpunkt des ganzen Marktes** (E-104, E-133, E-135), nie die **Empfindlichkeit je Asset** (Scheideweg
   §20.1, K29/K40).

### 1.2 Tabelle

| Größe | Quelle / Modul | Schalter | Historie lokal | Betrieb NB | bisher gemessen | Bedingungen |
|---|---|---|---|---|---|---|
| Fed-Leitzins, Zinspfad (FEDFUNDS, DGS2) | FRED: `makro_lage.py`, `krypto/makro_analog.py`, `api/macro.py` (alt) | FRED ohne Schalter | `makro_historie_monat` 1954-07–2026-06 · `sichten.db` DGS2 2018–2026-10-29 (ALFRED) · `_ra/p73_fred.csv` | ja (DGS2 nur JSON; FEDFUNDS monatlich) | K4 in E-104: 0 von 60, nicht entscheidbar | FRED GRÜN |
| FOMC-, CPI-, NFP-Termine | `agent/cycles.py`, FRED `release/dates` (`termin_fakt.py`) | – | `sichten.db` termin: CPI 88, FOMC 40, NFP 86 | ja (`termine_vorschau`) | p59: 2-h-Bewegung CPI 1,83×, FOMC 2,28×, 24 h 1,10×, für REGEL0 kein Unterschied · G7-s8 kein Befund | FRED GRÜN |
| Renditen, Zinskurve (DGS10, T10Y2Y, T10Y3M) | FRED `makro_lage.py`; Yahoo ^TNX/^IRX | `yahoo_zinskurve: false` (E-205) | `macro_snapshot` 2017–2026-08-11 · `sichten.db` bis 2026-10-30 · `p73_fred.csv` ab 1976/1982 | FRED ja (JSON); Yahoo-Reihe seit 27.11. still | K5 in E-104 · E-135 T3 · E-137 | Yahoo ROT, FRED GRÜN |
| Realzins (DFII10) | FRED `makro_lage.py` (K3) | – | `sichten.db` 2018–2026-10-29 | ja (JSON) | K3 in E-104; Gold ~ Realzins gebrochen (E-106) | FRED GRÜN |
| Inflation (CPI; HICP/€STR) | FRED `makro_analog.py`, `api/macro.py` | – | `makro_historie_monat` 1948–2026-06 · `p73_fred.csv` | ja, monatlich | nie für sich; HICP/€STR nur Auskunft (E-105) | FRED GRÜN |
| Fed-Bilanz, Netto-Liquidität (WALCL − TGA − RRP) | FRED `makro_lage.py`, `season_ampel.py` | – | `macro_snapshot` wöchentlich 2017–2026-08-05 · `sichten.db` bis 2026-10 · `p74_fred.csv` ab 2008 | ja: `lagebild_reihen` 06:40, NB 518 Zeilen bis 02.12. | **bester Kanal** (K2 kurz, BTC 90 T +28 %, p 0,006), nicht entscheidbar (E-104); E-133; E-135 T2 beschreibend; **K40 je Asset nie** | FRED GRÜN |
| Repo, SOFR, Bankreserven, Repo-Fazilität | **nichts** | – | – | nein | nie | – |
| Geldmenge M2 (USA, EZ, China, Japan) | FRED M2SL (K1); EZB-SDMX, Eastmoney, BoJ (`api/macro.py`) | – | `sichten.db` M2SL 105 Monate · `p73_fred.csv` ab 1959 · EZ/CN/JP nur 9 Zeilen 07/2026 | US ja (JSON); EZB/Eastmoney/BoJ seit 17.10. ohne Erfolg (alte Kette ruht) | K1 in E-104 · E-135 T2 | EZB, BoJ GRÜN; Eastmoney GELB |
| Kredit, Finanzierungsbedingungen (BAA10Y, HY, NFCI) | FRED `makro_lage.py` (K6, K7) | – | `sichten.db` BAA10Y, NFCI ab 2018; **HY erst ab 2023-10-31** | ja (JSON) | K6/K7 in E-104; HY nicht messbar | FRED GRÜN; ICE-BofA GELB |
| Rezession (Sahm, USREC) | FRED `makro_lage.py` | – | `p73_fred.csv` | ja (JSON) | E-135 T3: Nasdaq je Rezession −24 bis −68 % | FRED GRÜN |
| Dollar (DTWEXBGS; DXY; EUR, JPY) | FRED (K8); Yahoo DXY in `api/macro.py` **ohne Schalter** | DXY-Abruf ohne Schalter | `makro_historie_monat` 2006–2026-07 · `sichten.db` DTWEXBGS ab 2018, DX-Y.NYB 2020–2026-10-30 · `p74_fred.csv` DEXUSEU/DEXJPUS | FRED ja; Yahoo-DXY nur auf ruhenden Pfaden | K8 Zweitkandidat (nur BTC 90 T); S4 im G7 nie gegen Kurse | FRED GRÜN; Yahoo ROT |
| Aktien gesamt (NASDAQCOM, ^GSPC, ^NDX, SPY, QQQ) | FRED NASDAQCOM; Yahoo (`makro_analog`, `yfinance_history`, `sichten_quellen`) | `yahoo_spx_historie: false` (E-204); VIX/SPX/IXIC in `yfinance_history.py` ohne Schalter | `makro_historie_monat` SPX 1927–2026-07 · `sichten.db` bis 2026-10-30 · `messdaten.db` SPY ab 1993, QQQ ab 1999, 470 Aktien | NASDAQCOM ja (JSON) | `referenz_spy` trägt nicht (2.483) · E-135 T4 (BTC 2026 vom Nasdaq gelöst) · E-133 | Yahoo ROT; FRED GRÜN |
| KI- und Halbleitersektor (SOXX, SMH …) | Yahoo, `messdaten.db` | Yahoo aus | `sichten.db` SOXX 2020–2026-10-30 · `messdaten.db` SOXX ab 2001, SMH ab 2000 | **nein** | K29/K30 nie; G7-s3 kein Befund | Yahoo ROT |
| Volatilität (VIXCLS, ^VIX, ^MOVE) | FRED VIXCLS (K9); Yahoo | – | `sichten.db` VIXCLS ab 2018, ^VIX/^MOVE 2020–2026-10 | VIXCLS ja (JSON) | K9 in E-104 · 2.454-vix | FRED GRÜN; Yahoo ROT |
| Öl (Brent, WTI) | FRED `makro_lage.py` (L5), `makro_analog.py`; Yahoo | – | `makro_historie_monat` WTI 1946–2026-06 · `sichten.db` BZ=F 2020–2026-10 · `messdaten.db` CL=F, USO ab 2006 | ja: Brent täglich (JSON) | nur Fakt · K32 nie | FRED GRÜN |
| Erdgas | EIA `api/eia.py`; CFTC-COT | – | NB COT erdgas 2022-02–2026-12-01 | COT ja; EIA zuletzt 11.10. (Leser ruht) | nie | EIA, CFTC GRÜN |
| Gold, Silber (GC=F, GLD, SLV, COT, ETF-Stückzahl, Bitpanda-ETC) | Yahoo; CFTC; Bitpanda-Tageskerzen | `yahoo_etf_bestand: false` | `sichten.db` GC=F 2020–2026-10 · `messdaten.db` GLD ab 2004 · NB COT ab 2018-12; ETC-Kerzen 2024-07–2026-12-05 · **keine Goldreihe bei FRED** | COT ja; Goldpreis nur als Watchlist-Wertpapier | E-106 (Bruch Gold ~ Realzins) · K35 nur Dashboard-Fakt | CFTC GRÜN; Yahoo ROT |
| Kupfer | Yahoo HG=F; CFTC | – | `sichten.db` 2020–2026-10 · NB COT ab 2022-02 | nur COT | nie | wie oben |
| Ausländische Notenbanken | `api/macro.py` (FRED/OECD, Eastmoney) | – | 7–9 Zeilen 07/2026 | nein (ruht) | nie | FRED GRÜN; Eastmoney GELB |
| Politik, Zölle, Konflikte | nur GDELT-Ton (`sichten_quellen.py`) | – | `sichten.db` gdelt_ton 2020-01–2026-10-27 | **nein** (GDELT live hält nicht, K-GD-1) | in G7 S1–S3, S7 enthalten, keine Sicht trägt | GDELT GRÜN |
| Stablecoin-Angebot | DefiLlama (`api/onchain.py`, `season_ampel.py`) | – | `sichten.db` 2020–2026-10-31 · NB ab 17.08. | ja | `stablecoin_kapital` nie gemessen | DefiLlama GELB |
| Makro-Analoge (6 Dimensionen) | `agent/krypto/makro_analog.py` | S&P-Teil aus (E-204) | `makro_historie_monat` 1.184 Monate | ja, ohne laufenden fachlichen Leser (E-204) | nie | wie oben |

### 1.3 Lücken
1. **Geldmarkt und Repo** (SOFR/EFFR, Repo-Aufschläge, Bankreserven WRESBAL, Repo-Fazilität) — fehlen ganz; §20.3 stützte sich auf
   Sekundärquellen.
2. **Erwarteter Zinspfad** (Fed-Funds-Futures) und **Inflationserwartung** (T10YIE/T5YIE) — im Betrieb nicht vorhanden.
3. **Treasury-Finanzierung** (Auktionen, QRA, Schuldenstand) — nicht geladen, Bedingungen nicht geprüft.
4. **Politik und Zölle** — keine strukturierte Quelle; GDELT-Ton nur am Desktop bis 27.10.
5. **Yen-Carry** (USD/JPY, JGB 10 J) — nur Desktop-CSV bzw. einmal nachgewiesen.
6. ~~**Immobilien, Bankenstress** — nichts.~~ **Falsch** — siehe §1.5.
7. **Gold, KI/Halbleiter, Aktienindizes, MOVE täglich** — im Betrieb nicht vorhanden; am Desktop nur Yahoo-Historie (Quelle ROT).
8. **Historie am NB** — K1–K9, L1–L7 werden nicht gespeichert; Renditen in `macro_snapshot` seit 27.11. eingefroren.
9. **Öl- und Goldvolatilität, China-Immobilien, KI-Finanzierungsdaten** — fehlen.
10. **Bedingungen nicht geprüft:** Bundesbank, japanisches Finanzministerium, fiscaldata, FOMC-Seite; ob FREDs `fredgraph.csv` eigens
    geprüft wurde, unklar.

### 1.4 Widersprüche zwischen Dokumenten und Code
1. Stablecoin-Historie: `scheduler/background.py` sagt, DefiLlama habe keinen freien Historienendpunkt; `season_ampel.py` nutzt
   `stablecoincharts/all`, `sichten.db` hat die Reihe ab 2020.
2. Yahoo-Abrufe ohne Schalter: E-204 nennt nur ^GSPC als Rest; auch DXY (`api/macro.py`) und ^VIX/^GSPC/^IXIC (`api/yfinance_history.py`)
   haben keinen Schalter (Aufruf über `kategorie_thesen.py`, auch über den Screener-Knopf).
3. Scheideweg §22 schlägt Yahoo für REIT- und Bankindex vor, obwohl Yahoo ROT und seit E-204/E-211 aus ist; ob ROT auch die
   Desktop-Messhistorie betrifft, ist nicht entschieden.
4. `REGISTER_Befunde.md` führt E-104, E-106, E-133, E-135, O53 nicht; `REGISTER_Fakten.md` hat keinen Makro-Eintrag.
5. FRED-Schlüssel am Desktop: §20.3 sagt, er fehle (28.11.); `sichten.db` hat FRED/ALFRED-Daten bis 30.10. — ob er seither entfernt wurde,
   unklar.
6. `api_health.fear_greed` meldet den letzten Erfolg 17.10., die Daten sind frisch bis 08.12. (Abruf über `lade_fear_greed_nach` ohne
   Health-Erfassung).
7. Kopf von `api/macro.py` sagt „noch nicht an pipeline angebunden“, `krypto/pipeline.py` bindet es an.

*Nächster Schritt in M:* Schritt 2 (Lage heute je Treiber, beschreibend) und die Frage,
welche Lücken für die **Empfindlichkeit je Asset** (K29/K40/K42) geschlossen werden müssten.

### 1.5 Gegenprüfung 15.12.2026 (unabhängig, nur lesend) — Berichtigungen

**Urteil:** alle nachgerechneten Zahlen und Zeiträume stimmen, alle 7 Widersprüche bestehen. **Blindfleck:** erfasst waren nur die
Makro-Pfade; es fehlten genau die **Kursreihen**, die für die Empfindlichkeit je Asset (K29/K40/K42) gebraucht werden.

**Nachtrag — vorhandene Kursreihen:**
- **Desktop `messdaten.db`** (bis 2026-09-03): Immobilien (VNQ ab 2004-09, SCHH, XLRE), Banken (XLF ab 1998-12, VFH), Treasuries (TLT, IEF,
  SHY, BIL), TIP ab 2003, HYG, EWJ, GDX, XLE; Rohstoff-Futures CL=F ab 2000-08 (nicht erst 2006), NG=F ab 2000, HG=F ab 2000-08, SI=F.
  Spalte `quelle` = `binance_mess`, Herkunft vermutlich Yahoo — **unklar**.
- **Notebook** (`price_history_ohlc`, bis 2026-11-27 eingefroren): SPY 1993–, ^NDX (`_HEDGE_INDEX_3QSS`) 1985–, GC=F, HG=F, NG=F
  (`_ROHSTOFF_FUTURES_*`) ab 2000; Bitpanda-Kerzen der ETCs (Gold ab 2024-07, Kupfer ab 2024-07, Erdgas ab 2026-01).
- **`sichten.db`, Tabelle `ereignis`:** vom LLM eingeordnete Nachrichten 2025-12-01 bis 2026-10-16 — `makro_usa` 438 (229 Zentralbank,
  25 Regulierung), `aktien_kredit` 524, `asien` 19.

**Berichtigungen:**
- FEDFUNDS steht nicht in `makro_lage.py` (dort nur DGS2), sondern in `makro_analog.py`, `api/macro.py`, `krypto/pipeline.py`.
- T10Y3M fehlt in `sichten.db` (nur `p73_fred.csv`). USREC nur in `p73_fred.csv`; im Betrieb nur SAHMREALTIME.
- Repo: die **Reverse-Repo-Fazilität** (RRPONTSYD) wird täglich in K2 geholt; DFF liegt in Messskripten. Es fehlen SOFR, WRESBAL, Standing
  Repo Facility.
- Lücke 2: die 10-jährige Inflationserwartung ist im Betrieb **ausrechenbar** (DGS10 − DFII10, beide täglich); TIP ab 2003 am Desktop.
- Lücke 4: neben GDELT die eingeordneten Nachrichtenereignisse (oben).
- **Lücke 6 entfällt** (Immobilien- und Banken-ETFs liegen am Desktop).
- Lücke 7: NASDAQCOM ist im Betrieb täglich da; SPY, ^NDX, GC=F am NB bis 27.11. eingefroren; MOVE fehlt wirklich.
- Lücke 8: am NB werden die Rohgröße zu K2, Fear & Greed und die Monatsreihen gespeichert; nicht gespeichert werden die K-/L-Werte selbst.
- 2.454-vix ist keine Messung, sondern eine Yahoo-Fehlermeldung.
- Widerspruch 2 schärfer: Hauptpfad der schalterlosen Yahoo-Abrufe ist `compute_current_regime` (`agent/krypto/pipeline.py`); auch
  `api/sichten_quellen.py` hat keinen Schalter; am NB seit 30.11. kein yfinance-Abruf mehr.

**Offen:** gilt die Einstufung Yahoo ROT auch für die vorhandene Desktop-Historie? (Widerspruch 3) · sammelt das NB Nachrichtenereignisse?

*Nächster Schritt in M:* Schritt 2 (Lage heute je Treiber, beschreibend) und die Frage, welche Lücken für die **Empfindlichkeit je Asset**
(K29/K40/K42) geschlossen werden müssten — mit dem Nachtrag oben ist die Kursseite weitgehend da.

## 2. Nutzer-Eingang 16.12.2026 — „Lage für alle Strategien“ (aus E-275)

*Wörtlich in E-275.* Für M festgehalten, nichts entschieden:

- **Anspruch:** Für alle Zeilen (Hebel, Spot, …) muss das System wissen, **wo und wann** wir im Markt stehen und ob die Markt-, Politik- und
  Finanzlage einen Schritt **zulässt**. Aus Kapitulation und Geldpolitik sind die richtigen Schlüsse zu ziehen.
- **Nächste Frage:** **Wann und wo verlassen wir den Bärenmarkt**, wie wird das bestätigt, und wie durch Makro untermauert? *Lesart:* das Spiegelbild der Bodenregel
  E-229; in E-220 die Kryptophase **„Übergang“** (Boden/Erholung, *„Schwellen aus M“*).
- **Einzuordnen:**
  - Krisen (Corona-Absturz 03/2020);
  - **massive Liquiditätsspritzen (QE)**, nach Nutzer der eigentliche Auslöser für BTC-Top und Altseason 2021.
- **Lageangabe des Nutzers (16.12., nicht geprüft):**
  - BTC-Bärenmarkt, Kapitulation bzw. Bodenbildung im Gange;
  - Fed hat Zinsen erhöht, weitere sind möglich;
  - der Aktienmarkt bricht ein.

  Diese Angaben prüft Schritt 2 (Lage heute je Treiber), mit eigener Recherche.
- **Spannung zu F-B (E-170):** *„ob die Lage es zulässt“* ist eine Sperre, F-B sagt dagegen „nur Information“ und *„kein Deckel aus Markt oder Makro“* — das betrifft die
  Regelwahl beim Hebel; beim Spot sind Phasen schon Sperren (E-229, E-272); dazu *Achsen sind Gewichte,
  keine Blocker*. Das wird in M/F **offen vorgelegt** und nicht still aufgelöst. Die alte Grenze war die Auflösung (wenige Regimewechsel);
  Lösungswege dafür (Memory-Vorgabe 28.11., E-264): längere Historie, andere Assetklassen und Ereignisse.
- **Schon behandelt (E-135, Gegenstand für Schritt 2):** *„kein Makrokanal läuft den BTC-Wenden voraus“* (T1); Geldausweitung *„keine
  Voraussetzung“*, Zyklus 2022–25 bei schrumpfenden Notenbank-Bilanzen (T2, nach E-141 (c) nur Beschreibung). Der Nutzer sieht QE als Auslöser
  2021 — beides ist in M nebeneinander zu prüfen. Ferner E-132 (Zyklus nur Fakt), W-XI (E-183/E-193), E-124 Season-Ampel.
- **Zusatz für Schritt 2:** Liquidität und QE (Fed-Bilanz WALCL, Reserven, M2) gehören zu den Treibern; WRESBAL fehlt laut 1.5.

## 3. Nutzervorgabe 16.12.2026 — regional und global (E-277)

*„FED, Zinsen ist nur ein Beispiel du musst das auf reginale und globale Ebene heben“* — gilt für M und N (E-277 Teil A).

- **Ebenen:** je Region (USA · Eurozone · Japan · China · Großbritannien/Schweiz · Schwellenländer) und global.
- **Je Region:**
  - Geldpolitik je Notenbank (Fed, EZB, BoJ, PBoC, BoE, SNB, …) samt Bilanz (QE/QT);
  - Fiskal und Politik;
  - Kredit und Banken;
  - Aktien;
  - Risikoappetit.
- **Global:**
  - Weltliquidität;
  - Dollar;
  - Welthandel und Zölle;
  - Geopolitik;
  - Energie;
  - Rohstoffe und Edelmetalle;
  - Stablecoins.
- **Zustände:** Straffung · neutral · Lockerung; dazu **Schock/Krise** und **Liquiditätsflut**. Definition und Schwellen liefert M.
- **Schritt 2 neu gefasst:**
  - *Lage heute* je Region und global, beschreibend, selbst recherchiert, mit Quelle und Datum.
  - Vorher eine *Datenabdeckung je Region*: was ist frei und am NB vorhanden, was fehlt. Nur kostenfreie Quellen; robots.txt und Bedingungen vor jedem automatischen Abruf.
  - Die Lageangabe des Nutzers (§2) wird dort geprüft.

- **Wirkungsbild je Markt (Nutzer 16.12., nachgereicht):** *„je markt eine Abhängigkeit und Auswirkung zeigen - z.B. Japan, USA, was passiert je
  Assetklasse wenn diese Märkte, Politik und Finanz sich in eine Richtung entwickeln“*. Schritt 2 liefert deshalb je Region und global:
  - die Richtung (z. B. BoJ strafft · Fed lockert · China stützt · Zölle steigen);
  - die Abhängigkeit (Übertragungsweg: Zins, Dollar, Yen-Carry, Liquidität, Risikoappetit, Kredit);
  - die Auswirkung je Assetklasse (Krypto Kern, Altcoins, Aktien, ETF, Rohstoffe/Metalle; Anleihen/Dollar), als Rückblick je Ereignis mit
    ehrlicher Fallzahl, beschreibend (E-216), Daten vor dem 01.12. (E-200).

  Bestehende Bausteine: Empfindlichkeit je Asset K29/K40/K42 (§1), E-135 (T1–T4, z. B. Kopplung BTC–Nasdaq).

## 4. Schritt 2 — Lage heute je Region und global, mit Wirkungsbild (16.12.2026)

*Beschreibend, keine Messung (E-216), keine Anlageberatung.* Die Angaben stammen aus einer Web-Recherche am 16.12. in vier getrennten
Durchgängen (USA · Europa · Asien/Schwellenländer · Global/Krypto). Viele Quellen sind Sekundärquellen. ⚠ markiert Unbelegtes oder
Widersprüche. Die Quellenlisten liegen in den Durchgangsberichten (Arbeitsstand 16.12.); unten ist je Punkt die Hauptquelle genannt.
Die Fallzahl der Episoden ist klein (je Mechanismus 1–4): das sind **Anschauung, kein Beleg**.

### 4.1 Datenabdeckung je Region (Code und Daten, nur gelesen)

- **Kernbefund:** Am NB läuft außer den USA **keine Region**.
  - Fremde Leitzinsen und M2 sind seit 17.10. eingefroren (alte Kette).
  - EZB- und BoJ-Bilanz sowie EUR/USD und USD/JPY gibt es nur am Desktop (`p74_fred.csv`, bis 10/2026).
  - Für Großbritannien, die Schweiz und China (außer LPR und M2) gibt es nichts.
- **Kursseite je Region:** am Desktop gut belegt (`messdaten` bis 03.09.). Es fehlen ein China-Index, ein Index für GB/CH und Währungsreihen.
- **USA:** am NB laufend mit Historie (Leitzins, Nettoliquidität, CPI) oder nur als Tagesstand (DGS2, Dollar, Renditen, Kredit, VIX).
  `macro_snapshot`, SPY, ^NDX und GC=F stehen seit 27.11. still.
- **Mit kostenfreien Quellen schließbar** (nur benannt, nicht abgerufen; robots.txt und Bedingungen vor jedem automatischen Abruf):
  - **FRED** (Schlüssel am NB vorhanden; am Desktop unklar, §1.4 Nr. 5):
    - USA: SOFR, WRESBAL, T10YIE, UNRATE, PAYEMS, ICSA, INDPRO, STLFSI4;
    - Eurozone: ECBASSETSW, €STR, DEXUSEU;
    - Japan: JPNASSETS, DEXJPUS;
    - GB: SONIA, DEXUSUK;
    - Schweiz: DEXSZUS;
    - China: DEXCHUS;
    - Dollar gegen Schwellenländer: DTWEXEMEGS;
    - 10-J-Renditen DE/JP/GB/CH als OECD-Kopien (⚠ viele OECD-/IMF-Kopien bei FRED sind eingestellt; je Reihe prüfen).
  - **Weitere Datenportale:** ECB Data Portal (schon im Code) · BoJ Time-Series · BIS Data Portal (Leitzinsen von rund 40 Notenbanken) ·
    BoE IADB · SNB-Datenportal · Eurostat · IMF.
  - **Global:** NY Fed GSCPI, Geopolitical-Risk-Index, Unsicherheitsindizes (Wirtschaftspolitik, Handelspolitik), CPB World Trade Monitor,
    CFTC-COT für Öl (Code vorhanden, NB-Job fehlt).
  - **Nicht frei oder unklar:** Fed-Funds-Futures (Zinserwartung), MOVE/VSTOXX außerhalb von Yahoo (ROT), China-Primärquellen.
- **Offen** (aus §1): Gilt die Einstufung Yahoo ROT auch für die vorhandene Desktop-Historie? Sammelt das NB `ereignis`?

### 4.2 USA

- **Fed:** am **09.12.2026 um 25 Bp auf 4,00–4,25 % erhöht** (12:0), die zweite Erhöhung 2026 nach September; Vorsitz Warsh, gegen öffentlichen
  Druck des Präsidenten auf Senkungen (federalreserve.gov 09.12.).
  - Dot-Plot: Median Ende 2027 bei 4,6 % (4,625), also etwa zwei weitere Erhöhungen; ⚠ wie viele Teilnehmer drei sehen (8 oder 9), ist uneinheitlich.
  - Markt: rund 83–85 % Wahrscheinlichkeit für eine Erhöhung im Januar.
  - Bilanz 6,74 Bio. USD, seit November flach. Die Reservekäufe ruhen seit 14.08.; ⚠ der Stand im Dezember ist offen.
- **Wirtschaft:**
  - CPI November 3,7 %, Kern 2,9 %.
  - Arbeitsmarkt November −6.000 Stellen, Revisionen −78.000; die Arbeitslosenquote fiel auf 4,0 %, aber nur durch einen Rückgang der
    Erwerbsbeteiligung.
  - BIP Q3 +4,3 % annualisiert.
- **Anleihen und Dollar:** 2 J rund 4,8 %, 10 J rund 4,9 % (Anfang Dezember kurz über 5 %); der Abstand 2/10 J beträgt nur 13 Bp. Dollar
  sieben Wochen in Folge stärker, Broad Index 125,2 (FRED 11.12.).
- **Politik:**
  - Midterms 03.11.: Die Demokraten haben beide Kammern gewonnen, die Regierung ist geteilt.
  - Shutdown am 11.12. abgewendet, Übergangshaushalt bis 19.03.2027.
  - Zölle: IEEPA-Zölle im Februar gekippt, Ersatzzölle nach Section 122/301, ⚠ teils gerichtlich angegriffen.
- **Aktien:** S&P 500 Rekord am 06.10. bei 7.819; tiefster Schluss am 20.11. bei −11,6 %; am 14.12. rund −10,7 %. Nasdaq-100 am 20.11.
  bei −19,8 %. VIX am 20.11. 35,9, am 10.12. rund 26. Ursache: Zweifel an KI-Investitionen und Straffung in die Abschwächung hinein.
  ⚠ Kreditspreads und Bankenstress im Dezember sind nicht belegt.
- **Deine Lageangabe geprüft:**
  - *„Zinsen Fed wurden erhöht und weitere sind möglich“*: **stimmt**.
  - *„Aktienmarkt bricht gerade ein“*: **teilweise**. Es ist eine Korrektur von rund 10–12 % (S&P) bzw. 15–20 % (Nasdaq), kein
    Bärenmarkt von −20 % beim S&P.

### 4.3 Eurozone, Großbritannien, Schweiz

- **Lage:** Seit dem Iran-Krieg (ab 28.02.2026) wirkt ein **Energieschock**; Brent lag im Oktober im Schnitt bei 108 $ (BoE).
- **Notenbanken:**
  - **EZB:** Einlagesatz 2,50 % nach Erhöhungen im Juni und am 10.09.; für **17.12.** wird +25 Bp auf 2,75 % erwartet. Lagarde geht,
    ab Februar 2027 folgt Hernández de Cos.
  - **BoE:** auf 4,00 % erhöht (Sitzung 04./05.11., verkündet 05.11.; ⚠ Abstimmung 8:1 oder 9:0 je Quelle), die erste Erhöhung seit 2023; Entscheid am 17.12.
  - **SNB:** 0 % (10.12.), „wachsamer“, bereit zu Devisenmarkt-Eingriffen.
- **Wirtschaft:**
  - Eurozone: Inflation November 3,7 % (Schnellschätzung, endgültig am 17.12.), Kern 2,4 %, Energie +18 %; BIP Q3 +0,4 %.
  - Länder in Q3: Deutschland +0,1 % (Beschäftigung −222.000), Frankreich leicht negativ, Italien 0. Das ist **Stagnation**, keine technische
    Rezession.
  - UK: Inflation 3,6 %.
- **Anleihen, Währung, Fiskal:**
  - Bund 10 J rund 3,1 %. Abstand Italien–Bund rund 102 Bp; Abstand Frankreich–Bund 132 Bp, im Oktober Hoch bei rund 175 Bp.
  - EUR/USD 1,0745, −8,5 % in 12 Monaten; der Franken ist als sicherer Hafen schwach.
  - Deutschland: Haushalt 2027 mit Verteidigung 110 Mrd. €, Neuverschuldung rund 210 Mrd. €.
  - Frankreich: Defizit 5,4–5,5 %, keine Mehrheit der Regierung.
- **Aktien:** Stoxx 600 vier Tage in Folge schwächer (15.12.), Banken −2,5 %; FTSE 100 noch am 07.12. auf Rekord. Ein Rückgang, kein Crash.
- **MiCA:** Die Übergangsfrist endete am 01.07.2026 ohne Verlängerung; USDT ist laut einer Sekundärquelle nicht zugelassen.

### 4.4 Japan, China, Schwellenländer

- **Japan:**
  - **BoJ** 1,25 % (Erhöhung im September, ⚠ Tag 18.09. nur aus Sekundärquelle); für **17./18.12.** wird +25 Bp auf **1,5 %** erwartet, das wäre der höchste Stand seit 31 Jahren.
  - Rendite JGB 10 J 2,56 %, ein 7-Monats-Tief (⚠ nur eine Quelle, TE; kurz vor einer erwarteten Erhöhung auffällig).
  - **USD/JPY rund 161–162** (161,2 am 11.12., 160,8 am 14.12., 162,1 laut TE 16.12.), der schwächste Yen seit Juli; im Juli/August gab es Interventionen.
  - Der **Zinsabstand zu den USA ist gewachsen** (Fed 4,00–4,25 % gegen BoJ 1,25 %). Ob Carry-Positionen gewachsen sind, ist
    offen: ⚠ Positionierungsdaten nicht gefunden.
  - Fiskal expansiv (Regierung Takaichi). Nikkei rund 58.000, im Herbst 63–66 Tsd.
- **China:**
  - PBoC: LPR 3,0/3,5 % seit 18 Monaten unverändert, „locker, aber keine Eile“.
  - BIP Q3 4,5 %, im November schwächer. CPI +0,6 %, **PPI +5,3 %** (⚠ Ursache nicht geprüft).
  - Immobilien: Neubaupreise im 41. Monat in Folge rückläufig.
  - Kredit (TSF) +7,0 %, **Kreditimpuls schwächer**.
  - Die Wirtschaftsarbeitskonferenz (11.12.) beschloss für 2027 eine „proaktivere“ Fiskalpolitik und eine lockere Geldpolitik.
  - Yuan über ein Jahr +4,5 %. Hang Seng auf 19-Monats-Tief (−13,8 % über ein Jahr). Handelswaffenruhe mit den USA, Verlängerung über den
    10.01.2027 von Trump angekündigt. Krypto-Verbot auf dem Festland, Stablecoin-Lizenzen in Hongkong.
- **Schwellenländer:**
  - IIF: Zuflüsse 2026 rund 1,66 Bio. USD; als Risiken nennt es eine KI-Korrektur und weitere Fed-Erhöhungen.
  - Notenbanken: **Indien +50 Bp auf 6,0 %** (04.12.); Brasilien 13,75 %; Türkei 36 %.
  - Der Won ist schwach, Ausländer verkaufen Aktien in Korea.

### 4.5 Global und Krypto

- **Liquidität:** Die Fed strafft (Zins), ihre Bilanz ist flach. EZB, BoE und BoJ bauen ihre Bilanzen ab (⚠ das ist ein **Ausblick vom
  Januar 2026**, −1 bis −1,2 Bio. USD, kein Dezember-Stand). Die **Richtung ist straffend**. ⚠ Globale M2 und die Summe der Notenbankbilanzen sind für Dezember als Zahl nicht belegt.
- **Dollar:** 20-Monats-Hoch.
- **Energie:** Brent widersprüchlich: 101 $ Spot (EIA 08.12.) gegen unter 85 $ Termin (11.12.) ⚠. Gasöl fast −40 % seit September.
- **Gold:** 3.666 $ (14.12.), Rekord 5.589 $ am 28.01.2026, also **rund −34 %**; seit Jahresbeginn **fallend**. Silber rund 42 $ (im Januar über 100 $).
- **Geopolitik:** Iran-Krieg 2026 mit zweimaliger Sperre der Straße von Hormus im April und Interimsabkommen im Juni; im Dezember weiter Angriffe
  auf Tanker.
- **Stablecoins:** 283 Mrd. USD, −11 % seit dem Hoch im Mai, zuletzt stabil.
- **Krypto am 16.12. (CoinGecko):**
  - **BTC 44.249 USD**, ATH rund 126.200 USD am 06.10.2025, also **−65 %**. Tief 40.700–41.300 USD am 05.–08.12. (rund **−68 %**). Der
    Bärenmarkt läuft seit dem ATH 436 Tage (Quelle: „rund 425“), nach Quelle der längste bisher.
  - ETH 1.378 USD, SOL 55 USD. BTC-Dominanz 53 %. Am 05.12. erreichten 21 der Top 100 an einem Tag ein Allzeittief.
  - ⚠ Die Gegenprüfung fand 46.900 USD am 14.12. (Fortune), andere Quellen 47–48 Tsd.; der Kurs schwankt stark (Rückprall über 51 Tsd. am 09.12., wieder
    abgegeben).
- **Kapitulationszeichen auf Rekordwerten** (laut K33 Research, Sekundärquelle via FXStreet, 09.12.; nicht zu verwechseln mit den
  Katalognummern K29/K40):
  - realisierter Verlust 23,6 Mrd. USD an einem Tag (2022: 15,5 Mrd.);
  - 61 % des Angebots im Verlust;
  - 39 % unter dem 200-Wochen-Schnitt;
  - Fear & Greed seit zehn Tagen bei 5–7;
  - ETF-Abflüsse auf Rekord, danach wieder Zuflüsse;
  - Miner-Erlös (Hashprice) auf Rekordtief.
- **Deine Lageangabe geprüft:**
  - *Bärenmarkt*: **belegt**.
  - *Kapitulation im Gange*: **belegt im Sinn der Marktberichte**. Im Sinn des Systems (E-229, Bodenzone und q) **nicht ausgewertet**;
    E-276 sagt dazu heute nichts.
  - *Bodenbildung*: **nicht belegt**. Der Rückprall ist abgegeben, das Tief wurde noch nicht erneut getestet. Es gibt Gegenstimmen mit
    Kursen in den niedrigen 30 Tsd. (zitierte Einzelmeinung, 12.12.).
  - Zur Einordnung in die eigene Regel: Die **Bodenzone und Kapitulationszählung des Systems** (E-229, q) sind hier nicht ausgewertet; das
    wäre ein Blick in den laufenden Betrieb, keine Messung.
  - ⚠ Die Standzeile in E-220 (05.12., „Bärenmarkt ≈ −53 %“) ist überholt: am Tief rund −68 %, heute rund −65 % (Nachtrag dort).

### 4.6 Wirkungsbild je Markt — Richtung → Übertragungsweg → Auswirkung je Assetklasse

**Heute, je Region** (Richtung):
- **USA:** Straffung in die Abschwächung, starker Dollar, rund 5 % Rendite, flache Kurve, KI-Zweifel.
- **Eurozone/UK:** energiegetriebene Erhöhungen in der Stagnation; Haushaltsrisiko Frankreich.
- **Japan:** Straffung bei schwachem Yen; ein großer Zinsabstand hält den Carry-Trade offen.
- **China:** vorsichtige Lockerung bei schwachem Kredit; Fiskal 2027 expansiver.
- **Schwellenländer:** Druck durch Dollar und Fed; Indien strafft.
- **Global:** straffende Liquidität, Dollar-Hoch, Energieschock abklingend (⚠ widersprüchlich), Gold fallend, Stablecoins seit Mai
  schrumpfend, zuletzt stabil.

**Übertragungswege** (gängige Lesarten aus den Sekundärquellen, **nicht geprüft**; n = Zahl der Episoden unten):
- **(a) Realzins und Dollar** entziehen weltweit Liquidität; nach dieser Lesart trifft das langlaufende Wachstumswerte (Tech, Krypto)
  zuerst. ⚠ Für BTC widerspricht E-135 T4: 2026 hat sich BTC vom Nasdaq gelöst; und T1: kein Makrokanal läuft den Wenden voraus.
- **(b) Yen-Carry:** In den Fällen wirkte ein **plötzlicher, starker Yen-Anstieg** (08/2024), angekündigte BoJ-Erhöhungen nicht
  (12/2025, 09/2026) — n = 1 gegen 2, kein Muster.
- **(c) Energie → Inflation → Zinsen** (Europa am stärksten).
- **(d) Risikoappetit:** KI-Bewertungen bewegen USA und Asien gemeinsam.
- **(e) China-Kredit und Stimulus** → Rohstoffe und asiatische Aktien; Krypto reagierte im einen Fall (09/2024) kaum, n = 1.
- **(f) Haushalt und Renditeabstände** (Frankreich, Italien) → Banken.

**Episoden** (je Assetklasse; Krypto Kern / Altcoins · Aktien · Anleihen · Gold · Rohstoffe · Dollar; alle **vor** dem 01.12.2026). ⚠ ETF
als eigene Klasse (E-222) ist nicht gesondert erhoben; Altcoins nur 2018 und 2021, beides ⚠:
- **Straffung 2018** (Erhöhungen + QT): BTC rund −73 %, Altcoins stärker (ETH rund −80 % ⚠). Anleihen, Gold und Öl im Minus.
- **Straffung 2022 + Energieschock:** BTC −65 %, Nasdaq −33 %, S&P −18 %, Anleihen weltweit −17 %, Gold ±0, Rohstoffe +16–22 %, Dollar
  +8,5 % (im 4. Quartal −10 %).
- **Lockerung 2019** (drei Senkungen, Ende der QT): S&P +29 %, Gold +16–18 %, BTC stark im Plus, aber −45 % ab Juni.
- **Schock Corona 12.03.2020:** BTC −25 bis −27 % an einem Tag (über −50 % seit Februar), S&P −9,5 %, Gold −3 %. **Alles fiel gemeinsam, es
  gab keinen sicheren Hafen.**
- **Liquiditätsflut 2020–21:** Fed-Bilanz von rund 4,2 auf 8,9 Bio. USD. BTC-Top bei rund 69 Tsd. USD im November 2021, Altseason mit
  BTC-Dominanz rund 70 → 40 % ⚠ (Zahlen aus dem Gedächtnis der Durchgänge, nicht nachgeprüft). Das fällt mit deiner Sicht *„QE als
  Auslöser“* zeitlich zusammen; die Zahlen sind nachzuprüfen.
- **Yen-Carry-Abbau 05.08.2024:** Nikkei −12,4 %, VIX intraday 65, S&P −3,0 %, BTC Tief 49 Tsd. (−8 % in 24 h), Gold −0,8 %. Bei den
  BoJ-Erhöhungen 12/2025 und 09/2026 wurde der Yen **schwächer**, BTC stieg.
- **China-Stimulus 24.09.2024:** CSI 300 +14,5 % in einer Woche, Kupfer +6,7 %; **BTC reagierte kaum**.
- **Yuan-Abwertung 11.08.2015:** Rohstoffe, Schwellenländer und Aktien weltweit fielen; ⚠ BTC mit eigenen Ursachen.
- **Bankenstress März 2023:** USDC verlor die Bindung (Tief rund 0,90), danach BTC +18 % in 24 h.
- **Europa** (⚠ aus dem Gedächtnis der Durchgänge, nicht per Quelle nachgeprüft):
  - Euro-Schuldenkrise 2011/12: Rendite Italien zeitweise über 7 %, Bund unter 1,5 %, Euro Stoxx 50 rund −35 % (Mitte bis September
    2011), Gold mit Rekord im September 2011; Krypto zu klein.
  - SNB-Aufhebung des Mindestkurses 15.01.2015: EUR/CHF im Handelsverlauf rund −30 %.
  - Gilt-Krise 09/2022: GBP/USD rund 1,035 (Rekordtief), Notkäufe der BoE; zugleich Fed-Straffung (Ursachen vermischt).
  - Brexit-Votum 06/2016: nicht recherchiert.

**Gegenbelege, ehrlich:**
- **2026 selbst** widerspricht einer einfachen Liquiditätsregel: Die QT der Fed endete zum 01.12.2025, danach kaufte die Fed Reserven
  (bis 14.08.2026) — und trotzdem lief der Bärenmarkt (begonnen am ATH 06.10.2025) weiter.
- Die rollierende Korrelation BTC–M2 schwankte seit 2021 zwischen +0,95 und −0,90 (CryptoSlate, Fenster dort; **keine eigene Messung**).
- Das passt zu **E-135**:
  - T1 *„kein Makrokanal läuft den BTC-Wenden voraus“*;
  - T2: Geldausweitung ist *„keine Voraussetzung“* (Zyklus 2022–25 bei schrumpfenden Bilanzen) — Vorbehalt E-141 (c): Beschreibung,
    kein Messbefund.
- Deine Sicht (QE 2021 als Auslöser) und E-135 stehen damit **nebeneinander**: Die Flut fiel mit dem Top 2021 zusammen, aber die Liquidität
  läuft den Wenden nicht verlässlich voraus.

### 4.7 Abdeckung je Region × Kennzeichnung (E-277 Teil A)

✔ recherchiert · teilw. = teilweise · ⚠ unsicher/widersprüchlich · — nicht recherchiert

| Region | Zins | Bilanz | Fiskal/Politik | Konjunktur/Inflation/Arbeit | Währung | Kredit/Banken | Aktien | Risikoappetit |
|---|---|---|---|---|---|---|---|---|
| USA | ✔ | ✔ (Reservekäufe Dez. ⚠) | ✔ (Treasury-Finanzierung/QRA —) | ✔ (Immobilien —) | ✔ | ⚠ nicht belegt | ✔ | ✔ VIX |
| Eurozone | ✔ | ⚠ Bestand Ende 2025 | ✔ DE/FR | ✔ | ✔ | ⚠ Banken −2,5 %, Ursache offen | ✔ | — (VSTOXX) |
| Großbritannien | ✔ | ⚠ Bestand, Tempo offen | — | teilw. (Inflation; Arbeit veraltet) | ⚠ GBP offen | — | ✔ FTSE | — |
| Schweiz | ✔ | — | — | teilw. (Inflation, BIP-Prognose) | ⚠ CHF-Kurs offen | — | — (SMI) | — |
| Japan | ✔ | — | teilw. (Paket ⚠) | teilw. (Inflation/Löhne ⚠; Konjunktur, Arbeit —) | ✔ | — | ✔ | — |
| China | ✔ | — | ✔ | ✔ | ✔ | ✔ (TSF) | ✔ | — |
| Schwellenländer | teilw. (IN, BR, TR) | — | — | — | teilw. (KRW) | — | teilw. | — |

**Global:** Weltliquidität ⚠ (nur Prognose) · Dollar ✔ · Welthandel teilw. (nur US-Zölle) · Geopolitik teilw. (Nahost, Ukraine) · Energie ✔
(⚠ widersprüchlich) · Edelmetalle ✔ · Industriemetalle — · Stablecoins ✔.

**Zustand je Region** (Straffung/neutral/Lockerung, Schock/Krise, Liquiditätsflut, Risk-on/off): hier **nicht vergeben**. Die Zustände
brauchen erst ihre Definition und Schwellen aus M (E-277). Ob etwa der Energieschock 2026 ein „Schock“ im Systemsinn ist, lässt sich
ohne sie nicht sagen.

### 4.8 Was daraus für die nächsten Schritte folgt (Lesart, nichts entschieden)

- **Übergang (Bärenmarkt-Ausstieg, E-220):** Ob heute ein Übergang vorliegt, ist **ohne Definition nicht feststellbar**. Die Definition
  wird **blind gegenüber den Daten ab 01.12.** festgelegt (E-200); §4.5 hat den Verlauf ab 01.12. beschrieben, er darf nicht in die
  Definition einfließen. Kandidaten aus den Episoden, getrennt nach den zwei gleichrangigen Kennzeichnungen (E-220 V1):
  - **Kryptophase:** Rückgang vom Rekord, Ende der Zonen-Episode (q über 0,50, E-246), Rückeroberung des 200-Wochen-Schnitts.
  - **Makrolage-Wende:** Ende der Straffung bzw. Wende der Notenbanken, Dollar-Wende, Liquiditätswende, Wende der Stablecoin-Menge.
  - Jeder Kandidat ist ein **Fakt im Phasenbild**. Als Bedingung wäre er eine neue Regel → K, gemessen in P3 (Muster V35).
- **Schock/Krise und Liquiditätsflut** (E-277): Vorbilder für die Definition in M sind Corona 03/2020 und Bankenstress 03/2023
  (Schock/Krise) sowie 2020–21 (Liquiditätsflut).
- **Datenlücke je Region** (§4.1, §4.7): **Vorschlag zur Abstimmung** — als Vorbedingung vor P3 aufnehmen. Ob es eine Vorbedingung wird,
  ist eine Vorgabe und noch nicht entschieden.
- **F:** Offen bleibt die Spannung zu F-B: Sperrt die Lage oder gewichtet sie nur (E-275, E-277)? §4 ist der **M-Zwischenstand**, auf den
  F aufsetzt (E-219). Entschieden wird das in F, nicht hier.
- **Termine diese Woche** (V38): EZB und BoE (17.12.), BoJ (17./18.12.); EZ-Inflation endgültig 17.12. ⚠ Die Daten-Termine der Regionen
  (Inflation, Arbeit, PBoC-LPR) sind nicht erhoben.

## 5. Schritt 3 — Definition der Kryptophase samt „Übergang“ (Bärenmarkt-Ausstieg), 16.12.2026 → E-278

**Auftrag:** Der Nutzer schrieb am 16.12. *„weiter mit Definition Übergang“*. Zugrunde liegt seine Frage *„wann und wo verlassen wir den
Bärenmarkt, und wie wird das bestätigt“* (E-275). E-220 legt fest: Kryptophase über den *„Kursrückgang vom Rekord“*, Zustände Aufwärts ·
Bärenmarkt · Übergang, und der Übergang (*„Boden/Erholung“*) *„braucht eine eigene Definition; Schwellen aus M“*.

**Rahmen:**
- **Beschreibung, keine Messung (E-216).** Es gibt keinen Ertrag, keine Nullwelt und kein Urteil „trägt“. Gezählt wird nur, **wann** eine
  Variante einen Zustand ausgerufen hätte und wie oft sie zurückfiel (wie im Präzedenzfall E-246).
- **Nicht verblindbar (E-200 A), darum diese drei Schutzmaßnahmen:**
  - Die Kryptophase hat ein Kalenderdatum als Kern. Alle Bärenmärkte 2013–2026 sind mit Datum vorbekannt, auch aus dem Modellwissen.
  - Schutz 1: Die Daten sind hart am **30.11.2026** geschnitten (CoinMetrics endet am 04.10.2026).
  - Schutz 2: Die Definition ist **a priori** begründet (§5.2) und wird nicht aus der Tabelle gewählt; die Tabelle ist Anschauung.
  - Schutz 3: Die Definition wird **committet, bevor** sie auf die Zeit ab 01.12. angewandt wird.
  - ⚠ Den Verlauf ab 01.12. kennen wir aus §4.5. Er ist nicht Grundlage der Vorgaben.
- **Werkzeug:** `Rechenkern_02_10/uebergang_beschreibung.py` liest nur `data/_spot/coinmetrics.db` (mode=ro); die Ausgabe steht in
  `uebergang_beschreibung.txt`. Die Tabelle wurde mit eigenem Code **unabhängig nachgerechnet**, alle Zeilen sind bestätigt.
- **Fallzahl:** sechs Bärenmarkt-Episoden ab 2013 (2013-04, 2013-12, 2018, 2021, 2022, 2026). Das ist **kein Befund**.

### 5.1 Was es schon gibt (Bestand, nur gelesen)

- **Rückgang vom Rekord:**
  - `p72_historie_voranalyse.py` (≥ 50 %, Ende nur rückblickend);
  - `agent/makro_lage.py` `baer_phasen` (20 %, nur Nasdaq; BTC bekommt dort nur „x % vom Hoch“, am NB täglich).
- **q-Bodenzone** (E-229/E-230): Stufen 0,20 / 0,10 / 0,05. Die Bestätigung ist ein Sturz ≤ −3 σ bei q des Vortags ≤ 0,20. Die
  **Zonen-Episode** endet bei q > 0,50 (E-246). ⚠ q läuft am NB noch nicht; das ist die Vorbedingung V2 (E-245) für Spot Kern.
- **Weitere Bausteine:**
  - Season-Ampel (E-124, *„erkennt den Beginn nicht genau vorab“*);
  - EMA-Trend und MVRV in `regime.py` (alte Kette);
  - W-XI Trendzustand (ohne Definition).
- **Was fehlte:** ein **kausales** Ende-Kriterium für BTC. Bisher endet ein Bärenmarkt erst am neuen Rekord oder rückblickend am Tief.

### 5.2 Die Definition (Vorgaben, widersprechbar)

**Was sie ist:**
- Jeder Zustand ist ein **Fakt** im Phasenbild. Er wird nur aus Daten bis zum jeweiligen Tag bestimmt, und jeder Wechsel trägt sein Datum
  („bekannt ab“).
- Es sind Konventionen eines Fakts (E-220 *„Schwellen aus M“*), keine Signalparameter.
- **Vermerk:** Wird die Kryptophase in F/K **Bedingung einer Regel**, werden G, Start und Bestätigung zu **Parametern**. Dann gilt:
  Auswahlregel vorab, Messung in P3, einmal Bestätigung auf der Prüfzeit (E-200; Regel „Schwelle ist Messung“).

| Wechsel | Regel |
|---|---|
| Aufwärts → **Bärenmarkt** | Tagesschluss ≤ Rekord × (1 − **G**), **G = 50 %**. Ab da läuft eine **Bärenmarkt-Episode** mit eigenem Tief |
| Bärenmarkt → **Übergang, Stufe „Erholung“** | Tagesschluss ≥ Tief der Bärenmarkt-Episode × **1,5** (+50 %) |
| Übergang „Erholung“ → **Übergang, Stufe „gefestigt“** | Tagesschluss ≥ Tief × **2** (+100 %) |
| Übergang → **Bärenmarkt** („zurückgefallen“) | Tagesschluss **unter** dem Tief der Bärenmarkt-Episode; das Tief wird neu gesetzt |
| jeder Zustand → **Aufwärts** | **neuer Rekord** (Tagesschluss über dem alten Hoch) = Bärenmarkt-Ausstieg **bestätigt** |

**Begründungen, a priori:**

- **G = 50 %:**
  - Das ist der Bestand (`p72`, Memory *„20 % gilt für Aktien, nicht für BTC“*). Die Tabelle ist nur Anschauung:
    - Bei 35 % würde schon die Korrektur 07/2017 mitten im Anstieg zum Bärenmarkt, und die echten Bärenmärkte 2018, 2022 und 2026 begännen
      früher.
    - Bei 60 % wäre 2026 bis zum Datenende (04.10.) kein Bärenmarkt, obwohl der Kurs seit Juni rund −51 bis −53 % stand. Auch den Sommer 2021
      erfasst 60 % nicht.
  - ⚠ **G liegt auf einer Kante.** 2021 wurde bei genau −50 % überschritten, 2026 bei −51 %. Am NB rechnet Binance statt CoinMetrics, und
    das kann um Tage verschieben. Der Abgleich gehört zum Bauvermerk.
  - **Folge:** Der Sommer 2021 (Tief rund −53 %) zählt als kurzer Bärenmarkt. Das ist ein Fakt; der Übergang folgte nach drei Wochen.
- **Zwei Stufen statt einer Wahl:**
  - Der Übergang ist *„Boden/Erholung“*. Die frühe Stufe „Erholung“ (+50 %) meldet sich nahe am Tief, die Stufe „gefestigt“ (+100 %)
    selten falsch.
  - Beides sind **Fakten über den Abstand zum Tief**. So muss niemand zwischen „früh“ und „sicher“ wählen; es wird beides gezeigt.
  - Angezeigt wird der Fakt selbst: **„+x % vom Tief, Tief hält seit n Tagen“**. Das Wort „Übergang“ ist keine Vorhersage (Regel 4).
- **Boden** (E-220 *„Boden/Erholung“*): Er bleibt im Zustand **Bärenmarkt** als Zusatzfakt sichtbar, nämlich als q-Bodenzone und
  Kapitulation aus E-229 (Information, V35), sobald q am NB läuft (V2).
  - Eine eigene Stufe „Boden“ gibt es nicht, weil die Bodenzone kein Ende des Bärenmarkts anzeigt: 2018 und 2022 lag sie Monate vor dem
    Tief.
- **Bestätigung = neuer Rekord:**
  - Das ist der eindeutige Fakt ohne eine weitere Zahl.
  - Die Alternative „Rückgang wieder unter G/2 = 25 %“ wäre 3 bis 9 Wochen früher gewesen (2016-12-22 statt 2017-02-23, 2020-11-05 statt
    11-30, 2024-02-14 statt 03-04). Sie hatte aber 2014 einen Fehlhinweis (05.01.2014 Aufwärts, 20.02.2014 wieder Bärenmarkt) und braucht eine
    weitere Zahl.
- **Makro neben, nicht in der Definition:**
  - Tragend ist **E-220 V1** (Nutzerentscheid): Kryptophase und Makrolage sind **zwei gleichrangige Kennzeichnungen**. Die Makrolage steht im
    Phasenbild und in der Mail **neben** dem Übergang (je Region, §4).
  - Zusätzlich gilt E-135 T1, dass kein Makrokanal den Wenden vorausläuft.
  - Ob ein Schritt eine **gleichzeitige Makro-Bestätigung** braucht (Sperre oder Gewicht), entscheidet **F** (F-B, E-275, E-277).
- **Absturz im Übergang ohne neues Tief** (Corona 03/2020): Der Zustand bleibt „Übergang“. Der Schock erscheint als **Schock/Krise** in der
  Makrolage (E-277, Schwellen im nächsten M-Schritt).
- **Begriffe:**
  - Leitwert BTC für den Krypto-Gesamtmarkt (E-220).
  - Tagesschluss UTC. Messbasis CoinMetrics `PriceUSD`; Betrieb Binance BTC/USDT, abzugleichen.
  - Der Rekord zählt seit Datenbeginn 18.07.2010; die Ausgabe zeigt ab 2013.

### 5.3 Anschauung: wann hätten die Stufen gemeldet?

Rechnung mit G = 50 % und Bestätigung am neuen Rekord. „+T“ heißt: so viele Tage nach dem Tief der Bärenmarkt-Episode. Rückfälle sind je
Episode gezählt. Die Vergleichsregeln Q und J stehen dabei, sind aber **nicht gewählt**.

| Bärenmarkt-Episode (Beginn · Tief) | Erholung +50 % | gefestigt +100 % | Q (q > 0,50 nach Zone) | J (365-T-Schnitt) | Bestätigt (Rekord) |
|---|---|---|---|---|---|
| 11.04.2013 · 06.07.2013 | 18.04. (Rückfall 05.07.), 17.08. | 23.04. (Rückfall 05.07.), 14.10. | – | – | 05.11.2013 |
| 18.12.2013 · 14.01.2015 | 03.01.2014 (Rückfall 27.03.), 25.05.2014 (Rückfall 03.10.), 26.01.2015 (+12) | 02.11.2015 (+292) | 28.05.2016 (+500) | 16.08.2014 (Rückfall 03.10.2014), 17.10.2015 (+276) | 23.02.2017 |
| 01.02.2018 · 15.12.2018 | 17.02.2018 (Rückfall 30.03.), 02.04.2019 (+108) | 11.05.2019 (+147) | 26.05.2019 (+162) | 29.05. und 24.07.2018 (Rückfälle), 03.05.2019 (+139) | 30.11.2020 |
| 21.06.2021 · 20.07.2021 | 09.08.2021 (+20) | 15.10.2021 (+87) | – | 21.07.2021 (+1) | 19.10.2021 |
| 09.05.2022 · 09.11.2022 | 29.01.2023 (+81) | 23.10.2023 (+348) | 08.01.2024 (+425) | 14.03.2023 (+125) | 04.03.2024 |
| 05.06.2026 · 30.06.2026 (Datenende 04.10.) | – | – | – | 18.09.2026 ⚠ | – |
| **Rückfälle ab 2013** | **4** | **1** | **0** | **3** | |

Was die Tabelle zeigt:
- **„Erholung“** ist früh (2 Wochen bis 3½ Monate nach dem Tief). Sie fiel in Erholungsrallyes zurück, 4-mal in 6 Episoden. Jeder Rückfall
  ist selbst ein gemeldeter Fakt.
- **„gefestigt“** fiel nur einmal zurück (2013), kam aber 3 bis 11 Monate nach dem Tief; 2021 erst 4 Tage vor dem Rekord.
- **Q** ist noch später und braucht q.
- **J** hat ähnlich viele Rückfälle wie „Erholung“ und ist meist später.
- ⚠ **Zur Kontamination:** J hätte am Datenende bereits „Übergang“ gezeigt. Den späteren Verlauf kennen wir; er ist **nicht** Grund der
  Bewertung. J ist nicht gewählt, weil es gegenüber „Erholung“ nichts hinzufügt (Fehlhinweise 2014 und 2018).

**Stand am Datenende (04.10.2026):** **Bärenmarkt** seit 05.06.2026 (−51 %), Tief 30.06.2026, „Erholung“ noch nicht erreicht. Den Stand ab
01.12. liefert erst die committete Definition.

### 5.4 Was offen bleibt (mit Ort)

- **Bau:**
  - Kryptophase am NB: Rekord, Tief, Stufe und Datum werden **dauerhaft gespeichert**, nicht aus der rollierenden 500-Tage-Kopie abgeleitet.
    Der Rekord vom 06.10.2025 fällt am **18.02.2027** aus dem Fenster.
  - Der Startwert wird einmal aus der Messbasis gesetzt.
  - Binance gegen CoinMetrics abgleichen, weil G auf einer Kante liegt.
  - Anzeige im Phasenbild und auf der Statusseite.
- **F/K:**
  - Ob der Übergang eine **eigene Mail** bekommt („Jede Mail eine Handlung“).
  - Ob die Kryptophase Regeln wählt.
  - Ob eine Makro-Bestätigung nötig ist (E-219, E-275).
- **P3:** nur wenn die Phase Bedingung einer Regel wird (Vermerk oben; Muster V35).
- **M, nächster Schritt:** Schwellen für **Schock/Krise** und **Liquiditätsflut** (E-277), mit denselben drei Schutzmaßnahmen.

## 6. Schritt 4 — Schock/Krise und Liquiditätsflut: Definition je Region und global, 16.12.2026 → E-279

**Auftrag:** Nutzer 16.12. *„weiter mit Schock/Krise und Liquiditätsflut“*.
- E-277 führt die beiden Zustände der Makrolage je Region und global ein, mit den Beispielen *„Corona 03/2020, Bankenstress 03/2023“*
  und *„massives QE, 2020–21“*.
- Definition und Schwellen liefert M.
- Eingang des Nutzers (E-275): *„krisen wie z.B. Corona down und echte Finanzspritzen also massives QE ebenfalls eingeordnet werden“*.

**Rahmen:** wie §5.
- Beschreibung, keine Messung (E-216).
- Nicht verblindbar, darum die drei Schutzmaßnahmen: hart geschnitten am 30.11.2026, a priori begründet, Commit vor der Anwendung ab 01.12.
- Werkzeug `Rechenkern_02_10/schock_flut_beschreibung.py` (nur lesend: `messdaten.db`, `p73_fred.csv`, `p74_fred.csv`), Ausgabe
  `schock_flut_beschreibung.txt`.
- Die Ausgabe ist **unabhängig nachgerechnet**. Die dabei gefundenen Skriptfehler sind behoben:
  - Enddaten lagen eine Periode zu spät.
  - Monatsreihen griffen vor (jetzt erst ab Monatsanfang + 2 Monate verwendet).
  - Die G3-Reihe brach früh ab.
  - Das Krise-Datum war der Episodenbeginn.

**⚠ Was NACH dem ersten Blick dazukam — offen, damit niemand es für a priori hält:**
- **Vor dem ersten Lauf festgelegt:** nur der 20-Tage-Sturz ≤ −3 σ je Leitreihe und die Flut-Regel „2 × Median“ für M2, Fed-Bilanz und G3
  in USD.
- **Anlass der Nachbesserung war der Fehlschlag:** Der erste Lauf verfehlte *Bankenstress 03/2023* (in E-277 genannt) und *Yen-Carry
  08/2024* (aus §4.6, nicht aus E-277).
- **Nach dem Blick ergänzt:**
  - der **Wochensturz** (5 Tage ≤ −3 σ), als Angleichung an das Siegel §27.14 *„Tages- oder 7-Tage-Rendite ≤ −3 σ“*. Dort ist er
    selbst *„nach dem Blick gesetzt“*. Den Tageskanal habe ich weggelassen, weil ein einzelner Tag bei fetten Rändern zu oft auslöst; das
    ist eine Begründung, kein Beleg.
  - der **Bilanzsprung der Fed**, ohne Vorbild und aus dem Fehlschlag begründet;
  - die **zwei Stufen** Schock und Krise;
  - die **wechselkursneutrale** G3-Summe, weil 2016 eine „Flut“ aus der Yen-Aufwertung kam;
  - der **Energie**-Kanal, wegen der Taxativität von E-277.
- **Folge:** 2023 und 2024 sind damit **In-Sample**, sie bestätigen nichts. Das steht in Spannung zu E-230 (*„Änderung nach diesem Blick
  wäre Anpassung an die bekannte Stichprobe“*).
- **Zulässig ist das nur, weil die Zustände Fakten sind, keine Regeln.** Werden sie Bedingung einer Regel, gilt der Vermerk in §6.4.
- Black Swans bleiben dabei Störfaktor (Memory): Die Definition benennt sie hinterher, sie sagt sie nicht vorher.

### 6.1 Schock/Krise — Definition (Vorgaben, widersprechbar)

**Leitreihen:** Je Region gibt es eine Leitreihe, dazu USA-Unterzeilen für Kredit und Banken. Jeder Zustand ist ein Fakt mit Datum.
**Maßstab** ist der Sturz gegen die **eigene** Streuung: σ aus den 250 vorangehenden Handelstagen, etwa ein Jahr.

| Stufe | Regel | Bedeutung |
|---|---|---|
| **Schock** | 5-Tage-Rendite ≤ −3 σ | schneller Sturz |
| **Krise** | 20-Tage-Rendite ≤ −3 σ (20 Handelstage ≈ ein Börsenmonat) | tiefer, anhaltender Sturz |
| **Krise (Bilanzsprung)** | Wochenzunahme der Fed-Bilanz `WALCL` ≥ Mittel + 3 σ der 52 Vorwochen | Notliquidität, Bankenstress |
| **Energieschock** | Ölpreis (WTI) 5- oder 20-Tage-Rendite ≥ **+3 σ**, dieselbe Regel gespiegelt | Angebotsschock |
| Ende | 20 Handelstage ohne neuen Auslöser (dasselbe Fenster wie die Krise) | |

**Angezeigt wird der Fakt selbst** (wie E-278): *„20-Tage-Rendite −x %, das sind y σ“*. Der Stufenname ist nur die Kurzform.

| Region | Leitreihe | Datenlage |
|---|---|---|
| USA | `SPY` (darunter Kredit `HYG`, Banken `XLF`) | ab 1993 / 2007 / 1998 |
| Eurozone | `EZU` | ab 2000 |
| Japan | `EWJ` | ab 1996 |
| Schwellenländer | `EEM` | ab 2003 |
| Großbritannien, Schweiz, China | – | keine Leitreihe (Lücke §4.1) |
| Kredit/Banken außerhalb der USA | – | nicht abbildbar: Gilt-Krise 2022 und CS 2023 fehlen |

⚠ Alle Leitreihen sind **USD-ETFs**. Eine Bewegung der Landeswährung mischt sich ein: Ein Yen-Anstieg dämpft den Sturz bei `EWJ`, ein
Euro-Fall verstärkt ihn bei `EZU`. Die Flut ist dagegen wechselkursneutral gerechnet; der Dollar wird im Dollar-Kanal gezeigt.

**Global:** die **Zahl der Regionen** im Zustand, gezählt über USA, Eurozone, Japan und Schwellenländer („3 von 4“). Kredit und Banken
zählen nicht als Regionen. Eine eigene Schwelle gibt es nicht. **Herkunft:** die Region des ersten Auslösers. Den Grund (Pandemie, Bank,
Zoll, Krieg) liefert die Ereignisspur, nicht die Definition.

**Anschauung — Beginn je Leitreihe** (alle Episoden in der Ausgabe):

| Fall | nur Schock | Krise |
|---|---|---|
| 11.09.2001 | USA, Banken | EZ (−25 %) |
| Finanzkrise 2008 | 01/2008 USA, EZ, Japan; 10/2008 Banken (−36 %) | Banken 07/2008; Kredit 09/2008; USA, EZ, Japan, EM 10/2008 (EM −45 %) |
| Flash/Euro 05/2010 | USA, EZ, Kredit | – |
| Fukushima 03/2011 | – | Japan (−15 %) |
| Euro/US-Rating 08/2011 | EZ, Japan | USA, EM, Kredit, Banken; Bilanzsprung 12/2011 (Swaplinien) |
| Taper Tantrum 05–06/2013 | Japan | EM, Kredit |
| China 08/2015 | USA, Japan, EM, Banken | – |
| Brexit 06/2016 | EZ (−14 %) | – |
| Volmageddon 02/2018 | alle Reihen | – |
| Straffung 10–12/2018 | USA, Kredit, Banken | EZ, Japan (10/2018) |
| Repo 09/2019 | – | Bilanzsprung |
| **Corona 02–03/2020** | – | alle Reihen + Bilanzsprung (USA −31 %, Banken −41 %) |
| Ukraine 02–03/2022 | – | EZ (−20 %), Kredit, EM · Energieschock (+25 %) |
| Straffung 06/2022 | USA, EZ, Japan, Banken | Kredit |
| **Bankenstress 03/2023** | Banken (−14 %) | Bilanzsprung (+3,6 % in einer Woche) |
| **Yen-Carry 08/2024** | USA, Japan, Banken | – |
| Zoll-Schock 03–04/2025 | Banken (03/2025); EZ, Japan, EM, Kredit | USA (−12 %) |
| Iran-Krieg 03/2026 | EZ, EM · Energieschock (+24 %) | – |

**Lesart und Grenzen:**
- Der Zustand ist ein **Kursfakt, keine Ursache**. Auch die Straffungsphasen (2018, 2022) lösen aus.
- **Häufigkeit:** 0,6 (Japan) bis 1,0 (Kredit) Episoden je Jahr und Reihe; Krise seltener (USA 5-mal seit 1993).
- ⚠ **Die Krise endet, während die Krise läuft.** Weil σ mit der Lage wächst, endet der USA-Zustand am 19.12.2008, und bis 05/2010
  löst nichts mehr aus. Das Tief 03/2009 bleibt unerfasst; `XLF` gilt 10/2008 trotz −36 % nur als „Schock“. Das ist eine **Grenze**, keine
  Anlass für eine neue Schwelle nach dem Blick. Abhilfe ist nur eine **Fassung 2 mit Ursache** (etwa σ aus einem längeren, festen Fenster),
  und dafür gilt der Vermerk §6.4.
- ⚠ **Bilanzsprung** misst die ganze Fed-Bilanz, nicht die Notkredite. Er löste auch bei Beginn der QE-Käufe (12/2012) und beim
  Jahresultimo (31.12.2025) aus: 2 von 6 Auslösungen sind kein Stress. Fassung 2 wären die FRED-Teilreihen (Kredite, Swaps).
- ⚠ **Energieschock** löste auch nach Ölpreis-Tiefs als Erholungssprung aus: 5 von 11 (2009-01, dreimal 2015, 2020-05) sind kein
  Angebotsschock, zwei weitere unklar (2008-09, 2018-06). Echte Fälle: 2011-02 (Libyen), 2022-03, 2025-06, 2026-03.
- **Stand am Datenende (03.09.2026):** kein Zustand aktiv. Der KI-Ausverkauf im November liegt außerhalb der Daten.
- **Deine Frage aus §4.7** („ist der Energieschock 2026 ein ‚Schock‘?“): **ja**. Er ist Energieschock ab 05.03.2026 und Schock in EZ
  und EM; Krise war er nicht.

### 6.2 Liquiditätsflut — Definition (Vorgaben, widersprechbar)

**Regel:** Die Notenbank-Bilanz wächst über 52 Wochen um mindestens das **Doppelte des üblichen Tempos**: 2 × Median aller bisherigen
52-Wochen-Raten, kausal, und nur wenn dieser Median über null liegt. Das ist eine Konvention a priori: *„massiv“* heißt *doppelt so
schnell wie gewöhnlich*. Die Flut endet, sobald die Bedingung nicht mehr gilt. Einzelne Wochen an der Kante können an- und ausspringen;
angezeigt wird darum der Fakt *„+x % in 52 Wochen, Schwelle y %“*.

| Ebene | Reihe | Flut-Zeiten (bekannt ab, bis 30.11.2026) |
|---|---|---|
| **USA** | Fed-Bilanz `WALCL` | 08/2013–03/2014 (QE3) · **03/2020–05/2021** und **06/2021–03/2022** (Spitze +87 %) |
| **Eurozone** | EZB-Bilanz in EUR | 10/2011–10/2012 (LTRO) · 05/2015–09/2017 (PSPP) · **05/2020–09/2021** |
| **Japan** | BoJ-Bilanz in JPY | 12/2010–01/2012 in Stücken · **05/2013–02/2016** (Abenomics) |
| **Global** | G3 Fed+EZB+BoJ, **wechselkursneutral** | 09/2011–08/2012 · **04/2020–05/2021** (Spitze +50 %) |
| Begleitfakt | US-Geldmenge M2 (ab 1959) | **nur 06/2020–07/2021** (bekannt ab; Spitze +27 %), einmal in 67 Jahren |

⚠ **Grenzen:**
- Die Bilanzreihen beginnen 2008. Der Median ist darum ein Median der QE-Ära, und die Schwelle wandert. Die Flut 2008/09 ist nicht erfasst,
  weil die ersten 52 Wochen für den Median fehlen.
- Liegt der Median nahe null, wird schon ein mäßiges Wachstum zur „Flut“. Heute liegt die Fed-Schwelle bei nur 3,5 %; schon größere
  Reservekäufe würden sie überschreiten.
- **Uneinheitliche Basis:** M2 ab 1959, die Bilanzen ab 2008. Mit M2 ab 2008 käme 08–10/2021 dazu.
- BoE, SNB, PBoC und die Schwellenländer haben keine Reihe (§4.1).

**Zu deiner Sicht „QE 2020–21 als Auslöser für BTC-Top und Altseason“** (Anschauung, kein Befund, E-135 T1/T2):
- Die globale Flut endete im Mai 2021, die M2-Flut im Sommer 2021 (bekannt ab), nahe dem ersten BTC-Top 04/2021. Die Fed-Flut lief mit
  kurzer Lücke bis 03/2022, also über das zweite Top 11/2021 hinaus.
- **Gegenfälle:** Die Fed-Flut 2013/14 und die BoJ-Flut 05/2013–02/2016 decken auch den BTC-Bärenmarkt 2014–15 ab (−85 %). 2022–25 stieg
  BTC **ohne** Flut.
- Eine Flut fällt also mal mit einem Anstieg, mal mit einem Bärenmarkt zusammen. Das passt zu E-135: *„kein Makrokanal läuft den
  BTC-Wenden voraus“*, Geldausweitung ist *„keine Voraussetzung“*.

**Stand am Datenende:** keine Flut auf keiner Ebene. Die Bilanzen schrumpfen: G3 −3,5 %, EZB −4 %, BoJ −10 % über ein Jahr; Fed +2,5 % bei
einer Schwelle von 3,5 %.

### 6.3 Taxativ: welcher Treiber aus E-277 hat welchen Zustand?

| Treiber (E-277 Teil A) | Schock/Krise | Flut | Wenn nicht: Grund und Ort |
|---|---|---|---|
| Aktien je Region | ✔ USA, EZ, Japan, EM | – | GB, CH, China: Datenlücke → Bau |
| Kredit/Banken | ✔ nur USA (+ Bilanzsprung) | – | Europa/GB (Gilt 2022, CS 2023) nicht abbildbar → Bau |
| Notenbank-Bilanz | Bilanzsprung (Fed) | ✔ Fed, EZB, BoJ, G3 | BoE, SNB, PBoC → Bau |
| Geldmenge | – | ✔ M2 USA (Begleitfakt) | M2 übrige Regionen eingefroren (§4.1) → Bau |
| Energie | ✔ Energieschock (Öl) | – | Gas: gleiche Regel möglich → Fassung 2 |
| Dollar | – | – | **kein eigener Zustand**: Richtung und Kanal (§4.6); Flut ist wechselkursneutral. Ein Dollar-Sprung wäre Fassung 2 → K |
| Geopolitik, Zölle | – | – | **kein eigener Zustand**: Herkunft eines Schocks; die Ereignisspur liefert den Grund (GDELT, `ereignis`; §4.1) |
| Stablecoins | – | – | **offen**: Depeg (USDC 03/2023, 05/2022) braucht Preisreihen der Stablecoins; Mengenflut braucht längere Historie als ab 2020 → Bau/M |
| Edelmetalle, Rohstoffe | – | – | Gold ist eher Zuflucht als Schockquelle; als Fakt im Phasenbild (§4.5). Eigener Zustand → Fassung 2 |

### 6.4 Gemeinsam für beide Zustände

- **Stellung:**
  - Fakt der **Makrolage** (E-220 V1), je Region und global, im Phasenbild neben der Kryptophase (E-278).
  - Keine Begründung (Regel 4).
  - Ob ein Zustand Regeln wählt, sperrt oder gewichtet, entscheidet **F** (F-B, E-275).
- **Vermerk Parameter (wie E-278):** Werden Schock/Krise oder Flut in F/K **Bedingung einer Regel**, werden 3 σ, 5/20 Tage, 2 × Median,
  Leitreihen und alle Nachträge nach dem Blick zu Parametern. Dann gilt:
  - Auswahlregel vorab, Messung in P3, einmal Bestätigung auf der Prüfzeit (E-200).
  - Die Fälle 2023 und 2024 zählen dabei nicht als Bestätigung.

### 6.5 Was offen bleibt (mit Ort)

- **Bau / Daten am NB:**
  - Die Leitreihen sind **Yahoo-ETFs**. Yahoo ist ROT (E-204/E-205); `SPY` und andere stehen am NB seit 27.11. still.
  - Ob ROT auch für die **Desktop-Historie** gilt, auf der §6 rechnet, ist offen (§4.1, Widerspruch 3).
  - Ersatz über FRED: `SP500` (nur rund 10 Jahre, Rechte des Anbieters), `NIKKEI225`, `BAMLH0A0HYM2` (ICE, eingeschränkt) und `VIXCLS`.
    Die Bedingungen sind je Reihe zu prüfen, ebenso robots.txt vor jedem automatischen Abruf.
  - Für EZ, EM, GB, CH und China ist eine Quelle zu klären.
  - Notenbank-Bilanzen (EZB, BoJ) laufen am NB nicht. `WALCL` ab 2002 statt 2008 würde 2008/09 erfassen.
  - Zustände dauerhaft mit Datum speichern (wie E-278).
- **P3-Vorbedingung (Vorschlag, wie §4.8):** Datenlücken je Region.
- **F/K:**
  - Mail bei Schock/Krise ja oder nein („Jede Mail eine Handlung“; mit V31 Alarm-Mail Z-3 abgleichen).
  - Rolle beider Zustände in der Regelwahl.
- **M — was noch fehlt:**
  - Definition und Schwellen für **Straffung · neutral · Lockerung** (§3) und **Risk-on · Risk-off** (E-220).
  - **Zustand je Region** vergeben (§4.7).
  - **Wirkungsbild-Zahlen** aus dem Gedächtnis nachprüfen (§4.6).
  - **Empfindlichkeit je Asset** (§1).

## 7. Schritt 5 — Geldpolitik (Straffung · neutral · Lockerung) und Risikoappetit (Risk-on · Risk-off), Zustand je Region, 16.12.2026 → E-280

**Auftrag:** Nutzer 16.12. *„weiter mit Straffung/neutral/Lockerung und Risk-on/off“*.
- Die beiden Kennzeichnungen stammen aus E-220 (Makrolage) und gelten nach E-277 **je Notenbank bzw. Region und global**.
- Damit ist auch der offene Punkt aus §4.7 zu erledigen: den **Zustand je Region** vergeben.

**Rahmen wie §5/§6:**
- Beschreibung, keine Messung (E-216). Hart geschnitten am 30.11.2026; Commit vor der Anwendung ab 01.12.
- Werkzeug `Rechenkern_02_10/geldpolitik_risiko_beschreibung.py` (nur lesend), Ausgabe `geldpolitik_risiko_beschreibung.txt`.
- Unabhängig nachgerechnet; zwei Skriptfehler sind dabei behoben (Alter der Zinsbewegung, Rundung an der Schwelle).
- **Daten:** am 16.12. einmalig über die **FRED-API des Projekts** geholt (FRED GRÜN, §4.1; kostenfrei; Schlüssel wie im Betrieb).
  - Schreiber: `Rechenkern_02_10/hole_m7_fred.py`; Ablage `data/_ra/m7_fred.csv`.
  - Amtlich: Fed-Zielsatz, EZB-Einlagensatz.
  - **Rechte Dritter**, vor jedem Betriebseinsatz zu prüfen: OECD (Tagesgeld BoJ/SNB), Bank of England (SONIA), Cboe (VIX), Moody's
    (`BAA10Y`), IMF (PBoC-Diskontsatz).
  - Mitgeholt, aber nicht verwendet, weil sie früh enden: BoE Bank Rate (bis 2017), OECD-Notenbanksätze Japan/China (bis 2023).
- **Bestand zuerst gesucht — zwei Schemata gibt es schon:**
  - `agent/makro_lage.py` (Makro K1–K9, im Betrieb, Statusseite/Mails): **nur USA**, Rückenwind/Gegenwind in Dritteln eines
    5-J-Fensters. Eine Kennzeichnung der Geldpolitik je Notenbank fehlt dort. **Übernommen:** die Drittelung und K6/K9 als Begleitfakt.
  - `agent/kategorie_thesen.py:323` (Multiasset-Thesen, `aktien`/`hedge`/`kategorie_synthese`):
    *Risk-off = S&P/Nasdaq im Bärenmarkt oder VIX > 30; Risk-on = kein Bärenmarkt und VIX < 20*. Das ist **nur USA** und arbeitet mit
    absoluten VIX-Bändern.
    - **Abgrenzung:** Die neue Definition ist regional und für alle vier Regionen gleich gebaut.
    - ⚠ Damit gibt es **zwei Wahrheiten**. Beim Bau wird `kategorie_thesen` auf die M-Definition umgestellt oder ausdrücklich als
      Altbestand gekennzeichnet; vor dem Entfernen gibt es Rücksprache.
  - Übernommen ist außerdem die 200-Tage-Linie, ein bestehender Filter („Nasdaq/BTC 200 T“).

**⚠ Nach dem ersten Lauf geändert — offen ausgewiesen (Fassung 2, mit Ursache):**
- **Vor dem Lauf** stand: Zins = Nettoänderung über 12 Monate (≥ +0,25 Pp Straffung); BoE über den OECD-Monatswert; PBoC über den
  Diskontsatz.
- **Was der Lauf zeigte:** Am Datenende standen Fed und BoE auf „neutral“, obwohl beide gerade erhöht hatten (Fed 17.09.2026, BoE
  05.11.2026).
- **Ursache:** Die Nettoänderung hinkt bei einer **schnellen Umkehr** nach (Fed: Senkung 12/2025, Erhöhung 09/2026). An den Wenden
  12/2015, 03/2022 und 09/2024 hätte Fassung 1 dagegen rechtzeitig umgeschaltet.
- **Anlass war also die bekannte Lage.** Das ist In-Sample; es gilt die Spannung zu E-230 wie in §6.
- **Nach dem Blick gesetzt:**
  - Zinsrichtung als **jüngste Bewegung** mit den Werten 0,10 Pp, 91 Tage und 365 Tage;
  - BoE über **SONIA** (täglich); mit dem OECD-Monatswert und 2 Monaten Verzug hätte keine Fassung die Erhöhung vom 05.11. zeigen
    können;
  - PBoC gestrichen, weil die Reihe nicht taugt.
- **Zulässig nur, weil der Zustand ein Fakt ist, keine Regel.**
- **Eigenschaft von Fassung 2:** Schon **ein einzelner Gegenschritt** kippt den Zustand. Die BoE stand nach 27 Monaten Lockerung mit
  einer Erhöhung auf Straffung. Das ist gewollt (Richtung jetzt), aber ein Einzelschritt kann sich als Ausreißer erweisen.

### 7.1 Geldpolitik je Notenbank — Definition (Vorgaben, widersprechbar)

**Der Zustand richtet sich nach dem, was die Notenbank tut, nicht nach dem, was der Markt erwartet.** Der eingepreiste Zinspfad
(2-J-Rendite, K4) bleibt Begleitfakt.

| Teil | Regel | Begründung (nach dem Blick gesetzt, siehe oben) |
|---|---|---|
| **Zins** | Richtung der jüngsten Bewegung um mindestens 0,10 Pp binnen 91 Tagen. Sie gilt **ab dem Tag des Schritts höchstens 365 Tage**, sonst **neutral** | 0,10 Pp ist der kleinste übliche Schritt (BoJ 03/2024). 91 Tage glätten Monatsmittel. Nach einem Jahr ohne Schritt ist ein Zyklus vorbei |
| **Bilanz** | Wachstum über 52 Wochen: ≥ +5 % **Ausweitung**, ≤ −5 % **Abbau**, sonst flach. Nur Fed, EZB und BoJ (ab 2008) | Annahme: Bis etwa 5 % im Jahr wächst die Bilanz passiv mit dem Bargeld. Das ist nicht je Währung belegt |
| **Gesamt** | Zins und Bilanz gleichgerichtet, oder eine Seite neutral/flach: die gerichtete Seite. Beide neutral: **neutral**. Gegenläufig: **gemischt** (beide Teile werden gezeigt) | Bei Nullzins (2009–15) lockert die Bilanz. Gegenläufig heißt etwa: Senkung bei laufendem QT (2024–25) |
| **Global** | Zahl der Notenbanken je Zustand | keine eigene Schwelle (wie E-279) |

- **Flut ist eine eigene Kennzeichnung** (E-279) mit eigener, wandernder Schwelle. Sie ist **nicht** die Steigerung von „Ausweitung“:
  Heute liegt die Flutschwelle der Fed bei 3,5 %, also unter 5 %. Eine Flut kann darum bei „Bilanz flach“ vorliegen.
- **Angezeigt wird der Fakt:** *„Fed: Erhöhung am 17.09.2026 auf 4,00 %; Bilanz +2,5 % in 52 Wochen (Stand 21.10.)“*.

**Anschauung je Notenbank** (Phasen ab 60 Tagen):

| Notenbank | Zustände |
|---|---|
| **Fed** | Lockerung 09/2007–04/2015 (neutral 05/2012–02/2013; ab 2009 über die **Bilanz**, Zins bei null) · Straffung 12/2015–07/2019 · **gemischt** 08–10/2019 (Senkung bei noch schrumpfender Bilanz) · Lockerung 10/2019–03/2022 · **gemischt** 03–09/2022 (Erhöhung bei noch wachsender Bilanz) · Straffung 09/2022–09/2024 · **gemischt** 09/2024–12/2025 (Senkung bei QT) · Lockerung 12/2025–09/2026 · **Straffung seit 17.09.2026** |
| **EZB** | Lockerung 10/2008–2010 · Straffung 04–08/2011 · Lockerung 11/2011–02/2013 · Straffung 07/2013–06/2014 (**Bilanzabbau** durch LTRO-Rückzahlung, Zins unverändert) · Lockerung 01/2015–11/2018 · Lockerung 09/2019–07/2022 · Straffung 10/2022–06/2024 · gemischt bzw. Lockerung 2024–26 · **Straffung seit 17.06.2026** |
| **BoJ** | Straffung 09/2006–04/2008 · Lockerung über weite Strecken 2009–2021 (Bilanz) · überwiegend neutral 11/2021–09/2024 · **Straffung seit 10/2024**. Wegen des Verzugs kommt das spät; die erste Erhöhung 03/2024 bleibt mit 0,1 Pp im Monatsmittel unerfasst |
| **BoE** | Straffung 12/2021–07/2024 · Lockerung 08/2024–11/2026 · **Straffung seit 05.11.2026** |

⚠ **Grenzen:**
- **SNB ist nicht tauglich:** Das OECD-Tagesgeld rauscht um den Leitzins. 2011–2021 wechselt die Regel 31-mal zwischen Straffung und
  Lockerung, obwohl der Leitzins (−0,75 % ab 2015) unverändert war. Auch der Stand heute („Straffung“) ist Rauschen. Die Schweiz bleibt
  **Datenlücke** → Bau (SNB-Datenportal).
- **BoE vor 2018:** SONIA erzeugt bei Nullzins Fehlsignale (2011, 2014–15). Seit der SONIA-Reform 2018 folgt sie der Bank Rate eng.
- **BoJ 11/2022** steht nur über den Bilanzabbau (−5,3 %, knapp an der Schwelle) auf Straffung; der Zins wurde nicht bewegt.
- **PBoC:** Der Diskontsatz ist nicht das Steuerinstrument (das sind LPR und Mindestreserve), und die Reihe endet 06/2025. Im Betrieb
  läuft die LPR nur über Eastmoney (inoffiziell, §4.1). China bleibt **Datenlücke**.
- **Notenbanken der Schwellenländer** (Indien, Brasilien, Türkei u. a.; §4.6): keine Reihe geholt → Bau.
- **Bilanzen von BoE, SNB, PBoC:** keine Reihe → Bau.
- **Verzug:** Monatsreihen (BoJ, SNB) wechseln bis zu 3 Monate spät. Der Bilanzstand am 30.11. ist rund 6 Wochen alt (Fed 21.10., EZB
  16.10.).

**Anschauung global — alle vier rechenbaren Notenbanken (Fed, EZB, BoJ, BoE) zugleich, vollständig aus der Ausgabe:**

| Zustand | Zeiträume |
|---|---|
| **alle vier straffen** | Herbst 2000 (8 Stücke von 1–8 Tagen, BoE-Rauschen) · **09/2006–06/2007** (302 Tage) · 11/2022 (30 Tage, BoJ nur über die Bilanz) · **seit 05.11.2026** |
| **alle vier lockern** | 2001–02 (in Stücken) · **01–10/2009** · 02/2010 · 12/2011–04/2012 · **05/2020–03/2021** |

Das ist eine **Aufzählung, keine Folgerung**. Was danach kam, ist hier bewusst nicht ausgewertet: Bei 2–3 Fällen und Krisen in fast
jedem Jahr (E-279) wäre jeder Zusammenhang Zufall (Regel 4, E-216).

### 7.2 Risikoappetit je Region — Definition (Vorgaben, widersprechbar)

**Leitreihen wie E-279:** USA `SPY`, Eurozone `EZU`, Japan `EWJ`, Schwellenländer `EEM`.

| Zustand | Regel | Begründung |
|---|---|---|
| **Risk-on** | Kurs **über** dem 200-Tage-Schnitt **und** 20-T-Schwankung im **unteren** Drittel des eigenen 5-J-Fensters | Steigender Markt bei geringer Angst. Beide Teile müssen stimmen; das ergibt ohne weitere Schwelle eine neutrale Mitte |
| **Risk-off** | Kurs **unter** dem 200-Tage-Schnitt **und** Schwankung im **oberen** Drittel | Fallender Markt bei hoher Angst |
| neutral | alles andere | z. B. steigend, aber unruhig |
| **Global** | Zahl der Regionen in Risk-on bzw. Risk-off (von 4) | wie E-279 |

**Häufigkeit:** Risk-on 27–35 %, neutral 47–56 %, Risk-off 18–19 % der Tage je Region (Japan 17,6 %).

**Anschauung:**
- **USA, Risk-off-Strecken:** 2000–03 · 11/2007–07/2009 · 2010 · 08–12/2011 · 2015–16 · 10/2018–02/2019 · 02–06/2020 · 01–12/2022 (in 12
  Stücken) · 03–05/2025.
- **Alle vier Regionen zugleich in Risk-off** (vollständig, ab 5 Tagen):
  - 01–04/2008 · 06/2008–04/2009
  - 08–12/2011
  - 09–10/2015 · 01–03/2016
  - 10/2018–01/2019
  - 02–06/2020
  - 02–07/2022 · 10–11/2022
  - Die vier Regionen in **04/2025** waren nur kurz gleichzeitig (am 08.04. alle vier).
- **Nicht Risk-off:** Taper Tantrum 06/2013 und Bankenstress 03/2023 (alle neutral), Yen-Carry 08/2024 (nur Japan). Kurze Stürze
  zeigt der **Schock** (E-279), der Risikoappetit die **Lage über Wochen**; beide ergänzen sich.

**Taxativ — welcher Treiber des Risikoappetits ist wie abgebildet?**

| Treiber | Stellung |
|---|---|
| Aktien je Region | ✔ Regel (USA, EZ, Japan, EM). GB, CH, China: Lücke → Bau |
| Angst (implizite Schwankung) | VIX nur USA, Begleitfakt (K9). VSTOXX und Nikkei-VI sind nicht frei → Lücke |
| Kredit | `BAA10Y` nur USA, Begleitfakt (K6). Kredit außerhalb der USA: Lücke → Bau |
| Dollar, Yen, Gold als Fluchtwerte | **Begleitfakt** im Wirkungsbild (§4.6; K8 Dollar). Kein Teil der Regel, sonst würde der Kanal doppelt zählen → Fassung 2 |
| Krypto | **bewusst nicht**: Die Makrolage ist alles außer Krypto (E-220, Nutzer 28.11.); Krypto hat die Kryptophase (E-278) |

⚠ **Grenzen:**
- Die Schwankung ist **realisiert**, nicht implizit. Sie reagiert also nach dem Sturz, nicht davor.
- Alle Leitreihen sind USD-ETFs (Vermerk wie §6.1).
- Yahoo-Frage wie §6.5. Die Kursdaten enden am **03.09.2026**.

### 7.3 Zustand je Region — Stand am Datenende (erledigt den offenen Punkt aus §4.7)

| Region | Geldpolitik (30.11.) | Bilanz (Stand Okt.) | Schock/Krise (E-279) | Flut (E-279) | Risikoappetit (03.09.) |
|---|---|---|---|---|---|
| **USA** | **Straffung** (Erhöhung 17.09. auf 4,00 %; am 10.12. auf 4,25 %, nach dem Schnitt) | +2,5 %, flach | keiner | nein | Risk-on (+8,7 % zum 200-T-Schnitt, Schwankung 7. Perzentil) · **VIX am 30.11. im 76. Perzentil, oberes Drittel** |
| **Eurozone** | **Straffung** (06 und 09/2026, Einlagensatz 2,50 %) | −4 %, flach | keiner (Schock 03/2026 abgelaufen) | nein | Risk-on |
| **Japan** | **Straffung** (seit 10/2024; Tagesgeld 1,04 %, bekannt am 30.11.; Oktoberwert 1,23 % erst ab 01.12.) | −10 %, **Abbau** | keiner | nein | neutral |
| **Großbritannien** | **Straffung** (05.11.2026) | Lücke → Bau | Lücke | Lücke | Lücke |
| **Schweiz** | Lücke (Reihe untauglich) | Lücke | Lücke | Lücke | Lücke |
| **China** | Lücke (PBoC) | Lücke | Lücke | Lücke | Lücke |
| **Schwellenländer** | Lücke (Notenbanken nicht geholt) → Bau | Lücke | keiner (`EEM`) | Lücke | neutral |
| **Global** | **alle 4 rechenbaren Notenbanken straffen** (SNB, PBoC, Schwellenländer nicht rechenbar; PBoC lockert laut §4.6) | G3 −3,5 % | keiner | nein | 2 Risk-on, 0 Risk-off (Stand 03.09.) |

**Lesart (Fakt, keine Begründung):**
- Am Datenende straffen alle vier rechenbaren Notenbanken, bei schrumpfender Liquidität (G3 −3,5 %).
- Der Risikoappetit stand bis September auf Risk-on. Für Ende November ist er **nicht feststellbar**, weil die Kursdaten fehlen. Der VIX
  im oberen Drittel und M §4 (KI-Ausverkauf, S&P −19,8 % bis 20.11.) weisen auf Unruhe hin. Belegt ist der Zustand erst mit Kursdaten
  über September hinaus (Bau, §6.5).
- Zu deiner Lageangabe (*„Zinsen Fed wurden erhöht und weitere sind möglich, der Aktienmarkt bricht gerade ein“*):
  - Der **Geldpolitik-Teil deckt sich** (Fed Straffung, am 10.12. die nächste Erhöhung).
  - Der **Aktien-Teil** ist mit den vorhandenen Kursdaten nicht abbildbar (Stand 03.09.: Risk-on).

### 7.4 Stellung und offen (mit Ort)

- **Stellung:**
  - Fakten der Makrolage (E-220 V1), keine Begründung (Regel 4).
  - Ob sie Regeln wählen, sperren oder gewichten, entscheidet **F** (F-B, E-275).
  - **Vermerk Parameter** wie E-278/E-279: Als Bedingung einer Regel werden 0,10 Pp, 91/365 Tage, ±5 %, 200 Tage und die Drittel
    zu Parametern (Auswahlregel vorab, P3, Bestätigung auf der Prüfzeit). Der Fall Fed/BoE 2026 zählt dabei nicht als Bestätigung.
- **Bau / Daten:**
  - Leitzinsen am NB über FRED; ECBDFR liegt im Betrieb schon in `api/macro.py`.
  - Zustände dauerhaft speichern.
  - Kursdaten der Leitreihen nach Yahoo-ROT (§6.5).
  - Amtliche Leitzinsen für SNB, PBoC (LPR) und die Schwellenländer sowie die BoE-Bank-Rate; Bilanzen von BoE, SNB und PBoC.
  - Leitreihen für GB, CH und China.
  - `kategorie_thesen` angleichen oder als Altbestand kennzeichnen (Rücksprache).
- **M — was jetzt noch fehlt (vollständig aus §1, §3, §4.6–4.8, §6.5):**
  1. **Wirkungsbild-Zahlen** aus dem Gedächtnis nachprüfen (§4.6). Dazu gehören: Brexit nicht recherchiert, ETF als eigene Klasse,
     Altcoins nur 2018 und 2021.
  2. **Empfindlichkeit je Asset** (§1; Bausteine K29/K40/K42, E-135 T4).
  3. **Leerstellen der Abdeckungsmatrix** (§4.7):
     - Kredit/Banken außerhalb der USA und China;
     - Fiskal GB/CH/Schwellenländer;
     - Konjunktur Japan/Schwellenländer;
     - Treasury-Finanzierung/QRA;
     - Immobilien;
     - aus §1.3: Repo/SOFR, Fed-Funds-Futures, Yen-Carry.
  4. **Stablecoins** (Depeg, Mengenflut; §6.3) → Bau/M.
  5. **Termine je Region** und der Vorschlag *„Datenlücke als P3-Vorbedingung“* (§4.8).
  6. **Yahoo-ROT für die Desktop-Historie** klären (§4.1, §6.5).
  - Punkte 1–2 sind inhaltlich, 3–6 sind Daten bzw. Bau. Danach ist M bereit für **F**.

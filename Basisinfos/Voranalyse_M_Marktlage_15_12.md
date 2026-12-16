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

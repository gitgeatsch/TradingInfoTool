"""SQLite Verwaltung: Verbindung, automatische Initialisierung, CRUD."""
from __future__ import annotations

import json
import logging
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path

logger = logging.getLogger(__name__)

from database.models import (
    HebelPosition,
    HebelSignal,
    HebelTrigger,
    Holding,
    KategorieSyntheseErgebnis,
    MacroSnapshot,
    MakroAnalogErgebnis,
    MakroHistorieMonat,
    MarktscanCandidate,
    OhlcPoint,
    OpenInterestSnapshot,
    PriceHistoryPoint,
    PriceSnapshot,
    Signal,
    These,
    TheseAenderungsvorschlag,
)

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "tradinginfotool.db"

# Selektiver Desktop<->Notebook-Sync (2026-07-17, siehe Memory
# reference_usb_sync_workflow.md) - NUR fuer die manuellen Einstandspreis-
# Overrides in holdings.avg_buy_price_manual_eur, NICHT fuer die gesamte DB.
# Grund: das Notebook laeuft 24/7 und erzeugt laufend selbst Produktivdaten
# (signals/hebel_*/price_history/macro_snapshot/...) - eine volle DB-Kopie
# wuerde das jedes Mal ueberschreiben. Diese kleine JSON-Datei wird bei jeder
# manuellen Einstandspreis-Aenderung automatisch neu geschrieben (siehe
# set_holding_avg_buy_price_manual()) und bei jedem App-Start automatisch
# wieder eingelesen (siehe init_db()) - reines Copy-Merge via USB-Stick reicht,
# kein manueller Zwischenschritt noetig. NICHT in Git (siehe .gitignore),
# gleiche Sensitivitaet wie Assets.xlsx (echte Portfolio-Zahlen).
HOLDINGS_MANUAL_OVERRIDES_PATH = DB_PATH.parent / "holdings_manual_overrides.json"

_SCHEMA = """
CREATE TABLE IF NOT EXISTS holdings (
    symbol          TEXT PRIMARY KEY,
    quantity        REAL NOT NULL DEFAULT 0,
    updated_at      TEXT NOT NULL,
    source          TEXT NOT NULL DEFAULT 'import'
);

CREATE TABLE IF NOT EXISTS price_cache (
    symbol          TEXT NOT NULL,
    coingecko_id    TEXT,
    price_usd       REAL,
    price_eur       REAL,
    market_cap_usd  REAL,
    volume_24h_usd  REAL,
    change_24h_pct  REAL,
    fetched_at      TEXT NOT NULL,
    quelle          TEXT,
    PRIMARY KEY (symbol, fetched_at)
);

CREATE TABLE IF NOT EXISTS meta (
    key             TEXT PRIMARY KEY,
    value           TEXT
);

CREATE TABLE IF NOT EXISTS price_history (
    coingecko_id    TEXT NOT NULL,
    date            TEXT NOT NULL,
    price_usd       REAL,
    price_eur       REAL,
    fetched_at      TEXT NOT NULL,
    PRIMARY KEY (coingecko_id, date)
);

CREATE TABLE IF NOT EXISTS price_history_ohlc (
    symbol          TEXT NOT NULL,
    currency        TEXT NOT NULL,
    date            TEXT NOT NULL,
    open            REAL NOT NULL,
    high            REAL NOT NULL,
    low             REAL NOT NULL,
    close           REAL NOT NULL,
    volume          REAL NOT NULL,
    fetched_at      TEXT NOT NULL,
    -- Herkunft der Zeile (2026-08-06). 'gemessen' = echter Kursabruf,
    -- 'rekonstruiert' = aus einer Referenzreihe abgeleitet, weil fuer dieses
    -- Instrument keine Historie abrufbar ist (siehe agent/rekonstruktion.py).
    -- Rekonstruierte Reihen tragen Roll- und Gebuehrendrift und taugen nur fuer
    -- kurze Horizonte - ohne diese Spalte waere das nicht unterscheidbar, und
    -- genau solche stillen Naeherungen haben in diesem Projekt schon mehrfach
    -- falsche Kennzahlen erzeugt.
    quelle          TEXT NOT NULL DEFAULT 'gemessen',
    PRIMARY KEY (symbol, currency, date)
);

CREATE TABLE IF NOT EXISTS macro_snapshot (
    date                TEXT PRIMARY KEY,
    btc_dominance_pct   REAL,
    fear_greed_value    INTEGER,
    fear_greed_label    TEXT,
    fetched_at          TEXT NOT NULL
);
-- FRED/PBoC-Spalten (fed_funds_rate etc.) werden per ALTER TABLE in
-- _migrate_macro_snapshot_columns() nachgezogen, nicht hier - macro_snapshot
-- existiert bereits in bestehenden Installationen, CREATE TABLE IF NOT EXISTS greift
-- dort nicht mehr (siehe init_db()).

CREATE TABLE IF NOT EXISTS signals (
    id                          INTEGER PRIMARY KEY AUTOINCREMENT,
    symbol                      TEXT NOT NULL,
    created_at                  TEXT NOT NULL,
    pipeline_version            TEXT NOT NULL DEFAULT '1',
    action                      TEXT NOT NULL,
    confidence_pct              REAL,
    short_reasoning             TEXT,
    long_reasoning_technisch    TEXT,
    long_reasoning_fundamental  TEXT,
    long_reasoning_makro        TEXT,
    position_size_usd           REAL,
    position_size_eur           REAL,
    position_size_note          TEXT,
    entry_usd                   REAL,
    entry_eur                   REAL,
    stop_loss_usd                REAL,
    stop_loss_eur                REAL,
    take_profit_usd              REAL,
    take_profit_eur              REAL,
    holding_duration              TEXT,
    holding_duration_reason       TEXT,
    key_risks_text                 TEXT,
    regime                          TEXT,
    regime_source                   TEXT,
    forecast_bull_text              TEXT,
    forecast_bull_prob_pct          REAL,
    forecast_base_text              TEXT,
    forecast_base_prob_pct          REAL,
    forecast_bear_text              TEXT,
    forecast_bear_prob_pct          REAL,
    tauschen_target_symbol           TEXT,
    gate_passed                       INTEGER NOT NULL,
    gate_reason                       TEXT,
    risk_veto                          INTEGER NOT NULL DEFAULT 0,
    risk_veto_reason                   TEXT,
    facts_json                          TEXT NOT NULL,
    groq_raw_response                   TEXT,
    groq_model                          TEXT,
    umgesetzt                            INTEGER,
    umgesetzt_am                          TEXT,
    umgesetzt_menge                        REAL,
    umgesetzt_preis_usd                     REAL
);
CREATE INDEX IF NOT EXISTS idx_signals_symbol_created ON signals(symbol, created_at);

CREATE TABLE IF NOT EXISTS asset_dca_settings (
    symbol          TEXT PRIMARY KEY,
    dca_erlaubt     INTEGER NOT NULL
);

-- Hebel-Pruefung-Toggle (2026-07-18, Budget/Asset-Optimierung) - analog
-- asset_dca_settings: per Asset umschaltbar, ob agent/krypto/hebel_screening.py
-- dieses Symbol ueberhaupt fuer neue Hebel-Trigger screent (OI-Abruf,
-- Trendfolge-/Kontra-Scoring, LLM-Call). Default true (kein Verhaltenswechsel
-- ohne explizites Abschalten durch den Nutzer), siehe get_hebel_pruefung_erlaubt().
CREATE TABLE IF NOT EXISTS asset_hebel_settings (
    symbol                  TEXT PRIMARY KEY,
    hebel_pruefung_erlaubt  INTEGER NOT NULL
);

-- P18b (14.10.2026, Plan_Asset_Lebenszyklus G-Z8): Watchlist-ERGAENZUNG am Geraet. Die Grundliste steht versioniert in
-- Basisinfos/config.yaml; was am NB dazukommt oder geaendert wird (GUI, Marktscan, Screener, Hebel-Importer), steht HIER -
-- so aendert kein Schreibweg mehr die versionierte Datei, und kein Pull scheitert an einer lokalen Aenderung (K-WL-1).
-- `eintrag` = JSON nur mit den Feldern, die die Ergaenzung setzt; `entfernt` = 1 blendet ein Symbol der Grundliste aus.
-- config.get_watchlist() fuehrt beides zusammen (config.watchlist_eintraege()).
CREATE TABLE IF NOT EXISTS watchlist_ergaenzung (
    symbol        TEXT PRIMARY KEY,
    eintrag       TEXT,
    entfernt      INTEGER NOT NULL DEFAULT 0,
    herkunft      TEXT,
    angelegt_am   TEXT NOT NULL,
    geaendert_am  TEXT NOT NULL
);

-- Bitpanda-Gelistet-Override (2026-07-20, Nutzer-Fund: CEBS/EXH3/ISOC/VVMX/
-- X136/OD7C/OD7H/OD7L/OD7N/DBPK/3QSS werden vom /v3/assets-Endpunkt (api/
-- bitpanda.py) nicht gefunden, sind laut zwei echten Bitpanda-Screenshots
-- (S&P 500 2X Inverse=DBPK, iShares Agribusiness=ISOC) aber tatsaechlich
-- gehalten und aktiv handelbar - der Endpunkt ist fuer Bitpandas "Bitpanda
-- Stocks"-Fractional-ETF/ETC-Produktlinie offenbar keine vollstaendige
-- Quelle. Analog asset_hebel_settings: per Asset umschaltbar, ob der Live-
-- Check uebersteuert und IMMER als gelistet behandelt werden soll. Default
-- (keine Zeile): kein Override, Live-Check gilt wie bisher - siehe
-- get_bitpanda_gelistet_override().
CREATE TABLE IF NOT EXISTS asset_bitpanda_override (
    symbol                      TEXT PRIMARY KEY,
    bitpanda_gelistet_override  INTEGER NOT NULL
);

-- Groq-Erschoepfungs-Sperre, DB-persistent (2026-07-20) - ersetzt die
-- urspruengliche In-Memory-Variante in agent/krypto/budget_allocator.py
-- (dortiger Kommentar: "ein Neustart ist selten, das ist bewusst
-- akzeptabel"). Echter Notebook-Befund widerlegte das: in der aktiven
-- Entwicklungsphase (haeufige Pulls) startete die App ~8x/Tag neu, wodurch
-- die In-Memory-Sperre bei jedem Neustart zurückgesetzt wurde und Groq
-- wiederholt binnen Minuten erneut in dieselben 429-Fehlschlaege lief.
-- Einzeilige Tabelle (id=1 erzwungen) - haelt nur den aktuellen Tag,
-- siehe get/record-Funktionen fuer die Tageswechsel-Logik.
CREATE TABLE IF NOT EXISTS groq_exhaustion_status (
    id            INTEGER PRIMARY KEY CHECK (id = 1),
    datum         TEXT NOT NULL,
    fehlschlaege  INTEGER NOT NULL,
    erschoepft    INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS marktscan_candidates (
    id                          INTEGER PRIMARY KEY AUTOINCREMENT,
    coingecko_id                TEXT NOT NULL,
    symbol                      TEXT NOT NULL,
    name                        TEXT NOT NULL,
    discovered_at                TEXT NOT NULL,
    discovery_source              TEXT NOT NULL,
    scan_run_id                    TEXT NOT NULL,
    filter_a_bestanden              INTEGER NOT NULL,
    tier                             TEXT,
    market_cap_usd                   REAL,
    volume_24h_usd                    REAL,
    vol_marktkap_ratio                 REAL,
    alter_tage_geschaetzt               INTEGER,
    alter_tage_quelle                    TEXT,
    filter_a_begruendung                  TEXT,
    bitpanda_gelistet                      INTEGER,
    price_usd                              REAL,
    price_eur                               REAL,
    change_24h_pct                           REAL,
    score_technik                             REAL,
    score_fundamental                          REAL,
    score_momentum                              REAL,
    score_kontext_makro                          REAL,
    signale_technik_json                          TEXT,
    signale_fundamental_json                       TEXT,
    signale_momentum_json                           TEXT,
    signale_kontext_json                             TEXT,
    score_gesamt                                      REAL,
    gewichte_json                                      TEXT,
    regime_bei_scan                                     TEXT,
    einstufung                                           TEXT,
    einstufung_begruendung                                TEXT,
    small_cap_budget_hinweis                               TEXT,
    groq_kurzbegruendung                                    TEXT,
    groq_langbegruendung_json                                TEXT,
    groq_generiert_am                                         TEXT,
    status                                                     TEXT NOT NULL DEFAULT 'neu',
    status_geaendert_am                                         TEXT,
    UNIQUE(coingecko_id, scan_run_id)
);
CREATE INDEX IF NOT EXISTS idx_marktscan_status ON marktscan_candidates(status, discovered_at);

CREATE TABLE IF NOT EXISTS open_interest_snapshot (
    symbol              TEXT NOT NULL,
    exchange            TEXT NOT NULL,
    open_interest       REAL,
    open_interest_usd   REAL,
    funding_rate        REAL,
    long_account_pct    REAL,
    fetched_at          TEXT NOT NULL,
    PRIMARY KEY (symbol, exchange, fetched_at)
);
CREATE INDEX IF NOT EXISTS idx_oi_snapshot_symbol_fetched ON open_interest_snapshot(symbol, exchange, fetched_at);

CREATE TABLE IF NOT EXISTS externe_reihe (
    quelle      TEXT NOT NULL,
    schluessel  TEXT NOT NULL,
    datum       TEXT NOT NULL,
    wert        REAL NOT NULL,
    geholt_am   TEXT NOT NULL,
    PRIMARY KEY (quelle, schluessel, datum)
);
CREATE INDEX IF NOT EXISTS idx_externe_reihe ON externe_reihe(quelle, schluessel, datum);

CREATE TABLE IF NOT EXISTS hebel_triggers (
    id                          INTEGER PRIMARY KEY AUTOINCREMENT,
    symbol                      TEXT NOT NULL,
    richtung                    TEXT NOT NULL,
    screened_at                 TEXT NOT NULL,
    screening_run_id            TEXT NOT NULL,
    trigger_zweig               TEXT,
    score_gesamt                REAL,
    score_details_json          TEXT,
    oi_change_pct_lookback      REAL,
    kursaenderung_pct_lookback  REAL,
    funding_rate_aktuell        REAL,
    long_konten_anteil_prozent  REAL,
    ist_kandidat                INTEGER NOT NULL DEFAULT 0,
    status                      TEXT NOT NULL DEFAULT 'neu',
    status_geaendert_am         TEXT,
    -- trigger_zweig gehoert zum UNIQUE-Schluessel: Trendfolge UND Kontra koennen
    -- unabhaengig voneinander dieselbe Richtung fuer dasselbe Symbol vorschlagen
    -- (z.B. beide SHORT, aus unterschiedlichen Gruenden) - live gefunden 2026-07-14
    -- beim Test gegen die komplette Watchlist, siehe docs/hebel_positionsformel.md.
    UNIQUE(symbol, richtung, trigger_zweig, screening_run_id)
);
CREATE INDEX IF NOT EXISTS idx_hebel_triggers_kandidat ON hebel_triggers(ist_kandidat, screened_at);

CREATE TABLE IF NOT EXISTS hebel_positions (
    id                                  INTEGER PRIMARY KEY AUTOINCREMENT,
    symbol                              TEXT NOT NULL,
    richtung                            TEXT NOT NULL DEFAULT 'LONG',
    status                              TEXT NOT NULL DEFAULT 'offen',
    eroeffnet_am                        TEXT NOT NULL,
    geschlossen_am                      TEXT,
    hebel_effektiv                      REAL,
    positionswert_eur                   REAL,
    kreditbetrag_eur                    REAL,
    eigenkapital_eur                    REAL,
    positionsmenge                      REAL,
    letzte_transaktion_unix_timestamp   INTEGER NOT NULL,
    liquidationspreis_geschaetzt_eur    REAL,
    liquidationspreis_berechnet_am      TEXT,
    quelle_tags_json                    TEXT,
    UNIQUE(symbol, eroeffnet_am)
);
CREATE INDEX IF NOT EXISTS idx_hebel_positions_status ON hebel_positions(status, symbol);

CREATE TABLE IF NOT EXISTS hebel_signals (
    id                            INTEGER PRIMARY KEY AUTOINCREMENT,
    symbol                        TEXT NOT NULL,
    created_at                    TEXT NOT NULL,
    pipeline_version              TEXT NOT NULL DEFAULT '1',
    richtung                      TEXT NOT NULL,
    action                        TEXT NOT NULL,
    hebel_vorschlag                REAL,
    hebel_final                    REAL,
    hebel_korrektur_hinweis         TEXT,
    trade_thesis_typ                 TEXT,
    hebel_trigger_id                  INTEGER,
    trigger_zweig                      TEXT,
    trigger_score                       REAL,
    confidence_pct                       REAL,
    short_reasoning                      TEXT,
    long_reasoning_technisch              TEXT,
    long_reasoning_fundamental              TEXT,
    long_reasoning_makro                     TEXT,
    entry_usd_von                             REAL,
    entry_usd_bis                              REAL,
    entry_eur_von                               REAL,
    entry_eur_bis                                REAL,
    stop_loss_usd_von                             REAL,
    stop_loss_usd_bis                              REAL,
    stop_loss_eur_von                               REAL,
    stop_loss_eur_bis                                REAL,
    take_profit_usd_von                               REAL,
    take_profit_usd_bis                                REAL,
    take_profit_eur_von                                 REAL,
    take_profit_eur_bis                                  REAL,
    halte_kriterium_bucket                                TEXT,
    halte_kriterium_ziel_preis_usd                         REAL,
    halte_kriterium_ziel_preis_eur                          REAL,
    halte_kriterium_ziel_datum                               TEXT,
    halte_kriterium_bedingung_text                            TEXT,
    halte_kriterium_reasoning                                  TEXT,
    top_grund_1_kategorie                                       TEXT,
    top_grund_1_text                                             TEXT,
    top_grund_2_kategorie                                         TEXT,
    top_grund_2_text                                               TEXT,
    top_grund_3_kategorie                                           TEXT,
    top_grund_3_text                                                 TEXT,
    top_grund_4_kategorie                                             TEXT,
    top_grund_4_text                                                   TEXT,
    top_grund_5_kategorie                                               TEXT,
    top_grund_5_text                                                     TEXT,
    key_risks_text                                                       TEXT,
    regime                                                                TEXT,
    regime_source                                                         TEXT,
    forecast_bull_text                                                     TEXT,
    forecast_bull_prob_pct                                                  REAL,
    forecast_base_text                                                       TEXT,
    forecast_base_prob_pct                                                    REAL,
    forecast_bear_text                                                         TEXT,
    forecast_bear_prob_pct                                                      REAL,
    liquidationspreis_geschaetzt_usd                                             REAL,
    eigenkapitalbedarf_usd                                                        REAL,
    hebel_senkung_eigenkapital_nachschuss_eur                                      REAL,
    ausfuehrbarkeit_hinweis                                                        TEXT,
    gate_passed                                                                    INTEGER NOT NULL,
    gate_reason                                                                    TEXT,
    risk_veto                                                                      INTEGER NOT NULL DEFAULT 0,
    risk_veto_reason                                                               TEXT,
    facts_json                                                                     TEXT NOT NULL,
    groq_raw_response                                                              TEXT,
    llm_model                                                                      TEXT
);
CREATE INDEX IF NOT EXISTS idx_hebel_signals_symbol_created ON hebel_signals(symbol, created_at);

-- API-Gesundheits-Status (2026-07-15) - passive Erfolg/Fehler-Aufzeichnung je
-- externer Quelle, siehe database/api_health.py::track_api_health().
CREATE TABLE IF NOT EXISTS api_health_status (
    source              TEXT PRIMARY KEY,
    last_success_at     TEXT,
    last_error_at       TEXT,
    last_error_type     TEXT,
    last_error_message  TEXT
);

-- API-Call-Kontingent-Tracking (2026-07-31, echte CoinGecko-80%-Warnmail
-- ausgeloest) - Monats-Zaehler je externer Quelle mit einem Call-Kontingent
-- (aktuell nur CoinGecko: 10.000 Calls/Monat, mit ODER ohne API-Key, siehe
-- api/coingecko.py-Modul-Docstring). monat als "YYYY-MM" (UTC-Kalendermonat
-- als Naeherung fuer CoinGecko's tatsaechlichen Abrechnungszyklus, der uns
-- nicht bekannt ist). Bewusst getrennt von api_health_status (dort ein
-- Zustand je Quelle, hier ein Zaehler je Quelle+Monat).
CREATE TABLE IF NOT EXISTS api_call_kontingent (
    source  TEXT NOT NULL,
    monat   TEXT NOT NULL,
    anzahl  INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (source, monat)
);

-- Tages-Granularitaet (2026-08-01, Nutzer-Nachfrage nach ungewoehnlich hohem
-- CoinGecko-Verbrauch): der Monats-Zaehler oben allein macht es unmoeglich,
-- im Nachhinein zu sagen "an welchem Tag stieg der Verbrauch tatsaechlich".
-- Rein additiv, gleiche Schreibstelle (increment_api_call_counter()) - kein
-- separater Zaehl-Pfad, kein zusaetzliches Fehlerrisiko.
CREATE TABLE IF NOT EXISTS api_call_kontingent_taeglich (
    source  TEXT NOT NULL,
    tag     TEXT NOT NULL,
    anzahl  INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (source, tag)
);

-- Verhindert wiederholte Warnmails fuer dieselbe Schwelle im selben Monat.
-- Bewusst DB-persistiert statt In-Memory-Cooldown (Muster bei anderen
-- Warnmails im Projekt, z.B. _last_cash_veto_email_sent) - ein In-Memory-
-- Zeitstempel ginge bei jedem Neustart verloren und wuerde angesichts der
-- beobachteten Neustart-Haeufigkeit (siehe Memory
-- project_bug_runde_31_07_notebook_export) zu Duplikat-Mails fuehren.
CREATE TABLE IF NOT EXISTS api_call_kontingent_warnung_gesendet (
    source           TEXT NOT NULL,
    monat            TEXT NOT NULL,
    schwelle_prozent INTEGER NOT NULL,
    gesendet_am      TEXT NOT NULL,
    PRIMARY KEY (source, monat, schwelle_prozent)
);

-- Historischer Makro-Konstellationsvergleich (2026-07-18, siehe Memory
-- project_konfidenz_kalibrierung_regelwerk.md / makro_analog.py) - monatliche
-- Zeitreihe mehrerer Makro-Faktoren + gecachtes Vergleichsergebnis.
CREATE TABLE IF NOT EXISTS makro_historie_monat (
    monat                   TEXT PRIMARY KEY,
    dxy_proxy                REAL,
    fed_funds_rate            REAL,
    rendite_10y                REAL,
    cpi_yoy_prozent              REAL,
    oel_wti                       REAL,
    spx_close                      REAL,
    spx_trend_deviation_std         REAL,
    btc_close                        REAL
);

CREATE TABLE IF NOT EXISTS makro_analog_ergebnis (
    berechnet_am    TEXT PRIMARY KEY,
    ergebnis_json   TEXT NOT NULL
);

-- Kategorie-Schwerpunkt-Thesen (2026-07-19, Release 2 der Kategorie-
-- Taxonomie) - siehe database/models.py::These fuer die volle Begruendung.
-- Bewusst append-artig ueber status statt Loeschen: 'erledigt'/'verworfen'
-- bleiben als Historie erhalten (die-Nutzer-Sorge/Begruendung von damals
-- ist spaeter noch nachvollziehbar, analog signals/hebel_signals).
CREATE TABLE IF NOT EXISTS thesen (
    id                  INTEGER PRIMARY KEY AUTOINCREMENT,
    hauptgruppe         TEXT NOT NULL,
    unterkategorie      TEXT,
    richtung            TEXT NOT NULL,
    staerke             INTEGER,
    begruendung         TEXT NOT NULL,
    pruef_mechanismus   TEXT,
    gesetzt_am          TEXT NOT NULL,
    review_am           TEXT,
    status              TEXT NOT NULL DEFAULT 'aktiv',
    quelle              TEXT NOT NULL DEFAULT 'manuell'
);
CREATE INDEX IF NOT EXISTS idx_thesen_status ON thesen(status);
CREATE INDEX IF NOT EXISTS idx_thesen_hauptgruppe ON thesen(hauptgruppe, unterkategorie);

-- Persistenz-Tracker fuer #333 (KI-Vorschlaege-Job, Fall A + Fall B - siehe
-- database/models.py::TheseAenderungsvorschlag). Fall A (these_id NULL):
-- neue These-Kandidatur ohne bestehende aktive These (hauptgruppe/
-- unterkategorie gesetzt). Fall B (these_id gesetzt): Aenderungsaufforderung
-- gegen eine bestehende aktive These - eigene Tabelle statt direkter
-- Veraenderung von thesen.richtung, die These bleibt autoritative Nutzer-
-- Entscheidung, bis der Nutzer selbst reagiert.
CREATE TABLE IF NOT EXISTS these_aenderungsvorschlaege (
    id                      INTEGER PRIMARY KEY AUTOINCREMENT,
    mechanismus_typ         TEXT NOT NULL,
    vorgeschlagene_richtung TEXT NOT NULL,
    begruendung             TEXT NOT NULL,
    beobachtung_seit        TEXT NOT NULL,
    these_id                INTEGER REFERENCES thesen(id),
    hauptgruppe             TEXT,
    unterkategorie          TEXT,
    datenstand              TEXT,
    erkannt_am              TEXT,
    status                  TEXT NOT NULL DEFAULT 'beobachtung',
    entschieden_am          TEXT
);
CREATE INDEX IF NOT EXISTS idx_these_aenderungsvorschlaege_these_id ON these_aenderungsvorschlaege(these_id);
CREATE INDEX IF NOT EXISTS idx_these_aenderungsvorschlaege_status ON these_aenderungsvorschlaege(status);
CREATE INDEX IF NOT EXISTS idx_these_aenderungsvorschlaege_kategorie ON these_aenderungsvorschlaege(hauptgruppe, unterkategorie);

-- #333 Schicht 2 (2026-07-25) - gecachtes taegliches LLM-Synthese-Ergebnis
-- ueber ALLE Kategorien hinweg, siehe database/models.py::
-- KategorieSyntheseErgebnis. Gleiches Cache-Prinzip wie makro_analog_ergebnis.
CREATE TABLE IF NOT EXISTS kategorie_synthese_ergebnis (
    erstellt_am               TEXT PRIMARY KEY,
    kategorie_ergebnisse_json TEXT NOT NULL,
    llm_model                 TEXT NOT NULL
);

-- OI-Abdeckungs-Status (2026-07-19, echter Notebook-Fund: KAS/KAIA/FLOKI/
-- TURBO/CANTON scheiterten wiederholt bei ALLEN drei Boersen) - anders als
-- api_health_status (ein Zustand je EXTERNE QUELLE) hier ein Zustand je
-- SYMBOL, weil die Frage "hat DIESES Symbol strukturell keine OI-Daten"
-- unabhaengig von der einzelnen Boerse beantwortet werden soll (alle drei
-- muessten gleichzeitig fehlschlagen, damit ein Lauf als Fehlschlag zaehlt,
-- siehe agent/krypto/hebel_screening.py::fetch_and_store_oi_snapshot()).
CREATE TABLE IF NOT EXISTS oi_abdeckung_status (
    symbol                      TEXT PRIMARY KEY,
    konsekutive_fehlschlaege    INTEGER NOT NULL DEFAULT 0,
    letzter_erfolg_at           TEXT,
    zuletzt_gemeldet_at         TEXT
);

-- Portfolio-Wert je Tag (2026-08-04, Task #612). Voraussetzung fuer Z-3/RM-7
-- (Drawdown-Notbremse), die laut Regelwerksmanual seit jeher als "OFFEN -
-- fehlt noch eine Portfolio-Wert-Historie" gefuehrt wird, und fuer die
-- Drawdown-Anzeige in U-1.
--
-- WARUM eine eigene Tabelle: `holdings` ist eine ZUSTANDStabelle (symbol als
-- PRIMARY KEY), jeder Bitpanda-Sync ueberschreibt sie. Der Verlauf ging
-- bisher jedes Mal verloren.
--
-- `quelle` unterscheidet, wie ein Tageswert entstanden ist:
--   'rekonstruiert' - rueckwirkend aus Bestaenden x Kurshistorie berechnet
--   'laufend'       - vom taeglichen Job zum jeweiligen Zeitpunkt geschrieben
-- Das ist kein Schoenheitsfehler, sondern noetig: rekonstruierte Werte nehmen
-- die Bestaende eines Stichtags fuer die ganze Zeitreihe an und sind damit
-- ungenauer als laufend erfasste. Wer auf der Historie rechnet, muss den
-- Unterschied sehen koennen.
--
-- `symbole_ohne_kurs` haelt fest, wieviele gehaltene Symbole an diesem Tag
-- KEINEN Kurs hatten - ohne diese Zahl sieht ein zu niedriger Portfoliowert
-- aus wie ein Kursrueckgang statt wie eine Datenluecke. Genau der stille
-- Falschwert, den P-10 verbietet.
-- `index_wert` ist die Groesse, auf der Z-3 rechnet - NICHT `wert_eur`. Ein
-- Zukauf hebt den Wert, ist aber kein Gewinn; der Index laesst
-- Mengenaenderungen heraus (siehe agent/portfolio_historie.py).
--
-- `mengen_json` haelt den Bestand des Tages fest. Ohne ihn liesse sich der
-- Index am naechsten Tag nicht fortschreiben: die Tagesrendite braucht die
-- Mengen des VORTAGS, und die stehen nach dem naechsten Bitpanda-Sync nicht
-- mehr in `holdings` (Zustandstabelle, wird ueberschrieben). Klein genug -
-- rund 33 Symbole je Tag.
CREATE TABLE IF NOT EXISTS portfolio_wert_historie (
    datum               TEXT PRIMARY KEY,
    wert_eur            REAL NOT NULL,
    cash_eur            REAL NOT NULL DEFAULT 0,
    symbole_gesamt      INTEGER NOT NULL DEFAULT 0,
    symbole_ohne_kurs   INTEGER NOT NULL DEFAULT 0,
    quelle              TEXT NOT NULL,
    berechnet_am        TEXT NOT NULL,
    index_wert          REAL,
    mengen_json         TEXT
);
"""


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


# Wie lange ein Schreiber auf eine belegte Datenbank wartet, bevor er aufgibt.
#
# SQLites Vorgabe sind FUENF Sekunden, und die reichen hier nicht. Belegt seit
# dem 31.07.: "database is locked" bei `hebel_screening`, 24 s nach einem
# Neustart. Die Antwort war damals, die Job-Starts zu staffeln - das behebt den
# Zusammenstoss beim Start, nicht den im Betrieb. Seit dem Schnitt schreiben
# die Rollen-Kette, das Backward-Tracking, der Preis-Refresh und die
# Z.ai-Faeden auf dieselbe Datei, waehrend die Fernsteuerung alle fuenf
# Sekunden liest.
#
# DREISSIG SEKUNDEN SIND KEIN RATEN: der laengste gemessene Schreibvorgang ist
# der OHLC-Refresh mit rund 20 s. Wer laenger wartet, wartet auf etwas, das
# haengt - und dann ist der Fehler die richtige Antwort.
_SPERRE_WARTEN_SEKUNDEN = 30.0

# Ob der WAL-Modus schon gesetzt wurde. Er ist eine EIGENSCHAFT DER DATEI und
# bleibt bestehen; ihn bei jeder Verbindung erneut zu setzen waere ein
# ueberfluessiger Schreibzugriff je Aufruf.
_WAL_GESETZT = False


def get_connection() -> sqlite3.Connection:
    """Eine Schreibverbindung auf die Produktionsdatenbank.

    ZWEI EINSTELLUNGEN GEGEN "database is locked" (14.08.2026):

    `busy_timeout` laesst einen Schreiber WARTEN statt sofort zu scheitern.
    Ohne ihn gilt SQLites Vorgabe von fuenf Sekunden.

    `journal_mode=WAL` trennt Leser und Schreiber: im Vorgabemodus sperrt ein
    Schreibvorgang die ganze Datei, auch fuer Leser. Bei uns liest die
    Fernsteuerung alle fuenf Sekunden, waehrend die Kette schreibt - das ist
    genau die Konstellation, fuer die WAL gebaut ist.

    WARUM DAS SICHER IST. Ein Dateikopie-Backup waere unter WAL heikel (die
    juengsten Aenderungen stehen in `-wal`, nicht in der Hauptdatei). Der
    Export benutzt aber `conn.backup()`, die Online-Backup-API von SQLite -
    die kennt WAL und liefert eine in sich stimmige Kopie. Nachgesehen, bevor
    umgestellt wurde.

    FAIL-SOFT: schlaegt eine der Einstellungen fehl (aeltere SQLite, Datei auf
    einem Netzlaufwerk - dort kann WAL nicht arbeiten), laeuft die Verbindung
    unveraendert weiter. Eine Datenbank, die sich wegen einer
    Geschwindigkeitseinstellung nicht oeffnen laesst, waere der schlechtere
    Tausch."""
    global _WAL_GESETZT

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, timeout=_SPERRE_WARTEN_SEKUNDEN)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute(f"PRAGMA busy_timeout = {int(_SPERRE_WARTEN_SEKUNDEN * 1000)}")
        if not _WAL_GESETZT:
            conn.execute("PRAGMA journal_mode = WAL")
            _WAL_GESETZT = True
    except sqlite3.Error:
        pass
    return conn


_MACRO_SNAPSHOT_NEW_COLUMNS = (
    "fed_funds_rate", "m2_geldmenge", "cpi_headline", "cpi_core", "ezb_einlagensatz",
    "ezb_hauptrefinanzierung", "ezb_spitzenrefinanzierung", "ism_ersatz_philly_fed",
    "boj_tagesgeldsatz", "bok_diskontsatz", "pboc_lpr_1y", "pboc_lpr_5y",
    "m2_eurozone", "m2_china", "m2_japan",
    # Boden-Zielzone (AZ-4 Baustein 2, 2026-07-12) - siehe database/models.py::
    # MacroSnapshot fuer die Feld-Dokumentation. Gleiche generische Migration wie
    # oben, kein eigener Funktionsblock noetig.
    "btc_boden_zielzone_von", "btc_boden_zielzone_bis",
    "eth_boden_zielzone_von", "eth_boden_zielzone_bis",
    "equities_sp500_drawdown_pct", "equities_nasdaq_drawdown_pct",
    "eth_regression_predicted_price", "eth_regression_residual_std",
    # Regime-GLAETTUNG (2026-08-06) - dieselbe reine Persistierungs-Erweiterung
    # wie 2026-07-17: bereits berechnet, bisher nirgends gespeichert. Ohne sie
    # zeigt die Uebersichtsseite weiter nur das harte Label ("baer"), waehrend
    # die Mindestkonfidenz laengst am STETIGEN Score haengt - die Anzeige
    # beschreibt dann ein Verfahren, das so nicht mehr laeuft.
    "regime_score_stetig", "regime_min_konfidenz_stetig", "btc_abstand_ema50_prozent",
    # Regime-Status-Anzeige (2026-07-17) - siehe database/models.py::MacroSnapshot
    # fuer die Feld-Dokumentation. zyklus_risiko ist REAL, der Rest TEXT (siehe
    # _MACRO_SNAPSHOT_TEXT_COLUMNS unten).
    "zyklus_risiko", "zyklus_risiko_begruendung", "liquiditaets_regime",
    "liquiditaets_regime_begruendung", "btc_trend_label", "regime_reason",
    # VIX-Fruehindikator (2026-07-18) - siehe database/models.py::MacroSnapshot
    # fuer die Feld-Dokumentation.
    "vix_wert",
    # Dollar-Index (DXY, 2026-07-28) - siehe database/models.py::MacroSnapshot
    # fuer die Feld-Dokumentation.
    "dollar_index_wert", "dollar_index_trend",
)

# Erste TEXT-Spalten in dieser bisher rein numerischen Migrationsliste (siehe
# _migrate_macro_snapshot_columns()) - explizit als Ausnahme markiert, statt
# alle neuen Spalten pauschal als REAL zu deklarieren (SQLite wuerde Text zwar
# trotzdem speichern, aber mit irrefuehrender Spaltenaffinitaet).
_MACRO_SNAPSHOT_TEXT_COLUMNS = {
    "zyklus_risiko_begruendung", "liquiditaets_regime",
    "liquiditaets_regime_begruendung", "btc_trend_label", "regime_reason",
    "dollar_index_trend",
}


def _migrate_macro_snapshot_columns(conn: sqlite3.Connection) -> None:
    """Leichtgewichtige Migration: macro_snapshot existierte bereits vor den
    FRED/PBoC-Spalten (Phase 3, 2026-07-08 Folge-Slice) - CREATE TABLE IF NOT EXISTS
    greift bei bereits existierenden Tabellen nicht, daher ALTER TABLE nachziehen.
    Alle neuen Spalten sind nullable, daher unkritisch fuer Bestandsdaten."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(macro_snapshot)")}
    for column in _MACRO_SNAPSHOT_NEW_COLUMNS:
        if column not in existing:
            sql_type = "TEXT" if column in _MACRO_SNAPSHOT_TEXT_COLUMNS else "REAL"
            conn.execute(f"ALTER TABLE macro_snapshot ADD COLUMN {column} {sql_type}")
    conn.commit()


_MARKTSCAN_OUTCOME_NEW_COLUMNS = {
    # DEFAULT haelt bestehende UND neue Zeilen konsistent mit dem Python-Dataclass-
    # Default ("nicht_anwendbar") - ohne DEFAULT waeren neue Zeilen NULL (upsert_
    # marktscan_candidate() schreibt outcome_status nicht mit, siehe Kommentar unten),
    # was get_marktscan_kandidaten_fuer_messstart()s IS NULL-Fallback zwar abfaengt,
    # aber unnoetig zwei gueltige "leer"-Werte nebeneinander erzeugen wuerde.
    "outcome_status": "TEXT DEFAULT 'nicht_anwendbar'",
    "outcome_gestartet_am": "TEXT",
    "outcome_geprueft_am": "TEXT",
    "outcome_return_pct": "REAL",
    "mindestziel_usd": "REAL",
    "mindestziel_zeitraum_tage_geschaetzt": "REAL",
}


def _migrate_marktscan_candidates_columns(conn: sqlite3.Connection) -> None:
    """Wie _migrate_macro_snapshot_columns(): marktscan_candidates existierte bereits
    vor der bitpanda_gelistet-Spalte (2026-07-09, Nutzer-Wunsch Handelsboersen-Check)."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(marktscan_candidates)")}
    if "bitpanda_gelistet" not in existing:
        conn.execute("ALTER TABLE marktscan_candidates ADD COLUMN bitpanda_gelistet INTEGER")
    if "llm_model" not in existing:
        # 2026-07-14: fehlte bisher als einzige der drei Signal-erzeugenden
        # Tabellen (signals.groq_model/hebel_signals.llm_model existieren schon)
        # - noetig fuer einen echten, providerspezifischen Tages-Zaehler ueber
        # alle 3 Budget-Allocator-Tiers (siehe count_real_llm_calls_today_by_provider()).
        conn.execute("ALTER TABLE marktscan_candidates ADD COLUMN llm_model TEXT")
    # Erfolgsmessung (2026-07-30, siehe agent/krypto/marktscan_backward_tracking.py) -
    # bewusst NICHT Teil von _MARKTSCAN_COLUMNS/upsert_marktscan_candidate(): jede
    # Wiederentdeckung eines Coins legt eine NEUE Zeile an (UNIQUE(coingecko_id,
    # scan_run_id)), ein Upsert-Overwrite wuerde eine laufende Messung nie treffen -
    # diese Felder werden ausschliesslich ueber dedizierte update_marktscan_outcome_*()
    # Funktionen auf einer bestehenden Zeile gesetzt.
    for column, sql_type in _MARKTSCAN_OUTCOME_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE marktscan_candidates ADD COLUMN {column} {sql_type}")
    conn.commit()


_SIGNAL_UMSETZUNG_NEW_COLUMNS = {
    "umgesetzt": "INTEGER", "umgesetzt_am": "TEXT", "umgesetzt_menge": "REAL",
    "umgesetzt_preis_usd": "REAL",
}


def _migrate_signal_umsetzung_columns(conn: sqlite3.Connection) -> None:
    """Wie _migrate_macro_snapshot_columns(): signals existierte bereits vor den
    Umsetzungs-Rueckmeldung-Spalten (2026-07-09, Nutzer-Idee vom 2026-07-07)."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_UMSETZUNG_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_SIGNAL_RANGE_KRITERIUM_NEW_COLUMNS = {
    "entry_usd_von": "REAL", "entry_usd_bis": "REAL",
    "entry_eur_von": "REAL", "entry_eur_bis": "REAL",
    "stop_loss_usd_von": "REAL", "stop_loss_usd_bis": "REAL",
    "stop_loss_eur_von": "REAL", "stop_loss_eur_bis": "REAL",
    "take_profit_usd_von": "REAL", "take_profit_usd_bis": "REAL",
    "take_profit_eur_von": "REAL", "take_profit_eur_bis": "REAL",
    "top_grund_1_kategorie": "TEXT", "top_grund_1_text": "TEXT",
    "top_grund_2_kategorie": "TEXT", "top_grund_2_text": "TEXT",
    "top_grund_3_kategorie": "TEXT", "top_grund_3_text": "TEXT",
    "top_grund_4_kategorie": "TEXT", "top_grund_4_text": "TEXT",
    "top_grund_5_kategorie": "TEXT", "top_grund_5_text": "TEXT",
    "halte_kriterium_bucket": "TEXT",
    "halte_kriterium_ziel_preis_usd": "REAL",
    "halte_kriterium_ziel_preis_eur": "REAL",
    "halte_kriterium_ziel_datum": "TEXT",
    "halte_kriterium_bedingung_text": "TEXT",
    "halte_kriterium_reasoning": "TEXT",
}


def _migrate_signal_range_kriterium_columns(conn: sqlite3.Connection) -> None:
    """Wie _migrate_signal_umsetzung_columns(): signals existierte bereits vor den
    Entry/Stop/Take-Kurszonen- und Halte-Kriterium-Spalten (2026-07-10, Nutzer-Wunsch
    von/bis-Ranges statt Einzelwerte + strukturiertes Halte-Kriterium)."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_RANGE_KRITERIUM_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_SIGNAL_OUTCOME_NEW_COLUMNS = {
    "outcome_status": "TEXT",
    "outcome_geprueft_am": "TEXT",
    "outcome_entschieden_am": "TEXT",
    "outcome_realisiertes_crv": "REAL",
    "outcome_datenquelle": "TEXT",
}


_SIGNAL_INSTRUMENT_COLUMN = {"instrument": "TEXT"}


def _migrate_signal_instrument(conn: sqlite3.Connection) -> None:
    """⚠️⚠️ DIE SPALTE, DIE DAS ZELLENMODELL BRAUCHT (31.08.2026).

    DAS PROBLEM. `signals` kennt `strategie`, aber kein `instrument`.
    Bekommt BTC am selben Tag ein Spot- und ein Hebel-Signal, sind sie in
    der Datenbank nicht unterscheidbar: `hebel` ist der FAKTOR aus der
    Rechnung, und ein Hebel-Signal mit Faktor 1,0 saehe aus wie Spot.

    ⚠️ DER ALTBESTAND IST WAHRHEITSGEMAESS AUF 'spot' ZU SETZEN, nicht
    auf NULL. Seit S6b (22.08.2026) gibt `assetklassen.INSTRUMENTE_JE_GRUPPE`
    fuer Krypto nur `("spot",)` - jedes Signal der Rollen-Kette IST ein
    Spot-Signal. Es als "unbekannt" zu fuehren waere eine Luecke, wo keine
    ist, und jede spaetere Auswertung muesste raten.

    ⚠️ AUSGENOMMEN BLEIBT DIE ABSICHERUNG. `hedge` laeuft mit
    `instrument='absicherung'` - sie als Spot zu fuehren waere falsch.
    Die Zuordnung kommt aus `assetklassen.INSTRUMENTE_JE_GRUPPE`, nicht
    aus einer zweiten Liste hier (dieselbe Regel wie bei `laeufe()`).

    ⚠️ NUR DIE ROLLEN-KETTE. Altsignale mit `quelle_kette IS NULL` stammen
    aus der alten Kette mit anderem Vokabular; sie zu etikettieren hiesse,
    ihnen eine Eigenschaft zuzuschreiben, die sie nie hatten.

    Idempotent: laeuft bei jedem Start, aendert nach dem ersten Mal nichts.

    ⚠️ SEIT H-5 (11.09.2026) SCHREIBT DIE KETTE DAS INSTRUMENT SELBST -
    "hebel" fuer ein Hebelgeschaeft aus r(q) oder SHORT
    (`signal_abbildung.felder_aus_entscheidung`). Vorher blieb die Spalte
    beim Schreiben leer und wurde hier mit dem Instrument der GRUPPE
    gefuellt - ein Hebelsignal hiess damit "spot". Diese Migration fasst nur
    LEERE Zeilen an und ueberschreibt ein geschriebenes "hebel" nicht.
    """
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    if not existing:
        return                       # keine Tabelle - nichts zu migrieren
    if "instrument" not in existing:
        conn.execute("ALTER TABLE signals ADD COLUMN instrument TEXT")
    # ⚠️ OHNE `quelle_kette` KEINE ZUORDNUNG (31.08., von der Suite gefunden).
    #
    # Die erste Fassung fragte `WHERE quelle_kette='rollen'` ohne zu pruefen,
    # ob es die Spalte gibt - und brach mit OperationalError ab. Eine
    # Migration, die beim Start laeuft, darf an einer aelteren Tabelle nicht
    # scheitern; sie wuerde den ganzen Start mitnehmen.
    #
    # Ohne `quelle_kette` laesst sich die alte von der neuen Kette nicht
    # trennen - dann wird NICHTS etikettiert. Das ist die vorsichtige
    # Richtung: lieber keine Angabe als eine falsche.
    if "quelle_kette" not in existing:
        conn.commit()
        return
    # Nachziehen: alles ohne Etikett bekommt das seiner Gruppe.
    try:
        from agent import assetklassen as _AK
        je_symbol = {}
        for gruppe, symbole in (_AK.gruppiere() or {}).items():
            inst = (_AK.INSTRUMENTE_JE_GRUPPE.get(gruppe) or ("spot",))[0]
            for s in symbole:
                je_symbol[str(s).upper()] = inst
    except Exception:                                        # noqa: BLE001
        je_symbol = {}
    offen = list(conn.execute(
        "SELECT id, symbol FROM signals WHERE quelle_kette='rollen' "
        "AND (instrument IS NULL OR instrument='')"))
    for zeile in offen:
        sym = str(zeile["symbol"] if not isinstance(zeile, tuple)
                  else zeile[1]).upper()
        kennung = zeile["id"] if not isinstance(zeile, tuple) else zeile[0]
        conn.execute("UPDATE signals SET instrument=? WHERE id=?",
                     (je_symbol.get(sym, "spot"), kennung))
    conn.commit()


def _migrate_signal_outcome_columns(conn: sqlite3.Connection) -> None:
    """Wie _migrate_signal_range_kriterium_columns(): signals existierte bereits vor
    dem Backward-Tracking (2026-07-10, Selbstverifikations-Vision Schritt 2 - siehe
    agent/krypto/backward_tracking.py)."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_OUTCOME_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_HEBEL_SIGNAL_OUTCOME_NEW_COLUMNS = {
    "outcome_status": "TEXT",
    "outcome_geprueft_am": "TEXT",
    "outcome_entschieden_am": "TEXT",
    "outcome_realisiertes_crv": "REAL",
    "outcome_datenquelle": "TEXT",
}


def _migrate_hebel_signal_outcome_columns(conn: sqlite3.Connection) -> None:
    """Wie _migrate_signal_outcome_columns(), aber fuer hebel_signals (2026-07-15,
    Hebel-Backward-Tracking - siehe agent/krypto/hebel_backward_tracking.py).
    hebel_signals existierte bereits vor diesen Spalten (seit Hebel-Phase 4)."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _HEBEL_SIGNAL_OUTCOME_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_SIGNAL_MINDESTZIEL_NEW_COLUMNS = {
    "outcome_max_realisiertes_crv": "REAL",
    "outcome_mindestziel_erreicht_am": "TEXT",
    # mindestziel_usd/mindestziel_zeitraum_tage_geschaetzt (2026-07-27, Nachtrag
    # nach Nutzer-Rueckfrage): anders als die beiden Felder oben (erst NACHTRAEGLICH
    # per Backward-Tracking befuellt) stehen diese beiden SOFORT bei Signal-
    # Erstellung fest - rein arithmetisch aus Entry/Stop-Loss (wie die bestehende
    # Take-Profit-Zone), siehe agent/krypto/backward_tracking.py::mindestziel_preis()/
    # schaetze_mindestziel_zeitraum_tage(). In derselben Migration belassen (beide
    # additiv, gleiche Tabelle, kein Grund fuer eine weitere Migrationsfunktion).
    "mindestziel_usd": "REAL",
    # mindestziel_eur (2026-07-27, gleicher Tag, Nachtrag nach Nutzer-Fund am
    # NEAR-Signal-Review): fehlte bei der Ersteinfuehrung oben, obwohl Entry/
    # Stop-Loss/Take-Profit/Halte-Kriterium laengst deterministisch in EUR
    # abgeleitet werden (agent/krypto/pipeline.py::eur_aus_usd()). Additiv in
    # derselben Migration ergaenzt, kein Grund fuer eine weitere Funktion.
    "mindestziel_eur": "REAL",
    "mindestziel_zeitraum_tage_geschaetzt": "REAL",
}


def _migrate_signal_mindestziel_columns(conn: sqlite3.Connection) -> None:
    """Unabhaengiges Mindestziel / MFE-Tracking (2026-07-27, siehe agent/krypto/
    backward_tracking.py Modul-Docstring "Erweiterung") - additive Migration wie
    _migrate_signal_outcome_columns()."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_MINDESTZIEL_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_HEBEL_SIGNAL_MINDESTZIEL_NEW_COLUMNS = {
    "outcome_max_realisiertes_crv": "REAL",
    "outcome_mindestziel_erreicht_am": "TEXT",
    "mindestziel_usd": "REAL",
    "mindestziel_eur": "REAL",
    "mindestziel_zeitraum_tage_geschaetzt": "REAL",
}


def _migrate_hebel_signal_mindestziel_columns(conn: sqlite3.Connection) -> None:
    """Wie _migrate_signal_mindestziel_columns(), aber fuer hebel_signals."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _HEBEL_SIGNAL_MINDESTZIEL_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


# Veto-Schatten-Tracking (2026-07-28, Nutzer-Fund: veto'te ERÖFFNEN/KAUFEN/
# VERKAUFEN-Vorschlaege - z.B. Nur-Long-Deckel, CRV-Veto, Bitpanda/Cash-Veto,
# Regime-Mindestkonfidenz - werden auf action=HALTEN zurueckgestuft und sind
# seither STRUKTURELL unsichtbar fuer jede Performance-Auswertung
# (compute_provider_performance()/compute_zai_richtung_performance() filtern
# auf outcome_status IN (_RESOLVED_OUTCOMES), HALTEN-Zeilen bekommen nie einen
# solchen Status - siehe check_signal_outcome()/check_hebel_signal_outcome()s
# _TRACKABLE_ACTIONS-Gate). Bewusst KOMPLETT GETRENNTE Spalten (Option B,
# Nutzer-Entscheidung nach Diskussion) statt Wiederverwendung der outcome_*-
# Felder mit einem Filter-Flag - eine vergessene Filterstelle wuerde sonst
# hypothetische (nie ausgefuehrte) Trades still mit echten Ergebnissen
# vermischen. `outcome_datenquelle` bewusst NICHT gespiegelt (verifiziert:
# wird im gesamten Code nirgends tatsaechlich gesetzt, keine tote Spalte
# duplizieren). mindestziel_usd/mindestziel_eur/mindestziel_zeitraum_tage_
# geschaetzt brauchen ebenfalls keine Schatten-Kopie - die werden bereits rein
# arithmetisch aus Entry/Stop-Loss abgeleitet, unabhaengig vom Veto.
_SIGNAL_VETO_SHADOW_NEW_COLUMNS = {
    "veto_outcome_status": "TEXT",
    "veto_outcome_geprueft_am": "TEXT",
    "veto_outcome_entschieden_am": "TEXT",
    "veto_outcome_realisiertes_crv": "REAL",
    "veto_outcome_max_realisiertes_crv": "REAL",
    "veto_outcome_mindestziel_erreicht_am": "TEXT",
}


def _migrate_signal_veto_shadow_columns(conn: sqlite3.Connection) -> None:
    """Additive Migration wie _migrate_signal_mindestziel_columns() - siehe
    _SIGNAL_VETO_SHADOW_NEW_COLUMNS-Docstring fuer die volle Begruendung."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_VETO_SHADOW_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_HEBEL_SIGNAL_VETO_SHADOW_NEW_COLUMNS = {
    "veto_outcome_status": "TEXT",
    "veto_outcome_geprueft_am": "TEXT",
    "veto_outcome_entschieden_am": "TEXT",
    "veto_outcome_realisiertes_crv": "REAL",
    "veto_outcome_max_realisiertes_crv": "REAL",
    "veto_outcome_mindestziel_erreicht_am": "TEXT",
}


def _migrate_hebel_signal_veto_shadow_columns(conn: sqlite3.Connection) -> None:
    """Wie _migrate_signal_veto_shadow_columns(), aber fuer hebel_signals."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _HEBEL_SIGNAL_VETO_SHADOW_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


# Selbst-gewaehltes-HALTEN-Schatten-Tracking (2026-07-31, Nutzer-Fund: 49 von
# 51 Hebel-Signalen an einem Tag reines, selbst gewaehltes HALTEN ohne jede
# Nachverfolgbarkeit). Ergaenzt das Veto-Schatten-Tracking oben um den
# Gegenfall: das LLM entscheidet sich OHNE Gate/Veto von sich aus gegen einen
# Trade. `ist_reines_llm_halten` (siehe Signal/HebelSignal-Docstring) wird
# bereits bei der Generierung deterministisch berechnet (risk_gate.py::
# post_check()/hebel_risk_gate.py::post_check_hebel()), NICHT nachtraeglich
# aus action/risk_veto abgeleitet - schliesst so sowohl Gate-Veto-HALTEN als
# auch (bei Hebel) Kontrathese-uebersetztes HALTEN korrekt aus. Die
# selbst_halten_outcome_*-Spalten sind eine eigenstaendige Kopie von
# veto_outcome_* (Option B, gleiche Begruendung wie oben) statt Wieder-
# verwendung derselben Spalten - eine vergessene Filterstelle wuerde sonst
# zwei strukturell unterschiedliche Fragen ("war das Gate richtig?" vs. "war
# die eigene LLM-Zurueckhaltung richtig?") vermischen.
#
# original_action (2026-07-31 Nachtrag, Kontrapruefung nach dem obigen
# Feature - echter Fund): siehe database/models.py::HebelSignal.
# original_action-Docstring - macht _hat_hebel_veto_schatten_these() moeglich,
# ein bereits vor dem Veto selbst gewaehltes HALTEN auszuschliessen.
_SIGNAL_LLM_HALTEN_NEW_COLUMNS = {"ist_reines_llm_halten": "INTEGER", "original_action": "TEXT"}


def _migrate_signal_llm_halten_column(conn: sqlite3.Connection) -> None:
    """Additive Migration fuer das ist_reines_llm_halten-Flag auf signals."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_LLM_HALTEN_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


# Re-Evaluierung-faellig-Flag (2026-08-01, Spot-Verkaufs-Luecke Schritt 4,
# siehe database/models.py::Signal.war_re_evaluierung_faellig-Docstring) -
# eigene, kleine Migration statt Wiederverwendung der Migration oben, weil
# beide Features unabhaengig voneinander entstanden sind (keine Kopplung).
_SIGNAL_RE_EVALUIERUNG_FAELLIG_NEW_COLUMNS = {"war_re_evaluierung_faellig": "INTEGER"}


def _migrate_signal_re_evaluierung_faellig_column(conn: sqlite3.Connection) -> None:
    """Additive Migration fuer das war_re_evaluierung_faellig-Flag auf signals."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_RE_EVALUIERUNG_FAELLIG_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


# Mailversand je Signal (16.09.2026, Befund 2.455-mail-verloren, Nutzerentscheidung
# 1a/F5): `zugestellt` oder `nicht_zugestellt`, NULL = kein Versand versucht
# (probe, unterdrueckt, Mail aus). Am 16.09. 06:51 ging eine REDUZIEREN-Mail
# verloren, und nichts im System wusste davon.
_SIGNAL_MAIL_VERSAND_NEW_COLUMNS = {"mail_versand": "TEXT", "mail_versand_am": "TEXT"}


def _migrate_signal_mail_versand(conn: sqlite3.Connection) -> None:
    """Additiv und wiederholbar."""
    existing = {row["name"] if isinstance(row, sqlite3.Row) else row[1]
                for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_MAIL_VERSAND_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


def set_signal_mail_versand(conn: sqlite3.Connection, signal_id, zugestellt) -> None:
    """Vermerk am Signal. `zugestellt` None heisst: unbekannt (z.B. ein
    Versandweg ohne Rueckgabewert) - dann wird NICHTS geschrieben, statt
    ,zugestellt' zu behaupten."""
    if signal_id is None or zugestellt is None:
        return
    _migrate_signal_mail_versand(conn)
    conn.execute("UPDATE signals SET mail_versand = ?, mail_versand_am = ? WHERE id = ?",
                 ("zugestellt" if zugestellt else "nicht_zugestellt", _now_iso(), signal_id))
    conn.commit()


_HEBEL_SIGNAL_LLM_HALTEN_NEW_COLUMNS = {"ist_reines_llm_halten": "INTEGER", "original_action": "TEXT"}


def _migrate_hebel_signal_llm_halten_column(conn: sqlite3.Connection) -> None:
    """Wie _migrate_signal_llm_halten_column(), aber fuer hebel_signals."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _HEBEL_SIGNAL_LLM_HALTEN_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


# E1 (22.08.2026, Umbauplan 128). Additiv und idempotent wie jede Migration
# hier - fuer `signals` UND `hebel_signals`, damit keine der beiden Familien
# still ohne die Angabe bleibt.
_SIGNAL_EINSTIEG_NEW_COLUMNS = {"einstieg_erreicht": "INTEGER"}


def _migrate_signal_einstieg_columns(conn: sqlite3.Connection) -> None:
    """Die Spalte, die sagt, ob der Trade ueberhaupt zustande kam."""
    for tabelle in ("signals", "hebel_signals"):
        try:
            vorhanden = {r["name"] for r in
                         conn.execute(f"PRAGMA table_info({tabelle})")}
        except sqlite3.Error:
            continue
        if not vorhanden:
            continue
        for spalte, typ in _SIGNAL_EINSTIEG_NEW_COLUMNS.items():
            if spalte not in vorhanden:
                conn.execute(
                    f"ALTER TABLE {tabelle} ADD COLUMN {spalte} {typ}")
    conn.commit()


# ---------------------------------------------------------------------------
# ⚠️ EINMALIGE NACHOEFFNUNG (S6c-Nachtrag, 22.08.2026)
#
# WAS SCHIEFGING. Bis S6c kannte `_TRACKABLE_ACTIONS` das Wort `REDUZIEREN`
# nicht. `check_signal_outcome()` stieg deshalb in der ersten Zeile aus und
# legte den Endzustand `nicht_anwendbar` ab - fuer 55 von 57 Signalen.
#
# ⚠️ UND MEINE ANNAHME IN KAPITEL 135 WAR FALSCH. Dort steht, die Zeilen
# bekaemen ihr Ergebnis "beim naechsten Lauf nachtraeglich". Das tun sie
# NICHT: `aktualisiere_signal_ergebnisse()` holt nur Zeilen mit
# `outcome_status IS NULL OR = 'offen'`. `nicht_anwendbar` ist ein
# ENDZUSTAND - einmal gesetzt, nie wieder angefasst. Nachgemessen am Export
# vom 22.08. um 21:11: 11 von 12 REDUZIEREN-Zeilen mit Zonen standen
# unveraendert auf `nicht_anwendbar`, obwohl der Fix laengst lief.
#
# DIE REGEL DAHINTER: wer einen Filter erweitert, oeffnet damit KEINE Zeile,
# die der alte Filter bereits endgueltig abgelegt hat.
#
# WAS HIER PASSIERT. Genau die Zeilen werden auf NULL zurueckgesetzt, die der
# alte Wortschatz ausgeschlossen hat: Aktion REDUZIEREN, Zustand
# `nicht_anwendbar` UND beide Zonen vorhanden. Ohne Zonen bliebe das Ergebnis
# dasselbe - dort waere ein Ruecksetzen nur Unruhe.
#
# ⚠️ EINMALIG, MIT MARKE IN `meta`. Ohne sie oeffnete jeder Start die Zeilen
# erneut, die die Auswertung zu Recht wieder auf `nicht_anwendbar` setzt -
# eine Schleife, die nie zur Ruhe kommt.
_NACHOEFFNUNG_MARKE = "reduzieren_nachgeoeffnet_am"


def _migrate_reduzieren_nachoeffnen(conn: sqlite3.Connection) -> int:
    """Zeilen freigeben, die der alte Wortschatz faelschlich abgelegt hat."""
    try:
        schon = conn.execute(
            "SELECT value FROM meta WHERE key = ?",
            (_NACHOEFFNUNG_MARKE,)).fetchone()
    except sqlite3.Error:
        return 0
    if schon is not None:
        return 0
    try:
        cur = conn.execute(
            "UPDATE signals SET outcome_status = NULL "
            "WHERE outcome_status = 'nicht_anwendbar' "
            "  AND action = 'REDUZIEREN' "
            "  AND COALESCE(take_profit_usd_von, take_profit_usd_bis, "
            "               take_profit_usd) IS NOT NULL "
            "  AND COALESCE(stop_loss_usd_von, stop_loss_usd_bis, "
            "               stop_loss_usd) IS NOT NULL")
        anzahl = int(cur.rowcount or 0)
    except sqlite3.Error:
        return 0
    conn.execute(
        "INSERT INTO meta (key, value) VALUES (?, ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (_NACHOEFFNUNG_MARKE, datetime.now(timezone.utc).isoformat()))
    conn.commit()
    if anzahl:
        logger.info(
            "S6c-Nachoeffnung: %d REDUZIEREN-Signale wieder zur Auswertung "
            "freigegeben - der alte Wortschatz hatte sie als "
            "'nicht_anwendbar' abgelegt", anzahl)
    return anzahl



# ---------------------------------------------------------------------------
# ⚠️ EINMALIGE NACHOEFFNUNG FUER E2 (22.08.2026)
#
# WARUM SIE NOETIG IST. E2 aendert die Aufloesungsregel: am Erstellungstag
# zaehlt nur noch der Schlusskurs, nicht mehr die ganze Tageskerze. Aber
# METHODIK 2.62 GILT AUCH HIER - wer eine Regel aendert, ruehrt damit KEINE
# Zeile an, die die alte Regel bereits endgueltig abgelegt hat.
#
# GEMESSEN an der Notebook-Datenbank vom 19.08.: 35 Endzustaende fallen unter
# E2 anders aus, davon 16, die heute als `take_profit_erreicht` gezaehlt
# werden. Ohne Nachoeffnung mischt jede kuenftige Messung zwei Regeln - und
# zwar dauerhaft, weil ein Endzustand nie wieder angefasst wird.
#
# ⚠️ ENG GEFASST. Nur die beiden Zustaende, die AUS KERZEN GERECHNET wurden:
# `take_profit_erreicht` und `stop_loss_erreicht` - 43 Zeilen. Nicht
# angefasst werden:
#
#   `nicht_anwendbar` (1.723 Zeilen) - HALTEN und Verwandtes, nie aus Kerzen
#                     gerechnet; die REDUZIEREN-Faelle darin hat bereits
#                     `_migrate_reduzieren_nachoeffnen()` geoeffnet
#   `ueberholt_durch_neuere_analyse` - dieser Zustand kommt aus einem SPAETEREN
#                     Signal, nicht aus der Kerze des Erstellungstags
#
# ⚠️ EIGENE MARKE, nicht dieselbe wie die REDUZIEREN-Nachoeffnung: die beiden
# haben verschiedene Anlaesse und muessen einzeln nachvollziehbar bleiben.
_E2_NACHOEFFNUNG_MARKE = "e2_nachgeoeffnet_am"

_E2_AUS_KERZEN_GERECHNET = ("take_profit_erreicht", "stop_loss_erreicht")


def _migrate_e2_nachoeffnen(conn: sqlite3.Connection) -> int:
    """Aus Kerzen gerechnete Ergebnisse zur Neubewertung freigeben."""
    try:
        schon = conn.execute(
            "SELECT value FROM meta WHERE key = ?",
            (_E2_NACHOEFFNUNG_MARKE,)).fetchone()
    except sqlite3.Error:
        return 0
    if schon is not None:
        return 0
    platz = ", ".join("?" for _ in _E2_AUS_KERZEN_GERECHNET)
    try:
        cur = conn.execute(
            f"UPDATE signals SET outcome_status = NULL "
            f"WHERE outcome_status IN ({platz}) "
            f"  AND COALESCE(take_profit_usd_von, take_profit_usd_bis, "
            f"               take_profit_usd) IS NOT NULL",
            _E2_AUS_KERZEN_GERECHNET)
        anzahl = int(cur.rowcount or 0)
    except sqlite3.Error:
        return 0
    conn.execute(
        "INSERT INTO meta (key, value) VALUES (?, ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (_E2_NACHOEFFNUNG_MARKE, datetime.now(timezone.utc).isoformat()))
    conn.commit()
    if anzahl:
        logger.info(
            "E2-Nachoeffnung: %d aus Kerzen gerechnete Ergebnisse zur "
            "Neubewertung freigegeben - die alte Regel hat die Kerze des "
            "Erstellungstags mitgezaehlt", anzahl)
    return anzahl



_SIGNAL_SELBST_HALTEN_NEW_COLUMNS = {
    "selbst_halten_outcome_status": "TEXT",
    "selbst_halten_outcome_geprueft_am": "TEXT",
    "selbst_halten_outcome_entschieden_am": "TEXT",
    "selbst_halten_outcome_realisiertes_crv": "REAL",
    "selbst_halten_outcome_max_realisiertes_crv": "REAL",
    "selbst_halten_outcome_mindestziel_erreicht_am": "TEXT",
}


def _migrate_signal_selbst_halten_columns(conn: sqlite3.Connection) -> None:
    """Additive Migration wie _migrate_signal_veto_shadow_columns(), aber fuer
    die selbst_halten_outcome_*-Spalten - siehe Docstring oberhalb der
    _SIGNAL_LLM_HALTEN_NEW_COLUMNS-Definition fuer die volle Begruendung."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_SELBST_HALTEN_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_HEBEL_SIGNAL_SELBST_HALTEN_NEW_COLUMNS = {
    "selbst_halten_outcome_status": "TEXT",
    "selbst_halten_outcome_geprueft_am": "TEXT",
    "selbst_halten_outcome_entschieden_am": "TEXT",
    "selbst_halten_outcome_realisiertes_crv": "REAL",
    "selbst_halten_outcome_max_realisiertes_crv": "REAL",
    "selbst_halten_outcome_mindestziel_erreicht_am": "TEXT",
}


def _migrate_hebel_signal_selbst_halten_columns(conn: sqlite3.Connection) -> None:
    """Wie _migrate_signal_selbst_halten_columns(), aber fuer hebel_signals."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _HEBEL_SIGNAL_SELBST_HALTEN_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_HEBEL_SIGNAL_ATR_NEW_COLUMNS = {"atr_relativ_prozent_bei_signal": "REAL"}


def _migrate_hebel_signal_atr_column(conn: sqlite3.Connection) -> None:
    """Additive Migration (2026-07-31) fuer atr_relativ_prozent_bei_signal -
    siehe HebelSignal-Docstring fuer die volle Begruendung (Messstandard fuer
    kuenftigen TP-ATR-Backtest der Regel-6-Erweiterung)."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _HEBEL_SIGNAL_ATR_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_HEBEL_SIGNAL_ANGEFRAGTE_RICHTUNG_NEW_COLUMNS = {"angefragte_richtung": "TEXT"}


def _migrate_hebel_signal_angefragte_richtung_column(conn: sqlite3.Connection) -> None:
    """Additive Migration (2026-07-31, Cooldown-Umgehungs-Bugfix) - siehe
    HebelSignal.angefragte_richtung-Docstring. Alte Zeilen bleiben NULL (kein
    Backfill moeglich, HebelTrigger-Zuordnung nur zum LLM-Call-Zeitpunkt
    bekannt) - _filter_hebel_cooldown() behandelt das wie "kein Treffer",
    identisch zum Verhalten vor diesem Fix."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _HEBEL_SIGNAL_ANGEFRAGTE_RICHTUNG_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_HEBEL_SIGNAL_SENKUNG_NEW_COLUMNS = {"hebel_senkung_eigenkapital_nachschuss_eur": "REAL"}


def _migrate_hebel_signal_senkung_columns(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-07-17 (echter LINK-Fall, siehe Memory
    project_hebel_rahmenbedingungen.md) - konkreter EUR-Nachschussbetrag bei
    HEBEL_SENKEN, macht die Empfehlung erst praktisch umsetzbar. Gleiches
    additive Migrations-Muster wie _migrate_hebel_signal_outcome_columns()."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _HEBEL_SIGNAL_SENKUNG_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_GEGENARGUMENT_NEW_COLUMN = {"gegenargument": "TEXT"}


def _migrate_gegenargument_columns(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-07-18 (echter CAT-Fall, siehe Memory
    project_konfidenz_kalibrierung_regelwerk.md) - Gegenargument-Pflichtfeld
    (analyst.py/hebel_analyst.py SYSTEM_PROMPT Regel 22) fuer beide Tabellen.
    Gleiches additive Migrations-Muster wie oben."""
    for table in ("signals", "hebel_signals"):
        existing = {row["name"] for row in conn.execute(f"PRAGMA table_info({table})")}
        for column, sql_type in _GEGENARGUMENT_NEW_COLUMN.items():
            if column not in existing:
                conn.execute(f"ALTER TABLE {table} ADD COLUMN {column} {sql_type}")
    conn.commit()


_RISIKOFAKTOREN_NEW_COLUMN = {"risikofaktoren_json": "TEXT"}


def _migrate_risikofaktoren_columns(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-07-19 (E-Mail-/App-Neustrukturierung in 3 Abschnitte -
    Mathematisch berechnet / LLM-Bewertung / Konklusion mit Risikofaktoren,
    echter AVAX-Hebel-Fund) fuer beide Tabellen. Gleiches additive
    Migrations-Muster wie _migrate_gegenargument_columns()."""
    for table in ("signals", "hebel_signals"):
        existing = {row["name"] for row in conn.execute(f"PRAGMA table_info({table})")}
        for column, sql_type in _RISIKOFAKTOREN_NEW_COLUMN.items():
            if column not in existing:
                conn.execute(f"ALTER TABLE {table} ADD COLUMN {column} {sql_type}")
    conn.commit()


_SIGNAL_FAZIT_NEW_COLUMNS = {
    "fazit_folgen": "TEXT", "fazit_kurzfazit": "TEXT", "fazit_konsistenz_hinweis": "TEXT",
}


def _migrate_signal_fazit_columns(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-07-25 (Signal-Fazit, siehe Signal.fazit_folgen-Docstring
    fuer die volle Herleitung) fuer beide Tabellen. Gleiches additive
    Migrations-Muster wie _migrate_risikofaktoren_columns()."""
    for table in ("signals", "hebel_signals"):
        existing = {row["name"] for row in conn.execute(f"PRAGMA table_info({table})")}
        for column, sql_type in _SIGNAL_FAZIT_NEW_COLUMNS.items():
            if column not in existing:
                conn.execute(f"ALTER TABLE {table} ADD COLUMN {column} {sql_type}")
    conn.commit()


_HEBEL_SIGNAL_EUR_NEW_COLUMNS = {
    "liquidationspreis_geschaetzt_eur": "REAL", "eigenkapitalbedarf_eur": "REAL",
}


def _migrate_hebel_signal_eur_columns(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-07-23 (Nutzer-Fund am Signal-Detail-Panel): Liquidationspreis/
    Eigenkapitalbedarf standen bisher nur in USD, waehrend Entry/Stop-Loss/Take-
    Profit im selben Panel auch in EUR gezeigt werden. Gleiches additive
    Migrations-Muster wie _migrate_hebel_signal_senkung_columns()."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _HEBEL_SIGNAL_EUR_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_HEBEL_SIGNAL_EIGENKAPITAL_DECKEL_NEW_COLUMN = {"eigenkapital_deckel_hinweis": "TEXT"}


def _migrate_hebel_signal_eigenkapital_deckel_column(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-07-29 (Nutzer-Vorgabe nach R-5.10-Analyse-Session, siehe
    HebelSignal.eigenkapital_deckel_hinweis-Docstring) - Transparenz-Hinweis,
    wenn die Positionsgroesse wegen des Eigenkapital-Richtwerts reduziert
    wurde. Gleiches additive Migrations-Muster wie oben."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _HEBEL_SIGNAL_EIGENKAPITAL_DECKEL_NEW_COLUMN.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_PORTFOLIO_WERT_NEW_COLUMNS = {"index_wert": "REAL", "mengen_json": "TEXT"}


def _migrate_portfolio_wert_columns(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-08-04 (Task #612, Z-3/RM-7). Die Tabelle entstand am selben
    Tag; die Migration steht trotzdem hier, weil der erste Stand bereits
    ausgeliefert war und auf dem Notebook eine Tabelle ohne diese Spalten
    existieren kann.

    `index_wert` ist die Groesse, auf der Z-3 rechnet - nicht `wert_eur`.
    `mengen_json` haelt den Tagesbestand fest, ohne den sich der Index am
    Folgetag nicht fortschreiben liesse: die Tagesrendite braucht die Mengen des
    Vortags, und `holdings` wird bei jedem Sync ueberschrieben. Gleiches
    additive Migrations-Muster wie oben."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(portfolio_wert_historie)")}
    for column, sql_type in _PORTFOLIO_WERT_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE portfolio_wert_historie ADD COLUMN {column} {sql_type}")
    conn.commit()


_KONTRATHESE_NEW_COLUMNS = {"kontrathese_zu_position": "INTEGER", "kontrathese_llm_richtung": "TEXT"}


def _migrate_kontrathese_columns(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-07-24 (echter NEAR/HYPE-Fund, siehe HebelSignal.
    kontrathese_zu_position-Docstring) - rein auditierend, macht sichtbar/
    dauerhaft nachvollziehbar, dass post_check_hebel() eine LLM-Gegenrichtung
    auf die bestehende Position uebersetzt hat. Gleiches additive
    Migrations-Muster wie _migrate_hebel_signal_eur_columns()."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _KONTRATHESE_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_ZAI_GEGENPRUEFUNG_NEW_COLUMNS = {
    "zai_gegenpruefung_urteil": "TEXT", "zai_gegenpruefung_kurzbegruendung": "TEXT",
    # Unabhaengiger Richtungs-Abgleich (2026-07-26, gleicher Tag) - siehe
    # database/models.py::HebelSignal.zai_eigene_richtung-Docstring.
    "zai_eigene_richtung": "TEXT", "zai_uebereinstimmung": "TEXT",
    "zai_richtung_kurzbegruendung": "TEXT",
}


def _migrate_zai_gegenpruefung_columns(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-07-26 (Z.ai-Gegenpruefungslogik, siehe
    agent/krypto/gegenpruefung.py) - nur hebel_signals (Scope v1). Gleiches
    additive Migrations-Muster wie _migrate_kontrathese_columns()."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(hebel_signals)")}
    for column, sql_type in _ZAI_GEGENPRUEFUNG_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE hebel_signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_ZAI_GEGENPRUEFUNG_SPOT_NEW_COLUMNS = {
    "zai_gegenpruefung_urteil": "TEXT", "zai_gegenpruefung_kurzbegruendung": "TEXT",
    # Richtungs-Abgleich (Nachtrag 2026-07-27, Ausweitung von Z.ai auf alle
    # Assetklassen) - Pendant zu HebelSignal.zai_eigene_richtung etc. Spot-
    # family-Aktionen (KAUFEN/VERKAUFEN/NACHKAUFEN/TAUSCHEN/HALTEN) haben kein
    # echtes LONG/SHORT-Feld, siehe agent/krypto/gegenpruefung.py::
    # richtung_aus_action() fuer das deterministische Mapping.
    "zai_eigene_richtung": "TEXT", "zai_uebereinstimmung": "TEXT",
    "zai_richtung_kurzbegruendung": "TEXT",
}


def _migrate_signal_zai_gegenpruefung_columns(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-07-27 - Ausweitung von _migrate_zai_gegenpruefung_columns()
    (nur hebel_signals) auf `signals` (Spot-family: Krypto-Spot/Aktien/
    Rohstoffe/Themen-ETF/Hedge). Urspruenglich (selber Tag, frueher) nur der
    Konsistenz-Check-Teil (2 Spalten) - am selben Tag, spaeter erweitert um
    die 3 Richtungs-Abgleich-Spalten (analog HebelSignal), siehe
    agent/krypto/gegenpruefung.py::richtung_aus_action()."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _ZAI_GEGENPRUEFUNG_SPOT_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_CASH_VETO_NEW_COLUMNS = {"cash_veto": "INTEGER", "cash_veto_reason": "TEXT"}


def _migrate_cash_veto_columns(conn: sqlite3.Connection) -> None:
    """Nachtrag 2026-07-18 (Detailanalyse "Anzeige/Info bei Cash-Block") - nur
    `signals` (RM-4 gilt fuer Spot/Aktien/Rohstoffe/Themen-ETF, nicht Hebel/
    Hedge, siehe risk_gate.py-Modul-Docstring). Gleiches additive
    Migrations-Muster wie oben."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _CASH_VETO_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_SIGNAL_TRANCHEN_NEW_COLUMNS = {"tranchen_json": "TEXT"}


def _migrate_signal_tranchen_columns(conn: sqlite3.Connection) -> None:
    """Wie _migrate_signal_outcome_columns(): signals existierte bereits vor der
    AZ-4-Tranchen-Erweiterung (2026-07-12, gestaffelte Kauf-/Verkaufszonen). Variable
    Anzahl Tranchen (2-5) -> JSON-Blob statt fester Spalten (Muster aus
    marktscan_candidates.signale_technik_json etc.), da tranchen rein informativ ist
    (siehe agent/krypto/analyst.py) und keine feste Spaltenzahl wie top_gruende hat."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_TRANCHEN_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_SIGNAL_CASH_RESERVE_ZIEL_NEW_COLUMNS = {
    "cash_reserve_ziel_btc_usd": "REAL",
    "cash_reserve_ziel_eth_usd": "REAL",
    "cash_reserve_ziel_gesamt_usd": "REAL",
    "cash_reserve_ziel_begruendung": "TEXT",
}


def _migrate_signal_cash_reserve_ziel_columns(conn: sqlite3.Connection) -> None:
    """AZ-4 Baustein 3 (2026-07-12) - gleiches Muster wie
    _migrate_signal_tranchen_columns(). Signal-gebunden (nicht macro_snapshot-artig
    wie Boden-Zielzone), da an die konkrete BTC/ETH-Signalerzeugung gebunden."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(signals)")}
    for column, sql_type in _SIGNAL_CASH_RESERVE_ZIEL_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE signals ADD COLUMN {column} {sql_type}")
    conn.commit()


_HOLDINGS_AVG_COST_NEW_COLUMNS = {
    # EUR, nicht USD - Bitpandas trade.attributes.price ist EUR-denominiert
    # (fiat_id "1" = EUR, live gegen /fiatwallets verifiziert 2026-07-11).
    "avg_buy_price_eur": "REAL",
    "avg_buy_price_tracked_qty": "REAL",
    "avg_buy_price_computed_at": "TEXT",
    "avg_buy_price_manual_eur": "REAL",
    # 2026-07-11, Nutzer-Fund: aktuell gestakte Menge, ueber Wallet-Endpunkte
    # strukturell unsichtbar (siehe importer/bitpanda_avg_cost.py::
    # compute_staked_quantities()) - ohne dieses Feld war ein signifikanter Teil
    # des Portfolios (im Live-Test ~2.400 EUR) fuer Anzeige UND Regelwerk unsichtbar.
    "staked_quantity": "REAL",
}


def _migrate_holdings_avg_cost_columns(conn: sqlite3.Connection) -> None:
    """Wie _migrate_signal_outcome_columns(): holdings existierte bereits vor dem
    Einstandspreis-Feature (2026-07-11, echter Marktpreis aus Bitpanda-Trades,
    siehe importer/bitpanda_avg_cost.py)."""
    existing = {row["name"] for row in conn.execute("PRAGMA table_info(holdings)")}
    for column, sql_type in _HOLDINGS_AVG_COST_NEW_COLUMNS.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE holdings ADD COLUMN {column} {sql_type}")
    conn.commit()


def _migrate_price_cache_nullable_coingecko_id(conn: sqlite3.Connection) -> None:
    """price_cache.coingecko_id war urspruenglich NOT NULL (reines Krypto-Schema) -
    fuer Multi-Asset-Tracking (Nutzer-Idee 2026-07-09, Aktien/ETF/Rohstoffe ohne
    CoinGecko-ID) muss die Spalte NULL erlauben. SQLite kennt kein ALTER COLUMN,
    daher Tabellen-Neubau (Standard-SQLite-Migrationsmuster): neue Tabelle mit
    korrigiertem Schema anlegen, Daten kopieren, alte Tabelle ersetzen. Idempotent -
    ueberspringt, wenn die Spalte bereits NULL erlaubt (z.B. frische DB, _SCHEMA
    liefert das direkt)."""
    columns = conn.execute("PRAGMA table_info(price_cache)").fetchall()
    coingecko_id_col = next(c for c in columns if c["name"] == "coingecko_id")
    if coingecko_id_col["notnull"] == 0:
        return

    conn.execute(
        """
        CREATE TABLE price_cache_new (
            symbol          TEXT NOT NULL,
            coingecko_id    TEXT,
            price_usd       REAL,
            price_eur       REAL,
            market_cap_usd  REAL,
            volume_24h_usd  REAL,
            change_24h_pct  REAL,
            fetched_at      TEXT NOT NULL,
            PRIMARY KEY (symbol, fetched_at)
        )
        """
    )
    conn.execute("INSERT INTO price_cache_new SELECT * FROM price_cache")
    conn.execute("DROP TABLE price_cache")
    conn.execute("ALTER TABLE price_cache_new RENAME TO price_cache")
    conn.commit()


def _migrate_price_cache_quelle(conn: sqlite3.Connection) -> None:
    """Spalte `quelle` (E-207, 29.11.2026): woher der Kurs kommt - bitpanda, okx,
    coingecko, yahoo. Additiv und wiederholbar; alte Zeilen bleiben NULL."""
    spalten = {c[1] for c in conn.execute("PRAGMA table_info(price_cache)").fetchall()}
    if "quelle" not in spalten:
        conn.execute("ALTER TABLE price_cache ADD COLUMN quelle TEXT")
        conn.commit()


def init_db(conn: sqlite3.Connection) -> None:
    conn.executescript(_SCHEMA)
    conn.commit()
    _migrate_macro_snapshot_columns(conn)
    _migrate_marktscan_candidates_columns(conn)
    _migrate_signal_umsetzung_columns(conn)
    _migrate_signal_range_kriterium_columns(conn)
    _migrate_price_cache_nullable_coingecko_id(conn)
    _migrate_price_cache_quelle(conn)
    _migrate_signal_outcome_columns(conn)
    _migrate_signal_instrument(conn)
    _migrate_holdings_avg_cost_columns(conn)
    _migrate_signal_tranchen_columns(conn)
    _migrate_signal_cash_reserve_ziel_columns(conn)
    _migrate_hebel_signal_outcome_columns(conn)
    _migrate_hebel_signal_senkung_columns(conn)
    _migrate_gegenargument_columns(conn)
    _migrate_cash_veto_columns(conn)
    _migrate_risikofaktoren_columns(conn)
    _migrate_hebel_signal_eur_columns(conn)
    _migrate_hebel_signal_eigenkapital_deckel_column(conn)
    _migrate_kontrathese_columns(conn)
    _migrate_portfolio_wert_columns(conn)
    _migrate_signal_fazit_columns(conn)
    _migrate_zai_gegenpruefung_columns(conn)
    _migrate_signal_zai_gegenpruefung_columns(conn)
    _migrate_signal_mindestziel_columns(conn)
    _migrate_hebel_signal_mindestziel_columns(conn)
    _migrate_signal_veto_shadow_columns(conn)
    _migrate_hebel_signal_veto_shadow_columns(conn)
    _migrate_signal_llm_halten_column(conn)
    _migrate_signal_mail_versand(conn)
    _migrate_hebel_signal_llm_halten_column(conn)
    _migrate_signal_re_evaluierung_faellig_column(conn)
    _migrate_signal_selbst_halten_columns(conn)
    _migrate_signal_einstieg_columns(conn)
    _migrate_reduzieren_nachoeffnen(conn)
    _migrate_e2_nachoeffnen(conn)
    _migrate_hebel_signal_selbst_halten_columns(conn)
    _migrate_hebel_signal_atr_column(conn)
    _migrate_hebel_signal_angefragte_richtung_column(conn)
    _migrate_price_history_ohlc(conn)
    _migrate_rohstoff_futures_reihen_umziehen(conn)
    _migrate_bitpanda_katalog(conn)
    _migrate_bitpanda_wallet_saldo(conn)
    _bereinige_gemessene_etc_punkte(conn)
    _bereinige_schluessel_in_api_health(conn)
    import_holdings_manual_overrides(conn)
    # MUSS VOR DEM ERSTEN KETTENLAUF STEHEN, und `init_db()` laeuft beim
    # App-Start - also vor dem Scheduler. Andernfalls griffe die neue Vorgabe
    # "aus" auf Symbole, deren Entscheidung noch nicht festgehalten ist.
    _migrate_hebel_schalter_geradeziehen(conn)


def _migrate_hebel_schalter_geradeziehen(conn: sqlite3.Connection) -> list[str]:
    """Jedes Krypto-Asset bekommt EINE ausdrueckliche Hebel-Entscheidung.

    DER UNGLEICHE STAND UND SEINE HERKUNFT (Nutzer, 15.08.2026):

        "wir haben ohne Schalter angefangen und der ungleiche Stand kam damit
         zustande. ja kann man machen default ist auf aus und der aktuelle
         Bestand - bei Hebel muss gerade gezogen werden."

    Der Schalter kam am 18.07. dazu, als schon 44 Krypto-Assets in der
    Watchlist standen. Wer nie angefasst wurde, hatte keine Zeile - und die
    Vorgabe lautete "an". Am 15.08. waren das ACHT Symbole: BNB, BTC, ETH,
    HYPE, KAIA, SUI, TAO und EURCV. In der Oberflaeche standen sie als "An",
    nicht unterscheidbar von einer getroffenen Entscheidung. Vier der zwoelf
    Hebel-Signale jenes Vormittags kamen aus dieser Gruppe.

    WAS DIESE MIGRATION TUT: sie schreibt fuer jedes Krypto-Asset OHNE Zeile
    genau den Wert, der bisher GALT - "an". Damit aendert sich am Verhalten
    nichts, aber es gibt keinen unentschiedenen Fall mehr.

    WAS SIE AUSDRUECKLICH NICHT TUT: bestehende Zeilen anfassen. Wer "aus"
    gesetzt hat, behaelt "aus".

    UND ERST DANACH TRAEGT DIE NEUE VORGABE (siehe
    `get_hebel_pruefung_erlaubt`): ab hier ist "keine Zeile" gleichbedeutend
    mit "aus". Ein Asset, das neu in die Watchlist kommt, wird nicht mehr
    stillschweigend gehebelt - der Nutzer schaltet es ein, wenn er will.

    CASH-AEQUIVALENTE BLEIBEN AUSSEN VOR - dieselbe Bedingung wie in `ui/app.py`
    und seit dem 15.08. auch in `agent/asset_schalter.py`. Fuer EURCV gibt es
    keine Hebelfrage, also auch keine Antwort, die man festhalten muesste.

    Idempotent: beim zweiten Lauf gibt es nichts mehr zu tun.

    ⛔⛔ ABER NUR EINMAL (O18, 03.10.2026). Bis hierher lief sie bei JEDEM Start - und ein Asset, das NACH dem 15.08. neu in die
    Watchlist kam, hatte keine Zeile und wurde beim naechsten Neustart still auf *an* gesetzt. Genau das, was die Vorgabe
    *keine Zeile heisst aus* verhindern sollte. Seit S7-4 bestimmt der Schalter, wer REGEL0-Hebelmails bekommt (E-45 F-d).
    Jetzt: Marke `hebel_schalter_geradegezogen` in `meta` - ist sie gesetzt, tut die Migration nichts mehr."""
    try:
        if get_meta_wert(conn, MARKE_HEBEL_SCHALTER):
            return []
    except sqlite3.Error:
        pass
    try:
        import config as config_module

        watchlist = config_module.get_watchlist()
    except Exception as exc:                                 # noqa: BLE001
        # KEINE WATCHLIST HEISST KEINE MIGRATION, nicht "alles abschalten".
        logger.info("Hebel-Schalter nicht geradegezogen (Watchlist nicht "
                    "lesbar): %s", exc)
        return []
    try:
        vorhanden = {str(r["symbol"]).upper() for r in conn.execute(
            "SELECT symbol FROM asset_hebel_settings")}
    except sqlite3.Error as exc:
        logger.info("Hebel-Schalter nicht geradegezogen: %s", exc)
        return []
    ergaenzt: list[str] = []
    for a in watchlist:
        sym = str(getattr(a, "symbol", "")).strip().upper()
        if (not sym or sym in vorhanden
                or getattr(a, "assetklasse", None) != "krypto"
                or getattr(a, "ist_cash_aequivalent", False)):
            continue
        conn.execute(
            "INSERT OR IGNORE INTO asset_hebel_settings "
            "(symbol, hebel_pruefung_erlaubt) VALUES (?, 1)", (sym,))
        ergaenzt.append(sym)
    if ergaenzt:
        conn.commit()
        logger.info("Hebel-Schalter geradegezogen: %d Symbole ausdruecklich "
                    "auf 'an' gesetzt (bisher ohne Zeile) - %s",
                    len(ergaenzt), ", ".join(sorted(ergaenzt)))
    try:
        set_meta_wert(conn, MARKE_HEBEL_SCHALTER, datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"))
    except sqlite3.Error:
        logger.info("Hebel-Schalter: Marke nicht gesetzt - die Migration laeuft beim naechsten Start noch einmal")
    return ergaenzt


# O18 (03.10.2026): die Migration oben laeuft nur EINMAL - danach heisst *keine Zeile* wirklich *aus*
MARKE_HEBEL_SCHALTER = "hebel_schalter_geradegezogen"


def is_first_run(conn: sqlite3.Connection) -> bool:
    row = conn.execute(
        "SELECT value FROM meta WHERE key = 'holdings_imported_at'"
    ).fetchone()
    return row is None or row["value"] is None


def mark_holdings_imported(conn: sqlite3.Connection) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('holdings_imported_at', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (_now_iso(),),
    )
    conn.commit()


def upsert_holding(
    conn: sqlite3.Connection, symbol: str, quantity: float, source: str = "import"
) -> None:
    conn.execute(
        "INSERT INTO holdings (symbol, quantity, updated_at, source) VALUES (?, ?, ?, ?) "
        "ON CONFLICT(symbol) DO UPDATE SET "
        "quantity = excluded.quantity, updated_at = excluded.updated_at, source = excluded.source",
        (symbol, quantity, _now_iso(), source),
    )
    conn.commit()


def get_all_holdings(conn: sqlite3.Connection) -> list[Holding]:
    rows = conn.execute(
        "SELECT symbol, quantity, updated_at, source, avg_buy_price_eur, "
        "avg_buy_price_tracked_qty, avg_buy_price_computed_at, avg_buy_price_manual_eur, "
        "staked_quantity FROM holdings"
    ).fetchall()
    return [Holding(**dict(row)) for row in rows]


def update_holding_staked_quantity(conn: sqlite3.Connection, symbol: str, staked_quantity: float) -> None:
    """2026-07-11: aktuell gestakte Menge (aus Wallet-Transaktions-Tags berechnet,
    siehe importer/bitpanda_avg_cost.py::compute_staked_quantities()) - additiv zu
    holdings.quantity (der normalen, ueber die Wallet-API sichtbaren Menge)."""
    conn.execute(
        "UPDATE holdings SET staked_quantity = ? WHERE symbol = ?",
        (staked_quantity, symbol),
    )
    conn.commit()


def update_holding_avg_buy_price(
    conn: sqlite3.Connection, symbol: str, avg_buy_price_eur: float | None, tracked_qty: float
) -> None:
    """Schreibt nur den automatisch berechneten Einstandspreis (Slice: Bitpanda-
    Transaktions-Auswertung, importer/bitpanda_avg_cost.py) - avg_buy_price_manual_eur
    bleibt unberuehrt (siehe Plan: manueller Override wird von keiner automatischen
    Berechnung je angefasst). Setzt nur, wenn die Zeile bereits existiert (holdings
    wird ausschliesslich ueber upsert_holding() neu angelegt)."""
    conn.execute(
        "UPDATE holdings SET avg_buy_price_eur = ?, avg_buy_price_tracked_qty = ?, "
        "avg_buy_price_computed_at = ? WHERE symbol = ?",
        (avg_buy_price_eur, tracked_qty, _now_iso(), symbol),
    )
    conn.commit()


def set_holding_avg_buy_price_manual(conn: sqlite3.Connection, symbol: str, value: float | None) -> None:
    """value=None loescht den Override explizit (faellt dann auf den automatischen
    Wert zurueck, siehe Holding.effective_avg_buy_price_eur)."""
    conn.execute(
        "UPDATE holdings SET avg_buy_price_manual_eur = ? WHERE symbol = ?",
        (value, symbol),
    )
    conn.commit()
    export_holdings_manual_overrides(conn)


def export_holdings_manual_overrides(conn: sqlite3.Connection) -> None:
    """Schreibt alle aktuellen avg_buy_price_manual_eur-Werte in eine kleine JSON-
    Datei neben der DB (siehe HOLDINGS_MANUAL_OVERRIDES_PATH) - Grundlage fuer den
    selektiven Desktop<->Notebook-Sync (nur diese Datei per USB-Stick mitnehmen,
    NICHT die ganze DB kopieren). Wird automatisch bei jeder Aenderung aufgerufen,
    kein manueller Export-Schritt noetig."""
    rows = conn.execute(
        "SELECT symbol, avg_buy_price_manual_eur FROM holdings WHERE avg_buy_price_manual_eur IS NOT NULL"
    ).fetchall()
    overrides = {row["symbol"]: row["avg_buy_price_manual_eur"] for row in rows}
    HOLDINGS_MANUAL_OVERRIDES_PATH.parent.mkdir(parents=True, exist_ok=True)
    HOLDINGS_MANUAL_OVERRIDES_PATH.write_text(json.dumps(overrides, indent=2, sort_keys=True), encoding="utf-8")


def import_holdings_manual_overrides(conn: sqlite3.Connection) -> list[str]:
    """Liest HOLDINGS_MANUAL_OVERRIDES_PATH (falls vorhanden) und uebernimmt die
    Werte in die lokale holdings-Tabelle - nur fuer Symbole, die hier bereits einen
    holdings-Eintrag haben (kein Anlegen neuer Phantom-Zeilen; die Zeile selbst
    entsteht ausschliesslich ueber upsert_holding(), also den echten Bitpanda-
    Bestandsabgleich). Wird automatisch bei jedem App-Start aufgerufen (init_db()),
    idempotent - mehrfaches Anwenden derselben Datei aendert nichts weiter."""
    if not HOLDINGS_MANUAL_OVERRIDES_PATH.exists():
        return []
    overrides: dict[str, float] = json.loads(HOLDINGS_MANUAL_OVERRIDES_PATH.read_text(encoding="utf-8"))
    existing_symbols = {row["symbol"] for row in conn.execute("SELECT symbol FROM holdings").fetchall()}
    applied: list[str] = []
    for symbol, value in overrides.items():
        if symbol not in existing_symbols:
            continue
        conn.execute(
            "UPDATE holdings SET avg_buy_price_manual_eur = ? WHERE symbol = ?",
            (value, symbol),
        )
        applied.append(symbol)
    conn.commit()
    return applied


def get_bitpanda_avg_cost_last_synced_unix(conn: sqlite3.Connection) -> int | None:
    """Globaler Wasserstand (nicht pro Symbol, ein API-Aufruf liefert Transaktionen
    ueber alle Symbole gemischt) - ermoeglicht inkrementelle Folge-Syncs, da Bitpanda
    /wallets/transactions neueste-zuerst liefert (live verifiziert 2026-07-11)."""
    row = conn.execute(
        "SELECT value FROM meta WHERE key = 'bitpanda_avg_cost_last_synced_unix'"
    ).fetchone()
    if row is None or row["value"] is None:
        return None
    try:
        return int(row["value"])
    except ValueError:
        return None


def set_bitpanda_avg_cost_last_synced_unix(conn: sqlite3.Connection, unix_timestamp: int) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('bitpanda_avg_cost_last_synced_unix', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (str(unix_timestamp),),
    )
    conn.commit()


def get_bitpanda_holdings_last_synced_unix(conn: sqlite3.Connection) -> int | None:
    """EIGENER Wasserstand fuer die Staking-Verifikation im Bestandsabgleich
    (2026-07-16, importer/bitpanda_sync.py::sync_from_bitpanda()) - bewusst
    NICHT derselbe Schluessel wie bitpanda_avg_cost_last_synced_unix: beide
    Features verarbeiten dieselben Rohtransaktionen fuer unterschiedliche
    Zwecke (Einstandspreis vs. Staking-Erkennung) und duerfen sich nicht
    gegenseitig Transaktionen "wegkonsumieren" - ein gemeinsamer Cursor haette
    sonst dazu gefuehrt, dass der jeweils andere Feature-Sync Transaktionen
    verpasst, die der erste Aufrufer bereits als 'bis hierhin gesehen'
    markiert hat."""
    row = conn.execute(
        "SELECT value FROM meta WHERE key = 'bitpanda_holdings_last_synced_unix'"
    ).fetchone()
    if row is None or row["value"] is None:
        return None
    try:
        return int(row["value"])
    except ValueError:
        return None


def set_bitpanda_holdings_last_synced_unix(conn: sqlite3.Connection, unix_timestamp: int) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('bitpanda_holdings_last_synced_unix', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (str(unix_timestamp),),
    )
    conn.commit()


def get_backward_tracking_last_run_date(conn: sqlite3.Connection) -> str | None:
    """2026-07-17, Nutzer-Fund: der taegliche 06:00-Cron fuer backward_tracking_job
    hatte am 07-15 UND 07-16 keinen einzigen Lauf, weil die App zu diesem Zeitpunkt
    schlicht nicht lief (APScheduler-Cron-Trigger holen einen verpassten festen
    Zeitpunkt NICHT automatisch nach) - zwei Tage lang wurden dadurch offene
    Hebel-Signale nie auf ein Ergebnis geprueft, obwohl die Haltedauer (~1,1 Tage
    im Schnitt) laengst reif dafuer war. Dieses ISO-Datum (Wasserstand statt
    Unix-Timestamp, da nur Tag-Genauigkeit noetig) ermoeglicht einen Nachhol-Lauf
    beim naechsten App-Start, falls der heutige 06:00-Termin verpasst wurde."""
    row = conn.execute(
        "SELECT value FROM meta WHERE key = 'backward_tracking_last_run_date'"
    ).fetchone()
    return row["value"] if row is not None else None


def set_backward_tracking_last_run_date(conn: sqlite3.Connection, iso_date: str) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('backward_tracking_last_run_date', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (iso_date,),
    )
    conn.commit()


def get_multi_asset_batch_last_run_iso(conn: sqlite3.Connection) -> str | None:
    """2026-07-30, Nutzer-Fund: waehrend intensiver Entwicklungsarbeit startete
    die App auf dem Notebook an 27./28./29.07. auffaellig oft neu (11/11/4x) -
    der 2x/Tag-Cron von multi_asset_batch_job() (Mo-Fr 9/19 Uhr) hatte KEINEN
    Nachhol-Mechanismus (analog zum bereits gefixten backward_tracking_last_
    run_date-Fall oben, aber mit Uhrzeit- statt nur Tag-Genauigkeit, da zwei
    Termine pro Tag existieren): der 28.07.-19:00-Termin fiel komplett aus,
    der 29.07.-09:00-Termin wurde durch einen Neustart mitten im Lauf
    abgebrochen (PLTR/Aktien nie erreicht) - zwei Tage lang kamen dadurch
    keine Aktien-/Rohstoff-/Themen-ETF-/Hedge-Signale (inkl. Absicherungs-
    positionen) beim Nutzer an. Voller ISO-Zeitstempel (statt nur Datum) noetig,
    um Vormittags- und Abend-Slot auseinanderzuhalten - siehe
    multi_asset_batch_catchup_if_missed() in scheduler/background.py."""
    row = conn.execute(
        "SELECT value FROM meta WHERE key = 'multi_asset_batch_last_run_iso'"
    ).fetchone()
    return row["value"] if row is not None else None


def set_multi_asset_batch_last_run_iso(conn: sqlite3.Connection, iso_timestamp: str) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('multi_asset_batch_last_run_iso', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (iso_timestamp,),
    )
    conn.commit()


def get_cash_reserve_fiat_eur(conn: sqlite3.Connection) -> float:
    """Manuell gepflegtes Fiat-Guthaben (EUR) auf der Boerse, z.B. Bitpanda - nicht
    in Stablecoins umgewandeltes Geld, das die App sonst nirgends kennt (RM-4-
    Erweiterung, 2026-07-10). 0.0 falls nie gesetzt."""
    row = conn.execute("SELECT value FROM meta WHERE key = 'cash_reserve_fiat_eur'").fetchone()
    if row is None or row["value"] is None:
        return 0.0
    try:
        return float(row["value"])
    except ValueError:
        # 2026-07-18 (Detailanalyse Punkt 4): bisher stiller Fallback auf 0.0 -
        # ein korrupter Wert wuerde RM-4 dauerhaft und ohne erkennbaren Grund
        # verschaerfen (Fiat-Guthaben faellt komplett aus der Cash-Reserve),
        # bis der naechste erfolgreiche Sync ueberschreibt. Jetzt wenigstens
        # geloggt, damit das nicht unbemerkt bleibt.
        logger.warning("cash_reserve_fiat_eur enthaelt einen ungueltigen Wert (%r) - falle auf 0.0 zurueck", row["value"])
        return 0.0


def set_cash_reserve_fiat_eur(conn: sqlite3.Connection, value_eur: float) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('cash_reserve_fiat_eur', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (str(value_eur),),
    )
    conn.commit()


# Vorgabewert des Tranchen-Toggles. Krypto: die drei groessten/liquidesten
# (2026-07-12/18). Multi-Asset: die am 2026-08-09 GEHALTENEN Positionen
# (Nutzer-Entscheidung "an fuer die gehaltenen") - damit uebertraegt sich die
# Krypto-Begruendung, nicht nur der Schalter. Eine explizite Zeile in
# asset_dca_settings schlaegt diesen Vorgabewert jederzeit; der Schalter dafuer
# steht seit 2026-08-09 fuer JEDES Watchlist-Asset in ui/app.py.
# NUR DER KERN (gekuerzt 28.08.2026, Nutzerentscheidung "assets entfernen").
#
# ⚠️ HIER STANDEN 13 AKTIEN UND ETFs DAZU - VST, PLTR, OD7N/H/C/L, VVMX, X136,
# EXH3, CEBS, ISOC, 3QSS, DBPK. Sie stammten aus der Tranchen-Zeit, in der
# dieser Schalter gestaffelte Kaufzonen in den Multi-Asset-Pipelines steuerte.
#
# DIESER ZWECK IST ENTFALLEN. Seit dem Vollumstieg laufen alle fuenf Gruppen
# ueber die Rollen-Kette; `multi_asset_batch_job` und der Budget-Allocator
# werden von ihren eigenen Gates uebersprungen, und die Rollen-Kette kennt
# "tranchen" an keiner Stelle. Auf die STRATEGIE schlagen die 13 ohnehin nicht
# durch - `handelsauftrag.strategie_fuer()` laeuft mit `nur_klassen={"krypto"}`,
# eine Aktie bleibt `einstieg`.
#
# ⚠️ WAS SIE TATSAECHLICH TATEN, war die GUI-Spalte "Akkumulation" bei 13
# Werten auf "An" zu stellen, die keine Akkumulation haben. Eine Anzeige, die
# eine Zugehoerigkeit behauptet, die es nicht gibt - dieselbe Klasse Fehler wie
# eine stille Attrappe, nur in die andere Richtung.
#
# Die SPALTE bleibt (Nutzerentscheidung: "Spalte beibehalten ist nur Info bzw.
# Standardkonfiguration") - sie zeigt jetzt fuer Aktien und ETFs "Aus", was der
# Wirklichkeit entspricht.
_DCA_ERLAUBT_DEFAULT_SYMBOLS = {"BTC", "ETH", "SOL"}


def get_dca_erlaubt(conn: sqlite3.Connection, symbol: str) -> bool:
    """AZ-4-Tranchen-Toggle (2026-07-12, 2026-07-18 um SOL erweitert) - per
    Asset umschaltbar, ob der Agent gestaffelte Kauf-/Verkaufszonen
    vorschlagen darf (zusaetzlich zur Regime-Bedingung in
    agent/krypto/pipeline.py). Default: an fuer BTC/ETH/SOL, sonst aus,
    solange keine explizite Zeile existiert."""
    row = conn.execute(
        "SELECT dca_erlaubt FROM asset_dca_settings WHERE symbol = ?", (symbol,)
    ).fetchone()
    if row is None:
        return symbol in _DCA_ERLAUBT_DEFAULT_SYMBOLS
    return bool(row["dca_erlaubt"])


def set_dca_erlaubt(conn: sqlite3.Connection, symbol: str, erlaubt: bool) -> None:
    conn.execute(
        "INSERT INTO asset_dca_settings (symbol, dca_erlaubt) VALUES (?, ?) "
        "ON CONFLICT(symbol) DO UPDATE SET dca_erlaubt = excluded.dca_erlaubt",
        (symbol, int(erlaubt)),
    )
    conn.commit()


def get_hebel_pruefung_erlaubt(conn: sqlite3.Connection, symbol: str) -> bool:
    """Hebel-Pruefung-Toggle (2026-07-18) - per Asset umschaltbar, ob dieses
    Symbol ueberhaupt fuer Hebel beurteilt wird.

    OPT-IN SEIT DEM 15.08.2026, VORHER OPT-OUT. Der Schalter kam am 18.07.
    dazu und liess "keine Zeile" als "an" gelten - ausdruecklich, um das
    Verhalten bestehender Nutzer nicht zu aendern. Damit war er technisch ein
    Opt-out, sah in der Oberflaeche aber wie eine Liste getroffener
    Entscheidungen aus: acht Symbole standen dort auf "An", ohne dass sie je
    jemand eingeschaltet haette.

    Nutzerentscheidung dazu (15.08.):

        "der Schalter ist ein OPT IN ... wir haben ohne Schalter angefangen und
         der ungleiche Stand kam damit zustande ... bei Hebel muss gerade
         gezogen werden."

    KEINE ZEILE HEISST JETZT AUS. Ein Asset, das neu in die Watchlist kommt,
    wird nicht mehr stillschweigend gehebelt.

    DASS DABEI NICHTS ABGESCHALTET WURDE, sichert
    `_migrate_hebel_schalter_geradeziehen()`: sie hat den vorherigen Zustand
    fuer alle acht ausdruecklich festgeschrieben, BEVOR diese Vorgabe greift.
    Beide gehoeren zusammen - wer eine ohne die andere uebernimmt, schaltet
    sieben laufende Assets still ab.

    Anders als `get_dca_erlaubt()`, wo der Default nur fuer BTC/ETH/SOL an
    ist: dort ist "an" eine Auswahl, hier ist es keine mehr."""
    row = conn.execute(
        "SELECT hebel_pruefung_erlaubt FROM asset_hebel_settings WHERE symbol = ?", (symbol,)
    ).fetchone()
    if row is None:
        return False
    return bool(row["hebel_pruefung_erlaubt"])


def set_hebel_pruefung_erlaubt(conn: sqlite3.Connection, symbol: str, erlaubt: bool) -> None:
    conn.execute(
        "INSERT INTO asset_hebel_settings (symbol, hebel_pruefung_erlaubt) VALUES (?, ?) "
        "ON CONFLICT(symbol) DO UPDATE SET hebel_pruefung_erlaubt = excluded.hebel_pruefung_erlaubt",
        (symbol, int(erlaubt)),
    )
    conn.commit()


def get_hebel_pruefung_toggle_map(conn: sqlite3.Connection) -> dict[str, bool]:
    """Bulk-Variante von get_hebel_pruefung_erlaubt() (2026-07-27, Hebel-Tab-
    Anzeigefilter fuer deaktivierte Symbole ohne offene Position) - vermeidet
    eine Einzelabfrage je angezeigtem Signal. Ein Symbol, das in
    asset_hebel_settings fehlt, gilt als NICHT erlaubt (O18, 03.10.2026: Opt-in
    seit 15.08., vorher stand hier *Default True*) - der Aufrufer bildet das per
    .get(symbol, False) ab, dieses Dict enthaelt nur explizite Zeilen."""
    rows = conn.execute("SELECT symbol, hebel_pruefung_erlaubt FROM asset_hebel_settings").fetchall()
    return {r["symbol"]: bool(r["hebel_pruefung_erlaubt"]) for r in rows}


def get_bitpanda_gelistet_override(conn: sqlite3.Connection, symbol: str) -> bool:
    """Bitpanda-Gelistet-Override (2026-07-20) - siehe asset_bitpanda_override-
    Tabellendocstring. Default: kein Override (False), solange keine explizite
    Zeile existiert - der normale Live-Check (api/bitpanda.py::is_listed())
    gilt dann unveraendert weiter, keine Verhaltensaenderung fuer alle
    anderen Assets."""
    row = conn.execute(
        "SELECT bitpanda_gelistet_override FROM asset_bitpanda_override WHERE symbol = ?", (symbol,)
    ).fetchone()
    if row is None:
        return False
    return bool(row["bitpanda_gelistet_override"])


def set_bitpanda_gelistet_override(conn: sqlite3.Connection, symbol: str, aktiv: bool) -> None:
    conn.execute(
        "INSERT INTO asset_bitpanda_override (symbol, bitpanda_gelistet_override) VALUES (?, ?) "
        "ON CONFLICT(symbol) DO UPDATE SET bitpanda_gelistet_override = excluded.bitpanda_gelistet_override",
        (symbol, int(aktiv)),
    )
    conn.commit()


def heutiges_datum_utc() -> str:
    """Oeffentlich (2026-07-26, Regime-Persistenz-Feature) - vorher `_heutiges_
    datum_utc`, nur innerhalb dieser Datei verwendet. agent/krypto/pipeline.py
    hatte dieselbe UTC-Datumsbildung 3x inline dupliziert; regime.py::
    regime_persistenz_tage() braucht sie ebenfalls."""
    return datetime.now(timezone.utc).date().isoformat()


def is_groq_exhausted_today(conn: sqlite3.Connection) -> bool:
    """DB-persistente Groq-Erschoepfungs-Sperre (2026-07-20) - siehe
    groq_exhaustion_status-Tabellendocstring. Default: nicht erschoepft,
    solange keine Zeile fuer den HEUTIGEN Tag existiert - eine Zeile von
    einem frueheren Tag zaehlt nicht (kein Beibehalten ueber Tagesgrenzen
    hinweg, identisch zur urspruenglichen In-Memory-Semantik)."""
    row = conn.execute(
        "SELECT datum, erschoepft FROM groq_exhaustion_status WHERE id = 1"
    ).fetchone()
    if row is None or row["datum"] != heutiges_datum_utc():
        return False
    return bool(row["erschoepft"])


def record_groq_failure(conn: sqlite3.Connection, schwelle: int) -> None:
    """Zaehlt Groq-Fehlschlaege NUR innerhalb desselben Kalendertags (UTC) -
    ein Zaehlerstand von gestern darf nicht in den heutigen Tag durchschlagen.
    Setzt `erschoepft`, sobald `schwelle` erreicht ist - bleibt dann fuer den
    Rest des Tages gesetzt (siehe is_groq_exhausted_today()). Loggt nur beim
    UEBERGANG auf erschoepft=True (nicht bei jedem weiteren Fehlschlag
    danach), damit das Log nicht mit Wiederholungen zugespamt wird."""
    today = heutiges_datum_utc()
    row = conn.execute(
        "SELECT datum, fehlschlaege, erschoepft FROM groq_exhaustion_status WHERE id = 1"
    ).fetchone()
    war_schon_erschoepft = row is not None and row["datum"] == today and bool(row["erschoepft"])
    fehlschlaege = row["fehlschlaege"] + 1 if row is not None and row["datum"] == today else 1
    erschoepft = fehlschlaege >= schwelle
    conn.execute(
        "INSERT INTO groq_exhaustion_status (id, datum, fehlschlaege, erschoepft) VALUES (1, ?, ?, ?) "
        "ON CONFLICT(id) DO UPDATE SET datum = excluded.datum, fehlschlaege = excluded.fehlschlaege, "
        "erschoepft = excluded.erschoepft",
        (today, fehlschlaege, int(erschoepft)),
    )
    conn.commit()
    if erschoepft and not war_schon_erschoepft:
        logger.warning(
            "Groq: %d Fehlschlaege in Folge am %s - wird fuer den Rest des Tages uebersprungen, "
            "weitere Kandidaten gehen direkt an Mistral/Gemini",
            fehlschlaege, today,
        )


def record_groq_success(conn: sqlite3.Connection) -> None:
    """Setzt den Fehlschlag-Zaehler fuer heute zurueck (ein erfolgreicher
    Call widerlegt eine vermutete Erschoepfung)."""
    today = heutiges_datum_utc()
    conn.execute(
        "INSERT INTO groq_exhaustion_status (id, datum, fehlschlaege, erschoepft) VALUES (1, ?, 0, 0) "
        "ON CONFLICT(id) DO UPDATE SET datum = excluded.datum, fehlschlaege = 0, erschoepft = 0",
        (today,),
    )
    conn.commit()


def get_cash_reserve_synced_at(conn: sqlite3.Connection) -> str | None:
    """Zeitstempel des letzten ERFOLGREICHEN Bitpanda-Sync-Abrufs der Cash-Reserve
    (2026-07-11, Nutzer-Fund) - unabhaengig davon, ob sich der Wert dabei
    tatsaechlich geaendert hat. Grund: Bitpanda sperrt den fuer offene Fusion-
    Limit-Orders reservierten Betrag sofort aus dem Wallet-Guthaben (live
    bestaetigt) - die App bekommt davon nichts mit, bis der naechste manuelle
    Sync laeuft. Ohne diesen Zeitstempel war nicht erkennbar, ob eine angezeigte
    Cash-Reserve noch aktuell oder laengst veraltet ist. None, wenn noch nie
    per Bitpanda-Sync synchronisiert (z.B. nur manuell eingetragen)."""
    row = conn.execute("SELECT value FROM meta WHERE key = 'cash_reserve_synced_at'").fetchone()
    return row["value"] if row and row["value"] is not None else None


def set_cash_reserve_synced_at(conn: sqlite3.Connection, timestamp: str) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('cash_reserve_synced_at', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (timestamp,),
    )
    conn.commit()


def get_bitpanda_holdings_synced_at(conn: sqlite3.Connection) -> str | None:
    """Wann lief der Bitpanda-BESTANDSabgleich zuletzt ERFOLGREICH? (14.09.2026)

    ⚠️⚠️ WARUM ES DIESEN ZEITSTEMPEL GIBT - Befund 2.453-bestand. Die
    Datenfrische nahm `holdings.updated_at` als ,letzter Abruf'. Das wird aber
    nur geschrieben, wenn sich eine MENGE aendert. Ohne Kauf, Verkauf oder
    Stakingaenderung meldete sie nach zwei Tagen ,Job laeuft nicht' - am
    14.09. um 19:54 per Mail, obwohl der Abgleich alle 30 Minuten lief.

    Dasselbe Prinzip wie `cash_reserve_synced_at` seit 11.07.: der Stempel sagt
    ,wann haben wir zuletzt nachgefragt', nicht ,wann hat sich etwas
    geaendert'. Geschrieben am Ende von `sync_from_bitpanda`, also nur, wenn
    alle Abrufe durchliefen. None, wenn es noch keinen solchen Lauf gab."""
    row = conn.execute(
        "SELECT value FROM meta WHERE key = 'bitpanda_holdings_synced_at'").fetchone()
    if not row:
        return None
    wert = row["value"] if hasattr(row, "keys") else row[0]
    return wert if wert is not None else None


def set_bitpanda_holdings_synced_at(conn: sqlite3.Connection, timestamp: str) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('bitpanda_holdings_synced_at', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (timestamp,),
    )
    conn.commit()


def get_hebel_positions_synced_at(conn: sqlite3.Connection) -> str | None:
    """Wann lief der HEBEL-Abgleich mit Bitpanda zuletzt ERFOLGREICH? (15.09.2026)

    ⚠️ Befund 2.453-hebelpos: `hebel_position_last_synced_unix` ist die Zeit der
    letzten TRANSAKTION und steht ohne Handel still - als Frischemass taugt er
    nicht. Dieser Stempel sagt ,wann haben wir zuletzt nachgefragt', dasselbe
    Prinzip wie `bitpanda_holdings_synced_at`. Gesetzt in
    `hebel_abgleich.stempel_setzen`, None ohne erfolgreichen Lauf."""
    row = conn.execute(
        "SELECT value FROM meta WHERE key = 'hebel_positions_synced_at'").fetchone()
    if not row:
        return None
    wert = row["value"] if hasattr(row, "keys") else row[0]
    return wert if wert is not None else None


def set_hebel_positions_synced_at(conn: sqlite3.Connection, timestamp: str) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('hebel_positions_synced_at', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (timestamp,),
    )
    conn.commit()


def insert_price_snapshot(conn: sqlite3.Connection, snap: PriceSnapshot) -> None:
    werte = [snap.symbol, snap.coingecko_id, snap.price_usd, snap.price_eur, snap.market_cap_usd,
             snap.volume_24h_usd, snap.change_24h_pct, snap.fetched_at]
    spalten = "symbol, coingecko_id, price_usd, price_eur, market_cap_usd, volume_24h_usd, change_24h_pct, fetched_at"
    # E-207: die Quelle nur schreiben, wo die Spalte existiert (Kopie ohne `init_db`).
    if any(c[1] == "quelle" for c in conn.execute("PRAGMA table_info(price_cache)").fetchall()):
        werte.append(getattr(snap, "quelle", None))
        spalten += ", quelle"
    conn.execute("INSERT INTO price_cache (%s) VALUES (%s)" % (spalten, ", ".join("?" * len(werte))), werte)
    conn.commit()


def is_history_first_run(conn: sqlite3.Connection) -> bool:
    row = conn.execute(
        "SELECT value FROM meta WHERE key = 'history_backfilled_at'"
    ).fetchone()
    return row is None or row["value"] is None


def mark_history_backfilled(conn: sqlite3.Connection) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('history_backfilled_at', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (_now_iso(),),
    )
    conn.commit()


def upsert_price_history_points(
    conn: sqlite3.Connection, points: list[PriceHistoryPoint]
) -> None:
    """P-10 (gleiches Muster wie upsert_macro_snapshot()): ein Nachladen, das nur
    eine Waehrung abdeckt (z.B. JIT-Refresh, siehe agent/krypto/pipeline.py::
    jit_refresh_asset_historie()), oder ein fehlgeschlagener Einzel-Waehrungs-
    Abruf im taeglichen Job darf die jeweils andere, bereits gespeicherte
    Waehrung nicht mit NULL ueberschreiben - COALESCE behaelt den zuletzt
    bekannten Wert, wenn der neue NULL ist."""
    conn.executemany(
        "INSERT INTO price_history (coingecko_id, date, price_usd, price_eur, fetched_at) "
        "VALUES (?, ?, ?, ?, ?) "
        "ON CONFLICT(coingecko_id, date) DO UPDATE SET "
        "price_usd = COALESCE(excluded.price_usd, price_history.price_usd), "
        "price_eur = COALESCE(excluded.price_eur, price_history.price_eur), "
        "fetched_at = excluded.fetched_at",
        [
            (p.coingecko_id, p.date, p.price_usd, p.price_eur, p.fetched_at)
            for p in points
        ],
    )
    conn.commit()


def get_price_history(
    conn: sqlite3.Connection, coingecko_id: str, min_date: str | None = None
) -> list[PriceHistoryPoint]:
    if min_date is not None:
        rows = conn.execute(
            "SELECT coingecko_id, date, price_usd, price_eur, fetched_at "
            "FROM price_history WHERE coingecko_id = ? AND date >= ? ORDER BY date ASC",
            (coingecko_id, min_date),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT coingecko_id, date, price_usd, price_eur, fetched_at "
            "FROM price_history WHERE coingecko_id = ? ORDER BY date ASC",
            (coingecko_id,),
        ).fetchall()
    return [PriceHistoryPoint(**dict(row)) for row in rows]


def get_last_history_date(conn: sqlite3.Connection, coingecko_id: str) -> str | None:
    row = conn.execute(
        "SELECT MAX(date) AS max_date FROM price_history WHERE coingecko_id = ?",
        (coingecko_id,),
    ).fetchone()
    return row["max_date"] if row else None


def is_ohlc_first_run(conn: sqlite3.Connection) -> bool:
    row = conn.execute(
        "SELECT value FROM meta WHERE key = 'ohlc_backfilled_at'"
    ).fetchone()
    return row is None or row["value"] is None


def mark_ohlc_backfilled(conn: sqlite3.Connection) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('ohlc_backfilled_at', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (_now_iso(),),
    )
    conn.commit()


def _migrate_price_history_ohlc(conn: sqlite3.Connection) -> None:
    """Additiv und idempotent (2026-08-06): `quelle` unterscheidet echte
    Kursabrufe von rekonstruierten Reihen. DEFAULT haelt bestehende Zeilen
    konsistent - alles, was vor dieser Migration geschrieben wurde, IST ein
    echter Abruf."""
    vorhanden = {r["name"] for r in conn.execute("PRAGMA table_info(price_history_ohlc)")}
    if "quelle" not in vorhanden:
        conn.execute("ALTER TABLE price_history_ohlc ADD COLUMN quelle TEXT NOT NULL DEFAULT 'gemessen'")
        conn.commit()


def _migrate_bitpanda_katalog(conn: sqlite3.Connection) -> None:
    """Puffer fuer den Katalog der NEUEN Bitpanda-Schnittstelle (16.09.2026,
    Schritt 61 Stufe 1.1). Additiv und wiederholbar.

    WOFUER: ein voller Abruf kostet 141 Seiten fuer 14.052 Eintraege. Gebraucht
    wird er taeglich hoechstens einmal - fuer die Zuordnung Bitpanda-Position zu
    Watchlist-Symbol (`asset_id`, ISIN; Befund 2.455-bitpanda-zuordnung) und
    spaeter fuer den Listungs-Check (Stufe 4, Befund 2.455-gelistet-katalog).

    ⚠️ DER SCHLUESSEL IST `asset_id`, NICHT DAS SYMBOL: 1.625 Symbole kommen im
    Katalog mehrfach vor (ROL steht als Aktie zweimal, in alter und neuer
    Gruppe)."""
    conn.execute(
        "CREATE TABLE IF NOT EXISTS bitpanda_katalog ("
        "asset_id TEXT PRIMARY KEY, symbol TEXT NOT NULL, name TEXT, "
        "gruppe TEXT, isin TEXT, geholt_am TEXT NOT NULL)")
    conn.execute("CREATE INDEX IF NOT EXISTS idx_bitpanda_katalog_symbol "
                 "ON bitpanda_katalog(symbol)")
    conn.commit()


def _migrate_bitpanda_wallet_saldo(conn: sqlite3.Connection) -> None:
    """Letzter bekannter Saldo je Asset und Wallet aus den Buchungen der NEUEN
    Bitpanda-Schnittstelle (16.09.2026, Schritt 61 Stufe 1.2, Nutzerentscheidung
    E9). Additiv und wiederholbar.

    WARUM EINE TABELLE UND NICHT NUR `/portfolio`: die Portfolio-Liste kennt nur
    ,gesamt' und ,verfuegbar'. Was dazwischen liegt, kann Staking sein, eine
    Hebel-Sicherheit oder ein in einer Order reservierter Coin - nur die
    Buchungen sagen je Wallet (`wallet_owner`), welches. Jede Buchung traegt
    `asset_balance_after`; der juengste Wert je Wallet IST der Saldo (Stufe 0:
    43 von 43 Positionen exakt). Die Tabelle haelt ihn, damit jeder Lauf nur
    die neuen Buchungen holen muss."""
    conn.execute(
        "CREATE TABLE IF NOT EXISTS bitpanda_wallet_saldo ("
        "asset_id TEXT NOT NULL, wallet_owner TEXT NOT NULL, wallet_id TEXT NOT NULL, "
        "saldo REAL NOT NULL, zeitpunkt TEXT NOT NULL, geaendert_am TEXT NOT NULL, "
        "PRIMARY KEY (asset_id, wallet_owner, wallet_id))")
    conn.commit()


def lade_bitpanda_wallet_salden(conn: sqlite3.Connection) -> dict:
    """(asset_id, wallet_owner, wallet_id) -> (saldo, zeitpunkt der Buchung)."""
    _migrate_bitpanda_wallet_saldo(conn)
    return {(r["asset_id"], r["wallet_owner"], r["wallet_id"]): (r["saldo"], r["zeitpunkt"])
            for r in conn.execute(
                "SELECT asset_id, wallet_owner, wallet_id, saldo, zeitpunkt FROM bitpanda_wallet_saldo")}


def speichere_bitpanda_wallet_salden(conn: sqlite3.Connection, salden: dict) -> int:
    """Schreibt Salden - aber nur, wenn die Buchung NICHT AELTER ist als die gespeicherte.

    ⚠️ `asset_balance_after` ist ein ABSOLUTER Stand, keine Differenz: ein
    doppelt gelesener oder ueberlappender Zeitraum schadet nicht, solange der
    juengere Stand gewinnt. Genau darauf beruht die Stunde Ueberlappung beim
    inkrementellen Abruf."""
    _migrate_bitpanda_wallet_saldo(conn)
    jetzt = _now_iso()
    n = 0
    for (aid, owner, wid), (saldo, zeit) in (salden or {}).items():
        cur = conn.execute(
            "INSERT INTO bitpanda_wallet_saldo (asset_id, wallet_owner, wallet_id, saldo, zeitpunkt, geaendert_am) "
            "VALUES (?, ?, ?, ?, ?, ?) ON CONFLICT(asset_id, wallet_owner, wallet_id) DO UPDATE SET "
            "saldo = excluded.saldo, zeitpunkt = excluded.zeitpunkt, geaendert_am = excluded.geaendert_am "
            "WHERE excluded.zeitpunkt >= bitpanda_wallet_saldo.zeitpunkt",
            (aid, owner, wid or "", float(saldo), zeit, jetzt))
        n += cur.rowcount
    conn.commit()
    return n


def vereinheitliche_bitpanda_wallet_zeitpunkte(conn: sqlite3.Connection, umschreiben) -> int:
    """K-BP-3 (10.10.2026): die gespeicherten Zeitpunkte in EINE Schreibweise bringen (`umschreiben(text) -> text`), damit der
    Textvergleich in `speichere_bitpanda_wallet_salden` (`excluded.zeitpunkt >= ...`) wieder stimmt. Gibt die Zahl der Zeilen zurueck."""
    _migrate_bitpanda_wallet_saldo(conn)
    n = 0
    for r in conn.execute("SELECT asset_id, wallet_owner, wallet_id, zeitpunkt FROM bitpanda_wallet_saldo").fetchall():
        neu = umschreiben(r[3])
        if neu and neu != r[3]:
            conn.execute("UPDATE bitpanda_wallet_saldo SET zeitpunkt = ? WHERE asset_id = ? AND wallet_owner = ? AND wallet_id = ?",
                         (neu, r[0], r[1], r[2]))
            n += 1
    conn.commit()
    return n


def get_meta_wert(conn: sqlite3.Connection, schluessel: str) -> str | None:
    row = conn.execute("SELECT value FROM meta WHERE key = ?", (schluessel,)).fetchone()
    return row["value"] if row else None


def set_meta_wert(conn: sqlite3.Connection, schluessel: str, wert: str) -> None:
    conn.execute("INSERT INTO meta (key, value) VALUES (?, ?) "
                 "ON CONFLICT(key) DO UPDATE SET value = excluded.value", (schluessel, wert))
    conn.commit()


def speichere_bitpanda_katalog(conn: sqlite3.Connection, eintraege, geholt_am: str) -> int:
    """Katalog ERSETZEN (nicht ergaenzen) - ein zurueckgezogenes Asset darf nicht
    als Karteileiche weiterleben. Nur bei nicht-leerer Liste, sonst bliebe nach
    einem halben Abruf nichts uebrig."""
    _migrate_bitpanda_katalog(conn)
    zeilen = [(e.asset_id, e.symbol, e.name, e.gruppe, e.isin, geholt_am) for e in eintraege or []]
    if not zeilen:
        return 0
    conn.execute("DELETE FROM bitpanda_katalog")
    conn.executemany(
        "INSERT INTO bitpanda_katalog (asset_id, symbol, name, gruppe, isin, geholt_am) "
        "VALUES (?, ?, ?, ?, ?, ?)", zeilen)
    conn.commit()
    return len(zeilen)


def lade_bitpanda_katalog(conn: sqlite3.Connection) -> dict:
    """asset_id -> KatalogEintrag; leer, wenn noch nie geholt."""
    from api.bitpanda_public import KatalogEintrag

    _migrate_bitpanda_katalog(conn)
    return {r["asset_id"]: KatalogEintrag(asset_id=r["asset_id"], symbol=r["symbol"],
                                          name=r["name"] or "", gruppe=r["gruppe"] or "",
                                          isin=r["isin"])
            for r in conn.execute("SELECT asset_id, symbol, name, gruppe, isin FROM bitpanda_katalog")}


def bitpanda_katalog_stand(conn: sqlite3.Connection) -> str | None:
    """Wann der gepufferte Katalog geholt wurde - None, wenn es keinen gibt."""
    _migrate_bitpanda_katalog(conn)
    row = conn.execute("SELECT MAX(geholt_am) AS m FROM bitpanda_katalog").fetchone()
    return row["m"] if row and row["m"] else None


def _migrate_rohstoff_futures_reihen_umziehen(conn: sqlite3.Connection) -> None:
    """Einmalig: falsch unter dem ETC-Symbol abgelegte Futures-Historie an ihren
    richtigen Platz umziehen (2026-08-06).

    WAS SCHIEF WAR. agent/rohstoff/pipeline.py holte die OHLC-Historie ueber den
    liquiden Futures-Ticker (GC=F, SI=F, HG=F, NG=F) und legte sie UNTER DEM
    ETC-SYMBOL ab. Die Absicht war richtig - der Future hat die saubere Reihe
    fuer die technische Analyse -, die Ablage nicht: alles Nachgelagerte hielt
    die Reihe fuer den ETC. OD7H trug dadurch 4.215,90 USD (Gold-Future je
    Feinunze) statt der echten 18,22 EUR.

    WARUM DAS NICHT WARTEN KANN. Die Zeilen sind nicht bloss unschoen, sie sind
    im selben Auslieferungsstand GEFAEHRLICH: der FX-Fix vom selben Tag holt die
    USD-Symbole zurueck in die Portfolio-Bewertung. Ohne diesen Umzug liefe der
    Gold-Future-Kurs mal 14,02 Einheiten als rund 51.000 EUR Scheinvermoegen in
    ein Portfolio von 6.180 EUR ein - und Z-3, jede Allokationsquote und jede
    Prozentregel waeren unbrauchbar, bis die Rohstoff-Pipeline das naechste Mal
    laeuft. Die Reihenfolge der Jobs darf darueber nicht entscheiden.

    KEIN DATENVERLUST: die Zeilen werden UMGEHAENGT, nicht geloescht - unter
    _ROHSTOFF_FUTURES_<SYM> sind sie genau das, was sie immer waren, und die
    technische Analyse liest sie dort weiter. Unter dem ETC-Symbol entsteht eine
    Luecke, die der naechste Pipeline-Lauf mit der rekonstruierten Reihe fuellt.
    Bis dahin gilt das Symbol als "ohne Kurs" - sichtbar statt falsch.

    IDEMPOTENT: laeuft nur, solange das Zielsymbol leer ist. Ab dem ersten
    Pipeline-Lauf schreibt die Pipeline selbst dorthin, danach ist die Migration
    ein No-op.
    """
    ziel_praefix = "_ROHSTOFF_FUTURES_"
    for symbol in ("OD7N", "OD7H", "OD7C", "OD7L"):
        ziel = f"{ziel_praefix}{symbol}"
        schon_da = conn.execute(
            "SELECT 1 FROM price_history_ohlc WHERE symbol = ? LIMIT 1", (ziel,)
        ).fetchone()
        if schon_da:
            continue
        anzahl = conn.execute(
            "SELECT COUNT(*) AS n FROM price_history_ohlc WHERE symbol = ?", (symbol,)
        ).fetchone()["n"]
        if not anzahl:
            continue
        conn.execute(
            "UPDATE price_history_ohlc SET symbol = ? WHERE symbol = ?", (ziel, symbol)
        )
        conn.commit()
        logger.warning(
            "Migration: %d Kurspunkte von %s nach %s umgehaengt - das war die "
            "Futures-Reihe, nicht der ETC. %s hat bis zum naechsten Pipeline-Lauf "
            "keine eigene Reihe.", anzahl, symbol, ziel, symbol,
        )


def _bereinige_gemessene_etc_punkte(conn: sqlite3.Connection) -> None:
    """Unter einem ETC-Symbol darf NICHTS stehen, was 'gemessen' ist (2026-08-07).

    DER FUND (Notebook-Export vom 07.08.). Die Migration darueber ist bewusst
    idempotent: sie laeuft nur, solange das Zielsymbol leer ist. Das hat eine
    Luecke im UEBERGANG hinterlassen - der alte Prozess lief nach dem Pull noch
    mit altem Code weiter, und sein 07:08-Lauf schrieb noch einmal
    Futures-Kurse unter die ETC-Symbole. Die Migration war da bereits ein
    No-op, die Rekonstruktion um 12:39 fuellte nur bis zum letzten Tag der
    Referenzreihe (06.08.) - der eine Punkt vom 07.08. blieb stehen:

        Symbol   rekonstruiert   gemessen   letzter rek.   letzter gem.   Faktor
        OD7C          62             1           34,63          6,75       5,1
        OD7H          62             1           20,96       4.355,80     207,8
        OD7L          62             1            4,44          2,66       1,7
        OD7N          62             1           52,29         63,98       1,2

    **Die gefaehrliche Haelfte ist die untere.** Bei OD7C/OD7H schlug die
    Plausibilitaetswache an (Faktor > 3) und verwarf die ganze Reihe - sichtbar
    als "91 von 91 Tagen ohne Kurs". OD7L und OD7N liegen mit 1,7 und 1,2
    DARUNTER: dort floss der falsche Kurs still in die Bewertung ein. Genau das
    Muster vom 06.08. - eine Wache faengt den lauten Fall und laesst den leisen
    durch.

    DIE REGEL DAHINTER ist praezise und selbstkorrigierend: die ETC-Reihe wird
    per Definition REKONSTRUIERT (agent/rohstoff/pipeline.py::
    _rekonstruiere_etc_reihe()). Ein Punkt mit quelle='gemessen' unter einem
    ETC-Symbol kann deshalb nur ein Futures-Kurs am falschen Platz sein - egal
    wie er dorthin kam. Anders als die Migration darueber haengt diese Pruefung
    an KEINER Vorbedingung und laeuft bei jedem Start; sie ist ein No-op, sobald
    nichts mehr zu bereinigen ist.
    """
    for symbol in ("OD7N", "OD7H", "OD7C", "OD7L"):
        rows = conn.execute(
            "SELECT date, close FROM price_history_ohlc "
            "WHERE symbol = ? AND quelle = 'gemessen' ORDER BY date",
            (symbol,),
        ).fetchall()
        if not rows:
            continue
        conn.execute(
            "DELETE FROM price_history_ohlc WHERE symbol = ? AND quelle = 'gemessen'",
            (symbol,),
        )
        conn.commit()
        logger.warning(
            "Bereinigung: %d gemessene Kurspunkte unter %s entfernt (%s bis %s, "
            "zuletzt %.4f) - unter einem ETC-Symbol steht ausschliesslich die "
            "rekonstruierte Reihe. Der naechste Pipeline-Lauf fuellt die Luecke.",
            len(rows), symbol, rows[0]["date"], rows[-1]["date"], rows[-1]["close"],
        )


def upsert_ohlc_points(conn: sqlite3.Connection, points: list[OhlcPoint],
                       quelle: str = "gemessen") -> None:
    """`quelle` markiert die Herkunft (2026-08-06). Standard 'gemessen' -
    bestehende Aufrufer bleiben unveraendert korrekt, denn alles was bisher hier
    ankam WAR ein echter Abruf.

    WICHTIG beim Konflikt-Update: `quelle` wird MITGESCHRIEBEN. Wird eine
    rekonstruierte Zeile spaeter durch einen echten Abruf ersetzt, muss die
    Markierung mitwandern - sonst bliebe eine gemessene Zeile faelschlich als
    rekonstruiert stehen (oder umgekehrt, was schlimmer waere)."""
    _migrate_price_history_ohlc(conn)
    conn.executemany(
        "INSERT INTO price_history_ohlc "
        "(symbol, currency, date, open, high, low, close, volume, fetched_at, quelle) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?) "
        "ON CONFLICT(symbol, currency, date) DO UPDATE SET "
        "open = excluded.open, high = excluded.high, low = excluded.low, "
        "close = excluded.close, volume = excluded.volume, "
        "fetched_at = excluded.fetched_at, quelle = excluded.quelle",
        [
            (p.symbol, p.currency, p.date, p.open, p.high, p.low, p.close,
             p.volume, p.fetched_at, quelle)
            for p in points
        ],
    )
    conn.commit()


def get_ohlc_history(
    conn: sqlite3.Connection, symbol: str, currency: str, min_date: str | None = None
) -> list[OhlcPoint]:
    if min_date is not None:
        rows = conn.execute(
            "SELECT symbol, currency, date, open, high, low, close, volume, fetched_at "
            "FROM price_history_ohlc WHERE symbol = ? AND currency = ? AND date >= ? "
            "ORDER BY date ASC",
            (symbol, currency, min_date),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT symbol, currency, date, open, high, low, close, volume, fetched_at "
            "FROM price_history_ohlc WHERE symbol = ? AND currency = ? ORDER BY date ASC",
            (symbol, currency),
        ).fetchall()
    return [OhlcPoint(**dict(row)) for row in rows]


def get_last_ohlc_date(conn: sqlite3.Connection, symbol: str, currency: str) -> str | None:
    row = conn.execute(
        "SELECT MAX(date) AS max_date FROM price_history_ohlc WHERE symbol = ? AND currency = ?",
        (symbol, currency),
    ).fetchone()
    return row["max_date"] if row else None


def get_ohlc_quelle_letzter_punkt(conn: sqlite3.Connection, symbol: str,
                                  currency: str) -> str | None:
    """Herkunft des juengsten Punktes einer Reihe ("gemessen"/"rekonstruiert",
    None wenn es die Reihe nicht gibt). Aufrufer, die eine rekonstruierte Reihe
    anders behandeln muessen als eine gemessene, fragen hier (2026-08-06)."""
    row = conn.execute(
        "SELECT quelle FROM price_history_ohlc WHERE symbol = ? AND currency = ? "
        "ORDER BY date DESC LIMIT 1",
        (symbol, currency),
    ).fetchone()
    return row["quelle"] if row else None


_MACRO_SNAPSHOT_COLUMNS = (
    "date", "btc_dominance_pct", "fear_greed_value", "fear_greed_label", "fetched_at",
) + _MACRO_SNAPSHOT_NEW_COLUMNS


def upsert_macro_snapshot(conn: sqlite3.Connection, snap: MacroSnapshot) -> None:
    """P-10: mehrere Pipeline-Laeufe am selben Tag duerfen sich nicht gegenseitig
    Werte loeschen, nur weil ein einzelner Fetch an diesem Lauf fehlgeschlagen ist
    (z.B. FRED_API_KEY erst spaeter gesetzt, oder ein einzelner Provider kurzzeitig
    down) - COALESCE behaelt den zuletzt bekannten Wert, wenn der neue NULL ist.
    `fetched_at` wird immer aktualisiert (Zeitpunkt des letzten Schreibversuchs)."""
    placeholders = ", ".join("?" for _ in _MACRO_SNAPSHOT_COLUMNS)
    update_clause = ", ".join(
        f"{col} = excluded.{col}" if col == "fetched_at"
        else f"{col} = COALESCE(excluded.{col}, macro_snapshot.{col})"
        for col in _MACRO_SNAPSHOT_COLUMNS
        if col != "date"
    )
    values = [getattr(snap, col) for col in _MACRO_SNAPSHOT_COLUMNS]
    conn.execute(
        f"INSERT INTO macro_snapshot ({', '.join(_MACRO_SNAPSHOT_COLUMNS)}) "
        f"VALUES ({placeholders}) ON CONFLICT(date) DO UPDATE SET {update_clause}",
        values,
    )
    conn.commit()


def get_macro_snapshot_history(conn: sqlite3.Connection, min_date: str | None = None) -> list[MacroSnapshot]:
    columns = ", ".join(_MACRO_SNAPSHOT_COLUMNS)
    if min_date is not None:
        rows = conn.execute(
            f"SELECT {columns} FROM macro_snapshot WHERE date >= ? ORDER BY date ASC",
            (min_date,),
        ).fetchall()
    else:
        rows = conn.execute(f"SELECT {columns} FROM macro_snapshot ORDER BY date ASC").fetchall()
    return [MacroSnapshot(**dict(row)) for row in rows]


def get_latest_macro_snapshot(conn: sqlite3.Connection) -> MacroSnapshot | None:
    columns = ", ".join(_MACRO_SNAPSHOT_COLUMNS)
    row = conn.execute(
        f"SELECT {columns} FROM macro_snapshot ORDER BY date DESC LIMIT 1"
    ).fetchone()
    return MacroSnapshot(**dict(row)) if row else None


_MAKRO_HISTORIE_MONAT_COLUMNS = (
    "monat", "dxy_proxy", "fed_funds_rate", "rendite_10y", "cpi_yoy_prozent",
    "oel_wti", "spx_close", "spx_trend_deviation_std", "btc_close",
)


def upsert_makro_historie_monat(conn: sqlite3.Connection, eintrag: MakroHistorieMonat) -> None:
    """Gleiches COALESCE-Merge-Muster wie upsert_macro_snapshot() - verschiedene
    Quellen (FRED/yfinance/blockchain.com) fuellen unterschiedliche Spalten
    desselben Monats in getrennten Aufrufen (siehe agent/krypto/makro_analog.py),
    ein NULL aus einer Quelle darf einen bereits gesetzten Wert einer anderen
    Quelle nicht ueberschreiben."""
    placeholders = ", ".join("?" for _ in _MAKRO_HISTORIE_MONAT_COLUMNS)
    update_clause = ", ".join(
        f"{col} = COALESCE(excluded.{col}, makro_historie_monat.{col})"
        for col in _MAKRO_HISTORIE_MONAT_COLUMNS
        if col != "monat"
    )
    values = [getattr(eintrag, col) for col in _MAKRO_HISTORIE_MONAT_COLUMNS]
    conn.execute(
        f"INSERT INTO makro_historie_monat ({', '.join(_MAKRO_HISTORIE_MONAT_COLUMNS)}) "
        f"VALUES ({placeholders}) ON CONFLICT(monat) DO UPDATE SET {update_clause}",
        values,
    )
    conn.commit()


def get_makro_historie(conn: sqlite3.Connection) -> list[MakroHistorieMonat]:
    columns = ", ".join(_MAKRO_HISTORIE_MONAT_COLUMNS)
    rows = conn.execute(f"SELECT {columns} FROM makro_historie_monat ORDER BY monat ASC").fetchall()
    return [MakroHistorieMonat(**dict(row)) for row in rows]


def upsert_makro_analog_ergebnis(conn: sqlite3.Connection, ergebnis: MakroAnalogErgebnis) -> None:
    conn.execute(
        "INSERT INTO makro_analog_ergebnis (berechnet_am, ergebnis_json) VALUES (?, ?) "
        "ON CONFLICT(berechnet_am) DO UPDATE SET ergebnis_json = excluded.ergebnis_json",
        (ergebnis.berechnet_am, ergebnis.ergebnis_json),
    )
    conn.commit()


def get_latest_makro_analog_ergebnis(conn: sqlite3.Connection) -> MakroAnalogErgebnis | None:
    row = conn.execute(
        "SELECT berechnet_am, ergebnis_json FROM makro_analog_ergebnis ORDER BY berechnet_am DESC LIMIT 1"
    ).fetchone()
    return MakroAnalogErgebnis(**dict(row)) if row else None


def upsert_kategorie_synthese_ergebnis(conn: sqlite3.Connection, ergebnis: KategorieSyntheseErgebnis) -> None:
    conn.execute(
        "INSERT INTO kategorie_synthese_ergebnis (erstellt_am, kategorie_ergebnisse_json, llm_model) "
        "VALUES (?, ?, ?) ON CONFLICT(erstellt_am) DO UPDATE SET "
        "kategorie_ergebnisse_json = excluded.kategorie_ergebnisse_json, llm_model = excluded.llm_model",
        (ergebnis.erstellt_am, ergebnis.kategorie_ergebnisse_json, ergebnis.llm_model),
    )
    conn.commit()


def get_latest_kategorie_synthese_ergebnis(conn: sqlite3.Connection) -> KategorieSyntheseErgebnis | None:
    row = conn.execute(
        "SELECT erstellt_am, kategorie_ergebnisse_json, llm_model FROM kategorie_synthese_ergebnis "
        "ORDER BY erstellt_am DESC LIMIT 1"
    ).fetchone()
    return KategorieSyntheseErgebnis(**dict(row)) if row else None


_THESE_COLUMNS = (
    "hauptgruppe", "unterkategorie", "richtung", "staerke", "begruendung",
    "pruef_mechanismus", "gesetzt_am", "review_am", "status", "quelle",
)


def _row_to_these(row: sqlite3.Row) -> These:
    return These(**dict(row))


def create_these(conn: sqlite3.Connection, these: These) -> int:
    placeholders = ", ".join("?" for _ in _THESE_COLUMNS)
    values = [getattr(these, col) for col in _THESE_COLUMNS]
    cursor = conn.execute(
        f"INSERT INTO thesen ({', '.join(_THESE_COLUMNS)}) VALUES ({placeholders})", values,
    )
    conn.commit()
    return cursor.lastrowid


def update_these(conn: sqlite3.Connection, these_id: int, these: These) -> None:
    set_clause = ", ".join(f"{col} = ?" for col in _THESE_COLUMNS)
    values = [getattr(these, col) for col in _THESE_COLUMNS] + [these_id]
    conn.execute(f"UPDATE thesen SET {set_clause} WHERE id = ?", values)
    conn.commit()


def set_these_status(conn: sqlite3.Connection, these_id: int, status: str) -> None:
    """Status-Uebergang (aktiv -> erledigt/verworfen) - eigene, kleinere Funktion
    statt immer die komplette These per update_these() neu zu schreiben, analog
    set_hebel_pruefung_erlaubt()."""
    conn.execute("UPDATE thesen SET status = ? WHERE id = ?", (status, these_id))
    conn.commit()


def get_these(conn: sqlite3.Connection, these_id: int) -> These | None:
    columns = ", ".join(("id",) + _THESE_COLUMNS)
    row = conn.execute(f"SELECT {columns} FROM thesen WHERE id = ?", (these_id,)).fetchone()
    return _row_to_these(row) if row else None


def get_aktive_thesen(conn: sqlite3.Connection) -> list[These]:
    columns = ", ".join(("id",) + _THESE_COLUMNS)
    rows = conn.execute(
        f"SELECT {columns} FROM thesen WHERE status = 'aktiv' ORDER BY gesetzt_am DESC"
    ).fetchall()
    return [_row_to_these(row) for row in rows]


def get_alle_thesen(conn: sqlite3.Connection) -> list[These]:
    columns = ", ".join(("id",) + _THESE_COLUMNS)
    rows = conn.execute(f"SELECT {columns} FROM thesen ORDER BY gesetzt_am DESC").fetchall()
    return [_row_to_these(row) for row in rows]


def get_aktive_these_fuer_kategorie(
    conn: sqlite3.Connection, hauptgruppe: str, unterkategorie: str | None = None,
) -> These | None:
    """Liefert die aktive These fuer ein Asset dieser Hauptgruppe/Unterkategorie -
    eine Unterkategorie-spezifische These hat Vorrang vor einer allgemeineren
    Hauptgruppen-These (z.B. eine gezielte These auf 'Halbleiter' vor einer
    allgemeinen These auf 'ganz Technologie'), falls beide gleichzeitig aktiv
    waeren. Gibt None zurueck, wenn keine passende aktive These existiert."""
    columns = ", ".join(("id",) + _THESE_COLUMNS)
    if unterkategorie is not None:
        row = conn.execute(
            f"SELECT {columns} FROM thesen WHERE status = 'aktiv' AND hauptgruppe = ? "
            "AND unterkategorie = ? ORDER BY gesetzt_am DESC LIMIT 1",
            (hauptgruppe, unterkategorie),
        ).fetchone()
        if row:
            return _row_to_these(row)
    row = conn.execute(
        f"SELECT {columns} FROM thesen WHERE status = 'aktiv' AND hauptgruppe = ? "
        "AND unterkategorie IS NULL ORDER BY gesetzt_am DESC LIMIT 1",
        (hauptgruppe,),
    ).fetchone()
    return _row_to_these(row) if row else None


_THESE_AENDERUNGSVORSCHLAG_COLUMNS = (
    "these_id", "hauptgruppe", "unterkategorie", "mechanismus_typ", "vorgeschlagene_richtung",
    "begruendung", "datenstand", "beobachtung_seit", "erkannt_am", "status", "entschieden_am",
)


def _row_to_these_aenderungsvorschlag(row: sqlite3.Row) -> TheseAenderungsvorschlag:
    return TheseAenderungsvorschlag(**dict(row))


def create_these_aenderungsvorschlag(conn: sqlite3.Connection, vorschlag: TheseAenderungsvorschlag) -> int:
    placeholders = ", ".join("?" for _ in _THESE_AENDERUNGSVORSCHLAG_COLUMNS)
    values = [getattr(vorschlag, col) for col in _THESE_AENDERUNGSVORSCHLAG_COLUMNS]
    cursor = conn.execute(
        f"INSERT INTO these_aenderungsvorschlaege ({', '.join(_THESE_AENDERUNGSVORSCHLAG_COLUMNS)}) "
        f"VALUES ({placeholders})", values,
    )
    conn.commit()
    return cursor.lastrowid


def update_these_aenderungsvorschlag(conn: sqlite3.Connection, vorschlag_id: int, vorschlag: TheseAenderungsvorschlag) -> None:
    """Aktualisiert den kompletten Datensatz - genutzt vom taeglichen #333-Job,
    um `beobachtung_seit` unveraendert zu lassen, aber z.B. `begruendung`/
    `datenstand` mit dem neuesten Mechanismus-Stand zu aktualisieren, solange
    die Widerspruchs-Serie noch im Status 'beobachtung' laeuft."""
    set_clause = ", ".join(f"{col} = ?" for col in _THESE_AENDERUNGSVORSCHLAG_COLUMNS)
    values = [getattr(vorschlag, col) for col in _THESE_AENDERUNGSVORSCHLAG_COLUMNS] + [vorschlag_id]
    conn.execute(f"UPDATE these_aenderungsvorschlaege SET {set_clause} WHERE id = ?", values)
    conn.commit()


def set_these_aenderungsvorschlag_status(
    conn: sqlite3.Connection, vorschlag_id: int, status: str, entschieden_am: str | None = None,
) -> None:
    """Status-Uebergang (beobachtung -> offen -> uebernommen/abgelehnt) - eigene,
    kleinere Funktion statt immer den kompletten Vorschlag per
    update_these_aenderungsvorschlag() neu zu schreiben, analog set_these_status()."""
    conn.execute(
        "UPDATE these_aenderungsvorschlaege SET status = ?, entschieden_am = ? WHERE id = ?",
        (status, entschieden_am, vorschlag_id),
    )
    conn.commit()


def get_these_aenderungsvorschlag(conn: sqlite3.Connection, vorschlag_id: int) -> TheseAenderungsvorschlag | None:
    columns = ", ".join(("id",) + _THESE_AENDERUNGSVORSCHLAG_COLUMNS)
    row = conn.execute(
        f"SELECT {columns} FROM these_aenderungsvorschlaege WHERE id = ?", (vorschlag_id,),
    ).fetchone()
    return _row_to_these_aenderungsvorschlag(row) if row else None


def get_aenderungsvorschlag_in_beobachtung(
    conn: sqlite3.Connection, these_id: int,
) -> TheseAenderungsvorschlag | None:
    """Findet den laufenden 'beobachtung'-Entwurf fuer eine These, falls
    vorhanden - der taegliche #333-Job braucht das, um zu entscheiden, ob er
    einen bestehenden Entwurf fortschreibt oder einen neuen anlegt (siehe
    TheseAenderungsvorschlag-Docstring, `beobachtung_seit`). Hoechstens ein
    'beobachtung'-Entwurf gleichzeitig pro These (Aufrufer-Verantwortung)."""
    columns = ", ".join(("id",) + _THESE_AENDERUNGSVORSCHLAG_COLUMNS)
    row = conn.execute(
        f"SELECT {columns} FROM these_aenderungsvorschlaege "
        "WHERE these_id = ? AND status = 'beobachtung' ORDER BY id DESC LIMIT 1",
        (these_id,),
    ).fetchone()
    return _row_to_these_aenderungsvorschlag(row) if row else None


def get_kandidat_in_beobachtung(
    conn: sqlite3.Connection, hauptgruppe: str, unterkategorie: str | None,
) -> TheseAenderungsvorschlag | None:
    """Fall-A-Pendant zu get_aenderungsvorschlag_in_beobachtung() - findet den
    laufenden 'beobachtung'-Entwurf fuer eine Kategorie OHNE bestehende
    aktive These (these_id IS NULL), keyed nach hauptgruppe/unterkategorie
    statt these_id."""
    columns = ", ".join(("id",) + _THESE_AENDERUNGSVORSCHLAG_COLUMNS)
    if unterkategorie is not None:
        row = conn.execute(
            f"SELECT {columns} FROM these_aenderungsvorschlaege WHERE these_id IS NULL AND status = 'beobachtung' "
            "AND hauptgruppe = ? AND unterkategorie = ? ORDER BY id DESC LIMIT 1",
            (hauptgruppe, unterkategorie),
        ).fetchone()
    else:
        row = conn.execute(
            f"SELECT {columns} FROM these_aenderungsvorschlaege WHERE these_id IS NULL AND status = 'beobachtung' "
            "AND hauptgruppe = ? AND unterkategorie IS NULL ORDER BY id DESC LIMIT 1",
            (hauptgruppe,),
        ).fetchone()
    return _row_to_these_aenderungsvorschlag(row) if row else None


def get_letzter_entschiedener_vorschlag(
    conn: sqlite3.Connection, these_id: int | None, hauptgruppe: str, unterkategorie: str | None,
) -> TheseAenderungsvorschlag | None:
    """Findet den zuletzt entschiedenen (uebernommen/abgelehnt) Vorschlag - fuer
    die Cooldown-Regel nach einer Ablehnung (Kategorie_Basisinformationen_
    Release2.md Abschnitt 15, siehe agent/kategorie_vorschlaege.py)."""
    columns = ", ".join(("id",) + _THESE_AENDERUNGSVORSCHLAG_COLUMNS)
    if these_id is not None:
        row = conn.execute(
            f"SELECT {columns} FROM these_aenderungsvorschlaege WHERE these_id = ? "
            "AND status IN ('uebernommen', 'abgelehnt') ORDER BY entschieden_am DESC LIMIT 1",
            (these_id,),
        ).fetchone()
    elif unterkategorie is not None:
        row = conn.execute(
            f"SELECT {columns} FROM these_aenderungsvorschlaege WHERE these_id IS NULL "
            "AND hauptgruppe = ? AND unterkategorie = ? AND status IN ('uebernommen', 'abgelehnt') "
            "ORDER BY entschieden_am DESC LIMIT 1",
            (hauptgruppe, unterkategorie),
        ).fetchone()
    else:
        row = conn.execute(
            f"SELECT {columns} FROM these_aenderungsvorschlaege WHERE these_id IS NULL "
            "AND hauptgruppe = ? AND unterkategorie IS NULL AND status IN ('uebernommen', 'abgelehnt') "
            "ORDER BY entschieden_am DESC LIMIT 1",
            (hauptgruppe,),
        ).fetchone()
    return _row_to_these_aenderungsvorschlag(row) if row else None


def get_offene_aenderungsvorschlaege(conn: sqlite3.Connection) -> list[TheseAenderungsvorschlag]:
    """Fuer die Schwerpunkte-Tab-Anzeige (Transparenz-Prinzip, Abschnitt 13) -
    nur Vorschlaege, die die Persistenzschwelle bereits erreicht haben und auf
    eine Nutzer-Entscheidung warten."""
    columns = ", ".join(("id",) + _THESE_AENDERUNGSVORSCHLAG_COLUMNS)
    rows = conn.execute(
        f"SELECT {columns} FROM these_aenderungsvorschlaege WHERE status = 'offen' ORDER BY erkannt_am DESC"
    ).fetchall()
    return [_row_to_these_aenderungsvorschlag(row) for row in rows]


def delete_these_aenderungsvorschlag(conn: sqlite3.Connection, vorschlag_id: int) -> None:
    """Bricht eine 'beobachtung'-Serie vorzeitig ab (Mechanismus stuetzt die
    These wieder oder wird neutral) - echtes Loeschen statt Status-Uebergang,
    da ein abgebrochener Beobachtungs-Entwurf kein Audit-Wert hat (im
    Unterschied zu 'offen'/'uebernommen'/'abgelehnt', die als Historie
    bleiben) - ein neuer Entwurf startet bei erneutem Widerspruch neu bei
    `beobachtung_seit` = jetzt."""
    conn.execute("DELETE FROM these_aenderungsvorschlaege WHERE id = ?", (vorschlag_id,))
    conn.commit()


_SIGNAL_COLUMNS = (
    "symbol", "created_at", "pipeline_version", "action", "confidence_pct",
    "short_reasoning", "long_reasoning_technisch", "long_reasoning_fundamental",
    "long_reasoning_makro", "position_size_usd", "position_size_eur", "position_size_note",
    "entry_usd", "entry_eur", "stop_loss_usd", "stop_loss_eur", "take_profit_usd",
    "take_profit_eur", "entry_usd_von", "entry_usd_bis", "entry_eur_von", "entry_eur_bis",
    "stop_loss_usd_von", "stop_loss_usd_bis", "stop_loss_eur_von", "stop_loss_eur_bis",
    "take_profit_usd_von", "take_profit_usd_bis", "take_profit_eur_von", "take_profit_eur_bis",
    "holding_duration", "holding_duration_reason",
    "halte_kriterium_bucket", "halte_kriterium_ziel_preis_usd", "halte_kriterium_ziel_preis_eur",
    "halte_kriterium_ziel_datum", "halte_kriterium_bedingung_text", "halte_kriterium_reasoning",
    "top_grund_1_kategorie", "top_grund_1_text", "top_grund_2_kategorie", "top_grund_2_text",
    "top_grund_3_kategorie", "top_grund_3_text", "top_grund_4_kategorie", "top_grund_4_text",
    "top_grund_5_kategorie", "top_grund_5_text",
    "key_risks_text", "regime", "regime_source", "forecast_bull_text", "forecast_bull_prob_pct",
    "forecast_base_text", "forecast_base_prob_pct", "forecast_bear_text",
    "forecast_bear_prob_pct", "tauschen_target_symbol", "gate_passed", "gate_reason",
    "risk_veto", "risk_veto_reason", "facts_json", "groq_raw_response", "groq_model",
    "tranchen_json",
    "cash_reserve_ziel_btc_usd", "cash_reserve_ziel_eth_usd", "cash_reserve_ziel_gesamt_usd",
    "cash_reserve_ziel_begruendung", "gegenargument", "cash_veto", "cash_veto_reason",
    "risikofaktoren_json", "fazit_folgen", "fazit_kurzfazit", "fazit_konsistenz_hinweis",
    "mindestziel_usd", "mindestziel_eur", "mindestziel_zeitraum_tage_geschaetzt",
    "ist_reines_llm_halten", "original_action", "war_re_evaluierung_faellig",
)


def insert_signal(conn: sqlite3.Connection, signal: Signal) -> int:
    placeholders = ", ".join("?" for _ in _SIGNAL_COLUMNS)
    values = [
        int(getattr(signal, col))
        if col in ("gate_passed", "risk_veto", "cash_veto", "ist_reines_llm_halten", "war_re_evaluierung_faellig")
        else getattr(signal, col)
        for col in _SIGNAL_COLUMNS
    ]
    cursor = conn.execute(
        f"INSERT INTO signals ({', '.join(_SIGNAL_COLUMNS)}) VALUES ({placeholders})",
        values,
    )
    conn.commit()
    return cursor.lastrowid


def _row_to_signal(row: sqlite3.Row) -> Signal:
    data = dict(row)
    data["gate_passed"] = bool(data["gate_passed"])
    data["risk_veto"] = bool(data["risk_veto"])
    data["cash_veto"] = bool(data["cash_veto"]) if data.get("cash_veto") is not None else False
    data["ist_reines_llm_halten"] = bool(data.get("ist_reines_llm_halten") or False)
    data["war_re_evaluierung_faellig"] = bool(data.get("war_re_evaluierung_faellig") or False)
    if data["umgesetzt"] is not None:
        data["umgesetzt"] = bool(data["umgesetzt"])
    # ⚠️ NUR FELDER, DIE `Signal` KENNT (19.08.2026).
    #
    # Vorher ging die ganze Zeile als `Signal(**data)` hinein - eine NEUE
    # Spalte in der Tabelle liess damit den LESEPFAD abstuerzen, nicht das
    # Schreiben. Genau so ist er nach der Migration schon einmal tot
    # gewesen: `Signal` fehlten fuenfzehn Felder, und niemand hat es beim
    # Anlegen der Spalten gemerkt.
    #
    # Eine Spalte, die `Signal` nicht kennt, ist kein Fehler - sie gehoert
    # einer anderen Auswertung. Sie stillschweigend fallen zu lassen ist
    # richtig; an ihr die Zeile zu verlieren waere es nicht.
    import dataclasses as _dc

    _bekannt = {f.name for f in _dc.fields(Signal)}
    return Signal(**{k: v for k, v in data.items() if k in _bekannt})


def get_latest_signal(conn: sqlite3.Connection, symbol: str) -> Signal | None:
    row = conn.execute(
        "SELECT * FROM signals WHERE symbol = ? ORDER BY created_at DESC LIMIT 1",
        (symbol,),
    ).fetchone()
    return _row_to_signal(row) if row else None


def get_latest_regime_from_signals(conn: sqlite3.Connection) -> tuple[str, str, str] | None:
    """Regime/regime_source sind pro Pipeline-Lauf ueber alle Symbole identisch
    (agent/krypto/pipeline.py::compute_current_regime() wird einmal je Lauf
    aufgerufen) - das zuletzt erzeugte Signal, egal welches Symbol, traegt daher
    den zuletzt bekannten Regime-Stand. Reiner Lesezugriff fuer die passive
    Regime-Status-Anzeige (2026-07-17), kein neuer Live-Recompute."""
    row = conn.execute(
        "SELECT regime, regime_source, created_at FROM signals "
        "WHERE regime IS NOT NULL ORDER BY created_at DESC LIMIT 1"
    ).fetchone()
    if row is None:
        return None
    return row["regime"], row["regime_source"], row["created_at"]


def get_latest_real_signal_per_symbol(conn: sqlite3.Connection) -> dict[str, Signal]:
    """Neuestes Signal je Symbol MIT echter Groq-Analyse (Batch-Signal-
    Berechnung, 2026-07-13, siehe agent/krypto/signal_batch.py) -
    groq_raw_response IS NOT NULL statt gate_passed, da der
    AnalystResponseInvalid-Fallback-Pfad gate_passed=True setzt, OHNE dass
    tatsaechlich eine Groq-Antwort vorliegt (siehe analyst.py::
    call_groq_for_signal()). Ein Self-Join statt einer Schleife ueber
    get_latest_signal() pro Symbol, da hier alle Watchlist-Symbole auf
    einmal gebraucht werden."""
    rows = conn.execute(
        """
        SELECT s.* FROM signals s
        INNER JOIN (
            SELECT symbol, MAX(created_at) AS max_created_at
            FROM signals
            WHERE groq_raw_response IS NOT NULL
            GROUP BY symbol
        ) latest ON s.symbol = latest.symbol AND s.created_at = latest.max_created_at
        """
    ).fetchall()
    return {row["symbol"]: _row_to_signal(row) for row in rows}


def count_real_signals_today(conn: sqlite3.Connection, erlaubte_symbole: set[str] | None = None) -> int:
    """Fuer die gemeinsame Tagesbudget-Pruefung der Batch-Signal-Berechnung
    (2026-07-13, siehe agent/krypto/signal_batch.py) - zaehlt echte
    Groq-Analysen seit Mitternacht UTC (gleiche Zeitzone wie created_at
    ueberall in der DB). Zaehlt automatisch AUCH Einzel-Klicks ueber den
    bestehenden "Signal berechnen"-Button mit, da beide Wege in dieselbe
    signals-Tabelle schreiben - kein separater Zaehler noetig.

    `erlaubte_symbole` (2026-07-18, LLM-Budget-Konsistenzpruefung): diese
    Funktion war urspruenglich implizit Krypto-only (nur Krypto+gelegentlich
    manuell geklicktes Aktien schrieb in `signals`), wurde aber seit dem
    automatischen Multi-Asset-Batch (Aktien/Rohstoffe/Hedge/Themen-ETF, alle
    12h) STILLSCHWEIGEND durch dessen Signale mitgezaehlt - verfaelscht das
    Krypto-spezifische Tagesbudget (taegliches_budget_gesamt, kalibriert auf
    Kryptos Hebel/Marktscan/Spot-System) an allen 3 Aufrufstellen
    (signal_batch.py, remote/status.py, ui/marktscan_view.py). None (Default)
    = ungefiltert, wie bisher - fuer Aufrufer, die bewusst weiterhin alle
    Assetklassen zusammen zaehlen wollen."""
    today_utc_midnight = datetime.now(timezone.utc).strftime("%Y-%m-%dT00:00:00")
    if erlaubte_symbole is not None:
        if not erlaubte_symbole:
            return 0
        placeholders = ", ".join("?" for _ in erlaubte_symbole)
        row = conn.execute(
            f"SELECT COUNT(*) AS n FROM signals WHERE groq_raw_response IS NOT NULL "
            f"AND created_at >= ? AND symbol IN ({placeholders})",
            (today_utc_midnight, *erlaubte_symbole),
        ).fetchone()
        return row["n"]
    row = conn.execute(
        "SELECT COUNT(*) AS n FROM signals WHERE groq_raw_response IS NOT NULL AND created_at >= ?",
        (today_utc_midnight,),
    ).fetchone()
    return row["n"]


def get_signal_by_id(conn: sqlite3.Connection, signal_id: int) -> Signal | None:
    row = conn.execute("SELECT * FROM signals WHERE id = ?", (signal_id,)).fetchone()
    return _row_to_signal(row) if row else None


def update_signal_umsetzung(
    conn: sqlite3.Connection,
    signal_id: int,
    umgesetzt: bool,
    umgesetzt_menge: float | None = None,
    umgesetzt_preis_usd: float | None = None,
) -> None:
    """Nachtraegliche Umsetzungs-Rueckmeldung (Nutzer-Idee 2026-07-07, umgesetzt
    2026-07-09) - signals bleibt Append-only fuer neue Pipeline-Laeufe, dies ist ein
    gezieltes Update EINER bestehenden Zeile, kein neuer Insert. Menge/Preis bleiben
    optional (koennen None bleiben, auch wenn umgesetzt=True)."""
    conn.execute(
        "UPDATE signals SET umgesetzt = ?, umgesetzt_am = ?, umgesetzt_menge = ?, "
        "umgesetzt_preis_usd = ? WHERE id = ?",
        (int(umgesetzt), _now_iso(), umgesetzt_menge, umgesetzt_preis_usd, signal_id),
    )
    conn.commit()


def update_signal_outcome(
    conn: sqlite3.Connection,
    signal_id: int,
    status: str,
    entschieden_am: str | None = None,
    realisiertes_crv: float | None = None,
    datenquelle: str | None = None,
    max_realisiertes_crv: float | None = None,
    mindestziel_erreicht_am: str | None = None,
    # E1 (22.08.2026): wurde die Einstiegszone je beruehrt?
    # 1 = ja, 0 = nein, None = nicht geprueft (Altzeilen und Signale ohne
    # Zone). ⚠️ None IST NICHT 0 - die bestehenden Zeilen tragen dazu keine
    # Aussage, und sie als "nicht erreicht" zu lesen waere eine erfundene
    # Tatsache. Jede Auswertung muss die drei Werte trennen.
    einstieg_erreicht: int | None = None,
) -> None:
    """Backward-Tracking-Ergebnis (2026-07-10, Selbstverifikations-Vision Schritt 2,
    siehe agent/krypto/backward_tracking.py) - wie update_signal_umsetzung() ein
    gezieltes Update EINER bestehenden Zeile, signals bleibt fuer neue Pipeline-
    Laeufe weiterhin Append-only.

    max_realisiertes_crv/mindestziel_erreicht_am (2026-07-27, Mindestziel-/MFE-
    Tracking - siehe project_performance_messung_backtracking_expertenanalyse.md):
    unabhaengig vom finalen outcome_status - selbst ein spaeter per Stop-Loss/
    Ueberholt/Abgelaufen aufgeloestes Signal kann zwischenzeitlich die
    Mindestziel-Schwelle erreicht haben (Maximum Favorable Excursion)."""
    conn.execute(
        "UPDATE signals SET outcome_status = ?, outcome_geprueft_am = ?, "
        "outcome_entschieden_am = ?, outcome_realisiertes_crv = ?, "
        "outcome_datenquelle = ?, outcome_max_realisiertes_crv = ?, "
        "outcome_mindestziel_erreicht_am = ?, "
        # ⚠️ NUR SETZEN, WENN ETWAS BEKANNT IST. COALESCE laesst den
        # bestehenden Wert stehen, wenn None uebergeben wird - sonst
        # loeschte ein spaeterer Lauf ohne Zonenkenntnis eine bereits
        # festgestellte Tatsache.
        "einstieg_erreicht = COALESCE(?, einstieg_erreicht) WHERE id = ?",
        (
            status, _now_iso(), entschieden_am, realisiertes_crv, datenquelle,
            max_realisiertes_crv, mindestziel_erreicht_am, einstieg_erreicht,
            signal_id,
        ),
    )
    conn.commit()


def update_signal_veto_shadow_outcome(
    conn: sqlite3.Connection,
    signal_id: int,
    status: str,
    entschieden_am: str | None = None,
    realisiertes_crv: float | None = None,
    max_realisiertes_crv: float | None = None,
    mindestziel_erreicht_am: str | None = None,
) -> None:
    """Wie update_signal_outcome(), aber fuer den Veto-Schatten-Zweig (2026-07-28,
    siehe _SIGNAL_VETO_SHADOW_NEW_COLUMNS-Docstring) - trackt Signale, deren
    action nach einem Risk-Gate-Veto auf HALTEN zurueckgestuft wurde, damit
    diese hypothetischen Trade-Vorschlaege nicht aus der Performance-Betrachtung
    verschwinden. Bewusst KEIN datenquelle-Parameter (siehe Docstring dort)."""
    conn.execute(
        "UPDATE signals SET veto_outcome_status = ?, veto_outcome_geprueft_am = ?, "
        "veto_outcome_entschieden_am = ?, veto_outcome_realisiertes_crv = ?, "
        "veto_outcome_max_realisiertes_crv = ?, veto_outcome_mindestziel_erreicht_am = ? "
        "WHERE id = ?",
        (
            status, _now_iso(), entschieden_am, realisiertes_crv,
            max_realisiertes_crv, mindestziel_erreicht_am, signal_id,
        ),
    )
    conn.commit()


def update_signal_selbst_halten_outcome(
    conn: sqlite3.Connection,
    signal_id: int,
    status: str,
    entschieden_am: str | None = None,
    realisiertes_crv: float | None = None,
    max_realisiertes_crv: float | None = None,
    mindestziel_erreicht_am: str | None = None,
) -> None:
    """Wie update_signal_veto_shadow_outcome(), aber fuer den Zweig "selbst
    gewaehltes HALTEN" (2026-07-31, siehe _SIGNAL_SELBST_HALTEN_NEW_COLUMNS-
    Docstring) - trackt Signale, deren `action` bereits von sich aus (kein
    Gate/Veto) HALTEN war, aber trotzdem eine hypothetische Zone traegt."""
    conn.execute(
        "UPDATE signals SET selbst_halten_outcome_status = ?, "
        "selbst_halten_outcome_geprueft_am = ?, selbst_halten_outcome_entschieden_am = ?, "
        "selbst_halten_outcome_realisiertes_crv = ?, selbst_halten_outcome_max_realisiertes_crv = ?, "
        "selbst_halten_outcome_mindestziel_erreicht_am = ? WHERE id = ?",
        (
            status, _now_iso(), entschieden_am, realisiertes_crv,
            max_realisiertes_crv, mindestziel_erreicht_am, signal_id,
        ),
    )
    conn.commit()


def get_signal_history(conn: sqlite3.Connection, symbol: str, limit: int = 20) -> list[Signal]:
    rows = conn.execute(
        "SELECT * FROM signals WHERE symbol = ? ORDER BY created_at DESC LIMIT ?",
        (symbol, limit),
    ).fetchall()
    return [_row_to_signal(row) for row in rows]


_MARKTSCAN_COLUMNS = (
    "coingecko_id", "symbol", "name", "discovered_at", "discovery_source", "scan_run_id",
    "filter_a_bestanden", "tier", "market_cap_usd", "volume_24h_usd", "vol_marktkap_ratio",
    "alter_tage_geschaetzt", "alter_tage_quelle", "filter_a_begruendung", "bitpanda_gelistet",
    "price_usd", "price_eur", "change_24h_pct", "score_technik", "score_fundamental",
    "score_momentum", "score_kontext_makro", "signale_technik_json", "signale_fundamental_json",
    "signale_momentum_json", "signale_kontext_json", "score_gesamt", "gewichte_json",
    "regime_bei_scan", "einstufung", "einstufung_begruendung", "small_cap_budget_hinweis",
    "groq_kurzbegruendung", "groq_langbegruendung_json", "groq_generiert_am", "status",
    "status_geaendert_am",
)


def upsert_marktscan_candidate(conn: sqlite3.Connection, candidate: MarktscanCandidate) -> int:
    """Ein Kandidat kann innerhalb EINES Scan-Laufs ueber mehrere Quellen (Trending
    UND Top-Gainers) gefunden werden - `ON CONFLICT` merged das dann, statt einen
    Fehler zu werfen. `status`/`status_geaendert_am` werden hier NICHT ueberschrieben
    (siehe `update_marktscan_candidate_status()`) - ein zweiter Scoring-Durchlauf
    innerhalb desselben Laufs darf einen bereits gesetzten Nutzer-Status nicht
    zuruecksetzen. Cross-Lauf-Duplikat-Unterdrueckung (bereits abgelehnte/uebernommene
    Coins nicht erneut anzeigen) ist bewusst NICHT hier, sondern Aufgabe von
    agent/krypto/marktscan.py (andere scan_run_id = andere Zeile, kein UNIQUE-Konflikt)."""
    placeholders = ", ".join("?" for _ in _MARKTSCAN_COLUMNS)
    update_clause = ", ".join(
        f"{col} = excluded.{col}"
        for col in _MARKTSCAN_COLUMNS
        if col not in ("coingecko_id", "scan_run_id", "status", "status_geaendert_am")
    )
    values = []
    for col in _MARKTSCAN_COLUMNS:
        value = getattr(candidate, col)
        if col == "filter_a_bestanden":
            value = int(value)
        elif col == "bitpanda_gelistet" and value is not None:
            value = int(value)
        values.append(value)
    cursor = conn.execute(
        f"INSERT INTO marktscan_candidates ({', '.join(_MARKTSCAN_COLUMNS)}) "
        f"VALUES ({placeholders}) "
        f"ON CONFLICT(coingecko_id, scan_run_id) DO UPDATE SET {update_clause}",
        values,
    )
    conn.commit()
    return cursor.lastrowid


def _row_to_marktscan_candidate(row: sqlite3.Row) -> MarktscanCandidate:
    data = dict(row)
    data["filter_a_bestanden"] = bool(data["filter_a_bestanden"])
    if data.get("bitpanda_gelistet") is not None:
        data["bitpanda_gelistet"] = bool(data["bitpanda_gelistet"])
    return MarktscanCandidate(**data)


def get_marktscan_candidates(
    conn: sqlite3.Connection, status: str | None = None, limit: int = 200
) -> list[MarktscanCandidate]:
    if status is not None:
        rows = conn.execute(
            "SELECT * FROM marktscan_candidates WHERE status = ? ORDER BY discovered_at DESC LIMIT ?",
            (status, limit),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM marktscan_candidates ORDER BY discovered_at DESC LIMIT ?", (limit,)
        ).fetchall()
    return [_row_to_marktscan_candidate(row) for row in rows]


def get_pending_marktscan_kaufkandidaten(conn: sqlite3.Connection) -> list[MarktscanCandidate]:
    """Fuer den Budget-Allocator (agent/krypto/budget_allocator.py, 2026-07-14) -
    NICHT `get_marktscan_candidates(status=...)` verwenden, `status` ist die
    NUTZER-Lifecycle-Spalte ('neu'|'nutzer_behalten_manuell_uebernommen'|
    'nutzer_verworfen'), keine Scoring-Klassifikation. Neuester Eintrag je
    `coingecko_id` mit `einstufung='kaufkandidat' AND status='neu' AND
    groq_generiert_am IS NULL` (noch keine echte Begruendung erhalten),
    Self-Join analog get_pending_hebel_candidates(), sortiert nach
    score_gesamt DESC (Tier-2-Prioritaet)."""
    rows = conn.execute(
        """
        SELECT c.* FROM marktscan_candidates c
        INNER JOIN (
            SELECT coingecko_id, MAX(discovered_at) AS max_discovered_at
            FROM marktscan_candidates
            WHERE einstufung = 'kaufkandidat' AND status = 'neu' AND groq_generiert_am IS NULL
            GROUP BY coingecko_id
        ) latest
        ON c.coingecko_id = latest.coingecko_id AND c.discovered_at = latest.max_discovered_at
        WHERE c.einstufung = 'kaufkandidat' AND c.status = 'neu' AND c.groq_generiert_am IS NULL
        ORDER BY c.score_gesamt DESC
        """
    ).fetchall()
    return [_row_to_marktscan_candidate(row) for row in rows]


def get_latest_marktscan_writeup_at(conn: sqlite3.Connection, coingecko_id: str) -> str | None:
    """Fuer den Budget-Allocator-Cooldown (2026-07-14): `groq_generiert_am`
    IS NULL auf der neuesten Zeile (siehe get_pending_marktscan_kaufkandidaten())
    verhindert NICHT, dass ein Coin bei einem FRUEHEREN scan_run bereits eine
    Begruendung bekam - jeder neue Scan-Lauf legt eine neue Zeile an
    (UNIQUE(coingecko_id, scan_run_id)). Dieser Query sucht ueber ALLE Zeilen
    dieses Coins den zuletzt gesetzten Zeitstempel, unabhaengig vom scan_run_id."""
    row = conn.execute(
        "SELECT MAX(groq_generiert_am) AS letzter FROM marktscan_candidates "
        "WHERE coingecko_id = ? AND groq_generiert_am IS NOT NULL",
        (coingecko_id,),
    ).fetchone()
    return row["letzter"] if row else None


def count_real_llm_calls_today_by_provider(conn: sqlite3.Connection, provider_prefix: str) -> int:
    """Echter, providerspezifischer Tages-Zaehler (2026-07-14) - ersetzt den
    kaputten In-Memory-Zaehler in agent/krypto/budget_allocator.py
    (`cerebras_verbraucht` wurde bei JEDEM 15-Min-Lauf auf 0 zurueckgesetzt,
    eine echte Tagesgrenze konnte so nie greifen). Zaehlt ueber ALLE DREI
    Signal-erzeugenden Tabellen (hebel_signals/signals/marktscan_candidates),
    deren Provider-Spalte mit `provider_prefix` beginnt (z.B. "cerebras:",
    "gemini:") - Kern-Prinzip: jeder Anbieter soll so oft benutzt werden, wie
    sein ECHTES Kontingent hergibt, nicht durch einen Buchfuehrungs-Bug
    unbegrenzt zugelassen oder faelschlich blockiert werden."""
    today_utc_midnight = datetime.now(timezone.utc).strftime("%Y-%m-%dT00:00:00")
    like_pattern = f"{provider_prefix}%"
    total = 0
    for table, column in (
        ("hebel_signals", "llm_model"),
        ("signals", "groq_model"),
        ("marktscan_candidates", "llm_model"),
    ):
        row = conn.execute(
            f"SELECT COUNT(*) AS n FROM {table} WHERE {column} LIKE ? AND created_at >= ?"
            if table != "marktscan_candidates"
            else f"SELECT COUNT(*) AS n FROM {table} WHERE {column} LIKE ? AND groq_generiert_am >= ?",
            (like_pattern, today_utc_midnight),
        ).fetchone()
        total += row["n"]
    return total


def count_real_marktscan_writeups_today(conn: sqlite3.Connection) -> int:
    """Fuer den Budget-Allocator, analog count_real_signals_today()/
    count_real_hebel_signals_today() - zaehlt echte Groq/Cerebras-Begruendungen
    (`groq_generiert_am` gesetzt) seit Mitternacht UTC, unabhaengig ob durch
    den manuellen Button oder den Allocator ausgeloest (beide schreiben in
    dieselbe Spalte)."""
    today_utc_midnight = datetime.now(timezone.utc).strftime("%Y-%m-%dT00:00:00")
    row = conn.execute(
        "SELECT COUNT(*) AS n FROM marktscan_candidates WHERE groq_generiert_am IS NOT NULL AND groq_generiert_am >= ?",
        (today_utc_midnight,),
    ).fetchone()
    return row["n"]


def get_latest_marktscan_status_by_coingecko_id(conn: sqlite3.Connection, coingecko_id: str) -> str | None:
    """Fuer den Cross-Lauf-Duplikat-Check (agent/krypto/marktscan.py): letzter bekannter
    Status dieses Coins ueber ALLE frueheren Scan-Laeufe hinweg, nicht auf den
    aktuellen scan_run_id beschraenkt."""
    row = conn.execute(
        "SELECT status FROM marktscan_candidates WHERE coingecko_id = ? "
        "ORDER BY discovered_at DESC LIMIT 1",
        (coingecko_id,),
    ).fetchone()
    return row["status"] if row else None


def has_pending_marktscan_kaufkandidat(conn: sqlite3.Connection, coingecko_id: str) -> bool:
    """BUGFIX (2026-07-21, Nutzer-Fund "immer dieselben Coins" - APE/EIGEN
    bekamen am 2026-07-09 8 frische 'neu'-Zeilen innerhalb weniger Stunden,
    bevor der Nutzer reagierte): existenzielle Pruefung, ob fuer diesen Coin
    IRGENDWO in der Historie bereits eine unbearbeitete Kaufkandidat-Zeile
    (status='neu', einstufung='kaufkandidat') liegt - unabhaengig davon, ob
    das die zeitlich neueste Zeile ist (ein spaeterer Scan kann denselben
    Coin z.B. als 'kein_treffer' neu bewerten, waehrend die AELTERE
    Kaufkandidat-Zeile immer noch unbearbeitet wartet). Fuer
    marktscan.py::_duplicate_should_skip() - verhindert, dass derselbe,
    laengst entdeckte Coin bei jedem der zwei taeglichen Scan-Laeufe erneut
    dupliziert wird, waehrend die bestehende Zeile in Ruhe weiterwartet."""
    row = conn.execute(
        "SELECT 1 FROM marktscan_candidates WHERE coingecko_id = ? "
        "AND status = 'neu' AND einstufung = 'kaufkandidat' LIMIT 1",
        (coingecko_id,),
    ).fetchone()
    return row is not None


def get_letzter_marktscan_verfall_am(conn: sqlite3.Connection, coingecko_id: str) -> str | None:
    """Ergaenzung zum obigen Fix: der juengste Zeitpunkt, zu dem eine
    Kaufkandidat-Zeile dieses Coins verfallen ist (status='verfallen') -
    fuer eine kurze Abklingzeit (siehe marktscan.py::_duplicate_should_skip()),
    damit ein gerade erst verfallener Coin nicht sofort beim naechsten
    Scan-Lauf wieder auftaucht, aber nach Ablauf der Abklingzeit eine neue
    Chance bekommt (Marktlage kann sich geaendert haben)."""
    row = conn.execute(
        "SELECT MAX(status_geaendert_am) AS letzter FROM marktscan_candidates "
        "WHERE coingecko_id = ? AND status = 'verfallen' AND einstufung = 'kaufkandidat'",
        (coingecko_id,),
    ).fetchone()
    return row["letzter"] if row and row["letzter"] else None


def get_marktscan_sichtung_position(conn: sqlite3.Connection, coingecko_id: str) -> int:
    """Reifegrad-Baustein (2026-07-30, siehe agent/krypto/marktscan.py::
    score_momentum()-Nachtrag "Streak-Malus" - per Backtest gegen 70 Coins mit
    >= 4 Tages-Sichtungen bestaetigt: Win-Rate der anschliessenden
    Kursentwicklung faellt monoton von 57% bei der 3. Sichtung auf 36% bei der
    5., jeweils ohne Symbol-Konzentrations-Problem). Anzahl distinkter
    Kalendertage (UTC), an denen dieser Coin bereits als Marktscan-Kandidat
    entdeckt wurde (unabhaengig von Einstufung/Status), + 1 fuer die aktuelle,
    noch nicht gespeicherte Sichtung. `DATE()` versteht die hier verwendeten
    ISO8601-Zeitstempel (inkl. Mikrosekunden/Offset) direkt, live geprueft."""
    row = conn.execute(
        "SELECT COUNT(DISTINCT DATE(discovered_at)) AS n FROM marktscan_candidates WHERE coingecko_id = ?",
        (coingecko_id,),
    ).fetchone()
    return (row["n"] if row and row["n"] else 0) + 1


def get_marktscan_sichtungs_zeitspanne_bis_n(
    conn: sqlite3.Connection, coingecko_id: str, n: int = 3
) -> float | None:
    """Erfolgsmessung Mail 2 (2026-07-30, Watchlist-"heiss"): Stunden zwischen der 1.
    und der n-ten distinkten Kalendertag-Sichtung dieses Coins. Ergaenzt
    get_marktscan_sichtung_position() (zaehlt nur die Anzahl) um die Zeitdimension -
    `None` falls noch keine `n` distinkten Sichtungs-Tage existieren. Nimmt je
    Kalendertag den FRUEHESTEN Zeitstempel (bei mehreren Scans pro Tag), damit das
    Ergebnis unabhaengig von der Scan-Reihenfolge innerhalb eines Tages ist."""
    rows = conn.execute(
        """
        SELECT MIN(discovered_at) AS erster_zeitstempel
        FROM marktscan_candidates
        WHERE coingecko_id = ?
        GROUP BY DATE(discovered_at)
        ORDER BY DATE(discovered_at)
        LIMIT ?
        """,
        (coingecko_id, n),
    ).fetchall()
    if len(rows) < n:
        return None
    erster = datetime.fromisoformat(rows[0]["erster_zeitstempel"])
    n_ter = datetime.fromisoformat(rows[n - 1]["erster_zeitstempel"])
    return (n_ter - erster).total_seconds() / 3600.0


def has_pending_marktscan_messung(conn: sqlite3.Connection, coingecko_id: str) -> bool:
    """Erfolgsmessung (2026-07-30): verhindert ueberlappende Messzyklen fuer denselben
    Coin - solange eine Zeile mit outcome_status='offen' existiert, startet
    run_marktscan_backward_tracking() keine zweite Messung. Analog
    has_pending_marktscan_kaufkandidat()."""
    row = conn.execute(
        "SELECT 1 FROM marktscan_candidates WHERE coingecko_id = ? "
        "AND outcome_status = 'offen' LIMIT 1",
        (coingecko_id,),
    ).fetchone()
    return row is not None


def update_marktscan_outcome_start(
    conn: sqlite3.Connection,
    candidate_id: int,
    mindestziel_usd: float,
    mindestziel_zeitraum_tage_geschaetzt: float,
) -> None:
    """Erfolgsmessung (2026-07-30): markiert eine Messung als gestartet (outcome_
    status='offen') und speichert das berechnete Mindestziel. Aufgerufen von
    agent/krypto/marktscan_backward_tracking.py::starte_messung()."""
    conn.execute(
        "UPDATE marktscan_candidates SET outcome_status = 'offen', outcome_gestartet_am = ?, "
        "mindestziel_usd = ?, mindestziel_zeitraum_tage_geschaetzt = ? WHERE id = ?",
        (_now_iso(), mindestziel_usd, mindestziel_zeitraum_tage_geschaetzt, candidate_id),
    )
    conn.commit()


def update_marktscan_outcome_ergebnis(
    conn: sqlite3.Connection,
    candidate_id: int,
    outcome_status: str,
    outcome_return_pct: float,
    geprueft_abschliessen: bool = False,
) -> None:
    """Erfolgsmessung (2026-07-30): aktualisiert outcome_return_pct bei jedem Check
    (auch waehrend outcome_status weiterhin 'offen' bleibt); setzt outcome_geprueft_am
    nur, wenn die Messung tatsaechlich abgeschlossen wird (erfolg/kein_erfolg).
    Aufgerufen von agent/krypto/marktscan_backward_tracking.py::pruefe_messung()."""
    if geprueft_abschliessen:
        conn.execute(
            "UPDATE marktscan_candidates SET outcome_status = ?, outcome_return_pct = ?, "
            "outcome_geprueft_am = ? WHERE id = ?",
            (outcome_status, outcome_return_pct, _now_iso(), candidate_id),
        )
    else:
        conn.execute(
            "UPDATE marktscan_candidates SET outcome_status = ?, outcome_return_pct = ? WHERE id = ?",
            (outcome_status, outcome_return_pct, candidate_id),
        )
    conn.commit()


def get_offene_marktscan_messungen(conn: sqlite3.Connection) -> list[MarktscanCandidate]:
    """Erfolgsmessung (2026-07-30): alle Kandidaten mit outcome_status='offen', fuer
    Schritt 2 von run_marktscan_backward_tracking() (gebuendelter Preis-Check)."""
    rows = conn.execute(
        "SELECT * FROM marktscan_candidates WHERE outcome_status = 'offen'"
    ).fetchall()
    return [_row_to_marktscan_candidate(row) for row in rows]


def get_marktscan_kandidaten_fuer_messstart(conn: sqlite3.Connection) -> list[MarktscanCandidate]:
    """Erfolgsmessung (2026-07-30): neueste Zeile je coingecko_id mit
    einstufung='kaufkandidat' ODER (einstufung='watchlist_wuerdig' UND
    sichtung_position >= 3 aus signale_momentum_json), outcome_status noch
    'nicht_anwendbar'. Filterung auf sichtung_position erfolgt aufrufseitig
    (agent/krypto/marktscan_backward_tracking.py), da signale_momentum_json hier nicht
    geparst wird - diese Funktion liefert bewusst eine Obermenge (alle kaufkandidat-
    Zeilen + alle watchlist_wuerdig-Zeilen mit outcome_status='nicht_anwendbar')."""
    rows = conn.execute(
        """
        SELECT c.* FROM marktscan_candidates c
        INNER JOIN (
            SELECT coingecko_id, MAX(discovered_at) AS max_discovered_at
            FROM marktscan_candidates
            GROUP BY coingecko_id
        ) latest
        ON c.coingecko_id = latest.coingecko_id AND c.discovered_at = latest.max_discovered_at
        WHERE c.einstufung IN ('kaufkandidat', 'watchlist_wuerdig')
        AND (c.outcome_status IS NULL OR c.outcome_status = 'nicht_anwendbar')
        """
    ).fetchall()
    return [_row_to_marktscan_candidate(row) for row in rows]


def update_marktscan_candidate_status(conn: sqlite3.Connection, candidate_id: int, status: str) -> None:
    conn.execute(
        "UPDATE marktscan_candidates SET status = ?, status_geaendert_am = ? WHERE id = ?",
        (status, _now_iso(), candidate_id),
    )
    conn.commit()


def resolve_marktscan_candidate_siblings(conn: sqlite3.Connection, coingecko_id: str, status: str) -> int:
    """Echter Nutzer-Fund (2026-07-19, KAITO-Coin): eine Nutzer-Entscheidung
    (uebernommen/verworfen) im Marktscan-Tab galt bisher nur fuer die eine
    angeklickte Zeile (candidate.id) - jeder neue Scan-Lauf legt aber eine
    NEUE Zeile fuer denselben coingecko_id an (UNIQUE(coingecko_id,
    scan_run_id)). Aeltere/neuere status='neu'-Geschwisterzeilen desselben
    Coins blieben dadurch dauerhaft als 'neu' haengen, obwohl der Coin
    bereits entschieden/uebernommen war - sichtbar als scheinbar nie
    aktualisierter Kandidat trotz Neustart. Ausserdem indirekt relevant fuer
    get_latest_marktscan_status_by_coingecko_id() (Cross-Lauf-Duplikat-
    Check): die sortiert nach discovered_at DESC, nicht nach der zuletzt
    getroffenen Entscheidung - mit dieser Funktion tragen aber alle Zeilen
    desselben Coins konsistent denselben Status, wodurch die Sortierreihen-
    folge dort keine Rolle mehr spielt. Aufgerufen direkt NACH dem Setzen
    des Status auf der angeklickten Zeile selbst (update_marktscan_
    candidate_status()) - deckt hier zusaetzlich alle anderen noch
    status='neu' verbliebenen Zeilen desselben Coins ab. Gibt die Anzahl
    betroffener Geschwisterzeilen zurueck."""
    cursor = conn.execute(
        "UPDATE marktscan_candidates SET status = ?, status_geaendert_am = ? "
        "WHERE coingecko_id = ? AND status = 'neu'",
        (status, _now_iso(), coingecko_id),
    )
    conn.commit()
    return cursor.rowcount


def expire_stale_marktscan_candidates(
    conn: sqlite3.Connection,
    verfall_stunden: float,
    lookback_tage_cap: float = 14.0,
    luecken_toleranz_stunden: float = 20.0,
) -> int:
    """Marktscan-Pendant zu expire_stale_hebel_candidates() (2026-07-19,
    Konsistenz-Ausweitung desselben "Info-Leichen"-Fixes): setzt
    Kaufkandidaten (status='neu', noch keine LLM-Begruendung erhalten),
    deren WAHRE Wartezeit seit Erstkandidatur
    (get_marktscan_wartezeit_stunden_je_coin(), nicht das Alter der
    einzelnen Zeile) verfall_stunden uebersteigt, auf status='verfallen'.

    BUGFIX (2026-07-21, Nutzer-Fund Marktscan-Median 137h trotz 48h-Verfall):
    die urspruengliche Fassung (2026-07-19) prüfte nur `discovered_at` der
    jeweils EINZELNEN Zeile - da jeder der zwei taeglichen Scan-Laeufe eine
    neue Zeile pro Coin anlegt (UNIQUE(coingecko_id, scan_run_id), siehe
    upsert_marktscan_candidate()), ist die neueste Zeile eines weiterhin
    entdeckten Coins IMMER frisch und verfiel dadurch NIE. Jetzt wird die
    WAHRE durchgehende Kandidatur-Dauer geprueft und - falls ueberfaellig -
    die aktuell existierende status='neu'-Zeile fuer diesen Coin verfallen
    lassen. Ergaenzt weiterhin den bereits bestehenden manuellen "Ablehnen"-
    Button (status='nutzer_verworfen') um einen automatischen Rueckfall fuer
    Kandidaten, die der Nutzer nie zu Gesicht bekommt. Gibt die Anzahl
    verfallener Zeilen zurueck."""
    wartezeiten = get_marktscan_wartezeit_stunden_je_coin(conn, lookback_tage_cap, luecken_toleranz_stunden)
    betroffen = 0
    for coingecko_id, stunden in wartezeiten.items():
        if stunden < verfall_stunden:
            continue
        cursor = conn.execute(
            "UPDATE marktscan_candidates SET status = 'verfallen', status_geaendert_am = ? "
            "WHERE coingecko_id = ? AND einstufung = 'kaufkandidat' AND status = 'neu' "
            "AND groq_generiert_am IS NULL",
            (_now_iso(), coingecko_id),
        )
        betroffen += cursor.rowcount
    conn.commit()
    return betroffen


def update_marktscan_candidate_groq_writeup(
    conn: sqlite3.Connection, candidate_id: int, kurzbegruendung: str | None, langbegruendung_json: str,
    llm_model: str | None = None,
) -> None:
    """Ergaenzt eine per Klick oder automatisch (Budget-Allocator) generierte
    P-5-Begruendung auf einem bereits existierenden Kandidaten-Datensatz - kein
    neuer Scan-Lauf, reines Update. `llm_model` (2026-07-14, z.B. "cerebras:...")
    optional, damit auch dieser Tier fuer count_real_llm_calls_today_by_provider()
    zaehlbar ist - wie bei signals.groq_model/hebel_signals.llm_model."""
    conn.execute(
        "UPDATE marktscan_candidates SET groq_kurzbegruendung = ?, groq_langbegruendung_json = ?, "
        "groq_generiert_am = ?, llm_model = ? WHERE id = ?",
        (kurzbegruendung, langbegruendung_json, _now_iso(), llm_model, candidate_id),
    )
    conn.commit()


# ---------------------------------------------------------------------------
# PUNKT 3 der Untersuchung vom 12.08.: Abweisungen sind keine Empfehlungen.
#
# DER VORSCHLAG WAR, SIE AUS DER TABELLE ZU NEHMEN - UMGESETZT IST ETWAS
# ANDERES, und der Grund ist eine Messung. In `signals` stehen 118 Zeilen,
# davon 78 Abweisungen des Datenqualitaets-Gates (Preis veraltet, Stablecoin,
# keine Historie). Sie zu verschieben haette Schema, UI und alle Auswertungen
# beruehrt. Vorher nachgesehen, wie die Produktion heute zaehlt:
#
#     get_latest_signals_per_symbol()   WHERE groq_raw_response IS NOT NULL
#     count_real_signals_today()        WHERE groq_raw_response IS NOT NULL
#
# DIE TRENNUNG EXISTIERT ALSO SCHON - sie ist nur nirgends benannt, und jede
# Abfrage waehlt ihr eigenes Kriterium. Auf den echten Daten sind alle drei
# deckungsgleich (0 Abweichungen von 118):
#
#     gate_passed=1  <->  groq_raw_response IS NOT NULL  <->  facts_json != '{}'
#
# ABER SIE KOENNEN AUSEINANDERLAUFEN, und das steht seit laengerem im
# Docstring von get_latest_signals_per_symbol(): der
# AnalystResponseInvalid-Fallback setzt `gate_passed=True`, OHNE dass eine
# Modellantwort vorliegt. Wer nach `gate_passed` filtert, zaehlt diesen Fall
# als Empfehlung mit.
#
# DESHALB: EIN Praedikat, benannt und begruendet, plus ein Waechter, der Alarm
# schlaegt, wenn die drei Kriterien auseinanderlaufen. Eine Tabellenwanderung
# haette das Problem verschoben, nicht geloest - die Frage "was zaehlt als
# Empfehlung" waere dieselbe geblieben.
IST_EMPFEHLUNG = "groq_raw_response IS NOT NULL"


def zaehle_signale(conn: sqlite3.Connection, seit: str | None = None) -> dict:
    """Empfehlungen und Abweisungen getrennt, mit den Gruenden.

    Wer ueber `signals` zaehlt, ohne zu trennen, bekommt eine Zahl, die zu zwei
    Dritteln aus Datenausfaellen besteht. Genau das ist am 12.08. passiert - in
    einer Analyse, nicht im Betrieb, aber der Fehler waere derselbe."""
    wo = f" AND created_at >= '{seit}'" if seit else ""
    empf = conn.execute(
        f"SELECT COUNT(*) FROM signals WHERE {IST_EMPFEHLUNG}{wo}").fetchone()[0]
    abw = conn.execute(
        f"SELECT COUNT(*) FROM signals WHERE NOT ({IST_EMPFEHLUNG}){wo}").fetchone()[0]
    gruende = conn.execute(
        f"SELECT COALESCE(gate_reason,'ohne Grund') g, COUNT(*) n FROM signals "
        f"WHERE NOT ({IST_EMPFEHLUNG}){wo} GROUP BY g ORDER BY n DESC").fetchall()
    return {"empfehlungen": empf, "abweisungen": abw,
            "abweisungsgruende": [(r[0], r[1]) for r in gruende]}


def pruefe_signal_kriterien(conn: sqlite3.Connection) -> list[str]:
    """Laufen die drei Kriterien auseinander? Liste der Abweichungen, leer = gut.

    Ein Waechter, kein Filter. Solange die drei uebereinstimmen, ist die Wahl
    des Praedikats folgenlos; sobald nicht, entscheidet sie ueber jede Zahl im
    System - und dann soll es auffallen, statt still zu wirken."""
    abweichungen = []
    n = conn.execute(
        f"SELECT COUNT(*) FROM signals WHERE (gate_passed=1) != ({IST_EMPFEHLUNG})"
    ).fetchone()[0]
    if n:
        abweichungen.append(f"{n} Signale: gate_passed weicht von der Modellantwort ab "
                            f"(AnalystResponseInvalid-Fallback?)")
    n2 = conn.execute(
        f"SELECT COUNT(*) FROM signals WHERE ({IST_EMPFEHLUNG}) "
        f"AND (facts_json IS NULL OR LENGTH(facts_json)<=2)").fetchone()[0]
    if n2:
        abweichungen.append(f"{n2} Empfehlungen ohne Fakten - im Nachhinein nicht pruefbar")
    return abweichungen


def get_latest_prices(conn: sqlite3.Connection) -> dict[str, PriceSnapshot]:
    """Der juengste Kurs je Symbol.

    ⚠️ UNABHAENGIG VON `row_factory` (24.08.2026). Bis heute stand hier
    `row["symbol"]` - das setzt `conn.row_factory = sqlite3.Row` beim AUFRUFER
    voraus. Wer eine gewoehnliche Verbindung uebergab, bekam

        TypeError: tuple indices must be integers or slices, not str

    UND DAS WAR EIN STILLER AUSFALL, kein lauter: der einzige Aufrufer in der
    Rollen-Kette (`compute_ausstiegs_empfehlungen`) faengt breit ab, loggt
    "Kurse fuer die Ausstiegspruefung nicht ladbar" und rechnet mit einem
    LEEREN Kursbuch weiter. Der Widerlegungspreis fehlt dann - ohne dass ein
    Signal ausfaellt und ohne dass es jemandem auffaellt.

    Die Spaltennamen kommen jetzt aus `cursor.description`. Damit ist die
    Funktion von der Einstellung des Aufrufers unabhaengig - und der Fehler
    kann nicht wiederkehren, wenn irgendwo eine Verbindung ohne `row_factory`
    entsteht.

    ⚠️ SPRUNG UEBER DEN INDEX STATT GROUP BY (P9b, 10.10.2026). Bis hierher las
    ``GROUP BY symbol`` den ganzen Index von ``price_cache`` - 428.505 Zeilen fuer
    62 Symbole, 0,07 s am Desktop, am Notebook rund viermal so viel. Die
    Statusseite rief das bei jedem Abruf (alle 5 s) und riss damit die
    Warnschwelle von 1 s 192-mal in zwei Stunden. Jetzt springt eine rekursive
    Abfrage ueber den Primaerschluessel (symbol, fetched_at) von Symbol zu
    Symbol und holt je Symbol nur das juengste Element: 0,001 s, Ergebnis
    BITGLEICH (Gegenprobe ``Basisinfos/Rechenkern_02_10/p9b_gegenprobe.py``,
    auch an Randfaellen). Symbol NULL oder fetched_at NULL fallen wie vorher
    heraus (Gleichheit mit NULL ist nie wahr)."""
    # E-207: `quelle` nur lesen, wo die Spalte schon existiert - eine Kopie ohne
    # `init_db` (Messskript, Pruefstand) darf daran nicht scheitern.
    _q = ("p.quelle" if any(c[1] == "quelle" for c in conn.execute("PRAGMA table_info(price_cache)").fetchall())
          else "NULL AS quelle")
    cur = conn.execute(
        """
        WITH RECURSIVE s(sym) AS (
            SELECT MIN(symbol) FROM price_cache
            UNION ALL
            SELECT (SELECT MIN(symbol) FROM price_cache WHERE symbol > s.sym)
            FROM s WHERE s.sym IS NOT NULL
        )
        SELECT p.symbol, p.coingecko_id, p.price_usd, p.price_eur, p.market_cap_usd,
               p.volume_24h_usd, p.change_24h_pct, p.fetched_at, """ + _q + """
        FROM s
        JOIN price_cache p
          ON p.symbol = s.sym
         AND p.fetched_at = (SELECT MAX(fetched_at) FROM price_cache WHERE symbol = s.sym)
        """
    )
    namen = [s[0] for s in cur.description]
    aus = {}
    for row in cur.fetchall():
        werte = dict(zip(namen, tuple(row)))
        aus[werte["symbol"]] = PriceSnapshot(**werte)
    return aus


# --- Hebel-Screening (2026-07-14, siehe docs/hebel_positionsformel.md) ---


def insert_oi_snapshot(conn: sqlite3.Connection, snap: OpenInterestSnapshot) -> None:
    """Ein Snapshot pro Aufruf (nicht executemany/Liste) - fetch_and_store_oi_snapshot()
    in agent/krypto/hebel_screening.py ruft das je Boerse einzeln auf, analog zum
    bisherigen anticyclic.py-Abrufmuster (jede Boerse einzeln try/except)."""
    conn.execute(
        "INSERT INTO open_interest_snapshot "
        "(symbol, exchange, open_interest, open_interest_usd, funding_rate, long_account_pct, fetched_at) "
        "VALUES (?, ?, ?, ?, ?, ?, ?) "
        "ON CONFLICT(symbol, exchange, fetched_at) DO UPDATE SET "
        "open_interest = excluded.open_interest, open_interest_usd = excluded.open_interest_usd, "
        "funding_rate = excluded.funding_rate, long_account_pct = excluded.long_account_pct",
        (
            snap.symbol, snap.exchange, snap.open_interest, snap.open_interest_usd,
            snap.funding_rate, snap.long_account_pct, snap.fetched_at,
        ),
    )
    conn.commit()


def get_oi_history(
    conn: sqlite3.Connection, symbol: str, exchange: str, min_fetched_at: str | None = None
) -> list[OpenInterestSnapshot]:
    if min_fetched_at is not None:
        rows = conn.execute(
            "SELECT symbol, exchange, open_interest, open_interest_usd, funding_rate, "
            "long_account_pct, fetched_at FROM open_interest_snapshot "
            "WHERE symbol = ? AND exchange = ? AND fetched_at >= ? ORDER BY fetched_at ASC",
            (symbol, exchange, min_fetched_at),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT symbol, exchange, open_interest, open_interest_usd, funding_rate, "
            "long_account_pct, fetched_at FROM open_interest_snapshot "
            "WHERE symbol = ? AND exchange = ? ORDER BY fetched_at ASC",
            (symbol, exchange),
        ).fetchall()
    return [OpenInterestSnapshot(**dict(row)) for row in rows]


_HEBEL_TRIGGER_COLUMNS = (
    "symbol", "richtung", "screened_at", "screening_run_id", "trigger_zweig",
    "score_gesamt", "score_details_json", "oi_change_pct_lookback",
    "kursaenderung_pct_lookback", "funding_rate_aktuell", "long_konten_anteil_prozent",
    "ist_kandidat", "status", "status_geaendert_am",
)


def insert_hebel_trigger(conn: sqlite3.Connection, trigger: HebelTrigger) -> int:
    """Plain INSERT (kein upsert) - jeder Screening-Tick ist eine eigene Bewertung,
    kein Merge-Bedarf wie bei marktscan_candidates (dort koennen Trending UND
    Top-Gainers denselben Coin im selben Lauf finden, hier nicht - ein Lauf bewertet
    jedes Symbol/Richtung-Paar genau einmal)."""
    placeholders = ", ".join("?" for _ in _HEBEL_TRIGGER_COLUMNS)
    values = [
        int(getattr(trigger, col)) if col == "ist_kandidat" else getattr(trigger, col)
        for col in _HEBEL_TRIGGER_COLUMNS
    ]
    cursor = conn.execute(
        f"INSERT INTO hebel_triggers ({', '.join(_HEBEL_TRIGGER_COLUMNS)}) VALUES ({placeholders})",
        values,
    )
    conn.commit()
    return cursor.lastrowid


def _row_to_hebel_trigger(row: sqlite3.Row) -> HebelTrigger:
    data = dict(row)
    data["ist_kandidat"] = bool(data["ist_kandidat"])
    return HebelTrigger(**data)


def get_pending_hebel_candidates(conn: sqlite3.Connection) -> list[HebelTrigger]:
    """Neuester Trigger je (symbol, richtung) mit ist_kandidat=1 UND status='neu' -
    fuer den kuenftigen Budget-Allocator (Tier 1). Self-Join analog
    get_latest_real_signal_per_symbol(), aber zusaetzlich nach richtung gruppiert,
    da LONG und SHORT desselben Symbols unabhaengige Kandidaten sein koennen.

    Nachtrag 2026-07-27 (echter KAITO-Fund): `hebel_screening.py::
    run_hebel_screening()` filtert den Hebel-Pruefung-Toggle bereits VOR der
    Neuentdeckung (verhindert neue `status='neu'`-Zeilen fuer ein
    abgeschaltetes Asset) - hier fehlte aber die symmetrische Pruefung an der
    LESE-Seite: eine bereits VOR dem Umschalten erzeugte `status='neu'`-Zeile
    blieb bis zu ihrem 48h-Verfall weiter auswaehlbar, unabhaengig vom
    aktuellen Toggle-Stand. Strukturell derselbe Fehler wie beim CANTON-Fund
    (get_symbole_mit_ueberschrittener_oi_schwelle()-Docstring, 2026-07-20) -
    nur an der Kandidaten-Auswahl statt der Warnmeldung. Gleiches Muster:
    LEFT JOIN + COALESCE(..., 1) = 1, da eine fehlende asset_hebel_settings-
    Zeile laut get_hebel_pruefung_erlaubt() "erlaubt" bedeutet. Beruehrt NUR
    diese Auswahl - bereits offene Hebel-Positionen laufen ueber einen
    komplett unabhaengigen Kandidatenpfad (budget_allocator.py::
    _offene_positionen_als_kandidaten()) und bleiben bewusst weiter
    risikoueberwacht, siehe dortigen Docstring."""
    rows = conn.execute(
        """
        SELECT t.* FROM hebel_triggers t
        INNER JOIN (
            SELECT symbol, richtung, MAX(screened_at) AS max_screened_at
            FROM hebel_triggers
            WHERE ist_kandidat = 1 AND status = 'neu'
            GROUP BY symbol, richtung
        ) latest
        ON t.symbol = latest.symbol AND t.richtung = latest.richtung
           AND t.screened_at = latest.max_screened_at
        LEFT JOIN asset_hebel_settings s ON s.symbol = t.symbol
        WHERE t.ist_kandidat = 1 AND t.status = 'neu'
              AND COALESCE(s.hebel_pruefung_erlaubt, 0) = 1        -- O18: keine Zeile = aus (Opt-in)
        ORDER BY t.score_gesamt DESC
        """
    ).fetchall()
    return [_row_to_hebel_trigger(row) for row in rows]


def get_hebel_wartezeit_stunden_je_paar(
    conn: sqlite3.Connection,
    lookback_tage_cap: float = 14.0,
    luecken_toleranz_stunden: float = 1.5,
    as_of: str | None = None,
) -> dict[tuple[str, str], float]:
    """Wahre Wartezeit seit ERSTMALIGER Kandidatur je (symbol, richtung) - NICHT
    das Alter der neuesten hebel_triggers-Zeile (die ist bei fortlaufender
    Requalifizierung IMMER frisch, da run_hebel_screening() bei jedem
    15-Min-Tick eine neue Zeile einfuegt statt zu upserten, siehe
    insert_hebel_trigger()-Docstring). Loest damit genau die Verschleierung,
    die die reine score_gesamt-DESC-Sortierung in get_pending_hebel_
    candidates() erzeugt: ein Paar kann zyklenlang von frischeren/hoeher
    gescorten Konkurrenten verdraengt werden, waehrend seine eigentliche
    Wartezeit unbemerkt weiterwaechst (2026-07-21, echter Fund: HYPE LONG
    116h, BTC LONG 101h, SUI SHORT 84h trotz taeglichem Neu-Screening -
    siehe extract_notebook_diagnose.py::_hebel_erstmalige_erkennung_delta(),
    die urspruengliche einmalige Diagnose-Fassung dieser Logik).

    Ermittelt je Paar die juengste durchgehende Kandidatur-Serie: von der
    neuesten zur aeltesten screened_at-Zeile laufen, Serie abbrechen sobald
    entweder die Luecke zwischen zwei aufeinanderfolgenden Treffern
    luecken_toleranz_stunden uebersteigt (ein kurzer Ausfall, z.B. ein
    OI-Abruf-Fehlschlag, soll die Kandidatur nicht faelschlich als neu
    begonnen zaehlen lassen - Korrektur gegenueber der Diagnose-Erstfassung,
    die noch keine Luecken-Toleranz hatte) oder die Grenze durch das letzte
    echte Signal fuer dieses Paar erreicht wird. Als "letztes echtes Signal"
    zaehlt JEDE Bewertung mit hebel_trigger_id IS NOT NULL - bewusst NICHT
    das strengere groq_raw_response IS NOT NULL aus
    get_latest_hebel_signal_per_symbol() - auch ein Gate-Fail-HALTEN hat das
    Paar tatsaechlich angeschaut und darf die Wartezeit-Uhr zuruecksetzen.
    Ohne vorheriges Signal begrenzt lookback_tage_cap den Rueckblick.

    as_of (optional, Default: jetzt) macht dieselbe Funktion fuer den
    historischen Backtest (backtest_budget_allocator_sla.py) wiederverwendbar
    - eine Quelle der Wahrheit fuer Live-Betrieb UND Backtest, kein
    Doppelcode. Gibt nur Paare zurueck, die seit der jeweiligen Grenze
    tatsaechlich (noch) kandidieren."""
    referenz = datetime.fromisoformat(as_of) if as_of else datetime.now(timezone.utc)
    referenz_iso = referenz.isoformat()

    letztes_signal_am: dict[tuple[str, str], str] = {}
    for row in conn.execute(
        "SELECT symbol, richtung, MAX(created_at) AS letzter FROM hebel_signals "
        "WHERE hebel_trigger_id IS NOT NULL AND created_at <= ? GROUP BY symbol, richtung",
        (referenz_iso,),
    ):
        letztes_signal_am[(row["symbol"], row["richtung"])] = row["letzter"]

    zeiten_je_paar: dict[tuple[str, str], list[datetime]] = {}
    for row in conn.execute(
        "SELECT symbol, richtung, screened_at FROM hebel_triggers "
        "WHERE ist_kandidat = 1 AND screened_at <= ? ORDER BY symbol, richtung, screened_at DESC",
        (referenz_iso,),
    ):
        paar = (row["symbol"], row["richtung"])
        zeiten_je_paar.setdefault(paar, []).append(datetime.fromisoformat(row["screened_at"]))

    ergebnis: dict[tuple[str, str], float] = {}
    for paar, zeiten in zeiten_je_paar.items():
        grenze_str = letztes_signal_am.get(paar)
        grenze = (
            datetime.fromisoformat(grenze_str) if grenze_str
            else referenz - timedelta(days=lookback_tage_cap)
        )
        if zeiten[0] <= grenze:
            continue
        streak_start = zeiten[0]
        vorheriger = zeiten[0]
        for zeitpunkt in zeiten[1:]:
            if zeitpunkt <= grenze:
                break
            luecke_stunden = (vorheriger - zeitpunkt).total_seconds() / 3600
            if luecke_stunden > luecken_toleranz_stunden:
                break
            streak_start = zeitpunkt
            vorheriger = zeitpunkt
        ergebnis[paar] = (referenz - streak_start).total_seconds() / 3600
    return ergebnis


def get_marktscan_wartezeit_stunden_je_coin(
    conn: sqlite3.Connection,
    lookback_tage_cap: float = 14.0,
    luecken_toleranz_stunden: float = 20.0,
    as_of: str | None = None,
) -> dict[str, float]:
    """Marktscan-Pendant zu get_hebel_wartezeit_stunden_je_paar() - siehe
    dortige Docstring fuer die volle Begruendung. Unterschied: marktscan_
    candidates bekommt nur 2x/Tag (04:00/16:00) eine neue Zeile pro Coin
    (statt alle 15 Min), daher die groebere Standard-Luecken-Toleranz (20h
    statt 1.5h - uebersteht das Fehlen EINES der beiden taeglichen Scans,
    nicht zweier). Gruppiert nach coingecko_id statt (symbol, richtung), da
    Marktscan-Kandidaten keine Long/Short-Richtung kennen."""
    referenz = datetime.fromisoformat(as_of) if as_of else datetime.now(timezone.utc)
    referenz_iso = referenz.isoformat()

    letzte_bewertung_am: dict[str, str] = {}
    for row in conn.execute(
        "SELECT coingecko_id, MAX(groq_generiert_am) AS letzter FROM marktscan_candidates "
        "WHERE groq_generiert_am IS NOT NULL AND groq_generiert_am <= ? GROUP BY coingecko_id",
        (referenz_iso,),
    ):
        letzte_bewertung_am[row["coingecko_id"]] = row["letzter"]

    zeiten_je_coin: dict[str, list[datetime]] = {}
    for row in conn.execute(
        "SELECT coingecko_id, discovered_at FROM marktscan_candidates "
        "WHERE einstufung = 'kaufkandidat' AND discovered_at <= ? "
        "ORDER BY coingecko_id, discovered_at DESC",
        (referenz_iso,),
    ):
        zeiten_je_coin.setdefault(row["coingecko_id"], []).append(
            datetime.fromisoformat(row["discovered_at"])
        )

    ergebnis: dict[str, float] = {}
    for coin, zeiten in zeiten_je_coin.items():
        grenze_str = letzte_bewertung_am.get(coin)
        grenze = (
            datetime.fromisoformat(grenze_str) if grenze_str
            else referenz - timedelta(days=lookback_tage_cap)
        )
        if zeiten[0] <= grenze:
            continue
        streak_start = zeiten[0]
        vorheriger = zeiten[0]
        for zeitpunkt in zeiten[1:]:
            if zeitpunkt <= grenze:
                break
            luecke_stunden = (vorheriger - zeitpunkt).total_seconds() / 3600
            if luecke_stunden > luecken_toleranz_stunden:
                break
            streak_start = zeitpunkt
            vorheriger = zeitpunkt
        ergebnis[coin] = (referenz - streak_start).total_seconds() / 3600
    return ergebnis


def get_portfolio_prioritaets_bonus_je_symbol(
    conn: sqlite3.Connection,
    watchlist: list,
    bonus_gehalten_stunden: float = 12.0,
    bonus_kern_rolle_stunden: float = 6.0,
) -> dict[str, float]:
    """Portfolio-Bezug fuer die SLA-Priorisierung im Budget-Allocator
    (2026-07-21, Nutzer-Vorgabe "Gesamtportfolio statt punktuell
    optimieren"): reduziert die effektive SLA-Schwelle eines Kandidaten, je
    relevanter das Symbol fuer das bestehende Portfolio ist - macht das
    NICHT zu einer weiteren unabhaengigen Sortierdimension (ein reiner
    Score-Boost war vom Nutzer explizit abgelehnt worden: "Prio erhoeht aber
    Delta kann weiterhin massiv sein").

    Zwei Boni, je Symbol addiert:
    - bonus_gehalten_stunden: Symbol wird bereits gehalten (Spot-Holding
      ODER offene Hebel-Position) - Wiederbewertung von bestehendem Risiko
      ist dringlicher als eine neue, noch nicht eingegangene Chance.
      Identisches Muster wie remote/status.py::build_status() (dortige
      gehaltene_symbole/offene_hebel_symbole-Sets).
    - bonus_kern_rolle_stunden: WatchlistAsset.rolle == 'core' - rein
      manuelles, strategisches Signal, UNABHAENGIG vom aktuellen Bestand
      (siehe config.py::WatchlistAsset-Docstring: "ein core-Asset kann z.B.
      noch nie gehalten worden sein - bewusster Erstkauf-Kandidat").
      Urspruenglich war hier eine These-basierte Diversifikations-Kopplung
      geplant, die aber fuer Krypto (Hebel/Marktscan sind reine Krypto-
      Tiers) NIE gegriffen haette - Basisinfos/kategorien.yaml schliesst
      Krypto bewusst aus (siehe Kopfkommentar), database/models.py::
      These-Docstring haelt das explizit fest."""
    gehaltene_symbole = {
        h.symbol for h in get_all_holdings(conn)
        if (h.quantity or 0.0) + (h.staked_quantity or 0.0) > 0.0
    }
    offene_hebel_symbole = {p.symbol for p in get_open_hebel_positions(conn)}

    ergebnis: dict[str, float] = {}
    for asset in watchlist:
        bonus = 0.0
        if asset.symbol in gehaltene_symbole or asset.symbol in offene_hebel_symbole:
            bonus += bonus_gehalten_stunden
        if getattr(asset, "rolle", None) == "core":
            bonus += bonus_kern_rolle_stunden
        if bonus:
            ergebnis[asset.symbol] = bonus
    return ergebnis


def _mittelwert(von: float | None, bis: float | None) -> float | None:
    if von is None or bis is None:
        return None
    return (von + bis) / 2


def get_symbole_mit_erreichtem_halte_kriterium(
    conn: sqlite3.Connection, watchlist: list,
    assetklassen: frozenset[str] = frozenset({"krypto"}),
) -> set[str]:
    """Spot-Verkaufs-Luecke (2026-08-01, siehe Basisinfos/Test_und_
    Verifikationsmethodik.md + Regelwerksmanual-Nachtrag "halte_kriterium
    scharfschalten"): das LLM setzt bei jedem HALTEN ein eigenes
    `halte_kriterium` (Regel 17, agent/krypto/analyst.py) - bisher rein
    deskriptiv, nie gegen den aktuellen Kurs geprueft (Regel 17 selbst:
    "KEIN automatischer Trigger"). Diese Funktion macht das Kriterium
    erstmals WIRKSAM, aber weiterhin OHNE automatischen Verkauf: ein
    erreichtes Kriterium erhoeht nur die Prioritaet fuer die naechste echte
    Neubewertung (siehe signal_batch.py::select_assets_due_for_signal(),
    Cooldown-Tier 'Re-Evaluierung faellig') - die eigentliche Handlungs-
    Entscheidung (weiter HALTEN oder doch VERKAUFEN/TAUSCHEN) trifft
    weiterhin das LLM selbst im naechsten Lauf.

    `assetklassen` (2026-08-01, Roadmap-Schritt 3: Ausweitung auf Aktien/
    Rohstoffe/Themen-ETF): default bleibt reines Krypto (bestehender
    Aufrufer agent/krypto/budget_allocator.py bleibt unveraendert). Themen-
    ETF UND Hedge teilen sich `assetklasse == "etf"` - ein Aufrufer, der nur
    Themen-ETF (nicht Hedge) meint, muss Hedge-Symbole selbst aus dem
    Ergebnis herausrechnen (siehe agent/multi_asset_batch.py, das denselben
    Ausschluss bereits fuer `_kandidaten()` so handhabt) - diese Funktion
    kennt Hedge-Symbole bewusst nicht (keine agent/-Importe in database/).

    Nur `ziel_preis_usd`/`ziel_preis_eur` und `ziel_datum` sind maschinell
    auswertbar - `bedingung_text` (Freitext wie "RSI faellt unter 30") bleibt
    bewusst aussen vor (kein NLP-Parsing noetig/gewollt), bleibt wie bisher
    rein manuell.

    Richtungs-Mehrdeutigkeit bei `ziel_preis`: das Prompt-Schema legt nicht
    fest, ob ein Kursziel eine Aufwaerts- oder Abwaerts-Schwelle ist -
    Richtung wird relativ zur eigenen Entry-Zone des Signals abgeleitet
    (liegt das Ziel darueber: 'erreicht' bei aktuellem Kurs >= Ziel; liegt
    es darunter: bei aktuellem Kurs <= Ziel). Ohne gesetzte Entry-Zone
    (dank Regel 33 Daten-Vervollstaendigung selten, aber moeglich bei
    Alt-Signalen vor deren Einfuehrung) wird das Symbol uebersprungen -
    kein Rateversuch ohne Referenzpunkt."""
    latest_real = get_latest_real_signal_per_symbol(conn)
    preise = get_latest_prices(conn)
    heute_iso = datetime.now(timezone.utc).date().isoformat()
    relevante_symbole = {a.symbol for a in watchlist if a.assetklasse in assetklassen}

    ergebnis: set[str] = set()
    for symbol in relevante_symbole:
        signal = latest_real.get(symbol)
        if signal is None or signal.action != "HALTEN":
            continue
        halte = signal
        ziel_datum = halte.halte_kriterium_ziel_datum
        if ziel_datum and heute_iso >= ziel_datum:
            ergebnis.add(symbol)
            continue

        ziel_preis = halte.halte_kriterium_ziel_preis_eur
        aktueller_preis = preise.get(symbol)
        aktueller_preis_wert = aktueller_preis.price_eur if aktueller_preis else None
        if ziel_preis is None or aktueller_preis_wert is None:
            continue
        referenz_preis = _mittelwert(signal.entry_eur_von, signal.entry_eur_bis)
        if referenz_preis is None:
            continue
        if ziel_preis >= referenz_preis and aktueller_preis_wert >= ziel_preis:
            ergebnis.add(symbol)
        elif ziel_preis < referenz_preis and aktueller_preis_wert <= ziel_preis:
            ergebnis.add(symbol)
    return ergebnis


def update_hebel_trigger_status(conn: sqlite3.Connection, trigger_id: int, status: str) -> None:
    conn.execute(
        "UPDATE hebel_triggers SET status = ?, status_geaendert_am = ? WHERE id = ?",
        (status, _now_iso(), trigger_id),
    )
    conn.commit()


def expire_stale_hebel_candidates(
    conn: sqlite3.Connection,
    verfall_stunden: float,
    lookback_tage_cap: float = 14.0,
    luecken_toleranz_stunden: float = 1.5,
) -> int:
    """Setzt Trigger-Kandidaten (status='neu'), deren WAHRE Wartezeit seit
    Erstkandidatur (get_hebel_wartezeit_stunden_je_paar(), nicht das Alter
    der einzelnen Zeile) verfall_stunden uebersteigt, auf status='verfallen'
    - verhindert, dass laengst ueberholte Marktbedingungen dauerhaft in
    get_pending_hebel_candidates() (UI-Warteliste UND Budget-Allocator-
    Auswahlpool, beide filtern nur auf status='neu') haengen bleiben.

    BUGFIX (2026-07-21, Nutzer-Fund HYPE LONG 116h/BTC LONG 101h trotz 48h-
    Verfall): die urspruengliche Fassung (2026-07-19) prüfte nur
    `screened_at` der jeweils EINZELNEN Zeile - bei fortlaufender
    Requalifizierung (jeder 15-Min-Tick legt eine neue Zeile an, siehe
    insert_hebel_trigger()) ist die neueste Zeile IMMER frisch und verfiel
    dadurch NIE, egal wie lange das Paar tatsaechlich schon wartete. Jetzt
    wird die WAHRE durchgehende Kandidatur-Dauer geprueft und - falls
    ueberfaellig - die aktuell existierende status='neu'-Zeile fuer dieses
    Paar verfallen lassen (nicht mehr zeilenweise per WHERE-Vergleich).
    Gibt die Anzahl der soeben verfallenen Zeilen zurueck."""
    wartezeiten = get_hebel_wartezeit_stunden_je_paar(conn, lookback_tage_cap, luecken_toleranz_stunden)
    betroffen = 0
    for (symbol, richtung), stunden in wartezeiten.items():
        if stunden < verfall_stunden:
            continue
        cursor = conn.execute(
            "UPDATE hebel_triggers SET status = 'verfallen', status_geaendert_am = ? "
            "WHERE symbol = ? AND richtung = ? AND status = 'neu' AND ist_kandidat = 1",
            (_now_iso(), symbol, richtung),
        )
        betroffen += cursor.rowcount
    conn.commit()
    return betroffen


_HEBEL_POSITION_COLUMNS = (
    "symbol", "richtung", "status", "eroeffnet_am", "geschlossen_am",
    "hebel_effektiv", "positionswert_eur", "kreditbetrag_eur", "eigenkapital_eur",
    "positionsmenge", "letzte_transaktion_unix_timestamp", "liquidationspreis_geschaetzt_eur",
    "liquidationspreis_berechnet_am", "quelle_tags_json",
)


def upsert_hebel_position(conn: sqlite3.Connection, pos: HebelPosition) -> int:
    """`(symbol, eroeffnet_am)` identifiziert eine Position eindeutig - ein erneuter
    Sync derselben (noch offenen oder inzwischen geschlossenen) Position aktualisiert
    dieselbe Zeile, analog upsert_marktscan_candidate()."""
    placeholders = ", ".join("?" for _ in _HEBEL_POSITION_COLUMNS)
    update_clause = ", ".join(
        f"{col} = excluded.{col}"
        for col in _HEBEL_POSITION_COLUMNS
        if col not in ("symbol", "eroeffnet_am")
    )
    values = [getattr(pos, col) for col in _HEBEL_POSITION_COLUMNS]
    cursor = conn.execute(
        f"INSERT INTO hebel_positions ({', '.join(_HEBEL_POSITION_COLUMNS)}) "
        f"VALUES ({placeholders}) "
        f"ON CONFLICT(symbol, eroeffnet_am) DO UPDATE SET {update_clause}",
        values,
    )
    conn.commit()
    return cursor.lastrowid


def _row_to_hebel_position(row: sqlite3.Row) -> HebelPosition:
    return HebelPosition(**dict(row))


def get_open_hebel_positions(conn: sqlite3.Connection, symbol: str | None = None) -> list[HebelPosition]:
    if symbol is not None:
        rows = conn.execute(
            "SELECT * FROM hebel_positions WHERE status = 'offen' AND symbol = ? ORDER BY eroeffnet_am ASC",
            (symbol,),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM hebel_positions WHERE status = 'offen' ORDER BY eroeffnet_am ASC"
        ).fetchall()
    return [_row_to_hebel_position(row) for row in rows]


def get_hebel_position_last_synced_unix(conn: sqlite3.Connection) -> int | None:
    """Globaler Wasserstand, analog get_bitpanda_avg_cost_last_synced_unix() -
    Bitpanda liefert Transaktionen ueber alle Symbole gemischt, neueste zuerst."""
    row = conn.execute(
        "SELECT value FROM meta WHERE key = 'hebel_position_last_synced_unix'"
    ).fetchone()
    if row is None or row["value"] is None:
        return None
    try:
        return int(row["value"])
    except ValueError:
        return None


def set_hebel_position_last_synced_unix(conn: sqlite3.Connection, unix_timestamp: int) -> None:
    conn.execute(
        "INSERT INTO meta (key, value) VALUES ('hebel_position_last_synced_unix', ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (str(unix_timestamp),),
    )
    conn.commit()


_HEBEL_SIGNAL_COLUMNS = (
    "symbol", "created_at", "pipeline_version", "richtung", "action",
    "hebel_vorschlag", "hebel_final", "hebel_korrektur_hinweis", "trade_thesis_typ",
    "hebel_trigger_id", "trigger_zweig", "trigger_score",
    "confidence_pct", "short_reasoning", "long_reasoning_technisch",
    "long_reasoning_fundamental", "long_reasoning_makro",
    "entry_usd_von", "entry_usd_bis", "entry_eur_von", "entry_eur_bis",
    "stop_loss_usd_von", "stop_loss_usd_bis", "stop_loss_eur_von", "stop_loss_eur_bis",
    "take_profit_usd_von", "take_profit_usd_bis", "take_profit_eur_von", "take_profit_eur_bis",
    "halte_kriterium_bucket", "halte_kriterium_ziel_preis_usd", "halte_kriterium_ziel_preis_eur",
    "halte_kriterium_ziel_datum", "halte_kriterium_bedingung_text", "halte_kriterium_reasoning",
    "top_grund_1_kategorie", "top_grund_1_text", "top_grund_2_kategorie", "top_grund_2_text",
    "top_grund_3_kategorie", "top_grund_3_text", "top_grund_4_kategorie", "top_grund_4_text",
    "top_grund_5_kategorie", "top_grund_5_text",
    "key_risks_text", "regime", "regime_source", "forecast_bull_text", "forecast_bull_prob_pct",
    "forecast_base_text", "forecast_base_prob_pct", "forecast_bear_text", "forecast_bear_prob_pct",
    "liquidationspreis_geschaetzt_usd", "eigenkapitalbedarf_usd",
    "liquidationspreis_geschaetzt_eur", "eigenkapitalbedarf_eur", "eigenkapital_deckel_hinweis",
    "hebel_senkung_eigenkapital_nachschuss_eur", "ausfuehrbarkeit_hinweis",
    "gate_passed", "gate_reason", "risk_veto", "risk_veto_reason", "facts_json",
    "groq_raw_response", "llm_model", "gegenargument", "risikofaktoren_json",
    "kontrathese_zu_position", "kontrathese_llm_richtung",
    "fazit_folgen", "fazit_kurzfazit", "fazit_konsistenz_hinweis",
    "zai_gegenpruefung_urteil", "zai_gegenpruefung_kurzbegruendung",
    "zai_eigene_richtung", "zai_uebereinstimmung", "zai_richtung_kurzbegruendung",
    "mindestziel_usd", "mindestziel_eur", "mindestziel_zeitraum_tage_geschaetzt",
    "ist_reines_llm_halten", "original_action", "atr_relativ_prozent_bei_signal",
    "angefragte_richtung",
)


def insert_hebel_signal(conn: sqlite3.Connection, signal: HebelSignal) -> int:
    """Append-only wie insert_signal() - jeder Hebel-Analyst-Lauf ist eine eigene
    Zeile, kein Upsert."""
    placeholders = ", ".join("?" for _ in _HEBEL_SIGNAL_COLUMNS)
    values = [
        int(getattr(signal, col))
        if col in ("gate_passed", "risk_veto", "kontrathese_zu_position", "ist_reines_llm_halten")
        else getattr(signal, col)
        for col in _HEBEL_SIGNAL_COLUMNS
    ]
    cursor = conn.execute(
        f"INSERT INTO hebel_signals ({', '.join(_HEBEL_SIGNAL_COLUMNS)}) VALUES ({placeholders})",
        values,
    )
    conn.commit()
    return cursor.lastrowid


def _row_to_hebel_signal(row: sqlite3.Row) -> HebelSignal:
    data = dict(row)
    data["gate_passed"] = bool(data["gate_passed"])
    data["risk_veto"] = bool(data["risk_veto"])
    data["kontrathese_zu_position"] = bool(data.get("kontrathese_zu_position") or False)
    data["ist_reines_llm_halten"] = bool(data.get("ist_reines_llm_halten") or False)
    # ⚠️ NUR FELDER, DIE `HebelSignal` KENNT (22.08.2026).
    #
    # DIE HAERTUNG VOM 19.08. WAR NUR ZUR HAELFTE GEMACHT. `_row_to_signal()`
    # bekam sie damals, diese Funktion nicht - und zwar aus demselben Grund,
    # aus dem der Fehler damals gefunden wurde: es fiel niemandem auf.
    #
    # AUFGEFLOGEN AM NOTEBOOK: E1 legte `einstieg_erreicht` per Migration auf
    # BEIDE Tabellen ("damit keine der beiden Familien still ohne die Angabe
    # bleibt"). Auf `signals` fing der Filter die neue Spalte ab; auf
    # `hebel_signals` ging sie ungefiltert in den Konstruktor - und die App
    # startete nicht mehr.
    #
    # ⚠️ AM DESKTOP WAR ES NICHT ZU SEHEN: dort laeuft `main.py` nie, also
    # lief die Migration nie, also hatte die Tabelle die Spalte nie. Eine
    # Pruefung gegen eine unmigrierte Datenbank prueft die Migration nicht.
    import dataclasses as _dc

    _bekannt = {f.name for f in _dc.fields(HebelSignal)}
    return HebelSignal(**{k: v for k, v in data.items() if k in _bekannt})


def get_latest_hebel_signal_per_symbol(conn: sqlite3.Connection) -> dict[str, HebelSignal]:
    """Neuestes Hebel-Signal je Symbol MIT echter LLM-Analyse, analog
    get_latest_real_signal_per_symbol() - groq_raw_response IS NOT NULL statt
    gate_passed, aus demselben Grund (AnalystResponseInvalid-Fallback setzt
    gate_passed=True ohne echte Antwort)."""
    rows = conn.execute(
        """
        SELECT s.* FROM hebel_signals s
        INNER JOIN (
            SELECT symbol, MAX(created_at) AS max_created_at
            FROM hebel_signals
            WHERE groq_raw_response IS NOT NULL
            GROUP BY symbol
        ) latest ON s.symbol = latest.symbol AND s.created_at = latest.max_created_at
        """
    ).fetchall()
    return {row["symbol"]: _row_to_hebel_signal(row) for row in rows}


def get_hebel_signal_history(
    conn: sqlite3.Connection, symbol: str, richtung: str, limit: int = 20,
) -> list[HebelSignal]:
    """Wie get_signal_history(), aber fuer hebel_signals - nach (symbol,
    richtung) gefiltert (2026-07-16, ui/hebel_view.py::HebelSignalHistoryDialog):
    LONG/SHORT sind unabhaengige Thesen (siehe hebel_backward_tracking.py::
    _is_superseded()), eine gemeinsame Historie waere irrefuehrend."""
    rows = conn.execute(
        "SELECT * FROM hebel_signals WHERE symbol = ? AND richtung = ? ORDER BY created_at DESC LIMIT ?",
        (symbol, richtung, limit),
    ).fetchall()
    return [_row_to_hebel_signal(row) for row in rows]


def get_latest_hebel_signal_per_symbol_and_richtung(conn: sqlite3.Connection) -> dict[tuple[str, str], HebelSignal]:
    """Wie get_latest_hebel_signal_per_symbol(), aber zusaetzlich nach `richtung`
    gruppiert (2026-07-16, Ueberholt-Erkennung in hebel_backward_tracking.py::
    _is_superseded()) - ein LONG- und ein SHORT-Signal fuer denselben Coin sind
    zwei unabhaengige Thesen, eines macht das andere nicht ueberholt."""
    rows = conn.execute(
        """
        SELECT s.* FROM hebel_signals s
        INNER JOIN (
            SELECT symbol, richtung, MAX(created_at) AS max_created_at
            FROM hebel_signals
            WHERE groq_raw_response IS NOT NULL
            GROUP BY symbol, richtung
        ) latest ON s.symbol = latest.symbol AND s.richtung = latest.richtung
            AND s.created_at = latest.max_created_at
        """
    ).fetchall()
    return {(row["symbol"], row["richtung"]): _row_to_hebel_signal(row) for row in rows}


def get_latest_rollen_hebel_signal_per_symbol_and_richtung(
    conn: sqlite3.Connection,
) -> dict[tuple[str, str], HebelSignal]:
    """Dasselbe fuer die ROLLEN-Kette, die in `signals` schreibt (O-35).

    DER HEBEL-TAB WAR SEIT DEM UMSTIEG LEER. Er liest
    `get_latest_hebel_signal_per_symbol_and_richtung()` - und die fragt
    `hebel_signals`, die Tabelle der ALTEN Kette. Die neue schreibt nach
    `signals` mit gesetzter `hebel`-Spalte, und dort hat nie jemand
    nachgesehen. Der Nutzer hatte damit auf der Hebelseite kein
    Analysewerkzeug mehr - genau der blinde Fleck, den der Nur-Long-Umbau am
    05.08. beseitigen wollte (313 SHORT-Vorschlaege lagen unsichtbar als
    "HALTEN" in der DB).

    DERSELBE DISKRIMINATOR WIE UEBERALL: `agent.toepfe.sql_bedingung("hebel")`.
    Eine eigene `hebel IS NOT NULL`-Kopie waere die vierte Wahrheit ueber
    dieselbe Sache.

    WAS FEHLT UND WARUM ES NICHT ERFUNDEN WIRD: von den 107 Feldern eines
    `HebelSignal` fuellt die neue Kette 88. Die uebrigen 19 sind Groessen der
    alten Pipeline - `trigger_score`, `eigenkapitalbedarf_eur`,
    `liquidationspreis_geschaetzt_eur`, `kontrathese_*` -, die es dort nicht
    gibt. Sie bleiben `None`; die Oberflaeche zeigt dann nichts statt einer
    Zahl, die niemand gerechnet hat. Zwei Felder werden UMBENANNT, weil
    dieselbe Sache anders heisst: `hebel` -> `hebel_final`, `modell` ->
    `llm_model`.

    NUR ZEILEN MIT RICHTUNG. Der Tab gruppiert nach (Symbol, Richtung); eine
    Zeile ohne Richtung haette keinen Platz darin. Die Kette setzt sie fuer
    jedes Hebel-Urteil - fehlt sie, ist das ein Fund und keine Anzeigefrage."""
    import dataclasses

    from agent.toepfe import sql_bedingung

    bedingung = sql_bedingung("hebel")
    try:
        rows = conn.execute(
            f"""
            SELECT s.* FROM signals s
            INNER JOIN (
                SELECT symbol, richtung, MAX(created_at) AS max_created_at
                FROM signals
                WHERE quelle_kette = 'rollen' AND richtung IS NOT NULL
                  AND {bedingung}
                GROUP BY symbol, richtung
            ) latest ON s.symbol = latest.symbol
                AND s.richtung = latest.richtung
                AND s.created_at = latest.max_created_at
            WHERE s.quelle_kette = 'rollen' AND {bedingung}
            """
        ).fetchall()
    except sqlite3.Error as exc:
        logger.info("Rollen-Hebelsignale nicht lesbar: %s", exc)
        return {}

    felder = {f.name for f in dataclasses.fields(HebelSignal)}
    aus: dict[tuple[str, str], HebelSignal] = {}
    for row in rows:
        roh = dict(row)
        data = {k: v for k, v in roh.items() if k in felder}
        data["hebel_final"] = roh.get("hebel")
        data["llm_model"] = roh.get("modell")
        data["gate_passed"] = bool(roh.get("gate_passed"))
        data["risk_veto"] = bool(roh.get("risk_veto"))
        data["kontrathese_zu_position"] = False
        data["ist_reines_llm_halten"] = bool(
            roh.get("ist_reines_llm_halten") or False)
        data.setdefault("facts_json", roh.get("facts_json") or "{}")
        data["gate_reason"] = roh.get("gate_reason")
        aus[(roh["symbol"], roh["richtung"])] = HebelSignal(**data)
    return aus


def get_latest_hebel_signal_per_symbol_and_angefragte_richtung(
    conn: sqlite3.Connection,
) -> dict[tuple[str, str], HebelSignal]:
    """Wie get_latest_hebel_signal_per_symbol_and_richtung(), aber gruppiert
    nach `angefragte_richtung` statt `richtung` (2026-07-31, echter VIRTUAL-
    Fund: Cooldown-Umgehungs-Bugfix). NUR fuer den Cooldown-Filter in
    budget_allocator.py::_filter_hebel_cooldown() - siehe HebelSignal.
    angefragte_richtung-Docstring. Die richtungsbasierte Variante bleibt
    unveraendert fuer ihre anderen 4 Konsumenten (Ueberholt-Erkennung,
    GUI-Historie, regime.py, dieser Docstring-Verweis) - deren Diskriminator
    ist bewusst die vom LLM frei gewaehlte Richtung, nicht die angefragte.
    Zeilen mit angefragte_richtung IS NULL (vor diesem Fix erzeugt) werden
    hier nie gefunden, was denselben "kein Treffer"-Effekt hat wie fehlende
    Historie - kein Sonderfall noetig."""
    rows = conn.execute(
        """
        SELECT s.* FROM hebel_signals s
        INNER JOIN (
            SELECT symbol, angefragte_richtung, MAX(created_at) AS max_created_at
            FROM hebel_signals
            WHERE groq_raw_response IS NOT NULL AND angefragte_richtung IS NOT NULL
            GROUP BY symbol, angefragte_richtung
        ) latest ON s.symbol = latest.symbol
            AND s.angefragte_richtung = latest.angefragte_richtung
            AND s.created_at = latest.max_created_at
        """
    ).fetchall()
    return {(row["symbol"], row["angefragte_richtung"]): _row_to_hebel_signal(row) for row in rows}


def zaehle_rollen_urteile_heute(conn: sqlite3.Connection) -> dict:
    """Was die ROLLEN-KETTE heute geurteilt hat - die eine Definition davon.

    DER ANLASS (17.08.2026, Nutzerfund im NB-Export):

        signal_volumen_heute : {"spot": 0, "hebel": 0}
        llm_aufrufe_heute    : {"gemini": 86, "zai": 41}

    Null Signale bei 86 Modellaufrufen - und im selben Export standen 76
    Urteile als Rohzeilen. Es ist derselbe Fehler wie am 14.08. auf der
    Fernsteuerkarte, nur eine Stelle weiter: `count_real_signals_today()`
    und `count_real_hebel_signals_today()` filtern auf
    `groq_raw_response IS NOT NULL` - eine Spalte, die AUSSCHLIESSLICH die
    alte Kette geschrieben hat. Seit dem Schnitt kann die Bedingung
    strukturell nie mehr wahr werden.

    ⚠️ DIE ALTEN ZAEHLER BLEIBEN, UND ZWAR UNVERAENDERT. Sie sind nicht
    falsch - sie zaehlen die ALTE Kette, und die ist tot. Sie umzubauen
    hiesse, den Budgetpfad in `signal_batch.py` mitzuverbiegen, der auf
    ihrer heutigen Bedeutung steht. Ein toter Zaehler wird ersetzt, nicht
    umdefiniert.

    HIER UND NICHT IN DER ANZEIGE. Dieselbe Zaehlung stand bis heute
    INLINE in `remote/status.py::_get_rollen_budget`. Der Export haette
    sie kopieren muessen - und zwei Kopien einer Zaehlung sind zwei
    Stellen zum Auseinanderlaufen, wie `KURSREIHENBLOECKE` gegen den
    Matrixtest (67 % gegen 89 % fuer dieselbe Gruppe, Umbauplan 70.4).

    WAS `spot` HIER HEISST: alles ohne Hebelfaktor - also Krypto-Spot,
    Aktien, Rohstoffe, Themen-ETF zusammen. Die alte Trennung
    "Krypto-only gegen Multi-Asset" gibt es in der Rollen-Kette nicht
    mehr; sie laeuft ueber alle sechs Gruppen mit derselben Kette.

    Gibt bei fehlender Spalte oder Tabelle NULLEN mit `nicht_verfuegbar`
    zurueck - nicht ein leeres dict. Ein leeres Ergebnis liest sich wie
    "nichts passiert", und genau diese Verwechslung ist der Anlass."""
    aus = {"gesamt": 0, "hebel": 0, "spot": 0, "mit_handlung": 0,
           "aktionen": {}, "nicht_verfuegbar": None}
    try:
        spalten = {r[1] for r in conn.execute("PRAGMA table_info(signals)")}
    except sqlite3.Error as exc:
        aus["nicht_verfuegbar"] = f"Tabelle signals: {exc}"
        return aus
    if "quelle_kette" not in spalten:
        aus["nicht_verfuegbar"] = ("Spalte quelle_kette fehlt - diese Datei "
                                   "stammt von vor der Rollen-Kette")
        return aus
    seit = datetime.now(timezone.utc).strftime("%Y-%m-%dT00:00:00")
    try:
        zeile = conn.execute(
            "SELECT COUNT(*), SUM(hebel IS NOT NULL), SUM(gate_passed = 1) "
            "FROM signals WHERE quelle_kette = 'rollen' AND created_at >= ?",
            (seit,)).fetchone()
        aus["gesamt"] = int(zeile[0] or 0)
        aus["hebel"] = int(zeile[1] or 0)
        aus["spot"] = aus["gesamt"] - aus["hebel"]
        aus["mit_handlung"] = int(zeile[2] or 0)
        # DIE AUFTEILUNG NACH AKTION - der Wert, um den es beim
        # Weiterschauen wirklich geht. Am 17.08. waren 45 von 76 Urteilen
        # ein Einstieg (59 %), und das liess sich nur ermitteln, indem
        # 3.467 Rohzeilen aus dem Export nachgezaehlt wurden.
        if "action" in spalten:
            aus["aktionen"] = {str(a): int(n) for a, n in conn.execute(
                "SELECT action, COUNT(*) FROM signals WHERE "
                "quelle_kette = 'rollen' AND created_at >= ? "
                "GROUP BY action ORDER BY COUNT(*) DESC", (seit,))}
    except sqlite3.Error as exc:
        aus["nicht_verfuegbar"] = str(exc)
    return aus


def count_real_hebel_signals_today(conn: sqlite3.Connection) -> int:
    """Fuer den kuenftigen Budget-Allocator (docs/budget_queue_design.md), analog
    count_real_signals_today() - zaehlt echte LLM-Analysen (Groq ODER Cerebras)
    seit Mitternacht UTC."""
    today_utc_midnight = datetime.now(timezone.utc).strftime("%Y-%m-%dT00:00:00")
    row = conn.execute(
        "SELECT COUNT(*) AS n FROM hebel_signals WHERE groq_raw_response IS NOT NULL AND created_at >= ?",
        (today_utc_midnight,),
    ).fetchone()
    return row["n"]


def count_zai_gegenpruefung_calls_today(conn: sqlite3.Connection) -> int:
    """Echte Z.ai-Last durch die Gegenpruefungslogik (agent/krypto/
    gegenpruefung.py, 2026-07-26/27) seit Mitternacht UTC - REIN INFORMATIV,
    kein Tagesdeckel (Z.ai hat bewusst keinen, nur den 120/Min-Rate-Limiter
    im Client selbst, siehe config.yaml `zai` in `hebel_screening`-Kommentaren).
    Ersetzt die alte, seit dem Gegenpruefungs-Umbau tote Budget-Buchhaltung
    (`AllocationResult.zai_calls_verbraucht`, konnte nie mehr > 0 werden, da
    Z.ai nicht mehr Teil der primaeren Analyst-Fallback-Kette ist).

    Jedes Spot-Signal mit erfolgreicher Konsistenzpruefung (`zai_gegenpruefung_
    urteil IS NOT NULL`) zaehlt als EIN Z.ai-Aufruf (nur pruefe_konsistenz()).
    Jedes Hebel-Signal zaehlt Konsistenzpruefung UND Richtungs-Abgleich
    SEPARAT (zwei unabhaengige Z.ai-Calls, koennen unabhaengig voneinander
    fehlschlagen - siehe hebel_pipeline.py::_zai_gegenpruefung_im_hintergrund())."""
    today_utc_midnight = datetime.now(timezone.utc).strftime("%Y-%m-%dT00:00:00")
    spot_konsistenz = conn.execute(
        "SELECT COUNT(*) AS n FROM signals WHERE zai_gegenpruefung_urteil IS NOT NULL AND created_at >= ?",
        (today_utc_midnight,),
    ).fetchone()["n"]
    hebel_konsistenz = conn.execute(
        "SELECT COUNT(*) AS n FROM hebel_signals WHERE zai_gegenpruefung_urteil IS NOT NULL AND created_at >= ?",
        (today_utc_midnight,),
    ).fetchone()["n"]
    hebel_richtung = conn.execute(
        "SELECT COUNT(*) AS n FROM hebel_signals WHERE zai_eigene_richtung IS NOT NULL AND created_at >= ?",
        (today_utc_midnight,),
    ).fetchone()["n"]
    return spot_konsistenz + hebel_konsistenz + hebel_richtung


def get_hebel_signal_by_id(conn: sqlite3.Connection, hebel_signal_id: int) -> HebelSignal | None:
    row = conn.execute("SELECT * FROM hebel_signals WHERE id = ?", (hebel_signal_id,)).fetchone()
    return _row_to_hebel_signal(row) if row else None


def get_hebel_regime_tageshistorie(conn: sqlite3.Connection, limit_tage: int = 90) -> list[dict]:
    """Regime-Persistenz (2026-07-26): ein Eintrag pro Kalendertag (UTC), neuster
    zuerst - (regime, regime_source) des jeweils LETZTEN Laufs an diesem Tag.
    Nutzt bewusst die bereits als Nebenprodukt seit 2026-07-14 befuellten Spalten
    `hebel_signals.regime`/`regime_source`/`created_at` (identisch fuer alle
    Symbole eines Laufs, siehe get_latest_regime_from_signals()) statt einer
    neuen Tabelle/Migration - regime_persistenz_tage() in agent/krypto/
    regime.py ist der einzige Aufrufer."""
    rows = conn.execute(
        """
        SELECT date(h.created_at) AS tag, h.regime AS regime, h.regime_source AS regime_source
        FROM hebel_signals h
        INNER JOIN (
            SELECT date(created_at) AS tag, MAX(created_at) AS max_created_at
            FROM hebel_signals
            WHERE regime IS NOT NULL
            GROUP BY date(created_at)
        ) letzter ON date(h.created_at) = letzter.tag AND h.created_at = letzter.max_created_at
        ORDER BY tag DESC
        LIMIT ?
        """,
        (limit_tage,),
    ).fetchall()
    return [{"tag": row["tag"], "regime": row["regime"], "regime_source": row["regime_source"]} for row in rows]


def update_hebel_signal_outcome(
    conn: sqlite3.Connection,
    hebel_signal_id: int,
    status: str,
    entschieden_am: str | None = None,
    realisiertes_crv: float | None = None,
    datenquelle: str | None = None,
    max_realisiertes_crv: float | None = None,
    mindestziel_erreicht_am: str | None = None,
) -> None:
    """Wie update_signal_outcome(), aber fuer hebel_signals (2026-07-15, Hebel-
    Backward-Tracking - siehe agent/krypto/hebel_backward_tracking.py).
    max_realisiertes_crv/mindestziel_erreicht_am siehe update_signal_outcome()."""
    conn.execute(
        "UPDATE hebel_signals SET outcome_status = ?, outcome_geprueft_am = ?, "
        "outcome_entschieden_am = ?, outcome_realisiertes_crv = ?, "
        "outcome_datenquelle = ?, outcome_max_realisiertes_crv = ?, "
        "outcome_mindestziel_erreicht_am = ? WHERE id = ?",
        (
            status, _now_iso(), entschieden_am, realisiertes_crv, datenquelle,
            max_realisiertes_crv, mindestziel_erreicht_am, hebel_signal_id,
        ),
    )
    conn.commit()


def update_hebel_signal_veto_shadow_outcome(
    conn: sqlite3.Connection,
    hebel_signal_id: int,
    status: str,
    entschieden_am: str | None = None,
    realisiertes_crv: float | None = None,
    max_realisiertes_crv: float | None = None,
    mindestziel_erreicht_am: str | None = None,
) -> None:
    """Wie update_signal_veto_shadow_outcome(), aber fuer hebel_signals (2026-07-28,
    siehe _HEBEL_SIGNAL_VETO_SHADOW_NEW_COLUMNS-Docstring)."""
    conn.execute(
        "UPDATE hebel_signals SET veto_outcome_status = ?, veto_outcome_geprueft_am = ?, "
        "veto_outcome_entschieden_am = ?, veto_outcome_realisiertes_crv = ?, "
        "veto_outcome_max_realisiertes_crv = ?, veto_outcome_mindestziel_erreicht_am = ? "
        "WHERE id = ?",
        (
            status, _now_iso(), entschieden_am, realisiertes_crv,
            max_realisiertes_crv, mindestziel_erreicht_am, hebel_signal_id,
        ),
    )
    conn.commit()


def update_hebel_signal_selbst_halten_outcome(
    conn: sqlite3.Connection,
    hebel_signal_id: int,
    status: str,
    entschieden_am: str | None = None,
    realisiertes_crv: float | None = None,
    max_realisiertes_crv: float | None = None,
    mindestziel_erreicht_am: str | None = None,
) -> None:
    """Wie update_signal_selbst_halten_outcome(), aber fuer hebel_signals
    (2026-07-31, siehe _HEBEL_SIGNAL_SELBST_HALTEN_NEW_COLUMNS-Docstring)."""
    conn.execute(
        "UPDATE hebel_signals SET selbst_halten_outcome_status = ?, "
        "selbst_halten_outcome_geprueft_am = ?, selbst_halten_outcome_entschieden_am = ?, "
        "selbst_halten_outcome_realisiertes_crv = ?, selbst_halten_outcome_max_realisiertes_crv = ?, "
        "selbst_halten_outcome_mindestziel_erreicht_am = ? WHERE id = ?",
        (
            status, _now_iso(), entschieden_am, realisiertes_crv,
            max_realisiertes_crv, mindestziel_erreicht_am, hebel_signal_id,
        ),
    )
    conn.commit()


def update_hebel_signal_zai_gegenpruefung(
    conn: sqlite3.Connection,
    hebel_signal_id: int,
    urteil: str | None,
    kurzbegruendung: str | None,
    eigene_richtung: str | None = None,
    uebereinstimmung: str | None = None,
    richtung_kurzbegruendung: str | None = None,
) -> None:
    """Nachtrag 2026-07-26 (Z.ai-Gegenpruefungslogik, siehe agent/krypto/
    gegenpruefung.py) - bewusst NACHTRAEGLICHES Update statt Teil des initialen
    insert_hebel_signal()-Inserts: Z.ai hat einen 150s-Timeout
    (api/zai.py::REQUEST_TIMEOUT_SECONDS), die eigentliche Signal-Erstellung +
    E-Mail-Versand (on_signal_ready-Callback, siehe budget_allocator.py) soll
    davon NICHT verzoegert werden (siehe project_email_latenz_fix_batch_
    notification.md - genau diese Latenz wurde dort bereits einmal behoben,
    ein synchroner Call vor dem Insert haette sie wieder eingefuehrt). Die
    Gegenpruefung laeuft deshalb NACH insert_hebel_signal(), aktualisiert die
    bereits gespeicherte Zeile per id.

    Erweitert (2026-07-26, gleicher Tag) um den unabhaengigen Richtungs-
    Abgleich - die drei neuen Parameter sind optional (Default None), damit
    ein Aufruf ohne den zweiten Z.ai-Call (z.B. falls dieser fehlschlaegt)
    weiterhin nur die urspruenglichen zwei Felder setzt, ohne die anderen
    versehentlich auf None zurueckzusetzen, WENN der Aufrufer sie einfach
    weglaesst - Vorsicht: ruft man diese Funktion zweimal fuer denselben
    Datensatz auf (z.B. erst Konsistenz-, dann Richtungs-Ergebnis), ueberschreibt
    der zweite Aufruf die ersten beiden Felder mit None, falls sie nicht erneut
    mitgegeben werden. hebel_pipeline.py::_zai_gegenpruefung_im_hintergrund()
    ruft deshalb IMMER alle fuenf Werte in einem einzigen Aufruf mit."""
    conn.execute(
        "UPDATE hebel_signals SET zai_gegenpruefung_urteil = ?, "
        "zai_gegenpruefung_kurzbegruendung = ?, zai_eigene_richtung = ?, "
        "zai_uebereinstimmung = ?, zai_richtung_kurzbegruendung = ? WHERE id = ?",
        (
            urteil, kurzbegruendung, eigene_richtung, uebereinstimmung,
            richtung_kurzbegruendung, hebel_signal_id,
        ),
    )
    conn.commit()


def update_signal_zai_gegenpruefung(
    conn: sqlite3.Connection,
    signal_id: int,
    urteil: str | None,
    kurzbegruendung: str | None,
    eigene_richtung: str | None = None,
    uebereinstimmung: str | None = None,
    richtung_kurzbegruendung: str | None = None,
) -> None:
    """Spot-family-Pendant zu update_hebel_signal_zai_gegenpruefung() - jetzt
    mit identischer 5-Werte-Signatur (Nachtrag 2026-07-27, Ausweitung von Z.ai
    auf alle Assetklassen: Krypto-Spot/Aktien/Rohstoffe/Themen-ETF/Hedge).
    Die 3 neuen Parameter sind optional (Default None), damit ein Aufruf ohne
    den zweiten Z.ai-Call (z.B. falls dieser fehlschlaegt) weiterhin nur die
    urspruenglichen zwei Felder setzt. Vorsicht: ruft man diese Funktion
    zweimal fuer denselben Datensatz auf, ueberschreibt der zweite Aufruf die
    zuvor gesetzten Felder mit None, falls sie nicht erneut mitgegeben werden
    - exakt dieselbe Warnung wie bei update_hebel_signal_zai_gegenpruefung().
    agent/krypto/gegenpruefung.py::fuehre_beide_calls_im_hintergrund() ruft
    deshalb IMMER alle fuenf Werte in einem einzigen Aufruf mit."""
    conn.execute(
        "UPDATE signals SET zai_gegenpruefung_urteil = ?, zai_gegenpruefung_kurzbegruendung = ?, "
        "zai_eigene_richtung = ?, zai_uebereinstimmung = ?, zai_richtung_kurzbegruendung = ? "
        "WHERE id = ?",
        (
            urteil, kurzbegruendung, eigene_richtung, uebereinstimmung,
            richtung_kurzbegruendung, signal_id,
        ),
    )
    conn.commit()


# --- WANN LIEF DIESER JOB ZULETZT? (16.08.2026) ---------------------------
#
# DER ANLASS, gemessen am NB-Export vom 16.08.: fuenf taegliche Cron-Jobs
# zwischen 06:00 und 07:15 liefen in 48 Stunden zusammen VIER Mal - der
# Ausstiegs-Job gar nicht.
#
#     ausstiegs_job          0x   (cron 07:15)
#     backward_tracking      1x   (cron 06:00)
#     portfolio_wert         1x   (cron 06:30)
#     refresh_ohlc           1x   (24-h-Takt)
#
# KEIN DEFEKT IN DEN JOBS. Die App war 24,6 von 48 Stunden aus, in 16 Fenstern
# ueber zehn Minuten, bei elf Neustarts - und ein Cron trifft nur, wenn sie zur
# Uhrzeit laeuft. APScheduler holt nichts nach: der Jobstore liegt im Speicher
# und ist nach einem Neustart leer.
#
# WARUM NICHT EINFACH "BEIM START IMMER LAUFEN". Genau davor warnt der
# Kommentar an `refresh_ohlc` seit dem 12.07.: ein teurer Job waere dann bei
# JEDEM Neustart faellig, auch nach einem Absturz vor fuenf Minuten. Bei elf
# Neustalten am Tag waere das elfmal.
#
# Deshalb ein Zeitstempel: nachgeholt wird nur, was HEUTE noch nicht lief.
# --- EXTERNE ZEITREIHEN (16.08.2026) ---------------------------------------
#
# EINE TABELLE STATT DREI. Rolle G bekommt Zug um Zug Quellen, die alle
# dieselbe Form haben: eine Groesse je Datum, von aussen geholt, gebraucht wird
# ihr PERZENTIL in der eigenen Geschichte. COT (woechentlich), Boersenfluesse
# (taeglich), spaeter Short Interest (halbmonatlich) und Insiderkaeufe.
#
# Drei eigene Tabellen waeren drei Schemamigrationen, drei Lesefunktionen und
# drei Stellen, an denen dasselbe Perzentil anders gerechnet wird. Die
# Entscheidung faellt hier einmal - Nutzervorgabe vom 16.08.: *"entscheide du
# wegen Cache und Datenbank"*.
#
# WARUM UEBERHAUPT SPEICHERN, wo die Anbieter doch Historie liefern? Drei
# Gruende, und der dritte ist der wichtigste:
#   1. Rolle G laeuft je Signal - ohne Speicher holt ein Lauf dieselbe Reihe
#      mehrfach.
#   2. Faellt das Netz aus, steht sonst gar kein Fakt zur Verfuegung.
#   3. NACHVOLLZIEHBARKEIT: was das Modell damals sah, laesst sich spaeter
#      nur nachlesen, wenn es jemand aufgeschrieben hat. Genau daran ist die
#      Bewertung der Signale vom 14.08. gescheitert.
# Woher die Finanzierungsrate stammt - Kraken, seit dem 16.08. auch so
# beschriftet. Die Reihenfolge ist der UEBERGANG: rund 40.000 Altzeilen tragen
# den Wert noch unter den drei Boersenetiketten. Faellt die kraken-Reihe zu
# kurz aus, wird dort nachgesehen.
FUNDING_QUELLEN = ("kraken", "binance")
FUNDING_MINDESTREIHE = 30


def lies_funding_reihe(conn: sqlite3.Connection, symbol: str,
                       grenze: int = 400, *, seit: str | None = None,
                       bis: str | None = None, mit_zeit: bool = False) -> list:
    """Die Finanzierungsrate eines Symbols - ABSTEIGEND, juengste zuerst.

    EINE DEFINITION FUER ALLE LESER. Vor dem 16.08. las jeder Aufrufer selbst
    `WHERE exchange = 'binance'`, weil dort derselbe Kraken-Wert lag wie in
    allen anderen Zeilen. Seit die Etiketten stimmen, gibt es genau eine
    Stelle, die weiss, wo der Wert steht - sonst waere der Uebergang drei
    Uebergaenge, und einer davon wuerde vergessen.

    ⚠️ DER RUECKFALL IST BEFRISTET. Sobald die kraken-Reihe lang genug ist
    (bei einem 15-Minuten-Takt nach gut acht Stunden), greift er nicht mehr.
    Wer ihn in ein paar Wochen entfernt, aendert nichts am Verhalten.

    ⚠️⚠️ `seit` / `bis` / `mit_zeit` (Schritt 54, 14.09.2026, Befund 2.452).
    Ohne sie liest die Funktion die letzten `grenze` Zeilen, egal wie alt -
    genau so kamen eingefrorene Werte als aktuell in Rolle BC und Rolle G.
    `positionierung` liest seither ein ZEITFENSTER und braucht den Zeitpunkt
    je Wert, um das Alter zu pruefen. Mit `mit_zeit` kommen
    (fetched_at, wert)-Paare zurueck.

    MIT ZEITFENSTER GILT EIN ZWEITER RUECKFALL: erreicht keine Quelle die
    Mindestreihe, kommt die erste NICHT LEERE zurueck. Sonst saehe eine frisch
    anlaufende Kraken-Reihe (nach einem Ausfall) wie ,keine Angabe' aus. Der
    Aufrufer entscheidet ueber die Mindestlaenge selbst. OHNE Zeitfenster
    bleibt das Verhalten fuer die alten Leser unveraendert."""
    erste = None
    for quelle in FUNDING_QUELLEN:
        sql = ("SELECT fetched_at, funding_rate FROM open_interest_snapshot "
               "WHERE symbol = ? AND exchange = ? AND funding_rate IS NOT NULL")
        werte: list = [str(symbol).upper(), quelle]
        if seit is not None:
            sql += " AND fetched_at >= ?"
            werte.append(seit)
        if bis is not None:
            sql += " AND fetched_at <= ?"
            werte.append(bis)
        sql += " ORDER BY fetched_at DESC LIMIT ?"
        werte.append(int(grenze))
        try:
            paare = [(r[0], r[1]) for r in conn.execute(sql, werte)]
        except sqlite3.Error as exc:
            logger.info("Funding %s/%s nicht lesbar: %s", symbol, quelle, exc)
            continue
        zeilen = paare if mit_zeit else [p[1] for p in paare]
        if len(zeilen) >= FUNDING_MINDESTREIHE:
            return zeilen
        if zeilen and erste is None:
            erste = zeilen
        if zeilen and quelle == FUNDING_QUELLEN[-1] and seit is None:
            return zeilen
    if seit is not None and erste is not None:
        return erste
    return []


def schreibe_externe_reihe(conn: sqlite3.Connection, quelle: str,
                           schluessel: str, punkte: list) -> int:
    """`punkte` sind (datum, wert)-Paare. Gibt die Zahl der Zeilen zurueck.

    UPSERT statt INSERT: die Anbieter korrigieren Berichte nachtraeglich - die
    CFTC tut das regelmaessig. Ein `INSERT OR IGNORE` wuerde die Korrektur
    verwerfen und dauerhaft den ersten, falschen Wert fuehren."""
    stempel = datetime.now(timezone.utc).isoformat(timespec="seconds")
    zeilen = [(str(quelle), str(schluessel), str(d), float(w), stempel)
              for d, w in (punkte or []) if w is not None]
    if not zeilen:
        return 0
    conn.executemany(
        "INSERT INTO externe_reihe (quelle, schluessel, datum, wert, geholt_am) "
        "VALUES (?, ?, ?, ?, ?) "
        "ON CONFLICT(quelle, schluessel, datum) DO UPDATE SET "
        "wert = excluded.wert, geholt_am = excluded.geholt_am", zeilen)
    conn.commit()
    return len(zeilen)


def lies_externe_reihe(conn: sqlite3.Connection, quelle: str, schluessel: str,
                       grenze: int = 400) -> list:
    """Die juengsten `grenze` Punkte, AUFSTEIGEND - [(datum, wert), ...].

    Aufsteigend, weil jeder Aufrufer die Reihe chronologisch braucht; das
    Umdrehen an vier Stellen waere vier Gelegenheiten, es zu vergessen."""
    try:
        zeilen = conn.execute(
            "SELECT datum, wert FROM externe_reihe "
            "WHERE quelle = ? AND schluessel = ? "
            "ORDER BY datum DESC LIMIT ?",
            (str(quelle), str(schluessel), int(grenze))).fetchall()
    except sqlite3.Error as exc:
        logger.info("externe Reihe %s/%s nicht lesbar: %s", quelle, schluessel, exc)
        return []
    return [(str(z[0]), float(z[1])) for z in reversed(zeilen)]


def alter_externe_reihe(conn: sqlite3.Connection, quelle: str,
                        schluessel: str) -> float | None:
    """Wie viele Stunden ist der juengste ABRUF her? None heisst: nie geholt.

    NICHT das Datum des juengsten Punktes - das ist bei woechentlichen
    Berichten bis zu sieben Tage alt, ohne dass etwas fehlt. Gefragt ist, wann
    wir zuletzt NACHGESEHEN haben."""
    try:
        z = conn.execute(
            "SELECT MAX(geholt_am) FROM externe_reihe "
            "WHERE quelle = ? AND schluessel = ?",
            (str(quelle), str(schluessel))).fetchone()
    except sqlite3.Error:
        return None
    if not z or not z[0]:
        return None
    try:
        gestempelt = datetime.fromisoformat(str(z[0]))
        if gestempelt.tzinfo is None:
            gestempelt = gestempelt.replace(tzinfo=timezone.utc)
        return (datetime.now(timezone.utc) - gestempelt).total_seconds() / 3600.0
    except ValueError:
        return None


def merke_joblauf(conn: sqlite3.Connection, job_id: str) -> None:
    """Haelt fest, dass dieser Job gelaufen ist.

    STILL BEI EINEM FEHLER. Ein Job, der seine Arbeit getan hat, darf nicht
    daran scheitern, dass die Buchhaltung darueber klemmt."""
    try:
        conn.execute("CREATE TABLE IF NOT EXISTS job_laeufe ("
                     "job_id TEXT PRIMARY KEY, zuletzt_am TEXT NOT NULL)")
        conn.execute("INSERT INTO job_laeufe (job_id, zuletzt_am) VALUES (?,?) "
                     "ON CONFLICT(job_id) DO UPDATE SET zuletzt_am = excluded.zuletzt_am",
                     (str(job_id), _now_iso()))
        conn.commit()
    except sqlite3.Error as exc:
        logger.info("Joblauf %s nicht vermerkt: %s", job_id, exc)


def letzter_joblauf(conn: sqlite3.Connection, job_id: str) -> str | None:
    """Zeitstempel des letzten Laufs - oder None, wenn nie gelaufen.

    None heisst NIE, nicht 'unbekannt': fehlt die Tabelle, hat auch nie ein
    Job sie gefuellt. Der Aufrufer darf daraus 'jetzt nachholen' machen."""
    try:
        conn.execute("CREATE TABLE IF NOT EXISTS job_laeufe ("
                     "job_id TEXT PRIMARY KEY, zuletzt_am TEXT NOT NULL)")
        r = conn.execute("SELECT zuletzt_am FROM job_laeufe WHERE job_id = ?",
                         (str(job_id),)).fetchone()
        return (r["zuletzt_am"] if r is not None and hasattr(r, "keys")
                else (r[0] if r else None))
    except sqlite3.Error as exc:
        logger.info("Joblauf %s nicht lesbar: %s", job_id, exc)
        return None


def record_api_health_success(conn: sqlite3.Connection, source: str) -> None:
    """Passives API-Gesundheits-Tracking (2026-07-15, siehe database/api_health.py::
    track_api_health()) - Upsert, laesst etwaige Fehler-Felder unangetastet (ein
    Erfolg loescht nicht die Erinnerung an den letzten Fehler, get_api_health_status()
    vergleicht beide Zeitstempel)."""
    conn.execute(
        "INSERT INTO api_health_status (source, last_success_at) VALUES (?, ?) "
        "ON CONFLICT(source) DO UPDATE SET last_success_at = excluded.last_success_at",
        (source, _now_iso()),
    )
    conn.commit()


def _bereinige_schluessel_in_api_health(conn: sqlite3.Connection) -> int:
    """Schon gespeicherte Fehlertexte nachtraeglich maskieren (15.09.2026).

    Befund 2.453-fredkey: am Notebook stand der FRED-Schluessel im Klartext in
    `api_health_status`. Laeuft bei jedem Start (in `init_db`), idempotent - ein
    maskierter Text aendert sich nicht mehr. Gibt die Zahl der bereinigten Zeilen
    zurueck."""
    from geheimnisse import maskiere
    try:
        zeilen = conn.execute(
            "SELECT source, last_error_message FROM api_health_status "
            "WHERE last_error_message LIKE '%=%'").fetchall()
    except sqlite3.Error:
        return 0
    n = 0
    for zeile in zeilen:
        quelle, text = zeile[0], zeile[1]
        neu = maskiere(text)
        if neu != text:
            conn.execute("UPDATE api_health_status SET last_error_message = ? "
                         "WHERE source = ?", (neu, quelle))
            n += 1
    if n:
        conn.commit()
    return n


def record_api_health_error(conn: sqlite3.Connection, source: str, error_type: str, error_message: str) -> None:
    """Wie record_api_health_success(), aber fuer einen Fehlschlag - laesst
    last_success_at unangetastet.

    ⚠️ MASKIERT SELBST (15.09.2026, 2.453-fredkey) - zusaetzlich zu
    `track_api_health`, damit auch ein anderer Aufrufer keinen Schluessel
    speichert."""
    from geheimnisse import maskiere
    error_message = maskiere(error_message)
    conn.execute(
        "INSERT INTO api_health_status (source, last_error_at, last_error_type, last_error_message) "
        "VALUES (?, ?, ?, ?) "
        "ON CONFLICT(source) DO UPDATE SET last_error_at = excluded.last_error_at, "
        "last_error_type = excluded.last_error_type, last_error_message = excluded.last_error_message",
        (source, _now_iso(), error_type, error_message),
    )
    conn.commit()


def aktueller_monat_utc() -> str:
    """Gemeinsamer Monats-Schluessel ("YYYY-MM", UTC) fuer das Kontingent-
    Tracking unten - EINE Quelle der Wahrheit fuer Schreiber (increment_
    api_call_counter) UND Leser (scheduler/background.py::
    coingecko_quota_check_job), damit beide niemals auseinanderlaufen."""
    return datetime.now(timezone.utc).strftime("%Y-%m")


def increment_api_call_counter(conn: sqlite3.Connection, source: str,
                               tag: str | None = None,
                               schritt: int = 1) -> int:
    """Kontingent-Tracking (2026-07-31, siehe api_call_kontingent-Tabellen-
    Kommentar). Erhoeht den Zaehler fuer `source` im aktuellen UTC-Monat um 1
    und gibt den neuen Stand zurueck (fuer den Aufrufer, der ggf. sofort eine
    Warnschwelle pruefen will, ohne einen zweiten SELECT zu brauchen).

    Erhoeht zusaetzlich den Tages-Zaehler (2026-08-01, siehe api_call_
    kontingent_taeglich-Tabellenkommentar) - gleicher Aufrufer, gleiche
    Transaktion, kein zweiter Fehlerpunkt.

    `tag` ist seit 2026-08-09 ueberschreibbar. Grund: Googles Free-Tier-
    Kontingent setzt zu Mitternacht PAZIFIK zurueck, nicht zu Mitternacht UTC -
    sieben bis acht Stunden Versatz. Ein UTC-Tageszaehler steht in genau dem
    Fenster auf 0, in dem Google noch den Vortag zaehlt. Wer gegen ein echtes
    Anbieter-Kontingent buchen will, reicht dessen Tagesschluessel herein;
    alle bestehenden Aufrufer bleiben unveraendert auf UTC."""
    monat = aktueller_monat_utc()
    tag = tag or heutiges_datum_utc()
    # `schritt` seit 14.08.2026 (O-25). Groq begrenzt nicht die Anfragen,
    # sondern die TOKEN je Tag (100.000 gegen 1.000 Anfragen) - der bindende
    # Wert ist der erste. Dieselbe Tabelle und dieselbe Transaktion dafuer zu
    # nutzen ist richtig: es ist derselbe Vorgang, nur in einer anderen
    # Einheit. Eine zweite Tabelle haette einen zweiten Fehlerpunkt und eine
    # zweite Aufraeumregel gebraucht.
    #
    # Die EINHEIT steckt im `source`-Schluessel ("groq" gegen "groq:token") -
    # wer beide vermischt, bekommt Unsinn, und das faellt sofort auf.
    schritt = max(0, int(schritt))
    if schritt == 0:
        return get_api_call_counter(conn, source, monat)
    conn.execute(
        "INSERT INTO api_call_kontingent (source, monat, anzahl) VALUES (?, ?, ?) "
        "ON CONFLICT(source, monat) DO UPDATE SET anzahl = anzahl + ?",
        (source, monat, schritt, schritt),
    )
    conn.execute(
        "INSERT INTO api_call_kontingent_taeglich (source, tag, anzahl) "
        "VALUES (?, ?, ?) "
        "ON CONFLICT(source, tag) DO UPDATE SET anzahl = anzahl + ?",
        (source, tag, schritt, schritt),
    )
    conn.commit()
    row = conn.execute(
        "SELECT anzahl FROM api_call_kontingent WHERE source = ? AND monat = ?",
        (source, monat),
    ).fetchone()
    return row["anzahl"]


def get_api_call_counter(conn: sqlite3.Connection, source: str, monat: str | None = None) -> int:
    """Reiner Lesezugriff (Remote-Status-Karte, coingecko_quota_check_job) -
    0, wenn fuer den Monat noch kein einziger Call gezaehlt wurde."""
    monat = monat or aktueller_monat_utc()
    row = conn.execute(
        "SELECT anzahl FROM api_call_kontingent WHERE source = ? AND monat = ?",
        (source, monat),
    ).fetchone()
    return row["anzahl"] if row else 0


def get_llm_budget_zaehler(conn: sqlite3.Connection, provider: str) -> int:
    """Tages-Budgetzaehler eines LLM-Anbieters - ECHTE AUFRUFE (2026-08-09).

    Warum nicht `count_real_llm_calls_today_by_provider()`: das zaehlt
    Signal-ZEILEN. Ein fehlgeschlagener Aufruf erzeugt keine Zeile und blieb
    damit unsichtbar - am 07.08. stand Mistrals Zaehler den ganzen Tag auf 0,
    waehrend jeder Kandidat dort ein 402 kassierte, und
    `mistral_budget_erschoepft` konnte nie True werden.

    RUECKFALL statt Absturz: `api_call_kontingent_taeglich` existiert erst seit
    2026-08-01. Auf einer aelteren Datei (alte Sicherung, fremde Kopie) wuerde
    ein harter Zugriff den ganzen Allocator mitnehmen - fuer einen Zaehler.
    Deshalb faellt die Funktion auf den alten Zaehler zurueck und schreibt eine
    WARNUNG: der Lauf geht weiter, aber die Ursache steht im Log statt still zu
    bleiben (siehe Memory feedback_fail_soft_ist_fail_silent).
    """
    try:
        return get_api_call_counter_taeglich(conn, provider)
    except sqlite3.OperationalError as exc:
        logger.warning(
            "Budget-Zaehler: api_call_kontingent_taeglich nicht lesbar (%s) - falle auf den "
            "alten Datensatz-Zaehler zurueck. Der zaehlt FEHLGESCHLAGENE Aufrufe NICHT mit, "
            "das Tagesbudget greift also zu spaet. init_db() legt die Tabelle an.", exc,
        )
        return count_real_llm_calls_today_by_provider(conn, f"{provider}:")


def get_api_call_counter_taeglich(conn: sqlite3.Connection, source: str, tag: str | None = None) -> int:
    """Tages-Pendant zu get_api_call_counter() (2026-08-01) - 0, wenn fuer
    den Tag noch kein einziger Call gezaehlt wurde."""
    tag = tag or heutiges_datum_utc()
    row = conn.execute(
        "SELECT anzahl FROM api_call_kontingent_taeglich WHERE source = ? AND tag = ?",
        (source, tag),
    ).fetchone()
    return row["anzahl"] if row else 0


def has_quota_warnung_been_sent(conn: sqlite3.Connection, source: str, monat: str, schwelle_prozent: int) -> bool:
    row = conn.execute(
        "SELECT 1 FROM api_call_kontingent_warnung_gesendet "
        "WHERE source = ? AND monat = ? AND schwelle_prozent = ?",
        (source, monat, schwelle_prozent),
    ).fetchone()
    return row is not None


def record_quota_warnung_sent(conn: sqlite3.Connection, source: str, monat: str, schwelle_prozent: int) -> None:
    conn.execute(
        "INSERT OR IGNORE INTO api_call_kontingent_warnung_gesendet "
        "(source, monat, schwelle_prozent, gesendet_am) VALUES (?, ?, ?, ?)",
        (source, monat, schwelle_prozent, _now_iso()),
    )
    conn.commit()


def get_api_health_status(conn: sqlite3.Connection) -> dict[str, dict]:
    """Liest alle bekannten Quellen mit einem abgeleiteten 'status'-Feld:
    'ok' (letzter Erfolg ist juenger als/gleichauf mit dem letzten Fehler, oder es
    gab noch nie einen Fehler), 'fehler' (letzter Fehler ist juenger als der letzte
    Erfolg, oder es gab noch nie einen Erfolg), 'unbekannt' (weder Erfolg noch
    Fehler bisher aufgezeichnet - sollte praktisch nicht vorkommen, da ein Upsert
    immer mindestens ein Feld setzt)."""
    rows = conn.execute("SELECT * FROM api_health_status").fetchall()
    ergebnis: dict[str, dict] = {}
    for row in rows:
        last_success_at = row["last_success_at"]
        last_error_at = row["last_error_at"]
        if last_success_at is None and last_error_at is None:
            status = "unbekannt"
        elif last_error_at is None:
            status = "ok"
        elif last_success_at is None:
            status = "fehler"
        else:
            status = "ok" if last_success_at >= last_error_at else "fehler"
        ergebnis[row["source"]] = {
            "status": status,
            "last_success_at": last_success_at,
            "last_error_at": last_error_at,
            "last_error_type": row["last_error_type"],
            "last_error_message": row["last_error_message"],
        }
    return ergebnis


def record_oi_abdeckung_ergebnis(conn: sqlite3.Connection, symbol: str, erfolg: bool) -> int:
    """OI-Abdeckungs-Status je Symbol (2026-07-19, siehe Schema-Kommentar) -
    bei Erfolg wird der Fehlschlag-Zaehler zurueckgesetzt und letzter_erfolg_at
    aktualisiert; bei Fehlschlag nur der Zaehler erhoeht (letzter_erfolg_at
    bleibt als "wann zuletzt ok" stehen). Gibt den NEUEN Zaehlerstand zurueck,
    damit der Aufrufer (hebel_screening.py) ohne zweite Abfrage weiss, ob
    gerade eine Schwelle ueberschritten wurde."""
    if erfolg:
        conn.execute(
            "INSERT INTO oi_abdeckung_status (symbol, konsekutive_fehlschlaege, letzter_erfolg_at) "
            "VALUES (?, 0, ?) "
            "ON CONFLICT(symbol) DO UPDATE SET konsekutive_fehlschlaege = 0, letzter_erfolg_at = excluded.letzter_erfolg_at",
            (symbol, _now_iso()),
        )
        conn.commit()
        return 0
    conn.execute(
        "INSERT INTO oi_abdeckung_status (symbol, konsekutive_fehlschlaege) VALUES (?, 1) "
        "ON CONFLICT(symbol) DO UPDATE SET konsekutive_fehlschlaege = konsekutive_fehlschlaege + 1",
        (symbol,),
    )
    conn.commit()
    row = conn.execute(
        "SELECT konsekutive_fehlschlaege FROM oi_abdeckung_status WHERE symbol = ?", (symbol,)
    ).fetchone()
    return row["konsekutive_fehlschlaege"]


def get_oi_abdeckung_status(conn: sqlite3.Connection) -> dict[str, dict]:
    """Fuer die GUI (Watchlist-Tab-Markierung) - kompletter Status aller
    jemals gescreenten Symbole, keine Filterung nach Schwelle (das entscheidet
    der Aufrufer/die UI selbst anhand von config.yaml)."""
    rows = conn.execute("SELECT * FROM oi_abdeckung_status").fetchall()
    return {row["symbol"]: dict(row) for row in rows}


def get_symbole_mit_ueberschrittener_oi_schwelle(
    conn: sqlite3.Connection, schwelle: int, cooldown_stunden: float,
) -> list[str]:
    """Symbole, die die Fehlschlag-Schwelle erreicht/ueberschritten haben UND
    entweder noch nie gemeldet wurden oder deren letzte Meldung laenger als
    der Cooldown zurueckliegt (verhindert taegliche Wiederholungs-Mails fuer
    ein bereits bekanntes, weiterhin ungeloestes Problem, gleiches Prinzip wie
    scheduler/background.py::_notify_cash_veto_warning()).

    BUGFIX (2026-07-20, echter Nutzer-Fund: CANTON wurde ueber den Hebel-
    Pruefung-Toggle abgeschaltet, meldete aber weiter per E-Mail). Grund:
    `oi_abdeckung_status.konsekutive_fehlschlaege` wird ausschliesslich in
    hebel_screening.py::run_hebel_screening() erhoeht/zurueckgesetzt - sobald
    ein Symbol per Toggle aus der Neuentdeckung ausgeschlossen ist (siehe
    dortiger Docstring), laeuft fuer dieses Symbol schlicht kein Lauf mehr,
    der Zaehler bleibt fuer immer auf dem letzten Stand eingefroren. Ohne
    diesen JOIN blieb ein einmal ueber der Schwelle liegender, dann
    abgeschalteter Zaehler trotzdem dauerhaft >= schwelle und loeste nach
    jedem Cooldown-Ablauf eine neue, inhaltlich falsche "seit N Laeufen"-
    Warnmail aus, obwohl laengst keine neuen Laeufe mehr stattfanden.
    COALESCE-Default 1 (erlaubt), da fehlende asset_hebel_settings-Zeile
    laut get_hebel_pruefung_erlaubt() ebenfalls "erlaubt" bedeutet."""
    grenze = (datetime.now(timezone.utc) - timedelta(hours=cooldown_stunden)).isoformat()
    rows = conn.execute(
        "SELECT o.symbol FROM oi_abdeckung_status o "
        "LEFT JOIN asset_hebel_settings s ON s.symbol = o.symbol "
        "WHERE o.konsekutive_fehlschlaege >= ? "
        "AND (o.zuletzt_gemeldet_at IS NULL OR o.zuletzt_gemeldet_at < ?) "
        "AND COALESCE(s.hebel_pruefung_erlaubt, 0) = 1",        # O18: keine Zeile = aus (Opt-in)
        (schwelle, grenze),
    ).fetchall()
    return [row["symbol"] for row in rows]


def set_oi_abdeckung_gemeldet(conn: sqlite3.Connection, symbol: str) -> None:
    conn.execute(
        "UPDATE oi_abdeckung_status SET zuletzt_gemeldet_at = ? WHERE symbol = ?",
        (_now_iso(), symbol),
    )
    conn.commit()


# --- Portfolio-Wert-Historie (2026-08-04, Task #612) -------------------------
# Grundlage fuer Z-3/RM-7 (Drawdown-Notbremse) und die U-1-Drawdown-Anzeige.
# Tabellenkommentar in SCHEMA erklaert, warum es eine eigene Tabelle braucht.


def upsert_portfolio_wert(
    conn: sqlite3.Connection,
    datum: str,
    wert_eur: float,
    *,
    cash_eur: float = 0.0,
    symbole_gesamt: int = 0,
    symbole_ohne_kurs: int = 0,
    quelle: str,
    index_wert: float | None = None,
    mengen_json: str | None = None,
    commit: bool = True,
) -> None:
    """Einen Tageswert schreiben oder ersetzen.

    Bewusst ein UPSERT statt INSERT: ein Tag darf neu berechnet werden, ohne
    dass alte Zeilen von Hand geloescht werden muessen. Wird zuerst
    rekonstruiert und spaeter laufend erfasst, gewinnt der spaetere Schreiber -
    das ist gewollt, weil `laufend` die genauere Quelle ist (siehe SCHEMA).

    `commit=False` fuer Schleifen ueber viele Tage - der Aufrufer committet
    einmal am Ende statt 88 Mal.
    """
    conn.execute(
        "INSERT INTO portfolio_wert_historie "
        "(datum, wert_eur, cash_eur, symbole_gesamt, symbole_ohne_kurs, quelle, "
        " berechnet_am, index_wert, mengen_json) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?) "
        "ON CONFLICT(datum) DO UPDATE SET "
        "wert_eur = excluded.wert_eur, cash_eur = excluded.cash_eur, "
        "symbole_gesamt = excluded.symbole_gesamt, "
        "symbole_ohne_kurs = excluded.symbole_ohne_kurs, "
        "quelle = excluded.quelle, berechnet_am = excluded.berechnet_am, "
        "index_wert = excluded.index_wert, mengen_json = excluded.mengen_json",
        (datum, wert_eur, cash_eur, symbole_gesamt, symbole_ohne_kurs, quelle,
         _now_iso(), index_wert, mengen_json),
    )
    if commit:
        conn.commit()


def get_portfolio_wert_historie(
    conn: sqlite3.Connection, ab_datum: str | None = None
) -> list[dict]:
    """Die Zeitreihe aufsteigend nach Datum - so, wie eine Equity-Kurve
    gelesen wird. `symbole_ohne_kurs` kommt mit, damit Aufrufer Tage mit
    Datenluecken erkennen, statt einen zu niedrigen Wert fuer einen
    Kursrueckgang zu halten."""
    sql = "SELECT * FROM portfolio_wert_historie"
    params: tuple = ()
    if ab_datum:
        sql += " WHERE datum >= ?"
        params = (ab_datum,)
    sql += " ORDER BY datum"
    return [dict(row) for row in conn.execute(sql, params).fetchall()]

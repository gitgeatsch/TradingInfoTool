"""Hintergrund-Scheduler: periodischer Preis-Refresh in die SQLite-Cache (B-1)."""
from __future__ import annotations

import logging
import threading
import time
from datetime import datetime, timedelta, timezone

from apscheduler.events import (EVENT_JOB_ERROR, EVENT_JOB_EXECUTED,
                                EVENT_JOB_MISSED)
from apscheduler.schedulers.background import BackgroundScheduler

import database.db as db
import staleness
from api.history import backfill_all
from api.kraken import KRAKEN_PAIR_MAP
from api.kraken_history import backfill_all_ohlc
from api.yfinance_client import YFinanceClient
from api.yfinance_history import backfill_all_aktien_ohlc

logger = logging.getLogger(__name__)

# Remote-Steuer-Seite (2026-07-11): ein Lock pro Job, geteilt zwischen dem
# normalen Scheduler-Takt UND einem kuenftigen manuellen Remote-Trigger (siehe
# remote/server.py) - verhindert, dass derselbe Job doppelt gleichzeitig
# laeuft, egal wodurch die Kollision ausgeloest wird. _job_started_at haelt
# fest, seit wann ein Job laeuft (fuer eine "laeuft seit X Min"-Anzeige +
# Grundlage fuer den Not-Reset, siehe get_lock_status()/force_release_lock()).
refresh_prices_lock = threading.Lock()
refresh_securities_lock = threading.Lock()
marktscan_lock = threading.Lock()
bitpanda_holdings_lock = threading.Lock()
# Batch-Signal-Berechnung (2026-07-13) - der urspruengliche taegliche
# 05:00-Scheduler-Job ist seit Phase 5 (2026-07-14) entfernt (der Budget-
# Allocator uebernimmt Spot-Rotation jetzt im 15-Min-Takt, siehe
# hebel_screening_job()/budget_allocator.py). Der manuelle UI-Button
# (ui/signals_view.py) bleibt bestehen (Nutzer-Entscheidung) und nutzt diesen
# Lock weiterhin selbst (verhindert einen Doppel-Lauf bei Mehrfach-Klick).
signal_batch_lock = threading.Lock()
# Hebel-Screening (2026-07-14, Phase 1, siehe docs/hebel_positionsformel.md) -
# rein deterministisches Scoring, kein Groq-Aufruf, daher (noch) kein zweiter
# Ausloeser wie bei signal_batch_lock - Lock existiert trotzdem, falls spaeter
# ein manueller "Jetzt screenen"-Button dazukommt (gleiches Muster).
hebel_screening_lock = threading.Lock()
# Multi-Asset-Batch (2026-07-18, siehe agent/multi_asset_batch.py) - eigener
# Lock analog zu hebel_screening_lock, verhindert einen Doppel-Lauf bei
# ueberlappenden Intervallen (z.B. nach einem verspaeteten Neustart).
multi_asset_batch_lock = threading.Lock()
# Terminmarkt-Sammlung (Schritt 54, 14.09.2026) - EIGENER Lock, nicht der des
# Hebel-Screenings: in jenem Job laeuft auch die Rollen-Kette, und ein langer
# Umlauf haette das Sammeln sonst uebersprungen. Befund 2.452.
terminmarkt_lock = threading.Lock()
# Kursreihen der Boersentitel (15.09.2026, Befund 2.387-fortschreibung) - der
# Tagesjob UND die Eingabepruefung des Portfoliowerts laden ueber denselben Weg;
# der Lock verhindert, dass beide nach einem Aufwachen gleichzeitig laden.
refresh_aktien_ohlc_lock = threading.Lock()
_JOB_LOCKS = {
    "refresh_prices": refresh_prices_lock,
    "refresh_securities": refresh_securities_lock,
    "marktscan": marktscan_lock,
    "bitpanda_holdings": bitpanda_holdings_lock,
    "signal_batch": signal_batch_lock,
    "hebel_screening": hebel_screening_lock,
    "multi_asset_batch": multi_asset_batch_lock,
    "terminmarkt": terminmarkt_lock,
    "refresh_aktien_ohlc": refresh_aktien_ohlc_lock,
}
_job_started_at: dict[str, float] = {}
# Seit wann der Scheduler laeuft - Bezug der Terminmarkt-Frische. Eine App, die
# aus war, ist kein Datenausfall (`terminmarkt_sammlung.frische`). Gesetzt in
# `build_scheduler`; der Wert beim Import ist nur die Rueckfallebene.
_SCHEDULER_START = datetime.now(timezone.utc)
_TERMINMARKT_MELDEZUSTAND = None
# Hebel-Abgleich mit Bitpanda (15.09.2026, 2.453-hebelpos / 7d): eine Mail je
# Ausfall, und der letzte Fehlertext fuer diese Mail.
_HEBEL_ABGLEICH_MELDEZUSTAND = None
_HEBEL_ABGLEICH_FEHLER: str | None = None

REFRESH_INTERVAL_MINUTES = 15  # Verbrauchsreduzierung: 15 statt 5 Min (siehe Kap. 16/8,
# Monats-Kontingent-Rechnung 2026-07-06 - 5 Min haette zusammen mit dem taeglichen
# Historie-Refresh das 10.000/Monat-Limit ueberschritten)
HISTORY_REFRESH_INTERVAL_HOURS = 24
OHLC_REFRESH_INTERVAL_HOURS = 24  # eigener Job, oeffentliche Kraken-Endpunkte teilen sich
# kein Kontingent mit CoinGecko - unabhaengig vom Historie-Refresh getaktet
SECURITIES_REFRESH_INTERVAL_MINUTES = 15  # eigener Job (Multi-Asset-Tracking,
# Nutzer-Idee 2026-07-09) - yfinance hat keine offizielle Rate-Limit-Dokumentation,
# defensiv aehnlich wie der Krypto-Preis-Takt gewaehlt. Bewusst ein SEPARATER Job statt
# in refresh_prices_job() mit hineingemischt, damit ein yfinance-Ausfall den Krypto-
# Preis-Takt nicht blockiert (P-10-Isolation, gleiches Prinzip wie der Kraken-OHLC-Job).
BITPANDA_HOLDINGS_REFRESH_INTERVAL_MINUTES = 30  # 2026-07-11: seltener als der
# Preis-Takt (15 Min) - authentifizierter Call, Bestaende/Cash aendern sich
# normalerweise seltener als Marktpreise. Deckte urspruenglich NUR den Fiat-Cash-
# Anteil ab (die vollen Bestaende hatten einen interaktiven Rueckgangs-
# Bestaetigungsdialog, der sich nicht sauber aus einem Hintergrund-Thread aufrufen
# liess) - seit 2026-07-16 (Staking-Verifikation, siehe importer/bitpanda_sync.py
# Modul-Docstring) deckt derselbe Takt den KOMPLETTEN Bestandsabgleich ab
# (sync_from_bitpanda() macht Cash intern automatisch mit, kein separater Job
# mehr noetig).
COINGECKO_QUOTA_CHECK_INTERVAL_MINUTES = 60  # 2026-07-31, echte CoinGecko-80%-
# Warnmail ausgeloest (siehe Memory project_bug_runde_31_07_notebook_export) -
# reiner Lese-Check (siehe coingecko_quota_check_job() unten), der Zaehler
# selbst aendert sich pro Call in api/coingecko.py::CoinGeckoClient.
# _track_quota() - stuendlich reicht voellig, das Kontingent aendert sich
# langsam ueber Stunden/Tage, kein Grund fuer einen engeren Takt.
STALENESS_RECHECK_INTERVAL_MINUTES = 15  # 2026-07-23, echter Fund: _history_data_is_
# stale()/_ohlc_data_is_stale() liefen bisher NUR einmalig beim App-Start (siehe
# build_scheduler() unten). Landete der letzte Neustart zufaellig knapp VOR dem
# Ueberschreiten der 2-Tage-Schwelle (echter Fall: Neustart 07-22 23:26, Schwelle
# noch nicht ueberschritten) und lief die App danach durchgehend weiter (ueber
# Mitternacht hinweg), wurde das Ueberschreiten der Schwelle nie bemerkt - die
# Krypto-Kurshistorie blieb bis mind. 06:14 auf dem Stand 07-20 stehen, ALLE
# Hebel-/Spot-Kandidaten scheiterten die ganze Nacht (00:11-04:15, 390 Signale)
# am P-10-Gate, ohne dass je ein echter LLM-Call stattfand. Backtest gegen die
# echte Log-Timeline (backtest_staleness_watchdog.py): ein periodischer Recheck
# im 15-Min-Takt haette 389/390 dieser Signale gerettet (nur das allererste um
# 00:11 waere knapp vor dem ersten Tick noch verpasst worden). Gleicher Takt wie
# REFRESH_INTERVAL_MINUTES/HEBEL_SCREENING_INTERVAL_MINUTES - keine neue
# Kadenz-Klasse noetig.
# Terminmarkt-Sammlung (Schritt 54): derselbe Takt, den `positionierung` seit
# dem 16.08. voraussetzt - 15 Minuten.
TERMINMARKT_INTERVAL_MINUTES = 15
HEBEL_SCREENING_INTERVAL_MINUTES = 15  # muss mit config.yaml hebel_screening.
# intervall_minuten uebereinstimmen (wie bei allen anderen Jobs ist die Taktung selbst
# ein Python-Konstante, nur der aktiv-Schalter wird dynamisch aus config.yaml gelesen,
# siehe hebel_screening_job()) - kalibriert auf die reale Ø-Haltedauer echter
# Hebel-Positionen (1,1 Tage), siehe docs/hebel_positionsformel.md.
MULTI_ASSET_BATCH_CRON_HOURS = "9,19"  # 2026-07-20, Quotrix-Handelsfenster-Fix (siehe
# Memory project_bitpanda_exchange: Bitpanda-Aktien/ETFs/ETCs laufen seit 2026 ueber
# die Quotrix-Boerse, Handelszeiten Mo-Fr 07:30-23:00 CET, NICHT 24/7 wie Krypto).
# Vorher: reines "interval" alle MULTI_ASSET_BATCH_INTERVAL_HOURS=12 Std. MIT
# next_run_time=jetzt bei jedem Neustart - das konnte zu jeder Uhrzeit (auch
# nachts) ein Signal mit Kurszonen erzeugen, die auf einem Stunden/Tage alten
# Schlusskurs basierten UND vom Nutzer erst zum naechsten Handelsstart ueberhaupt
# umsetzbar waren. 09:00/19:00 CET liegen sicher im Handelsfenster (nach
# Handelsstart, deutlich vor Handelsschluss) UND nur an Handelstagen (day_of_week=
# mon-fri) - kein next_run_time-Sofortstart mehr, ein Neustart wartet bewusst bis
# zum naechsten reguleaeren Takt. Der eigentliche Re-Bewertungs-Rhythmus je Asset
# bleibt weiterhin ueber die Cooldown-Werte in config.yaml multi_asset_batch
# gesteuert, dieser Cron-Takt gibt nur den technischen Lauf-Rahmen vor.

# Job-Ausfall-Backoff (2026-07-12, letzter offener Betriebssicherheits-Punkt): Referenz
# auf die scheduler-Instanz selbst, gesetzt am Ende von build_scheduler() - noetig, damit
# _record_job_failure_for_backoff() den naechsten Lauf per scheduler.modify_job()
# verschieben kann, obwohl die *_job()-Funktionen selbst keine Scheduler-Referenz als
# Parameter bekommen (gleiches Modul-Level-Zugriffsmuster wie die Locks oben).
_scheduler_ref = None
# ⚠️ S-3 (11.09.2026): der Ereignis-Horcher braucht eine Verbindung, um
# jeden erfolgreichen Lauf zu vermerken. Dasselbe Muster wie
# `_scheduler_ref` - gesetzt beim Aufbau, sonst None, und dann tut der
# Horcher schlicht nichts.
_conn_factory_ref = None
# E-52 (03.10.2026): der Gemini-Client fuer die LLM-Sofortfassung der REGEL0 - DERSELBE wie fuer die Spot-Kette (eine Drossel,
# ein Tagesbudget je Modell). Gesetzt in build_scheduler; None heisst: der Block steht als *keine Auskunft* in der Mail.
_regel0_llm_client_ref = None
_consecutive_failures: dict[str, int] = {}
# Bewusst NUR die drei haeufig getakteten Jobs (15-30 Min) - bei den beiden
# 24-Stunden-Jobs (Historie/OHLC) und den Cron-getakteten Jobs (Marktscan/
# Backward-Tracking) ist der Normal-Takt bereits so gross, dass ein zusaetzliches
# Backoff keinen nennenswerten Nutzen haette (ein einzelner taeglicher Fehlschlag
# "haemmert" keine API).
_BACKOFF_BASE_INTERVAL_MINUTES = {
    "refresh_prices": REFRESH_INTERVAL_MINUTES,
    "refresh_securities_prices": SECURITIES_REFRESH_INTERVAL_MINUTES,
    "bitpanda_holdings": BITPANDA_HOLDINGS_REFRESH_INTERVAL_MINUTES,
}
_IMMEDIATE_START_MISFIRE_GRACE_SECONDS = 300  # siehe build_scheduler()-Kommentar (2026-07-19)
_STARTUP_STAGGER_SECONDS = 5  # siehe _staggered_start()-Docstring (2026-07-31)


def _neuer_scheduler() -> BackgroundScheduler:
    """K-MISFIRE (05.10.2026): der Scheduler mit einer Toleranz fuer ALLE Jobs.

    DER BEFUND (NB-Export 05.10. 12:40). `staleness_watchdog` und
    `coingecko_quota_check` starteten um 09:18:34 nur 1,07 s zu spaet (Last,
    kein Standby) - und loesten die Mail *Verpasster Lauf (Misfire)* aus.
    Ursache: Jobs ohne eigenes `misfire_grace_time` erben den APScheduler-
    Standard von **1 Sekunde**; der Fix vom 19.07. galt nur den Sofort-Start-
    Jobs.

    Jetzt gilt `_IMMEDIATE_START_MISFIRE_GRACE_SECONDS` (300 s) als Vorgabe
    fuer jeden Job. Ein Job mit eigenem Wert (z. B. 1800 s) behaelt ihn. Ein
    echter Standby von Minuten bis Stunden ueberschreitet 300 s weiter und
    meldet sich wie bisher (`_log_job_event`)."""
    return BackgroundScheduler(job_defaults={"misfire_grace_time": _IMMEDIATE_START_MISFIRE_GRACE_SECONDS})


def _misfire_text(event, jetzt: datetime | None = None) -> str:
    """Mailtext fuer EVENT_JOB_MISSED - mit der tatsaechlichen Verspaetung (K-MISFIRE 05.10.)."""
    geplant = getattr(event, "scheduled_run_time", None)
    if geplant is None:
        return "Verpasster Lauf (Misfire) - z. B. Rechner war im Standby oder ueberlastet."
    jetzt = jetzt or datetime.now(geplant.tzinfo or timezone.utc)
    sek = max(0.0, (jetzt - geplant).total_seconds())
    dauer = "%.0f s" % sek if sek < 120 else "%.0f min" % (sek / 60) if sek < 7200 else ("%.1f h" % (sek / 3600)).replace(".", ",")
    return ("Verpasster Lauf (Misfire) - geplant %s, %s zu spaet (Toleranz %d s). Z. B. Rechner war im Standby oder ueberlastet; "
            "der naechste regulaere Lauf kommt zum normalen Takt." % (geplant.astimezone().strftime("%d.%m. %H:%M:%S"), dauer,
                                                                       _IMMEDIATE_START_MISFIRE_GRACE_SECONDS))


def _staggered_start(index: int) -> datetime:
    """Verteilt die Sofort-Start-Jobs auf ein paar Sekunden Abstand statt alle
    exakt gleichzeitig zu starten (2026-07-31, Bug-Runde-Fund, siehe Memory
    project_bug_runde_31_07_notebook_export): mehrere Jobs trafen bei jedem
    Neustart gleichzeitig auf yfinance (refresh_securities_prices +
    refresh_aktien_ohlc) bzw. schrieben gleichzeitig in die SQLite-DB (ein
    "database is locked" bei hebel_screening beobachtet, 24s nach einem
    Neustart). Aendert NUR den Startzeitpunkt, nicht die Job-Logik selbst -
    jeder Job hat bereits sein eigenes Lock gegen Doppelausfuehrung (siehe
    Lock-Definitionen oben), die Staffelung interagiert damit nicht.
    index=0 startet weiterhin sofort (identisches Verhalten wie vor dieser
    Aenderung fuer den ersten Job)."""
    return datetime.now() + timedelta(seconds=index * _STARTUP_STAGGER_SECONDS)
_BACKOFF_MAX_MINUTES = 240  # Deckel 4 Std. - auch bei einem sehr langen Ausfall soll die
# App nach spaetestens 4 Std. wieder einen Versuch starten, statt den Job faktisch
# stillzulegen.


def refresh_prices_job(client, conn_factory, watchlist_provider) -> bool:
    """Rueckgabe: True = tatsaechlich gelaufen, False = uebersprungen (Lock
    bereits belegt - laeuft schon ein anderer Aufruf desselben Jobs, egal ob
    durch den Scheduler-Takt oder einen manuellen Remote-Trigger).

    `watchlist_provider` (2026-07-23, Restart-Fix - siehe Memory project_
    watchlist_live_reload_fix): Callable statt fertiger Liste, wird HIER bei
    jedem Lauf frisch aufgerufen - eine neu hinzugefuegte Watchlist-Asset wird so
    spaetestens beim naechsten Takt beruecksichtigt, ohne App-Neustart.
    ⚠️ RICHTIGGESTELLT 14.10.2026 (P18b): hier stand *"liest config.yaml ohne Caching"* -
    falsch, ``load_config`` haelt die Datei im Speicher. Richtig war die WIRKUNG: GUI,
    Scheduler und Statusseite laufen in EINEM Prozess (main.py), und jeder Schreibweg
    leert den Speicher. Seit P18b liest ``get_watchlist`` die Ergaenzung (Datenbank) bei
    jedem Aufruf; eine Aenderung an config.yaml von aussen (Pull) wirkt erst nach dem Neustart."""
    if not refresh_prices_lock.acquire(blocking=False):
        logger.info("Preis-Refresh: bereits in Ausführung - übersprungen")
        return False
    watchlist = watchlist_provider()
    _job_started_at["refresh_prices"] = time.monotonic()
    conn = conn_factory()
    try:
        snapshots = _kurse_holen(client, conn, watchlist)
        # ⚠️ JE COIN FEHLERTOLERANT (15.09.2026, Befund 2.455-preis-ueberlauf):
        # ein einziger nicht speicherbarer Wert (ETH-Volumen ueber 2^63) riss
        # ab 07:49 den GANZEN Abruf mit - alle Kryptopreise blieben stehen.
        # Ein verworfener Coin steht im Log; faellt JEDER, bleibt es ein
        # Jobfehler mit Mail.
        verworfen = []
        for snapshot in snapshots:
            try:
                db.insert_price_snapshot(conn, snapshot)
            except Exception as exc_einzel:              # noqa: BLE001
                verworfen.append(f"{snapshot.symbol} ({type(exc_einzel).__name__}: {exc_einzel})")
        if verworfen:
            logger.warning("Preis-Refresh: %d Snapshot(s) nicht gespeichert: %s",
                           len(verworfen), "; ".join(verworfen))
            if len(verworfen) == len(snapshots):
                raise RuntimeError("kein Snapshot speicherbar: " + "; ".join(verworfen[:3]))
        logger.info("Preis-Refresh: %d/%d Assets aktualisiert",
                    len(snapshots) - len(verworfen), len(watchlist))
        _record_job_success_for_backoff("refresh_prices")
        # K5-a (E-209): Fremddaten in price_cache (CoinGecko, Yahoo) auf 24 h kuerzen, Bitpanda/OKX bleiben -
        # nur am Betriebsgeraet, hoechstens alle 20 h.
        try:
            import api.bitpanda_kurse as _BK
            _BK.kuerze_price_cache(conn)
        except Exception as _exc_k:                        # noqa: BLE001
            logger.exception("price_cache kuerzen fehlgeschlagen")
            _melde_kuerzen("price_cache (K5-a, E-209)", str(_exc_k))
    except Exception as exc:
        logger.exception("Preis-Refresh fehlgeschlagen")
        _notify_job_failure("refresh_prices", f"Preis-Refresh fehlgeschlagen: {exc}")
        _record_job_failure_for_backoff("refresh_prices")
    finally:
        conn.close()
        refresh_prices_lock.release()
        _job_started_at.pop("refresh_prices", None)
    return True


META_ZUORDNUNG_GEMELDET = "kursquelle_wertpapier_ohne_zuordnung_gemeldet"


def _wertpapiere_ohne_zuordnung(ohne_zuordnung: dict, watchlist) -> dict:
    """Nur die WERTPAPIERE aus der Liste ohne Zuordnung (Krypto hat OKX/CoinGecko als Rueckfall)."""
    import api.bitpanda_kurse as BK

    klasse = {str(getattr(a, "symbol", "") or "").upper(): a for a in watchlist}
    return {s: g for s, g in (ohne_zuordnung or {}).items()
            if str(s).upper() in klasse and not BK.ist_krypto(klasse[str(s).upper()])}


def _zuordnung_meldung(wp: dict, gemeldet: dict) -> str | None:
    """G23 (03.12.2026, E-215, Nutzer: *"a) Fehlermail mit Handlung"*): ein WERTPAPIER ohne eindeutige Bitpanda-Zuordnung bekommt
    keinen Kurs (fuer Wertpapiere gibt es seit K4 keinen Rueckfall) - das stand bis hier nur im Log. Text nur, wenn die Wertpapier-
    Liste NICHT leer ist und sich gegenueber dem zuletzt GEMELDETEN Stand geaendert hat. -> Text oder None."""
    if not wp or wp == (gemeldet or {}):
        return None
    return ("Diese Wertpapiere haben keine eindeutige Bitpanda-Zuordnung und bekommen deshalb KEINEN Kurs "
            "(Portfoliowert/Z-3 schreiben sie hoechstens 4 Tage fort, danach 'ohne Kurs'):\n\n%s\n\n"
            "Handlung: Zuordnung pruefen - Watchlist-Symbol gegen das Symbol bei Bitpanda halten; weicht die Schreibweise ab, "
            "gehoert sie als Alias in importer/bitpanda_bestand.SYMBOL_ALIAS (Code-Aenderung, mit Claude). "
            "Diese Mail kommt erst wieder, wenn sich die Liste aendert."
            % "\n".join("- %s: %s" % kv for kv in sorted(wp.items())))


def _melde_zuordnung(conn, bericht, watchlist) -> None:
    """Gegenpruefung 03.12.: (a) bei einem Katalog-/Portfolioausfall (`bericht.fehler`) nichts tun - sonst kippte die Liste kurz
    und meldete beim naechsten gesunden Lauf erneut; (b) der gemeldete Stand wird ERST nach erfolgreichem Versand gespeichert -
    sonst ginge eine Mail in der Sperrfrist fuer immer verloren; (c) eigener try - ein Fehler hier darf die Kurse nie verwerfen."""
    import json

    try:
        if bericht is None or bericht.fehler:
            return
        wp = _wertpapiere_ohne_zuordnung(bericht.ohne_zuordnung, watchlist)
        r = conn.execute("SELECT value FROM meta WHERE key = ?", (META_ZUORDNUNG_GEMELDET,)).fetchone()
        gemeldet = json.loads(r[0]) if r and r[0] else {}
        text = _zuordnung_meldung(wp, gemeldet)
        if text is None and wp == gemeldet:
            return
        if text is not None and not _notify_job_failure("kursquelle_zuordnung", text,
                                                         betreff="TradingInfoTool: Wertpapier ohne Bitpanda-Kurs - Zuordnung pruefen"):
            return                                                   # nicht versendet (Sperrfrist/aus) -> naechster Lauf versucht es
        conn.execute("INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)",
                     (META_ZUORDNUNG_GEMELDET, json.dumps(wp, ensure_ascii=False, sort_keys=True)))
        conn.commit()
    except Exception:                                                # noqa: BLE001
        logger.exception("Zuordnungs-Meldung (E-215) fehlgeschlagen - Kurse davon unberuehrt")


def _kurse_holen(client, conn, watchlist) -> list:
    """E-207 (29.11.2026, G22 Weg 4 A2): die Kurskette je Asset.

        1  Bitpanda `/v1/tickers/{assetId}` - ALLE Klassen, in EUR, der Handelskurs
        2  OKX <SYMBOL>-USDT - nur Krypto ohne Bitpanda-Kurs (Nutzer 29.11.: OKX als Rueckfall)
        3  CoinGecko `/simple/price` - nur Krypto, die danach noch fehlt
    Wertpapiere ohne Bitpanda-Kurs bleiben seit K4 (30.11.) sichtbar veraltet - die
    Yahoo-Momentkurse sind aus (quellen_schalter `yahoo_momentkurse`). Ohne `BITPANDA_API_KEY` laeuft es wie vor E-207 (OKX braucht den
    USD-Kurs aus Bitpanda und faellt dann aus): alles Krypto von CoinGecko."""
    import os
    import api.bitpanda_kurse as BK

    bp, bericht = [], None
    api_key = os.environ.get("BITPANDA_API_KEY")
    if api_key:
        try:
            bp, bericht = BK.hole_snapshots(watchlist, conn, api_key)
            _neu = BK.merke_ohne_zuordnung(conn, bericht)
            logger.info(bericht.zeile())
            if bericht.fehler:
                logger.warning("Bitpanda-Kurse: %s - Rueckfall OKX/CoinGecko fuer Krypto", bericht.fehler)
            if bericht.ohne_zuordnung and _neu:
                logger.warning("Bitpanda-Kurse ohne eindeutige Zuordnung: %s",
                               "; ".join("%s (%s)" % kv for kv in sorted(bericht.ohne_zuordnung.items())))
            _melde_zuordnung(conn, bericht, watchlist)
        except Exception:                                  # noqa: BLE001
            logger.exception("Bitpanda-Kurse fehlgeschlagen - Rueckfall OKX/CoinGecko fuer Krypto")
            bp, bericht = [], None
    hat = {s.symbol for s in bp}
    rest = [a for a in watchlist if getattr(a, "symbol", None) not in hat]
    okx = BK.okx_rueckfall(rest, bericht.usd_je_eur if bericht else None) if rest else []
    hat |= {s.symbol for s in okx}
    rest_krypto = [a for a in rest if BK.ist_krypto(a) and getattr(a, "symbol", None) not in hat]
    cg = client.fetch_price_snapshots(rest_krypto) if rest_krypto else []
    if okx or cg:
        logger.info("Kurs-Rueckfall: %d von OKX (%s), %d von CoinGecko (%s)",
                    len(okx), ", ".join(sorted(s.symbol for s in okx)) or "-",
                    len(cg), ", ".join(sorted(s.symbol for s in cg)) or "-")
    return bp + okx + cg


def refresh_securities_prices_job(client, conn_factory, watchlist_provider) -> bool:
    """Multi-Asset-Tracking (Nutzer-Idee 2026-07-09): Preis-Refresh fuer Aktien/ETF/
    Rohstoffe ueber yfinance, analog zu refresh_prices_job() fuer Krypto.

    ⚠️ SEIT E-207 K4 (30.11.2026) RUHEND: die Momentkurse aller Klassen holt refresh_prices_job
    von Bitpanda; dieser Job kehrt am Schalter `yahoo_momentkurse` (aus) zurueck und bleibt nur
    eingeplant, damit ein Wiedereinschalten (neue Entscheidung) ohne Codeaenderung wirkt. Assets mit
    assetklasse == 'krypto' werden von YFinanceClient.fetch_price_snapshots() selbst
    uebersprungen, kein Vorfiltern hier noetig. Rueckgabewert wie refresh_prices_job().
    `watchlist_provider` siehe refresh_prices_job()-Docstring (2026-07-23)."""
    # ⚠️ SCHALTER (E-204, 29.11.2026, R-R15 Regel 5): `yahoo_wertpapierkurse` (Kerzen, AN) UND seit
    # E-207 K4 (30.11.) `yahoo_momentkurse` (AUS) - beide muessen an sein, damit Yahoo hier fragt.
    # Deckt auch den Server-Knopf `/api/refresh-prices` ab (ruft diese Funktion).
    import quellen_schalter as _QS

    if not _QS.aktiv("yahoo_wertpapierkurse"):
        logger.info("Wertpapier-Preis-Refresh: Quelle aus (quellen_schalter "
                    "yahoo_wertpapierkurse) - kein Abruf.")
        return False
    # ⚠️ E-207 K4 (Nutzer 30.11.: "Ja, K4 bauen"): die Momentkurse aller Klassen kommen von Bitpanda (refresh_prices_job).
    # Yahoo-Momentkurse haben einen eigenen Schalter, AUS; die Kerzen (yahoo_wertpapierkurse) bleiben davon unberuehrt.
    if not _QS.aktiv("yahoo_momentkurse"):
        logger.info("Wertpapier-Preis-Refresh: Quelle aus (quellen_schalter yahoo_momentkurse, E-207 K4) - "
                    "Momentkurse der Wertpapiere kommen von Bitpanda, kein Yahoo-Abruf.")
        return False
    # E-207 (Gegenpruefung 29.11.): laeuft gerade der Kursjob (Bitpanda fuer alle Klassen), wartet Yahoo
    # einen Takt - sonst ueberschriebe ein spaeterer Yahoo-Zeitstempel den Handelskurs (Neustart: 5 s Versatz).
    if refresh_prices_lock.locked():
        logger.info("Wertpapier-Preis-Refresh: Kursjob laeuft gerade (Bitpanda) - dieser Takt entfaellt")
        return False
    if not refresh_securities_lock.acquire(blocking=False):
        logger.info("Wertpapier-Preis-Refresh: bereits in Ausführung - übersprungen")
        return False
    watchlist = watchlist_provider()
    _job_started_at["refresh_securities"] = time.monotonic()
    conn = conn_factory()
    try:
        # 2026-07-11, Nutzer-Fund: US-Aktien (z.B. PLTR/VST) liefern von yfinance nur
        # USD - ohne EUR-Umrechnung blieben sie in jeder EUR-Summe unsichtbar. Gleicher
        # EURCV-Peg-Trick wie agent/krypto/risk_gate.py::pre_check() (1 EURCV ~= 1 EUR,
        # A-5) - kein zusaetzlicher Wechselkurs-Call noetig, echter Marktkurs statt
        # geratener Zahl. Fehlt der EURCV-Snapshot, bleibt eur_usd_fx_rate None (P-10).
        # E-207: was Bitpanda frisch liefert, holt Yahoo nicht mehr (sonst ueberschriebe der
        # spaetere Yahoo-Kurs den Handelskurs). Seit K4 (30.11.) erreicht der Job diese Stelle nur, wenn
        # `yahoo_momentkurse` wieder eingeschaltet wird (neue Entscheidung, R-R15 Regel 7).
        _preise = db.get_latest_prices(conn)
        _frisch_bp = {s for s, p in _preise.items()
                      if getattr(p, "quelle", None) == "bitpanda" and not staleness.is_price_stale(p.fetched_at)}
        watchlist = [a for a in watchlist if a.symbol not in _frisch_bp]
        if not any((getattr(a, "assetklasse", "krypto") or "krypto") != "krypto" for a in watchlist):
            logger.info("Wertpapier-Preis-Refresh: alle Wertpapierkurse frisch von Bitpanda - kein Yahoo-Abruf")
            _record_job_success_for_backoff("refresh_securities_prices")
            return True
        eurcv_snap = _preise.get("EURCV")
        eur_usd_fx_rate = (
            eurcv_snap.price_usd / eurcv_snap.price_eur
            if eurcv_snap and eurcv_snap.price_usd and eurcv_snap.price_eur
            else None
        )
        snapshots = client.fetch_price_snapshots(watchlist, eur_usd_fx_rate=eur_usd_fx_rate)
        for snapshot in snapshots:
            db.insert_price_snapshot(conn, snapshot)
        logger.info("Wertpapier-Preis-Refresh: %d Assets aktualisiert", len(snapshots))
        _record_job_success_for_backoff("refresh_securities_prices")
    except Exception as exc:
        logger.exception("Wertpapier-Preis-Refresh fehlgeschlagen")
        _notify_job_failure("refresh_securities_prices", f"Wertpapier-Preis-Refresh fehlgeschlagen: {exc}")
        _record_job_failure_for_backoff("refresh_securities_prices")
    finally:
        conn.close()
        refresh_securities_lock.release()
        _job_started_at.pop("refresh_securities", None)
    return True


def refresh_history_job(client, conn_factory, watchlist_provider) -> None:
    """`watchlist_provider` siehe refresh_prices_job()-Docstring (2026-07-23).

    E-214 B1 (02.12.2026): mit Schalter `coingecko_kurshistorie` AUS holt der Job nichts und leert `price_history` am
    Betriebsgeraet (einmalig; danach 0 Zeilen, ein COUNT je Lauf)."""
    import api.history as _AH
    if not _AH.aktiv():
        conn = conn_factory()
        try:
            n = _AH.leere_price_history(conn)
            logger.info("Historie-Refresh aus (E-214, quellen_schalter %s): kein CoinGecko-Abruf; price_history %s",
                        _AH.SCHALTER, "nicht angefasst (nicht als Betriebsgeraet erkannt, oder Schalter nicht ausdruecklich aus / Schalterdatei mit Maengeln)" if n is None else "%d Zeilen geleert" % n)
        except Exception as exc:
            logger.exception("Kurs-Historie: Leeren fehlgeschlagen")
            _notify_job_failure("refresh_history", f"price_history leeren fehlgeschlagen (E-214): {exc}")
        finally:
            conn.close()
        return
    watchlist = watchlist_provider()
    conn = conn_factory()
    try:
        results = backfill_all(client, conn, watchlist)
        degraded = [r for r in results if r.degraded]
        logger.info(
            "Historie-Refresh: %d/%d Assets aktualisiert (%d degradiert)",
            len(results) - len(degraded),
            len(results),
            len(degraded),
        )
    except Exception as exc:
        logger.exception("Historie-Refresh fehlgeschlagen")
        _notify_job_failure("refresh_history", f"Historie-Refresh fehlgeschlagen: {exc}")
    finally:
        conn.close()


def refresh_ohlc_job(client, conn_factory, watchlist_provider,
                     coingecko_client=None) -> None:
    """`watchlist_provider` siehe refresh_prices_job()-Docstring (2026-07-23).

    DIE LUECKE, die eine zweite Quelle noetig macht: Krypto-Assets ohne
    Kraken-Listing bekamen GAR KEINE Kerzen - stillschweigend, weil
    backfill_ohlc() sie als "kein Kraken-Listing" ueberspringt. Betroffen waren
    elf Symbole, darunter KAIA mit 17,2 % aller Hebel-Screening-Kandidaten.

    RUECKFALL SEIT 12.08.: BOERSEN-KLINES (`api/boersen_klines.py`). Er laeuft
    NACH Kraken und ruehrt nur Symbole ohne Kraken-Paar an.

    Der Parameter `coingecko_client` wird NICHT MEHR VERWENDET. Er steht noch in
    der Signatur, damit bestehende Aufrufer nicht brechen; der Job ignoriert
    ihn. Wer ihn entfernt, muss `build_scheduler()` mit anfassen.

    Beide Vorgaenger waren die schlechtere Wahl. CoinGecko liefert ueber /ohlc
    GAR KEINE Tageskerzen (gemessen: Vier-Tage-Abstand, abgelegt neben Krakens
    Tageskerzen ohne Vermerk). yfinance liefert Tageskerzen, aber ueber einen
    GERATENEN Ticker `<SYM>-USD` - drei von acht gehoerten einem anderen, toten
    Asset.

    `api/boersen_klines.py` fragt Binance und Bybit nach IHREM eigenen Paar.
    Deckung 41 von 42 statt 39, Median-Abstand geprueft 1 Tag, 1.000 Kerzen je
    Abruf, dieselbe API wie fuer Funding und Open Interest - und keine
    Ticker-Gegenprobe noetig, weil keine Verwechslung moeglich ist.

    DAMIT GILT DIE RANGFOLGE:  Kraken -> Binance/Bybit.
    Genau EINE Quelle je Symbol."""
    watchlist = watchlist_provider()
    conn = conn_factory()
    try:
        results = backfill_all_ohlc(client, conn, watchlist)
        degraded = [r for r in results if r.degraded]
        skipped = [r for r in results if r.skipped]
        logger.info(
            "Kraken-OHLC-Refresh: %d/%d Assets aktualisiert (%d ohne Listing, %d degradiert)",
            len(results) - len(degraded) - len(skipped),
            len(results),
            len(skipped),
            len(degraded),
        )
    except Exception as exc:
        logger.exception("Kraken-OHLC-Refresh fehlgeschlagen")
        _notify_job_failure("refresh_ohlc", f"Kraken-OHLC-Refresh fehlgeschlagen: {exc}")
    else:
        # Bewusst im else-Zweig und mit eigenem try: ein Fehler in der
        # Rueckfallquelle darf den erfolgreichen Kraken-Lauf nicht als
        # fehlgeschlagen melden.
        # RUECKFALL: Boersen-Klines. Ersetzt CoinGecko (liefert keine
        # Tageskerzen) und yfinance (geratener Ticker, drei von acht falsch).
        # Beide Module bleiben im Repo, sind aber nicht mehr verdrahtet - ihre
        # Docstrings halten fest, WARUM sie ungeeignet sind.
        try:
            from api.boersen_klines import fuelle_luecken

            rf = fuelle_luecken(conn, watchlist, trocken=False)
            bedient = [z for z in rf if z["kerzen"] > 0]
            if rf:
                logger.info(
                    "Boersen-Klines-Rueckfall: %d/%d Symbole befuellt, "
                    "%d Kerzen (Symbole ohne Kraken-Listing)",
                    len(bedient), len(rf), sum(z["kerzen"] for z in rf))
                for z in rf:
                    if not z["kerzen"]:
                        logger.info("  %s: an keiner Boerse gelistet",
                                    z["symbol"])
        except Exception as exc:
            logger.exception("Boersen-Klines-Rueckfall fehlgeschlagen")
            _notify_job_failure(
                "refresh_ohlc_fallback",
                f"Boersen-Klines-Rueckfall fehlgeschlagen: {exc}")
    finally:
        conn.close()


def _refresh_nicht_aktien_ohlc(conn, watchlist) -> None:
    """Kursreihen der uebrigen Nicht-Krypto-Klassen taeglich mitziehen (2026-08-06).

    WARUM DAS FEHLTE. backfill_all_aktien_ohlc() filtert auf
    assetklasse == "aktien". Fuer Rohstoffe, Themen-ETF und Hedge entstand eine
    Reihe deshalb nur, wenn die jeweilige PIPELINE lief - und die laeuft im
    Multi-Asset-Batch um 9 und 19 Uhr, Mo-Fr. Der Portfolio-Wert-Job laeuft um
    6:30, TAEGLICH. Damit haengt die Bewertung dieser Positionen daran, ob am
    Vortag ein Signal erzeugt wurde; am Wochenende gar nicht.

    Mit der Rekonstruktion (2026-08-06) wiegt das schwerer als vorher: die
    rekonstruierte Reihe haengt an einem Ankerpreis, der sich taeglich bewegt.
    Ohne eigenen Refresh waere sie am Montagmorgen drei Tage alt verankert.

    Aufgerufen wird bewusst die PIPELINE-eigene Funktion je Klasse, nicht eine
    Kopie davon - Staleness-Wache, Symboltrennung und Rekonstruktion sind dort
    schon richtig entschieden, und zwei Implementierungen derselben Logik laufen
    garantiert auseinander (Lehre vom 03.08.).

    Fail-soft je Asset: ein Fehlschlag darf die uebrigen nicht mitreissen.
    """
    # ASSETKLASSE REICHT NICHT ZUR AUSWAHL - und genau daran ist der erste
    # Entwurf gescheitert (06.08., im Betriebslog: "4 Assets aktualisiert",
    # erwartet waren 11). Die Watchlist kennt nur `aktien`, `rohstoffe`,
    # `krypto` und `etf`. Es gibt KEINE Assetklasse "hedge" und keine
    # "themen_etf": Hedge-Instrumente werden ueber die Mitgliedschaft in
    # SYMBOL_ZU_HEBEL_FAKTOR erkannt, Themen-ETFs sind die uebrigen `etf`.
    # Der erste Entwurf filterte auf Klassennamen, die es nicht gibt - er hat
    # deshalb nur die Rohstoffe erwischt, und die 3QSS-Rekonstruktion lief nie.
    #
    # DIE AUSWAHLREGEL WIRD DESHALB NICHT NOCHMAL FORMULIERT, sondern aus
    # agent/multi_asset_batch.py uebernommen: _kandidaten() bestimmt, welche
    # Assets eine Nicht-Krypto-Pipeline haben, _pipeline_fuer() ordnet die
    # Pipeline zu. Eine zweite Fassung derselben Regel waere genau die Dublette,
    # die am 03.08. schon einmal auseinandergelaufen ist.
    from agent.hedge.pipeline import (
        ist_hedge_instrument, _ensure_ohlc_backfilled as _hedge_ohlc,
    )
    from agent.multi_asset_batch import _kandidaten
    from agent.rohstoff.pipeline import _ensure_ohlc_backfilled as _rohstoff_ohlc
    from agent.themen_etf.pipeline import (
        _ensure_ohlc_backfilled as _etf_ohlc, _resolve_asset_currency as _etf_currency,
    )

    erledigt, fehlgeschlagen = 0, 0
    je_art: dict[str, int] = {}
    # ⚠️⚠️ DIE S&P-REFERENZ (15.09.2026, Befund 2.453-spy). Rolle A liest den
    # breiten US-Aktienmarkt aus `_THEMEN_ETF_BENCHMARK_SPY`, die
    # Relativstaerke der Themen-ETF ebenfalls. Nachgeladen wurde die Reihe NUR
    # in der alten Themen-ETF-Pipeline - seit der Rollen-Kette gar nicht mehr,
    # Stand am Notebook 13.08. Einmal je Lauf, eigener Fang.
    try:
        from agent.themen_etf.pipeline import _ensure_benchmark_backfilled
        _ensure_benchmark_backfilled(conn)
        je_art["referenz_spy"] = 1
    except Exception:                                        # noqa: BLE001
        logger.exception("S&P-Referenz nicht nachladbar")
    for asset in _kandidaten(watchlist):
        if asset.assetklasse == "aktien":
            continue                      # deckt backfill_all_aktien_ohlc() ab
        try:
            if asset.assetklasse == "rohstoffe":
                _rohstoff_ohlc(conn, asset)
                art = "rohstoffe"
            elif ist_hedge_instrument(asset):
                _hedge_ohlc(conn, asset)
                art = "hedge"
            elif asset.assetklasse == "etf":
                _etf_ohlc(conn, asset, _etf_currency(asset))
                art = "themen_etf"
            else:
                continue
            erledigt += 1
            je_art[art] = je_art.get(art, 0) + 1
        except Exception:
            fehlgeschlagen += 1
            logger.exception("OHLC-Refresh fuer %s fehlgeschlagen", asset.symbol)
    # Aufschluesselung je Art mitloggen: "4 Assets aktualisiert" sah unauffaellig
    # aus, obwohl zwei Arten komplett fehlten. Eine Summe verbirgt genau das.
    logger.info("Nicht-Aktien-OHLC-Refresh: %d Assets aktualisiert (%d fehlgeschlagen) - %s",
                erledigt, fehlgeschlagen,
                ", ".join(f"{k}: {v}" for k, v in sorted(je_art.items())) or "keine")


def refresh_aktien_ohlc_job(conn_factory, watchlist_provider) -> None:
    """Automatischer taeglicher OHLC-Refresh fuer Einzelaktien (2026-07-16, siehe
    api/yfinance_history.py::backfill_all_aktien_ohlc() Docstring fuer den vollen
    Kontext - schliesst eine Luecke aus dem Asset-Verwaltungs-Audit: ohne diesen Job
    haette der taegliche Backward-Tracking-Job offene Aktien-Signale zunehmend gegen
    veraltete Kursdaten geprueft, da Phase 1 der Aktien-Pipeline OHLC bisher nur bei
    manuellem Signal-Klick aktualisierte). `watchlist_provider` siehe
    refresh_prices_job()-Docstring (2026-07-23).

    ⚠️⚠️ SEIT 15.09.2026 TAEGLICH UM 05:30, NICHT MEHR ALLE 24 H AB APP-START
    (Befund 2.387-fortschreibung). Backward-Tracking (06:00), Portfoliowert
    (06:30) und Lagebild (06:40) setzen einen naechtlichen Kurs-Refresh voraus -
    den gab es nicht: am Notebook lief der Job um 22:32 UTC, als der Tag noch
    nicht als abgeschlossen galt, und der Montagskurs kam erst 24 h spaeter.
    Um 05:30 Ortszeit ist der Vortag abgeschlossen, und keine Boerse hat offen -
    es kann keine unfertige Tageskerze gespeichert werden."""
    if not refresh_aktien_ohlc_lock.acquire(blocking=False):
        logger.info("Aktien-OHLC-Refresh: laeuft bereits - uebersprungen")
        return
    _job_started_at["refresh_aktien_ohlc"] = time.monotonic()
    watchlist = watchlist_provider()
    conn = conn_factory()
    try:
        _lade_wertpapier_kursreihen(conn, watchlist)
    except Exception as exc:
        logger.exception("Aktien-OHLC-Refresh fehlgeschlagen")
        _notify_job_failure("refresh_aktien_ohlc", f"Aktien-OHLC-Refresh fehlgeschlagen: {exc}")
    finally:
        conn.close()
        _job_started_at.pop("refresh_aktien_ohlc", None)
        refresh_aktien_ohlc_lock.release()


def _lade_wertpapier_kursreihen(conn, watchlist) -> None:
    """Der eigentliche Ladeweg - Aktien voll, die uebrigen Klassen ueber ihre
    Pipelines (Staleness-Wache dort), danach der Schlusskurs-Rueckfall fuer
    Reihen, denen der letzte Handelstag noch fehlt. OHNE Lock: den nimmt der
    Aufrufer.

    ⚠️ SCHALTER (E-204, 29.11.2026): `yahoo_wertpapierkurse`. Hier und nicht im
    Job, weil auch `portfolio_wert` diesen Weg zum Nachladen nimmt.

    ⚠️⚠️ SEIT E-211 (30.11.2026, W3-a, Nutzer: *"W3-a: eigene Kerzen"*) AUS: dann
    entstehen die Tageskerzen aus den EIGENEN Bitpanda-Kursen in `price_cache`
    (`agent/bitpanda_tageskerzen.py`) - kein Yahoo-Abruf, keine Rekonstruktion,
    kein Schlusskurs-Rueckfall, keine Kursangaben-Pruefung. Nur einer der beiden
    Wege laeuft (kein Parallelbetrieb: Wechselkurs-Ableitung, siehe dort)."""
    import quellen_schalter as _QS

    if not _QS.aktiv("yahoo_wertpapierkurse"):
        from agent import bitpanda_tageskerzen as _BTK

        _erg = _BTK.bilde_tageskerzen(conn, watchlist)
        (logger.warning if (_erg["fehler"] or _erg["ohne_kurse"] or _erg["ohne_neue_kurse"]) else logger.info)(
            "%s (Yahoo-Kerzen aus, quellen_schalter yahoo_wertpapierkurse)", _BTK.zeile(_erg))
        return
    from agent import kursluecke as KL

    try:
        vorher = conn.execute(
            "SELECT symbol, currency, date, close FROM price_history_ohlc "
            "WHERE quelle = ?", (KL.QUELLE_SCHNAPPSCHUSS,)).fetchall()
    except Exception:                                        # noqa: BLE001
        vorher = []
    results = backfill_all_aktien_ohlc(conn, watchlist)
    degraded = [r for r in results if r.degraded]
    logger.info(
        "Aktien-OHLC-Refresh: %d/%d Assets aktualisiert (%d degradiert)",
        len(results) - len(degraded), len(results), len(degraded),
    )
    _refresh_nicht_aktien_ohlc(conn, watchlist)
    # ⚠️ DER RUECKFALL PRUEFT SICH SELBST: jede Ersatzkerze, die der Ladeweg
    # eben durch Yahoos echte ersetzt hat, steht mit ihrer Abweichung im Log.
    for e in KL.ersetzte([tuple(z) for z in vorher], conn):
        (logger.warning if abs(e["abweichung_prozent"]) > KL.ABWEICHUNG_WARNUNG_PROZENT
         else logger.info)(
            "Schlusskurs-Rueckfall %s %s durch die echte Tageskerze ersetzt: %.4f -> "
            "%.4f (%+.2f %%)", e["symbol"], e["datum"], e["ersatz"], e["echt"],
            e["abweichung_prozent"])
    _schliesse_kursluecken(conn, watchlist)
    # ⚠️ ZULETZT UND FAIL-SOFT: eine tote Kursangabe darf das Laden nicht
    # aufhalten - sie wird gemeldet, nicht repariert (2.455-kurs-od7-eingefroren).
    try:
        _pruefe_kursangaben(conn, watchlist)
    except Exception:                                        # noqa: BLE001
        logger.exception("Pruefung der Kursangaben fehlgeschlagen")


def _pruefe_kursangaben(conn, watchlist, abfrage=None, jetzt=None) -> list[dict]:
    """Wie alt ist der letzte HANDEL je Nicht-Krypto-Wert an der Quelle?
    (15.09.2026, Befund 2.455-kurs-od7-eingefroren)

    ⚠️ ANLASS: OD7H.SG und OD7C.SG meldeten zwei Jahre lang den Preis vom
    02.09.2022. Das Abrufalter war frisch, die Reihe bewegte sich - nur das
    Niveau lag bei der Haelfte, und das Kapital um rund 427 EUR zu niedrig.

    Legt das Ergebnis unter `meta.kursangaben_json` ab (die Datenfrische liest
    es und meldet tote Angaben unter ,Kursreihen') und schreibt je toter Angabe
    eine WARNING. Regel und Grenze: `agent/kursluecke.py`."""
    import json as _json

    from agent import kursluecke as KL
    from api.yfinance_history import letzter_handel

    abfrage = abfrage or (lambda t: letzter_handel(t, auch_nur_fast_info=True))
    jetzt = jetzt or datetime.now(timezone.utc)
    stand = KL.kursangaben(watchlist, abfrage, jetzt)
    conn.execute(
        "INSERT INTO meta (key, value) VALUES (?, ?) "
        "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
        (KL.META_KURSANGABEN, _json.dumps(stand, ensure_ascii=False)))
    conn.commit()
    tot = KL.tote_kursangaben(stand, watchlist, jetzt.date())
    ohne = sorted(s for s, e in stand.items() if not e.get("letzter_handel"))
    for t in tot:
        logger.warning(
            "Kursangabe tot: %s - letzter Handel %s (%d Handelstage). Der Preis dieses "
            "Kuerzels ist eingefroren; Ticker in config.yaml auf einen gehandelten Platz "
            "umstellen.", t["symbol"], t["stand"], t["alter"])
    logger.info("Kursangaben geprueft: %d Werte, %d tot, %d ohne Angabe%s",
                len(stand), len(tot), len(ohne), (" (%s)" % ", ".join(ohne)) if ohne else "")
    return tot


def _schliesse_kursluecken(conn, watchlist, abfrage=None, jetzt=None) -> list[str]:
    """Schlusskurs-Rueckfall (15.09.2026, Befund 2.455-kapitalkurse) - fuer jede
    Nicht-Krypto-Reihe, der nach dem Laden der letzte abgeschlossene Handelstag
    fehlt. Regel und Grenzen: `agent/kursluecke.py`. Gibt die ergaenzten
    Symbole zurueck. Fail-soft je Titel."""
    from agent import kursluecke as KL
    from agent.hedge.pipeline import ist_hedge_instrument
    from api.yfinance_client import YFINANCE_HISTORY_UNRELIABLE_TICKERS
    from api.yfinance_history import letzter_handel
    from staleness import reihe_ist_ueberholt

    abfrage = abfrage or letzter_handel
    ergaenzt = []
    for asset in watchlist or []:
        klasse = str(getattr(asset, "assetklasse", "") or "").lower()
        ticker = getattr(asset, "yfinance_symbol", None)
        if klasse == "krypto" or not ticker or ticker in YFINANCE_HISTORY_UNRELIABLE_TICKERS:
            continue
        if klasse not in ("aktien", "etf", "rohstoffe") and not ist_hedge_instrument(asset):
            continue
        try:
            letzte = conn.execute(
                "SELECT date, currency, quelle FROM price_history_ohlc WHERE symbol = ? "
                "ORDER BY date DESC LIMIT 1", (asset.symbol,)).fetchone()
            if not letzte or letzte[2] == "rekonstruiert":
                continue
            if not reihe_ist_ueberholt(letzte[0], jetzt):
                continue
            handel = abfrage(ticker)
            k = KL.kerze(asset.symbol, letzte[1], handel or {}, letzte[0], jetzt)
            if k is None:
                continue
            db.upsert_ohlc_points(conn, [k], quelle=KL.QUELLE_SCHNAPPSCHUSS)
            ergaenzt.append(asset.symbol)
            logger.info(
                "Kursluecke %s: Tageskerze %s fehlt in Yahoos Historie - Schlusskurs "
                "%.4f %s aus dem letzten Handel (%s, %s UTC) eingesetzt",
                asset.symbol, k.date, k.close, k.currency, handel.get("handelsplatz"),
                handel["zeit_utc"].strftime("%d.%m. %H:%M"))
        except Exception:                                    # noqa: BLE001
            logger.exception("Schlusskurs-Rueckfall fuer %s fehlgeschlagen", asset.symbol)
    return ergaenzt


# Wie lange die Eingabepruefung des Portfoliowerts auf einen LAUFENDEN
# Kursreihen-Job wartet, bevor sie ohne Nachladen weiterrechnet. Ein Lauf dauert
# rund 15 Sekunden; nach 10 Minuten stimmt etwas anderes nicht.
_KURSREIHEN_WARTEN_SEKUNDEN = 600


def _tageswert_mit_eingabepruefung(conn, watchlist, nachladen=None, abfrage=None) -> dict:
    """Den Tageswert schreiben - und fehlt einem Boersentitel der Kurs des
    Handelstages, EINMAL nachladen und neu rechnen (15.09.2026).

    ⚠️ BEFUND 2.387-fortschreibung. Der Kursreihen-Job laeuft um 05:30 vor
    diesem Job - das ist der Normalfall. Diese Pruefung faengt den Rest: das
    Notebook schlief um 05:30, beide Jobs holen beim Aufwachen gleichzeitig
    nach, oder der Tagesjob scheiterte. DER VERBRAUCHER PRUEFT SEINE EINGABE
    (dasselbe Prinzip wie beim Terminmarkt, Schritt 54).

    Bleibt nach dem Nachladen ein Titel ohne Kurs des Tages - Boersenfeiertag
    oder Quelle -, steht er als WARNING mit Namen im Log. Am Wochenende passiert
    hier nichts: dort ist die Fortschreibung richtig."""
    from agent.portfolio_historie import fehlende_handelstagskurse, schreibe_tageswert

    ergebnis = schreibe_tageswert(conn, watchlist=watchlist)
    fehlend = fehlende_handelstagskurse(ergebnis, watchlist)
    if not fehlend:
        return ergebnis
    logger.info("Tageswert %s: %d Boersentitel ohne Kurs vom Handelstag (%s) - "
                "Kursreihen werden einmal nachgeladen",
                ergebnis["datum"], len(fehlend), ", ".join(fehlend))
    if nachladen is None:
        def nachladen(c, w):
            if not refresh_aktien_ohlc_lock.acquire(timeout=_KURSREIHEN_WARTEN_SEKUNDEN):
                logger.warning("Kursreihen-Job blockiert seit %d s - Tageswert ohne "
                               "Nachladen", _KURSREIHEN_WARTEN_SEKUNDEN)
                return
            try:
                _lade_wertpapier_kursreihen(c, w)
            finally:
                refresh_aktien_ohlc_lock.release()
    try:
        nachladen(conn, watchlist)
    except Exception:                                        # noqa: BLE001
        logger.exception("Nachladen der Kursreihen fuer den Tageswert fehlgeschlagen")
        ergebnis["ohne_tageskurs"] = fehlend
        return ergebnis
    ergebnis = schreibe_tageswert(conn, watchlist=watchlist, datum=ergebnis["datum"])
    rest = fehlende_handelstagskurse(ergebnis, watchlist)
    ergebnis["nachgeladen"] = True
    # ⚠️ HANDELSPLATZGENAU (15.09.2026, Nutzerfrage ,Unterscheidung der
    # Handelstage?'). Montag bis Freitag ist nur die Vermutung - ob DIESER Platz
    # am Bezugstag gehandelt hat, sagt die Quelle: liegt sein letzter Handel VOR
    # dem Bezugstag, war dort Feiertag oder kein Umsatz. Das ist ein Grund, keine
    # Stoerung - die Fortschreibung ist dann richtig.
    from api.yfinance_history import letzter_handel
    import quellen_schalter as _QS

    if abfrage is None and not _QS.aktiv("yahoo_wertpapierkurse"):
        # Schalter aus (E-204): keine Handelsplatz-Abfrage - jeder Rest gilt
        # als ,gestoert' und wird laut gemeldet, nicht still fortgeschrieben.
        # Seit E-211 (W3-a) der Normalfall: die Bitpanda-Kerze gibt es auch am
        # Feiertag (flach); fehlt sie, war das Geraet aus oder der Kursjob gestoert.
        abfrage = lambda _ticker: None                       # noqa: E731
    abfrage = abfrage or letzter_handel
    ticker = {a.symbol: getattr(a, "yfinance_symbol", None) for a in watchlist or []}
    kein_handel, gestoert = [], []
    for sym in rest:
        handel = None
        try:
            handel = abfrage(ticker.get(sym)) if ticker.get(sym) else None
        except Exception:                                    # noqa: BLE001
            handel = None
        if handel and handel.get("datum") and handel["datum"] < ergebnis["datum"]:
            kein_handel.append("%s (%s, letzter Handel %s)" % (
                sym, handel.get("handelsplatz") or "?", handel["datum"]))
        else:
            gestoert.append(sym)
    ergebnis["ohne_tageskurs"] = gestoert
    ergebnis["kein_handel"] = kein_handel
    if kein_handel:
        logger.info("Tageswert %s: kein Handel am Bezugstag - %s; der letzte "
                    "Schlusskurs ist richtig", ergebnis["datum"], ", ".join(kein_handel))
    if gestoert:
        logger.warning(
            "Tageswert %s: auch nach dem Nachladen ohne Kurs vom Handelstag, obwohl "
            "der Handelsplatz gehandelt hat oder keine Angabe liefert: %s - Quelle "
            "pruefen (der Wert nimmt den letzten Schlusskurs, hoechstens 4 Tage)",
            ergebnis["datum"], ", ".join(gestoert))
    return ergebnis


def lebendigkeit_job(conn_factory, watchlist_provider) -> bool:
    """93 C: die eigene Reihe aufbauen. SAMMELT NUR - urteilt nicht.

    ⚠️ ZWEI TAKTE IN EINEM JOB. TVL kostet zwei Sammelabrufe und laeuft
    taeglich; die Entwicklerdaten kosten EINEN Abruf JE SYMBOL und laufen
    nur montags. Taeglich waeren das rund 1.230 CoinGecko-Abrufe im Monat -
    bei 3.521 von 10.000 verbrauchten (Stand 19.08.) waere das nahe an der
    80-%-Warnschwelle, und `commit_count_4_weeks` misst ohnehin ein
    Vier-Wochen-Fenster: taeglich abgefragt ergaebe es 28-fach
    ueberlappende Messwerte.

    Faellt der Job aus, fehlt ein Messpunkt - nie ein Signal. Deshalb faengt
    er breit ab und meldet nur.
    """
    from scheduler import rollen_job as _RJ_s2
    if _RJ_s2.alte_kette_stillgelegt():                     # W-3 S-2 (E-166): einziger Leser war die alte Kette
        logger.info("Lebendigkeit uebersprungen - %s: kein Abruf.", _RJ_s2.S2_TEXT)
        return True
    from agent import lebendigkeit as LB

    try:
        conn = conn_factory()
    except Exception:                                        # noqa: BLE001
        logger.exception("Lebendigkeit: keine Datenbankverbindung")
        return False
    try:
        montags = datetime.now(timezone.utc).weekday() == 0
        LB.job(conn, watchlist_provider(), mit_entwickler=montags)
        return True
    except Exception:                                        # noqa: BLE001
        logger.exception("Lebendigkeit: Sammellauf fehlgeschlagen")
        return False
    finally:
        try:
            conn.close()
        except Exception:                                    # noqa: BLE001
            pass


def marktscan_job(coingecko_client, kraken_client, conn_factory, watchlist_provider, fred_api_key) -> bool:
    """MS-3: 2x taeglich (04:00/16:00, siehe build_scheduler()) - kompletter
    Marktscan-Lauf (Stufe A-D, agent/krypto/marktscan.py). Braucht ein aktuelles Regime
    (R-5.1 + Liquiditaets-Regime + Zyklus-Risiko) fuer Stufe C/D, dafuer dieselbe
    Logik wie agent/krypto/pipeline.py::generate_signal() (compute_current_regime(), nicht
    dupliziert). Seit Phase 5 (2026-07-14) macht `run_scan()` selbst KEINE Groq-Calls
    mehr (siehe agent/krypto/marktscan.py) - der Budget-Allocator generiert
    Kaufkandidaten-Begruendungen zentral im 15-Min-Takt. Rueckgabewert wie
    refresh_prices_job() (Lock-Status). `watchlist_provider` siehe
    refresh_prices_job()-Docstring (2026-07-23)."""
    if not marktscan_lock.acquire(blocking=False):
        logger.info("Marktscan: bereits in Ausführung - übersprungen")
        return False
    watchlist = watchlist_provider()
    _job_started_at["marktscan"] = time.monotonic()
    conn = conn_factory()
    try:
        import config as config_module
        from agent.krypto.marktscan import run_scan
        from agent.krypto.pipeline import compute_current_regime

        config_dict = config_module.load_config()
        # ⚠️ W-3 S-2 Frage 2 (03.11.2026, E-166): fehlt der Schluessel oder der Abschnitt, bleibt er AUS (vorher: an - ein
        # Dateifehler haette den ruhenden Scan mit CoinGecko-Abrufen und Kaufkandidaten-Mails wieder angeschaltet)
        if not (config_dict.get("marktscan") or {}).get("aktiv", False):
            logger.info("Marktscan deaktiviert (config.yaml marktscan.aktiv=false) - übersprungen")
            return True

        regime_result = compute_current_regime(conn, coingecko_client, watchlist, fred_api_key, config_dict)
        candidates = run_scan(coingecko_client, conn, watchlist, regime_result, config_dict)
        treffer = [c for c in candidates if c.einstufung in ("kaufkandidat", "watchlist_wuerdig")]
        logger.info(
            "Marktscan: %d Kandidaten bewertet (%d Treffer: watchlist_würdig/Kaufkandidat, Regime %s)",
            len(candidates), len(treffer), regime_result.regime,
        )
        kaufkandidaten = [c for c in candidates if c.einstufung == "kaufkandidat"]
        _notify_marktscan_kaufkandidaten(kaufkandidaten)

        # Mail 2 (2026-07-30, Watchlist-"heiss"): GENAU beim Uebergang zu
        # sichtung_position==3 (nicht bei jeder weiteren Sichtung) UND nur, wenn
        # die 3 Sichtungen ungewoehnlich schnell aufeinander folgten (Nutzer-
        # bestaetigtes Fenster, ~2x Median 24h, n=172 - siehe config.yaml
        # marktscan.erfolgsmessung.watchlist_heiss_fenster_stunden).
        import json as json_module

        fenster_stunden = config_dict["marktscan"]["erfolgsmessung"]["watchlist_heiss_fenster_stunden"]
        watchlist_heiss = []
        for c in candidates:
            if c.einstufung != "watchlist_wuerdig":
                continue
            try:
                signale = json_module.loads(c.signale_momentum_json or "{}")
            except (TypeError, ValueError):
                signale = {}
            if signale.get("sichtung_position") != 3:
                continue
            zeitspanne = db.get_marktscan_sichtungs_zeitspanne_bis_n(conn, c.coingecko_id, n=3)
            if zeitspanne is not None and zeitspanne <= fenster_stunden:
                watchlist_heiss.append(c)
        _notify_marktscan_watchlist_heiss(watchlist_heiss)
    except Exception as exc:
        logger.exception("Marktscan fehlgeschlagen")
        _notify_job_failure("marktscan", f"Marktscan fehlgeschlagen: {exc}")
    finally:
        conn.close()
        marktscan_lock.release()
        _job_started_at.pop("marktscan", None)
    return True


def nachholen_jetzt(zuletzt, jetzt: datetime, stunde: int, minute: int) -> bool:
    """Soll ein taeglicher Cron-Job beim Start SOFORT nachgeholt werden?

    Nur wenn er heute noch nicht lief UND seine Uhrzeit heute schon vorbei
    ist. Liegt sie noch vor uns, feuert der Cron selbst.

    ⚠️ 03.10.2026 (Voranalyse_Schritt7 Par. 18, SN-2): Bis dahin wurde auch
    VOR der Uhrzeit nachgeholt, und der Cron lief trotzdem. Ein Start um
    06:22 brachte die Stop-Nachzieh-Sammelmail um 06:27 UND um 07:15 (am
    01.10. und am 03.10.), und der Portfoliowert lief doppelt.

    Die Reihenfolge der Tagesjobs bleibt dabei erhalten: Was schon faellig
    war, kommt mit dem Versatz, alles andere zur Uhrzeit.

    `zuletzt`: ISO-Zeitstempel aus `db.letzter_joblauf` oder None (nie).
    `jetzt`: lokale Zeit ohne Zone, wie die Cron-Uhrzeiten."""
    if zuletzt is not None:
        dann = datetime.fromisoformat(str(zuletzt))
        if dann.tzinfo is not None:
            dann = dann.astimezone().replace(tzinfo=None)
        if dann.date() >= jetzt.date():
            return False                    # heute schon gelaufen
    return (jetzt.hour, jetzt.minute) >= (int(stunde), int(minute))


def ausstiegs_job(conn_factory, watchlist_provider) -> None:
    """Taegliche Ausstiegs-Empfehlungen (2026-08-05, Punkt 3 scharfgeschaltet).

    DER BEFUND DAHINTER: 50 % der Signale standen einmal bei +1R, aber nur
    17,6 % kamen am Ziel an. Positionen geben Gewinne regelmaessig zurueck -
    der groesste gemessene Hebel des Systems.

    GEBAUT WAR DIE REGEL SEIT DEM 04.08., aber nur PASSIV: sie rechnete im
    Export und auf der Remote-Seite. Beides muss man aufrufen. Beim Export vom
    05.08. standen 15 von 28 offenen Signalen ueber der Schwelle, darunter SOL
    mit 10,63 R ungesichertem Buchgewinn - gesehen wurde das nur, weil zufaellig
    jemand hineinschaute. Dieser Job macht daraus eine Bringschuld.

    EINE MAIL PRO TAG, HOECHSTENS. Bewusst ein Sammel-Ueberblick statt einer
    Mail je Signal: bei 15 offenen Empfehlungen waeren 15 Mails Rauschen, und
    Rauschen wird ignoriert - dann waere nichts gewonnen. Sortiert nach
    ungesichertem Buchgewinn, damit die dringendste Zeile oben steht.

    KEINE MAIL, WENN NICHTS ANLIEGT. Eine taegliche "nichts zu tun"-Mail
    erzieht dazu, die Mail nicht mehr zu oeffnen.

    ADVISORY-ONLY (P-7): der Job rechnet und meldet. Er aendert keine Position,
    setzt keinen Stop und ruft keine Handels-API auf - es gibt keine.

    Abschaltbar ueber config.yaml risiko.ausstieg_trailing_ausloese_r = 0,
    ohne Codeaenderung. Der Grund steht dort: alle Kalibrierungszahlen stammen
    aus EINER Marktphase."""
    import config as config_module
    from agent.krypto.ausstiegsregel import parameter_aus_config
    from agent.krypto.backward_tracking import compute_ausstiegs_empfehlungen

    # DEN LAUF VERMERKEN, UND ZWAR BEI JEDEM AUSGANG (16.08.2026).
    #
    # Der Nachholer in `build_scheduler()` fragt "lief er heute schon?". Wuerde
    # nur der Erfolgsfall vermerkt, holte er bei jedem Neustart erneut nach -
    # bei elf Neustalten am Tag waeren das elf Mails. Der Job hatte seine
    # Gelegenheit, auch wenn er nichts zu melden fand.
    _c0 = conn_factory()
    try:
        db.merke_joblauf(_c0, "ausstiegs_empfehlungen")
    finally:
        _c0.close()
    from scheduler import rollen_job as _RJ_s2
    if _RJ_s2.alte_kette_stillgelegt():                     # W-3 S-2 (E-166): rechnet nur Signale der alten Kette
        logger.info("Ausstiegs-Empfehlungen uebersprungen - %s: keine Fuehrung, keine Ausstiegsverfolgung, keine Mail.",
                    _RJ_s2.S2_TEXT)
        return
    cfg = config_module.load_config()           # erst NACH der Sperre: eine kaputte config.yaml stoert den stillgelegten Job nicht

    _ausloese, _abstand, aktiv = parameter_aus_config(cfg)
    if not aktiv:
        logger.info("Ausstiegsregel deaktiviert (ausstieg_trailing_ausloese_r <= 0)")
        return

    conn = conn_factory()
    try:
        ergebnis = compute_ausstiegs_empfehlungen(conn, watchlist_provider(), cfg)
    except Exception:
        logger.exception("Ausstiegs-Empfehlungen fehlgeschlagen")
        return
    finally:
        conn.close()

    # ⚠️ 18.09.2026 (Schritt 59 Phase 1, Paket 1.4): die Fuehrung wird
    # PROTOKOLLIERT, bevor sie in die Mail geht - Empfehlungen UND gepruefte
    # Positionen ohne Empfehlung (der Vergleichsarm, B2). Eigener Fehlerfang:
    # eine Messung darf die Mail nicht verhindern.
    try:
        from agent import fuehrung_protokoll as _FP

        _c1 = conn_factory()
        try:
            _n = _FP.schreibe(_c1, ergebnis or {},
                              datetime.now(timezone.utc).isoformat())
            logger.info("Fuehrung protokolliert: %d Zeilen", _n)
        finally:
            _c1.close()
    except Exception:                                        # noqa: BLE001
        logger.exception("Fuehrungs-Protokoll nicht geschrieben")

    # ⚠️ 18.09.2026 (Paket 1.5, Befund 2.401): die Ausstiege nachziehen -
    # gemailte UND stumme. Bis heute stand bei 485 von 491 gemailten
    # `nicht_anwendbar`, also wurde keiner ausgewertet. Laeuft einmal
    # taeglich mit diesem Job mit und holt dabei auch die Altzeilen nach
    # (der Kurs nach n Tagen ist eine historische Tatsache).
    try:
        from agent import ausstieg_verfolgung as _AV

        _c2 = conn_factory()
        try:
            _st = _AV.verfolge(_c2)
            logger.info("Ausstiege verfolgt: %s", _st)
        finally:
            _c2.close()
    except Exception:                                        # noqa: BLE001
        logger.exception("Ausstiegs-Verfolgung nicht gelaufen")

    empfehlungen = (ergebnis or {}).get("empfehlungen") or []
    geprueft = (ergebnis or {}).get("geprueft")
    # ⚠️ A6 (P14 Spot B1, 11.10.2026, Nutzer: *"A6 ja mit B1"*): mit eingeschalteter Spot-Mitnahme fuehrt B1 den Spot-Bestand - die
    # Stop-Nachzieh-Zeilen fuer SPOT-Signale gehen nicht mehr in die Mail (Befund 11.10.: 50 von 50 Zeilen waren alte Spot-Signale
    # der angehaltenen Rollen-Kette). Hebel-Zeilen bleiben. Protokoll und Ausstiegs-Verfolgung oben laufen unveraendert (K19/K20).
    try:
        from agent import regel0_groesse as _G6
        if _G6.spot_mitnahme_aktiv():
            from agent.krypto.backward_tracking import TIER_HEBEL as _TH
            _n0 = len(empfehlungen)
            empfehlungen = [e for e in empfehlungen if e.get("tier") == _TH]
            if _n0 != len(empfehlungen):
                logger.info("Stop-Nachzieh-Mail: %d Spot-Zeilen nicht gemailt (A6 - der Spot-Bestand wird von B1 Mitnahme x3 gefuehrt)",
                            _n0 - len(empfehlungen))
    except Exception:                                        # noqa: BLE001
        logger.exception("A6-Filter nicht anwendbar - Mail unveraendert")
    if not empfehlungen:
        logger.info("Ausstiegsregel: keine Empfehlung offen (%s Signale geprueft)", geprueft)
        return

    logger.info("Ausstiegsregel: %d von %s offenen Signalen ueber der Schwelle",
                len(empfehlungen), geprueft)
    try:
        _sende_ausstiegs_email(empfehlungen, geprueft)
    except Exception:
        logger.exception("Ausstiegs-E-Mail fehlgeschlagen")


def _sende_ausstiegs_email(empfehlungen: list, geprueft) -> None:
    """Sammel-Mail der offenen Stop-Nachzieh-Empfehlungen.

    Der Leer-Guard steht ABSICHTLICH hier und nicht nur im Aufrufer: eine
    "0 Empfehlungen"-Mail erzieht dazu, die Mail nicht mehr zu oeffnen - und
    dann ist auch die eine wichtige nichts mehr wert. Beim Test fiel auf, dass
    ein Direktaufruf diese Mail sonst verschickt haette.

    KEIN RICHTUNGS-FILTER, UND ZWAR BEWUSST (bestaetigt 2026-08-06, nachdem der
    erste Lauf SHORT-Empfehlungen enthielt). `_ist_email_relevante_richtung()`
    gilt nur fuer SIGNAL-Mails, also fuer Vorschlaege, ETWAS NEUES ZU
    EROEFFNEN - dort blendet der BP-Schalter SHORT aus, weil es nicht
    ausfuehrbar waere. Diese Mail betrifft dagegen BEREITS OFFENE Positionen.
    Eine offene SHORT-Position muss gemanagt werden, egal wie der Schalter
    steht; sie zu verschweigen hiesse, den Nutzer genau ueber den Teil seines
    Portfolios im Dunkeln zu lassen, der gerade Gewinn absichern koennte (beim
    ersten Lauf: SOL SHORT mit 10,63 R). Der Schalter regelt, was NEU
    vorgeschlagen wird - nicht, was bereits laeuft."""
    import config as config_module
    from api.email_notify import send_notification_email

    if not empfehlungen:
        return

    email_cfg = config_module.load_config().get("benachrichtigung", {}).get("email", {})
    if not email_cfg.get("aktiv", False):
        return
    empfaenger = email_cfg.get("empfaenger")
    if not empfaenger:
        return

    zeilen = [
        f"{len(empfehlungen)} von {geprueft} offenen Signalen haben ihren "
        f"Buchgewinn nicht abgesichert.",
        "",
        "Sortiert nach hoechstem erreichten Buchgewinn. Die Regel ist eine "
        "EMPFEHLUNG - sie fuehrt nichts aus.",
        "",
    ]
    for e in empfehlungen:
        stop = e.get("stop_empfohlen")
        zeilen.append(
            f"{e.get('symbol'):<10} {e.get('richtung','?'):<5} "
            f"({e.get('tier','?')}, seit {e.get('seit','?')})"
        )
        zeilen.append(
            f"    stand bei {e.get('mfe_r')} R - Stop von {e.get('stop_bisher')} "
            f"auf {round(stop, 8) if isinstance(stop, (int, float)) else stop} "
            f"nachziehen, sichert {e.get('sichert_r')} R"
        )
    zeilen += [
        "",
        "Warum das zaehlt: 50 % der Signale standen einmal bei +1R, nur 17,6 % "
        "kamen am Ziel an.",
        "Abschalten: config.yaml risiko.ausstieg_trailing_ausloese_r auf 0.",
    ]
    send_notification_email(
        f"TradingInfoTool: {len(empfehlungen)} Stop-Nachzieh-Empfehlung(en)",
        "\n".join(zeilen),
        empfaenger,
    )


def kanarienvogel_job(mistral_client) -> None:
    """Taegliche LLM-Drift-Pruefung (2026-08-05, siehe agent/krypto/kanarienvogel.py).

    ANLASS war der 31.07.: das Hebel-Verhalten kippte binnen einer Stunde
    (selbst gewaehltes HALTEN von 35-51 auf 2-6 taeglich, Konfidenz 54,1 ->
    68,3 %), und wir haben TAGE im eigenen Regelwerk gesucht - drei
    Prompt-Regeln einzeln gegen einen Backtest, Gate, Markt, Messmethodik.
    Der Nachweis kam erst durch ein Replay derselben Faktensaetze mit dem
    bitgleichen Juli-Prompt: +12,6 Punkte Konfidenz bei unveraendertem
    Modellnamen. Dieser Job macht daraus eine laufende Messung.

    Fuenf eingefrorene Faktensaetze x 2 Wiederholungen = 10 Aufrufe taeglich.
    Bewusst klein: die Messung soll das Kontingent nicht spuerbar belasten,
    und fuer eine Verschiebung von der Groessenordnung des 31.07. reicht das
    bei weitem (Eigenrauschen rund ein halber Punkt, Bruch 12,6 Punkte).

    Faellt der Provider aus, meldet der Befund das ausdruecklich statt still
    Entwarnung zu geben - ein stummer Kanarienvogel ist kein gesunder.

    NICHT IM SCHEDULER REGISTRIERT (bewusst, 05.08.). Der Nutzer hat beim Bau
    gefragt, ob das Feature ueberhaupt Wert bringt - zu Recht: es erzeugt kein
    einziges zusaetzliches Signal, und der Drift, gegen den es schuetzt, ist
    inzwischen bekannt. Es ist eine Versicherung gegen eine WIEDERHOLUNG, kein
    Beitrag zum Ziel "mehr und bessere Signale". Der Baustein bleibt fertig und
    getestet liegen; die Grundlinie ist aufgenommen, damit ein spaeterer
    Vergleich ueberhaupt moeglich ist. Aktivieren heisst: einen add_job()-Aufruf
    in start_scheduler() ergaenzen (taeglich, vor dem Backward-Tracking).

    ⚠️ VOR EINER AKTIVIERUNG DEN PROVIDER TAUSCHEN (17.08.2026). Dieser
    Job laeuft ueber MISTRAL, und dessen Free-Plan ist seit dem 07.08.
    kostenpflichtig - jeder Aufruf endet mit "402 Payment Required". Wer
    ihn nach dem obigen Absatz einfach registriert, bekommt zehn
    Fehlschlaege taeglich und eine Drift-Messung, die nichts misst.
    Anders als bei den uebrigen Stellen gibt es hier KEINEN Rueckfall:
    der Kanarienvogel misst ein bestimmtes Modell, ein Ersatzprovider
    waere eine andere Messung.

    REVISIT-BEDINGUNG: sobald ein zweiter unerklaerter Verhaltenssprung
    auftritt - dann ist die Wiederholungswahrscheinlichkeit belegt statt
    vermutet."""
    from agent.krypto.hebel_analyst import SYSTEM_PROMPT
    from agent.krypto.kanarienvogel import pruefe_llm_drift

    if mistral_client is None:
        logger.info("Kanarienvogel uebersprungen - kein Mistral-Client")
        return

    def frage(client, fakten, prompt):
        # `json` WAR IN DIESEM MODUL NIRGENDS IMPORTIERT (gefunden 15.08.2026
        # mit der Suche nach freien Namen). Aufgefallen ist es nie, weil der
        # Kanarienvogel einen Mistral-Client braucht und Mistral seit dem
        # 07.08. nicht mehr im Betrieb ist - die Zeile darueber kehrt vorher
        # zurueck. Beim ersten echten Lauf waere es ein NameError gewesen.
        import json

        roh = client.chat(
            [{"role": "system", "content": prompt},
             {"role": "user", "content": json.dumps(fakten, ensure_ascii=False)}],
            temperature=0.2,
            response_format={"type": "json_object"},
        )
        return json.loads(roh)

    try:
        befund = pruefe_llm_drift(mistral_client, SYSTEM_PROMPT, frage)
    except Exception:
        logger.exception("Kanarienvogel-Lauf fehlgeschlagen")
        return

    if befund.abweichung:
        logger.warning("KANARIENVOGEL: %s", befund.meldung)
    else:
        logger.info("Kanarienvogel: %s (%d Aufrufe, %d Fehler)",
                    befund.meldung, befund.n_aufrufe, befund.n_fehler)


def portfolio_wert_job(conn_factory, watchlist_provider) -> None:
    """Taeglicher Portfoliowert + Z-3/RM-7-Pruefung (2026-08-04, Task #612).

    Schreibt den heutigen Wert fort und prueft die Drawdown-Notbremse. Kein
    eigener Netzwerk-Call - Bestaende und Kurse liegen bereits in der DB, wie
    beim Backward-Tracking. Deshalb auch dieselbe Uhrzeit-Logik: nach dem
    naechtlichen Kurs-Refresh.

    Z-3 ist ein ALERT, keine Automatik (Spezifikation Zeile 58) - das System
    hat ohnehin keine Handels-API. Die Mail sagt "melden und Kapitalschutz S-5
    erwaegen", nicht "verkaufen".

    ⚠️ SEIT E-210 (30.11.2026, Nutzer: *"Z3-a: nur Neues"*) NUR BEI NEUER INFORMATION:
    erste Ueberschreitung, jedes neue Tief, erneute Ueberschreitung nach einer
    Erholung unter die Schwelle, Ende beim neuen Hoechststand
    (`agent.portfolio_historie.z3_meldungen`). Vorher kam die Mail jeden Tag mit
    derselben Aussage (seit 14.11. taeglich) - das widersprach "jede Mail eine
    Handlung". RG-6 bleibt: Schwelle und Alarm bleiben, nichts ist abgeschaltet;
    taeglich steht Z-3 weiter auf der Statusseite und im Log."""
    import config as config_module
    from agent.portfolio_historie import pruefe_z3, schreibe_tageswert
    from api.email_notify import send_notification_email

    conn = conn_factory()
    try:
        watchlist = watchlist_provider()
        # ⚠️ MIT EINGABEPRUEFUNG (15.09.2026, 2.387-fortschreibung): fehlt einem
        # Boersentitel der Kurs des Handelstages, wird einmal nachgeladen.
        ergebnis = _tageswert_mit_eingabepruefung(conn, watchlist)
        # ⚠️ NUR WENN GESCHRIEBEN (11.09.2026). An einem verworfenen Tag sind
        # `wert_eur` und `index` None - `%.2f` darauf erzeugte im Log einen
        # ,Logging error' statt einer Aussage. Die Warnung zum verworfenen
        # Tag schreibt `schreibe_tageswert` selbst.
        if ergebnis.get("geschrieben"):
            logger.info(
                "Portfolio-Wert %s: %.2f EUR, Index %.3f, %d Symbole ohne Kurs, "
                "%d Kurse fortgeschrieben",
                ergebnis["datum"], ergebnis["wert_eur"], ergebnis["index"],
                ergebnis["symbole_ohne_kurs"],
                len(ergebnis.get("fortgeschrieben") or ()),
            )

        config_dict = config_module.load_config()
        schwelle = config_dict.get("ziele", {}).get("max_drawdown_prozent", 15)
        z3 = pruefe_z3(conn, schwelle_prozent=schwelle)
        import json as _json
        from agent.portfolio_historie import META_Z3_EPISODE, z3_meldungen

        _reihe = [(z["datum"], z["index_wert"], 0) for z in db.get_portfolio_wert_historie(conn)
                  if z["index_wert"] is not None]
        try:
            zustand = _json.loads(db.get_meta_wert(conn, META_Z3_EPISODE) or "{}")
        except ValueError:
            zustand = {}
        arten, zustand_neu, ep = z3_meldungen(_reihe, schwelle, zustand)
        logger.info(
            "Z-3: Rueckschlag %.1f%% (Schwelle %.0f%%, %d Tage Historie), Episode seit Hoch %s, tiefster %.1f%% am %s"
            " - %s", z3["aktuell_prozent"], schwelle, z3["tage_historie"], ep["hoch_am"], ep["tief_prozent"],
            ep["tief_am"], ", ".join(arten) if arten else "keine neue Information, keine Mail (E-210)",
        )
        if not arten:
            return
        if z3["ausgeloest"]:
            logger.warning(
                "Z-3 AUSGELOEST: Rueckschlag %.1f%% >= Schwelle %.0f%%",
                z3["aktuell_prozent"], schwelle,
            )
        email_cfg = config_dict.get("benachrichtigung", {}).get("email", {})
        empfaenger = email_cfg.get("empfaenger")
        if not (email_cfg.get("aktiv", False) and empfaenger):
            db.set_meta_wert(conn, META_Z3_EPISODE, _json.dumps(zustand_neu))
            return

        hinweis = ""
        if z3["datenbasis_duenn"]:
            hinweis = (
                f"\n\nACHTUNG zur Einordnung: die Wertreihe umfasst erst "
                f"{z3['tage_historie']} Tage. Ein Hoechststand aus so kurzer Historie "
                "ist wenig aussagekraeftig - dieser Alarm sagt derzeit mehr ueber die "
                "Datenlage als ueber den Markt."
            )
        _neu = {
            "ausgeloest": "Z-3 / RM-7 (Drawdown-Notbremse) ausgeloest - erste Ueberschreitung in dieser Episode "
                          f"(Hoch am {ep['hoch_am']}; tiefster Stand seitdem {ep['tief_prozent']:.1f} % am {ep['tief_am']} - "
                          "gegen diesen Wert misst ein kuenftiges NEUES TIEF).",
            "erneut": f"Z-3 ERNEUT UEBER DER SCHWELLE: Rueckschlag wieder {ep['aktuell_prozent']:.1f} % seit dem Hoch am "
                      f"{ep['hoch_am']}, nach einer Erholung unter {schwelle} % (bisher tiefster Stand "
                      f"{float(zustand_neu.get('vorher_tief_prozent') or 0):.1f} % am {zustand_neu.get('vorher_tief_am')}). "
                      "Neue Tiefs zaehlen ab heute.",
            "neues_tief": f"Z-3: NEUES TIEF - Rueckschlag {float(zustand_neu.get('gemeldet_tief_prozent') or 0):.1f} % "
                          f"seit dem Hoch am {ep['hoch_am']} "
                          f"(bisher tiefster gemeldeter Stand {float(zustand_neu.get('vorher_tief_prozent') or 0):.1f} % "
                          f"am {zustand_neu.get('vorher_tief_am')}).",
            "beendet": f"Z-3 BEENDET - der Index hat einen neuen Hoechststand ({ep['hoch_am']}); die Episode ist vorbei.",
        }
        if not zustand and "ausgeloest" in arten and (ep["hoch_am"] or "") < "2026-11-30":
            _neu["ausgeloest"] += (" Hinweis: erste Meldung nach der Umstellung E-210 - die Episode lief schon vorher; "
                                   "ab jetzt kommt die Mail nur noch bei neuer Information.")
        body = (
            "\n".join(_neu[a] for a in arten) + "\n\n"
            "Seit E-210 (30.11.2026) kommt diese Mail nur bei neuer Information: erste Ueberschreitung, neues Tief, "
            "erneute Ueberschreitung nach einer Erholung, Ende beim neuen Hoechststand. Den taeglichen Stand zeigt die "
            "Statusseite.\n\n"
            f"Rueckschlag vom Hoechststand: {z3['aktuell_prozent']:.1f} %\n"
            f"Schwelle (ziele.max_drawdown_prozent): {schwelle} %\n"
            f"Groesster Rueckschlag im Zeitraum: {z3['max_prozent']:.1f} % "
            f"({z3['hoch_am']} bis {z3['tief_am']})\n"
            f"Datenbasis: {z3['tage_historie']} Tage\n\n"
            "Gerechnet wird auf einer mengenkonstanten Wertreihe - Zukaeufe und "
            "Verkaeufe sind herausgerechnet, der Rueckschlag ist also reine "
            "Marktbewegung, kein Effekt eigener Handelsaktivitaet.\n\n"
            "Z-3 ist ein hartes Limit und laut RG-6 weder durch den Nutzer noch "
            "durch die KI ueberschreibbar. Es wirkt als dringender Hinweis, nicht "
            "als automatische Aktion. Den Kapitalschutz-Modus S-5 der Spezifikation "
            "gibt es im System noch nicht - was aus einem tiefen Rueckschlag folgt, "
            "ist eine Mess- und Regelfrage fuer das Zielbild (P2)."
            f"{hinweis}"
        )
        _betreff = {"ausgeloest": "Z-3 AUSGELOEST - Drawdown-Notbremse",
                    "neues_tief": "Z-3 NEUES TIEF - Rueckschlag %.1f %%" % float(zustand_neu.get("gemeldet_tief_prozent") or 0),
                    "erneut": "Z-3 ERNEUT UEBER DER SCHWELLE - Rueckschlag %.1f %%" % ep["aktuell_prozent"],
                    "beendet": "Z-3 BEENDET - neuer Hoechststand"}
        # Zustand NUR nach erfolgreichem Versand - send_notification_email meldet einen Fehlschlag still mit False;
        # dann bleibt der alte Zustand und die Meldung kommt am naechsten Tag erneut, statt verloren zu gehen.
        if send_notification_email("TradingInfoTool: " + " / ".join(_betreff[a] for a in arten), body, empfaenger):
            db.set_meta_wert(conn, META_Z3_EPISODE, _json.dumps(zustand_neu))
    except Exception:
        logger.exception("portfolio_wert_job fehlgeschlagen")
        # ⚠️ HIER FEHLTE DAS ZWEITE ARGUMENT (gefunden 11.09.2026). Der Aufruf
        # warf selbst einen TypeError - ausgerechnet im Fehlerzweig, die
        # Meldung kam nie an.
        _notify_job_failure("portfolio_wert_job",
                            "Portfoliowert-Job fehlgeschlagen - Einzelheiten "
                            "im Log (portfolio_wert_job).")
    finally:
        # Siehe `merke_joblauf()` - der Nachholer beim Start fragt danach.
        db.merke_joblauf(conn, "portfolio_wert")
        conn.close()


def backward_tracking_job(conn_factory, watchlist_provider) -> None:
    """Selbstverifikations-Vision Schritt 2 (2026-07-10, siehe
    agent/krypto/backward_tracking.py) - taeglich, feste Uhrzeit (siehe
    build_scheduler()): prueft vergangene KAUFEN/NACHKAUFEN-Signale gegen die
    bereits vorhandene Kurshistorie (price_history/price_history_ohlc), kein
    eigener Netzwerk-Call noetig - reine Beobachtung, keine Empfehlung/kein Veto.

    2026-07-15 um Hebel-Signale erweitert (agent/krypto/hebel_backward_tracking.py) -
    derselbe taegliche Lauf, dieselbe Fehlerbehandlung, kein zweiter Scheduler-
    Eintrag noetig (identisches Timing, identische Konfiguration).
    `watchlist_provider` siehe refresh_prices_job()-Docstring (2026-07-23)."""
    from scheduler import rollen_job as _RJ_s2
    if _RJ_s2.alte_kette_stillgelegt():                     # W-3 S-2 (E-166): misst nur Signale der alten Kette
        logger.info("Backward-Tracking uebersprungen - %s: die offenen Alt-Signale bleiben unveraendert.", _RJ_s2.S2_TEXT)
        _c = conn_factory()                                  # der Nachholer fragt "lief er heute?" - wie im `finally` unten
        try:
            db.merke_joblauf(_c, "backward_tracking")
        finally:
            _c.close()
        return
    watchlist = watchlist_provider()
    conn = conn_factory()
    try:
        import config as config_module
        from agent.krypto.backward_tracking import run_backward_tracking
        from agent.krypto.hebel_backward_tracking import run_hebel_backward_tracking

        config_dict = config_module.load_config()
        result = run_backward_tracking(conn, watchlist, config_dict)
        logger.info(
            "Backward-Tracking (Spot): %d geprüft, %d Take-Profit, %d Stop-Loss, %d abgelaufen, %d weiterhin offen",
            result.geprueft_count, result.resolved_take_profit, result.resolved_stop_loss,
            result.expired, result.still_open,
        )
        hebel_result = run_hebel_backward_tracking(conn, watchlist, config_dict)
        logger.info(
            "Backward-Tracking (Hebel): %d geprüft, %d Take-Profit, %d Stop-Loss, %d Liquidation, "
            "%d abgelaufen, %d weiterhin offen",
            hebel_result.geprueft_count, hebel_result.resolved_take_profit, hebel_result.resolved_stop_loss,
            hebel_result.resolved_liquidation, hebel_result.expired, hebel_result.still_open,
        )
        db.set_backward_tracking_last_run_date(conn, datetime.now().date().isoformat())
    except Exception as exc:
        logger.exception("Backward-Tracking fehlgeschlagen")
        _notify_job_failure("backward_tracking", f"Backward-Tracking fehlgeschlagen: {exc}")
    finally:
        # EIGENER SCHLUESSEL neben `set_backward_tracking_last_run_date`. Jene
        # Zeile steuert die FACHLICHE Fortschreibung; diese hier nur, ob der
        # Nachholer beim naechsten Start feuern muss. Zwei Fragen, zwei
        # Zeilen - sonst haengt die eine an der Semantik der anderen.
        db.merke_joblauf(conn, "backward_tracking")
        conn.close()


def marktscan_backward_tracking_job(
    coingecko_client, kraken_client, conn_factory, watchlist_provider, fred_api_key,
    mistral_client=None, gemini_client=None,
) -> None:
    """Erfolgsmessung fuer Marktscan-Kandidaten (2026-07-30, Teil 2 der Reifegrad-/
    Erfolgsmessung-Runde, siehe agent/krypto/marktscan_backward_tracking.py
    Modul-Docstring). Taeglich, feste Uhrzeit (siehe build_scheduler()) - startet
    neue Messungen (Kaufkandidaten + "heisse" Watchlist-Kandidaten) und prueft
    laufende Messungen gebuendelt gegen aktuelle CoinGecko-Preise. P-8: ohne
    mindestens einen LLM-Client (Mistral/Gemini) wird die synchrone LLM-
    Kurzbegruendung bei Erfolg uebersprungen (kein Fehler, siehe
    run_marktscan_backward_tracking()-Docstring), die Erfolgsmessung selbst
    laeuft trotzdem."""
    watchlist = watchlist_provider()
    try:
        import config as config_module
        from agent.krypto.marktscan_backward_tracking import run_marktscan_backward_tracking

        config_dict = config_module.load_config()
        if not (config_dict.get("marktscan") or {}).get("aktiv", False):     # W-3 S-2 Frage 2 (E-166): im Zweifel AUS
            logger.info("Marktscan-Erfolgsmessung: Marktscan deaktiviert - übersprungen")
            return
        # ⚠️ MISTRAL IST RAUS - DIESELBE BEHANDLUNG WIE BEI DER
        # KATEGORIE-SYNTHESE AM 14.08., hier nachgezogen am 17.08.2026
        # (Nutzerfrage an der Budgetanzeige: *"wie kann es sein, dass
        # Mistral einen Aufruf hatte?"*).
        #
        # Hier stand `mistral_client or gemini_client` - Mistral ZUERST.
        # Sein Free-Plan wurde am 07.08. kostenpflichtig; seither
        # beantwortet er jeden Aufruf mit "402 Payment Required", der
        # Rueckfall auf Gemini traegt. Der Ruf kostete also nichts ausser
        # Verzoegerung, einer Fehlerzeile - und einer "1" in der
        # Budgetanzeige, die eine Nutzung behauptet, die es nicht gab.
        #
        # Am 14.08. wurde genau das an der Kategorie-Synthese bereinigt.
        # Diese Stelle blieb stehen: dieselbe Zeile, zwei Behandlungen.
        #
        # DER PARAMETER BLEIBT in der Signatur - der Scheduler uebergibt
        # ihn, und ihn dort zu entfernen waere eine Aenderung an mehreren
        # Aufrufstellen fuer nichts. Wer Mistral wieder bezahlt, traegt
        # ihn hier wieder ein.
        llm_client = gemini_client
        result = run_marktscan_backward_tracking(
            conn_factory, coingecko_client, kraken_client, llm_client, watchlist, fred_api_key, config_dict,
        )
        logger.info(
            "Marktscan-Erfolgsmessung: %d neue Messung(en) gestartet, %d geprüft, %d Erfolg(e), "
            "%d kein Erfolg, %d Schnellerfolg(e)%s",
            result["neue_messungen"], result["geprueft"], result["erfolge"], result["kein_erfolg"],
            len(result["schnellerfolge"]),
            # Seit 2026-08-09: der Preisabruf ist fail-soft (ein 504 hat vorher
            # den ganzen Lauf beendet). Ohne diesen Zusatz sähe ein Lauf mit
            # gescheitertem Abruf aus wie ein ruhiger Lauf mit 0 Prüfungen.
            f" - ACHTUNG Preisabruf fehlgeschlagen: {result['preis_abruf_fehler']}"
            if result.get("preis_abruf_fehler") else "",
        )
        _notify_marktscan_schnellerfolg(result["schnellerfolge"], config_dict)
    except Exception as exc:
        logger.exception("Marktscan-Erfolgsmessung fehlgeschlagen")
        _notify_job_failure("marktscan_backward_tracking", f"Marktscan-Erfolgsmessung fehlgeschlagen: {exc}")


def makro_analog_job(conn_factory, fred_api_key) -> None:
    """Historischer Makro-Konstellationsvergleich (2026-07-18, siehe
    agent/krypto/makro_analog.py Modul-Docstring) - taeglich: Historie
    (FRED/yfinance/blockchain.com) auffrischen, Top-Analoge neu berechnen,
    Ergebnis cachen (makro_analog_ergebnis). Baut jeden Lauf auf der bereits
    gespeicherten Historie additiv auf (COALESCE-Merge, siehe
    upsert_makro_historie_monat()) - ein einzelner Fehlschlag einer Quelle
    (z.B. FRED_API_KEY fehlt) blockiert die anderen nicht, siehe
    run_makro_analog_update()-Docstring."""
    conn = conn_factory()
    try:
        import config as config_module
        from agent.krypto.makro_analog import run_makro_analog_update

        config_dict = config_module.load_config()
        fakt = run_makro_analog_update(conn, fred_api_key, config_dict)
        # SICH SELBST BUCHEN (17.08.2026) - aus demselben Grund wie beim
        # `externe_reihen_job`, hier aber mit einer zweiten Folge: die
        # Monatstabelle fuehrt keinen Abrufstempel. Ohne diese Zeile
        # koennte die Frischepruefung nicht zwischen "der Anbieter hat
        # nichts Neues" (normal, monatlich) und "der Job laeuft nicht"
        # (Ausfall) unterscheiden - und meldete jeden Tag einen Ausfall,
        # bis niemand mehr hinsieht.
        from database import db as _DB

        _DB.merke_joblauf(conn, "makro_analog")
        if fakt is not None:
            logger.info(
                "Makro-Analog-Vergleich: %d historische Analoge gefunden (aktueller Monat %s)",
                fakt["anzahl_analoge"], fakt["aktueller_monat"],
            )
        else:
            logger.info("Makro-Analog-Vergleich: noch keine auswertbare Historie (zu fruehe Datenlage).")
    except Exception as exc:
        logger.exception("Makro-Analog-Vergleich fehlgeschlagen")
        _notify_job_failure("makro_analog", f"Makro-Analog-Vergleich fehlgeschlagen: {exc}")
    finally:
        conn.close()


# Welcher physisch hinterlegte ETF steht fuer welchen Rohstoff.
# MANUELL GEPFLEGT wie `SYMBOL_ZU_COT_ROHSTOFF` - eine Heuristik ueber
# Namen waere fragiler, und es sind drei Zeilen.
#
# Kupfer fehlt absichtlich: CPER liefert keine `sharesOutstanding`
# (live geprueft 17.08.).
ROHSTOFF_ZU_ETF = {
    "gold": "GLD",
    "silber": "SLV",
    "erdgas": "UNG",
}


def _etf_bestaende(conn, heute: str, ticker=None) -> int:
    """Stueckzahl der physisch hinterlegten ETF (GLD/SLV/UNG) -> `externe_reihe`.

    ⚠️⚠️ SCHALTER (E-204, 29.11.2026, R-R15): Yahoo verbietet den
    automatisierten Abruf; die Reihe hat keinen laufenden Leser (Rolle G
    ruht). Aus -> kein Abruf, die gespeicherte Reihe bleibt stehen.
    Ausgelagert aus `externe_reihen_job`, damit die Suite den Schalter am
    SEITENEFFEKT prueft (`ticker` = Ersatz fuer `yfinance.Ticker`)."""
    import quellen_schalter as _QS
    from database import db as DB

    if not _QS.aktiv("yahoo_etf_bestand"):
        logger.info("ETF-Bestaende: Quelle aus (quellen_schalter "
                    "yahoo_etf_bestand, E-204) - kein Abruf.")
        return 0
    geschrieben = 0
    try:
        if ticker is None:
            import yfinance as _yf

            ticker = _yf.Ticker
        for stoff, etf in ROHSTOFF_ZU_ETF.items():
            stueck = (ticker(etf).info or {}).get("sharesOutstanding")
            if stueck:
                geschrieben += DB.schreibe_externe_reihe(
                    conn, "etf_bestand", f"{stoff}_stueckzahl",
                    [(heute, float(stueck))])
    except Exception as exc:                                 # noqa: BLE001
        logger.info("ETF-Bestaende nicht auffrischbar: %s", exc)
    return geschrieben


def _aktien_symbole() -> list:
    """Die Aktien der Watchlist - aus der Konfiguration, nicht aus einer Liste.

    Eine zweite, hier gepflegte Aufzaehlung waere die naechste Stelle, an der
    ein neuer Wert vergessen wird."""
    import config as config_module

    raus = []

    def geh(o):
        if isinstance(o, dict):
            if o.get("symbol") and str(o.get("assetklasse", "")).lower() in (
                    "aktien", "aktie"):
                raus.append(str(o["symbol"]).upper())
            for v in o.values():
                geh(v)
        elif isinstance(o, list):
            for v in o:
                geh(v)

    geh(config_module.load_config())
    return sorted(set(raus))


def _aktien_reihen(conn) -> int:
    """Leerverkaufsposition und Insiderzaehlung je Aktie - beide persistiert.

    ⚠️ DIE INSIDERZAHLEN GEHOEREN ZWINGEND HIERHER und nicht in die Rolle.
    Ein Form-4-Abruf sind mehrere Anfragen je Symbol; die SEC drosselt bei
    zehn je Sekunde, und `get_recent_insider_transactions` faengt jeden
    Filing-Fehler einzeln ab. Eine Sperre erschiene damit als "keine
    Insider-Aktivitaet" - eine Aussage ueber das Unternehmen, die niemand
    geprueft hat. Am 16.08. ist genau das passiert, deshalb gibt es jetzt
    `SecGesperrtError`: hier wird sie GEMELDET statt verschluckt."""
    from api.finra import get_days_to_cover_history
    from api.sec_edgar import (
        SecGesperrtError,
        get_recent_insider_transactions,
        summarize_insider_activity,
    )
    from database import db as DB

    import quellen_schalter as _QS

    heute = datetime.now(timezone.utc).date().isoformat()
    geschrieben = 0
    # ⚠️⚠️ SCHALTER (E-204, 29.11.2026, R-R15): FINRA ohne Konto und Yahoo-
    # Fundamentaldaten haben keinen laufenden Leser (Rollen G/BC ruhen).
    # Einmal je Lauf gelesen, nicht je Symbol - ein Lauf soll nicht halb
    # an, halb aus sein. Der SEC-Teil laeuft unveraendert weiter.
    _finra_an = _QS.aktiv("finra_leerverkauf")
    _fund_an = _QS.aktiv("yahoo_fundamentaldaten")
    if not _finra_an:
        logger.info("Leerverkaufspositionen: Quelle aus (quellen_schalter "
                    "finra_leerverkauf, E-204) - kein Abruf.")
    if not _fund_an:
        logger.info("Fundamentaldaten: Quelle aus (quellen_schalter "
                    "yahoo_fundamentaldaten, E-204) - kein Abruf.")
    for sym in _aktien_symbole():
        if _finra_an:
            try:
                geschrieben += DB.schreibe_externe_reihe(
                    conn, "finra", f"{sym}_days_to_cover",
                    get_days_to_cover_history(sym))
            except Exception as exc:                         # noqa: BLE001
                logger.info("Leerverkaufsposition %s nicht auffrischbar: %s", sym, exc)
        # FUNDAMENTALDATEN (17.08.2026). Sie gehen an Rolle BC, nicht an G -
        # der erste Fakt der entscheidenden Rolle, der nicht aus der
        # Kerzenreihe stammt. Als ZEITREIHE abgelegt, obwohl heute nur der
        # letzte Wert gelesen wird: damit baut sich nebenbei die Historie
        # auf, die ein spaeteres Perzentil braucht - und ein Wachstum gegen
        # die eigene Vergangenheit ist eine bessere Aussage als eines gegen
        # nichts.
        if _fund_an:
            try:
                from api.yfinance_client import fetch_fundamentals

                f = fetch_fundamentals(sym, sym)
                for feld in ("gewinnwachstum_pct", "umsatzwachstum_pct"):
                    wert = getattr(f, feld, None)
                    if wert is not None:
                        geschrieben += DB.schreibe_externe_reihe(
                            conn, "yfinance", f"{sym}_{feld}",
                            [(heute, float(wert))])
            except Exception as exc:                         # noqa: BLE001
                logger.info("Fundamentaldaten %s nicht auffrischbar: %s", sym, exc)
        try:
            tr = get_recent_insider_transactions(sym, max_filings=40,
                                                 lookback_tage=90)
            z = summarize_insider_activity(tr) or {}
            # AUCH NULL WIRD GESCHRIEBEN. "Niemand hat gekauft" ist ein Fakt;
            # ohne die Zeile waere er von "wir haben nicht nachgesehen" nicht
            # zu unterscheiden - und ueber die Zeit entsteht so nebenbei die
            # Reihe, die ein spaeteres Perzentil braucht.
            geschrieben += DB.schreibe_externe_reihe(
                conn, "sec_edgar", f"{sym}_insider_kaeufe",
                [(heute, float(z.get("anzahl_kaeufe") or 0))])
            geschrieben += DB.schreibe_externe_reihe(
                conn, "sec_edgar", f"{sym}_insider_verkaeufe",
                [(heute, float(z.get("anzahl_verkaeufe") or 0))])
        except SecGesperrtError as exc:
            # LAUT, NICHT LEISE: eine Sperre ist ein Betriebsvorfall. Nichts
            # wird geschrieben - der gestrige Stand bleibt stehen und ist
            # ehrlicher als eine frisch datierte Null.
            logger.warning("SEC gesperrt, Insiderzahlen fuer %s NICHT "
                           "aufgefrischt: %s", sym, exc)
        except Exception as exc:                             # noqa: BLE001
            logger.info("Insiderzahlen %s nicht auffrischbar: %s", sym, exc)
    return geschrieben


# ---------------------------------------------------------------------------
# ⚠️⚠️ DIE BETRIEBSKOPIE DER KURSREIHEN (20.09.2026, Nutzerentscheidung C)
# ---------------------------------------------------------------------------
#
# WOZU. `marktrang.schnitte()` rechnet aus `data/messdaten.db` den
# 200-Tage-Schnitt und daraus den Querschnittsrang. Die Datei lag am
# Notebook nie - entschieden am 02.09., weil `schnitt` damals kein Beitrag
# mehr war. Damit war er dort nicht rechenbar.
#
# ⚠️ WARUM DAS JETZT GEAENDERT WIRD: `schnitt` ist mit +0,1759 R der
# staerkste gemessene Beitrag, hat als einziger 100 % Abdeckung und ist
# dieselbe Achse wie `UNTER_SMA`, das Akkumulationsmass - M1-Kriterium 3.
#
# ⚠️⚠️ UND WARUM KEIN TRANSFER: der 200-Tage-Schnitt wandert taeglich, und
# `SCHNITT_FRISCHE_TAGE` laesst hoechstens zehn Tage altes Material zu.
# Eine einmalige Uebertragung traegt zehn Tage, dann faellt er wieder
# still aus - genau das ist am 18.09. passiert (2.486-schnitt-tot).
#
# GEMESSEN am 20.09.: 493 Paare, ein Aufruf je Paar, 0,242 s und Gewicht 1
# - rund 2 Minuten und 493 Gewichtspunkte gegen eine Grenze von 2.400 je
# Minute. Am Notebook 0 Rate-Limit-Treffer in 72 Stunden.
#
# ⚠️⚠️ AM NOTEBOOK NACHGEMESSEN: Erstbefuellung 325 s, taeglicher
# Nachlauf 167 s. Wer hier ,ein paar Sekunden` erwartet, hat einen
# Probelauf mit wenigen Paaren hochgerechnet - genau der Fehler stand
# am 20.09. an vier Stellen in der Doku. Es sind 493 Paare, und jedes
# kostet einen Abruf.
BETRIEBSREIHEN_DB = "data/messdaten.db"
BETRIEBSREIHEN_TAGE = 500      # 200 fuer den Schnitt, Rest Puffer
# ⚠️⚠️ 400, NICHT 220 - UND DAS IST GEMESSEN (20.09.2026). Zuerst stand
# hier 220 mit der Begruendung ,der Betrieb braucht nur die 200 Tage des
# Schnitts`. Technisch stimmt das - aber die Betriebskopie hatte damit 53
# Symbole MEHR als die Messbasis, alle mit unter 400 Kerzen. Dieselbe
# Entkopplung wie die fehlenden eingestellten Werte, nur andersherum.
#
# ⚠️ Ein Rang fuer einen Wert, den die MESSUNG nie enthielt, ist keine
# Bewertung, sondern eine Extrapolation. Die Grenze ist deshalb
# `lade_messreihen.MIN_KERZEN` - dieselbe Zahl, eine Quelle.
BETRIEBSREIHEN_MINDEST = 400

# ⚠️⚠️⚠️ BEIDE ZUSTAENDE, UND DAS IST GEMESSEN (20.09.2026, Befund
# 2.487-grundgesamtheit). Zuerst lud dieser Job nur `TRADING`. Die
# Folge: 18 von 31 Kryptowerten der Kette bekamen ein ANDERES
# Fuenftel als auf der Messbasis - und zwar alle achtzehn ein
# niedrigeres.
#
# DIE URSACHE IST GEMESSEN, nicht vermutet: die 167 fehlenden Werte
# liegen im Median 65 Prozent UNTER ihrem eigenen 200-Tage-Schnitt
# (gegen +0,0145 bei den uebrigen). Sie sind der BODEN der
# Verteilung. Faellt der Boden weg, rueckt jeder Verbleibende im
# Perzentil nach unten.
#
# ⚠️ `BREAK` ist nicht gleich gescheitert - darin stecken auch
# Umbenennungen (BCC -> BCH, VEN -> VET). Die Gruppe ist heterogen;
# das gehoert in jeden Befund, der auf ihr steht
# (`lade_messreihen.paare`).
#
# ⚠️⚠️ DER BETRIEB MUSS DIESELBE GRUNDGESAMTHEIT HABEN WIE DIE
# MESSUNG. Sonst rechnet er nicht mit der Groesse, die gemessen
# wurde - und der registrierte Beitrag (+0,1759 R) gilt fuer etwas
# anderes als das, was laeuft.
BETRIEBSREIHEN_STATUS = ("TRADING", "BREAK")


def betriebsreihen_job(conn_factory) -> None:
    """Zieht die Kursreihen fuer `schnitt` nach - taeglich, inkrementell.

    ⚠️⚠️ DIE DATEI IST EINE BETRIEBSKOPIE UND KENNZEICHNET SICH SELBST
    (`_nur_betrieb`). Sie traegt nur die letzten Tage und keine
    eingestellten Werte; jede Messung darauf waere ueberlebensverzerrt.
    `backtest_llm1_historisch.lade_reihen_aus_db` bricht deshalb ab, wenn
    jemand es doch versucht - 32 Messskripte gehen durch diese Stelle.

    ⚠️ Schreibt NICHT in die Produktionsdatenbank. `lade_messreihen.py`
    sperrt das hart; hier steht der Pfad ohnehin fest.
    """
    import lade_messreihen as LM
    t0 = time.time()
    try:
        # ⚠️ ZWEI DURCHGAENGE, EINER JE ZUSTAND. Getrennt, damit
        # `messreihen_status` weiterhin ,handelnd` gegen
        # ,eingestellt` unterscheidet - eine gemeinsame Liste
        # verloere genau die Kennzeichnung, wegen der die
        # eingestellten ueberhaupt dabei sind.
        for _status in BETRIEBSREIHEN_STATUS:
            LM.main(["--db", BETRIEBSREIHEN_DB, "--schreiben",
                     "--betriebskopie", "--status", _status,
                     "--behalte-tage", str(BETRIEBSREIHEN_TAGE),
                     "--mindest", str(BETRIEBSREIHEN_MINDEST),
                     "--seit-letztem"])
    except SystemExit as stop:
        # ⚠️⚠️ `lade_messreihen` WIRFT SystemExit, NICHT Exception - und das
        # faengt `except Exception` nicht (SystemExit erbt von
        # BaseException). Ohne diesen Zweig haette die Sperre gegen das
        # Kuerzen der vollen Messbasis den Scheduler-Thread mitgerissen.
        #
        # ⚠️ AM DESKTOP IST GENAU DAS DER NORMALFALL: dort liegt unter
        # demselben Pfad die volle Messbasis, und die darf dieser Job
        # nicht anfassen. Kein Fehler, sondern der Schutz bei der Arbeit -
        # deshalb eine Warnung und KEINE Fehlermail.
        logger.warning("Betriebsreihen: abgelehnt - %s", stop)
        return
    except Exception as exc:                                 # noqa: BLE001
        logger.exception("Betriebsreihen: Nachlauf fehlgeschlagen")
        _notify_job_failure("betriebsreihen",
                            "%s: %s" % (type(exc).__name__, exc))
        return
    # ⚠️ DER NACHWEIS IST DAS ERGEBNIS, NICHT DER DURCHLAUF: gemeldet wird,
    # ob `schnitte()` danach wirklich Werte liefert. Ein Job, der laeuft
    # und nichts bewirkt, sieht sonst aus wie Erfolg.
    try:
        import agent.marktrang as _MR
        _MR._SCHNITT_ZWISCHEN.pop("werte", None)
        _n = len(_MR.schnitte())
    except Exception:                                        # noqa: BLE001
        _n = -1
    logger.info("Betriebsreihen: nachgezogen in %.0f s - `schnitt` liefert "
                "jetzt %d Symbole", time.time() - t0, _n)
    try:
        with conn_factory() as conn:
            db.merke_joblauf(conn, "betriebsreihen")
    except Exception:                                        # noqa: BLE001
        logger.exception("Betriebsreihen: Jobmarke nicht geschrieben")


def binance_ankuendigungen_job() -> None:
    """O29 (E-83/E-84, 08.10.2026): Binance-Ankuendigungen (Delisting, Monitoring) holen und jedes REGEL0-Signal protokollieren
    (agent/binance_ankuendigungen.py, Voranalyse_Schritt7 Par. 23.24/23.28). Eigener Job (Lehre 14.09.: Sammeln nicht im Job eines
    Verbrauchers), stuendlich VOR dem REGEL0-Lauf; die Signalmail liest nur die Ablage.

    NUR mit Schalter ``ankuendigung_aktiv`` (regel0_betrieb.yaml, je Lauf gelesen) UND nur am BETRIEBSGERAET - dieselbe Bedingung wie
    der Nachlader (``betrieb_erlaubt``): am Desktop liegt unter regel0_signale.db keine Betriebsablage. Scheitert nie nach aussen."""
    try:
        import agent.binance_ankuendigungen as BA
        import agent.regel0_nachlader as NL
        if not BA.aktiv():
            return
        erlaubt, grund = NL.betrieb_erlaubt(NL.DATEN_VORGABE)
        if not erlaubt:
            logger.info("Binance-Ankuendigungen: uebersprungen - %s", grund)
            return
        BA.lauf(NL.DATEN_VORGABE, NL.DATEN_VORGABE)
    except Exception:                                        # noqa: BLE001
        logger.exception("Binance-Ankuendigungen: Job fehlgeschlagen")


def regel0_nachlader_job() -> None:
    """Haelt die REGEL0-Datenbasis stuendlich aktuell (Schritt 7, S7-1b, 02.10.2026).

    Vier Dateien in data/ (Stundenkurse und Markpreise, `agent/regel0_nachlader.py`), je Symbol ab der letzten
    gespeicherten Stunde, nur abgeschlossene Stunden. Am Desktop gemessen: Stundenlauf 59 s, ein Monat Rueckstand 13 min.

    ⚠️⚠️ NUR AM BETRIEBSGERAET. Am Desktop liegen unter denselben Namen die MESSBASEN; die aendern sich nur von Hand,
    sonst ist keine Messung reproduzierbar (R-R11). Die Bedingung steht im Helfer `betrieb_erlaubt` (Datenzustand, kein
    Geraetename) - am Desktop ist das Ablehnen der Normalfall und KEIN Fehler, deshalb nur eine Logzeile.

    ⚠️ Schreibt NICHT in die Produktionsdatenbank - der Nachlader verweigert jede Datei ausser den vier
    (`--paket Regel0Betrieb`). Einzelne Symbolfehler zaehlt er nur: der naechste Lauf setzt dort ohne Luecke fort.
    Eine Fehlermail gibt es, wenn der ganze Lauf scheitert (z. B. Binance nicht erreichbar).
    """
    import agent.regel0_nachlader as NL
    ordner = NL.DATEN_VORGABE
    erlaubt, grund = NL.betrieb_erlaubt(ordner)
    if not erlaubt:
        logger.info("REGEL0-Nachlader: uebersprungen - %s", grund)
        return
    # S7-5a (03.10.2026): einmal je Tag (ab 02:00 UTC, nachgeholt) neu gelistete Assets aufnehmen - VOR dem Nachladen, damit
    # sie gleich die aktuelle Stunde mitbekommen. Ein Fehlschlag haelt das Nachladen nicht auf.
    try:
        if NL.neuaufnahme_faellig(ordner):
            _nb = NL.neuaufnahme(ordner, ausgabe=lambda s: logger.info("REGEL0-Neuaufnahme: %s", s.strip()))
            logger.info("REGEL0-Neuaufnahme: Regel %d, Datei %d, neu %d%s, Fehler %d", _nb["regel"], _nb["datei"], len(_nb["neu"]),
                        (" (%s)" % ", ".join(_nb["neu"])) if _nb["neu"] else "", len(_nb["fehler"]))
            if _nb["fehler"]:
                _notify_job_failure("regel0_neuaufnahme", "nicht aufgenommen: " + " | ".join(_nb["fehler"])[:500])
    except Exception as exc:                                 # noqa: BLE001
        logger.exception("REGEL0-Neuaufnahme: fehlgeschlagen")
        _notify_job_failure("regel0_neuaufnahme", "%s: %s" % (type(exc).__name__, exc))
    t0 = time.time()
    try:
        bericht = NL.lauf(ordner, ausgabe=lambda s: logger.info("REGEL0-Nachlader: %s", s.strip()))
    except SystemExit as stop:
        # `_pruefe_ziel` wirft SystemExit (erbt von BaseException, wie bei `betriebsreihen_job`)
        logger.error("REGEL0-Nachlader: abgelehnt - %s", stop)
        _notify_job_failure("regel0_nachlader", "abgelehnt: %s" % stop)
        return
    except Exception as exc:                                 # noqa: BLE001
        logger.exception("REGEL0-Nachlader: Lauf fehlgeschlagen")
        _notify_job_failure("regel0_nachlader", "%s: %s" % (type(exc).__name__, exc))
        return
    fehler = sum(x["fehler"] for x in bericht.values())
    logger.info("REGEL0-Nachlader: fertig in %.0f s - %d neue Stunden, %d Symbolfehler, Stand %s",
                time.time() - t0, sum(x["neue_stunden"] for x in bericht.values()), fehler,
                " · ".join("%s %s" % (k.replace(".db", ""), v["bis"]) for k, v in bericht.items()))
    _regel0_rechnung_starten()
    _regel0_mails()


def _regel0_positionsstand() -> dict:
    """04.10.2026: offene Hebelpositionen und Stand des Bitpanda-Abgleichs fuer die REGEL0-Erinnerung - NUR LESEND
    (``agent.regel0_mail.position_stand`` entscheidet). Wirft bei einem Lesefehler; dann geht die Erinnerung mit Vermerk raus."""
    from agent import hebel_abgleich as _HA
    conn = db.get_connection()
    try:
        f = _HA.frische(conn)
        pos = [(p.symbol, p.richtung, p.eroeffnet_am) for p in db.get_open_hebel_positions(conn)]
    finally:
        conn.close()
    return {"stand": f.get("stand"), "veraltet": bool(f.get("veraltet")), "stunden": f.get("stunden"), "positionen": pos}


def _regel0_fuehrung_zeilen(r: dict) -> str | None:
    """E2 (18.10.2026): die H15-Fuehrung der offenen Position zum Signal (Kurs, Liquidation, Abstand, Haltedauer) als Text - NUR LESEND."""
    from agent import hebelfuehrung as _HF
    name = (r.get("bitpanda") or r.get("symbol") or "").upper()
    conn = db.get_connection()
    try:
        tr = _HF.lade(conn, symbole=[name])
    finally:
        conn.close()
    return "\n".join("\n".join(_HF.zeilen(t)) for t in tr) if tr else None


def _regel0_spot_hinweis(r: dict) -> str | None:
    """O25 M-f (Nutzer 04.10.2026): hat die ALTE Spot-Kette in den letzten 24 h zu diesem Asset gemailt? Dann ein Satz in der
    REGEL0-Mail - ein anderes Geschaeft (Spot), nicht diese Wette. NUR LESEND (``signals``, Mailvermerk ``zugestellt``)."""
    name = (r.get("bitpanda") or r.get("symbol") or "").upper()
    if not name:
        return None
    grenze = (datetime.now(timezone.utc) - timedelta(hours=24)).isoformat()
    conn = db.get_connection()
    try:
        z = conn.execute("SELECT action, mail_versand_am FROM signals WHERE UPPER(symbol)=? AND mail_versand='zugestellt' "
                         "AND mail_versand_am >= ? AND COALESCE(instrument, 'spot') != 'hebel' ORDER BY mail_versand_am DESC LIMIT 1",
                         (name, grenze)).fetchone()
    finally:
        conn.close()
    if not z:
        return None
    try:
        am = datetime.fromisoformat(str(z[1])).astimezone().strftime("%d.%m. %H:%M")
    except ValueError:
        am = str(z[1])[:16]
    return ("Die alte Spot-Kette hat am %s zu %s „%s“ gemailt - ein anderes Geschäft (Spot, ohne Hebel), "
            "nicht diese Wette" % (am, name, z[0]))


def _regel0_mails() -> None:
    """S7-4 (E-46, 03.10.2026): faellige REGEL0-Mails aus der Ablage verschicken - Signal (Hebel-Schalter an, Stufe > 0),
    Korrektur (endgueltige Stufe weicht ab), Erinnerung (24 h um). Laeuft auch, wenn die Rechnung dieser Stunde scheiterte -
    die Erinnerungen haengen nicht an ihr. Versand ueber `_sende_hinweismail` (True nur bei echtem Versand); was nicht rausging,
    wird in der naechsten Stunde wieder versucht."""
    try:
        import agent.regel0_mail as _RM
        import agent.regel0_nachlader as _NL
        import agent.regel0_chart as _CH
        import agent.regel0_llm as _LLM
        import agent.binance_ankuendigungen as _BA
        import agent.indikator_chart as _IC
        # E-52: der Pruefblock der LLM-Sofortfassung - EIN Umlauf je Stundenlauf (Grenzen gegen Ressourcen- und Abfragestau)
        _kat = _LLM.lade()
        _um = _LLM.Umlauf(_kat, _regel0_llm_client_ref, _NL.DATEN_VORGABE)
        # O25: gegliedert (kurz fuer die Einschaetzung, lang fuer die Begruendung) - regel0_llm.mail_teile
        _pruef = ((lambda r: _LLM.mail_teile(_LLM.pruefe_signal(r, _regel0_llm_client_ref, _NL.DATEN_VORGABE, _NL.DATEN_VORGABE,
                                                                db.DB_PATH, _kat, umlauf=_um), _kat))
                  if _kat.get("mail_block") else
                  # SCHATTEN (03.10.): rechnen und ablegen, aber NICHTS an die Mail anhaengen (leere Zeilenliste)
                  (lambda r: (_LLM.pruefe_signal(r, _regel0_llm_client_ref, _NL.DATEN_VORGABE, _NL.DATEN_VORGABE, db.DB_PATH, _kat,
                                                 umlauf=_um), [])[1])
                  if _kat.get("schatten") else None)
        z = _RM.versende(_NL.DATEN_VORGABE, _sende_hinweismail,
                         melden=lambda t: _sende_hinweismail("TradingInfoTool: REGEL0 Zuordnung zweifelhaft - Signal nicht gemailt", t),
                         bild=lambda r: _CH.bild(r, _NL.DATEN_VORGABE),       # E-50 N-f: das Chart in der Signalmail
                         pruefung=_pruef,
                         position=_regel0_positionsstand,   # 04.10.: Ausstiegserinnerung nur bei offener Hebelposition
                         fuehrung=_regel0_fuehrung_zeilen,  # E2 (18.10.2026): H15-Zeilen in der einmaligen 72-h-Erinnerung
                         spot=_regel0_spot_hinweis,          # O25 M-f: die alte Spot-Kette mailte zum selben Asset
                         senden_html=lambda b, t, h, bi: _sende_hinweismail(b, t, bi, h),   # O25 M-d: eigenes HTML
                         # O29 (E-83/E-84): Binance-Ankuendigung als Fakt - nur mit Schalter ankuendigung_aktiv, liest nur die Ablage
                         ankuendigung=lambda r: _BA.mailteile_aus_ablage(_NL.DATEN_VORGABE, r),
                         # P22 (15.10.2026): Verwaesserung des Assets als Fakt - "beim Kauf" (Nutzer); liest Mengenreihe + Ablage nur
                         verwaesserung=lambda r: __import__("agent.verwaesserung", fromlist=["mailteil"]).mailteil(_NL.DATEN_VORGABE, r["symbol"]),
                         # O52 (15.10.2026): CPI/Arbeitsmarkt/FOMC im Trade-Fenster als Fakt mit gemessenem Wert (Schritt7 §23.53) - kein Gate
                         termin=lambda r: __import__("agent.termin_fakt", fromlist=["mailteil"]).mailteil(r),
                         # O54 (15.10.2026): Makro-Lage lang/kurz als Fakt (Gewichtung beim Nutzer, Schritt7 §23.57) - kein Gate
                         makro=lambda r: __import__("agent.makro_lage", fromlist=["mailteil"]).mailteil(),
                         # O21 (17.10.2026): Messstand der REGEL0 im Betrieb als Fakt mit Spanne und Tagen (Schritt7 §23.64) - kein Gate
                         messstand=lambda r: __import__("agent.regel0_messstand", fromlist=["mailteil"]).mailteil(_NL.DATEN_VORGABE),
                         # O45 (11.10.2026): Wochen- und Tageschart mit RSI/MACD als weitere Bilder in "2 · Chart" (Kontext, kein Ausloeser)
                         zusatzbilder=lambda r: _IC.bilder(_NL.DATEN_VORGABE, r["symbol"], r.get("bitpanda") or r["symbol"],
                                                           r.get("eur_je_usd"), praefix="regel0"))
        if any(z.values()):
            logger.info("REGEL0-Mails: %d Signal, %d Korrektur, %d Erinnerung, %d Erinnerung entfallen (keine offene Position), "
                        "%d nicht zugestellt, %d gesperrt (Zuordnung), %d Einstiegsmails ausgeschaltet (E-328)",
                        z["signal"], z["korrektur"], z["erinnerung"], z["entfallen"], z["fehlgeschlagen"], z["gesperrt"], z.get("pausiert", 0))
        if z["fehlgeschlagen"]:
            logger.error("REGEL0-Mails: %d nicht zugestellt - naechster Versuch in einer Stunde", z["fehlgeschlagen"])
    except Exception as exc:                                 # noqa: BLE001
        logger.exception("REGEL0-Mails: fehlgeschlagen")
        _notify_job_failure("regel0_mails", "%s: %s" % (type(exc).__name__, exc))


REGEL0_RECHNUNG_ZEITGRENZE_S = 50 * 60   # erster Lauf mit Monatstraining am NB rund 25 min; danach rund 7 min
REGEL0_PROJEKT = __import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__)))


def _regel0_rechnung_starten() -> None:
    """S7-2b (02.10.2026): der REGEL0.1-Stundenlauf als EIGENER PROZESS (``python -m agent.regel0_stundenlauf --betrieb``).

    ⚠️ Warum ein eigener Prozess: die Rechnung haelt rund 650 Assets ueber 460 Tage im Speicher - im Prozess der App waere jeder
    Speicherhoechststand und jeder Absturz einer der App. So ist beides nach dem Lauf vorbei.
    Schreibt nur `data/regel0_signale.db` und `data/regel0_modelle/`; nichts geht an die Mail (S7-4). Die Ergebniszeile
    ``REGEL0-ERGEBNIS {...}`` kommt ins Log; ein Fehlschlag oder eine Frische-Meldung geht als Fehlermail raus."""
    import json as _json
    import subprocess
    import sys
    t0 = time.time()
    try:
        p = subprocess.run([sys.executable, "-m", "agent.regel0_stundenlauf", "--betrieb"],
                           cwd=REGEL0_PROJEKT,
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=REGEL0_RECHNUNG_ZEITGRENZE_S)
    except subprocess.TimeoutExpired:
        logger.error("REGEL0-Rechnung: Zeitgrenze %d s ueberschritten - abgebrochen", REGEL0_RECHNUNG_ZEITGRENZE_S)
        _notify_job_failure("regel0_rechnung", "Zeitgrenze %d s ueberschritten" % REGEL0_RECHNUNG_ZEITGRENZE_S)
        return
    except Exception as exc:                                 # noqa: BLE001
        logger.exception("REGEL0-Rechnung: Start fehlgeschlagen")
        _notify_job_failure("regel0_rechnung", "%s: %s" % (type(exc).__name__, exc))
        return
    zeilen = [z for z in (p.stdout or "").splitlines() if z.startswith("REGEL0-")]
    for z in zeilen:
        logger.info("%s", z)
    if p.returncode != 0:
        rest = (p.stderr or "").strip().splitlines()[-5:]
        logger.error("REGEL0-Rechnung: Rueckgabe %d nach %.0f s - %s", p.returncode, time.time() - t0, " | ".join(rest))
        _notify_job_failure("regel0_rechnung", "Rueckgabe %d: %s" % (p.returncode, " | ".join(rest)[-500:]))
        return
    try:
        erg = _json.loads(zeilen[-1].split(" ", 1)[1]) if zeilen and zeilen[-1].startswith("REGEL0-ERGEBNIS") else {}
    except ValueError:
        erg = {}
    if erg.get("meldung"):
        logger.warning("REGEL0-Rechnung: %s", erg["meldung"])
        art = regel0_meldung_art(erg)
        if art == "nachgeholt":
            _notify_job_failure("regel0_nachgeholt", _regel0_nachgeholt_text(erg),
                                betreff="TradingInfoTool: REGEL0 nachgeholt (%d Std.) - Rechnung erfolgreich" % len(erg.get("nachgeholt") or []))
        else:
            _notify_job_failure("regel0_rechnung", erg["meldung"])


def regel0_meldung_art(erg: dict) -> str:
    """P11d (17.10.2026, Plan_Hebel 13h): 'nachgeholt' = die Rechnung lief und hat nach einer Unterbrechung verpasste Stunden
    nachgerechnet, sonst nichts - KEIN Fehler. 'fehler' = Datenbasis veraltet oder eine Stunde NICHT nachholbar (oder beides).
    Ohne die neuen Felder (aelterer Stundenlauf) aus dem Text: nur 'nachgeholt: ...' ohne 'NICHT nachholbar' und ohne 'veraltet'."""
    m = erg.get("meldung") or ""
    if not m:
        return "keine"
    if "veraltet_gemeldet" in erg:
        # G14 L4 (E-167): ein Lesefehler der Hebel-Schalter ist immer ein Fehler, auch neben 'nachgeholt'
        nur = (bool(erg.get("nachgeholt")) and not erg.get("veraltet_gemeldet") and not erg.get("nachholen_ausgelassen")
               and not erg.get("schalter_fehler"))
    else:
        nur = m.startswith("nachgeholt:") and "NICHT nachholbar" not in m and "veraltet" not in m
    return "nachgeholt" if nur else "fehler"


def _regel0_nachgeholt_text(erg: dict) -> str:
    st = erg.get("nachgeholt") or []
    return ("Kein Fehler: Die REGEL0-Rechnung der Stunde %s (UTC) ist gelaufen und hat nach einer Unterbrechung %d Stunde(n) nachgerechnet:\n  %s\n"
            "Signale in diesen Stunden: %d (stehen in der Ablage; der Mail-Lauf entscheidet wie immer, ob eine Signalmail noch "
            "rechtzeitig ist).\n\nDie Unterbrechung selbst meldet die Stillstandsmail (K-ALARM-2). Keine Handlung nötig."
            % (erg.get("jetzt") or "?", len(st), ", ".join(st) or "-", int(erg.get("nachgeholt_signale") or 0)))


def externe_reihen_job(conn_factory) -> None:
    """Die Fremdquellen der Rolle G auffrischen (2026-08-16, Schritt 3).

    WARUM ES DIESEN JOB GIBT. `zweite_meinung.rolle_g` oeffnet die Datenbank
    mit `mode=ro` - sie kann nicht schreiben. Ohne einen Job haenge jedes
    Urteil unmittelbar am Netz: faellt CoinMetrics oder die CFTC aus, faellt
    der Fakt aus, und ein Signal ohne Gegenpruefung sieht aus wie eines, das
    sie bestanden hat ("fail-soft ist fail-silent").

    Dieselbe Arbeitsteilung wie beim Terminmarkt: `terminmarkt_job` schreibt
    `open_interest_snapshot` (seit 14.09., vorher `hebel_screening`),
    `positionierung` liest nur.

    JEDE QUELLE EINZELN GEFANGEN. Faellt die CFTC aus, soll der Boersenfluss
    trotzdem aktuell werden - dasselbe Muster wie in `run_makro_analog_update`.

    ZAEHLT NICHT ALS FEHLSCHLAG, wenn eine Reihe leer bleibt: die CFTC
    veroeffentlicht freitags, an sechs von sieben Tagen aendert sich nichts.
    Gemeldet wird nur, was gar nicht erreichbar war."""
    conn = conn_factory()
    geschrieben = 0
    # ⚠️ HIER, NICHT IN `_aktien_reihen`. Mein erster Entwurf benutzte
    # `heute` im Deribit-Block, wo es nicht definiert ist - ein
    # NameError, den der breite Fang als "nicht auffrischbar"
    # verschluckt haette. `finde_freie_namen.py` hat ihn gefangen,
    # bevor er lief; genau dafuer gibt es das Werkzeug (viermal in
    # zwei Tagen, zuletzt `assetklasse` mit zwei Vormittagen).
    heute = datetime.now(timezone.utc).date().isoformat()
    try:
        from agent.rohstoff.pipeline import SYMBOL_ZU_COT_ROHSTOFF
        from api.cftc_cot import get_cot_long_anteil_history
        from api.onchain import get_btc_exchange_flow_history
        from database import db as DB

        # ⚠️⚠️ DIE UMLAUFMENGE FUER TURNOVER (14.09.2026, Befund
        # 2.453-turnover). Seit Schritt 49B teilt der Betrieb das Binance-
        # Stueckvolumen durch `SplyCur`. Gelesen wurde es aus der Messdatei,
        # die am Notebook nur eine Symbolliste ist - turnover waere dort fuer
        # alle Werte ausgefallen, und ohne diesen Abruf nach 21 Tagen auch am
        # Desktop. Welche Symbole: die MESSBASIS von turnover (am Notebook
        # genau diese Symbolliste). Ein Abruf, 30 Tage Rueckgriff - so holt
        # der naechste Lauf eine Betriebspause von Wochen wieder auf.
        # ⚠️ VOR dem 800-Tage-Boersenfluss (Gegenpruefung 14.09.): beim Start
        # laeuft die Frischepruefung 5 Sekunden spaeter an - der schnelle
        # Abruf (unter einer Sekunde) soll dann schon geschrieben haben.
        try:
            from agent import marktrang as _MR
            from api.onchain import get_splycur_history

            # ⚠⚠ SEIT 22.09. `splycur_symbole()` STATT
            # `messbasis("turnover")` (P1). Die Messbasis zeigt jetzt auf
            # den freien Umlauf (375 Symbole); dieser Job holt aber bei
            # Coin Metrics, und das fuehrt die meisten davon nicht. Er
            # pflegt die SplyCur-Reihe - den Rueckweg.
            _symbole = sorted(_MR.splycur_symbole())
            if not _symbole:
                logger.warning("Umlaufmenge: Messbasis turnover leer - "
                               "nichts abzufragen")
            else:
                _reihen = get_splycur_history(_symbole, tage=30)
                for _sym, _punkte in _reihen.items():
                    geschrieben += DB.schreibe_externe_reihe(
                        conn, _MR.SPLYCUR_QUELLE, _sym, _punkte)
                _ohne = [x for x in _symbole if x not in _reihen]
                logger.info("Umlaufmenge: %d von %d Symbolen geholt; ohne "
                            "Reihe: %s", len(_reihen), len(_symbole),
                            ", ".join(_ohne) or "keines")
        except Exception as exc:                             # noqa: BLE001
            logger.warning("Umlaufmenge nicht auffrischbar: %s", exc)

        # ⚠️⚠️ DER ZWEITE NENNER: DER FREIE UMLAUF (22.09.2026, S4/T7).
        #
        # `data/umlaufmenge_cg.db` steht in `.gitignore` - ein Pull bringt
        # sie NICHT ans Notebook. Fuer den BETRIEB braucht es dort aber
        # ohnehin nur den HEUTIGEN Wert je Symbol, nicht die Historie:
        # `turnover_werte` rechnet Volumen(heute) / Menge(heute).
        #
        # Dieser Job holt genau das - gemessen 0,8 Minuten und 4 Abrufe
        # fuer 373 Symbole (BULK 250). Die 71 Minuten des Vollabrufs
        # gelten nur fuer die Historie, und die wird am DESKTOP gebraucht.
        #
        # ⚠️ Er laeuft AUCH, solange `umschlag_frei` nicht live ist -
        # damit die Reihe schon steht, wenn umgeschaltet wird. Vier
        # Abrufe am Tag sind kein Kontingentthema.
        #
        # ⚠️⚠️ OHNE DIE SYMBOL-ZUORDNUNG (`abruf_symbol`) findet er
        # nichts und sagt das. Am Notebook entsteht sie nicht von selbst -
        # die Datei kommt per USB (Nutzerentscheidung 22.09.). Ein
        # stilles Nichts waere hier das Schlimmste.
        try:
            import os as _os      # ⚠️ lokal - `finde_freie_namen` sonst rot
            import hole_umlaufmenge_cg as _HU
            _ziel = _MR.FREEFLOAT_DATEI
            if not _os.path.exists(_ziel):
                logger.warning(
                    "Freier Umlauf: %s fehlt - der Tagesjob kann nichts "
                    "fortschreiben. Die Datei kommt per USB vom Desktop "
                    "(Umbaukonzept T7)", _ziel)
            else:
                _HU.taeglich(_ziel)
                # E-212 P-b (01.12.2026): Umlauf-VERLAUF aus -> nur Tageswert (CoinGecko § 6.1); Zusatz-Coins und Verwaesserung entfallen,
                # die NB-Betriebskopie wird gekuerzt (nur mit Marke _nur_betrieb), verw_universum geleert (nur am Betriebsgeraet)
                import agent.umlauf_cache as _UC
                if not _UC.verlauf_an():
                    try:
                        _k = _UC.kuerze(_ziel)
                        _a = _UC.kuerze_ablage(_os.path.dirname(_os.path.abspath(_ziel)))
                        if _k is None:                       # Gegenpruefung 01.12.: Betriebsgeraet ohne Marke = waechst still weiter
                            from api.bitpanda_kurse import ist_betriebsgeraet as _ibg
                            if _ibg(_os.path.dirname(_os.path.abspath(_ziel))):
                                logger.warning("Umlauf (E-212): %s traegt am Betriebsgeraet KEINE Marke _nur_betrieb - nicht gekuerzt, "
                                               "der Verlauf waechst weiter. Datei pruefen (baue_nb_umlaufmenge.py)", _ziel)
                                _melde_kuerzen("Umlauf umlaufmenge_cg.db (E-212)",
                                               "%s traegt am Betriebsgeraet keine Marke _nur_betrieb - nicht gekuerzt" % _ziel)
                        logger.info("Umlauf nur Tageswert (E-212): %s · Verwaesserungsablage %s",
                                    ("geloescht %d Werte, %d Zusatz, bleiben %d" % (_k["umlauf"], _k["zusatz"], _k["bleiben"]))
                                    if _k is not None else "nicht gekuerzt (keine Betriebskopie)",
                                    ("%d Zeilen geleert" % _a) if _a is not None else "unberuehrt")
                    except Exception as exc:                 # noqa: BLE001
                        logger.warning("Umlauf kuerzen (E-212) fehlgeschlagen: %s", exc)
                        _melde_kuerzen("Umlauf umlaufmenge_cg.db (E-212)", str(exc))
                else:
                    # P22b (15.10.2026): Zusatz-Coins ausserhalb Binance - eigene Tabelle, nur fuer die Verwaesserung (Spot §57)
                    try:
                        import agent.umlauf_zusatz as _UZ
                        import config as _cfg22b
                        _z = _UZ.pflege(_ziel, _cfg22b.get_watchlist())
                        logger.info("Umlauf-Zusatz: %d Kandidaten · Erstabruf %s · Tageswert %d · ohne Wert %d%s", _z["kandidaten"],
                                    ", ".join("%s %s" % (x[0], x[1]) for x in _z["erstabruf"]) or "-", _z["tageswert"], _z["ohne_wert"],
                                    (" · Fehler " + ", ".join(_z["fehler"])) if _z["fehler"] else "")
                    except Exception as exc:                 # noqa: BLE001
                        logger.warning("Umlauf-Zusatz nicht gepflegt: %s", exc)
        except Exception as exc:                             # noqa: BLE001
            logger.warning("Freier Umlauf nicht auffrischbar: %s", exc)

        # O54 (15.10.2026): Makro-Lage K1-K9 lang/kurz wie die Messung §51.7 - Fakt fuer Statusseite und Mails (Schritt7 §23.57)
        try:
            import agent.makro_lage as _ML
            _m = _ML.lauf()
            logger.info("Makro-Lage: lang %s · kurz %s · Stand %s%s", _ML._wort(_m.get("gesamt_lang")), _ML._wort(_m.get("gesamt_kurz")),
                        _m.get("stand"), (" · Fehler " + _m["fehler"]) if _m.get("fehler") else "")
            _gm = _m.get("gesamtmarkt") or {}                   # L-A (24.10.2026, E-137): Lagebild Gesamtmarkt, eigener Fehlerpfad
            logger.info("Lagebild Gesamtmarkt: %s%s", _ML.zeile_gesamtmarkt(_m), (" · Fehler " + _gm["fehler"]) if _gm.get("fehler") else "")
        except Exception as exc:                             # noqa: BLE001
            logger.warning("Makro-Lage nicht berechnet: %s", exc)

        try:
            reihe = get_btc_exchange_flow_history(tage=800)
            geschrieben += DB.schreibe_externe_reihe(
                conn, "coinmetrics", "btc_netto_boersenfluss", reihe)
        except Exception as exc:                             # noqa: BLE001
            logger.info("Boersenfluesse nicht auffrischbar: %s", exc)

        # DAS STABLECOIN-ANGEBOT (17.08.2026) - heute OHNE Wirkung, und
        # genau deshalb jetzt.
        #
        # `get_stablecoin_supply()` liefert nur den Momentanwert; DefiLlama
        # hat keinen Historienendpunkt, den wir kostenlos lesen koennten.
        # Ohne Historie kein Perzentil, ohne Perzentil kein Satz (R-T5) -
        # deshalb entsteht heute KEINE Aussage daraus.
        #
        # WARUM SIE TROTZDEM AB HEUTE LAEUFT: die Reihe muss irgendwann
        # anfangen zu wachsen, und jeder Tag Verzoegerung ist ein Tag
        # spaeter, an dem sie brauchbar wird. Bei taeglichem Takt ist ein
        # 90-Tage-Perzentil in drei Monaten da. Kostet einen Abruf.
        #
        # WOFUER: das Gesamtangebot aller Stablecoins ist das
        # "Trockenpulver" - Kapital, das im Kryptomarkt liegt, aber nicht
        # investiert ist. Es ist WEDER aus einer Kursreihe abgeleitet NOCH
        # eine Positionierung am Terminmarkt, also eine dritte
        # Informationsart fuer Krypto.
        try:
            from api.onchain import get_stablecoin_supply

            s = get_stablecoin_supply()
            geschrieben += DB.schreibe_externe_reihe(
                conn, "defillama", "stablecoin_angebot_usd",
                [(s.date, float(s.total_usd))])
        except Exception as exc:                             # noqa: BLE001
            logger.info("Stablecoin-Angebot nicht auffrischbar: %s", exc)

        # DER OPTIONSMARKT (17.08.2026) - wie das Stablecoin-Angebot:
        # heute ohne Satz, ab dem ersten Perzentil mit.
        #
        # WAS IHN BESONDERS MACHT: DVOL ist die IMPLIZITE Volatilitaet -
        # was der Markt fuer die naechsten Wochen ERWARTET, nicht was war.
        # Als einzige unserer Quellen ist er vorausschauend und
        # marktgepreist. Der Skew sagt dazu, ob Absicherung nach unten
        # teurer ist als Spekulation nach oben.
        #
        # ⚠️ NUR BTC UND ETH. Live geprueft: SOL liefert nichts, und das
        # gilt fuer die uebrigen 41 Kryptowerte genauso - Deribit fuehrt
        # nur fuer diese beiden einen liquiden Optionsmarkt.
        try:
            from api.deribit import (get_options_skew,
                                     get_volatility_index)

            for waehrung in ("BTC", "ETH"):
                dvol = get_volatility_index(waehrung)
                if dvol is not None:
                    geschrieben += DB.schreibe_externe_reihe(
                        conn, "deribit", f"{waehrung}_dvol",
                        [(heute, float(dvol))])
                skew = get_options_skew(waehrung) or {}
                if skew.get("skew_prozentpunkte") is not None:
                    geschrieben += DB.schreibe_externe_reihe(
                        conn, "deribit", f"{waehrung}_skew",
                        [(heute, float(skew["skew_prozentpunkte"]))])
        except Exception as exc:                             # noqa: BLE001
            logger.info("Optionsmarkt nicht auffrischbar: %s", exc)

        # `set()` - vier Symbole, aber je Rohstoff nur ein Bericht. Ohne das
        # waeren es vier identische Abrufe, sobald zwei ETCs denselben
        # Basiswert haetten.
        for stoff in sorted(set(SYMBOL_ZU_COT_ROHSTOFF.values())):
            try:
                geschrieben += DB.schreibe_externe_reihe(
                    conn, "cftc_cot", stoff,
                    get_cot_long_anteil_history(stoff))
            except Exception as exc:                         # noqa: BLE001
                logger.info("COT %s nicht auffrischbar: %s", stoff, exc)

        # DIE HINTERLEGTE METALLMENGE (17.08.2026). Rohstoffe hatten in
        # Rolle G genau EINE Quelle (COT) - G1 verlangt zwei.
        #
        # WARUM DIE STUECKZAHL UND NICHT DAS FONDSVOLUMEN: das Volumen ist
        # Stueck x Preis und damit eine Kursgroesse. Die STUECKZAHL eines
        # physisch hinterlegten ETF aendert sich nur, wenn Metall
        # tatsaechlich ein- oder ausgelagert wird - eine echte
        # Nachfragegroesse, unabhaengig vom Preis. Derselbe Gedanke wie
        # beim Krypto-Umschlag.
        #
        # ⚠️ KUPFER FEHLT. Live geprueft: CPER liefert keine
        # `sharesOutstanding`. Drei von vier ist trotzdem deutlich mehr
        # als EIA, das nur Erdgas deckt und einen Schluessel braucht.
        # ⚠️⚠️ SCHALTER (E-204, 29.11.2026, R-R15) - in `_etf_bestaende`.
        geschrieben += _etf_bestaende(conn, heute)

        geschrieben += _aktien_reihen(conn)
        # SICH SELBST BUCHEN. Ohne diese Zeile fehlte der Job im
        # `joblaeufe`-Abschnitt des Exports - gebaut, aber unsichtbar.
        # Aufgefallen im ersten Export, der den Abschnitt trug.
        DB.merke_joblauf(conn, "externe_reihen")
        logger.info("Externe Reihen aufgefrischt: %d Punkte geschrieben.",
                    geschrieben)
    except Exception as exc:
        logger.exception("Auffrischen der externen Reihen fehlgeschlagen")
        _notify_job_failure("externe_reihen",
                            f"Externe Reihen fehlgeschlagen: {exc}")
    finally:
        conn.close()


# Wie weit der Tagesjob zurueckgreift. Grosszuegig genug, dass eine
# Betriebspause von Wochen ohne Handgriff wieder aufgeholt wird - und kurz
# genug, dass der taegliche Abruf nicht jedes Mal neun Jahre holt.
LAGEBILD_FENSTER_TAGE = 120


def lagebild_reihen_job(conn_factory, fred_api_key) -> None:
    """Die drei Nicht-Kurs-Fakten der Rolle A taeglich auffrischen
    (17.08.2026).

    DER ANLASS - der unangenehmste Fund dieser Woche.

    Netto-Liquiditaet, Zinskurve und Fear & Greed sind drei von vier
    Aussagen der Rolle A, die NICHT aus einer Kursreihe stammen. Sie kamen
    alle drei aus zwei Skripten, die ein Mensch am 12.08. von Hand
    gestartet hat - und seither aus gar nichts:

        netto_liquiditaet_mrd   letzter Wert 2026-08-05
        rendite_10j_pct         letzter Wert 2026-08-11
        fear_greed_value        letzter Wert 2026-08-12, und alle 3.111
                                Zeilen mit demselben fetched_at

    WARUM DAS NIEMAND SAH. `marktlage.beschreibe_makro` nimmt den
    juengsten Wert <= Ankertag - ohne Altersgrenze. Der Satz faellt also
    nicht aus, wenn die Reihe stehenbleibt; er wird weiter erzeugt, weiter
    an das Modell gegeben, weiter geglaubt - nur immer aelter. Ein
    fehlender Satz faellt auf, ein alter sieht aus wie ein frischer.

    ⚠️ NEUE WERTE GEWINNEN, ANDERS ALS BEIM NACHLADEN. Das Nachladeskript
    benutzt `COALESCE(bestand, neu)` - es darf einen live geschriebenen
    Wert nicht mit Historie ueberschreiben. Hier ist es umgekehrt:
    `COALESCE(neu, bestand)`. Die Fed revidiert WALCL nachtraeglich, und
    ein frisch geholter Wert ist die Korrektur, nicht der Fehler -
    dieselbe Ueberlegung wie beim UPSERT in `schreibe_externe_reihe`.

    NUR EIN KURZES FENSTER. 120 Tage statt neun Jahre: der Job laeuft
    taeglich, und ein voller Historienabruf waere jeden Tag dieselbe
    Arbeit fuer dieselben Zahlen. Fuer das Nachladen gibt es das Skript.

    JEDE QUELLE EINZELN GEFANGEN - wie im `externe_reihen_job`. Faellt
    FRED aus, soll die Stimmung trotzdem aktuell werden.

    AM ENDE DIE FRISCHEPRUEFUNG. Sie prueft nicht nur, was dieser Job
    schreibt, sondern ALLE zwoelf Quellen aus `agent/datenfrische.py` -
    und loggt jede veraltete als Warnung. Ein Job, der nur sich selbst
    prueft, findet genau die Luecke nicht, die es diesmal war."""
    from datetime import timedelta

    conn = conn_factory()
    geschrieben = 0
    fenster = (datetime.now(timezone.utc).date()
               - timedelta(days=LAGEBILD_FENSTER_TAGE)).isoformat()
    jetzt = datetime.now(timezone.utc).isoformat(timespec="seconds")
    try:
        from database import db as DB

        # NETTO-LIQUIDITAET UND ZINSKURVE. Beide Abrufe stehen im
        # Nachladeskript und werden von dort benutzt statt kopiert - zwei
        # Kopien waeren zwei Stellen, an denen die Einheitenumrechnung
        # (Mio. gegen Mrd.) auseinanderlaufen kann.
        liq: dict = {}
        zins: dict = {}
        if fred_api_key:
            try:
                from lade_makro_historie_nach import hole_netto_liquiditaet

                liq = hole_netto_liquiditaet(fred_api_key, fenster)
            except Exception as exc:                         # noqa: BLE001
                logger.info("Netto-Liquiditaet nicht auffrischbar: %s", exc)
        else:
            # LAUT, NICHT LEISE. Ohne Schluessel entsteht keine Liquiditaet -
            # und das ist kein Randfall, sondern der Ausfall einer von vier
            # Aussagen der Rolle A.
            logger.warning("Lagebild-Reihen: FRED_API_KEY fehlt - die "
                           "Netto-Liquiditaet bleibt stehen.")
        # E-205 (29.11.2026): Zinskurve ^TNX/^IRX per Schalter - aus heisst
        # KEIN Abruf, die Liquiditaet (FRED) laeuft weiter.
        import quellen_schalter as _QSz

        if not _QSz.aktiv("yahoo_zinskurve"):
            logger.info("Zinskurve: Quelle aus (quellen_schalter "
                        "yahoo_zinskurve, E-205) - kein Abruf.")
        else:
            try:
                from lade_makro_historie_nach import hole_zinsen

                zins = hole_zinsen(fenster)
            except Exception as exc:                         # noqa: BLE001
                logger.info("Zinskurve nicht auffrischbar: %s", exc)

        if liq or zins:
            zeilen = [(t, liq.get(t), (zins.get(t) or (None, None))[0],
                       (zins.get(t) or (None, None))[1], jetzt)
                      for t in sorted(set(liq) | set(zins))]
            conn.executemany(
                "INSERT INTO macro_snapshot (date, netto_liquiditaet_mrd, "
                "rendite_10j_pct, rendite_kurz_pct, fetched_at) "
                "VALUES (?, ?, ?, ?, ?) ON CONFLICT(date) DO UPDATE SET "
                "netto_liquiditaet_mrd = COALESCE(excluded.netto_liquiditaet_mrd, "
                "macro_snapshot.netto_liquiditaet_mrd), "
                "rendite_10j_pct = COALESCE(excluded.rendite_10j_pct, "
                "macro_snapshot.rendite_10j_pct), "
                "rendite_kurz_pct = COALESCE(excluded.rendite_kurz_pct, "
                "macro_snapshot.rendite_kurz_pct), "
                # DER ABRUFSTEMPEL WANDERT IMMER MIT, auch wenn kein Wert
                # neu ist. Er beantwortet "wann haben wir zuletzt
                # nachgesehen", nicht "wann hat sich etwas geaendert" -
                # und genau diese Frage stellt die Frischepruefung. Ohne
                # die Zeile meldete eine woechentliche Reihe an sechs von
                # sieben Tagen einen Jobausfall.
                "fetched_at = excluded.fetched_at", zeilen)
            conn.commit()
            geschrieben += len(zeilen)

        # FEAR & GREED. Die API gibt mit `limit=0` ihre gesamte Historie
        # her; auf das Fenster wird hier gekuerzt, nicht dort.
        try:
            from lade_fear_greed_nach import hole_alles

            alle = {t: v for t, v in hole_alles().items() if t >= fenster}
            if alle:
                conn.executemany(
                    "INSERT INTO macro_snapshot (date, fear_greed_value, "
                    "fear_greed_label, fetched_at) VALUES (?, ?, ?, ?) "
                    "ON CONFLICT(date) DO UPDATE SET "
                    "fear_greed_value = COALESCE(excluded.fear_greed_value, "
                    "macro_snapshot.fear_greed_value), "
                    "fear_greed_label = COALESCE(excluded.fear_greed_label, "
                    "macro_snapshot.fear_greed_label), "
                    "fetched_at = excluded.fetched_at",
                    [(t, w, k, jetzt) for t, (w, k) in sorted(alle.items())])
                conn.commit()
                geschrieben += len(alle)
        except Exception as exc:                             # noqa: BLE001
            logger.info("Fear & Greed nicht auffrischbar: %s", exc)

        DB.merke_joblauf(conn, "lagebild_reihen")
        logger.info("Lagebild-Reihen aufgefrischt: %d Punkte geschrieben.",
                    geschrieben)
        _melde_datenfrische(conn)
    except Exception as exc:
        logger.exception("Auffrischen der Lagebild-Reihen fehlgeschlagen")
        _notify_job_failure("lagebild_reihen",
                            f"Lagebild-Reihen fehlgeschlagen: {exc}")
    finally:
        conn.close()


def _melde_datenfrische(conn) -> int:
    """Jede veraltete Faktenquelle als Logzeile - und die Zahl zurueck.

    WARUM IM JOB UND NICHT NUR IM EXPORT. Der Export entsteht, wenn ein
    Mensch ihn anstoesst; die Reihen veralten auch dazwischen. Diese
    Pruefung laeuft taeglich, ohne dass jemand daran denkt.

    EIGENER FANG. Faellt die Pruefung aus, darf sie nicht den Job
    mitreissen, der seine Arbeit schon getan hat."""
    try:
        from agent import datenfrische

        zeilen = datenfrische.pruefe(conn)
        schlecht = datenfrische.auffaellig(zeilen)
        if not schlecht:
            logger.info("Datenfrische: alle %d Faktenquellen frisch.",
                        len(zeilen))
            return 0
        for z in schlecht:
            logger.warning(
                "Datenfrische [%s]: %s (Rolle %s, Job %s) - Datenstand %s "
                "(%s Tage), letzter Abruf %s (%s Tage)",
                z["urteil"], z["quelle"], z["rolle"], z["job"],
                z["datenstand"], z["datenalter_tage"],
                str(z["abrufstand"] or "-")[:10], z["abrufalter_tage"])
        # ---- ⚠️⚠️⚠️ HANDLUNGSBEDARF MELDEN, NICHT NUR LOGGEN ----------
        #
        # NUTZERVORGABE 11.09.2026, woertlich: *"bei Totalausfall besteht
        # Handlungsbedarf - wenn eine ganze Datenquelle oder Bereich
        # ausfaellt sollte nach kritischen Meldungen klar sein dass etwas
        # zu tun ist."*
        #
        # Bis hierher schrieb diese Funktion NUR ins Log. Eine Logzeile
        # am Notebook liest niemand - dasselbe Muster, das heute schon
        # zweimal aufgefallen ist (die stille Mailzeile in `marktrang`,
        # die stille Schwelle in `potential`).
        #
        # ⚠️ ESKALIERT WIRD NUR BEI "fehlt" UND "abruf" - und die
        # Begruendung steht im Kopf von `datenfrische`:
        #
        #     "Ein Anbieter, der nichts Neues hat, ist normal.
        #      Ein Job, der nicht laeuft, ist es nie."
        #
        # "daten" heisst: wir fragen, der Anbieter liefert nichts. Das
        # kann eine Feiertagswoche sein. Wer das meldet, meldet bald
        # nichts mehr - die Meldung stumpft ab.
        # ,werte' (15.09.2026, 2.453-kursreihe): die Tabelle lebt, aber
        # einzelne Kursreihen stehen - die S&P-Referenz stand so einen Monat,
        # ohne dass eine Meldung kam. Das ist ein Job- oder Quellenfehler je
        # Wert, kein ruhiger Anbieter - deshalb gemeldet.
        _kritisch = [z for z in schlecht
                     if z.get("urteil") in ("fehlt", "abruf", "werte")]
        if _kritisch:
            # ⚠️⚠️ NACH JOB GRUPPIEREN, NICHT JE QUELLE AUFLISTEN.
            # Erste Fassung schrieb 18 Zeilen - und acht davon hatten
            # DIESELBE Ursache (`externe_reihen` laeuft nicht). Eine
            # Textwand macht keinen Handlungsbedarf klar, sie verdeckt
            # ihn. Dasselbe Prinzip wie `signal_mail.ohne_gewohntes`:
            # zusammenfassen, was gleich ist.
            #
            # Der JOB ist die Handlungseinheit - nicht die Quelle. Wer
            # liest, will wissen, WAS er anfassen muss.
            _je_job: dict = {}
            # ,werte' NICHT in die Job-Zeilen: dort stuende ,seit 0 Tagen
            # erfolgreich abgerufen' - der Abruf laeuft ja, nur einzelne Reihen
            # stehen. Sie bekommen ihren eigenen Block weiter unten.
            for z in _kritisch:
                if z.get("urteil") != "werte":
                    _je_job.setdefault(z["job"], []).append(z)
            _zeilen = []
            for _job, _qs in sorted(_je_job.items(),
                                    key=lambda x: -len(x[1])):
                _aeltest = max(
                    (q["abrufalter_tage"] or 9999) for q in _qs)
                # ⚠️ "seit jeher Tagen" war die erste Fassung - eine Mail,
                # die so schreibt, wirkt auf den Rest genauso sorgfaeltig.
                # Dieselbe Lehre wie in `signal_mail.ohne_gewohntes`.
                _wann = ("seit %d Tagen" % _aeltest if _aeltest < 9999
                         else "noch NIE")
                _zeilen.append(
                    "JOB %s - %d Quelle(n), %s erfolgreich abgerufen:"
                    "\n     %s"
                    % (_job, len(_qs), _wann,
                       ", ".join(q["quelle"] for q in _qs)))
            for z in _kritisch:
                if z.get("urteil") != "werte":
                    continue
                _zeilen.append(
                    "KURSREIHEN - %d Wert(e) ohne frische Kurse "
                    "(Krypto > %d Tage, Wertpapiere und Referenzen > %d "
                    "Handelstage):\n%s"
                    % (len(z["veraltete_werte"]),
                       datenfrische.KURS_GRENZE_KRYPTO_TAGE,
                       datenfrische.KURS_GRENZE_WERTPAPIER_HANDELSTAGE,
                       "\n".join("     %-28s Stand %s (%d %s) - Job %s"
                                 % (v["symbol"], v["stand"], v["alter"],
                                    v["einheit"], v["job"])
                                 for v in z["veraltete_werte"])))
            _mess = [z for z in _kritisch if z.get("rolle") == "M"]
            _was_tun = (
                # ⚠️ "seit ueber zwei Tagen" stimmte nur fuer Jobs - die von
                # Hand geladene Messbasis hat ihre eigene Grenze (21 Tage,
                # Gegenpruefung S-1 am 11.09.).
                "WAS ZU TUN IST: der genannte Job hat nicht erfolgreich "
                "geschrieben (Grenze: zwei Tage bei Jobs, bei der von Hand "
                "geladenen Messbasis 21 Tage). Zuerst nachsehen, "
                "ob er ueberhaupt laeuft (Log nach dem Jobnamen "
                "durchsuchen), dann ob die Quelle erreichbar ist.")
            if _mess:
                # ⚠️ DIE ROLLE M IST EINE ANDERE DRINGLICHKEIT, und das
                # gehoert in die Mail: sie blockiert KEINE Signale.
                _was_tun += (
                    "\n\n⚠️ %d davon tragen die Rolle M (MESSBASIS): "
                    "%s. Sie speisen NICHT die laufende Bewertung - die "
                    "Werte kommen aus Live-Abrufen - sondern die "
                    "Symbolliste, gegen die gerangt wird. Ein Ausfall "
                    "dort blockiert keine Signale, macht aber jede "
                    "NEUMESSUNG und jede Kalibrierung auf altem Stand. "
                    "Diese drei werden von Hand nachgeladen "
                    "(hole_fremdreihen.py, hole_terminmarkt_historie.py) "
                    "- sie haben bis heute keinen Job."
                    % (len(_mess), ", ".join(z["quelle"] for z in _mess)))
            # 1.7: ist der Bitpanda-Schluessel abgelehnt, ist das die Ursache
            # fuer Bestand und Hebelabgleich - nicht ,Job laeuft nicht'.
            if any(z.get("quelle") in ("bestand", "hebel_abgleich") for z in _kritisch):
                try:
                    from agent import schluessel_wache as _SW
                    _ursache = _SW.hinweis_zeile(conn, "bitpanda")
                except Exception:                            # noqa: BLE001
                    _ursache = None
                if _ursache:
                    _was_tun += "\n\n" + _ursache
            _nur_werte = [z for z in _kritisch if z.get("urteil") == "werte"]
            if _nur_werte:
                _was_tun += (
                    "\n\nZU DEN KURSREIHEN: der Abruf laeuft, aber die genannten "
                    "Werte bekommen keine neuen Kurse. Im Log nach dem Symbol "
                    "und dem genannten Job suchen - haeufigste Ursachen: das "
                    "Kuerzel liefert bei yfinance/Kraken nichts mehr "
                    "(Umbenennung, Delisting) oder die Reihe wird von keinem "
                    "Job nachgeladen.")
                if any(v.get("art") == "kursangabe"
                       for z in _nur_werte for v in z["veraltete_werte"]):
                    # 15.09.2026, 2.455-kurs-od7-eingefroren
                    _was_tun += (
                        "\n\nZEILEN MIT ,KURSANGABE': Yahoo meldet fuer dieses "
                        "Kuerzel seit dem genannten Tag keinen Handel - der Preis "
                        "ist EINGEFROREN, auch wenn er jede Viertelstunde abgerufen "
                        "wird. Kapital, Einstandsvergleich und die Hoehe einer "
                        "rekonstruierten Reihe stimmen dann nicht. Abhilfe: in "
                        "config.yaml ein gehandeltes Kuerzel eintragen (bei "
                        "Stuttgart oft die ISIN mit .SG).")
                if any(v.get("art") == "eingefroren"
                       for z in _nur_werte for v in z["veraltete_werte"]):
                    # E-211 (30.11.2026, Gegenpruefung): Gegenstueck ohne Yahoo
                    _was_tun += (
                        "\n\nZEILEN MIT ,BITPANDA-KURS EINGEFROREN': die eigene "
                        "Tageskerze ist an mehr als 5 Werktagen in Folge flach und "
                        "gleich - Bitpanda liefert fuer diesen Wert keinen neuen "
                        "Kurs (Handel ausgesetzt, Delisting, Zuordnung). Tageswert "
                        "und Z-3 rechnen dann mit dem alten Preis. In der Bitpanda-"
                        "App den Wert ansehen.")
            _kopf = ("%d Datenquelle(n) aus %d Job(s) ohne frischen Abruf."
                     % (len(_kritisch) - len(_nur_werte), len(_je_job))
                     if _je_job else "Alle Jobs rufen ab.")
            if _nur_werte:
                _kopf += (" %d Wert(e) ohne frische Kursreihe."
                          % sum(len(z["veraltete_werte"]) for z in _nur_werte))
            _notify_job_failure(
                "datenfrische",
                "%s\n\n%s\n\n%s" % (_kopf, "\n\n".join(_zeilen), _was_tun))
            logger.error("Datenfrische: %d Quelle(n) kritisch - "
                         "Meldung verschickt", len(_kritisch))
        return len(schlecht)
    except Exception:                                        # noqa: BLE001
        logger.exception("Frischepruefung fehlgeschlagen")
        return 0


def kategorie_vorschlaege_job(conn_factory) -> None:
    """#333 KI-Vorschlaege-Job fuer Kategorie-Schwerpunkte (2026-07-24, siehe
    agent/kategorie_vorschlaege.py Modul-Docstring) - taeglich: prueft alle
    Hauptgruppe/Unterkategorie-Schluessel aus config.PRUEF_MECHANISMUS_MAPPING,
    legt bei anhaltendem Signal automatisch neue Thesen an (Fall A) oder hebt
    Aenderungsaufforderungen gegen bestehende Thesen auf 'offen' (Fall B).
    Rein deterministisch, kein LLM-Call (die Synthese, Schicht 2, ist der
    eigene Job `kategorie_synthese_job`).

    ⚠️ O42/P10 (11.10.2026): ruht, solange `thesen_pausiert` in
    Basisinfos/regel0_betrieb.yaml gesetzt ist - kein Abgleich, kein Netzabruf,
    keine neuen Thesen. Je Lauf gelesen, auch beim Start-Nachholen."""
    from agent import regel0_groesse as _G

    if _G.thesen_pausiert():
        logger.info("Thesen pausiert (O42, regel0_betrieb.yaml thesen_pausiert) - Kategorie-Vorschlaege: kein Abgleich, "
                    "keine neuen Thesen.")
        return
    conn = conn_factory()
    try:
        from agent.kategorie_vorschlaege import run_kategorie_vorschlaege_job

        run_kategorie_vorschlaege_job(conn)
        logger.info("Kategorie-Vorschlaege-Job (#333) durchgelaufen.")
    except Exception as exc:
        logger.exception("Kategorie-Vorschlaege-Job (#333) fehlgeschlagen")
        _notify_job_failure("kategorie_vorschlaege", f"Kategorie-Vorschlaege-Job fehlgeschlagen: {exc}")
    finally:
        conn.close()


def kategorie_synthese_job(conn_factory, mistral_client=None, groq_client=None, gemini_client=None) -> None:
    """#333 Schicht 2 (2026-07-25) - kategorienuebergreifender LLM-Synthese-
    Call, siehe agent/kategorie_synthese.py Modul-Docstring. Laeuft 15 Min VOR
    kategorie_vorschlaege_job (06:15 vs. 06:30) - Schicht 1 liest das
    Tagesergebnis fuer die Gleichzeitigkeits-Moderation, das muss deshalb VOR
    Schicht 1 vorliegen (siehe build_scheduler()-Kommentar an der
    Registrierungsstelle fuer die volle Begruendung). P-8: ohne mindestens
    einen gesetzten Client wird der Lauf uebersprungen (kein Fehler) - ebenso,
    wenn alle Provider fehlschlagen (run_kategorie_synthese() gibt dann None
    zurueck, alle Konsumenten (Fall-A/B-Moderation, Screener-Score-Bonus)
    degradieren auf ihr Vor-Schicht-2-Verhalten)."""
    # MISTRAL IST RAUS (14.08.2026). Sein Free-Plan wurde am 07.08.
    # kostenpflichtig; seitdem beantwortet er jeden Aufruf mit
    # "402 Payment Required". Im Log des Nutzers vom 14.08.:
    #
    #     agent.kategorie_synthese: mistral-Call fuer Kategorie-Synthese
    #     fehlgeschlagen: 402 Client Error: Payment Required
    #     ...
    #     Kategorie-Synthese: 19 Kategorien eingeordnet (gemini)
    #
    # Der Rueckfall auf Gemini funktionierte also jedes Mal - der Mistral-Ruf
    # war reine Verzoegerung plus eine Fehlerzeile je Durchlauf. Ein Fehler,
    # der bei JEDEM Lauf auftritt und nichts bedeutet, ist schlimmer als
    # keiner: er trainiert das Auge, Fehlerzeilen zu ueberlesen.
    #
    # DER PARAMETER BLEIBT in der Signatur - der Scheduler uebergibt ihn, und
    # ihn dort zu entfernen waere eine Aenderung an sechs Aufrufstellen fuer
    # nichts. Wer Mistral wieder bezahlt, traegt ihn hier wieder ein.
    # ⚠️ O42/P10 (11.10.2026): ruht mit `thesen_pausiert` - VOR jedem Client und jeder Verbindung, also ohne LLM und Netz.
    from agent import regel0_groesse as _G

    if _G.thesen_pausiert():
        logger.info("Thesen pausiert (O42, regel0_betrieb.yaml thesen_pausiert) - Kategorie-Synthese: kein LLM-Aufruf.")
        return
    llm_clients = [("gemini", gemini_client)]
    if not any(client is not None for _, client in llm_clients):
        logger.info("Kategorie-Synthese: kein LLM-Client konfiguriert, uebersprungen.")
        return
    conn = conn_factory()
    try:
        import json

        from agent.kategorie_synthese import run_kategorie_synthese

        ergebnis = run_kategorie_synthese(conn, llm_clients)
        if ergebnis is not None:
            logger.info("Kategorie-Synthese-Job (#333 Schicht 2) durchgelaufen.")
            _notify_schneller_wechsel(json.loads(ergebnis.kategorie_ergebnisse_json))
    except Exception as exc:
        logger.exception("Kategorie-Synthese-Job (#333 Schicht 2) fehlgeschlagen")
        _notify_job_failure("kategorie_synthese", f"Kategorie-Synthese-Job fehlgeschlagen: {exc}")
    finally:
        conn.close()


def backward_tracking_catchup_if_missed(conn_factory, watchlist_provider) -> None:
    """2026-07-17, Nutzer-Fund: der feste 06:00-Cron holt einen verpassten Termin
    NICHT automatisch nach, wenn die App zu diesem Zeitpunkt gar nicht lief (an
    zwei aufeinanderfolgenden Tagen passiert, 07-15 und 07-16 - zwei Tage lang
    keine einzige Backward-Tracking-Auswertung, obwohl laengst faellig). Beim
    App-Start einmalig geprueft: wurde der heutige Lauf bereits erledigt? Falls
    nicht, sofort synchron nachholen (kein Netzwerk-Call, reine DB-Auswertung,
    siehe backward_tracking_job()-Docstring - unbedenklich, das direkt beim
    Start zu tun). Verhindert gleichzeitig unnoetige Mehrfach-Laeufe bei
    mehreren Neustarts am selben Tag, nachdem der heutige Lauf schon glückte.

    `watchlist_provider` siehe refresh_prices_job()-Docstring (2026-07-23) -
    MUSS der Provider sein, nicht eine bereits aufgeloeste Liste (BUGFIX
    2026-07-25: der Call in build_scheduler() gab hier faelschlich die lokal
    aufgeloeste `watchlist`-Liste weiter, backward_tracking_job() ruft ihren
    zweiten Parameter aber als Funktion auf - Absturz direkt beim App-Start,
    TypeError: 'list' object is not callable)."""
    from scheduler import rollen_job as _RJ_s2
    if _RJ_s2.alte_kette_stillgelegt():                     # W-3 S-2 (E-166): VOR der Meldung "hole sofort nach"
        return
    conn = conn_factory()
    try:
        last_run = db.get_backward_tracking_last_run_date(conn)
    finally:
        conn.close()
    heute = datetime.now().date().isoformat()
    if last_run == heute:
        return
    logger.info(
        "Backward-Tracking: heutiger 06:00-Termin noch nicht erledigt (zuletzt: %s) - hole sofort nach.",
        last_run or "nie",
    )
    backward_tracking_job(conn_factory, watchlist_provider)


def _letzter_faelliger_multi_asset_termin(now: datetime) -> datetime:
    """Ermittelt den letzten Slot aus MULTI_ASSET_BATCH_CRON_HOURS (Mo-Fr,
    9:00/19:00 lokal), der bereits erreicht wurde. Geht noetigenfalls mehrere
    Tage zurueck (Wochenende, laengerer Ausfall). Reine Datumsarithmetik, kein
    Bezug zu APScheduler - siehe multi_asset_batch_catchup_if_missed()."""
    kandidat_tag = now
    for _ in range(10):
        for stunde in (19, 9):
            slot = kandidat_tag.replace(hour=stunde, minute=0, second=0, microsecond=0)
            if slot <= now and slot.weekday() < 5:
                return slot
        kandidat_tag -= timedelta(days=1)
    return now


def multi_asset_batch_catchup_if_missed(
    conn_factory, watchlist_provider, coingecko_client, gemini_client=None, mistral_client=None,
    zai_client=None, openrouter_client=None,
) -> None:
    """2026-07-30, Nutzer-Fund: waehrend intensiver Entwicklungsarbeit startete
    die App an 27./28./29.07. auffaellig oft neu (11/11/4x) - der 2x/Tag-Cron
    von multi_asset_batch_job() (Mo-Fr 9/19 Uhr, siehe MULTI_ASSET_BATCH_CRON_
    HOURS) hat dabei GENAU wie der 06:00-Backward-Tracking-Cron vor diesem Fix
    (siehe backward_tracking_catchup_if_missed() oben) keinen automatischen
    Nachhol-Mechanismus: fiel ein Neustart in eines der beiden schmalen
    Zeitfenster, wurde der Termin fuer den Tag ersatzlos uebersprungen (28.07.
    19:00 komplett ausgefallen; 29.07. 09:00 durch einen Neustart mitten im
    Lauf abgebrochen, PLTR/Aktien nie erreicht) - waehrend die haeufiger
    getakteten Krypto-Jobs (15-Min-Intervall) einen kurzen Ausfall praktisch
    nie bemerken. Betrifft alle 4 ueber diesen Batch abgedeckten Assetklassen
    (Aktien/Rohstoffe/Themen-ETF/Hedge), inkl. der Hedge-Absicherungspositionen
    (DBPK/3QSS).

    Analog zum Backward-Tracking-Fix: beim App-Start einmalig geprueft, ob der
    letzte bereits FAELLIGE Slot (`_letzter_faelliger_multi_asset_termin()`)
    tatsaechlich beendet wurde. Bewusst NICHT einfach next_run_time=jetzt beim
    Job selbst (siehe Kommentar an dessen add_job()-Aufruf: das wuerde bei
    JEDEM Neustart ausserhalb der Handelszeiten feuern) - nur ein GENUIN
    verpasster Slot loest den Nachhol-Lauf aus, kein Neustart innerhalb eines
    bereits erledigten Zeitfensters."""
    from scheduler import rollen_job as _RJ_s2
    if _RJ_s2.alte_kette_stillgelegt():                     # W-3 S-2 (E-166): sonst bei JEDEM Start "hole sofort nach" (seit 14.08.)
        return
    letzter_faelliger_termin = _letzter_faelliger_multi_asset_termin(datetime.now())
    conn = conn_factory()
    try:
        last_run_iso = db.get_multi_asset_batch_last_run_iso(conn)
    finally:
        conn.close()
    if last_run_iso is not None:
        try:
            last_run = datetime.fromisoformat(last_run_iso)
        except ValueError:
            last_run = None
    else:
        last_run = None
    if last_run is not None and last_run >= letzter_faelliger_termin:
        return
    logger.info(
        "Multi-Asset-Batch: faelliger Termin %s noch nicht erledigt (zuletzt: %s) - hole sofort nach.",
        letzter_faelliger_termin.isoformat(timespec="minutes"), last_run_iso or "nie",
    )
    multi_asset_batch_job(
        conn_factory, watchlist_provider, coingecko_client,
        gemini_client=gemini_client, mistral_client=mistral_client, zai_client=zai_client,
        openrouter_client=openrouter_client,
    )


def refresh_bitpanda_holdings_job(api_key, conn_factory) -> bool:
    """Automatischer VOLLER Bestandsabgleich (2026-07-16, ersetzt den bisherigen
    reinen Cash-Sync) - moeglich geworden durch die Staking-Verifikation in
    importer/bitpanda_sync.py::sync_from_bitpanda() (siehe dortigen Modul-
    Docstring): die urspruengliche Vorsicht ("Rueckgang koennte Staking statt
    Verkauf sein, nur der Nutzer kann das unterscheiden") ist jetzt technisch
    aufgeloest, kein interaktiver Dialog mehr noetig fuer den Normalfall.

    Fallback (selten): schlaegt die Staking-Verifikation NUR in diesem einen
    Lauf fehl (z.B. Netzwerkfehler beim Transaktions-Abruf), bleiben etwaige
    Rueckgaenge unangewendet (Bestand bleibt auf dem alten, bekannten Stand -
    kein Datenverlust, nur Staleness) UND werden hier per E-Mail gemeldet
    (wiederverwendet _notify_job_failure()'s Cooldown-Mechanismus, damit ein
    laengerer Ausfall nicht taeglich x-mal eine Mail ausloest) - der Nutzer
    kann dann jederzeit manuell "Bestände von Bitpanda abgleichen" klicken,
    was den bestehenden Bestaetigungsdialog als echten Rueckfallweg zeigt."""
    if not bitpanda_holdings_lock.acquire(blocking=False):
        logger.info("Bitpanda-Bestandsabgleich: bereits in Ausführung - übersprungen")
        return False
    _job_started_at["bitpanda_holdings"] = time.monotonic()
    conn = conn_factory()
    try:
        from api.bitpanda import get_listed_assets
        from importer.bitpanda_bestand import bestandsabgleich

        # ⚠️ SEIT 16.09.2026 UEBER DEN WAEHLER (Schritt 61 Stufe 1.2, E12): neu =
        # Salden je Wallet aus der neuen Schnittstelle, alt = der bisherige
        # Abgleich als Rueckweg (`bitpanda.bestand_quelle: alt`). Der alte
        # Katalog wird nur noch fuer den alten Weg geholt.
        result = bestandsabgleich(conn, api_key, listed_assets_holen=get_listed_assets,
                                  melden=_melde_bitpanda_bestand)
        # ⚠️ F6 (16.09.2026, 2.455-bestand-protokoll): der NEUE Abgleich schreibt
        # sein Protokoll selbst (`bitpanda_bestand._protokoll`). Die Zeile unten
        # gehoert dem ALTEN Weg - sie nannte beim neuen jede Aenderung ,Zuwachs'.
        if not hasattr(result, "meldungen"):
            logger.info(
                "Bitpanda-Bestandsabgleich: %d aktualisiert (%d Zuwächse, %d automatisch "
                "bestätigte Rückgänge, %d Rückgänge weiterhin bestätigungspflichtig, "
                "Staking-Verifikation: %s)",
                result.synced_count, len(result.updated_holdings), len(result.auto_confirmed_decreases),
                len(result.decreased_holdings_needs_confirmation), result.staking_verified,
            )
        if result.decreased_holdings_needs_confirmation:
            symbole = ", ".join(c.symbol for c in result.decreased_holdings_needs_confirmation)
            _notify_job_failure(
                "bitpanda_holdings_decreases_pending",
                f"Staking-Verifikation in diesem Lauf nicht möglich - {len(result.decreased_holdings_needs_confirmation)} "
                f"Rückgang/-gänge bleiben unangewendet, bis manuell bestätigt: {symbole}. "
                "Bitte im Datei-Menü 'Bestände von Bitpanda abgleichen' klicken.",
            )
        _record_job_success_for_backoff("bitpanda_holdings")
        # 1.7 (G2/G4): Entwarnung nach einer Ablehnung, Ablauf-Erinnerung
        _schluessel_nach_abgleich(conn, ok=True, api_key=api_key)
    except Exception as exc:
        logger.exception("Bitpanda-Bestandsabgleich fehlgeschlagen")
        if getattr(exc, "schluessel_abgelehnt", False):
            # 1.7 (G1/G2): eigene Mail mit Handlung statt ,Job fehlgeschlagen'
            _schluessel_nach_abgleich(conn, ok=False)
        else:
            _notify_job_failure("bitpanda_holdings", f"Bitpanda-Bestandsabgleich fehlgeschlagen: {exc}")
        _record_job_failure_for_backoff("bitpanda_holdings")
    finally:
        conn.close()
        bitpanda_holdings_lock.release()
        _job_started_at.pop("bitpanda_holdings", None)
    return True


def _schluessel_nach_abgleich(conn, ok: bool, api_key: str | None = None) -> None:
    """Schritt 61 Stufe 1.7 - fail-soft, der Abgleich geht vor."""
    try:
        import config as config_module
        from agent import schluessel_wache as SW
        if ok:
            SW.wieder_in_ordnung(conn, "bitpanda")
            # E-207 K8: Ablaufdatum des Hauptschluessels von Bitpanda (einmal je Tag) - mit dem
            # Schluessel DIESES Jobs, nicht aus der Umgebung
            SW.bitpanda_ablauf_aktualisieren(conn, api_key)
            SW.pruefe_ablauf(conn, config_module.load_config())
        else:
            SW.abgelehnt(conn, "bitpanda")
    except Exception:                                        # noqa: BLE001
        logger.exception("Schluesselueberwachung fehlgeschlagen")


# Wann eine Bitpanda-Bestandsmeldung zuletzt verschickt wurde, je Schluessel.
_bitpanda_meldung_gesendet: dict[str, float] = {}


def _melde_bitpanda_bestand(meldung) -> bool:
    """E13 (16.09.2026): eine Bestandsmeldung als Mail - mit Name, Wert, Status
    und erforderlicher Aktion (`importer.bitpanda_bestand.Meldung`).

    Eigener Betreff statt ,Job fehlgeschlagen' - eine Position ohne
    Watchlist-Eintrag ist kein Ausfall. Sperrfrist je Meldung
    (`cooldown_stunden`), damit derselbe Sachverhalt nicht jede halbe Stunde
    kommt.

    ⚠️ 05.10.2026 (Nutzer: Concrete-Mail bei jedem Neustart, 03.10. fuenfmal): die Sperre stand nur im Speicher
    und begann bei jedem Neustart neu - die Mail verspricht aber *hoechstens einmal am Tag*. Jetzt steht der
    Versandzeitpunkt in `meta` (``bitpanda_meldung:<schluessel>``) und gilt ueber Neustarts. Ist die Datenbank
    nicht lesbar, gilt die Sperre im Speicher weiter - eine Meldung geht nie verloren, sie kommt hoechstens einmal
    zu oft."""
    import config as config_module
    from api.email_notify import send_notification_email

    email_cfg = (config_module.load_config().get("benachrichtigung", {}) or {}).get("email", {}) or {}
    if not email_cfg.get("aktiv", False) or not email_cfg.get("empfaenger"):
        return False
    if _bitpanda_meldung_gesperrt(meldung):
        return False
    ok = send_notification_email("TradingInfoTool: Bitpanda-Bestand - %s" % meldung.betreff,
                                 meldung.text(), email_cfg["empfaenger"])
    if ok:
        _bitpanda_meldung_vermerken(meldung)
    return bool(ok)


def _bitpanda_meldung_gesperrt(meldung, jetzt: datetime | None = None) -> bool:
    """Laeuft die Sperrfrist dieser Meldung noch? Zuerst die Datenbank (ueber Neustarts), dann der Speicher."""
    jetzt = jetzt or datetime.now(timezone.utc)
    try:
        conn = db.get_connection()
        try:
            wert = db.get_meta_wert(conn, "bitpanda_meldung:%s" % meldung.schluessel)
        finally:
            conn.close()
        if wert:
            return (jetzt - datetime.fromisoformat(wert)).total_seconds() < meldung.cooldown_stunden * 3600
    except Exception:                                        # noqa: BLE001
        logger.info("Bitpanda-Meldung %s: Sperrfrist aus der Datenbank nicht lesbar - Speicher gilt", meldung.schluessel)
    zuletzt = _bitpanda_meldung_gesendet.get(meldung.schluessel)
    return zuletzt is not None and time.monotonic() - zuletzt < meldung.cooldown_stunden * 3600


def _bitpanda_meldung_vermerken(meldung, jetzt: datetime | None = None) -> None:
    _bitpanda_meldung_gesendet[meldung.schluessel] = time.monotonic()
    try:
        conn = db.get_connection()
        try:
            db.set_meta_wert(conn, "bitpanda_meldung:%s" % meldung.schluessel, (jetzt or datetime.now(timezone.utc)).isoformat())
        finally:
            conn.close()
    except Exception:                                        # noqa: BLE001
        logger.info("Bitpanda-Meldung %s: Versand nicht in der Datenbank vermerkt - Speicher gilt", meldung.schluessel)


def get_lock_status() -> dict[str, dict]:
    """Fuer die Remote-Steuer-Seite (remote/status.py) - liest den aktuellen
    Sperr-/Laufzeit-Status der ueberwachten Jobs, ohne selbst einen Lock zu
    beanspruchen. running_since_seconds ist None, wenn der Job nicht laeuft."""
    now = time.monotonic()
    status = {}
    for name, lock in _JOB_LOCKS.items():
        locked = lock.locked()
        started = _job_started_at.get(name)
        running_since_seconds = (now - started) if (locked and started is not None) else None
        status[name] = {"locked": locked, "running_since_seconds": running_since_seconds}
    return status


def force_release_lock(job_name: str) -> bool:
    """Not-Reset (remote/server.py::POST /api/reset-lock) - gibt einen haengen
    gebliebenen Lock zwangsweise frei, damit ein neuer Versuch moeglich ist.
    WICHTIG: das setzt NUR den Lock zurueck - ein urspruenglich haengender
    Hintergrund-Thread laeuft dabei ggf. als Daemon-Thread weiter (Python kann
    Threads nicht erzwungen beenden), das ist reine Not-Funktion, keine echte
    Prozess-Kontrolle. Rueckgabe False, falls der Job unbekannt ist oder gar
    nicht lief (nichts zu tun)."""
    lock = _JOB_LOCKS.get(job_name)
    if lock is None:
        return False
    if not lock.locked():
        return False
    try:
        lock.release()
    except RuntimeError:
        return False
    _job_started_at.pop(job_name, None)
    logger.warning("Lock fuer Job '%s' manuell zurueckgesetzt (Not-Reset ueber Remote-Steuer-Seite)", job_name)
    return True


# E-Mail-Benachrichtigung bei Job-Ausfall (U-8, 2026-07-12) - Cooldown-Speicher
# pro Job-ID, geteilt zwischen BEIDEN Fehlerquellen unten (den eigenen
# except-Bloecken der *_job()-Funktionen UND dem globalen Listener), damit ein
# Job sich insgesamt hoechstens 1x pro Cooldown-Fenster meldet, egal ueber
# welchen der beiden Wege der Fehler bekannt wurde.
_last_failure_email_sent: dict[str, float] = {}


def _notify_job_failure(job_id: str, fehler_text: str, betreff: str | None = None,
                        sperrfrist_minuten: int | None = None) -> bool:
    """E-Mail-Benachrichtigung bei Job-Fehlschlag, mit Cooldown (U-8, 2026-07-12).

    WICHTIGER FUND beim Bauen: der globale EVENT_JOB_ERROR-Listener (siehe
    _log_job_event() unten) feuert NUR bei unbehandelten Bugs im Job-Wrapper
    selbst - der weitaus haeufigere Realfall (z.B. Groq/CoinGecko/Bitpanda
    mehrere Stunden nicht erreichbar) wird von jedem *_job() bereits INTERN
    abgefangen (eigener try/except, siehe oben) und erreicht den Listener nie.
    Deshalb wird diese Funktion von BEIDEN Stellen aus aufgerufen - vom
    Listener UND direkt aus den bestehenden except-Bloecken der Jobs selbst.

    Cooldown (config.yaml benachrichtigung.email.job_ausfall_cooldown_minuten)
    verhindert Postfach-Spam bei einem mehrstuendigen/-taegigen Ausfall - ein
    Job meldet sich pro Fenster hoechstens einmal."""
    import config as config_module
    from api.email_notify import send_notification_email

    config_dict = config_module.load_config()
    email_cfg = config_dict.get("benachrichtigung", {}).get("email", {})
    if not email_cfg.get("aktiv", False):
        return False
    empfaenger = email_cfg.get("empfaenger")
    if not empfaenger:
        return False

    # E-215 (03.12.2026): eigene Sperrfrist je Aufrufer moeglich (Kuerzen: 24 h); -> True nur, wenn wirklich versendet
    cooldown_minuten = sperrfrist_minuten or email_cfg.get("job_ausfall_cooldown_minuten", 60)
    last_sent = _last_failure_email_sent.get(job_id)
    # Bugfix (2026-07-12, bei der Verifikation gefunden): time.monotonic() zaehlt
    # unter Windows ab Systemstart - ein 0.0-Default fuer "noch nie gesendet"
    # wuerde einen allerersten Job-Fehlschlag in der ersten Stunde nach einem
    # Neustart faelschlich als "kuerzlich gesendet" werten und die Mail
    # unterdruecken. None statt 0.0 als Default macht "noch nie gesendet"
    # explizit und umgeht den Cooldown-Check in diesem Fall komplett.
    if last_sent is not None and time.monotonic() - last_sent < cooldown_minuten * 60:
        return False

    if send_notification_email(
        betreff or f"TradingInfoTool: Job '{job_id}' fehlgeschlagen",       # P11d: eigener Betreff, wenn es kein Fehler ist
        f"{fehler_text}\n\nWeitere Meldungen für denselben Job werden für "
        f"{cooldown_minuten} Minuten unterdrückt (Spam-Schutz).",
        empfaenger,
    ):
        _last_failure_email_sent[job_id] = time.monotonic()
        return True
    return False


KUERZEN_MELDUNG_SPERRFRIST_MINUTEN = 24 * 60     # Gegenpruefung 03.12.: der Kursjob laeuft alle 15 min - sonst stuendlich eine Mail


def _melde_kuerzen(was: str, fehler: str) -> None:
    """G23 (03.12.2026, E-215, Nutzer: *"a) Fehlermail mit Handlung"*): ein Fehlschlag beim Kuerzen fremder Daten (CoinGecko-/
    Yahoo-Speicherverbot) stand bis hier nur im Log. Jetzt ueber den Fehlermail-Weg (Sperrfrist je Art), mit Handlung."""
    try:
        _notify_job_failure("kuerzen:" + was, "Kuerzen %s fehlgeschlagen: %s\n\nHandlung: Log und naechsten NB-Export pruefen - "
                            "solange es scheitert, waechst der fremde Datenbestand weiter (CoinGecko § 6.2)." % (was, fehler),
                            betreff="TradingInfoTool: Kuerzen %s fehlgeschlagen - pruefen" % was,
                            sperrfrist_minuten=KUERZEN_MELDUNG_SPERRFRIST_MINUTEN)
    except Exception:                                                # noqa: BLE001
        logger.exception("Meldung 'Kuerzen fehlgeschlagen' nicht versendet")


def _record_job_failure_for_backoff(job_id: str) -> None:
    """Job-Ausfall-Backoff (2026-07-12): verdoppelt bei WIEDERHOLTEN Fehlschlägen
    desselben Jobs das Intervall bis zum nächsten Versuch (gedeckelt auf
    _BACKOFF_MAX_MINUTES), statt stur im Normal-Takt (z. B. alle 15 Min) weiter
    gegen eine erkennbar nicht erreichbare API zu laufen. Bewusst erst AB dem
    zweiten Fehlschlag in Folge aktiv (2^0 = Normal-Takt beim ersten Fehlschlag) -
    eine einzelne fehlgeschlagene Anfrage soll nicht gleich als Dauerausfall
    gewertet werden, das waere bei einem kurzen Netzwerk-Hänger unnötig träge.

    Nur für die in _BACKOFF_BASE_INTERVAL_MINUTES gelisteten Jobs aktiv - für
    alle anderen (job_id nicht im Dict, z. B. Historie/OHLC/Marktscan) ein reines
    No-Op."""
    base_minutes = _BACKOFF_BASE_INTERVAL_MINUTES.get(job_id)
    if base_minutes is None or _scheduler_ref is None:
        return
    _consecutive_failures[job_id] = _consecutive_failures.get(job_id, 0) + 1
    failures = _consecutive_failures[job_id]
    delay_minutes = min(base_minutes * (2 ** (failures - 1)), _BACKOFF_MAX_MINUTES)
    if delay_minutes <= base_minutes:
        return
    try:
        _scheduler_ref.modify_job(job_id, next_run_time=datetime.now() + timedelta(minutes=delay_minutes))
        logger.warning(
            "Job '%s': %d Fehlschläge in Folge - nächster Versuch erst in %d Min (Backoff)",
            job_id, failures, delay_minutes,
        )
    except Exception:
        logger.exception("Backoff für Job '%s' konnte nicht angewendet werden", job_id)


def _record_job_success_for_backoff(job_id: str) -> None:
    """Gegenstück zu _record_job_failure_for_backoff() - setzt den Fehlschlag-Zähler
    zurück, sobald ein Job wieder erfolgreich läuft. Kein manueller Reset des
    nächsten Laufzeitpunkts nötig: APScheduler's IntervalTrigger rechnet den
    nächsten Takt ab dem TATSÄCHLICHEN letzten Lauf weiter, der Normal-Takt stellt
    sich damit von selbst wieder ein, sobald ein Lauf erfolgreich war."""
    if _consecutive_failures.get(job_id):
        logger.info("Job '%s': wieder erfolgreich - Backoff zurückgesetzt", job_id)
    _consecutive_failures[job_id] = 0


# Cash-Veto-Warnmail (2026-07-18, Detailanalyse "Anzeige/Info bei Cash-Block") -
# EIN globaler Zeitstempel statt pro-Symbol/pro-Job wie _last_failure_email_sent,
# da RM-4 (Cash-Reserve-Minimum) ein PORTFOLIOWEITER Zustand ist, kein Zustand
# einzelner Assets - waehrend die Reserve unter dem Minimum liegt, waere
# `cash_veto` bei JEDEM bewerteten Spot-/Aktien-/Rohstoff-/Themen-ETF-Asset
# identisch True. Ohne einen gemeinsamen Cooldown wuerde das Postfach geflutet.
_last_cash_veto_email_sent: float | None = None


def _notify_cash_veto_warning(signal) -> None:
    """WARNUNG-E-Mail, wenn RM-4 (Cash-Reserve-Minimum) einen Kauf blockiert
    (Nutzer-Vorgabe 2026-07-18: "sollte eher als Warnung betrachtet werden, da
    das System beeinträchtigt ist" - bewusst NICHT als gewöhnliche
    Empfehlungs-Mail behandelt, die HALTEN nie versendet). Anders als
    risk_veto/risk_veto_reason (die nur feuern, wenn das Modell eine Regel
    missachtet hat) spiegelt signal.cash_veto den tatsächlichen RM-4-Zustand,
    auch wenn das Modell selbst schon regelkonform HALTEN gesagt hat - genau
    der bisher unsichtbare Fall (siehe risk_gate.py::RiskPreCheckResult.
    cash_veto-Docstring).

    Cooldown wie _notify_job_failure() (config.yaml benachrichtigung.email.
    cash_veto_warnung_cooldown_minuten, Default 360 Min) - siehe Kommentar bei
    _last_cash_veto_email_sent oben, warum ein einzelner globaler statt ein
    pro-Job-Zeitstempel hier richtig ist."""
    global _last_cash_veto_email_sent
    import config as config_module
    from api.email_notify import send_notification_email

    config_dict = config_module.load_config()
    email_cfg = config_dict.get("benachrichtigung", {}).get("email", {})
    if not email_cfg.get("aktiv", False):
        return
    empfaenger = email_cfg.get("empfaenger")
    if not empfaenger:
        return

    cooldown_minuten = email_cfg.get("cash_veto_warnung_cooldown_minuten", 360)
    if (
        _last_cash_veto_email_sent is not None
        and time.monotonic() - _last_cash_veto_email_sent < cooldown_minuten * 60
    ):
        return

    body = (
        f"HALTEN wurde durch Cash-Veto (fehlendes Cash) verursacht ({signal.symbol}).\n\n"
        f"{signal.cash_veto_reason or ''}\n\n"
        "Das System ist aktuell durch eine zu geringe Cash-Reserve beeinträchtigt: "
        "mögliche Kaufgelegenheiten können nicht als Empfehlung ausgesprochen werden, "
        "bis die Reserve wieder über dem RM-4-Minimum liegt (z. B. Cash aufstocken "
        "oder bestehende Positionen reduzieren). Betrifft ALLE Spot-/Aktien-/"
        "Rohstoff-/Themen-ETF-Bewertungen, nicht nur dieses Asset.\n\n"
        f"Weitere Meldungen werden für {cooldown_minuten} Minuten unterdrückt (Spam-Schutz)."
    )
    if send_notification_email(f"TradingInfoTool: WARNUNG - Cash-Veto ({signal.symbol})", body, empfaenger):
        _last_cash_veto_email_sent = time.monotonic()


def _notify_coingecko_quota_warning(anzahl: int, limit: int, schwelle_prozent: int, prozent: float) -> None:
    """WARNUNG-E-Mail bei ueberschrittener CoinGecko-Kontingent-Schwelle
    (2026-07-31, echte CoinGecko-80%-Warnmail ausgeloest, siehe Memory
    project_bug_runde_31_07_notebook_export). Anders als die anderen Warn-
    mails hier bewusst KEIN Zeit-Cooldown (Aufrufer coingecko_quota_check_job
    prueft bereits ueber database.db::has_quota_warnung_been_sent(), ob diese
    Schwelle in diesem Monat schon gemeldet wurde - ein DB-Flag statt eines
    In-Memory-Zeitstempels, der bei jedem Neustart verloren ginge)."""
    import config as config_module
    from api.email_notify import send_notification_email

    config_dict = config_module.load_config()
    email_cfg = config_dict.get("benachrichtigung", {}).get("email", {})
    if not email_cfg.get("aktiv", False):
        return
    empfaenger = email_cfg.get("empfaenger")
    if not empfaenger:
        return

    body = (
        f"CoinGecko-Monats-Kontingent hat {schwelle_prozent}% erreicht "
        f"({anzahl:,} von {limit:,} Calls, {prozent:.1f}%).\n\n"
        "Bei 100% wird das Kontingent laut CoinGecko hart gedeckelt - Preis-/"
        "Historie-/Marktscan-Abrufe wuerden dann fehlschlagen, bis der naechste "
        "Kalendermonat beginnt (oder auf einen bezahlten Plan umgestellt wird).\n\n"
        f"Diese Warnung wird fuer die {schwelle_prozent}%-Schwelle nur einmal "
        "pro Kalendermonat versendet."
    )
    send_notification_email(
        f"TradingInfoTool: CoinGecko-Kontingent {schwelle_prozent}% erreicht", body, empfaenger,
    )


def coingecko_quota_check_job(db_conn_factory) -> None:
    """Prueft periodisch (COINGECKO_QUOTA_CHECK_INTERVAL_MINUTES), ob das
    CoinGecko-Monats-Kontingent eine in config.yaml (coingecko_quota.
    warnschwellen_prozent) definierte Warnschwelle ueberschritten hat
    (2026-07-31, echte CoinGecko-80%-Warnmail ausgeloest). BEWUSST komplett
    von der eigentlichen Zaehlung entkoppelt (siehe api/coingecko.py::
    CoinGeckoClient._track_quota()) - dieser Job liest den Zaehler nur,
    schreibt ihn nie selbst. Ein Fehler hier kann daher NIE einen echten
    CoinGecko-API-Call beeintraechtigen, selbst wenn diese Funktion komplett
    fehlschlaegt."""
    import config as config_module

    config_dict = config_module.load_config()
    cfg = config_dict.get("coingecko_quota", {})
    limit = cfg.get("monatslimit")
    if not limit:
        return
    schwellen = sorted(cfg.get("warnschwellen_prozent", [80, 90]))

    conn = db_conn_factory()
    try:
        monat = db.aktueller_monat_utc()
        anzahl = db.get_api_call_counter(conn, "coingecko", monat)
        prozent = (anzahl / limit) * 100
        for schwelle in schwellen:
            if prozent >= schwelle and not db.has_quota_warnung_been_sent(conn, "coingecko", monat, schwelle):
                db.record_quota_warnung_sent(conn, "coingecko", monat, schwelle)
                _notify_coingecko_quota_warning(anzahl, limit, schwelle, prozent)
    finally:
        conn.close()


# Schnelle-Wechsel-Warnmail (#333 Schicht 2, 2026-07-25) - EIN globaler
# Zeitstempel, gleiches Prinzip wie _last_cash_veto_email_sent: der Job selbst
# laeuft nur 1x/Tag (06:15), der eigentliche Spam-Risiko-Fall ist ein Neustart
# waehrend des Tages (next_run_time=jetzt bootstrappt den Job bei JEDEM
# App-Start sofort erneut, siehe build_scheduler()).
_last_schneller_wechsel_email_sent: float | None = None


def _notify_schneller_wechsel(kategorien: list[dict]) -> None:
    """WARNUNG-E-Mail fuer Kategorien, die #333 Schicht 2 heute als
    'schneller_wechsel' (akuter Regime-Umschwung) eingestuft hat - Nutzer-
    Entscheidung 2026-07-25 ("bei schnellen Wechseln rasch reagieren"), im
    Gegensatz zu 'sanfter_uebergang'/'stabil', die rein passiv im
    Schwerpunkte-Tab sichtbar bleiben (kein E-Mail-Spam bei jedem gewoehnlichen
    Trend)."""
    global _last_schneller_wechsel_email_sent
    import config as config_module
    from api.email_notify import send_notification_email

    schnelle = [k for k in kategorien if k.get("phase_charakter") == "schneller_wechsel"]
    if not schnelle:
        return

    config_dict = config_module.load_config()
    email_cfg = config_dict.get("benachrichtigung", {}).get("email", {})
    if not email_cfg.get("aktiv", False):
        return
    empfaenger = email_cfg.get("empfaenger")
    if not empfaenger:
        return

    cooldown_minuten = email_cfg.get("schneller_wechsel_email_cooldown_minuten", 360)
    if (
        _last_schneller_wechsel_email_sent is not None
        and time.monotonic() - _last_schneller_wechsel_email_sent < cooldown_minuten * 60
    ):
        logger.info(
            "Kategorie-Synthese: %d 'schneller_wechsel'-Kategorie(n) erkannt, E-Mail wegen "
            "Cooldown unterdrueckt (%s).",
            len(schnelle), [k.get("hauptgruppe") for k in schnelle],
        )
        return

    logger.info(
        "Kategorie-Synthese: 'schneller_wechsel' erkannt, sende Warnmail (%s).",
        [k.get("hauptgruppe") for k in schnelle],
    )
    zeilen = []
    for eintrag in schnelle:
        hauptgruppe, unterkategorie = eintrag.get("hauptgruppe"), eintrag.get("unterkategorie")
        kategorie_text = hauptgruppe if not unterkategorie else f"{hauptgruppe}: {unterkategorie}"
        zeilen.append(f"- {kategorie_text}: {eintrag.get('kurzbegruendung', '')}")

    body = (
        f"#333 Schicht 2 hat heute {len(schnelle)} Kategorie(n) als akuten, schnellen Wechsel "
        "eingestuft (siehe Schwerpunkte-Tab, Tages-Synthese):\n\n"
        + "\n".join(zeilen)
        + f"\n\nWeitere Meldungen werden fuer {cooldown_minuten} Minuten unterdrueckt (Spam-Schutz)."
    )
    if send_notification_email("TradingInfoTool: Schneller Kategorie-Wechsel erkannt", body, empfaenger):
        _last_schneller_wechsel_email_sent = time.monotonic()


def terminmarkt_job(kraken_client, conn_factory, watchlist_provider) -> bool:
    """Die Terminmarkt-Daten sammeln - alle 15 Minuten, eigener Job (Schritt 54).

    ⚠️⚠️ WARUM ES IHN GIBT - Befund 2.452. `open_interest_snapshot` war ein
    NEBENPRODUKT des alten Hebel-Screenings. Seit dessen Abschaltung (12.09.)
    schrieb sie niemand, und Rolle BC und Rolle G bekamen eingefrorene Saetze
    als aktuell - bei 13 Werten seit Juli, weil das Screening nur Werte mit
    erlaubter Hebelpruefung abfragte.

    UNABHAENGIG VON `hebel_screening.aktiv` und von `hebel_pruefung_erlaubt`:
    gesammelt wird fuer ALLE Kryptowerte der Kette (Nutzerentscheidung 14.09.).

    KEINE FEHLERMAIL AUS DEM JOB. Ein Ausfall meldet sich ueber die Frische
    (`_pruefe_terminmarkt_frische`, ab 6 Stunden) - im Job der Rollen-Kette,
    damit der Waechter nicht mit dem Bewachten ausfaellt. Eine Mail je
    15-Minuten-Fehler waere das Muster, nach dem niemand mehr hinsieht."""
    if not terminmarkt_lock.acquire(blocking=False):
        logger.info("Terminmarkt-Sammlung: bereits in Ausfuehrung - uebersprungen")
        return False
    _job_started_at["terminmarkt"] = time.monotonic()
    try:
        from agent import terminmarkt_sammlung as TS

        assets = TS.werte_der_kette(watchlist_provider())
        conn = conn_factory()
        try:
            erg = TS.sammle(conn, assets, kraken_client)
        finally:
            conn.close()
        logger.info(
            "Terminmarkt-Sammlung: %d Kryptowerte abgefragt, %d mit Daten; "
            "ohne jede Boerse: %s", erg["werte"], len(erg["mit_daten"]),
            ", ".join(erg["ohne"]) or "keiner")
        return True
    except Exception:                                        # noqa: BLE001
        logger.exception("Terminmarkt-Sammlung fehlgeschlagen")
        return False
    finally:
        _job_started_at.pop("terminmarkt", None)
        terminmarkt_lock.release()


def _pruefe_terminmarkt_frische(conn_factory, watchlist) -> None:
    """Die Frische der Terminmarkt-Daten pruefen und einen Ausfall melden.

    ⚠️ LAEUFT IM JOB DER ROLLEN-KETTE, NICHT IM SAMMELJOB. Ein Waechter im
    selben Job schwiege genau dann, wenn der Job ausfaellt - und die Kette ist
    der Verbraucher der Daten.

    ERSETZT `_pruefe_oi_abdeckung_warnung` (Nutzerentscheidung 14.09., A): die
    alte Regel mailte je Wert nach acht Fehlschlaegen in Folge, und zwar jeden
    Tag neu - mit allen Kryptowerten kaemen taeglich Mails fuer die vier Werte,
    die keine Boerse fuehrt. Grenzen und Wortlaut: `terminmarkt_sammlung`.

    EIGENER FANG: eine fehlgeschlagene Pruefung darf den Umlauf nicht kosten."""
    global _TERMINMARKT_MELDEZUSTAND
    try:
        from agent import terminmarkt_sammlung as TS

        if _TERMINMARKT_MELDEZUSTAND is None:
            _TERMINMARKT_MELDEZUSTAND = TS.Meldezustand()
        symbole = [a.symbol for a in TS.werte_der_kette(watchlist)]
        conn = conn_factory()
        try:
            befund = TS.frische(conn, symbole, app_start=_SCHEDULER_START)
        finally:
            conn.close()
        if befund["gesamt"]:
            logger.error("Terminmarkt-Daten seit %.1f h nicht aktualisiert",
                         befund["gesamt_stunden"] or -1)
        elif befund["einzeln"]:
            logger.warning("Terminmarkt-Daten veraltet (>= %d h): %s",
                           int(TS.EINZELWERT_GRENZE_STUNDEN),
                           ", ".join(e["symbol"] for e in befund["einzeln"]))
        vorschlag = TS.meldung(befund, _TERMINMARKT_MELDEZUSTAND)
        if vorschlag is None:
            return
        betreff, text, marke = vorschlag
        if _sende_hinweismail(betreff, text):
            TS.vormerken(_TERMINMARKT_MELDEZUSTAND, marke)
    except Exception:                                        # noqa: BLE001
        logger.exception("Terminmarkt-Frischepruefung fehlgeschlagen")


def _pruefe_hebel_abgleich(conn_factory) -> None:
    """Ist der Hebel-Abgleich mit Bitpanda seit >= 1 Stunde ausgefallen? Dann Mail.

    ⚠️ BEFUND 2.453-hebelpos / ENTSCHEIDUNG 7d. Grenze, Wortlaut und Zaehlung
    ab App-Start: `agent/hebel_abgleich.py`. Nur aufgerufen, wenn ein
    Bitpanda-Schluessel gesetzt ist - ohne ihn laeuft der Abgleich absichtlich
    nicht (P-8), das ist kein Ausfall.

    EIGENER FANG: eine fehlgeschlagene Pruefung darf den Umlauf nicht kosten."""
    global _HEBEL_ABGLEICH_MELDEZUSTAND
    try:
        from agent import hebel_abgleich as HA

        if _HEBEL_ABGLEICH_MELDEZUSTAND is None:
            _HEBEL_ABGLEICH_MELDEZUSTAND = HA.Meldezustand()
        conn = conn_factory()
        try:
            befund = HA.frische(conn, app_start=_SCHEDULER_START)
            try:
                from agent import schluessel_wache as _SW
                _ursache = _SW.hinweis_zeile(conn, "bitpanda")
            except Exception:                                # noqa: BLE001
                _ursache = None
        finally:
            conn.close()
        if befund["veraltet"]:
            logger.error("Hebel-Abgleich mit Bitpanda seit %s nicht erfolgreich "
                         "(offen laut letztem Stand: %s)",
                         HA._stand_text(befund["stand"]),
                         ", ".join(befund["offen"]) or "keine")
        vorschlag = HA.meldung(befund, _HEBEL_ABGLEICH_MELDEZUSTAND,
                               letzter_fehler=_HEBEL_ABGLEICH_FEHLER,
                               ursache=_ursache)
        if vorschlag is None:
            return
        if _sende_hinweismail(*vorschlag):
            HA.vormerken(_HEBEL_ABGLEICH_MELDEZUSTAND)
    except Exception:                                        # noqa: BLE001
        logger.exception("Pruefung des Hebel-Abgleichs fehlgeschlagen")


def _sende_hinweismail(betreff: str, text: str, bilder: list | None = None, html: str | None = None) -> bool:
    """Eine Hinweismail mit EIGENEM Betreff - True nur bei echtem Versand.

    Nicht ueber `_notify_job_failure`: dessen Betreff lautet ,Job X
    fehlgeschlagen', und genau diese Verschleierung hat am 18.08. einen
    Kettenausfall als Screening-Problem aussehen lassen."""
    import config as config_module
    from api.email_notify import send_notification_email

    email_cfg = config_module.load_config().get("benachrichtigung", {}).get("email", {})
    if not email_cfg.get("aktiv", False) or not email_cfg.get("empfaenger"):
        return False
    return bool(send_notification_email(betreff, text, email_cfg["empfaenger"], inline_images=bilder or None, html=html))


def _notify_marktscan_kaufkandidaten(kaufkandidaten: list) -> None:
    """MS-1b (2026-07-12): eine gebündelte E-Mail pro Scan-Lauf über alle neuen
    Kaufkandidaten, wiederverwendet dieselbe Infrastruktur wie _notify_job_failure()
    (api/email_notify.py). Bewusst OHNE Cooldown - anders als ein Job-Fehlschlag ist
    ein wiederholt gemeldeter Kaufkandidat keine Spam-Situation, sondern eine
    weiterhin gültige Kauf-Chance; der Scan selbst läuft ohnehin nur 2x täglich, und
    bereits vom Nutzer entschiedene Kandidaten (verworfen/übernommen) tauchen wegen
    marktscan.py::_duplicate_should_skip() gar nicht erst erneut auf.

    Eigener try/except (P-10): ein Fehler beim E-Mail-Versand darf einen erfolgreich
    abgeschlossenen Marktscan-Lauf nicht nachträglich als 'fehlgeschlagen' erscheinen
    lassen - deshalb hier abgefangen statt den Aufrufer (marktscan_job()) crashen zu
    lassen."""
    if not kaufkandidaten:
        return
    try:
        import config as config_module
        from api.email_notify import send_notification_email

        config_dict = config_module.load_config()
        email_cfg = config_dict.get("benachrichtigung", {}).get("email", {})
        if not email_cfg.get("aktiv", False):
            return
        empfaenger = email_cfg.get("empfaenger")
        if not empfaenger:
            return
        if not config_dict.get("marktscan", {}).get("benachrichtigung_email", False):
            return

        zeilen = []
        for c in kaufkandidaten:
            score_text = f"{c.score_gesamt:.0f}" if c.score_gesamt is not None else "?"
            zeile = f"- {c.symbol} ({c.name}), Score {score_text}, Tier {c.tier}: {c.einstufung_begruendung}"
            if c.groq_kurzbegruendung:
                zeile += f"\n  KI-Kurzbegründung: {c.groq_kurzbegruendung}"
            zeilen.append(zeile)

        body = (
            f"{len(kaufkandidaten)} neue(r) Kaufkandidat(en) beim Marktscan gefunden:\n\n"
            + "\n".join(zeilen)
            + "\n\nDetails im Marktscan-Tab der App."
        )
        send_notification_email(
            f"TradingInfoTool: {len(kaufkandidaten)} neue(r) Marktscan-Kaufkandidat(en)",
            body,
            empfaenger,
        )
    except Exception:
        logger.exception("Marktscan-Kaufkandidaten-E-Mail fehlgeschlagen")


def _notify_marktscan_writeup(candidate, config_dict: dict) -> None:
    """Mail 1 (2026-07-30, siehe hebel_screening_job()::_on_signal_ready() -
    "marktscan:"-Zweig): E-Mail sobald ein Marktscan-Kaufkandidat sein LLM-
    Kurzgutachten (Tier-2-Dispatch im Budget-Allocator) erhalten hat. Feuert fuer
    JEDEN Tier-2-Writeup (keine Potential-Schwelle als Trigger noetig), enthaelt
    aber einen zusaetzlichen Hinweis-Satz, falls der Kandidat das "hohes
    Potential"-Kriterium erfuellt (dieselbe Definition wie budget_allocator.py::
    effektive_sla_marktscan, siehe marktscan.py::ist_hohes_potential_kandidat()).
    Kein Cooldown noetig (ein Writeup pro Kandidat, kein Wiederholungsrisiko)."""
    try:
        from agent.krypto.marktscan import ist_hohes_potential_kandidat
        from api.email_notify import send_notification_email

        email_cfg = config_dict.get("benachrichtigung", {}).get("email", {})
        if not email_cfg.get("aktiv", False):
            return
        empfaenger = email_cfg.get("empfaenger")
        if not empfaenger:
            return
        if not config_dict.get("marktscan", {}).get("benachrichtigung_email", False):
            return

        score_text = f"{candidate.score_gesamt:.0f}" if candidate.score_gesamt is not None else "?"
        body = (
            f"KI-Kurzgutachten fuer Marktscan-Kaufkandidat {candidate.symbol} ({candidate.name}) "
            f"ist da:\n\nScore {score_text}, Tier {candidate.tier}: {candidate.einstufung_begruendung}\n\n"
            f"KI-Kurzbegründung: {candidate.groq_kurzbegruendung or '(keine)'}"
        )
        if ist_hohes_potential_kandidat(candidate, config_dict):
            body += (
                "\n\n⚠ Hohes Potential: frisch entdeckt (noch kein Streak-Malus) und Score "
                "deutlich ueber der Kaufkandidat-Schwelle."
            )
        body += "\n\nDetails im Marktscan-Tab der App."
        send_notification_email(
            f"TradingInfoTool: KI-Kurzgutachten für Marktscan-Kaufkandidat {candidate.symbol}",
            body,
            empfaenger,
        )
    except Exception:
        logger.exception("Marktscan-Tier2-Writeup-E-Mail fehlgeschlagen")


def _notify_marktscan_watchlist_heiss(kandidaten: list) -> None:
    """Mail 2 (2026-07-30, siehe marktscan_job() - Watchlist-"heiss"): analog
    _notify_marktscan_kaufkandidaten(), aber fuer Watchlist-würdig-Kandidaten, die
    innerhalb kurzer Zeit (config.yaml marktscan.erfolgsmessung.watchlist_heiss_
    fenster_stunden) bereits 3x gesichtet wurden - ein staerkeres Signal als eine
    einzelne watchlist_wuerdig-Einstufung. Bewusst OHNE Cooldown (feuert nur
    EINMAL pro Coin, siehe Uebergangs-Guard sichtung_position==3 an der
    Aufrufstelle)."""
    if not kandidaten:
        return
    try:
        import config as config_module
        from api.email_notify import send_notification_email

        config_dict = config_module.load_config()
        email_cfg = config_dict.get("benachrichtigung", {}).get("email", {})
        if not email_cfg.get("aktiv", False):
            return
        empfaenger = email_cfg.get("empfaenger")
        if not empfaenger:
            return
        if not config_dict.get("marktscan", {}).get("benachrichtigung_email", False):
            return

        zeilen = []
        for c in kandidaten:
            score_text = f"{c.score_gesamt:.0f}" if c.score_gesamt is not None else "?"
            zeilen.append(f"- {c.symbol} ({c.name}), Score {score_text}: {c.einstufung_begruendung}")

        body = (
            f"{len(kandidaten)} Watchlist-würdige Kandidat(en) wurden innerhalb kurzer Zeit "
            "bereits 3x gesichtet (\"heiß\"):\n\n"
            + "\n".join(zeilen)
            + "\n\nDetails im Marktscan-Tab der App."
        )
        send_notification_email(
            f"TradingInfoTool: {len(kandidaten)} 'heiße(r)' Marktscan-Watchlist-Kandidat(en)",
            body,
            empfaenger,
        )
    except Exception:
        logger.exception("Marktscan-Watchlist-heiss-E-Mail fehlgeschlagen")


def _notify_marktscan_schnellerfolg(erfolge: list, config_dict: dict) -> None:
    """Mail 3 (2026-07-30, siehe marktscan_backward_tracking_job()): NUR fuer
    Kandidaten, deren Erfolgsmessung ungewoehnlich schnell abgeschlossen wurde
    (tatsaechliche Dauer <= config.yaml marktscan.erfolgsmessung.
    schnellerfolg_anteil_max * geschaetzter Dauer) - siehe agent/krypto/
    marktscan_backward_tracking.py::run_marktscan_backward_tracking() fuer das
    Gate selbst. JEDER Erfolg wird unabhaengig davon vollstaendig in der DB
    erfasst (Abschnitt 1) - nur die E-Mail ist auf die schnellen Faelle
    beschraenkt (Nutzer-bestaetigt: kein Interesse an einer Mail fuer JEDEN
    CRV-Treffer, nur an den "hohes Potential bestaetigt"-Sonderfaellen)."""
    if not erfolge:
        return
    try:
        from api.email_notify import send_notification_email

        email_cfg = config_dict.get("benachrichtigung", {}).get("email", {})
        if not email_cfg.get("aktiv", False):
            return
        empfaenger = email_cfg.get("empfaenger")
        if not empfaenger:
            return
        if not config_dict.get("marktscan", {}).get("benachrichtigung_email", False):
            return

        zeilen = []
        for e in erfolge:
            c = e["candidate"]
            anteil_pct = (e["tatsaechliche_dauer_tage"] / e["geschaetzte_dauer_tage"]) * 100
            zeile = (
                f"- {c.symbol} ({c.name}): {e['outcome_return_pct']:+.1f}% erreicht in "
                f"{e['tatsaechliche_dauer_tage']:.1f} Tagen (geschätzt: {e['geschaetzte_dauer_tage']:.1f} Tage, "
                f"{anteil_pct:.0f}% der Schätzung) - Hinweis auf bestätigtes hohes Potential."
            )
            if c.groq_kurzbegruendung:
                zeile += f"\n  KI-Kurzbegründung: {c.groq_kurzbegruendung}"
            zeilen.append(zeile)

        body = (
            f"{len(erfolge)} Marktscan-Kandidat(en) haben ihr Mindestziel ungewöhnlich schnell erreicht:\n\n"
            + "\n".join(zeilen)
            + "\n\nDetails im Marktscan-Tab der App."
        )
        send_notification_email(
            f"TradingInfoTool: {len(erfolge)} Marktscan-Schnellerfolg(e)",
            body,
            empfaenger,
        )
    except Exception:
        logger.exception("Marktscan-Schnellerfolg-E-Mail fehlgeschlagen")


def _ist_email_relevante_richtung(richtung: str | None) -> bool:
    """Richtungs-Filter fuer Hebel-E-Mails (2026-08-05, Schritt 1 des
    Nur-Long-Umbaus).

    ZIEL DES UMBAUS. Der `hebel_richtung_modus`-Schalter soll AUSSCHLIESSLICH
    steuern, was per E-Mail rausgeht und was die GUI zeigt - und sonst gar
    nichts. Bisher greift er an drei Stellen TIEF in die Verarbeitung ein:
    zwei Vorfilter im Budget-Allocator werfen SHORT-Kandidaten schon vor dem
    LLM-Aufruf weg, und ein Veto im Risk-Gate dreht `action` nachtraeglich auf
    HALTEN. Beides verfaelscht die Messung: 313 SHORT-Vorschlaege liegen
    seither als "HALTEN" in der Datenbank und haben bei der Ursachensuche zum
    31.07.-Bruch wiederholt Populationen vermischt.

    WARUM DIESER SCHRITT ZUERST KOMMT. Solange die beiden Vorfilter und der
    Veto noch greifen, erreicht diese Funktion gar keinen SHORT-Vorschlag -
    sie aendert also zunaechst NICHTS und laesst sich trotzdem vollstaendig
    testen. Erst wenn das Netz haelt, werden die drei Eingriffe entfernt.

    WARUM NICHT IN _ist_email_relevantes_asset(): jene Funktion filtert nach
    SYMBOL und wird von Spot, Hebel und Multi-Asset gemeinsam genutzt. Eine
    Richtungspruefung gehoert dort nicht hinein - Spot-Signale haben keine
    Hebel-Richtung, und eine gemeinsame Funktion mit zwei unabhaengigen
    Zustaendigkeiten waere genau die Vermischung, die wir gerade aufloesen.

    KEIN VETO, KEINE ZUSTANDSAENDERUNG. Diese Funktion entscheidet nur ueber
    den Versand. Das Signal bleibt in der Datenbank vollstaendig erhalten -
    mit seiner echten `richtung` und seiner echten `action` - und wird
    normal weiterverfolgt und gemessen.

    DIE RECHNUNG STEHT SEIT DEM 15.08.2026 IN `agent/asset_schalter.py`, bei
    den uebrigen Nutzerschaltern. Grund: die Rollen-Kette verschickt ueber ihr
    eigenes `versand` und lief hier vorbei - ein SHORT der neuen Kette waere
    trotz `nur_long` hinausgegangen. Sie dort nachzubauen waere die
    Kopierfalle gewesen; jetzt fragen beide Ketten dieselbe Stelle. Dieser
    Name bleibt, weil ein Dutzend Kommentare im Projekt auf ihn verweist."""
    from agent.asset_schalter import mail_richtung_erlaubt

    return mail_richtung_erlaubt(richtung)


def _ist_email_relevantes_asset(
    symbol: str, watchlist: list, bitpanda_assets: list | None, conn_factory=None,
) -> bool:
    """Bitpanda-Listing-Filter (2026-07-14, In-App-Schalter, siehe ui/app.py::
    _toggle_email_nur_bitpanda(), Standard AN) - Umsetzung erfolgt manuell ueber
    die Bitpanda-App, eine Empfehlung fuer ein dort nicht gelistetes Asset waere
    also ohnehin nicht direkt ausfuehrbar. Nachtrag 2026-07-28: Schalter-Wert
    liegt jetzt in config.yaml statt data/settings.json (siehe Regelwerksmanual-
    Nachtrag "Nur-Long-Deckel") - config.py hat wie ui/settings.py vorher keine
    tkinter-Abhaengigkeit, deshalb weiterhin ohne Probleme aus dem Hintergrund-
    Job lesbar.

    WatchlistAsset speichert KEIN bitpanda_gelistet-Feld (das wird bei jedem
    Signal-Lauf frisch per API abgefragt, siehe agent/krypto/pipeline.py::
    generate_signal()) - bitpanda_assets wird deshalb einmal pro Job-Lauf vom
    Aufrufer (hebel_screening_job()) geholt und hier durchgereicht, statt es
    pro Signal erneut abzufragen.

    Nachtrag (2026-07-22, echter Fund: DBPK/3QSS-Hedge-Signale bekamen trotz
    bestaetigtem manuellem Override nie eine E-Mail): der `/v3/assets`-Live-
    Check deckt Bitpandas "Bitpanda Stocks"-Fractional-ETF/ETC-Produktlinie
    nachweislich NICHT vollstaendig ab (echte Bitpanda-App-Screenshots hatten
    das am 2026-07-20 bewiesen, siehe database/db.py::asset_bitpanda_override-
    Tabellendocstring) - deshalb existiert der manuelle Override-Toggle im
    Watchlist-Tab. Alle 4 Spot-family-Pipelines (agent/krypto|aktien|rohstoff|
    themen_etf/pipeline.py) fragen db.get_bitpanda_gelistet_override() bereits
    nach einem negativen Live-Check ab - dieses E-Mail-Gate war die einzige
    Stelle, die den Override noch NICHT respektierte. `conn_factory` optional
    (Standard None) fuer Rueckwaertskompatibilitaet bestehender Aufrufer/Tests
    ohne DB-Zugriff - ohne conn_factory bleibt das alte Verhalten (nur Live-
    Check) unveraendert."""
    import config as config_module

    # Aus config.yaml (nicht mehr data/settings.json, 2026-07-28 Migration -
    # siehe Regelwerksmanual-Nachtrag "Nur-Long-Deckel").
    nur_bitpanda_gelistet = config_module.load_config().get("benachrichtigung", {}).get(
        "email", {}
    ).get("nur_bitpanda_gelistet", True)
    if not nur_bitpanda_gelistet:
        return True
    if bitpanda_assets is None:
        # P-10: Abruf fehlgeschlagen -> nicht blockieren, lieber eine Mail zu
        # viel als eine handlungsrelevante Empfehlung zu verlieren.
        return True
    asset = next((a for a in watchlist if a.symbol == symbol), None)
    if asset is None:
        return True
    from api.bitpanda import is_listed

    if is_listed(symbol, bitpanda_assets, name=asset.name):
        return True
    if conn_factory is not None:
        try:
            conn = conn_factory()
            try:
                if db.get_bitpanda_gelistet_override(conn, symbol):
                    return True
            finally:
                conn.close()
        except Exception:
            logger.exception("Bitpanda-Override-Abfrage fuer %s fehlgeschlagen", symbol)
    return False


def _formatiere_top_gruende(signal) -> str:
    gruende = [getattr(signal, f"top_grund_{i}_text", None) for i in range(1, 6)]
    return "\n".join(f"- {g}" for g in gruende if g)


# 2026-07-26 (echter Folge-Fund, Nutzer-Screenshot GUI vs. E-Mail): nach
# ui/formatting.py::format_zeitpunkt_lokal() verschoben - der 2026-07-21-Fix
# lebte nur hier und wurde nie von der App-GUI verwendet, wodurch dieselbe
# optische 2-Stunden-Luecke dort weiterhin auftrat. Re-Export unter dem alten
# Namen, damit die 3 bestehenden Aufrufstellen unten unveraendert bleiben.
from ui.formatting import (
    format_zeitpunkt_lokal as _formatiere_zeitpunkt_lokal,
    risikofaktoren_hinweis as _risikofaktoren_hinweis,
)


def _formatiere_key_risks(signal) -> str:
    """Nachbesserung (2026-07-17, Nutzer-Fund: E-Mail-Inhalt unvollstaendig) -
    `key_risks` wurde bisher von der KI erzeugt, im Signale-/Hebel-Tab
    angezeigt, aber nie in die E-Mail uebernommen - genau die Information, die
    fuer eine Entscheidung von unterwegs am wichtigsten waere."""
    if not signal.key_risks_text:
        return ""
    zeilen = [f"- {z}" for z in signal.key_risks_text.split("\n") if z.strip()]
    return "Risiken:\n" + "\n".join(zeilen) if zeilen else ""


def _formatiere_halte_kriterium(signal) -> str:
    """Siehe _formatiere_key_risks()-Docstring - gleiche Nachbesserung, gleicher
    Grund. Nur Felder aufnehmen, die tatsaechlich gesetzt sind (Regel 17 im
    SYSTEM_PROMPT verlangt nur mindestens EINES der drei Detail-Felder)."""
    from ui.formatting import format_money

    if not signal.halte_kriterium_bucket:
        return ""
    teile = [f"Zeithorizont: {signal.halte_kriterium_bucket}"]
    if signal.halte_kriterium_ziel_preis_eur is not None:
        teile.append(f"Zielkurs: {format_money(signal.halte_kriterium_ziel_preis_eur)} EUR")
    if signal.halte_kriterium_ziel_datum:
        teile.append(f"Zieldatum: {signal.halte_kriterium_ziel_datum}")
    if signal.halte_kriterium_bedingung_text:
        teile.append(f"Bedingung: {signal.halte_kriterium_bedingung_text}")
    return "Halte-Kriterium: " + " | ".join(teile)


def _formatiere_positionsgroesse_und_tranchen(signal) -> str:
    """Nachbesserung (2026-07-16, Nutzer-Audit 'sind alle relevanten Infos in
    der E-Mail enthalten?'): position_size_*/tranchen_json waren im
    Signale-Tab (ui/signals_view.py) schon immer vollstaendig sichtbar, in
    der E-Mail bisher aber komplett gefehlt - ohne Kaufmenge/Tranchen-Anteile
    ist eine Empfehlung von unterwegs nicht vollstaendig umsetzbar. Gleiche
    Rundung/Darstellung wie im Signale-Tab (format_money), bewusst kompakter
    (keine Zonen-Wiederholung, die stehen bereits weiter oben in der Mail)."""
    import json

    from ui.formatting import format_money

    zeilen = []
    if signal.position_size_usd or signal.position_size_eur or signal.position_size_note:
        zeilen.append(
            f"Positionsgröße: {format_money(signal.position_size_usd)} USD / "
            f"{format_money(signal.position_size_eur)} EUR"
        )
        if signal.position_size_note:
            zeilen.append(f"  {signal.position_size_note}")

    tranchen = None
    if signal.tranchen_json:
        try:
            tranchen = sorted(json.loads(signal.tranchen_json), key=lambda t: t.get("rang", 0))
        except (ValueError, TypeError):
            tranchen = None
    if tranchen:
        zeilen.append("Tranchen (Info, keine automatische Ausführung):")
        gesamt_usd = signal.position_size_usd
        for eintrag in tranchen:
            anteil = eintrag.get("anteil_prozent")
            betrag_text = ""
            if gesamt_usd and anteil is not None:
                betrag_text = f" (~{format_money(gesamt_usd * anteil / 100)} USD)"
            zeilen.append(f"  Tranche {eintrag.get('rang')}: {anteil:g}%{betrag_text}")

    return "\n".join(zeilen)


def _formatiere_gegenargument(signal) -> str:
    """2026-07-19 (E-Mail-/App-Neustrukturierung in 3 Abschnitte) - `gegenargument`
    existiert seit 2026-07-18 als Pflichtfeld (SYSTEM_PROMPT Regel 13/22,
    staerkstes Argument GEGEN die eigene Empfehlung), fehlte bisher aber
    komplett in E-Mail und App-Detail-Panel."""
    if not signal.gegenargument:
        return ""
    return f"Gegenargument (stärkste Einwand gegen diese Empfehlung):\n{signal.gegenargument}"


def _formatiere_forecast(signal) -> str:
    """2026-07-19 - Bull/Base/Bear-Szenarien waren bisher nur in der DB, nicht
    in E-Mail/App sichtbar, obwohl sie ein zentraler Baustein der Gegenszenario-
    Deckel-Logik sind (hebel_risk_gate.py/risk_gate.py)."""
    zeilen = []
    for label, text_attr, prob_attr in (
        ("Bull", "forecast_bull_text", "forecast_bull_prob_pct"),
        ("Base", "forecast_base_text", "forecast_base_prob_pct"),
        ("Bear", "forecast_bear_text", "forecast_bear_prob_pct"),
    ):
        text = getattr(signal, text_attr, None)
        prob = getattr(signal, prob_attr, None)
        if text:
            prob_text = f" ({prob:.0f}%)" if prob is not None else ""
            zeilen.append(f"{label}{prob_text}: {text}")
    return "Forecast-Szenarien:\n" + "\n".join(zeilen) if zeilen else ""


_RISIKOFAKTOR_SYMBOL = {"positiv": "▲", "neutral": "●", "negativ": "▼"}
# 2026-07-20: urspruenglich farbige Kreis-Emoji (🟢/⚪/🔴) - Nutzer-Screenshot
# vom echten Notebook-App-Detail-Panel zeigte, dass die Farbunterscheidung dort
# komplett verloren ging (Tkinter-Fontfallback), ausserdem wurde bereits zuvor
# ⚪ in manchen E-Mail-Clients (z.B. Gmail-Web) blass-lila statt eindeutig grau
# dargestellt. Wechsel auf die bereits im Projekt etablierten Form-Marker
# ▲/●/▼ (siehe ui/app.py/portfolio.py/screener_view.py: These-Marker, gleiche
# Semantik positiv/neutral/negativ) - Form statt Farbe ist robust gegen
# Emoji-Rendering-Unterschiede, sowohl in der App als auch im E-Mail-Text.
# Eigene Kopie wie ui/formatting.py::RISIKOFAKTOREN_LEGENDE (dort fuer den
# App-Kontext), bewusst getrennt gehalten (siehe _formatiere_risikofaktoren()-
# Docstring).
_RISIKOFAKTOREN_LEGENDE = "(▲ unterstützt die Empfehlung · ● neutral · ▼ Warnsignal/Risiko)"


def _formatiere_risikofaktoren(signal) -> str:
    """2026-07-19 (Kern von Abschnitt 3 "Konklusion" - Nutzer-Wunsch nach dem
    echten AVAX-Hebel-Fund: E-Mail/App sollen zwischen 1. mathematisch
    berechneten Fakten, 2. LLM-Bewertung und 3. einer deterministischen
    Konklusion mit positiven/neutralen/negativen Risikofaktoren trennen).
    `risikofaktoren_json` wird deterministisch von agent/krypto/risk_gate.py::
    compute_risikofaktoren() bzw. hebel_risk_gate.py::
    compute_risikofaktoren_hebel() erzeugt - bewusst NICHT vom LLM, siehe
    dortige Docstrings (echter Interpretationsfehler des Modells war der
    Ausloeser).

    Regelwerk-Audit Stufe 3, Punkt 3 (2026-07-29): Eintraege mit `ist_kontext`
    (aktuell nur Regime-Konflikt/-Ausrichtung) erscheinen VOR den gezaehlten
    Warnungen als eigene Kontext-Zeile ohne ▲/▼/●-Symbol - siehe
    ui/formatting.py::format_risikofaktoren_lines()-Docstring fuer die volle
    Begruendung (spiegelt dieselbe Logik fuer den E-Mail-Textkontext)."""
    import json

    if not signal.risikofaktoren_json:
        return ""
    try:
        faktoren = json.loads(signal.risikofaktoren_json)
    except (ValueError, TypeError):
        return ""
    if not faktoren:
        return ""

    zeilen = [
        f"--- {f.get('name', '')}: {f.get('begruendung', '')} ---"
        for f in faktoren if f.get("ist_kontext", False)
    ]

    gruppen: dict[str, list[dict]] = {"negativ": [], "neutral": [], "positiv": []}
    for f in faktoren:
        if f.get("ist_kontext", False):
            continue
        gruppen.setdefault(f.get("bewertung", "neutral"), []).append(f)

    for bewertung in ("negativ", "neutral", "positiv"):
        eintraege = gruppen.get(bewertung, [])
        if not eintraege:
            continue
        for f in eintraege:
            symbol = _RISIKOFAKTOR_SYMBOL.get(bewertung, "●")
            zeilen.append(f"{symbol} {f.get('name', '')}: {f.get('begruendung', '')}")
    # 2026-07-22, Nutzer-Fund: Outlook Web entfernt einzelne "\n" beim Anzeigen
    # ("Wir haben zusätzliche Zeilenumbrüche aus dieser Nachricht entfernt") und
    # verschmilzt dadurch Legende + ersten Risikofaktor zu einem Fliesstext.
    # Andere Abschnitte dieser E-Mail trennen Bloecke bereits mit "\n\n" und
    # rendern deshalb zuverlaessig als eigene Absaetze - hier genauso: jede
    # Risikofaktor-Zeile bekommt eine echte Leerzeile als Absatztrenner.
    return "\n\n".join(zeilen)


_FAZIT_SYMBOL = {"ja": "▲", "mit_vorbehalt": "●", "nein": "▼"}


def _formatiere_fazit(signal) -> str:
    """Signal-Fazit (2026-07-25, abschliessendes LLM-Synthese-Verdikt, siehe
    Signal.fazit_folgen-Docstring und Memory feedback_llm_synthese_kein_
    deterministischer_override.md) - eigene Kopie wie _formatiere_risiko-
    faktoren() (E-Mail-Textkontext, getrennt von ui/formatting.py::
    format_fazit_lines() fuer die App). Wiederverwendet dieselben ▲/●/▼-
    Symbole wie die Risikofaktoren-Liste, damit dieselbe classify_detail_
    line()/render_detail_html()-Faerbung automatisch greift."""
    if not signal.fazit_folgen:
        return ""
    symbol = _FAZIT_SYMBOL.get(signal.fazit_folgen, "●")
    zeile = f"{symbol} Fazit: {signal.fazit_folgen.replace('_', ' ')} - {signal.fazit_kurzfazit or ''}"
    if signal.fazit_konsistenz_hinweis:
        zeile += f"\n\n⚠ {signal.fazit_konsistenz_hinweis}"
    return zeile


def _formatiere_mindestziel(signal) -> str:
    """Mindestziel-Kurs/Zeitschaetzung (2026-07-27, Performance-Messung-
    Expertenanalyse, Nutzer-Wunsch "das hätte ich gerne im eMail") - Min-Ziel-
    Gegenstueck zur bereits vorhandenen Take-Profit-Zeile (Max-Ziel), plus eine
    rechnerisch angenommene Zeitschaetzung (siehe agent/krypto/backward_
    tracking.py::schaetze_mindestziel_zeitraum_tage() Docstring - kein
    Versprechen, kann verfehlt werden)."""
    from ui.formatting import format_money

    if signal.mindestziel_usd is None:
        return ""
    mindestziel_eur_text = (
        f" ({format_money(signal.mindestziel_eur)} EUR)" if signal.mindestziel_eur is not None else ""
    )
    zeile = (
        f"Mindestziel: {format_money(signal.mindestziel_usd)} USD{mindestziel_eur_text} "
        "(Min-Ziel Richtungstreffer, Take-Profit oben = Max-Ziel)\n"
    )
    if signal.mindestziel_zeitraum_tage_geschaetzt is not None:
        zeile += (
            f"Zeitraum bis Mindestziel: ~{signal.mindestziel_zeitraum_tage_geschaetzt:.1f} Tage "
            "(rechnerisch angenommen aus bisheriger Volatilität, kein Versprechen)\n"
        )
    return zeile


_ZAI_KONSISTENZ_SYMBOL = {"konsistent": "▲", "widerspruch": "▼"}
_ZAI_UEBEREINSTIMMUNG_SYMBOL = {"ja": "▲", "nein": "▼"}


def _formatiere_zai_gegenpruefung(signal) -> str:
    """Z.ai-Gegenpruefung (2026-07-26, siehe agent/krypto/gegenpruefung.py) -
    eigene Kopie wie _formatiere_fazit() (E-Mail-Textkontext, getrennt von
    ui/formatting.py::format_zai_gegenpruefung_lines() fuer die App). Zwei
    unabhaengige Zeilen (Konsistenz-Check der Begruendung gegen Abschnitt 2,
    NICHT gegen das Fazit + eigene, unabhaengig hergeleitete Richtungs-
    einschaetzung im Vergleich zur primaeren Richtung).

    Erweitert (2026-07-27): der Konsistenz-Teil laeuft jetzt auch fuer Signal
    (Spot), siehe agent/krypto/gegenpruefung.py Modul-Docstring "Erweiterung" -
    Signal hat ABER kein zai_eigene_richtung/zai_uebereinstimmung/
    zai_richtung_kurzbegruendung (kein richtung-Konzept bei Spot), deshalb
    hier bewusst getattr() mit Default None statt direktem Attributzugriff -
    funktioniert dadurch unveraendert fuer HebelSignal UND Signal, ohne dass
    Signal diese drei ungenutzten Felder tragen muesste."""
    zeilen = []
    if signal.zai_gegenpruefung_urteil:
        symbol = _ZAI_KONSISTENZ_SYMBOL.get(signal.zai_gegenpruefung_urteil, "●")
        zeilen.append(
            f"{symbol} Z.ai-Gegenprüfung der Begründung: {signal.zai_gegenpruefung_urteil} - "
            f"{signal.zai_gegenpruefung_kurzbegruendung or ''}"
        )
    zai_eigene_richtung = getattr(signal, "zai_eigene_richtung", None)
    if zai_eigene_richtung:
        zai_uebereinstimmung = getattr(signal, "zai_uebereinstimmung", None)
        symbol = _ZAI_UEBEREINSTIMMUNG_SYMBOL.get(zai_uebereinstimmung, "●")
        abgleich_text = (
            "stimmt überein" if zai_uebereinstimmung == "ja"
            else "weicht ab" if zai_uebereinstimmung == "nein"
            else "unklar"
        )
        zeilen.append(
            f"{symbol} Z.ai eigene Richtungseinschätzung: {zai_eigene_richtung} ({abgleich_text}) - "
            f"{getattr(signal, 'zai_richtung_kurzbegruendung', None) or ''}"
        )
    return "\n\n".join(zeilen)


def _notify_spot_signal(signal, watchlist: list, bitpanda_assets: list | None, conn_factory=None) -> None:
    """E-Mail bei handlungsrelevanter Spot-Empfehlung (2026-07-14, Erweiterung
    von U-8/P-7 - Empfehlungen sollen den Nutzer auch erreichen, wenn er selten
    am Notebook ist). HALTEN loest bewusst NIE eine Mail aus. Eigener try/except
    (P-10) - ein E-Mail-Fehler darf den Budget-Allocator-Lauf nicht nachtraeglich
    als fehlgeschlagen erscheinen lassen."""
    from agent.krypto.analyst import REQUIRED_ACTIONS

    if signal.cash_veto:
        try:
            _notify_cash_veto_warning(signal)
        except Exception:
            logger.exception("Cash-Veto-Warnmail für %s fehlgeschlagen", signal.symbol)

    if signal.action not in REQUIRED_ACTIONS or signal.action == "HALTEN":
        return
    if not _ist_email_relevantes_asset(signal.symbol, watchlist, bitpanda_assets, conn_factory):
        return
    try:
        import config as config_module
        from api.email_notify import send_notification_email
        from ui.formatting import format_money

        email_cfg = config_module.load_config().get("benachrichtigung", {}).get("email", {})
        if not email_cfg.get("aktiv", False) or not email_cfg.get("empfehlungen_aktiv", False):
            return
        empfaenger = email_cfg.get("empfaenger")
        if not empfaenger:
            return

        # BUGFIX (2026-07-17, Nutzer-Fund): Entry/Stop-Loss/Take-Profit wurden
        # bisher als rohe Python-Floats interpoliert statt ueber format_money()
        # (das genau dafuer da ist, siehe dessen Docstring "nie wissenschaftliche
        # Notation") - bei sehr kleinen Kursen (Micro-/Meme-Coins, z.B. 1.06e-06)
        # rutschte Python automatisch in wissenschaftliche Notation, unlesbar
        # fuer eine schnelle Entscheidung von unterwegs.
        positionsgroesse_text = _formatiere_positionsgroesse_und_tranchen(signal)
        risiken_text = _formatiere_key_risks(signal)
        halte_kriterium_text = _formatiere_halte_kriterium(signal)
        gegenargument_text = _formatiere_gegenargument(signal)
        forecast_text = _formatiere_forecast(signal)
        risikofaktoren_text = _formatiere_risikofaktoren(signal)
        fazit_text = _formatiere_fazit(signal)
        zai_text = _formatiere_zai_gegenpruefung(signal)
        mindestziel_text = _formatiere_mindestziel(signal)
        zeitpunkt_text = _formatiere_zeitpunkt_lokal(signal.created_at)
        body = (
            f"Aktion: {signal.action}\n"
            f"Regime: {signal.regime or 'unbekannt'}\n"
            f"Berechnet: {zeitpunkt_text} · Anbieter: {signal.groq_model or '-'}\n\n"
            f"--- 1. MATHEMATISCH BERECHNET ---\n"
            f"Entry: {format_money(signal.entry_eur_von)}-{format_money(signal.entry_eur_bis)} EUR\n"
            f"Stop-Loss: {format_money(signal.stop_loss_eur_von)}-{format_money(signal.stop_loss_eur_bis)} EUR\n"
            f"Take-Profit: {format_money(signal.take_profit_eur_von)}-{format_money(signal.take_profit_eur_bis)} EUR\n"
            f"{mindestziel_text}"
            + (f"{positionsgroesse_text}\n" if positionsgroesse_text else "")
            + f"\n--- 2. LLM-BEWERTUNG (Konfidenz {signal.confidence_pct}%) ---\n"
            f"{signal.short_reasoning or ''}\n\n"
            f"Top-Gründe:\n{_formatiere_top_gruende(signal)}\n\n"
            + (f"{gegenargument_text}\n\n" if gegenargument_text else "")
            + (f"{risiken_text}\n\n" if risiken_text else "")
            + (f"{halte_kriterium_text}\n\n" if halte_kriterium_text else "")
            + (f"{forecast_text}\n" if forecast_text else "")
            + "\n--- 3. KONKLUSION (RISIKOFAKTOREN) ---\n"
            + f"{_RISIKOFAKTOREN_LEGENDE}\n\n"
            + _risikofaktoren_hinweis(signal, risikofaktoren_text)
            + (f"\n\n{fazit_text}" if fazit_text else "")
            + (f"\n\n{zai_text}" if zai_text else "")
            + "\n\nDetails im Signale-Tab der App. Ausführung manuell über die Bitpanda-App."
        )
        # Liquiditätszonen-Grafik (2026-07-25, von Hebel nachgezogen - siehe
        # _notify_hebel_signal() fuer das Original vom 2026-07-23): derselbe
        # Renderer, baut aus dem bereits im Signal gespeicherten Fakt
        # (facts_json) ein PNG mit konkreten Zahlen/Einheiten. None, wenn keine
        # Zone vorliegt oder der aktuelle Kurs nicht ermittelt werden konnte -
        # Mail geht dann ganz normal ohne Bild raus (kein Hard-Fail wegen der
        # Grafik).
        chart_png = None
        try:
            import json as _json

            from ui.liquidity_chart import render_liquiditaetszonen_chart

            facts = _json.loads(signal.facts_json)
            liquiditaetszonen = facts.get("liquiditaetszonen")
            # BUGFIX (2026-07-25, echter Nutzer-Fund am BTC-Hebel-Signal, gilt
            # identisch fuer Spot): Zonen-/Kursverlauf-Preise im Fakt sind USD-
            # denominiert (liquiditaetszonen_fakt() bekommt price_snap.price_usd/
            # closes-USD), wurden hier aber mit einem EUR-Referenzpreis gemischt
            # und als "EUR" beschriftet - falsche Einheit UND verzerrte Skalierung.
            preis_usd = (facts.get("preis") or {}).get("usd")
            if liquiditaetszonen and preis_usd:
                live_preis_usd = None
                if conn_factory is not None:
                    try:
                        conn = conn_factory()
                        try:
                            live_snap = db.get_latest_prices(conn).get(signal.symbol)
                        finally:
                            conn.close()
                        if live_snap is not None:
                            live_preis_usd = live_snap.price_usd
                    except Exception:
                        logger.exception("Live-Kurs-Nachladung für Kombianzeige (%s) fehlgeschlagen", signal.symbol)
                chart_png = render_liquiditaetszonen_chart(
                    liquiditaetszonen, preis_usd, "USD", live_preis=live_preis_usd,
                )
        except Exception:
            logger.exception("Liquiditätszonen-Grafik für %s fehlgeschlagen", signal.symbol)

        # Signal-Stabilitaets-Grafik (2026-07-25, echter NEAR/LINK-Fund) -
        # gleiches Muster wie die Liquiditaetszonen-Grafik oben, eigenstaendiger
        # zweiter Fakt/Renderer. None, wenn keine ausreichende Historie vorlag.
        stabilitaet_png = None
        try:
            import json as _json

            from ui.signal_stabilitaet_chart import render_signal_stabilitaet_chart

            facts = _json.loads(signal.facts_json)
            signal_stabilitaet = facts.get("signal_stabilitaet")
            if signal_stabilitaet:
                stabilitaet_png = render_signal_stabilitaet_chart(signal_stabilitaet)
        except Exception:
            logger.exception("Signal-Stabilitaets-Grafik für %s fehlgeschlagen", signal.symbol)

        inline_images = []
        if chart_png:
            inline_images.append({"png": chart_png, "alt": "Liquiditätszonen-Grafik", "filename": "liquiditaetszonen.png"})
        if stabilitaet_png:
            inline_images.append({"png": stabilitaet_png, "alt": "Signal-Stabilitäts-Grafik", "filename": "signal_stabilitaet.png"})

        send_notification_email(
            f"TradingInfoTool: {signal.action} {signal.symbol}", body, empfaenger,
            inline_images=inline_images or None,
        )
    except Exception:
        logger.exception("Spot-Empfehlungs-E-Mail für %s fehlgeschlagen", signal.symbol)


_ZAI_EMAIL_WARTE_MAX_SEKUNDEN = 240  # NEUKALIBRIERT (2026-08-05) an echten
# Log-Daten, wie es der vorherige Kommentar selbst gefordert hatte ("bis genug
# echte 3-Call-Faelle fuer eine erneute Log-Auswertung vorliegen").
#
# GEMESSEN, 17 Faelle vom 02.-05.08.:
#     abgeschlossen        14 (82 %)   Median 49,5s   Maximum 105s
#     Zeitlimit gerissen    3          BIO, MON, TAO
#
# HERLEITUNG statt Schaetzung (Methodik 2.8): ein Signal loest DREI
# sequenzielle Z.ai-Calls aus. Reisst EINER davon sein eigenes Limit
# (api/zai.py::REQUEST_TIMEOUT_SECONDS = 150s), brauchen die beiden anderen im
# beobachteten oberen Bereich je rund 45s - macht 150 + 2*45 = 240s. Das deckt
# den haeufigsten Ausfallgrund ab, ohne den strukturellen Extremfall (3*150 =
# 450s) abzuwarten, bei dem Z.ai ohnehin nichts liefern wird.
#
# WARUM DAS NICHTS KOSTET: die Wartefunktion laeuft je Signal in einem EIGENEN
# Thread (_on_signal_ready startet ihn und kehrt sofort zurueck) und das
# Polling steigt aus, SOBALD das Ergebnis da ist. Fuer die 82 %, die
# rechtzeitig fertig werden, aendert sich also gar nichts - verlaengert wird
# nur dort, wo Warten sich lohnt.
#
# ANLASS war ein konkreter Vorfall: am 05.08. ging die TAO-Empfehlung ohne
# Z.ai-Zeilen raus, waehrend Z.ai kurz darauf "widerspruch / eigene Richtung
# SHORT" schrieb - bei einem LONG-Signal. Die vier frueheren Vorfaelle
# kosteten eine Bestaetigung, dieser einen WIDERSPRUCH.
#
# Vorheriger Wert und seine Begruendung, zur Nachvollziehbarkeit: 135 = seit dem
# Positions-Bias-Fix (siehe gegenpruefung.py::leite_eigene_richtung_
# positionsrobust()) macht der Richtungs-Call intern 2 statt 1 sequenzielle
# Z.ai-Calls (Original- + umgekehrte Reihenfolge) - macht 3 statt 2
# sequenzielle Z.ai-Calls pro Signal insgesamt (pruefe_konsistenz() +
# 2x leite_eigene_richtung()). Vorheriger Wert 90s war fuer 2 sequenzielle
# Calls kalibriert (Log-Auswertung 2026-07-28: 8 echte Faelle, 2 Zeitlimit-
# Ueberschreitungen, mehrere knapp am alten 60s-Limit) - proportional
# hochskaliert (90s * 3/2 = 135s) statt neu zu raten, bis genug echte
# 3-Call-Faelle fuer eine erneute Log-Auswertung vorliegen.
_ZAI_EMAIL_POLL_INTERVALL_SEKUNDEN = 3


def _sende_signal_email_mit_zai_wartezeit(
    ergebnis, watchlist: list, bitpanda_assets: list | None, conn_factory,
    required_actions: tuple, get_signal_by_id_fn, notify_fn,
) -> None:
    """Generische Fassung (2026-07-28, Nachtrag zum Z.ai-429-Sturm-Hotfix -
    siehe api/zai.py Modul-Docstring) von urspruenglich `_sende_hebel_email_
    mit_zai_wartezeit()` (Nutzer-Entscheidung 2026-07-26, ausgeloest durch
    einen Screenshot-Fund: die BTC-SHORT-E-Mail zeigte keine Z.ai-Zeilen,
    obwohl die DB zum Versandzeitpunkt bereits ein Urteil hatte). Bewusst
    parametrisiert (`required_actions`/`get_signal_by_id_fn`/`notify_fn`)
    statt dupliziert, da die Logik selbst asset-neutral ist (reine
    Wartemechanik, keine inhaltliche Spot/Hebel-Unterscheidung wie bei den
    Fakten/Regeln) - Krypto-Spot hatte bislang GAR KEINEN Warte- oder
    Re-Fetch-Mechanismus (echter Nutzer-Fund, 2026-07-28): `_notify_spot_
    signal()` bekam das In-Memory-Signal direkt, dessen Z.ai-Felder
    strukturell nie gesetzt sein konnten, da der Z.ai-Hintergrund-Thread
    erst zeitgleich mit dem Callback startet.

    Root Cause des urspruenglichen Funds: `generate_hebel_signal()`/
    `generate_signal()` geben das `signal`-Objekt bewusst zurueck, BEVOR der
    Z.ai-Hintergrund-Thread ueberhaupt fertig ist (siehe dortiger Docstring) -
    das In-Memory-Objekt traegt die Z.ai-Felder also nie, unabhaengig davon,
    wie schnell Z.ai tatsaechlich antwortet.

    Laeuft in einem EIGENEN Hintergrund-Thread (siehe Aufrufstelle in
    _on_signal_ready() unten) - NICHT im Haupt-Callback-Pfad von
    run_budget_allocator(), sonst wuerde genau die Batch-Blockade
    zurueckkehren, die der urspruengliche E-Mail-Latenz-Fix behoben hat
    (project_email_latenz_fix_batch_notification.md: ein einzelner Kandidat
    mit langsamem externen Call durfte NIE nachfolgende, laengst fertige
    Signale in derselben Charge blockieren). Diese Funktion wartet NUR auf
    das EINE Signal, dessen E-Mail sie selbst verschickt - andere
    Kandidaten im selben Lauf sind davon vollstaendig unberuehrt, da
    _on_signal_ready() diesen Thread startet und sofort zurueckkehrt.

    Fruehausstieg vor der Wartezeit fuer HALTEN/nicht-benachrichtigungs-
    relevante Aktionen (Duplikat der Pruefung im jeweiligen `notify_fn`,
    hier VOR der Wartezeit noetig - sonst wuerde fuer den haeufigsten Fall
    ueberhaupt, ein HALTEN-Signal ohne jede E-Mail, unnoetig bis zu 60s in
    einem Thread verbraucht).

    Begrenztes Polling (max. `_ZAI_EMAIL_WARTE_MAX_SEKUNDEN`, alle
    `_ZAI_EMAIL_POLL_INTERVALL_SEKUNDEN`) statt festem Sleep - beendet die
    Wartezeit sofort, sobald beide Z.ai-Calls fertig sind (typische
    Antwortzeit 12-25s je Call, siehe agent/krypto/gegenpruefung.py), statt
    immer das volle Zeitbudget zu verbrauchen. Wird das Limit erreicht (z.B.
    bei einem Z.ai-Timeout von bis zu 150s je Call), geht die E-Mail trotzdem
    OHNE Z.ai-Zeilen raus (P-8, kein Hard-Fail wegen einer optionalen
    Zusatzinfo).

    Fruehausstieg ruft `notify_fn` bewusst TROTZDEM auf (nur OHNE Wartezeit),
    statt komplett zu returnen (2026-07-28, echter Fund beim Verallgemeinern
    auf Spot): `_notify_spot_signal()` prueft `cash_veto` UNABHAENGIG von der
    Aktion (auch bei HALTEN) - ein blanker Return haette diese Warnmail fuer
    Spot-HALTEN-Signale mit `cash_veto` verschluckt. Fuer Hebel aendert das
    nichts (dort hat `_notify_hebel_signal()` denselben HALTEN-Guard ohnehin
    schon selbst, der Aufruf ist ein sicherer No-Op)."""
    if ergebnis.action not in required_actions or ergebnis.action == "HALTEN":
        notify_fn(ergebnis, watchlist, bitpanda_assets, conn_factory)
        return

    angereichertes_signal = ergebnis
    if conn_factory is not None and ergebnis.id is not None:
        gewartet = 0.0
        while gewartet < _ZAI_EMAIL_WARTE_MAX_SEKUNDEN:
            time.sleep(_ZAI_EMAIL_POLL_INTERVALL_SEKUNDEN)
            gewartet += _ZAI_EMAIL_POLL_INTERVALL_SEKUNDEN
            try:
                conn = conn_factory()
                try:
                    frisch = get_signal_by_id_fn(conn, ergebnis.id)
                finally:
                    conn.close()
            except Exception:
                logger.exception(
                    "Nachladen des Signals fuer Z.ai-Wartezeit (%s) fehlgeschlagen", ergebnis.symbol,
                )
                break
            if frisch is not None:
                angereichertes_signal = frisch
                if frisch.zai_gegenpruefung_urteil is not None or frisch.zai_eigene_richtung is not None:
                    logger.info(
                        "Z.ai-Gegenpruefung fuer %s nach %.0fs abgeschlossen (vor E-Mail-Versand)",
                        ergebnis.symbol, gewartet,
                    )
                    break
        else:
            # while-Schleife ohne break durchgelaufen = Zeitlimit erreicht,
            # ohne dass Z.ai fertig wurde (misst genau die Nutzer-Frage nach
            # der realen Pipeline-Dauer LLM Pruefung 1 -> LLM Pruefung 2 fuer
            # kuenftige Signale - bisher gab es dafuer keine Log-Zeile).
            logger.info(
                "Z.ai-Gegenpruefung fuer %s nach %.0fs (Zeitlimit) noch nicht abgeschlossen - "
                "E-Mail geht ohne Z.ai-Zeilen raus", ergebnis.symbol, gewartet,
            )
    notify_fn(angereichertes_signal, watchlist, bitpanda_assets, conn_factory)


def _sende_hebel_email_mit_zai_wartezeit(
    ergebnis, watchlist: list, bitpanda_assets: list | None, conn_factory,
) -> None:
    """Hebel-Fassung von `_sende_signal_email_mit_zai_wartezeit()` - siehe
    dortigen Docstring fuer die volle Begruendung."""
    from agent.krypto.hebel_analyst import REQUIRED_HEBEL_ACTIONS

    _sende_signal_email_mit_zai_wartezeit(
        ergebnis, watchlist, bitpanda_assets, conn_factory,
        required_actions=REQUIRED_HEBEL_ACTIONS,
        get_signal_by_id_fn=db.get_hebel_signal_by_id,
        notify_fn=_notify_hebel_signal,
    )


def _sende_spot_email_mit_zai_wartezeit(
    ergebnis, watchlist: list, bitpanda_assets: list | None, conn_factory,
) -> None:
    """Spot-Fassung von `_sende_signal_email_mit_zai_wartezeit()` (2026-07-28,
    echter Nutzer-Fund: Krypto-Spot hatte bislang WEDER Wartemechanismus
    (wie Hebel) NOCH Re-Fetch (wie Multi-Asset-Batch) - `_notify_spot_
    signal()` bekam das In-Memory-Signal direkt und konnte dessen Z.ai-Felder
    strukturell nie tragen). Siehe Haupt-Docstring fuer die volle
    Begruendung."""
    from agent.krypto.analyst import REQUIRED_ACTIONS

    _sende_signal_email_mit_zai_wartezeit(
        ergebnis, watchlist, bitpanda_assets, conn_factory,
        required_actions=REQUIRED_ACTIONS,
        get_signal_by_id_fn=db.get_signal_by_id,
        notify_fn=_notify_spot_signal,
    )


def _sende_multi_asset_email_mit_zai_wartezeit(
    ergebnis, watchlist: list, bitpanda_assets: list | None, conn_factory,
) -> None:
    """Multi-Asset-Fassung (Aktien/Rohstoffe/Themen-ETF/Hedge) von
    `_sende_signal_email_mit_zai_wartezeit()` - siehe dortigen Docstring fuer
    die volle Begruendung. Ersetzt den bisherigen einmaligen Re-Fetch in
    `multi_asset_batch_job()` (2026-07-27, Nachtrag "E-Mail: Re-Fetch statt
    Hebel-artigem Wartemechanismus"): jener Ansatz nahm bewusst in Kauf, dass
    NUR "die meisten" (nicht alle) Signale rechtzeitig fertig sind, weil die
    Restlaufzeit des restlichen Batches als Puffer diente. Echter Fund
    (2026-07-31, Nutzer-Screenshot: S&P-Hedge-VERKAUFEN-E-Mail komplett ohne
    Z.ai-Zeilen) zeigte den Fall, in dem der Puffer nicht ausreichte.
    `REQUIRED_ACTIONS` ist bei allen 4 Multi-Asset-Analysten identisch
    (`agent.aktien/rohstoff/themen_etf/hedge.analyst`, jeweils ("KAUFEN",
    "VERKAUFEN", "HALTEN", "NACHKAUFEN")) - hier direkt inline statt eines
    beliebig wirkenden Imports aus nur einem der vier Module."""
    _sende_signal_email_mit_zai_wartezeit(
        ergebnis, watchlist, bitpanda_assets, conn_factory,
        required_actions=("KAUFEN", "VERKAUFEN", "HALTEN", "NACHKAUFEN"),
        get_signal_by_id_fn=db.get_signal_by_id,
        notify_fn=_notify_multi_asset_signal,
    )


def _notify_hebel_signal(signal, watchlist: list, bitpanda_assets: list | None, conn_factory=None) -> None:
    """Analog _notify_spot_signal() fuer Hebel-Empfehlungen (7-Aktionen-
    Vokabular statt 5, siehe agent/krypto/hebel_analyst.REQUIRED_HEBEL_
    ACTIONS).

    `conn_factory` (2026-07-21, SLA-Redesign-Transparenz, optional damit
    bestehende Aufrufer/Tests ohne DB-Zugriff nicht brechen) erlaubt die
    Anzeige der wahren Wartezeit seit Erstkandidatur in der E-Mail - NUR
    fuer Hebel sinnvoll (Tier 3 Spot-Rotation hat keine vergleichbare
    Kandidatur-Historie, siehe database/db.py::
    get_hebel_wartezeit_stunden_je_paar())."""
    from agent.krypto.hebel_analyst import REQUIRED_HEBEL_ACTIONS

    if signal.action not in REQUIRED_HEBEL_ACTIONS or signal.action == "HALTEN":
        return
    if not _ist_email_relevantes_asset(signal.symbol, watchlist, bitpanda_assets, conn_factory):
        return
    # Richtungs-Filter (2026-08-05, siehe _ist_email_relevante_richtung()).
    # Solange die Vorfilter im Budget-Allocator und der Veto im Risk-Gate noch
    # greifen, kommt hier nie ein SHORT-Vorschlag an - die Zeile ist bis dahin
    # wirkungslos und bewusst so gebaut: erst das Netz, dann der Sprung.
    if not _ist_email_relevante_richtung(getattr(signal, "richtung", None)):
        logger.info(
            "Hebel-E-Mail fuer %s (%s) unterdrueckt - hebel_richtung_modus=nur_long. "
            "Das Signal bleibt vollstaendig erhalten und wird weiter gemessen.",
            signal.symbol, getattr(signal, "richtung", "?"),
        )
        return
    try:
        import config as config_module
        from api.email_notify import send_notification_email
        from ui.formatting import format_money

        email_cfg = config_module.load_config().get("benachrichtigung", {}).get("email", {})
        if not email_cfg.get("aktiv", False) or not email_cfg.get("empfehlungen_aktiv", False):
            return
        empfaenger = email_cfg.get("empfaenger")
        if not empfaenger:
            return

        # BUGFIX + Nachbesserung (2026-07-17, siehe _notify_spot_signal()-
        # Kommentar): dieselben zwei Probleme (rohe Floats statt format_money(),
        # fehlende Risiken/Halte-Kriterium) galten hier identisch.
        hinweis = f"Hinweis: {signal.ausfuehrbarkeit_hinweis}\n" if signal.ausfuehrbarkeit_hinweis else ""
        eigenkapital_eur_text = (
            f" ({format_money(signal.eigenkapitalbedarf_eur)} EUR)"
            if signal.eigenkapitalbedarf_eur is not None else ""
        )
        eigenkapital_deckel_zeile = (
            f"  ({signal.eigenkapital_deckel_hinweis})\n" if signal.eigenkapital_deckel_hinweis else ""
        )
        eigenkapital_zeile = (
            f"Eigenkapitalbedarf: {format_money(signal.eigenkapitalbedarf_usd)} USD{eigenkapital_eur_text}\n"
            f"{eigenkapital_deckel_zeile}"
            if signal.eigenkapitalbedarf_usd is not None else ""
        )
        senkung_zeile = (
            f"Eigenkapital-Nachschuss für Hebel-Senkung: "
            f"{format_money(signal.hebel_senkung_eigenkapital_nachschuss_eur)} EUR\n"
            if signal.hebel_senkung_eigenkapital_nachschuss_eur is not None else ""
        )
        korrektur_zeile = f"({signal.hebel_korrektur_hinweis})\n" if signal.hebel_korrektur_hinweis else ""
        # BUGFIX (2026-07-24, aufgefallen bei der Kontrathese-Uebersetzung, aber
        # unabhaengig davon bestehend): hebel_final ist None bei SCHLIESSEN/
        # TEILVERKAUF/HALTEN - ohne Schutz stand hier woertlich "Hebel: Nonex".
        hebel_zeile = f"{signal.hebel_final:.2f}x" if signal.hebel_final is not None else "-"
        # Kontrathese-Uebersetzung (2026-07-24): Zonen bleiben unveraendert aus
        # dem Original-LLM-Vorschlag (siehe HebelSignal.kontrathese_zu_position-
        # Docstring), aber anders beschriftet - kein neuer Einstieg auf die
        # bestehende Position, sondern der nie ausgefuehrte Gegenrichtungs-
        # Vorschlag, der zur Uebersetzung fuehrte.
        zonen_titel = (
            f"Referenzzonen der Kontrathese (ursprünglicher {signal.kontrathese_llm_richtung}-Vorschlag, "
            "kein neuer Einstieg):"
            if signal.kontrathese_zu_position else "Entry/Stop-Loss/Take-Profit:"
        )
        risiken_text = _formatiere_key_risks(signal)
        halte_kriterium_text = _formatiere_halte_kriterium(signal)
        gegenargument_text = _formatiere_gegenargument(signal)
        forecast_text = _formatiere_forecast(signal)
        risikofaktoren_text = _formatiere_risikofaktoren(signal)
        fazit_text = _formatiere_fazit(signal)
        zai_text = _formatiere_zai_gegenpruefung(signal)
        mindestziel_text = _formatiere_mindestziel(signal)
        zeitpunkt_text = _formatiere_zeitpunkt_lokal(signal.created_at)
        wartezeit_text = ""
        if conn_factory is not None:
            try:
                conn = conn_factory()
                try:
                    wartezeiten = db.get_hebel_wartezeit_stunden_je_paar(conn)
                finally:
                    conn.close()
                stunden = wartezeiten.get((signal.symbol, signal.richtung))
                if stunden is not None:
                    wartezeit_text = f" · Wartezeit seit Erstkandidatur: {stunden:.1f}h"
            except Exception:
                logger.exception("Wartezeit-Berechnung fuer Hebel-E-Mail (%s) fehlgeschlagen", signal.symbol)
        body = (
            f"Richtung: {signal.richtung}, Aktion: {signal.action}\n"
            f"Regime: {signal.regime or 'unbekannt'}\n"
            f"Berechnet: {zeitpunkt_text} · Anbieter: {signal.llm_model or '-'}{wartezeit_text}\n\n"
            f"--- 1. MATHEMATISCH BERECHNET ---\n"
            f"Hebel: {hebel_zeile}\n"
            f"{korrektur_zeile}"
            f"{zonen_titel}\n"
            f"Entry: {format_money(signal.entry_eur_von)}-{format_money(signal.entry_eur_bis)} EUR\n"
            f"Stop-Loss: {format_money(signal.stop_loss_eur_von)}-{format_money(signal.stop_loss_eur_bis)} EUR\n"
            f"Take-Profit: {format_money(signal.take_profit_eur_von)}-{format_money(signal.take_profit_eur_bis)} EUR\n"
            f"{mindestziel_text}"
            f"Geschätzter Liquidationspreis: {format_money(signal.liquidationspreis_geschaetzt_usd)} USD"
            f"{' (' + format_money(signal.liquidationspreis_geschaetzt_eur) + ' EUR)' if signal.liquidationspreis_geschaetzt_eur is not None else ''}\n"
            f"{eigenkapital_zeile}"
            f"{senkung_zeile}"
            f"{hinweis}"
            + f"\n--- 2. LLM-BEWERTUNG (Konfidenz {signal.confidence_pct}%) ---\n"
            f"{signal.short_reasoning or ''}\n\n"
            f"Top-Gründe:\n{_formatiere_top_gruende(signal)}\n\n"
            + (f"{gegenargument_text}\n\n" if gegenargument_text else "")
            + (f"{risiken_text}\n\n" if risiken_text else "")
            + (f"{halte_kriterium_text}\n\n" if halte_kriterium_text else "")
            + (f"{forecast_text}\n" if forecast_text else "")
            + "\n--- 3. KONKLUSION (RISIKOFAKTOREN) ---\n"
            + f"{_RISIKOFAKTOREN_LEGENDE}\n\n"
            + _risikofaktoren_hinweis(signal, risikofaktoren_text)
            + (f"\n\n{fazit_text}" if fazit_text else "")
            + (f"\n\n{zai_text}" if zai_text else "")
            + "\n\nDetails im Hebel-Tab der App. Ausführung manuell über die Bitpanda-App."
        )
        # Liquiditätszonen-Grafik (2026-07-23, Nutzer-Wunsch: nicht nur in der
        # App, auch in der E-Mail) - derselbe Renderer wie ui/hebel_view.py,
        # baut aus dem bereits im Signal gespeicherten Fakt (facts_json) ein
        # PNG mit konkreten Zahlen/Einheiten. None, wenn keine Zone vorliegt
        # oder der aktuelle Kurs nicht ermittelt werden konnte - Mail geht
        # dann ganz normal ohne Bild raus (kein Hard-Fail wegen der Grafik).
        chart_png = None
        try:
            import json as _json
            from ui.liquidity_chart import render_liquiditaetszonen_chart

            facts = _json.loads(signal.facts_json)
            liquiditaetszonen = facts.get("liquiditaetszonen")
            # BUGFIX (2026-07-24, siehe ui/hebel_view.py::_render_liquiditaetszonen_
            # chart()-Kommentar fuer den vollen Root-Cause): denselben Preis wie
            # `kursverlauf` verwenden (zum Erstellungszeitpunkt dieses Signals
            # eingebettet) statt einer separat nachgeladenen Live-Notierung -
            # verhindert eine "Aktueller Kurs"-Linie, die nicht zum Ende der
            # Kursverlauf-Linie passt, spart ausserdem den DB-Zugriff hier
            # komplett ein.
            # BUGFIX (2026-07-25, echter Nutzer-Fund am BTC-Hebel-Signal): die
            # Zonen-/Kursverlauf-Preise im Fakt sind USD-denominiert
            # (liquiditaetszonen_fakt() bekommt price_usd/closes-USD, siehe
            # hebel_pipeline.py), wurden hier aber mit einem EUR-Referenzpreis
            # gemischt und als "EUR" beschriftet - falsche Einheit UND
            # verzerrte Chart-Skalierung. USD durchgaengig statt EUR.
            preis_usd = (facts.get("preis") or {}).get("usd")
            if liquiditaetszonen and preis_usd:
                # Kombianzeige (2026-07-24, Nutzer-Wunsch): zusaetzlich zum
                # Analysezeitpunkt-Preis den LIVE-Preis nachladen (macht bei
                # der E-Mail meist keinen grossen Unterschied, da sie kurz
                # nach der Signal-Erstellung verschickt wird - aber dieselbe
                # Grafik-Funktion wie die App nutzt, daher konsistent
                # mitgegeben). Schlaegt der Abruf fehl, bleibt live_preis_usd
                # None - Chart faellt automatisch auf die reine
                # Analysezeitpunkt-Ansicht zurueck.
                live_preis_usd = None
                if conn_factory is not None:
                    try:
                        conn = conn_factory()
                        try:
                            live_snap = db.get_latest_prices(conn).get(signal.symbol)
                        finally:
                            conn.close()
                        if live_snap is not None:
                            live_preis_usd = live_snap.price_usd
                    except Exception:
                        logger.exception("Live-Kurs-Nachladung für Kombianzeige (%s) fehlgeschlagen", signal.symbol)
                chart_png = render_liquiditaetszonen_chart(
                    liquiditaetszonen, preis_usd, "USD", live_preis=live_preis_usd,
                )
        except Exception:
            logger.exception("Liquiditätszonen-Grafik für %s fehlgeschlagen", signal.symbol)

        # Signal-Stabilitaets-Grafik (2026-07-25, echter NEAR/LINK-Fund) -
        # gleiches Muster wie die Liquiditaetszonen-Grafik oben, eigenstaendiger
        # zweiter Fakt/Renderer. None, wenn keine ausreichende Historie vorlag.
        stabilitaet_png = None
        try:
            import json as _json

            from ui.signal_stabilitaet_chart import render_signal_stabilitaet_chart

            facts = _json.loads(signal.facts_json)
            signal_stabilitaet = facts.get("signal_stabilitaet")
            if signal_stabilitaet:
                stabilitaet_png = render_signal_stabilitaet_chart(signal_stabilitaet)
        except Exception:
            logger.exception("Signal-Stabilitaets-Grafik für %s fehlgeschlagen", signal.symbol)

        inline_images = []
        if chart_png:
            inline_images.append({"png": chart_png, "alt": "Liquiditätszonen-Grafik", "filename": "liquiditaetszonen.png"})
        if stabilitaet_png:
            inline_images.append({"png": stabilitaet_png, "alt": "Signal-Stabilitäts-Grafik", "filename": "signal_stabilitaet.png"})

        send_notification_email(
            f"TradingInfoTool: Hebel {signal.action} {signal.symbol} ({signal.richtung})", body, empfaenger,
            inline_images=inline_images or None,
        )
    except Exception:
        logger.exception("Hebel-Empfehlungs-E-Mail für %s fehlgeschlagen", signal.symbol)


def _notify_multi_asset_signal(signal, watchlist: list, bitpanda_assets: list | None, conn_factory=None) -> None:
    """Analog _notify_spot_signal() fuer Aktien/Rohstoffe/Hedge (2026-07-18,
    siehe agent/multi_asset_batch.py) - 4-Aktionen-Vokabular (KAUFEN/VERKAUFEN/
    HALTEN/NACHKAUFEN, kein TAUSCHEN, siehe REQUIRED_ACTIONS in agent/aktien|
    rohstoff|hedge/analyst.py, identisch in allen dreien). Hedge-Signale haben
    KEIN Bitpanda-Veto (agent/hedge/pipeline.py ruft risk_gate.pre_check() nicht
    auf, siehe dessen Modul-Docstring) - _ist_email_relevantes_asset() bleibt
    trotzdem unveraendert anwendbar, sie prueft nur den allgemeinen Bitpanda-
    Katalog, nicht pipelinespezifische Vetos.

    `conn_factory` (2026-07-22, echter Fund: DBPK/3QSS trotz Override nie
    gemailt) - siehe _ist_email_relevantes_asset()-Docstring fuer den vollen
    Root-Cause."""
    if signal.cash_veto:
        try:
            _notify_cash_veto_warning(signal)
        except Exception:
            logger.exception("Cash-Veto-Warnmail für %s fehlgeschlagen", signal.symbol)

    if signal.action == "HALTEN":
        return
    if not _ist_email_relevantes_asset(signal.symbol, watchlist, bitpanda_assets, conn_factory):
        return
    try:
        import config as config_module
        from api.email_notify import send_notification_email
        from ui.formatting import format_money

        email_cfg = config_module.load_config().get("benachrichtigung", {}).get("email", {})
        if not email_cfg.get("aktiv", False) or not email_cfg.get("empfehlungen_aktiv", False):
            return
        empfaenger = email_cfg.get("empfaenger")
        if not empfaenger:
            return

        positionsgroesse_text = _formatiere_positionsgroesse_und_tranchen(signal)
        risiken_text = _formatiere_key_risks(signal)
        halte_kriterium_text = _formatiere_halte_kriterium(signal)
        gegenargument_text = _formatiere_gegenargument(signal)
        forecast_text = _formatiere_forecast(signal)
        risikofaktoren_text = _formatiere_risikofaktoren(signal)
        fazit_text = _formatiere_fazit(signal)
        # BUGFIX (2026-07-30, Nutzer-Fund am echten 3QSS-Fall): _notify_spot_
        # signal() ruft _formatiere_zai_gegenpruefung() bereits seit dessen
        # Einfuehrung auf - hier fehlte der Aufruf schlicht, obwohl die
        # Z.ai-Ausweitung auf alle 4 Multi-Asset-Batch-Pipelines (Aktien/
        # Rohstoffe/Themen-ETF/Hedge, 2026-07-27) die Daten laengst berechnet
        # und per Re-Fetch (Commit 10) korrekt in `signal` nachlaedt - nur die
        # E-Mail-Vorlage selbst hat den Text nie angehaengt. Betraf alle 4
        # Pipelines, nicht nur Hedge (dort nur zuerst bemerkt).
        zai_text = _formatiere_zai_gegenpruefung(signal)
        mindestziel_text = _formatiere_mindestziel(signal)
        zeitpunkt_text = _formatiere_zeitpunkt_lokal(signal.created_at)
        body = (
            f"Aktion: {signal.action}\n"
            f"Regime: {signal.regime or 'unbekannt'}\n"
            f"Berechnet: {zeitpunkt_text} · Anbieter: {signal.groq_model or '-'}\n\n"
            f"--- 1. MATHEMATISCH BERECHNET ---\n"
            f"Entry: {format_money(signal.entry_eur_von)}-{format_money(signal.entry_eur_bis)} EUR\n"
            f"Stop-Loss: {format_money(signal.stop_loss_eur_von)}-{format_money(signal.stop_loss_eur_bis)} EUR\n"
            f"Take-Profit: {format_money(signal.take_profit_eur_von)}-{format_money(signal.take_profit_eur_bis)} EUR\n"
            f"{mindestziel_text}"
            + (f"{positionsgroesse_text}\n" if positionsgroesse_text else "")
            + f"\n--- 2. LLM-BEWERTUNG (Konfidenz {signal.confidence_pct}%) ---\n"
            f"{signal.short_reasoning or ''}\n\n"
            f"Top-Gründe:\n{_formatiere_top_gruende(signal)}\n\n"
            + (f"{gegenargument_text}\n\n" if gegenargument_text else "")
            + (f"{risiken_text}\n\n" if risiken_text else "")
            + (f"{halte_kriterium_text}\n\n" if halte_kriterium_text else "")
            + (f"{forecast_text}\n" if forecast_text else "")
            + "\n--- 3. KONKLUSION (RISIKOFAKTOREN) ---\n"
            + f"{_RISIKOFAKTOREN_LEGENDE}\n\n"
            + _risikofaktoren_hinweis(signal, risikofaktoren_text)
            + (f"\n\n{fazit_text}" if fazit_text else "")
            + (f"\n\n{zai_text}" if zai_text else "")
            + "\n\nDetails im Signale-Tab der App. Ausführung manuell über die Bitpanda-App."
        )
        send_notification_email(f"TradingInfoTool: {signal.action} {signal.symbol}", body, empfaenger)
    except Exception:
        logger.exception("Multi-Asset-Empfehlungs-E-Mail für %s fehlgeschlagen", signal.symbol)


def spot_mitnahme_job(conn_factory, watchlist_provider, versand=None, heute=None, ordner=None) -> dict:
    """P14 Spot B1 (11.10.2026, Spot §41): Mitnahme x3 je L-Bestand - taeglich 07:10 und beim Start (idempotent).

    Schreibt NUR ``data/spot_betrieb.db`` (Fenster + Vorwaertsprotokoll D7); liest ``holdings`` und ``price_history_ohlc`` nur.
    MAIL nur mit Schalter ``spot_mitnahme_aktiv`` und nur am Betriebsgeraet; je Ausloesung genau einmal (vermerkt nur bei Zustellung),
    mit Wochen-/Tageschart (O45). Haengt NICHT an der angehaltenen Rollen-Kette (Lehre H15). Scheitert nie nach aussen.
    ``versand`` (Pruefstand): Ersatz fuer _sende_hinweismail(betreff, text, bilder) -> bool."""
    aus = {"gelaufen": False}
    try:
        import agent.regel0_groesse as _G
        import agent.regel0_nachlader as _NL
        import agent.spot_mitnahme as _SM

        ordner = ordner or _NL.DATEN_VORGABE
        if versand is None:
            erlaubt, grund = _NL.betrieb_erlaubt(ordner)
            if not erlaubt:
                logger.info("Spot-Mitnahme: uebersprungen - %s", grund)
                aus["grund"] = grund
                return aus
        conn = conn_factory()
        try:
            erg = _SM.lauf(conn, ordner, watchlist_provider(), heute)
            an = _G.spot_mitnahme_aktiv()
            gemailt = []
            if an and erg["faellig"]:
                from agent import betriebslage as _BL
                import agent.indikator_chart as _IC
                btc = dict(_SM.schluesse(conn, "BTC"))
                mit_binance = _BL.mit_binance_spot({f["symbol"] for f in erg["faellig"]}, ordner)   # P16 G4: Spot, nicht Futures
                preise = db.get_latest_prices(conn)
                for f in erg["faellig"]:
                    bf = (btc.get(f["ausloese_tag"]) / btc.get(f["start"])) if btc.get(f["ausloese_tag"]) and btc.get(f["start"]) else None
                    st = conn.execute("SELECT staked_quantity FROM holdings WHERE symbol=?", (f["symbol"],)).fetchone()
                    try:                                             # P22: Verwaesserung als Fakt - scheitert nie nach aussen
                        from agent import verwaesserung as _VW
                        _vw = _VW.fakt(ordner, f["symbol"])["text"]
                    except Exception:                                # noqa: BLE001
                        _vw = None
                    try:                                             # O54: Makro-Lage als Fakt - scheitert nie nach aussen
                        _mk = __import__("agent.makro_lage", fromlist=["zeile_mail"]).zeile_mail()
                    except Exception:                                # noqa: BLE001
                        _mk = None
                    try:                                             # P19: Season-Ampel als Fakt - scheitert nie nach aussen
                        _am = __import__("agent.season_ampel", fromlist=["zeile"]).zeile(ordner)
                    except Exception:                                # noqa: BLE001
                        _am = None
                    b, t = _SM.mail(f, bf, f["symbol"] not in mit_binance, float(st[0]) if st and st[0] else None, _vw, _mk, _am)
                    try:
                        _k = preise.get(f["symbol"]).price_eur if preise.get(f["symbol"]) else None
                        bilder = _IC.bilder_hebel(ordner, f["symbol"], _k)
                    except Exception:                                # noqa: BLE001
                        bilder = []
                    ok = bool((versand or _sende_hinweismail)("TradingInfoTool: " + b, t, bilder or None))
                    if ok:
                        _SM.vermerke_mail(ordner, f["symbol"], f["start"])
                        gemailt.append(f["symbol"])
            logger.info("Spot-Mitnahme: %d L-Bestaende · Fenster neu %d · ausgeloest %d · faellig %d · gemailt %d%s", erg["kreis"],
                        len(erg["angelegt"]) + len(erg["neu_fenster"]), len(erg["ausgeloest"]), len(erg["faellig"]), len(gemailt),
                        "" if an else " (Schalter aus - nur Protokoll)")
            aus.update(gelaufen=True, schalter=an, gemailt=gemailt, **{k: erg[k] for k in ("kreis", "angelegt", "ausgeloest", "faellig")})
        finally:
            conn.close()
    except Exception:                                                # noqa: BLE001
        logger.exception("Spot-Mitnahme: Lauf fehlgeschlagen")
        aus["grund"] = "Ausnahme"
    return aus


def spot_upbit_job(conn_factory, watchlist_provider, versand=None, jetzt=None, ordner=None, http=None) -> dict:
    """P16 Spot B3 (12.10.2026, Spot §47): Upbit-Listing eines L-Bestands als Verkaufsanlass - stuendlich zur Minute 40 (UTC).

    Schreibt NUR ``data/spot_betrieb.db`` (Meldungen, Faelle, Laeufe, Protokoll); liest ``holdings``/``price_history_ohlc`` nur.
    MAIL nur mit Schalter ``spot_upbit_aktiv`` und nur am Betriebsgeraet; je Fall genau einmal (vermerkt nur bei Zustellung), mit
    Wochen-/Tageschart (O45). Eigenstaendig, nicht an der angehaltenen Rollen-Kette (Lehre H15). Scheitert nie nach aussen.
    ``versand``/``http`` (Pruefstand): Ersatz fuer _sende_hinweismail(betreff, text, bilder) -> bool bzw. den Upbit-Abruf."""
    aus = {"gelaufen": False}
    try:
        import agent.regel0_groesse as _G
        import agent.regel0_nachlader as _NL
        import agent.spot_mitnahme as _SM
        import agent.spot_upbit as _SU

        ordner = ordner or _NL.DATEN_VORGABE
        if versand is None:
            erlaubt, grund = _NL.betrieb_erlaubt(ordner)
            if not erlaubt:
                logger.info("Spot-Upbit: uebersprungen - %s", grund)
                aus["grund"] = grund
                return aus
        conn = conn_factory()
        try:
            erg = _SU.lauf(conn, ordner, watchlist_provider(), jetzt, http)
            an = _G.spot_upbit_aktiv()
            gemailt = []
            if an and erg["faellig"]:
                from agent import betriebslage as _BL
                import agent.indikator_chart as _IC
                mit_binance = _BL.mit_binance_spot({f["symbol"] for f in erg["faellig"]}, ordner)   # P16 G4: Spot, nicht Futures
                preise = db.get_latest_prices(conn)
                for f in erg["faellig"]:
                    st = conn.execute("SELECT staked_quantity FROM holdings WHERE symbol=?", (f["symbol"],)).fetchone()
                    vor = [k for d, k in _SM.schluesse(conn, f["symbol"]) if d < f["utc"][:10]]
                    jetzt_usd = preise.get(f["symbol"]).price_usd if preise.get(f["symbol"]) and getattr(preise.get(f["symbol"]), "price_usd", None) else None
                    try:                                             # P22: Verwaesserung als Fakt - scheitert nie nach aussen
                        from agent import verwaesserung as _VW
                        _vw = _VW.fakt(ordner, f["symbol"])["text"]
                    except Exception:                                # noqa: BLE001
                        _vw = None
                    try:                                             # O54: Makro-Lage als Fakt - scheitert nie nach aussen
                        _mk = __import__("agent.makro_lage", fromlist=["zeile_mail"]).zeile_mail()
                    except Exception:                                # noqa: BLE001
                        _mk = None
                    try:                                             # P19: Season-Ampel als Fakt - scheitert nie nach aussen
                        _am = __import__("agent.season_ampel", fromlist=["zeile"]).zeile(ordner)
                    except Exception:                                # noqa: BLE001
                        _am = None
                    b, t = _SU.mail(f, f["symbol"] not in mit_binance, float(st[0]) if st and st[0] else None, jetzt_usd, vor[-1] if vor else None,
                                    _vw, _mk, _am)
                    try:
                        _k = preise.get(f["symbol"]).price_eur if preise.get(f["symbol"]) else None
                        bilder = _IC.bilder_hebel(ordner, f["symbol"], _k)
                    except Exception:                                # noqa: BLE001
                        bilder = []
                    ok = bool((versand or _sende_hinweismail)("TradingInfoTool: " + b, t, bilder or None))
                    if ok:
                        _SU.vermerke_mail(ordner, f["id"], f["symbol"])
                        gemailt.append(f["symbol"])
            logger.info("Spot-Upbit: %s · %d L-Bestaende, ohne KRW %d · Meldungen neu %d · Faelle %d · faellig %d · gemailt %d%s%s",
                        "ok" if erg["ok"] else "FEHLER %s" % erg["fehler"], erg["kreis"], len(erg["ohne_krw"]), erg["neu"], len(erg["faelle"]),
                        len(erg["faellig"]), len(gemailt), " · Startmarke" if erg["startmarke"] else "",
                        "" if an else " (Schalter aus - nur Protokoll)")
            aus.update(gelaufen=True, schalter=an, gemailt=gemailt, **{k: erg[k] for k in ("ok", "kreis", "ohne_krw", "neu", "faelle", "faellig",
                                                                                           "startmarke", "fehler")})
        finally:
            conn.close()
    except Exception:                                                # noqa: BLE001
        logger.exception("Spot-Upbit: Lauf fehlgeschlagen")
        aus["grund"] = "Ausnahme"
    return aus


def spot_abbau_job(conn_factory, watchlist_provider, versand=None, heute=None, ordner=None, http=None) -> dict:
    """P18 Spot B4 (13.10.2026, Spot §48): Abbau-Reihenfolge - taeglich 07:25 und beim Start; gerechnet wird EINMAL je Monatsstichtag
    (ab dem 2., wenn alle Eingaenge den Schluss haben, spaetestens am 5.), danach nur noch die Mail-Lage.

    Schreibt NUR ``data/spot_betrieb.db`` (Stammsaetze, Laeufe, Fuenftel je Bestand, Protokoll); liest Betriebskopie, Umlauf, ``holdings``
    und ``price_history_ohlc`` nur. MAIL nur mit Schalter ``spot_abbau_aktiv`` und nur am Betriebsgeraet; je Stichtag hoechstens EINE
    (vermerkt nur bei Zustellung). Eigenstaendig, nicht an der angehaltenen Rollen-Kette (Lehre H15). Scheitert nie nach aussen.
    ``versand``/``http`` (Pruefstand): Ersatz fuer _sende_hinweismail(betreff, text, bilder) -> bool bzw. den Binance-Abruf."""
    aus = {"gelaufen": False}
    try:
        import agent.regel0_groesse as _G
        import agent.regel0_nachlader as _NL
        import agent.spot_abbau as _SA

        ordner = ordner or _NL.DATEN_VORGABE
        if versand is None:
            erlaubt, grund = _NL.betrieb_erlaubt(ordner)
            if not erlaubt:
                logger.info("Spot-Abbau: uebersprungen - %s", grund)
                aus["grund"] = grund
                return aus
        conn = conn_factory()
        try:
            erg = _SA.lauf(conn, ordner, watchlist_provider(), heute, http)
            an = _G.spot_abbau_aktiv()
            gemailt = False
            fall = _SA.faellig(ordner, erg["stichtag"]) if erg["status"] in ("fertig", "schon") else None
            if an and fall:
                from agent import betriebslage as _BL
                preise = db.get_latest_prices(conn)
                werte = {}
                for r in fall["liste"]:
                    p = preise.get(r[0])
                    werte[r[0]] = (p.price_eur * float(r[9] or 0)) if p and p.price_eur else None
                draussen = {r[0] for r in fall["liste"]} - _BL.mit_binance_spot({r[0] for r in fall["liste"]}, ordner)
                try:                                                 # P22: Verwaesserung am Stichtag als Fakt je Coin
                    _verw = _SA.verw_am_stichtag(ordner, fall["stichtag"], fall["liste"])
                except Exception:                                    # noqa: BLE001
                    _verw = None
                try:                                             # O54: Makro-Lage als Fakt - scheitert nie nach aussen
                    _mk = __import__("agent.makro_lage", fromlist=["zeile_mail"]).zeile_mail()
                except Exception:                                # noqa: BLE001
                    _mk = None
                try:                                                 # P19: Season-Ampel als Fakt - scheitert nie nach aussen
                    _am = __import__("agent.season_ampel", fromlist=["zeile"]).zeile(ordner)
                except Exception:                                    # noqa: BLE001
                    _am = None
                b, t = _SA.mail(fall, werte, draussen, _verw, _mk, _am)
                if bool((versand or _sende_hinweismail)("TradingInfoTool: " + b, t, None)):
                    _SA.vermerke_mail(ordner, erg["stichtag"])
                    gemailt = True
            logger.info("Spot-Abbau: Stichtag %s · %s%s · %d L-Bestaende · Universum %d · unten %s · neu %s%s · gemailt %s%s",
                        erg["stichtag"], erg["status"], (" (%s)" % erg["fehler"]) if erg.get("fehler") else "", erg["kreis"], erg["universum"],
                        ",".join(erg["unten"]) or "-", ",".join(erg["neu"]) or "-",
                        (" · ohne Kurs " + ",".join(erg["fehlend"])) if erg["fehlend"] else "", "ja" if gemailt else "nein",
                        "" if an else " (Schalter aus - nur Protokoll)")
            aus.update(gelaufen=True, schalter=an, gemailt=gemailt, **{k: erg.get(k) for k in ("stichtag", "status", "art", "unten", "neu",
                                                                                               "fehlend", "kreis", "universum", "geholt", "fehler")})
        finally:
            conn.close()
    except Exception:                                                # noqa: BLE001
        logger.exception("Spot-Abbau: Lauf fehlgeschlagen")
        aus["grund"] = "Ausnahme"
    return aus


def asset_lage_job(art: str = "tag", ordner=None, jetzt=None, termine=None, erzwingen: bool = False) -> dict:
    """G19 B2/B4 (E-171, 07.11.2026): Fakt-Sammler der Asset-Karte - ``art`` 'tag' (taeglich 07:45, alle Karten, holt die Termine)
    oder 'signal' (stuendlich :35 UTC, nur Signale ohne Karte, ueber den Schluessel symbol+signalstunde).

    Schreibt NUR ``data/asset_lage.db`` (Protokoll; wie jeder Job bucht der Listener den Lauf in ``job_laeufe``, ein Misfire meldet er
    per Mail, und der FRED-Abruf der Termine vermerkt seinen API-Zustand in ``api_health_status``); liest alle Quellen nur ``mode=ro``. KEINE Mail, KEINE Anzeige (E-171). Laeuft nur mit
    Schalter ``asset_lage_aktiv`` UND am Betriebsgeraet (``regel0_nachlader.betrieb_erlaubt`` - sonst schaltete ein Pull den Desktop mit ein).
    ``erzwingen`` (Pruefstand): Schalter und Geraet uebergehen; ``termine`` ersetzt den FRED-Abruf. Scheitert nie nach aussen."""
    aus = {"gelaufen": False, "art": art}
    try:
        import agent.asset_lage as _AL
        import agent.regel0_groesse as _G
        import agent.regel0_nachlader as _NL

        ordner = ordner or _NL.DATEN_VORGABE
        if not erzwingen:
            if not _G.asset_lage_aktiv():
                aus["grund"] = "Schalter asset_lage_aktiv aus"
                return aus
            erlaubt, grund = _NL.betrieb_erlaubt(ordner)
            if not erlaubt:
                logger.info("Asset-Lage (%s): uebersprungen - %s", art, grund)
                aus["grund"] = grund
                return aus
        erg = _AL.lauf(ordner, art, jetzt, termine=termine)
        logger.info("Asset-Lage (%s): %s Karten%s", art, erg.get("karten"), (" - " + erg["grund"]) if erg.get("grund") else "")
        if erg.get("fehler"):                                       # der Lauf steht mit Fehler im Protokoll (lauf.fehler) - und geht als Fehlermail raus
            logger.warning("Asset-Lage (%s) mit Fehler: %s", art, erg["fehler"])
            _notify_job_failure("asset_lage", "%s: %s" % (art, erg["fehler"]))
        aus.update(gelaufen=True, **erg)
    except Exception as exc:                                         # noqa: BLE001
        logger.exception("Asset-Lage (%s) gescheitert", art)
        _notify_job_failure("asset_lage", "%s: %s" % (art, exc))
        aus["fehler"] = str(exc)
    return aus


def season_ampel_job(conn_factory, versand=None, heute=None, ordner=None, http=None, quellen=None) -> dict:
    """P19 Spot C1 (17.10.2026, Spot §49): Season-Ampel als FAKT - taeglich 07:30 und beim Start (idempotent).

    Schreibt NUR ``data/spot_betrieb.db`` (ampel_tag, ampel_lauf, ampel_meldung); liest Betriebskopie, B4-Stammsatz und die Produktion
    (Fear & Greed) nur. Abrufe: FRED (M2SL, WALCL, WTREGEN, RRPONTSYD ueber ``makro_lage.hole_reihe``) und DefiLlama (ganze Reihe).
    MAIL nur mit Schalter ``season_ampel_aktiv`` (seit E-124 an, regel0_betrieb.yaml) und nur am Betriebsgeraet; je Wechsel der GELTENDEN
    Stufe in eine Stufe mit Handlung genau einmal (vermerkt nur bei Zustellung). Mit Schalter aus wird der Wechsel protokolliert und
    NICHT nachgeholt. Scheitert nie nach aussen. ``versand``/``http``/``quellen`` (Pruefstand): Ersatz fuer Versand bzw. Abrufe."""
    aus = {"gelaufen": False}
    try:
        import agent.regel0_groesse as _G
        import agent.regel0_nachlader as _NL
        import agent.season_ampel as _SA

        ordner = ordner or _NL.DATEN_VORGABE
        if versand is None:
            erlaubt, grund = _NL.betrieb_erlaubt(ordner)
            if not erlaubt:
                logger.info("Season-Ampel: uebersprungen - %s", grund)
                aus["grund"] = grund
                return aus
        conn = conn_factory()
        try:
            erg = _SA.lauf(ordner, conn, heute=heute, http=http, quellen=quellen)
        finally:
            conn.close()
        an = _G.season_ampel_aktiv()
        gemailt = False
        fall = erg.get("faellig")
        if fall:
            if an:
                try:                                                 # A3: Kandidaten aus dem B4-Universum - scheitert nie nach aussen
                    import agent.spot_abbau as _AB
                    _kand = _AB.kandidaten(ordner)
                except Exception:                                    # noqa: BLE001
                    _kand = None
                try:                                                 # O54: Makro-Lage als Fakt - scheitert nie nach aussen
                    _mk = __import__("agent.makro_lage", fromlist=["zeile_mail"]).zeile_mail()
                except Exception:                                    # noqa: BLE001
                    _mk = None
                b, t = _SA.mail(fall, _SA.lade(ordner), (_kand or {}).get("kurz"), _mk)
                if bool((versand or _sende_hinweismail)("TradingInfoTool: " + b, t, None)):
                    _SA.vermerke_mail(ordner, fall["stufe"])
                    gemailt = True
            else:
                _SA.vermerke_ohne_mail(ordner, fall["stufe"])
        logger.info("Season-Ampel: %s · Stufe %s seit %s (Tag %s, %d Tage)%s%s · gemailt %s%s",
                    erg["status"], erg.get("stufe"), erg.get("seit"), erg.get("letzter_tag"), erg.get("tage") or 0,
                    (" · Revision B3 %.4f" % erg["revision_b3"]) if erg.get("revision_b3") else "",
                    (" · Wechsel %s -> %s" % (erg["wechsel"]["von"], erg["wechsel"]["nach"])) if erg.get("wechsel") else "",
                    "ja" if gemailt else "nein", "" if an else " (Schalter aus - nur Anzeige)")
        if erg["status"] == "fehler":
            logger.warning("Season-Ampel: Abruf/Rechnung gescheitert - %s", erg.get("fehler"))
        aus.update(gelaufen=True, schalter=an, gemailt=gemailt, **{k: erg.get(k) for k in ("status", "stufe", "seit", "letzter_tag", "faellig",
                                                                                            "wechsel", "fehler", "revision_b3", "tage")})
    except Exception:                                                # noqa: BLE001
        logger.exception("Season-Ampel: Lauf fehlgeschlagen")
        aus["grund"] = "Ausnahme"
    return aus


def regel0_messstand_job(conn_factory=None, ordner=None, jetzt=None) -> dict:
    """O21 Stufe 1 (17.10.2026, Schritt7 §23.64): misst die 24-h-Ausgaenge der REGEL0-Signale - taeglich 06:50; beim Start nur, wenn er
    heute noch nicht lief (Nachholer wie die anderen Tagesjobs, Diagnose 17.10.: ein Lauf je Tag, der Messstand gilt bis zum naechsten Morgen).

    Schreibt NUR die REGEL0-Ablage (Tabelle ``ausgang``); liest die Stundenkurse nur. Keine Mail. Nur am Betriebsgeraet (wie der
    Stundenjob), von Hand mit ``ordner`` auf einer Kopie. Scheitert nie nach aussen."""
    aus = {"gelaufen": False}
    try:
        import agent.regel0_messstand as _MS
        import agent.regel0_nachlader as _NL

        if ordner is None:
            ordner = _NL.DATEN_VORGABE
            erlaubt, grund = _NL.betrieb_erlaubt(ordner)
            if not erlaubt:
                logger.info("REGEL0-Messstand: uebersprungen - %s", grund)
                aus["grund"] = grund
                return aus
        erg = _MS.lauf(ordner, jetzt)
        st = _MS.stand(ordner, jetzt)
        g = st.get("gesamt") or {}
        logger.info("REGEL0-Messstand: neu %d · gemessen %d · offen %d · ohne Kurse %d · endgueltig %d · gesamt %s Signale an %s Tagen, "
                    "Mittel %s · %s", erg["neu"], erg["ok"], erg["offen"], erg["ohne_kurse"], erg["endgueltig"], g.get("n", 0),
                    g.get("tage", 0), ("%+.2f %%" % (100 * g["mittel"])) if g.get("n") else "-", st.get("befund"))
        if conn_factory is not None:
            try:
                conn = conn_factory()
                try:
                    for t in _MS.trades(conn, ordner):
                        logger.info("REGEL0-Messstand Trade: %s", _MS.trade_text(t))
                finally:
                    conn.close()
            except Exception:                                    # noqa: BLE001
                logger.exception("REGEL0-Messstand: echte Trades nicht lesbar")
        aus.update(gelaufen=True, **erg, befund=st.get("befund"))
    except Exception:                                            # noqa: BLE001
        logger.exception("REGEL0-Messstand: Lauf fehlgeschlagen")
        aus["grund"] = "Ausnahme"
    return aus


HEBEL_WALLET_SPERRE_STUNDEN = 6.0


def _hebel_wallet_lauf(conn_factory, versand=None, jetzt: datetime | None = None) -> dict:
    """P11 (11.10.2026, O36 Schritt B, Plan Schritt 53 G-T): Bitpanda-Hebel-Wallets gegen die offenen ``hebel_positions``.

    NUR LESEND bis auf den Sperrfrist-Vermerk in ``meta`` (``hebel_wallet:<schluessel>``, dasselbe Muster wie die Spot-Meldung
    ``bitpanda_meldung:*``). Logzeile JE LAUF (Kennzeile K-HW-1). Mail nur am Betriebsgeraet, nur fuer Abweichungen, die zwei Laeufe
    in Folge bestehen (Zeitversatz der beiden Quellen), je Abweichung hoechstens alle 6 h. Scheitert nie nach aussen.
    ``versand`` (Pruefstand): Ersatz fuer _sende_hinweismail(betreff, text) -> bool."""
    aus = {"gelaufen": False}
    try:
        import agent.hebel_wallet_abgleich as _HW
        import agent.regel0_nachlader as _NL

        jetzt = jetzt or datetime.now(timezone.utc)
        conn = conn_factory()
        try:
            erg = _HW.pruefe(conn)
            logger.info(_HW.zeile(erg))
            neu = _HW.bestaetigt(erg)
            faellig = []
            for k in neu:
                wert = db.get_meta_wert(conn, "hebel_wallet:%s" % k)
                if not wert or (jetzt - datetime.fromisoformat(wert)).total_seconds() >= HEBEL_WALLET_SPERRE_STUNDEN * 3600:
                    faellig.append(k)
            zugestellt = None
            if faellig:
                if versand is None:
                    erlaubt, grund = _NL.betrieb_erlaubt(_NL.DATEN_VORGABE)
                    if not erlaubt:
                        logger.info("Hebel-Wallet-Abgleich: keine Mail - %s", grund)
                        faellig = []
                if faellig:
                    b, t = _HW.mail(erg, faellig)
                    zugestellt = bool((versand or _sende_hinweismail)("TradingInfoTool: " + b, t))
                    if zugestellt:
                        for k in faellig:
                            db.set_meta_wert(conn, "hebel_wallet:%s" % k, jetzt.isoformat())
            aus.update(gelaufen=True, ok=erg.get("ok"), abweichungen=erg.get("abweichungen"), bestaetigt=neu, gemeldet=faellig,
                       zugestellt=zugestellt)
        finally:
            conn.close()
    except Exception:                                                # noqa: BLE001
        logger.exception("Hebel-Wallet-Abgleich: Lauf fehlgeschlagen")
        aus["grund"] = "Ausnahme"
    return aus


def _hebelfuehrung_lauf(conn_factory, versand=None) -> dict:
    """H15 (09.10.2026, Schritt7 §23.29): die Fuehrung ECHTER Hebelpositionen - im Abgleich-Lauf, nicht in der Rollen-Kette.

    WARUM HIER: `agent/hebelfuehrung.py` wurde bis 09.10. nur in `rollen_lauf` aufgerufen; seit dem Halt der Kette (05.10., E-67)
    lief es nicht - eine offene BTC-Position (3x) hatte keine Fuehrung und keine Warnung. Der Lauf steht jetzt direkt NACH dem
    Abgleich und den Liquidationspreisen und VOR dem Halt der Kette (`spot_kette_angehalten`).

    WAS: alle offenen Positionen fuehren (`HF.lade`, mit der Warnschwelle `liquidations_warnung_abstand`), die NEUEN Meldungen
    (`HF.neue_meldungen`: je Position, Empfehlung, Stufe und Tag) als EINE Mail; vermerkt wird NUR bei Zustellung.
    Doppelte Mails mit einer wieder laufenden Kette verhindert derselbe Schluessel (wer zuerst vermerkt, meldet).

    NUR mit Schalter `hebelfuehrung_aktiv` und NUR am Betriebsgeraet (`betrieb_erlaubt`) - ein laufender Desktop mailt nicht.
    Scheitert nie nach aussen. `versand` (Pruefstand): Ersatz fuer send_notification_email(betreff, text) -> bool."""
    aus = {"gelaufen": False}
    try:
        import agent.hebelfuehrung as _HF
        import agent.regel0_groesse as _G
        import agent.regel0_nachlader as _NL
        try:
            werte = _G.lade()
        except Exception as exc_lade:                                   # noqa: BLE001
            # W-3 S-1 (E-164): eine unlesbare regel0_betrieb.yaml darf die Fuehrung ECHTER Positionen nicht abschalten -
            # mit den Code-Vorgaben weiter (H15 an, Warnschwelle wie Vorgabe), laut im Log.
            werte = dict(_G.VORGABE)
            logger.warning("Hebelfuehrung: regel0_betrieb.yaml nicht lesbar (%s: %s) - H15 laeuft mit den Code-Vorgaben weiter",
                           type(exc_lade).__name__, str(exc_lade)[:160])
        if not werte["hebelfuehrung_aktiv"]:
            aus["grund"] = "Schalter aus"
            return aus
        if versand is None:
            erlaubt, grund = _NL.betrieb_erlaubt(_NL.DATEN_VORGABE)
            if not erlaubt:
                logger.info("Hebelfuehrung: uebersprungen - %s", grund)
                aus["grund"] = grund
                return aus
        conn = conn_factory()
        try:
            trades = _HF.lade(conn, nahe_grenze=werte["liquidations_warnung_abstand"])
            try:                                                 # P11c: laut Bitpanda geschlossen - keine Fuehrung, nur Protokoll
                _zu = _HF.laut_bitpanda_geschlossen(conn)
            except Exception:                                    # noqa: BLE001
                _zu = []
            neu = _HF.neue_meldungen(conn, trades)
            stand = None
            try:
                from agent import hebel_abgleich as _HA
                stand = _HA.positionsstand_zeile(_HA.frische(conn))
            except Exception:                                        # noqa: BLE001
                logger.warning("Hebelfuehrung: Stand des Abgleichs nicht lesbar", exc_info=True)
            mail = _HF.sammel_mail(neu, zeitpunkt=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), positionsstand=stand)
            zugestellt = None
            bilder = []
            if mail:
                # O45 (11.10.2026): je gemeldeter Position Wochen- und Tageschart mit RSI/MACD - KONTEXT, scheitert nie nach aussen
                try:
                    import agent.indikator_chart as _IC
                    for _sym in dict.fromkeys(x["symbol"] for x in neu):
                        _k = next((x.get("kurs_eur") for x in neu if x["symbol"] == _sym), None)
                        bilder += _IC.bilder_hebel(_NL.DATEN_VORGABE, _sym, _k)
                except Exception as exc:                                 # noqa: BLE001
                    logger.warning("Hebelfuehrung: Wochen-/Tageschart gescheitert: %s: %s", type(exc).__name__, exc)
                    bilder = []
                if versand is not None:
                    import inspect as _insp
                    _mit = len(_insp.signature(versand).parameters) >= 3      # Pruefstaende mit (betreff, text) bleiben gueltig
                    zugestellt = bool(versand("TradingInfoTool: " + mail[0], mail[1], bilder) if _mit
                                      else versand("TradingInfoTool: " + mail[0], mail[1]))
                else:
                    import config as config_module
                    from api.email_notify import send_notification_email
                    email_cfg = config_module.load_config().get("benachrichtigung", {}).get("email", {})
                    empfaenger = email_cfg.get("empfaenger") if email_cfg.get("aktiv", False) else None
                    zugestellt = bool(empfaenger) and bool(send_notification_email("TradingInfoTool: " + mail[0], mail[1], empfaenger,
                                                                                   inline_images=bilder or None))
                if zugestellt:
                    _HF.vermerke(conn, neu)
                    conn.commit()
            logger.info("Hebelfuehrung: %d offen%s%s · gemeldet %d%s", len(trades),
                        "".join(" · %s %s Abstand %s" % (x["symbol"], x.get("empfehlung"),
                                                        ("%.1f %%" % (100 * x["abstand_liquidation"])) if x.get("abstand_liquidation") is not None else "?")
                                for x in trades),
                        (" · laut Bitpanda geschlossen (gespeicherte Position veraltet): " + ", ".join(_zu)) if _zu else "",
                        len(neu) if zugestellt else 0, "" if not mail else (" (Mail %s, Charts %d)" % ("zugestellt" if zugestellt else "NICHT zugestellt",
                                                                                         len(bilder))))
            aus.update(gelaufen=True, offen=len(trades), neu=len(neu), mail=mail, zugestellt=zugestellt, laut_bitpanda_geschlossen=_zu,
                       empfehlungen=[(x["symbol"], x.get("empfehlung"), x.get("abstand_liquidation"), x.get("nahe_stufe")) for x in trades])
        finally:
            conn.close()
    except Exception:                                                # noqa: BLE001
        logger.exception("Hebelfuehrung: Lauf fehlgeschlagen")
        aus["grund"] = "Ausnahme"
    return aus


def _refresh_hebel_position_liquidation_prices(conn) -> None:
    """Fuer jede aktuell offene Margin-Position den geschaetzten Liquidationspreis
    mit den ECHTEN verstrichenen Tagen neu berechnen (2026-07-14, Phase 3) -
    entry_preis_eur wird aus positionswert_eur/positionsmenge abgeleitet (kein
    separat gespeicherter Einstandspreis noetig, siehe database/models.py::
    HebelPosition-Docstring). Ohne positionsmenge (z.B. sehr alte/unvollstaendige
    Datensaetze) wird die Position uebersprungen statt eine falsche Schaetzung
    zu zeigen (P-10)."""
    import config as config_module
    from agent.krypto.hebel_risk_gate import estimate_liquidation_price

    sicherheitsmarge_relativ = config_module.load_config()["risiko"]["hebel"]["liquidations_sicherheitsmarge_relativ"]
    now_unix = int(time.time())
    for pos in db.get_open_hebel_positions(conn):
        if not pos.positionsmenge or not pos.positionswert_eur:
            continue
        entry_preis_eur = pos.positionswert_eur / pos.positionsmenge
        hebel = pos.hebel_effektiv or 1.0
        eroeffnet_unix = int(datetime.fromisoformat(pos.eroeffnet_am).timestamp())
        days_held = max(0.0, (now_unix - eroeffnet_unix) / 86400)
        pos.liquidationspreis_geschaetzt_eur = estimate_liquidation_price(
            entry_preis_eur, hebel, pos.richtung, days_held=days_held,
            sicherheitsmarge_relativ=sicherheitsmarge_relativ,
        )
        pos.liquidationspreis_berechnet_am = datetime.now(timezone.utc).isoformat()
        db.upsert_hebel_position(conn, pos)


def hebel_screening_job(
    coingecko_client, kraken_client, conn_factory, watchlist_provider, bitpanda_api_key=None,
    groq_client=None, gemini_client=None, fred_api_key=None,
    mistral_client=None, zai_client=None, openrouter_client=None,
) -> bool:
    """`watchlist_provider` siehe refresh_prices_job()-Docstring (2026-07-23).

    Hebel-Screening (2026-07-14, Phase 1, siehe docs/hebel_positionsformel.md)
    - rein deterministisches Zwei-Zweige-Scoring, KEIN Groq-Aufruf. Ergebnis
    landet in hebel_triggers.

    Seit Phase 3 (Positions-Rekonstruktion) huckepack im selben 15-Min-Takt:
    Bitpanda-Margin-Positions-Sync + Liquidationspreis-Neuberechnung fuer
    offene Positionen (P-8: nur falls bitpanda_api_key gesetzt ist, sonst
    stillschweigend uebersprungen - kein Fehler).

    Seit Phase 5 (Budget-Allocator, siehe docs/budget_queue_design.md)
    zusaetzlich: der zentrale Allocator laeuft im selben Takt und verteilt das
    gemeinsame Tagesbudget ueber Hebel-Kandidaten (dieses Screening),
    Marktscan-Kaufkandidaten UND Spot-Rotation (P-8: nur falls mindestens
    einer von mistral_client/gemini_client/zai_client gesetzt ist, sonst
    uebersprungen).

    **2026-07-17:** Cerebras vollstaendig aus der Fallback-Kette entfernt
    (Mistral hat dessen Rolle uebernommen, siehe Memory
    project_cerebras_free_tier_aenderung_2026-08-16.md - urspruenglich war
    nur die Entfernung zum 2026-08-16 geplant, der Nutzer hat sich aber
    bewusst fuer die sofortige vollstaendige Entfernung entschieden).

    **2026-07-26:** Groq ebenfalls vollstaendig entfernt (reproduzierter Test
    zeigte "413 Payload Too Large" bei 2/3 echten Signal-Payloads - Free-Tier-
    Kontextlimit reicht fuer den inzwischen stark gewachsenen Fakten-Umfang
    pro Signal nicht mehr aus, zudem 0 jemals aufgeloeste Signale in
    provider_performance seit Mistral Prio-1 ist). Mistral/Gemini/Z.ai decken
    die Kette jetzt allein ab."""
    global _HEBEL_ABGLEICH_FEHLER
    if not hebel_screening_lock.acquire(blocking=False):
        logger.info("Hebel-Screening: bereits in Ausführung - übersprungen")
        return False
    watchlist = watchlist_provider()
    _job_started_at["hebel_screening"] = time.monotonic()
    try:
        import config as config_module
        from agent.krypto.hebel_screening import run_hebel_screening

        config_dict = config_module.load_config()
        # ⚠️⚠️ DER SCHALTER SCHALTET NUR DAS SCREENING AB (H-4, 11.09.2026).
        #
        # Hier stand ein `return True`. Dieser Job traegt seit Phase 3 aber
        # zwei Dinge huckepack, die mit dem alten Screening nichts zu tun
        # haben: den Abgleich der ECHTEN Hebelpositionen bei Bitpanda (ohne
        # ihn fuehrt die Hebelfuehrung Positionen, die laengst geschlossen
        # sind, und kennt neue nicht) und den UMLAUF DER ROLLEN-KETTE weiter
        # unten. `hebel_screening.aktiv: false` - naheliegend, sobald die alte
        # Kette beim Rollout stillgelegt wird - haette beides lautlos
        # abgeschaltet: keine Urteile, keine Mails, keine Fehlermeldung.
        # Genutzt wurden `triggers`/`kandidaten` nur fuer die Logzeile.
        if config_dict.get("hebel_screening", {}).get("aktiv", True):
            triggers = run_hebel_screening(conn_factory, watchlist, kraken_client, coingecko_client, config_dict)
            kandidaten = [t for t in triggers if t.ist_kandidat]
            logger.info(
                "Hebel-Screening: %d Assets bewertet, %d Kandidaten (Score >= Schwelle)",
                len(triggers), len(kandidaten),
            )
        else:
            logger.info("Hebel-Screening deaktiviert (config.yaml hebel_screening.aktiv=false) - "
                        "Screening übersprungen; Positionsabgleich und Rollen-Umlauf laufen weiter")

        if bitpanda_api_key:
            from importer.bitpanda_margin_positions import auto_add_unknown_hebel_symbols, sync_hebel_positions

            conn = conn_factory()
            try:
                sync_result = sync_hebel_positions(conn, bitpanda_api_key)
                logger.info(
                    "Hebel-Positions-Sync: %d Transaktionen geladen, %d Positionen aktualisiert, %d neu geschlossen",
                    sync_result.total_transactions_fetched, len(sync_result.positionen_aktualisiert),
                    sync_result.neu_geschlossen,
                )
                _refresh_hebel_position_liquidation_prices(conn)
                # ⚠️ ERST HIER, NACH Abgleich UND Liquidationspreisen: der Stempel
                # sagt ,zuletzt ERFOLGREICH abgeglichen' (2.453-hebelpos). Ein
                # Fehler oben springt in den `except` unten und laesst ihn stehen.
                from agent import hebel_abgleich as _HA
                _HA.stempel_setzen(conn)
                _HEBEL_ABGLEICH_FEHLER = None

                # Klassifikations-Redesign (2026-07-16): offene Positionen auf
                # bisher unbekannten Symbolen automatisch zur Watchlist
                # ergaenzen, sonst wuerden Screening/Preisversorgung/die neue
                # Positions-Prioritaet fuer sie ins Leere laufen.
                try:
                    from api.bitpanda import get_listed_assets
                    # BUGFIX (2026-07-16, live am Notebook gefunden): get_listed_assets()
                    # nimmt eine optionale requests.Session fuer Connection-Reuse entgegen,
                    # KEINEN API-Key (der Bitpanda-Asset-Katalog ist ein oeffentlicher,
                    # unauthentifizierter Endpunkt) - der urspruengliche Aufruf mit
                    # bitpanda_api_key als Positionsargument loeste bei JEDEM Lauf
                    # "AttributeError: 'str' object has no attribute 'get'" aus.
                    neue_symbole = auto_add_unknown_hebel_symbols(
                        conn, watchlist, get_listed_assets(), coingecko_client=coingecko_client,
                    )
                    if neue_symbole:
                        logger.info(
                            "Hebel-Position(en) ohne Watchlist-Eintrag automatisch ergaenzt: %s",
                            ", ".join(neue_symbole),
                        )
                except Exception:
                    logger.exception("Auto-Add unbekannter Hebel-Symbole fehlgeschlagen")
            # ⚠️ EIN BITPANDA-AUSFALL DARF DIE KETTE NICHT MITNEHMEN
            # (19.08.2026, echter Fehlerfall).
            #
            # Dieser try hatte nur ein `finally`. Ein 503 von
            # /v1/wallets/transactions lief damit bis zum aeusseren Handler
            # durch - und `fuehre_umlauf()` weiter unten wurde NIE ERREICHT.
            # Ein Ausfall beim Nachlesen bestehender Brokerpositionen kostete
            # so den KOMPLETTEN Umlauf: keine Urteile, keine Signale, keine
            # Mails. Am 18.08. traf es 04:23, am selben Tag 12:53 erneut.
            #
            # DIE MELDUNG VERSCHLEIERTE ES ZUSAETZLICH: "Job hebel_screening
            # fehlgeschlagen" liest sich wie ein Screening-Problem, und die
            # 60-Minuten-Spamsperre versteckte die naechsten vier Umlaeufe.
            #
            # DER SYNC IST KONTEXT, NICHT DIE ARBEIT. Er liest, was beim
            # Broker offen ist; die Arbeit ist die Urteilskette. Ein
            # fehlender Abgleich soll den Lauf DEGRADIEREN, nicht absagen -
            # dieselbe Regel, nach der Rolle G am 17.08. umgebaut wurde.
            except Exception as exc:                         # noqa: BLE001
                logger.warning(
                    "Hebel-Positions-Abgleich uebersprungen (%s: %s) - die "
                    "Kette laeuft weiter. Bestehende Brokerpositionen sind "
                    "in diesem Umlauf moeglicherweise nicht aktuell.",
                    type(exc).__name__, exc)
                _HEBEL_ABGLEICH_FEHLER = "%s: %s" % (type(exc).__name__, exc)
            finally:
                conn.close()
            # ⚠️⚠️ DEGRADIEREN, ABER NICHT STILL (7d, Nutzerentscheidung 14.09.,
            # Grenze 1 Stunde 15.09.). Die Warnung oben steht je Lauf im Log -
            # ein ANHALTENDER Ausfall bekommt eine Mail.
            _pruefe_hebel_abgleich(conn_factory)
            # P11 (11.10.2026, O36 Schritt B): Bitpanda-Hebel-Wallets gegen hebel_positions - nur lesend, meldet nach 2 Laeufen
            _hebel_wallet_lauf(conn_factory)
            # H15 (09.10.2026): Fuehrung ECHTER Hebelpositionen - hier, direkt nach Abgleich und Liquidationspreisen und VOR dem
            # Halt der Rollen-Kette weiter unten; vorher lief sie nur in der Kette und seit deren Halt (05.10.) gar nicht.
            _hebelfuehrung_lauf(conn_factory)

        # 2026-07-26 (Groq-Entfernung): frueher an "groq_client is not None"
        # gegated, weil Groq urspruenglich die einzige zwingende Voraussetzung
        # war. Jetzt gilt Mistral/Gemini/Zai als Basis (mind. einer muss
        # gesetzt sein) - Groq ist komplett aus der Kette entfernt.
        # 2026-08-09 (C4): openrouter_client gehoert mit ins Gate. Ohne ihn
        # bliebe der Allocator stehen, wenn OpenRouter der EINZIGE konfigurierte
        # Analyst ist - ein Zustand, den der Hard Switch moeglich macht.
        # DER SCHNITT (14.08.2026). Ist Krypto auf die Rollen-Kette umgestellt,
        # laeuft der Allocator fuer diese Klasse NICHT MEHR - sonst gaebe es
        # fuer dasselbe Asset zwei Empfehlungen, und der Nutzer muesste
        # entscheiden, welcher er glaubt. Genau das war der Grund fuer den
        # glatten Schnitt.
        #
        # Der Schalter steht in `config.yaml` unter `rollen_kette.aktiv_fuer`.
        # Vorgabe ist LEER: das blosse Einspielen dieses Codes stellt nichts um.
        #
        # ⚠️⚠️ W-3 S-1 (27.10.2026, E-164): ZUERST der Waechter der Terminmarkt-Frische - die REGEL0 liest `open_interest_snapshot`
        # (LLM-Block). Er stand im Zweig der alten Kette und haette bei deren Stilllegung gefehlt. DANACH die feste Sperre: kein
        # Umlauf, kein Allocator - unabhaengig von regel0_betrieb.yaml und `aktiv_fuer`. Abgleich, Wallet und H15 liefen oben.
        _pruefe_terminmarkt_frische(conn_factory, watchlist)
        from scheduler import rollen_job as _RJ_s1
        if _RJ_s1.alte_kette_stillgelegt():
            logger.info("Alte Spot-Kette STILLGELEGT (W-3 S-1, E-164) - kein Umlauf, kein Allocator; Abgleich und H15 liefen, "
                        "die REGEL0 laeuft weiter.")
            return True        # der Job ist gelaufen; `finally` gibt die Sperre frei
        from scheduler.rollen_job import bedient_neue_kette
        # `config_dict` heisst die Variable in diesem Gueltigkeitsbereich -
        # nachgesehen, nicht geraten.
        # IRGENDEINE GRUPPE GENUEGT (15.08.2026) - vorher stand hier fest
        # "krypto". Solange nur Krypto umgestellt war, machte das keinen
        # Unterschied; ab dem Vollumstieg schon: waere Krypto eines Tages
        # abgeschaltet und Aktien nicht, liefe der Umlauf gar nicht mehr an -
        # lautlos, denn der Allocator uebernaehme wieder.
        #
        # WELCHE GRUPPE DANN WIRKLICH LAEUFT, entscheidet `fuehre_umlauf`
        # ohnehin je Gruppe. Diese Zeile ist nur die Frage, ob ueberhaupt
        # etwas umgestellt ist.
        from agent import assetklassen as _AK2

        if any(bedient_neue_kette(g, config_dict)
               for g in {g for g, _, _ in _AK2.laeufe()}):
            # UND SIE LAEUFT AUCH WIRKLICH. Die erste Fassung hat den alten Weg
            # nur UEBERSPRUNGEN - der Schalter haette damit gar nichts laufen
            # lassen, und zwar lautlos: kein Fehler, keine Signale, kein Grund.
            # Gefunden beim Umlegen selbst.
            from scheduler.rollen_job import betriebsart_aus_config, fuehre_umlauf
            # DER VERBRAUCHER PRUEFT SEINE EINGABE (Schritt 54): sind die
            # Terminmarkt-Daten ausgefallen, kommt eine Mail - hier und nicht im
            # Sammeljob, der sonst mit dem Bewachten ausfiele.
            # W-3 S-1 (E-164): der Aufruf steht jetzt VOR der Verzweigung (oben), damit er auch ohne alte Kette laeuft.
            art = betriebsart_aus_config(config_dict)
            logger.info(
                "Budget-Allocator uebersprungen - die umgestellten Bereiche "
                "laufen ueber die Rollen-Kette (%s). Eine Klasse, eine Kette.",
                art)
            # EIN UMLAUF UEBER ALLE UMGESTELLTEN BEREICHE, nicht eine feste
            # Liste ("spot", "hebel"). Welche Bereiche es gibt, steht in
            # `assetklassen.laeufe()`; welche umgestellt sind, in der
            # Konfiguration. Jede Gruppe ist einzeln geschuetzt.
            #
            # ALLE TOEPFE UEBERGEBEN, nicht einen Client: welcher dran ist,
            # entscheidet das Restkontingent, und diese Entscheidung gehoert an
            # EINE Stelle (`rollen_job.waehle_client`).
            # R-4 (E-51, 03.10.2026): die Rollen-Kette ANHALTEN, ohne den alten Weg freizugeben - dieser Zweig bleibt der
            # "umgestellt"-Zweig, der Budget-Allocator laeuft also weiterhin NICHT. Der Grund steht im Log, kein stiller Halt.
            from agent import regel0_groesse as _R0G_spot
            if _R0G_spot.spot_kette_angehalten():
                logger.info("Rollen-Kette ANGEHALTEN (regel0_betrieb.yaml spot_kette_angehalten) - kein Umlauf; "
                            "der alte Weg bleibt aus, die REGEL0 laeuft weiter.")
                return True        # der Job ist gelaufen (wie am Ende der Funktion); `finally` gibt die Sperre frei
            fuehre_umlauf(
                conn_factory=conn_factory, config=config_dict,
                clients={"gemini": gemini_client,
                         "openrouter": openrouter_client,
                         # Ein Topf, den niemand uebergibt, wird uebersprungen
                         # (`waehle_client` prueft auf None). Die Kette zu
                         # erweitern und den Client zu vergessen waere eine
                         # Reaktivierung, die nur auf dem Papier stattfindet.
                         "groq": groq_client},
                zai_client=zai_client, betriebsart=art)
        elif any(c is not None for c in (mistral_client, gemini_client, zai_client, openrouter_client)):
            # ⚠️ HIER GAB ES BIS ZUM 28.08.2026 GAR KEINE MELDUNG. Dieser Zweig
            # laeuft genau dann, wenn KEINE Gruppe umgestellt ist - der
            # vollstaendige Rueckfall auf den alten Weg, und er war im Log
            # unsichtbar. Dieselbe Liste wie an der Batch-Naht.
            from scheduler.rollen_job import warne_alter_weg as _warne2
            _warne2(logger, "Budget-Allocator", ())
            from agent.krypto.budget_allocator import run_budget_allocator

            # E-Mail-Latenz-Fix (2026-07-23, echter Fund: ein einzelner Batch mit
            # 38 Kandidaten hing 18+ Minuten an langsamen/timeoutenden externen
            # Abrufen fest - da die Benachrichtigung bisher erst NACH vollstaendigem
            # Abschluss von run_budget_allocator() ausgeloest wurde, blieben laengst
            # fertige echte Signale (NEAR/SUI/VIRTUAL) ohne jede E-Mail haengen).
            # bitpanda_assets wird bewusst NICHT vorab, sondern lazy beim ersten
            # tatsaechlichen Signal geholt (haeufigster Fall: ein ganzer Zyklus
            # erzeugt gar kein echtes Signal, dann entfaellt der API-Call komplett -
            # identisches Verhalten wie vorher, nur zeitlich vorgezogen) und dann
            # fuer den Rest DIESES Laufs wiederverwendet (kein Mehrfach-Abruf je
            # Kandidat).
            bitpanda_assets_state = {"geholt": False, "wert": None}

            def _on_signal_ready(schluessel: str, ergebnis) -> None:
                if not bitpanda_assets_state["geholt"]:
                    try:
                        from api.bitpanda import get_listed_assets

                        bitpanda_assets_state["wert"] = get_listed_assets()
                    except Exception as exc:
                        bitpanda_assets_state["wert"] = None
                        logger.info("Bitpanda-Listing-Abruf für Empfehlungs-E-Mails fehlgeschlagen: %s", exc)
                    bitpanda_assets_state["geholt"] = True
                bitpanda_assets = bitpanda_assets_state["wert"]
                if schluessel.startswith("hebel:"):
                    if zai_client is not None:
                        # Begrenzte Wartezeit auf die Z.ai-Gegenpruefung in
                        # einem EIGENEN Thread (2026-07-26, Nutzer-Entscheidung
                        # gegen die Standard-Empfehlung "nur GUI") - siehe
                        # _sende_hebel_email_mit_zai_wartezeit()-Docstring.
                        # Blockiert NICHT diesen Callback/den Allocator-Loop,
                        # andere Kandidaten im selben Batch werden weiterhin
                        # sofort benachrichtigt (E-Mail-Latenz-Fix bleibt intakt).
                        threading.Thread(
                            target=_sende_hebel_email_mit_zai_wartezeit,
                            args=(ergebnis, watchlist, bitpanda_assets, conn_factory),
                            daemon=True,
                        ).start()
                    else:
                        _notify_hebel_signal(ergebnis, watchlist, bitpanda_assets, conn_factory)
                elif schluessel.startswith("spot:"):
                    if zai_client is not None:
                        # Analog zum Hebel-Zweig oben (2026-07-28, Nachtrag -
                        # echter Nutzer-Fund: Spot hatte bislang KEINEN Warte-
                        # oder Re-Fetch-Mechanismus, siehe _sende_spot_email_
                        # mit_zai_wartezeit()-Docstring). Eigener Hintergrund-
                        # Thread, blockiert andere Kandidaten im selben Batch
                        # nicht.
                        threading.Thread(
                            target=_sende_spot_email_mit_zai_wartezeit,
                            args=(ergebnis, watchlist, bitpanda_assets, conn_factory),
                            daemon=True,
                        ).start()
                    else:
                        _notify_spot_signal(ergebnis, watchlist, bitpanda_assets, conn_factory)
                elif schluessel.startswith("marktscan:"):
                    # Mail 1 (2026-07-30, schliesst eine bisher bestehende Luecke):
                    # dieser Zweig fehlte bisher komplett - `on_signal_ready()`
                    # feuerte fuer Marktscan-Tier2-Writeups schon seit dem E-Mail-
                    # Latenz-Fix (2026-07-23), landete aber nie in einem Dispatcher-
                    # Zweig. Kein Z.ai-Wartemechanismus noetig (Marktscan-Writeups
                    # nutzen Z.ai nicht in der Fallback-Kette, siehe budget_
                    # allocator.py Tier-2-Kommentar).
                    _notify_marktscan_writeup(ergebnis, config_dict)

            allocation = run_budget_allocator(
                conn_factory, watchlist, coingecko_client, kraken_client,
                fred_api_key, config_dict, gemini_client=gemini_client, mistral_client=mistral_client,
                zai_client=zai_client, on_signal_ready=_on_signal_ready,
                openrouter_client=openrouter_client,
            )
            logger.info(
                "Budget-Allocator: Hebel %d, Marktscan %d, Spot %d verarbeitet, %d fehlgeschlagen, "
                "Calls je Anbieter %s, Budget erschöpft: %s",
                len(allocation.hebel_verarbeitet), len(allocation.marktscan_verarbeitet),
                len(allocation.spot_verarbeitet), len(allocation.fehlgeschlagen),
                dict(allocation.calls_verbraucht) or "keine",
                dict(allocation.budget_erschoepft) or "keiner",
            )
        else:
            logger.info(
                "Budget-Allocator übersprungen (kein Mistral-/Gemini-/OpenRouter-/Z.ai-Client konfiguriert)")
    except Exception as exc:
        logger.exception("Hebel-Screening fehlgeschlagen")
        _notify_job_failure("hebel_screening", f"Hebel-Screening fehlgeschlagen: {exc}")
    finally:
        hebel_screening_lock.release()
        _job_started_at.pop("hebel_screening", None)
    return True


def multi_asset_batch_job(
    conn_factory, watchlist_provider, coingecko_client, gemini_client=None, mistral_client=None,
    zai_client=None, openrouter_client=None,
) -> bool:
    """Multi-Asset-Batch (2026-07-18, siehe agent/multi_asset_batch.py Modul-
    Docstring fuer die volle Architektur-Begruendung) - automatische Signal-
    Erzeugung fuer Aktien/Rohstoffe/Hedge, bisher nur manuell per Klick
    erreichbar. P-8: nur aktiv, wenn mindestens einer von mistral_client/
    gemini_client gesetzt ist (gleiches Muster wie hebel_screening_job();
    Groq 2026-07-26 vollstaendig entfernt, siehe dortige Begruendung).
    `zai_client` (Nachtrag, Ausweitung der Z.ai-Gegenpruefung auf alle
    Assetklassen) allein aktiviert den Batch NICHT - ohne Mistral/Gemini
    gaebe es keine primaere Analyse und damit keine Fakten fuer Z.ai.
    `watchlist_provider` siehe refresh_prices_job()-Docstring (2026-07-23)."""
    if not multi_asset_batch_lock.acquire(blocking=False):
        logger.info("Multi-Asset-Batch: bereits in Ausführung - übersprungen")
        return False
    watchlist = watchlist_provider()
    _job_started_at["multi_asset_batch"] = time.monotonic()
    try:
        # DER SCHNITT GILT AUCH HIER (15.08.2026) - er tat es bis heute NICHT.
        #
        # GEFUNDEN BEI DER GEGENPRUEFUNG ZUM VOLLUMSTIEG. `bedient_neue_kette`
        # stand an genau EINER Stelle, in `hebel_screening_job`, und dort fest
        # auf "krypto". Dieser Job hier - der Aktien, Rohstoffe, Themen-ETF und
        # die Absicherung bedient - kannte den Schnitt gar nicht.
        #
        # `aktiv_fuer` auf alle sechs zu setzen haette damit nicht umgestellt,
        # sondern VERDOPPELT: die Rollen-Kette im 15-Minuten-Takt und dieser
        # Batch um 9 und 19 Uhr, beide auf dieselben Symbole, beide mit
        # Modellaufrufen und beide mit Mail. Genau der Parallelbetrieb, den der
        # Nutzer am 13.08. ausgeschlossen hat: "das aktuelle System ist tot und
        # wir stellen in einem Zug und mit glattem Schnitt um."
        #
        # GEPRUEFT WIRD JE GRUPPE, nicht pauschal: solange EINE der vier noch
        # auf der alten Kette steht, laeuft der Batch fuer sie weiter.
        from scheduler import rollen_job as _RJ_s1b
        if _RJ_s1b.alte_kette_stillgelegt():                # W-3 S-1 (E-164): fest gesperrt, unabhaengig von `aktiv_fuer`
            logger.info("Multi-Asset-Batch uebersprungen - alte Kette STILLGELEGT (W-3 S-1, E-164).")
            return True
        import config as _cfgm
        from agent import assetklassen as _AK
        from scheduler.rollen_job import bedient_neue_kette as _neu

        _cfg = _cfgm.load_config()
        _meine = {"aktien", "rohstoffe", "themen_etf", "hedge"}
        _offen = sorted(g for g in _meine if not _neu(g, _cfg))
        if not _offen:
            logger.info(
                "Multi-Asset-Batch uebersprungen - alle vier Bereiche laufen "
                "ueber die Rollen-Kette. Eine Klasse, eine Kette.")
            return True
        # ⚠️ WARNUNG, NICHT INFO (28.08.2026). Hier lief der alte Weg an, und
        # die Meldung hatte dieselbe Stufe wie "uebersprungen" - im Log war ein
        # Rueckfall vom Normalbetrieb nicht zu unterscheiden. Die Liste dessen,
        # was dann fehlt, steht in `rollen_job.VERLUST_IM_RUECKFALL`.
        from scheduler.rollen_job import warne_alter_weg as _warne
        _warne(logger, "Multi-Asset-Batch", _offen)
        # 2026-08-09 (C4): openrouter_client gehoert mit ins Gate - sonst
        # stuende der Batch still, wenn OpenRouter der einzige konfigurierte
        # Analyst ist.
        if mistral_client is None and gemini_client is None and openrouter_client is None:
            logger.info(
                "Multi-Asset-Batch übersprungen (kein Mistral-/Gemini-/OpenRouter-Client konfiguriert)")
            return True

        import config as config_module
        from agent.multi_asset_batch import run_multi_asset_batch

        config_dict = config_module.load_config()
        result = run_multi_asset_batch(
            conn_factory, watchlist, coingecko_client, config_dict,
            gemini_client=gemini_client, mistral_client=mistral_client, zai_client=zai_client,
            openrouter_client=openrouter_client,
        )
        # Nachhol-Mechanismus (2026-07-30, siehe multi_asset_batch_catchup_if_missed()):
        # erst NACH erfolgreichem Abschluss von run_multi_asset_batch() gesetzt - bricht
        # der Prozess vorher ab (z.B. Neustart mitten im Batch, echter Fall 29.07.),
        # bleibt der alte Zeitstempel stehen und der naechste Start holt den Termin nach.
        last_run_conn = conn_factory()
        try:
            db.set_multi_asset_batch_last_run_iso(last_run_conn, datetime.now().isoformat())
        finally:
            last_run_conn.close()
        # `budget_erschoepft` steht seit 2026-08-09 (C3) mit in der Zeile - der
        # Krypto-Allocator loggt es laengst, hier fehlte es. Ein Feld zu fuellen,
        # das niemand liest, waere eine stille Attrappe; und eine UEBERSPRUNGENE
        # Stufe ist von aussen sonst nicht von einer GESCHEITERTEN zu
        # unterscheiden.
        logger.info(
            "Multi-Asset-Batch: %d verarbeitet, %d fehlgeschlagen, %d Cooldown-uebersprungen, "
            "%d wegen Schwerpunkt vorgezogen, Calls je Anbieter %s, Budget erschöpft: %s",
            len(result.verarbeitet), len(result.fehlgeschlagen), result.uebersprungen_cooldown,
            result.vorgezogen_schwerpunkt,
            dict(result.calls_verbraucht) or "keine",
            dict(result.budget_erschoepft) or "keiner",
        )
        if result.ergebnis_objekt:
            try:
                from api.bitpanda import get_listed_assets

                bitpanda_assets = get_listed_assets()
            except Exception as exc:
                bitpanda_assets = None
                logger.info("Bitpanda-Listing-Abruf für Multi-Asset-Empfehlungs-E-Mails fehlgeschlagen: %s", exc)
            for signal in result.ergebnis_objekt.values():
                # Wartemechanismus statt reinem Re-Fetch (2026-07-31, Nachtrag -
                # echter Fund: eine S&P-Hedge-VERKAUFEN-E-Mail hatte trotz
                # unbedingtem Z.ai-Aufruf gar keine Z.ai-Zeilen, siehe
                # _sende_multi_asset_email_mit_zai_wartezeit()-Docstring fuer
                # die volle Begruendung. Eigener Hintergrund-Thread pro Signal
                # (wie bei Hebel/Spot in _on_signal_ready()) blockiert die
                # anderen Signale in dieser Schleife NICHT - sie startet nur
                # Threads und kehrt sofort zurueck, der E-Mail-Latenz-Fix
                # bleibt dadurch unberuehrt.
                if zai_client is not None:
                    threading.Thread(
                        target=_sende_multi_asset_email_mit_zai_wartezeit,
                        args=(signal, watchlist, bitpanda_assets, conn_factory),
                        daemon=True,
                    ).start()
                else:
                    _notify_multi_asset_signal(signal, watchlist, bitpanda_assets, conn_factory)
    except Exception as exc:
        logger.exception("Multi-Asset-Batch fehlgeschlagen")
        _notify_job_failure("multi_asset_batch", f"Multi-Asset-Batch fehlgeschlagen: {exc}")
    finally:
        multi_asset_batch_lock.release()
        _job_started_at.pop("multi_asset_batch", None)
    return True


def _log_job_event(event) -> None:
    """U-12-Minimalfix (2026-07-09): jeder Job faengt seine eigenen Exceptions
    bereits selbst ab (siehe *_job()-Funktionen oben) - dieser Listener ist die
    zweite Verteidigungslinie fuer alles, was DENNOCH bis zum Scheduler durchschlaegt
    (z.B. ein Bug im Job-Wrapper selbst), UND faengt zusaetzlich verpasste Laeufe ab
    (EVENT_JOB_MISSED - z.B. wenn der Rechner zur geplanten Zeit im Standby war),
    was bisher komplett unsichtbar blieb.

    ## ⚠️⚠️⚠️ S-3 (11.09.2026): JEDER ERFOLGREICHE LAUF WIRD VERMERKT

    DER BEFUND. Von 21 geplanten Jobs hinterliessen nur SECHS eine Spur in
    `job_laeufe` - und die sechs nicht aus Ueberwachungsgruenden, sondern
    weil sie einen NACHHOLER brauchen (`merke_joblauf` wurde dafuer
    gebaut). Fuer `refresh_prices`, `refresh_history`, `marktscan`,
    `hebel_screening` und elf weitere war nach einem Ausfall NICHT
    feststellbar, wann sie zuletzt liefen - also auch nicht, was gefehlt
    hat.

    ⚠️ WARUM HIER UND NICHT ALS 15 EINZELAUFRUFE. Das Projekt kennt die
    Lehre: *drei Kopien laufen garantiert auseinander.* Fuenfzehn
    Aufrufe von Hand einzustreuen heisst, beim naechsten neuen Job einen
    zu vergessen - und genau dieser waere dann der unsichtbare. Der
    Listener sieht JEDEN Lauf, auch kuenftige.

    ⚠️ ER DARF NIEMALS WERFEN. Ein Listener, der stolpert, stoert den
    Scheduler - und zwar bei jedem Job. Deshalb ein breiter Fang und
    eine Meldung nur auf DEBUG: dass die Buchhaltung klemmt, ist kein
    Grund, die Arbeit anzuhalten (dieselbe Linie wie `merke_joblauf`
    selbst).
    """
    if getattr(event, "code", None) == EVENT_JOB_EXECUTED:
        if _conn_factory_ref is None:
            return
        try:
            _c = _conn_factory_ref()
            try:
                db.merke_joblauf(_c, event.job_id)
            finally:
                _c.close()
        except Exception:                                    # noqa: BLE001
            logger.debug("Joblauf %s nicht vermerkt", event.job_id,
                         exc_info=True)
        return
    if event.exception:
        logger.error("Scheduler-Job '%s' fehlgeschlagen (unbehandelt): %s", event.job_id, event.exception)
        _notify_job_failure(event.job_id, f"Unbehandelter Fehler im Job-Wrapper: {event.exception}")
    else:
        logger.warning("Scheduler-Job '%s' verpasst (Misfire)", event.job_id)
        _notify_job_failure(event.job_id, _misfire_text(event))


def _history_job_sofort(history_stale: bool) -> bool:
    """Soll refresh_history gleich nach dem Start laufen? Bei veralteter Historie (Nachholen) - und mit Schalter
    `coingecko_kurshistorie` AUS immer (E-214 B1: er holt dann nichts und leert price_history am Betriebsgeraet, statt erst
    24 h nach dem Neustart)."""
    import api.history as _AH
    return bool(history_stale) or not _AH.aktiv()


def _history_data_is_stale(conn, watchlist) -> bool:
    """Betriebssicherheit (2026-07-12): staleness-bewusster Vorab-Check fuer den
    sofortigen ersten refresh_history-Lauf nach einem Neustart - vermeidet einen
    vollen Asset-Refresh (CoinGecko-Kontingent) bei JEDEM Neustart, holt einen
    echten Rueckstand (z.B. nach laengerer Downtime) aber trotzdem sofort nach,
    statt bis zu 24 Std. auf den naechsten Intervall-Takt zu warten. Ein einzelnes
    stalles Asset genuegt, weil der Job ohnehin alle Assets in einem Lauf
    aktualisiert. Bei einem Fehler im Check selbst (z.B. DB-Problem) sicherer
    Default False - kein unbeabsichtigter sofortiger Kontingent-Verbrauch.

    E-214 B1 (02.12.2026): mit Schalter `coingecko_kurshistorie` AUS immer False - sonst saehe der Watchdog die leere Tabelle
    alle 15 min als veraltet und setzte jedes Mal einen Nachhollauf an (Gegenpruefung 02.12.)."""
    try:
        import api.history as _AH
        if not _AH.aktiv():
            return False
        for asset in watchlist:
            if asset.coingecko_id is None:
                continue
            if staleness.is_history_stale(db.get_last_history_date(conn, asset.coingecko_id)):
                return True
        return False
    except Exception:
        logger.exception("Staleness-Check fuer Kurs-Historie fehlgeschlagen - kein Sofort-Lauf ausgeloest")
        return False


def _preis_daten_veraltet(conn, watchlist) -> tuple[int, int]:
    """(veraltete Preise, geprueft) - PUNKT 1 der Untersuchung vom 12.08.

    WARUM ES DAS BISHER NICHT GAB. Der Staleness-Watchdog prueft seit 23.07.
    die Kurs-Historie und die Kraken-OHLC-Reihen. Den PREIS-CACHE prueft er
    nicht - und genau der ist am 19.07. stehengeblieben. Am 21.07. wurden
    daraufhin 42 von 42 Assets am P-10-Gate abgewiesen, kein einziger
    LLM-Aufruf fand statt, und niemand hat es gemerkt.

    Das ist derselbe Vorfall wie der, der den Watchdog ueberhaupt ausgeloest
    hat (siehe STALENESS_RECHECK_INTERVAL_MINUTES: 390 Signale in einer Nacht).
    Damals wurde die Historie abgesichert - der Preis-Cache blieb offen.

    Anders als bei Historie und OHLC wird hier GEZAEHLT statt beim ersten
    Treffer abgebrochen: ob ein Asset veraltet ist oder alle, ist der
    Unterschied zwischen einem Einzelausfall und einem Totalausfall, und nur
    der zweite rechtfertigt eine Nachricht."""
    try:
        preise = db.get_latest_prices(conn)
        veraltet = gesamt = 0
        # E-207: ein WERTPAPIER ohne eindeutige Bitpanda-Zuordnung bekommt aus dem Kursjob nie
        # einen Kurs (dort gibt es fuer Wertpapiere keinen Rueckfall) - ein Neustoss aendert nichts.
        # Krypto bleibt gezaehlt: fuer sie liefern OKX/CoinGecko, ein Neustoss kann helfen.
        import api.bitpanda_kurse as _BK
        _bekannt = _BK.ohne_zuordnung(conn)
        for asset in watchlist:
            schnappschuss = preise.get(asset.symbol)
            if (asset.symbol in _bekannt and not _BK.ist_krypto(asset)
                    and (schnappschuss is None or staleness.is_price_stale(schnappschuss.fetched_at))):
                continue
            gesamt += 1
            if schnappschuss is None or staleness.is_price_stale(schnappschuss.fetched_at):
                veraltet += 1
        return veraltet, gesamt
    except Exception:
        logger.exception("Staleness-Check fuer den Preis-Cache fehlgeschlagen")
        return 0, 0


# PUNKT 2: ein Lauf, der ALLES abweist, ist eine Meldung wert.
#
# Bisher war ein Lauf ohne Signale von einem Lauf ohne Gelegenheiten nicht zu
# unterscheiden - beides ist Stille. Genau deshalb blieb der 21.07. unsichtbar.
# Gemeldet wird NUR der Totalausfall, und nur einmal je Sperrfrist: eine
# Nachricht, die bei jedem einzelnen veralteten Asset feuert, wird nach drei
# Tagen weggeklickt und ist dann auch still.
DATENAUSFALL_SPERRE_MINUTEN = 180
_datenausfall_zuletzt: float | None = None
# ⚠️ NACHPRUEFUNG VOR DER MAIL (NB-Export 29.10.2026, Nutzer: *"ok A wie empfohlen"*). Am 28.10. fiel das Netz am NB von 08:18 bis
# 08:36 aus. Der Waechter fand um 08:48:06 alle 62 Preise veraltet, stiess den Nachhol-Lauf an - der war um 08:48:07 erfolgreich
# (46/62) - und meldete um 08:48:08 trotzdem "alle Kurse veraltet". `modify_job` startet den Lauf in einem anderen Thread; die
# Mail wartete nicht auf ihn. Jetzt prueft ein einmaliger Job nach dieser Frist NEU, und nur wenn dann noch alles veraltet ist,
# geht die Mail raus. Ein echter Ausfall wird so hoechstens drei Minuten spaeter gemeldet, ein kurzer gar nicht.
DATENAUSFALL_NACHPRUEFUNG_MINUTEN = 3


def datenausfall_nachpruefung_job(conn_factory, watchlist_provider) -> None:
    """Einmaliger Job, vom Waechter angesetzt: nach dem Nachhol-Lauf neu pruefen, erst dann melden."""
    conn = conn_factory()
    try:
        veraltet, gesamt = _preis_daten_veraltet(conn, watchlist_provider())
    finally:
        conn.close()
    if veraltet < gesamt or gesamt < 3:
        logger.info("Datenausfall-Nachpruefung: nach dem Nachhol-Lauf %d von %d Preisen veraltet - kein Totalausfall mehr, "
                    "keine Meldung", veraltet, gesamt)
        return
    if _melde_datenausfall(veraltet, gesamt):
        logger.warning("Datenausfall gemeldet: %d von %d Preisen veraltet (auch nach dem Nachhol-Lauf)", veraltet, gesamt)


def _melde_datenausfall(veraltet: int, gesamt: int) -> bool:
    """True, wenn eine Nachricht rausging."""
    global _datenausfall_zuletzt
    if gesamt < 3 or veraltet < gesamt:
        return False
    if (_datenausfall_zuletzt is not None
            and time.monotonic() - _datenausfall_zuletzt < DATENAUSFALL_SPERRE_MINUTEN * 60):
        return False

    text = chr(10).join([
        f"Fuer ALLE {gesamt} beobachteten Werte ist der zuletzt gespeicherte "
        f"Preis aelter als {staleness.PRICE_STALE_THRESHOLD_MINUTES} Minuten.",
        "",
        "Was das heisst: die Analyse laeuft nicht. Das Datenqualitaets-Gate "
        "weist jeden Wert ab, bevor ein Modell ueberhaupt gefragt wird - "
        "richtig so, aber es entstehen keine Signale.",
        "",
        "Ohne diese Nachricht waere das nicht zu erkennen: ein Lauf ohne "
        "Signale sieht aus wie ein Lauf ohne Gelegenheiten.",
        "",
        "Ein Nachhol-Lauf fuer die Kursabfrage ist automatisch angestossen. "
        "Kommt diese Nachricht erneut, hakt die Quelle selbst (CoinGecko-"
        "Kontingent, Netz, API-Schluessel).",
    ])
    # ⛔⛔ REPARIERT 02.10.2026: hier stand `config_module.get_config()` - die
    # Funktion gibt es nicht. Der Empfaenger war damit IMMER None, die Mail
    # scheiterte, und die Funktion meldete trotzdem True. Jetzt ueber den
    # gemeinsamen Helfer `_sende_hinweismail` (richtiger Schluessel
    # `email.empfaenger`, Schalter `email.aktiv`, True NUR bei echtem Versand).
    # Die Sperrfrist beginnt nur nach einem echten Versand - scheitert er,
    # versucht der naechste Waechterlauf es wieder.
    try:
        gesendet = _sende_hinweismail(
            "TradingInfoTool: KEINE ANALYSE - alle Kurse veraltet", text)
    except Exception:
        logger.exception("Datenausfall-Meldung konnte nicht gesendet werden")
        return False
    if gesendet:
        _datenausfall_zuletzt = time.monotonic()
    else:
        logger.error("Datenausfall-Meldung NICHT zugestellt (Mail aus oder Versand gescheitert)")
    return gesendet


# ⚠️⚠️ DIE LAUFZEITLUECKE - GEBAUT AM 19.09.2026 NACH EINEM SECHS-STUNDEN-
# STILLSTAND (Befund 2.482).
#
# DER VORFALL: am 19.09. verschwand die Anwendung um 14:06:49 lokal spurlos
# und kam erst um 20:29:51 mit einem KALTSTART zurueck. Die letzte Zeile im
# Protokoll war ein erfolgreich beendeter Job, der seinen Folgetermin auf
# 14:19:44 setzte. Kein ERROR, kein Traceback, kein Herunterfahren - der
# Prozess hat sich nicht beendet, er WURDE beendet.
#
# ⚠️ BEMERKT HAT ES NIEMAND. Sechs Stunden ohne Signale, ohne Kursabrufe,
# ohne Sicherungen - und keine Meldung. Der Nutzer hat es ueber eine
# Diagnose gefunden, die er von Hand anstiess.
#
# ⚠️⚠️ UND DIE ERKENNUNG GAB ES BEREITS: `extract_notebook_diagnose.py`
# rechnet den Block `laufzeit` (Schwelle 20 Minuten) und hat die Luecke
# korrekt ausgewiesen - 6,38 Stunden, 10,2 Prozent Ausfall ueber drei Tage.
# Sie lief nur NICHT VON SELBST. Eine Erkennung, die auf Anforderung
# rechnet, ist keine Ueberwachung.
#
# WIE ES HIER FUNKTIONIERT: der Watchdog schreibt bei jedem Lauf ein
# LEBENSZEICHEN in `job_laeufe`. Beim naechsten Lauf vergleicht er, wie
# lange das her ist. Laeuft die Anwendung durch, sind das 15 Minuten; war
# sie weg, ist es die Dauer der Luecke - und die kennt nur sie selbst.
#
# ⚠️ GENAU EINE MELDUNG JE LUECKE, und zwar ohne Sperrzeit: der
# Zeitstempel wird SOFORT nach der Meldung neu gesetzt, also sieht der
# naechste Lauf wieder 15 Minuten. Eine Sperre nach Uhr (wie bei
# `_melde_datenausfall`) waere hier falsch - zwei echte Luecken kurz
# hintereinander sind zwei Meldungen wert.
LAUFZEIT_LUECKE_AB_MINUTEN = 45.0
"""⚠️ 45 UND NICHT 20 (die Schwelle der Diagnose).

Die Diagnose SCHAUT ZURUECK und darf streng sein. Diese Meldung geht an
den Nutzer, und ein geplanter Neustart - Pull, Neustart, wie am 19.09. -
dauert Minuten. Bei 20 Minuten haette der Wartungsneustart desselben
Tages eine Ausfallmeldung erzeugt. 45 trennt Wartung von Ausfall; die
6,38 Stunden faengt sie unveraendert."""

LEBENSZEICHEN_JOB = "lebenszeichen"


def _laufzeitluecke(conn) -> float | None:
    """Minuten seit dem letzten Lebenszeichen - oder None.

    ⚠️ SETZT DEN ZEITSTEMPEL IMMER NEU, auch wenn keine Luecke vorliegt.
    Wer ihn nur im Luecken-Fall schreibt, misst beim naechsten Lauf gegen
    einen veralteten Stand und meldet dieselbe Luecke noch einmal.

    ⚠️ KEIN LEBENSZEICHEN heisst NIE GELAUFEN, nicht 'lange weg' - beim
    allerersten Start gibt es keine Luecke, sondern keinen Vergleich."""
    from datetime import datetime, timezone

    # ⚠️ `db`, NICHT `DB` - der Modulname ist in Zeile 13 klein
    # gebunden; `DB` existiert nur LOKAL in anderen Funktionen. Mit
    # `DB` waere das hier erst IM BETRIEB mit NameError gescheitert,
    # und der Import des Moduls haette es nicht gezeigt.
    vorher = db.letzter_joblauf(conn, LEBENSZEICHEN_JOB)
    db.merke_joblauf(conn, LEBENSZEICHEN_JOB)
    if not vorher:
        return None
    try:
        t = datetime.fromisoformat(str(vorher))
        if t.tzinfo is None:
            t = t.replace(tzinfo=timezone.utc)
        minuten = (datetime.now(timezone.utc) - t).total_seconds() / 60.0
    except (ValueError, TypeError) as exc:
        logger.info("Lebenszeichen nicht lesbar (%s): %s", vorher, exc)
        return None
    return minuten if minuten > LAUFZEIT_LUECKE_AB_MINUTEN else None


def _melde_laufzeitluecke(conn, minuten: float, seit: str) -> bool:
    """True, wenn eine Nachricht WIRKLICH rausging (nicht: versucht)."""
    stunden = minuten / 60.0
    text = chr(10).join([
        "Die Anwendung war %.1f Stunden lang nicht in Betrieb "
        "(zuletzt gesehen: %s)." % (stunden, seit),
        "",
        "Was das heisst: in dieser Zeit sind KEINE Signale entstanden, "
        "keine Kurse abgerufen und keine Sicherungen geschrieben. Es ist "
        "nichts falsch gelaufen - es ist nichts gelaufen.",
        "",
        "Ohne diese Nachricht waere das nicht zu erkennen: eine stille "
        "Anwendung sieht von aussen aus wie eine ruhige Marktlage.",
        "",
        "WO DIE URSACHE STEHT: nicht in diesen Daten. Beendet sich die "
        "Anwendung selbst, hinterlaesst sie einen Fehler im Protokoll. "
        "Fehlt der, wurde sie von aussen beendet - Standby oder "
        "Ruhezustand des Geraets, ein Neustart, eine Abmeldung oder "
        "Speichermangel. Das steht im Windows-Ereignisprotokoll (System) "
        "zum genannten Zeitpunkt.",
        "",
        "War es ein geplanter Neustart, ist diese Nachricht der Beleg "
        "dafuer, dass die Ueberwachung greift.",
    ])
    # ⚠️ DIE SPUR GEHOERT AUCH IN DIE DATENBANK, nicht nur in die Mail -
    # sonst findet die Diagnose den Ausfall spaeter nicht wieder, und genau
    # daran ist die Ursachensuche am 19.09. gescheitert.
    try:
        db.record_api_health_error(
            conn, "anwendung", "Laufzeitluecke",
            "%.1f Stunden ohne Betrieb, zuletzt gesehen %s"
            % (stunden, seit))
        conn.commit()
    except Exception:                                        # noqa: BLE001
        logger.exception("Laufzeitluecke nicht in api_health vermerkt")
    # ⛔⛔ REPARIERT 02.10.2026: der Empfaenger kam aus `config_module.get_config()`
    # - die Funktion gibt es nicht, er war IMMER None. Belegt am NB 02.10. 07:29
    # (Stillstand 2,1 h, Mail gescheitert, Funktion meldete trotzdem True). Jetzt
    # der gemeinsame Helfer, True NUR bei echtem Versand.
    try:
        gesendet = _sende_hinweismail(
            "TradingInfoTool: %.1f STUNDEN STILLSTAND - die Anwendung war weg"
            % stunden, text)
    except Exception:                                        # noqa: BLE001
        logger.exception("Laufzeitluecke konnte nicht gemeldet werden")
        return False
    if not gesendet:
        logger.error("Stillstandsmail NICHT zugestellt (Mail aus oder Versand gescheitert)")
    return gesendet


def _ohlc_data_is_stale(conn, watchlist) -> bool:
    """Analog zu _history_data_is_stale(), fuer den Kraken-OHLC-Job. Prueft nur
    Assets/Waehrungen mit echtem Kraken-Listing (KRAKEN_PAIR_MAP) - fehlende
    Listings sind eine bekannte, dokumentierte Deckungsluecke (siehe
    api/kraken_history.py), kein Staleness-Fall.

    ⚠️ EIGENE, ENGERE SCHWELLE SEIT DEM 16.08.2026 - wegen eines Ausfalls, der
    zwei Tage lang niemandem auffiel.

    GEMESSEN AM NB-EXPORT vom 16.08. 09:41: **alle 61 Kursreihen endeten am
    Freitag, 14.08.** Der letzte Kraken-Refresh lief am 14.08. um 20:57, und
    zwar nur, weil ein Neustart ihn ausloeste. Die Rollen-Kette urteilte damit
    am Sonntag auf Charts vom Freitag - fuer Krypto, also 77 % aller Aufrufe -
    und die Signalmail nannte einen zwei Tage alten Kurs als "Kurs".

    DREI DINGE MUSSTEN ZUSAMMENKOMMEN:
      * der Takt ist 24 Stunden und beginnt bei JEDEM Neustart neu. Am 16.08.
        wurde dreimal neu gestartet (00:14, 06:40, 07:55) - der regulaere Lauf
        kam nie dran
      * der Sofortlauf beim Start greift erst bei MEHR als zwei Tagen
        Rueckstand. Freitag -> Sonntag sind genau zwei
      * der Watchdog benutzt dieselbe Schwelle und griff deshalb ebenfalls nicht

    HIER LIEGT DIE RICHTIGE STELLE. Diese Funktion sieht ausschliesslich
    Kraken-gelistete Assets an, also Krypto - und Krypto handelt rund um die
    Uhr. Ein Rueckstand von zwei Tagen ist dort kein Wochenende, sondern ein
    Ausfall. Die Schwelle in `staleness.py` bleibt unangetastet: an ihr haengen
    die Anzeige (`ui/formatting`) und das Datenqualitaets-Gate R-5.0 der alten
    Kette. Wer sie dort senkt, aendert beides mit."""
    try:
        for asset in watchlist:
            pair_map = KRAKEN_PAIR_MAP.get(asset.symbol)
            if pair_map is None:
                continue
            for currency in pair_map:
                if staleness.is_history_stale(
                        db.get_last_ohlc_date(conn, asset.symbol, currency),
                        schwelle_tage=staleness.KRYPTO_OHLC_STALE_THRESHOLD_DAYS):
                    return True
        return False
    except Exception:
        logger.exception("Staleness-Check fuer Kraken-OHLC fehlgeschlagen - kein Sofort-Lauf ausgeloest")
        return False


def staleness_watchdog_job(conn_factory, watchlist_provider) -> None:
    """Periodischer Nachhol-Check (2026-07-23, siehe STALENESS_RECHECK_INTERVAL_
    MINUTES-Kommentar oben): _history_data_is_stale()/_ohlc_data_is_stale() liefen
    bisher nur beim App-Start - lief die App danach lange genug durch, konnte die
    2-Tage-Schwelle mitten im Betrieb unbemerkt ueberschritten werden. Erzwingt bei
    Bedarf einen sofortigen Lauf des jeweiligen Jobs UEBER DEN SCHEDULER selbst
    (modify_job, gleiches Muster wie _record_job_failure_for_backoff()) statt
    eines direkten Funktionsaufrufs - damit APScheduler's eigene
    Lauf-Serialisierung je job_id weiterhin greift (kein Doppel-Lauf-Risiko, falls
    der reguläre 24h-Takt zufaellig zeitgleich feuert). `watchlist_provider` siehe
    refresh_prices_job()-Docstring (2026-07-23)."""
    if _scheduler_ref is None:
        return
    watchlist = watchlist_provider()
    conn = conn_factory()
    try:
        # ⚠️ ZUERST DAS LEBENSZEICHEN, vor allem anderen: faellt eine der
        # Frischepruefungen aus, soll die Luecke trotzdem gemeldet sein.
        _seit = db.letzter_joblauf(conn, LEBENSZEICHEN_JOB)
        _luecke = _laufzeitluecke(conn)
        if _luecke is not None:
            logger.warning(
                "⚠️ LAUFZEITLUECKE: die Anwendung war %.1f Stunden nicht in "
                "Betrieb (zuletzt gesehen %s) - in dieser Zeit sind keine "
                "Signale entstanden", _luecke / 60.0, _seit)
            _melde_laufzeitluecke(conn, _luecke, str(_seit))
        history_stale = _history_data_is_stale(conn, watchlist)
        ohlc_stale = _ohlc_data_is_stale(conn, watchlist)
        preise_veraltet, preise_gesamt = _preis_daten_veraltet(conn, watchlist)
    finally:
        conn.close()
    if history_stale:
        logger.info(
            "Staleness-Watchdog: Kurs-Historie waehrend laufendem Betrieb veraltet "
            "- sofortiger Nachhol-Lauf ausgeloest"
        )
        try:
            _scheduler_ref.modify_job("refresh_history", next_run_time=datetime.now())
        except Exception:
            logger.exception("Staleness-Watchdog: Nachhol-Lauf fuer refresh_history konnte nicht ausgeloest werden")
    if preise_veraltet:
        logger.info(
            "Staleness-Watchdog: %d von %d Preisen veraltet - sofortiger "
            "Nachhol-Lauf ausgeloest", preise_veraltet, preise_gesamt)
        try:
            _scheduler_ref.modify_job("refresh_prices", next_run_time=datetime.now())
        except Exception:
            logger.exception("Staleness-Watchdog: Nachhol-Lauf fuer refresh_prices "
                             "konnte nicht ausgeloest werden")
        if preise_gesamt >= 3 and preise_veraltet >= preise_gesamt:
            # ⚠️ NICHT sofort melden: erst den Nachhol-Lauf abwarten (DATENAUSFALL_NACHPRUEFUNG_MINUTEN)
            try:
                _scheduler_ref.add_job(
                    datenausfall_nachpruefung_job, "date",
                    run_date=datetime.now() + timedelta(minutes=DATENAUSFALL_NACHPRUEFUNG_MINUTEN),
                    args=[conn_factory, watchlist_provider], id="datenausfall_nachpruefung", replace_existing=True)
                logger.info("Staleness-Watchdog: Totalausfall - Nachpruefung in %d Min angesetzt, Meldung nur, wenn er bleibt",
                            DATENAUSFALL_NACHPRUEFUNG_MINUTEN)
            except Exception:
                logger.exception("Staleness-Watchdog: Nachpruefung nicht ansetzbar - Meldung sofort, sonst ginge sie verloren")
                if _melde_datenausfall(preise_veraltet, preise_gesamt):
                    logger.warning("Datenausfall gemeldet: %d von %d Preisen veraltet", preise_veraltet, preise_gesamt)
    if ohlc_stale:
        logger.info(
            "Staleness-Watchdog: Kraken-OHLC-Historie waehrend laufendem Betrieb veraltet "
            "- sofortiger Nachhol-Lauf ausgeloest"
        )
        try:
            _scheduler_ref.modify_job("refresh_ohlc", next_run_time=datetime.now())
        except Exception:
            logger.exception("Staleness-Watchdog: Nachhol-Lauf fuer refresh_ohlc konnte nicht ausgeloest werden")


def build_scheduler(
    coingecko_client, kraken_client, db_conn_factory, watchlist_provider,
    groq_client=None, gemini_client=None, fred_api_key=None, bitpanda_api_key=None,
    mistral_client=None, zai_client=None, openrouter_client=None,
) -> BackgroundScheduler:
    watchlist = watchlist_provider()
    scheduler = _neuer_scheduler()                   # K-MISFIRE 05.10.: Toleranz fuer alle Jobs
    global _SCHEDULER_START
    _SCHEDULER_START = datetime.now(timezone.utc)
    # Betriebssicherheit (2026-07-12): next_run_time=jetzt, damit Preise nach
    # einem Neustart (egal wie lange die App vorher offline war) nicht erst nach
    # einem vollen Intervall aktualisiert werden - guenstiger Einzelabruf, immer
    # sinnvoll, analog zum bitpanda_holdings-Job unten.
    #
    # BUGFIX (2026-07-19, echter Notebook-Fund - siehe Screenshot-Analyse
    # "erste Nacht mit dem letzten Release"): APScheduler's misfire_grace_time
    # ist standardmaessig nur 1 Sekunde. Der Scheduler-Aufbau selbst (mehrere
    # add_job()-Aufrufe + der synchrone Backward-Tracking-Nachhol-Check davor)
    # braucht real laenger als das - dadurch war next_run_time=jetzt bereits
    # >1s "in der Vergangenheit", sobald scheduler.start() tatsaechlich lief,
    # und ALLE sechs Sofort-Start-Jobs galten faelschlich als Misfire (inkl.
    # sofortiger "Job X fehlgeschlagen"-Alarmmail) - obwohl sie Sekunden
    # spaeter beim naechsten reguleaeren Takt ohnehin fehlerfrei liefen.
    # _IMMEDIATE_START_MISFIRE_GRACE_SECONDS gibt dem Scheduler-Start genug
    # Luft, ohne echte, mehrstuendige Standby-Ausfaelle (das eigentliche
    # Misfire-Szenario, siehe _log_job_event()-Docstring) zu verschleiern.
    scheduler.add_job(
        refresh_prices_job,
        "interval",
        minutes=REFRESH_INTERVAL_MINUTES,
        args=[coingecko_client, db_conn_factory, watchlist_provider],
        id="refresh_prices",
        next_run_time=_staggered_start(0),
        misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
    )
    # Betriebssicherheit (2026-07-12): anders als bei den Preisen oben KEIN
    # bedingungsloses next_run_time=jetzt - ein voller Historie-/OHLC-Refresh ist
    # teuer (CoinGecko-Kontingent), waere sonst bei JEDEM Neustart faellig, auch
    # nach einem Absturz vor 5 Minuten. Stattdessen ein staleness-bewusster Check
    # (siehe _history_data_is_stale()/_ohlc_data_is_stale() oben): nur sofort
    # laufen, wenn die Daten tatsaechlich veraltet sind (z.B. nach laengerer
    # Downtime) - sonst wie bisher der naechste reguelaere 24-Std.-Takt.
    conn = db_conn_factory()
    try:
        history_stale = _history_data_is_stale(conn, watchlist)
        ohlc_stale = _ohlc_data_is_stale(conn, watchlist)
    finally:
        conn.close()
    if history_stale:
        logger.info("Kurs-Historie veraltet (> %d Tage) - sofortiger Refresh nach Neustart ausgeloest", staleness.HISTORY_STALE_THRESHOLD_DAYS)
    if ohlc_stale:
        logger.info("Kraken-OHLC-Historie veraltet (> %d Tage) - sofortiger Refresh nach Neustart ausgeloest", staleness.HISTORY_STALE_THRESHOLD_DAYS)
    # WICHTIG: next_run_time=None ist NICHT gleichbedeutend mit "normal aus dem
    # Trigger berechnen" - APScheduler wuerde den Job dann dauerhaft ohne
    # next_run_time anlegen und er liefe NIE mehr (live geprueft). Das kwarg muss
    # bei "nicht veraltet" deshalb komplett WEGGELASSEN werden, nicht auf None
    # gesetzt werden.
    # E-214 B1: mit Schalter AUS laeuft der Job einmal gleich nach dem Start - er holt nichts und leert price_history am
    # Betriebsgeraet (sonst erst 24 h nach dem Neustart)
    history_job_kwargs = (
        {"next_run_time": datetime.now(), "misfire_grace_time": _IMMEDIATE_START_MISFIRE_GRACE_SECONDS}
        if _history_job_sofort(history_stale) else {}
    )
    scheduler.add_job(
        refresh_history_job,
        "interval",
        hours=HISTORY_REFRESH_INTERVAL_HOURS,
        args=[coingecko_client, db_conn_factory, watchlist_provider],
        id="refresh_history",
        **history_job_kwargs,
    )
    ohlc_job_kwargs = (
        {"next_run_time": datetime.now(), "misfire_grace_time": _IMMEDIATE_START_MISFIRE_GRACE_SECONDS}
        if ohlc_stale else {}
    )
    scheduler.add_job(
        refresh_ohlc_job,
        "interval",
        hours=OHLC_REFRESH_INTERVAL_HOURS,
        # coingecko_client als viertes Argument: Rueckfallquelle fuer
        # Krypto-Assets ohne Kraken-Listing (03.08.), siehe refresh_ohlc_job().
        args=[kraken_client, db_conn_factory, watchlist_provider, coingecko_client],
        id="refresh_ohlc",
        **ohlc_job_kwargs,
    )
    # Staleness-Watchdog (2026-07-23, siehe STALENESS_RECHECK_INTERVAL_MINUTES-
    # Kommentar oben): wiederholt denselben Check waehrend des laufenden Betriebs,
    # nicht nur einmalig beim Start wie oben. Bewusst KEIN next_run_time=jetzt -
    # der Start-Fall ist durch history_stale/ohlc_stale oben bereits abgedeckt,
    # der erste Watchdog-Tick darf reguleaer nach STALENESS_RECHECK_INTERVAL_
    # MINUTES kommen.
    scheduler.add_job(
        staleness_watchdog_job,
        "interval",
        minutes=STALENESS_RECHECK_INTERVAL_MINUTES,
        args=[db_conn_factory, watchlist_provider],
        id="staleness_watchdog",
    )
    # KEIN next_run_time=jetzt (2026-07-31, Nutzer-Vorgabe "nichts extra
    # anfassen") - reiner Lese-Check, kein Grund, ihn den bereits gestaffelten
    # Sofort-Start-Jobs hinzuzufuegen (siehe _staggered_start()-Docstring),
    # erster Lauf einfach nach dem regulaeren Takt.
    scheduler.add_job(
        coingecko_quota_check_job,
        "interval",
        minutes=COINGECKO_QUOTA_CHECK_INTERVAL_MINUTES,
        args=[db_conn_factory],
        id="coingecko_quota_check",
    )
    scheduler.add_job(
        refresh_securities_prices_job,
        "interval",
        minutes=SECURITIES_REFRESH_INTERVAL_MINUTES,
        args=[YFinanceClient(), db_conn_factory, watchlist_provider],
        id="refresh_securities_prices",
        next_run_time=_staggered_start(1),
        misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
    )
    # Aktien-OHLC-Refresh: registriert WEITER UNTEN als taeglicher Cron um 05:30
    # (15.09.2026, Befund 2.387-fortschreibung) - er braucht `_nachholen`.
    # Hebel-Screening (2026-07-14, Phase 1) - eigener 15-Min-Takt, unabhaengig vom
    # Preis-Refresh oben (andere Datenquellen: Binance/Bybit/OKX/Kraken statt
    # CoinGecko/yfinance). Aktiv-Schalter wird IM Job-Body geprueft (identisches
    # Muster wie marktscan_job()), daher immer registriert. Seit Phase 5
    # traegt derselbe Takt zusaetzlich den Budget-Allocator (alle LLM-Clients
    # + fred_api_key durchgereicht, P-8-Grundprinzip: nur Groq ist echte
    # Voraussetzung, Mistral/Gemini sind optionale Fallback-Stufen,
    # siehe hebel_screening_job()-Docstring).
    scheduler.add_job(
        hebel_screening_job,
        "interval",
        minutes=HEBEL_SCREENING_INTERVAL_MINUTES,
        args=[
            coingecko_client, kraken_client, db_conn_factory, watchlist_provider, bitpanda_api_key,
            groq_client, gemini_client, fred_api_key, mistral_client, zai_client,
            openrouter_client,
        ],
        id="hebel_screening",
        next_run_time=_staggered_start(3),
        misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
    )
    # ⚠️⚠️ TERMINMARKT-SAMMLUNG (Schritt 54, 14.09.2026) - EIGENER JOB.
    # Bis zum 12.09. schrieb das Hebel-Screening `open_interest_snapshot` als
    # Nebenprodukt; mit seiner Abschaltung stand die Tabelle still (2.452).
    # Ein Durchlauf ueber alle Kryptowerte dauert rund 2,5 Minuten (Probe
    # 14.09.: 143 s fuer 43 Werte) - im Job der Rollen-Kette haette ein langer
    # Umlauf ihn uebersprungen.
    scheduler.add_job(
        terminmarkt_job,
        "interval",
        minutes=TERMINMARKT_INTERVAL_MINUTES,
        args=[kraken_client, db_conn_factory, watchlist_provider],
        id="terminmarkt",
        next_run_time=_staggered_start(8),
        misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
    )
    # Multi-Asset-Batch (2026-07-18, siehe agent/multi_asset_batch.py) - eigener,
    # deutlich selterer Takt als Krypto (der Rhythmus wird ueber config.yaml
    # multi_asset_batch.cooldown_stunden_* gesteuert, nicht ueber diesen
    # Job-Takt selbst). Seit 2026-07-20 fester Cron statt Intervall, an Bitpandas
    # Quotrix-Handelsfenster gekoppelt - siehe MULTI_ASSET_BATCH_CRON_HOURS oben.
    # Bewusst KEIN next_run_time=jetzt mehr (anders als bei den Krypto-Jobs) - ein
    # sofortiger Lauf direkt nach Neustart koennte ausserhalb der Handelszeiten
    # liegen, genau das Problem, das dieser Fix beheben soll.
    scheduler.add_job(
        multi_asset_batch_job,
        "cron",
        hour=MULTI_ASSET_BATCH_CRON_HOURS,
        minute=0,
        day_of_week="mon-fri",
        args=[db_conn_factory, watchlist_provider, coingecko_client, gemini_client, mistral_client,
              zai_client, openrouter_client],
        id="multi_asset_batch",
    )
    # 93 C (19.08.2026): die Lebendigkeitsreihe aufbauen. Frueh am Tag, weit
    # weg von den Signallaeufen - der Job holt Daten, er braucht keine.
    scheduler.add_job(
        lebendigkeit_job,
        "cron",
        hour=3,
        minute=20,
        args=[db_conn_factory, watchlist_provider],
        id="lebendigkeit",
    )
    # MS-3: erster CronTrigger im Projekt (bisherige Jobs nutzen nur "interval") -
    # feste Uhrzeiten statt Intervall, siehe config.yaml marktscan.zeiten.
    scheduler.add_job(
        marktscan_job,
        "cron",
        hour="4,16",
        minute=0,
        args=[coingecko_client, kraken_client, db_conn_factory, watchlist_provider, fred_api_key],
        id="marktscan",
    )
    # Batch-Signal-Berechnung (2026-07-13): fixer 05:00-Cron entfernt (2026-07-14,
    # Phase 5) - der Budget-Allocator uebernimmt Spot-Rotation jetzt im 15-Min-Takt
    # mit (siehe hebel_screening_job()). agent/krypto/signal_batch.py::
    # run_signal_batch() bleibt bestehen, nur noch fuer den manuellen UI-Button
    # (ui/signals_view.py, Nutzer-Entscheidung) genutzt.
    # Backward-Tracking (2026-07-10): taeglich, kein eigener API-Call noetig (reine
    # Auswertung bereits vorhandener Kursdaten) - feste Uhrzeit nach dem ueblichen
    # naechtlichen Refresh-Fenster, keine harte Abhaengigkeit (holt am naechsten Tag
    # nach, falls refresh_history/refresh_ohlc an dem Tag noch nicht durch waren).
    # --- NACHHOLEN, WAS HEUTE NOCH NICHT LIEF (16.08.2026) ----------------
    #
    # Begruendung und Messwerte stehen bei `database.db.merke_joblauf()`.
    # Kurz: fuenf taegliche Cron-Jobs zwischen 06:00 und 07:15 liefen in 48
    # Stunden zusammen viermal, der Ausstiegs-Job gar nicht - weil die App zur
    # Uhrzeit nicht lief und APScheduler nichts nachholt.
    #
    # DIE REIHENFOLGE BLEIBT ERHALTEN, und das ist kein Schmuck: der Kommentar
    # am Ausstiegs-Job sagt ausdruecklich "Die Reihenfolge ist noetig, nicht
    # kosmetisch" - die Regel rechnet auf Werten, die das Backward-Tracking
    # vorher fortschreibt. Wuerden alle fuenf gleichzeitig nachgeholt, liefe
    # sie auf dem Stand von gestern. Deshalb der Versatz.
    def _nachholen(job_id: str, versatz_sekunden: int, *, stunde: int,
                   minute: int) -> dict:
        """kwargs fuer `add_job` - sofort, wenn heute noch nicht gelaufen
        UND die Uhrzeit heute schon vorbei ist (`nachholen_jetzt`).

        IM ZWEIFEL NICHT NACHHOLEN. Faellt die Abfrage aus, kommt ein leeres
        dict und der Job laeuft wie bisher zur Uhrzeit. Ein Nachholer, der bei
        einer Luecke feuert, macht aus einem Lesefehler einen Modellaufruf."""
        try:
            c = db_conn_factory()
            try:
                zuletzt = db.letzter_joblauf(c, job_id)
            finally:
                c.close()
            if not nachholen_jetzt(zuletzt, datetime.now(), stunde, minute):
                return {}          # heute schon gelaufen, oder der Cron kommt noch
            logger.info("Job %s heute noch nicht gelaufen (zuletzt %s) - "
                        "wird in %d s nachgeholt", job_id, zuletzt or "nie",
                        versatz_sekunden)
            return {"next_run_time": datetime.now() + timedelta(
                        seconds=versatz_sekunden),
                    "misfire_grace_time": _IMMEDIATE_START_MISFIRE_GRACE_SECONDS}
        except Exception:                                    # noqa: BLE001
            logger.exception("Nachhol-Pruefung fuer %s fehlgeschlagen - "
                             "Job laeuft wie bisher zur Uhrzeit", job_id)
            return {}

    # Ausstiegs-Empfehlungen (2026-08-05) - taeglich 7:15, also NACH dem
    # Backward-Tracking (6:00) und dem Portfoliowert (6:30). Die Reihenfolge
    # ist noetig, nicht kosmetisch: die Regel rechnet auf
    # outcome_max_realisiertes_crv, und genau das schreibt das Backward-
    # Tracking fort. Vorher gestartet arbeitete sie auf dem Stand von gestern.
    # P14 Spot B1 (11.10.2026): Mitnahme x3 - 07:10, NACH refresh_ohlc (Tagesschluss liegt vor) und VOR der alten Stop-Mail 07:15
    # (A6 filtert dort die Spot-Zeilen, sobald die Mitnahme-Mail an ist). Idempotent; verpasst -> beim Start nachgeholt.
    scheduler.add_job(
        spot_mitnahme_job,
        "cron",
        hour=7,
        minute=10,
        args=[db_conn_factory, watchlist_provider],
        id="spot_mitnahme",
        **_nachholen("spot_mitnahme", 230, stunde=7, minute=10),
    )
    # P16 Spot B3 (12.10.2026): Upbit-Listing als Verkaufsanlass - stuendlich zur Minute 40 (UTC), abseits von O29 (:58) und dem
    # REGEL0-Nachlader (:05). Ohne Schalter spot_upbit_aktiv nur Protokoll; der erste Lauf setzt die Startmarke (nichts gemailt)
    scheduler.add_job(
        spot_upbit_job,
        "cron",
        minute=40,
        timezone=timezone.utc,
        args=[db_conn_factory, watchlist_provider],
        id="spot_upbit",
        coalesce=True,
        max_instances=1,
        misfire_grace_time=1800,
    )
    # P18 Spot B4 (13.10.2026): Abbau-Reihenfolge - taeglich 07:25 (NACH der Betriebskopie 03:30, dem Umlauf 06:35 und refresh_ohlc),
    # gerechnet wird einmal je Monatsstichtag; sonst nur die Mail-Lage (schnell). Ohne Schalter spot_abbau_aktiv nur Protokoll
    scheduler.add_job(
        spot_abbau_job,
        "cron",
        hour=7,
        minute=25,
        args=[db_conn_factory, watchlist_provider],
        id="spot_abbau",
        **_nachholen("spot_abbau", 300, stunde=7, minute=25),
    )
    # O21 Stufe 1 (17.10.2026): REGEL0-Messstand - taeglich 06:50 (vor den Spot-Jobs, nach der Betriebskopie), nur die REGEL0-Ablage
    scheduler.add_job(
        regel0_messstand_job,
        "cron",
        hour=6,
        minute=50,
        args=[db_conn_factory],
        id="regel0_messstand",
        **_nachholen("regel0_messstand", 360, stunde=6, minute=50),
    )
    # P19 Spot C1 (17.10.2026): Season-Ampel - taeglich 07:30 (NACH der Betriebskopie 03:30, dem Umlauf 06:35 und B4 07:25), Fakt;
    # die Mail beim Wechsel der geltenden Stufe nur mit Schalter season_ampel_aktiv (Vorgabe AUS)
    scheduler.add_job(
        season_ampel_job,
        "cron",
        hour=7,
        minute=30,
        args=[db_conn_factory],
        id="season_ampel",
        **_nachholen("season_ampel", 330, stunde=7, minute=30),
    )
    # G19 B2/B4 (E-171, 07.11.2026): Fakt-Sammler der Asset-Karte - taeglich 07:45 (NACH season_ampel 07:30) und stuendlich :35 UTC fuer
    # neue Signale (nach regel0_nachlader :05 und der Rechnung, vor spot_upbit :40). Nur Protokoll data/asset_lage.db; Schalter
    # asset_lage_aktiv (Vorgabe AUS) und nur am Betriebsgeraet - beides prueft der Job selbst
    scheduler.add_job(
        asset_lage_job,
        "cron",
        hour=7,
        minute=45,
        args=["tag"],
        id="asset_lage",
        coalesce=True,
        max_instances=1,
        **_nachholen("asset_lage", 600, stunde=7, minute=45),
    )
    scheduler.add_job(
        asset_lage_job,
        "cron",
        minute=35,
        timezone=timezone.utc,
        args=["signal"],
        id="asset_lage_signal",
        coalesce=True,
        max_instances=1,
        misfire_grace_time=1800,
    )
    scheduler.add_job(
        ausstiegs_job,
        "cron",
        hour=7,
        minute=15,
        args=[db_conn_factory, watchlist_provider],
        id="ausstiegs_empfehlungen",
        **_nachholen("ausstiegs_empfehlungen", 240, stunde=7, minute=15),
    )
    scheduler.add_job(
        backward_tracking_job,
        "cron",
        hour=6,
        minute=0,
        args=[db_conn_factory, watchlist_provider],
        id="backward_tracking",
        **_nachholen("backward_tracking", 30, stunde=6, minute=0),
    )
    # Kursreihen der Boersentitel (2026-07-16; seit 15.09.2026 taeglich 05:30,
    # Befund 2.387-fortschreibung). Vorher alle 24 h AB APP-START - am Notebook
    # 22:32 UTC, als der Tag noch nicht als abgeschlossen galt: der Portfoliowert
    # (06:30) rechnete jeden Werktag mit dem Kurs des Vortags. 05:30 liegt vor
    # Backward-Tracking (06:00), Portfoliowert (06:30) und Lagebild (06:40), der
    # Vortag ist abgeschlossen und keine Boerse offen. Nachholen beim Start, wenn
    # er heute noch nicht lief - wie die anderen taeglichen Jobs.
    scheduler.add_job(
        refresh_aktien_ohlc_job,
        "cron",
        hour=5,
        minute=30,
        args=[db_conn_factory, watchlist_provider],
        id="refresh_aktien_ohlc",
        **_nachholen("refresh_aktien_ohlc", 10, stunde=5, minute=30),
    )
    # Portfolio-Wert + Z-3/RM-7 (2026-08-04, Task #612) - taeglich 6:30, aus
    # demselben Grund wie das Backward-Tracking darueber nach dem naechtlichen
    # Kurs-Refresh: der Job liest nur DB-Stand, macht keinen eigenen
    # Netzwerk-Call, braucht aber aktuelle Kurse. Eine halbe Stunde Versatz,
    # damit sich die beiden nicht ueberlappen.
    scheduler.add_job(
        portfolio_wert_job,
        "cron",
        hour=6,
        minute=30,
        args=[db_conn_factory, watchlist_provider],
        id="portfolio_wert",
        **_nachholen("portfolio_wert", 120, stunde=6, minute=30),
    )
    # Marktscan-Erfolgsmessung (2026-07-30, Teil 2 der Reifegrad-/Erfolgsmessung-
    # Runde) - taeglich, 1 Std. nach dem Spot/Hebel-Backward-Tracking (analoges
    # Timing-Muster, kein harter Grund fuer genau diesen Abstand). Kein eigener
    # Aktiv-Schalter noetig - marktscan.aktiv wird im Job-Body geprueft (gleiches
    # Muster wie marktscan_job()).
    scheduler.add_job(
        marktscan_backward_tracking_job,
        "cron",
        hour=7,
        minute=0,
        args=[
            coingecko_client, kraken_client, db_conn_factory, watchlist_provider, fred_api_key,
            mistral_client, gemini_client,
        ],
        id="marktscan_backward_tracking",
    )
    # Makro-Analog-Vergleich (2026-07-18) - taeglich, gestaffelt nach Backward-
    # Tracking (kein harter Grund, nur um nicht beide teureren Jobs exakt
    # gleichzeitig zu starten). next_run_time=jetzt: bootstrapt die Historie
    # sofort nach dem ersten Start dieses Features, statt bis zu 24 Std. auf den
    # ersten Cron-Takt zu warten (gleiches Muster wie refresh_prices/
    # hebel_screening oben).
    scheduler.add_job(
        makro_analog_job,
        "cron",
        hour=6,
        minute=30,
        args=[db_conn_factory, fred_api_key],
        id="makro_analog",
        next_run_time=_staggered_start(4),
        misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
    )
    # ⚠️ DIE BETRIEBSKOPIE DER KURSREIHEN (20.09.2026) - taeglich 03:30 UTC.
    # Der Zeitpunkt ist nicht beliebig: zwischen 04:00 und 04:38 draengen
    # sich zwoelf Jobs, davor ist frei. Und er liegt VOR dem 05:30-Kursjob,
    # damit `schnitt` schon steht, wenn die Kette laeuft.
    scheduler.add_job(
        betriebsreihen_job,
        "cron",
        hour=3,
        minute=30,
        args=[db_conn_factory],
        id="betriebsreihen",
        # ⚠️⚠️⚠️ INDEX 2, UND DAS IST KEINE GESCHMACKSFRAGE (20.09.2026,
        # am Notebook gemessen). Erst stand hier 9. Ergebnis beim ersten
        # Neustart: `lagebild_reihen_job` (Index 6) ruft
        # `_melde_datenfrische`, sah `schnitt_reihe` als [fehlt] und
        # verschickte um 08:50:30 die Mail ,Job datenfrische
        # fehlgeschlagen` - DREI SEKUNDEN bevor dieser Job um 08:50:31
        # anfing, die Datei zu bauen. Ein Fehlalarm, den wir selbst
        # erzeugt haben.
        #
        # ⚠️ DER JOB MUSS ALSO VOR INDEX 6 LIEGEN. Er braucht nur ein
        # paar Sekunden Vorsprung: `datenfrische` liest MAX(date), und
        # das erste Symbol landet binnen Sekunden - die volle Befuellung
        # (325 s am Notebook) darf ruhig weiterlaufen.
        #
        # ⚠️ Die frueher hier notierte Sorge um ,database is locked` war
        # unbegruendet: dieser Job schreibt in `messdaten.db`, NICHT in
        # die Produktionsdatenbank, und seine 493 Abrufe sind
        # sequenziell verteilt, kein Schwall (gemessen: 0
        # Rate-Limit-Treffer).
        #
        # ⚠️ Der Sofortstart bleibt Absicht: sonst stuende `schnitt` nach
        # einem Neustart bis 03:30 UTC nicht zur Verfuegung.
        next_run_time=_staggered_start(2),
        misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
    )
    # ⚠️⚠️ REGEL0-DATENBASIS (Schritt 7, S7-1b, 02.10.2026) - stuendlich um :05 UTC.
    # Binance schliesst die Stundenkerze um :00; fuenf Minuten spaeter ist sie sicher
    # abgeschlossen (E-42: Pruefzeitpunkt jede volle Stunde nach Kerzenschluss).
    # Sofortstart nach einem Neustart: sonst fehlten bis zur naechsten :05 alle Stunden
    # der Ausfallzeit. Index 10 - nach den bisherigen Sofortstartern; die Binance-Last
    # mit `betriebsreihen` teilt er sich ueber die Gewichtsbremse im Nachlader.
    # misfire 30 min + coalesce: ein kurzes Standby holt EINEN Lauf nach, keine
    # Fehlermail; der Nachlader setzt ohnehin an der letzten Stunde je Symbol an.
    # Laeuft ein Lauf laenger als eine Stunde (erster Lauf nach langem Ausfall),
    # ueberspringt APScheduler den naechsten (max_instances=1) - ohne Mail.
    # O29 (08.10.2026): Binance-Ankuendigungen stuendlich zur Minute 58 - VOR dem Nachlader (:05) und dem Mailversand (~:10); ohne
    # Schalter ankuendigung_aktiv tut der Job nichts (kein Abruf)
    scheduler.add_job(
        binance_ankuendigungen_job,
        "cron",
        minute=58,
        timezone=timezone.utc,
        id="binance_ankuendigungen",
        coalesce=True,
        max_instances=1,
        misfire_grace_time=1800,
    )
    scheduler.add_job(
        regel0_nachlader_job,
        "cron",
        minute=5,
        timezone=timezone.utc,
        id="regel0_nachlader",
        coalesce=True,
        max_instances=1,
        misfire_grace_time=1800,
        next_run_time=_staggered_start(10),
    )
    # Fremdquellen der Rolle G (2026-08-16) - taeglich um 06:35, also VOR den
    # Signallaeufen. Der Zeitpunkt ist nicht beliebig: die Rollen-Kette liest
    # diese Reihen, und was sie nicht findet, holt sie im Urteil selbst aus dem
    # Netz. `next_run_time` bootstrapt sie sofort nach dem Einspielen, sonst
    # stuende die Tabelle bis zum naechsten Morgen leer.
    scheduler.add_job(
        externe_reihen_job,
        "cron",
        hour=6,
        minute=35,
        args=[db_conn_factory],
        id="externe_reihen",
        next_run_time=_staggered_start(5),
        misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
    )
    # DIE NICHT-KURS-FAKTEN DER ROLLE A (17.08.2026). Netto-Liquiditaet,
    # Zinskurve und Fear & Greed kamen bis heute aus zwei Skripten, die
    # jemand von Hand starten musste - und seit dem 12.08. aus gar nichts.
    # Der Satz im Prompt entstand trotzdem weiter, nur mit immer aelteren
    # Zahlen (siehe lagebild_reihen_job()-Docstring).
    #
    # 06:40, also NACH `externe_reihen` (06:35): beide holen von aussen,
    # und ein gestaffelter Start haelt die Minute frei, in der ein
    # Anbieter langsam antwortet.
    #
    # `next_run_time` bootstrapt sofort - sonst bliebe die Luecke bis zum
    # naechsten Morgen bestehen, und genau darum geht es hier.
    scheduler.add_job(
        lagebild_reihen_job,
        "cron",
        hour=6,
        minute=40,
        args=[db_conn_factory, fred_api_key],
        id="lagebild_reihen",
        next_run_time=_staggered_start(6),
        misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
    )
    # #333 KI-Vorschlaege-Job (2026-07-24) - gleiches Muster wie makro_analog
    # (taeglich 06:30, rein deterministisch, sofortiger Erststart).
    scheduler.add_job(
        kategorie_vorschlaege_job,
        "cron",
        hour=6,
        minute=30,
        args=[db_conn_factory],
        id="kategorie_vorschlaege",
        next_run_time=_staggered_start(5),
        misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
    )
    # #333 Schicht 2 (2026-07-25) - BEWUSST VOR kategorie_vorschlaege_job
    # (06:15, 15 Min VOR Schicht 1 um 06:30): Schicht 2 liefert je Kategorie
    # eine Prioritaets-Rangfolge unter den heute Fall-A-reifen Kandidaten, die
    # Schicht 1 direkt im selben Lauf fuer die Gleichzeitigkeits-Moderation
    # braucht (agent/kategorie_vorschlaege.py) - dafuer muss das Ergebnis VOR
    # Schicht 1 vorliegen. Die Tracker-/These-Sicht, die Schicht 2 dabei
    # verwendet, ist automatisch "Stand von gestern Abend" (Schicht 1 hat
    # heute noch nicht gelaufen) - das ist fuer die Prognose "was wird HEUTE
    # reif" korrekt, nicht veraltet. Gleiche P-8-Fallback-Kette wie
    # hebel_screening (Mistral->Groq->Gemini), aber ohne bitpanda_api_key/
    # kraken_client/zai_client - reiner Text-Synthese-Call.
    scheduler.add_job(
        kategorie_synthese_job,
        "cron",
        hour=6,
        minute=15,
        args=[db_conn_factory, mistral_client, groq_client, gemini_client],
        id="kategorie_synthese",
        next_run_time=_staggered_start(6),
        misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
    )
    # 2026-07-17, Nutzer-Fund: ein fester Cron holt einen verpassten Termin NICHT
    # automatisch nach, wenn die App zu diesem Zeitpunkt gar nicht lief - an zwei
    # Tagen in Folge passiert (07-15/07-16), zwei Tage lang keine einzige
    # Backward-Tracking-Auswertung trotz laengst reifer Hebel-Positionen. Direkter
    # synchroner Nachhol-Check beim Start (kein Netzwerk-Call, siehe Docstring
    # dort) - No-Op, falls der heutige Lauf schon glückte.
    backward_tracking_catchup_if_missed(db_conn_factory, watchlist_provider)
    # Multi-Asset-Batch-Nachhol-Check (2026-07-30, siehe multi_asset_batch_
    # catchup_if_missed()-Docstring) - gleiches Muster wie Backward-Tracking
    # oben, angewendet auf den 2x/Tag-Cron fuer Aktien/Rohstoffe/Themen-ETF/
    # Hedge. Reine DB-Abfrage + ggf. ein synchroner Batch-Lauf, kein
    # zusaetzliches Risiko fuer den Scheduler-Start selbst.
    multi_asset_batch_catchup_if_missed(
        db_conn_factory, watchlist_provider, coingecko_client,
        gemini_client=gemini_client, mistral_client=mistral_client, zai_client=zai_client,
        openrouter_client=openrouter_client,
    )
    # Automatischer VOLLER Bestandsabgleich (2026-07-11 als reiner Cash-Sync
    # eingefuehrt, 2026-07-16 auf den kompletten Bestandsabgleich erweitert, siehe
    # refresh_bitpanda_holdings_job()-Docstring) - P-8: nur registriert, wenn ein
    # BITPANDA_API_KEY vorhanden ist, sonst bleibt RM-4/Portfolio wie bisher auf
    # den manuellen Sync angewiesen. next_run_time=jetzt verkuerzt das Stale-
    # Fenster direkt nach dem App-Start, statt bis zu
    # BITPANDA_HOLDINGS_REFRESH_INTERVAL_MINUTES zu warten.
    if bitpanda_api_key:
        scheduler.add_job(
            refresh_bitpanda_holdings_job,
            "interval",
            minutes=BITPANDA_HOLDINGS_REFRESH_INTERVAL_MINUTES,
            args=[bitpanda_api_key, db_conn_factory],
            id="bitpanda_holdings",
            next_run_time=_staggered_start(7),
            misfire_grace_time=_IMMEDIATE_START_MISFIRE_GRACE_SECONDS,
        )
    else:
        logger.info("Kein BITPANDA_API_KEY - automatischer Bestandsabgleich deaktiviert (P-8)")
    # ⚠️⚠️ S-3: AUCH DIE ERFOLGREICHEN LAEUFE (11.09.2026). Vorher
    # horchte der Listener nur auf FEHLER und MISFIRES - ein Job, der
    # sauber lief, hinterliess nichts. Von 21 Jobs fuehrten deshalb nur
    # sechs eine Spur in `job_laeufe`, und nach einem Ausfall war nicht
    # feststellbar, was gefehlt hat.
    scheduler.add_listener(
        _log_job_event,
        EVENT_JOB_ERROR | EVENT_JOB_MISSED | EVENT_JOB_EXECUTED)

    global _scheduler_ref, _conn_factory_ref, _regel0_llm_client_ref
    _scheduler_ref = scheduler
    _conn_factory_ref = db_conn_factory
    _regel0_llm_client_ref = gemini_client
    return scheduler

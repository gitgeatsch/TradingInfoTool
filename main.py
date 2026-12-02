"""Einstiegspunkt: DB init -> Erstimport (falls noetig) -> Scheduler -> UI."""
from __future__ import annotations

import logging
import os
import sys
import threading
from logging.handlers import RotatingFileHandler
from pathlib import Path

import config
import database.db as db
import ui.app as app
from api.coingecko import CoinGeckoClient
from api.gemini import GeminiClient
from api.history import backfill_all
from api.groq import GroqClient
from api.mistral import MistralClient
from api.openrouter import DEFAULT_MODEL as OPENROUTER_MODELL
from api.openrouter import OpenRouterClient
from api.zai import ZaiClient
from api.kraken import KrakenClient
from api.kraken_history import backfill_all_ohlc
from api.yfinance_client import YFINANCE_HISTORY_UNRELIABLE_TICKERS
from importer.excel_import import import_holdings
from scheduler.background import build_scheduler

# U-12-Minimalfix (2026-07-09): bisher NUR Konsole - laeuft die App ohne sichtbares
# Terminal (z.B. als Hintergrundprozess), waren alle Fehler unwiederbringlich
# verloren. Rotierende Datei (max. 5 MB x 3, UTF-8) daneben, damit es auch dann
# eine Log-Datei zum Nachschauen gibt.
LOG_PATH = Path(__file__).resolve().parent / "data" / "tradinginfotool.log"
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    handlers=[
        logging.StreamHandler(),
        RotatingFileHandler(LOG_PATH, maxBytes=5_000_000, backupCount=3, encoding="utf-8"),
    ],
)
# ⚠️⚠️ SCHLUESSEL AUS DEM LOG (15.09.2026, Befund 2.453-fredkey): `requests`
# schreibt bei HTTP-Fehlern die volle URL samt `api_key=` in die Meldung - die
# FRED-Warnungen trugen den Schluessel so in die Log-Datei und von dort in den
# Export im Austauschordner. Maskiert wird die fertige Zeile, auch Tracebacks.
from geheimnisse import maskiere_handler

maskiere_handler(logging.getLogger().handlers)
logger = logging.getLogger(__name__)


class _YfinanceKnownThinTickerFilter(logging.Filter):
    """Unterdrueckt NUR die bereits bestaetigten 'possibly delisted'-Meldungen
    fuer die bekannten duenn gehandelten Ticker (2026-07-16, Notebook-Log-
    Analyse: 2.637 ERROR-Zeilen ueber 4 Tage; 2026-07-19 um X136.BE/IS0C.DE
    ergaenzt, gleiches Muster - siehe
    api/yfinance_client.py::YFINANCE_HISTORY_UNRELIABLE_TICKERS). Kein
    Fehler in unserem Code (fast_info liefert trotzdem einen Kurs), aber
    massives Log-Rauschen bei jedem Preis-Refresh-Zyklus. Bewusst NICHT
    pauschal jede 'possibly delisted'-Meldung unterdrueckt (P-10) - ein
    bisher unbekanntes/neu betroffenes Symbol bleibt weiterhin sichtbar."""

    def filter(self, record: logging.LogRecord) -> bool:
        if record.name != "yfinance" or "possibly delisted" not in record.getMessage():
            return True
        return not any(t in record.getMessage() for t in YFINANCE_HISTORY_UNRELIABLE_TICKERS)


logging.getLogger("yfinance").addFilter(_YfinanceKnownThinTickerFilter())


def _show_startup_error(title: str, message: str, email_empfaenger: str | None = None) -> None:
    """Betriebssicherheit (2026-07-12): ein unbehandelter Crash VOR der UI landet
    per sys.excepthook nur auf stderr, NICHT durch die logging-Handler oben - laeuft
    die App ohne sichtbares Terminal (z.B. Verknuepfung am 24/7-Notebook), ist das
    sonst komplett unsichtbar. Baut einen minimalen, versteckten Tk-Root nur fuer
    den Dialog, da die eigentliche App-Hauptschleife an dieser Stelle noch nicht laeuft.

    E-Mail-Benachrichtigung (U-8, 2026-07-12): best-effort, wenn `email_empfaenger`
    gesetzt ist - Dialog + Logdatei bleiben so oder so die primaere Absicherung,
    ein E-Mail-Fehlschlag (z.B. kein App-Passwort gesetzt) wird von
    send_notification_email() selbst abgefangen (P-8/P-10)."""
    import tkinter as tk
    from tkinter import messagebox

    root = tk.Tk()
    root.withdraw()
    messagebox.showerror(title, message)
    root.destroy()

    if email_empfaenger:
        from api.email_notify import send_notification_email

        send_notification_email(f"TradingInfoTool: {title}", message, email_empfaenger)


def main() -> None:
    config.load_env()
    coingecko_api_key = os.environ.get("COINGECKO_API_KEY")
    if coingecko_api_key:
        logger.info("CoinGecko API-Key gefunden (100 Req/Min statt 30).")
    else:
        logger.info("Kein CoinGecko API-Key gesetzt - anonymer Zugriff (30 Req/Min).")

    # KI-Ebene: config.yaml agent.ai_provider waehlt zwischen "lokal" (Architektur-
    # Seam vorbereitet, siehe api/local_model.py - noch nicht implementiert, wirft
    # bei tatsaechlicher Nutzung bewusst NotImplementedError statt still zu
    # scheitern, P-10) und jedem anderen Wert (= remote, echter Groq-Client falls
    # GROQ_API_KEY gesetzt ist - siehe unten fuer den eingeschraenkten Einsatzzweck
    # seit 2026-07-26).
    try:
        ai_provider = config.load_config().get("agent", {}).get("ai_provider", "groq")
    except Exception as exc:
        logger.exception("config.yaml konnte nicht geladen werden")
        _show_startup_error(
            "TradingInfoTool - Start fehlgeschlagen",
            f"Basisinfos/config.yaml konnte nicht geladen werden:\n\n{exc}\n\n"
            "Details in der Logdatei (data/tradinginfotool.log).",
        )
        sys.exit(1)

    # E-Mail-Benachrichtigung (U-8, 2026-07-12): erst HIER ermittelbar, da
    # config.yaml gerade erst erfolgreich geladen wurde - der Config-Lade-Fehler
    # oben bleibt bewusst OHNE E-Mail-Versuch (Empfaenger-Adresse an der Stelle
    # noch unbekannt). Nur bei den beiden folgenden echten fatalen Stellen
    # verdrahtet, nicht beim nicht-fatalen Erstimport-Fehler weiter unten.
    email_cfg = config.load_config().get("benachrichtigung", {}).get("email", {})
    email_empfaenger = email_cfg.get("empfaenger") if email_cfg.get("aktiv", False) else None

    # Groq (2026-07-26, Nutzer-Entscheidung): aus der AUTOMATISCHEN Produktions-
    # Fallback-Kette entfernt (siehe agent/krypto/budget_allocator.py) -
    # reproduzierter Test zeigte "413 Payload Too Large" bei 2 von 3 echten
    # Signal-Payloads (Free-Tier-Kontextlimit reicht fuer den inzwischen stark
    # gewachsenen Fakten-Umfang pro Signal nicht mehr aus), plus 0 jemals
    # aufgeloeste Signale in provider_performance seit Mistral Prio-1 wurde.
    # Der Client selbst bleibt aber verfuegbar (bewusst NICHT wie Cerebras
    # geloescht) - fuer manuelle Einzelklick-Analysen (ui/hebel_view.py/
    # ui/signals_view.py, niedriges Volumen, beaufsichtigt) und fuer
    # Qualitaets-/Vergleichstests bleibt Groq ein nuetzlicher, kostenloser
    # vierter Datenpunkt neben Mistral/Gemini/Z.ai.
    groq_api_key = os.environ.get("GROQ_API_KEY")
    if ai_provider == "lokal":
        from api.local_model import LocalModelClient

        groq_client = LocalModelClient()
        logger.info("KI-Ebene: lokal (config.yaml agent.ai_provider) - Architektur-Seam, noch nicht implementiert.")
    elif groq_api_key:
        groq_client = GroqClient(api_key=groq_api_key)
        logger.info(
            "Groq API-Key gefunden - nur fuer manuelle Einzelklick-Analysen/Qualitaetsvergleiche "
            "verfuegbar, nicht mehr Teil der automatischen Budget-Allocator-Kette."
        )
    else:
        groq_client = None
        logger.info("Kein GROQ_API_KEY gesetzt - manuelle Groq-Einzelklick-Analyse deaktiviert.")

    mistral_api_key = os.environ.get("MISTRAL_API_KEY")
    if mistral_api_key:
        mistral_client = MistralClient(api_key=mistral_api_key)
        logger.info(
            "Mistral API-Key gefunden - DRITTE und letzte Stufe der "
            "Signal-Kette (Gemini -> OpenRouter -> Mistral)."
        )
    else:
        # P-8: Mistral ist rein additiv (letzte, optionale Stufe) - ohne Key
        # endet die Kette bei OpenRouter.
        mistral_client = None
        logger.info("Kein MISTRAL_API_KEY gesetzt - Mistral-Fallback-Stufe deaktiviert.")

    zai_api_key = os.environ.get("ZAI_API_KEY")
    if zai_api_key:
        zai_client = ZaiClient(api_key=zai_api_key)
        logger.info(
            "Z.ai API-Key gefunden - GEGENPRUEFUNG, NICHT Teil der "
            "Signal-Kette (2026-07-20, unverifizierte Kapazitaet, siehe Memory "
            "reference_llm_provider_recherche_uebersicht.md)."
        )
    else:
        # P-8: Z.ai ist rein additiv (Gegenpruefung) - ohne Key bleibt die
        # Signal-Kette unveraendert, nur die Gegenpruefung entfaellt.
        zai_client = None
        logger.info("Kein ZAI_API_KEY gesetzt - Z.ai-Gegenpruefung deaktiviert.")

    # OPENROUTER (2026-08-07 fuer die Gegenpruefung, 2026-08-09 zusaetzlich fuer
    # die Signal-Kette). Siehe api/openrouter.py - kurz: Mistral ist
    # kostenpflichtig geworden, danach trug Gemini allein alle 142 Signale.
    #
    # ZWEI GETRENNTE SCHALTER, ABSICHTLICH:
    #   gegenpruefung.openrouter_aktiv     -> ersetzt Z.ai bei der Gegenpruefung
    #   budget_allocator.openrouter_aktiv  -> ZWEITE Stufe der Signal-Kette
    # Das sind zwei verschiedene Entscheidungen an zwei verschiedenen Stellen
    # der Pipeline. Einen umzulegen darf den anderen nicht mitnehmen.
    #
    # Der Datenschutz-Grund, der den Client bis zum 08.08. aus der Signal-Kette
    # heraushielt, ist ENTFALLEN: Gemini hat laut eigener Doku nicht abwaehlbare
    # Trainings-Nutzung und trug 100 % der Signale - das Regelwerk war also
    # laengst Trainingsmaterial. Nutzer-Entscheidung 08.08.: Trainings-Nutzung
    # fuer die Signal-Kette akzeptiert, fuer beide Anbieter gemeinsam.
    openrouter_api_key = os.environ.get("OPENROUTER_API_KEY")
    # Der Key allein schaltet NICHTS um (2026-08-07). Die .env wird als Ganzes
    # zwischen Desktop und Notebook synchronisiert - ein Schluessel in einer
    # Datei ist keine Betriebsentscheidung. Erst der ausdrueckliche Schalter in
    # config.yaml aktiviert OpenRouter, und der wird gesetzt, wenn der
    # Desktop-Test Erreichbarkeit, Format und Urteilsuebereinstimmung belegt hat.
    openrouter_aktiv = bool(
        (config.load_config().get("gegenpruefung") or {}).get("openrouter_aktiv", False)
    )
    if openrouter_api_key and openrouter_aktiv:
        gegenpruefung_client = OpenRouterClient(api_key=openrouter_api_key)
        logger.info(
            "OpenRouter API-Key gefunden - uebernimmt die Gegenpruefung (%s). Z.ai bleibt "
            "als Rueckfall, falls OpenRouter ausfaellt. NICHT Teil der Signal-Kette.",
            OPENROUTER_MODELL,
        )
    else:
        gegenpruefung_client = zai_client
        if openrouter_api_key and not openrouter_aktiv:
            logger.info(
                "OpenRouter-Key vorhanden, aber gegenpruefung.openrouter_aktiv=false - "
                "Gegenpruefung laeuft unveraendert ueber Z.ai (Schalter erst nach dem "
                "Desktop-Test umlegen)."
            )
        else:
            logger.info(
                "Kein OPENROUTER_API_KEY gesetzt - Gegenpruefung laeuft wie bisher ueber Z.ai."
            )

    # DRITTE STUFE DER SIGNAL-KETTE (2026-08-09). EIGENE Client-Instanz, nicht
    # dieselbe wie fuer die Gegenpruefung: der Client haelt einen Mindestabstand
    # von 3 s als Instanz-Zustand. Eine geteilte Instanz wuerde die
    # Gegenpruefungs-Threads und die Signal-Kette gegenseitig ausbremsen, und
    # `letztes_modell` (welches Modell hat geantwortet) wuerde sich zwischen
    # beiden Verwendungen ueberschreiben - die Provider-Auswertung waere dann
    # gelogen.
    kette_openrouter_aktiv = bool(
        (config.load_config().get("budget_allocator") or {}).get("openrouter_aktiv", False)
    )
    # SEIT 2026-08-09 (C4) VOLLSTAENDIG VERDRAHTET. Bis dahin stand hier nur eine
    # Warnung, weil ein uebergebener, aber nirgends benutzter Client eine stille
    # Attrappe gewesen waere. Jetzt benutzen ihn beide Ketten
    # (budget_allocator.py und multi_asset_batch.py), jeweils als zweite Stufe
    # zwischen Gemini und Mistral.
    if openrouter_api_key and kette_openrouter_aktiv:
        kette_openrouter_client = OpenRouterClient(api_key=openrouter_api_key)
        logger.info(
            "OpenRouter ist zweite Stufe der Signal-Kette (Gemini -> OpenRouter -> Mistral), "
            "eigene Client-Instanz getrennt von der Gegenpruefung."
        )
    else:
        kette_openrouter_client = None
        if openrouter_api_key and not kette_openrouter_aktiv:
            logger.info(
                "OpenRouter-Key vorhanden, aber budget_allocator.openrouter_aktiv=false - "
                "die Signal-Kette laeuft ohne ihn (Gemini -> Mistral)."
            )

    gemini_api_key = os.environ.get("GEMINI_API_KEY")
    if gemini_api_key:
        gemini_client = GeminiClient(api_key=gemini_api_key)
        logger.info(
            "Gemini API-Key gefunden - ERSTE Stufe der Signal-Kette "
            "(Gemini -> OpenRouter -> Mistral), 500 Aufrufe/Tag je Modell."
        )
    else:
        # P-8: ohne Gemini-Key beginnt die Kette bei OpenRouter.
        gemini_client = None
        logger.info("Kein GEMINI_API_KEY gesetzt - Gemini-Fallback-Stufe deaktiviert.")

    fred_api_key = os.environ.get("FRED_API_KEY")
    if fred_api_key:
        logger.info("FRED API-Key gefunden - Leitzinsen/CPI/M2/ISM-Ersatz im Makro-Kontext verfügbar.")
    else:
        # Ebenfalls optional (P-8) - ohne Key bleiben nur BTC-Dominanz/Fear&Greed/PBoC
        # im Makro-Kontext (agent/krypto/pipeline.py degradiert sauber, kein Absturz).
        logger.info("Kein FRED_API_KEY gesetzt - Fed/EZB/M2/CPI/ISM-Ersatz/BoJ/BoK bleiben leer.")

    bitpanda_api_key = os.environ.get("BITPANDA_API_KEY")
    if bitpanda_api_key:
        logger.info("Bitpanda API-Key gefunden - Bestands-/Cash-Reserve-Abgleich verfügbar.")
    else:
        # P-8: manuelle Excel-Import/Export- und Fiat-Cash-Eingabe (Portfolio-Tab)
        # bleiben ohne Key voll nutzbar, nur der Live-Abgleich ist deaktiviert.
        logger.info("Kein BITPANDA_API_KEY gesetzt - Bestandsabgleich mit Bitpanda deaktiviert.")
    # Schritt 61 Stufe 1.7 (G3): fehlt ein Bitpanda-Schluessel, eine Mail je Start -
    # vorher stand das nur als INFO im Log. Nennt nur die Namen, nie Werte.
    try:
        from agent import schluessel_wache as _SW
        _fehlend = _SW.fehlende_beim_start(dict(os.environ))
        if _fehlend:
            logger.warning("Beim Start fehlt: %s - Mail mit Handlung verschickt",
                           ", ".join(_SW.SCHLUESSEL[k]["variable"] for k in _fehlend))
    except Exception:                                        # noqa: BLE001
        logger.exception("Pruefung fehlender Schluessel beim Start fehlgeschlagen")

    try:
        watchlist = config.get_watchlist()
    except Exception as exc:
        logger.exception("Watchlist konnte nicht aus config.yaml geladen werden")
        _show_startup_error(
            "TradingInfoTool - Start fehlgeschlagen",
            f"Watchlist konnte nicht aus Basisinfos/config.yaml geladen werden:\n\n{exc}\n\n"
            "Details in der Logdatei (data/tradinginfotool.log).",
            email_empfaenger=email_empfaenger,
        )
        sys.exit(1)

    try:
        conn = db.get_connection()
        db.init_db(conn)
    except Exception as exc:
        logger.exception("Datenbank konnte nicht initialisiert werden")
        _show_startup_error(
            "TradingInfoTool - Start fehlgeschlagen",
            f"Datenbank konnte nicht initialisiert werden:\n\n{exc}\n\n"
            "Details in der Logdatei (data/tradinginfotool.log).",
            email_empfaenger=email_empfaenger,
        )
        sys.exit(1)

    if db.is_first_run(conn):
        try:
            result = import_holdings(conn)
            logger.info("Erstimport: %d Bestände importiert.", result.imported_count)
            for warning in result.warnings:
                logger.warning(warning)
        except Exception as exc:
            # NICHT fatal (anders als Config/DB oben) - die App kann mit leeren
            # Bestaenden starten, der Nutzer kann jederzeit ueber "Datei -> Bestaende
            # aus Datei importieren..." nachholen (identischer Codepfad).
            logger.exception("Erstimport aus Assets.xlsx fehlgeschlagen")
            _show_startup_error(
                "TradingInfoTool - Erstimport fehlgeschlagen",
                f"Bestände aus Basisinfos/Assets.xlsx konnten nicht importiert werden:"
                f"\n\n{exc}\n\nDie App startet trotzdem mit leeren Beständen - du kannst "
                "sie später über \"Datei → Bestände aus Datei importieren…\" nachholen.",
            )

    coingecko_client = CoinGeckoClient(api_key=coingecko_api_key)

    # E-214 B1 (02.12.2026): mit Schalter coingecko_kurshistorie AUS keine Erstbefuellung aus CoinGecko (und keine Marke)
    import api.history as _AH
    if db.is_history_first_run(conn) and _AH.aktiv():
        results = backfill_all(coingecko_client, conn, watchlist)
        degraded = [r for r in results if r.degraded]
        logger.info(
            "Historie-Erstbefüllung: %d/%d Assets, %d degradiert",
            len(results) - len(degraded),
            len(results),
            len(degraded),
        )
        for r in degraded:
            logger.warning("Historie für %s unvollständig: %s", r.coingecko_id, r.reason)
        db.mark_history_backfilled(conn)

    kraken_client = KrakenClient()

    if db.is_ohlc_first_run(conn):
        ohlc_results = backfill_all_ohlc(kraken_client, conn, watchlist)
        ohlc_skipped = [r for r in ohlc_results if r.skipped]
        ohlc_degraded = [r for r in ohlc_results if r.degraded]
        logger.info(
            "Kraken-OHLC-Erstbefüllung: %d/%d Assets, %d ohne Kraken-Listing, %d degradiert",
            len(ohlc_results) - len(ohlc_skipped) - len(ohlc_degraded),
            len(ohlc_results),
            len(ohlc_skipped),
            len(ohlc_degraded),
        )
        for r in ohlc_degraded:
            logger.warning("Kraken-OHLC für %s unvollständig: %s", r.symbol, r.reason)
        db.mark_ohlc_backfilled(conn)

    conn.close()

    bg_scheduler = build_scheduler(
        coingecko_client=coingecko_client,
        kraken_client=kraken_client,
        db_conn_factory=db.get_connection,
        # 2026-07-23, Restart-Fix (siehe Memory project_watchlist_live_reload_fix):
        # echte Funktionsreferenz statt Lambda um die beim Start eingefrorene
        # `watchlist`-Variable - jeder Scheduler-Job ruft config.get_watchlist()
        # selbst zu Beginn seines eigenen Laufs auf (siehe scheduler/background.py).
        # ⚠️ RICHTIGGESTELLT 14.10.2026 (P18b): hier stand "liest bei JEDEM Aufruf frisch
        # aus config.yaml" - falsch, load_config haelt die Datei im Speicher; die GUI-
        # Schreibwege leeren ihn (ein Prozess). Die Ergaenzung (Datenbank) wird je Aufruf gelesen.
        watchlist_provider=config.get_watchlist,
        groq_client=groq_client,
        gemini_client=gemini_client,
        fred_api_key=fred_api_key,
        bitpanda_api_key=bitpanda_api_key,
        mistral_client=mistral_client,
        zai_client=gegenpruefung_client,
        # EIGENE Instanz, nicht `gegenpruefung_client` (2026-08-09, C4): der
        # OpenRouter-Client haelt einen Mindestabstand von 3 s als
        # Instanz-Zustand, und `letztes_modell` merkt sich, welches Modell
        # geantwortet hat. Eine geteilte Instanz wuerde beide Verwendungen
        # gegenseitig ausbremsen und die Provider-Auswertung verfaelschen.
        openrouter_client=kette_openrouter_client,
    )
    bg_scheduler.start()

    # Remote-Steuer-Seite (2026-07-11, ueber Tailscale erreichbar, siehe
    # Basisinfos/Regelwerksmanual.md Kap. 12/13) - P-8: ohne Token bleibt sie
    # komplett deaktiviert, kein lauschender Port. Eingebettet als Hintergrund-
    # Thread im selben Prozess (kein separater Prozess noetig, siehe remote/server.py
    # Modul-Docstring) - nutzt dieselben bereits instanziierten Clients wieder.
    remote_access_token = os.environ.get("REMOTE_ACCESS_TOKEN")
    if remote_access_token:
        from remote.server import create_app, run_remote_server

        remote_app = create_app(
            coingecko_client=coingecko_client,
            kraken_client=kraken_client,
            groq_client=groq_client,
            conn_factory=db.get_connection,
            watchlist_provider=config.get_watchlist,
            fred_api_key=fred_api_key,
            access_token=remote_access_token,
            log_path=LOG_PATH,
        )
        threading.Thread(target=run_remote_server, args=(remote_app,), daemon=True).start()
        logger.info("Remote-Steuer-Seite gestartet (Port %d, nur ueber Tailscale/lokales Netz erreichbar).", 8765)
    else:
        logger.info("Kein REMOTE_ACCESS_TOKEN gesetzt - Remote-Steuer-Seite deaktiviert (P-8).")

    try:
        app.run_app(
            db_conn_factory=db.get_connection,
            watchlist=watchlist,
            coingecko_client=coingecko_client,
            kraken_client=kraken_client,
            groq_client=groq_client,
            gemini_client=gemini_client,
            fred_api_key=fred_api_key,
            bitpanda_api_key=bitpanda_api_key,
            mistral_client=mistral_client,
            zai_client=gegenpruefung_client,
        )
    finally:
        bg_scheduler.shutdown(wait=False)


if __name__ == "__main__":
    main()

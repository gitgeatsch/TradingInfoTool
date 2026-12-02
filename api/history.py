"""Backfill und inkrementelles Update der historischen Kursdaten (price_history, Kap. 8/11).

Nutzt /coins/{id}/market_chart (CoinGecko Free Tier: echte Tagesdaten fuer >90 Tage,
bis zu 365 Tage). Erstlauf: voller Jahres-Call je Waehrung. Danach nur die Luecke seit
dem letzten gespeicherten Tag nachladen (+ Puffer fuer UTC-Bucket-Verschiebungen).
"""
from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import datetime, timezone

import database.db as db
from database.models import PriceHistoryPoint

logger = logging.getLogger(__name__)

FULL_BACKFILL_DAYS = 365
INCREMENTAL_BUFFER_DAYS = 3

# E-214 B1 (02.12.2026, Nutzer: *"B1 Abschalten"*, Voranalyse Scheideweg §24.16): die CoinGecko-Tageshistorie wird nicht mehr
# gespeichert - CoinGecko § 6.2 verbietet das Speichern, § 6.1 erlaubt nur einen 24-h-Zwischenspeicher. Der Schalter sperrt an der
# QUELLE (backfill_history/backfill_all), damit auch ein Nebenweg (Marktscan, alte Pipeline, GUI-Knoepfe) nichts mehr holt.
SCHALTER = "coingecko_kurshistorie"
GRUND_AUS = "Kurs-Historie von CoinGecko abgeschaltet (CoinGecko-Bedingungen, E-214)"


def aktiv(schalter_pfad: str | None = None) -> bool:
    """Darf die CoinGecko-Tageshistorie geholt und gespeichert werden? Je Aufruf frisch (quellen_schalter); im Fehlerfall NEIN."""
    try:
        import quellen_schalter as _QS
        return _QS.aktiv(SCHALTER, schalter_pfad)
    except Exception:                                          # noqa: BLE001
        logger.exception("Schalter %s nicht lesbar - Kurs-Historie gilt als AUS", SCHALTER)
        return False


def _ist_betriebsgeraet() -> bool:
    from api.bitpanda_kurse import ist_betriebsgeraet
    return ist_betriebsgeraet()


META_GESAEUBERT = "price_history_gesaeubert_am"


def ausdruecklich_aus(schalter_pfad: str | None = None) -> bool:
    """Nur fuer das unwiderrufliche LEEREN: der Schalter steht in der Datei AUSDRUECKLICH auf false und die Datei hat keine
    Maengel. `aktiv()` faellt bei fehlender/defekter Datei auf AUS (richtig fuer den Abruf) - fuer ein Loeschen waere das
    zu wenig: eine beim Pull kurz fehlende Datei loeschte sonst 87.000 Zeilen, ohne dass jemand AUS gesetzt hat
    (Gegenpruefung 02.12.)."""
    try:
        import quellen_schalter as _QS
        return _QS.lade(schalter_pfad).get(SCHALTER) is False and not _QS.maengel(schalter_pfad)
    except Exception:                                          # noqa: BLE001
        logger.exception("Schalter %s nicht pruefbar - price_history wird NICHT geleert", SCHALTER)
        return False


def leere_price_history(conn, betrieb: bool | None = None, schalter_pfad: str | None = None) -> int | None:
    """E-214 B1: `price_history` vollstaendig leeren - nur mit Schalter AUSDRUECKLICH aus (`ausdruecklich_aus`) und nur am
    Betriebsgeraet (oder `betrieb=True`).

    Mit `secure_delete`, je coingecko_id ein Commit (kurze Sperre fuer die laufenden Jobs, wie K5-a). ⚠️ `secure_delete` nullt
    nur, was beim LOESCHEN frei wird - Reste, die beim frueheren Einfuegen im freien Bereich einer Seite liegen blieben (z. B.
    in der Wurzelseite nach einer Teilung), bleiben stehen (Paket Kurshistorie, 02.12.: 3 von 476 Marken). Darum wird die
    leere Tabelle danach in EINER Transaktion mit demselben Schema neu angelegt (DROP + CREATE): dabei werden alle ihre
    Seiten frei und genullt. Danach ein voller WAL-Checkpoint, dessen Ergebnis geprueft wird. Erst wenn beides gelungen ist,
    steht die Marke `META_GESAEUBERT` - bis dahin wiederholt jeder Lauf die Saeuberung, auch bei schon leerer Tabelle (bricht
    ein Lauf nach den DELETEs ab, holt der naechste DROP und Checkpoint nach; Gegenpruefung 02.12.). Kein VACUUM
    (900-MB-Datei, minutenlange Sperre). -> geloeschte Zeilen (0 = nichts mehr zu loeschen), None = nicht gelaufen."""
    import sqlite3

    if not ausdruecklich_aus(schalter_pfad):
        return None
    if not (_ist_betriebsgeraet() if betrieb is None else betrieb):
        return None
    ids = [r[0] for r in conn.execute("SELECT DISTINCT coingecko_id FROM price_history").fetchall()]
    marke = conn.execute("SELECT value FROM meta WHERE key = ?", (META_GESAEUBERT,)).fetchone()
    if not ids and marke and marke[0]:
        return 0
    vorher = conn.execute("PRAGMA secure_delete").fetchone()[0]
    conn.commit()                                                # offene Transaktion des Aufrufers abschliessen
    conn.execute("PRAGMA secure_delete = ON")
    n = 0
    neu_angelegt = False
    try:
        if ids:
            conn.execute("DELETE FROM meta WHERE key = ?", (META_GESAEUBERT,))
            conn.commit()
        for cid in ids:
            if cid is None:
                n += conn.execute("DELETE FROM price_history WHERE coingecko_id IS NULL").rowcount
            else:
                n += conn.execute("DELETE FROM price_history WHERE coingecko_id = ?", (cid,)).rowcount
            conn.commit()
        schema = [r[0] for r in conn.execute(
            "SELECT sql FROM sqlite_master WHERE tbl_name = 'price_history' AND sql IS NOT NULL "
            "ORDER BY CASE type WHEN 'table' THEN 0 ELSE 1 END").fetchall()]
        if schema and conn.execute("SELECT COUNT(*) FROM price_history").fetchone()[0] == 0:
            conn.execute("BEGIN IMMEDIATE")
            try:
                conn.execute("DROP TABLE price_history")
                for q in schema:
                    conn.execute(q)
                conn.commit()
                neu_angelegt = True
            except Exception:
                conn.rollback()
                raise
    finally:
        conn.execute("PRAGMA secure_delete = %d" % int(vorher))
    try:
        busy, _log, _kopiert = conn.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
    except sqlite3.Error as exc:
        busy = 1
        logger.info("price_history: Checkpoint nicht moeglich (%s)", exc)
    if neu_angelegt and not busy:
        conn.execute("INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)",
                     (META_GESAEUBERT, datetime.now(timezone.utc).isoformat()))
        conn.commit()
        conn.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        logger.info("Kurs-Historie CoinGecko geleert (E-214 B1): %d Zeilen aus price_history geloescht (secure_delete), %d Coins, "
                    "Tabelle neu angelegt, Checkpoint vollstaendig - gesaeubert", n, len(ids))
    else:
        logger.warning("Kurs-Historie CoinGecko (E-214 B1): %d Zeilen geloescht, aber Saeuberung UNVOLLSTAENDIG (neu angelegt: %s, "
                       "Checkpoint belegt: %s) - der naechste Lauf wiederholt sie", n, neu_angelegt, bool(busy))
    return n


def stand(conn, schalter_pfad: str | None = None) -> dict:
    """Fuer Diagnose und Suite: Schalter, Zeilen, Coins, juengster Tag."""
    z = conn.execute("SELECT COUNT(*), COUNT(DISTINCT coingecko_id), MAX(date) FROM price_history").fetchone()
    return {"aktiv": aktiv(schalter_pfad), "zeilen": z[0], "coins": z[1], "juengster": z[2]}


@dataclass
class HistoryUpdateResult:
    coingecko_id: str
    points_upserted: int
    degraded: bool = False
    reason: str | None = None


def _bucket_prices_by_date(raw_prices: list) -> dict[str, float]:
    """raw_prices: [[timestamp_ms, price], ...] -> {date: price} (letzter Punkt je Tag)."""
    buckets: dict[str, float] = {}
    for timestamp_ms, price in raw_prices:
        date = datetime.fromtimestamp(timestamp_ms / 1000, tz=timezone.utc).date().isoformat()
        buckets[date] = price
    return buckets


def backfill_history(
    client, conn, asset, days: int = FULL_BACKFILL_DAYS,
    currencies: tuple[str, ...] = ("usd", "eur"),
) -> HistoryUpdateResult:
    # 2026-07-20, echter Notebook-Fund (API-Health-Log: ".../coins/None/market_chart"
    # 404) - ein Krypto-Asset ohne aufgeloeste coingecko_id (z.B. frisch per Auto-Add
    # angelegt, Aufloesung noch ausstehend/fehlgeschlagen) loeste hier taeglich zwei
    # sinnlose CoinGecko-Calls aus, die ohnehin nur per try/except abgefangen wurden.
    # Klarer Skip statt stillem Fehlschlag (P-10).
    if not aktiv():
        return HistoryUpdateResult(asset.coingecko_id, 0, degraded=True, reason=GRUND_AUS)
    if not asset.coingecko_id:
        return HistoryUpdateResult(
            coingecko_id=asset.coingecko_id, points_upserted=0, degraded=True,
            reason="Keine coingecko_id vorhanden - Historie-Abruf übersprungen.",
        )
    last_date = db.get_last_history_date(conn, asset.coingecko_id)
    if last_date is None:
        fetch_days = days
    else:
        last = datetime.fromisoformat(last_date).date()
        today = datetime.now(timezone.utc).date()
        gap_days = (today - last).days
        fetch_days = max(gap_days + INCREMENTAL_BUFFER_DAYS, 1)

    # USD und EUR unabhaengig voneinander versuchen: schlaegt eine Waehrung fehl, soll die
    # andere (falls erfolgreich) trotzdem gespeichert werden, statt beides zu verwerfen (P-10 -
    # transparent degradiert statt komplett leer bei einem Teilausfall).
    usd_by_date: dict[str, float] = {}
    eur_by_date: dict[str, float] = {}
    errors: list[str] = []

    if "usd" in currencies:
        try:
            usd_data = client.get_market_chart(asset.coingecko_id, "usd", fetch_days)
            usd_by_date = _bucket_prices_by_date(usd_data.get("prices", []))
        except Exception as exc:
            errors.append(f"USD: {exc}")
            logger.info("Historie-Abruf (USD) für %s fehlgeschlagen: %s", asset.symbol, exc)

    if "eur" in currencies:
        try:
            eur_data = client.get_market_chart(asset.coingecko_id, "eur", fetch_days)
            eur_by_date = _bucket_prices_by_date(eur_data.get("prices", []))
        except Exception as exc:
            errors.append(f"EUR: {exc}")
            logger.info("Historie-Abruf (EUR) für %s fehlgeschlagen: %s", asset.symbol, exc)

    all_dates = sorted(set(usd_by_date) | set(eur_by_date))

    if not all_dates:
        reason = "; ".join(errors) if errors else "Keine Datenpunkte erhalten"
        return HistoryUpdateResult(asset.coingecko_id, 0, degraded=True, reason=reason)

    fetched_at = datetime.now(timezone.utc).isoformat()
    points = [
        PriceHistoryPoint(
            coingecko_id=asset.coingecko_id,
            date=date,
            price_usd=usd_by_date.get(date),
            price_eur=eur_by_date.get(date),
            fetched_at=fetched_at,
        )
        for date in all_dates
    ]

    db.upsert_price_history_points(conn, points)

    if errors:
        return HistoryUpdateResult(
            asset.coingecko_id, len(points), degraded=True, reason="; ".join(errors)
        )
    return HistoryUpdateResult(asset.coingecko_id, len(points))


def backfill_all(client, conn, watchlist) -> list[HistoryUpdateResult]:
    if not aktiv():
        logger.info("Historie-Abruf uebersprungen: %s (quellen_schalter %s)", GRUND_AUS, SCHALTER)
        return []
    results = []
    for asset in watchlist:
        result = backfill_history(client, conn, asset)
        results.append(result)
        if result.degraded:
            logger.info(
                "Historie für %s (%s) unvollständig: %s",
                asset.symbol,
                asset.coingecko_id,
                result.reason,
            )
    return results

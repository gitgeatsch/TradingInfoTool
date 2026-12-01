"""E-212 P-b: der freie Umlauf von CoinGecko nur noch als TAGESWERT (01.12.2026; Voranalyse_Scheideweg §24.15).

Nutzer 01.12.2026: *"P-b sofort"* - auf die Vorlage §24.15 (Pakete P-a, P-b, P-c).

WARUM: CoinGecko-API-Bedingungen § 6.2 verbieten Speichern und Ableiten, erlaubt ist nur Caching nach § 6.1 (Auffrischen mindestens
alle 24 h). Die NB-Reihe ``data/umlaufmenge_cg.db`` wuchs seit 08.09.2026 je Tag um einen Punkt je Coin, die Zusatz-Coins holten beim
Erstabruf 365 Tage. Gelesen wurde der Verlauf von ZWEI Stellen:

    B4-Klassen     brauchen nur den Umlauf am Stichtag (gemessen 01.12.: nur Stichtag 0,2 % anderes Fuenftel, 6 von 3.708 an zehn
                   Stichtagen; Gegenweg 0,88 % Grenzwechsel) -> ``spot_abbau`` nimmt ihn jetzt auch fuer die Vormonate (C5)
    Verwaesserung  braucht 90 Tage -> mit dem Schalter AUS abgeschaltet (Faktzeile faellt in REGEL0-, B1-, B3-, B4-Mail und auf der
                   Statusseite weg)

WAS HIER GESCHIEHT (Job ``externe_reihen`` 06:35, nach ``hole_umlaufmenge_cg.taeglich``), nur mit ``coingecko_umlauf_verlauf`` AUS:
  ``kuerze``        in der NB-BETRIEBSKOPIE (Marke ``_nur_betrieb`` - die Desktop-Messbasis traegt sie nicht und wird nie
                    angefasst): je Coin bleibt nur der JUENGSTE Wert, und auch der nur, wenn er hoechstens ``HOECHSTALTER_TAGE`` alt
                    ist (die Lesegrenze von B4); ``umlaufmenge_zusatz`` und ``abruf_zusatz`` werden geleert. ``secure_delete``, danach
                    VACUUM - die geloeschten Werte stehen nicht mehr in der Datei.
  ``kuerze_ablage`` in ``spot_betrieb.db`` die abgeleiteten Tabellen ``verw_universum`` und ``verw_grenzen`` leeren (Verwaesserung je Stichtag) - nur am
                    Betriebsgeraet (``api.bitpanda_kurse.ist_betriebsgeraet``).

⚠️ UNWIDERRUFLICH - so entschieden (P-b: *"sofort"*). Die Desktop-Messbasis (volle Reihe ab 09/2025) bleibt Messbasis; ob sie bleibt,
ist eine eigene Frage wie K5. ⚠️ Die abgeleiteten B4-Fuenftel (``abbau_fuenftel``) bleiben - sie SIND die Regel (Voranalyse: GELB).
"""
from __future__ import annotations

import logging
import os
import sqlite3
from datetime import date, timedelta

logger = logging.getLogger(__name__)

SCHALTER = "coingecko_umlauf_verlauf"
HOECHSTALTER_TAGE = 7                     # = Lesegrenze von B4 (spot_abbau._asof) - aelter liest ohnehin niemand
MARKE = "_nur_betrieb"
VACUUM_AB_ZEILEN = 1000                   # mehr geloeschte Werte = die erste, grosse Kuerzung; sonst reicht secure_delete


def verlauf_an(pfad: str | None = None) -> bool:
    """Wird der Umlauf-VERLAUF gehalten? Faellt der Schalter-Import aus, gilt AUS (Vorgabe, E-212)."""
    try:
        import quellen_schalter as _QS
        return _QS.aktiv(SCHALTER, pfad)
    except Exception as exc:                                     # noqa: BLE001
        logger.warning("Quellen-Schalter %s nicht lesbar (%s) - es gilt AUS", SCHALTER, exc)
        return False


def _tabellen(c: sqlite3.Connection) -> set:
    return {r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}


def ist_betriebskopie(datei: str) -> bool:
    """Traegt die Mengendatei die Marke ``_nur_betrieb``? Nur lesend, im Zweifel NEIN (dann wird nichts gekuerzt)."""
    if not os.path.exists(datei):
        return False
    try:
        c = sqlite3.connect("file:%s?mode=ro" % datei.replace("\\", "/"), uri=True, timeout=5)
        try:
            return MARKE in _tabellen(c)
        finally:
            c.close()
    except sqlite3.Error:
        return False


def kuerze(datei: str, heute: date | None = None, schalter_pfad: str | None = None) -> dict | None:
    """-> {"umlauf": geloeschte Zeilen, "zusatz": ..., "abruf_zusatz": ..., "bleiben": Zeilen danach} oder None (nicht gelaufen:
    Verlauf an oder keine Betriebskopie)."""
    if verlauf_an(schalter_pfad):
        return None
    if not ist_betriebskopie(datei):
        return None
    heute = heute or date.today()
    grenze = (heute - timedelta(days=HOECHSTALTER_TAGE)).isoformat()
    c = sqlite3.connect(datei, timeout=30)
    try:
        c.execute("PRAGMA secure_delete = ON")
        tab = _tabellen(c)
        erg = {"umlauf": 0, "zusatz": 0, "abruf_zusatz": 0}
        if "umlaufmenge" in tab:
            erg["umlauf"] += c.execute(
                "DELETE FROM umlaufmenge WHERE datum < (SELECT MAX(u2.datum) FROM umlaufmenge u2 WHERE u2.symbol = umlaufmenge.symbol)"
            ).rowcount
            erg["umlauf"] += c.execute("DELETE FROM umlaufmenge WHERE substr(datum, 1, 10) < ?", (grenze,)).rowcount
        if "umlaufmenge_zusatz" in tab:
            erg["zusatz"] = c.execute("DELETE FROM umlaufmenge_zusatz").rowcount
        if "abruf_zusatz" in tab:
            erg["abruf_zusatz"] = c.execute("DELETE FROM abruf_zusatz").rowcount
        if "abruf_symbol" in tab:                                    # aus dem Verlauf abgeleitete Kennzahlen (Gegenpruefung 01.12.);
            spalten = {r[1] for r in c.execute("PRAGMA table_info(abruf_symbol)")}    # Symbol, ID und Urteil braucht der Tagesabruf
            weg = [x for x in ("punkte", "verworfen", "spruenge", "groesster_sprung") if x in spalten]
            if weg:
                erg["kennzahlen"] = c.execute("UPDATE abruf_symbol SET %s WHERE %s" % (
                    ", ".join("%s = NULL" % x for x in weg), " OR ".join("%s IS NOT NULL" % x for x in weg))).rowcount
        c.commit()
        erg["bleiben"] = c.execute("SELECT COUNT(*) FROM umlaufmenge").fetchone()[0] if "umlaufmenge" in tab else 0
        # VACUUM nur bei der GROSSEN Kuerzung (erster Lauf): er braucht eine exklusive Sperre, und ein Leser, der dann auf SQLITE_BUSY
        # trifft (marktrang.messbasis), merkt sich eine leere Menge bis zum Neustart (Gegenpruefung 01.12.). Die taegliche Kuerzung um
        # einen Wert je Coin ueberschreibt secure_delete ohnehin mit Nullen.
        if erg["umlauf"] > VACUUM_AB_ZEILEN or erg["zusatz"] or erg["abruf_zusatz"]:
            try:
                c.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
                c.execute("VACUUM")
            except sqlite3.Error as exc:                         # Leser offen - der naechste Lauf holt es nach
                logger.info("Umlaufmenge gekuerzt, VACUUM nicht moeglich (%s) - der naechste Lauf holt ihn nach", exc)
        return erg
    finally:
        c.close()


def kuerze_ablage(ordner: str, betrieb: bool | None = None, schalter_pfad: str | None = None) -> int | None:
    """``verw_universum`` und ``verw_grenzen`` in ``spot_betrieb.db`` leeren (abgeleitete Verwaesserung je Stichtag). -> geloeschte
    Zeilen, None = nicht gelaufen (Verlauf an, nicht das Betriebsgeraet, keine Ablage/Tabelle)."""
    if verlauf_an(schalter_pfad):
        return None
    if betrieb is None:
        from api.bitpanda_kurse import ist_betriebsgeraet
        betrieb = ist_betriebsgeraet(ordner)
    if not betrieb:
        return None
    from agent import spot_mitnahme as SM
    p = os.path.join(ordner, SM.ABLAGE)
    if not os.path.exists(p):
        return None
    c = sqlite3.connect(p, timeout=30)
    try:
        tab = _tabellen(c) & {"verw_universum", "verw_grenzen"}
        if not tab:
            return None
        c.execute("PRAGMA secure_delete = ON")
        n = sum(c.execute("DELETE FROM %s" % t).rowcount for t in sorted(tab))
        c.commit()
        if n:
            try:
                c.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
            except sqlite3.Error:
                pass
        return n
    finally:
        c.close()


def stand(datei: str, ordner: str | None = None, schalter_pfad: str | None = None) -> dict:
    """Fuer NB-Export und Statusseite: Schalter, Marke, Zeilen je Tabelle, aeltester/juengster Tag; nur lesend."""
    aus = {"verlauf_an": verlauf_an(schalter_pfad), "datei": os.path.exists(datei), "betriebskopie": ist_betriebskopie(datei),
           # Sicherungen des Einspielers (ergaenze_umlauf_nb) liegen daneben und tragen die HISTORIE - werden nicht automatisch geloescht
           "sicherungen": sorted(os.path.basename(x) for x in __import__("glob").glob(
               os.path.join(os.path.dirname(os.path.abspath(datei)), "umlaufmenge_cg.vor_ergaenzung_*.db")))}
    if aus["datei"]:
        try:
            c = sqlite3.connect("file:%s?mode=ro" % datei.replace("\\", "/"), uri=True, timeout=5)
            try:
                tab = _tabellen(c)
                if "umlaufmenge" in tab:
                    n, s, a, b = c.execute("SELECT COUNT(*), COUNT(DISTINCT symbol), MIN(datum), MAX(datum) FROM umlaufmenge").fetchone()
                    aus.update(zeilen=n, symbole=s, aeltester=a, juengster=b)
                for t in ("umlaufmenge_zusatz", "abruf_zusatz"):
                    aus[t] = c.execute("SELECT COUNT(*) FROM %s" % t).fetchone()[0] if t in tab else None
            finally:
                c.close()
        except sqlite3.Error as exc:
            aus["fehler"] = "%s: %s" % (type(exc).__name__, exc)
    if ordner:
        try:
            from agent import spot_mitnahme as SM
            p = os.path.join(ordner, SM.ABLAGE)
            if os.path.exists(p):
                c = sqlite3.connect("file:%s?mode=ro" % p.replace("\\", "/"), uri=True, timeout=5)
                try:
                    aus["verw_universum"] = (c.execute("SELECT COUNT(*) FROM verw_universum").fetchone()[0]
                                             if "verw_universum" in _tabellen(c) else None)
                finally:
                    c.close()
        except sqlite3.Error as exc:
            aus["verw_universum"] = "%s: %s" % (type(exc).__name__, exc)
    return aus

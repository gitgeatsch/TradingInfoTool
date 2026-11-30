# -*- coding: utf-8 -*-
"""TAGESKERZEN DER WERTPAPIERE AUS DEN EIGENEN BITPANDA-KURSEN (G22 Weg 3, W3-a, E-211, 30.11.2026).

Nutzer 30.11.2026: *"weiter mit G22 Weg 3"* -> Voranalyse Scheideweg §24.14 -> *"W3-a: eigene Kerzen"*.

WARUM. Die Tageskerzen der Wertpapiere kamen von Yahoo (ROT: automatisierter Abruf verboten, §24.10). Der Tageswert und der
Z-3-Index lesen NUR `price_history_ohlc.close` - ohne Kerzen fielen die Wertpapiere nach 4 Tagen aus dem Index. Bitpanda hat
keinen Kursverlauf je Asset (`/v1/tickers/{assetId}` nur der aktuelle Kurs, Docs gelesen 30.11.) - aber seit E-207 holt der
Kursjob alle 15 min den EUR-Kurs jedes Wertpapiers, und seit E-209 bleiben diese Zeilen in `price_cache` (kein Speicherverbot,
API Terms § 5.2). Daraus entsteht je UTC-Tag eine Kerze: erster, hoechster, niedrigster, letzter Wert.

DIE REGELN
    1  nur Wertpapiere (Klasse nicht Krypto, kein Cash-Aequivalent) und nur Zeilen der Quelle `bitpanda` mit EUR-Kurs > 0
    2  ein Tag zaehlt erst, wenn er VORBEI ist (UTC) - nie eine Kerze des laufenden Tages
    3  nachgeholt wird ab dem Tag nach der letzten eigenen Kerze (beim ersten Lauf ab der ersten Bitpanda-Zeile), solange die
       Zeilen in `price_cache` stehen; ein Tag ganz ohne Zeilen (Geraet aus) bleibt eine Luecke - der Tageswert schreibt dann
       den letzten Schluss fort (hoechstens 4 Tage, wie bisher)
    4  eine ECHTE Kerze anderer Herkunft (Yahoo `gemessen`) wird NIE ueberschrieben - sie bleibt, der Tag wird uebersprungen
       und im Ergebnis benannt. PLATZHALTER (`schnappschuss` = Schlusskurs-Rueckfall, `rekonstruiert` = aus einer Referenz
       abgeleitet, `agent/kursluecke.py`) ersetzt die eigene Kerze (Gegenpruefung 30.11.: sonst rechnete der Tageswert am
       Uebergang Yahoo-Platzhalter gegen Bitpanda, bis 0,9 % Stufe bei ETF)
    5  Waehrung EUR, Quelle `bitpanda_tag`, Volumen 0 (der Ticker liefert keines - 0 heisst hier "nicht bekannt")

⚠️⚠️ WECHSELKURS. `portfolio_historie.tages_fx_kurse` leitet EUR je USD aus Symbolen mit EUR- UND USD-Kerze am selben Tag ab.
Eine Bitpanda-EUR-Kerze neben einer Yahoo-USD-Kerze desselben Titels (Bitpanda-Kurs, Yahoo-Schluss) ist KEIN Wechselkurs -
deshalb nimmt `tages_fx_kurse` die Quelle `bitpanda_tag` aus. Und die Kerzen entstehen nur, wenn die Yahoo-Kerzen AUS sind
(`quellen_schalter yahoo_wertpapierkurse`) - kein Parallelbetrieb.

EINGEFROREN (Gegenpruefung 30.11.): mit Yahoo entfaellt die Kursangaben-Wache (2.455, OD7H/OD7C zwei Jahre auf einem Preis).
Ihr Gegenstueck: `eingefroren()` - ein Wert, dessen eigene Kerze an mehr als EINGEFROREN_WERKTAGE Werktagen in Folge flach
und gleich ist. Die Datenfrische meldet ihn (`datenfrische._kursreihen_je_wert`).

WOCHENENDE/FEIERTAG: Bitpanda zeigt dann den letzten Kurs - die Kerze ist flach, das ist richtig (NB 29.11.: 30 Zeilen,
alle 17 Werte unveraendert).
"""
from __future__ import annotations

import logging
from datetime import date, datetime, timedelta, timezone

logger = logging.getLogger(__name__)

QUELLE_TAG = "bitpanda_tag"
QUELLE_KURSE = "bitpanda"            # api.bitpanda_kurse.QUELLE_BITPANDA - hier als Text, damit das Modul ohne requests laedt
WAEHRUNG = "EUR"
ERSETZBAR = ("schnappschuss", "rekonstruiert")   # Platzhalter - die eigene Kerze ersetzt sie (Regel 4)
EINGEFROREN_WERKTAGE = 5                          # wie kursluecke.KURSANGABE_GRENZE_HANDELSTAGE
SPAET_UTC = "20:00"                               # letzte Zeile des Tages davor -> Tag "unvollstaendig" (Geraet frueh aus)


def wertpapiere(watchlist) -> list:
    """Die Watchlist-Assets, fuer die Kerzen entstehen: keine Krypto, kein Cash-Aequivalent."""
    aus = []
    for a in watchlist or []:
        if getattr(a, "ist_cash_aequivalent", False):
            continue
        if (getattr(a, "assetklasse", "krypto") or "krypto") == "krypto":
            continue
        aus.append(a)
    return aus


def kerzen_aus_zeilen(zeilen) -> dict:
    """[(fetched_at ISO-UTC, price_eur)] aufsteigend -> {tag: (open, high, low, close, anzahl, letzte_uhrzeit)}. Reine Funktion."""
    je_tag: dict[str, list[float]] = {}
    letzte: dict[str, str] = {}
    for zeit, preis in zeilen:
        if preis is None or preis <= 0:
            continue
        je_tag.setdefault(str(zeit)[:10], []).append(float(preis))
        letzte[str(zeit)[:10]] = str(zeit)[11:16]
    return {t: (w[0], max(w), min(w), w[-1], len(w), letzte[t]) for t, w in je_tag.items()}


def bilde_tageskerzen(conn, watchlist, jetzt: datetime | None = None) -> dict:
    """Fehlende Tageskerzen aller Wertpapiere aus `price_cache` bilden und schreiben.

    -> {"geschrieben": {symbol: [tage]}, "fremd": {symbol: [tage]}, "ohne_kurse": [symbole], "fehler": {symbol: text},
        "ohne_neue_kurse": [symbole], "unvollstaendig": {symbol: [tage]}}.
    `ohne_neue_kurse`: hatte schon eigene Kerzen, aber fuer gestern keine Bitpanda-Zeile (Zuordnung verloren, Kursjob gestoert).
    `unvollstaendig`: letzte Zeile des Tages vor SPAET_UTC - der Schluss ist der Kurs dieser Uhrzeit (wird nicht nachgebessert).
    Fail-soft je Titel."""
    from database import db
    from database.models import OhlcPoint

    jetzt = jetzt or datetime.now(timezone.utc)
    heute = jetzt.astimezone(timezone.utc).date().isoformat()
    stempel = jetzt.astimezone(timezone.utc).isoformat()
    erg: dict = {"geschrieben": {}, "fremd": {}, "ohne_kurse": [], "fehler": {}, "ohne_neue_kurse": [], "unvollstaendig": {}}
    gestern = (jetzt.astimezone(timezone.utc).date() - timedelta(days=1)).isoformat()
    for a in wertpapiere(watchlist):
        sym = a.symbol
        try:
            r = conn.execute("SELECT MAX(date) FROM price_history_ohlc WHERE symbol = ? AND currency = ? AND quelle = ?",
                             (sym, WAEHRUNG, QUELLE_TAG)).fetchone()
            letzte = r[0] if r else None
            ab = (date.fromisoformat(letzte) + timedelta(days=1)).isoformat() if letzte else ""
            zeilen = conn.execute(
                "SELECT fetched_at, price_eur FROM price_cache WHERE symbol = ? AND quelle = ? "
                "AND fetched_at >= ? AND fetched_at < ? AND price_eur > 0 ORDER BY fetched_at",
                (sym, QUELLE_KURSE, ab, heute)).fetchall()
            kerzen = kerzen_aus_zeilen(zeilen)
            if not kerzen:
                if not letzte:
                    erg["ohne_kurse"].append(sym)
                elif letzte < gestern:
                    erg["ohne_neue_kurse"].append(sym)
                continue
            if letzte and max(kerzen) < gestern:
                erg["ohne_neue_kurse"].append(sym)
            fremd = {t for (t,) in conn.execute(
                "SELECT date FROM price_history_ohlc WHERE symbol = ? AND currency = ? AND quelle NOT IN (?, ?, ?) "
                "AND date >= ?", (sym, WAEHRUNG, QUELLE_TAG, *ERSETZBAR, min(kerzen))).fetchall()}
            punkte = []
            for tag in sorted(kerzen):
                if tag in fremd:
                    erg["fremd"].setdefault(sym, []).append(tag)
                    continue
                o, h, l, c, _n, _bis = kerzen[tag]
                if _bis < SPAET_UTC:
                    erg["unvollstaendig"].setdefault(sym, []).append("%s bis %s UTC" % (tag, _bis))
                punkte.append(OhlcPoint(symbol=sym, currency=WAEHRUNG, date=tag, open=o, high=h, low=l, close=c,
                                        volume=0.0, fetched_at=stempel))
            if punkte:
                db.upsert_ohlc_points(conn, punkte, quelle=QUELLE_TAG)
                erg["geschrieben"][sym] = [p.date for p in punkte]
        except Exception as exc:                                  # noqa: BLE001
            erg["fehler"][sym] = str(exc)[:160]
            logger.exception("Bitpanda-Tageskerzen fuer %s fehlgeschlagen", sym)
    return erg


def zeile(erg: dict) -> str:
    """Eine Logzeile - mit Namen, nicht nur Summen (eine Summe verbirgt den einen fehlenden Wert)."""
    n = sum(len(v) for v in erg["geschrieben"].values())
    tage = sorted({t for v in erg["geschrieben"].values() for t in v})
    teile = ["Bitpanda-Tageskerzen (W3-a, E-211): %d Kerzen fuer %d Wertpapiere geschrieben%s"
             % (n, len(erg["geschrieben"]), (" (%s bis %s)" % (tage[0], tage[-1])) if tage else "")]
    if erg["fremd"]:
        teile.append("Tage mit Kerze anderer Herkunft belassen: %s" % ", ".join(
            "%s %s" % (s, "/".join(v)) for s, v in sorted(erg["fremd"].items())))
    if erg["ohne_kurse"]:
        teile.append("ohne jeden Bitpanda-Kurs: %s" % ", ".join(sorted(erg["ohne_kurse"])))
    if erg.get("ohne_neue_kurse"):
        teile.append("OHNE KURS VON GESTERN: %s" % ", ".join(sorted(erg["ohne_neue_kurse"])))
    if erg.get("unvollstaendig"):
        teile.append("Tag unvollstaendig (Schluss frueher): %s" % ", ".join(
            "%s %s" % (s, "/".join(v)) for s, v in sorted(erg["unvollstaendig"].items())))
    if erg["fehler"]:
        teile.append("FEHLER: %s" % ", ".join(sorted(erg["fehler"])))
    return " - ".join(teile)


def eingefroren(conn, watchlist, heute=None) -> list[dict]:
    """Werte, deren eigene Kerze an mehr als EINGEFROREN_WERKTAGE WERKTAGEN in Folge flach (O=H=L=C) und gleich ist - im Format
    der Datenfrische (`veraltete_werte`). Wochenenden zaehlen nicht (dort ist flach richtig). Nur lesend, fail-soft."""
    aus = []
    for a in wertpapiere(watchlist):
        try:
            zeilen = conn.execute(
                "SELECT date, open, high, low, close FROM price_history_ohlc WHERE symbol = ? AND currency = ? AND quelle = ? "
                "ORDER BY date DESC LIMIT 40", (a.symbol, WAEHRUNG, QUELLE_TAG)).fetchall()
        except Exception:                                         # noqa: BLE001
            continue
        werktage = [z for z in zeilen if date.fromisoformat(str(z[0])[:10]).weekday() < 5]
        if len(werktage) <= EINGEFROREN_WERKTAGE:
            continue
        juengste = werktage[0][4]
        folge = 0
        for z in werktage:
            if z[1] == z[2] == z[3] == z[4] == juengste:
                folge += 1
            else:
                break
        if folge > EINGEFROREN_WERKTAGE:
            aus.append({"symbol": "%s (Bitpanda-Kurs eingefroren)" % a.symbol, "stand": str(werktage[folge - 1][0])[:10],
                        "alter": folge, "einheit": "Werktage", "grenze": EINGEFROREN_WERKTAGE,
                        "job": "refresh_aktien_ohlc", "art": "eingefroren"})
    return aus


def stand(conn, watchlist) -> dict:
    """Fuer NB-Export und Statusseite: je Wertpapier die juengste eigene Kerze und die Zahl der eigenen Kerzen. Nur lesend."""
    aus = {}
    for a in wertpapiere(watchlist):
        r = conn.execute("SELECT MAX(date), COUNT(*) FROM price_history_ohlc WHERE symbol = ? AND currency = ? AND quelle = ?",
                         (a.symbol, WAEHRUNG, QUELLE_TAG)).fetchone()
        aus[a.symbol] = {"letzte": r[0] if r else None, "anzahl": int((r[1] if r else 0) or 0)}
    return aus

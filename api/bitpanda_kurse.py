# -*- coding: utf-8 -*-
"""MOMENTKURSE VON BITPANDA FUER ALLE ASSETKLASSEN (G22 Weg 4, A2, 29.11.2026, E-207).

WARUM. Die Momentkurse kamen fuer Krypto von CoinGecko (`/simple/price`), fuer
Wertpapiere von Yahoo. Beides steht gegen die Bedingungen der Quelle (CoinGecko
§ 6.2 Speichern/Ableiten, Yahoo automatisierter Abruf; Voranalyse Scheideweg
§ 24.11/24.13). Bitpanda ist die Boerse, an der gehandelt wird - ihr Kurs ist
der, zu dem Bestand bewertet und beim Hebel liquidiert wird.

DIE QUELLE (live geprueft 29.11.2026, Doku docs.public.bitpanda.com):
    GET https://api.public.bitpanda.com/v1/tickers/{assetId}  ->  {"data": {"price": "...", "currency_id": <EUR>}}
    - ein Abruf je Asset, eigener Schluessel (Kopfzeile), Gruppe `read` 50 Abrufe/s
    - liefert JEDE Klasse: Krypto, Aktien, ETF, ETC, Metalle, Indizes - gehalten
      oder nicht (41 von 41 Positionen, Stichprobe in allen 14 Katalog-Gruppen)
    - Bedingungen: Bitpanda API Terms 1.2.1 (16.10.2026) § 2.1 Marktdatenabruf ist
      Teil des Dienstes; § 5.2 verbietet u. a. Dienste fuer Dritte - kein
      Speicherverbot. Private Nutzung: GRUEN.
    - der alte Ticker `api.bitpanda.com/v1/ticker` wird am 31.01.2027 abgeschaltet.

DIE ZUORDNUNG Watchlist-Symbol -> asset_id (K2). Kein Raten:
    1  Kandidaten aus dem Katalog (`bitpanda_katalog`, Tagespuffer): eigenes Symbol
       und die bekannten Aliasse (CANTON = CC, ISOC = IS0C, VST = VST-US)
    2  nur Gruppen der eigenen Klasse (ALGO ist Coin UND Aktie)
    3  bleiben mehrere: die GEHALTENE Position gewinnt; sonst die neue Gruppe
       `equity_*` vor der alten (`stock`, `etf`, `etc` sind bei Bitpanda nur noch
       verkaufbar, live 29.11.: 2.144 von 2.144 `stock` ohne Kauf)
    4  bleibt es mehrdeutig oder leer: KEIN Kurs, ein Eintrag in `ohne_zuordnung`

USD. Der Ticker liefert nur EUR. `price_usd` (gebraucht von spot_upbit, ETC-Anker,
EURCV-Kopplung) = EUR-Kurs x USD je EUR; USD je EUR = 1 / EUR-Kurs von USDC,
aus derselben Quelle und demselben Lauf.

RUECKFALL (K3, Nutzer 29.11.: OKX als Rueckfall). Nur fuer Krypto ohne
Bitpanda-Kurs: OKX `/api/v5/market/tickers?instType=SPOT` (ein Abruf, ohne
Schluessel, Bedingungen GRUEN § 9.4), Paar <SYMBOL>-USDT, USDT = USD. Danach
bleibt CoinGecko als letzter Rueckfall im Kursjob. Wertpapiere haben keinen
Rueckfall - ihr Kurs wird dann sichtbar veraltet.

KUERZEN (K5). `price_cache` wurde nie gekuerzt (10.10.: 428.505 Zeilen). Alle
Leser im BETRIEB nehmen den juengsten Wert je Symbol (Gegenpruefung 29.11.).
⚠️⚠️ STEHT AUS (`KUERZEN_AKTIV = False`, Gegenpruefung 29.11.): die NB-Historie
(rund fuenf Monate 15-min-Kurse) lesen Messwerkzeuge ueber die NB-Sicherungen
(Takt, Verkaufsbasislinie, Anlass; Befund 2.463) - das Loeschen waere in der
Produktion nicht umkehrbar. Eingeschaltet wird erst nach Nutzerentscheid
(Regel: Ruecksprache vor dem Entfernen). Und nur am BETRIEBSGERAET.
"""
from __future__ import annotations

import json
import logging
import os
import sqlite3
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

import requests

import api.bitpanda_public as BP
from database.api_health import track_api_health
from database.models import PriceSnapshot

logger = logging.getLogger(__name__)

QUELLE_BITPANDA = "bitpanda"
QUELLE_OKX = "okx"
QUELLE_COINGECKO = "coingecko"
QUELLE_YAHOO = "yahoo"

KRYPTO_GRUPPEN = frozenset({"coin", "token", "leveraged_token", "index"})
# `security_token` wie in `api/bitpanda.NON_CRYPTO_ASSET_GROUPS` als Wertpapier (eine Bedeutung, eine Liste)
WERTPAPIER_GRUPPEN = frozenset({"equity_stock", "equity_etf", "equity_complex_etc", "equity_complex_etf",
                                "stock", "etf", "etc", "metal", "security_token"})
ALTE_GRUPPEN = frozenset({"stock", "etf", "etc"})
USD_REFERENZ = "USDC"

OKX_TICKER_URL = "https://www.okx.com/api/v5/market/tickers"
ZEITLIMIT_SEKUNDEN = 20

META_OHNE_ZUORDNUNG = "kursquelle_ohne_zuordnung"
META_USD_JE_EUR = "kursquelle_usd_je_eur"           # "<wert>|<iso-zeit>" - letzter guter Wechselkurs
USD_JE_EUR_HOECHSTALTER_STUNDEN = 72
NETZFEHLER_ABBRUCH = 3                              # so viele Netzfehler IN FOLGE -> Rest des Laufs ohne Abruf
KUERZEN_AKTIV = False                               # K5 - siehe Modulkopf: erst nach Nutzerentscheid
META_GEKUERZT_AM = "price_cache_gekuerzt_am"
KUERZEN_FENSTER_STUNDEN = 24
KUERZEN_ABSTAND_STUNDEN = 20


def _alias_watchlist_zu_bitpanda() -> dict:
    """Watchlist-Symbol -> [Bitpanda-Symbol]: die Umkehrung von `importer.bitpanda_bestand.SYMBOL_ALIAS`
    (dort Bitpanda -> Watchlist) - von dort gelesen, damit es nur EINE Liste gibt."""
    from importer.bitpanda_bestand import SYMBOL_ALIAS
    aus: dict[str, list[str]] = {}
    for bp_sym, wl_sym in SYMBOL_ALIAS.items():
        aus.setdefault(wl_sym.upper(), []).append(bp_sym.upper())
    return aus


def ist_krypto(asset) -> bool:
    return (getattr(asset, "assetklasse", "krypto") or "krypto") == "krypto"


@dataclass
class Bericht:
    """Was ein Lauf ergeben hat - fuer Log, Meta und Pruefung."""
    zugeordnet: dict = field(default_factory=dict)          # Watchlist-Symbol -> asset_id
    ohne_zuordnung: dict = field(default_factory=dict)      # Watchlist-Symbol -> Grund
    ohne_kurs: dict = field(default_factory=dict)           # Watchlist-Symbol -> Grund (zugeordnet, Abruf scheiterte)
    usd_je_eur: float | None = None
    fehler: str | None = None                               # Gesamtausfall (Schluessel, Katalog)

    def zeile(self) -> str:
        return ("Bitpanda-Kurse: %d zugeordnet, %d mit Kurs, %d ohne Zuordnung%s, %d ohne Kurs%s, USD je EUR %s"
                % (len(self.zugeordnet), len(self.zugeordnet) - len(self.ohne_kurs), len(self.ohne_zuordnung),
                   (" (%s)" % ", ".join(sorted(self.ohne_zuordnung))) if self.ohne_zuordnung else "",
                   len(self.ohne_kurs), (" (%s)" % ", ".join(sorted(self.ohne_kurs))) if self.ohne_kurs else "",
                   ("%.4f" % self.usd_je_eur) if self.usd_je_eur else "-"))


def zuordnen(watchlist, katalog: dict, gehalten: set | None = None) -> tuple[dict, dict]:
    """-> ({Watchlist-Symbol: asset_id}, {Watchlist-Symbol: Grund}). Reine Funktion, kein Netz."""
    gehalten = gehalten or set()
    alias = _alias_watchlist_zu_bitpanda()
    je_symbol: dict[str, list] = {}
    for e in katalog.values():
        je_symbol.setdefault((e.symbol or "").upper(), []).append(e)
    zu, ohne = {}, {}
    for a in watchlist:
        s = (a.symbol or "").upper()
        gruppen = KRYPTO_GRUPPEN if ist_krypto(a) else WERTPAPIER_GRUPPEN
        kandidaten = []
        for sym in [s] + alias.get(s, []):
            kandidaten += [e for e in je_symbol.get(sym, []) if e.gruppe in gruppen]
        kandidaten = list({e.asset_id: e for e in kandidaten}.values())
        if len(kandidaten) > 1:
            halt = [e for e in kandidaten if e.asset_id in gehalten]
            if len(halt) == 1:
                kandidaten = halt
            else:
                neu = [e for e in kandidaten if e.gruppe not in ALTE_GRUPPEN]
                if len(neu) == 1:
                    kandidaten = neu
        if len(kandidaten) == 1:
            zu[a.symbol] = kandidaten[0].asset_id
        elif not kandidaten:
            ohne[a.symbol] = "nicht im Bitpanda-Katalog (Klasse %s)" % (getattr(a, "assetklasse", "krypto") or "krypto")
        else:
            ohne[a.symbol] = "mehrdeutig: %s" % ", ".join(sorted("%s/%s" % (e.symbol, e.gruppe) for e in kandidaten))
    return zu, ohne


def ticker_eur(api_key: str, asset_id: str) -> float | None:
    """Ein Kurs in EUR. None, wenn die Antwort keinen Kurs oder nicht EUR traegt.
    Wirft `BitpandaPublicFehler` bei Netz-/Schluesselfehlern (Ampel `bitpanda_public`)."""
    js = BP._hole("/tickers/%s" % asset_id, api_key)
    d = (js or {}).get("data") or {}
    if d.get("currency_id") not in (None, BP.EUR_WAEHRUNG_ID):
        return None
    try:
        p = float(d.get("price"))
    except (TypeError, ValueError):
        return None
    return p if p > 0 else None


def hole_snapshots(watchlist, conn, api_key: str, jetzt: datetime | None = None,
                   ticker=None, katalog_holen=None, gehalten_holen=None) -> tuple[list, Bericht]:
    """Kurse aller zuordenbaren Watchlist-Assets. Pruefstand: `ticker(asset_id)`,
    `katalog_holen()`, `gehalten_holen()` ersetzen die Netzabrufe; ein festes `jetzt` gilt fuer alle Zeitstempel."""
    jetzt_fest = jetzt is not None
    jetzt = jetzt or datetime.now(timezone.utc)
    bericht = Bericht()
    try:
        katalog = katalog_holen() if katalog_holen else BP.katalog(conn, api_key)
    except Exception as exc:                                   # noqa: BLE001
        bericht.fehler = "Katalog nicht verfuegbar: %s" % exc
        return [], bericht
    try:
        gehalten = gehalten_holen() if gehalten_holen else {
            p.asset_id for p in BP.hole_portfolio(api_key) if (p.menge_gesamt or 0) > 0}
    except Exception as exc:                                   # noqa: BLE001
        logger.warning("Bitpanda-Portfolio fuer die Zuordnung nicht abrufbar (%s) - ohne Vorrang der Gehaltenen", exc)
        gehalten = set()
    bericht.zugeordnet, bericht.ohne_zuordnung = zuordnen(watchlist, katalog, gehalten)
    hole = ticker or (lambda aid: ticker_eur(api_key, aid))
    usd_aid = next((e.asset_id for e in katalog.values()
                    if (e.symbol or "").upper() == USD_REFERENZ and e.gruppe in KRYPTO_GRUPPEN), None)
    try:
        p_usdc = hole(usd_aid) if usd_aid else None
        bericht.usd_je_eur = (1.0 / p_usdc) if p_usdc else None
    except Exception as exc:                                   # noqa: BLE001
        logger.warning("Bitpanda-Kurs %s nicht abrufbar: %s", USD_REFERENZ, exc)
    if bericht.usd_je_eur:
        _merke_usd_je_eur(conn, bericht.usd_je_eur, jetzt)
    else:
        # Gegenpruefung 29.11.: ohne Wechselkurs fehlten price_usd und der OKX-Rueckfall genau im Ausfall -
        # der letzte gute Kurs (hoechstens 72 h alt) traegt ueber eine Stoerung
        bericht.usd_je_eur = letzter_usd_je_eur(conn, jetzt)
    aus = []
    abbruch = None
    netzfehler_in_folge = 0
    for a in watchlist:
        aid = bericht.zugeordnet.get(a.symbol)
        if not aid:
            continue
        if abbruch:
            bericht.ohne_kurs[a.symbol] = abbruch
            continue
        try:
            eur = hole(aid)
            netzfehler_in_folge = 0
        except BP.BitpandaPublicFehler as exc:
            if getattr(exc, "schluessel_abgelehnt", False):
                abbruch = "Schluessel abgelehnt"           # keine 60 weiteren Ablehnungen
                bericht.fehler = abbruch
            else:
                netzfehler_in_folge += 1
                if netzfehler_in_folge >= NETZFEHLER_ABBRUCH:
                    # Gegenpruefung 29.11.: 64 Abrufe x 20 s Zeitlimit waeren laenger als der 15-min-Takt
                    abbruch = "abgebrochen nach %d Netzfehlern in Folge" % netzfehler_in_folge
                    bericht.fehler = abbruch
            bericht.ohne_kurs[a.symbol] = abbruch or str(exc)[:120]
            continue
        except Exception as exc:                               # noqa: BLE001
            bericht.ohne_kurs[a.symbol] = str(exc)[:120]
            continue
        if not eur:
            bericht.ohne_kurs[a.symbol] = "Antwort ohne EUR-Kurs"
            continue
        # Zeitstempel JE ABRUF (Gegenpruefung 29.11.), nicht der Jobbeginn
        zeit = (jetzt if jetzt_fest else datetime.now(timezone.utc)).isoformat()
        aus.append(PriceSnapshot(
            symbol=a.symbol, coingecko_id=getattr(a, "coingecko_id", None),
            price_usd=(eur * bericht.usd_je_eur) if bericht.usd_je_eur else None, price_eur=eur,
            market_cap_usd=None, volume_24h_usd=None, change_24h_pct=None, fetched_at=zeit,
            quelle=QUELLE_BITPANDA))
    return aus, bericht


def _merke_usd_je_eur(conn, wert: float, jetzt: datetime) -> None:
    try:
        conn.execute("INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)",
                     (META_USD_JE_EUR, "%.8f|%s" % (wert, jetzt.isoformat())))
        conn.commit()
    except sqlite3.Error:
        logger.exception("Kursquelle: Wechselkurs nicht gemerkt")


def letzter_usd_je_eur(conn, jetzt: datetime | None = None) -> float | None:
    """Der zuletzt gemerkte USD-je-EUR-Kurs, wenn hoechstens USD_JE_EUR_HOECHSTALTER_STUNDEN alt."""
    jetzt = jetzt or datetime.now(timezone.utc)
    try:
        r = conn.execute("SELECT value FROM meta WHERE key=?", (META_USD_JE_EUR,)).fetchone()
        if not r or not r[0]:
            return None
        wert, _, zeit = str(r[0]).partition("|")
        if (jetzt - datetime.fromisoformat(zeit)).total_seconds() > USD_JE_EUR_HOECHSTALTER_STUNDEN * 3600:
            return None
        w = float(wert)
        return w if w > 0 else None
    except (sqlite3.Error, ValueError, TypeError):
        return None


@track_api_health("okx")
def _okx_usdt_kurse(session=None) -> dict:
    r = (session or requests).get(OKX_TICKER_URL, params={"instType": "SPOT"}, timeout=ZEITLIMIT_SEKUNDEN)
    r.raise_for_status()
    aus = {}
    for x in (r.json() or {}).get("data") or []:
        basis, _, gegen = str(x.get("instId") or "").partition("-")
        if gegen == "USDT":
            try:
                p = float(x.get("last"))
            except (TypeError, ValueError):
                continue
            if p > 0:
                aus[basis.upper()] = p
    return aus


def okx_rueckfall(assets, usd_je_eur: float | None, jetzt: datetime | None = None, kurse=None) -> list:
    """Krypto ohne Bitpanda-Kurs: OKX <SYMBOL>-USDT. Ohne USD je EUR kein EUR-Kurs -> ausgelassen
    (dann bleibt CoinGecko). `kurse` (Pruefstand) ersetzt den Abruf."""
    krypto = [a for a in assets if ist_krypto(a)]
    if not krypto or not usd_je_eur:
        return []
    try:
        k = kurse if kurse is not None else _okx_usdt_kurse()
    except Exception as exc:                                   # noqa: BLE001
        logger.warning("OKX-Rueckfall nicht abrufbar: %s", exc)
        return []
    alias = _alias_watchlist_zu_bitpanda()
    zeit = (jetzt or datetime.now(timezone.utc)).isoformat()
    aus = []
    for a in krypto:
        s = (a.symbol or "").upper()
        usd = k.get(s) or next((k[x] for x in alias.get(s, []) if x in k), None)
        if usd:
            aus.append(PriceSnapshot(symbol=a.symbol, coingecko_id=getattr(a, "coingecko_id", None),
                                     price_usd=usd, price_eur=usd / usd_je_eur, market_cap_usd=None,
                                     volume_24h_usd=None, change_24h_pct=None, fetched_at=zeit, quelle=QUELLE_OKX))
    return aus


def merke_ohne_zuordnung(conn, bericht: Bericht) -> bool:
    """Fuer den Kurswaechter: diese Symbole haben KEINEN Bitpanda-Kurs, weil es keine eindeutige
    Zuordnung gibt. -> True, wenn sich die Liste gegenueber dem letzten Lauf GEAENDERT hat (dann
    eine Warnung - sonst nicht alle 15 min dieselbe)."""
    geaendert = ohne_zuordnung(conn) != bericht.ohne_zuordnung
    try:
        conn.execute("INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)",
                     (META_OHNE_ZUORDNUNG, json.dumps(bericht.ohne_zuordnung, ensure_ascii=False, sort_keys=True)))
        conn.commit()
    except sqlite3.Error:
        logger.exception("Kursquelle: Liste ohne Zuordnung nicht gespeichert")
    return geaendert


def ohne_zuordnung(conn) -> dict:
    """Fail-soft: jede Stoerung (auch keine Verbindung) ergibt eine leere Liste - der Kurswaechter zaehlt dann alles."""
    try:
        r = conn.execute("SELECT value FROM meta WHERE key=?", (META_OHNE_ZUORDNUNG,)).fetchone()
        return json.loads(r[0]) if r and r[0] else {}
    except Exception:                                          # noqa: BLE001
        return {}


def ist_betriebsgeraet(ordner: str | None = None) -> bool:
    """Wie `agent.regel0_nachlader.betrieb_erlaubt`: nur dort traegt
    `terminmarkt_historie.db` die Marke `_nur_symbolliste` (CLAUDE.md, *12 KB sind der
    SOLLZUSTAND*). Nur lesend, im Zweifel NEIN."""
    ordner = ordner or os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    p = os.path.join(ordner, "terminmarkt_historie.db")
    if not os.path.exists(p):
        return False
    try:
        c = sqlite3.connect("file:%s?mode=ro" % p.replace("\\", "/"), uri=True, timeout=5)
        try:
            return c.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='_nur_symbolliste'").fetchone() is not None
        finally:
            c.close()
    except sqlite3.Error:
        return False


def kuerze_price_cache(conn, jetzt: datetime | None = None, betrieb: bool | None = None,
                       fenster_stunden: float = KUERZEN_FENSTER_STUNDEN, aktiv: bool | None = None) -> int | None:
    """K5: Zeilen aelter als das Fenster loeschen, der JUENGSTE Wert je Symbol bleibt immer.
    Hoechstens alle KUERZEN_ABSTAND_STUNDEN. Nur mit `KUERZEN_AKTIV` (steht aus bis zum Nutzerentscheid)
    und nur am Betriebsgeraet. -> geloeschte Zeilen, None = nicht gelaufen."""
    jetzt = jetzt or datetime.now(timezone.utc)
    if not (KUERZEN_AKTIV if aktiv is None else aktiv):
        return None
    if not (ist_betriebsgeraet() if betrieb is None else betrieb):
        return None
    r = conn.execute("SELECT value FROM meta WHERE key=?", (META_GEKUERZT_AM,)).fetchone()
    if r and r[0]:
        try:
            if (jetzt - datetime.fromisoformat(r[0])).total_seconds() < KUERZEN_ABSTAND_STUNDEN * 3600:
                return None
        except ValueError:
            pass
    grenze = (jetzt - timedelta(hours=fenster_stunden)).isoformat()
    n = conn.execute(
        "DELETE FROM price_cache WHERE fetched_at < ? AND fetched_at < "
        "(SELECT MAX(p2.fetched_at) FROM price_cache p2 WHERE p2.symbol = price_cache.symbol)", (grenze,)).rowcount
    conn.execute("INSERT OR REPLACE INTO meta (key, value) VALUES (?, ?)", (META_GEKUERZT_AM, jetzt.isoformat()))
    conn.commit()
    logger.info("price_cache gekuerzt: %d Zeilen aelter als %.0f h (juengster Wert je Symbol bleibt)", n, fenster_stunden)
    return n


class SymbolKurse:
    """Kurse je BITPANDA-Symbol, erst beim ersten Zugriff geholt (K6, REGEL0-Mail).

    Ersetzt den alten Ticker `api.bitpanda.com/v1/ticker` (ein Abruf, alle Symbole, EUR und USD;
    Abschaltung 31.01.2027). Die neue Schnittstelle kennt nur Kurse je `asset_id` und nur EUR -
    deshalb hier: Symbol -> asset_id ueber den Katalog (nur Krypto-Gruppen), EUR je Abruf, USD =
    EUR x USD je EUR (USDC). `.eur` und `.usd` verhalten sich wie die frueheren Dicts (`.get`).
    Ein gescheiterter Abruf ergibt None und steht im Log - nie eine Ausnahme beim Aufrufer."""

    def __init__(self, api_key: str, katalog: dict, ticker=None):
        self._hole = ticker or (lambda aid: ticker_eur(api_key, aid))
        self._je_symbol: dict[str, list] = {}
        for e in katalog.values():
            if e.gruppe in KRYPTO_GRUPPEN:
                self._je_symbol.setdefault((e.symbol or "").upper(), []).append(e.asset_id)
        self._eur: dict[str, float | None] = {}
        self._usd_je_eur: float | None | bool = False
        self.eur = _Sicht(self, "eur")
        self.usd = _Sicht(self, "usd")

    def eur_kurs(self, symbol: str) -> float | None:
        s = (symbol or "").upper()
        if s in self._eur:
            return self._eur[s]
        ids = self._je_symbol.get(s, [])
        wert = None
        if len(ids) == 1:
            try:
                wert = self._hole(ids[0])
            except Exception as exc:                           # noqa: BLE001
                logger.warning("Bitpanda-Kurs %s nicht abrufbar: %s", s, exc)
        elif len(ids) > 1:
            logger.warning("Bitpanda-Symbol %s mehrdeutig (%d Krypto-Eintraege) - kein Kurs", s, len(ids))
        self._eur[s] = wert
        return wert

    def usd_kurs(self, symbol: str) -> float | None:
        if self._usd_je_eur is False:
            p = self.eur_kurs(USD_REFERENZ)
            self._usd_je_eur = (1.0 / p) if p else None
        e = self.eur_kurs(symbol)
        return (e * self._usd_je_eur) if (e and self._usd_je_eur) else None


class _Sicht:
    def __init__(self, kern: SymbolKurse, art: str):
        self._kern, self._art = kern, art

    def get(self, symbol, standard=None):
        if not symbol:
            return standard
        w = self._kern.eur_kurs(symbol) if self._art == "eur" else self._kern.usd_kurs(symbol)
        return standard if w is None else w

    def __bool__(self) -> bool:
        return True

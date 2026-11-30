"""Portfolio-Wert je Tag - Rekonstruktion und laufende Fortschreibung.
(2026-08-04, Task #612)

Grundlage fuer Z-3/RM-7 (Drawdown-Notbremse), die im Regelwerksmanual seit
jeher als "OFFEN - fehlt noch eine Portfolio-Wert-Historie" steht, und fuer die
Drawdown-Anzeige in U-1.

WARUM ES DIESES MODUL BRAUCHT
`holdings` ist eine Zustandstabelle (symbol als PRIMARY KEY) - jeder
Bitpanda-Sync ueberschreibt sie, der Verlauf ging bisher jedes Mal verloren.
Es gibt auch keine Transaktionstabelle in der DB. Die Kurse dagegen liegen
vollstaendig vor. Rekonstruierbar ist der Portfoliowert also ueber
Bestand x Kurs - die Frage ist nur, welchen Bestand man fuer die Vergangenheit
ansetzt.

WOHER DIE BESTAENDE KOMMEN (Stand 04.08., Tasks #612+#613)
`bestandsverlauf()` rechnet den Verlauf VORWAERTS aus zwei Bitpanda-Quellen:
  * `get_wallet_transactions()` - alle Krypto-Bewegungen, auch die ohne
    bepreisten Trade (Staking-Gutschriften, Boni, externe Einzahlungen). Der
    Fallstrick dazu steht in `importer/bitpanda_avg_cost.py`.
  * `get_trades()` - Kaeufe/Verkaeufe ALLER Assetklassen; deckt Aktien/ETF/ETC
    ab, die in `/wallets/transactions` gar nicht vorkommen.
Beide zusammen treffen `holdings.quantity` fuer alle 33 gehaltenen Symbole.

`rekonstruiere_stichtag()` (heutiger Bestand rueckwaerts fortgeschrieben) bleibt
als Baustein erhalten, ist aber NICHT mehr der Hauptweg: das Fenster
unveraenderter Bestaende betrug am 04.08. zwei Tage. Wer sie benutzt, muss
`ab_datum` bewusst setzen - eine stillschweigende Ausdehnung auf lange
Zeitraeume waere genau der stille Falschwert, den P-10 verbietet.

WAS `wert_eur` BEDEUTET - UND WARUM CASH NICHT DRIN IST
`wert_eur` ist der Wert der GEHALTENEN ASSETS, ohne Cash. Das ist eine bewusste
Entscheidung, keine Vereinfachung:

Der Cash-Bestand der Vergangenheit ist nicht rekonstruierbar - er steht nur als
aktueller Wert in der DB. Wuerde man den heutigen Cash-Betrag konstant ueber
alle Tage mitfuehren, waere er ein gleichbleibender Summand. Ein konstanter
Summand DAEMPFT jeden prozentualen Rueckschlag: bei 10.000 EUR Assets und
5.000 EUR Cash wird aus einem 15%-Assetverlust ein 10%-Gesamtverlust. Z-3
wuerde also spaeter ausloesen, als es soll - und zwar umso spaeter, je mehr
Cash heute zufaellig herumliegt. Ein Messfehler, der sich nach dem
Kontostand des Erstellungstags richtet.

`cash_eur` wird deshalb getrennt gefuehrt: bei laufenden Werten mit dem echten
Betrag, bei rekonstruierten mit 0. (KORREKTUR 07.08.: Z-3 rechnet auf
`index_wert`, NICHT auf `wert_eur` - siehe pruefe_z3(). Der Satz hier stand
seit dem 04.08. falsch und haette bei der Fehlersuche in die Irre gefuehrt.)
Der Cash-Anteil ist ueber
beide Quellen hinweg dasselbe Mass.
"""
from __future__ import annotations

import json
import logging
import sqlite3
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone

import config
import database.db as db

logger = logging.getLogger(__name__)

QUELLE_REKONSTRUIERT = "rekonstruiert"
QUELLE_LAUFEND = "laufend"

# Ein Tages-FX-Kurs gilt nur, wenn ihn genug Symbole unabhaengig bestaetigen.
# Bei EINEM Symbol waere ein einzelner kaputter Kurs (falsches Waehrungslabel,
# Skalierungsfehler - beides ist in diesem Projekt schon vorgekommen, siehe
# Rohstoff-OHLC-Skalierungsbug 27.07.) nicht von einem echten Wechselkurs zu
# unterscheiden. Ab drei Symbolen faengt der Median einen Ausreisser ab.
MIN_SYMBOLE_FUER_FX = 3

# Wie weit duerfen die aus verschiedenen Symbolen abgeleiteten FX-Kurse eines
# Tages auseinanderliegen, bevor der Tag als unbrauchbar gilt? EUR/USD bewegt
# sich intraday im Promillebereich; 2% Streuung bedeutet, dass mindestens
# eine der beiden Kursreihen nicht stimmt.
#
# KORREKTUR 2026-08-06: gemessen wird jetzt der INTERQUARTILSABSTAND, vorher
# war es die Spannweite max-min. Das war der Fehler, nicht die Daten.
#
# Die Spannweite ist nicht robust - sie waechst mit der Stichprobengroesse,
# weil sie nur von den beiden Extremwerten abhaengt. Bei 35 Symbolen genuegt
# EIN kaputtes, um sie zu sprengen, egal wie einig sich die anderen 34 sind.
# Gemessen am Export vom 06.08.: von 91 Tagen bestanden nach alter Regel
# 4 (!), nach jeder robusten Alternative 91. Ueber die gesamte Kurshistorie
# wurden dadurch 589 von rund 750 Tagen verworfen - und 88 der 90 Tage im
# Z-3-Fenster, waehrend Z-3 Alarm schlug.
#
# Der Median, der tatsaechlich verwendet wird, war dabei die ganze Zeit
# korrekt: 0,8486 bis 0,8810 mit hoechstens 0,87 % Tagesaenderung - genau das
# Verhalten eines echten EUR/USD-Kurses. Verworfen wurde also ein richtiger
# Wert wegen eines falschen Streuungsmasses.
#
# Der Zweck der Pruefung bleibt: einen Tag verwerfen, an dem sich die Symbole
# WIRKLICH uneinig sind. Der Interquartilsabstand tut genau das - er reagiert
# auf breite Uneinigkeit, nicht auf einzelne Ausreisser.
MAX_FX_STREUUNG_RELATIV = 0.02

# Alte Bezeichnung, damit vorhandene Verweise nicht stillschweigend brechen.
MAX_FX_SPANNWEITE_RELATIV = MAX_FX_STREUUNG_RELATIV

# Ab welcher Menge gilt eine Position als real? Vollstaendig verkaufte Positionen
# hinterlassen Fliesskomma-Reste - gemessen 04.08. am echten Bestand: 25 Symbole
# zwischen 5,5e-17 und 1,9e-09. Mit einem simplen `> 0` gelten die als gehaltene
# Position, haben aber natuerlich keinen Kurs und blaehten die Kennzahl
# "Symbole ohne Kurs" auf das Anderthalbfache auf. Wirtschaftlich sind sie null;
# die kleinste ECHTE Position lag um viele Groessenordnungen darueber.
MIN_MENGE_REAL = 1e-8

# Ab welchem Verhaeltnis zwischen dem juengsten Reihenwert und dem aktuellen
# Snapshot-Preis gilt eine Kursreihe als "gehoert nicht zu diesem Symbol"?
#
# WARUM ES DIESE PRUEFUNG BRAUCHT (Fund 06.08.). Die Rohstoff-Pipeline legte
# die FUTURES-Historie unter dem ETC-Symbol ab. OD7H (WisdomTree Gold) trug
# dadurch den Gold-Future-Kurs von 4.215,90 USD statt der echten 18,22 EUR -
# bei 14,02 gehaltenen Einheiten ein Scheinvermoegen von rund 51.000 EUR in
# einem Portfolio von 6.180 EUR. Sichtbar wurde das nur, weil die FX-Ableitung
# gleichzeitig kaputt war und alle USD-Symbole aus der Bewertung fielen. Mit
# dem FX-Fix allein waere der Scheinwert in die Bewertung eingelaufen und
# haette Z-3, jede Allokationsquote und jede Prozentregel unbrauchbar gemacht.
#
# Die Pruefung ist bewusst grob: Faktor 3 trennt "falsches Instrument" sicher
# von "Kurs hat sich bewegt". Ein Symbol, das sie reisst, wird KOMPLETT aus der
# Bewertung genommen - es faellt dann in "Symbole ohne Kurs" und ist damit
# sichtbar, statt still einen falschen Wert beizusteuern.
MAX_ABWEICHUNG_REIHE_ZU_SNAPSHOT = 3.0
MAX_ALTER_FUER_PLAUSIBILITAET_TAGE = 5

# Wie viele der gehaltenen Symbole muessen an einem Tag einen Kurs haben, damit
# der Tageswert ueberhaupt geschrieben wird?
#
# DER FUND (07.08., Export-Pruefung). BEIDE Zeilen, die der taegliche Job je
# geschrieben hat, waren unbrauchbar:
#
#     2026-08-05   1.241,35 EUR   Abdeckung  3,0 %  ( 1 von 33)
#     2026-08-06   6.180,00 EUR   Abdeckung 42,4 %  (14 von 33)
#
# Zum Vergleich: die 88 nachtraeglich rekonstruierten Zeilen liegen durchgehend
# bei 87-98 %. Das ist kein Ausreisser, sondern die Uhrzeit: der Job laeuft um
# 06:30 und bewertet den LAUFENDEN Tag, fuer den es noch kaum Tageskerzen gibt.
#
# Behoben wird das an der Wurzel (Bezugstag = Vortag, siehe
# schreibe_tageswert()). Diese Schwelle ist das Netz darunter - fuer Tage, an
# denen auch der Vortag lueckenhaft ist. Lieber eine sichtbare Luecke als ein
# plausibel aussehender Falschwert; dasselbe Prinzip wie bei der FX-Ableitung.
MIN_ABDECKUNG_FUER_TAGESWERT = 0.80

# Wie viele Tage darf ein fehlender Tageskurs durch den LETZTEN BEKANNTEN
# Schlusskurs ersetzt werden? (H-1, 11.09.2026)
#
# DER FUND (Notebook-Sicherung 11.09., Befund 2.376). Der Job schrieb nur
# rund alle sechs Tage. Die Diagnose je Tag zeigte, WER fehlte - ausschliesslich
# BOERSENGEHANDELTE Titel: ETF und ETC haben am Wochenende keinen Kurs (CEBS,
# DBPK, EXH3, VVMX, ISOC, X136, 3QSS), und ihre Reihen hinken ein bis drei
# Tage nach (OD7C/H/L/N). Mit dem Gestakten sind es 38 Positionen - 9 ohne
# Kurs sind 76 %, knapp unter der Wache.
#
# ⚠️ WARUM DAS KEIN ,PLAUSIBEL AUSSEHENDER FALSCHWERT' IST (2.341-ursache):
# ein Titel, an dem nicht gehandelt wurde, HAT keinen neuen Kurs - sein Wert
# ist der letzte Schlusskurs. So bewertet jede Fondsgesellschaft am
# Wochenende. Ein Kurssturz-Artefakt entstand, wenn ein Titel mit NULL
# einging; das verhindert die Fortschreibung gerade.
#
# VIER TAGE: Wochenende plus Feiertag plus ein Tag Nachlauf. Laenger nicht -
# dann ist es keine Handelspause mehr, sondern eine tote Reihe, und die
# gehoert als ,ohne Kurs' sichtbar. Die Wache (80 %) bleibt unveraendert und
# zaehlt NACH der Fortschreibung.
MAX_FORTSCHREIBEN_TAGE = 4

# Ab wann das KAPITAL fuer die Hebelrechnung als alt bzw. unbrauchbar gilt
# (H-1, 11.09.2026). Der Job schreibt taeglich den VORTAG - ein Alter von
# einem Tag ist also der Normalfall.
#
#   bis 3 Tage     frisch - hoechstens ein Lauf versaeumt
#   4 bis 14 Tage  alt - wird verwendet, aber LAUT genannt: ein Kapital
#                  bewegt sich in zwei Wochen selten um mehr als ein Zehntel,
#                  und die Klammer von r(q) begrenzt ohnehin
#   ueber 14 Tage  NICHT verwendbar - ohne Kapital keine Hebelrechnung, der
#                  Trade wird als Spot gerechnet. Nie ein stiller Vorgabewert
#                  (Vorgabe BEWERTUNG-NIE-BLOCKIEREN, P-2)
KAPITAL_HINWEIS_TAGE = 3
KAPITAL_MAX_TAGE = 14

# Welche FX-Verwuerfe wurden in DIESEM Prozess schon gemeldet, und wie oft kamen
# sie seither wieder? Siehe tages_fx_kurse() fuer die Begruendung - kurz: die
# Ableitung laeuft bei jeder Bewertung neu, und ein einziger verworfener Tag
# erzeugte dadurch am 07.08. zwanzig identische WARNING-Zeilen in vier Minuten.
#
# Bewusst prozesslokal und ohne Aufraeumen: nach einem Neustart soll die Lage
# wieder EINMAL im Log stehen (sonst verschwindet sie fuer den, der nur das
# frische Log liest), und die Zahl der moeglichen Schluessel ist durch die Zahl
# der Handelstage begrenzt.
_FX_VERWURF_GEMELDET: dict[tuple[str, float, str], int] = {}


@dataclass
class SymbolDiagnose:
    """Wie gut ist EIN Symbol ueber den Zeitraum abgedeckt?

    Nutzer-Vorgabe 04.08.: mit Unschaerfen ist zu rechnen - nicht ueberall
    Exaktheit erzwingen, sondern die Problemfaelle selektiv identifizieren und
    glaetten. Dafuer muss zuerst je Symbol sichtbar sein, WO es klemmt."""

    symbol: str
    menge: float
    tage_direkt_eur: int = 0
    tage_ueber_fx: int = 0
    tage_ohne_kurs: int = 0
    letzter_kurs_eur: float | None = None

    @property
    def tage_gesamt(self) -> int:
        return self.tage_direkt_eur + self.tage_ueber_fx + self.tage_ohne_kurs

    @property
    def ist_problemfall(self) -> bool:
        """Problemfall = mehr als ein Zehntel der Tage ohne Kurs. Solche
        Symbole gehoeren einzeln angesehen, nicht stillschweigend als 0
        mitgerechnet."""
        if self.tage_gesamt == 0:
            return True
        return self.tage_ohne_kurs / self.tage_gesamt > 0.10


@dataclass
class RekonstruktionsErgebnis:
    tageswerte: list[tuple[str, float, int, int]] = field(default_factory=list)
    symbol_diagnosen: list[SymbolDiagnose] = field(default_factory=list)
    fx_tage_verworfen: list[str] = field(default_factory=list)
    reihen_verworfen: list[str] = field(default_factory=list)

    @property
    def problemfaelle(self) -> list[SymbolDiagnose]:
        return [d for d in self.symbol_diagnosen if d.ist_problemfall]


def _gestern_utc() -> str:
    """Bezugstag des taeglichen Laufs - siehe schreibe_tageswert()."""
    return (datetime.now(timezone.utc) - timedelta(days=1)).strftime("%Y-%m-%d")


def _heute_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def _quantil(sortierte: list[float], anteil: float) -> float:
    """Lineare Interpolation zwischen den Nachbarn - bewusst ohne numpy,
    das Projekt haelt die Abhaengigkeiten hier bewusst schlank."""
    if not sortierte:
        return 0.0
    if len(sortierte) == 1:
        return sortierte[0]
    stelle = (len(sortierte) - 1) * anteil
    unten = int(stelle)
    oben = min(unten + 1, len(sortierte) - 1)
    return sortierte[unten] + (sortierte[oben] - sortierte[unten]) * (stelle - unten)


def tages_fx_kurse(conn: sqlite3.Connection) -> tuple[dict[str, float], list[str]]:
    """EUR-pro-USD je Tag, abgeleitet aus Symbolen mit BEIDEN Waehrungen.

    Wir haben keine historische Wechselkursreihe - aber 35 Symbole fuehren
    dieselbe Kursreihe in EUR und in USD. Deren Quotient IST der Wechselkurs.
    Das braucht keine neue Datenquelle und keinen API-Aufruf.

    Rueckgabe: (kurse_je_datum, verworfene_tage). Verworfen wird ein Tag, wenn
    zu wenige Symbole ihn stuetzen oder die Symbole einander widersprechen -
    lieber eine Luecke, die als Luecke sichtbar ist, als ein plausibel
    aussehender Falschkurs.

    ⚠️⚠️ OHNE DIE BITPANDA-TAGESKERZEN (E-211, W3-a, 30.11.2026): eine eigene
    EUR-Kerze (Bitpanda-Kurs) neben einer Yahoo-USD-Kerze desselben Titels und
    Tages ist kein Wechselkurs - zwei Quellen, zwei Zeitpunkte. Ohne Ausschluss
    waere der Uebergangstag verfaelscht (`agent/bitpanda_tageskerzen.py`)."""
    from agent.bitpanda_tageskerzen import QUELLE_TAG as _BP_TAG

    _mit_quelle = any(c[1] == "quelle" for c in conn.execute("PRAGMA table_info(price_history_ohlc)").fetchall())
    rows = conn.execute(
        "SELECT e.symbol AS symbol, e.date AS datum, e.close AS eur, u.close AS usd "
        "FROM price_history_ohlc e "
        "JOIN price_history_ohlc u ON u.symbol = e.symbol AND u.date = e.date "
        "WHERE e.currency = 'EUR' AND u.currency = 'USD' "
        "AND e.close > 0 AND u.close > 0"
        + (" AND e.quelle != ? AND u.quelle != ?" if _mit_quelle else ""),
        (_BP_TAG, _BP_TAG) if _mit_quelle else (),
    ).fetchall()

    je_tag: dict[str, list[float]] = {}
    # Symbolnamen mitfuehren, damit der Verwurf sagen kann WER der Ausreisser
    # war - ohne den Namen sucht man ihn bei jedem Vorfall neu.
    je_symbol: dict[str, dict[str, float]] = {}
    for row in rows:
        quotient = row["eur"] / row["usd"]
        je_tag.setdefault(row["datum"], []).append(quotient)
        je_symbol.setdefault(row["datum"], {})[row["symbol"]] = quotient

    kurse: dict[str, float] = {}
    verworfen: list[str] = []
    for datum, werte in je_tag.items():
        if len(werte) < MIN_SYMBOLE_FUER_FX:
            verworfen.append(datum)
            continue
        werte.sort()
        median = werte[len(werte) // 2]
        streuung = (_quantil(werte, 0.75) - _quantil(werte, 0.25)) / median
        if streuung > MAX_FX_STREUUNG_RELATIV:
            # Den groessten Ausreisser mitloggen: bei wiederkehrenden
            # Verwuerfen ist fast immer EIN Symbol schuld, und ohne den Namen
            # sucht man ihn jedes Mal neu. Am 06.08. war es CAT mit 3,79 %
            # medianer Abweichung - zwoelfmal so viel wie das naechstschlechte.
            abstaende = {s: abs(w - median) / median for s, w in je_symbol[datum].items()}
            schlimmster = max(abstaende, key=abstaende.get) if abstaende else "?"
            # NUR EINMAL JE LAGE MELDEN (2026-08-07, Nutzer-Fund im Log).
            #
            # Diese Funktion wird bei jeder Bewertung neu aufgerufen - am 07.08.
            # dutzendfach pro Minute. Sie meldete jedes Mal DENSELBEN laengst
            # bekannten Tag: ein einziger verworfener Tag (06.08.) erzeugte
            # zwanzig Zeilen in vier Minuten. In diesem Takt ersaeuft jeder
            # echte Fund, und das Log wird als Diagnosewerkzeug wertlos.
            #
            # Der Schluessel enthaelt die gerundete Streuung, nicht nur das
            # Datum: aendert sich die Lage an einem bekannten Tag wirklich
            # (neue Kursdaten, anderer Ausreisser), wird wieder gemeldet.
            # Stumm wird nur die WIEDERHOLUNG derselben Aussage.
            schluessel = (datum, round(streuung, 4), schlimmster)
            if schluessel in _FX_VERWURF_GEMELDET:
                _FX_VERWURF_GEMELDET[schluessel] += 1
                logger.debug(
                    "FX-Ableitung %s erneut verworfen (%d. Mal, unveraenderte Lage)",
                    datum, _FX_VERWURF_GEMELDET[schluessel],
                )
            else:
                _FX_VERWURF_GEMELDET[schluessel] = 1
                logger.warning(
                    "FX-Ableitung %s verworfen: %d Symbole, Interquartilsabstand %.1f%% "
                    "(Grenze %.0f%%) - groesster Ausreisser %s mit %.1f%% Abweichung. "
                    "Wiederholungen derselben Lage laufen ab jetzt auf DEBUG.",
                    datum, len(werte), streuung * 100, MAX_FX_STREUUNG_RELATIV * 100,
                    schlimmster, abstaende.get(schlimmster, 0) * 100,
                )
            verworfen.append(datum)
            continue
        kurse[datum] = median

    return kurse, sorted(verworfen)


def _eur_kurse_je_symbol(
    conn: sqlite3.Connection,
    symbole: set[str],
    ab_datum: str,
    coingecko_ids: dict[str, str],
) -> tuple[dict[str, dict[str, float]], dict[str, dict[str, float]]]:
    """EUR-Kurse je Symbol und Tag, getrennt nach Herkunft.

    ZWEI QUELLEN, und das ist kein Detail: `price_history_ohlc` ist ueber
    `symbol` verschluesselt, `price_history` ueber `coingecko_id`. Ein
    Krypto-Asset kann in der einen Tabelle stehen und in der anderen fehlen.
    Ein erster Entwurf dieses Moduls las nur die OHLC-Tabelle - damit waeren
    mehrere gehaltene Coins stillschweigend mit 0 in den Portfoliowert
    eingegangen (gefunden 04.08. bei der Auswertung der 33 gehaltenen
    Symbole).

    Reihenfolge: OHLC zuerst, `price_history` fuellt nur Luecken. Beide Quellen
    speisen sich aus demselben CoinGecko-Abruf; wo beide etwas haben, ist die
    OHLC-Reihe die spezifischere (Tages-Schlusskurs statt Momentaufnahme).

    Rueckgabe: (direkt_eur, usd_roh). Die Trennung ist Absicht - der Aufrufer
    soll je Symbol ausweisen koennen, wieviel direkt vorlag und wieviel erst
    ueber den Wechselkurs entstand. Umgerechnete Werte tragen die Unsicherheit
    der FX-Ableitung mit; das darf nicht unsichtbar werden."""
    direkt: dict[str, dict[str, float]] = {}
    usd: dict[str, dict[str, float]] = {}
    if not symbole:
        return direkt, usd

    platzhalter = ",".join("?" for _ in symbole)
    for row in conn.execute(
        f"SELECT symbol, currency, date, close FROM price_history_ohlc "
        f"WHERE symbol IN ({platzhalter}) AND date >= ? "
        f"AND currency IN ('EUR', 'USD') AND close > 0",
        (*symbole, ab_datum),
    ).fetchall():
        ziel = direkt if row["currency"] == "EUR" else usd
        ziel.setdefault(row["symbol"], {})[row["date"]] = row["close"]

    # Zweite Quelle nur fuer Symbole mit coingecko_id (= Krypto). setdefault
    # statt Zuweisung: vorhandene OHLC-Werte bleiben unangetastet.
    je_id = {cg: sym for sym, cg in coingecko_ids.items() if sym in symbole}
    if je_id:
        platzhalter_id = ",".join("?" for _ in je_id)
        for row in conn.execute(
            f"SELECT coingecko_id, date, price_eur, price_usd FROM price_history "
            f"WHERE coingecko_id IN ({platzhalter_id}) AND date >= ?",
            (*je_id, ab_datum),
        ).fetchall():
            symbol = je_id[row["coingecko_id"]]
            if row["price_eur"] and row["price_eur"] > 0:
                direkt.setdefault(symbol, {}).setdefault(row["date"], row["price_eur"])
            elif row["price_usd"] and row["price_usd"] > 0:
                usd.setdefault(symbol, {}).setdefault(row["date"], row["price_usd"])

    return direkt, usd


def _verwerfe_unplausible_reihen(
    conn: sqlite3.Connection,
    direkt: dict[str, dict[str, float]],
    usd_roh: dict[str, dict[str, float]],
) -> list[str]:
    """Kursreihen aussortieren, die nicht zum Symbol gehoeren koennen.

    Verglichen wird der JUENGSTE Reihenwert mit dem aktuellen Snapshot-Preis
    derselben Waehrung - beide beschreiben dasselbe Instrument am selben Tag.
    Liegen sie um mehr als MAX_ABWEICHUNG_REIHE_ZU_SNAPSHOT auseinander,
    beschreiben sie zwei verschiedene Instrumente. Siehe die Konstante fuer den
    Fall, der diese Pruefung ausgeloest hat.

    Ohne Snapshot-Preis wird NICHT verworfen: fehlende Gegenprobe ist kein
    Beleg fuer einen Fehler. Dasselbe gilt fuer eine VERALTETE Reihe: liegt ihr
    juengster Punkt Tage zurueck, ist ein grosser Abstand zum heutigen Preis
    eine echte Kursbewegung und kein Etikettenfehler - bei kleinen Coins sind
    Faktor 3 ueber zwei Wochen nichts Besonderes. Die Pruefung zielt auf eine
    LAUFENDE Reihe, die zum falschen Instrument gehoert; nur dort ist der
    Vergleich mit dem heutigen Preis ueberhaupt aussagekraeftig."""
    snapshots = db.get_latest_prices(conn)
    juengster_erlaubt = (datetime.now(timezone.utc).date()
                         - timedelta(days=MAX_ALTER_FUER_PLAUSIBILITAET_TAGE)).isoformat()
    verworfen: list[str] = []
    for reihe, feld, waehrung in ((direkt, "price_eur", "EUR"), (usd_roh, "price_usd", "USD")):
        for symbol in list(reihe):
            snap = snapshots.get(symbol)
            aktuell = getattr(snap, feld, None) if snap else None
            werte = reihe[symbol]
            if not aktuell or aktuell <= 0 or not werte:
                continue
            letzter_tag = max(werte)
            if letzter_tag < juengster_erlaubt:
                continue
            juengster = werte[letzter_tag]
            if juengster <= 0:
                continue
            verhaeltnis = max(juengster / aktuell, aktuell / juengster)
            if verhaeltnis > MAX_ABWEICHUNG_REIHE_ZU_SNAPSHOT:
                logger.warning(
                    "Kursreihe %s (%s) verworfen: juengster Reihenwert %.4f, aktueller "
                    "Preis %.4f - Faktor %.1f. Die Reihe gehoert nicht zu diesem "
                    "Instrument; das Symbol wird als 'ohne Kurs' gefuehrt statt falsch "
                    "bewertet.",
                    symbol, waehrung, juengster, aktuell, verhaeltnis,
                )
                del reihe[symbol]
                verworfen.append(f"{symbol} ({waehrung}, Faktor {verhaeltnis:.1f})")
    return verworfen


def rekonstruiere_stichtag(
    conn: sqlite3.Connection,
    *,
    ab_datum: str,
    bis_datum: str | None = None,
    watchlist: list | None = None,
) -> RekonstruktionsErgebnis:
    """Portfoliowert je Tag aus den HEUTIGEN Bestaenden und der Kurshistorie.

    `ab_datum` ist Pflicht und ohne Vorbelegung - der Aufrufer muss sich
    festlegen, wie weit zurueck die heutigen Bestaende noch gelten. Je weiter
    zurueck, desto mehr zwischenzeitliche Kaeufe/Verkaeufe verfaelschen das
    Ergebnis. Ein Standardwert wuerde diese Entscheidung verstecken.

    Fehlt ein Kurs, wird das Symbol an diesem Tag NICHT mit 0 bewertet, sondern
    uebersprungen und in `symbole_ohne_kurs` gezaehlt. Sonst saehe eine
    Datenluecke wie ein Kurssturz aus - und Z-3 wuerde auf eine Luecke
    ausloesen."""
    bis = bis_datum or _heute_utc()
    holdings = [h for h in db.get_all_holdings(conn) if h.quantity > 0]
    if not holdings:
        logger.warning("Portfolio-Rekonstruktion: keine Bestaende vorhanden")
        return RekonstruktionsErgebnis()

    watchlist = watchlist if watchlist is not None else config.get_watchlist()
    coingecko_ids = {a.symbol: a.coingecko_id for a in watchlist if a.coingecko_id}
    # Cash-Aequivalente haben per Definition den Kurs 1,00 EUR und brauchen
    # deshalb GAR KEINE Kurshistorie. Ohne diesen Zweig fielen sie in die
    # "kein Kurs"-Luecke und gingen mit 0 in den Portfoliowert ein - bei einem
    # Bestand von ueber 1200 EUR (Stand 04.08., EURCV) ein Fehler, der jeden
    # Drawdown-Wert unbrauchbar macht. Das Feld existiert bereits in der
    # Watchlist, es musste nur benutzt werden.
    cash_aequivalente = {a.symbol for a in watchlist if a.ist_cash_aequivalent}

    symbole = {h.symbol for h in holdings}
    mengen = {h.symbol: h.quantity for h in holdings}
    direkt, usd_roh = _eur_kurse_je_symbol(
        conn, symbole - cash_aequivalente, ab_datum, coingecko_ids
    )
    reihen_verworfen = _verwerfe_unplausible_reihen(conn, direkt, usd_roh)
    fx, fx_verworfen = tages_fx_kurse(conn)

    # Handelstage aus den vorhandenen Kursen ableiten statt einen Kalender zu
    # erzeugen: an Tagen ohne jeden Kurs gab es auch keinen bewertbaren Stand
    # (Wochenenden bei Aktien/ETFs). Ein kuenstlich erzeugter Kalendertag
    # brächte nur eine Zeile mit lauter Luecken.
    tage = sorted(
        {d for reihe in direkt.values() for d in reihe if ab_datum <= d <= bis}
        | {d for reihe in usd_roh.values() for d in reihe if ab_datum <= d <= bis}
    )

    diagnosen = {s: SymbolDiagnose(symbol=s, menge=mengen[s]) for s in symbole}
    ergebnis = RekonstruktionsErgebnis(fx_tage_verworfen=fx_verworfen,
                                       reihen_verworfen=reihen_verworfen)

    for tag in tage:
        wert = 0.0
        ohne_kurs = 0
        for symbol in symbole:
            diag = diagnosen[symbol]
            if symbol in cash_aequivalente:
                wert += mengen[symbol] * 1.0
                diag.tage_direkt_eur += 1
                diag.letzter_kurs_eur = 1.0
                continue
            kurs_eur = direkt.get(symbol, {}).get(tag)
            if kurs_eur is not None:
                diag.tage_direkt_eur += 1
            else:
                kurs_usd = usd_roh.get(symbol, {}).get(tag)
                tages_fx = fx.get(tag)
                if kurs_usd is not None and tages_fx is not None:
                    kurs_eur = kurs_usd * tages_fx
                    diag.tage_ueber_fx += 1
                else:
                    diag.tage_ohne_kurs += 1
                    ohne_kurs += 1
                    continue
            wert += mengen[symbol] * kurs_eur
            diag.letzter_kurs_eur = kurs_eur

        ergebnis.tageswerte.append((tag, wert, len(symbole), ohne_kurs))

    ergebnis.symbol_diagnosen = sorted(
        diagnosen.values(), key=lambda d: (-d.tage_ohne_kurs, d.symbol)
    )
    return ergebnis


# --- Bestandsverlauf aus Transaktionen (Stufe 2) ----------------------------
# Regeln am 04.08. an den echten Daten hergeleitet, nicht ausgedacht: erst die
# naive Annahme (incoming +, outgoing -) gegen den Bestands-Schnappschuss
# gerechnet, dann die Abweichungen einzeln angesehen. 92 von 146 Symbolen
# stimmten sofort; von den 54 Abweichungen waren zwei Drittel gar keine
# Datenprobleme (Nicht-Krypto, Symbol-Override, Fliesskomma-Reste).


def normal_wallet_delta(tx: dict) -> float | None:
    """Wirkung EINER Buchung auf das normale Wallet. None = beruehrt es nicht.

    Der Margin-Teil ist der eigentliche Inhalt dieser Funktion. Ohne ihn stimmt
    der ENDSTAND trotzdem - ueber eine abgeschlossene Position heben sich
    Eroeffnung und Schliessung exakt auf, das Episoden-Netto ist 0. Fuer einen
    Tag MITTENDRIN gilt das nicht: eine offene Margin-Position wuerde dem
    normalen Bestand zugeschlagen.

    Gemessen an einer vollstaendigen NEAR-Episode (22.-27.07.2026): naiv lagen
    am 24.07. 355,33 NEAR im Bestand, tatsaechlich 0 - bei ~1,60 EUR gut
    570 EUR Scheinvermoegen. Ein Fehler, der jeden Endstands-Test besteht.

    Die Buchungsmechanik dahinter, am Beispiel einer 3x-Eroeffnung ueber 600 EUR:
      EURCV sell  outgoing 600  margin_trading.open    -> aus dem normalen Wallet
      EURCV transfer in  400    margin_trading.borrow  -> geliehen, ins normale
      NEAR  buy   incoming 355  margin_trading.open    -> ins MARGIN-Wallet
    Netto normal: -200 EUR, also genau das Eigenkapital. Beim Schliessen kommt
    `margin_trading.close` als PAAR aus incoming und outgoing mit identischem
    Betrag - das ist der Uebertrag margin -> normal, zaehlen darf nur eine Seite.
    """
    tags = set(tx.get("tags") or ())
    menge = tx["amount_cryptocoin_wallet"]
    eingehend = tx["in_or_out"] == "incoming"

    if "margin_trading.open" in tags:
        return None if eingehend else -menge
    if "margin_trading.repay" in tags or "margin_trading.fee" in tags:
        return None  # beides aus dem Margin-Wallet
    if "margin_trading.close" in tags:
        return menge if eingehend else None  # nur der Eingang ins normale Wallet
    return menge if eingehend else -menge


def bestandsverlauf(
    transaktionen: list[dict],
    *,
    symbol_overrides: dict[str, str] | None = None,
    trades: list[dict] | None = None,
) -> dict[str, dict[str, float]]:
    """Bestand je Symbol am ENDE jedes Tages, an dem sich etwas bewegt hat.

    Bewusst nur Bewegungstage: dazwischen aendert sich nichts, und der Aufrufer
    kann jeden Tag der Kursreihe auf den letzten Bewegungstag davor
    zurueckfuehren. Das haelt das Ergebnis klein und macht es lesbar.

    `symbol_overrides` bildet Bitpanda-Symbole auf die internen ab (z.B.
    "CC" -> "CANTON", "VST-US" -> "VST", "IS0C" -> "ISOC"). Ohne diese Abbildung
    landen 868,97 CANTON unter einem Symbol, das die Watchlist nicht kennt - im
    ersten Lauf genau so passiert.

    `trades` (GET /trades, alle Assetklassen) ERGAENZT die Wallet-Transaktionen
    fuer Aktien/ETF/ETC. `/wallets/transactions` fuehrt nur Krypto-Wallets, und
    `/asset-wallets/transactions` existiert nicht (siehe api/bitpanda.py::
    get_trades()).

    ERGAENZT, NICHT ERSETZT - und das ist hier mechanisch erzwungen: ein Trade
    wird nur beruecksichtigt, wenn das Symbol in den Transaktionen UEBERHAUPT
    NICHT vorkommt. Wuerde man beide Quellen fuer dasselbe Symbol mischen,
    zaehlte jeder Krypto-Kauf doppelt (er steht in beiden). Wuerde man umgekehrt
    fuer Krypto auf `/trades` umstellen, verlaere man 1468 `instant_trade_bonus`-
    sowie alle `stake`/`unstake`/`reward`-Buchungen - `/trades` enthaelt nur
    Trades.

    Verifiziert am 04.08. gegen den echten Account: alle 13 Nicht-Krypto-Werte
    treffen `holdings.quantity` auf sechs Nachkommastellen. Fuer diese
    Assetklassen gibt es also keine Mengenaenderungen ausserhalb von Trades
    (keine Splits, keine Fusionen im betrachteten Zeitraum).
    """
    overrides = symbol_overrides or {}
    ereignisse: list[tuple[int, str, str, float]] = []

    krypto_symbole: set[str] = set()
    for tx in transaktionen:
        delta = normal_wallet_delta(tx)
        if delta is None:
            continue
        roh = tx["cryptocoin_symbol"]
        symbol = overrides.get(roh, roh)
        krypto_symbole.add(symbol)
        ereignisse.append((tx["unix_timestamp"], tx["datum_utc"], symbol, delta))

    for tr in trades or []:
        if tr.get("status") and tr["status"] != "finished":
            continue  # nur abgeschlossene Trades aendern den Bestand
        symbol = overrides.get(tr["symbol"], tr["symbol"])
        if symbol in krypto_symbole:
            continue  # schon ueber die Wallet-Transaktionen abgedeckt
        menge = tr["amount_cryptocoin"]
        ereignisse.append((
            tr["unix_timestamp"], tr["datum_utc"], symbol,
            menge if tr["type"] == "buy" else -menge,
        ))

    laufend: dict[str, float] = {}
    verlauf: dict[str, dict[str, float]] = {}
    for _, datum, symbol, delta in sorted(ereignisse, key=lambda e: e[0]):
        laufend[symbol] = laufend.get(symbol, 0.0) + delta
        verlauf[datum] = dict(laufend)
    return verlauf


def pruefe_gegen_holdings(
    verlauf: dict[str, dict[str, float]],
    holdings: dict[str, float],
    *,
    toleranz_relativ: float = 0.01,
    epsilon: float = 1e-6,
) -> dict[str, list]:
    """Der Pruefstein: der rekonstruierte Endstand MUSS holdings.quantity treffen.

    Er hat nur dann Aussagekraft, wenn der Verlauf VORWAERTS von null gerechnet
    wurde. Rueckwaerts vom heutigen Bestand waere er per Konstruktion erfuellt
    und wuerde jede falsche Regel bestehen.

    Drei getrennte Toepfe statt einer Abweichungsliste, weil sie
    unterschiedliches bedeuten:
      `treffer`        - stimmt
      `glatt_aufgeloest` - beide praktisch null; vollstaendig verkaufte
                         Positionen hinterlassen Fliesskomma-Reste. Ein
                         relativer Vergleich meldet hier 100% Abweichung,
                         weil er durch ~1e-12 teilt - das ist ein Fehler der
                         Pruefung, nicht der Daten.
      `nicht_im_verlauf` - im Bestand, aber ohne jede Buchung. Aktien/ETF/ETC
                         stehen nicht in /wallets/transactions (13 Symbole,
                         Stand 04.08.) - eine bekannte Luecke, keine Abweichung.
      `abweichungen`   - alles andere. DAS sind die Faelle zum Ansehen.
    """
    endstand = verlauf[max(verlauf)] if verlauf else {}
    ergebnis: dict[str, list] = {
        "treffer": [], "glatt_aufgeloest": [], "nicht_im_verlauf": [], "abweichungen": [],
    }
    for symbol in sorted(set(endstand) | set(holdings)):
        soll = holdings.get(symbol, 0.0)
        ist = endstand.get(symbol, 0.0)
        if symbol not in endstand and soll > epsilon:
            ergebnis["nicht_im_verlauf"].append(symbol)
            continue
        abstand = abs(ist - soll)
        if abstand < epsilon and abs(soll) < epsilon:
            ergebnis["glatt_aufgeloest"].append(symbol)
        elif abstand / max(abs(soll), abs(ist), epsilon) < toleranz_relativ:
            ergebnis["treffer"].append(symbol)
        else:
            ergebnis["abweichungen"].append((symbol, soll, ist))
    return ergebnis


def verketteter_index(
    tage: list[str],
    mengen_am: "callable",
    kurs_am: "callable",
    *,
    startwert: float = 100.0,
) -> list[tuple[str, float, int]]:
    """Mengenkonstanter Index - die Grundlage, auf der Z-3 rechnen muss.

    WARUM NICHT DER ROHE PORTFOLIOWERT
    Ein Zukauf hebt den Portfoliowert, ist aber kein Gewinn; ein Verkauf senkt
    ihn, ist aber kein Verlust. Eine Drawdown-Notbremse auf der rohen Wertreihe
    wuerde also auf Handelsaktivitaet reagieren statt auf Marktbewegung - und
    zwar in beide Richtungen falsch: ein grosser Verkauf koennte Z-3 grundlos
    ausloesen, ein grosser Zukauf einen echten Einbruch verdecken.

    Das ist keine graue Theorie: am 12.07. gab es eine Einzahlung ueber 2.500
    EUR, dazu laufende Sparplan-Kaeufe. Der Fiat-Zufluss selbst steht nicht im
    Krypto-Export, aber sobald er zu einem Kauf wird, hebt er die Mengen - und
    damit den rohen Wert.

    DIE FORMEL
    Fuer jeden Tag wird die Rendite mit den Mengen des VORTAGS gerechnet:

        r_t = (Summe q_{t-1} * p_t) / (Summe q_{t-1} * p_{t-1}) - 1

    Weil in Zaehler und Nenner dieselben Mengen stehen, faellt jede
    zwischenzeitliche Mengenaenderung heraus - uebrig bleibt reine
    Kursbewegung. Die Tagesrenditen werden dann verkettet
    (I_t = I_{t-1} * (1 + r_t)). Das ist die zeitgewichtete Rendite, der
    uebliche Weg, Performance von Ein- und Auszahlungen zu trennen.

    `mengen_am(tag) -> dict[symbol, menge]` und
    `kurs_am(symbol, tag) -> float | None` werden hereingereicht, damit diese
    Funktion rein rechnerisch bleibt und ohne Datenbank testbar ist.

    Rueckgabe je Tag: (datum, indexwert, anzahl_bewerteter_symbole). Die dritte
    Zahl ist kein Beiwerk - faellt sie ploetzlich, beruht die Tagesrendite auf
    weniger Positionen und ist entsprechend weniger belastbar.

    Ein Symbol geht nur in die Rendite ein, wenn es an BEIDEN Tagen einen Kurs
    hat. Sonst waere der Vergleich schief: ein Symbol nur im Zaehler wirkt wie
    ein Kurssprung aus dem Nichts, nur im Nenner wie ein Totalverlust.
    """
    index = startwert
    reihe: list[tuple[str, float, int]] = []
    for i, tag in enumerate(tage):
        if i == 0:
            reihe.append((tag, index, 0))
            continue
        vortag = tage[i - 1]
        basis = mengen_am(vortag)
        alt = neu = 0.0
        bewertet = 0
        for symbol, menge in basis.items():
            if menge <= MIN_MENGE_REAL:
                continue
            p_alt, p_neu = kurs_am(symbol, vortag), kurs_am(symbol, tag)
            if p_alt is None or p_neu is None:
                continue
            alt += menge * p_alt
            neu += menge * p_neu
            bewertet += 1
        if alt > 0:
            index *= neu / alt
        reihe.append((tag, index, bewertet))
    return reihe


def groesster_rueckschlag(reihe: list[tuple[str, float, int]]) -> dict:
    """Groesster Rueckgang vom laufenden Hoechststand - die Zahl, gegen die
    Z-3/RM-7 seine Schwelle (`ziele.max_drawdown_prozent`, 15) prueft.

    Zusaetzlich `aktuell_prozent`: der Abstand zum Hoechststand HEUTE. Fuer die
    Notbremse ist das der eigentlich relevante Wert - der historisch groesste
    Rueckschlag ist Kontext, ausgeloest wird auf dem aktuellen."""
    if not reihe:
        return {"max_prozent": 0.0, "aktuell_prozent": 0.0, "hoch_am": None, "tief_am": None}
    hoch = reihe[0][1]
    hoch_am = tief_am = reihe[0][0]
    schlimmster_hoch_am = reihe[0][0]
    max_rueckschlag = 0.0
    for tag, wert, _ in reihe:
        if wert > hoch:
            hoch, hoch_am = wert, tag
        rueckschlag = (hoch - wert) / hoch * 100 if hoch > 0 else 0.0
        if rueckschlag > max_rueckschlag:
            max_rueckschlag, tief_am, schlimmster_hoch_am = rueckschlag, tag, hoch_am
    letzter = reihe[-1][1]
    return {
        "max_prozent": max_rueckschlag,
        "aktuell_prozent": (hoch - letzter) / hoch * 100 if hoch > 0 else 0.0,
        "hoch_am": schlimmster_hoch_am,
        "tief_am": tief_am,
    }


def _kurs_lookup(
    conn: sqlite3.Connection,
    symbole: set[str],
    ab_datum: str,
    coingecko_ids: dict[str, str],
    cash_aequivalente: set[str],
) -> tuple["callable", dict[str, str]]:
    """Baut eine `kurs_am(symbol, tag) -> float | None`-Funktion und meldet je
    Symbol, woher die Kurse kamen ('eur', 'fx', 'cash', 'keine').

    Einmal alle Kurse laden statt je Abfrage in die DB: bei 88 Tagen x 33
    Symbolen waeren das sonst knapp 3000 Einzelabfragen."""
    direkt, usd_roh = _eur_kurse_je_symbol(
        conn, symbole - cash_aequivalente, ab_datum, coingecko_ids
    )
    fx, _ = tages_fx_kurse(conn)

    herkunft: dict[str, str] = {}
    for symbol in symbole:
        if symbol in cash_aequivalente:
            herkunft[symbol] = "cash"
        elif direkt.get(symbol):
            herkunft[symbol] = "eur"
        elif usd_roh.get(symbol):
            herkunft[symbol] = "fx"
        else:
            herkunft[symbol] = "keine"

    def kurs_am(symbol: str, tag: str) -> float | None:
        if symbol in cash_aequivalente:
            return 1.0
        kurs = direkt.get(symbol, {}).get(tag)
        if kurs is not None:
            return kurs
        usd = usd_roh.get(symbol, {}).get(tag)
        tages_fx = fx.get(tag)
        return usd * tages_fx if usd is not None and tages_fx is not None else None

    return kurs_am, herkunft


def rekonstruiere_aus_transaktionen(
    conn: sqlite3.Connection,
    transaktionen: list[dict],
    holdings: dict[str, float],
    *,
    ab_datum: str,
    watchlist: list | None = None,
    symbol_overrides: dict[str, str] | None = None,
    nur_symbole: set[str] | None = None,
    trades: list[dict] | None = None,
) -> tuple[list[tuple[str, float, int, int]], dict]:
    """Alle drei Schichten zusammen: Buchungen -> Mengen je Tag -> EUR-Wert
    je Tag -> mengenkonstanter Index.

    NAEHERUNG FUER NICHT-KRYPTO (Nutzer-Entscheidung 04.08.)
    Aktien, ETFs und ETCs stehen nicht in `/wallets/transactions` - fuer sie
    gibt es keinen Bestandsverlauf. Ihre HEUTIGE Menge wird deshalb konstant
    ueber den ganzen Zeitraum angesetzt. Das ist genau dann richtig, wenn in
    diesen Werten nicht gehandelt wurde, und wird mit jedem zurueckliegenden
    Kauf/Verkauf ungenauer.

    Die Naeherung wird NICHT stillschweigend angewandt: jedes betroffene Symbol
    steht namentlich in `diagnose["naeherung_konstante_menge"]`, und wer die
    Zahlen liest, soll die Liste sehen. Fuer den Drawdown ist der Effekt
    ausserdem gedaempft - der Index rechnet mit den Mengen des Vortags, und
    eine konstante Menge ist ueber zwei aufeinanderfolgende Tage per Definition
    unveraendert. Falsch wird nur das GEWICHT dieser Werte im Index, nicht ihre
    Kursbewegung.

    Rueckgabe: (reihe, diagnose). Reihe je Tag:
    (datum, wert_eur, index, anzahl_bewerteter_symbole).
    """
    watchlist = watchlist if watchlist is not None else config.get_watchlist()
    coingecko_ids = {a.symbol: a.coingecko_id for a in watchlist if a.coingecko_id}
    cash_aequivalente = {a.symbol for a in watchlist if a.ist_cash_aequivalent}

    verlauf = bestandsverlauf(transaktionen, symbol_overrides=symbol_overrides, trades=trades)
    bewegungstage = sorted(verlauf)
    ohne_verlauf = {
        s: menge for s, menge in holdings.items()
        if menge > 0 and (not bewegungstage or s not in verlauf[bewegungstage[-1]])
    }
    if nur_symbole is not None:
        verlauf = {t: {s: m for s, m in stand.items() if s in nur_symbole}
                   for t, stand in verlauf.items()}
        ohne_verlauf = {s: m for s, m in ohne_verlauf.items() if s in nur_symbole}

    def mengen_am(tag: str) -> dict[str, float]:
        """Bestand am Ende von `tag`: der letzte Bewegungstag davor, ergaenzt um
        die konstant gehaltenen Nicht-Krypto-Werte."""
        stand: dict[str, float] = {}
        for bewegungstag in bewegungstage:
            if bewegungstag > tag:
                break
            stand = verlauf[bewegungstag]
        return {**stand, **ohne_verlauf}

    alle_symbole = set(ohne_verlauf) | {
        s for tagesstand in verlauf.values() for s in tagesstand
    }
    kurs_am, herkunft = _kurs_lookup(
        conn, alle_symbole, ab_datum, coingecko_ids, cash_aequivalente
    )

    # Handelstage aus den Kursen ableiten, nicht aus einem Kalender: an Tagen
    # ohne jeden Kurs gab es keinen bewertbaren Stand.
    tage = sorted({
        r["date"] for r in conn.execute(
            "SELECT DISTINCT date FROM price_history_ohlc WHERE date >= ?", (ab_datum,)
        ).fetchall()
    } | {
        r["date"] for r in conn.execute(
            "SELECT DISTINCT date FROM price_history WHERE date >= ?", (ab_datum,)
        ).fetchall()
    })

    index_reihe = verketteter_index(tage, mengen_am, kurs_am)
    reihe: list[tuple[str, float, int, int]] = []
    for (tag, index, bewertet) in index_reihe:
        stand = mengen_am(tag)
        wert = 0.0
        ohne_kurs = 0
        for symbol, menge in stand.items():
            if menge <= MIN_MENGE_REAL:
                continue
            kurs = kurs_am(symbol, tag)
            if kurs is None:
                ohne_kurs += 1
            else:
                wert += menge * kurs
        reihe.append((tag, wert, index, ohne_kurs))
        del bewertet

    # Welche Symbole am LETZTEN Tag ohne Kurs blieben, mit ihrer Menge. Die
    # blosse Anzahl sagt zu wenig: sie unterscheidet nicht zwischen "eine grosse
    # Position wird nicht bewertet" (ernst) und "viele Kleinstposten" (egal).
    letzter_tag = tage[-1] if tage else None
    ohne_kurs_detail = []
    if letzter_tag:
        for symbol, menge in sorted(mengen_am(letzter_tag).items()):
            if menge > MIN_MENGE_REAL and kurs_am(symbol, letzter_tag) is None:
                ohne_kurs_detail.append((symbol, menge))

    diagnose = {
        "naeherung_konstante_menge": sorted(ohne_verlauf),
        "ohne_kurs_letzter_tag": ohne_kurs_detail,
        "kursherkunft": herkunft,
        "ohne_jeden_kurs": sorted(s for s, h in herkunft.items() if h == "keine"),
        "bewegungstage_gesamt": len(bewegungstage),
        "bewegungstage_im_fenster": sum(1 for t in bewegungstage if t >= ab_datum),
    }
    return reihe, diagnose


def reihen_je_kategorie(
    conn: sqlite3.Connection,
    transaktionen: list[dict],
    holdings: dict[str, float],
    *,
    ab_datum: str,
    watchlist: list | None = None,
    symbol_overrides: dict[str, str] | None = None,
    trades: list[dict] | None = None,
) -> dict[str, tuple[list, dict]]:
    """Dieselbe Reihe zusaetzlich je Assetklasse - als DIAGNOSE, nicht als
    zweiter Ausloeser.

    ROLLENVERTEILUNG (Nutzer-Entscheidung 04.08., nach eigenem Vorschlag)
    Ausgeloest wird Z-3/RM-7 weiterhin auf dem GESAMTwert. Das ist keine
    Bequemlichkeit, sondern folgt aus dem Zweck der Regel: Z-3 schuetzt
    Kapital, und Diversifikation ist genau dafuer da. Faellt Krypto um 20%
    waehrend Aktien halten, liegt der Gesamtrueckschlag vielleicht bei 12% -
    das Portfolio ist intakt, ein kategoriebezogener Alarm waere ein
    Fehlsignal. Ausserdem ist `ziele.max_drawdown_prozent` eine
    Portfolio-Groesse, und RG-6 stellt Z-3 unter Aenderungsschutz; ein zweiter
    Ausloeser waere eine neue Regel, keine Anpassung.

    WOFUER DIE AUFSCHLUESSELUNG DANN DA IST
    Sie beantwortet die Frage, die nach jedem Alarm sofort kommt: woher kommt
    der Rueckschlag? Gedacht fuers Dashboard, die Alert-Mail und perspektivisch
    als Fakt fuer die Analysten.

    UND EIN QUALITAETSARGUMENT, das nicht untergehen soll: die Krypto-Reihe
    kommt OHNE Naeherung aus. Jede Mengenaenderung ist dort durch eine Buchung
    belegt, lueckenlos ueber zwei Jahre. Die konstant gehaltenen Mengen
    betreffen ausschliesslich Aktien/ETF/ETC. Wer beide Reihen nebeneinander
    liest, sollte wissen, dass die eine gemessen und die andere teilweise
    angenommen ist - `diagnose["naeherung_konstante_menge"]` sagt es je Reihe.

    Rueckgabe: {"gesamt": (reihe, diagnose), "krypto": (...), ...}
    """
    watchlist = watchlist if watchlist is not None else config.get_watchlist()
    je_klasse: dict[str, set[str]] = {}
    for asset in watchlist:
        klasse = getattr(asset, "assetklasse", None) or "unbekannt"
        je_klasse.setdefault(klasse, set()).add(asset.symbol)

    ergebnis: dict[str, tuple[list, dict]] = {
        "gesamt": rekonstruiere_aus_transaktionen(
            conn, transaktionen, holdings, ab_datum=ab_datum,
            watchlist=watchlist, symbol_overrides=symbol_overrides, trades=trades,
        )
    }
    for klasse, symbole in sorted(je_klasse.items()):
        # Leere Kategorien ueberspringen statt eine Reihe aus Nullen zu bauen -
        # eine flache Linie bei 100 saehe aus wie "keine Bewegung" statt wie
        # "keine Daten".
        if not (symbole & set(holdings)):
            continue
        ergebnis[klasse] = rekonstruiere_aus_transaktionen(
            conn, transaktionen, holdings, ab_datum=ab_datum,
            watchlist=watchlist, symbol_overrides=symbol_overrides,
            nur_symbole=symbole, trades=trades,
        )
    return ergebnis


def schreibe_tageswert(
    conn: sqlite3.Connection,
    *,
    datum: str | None = None,
    watchlist: list | None = None,
) -> dict:
    """Den heutigen Portfoliowert fortschreiben - der taegliche Betriebsteil.

    Setzt den Index dort fort, wo die letzte Zeile aufgehoert hat: die
    Tagesrendite wird mit den Mengen des VORTAGS gerechnet (aus `mengen_json`,
    nicht aus `holdings` - letzteres ist zum Zeitpunkt des Laufs schon der
    heutige Stand und wuerde den Zukauf mitzaehlen, den der Index gerade
    herausrechnen soll).

    Gibt es noch keine Vorzeile, startet der Index bei 100 - dann ist der
    Rueckschlag naturgemaess 0, bis genug Historie da ist.

    WORAUF ZU ACHTEN IST: `symbole_ohne_kurs` in der geschriebenen Zeile. Steigt
    diese Zahl, fehlen Kurse, und der Tageswert ist zu niedrig - das saehe wie
    ein Kursrutsch aus. Deshalb wird sie mitgeschrieben und nicht nur geloggt.
    """
    # BEZUGSTAG IST DER VORTAG (Korrektur 07.08.). Ein TAGESSCHLUSSwert
    # existiert erst nach Tagesende - der Job um 06:30 kann den laufenden Tag
    # gar nicht bewerten, weil die meisten Tageskerzen noch fehlen. Genau daran
    # sind beide bisherigen Laeufe gescheitert (3,0 % und 42,4 % Abdeckung,
    # siehe MIN_ABDECKUNG_FUER_TAGESWERT).
    #
    # `datum` explizit uebergeben ueberschreibt das weiterhin - Nachlaeufe und
    # Tests brauchen den freien Zugriff.
    tag = datum or _gestern_utc()
    watchlist = watchlist if watchlist is not None else config.get_watchlist()
    coingecko_ids = {a.symbol: a.coingecko_id for a in watchlist if a.coingecko_id}
    cash_aequivalente = {a.symbol for a in watchlist if a.ist_cash_aequivalent}

    # ⚠️⚠️ DAS GESTAKTE ZAEHLT MIT (P-3, Nutzerentscheidung 11.09.2026).
    #
    # Hier stand `h.quantity > 0` - gestakte Mengen fehlten. Am Notebook
    # lagen neun Werte NUR gestaked (SOL, TAO, SUI, NEAR, AVAX, HYPE, SEI,
    # BNB, VSN), ETH zu 97 %: rund 6.100 EUR, 38 % des Kapitals ohne Cash.
    # Genau dieser Wert ist die Bezugsgroesse fuer r x Kapital (P-5).
    #
    # ⚠️ DER INDEX SPRINGT DADURCH NICHT (2.375-index): er rechnet unten
    # beide Kurse gegen die Mengen der VORZEILE. Springen darf nur
    # `wert_eur`, einmal - und genau das ist die Korrektur.
    holdings = {
        h.symbol: (h.quantity or 0.0) + (h.staked_quantity or 0.0)
        for h in db.get_all_holdings(conn)
        if (h.quantity or 0.0) + (h.staked_quantity or 0.0) > MIN_MENGE_REAL
    }
    vorzeilen = [z for z in db.get_portfolio_wert_historie(conn) if z["datum"] < tag]
    vorzeile = vorzeilen[-1] if vorzeilen else None

    # Die Fortschreibung braucht Kurse VOR dem Bezugstag.
    _fruehestens = (datetime.strptime(tag, "%Y-%m-%d").date()
                    - timedelta(days=MAX_FORTSCHREIBEN_TAGE)).isoformat()
    ab = min(vorzeile["datum"], _fruehestens) if vorzeile else _fruehestens
    kurs_am, _ = _kurs_lookup(
        conn, set(holdings) | set(json.loads(vorzeile["mengen_json"] or "{}") if vorzeile else ()),
        ab, coingecko_ids, cash_aequivalente,
    )

    def kurs_fort(symbol: str, t: str) -> tuple[float | None, int | None]:
        """(Kurs, wie viele Tage alt) - der letzte bekannte Schlusskurs,
        hoechstens MAX_FORTSCHREIBEN_TAGE zurueck. Siehe die Konstante."""
        t0 = datetime.strptime(t, "%Y-%m-%d").date()
        for alter in range(MAX_FORTSCHREIBEN_TAGE + 1):
            k = kurs_am(symbol, (t0 - timedelta(days=alter)).isoformat())
            if k is not None:
                return k, alter
        return None, None

    wert = 0.0
    ohne_kurs = 0
    fortgeschrieben: list[str] = []
    # Je Symbol, wie alt der verwendete Kurs ist (nur fortgeschriebene, und
    # ohne Kurs = None) - fuer die Eingabepruefung des Jobs
    # (`fehlende_handelstagskurse`, Befund 2.387-fortschreibung).
    alter_je_symbol: dict[str, int | None] = {}
    for symbol, menge in holdings.items():
        kurs, alter = kurs_fort(symbol, tag)
        if kurs is None:
            ohne_kurs += 1
            alter_je_symbol[symbol] = None
        else:
            wert += menge * kurs
            if alter:
                fortgeschrieben.append(f"{symbol} ({alter} T)")
                alter_je_symbol[symbol] = alter

    index = 100.0
    if vorzeile and vorzeile["index_wert"] and vorzeile["mengen_json"]:
        basis = json.loads(vorzeile["mengen_json"])
        alt = neu = 0.0
        for symbol, menge in basis.items():
            p_alt, p_neu = kurs_fort(symbol, vorzeile["datum"])[0], kurs_fort(symbol, tag)[0]
            if p_alt is None or p_neu is None or menge <= 0:
                continue
            alt += menge * p_alt
            neu += menge * p_neu
        index = vorzeile["index_wert"] * (neu / alt) if alt > 0 else vorzeile["index_wert"]

    # ABDECKUNGSWACHE: ein Tag, an dem die meisten Kurse fehlen, ist keine
    # Messung, sondern eine Luecke. Ihn zu schreiben erzeugt einen Wert, der wie
    # ein Kurssturz aussieht - und der steht dann in jeder Anzeige, die
    # `wert_eur` liest.
    abdeckung = (len(holdings) - ohne_kurs) / len(holdings) if holdings else 0.0
    if abdeckung < MIN_ABDECKUNG_FUER_TAGESWERT:
        logger.warning(
            "Tageswert %s NICHT geschrieben: nur %d von %d Symbolen haben einen Kurs "
            "(%.0f %%, Mindestabdeckung %.0f %%). Der Tag bleibt eine Luecke - das ist "
            "richtiger als ein Wert, der wie ein Kurssturz aussieht.",
            tag, len(holdings) - ohne_kurs, len(holdings), abdeckung * 100,
            MIN_ABDECKUNG_FUER_TAGESWERT * 100,
        )
        return {"datum": tag, "wert_eur": None, "index": None,
                "symbole_ohne_kurs": ohne_kurs, "geschrieben": False,
                "abdeckung": abdeckung, "fortgeschrieben": fortgeschrieben,
                "alter_je_symbol": alter_je_symbol}

    if fortgeschrieben:
        # SICHTBAR, NICHT STILL: welcher Kurs nicht vom Bezugstag stammt.
        logger.info(
            "Tageswert %s: %d Kurse fortgeschrieben (letzter bekannter "
            "Schlusskurs, hoechstens %d Tage): %s",
            tag, len(fortgeschrieben), MAX_FORTSCHREIBEN_TAGE,
            ", ".join(fortgeschrieben))

    db.upsert_portfolio_wert(
        conn, tag, wert,
        # F1 (16.09.2026): die Spalte zeigt das GESAMTE Cash, auch das in offenen
        # Orders gebundene - es gehoert dem Nutzer. Ohne neuen Abgleich der alte
        # Wert. Das Kapital fuer den Hebel liest diese Spalte NICHT (P-5).
        cash_eur=_cash_gesamt(conn),
        symbole_gesamt=len(holdings),
        symbole_ohne_kurs=ohne_kurs,
        quelle=QUELLE_LAUFEND,
        index_wert=index,
        mengen_json=json.dumps(holdings),
    )
    return {"datum": tag, "wert_eur": wert, "index": index,
            "symbole_ohne_kurs": ohne_kurs, "geschrieben": True, "abdeckung": abdeckung,
            "fortgeschrieben": fortgeschrieben, "alter_je_symbol": alter_je_symbol}


def fehlende_handelstagskurse(ergebnis: dict, watchlist: list) -> list[str]:
    """Welche BOERSENTITEL haben am Bezugstag keinen Kurs DIESES Tages? (15.09.2026)

    ⚠️⚠️ BEFUND 2.387-fortschreibung. Die Fortschreibung selbst ist richtig -
    am Wochenende hat ein ETF keinen neuen Kurs. Aber an einem WERKTAG hat er
    einen, und der Tageswert nahm trotzdem den des Vortags: der Kursreihen-Job
    lief 24 h nach dem App-Start (am Notebook 22:32 UTC), und
    `staleness.letzter_abgeschlossener_handelstag` zaehlt den heutigen Tag erst
    ab Mitternacht UTC - eine Reihe mit Freitagskurs galt am Montagabend als
    aktuell. Der Tageswert fuer Montag entsteht aber am Dienstag um 04:30 UTC.

    GEMELDET WIRD, WAS AN EINEM MONTAG BIS FREITAG FORTGESCHRIEBEN ODER OHNE KURS
    IST - fuer jede Klasse ausser Krypto (die kommt aus einem eigenen Job, handelt
    taeglich und ist hier nicht gemeint) und ausser Cash-Aequivalenten. Ein
    Boersenfeiertag erscheint hier ebenfalls; der Aufrufer laedt dann einmal
    nach, und was bleibt, steht als WARNING mit Namen im Log."""
    tag = ergebnis.get("datum")
    try:
        if datetime.strptime(str(tag), "%Y-%m-%d").weekday() >= 5:
            return []
    except ValueError:
        return []
    klasse = {a.symbol: str(getattr(a, "assetklasse", "") or "").lower()
              for a in watchlist or []}
    cash = {a.symbol for a in watchlist or [] if getattr(a, "ist_cash_aequivalent", False)}
    return sorted(sym for sym, alter in (ergebnis.get("alter_je_symbol") or {}).items()
                  if sym in klasse and klasse[sym] != "krypto" and sym not in cash
                  and (alter is None or alter >= 1))


def _cash_gesamt(conn) -> float:
    """F1: Cash gesamt (neuer Bitpanda-Abgleich), sonst das bisherige Feld."""
    try:
        wert = db.get_meta_wert(conn, "cash_gesamt_eur")
        if wert not in (None, ""):
            return float(wert)
    except Exception:                                        # noqa: BLE001
        pass
    return db.get_cash_reserve_fiat_eur(conn)


def aktuelles_kapital(conn: sqlite3.Connection, heute: str | None = None) -> dict:
    """Das KAPITAL fuer die Hebelrechnung - oder der LAUTE Grund, warum es fehlt.

    H-1 / P-1 (11.09.2026). Bezugsgroesse ist nach Nutzerentscheidung P-5
    das Gesamtkapital OHNE Cash: der juengste `wert_eur` aus
    `portfolio_wert_historie`. Bis hierher las die Rollen-Kette diese
    Tabelle nicht (N-40).

    ⚠️ KEIN STILLER VORGABEWERT (P-2, Vorgabe BEWERTUNG-NIE-BLOCKIEREN).
    Fehlt das Kapital oder ist es zu alt, ist `verwendbar` False und `satz`
    sagt es in Klartext - der Aufrufer rechnet dann OHNE Hebel und schreibt
    den Satz in die Mail. Die BEWERTUNG haengt nie daran.

    Die Funktion LOGGT NICHT: sie wird je Signal gerufen, und eine Warnung
    je Asset waere dieselbe Zeile vierzigmal. Melden ist Sache des Laufs.

    Rueckgabe: wert_eur, datum, alter_tage, symbole_gesamt,
    symbole_ohne_kurs, zustand (frisch | alt | zu_alt | fehlt), verwendbar,
    satz."""
    from agent.schreibweise import de as _de

    heute = heute or _heute_utc()
    aus = {"wert_eur": None, "datum": None, "alter_tage": None,
           "symbole_gesamt": 0, "symbole_ohne_kurs": 0,
           "zustand": "fehlt", "verwendbar": False, "satz": ""}
    try:
        zeile = conn.execute(
            "SELECT datum, wert_eur, symbole_gesamt, symbole_ohne_kurs "
            "FROM portfolio_wert_historie ORDER BY datum DESC LIMIT 1"
        ).fetchone()
    except sqlite3.Error as exc:
        aus["satz"] = ("⚠️⚠️ Kapital nicht lesbar (%s) - ohne Kapital keine "
                       "Hebelrechnung, der Trade wird als Spot gerechnet."
                       % str(exc)[:60])
        return aus
    if not zeile or not zeile[1] or float(zeile[1]) <= 0:
        aus["satz"] = ("⚠️⚠️ Kein Kapital bekannt - der Portfoliowert ist "
                       "leer. Ohne Kapital keine Hebelrechnung, der Trade "
                       "wird als Spot gerechnet.")
        return aus

    datum, wert = str(zeile[0])[:10], float(zeile[1])
    alter = (datetime.strptime(heute[:10], "%Y-%m-%d").date()
             - datetime.strptime(datum, "%Y-%m-%d").date()).days
    aus.update(wert_eur=wert, datum=datum, alter_tage=alter,
               symbole_gesamt=int(zeile[2] or 0),
               symbole_ohne_kurs=int(zeile[3] or 0))
    stand = "%s.%s." % (datum[8:10], datum[5:7])
    luecke = (", %d von %d Werten ohne Kurs" % (aus["symbole_ohne_kurs"],
                                                aus["symbole_gesamt"])
              if aus["symbole_ohne_kurs"] else "")
    if alter > KAPITAL_MAX_TAGE:
        aus["zustand"] = "zu_alt"
        aus["satz"] = ("⚠️⚠️ Kapital NICHT verwendbar - letzter Stand %s, %d "
                       "Tage alt (Grenze %d). Ohne Kapital keine "
                       "Hebelrechnung, der Trade wird als Spot gerechnet."
                       % (stand, alter, KAPITAL_MAX_TAGE))
        return aus
    aus["verwendbar"] = True
    if alter > KAPITAL_HINWEIS_TAGE:
        aus["zustand"] = "alt"
        aus["satz"] = ("⚠️ Kapital %s EUR ohne Cash - Stand %s, %d Tage alt%s. "
                       "Der Portfoliowert wird nicht fortgeschrieben."
                       % (_de(wert, 0), stand, alter, luecke))
    else:
        aus["zustand"] = "frisch"
        aus["satz"] = ("Kapital %s EUR ohne Cash (Stand %s%s)"
                       % (_de(wert, 0), stand, luecke))
    return aus


def compute_hedge_wirksamkeit(
    conn: sqlite3.Connection,
    *,
    ab_datum: str,
    bis_datum: str | None = None,
    watchlist: list | None = None,
) -> dict:
    """Hat die Absicherung den Rueckschlag gedaempft? DAS Erfolgsmass fuer Hedge.

    WARUM DIE UEBLICHE MESSUNG HIER FALSCH IST. Systemguete, SQN und
    Expectancy beantworten "verdient dieses Signal Geld?". Fuer ein
    Absicherungs-Overlay ist das die falsche Frage: ein Hedge, der Geld
    verliert waehrend das Portfolio steigt, hat FUNKTIONIERT. Er ist eine
    Versicherungspraemie, und Versicherungen haben konstruktionsbedingt einen
    negativen Erwartungswert - man kauft sie fuer Varianzreduktion, nicht fuer
    Rendite. Nach Expectancy gemessen ist das Ergebnis garantiert negativ und
    sagt genau nichts.

    WAS HIER NICHT PASSIERT, UND WARUM DAS WICHTIG IST. Der naheliegende
    Reflex - "dann dreh das Vorzeichen um" - waere schlicht falsch. Kauft man
    3QSS bei 1,45 mit Ziel 1,65 und der Nasdaq faellt, steigt 3QSS, der Trade
    gewinnt, und die R-Rechnung stimmt bereits. Das R-Multiple des einzelnen
    Trades ist RICHTIG. Falsch ist nur, es zu einer Qualitaetskennzahl zu
    aggregieren, die "negativ = schlecht" bedeutet.

    DAS RICHTIGE MASS ist deshalb kein Trade-Mass, sondern ein PORTFOLIO-Mass:
    derselbe Bestand einmal mit und einmal ohne die Absicherungspositionen,
    beide mengenkonstant verkettet, und dann die Rueckschlaege verglichen.

        Daempfung = Rueckschlag OHNE Hedge - Rueckschlag MIT Hedge

    Positiv heisst: die Absicherung hat den Einbruch abgefedert. Genau das ist
    ihre Aufgabe, und genau das misst diese Funktion.

    DIE PRAEMIE gehoert dazu und wird mitgeliefert: `praemie_prozent` ist der
    Renditeunterschied ueber den ganzen Zeitraum. In einem steigenden Markt ist
    er negativ - die Absicherung hat Rendite gekostet. Beides zusammen ist die
    ehrliche Bilanz einer Versicherung: was sie gekostet und was sie verhindert
    hat. Eine der beiden Zahlen allein ist immer irrefuehrend.

    GRENZE, die zu jeder Verwendung gehoert: gemessen wird der Zeitraum, den die
    Kursreihen hergeben - nicht der Zeitraum, in dem die Absicherung gehalten
    wurde. Solange die Hedge-Position ueber das ganze Fenster bestand, ist das
    dasselbe; bei Zu- und Verkaeufen innerhalb des Fensters nicht. `tage` und
    `hedge_symbole_bewertet` machen sichtbar, worauf die Zahl beruht.
    """
    from agent.hedge.pipeline import ist_hedge_instrument

    bis = bis_datum or _heute_utc()
    watchlist = watchlist if watchlist is not None else config.get_watchlist()
    hedge_symbole = {a.symbol for a in watchlist if ist_hedge_instrument(a)}
    holdings = {h.symbol: h.quantity for h in db.get_all_holdings(conn)
                if h.quantity > MIN_MENGE_REAL}
    gehaltene_hedges = sorted(hedge_symbole & set(holdings))
    if not gehaltene_hedges:
        return {"messbar": False, "grund": "keine Hedge-Position im Bestand",
                "hedge_symbole_bewertet": []}

    coingecko_ids = {a.symbol: a.coingecko_id for a in watchlist if a.coingecko_id}
    cash_aequivalente = {a.symbol for a in watchlist if a.ist_cash_aequivalent}
    kurs_am, _ = _kurs_lookup(conn, set(holdings), ab_datum, coingecko_ids, cash_aequivalente)

    direkt, usd_roh = _eur_kurse_je_symbol(
        conn, set(holdings) - cash_aequivalente, ab_datum, coingecko_ids)
    tage = sorted({d for reihe in (direkt, usd_roh) for werte in reihe.values()
                   for d in werte if ab_datum <= d <= bis})
    if len(tage) < 2:
        return {"messbar": False, "grund": "zu wenige Tage mit Kursen",
                "hedge_symbole_bewertet": gehaltene_hedges}

    # HABEN DIE HEDGE-POSITIONEN UEBERHAUPT KURSE? Ohne diese Pruefung liefert
    # die Funktion still 0,0 Daempfung, wenn die Hedge-Reihe fehlt -
    # verketteter_index() ueberspringt Symbole ohne Kurs, beide Reihen werden
    # identisch, und "0,0 Prozentpunkte" liest sich wie "die Absicherung hat
    # nichts gebracht" statt wie "nicht messbar". Genau der Unterschied, an dem
    # sich diese Woche schon zweimal ein Fehler versteckt hat.
    abgedeckt = {
        s: sum(1 for tag in tage if kurs_am(s, tag) is not None)
        for s in gehaltene_hedges
    }
    ohne_kurse = [s for s, n in abgedeckt.items() if n < 2]
    if len(ohne_kurse) == len(gehaltene_hedges):
        return {"messbar": False,
                "grund": f"keine Kursreihe fuer {', '.join(ohne_kurse)} im Fenster",
                "hedge_symbole_bewertet": gehaltene_hedges,
                "abdeckung_je_symbol": abgedeckt}

    ohne_hedge = {s: m for s, m in holdings.items() if s not in hedge_symbole}
    mit = verketteter_index(tage, lambda _t: holdings, kurs_am)
    ohne = verketteter_index(tage, lambda _t: ohne_hedge, kurs_am)
    r_mit, r_ohne = groesster_rueckschlag(mit), groesster_rueckschlag(ohne)

    praemie = None
    if mit and ohne and mit[0][1] and ohne[0][1]:
        rendite_mit = mit[-1][1] / mit[0][1] - 1.0
        rendite_ohne = ohne[-1][1] / ohne[0][1] - 1.0
        praemie = (rendite_mit - rendite_ohne) * 100.0

    return {
        "messbar": True,
        "ab_datum": ab_datum,
        "bis_datum": tage[-1],
        "tage": len(tage),
        "hedge_symbole_bewertet": gehaltene_hedges,
        "abdeckung_je_symbol": abgedeckt,
        "teilweise_ohne_kurse": ohne_kurse or None,
        "rueckschlag_mit_hedge_prozent": r_mit["max_prozent"],
        "rueckschlag_ohne_hedge_prozent": r_ohne["max_prozent"],
        "daempfung_prozentpunkte": r_ohne["max_prozent"] - r_mit["max_prozent"],
        "aktueller_rueckschlag_mit_prozent": r_mit["aktuell_prozent"],
        "aktueller_rueckschlag_ohne_prozent": r_ohne["aktuell_prozent"],
        "praemie_prozent": praemie,
        "lesehilfe": (
            "daempfung_prozentpunkte > 0 heisst: die Absicherung hat den "
            "Rueckschlag verringert - das ist ihre Aufgabe. praemie_prozent ist "
            "der Renditeunterschied ueber den Zeitraum und in einem steigenden "
            "Markt negativ; das ist der Preis der Versicherung, kein Fehler. "
            "Ein Hedge nach Expectancy oder SQN zu bewerten ist eine "
            "Kategorieverwechslung - siehe compute_hedge_wirksamkeit()."
        ),
    }


def pruefe_z3(conn: sqlite3.Connection, *, schwelle_prozent: float) -> dict:
    """Z-3 / RM-7 - Drawdown-Notbremse.

    HART UND NICHT UEBERSCHREIBBAR (RG-6: "Weder Nutzer noch KI duerfen RM-1,
    RM-5 oder Z-3 per Override..."). Diese Funktion nimmt deshalb bewusst
    KEINEN Override-Parameter entgegen - was es nicht gibt, kann auch nicht
    versehentlich verdrahtet werden.

    Wirkt laut Spezifikation als DRINGENDER ALERT, nicht als Automatik: das
    System kann ohnehin keine Order ausloesen (keine Handels-API bei Bitpanda).
    `ausgeloest` heisst also "melden und Kapitalschutz-Modus S-5 erwaegen",
    nicht "verkaufen".

    Gerechnet wird auf `index_wert`, NICHT auf `wert_eur` - sonst loeste ein
    grosser Verkauf die Notbremse aus und ein grosser Zukauf verdeckte einen
    echten Einbruch.

    `datenbasis_duenn` ist der Ehrlichkeitsteil: mit wenigen Tagen Historie ist
    ein Hoechststand kein Hoechststand. Wer den Alert liest, soll sehen, worauf
    er beruht - eine Notbremse, die am dritten Tag ausloest, sagt mehr ueber
    die Datenlage als ueber den Markt.
    """
    reihe = [
        (z["datum"], z["index_wert"], 0)
        for z in db.get_portfolio_wert_historie(conn)
        if z["index_wert"] is not None
    ]
    rueckschlag = groesster_rueckschlag(reihe)
    return {
        **rueckschlag,
        "schwelle_prozent": schwelle_prozent,
        "ausgeloest": rueckschlag["aktuell_prozent"] >= schwelle_prozent,
        "tage_historie": len(reihe),
        "datenbasis_duenn": len(reihe) < 30,
    }


META_Z3_EPISODE = "z3_episode"


def z3_episode(reihe: list[tuple[str, float, int]], ab: str | None = None) -> dict:
    """Die LAUFENDE Episode ab dem juengsten Hoechststand (E-210, 30.11.2026): wann war er, wie weit liegt der
    Index heute darunter, wie tief ging es seitdem - und mit ``ab`` zusaetzlich, wie tief es seit diesem Tag ging
    (``tief_ab_prozent``, gemessen gegen dasselbe Hoch). Ein neues Hoch beendet die Episode."""
    if not reihe:
        return {"hoch_am": None, "aktuell_prozent": 0.0, "tief_prozent": 0.0, "tief_am": None,
                "tief_ab_prozent": 0.0, "tief_ab_am": None, "letzter_tag": None}
    hoch, hoch_am = reihe[0][1], reihe[0][0]
    tief, tief_am = 0.0, reihe[0][0]
    tief_ab, tief_ab_am = 0.0, None
    for tag, wert, _ in reihe:
        if wert > hoch:
            hoch, hoch_am, tief, tief_am, tief_ab, tief_ab_am = wert, tag, 0.0, tag, 0.0, None
        r = (hoch - wert) / hoch * 100 if hoch > 0 else 0.0
        if r > tief:
            tief, tief_am = r, tag
        if ab is not None and tag >= ab and r > tief_ab:
            tief_ab, tief_ab_am = r, tag
    letzter = reihe[-1][1]
    return {"hoch_am": hoch_am, "aktuell_prozent": (hoch - letzter) / hoch * 100 if hoch > 0 else 0.0,
            "tief_prozent": tief, "tief_am": tief_am, "tief_ab_prozent": tief_ab, "tief_ab_am": tief_ab_am,
            "letzter_tag": reihe[-1][0]}


def z3_meldungen(reihe: list[tuple[str, float, int]], schwelle_prozent: float,
                 zustand: dict | None) -> tuple[list[str], dict, dict]:
    """Z3-a (E-210, Nutzer 30.11.: *"Z3-a: nur Neues"*): eine Mail NUR bei neuer Information -

    - ``ausgeloest``: erste Ueberschreitung der Schwelle in einer Episode (Episode = vom Hoch bis zum naechsten Hoch);
    - ``neues_tief``: der Rueckschlag seit dem Hoch wird groesser als der zuletzt gemeldete;
    - ``erneut``: nach einer Erholung UNTER die Schwelle wieder darueber (Gegenpruefung 30.11.: sonst bliebe ein
      zweiter Einbruch, der das alte Tief nicht erreicht, bis zum naechsten Hoch still). Die Erholung selbst wird
      still vermerkt; neue Tiefs zaehlen danach ab dem Wiedereintritt;
    - ``beendet``: neuer Hoechststand des Index (nur ein SPAETERES Hoch - eine Neuberechnung alter Tage, die ein
      frueheres Hoch hervorbringt, beendet nichts).

    Kein neuer Parameter. RG-6 bleibt unberuehrt: Schwelle und Alarm bleiben, nichts wird abgeschaltet - es entfaellt
    nur die Wiederholung derselben Aussage. -> (Arten in Reihenfolge, neuer Zustand, Episode)."""
    z = dict(zustand or {})
    ep = z3_episode(reihe, z.get("scharf_am") if z.get("aktiv") else None)
    arten: list[str] = []
    if z.get("aktiv") and ep["hoch_am"] is not None and z.get("hoch_am") is not None and ep["hoch_am"] > z["hoch_am"]:
        arten.append("beendet")
        z = {"aktiv": False, "hoch_am": ep["hoch_am"]}
        ep = z3_episode(reihe)
    if not z.get("aktiv"):
        if ep["aktuell_prozent"] >= schwelle_prozent:
            arten.append("ausgeloest")
            z = {"aktiv": True, "erholt": False, "hoch_am": ep["hoch_am"], "scharf_am": None,
                 "gemeldet_tief_prozent": ep["tief_prozent"], "gemeldet_tief_am": ep["tief_am"]}
        return arten, z, ep
    if z.get("erholt"):
        if ep["aktuell_prozent"] >= schwelle_prozent:
            arten.append("erneut")
            z.update({"erholt": False, "scharf_am": ep["letzter_tag"], "vorher_tief_prozent": z.get("gemeldet_tief_prozent"),
                      "vorher_tief_am": z.get("gemeldet_tief_am"), "gemeldet_tief_prozent": ep["aktuell_prozent"],
                      "gemeldet_tief_am": ep["letzter_tag"]})
        return arten, z, ep
    tief = ep["tief_ab_prozent"] if z.get("scharf_am") else ep["tief_prozent"]
    tief_am = ep["tief_ab_am"] if z.get("scharf_am") else ep["tief_am"]
    if tief > float(z.get("gemeldet_tief_prozent") or 0.0) + 1e-9:
        arten.append("neues_tief")
        z.update({"vorher_tief_prozent": z.get("gemeldet_tief_prozent"), "vorher_tief_am": z.get("gemeldet_tief_am"),
                  "gemeldet_tief_prozent": tief, "gemeldet_tief_am": tief_am})
    if ep["aktuell_prozent"] < schwelle_prozent:
        z["erholt"] = True                                   # still - Stand steht taeglich auf der Statusseite
    return arten, z, ep


def schreibe_rekonstruktion(
    conn: sqlite3.Connection, ergebnis: RekonstruktionsErgebnis
) -> int:
    """Tageswerte persistieren. Ein Commit am Ende statt einem je Tag."""
    for datum, wert, gesamt, ohne_kurs in ergebnis.tageswerte:
        db.upsert_portfolio_wert(
            conn,
            datum,
            wert,
            cash_eur=0.0,  # historisch nicht rekonstruierbar, siehe Modul-Docstring
            symbole_gesamt=gesamt,
            symbole_ohne_kurs=ohne_kurs,
            quelle=QUELLE_REKONSTRUIERT,
            commit=False,
        )
    conn.commit()
    return len(ergebnis.tageswerte)

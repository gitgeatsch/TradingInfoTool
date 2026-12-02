"""Schalter je automatischem Abruf einer fremden Datenquelle (R-R15 Regel 5, E-204, 29.11.2026).

Nutzer 29.11.2026: *"Ja, alle fünf aus"* - auf die Vorlage Voranalyse §24.11: die fuenf Yahoo-/FINRA-Abrufe ohne laufenden
fachlichen Leser (ETF-Stueckzahl, Fundamentaldaten, FINRA-Leerverkauf, S&P-500-Historie, Screener-Automatik) bekommen je
einen eigenen Schalter und stehen AUS; die Kursabrufe der Wertpapiere (G22 Weg 3) bekommen einen Schalter, der vorerst AN steht.
Nutzer 29.11.2026: *"Weg 1 abschalten"* (Voranalyse §24.12, E-205) - die Zinskurve ^TNX/^IRX ohne laufenden Leser ist der siebte
Schalter, AUS; dieselben Groessen holt `agent/makro_lage` von FRED.
Nutzer 30.11.2026: *"Ja, K4 bauen"* (E-207 K4) - die Momentkurse der Wertpapiere (``refresh_securities_prices``, 15 min) bekommen
einen eigenen achten Schalter ``yahoo_momentkurse``, AUS: seit E-207 liefert Bitpanda die Momentkurse aller Klassen (NB 30.11.:
64/64), und der Yahoo-Rueckfall lief ohnehin nie (Takt 5 s nach dem Kursjob). ``yahoo_wertpapierkurse`` bleibt AN und deckt nur
noch die Kerzen und das Nachladen fuer den Portfoliowert (G22 Weg 3).
Nutzer 30.11.2026: *"W3-a: eigene Kerzen"* (E-211, Voranalyse §24.14) - ``yahoo_wertpapierkurse`` AUS: die Tageskerzen der
Wertpapiere entstehen aus den eigenen Bitpanda-Kursen (``agent/bitpanda_tageskerzen.py``). Damit holt der Betrieb nichts mehr von
Yahoo; SPY, Futures, Hedge-Indizes, Kurslueckenrueckfall und Kursangaben-Pruefung entfallen mit.
Nutzer 01.12.2026: *"P-b sofort"* (E-212, Voranalyse §24.15) - ``coingecko_umlauf_verlauf`` AUS: der freie Umlauf von CoinGecko
wird nur noch als Tageswert gehalten (24-h-Zwischenspeicher, CoinGecko § 6.1); B4 nimmt den Umlauf des Stichtags auch fuer die
Vormonate (gemessen 0,2 % anderes Fuenftel); der Erstabruf der Zusatz-Coins (365 T) und die Verwaesserung (90 T) entfallen, die
NB-Reihe wird gekuerzt (``agent/umlauf_cache.py``).
Nutzer 02.12.2026: *"B1 Abschalten"* (E-214, Voranalyse §24.16) - ``coingecko_kurshistorie`` AUS: die CoinGecko-Tageshistorie
(``market_chart`` -> ``price_history``) wird nicht mehr geholt und am Betriebsgeraet geleert (CoinGecko § 6.2); Portfoliowert/Z-3
nahmen sie nur als Lueckenfueller (gemessen: kein Bestand betroffen), der GUI-Chart der Krypto-Werte bleibt leer.

WARUM EINE EIGENE DATEI UND NICHT config.yaml: ``config.load_config()`` liest einmal je Prozess und haelt den Stand bis zum
Neustart. Am Notebook gibt es keinen automatischen Neustart - ein Schalter in config.yaml wirkte erst nach dem naechsten
Handgriff. ``Basisinfos/quellen_schalter.yaml`` wird JE AUFRUF gelesen (wie ``regel0_betrieb.yaml`` fuer E-203).

VORGABE BEI FEHLENDER DATEI ODER DEFEKTEM INHALT: ROT-Quellen AUS (sonst liefe ein verbotener Abruf still wieder an),
Yahoo-Kerzen der Wertpapiere AUS (seit E-211; Ersatz eigene Bitpanda-Tageskerzen - vorher AN, sonst stuende der Portfoliowert
still), Yahoo-Momentkurse AUS (Ersatz Bitpanda, E-207 K4), CoinGecko-Umlaufverlauf AUS (E-212), CoinGecko-Kurshistorie AUS (E-214). Ein unbekannter Name ist ein Programmierfehler -> KeyError.
"""
from __future__ import annotations

import logging
import os

logger = logging.getLogger(__name__)

# E-212 (01.12.2026): NUR fuer die Suite - ein Pruefstand in einem EIGENEN Prozess (p22*_pruefstand.py) bekommt so die Wegwerf-
# Schalterdatei der aufrufenden Pruefung. Im Betrieb ist sie nie gesetzt - ist sie es doch, steht beim Import eine WARNUNG im Log.
PRUEF_UMGEBUNG = "TIT_PRUEF_QUELLEN_SCHALTER"
PFAD = os.environ.get(PRUEF_UMGEBUNG) or os.path.join(os.path.dirname(os.path.abspath(__file__)), "Basisinfos", "quellen_schalter.yaml")
if os.environ.get(PRUEF_UMGEBUNG):
    logger.warning("Quellen-Schalter: Pruefpfad aus %s aktiv (%s) - im Betrieb darf das nie stehen", PRUEF_UMGEBUNG, PFAD)

# Name -> (Vorgabe, Abruf). Die Vorgabe gilt nur, wenn die Datei fehlt oder den Schluessel nicht traegt.
VORGABE: dict[str, tuple[bool, str]] = {
    "yahoo_etf_bestand": (False, "externe_reihen: sharesOutstanding GLD/SLV/UNG"),
    "yahoo_fundamentaldaten": (False, "externe_reihen: Gewinn-/Umsatzwachstum der Aktien"),
    "finra_leerverkauf": (False, "externe_reihen: FINRA Days to Cover der Aktien"),
    "yahoo_spx_historie": (False, "makro_analog: ^GSPC-Vollhistorie"),
    "yahoo_screener_automatik": (False, "GUI-Screener: automatischer Scan"),
    "yahoo_zinskurve": (False, "lagebild_reihen: ^TNX/^IRX -> macro_snapshot; live get_zinskurve (E-205)"),
    "yahoo_wertpapierkurse": (False, "Kerzen der Wertpapiere bei Yahoo - aus heisst: eigene Bitpanda-Tageskerzen (E-211 W3-a)"),
    "yahoo_momentkurse": (False, "refresh_securities_prices: Momentkurse der Wertpapiere - Ersatz Bitpanda (E-207 K4)"),
    "coingecko_umlauf_verlauf": (False, "externe_reihen: Umlauf-VERLAUF von CoinGecko (Zusatz-Coins 365 T, Verwaesserung 90 T) - "
                                        "aus heisst: nur Tageswert, NB-Reihe gekuerzt (E-212 P-b)"),
    "coingecko_kurshistorie": (False, "refresh_history / Erstbefuellung: CoinGecko-Tageshistorie (market_chart -> price_history) - "
                                      "aus heisst: kein Abruf, Tabelle am Betriebsgeraet geleert (E-214 B1)"),
}


class QuelleAus(RuntimeError):
    """Der Abruf ist per Schalter aus - "nicht nachgesehen", nicht "nichts da".

    Bewusst eine AUSNAHME und keine leere Liste: eine leere Antwort hiesse beim Anbieter "das Symbol hat nichts" (FINRA) - eine
    Aussage, die niemand geprueft hat. Alle Aufrufer fangen Abruffehler bereits ab (Stand 29.11., Gegenpruefung)."""


def sichere(name: str, pfad: str | None = None) -> None:
    """Wirft ``QuelleAus``, wenn der Abruf ``name`` aus ist - fuer die Abruffunktion SELBST (api/...), damit auch ein Nebenweg,
    der den Job umgeht, den Schalter nicht umgehen kann."""
    if not aktiv(name, pfad):
        raise QuelleAus("Quelle aus (quellen_schalter %s, R-R15)" % name)


def lade(pfad: str | None = None) -> dict:
    """Der Dateiinhalt als dict - leer, wenn die Datei fehlt oder nicht lesbar ist (dann gilt VORGABE)."""
    pfad = pfad or PFAD
    try:
        import yaml

        with open(pfad, encoding="utf-8") as f:
            inhalt = yaml.safe_load(f) or {}
        if not isinstance(inhalt, dict):
            logger.warning("Quellen-Schalter: %s ist keine Zuordnung (%s) - es gilt die Vorgabe.", pfad, type(inhalt).__name__)
            return {}
        return inhalt
    except FileNotFoundError:
        logger.warning("Quellen-Schalter: %s fehlt - es gilt die Vorgabe (ROT-Quellen aus).", pfad)
        return {}
    except Exception as exc:                                   # noqa: BLE001
        logger.warning("Quellen-Schalter: %s nicht lesbar (%s) - es gilt die Vorgabe.", pfad, exc)
        return {}


def aktiv(name: str, pfad: str | None = None) -> bool:
    """Darf der Abruf ``name`` jetzt laufen? Je Aufruf frisch gelesen.

    Nur ein YAML-Wahrheitswert zaehlt (``true``/``false``; PyYAML liest auch ``on/off/yes/no`` als solchen); jeder andere Wert
    (Zahl, Text, Tippfehler) faellt auf die Vorgabe - "Wert 0 ist kein Aus" (R-R15 Regel 5) gilt auch umgekehrt: ein unklarer
    Wert schaltet nichts EIN. Was in der Datei nicht stimmt, sagt ``maengel()``."""
    vorgabe = VORGABE[name][0]
    wert = lade(pfad).get(name, vorgabe)
    return wert if isinstance(wert, bool) else vorgabe


def maengel(pfad: str | None = None) -> list[str]:
    """Was an der Datei nicht stimmt - leer heisst: jeder Schalter steht ausdruecklich als Wahrheitswert darin.

    Fuer Statusseite und Suite: ohne das zeigte eine fehlende oder kaputte Datei dasselbe Bild wie die gueltige (die Vorgabe),
    und ein vertippter Schluessel (``finra_leerverkaeufe``) bliebe still wirkungslos (Gegenpruefung 29.11.)."""
    pfad = pfad or PFAD
    if os.environ.get(PRUEF_UMGEBUNG) and pfad == os.environ.get(PRUEF_UMGEBUNG):    # E-212 (Gegenpruefung 01.12.): sichtbar machen
        return ["Pruefpfad %s aktiv (%s) - nicht die Betriebsdatei" % (PRUEF_UMGEBUNG, pfad)]
    if not os.path.exists(pfad):
        return ["Datei fehlt"]
    inhalt = lade(pfad)
    aus = []
    if not inhalt:
        aus.append("Datei leer, unlesbar oder keine Zuordnung")
    # str(): YAML macht aus `on:` den Schluessel True, aus `2026:` eine Zahl - gemischt sortiert waere ein TypeError
    aus += ["unbekannter Schluessel %s" % k for k in sorted(str(k) for k in set(inhalt) - set(VORGABE))]
    aus += ["%s fehlt oder ist kein Wahrheitswert" % k for k in VORGABE if not isinstance(inhalt.get(k), bool)]
    return aus


def stand(pfad: str | None = None) -> dict[str, bool]:
    """Alle Schalter mit ihrem wirksamen Wert - fuer Statusseite, Datenfrische und Suite."""
    inhalt = lade(pfad)
    aus = {}
    for name, (vorgabe, _) in VORGABE.items():
        w = inhalt.get(name, vorgabe)
        aus[name] = w if isinstance(w, bool) else vorgabe
    return aus

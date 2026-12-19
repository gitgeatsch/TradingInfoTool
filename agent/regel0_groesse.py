"""Positionsgroesse der REGEL0 im Betrieb (Schritt 7, E-44) - reine Rechnung, keine Datenbank, kein Netz.

Startwerte stehen in ``Basisinfos/regel0_betrieb.yaml`` und sind dort jederzeit aenderbar (Nutzer 02.10.2026:
*"so bauen, dass dies einfach und flexibel angepasst werden kann"*). Die Hebelstufe kommt aus der REGEL0 und wird hier nicht veraendert.

    Einsatz      = Positionswert / Hebelstufe, begrenzt auf [einsatz_min_eur, einsatz_max_eur]
    Positionswert = Einsatz x Hebelstufe (nach der Begrenzung)
    Verlust max  = Einsatz (Liquidation) - Gebuehren sind nicht Teil der Bewertung (Regel 2), nur Information
    Richtwert    = Anzahl gleichzeitig offener REGEL0-Trades; erreicht -> Vermerk, Sperre nur wenn sperre_ab_richtwert
"""
from __future__ import annotations

import os
from dataclasses import dataclass

HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATEI = os.path.join(HIER, "Basisinfos", "regel0_betrieb.yaml")

# Rueckfall, falls die Datei fehlt - dieselben Startwerte wie in der Datei (E-44)
VORGABE = dict(positionswert_eur=1500.0, einsatz_min_eur=300.0, einsatz_max_eur=800.0,
               richtwert_gleichzeitig=4, sperre_ab_richtwert=False,
               # S7-4 (E-46, 03.10.2026): die REGEL0 ersetzt den Hebel - der alte Hebelvorschlag der Rollen-Kette ist aus (F1)
               alter_hebelweg_aus=True,
               # D4: bis zu diesem Tag (einschliesslich) tragen die REGEL0-Mails den Vermerk TESTWOCHE (E-43)
               testwoche_bis="2026-10-10",
               # S-2 (E-57, 04.10.2026): die Testwoche endet NUR mit der Freigabe des Nutzers - nicht still mit dem Datum
               testwoche_freigegeben=False,
               # R-4 (E-51, 03.10.2026): die Rollen-Kette (Spot) anhalten, ohne den alten Weg freizugeben - Vorgabe: sie laeuft
               spot_kette_angehalten=False,
               # E-328 (19.12.2026, Nutzer: *"Hebelmails mit Regel0 koennen vorerst beendet werden"*): neue EINSTIEGSmails an/aus.
               # Rechnung, Ablage, Korrektur und Erinnerung zu bereits gemailten Signalen sowie H15 laufen weiter. Vorgabe AUS
               regel0_mail_aktiv=False,
               # O29 (E-83/E-84, 08.10.2026): Binance-Ankuendigung als Fakt in der Signalmail + Vorwaertsprotokoll - Vorgabe AUS
               ankuendigung_aktiv=False,
               # H15 (09.10.2026, Nutzer: *"Ja H15 zuerst, Warnung bei 15 % Abstand"*): Fuehrung ECHTER Hebelpositionen im
               # Abgleich-Lauf (unabhaengig von der Rollen-Kette) und die Warnschwelle Abstand Kurs -> geschaetzte Liquidation
               hebelfuehrung_aktiv=True,
               liquidations_warnung_abstand=0.15,
               # O42/P10 (11.10.2026, Nutzer: *"pausieren, aber nicht vergessen"*): Thesen-Abgleich und -Synthese der alten
               # Kette (Multi-Asset) ruhen. Wieder einschalten mit O39, vorher die Kandidaten pruefen. ⚠️ Vorgabe seit W-3 S-2 Frage 2
               # (E-166, 03.11.2026) PAUSIERT wie in der Datei: fehlt die Datei oder der Schluessel, laufen sie nicht still wieder an
               thesen_pausiert=True,
               # P14 Spot B1 (11.10.2026): Mitnahme x3 - MAIL nur mit Schalter (das Protokoll laeuft immer); mit ihm geht die alte
               # Stop-Nachzieh-Mail fuer Spot aus (A6). Vorgabe AUS: eingeschaltet nach der Pruefung mit Nutzer-Ja (Muster O29)
               spot_mitnahme_aktiv=False,
               # P16 Spot B3 (12.10.2026): Upbit-Listing eines L-Bestands -> Verkaufsmail; das Protokoll laeuft immer, die MAIL nur mit
               # Schalter. Vorgabe AUS: eingeschaltet nach K-UB-1 mit Nutzer-Ja (Muster O29/B1)
               spot_upbit_aktiv=False,
               # P18 Spot B4 (13.10.2026): Abbau-Reihenfolge (unteres Fuenftel des Watchlist-Werts) - das Protokoll laeuft immer, die
               # MAIL (Erstliste, danach nur Neue) nur mit Schalter. Vorgabe AUS: eingeschaltet nach K-SP-3 mit Nutzer-Ja (Muster B1/B3)
               spot_abbau_aktiv=False,
               # P19 Spot C1 (17.10.2026): Season-Ampel - die Anzeige (Statusseite, Reiter, Zeile in B1/B3/B4) laeuft immer, die MAIL beim
               # Wechsel der geltenden Stufe nur mit Schalter. Vorgabe AUS (sicher); EINGESCHALTET in regel0_betrieb.yaml seit E-124 (18.10.2026)
               season_ampel_aktiv=False,
               # G19 B2/B4 (E-171, 07.11.2026): Fakt-Sammler der Asset-Karte - Job asset_lage (taeglich 07:45 + stuendlich :35 UTC),
               # schreibt NUR data/asset_lage.db (Protokoll, keine Mail, keine Anzeige). Vorgabe AUS: eingeschaltet nach K-AL-1 mit Nutzer-Ja
               asset_lage_aktiv=False)


def lade(pfad: str | None = None) -> dict:
    """Werte aus regel0_betrieb.yaml; fehlende Schluessel aus VORGABE. Unbekannte Schluessel brechen ab (Tippfehler sichtbar)."""
    pfad = pfad or DATEI
    werte = dict(VORGABE)
    if os.path.exists(pfad):
        import yaml
        roh = yaml.safe_load(open(pfad, encoding="utf-8")) or {}
        fremd = set(roh) - set(VORGABE)
        if fremd:
            raise ValueError("regel0_betrieb.yaml: unbekannte Schluessel %s" % sorted(fremd))
        werte.update(roh)
    if not (0 < werte["einsatz_min_eur"] <= werte["einsatz_max_eur"]):
        raise ValueError("regel0_betrieb.yaml: einsatz_min_eur muss > 0 und <= einsatz_max_eur sein")
    if werte["positionswert_eur"] <= 0 or int(werte["richtwert_gleichzeitig"]) < 1:
        raise ValueError("regel0_betrieb.yaml: positionswert_eur > 0 und richtwert_gleichzeitig >= 1")
    if not isinstance(werte["alter_hebelweg_aus"], bool):
        raise ValueError("regel0_betrieb.yaml: alter_hebelweg_aus muss true oder false sein")
    if not isinstance(werte["testwoche_freigegeben"], bool):
        raise ValueError("regel0_betrieb.yaml: testwoche_freigegeben muss true oder false sein")
    if not isinstance(werte["ankuendigung_aktiv"], bool):
        raise ValueError("regel0_betrieb.yaml: ankuendigung_aktiv muss true oder false sein")
    if not isinstance(werte["hebelfuehrung_aktiv"], bool):
        raise ValueError("regel0_betrieb.yaml: hebelfuehrung_aktiv muss true oder false sein")
    if not isinstance(werte["thesen_pausiert"], bool):
        raise ValueError("regel0_betrieb.yaml: thesen_pausiert muss true oder false sein")
    if not isinstance(werte["spot_mitnahme_aktiv"], bool):
        raise ValueError("regel0_betrieb.yaml: spot_mitnahme_aktiv muss true oder false sein")
    if not isinstance(werte["spot_upbit_aktiv"], bool):
        raise ValueError("regel0_betrieb.yaml: spot_upbit_aktiv muss true oder false sein")
    if not isinstance(werte["spot_abbau_aktiv"], bool):
        raise ValueError("regel0_betrieb.yaml: spot_abbau_aktiv muss true oder false sein")
    if not isinstance(werte["season_ampel_aktiv"], bool):
        raise ValueError("regel0_betrieb.yaml: season_ampel_aktiv muss true oder false sein")
    if not isinstance(werte["asset_lage_aktiv"], bool):
        raise ValueError("regel0_betrieb.yaml: asset_lage_aktiv muss true oder false sein")
    if not isinstance(werte["regel0_mail_aktiv"], bool):
        raise ValueError("regel0_betrieb.yaml: regel0_mail_aktiv muss true oder false sein")
    if not (0 < float(werte["liquidations_warnung_abstand"]) < 1):
        raise ValueError("regel0_betrieb.yaml: liquidations_warnung_abstand als Anteil zwischen 0 und 1 (z. B. 0.15)")
    werte["liquidations_warnung_abstand"] = float(werte["liquidations_warnung_abstand"])
    werte["testwoche_bis"] = str(werte["testwoche_bis"] or "")
    if werte["testwoche_bis"] and len(werte["testwoche_bis"]) != 10:
        raise ValueError("regel0_betrieb.yaml: testwoche_bis als JJJJ-MM-TT oder leer")
    return werte


def thesen_pausiert(werte: dict | None = None) -> bool:
    """Ruhen Thesen-Abgleich und -Synthese (O42/P10)? - im Zweifel (Datei unlesbar) JA.

    ⚠️ W-3 S-2 Frage 2 (03.11.2026, E-166, Nutzer: *"Frage 2 ja"*): bis heute hiess es hier "im Zweifel NEIN", damit ein Halt nicht
    unsichtbar ist. Das war dieselbe Luecke wie W-3 §2: ein Dateifehler haette die ruhende Synthese wieder angeschaltet - taeglich ein
    Gemini-Aufruf, Thesen-Abgleich, Mail "schneller Wechsel". Sichtbar bleibt der Halt trotzdem: beide Jobs schreiben ihn je Lauf ins
    Log, die Statusseite zeigt den Schalter. Auch die VORGABE (Datei oder Schluessel fehlt) ist seither pausiert. Die Thesen sind
    PAUSIERT, nicht stillgelegt - wieder an: false in der yaml."""
    try:
        return bool((werte if werte is not None else lade())["thesen_pausiert"])
    except Exception:                                          # noqa: BLE001
        return True


def spot_abbau_aktiv(werte: dict | None = None) -> bool:
    """Spot B4 Abbau-Mail an? (P18) - im Zweifel (Datei unlesbar) NEIN: dann laeuft nur das Protokoll."""
    try:
        return bool((werte if werte is not None else lade())["spot_abbau_aktiv"])
    except Exception:                                          # noqa: BLE001
        return False


def season_ampel_aktiv(werte: dict | None = None) -> bool:
    """Spot C1 Season-Ampel-Mail an? (P19) - im Zweifel (Datei unlesbar) NEIN: dann laeuft nur die Anzeige."""
    try:
        return bool((werte if werte is not None else lade())["season_ampel_aktiv"])
    except Exception:                                          # noqa: BLE001
        return False


def asset_lage_aktiv(werte: dict | None = None) -> bool:
    """G19 B4 Job asset_lage an? (E-171) - im Zweifel (Datei unlesbar) NEIN."""
    try:
        return bool((werte if werte is not None else lade())["asset_lage_aktiv"])
    except Exception:                                          # noqa: BLE001
        return False


def spot_upbit_aktiv(werte: dict | None = None) -> bool:
    """Spot B3 Upbit-Verkaufsmail an? (P16) - im Zweifel (Datei unlesbar) NEIN: dann laeuft nur das Protokoll."""
    try:
        return bool((werte if werte is not None else lade())["spot_upbit_aktiv"])
    except Exception:                                          # noqa: BLE001
        return False


def spot_mitnahme_aktiv(werte: dict | None = None) -> bool:
    """Spot B1 Mitnahme-Mail an? (P14) - im Zweifel (Datei unlesbar) NEIN: dann bleibt alles wie vor B1 (keine Mitnahme-Mail,
    die alte Stop-Nachzieh-Mail laeuft weiter)."""
    try:
        return bool((werte if werte is not None else lade())["spot_mitnahme_aktiv"])
    except Exception:                                          # noqa: BLE001
        return False


def spot_kette_angehalten(werte: dict | None = None) -> bool:
    """Ist die Rollen-Kette (Spot, alle Gruppen) angehalten? (R-4, E-51) - im Zweifel (Datei unlesbar) NEIN: ein stiller
    Halt der Produktion waere der schlimmere Fehler. Der alte Weg bleibt in beiden Faellen aus (`aktiv_fuer` unberuehrt)."""
    try:
        return bool((werte if werte is not None else lade())["spot_kette_angehalten"])
    except Exception:                                          # noqa: BLE001
        return False


def alter_hebelweg_aus(werte: dict | None = None) -> bool:
    """Ist der alte Hebelvorschlag der Rollen-Kette abgeschaltet? (F1/E-46) - im Zweifel (Datei unlesbar) JA, damit kein
    Parallelbetrieb entsteht."""
    try:
        return bool((werte if werte is not None else lade())["alter_hebelweg_aus"])
    except Exception:                                          # noqa: BLE001
        return True


@dataclass(frozen=True)
class Groesse:
    hebelstufe: int
    einsatz_eur: float
    positionswert_eur: float
    verlust_max_eur: float
    offen_vorher: int
    richtwert_erreicht: bool
    gesperrt: bool
    vermerk: str


def rechne(hebelstufe: int, offen_vorher: int, werte: dict | None = None) -> Groesse:
    """Einsatz und Vermerk fuer einen neuen REGEL0-Trade. ``offen_vorher`` = schon offene REGEL0-Trades."""
    w = werte if werte is not None else lade()
    if hebelstufe not in (2, 3, 5):
        raise ValueError("Hebelstufe der REGEL0 ist 2, 3 oder 5, nicht %r" % (hebelstufe,))
    einsatz = min(max(w["positionswert_eur"] / hebelstufe, w["einsatz_min_eur"]), w["einsatz_max_eur"])
    erreicht = offen_vorher >= int(w["richtwert_gleichzeitig"])
    gesperrt = erreicht and bool(w["sperre_ab_richtwert"])
    if gesperrt:
        vermerk = "GESPERRT: bereits %d REGEL0-Trades offen (Richtwert %d, Sperre an)" % (offen_vorher, w["richtwert_gleichzeitig"])
    elif erreicht:
        vermerk = "Richtwert erreicht: bereits %d REGEL0-Trades offen (Richtwert %d) - du entscheidest" % (offen_vorher, w["richtwert_gleichzeitig"])
    else:
        vermerk = ""
    return Groesse(hebelstufe, round(einsatz, 2), round(einsatz * hebelstufe, 2), round(einsatz, 2), offen_vorher, erreicht, gesperrt, vermerk)

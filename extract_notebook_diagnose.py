# -*- coding: utf-8 -*-
"""Diagnoseskript (2026-07-17, erweitert 2026-07-18): breiter Gesundheits-/
Optimierungs-Export seit dem heutigen Notebook-Neustart + Sync, PLUS
Einzelfall-Tiefenanalyse fuer ein Symbol (Standard: LINK, siehe
Hebelverhalten-Diskussion).

Ziel laut Nutzer: primaer Bugs/Fehler identifizieren, sekundaer Ansatzpunkte
fuer LLM-Budget/Parameter-Optimierung und praezisere Empfehlungen liefern -
deshalb rohe, aber vollstaendige Daten statt vorgefertigter Schlussfolgerungen,
die Bewertung passiert danach gemeinsam.

Nachtrag (2026-07-18, Nutzer-Wunsch "besser zu viel als zu wenig"):
konsolidiert jetzt auch, was zuvor ein getrenntes, nie ins Repo
zurueckgesyncstes Notebook-Skript (00_Metadaten.json bis
05_Complete_Log_Export.txt) separat abgedeckt hatte - EIN versioniertes
Skript statt zwei driftender Kopien. Neu: zeitlich begrenzter Log-Auszug
(inkl. rotierter .1/.2/.3-Dateien), daraus geparste Job-Fehlschlag-Historie
(api_health_status haelt nur den JEWEILS LETZTEN Zustand je Quelle, keine
Historie) und Groq-Tageserschoepfungs-Ereignisse, sowie ein regelbasierter
Auffaelligkeiten-Filter (KEIN Ersatz fuer die eigentliche inhaltliche
Bewertung, nur ein Vorfilter fuer offensichtliche strukturelle Widersprueche).
facts_json/*_raw_response bleiben weiterhin bewusst ausgeschlossen (siehe
Spaltenauswahl unten) - fuer einen einzelnen Kandidaten im Detail ist der
neue Doppelklick-Dialog in der App selbst (2026-07-18) der bessere Weg.

Nachtrag (2026-07-20, Nutzer-Wunsch "auf neue Features pruefen, damit wir
nichts vergessen"): seit dem letzten Update dieses Skripts (2026-07-18,
Commit 9bc950a) kamen mehrere Features hinzu, die hier bisher unsichtbar
waren - nachgezogen:
- `risikofaktoren_json` (3-Abschnitte-Neustrukturierung, 2026-07-19) fehlte
  komplett in der Spaltenauswahl fuer signals/hebel_signals.
- `halte_kriterium_ziel_preis_usd/eur`+`ziel_datum` fehlten (nur
  bedingung_text/reasoning/bucket waren erfasst - das eigentliche Ziel
  selbst nicht).
- `outcome_entschieden_am`/`outcome_datenquelle` fehlten (nur status/
  geprueft_am/realisiertes_crv waren erfasst).
- Spot-spezifische Felder `tranchen_json` (AZ-4), `cash_reserve_ziel_*`
  (RM-4) und `umgesetzt*` (hat der Nutzer die Empfehlung tatsaechlich
  ausgefuehrt?) fehlten komplett.
- Drei neue Tabellen waren gar nicht exportiert: `thesen` (Schwerpunkte-
  Tab, Release 2, steuert these_abgleich-Bias), `oi_abdeckung_status`
  (2026-07-19, direkt relevant fuer den CANTON-Warnungs-Bugfix vom
  2026-07-20) und `asset_hebel_settings` (Hebel-Pruefung-Toggle je
  Symbol) - alle drei jetzt als eigene Payload-Sektionen ergaenzt.
- Warteschlangen-Status (`hebel_triggers`/`marktscan_candidates` nach
  `status` gruppiert) ergaenzt, um zu sehen, ob der "Info-Leichen"-
  Verfall-Fix (2026-07-19) die Kandidatenliste tatsaechlich begrenzt hat.
- `llm_calls_heute["cerebras"]` entfernt - `api/cerebras.py` wurde
  vollstaendig geloescht, der Zaehler war seither dauerhaft 0 und damit
  irrefuehrende Alt-Referenz.
- `db.init_db(conn)` wird jetzt zu Beginn aufgerufen (rein additive,
  idempotente Migrationen, identisch zum Verhalten bei jedem main.py-
  Start) - stellt sicher, dass alle oben genannten neuen Tabellen/Spalten
  tatsaechlich existieren, auch falls das Skript einmal gegen eine
  Datenbank laeuft, die seit einem der letzten Feature-Commits nicht mehr
  neu gestartet wurde.

Nachtrag (2026-07-21, Nutzer-Fund "Discovery 16:00 Uhr, Signal erst 19:30
Uhr"): neue Sektion `marktscan_discovery_llm_delta` - Delta in Minuten
zwischen `discovered_at` und `groq_generiert_am` je Kandidat plus Min/Max/
Median/Durchschnitt, um zu pruefen ob die beobachtete Luecke systematisch
(Budget-Allocator-Aufschub) oder ein Einzelfall war. Siehe Memory
project_delta_berechnung_llm_abfrage_timing.md.

Nachtrag (2026-07-21, Nutzer-Fund ETH LONG "Einstieg haette gestern
passieren muessen"): analoge neue Sektion `hebel_erstmalige_erkennung_delta`
- bei Hebel-Triggern (anders als Marktscan) legt jeder 15-Min-Screening-Tick
eine NEUE Zeile an, das per hebel_trigger_id verknuepfte Objekt ist deshalb
immer der neueste Tick und verschleiert eine laenger bestehende Kandidatur -
diese Sektion sucht stattdessen den fruehesten ist_kandidat=1-Zeitpunkt seit
dem vorherigen Signal fuer dasselbe Symbol/Richtung-Paar.

Nachtrag (2026-07-21, Nutzer-Vorgabe "umfangreich testen vor finaler
Umsetzung"): neue Sektion `rohdaten_fuer_backtest` - schlanker Export ALLER
ist_kandidat=1-/kaufkandidat-Zeilen (nicht nur der zuletzt gewaehlten) als
Grundlage fuer backtest_budget_allocator_sla.py, das den neuen SLA-Algorithmus
gegen die echte Historie nachspielt, bevor Produktivcode geaendert wird.

Nachtrag (2026-07-22, Nutzer-Frage "funktioniert das System auf Glueck?"):
neue Sektion `preishistorie_ueberholte_symbole` - Preishistorie (price_
history_ohlc) fuer alle Symbole, die mindestens ein Hebel- oder Spot-Signal
mit outcome_status='ueberholt_durch_neuere_analyse' haben. `hebel_signals`/
`spot_signals` weiter oben enthalten bereits alle Zonen-/Zeitstempel-Felder
dieser Signale - diese Sektion liefert zusaetzlich die seitherige echte
Kurshistorie, damit backtest_ueberholt_erkennung.py simulieren kann, ob ein
unter den geplanten neuen Gates (Mindestbeobachtung + Zonen-Reaffirmation,
siehe Plan-Datei) "gerettetes" Signal tatsaechlich Take-Profit/Stop-Loss
erreicht haette. Bewusst nur fuer betroffene Symbole (nicht die gesamte
price_history_ohlc-Tabelle) - haelt den Export schlank.

Nachtrag (2026-08-02, Maßnahme 3 der Dead-Loop-Synthese): neue Sektion
`preishistorie_signal_symbole`. Die Sektion von 2026-07-22 (oben) deckt nur
Symbole mit 'ueberholt'-Ausgang ab - beim Versuch, ADX/Choppiness rueckwirkend
ueber bereits aufgeloeste Signale nachzurechnen, fehlten dadurch 14 von 32
Hebel-Signal-Symbolen, darunter ausgerechnet die aktiven (SOL, NEAR, AVAX,
APT, RENDER, SEI, TAO ...). Die Daten lagen in der DB, nur nicht im Export -
eine reine Export-Luecke, keine Datenluecke. Die neue Sektion nimmt alle
Signal-Symbole mit, dafuer zeitlich begrenzt (ab aeltestem Signal minus 60
Tage Indikator-Vorlauf) statt voller Historie; sie ersetzt die aeltere
Sektion nicht, weil der Ueberholt-Backtest dort die volle Historie braucht.

Nachtrag (2026-07-24, NB-Analyse-Fund): `kontrathese_zu_position`/
`kontrathese_llm_richtung` (heutiges Kontrathese-Uebersetzung-Feature,
siehe HebelSignal-Docstring) fehlten in `_HEBEL_SIGNAL_SPALTEN` - die
Produktions-DB war korrekt befuellt, nur dieser Export sah die beiden
Spalten nicht (kein Live-Bug, reine Export-Luecke, analog den fruaeheren
Nachzieh-Eintraegen oben).

Nachtrag (2026-07-26, Nutzer-Frage "brauchen die heutigen Umsetzungen neues
Logging/DB-Extrakte?"): zwei Luecken geschlossen.
- `konfidenz_kalibrierung` (compute_konfidenz_kalibrierung(), siehe
  project_konfidenz_kalibrierungskurve.md) als fertige Aggregat-Sektion
  ergaenzt - analog provider_performance, erspart eine manuelle Nachrechnung
  aus den ohnehin schon exportierten confidence_pct/outcome_status-Spalten.
- `deribit_cross_check_verlauf` (neu, siehe _deribit_cross_check_verlauf()
  unten) - der rohe Deribit-DVOL/Skew-Wert wird NIRGENDS dauerhaft
  gespeichert (Live-Fetch pro Signal, siehe agent/krypto/optionsmarkt.py) und
  steckt nur transient in facts_json, das dieser Export sonst bewusst
  ausschliesst. Gezielter Parse NUR des optionsmarkt-Teilobjekts (nicht der
  gesamte Blob) - ohne diese Sektion waere spaeter nie rekonstruierbar, ob
  der Deribit-Cross-Check ueberhaupt etwas bewirkt hat (Deribit selbst hat
  keine historischen Options-Skew-Snapshots nach Verfall).

Nachtrag (2026-07-26, Z.ai-Gegenpruefungslogik, siehe
project_zai_gegenpruefungslogik.md): `zai_gegenpruefung_urteil`/
`zai_gegenpruefung_kurzbegruendung` zu `_HEBEL_SIGNAL_SPALTEN` ergaenzt
(echte persistente Spalten, anders als der transiente Deribit-Fakt) plus
neue Aggregat-Sektion `zai_gegenpruefung_verlauf` (siehe
_zai_gegenpruefung_verlauf() unten) fuer dieselbe Korrelations-Frage wie
beim Deribit-Cross-Check: haelt sich das Urteil ('konsistent'/
'widerspruch') mit dem tatsaechlichen Signal-Ausgang?

Nachtrag (2026-07-28, Abschnitt 6 Fakten-Entscheidungsmappe - Nutzer-Hinweis
"nicht vergessen das Analyse-Skript zu adaptieren"): drei neue Fakten seit dem
letzten Update dieses Skripts nachgezogen.
- `vix_wert`/`dollar_index_wert`/`dollar_index_trend` fehlten in
  `get_last_known_regime_status()` (agent/krypto/regime.py) selbst - beide
  laenger als Fakt in allen 6 Analyst-Prompts verdrahtet, aber nie in diesen
  kuratierten Status-Export aufgenommen (den GUI-Tab/Remote-Seite/dieses
  Skript alle gemeinsam nutzen). VIX war dabei ein ECHTER Alt-Fund (seit
  2026-07-18 verdrahtet, nie hier sichtbar), Dollar-Index ist der neue Fakt
  von heute - beide zusammen ergaenzt, um keine zweite Luecke zu hinterlassen.
- `squeeze_divergenz`/`funding_rate_perzentil` (heutige OI-Squeeze-Divergenz +
  Funding-Rate-Perzentil, Krypto Spot+Hebel) stecken wie beim Deribit-Cross-
  Check NUR transient in `facts_json` (unter `antizyklisch`) - neue Sektion
  `oi_fakten_verlauf` (siehe _oi_fakten_verlauf() unten), gezielter Parse nur
  dieser beiden Teilwerte aus BEIDEN Tabellen (signals + hebel_signals, da das
  Feature fuer Spot UND Hebel gebaut wurde), damit spaeter geprueft werden
  kann, ob die Label-Verteilung plausibel ist und das Perzentil ueberhaupt
  Werte liefert (haengt an einer Mindestpunktzahl, siehe MIN_FUNDING_
  PERZENTIL_PUNKTE in indicators/calculations.py - koennte am frisch
  deployten Notebook noch zu wenig Historie haben).

Nachtrag (2026-07-29, Export-Luecke bei der R-5.10-Analyse-Session gefunden,
siehe project_r510_konfidenz_veto_analyse_29_07.md): `compute_provider_
performance()`/`compute_veto_shadow_performance()`/`compute_gesamt_
signalqualitaet()`/`compute_konfidenz_kalibrierung()`/`compute_zai_richtung_
performance()`/`compute_zai_richtung_performance_schatten()`/`compute_
provider_sendezaehler()` wurden bisher OHNE das optionale `watchlist`-Argument
aufgerufen - dadurch landeten alle Spot-family-Signale (Krypto/Aktien/
Rohstoffe/ETF) in einem einzigen "spot"-Topf, waehrend die Live-App-Remote-
Seite (`remote/status.py`) dieselben Funktionen laengst MIT `watchlist`
aufruft und dadurch nach `asset.assetklasse` aufschluesselt (siehe
`SPOT_ASSETKLASSEN` in `remote/server.py`). Folge: bei einer Muster-Analyse
aus diesem Export war nicht unterscheidbar, ob ein Befund krypto-spezifisch
war oder auch Aktien/Rohstoffe/ETF betraf. Jetzt behoben - `watchlist =
config_module.get_watchlist()` wird einmalig geladen und an alle sieben
Aufrufe durchgereicht, identisch zum bereits etablierten Muster in
remote/status.py. Reiner Lesezugriff auf config.yaml, kein Schreibzugriff,
keine Verhaltensaenderung an der Produktions-App selbst.

Nachtrag (2026-07-30, Marktscan-Schwellen-Kalibrierung): neue Sektion
`rohdaten_fuer_backtest.marktscan_alle_kandidaten` - ALLE Einstufungen
(kein_treffer/watchlist_wuerdig/kaufkandidat), nicht nur kaufkandidat wie
`marktscan_kaufkandidaten` (dessen Filter/Spaltenauswahl bewusst unveraendert
blieb, da backtest_budget_allocator_sla.py exakt davon abhaengt). Grundlage
fuer eine Score-Schwellen-Kalibrierung (aktuell 70/50, VORLAEUFIG) gegen
Forward-Kursverlauf, den ein separates Desktop-seitiges Skript per
CoinGecko-Historie (get_market_chart) fuer eine gezielte Stichprobe nachtraegt
- unabhaengig vom Notebook-Kontingent, da eigene IP/Session.

Aufruf am Notebook: python extract_notebook_diagnose.py [SYMBOL] [LOG_STUNDEN]
  (SYMBOL optional, Default LINK, fuer den Tiefenanalyse-Teil;
   LOG_STUNDEN optional, Default 72, Zeitfenster fuer den Log-Auszug)
Schreibt nach K:/My Drive/Claude_Austauschordner/Notebook_Analysedaten/
"""
import dataclasses
import io
import json
import os
import sqlite3
import re
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

import config as config_module
import database.db as db
from agent.krypto.backward_tracking import (
    compute_crv_breakeven_baender,
    compute_gesamt_signalqualitaet,
    compute_konfidenz_kalibrierung,
    compute_provider_performance,
    compute_provider_sendezaehler,
    compute_selbst_halten_performance,
    compute_ausstiegs_empfehlungen,
    compute_richtungsverteilung,
    compute_systemguete,
    compute_selbst_halten_performance_nach_grund,
    compute_veto_shadow_performance,
    compute_veto_shadow_performance_nach_grund,
    compute_zai_richtung_performance,
    compute_zai_richtung_performance_schatten,
    lade_kursreihen,
    spot_symbole_je_tier,
)
from agent.krypto.regime import get_last_known_regime_status
from agent.portfolio_historie import pruefe_z3

# ⚠️ DIE ARGUMENTE GEHOEREN DEM AUFRUFER, NICHT DEM MODUL (22.08.2026).
# Bis hierher wurde `sys.argv` beim IMPORT gelesen. Wer dieses Modul aus
# einem anderen Skript importierte, bekam dessen Argumente vorgesetzt:
#
#     python pruefe_pakete.py --paket Dimension
#     -> ValueError: invalid literal for int(): 'Dimension'
#
# Gefunden, als die Suite zum ersten Mal `_kapitel93` gegen echte Daten
# aufrief. Ohne `--paket` lief sie durch, mit `--paket` brach sie ab - ein
# Pruefwerkzeug, das nur in einer seiner beiden Betriebsarten funktioniert.
#
# ⚠️ UND DER RUECKFALL DARF NICHT STILL SEIN. Argumente einfach zu ignorieren
# waere "fail-soft ist fail-silent": ein Tippfehler im eigenen Aufruf
# (`... 7z`) laege dann 72 Stunden zugrunde, ohne dass es jemand erfaehrt.
# Deshalb die Unterscheidung: laeuft DIESE Datei als Programm, ist ein
# unlesbares Argument ein Fehler. Wurde sie importiert, gehoeren die
# Argumente jemand anderem und werden ignoriert.
_EIGENER_AUFRUF = Path(sys.argv[0]).name == Path(__file__).name

# `--papierkorb-geleert` (17.09.2026): VOR den Positionsargumenten herausnehmen,
# sonst wuerde der Schalter als Symbol gelesen.
PAPIERKORB_GELEERT = _EIGENER_AUFRUF and "--papierkorb-geleert" in sys.argv
if PAPIERKORB_GELEERT:
    sys.argv = [a for a in sys.argv if a != "--papierkorb-geleert"]

# ⚠️⚠️ `--voll` - DER GRUND IST EIN BETRIEBSFEHLER, KEIN SPEICHERPLATZ
# (20.09.2026, Befund 2.484).
#
# Die Datei war zuletzt 295 MB gross und geht auf einen Drive-Ordner. Der
# Upload saettigt die Leitung des Notebooks, und die Abrufe der LAUFENDEN
# Anwendung laufen mit ihrem 15-Sekunden-Zeitlimit ins Leere: Terminmarkt
# 4 von 43 statt 39, Jobfehlschlaege plus 48. Am 20.09. am Geraet
# nachgewiesen - ein Pull OHNE Diagnose blieb ruhig.
#
# ⚠️ WIEDERVORLAGE, KEIN NEUER VORSCHLAG. Am 17.09. stand dasselbe schon
# einmal zur Entscheidung (2.455-drive-papierkorb, "Export verkleinern")
# und wurde NICHT gewuenscht - damals ging es um Speicherplatz, und eine
# Warnung genuegte. Der Grund ist jetzt ein anderer.
#
# ⚠️⚠️ WARUM SCHLANK DIE VORGABE IST UND NICHT UMGEKEHRT: was man
# anfordern muss, fordert man nicht an; was man abschalten muss, vergisst
# man. Die grossen Abschnitte braucht kein Mensch beim Nachsehen - sie
# braucht ein MESSSKRIPT, und das weiss, dass es sie braucht.
VOLL = _EIGENER_AUFRUF and "--voll" in sys.argv
if VOLL:
    sys.argv = [a for a in sys.argv if a != "--voll"]

GROSSE_ABSCHNITTE = ("rohdaten_fuer_backtest", "spot_signals",
                     "hebel_signals", "preishistorie_ueberholte_symbole",
                     "preishistorie_signal_symbole", "deep_dive")
"""Die sechs, die 94 %% der Datei ausmachen - gemessen am 20.09.2026:

    rohdaten_fuer_backtest            193,0 MB   65,4 %%
    spot_signals                       47,9 MB   16,2 %%
    preishistorie_ueberholte_symbole   17,4 MB    5,9 %%
    hebel_signals                      15,1 MB    5,1 %%
    deep_dive                           6,9 MB    2,3 %%
    preishistorie_signal_symbole        4,3 MB    1,4 %%
    ----------------------------------------------------
    alle 61 uebrigen zusammen            3,0 MB    1,0 %%

⚠️ SIE WERDEN NICHT GELOESCHT, SONDERN ERSETZT - durch einen Satz, der
sagt, wie man sie bekommt. Wer sie liest (`analyse_score_komponenten`,
`backtest_budget_allocator_sla`, `backtest_coingecko_marktscan_kosten`,
`messe_akkumulation_az4`, `backtest_llm1_historisch` und weitere), bekommt
damit einen HINWEIS statt eines `KeyError`."""

AUSGELASSEN = ("__ausgelassen__: dieser Abschnitt ist in der schlanken "
               "Diagnose nicht enthalten. Fuer die vollstaendige Fassung: "
               "python extract_notebook_diagnose.py --voll")


def lies(pfad=None, braucht=()) -> dict:
    """Die Diagnose lesen - und SAGEN, wenn ein Abschnitt fehlt.

    ⚠️ WOFUER (20.09.2026): seit die schlanke Fassung die Vorgabe ist,
    koennen die grossen Abschnitte fehlen. Ohne diesen Helfer scheitert ein
    Messskript mit `TypeError: string indices must be integers` - einer
    Meldung, die NICHT sagt, was zu tun ist. Mit ihm steht da, dass
    `--voll` fehlt.

    `braucht` nennt die Abschnitte, ohne die das Skript nicht arbeiten
    kann. Fehlt einer, bricht es mit einer lesbaren Meldung ab statt
    mitten in der Rechnung.

    ⚠️ DIE MESSSKRIPTE WURDEN NICHT ALLE UMGEBAUT. Es sind ueber fuenfzehn,
    und ein Umbau ohne eigene Pruefung waere riskanter als der Nutzen. Wer
    eines das naechste Mal anfasst, nimmt diesen Helfer.
    """
    import json as _json

    ziel = Path(pfad) if pfad else (ZIEL_ORDNER / "notebook_diagnose.json")
    with io.open(ziel, encoding="utf-8") as fh:
        d = _json.load(fh)
    fehlt = [a for a in (braucht or ())
             if isinstance(d.get(a), str)
             and str(d.get(a)).startswith("__ausgelassen__")]
    if fehlt:
        raise SystemExit(
            "Diese Diagnose ist die SCHLANKE Fassung, und dieses Skript "
            "braucht: %s.%s   Abhilfe am Notebook: python "
            "extract_notebook_diagnose.py --voll%s   (Vorgabe ist schlank, "
            "weil die volle Fassung rund 295 MB hat und ihr Upload den "
            "laufenden Betrieb stoert - Befund 2.484)"
            % (", ".join(fehlt), chr(10), chr(10)))
    return d


def _argument(nr: int, standard):
    wert = sys.argv[nr] if len(sys.argv) > nr else None
    if wert is None or not _EIGENER_AUFRUF:
        return standard
    if isinstance(standard, int):
        if not wert.isdigit():
            raise SystemExit(
                f"Argument {nr} ist das Log-Fenster in Stunden und muss eine "
                f"Zahl sein - bekommen: {wert!r}")
        return int(wert)
    return wert


DEEP_DIVE_SYMBOL = _argument(1, "LINK")
LOG_FENSTER_STUNDEN = _argument(2, 72)
# Gate-Veto-Auswertung (2026-07-28-Fund, siehe _gate_veto_analyse() Docstring):
# eigenes, kuerzeres Fenster als LOG_FENSTER_STUNDEN - signals/hebel_signals werden
# komplett all-time geladen (kein Datumsfilter), ein 7-Tage-Fenster reicht um aktuelle
# von historischer (laengst gefixter) Veto-Haeufung zu trennen.
GATE_VETO_FENSTER_TAGE = 7


def _google_drive_wurzel() -> Path:
    """Der Google-Drive-Laufwerksbuchstabe ist NICHT geraeteuebergreifend
    gleich (2026-07-17, Notebook-Fund: Desktop hat 'My Drive' unter K:,
    Notebook unter G:) - deshalb hier automatisch die erste passende
    Laufwerksbuchstabe-Kandidatin pruefen statt einen Buchstaben
    hartzucodieren. Sucht beide englischen ('My Drive') und deutschen ('Meine Ablage') Namen."""
    for buchstabe in ("G", "K", "H", "E", "F"):
        for ordnername in ("My Drive", "Meine Ablage"):
            kandidat = Path(f"{buchstabe}:/{ordnername}")
            if kandidat.exists():
                return kandidat
    raise FileNotFoundError(
        "Kein 'My Drive'/'Meine Ablage'-Ordner unter G:/K:/H:/E:/F: gefunden - "
        "bitte den tatsaechlichen Laufwerksbuchstaben in ZIEL_ORDNER unten manuell eintragen."
    )


# UEBERSCHREIB-SCHUTZ FUER TESTLAEUFE (2026-08-07).
#
# ANLASS: beim Verifizieren einer Export-Erweiterung wurde `_google_drive_wurzel()`
# umgelenkt - wirkungslos, weil ZIEL_ORDNER eine MODUL-KONSTANTE ist, die schon
# beim Import feststeht. Der Testlauf hat damit den echten
# notebook_diagnose.json im Austauschordner ueberschrieben.
#
# Deshalb ein Ausgang, der VOR der Konstanten wirkt: mit gesetztem
# TIT_EXPORT_ZIEL kann ein Testlauf den Austauschordner gar nicht mehr
# erreichen. Eine Naht schlaegt eine Absichtserklaerung.
_ZIEL_UEBERSCHREIBUNG = os.environ.get("TIT_EXPORT_ZIEL")

ZIEL_ORDNER = (
    Path(_ZIEL_UEBERSCHREIBUNG) / "Notebook_Analysedaten"
    if _ZIEL_UEBERSCHREIBUNG
    else _google_drive_wurzel() / "Claude_Austauschordner" / "Notebook_Analysedaten"
)

# Bewusst schlanke Spaltenauswahl fuer signals/hebel_signals - die langen
# facts_json/*_raw_response-Felder sind redundant zu den strukturierten
# Feldern und blaehen die Datei unnoetig auf.
#
# Nachtrag (2026-07-18, Nutzer-Wunsch "pruef ob die Signale alle gewuenschten
# und erforderlichen Inhalte haben"): Inhalts-Vollstaendigkeits-Felder ergaenzt
# (Top-5-Gruende, Key Risks, Forecast Bull/Base/Bear, Halte-Kriterium,
# Gegenargument) - fehlten bisher komplett in dieser Spaltenauswahl, obwohl
# das genau die Felder sind, die Regelwerksmanual Kap. 6/7 als Pflichtinhalt
# jedes Signals vorschreiben.
_VOLLSTAENDIGKEITS_SPALTEN = (
    "top_grund_1_kategorie, top_grund_1_text, top_grund_2_kategorie, top_grund_2_text, "
    "top_grund_3_kategorie, top_grund_3_text, top_grund_4_kategorie, top_grund_4_text, "
    "top_grund_5_kategorie, top_grund_5_text, key_risks_text, "
    "forecast_bull_text, forecast_bull_prob_pct, forecast_base_text, forecast_base_prob_pct, "
    "forecast_bear_text, forecast_bear_prob_pct, "
    "halte_kriterium_bucket, halte_kriterium_bedingung_text, halte_kriterium_reasoning, "
    "halte_kriterium_ziel_preis_usd, halte_kriterium_ziel_preis_eur, halte_kriterium_ziel_datum, "
    "gegenargument, risikofaktoren_json, "
    # 2026-07-25 (Signal-Fazit / eigene_einschaetzung, siehe
    # project_signal_fazit_umsetzung.md): fehlte hier, obwohl es exakt wie
    # gegenargument/risikofaktoren_json Pflicht-Inhalt jedes Signals ist -
    # deckt ueber die geteilte signals-Tabelle automatisch auch Aktien/
    # Rohstoffe/Themen-ETF/Hedge mit ab, nicht nur Krypto Spot/Hebel.
    #
    # Beobachtungspunkt (2026-08-01, siehe Basisinfos/Test_und_
    # Verifikationsmethodik.md Abschnitt 2.9): fazit_folgen ist bei echten
    # Trade-Empfehlungen (ERÖFFNEN/KAUFEN) praktisch IMMER "mit_vorbehalt"
    # (Hebel: 0 von 572 je "ja"), "ja"/"nein" treten fast nur bei HALTEN auf.
    # Ein Backtest (Fazit-Kategorie vs. tatsaechliches Outcome) ist erst
    # moeglich, sobald selbst_halten_outcome_status (siehe unten) erste
    # aufgeloeste Faelle zeigt - bisher (Stand 01.08.) durchgehend None/
    # nicht_anwendbar fuer alle "ja"/"nein"-Faelle.
    "fazit_folgen, fazit_kurzfazit, fazit_konsistenz_hinweis"
)
# NACHGEZOGEN 2026-08-10 (Nutzer: "stelle sicher, dass das NB-Analyseskript
# auch auf dem aktuellen Stand ist"). Der Abgleich PRAGMA table_info gegen
# diese Listen ergab acht bzw. elf nicht erfasste Spalten. Seither prueft
# `_spaltendrift()` das bei JEDEM Export selbst - diese Listen sollen nicht
# noch einmal unbemerkt altern.
#
# BEWUSST AUSGESCHLOSSEN, damit die Unterscheidung "Absicht" gegen "vergessen"
# nicht wieder verwischt:
#   facts_json, *_raw_response   Rohdaten, seit 2026-07-18 ausgeschlossen; fuer
#                                einen Einzelfall ist der Doppelklick-Dialog
#                                in der App der bessere Weg.
#   long_reasoning_*             die Langfassung der Begruendung. short_
#                                reasoning ist erfasst; beide zu exportieren
#                                verdoppelt den Textanteil ohne neue Aussage.
_HEBEL_SIGNAL_SPALTEN = (
    # 2026-08-10: pipeline_version sagt, WELCHE Fassung dieses Signal erzeugt
    # hat - ohne sie ist ein Vorher/Nachher-Vergleich ueber einen Umbau hinweg
    # nicht sauber trennbar. hebel_trigger_id wurde an einer Stelle einzeln
    # nachgeladen, fehlte aber in der Hauptausgabe.
    "pipeline_version, hebel_trigger_id, liquidationspreis_geschaetzt_eur, "
    "id, symbol, created_at, richtung, action, hebel_vorschlag, hebel_final, "
    "hebel_korrektur_hinweis, trade_thesis_typ, trigger_zweig, trigger_score, "
    "confidence_pct, short_reasoning, entry_eur_von, entry_eur_bis, "
    "stop_loss_eur_von, stop_loss_eur_bis, take_profit_eur_von, take_profit_eur_bis, "
    # USD-Zonen zusaetzlich zu EUR (2026-08-02): das Backward-Tracking rechnet
    # intern in USD. Ohne diese Felder laesst sich eine Auswertung am Desktop
    # nicht bitgleich zur Produktivlogik nachrechnen - nur naeherungsweise in
    # EUR, was ueber die Haltedauer um die Wechselkursbewegung abweicht.
    "entry_usd_von, entry_usd_bis, stop_loss_usd_von, stop_loss_usd_bis, "
    "take_profit_usd_von, take_profit_usd_bis, "
    "liquidationspreis_geschaetzt_usd, eigenkapitalbedarf_usd, eigenkapitalbedarf_eur, "
    "eigenkapital_deckel_hinweis, "
    "hebel_senkung_eigenkapital_nachschuss_eur, ausfuehrbarkeit_hinweis, "
    "regime, regime_source, "
    "gate_passed, gate_reason, risk_veto, risk_veto_reason, llm_model, "
    "outcome_status, outcome_geprueft_am, outcome_entschieden_am, "
    "outcome_realisiertes_crv, outcome_datenquelle, "
    # Mindestziel/MFE-Tracking (2026-07-27, siehe agent/krypto/backward_
    # tracking.py::mindestziel_preis()/check_hebel_signal_outcome()) - erste
    # zwei stehen sofort bei Erstellung fest, letzte zwei erst nachtraeglich
    # per Backward-Tracking.
    "mindestziel_usd, mindestziel_eur, mindestziel_zeitraum_tage_geschaetzt, "
    "outcome_max_realisiertes_crv, outcome_mindestziel_erreicht_am, "
    # Veto-Schatten-Tracking (2026-07-28, siehe database/db.py::_HEBEL_SIGNAL_
    # VETO_SHADOW_NEW_COLUMNS-Docstring) - Ergebnis der vetoten (action=HALTEN
    # trotz LLM-Vorschlag ERÖFFNEN/NACHKAUFEN) hypothetischen Trades.
    "veto_outcome_status, veto_outcome_geprueft_am, veto_outcome_entschieden_am, "
    "veto_outcome_realisiertes_crv, veto_outcome_max_realisiertes_crv, "
    "veto_outcome_mindestziel_erreicht_am, "
    # Selbst-gewaehltes-HALTEN-Schatten-Tracking (2026-07-31, siehe
    # database/db.py::_HEBEL_SIGNAL_SELBST_HALTEN_NEW_COLUMNS-Docstring) -
    # Gegenfall zum Veto-Schatten oben: kein Gate/Veto, das LLM hat sich
    # selbst gegen einen Trade entschieden, aber trotzdem eine hypothetische
    # Zone angegeben. original_action (selber Tag, Fund 2 der Kontrapruefung,
    # siehe Basisinfos/Regelwerksmanual.md-Nachtrag) urspruenglich beim Fix
    # selbst vergessen - haette ohne Export nie sichtbar verifiziert werden
    # koennen.
    "ist_reines_llm_halten, original_action, "
    "selbst_halten_outcome_status, selbst_halten_outcome_geprueft_am, "
    "selbst_halten_outcome_entschieden_am, selbst_halten_outcome_realisiertes_crv, "
    "selbst_halten_outcome_max_realisiertes_crv, selbst_halten_outcome_mindestziel_erreicht_am, "
    "kontrathese_zu_position, kontrathese_llm_richtung, "
    "zai_gegenpruefung_urteil, zai_gegenpruefung_kurzbegruendung, "
    "zai_eigene_richtung, zai_uebereinstimmung, zai_richtung_kurzbegruendung, "
    # ATR-relativ_prozent bei Signal-Erstellung (2026-07-31, siehe database/
    # models.py::HebelSignal.atr_relativ_prozent_bei_signal-Docstring) -
    # Messstandard fuer den kuenftigen TP-ATR-Backtest der Regel-6-Erweiterung,
    # macht die bisherige retroaktive CoinGecko-OHLC-Rekonstruktion (siehe
    # project_enge_stop_loss_backtest_und_massnahmen.md) fuer neue Signale
    # ueberfluessig. Nur Hebel (Regel 6 existiert nur dort).
    "atr_relativ_prozent_bei_signal, "
    # Angefragte Richtung (2026-07-31, siehe database/models.py::HebelSignal.
    # angefragte_richtung-Docstring) - Cooldown-Umgehungs-Bugfix (echter
    # VIRTUAL-Fund): fuer Diagnose-Zwecke sichtbar machen, ob/wo `richtung`
    # (LLM-eigene Antwort) und `angefragte_richtung` (Kandidat/Screening)
    # auseinanderlaufen.
    "angefragte_richtung, "
    # E1 (2026-08-22): ob die Einstiegszone tatsaechlich erreicht wurde -
    # ohne die Spalte laesst sich am Notebook nicht trennen, welche Signale
    # real gefuellt und welche nur eine Empfehlung geblieben sind. Von
    # `paket_export`s eigenem Drift-Waechter am 24.08. auf der Spot-Seite
    # gemeldet; hier auf der Hebel-Seite fehlte sie ebenso.
    "einstieg_erreicht, "
    + _VOLLSTAENDIGKEITS_SPALTEN
    # HIER STAND EIN FEHLVERSUCH (2026-08-07) - bewusst als Warnung dokumentiert.
    # Der Plan war, `umgesetzt, umgesetzt_am, umgesetzt_menge,
    # umgesetzt_preis_usd` zu ergaenzen, weil der Befolgungsgrad fuer Hebel
    # nicht exportiert wurde. Beim Test gegen eine DB-Kopie: "no such column:
    # umgesetzt".
    #
    # DIE SPALTEN EXISTIEREN AUF `hebel_signals` GAR NICHT. Die
    # Umsetzungs-Rueckmeldung wurde 2026-07-09 nur fuer `signals` (Spot) gebaut
    # - Tabelle, Migration und die drei Schreibstellen. Fuer Hebel gibt es
    # weder Spalte noch Schreibpfad.
    #
    # Das ist also keine Export-Luecke, sondern eine FEHLENDE FUNKTION, und sie
    # gehoert entsprechend geplant (Migration + Schreibpfad + UI), nicht
    # nebenbei in eine Spaltenliste geschrieben. Siehe Zwischenstand
    # Abschnitt 8b, Punkt B1.
)
_SPOT_SIGNAL_SPALTEN = (
    # 2026-08-10, sechs Nachtraege. regime_source stand bereits in der
    # HEBEL-Liste und fehlte hier - ausgerechnet auf der Seite, auf der der
    # Regime-Konflikt der Spot-Familie repariert wurde; ohne das Feld laesst
    # sich nicht nachvollziehen, woher das Regime kam. holding_duration und
    # war_re_evaluierung_faellig haengen unmittelbar an den offenen Fragen zu
    # Haltedauer und Ueberholung.
    "pipeline_version, regime_source, holding_duration, holding_duration_reason, "
    "tauschen_target_symbol, war_re_evaluierung_faellig, "
    # `instrument` (23.08., db.py:813 per ALTER TABLE) - GENAU DIE ACHSE,
    # die F-184/F-185 als Kernthema der Hebelarbeit belegt haben (spot
    # gegen hebel). Gefunden durch den eigenen Drift-Waechter, nicht durch
    # Betrachten: die Spalte kannte nicht einmal die eigene `Signal`-
    # Klasse (behoben 03.09., models.py).
    "instrument, "
    "id, symbol, created_at, action, confidence_pct, short_reasoning, "
    "entry_eur_von, entry_eur_bis, stop_loss_eur_von, stop_loss_eur_bis, "
    "take_profit_eur_von, take_profit_eur_bis, "
    # USD-Zonen (2026-08-02, gleiche Begruendung wie bei _HEBEL_SIGNAL_SPALTEN).
    # Spot fuehrt zusaetzlich Einzelwert-Felder ohne _von/_bis - check_signal_
    # outcome() nimmt _von und faellt auf den Einzelwert zurueck, deshalb beide.
    "entry_usd_von, entry_usd_bis, entry_usd, "
    "stop_loss_usd_von, stop_loss_usd_bis, stop_loss_usd, "
    "take_profit_usd_von, take_profit_usd_bis, take_profit_usd, "
    # DIE ROLLEN-KETTE (2026-08-13, Paket 0-14 + B1). Der eigene Drift-
    # Waechter hat diese acht Spalten gemeldet - er zeigt wie schon am
    # 10.08. als Erstes auf die eigenen Luecken. Ohne sie ist der gesamte
    # Umbau von aussen unsichtbar: eine Auswertung liefe auf den Altdaten
    # und kaeme zu den Schluessen der alten Kette.
    # S-2 (23.08.2026): DIE STRATEGIE MIT. Ohne sie laesst sich am
    # Notebook nicht nach Auftrag trennen - und genau das ist die
    # Frage, fuer die die Spalte angelegt wurde.
    "strategie, "
    # L3a (28.08.2026): DIE LIQUIDATION MIT. Ohne sie laesst sich am Notebook
    # nicht fragen, ob Hebel-Signale naeher an der Liquidation haeufiger
    # scheitern - und genau dafuer wurde die Spalte angelegt. Sie steht zwar
    # in `hebel_positions`, aber das ist die POSITION: ein Signal, das nie zur
    # Position wurde, hinterlaesst dort nichts.
    "liquidation_etwa_eur, "
    # H-5 (11.09.2026): der Verlust am Stop aus der Rechnung. Ohne ihn laesst
    # sich am Notebook nicht nachrechnen, was der Aggregat-Deckel summiert hat.
    "verlust_am_stop_eur, "
    # P1 (24.08.2026): das Urteil von Z1 mit. Ohne es laesst sich am
    # Notebook nicht fragen, ob Signale mit einem Treuebruch anders
    # laufen als saubere - und genau dafuer wurde die Spalte angelegt.
    "z1_verletzt, z1_zahlen_geprueft, "
    "quelle_kette, lagebild_id, prompt_stand, fx_eur_je_usd, "
    # SCHRITT 44, 2a/2b: die Bewertung neben dem Urteil - ohne sie ist
    # die Vier-Felder-Messung von aussen nicht nachvollziehbar.
    # ⚠️ `veto_art` sagt, WELCHE Art von Nein eine risk_veto-Zeile ist -
    # ohne sie mischt jede Auswertung 419 alte Risk-Gate-Faelle mit
    # rund 1.251 Entscheider-Faellen pro Woche (models.Signal.veto_art).
    "veto_art, "
    "potential_r, potential_schwelle_r, "
    "unabhaengige_faktoren, umgeworfen_durch, umgeworfen_preis_eur, "
    # ⚠️ SCHRITT 48 (13.09.2026): der Kurs zum Empfehlungszeitpunkt. Ein
    # AUSSTIEG hielt bis dahin gar nichts fest - die Guetemessung musste
    # mit dem Tagesschluss rechnen, und bei H3 liegt sie deshalb am
    # Zufall (2.403). Ohne die Spalte IM EXPORT waere sie am Desktop
    # nicht auswertbar, und genau dort wird gemessen.
    "kurs_bei_empfehlung_eur, "
    "umgeworfen_bis, "
    # DIE BELEGE SELBST (14.08.). Bis dahin ging nur ihre ANZAHL in die
    # Datenbank und damit in den Export - "3 unabhaengige Faktoren" ohne die
    # Angabe, welche. Die Frage "warum erfolgte die Entscheidung, sind die
    # Parameter die richtigen" ist ohne diese Spalte nachtraeglich nicht zu
    # beantworten (`messe_begruendungen.py`).
    "auffaellige_json, "
    "belege_json, "
    # DIE DREI GEMESSENEN FAKTENFAMILIEN (13.08., Kapitel 15). Sie sind das
    # Material fuer den Konstellationsschluessel der Trefferbilanz - ohne sie
    # im Export laesst sich spaeter NICHT nachrechnen, ob das Meta-Modell auf
    # etwas anderem beruht als der Faktorzahl (die die Entscheidung nur
    # wiederholt). Wieder vom eigenen Drift-Waechter gemeldet.
    "schwankung_perzentil, momentum_perzentil, volumen_perzentil, "
    "zai_stimmen, richtung, hebel, modell, "
    "regime, gate_passed, gate_reason, "
    "risk_veto, risk_veto_reason, cash_veto, cash_veto_reason, groq_model, "
    "outcome_status, outcome_geprueft_am, outcome_entschieden_am, "
    "outcome_realisiertes_crv, outcome_datenquelle, "
    "mindestziel_usd, mindestziel_eur, mindestziel_zeitraum_tage_geschaetzt, "
    "outcome_max_realisiertes_crv, outcome_mindestziel_erreicht_am, "
    # 2026-08-02: die vorgeschlagene Positionsgroesse wurde zwar seit jeher
    # persistiert (signals-Tabelle, alle 5 Spot-family-Pipelines befuellen sie),
    # aber nie exportiert. Dadurch war die Nutzer-Beobachtung "die Betraege sind
    # so hoch, dass nur EIN Trade moeglich waere" am Export nicht nachpruefbar -
    # und die neuen Deckel RM-1 exakt / RM-1d waeren es ebenso wenig. Die `note`
    # traegt die Begruendung, welcher Deckel gebunden hat.
    # NUR hier, nicht bei Hebel: `hebel_signals` hat keine position_size-Spalten,
    # dort ist `eigenkapitalbedarf_usd` die entsprechende Groesse.
    "position_size_usd, position_size_eur, position_size_note, "
    # Veto-Schatten-Tracking (2026-07-28), siehe _HEBEL_SIGNAL_SPALTEN-Kommentar
    # oben - identisches Feld-Set, hier fuer die Spot-family (signals-Tabelle).
    "veto_outcome_status, veto_outcome_geprueft_am, veto_outcome_entschieden_am, "
    "veto_outcome_realisiertes_crv, veto_outcome_max_realisiertes_crv, "
    "veto_outcome_mindestziel_erreicht_am, "
    # Selbst-gewaehltes-HALTEN-Schatten-Tracking (2026-07-31), identisches
    # Feld-Set wie _HEBEL_SIGNAL_SPALTEN oben. original_action ebenfalls
    # nachgezogen (siehe Kommentar dort - beim urspruenglichen Fix vergessen).
    "ist_reines_llm_halten, original_action, "
    "selbst_halten_outcome_status, selbst_halten_outcome_geprueft_am, "
    "selbst_halten_outcome_entschieden_am, selbst_halten_outcome_realisiertes_crv, "
    "selbst_halten_outcome_max_realisiertes_crv, selbst_halten_outcome_mindestziel_erreicht_am, "
    "tranchen_json, cash_reserve_ziel_btc_usd, cash_reserve_ziel_eth_usd, "
    "cash_reserve_ziel_gesamt_usd, cash_reserve_ziel_begruendung, "
    "umgesetzt, umgesetzt_am, umgesetzt_menge, umgesetzt_preis_usd, "
    # Z.ai-Konsistenz-Check (2026-07-27, Ausweitung von hebel_signals auf
    # signals - siehe agent/krypto/gegenpruefung.py Modul-Docstring
    # "Erweiterung"), seit 2026-07-27 um die vollen 5 Z.ai-Spalten ergaenzt
    # (database/db.py::update_signal_zai_gegenpruefung(),
    # database/models.py::Signal-Dataclass) - identisches Feld-Set wie
    # _HEBEL_SIGNAL_SPALTEN.
    "zai_gegenpruefung_urteil, zai_gegenpruefung_kurzbegruendung, "
    "zai_eigene_richtung, zai_uebereinstimmung, zai_richtung_kurzbegruendung, "
    # E1 (2026-08-22): ob die Einstiegszone tatsaechlich erreicht wurde -
    # von `paket_export`s eigenem Drift-Waechter am 24.08. gemeldet, siehe
    # gleichlautender Kommentar bei _HEBEL_SIGNAL_SPALTEN.
    "einstieg_erreicht, "
    # F5 (16.09.2026): Mailversand je Signal - am 16.09. 22:09 vom eigenen
    # Drift-Waechter gemeldet (K11), im Abschnitt `bitpanda_bestand` nur gezaehlt.
    "mail_versand, mail_versand_am, "
    # 17.09.2026 (2.456-abgrenzung): die Gruppe des Laufs, Altzeilen leer.
    "gruppe, phase, ausstieg_outcome_status, ausstieg_outcome_geprueft_am, "
        "ausstieg_kurs_eur, ausstieg_kurs_quelle, "
        "ausstieg_bewegung_5_pct, ausstieg_bewegung_20_pct, "
    + _VOLLSTAENDIGKEITS_SPALTEN
)


def row_to_dict(row) -> dict:
    return {k: row[k] for k in row.keys()}


def haeufigkeit(rows, feld: str) -> dict:
    zaehler = Counter(r[feld] for r in rows if r[feld])
    return dict(zaehler.most_common())


# Zahlen in einem Veto-Text: ganzzahlig, mit Punkt/Komma, wissenschaftlich.
_ZAHL_IM_TEXT = re.compile(r"-?\d+(?:[.,]\d+)?(?:[eE][-+]?\d+)?")


def veto_muster(text: str | None, symbol: str | None = None) -> str | None:
    """Der Veto-Grund OHNE die eingesetzten Werte - also das reine Muster.

    DER FALL (10.08., an echten Exportdaten). Die Veto-Auswertung gruppiert
    nach dem exakten Text. Weil die Pipelines ihre Gruende mit eingesetzten
    Zahlen bauen, zerfaellt EIN Grund in beliebig viele Toepfe:

        15 x "CRV 1.0 unter Minimum 2.0 (unveraendert ggue. Spot)"
         9 x "CRV 1.0000000000000018 unter Minimum 2.0 (unveraendert ggue. Spot)"
         7 x "CRV 1.4 unter Minimum 2.0 (unveraendert ggue. Spot)"
         6 x "CRV None unter Minimum 2.0 (unveraendert ggue. Spot)"

    Vier Zeilen fuer denselben Sachverhalt, und die Liste ist nach Haeufigkeit
    sortiert und abgeschnitten - der groesste Grund kann dadurch komplett
    unsichtbar bleiben, weil er sich auf zwanzig kleine Zeilen verteilt.
    Genau das soll Punkt 6 des Kennzahlen-Katalogs verhindern ("insbesondere
    NEUE oder sich haeufende Muster", Test_und_Verifikationsmethodik 2.1).

    Dasselbe gilt fuer eingebettete SYMBOLE - `agent/hedge/pipeline.py` baut
    z.B. "<symbol> ist nicht bei Bitpanda gelistet". Deshalb wird das Symbol
    der jeweiligen ZEILE ersetzt, nicht geraten: nur so trifft es "OD7H" und
    nicht zufaellig ein gleichnamiges Wort. Zuerst das Symbol, dann die
    Zahlen - sonst zerlegte die Zahlenregel Symbole wie "OD7H" vorher.

    ERSETZT DIE ROHZAEHLUNG NICHT. Der genaue Wert ist manchmal die
    Information (welcher CRV genau?); das Muster beantwortet die andere Frage
    (wie oft dieser Grund ueberhaupt?). Beide stehen im Export nebeneinander.
    """
    if not text:
        return text
    if symbol:
        text = re.sub(rf"\b{re.escape(symbol)}\b", "<symbol>", text)
    return _ZAHL_IM_TEXT.sub("<zahl>", text)


def haeufigkeit_nach_muster(rows, feld: str) -> dict:
    """Wie `haeufigkeit()`, aber nach Muster statt nach exaktem Text."""
    zaehler: Counter = Counter()
    for r in rows:
        wert = r.get(feld) if hasattr(r, "get") else r[feld]
        if not wert:
            continue
        symbol = r.get("symbol") if hasattr(r, "get") else None
        zaehler[veto_muster(str(wert), symbol)] += 1
    return dict(zaehler.most_common())


def _gate_datenstand(rows: list[dict], tabelle: str) -> dict:
    """Wie ALT ist die Quelle, aus der die Zahlen darunter stammen?

    ⚠️⚠️ ANLASS 20.09.2026 (2.492-juli-fund-gefallen). Ich habe die
    All-Time-Zahlen aus `hebel_gate_reason` als AKTUELLEN Zustand
    gelesen und dem Nutzer 156 Hebel-Gate-Ablehnungen als Problem
    gemeldet. Sie stammten vom 20. bis 23. JULI; `hebel_signals`
    hat als letzte Zeile den 2026-08-10, seit der Aufloesung der
    alten Hebelkette schreibt dort niemand mehr.

    ⚠️ Das Zeitfenster daneben sagte es bereits
    (`anzahl_zeilen_im_fenster: 0`) - aber es steht WEITER UNTEN
    und ist leer, also unauffaellig. Wer den Abschnitt von oben
    liest, bekommt zuerst die tote Zahl.

    ⚠️⚠️ DIESELBE KLASSE WIE 2.452 (,die Terminmarkt-Fakten sind
    eingefroren und werden als aktuell ausgegeben`). Die stehende
    Regel dazu heisst ,Stilllegung: wer SCHREIBT das noch` - und
    sie verlangt die Frische JE QUELLE, nicht je Abschnitt.

    ⚠️ DIE SCHWELLE WIRD NICHT NEU GESETZT: gewarnt wird, sobald die
    juengste Zeile aelter ist als `GATE_VETO_FENSTER_TAGE` - genau
    das Fenster, das dieser Abschnitt ohnehin auswertet. Eine
    zweite, eigene Zahl liefe irgendwann auseinander.
    """
    stempel = sorted(str(r.get("created_at") or "") for r in rows
                     if r.get("created_at"))
    if not stempel:
        return {"tabelle": tabelle, "zeilen": len(rows),
                "juengste_zeile": None, "alter_tage": None,
                "warnung": "keine Zeile mit Zeitstempel - die "
                "Zahlen darunter sind nicht datierbar"}
    juengste = stempel[-1]
    try:
        _d = datetime.fromisoformat(juengste.replace("Z", "+00:00"))
        if _d.tzinfo is None:
            _d = _d.replace(tzinfo=timezone.utc)
        alter = (datetime.now(timezone.utc) - _d).days
    except Exception:                                    # noqa: BLE001
        alter = None
    warnung = None
    if alter is None:
        # ⚠️ NICHT still lassen: ohne Alter ist der Datenstand genau das,
        # was er verhindern soll - eine Zahl, der man nicht ansieht, ob
        # sie von heute ist. Gefunden an der eigenen Pruefausgabe.
        warnung = ("der Zeitstempel `%s` ist nicht lesbar - das Alter "
                   "dieser Quelle ist UNBEKANNT, die Zahlen darunter "
                   "sind damit nicht datierbar" % juengste[:40])
    elif alter > GATE_VETO_FENSTER_TAGE:
        warnung = (
            "seit %d Tagen keine neue Zeile in `%s` - die ALL-TIME-"
            "Zahlen in diesem Abschnitt beschreiben einen "
            "VERGANGENEN Zustand, nicht den heutigen. Das "
            "gefensterte Feld `*_letzte_tage` ist die Zahl, die "
            "zaehlt." % (alter, tabelle))
    return {"tabelle": tabelle, "zeilen": len(rows),
            "juengste_zeile": juengste, "alter_tage": alter,
            "warnung": warnung}


def _gate_veto_analyse(rows: list[dict], feld: str, seit_tagen: int | None = None) -> dict:
    """Erweiterte Gate-/Risk-Veto-Auswertung (2026-07-28-Fund): haeufigkeit() aggregiert
    ausschliesslich global und ALL-TIME (signals/hebel_signals werden ohne Datumsfilter
    geladen) - das verschleiert, ob ein Veto-Grund noch AKTUELL auftritt oder nur ein
    laengst gefixter historischer Vorfall ist. Konkreter Live-Fund: "Historie veraltet"
    machte all-time 84% aller Spot-Gate-Vetos aus, stammte aber zu 321 von 380 Faellen
    aus einem einzigen Tag (2026-07-23, bereits mit dem Staleness-Watchdog-Fix
    behoben) - ohne Symbol-/Zeitaufschluesselung liest sich das faelschlich wie ein
    andauerndes Problem. Liefert zusaetzlich zur globalen Haeufigkeit (1) eine
    Pro-Symbol-Aufschluesselung und (2) optional ein Zeitfenster (seit_tagen), um
    aktuelle von historischer Haeufung zu trennen."""
    gefiltert = rows
    if seit_tagen is not None:
        cutoff = (datetime.now(timezone.utc) - timedelta(days=seit_tagen)).isoformat()
        gefiltert = [r for r in rows if (r.get("created_at") or "") >= cutoff]
    gesamt = Counter(r[feld] for r in gefiltert if r.get(feld))
    je_symbol: dict[str, Counter] = {}
    for r in gefiltert:
        symbol, wert = r.get("symbol"), r.get(feld)
        if symbol and wert:
            je_symbol.setdefault(symbol, Counter())[wert] += 1
    return {
        "zeitfenster_tage": seit_tagen,
        "anzahl_zeilen_im_fenster": len(gefiltert),
        "haeufigkeit_gesamt": dict(gesamt.most_common()),
        "je_symbol": {
            symbol: dict(c.most_common())
            for symbol, c in sorted(je_symbol.items(), key=lambda kv: -sum(kv[1].values()))
        },
    }


def _marktscan_discovery_llm_delta(conn) -> dict:
    """Neu (2026-07-21, Nutzer-Fund): Delta zwischen Kandidaten-Discovery
    (discovered_at, deterministischer Marktscan-Lauf) und tatsaechlicher
    LLM-Begruendung (groq_generiert_am, Tier-2 im Budget-Allocator) - Beispiel
    des Nutzers war 16:00 Uhr Discovery vs. 19:30 Uhr Signal, 3,5h Delta.
    Siehe Memory project_delta_berechnung_llm_abfrage_timing.md. Rein
    deskriptiv (Min/Max/Median/Durchschnitt je Symbol) - keine Bewertung
    hier, das passiert gemeinsam anhand dieser Rohdaten."""
    rows = conn.execute(
        "SELECT symbol, discovered_at, groq_generiert_am FROM marktscan_candidates "
        "WHERE groq_generiert_am IS NOT NULL ORDER BY discovered_at ASC"
    ).fetchall()
    eintraege = []
    deltas_minuten = []
    for r in rows:
        try:
            entdeckt = datetime.fromisoformat(r["discovered_at"])
            generiert = datetime.fromisoformat(r["groq_generiert_am"])
        except ValueError:
            continue
        delta_min = (generiert - entdeckt).total_seconds() / 60
        deltas_minuten.append(delta_min)
        eintraege.append({
            "symbol": r["symbol"], "discovered_at": r["discovered_at"],
            "groq_generiert_am": r["groq_generiert_am"], "delta_minuten": round(delta_min, 1),
        })
    deltas_sortiert = sorted(deltas_minuten)
    n = len(deltas_sortiert)
    statistik = {
        "anzahl": n,
        "min_minuten": round(deltas_sortiert[0], 1) if n else None,
        "max_minuten": round(deltas_sortiert[-1], 1) if n else None,
        "median_minuten": round(deltas_sortiert[n // 2], 1) if n else None,
        "durchschnitt_minuten": round(sum(deltas_sortiert) / n, 1) if n else None,
    }
    return {"statistik": statistik, "eintraege": eintraege}


def _hebel_erstmalige_erkennung_delta(conn) -> dict:
    """Neu (2026-07-21, Nutzer-Fund ETH LONG): anders als bei Marktscan-
    Kandidaten (ein Discovery-Lauf, danach fix) wird bei hebel_triggers JEDEN
    15-Min-Screening-Tick eine NEUE Zeile eingefuegt, solange ein Symbol/
    Richtung-Paar weiter als Kandidat qualifiziert (kein Upsert, siehe
    db.py::insert_hebel_trigger()-Docstring). Das per hebel_trigger_id
    verknuepfte 'gewaehlte' Trigger-Objekt eines Signals ist deshalb IMMER
    der neueste Tick (get_pending_hebel_kandidaten() waehlt MAX(screened_at))
    - das Delta Trigger->Signal ist dadurch strukturell fast immer klein und
    verschleiert, seit wann das Setup TATSAECHLICH schon bestand.
    Nutzer-Beispiel: ETH LONG-Signal heute 09:58 berechnet (Entry ~1.590 EUR),
    Kurs stand aber schon gestern in aehnlicher Hoehe - "der Einstieg haette
    gestern passieren muessen". Berechnet deshalb stattdessen: fuer jedes
    Symbol/Richtung-Paar mit einem echten Signal (hebel_trigger_id gesetzt),
    den FRUEHESTEN screened_at unter allen ist_kandidat=1-Zeilen seit dem
    vorherigen Signal fuer dasselbe Paar (oder max. 14 Tage zurueck, falls
    keins existiert) - das zeigt, wie lange die aktuelle Kandidatur schon
    bestand, bevor sie tatsaechlich bewertet wurde."""
    signale = conn.execute(
        "SELECT id, symbol, richtung, created_at, hebel_trigger_id FROM hebel_signals "
        "WHERE hebel_trigger_id IS NOT NULL ORDER BY created_at ASC"
    ).fetchall()
    trigger_rows = conn.execute(
        "SELECT symbol, richtung, screened_at FROM hebel_triggers "
        "WHERE ist_kandidat = 1 ORDER BY screened_at ASC"
    ).fetchall()

    trigger_nach_paar: dict[tuple[str, str], list[str]] = {}
    for t in trigger_rows:
        trigger_nach_paar.setdefault((t["symbol"], t["richtung"]), []).append(t["screened_at"])

    vorheriges_signal_am: dict[tuple[str, str], str] = {}
    eintraege = []
    deltas_stunden = []
    for s in signale:
        paar = (s["symbol"], s["richtung"])
        try:
            signal_zeit = datetime.fromisoformat(s["created_at"])
        except ValueError:
            continue
        untere_grenze = vorheriges_signal_am.get(paar)
        untere_grenze_dt = (
            datetime.fromisoformat(untere_grenze) if untere_grenze
            else signal_zeit - timedelta(days=14)
        )
        kandidaten_im_fenster = [
            zeit for zeit in trigger_nach_paar.get(paar, [])
            if untere_grenze_dt < datetime.fromisoformat(zeit) <= signal_zeit
        ]
        if kandidaten_im_fenster:
            erstmalig = min(kandidaten_im_fenster)
            delta_std = (signal_zeit - datetime.fromisoformat(erstmalig)).total_seconds() / 3600
            deltas_stunden.append(delta_std)
            eintraege.append({
                "symbol": s["symbol"], "richtung": s["richtung"],
                "signal_created_at": s["created_at"], "erstmalig_erkannt_am": erstmalig,
                "delta_stunden": round(delta_std, 1),
            })
        vorheriges_signal_am[paar] = s["created_at"]

    deltas_sortiert = sorted(deltas_stunden)
    n = len(deltas_sortiert)
    statistik = {
        "anzahl": n,
        "min_stunden": round(deltas_sortiert[0], 1) if n else None,
        "max_stunden": round(deltas_sortiert[-1], 1) if n else None,
        "median_stunden": round(deltas_sortiert[n // 2], 1) if n else None,
        "durchschnitt_stunden": round(sum(deltas_sortiert) / n, 1) if n else None,
    }
    return {"statistik": statistik, "eintraege": eintraege}


def _rohdaten_fuer_backtest(conn) -> dict:
    """Neu (2026-07-21, Nutzer-Vorgabe "umfangreich testen vor finaler
    Umsetzung"): schlanker Rohdaten-Export ALLER (nicht nur der zuletzt
    ausgewaehlten) Kandidaten-Zeilen - Grundlage fuer
    backtest_budget_allocator_sla.py, das den neuen SLA-basierten
    Auswahlalgorithmus gegen die echte Historie nachspielt, BEVOR
    Produktivcode geaendert wird (siehe Plan-Datei). Die bisherigen Delta-
    Sektionen oben liefern nur aggregierte Werte/die jeweils gewaehlte
    Kandidatenzeile - fuer eine echte Zyklus-fuer-Zyklus-Simulation werden
    ALLE ist_kandidat=1-/kaufkandidat-Zeilen gebraucht, nicht nur die am
    Ende verwendete. Bewusst schlanke Spaltenauswahl (keine JSON-Blob-
    Spalten wie score_details_json) - das Backtest-Skript baut daraus eine
    In-Memory-SQLite-DB und ruft dieselben database/db.py-Funktionen auf
    wie der Live-Allocator (db.get_hebel_wartezeit_stunden_je_paar() etc.,
    ueber deren as_of-Parameter)."""
    # Phase 0.1 (2026-08-04): Score-KOMPONENTEN mitexportieren.
    #
    # WOFUER. Der Screening-Score diskriminiert nicht (Event-Study 04.08.,
    # nicht-monoton) und korreliert mit dem Ergebnis sogar -0,200, also
    # invers. Ob das fuer den Gesamtscore gilt oder nur fuer einzelne seiner
    # vier Komponenten (oi_aenderung, kursaenderung, funding_rate, konfluenz),
    # laesst sich ohne `score_details_json` nicht sagen - die Frage stand seit
    # dem 04.08. im Plan und wurde zweimal zurueckgestellt.
    #
    # ZWEI GETRENNTE SCHLUESSEL, bewusst keine Umdeutung des bestehenden.
    # `hebel_triggers_kandidaten` bleibt exakt wie bisher (nur ist_kandidat=1,
    # gleiche Spalten) - backtest_budget_allocator_sla.py simuliert damit den
    # Allocator und SETZT VORAUS, dass es Kandidaten sind. Denselben Schluessel
    # still mit anderer Bedeutung zu fuellen waere genau die stille
    # Degradierung aus Methodik 2.5.8: der Backtest liefe weiter und waere
    # falsch.
    hebel_triggers_kandidaten = [
        row_to_dict(r) for r in conn.execute(
            "SELECT id, symbol, richtung, screened_at, score_gesamt, status "
            "FROM hebel_triggers WHERE ist_kandidat = 1 ORDER BY screened_at ASC"
        ).fetchall()
    ]
    # NEU und OHNE Schwellenfilter: nur hierauf laesst sich die Frage "trennt
    # der Score ueberhaupt?" beantworten. Wer nur die Ueberschwelligen
    # betrachtet, misst in einem beschnittenen Wertebereich - derselbe Fehler
    # hat am 02.08. den CRV-Gate-Befund entwertet (Survivorship) und am 04.08.
    # die Volatilitaetsauswertung beinahe.
    #
    # Mit dem Ergebnis verknuepfbar ueber hebel_signals.hebel_trigger_id;
    # ohne diese Verbindung waere der Export Selbstzweck.
    # Z-3 / RM-7 Drawdown-Notbremse (2026-08-05).
    #
    # ANLASS: die Notbremse hat am 05.08. um 06:30 zum ERSTEN MAL scharf
    # gemeldet - "Rueckschlag 16,7 % >= Schwelle 15 %", E-Mail an den Nutzer
    # raus. Der Mechanismus hat funktioniert, aber die erste Frage nach so
    # einem Alarm - WOHER kommt der Rueckschlag, und stimmt die Zahl? - liess
    # sich mit dem Export nicht beantworten. Weder der ausloesende Wert noch
    # die zugrundeliegende Reihe waren darin enthalten.
    #
    # Exportiert wird deshalb beides: das Ergebnis von pruefe_z3() UND die
    # Wertreihe, auf der es beruht. Nur mit der Reihe laesst sich der Alarm
    # NACHRECHNEN statt ihm zu glauben - und das ist bei einer Groesse, die
    # eine Notbremse ausloest, keine Kuer.
    #
    # `index_wert` ist die maessgebliche Spalte, nicht `wert_eur`: Z-3 rechnet
    # mengenkonstant, sonst loeste ein grosser Verkauf die Bremse aus und ein
    # grosser Zukauf verdeckte einen echten Einbruch.
    # AUSFALLSICHER: `portfolio_wert_historie` wurde erst am 04.08. angelegt.
    # Ein Bestand ohne die Tabelle (aeltere Kopie, frische Installation) haette
    # den GESAMTEN Diagnoselauf abgebrochen - beim Rauchtest gegen die lokale
    # Entwicklungskopie genau so passiert. Ein fehlender Nebenblock darf einen
    # Export nicht toeten.
    z3_status = None
    portfolio_wert_historie = []
    bewertungs_diagnose = {}
    hedge_wirksamkeit = {}
    try:
        z3_status = pruefe_z3(
            conn,
            schwelle_prozent=config_module.load_config()["ziele"]["max_drawdown_prozent"],
        )
        # E-210 (30.11.2026): der Mail-Zustand der Episode (Z3-a) - sonst waere nur ueber das Log nachweisbar, was gemeldet wurde
        try:
            from agent.portfolio_historie import META_Z3_EPISODE as _MZ3
            _zr = conn.execute("SELECT value FROM meta WHERE key = ?", (_MZ3,)).fetchone()
            z3_status["episode_zustand"] = json.loads(_zr[0]) if _zr and _zr[0] else None
        except Exception as _exz:                            # noqa: BLE001
            z3_status["episode_zustand"] = {"nicht_lesbar": str(_exz)}
        # E-211 (30.11.2026, W3-a): die Wertpapier-Kerzen kommen aus den eigenen Bitpanda-Kursen - je Wert juengste eigene
        # Kerze und Anzahl, dazu der Schalter (Nachweis K-W3A-1 ohne Log)
        try:
            import quellen_schalter as _QSk
            from agent import bitpanda_tageskerzen as _BTK
            z3_status["bitpanda_tageskerzen"] = {
                "yahoo_kerzen_an": _QSk.aktiv("yahoo_wertpapierkurse"),
                "je_wert": _BTK.stand(conn, config_module.get_watchlist())}
        except Exception as _exk:                            # noqa: BLE001
            z3_status["bitpanda_tageskerzen"] = {"nicht_lesbar": str(_exk)}
        portfolio_wert_historie = [
            row_to_dict(r) for r in db.get_portfolio_wert_historie(conn)
        ]
        # WARUM DIE BEWERTUNG SO AUSSIEHT, WIE SIE AUSSIEHT (2026-08-06).
        # z3_status liefert nur das Ergebnis. Am 06.08. stand daneben
        # "19 Symbole ohne Kurs" - und niemand konnte aus dem Export sagen,
        # WELCHE 19 und WARUM. Ursache waren zwei Defekte gleichzeitig
        # (FX-Ableitung verworfen + Futures-Reihe unter dem ETC-Symbol).
        # Ohne diese Diagnose ist die Verifikation der Behebung nicht moeglich.
        bewertungs_diagnose = _bewertungs_diagnose(conn)
        # HEDGE-WIRKSAMKEIT (2026-08-07, W1): das zustaendige Erfolgsmass fuer
        # Absicherungen. SQN/Expectancy beantworten fuer diese Klasse die
        # falsche Frage - siehe compute_hedge_wirksamkeit().
        hedge_wirksamkeit = _hedge_wirksamkeit(conn)
    except sqlite3.OperationalError as exc:
        # Bewusst als Wert im Export, nicht nur im Log: wer die Datei liest,
        # soll den Unterschied zwischen "kein Drawdown" und "nicht gemessen"
        # sehen (stille Degradierung, Methodik 2.5.8).
        z3_status = {"nicht_verfuegbar": str(exc)}
        bewertungs_diagnose = {"nicht_verfuegbar": str(exc)}
        hedge_wirksamkeit = {"nicht_verfuegbar": str(exc)}
        print(f"  HINWEIS: Z-3-Status nicht ermittelbar ({exc})")

    # Makro- und OI-Historie fuer den LLM1-Backtest (2026-08-04).
    #
    # WOFUER. Der historische Backtest (backtest_llm1_historisch.py) baut
    # Faktensaetze aus der Kurshistorie. Was fehlt, sind genau die
    # Gegenindikatoren, die im Betrieb das HALTEN ausloesen: Funding-Rate,
    # Open Interest, Fear&Greed, Long-Konten-Anteil. Ohne sie eroeffnete das
    # Modell im ersten Lauf in 36 von 36 Faellen - im Betrieb sind es 35 %.
    # Beide Tabellen fuehren die Werte taeglich, sie waren nur nie exportiert.
    #
    # REICHWEITE beachten: macro_snapshot beginnt erst im Juli 2026, die
    # Kurshistorie reicht 748 Tage. Der Backtest muss also entscheiden,
    # ob er lange Fenster mit duennen oder kurze mit vollen Fakten will.
    macro_historie = [
        row_to_dict(r) for r in conn.execute(
            "SELECT date, btc_dominance_pct, fear_greed_value, fear_greed_label, "
            "btc_trend_label, regime_reason, zyklus_risiko, liquiditaets_regime, "
            "vix_wert, dollar_index_wert, dollar_index_trend "
            "FROM macro_snapshot ORDER BY date ASC"
        ).fetchall()
    ]
    oi_historie = [
        row_to_dict(r) for r in conn.execute(
            "SELECT symbol, exchange, open_interest, open_interest_usd, "
            "funding_rate, long_account_pct, fetched_at "
            "FROM open_interest_snapshot ORDER BY fetched_at ASC"
        ).fetchall()
    ]
    hebel_triggers_alle = [
        row_to_dict(r) for r in conn.execute(
            "SELECT id, symbol, richtung, screened_at, trigger_zweig, "
            "score_gesamt, score_details_json, oi_change_pct_lookback, "
            "kursaenderung_pct_lookback, funding_rate_aktuell, "
            "long_konten_anteil_prozent, ist_kandidat, status "
            "FROM hebel_triggers ORDER BY screened_at ASC"
        ).fetchall()
    ]
    marktscan_kaufkandidaten = [
        row_to_dict(r) for r in conn.execute(
            "SELECT id, coingecko_id, symbol, discovered_at, score_gesamt, status, groq_generiert_am "
            "FROM marktscan_candidates WHERE einstufung = 'kaufkandidat' ORDER BY discovered_at ASC"
        ).fetchall()
    ]
    # Neu (2026-07-30, Marktscan-Schwellen-Kalibrierung): bewusst eine ZWEITE,
    # eigenstaendige Sektion statt marktscan_kaufkandidaten oben zu erweitern -
    # backtest_budget_allocator_sla.py baut aus marktscan_kaufkandidaten eine
    # In-Memory-Tabelle mit exakt dessen 7 Spalten und erwartet ausschliesslich
    # 'kaufkandidat'-Zeilen (die SLA-Simulation bildet bewusst nur die echte
    # Kaufkandidaten-Warteschlange nach) - ein Aufweichen des Filters oder der
    # Spaltenliste dort haette den bestehenden Backtest stillschweigend
    # verfaelscht. marktscan_alle_kandidaten liefert stattdessen ALLE
    # Einstufungen (kein_treffer/watchlist_wuerdig/kaufkandidat) inkl.
    # price_usd (Kurs zum Entdeckungszeitpunkt) - Grundlage fuer eine
    # Score-Schwellen-Kalibrierung (aktuell score_kaufkandidat_ab=70/
    # score_watchlist_wuerdig_ab=50, laut config.yaml VORLAEUFIG, nie
    # gegen Forward-Performance geprueft).
    # Nachtrag (2026-07-30, Nutzer-Hinweis "ungenutzte Daten, welche uns helfen"):
    # discovery_source/volume_24h_usd/change_24h_pct/signale_momentum_json (enthaelt
    # change_7d_pct + verlaengerungs_malus, siehe score_momentum()) werden pro
    # Kandidat-Zeile bereits seit Beginn gespeichert, waren hier aber nie exportiert -
    # Grundlage fuer die "Reifegrad"-Diskussion (Streak-Laenge/Verlangsamung/
    # Volumen-Trend als Erschoepfungssignal bei rasch gestiegenen Coins).
    # Nachtrag (2026-07-30, Erfolgsmessung Teil 2, siehe agent/krypto/
    # marktscan_backward_tracking.py): outcome_status/outcome_return_pct/
    # outcome_geprueft_am/mindestziel_usd fuer eine spaetere Erfolgsquote-
    # Validierung (analog zur Score-Schwellen-Kalibrierung oben).
    marktscan_alle_kandidaten = [
        row_to_dict(r) for r in conn.execute(
            "SELECT id, coingecko_id, symbol, discovered_at, discovery_source, score_gesamt, "
            "einstufung, price_usd, change_24h_pct, volume_24h_usd, market_cap_usd, "
            "signale_momentum_json, status, outcome_status, outcome_return_pct, "
            "outcome_geprueft_am, mindestziel_usd FROM marktscan_candidates ORDER BY discovered_at ASC"
        ).fetchall()
    ]
    # z3_status wird NICHT hier eingehaengt, sondern von main() auf die
    # oberste Ebene gehoben - ein Statuswert unter "rohdaten_fuer_backtest"
    # findet niemand, der ihn sucht (erster Einbau am 05.08. lag genau so
    # daneben). Die drei HISTORIEN bleiben hier: sie sind tatsaechlich
    # Backtest-Rohdaten.
    return {
        "_z3_status": z3_status,
        "_bewertungs_diagnose": bewertungs_diagnose,
        "_hedge_wirksamkeit": hedge_wirksamkeit,
        "hebel_triggers_kandidaten": hebel_triggers_kandidaten,
        "hebel_triggers_alle": hebel_triggers_alle,
        "portfolio_wert_historie": portfolio_wert_historie,
        "macro_historie": macro_historie,
        "oi_historie": oi_historie,
        "marktscan_kaufkandidaten": marktscan_kaufkandidaten,
        "marktscan_alle_kandidaten": marktscan_alle_kandidaten,
    }


def _hebel_faktensaetze(conn, je_zelle: int = 12, tage: int = 14) -> dict:
    """Echte `facts_json`-Saetze fuer den Regel-28-Test (2026-08-05).

    WOFUER. Am 31.07. kippt das Hebel-Verhalten binnen einer Stunde: vorher
    rund 50 HALTEN und 4 EROEFFNEN am Tag, danach rund 40 EROEFFNEN und 2
    HALTEN, bei 97 % SHORT-Anteil und um 10 Punkte hoeherer Konfidenz. Der
    Markt erklaert das nicht - der Indikatorsatz aus der Produktion zeigt an
    dem Tag keinen Bruch, und bei UNVERAENDERT nicht-bearischer Datenlage
    stieg der SHORT-Anteil von 5,2 % auf 69,9 %. Einzige Prompt-Aenderung im
    Deploy-Fenster davor ist Regel 28 (350918a, 31.07. 04:39 UTC), die
    verlangt, bei selbst gewaehltem HALTEN die Zonen auszufuellen, die man bei
    EROEFFNEN gewaehlt haette.

    WARUM DER HISTORISCHE BACKTEST DAS NICHT KLAEREN KANN: dort liegt die
    EROEFFNEN-Quote in ALLEN Armen bei 94-100 %. Der rekonstruierte
    Faktensatz ist zu duenn, um ueberhaupt ein HALTEN zu erzeugen - genau die
    Achse, um die es geht, ist gesaettigt. Mit den ECHTEN Faktensaetzen
    entfaellt dieses Problem: sie haben im Betrieb nachweislich HALTEN
    erzeugt.

    WARUM NICHT EINFACH IN _HEBEL_SIGNAL_SPALTEN: facts_json ist bewusst aus
    der Spaltenauswahl ausgeschlossen (siehe Kommentar dort) - ein Satz wiegt
    einige Kilobyte, ueber 1500 Signale waere das ein Vielfaches der
    restlichen Datei. Deshalb hier eine GESCHICHTETE Stichprobe statt aller
    Zeilen: je Tag und je action hoechstens `je_zelle` Saetze, und nur im
    Fenster um den Sprung.

    Die Schichtung ist nicht Kosmetik, sondern Voraussetzung des Tests: der
    entscheidende Arm braucht Faktensaetze, bei denen das Modell VOR dem
    31.07. selbst HALTEN gewaehlt hat. Eine unsortierte Stichprobe waere nach
    dem 31.07. fast leer an HALTEN (2 pro Tag) und davor fast leer an
    EROEFFNEN (4 pro Tag) - also genau dort duenn, wo gemessen werden soll.

    NACHTRAG 2026-08-06 - FENSTER ROLLIERT JETZT.
    Bis hierher stand das Fenster fest auf '2026-07-26'..'2026-08-05'. Das war
    fuer den Regel-28-Test richtig und ist es nach seinem Abschluss nicht mehr:
    ein festes Enddatum in der Vergangenheit heisst, dass JEDE kuenftige
    Prompt- oder Fakten-Aenderung in diesem Block unsichtbar bleibt. Genau das
    ist am 06.08. eingetreten - die drei neuen Fakt-Bloecke (kosten,
    ausstiegsregel, systemguete) waren in 0 von 177 Saetzen, und zwar nicht
    weil sie fehlten, sondern weil das Fenster vor ihrem Deploy endete. Die
    Verifikation lief dadurch ins Leere.

    Der R28-Test bleibt reproduzierbar: seine 104 vollstaendigen Antworten
    liegen in `data/regel28_echt_antworten.json`, und das damalige Fenster
    steht oben im Docstring.

    LEHRE, die ueber diese Funktion hinausgeht: ein Analyse-Export, der fuer
    EINE Fragestellung gebaut wurde, verfaellt still. Wer ihn danach zur
    Verifikation benutzt, misst das Fenster statt der Sache."""
    rows = conn.execute(
        "SELECT id, symbol, created_at, action, richtung, confidence_pct, "
        "regime, trigger_zweig, risk_veto_reason, facts_json "
        "FROM hebel_signals "
        "WHERE facts_json IS NOT NULL AND facts_json != '' "
        "  AND date(created_at) >= date('now', ?) "
        "ORDER BY created_at ASC",
        (f"-{int(tage)} days",),
    ).fetchall()

    je_gruppe: dict[tuple, list] = {}
    for r in rows:
        schluessel = (str(r["created_at"])[:10], str(r["action"] or "?"))
        je_gruppe.setdefault(schluessel, []).append(r)

    eintraege = []
    uebersprungen = 0
    for (tag, aktion), gruppe in sorted(je_gruppe.items()):
        # gleichmaessig ueber den Tag ziehen statt der ersten n - sonst
        # bestuende die Stichprobe nur aus dem Nacht-Batch
        schritt = max(1, len(gruppe) // je_zelle)
        gewaehlt = gruppe[::schritt][:je_zelle]
        uebersprungen += len(gruppe) - len(gewaehlt)
        for r in gewaehlt:
            eintraege.append({
                "id": r["id"], "symbol": r["symbol"], "created_at": r["created_at"],
                "action": r["action"], "richtung": r["richtung"],
                "confidence_pct": r["confidence_pct"], "regime": r["regime"],
                "trigger_zweig": r["trigger_zweig"],
                "risk_veto_reason": r["risk_veto_reason"],
                "facts_json": r["facts_json"],
            })

    # Welche Fakt-Bloecke kamen an welchem Tag tatsaechlich beim Modell an?
    # Bewusst ueber ALLE Zeilen des Fensters, nicht nur ueber die Stichprobe -
    # die Frage "ist der neue Fakt im Betrieb angekommen" darf nicht davon
    # abhaengen, ob die Schichtung den betreffenden Satz gezogen hat. Kostet
    # nur Schluesselnamen, kein facts_json.
    #
    # ZWEI EBENEN, NICHT NUR EINE (Nachtrag 2026-08-06, noch am Tag der
    # Einfuehrung): der erste Wurf zaehlte nur Top-Level-Bloecke - und hat
    # damit ausgerechnet den Fall nicht gesehen, der gerade verfolgt wurde.
    # `score_gesamt` liegt VERSCHACHTELT unter `trigger`, seine Entfernung war
    # im Zaehler also unsichtbar und ich haette sie faelschlich als "schon
    # erledigt" gelesen. Unterschluessel laufen als "eltern.kind".
    bloecke_je_tag: dict[str, dict[str, int]] = {}
    for r in rows:
        tag = str(r["created_at"])[:10]
        eimer = bloecke_je_tag.setdefault(tag, {})
        eimer["_faktensaetze"] = eimer.get("_faktensaetze", 0) + 1
        try:
            fakten = json.loads(r["facts_json"])
            for schluessel, wert in fakten.items():
                eimer[schluessel] = eimer.get(schluessel, 0) + 1
                if isinstance(wert, dict):
                    for unter in wert:
                        pfad = f"{schluessel}.{unter}"
                        eimer[pfad] = eimer.get(pfad, 0) + 1
        except Exception:
            eimer["_unlesbar"] = eimer.get("_unlesbar", 0) + 1

    groesse = sum(len(e["facts_json"] or "") for e in eintraege)
    return {
        "hinweis": f"Geschichtete Stichprobe je Tag x action, rollierendes Fenster "
                   f"der letzten {tage} Tage (seit 2026-08-06; davor fest "
                   f"26.07.-05.08. fuer den Regel-28-Test). "
                   f"`bloecke_je_tag` zaehlt ueber ALLE Zeilen des Fensters und "
                   f"beantwortet, ob ein neuer Fakt-Block im Betrieb ankommt.",
        "fenster_tage": tage,
        "je_zelle": je_zelle,
        "anzahl": len(eintraege),
        "nicht_gezogen": uebersprungen,
        "groesse_facts_json_bytes": groesse,
        "belegung": {f"{tag} {aktion}": len(g) for (tag, aktion), g in sorted(je_gruppe.items())},
        "bloecke_je_tag": dict(sorted(bloecke_je_tag.items())),
        "eintraege": eintraege,
    }


def _preishistorie_ueberholte_symbole(conn) -> dict:
    """Neu (2026-07-22, siehe Modul-Docstring-Nachtrag) - Grundlage fuer
    backtest_ueberholt_erkennung.py: liefert die echte Kurshistorie fuer
    genau die Symbole, deren Signal-Historie mindestens einen 'ueberholt_
    durch_neuere_analyse'-Ausgang enthaelt. Der Backtest prueft rueckwirkend,
    ob dieses Signal unter den geplanten neuen Gates (Mindestbeobachtung +
    Zonen-Reaffirmation) weiter offen geblieben waere - und falls ja, ob es
    seither TP/SL erreicht haette."""
    hebel_symbole = {
        r["symbol"] for r in conn.execute(
            "SELECT DISTINCT symbol FROM hebel_signals WHERE outcome_status = 'ueberholt_durch_neuere_analyse'"
        ).fetchall()
    }
    spot_symbole = {
        r["symbol"] for r in conn.execute(
            "SELECT DISTINCT symbol FROM signals WHERE outcome_status = 'ueberholt_durch_neuere_analyse'"
        ).fetchall()
    }
    alle_symbole = sorted(hebel_symbole | spot_symbole)
    preishistorie = {
        symbol: [
            row_to_dict(r) for r in conn.execute(
                "SELECT * FROM price_history_ohlc WHERE symbol = ? ORDER BY date ASC", (symbol,)
            ).fetchall()
        ]
        for symbol in alle_symbole
    }
    return {"symbole": alle_symbole, "preishistorie_je_symbol": preishistorie}


def _preishistorie_signal_symbole(conn, vorlauf_tage: int = 60) -> dict:
    """Neu (2026-08-02, Maßnahme 3 der Dead-Loop-Synthese): OHLC-Reihen fuer
    ALLE Symbole, zu denen es ueberhaupt Signale gibt - nicht nur fuer die
    'ueberholten' wie _preishistorie_ueberholte_symbole().

    Anlass: die rueckwirkende Nachrechnung deterministischer Indikatoren
    (ADX/Choppiness) ueber bereits aufgeloeste Signale scheiterte nicht an
    fehlenden Daten, sondern daran, dass der Export sie nicht mitnahm - von
    32 Hebel-Signal-Symbolen waren nur 18 enthalten, und ausgerechnet die
    aktiven (SOL, NEAR, AVAX, APT, RENDER, SEI, TAO ...) fehlten. Die
    'ueberholt'-Auswahl ist fuer diese Frage zusaetzlich verzerrt: sie
    enthaelt per Konstruktion nur Symbole mit haeufigen Neuanalysen.

    Bewusst zeitlich begrenzt statt voller Historie: ab dem aeltesten Signal
    minus `vorlauf_tage` (Indikator-Vorlauf, 60 Tage decken auch 50er-Fenster
    ab). Volle Historie ueber ~60 Symbole wuerde den Export vervielfachen,
    ohne fuer diese Frage etwas beizutragen - das Nach-Signal-Fenster ist
    automatisch enthalten, weil bis heute exportiert wird.
    """
    grenzen = conn.execute(
        "SELECT MIN(d) AS von FROM ("
        "  SELECT MIN(created_at) AS d FROM hebel_signals"
        "  UNION ALL SELECT MIN(created_at) FROM signals)"
    ).fetchone()
    aeltestes = (grenzen["von"] or "")[:10]
    if not aeltestes:
        return {"symbole": [], "ab_datum": None, "preishistorie_je_symbol": {}}

    ab = (datetime.fromisoformat(aeltestes) - timedelta(days=vorlauf_tage)).strftime("%Y-%m-%d")

    symbole = sorted({
        r["symbol"] for r in conn.execute(
            "SELECT DISTINCT symbol FROM hebel_signals"
            " UNION SELECT DISTINCT symbol FROM signals"
        ).fetchall() if r["symbol"]
    })
    preishistorie = {
        symbol: [
            row_to_dict(r) for r in conn.execute(
                "SELECT * FROM price_history_ohlc WHERE symbol = ? AND date >= ?"
                " ORDER BY date ASC", (symbol, ab)
            ).fetchall()
        ]
        for symbol in symbole
    }
    ohne_daten = sorted(s for s, v in preishistorie.items() if not v)
    return {
        "symbole": symbole,
        "ab_datum": ab,
        "vorlauf_tage": vorlauf_tage,
        "symbole_ohne_ohlc": ohne_daten,
        "preishistorie_je_symbol": preishistorie,
    }


def _ohlc_aktualitaet_je_symbol(conn) -> dict:
    """Neu (2026-07-30, siehe Test_und_Verifikationsmethodik.md Abschnitt 2.1a) -
    MAX(date)/Anzahl Zeilen je Symbol in price_history_ohlc UEBER DIE GESAMTE
    Watchlist (nicht nur ueberholte Symbole wie _preishistorie_ueberholte_
    symbole() oder einzelne deep_dive-Symbole) - Grundlage fuer eine
    Veraltungs-Pruefung, ausgeloest durch einen auf dem Desktop gefundenen
    ATR-Perzentil-Plausibilitaetsfund (Werte blieben ueber 5 Tage identisch,
    Ursache: price_history_ohlc fuer mehrere Symbole seit 11 Tagen nicht
    aktualisiert)."""
    rows = conn.execute(
        "SELECT symbol, COUNT(*) AS anzahl, MIN(date) AS von, MAX(date) AS bis "
        "FROM price_history_ohlc GROUP BY symbol ORDER BY bis ASC"
    ).fetchall()
    # WAEHRUNG UND HERKUNFT dazu (2026-08-06). Ohne die Waehrung war nicht
    # sichtbar, dass die Nicht-Krypto-Symbole nur EINE Seite fuehren (OD7C/PLTR
    # nur USD, X136/CEBS nur EUR) - genau der Grund, warum sie bei kaputter
    # FX-Ableitung geschlossen aus der Portfolio-Bewertung fielen. Ohne `quelle`
    # waere eine rekonstruierte Reihe im Export von einer gemessenen nicht zu
    # unterscheiden, und die Rekonstruktion nicht verifizierbar.
    je_reihe = conn.execute(
        "SELECT symbol, currency, quelle, COUNT(*) AS anzahl, MIN(date) AS von, "
        "MAX(date) AS bis FROM price_history_ohlc "
        "GROUP BY symbol, currency, quelle ORDER BY symbol, currency"
    ).fetchall()
    rekonstruiert = conn.execute(
        "SELECT symbol, currency, COUNT(*) AS anzahl, MAX(date) AS bis "
        "FROM price_history_ohlc WHERE quelle = 'rekonstruiert' "
        "GROUP BY symbol, currency ORDER BY symbol"
    ).fetchall()
    return {
        "symbole": [row_to_dict(r) for r in rows],
        "je_symbol_waehrung_quelle": [row_to_dict(r) for r in je_reihe],
        "rekonstruierte_reihen": [row_to_dict(r) for r in rekonstruiert],
    }


def _hedge_wirksamkeit(conn) -> dict:
    """Hat die Absicherung den Rueckschlag gedaempft? (2026-08-07, W1)

    Fenster wie bei Z-3: 90 Tage. Kuerzer waere fuer eine Drawdown-Aussage zu
    wenig, laenger vermischt Zeitraeume mit und ohne Hedge-Position."""
    from agent.portfolio_historie import compute_hedge_wirksamkeit
    from datetime import datetime, timedelta, timezone

    ab = (datetime.now(timezone.utc).date() - timedelta(days=90)).isoformat()
    return compute_hedge_wirksamkeit(
        conn, ab_datum=ab, watchlist=config_module.get_watchlist())


def _themenfeld_erfolg(conn) -> dict:
    """Traf die Richtung der These? (2026-08-07, Schritt 5 / G-2)

    NICHT die Systemguete je Hauptgruppe: von 101 aufgeloesten Signalen gehoert
    keines zu einem Themenfeld, die Tabelle waere leer. Siehe
    agent/themenfeld_erfolg.py fuer die Herleitung."""
    from agent.themenfeld_erfolg import compute_themenfeld_erfolg
    return compute_themenfeld_erfolg(conn)


def _wartende_themen_vorschlaege(conn) -> dict:
    """Welche Themen-Vorschlaege warten, und wann werden sie reif? (2026-08-07, S-3)

    ANLASS. Am 07.08. standen 14 von 16 Vorschlaegen auf "beobachtung" - und aus
    dem Export war nicht ablesbar, dass darunter ein KI-Vorschlag seit dem
    25.07. laeuft und in 18 Tagen reif wird. Die Statusverteilung allein
    ("14 beobachtung") sagt genau nichts ueber den Vorlauf.

    Die zweite Zahl ist die wichtigere: `engpass_anzahl` sagt, wie viele
    Kandidaten am SELBEN Tag reif werden. Uebersteigt sie das freie Budget,
    entscheidet die Gleichzeitigkeits-Moderation - und das gehoert mit Vorlauf
    gesehen, nicht am Tag selbst."""
    from agent.kategorie_vorschlaege import wartende_vorschlaege
    return wartende_vorschlaege(conn)


def _bewertungs_diagnose(conn) -> dict:
    """Je gehaltenes Symbol: kam ein Kurs zustande, und wenn nein - warum nicht?

    Neu 2026-08-06. Der Portfolio-Wert-Job meldete "19 Symbole ohne Kurs", und
    aus dem Export war nicht rekonstruierbar, welche das waren. Die Ursache lag
    in zwei Defekten, die sich gegenseitig verdeckten: die FX-Ableitung wurde an
    87 von 91 Tagen verworfen (Spannweite statt Interquartilsabstand), wodurch
    alle NUR-USD-Symbole aus der Bewertung fielen - und darunter lag ein zweiter
    Fehler, die Futures-Historie unter dem ETC-Symbol (OD7H mit 4.215,90 USD
    statt 18,22 EUR).

    Diese Sektion macht beide Ebenen sichtbar: fx_tage_verworfen zeigt Ebene 1,
    reihen_verworfen die Plausibilitaetspruefung, und je Symbol steht, ob der
    Kurs direkt in EUR vorlag, ueber den Wechselkurs kam oder ganz fehlte.
    """
    from agent.portfolio_historie import rekonstruiere_stichtag
    from datetime import datetime, timedelta, timezone

    ab = (datetime.now(timezone.utc).date() - timedelta(days=90)).isoformat()
    erg = rekonstruiere_stichtag(conn, ab_datum=ab, watchlist=config_module.get_watchlist())
    letzter = erg.tageswerte[-1] if erg.tageswerte else None
    return {
        "ab_datum": ab,
        "letzter_tag": letzter[0] if letzter else None,
        "letzter_wert_eur": round(letzter[1], 2) if letzter else None,
        "symbole_gesamt": letzter[2] if letzter else 0,
        "symbole_ohne_kurs": letzter[3] if letzter else 0,
        "fx_tage_verworfen_anzahl": len(erg.fx_tage_verworfen),
        "fx_tage_verworfen": erg.fx_tage_verworfen[-10:],
        "reihen_verworfen": erg.reihen_verworfen,
        "je_symbol": [
            {"symbol": d.symbol, "menge": d.menge, "tage_direkt_eur": d.tage_direkt_eur,
             "tage_ueber_fx": d.tage_ueber_fx, "tage_ohne_kurs": d.tage_ohne_kurs,
             "letzter_kurs_eur": d.letzter_kurs_eur, "problemfall": d.ist_problemfall}
            for d in erg.symbol_diagnosen
        ],
    }


def _coingecko_kontingent(conn) -> dict:
    """Neu (2026-08-01, Nutzer-Fund "Tagesverbrauch duerfte zu hoch sein") -
    bisheriger blinder Fleck: die api_call_kontingent[_taeglich]-Tabellen
    (siehe [[project_coingecko_kontingent_tracking]], Tageszaehler seit
    Schritt 3 der Spot-Verkaufs-Luecke-Roadmap) wurden bisher NUR live auf
    der Remote-Statusseite angezeigt, nie hierher exportiert - eine
    Verbrauchsanalyse musste bislang muehsam aus dem rohen Log rekonstruiert
    werden. `taeglich_verlauf` liefert die volle Tageshistorie (nicht nur
    "heute" wie db.get_api_call_counter_taeglich()), damit Trends ueber
    mehrere Tage sichtbar werden, sobald genug Tage vorliegen."""
    monat = db.aktueller_monat_utc()
    monatliches_kontingent = db.get_api_call_counter(conn, "coingecko", monat)
    taeglich_rows = conn.execute(
        "SELECT tag, anzahl FROM api_call_kontingent_taeglich WHERE source = 'coingecko' ORDER BY tag ASC"
    ).fetchall()
    return {
        "monat": monat,
        "monatliches_kontingent": monatliches_kontingent,
        "taeglich_verlauf": [row_to_dict(r) for r in taeglich_rows],
    }


# Spalten, die ABSICHTLICH nicht exportiert werden. Wer hier etwas eintraegt,
# trifft eine Entscheidung; wer es vergisst, wird von `_spaltendrift()`
# erinnert. Genau diese Unterscheidung war bis zum 10.08. verwischt.
_BEWUSST_OHNE = ("facts_json", "raw_response", "long_reasoning_")

# Tabellen, die bewusst nicht als Ganzes exportiert werden, mit Grund.
_TABELLEN_OHNE = {
    "price_cache": "120k+ Zeilen Rohcache - Volumen ohne Diagnosewert",
    "groq_exhaustion_status": "Groq ist aus dem Projekt entfernt (Memory "
                              "project_groq_historie) - tote Tabelle",
    "api_call_kontingent_warnung_gesendet": "reine Entprellung der Warnmails",
    "meta": "Schemaversion - steht bereits in den Metadaten des Exports",
}


# Ab wann eine Fremdreihe als veraltet gilt. Der Job laeuft taeglich; zwei
# Tage Puffer decken einen verpassten Lauf ab, ohne bei jedem Ausfall zu
# schreien.
_REIHE_VERALTET_STUNDEN = 48.0


# Ab welcher Stille eine Luecke gezaehlt wird.
#
# ⚠️⚠️ BIS 14.09.2026 STAND HIER 8 - mit der Begruendung ,der dichteste Takt
# ist 15 Minuten, acht sind grosszuegig'. Das ist UMGEKEHRT gedacht: laufen
# alle dichten Jobs im 15-Minuten-Takt, schweigt das Log ZWISCHEN zwei Laeufen
# bis zu 15 Minuten - und jede dieser Pausen zaehlte als Ausfall. Der Export
# vom 14.09. meldete ,85,5 %% Ausfall, 61,4 von 71,7 Stunden fehlen', obwohl
# die App vom 13.09. 06:00 bis 14.09. 20:00 ohne eine einzige Luecke ueber
# 15 Minuten lief (laengste 13,1 min). Befund 2.454-laufzeit.
#
# HERLEITUNG DER 20: dichtester Takt 15 Minuten (refresh_prices,
# hebel_screening, terminmarkt, staleness_watchdog) plus 5 Minuten fuer
# gestaffelte Starts und lange Laeufe. Am Notebook-Log 11.-14.09. liegt
# zwischen 15 und 20 Minuten KEINE Luecke - die Grenze trennt sauber.
_LUECKE_AB_MINUTEN = 20.0


def _joblaeufe(conn) -> dict:
    """Wann lief welcher taegliche Job zuletzt? (2026-08-17)

    WOZU. `job_laeufe` traegt der Nachholer, der am 16.08. gebaut wurde: fuenf
    taegliche Cronjobs waren in 48 Stunden VIERMAL gelaufen statt achtmal,
    weil die App zu den Cron-Zeiten nicht lief. Der Nachholer merkt sich den
    letzten Lauf und holt ihn beim naechsten Start nach.

    OHNE DIESEN ABSCHNITT IST ER UNSICHTBAR. Die Selbstpruefung des Exports
    meldete die Tabelle seit dem 16.08. unter `nicht_erwaehnt` - genau dafuer
    gibt es sie.

    Gemeinsam mit `laufzeit` beantwortet das die Betriebsfrage: die eine Zahl
    sagt, ob die App lief, diese sagt, ob die Arbeit trotzdem getan wurde."""
    vorhanden = {r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")}
    if "job_laeufe" not in vorhanden:
        return {"tabelle_fehlt": True,
                "hinweis": "Datei von vor dem 16.08. - den Nachholer gab es noch nicht"}
    zeilen = []
    for r in conn.execute("SELECT job_id, zuletzt_am FROM job_laeufe "
                          "ORDER BY job_id"):
        eintrag = {"job_id": r[0], "zuletzt": r[1]}
        try:
            gestempelt = datetime.fromisoformat(str(r[1]))
            if gestempelt.tzinfo is None:
                gestempelt = gestempelt.replace(tzinfo=timezone.utc)
            eintrag["alter_stunden"] = round(
                (datetime.now(timezone.utc) - gestempelt).total_seconds() / 3600.0, 1)
        except (TypeError, ValueError):
            eintrag["alter_stunden"] = None
        zeilen.append(eintrag)
    # UEBER 26 STUNDEN heisst: ein taeglicher Lauf ist ausgefallen UND der
    # Nachholer hat ihn nicht geholt. Zwei Stunden Puffer auf den Tagestakt.
    _wiederkehrend = [z for z in zeilen if ":" not in str(z["job_id"])]
    _einmal = [z for z in zeilen if ":" in str(z["job_id"])]
    return {"jobs": _wiederkehrend,
            "ueberfaellig": [z["job_id"] for z in _wiederkehrend
                             if (z.get("alter_stunden") or 0) > 26],
            # EINMAL-MARKEN, keine Jobs: die Hebelfuehrung haelt hier fest,
            # welche Lage sie an welchem Tag schon gemeldet hat (H-4). Sie
            # kehren nie wieder und waeren als ,ueberfaellig' eine
            # Falschmeldung - gezaehlt werden sie trotzdem, sie sind der
            # Beleg, DASS die Fuehrung gemeldet hat.
            "einmal_marken": {"anzahl": len(_einmal),
                              "juengste": sorted(
                                  (z["job_id"] for z in _einmal),
                                  reverse=True)[:10]}}


def _laufzeit(logzeilen: list) -> dict:
    """Wie lange lief die App wirklich? (2026-08-17)

    WOZU. Die Ausfallzeit stand seit Tagen als offener Punkt in der Liste - mit
    einer Zahl, die einmal von Hand ausgerechnet wurde und danach niemand mehr
    nachgerechnet hat. Sie war zu niedrig: gemessen ueber 57,6 Stunden fehlten
    **41 Stunden**, nicht die Haelfte davon.

    WARUM DAS DIE WICHTIGSTE BETRIEBSZAHL IST. Ein Signalsystem, das zwei von
    drei Stunden nicht laeuft, verpasst nicht zwei Drittel der Gelegenheiten -
    es verpasst sie unsystematisch, und jede Messung darauf hat eine Luecke,
    die niemand im Ergebnis sieht. Die Trichterzahlen sagen, WO die Kette
    verliert; diese Zahl sagt, ob sie ueberhaupt gelaufen ist.

    NICHT die Zahl der Neustarts. Die ist irrefuehrend - an Entwicklungstagen
    startet der Nutzer die App zehnmal, und das ist kein Ausfall. Gezaehlt wird
    die STILLE zwischen zwei Logzeilen.

    ⚠️ SIE MISST NUR, WAS IM LOG STEHT. Laeuft die App und schreibt nichts,
    zaehlt das als Luecke - bei einem dichtesten Takt von 15 Minuten ist das
    unwahrscheinlich, aber es ist eine Naeherung und keine Betriebszeitmessung
    des Betriebssystems."""
    stempel = sorted({m.group(1) for z in logzeilen
                      if (m := re.match(r"(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d)",
                                        str(z).strip().strip('"')))})
    if len(stempel) < 2:
        return {"nicht_messbar": "zu wenige Logzeilen mit Zeitstempel"}
    anfang = datetime.fromisoformat(stempel[0])
    ende = datetime.fromisoformat(stempel[-1])
    fenster_min = (ende - anfang).total_seconds() / 60.0
    luecken = []
    for a, b in zip(stempel, stempel[1:]):
        d = (datetime.fromisoformat(b) - datetime.fromisoformat(a)).total_seconds() / 60.0
        if d > _LUECKE_AB_MINUTEN:
            luecken.append({"von": a, "bis": b, "stunden": round(d / 60.0, 2)})
    fehlend = sum(l["stunden"] for l in luecken)
    return {
        "fenster_stunden": round(fenster_min / 60.0, 1),
        "fehlende_stunden": round(fehlend, 1),
        "ausfall_prozent": (round(100.0 * fehlend * 60.0 / fenster_min, 1)
                            if fenster_min else None),
        "luecken_gesamt": len(luecken),
        "laengste": sorted(luecken, key=lambda x: -x["stunden"])[:10],
        "schwelle_minuten": _LUECKE_AB_MINUTEN,
    }


def _datenfrische(conn) -> dict:
    """Wie alt sind die Fakten, mit denen geurteilt wird? (17.08.2026)

    DER ANLASS. `_externe_reihen` deckt die Fremdquellen der Rolle G ab -
    und nur die. Am 17.08. stellte sich heraus, dass die drei Nicht-Kurs-
    Fakten der ROLLE A seit dem 12.08. stillstanden: sie kamen aus zwei
    Skripten von Hand, kein Job frischte sie auf. Kein Abschnitt des
    Exports haette das gezeigt.

    Dieser Abschnitt prueft alle zwoelf Quellen aus `agent/datenfrische.py`
    ueber alle drei Rollen - Registratur und Schwellen stehen dort, nicht
    hier. Zwei Definitionen desselben Begriffs sind in diesem Projekt schon
    einmal auseinandergelaufen (Umbauplan 70.4).

    ⚠️ AUCH DER EXPORTEUR HAT DIE REGISTRATUR NICHT ZU KENNEN. Faellt der
    Import aus, weil die Datei aus einer aelteren Fassung stammt, steht das
    hier als Befund - nicht als leerer Abschnitt."""
    try:
        from agent import datenfrische as _df
    except Exception as exc:                                 # noqa: BLE001
        return {"nicht_verfuegbar": f"agent/datenfrische.py fehlt: {exc}"}
    zeilen = _df.pruefe(conn)
    schlecht = _df.auffaellig(zeilen)
    return {
        "quellen": zeilen,
        "auffaellig": [f"{z['quelle']} [{z['urteil']}] Daten {z['datenstand']} "
                       f"({z['datenalter_tage']} T), Abruf "
                       f"{str(z['abrufstand'] or '-')[:10]} "
                       f"({z['abrufalter_tage']} T)"
                       # JE WERT (15.09.2026, 2.453-kursreihe): welche Reihen
                       # stehen - sonst sagt die Zeile nur ,werte'.
                       + (" - " + ", ".join(
                           f"{v['symbol']} {v['stand']} ({v['alter']} {v['einheit']})"
                           for v in z.get("veraltete_werte") or [])
                          if z.get("veraltete_werte") else "")
                       for z in schlecht],
        "anzahl_geprueft": len(zeilen),
        "anzahl_auffaellig": len(schlecht),
        # Je Rolle, weil die Folge davon abhaengt: eine tote Quelle der
        # Rolle A trifft JEDES Urteil ueber das Lagebild, eine der Rolle G
        # nur die Gegenpruefung einer Gruppe.
        "auffaellig_je_rolle": {
            r: sorted(z["quelle"] for z in schlecht if z["rolle"] == r)
            for r in sorted({z["rolle"] for z in schlecht})},
        "max_abrufalter_tage": _df.MAX_ABRUFALTER_TAGE,
    }


def _terminmarkt_und_umlaufmenge(conn) -> dict:
    """Terminmarkt je Wert, was die Kette davon liest, und die Umlaufmenge (14.09.2026).

    ⚠️⚠️⚠️ DER ANLASS - Befund 2.452. Seit dem 12.09. schrieb niemand mehr
    `open_interest_snapshot`, bei 13 Werten schon seit Juli. Der Export zeigte
    das NICHT: `oi_historie` sind rohe Zeilen (336.000 sehen gesund aus), und
    `datenfrische` prueft die Tabelle als Ganzes - solange irgendein Wert frisch
    ist, bleibt jeder eingefrorene unsichtbar. Nutzervorgabe 14.09.: die
    Standardpruefung des Notebooks muss die Reparatur (Schritt 54) und die
    Umlaufmenge (2.453-turnover-gebaut) mitpruefen.

    DREI FRAGEN, jede an der Stelle beantwortet, an der sie im Betrieb entsteht:

        sammlung   hat der Job `terminmarkt` geschrieben - je Wert, nicht je
                   Tabelle (`terminmarkt_sammlung.frische`, dieselbe Pruefung,
                   die im Betrieb mailt; hier OHNE App-Start-Bezug, also das
                   reine Alter)
        leser      was bekommen Rolle BC und G wirklich - frische Zahl,
                   ,veraltet' (aelter als 2 h), ,nie' oder ,nicht bei Binance'
                   (`positionierung` liest OI nur von dort, 2.452-boerse)
        umlauf     findet `marktrang.umlaufmengen` den Nenner fuer turnover

    NUR LESEND und OHNE NETZ: `positionierung.lage` wird ohne Assetklasse
    gerufen - mit `krypto` holte sie den Boersenfluss aus dem Netz."""
    try:
        import config as _cfg
        from agent import marktrang as _MR
        from agent import positionierung as _PO
        from agent import terminmarkt_sammlung as _TS
    except Exception as exc:                                 # noqa: BLE001
        return {"nicht_verfuegbar": f"{type(exc).__name__}: {exc}"}

    jetzt = datetime.now(timezone.utc)
    aus: dict = {"stand": jetzt.isoformat(timespec="seconds"),
                 "lesegrenze_stunden": _PO.LESEGRENZE_STUNDEN,
                 "meldegrenze_stunden": _TS.MELDEGRENZE_STUNDEN,
                 "einzelwert_grenze_stunden": _TS.EINZELWERT_GRENZE_STUNDEN}
    auffaellig: list[str] = []

    # ---- sammlung ----------------------------------------------------------
    werte = _TS.werte_der_kette(_cfg.get_watchlist())
    symbole = [a.symbol for a in werte]
    befund = _TS.frische(conn, symbole, jetzt=jetzt)
    grenze30 = (jetzt - timedelta(minutes=30)).isoformat()
    frisch30 = conn.execute(
        "SELECT COUNT(DISTINCT symbol) FROM open_interest_snapshot "
        "WHERE fetched_at >= ?", (grenze30,)).fetchone()[0]
    aus["sammlung"] = {
        "kryptowerte_der_kette": len(symbole),
        "werte_mit_zeile_letzte_30_min": frisch30,
        "juengste_zeile": befund["neueste"].isoformat() if befund["neueste"] else None,
        "gesamt_stunden": (round(befund["gesamt_stunden"], 2)
                           if befund["gesamt_stunden"] is not None else None),
        "gesamtausfall": befund["gesamt"],
        "einzeln_ueber_24h": [{"symbol": e["symbol"],
                               "stand": e["stand"].isoformat(),
                               "stunden": round(e["stunden"], 1)}
                              for e in befund["einzeln"]],
        "nie": befund["nie"],
    }
    if befund["gesamt"]:
        auffaellig.append("Terminmarkt: seit %.1f h keine neue Zeile - GESAMTAUSFALL"
                          % (befund["gesamt_stunden"] or 0))
    elif frisch30 < 35:
        auffaellig.append("Terminmarkt: nur %d Werte mit Zeile in 30 Minuten "
                          "(erwartet rund 39)" % frisch30)
    if befund["einzeln"]:
        auffaellig.append("Terminmarkt: %d Werte seit ueber 24 h ohne Zeile: %s"
                          % (len(befund["einzeln"]),
                             ", ".join(e["symbol"] for e in befund["einzeln"])))

    # ---- leser ---------------------------------------------------------------
    je_wert = []
    zaehler: dict = {}
    for sym in symbole:
        try:
            lage = _PO.lage(conn, sym, instrument="spot", jetzt=jetzt)
        except Exception as exc:                             # noqa: BLE001
            je_wert.append({"symbol": sym, "leser": "fehler",
                            "grund": f"{type(exc).__name__}: {exc}"})
            zaehler["fehler"] = zaehler.get("fehler", 0) + 1
            continue
        if lage.get("veraltet"):
            art = "veraltet"
        elif lage.get("oi_jetzt") is not None:
            art = "frisch"
        elif sym in befund["nie"]:
            art = "nie"
        else:
            art = "nicht_bei_binance"
        zaehler[art] = zaehler.get(art, 0) + 1
        je_wert.append({
            "symbol": sym, "leser": art,
            "oi_aenderung_pct": lage.get("oi_aenderung_pct"),
            "oi_ohne_vergleich": bool(lage.get("oi_ohne_vergleich")),
            "funding_n": lage.get("funding_n"),
            "funding_perzentil": lage.get("funding_perzentil"),
            "long_n": lage.get("long_n"),
            "veraltet": lage.get("veraltet") or [],
        })
    aus["leser"] = {"zaehlung": zaehler, "je_wert": je_wert}
    if zaehler.get("veraltet"):
        auffaellig.append("Leser: %d Werte bekommen ,keine aktuelle Angabe': %s"
                          % (zaehler["veraltet"], ", ".join(
                              w["symbol"] for w in je_wert if w["leser"] == "veraltet")))
    if zaehler.get("fehler"):
        auffaellig.append("Leser: %d Werte mit Fehler" % zaehler["fehler"])

    # ---- umlauf --------------------------------------------------------------
    try:
        basis = _MR.messbasis("turnover")
        menge = _MR.umlaufmengen(db_pfad=db.DB_PATH)
        z = conn.execute(
            "SELECT COUNT(DISTINCT schluessel), MAX(datum), MAX(geholt_am) "
            "FROM externe_reihe WHERE quelle = ?", (_MR.SPLYCUR_QUELLE,)).fetchone()
        aus["umlaufmenge"] = {
            "messbasis_turnover": len(basis),
            "werte_in_betriebsdatenbank": z[0] or 0,
            "datenstand": z[1], "zuletzt_geholt": z[2],
            "findet_umlaufmengen": len(menge),
            "ohne_nenner": sorted(set(basis) - set(menge)),
        }
        if len(menge) < 55:
            auffaellig.append("Umlaufmenge: marktrang findet nur %d Werte - "
                              "turnover faellt fuer den Rest aus" % len(menge))
    except Exception as exc:                                 # noqa: BLE001
        aus["umlaufmenge"] = {"nicht_verfuegbar": f"{type(exc).__name__}: {exc}"}
        auffaellig.append(f"Umlaufmenge nicht pruefbar: {type(exc).__name__}")

    # ---- ⚠️⚠️ DER ZWEITE NENNER (22.09.2026, S4/T7) -----------------------
    #
    # `data/umlaufmenge_cg.db` steht in `.gitignore` - ein Pull bringt sie
    # NICHT ans Notebook, sie kommt per USB. Der Export muss deshalb sagen,
    # ob sie DORT ueberhaupt liegt, wie frisch sie ist und ob sie die
    # Buendelfaktor-Marke traegt. Ohne diese drei Angaben wuerde ein
    # Umschalten am Notebook blind passieren.
    #
    # ⚠️ Er meldet auch, solange `umschlag_frei` NICHT live ist - genau
    # dann braucht man die Angabe, um zu entscheiden, ob man umschalten
    # kann.
    try:
        import sqlite3 as _sq3
        _ffd = getattr(_MR, "FREEFLOAT_DATEI", "data/umlaufmenge_cg.db")
        _ff = {"datei": _ffd, "live": _MR.live_groesse() == "umschlag_frei",
               "vorhanden": os.path.exists(_ffd)}
        if _ff["vorhanden"]:
            _ff["buendelmarke"] = _MR.buendelfaktor_stand(_ffd)
            _c = _sq3.connect("file:%s?mode=ro" % _ffd, uri=True)
            try:
                _r = _c.execute(
                    "SELECT COUNT(DISTINCT symbol), MAX(datum) "
                    "FROM umlaufmenge").fetchone()
                _ff["symbole"], _ff["datenstand"] = _r[0] or 0, _r[1]
                _ff["zuordnung_symbole"] = _c.execute(
                    "SELECT COUNT(*) FROM abruf_symbol").fetchone()[0]
            finally:
                _c.close()
            try:
                _ff["findet_mengen"] = len(_MR.umlaufmengen_frei())
            except Exception as _e2:                         # noqa: BLE001
                _ff["findet_mengen"] = 0
                _ff["riegel"] = f"{type(_e2).__name__}: {_e2}"
            if not _ff.get("buendelmarke"):
                auffaellig.append(
                    "Freier Umlauf: keine Buendelfaktor-Marke - der Riegel "
                    "laesst die Datei nicht durch. Abhilfe: "
                    "`python hole_umlaufmenge_cg.py --taeglich`")
            elif not _ff.get("findet_mengen"):
                auffaellig.append(
                    "Freier Umlauf: 0 frische Mengen (Stand %s) - der "
                    "Tagesjob laeuft nicht" % _ff.get("datenstand"))
        elif _ff["live"]:
            auffaellig.append(
                "Freier Umlauf ist LIVE, aber %s fehlt - turnover faellt "
                "komplett aus. Die Datei kommt per USB (Umbaukonzept T7)"
                % _ffd)
        # E-212 P-b (01.12.2026): nur Tageswert - Schalter, Zeilen, aeltester Tag, Zusatz und Verwaesserungsablage (Nachweis K-UML-1)
        try:
            import agent.umlauf_cache as _UC
            _ff["e212"] = _UC.stand(_ffd, os.path.dirname(os.path.abspath(_ffd)))
            from api.bitpanda_kurse import ist_betriebsgeraet as _ibg212
            if not _ff["e212"].get("verlauf_an") and not _ff["e212"].get("betriebskopie") and _ibg212(os.path.dirname(os.path.abspath(_ffd))):
                auffaellig.append("Umlauf E-212: am Betriebsgeraet traegt %s keine Marke _nur_betrieb - wird nicht gekuerzt" % _ffd)
            if not _ff["e212"].get("verlauf_an") and _ff["e212"].get("sicherungen"):
                auffaellig.append("Umlauf E-212: Sicherungen mit Historie liegen noch daneben: %s" % ", ".join(_ff["e212"]["sicherungen"]))
            if not _ff["e212"].get("verlauf_an") and _ff["e212"].get("betriebskopie") and (
                    (_ff["e212"].get("zeilen") or 0) > (_ff["e212"].get("symbole") or 0)
                    or _ff["e212"].get("umlaufmenge_zusatz") or _ff["e212"].get("verw_universum")):
                auffaellig.append(
                    "Umlauf E-212: Verlauf aus, aber die Betriebskopie haelt noch mehr als den "
                    "Tageswert (%s) - der Job externe_reihen kuerzt nicht" % (
                        {k: _ff["e212"].get(k) for k in ("zeilen", "symbole", "umlaufmenge_zusatz", "verw_universum")}))
        except Exception as _e3:                             # noqa: BLE001
            _ff["e212"] = {"fehler": f"{type(_e3).__name__}: {_e3}"}
        aus["freier_umlauf"] = _ff
        # E-214 B1 (02.12.2026): CoinGecko-Kurshistorie aus - price_history muss am Betriebsgeraet leer sein (Nachweis K-KH-1)
        try:
            import api.history as _AH214
            from api.bitpanda_kurse import ist_betriebsgeraet as _ibg214
            aus["kurshistorie_e214"] = _AH214.stand(conn)
            if not aus["kurshistorie_e214"]["aktiv"] and aus["kurshistorie_e214"]["zeilen"] and _ibg214():
                auffaellig.append("Kurs-Historie E-214: Schalter aus, aber price_history haelt noch %d Zeilen (juengster %s) - "
                                  "der Job refresh_history leert nicht" % (aus["kurshistorie_e214"]["zeilen"],
                                                                           aus["kurshistorie_e214"]["juengster"]))
        except Exception as _e4:                             # noqa: BLE001
            aus["kurshistorie_e214"] = {"fehler": f"{type(_e4).__name__}: {_e4}"}
    except Exception as exc:                                 # noqa: BLE001
        aus["freier_umlauf"] = {
            "nicht_verfuegbar": f"{type(exc).__name__}: {exc}"}

    aus["auffaellig"] = auffaellig
    return aus


def _hebel_abgleich(conn) -> dict:
    """Wie aktuell ist der Hebel-Abgleich mit Bitpanda? (15.09.2026, 2.453-hebelpos)

    Dieselbe Pruefung, die im Betrieb ab 1 Stunde mailt
    (`hebel_abgleich.frische`) - hier OHNE App-Start-Bezug, also das reine
    Alter des letzten ERFOLGREICHEN Abgleichs. Die Datenfrische zaehlt in
    Tagen und saehe einen Ausfall von Stunden nicht."""
    from agent import hebel_abgleich as HA

    b = HA.frische(conn)
    aus = {"letzter_erfolg": b["stand"].isoformat() if b["stand"] else None,
           "alter_stunden": None if b["stunden"] is None else round(b["stunden"], 2),
           "meldegrenze_stunden": HA.MELDEGRENZE_STUNDEN,
           "veraltet": b["veraltet"], "offen": b["offen"], "auffaellig": []}
    if b["stand"] is None:
        aus["auffaellig"].append("Hebel-Abgleich: noch kein erfolgreicher Lauf "
                                 "mit Zeitstempel (vor dem ersten Lauf nach dem Pull normal)")
    elif b["veraltet"]:
        aus["auffaellig"].append("Hebel-Abgleich: letzter Erfolg vor %s h - "
                                 "offene Positionen laut Stand: %s"
                                 % (("%.1f" % b["stunden"]).replace(".", ","),
                                    ", ".join(b["offen"]) or "keine"))
    return aus


def _bitpanda_bestand(conn) -> dict:
    """Neuer Bitpanda-Abgleich und Mailversand (16.09.2026, Befunde
    2.455-bestand-protokoll und 2.455-mail-verloren).

    Die Tabellen `bitpanda_wallet_saldo` und `bitpanda_katalog` standen nach dem
    Pull als ,nicht_erwaehnt' im Export - Salden und Buchungsstand waren von
    aussen nicht pruefbar. Dazu die Cash-Lage (F2/F3) und die Zustellung der
    Empfehlungsmails der letzten drei Tage (F5)."""
    import config as _cfg

    def meta(k):
        r = conn.execute("SELECT value FROM meta WHERE key = ?", (k,)).fetchone()
        return r[0] if r else None
    aus = {"quelle": _cfg.bitpanda_bestand_quelle(),
           "buchungen_stand": meta("bitpanda_buchungen_stand"),
           "abgleich_stand": meta("bitpanda_holdings_synced_at"), "auffaellig": []}
    try:
        aus["salden_je_wallet"] = [
            {"wallet": r[0], "zeilen": r[1], "assets_mit_saldo": r[2]}
            for r in conn.execute(
                "SELECT wallet_owner, COUNT(*), SUM(CASE WHEN ABS(saldo) > 1e-9 THEN 1 ELSE 0 END) "
                "FROM bitpanda_wallet_saldo GROUP BY wallet_owner ORDER BY wallet_owner")]
        k = conn.execute("SELECT COUNT(*), MAX(geholt_am) FROM bitpanda_katalog").fetchone()
        aus["katalog"] = {"eintraege": k[0], "stand": k[1]}
    except Exception as exc:                                 # noqa: BLE001
        aus["salden_je_wallet"] = {"nicht_lesbar": str(exc)}
    aus["cash"] = {k: meta(k) for k in ("cash_reserve_fiat_eur", "cash_gesamt_eur", "cash_gebunden_eur",
                                         "cash_orders_anzahl", "cash_orders_kauf_eur",
                                         "cash_aelteste_order", "cash_details_quelle",
                                         "cash_reserve_synced_at")}
    try:
        seit = (datetime.now(timezone.utc) - timedelta(days=3)).isoformat()
        aus["mailversand_3_tage"] = {
            (r[0] or "ohne_versuch"): r[1] for r in conn.execute(
                "SELECT mail_versand, COUNT(*) FROM signals WHERE created_at > ? GROUP BY mail_versand",
                (seit,))}
        aus["nicht_zugestellt"] = [
            {"id": r[0], "symbol": r[1], "action": r[2], "created_at": r[3], "vermerkt": r[4]}
            for r in conn.execute(
                "SELECT id, symbol, action, created_at, mail_versand_am FROM signals "
                "WHERE mail_versand = 'nicht_zugestellt' AND created_at > ? ORDER BY created_at", (seit,))]
        for r in aus["nicht_zugestellt"]:
            aus["auffaellig"].append("Mail NICHT zugestellt: %s %s vom %s"
                                     % (r["symbol"], r["action"], str(r["created_at"])[:16]))
    except Exception as exc:                                 # noqa: BLE001
        aus["mailversand_3_tage"] = {"nicht_lesbar": str(exc)}
    return aus


def _externe_reihen(conn) -> dict:
    """Sind die Fremdquellen der Rolle G aktuell? (2026-08-16, Schritt 3+4)

    WOZU DIESER ABSCHNITT. Rolle G steht auf Reihen, die ein Job schreibt und
    die Rolle nur liest. Bleibt der Job aus, faellt kein Fehler an: die Rolle
    findet eine alte Reihe und urteilt weiter, oder sie findet nichts und
    laesst den Fakt weg. Beides sieht in der Mail aus wie ein bestandener
    Durchlauf - "fail-soft ist fail-silent" in seiner teuersten Form.

    GEMELDET WIRD DAS ALTER DES ABRUFS, nicht das des juengsten Punktes. Ein
    COT-Bericht ist zwischen zwei Freitagen bis zu sieben Tage alt, ohne dass
    etwas fehlt; die Frage ist, wann wir zuletzt NACHGESEHEN haben.

    Nutzervorgabe 16.08.: *"vergiss auch nicht fuer alle Neuanbindungen die du
    heute gemacht hast, API etc., diese auch in das Monitoring auf der
    Remoteseite zu beruecksichtigen."*"""
    vorhanden = {r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")}
    if "externe_reihe" not in vorhanden:
        return {"tabelle_fehlt": True,
                "hinweis": "Diese Datei stammt von vor dem 16.08. - die "
                           "Fremdquellen der Rolle G gab es noch nicht."}
    zeilen = []
    veraltet = []
    # ⚠️ DATENQUELLEN-SCHALTER (E-204, 29.11.2026, Gegenpruefung): eine per
    # Schalter abgeschaltete Quelle ist nicht ,veraltet', sondern ,aus' -
    # sonst saehe der Export nach Ausfall aus. Zuordnung aus der Registratur
    # der Datenfrische (Quelle -> Schalter), nicht hier aufgezaehlt.
    abgeschaltet: dict = {}
    try:
        import quellen_schalter as _QS
        from agent import datenfrische as _DFq

        _st = _QS.stand()
        abgeschaltet = {q.name: q.schalter for q in _DFq.REGISTRATUR
                        if q.schalter and not _st.get(q.schalter, True)}
    except Exception:                                        # noqa: BLE001
        abgeschaltet = {}
    aus_reihen = []
    for r in conn.execute(
            "SELECT quelle, schluessel, COUNT(*) n, MIN(datum) von, "
            "MAX(datum) bis, MAX(geholt_am) geholt FROM externe_reihe "
            "GROUP BY quelle, schluessel ORDER BY quelle, schluessel"):
        eintrag = {"quelle": r[0], "schluessel": r[1], "punkte": r[2],
                   "von": r[3], "bis": r[4], "zuletzt_geholt": r[5]}
        try:
            gestempelt = datetime.fromisoformat(str(r[5]))
            if gestempelt.tzinfo is None:
                gestempelt = gestempelt.replace(tzinfo=timezone.utc)
            stunden = (datetime.now(timezone.utc) - gestempelt).total_seconds() / 3600.0
            eintrag["abruf_alter_stunden"] = round(stunden, 1)
            if r[0] in abgeschaltet:
                eintrag["schalter_aus"] = abgeschaltet[r[0]]
                aus_reihen.append(f"{r[0]}/{r[1]}")
            elif stunden > _REIHE_VERALTET_STUNDEN:
                veraltet.append(f"{r[0]}/{r[1]} ({stunden:.0f} h)")
        except ValueError:
            eintrag["abruf_alter_stunden"] = None
        zeilen.append(eintrag)

    # WELCHE GRUPPEN DAMIT VERSORGT SIND - die eigentliche Frage, und sie
    # laesst sich nicht aus der Zeilenzahl ablesen.
    quellen = {z["quelle"] for z in zeilen}
    return {
        "reihen": zeilen,
        "veraltet": veraltet,
        "abgeschaltet": {"quellen": abgeschaltet, "reihen": aus_reihen},
        "abdeckung": {
            "krypto": "onchain" if "coinmetrics" in quellen else "FEHLT",
            "rohstoffe": "cot" if "cftc_cot" in quellen else "FEHLT",
            "aktien": "+".join(
                [q for q in ("finra", "sec_edgar") if q in quellen]) or "FEHLT",
            "themen_etf": "keine kostenlose Quelle bekannt (Umbauplan 57)",
            "absicherung": "keine kostenlose Quelle bekannt (Umbauplan 57)",
        },
    }


def _anlass_einstellungen() -> dict:
    """Wie die Wiederholungsbremse eingestellt IST - aus derselben Funktion,
    die auch die Kette fragt.

    NICHT `config.yaml` SELBST LESEN. `anlass.sperre_konfig()` legt die
    Vorgabe aus dem Code unter die Datei; wer hier die YAML aufmachte,
    bekaeme bei einem fehlenden Schluessel `None` statt der geltenden
    Vorgabe - und meldete "aus", wo "an" gilt. Zwei Definitionen desselben
    Begriffs sind in diesem Projekt schon einmal auseinandergelaufen
    (Umbauplan 70.4).

    `quelle` sagt, WOHER der Wert kommt: steht er in der Datei oder gilt
    die Vorgabe? Ohne das waere ein `aktiv: false` mehrdeutig - bewusst
    abgeschaltet oder nie eingeschaltet."""
    try:
        import config as _cfg
        from agent import anlass as _AN

        datei = _cfg.load_config() or {}
        roh = (datei.get("anlass") or {}) if isinstance(datei, dict) else {}
        geltend = _AN.sperre_konfig(datei)
        return {
            "geltend": geltend,
            "quelle": {k: ("config.yaml" if k in roh else "Vorgabe im Code")
                       for k in geltend},
            "hoechstalter_stunden_code": _AN.HOECHSTALTER_STUNDEN,
        }
    except Exception as exc:                                 # noqa: BLE001
        # LAUT, NICHT LEER. Ein leerer Abschnitt liest sich wie "nichts
        # eingestellt" - genau die Verwechslung, gegen die er gebaut ist.
        return {"nicht_ermittelbar": f"{type(exc).__name__}: {exc}"}


def _kapitel93(conn) -> dict:
    """Trichter, Lebendigkeit, Rangplatz, Termine - im BETRIEB nachweisbar.

    ⚠️ WOZU. Alles aus Kapitel 93 ist am 19./20.08. gebaut worden, und der
    Export kannte davon NICHTS. Genau dieses Muster hat das Projekt schon
    einmal Wochen gekostet: Rolle G galt drei Tage als fertig und war nie
    gelaufen. Ein Wert, der nur auf dem Entwicklungsrechner nachweisbar ist,
    ist nicht nachgewiesen.

    Was hier steht, beantwortet drei Fragen:
      1. Welche Fassung laeuft dort? (die gemessenen Konstanten)
      2. Waechst die Lebendigkeitsreihe? (93 C - sie ist erst in Wochen
         auswertbar, aber ein Ausbleiben muss SOFORT auffallen)
      3. Bleiben die drei Zustaende getrennt?"""
    aus: dict = {}
    try:
        from agent import trichter as TR
        aus["trichter"] = {
            "stand": TR.STAND, "anker": TR.ANKER_GEMESSEN,
            "faktoren_je_klasse": {k: v[0.80]
                                   for k, v in TR.FAKTOR_JE_KLASSE.items()},
            "rueckfall_80": TR.FAKTOR[0.80]}
    except Exception as exc:                                 # noqa: BLE001
        aus["trichter"] = {"nicht_verfuegbar": str(exc)}
    try:
        from agent import drift as DR
        aus["rangplatz"] = dict(DR.GEMESSEN)
    except Exception as exc:                                 # noqa: BLE001
        aus["rangplatz"] = {"nicht_verfuegbar": str(exc)}

    # 93 C: waechst die Reihe? Die Auswertung kommt spaeter, das Sammeln
    # muss JETZT nachweisbar sein.
    # ⚠️ DREI LUECKEN, GEFUNDEN AM 22.08.2026 BEIM ERSTEN ECHTEN EXPORT.
    # Die erste Fassung meldete WACHSTUM, nicht GESUNDHEIT - sie konnte
    # "laeuft" nicht von "laeuft halb" unterscheiden:
    #
    #   1. WATCHLIST UND VORRAT VERMISCHT. "163 Symbole mit Wert" las sich
    #      wie Abdeckung, war aber ~26 eigene plus den DefiLlama-Vorrat
    #      (VORRAT_GROESSTE = 150, siehe Umbauplan 93.22). Die Zahl, auf die
    #      es ankommt - wie viele UNSERER Werte je auswertbar werden - stand
    #      nirgends.
    #   2. NUR LEBENSZEITSUMMEN. Schreibt ein Lauf ploetzlich die Haelfte,
    #      waechst die Summe weiter und nichts sieht falsch aus. Am 22.08.
    #      standen 401 Zeilen auf 3 Tagen; ob das gesund war, liess sich
    #      nur ueber den Umweg "der erste Lauf war noch ohne Vorrat"
    #      erschliessen. `je_tag` beantwortet es direkt.
    #   3. DER WOCHENTAKT WAR BLIND. `entwickler` laeuft nur montags. Am
    #      22.08. fehlte er zu RECHT - die Sammlung begann an einem
    #      Donnerstag. Im November faehlte er genauso unauffaellig.
    try:
        import datetime as _dt

        n = conn.execute("SELECT COUNT(*) FROM lebendigkeit_beobachtung"
                         ).fetchone()[0]
        je = {f"{r[0]}/{r[1]}": r[2] for r in conn.execute(
            "SELECT quelle, zustand, COUNT(*) FROM lebendigkeit_beobachtung "
            "GROUP BY 1, 2")}
        spanne = conn.execute(
            "SELECT MIN(erfasst_am), MAX(erfasst_am), "
            "COUNT(DISTINCT substr(erfasst_am, 1, 10)) "
            "FROM lebendigkeit_beobachtung").fetchone()
        symbole = conn.execute(
            "SELECT COUNT(DISTINCT symbol) FROM lebendigkeit_beobachtung "
            "WHERE zustand = 'wert'").fetchone()[0]
        aus["lebendigkeit"] = {
            "zeilen": n, "je_quelle_und_zustand": je,
            "erste": spanne[0], "letzte": spanne[1], "tage": spanne[2],
            "symbole_mit_wert": symbole,
            "hinweis": ("Auswertbar ab 30 Messungen (tvl) bzw. 12 "
                        "(entwickler) - siehe agent/lebendigkeit.MINDESTREIHE")}
        # W-3 S-2 (E-166, 03.11.2026): der Job ueberspringt sich - die Reihe endet mit Absicht
        from scheduler import rollen_job as _RJ_s2
        if _RJ_s2.alte_kette_stillgelegt():
            aus["lebendigkeit"]["stillgelegt"] = (
                _RJ_s2.S2_TEXT + ": keine neuen Zeilen mehr, kein Leser im Betrieb")
        if not n:
            aus["lebendigkeit"]["WARNUNG"] = (
                "KEINE Zeile. Der Job `lebendigkeit` laeuft nicht - jeder "
                "Tag ohne Sammeln verschiebt die Auswertung um einen Tag.")

        # ---- 1. UNSERE SYMBOLE, GETRENNT VOM VORRAT --------------------
        # `grund` traegt die Unterscheidung schon; sie wurde nur nie gelesen.
        eigen = {f"{r[0]}/{r[1]}": r[2] for r in conn.execute(
            "SELECT quelle, zustand, COUNT(*) FROM lebendigkeit_beobachtung "
            "WHERE grund NOT LIKE 'Vorrat%' GROUP BY 1, 2")}
        eigen_sym = conn.execute(
            "SELECT COUNT(DISTINCT symbol) FROM lebendigkeit_beobachtung "
            "WHERE zustand = 'wert' AND grund NOT LIKE 'Vorrat%'").fetchone()[0]
        # ⚠️ DIE WICHTIGSTE ZAHL DES ABSCHNITTS: Symbole, die NUR
        # `keine_quelle` gesehen haben, werden ueber TVL NIE auswertbar -
        # fuer sie bleibt allein die Entwicklerquelle. Das ist kein Fehler
        # (LINK etwa ist ein Orakel und hat kein hinterlegtes Kapital),
        # aber es begrenzt, worueber 93 C je etwas sagen kann.
        stumm = [r[0] for r in conn.execute(
            "SELECT symbol FROM lebendigkeit_beobachtung "
            "WHERE quelle = 'tvl' AND grund NOT LIKE 'Vorrat%' "
            "GROUP BY symbol HAVING SUM(zustand = 'wert') = 0")]
        aus["lebendigkeit"]["eigene_symbole"] = {
            "je_quelle_und_zustand": eigen,
            "mit_wert": eigen_sym,
            "ohne_jeden_tvl_wert": len(stumm),
            "stumme_symbole": sorted(stumm)[:60],
            "hinweis": ("`symbole_mit_wert` oben enthaelt den DefiLlama-"
                        "Vorrat - hier stehen nur die Werte der Watchlist")}

        # ---- 2. DER LETZTE LAUF, NICHT DIE LEBENSZEITSUMME -------------
        letzter_tag = (spanne[1] or "")[:10]
        aus["lebendigkeit"]["letzter_lauf"] = {
            "tag": letzter_tag,
            "je_quelle_und_zustand": {f"{r[0]}/{r[1]}": r[2] for r in
                                      conn.execute(
                "SELECT quelle, zustand, COUNT(*) FROM "
                "lebendigkeit_beobachtung WHERE substr(erfasst_am,1,10) = ? "
                "GROUP BY 1, 2", (letzter_tag,))},
            "davon_eigene": {f"{r[0]}/{r[1]}": r[2] for r in conn.execute(
                "SELECT quelle, zustand, COUNT(*) FROM "
                "lebendigkeit_beobachtung WHERE substr(erfasst_am,1,10) = ? "
                "AND grund NOT LIKE 'Vorrat%' GROUP BY 1, 2",
                (letzter_tag,))},
            "je_tag": {r[0]: r[1] for r in conn.execute(
                "SELECT substr(erfasst_am,1,10), COUNT(*) FROM "
                "lebendigkeit_beobachtung GROUP BY 1 ORDER BY 1 DESC "
                "LIMIT 14")},
            "hinweis": ("schwankt `je_tag` stark, hat ein Lauf nur die "
                        "Haelfte geschrieben - an der Lebenszeitsumme "
                        "waere das unsichtbar")}

        # ---- 3. DER WOCHENTAKT BRAUCHT EINEN FAELLIGKEITSTERMIN --------
        erster = (spanne[0] or "")[:10]
        if erster:
            _tage = ("Mo", "Di", "Mi", "Do", "Fr", "Sa", "So")
            _start = _dt.date.fromisoformat(erster)
            d = _start
            while d.weekday() != 0:          # 0 = Montag, der Entwicklertag
                d += _dt.timedelta(days=1)
            hat_e = any(k.startswith("entwickler/") for k in je)
            heute = _dt.datetime.now(_dt.timezone.utc).date()
            faellig = {"erste_faellige_montagsmessung": d.isoformat(),
                       "bisher_erhoben": hat_e,
                       "zwoelfte_und_damit_auswertbar":
                           (d + _dt.timedelta(weeks=11)).isoformat()}
            if not hat_e and heute >= d:
                faellig["WARNUNG"] = (
                    f"Seit {d.isoformat()} waere die Entwicklerquelle "
                    f"faellig - es steht KEINE Zeile da. `mit_entwickler` "
                    f"haengt am Montag (scheduler/background."
                    f"lebendigkeit_job); faellt der Montagslauf aus, faellt "
                    f"die Quelle GANZ aus.")
            elif not hat_e:
                faellig["hinweis"] = (
                    f"Noch nichts erhoben, und das ist RICHTIG: die Sammlung "
                    f"begann am {erster} ({_tage[_start.weekday()]}), der "
                    f"erste Montag ist der {d.isoformat()}.")
            aus["lebendigkeit"]["entwickler_takt"] = faellig
    except Exception as exc:                                 # noqa: BLE001
        aus["lebendigkeit"] = {
            "nicht_verfuegbar": str(exc),
            "WARNUNG": "Tabelle fehlt - der Sammeljob hat nie geschrieben."}

    # 93 D: welche Terminquellen sind erreichbar? OHNE Netzaufruf - hier wird
    # nur berichtet, was das Modul KENNT, nicht was es gerade liefert.
    try:
        from agent import anlass_kalender as AK
        aus["termine"] = {"quellen": list(AK.QUELLEN),
                          "nicht_abgedeckt": list(AK.NICHT_ABGEDECKT),
                          "vorschau_tage": AK.VORSCHAU_TAGE}
    except Exception as exc:                                 # noqa: BLE001
        aus["termine"] = {"nicht_verfuegbar": str(exc)}
    return aus


def _dimensionierung(conn) -> dict:
    """S1 bis S5 des Umbauplans Kapitel 90 - im BETRIEB nachweisbar.

    WOZU. Der Umbau vom 18.08. aendert Stop, Betrag und Hebel jedes Signals.
    Ob er auf dem Notebook tatsaechlich greift, liess sich bis hierher nur an
    einzelnen Mails ablesen - und die zeigen nie die Verteilung.

    ⚠️ ZWEI DINGE, DIE NICHT VERWECHSELT WERDEN DUERFEN:

      eingestellt   was in der config.yaml steht - also was gelten SOLL
      gemessen      was an den Signalen der letzten Tage ankam

    Stimmen beide nicht ueberein, ist die Einstellung nicht wirksam. Genau
    dieser Fall - Konfiguration sagt eins, Verhalten macht ein anderes - ist
    am 18.08. beim Schluessel `risiko_pro_trade_prozent_hebel` aufgefallen
    (config sagt 1 %, die Kette rechnete 5 %)."""
    import statistics as _st

    aus: dict = {"stand": "Umbauplan Kapitel 90, S1-S5"}

    # ---- WAS EINGESTELLT IST ----
    try:
        from agent import betraege as _BE
        import config as _cfg

        _c = _cfg.load_config()
        aus["eingestellt"] = {
            "stop_min_atr": _BE.stop_min_atr(_c),
            "stop_min_atr_vorgabe_ohne_eintrag": 0.75,
            "verlustanteil": {i: _BE.verlustanteil(i, _c)
                              for i in ("spot", "hebel", "absicherung")},
            "einsatz_eur": {i: _BE.einsatz_eur(i, "einstieg", _c)
                            for i in ("spot", "hebel", "absicherung")},
        }
    except Exception as exc:  # noqa: BLE001
        aus["eingestellt"] = {"nicht_lesbar": str(exc)}

    # ---- WAS ANGEKOMMEN IST ----
    try:
        rows = [row_to_dict(r) for r in conn.execute(
            "SELECT symbol, action, created_at, hebel, entry_eur_von, "
            "entry_eur_bis, stop_loss_eur_von, stop_loss_eur_bis, "
            "position_size_eur FROM signals "
            "WHERE created_at >= date('now', '-7 day') "
            "AND entry_eur_von > 0 AND stop_loss_eur_von > 0")]
    except Exception as exc:  # noqa: BLE001
        aus["gemessen"] = {"nicht_lesbar": str(exc)}
        return aus

    stops, hebel = [], []
    for r in rows:
        ein = (float(r["entry_eur_von"])
               + float(r["entry_eur_bis"] or r["entry_eur_von"])) / 2
        st_ = (float(r["stop_loss_eur_von"])
               + float(r["stop_loss_eur_bis"] or r["stop_loss_eur_von"])) / 2
        if ein > 0:
            stops.append(abs(ein - st_) / ein)
        if r.get("hebel") is not None:
            hebel.append(float(r["hebel"]))

    def _q(werte, p):
        if not werte:
            return None
        s = sorted(werte)
        return round(s[min(len(s) - 1, int(p * len(s)))], 4)

    aus["gemessen"] = {
        "signale_7_tage": len(rows),
        "stopabstand_relativ": {
            "median": _q(stops, 0.5), "p25": _q(stops, 0.25),
            "p75": _q(stops, 0.75),
            "unter_3_prozent": sum(1 for s in stops if s < 0.03),
            "ueber_4_prozent": sum(1 for s in stops if s > 0.04),
        },
        "hebel": {
            "median": round(_st.median(hebel), 2) if hebel else None,
            "mit_hebel_ueber_1": sum(1 for h in hebel if h > 1.0),
            "von": len(hebel),
            "anteil_prozent": (round(100 * sum(1 for h in hebel if h > 1.0)
                                     / len(hebel), 1) if hebel else None),
        },
    }

    # ---- JE TAG, NICHT NUR ALS SUMME ----
    #
    # ⚠️ DER FEHLER MEINER ERSTEN FASSUNG (19.08.2026). Sie fasste sieben
    # Tage zu EINER Zahl zusammen - und verdeckte damit genau das, wofuer
    # sie gebaut war: die Umstellung lief am 18.08. gegen 20:00 an, und in
    # 845 Signalen der Vorwoche gingen die ersten 78 danach unter. Der
    # Abschnitt meldete "Hebel-Median 3,4", waehrend er seit der Umstellung
    # bei 1,00 lag.
    #
    # Eine Kennzahl, die eine Aenderung glaettet, ist zur Kontrolle einer
    # Aenderung unbrauchbar.
    je_tag: dict = {}
    for r in rows:
        tag = str(r.get("created_at") or "")[:10]
        if not tag:
            continue
        ein = (float(r["entry_eur_von"])
               + float(r["entry_eur_bis"] or r["entry_eur_von"])) / 2
        st_ = (float(r["stop_loss_eur_von"])
               + float(r["stop_loss_eur_bis"] or r["stop_loss_eur_von"])) / 2
        e = je_tag.setdefault(tag, {"n": 0, "stops": [], "hebel": []})
        e["n"] += 1
        if ein > 0:
            e["stops"].append(abs(ein - st_) / ein)
        if r.get("hebel") is not None:
            e["hebel"].append(float(r["hebel"]))
    aus["gemessen"]["je_tag"] = {
        tag: {
            "signale": e["n"],
            "stopabstand_median": _q(e["stops"], 0.5),
            "hebel_median": (round(_st.median(e["hebel"]), 2)
                             if e["hebel"] else None),
            "anteil_mit_hebel_prozent": (
                round(100 * sum(1 for h in e["hebel"] if h > 1.0)
                      / len(e["hebel"]), 1) if e["hebel"] else None),
        }
        for tag, e in sorted(je_tag.items(), reverse=True)}

    # ---- DIE ERWARTUNG AUS DER MESSUNG, damit man sie NICHT raten muss ----
    #
    # Gemessen an 58 Symbolen vor dem Umbau (Umbauplan 92.9): Stop 4-6 %
    # statt ~3 %, Hebel-Median 1,00 statt 5,0, Anteil mit Hebel rund 44 %
    # statt 98 %. Weicht der Betrieb davon ab, ist entweder die Einstellung
    # nicht angekommen oder der Markt ein anderer als am 18.08.
    aus["erwartet_nach_s5"] = {
        "stopabstand_relativ_median": "0,04 bis 0,06",
        "hebel_median": 1.0,
        "anteil_mit_hebel_prozent": "rund 44",
        "quelle": "Umbauplan 92.9, gemessen an der Simulation vom 18.08.",
    }
    return aus


def _paket_b(conn) -> dict:
    """PAKET B, wie es am Notebook WIRKT - nicht nur die Tabellen dazu
    (12.09.2026, mit dem Rollout).

    WOZU. Die Tabellen `hebel_positions`, `signals` und
    `portfolio_wert_historie` sind laengst im Export. Was daraus FOLGT, war
    es nicht: ob der Schalter ueberhaupt an ist, welches Kapital gilt, wie
    voll der Aggregat-Deckel steht und was die Hebelfuehrung zu jeder
    offenen Position sagt. Genau diese vier Zahlen entscheiden, ob Paket B
    arbeitet - und keine davon steht in einer Tabelle.

    ⚠️ GERECHNET WIRD AM NOTEBOOK, nicht spaeter am Desktop. Dieselbe
    Begruendung wie beim Anlass-Abschnitt: wer die Zahlen nachtraeglich aus
    der Sicherung rekonstruiert, misst seinen eigenen Nachbau. Hier steht,
    was das Geraet gesehen hat.

    Fail-soft je Teil: ein fehlender Schalter darf nicht den ganzen Export
    kosten - aber der Ausfall steht drin, nicht ein leeres Feld."""
    aus: dict = {}
    hq: dict = {}
    try:
        import config as _cfg
        from agent import betraege as _BE

        datei = _cfg.load_config() or {}
        hq = _BE.hebel_aus_quote_einstellungen(datei)
        roh = ((datei.get("rollen_kette") or {}).get("hebel_aus_quote") or {})
        aus["schalter"] = {
            "hebel_aus_quote": hq,
            # WOHER JEDER WERT KOMMT - dieselbe Unterscheidung wie beim
            # Anlass: "aus" in der Datei und "aus" als Vorgabe sind zwei
            # verschiedene Aussagen.
            "quelle": {k: ("config.yaml" if k in roh else "Vorgabe im Code")
                       for k in hq},
            # Vorgabe AUS wie in den Jobs seit W-3 S-2 Frage 2 (E-166)
            "marktscan_aktiv": bool((datei.get("marktscan") or {}).get("aktiv", False)),
            "hebel_screening_aktiv": bool(
                (datei.get("hebel_screening") or {}).get("aktiv", True)),
        }
    except Exception as exc:                                 # noqa: BLE001
        aus["schalter"] = {"nicht_ermittelbar": f"{type(exc).__name__}: {exc}"}

    try:
        from agent import portfolio_historie as _PH

        aus["kapital"] = _PH.aktuelles_kapital(conn)
    except Exception as exc:                                 # noqa: BLE001
        aus["kapital"] = {"nicht_ermittelbar": f"{type(exc).__name__}: {exc}"}

    try:
        from agent import hebel_aggregat as _HAG

        _wert = (aus.get("kapital") or {}).get("wert_eur")
        if _wert and hq:
            _a = _HAG.aggregat(conn, kapital_eur=float(_wert),
                               anteil=float(hq["aggregat_anteil"]),
                               hebelnenner_eur=float(hq["hebelnenner_eur"]))
            aus["aggregat_deckel"] = _a
        else:
            aus["aggregat_deckel"] = {
                "nicht_rechenbar": "ohne verwendbares Kapital gibt es keinen "
                                   "Deckel - und damit keinen Hebel"}
    except Exception as exc:                                 # noqa: BLE001
        aus["aggregat_deckel"] = {"nicht_ermittelbar": f"{type(exc).__name__}: {exc}"}

    try:
        from agent import hebelfuehrung as _HF

        aus["hebelfuehrung"] = [
            {"symbol": x.get("symbol"), "richtung": x.get("richtung"),
             "hebel": x.get("hebel"), "tage": x.get("tage"),
             "empfehlung": x.get("empfehlung"),
             "einstand_eur": x.get("einstand_eur"),
             "kurs_eur": x.get("kurs_eur"),
             "liquidation_eur": x.get("liquidation_eur"),
             "abstand_liquidation": x.get("abstand_liquidation"),
             "liquidation_vor_stop": x.get("liquidation_vor_stop"),
             "nachschuss_eur": x.get("nachschuss_eur"),
             "finanzierung_bisher_eur": x.get("finanzierung_bisher_eur"),
             "plan_signal_id": (x.get("plan") or {}).get("signal_id"),
             "stop_eur": x.get("stop_eur"),
             "haltedauer_text": x.get("haltedauer_text"),        # E3 (18.10.2026)
             "gruende": x.get("gruende"), "hinweise": x.get("hinweise")}
            for x in _HF.lade(conn)]
    except Exception as exc:                                 # noqa: BLE001
        aus["hebelfuehrung"] = {"nicht_ermittelbar": f"{type(exc).__name__}: {exc}"}

    # ⚠️ DIE NAHT, AN DER H-5 HING: ein Hebelgeschaeft muss in der Zeile als
    # solches stehen (`instrument`) UND seinen Verlust am Stop tragen - sonst
    # findet der Deckel es nicht wieder. Bis zum 11.09. schrieb die Kette das
    # Instrument NIE (0 von 3.859 Zeilen). Deshalb hier gezaehlt, nicht
    # geglaubt.
    try:
        spalten = {r[1] for r in conn.execute("PRAGMA table_info(signals)")}
        if {"instrument", "verlust_am_stop_eur"} <= spalten:
            aus["signalzeilen"] = {
                "je_instrument": {str(r[0]): r[1] for r in conn.execute(
                    "SELECT COALESCE(instrument,'(leer)'), COUNT(*) FROM signals "
                    "WHERE quelle_kette='rollen' GROUP BY 1 ORDER BY 2 DESC")},
                "hebelzeilen_ohne_verlust": conn.execute(
                    "SELECT COUNT(*) FROM signals WHERE quelle_kette='rollen' "
                    "AND instrument='hebel' AND verlust_am_stop_eur IS NULL"
                ).fetchone()[0],
                "hebelzeilen_unter_2x": conn.execute(
                    "SELECT COUNT(*) FROM signals WHERE quelle_kette='rollen' "
                    "AND instrument='hebel' AND (hebel IS NULL OR hebel < 2.0)"
                ).fetchone()[0],
                "akkumulationssignale": conn.execute(
                    "SELECT COUNT(*) FROM signals WHERE quelle_kette='rollen' "
                    "AND strategie='akkumulation'").fetchone()[0],
                # Der Bezugspunkt fuer "der alte Erzeuger ist still":
                # laeuft die Kette NACH dem letzten Trigger, produziert
                # das alte Screening nachweislich nichts mehr (2.388).
                "juengste_signalzeile": conn.execute(
                    "SELECT MAX(created_at) FROM signals "
                    "WHERE quelle_kette='rollen'").fetchone()[0],
                "juengste_hebelzeilen": [
                    {"created_at": r[0], "symbol": r[1], "action": r[2],
                     "hebel": r[3], "verlust_am_stop_eur": r[4]}
                    for r in conn.execute(
                        "SELECT created_at, symbol, action, hebel, "
                        "verlust_am_stop_eur FROM signals WHERE "
                        "quelle_kette='rollen' AND instrument='hebel' "
                        "ORDER BY created_at DESC LIMIT 10")],
            }
        else:
            aus["signalzeilen"] = {
                "spalten_fehlen": sorted({"instrument", "verlust_am_stop_eur"}
                                         - spalten),
                "hinweis": "die Migration laeuft beim ersten Kettenlauf"}
    except Exception as exc:                                 # noqa: BLE001
        aus["signalzeilen"] = {"nicht_ermittelbar": f"{type(exc).__name__}: {exc}"}

    # ⚠️ DER ALTBESTAND MIT ZEITSTEMPEL (12.09.2026, Befund 2.388). Die
    # Zahl allein sagt nichts: 96.000 Zeilen sind ein Endstand, wenn der
    # Erzeuger aus ist - und ein Leck, wenn er laeuft. Der Rueckstau wurde
    # dreimal von Hand geleert (696 am 19.07., 1.077 am 30.08., 1.029 am
    # 12.09.), er baut sich also wieder auf. Seit dem Abschalten des alten
    # Screenings darf KEIN neuer Trigger mehr dazukommen - genau das ist
    # hier nachsehbar, statt es zu glauben.
    try:
        _n = conn.execute("SELECT COUNT(*), MAX(screened_at) "
                          "FROM hebel_triggers").fetchone()
        aus["altbestand"] = {
            "hebel_triggers_gesamt": _n[0],
            "juengster_trigger": _n[1],
            "je_status": {"%s/%s" % (r[0], r[1]): r[2] for r in conn.execute(
                "SELECT status, ist_kandidat, COUNT(*) FROM hebel_triggers "
                "GROUP BY 1, 2")},
            "marktscan_kandidaten_neu": conn.execute(
                "SELECT COUNT(*) FROM marktscan_candidates "
                "WHERE status = 'neu'").fetchone()[0],
        }
    except Exception as exc:                                 # noqa: BLE001
        aus["altbestand"] = {"nicht_ermittelbar": f"{type(exc).__name__}: {exc}"}
    return aus


def _rollen_kette(conn) -> dict:
    """Die zwei Tabellen der neuen Kette - vom Drift-Waechter selbst gemeldet.

    WOZU. Bis heute exportierte dieses Skript 18 Tabellen und kannte vom
    gesamten LLM-Umbau nichts. Jede Auswertung waere auf den Altdaten gelaufen
    und haette die Schluesse der ALTEN Kette bestaetigt - genau die Falle, die
    `pruefe_export_vollcheck.py` unter Frage D beschreibt.

      lagebilder              EINE Zeile je Lauf, nicht je Signal. Das
                              Lagebild in 44 Signalzeilen zu kopieren waere
                              44-fache Redundanz (siehe signal_abbildung).
      gate_durchlaessigkeit   WO die Kette Signale verliert. Der
                              aussagekraeftigste neue Wert ueberhaupt: ein
                              Lauf mit 45 hinein und 0 heraus sah bisher
                              identisch aus, egal an welcher Stufe es
                              verschwand.

    Beide fail-soft: auf einer aelteren Datei gibt es sie nicht, und ein
    fehlender Export ist kein Grund, den ganzen Lauf zu verlieren."""
    aus: dict = {}
    vorhanden = {r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'")}

    if "lagebilder" in vorhanden:
        zeilen = [dict(r) for r in conn.execute(
            "SELECT * FROM lagebilder ORDER BY id DESC LIMIT 60")]
        aus["lagebilder"] = {"anzahl_gesamt": conn.execute(
            "SELECT COUNT(*) FROM lagebilder").fetchone()[0],
            "juengste": zeilen}
    else:
        aus["lagebilder"] = {"nicht_vorhanden": "Tabelle fehlt (aeltere Datei)"}

    if "gate_durchlaessigkeit" in vorhanden:
        zeilen = [dict(r) for r in conn.execute(
            "SELECT * FROM gate_durchlaessigkeit ORDER BY id DESC LIMIT 30")]
        # DIE STUFEN AUSGEPACKT, nicht nur als JSON-Klumpen. Wer im Notebook
        # fragt "wo verlieren wir", soll nicht erst einen String parsen.
        import json as _json
        entfaltet = []
        for z in zeilen:
            try:
                d = _json.loads(z.get("daten_json") or "{}")
            except Exception:                                    # noqa: BLE001
                d = {}
            entfaltet.append({
                "lauf": z.get("lauf"), "erfasst_am": z.get("erfasst_am"),
                "hinein": z.get("hinein"), "heraus": z.get("heraus"),
                "bestanden": d.get("bestanden"), "verloren": d.get("verloren"),
                "gruende": d.get("gruende"),
                "faktorzahlen": d.get("faktorzahlen"),
                "z1_verstoesse": d.get("z1_verstoesse")})
        aus["gate_durchlaessigkeit"] = {
            "anzahl_gesamt": conn.execute(
                "SELECT COUNT(*) FROM gate_durchlaessigkeit").fetchone()[0],
            "laeufe": entfaltet}
    else:
        aus["gate_durchlaessigkeit"] = {
            "nicht_vorhanden": "Tabelle fehlt (aeltere Datei)"}

    # DIE SPUR JE ZELLE (18.09.2026, Schritt 59 Phase 1, Paket 1.1). Ohne sie
    # im Export sehe ich am Desktop nie, ob am Notebook wirklich Zeilen
    # entstehen - und genau das ist die Kontrolle K18.
    if "zellen_lauf" in vorhanden:
        aus["zellen_lauf"] = {
            "anzahl_gesamt": conn.execute(
                "SELECT COUNT(*) FROM zellen_lauf").fetchone()[0],
            "je_tag": [dict(r) for r in conn.execute(
                "SELECT date(erfasst_am) tag, COUNT(*) zeilen, "
                "COUNT(signal_id) mit_signal FROM zellen_lauf "
                "GROUP BY 1 ORDER BY 1 DESC LIMIT 7")],
            "je_stufe": [dict(r) for r in conn.execute(
                "SELECT stufe, ergebnis, COUNT(*) n FROM zellen_lauf "
                "GROUP BY 1,2 ORDER BY n DESC LIMIT 12")],
            "zuletzt": [dict(r) for r in conn.execute(
                "SELECT erfasst_am, gruppe, symbol, instrument, strategie, "
                "stufe, ergebnis, substr(COALESCE(grund,''),1,120) grund, "
                "signal_id FROM zellen_lauf ORDER BY id DESC LIMIT 25")]}
    else:
        aus["zellen_lauf"] = {"nicht_vorhanden": "Tabelle fehlt - Pull/Neustart?"}

    # DIE FUEHRUNG (18.09.2026, Paket 1.4). 116 Stop-Empfehlungen an einem
    # Morgen standen in keiner Zeile - jetzt schon, samt der geprueften
    # Positionen ohne Empfehlung (der Vergleichsarm).
    if "fuehrung_lauf" in vorhanden:
        aus["fuehrung_lauf"] = {
            "anzahl_gesamt": conn.execute(
                "SELECT COUNT(*) FROM fuehrung_lauf").fetchone()[0],
            "je_tag": [dict(r) for r in conn.execute(
                "SELECT date(erfasst_am) tag, art, COUNT(*) n, "
                "ROUND(AVG(sichert_r), 3) sichert_r_mittel FROM fuehrung_lauf "
                "GROUP BY 1, 2 ORDER BY 1 DESC LIMIT 14")],
            "zuletzt": [dict(r) for r in conn.execute(
                "SELECT erfasst_am, art, symbol, signal_id, tier, richtung, "
                "stop_bisher, stop_empfohlen, sichert_r, mfe_r "
                "FROM fuehrung_lauf ORDER BY id DESC LIMIT 20")]}
    else:
        aus["fuehrung_lauf"] = {"nicht_vorhanden": "Tabelle fehlt - Pull/Neustart?"}

    # --- DER AUSWAHL-SCHATTEN (A1, 23.08.2026) -----------------------------
    #
    # `paket_export`s eigener Drift-Waechter meldete diese Tabelle am
    # 24.08. als `nicht_erwaehnt` - dieselbe Lehre wie bei
    # `gate_durchlaessigkeit` oben, nur eine Stufe juenger: was `auswahl.
    # waehle()` empfohlen haette, gegen das, was die Kette daraus gemacht
    # hat (`agent/auswahl.py::schreibe_lauf()`/`vermerke_aktion()`).
    if "auswahl_schatten" in vorhanden:
        n, laeufe, gewaehlt, mit_aktion = conn.execute(
            "SELECT COUNT(*), COUNT(DISTINCT lauf), SUM(gewaehlt), "
            "SUM(aktion IS NOT NULL) FROM auswahl_schatten").fetchone()
        zeilen = [dict(r) for r in conn.execute(
            "SELECT lauf, gruppe, symbol, platz, von, k, gewaehlt, "
            "entwicklung, marktzustand, aktion FROM auswahl_schatten "
            "ORDER BY id DESC LIMIT 60")]
        je_gruppe = {r[0]: {"zeilen": r[1], "gewaehlt": r[2]} for r in
                     conn.execute(
                         "SELECT gruppe, COUNT(*), SUM(gewaehlt) "
                         "FROM auswahl_schatten GROUP BY gruppe")}
        aus["auswahl"] = {
            "zeilen": n or 0, "laeufe": laeufe or 0,
            "gewaehlt": gewaehlt or 0, "mit_aktion": mit_aktion or 0,
            "je_gruppe": je_gruppe,
            "juengste": zeilen,
            "hinweis": ("`gewaehlt=1, aktion=NULL` heisst 'ausgewaehlt, aber "
                        "der Bestand kam zuerst dran' oder 'noch nicht "
                        "beurteilt' - nicht 'abgelehnt'. Nur die Gewaehlten "
                        "koennen ueberhaupt eine Aktion haben."),
        }
    else:
        aus["auswahl"] = {"nicht_vorhanden": "Tabelle fehlt (aeltere Datei)"}

    # --- DIE ANLASSMESSUNG (16.08.2026) -----------------------------------
    #
    # SIE FEHLTE, und das fiel erst auf, als sie gebraucht wurde. Die Stufe
    # schreibt seit dem 15.08. mit, seit dem 16.08. SPERRT sie - und der
    # Export trug den Block nicht. Um zu sehen, ob die Sperre greift, musste
    # das DB-Backup ausgepackt werden.
    #
    # NICHT DIE ROHZEILEN. Es sind ueber 2.600 in 15 Stunden; die JSON ist
    # ohnehin 155 MB. Exportiert wird die AUSWERTUNG - je Instrument und je
    # Block -, also genau das, was `messe_anlass.py` druckt.
    if "anlass_beobachtung" in vorhanden:
        import collections as _c
        roh = [dict(r) for r in conn.execute(
            "SELECT instrument, wuerde_sperren_voll, wuerde_sperren_asset, "
            "alter_stunden, geaenderte_bloecke FROM anlass_beobachtung "
            "WHERE erfasst_am >= datetime('now', '-7 days')")]
        je_instr, schuld = {}, _c.Counter()
        mit_vorgaenger, abstaende = 0, []
        for r in roh:
            i = str(r["instrument"])
            e2 = je_instr.setdefault(i, {"n": 0, "voll": 0, "asset": 0})
            e2["n"] += 1
            e2["voll"] += int(r["wuerde_sperren_voll"] or 0)
            e2["asset"] += int(r["wuerde_sperren_asset"] or 0)
            if r["alter_stunden"] is not None:
                mit_vorgaenger += 1
                abstaende.append(float(r["alter_stunden"]))
                for b in str(r["geaenderte_bloecke"] or "").split(","):
                    if b:
                        schuld[b] += 1
        abstaende.sort()
        aus["anlass"] = {
            "beobachtungen": len(roh),
            "je_instrument": je_instr,
            "mit_vorgaenger": mit_vorgaenger,
            "abstand_median_h": (abstaende[len(abstaende) // 2]
                                 if abstaende else None),
            "geaenderte_bloecke": dict(schuld.most_common()),
            "hinweis": ("Die Stufe sitzt VOR dem Cooldown - sie sieht jedes "
                        "Symbol, auch die, die der Cooldown danach entfernt. "
                        "Die Quote ist deshalb NICHT der Anteil vermeidbarer "
                        "Modellaufrufe."),
            # DIE EINSTELLUNG, NICHT NUR DIE WIRKUNG (17.08.2026).
            #
            # DER ANLASS ist eine Nutzerfrage: *"funktioniert der
            # Fingerabdruck?"* Der Abschnitt zeigte, dass gesperrt WURDE -
            # daraus liess sich schliessen, dass die Sperre an ist. Haette
            # sie AUS gestanden, saehe er genauso aus wie "es gab nichts zu
            # sperren". Zwei sehr verschiedene Lagen, ein Bild.
            #
            # ⚠️ DIE DATEI ALLEIN REICHT NICHT, auch wenn sie im Git liegt
            # (`Basisinfos/config.yaml`). Sie sagt, was eingespielt WURDE -
            # nicht, was das laufende Notebook geladen hat. Zwischen Pull
            # und Neustart liegt bei 70 % Ausfallzeit regelmaessig ein
            # halber Tag. Der Export sagt, was GALT.
        }
    else:
        aus["anlass"] = {"nicht_vorhanden": "Tabelle fehlt (aeltere Datei)"}
    # AUSSERHALB DES ZWEIGS - und das war kein Schoenheitsfehler. Mein
    # erster Entwurf haengte die Einstellung an den Ja-Zweig; fehlt die
    # Tabelle, verschwaende mit der Wirkung auch die Einstellung. Genau
    # dann will man sie aber wissen: "keine Zeilen" bei eingeschalteter
    # Sperre heisst etwas anderes als bei ausgeschalteter.
    aus["anlass"]["einstellungen"] = _anlass_einstellungen()
    return aus


def _konfiguration_und_makro(conn) -> dict:
    """Die vier Tabellen, die der Export bis zum 10.08. gar nicht kannte.

    Gefunden ueber `_spaltendrift()` selbst - der Waechter hat als Erstes auf
    seine eigenen Luecken gezeigt.

      asset_bitpanda_override   Von Hand gesetzte Zuordnungen. Eine Diagnose,
                                die sie nicht kennt, liest Bestaende falsch
                                und sucht den Fehler in der Logik.
      asset_dca_settings        Sparplan-Einstellungen je Asset.
      makro_analog_ergebnis     Ergebnis des Makro-Konstellationsvergleichs -
                                bisher nur in der App sichtbar.
      makro_historie_monat      Die Zeitreihe dahinter. VOLLSTAENDIG waeren es
                                1.185 Zeilen; exportiert werden die letzten
                                36 Monate plus die Spannweite, damit die
                                Groessenordnung nachvollziehbar bleibt, ohne
                                den Export aufzublaehen.
    """
    def hole(sql, *args):
        try:
            return [row_to_dict(r) for r in conn.execute(sql, args).fetchall()]
        except Exception as exc:  # noqa: BLE001
            return [{"nicht_lesbar": str(exc)}]

    monate = hole("SELECT * FROM makro_historie_monat "
                  "ORDER BY monat DESC LIMIT 36")
    try:
        spanne = conn.execute(
            "SELECT MIN(monat) a, MAX(monat) b, COUNT(*) n "
            "FROM makro_historie_monat").fetchone()
        spannweite = {"von": spanne["a"], "bis": spanne["b"],
                      "monate_gesamt": spanne["n"]}
    except Exception as exc:  # noqa: BLE001
        spannweite = {"nicht_lesbar": str(exc)}
    return {
        "asset_bitpanda_override": hole("SELECT * FROM asset_bitpanda_override"),
        "asset_dca_settings": hole("SELECT * FROM asset_dca_settings"),
        "makro_analog_ergebnis": hole(
            "SELECT * FROM makro_analog_ergebnis ORDER BY rowid DESC LIMIT 20"),
        "makro_historie_spannweite": spannweite,
        "makro_historie_letzte_36": monate,
    }


def _spaltendrift(conn) -> dict:
    """Was steht in der Datenbank, das dieser Export NICHT mitnimmt?

    DER ANLASS (Nutzer, 10.08.): *"stelle sicher, dass das NB-Analyseskript
    auch auf dem aktuellen Stand ist."* Der Abgleich ergab acht nicht erfasste
    Spalten bei den Hebel-Signalen und elf bei Spot - darunter
    `pipeline_version` (ohne die ein Vorher/Nachher-Vergleich ueber einen
    Umbau hinweg nicht trennbar ist) und `regime_source`, das auf der
    Hebel-Seite laengst erfasst war und auf der Spot-Seite fehlte.

    Das Skript hat seit 2026-07-18 den Anspruch, EIN versioniertes Skript
    statt zweier driftender Kopien zu sein. Gedriftet ist es trotzdem - nur
    gegen das SCHEMA statt gegen eine Zweitkopie, und deshalb unbemerkt.

    Diese Funktion macht die Drift zu einer Zeile im Export. Sie meldet, was
    fehlt, statt es zu ergaenzen: welche Spalte gebraucht wird, ist eine
    inhaltliche Entscheidung. Bewusste Ausschluesse stehen in `_BEWUSST_OHNE`
    und tauchen hier nicht auf - wer etwas dort eintraegt, hat entschieden."""
    aus: dict = {"spalten": {}, "tabellen": {}}
    for tabelle, spalten in (("hebel_signals", _HEBEL_SIGNAL_SPALTEN),
                             ("signals", _SPOT_SIGNAL_SPALTEN)):
        try:
            vorhanden = [r[1] for r in conn.execute(
                f"PRAGMA table_info({tabelle})")]
        except Exception as exc:  # noqa: BLE001
            aus["spalten"][tabelle] = {"nicht_lesbar": str(exc)}
            continue
        fehlend = [s for s in vorhanden if s not in spalten
                   and not any(e in s for e in _BEWUSST_OHNE)]
        aus["spalten"][tabelle] = {
            "spalten_gesamt": len(vorhanden), "nicht_exportiert": fehlend}

    alle = {r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' "
        "AND name NOT LIKE 'sqlite_%'")}
    quelle = Path(__file__).read_text(encoding="utf-8")
    aus["tabellen"] = {
        "gesamt": len(alle),
        "nicht_erwaehnt": sorted(t for t in alle if t not in quelle
                                 and t not in _TABELLEN_OHNE),
        "bewusst_ohne": _TABELLEN_OHNE,
    }
    return aus


def _llm_kontingent(conn) -> dict:
    """Neu (2026-08-10) - derselbe blinde Fleck wie oben, einen Anbieter
    weiter.

    Am 09.08. stand die Produktion einen ganzen Tag still, weil Messlaeufe am
    Desktop Geminis Tagesbudget aufgebraucht hatten. Der Verbrauch liess sich
    hinterher NUR aus Logdateien schaetzen - exakt die Muehsal, die der
    Kommentar bei `_coingecko_kontingent()` fuer CoinGecko beschreibt.

    DREI EIGENHEITEN gegenueber dem CoinGecko-Zaehler:

      je MODELL     Google begrenzt `...PerDayPerProjectPerModel...`: 500
                    Aufrufe pro Tag, pro Projekt, pro Modell (am 09.08. aus
                    Googles eigenem Fehlerkoerper gemessen). Deshalb steht in
                    `source` "gemini:<modell>", nicht nur "gemini".
      Pazifik       Der Modellzaehler laeuft auf Googles Tagesgrenze
                    (Mitternacht Pazifik), der Anbieterzaehler weiter auf UTC.
                    Beide werden exportiert, damit der Versatz sichtbar ist
                    statt zu verwirren.
      geraetelokal  Das Kontingent haengt am API-SCHLUESSEL, nicht am Geraet.
                    Dieser Zaehler sieht NUR, was dieses Geraet verbraucht hat.
                    Steht er niedrig und der Anbieter weist trotzdem ab, ist
                    das kein Widerspruch - dann ging das Budget woanders drauf.
                    Genau dieser Fall war der 09.08.
    """
    zeilen = conn.execute(
        "SELECT source, tag, anzahl FROM api_call_kontingent_taeglich "
        "WHERE source LIKE 'gemini%' OR source LIKE 'openrouter%' "
        "OR source LIKE 'mistral%' OR source LIKE 'zai%' "
        "ORDER BY tag ASC, source ASC"
    ).fetchall()
    try:
        from api.gemini import TAGESBUDGET_JE_MODELL, _kontingent_tag
        heute_pazifik, grenze = _kontingent_tag(), TAGESBUDGET_JE_MODELL
    except Exception:  # noqa: BLE001
        heute_pazifik, grenze = None, None
    heute = [row_to_dict(r) for r in zeilen if r["tag"] == heute_pazifik]

    # DIE GEGENRECHNUNG GLEICH MIT (O-30, 15.08.2026).
    #
    # Die Lesehilfe unten sagt seit jeher, dass `gemini` auf den UTC-Tag zaehlt
    # und `gemini:<modell>` auf den Pazifik-Tag. Trotzdem habe ich die beiden
    # ZWEIMAL verglichen und daraus einen Mehrverbrauch abgeleitet - erst
    # "Faktor 1,9", dann "1,41". Beides war dieselbe Verschiebung: am 14.08.
    # fehlten der UTC-Summe 93 Aufrufe, am 15.08. hatte sie 93 zuviel.
    #
    # EINE ERKLAERUNG, DIE DANEBEN STEHT, WIRD UEBERLESEN. Deshalb rechnet der
    # Export den Versatz jetzt selbst aus und benennt ihn. Wer die Zahlen
    # vergleicht, findet die Antwort an derselben Stelle wie die Frage.
    versatz = []
    tage = sorted({r["tag"] for r in zeilen})
    for t in tage[-7:]:
        utc = sum(r["anzahl"] for r in zeilen
                  if r["tag"] == t and r["source"] == "gemini")
        pazifik = sum(r["anzahl"] for r in zeilen
                      if r["tag"] == t and str(r["source"]).startswith("gemini:"))
        if utc or pazifik:
            versatz.append({"tag": t, "gemini_utc": utc,
                            "gemini_pazifik_summe": pazifik,
                            "differenz": utc - pazifik})
    return {
        "tag_pazifik": heute_pazifik,
        "tagesgrenze_je_modell": grenze,
        "heute_je_quelle": heute,
        "taeglich_verlauf": [row_to_dict(r) for r in zeilen],
        "tagesgrenzen_versatz": versatz,
        "lesehilfe": (
            "source 'gemini:<modell>' zaehlt auf Googles Pazifik-Tag gegen "
            "500/Tag je Modell; source 'gemini' zaehlt auf UTC-Tag und ist "
            "der Wert, den der budget_allocator liest. Beide Zaehler sehen "
            "NUR dieses Geraet - das Kontingent haengt am Schluessel. "
            "ACHTUNG: die beiden sind NICHT vergleichbar - sie zaehlen "
            "dieselben Aufrufe auf verschiedenen Tagesgrenzen. Der Unterschied "
            "steht in `tagesgrenzen_versatz` und hebt sich ueber zwei Tage auf; "
            "eine Differenz dort ist KEIN Mehrverbrauch."),
    }


# --- Log-Auszug (2026-07-18, siehe Modul-Docstring) ---------------------
# Format aus main.py::logging.basicConfig(): "%(asctime)s %(levelname)s
# %(name)s: %(message)s" - asctime ist "YYYY-MM-DD HH:MM:SS,mmm".
_LOG_ZEILEN_MUSTER = re.compile(
    r"^(?P<zeit>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}),\d{3} (?P<level>\S+) (?P<logger>\S+): (?P<nachricht>.*)$"
)
_JOB_FEHLSCHLAG_MUSTER = re.compile(r"(fehlgeschlagen|verpasst \(Misfire\))")
_GROQ_ERSCHOEPFT_MUSTER = re.compile(r"Groq: \d+ Fehlschlaege in Folge")


def _deribit_cross_check_verlauf(conn) -> dict:
    """Neu (2026-07-26, Deribit-Optionsmarkt-Anreicherung, siehe
    project_deribit_optionsmarkt_anreicherung.md) - der rohe DVOL-/Skew-Wert
    wird NIRGENDS dauerhaft gespeichert (Live-Fetch pro Signal-Lauf, siehe
    agent/krypto/optionsmarkt.py Modul-Docstring) und steckt nur transient in
    `facts_json`, das dieses Skript sonst bewusst ausschliesst (siehe
    Spaltenauswahl-Kommentar oben). Ohne diese Sektion waere die Frage "hat
    der Deribit-Cross-Check ueberhaupt je etwas bewirkt, und war er
    zutreffend" NIE rueckwirkend beantwortbar - Deribit selbst liefert keine
    historischen Options-Skew-Snapshots nach Verfall. Deshalb: gezielter,
    schlanker Parse NUR des `optionsmarkt`-Teilobjekts aus facts_json (nicht
    der gesamte Blob) je Hebel-Signal, zusammen mit den bereits andernorts
    exportierten Begleitwerten (confidence_pct/gegenargument/outcome_status),
    damit spaeter geprueft werden kann, ob ein Deribit-basierter Widerspruch
    im gegenargument-Text mit dem tatsaechlichen Ausgang korrelierte."""
    rows = conn.execute(
        "SELECT symbol, richtung, action, created_at, confidence_pct, gegenargument, "
        "outcome_status, outcome_realisiertes_crv, facts_json "
        "FROM hebel_signals ORDER BY created_at ASC"
    ).fetchall()
    eintraege = []
    for r in rows:
        try:
            facts = json.loads(r["facts_json"]) if r["facts_json"] else {}
        except (TypeError, json.JSONDecodeError):
            continue
        optionsmarkt = facts.get("optionsmarkt")
        if not optionsmarkt:
            continue
        eintraege.append({
            "symbol": r["symbol"], "richtung": r["richtung"], "action": r["action"],
            "created_at": r["created_at"], "confidence_pct": r["confidence_pct"],
            "gegenargument": r["gegenargument"],
            "outcome_status": r["outcome_status"], "outcome_realisiertes_crv": r["outcome_realisiertes_crv"],
            "dvol_prozent": optionsmarkt.get("dvol_prozent"),
            "skew_prozentpunkte": optionsmarkt.get("skew_prozentpunkte"),
        })
    return {
        "anzahl_mit_optionsmarkt_fakt": len(eintraege),
        "anzahl_mit_gegenargument": sum(1 for e in eintraege if e["gegenargument"]),
        "eintraege": eintraege,
    }


def _zai_gegenpruefung_verlauf(conn) -> dict:
    """Neu (2026-07-26, Z.ai-Gegenpruefungslogik, siehe
    project_zai_gegenpruefungslogik.md) - anders als der Deribit-Cross-Check
    oben sind `zai_gegenpruefung_urteil`/`zai_gegenpruefung_kurzbegruendung`
    bereits als eigene Spalten in `_HEBEL_SIGNAL_SPALTEN` erfasst (echte
    persistente Felder, kein transienter facts_json-Wert) - diese Sektion ist
    deshalb reine Aggregations-Bequemlichkeit (analog konfidenz_kalibrierung/
    provider_performance), damit die zentrale Beobachtungsfrage ('wie oft
    widerspricht Z.ai der eigenen Begruendung, und korreliert das mit dem
    tatsaechlichen Signal-Ausgang?') nicht bei jeder Analyse neu aus den
    Rohspalten rekonstruiert werden muss. Phase 1 bleibt rein beobachtend
    (kein Gate) - siehe reference_offene_zeitbasierte_beobachtungspunkte.md.

    BUGFIX (2026-07-26, spaeter am selben Tag - Nutzer-Nachfrage nach dem
    LLM1-vs-Z.ai-Richtungsvergleich): diese Funktion wurde beim Bau des
    zweiten, unabhaengigen Z.ai-Calls (`zai_eigene_richtung`/
    `zai_uebereinstimmung`/`zai_richtung_kurzbegruendung`, siehe
    agent/krypto/gegenpruefung.py Punkt 2) NICHT mit erweitert - weder die
    SELECT-Spaltenliste noch der WHERE-Filter kannten die 3 neuen Felder.
    Zwei Faelle waren dadurch unsichtbar: (1) beide Calls liefen und lieferten
    Ergebnisse, aber der Richtungs-Teil wurde nie angezeigt, (2) der
    Konsistenz-Call schlug fehl, aber der Richtungs-Call gelang - so ein
    Datensatz wurde durch den alten WHERE-Filter (nur auf
    `zai_gegenpruefung_urteil` gefiltert) komplett verschluckt, obwohl er
    echte Z.ai-Ergebnisse enthielt. Filter jetzt auf ODER umgestellt, damit
    kein teilweise erfolgreicher Call mehr verloren geht."""
    rows = conn.execute(
        "SELECT symbol, richtung, action, created_at, confidence_pct, "
        "zai_gegenpruefung_urteil, zai_gegenpruefung_kurzbegruendung, "
        "zai_eigene_richtung, zai_uebereinstimmung, zai_richtung_kurzbegruendung, "
        "outcome_status, outcome_realisiertes_crv, "
        # ⚠️ DIE SCHATTENSPALTEN GEHOEREN DAZU (22.08.2026). Ohne sie sah es
        # so aus, als koennte Rolle G grundsaetzlich nicht ausgewertet
        # werden: 1.046 von 1.118 Gegenpruefungen laufen auf HALTEN, und
        # HALTEN traegt in `outcome_status` immer "nicht_anwendbar".
        #
        # DER AUSGANG EXISTIERT ABER - nur in einer anderen Spalte. Ein
        # selbst gewaehltes HALTEN mit gesetzten Zonen wird von
        # `check_signal_selbst_halten_outcome` aufgeloest und landet in
        # `selbst_halten_outcome_*`. Die Abfrage hat sie nie gelesen.
        #
        # Damit war der Befund "93,9 % der Aufrufe sind nie auswertbar" nur
        # zur Haelfte richtig: sie sind nicht auswertbar UEBER DIESE SPALTE.
        "selbst_halten_outcome_status, "
        "selbst_halten_outcome_realisiertes_crv, ist_reines_llm_halten "
        # ⚠️⚠️ QUELLE UMGESTELLT VON `hebel_signals` AUF `signals`
        # (03.09.2026, N-18/G-a). `hebel_signals` ist seit S6b (22.08.) tot
        # - der Hebel faellt seither aus der EINEN Kette an, die in
        # `signals` schreibt (Kapitel 88). Gegengeprueft: juengste Zeile in
        # `hebel_signals` stammt vom 10.08. Diese Funktion zaehlte seither
        # eine erstarrte Tabelle UND ein abgeschaltetes Vokabular
        # (`konsistent`/`widerspruch`, tot seit 16.08.) - drei Wochen lang,
        # ohne dass es auffiel.
        "FROM signals WHERE zai_gegenpruefung_urteil IS NOT NULL "
        "OR zai_eigene_richtung IS NOT NULL "
        "ORDER BY created_at ASC"
    ).fetchall()
    eintraege = [row_to_dict(r) for r in rows]
    # ⚠️ ALTE SCHLUESSEL BLEIBEN (additiv) - jetzt EHRLICH statt TOT: sie
    # lesen aus derselben, jetzt lebendigen Tabelle und zeigen zurecht 0,
    # weil niemand mehr `konsistent`/`widerspruch` schreibt. Wer sie im
    # JSON-Export findet, bekommt keine falsche Zahl mehr, sondern eine
    # wahre Null.
    from agent.zweite_meinung import einwand_liegt_vor as _elv9
    return {
        "anzahl_gesamt": len(eintraege),
        "anzahl_konsistent": sum(1 for e in eintraege if e["zai_gegenpruefung_urteil"] == "konsistent"),
        "anzahl_widerspruch": sum(1 for e in eintraege if e["zai_gegenpruefung_urteil"] == "widerspruch"),
        "anzahl_richtung_gesamt": sum(1 for e in eintraege if e["zai_eigene_richtung"] is not None),
        "anzahl_uebereinstimmung": sum(1 for e in eintraege if e["zai_uebereinstimmung"] == "ja"),
        "anzahl_abweichung": sum(1 for e in eintraege if e["zai_uebereinstimmung"] == "nein"),
        # NEU (03.09.2026, G-a): das LEBENDIGE Vokabular seit dem 17.08. -
        # "ja" heisst hier EINWAND, nicht Zustimmung (siehe
        # `zweite_meinung.einwand_liegt_vor()`-Docstring).
        "anzahl_einwand": sum(1 for e in eintraege
                              if _elv9(e["zai_gegenpruefung_urteil"]) is True),
        "anzahl_kein_einwand": sum(1 for e in eintraege
                                   if _elv9(e["zai_gegenpruefung_urteil"]) is False),
        "anzahl_unklar": sum(1 for e in eintraege
                             if str(e["zai_gegenpruefung_urteil"] or "").strip().lower() == "unklar"),
        "eintraege": eintraege,
    }


def _oi_fakten_verlauf(conn) -> dict:
    """Neu (2026-07-28, OI-Squeeze-Divergenz + Funding-Rate-Perzentil, siehe
    project_oi_squeeze_funding_perzentil.md) - identisches Prinzip wie
    _deribit_cross_check_verlauf() oben: beide Fakten stecken nur transient
    im `antizyklisch`-Teilobjekt von `facts_json`, gezielter Parse NUR dieser
    zwei Werte (nicht der gesamte Blob). Anders als beim Deribit-Cross-Check
    (nur Hebel) wurde dieses Feature bewusst fuer Spot UND Hebel gebaut (siehe
    Mengenanalyse im Modul-Docstring-Nachtrag) - deshalb BEIDE Tabellen
    (`signals`+`hebel_signals`), mit einer `pipeline`-Spalte zur
    Unterscheidung. Ohne diese Sektion waere insbesondere die Frage "liefert
    das Funding-Perzentil ueberhaupt Werte, oder fehlt am frisch deployten
    Notebook noch die Mindesthistorie (MIN_FUNDING_PERZENTIL_PUNKTE)" nicht
    beantwortbar, ohne facts_json manuell durchzugehen."""
    eintraege = []
    for tabelle, pipeline in (("signals", "spot"), ("hebel_signals", "hebel")):
        rows = conn.execute(
            f"SELECT symbol, action, created_at, confidence_pct, "
            f"outcome_status, facts_json FROM {tabelle} ORDER BY created_at ASC"
        ).fetchall()
        for r in rows:
            try:
                facts = json.loads(r["facts_json"]) if r["facts_json"] else {}
            except (TypeError, json.JSONDecodeError):
                continue
            antizyklisch = facts.get("antizyklisch") or {}
            squeeze = antizyklisch.get("squeeze_divergenz")
            funding_perz = antizyklisch.get("funding_rate_perzentil")
            if squeeze is None and funding_perz is None:
                continue
            eintraege.append({
                "pipeline": pipeline, "symbol": r["symbol"], "action": r["action"],
                "created_at": r["created_at"], "confidence_pct": r["confidence_pct"],
                "outcome_status": r["outcome_status"],
                "squeeze_divergenz": squeeze, "funding_rate_perzentil": funding_perz,
            })
    return {
        "anzahl_mit_squeeze_divergenz": sum(1 for e in eintraege if e["squeeze_divergenz"] is not None),
        "squeeze_divergenz_verteilung": haeufigkeit(eintraege, "squeeze_divergenz"),
        "anzahl_mit_funding_rate_perzentil": sum(1 for e in eintraege if e["funding_rate_perzentil"] is not None),
        "eintraege": eintraege,
    }


def _log_dateien(log_pfad: Path) -> list[Path]:
    """Aelteste zuerst, damit _log_zeilen_im_fenster() den Zeitfortschritt
    korrekt verfolgen kann - RotatingFileHandler haengt .1/.2/.3 AN (ersetzt
    nicht die Endung), .3 ist die aelteste Rotation, siehe main.py."""
    rotierte = [log_pfad.with_name(log_pfad.name + f".{i}") for i in (3, 2, 1)]
    return [p for p in rotierte if p.exists()] + ([log_pfad] if log_pfad.exists() else [])


def _log_zeilen_im_fenster(log_pfad: Path, stunden: int) -> list[str]:
    """Liest die (ggf. rotierte) Log-Datei und behaelt nur Zeilen (inkl.
    mehrzeiliger Tracebacks) seit `stunden` Stunden. Reine Textzeilen ohne
    Zeitstempel-Praefix (Traceback-Fortsetzungszeilen) werden dem zuletzt
    gesehenen, im Fenster liegenden Log-Eintrag zugerechnet."""
    grenze = datetime.now() - timedelta(hours=stunden)
    ergebnis: list[str] = []
    im_fenster = False
    for datei in _log_dateien(log_pfad):
        for zeile in datei.read_text(encoding="utf-8", errors="replace").splitlines():
            treffer = _LOG_ZEILEN_MUSTER.match(zeile)
            if treffer:
                try:
                    zeitpunkt = datetime.strptime(treffer.group("zeit"), "%Y-%m-%d %H:%M:%S")
                    im_fenster = zeitpunkt >= grenze
                except ValueError:
                    im_fenster = False
            if im_fenster:
                ergebnis.append(zeile)
    return ergebnis


def _makro_lage() -> dict:
    """O54 (15.10.2026, K-ML-1): die Makro-Lage so, wie Statusseite und Mails sie zeigen (agent.makro_lage.stand), nur lesend."""
    try:
        from agent import makro_lage as _ML
        return _ML.stand()
    except Exception as exc:                                             # noqa: BLE001
        return {"fehler": "%s: %s" % (type(exc).__name__, exc)}


def _regel0_messstand() -> dict:
    """O21 Stufe 1 (17.10.2026, K-O21-1): Messstand der REGEL0 im Betrieb wie Statusseite und Mail, dazu die echten Trades - nur lesend."""
    try:
        import sqlite3 as _sq
        from agent import betriebslage as _BL
        from agent import regel0_nachlader as _NL
        p = os.path.join(_NL.DATEN_VORGABE, "tradinginfotool.db")
        c = _sq.connect("file:%s?mode=ro" % p.replace("\\", "/"), uri=True, timeout=10) if os.path.exists(p) else None
        try:
            return _BL.regel0_messstand(_NL.DATEN_VORGABE, c)
        finally:
            if c is not None:
                c.close()
    except Exception as exc:                                             # noqa: BLE001
        return {"fehler": "%s: %s" % (type(exc).__name__, exc)}


def _asset_lage() -> dict:
    """G19 B4 (E-171, 07.11.2026, K-AL-1): Stand des Jobs asset_lage - letzter Lauf je Art (tag/signal) mit Alter, Karten und Zustaenden je
    Quelle, Verzug der Signalkarten, Schalter. Nur lesend (``asset_lage.stand``)."""
    try:
        from agent import asset_lage as _AL
        from agent import regel0_nachlader as _NL
        d = _AL.stand(_NL.DATEN_VORGABE)
        d["schalter"] = __import__("agent.regel0_groesse", fromlist=["x"]).asset_lage_aktiv()
        d["geraet"] = list(_NL.betrieb_erlaubt(_NL.DATEN_VORGABE))
        return d
    except Exception as exc:                                     # noqa: BLE001
        return {"fehler": "%s: %s" % (type(exc).__name__, exc)}


def _season_ampel() -> dict:
    """P19 (17.10.2026, K-SP-4): die Season-Ampel so, wie Statusseite und Mails sie zeigen (agent.season_ampel.uebersicht), dazu die
    letzten Laeufe, die Meldungen und die Einstiegs-Kandidaten (A3) - nur lesend."""
    try:
        import sqlite3 as _sq
        from agent import season_ampel as _SA
        from agent import spot_abbau as _AB
        from agent import regel0_nachlader as _NL
        d = _SA.uebersicht()
        d["schalter_mail"] = __import__("agent.regel0_groesse", fromlist=["x"]).season_ampel_aktiv()   # E-124 (18.10.2026), K-SP-6
        d["kandidaten"] = _AB.kandidaten(_NL.DATEN_VORGABE)
        p = os.path.join(_NL.DATEN_VORGABE, _SA.ABLAGE)
        if os.path.exists(p):
            c = _sq.connect("file:%s?mode=ro" % p.replace("\\", "/"), uri=True, timeout=10)
            try:
                if c.execute("SELECT 1 FROM sqlite_master WHERE name='ampel_lauf'").fetchone():
                    d["laeufe"] = c.execute("SELECT am, status, fehler, letzter_tag, stufe, seit, tage, revision_b3 FROM ampel_lauf "
                                            "ORDER BY am DESC LIMIT 5").fetchall()
                    d["meldungen"] = c.execute("SELECT am, stufe, seit, art, mail_am FROM ampel_meldung ORDER BY am DESC LIMIT 5").fetchall()
            finally:
                c.close()
        return d
    except Exception as exc:                                             # noqa: BLE001
        return {"fehler": "%s: %s" % (type(exc).__name__, exc)}


def _spot_b4_fuenftel() -> dict:
    """L-1 (25.10.2026, K-B4-D1; Nutzer: *"auch Werte welche nicht auf Binance sind sollten enthalten sein"*): das B4-Fuenftel ALLER
    Bestaende am juengsten fertigen Stichtag - auch der Coins ausserhalb Binance (B4 rechnet sie mit den Kursen der Produktion) - und
    das obere Fuenftel je Klasse als Auskunft. Nur lesend aus spot_betrieb.db (agent.spot_abbau.letzte_fuenftel, abbau_universum)."""
    try:
        import sqlite3 as _sq
        from agent import spot_abbau as _AB
        from agent import regel0_nachlader as _NL
        d = {"je_bestand": {s: {"stichtag": t, "fuenftel": f, "klasse": k, "grund": g}
                            for s, (t, f, k, g) in _AB.letzte_fuenftel(_NL.DATEN_VORGABE).items()}}
        p = os.path.join(_NL.DATEN_VORGABE, _AB.ABLAGE)
        if os.path.exists(p):
            c = _sq.connect("file:%s?mode=ro" % p.replace("\\", "/"), uri=True, timeout=10)
            try:
                if c.execute("SELECT 1 FROM sqlite_master WHERE name='abbau_universum'").fetchone():
                    t = c.execute("SELECT MAX(stichtag) FROM abbau_universum").fetchone()[0]
                    d["universum_stichtag"] = t
                    d["oberes_fuenftel"] = {k: [r[0] for r in c.execute(
                        "SELECT bitpanda FROM abbau_universum WHERE stichtag=? AND klasse=? AND fuenftel=5 ORDER BY perzentil DESC",
                        (t, k))] for k in ("H", "M", "S")}
            finally:
                c.close()
        return d
    except Exception as exc:                                             # noqa: BLE001
        return {"fehler": "%s: %s" % (type(exc).__name__, exc)}


def _regel0_reihenbeginn() -> dict:
    """W-1 (26.10.2026, E-156/E-157, K-R0-ST0): der REIHENBEGINN je Asset, mit dem die REGEL0 am NB rechnet (`erster_anker` des
    juengsten Monatspakets data/regel0_modelle/regel0_modell_<Monat>.pkl). Nach E-139 haengt das gemessene Plus an der Reife ab
    diesem Beginn (>= 1 Jahr) - hier wird belegt, ob der NB denselben Beginn hat wie die Desktop-Referenz (Abgleich am Desktop,
    `Rechenkern_02_10/p97_w1_reihenbeginn_abgleich.py`). Nur lesend; die Pruefsumme prueft `lade_paket`."""
    try:
        import glob as _gl
        from datetime import datetime as _dt, timedelta as _td
        from agent import regel0_nachlader as _NL
        from agent import regel0_rechnung as _RR
        from agent import regel0_stundenlauf as _RS
        pfade = sorted(_gl.glob(os.path.join(_NL.DATEN_VORGABE, _RS.MODELL_ORDNER, "regel0_modell_*.pkl")))
        if not pfade:
            return {"fehler": "kein Monatspaket gefunden"}
        try:
            pk = _RR.lade_paket(pfade[-1])
        except SystemExit as exc:                                        # lade_paket bricht bei falscher Pruefsumme mit SystemExit ab
            return {"fehler": str(exc), "datei": os.path.basename(pfade[-1])}
        b0 = _dt(2020, 1, 1)
        je = {s: (b0 + _td(hours=int(h))).strftime("%Y-%m-%d %H:%M") for s, h in sorted((pk.get("erster_anker") or {}).items())}
        return {"datei": os.path.basename(pfade[-1]), "monat": pk.get("monat"), "assets": len(je),
                "reif_ab_tage": int(_RR.K2.JAHR_H // 24), "je_symbol": je,
                "beginn_ab_2023_09": sorted(s for s, t in je.items() if t >= "2023-09-01")}
    except Exception as exc:                                             # noqa: BLE001
        return {"fehler": "%s: %s" % (type(exc).__name__, exc)}


def _termine_vorschau() -> dict:
    """O52 (15.10.2026, K-TM-1): die naechsten Makro-Termine so, wie die REGEL0-Mail sie sieht (agent.termin_fakt) - CPI und
    Arbeitsmarkt aus FRED, FOMC aus der festen Liste. Belegt am NB, dass FRED kuenftige Termine liefert (bis 15.10. kam nie einer)
    und wie weit die FOMC-Liste reicht. Gibt KEINEN Schluessel aus."""
    try:
        import config as _cfg
        from datetime import datetime as _dt, timedelta as _td, timezone as _tz
        from agent import termin_fakt as _TF

        _cfg.load_env()
        jetzt = _dt.now(_tz.utc)
        d = _TF.termine(jetzt, jetzt + _td(days=40))
        return {"termine": [{"art": e["art"], "utc": e["utc"].strftime("%Y-%m-%d %H:%M")} for e in d["termine"]],
                "nicht_abgefragt": d["nicht_abgefragt"], "fomc_liste_bis": d["fomc_bis"].isoformat(),
                "schluessel_vorhanden": bool(os.environ.get("FRED_API_KEY"))}
    except Exception as exc:                                             # noqa: BLE001
        return {"fehler": "%s: %s" % (type(exc).__name__, exc)}


def _austausch_eingang() -> dict:
    """P22 (15.10.2026, Nutzer: *"pruefen wir, wie kommen die Daten auf das NB?"*): was liegt fuer DIESES Geraet im Austauschordner
    bereit - und ist es vollstaendig angekommen (Pruefsumme)? Nur lesend."""
    aus = {}
    try:
        import ergaenze_umlauf_nb as _EN
        q = _EN.finde_quelle()
        if q is None:
            return {"umlauf_ergaenzung": {"vorhanden": False}}
        if _EN.gesperrt():                                           # E-212: kein Angebot eines abgeschalteten Schritts
            return {"umlauf_ergaenzung": {"vorhanden": True, "pfad": str(q), "gesperrt": "E-212 - Umlauf-Verlauf aus, nicht einspielen"}}
        p = _EN.pruefen(q)
        aus["umlauf_ergaenzung"] = {"vorhanden": True, "pfad": p["quelle"], "mb": p["quelle_mb"], "zeilen": p["zeilen"],
                                    "pruefsumme_ok": p["pruefsumme_ok"], "bis_exklusiv": p["bis_exklusiv"],
                                    "ziel_marke": p.get("marke"), "erster_nb": p.get("erster_nb"),
                                    "schon_eingespielt": p.get("schon_eingespielt"), "wuerde_einfuegen": p.get("wuerde_einfuegen")}
    except Exception as exc:                                     # noqa: BLE001
        aus["umlauf_ergaenzung"] = {"fehler": "%s: %s" % (type(exc).__name__, exc)}
    return aus


def _messbasen() -> dict:
    """In welcher FORM liegt jede Messbasis an DIESEM Geraet?

    ⚠️⚠️ WARUM ES DIESEN ABSCHNITT GIBT (20.09.2026, Befund
    2.486-nb-abhaengigkeit, Nutzerhinweis ,kritische Abhaengigkeit`).
    Der Produktionscode liest VIER Datenbanken, die `git pull` nicht
    bringt - `*.db` steht in `.gitignore`. Drei davon liegen am Notebook
    absichtlich nur als SYMBOLLISTE (`baue_messbasis_paket.py`, 2.368),
    weil `marktrang.MESSBASIS` sie nur nach `SELECT DISTINCT symbol`
    fragt; die Werte kommen live. Die vierte, `messdaten.db`, fehlt dort
    ganz - entschieden am 02.09., weil `schnitt` kein Beitrag mehr ist.

    ⚠️ NICHTS DAVON STAND IN DER DIAGNOSE. Am 20.09. musste die Lage aus
    dem Quelltext, dem Austauschordner und 147 Logzeilen neu hergeleitet
    werden, obwohl sie seit dem 02.09. feststeht. Diese vier Zeilen
    ersparen das beim naechsten Mal.

    ⚠️⚠️ UND SIE SIND DIE FRUEHWARNUNG FUER DEN EINEN FALL, DER WEH TUT:
    `schnitt` ist mit +0,1858 R der staerkste gemessene Beitrag. Wird er
    je scharfgeschaltet, braucht das Notebook 1,5 GB, die sich weder
    pullen noch ueber den Austauschordner schieben lassen.

    Nur lesend (`mode=ro`), je Datei gekapselt - eine fehlende oder
    kaputte Datei ist hier ein ERGEBNIS, kein Fehler.
    """
    import agent.marktrang as _MR

    # (Groesse, Datumsspalte) - die Datei kommt aus `marktrang.MESSBASIS`,
    # damit sie nicht zweimal gepflegt wird (R-R11: dieselbe Quelle).
    DATUM = {"funding": ("funding", "datum"),
             "turnover": ("splycur", "datum"),
             "oi": ("terminmarkt_tag", "tag"),
             "schnitt": ("price_history_ohlc", "date")}
    heute = datetime.now(timezone.utc).date()
    aus = []
    for groesse, (datei, abfrage) in sorted(_MR.MESSBASIS.items()):
        z = {"groesse": groesse, "datei": datei}
        if not os.path.exists(datei):
            z["form"] = "fehlt"
            z["hinweis"] = ("am Notebook der Sollzustand fuer messdaten.db "
                            "(2.368: `schnitt` ist kein Beitrag) - fuer jede "
                            "ANDERE Datei ein Ausfall")
            aus.append(z)
            continue
        try:
            z["mb"] = round(os.path.getsize(datei) / 1024 ** 2, 1)
            c = sqlite3.connect("file:%s?mode=ro" % datei, uri=True)
            try:
                z["symbole"] = len(c.execute(abfrage).fetchall())
                marken = {r[0] for r in c.execute(
                    "SELECT name FROM sqlite_master WHERE type='table' "
                    "AND name IN ('_nur_symbolliste','_nur_betrieb')")}
                if "_nur_symbolliste" in marken:
                    z["form"] = "symbolliste"
                    z["hinweis"] = ("Sollzustand am Notebook - die Werte "
                                    "kommen live (2.368, 2.453-turnover)")
                elif "_nur_betrieb" in marken:
                    # ⚠️⚠️ DIE BETRIEBSKOPIE (20.09.2026). Sie sieht aus wie
                    # die Messbasis und ist es nicht - gekuerzt, ohne
                    # eingestellte Werte. Deshalb steht hier eine EIGENE
                    # Form, nicht `voll`: wer sie mit `voll` verwechselt,
                    # haelt eine Attrappe fuer die Wahrheit.
                    z["form"] = "betriebskopie"
                    # KORREKTUR 15.10.2026 (P22, Spot §54.4): die Marke hat je Datei EIGENE Spalten - messdaten.db
                    # (behalte_tage, mindest_kerzen, gebaut_am), umlaufmenge_cg.db (hinweis, tage, gebaut_am). Die feste
                    # Spaltenliste meldete die Mengendatei als "nicht lesbar", obwohl sie in Ordnung ist.
                    _sp_m = [r[1] for r in c.execute("PRAGMA table_info(_nur_betrieb)")]
                    _wahl = [x for x in ("behalte_tage", "mindest_kerzen", "tage", "gebaut_am") if x in _sp_m]
                    _r_m = c.execute("SELECT %s FROM _nur_betrieb LIMIT 1" % ", ".join(_wahl)).fetchone() if _wahl else None
                    _m = dict(zip(_wahl, _r_m or ()))
                    z["behalte_tage"] = _m.get("behalte_tage", _m.get("tage"))
                    z["mindest_kerzen"] = _m.get("mindest_kerzen")
                    z["marke_gebaut_am"] = _m.get("gebaut_am")
                    # KORREKTUR 15.10.2026: der Hinweis je Datei - die Mengendatei schreibt der Job externe_reihen fort, nicht
                    # der betriebsreihen_job (der Text stand fuer messdaten.db und wurde fuer jede Betriebskopie gezeigt)
                    z["hinweis"] = ("Sollzustand am Notebook - taeglich vom "
                                    "Job `externe_reihen` fortgeschrieben (Umlaufmenge); "
                                    "NICHT messen" if groesse == "turnover" else
                                    "Sollzustand am Notebook - taeglich vom "
                                    "`betriebsreihen_job` nachgezogen. "
                                    "NICHT messen (Survivorship, fehlende "
                                    "Historie)")
                    _t, _sp = DATUM[groesse]
                    # KORREKTUR 15.10.2026 (P22): `turnover` liegt seit 22.09. in umlaufmenge_cg.db - Tabelle `umlaufmenge`,
                    # nicht `splycur` (die alte Coin-Metrics-Datei). Die vorhandene Tabelle nehmen, nicht die aufgezaehlte.
                    _tabs = {r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")}
                    if _t not in _tabs and "umlaufmenge" in _tabs:
                        _t = "umlaufmenge"
                    _mx = c.execute("SELECT MAX(%s) FROM %s"
                                    % (_sp, _t)).fetchone()[0]
                    z["juengste_daten"] = str(_mx)[:19] if _mx else None
                    # P22 (15.10.2026): aeltester Tag und eingespielte Ergaenzung (K-UE-1: ab wann gibt es 90 T Mengenhistorie?)
                    _mn = c.execute("SELECT MIN(%s) FROM %s" % (_sp, _t)).fetchone()[0]
                    z["aelteste_daten"] = str(_mn)[:19] if _mn else None
                    if c.execute("SELECT name FROM sqlite_master WHERE name='_ergaenzung_eingespielt'").fetchone():
                        z["ergaenzung"] = [list(r) for r in c.execute("SELECT am, bis_exklusiv, angeboten, eingefuegt, sicherung "
                                                                       "FROM _ergaenzung_eingespielt ORDER BY am")]
                    try:
                        z["datenalter_tage"] = (
                            heute - datetime.strptime(
                                str(_mx)[:10], "%Y-%m-%d").date()).days
                    except Exception:                        # noqa: BLE001
                        z["datenalter_tage"] = None
                else:
                    z["form"] = "voll"
                    tab, sp = DATUM[groesse]
                    mx = c.execute("SELECT MAX(%s) FROM %s"
                                   % (sp, tab)).fetchone()[0]
                    z["juengste_daten"] = str(mx)[:19] if mx else None
                    try:
                        z["datenalter_tage"] = (
                            heute - datetime.strptime(
                            str(mx)[:10], "%Y-%m-%d").date()).days
                    except Exception:                        # noqa: BLE001
                        z["datenalter_tage"] = None
            finally:
                c.close()
        except Exception as exc:                             # noqa: BLE001
            z["form"] = "nicht lesbar"
            z["grund"] = "%s: %s" % (type(exc).__name__, exc)
        aus.append(z)
    # ---- ⚠️⚠️ DER NACHWEIS IST DIE WIRKUNG, NICHT DIE DATEI ----------
    #
    # Eine Datei kann daliegen und trotzdem nichts leisten: am 18.09. war
    # `messdaten.db` vorhanden, aber 12 Tage alt - und `schnitte()` gibt
    # ab 10 Tagen NICHTS zurueck. Die Zeile unten ist die einzige, die das
    # sichtbar macht (Befund 2.486-schnitt-tot).
    wirkung = {}
    try:
        import agent.marktrang as _MR2
        _MR2._SCHNITT_ZWISCHEN.pop("werte", None)
        wirkung["schnitt_symbole"] = len(_MR2.schnitte())
        wirkung["frischegrenze_tage"] = _MR2.SCHNITT_FRISCHE_TAGE
    except Exception as exc:                                 # noqa: BLE001
        wirkung["grund"] = "%s: %s" % (type(exc).__name__, exc)
    return {"hinweis": "welche Messbasis liegt an DIESEM Geraet und in "
                       "welcher Form - `symbolliste` und `betriebskopie` "
                       "sind am Notebook der Sollzustand, nicht ein Mangel",
            "je_groesse": aus,
            "wirkung": wirkung}


def _marktrang_ausfaelle(zeilen: list) -> dict:
    """Wie oft ist die Bewertungsgrundlage komplett ausgefallen?

    ⚠️⚠️ WARUM DAS EIGENS GEZAEHLT WIRD (19.09.2026, E5 zu Befund 2.482).
    Faellt `marktrang` aus, fehlen Funding UND Turnover fuer ALLE Symbole;
    jedes Potential liegt dann bei 0,000 und die Entscheiderstufe sperrt
    den ganzen Lauf. Das ist RICHTIG GEBAUT - keine Empfehlung ohne
    Grundlage - aber es sieht von aussen aus wie ein ruhiger Markt: der
    Lauf meldet `0 Signale` und `0 Fehler`.

    ⚠️ GEZAEHLT, NICHT GEMELDET. Gemessen am 19.09.: zweimal in 72 Stunden,
    beide Male ein Netzaussetzer von Minuten, und die Kette erholt sich im
    naechsten Lauf. Eine Mail je Vorfall waere Laerm; eine Zahl, die
    stillschweigend waechst, waere eine Luecke. Deshalb hier.
    """
    treffer = []
    for z in zeilen or ():
        if "MARKTRANG AUSGEFALLEN" not in str(z):
            continue
        t = str(z)[:19]
        treffer.append(t if t[:2] == "20" else "")
    return {"anzahl": len(treffer), "zeitpunkte": treffer[-20:]}


def _job_fehlschlaege_aus_log(zeilen: list[str]) -> list[dict]:
    """Extrahiert nur die eigentliche Fehlermeldungszeile (nicht den vollen
    Traceback, der bleibt im rohen log_auszug einsehbar) fuer jeden erkannten
    Job-Fehlschlag/-Ausfall - api_health_status haelt nur den JEWEILS LETZTEN
    Zustand je Quelle (PRIMARY KEY source), eine Historie ueber die Nacht ist
    nur ueber das Log rekonstruierbar."""
    treffer = []
    for zeile in zeilen:
        m = _LOG_ZEILEN_MUSTER.match(zeile)
        if m and m.group("level") in ("ERROR", "WARNING") and _JOB_FEHLSCHLAG_MUSTER.search(m.group("nachricht")):
            treffer.append({
                "zeitstempel": m.group("zeit"), "level": m.group("level"),
                "logger": m.group("logger"), "nachricht": m.group("nachricht"),
            })
    return treffer


def _groq_erschoepfung_aus_log(zeilen: list[str]) -> list[dict]:
    """Groq-Tageserschoepfungs-Ereignisse (2026-07-18, siehe
    agent/krypto/budget_allocator.py::_record_groq_failure()) - reiner
    In-Memory-Zustand, nirgends in der DB persistiert, nur ueber das Log
    sichtbar."""
    treffer = []
    for zeile in zeilen:
        m = _LOG_ZEILEN_MUSTER.match(zeile)
        if m and _GROQ_ERSCHOEPFT_MUSTER.search(m.group("nachricht")):
            treffer.append({"zeitstempel": m.group("zeit"), "nachricht": m.group("nachricht")})
    return treffer


def _kern_hebel_luecke(toggles: list) -> list:
    """G14 (03.11.2026, E-167): Kernwerte ohne REGEL0/Hebel - DIESELBE Rechnung wie Statusseite und Teilexport
    (``betriebslage.neuaufnahme_und_abgleich``: Schalter UND REGEL0-Daten). Faellt sie aus, nur der Schalter (Vermerk)."""
    try:
        from agent import betriebslage as _BL
        kl = _BL.neuaufnahme_und_abgleich().get("kern_luecke")
        if kl is not None:
            return kl
    except Exception as exc:                                 # noqa: BLE001
        print("  Kern-Luecke ueber betriebslage nicht lesbar: %s" % exc)
    from agent import kernwerte as _KW
    return _KW.luecke([t.get("symbol") for t in toggles if t.get("hebel_pruefung_erlaubt")]) + ["(nur Schalter geprueft)"]


def _auffaelligkeiten(hebel_rows: list[dict], spot_rows: list[dict]) -> list[dict]:
    """Leichte, regelbasierte Sanity-Checks (KEIN Ersatz fuer eine echte
    inhaltliche Bewertung, siehe Modul-Docstring) - filtert Kandidaten vor,
    bei denen ein Blick lohnt: ein gesetztes Risiko-Veto/nicht bestandenes
    Gate, das TROTZDEM nicht zu HALTEN gefuehrt hat, waere ein struktureller
    Bug in risk_gate.py::post_check() (das erzwingt HALTEN deterministisch,
    siehe dortige Doku) - sollte in der Praxis nie auftreten, ist aber genau
    der Fall, den ein Vorfilter zuverlaessiger findet als manuelles Scrollen.
    cash_veto bewusst NICHT geprueft - anders als risk_veto ist cash_veto=True
    bei bereits regelkonformem HALTEN der Normalfall, kein Hinweis auf einen
    Bug (siehe risk_gate.py::RiskPreCheckResult.cash_veto-Docstring)."""
    funde = []
    for assetklasse, rows in (("spot", spot_rows), ("hebel", hebel_rows)):
        for zeile in rows:
            if zeile.get("risk_veto") and zeile.get("action") != "HALTEN":
                funde.append({
                    "typ": "risk_veto_ohne_halten", "assetklasse": assetklasse,
                    "symbol": zeile.get("symbol"), "created_at": zeile.get("created_at"),
                    "action": zeile.get("action"), "risk_veto_reason": zeile.get("risk_veto_reason"),
                })
            # ⚠️ NUR FUER DIE ALTE KETTE (16.08.2026). In der Rollen-Kette
            # bedeutet `gate_passed = 0` etwas ANDERES: `_schreibe_nein()`
            # bucht damit die NEIN-MESSUNG - eine Zeile, die festhaelt, was
            # das Modell gesagt haette, obwohl keine Empfehlung herauskam.
            # Aktion und Flag stehen dort absichtlich nebeneinander.
            #
            # Ohne diese Unterscheidung meldete jeder Export dieselben 13
            # Scheinfunde (11 Verkaufsseite vom 14.08., 2x TURBO EROEFFNEN) -
            # und echte Funde gehen in solchem Rauschen unter. Derselbe
            # Fehlalarm-Typ wie die 11.970 Tracebacks aus einem 36-Minuten-
            # Fenster.
            if (zeile.get("quelle_kette") != "rollen"
                    and not zeile.get("gate_passed", True)
                    and zeile.get("action") not in ("HALTEN", None)):
                funde.append({
                    "typ": "gate_nicht_bestanden_ohne_halten", "assetklasse": assetklasse,
                    "symbol": zeile.get("symbol"), "created_at": zeile.get("created_at"),
                    "action": zeile.get("action"), "gate_reason": zeile.get("gate_reason"),
                })
    return funde


DB_BACKUP_ORDNER = (
    Path(_ZIEL_UEBERSCHREIBUNG) / "DB_Backups"
    if _ZIEL_UEBERSCHREIBUNG
    else _google_drive_wurzel() / "Claude_Austauschordner" / "DB_Backups"
)
DB_BACKUP_BEHALTEN = 7

# ⚠️ GOOGLE-DRIVE-PAPIERKORB (17.09.2026, Nutzermeldung ,Speicherplatz geht aus').
#
# Die ANZAHL der Sicherungen waechst nicht (Rotation oben, 7). Aber jede
# rotierte Sicherung (~130 MB) landet im Drive-Papierkorb, und jeder Export
# ueberschreibt `notebook_diagnose.json` (~270 MB) - die alte Fassung behaelt
# Drive als Version. Beides zaehlt 30 Tage lang zum Speicher: bei drei bis vier
# Exporten am Tag rund 1,5 GB taeglich. Den Papierkorb sieht dieses Skript
# nicht; es fuehrt deshalb Buch ueber das, was es selbst hineinschiebt, und
# warnt ab der Grenze. Nutzerentscheidung 17.09.: Warnung genuegt, er leert
# manuell und meldet es mit `python extract_notebook_diagnose.py --papierkorb-geleert`.
PAPIERKORB_PROTOKOLL = ZIEL_ORDNER.parent / "papierkorb_protokoll.json"
PAPIERKORB_FRIST_TAGE = 30
PAPIERKORB_WARNGRENZE_BYTES = 2 * 1024 ** 3


def _papierkorb_lese(pfad) -> dict:
    try:
        with io.open(pfad, encoding="utf-8") as fh:
            daten = json.load(fh)
        if isinstance(daten, dict) and isinstance(daten.get("eintraege"), list):
            return daten
    except (OSError, ValueError):
        pass
    return {"geleert_am": None, "eintraege": []}


def _papierkorb_schreibe(pfad, daten: dict) -> None:
    pfad = Path(pfad)
    pfad.parent.mkdir(parents=True, exist_ok=True)
    tmp = pfad.with_name(pfad.name + ".tmp")
    with io.open(tmp, "w", encoding="utf-8") as fh:
        json.dump(daten, fh, indent=1, ensure_ascii=False)
    tmp.replace(pfad)


def papierkorb_vermerke(eintraege, pfad=None, jetzt: datetime | None = None) -> dict:
    """Traegt ein, was dieser Lauf in Papierkorb oder Versionen geschoben hat
    (`eintraege` = [(art, name, bytes)]), verwirft Eintraege aelter als die
    Drive-Frist und gibt {bytes, anzahl, warnen, geleert_am} zurueck."""
    pfad = pfad or PAPIERKORB_PROTOKOLL
    jetzt = jetzt or datetime.now(timezone.utc)
    erstmals = not Path(pfad).exists()
    daten = _papierkorb_lese(pfad)
    grenze = jetzt - timedelta(days=PAPIERKORB_FRIST_TAGE)
    behalten = []
    for e in daten["eintraege"]:
        try:
            if datetime.fromisoformat(e["am"]) >= grenze:
                behalten.append(e)
        except (KeyError, TypeError, ValueError):
            pass
    for art, name, groesse in eintraege:
        if groesse:
            behalten.append({"am": jetzt.isoformat(), "art": art, "name": name, "bytes": int(groesse)})
    daten["eintraege"] = behalten
    _papierkorb_schreibe(pfad, daten)
    summe = sum(int(e.get("bytes") or 0) for e in behalten)
    return {"bytes": summe, "anzahl": len(behalten), "warnen": summe >= PAPIERKORB_WARNGRENZE_BYTES,
            "geleert_am": daten.get("geleert_am"), "erstmals": erstmals}


def papierkorb_geleert(pfad=None, jetzt: datetime | None = None) -> None:
    """Der Nutzer hat Papierkorb und alte Versionen geleert - Buch neu beginnen."""
    jetzt = jetzt or datetime.now(timezone.utc)
    _papierkorb_schreibe(pfad or PAPIERKORB_PROTOKOLL, {"geleert_am": jetzt.isoformat(), "eintraege": []})


def papierkorb_zeile(stand: dict) -> str:
    gb = ("%.1f" % (stand["bytes"] / 1024 ** 3)).replace(".", ",")
    if stand.get("geleert_am"):
        seit = "seit dem Leeren am %s" % str(stand["geleert_am"])[:10]
    else:
        seit = "in den letzten %d Tagen" % PAPIERKORB_FRIST_TAGE
    if stand.get("erstmals"):
        # das Buch beginnt erst jetzt - was frueher hineinging, sieht es nicht
        return ("  Google-Drive-Papierkorb: Buchfuehrung beginnt heute - fruehere Exporte sind NICHT\n"
                "      erfasst, der Papierkorb kann schon voll sein. Bitte einmal leeren und danach:\n"
                "      python extract_notebook_diagnose.py --papierkorb-geleert")
    if not stand["warnen"]:
        return ("  Google-Drive-Papierkorb: rund %s GB aus diesen Exporten %s (Grenze %d GB)"
                % (gb, seit, PAPIERKORB_WARNGRENZE_BYTES // 1024 ** 3))
    return ("  ⚠️⚠️ GOOGLE-DRIVE-PAPIERKORB: rund %s GB aus diesen Exporten %s - BITTE LEEREN:\n"
            "      drive.google.com -> Papierkorb -> Papierkorb leeren, und bei notebook_diagnose.json\n"
            "      -> Versionen verwalten -> alte Versionen loeschen. Danach einmal:\n"
            "      python extract_notebook_diagnose.py --papierkorb-geleert"
            % (gb, seit))


def _db_backup(conn, ordner=None, behalten: int = DB_BACKUP_BEHALTEN, praefix: str = "tradinginfotool") -> dict:
    """Konsistentes, geprueftes und rotiertes Backup der Produktiv-DB (2026-08-06).

    WOFUER. Der Export enthaelt das Analyse-relevante Extrakt, aber nicht die
    DB. Geht das Notebook verloren, ist die gesamte Signalhistorie weg - und
    genau die ist die Grundlage jeder Messung in diesem Projekt. Das ist
    Disaster-Recovery, kein Analysebedarf, und deshalb gelten andere Regeln:
    regelmaessig, versioniert, geprueft.

    WARUM NICHT EINFACH DIE DATEI KOPIEREN. Die App schreibt waehrenddessen
    weiter (Scheduler laeuft 24/7). Ein Dateikopie erwischt moeglicherweise
    einen Zustand mitten in einer Transaktion - das Ergebnis ist ein Backup,
    das erst beim Zurueckspielen als kaputt auffaellt. `Connection.backup()`
    ist die dafuer vorgesehene Online-Backup-API und zieht einen konsistenten
    Snapshot, waehrend geschrieben wird.

    WARUM DIE INTEGRITAETSPRUEFUNG. Ein Backup, das man nicht prueft, ist eine
    Vermutung. `PRAGMA integrity_check` laeuft auf der KOPIE, nicht auf dem
    Original - eine Pruefung des Originals sagt nichts ueber die Kopie aus.
    Und die Rotation loescht erst NACH bestandener Pruefung: sonst koennte ein
    fehlgeschlagener Lauf die letzten guten Staende mitnehmen.

    WARUM GZIP. SQLite komprimiert stark (Faktor 3-5 bei dieser DB). Der
    Zielordner liegt in Google Drive und wird synchronisiert - jedes
    gesparte Megabyte ist gesparte Synchronisationszeit.

    HINWEIS ZUM ABLAGEORT, bewusste Entscheidung: die DB enthaelt die
    Portfoliobestaende. Der Notebook-Export liegt mit denselben Daten bereits
    in diesem Ordner, es ist also keine neue Datenkategorie - aber es ist eine
    Entscheidung und kein Automatismus.

    Fail-soft: schlaegt irgendetwas fehl, wird geloggt und der Export laeuft
    normal weiter. Ein misslungenes Backup darf den Analyselauf nicht kosten.
    """
    import gzip
    import os
    import shutil
    import tempfile

    ziel = Path(ordner) if ordner else DB_BACKUP_ORDNER
    ergebnis = {"erfolg": False, "grund": None, "datei": None,
                "bytes": None, "geloescht": []}
    tmp_pfad = None
    try:
        ziel.mkdir(parents=True, exist_ok=True)
        stempel = datetime.now(timezone.utc).strftime("%Y-%m-%d_%H%M")
        name = f"{praefix}_{stempel}.db.gz"

        # 1) Online-Backup in eine temporaere Datei
        fd, tmp_pfad = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        sicherung = sqlite3.connect(tmp_pfad)
        try:
            conn.backup(sicherung)
        finally:
            sicherung.close()

        # 2) Integritaetspruefung AUF DER KOPIE
        pruef = sqlite3.connect(tmp_pfad)
        try:
            befund = pruef.execute("PRAGMA integrity_check").fetchone()[0]
        finally:
            pruef.close()
        if befund != "ok":
            ergebnis["grund"] = f"integrity_check: {befund[:200]}"
            return ergebnis

        # 3) Komprimieren an den Zielort
        endziel = ziel / name
        with open(tmp_pfad, "rb") as roh, gzip.open(endziel, "wb", compresslevel=6) as gz:
            shutil.copyfileobj(roh, gz)
        ergebnis["datei"] = str(endziel)
        ergebnis["bytes"] = endziel.stat().st_size
        ergebnis["erfolg"] = True

        # 4) Rotation - ERST JETZT, nach bestandener Pruefung
        vorhanden = sorted(ziel.glob(f"{praefix}_*.db.gz"))
        for alt in vorhanden[:-behalten] if behalten > 0 else []:
            try:
                _groesse = alt.stat().st_size
                alt.unlink()
                ergebnis["geloescht"].append(alt.name)
                ergebnis.setdefault("geloescht_bytes", []).append(_groesse)
            except OSError:
                pass
        return ergebnis
    except Exception as exc:                                   # noqa: BLE001
        ergebnis["grund"] = f"{type(exc).__name__}: {exc}"
        return ergebnis
    finally:
        if tmp_pfad and os.path.exists(tmp_pfad):
            try:
                os.unlink(tmp_pfad)
            except OSError:
                pass


ASSET_LAGE_SICHERUNG_TAGE = 6       # hoechstens einmal je Woche (der Export laeuft taeglich) - Drive-Papierkorb (2.455)
ASSET_LAGE_SICHERUNG_BEHALTEN = 4


def _asset_lage_backup(ordner=None, daten=None, jetzt=None) -> dict:
    """G19 B4 (E-172, 07.11.2026): das Protokoll ``data/asset_lage.db`` - die einzige Quelle einer spaeteren Wertmessung der
    Asset-Karte - wird WOECHENTLICH mitgesichert, gleiche Online-Backup-API, Integritaetspruefung und Rotation wie die Produktion
    (4 Staende). Quelle nur ``mode=ro``. Fehlt die Datei (Schalter aus), passiert nichts. Scheitert nie nach aussen."""
    try:
        from agent import regel0_nachlader as _NL
        quelle = Path(daten or _NL.DATEN_VORGABE) / "asset_lage.db"
        ziel = Path(ordner) if ordner else DB_BACKUP_ORDNER
        if not quelle.is_file():
            return {"erfolg": False, "grund": "keine Ablage (Job aus)"}
        jetzt = jetzt or datetime.now(timezone.utc)
        alt = sorted(ziel.glob("asset_lage_*.db.gz"))
        if alt and (jetzt - datetime.fromtimestamp(alt[-1].stat().st_mtime, timezone.utc)).days < ASSET_LAGE_SICHERUNG_TAGE:
            return {"erfolg": False, "grund": "letzte Sicherung %s juenger als %d Tage" % (alt[-1].name, ASSET_LAGE_SICHERUNG_TAGE)}
        c = sqlite3.connect("file:%s?mode=ro" % str(quelle).replace("\\", "/"), uri=True, timeout=10)
        try:
            return _db_backup(c, ordner=ziel, behalten=ASSET_LAGE_SICHERUNG_BEHALTEN, praefix="asset_lage")
        finally:
            c.close()
    except Exception as exc:                                   # noqa: BLE001
        return {"erfolg": False, "grund": "%s: %s" % (type(exc).__name__, exc)}


def main() -> None:
    if PAPIERKORB_GELEERT:
        # nur das Buch zuruecksetzen - kein Export, keine Sicherung
        papierkorb_geleert()
        print(f"Papierkorb-Buch zurueckgesetzt: {PAPIERKORB_PROTOKOLL}")
        return
    conn = db.get_connection()
    try:
        # 0) Schema aktuell halten (2026-07-20) - rein additive, idempotente
        # Migrationen (identisch zu main.py-Start), stellt sicher, dass neu
        # hinzugekommene Tabellen/Spalten (thesen, oi_abdeckung_status,
        # risikofaktoren_json, ...) existieren, auch falls dieses Skript
        # gegen eine DB laeuft, die seit einem der letzten Feature-Commits
        # nicht mehr neu gestartet wurde.
        db.init_db(conn)
        # ⚠️ AUCH DIE SPALTEN DER ROLLEN-KETTE (14.09.2026). `veto_art`,
        # `potential_r`, `kurs_bei_empfehlung_eur` & Co. legt nicht `init_db`
        # an, sondern `signal_abbildung.migriere` - beim ersten Umlauf der
        # Kette. Gegen eine Datenbank, auf der die Kette noch nicht lief, brach
        # der Export deshalb mit `no such column: veto_art` ab (gefunden beim
        # Probelauf gegen die Sicherung vom 12.09.). Additiv und wiederholbar,
        # dieselbe Funktion, die die Kette selbst ruft.
        try:
            from agent import signal_abbildung as _SA
            _SA.migriere(conn)
        except Exception as exc:  # noqa: BLE001
            print(f"  Hinweis: Spalten der Rollen-Kette nicht migrierbar: {exc}")

        # 1) Holdings-Check: hat der selektive Sync die Einstandspreise
        # korrekt uebernommen?
        # ⚠️ `staked_quantity` UND `updated_at` MUSSTEN NACHGEZOGEN WERDEN
        # (17.08.2026). Der Nutzer meldete, SOL werde seit Langem gehalten -
        # in diesem Abschnitt stand Menge 0,0, und mehr war nicht zu sehen.
        # Erst der Code verriet, warum: Bitpanda bucht einen Stake als ABGANG
        # aus der Wallet, das Gestakte kommt additiv in `staked_quantity`
        # dazu. Ohne die Spalte war der wichtigste Teil des Bestands aus dem
        # Export nicht ablesbar - 23 von 56 Zeilen stehen auf Menge 0.
        holdings = conn.execute(
            "SELECT symbol, quantity, staked_quantity, avg_buy_price_eur, "
            "avg_buy_price_manual_eur, updated_at, source FROM holdings"
        ).fetchall()

        # 2) API-Gesundheit aller Quellen
        api_health = db.get_api_health_status(conn)

        # 3) Echte LLM-Aufrufe heute je Anbieter + Gesamtvolumen je Tier.
        # "cerebras" bewusst entfernt (2026-07-20) - api/cerebras.py wurde
        # geloescht, der Zaehler war seither dauerhaft 0 und eine
        # irrefuehrende Alt-Referenz.
        # SIGNAL-ERZEUGENDE ANBIETER. Seit 2026-08-09 (C4) gehoert OpenRouter
        # dazu - er ist zweite Stufe beider Ketten. Ohne diesen Eintrag waeren
        # von ihm erzeugte Signale in der Zeilen-Zaehlung unsichtbar, waehrend
        # `llm_aufrufe_heute` sie sehr wohl zeigt: die Luecke zwischen beiden
        # Zahlen ist die Diagnose, und sie waere fuer OpenRouter unlesbar
        # gewesen (alle Aufrufe, keine Zeilen).
        #
        # `zai` fehlt hier ABSICHTLICH: Z.ai erzeugt keine Signale, es macht
        # ausschliesslich Gegenpruefungen (siehe agent/krypto/gegenpruefung.py).
        # In `llm_aufrufe_heute` steht es trotzdem, weil es Kontingent
        # verbraucht - die beiden Listen beantworten verschiedene Fragen.
        llm_calls_heute = {
            p: db.count_real_llm_calls_today_by_provider(conn, f"{p}:")
            for p in ("groq", "mistral", "gemini", "openrouter")
        }
        # ECHTE AUFRUFE daneben (2026-08-09, Teil B). BEIDE Zahlen, nicht statt:
        # `llm_calls_heute` zaehlt Signal-ZEILEN und beantwortet "welcher
        # Anbieter hat dieses Signal erzeugt" - das ist fuers Qualitaets-
        # Tracking richtig. `llm_aufrufe_heute` zaehlt HTTP-Aufrufe und
        # beantwortet "wieviel Kontingent haben wir verbraucht".
        #
        # Der Unterschied ist genau der Defekt vom 07.08.: dort stand
        # mistral auf 0 (keine Zeile erzeugt), waehrend real ueber 140
        # vergebliche Aufrufe liefen. Erst NEBENEINANDER wird das sichtbar -
        # eine grosse Luecke zwischen beiden Zahlen heisst "viele Aufrufe ohne
        # Ergebnis", also Fehlschlaege oder Wiederholungen.
        llm_aufrufe_heute = {
            p: db.get_llm_budget_zaehler(conn, p)
            for p in ("groq", "mistral", "gemini", "zai", "openrouter")
        }
        # ⚠️ DIE DREI OBEREN ZAEHLEN DIE ALTE KETTE - und die ist tot
        # (17.08.2026, Nutzerfund an diesem Export). Sie filtern auf
        # `groq_raw_response IS NOT NULL`, eine Spalte, die ausschliesslich
        # die alte Kette geschrieben hat; seit dem Schnitt steht dort
        # strukturell null. Sie bleiben stehen, weil sie nicht falsch sind -
        # sie beantworten nur eine Frage, die niemand mehr stellt - aber
        # sie heissen jetzt so, wie sie zaehlen.
        #
        # Gemeldet wurde die Luecke von diesem Export selbst: "spot 0,
        # hebel 0" neben "gemini 86 Aufrufe" und 76 Urteilen in den
        # Rohzeilen derselben Datei.
        signal_volumen_heute = {
            "alte_kette_spot": db.count_real_signals_today(conn),
            "alte_kette_hebel": db.count_real_hebel_signals_today(conn),
            "alte_kette_marktscan_writeups":
                db.count_real_marktscan_writeups_today(conn),
            # Die neue Kette, aus derselben Funktion, die auch die
            # Fernsteuerkarte fuellt.
            "rollen_kette": db.zaehle_rollen_urteile_heute(conn),
        }

        # 3b) Neue Tabellen seit 2026-07-18/19/20, bisher unsichtbar im Export
        # (siehe Modul-Docstring, Nachtrag 2026-07-20):
        thesen_alle = [dataclasses.asdict(t) for t in db.get_alle_thesen(conn)]
        # #333 Schicht 2 + #334 Stufe 2 (2026-07-25, siehe agent/kategorie_synthese.py) -
        # ALLE Aenderungsvorschlaege (nicht nur status='offen' wie
        # get_offene_aenderungsvorschlaege(), das GUI nutzt) fuer die volle
        # Fall-A/B-Zustandshistorie (inkl. 'beobachtung'/'uebernommen'/
        # 'abgelehnt' - zeigt z.B., ob die Gleichzeitigkeits-Moderation
        # tatsaechlich greift: these_id=None + status='offen' waere sonst nie
        # aufgetreten, bevor Schicht 2 existierte).
        these_aenderungsvorschlaege_alle = [
            row_to_dict(r) for r in conn.execute(
                "SELECT * FROM these_aenderungsvorschlaege ORDER BY beobachtung_seit ASC"
            ).fetchall()
        ]
        kategorie_synthese_ergebnisse_alle = [
            row_to_dict(r) for r in conn.execute(
                "SELECT * FROM kategorie_synthese_ergebnis ORDER BY erstellt_am ASC"
            ).fetchall()
        ]
        oi_abdeckung_status_alle = db.get_oi_abdeckung_status(conn)
        hebel_pruefung_toggles = [
            row_to_dict(r) for r in conn.execute("SELECT * FROM asset_hebel_settings").fetchall()
        ]
        # Warteschlangen-Status (2026-07-20) - Gegenprobe fuer den "Info-
        # Leichen"-Verfall-Fix (2026-07-19): waechst 'neu' unbegrenzt, oder
        # greift der automatische Verfall wie gedacht?
        kandidaten_warteschlangen_status = {
            "hebel_triggers": haeufigkeit(
                [row_to_dict(r) for r in conn.execute(
                    "SELECT status FROM hebel_triggers"
                ).fetchall()], "status",
            ),
            "marktscan_candidates": haeufigkeit(
                [row_to_dict(r) for r in conn.execute(
                    "SELECT status FROM marktscan_candidates"
                ).fetchall()], "status",
            ),
        }

        # 3c) Delta Discovery -> LLM-Begruendung (2026-07-21, Nutzer-Fund
        # "16:00 Discovery vs. 19:30 Signal") - siehe Modul-Docstring-Nachtrag
        # unten und project_delta_berechnung_llm_abfrage_timing.md.
        marktscan_discovery_llm_delta = _marktscan_discovery_llm_delta(conn)
        hebel_erstmalige_erkennung_delta = _hebel_erstmalige_erkennung_delta(conn)
        rohdaten_fuer_backtest = _rohdaten_fuer_backtest(conn)
        preishistorie_ueberholte_symbole = _preishistorie_ueberholte_symbole(conn)
        preishistorie_signal_symbole = _preishistorie_signal_symbole(conn)
        deribit_cross_check_verlauf = _deribit_cross_check_verlauf(conn)
        zai_gegenpruefung_verlauf = _zai_gegenpruefung_verlauf(conn)
        oi_fakten_verlauf = _oi_fakten_verlauf(conn)
        ohlc_aktualitaet_je_symbol = _ohlc_aktualitaet_je_symbol(conn)
        coingecko_kontingent = _coingecko_kontingent(conn)
        # Fail-soft: auf einer aelteren Datei fehlen die Zaehlertabellen
        # (am Desktop war das am 09.08. der Fall und scheiterte STILL).
        # Hier muss es sichtbar scheitern statt zu verschwinden.
        try:
            llm_kontingent = _llm_kontingent(conn)
        except Exception as exc:  # noqa: BLE001
            llm_kontingent = {"nicht_verfuegbar": str(exc)}
        try:
            konfiguration_und_makro = _konfiguration_und_makro(conn)
        except Exception as exc:  # noqa: BLE001
            konfiguration_und_makro = {"nicht_verfuegbar": str(exc)}
        try:
            rollen_kette = _rollen_kette(conn)
        except Exception as exc:  # noqa: BLE001
            rollen_kette = {"nicht_verfuegbar": str(exc)}
        try:
            paket_b = _paket_b(conn)
        except Exception as exc:  # noqa: BLE001
            paket_b = {"nicht_verfuegbar": str(exc)}
        try:
            dimensionierung = _dimensionierung(conn)
            kapitel93 = _kapitel93(conn)
        except Exception as exc:  # noqa: BLE001
            dimensionierung = {"nicht_verfuegbar": str(exc)}
            kapitel93 = {"nicht_verfuegbar": str(exc)}
        # V1 (22.08.2026): waechst die Schattenmessung zum Vorfilter H?
        # ⚠️ EIGENER try-Block, nicht an den obigen angehaengt - sonst
        # reisst ein Fehler hier zwei fremde Abschnitte mit ins Leere.
        try:
            from agent import vorfilter as _VF
            vorfilter_schatten = _VF.stand(conn)
        except Exception as exc:  # noqa: BLE001
            vorfilter_schatten = {"nicht_verfuegbar": str(exc)}
        try:
            externe_reihen = _externe_reihen(conn)
        except Exception as exc:  # noqa: BLE001
            externe_reihen = {"nicht_verfuegbar": str(exc)}
        try:
            joblaeufe = _joblaeufe(conn)
        except Exception as exc:  # noqa: BLE001
            joblaeufe = {"nicht_verfuegbar": str(exc)}
        try:
            datenfrische = _datenfrische(conn)
        except Exception as exc:  # noqa: BLE001
            datenfrische = {"nicht_verfuegbar": str(exc)}
        # SCHRITT 54 / 2.453-turnover (14.09.2026) - eigener try-Block wie
        # die Abschnitte darueber.
        try:
            terminmarkt_und_umlaufmenge = _terminmarkt_und_umlaufmenge(conn)
        except Exception as exc:  # noqa: BLE001
            terminmarkt_und_umlaufmenge = {"nicht_verfuegbar": str(exc)}
        # 2.453-hebelpos (15.09.2026) - eigener try-Block wie darueber.
        try:
            hebel_abgleich = _hebel_abgleich(conn)
        except Exception as exc:  # noqa: BLE001
            hebel_abgleich = {"nicht_verfuegbar": str(exc)}
        # 2.455-bestand-protokoll / 2.455-mail-verloren (16.09.2026)
        try:
            bitpanda_bestand = _bitpanda_bestand(conn)
        except Exception as exc:  # noqa: BLE001
            bitpanda_bestand = {"nicht_verfuegbar": str(exc)}
        # ERFUNDENE ZAHLEN IN DEN BELEGEN (17.08.2026, Nutzerfund A6).
        # Das Modell hat vierzehnmal ein Volumen-Perzentil genannt, das
        # `faktenblock.kern()` bewusst zurueckhaelt. Ob die Promptzeile
        # dagegen traegt, sieht man nur, wenn es weiter gezaehlt wird.
        try:
            import pruefe_belege_gegen_fakten as _PB

            _zeilen = [row_to_dict(r) for r in conn.execute(
                "SELECT symbol, created_at, prompt_stand, belege_json "
                "FROM signals WHERE quelle_kette = 'rollen' "
                "AND belege_json IS NOT NULL")]
            belege_gegen_fakten = _PB.aus_zeilen(_zeilen)
            # Nur die Zusammenfassung plus eine Handvoll Beispiele - die
            # JSON ist ohnehin 155 MB.
            _b = belege_gegen_fakten["befunde"]
            belege_gegen_fakten["befunde"] = _b[:25]
        except Exception as exc:  # noqa: BLE001
            belege_gegen_fakten = {"nicht_verfuegbar": str(exc)}
        try:
            spaltendrift = _spaltendrift(conn)
        except Exception as exc:  # noqa: BLE001
            spaltendrift = {"nicht_verfuegbar": str(exc)}

        # Fail-soft: eine fehlende Kategorie-Konfiguration darf den Export
        # nicht toeten (Lehre 06.08.) - aber sie muss im Export SICHTBAR
        # scheitern, nicht still verschwinden.
        try:
            wartende_themen_vorschlaege = _wartende_themen_vorschlaege(conn)
        except Exception as exc:  # noqa: BLE001
            wartende_themen_vorschlaege = {"nicht_verfuegbar": str(exc)}
        try:
            themenfeld_erfolg = _themenfeld_erfolg(conn)
        except Exception as exc:  # noqa: BLE001
            themenfeld_erfolg = {"nicht_verfuegbar": str(exc)}

        # 4) Provider-Performance (Win-Rate/CRV je Anbieter, Spot+Hebel getrennt)
        # Nachtrag 2026-07-29 (Export-Luecke gefunden bei der R-5.10-Analyse-
        # Session, siehe project_r510_konfidenz_veto_analyse_29_07.md): alle
        # folgenden compute_*()-Aufrufe unterstuetzen seit 2026-07-20 ein
        # optionales `watchlist`-Argument, das Spot-family-Signale nach
        # `asset.assetklasse` (krypto/aktien/rohstoffe/etf) statt in einem
        # einzigen "spot"-Topf aufschluesselt - siehe compute_provider_
        # performance()-Docstring in agent/krypto/backward_tracking.py und
        # remote/status.py, das dieses Argument bereits durchreicht. Dieses
        # Skript rief die Funktionen bisher ohne `watchlist` auf (altes
        # Verhalten, alles unter "spot" gepoolt) - dadurch war z.B. bei der
        # R-5.10-Analyse nicht unterscheidbar, ob ein Muster krypto-spezifisch
        # war oder auch Aktien/Rohstoffe/ETF betraf.
        watchlist = config_module.get_watchlist()
        provider_performance = compute_provider_performance(conn, watchlist)
        # 4b) Konfidenz-Kalibrierungskurve (2026-07-26, Punkt 3 des Regime-
        # Persistenz-Folge-Vorschlags, siehe project_konfidenz_kalibrierungskurve.md) -
        # gleiches Prinzip wie provider_performance oben: die Aggregat-Funktion
        # selbst mitschicken statt nur die Rohspalten (confidence_pct/
        # outcome_status stehen zwar schon in hebel_signals/spot_signals unten,
        # aber die fertige Band-Aufschluesselung erspart eine manuelle
        # Nachrechnung bei jeder Analyse).
        konfidenz_kalibrierung = compute_konfidenz_kalibrierung(conn, watchlist)
        # 4c) Z.ais UNABHAENGIGE Richtungs-Erfolgsquote (2026-07-27,
        # Nutzer-Wunsch: "ZAI unabhaengig mit seinen unterschiedlichen
        # Entscheidungen und deren Erfolgsquote messen"). Die urspruengliche
        # Begruendung stuetzte sich auf den Nur-Long-Kandidatenfilter - der ist
        # seit dem 05.08. entfernt, siehe agent/krypto/backward_tracking.py::
        # compute_zai_richtung_performance() Docstring.
        zai_richtung_performance = compute_zai_richtung_performance(conn, watchlist)
        # 4d) Veto-Schatten-Aggregationen (2026-07-28, siehe agent/krypto/
        # backward_tracking.py::check_signal_veto_shadow_outcome()-Docstring
        # fuer die volle Herleitung) - hypothetische, nie ausgefuehrte Trade-
        # Vorschlaege, die durch einen Risk-Gate-Veto auf HALTEN zurueckgestuft
        # wurden, plus die additive "Gesamt"-Zusammenfuehrung mit den echten
        # Signalen und der providerunabhaengige Sendezaehler (Gemini-Sichtbarkeits-
        # Fix).
        veto_schatten_performance = compute_veto_shadow_performance(conn, watchlist)
        # R-5.10-Konfidenzschwellen-Nachtrag (2026-07-30, siehe Memory
        # project_llm_optimierung_abdeckung_pruefung) - nach (tier, veto_grund)
        # statt (tier, provider) gruppiert, direkte Grundlage fuer die
        # config.yaml::regime.min_konfidenz_prozent_krypto_spot_override-
        # Entscheidung und kuenftige Wiedervorlagen (Aktien/Rohstoffe/Themen-ETF).
        veto_schatten_performance_nach_grund = compute_veto_shadow_performance_nach_grund(conn, watchlist)
        # Selbst-gewaehltes-HALTEN-Aggregationen (2026-07-31, Gegenfall zum
        # Veto-Schatten oben - siehe agent/krypto/backward_tracking.py::
        # compute_selbst_halten_performance()-Docstring): kein Gate/Veto, das
        # LLM hat sich selbst gegen einen Trade entschieden, aber trotzdem
        # eine hypothetische Zone angegeben.
        selbst_gewaehltes_halten_performance = compute_selbst_halten_performance(conn, watchlist)
        selbst_gewaehltes_halten_performance_nach_grund = compute_selbst_halten_performance_nach_grund(
            conn, watchlist,
        )
        zai_richtung_performance_schatten = compute_zai_richtung_performance_schatten(conn, watchlist)
        gesamt_signalqualitaet = compute_gesamt_signalqualitaet(conn, watchlist)
        provider_sendezaehler = compute_provider_sendezaehler(conn, watchlist)

        # 5) Alle Hebel-Signale (fuer Long/Short-Bugfix-Verifikation +
        # Gate/Veto-Muster + Outcome-Verteilung)
        hebel_signals = conn.execute(
            f"SELECT {_HEBEL_SIGNAL_SPALTEN} FROM hebel_signals ORDER BY created_at ASC"
        ).fetchall()
        hebel_positions = conn.execute(
            "SELECT * FROM hebel_positions ORDER BY eroeffnet_am ASC"
        ).fetchall()

        # 6) Alle Spot-Signale (gleiche Fragestellung fuer die Spot-Seite)
        spot_signals = conn.execute(
            f"SELECT {_SPOT_SIGNAL_SPALTEN} FROM signals ORDER BY created_at ASC"
        ).fetchall()

        # 7) Regime-Status (laeuft der neue Tab/die Persistenz fehlerfrei?)
        regime_status = get_last_known_regime_status(conn)

        # 8) Einzelfall-Tiefenanalyse (Standard: LINK)
        deep_signale = conn.execute(
            "SELECT * FROM hebel_signals WHERE symbol = ? ORDER BY created_at ASC", (DEEP_DIVE_SYMBOL,)
        ).fetchall()
        deep_positionen = conn.execute(
            "SELECT * FROM hebel_positions WHERE symbol = ? ORDER BY eroeffnet_am ASC", (DEEP_DIVE_SYMBOL,)
        ).fetchall()
        deep_trigger = conn.execute(
            "SELECT * FROM hebel_triggers WHERE symbol = ? ORDER BY screened_at ASC", (DEEP_DIVE_SYMBOL,)
        ).fetchall()
        deep_preis = []
        if deep_signale:
            von = deep_signale[0]["created_at"][:10]
            deep_preis = conn.execute(
                "SELECT * FROM price_history_ohlc WHERE symbol = ? AND date >= ? ORDER BY date ASC",
                (DEEP_DIVE_SYMBOL, von),
            ).fetchall()
        # MUSS vor conn.close() stehen: compute_systemguete() liest die DB.
        # Alle anderen Payload-Werte sind vorberechnete Variablen - beim
        # Einbau am 02.08. war das uebersehen worden, der Aufruf stand
        # zwischen den Payload-Eintraegen und lief damit gegen eine bereits
        # geschlossene Verbindung.
        systemguete = compute_systemguete(conn, watchlist)
        # Richtungsverteilung seit dem Nur-Long-Umbau (2026-08-05). Ebenfalls
        # VOR conn.close() - siehe die Warnung darueber, dieselbe Falle.
        #
        # Die Kennzahl gibt es auch auf der Remote-Seite; sie gehoert aber
        # zusaetzlich in den Export, weil die Auswertung am Desktop laeuft und
        # die Remote-Seite nur einen Momentwert zeigt. Bis zum 05.08. war die
        # Frage nicht stellbar: SHORT-Kandidaten wurden vorgefiltert und
        # SHORT-Empfehlungen vom Risk-Gate auf HALTEN gedreht.
        try:
            richtungsverteilung = compute_richtungsverteilung(conn, watchlist)
        except Exception as exc:
            richtungsverteilung = {"fehler": f"{type(exc).__name__}: {exc}"}
        # Echte Faktensaetze fuer den Regel-28-Test (2026-08-05). MUSS
        # ebenfalls hier stehen - beim ersten Einbau stand der Aufruf oben bei
        # watchlist_stammdaten, das ist aber ein vorberechneter Wert und
        # braucht keine Verbindung mehr. Ergebnis: "Cannot operate on a closed
        # database", derselbe Fehler wie am 02.08. bei compute_systemguete().
        # Der Rauchtest fand das nicht, weil er die FUNKTION mit offener
        # Verbindung prueft, nicht ihre PLATZIERUNG in main().
        #
        # Fail-soft, aber nicht blind: ein fehlender Block darf den Exportlauf
        # nicht kippen (Lehre vom 04.08., portfolio_wert_historie) - ein
        # Verdrahtungsfehler soll aber laut sein und nicht als leeres Ergebnis
        # durchgehen.
        try:
            hebel_faktensaetze = _hebel_faktensaetze(conn)
        except Exception as exc:
            hebel_faktensaetze = {
                "fehler": f"{type(exc).__name__}: {exc}",
                "verdacht": ("VERDRAHTUNGSFEHLER - der Aufruf steht vermutlich nach "
                             "conn.close()" if "closed database" in str(exc).lower()
                             else "Datenbestand"),
                "eintraege": [],
            }
        # Punkt 3.2 (2026-08-04): welche offenen Signale haben einen
        # ungesicherten Buchgewinn ueber der Ausloeseschwelle?
        ausstiegs_empfehlungen = compute_ausstiegs_empfehlungen(
            conn, watchlist, config_module.load_config())
        # W-3 S-2 (E-166): der 07:15-Job laeuft nicht mehr - die Zeilen sind Auskunft ueber Alt-Signale, keine offene Empfehlung
        from scheduler import rollen_job as _RJ_s2a
        if _RJ_s2a.alte_kette_stillgelegt() and isinstance(ausstiegs_empfehlungen, dict):
            ausstiegs_empfehlungen["stillgelegt"] = (
                _RJ_s2a.S2_TEXT + ": nur Auskunft, nichts davon wird gemailt oder auf der Statusseite gezeigt")
        # CRV-Breakeven-Baender (2026-08-03, Population B). Ebenfalls VOR
        # conn.close(), gleiche Falle wie oben.
        #
        # VIER VARIANTEN statt einer: Horizont 7/14 x mit/ohne HALTEN-Signale.
        # Welche Kombination die belastbarste Schaetzung liefert, ist NICHT
        # entschieden - sie wird walk-forward gegeneinander geprueft, und dafuer
        # muessen alle vier aus DERSELBEN Datenlage stammen. Wer eine Variante
        # vorab auswaehlt, kalibriert auf seine eigene Annahme.
        #
        # Kursreihen einmal laden und durchreichen: sonst laedt jede der acht
        # Kombinationen (4 x 2 tiers) die vollen rund 60000 Zeilen erneut.
        _reihen = lade_kursreihen(conn)
        # Spot NACH ASSETKLASSE getrennt: `signals` fuehrt Krypto, Aktien,
        # Rohstoffe und Themen-ETF gemeinsam. Ohne Symbolfilter waere jeder
        # Spot-Befund ein Mischwert, bei dem hinterher niemand sagen kann, ob er
        # krypto-spezifisch war (Fund 29.07.). Der Sammel-Topf 'spot' laeuft
        # zusaetzlich mit, damit die Aufteilung gegen die Summe pruefbar bleibt.
        _spot_tiers = spot_symbole_je_tier(watchlist)
        crv_breakeven_baender = {}
        _laeufe = [("hebel", None), ("spot", None)]
        _laeufe += [(t, s) for t, s in sorted(_spot_tiers.items())]
        for _tier, _symbole in _laeufe:
            for _horizont in (7, 14):
                for _mit_halten in (True, False):
                    _tabellen_tier = "hebel" if _tier == "hebel" else "spot"
                    _schluessel = (f"{_tier}_h{_horizont}"
                                   f"_{'mit' if _mit_halten else 'ohne'}_halten")
                    crv_breakeven_baender[_schluessel] = compute_crv_breakeven_baender(
                        conn, _tabellen_tier, horizont=_horizont,
                        mit_halten=_mit_halten, erlaubte_symbole=_symbole,
                        reihen=_reihen,
                    )
    finally:
        conn.close()

    hebel_rows = [row_to_dict(r) for r in hebel_signals]
    spot_rows = [row_to_dict(r) for r in spot_signals]

    # 9) Log-Auszug + daraus abgeleitete Auswertungen (2026-07-18, siehe
    # Modul-Docstring) - reines Datei-I/O, braucht keine DB-Connection mehr.
    log_pfad = Path(__file__).resolve().parent / "data" / "tradinginfotool.log"
    log_zeilen = _log_zeilen_im_fenster(log_pfad, LOG_FENSTER_STUNDEN)
    job_fehlschlaege = _job_fehlschlaege_aus_log(log_zeilen)
    groq_erschoepfung = _groq_erschoepfung_aus_log(log_zeilen)
    try:
        laufzeit = _laufzeit(log_zeilen)
    except Exception as exc:  # noqa: BLE001
        laufzeit = {"nicht_verfuegbar": str(exc)}
    auffaelligkeiten = _auffaelligkeiten(hebel_rows, spot_rows)

    # Watchlist-Stammdaten je Symbol (2026-08-04, Phase 1 Schritt a).
    #
    # WOFUER. Die Assetklasse steht NUR in der Watchlist, nicht in `holdings`
    # und nicht in der Signalzeile. Ohne sie laesst sich die Spot-Familie im
    # Export nicht aufschluesseln - jede Auswertung landet im Sammeltopf
    # "spot" und mischt Krypto, Aktien, Rohstoffe und Themen-ETF. Genau dieser
    # Mischtopf war der Fehler vom 29.07., vor dem _assetklasse_index()
    # seither laut warnt; im Export war er bis heute unvermeidbar.
    #
    # `hauptgruppe`, `unterkategorie` und `rolle` kommen mit, weil sie
    # Merkmale sind, die in KEINER Signalzeile stehen - fuer die
    # Ausschuss-Suche (Abschnitt 7 der Zielgroessen-Doku) sind sie damit neue
    # Information, nicht bloss eine Kopie. Kosten: rund 60 Symbole x 5 Felder.
    try:
        _wl_herkunft = config_module.watchlist_herkunft()
        _wl_ergaenzung = config_module.watchlist_ergaenzung()
    except Exception as exc:  # noqa: BLE001
        _wl_herkunft, _wl_ergaenzung = {}, [{"nicht_verfuegbar": "%s: %s" % (type(exc).__name__, exc)}]
    watchlist_stammdaten = {
        a.symbol: {
            "assetklasse": a.assetklasse,
            "rolle": a.rolle,
            "beobachtungsstatus": a.beobachtungsstatus,
            "hauptgruppe": a.hauptgruppe,
            "unterkategorie": a.unterkategorie,
            # P21 (13.10.2026): Name und CoinGecko-ID, damit der Abgleich NB gegen Repo (git_stand.bewerte) auch eine
            # falsche ID findet - eine falsche ID ist so schlimm wie ein fehlender Eintrag. Additiv, kein Leser bricht.
            "name": a.name,
            "coingecko_id": a.coingecko_id,
            # P18b (14.10.2026): woher der Eintrag kommt - grundliste (config.yaml) / ergaenzung (Datenbank am NB) / beides
            "quelle": _wl_herkunft.get(a.symbol, (None, None))[0],
            "herkunft": _wl_herkunft.get(a.symbol, (None, None))[1],
        }
        for a in watchlist
    }

    # ⚠️⚠️ P21 (13.10.2026, Voranalyse Schritt7 §23.48): AUF WELCHEM STAND IST DER NB, und was ist dort VON HAND
    # geaendert? XDC und CT standen ab 08.10. nur in der NB-config.yaml (GUI), fuenf Tage unbemerkt. Klein, daher
    # auch in der schlanken Fassung; nur lesend (--no-optional-locks), wirft nie.
    try:
        import git_stand as _GS
        git_stand_abschnitt = _GS.lesen()
    except Exception as exc:  # noqa: BLE001 - die Diagnose darf hieran nie sterben
        git_stand_abschnitt = {"nicht_verfuegbar": "%s: %s" % (type(exc).__name__, exc)}

    payload = {
        "git_stand": git_stand_abschnitt,
        "watchlist_ergaenzung": _wl_ergaenzung,
        "watchlist_stammdaten": watchlist_stammdaten,
        "hebel_faktensaetze": hebel_faktensaetze,
        "richtungsverteilung": richtungsverteilung,
        "holdings_check": [row_to_dict(r) for r in holdings],
        "api_health": api_health,
        "llm_calls_heute": llm_calls_heute,
        "llm_aufrufe_heute": llm_aufrufe_heute,
        "signal_volumen_heute": signal_volumen_heute,
        "provider_performance": provider_performance,
        "konfidenz_kalibrierung": konfidenz_kalibrierung,
        "zai_richtung_performance": zai_richtung_performance,
        "veto_schatten_performance": veto_schatten_performance,
        "veto_schatten_performance_nach_grund": veto_schatten_performance_nach_grund,
        "systemguete": systemguete,
        "ausstiegs_empfehlungen": ausstiegs_empfehlungen,
        "crv_breakeven_baender": crv_breakeven_baender,
        "selbst_gewaehltes_halten_performance": selbst_gewaehltes_halten_performance,
        "selbst_gewaehltes_halten_performance_nach_grund": selbst_gewaehltes_halten_performance_nach_grund,
        "zai_richtung_performance_schatten": zai_richtung_performance_schatten,
        "gesamt_signalqualitaet": gesamt_signalqualitaet,
        "provider_sendezaehler": provider_sendezaehler,
        "hebel_signals": hebel_rows,
        "hebel_positions": [row_to_dict(r) for r in hebel_positions],
        "spot_signals": spot_rows,
        "gate_veto_haeufigkeit": {
            # ⚠️⚠️ DER DATENSTAND STEHT ZUERST (20.09.2026,
            # 2.492-juli-fund-gefallen) - und die Reihenfolge ist die
            # halbe Massnahme: wer den Abschnitt von oben liest, soll
            # das Alter der Quelle sehen, BEVOR er eine All-Time-Zahl
            # liest. `hebel_signals` ist seit dem 10.08. tot, und ich
            # habe ihre Zahlen als heutigen Zustand gemeldet.
            "datenstand": {
                "hinweis": "Alter der Quellen, aus denen die Zahlen darunter stammen - eine Zahl ohne Datenstand ist kein Befund",
                "hebel": _gate_datenstand(hebel_rows, "hebel_signals"),
                "spot": _gate_datenstand(spot_rows, "signals"),
            },
            # bestehende reine Text-Aggregation - all-time, KEIN Symbol-/Zeitbezug
            # (siehe _gate_veto_analyse()-Docstring fuer die Einschraenkung).
            "hebel_gate_reason": haeufigkeit(hebel_rows, "gate_reason"),
            "hebel_risk_veto_reason": haeufigkeit(hebel_rows, "risk_veto_reason"),
            "spot_gate_reason": haeufigkeit(spot_rows, "gate_reason"),
            "spot_risk_veto_reason": haeufigkeit(spot_rows, "risk_veto_reason"),
            # NACH MUSTER statt nach exaktem Text (2026-08-10). Die vier
            # Zaehlungen darueber zerfallen, sobald ein Grund Zahlen oder
            # Symbole enthaelt: "CRV 1.0 unter Minimum 2.0" und
            # "CRV 1.4 unter Minimum 2.0" sind zwei Toepfe fuer denselben
            # Sachverhalt. Weil die Anzeige nach Haeufigkeit sortiert und
            # abschneidet, kann der GROESSTE Grund dadurch unsichtbar bleiben.
            # Siehe veto_muster() fuer den Fall an echten Daten.
            "hebel_gate_reason_muster": haeufigkeit_nach_muster(hebel_rows, "gate_reason"),
            "hebel_risk_veto_reason_muster": haeufigkeit_nach_muster(hebel_rows, "risk_veto_reason"),
            "spot_gate_reason_muster": haeufigkeit_nach_muster(spot_rows, "gate_reason"),
            "spot_risk_veto_reason_muster": haeufigkeit_nach_muster(spot_rows, "risk_veto_reason"),
            # NEU (2026-07-28-Fund): Pro-Symbol-Aufschluesselung + Zeitfenster fuer
            # gate_reason (der Veto-Grund, der Live-Datenprobleme wie "Historie
            # veraltet" anzeigt - risk_veto_reason ist ueberwiegend erwartetes
            # Regelwerk-Verhalten wie CRV<Minimum, daher hier bewusst nicht
            # aufgeschluesselt).
            "hebel_gate_reason_all_time": _gate_veto_analyse(hebel_rows, "gate_reason"),
            "spot_gate_reason_all_time": _gate_veto_analyse(spot_rows, "gate_reason"),
            "hebel_gate_reason_letzte_tage": _gate_veto_analyse(
                hebel_rows, "gate_reason", seit_tagen=GATE_VETO_FENSTER_TAGE
            ),
            "spot_gate_reason_letzte_tage": _gate_veto_analyse(
                spot_rows, "gate_reason", seit_tagen=GATE_VETO_FENSTER_TAGE
            ),
        },
        "regime_status": regime_status,
        "thesen_alle": thesen_alle,
        "these_aenderungsvorschlaege_alle": these_aenderungsvorschlaege_alle,
        "wartende_themen_vorschlaege": wartende_themen_vorschlaege,
        "themenfeld_erfolg": themenfeld_erfolg,
        "kategorie_synthese_ergebnisse_alle": kategorie_synthese_ergebnisse_alle,
        "oi_abdeckung_status_alle": oi_abdeckung_status_alle,
        "hebel_pruefung_toggles": hebel_pruefung_toggles,
        # G14 (E-167): Kernwerte ohne Schalter an (aus oder ohne Zeile) - leer heisst: BTC/ETH/SOL fuer REGEL0/Hebel zugelassen
        "kern_hebel_luecke": _kern_hebel_luecke(hebel_pruefung_toggles),
        "kandidaten_warteschlangen_status": kandidaten_warteschlangen_status,
        "marktscan_discovery_llm_delta": marktscan_discovery_llm_delta,
        "hebel_erstmalige_erkennung_delta": hebel_erstmalige_erkennung_delta,
        "z3_status": rohdaten_fuer_backtest.pop("_z3_status", None),
        "bewertungs_diagnose": rohdaten_fuer_backtest.pop("_bewertungs_diagnose", None),
        "hedge_wirksamkeit": rohdaten_fuer_backtest.pop("_hedge_wirksamkeit", None),
        "rohdaten_fuer_backtest": rohdaten_fuer_backtest,
        "preishistorie_ueberholte_symbole": preishistorie_ueberholte_symbole,
        "preishistorie_signal_symbole": preishistorie_signal_symbole,
        "deribit_cross_check_verlauf": deribit_cross_check_verlauf,
        "zai_gegenpruefung_verlauf": zai_gegenpruefung_verlauf,
        "oi_fakten_verlauf": oi_fakten_verlauf,
        "ohlc_aktualitaet_je_symbol": ohlc_aktualitaet_je_symbol,
        "coingecko_kontingent": coingecko_kontingent,
        "llm_kontingent": llm_kontingent,
        "konfiguration_und_makro": konfiguration_und_makro,
        "rollen_kette": rollen_kette,
        "paket_b": paket_b,
        "dimensionierung": dimensionierung,
        "kapitel93": kapitel93,
        "vorfilter_schatten": vorfilter_schatten,
            "externe_reihen": externe_reihen,
            "joblaeufe": joblaeufe,
            "laufzeit": laufzeit,
        "datenfrische": datenfrische,
        "terminmarkt_und_umlaufmenge": terminmarkt_und_umlaufmenge,
        "hebel_abgleich": hebel_abgleich,
        "bitpanda_bestand": bitpanda_bestand,
        "belege_gegen_fakten": belege_gegen_fakten,
        "spaltendrift": spaltendrift,
        "deep_dive": {
            "symbol": DEEP_DIVE_SYMBOL,
            "hebel_signals": [row_to_dict(r) for r in deep_signale],
            "hebel_positions": [row_to_dict(r) for r in deep_positionen],
            "hebel_triggers": [row_to_dict(r) for r in deep_trigger],
            "price_history_ohlc": [row_to_dict(r) for r in deep_preis],
        },
        "log_fenster_stunden": LOG_FENSTER_STUNDEN,
        "log_auszug": log_zeilen,
        "job_fehlschlaege": job_fehlschlaege,
        "marktrang_ausfaelle": _marktrang_ausfaelle(log_zeilen),
        "messbasen": _messbasen(),
        "austausch_eingang": _austausch_eingang(),         # P22 15.10.: liegt die Ergaenzung am NB vollstaendig bereit?
        "umlauf_zusatz": __import__("agent.umlauf_zusatz", fromlist=["stand"]).stand("data/umlaufmenge_cg.db"),   # P22b
        "termine_vorschau": _termine_vorschau(),           # O52 15.10.: Termine wie in der REGEL0-Mail (K-TM-1)
        "makro_lage": _makro_lage(),                       # O54 15.10.: wie Statusseite/Mail (K-ML-1)
        "season_ampel": _season_ampel(),                   # P19 17.10.: wie Statusseite/Mail (K-SP-4)
        "spot_b4_fuenftel": _spot_b4_fuenftel(),           # L-1 25.10.: B4-Fuenftel aller Bestaende, auch ausserhalb Binance (K-B4-D1)
        "regel0_reihenbeginn": _regel0_reihenbeginn(),     # W-1 26.10.: Reihenbeginn je Asset aus dem Monatspaket (K-R0-ST0, E-139)
        "regel0_messstand": _regel0_messstand(),           # O21 17.10.: wie Statusseite/Mail (K-O21-1)
        "asset_lage": _asset_lage(),                       # G19 B4 07.11.: Job asset_lage, Protokoll data/asset_lage.db (K-AL-1)
        "groq_erschoepfung_ereignisse": groq_erschoepfung,
        "auffaelligkeiten": auffaelligkeiten,
    }

    # ⚠️⚠️ KEINE SCHLUESSEL IN DEN AUSTAUSCHORDNER (15.09.2026, 2.453-fredkey).
    # Die Log-Dateien am Notebook tragen den FRED-Schluessel aus der Zeit vor
    # der Maskierung noch bis zur Rotation, und die Ampel las ihn aus der
    # Datenbank. Der Export vom 15.09. enthielt ihn achtmal. Maskiert werden
    # die Abschnitte, deren Texte aus Log oder Anbieterfehlern stammen.
    from geheimnisse import maskiere_tief
    for _abschnitt in ("log_auszug", "job_fehlschlaege",
                       "groq_erschoepfung_ereignisse", "api_health",
                       "auffaelligkeiten"):
        if _abschnitt in payload:
            payload[_abschnitt] = maskiere_tief(payload[_abschnitt])

    # ---- ⚠️ DIE SCHLANKE FASSUNG (20.09.2026) --------------------------
    #
    # ⚠️ HIER UND NICHT IN DEN BAUERN: die Abschnitte werden weiter
    # GEBAUT, nur nicht GESCHRIEBEN. Wer sie im Bauer abschaltet, spart
    # zwar Rechenzeit, aendert aber, WAS die Diagnose gesehen hat - und
    # dann melden Abschnitte wie `auffaelligkeiten` plotzlich anderes,
    # weil ihre Grundlage fehlt. Das Ziel ist die DATEIGROESSE, nicht die
    # Laufzeit.
    _ausgelassen = []
    if not VOLL:
        for _gross in GROSSE_ABSCHNITTE:
            if _gross in payload:
                _ausgelassen.append(_gross)
                payload[_gross] = AUSGELASSEN
    payload["diagnose_umfang"] = {
        "voll": bool(VOLL),
        "ausgelassen": _ausgelassen,
        "hinweis": ("vollstaendig" if VOLL else
                    "schlank - fuer die grossen Abschnitte: "
                    "python extract_notebook_diagnose.py --voll"),
    }

    ZIEL_ORDNER.mkdir(parents=True, exist_ok=True)
    ziel_datei = ZIEL_ORDNER / "notebook_diagnose.json"
    # ⚠️ STROEMEND UND ATOMAR SCHREIBEN (26.08.2026, MemoryError am Notebook).
    #
    # Vorher stand hier `write_text(json.dumps(...))`. Das haelt DREI grosse
    # Objekte gleichzeitig im Speicher: das `payload`-dict, den vollstaendigen
    # JSON-String (zuletzt 185 MB; ein Python-str belegt bei Umlauten bis zu
    # 4 Byte je Zeichen) und dessen UTF-8-Bytes. Auf dem Notebook reichte das
    # nicht mehr - `json.dump` auf ein offenes Handle schreibt stattdessen
    # inkrementell und braucht keinen der beiden Zwischenpuffer.
    #
    # ⚠️ UND DER ZWEITE FEHLER WAR SCHLIMMER ALS DER ERSTE: `write_text`
    # LEERT die Zieldatei beim Oeffnen. Der MemoryError kam danach - und
    # damit war der 185-MB-Export des Vortags vernichtet, ohne dass jemand
    # etwas geloescht haette. Deshalb wird jetzt in eine Nebendatei
    # geschrieben und erst nach vollstaendigem Erfolg umbenannt. Ein
    # Fehlschlag laesst den letzten guten Export unberuehrt.
    ziel_tmp = ziel_datei.with_name(ziel_datei.name + ".tmp")
    # alte Fassung -> Drive-Version/Papierkorb (Papierkorb-Buch, 17.09.2026)
    try:
        _export_alt_bytes = ziel_datei.stat().st_size
    except OSError:
        _export_alt_bytes = 0
    try:
        with io.open(ziel_tmp, "w", encoding="utf-8") as _fh:
            json.dump(payload, _fh, indent=2, ensure_ascii=False, default=str)
        ziel_tmp.replace(ziel_datei)
    except BaseException:
        # Die halbe Datei ist wertlos und wuerde beim naechsten Lesen als
        # gueltiger Export missverstanden.
        try:
            ziel_tmp.unlink()
        except OSError:
            pass
        raise

    # ⚠️⚠️ DIE FASSUNG STEHT GANZ OBEN IN DER AUSGABE (20.09.2026).
    #
    # Nutzervorgabe: *den Schalter so bauen, dass du ihn zukuenftig nicht
    # vergisst oder uebersiehst.* Eine Zeile am Ende einer langen Ausgabe
    # wird ueberlesen - diese steht VOR allem anderen und nennt die
    # Groesse, damit der Unterschied sichtbar ist und nicht nur behauptet.
    try:
        _mb = ziel_datei.stat().st_size / 1e6
    except OSError:
        _mb = float("nan")
    # ⚠️⚠️ NUR ASCII IN DER KONSOLENAUSGABE (korrigiert 20.09.2026, am
    # Notebook sofort aufgefallen). Meine erste Fassung schrieb ein
    # Haekchen und ein Warnzeichen - die Windows-Konsole laeuft dort mit
    # CP1252, und `UnicodeEncodeError: charmap codec can't encode
    # character '✔'` hat die GANZE Diagnose lahmgelegt. Ausgerechnet
    # die Zeile, die vor dem Vergessen warnen sollte.
    #
    # ⚠️ NICHT `sys.stdout.reconfigure` - das aendert das Verhalten fuer
    # ALLE Ausgaben dieses Prozesses, auch fuer fremde Bibliotheken. Die
    # DATEI wird weiter in UTF-8 geschrieben; nur die Konsole bleibt bei
    # dem, was sie kann. Der Rest dieser Datei haelt sich seit jeher daran
    # - die Regel stand nur nirgends.
    if VOLL:
        print("!! VOLLE Diagnose (%.0f MB) - ihr Upload stoert den "
              "laufenden Betrieb (2.484)." % _mb)
        print("   Nur so lassen, solange ein Messskript die Rohdaten "
              "braucht.")
    else:
        print("OK SCHLANKE Diagnose (%.0f MB). Ausgelassen: %s."
              % (_mb, ", ".join(_ausgelassen) if _ausgelassen else "nichts"))
        print("   Fuer Messskripte mit Rohdatenbedarf: python "
              "extract_notebook_diagnose.py --voll")
    print(f"Geschrieben: {ziel_datei}")
    print(f"  Holdings: {len(holdings)}, Hebel-Signale: {len(hebel_rows)}, "
          f"Spot-Signale: {len(spot_rows)}, Hebel-Positionen: {len(hebel_positions)}")
    print(f"  LLM-Calls heute (Signalzeilen): {llm_calls_heute}")
    print(f"  LLM-Aufrufe heute (echte HTTP-Calls): {llm_aufrufe_heute}")
    print(f"  Deep-Dive ({DEEP_DIVE_SYMBOL}): {len(deep_signale)} Signale, "
          f"{len(deep_positionen)} Positionen, {len(deep_trigger)} Trigger, "
          f"{len(deep_preis)} Preispunkte")
    print(f"  Log-Fenster: {LOG_FENSTER_STUNDEN} Std., {len(log_zeilen)} Zeilen, "
          f"{len(job_fehlschlaege)} Job-Fehlschlaege, {len(groq_erschoepfung)} Groq-Erschoepfungs-Ereignisse")
    print(f"  Auffaelligkeiten (regelbasierter Vorfilter): {len(auffaelligkeiten)}")
    print(f"  Thesen: {len(thesen_alle)}, OI-Abdeckungs-Status-Eintraege: {len(oi_abdeckung_status_alle)}, "
          f"Hebel-Pruefung-Toggles: {len(hebel_pruefung_toggles)}")
    _kl = _kern_hebel_luecke(hebel_pruefung_toggles)
    print("  Kernwerte ohne REGEL0/Hebel (G14): " + (("!! " + ", ".join(_kl)) if _kl else "keiner"))
    print(f"  #333 Schicht 2: {len(kategorie_synthese_ergebnisse_alle)} Tages-Synthese-Ergebnisse, "
          f"{len(these_aenderungsvorschlaege_alle)} Aenderungsvorschlaege gesamt "
          f"({haeufigkeit(these_aenderungsvorschlaege_alle, 'status')})")
    print(f"  Warteschlangen-Status: {kandidaten_warteschlangen_status}")
    print(f"  Discovery->LLM-Delta (Marktscan): {marktscan_discovery_llm_delta['statistik']}")
    print(f"  Erstmalige-Erkennung->Signal-Delta (Hebel): {hebel_erstmalige_erkennung_delta['statistik']}")
    print(f"  Rohdaten fuer Backtest: {len(rohdaten_fuer_backtest['hebel_triggers_kandidaten'])} Hebel-Trigger-"
          f"Kandidaten, {len(rohdaten_fuer_backtest['marktscan_kaufkandidaten'])} Marktscan-Kaufkandidaten, "
          f"{len(rohdaten_fuer_backtest['marktscan_alle_kandidaten'])} Marktscan-Kandidaten gesamt (alle Einstufungen)")
    print(f"  Preishistorie ueberholte Symbole: {len(preishistorie_ueberholte_symbole['symbole'])} Symbole "
          f"({', '.join(preishistorie_ueberholte_symbole['symbole']) or '-'})")
    _psy = preishistorie_signal_symbole
    _psy_punkte = sum(len(v) for v in _psy['preishistorie_je_symbol'].values())
    print(f"  Preishistorie Signal-Symbole: {len(_psy['symbole'])} Symbole ab {_psy['ab_datum']}, "
          f"{_psy_punkte} OHLC-Punkte"
          + (f" - OHNE Daten: {', '.join(_psy['symbole_ohne_ohlc'])}" if _psy['symbole_ohne_ohlc'] else ""))
    print(f"  Konfidenz-Kalibrierung: {konfidenz_kalibrierung}")
    print(f"  Deribit-Cross-Check: {deribit_cross_check_verlauf['anzahl_mit_optionsmarkt_fakt']} Signale mit "
          f"Optionsmarkt-Fakt, davon {deribit_cross_check_verlauf['anzahl_mit_gegenargument']} mit gegenargument")
    # ⚠️ AUSGABE AUF DAS LEBENDIGE VOKABULAR UMGESTELLT (03.09.2026, G-a).
    # "konsistent"/"widerspruch" ist seit dem 16.08. tot - die Zeile zeigte
    # seither immer 0/0 und niemandem fiel es auf, weil 0/0 nach "alles
    # ruhig" aussieht statt nach "diese Kennzahl misst nichts mehr".
    print(f"  Z.ai-Gegenpruefung: {zai_gegenpruefung_verlauf['anzahl_gesamt']} Signale mit Urteil "
          f"({zai_gegenpruefung_verlauf['anzahl_einwand']} Einwand, "
          f"{zai_gegenpruefung_verlauf['anzahl_kein_einwand']} kein Einwand, "
          f"{zai_gegenpruefung_verlauf['anzahl_unklar']} unklar)")
    _wt = wartende_themen_vorschlaege
    if "nicht_verfuegbar" in _wt:
        print(f"  Wartende Themen-Vorschlaege: NICHT VERFUEGBAR ({_wt['nicht_verfuegbar']})")
    else:
        _lage = _wt["richtgroessen_lage"]
        print(f"  Wartende Themen-Vorschlaege: {_wt['anzahl_wartend']} warten, "
              f"{_wt['anzahl_reif']} reif"
              + (f" - Engpass am {_wt['engpass_am']}: {_wt['engpass_anzahl']} gleichzeitig"
                 if _wt["engpass_am"] else ""))
        print(f"  Richtgroesse (WEICH seit 07.08.): {_lage['aktive_thesen']} aktive Thesen "
              f"({_lage['minimum']}-{_lage['maximum']}), Lage '{_lage['lage']}', "
              f"{_lage['hauptgruppen_abgedeckt']} Hauptgruppen, "
              f"{_lage['davon_neutral']} davon neutral")
    _tf = themenfeld_erfolg
    if "nicht_verfuegbar" in _tf:
        print(f"  Themenfeld-Erfolg: NICHT VERFUEGBAR ({_tf['nicht_verfuegbar']})")
    else:
        print(f"  Themenfeld-Erfolg: {_tf['anzahl_thesen']} Thesen, "
              f"{_tf['anzahl_messbar']} messbar, {_tf['anzahl_mit_urteil']} mit Urteil "
              f"({_tf['treffer']} Treffer, {_tf['fehlschlaege']} daneben)")
        for _e in _tf["thesen"]:
            if _e["messbar"]:
                print(f"    {_e['kategorie_anzeige']}: {_e['ueberrendite_prozentpunkte']:+.1f} pp "
                      f"({_e['richtung']}) -> {_e['treffer']}")
            else:
                print(f"    {_e['kategorie_anzeige']}: nicht messbar - {_e['grund']}")

        _ohne = [v for v in _wt["vorschlaege"] if not v["handelbare_assets"]]
        if _ohne:
            print(f"  G-5: {len(_ohne)} Vorschlaege ohne handelbares Asset - "
                  + ", ".join(v["kategorie_anzeige"] for v in _ohne))
    print(f"  CoinGecko-Kontingent ({coingecko_kontingent['monat']}): "
          f"{coingecko_kontingent['monatliches_kontingent']} Calls, "
          f"{len(coingecko_kontingent['taeglich_verlauf'])} Tage mit Tageszaehler-Historie")
    if "nicht_verfuegbar" in llm_kontingent:
        print(f"  LLM-Kontingent: NICHT LESBAR - {llm_kontingent['nicht_verfuegbar']}")
    else:
        heute = llm_kontingent["heute_je_quelle"]
        print(f"  LLM-Kontingent ({llm_kontingent['tag_pazifik']}, Pazifik, "
              f"Grenze {llm_kontingent['tagesgrenze_je_modell']}/Tag je Modell): "
              + (", ".join(f"{z['source']}={z['anzahl']}" for z in heute)
                 or "heute noch kein Aufruf gebucht"))
    # ⚠️ DIE DREI BETRIEBSFRAGEN IN DER KONSOLE (14.09.2026). Bis hierher stand
    # weder die Datenfrische noch der Terminmarkt in der Kurzausgabe - wer nur
    # die Konsole las, sah den Ausfall vom 12.09. nicht.
    _tm = terminmarkt_und_umlaufmenge
    if "nicht_verfuegbar" in _tm:
        print(f"  Terminmarkt/Umlaufmenge: NICHT PRUEFBAR - {_tm['nicht_verfuegbar']}")
    else:
        _sa, _le, _um = _tm["sammlung"], _tm["leser"], _tm.get("umlaufmenge") or {}
        print(f"  Terminmarkt: {_sa['werte_mit_zeile_letzte_30_min']} von "
              f"{_sa['kryptowerte_der_kette']} Werten mit Zeile in 30 Min., "
              f"juengste {str(_sa['juengste_zeile'])[:16]}; Leser {_le['zaehlung']}")
        print(f"  Umlaufmenge: marktrang findet {_um.get('findet_umlaufmengen', '-')} "
              f"von {_um.get('messbasis_turnover', '-')} (Stand {_um.get('datenstand', '-')})")
        for _z in _tm["auffaellig"]:
            print(f"    [!] {_z}")
    if "nicht_verfuegbar" in hebel_abgleich:
        print(f"  Hebel-Abgleich: NICHT PRUEFBAR - {hebel_abgleich['nicht_verfuegbar']}")
    else:
        print(f"  Hebel-Abgleich: letzter Erfolg {str(hebel_abgleich['letzter_erfolg'])[:16]} "
              f"(vor {hebel_abgleich['alter_stunden']} h, Grenze "
              f"{hebel_abgleich['meldegrenze_stunden']:.0f} h), offen: "
              f"{', '.join(hebel_abgleich['offen']) or 'keine'}")
        for _z in hebel_abgleich["auffaellig"]:
            print(f"    [!] {_z}")
    if isinstance(datenfrische, dict) and datenfrische.get("auffaellig"):
        print(f"  Datenfrische: {datenfrische['anzahl_auffaellig']} von "
              f"{datenfrische['anzahl_geprueft']} Quellen auffaellig")
        for _z in datenfrische["auffaellig"]:
            print(f"    [!] {_z}")
    elif isinstance(datenfrische, dict) and "anzahl_geprueft" in datenfrische:
        print(f"  Datenfrische: alle {datenfrische['anzahl_geprueft']} Quellen unauffaellig")
    if "nicht_verfuegbar" not in spaltendrift:
        offen = {k: v.get("nicht_exportiert") or []
                 for k, v in spaltendrift["spalten"].items()}
        summe = sum(len(v) for v in offen.values())
        t_offen = spaltendrift["tabellen"]["nicht_erwaehnt"]
        if summe or t_offen:
            print(f"  SCHEMA-DRIFT: {summe} Spalten und {len(t_offen)} Tabellen "
                  f"sind weder exportiert noch als bewusster Ausschluss "
                  f"vermerkt.")
            for tab, sp in offen.items():
                if sp:
                    print(f"      {tab}: {', '.join(sp)}")
            if t_offen:
                print(f"      Tabellen: {', '.join(t_offen)}")
        else:
            print("  Schema-Drift: keine - jede Spalte ist exportiert oder "
                  "als bewusster Ausschluss vermerkt.")

    # DB-Backup ganz zum Schluss (2026-08-06). Reihenfolge ist Absicht: der
    # Export ist zu diesem Zeitpunkt geschrieben, ein fehlgeschlagenes Backup
    # kostet ihn also nicht. Eigene Verbindung, weil die aus main() im
    # try/finally darueber bereits geschlossen sein kann.
    sicherungs_conn = db.get_connection()
    try:
        sicherung = _db_backup(sicherungs_conn)
    finally:
        sicherungs_conn.close()
    if sicherung["erfolg"]:
        print(f"  DB-Backup: {Path(sicherung['datei']).name} "
              f"({sicherung['bytes'] / 1e6:.1f} MB komprimiert, integrity_check ok"
              + (f", {len(sicherung['geloescht'])} alte entfernt" if sicherung["geloescht"] else "")
              + ")")
    else:
        print(f"  DB-Backup FEHLGESCHLAGEN: {sicherung['grund']} "
              f"- der Export ist davon unberuehrt")
    al_sicherung = _asset_lage_backup()                        # G19 (E-172): Protokoll asset_lage.db woechentlich mitsichern
    print("  Asset-Lage-Sicherung: " + (("%s (%.2f MB komprimiert, integrity_check ok)" % (Path(al_sicherung["datei"]).name,
                                                                                          al_sicherung["bytes"] / 1e6))
                                        if al_sicherung.get("erfolg") else str(al_sicherung.get("grund"))))
    try:
        _eintraege = [("export_version", "notebook_diagnose.json", _export_alt_bytes)]
        _eintraege += [("sicherung_rotiert", n, b) for s in (sicherung, al_sicherung) for n, b in
                       zip(s.get("geloescht") or [], s.get("geloescht_bytes") or [])]
        print(papierkorb_zeile(papierkorb_vermerke(_eintraege)))
    except Exception as exc:                                   # noqa: BLE001
        print(f"  Google-Drive-Papierkorb: Buchfuehrung nicht moeglich ({type(exc).__name__}: {exc})")


if __name__ == "__main__":
    main()

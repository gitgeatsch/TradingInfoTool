"""Datenmodelle fuer die SQLite-Tabellen (kein ORM, nur Dataclasses)."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Holding:
    symbol: str
    quantity: float
    updated_at: str
    source: str = "import"
    # Einstandspreis (2026-07-11, echter Marktpreis aus Bitpanda-Trades, siehe
    # importer/bitpanda_avg_cost.py) - EUR, nicht USD (Bitpandas trade.attributes.
    # price ist EUR-denominiert, fiat_id "1" = EUR, live verifiziert). avg_buy_price_eur
    # ist automatisch berechnet (gleitender Durchschnitt), avg_buy_price_manual_eur ein
    # manueller Override mit komplettem Vorrang. tracked_qty ist die Menge, auf die
    # sich avg_buy_price_eur bezieht - kann kleiner als quantity sein (Staking-
    # Gutschriften/externe Einzahlungen ohne bepreisten Trade bleiben bewusst
    # unbepreist statt geschaetzt).
    avg_buy_price_eur: float | None = None
    avg_buy_price_tracked_qty: float | None = None
    avg_buy_price_computed_at: str | None = None
    avg_buy_price_manual_eur: float | None = None
    # 2026-07-11, Nutzer-Fund: aktuell gestakte Menge - ueber die normalen Wallet-
    # Endpunkte strukturell unsichtbar (siehe importer/bitpanda_avg_cost.py::
    # compute_staked_quantities()), additiv zu `quantity` zu behandeln, NICHT
    # bereits darin enthalten.
    staked_quantity: float | None = None

    @property
    def effective_avg_buy_price_eur(self) -> float | None:
        """Einzige Quelle der Wahrheit fuer "welcher Einstandspreis gilt" - manueller
        Override hat komplett Vorrang vor dem automatisch berechneten Wert."""
        return self.avg_buy_price_manual_eur if self.avg_buy_price_manual_eur is not None else self.avg_buy_price_eur


@dataclass
class PriceSnapshot:
    symbol: str
    # None fuer Nicht-Krypto-Assets (Multi-Asset-Tracking, Nutzer-Idee 2026-07-09) -
    # kein Default, bleibt bewusst ein Pflichtfeld, das jeder Aufrufer explizit setzt
    # (verhindert versehentliches Vergessen bei neuen Aufrufstellen).
    coingecko_id: str | None
    price_usd: float | None
    price_eur: float | None
    market_cap_usd: float | None
    volume_24h_usd: float | None
    change_24h_pct: float | None
    fetched_at: str
    # Woher der Kurs kommt (E-207, 29.11.2026): bitpanda | okx | coingecko | yahoo.
    # None = vor E-207 geschrieben oder Quelle nicht gesetzt.
    quelle: str | None = None


@dataclass
class PriceHistoryPoint:
    coingecko_id: str
    date: str  # 'YYYY-MM-DD', UTC-Tagesbucket
    price_usd: float | None
    price_eur: float | None
    fetched_at: str


@dataclass
class FundamentalsSnapshot:
    """Aktien-Fundamentaldaten (2026-07-15, Non-Krypto-Agent-Pipeline Phase 1,
    siehe agent/aktien/pipeline.py) - komplett neue Datenkategorie, bisher nirgends
    im Projekt genutzt. Rein informativ (kein eigener Regime-Baustein), fliesst als
    Fact-Kontext in agent/aktien/analyst.py ein. P-10: einzelne fehlende Felder
    bleiben None statt geraten - kein Aufrufer sollte einen Wert erzwingen.

    Wachstumsfelder (2026-07-15, Nutzer-Nachfrage "welche Regeln fehlen noch?"):
    ohne diese waere die Bubble-Risiko-Regel (agent/aktien/analyst.py) nicht wirklich
    fundiert gewesen - ein erster Live-Test bewertete PLTRs hohes KGV faelschlich als
    "ohne erkennbares Wachstum", obwohl real ein Gewinnwachstum von +325%/Umsatz-
    wachstum von +85% vorlag (nur schlicht nie mitgeschickt)."""
    symbol: str
    kgv: float | None  # KGV = trailingPE (Kurs-Gewinn-Verhaeltnis)
    forward_kgv: float | None  # forwardPE - beruecksichtigt erwartetes Gewinnwachstum
    gewinnwachstum_pct: float | None  # earningsGrowth, als Prozent (yfinance liefert Faktor, z.B. 3.25 = +325%)
    umsatzwachstum_pct: float | None  # revenueGrowth, als Prozent
    dividendenrendite_pct: float | None  # dividendYield, als Prozent
    analysten_konsens: str | None  # recommendationKey, z.B. "buy"/"strong_buy"/"hold" - Drittmeinung, KEINE eigene Empfehlung
    analysten_kursziel_usd: float | None  # targetMeanPrice
    market_cap_usd: float | None
    sektor: str | None
    naechstes_earnings_datum: str | None  # 'YYYY-MM-DD', None wenn unbekannt/nicht gemeldet
    fetched_at: str


@dataclass
class MacroSnapshot:
    date: str  # 'YYYY-MM-DD', UTC-Tagesbucket
    btc_dominance_pct: float | None
    fear_greed_value: int | None
    fear_greed_label: str | None
    fetched_at: str
    # FRED-Leitzinsen/CPI/M2/ISM-Ersatz (api/macro.py, Spezifikation Kap. 8) - alle
    # optional, da ein einzelner fehlgeschlagener FRED-Call die anderen Werte nicht
    # blockieren soll (P-10) und FRED_API_KEY optional ist (ohne Key bleiben alle None).
    fed_funds_rate: float | None = None
    m2_geldmenge: float | None = None
    cpi_headline: float | None = None
    cpi_core: float | None = None
    ezb_einlagensatz: float | None = None
    ezb_hauptrefinanzierung: float | None = None
    ezb_spitzenrefinanzierung: float | None = None
    ism_ersatz_philly_fed: float | None = None
    boj_tagesgeldsatz: float | None = None
    bok_diskontsatz: float | None = None
    # PBoC-LPR (Eastmoney, api/macro.py) - separat von den FRED-Werten, da eigener
    # Endpunkt/eigene Fehlerklasse.
    pboc_lpr_1y: float | None = None
    pboc_lpr_5y: float | None = None
    # Globale M2-Gesamtsicht (api/onchain.py::get_all_regional_m2, Spezifikation
    # Kap. 8) - Rohwerte in ihrer jeweiligen Landeswaehrung/Einheit, bewusst NICHT
    # umgerechnet (siehe agent/krypto/regime.py fuer die waehrungsneutrale Trendberechnung
    # ueber Prozent-Veraenderung statt absoluter Summen).
    m2_eurozone: float | None = None
    m2_china: float | None = None
    m2_japan: float | None = None
    # Boden-Zielzone (AZ-4 Baustein 2, 2026-07-12, agent/krypto/regime.py::
    # _boden_zielzone()) - Preiszone in USD, nicht historisiert je Aenderung sondern
    # taeglich ueberschrieben (COALESCE-Upsert wie alle anderen Spalten hier).
    btc_boden_zielzone_von: float | None = None
    btc_boden_zielzone_bis: float | None = None
    eth_boden_zielzone_von: float | None = None
    eth_boden_zielzone_bis: float | None = None
    # ETH-Regressionswerte (indicators/calculations.py::BtcLogRegressionRisk.
    # predicted_price/residual_std) zusaetzlich zur fertigen Zone gespeichert - ETH
    # braucht (anders als BTC) einen neuen yfinance-Netzwerk-Call, der hoechstens
    # 1x/Tag ausgefuehrt wird (Tages-Cache, agent/krypto/pipeline.py::
    # _fetch_boden_zielzone_context()). Mit diesen zwei Werten laesst sich
    # _boden_zielzone() bei einem Cache-Treffer trotzdem jedes Mal FRISCH neu
    # rechnen (z.B. falls sich reifegrad_daempfer_staerke seit dem letzten Fetch
    # geaendert hat), statt nur die fertige alte Zone stur zu uebernehmen.
    eth_regression_predicted_price: float | None = None
    eth_regression_residual_std: float | None = None
    # Regime-Glaettung (2026-08-06, siehe agent/krypto/regime.py::regime_score()).
    # regime_score_stetig 0..1 (0 = klar baerisch), regime_min_konfidenz_stetig ist
    # die daraus interpolierte Mindestkonfidenz in Prozent, btc_abstand_ema50_prozent
    # der Abstand von BTC zur EMA50. Alle drei rein zur Anzeige persistiert - die
    # Entscheidung faellt weiterhin live in risk_gate.py.
    regime_score_stetig: float | None = None
    regime_min_konfidenz_stetig: float | None = None
    btc_abstand_ema50_prozent: float | None = None
    # Aktien-Baermarkt-Overlay: nur die rohen Drawdown-Werte gespeichert, bewusst
    # KEIN gespeichertes "aktiv"-Bool - der Schwellenwert (config.yaml
    # boden_zielzone.equities_baermarkt_schwelle_prozent) kann sich spaeter aendern,
    # ein gespeichertes Bool wuerde alte Zeilen dann falsch einfrieren.
    equities_sp500_drawdown_pct: float | None = None
    equities_nasdaq_drawdown_pct: float | None = None
    # Regime-Status-Anzeige (2026-07-17, Regime-Status+Parameter-Uebersicht) -
    # agent/krypto/regime.py::RegimeResult berechnet diese Felder bei jedem
    # Pipeline-Lauf frisch, sie wurden bisher aber nirgends gespeichert (nur
    # regime/regime_source ueberleben in signals). Ergaenzt um sie fuer eine
    # rein passive "letzter bekannter Stand"-Anzeige verfuegbar zu machen, ohne
    # dafuer einen neuen Live-Recompute anzustossen. dominance_trend_label wird
    # bewusst NICHT gespeichert - reine Funktion, jederzeit aus der bereits
    # vorhandenen Historie neu berechenbar (siehe regime.py::_dominance_trend_label()).
    zyklus_risiko: float | None = None
    zyklus_risiko_begruendung: str | None = None
    liquiditaets_regime: str | None = None
    liquiditaets_regime_begruendung: str | None = None
    btc_trend_label: str | None = None
    regime_reason: str | None = None
    # VIX-Fruehindikator (2026-07-18) - im Gegensatz zum nachlaufenden Aktien-
    # Baermarkt-Drawdown-Status (equities_sp500/nasdaq_drawdown_pct oben) ein
    # VORLAUFENDES Optionsmarkt-Stimmungssignal (^VIX via yfinance), taeglich
    # gecacht wie die uebrigen Boden-Zielzone-Werte. Nur der Rohwert gespeichert,
    # kein Label - Baender koennten sich spaeter aendern (analog zum
    # equities_baermarkt-Bool-Verzicht oben).
    vix_wert: float | None = None
    # Dollar-Index (DXY, 2026-07-28, Abschnitt 6 Fakten_Entscheidungsmappe.md) -
    # api/macro.py::get_dollar_index_trend() braucht einen 12-Monats-Verlauf, um
    # den Trend zu bestimmen (anders als VIX also keine reine Momentaufnahme).
    # Beide Werte (aktueller Stand + bereits klassifizierter Trend) taeglich
    # gecacht wie vix_wert, ueber agent/krypto/pipeline.py::
    # _fetch_boden_zielzone_context() abgerufen und in RegimeResult (regime.py)
    # durchgereicht - dieselbe gemeinsame Stelle, die bereits alle 6 Pipelines
    # (Krypto Spot/Hebel, Aktien, Rohstoffe, Themen-ETF, Hedge) versorgt.
    dollar_index_wert: float | None = None
    dollar_index_trend: str | None = None


@dataclass
class Signal:
    """Ergebnis der Agent-Pipeline (Spezifikation Kap. 5, Ausgabeformat P-5).
    Append-only - jeder Pipeline-Lauf fuegt eine neue Zeile ein (Audit-Trail, Z-4/B-6),
    nie ein Upsert. id=None vor dem Insert."""
    symbol: str
    created_at: str
    action: str  # KAUFEN|VERKAUFEN|TAUSCHEN|HALTEN|NACHKAUFEN
    gate_passed: bool
    gate_reason: str | None
    risk_veto: bool
    facts_json: str
    id: int | None = None
    pipeline_version: str = "1"
    confidence_pct: float | None = None
    short_reasoning: str | None = None
    long_reasoning_technisch: str | None = None
    long_reasoning_fundamental: str | None = None
    long_reasoning_makro: str | None = None
    position_size_usd: float | None = None
    position_size_eur: float | None = None
    position_size_note: str | None = None
    entry_usd: float | None = None
    entry_eur: float | None = None
    stop_loss_usd: float | None = None
    stop_loss_eur: float | None = None
    take_profit_usd: float | None = None
    take_profit_eur: float | None = None
    holding_duration: str | None = None
    holding_duration_reason: str | None = None
    key_risks_text: str | None = None
    regime: str | None = None
    regime_source: str | None = None
    forecast_bull_text: str | None = None
    forecast_bull_prob_pct: float | None = None
    forecast_base_text: str | None = None
    forecast_base_prob_pct: float | None = None
    forecast_bear_text: str | None = None
    forecast_bear_prob_pct: float | None = None
    tauschen_target_symbol: str | None = None
    risk_veto_reason: str | None = None
    # Selbst gewaehltes HALTEN (2026-07-31) - mirror HebelSignal.ist_reines_
    # llm_halten-Docstring fuer die volle Herleitung. Spot hat keine Kontra-
    # these-Uebersetzung wie Hebel, das Prinzip bleibt aber aus Symmetrie-
    # gruenden identisch: True NUR wenn die urspruengliche LLM-Aktion bereits
    # "HALTEN" war UND am Ende weiterhin "HALTEN" ist UND kein risk_veto
    # gesetzt wurde (siehe risk_gate.py::post_check(), original_action).
    ist_reines_llm_halten: bool = False
    # Rohe LLM-Aktion VOR jedem Veto (2026-07-31, Nachtrag - Kontraprüfung
    # nach dem obigen Feature): persistiert dieselbe Groesse, die
    # ist_reines_llm_halten schon intern verwendet - hier zusaetzlich als
    # eigenes Feld, damit _hat_veto_schatten_these() sie ebenfalls lesen
    # kann. Spot hat keinen unbedingten Veto-Zweig (kauf_erlaubt-Check ist
    # immer an `action in _BUY_ACTIONS` gebunden), daher rein zur Symmetrie
    # mit HebelSignal.original_action persistiert - kein Diskriminator-Bug
    # hier zu beheben.
    original_action: str | None = None
    # Re-Evaluierung-faellig-Flag (2026-08-01, Spot-Verkaufs-Luecke Schritt 4):
    # True, wenn dieses Symbol beim Erzeugen des Signals in db.py::
    # get_symbole_mit_erreichtem_halte_kriterium() stand (das vom LLM selbst
    # gesetzte halte_kriterium/Regel 17 wurde erreicht). Persistiert zur
    # Erzeugungszeit statt retroactiv abgeleitet, weil die Funktion nur den
    # AKTUELLEN Kurs/die aktuelle Watchlist kennt - eine rueckwirkende
    # Berechnung anhand des gespeicherten Signals waere nicht mehr moeglich.
    # Nur Spot-family (Krypto/Aktien/Rohstoffe/Themen-ETF) - Hebel hat kein
    # halte_kriterium-Aequivalent, daher kein Pendant auf HebelSignal.
    war_re_evaluierung_faellig: bool = False
    groq_raw_response: str | None = None
    groq_model: str | None = None
    # Gegenargument-Pflichtfeld (2026-07-18, Regel 22 in analyst.py::SYSTEM_PROMPT,
    # echter CAT-Fall - Selbstkritik-Schritt in einem einzigen Call statt eines
    # teuren zweiten LLM-Aufrufs) - das staerkste Argument GEGEN die eigene
    # Empfehlung, MUSS die Konfidenz beeinflussen.
    gegenargument: str | None = None
    # Nachtraegliche Umsetzungs-Rueckmeldung (Nutzer-Idee 2026-07-07, umgesetzt
    # 2026-07-09) - None = noch nicht entschieden/nicht abgefragt, sonst True/False.
    # umgesetzt_menge/-preis_usd sind bewusst optional (koennen leer bleiben, auch
    # wenn umgesetzt=True) - fuer eine spaetere Empfehlung-vs-Realitaet-Auswertung.
    umgesetzt: bool | None = None
    umgesetzt_am: str | None = None
    umgesetzt_menge: float | None = None
    umgesetzt_preis_usd: float | None = None
    # Entry/Stop-Loss/Take-Profit als Kurszonen statt Einzelwerte (2026-07-10,
    # Nutzer-Wunsch "von/bis" statt Punktwert). Alte *_usd/*_eur-Spalten bleiben fuer
    # Bestandszeilen (Append-only, Z-4/B-6) - neue Zeilen befuellen NUR die *_von/*_bis-Spalten.
    entry_usd_von: float | None = None
    entry_usd_bis: float | None = None
    entry_eur_von: float | None = None
    entry_eur_bis: float | None = None
    stop_loss_usd_von: float | None = None
    stop_loss_usd_bis: float | None = None
    stop_loss_eur_von: float | None = None
    stop_loss_eur_bis: float | None = None
    take_profit_usd_von: float | None = None
    take_profit_usd_bis: float | None = None
    take_profit_eur_von: float | None = None
    take_profit_eur_bis: float | None = None
    # Mindestziel-Kurs/Zeitschaetzung (2026-07-27, Performance-Messung-
    # Expertenanalyse) - anders als outcome_max_realisiertes_crv/
    # outcome_mindestziel_erreicht_am weiter unten (die stehen erst NACHTRAEGLICH
    # per Backward-Tracking fest) sind diese beiden Felder rein arithmetisch aus
    # Entry/Stop-Loss (wie die Take-Profit-Zone oben) und stehen SOFORT bei
    # Signal-Erstellung fest - siehe agent/krypto/backward_tracking.py::
    # mindestziel_preis()/schaetze_mindestziel_zeitraum_tage(). Min-Kurs-
    # Gegenstueck zur bestehenden Take-Profit-Zone (Max-Kurs).
    mindestziel_usd: float | None = None
    # Nachtrag (2026-07-27, gleicher Tag, Nutzer-Fund am NEAR-Signal-Review):
    # anders als Entry/Stop-Loss/Take-Profit/Liquidationspreis/Eigenkapitalbedarf
    # bekam das Mindestziel bei seiner Einfuehrung oben KEINE EUR-Ableitung -
    # genau die Luecke, die der ganze Grundsatzfix eigentlich schliessen sollte.
    mindestziel_eur: float | None = None
    mindestziel_zeitraum_tage_geschaetzt: float | None = None  # rechnerisch angenommen, kein Versprechen
    # Top-5 rangierte Gruende (2026-07-10) - flach abgelegt analog forecast_bull/base/bear,
    # rang ergibt sich implizit aus der Spaltennummer.
    top_grund_1_kategorie: str | None = None
    top_grund_1_text: str | None = None
    top_grund_2_kategorie: str | None = None
    top_grund_2_text: str | None = None
    top_grund_3_kategorie: str | None = None
    top_grund_3_text: str | None = None
    top_grund_4_kategorie: str | None = None
    top_grund_4_text: str | None = None
    top_grund_5_kategorie: str | None = None
    top_grund_5_text: str | None = None
    # Strukturiertes Halte-Kriterium (2026-07-10), ersetzt holding_duration fuer neue
    # Signale (Feld bleibt fuer Bestandszeilen erhalten).
    halte_kriterium_bucket: str | None = None
    halte_kriterium_ziel_preis_usd: float | None = None
    halte_kriterium_ziel_preis_eur: float | None = None
    halte_kriterium_ziel_datum: str | None = None
    halte_kriterium_bedingung_text: str | None = None
    halte_kriterium_reasoning: str | None = None
    # Backward-Tracking (2026-07-10, Selbstverifikations-Vision Schritt 2, seit
    # 2026-07-27 auch VERKAUFEN/TAUSCHEN - siehe agent/krypto/backward_tracking.py::
    # check_signal_outcome() Docstring fuer die richtungsabhaengige Spiegelung),
    # vergleicht die Entry/Stop/Take-Zonen gegen die seit created_at vorliegende
    # Kurshistorie. None = noch nie geprueft (oder Action ohne Zonen-These, z.B. HALTEN).
    outcome_status: str | None = None  # offen | take_profit_erreicht | stop_loss_erreicht | abgelaufen_unentschieden | nicht_anwendbar
    outcome_geprueft_am: str | None = None
    outcome_entschieden_am: str | None = None
    outcome_realisiertes_crv: float | None = None
    outcome_datenquelle: str | None = None  # real (OHLC) | proxy (Tagesschlusskurs)
    # Unabhaengiges Mindestziel / MFE-Tracking (2026-07-27, Nutzer-Wunsch nach der
    # Performance-Messung-Expertenanalyse) - siehe agent/krypto/backward_tracking.py
    # Modul-Docstring. Hoechstes je erreichtes CRV (Maximum Favorable Excursion -
    # "steigend" bei KAUFEN/NACHKAUFEN, "fallend" bei VERKAUFEN/TAUSCHEN, siehe
    # check_signal_outcome()s ist_short-Spiegelung), UNABHAENGIG vom finalen
    # outcome_status - trennt "war die Richtung wenigstens zeitweise richtig" von
    # "wurde die exakte TP/SL-Zonen-Ausfuehrung getroffen".
    outcome_max_realisiertes_crv: float | None = None
    outcome_mindestziel_erreicht_am: str | None = None
    # Veto-Schatten-Tracking (2026-07-28, siehe database/db.py::_SIGNAL_VETO_SHADOW_
    # NEW_COLUMNS-Docstring fuer die volle Herleitung) - trackt Signale, deren
    # `action` durch einen Risk-Gate-Veto (z.B. CRV-Pflicht, Bitpanda/Cash-Veto,
    # Regime-Mindestkonfidenz R-5.10) auf HALTEN zurueckgestuft wurde, OBWOHL das
    # LLM urspruenglich einen echten Trade (KAUFEN/NACHKAUFEN/VERKAUFEN/TAUSCHEN)
    # vorgeschlagen hatte. Diskriminator (kein eigenes Feld noetig): `risk_veto ==
    # True and action == "HALTEN"` UND entry/stop_loss/take_profit-Zonen gesetzt -
    # nur dann ist ueberhaupt eine hypothetische These vorhanden, die sich
    # nachverfolgen laesst. Komplett getrennte Spalten (Option B) statt Wieder-
    # verwendung der outcome_*-Felder, damit eine vergessene Filterstelle nie
    # hypothetische mit echten Trade-Ergebnissen vermischt. Selbe Statuswerte wie
    # outcome_status (OUTCOME_OFFEN/TAKE_PROFIT/STOP_LOSS/ABGELAUFEN/UEBERHOLT/
    # NICHT_ANWENDBAR), berechnet in agent/krypto/backward_tracking.py::
    # check_signal_veto_shadow_outcome(). Da `action` bereits auf HALTEN steht,
    # wird die Handelsrichtung fuer die Zonen-Auswertung aus der relativen
    # Reihenfolge stop_loss/entry/take_profit abgeleitet, nicht aus `action`.
    # ⚠️⚠️ SEIT 12.09.2026 GIBT ES ZWEI ARTEN VON VETO - und dies ist die
    # zentrale Stelle, an der steht, welche (Nutzerauftrag: "das risk_veto
    # mit einer Beschreibung und Hinweis kennzeichnen").
    #
    #     risk_veto        sagt DASS ein Nein da war - nicht WELCHES.
    #     veto_art         sagt WELCHES:
    #
    #         NULL           Altbestand (alle 419 Zeilen bis 12.09.) oder
    #                        unbekannt - fuer die Auswertung wie "risk_gate"
    #         "risk_gate"    Risk-Gate der ALTEN Kette: CRV-Pflicht,
    #                        Bitpanda-/Cash-Veto, Regime-Mindestkonfidenz
    #         "entscheider"  Stufe 12 der NEUEN Kette: das gemessene
    #                        Potential liegt unter der Schwelle seiner
    #                        Datenlage
    #
    # ⚠️ WARUM DAS FELD NOETIG WURDE: der zweite Arm bringt rund 1.251 Zeilen
    # PRO WOCHE gegen 419 im gesamten Altbestand. Ohne Trennung waeren die
    # alten nach einem Monat 1,4 % der Menge, und jede Auswertung, die
    # `risk_veto` zaehlt, haette stillschweigend ihre Bedeutung geaendert -
    # ohne dass jemand etwas aendert.
    #
    # ⚠️⚠️ WER `risk_veto` AUSWERTET, MUSS `veto_art` MITFILTERN. Die Frage
    # "war unser Nein richtig?" ist fuer beide Arten dieselbe, die ANTWORT
    # nicht: das eine ist ein Risikoregel-Nein, das andere ein
    # Bewertungs-Nein.
    veto_art: str | None = None
    veto_outcome_status: str | None = None
    veto_outcome_geprueft_am: str | None = None
    veto_outcome_entschieden_am: str | None = None
    veto_outcome_realisiertes_crv: float | None = None
    veto_outcome_max_realisiertes_crv: float | None = None
    veto_outcome_mindestziel_erreicht_am: str | None = None
    # Selbst-gewaehltes-HALTEN-Schatten-Tracking (2026-07-31) - mirror
    # HebelSignal.selbst_halten_outcome_*-Docstring. Eigenstaendige Kopie von
    # veto_outcome_* statt Wiederverwendung derselben Spalten (Option-B-
    # Konvention dieses Projekts). Diskriminator: `ist_reines_llm_halten ==
    # True` UND entry/stop_loss/take_profit-Zonen gesetzt, siehe agent/krypto/
    # backward_tracking.py::_hat_selbst_halten_these(). Richtung fuer die
    # Zonen-Auswertung wird wie beim Veto-Pendant aus der relativen
    # Reihenfolge stop_loss/entry/take_profit abgeleitet (_richtung_aus_
    # zonen()), nicht aus `action` (steht bereits auf HALTEN).
    selbst_halten_outcome_status: str | None = None
    selbst_halten_outcome_geprueft_am: str | None = None
    selbst_halten_outcome_entschieden_am: str | None = None
    selbst_halten_outcome_realisiertes_crv: float | None = None
    selbst_halten_outcome_max_realisiertes_crv: float | None = None
    selbst_halten_outcome_mindestziel_erreicht_am: str | None = None
    # AZ-4-Tranchen (2026-07-12, gestaffelte Kauf-/Verkaufszonen) - JSON-Liste von
    # {rang, anteil_prozent, zone, trigger_bedingung}, rein informativ (siehe
    # agent/krypto/analyst.py::_validate()). None = keine Tranchierung vorgeschlagen
    # (Normalfall) oder Groq-Antwort war fehlerhaft (wird dann verworfen, kein Fehlerfall
    # fuer das Gesamtsignal).
    tranchen_json: str | None = None
    # Cash-Reserve-Ziel (AZ-4 Baustein 3, 2026-07-12, agent/krypto/risk_gate.py::
    # compute_cash_reserve_ziel()) - nur befuellt bei BTC/ETH-Signalen im Regime
    # baer/krise_extrem/seitwaerts. Rein informativ, kein neues Veto.
    cash_reserve_ziel_btc_usd: float | None = None
    cash_reserve_ziel_eth_usd: float | None = None
    cash_reserve_ziel_gesamt_usd: float | None = None
    cash_reserve_ziel_begruendung: str | None = None
    # Cash-Veto (2026-07-18, Detailanalyse "Anzeige/Info bei Cash-Block") -
    # spiegelt den tatsaechlichen RM-4-Zustand dieser Bewertung, siehe
    # agent/krypto/risk_gate.py::RiskPreCheckResult.cash_veto-Docstring. Bewusst
    # getrennt von risk_veto/risk_veto_reason (die nur feuern, wenn das Modell
    # eine Regel MISSACHTET hat) - cash_veto ist auch bei regelkonformem,
    # selbst gewaehltem HALTEN gesetzt.
    cash_veto: bool = False
    cash_veto_reason: str | None = None
    # Risikofaktoren-Liste (2026-07-19, E-Mail-/App-Neustrukturierung in 3
    # Abschnitte: Mathematisch berechnet / LLM-Bewertung / Konklusion) - JSON-
    # serialisierte Liste von {"name", "bewertung": positiv|neutral|negativ,
    # "begruendung"}, deterministisch aus agent/krypto/risk_gate.py::
    # compute_risikofaktoren() berechnet, siehe dortigen Docstring. NICHT vom
    # LLM generiert - echter AVAX-Hebel-Fund zeigte, dass das Modell
    # antizyklische Fakten selbst fehlinterpretieren kann.
    risikofaktoren_json: str | None = None
    # Signal-Fazit (2026-07-25, Regel 29 in analyst.py::SYSTEM_PROMPT, Memory
    # feedback_llm_synthese_kein_deterministischer_override.md) - abschliessendes
    # LLM-Synthese-Verdikt ueber die eigene, bereits fertige Analyse. Bewusst
    # KEIN deterministischer Override von fazit_folgen/fazit_kurzfazit - nur
    # fazit_konsistenz_hinweis (rein diagnostisch, agent/krypto/risk_gate.py::
    # _fazit_konsistenz_hinweis()) vergleicht das Fazit mit der EIGENEN
    # confidence_pct desselben Laufs, ohne den Fazit-Wert selbst zu aendern.
    fazit_folgen: str | None = None  # 'ja'|'nein'|'mit_vorbehalt'
    fazit_kurzfazit: str | None = None
    fazit_konsistenz_hinweis: str | None = None

    # Z.ai-Konsistenz-Check (2026-07-27, Ausweitung von HebelSignal auf Spot -
    # siehe agent/krypto/gegenpruefung.py Modul-Docstring "Erweiterung").
    zai_gegenpruefung_urteil: str | None = None  # 'konsistent'|'widerspruch'
    zai_gegenpruefung_kurzbegruendung: str | None = None
    # Richtungs-Abgleich (Nachtrag 2026-07-27, Ausweitung von Z.ai auf alle
    # Assetklassen) - Pendant zu HebelSignal.zai_eigene_richtung etc. Spot-
    # family hat kein echtes richtung-Feld (KAUFEN/VERKAUFEN/NACHKAUFEN/
    # TAUSCHEN/HALTEN statt LONG/SHORT) - agent/krypto/gegenpruefung.py::
    # richtung_aus_action() leitet die fuer den Vergleich erwartete Richtung
    # deterministisch aus der Action ab. uebereinstimmung wird wie bei Hebel
    # deterministisch in Python verglichen, nicht vom LLM selbst beurteilt.
    zai_eigene_richtung: str | None = None  # 'LONG'|'SHORT'|'NEUTRAL'
    zai_uebereinstimmung: str | None = None  # 'ja'|'nein'
    zai_richtung_kurzbegruendung: str | None = None

    # ------------------------------------------------------------------
    # DIE ROLLEN-KETTE (14.08.2026) - NACHGEZOGEN NACH EINEM ECHTEN AUSFALL.
    #
    # `signal_abbildung.SPALTEN_SIGNAL` hat diese fuenfzehn Spalten an die
    # Tabelle angelegt. Die Klasse hier wurde nicht mitgezogen - und
    # `_row_to_signal()` baut sie aus `SELECT *`:
    #
    #     TypeError: Signal.__init__() got an unexpected keyword argument
    #                'quelle_kette'
    #
    # WAS DARAN DER EIGENTLICHE FEHLER IST: es brach nicht, als das erste
    # Rollen-Signal geschrieben wurde, sondern schon bei der MIGRATION.
    # `SELECT *` liefert alle Spalten, egal was in der Zeile steht - also war
    # JEDES Signal ab diesem Moment unlesbar, auch jedes alte. Dreizehn
    # Aufrufer von `get_latest_signal` hingen daran, darunter die Auswertung,
    # die den Fehler gemeldet hat.
    #
    # DIE ANDERE OPTION WAERE FALSCH GEWESEN. Die Spalten vor `_row_to_signal`
    # aus der Zeile zu werfen haette den Fehler auch beseitigt - und die Daten
    # des Umbaus fuer jeden Leser dauerhaft unsichtbar gemacht. Wir haben sie
    # geschrieben, um sie zu lesen.
    #
    # LEHRE: `SPALTEN_SIGNAL` und diese Klasse muessen zusammen wachsen. Genau
    # das prueft jetzt `pruefe_pakete`, damit die naechste neue Spalte nicht
    # wieder still den Lesepfad kappt.
    quelle_kette: str | None = None            # 'rollen' | None (alte Kette)
    # S-2 (23.08.2026): DER AUFTRAG GEHOERT AN DAS SIGNAL.
    #
    # ⚠️ Die Kette bekommt seit dem 12.08. Instrument UND Strategie
    # uebergeben, prueft beides und baut den Prompt danach - und hat
    # die Strategie beim Schreiben vergessen. Das Instrument steckt
    # immerhin im Feld `hebel` (gefuellt = Hebel), die Strategie
    # nirgends. Damit war 'je Strategie getrennt messen' dauerhaft
    # unmoeglich: was nicht in der Zeile steht, rekonstruiert keine
    # spaetere Auswertung.
    strategie: str | None = None               # 'einstieg' | 'swing' | 'akkumulation'
    # 17.09.2026 (Schritt 59 Phase 0.10, 2.456-abgrenzung): die Gruppe des
    # Laufs - krypto | aktien | rohstoffe | themen_etf | hedge; Altzeilen leer.
    gruppe: str | None = None
    phase: str | None = None
    ausstieg_outcome_status: str | None = None
    ausstieg_outcome_geprueft_am: str | None = None
    ausstieg_kurs_eur: float | None = None
    ausstieg_kurs_quelle: str | None = None
    ausstieg_bewegung_5_pct: float | None = None
    ausstieg_bewegung_20_pct: float | None = None
    # L3a (28.08.2026): DIE LIQUIDATION AN DER ZEILE.
    #
    # ⚠️ DERSELBE FEHLER WIE BEI `strategie` DARUEBER, eine Stufe spaeter.
    # `entscheidungsrechnung` rechnet den Wert, die Mail nennt ihn - und
    # gespeichert wurde er nie, weil `signals` keine Spalte dafuer hatte.
    # `felder_aus_entscheidung` liess ihn deshalb STILLSCHWEIGEND fallen.
    #
    # NUR BEIM HEBEL gefuellt. Fuer Spot gibt es keine Liquidation; eine Null
    # waere eine erfundene Zahl und saehe aus wie eine gemessene.
    #
    # ⚠️ DIESES FELD MUSS HIER STEHEN, auch wenn die alte Kette es nie setzt:
    # `Signal` wird aus `SELECT *` gebaut, und eine Spalte ohne Feld kappt
    # JEDEN Lesepfad. Genau das hat die Suite gefangen.
    liquidation_etwa_eur: float | None = None  # nur Hebel, sonst None
    # H-5 (11.09.2026): was der Trade am Stop verliert, aus der Rechnung. Der
    # Aggregat-Deckel summiert offene Hebelrisiken; `position_size_eur` ist die
    # Tranche der Modellantwort, nicht der gerechnete Betrag.
    verlust_am_stop_eur: float | None = None
    # P1 (24.08.2026): DAS URTEIL VON Z1 AN DER ZEILE.
    #
    # ⚠️ Z1 lief, ging in die Mail und in die Zaehlung - und nicht in
    # die Zeile. Damit war die einzige deterministische Pruefung der
    # Kette nie gegen Ergebnisse messbar.
    #
    # DREI ZUSTAENDE, und der mittlere ist der wichtige:
    #   None  Z1 lief nicht
    #   ''    Z1 lief und fand nichts
    #   'Z-1' Z1 lief und schlug an
    z1_verletzt: str | None = None
    # ⚠️ OHNE DIESE ZAHL SIEHT 'sauber' IMMER GLEICH AUS - egal ob
    # dreissig Zahlen geprueft wurden oder keine einzige.
    z1_zahlen_geprueft: int | None = None
    unabhaengige_faktoren: int | None = None
    # P1a (19.08.2026): die auffaelligen Perzentilzeilen der Mail, als JSON.
    # Sie entscheiden nichts - sie halten fest, WO ein Extrem vorlag, damit
    # spaeter messbar wird, ob Extreme tragen. Ohne dieses Feld waere die
    # Kennzeichnung reine Anzeige und mit dem naechsten Umlauf vergessen.
    auffaellige_json: str | None = None
    belege_json: str | None = None             # die Belege SELBST, nicht nur
                                               # ihre Anzahl (14.08.) - sonst
                                               # ist "warum erfolgte die
                                               # Entscheidung" nachtraeglich
                                               # unbeantwortbar
    umgeworfen_durch: str | None = None
    # SCHRITT 44, 2a/2b (12.09.2026): die gerechnete Bewertung NEBEN dem
    # Modellurteil. Ohne sie laesst sich "traegt die Bewertung?" nicht
    # beantworten - die verworfenen Faelle stuenden nirgends.
    # ⚠️ Der WERT allein reicht nicht: 0,05 R kann ueber oder unter der
    # Schwelle liegen, je nach Datenlage des Symbols. Deshalb beide.
    potential_r: float | None = None
    potential_schwelle_r: float | None = None
    umgeworfen_preis_eur: float | None = None
    # ⚠️⚠️ DER KURS ZUM ZEITPUNKT DER EMPFEHLUNG (Schritt 48, 13.09.2026).
    #
    # Ein EINSTIEG haelt seine Lage in `entry_usd_von/bis` und
    # `stop_loss_*` fest - ein AUSSTIEG hielt bis heute GAR NICHTS fest.
    # `_sende_ausstieg` reichte `rechnung=None` durch, und vom
    # Empfehlungszeitpunkt blieb nur der Zeitstempel.
    #
    # Was das kostete, steht in 2.403: die Guetemessung muss mit dem
    # TAGESSCHLUSS rechnen. Bei H10 schlaegt VERKAUFEN den Zufall
    # deutlich (78,8 % gegen 50,0 %), bei H3 liegt es AM Zufall - wer den
    # Kurs der Stunde nicht kennt, kann kurze Horizonte nicht beurteilen.
    #
    # ⚠️ NUR ERFASSEN, NICHT BEWERTEN: die Spalte aendert keinen Ablauf,
    # keine Mail und keine Sperre. Bei 15 bis 20 Ausstiegen am Tag stehen
    # in vier Wochen rund 500 auswertbare Faelle da.
    kurs_bei_empfehlung_eur: float | None = None
    umgeworfen_bis: str | None = None
    lagebild_id: int | None = None
    prompt_stand: str | None = None
    fx_eur_je_usd: float | None = None
    schwankung_perzentil: float | None = None
    momentum_perzentil: float | None = None
    volumen_perzentil: float | None = None
    zai_stimmen: int | None = None             # 3 = einstimmig, 2 = knapp
    richtung: str | None = None
    hebel: float | None = None                 # NUR bei Hebel gesetzt - die
                                               # Spalte ist der Topf-
                                               # Unterscheider, siehe
                                               # toepfe.sql_bedingung()
    modell: str | None = None
    # ⚠️ E1 (18.08.2026): kam der Trade ueberhaupt zustande?
    #
    # 1 = die Einstiegszone wurde beruehrt, 0 = nicht, None = nicht ermittelt.
    # Die Spalte lag seit E1 auf `signals` UND `hebel_signals`, stand aber in
    # KEINER der beiden Klassen - sie war damit nur beschreibbar, nicht
    # lesbar. Am 22.08. hat genau das die App am Notebook nicht mehr starten
    # lassen: `_row_to_hebel_signal()` gab die Zeile ungefiltert in den
    # Konstruktor, und eine unbekannte Spalte ist dort ein TypeError.
    einstieg_erreicht: int | None = None

    # ⚠️ DERSELBE FALL, EIN JAHR SPAETER NOCH EINMAL (03.09.2026).
    #
    # `instrument` liegt seit dem 23.08. auf `signals` - angelegt von
    # `db.py:813` per ALTER TABLE - und stand in KEINER Klasse. Gefunden
    # hat es die Suite am NOTEBOOK, nicht am Desktop: dort ist die Spalte
    # gar nicht erst migriert (134 Spalten gegen 135).
    #
    # ⚠️ HEUTE IST ES UNGEFAEHRLICH, und das ist der Unterschied zum
    # 22.08.: `_row_to_signal` filtert seither auf die bekannten Felder
    # (`Signal(**{k: v for k, v in data.items() if k in _bekannt})`). Die
    # Spalte kappt also keinen Lesepfad mehr - ihr WERT ging nur still
    # verloren, und niemand hat ihn vermisst.
    #
    # Aufgenommen wird sie trotzdem: eine Spalte, die geschrieben und nie
    # gelesen werden kann, ist eine Falle fuer den naechsten, der sie
    # braucht - und der Rollen-Lauf schreibt sie bei jedem Signal.
    instrument: str | None = None


@dataclass
class MarktscanCandidate:
    """Ein von agent/krypto/marktscan.py entdeckter, bewerteter Kandidat (Spezifikation
    Kap. 13, Stufe A-D). Anders als Signal (reines Append-only-Log je Pipeline-Lauf)
    ist das ein EINZELNER, veraenderlicher Datensatz mit Lifecycle-`status` (U-10) -
    ein `upsert`, kein `insert` je Scan. id=None vor dem ersten Insert."""
    coingecko_id: str
    symbol: str
    name: str
    discovered_at: str
    discovery_source: str  # 'trending' | 'top_gainers'
    scan_run_id: str
    filter_a_bestanden: bool
    id: int | None = None
    # Stufe A
    tier: str | None = None  # 'tier1'|'tier2'|'tier3'|None (unter Tier-3-Untergrenze)
    market_cap_usd: float | None = None
    volume_24h_usd: float | None = None
    vol_marktkap_ratio: float | None = None
    alter_tage_geschaetzt: int | None = None
    alter_tage_quelle: str | None = None  # 'atl_date_proxy'
    filter_a_begruendung: str | None = None
    # Handelsboersen-Check (Nutzer-Wunsch 2026-07-09, api/bitpanda.py) - bewusst NUR
    # Warnung, kein Stufe-A-Ausschluss (ein nicht gelisteter Coin kann trotzdem
    # beobachtenswert sein). None = Pruefung fehlgeschlagen/nicht durchgefuehrt.
    bitpanda_gelistet: bool | None = None
    # Marktdaten zum Entdeckungszeitpunkt
    price_usd: float | None = None
    price_eur: float | None = None
    change_24h_pct: float | None = None
    # Stufe B (0-100 je Kategorie, None wenn nicht bewertbar)
    score_technik: float | None = None
    score_fundamental: float | None = None
    score_momentum: float | None = None
    score_kontext_makro: float | None = None
    signale_technik_json: str | None = None
    signale_fundamental_json: str | None = None
    signale_momentum_json: str | None = None
    signale_kontext_json: str | None = None
    # Stufe C
    score_gesamt: float | None = None
    gewichte_json: str | None = None
    regime_bei_scan: str | None = None
    # Stufe D
    einstufung: str | None = None  # 'kein_treffer'|'watchlist_wuerdig'|'kaufkandidat'
    einstufung_begruendung: str | None = None
    small_cap_budget_hinweis: str | None = None
    # optionale Groq-Begruendung (hybrid, siehe agent/krypto/marktscan.py)
    groq_kurzbegruendung: str | None = None
    groq_langbegruendung_json: str | None = None
    groq_generiert_am: str | None = None
    # Providerkennzeichnung (2026-07-14, z.B. "cerebras:...") - analog zu
    # Signal.groq_model/HebelSignal.llm_model, siehe update_marktscan_candidate_groq_writeup().
    # Bugfix 2026-07-15: Spalte existierte seit der Gemini-Integration bereits in der
    # DB (_migrate_marktscan_candidates_columns()), aber dieses Feld fehlte hier -
    # jeder SELECT * ueber _row_to_marktscan_candidate() brach seitdem mit
    # "unexpected keyword argument 'llm_model'" (real auf dem Notebook aufgetreten).
    llm_model: str | None = None
    # Lifecycle (U-10)
    status: str = "neu"  # 'neu'|'nutzer_behalten_manuell_uebernommen'|'nutzer_verworfen'
    status_geaendert_am: str | None = None
    # Erfolgsmessung (2026-07-30, siehe agent/krypto/marktscan_backward_tracking.py) -
    # analog zu Signal/HebelSignal, aber CoinGecko-OHLC- statt Kraken-basiert (Marktscan-
    # Coins sind meist nicht Kraken-gelistet).
    outcome_status: str = "nicht_anwendbar"  # nicht_anwendbar|offen|erfolg|kein_erfolg
    outcome_gestartet_am: str | None = None
    outcome_geprueft_am: str | None = None
    outcome_return_pct: float | None = None  # bei jedem Check aktualisiert, auch waehrend 'offen'
    mindestziel_usd: float | None = None
    mindestziel_zeitraum_tage_geschaetzt: float | None = None


@dataclass
class OhlcPoint:
    """Echte Tageskerze von Kraken (nicht die CoinGecko-Schlusskurs-Naeherung)."""
    symbol: str
    currency: str  # 'USD' oder 'EUR'
    date: str  # 'YYYY-MM-DD', UTC-Tagesbucket
    open: float
    high: float
    low: float
    close: float
    volume: float
    fetched_at: str


@dataclass
class OpenInterestSnapshot:
    """Zeitreihen-Punkt fuer Open Interest/Funding-Rate/Long-Konten-Anteil je
    Boerse (Hebel-Screening, 2026-07-14, siehe docs/hebel_positionsformel.md).
    Bisher wurde OI nur live/on-demand in agent/krypto/anticyclic.py::assess()
    abgerufen, nie gespeichert - fuer die %-Aenderung uebers Lookback-Fenster
    (Trendfolge-Zweig) braucht es eine echte Historie. Wie price_history_ohlc
    KEINE Pruning-Logik (Zeilen akkumulieren dauerhaft)."""
    symbol: str
    exchange: str  # 'binance'|'bybit'|'okx'
    fetched_at: str  # volle ISO-Zeit (nicht nur Datum - Lookback ist in Stunden)
    open_interest: float | None = None
    open_interest_usd: float | None = None  # nur OKX liefert das direkt
    funding_rate: float | None = None
    long_account_pct: float | None = None


@dataclass
class HebelTrigger:
    """Ein Eintrag pro Hebel-Screening-Tick (agent/krypto/hebel_screening.py,
    alle 15 Min) - analog MarktscanCandidate ein Lifecycle-Datensatz mit
    status, aber EIN Eintrag PRO LAUF (nicht upsert-gemergt), da jeder
    Screening-Tick eine eigene Bewertung ist. `richtung` ist hier die vom
    Screening implizierte Richtung, keine KI-Entscheidung."""
    symbol: str
    richtung: str  # 'LONG'|'SHORT'
    screened_at: str
    screening_run_id: str
    id: int | None = None
    trigger_zweig: str | None = None  # 'trendfolge'|'kontra'|None
    score_gesamt: float | None = None
    score_details_json: str | None = None
    oi_change_pct_lookback: float | None = None
    kursaenderung_pct_lookback: float | None = None
    funding_rate_aktuell: float | None = None
    long_konten_anteil_prozent: float | None = None
    ist_kandidat: bool = False
    # Lifecycle: 'neu'|'an_llm_uebergeben'|'llm_generiert'|'budget_erschoepft_uebersprungen'
    status: str = "neu"
    status_geaendert_am: str | None = None


@dataclass
class HebelPosition:
    """Rekonstruierter Bitpanda-Margin-Positions-Lebenszyklus (importer/
    bitpanda_margin_positions.py, 2026-07-14, siehe docs/hebel_positionsformel.md).
    Bitpanda kennzeichnet Liquidationen nicht separat (identisches Tag wie
    normaler Close) - `status='wahrscheinlich_liquidiert'` ist ein statistischer
    Befund (Gebuehren-Anomalie), keine von Bitpanda bestaetigte Tatsache.
    Die Zeile MIT status='offen' ist selbst der Akkumulator-Zustand zwischen
    inkrementellen Syncs (kein separates Compute-Objekt wie bei AvgCostResult).
    liquidationspreis_geschaetzt_eur ist bewusst EUR (nicht USD wie sonst im
    Hebel-System ueblich) - Bitpanda-Margin-Trades sind EUR-denominiert
    (trade_fiat_id=1), eine Umrechnung waere hier eine zusaetzliche, ungenutzte
    Fehlerquelle ohne Mehrwert."""
    symbol: str
    richtung: str  # 'LONG' - Bitpanda fuehrt aktuell kein Short aus
    status: str  # 'offen'|'geschlossen'|'liquidiert' (seit P11b 16.10.2026 ausdruecklich aus /v1/operations); bis dahin 'wahrscheinlich_liquidiert' (Archiv)
    eroeffnet_am: str
    letzte_transaktion_unix_timestamp: int
    id: int | None = None
    geschlossen_am: str | None = None
    hebel_effektiv: float | None = None
    positionswert_eur: float | None = None
    kreditbetrag_eur: float | None = None
    eigenkapital_eur: float | None = None
    # Aggregierte gekaufte Menge (Summe trade_amount_cryptocoin ueber alle Open-
    # Tranchen) - ermoeglicht einen effektiven Einstandspreis (positionswert_eur /
    # positionsmenge) fuer die Liquidationspreis-Neuberechnung offener Positionen.
    positionsmenge: float | None = None
    liquidationspreis_geschaetzt_eur: float | None = None
    liquidationspreis_berechnet_am: str | None = None
    quelle_tags_json: str | None = None


@dataclass
class HebelSignal:
    """Ergebnis der Hebel-Analyst-Pipeline (agent/krypto/hebel_pipeline.py,
    2026-07-14, Phase 4, siehe docs/hebel_positionsformel.md). Append-only wie
    Signal - jeder Lauf fuegt eine neue Zeile ein, nie ein Upsert. Bewusst eine
    EIGENE Tabelle statt Wiederverwendung von `signals` (andere Spalten:
    richtung, 7-Aktionen-Vokabular statt 5, hebel_vorschlag/hebel_final,
    trigger_*, kein position_size/tranchen)."""
    symbol: str
    created_at: str
    richtung: str  # LONG|SHORT
    action: str  # 7-Aktionen-Vokabular, siehe hebel_analyst.REQUIRED_HEBEL_ACTIONS
    gate_passed: bool
    gate_reason: str | None
    risk_veto: bool
    facts_json: str
    id: int | None = None
    pipeline_version: str = "1"
    hebel_vorschlag: float | None = None
    hebel_final: float | None = None
    hebel_korrektur_hinweis: str | None = None
    trade_thesis_typ: str | None = None
    hebel_trigger_id: int | None = None
    trigger_zweig: str | None = None
    trigger_score: float | None = None
    confidence_pct: float | None = None
    short_reasoning: str | None = None
    long_reasoning_technisch: str | None = None
    long_reasoning_fundamental: str | None = None
    long_reasoning_makro: str | None = None
    entry_usd_von: float | None = None
    entry_usd_bis: float | None = None
    entry_eur_von: float | None = None
    entry_eur_bis: float | None = None
    stop_loss_usd_von: float | None = None
    stop_loss_usd_bis: float | None = None
    stop_loss_eur_von: float | None = None
    stop_loss_eur_bis: float | None = None
    take_profit_usd_von: float | None = None
    take_profit_usd_bis: float | None = None
    take_profit_eur_von: float | None = None
    take_profit_eur_bis: float | None = None
    # Mindestziel-Kurs/Zeitschaetzung (2026-07-27), mirror Signal.mindestziel_usd/
    # mindestziel_zeitraum_tage_geschaetzt (models.py) - richtungsabhaengig
    # (LONG/SHORT) ueber die ist_short-Faelle in mindestziel_preis(). Steht
    # SOFORT bei Signal-Erstellung fest, siehe dortiger Docstring.
    mindestziel_usd: float | None = None
    # Nachtrag (2026-07-27, gleicher Tag, Nutzer-Fund am NEAR-Signal-Review) -
    # siehe Signal.mindestziel_eur-Docstring, identische Luecke hier.
    mindestziel_eur: float | None = None
    mindestziel_zeitraum_tage_geschaetzt: float | None = None
    halte_kriterium_bucket: str | None = None
    halte_kriterium_ziel_preis_usd: float | None = None
    halte_kriterium_ziel_preis_eur: float | None = None
    halte_kriterium_ziel_datum: str | None = None
    halte_kriterium_bedingung_text: str | None = None
    halte_kriterium_reasoning: str | None = None
    top_grund_1_kategorie: str | None = None
    top_grund_1_text: str | None = None
    top_grund_2_kategorie: str | None = None
    top_grund_2_text: str | None = None
    top_grund_3_kategorie: str | None = None
    top_grund_3_text: str | None = None
    top_grund_4_kategorie: str | None = None
    top_grund_4_text: str | None = None
    top_grund_5_kategorie: str | None = None
    top_grund_5_text: str | None = None
    key_risks_text: str | None = None
    regime: str | None = None
    regime_source: str | None = None
    forecast_bull_text: str | None = None
    forecast_bull_prob_pct: float | None = None
    forecast_base_text: str | None = None
    forecast_base_prob_pct: float | None = None
    forecast_bear_text: str | None = None
    forecast_bear_prob_pct: float | None = None
    liquidationspreis_geschaetzt_usd: float | None = None
    eigenkapitalbedarf_usd: float | None = None
    # Nachtrag 2026-07-23 (Nutzer-Fund am Signal-Detail-Panel): Entry/Stop-Loss/
    # Take-Profit werden bereits zusaetzlich in EUR angezeigt, Liquidationspreis/
    # Eigenkapitalbedarf bisher NUR in USD - erzwingt eine stille Kopfrechnung,
    # um z.B. zu pruefen ob die Liquidation unter dem (EUR-)Stop-Loss liegt.
    # Analog zu HebelPosition.liquidationspreis_geschaetzt_eur (dort bewusst
    # EUR, da Bitpanda-Margin-Trades EUR-denominiert sind) - hier zusaetzlich
    # zum USD-Wert, nicht als Ersatz (agent/krypto/hebel_risk_gate.py::
    # post_check_hebel() berechnet beide aus demselben deterministischen Wert).
    liquidationspreis_geschaetzt_eur: float | None = None
    eigenkapitalbedarf_eur: float | None = None
    # Eigenkapital-Richtwert (2026-07-29, Nutzer-Vorgabe nach R-5.10-Analyse-
    # Session, siehe project_r510_konfidenz_veto_analyse_29_07.md): die RM-1-
    # Risikoformel zielt auf ein FESTES Verlustrisiko (1% Portfolio), nicht auf
    # ein gedeckeltes Eigenkapital - bei engem Stop-Loss/niedrigem Hebel kann
    # das einen Eigenkapitalbedarf weit ueber der Nutzer-Praxis (100-300,
    # max. 500 EUR normal) verlangen. `eigenkapital_deckel_hinweis` ist NUR
    # gefuellt, wenn `eigenkapitalbedarf_eur` deswegen aktiv nach unten
    # skaliert wurde (Transparenz statt stiller Kuerzung, gleiches Prinzip
    # wie `hebel_korrektur_hinweis` oben) - bewusst als WEICHER Richtwert
    # (config `risiko.hebel.eigenkapital_richtwert_eur`), kein Veto.
    eigenkapital_deckel_hinweis: str | None = None
    # Nachtrag 2026-07-17 (echter LINK-Fall): bei action == HEBEL_SENKEN der
    # konkrete, deterministisch berechnete EUR-Betrag, der ins Eigenkapital
    # der Position nachgeschossen werden muesste, um den empfohlenen
    # hebel_final tatsaechlich zu erreichen - macht die Empfehlung erst
    # praktisch umsetzbar (vorher nur "Hebel senken" ohne konkrete Zahl).
    hebel_senkung_eigenkapital_nachschuss_eur: float | None = None
    ausfuehrbarkeit_hinweis: str | None = None
    risk_veto_reason: str | None = None
    # Selbst gewaehltes HALTEN (2026-07-31, Nutzer-Fund: 49/51 Hebel-Signale an
    # einem Tag reines HALTEN, keine Daten um zu pruefen ob das richtig war) -
    # True NUR wenn die LLM-Aktion bereits VOR jeder Gate-/Veto-/Kontrathese-
    # Uebersetzung "HALTEN" war UND am Ende immer noch "HALTEN" ist UND kein
    # risk_veto gesetzt wurde (siehe hebel_risk_gate.py::post_check_hebel()
    # Berechnung ganz am Funktionsende). Schliesst sowohl Gate-Veto-HALTEN
    # (risk_veto=True) als auch Kontrathese-uebersetztes HALTEN (urspruengliche
    # Aktion war NICHT schon HALTEN) korrekt aus - bewusst als eigenes, bei der
    # Generierung berechnetes Flag statt nachtraeglicher Ableitung aus
    # action/risk_veto, um genau diese beiden Sonderfaelle nicht zu vermischen.
    ist_reines_llm_halten: bool = False
    # Rohe LLM-Aktion VOR jedem Veto (2026-07-31, Nachtrag - Kontraprüfung
    # nach dem obigen Feature, echter Fund): post_check_hebel()'s
    # `if not pre_result.hebel_erlaubt:`-Zweig (AZ-7/krise_extrem-Deckel)
    # ist UNBEDINGT - feuert unabhaengig davon, was das LLM urspruenglich
    # entschied. War die Aktion schon vorher HALTEN (selbst gewaehlt, jetzt
    # dank Regel 28 mit hypothetischen Zonen), landete dieser Fall bisher
    # trotzdem im Veto-Schatten-Topf (`_hat_hebel_veto_schatten_these()`
    # prueft nur `risk_veto=True AND action=="HALTEN" AND Zonen gesetzt`) -
    # obwohl das LLM nie einen Trade vorschlug. Dieses Feld macht die
    # Unterscheidung moeglich: `_hat_hebel_veto_schatten_these()` verlangt
    # jetzt zusaetzlich `original_action != "HALTEN"`.
    original_action: str | None = None
    groq_raw_response: str | None = None
    llm_model: str | None = None
    # Gegenargument-Pflichtfeld (2026-07-18, siehe Signal.gegenargument-Docstring,
    # analoge Regel in hebel_analyst.py::SYSTEM_PROMPT).
    gegenargument: str | None = None
    # Hebel-Backward-Tracking (2026-07-15, agent/krypto/hebel_backward_tracking.py) -
    # nur fuer ERÖFFNEN/NACHKAUFEN gefuellt, mirror Signal.outcome_* (models.py:204-212).
    # Zusaetzlicher Status "liquidation_wahrscheinlich" gegenueber Spot (siehe dort).
    outcome_status: str | None = None
    outcome_geprueft_am: str | None = None
    outcome_entschieden_am: str | None = None
    outcome_realisiertes_crv: float | None = None
    outcome_datenquelle: str | None = None
    # Unabhaengiges Mindestziel / MFE-Tracking (2026-07-27), mirror Signal.
    # outcome_max_realisiertes_crv - hier richtungsabhaengig (LONG/SHORT).
    outcome_max_realisiertes_crv: float | None = None
    outcome_mindestziel_erreicht_am: str | None = None
    # Veto-Schatten-Tracking (2026-07-28), mirror Signal.veto_outcome_* - hier
    # aber KEINE Zonen-Richtungs-Ableitung noetig, da `signal.richtung` (LONG/
    # SHORT) den Veto unveraendert uebersteht (nur action/risk_veto/
    # risk_veto_reason werden ueberschrieben, siehe hebel_risk_gate.py::
    # post_check_hebel()). Diskriminator: `risk_veto == True and action ==
    # "HALTEN"` UND entry/stop_loss/take_profit gesetzt.
    veto_outcome_status: str | None = None
    veto_outcome_geprueft_am: str | None = None
    veto_outcome_entschieden_am: str | None = None
    veto_outcome_realisiertes_crv: float | None = None
    veto_outcome_max_realisiertes_crv: float | None = None
    veto_outcome_mindestziel_erreicht_am: str | None = None
    # Selbst-gewaehltes-HALTEN-Schatten-Tracking (2026-07-31), eigenstaendige
    # Kopie von veto_outcome_* mit neuem Praefix statt Wiederverwendung
    # derselben Spalten (Option-B-Konvention dieses Projekts, siehe
    # database/db.py Veto-Schatten-Migrationskommentar) - Diskriminator ist
    # `ist_reines_llm_halten == True` UND entry/stop_loss/take_profit gesetzt,
    # siehe agent/krypto/hebel_backward_tracking.py::_hat_hebel_selbst_halten_
    # these(). Bewusst KEIN eigenes _datenquelle-Feld (gleiche Begruendung wie
    # beim Veto-Schatten-Pendant - nie tatsaechlich befuellt).
    selbst_halten_outcome_status: str | None = None
    selbst_halten_outcome_geprueft_am: str | None = None
    selbst_halten_outcome_entschieden_am: str | None = None
    selbst_halten_outcome_realisiertes_crv: float | None = None
    selbst_halten_outcome_max_realisiertes_crv: float | None = None
    selbst_halten_outcome_mindestziel_erreicht_am: str | None = None
    # Risikofaktoren-Liste (2026-07-19, siehe Signal.risikofaktoren_json-
    # Docstring) - deterministisch aus agent/krypto/hebel_risk_gate.py::
    # compute_risikofaktoren_hebel() berechnet.
    risikofaktoren_json: str | None = None
    # Kontrathese-Uebersetzung (2026-07-24, echter NEAR/HYPE-Fund: LLM durfte
    # laut SYSTEM_PROMPT Regel 2 fuer eine offene Position frei eine Gegen-
    # richtung vorschlagen ("ERÖFFNEN SHORT" trotz offener LONG-Position) -
    # auf Bitpanda nie als echte Gegenposition ausfuehrbar, deshalb deter-
    # ministisch in hebel_risk_gate.py::post_check_hebel() in eine Aktion auf
    # die BESTEHENDE Position uebersetzt (SCHLIESSEN/TEILVERKAUF/HALTEN).
    # Beide Felder rein informativ/auditierbar - `action`/`richtung` selbst
    # tragen bereits das uebersetzte Ergebnis, diese zwei Felder machen nur
    # sichtbar/dauerhaft nachvollziehbar, DASS und WOHIN uebersetzt wurde,
    # statt die urspruengliche LLM-Ausgabe stillschweigend zu ueberschreiben.
    kontrathese_zu_position: bool = False
    kontrathese_llm_richtung: str | None = None
    # Signal-Fazit (2026-07-25, siehe Signal.fazit_folgen-Docstring fuer die
    # volle Herleitung, Regel 21 in hebel_analyst.py::SYSTEM_PROMPT).
    fazit_folgen: str | None = None  # 'ja'|'nein'|'mit_vorbehalt'
    fazit_kurzfazit: str | None = None
    fazit_konsistenz_hinweis: str | None = None
    # ATR-relativ_prozent bei Signal-Erstellung (2026-07-31, Vorbereitung fuer
    # den spaeteren TP-ATR-Backtest der Regel-6-Erweiterung, siehe hebel_
    # analyst.py SYSTEM_PROMPT Regel 6 + project_enge_stop_loss_backtest_und_
    # massnahmen.md Nachtrag 31.07.) - persistiert den Fakt-Wert, der dem LLM
    # tatsaechlich vorlag (`technische_analyse.atr.relativ_prozent`), damit
    # eine kuenftige Nachmessung NICHT wie beim ersten Bucket-Vergleich
    # retroaktiv aus frisch abgerufenen CoinGecko-OHLC-Daten rekonstruiert
    # werden muss (naeherungsweise, abhaengig von Datums-Zuordnung) - direkte,
    # exakte Messgroesse statt Approximation. Nur Hebel (Regel 6 existiert
    # nur dort, kein Spot-Pendant).
    atr_relativ_prozent_bei_signal: float | None = None
    # Angefragte Richtung (2026-07-31, echter VIRTUAL-Fund: Cooldown-Umgehung
    # durch Nur-Long-Deckel) - `richtung` oben ist die vom LLM frei gewaehlte
    # Antwort (siehe kontrathese_llm_richtung-Docstring, gleiches Prinzip: das
    # LLM darf abweichen). Wenn das LLM ueber viele Zyklen konsistent in die
    # Gegenrichtung des angefragten Kandidaten antwortet UND der Nur-Long-
    # Deckel (hebel_risk_gate.py::post_check_hebel(), "Nur-Long-Deckel"-Zweig)
    # greift, bleibt `richtung` bewusst unveraendert (siehe Docstring dort +
    # hebel_backward_tracking.py::check_hebel_signal_veto_shadow_outcome() -
    # Veto-Schatten-Tracking braucht die wahre Zonen-Richtung) - dadurch
    # findet _filter_hebel_cooldown()/get_latest_hebel_signal_per_symbol_and_
    # richtung() nie mehr einen Treffer fuer die eigentlich angefragte
    # Richtung, und der 3,5h-Cooldown greift nie (jeden 15-Min-Zyklus erneut
    # angefragt). Dieses Feld haelt separat die vom Screening/der offenen
    # Position tatsaechlich angefragte Richtung fest (HebelTrigger.richtung
    # zum Zeitpunkt des LLM-Calls, siehe hebel_pipeline.py) - ausschliesslich
    # fuer den Cooldown-Filter (get_latest_hebel_signal_per_symbol_and_
    # angefragte_richtung()), NICHT fuer Ueberholt-Erkennung/GUI/regime.py
    # (die brauchen weiterhin die LLM-eigene `richtung`).
    angefragte_richtung: str | None = None
    # Z.ai-Gegenpruefung (2026-07-26, siehe agent/krypto/gegenpruefung.py) -
    # unabhaengige Konsistenzpruefung (passt die eigene Begruendung zu den
    # harten Fakten?) durch ein separates, kleines LLM. Rein beobachtend
    # (Phase 1, siehe Modul-Docstring dort) - KEIN Gate, keine Auswirkung auf
    # action/richtung/confidence_pct. None, wenn zai_client nicht konfiguriert
    # oder der Call fehlgeschlagen ist (P-8).
    zai_gegenpruefung_urteil: str | None = None  # 'konsistent'|'widerspruch'
    zai_gegenpruefung_kurzbegruendung: str | None = None
    # Unabhaengiger Richtungs-Abgleich (2026-07-26, gleicher Tag, siehe
    # agent/krypto/gegenpruefung.py::leite_eigene_richtung()-Docstring) -
    # GETRENNTER Z.ai-Call ohne Kenntnis der Primaer-Richtung (Echo-/Anker-
    # Vermeidung). zai_uebereinstimmung wird deterministisch in Python
    # verglichen (nicht vom Modell selbst geurteilt).
    zai_eigene_richtung: str | None = None  # 'LONG'|'SHORT'|'NEUTRAL'
    zai_uebereinstimmung: str | None = None  # 'ja'|'nein'
    zai_richtung_kurzbegruendung: str | None = None
    # ⚠️ E1 (18.08.2026): kam der Trade ueberhaupt zustande?
    #
    # 1 = die Einstiegszone wurde beruehrt, 0 = nicht, None = nicht ermittelt.
    # Die Spalte lag seit E1 auf `signals` UND `hebel_signals`, stand aber in
    # KEINER der beiden Klassen - sie war damit nur beschreibbar, nicht
    # lesbar. Am 22.08. hat genau das die App am Notebook nicht mehr starten
    # lassen: `_row_to_hebel_signal()` gab die Zeile ungefiltert in den
    # Konstruktor, und eine unbekannte Spalte ist dort ein TypeError.
    einstieg_erreicht: int | None = None


@dataclass
class MakroHistorieMonat:
    """Historischer Makro-Konstellationsvergleich (2026-07-18, Nutzer-Idee, siehe
    Memory project_historischer_makro_konstellationsvergleich_idee.md). EIN Datenpunkt
    pro Kalendermonat (Monats-Granularitaet bewusst statt taeglich - fuer einen
    Jahrzehnte-Vergleich reicht das, reduziert Datenvolumen/Rauschen erheblich).
    Alle Felder nullable (P-10) - nicht jede Quelle deckt jeden Monat ab (DXY-Proxy
    z.B. erst ab 2006, siehe agent/krypto/makro_analog.py-Modul-Docstring), fehlende
    Werte werden in der Aehnlichkeitsberechnung als fehlende Dimension behandelt,
    NICHT als 0 (gleiches Prinzip wie risk_gate.py::_portfolio_values_usd())."""
    monat: str  # 'YYYY-MM'
    dxy_proxy: float | None = None
    fed_funds_rate: float | None = None
    rendite_10y: float | None = None
    cpi_yoy_prozent: float | None = None
    oel_wti: float | None = None
    spx_close: float | None = None
    spx_trend_deviation_std: float | None = None
    btc_close: float | None = None


@dataclass
class MakroAnalogErgebnis:
    """Gecachtes Ergebnis des historischen Makro-Konstellationsvergleichs - EIN
    Row pro Berechnungstag (taeglicher Scheduler-Job, siehe scheduler/background.py::
    makro_analog_job()), nicht pro Signal neu berechnet (teure Regression + Scan ueber
    Jahrzehnte). `ergebnis_json` enthaelt die aktuelle Konstellation, die Top-N
    historischen Analoge samt bekanntem Fortgang (SPX/BTC Forward-Rendite 6/12 Monate)
    und einen Ehrlichkeits-Hinweis zur Stichprobengroesse/Methodik - siehe
    agent/krypto/makro_analog.py::summarize_analogs_for_facts()."""
    berechnet_am: str
    ergebnis_json: str


@dataclass
class These:
    """Kategorie-Schwerpunkt-These (2026-07-19, Release 2 der Kategorie-
    Taxonomie - siehe Basisinfos/Kategorie_Basisinformationen_Release2.md
    fuer die volle Konzeption). Bewusst NICHT in config.yaml - das sind sich
    aendernde, app-verwaltete Daten (Status-Uebergaenge, KI-Vorschlaege),
    keine statische Konfiguration wie die Watchlist. Bezieht sich auf
    `hauptgruppe`/`unterkategorie`-IDs aus Basisinfos/kategorien.yaml, nicht
    auf Krypto (die Taxonomie deckt bewusst kein Krypto ab, siehe
    kategorien.yaml-Kopfkommentar) - eine These kann sich deshalb nie auf
    ein Krypto-Asset auswirken.

    `richtung`: 'uebergewichten'|'neutral'|'meiden' fuer normale
    Hauptgruppen, bei hauptgruppe='absicherung' stattdessen 'aktiv'/
    'inaktiv' (Versicherungs-Logik statt Richtungswette, siehe Konzept-
    Dokument Abschnitt 8, Punkt 3 - eine Richtungswette ergibt bei einem
    Hedge-Instrument keinen Sinn).

    `pruef_mechanismus`: einer von config.PRUEF_MECHANISMUS_PRO_HAUPTGRUPPE
    (m2_liquiditaet/cot_positionierung/zinskurve/dollar_index/kein_check/
    baerenmarkt_overlay) - bestimmt, welcher objektive Datencheck fuer
    these_abgleich() anwendbar ist, None wenn fuer die Hauptgruppe kein
    automatischer Check existiert.

    `review_am`: Wiedervorlage-Datum, der GUI-Vorschlag dafuer leitet sich
    vom Zeithorizont des pruef_mechanismus ab (siehe config.py) - reine
    Vorbelegung, der Nutzer kann frei ueberschreiben."""
    hauptgruppe: str
    richtung: str
    begruendung: str
    gesetzt_am: str
    id: int | None = None
    unterkategorie: str | None = None
    staerke: int | None = None  # 1-5, wirkt sich in Stufe 1 NUR auf Sortierung/Hervorhebung aus
    pruef_mechanismus: str | None = None
    review_am: str | None = None
    status: str = "aktiv"  # 'aktiv'|'erledigt'|'verworfen'
    quelle: str = "manuell"  # 'manuell'|'ki_vorschlag'


@dataclass
class TheseAenderungsvorschlag:
    """Interner Persistenz-Tracker fuer #333 (KI-Vorschlaege-Job) - deckt ZWEI
    Faelle ab (siehe Basisinfos/Kategorie_Basisinformationen_Release2.md
    Abschnitt 15/#333-Statustabelle):

    - **Fall A** (`these_id IS NULL`, `hauptgruppe`/`unterkategorie` gesetzt):
      keine aktive These fuer diese Kategorie - bei Erreichen der
      Persistenzschwelle wird DIREKT eine neue `These` angelegt
      (`quelle='ki_vorschlag'`, `status='aktiv'`), dieser Tracker-Eintrag geht
      automatisch auf 'uebernommen' (kein separater Nutzer-Klick noetig - die
      neue These ist sofort ueber die bestehende ThesenView bearbeitbar).
    - **Fall B** (`these_id` gesetzt): eine aktive These existiert bereits,
      wird aber vom Mechanismus widersprochen - bei Erreichen der
      Persistenzschwelle wird der Eintrag auf 'offen' gehoben (fuer den
      Nutzer sichtbar, wartet auf Uebernehmen/Ablehnen ueber die GUI). Die
      bestehende These bleibt bis dahin unveraendert - autoritative Nutzer-
      Entscheidung, kein stilles Ueberschreiben.

    Beide Faelle nutzen dieselbe Persistenz-Logik: ein einzelner verrauschter
    Ausschlag darf keine Wirkung entfalten, der Mechanismus muss ueber die
    mechanismus-spezifische Persistenzdauer hinweg durchgaengig dieselbe
    Richtung zeigen (gleiches Prinzip wie die Kontrathese-Zeitfenster-
    Bestaetigung bei Hebel-Positionen).

    `status`:
    - 'beobachtung': Serie laeuft, Persistenzschwelle noch nicht erreicht -
      fuer den Nutzer NICHT sichtbar, reiner interner Zwischenstand (gilt
      fuer Fall A UND Fall B gleichermassen).
    - 'offen': NUR Fall B - Persistenzschwelle erreicht, sichtbar
      (Schwerpunkte-Tab), wartet auf Uebernehmen/Ablehnen.
    - 'uebernommen': Fall A automatisch bei Promotion; Fall B wenn der
      Nutzer die vorgeschlagene Richtung uebernommen hat (These per
      update_these() geaendert).
    - 'abgelehnt': NUR Fall B - Nutzer hat abgelehnt, Cooldown/Reversal-Regel
      (Abschnitt 15) verhindert sofortiges erneutes Vorschlagen.

    `beobachtung_seit`: Zeitpunkt, seit dem die aktuelle Serie durchgaengig
    laeuft - bricht sie ab (Mechanismus dreht wieder oder wird neutral), wird
    der Entwurf verworfen (kein Datensatz-Ueberleben, ein neuer Entwurf
    startet bei erneutem Signal neu bei `beobachtung_seit` = jetzt)."""
    mechanismus_typ: str
    vorgeschlagene_richtung: str
    begruendung: str
    beobachtung_seit: str
    id: int | None = None
    these_id: int | None = None  # Fall B; None = Fall A (siehe hauptgruppe/unterkategorie)
    hauptgruppe: str | None = None  # nur Fall A
    unterkategorie: str | None = None  # nur Fall A
    datenstand: str | None = None
    erkannt_am: str | None = None
    status: str = "beobachtung"
    entschieden_am: str | None = None


@dataclass
class KategorieSyntheseErgebnis:
    """Gecachtes Ergebnis des taeglichen #333-Schicht-2-LLM-Synthese-Calls
    (2026-07-25, siehe agent\\kategorie_synthese.py) - EIN Row pro Tag, gleiches
    Cache-Prinzip wie MakroAnalogErgebnis (teurer Call, nicht pro Signal neu
    berechnet). `kategorie_ergebnisse_json` ist eine Liste je Kategorie mit
    `hauptgruppe`/`unterkategorie`/`phase_charakter` ('sanfter_uebergang'|
    'schneller_wechsel'|'stabil')/`prioritaet_rang` (nur unter den heute
    Fall-A-reifen Kandidaten vergeben, sonst None)/`kurzbegruendung` - siehe
    agent\\kategorie_synthese.py::_validate_kategorie_synthese() fuer das volle
    Schema. Wird von kategorie_vorschlaege.py (Gleichzeitigkeits-Moderation +
    Schnell-Pfad) UND agent\\aktien\\screener.py (Score-Bonus) gelesen - beide
    degradieren graziös (P-8) auf das Vor-Schicht-2-Verhalten, wenn fuer den
    aktuellen Tag noch kein/ein veraltetes Ergebnis vorliegt."""
    erstellt_am: str
    kategorie_ergebnisse_json: str
    llm_model: str
    id: int | None = None

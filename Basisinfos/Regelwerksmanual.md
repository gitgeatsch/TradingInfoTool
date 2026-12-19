<!-- STAND: 2026-09-06 · VOR dem Messstandard vom 2026-09-09 -->

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

> ⚠️⚠️ **DIESES DOKUMENT SAH DEN UMBAU NICHT.** Zuletzt geaendert
> **2026-09-06**; der Messstandard gilt ab **2026-09-09**.
>
> Seine Messwerte sind unter **anderen Regeln** entstanden:
> anderer Nullpunkt (Maximum ueber fuenf Ziehungen statt
> 90. Perzentil ueber 40), andere Trennschaerfe (gegen null statt
> gegen den Nullpunkt), kuerzere Leiter (bis 0,10 statt 0,40).
>
> **Kein Sperrvermerk** — ein altes Ergebnis kann richtig sein. Es
> heisst: vor einem Widerruf **reproduzieren** (R-R11), und nicht
> als aktuellen Stand zitieren. Was gilt, steht in
> `REGISTER_Befunde.md`.
>
> ⚠️⚠️ **25 Messwerte** in diesem Dokument — hier ist die
> Verwechslungsgefahr am groessten.

---

# TradingInfoTool — Regelwerksmanual (für den Nutzer)

**Zweck dieses Dokuments:** Der Agent folgt einem festen, nummerierten Regelwerk (nicht
freiem Ermessen). Dieses Manual erklärt jede aktive Regel in normaler Sprache, mit dem
aktuell eingestellten Wert und der Begründung dahinter. Es ist die gemeinsame Grundlage
für künftige Entscheidungen: wenn die KI aufgrund vergangener Signal-Ergebnisse eine
Regel-Anpassung vorschlägt (z. B. "RM-1 von 2% auf 1,5% senken, weil..."), kannst du
mit diesem Dokument nachvollziehen, was sich dadurch tatsächlich ändert — und bewusst
zustimmen oder ablehnen, statt blind zu vertrauen.

**Wie du dieses Dokument liest:**
- **Status "AKTIV"** = die Regel wird im Code tatsächlich durchgesetzt (nicht nur als
  Idee dokumentiert).
- **Status "OFFEN"** = die Regel ist geplant/entschieden, aber noch nicht im Code
  umgesetzt — gilt aktuell also NICHT.
- **Status "DEAKTIVIERT"** = bewusst ausgeschaltet (z. B. Hebel-Handel).
- Werte in **Fettschrift** sind die aktuell in `Basisinfos/config.yaml` eingestellten
  Zahlen — genau diese Zahlen wären Ziel einer künftigen KI-gestützten Anpassung.
- Technische Quelle: `Basisinfos/Spezifikation.md` (vollständige, entwicklerorientierte
  Fassung inkl. Entscheidungshistorie). Dieses Manual ist die destillierte,
  entscheidungsorientierte Kurzform davon.

---

## 1. Die vier Grundsätze (Z-1 bis Z-4)

Diese vier stehen über allen anderen Regeln — jede andere Regel muss sich daran messen.

| ID | Grundsatz | Bedeutung |
|----|-----------|-----------|
| Z-1 | Kapitalerhalt vor Gewinn | Im Zweifel gewinnt immer "Verlust vermeiden" gegen "mehr Gewinn machen". |
| Z-2 | Mindest-Chance-Risiko-Verhältnis | Jedes KAUFEN-Signal braucht ein Verhältnis von **mindestens 2,0** — der mögliche Gewinn bis zum Take-Profit muss mindestens doppelt so groß sein wie der mögliche Verlust bis zum Stop-Loss. Konservativ gerechnet (schlechtester Fall der Kurszone). **AKTIV**, hart erzwungen — ein Vorschlag, der das nicht schafft, wird automatisch auf HALTEN korrigiert. |
| Z-3 | Drawdown-Notbremse | Bei zu großem Gesamt-Portfolio-Verlust Kapitalschutz-Modus (S-5) erwägen *(S-5 nicht gebaut, siehe §10 und E-271)*. **UMGESETZT 2026-08-04** — Schwelle `ziele.max_drawdown_prozent` (15 %), tägliche Prüfung 6:30 durch `portfolio_wert_job()`. Gerechnet auf einer **mengenkonstanten** Wertreihe: 15 % meint Marktbewegung, Zu-/Verkäufe sind herausgerechnet. Wirkt als dringender Alert (E-Mail), nicht als Automatik — es gibt keine Handels-API. **Seit E-210 (30.11.2026) Mail nur bei neuer Information** (erste Überschreitung, neues Tief, erneute Überschreitung nach Erholung, Ende beim neuen Höchststand); täglich auf Statusseite und im Log. RG-6 unberührt (nichts abgeschaltet). |
| Z-4 | Nachvollziehbarkeit | Jede Empfehlung braucht Begründung + Datenbasis + Konfidenz-Angabe. **AKTIV** (Top-5-Gründe, Kurszonen, Halte-Kriterium). |

---

## 2. Risikomanagement — wie viel wird pro Trade riskiert (RM-1 bis RM-11)

| ID | Regel | Aktueller Wert | Status |
|----|-------|----------------|--------|
| RM-1 | Risiko pro Trade — wie viel des Portfolios darf bis zum Stop-Loss maximal verloren gehen | **2 %** | AKTIV, seit 2026-07-10 hart durchgesetzt: schlägt die KI eine größere Position vor, wird sie automatisch auf diesen Wert gekürzt. **Nachtrag 04.08. (#606, entschieden):** RM-1 bleibt die harte **Obergrenze**, bekommt aber eine **empfohlene Größe** danebengestellt — fractional Kelly (quarter) auf das CRV. Beide Zahlen werden gerechnet, gespeichert und gemeinsam angezeigt ("Empfohlen nach CRV: X — RM-1 erlaubt bis Y"). Grundlage: gemessen am 04.08., gepaart +0,055 R je Signal, mit Konfidenz-Kopplung +0,073 R. **Kelly kann RM-1 nie überschreiten.** **KEIN Volatilitäts-Divisor** — Volatilität steckt über RM-5 bereits in RM-1, eine zweite Division war in der Messung signifikant SCHÄDLICH (siehe Regler-Matrix, RM-5 → RM-1) |
| RM-2 | Max. Allokation pro Einzelwert | **25 %** (taktische Assets) / **35 %** (Kernwerte BTC/ETH) | AKTIV, siehe RM-1 (gleicher Clamp-Mechanismus) |
| RM-3 | Max. Allokation pro Assetklasse | Krypto **100 %**, Aktien/ETF/Rohstoffe je **0 %** | **Stand 2026-07-18 veraltet:** Konfigurationswert selbst unveraendert, aber Aktien/Rohstoffe/Hedge/Themen-ETFs sind seit derselben Runde (Multi-Asset-Batch + Themen-ETF-Pipeline) aktiv im Einsatz - der Cross-Klassen-Deckel selbst wird weiterhin NICHT durchgesetzt (jede Pipeline rechnet nur gegen ihre eigene Assetklassen-Teilmenge, siehe RM-2), das ist die eigentliche offene Luecke, nicht die Frage "im Einsatz oder nicht" |
| RM-4 | Cash-Reserve-Minimum | **Größerer Wert aus 10 %** des Portfolios **oder 2000 €** Festbetrag | AKTIV, seit heute (2026-07-10) Hybrid-Formel — Unterschreitung blockiert weitere Käufe |
| RM-5 | Pflicht-Stop-Loss | jede Position braucht einen | AKTIV, unantastbar (kein Override erlaubt) |
| RM-6 | Trailing-Stop | erlaubt | Als Option vorhanden, keine automatische Durchsetzung |
| RM-7 | Drawdown-Notbremse | `ziele.max_drawdown_prozent` | **UMGESETZT 2026-08-04**, siehe Z-3 (eine Regel, zwei Kennungen) |
| RM-8/RM-9 | Risiko-Score je Asset (aus Volatilität, Liquidität, BTC-Korrelation, Projektreife) → höheres Risiko = kleinere erlaubte Position | — | **OFFEN**, noch nicht gebaut |
| RM-10/RM-11 | Hebel: Long **und** Short (Short nur beratend, Bitpanda kann es noch nicht ausführen), max. **10x** (2026-07-14 kalibriert), eigenes Risiko-pro-Trade von **1 %** (statt 2 % bei Spot), Liquidationspreis als Schätzung ausgewiesen | Formel/Regelwerk + komplette Umsetzung (Screening/Risiko-Formeln/Positions-Rekonstruktion/KI-Empfehlung/Budget-Allocator/UI-Tab) fertig | **AKTIV, automatisch im 15-Min-Takt + im "Hebel"-Tab sichtbar** — volles Design in Kap. 14, `docs/hebel_positionsformel.md` |

**Unantastbar (RG-6):** Weder Nutzer noch KI dürfen RM-1, RM-5 oder Z-3 per Override
abschalten — das sind die harten Leitplanken, die auch eine künftige KI-gestützte
Anpassung nicht in Frage stellen darf, ohne dass du das bewusst und explizit änderst.

**RM-4 zählt jetzt auch echtes Fiat-Geld (2026-07-10).** Bis dahin kannte die App nur
Stablecoin-Bestände (EURCV) als "Cash" — echtes EUR-Guthaben auf der Börse (z. B.
Bitpanda) war ihr komplett unbekannt, weder als Reserve noch im Portfolio-Gesamtwert.
Jetzt gibt es dafür ein manuelles Eingabefeld im Portfolio-Tab ("Fiat-Guthaben auf
Börse"), das du gelegentlich aktuell hältst — kein Börsen-API-Zugriff nötig (P-7 bleibt
gewahrt). **Korrektur (2026-07-10):** Bitpanda führt auch Aktien/ETF/Rohstoffe im
selben Account — der Live-Abgleich deckt seitdem alle Assetklassen ab, nicht nur
Krypto (siehe unten). Zusätzlich wurde die Formel von reinem Prozentsatz auf
**Hybrid** umgestellt:
erforderlich ist das *Größere* aus 10 % des Portfolios und einem festen Mindestbetrag
(aktuell 2000 €, `cash_reserve_min_fixed_eur` in `config.yaml`) — reiner Prozentsatz
hätte bei kleinen Portfolios einen zu dünnen Puffer erlaubt, ein reiner Festbetrag hätte
bei wachsendem Portfolio nicht mitskaliert.

**Nachtrag (2026-07-17): beide RM-4-Werte bestätigt, nicht mehr `[OFFEN]`.** Nach
Rücksprache bleiben 10 %/2.000 € unverändert — bewährte Hausnummer als
Liquiditätspuffer/Overtrading-Bremse, in der Praxis bereits durch einen bewussten
zusätzlichen Cash-Puffer über dem Minimum bestätigt. **Revisit-Bedingung:** sollten
diese Werte in der Praxis einmal ein echtes Problem verursachen (zu eng oder zu
locker), erneut aufgreifen — siehe Memory
`project_portfolio_vollstaendigkeit_cash_staking.md`. Wichtig: RM-4 bleibt bewusst
getrennt vom AZ-4-Cash-Reserve-Ziel (Kap. 4) — RM-4 ist der harte Sicherheits-Floor,
das AZ-4-Ziel eine strategische Zielgröße für eine geplante Nachkaufkampagne.

**Optionaler Live-Abgleich mit Bitpanda (2026-07-10, ERGÄNZT + KORRIGIERT).** Wer
bereits einen Bitpanda-API-Key besitzt (`BITPANDA_API_KEY` in `.env`), kann über
"Datei → Bestände von Bitpanda abgleichen" **alle** Bestände (Krypto **und**
Aktien/ETF/Rohstoffe, da Bitpanda diese im selben Account führt) UND das EUR-Fiat-
Guthaben automatisch von der Börse abrufen (rein lesend — laut Bitpanda-Doku besteht
über API-Keys grundsätzlich keine Order-/Auszahlungsfähigkeit, unabhängig vom
gewählten Scope). Das manuelle Eingabefeld und der bestehende Excel-Import/Export
bleiben **vollständig als Backup** erhalten (bewusst hybrid, da Bitpanda öfter
Ausfälle hat). **Seit 2026-07-16 läuft derselbe Abgleich zusätzlich automatisch
alle 30 Minuten im Hintergrund** (Staking-Verifikation macht das sicher, siehe
Kap. 6) — der manuelle Klick bleibt für sofortige Abgleiche und als seltener
Fallback bestehen. Nach jedem Sync wird automatisch auch `Assets_export.xlsx` aktualisiert (beide Tabs), ohne die
handgepflegte Original-`Assets.xlsx` anzutasten. Erkennt der Abgleich, dass sich ein
Bestand passend zu einem noch offenen Signal geändert hat, wird das als Vorschlag
angezeigt (nie automatisch bestätigt).

**Wichtige Einschränkung, live entdeckt (2026-07-10): gestakte Bestände sind über
diese API nicht sichtbar.** Drei Endpunkte live geprüft (`/wallets`, `/asset-wallets`,
`/wallets/transactions`) — keiner liefert einen Staking-Wert; gestakte Anteile
erscheinen fälschlich als 0 oder reduziert. **Deshalb gilt seit demselben Tag:
Zuwächse werden weiterhin automatisch übernommen, Rückgänge NIE automatisch** —
sie erscheinen als eigener Bestätigungsdialog, den du explizit pro Symbol bestätigen
musst. So bleibt der Sync auch bei dieser API-Lücke sicher, ohne echte Bestände
versehentlich zu überschreiben.

**Gestakte Bestände fließen seit 2026-07-11 auch in RM-1/RM-2/RM-4 selbst ein**
(nicht nur in die Anzeige) — mit einer konservativen Ausnahme für ETH, dessen
Un-/Restaking bisher nicht instant war. Volle Details in Kap. 14.

**RM-1/RM-2-Obergrenze jetzt konfidenz-skaliert statt flach (2026-07-16).**
Nutzer-Beobachtung: die vorgeschlagene Positionsgröße lag empirisch fast immer
nahe der vollen RM-1/RM-2-Obergrenze, unabhängig von der tatsächlichen
Konfidenz der Empfehlung — wirkte willkürlich. Grund: die Obergrenze war ein
reiner Deckel (nie ein Zielwert), es gab aber keine Vorgabe, INNERHALB der
Obergrenze kleiner zu bleiben. Fix nach gängiger Trading-Praxis
(konviktionsgewichtete Positionsgröße/Bruchteils-Kelly-Logik): die Obergrenze
selbst skaliert jetzt linear mit `confidence_pct` zwischen einem Sockel-Anteil
(Konfidenz genau an der Regime-Mindestschwelle R-5.10, `config.yaml
risiko.konfidenz_positionsgroesse_sockel_anteil`, aktuell **50 %**) und der
vollen Obergrenze (Konfidenz 100 %). Eine Empfehlung genau an der
Mindestschwelle ist der am wenigsten überzeugende noch zulässige Fall und
bekommt entsprechend nur die Hälfte der Obergrenze; erst bei sehr hoher
Konfidenz wird die volle Obergrenze ausgeschöpft. Gilt für **Krypto UND
Aktien** (teilen sich `agent/krypto/risk_gate.py::post_check()`) — Hebel ist
NICHT betroffen, dort berechnet `hebel_risk_gate.py` die Positionsgröße
ohnehin vollständig deterministisch aus Risikobetrag/Stop-Distanz, die KI
schlägt dort nie selbst eine Positionsgröße vor. Zusätzlich bekam der
Analyst-Prompt (`agent/krypto/analyst.py` + `agent/aktien/analyst.py`) einen
Hinweis, die Obergrenze nicht als automatischen Zielwert zu behandeln — das
serverseitige Klemmen bleibt aber die verbindliche, deterministische Grenze,
unabhängig davon, was die KI selbst vorschlägt.

---

## 3. Regime-Steuerung — wie sich die Regeln je nach Marktlage anpassen (RG-1 bis RG-11)

> ⚠️ **Stand 17.12.2026 — Zielregelwerk für Lage und Regelwahl (F, E-283 bis E-287):** siehe §13 „Stand 17.12.2026 — Lage und Regelwahl“. Die Tabelle unten beschreibt den **Altbestand**; im neuen Regelwerk wählt die langsame Lage (Regime) **keine** Regel und setzt **keinen** Deckel — sie ist Information + Bewertung. Entschieden in P2, gebaut in P3; am laufenden Betrieb ist nichts geändert.

Grundidee: Die *Struktur* der Bewertung bleibt gleich, aber vier Stellschrauben ändern
sich automatisch je nach Marktphase (**Krise-extrem → Bär → Seitwärts → Bulle →
Euphorie-extrem**):

| Regime | Small-Cap-Budget | Gewicht Technik | Gewicht Fundamental | Gewicht Momentum | Gewicht Makro | Mindest-Konfidenz |
|--------|-------------------|-----------------|----------------------|--------------------|-----------------|---------------------|
| Krise-extrem | 0 % | 0,15 | 0,45 | 0,15 | 0,25 | **85 %** |
| Bär | 4 % | 0,24 | 0,40 | 0,16 | 0,20 | **75 %** |
| Seitwärts | 8 % | 0,34 | 0,34 | 0,17 | 0,15 | **65 %** |
| Bulle | 12 % | 0,43 | 0,25 | 0,17 | 0,15 | **60 %** |
| Euphorie-extrem | 15 % | 0,38 | 0,15 | 0,22 | 0,25 | **60 %** (+ verschärfte Gewinnsicherung) |

Alle Werte sind laut Spezifikation **vorläufig** — genau das macht sie zu einem
naheliegenden ersten Ziel für datenbasierte Anpassungsvorschläge (z. B. "Mindest-
Konfidenz im Bär war mit 75% zu konservativ/zu locker, weil...").

**Override-Reihenfolge (RG-9), von stark nach schwach:** harte Limits (RM-1/RM-5/Z-3) >
manueller Override (aber nur "offensiver" mit deiner Bestätigung) > KI-Override
(defensiver werden darf die KI jederzeit autonom, offensiver nur mit Nachweis) >
regelbasierte Basis. Kurz: **vorsichtiger werden geht immer sofort, mutiger werden
braucht immer eine Bremse** (RG-5) — dieselbe Asymmetrie sollte auch für künftige
KI-Regelvorschläge gelten.

---

## 4. Antizyklische Kauf-Disziplin (AZ-1 bis AZ-8)

Der eigentliche Mehrwert des Agenten: er soll den typischen Fehler von Privatanlegern
vermeiden (im Absturz verkaufen, im Tief nicht kaufen).

| ID | Regel | Kurz |
|----|-------|------|
| AZ-1 | Flush vs. Zusammenbruch unterscheiden | schneller, nachrichtenloser Kurssturz (Flush) ist meist eine Kaufgelegenheit — ein Zusammenbruch mit echten schlechten Nachrichten nicht |
| AZ-2 | Bestätigungs-Gate | vor dem Kauf erst Stabilisierung abwarten ("die Bestätigung kaufen, nicht das fallende Messer") |
| AZ-3 | Abgestuft | kleine Sondierungs-Tranche nur bei BTC/ETH vor voller Bestätigung, größere Positionen erst danach |
| AZ-4 | Gestaffelt, nie all-in | in Tranchen kaufen, damit ein tieferer Absturz zur Chance statt zum Ruin wird |
| AZ-5 | Fundamental-Gate | nur nachkaufen, wenn die Substanz des Assets intakt ist |
| AZ-6 | Ausstieg bei gescheiterter These | läuft der Kauf zu lange gegen die Erwartung, wird das Nachkaufen gestoppt statt stur weitergemacht |
| AZ-7 | Hebel nur nach Bestätigung | im Extrem-Krise-Regime komplett aus |
| AZ-8 | Ehrliche Grenzen | strukturell vs. zyklisch lässt sich in Echtzeit nicht sicher unterscheiden — Schutz kommt aus den anderen AZ-Regeln, nicht aus Vorhersage |

**Aktueller Umsetzungsstand:** nur eine vereinfachte Heuristik (Funding-Rate-Extremwert
+ Kurs-Rückgangsgeschwindigkeit + Open-Interest/Long-Short-Ratio als Kontext-Hinweis an
die KI) — nicht die volle AZ-1-Klassifikation, da eine unabhängige Nachrichtenquelle
fehlt. Liefert Kontext, trifft aber keinen eigenen Veto-Entscheid.

**AZ-4 seit 2026-07-12 strukturiert umsetzbar (gestaffelte Kauf-/Verkaufszonen).**
Bisher war "gestaffelt kaufen" nur eine lose Absicht ohne Schema-Unterstützung — Groq
konnte höchstens EINE Kauf-/Verkaufszone (`entry`) vorschlagen. Jetzt kann Groq
zusätzlich das optionale Feld `tranchen` füllen: 2-5 Preiszonen mit Prozentanteil der
Gesamtposition (Summe 100 %), aufsteigend von der nächsten/höchsten zur tiefsten Zone,
optional mit einer Trigger-Bedingung als Freitext (z. B. "Bodenbestätigung laut
Regime-/Risiko-Modell"). Gilt symmetrisch für Käufe UND Verkäufe.

**Voraussetzungen, alle drei müssen gleichzeitig erfüllt sein:**
1. Regime ist `baer`, `krise_extrem` **oder** `seitwaerts` (bewusst weiter gefasst als
   nur die Extremfälle — Akkumulation beginnt oft schon vor der offiziellen
   Bär-Bestätigung; Bulle/Euphorie-extrem sind ausgeschlossen, weil tiefere
   Tranchen-Zonen dort meist unausgefüllt bleiben und Kapital unnötig binden).
2. Asset ist BTC oder ETH (aktuell keine anderen Assets vorgesehen).
3. Ein per-Asset-Schalter im Watchlist-Tab ("Tranchen-Vorschläge umschalten
   (BTC/ETH)") steht auf "An" — Default: an für BTC/ETH.

**Bewusst reine Zusatz-Information, kein neues Veto und keine echte Order-Anbindung:**
- Die eine `position_size` bleibt die geklemmte Gesamtgröße (RM-1/RM-2 unverändert) —
  jede Tranche ist nur ein Prozentanteil davon, kein eigener Absolutbetrag von Groq.
- Ein fehlerhafter Tranchen-Vorschlag (Summe ≠ 100 %, kaputte Zone) wird verworfen,
  löst aber **keinen** Validierungsfehler des Gesamtsignals aus.
- **Keine Order-Ausführung oder -Verfolgung möglich** — live geprüft (2026-07-12):
  weder `/fiatwallets`, `/wallets`, `/wallets/transactions` noch `/trades` zeigen
  offene Orders der persönlichen Bitpanda-API. Ein Order-Ausführungs-API existiert nur
  als separates B2B-Partnerprodukt, für Privatkunden nicht zugänglich. Wer eine
  Tranche tatsächlich umsetzen will, muss sie selbst als echte Bitpanda-Order anlegen
  (Fusion empfohlen — sperrt den Betrag korrekt in `/fiatwallets`, siehe Kap. 14).
- Die Z-2-CRV-Prüfung (Mindest-Chance-Risiko-Verhältnis) rechnet bei aktiven Tranchen
  weiterhin über die `entry`-Gesamtspanne — wird dadurch zu einem **geblendeten
  Gesamtwert** über alle Tranchen, keine scharfe Einzeltrade-Kennzahl mehr.
- Kein Ausführungs-Tracking je einzelner Tranche (die bestehende
  Umsetzungs-Rückmeldung/Backward-Tracking bleibt signal-weit) — ohnehin nicht
  sinnvoll umsetzbar ohne Order-API.

### AZ-4 Baustein 2: Boden-Zielzone für BTC/ETH (2026-07-12)

Zweite Bausteinstufe der Bärenmarkt-Akkumulations-Roadmap (Baustein 1 =
AZ-4-Tranchen oben, Baustein 3 = Cash-Reserve-Ziel, noch offen). Liefert eine
**Wahrscheinlichkeits-Zone** (kein hartes Kursziel), wo ein Zyklus-Tief für BTC
bzw. ETH realistisch liegen könnte — als zusätzlicher Kontext für den Nutzer UND
als Groq-Fakt (fließt in die Begründung/den Tranchen-Vorschlag ein, ohne selbst
ein Veto oder eine Regel durchzusetzen).

**Methodik:** eine einfache Log-Log-lineare Regression über die gesamte
verfügbare Preishistorie (dasselbe bestehende Modell wie beim BTC-Zyklus-Risiko,
Kap. 5) liefert eine Trendlinie. Das historische Abweichungs-Band vergangener
echter Zyklus-Tiefs (live nachgerechnet, 2026-07-12, ohne Lookahead) wird auf die
aktuelle Trendlinie projiziert:
- **BTC** (Datenquelle: blockchain.com, seit 2009): −1,16 / −0,78 / −1,26
  Standardabweichungen an den Tiefs vom 2015-01-14 / 2018-12-15 / 2022-11-21.
- **ETH** (Datenquelle: yfinance `ETH-USD`, seit 2017-11 — kein BTC-Äquivalent
  verfügbar: CoinGecko-Free-Tier auf 365 Tage limitiert, Kraken nur ~720 Tage):
  −2,04 / −0,41 Standardabweichungen an den Tiefs vom 2018-12-15 / 2022-11-21.
  **Nur 2 Vergleichspunkte, weit gestreut — deutlich unsichere Datengrundlage.**
  Jede Anzeige/jeder Groq-Fakt zur ETH-Zone trägt deshalb einen sichtbaren
  Niedrig-Konfidenz-Hinweis.
- 2020-03-13 (COVID-Crash) bewusst aus beiden Bändern ausgeschlossen — ein
  Liquiditätsschock, kein echtes mehrjähriges Zyklus-Tief.

**Zwei Korrektur-Komponenten** (config.yaml `boden_zielzone:`, beide bewusst
transparent getrennt statt zu einem Faktor verschmolzen):
1. **Reifegrad-Dämpfer** (`reifegrad_daempfer_staerke`, Start 0,15): zieht beide
   Bandkanten Richtung Trendlinie — mit wachsender Marktkapitalisierung werden
   Korrekturen historisch tendenziell milder, ein starres Band aus früheren,
   kleineren Zyklen wäre sonst zu tief angesetzt.
2. **Aktien-Bärenmarkt-Overlay** (Nutzer-Punkt: gemeinsamer Liquiditätsentzug
   kann BTC/ETH zusätzlich tiefer drücken): sind S&P 500 **oder** Nasdaq
   (`equities_baermarkt_verknuepfung: entweder`, feste Nutzer-Entscheidung) mehr
   als `equities_baermarkt_schwelle_prozent` (Start 20 %) vom
   `equities_baermarkt_lookback_jahre`-Hoch (Start 5 Jahre) entfernt, wird die
   untere Bandkante um `equities_overlay_shift_std` (Start 0,2) zusätzlich
   vertieft. Wirkt dem Reifegrad-Dämpfer entgegen, bewusst getrennt sichtbar.

**Live-Beispiel (2026-07-12, echte Daten):** BTC-Zone 63.029–83.601 $, ETH-Zone
986–2.729 $ (mit Niedrig-Konfidenz-Hinweis), Aktien-Bärenmarkt aktuell nicht
aktiv (S&P −0,5 %, Nasdaq −3,0 % vom Hoch — beide unter der 20-%-Schwelle).

**Persistenz:** täglicher Snapshot in `macro_snapshot` (dieselbe Tabelle wie
BTC-Dominanz/Fear&Greed/FRED — day-keyed, signal-unabhängig), damit die
Verschiebung der Zone über Zeit nachvollziehbar bleibt. ETH- und
Aktien-Index-Daten werden dabei **höchstens 1×/Tag** live abgerufen
(Tages-Cache) — jeder manuelle "Signal berechnen"-Klick und jeder der beiden
täglichen Marktscan-Läufe würde sonst zusätzliche Netzwerk-Calls auslösen. Die
eigentliche Zonen-Berechnung läuft trotzdem bei jedem Aufruf frisch (reine
Arithmetik, kein Netzwerk), damit eine config.yaml-Änderung sofort greift. BTC
selbst bleibt wie das bestehende Zyklus-Risiko **immer** frisch berechnet (kein
Cache nötig, kein zusätzlicher Netzwerk-Call gegenüber vorher).

**Bewusst reine Zusatz-Information**, wie die AZ-4-Tranchen oben: kein neues
Veto, keine Positionsgrößen-Beeinflussung, kein Automatismus. Bei einem
Fetch-Fehlschlag (ETH-Historie oder Aktien-Indizes nicht erreichbar) degradiert
nur der jeweilige Fakt auf `None`/nicht angezeigt (P-10) — die restliche
Signal-Pipeline läuft unbeeinträchtigt weiter.

### AZ-4 Baustein 3: Cash-Reserve-Ziel für BTC/ETH (2026-07-12)

Letzter Baustein der Bärenmarkt-Akkumulations-Roadmap. Ursprüngliche
Nutzer-Sorge: "zu geringe Reserve verhindert u. U. Nachkäufe". Antwort bisher
nur eine grobe Schätzung ("verdoppeln") — jetzt ein konkreter **Zielwert**
(kein neues hartes Veto, RM-4 bleibt der bestehende Minimum-Floor), wie viel
Cash-Reserve für die geplante Nachkauf-Kampagne über BTC/ETH sinnvoll wäre.

**Methodik, referenziert zwei verbreitete Praktiken aus dem
Risikomanagement** (bewusst als Konvention eingeordnet, nicht als
Marktgesetz):
- **"Buying in Thirds":** 3 Runden als Basis — balanciert zwischen
  All-in-Risiko (1 Kauf) und Überkomplexität (5+ kleine Käufe).
- **Value Averaging** (Michael Edleson, 1988): bei größerem Rücksetzer wird
  bewusst überproportional mehr Kapital eingesetzt, nicht gleichmäßig
  verteilt. Umgesetzt als **20 % / 30 % / 50 %**-Gewichtung über die drei
  Runden (Nutzer-Entscheidung 2026-07-12, `config.yaml
  cash_reserve_ziel.rundengewichte`).

**Rechnerische Präzisierung** (notwendig — sonst kürzt sich die Gewichtung
rechnerisch weg): naiver Gesamtbedarf je Asset = 3 × heutige
RM-1-Risiko-Obergrenze (jede Runde unabhängig wie ein normaler Trade heute
bemessen), **hart gedeckelt durch die RM-2-Allokationsgrenze** (strukturelles
Limit, das nie überschritten werden kann — RM-1 allein würde sonst beliebig
oft "neu bemessen" und die Allokationsgrenze ignorieren). Die 20/30/50-Gewichte
verteilen erst diesen bereits gedeckelten Gesamtbetrag auf die drei Runden.
Cash-Reserve-Ziel (gesamt) = RM-4-Minimum + BTC-Ziel + ETH-Ziel.

⚠️ **Nachtrag 19.12.2026:** Das ist die alte Kette. Im Zielregelwerk gilt für BTC/ETH/SOL der Stufenkauf mit eigener Cashreserve in drei gleichen
Teilen (E-318, E-319), siehe §13 „Stand 19.12.2026 — Spot Kern“.

**Live-Beispiel (2026-07-12, echte Daten):** BTC-Ziel 4.014 $ (RM-2-Headroom
deckelte den naiven Bedarf von 3×6.137=18.411 $ auf 4.014 $ — das
RM-2-Allokationslimit war der bindende Faktor), ETH-Ziel 5.678 $, RM-4-Minimum
2.282 $ → Gesamt-Ziel 11.975 $.

**Grenzfälle, ehrlich behandelt (P-10):** ist die RM-2-Allokation für ein
Asset bereits ausgeschöpft, wird dessen Ziel-Anteil `0` (kein Spielraum mehr,
statt eines irreführenden positiven Werts). Ist RM-1 nicht berechenbar (kein
Stop-Loss ableitbar, z. B. fehlende ATR-Daten), wird der Wert `None` statt
geraten — degradiert nur diesen einen Fakt, blockiert nicht die Pipeline.

**Bewusst KEIN UI-Feld für die Rundengewichte** — Konsistenz mit allen
anderen Risikoparametern (RM-1/RM-2/RM-4/Regime-Gewichte), die ausschließlich
in `config.yaml` leben; ein UI-Editor wäre Mehraufwand für einen selten
geänderten Wert. Nur berechnet, wenn das aktuell bewertete Asset selbst
BTC/ETH ist (kein Mehraufwand für Alt-Coin-Signale) UND das Regime
`baer`/`krise_extrem`/`seitwaerts` ist — bewusst OHNE den per-Asset-AZ-4-
Toggle (Cash-Reserve-Ziel ist ein portfolioweiter Informationswert, keine
Tranchen-Einstellung). Signal-gebunden gespeichert (`signals`-Tabelle, wie
`tranchen_json`), nicht macro_snapshot-artig wie die Boden-Zielzone.

**Damit ist die komplette 3-Bausteine-Roadmap (Tranchen-Struktur →
Boden-Zielzone → Cash-Reserve-Ziel) abgeschlossen.**

---

## 5. Entscheidungs-Reihenfolge bei jedem Signal (R-5.0 bis R-5.11)

So läuft jede einzelne Bewertung ab, in genau dieser Reihenfolge:

1. **R-5.0 Datenqualitäts-Gate** — sind Preis/Historie aktuell genug? Wenn nein: Abbruch, "HALTEN — Datenlage unsicher".
2. **R-5.1 Marktregime bestimmen** — Bulle/Bär/Seitwärts über BTC-Trend, BTC-Dominanz, Fear & Greed.
3. **R-5.2 Makro-Kontext** — Zinsen, globale Liquidität, Zyklus-Risiko.
4. **R-5.3 Technische Analyse** — Trend, Indikatoren, Fibonacci, Support/Resistance.
5. **R-5.4 Sentiment** — niedrig gewichtet, aktuell noch nicht angebunden.
6. **R-5.5 Risikoprüfung als Veto-Stufe** — scheitert hier etwas (RM-1/2/4/5, Bitpanda-Listung), gibt es keinen Kauf, egal wie gut alles andere aussieht.
7. **R-5.6 Signal + Konfidenz** — vollständige, strukturierte Empfehlung.
8. **R-5.7 Haltedauer-Empfehlung** mit Zielpreis/-datum/Bedingung.
9. **R-5.8 Forecast als Szenario** (Bull/Base/Bear mit Wahrscheinlichkeiten statt einer einzelnen Zahl).
10. **R-5.9 Steuerliche Optimierung** — Tauschen statt Verkaufen wird bevorzugt, wo steuerlich gleichwertig (Krypto-zu-Krypto ist in Österreich bis zur Auszahlung in Fiat steuerneutral).
11. **R-5.10 Regime-Profil anwenden** — die Tabelle aus Abschnitt 3 fließt hier ein.
12. **R-5.11 Antizyklische Disziplin** — siehe Abschnitt 4.

**Wichtig:** Schritt 6 (Risikoprüfung) ist eine echte Veto-Stufe — sie kann jeden noch
so überzeugenden Kauf-Vorschlag stoppen. Das ist bewusst so gebaut, damit die KI (die
bei Schritt 7 die eigentliche Formulierung übernimmt) niemals das letzte Wort über
Risiko-Grenzen hat.

---

## 6. Datenabfragen — was wann wie automatisch vs. manuell passiert

Zwei getrennte Wege: ein **Hintergrund-Scheduler** (läuft automatisch, solange die
App offen ist) und **manuelle GUI-Aktionen** (nur bei Klick). Beide schreiben in
dieselbe Datenbank — der Unterschied ist nur, ob du selbst klicken musst.

### Automatisch (Scheduler, `scheduler/background.py::build_scheduler()`)

| Job | Takt | Was | Quelle |
|-----|------|-----|--------|
| `refresh_prices` | alle 15 Min | Live-Preise für alle Krypto-Assets | CoinGecko |
| `refresh_securities_prices` | alle 15 Min | Live-Preise für Aktien/ETF/Rohstoffe | yfinance ⚠️ Bedingungen verbieten automatisierten Abruf (R-R15, G22) |
| `refresh_history` | alle 24 Std. | Tages-Historie (für Indikatoren wie EMA-200) | CoinGecko ⚠️ § 6.2 Speichern nur als Caching (R-R15, G22) |
| `refresh_ohlc` | alle 24 Std. | Echtes OHLC (für ATR/Swing-Highs-Lows) | Kraken |
| `marktscan` | 2× täglich, fix 04:00 + 16:00 Uhr | Kompletter Marktscan-Lauf (Stufe A-D, Kap. 13) — rein deterministisch, **kein** Groq-Aufruf mehr direkt in diesem Job (seit Phase 5, siehe unten) | CoinGecko + Kraken |
| `hebel_screening` (+ Budget-Allocator huckepack) | alle 15 Min | Hebel-Screening (Kap. 7) UND die zentrale Tagesbudget-Verteilung über drei Verbraucher: Hebel-Kandidaten (Tier 1), Marktscan-Kaufkandidaten-Begründung (Tier 2), Spot-Rotation für die am längsten überfälligen Krypto-Assets (Tier 3 — ersetzt seit 2026-07-14/Phase 5 den ehemaligen eigenen `signal_batch`-05:00-Cron) | Binance/Bybit/OKX/Kraken (Screening) + Groq→Mistral→Cerebras→Gemini (je Tier budget-limitiert, Cerebras nur bis 2026-08-16 siehe Kap. 14 Nachtrag) |
| `backward_tracking` | 1× täglich, fix 06:00 Uhr | Prüft vergangene KAUFEN/NACHKAUFEN-Signale gegen die Kurshistorie — Take-Profit oder Stop-Loss erreicht? | keine (nur bereits vorhandene DB-Daten) |
| `bitpanda_holdings` | alle 30 Min (nur mit gesetztem `BITPANDA_API_KEY`) | **Seit 2026-07-16 der komplette Bestandsabgleich** (Krypto + Aktien/ETF/Rohstoffe + EUR-Cash) — ursprünglich (2026-07-11) nur der EUR-Fiat-Cash-Anteil, siehe Nachtrag unten | Bitpanda (Wallets + Transaktionshistorie) |

**Der Marktscan-Job nutzt Groq nur, wenn du das explizit erlaubst:** Standardmäßig
(`config.yaml marktscan.groq_automatisch_kaufkandidaten: false`) generiert der
automatische Lauf nur die deterministischen Kennzahlen (Stufe A-C), aber keine
KI-Begründungstexte — die holst du dir manuell im Marktscan-Tab. Setzt du das Flag
auf `true`, ruft der Scheduler Groq automatisch für jeden neu erkannten
"Kaufkandidat" auf (Stufe D), um zusätzlich eine kurze Begründung zu erzeugen.

**15-Minuten-Takt bewusst gewählt** (nicht kürzer): CoinGecko Free-Tier hat ein
Monats-Kontingent — ein 5-Minuten-Takt hätte zusammen mit dem täglichen
Historie-Refresh das Limit überschritten (siehe Spezifikation Kap. 16).

**Backward-Tracking (2026-07-10, ERGÄNZT — Selbstverifikations-Vision Schritt 2).**
Jeden Morgen um 6 Uhr prüft die App automatisch, ob vergangene KAUFEN/NACHKAUFEN-
Signale ihre Take-Profit- oder Stop-Loss-Zone erreicht haben — anhand bereits
vorhandener Kursdaten, kein zusätzlicher Netzwerk-Aufruf. Das Ergebnis siehst du
über den neuen Button "Signal-Historie" im Signale-Tab. Das ist die Datengrundlage
für Schritt 3 der Vision (KI-gestützte Regel-Anpassungsvorschläge) — ohne
gespeicherte Ist-Ergebnisse kann später nichts verglichen werden.

**Automatischer Fiat-Cash-Sync (2026-07-11, ERGÄNZT).** Ausgelöst durch die Frage
"was ist ein sinnvoller Cash-Betrag für Agent/Regelwerk" — Ergebnis: RM-4 bekam
über `/fiatwallets` schon immer den korrekten, um offene Fusion-Order-Sperren
bereinigten Betrag, das eigentliche Problem war nur die **Aktualität**: der Wert
zog erst bei manuellem "Bestände von Bitpanda abgleichen"-Klick nach. Seit heute
läuft dafür ein eigener, schlanker Job alle 30 Minuten (nur EUR-Fiat-Cash, NICHT
die vollen Bestände — die haben einen interaktiven Rückgangs-Bestätigungsdialog,
der aus einem Hintergrund-Thread nicht sauber aufrufbar ist). Läuft sofort nach
dem App-Start ein erstes Mal, danach im 30-Minuten-Takt. Ohne `BITPANDA_API_KEY`
bleibt der Job wie gehabt deaktiviert (P-8) — dann gilt weiterhin nur der manuelle
Sync bzw. die Eingabe im Portfolio-Tab.

**Batch-Signal-Berechnung (2026-07-13, NEU).** Ausgelöst durch die Beobachtung,
dass der Signale-Tab fast überall "-" zeigte — Signal-Berechnung ist bewusst
manuell (jeder Lauf kostet einen echten Groq-Aufruf), aber bei 54 Watchlist-
Assets (35 aktiv + 19 watchlist-Status) unpraktisch, wenn niemand 54× einzeln
klicken kann, gerade im 24/7-Betrieb ohne Handy-App.

**Gemessen statt geschätzt:** Groq Free-Tier erlaubt zwar 1.000 Requests/Tag,
aber nur **100.000 Tokens/Tag** — und eine echte Signal-Berechnung in dieser
App verbraucht ~5.600-6.000 Tokens (System-Prompt ~12.072 Zeichen/~3.450
Tokens, Fakten-JSON ~5.100-6.500 Zeichen, Antwort ~2.560 Zeichen — real gegen
den Code gemessen, nicht geschätzt). Das Token-Limit ist die bindende Grenze:
**reales Maximum ~15-18 Berechnungen/Tag**, nicht 1.000. Alle 54 Assets an
einem Tag ist damit unmöglich.

**Lösung: zweistufig wie Marktscan.** Eine günstige Auswahl (reine Staleness-
Sortierung — am längsten ohne echte Analyse zuerst, kein Groq-Aufruf) läuft
über alle Krypto-Assets (Aktien/ETF/Rohstoffe ausgeschlossen — die Pipeline
ist Krypto-only, siehe Spezifikation Kap. 11), die teure Groq-Analyse nur für
eine budget-begrenzte Teilmenge (`config.yaml signale_batch.taegliches_budget`,
Default 15). Stablecoins ebenfalls ausgeschlossen (A-1: bekommen strukturell
nie ein echtes Signal, würden sonst wegen "nie berechnet" dauerhaft ganz oben
stehen). Bewusst KEIN Gate auf die 7-Tage-Schwelle bei der Auswahl selbst —
das würde bei einer eingeschwungenen Rotation zeitweise Leerlauf und dann
einen Stau erzeugen, siehe `agent/krypto/signal_batch.py`-Docstring.

**Geteiltes Tagesbudget ohne eigene Zähltabelle:** sowohl der tägliche
Scheduler-Job als auch der manuelle "Fällige Signale jetzt berechnen"-Button
(Signale-Tab) als auch der bestehende Einzel-Klick-Button zählen automatisch
gegen dasselbe Budget, da alle drei in dieselbe `signals`-Tabelle schreiben
(`groq_raw_response IS NOT NULL AND created_at >= heute`). Lock-geschützt
(`signal_batch_lock`, wie bei `marktscan_lock`) gegen einen gleichzeitigen
Doppel-Lauf von Scheduler und manuellem Klick.

**E-Mail nur bei echtem Anlass:** anders als der Job-Ausfall-Cooldown gibt es
hier keinen Cooldown, sondern ein Inhalts-Gate — eine E-Mail geht nur raus,
wenn mindestens ein Ergebnis NICHT HALTEN ist (`config.yaml
signale_batch.benachrichtigung_email`). Ein reiner HALTEN-Batch (der
Normalfall) verschickt keine tägliche Spam-Mail.

**Wichtiger Korrektheits-Fund beim Bauen:** `signals.gate_passed=True` reicht
NICHT als "hat eine echte Groq-Analyse bekommen" — der
`AnalystResponseInvalid`-Fallback-Pfad (kaputtes/unvollständiges JSON nach
Retries) setzt `gate_passed=True`, aber `groq_raw_response` bleibt `None`.
Korrektes Kriterium: `groq_raw_response IS NOT NULL`.

**Nachtrag: echter Spot-Cooldown-Fix (2026-07-15, nach einem echten
3-Provider-Erschöpfungs-Vorfall am Notebook, Details in Memory
`project_llm_budget_ueberlast_2026-07-15`).** Die Verteilungsformel oben
(Tier 1/2/3) hatte für Hebel (Tier 1) und Marktscan (Tier 2) schon immer
einen echten Cooldown (`budget_allocator.cooldown_stunden`, 3,5 Std.) — Tier
3 (Spot-Rotation) dagegen **keinen**: `select_assets_due_for_signal()` hat
nur nach "am längsten nicht analysiert zuerst" sortiert, ohne jeden
Mindestabstand. Bei ~40 aktiven Krypto-Assets und einem 15-Minuten-Takt
bedeutete das: eine komplette Rotation dauerte nur ~40 Minuten statt eines
Tages — real bestätigt mit 234 Spot-Signalen an einem einzigen Tag für nur
40 distinkte Symbole. Fix: `select_assets_due_for_signal()` bekam einen
echten `cooldown_stunden`-Parameter (Default `SPOT_COOLDOWN_STUNDEN = 20`,
`config.yaml budget_allocator.spot_cooldown_stunden`) — ein Asset mit einer
echten Analyse innerhalb des Cooldown-Fensters wird jetzt ausgeschlossen,
bevor sortiert/gekappt wird. Gilt automatisch auch für den manuellen
"Fällige Signale jetzt berechnen"-Button (dieselbe Funktion), nicht nur für
den Budget-Allocator.

**Schalter "Nur Long" für Hebel — UMGEBAUT am 2026-08-05. Aktueller Stand
zuerst, Historie darunter.**

Der Schalter (`budget_allocator.hebel_richtung_modus`, Werte `nur_long` /
`beide`, Menü "Hebel" in der App) steuert seit dem 05.08. **ausschließlich
Anzeige und Versand**. Er greift an genau zwei Stellen:

| Ort | Wirkung |
|---|---|
| `scheduler/background.py::_ist_email_relevante_richtung()` | SHORT-Signale werden nicht per E-Mail versendet |
| `ui/hebel_view.py` (Umschalter "Richtung: handelbar / alle") | SHORT-Zeilen ausgeblendet, Standard folgt der Einstellung, offene Positionen immer sichtbar |

**Kein Verarbeitungsschritt hängt mehr daran.** SHORT-Kandidaten erreichen das
LLM, SHORT-Empfehlungen behalten `action=ERÖFFNEN` und ihre Richtung, laufen in
den regulären Outcome-Pfad und werden normal gemessen. Das LLM erfährt die
Beschränkung nicht (Regel 2 sagt das jetzt auch korrekt so).

*Warum umgebaut:* der frühere Aufbau griff an drei Stellen in die Verarbeitung
ein — zwei Vorfilter im Budget-Allocator und ein Veto im Risk-Gate, das
`action` nachträglich auf HALTEN drehte. Das verdarb die Messung: 313
SHORT-Vorschläge lagen als "HALTEN" in der Datenbank und vermischten bei der
Ursachensuche zum 31.07.-Bruch wiederholt unvergleichbare Populationen. Die
ursprüngliche Budget-Begründung (siehe Historie) trug nicht mehr: Groq und
Cerebras sind entfernt, Mistral erlaubt 300 Anfragen pro Minute, gemessener
Kopfraum 7- bis 16-fach. Und der Veto schützte keinen Ertrag — die
Richtungswahl des Modells ist eine Regime-Wette, keine Kante (steigender Markt
LONG−SHORT +1,744 R, fallender −0,133 R, Intervall schließt 0 ein).

*Warum das LLM die Beschränkung NICHT erfährt:* gemessen. Ein Arm mit ehrlichem
Ausführungshinweis ließ die ERÖFFNEN-Quote von 93 % auf 3 % einbrechen — das
Modell wechselt nicht zu LONG, es verstummt.

**Historie (2026-07-15 bis 2026-08-05, überholt).** Ursprünglich als reine
Budgetmaßnahme gebaut: von 14 Hebel-"ERÖFFNEN"-Empfehlungen waren damals 13
SHORT, und „jede SHORT-Analyse war faktisch verschwendetes LLM-Budget". Der
Filter saß **vor** dem Cooldown-Check und dem LLM-Aufruf, ausdrücklich als
Gegenentwurf zu einer „nachträglichen Anzeige-Filterung". Am 28.07. kam ein
zweiter Veto im Risk-Gate dazu, weil der Vorfilter nur `trigger.richtung`
prüfte, das Modell seine Richtung aber frei wählt (120 gemessene Fälle
Allocator fragt LONG, Modell liefert SHORT). Beide sind seit dem 05.08.
entfernt.

**Nachtrag: Zwei-Stufen-Cooldown für Spot-Rotation (2026-07-16, Nutzer-
Wunsch nach Gewichtungs-Analyse).** Der einheitliche Spot-Cooldown (siehe
oben, 20 Std.) behandelte gehaltene Kernpositionen (`typ: core`, RM-2) und
reine taktische Watchlist-Kandidaten ohne Position gleich — obwohl bei
gehaltenen Positionen echtes Geld an einer Neubewertung hängt. Neuer
`cooldown_stunden_kern`-Parameter (Default 10 Std., `config.yaml
budget_allocator.spot_cooldown_stunden_kern`) in
`select_assets_due_for_signal()`: ein Asset gilt als "Kern", wenn
`asset.typ == "core"` ODER es aktuell gehalten wird (Bestand + gestakte
Menge > 0, live per `db.get_all_holdings()` geprüft) — bekommt dann ~2×/Tag
statt ~1×/Tag eine Neubewertung. Reale Watchlist (2026-07-16): 13 core
(100 % davon gehalten) + 8 weitere gehaltene taktische Assets = 21
"Kern"-Symbole, 19 rein taktische Watchlist-Symbole ohne Position bleiben
bei 20 Std. Moderater Mehrverbrauch (~13-21 zusätzliche Calls/Tag), kein
Rückfall in die alte Burst-Problematik.

**Nachtrag: Vollständigkeits-Audit der Empfehlungs-E-Mails (2026-07-16,
Nutzer-Wunsch "prüfe ob alle relevanten Informationen enthalten sind").**
Bestätigter Fund: `_notify_spot_signal()`/`_notify_hebel_signal()`
(`scheduler/background.py`) enthielten Positionsgröße
(`position_size_usd/eur/note`) und AZ-4-Tranchen (`tranchen_json`,
Anteile je Kauf-Stufe) NICHT im E-Mail-Text — obwohl beides im Signale-Tab
schon immer vollständig angezeigt wurde. Ebenso fehlte bei Hebel-
Empfehlungen der `eigenkapitalbedarf_usd` (im Hebel-Tab längst sichtbar).
Beide E-Mails um die fehlenden Felder ergänzt (neue Hilfsfunktion
`_formatiere_positionsgroesse_und_tranchen()`, gleiche Rundung/Darstellung
wie im Signale-Tab). Der Bitpanda-Ausführbarkeits-Hinweis
(`ausfuehrbarkeit_hinweis`, siehe unten) war dagegen bereits vollständig in
der Hebel-E-Mail enthalten — keine Lücke dort.

**Nachtrag: automatische Status-Hochstufung watchlist → aktiv (2026-07-16,
Nutzer-Wunsch nach dem BRETT-Fund).** `config.yaml`s `status`-Feld
(aktiv/watchlist) wurde bisher NIE automatisch nachgezogen — ein Kauf über
Bitpanda ließ die Bestandsmenge korrekt synchronisieren, aber der Watchlist-
Status blieb auf "watchlist" stehen, bis jemand die Datei manuell editierte.
Neue Funktion `config.py::update_watchlist_status()` (identisches Backup+
Validierungs-Muster wie `add_watchlist_entry()` — reine Text-Ersetzung NUR
der betroffenen Zeile, Backup vorher, `yaml.safe_load()`-Validierung danach,
automatische Wiederherstellung bei Fehlschlag) wird jetzt vom
`importer/bitpanda_sync.py`-Zuwachs-Zweig aufgerufen, sobald ein Symbol mit
Status "watchlist" einen echten Bestands-Zuwachs bekommt — für Krypto UND
Non-Krypto gleichermaßen (derselbe Sync-Pfad). Bewusst NUR diese eine
Richtung automatisch (watchlist → aktiv) — die Rückrichtung bei
vollständigem Verkauf ist bewusst KEINE stille Automatik (siehe nächster
Nachtrag), ein Coin bleibt oft absichtlich weiter beobachtet. Isoliert per
try/except — ein Config-Schreibfehler blockiert nie den eigentlichen
Holdings-Sync. Verifiziert gegen eine Kopie der echten `config.yaml`
(BRETT watchlist→aktiv, No-Op bei bereits gesetztem Status, Nachbar-
Einträge unangetastet) — die echte Datei wurde dabei nicht berührt.

**Sicherheits-Nachprüfung (2026-07-16, Nutzer-Wunsch "prüfe ob die Änderung
keine negative Auswirkung hat").** Alle 4 Lesestellen von `.status` im
gesamten Code identifiziert — keine ist veto-/berechnungsrelevant (KI-
Kontext-Fakt, Remote-Status-Zähler, UI-Anzeigespalte). Dieselbe, bereits
etablierte Einschränkung wie bei `add_watchlist_entry()` gilt weiterhin:
die laufende App hält die Watchlist als einmaliges Snapshot beim Start
(`main.py`), eine Änderung wirkt daher erst nach einem Neustart vollständig
(Portfolio/Bestände selbst sind davon NICHT betroffen, die kommen immer
frisch aus der DB). Ein echter kleiner Fund dabei: die Sync-Erfolgsmeldung
erwähnte Status-Hochstufungen bisher gar nicht — ergänzt, inkl.
Neustart-Hinweis.

**Nachtrag: Status-Rückstufung beim Verkauf, Variante 1 umgesetzt
(2026-07-16, Nutzer-Entscheidung nach Rückfrage).** Der bestehende
`BitpandaDecreaseConfirmDialog` (Rückgangs-Bestätigung) bekommt bei einem
Rückgang auf exakt 0 eine zusätzliche, standardmäßig UNGEHAKTE Checkbox
"Watchlist-Status auch auf 'watchlist' zurücksetzen" — bewusst KEINE
automatische Rückstufung wie beim Kauf-Fall, sondern eine bewusste
Nutzer-Entscheidung im selben Moment, in dem der Verkauf ohnehin schon
bestätigt werden muss. Bestätigt der Nutzer sowohl den Rückgang als auch
diese Checkbox, ruft `_on_confirm()` `config.py::update_watchlist_status()`
mit `"watchlist"` auf — eigenes try/except, ein Fehlschlag verhindert nicht
die Bestands-Übernahme selbst. Verifiziert gegen Kopien von `config.yaml`
UND einer In-Memory-DB (beide Richtungen: Checkbox angehakt → Status
zurückgesetzt; nicht angehakt → Status bleibt).

**Wichtiger Nachtrag zur Wechselwirkung mit der Staking-Verifikation
(2026-07-16, noch am selben Tag):** seit der Staking-Verifikation (siehe
unten) läuft ein Rückgang meistens automatisch über `apply_decrease()`
INNERHALB von `sync_from_bitpanda()` — der `BitpandaDecreaseConfirmDialog`
(und damit auch die neue Status-Rückstufungs-Checkbox) erscheint jetzt nur
noch im SELTENEN Fallback-Fall (Transaktions-Abruf fehlgeschlagen). Für den
NORMALEN automatischen Rückgang-auf-0-Fall gibt es aktuell KEINE
Status-Rückstufung (bewusst nicht automatisiert, siehe oben) — ein
vollständig verkaufter Coin behält seinen `status: aktiv`, bis der seltene
Fallback-Dialog erscheint oder der Nutzer manuell editiert. Das ist ein
bekannter, noch nicht abschließend entschiedener Punkt: ob die
Rückstufung auch für den automatischen Pfad nachgezogen werden soll
(z. B. als zusätzliche, informative Meldung statt einer Checkbox), ist
noch offen.

**Nachtrag: Staking-Verifikation + vollautomatischer Bestandsabgleich
(2026-07-16, Nutzer-Frage "Kauf/Verkauf erfolgt nur durch den Nutzer selbst
- wo ist das Risiko?").** Zutreffender Einwand: WER eine Bestandsänderung
auslöst war nie das Risiko (immer der Nutzer, per Trade oder Limit-Order).
Das tatsächliche, rein technische Risiko: Bitpandas Live-Wallet-API kann
einen echten Verkauf nicht von einem Staking-Transfer unterscheiden (beide
erscheinen identisch als Rückgang, siehe `DecreaseCandidate`-Docstring).
Diese Ambiguität war aber bereits an anderer Stelle gelöst -
`importer/bitpanda_avg_cost.py::compute_staked_quantities()` rekonstruiert
aus der Transaktionshistorie (stake/unstake-Tags), wie viel aktuell gestakt
ist, bisher nur beim manuellen "Einstandspreise berechnen"-Button genutzt.

**Fix:** `sync_from_bitpanda()` ruft dieselbe Berechnung jetzt inkrementell
mit auf (EIGENER Cursor, `db.get/set_bitpanda_holdings_last_synced_unix()`
— bewusst NICHT derselbe Schlüssel wie der bestehende
`bitpanda_avg_cost_last_synced_unix`-Cursor, sonst würden sich beide
Features gegenseitig Transaktionen "wegkonsumieren"). Gelingt der
Transaktions-Abruf, lassen sich BEIDE Richtungen sicher automatisch
schreiben: `quantity` kommt direkt vom Live-Wallet-Saldo, `staked_quantity`
unabhängig aus der Transaktionshistorie — keine Interpretation "war das ein
Verkauf?" mehr nötig, egal ob es sich um einen echten Verkauf oder einen
Staking-Transfer handelt. Nur wenn der Transaktions-Abruf selbst fehlschlägt
(z. B. Netzwerkfehler), bleibt der alte, konservative
Bestätigungsdialog als Fallback.

**Konsequenz für den Scheduler:** der bisherige `bitpanda_cash`-Job (nur
EUR-Cash, 30 Min) wurde durch `bitpanda_holdings` ersetzt — ruft direkt die
volle `sync_from_bitpanda()` auf (die den Cash-Anteil intern bereits
mitmacht), kein separater Job mehr nötig. Schlägt die Staking-Verifikation
in einem einzelnen automatischen Lauf fehl, bleiben etwaige Rückgänge
unangewendet (Bestand bleibt auf altem, bekanntem Stand — kein
Datenverlust, nur Staleness) und werden per E-Mail gemeldet (mit demselben
Cooldown-Mechanismus wie Job-Ausfälle, kein Postfach-Spam).

**Verifikation:** 6 synthetische Testfälle (Zuwachs, Rückgang durch Staking
erklärt, Rückgang ohne Stake-Event/echter Verkauf, Netzwerkfehler-Fallback,
Randfall "komplett gestaktes Symbol ohne vorherige Zeile", unabhängiger
Cursor) — dabei einen echten Bug gefunden und behoben: die ursprüngliche
`staked_quantity`-Persistenz prüfte fälschlich gegen `matched_symbols`
(nur "in einer Wallet-Antwort gesehen") statt gegen tatsächlich
geschriebene Zeilen — ein Symbol mit `alt_menge == neu_menge == 0` aber
positivem `staked_quantity` hätte sonst stillschweigend keine Zeile
bekommen und die UPDATE-Anweisung wäre ins Leere gelaufen.

**Offener Punkt:** die Status-Rückstufungs-Checkbox (Nachtrag oben)
erscheint jetzt nur noch im seltenen Fallback-Fall, nicht beim
normalen automatischen Rückgang-auf-0 — ob das nachgezogen werden soll,
ist noch nicht entschieden.

**Audit-Ergebnis: Hebel-"Swing" (`trade_thesis_typ: swing_strategie`) und
Bitpanda-Einschränkung (2026-07-16, Nutzer-Nachfrage).** `richtung`
(LONG/SHORT) und `trade_thesis_typ` (`einmal_trade` = kurzfristige,
ereignisgetriebene Squeeze-Chance vs. `swing_strategie` = bestätigter,
mehrtägiger bis wochenlanger Trend) sind zwei UNABHÄNGIGE Felder im
Hebel-Schema (`agent/krypto/hebel_analyst.py`) — Swing war nie bewusst
long-only konzipiert, der SYSTEM_PROMPT deckt "Long UND Short" für beide
Thesentypen gleich ab. Reale Daten bestätigen aber eine starke
Konzentration: von 13 realen SHORT-"ERÖFFNEN"-Empfehlungen waren 12
`swing_strategie` (nur 1 `einmal_trade`) — SHORT-Empfehlungen sind also
fast ausschließlich mehrtägige Trendfolge-Swings, keine kurzen
Squeeze-Spielereien. Die Bitpanda-Einschränkung selbst ist bereits
vollständig und **deterministisch** (nicht von der KI entschieden)
abgedeckt: `agent/krypto/hebel_risk_gate.py` setzt
`ausführbarkeit_hinweis` = "Aktuell nicht über Bitpanda ausführbar..." für
JEDE SHORT-Empfehlung, unabhängig vom Thesentyp — sichtbar im Hebel-Tab UND
(nach obigem Fix) in der E-Mail. **Kein Code-Fund/keine Lücke** — die
Entscheidung "Swing/SHORT trotzdem informativ zeigen (Marktlese-Wert) vs.
komplett unterdrücken" ist bereits als Nutzer-Wahl über den "Nur
Long"-Schalter (siehe oben) verfügbar, keine zusätzliche Swing-spezifische
Restriktion nötig.

### Manuell (GUI-Aktionen, nur bei Klick)

| Aktion | Wo | Was |
|--------|-----|-----|
| "Jetzt aktualisieren" | Toolbar (oben) | Sofortiger Krypto-Preis-Refresh (CoinGecko) + Bitpanda-Listing-Check |
| "Signal berechnen" | Signale-Tab | Die **gesamte** Agent-Pipeline (R-5.0 bis R-5.11, Abschnitt 5) für **ein** Asset — inkl. echtem Groq-Aufruf. Bewusst **nie automatisch/geplant** — jeder Signal-Lauf kostet einen KI-Aufruf und soll bewusst ausgelöst werden. |
| "Signal-Historie" | Signale-Tab | Zeigt alle bisherigen Signale des ausgewählten Assets inkl. Backward-Tracking-Ergebnis (Take-Profit/Stop-Loss/Offen/Abgelaufen) — reine Anzeige, kein externer Aufruf. |
| "Fällige Signale jetzt berechnen" (2026-07-13, NEU) | Signale-Tab | Berechnet die am längsten überfälligen Krypto-Assets sofort statt beim nächsten 05:00-Scheduler-Lauf, respektiert dasselbe geteilte Tagesbudget (siehe oben) — kein separater Klick pro Asset nötig. |
| "Jetzt scannen" | Marktscan-Tab | Derselbe Marktscan-Lauf wie der 04:00/16:00-Scheduler-Job, nur sofort statt zur festen Uhrzeit |
| "Bestände von Bitpanda abgleichen" | Datei-Menü | Live-Abgleich **aller Bestände** (Krypto + Aktien/ETF/Rohstoffe) + EUR-Cash direkt von Bitpanda (siehe RM-4-Abschnitt oben) — läuft seit 2026-07-16 bereits automatisch alle 30 Min (siehe `bitpanda_holdings`-Job oben, Staking-Verifikation macht das sicher). Der manuelle Klick bleibt für sofortige Abgleiche UND als Ort, an dem der Bestätigungsdialog erscheint, falls die automatische Staking-Verifikation in einem Lauf mal fehlschlägt (seltener Fallback). |
| "Einstandspreise von Bitpanda berechnen" | Datei-Menü | Echter Anschaffungspreis je Asset aus der Bitpanda-Trade-Historie (siehe Abschnitt 9) — **eigener, unabhängiger Menüpunkt**, nie automatisch (Erstlauf kann ~40s dauern, läuft threaded im Hintergrund) |
| "Bestände neu importieren" / "aus Datei importieren…" / "exportieren…" | Datei-Menü | Excel-Import/-Export (`Basisinfos/Assets.xlsx`) — rein lokal, kein externer Netzwerk-Aufruf |
| Fiat-Cash-Reserve "Speichern" | Portfolio-Tab | Manuelle Eingabe, kein externer Aufruf |

**Grundprinzip (2026-07-16 nachgeschärft):** Groq/Cerebras/Gemini-Aufrufe pro
Einzelsignal bleiben bewusst manuell — jeder Lauf kostet einen echten
KI-Aufruf und soll gezielt ausgelöst werden. Bitpanda-Bestandsabgleich war
ursprünglich ebenfalls aus Vorsicht manuell (ein Rückgang ließ sich nicht
sicher von einem Staking-Transfer unterscheiden) — seit der Staking-
Verifikation (Kap. 6, `bitpanda_holdings`-Job) ist diese Ambiguität
technisch aufgelöst, der volle Abgleich läuft jetzt automatisch. Der
manuelle Klick bleibt als Fallback und für sofortige Abgleiche bestehen.
Kostenlose öffentliche Marktdaten (Preise, Historie) liefen schon immer
automatisch. Der Marktscan ist weiterhin der einzige Fall, der teilweise
automatisch UND optional KI-gestützt läuft (siehe oben).

---

### ⚠️⚠️ Von Hand gepflegt — die vier Messbasis-Datenbanken (Nachtrag 20.09.2026)

**Warum dieser Abschnitt nachgetragen wurde:** Dieses Kapitel heißt „was wann
wie **automatisch vs. manuell** passiert" — und der manuelle Teil fehlte. Am
20.09. war die Frage *„wie werden diese Datenbanken aktualisiert und wozu
brauchen wir sie am Notebook?"* nur durch Lesen von `marktrang.py`,
`baue_messbasis_paket.py` und 147 Logzeilen zu beantworten. Das ist der
falsche Weg: **die Doku muss sagen, wozu und wie.**

#### Die vier Dateien

`*.db` steht in `.gitignore`. **Ein `git pull` bringt Code, keine Daten.**

| Datei | Wozu der Betrieb sie liest | Desktop | Notebook |
|---|---|---|---|
| `data/funding_historie.db` | **Symbolliste** für den Funding-Rang | 21 MB | 12 KB |
| `data/onchain_historie.db` | **Symbolliste** für den Turnover-Rang | 21 MB | 12 KB |
| `data/terminmarkt_historie.db` | **Symbolliste** für den OI-Rang | 492 MB | 16 KB |
| `data/messdaten.db` | **echte Kursreihen** für den 200-Tage-Schnitt | 1,5 GB | fehlt |

#### ⚠️⚠️ Wozu — und warum eine Symbolliste genügt

Der Rang entsteht **über den Markt**, abgelesen wird er für unsere Werte.
`marktrang.raenge()` macht in dieser Reihenfolge:

1. `roh = holen()` — holt den **ganzen Markt live** in einem Abruf
   (Binance führt rund 3.700 Paare).
2. `basis = messbasis(name)` — liest die **Symbolliste** aus der Datei.
3. `werte = {s: w for s, w in roh.items() if s in basis}` — **grenzt den
   Markt auf die Messbasis ein.**
4. `rang = _rang(werte)` · `_fuenftel(...)` — das Fünftel, mit dem die
   Bewertung rechnet.

> **Die Datei liefert die Grundgesamtheit, nicht die Werte.** Die Werte sind
> immer live: Funding von Binance, OI von den Börsen, Umlaufmenge seit dem
> 14.09. von Coin Metrics.

⚠️ **Deshalb darf sich die Liste NICHT laufend ändern.** Der registrierte
Beitrag (z. B. Funding +0,0249 R) wurde auf **genau dieser** Grundgesamtheit
gemessen — 302 Symbole, nicht 3.700. Würde die Liste mit dem Markt
mitwachsen, wäre das Fünftel eines Wertes etwas anderes als das, was
gemessen wurde, und zwar **still**. Ein automatischer Abgleich wäre hier
kein Komfort, sondern ein Fehler.

➔ **Ein Wechsel der Symbolliste ist eine Änderung der Messbasis** und
unterliegt der Reproduktionspflicht **R-R11**: zuerst reproduzieren, dann
ändern.

✔ Geprüft am 20.09.2026: die drei Listen am Notebook sind **zeichengleich**
mit den heutigen Desktop-Mengen — 302 / 122 / 66, kein Symbol Unterschied.
Dateidatum 02.09. ist deshalb **richtig**, nicht veraltet.

#### Wie sie aktualisiert werden

**Am Desktop laufen alle drei Schritte VON HAND** — es gibt dort keinen Job und
keinen Auslöser. ⚠️ **Am Notebook ist das seit dem 20.09.2026 anders:** die
Kursreihen zieht der Job `betriebsreihen_job` täglich um **03:30 UTC** nach
(siehe unten, „Der Sonderfall `schnitt`“). Die drei Symbollisten bleiben
Handarbeit.

| Schritt | Befehl | Was er tut |
|---|---|---|
| 1 Messreihen | `python lade_messreihen.py` | Tageskerzen aller USDT-Spotpaare von Binance in `messdaten.db` |
| 2 Fremdreihen | `python hole_fremdreihen.py` · `hole_terminmarkt_historie.py` · `hole_umlaufmenge.py` | Funding, Terminmarkt, Umlaufmenge in die drei Historien-Dateien |
| 3 Paket fürs NB | `python baue_messbasis_paket.py --ziel "K:/My Drive/Claude_Austauschordner/Messbasis"` | schrumpft die drei auf Symbollisten (176 MB → 40 KB) und markiert jede mit der Tabelle `_nur_symbolliste` |

⚠️ Schritt 3 ist nur nötig, wenn sich in Schritt 2 die **Symbolmenge**
geändert hat — nicht bei jeder neuen Zeile. Danach die drei Dateien am
Notebook nach `data/` kopieren.

#### Was passiert, wenn etwas fehlt oder veraltet

| Fall | Folge | Wie du es merkst |
|---|---|---|
| Symbolliste **fehlt** | `messbasis()` liefert leer → die Größe wird übersprungen, das Potential liegt bei 0,000, **Stufe 11 sperrt alles** | ⚠️ **lautlos** — das war der „gefährliche Knoten" vom 02.09. Deshalb gibt es das Paket |
| Symbolliste **zu alt** | Datenfrische meldet nach **21 Tagen** (Rolle M) | Mail und Diagnose-Abschnitt `datenfrische` |
| `messdaten.db` **fehlt** | `schnitt` entfällt — am Notebook der **abgesprochene** Zustand | einmal je Prozess ein Hinweis (2.389-log) |
| `messdaten.db` **älter als 10 Tage** | ⚠️⚠️ `schnitte()` gibt **gar nichts** zurück — „lieber nichts als einen alten Schnitt" | **nur eine Logzeile.** `datenfrische` kennt diese Datei nicht (Befund 2.486-schnitt-tot, genau so am 18.09. passiert) |

#### ⚠️⚠️ Der Sonderfall `schnitt` — die einzige echte Geräteabhängigkeit

`schnitt` braucht **keine Symbolliste, sondern Kursreihen**: `schnitte()`
liest `SELECT symbol, close … ORDER BY symbol, date` und bildet daraus je
Symbol den 200-Tage-Schnitt, dann den Querschnittsrang über 536 Krypto-Werte.

⚠️ Er ist mit **+0,1759 R** der stärkste gemessene Beitrag, hat als einziger
**100 % Abdeckung** und ist dieselbe Achse wie `UNTER_SMA`, das
**Akkumulationsmaß** — also M1-Abnahmekriterium 3.

**Gemessen am 20.09.:** die 1,5 GB werden dafür *nicht* gebraucht. Für 220
Tage genügen **83.926 Zeilen mit `symbol`, `date`, `close` — rund 3 MB**.

⚠️ **Aber es ist keine einmalige Sache.** Der 200-Tage-Schnitt wandert
täglich, und `SCHNITT_FRISCHE_TAGE = 10` lässt höchstens zehn Tage altes
Material zu. Eine einmalige Übertragung trägt also **zehn Tage**, dann fällt
`schnitt` wieder still aus.

#### ✔ Die Lösung seit 20.09.2026: das Notebook holt selbst

**Nutzerentscheidung:** *„C ist die einzige brauchbare Variante“* — kein
Transfer, sondern ein eigener Job.

| | |
|---|---|
| **Job** | `betriebsreihen_job`, täglich **03:30 UTC** (vor dem Jobcluster 04:00–04:38 und vor dem 05:30-Kursjob) |
| **Was** | ruft `lade_messreihen.main()` **zweimal** — einmal je Zustand (`TRADING`, `BREAK`) — mit `--seit-letztem --behalte-tage 500 --mindest 400 --betriebskopie` |
| **Kosten** | ein Binance-Aufruf je Paar, Gewicht 1 → **705** Paare (493 handelnd + 212 eingestellt) gegen 2.400/Minute; Erstbefüllung **rund 230 s**, täglicher Nachlauf in derselben Größenordnung |
| **Platz** | **40 MB** statt 1,5 GB |
| **Nachweis** | der Job meldet nicht „fertig“, sondern *wie viele Symbole `schnitt` danach liefert* |

#### ⚠️⚠️⚠️ DIE TRENNUNG: Betriebskopie ist keine Messbasis

**Nutzervorgabe 20.09.2026:** *„die Trennung ist erforderlich“*

Die Datei am Notebook trägt **nur die letzten 500 Tage** und **keine eingestellten
Werte**. Sie sieht aus wie die Messbasis. Wer darauf misst, bekommt ein
Ergebnis — ein falsches, und ohne jeden Hinweis (Survivorship, fehlende
Historie).

➔ Deshalb **kennzeichnet sie sich selbst** mit der Tabelle `_nur_betrieb`, und
`backtest_llm1_historisch.lade_reihen_aus_db` — die Stelle, durch die **32
Messskripte** ihre Reihen holen — **bricht dort ab** statt still zu rechnen.

⚠️ Zwei weitere Riegel: `--behalte-tage` wirkt nur zusammen mit
`--betriebskopie`, und `--betriebskopie` verweigert sich auf einer Datei, die
Zeilen enthält und **keine** Marke trägt — also auf der vollen Messbasis.
Beides ist unumkehrbar, und die Befunde darauf wären nicht mehr reproduzierbar
(R-R11).

#### ⚠️⚠️⚠️ Die Grundgesamtheit — gemessen, nicht entschieden

Die erste Fassung lud nur `TRADING`. **Gemessen** (2.487-grundgesamtheit):

| | nur TRADING | beide Zustände |
|---|---|---|
| Werte im Rang | 398 | **515** |
| der Messbasis fehlend | 167 | **0** |
| Kettenwerte mit anderem Fünftel | **18 von 31** | **0 von 29** |
| über alle Werte | 52,6 % | **0,8 %** |

⚠️ Die 167 Fehlenden lagen im Median **65 % unter** ihrem eigenen 200-Tage-Schnitt
(übrige: +1,5 %) — sie sind der **Boden** der Verteilung. Fehlt der Boden, rückt
jeder Verbleibende im Perzentil nach unten; alle 18 wechselten nach unten.

➔ **Deshalb drei Dinge, und jedes einzeln nötig:**

| | |
|---|---|
| beide Zustände | ohne die eingestellten fehlt der Boden |
| Aufbewahrung **je Symbol** | eine absolute Grenze gegen heute löscht jede eingestellte Reihe **vollständig** |
| Mindestlänge **400**, nicht 220 | mit 220 hatte die Kopie 53 Symbole **mehr** als die Messbasis — dieselbe Entkopplung, nur andersherum |

⚠️ **Nachrechnen geht jederzeit:** `python messe_grundgesamtheit.py <pfad-zur-betriebskopie>` — vier Sekunden.

⚠️ **Ein Rest bleibt, und er spricht für die Betriebskopie:** zwei Kettenwerte
(MORPHO, PLUME) fehlen ihr, weil Binance sie nicht mehr listet. Ihre Reihe in
der **Messbasis** endet am 19.08. — sie bekämen dort einen Rang aus einem
heutigen Kurs geteilt durch einen Schnitt von vor einem Monat. Die Messdatei
prüft die Frische nur **global**, die Ergänzung aus der Produktions-DB **je
Symbol** (2.487-schnitt-frische, offen).


## 7. Backward-Tracking im Detail — wie Signal-Ergebnisse geprüft werden

**Zweck:** Schritt 2 der Selbstverifikations-Vision (Schritt 1 war dieses Manual
selbst). Der Agent soll über Zeit lernen können, ob seine eigenen KAUFEN/
NACHKAUFEN-Empfehlungen tatsächlich zutrafen — ohne diese Ist-Ergebnisse kann
später (Schritt 3) keine KI-gestützte Regel-Anpassung sinnvoll vorgeschlagen
werden. Rein beobachtend: der tägliche Job liest nur bereits vorhandene
Kursdaten und trägt ein Ergebnis nach — er ändert nie eine Empfehlung, ein Veto
oder eine Position (P-7 Advisory-only).

**Was wird geprüft:** Ausschließlich **KAUFEN**- und **NACHKAUFEN**-Signale mit
gültiger Entry-/Stop-Loss-/Take-Profit-Zone. HALTEN, VERKAUFEN und TAUSCHEN
haben keine vergleichbare Take-Profit/Stop-Loss-Logik und werden sofort als
„Nicht anwendbar" markiert, ohne dass jemals Kursdaten dafür geprüft werden.

**Ablauf, Schritt für Schritt** (`agent/krypto/backward_tracking.py`):

1. Jeden Morgen um 6 Uhr (Scheduler-Job `backward_tracking`, siehe Abschnitt 6)
   werden alle Signale gesucht, deren Ergebnis noch **offen** ist (also weder
   Take-Profit noch Stop-Loss noch „abgelaufen" noch „nicht anwendbar").
2. Für jedes Signal wird die Kurshistorie **ab dem Erstellungsdatum** des
   Signals geholt — bevorzugt aus `price_history_ohlc` (echtes Tages-High/Low,
   nur für Krypto-Assets mit Kraken-Listing verfügbar), sonst als Rückfallebene
   aus `price_history` (nur der tägliche Schlusskurs). Welche Quelle verwendet
   wurde, wird transparent im Feld **Datenquelle** festgehalten (`real` vs.
   `proxy`) — ein Ergebnis auf Basis von echtem Intraday-High/Low ist
   verlässlicher als eines, das nur auf dem Tagesschlusskurs beruht.
3. Die Tage werden **chronologisch, ältester zuerst**, durchgegangen. Für jeden
   Tag wird geprüft: Hat der Tages-Höchstwert (bzw. bei „proxy" der
   Schlusskurs) die Take-Profit-Zone erreicht? Hat der Tages-Tiefstwert (bzw.
   Schlusskurs) die Stop-Loss-Zone erreicht?
4. **Konservative Regel bei Gleichzeitigkeit:** Trifft ein einzelner Tag
   sowohl die Stop-Loss- als auch die Take-Profit-Zone (nur bei echten
   OHLC-Daten überhaupt feststellbar), gewinnt **immer Stop-Loss** — dieselbe
   Logik wie Z-1 (Kapitalerhalt vor Gewinn) und dieselbe Vorsicht wie bei der
   CRV-Berechnung (Abschnitt 2): ohne Kenntnis der tatsächlichen
   Innertages-Reihenfolge wird nie zugunsten des optimistischeren Ausgangs
   angenommen.
5. Bleibt ein Signal an keinem Tag entschieden, wird VOR der reinen
   Zeitablauf-Prüfung zusätzlich geprüft, ob es bereits **überholt** ist
   (siehe Punkt 6) — erst wenn auch das nicht zutrifft, bleibt es **offen**,
   außer es ist bereits älter als `backward_tracking.abgelaufen_nach_tagen`
   (`config.yaml`, aktuell **90 Tage**, vorläufiger Wert) — dann wird es als
   **„Abgelaufen (unentschieden)"** markiert und nicht weiter täglich neu
   geprüft.
6. **Überholt-Erkennung (2026-07-16, Nutzer-Wunsch: "redundante bzw.
   gegensätzliche Empfehlungen müssen rausfallen").** Backward-Tracking war
   bis dahin rein rückblickend/statistisch (Schritt 2 der
   Selbstverifikations-Vision) — es gab keinen Mechanismus, der eine noch
   offene, aber durch eine neuere Analyse längst überholte Empfehlung aktiv
   markiert. Jetzt: bevor ein offenes Signal zeitbasiert abläuft (90 Tage),
   prüft derselbe tägliche Lauf zusätzlich, ob für dasselbe Symbol (bei
   Hebel zusätzlich dieselbe Richtung LONG/SHORT) bereits eine **neuere**
   echte Analyse existiert — unabhängig davon, ob diese zustimmt
   (redundant, z. B. erneut KAUFEN) oder widerspricht (gegensätzlich, z. B.
   jetzt VERKAUFEN/HALTEN). Ist das der Fall, wird das ältere Signal sofort
   als **„Überholt (neuere Analyse vorhanden)"** markiert, unabhängig vom
   90-Tage-Fenster. Rein deterministischer Datumsvergleich gegen
   `db.get_latest_real_signal_per_symbol()` (Spot) bzw.
   `db.get_latest_hebel_signal_per_symbol_and_richtung()` (Hebel, neu) —
   **kein LLM-Call**, erhöht das Tagesbudget nicht. Bewusst **ohne**
   automatische Benachrichtigung (Nutzer-Vorgabe "mit oder ohne
   Benachrichtigung") — sichtbar über den bestehenden
   "Signal-Historie"-Button (Spot). Für Hebel gibt es aktuell noch keine
   entsprechende History-Ansicht im Hebel-Tab (offener Punkt, siehe Kap. 15).

**Die sechs Ergebnis-Felder je Signal:**

| Feld | Bedeutung |
|------|-----------|
| **Ergebnis-Status** | Einer von: Offen · Take-Profit erreicht · Stop-Loss erreicht · Abgelaufen (unentschieden) · Überholt (neuere Analyse vorhanden) · Nicht anwendbar |
| **Zuletzt geprüft am** | Zeitstempel des letzten Prüflaufs |
| **Entschieden am** | Datum, an dem die Zone erreicht wurde (leer, solange offen) |
| **Realisiertes CRV** | Nur bei entschiedenem Ergebnis: `(Ausführungspreis − Entry-Mitte) / (Entry-Mitte − Stop-Loss-Zone-Untergrenze)` — dieselbe konservative Formel wie die ursprünglich vorhergesagte CRV (Abschnitt 2, Z-2). Als Ausführungspreis gilt seit dem **2026-08-02** die getroffene **Zonen-Grenze**, nicht mehr der Tages-Extremwert; Ausnahme ist ein Gap (siehe Kapitel 21). Positiv bei Take-Profit, negativ bei Stop-Loss. |
| **Datenquelle** | `real` (echtes OHLC) oder `proxy` (nur Tagesschlusskurs) |

**Wo du das siehst:** neuer Button **"Signal-Historie"** im Signale-Tab, direkt
neben "Signal berechnen" — zeigt alle bisherigen Signale des ausgewählten
Assets mit Datum, Aktion, Konfidenz und Ergebnis-Status, farblich markiert
(grün = Take-Profit, rot = Stop-Loss, neutral = offen, grau = abgelaufen
ODER überholt).
Macht eine bereits vorhandene, aber bis dahin nie genutzte Datenbank-Abfrage
erstmals sichtbar.

**Aktueller Stand (2026-07-10):** Bisher gibt es **kein einziges echtes
KAUFEN/NACHKAUFEN-Signal** in der Datenbank — alle bisherigen Signale sind
HALTEN. Backward-Tracking ist also einsatzbereit, aber noch ohne echte
Auswertungsgrundlage. Schritt 3 der Vision (KI-gestützte Regel-
Anpassungsvorschläge) braucht erst eine gewisse Anzahl echter, aufgelöster
Kauf-Signale, bevor er sinnvoll ansetzen kann.

### Erweiterung: Hebel-Backward-Tracking + Provider-Performance-Vergleich (2026-07-15)

Ausgangsfrage: sollen Groq/Cerebras/Gemini nach echter Trefferquote statt nur
nach roher Kapazität geordnet werden? Ein Qualitätsvergleich per Hand (siehe
Gemini-Memory) zeigte bereits qualitative Unterschiede, aber ohne Langzeit-
Historie lässt sich die Reihenfolge nicht belastbar optimieren — die
Infrastruktur wird deshalb jetzt gebaut, damit sie ab sofort automatisch
Daten sammelt, auch wenn heute noch fast keine vorliegen.

**Neu: `agent/krypto/hebel_backward_tracking.py`** — mirror des obigen
Mechanismus, aber für `hebel_signals` (ERÖFFNEN/NACHKAUFEN statt KAUFEN/
NACHKAUFEN), **richtungsabhängig** (LONG/SHORT kehren die Vergleichsrichtung
für Take-Profit/Stop-Loss um). Zusätzlicher vierter Ergebnis-Status
**„Liquidation wahrscheinlich"** — der Liquidationspreis liegt näher am Kurs
als der Stop-Loss (Sicherheitsmarge 15-20 %, siehe Abschnitt „Margin-/
Hebel-Trading"), wird deshalb bei einer Tages-Kerze, die mehrere Zonen
gleichzeitig trifft, **zuerst** geprüft — noch konservativer als die
bestehende „Stop-Loss gewinnt bei Gleichzeitigkeit"-Regel. Läuft im selben
täglichen Job wie oben (`backward_tracking`), keine zusätzliche Konfiguration
nötig.

**Neu: Provider-Performance-Aggregation** (`compute_provider_performance()`)
— gruppiert alle bereits aufgelösten Signale (Spot UND Hebel, getrennt
gehalten wegen unterschiedlicher Risikoprofile: 2 % vs. 1 % Positionsgröße)
nach Anbieter (Groq/Cerebras/Gemini) und zeigt je Anbieter Trefferzahl,
Win-Rate und durchschnittliches realisiertes CRV. Sichtbar als neue Karte
„Provider-Performance" auf der Remote-Steuer-Seite (Abschnitt 13).

**Wichtiger Datenstand (2026-07-15):** aktuell liegen praktisch keine
aufgelösten Signale vor (Spot: 2 offene, 0 aufgelöst; Hebel: 2 offene,
0 aufgelöst) — die Karte zeigt deshalb vorerst „noch keine Daten". Das ist
erwartetes Verhalten, kein Fehler — reine Infrastruktur, die erst über die
kommenden Wochen echte Vergleichswerte ansammelt.

### Nachtrag (2026-07-17): echter Betriebsfehler gefunden — 06:00-Cron zwei Tage in Folge komplett ausgefallen

Beim Versuch, den Datenstand für Schritt 3 (KI-Trimm-Vorschläge) neu zu
prüfen, fiel auf: die zwei ältesten offenen Hebel-ERÖFFNEN-Signale (AIOZ,
CAT, beide vom 07-14) hatten `outcome_geprueft_am = null` — nicht nur
„weiterhin offen", sondern **nie auch nur geprüft**, obwohl die
durchschnittliche Hebel-Haltedauer (~1,1 Tage) längst eine Auflösung
erwarten ließe. Log-Abgleich bestätigte die Ursache: der `backward_
tracking`-Cron (fest auf 6 Uhr) ist an **zwei aufeinanderfolgenden Tagen**
(07-15 und 07-16) komplett ausgefallen — die App lief zu diesem Zeitpunkt
schlicht nicht (letzter Log-Eintrag vor der Lücke: 07-14, 06:00 Uhr).
APScheduler holt einen an einem festen Zeitpunkt verpassten Cron-Termin
**nicht automatisch nach**, wenn der Prozess zu diesem Zeitpunkt gar nicht
läuft — anders als bei den 15-Minuten-Intervall-Jobs, die beim nächsten
Start einfach wieder anlaufen.

**Fix:** neuer Wasserstand `meta.backward_tracking_last_run_date` (ISO-
Datum, `database/db.py::get/set_backward_tracking_last_run_date()`), von
`backward_tracking_job()` bei jedem erfolgreichen Lauf aktualisiert. Neue
Funktion `scheduler/background.py::backward_tracking_catchup_if_missed()`
prüft beim App-Start synchron (kein Netzwerk-Call nötig, reine DB-
Auswertung bereits vorhandener Kursdaten — siehe oben), ob der heutige
Termin bereits erledigt wurde; falls nicht, wird sofort nachgeholt. Kein
Mehrfach-Lauf bei mehreren Neustarts am selben Tag, da der Wasserstand
bereits nach dem ersten (Nachhol-)Lauf aktualisiert ist.

**Einordnung:** dasselbe Resilienz-Prinzip wie bereits bei `refresh_
prices_job`/`refresh_securities_prices_job` (Kap. 12, laufen seit 2026-07-12
sofort nach jedem Neustart) — dort ging es um Intervall-Jobs, hier um einen
**festen Cron-Termin**, der beim Verpassen zusätzlich einen Datums-
Wasserstand braucht, um Mehrfach-Läufe am selben Tag zu vermeiden.
Verifiziert: 4 synthetische Tests (Rundlauf des Wasserstands, Nachhol-Lauf
bei verpasstem Termin, kein Lauf bei bereits erledigtem Termin, korrekte
Persistierung bei echtem `backward_tracking_job()`-Aufruf).

### Nachtrag (2026-07-17): Erfolgsmetrik für Schritt 3 (Regel-Anpassungsvorschläge) festgelegt

**Warum das jetzt schon nötig ist, obwohl die Governance-Frage von Schritt 3
(automatisch vs. Nutzer-Bestätigung) noch offen ist:** ohne eine vorher
festgelegte Metrik lässt sich ein späterer KI- oder Nutzer-Vorschlag
("Regel X mit Wert Y statt Z ist besser kalibriert") nicht objektiv prüfen —
das gilt unabhängig davon, wer am Ende entscheidet. Diese Festlegung ist
deshalb eine reine Dokumentations-Ergänzung, keine Verhaltensänderung.

**Primärmetrik: realisiertes CRV** (bereits vorhanden, siehe Abschnitt
„Die sechs Ergebnis-Felder" oben) — durchschnittlich über alle aufgelösten
Signale einer Regel-Variante, getrennt nach Spot und Hebel (unterschiedliche
Positionsgrößen-Logik, siehe Abschnitt „Provider-Performance-Aggregation").
Begründung: bildet direkt das ursprüngliche Z-2-Versprechen ab (Chance im
Verhältnis zum Risiko) und ist bereits Teil der bestehenden Datenstruktur —
keine neue Berechnung nötig.

**Sekundärmetriken** (zur Einordnung, nicht als alleiniger Maßstab, da CRV
allein z. B. eine niedrige Trefferquote mit wenigen großen Gewinnen
kaschieren könnte):
- **Trefferquote** (Anteil Take-Profit an allen entschiedenen Signalen,
  bereits Teil der Provider-Performance-Karte).
- **Maximaler Drawdown** einer simulierten/realen Sequenz aufeinanderfolgender
  Signale — noch nicht berechnet, wird mit der Backtesting-Engine (siehe
  unten) erstmals verfügbar.

**Mindest-Stichprobe vor jeder Bewertung:** ein einzelner Vorschlag wird erst
ab **30 aufgelösten Fällen** je Regel-Variante überhaupt in Betracht gezogen
(siehe Machbarkeits-Analyse-Notiz, Plandatei `swift-napping-muffin`),
idealerweise geprüft in **zwei nicht-überlappenden Teilzeiträumen** (ein
Muster muss in beiden auftauchen, um nicht auf eine einzelne Marktphase
überzufittet zu sein). Diese Schwelle ist bewusst vorläufig — siehe Kap. 15.

### Nachtrag (2026-07-17): Backtesting-Engine — bestehende Regeln rückwirkend gegen historische Kursdaten simulieren

**Warum:** der größte praktische Engpass für Schritt 3 ist nicht fehlendes
Können, sondern fehlende Zeit — echte KAUFEN/ERÖFFNEN-Signale lösen sich nur
mit der Geschwindigkeit auf, mit der neue Signale entstehen (für Spot eher
Wochen, siehe Abschnitt „Aktueller Stand"). Das Projekt verfügt aber bereits
über eine mehrjährige Kurshistorie (`price_history_ohlc`), die bisher nur für
Charts und Backward-Tracking genutzt wird, nicht aber, um die AKTUELLEN
Regeln testweise gegen die Vergangenheit laufen zu lassen.

**Umfang:** rein analytisch, kein Live-Verhalten wird geändert. Nimmt die
bereits vorhandene, deterministische Regel-Logik (Indikatoren, Regime-
Klassifikation, Risikomanagement-Schwellenwerte) und wendet sie Tag für Tag
auf die gespeicherte Kurshistorie an, als wäre jeder Tag ein neuer Lauf in
der Vergangenheit — erzeugt so synthetische, aber methodisch identische
Signal-Ergebnisse, die genauso wie echte Signale nach CRV/Trefferquote/
Drawdown ausgewertet werden können. Der eigentliche KI-Anteil (Prompt an
Groq/Cerebras/Gemini) ist dabei bewusst AUSSER Betracht — nur der
deterministische Regel-Teil ist rückwirkend reproduzierbar, ein LLM-Aufruf
für einen historischen Tag wäre weder reproduzierbar noch budgetneutral.

**Wo im Code:** `agent/krypto/backtesting.py` (siehe Abschnitt 11 für den
vollständigen Verweis).

**Verifiziert (2026-07-17):** 7 synthetische Tests (Stop-Loss-Priorität bei
Gleichzeitigkeit, CRV-Berechnung, „Ende der Historie" vs. „Haltefrist
abgelaufen", CRV exakt auf `CRV_MINIMUM` skaliert, zu kurze Historie ohne
Crash, Flanken-Trigger verhindert Dutzende korrelierte Trades in einem
einzigen Trend) + echter Lauf gegen die Produktions-DB (BTC/ETH/SOL/LINK,
2025-02 bis 2026-07): 12–21 synthetische Trades je Symbol, Trefferquote
24–33 %, durchschnittliches CRV negativ (−0,03 bis −0,46) in diesem
Zeitfenster. **Einordnung:** kein Widerspruch zur echten Signalqualität —
die vereinfachte Konfluenz-Regel ersetzt bewusst NICHT die mehrfaktorielle
KI-Bewertung (siehe Grenzen oben), das Ergebnis zeigt aber, dass das
gewählte Zeitfenster für eine reine „Konfluenz-bullish + 2:1-CRV"-Heuristik
ungünstig war — ein plausibles, nicht offensichtlich falsches Ergebnis,
kein Hinweis auf einen Fehler in der Engine selbst.

---

## 8. Lokale KI-Ebene (P-8) — Architektur vorbereitet, noch nicht aktiv

⛔ **Überholt seit 19.12.2026 (E-313):** Auf Notebook und PC läuft im Betrieb kein LLM (Notebook zu schwach, PC nur Entwicklung). Ein LLM kommt nur über einen Dienst
(geplant Gemini) und nur mit nachgewiesenem Nutzen gegenüber der Fassung ohne LLM; ohne LLM bleibt alles funktionsfähig. Der Text unten ist Historie.

**Hintergrund:** P-8 verlangt seit Projektbeginn, dass der Agent perspektivisch
auch **ohne** externen KI-Zugang funktionieren können soll. Groq ist bereits
vollständig optional (kein `GROQ_API_KEY` → Signale-Tab bleibt nutzbar, nur die
Berechnung ist deaktiviert) — aber es gab bisher **keine echte lokale
Alternative**, nur eine nie umgesetzte Absichtserklärung. Das ist jetzt
richtiggestellt: entweder etwas ist gebaut, oder es steht offen als geplant da.

**Was heute (2026-07-10) tatsächlich gemacht wurde — ein Architektur-Seam, kein
lauffähiges lokales Modell:**
- Neuer Konfig-Schalter `config.yaml agent.ai_provider` (`groq` oder `lokal`).
- Neue Datei `api/local_model.py` mit `LocalModelClient` — hat exakt dieselbe
  Schnittstelle wie der bestehende `GroqClient` (`.chat(messages, model,
  temperature, response_format)`). Die eigentliche Signal-Pipeline
  (`agent/krypto/analyst.py::call_groq_for_signal()`) ruft ohnehin nur diese
  Methode auf — sie war also bereits vorher "egal welches Modell", nur nie so
  dokumentiert. Ein künftiges echtes lokales Modell ersetzt später nur diese
  eine Klasse, der Rest der Pipeline ändert sich nicht.
- Aktuell wirft `LocalModelClient.chat()` bewusst einen klaren Fehler
  (`NotImplementedError`), falls `ai_provider: lokal` gesetzt wird — kein
  stilles Scheitern.

**Modell-/Runtime-Entscheidung getroffen, aber bewusst nicht installiert:**
**llama.cpp (über `llama-cpp-python`) + ein Phi-4-mini-Modell im GGUF-Format +
GBNF-Grammar-Constraint** — nicht Microsofts eigener „ONNX Runtime GenAI"-Pfad.
Grund: unser Signal-Schema ist sehr streng (genau 5 rangierte Gründe, feste
Kategorien, Kurszonen mit `von <= bis`, bedingte Pflichtfelder im
Halte-Kriterium) — selbst Groq (ein 70-Milliarden-Parameter-Modell) braucht
dafür gelegentlich einen zweiten Versuch. Ein kleines lokales Modell (3-4
Milliarden Parameter) bräuchte vermutlich noch öfter einen Retry, wenn es sich
nur auf trainiertes Verhalten verlässt. GBNF-Grammar-Constraint erzwingt
gültiges JSON bereits beim Erzeugen jedes einzelnen Wortes — eine strukturelle
Garantie, kein bloß antrainiertes Verhalten.

**Warum die eigentliche Installation bewusst zurückgestellt bleibt:** ein
int4-quantisiertes Modell dieser Größe bräuchte schätzungsweise 2,5-3,5 GB RAM
allein für die Modell-Gewichte. Auf der aktuellen 24/7-Notebook-Hardware (8 GB
RAM) würde das den bisher komfortablen Speicherpuffer spürbar einengen — und
ein Zuverlässigkeitstest auf beengter
Hardware würde ohnehin ein zu pessimistisches Bild liefern. **Empfehlung:**
diesen Schritt erst nach einem Hardware-Upgrade tatsächlich umsetzen, dann mit
realistischen Testbedingungen.

---

## 9. Einstandspreis / Gewinn-Verlust — echter Marktpreis aus Bitpanda-Trades

**Zweck (2026-07-11, Nutzer-Wunsch):** bisher zeigte die App nirgends, ob eine
Position im Gewinn oder Verlust steht — nur den aktuellen Marktwert (Menge ×
Kurs). Auslöser war eine konkrete Beobachtung des Nutzers: Bitpandas eigene
Anzeige "durchschnittlicher Kaufpreis" verwechselt den echten Marktpreis mit der
**steuerlichen** Bemessungsgrundlage — bei Krypto-zu-Krypto-Swaps (in Österreich
keine steuerliche Realisierung) wird der ursprüngliche EUR-Anschaffungswert der
gesamten Swap-Kette übertragen, nicht der tatsächliche Preis des neu erhaltenen
Assets. Konkretes Beispiel: Bitpanda zeigte für eine BTC-Position einen
"Kaufpreis" von 157.586 € an — einen Wert, den BTC nie hatte.

**Bewusste Eingrenzung:** Diese Funktion bildet ausschließlich den **echten
Marktpreis** zum Kaufzeitpunkt ab — **keine** steuerliche Kostenbasis-Verfolgung
über Swap-Ketten. Das bleibt bei Bitpanda selbst (dort steuerlich korrekt
geführt) und ist für dieses Tool nicht relevant.

**Datenquelle:** `GET /v1/wallets/transactions` (Bitpanda, authentifiziert) liefert
für jede `buy`/`sell`-Transaktion den echten Marktpreis zum Zeitpunkt
(`trade.price`, EUR-denominiert) — auch für die Empfangs-/Verkaufsseite eines
Swaps, da beide Seiten zu echten Marktpreisen "gehandelt" werden. Interne
Bewegungen (Transfer/Staking/Gebühren) haben keinen Preis und werden ignoriert.

**Berechnung — gleitender Durchschnitt:** alle bepreisten Buy/Sell-Trades eines
Assets werden chronologisch verarbeitet — ein Kauf blendet in den bestehenden
Durchschnittspreis ein, ein Verkauf reduziert nur die Menge (der Durchschnitt der
verbleibenden Stücke bleibt unverändert).

**Ehrlichkeits-Regel (P-10):** nicht jede gehaltene Einheit stammt aus einem
bepreisten Trade — Staking-Gutschriften oder externe Einzahlungen haben keinen
Marktpreis. Diese Menge wird **nie stillschweigend mitgepreist**, sondern in der
Portfolio-Anzeige explizit als "⚠ unbepreist" ausgewiesen.

**Manueller Override:** für Bestände ohne (vollständige) Bitpanda-Handelshistorie
(Alt-Bestände, Excel-Import) kann im Portfolio-Tab per Doppelklick auf eine Zeile
ein manueller Einstandspreis eingetragen werden — hat dann **kompletten Vorrang**
vor dem automatisch berechneten Wert, sowohl in der Anzeige als auch im
KI-Kontext.

**App-Start- und Trigger-Verhalten:** kein automatischer Trigger beim App-Start
(gleiches Prinzip wie der Bestandsabgleich — braucht einen optionalen API-Key,
ist bewusst nutzergetrieben). Der Erstlauf holt die komplette Transaktionshistorie
(kann je nach Kontogröße bis zu einer Minute dauern, läuft threaded im
Hintergrund). Jeder weitere Lauf ist **inkrementell**: da Bitpanda Transaktionen
neueste-zuerst liefert, bricht die Abfrage früh ab, sobald bereits bekannte
Transaktionen erscheinen — nur echt neue Trades werden geladen und in den
bestehenden Durchschnitt eingeblendet.

**KI-Integration:** der effektive Einstandspreis und der daraus resultierende
Gewinn/Verlust in % fließen als niedrig gewichteter Kontext-Fakt in die
Signal-Pipeline ein (`haltung.einstandspreis_eur`/`gewinn_verlust_pct`, SYSTEM_PROMPT-
Regel 19) — relevant für die Halten/Verkaufen-Abwägung, aber **keine harte Regel**
und kein Ersatz für die Stop-Loss-/CRV-Pflicht (Z-2).

---

## 10. Strategie-Katalog (S-1 bis S-6)

Pro Asset wählbar, der Agent schlägt die zur Marktlage passende Strategie vor.

| ID | Name | Kern | Status |
|----|------|------|--------|
| S-1 | HODL / Core | langfristig halten, an starken Leveln nachkaufen | aktiv |
| S-2 | DCA | regelmäßige Käufe unabhängig vom Preis (kalenderbasiert) | aktiv |
| S-3 | Swing-Trading | Ein-/Ausstieg an Support/Resistance und Fibonacci | aktiv |
| S-4 | Trendfolge | Einstieg bei bestätigtem Trend, Trailing-Stop | aktiv |
| S-5 | Kapitalschutz | defensiv, hohe Cash-Quote, automatisch bei Drawdown | **nicht gebaut** — Platz „Risiko quer“, füllen nur durch eine gemessene Regel; Z-3-Mail mit Fakten-Zusatz in P3 (E-271, 16.12.2026) |
| S-6 | Hebel-Long | nur Long, strikt nach Risiko-Regeln | **deaktiviert** |

**Terminologie-Klarstellung (2026-07-12):** die gestaffelten Kauf-/Verkaufszonen
("mehrere Tranchen an unterschiedlichen Preiszonen") gehören fachlich zu **AZ-4**
("gestaffelt, nie all-in", siehe Kap. 4), **nicht** zu S-2 — S-2/DCA ist per
Definition kalenderbasiert ("regelmäßig", unabhängig vom Preis), während die
Tranchen-Funktion preiszonen-basiertes Scaling-in/Laddering ist. Der vormals hier
offene Punkt "keine echte Mehrfach-Tranchen-Unterstützung" ist damit über AZ-4
gelöst, siehe Kap. 4.

---

## 11. Wo diese Regeln im Code stehen (für Nachvollziehbarkeit)

- `Basisinfos/config.yaml` — alle einstellbaren Zahlen (Abschnitte `risiko`, `regime`, `antizyklisch`, `strategien`)
- `agent/krypto/risk_gate.py` — harte Durchsetzung von RM-1/2/4/5, Z-2 (CRV), Positionsgrößen-Clamp, Bitpanda-Veto
- `agent/krypto/regime.py` — RG-1 bis RG-3 (Regime-Bestimmung)
- `agent/krypto/anticyclic.py` — vereinfachte AZ-1-Heuristik
- `agent/krypto/analyst.py` — SYSTEM_PROMPT (alle Regeln, die der KI als Anweisung mitgegeben werden) + Schema-Validierung
- `agent/krypto/pipeline.py` — Reihenfolge R-5.0 bis R-5.11 (Orchestrierung)
- `scheduler/background.py` — alle automatischen Jobs (Abschnitt 6)
- `importer/bitpanda_sync.py`, `importer/excel_import.py` — manuelle Bestands-Abgleiche (Abschnitt 6)
- `agent/krypto/backward_tracking.py` — Signal-Ergebnis-Prüfung (Abschnitt 7, Selbstverifikations-Vision Schritt 2)
- `api/local_model.py` — lokale KI-Ebene, Architektur-Seam (Abschnitt 8, noch nicht aktiv)
- `importer/bitpanda_avg_cost.py`, `api/bitpanda.py::get_wallet_transactions()` — Einstandspreis aus Bitpanda-Trades (Abschnitt 9)
- `remote/server.py`, `remote/status.py` — Remote-Steuer-Seite (Abschnitt 13)
- `importer/bitpanda_avg_cost.py::compute_staked_quantities()` — aktuell gestakte Mengen (Abschnitt 14)
- `api/yfinance_client.py` — EUR-Umrechnung für USD-only-Aktien wie PLTR/VST (Abschnitt 14)
- `indicators/calculations.py::compute_btc_log_regression_risk()`/`compute_eth_log_regression_risk()`, `agent/krypto/regime.py::_boden_zielzone()`, `api/yfinance_history.py` — AZ-4 Baustein 2, Boden-Zielzone (Abschnitt 4)
- `agent/krypto/risk_gate.py::compute_cash_reserve_ziel()`, `agent/krypto/pipeline.py::_compute_cash_reserve_ziel_context()` — AZ-4 Baustein 3, Cash-Reserve-Ziel (Abschnitt 4)
- `agent/krypto/backtesting.py` — Backtesting-Engine, deterministische Regeln rückwirkend gegen `price_history_ohlc` (Abschnitt 7, Selbstverifikations-Vision Schritt 3 Vorbereitung)
- `agent/krypto/regime.py::get_last_known_regime_status()`, `agent/krypto/regelwerk_parameter.py`, `ui/regime_view.py` — Regime-Status + Parameter-Übersicht (Abschnitt 13, Remote-Karte + Desktop-Tab „Regime")

---

## 12. Betriebssicherheit — Systemstart, Fehlerbehandlung, wie du informiert wirst

**Zweck (2026-07-11, Nutzer-Wunsch):** vollständige, ehrliche Bestandsaufnahme —
was passiert beim Start automatisch, was brauchst du manuell, wie stabil sind
Scheduler und Agent wirklich, und auf welchem Weg erfährst du von einem Problem.
Wichtig für den geplanten 24/7-Betrieb am Notebook, wo du nicht ständig danebensitzt.

### Was beim Start passiert

| Schritt | Wann | Bei einem Fehler |
|---|---|---|
| Logging-Setup (Konsole + Logdatei) | immer | — |
| `.env`/`config.yaml` laden | immer | **Behoben (2026-07-12):** Try/Except → `logger.exception()` (landet garantiert in der Logdatei) + sichtbarer Fehlerdialog + sauberer Prozess-Abbruch (`sys.exit(1)`), statt eines stillen Absturzes |
| Datenbank initialisieren (`db.init_db`) | immer | **Behoben (2026-07-12):** gleiches Muster wie oben — Log + Dialog + `sys.exit(1)` |
| Bestände aus `Assets.xlsx` importieren | **nur beim allerersten Start** | **Behoben (2026-07-12), aber bewusst NICHT fatal:** Log + Dialog, die App startet trotzdem mit leeren Beständen weiter (Bestände lassen sich jederzeit über "Datei → Bestände aus Datei importieren…" nachholen) |
| Kurs-/OHLC-Historie erstbefüllen (CoinGecko/Kraken) | **nur beim allerersten Start** | Robust — jeder Asset-Abruf einzeln abgesichert, degradiert statt abzustürzen |
| Scheduler starten, Fenster öffnen | immer | — |

**Alle drei vormals ungeschützten Schritte sind jetzt abgesichert (2026-07-12,
`main.py::_show_startup_error()`).** Ein minimaler, versteckter Tk-Root zeigt
einen Fehlerdialog auch dann, wenn die eigentliche App-Hauptschleife noch gar
nicht läuft — wichtig, weil ein unbehandelter Python-Absturz sonst nur über
`sys.excepthook` auf `stderr` landet, **nicht** durch die `logging`-Handler
(die Logdatei bliebe sonst leer, egal wie gut sie eingerichtet ist). Config-
und DB-Fehler sind bewusst fatal (App kann ohne beides nicht sinnvoll
weiterlaufen), der Erstimport-Fehler bewusst nicht (fehlende Bestände sind
jederzeit nachholbar). Live gegen drei simulierte Fehlerfälle verifiziert
(fehlende `config.yaml`, beschädigte DB, fehlgeschlagener Erstimport) — in
allen drei Fällen landete der volle Traceback garantiert in der Logdatei.

### Was tun bei einem Fehler — Schritt für Schritt

Diese Anleitung ist für den Fall gedacht, dass die App nicht wie erwartet
hochfährt oder sich merkwürdig verhält — besonders relevant am 24/7-Notebook,
wo niemand direkt danebensitzt. Für jedes Szenario: woran du es erkennst, und
was du konkret manuell tun musst.

**1. App startet gar nicht, kein Fenster erscheint, dafür ein Fehlerdialog
("TradingInfoTool - Start fehlgeschlagen")**

Das ist ein **fataler** Config- oder Datenbank-Fehler (siehe Tabelle oben).
Die App hat sich bewusst sauber beendet, statt mit kaputtem Zustand
weiterzulaufen.
- Dialogtext lesen — er nennt bereits, ob es an `Basisinfos/config.yaml` oder
  an der Datenbank liegt, plus die eigentliche Python-Fehlermeldung.
- **Bei Config-Fehler:** `Basisinfos/config.yaml` öffnen (Texteditor genügt)
  und auf offensichtliche Syntaxfehler prüfen (fehlende Doppelpunkte,
  falsche Einrückung — YAML ist einrückungsempfindlich). Am einfachsten:
  letzte funktionierende Version aus dem Git-Verlauf vergleichen
  (`git log -- Basisinfos/config.yaml`, dann `git diff <commit> --
  Basisinfos/config.yaml`).
- **Bei DB-Fehler:** meist eine beschädigte/nicht lesbare
  `data/tradinginfotool.db`. **Nicht selbst reparieren versuchen** — stattdessen
  die Datei umbenennen (z. B. `tradinginfotool.db.defekt`) und die App erneut
  starten. Sie legt beim nächsten Start automatisch eine neue, leere Datenbank
  an (`db.init_db()`); Bestände lässt sich danach über "Datei → Bestände aus
  Datei importieren…" neu einspielen (historische Signale/Kursverlauf sind
  dann allerdings weg — falls die alte Datei noch gebraucht wird, vor dem
  Umbenennen eine Kopie sichern).
- Nach der Korrektur: App neu starten. Kommt derselbe Dialog wieder, Logdatei
  prüfen (siehe Punkt 4) für den vollen Traceback.

**2. App startet, aber ein Dialog "Erstimport fehlgeschlagen" erscheint**

Nur beim allerersten Start relevant (leere Datenbank). **Nicht fatal** — die
App läuft danach normal weiter, nur ohne importierte Bestände.
- Meist liegt es daran, dass `Basisinfos/Assets.xlsx` fehlt, das falsche
  Format hat, oder gerade in Excel geöffnet ist (Datei dann gesperrt).
  Excel schließen bzw. die Datei an den richtigen Ort legen.
- Import manuell nachholen: Menü "Datei → Bestände aus Datei importieren…" —
  identischer Code wie beim automatischen Erstimport, kein Unterschied im
  Ergebnis.

**3. Ein einzelner Scheduler-Job hängt (z. B. "Preise aktualisieren" läuft
seit über 10 Minuten, obwohl das normal Sekunden dauert)**

Am einfachsten über die Remote-Steuer-Seite (Abschnitt 13) zu erkennen ("läuft
seit X Min") und zu beheben — funktioniert aber auch ohne Remote-Zugriff:
- **Mit Remote-Zugriff (Handy/Tailscale):** Seite öffnen, "Zurücksetzen"-Button
  nutzen. Wichtig: das gibt nur die interne Sperre frei, ein neuer Versuch wird
  danach möglich — der ursprünglich hängende Vorgang im Hintergrund wird dadurch
  nicht zwangsläufig beendet.
- **Ohne Remote-Zugriff, direkt am Notebook:** App komplett beenden (Fenster
  schließen oder über den Task-Manager den `python`-Prozess beenden) und neu
  starten. Der Scheduler baut beim Start alle Sperren neu auf — ein Neustart
  behebt einen hängenden Job also immer zuverlässig, auch ohne den
  "Zurücksetzen"-Button.
- Einzelne Jobs schlagen normalerweise nicht dauerhaft fehl, sondern laufen im
  nächsten Takt automatisch wieder an (siehe "Scheduler-Jobs" unten) — ein
  manueller Eingriff ist nur bei einem echten Hänger nötig, nicht bei einem
  einzelnen fehlgeschlagenen Lauf.

**4. Logdatei finden und lesen**

Weg für alle Fälle, die keinen sichtbaren Dialog auslösen (z. B. ein
fehlgeschlagener einzelner Scheduler-Job):
- Pfad: `data/tradinginfotool.log` im Installationsordner (rotierend, max.
  3 × 5 MB — bei Bedarf existieren `tradinginfotool.log.1`, `.2`, `.3` mit
  älteren Einträgen).
- Mit einem normalen Texteditor öffnen (Editor, Notepad++, VS Code). Suche
  nach `ERROR` oder `Traceback`, um Fehler schnell zu finden — jede Zeile hat
  Zeitstempel + Modulname, um sie zeitlich einzuordnen.
- Seit 2026-07-11 zeigt die Remote-Steuer-Seite (Abschnitt 13) zusätzlich die
  letzten Fehlerzeilen direkt an, ohne die Datei selbst öffnen zu müssen.

**5. App war lange offline (Notebook aus, Update, Reise) — was beim nächsten
Start zu erwarten ist**

Siehe die eigene Auswertung dazu direkt im Anschluss ("Verhalten nach
längerer Downtime").

### Verhalten nach längerer Downtime (2026-07-12, Nutzer-Frage, geprüft)

**Frage:** Funktioniert/aktualisiert sich die App beim nächsten Start korrekt,
wenn sie längere Zeit nicht gelaufen ist?

**Kurz:** Ja — inklusive der Kurs-/OHLC-Historie, seit dem staleness-bewussten
Sofort-Trigger (siehe unten, ebenfalls 2026-07-12 umgesetzt).

Kein Job "merkt sich" eine verpasste Downtime im Sinne eines Nachhol-Zählers —
APScheduler nutzt einen reinen In-Memory-Job-Store, der beim Neustart verworfen
wird. Jeder Job verhält sich beim nächsten Start so, als wäre er neu:

| Job | Verhalten beim nächsten Start, unabhängig von der Downtime-Dauer |
|---|---|
| Kryptopreise, Aktien/ETF/Rohstoff-Preise | **Behoben (2026-07-12):** sofortiger erster Lauf direkt nach dem Start (`next_run_time=jetzt`), kein Warten mehr auf ein volles Intervall |
| Bitpanda-Cash-Sync | War bereits seit 2026-07-11 sofort (`next_run_time=jetzt`) |
| Kurs-/OHLC-Historie (für Indikatoren wie EMA-200) | **Behoben (2026-07-12), staleness-bewusst:** kein bedingungsloser Sofort-Lauf bei jedem Neustart, sondern nur, wenn die Daten tatsächlich veraltet sind (`_history_data_is_stale()`/`_ohlc_data_is_stale()`, `scheduler/background.py`) — prüft beim Scheduler-Aufbau je Asset das letzte Datum gegen `HISTORY_STALE_THRESHOLD_DAYS` (2 Tage). War die App z. B. eine Woche offline, läuft der Refresh sofort; nach einem kurzen Neustart (Daten noch frisch) wartet er wie gehabt bis zum nächsten 24-Std.-Takt |
| Marktscan, Backward-Tracking | Feste Cron-Uhrzeiten (04:00/16:00 bzw. 06:00) — kein Nachhol-Mechanismus nötig, der nächste reguläre Termin reicht, kein API-Kontingent-Risiko |

**Warum kein bedingungsloses "sofort" wie bei den Preisen:** anders als der
günstige Einzel-Preisabruf wäre ein bedingungsloser sofortiger Historie-/OHLC-
Lauf bei *jedem* Neustart (auch nach einem kurzen Absturz oder einem gewollten
Neustart nach 5 Minuten) ein vollständiger Asset-Refresh — unnötiger Verbrauch
von CoinGecko-/Kraken-API-Kontingent ohne echten Nutzen. Der staleness-bewusste
Trigger löst das: er prüft vor dem Scheduler-Start je Asset (mit
CoinGecko-ID bzw. Kraken-Listing) das letzte gespeicherte Datum und löst nur
dann sofort aus, wenn mindestens ein Asset tatsächlich veraltet ist — schlägt
der Check selbst fehl (z. B. DB-Problem), ist der sichere Default kein
Sofort-Lauf (P-10). Live gegen drei Szenarien verifiziert (frische Daten,
5 Tage alte Daten, leere Datenbank) — dabei auch eine Falle in APScheduler
selbst gefunden: `next_run_time=None` bedeutet NICHT "normal aus dem
Trigger berechnen", sondern legt den Job dauerhaft ohne nächsten Lauf an (er
würde nie mehr laufen) — das kwarg muss bei "nicht veraltet" deshalb komplett
weggelassen werden, nicht auf `None` gesetzt werden.

**In der Zwischenzeit erkennbar:** die Watchlist/Portfolio-Ansicht markiert
veraltete Preise/Historie ohnehin farblich (⚠, siehe "Wie du aktuell von einem
Problem erfährst" unten) — die Staleness-Anzeige selbst funktioniert nach
jeder Downtime-Länge korrekt, sie zeigt nur an, dass es bis zu 24 Std. dauern
kann, bis die Warnung von selbst verschwindet.

Ein einmaliger Ersteinrichtungs-Sonderfall bleibt unverändert bestehen: die
Kurs-/OHLC-**Erstbefüllung** (`is_history_first_run()`/`is_ohlc_first_run()`)
läuft nur exakt einmal im Leben der Datenbank, unabhängig von jeder späteren
Downtime — das ist beabsichtigt (danach übernehmen die 24-Std.-Jobs), betrifft
also nicht das oben beschriebene Downtime-Verhalten.

### Scheduler-Jobs — wie stabil sie wirklich sind

Jeder der sechs automatischen Jobs (Abschnitt 6) hat sein **eigenes**
Try/Except (`logger.exception(...)`, Verbindung wird im `finally` geschlossen) —
**kein** Job bleibt bei einem Fehler "hängen", jeder läuft beim nächsten Takt
automatisch wieder an, egal wie oft er vorher fehlgeschlagen ist. Zusätzlich gibt
es einen globalen Fehler-Listener (`EVENT_JOB_ERROR`/`EVENT_JOB_MISSED`) als
zweite Verteidigungslinie, falls doch etwas bis zum Scheduler selbst durchschlägt.
**Job-Ausfall-Backoff — ERLEDIGT (2026-07-12).** Die drei häufig getakteten
Jobs (`refresh_prices`, `refresh_securities_prices`, `bitpanda_holdings` — je
15/15/30 Min. Normal-Takt) verdoppeln ab dem zweiten Fehlschlag in Folge das
Intervall bis zum nächsten Versuch (`_record_job_failure_for_backoff()` in
`scheduler/background.py`, verschiebt `next_run_time` per
`scheduler.modify_job()`), gedeckelt auf 4 Std. Ein erfolgreicher Lauf setzt
den Zähler zurück (`_record_job_success_for_backoff()`) — APScheduler's
`IntervalTrigger` rechnet den Normal-Takt danach automatisch ab dem
tatsächlichen letzten Lauf weiter, kein manueller Reset des nächsten
Laufzeitpunkts nötig (live gegen eine echte `BackgroundScheduler`-Instanz
verifiziert). Die beiden 24-Std.-Jobs (Historie/OHLC) und die
Cron-getakteten Jobs (Marktscan/Backward-Tracking) bewusst OHNE Backoff — ihr
Normal-Takt ist bereits so groß, dass ein zusätzliches Backoff keinen
nennenswerten Nutzen hätte.

### Wie du aktuell von einem Problem erfährst

- **Logdatei** (`data/tradinginfotool.log`, rotierend, 5 MB × 3) ist der einzige
  vollständige Weg — aktuell **kein Menüpunkt**, der sie dir öffnet, du müsstest
  den Installationsordner kennen.
- **Indirekt, verzögert:** Watchlist/Portfolio/Charts markieren Zeilen farblich
  als "veraltet" (⚠), wenn Preise seit 30 Minuten bzw. Historie seit 2 Tagen nicht
  aktualisiert wurde — aber nur für genau diese beiden Datenarten, nicht für
  Marktscan- oder Backward-Tracking-Fehlschläge.
- **Bei manuellen Aktionen** (Bitpanda-Sync, Einstandspreise berechnen, Signal
  berechnen) siehst du Fehler direkt in der Oberfläche (Popup bzw. Status-Zeile).
  Ausnahme: "Bestände neu importieren"/"aus Datei importieren" haben **kein**
  Try/Except — ein Fehler landet nur auf der Konsole, ohne Popup und ohne
  Logeintrag.
- **E-Mail-Benachrichtigung — ERLEDIGT (U-8, 2026-07-12).** Siehe eigener
  Abschnitt unten für Details.

### E-Mail-Benachrichtigung (U-8, 2026-07-12)

**Zweck:** die App läuft künftig auf dem 24/7-Notebook ohne ständige
Beaufsichtigung — bisher war der einzige Weg, von einem Problem zu erfahren,
aktiv in die Logdatei oder auf die Remote-Steuer-Seite (Abschnitt 13) zu
schauen. E-Mail schließt diese Lücke passiv: die App meldet sich selbst.

**Technisch:** neues Modul `api/email_notify.py`, `smtplib` +
`email.mime.text` (Python-Standardbibliothek, keine neue Abhängigkeit).
Gmail bewusst fest verdrahtet (`smtp.gmail.com:587`, STARTTLS) statt
konfigurierbarem SMTP-Host — die konzeptionelle Vorentscheidung (2026-07-11)
war ein eigener, separat angelegter **"Robot"-Gmail-Account** mit
App-Passwort, nicht der Hauptaccount des Nutzers: das App-Passwort ist ein
dauerhafter, programmatischer Zugriffsschlüssel zur gesamten Mailbox, der
auf dem 24/7-Notebook liegt — ein separates Konto begrenzt den Schaden im
Fall eines Leaks auf diesen einen Kanal. `GMAIL_ABSENDER_ADRESSE`/
`GMAIL_APP_PASSWORT` in `.env` (P-8: fehlen beide, bleibt die Funktion
komplett deaktiviert, kein Fehler, nur ein Info-Log — Kernfunktionen dürfen
nie von einem optionalen Benachrichtigungs-Kanal abhängen).

**Zwei Auslöser-Pfade, bewusst beide verdrahtet:** beim Durcharbeiten des
Scheduler-Codes zeigte sich, dass der bereits bestehende
`EVENT_JOB_ERROR`/`EVENT_JOB_MISSED`-Listener (`_log_job_event()`) nur bei
unbehandelten Bugs im Job-Wrapper selbst feuert. Der weitaus häufigere
Realfall — eine externe API (Groq/CoinGecko/Bitpanda) ist über Stunden nicht
erreichbar — wird von jedem der sieben `*_job()` bereits INTERN in seinem
eigenen `except Exception:`-Block abgefangen und geloggt, ohne den Listener
je zu erreichen. Eine E-Mail nur am Listener aufzuhängen hätte also genau
den Fall verpasst, um den es eigentlich geht. Deshalb ruft sowohl
`_log_job_event()` als auch jede der sieben Job-Funktionen denselben
gemeinsamen Helper `_notify_job_failure(job_id, fehler_text)` auf.

**Cooldown gegen Postfach-Spam:** `_notify_job_failure()` merkt sich pro
`job_id` den Zeitpunkt der letzten gesendeten Mail
(`_last_failure_email_sent`-Dict) und unterdrückt weitere Mails innerhalb von
`config.yaml benachrichtigung.email.job_ausfall_cooldown_minuten` (Start: 60)
— ein mehrstündiger oder mehrtägiger Ausfall erzeugt so höchstens eine Mail
pro Stunde statt eine pro fehlgeschlagenem Lauf.

**Start-Fehler:** an den zwei echten fatalen Stellen verdrahtet
(Watchlist-Laden, `db.init_db()` — siehe "Betriebssicherheit" oben), NICHT
beim allerersten Config-Lade-Fehler (Empfänger-Adresse kommt selbst aus
`config.yaml`, an der Stelle noch unbekannt) und NICHT beim nicht-fatalen
Erstimport-Fehler (einmaliges Ereignis, typischerweise während der Nutzer
ohnehin am Rechner sitzt). Dialog + Logdatei bleiben in jedem Fall die
primäre Absicherung — die E-Mail ist ein zusätzlicher, best-effort Kanal
obendrauf, ein Versandfehler (z. B. fehlendes App-Passwort) wird von
`send_notification_email()` selbst abgefangen und blockiert nichts (P-10).

Auch keine "Ausfall-Streak"-Zählung (z. B. erst nach 3x in Folge alarmieren)
— der Cooldown allein gilt als ausreichender Spam-Schutz für Job-Ausfälle.

### Marktscan-Kaufkandidaten-Mails (MS-1b, 2026-07-12)

Direkter Folgeschritt zu U-8, nutzt dieselbe E-Mail-Infrastruktur
(`api/email_notify.py`) wieder: findet ein Marktscan-Lauf (`marktscan_job()`,
2x täglich, 04:00/16:00) mindestens einen echten Kaufkandidaten
(`einstufung == "kaufkandidat"`), verschickt `_notify_marktscan_kaufkandidaten()`
in `scheduler/background.py` **eine gebündelte E-Mail** mit allen
Kaufkandidaten des Laufs (Symbol, Score, Tier, Einstufungs-Begründung, plus
KI-Kurzbegründung falls `marktscan.groq_automatisch_kaufkandidaten` aktiv
ist und Groq bereits automatisch dazu befragt wurde) — kein separater Mail
pro Kandidat. Schalter: `config.yaml marktscan.benachrichtigung_email`
(zusätzlich zum globalen `benachrichtigung.email.aktiv`).

**Bewusst OHNE Cooldown**, anders als bei Job-Ausfällen: ein wiederholt
gemeldeter Kaufkandidat ist keine Spam-Situation, sondern eine weiterhin
gültige Kauf-Chance — der Scan läuft ohnehin nur 2x täglich, und bereits vom
Nutzer entschiedene Kandidaten (verworfen/übernommen) tauchen wegen der
bestehenden Duplikat-Prüfung (`marktscan.py::_duplicate_should_skip()`)
gar nicht erst erneut auf. Eigener try/except um den gesamten
E-Mail-Versand (P-10) — ein Fehler beim Mailen darf einen erfolgreich
abgeschlossenen Marktscan-Lauf nicht nachträglich als "fehlgeschlagen"
markieren.

### Empfehlungs-E-Mails bei Spot-/Hebel-Signalen (2026-07-14)

**Zweck:** U-8 war ursprünglich als "Desktop-Benachrichtigungen bei neuen
Signalen" gedacht (Spezifikation), umgesetzt wurde zunächst bewusst nur der
schmalere Job-Ausfall-/Marktscan-Kandidaten-Teil — die eigentlichen
Kauf-/Verkauf-Empfehlungen selbst lösten bislang **keine** E-Mail aus. Da der
Nutzer selten am Notebook ist und die tatsächliche Umsetzung ohnehin manuell
über die Bitpanda-App erfolgt (P-7, Advisory-only), schließt dies die Lücke:
jede **handlungsrelevante** Spot- oder Hebel-Empfehlung löst jetzt eine
eigene E-Mail aus.

**Handlungsrelevant heißt:** alle Aktionen außer HALTEN (Spot:
KAUFEN/VERKAUFEN/TAUSCHEN/NACHKAUFEN; Hebel: ERÖFFNEN/NACHKAUFEN/
HEBEL_ERHÖHEN/HEBEL_SENKEN/TEILVERKAUF/SCHLIESSEN). HALTEN — der weitaus
häufigste Fall — löst bewusst **nie** eine Mail aus, sonst würde die
Mailflut kontraproduktiv.

**Nur automatische Läufe, keine manuellen Klicks:** die E-Mail wird direkt
im Budget-Allocator-Pfad (`hebel_screening_job()`, 15-Min-Takt) ausgelöst,
NICHT wenn du selbst im Signale-/Hebel-Tab manuell "Signal berechnen"/"Jetzt
analysieren" klickst — dann siehst du das Ergebnis ja bereits live vor dir,
eine zusätzliche Mail wäre redundant. Gleiches Prinzip wie bei MS-1b (auch
dort löst nur der automatische `marktscan_job()`-Lauf eine Mail aus, nicht
der manuelle "Kaufkandidaten aktualisieren"-Button).

**Bitpanda-Listing-Filter (Schalter im Menü "Benachrichtigungen"):**
"E-Mail-Empfehlungen nur für Bitpanda-gelistete Assets", Standard AN — da
die Ausführung ohnehin nur über die Bitpanda-App erfolgt, wäre eine
Empfehlung für ein dort nicht gelistetes Asset nicht direkt umsetzbar.
Anders als Dark Mode **sofort wirksam ohne Neustart** (in
`data/settings.json`, wird erst beim tatsächlichen Mailversand gelesen).
Schlägt der Bitpanda-Listing-Abruf fehl, wird bewusst NICHT blockiert
(P-10: lieber eine Mail zu viel als eine verlorene Empfehlung).

**Schalter:** `config.yaml benachrichtigung.email.empfehlungen_aktiv`
(zusätzlich zum globalen `benachrichtigung.email.aktiv`, gleiches Muster
wie `marktscan.benachrichtigung_email` bei MS-1b).

**Bewusst zurückgestellt:** eine gebündelte Tages-/Wochen-Zusammenfassung
mit Performance-Rückblick (Backward-Tracking, `agent/krypto/
backward_tracking.py`) wäre reizvoll, aber die Datenlage ist aktuell noch
zu dünn für eine aussagekräftige Auswertung (Stand 2026-07-14: von 30
Signalen haben 25 den Status "nicht_anwendbar", 0 haben tatsächlich
Take-Profit/Stop-Loss erreicht) — wird revisitiert, sobald mehr echte
Outcome-Daten vorliegen. Außerdem gilt Backward-Tracking bisher NUR für
Spot-Signale, nicht für Hebel.

### Cerebras-Stunden-Rate-Limit + manueller Signale-Fallback (2026-07-14)

**Realer Vorfall am Notebook:** an einem Tag mit ungewöhnlich hoher Auslastung
(komplette Hebel-Roadmap live entwickelt+getestet, plus normaler 15-Min-Takt)
fiel Groqs Tageskontingent nachmittags komplett aus (jeder Call schlug fehl —
erwartetes Verhalten, `taegliches_budget_gesamt: 15` ist ja an Groqs realer
Kapazität ausgerichtet). Dadurch musste **Cerebras faktisch die gesamte
restliche Tageslast tragen statt nur gelegentlichen Überlauf** — und geriet
dabei selbst in echte 429-Fehler, obwohl das Tageskontingent (~166 Calls/Tag)
bei Weitem nicht ausgeschöpft war.

**Ursache gefunden:** der Cerebras-Rate-Limiter (`api/cerebras.py`) schützte
bisher nur vor dem 5-Anfragen/Minute-Limit, nicht vor dem separaten,
ebenfalls per API-Headern bestätigten 150-Anfragen/Stunde-Limit. Bei
nachhaltig ~4 Anfragen/Min (unser eigener Minuten-Puffer) kommt man auf
240/Std. — weit über der echten Stunden-Grenze. Solange Cerebras nur
gelegentlich einspringt, fällt das nie auf; sobald es aber (wie an diesem
Tag) zur Hauptlast wird, greift die Lücke.

**Fix:** `CerebrasClient._respect_rate_limit()` hat jetzt **zwei** parallele
Sliding-Windows (Minute UND Stunde, `RATE_LIMIT_PER_HOUR = 140`, Puffer unter
dem echten 150/Std.-Limit) — analog zum bestehenden Minuten-Fenster. Gilt
automatisch für alle Aufrufer (Budget-Allocator, Hebel-Tab-Button, Marktscan-
Writeups), da alle dieselbe `CerebrasClient`-Instanz aus `main.py` teilen.

**Zweiter, dabei gefundener Fund:** sowohl der manuelle "Signal berechnen"-
Button als auch der Batch-Button ("Fällige Signale jetzt berechnen") im
Signale-Tab hatten — anders als der Hebel-Tab's "Jetzt analysieren"-Button
und der automatische Budget-Allocator — **gar keinen Cerebras-Fallback**,
ein Rest aus der Zeit vor Cerebras (Phase 4). Ein manueller Klick brach
dadurch hart mit dem rohen Groq-429-Fehler ab, selbst wenn Cerebras noch
Kapazität gehabt hätte. Beide jetzt nachgezogen (`ui/signals_view.py::
_run_pipeline()` und `agent/krypto/signal_batch.py::run_signal_batch()`,
identisches Groq-dann-Cerebras-Muster wie im Hebel-Tab — beim Batch **pro
Asset einzeln entschieden**, kein gemeinsamer "Groq ist heute tot"-
Kurzschluss für den ganzen Lauf). Damit haben jetzt alle drei manuellen
KI-Auslöser (Einzel-Klick, Batch, Hebel) sowie der automatische Allocator
denselben Fallback — volle Konsistenz.

**Wichtig zu wissen:** wenn bei einem Kandidaten sowohl Groq als auch
Cerebras scheitern, wird in diesem Zyklus einfach nichts geschrieben (auch
kein HALTEN-Platzhalter) — kein dauerhafter Datenverlust, der Kandidat gilt
weiterhin als "fällig" und wird beim nächsten 15-Min-Zyklus automatisch
erneut versucht. Die Konsequenz ist Verzögerung, nicht Verlust.

### Gemini als dritte Fallback-Stufe + echte Tages-Zähler (2026-07-14)

**Qualitätsvergleich Groq/Cerebras/Gemini** (zwei echte Testrunden gegen
dieselben Assets) ergab: Gemini liefert am vollständigsten (immer Entry/
Stop/Take-Zonen, auch bei HALTEN), hat aber einen echten Halluzinations-Fund
(ETH-spezifischer Text tauchte in einer SEI-Analyse auf). Cerebras war 2/2
mal aggressiver als der Konsens der anderen beiden. Ohne Backward-Tracking-
Historie lässt sich die Reihenfolge nicht weiter optimieren — Gemini wird
deshalb als **dritte, letzte Stufe** ergänzt: **Groq → Cerebras → Gemini**,
nach Reife/Vertrauen sortiert, nicht nach roher Kapazität (Gemini hätte mit
Abstand die größte Kapazität, ist aber am wenigsten erprobt).

**Halluzinations-Absicherung:** eine neue Prüfung
(`agent/krypto/analyst.py::_pruefe_kreuzkontamination()`, identisch in
`hebel_analyst.py`) erkennt, wenn eine Antwort für ein Nicht-BTC/ETH-Asset
den Begriff "Boden-Zielzone" erwähnt — dieses Feature wird im Facts-JSON
NUR für BTC/ETH überhaupt mitgeschickt, jede Erwähnung bei einem anderen
Symbol ist also garantiert erfunden. Löst automatisch denselben Retry aus
wie kaputtes JSON (Korrektur-Hinweis ans Modell). Bewusst nur dieser eine,
konkret beobachtete Begriff — ein breiterer "andere Symbole erwähnt"-Filter
hätte legitime Vergleiche ("ähnlich wie bei BTC") fälschlich abgewiesen.

**Echter Tages-Zähler-Fix (Kern-Prinzip: "eine KI darf nicht durch einen
eigenen Buchführungsfehler sterben"):** Cerebras' bisheriger "Tagesbudget"-
Zähler war eine lokale Variable, die bei **jedem** 15-Min-Lauf auf 0
zurückgesetzt wurde — da ein einzelner Lauf maximal `taegliches_budget_
gesamt` (~15) Kandidaten verarbeitet, konnte die 60er-Grenze nie erreicht
werden, die Tagesobergrenze wirkte also nie wirklich. Neue Funktion
`database/db.py::count_real_llm_calls_today_by_provider()` zählt jetzt
**echt** über alle drei Tiers (Hebel/Spot/Marktscan-Tabellen) hinweg, seit
Mitternacht UTC — dafür bekam `marktscan_candidates` eine neue `llm_model`-
Spalte (fehlte bisher als einzige der drei Tabellen). Gilt jetzt genauso für
Gemini (`gemini_taegliches_budget: 200`, config.yaml) wie für Cerebras.

**Integration:** wie beim Cerebras-Fix an allen vier Stellen ergänzt (Budget-
Allocator automatisch, Hebel-Tab-Button, Signale-Einzel-Button, Signale-
Batch-Button) — volle Konsistenz. `GEMINI_API_KEY` optional (P-8), ohne Key
bleibt die Kette bei Groq→Cerebras wie zuvor.

### Agent-Pipeline ("Signal berechnen") im Detail

Zwei unterschiedliche Fehlerklassen: **(a) Groq liefert ungültiges/kaputtes JSON**
— sauberer, automatischer Fallback auf HALTEN mit erklärendem Grund, kein Absturz,
Signal wird trotzdem gespeichert. **(b) Echter Netzwerkausfall von Groq selbst**
(Server down, Timeout) — **kein** Fallback, der rohe Fehlertext erscheint in der
Status-Zeile, es wird nichts gespeichert. Ausfälle aller anderen Datenquellen
innerhalb der Pipeline (CoinGecko/Kraken/FRED/Bitpanda-Listing) sind dagegen
durchgehend nach dem P-10-Prinzip abgesichert — ein Ausfall degradiert nur den
jeweiligen Fakt auf `null`, ohne die Pipeline abzubrechen.

### Watchdog + Tray-Monitor (2026-07-13) — sichtbarer Status, einfacher Start/Stop

**Auslöser:** Am 24/7-Notebook war die GUI über Nacht verschwunden, während
Scheduler und Agent im Hintergrund unbeeindruckt weiterliefen — **kein
einziger Fehler** stand in `data/tradinginfotool.log`. Da `main.py`s
`finally: bg_scheduler.shutdown(...)` direkt nach `app.mainloop()` läuft, hätte
ein echter Absturz auch den Scheduler mit heruntergefahren. Die wahrscheinlichere
Erklärung: der Tk-Mainloop ist eingefroren/unsichtbar geworden (Display-Sleep,
Tcl-Hänger o. ä.), und eventuelle Fehlerausgaben landeten im Leeren, weil beim
Start per Verknüpfung keine Konsole angehängt ist (Tkinters Standard-Callback-
Exception-Handling schreibt nur nach `stderr`).

**Bewusst KEIN Windows-Service mit Auto-Restart** (Nutzer-Entscheidung): ein
kaputter Auto-Restart-Loop wäre selbst ein stilles Fehlerbild, der Mensch soll
in der Schleife bleiben. Stattdessen: ein separater **Watchdog-Prozess**
(`monitor/watchdog.py`), der `main.py` als Kindprozess startet und unabhängig
davon überwacht — ein Tray-Icon im selben Prozess wie ein hängender Tk-Mainloop
wäre im schlimmsten Fall selbst mitbetroffen.

**Funktionsweise:**
- `ui/app.py::_poll_prices()` (bestehender 3-Sekunden-Tick) schreibt bei jedem
  Durchlauf einen Zeitstempel nach `data/gui_heartbeat.txt` — feuert nur, wenn
  der Tk-Event-Loop tatsächlich pumpt, beweist also "Fenster reagiert" statt
  nur "Prozess existiert".
- `TradingInfoToolApp.report_callback_exception()` routet Tk-Callback-
  Exceptions zusätzlich durch `logging` (landet in `tradinginfotool.log`).
- Der Watchdog startet `main.py` per `subprocess.Popen(..., stdout=crash_log,
  stderr=crash_log)` — alle bisher unsichtbaren Ausgaben landen jetzt in
  `data/watchdog_crash.log` (append, einfache 2-MB-Größenbremse statt echter
  Rotation).
- **Tray-Icon-Farben:** grau = startet gerade (erste 60s nach Spawn) /
  🟢 grün = läuft normal / 🟡 gelb = Heartbeat seit >30s veraltet (möglicher
  Hänger, Prozess aber noch da) / 🔴 rot = Prozess beendet.
- **Tray-Menü (Rechtsklick):** "Fenster anzeigen" (holt das bestehende
  Tk-Fenster per Windows-API in den Vordergrund, OHNE `main.py` neu zu
  starten — passt zum Fall "Fenster nur unsichtbar/minimiert/verschoben",
  fällt auf einen echten Neustart zurück, falls kein Fenster-Handle mehr
  gefunden wird), "Status-Details" (öffnet die bestehende Remote-Steuer-Seite,
  Abschnitt 13, lokal auf `127.0.0.1:8765`), "Neu starten" (beendet + startet
  `main.py` komplett neu, für einen echten Absturz/Hänger), "Beenden"
  (beendet `main.py` und den Watchdog selbst).
- **Stop-Mechanismus bewusst einfach gehalten:** `terminate()` (kein
  Graceful-Shutdown-Signal) — vertretbar, da die App durchgängig
  Connection-per-Call statt langlebiger DB-Transaktionen nutzt.
- Einfache PID-Datei (`data/watchdog.pid`) verhindert einen versehentlichen
  zweiten Start (zwei `main.py`-Instanzen würden sich um dieselbe SQLite-Datei
  und Port 8765 streiten).
- ⚠️ **Betriebsregel Neustart (08.10.2026):** Die App **nicht zwischen Minute 03 und 15** einer Stunde beenden oder neu starten. Dann laufen Nachlader (:05), REGEL0-Stundenlauf (eigener Prozess) und Mailversand (~:10).
  - Am 08.10. 09:06 Ortszeit beendete ein Neustart den laufenden REGEL0-Lauf; die Stunde fehlte im Lauf-Protokoll.
  - Die Stunde geht nicht verloren: Der nächste Lauf rechnet sie als *endgültig*, dazu kommt N-1 (bis 3 h nachholen).
  - Ein Schalter-Signal dieser Stunde käme aber rund eine Stunde später als gemessen.
- ⚠️ **Hebelführung echter Positionen (H15, 09.10.2026, E-88):**
  - Seit dem Halt der Rollen-Kette (05.10.) bekamen echte Hebelpositionen **keine** Führung und keine Warnung, weil die Führung nur in der Kette verdrahtet war.
  - Jetzt prüft der Abgleich-Lauf alle 15 min jede offene Position.
  - **Bei weniger als 15 % Abstand zwischen Kurs und geschätzter Liquidation kommt eine Mail** (*Hebelfuehrung: LIQUIDATION NAHE …*), bei 10 % und 5 % sofort erneut, dieselbe Stufe höchstens einmal am Tag. Dazu kommt *LIQUIDATION ERREICHT*.
  - Die Mail nennt Einstand, Kurs mit Stand, Liquidation, Abstand, Finanzierung. Die Entscheidung (nachschießen, Hebel senken, schließen) liegt bei dir; das System handelt nicht.
  - Schalter `hebelfuehrung_aktiv`, Schwelle `liquidations_warnung_abstand` in `Basisinfos/regel0_betrieb.yaml`.
  - **Handlung vor Warnung** (E-92, ab 09.10. abends): Ist der Widerlegungspreis erreicht (SCHLIESSEN) oder liegt die Liquidation vor dem Stop (HEBEL SENKEN mit Nachschussbetrag), steht **diese** Empfehlung oben. Die Warnstufe bleibt im Grund, und eine tiefere Stufe ist trotzdem eine neue Meldung. HALTEN und STOP NACHZIEHEN verdrängen die Warnung nicht.
  - Bei 5x liegt die Liquidation schon bei der Eröffnung rund 12 % unter dem Kurs. Eine 5x-Position meldet sich deshalb sofort mit Stufe 15 % (ETH am 09.10.).
- ⚠️ **Bitpanda-Bestandsabgleich: Spot und Hebel getrennt (09.10.2026, E-93):**
  - Bei einer offenen Hebelposition führt Bitpanda in der Portfolio-Übersicht für dasselbe Asset **zwei Zeilen** (Spot und Hebel) ohne Kennzeichen. Bis 09.10. las der Abgleich nur eine davon, daher die Mails *„Bestand passt nicht zusammen“* für BTC und EURCV.
  - Jetzt wird jede Zeile **über die Menge** zugeordnet: Spot = frei + gestakt, Hebel = Hebel-Wallets und Hebel-Kredit (EURCV negativ).
  - In den Spot-Bestand kommt **nur der Spot-Teil**; der Hebel gehört zu den Hebelpositionen.
  - Passt keine Zuordnung, bleibt der alte Stand und die Mail nennt Spot, Hebel und alle Zeilen.
  - **Gestakte Bestände sind normale Spot-Positionen** (im System `staked_quantity`). Nur bei **ETH** dauert das Entstaken einige Tage — eine Verkaufshandlung muss das nennen.
- ⚠️ **Korrektur 08.10.2026 – Geister-Watchdogs** (Befund NB: 40 Watchdog-Prozesse seit 20.09.):
  - Ursache: `pystray.Icon.stop()` setzt `icon.visible` **nicht** auf False. Die Überwachungsschleife (`while icon.visible`) lief nach *„Beenden“* endlos weiter und hielt den Prozess am Leben; die PID-Datei war da schon gelöscht, der nächste Start ließ sich durch.
  - Seitdem hängt die Schleife an einem Ende-Ereignis.
  - **Schließt du das App-Fenster normal (Code 0), endet der Watchdog mit.** Nur ein Absturz lässt ihn als rote Warnung stehen.
  - Die PID-Datei wird nur noch gelöscht, wenn sie dem eigenen Prozess gehört.
  - Ein zweiter Start öffnet **kein** wartendes Hinweisfenster mehr. Er holt das laufende Fenster nach vorne und endet sofort.
  - Nachweis am Seiteneffekt: `python monitor/pruefe_watchdog_ende.py` (echter Watchdog, Ersatz für `main.py`, Wegwerf-Ordner) – vor der Korrektur 1/5, danach 5/5.

**Einmaliges Setup pro Gerät** (nicht Teil des USB-Syncs, da der
Windows-Desktop-Ordner nicht mitgenommen wird):
```
powershell -ExecutionPolicy Bypass -File monitor\create_shortcut.ps1
```
Legt zwei identische Verknüpfungen `TradingInfoTool.lnk` an — auf dem
Windows-Desktop UND im Start-Menü (startet jeweils `pythonw.exe
monitor\watchdog.py`, kein Konsolenfenster). Die Start-Menü-Verknüpfung lässt
sich per Rechtsklick → "An Taskleiste anheften" dauerhaft in der Taskleiste
verankern (native Windows-Funktion, kein zusätzlicher Code nötig).

**Bekannte Grenze (bewusst so belassen für v1):** kein automatischer
Neustart bei einem echten Hänger/Absturz — der Nutzer muss den gelben/roten
Tray-Status selbst bemerken und "Neu starten" klicken. Ein möglicher
Folgeschritt wäre ein lokaler `/api/shutdown`-Endpoint auf der bestehenden
Remote-Seite für ein saubereres Stop-Signal statt `terminate()`.

### Empfehlung für den nächsten Schritt

Die drei ungeschützten Start-Schritte sind seit 2026-07-12 abgesichert (siehe
oben), ebenso der sofortige erste Preis-Lauf und der staleness-bewusste
Sofort-Trigger für die Kurs-/OHLC-Historie-Jobs nach jedem Neustart (siehe
"Verhalten nach längerer Downtime"). E-Mail-Benachrichtigung bei Start-Fehlern
und Job-Ausfällen (U-8) sowie bei Marktscan-Kaufkandidaten (MS-1b) ist seit
2026-07-12 erledigt, ebenso der Job-Ausfall-Backoff (siehe "Scheduler-Jobs"
oben) — damit ist die komplette Betriebssicherheits-Liste aus diesem Kapitel
abgearbeitet. Die aggregierte Status-Übersicht selbst ist inzwischen Teil der
Remote-Steuer-Seite geworden (Abschnitt 13). Neu hinzugekommen (2026-07-13):
Watchdog + Tray-Monitor für einfachen Start/Stop/Status vom Windows-Desktop
aus (siehe oben) — der eigentliche Live-Test am 24/7-Notebook steht noch aus.

### Bugfix: yfinance-Kursabrufe blockierten Prozess-Ende + Scheduler-Start (2026-07-15)

Beim echten Notebook-Test hing die App beim Start dauerhaft im gelben
("stale") Tray-Status. Ursache: `api/yfinance_client.py` und
`api/yfinance_history.py` schützten haltlose Yahoo-Finance-Aufrufe bisher je
mit einem eigenen `concurrent.futures.ThreadPoolExecutor(max_workers=1)` +
`shutdown(wait=False)`. Zwei echte Probleme dabei:

1. **Prozess-Ende blockiert:** `ThreadPoolExecutor`-Worker sind nicht
   daemonisch, und Python registriert global (unabhängig vom `shutdown()` der
   einzelnen Instanz) einen `atexit`-Hook, der beim Interpreter-Ende ALLE
   jemals erzeugten Executor-Threads joint — ein einzelner hängender
   Yahoo-Finance-Call blockierte dadurch das komplette Prozess-Beenden/
   Neustarten. Real reproduziert: alter Code hing trotz `shutdown(wait=False)`
   und abgelaufenem Timeout exakt so lange wie der simulierte Hänger.
2. **Scheduler-Start wirkte hängengeblieben:** die Wertpapier-Preise wurden
   sequenziell abgerufen, jedes Symbol mit eigenem bis zu 15s-Timeout — bei
   mehreren gleichzeitig unerreichbaren Symbolen (z. B. Yahoo Finance vom
   Notebook-Netzwerk aus nicht erreichbar) summierte sich das auf N × 15s.

**Fix:** neue Funktion `run_with_daemon_timeout()` (`api/yfinance_client.py`)
nutzt einen echten `threading.Thread(daemon=True)` statt eines Executors —
Daemon-Threads werden beim Interpreter-Exit nicht gejoint, sondern abrupt
beendet. `fetch_price_snapshots()` ruft zusätzlich alle Assets PARALLEL ab
(ein Daemon-Thread je Asset) mit einer GEMEINSAMEN Gesamt-Deadline statt
einer Summe von Einzel-Timeouts — Gesamtlaufzeit bleibt dadurch bei ca. 15s,
unabhängig von der Anzahl betroffener Assets. `api/yfinance_history.py`
(identisches Muster dort dupliziert) nutzt jetzt denselben
`run_with_daemon_timeout()`-Helper.

---

### Stand 15.10.2026 — Fakt-Zeilen in den Handlungsmails

Jede Handlungsmail trägt Fakten, die **nichts auslösen und nichts sperren** (Vorgabe: Information nie nur in die GUI, jede Mail eine Handlung):

| Zeile | in | Inhalt | Messstand |
|---|---|---|---|
| **Termin** | REGEL0 | CPI, Arbeitsmarkt, FOMC ab 2 h vor dem Einstieg bis zum Ausstieg, Ortszeit, Abstand | BTC 2 h ×1,8 (CPI) / ×1,5 / ×2,3 (FOMC), 24 h ×1,1; für REGEL0 nicht belegt (Schritt7 §23.53) |
| **Makro** | REGEL0, B1, B3, B4 | lang/kurz, Treiber, Tendenz, Hinweis auf die ATR | Richtung und Risiko-Bremse nicht belegt (§51.7, Schritt7 §23.56) |
| **Verwässerung** | ~~REGEL0, B1, B3, B4~~ **aus seit E-212** (01.12.2026: CoinGecko erlaubt keinen gespeicherten Verlauf) | Umlaufmenge 90 T, Fünftel, Rhythmus | Spot §54–§57 |
| **Prüfblock** | REGEL0 | erste Zeile *„gemessen: trennt nicht – nicht danach handeln“* | N4/N5 (Schritt7 §23.51) |

**Drei Zustände überall:** Wert · kein Wert · **NICHT ABGEFRAGT / NICHT VERFÜGBAR**. Der dritte sieht nie wie der zweite aus. Ein scheiternder Lieferant hält keine Mail auf.

**Hebelpositionen seit 16.10. (P11b):** Sie kommen aus dem Buch je Symbol der neuen Bitpanda-Schnittstelle (eine Zeile je Lebenszyklus, Liquidation ausdrücklich). Der Wallet-Abgleich muss danach *ok* zeigen.

**Hebelführung (H15) seit 16.10. (P11c):** Sie führt gegen die Bitpanda-Wallets. Eine laut Wallet geschlossene Position erzeugt keine Mail mehr (Statusseite: *LAUT BITPANDA GESCHLOSSEN*). Weicht die Menge ab, steht ein Hinweis vorn, und Menge und Kredit kommen aus dem Wallet. Das gilt nur, wenn der Wallet-Stand mindestens so jung ist wie die letzte Hebelbuchung.

## 13. Remote-Steuer-Seite — Status + Aktionen von unterwegs über Tailscale

**Zweck (2026-07-11, direkter Anschluss an Abschnitt 12):** löst zwei der dort
genannten Lücken — kein Weg, unterwegs auf Probleme zu reagieren, und Fehler
nur über die schwer auffindbare Logdatei sichtbar. Voraussetzung: Tailscale
(privates Mesh-VPN, siehe `Basisinfos/Tailscale-Setup-Anleitung.md`) zwischen
Notebook und Handy eingerichtet.

**Was die Seite zeigt/kann:** Portfolio-Gesamtwert, Anzahl veralteter Preise,
letzter Marktscan (Kandidaten/Treffer), das gemeinsame LLM-Tagesbudget
(Hebel/Marktscan/Spot-Rotation, siehe Abschnitt 14 „Hebel-Trading“ →
Budget-Allocator) mit Aufteilung je Verbraucher, die letzten Fehlerzeilen aus
dem Log — plus drei Aktions-Buttons: **„Preise aktualisieren“** (Krypto +
Aktien/ETF/Rohstoffe zusammen), **„Marktscan jetzt starten“** und **„App neu
starten (erzwingen)“**. Backward-Tracking bleibt bewusst ohne eigenen Button
(selten zeitkritisch), ein Bitpanda-Sync-Button wäre durch den echten
authentifizierten API-Call sensibler — beides kann später nach demselben
Muster ergänzt werden.

**Neustart-Bruecke zum Watchdog (2026-07-14):** `main.py` kann sich nicht
selbst neu starten — ein hängender Tk-Mainloop kann sich nicht selbst
beenden. Der Neustart-Button auf der Remote-Seite schreibt deshalb nur eine
Flag-Datei (`data/watchdog_restart_requested.txt`), die der separate
Watchdog-Prozess (Abschnitt 12) in seinem ohnehin laufenden 5-Sekunden-Takt
aufgreift und ausführt — kein neuer Netzwerk-Port, keine neue Auth (nutzt den
bestehenden Zugriffs-Token dieser Seite). Der Button fragt vorher per
Bestätigungsdialog nach, da ein Neustart eine gerade laufende Analyse/
Marktscan mitten drin abbricht. **Bekannte Grenze:** ist der Watchdog-Prozess
selbst tot (nicht nur `main.py`), greift auch diese Brücke nicht — dann hilft
nur physischer Zugriff oder ein Notebook-Neustart.

**API-Status-Karte (2026-07-15):** nach den echten Vorfällen (Groq-429-
Erschöpfung, Cerebras-Ausfälle, yfinance-Hänger am Notebook) zeigt eine neue
Karte für **alle 19 externen Quellen** (LLM-Anbieter, Markt-/Preisdaten,
Makro/On-Chain/Derivate), ob der jeweils letzte echte Aufruf erfolgreich war
oder fehlschlug — inkl. Zeitpunkt. Rein **passiv**: es wird nichts zusätzlich
angefragt (kein zusätzliches Kontingent-Risiko bei den LLM-Anbietern), nur
aufgezeichnet, was die App ohnehin schon tut. Umgesetzt über einen Decorator
(`database/api_health.py::track_api_health()`), der an der jeweils schmalsten
bestehenden Funnel-Stelle jeder Quelle angebracht ist (z. B. `GroqClient.
chat()`, `CoinGeckoClient._get()`) — verändert nie Rückgabewert oder
Exception-Typ des eigentlichen Aufrufs. Eine Quelle, die noch nie aufgerufen
wurde, erscheint als „unbekannt" statt als Fehler.

**Technisch:** eingebettet in `main.py` als Hintergrund-Thread (`remote/server.py`,
Flask) — kein separater Prozess, läuft im selben Prozess wie die Tkinter-App
und der Scheduler, nutzt dieselben bereits vorhandenen Verbindungen. Ohne einen
gesetzten `REMOTE_ACCESS_TOKEN` (`.env`) bleibt die Seite komplett deaktiviert,
kein lauschender Port (P-8).

**Absicherung, zwei Schichten:** (1) nur innerhalb des Tailscale-Netzes
erreichbar, (2) zusätzlich ein geheimer Zugriffs-Token wie ein API-Key. Ein
Klick auf einen Aktions-Button startet den jeweiligen Job im Hintergrund und
antwortet sofort — die Seite fragt danach alle paar Sekunden den Status ab,
bis der Job fertig ist (kein langes Warten auf eine einzelne Antwort, wichtig
bei wackliger Mobilfunkverbindung).

**Doppelte Läufe ausgeschlossen:** jeder Job (Preise/Marktscan) hat eine
eigene Sperre, geteilt zwischen dem normalen automatischen Takt (Abschnitt 6)
und der Remote-Seite — ein manueller Klick kann einen bereits laufenden Job
also nie doppelt anstoßen.

**Not-Reset bei einem hängenden Job:** läuft ein Job ungewöhnlich lange (die
Seite zeigt „läuft seit X Min“), blendet sie einen „Zurücksetzen“-Button ein.
**Wichtig zu wissen:** das gibt nur die interne Sperre frei, damit ein neuer
Versuch möglich ist — es beendet nicht zwingend den ursprünglich hängenden
Hintergrund-Vorgang selbst. Bewusst als Not-Funktion gekennzeichnet, nicht für
den Alltag gedacht.

**Dabei gefundener und behobener Fehler:** `api/yfinance_client.py` (Kursquelle
für Aktien/ETF/Rohstoffe) hatte als einzige Netzwerk-Quelle im Projekt keinen
kontrollierten Timeout — ein hängender Yahoo-Finance-Aufruf hätte die neue
Sperre dauerhaft blockiert. Jetzt mit einem harten 15-Sekunden-Timeout
versehen, unabhängig von der Steuer-Seite ein eigenständiger Zuverlässigkeits-
Gewinn.

**Erreichbar unter:** `http://notebook.<dein-tailnet>.ts.net:8765/?token=DEIN_TOKEN`
(Details/Ersteinrichtung siehe `Basisinfos/Tailscale-Setup-Anleitung.md`).

**Zusätzlicher Fernzugriffsweg (2026-07-16):** Chrome Remote Desktop (Google)
ist eingerichtet — echter Vollzugriff auf den Bildschirm/die Tkinter-
Oberfläche selbst, unabhängig von dieser Steuer-Seite. Für vollen
GUI-Zugriff unterwegs der einfachere Weg; die Tailscale-Steuer-Seite bleibt
sinnvoll für einen schnellen Status-Blick oder falls Remote Desktop selbst
nicht erreichbar ist.

**Regime-Status + Parameter-Übersicht (2026-07-17):** direkter, bewusst
governance-unabhängiger erster Schritt aus der Selbstverifikations-
Machbarkeits-Analyse (siehe Memory `project_selbstverifikation_ki_trimmen`)
— reine Sichtbarkeit bereits vorhandener Werte, keine neue Entscheidungslogik.

- **Regime-Status-Karte:** zeigt den zuletzt bekannten Marktregime-Stand
  (Zustand farbcodiert, Zeitstempel „Stand: …", Begründung, BTC-Trend, Fear
  &amp; Greed, BTC-Dominanz-Trend, Zyklus-Risiko, Liquiditätsregime). **Rein
  passiv** — kein neuer Live-Aufruf von `determine_regime()`, gelesen wird
  ausschließlich der zuletzt PERSISTIERTE Stand aus `signals.regime`/
  `regime_source` (identisch für alle Symbole eines Laufs) + der zuletzt
  gespeicherten `macro_snapshot`-Zeile (`agent/krypto/regime.py::
  get_last_known_regime_status()`). Ein manueller Regime-Override
  (RG-8/RG-9) wird mit einem „⚠"-Präfix gekennzeichnet — **Korrektur
  2026-07-26:** vorher wurde bei aktivem Override die eigentlich informative
  `regime_reason` (die bereits den vollständigen Text „Manueller Override (X)
  - regelbasiert wäre 'Y' gewesen: ..." enthält, siehe `determine_regime()`)
  komplett durch den generischen Hinweistext ersetzt und damit verschluckt.
  Jetzt wird dieser Text immer vollständig angezeigt (Desktop-Tab +
  Remote-Karte), nur mit dem ⚠-Präfix ergänzt.
- **Datenlücke behoben:** `zyklus_risiko`, `liquiditaets_regime` (+
  Begründungen) und `btc_trend_label` wurden bisher bei jedem Pipeline-Lauf
  frisch berechnet, aber nirgends gespeichert. `agent/krypto/pipeline.py::
  compute_current_regime()` persistiert sie jetzt zusätzlich über den
  bereits bestehenden, try/except-geschützten zweiten `macro_snapshot`-
  Upsert (der bisher nur die Boden-Zielzone nachtrug) — kein neuer
  Netzwerk-Call, reine Persistierungs-Erweiterung. `dominance_trend_label`
  wird bewusst NICHT gespeichert, sondern bei jedem passiven Lesezugriff aus
  der bereits vorhandenen Historie neu berechnet (reine Funktion).
- **Parameter-Übersicht-Karte:** zeigt alle Kap.-15-Kalibrierungsparameter
  mit ihrem aktuell konfigurierten Wert, live aus `config.yaml` gelesen
  (`agent/krypto/regelwerk_parameter.py::build_parameter_overview()`),
  gruppiert nach der a/b/c-Kategorie aus der Machbarkeits-Analyse. Details
  (Begründung + „zuletzt geändert am") **über Mouseover** statt permanent
  sichtbar — Remote-Seite über natives HTML-`title`-Attribut, Desktop-Tab
  über das bestehende `ui/row_tooltip.py`. Begründung/Änderungsdatum sind
  aus den config.yaml-Inline-Kommentaren manuell transkribiert (
  `yaml.safe_load()` liefert keine Kommentare mit) — muss beim inhaltlichen
  Ändern eines Wertes von Hand nachgezogen werden.
- **Desktop-Spiegelung:** neuer Tab „Regime" (`ui/regime_view.py`), inhaltlich
  identisch zur Remote-Karte, nimmt bewusst nur `db_conn_factory` entgegen
  (kein LLM-/API-Client nötig). Nimmt am bestehenden periodischen
  3-Sekunden-Refresh teil (`ui/app.py::_poll_prices()`).

**Regime-Persistenz + manueller Override als GUI-Setting (2026-07-26):**

- **Regime-Persistenz (Hebel-Risikofaktor „Regime-Konflikt"/„Regime-
  Ausrichtung"):** `agent/krypto/regime.py::regime_persistenz_tage()` zählt,
  seit wie vielen aufeinanderfolgenden Tagen (rückwärts ab heute) dasselbe
  REGELBASIERTE Regime gilt — nutzt dafür die bereits seit 2026-07-14 als
  Nebenprodukt in `hebel_signals.regime`/`regime_source`/`created_at`
  befüllten Spalten (`database/db.py::get_hebel_regime_tageshistorie()`),
  keine neue Tabelle/Migration nötig. Bricht bei jedem Tag ab, dessen Regime
  abweicht ODER dessen `regime_source == "manuell"` ist — ein manueller
  Override unterbricht die Zählkette auch dann, wenn er zufällig denselben
  Regime-Namen trägt. Nur aufgerufen, wenn `regime_result.source ==
  "regelbasiert"` ist (`agent/krypto/hebel_pipeline.py`) — bei aktivem
  Override bleibt der Wert `None` (P-8, kein harter Block). Der Text „Regime
  seit X Tag(en) regelbasiert bestätigt." erscheint sowohl im Hebel-
  Risikofaktor-Text als auch im Regime-Tab/der Remote-Karte.
- **BTC-Relativwert-Kopplung:** wenn ein Regime-Konflikt vorliegt (Position
  widerspricht dem Regime), aber der Coin schwach mit BTC korreliert
  (Korrelation < 0,7) oder gerade spürbaren Tailwind gegen das generische
  BTC-Regime zeigt (Relativstärke > +3 Prozentpunkte für LONG / < -3 für
  SHORT — dieselben Schwellenwerte wie in `btc_relativwert.py` selbst, keine
  neu erfundenen Werte), hängt `compute_risikofaktoren_hebel()` einen
  textlichen Gegen-Hinweis an. Ändert NICHT die positiv/negativ-Einstufung,
  mildert den Konflikt nur textlich ab („mildert den Konflikt leicht, hebt
  ihn nicht auf").
- **Manueller Override als sichtbares GUI-Setting (vorher ein reines
  „Uboot", nur per Hand in `config.yaml` editierbar):** `config.py::
  set_regime_manueller_override()` schreibt den Top-Level-Skalar
  `regime.manueller_override` (RG-8) nach demselben Backup-/Schreib-/
  Reparse-/Rollback-Muster wie `_update_watchlist_field()`, erhält dabei den
  Inline-Kommentar in der Zeile. Neues Combobox-Control im Regime-Tab
  (`ui/regime_view.py`) mit den 6 gültigen Werten (`none` + den 5
  `REGIME_STATES`) + „Anwenden"-Button, plus Hinweistext, dass die Regime-
  Persistenz-Zählung während eines aktiven Overrides pausiert. Wirkt ab dem
  nächsten Pipeline-Lauf, kein Neustart nötig.

**Makro-Kennzahl „X von Y im Regime-Konflikt" (2026-07-26):** `agent/krypto/
regime.py::regime_konflikt_uebersicht()` — reine Momentaufnahme über alle
aktuell aktiven Hebel-Kandidaten (jüngstes echtes Signal je (symbol,
richtung) mit `outcome_status` in `None`/`"offen"`, also weder aufgelöst
noch überholt), gezählt gegen das aktuelle Regime (`regime_konflikt_hebel()`,
dieselbe Bedingung wie der Hebel-Deckel selbst — keine zweite, potenziell
driftende Implementierung). Bewusst OHNE Backtest-Wartezeit umgesetzt: anders
als die Risikofaktoren-Häufungs-Regel (siehe dortiger Wiedervorlage-Punkt)
ist das kein neuer Deckel/keine neue Vorhersage, sondern ein rein
beschreibender Fakt — gleiches Prinzip wie Fear&Greed oder VIX, sofort
nutzbar ohne historische Fallzahlen. Sichtbar im Regime-Tab und in der
Remote-Karte („X von Y aktiven Kandidaten").

**Konfidenz-Kalibrierungskurve (2026-07-26, dritter der drei ursprünglich
vorgeschlagenen Bausteine, hier als „Punkt 3" bewusst zuerst umgesetzt — siehe
Begründung unten):** `agent/krypto/backward_tracking.py::
compute_konfidenz_kalibrierung()` beantwortet die Kernfrage der 2026er-LLM-
Forecasting-Recherche dieser Session — „hält `confidence_pct` überhaupt, was
es verspricht?" — komplett aus bereits vorhandenen Daten, ohne jede neue
externe Datenquelle. Gruppiert alle bereits aufgelösten Signale (gleiche
`_RESOLVED_OUTCOMES`-Menge wie `compute_provider_performance()`) nach
Konfidenz-Band und vergleicht je Band die durchschnittlich VORHERGESAGTE
Konfidenz mit der tatsächlichen Trefferquote (Take-Profit-Anteil; Liquidation
zählt bei Hebel wie überall sonst als Fehlschlag).

- **Bucket-Grenzen bewusst wiederverwendet, nicht neu erfunden:** identisch zu
  `risk_gate.py::KONFIDENZ_SCHWELLE_NIEDRIG` (55) / `KONFIDENZ_SCHWELLE_HOCH`
  (70) — denselben Grenzen, die der bestehende „Konfidenz X%"-Risikofaktor
  seit Item E der ersten Konfidenz-Kalibrierungs-Runde operativ nutzt. Eine
  gut kalibrierte Konfidenz zeigt sich darin, dass beide Werte je Band nahe
  beieinanderliegen; eine grosse `differenz_prozentpunkte` (vorhergesagt
  minus tatsächlich) wäre ein konkreter Hinweis auf eine Prompt-Konfidenz, die
  systematisch über- oder unterschätzt.
- **Tier-Aufschlüsselung identisch zu `compute_provider_performance()`:** Spot
  optional nach Assetklasse (`watchlist`-Parameter), Hebel immer gesondert
  (unterschiedliche Risikoprofile/Positionsgrößen).
- **Mindeststichprobe:** `ausreichend_stichprobe` je Band nutzt dieselbe
  `_MIN_SAMPLE_FUER_AUSSAGE = 15`-Schwelle wie `compute_win_rate_fact()` —
  Bänder darunter werden in der Anzeige als „noch nicht belastbar" markiert,
  nicht verschwiegen (P-8).
- **Anzeige:** neue Remote-Karte „Konfidenz-Kalibrierung" (`remote/status.py`
  liefert `konfidenz_kalibrierung`, `remote/server.py` rendert je Band
  „vorhergesagt ⌀ X% / tatsächlich Y%", grosse Abweichungen (≥15 Prozentpunkte
  — rein optische Hervorhebung, kein neuer Deckel) orange).
- **Warum Backtest-first hier NICHT gilt:** wie schon bei der Makro-Kennzahl
  oben ist dies ein rein BESCHREIBENDER Fakt, kein neuer Deckel/keine neue
  Vorhersage-Regel — verändert kein System-Verhalten, nur eine zusätzliche
  Transparenz-Anzeige.
- **Reale Datenlage (2026-07-26, Desktop-DB-Kopie geprüft):** aktuell 0
  aufgelöste Signale mit `confidence_pct` sowohl bei Spot als auch Hebel — die
  geprüfte Desktop-DB ist bekanntermaßen seit 2026-07-10 nicht mehr
  Live-Quelle (siehe Abschnitt „Portfolio-Vollständigkeit"/Holdings-Sync-
  Lücke), die echten Produktionsdaten liegen auf dem Notebook. Die Karte
  zeigt in diesem Fall korrekt den „noch keine Daten"-Zustand — kein Bug,
  reale Aussagekraft entsteht erst nach Prüfung gegen einen aktuellen
  Notebook-Export.

**Deribit-Optionsmarkt-Anreicherung (2026-07-26, Punkt 2 des Regime-
Persistenz-Folge-Vorschlags — BTC/ETH, letzter der drei ursprünglich
vorgeschlagenen Bausteine):** `api/deribit.py` liest zwei öffentliche
Deribit-Endpunkte (kein API-Key, kein dokumentiertes Rate-Limit) —
`get_volatility_index()` (DVOL, marktimplizite 30-Tage-Volatilität) und
`get_options_skew()` (näherungsweiser Risk-Reversal aus dem nächstgelegenen
Verfallstermin mit 14-60 Tagen Restlaufzeit, feste Moneyness-Ziele ±15% statt
echtem 25-Delta — ein 25-Delta-Wert bräuchte pro Strike einen eigenen
`ticker()`-Call, ~20-30 zusätzliche Anfragen je Abruf, daher bewusst als
Näherung dokumentiert, kein exakter Marktstandard-Wert).

- **Scope-Entscheidung (live verifiziert, nicht bloß angenommen):** obwohl
  Deribits `get_currencies` auch SOL/XRP/MATIC/LINK/AVAX/ADA/BNB/BCH als
  unterstützte Währungen listet, ergab ein echter Live-Check
  (`get_book_summary_by_currency`/`get_instruments` für SOL/XRP) **null
  aktive Options-Instrumente** — die März-2024-Optionslaunches für diese
  Coins sind offenbar eingestellt. Punkt 2 bleibt daher bewusst BTC/ETH-only
  (aktuell nur BTC verdrahtet, siehe unten).
- **Warum das gerade für BTC selbst sinnvoll ist, nicht nur als generischer
  Marktbarometer:** anders als bei einem beliebigen Altcoin ist BTC hier
  sowohl das Objekt des Optionsmarkts als auch (meist) das Signal-Asset
  selbst — bei einem Hebel-Signal für einen anderen Coin bleibt es ein
  Cross-Asset-Kontext (wie Fear&Greed/VIX), bei einem BTC-Signal ist es eine
  direkte, marktgepreiste Einschätzung des exakt gehandelten Assets.
- **`agent/krypto/optionsmarkt.py::optionsmarkt_fakt()`** übersetzt die
  Rohwerte in einen Fakt für `build_hebel_facts()` (reine Formatierungs-
  schicht, mirrort `btc_relativwert_fakt()`) — bewusst KEINE hart
  kategorisierten DVOL-Bänder (anders als `VIX_BANDS`, die auf breit
  etablierten Finanzmarkt-Konventionen beruhen; für DVOL gibt es keine
  vergleichbare Skala), der Rohwert wird direkt genannt. Der Skew-
  Wertungstext (±1 Prozentpunkt als „symmetrisch") ist rein deskriptiv, kein
  Deckel — analog zur bereits etablierten ±3pp-Wertung in
  `btc_relativwert.py`.
- **`fetch_optionsmarkt_fakt()`** ist der einzige Einstiegspunkt für
  `hebel_pipeline.py` — Live-Fetch bei JEDEM Hebel-Signal-Lauf, bewusst OHNE
  eigene Caching-Tabelle/Scheduler-Job (anders als `makro_analog.py`): Hebel-
  Signale entstehen selten genug (Trigger-basiertes Screening, keine
  Sekunden-Taktung) und Deribit hat kein dokumentiertes Rate-Limit — exakt
  dasselbe Live-Fetch-Muster wie `agent/krypto/anticyclic.py::assess()` für
  die Kraken-Funding-Rate. Fängt Netzwerkfehler selbst ab (P-8), Aufrufer
  braucht keinen eigenen try/except.
- **Verwendung ausschließlich als Cross-Check-Fakt, KEIN neuer
  deterministischer Risikofaktor:** SYSTEM_PROMPT Regel 21 in
  `hebel_analyst.py` weist das Modell an, den Optionsmarkt-Fakt gegen seine
  eigene `confidence_pct` zu prüfen — ein deutlicher Put-Skew UND eine hohe
  Konfidenz-LONG-Empfehlung (oder umgekehrt Call-Skew + hohe Konfidenz-
  SHORT) ist ein echter Widerspruch, den das Modell in `gegenargument`
  benennen soll (bereits existierendes, angezeigtes Feld — keine neue
  UI-Anzeige nötig). Bezieht sich immer auf BTC, unabhängig vom Coin des
  jeweiligen Signals.
- **`config.yaml`:** neue Sektion `deribit_optionsmarkt: {aktiv: true}`.
- **`remote/server.py`:** `deribit` zu `API_HEALTH_GROUPS["api-health-makro"]`
  ergänzt (nutzt den bereits vorhandenen `track_api_health("deribit")`-
  Decorator).
- **Verifiziert:** synthetisch (`optionsmarkt_fakt()` mit/ohne DVOL/Skew,
  Call-Skew/Put-Skew/symmetrisch-Wertung, `aktiv: false`-Toggle), echter
  Live-Abruf gegen die reale Deribit-API (`fetch_optionsmarkt_fakt()`, BTC
  DVOL ≈37.3%, echter Put-Skew ≈-9.0pp beobachtet), Compile-/Import-Check der
  gesamten Aufrufkette (`hebel_pipeline.py` → `hebel_analyst.py` →
  `optionsmarkt.py` → `api/deribit.py`, inkl. `main.py`/`scheduler/
  background.py`/`budget_allocator.py`).

### 13.x Stand 10./11.10.2026 — Lagebild des neuen Systems (P9/P9b/P9c)

⚠️ **Die Beschreibung oben ist der Stand Juli/August** (LLM-Tagesbudget der alten Kette, Gruppen A/B/C). Seit P9 gilt:
- **Karten:** Portfolio + Z-3 · **Offene NB-Kontrollen** (`Basisinfos/nb_kontrollen.yaml`, automatische live, überfällige rot) · **Hebel** (H15 je Position: Kurs, Liquidation, Abstand, Empfehlung, Warnstufe, zuletzt gemeldet) · **REGEL0 heute** (Signale, Mails, letzter Lauf, Prüfblock, Binance-Ankündigungen) · **Betrieb** (auffällige Jobs, Nachlader, Neuaufnahme, Marktscan-Quote, Stop nachziehen) · **Schalter + Bestand** · **Kontingente je Verbraucher** · CoinGecko · Gemini je Modell · API-Status · **Parameter (neu, nur lesend)** · *Multi-Asset (ruht)* eingeklappt · Knöpfe · Fehler.
- **Entfallen:** ALTE KETTE, Überschriften A/B/C, Regime-Karte (später *Markt (Krypto)*), Parameter der alten Kette. Die Getter bleiben im Code.
- **Eine Quelle:** `agent/betriebslage.py` für Seite und Teilexport (nur lesend). **Fristen je Karte** nach der Datenänderung (60/120/300/900 s, Dekorator `_gecacht_frist`); Wächter: jeder Getter hat eine Frist oder steht begründet in `_LIVE_GETTER`.
- **Hebelkarte:** zeigt seit P11 (11.10.) den **Abgleich mit Bitpanda**, also Wallets gegen gespeicherte Positionen: *stimmt* bzw. *WEICHT AB* mit Kennzeile.
- **Laufzeit:** warm 0,02 s am Desktop; Warnungen am NB nur noch beim Start und zu den Job-Zeitpunkten (CPU-Konkurrenz). Ausführlich: Plan_Asset_Lebenszyklus G-N bis G-R, E-95.

---

### Stand 15.10.2026 — Makro-Umfeld ganz oben (O54)

- **Abschnitt *Makro-Umfeld*** steht vor *Betrieb & Lage*. Er zeigt lang/kurz (Rückenwind · neutral · Gegenwind) und eine Zeile mit der gemessenen Tendenz; Kanäle K1–K9 und Datenstand sind eingeklappt.
- Ohne neuen Stand seit 3 Tagen erscheint *VERALTET*. Schlägt der letzte Abruf fehl, gibt es einen Vermerk, und der alte Stand bleibt.
- **Quelle:** `agent/makro_lage.py`, Job `externe_reihen` (06:35 und beim Start). Die Rechnung ist bitgleich zur Messung §51.7, die Quelle ist die FRED-API (13 J Abruf, zwei 5-J-Fenster).
- **B4-Karte:** Verwässerung 90 T (stärkstes Fünftel im Bestand) und Freigabe-Rhythmus (P22/P22c).
- Diagnose-Schlüssel `makro_lage`, `termine_vorschau`, `umlauf_zusatz`.

### Stand 24.10.2026 — Lagebild Gesamtmarkt in der Makro-Karte (L-A)

- **Statusseite, Makro-Karte:** neue Zeile *Gesamtmarkt*. Der Kopf zeigt „Fakt, kein Signal“, nur bei Zinskurve **und** Sahm-Regel **„Rezessionsampel ROT“**. Aufklappbar sind L1–L6 (Rezessionsampel, Reifegrad Nasdaq/BTC, Geld, Zinsen und Anleihen, Öl, Fear & Greed), je mit Messbefund und Datenstand.
- **Mails:** Zeile *Gesamtmarkt* direkt unter *Makro*, in REGEL0, B1, B3, B4 und der Season-Ampel-Mail. Sie sperrt nichts und ändert nichts.
- ⚠️ **Wie „rot“ zu lesen ist:** In der Rückschau 1982–2026 kam ROT bei allen 5 Rezessionen, aber **1–3 Monate nach deren Beginn**; dazu ein Fehlalarm 2024. Es **bestätigt**, es warnt nicht vor.
- **Quelle:** `agent/makro_lage.py` (Abschnitt `gesamtmarkt`, eigener Fehlerpfad), FRED und alternative.me, Job `externe_reihen`. GUI-Reiter *Markt (Krypto)*, Diagnose `makro_lage.gesamtmarkt`. E-137.

### Stand 19.12.2026 — REGEL0 wird ersetzt (E-324), Einstiegsmails aus (E-328)

- **Befund:** +0,66 % je Signal vor Kosten, davon +0,57 % Markt und +0,09 % Auswahl des Coins. Ein einzelnes Signal ist nichts wert; viele Signale am selben Tag sind eine einzige Wette auf den Markt.
- **Regel für jede künftige Auswertung:** Ertrag immer in Markt und Auswahl zerlegen. Die Zahl der Signale eines Tages ist Rückschau; erlaubt ist nur die Zahl der letzten 24 Stunden.
- **Regel für Bestätigungen:** Gespeicherte Fassungen vor dem Zählen auf gleiche Dateien prüfen (vier Fassungen mit anderem Datenbeginn waren byte-gleich).
- **Regel für lernende Modelle:** Soll ein Modell **auswählen**, lernt es den Ertrag **gegen den Markt**, nicht den absoluten Ertrag; sonst kauft es an wenigen Tagen alles. „Besser als der eigene Durchschnitt“ nur mit nachlaufendem Durchschnitt rechnen.
- **Regel für Schwellen:** Beim Übertragen auf eine andere Coin-Menge die Zahl der **tatsächlich gerechneten** Coins nehmen (21 von 127 = 16,5 %).
- **Entwurf des Ersatzes:** „Marktsignal mit Lage“ ist **abgelehnt (E-325)**. Es gilt das Grundkonzept `Grundkonzept_Dynamische_Regeln_19_12.md`: Fassung 5 (E-326 bis E-328) mit fünf Stufen: Lage · Umfeld · Trend · Gefahr · Auslöser, davor bei Altcoins die Auswahl nach Nutzen, dazu laufende Kontrolle. Eine Stufe darf nur, was ihre Beweiskraft hergibt. Nichts gebaut.
- **Regel für den 4-Jahres-Zyklus (E-326):** Der Kalender löst nie etwas aus. Die Bodenphase (über 40 % unter dem Hoch, Hoch mindestens ein Jahr her) ordnet nur Spot-Käufe ein; kein lang gehaltener Hebel am Boden. Je Zyklus zählt EINE Beobachtung, nie die Zahl der Tage; die Wenden-Definition immer mit mehreren Fenstern prüfen.
- **Reihenfolge (E-327):** Krypto Spot → Multiasset → Hebel nur, wenn er funktioniert. Hebel auf andere Assets ist derzeit kein Thema.
- **Regel für Ereignisse (E-327):** Ein Termin allein ist keine Information. Angezeigt werden Ausgang, Überraschung und Reaktion am selben Tag mit k von n. Für die Tage danach keine Wahrscheinlichkeit aus Ereignissen nennen, sie war nie besser als die Grundquote. Nie Auslöser.
- **Regel für Ereignismessungen (E-327):** Tagesschluss gegen Uhrzeit des Ereignisses prüfen (Kupfer und Öl schließen vor dem Fed-Entscheid, der Bitcoin-Tag enthält 18 bis 19 Stunden davor); Termine gegen die Urquelle prüfen; nachträgliche Funde an nicht verwendeten Jahren und Märkten prüfen, bevor sie ins Konzept kommen.
- **REGEL0-Mails (E-328):** Schalter `regel0_mail_aktiv` in `regel0_betrieb.yaml`, Vorgabe **aus**. Signale werden weiter gerechnet und mit `mail_pausiert_am` abgelegt. Die Hebelführung (H15) mailt unverändert. Wirksam am NB erst nach Pull und Neustart.
- **Regel für die Altcoin-Auswahl (E-328):** fünf Fragen je Quartal (eigene Einnahmen und Wachstum; Gebühren allein zählen nicht, sie gehen oft an Anleger, Anteil der Halter, neue Coins, Nutzung durch das Finanzwesen, Zerstörungsrisiko), Gruppen A bis D. Proof of Work oder Stake ist ein Sicherheitsverfahren, kein Nutzen; Staking ohne Einnahmen ist Verwässerung. „Nicht erfasst“ heißt nicht „kein Nutzen“. Begründung nie aus der Zeit vor 2025. Maßstab ist Bitcoin. Kein Auslöser.
- **Regel nach eigenem Einbruch (E-328):** Fällt ein großer Coin um mindestens 15 % in fünf Tagen und kommen mindestens 70 % aus ihm selbst, ist das kein Nachkaufgrund. Nur Krypto; für Aktien und ETF nicht belegt.
- **Regel für Gerüstvergleiche (E-328):** Kosten immer auf beiden Seiten mit Wiederausgleich rechnen; Reihen dort enden lassen, wo die erste Klasse endet; gegen Zufallspfade gleicher Trägheit prüfen. Trend ist Schutz, kein Ertragsbringer.
- **Regel für Coin-Historien (E-328):** vor jedem Langzeitvergleich Stückelungswechsel und Umbenennungen bereinigen (COCOS, DREP, SUN, QUICK, BNX, STRAX, VIDT, BTCST; MATIC→POL, RNDR→RENDER, FTM→S u. a.). Symbole sind mehrdeutig: Marktwert immer über die CoinGecko-Kennung, nie über das Kürzel.
- **Regel für Indikatoren (E-329):** Maßgeblich ist `Indikatorenliste_Geruest_19_12.md`. Verglichen wird der Rang in den letzten fünf Jahren, nicht die Zahl; je Bereich ein bis vier Leitwerte; ein Indikator spricht nur für Zeiträume, in denen er existiert; vor und nach dem Start der US-ETFs (11.01.2024) getrennt. Neue Indikatoren bekommen eine Zeile mit allen Spalten.
- **Regel für Wal-Daten (E-329):** Börsenabfluss ist kein Kaufbeweis. Umzüge der Börsen und Hacks zählen in den Rohdaten als Abfluss (Dezember 2026: 393.000 Bitcoin in zwei Tagen). Vor jeder Aussage große Einzeltage gegen Meldungen der Börsen prüfen und gegen Kaufdruck und ETF-Geld halten. Nur Auskunft.
- **Regel für Wendepunkt-Vergleiche (E-329):** Der Zufallsvergleich verschiebt alle Tage gemeinsam; lose Zufallstage sind zu milde. Dazu die Tage um bis zu einem Monat verschieben und die Zahl der unabhängigen Reihen nennen.
- **Regel für Datenquellen (E-330, Nutzer):** Nur kostenfrei. Fehlende oder unklare Nutzungsregeln sind kein Hindernis: Sie werden ausgelegt und die Auslegung steht in der Quellenkarte (`Indikatorenliste_Geruest_19_12.md` §8). Ein ausdrückliches Verbot (Bedingungen oder robots.txt für den Pfad) und eine technische Sperre gelten immer, es wird nichts umgangen. Vor dem ersten Abruf beides lesen.
- **Regel für laufende Reihen (E-330):** Jede Reihe braucht eine Alterswarnung. Eine antwortende Adresse beweist nichts: Die OECD-Inflation für Japan endet 06/2021, die alte Inflationsreihe der EZB 12/2025, obwohl beide Adressen Daten liefern. Werte zählen ab dem Tag der Bekanntgabe, nicht ab dem Stempel; die Frist am Dateiende prüfen (Abrufdatum minus letzter Stempel).
- **Regel für Tests vieler Indikatoren (E-330):** Träge Reihen nicht gegen Zeitverschiebungen prüfen (49 % Fehlalarm im Selbsttest), sondern gegen künstliche Ertragsreihen gleicher Trägheit (`g11_messung.py`, 2 %); der größte Wert über alle Tests zählt. Zuerst der Selbsttest.
- **Regel für Halterzahlen (E-330):** Coins im Verlust, Langzeithalter, SOPR und Minereinnahmen enthalten den Bitcoin-Kurs. Sie zählen zusammen mit MVRV als **ein** Beleg. Immer alle geprüften Zeichen zeigen, nie nur das beste (4 von 6 kamen 2014 zu früh). Hinweis für Kaufstufen, kein Auslöser; Mengen und Alter der Coins ab 06.12.2026 nur mit Umzugshinweis.
- **Regel für neue Assets (E-328):** Bei jedem NB-Export Bestand gegen Watchlist abgleichen, nicht nur Watchlist gegen Watchlist.
- **Regel für Lagen:** Regelwahl, Menge und Ähnlichkeit je Lage schlagen den einfachen Trend nicht (E-326); nicht auf denselben Daten wiederholen.
- **Regel für das Lernen:** Krypto lernt nur aus Krypto. Daten ab 1926 dienen dem Zählen seltener Ereignisse, nicht dem Einstellen von Regeln.
- **Regel für Vergleiche mit Zufallseinstiegen:** gleiche feste Haltedauer oder gleiche Ausstiegsregel verwenden; die Haltedauer der Gewinner darf nicht in den Nullpunkt. Das Hoch immer laufend bestimmen.
- **Regel gegen nachlaufende Signale:** Ein bereits gelaufener Anstieg ist kein Einstiegsgrund (E-325).
- **Regel für Gewichte:** keine festen Gewichte auf Richtungsfaktoren. Die Richtung eines Faktors bleibt nur in 54 % der Fälle über eine Epoche gleich (Zufall rund 50 %). Dass laufendes Lernen besser ist als eine feste Trendregel, ist **nicht gezeigt**; die feste Trendregel ist der Maßstab.
- **Regel für den Regelvorrat:** nie die eine beste Regel wählen, immer die besten 5 % gemeinsam; Auswahl nur aus der Vergangenheit, Maßstab ist die Zufallsauswahl gleicher Größe.
- **Regel für geballte Signale:** Zum Vergleich ganze Signaltage auf Zufallstage desselben Monats verlegen und zusätzlich je Episode rechnen. Ertrag je Tag und je Signal immer beide ausweisen, dazu den Markt derselben Stunde und das Ergebnis ohne die zehn besten Tage.
- **Regel für Nullwelten:** Verschobene Zielreihen müssen die echte Schwankung am Ort behalten; einfaches Verschieben gab im Großatlas rund 30 % Fehlalarm. Selbsttest vor dem Blick.
- **Regel für Rückgänge:** Vergleich mit Halten nur bei gleicher Schwankung.
- **Gefahr für Hebel:** Stundentiefstkurse aller Einstiege nehmen, nicht Schlusskurse ausgewählter Tage (Grundkonzept §6.1).

### Stand 24.10.2026 — REGEL0: Ergebnis nicht robust gegen die Datenlänge

- Mit Kursdaten ab 2019 statt ab dem heutigen Sammelbeginn ergibt dieselbe REGEL0 2024–26 **−0,34 %** statt **+0,15 %** je Handel nach Bitpanda-Kosten. Nur 37,5 % der Einstiege sind gleich; 2020–22 entsteht kein Einstieg (E-136).
- **Am Betrieb ändert sich nichts.** Die REGEL0-Mails laufen weiter als Vorwärtsprotokoll; ihr gemessenes Plus steht unter diesem Vorbehalt.
- **Gemessen (E-139):** Die REGEL0 ist **nicht robust**. Ihr Plus entsteht allein aus der Reife-Regel (ein Jahr ab Datenbeginn), wenn dieser Beginn der Beginn der Terminmarktdaten ist. Bei echtem Kursbeginn ist kein Vorsprung belegt. Die Mails laufen bis zu deiner Entscheidung unverändert.

### Stand 21.10.2026 — Spot: keine Trendallokation (M-A)

- Eine Regel *„BTC unter dem 10-Monats-Schnitt → in EURCV“* ist gemessen und **trägt nicht** (Spot §60, E-126).
  - Sie steigt im Mittel erst nach −28 bis −81 % aus und erst nach +30 bis +176 % wieder ein.
  - Die Monate draußen brachten im Mittel keinen Verlust, den man vermieden hätte.
- Die Spot-Mails enthalten deshalb **keine** Trend-Handlung.

### Stand 21.10.2026 — LLM-Prüfblock: Bilanz aller Prüfungen

- **Was der Block in der REGEL0-Mail heute ist:** eine Auskunft, kein Urteil mit nachgewiesenem Wert. Gemessen auf elf Wegen, keiner trägt (`Bilanz_LLM_Komponente_21_10.md`, E-125). Die Markierung *„trennt nicht“* bleibt.
- **Warum:** Er sieht dieselben Zahlen wie die Regel (die tragen für sich kaum). Nachrichten zu kleinen Werten gibt es praktisch nicht, und große Abstürze kommen ohne Vorankündigung in den Schlagzeilen des Vortags.
- ⚠️ Das Modell im Block (Gemini) kennt den Kursverlauf 2025 aus seinem Training. Ein Rückspiel auf 2025 wäre mit ihm kein sauberer Test.

### Stand 18.10.2026 — Haltedauer in der Positionsführung (E1–E3)

- **Ausstiegserinnerung nach 24 h:** Neben *„schließen“* steht der gemessene Fakt: Länger halten kostete 2025–26 im Mittel 0,3–0,4 % je weiteren Tag; 2024 war es umgekehrt, und das Marktumfeld ist vorab nicht erkennbar. Bei 5x und 3x kommt dazu, wie oft die Liquidationsschwelle binnen 24 h bzw. 7 Tagen erreicht wurde.
- **Nach 72 h noch offen:** **eine** zweite Mail *„REGEL0: X seit n h offen (Regel 24 h)“* mit der Führung der Position. Sie kommt nicht, wenn keine Position offen ist oder die Position schon vor dem Signal bestand (eigene Entscheidung). Sie wiederholt sich nicht.
- **Hebelführung (Mail und Statusseite):** je Position *„seit n h offen (Regel 24 h)“* mit dem REGEL0-Signal, zu dem sie gehört, oder *„eigene Entscheidung“*.
- ⚠️ **Fakt, kein Signal:** Die Zeilen ändern nichts an Stufe, Einsatz oder Regel; ob du länger hältst, entscheidest du.

### Stand 17.10.2026 — Spot-Mails: verkaufen oder in EURCV tauschen

- B1 (*Hälfte*), B3 (*ganze Position*) und B4 (*Reihenfolge*) nennen beide Wege: **verkaufen oder in EURCV tauschen**. Die Wahl liegt bei dir; gemessen ist der Ausstieg aus dem Coin. Keine steuerliche Aussage.

### Stand 17.10.2026 — Messstand im Betrieb (O21)

- **Zeile *Messstand im Betrieb*** in jeder REGEL0-Signalmail und im REGEL0-Bereich der Statusseite: seit 03.10. so viele Signale an so vielen **Tagen**, 24-h-Ertrag im Mittel mit **Spanne 99 %**, daneben die Messung 2025–26 (+0,55 %) und der Befund.
- **Befund:** *im Band der Messung* · *UNTER der Messung* (dann prüfen: Daten, Zuordnung, Regime) · *über der Messung* · *zu wenige Tage für ein Urteil* (unter 10 Tagen).
- ⚠️ **Lesart:** Ein Tag zählt wie eine Beobachtung, weil alle Signale eines Tages denselben Markt sehen. Der Messstand sagt, ob der Betrieb tut, was gemessen wurde – **nicht**, ob der Vorteil die Kosten schlägt.
- **Echte Trades** (Statusseite): je Trade das REGEL0-Signal oder *eigene Entscheidung*, Verzug und Haltedauer gegen die Regel 24 h.
- **Seit 17.10. (M1):** Die Zeile beginnt mit **deinen gemailten Signalen**, danach *alle REGEL0-Signale (Prüfung der Regel)*.
- **Deine Hebel-Trades** (Mail und Statusseite, B1/B2): je Trade Eigenkapital, **Wert zum Schlusskurs**, Gebühr und Ergebnis in EUR; Summe seit 03.10. und seit Beginn. ⚠️ Beim Schließen verkauft Bitpanda nur den Kreditanteil; der Rest liegt als Coin im Spot-Wallet. Das Eigenkapital ging als EURCV hinaus, darum zeigt die Bitpanda-Ansicht das Minus beim **EURCV**. Eine steuerliche Einordnung ist nicht Teil der Rechnung. Passt eine Buchung nicht, steht *NICHT berechnet*.

### Stand 17.10.2026 — Mails nach einer Unterbrechung (P11d)

- *„REGEL0 nachgeholt (n Std.) – Rechnung erfolgreich“*: kein Fehler. Die Rechnung hat verpasste Stunden nachgerechnet; die Mail nennt Stunden und Signale. Die Handlung (NB prüfen) kommt aus der Stillstandsmail.
- *„Job 'regel0_rechnung' fehlgeschlagen“*: echter Fehler – Datenbasis veraltet, eine Stunde nicht nachholbar, oder der Lauf selbst brach ab.

### Stand 17.10.2026 — Krypto-Markt (Season-Ampel) unter dem Makro-Umfeld (P19)

- **Abschnitt *Krypto-Markt (Season-Ampel)*** steht direkt unter dem Makro-Umfeld: Stufe und Stand (x von 3), je Bedingung Wert, ✔/✗ und Schwelle (BTC 91 T > +20 %, M2 J/J > +5 %, Stablecoins 91 T > +10 %), vor 30 und 90 Tagen, Breite, Netto-Liquidität, Fear & Greed; eingeklappt die Einstiegs-Kandidaten (A3) und der letzte Lauf mit der Revision der Stablecoins.
- **Was die Stufen bedeuten:** *kalt* keine Season-Lage · *ungewohnt* BTC läuft, das Geld fehlt (seit 2019 nie da gewesen) · *Vorlauf* das Geld ist da, BTC noch nicht · *Season-Klima* alle drei erfüllt · *Überhitzung* alle drei und die Breite hoch · *Ende* alle drei waren in 90 T erfüllt, jetzt nicht mehr. Eine neue Stufe **gilt** erst am 7. Tag in Folge.
- ⚠️ **Seit 18.10.2026 (E-124):** geprüft an **zwei** Zyklen (2017/18 außerhalb der Kalibrierung, 2020/21). Sie trennt Season-Phase und Bärenmarkt, den **Beginn** erkennt sie nicht genau vorab. Die **Mail beim Stufenwechsel ist an** (Handlung: *Vorlauf* → erste kleine Tranche möglich; *Season-Klima* → L aufbauen; *Überhitzung/Ende* → kein Neuaufbau). Sie kommt einmal je Wechsel der geltenden Stufe; *kalt* und *ungewohnt* lösen keine Mail aus. Für den Hebel gilt sie nicht (dort nicht messbar).
- **Quelle:** `agent/season_ampel.py`, Job `season_ampel` (07:30 und beim Start); Diagnose-Schlüssel `season_ampel`, Teilexport *SEASON-AMPEL (C1)*.
- **Marktscan (O43):** ruht seit P19 (`marktscan.aktiv: false`).

### Stand 17.12.2026 — Lage und Regelwahl (F, E-283 bis E-287) — Zielregelwerk, entschieden in P2, gebaut in P3

**Am laufenden Betrieb ist nichts geändert.** Das ist die entschiedene Grundlage für den Umbau.

| Was | Gilt | Entscheidung |
|---|---|---|
| **Langsame Lage** (Kryptophase, Geldpolitik, Risikoappetit, Konjunktur je Region und global) | nur **Information + Bewertung** (Rückblick mit Fallzahl); **kein Deckel**, keine Regelwahl; du gewichtest. **Spot Kern unberührt:** Zone/Kapitulation und Pause an q bleiben (q ist die Lage des Assets selbst, kein Regime; E-229, E-272) | E-283 |
| **Ereignisse der Lage** (Zustandswechsel, Termine aller Regionen, Schock/Krise, Depeg, Kapitulation; mit „bekannt am“ samt Uhrzeit) | neue Information: eine Regel darf daran **auslösen** oder für ein festes Fenster **sperren**, erst wenn sie nach ihrem Maßstab **trägt** | E-283 |
| **Laufende Trades** | an Ereignissen darf eine gemessene Regel **Senken/Schließen** empfehlen (gepaarter Vergleich Risiko gegen Chance, nach Abzug der ATR); nie aus dem Dauerzustand | E-284 |
| **Vor einem angekündigten Termin** (Makro aller Regionen; Monats-/Quartalsverfall der Optionen) | nur **Senken/Schließen laufender Hebel-Positionen**, gemessen; kein Meiden, kein Auslöser, nicht Spot | E-285, E-287 |
| **Takt** (tägliche/wöchentliche Verfälle, Funding-Abrechnung alle 8 h, Kalender) | **kein Ereignis**: weder Auslöser noch Sperre noch Vorfenster (Regel 1, Riegel 9); Funding-Höhe und offene Kontrakte sind Tageszustände → K | E-287, E-132 |
| **Ausgabe** | zu **jedem Ereignis** Information + Bewertung **und Auswirkung je Strategie, Horizont und Kombination** (Risiko und Chance; Gesamtmenge L1–L13, E-288/E-289); **eigene Lage-Mail** nur bei seltenen großen Ereignissen und Kumulation (E-289, A-a), auch ohne tragende Regel; eine Regel ist **Empfehlung**, die Handlung entscheidest du; Sperren bleiben sichtbar; Ort: Zusatz in Handlungsmail oder Statusseite (eigene Mail → F8) | E-286, E-288, E-223 |

**Riegel für jede solche Regel (E-283):** Parameter vorab · Selbsttest mit Ballung · Informationszeitpunkt mit Uhrzeit, Ertrag erst danach · beim
Hebel nur täglich bekannte Größen · alte Kandidaten nur über E-156 · Verblindung (E-200 A) · Holm · beim Hebel nie je Asset ordnen (Regel 3) ·
gepaarter Vergleich · Fenster darf nicht zum Dauerzustand werden · Fallzählung nach E-265.

**Darstellung der Ausgabe in der App (O, E-293/E-294, 17.12.2026):** Die Lage hat einen eigenen Reiter. **Wertungsfarbe** trägt nur eine
**Bewertung je Strategie**: Grün = Chance, Rot = Risiko, nur mit Befund nach Messnorm und Band ohne die Drift; sonst Grau = kein Befund.
Der Wechselfortschritt einer Lage-Größe ist ein Fakt (neutraler Balken), nie Wertungsfarbe; Gelb ist keine Wertungsstufe.
Die Kachelfarbe zeigt nur den Zustand der Kachel (neu · veraltet · Fehler); Kursrichtung (Kerzen, Tagesänderung) ist neutral.
Grün ist keine Handlungsanweisung (E-286); beim Hebel nie aus einem Asset-Rang (Regel 3), nie aus der Einordnung des LLM (E-187).
**Mails (O, E-295, 18.12.2026):** Kennung vor dem heutigen Betreff — [ALARM] · [HANDLUNG] · [LAGE] · [SYSTEM] · [ENTWARNUNG]; jede Störung, die bei offener
Hebel-Position einen Schutz blind macht, ist [ALARM]; [LAGE]-Mail höchstens einmal je Tag; kein Doppelversand (ein Ereignis, eine Mail; Ursache nennt Folgen);
Systemstörungen immer als Mail, Klingel nur bei Aufgabe (S-c). Z-3 bleibt unberührt (RG-6). Bau in P3.
**Einstellungen in der App (O, E-296, 18.12.2026):** von den Betriebswerten änderbar nur deine Betriebswahl (Schalter je Asset je Strategie, Watchlist,
Positionsgröße nach R, Strategie ausschalten); dazu Anzeige, Ton/stumm und Uhrzeit der [LAGE]-Mail; **Regelwerk und Schutz nur lesend** (Z-3, Mail gesamt, Liquidationswarnung/H15, Hebelstufe, Strategie einschalten, Messnorm); Schlüssel,
Empfänger, Quellen nie. Werte liegen am NB (Nachtrag E-44). Jede Änderung mit Rückfrage, Protokoll, Rücknahme; kein Handel. Aktion „Bitpanda-Abgleich jetzt“ (E-297) löst nur den
vorhandenen Lauf aus und ändert keinen Wert. Bau in P3.
**Desktop (O, E-298, 18.12.2026):** am Desktop dieselbe App als Web-App/PWA in Edge, Benachrichtigung über denselben FCM-Weg (E-292/E-295 gelten).
Der Betrieb am NB läuft künftig ohne Fenster unter dem bestehenden Watchdog (kein Windows-Dienst, kein Auto-Restart), gebaut mit dem Abbau der tkinter-GUI. Abnahme der Web-App in P3 nach neun Prüfungen mit festen Schwellen (E-299).
**Ausfall des NB (O, E-300, 18.12.2026):** jeder Bereich der App zeigt „Stand vor x min“ (NB-Zeitstempel). Den Ausfall des NB selbst meldet ein Wächter-Skript im Google-Konto: das NB schickt aus dem Scheduler ein Lebenszeichen (nur Zeitpunkt und „Hebel offen ja/nein“), bleibt es aus (höchstens 45 min, gemessen beim Bau), kommt **eine** Meldung — [ALARM] bei offenem Hebel, sonst [SYSTEM]; abmelden nur ausdrücklich mit Ablaufzeit (nie über Exit-Code/Herunterfahren); ein Absturz meldet der Watchdog dem Wächter. Abschluss: Stillstand-Mail nach dem Neustart bzw. leise Entwarnung nach Netzrückkehr, mit [ENTWARNUNG], wenn der Wächter gemeldet hat — begründete Ausnahme zu „ein Ereignis, eine Mail“ (unabhängiger Absender). Die Skript-Adresse ist ein Geheimnis wie `.env`. Bau in P3. Gehandelt wird über den bestehenden Chrome Remote Desktop (E-301): Sitzung trennen, nie abmelden; nach Absturz „Neu starten“ im Tray. Künftig startet das Programm bei deiner Anmeldung über den Autostart-Ordner (E-302; die Verknüpfung legst du an, sinnvoll mit dem PID-Fix in P3; bis dahin Start von Hand; kein Dienst, kein Neustart nach Absturz, keine automatische Anmeldung).
**Stufen der Aussagekraft im Dashboard (IA, E-306, 18.12.2026):** jede Einordnung trägt ihre Stufe — **A gemessen** (Messnorm, Band; nur hier
Wahrscheinlichkeit und Wertungsfarbe, E-294) · **B Muster** („k von n Episoden, sonst an x % der Tage, Gegenfall …“; ohne Grundquote keine Anzeige;
nach dem Blick gewählt = „ungeprüft“, E-63) · **C Wirkungsweg** (Literatur, Quelle genannt) · **D Lesart** (Analyst, „ungeprüft“). Die Messnorm bleibt
Maßstab der **Auslösung**, B–D sind **Einordnung**. Krypto mittel/lang: nie Prozentzahl. Dauer seit Rekord/Halving nur Information (Regel 1).

Die Tabelle „Flughöhe“ vom 16.10. darunter bleibt der **heutige Betrieb**. Ebene 3 „Termin“ ist dort Fakt mit Messwert (O52) — daran ändert sich
nichts, bis eine Regel nach dem neuen Maßstab trägt.

### Stand 19.12.2026 — Spot Kern BTC/ETH/SOL (N und IK, E-227 bis E-246, E-270 bis E-276, E-316 bis E-319, E-323) — Zielregelwerk, entschieden in P2, gebaut in P3

**Am laufenden Betrieb ist nichts geändert.** Alle Schwellen sind Ausgangswerte für P3, keine Messergebnisse (E-63: dieselben wenigen Zyklen wurden mindestens neunmal angesehen). Einzelheiten: IK-Voranalyse §4.4.8 und §4.4.9.

| Was | Gilt | Entscheidung |
|---|---|---|
| **Ziel** | langsam in Stufen bis zum Boden kaufen; zwei Risiken abwägen: zu früh alles ausgegeben, oder zu wenig investiert, wenn der Kurs dreht | E-316 |
| **Tiefe Zone** | Bewertungsmaß q von BTC ≤ 0,20; ETH und SOL folgen der BTC-Lage. Eine neue Tiefphase beginnt erst, wenn q dazwischen über 0,50 lag | E-236, E-246 |
| **Topf 1 Stufenkauf, rund 80 %** | je ein Drittel beim ersten Mal q ≤ 0,20 · 0,10 · 0,05. Was frei bleibt, kauft im weichen Übergang: ein Drittel nach einem Viertel des Wegs vom Tief zum alten Rekord, die Hälfte des dann freien nach der Hälfte des Wegs, der Rest bei q > 0,50. Braucht **keine** Kapitulation | E-317, E-318, E-319 |
| **Topf 2 Cashreserve, rund 20 %** | nur nach einer **echten Kapitulation**: ein Drittel dort, je ein Drittel an den nächsten zwei von: zweites Tief · ein Viertel · die Hälfte des Wegs. Ohne echte Kapitulation bleibt sie unangetastet, auch im neuen Bullenmarkt | E-318, E-319 |
| **Echte Kapitulation** (Bodenregel Fassung 2) | Tagessturz von mindestens 3 üblichen Schwankungen, am Vortag schon q ≤ 0,20, **und** hohes Volumen. Was „hoch“ heißt, misst P3; vorläufig 90. Perzentil nach Scheideweg §27.14 | E-229, E-230, E-317 |
| **Marken schrumpfen mit** | Rückgänge von BTC werden kleiner; deshalb Marken als Anteil des Wegs zum alten Rekord (logarithmisch), nie „100 % über dem Tief“ | E-317 |
| **Pause des Sparplans** | Maß q, Schwelle ist Messung; bis zur Freigabe still, nur Statusseite. Gesammelte Pause-Raten bleiben im eigenen Asset | E-243, E-272, E-274 |
| **Teilverkauf** | K1 (BTC) und K2 (ETH, SOL), je ein Zehntel, mit Vorbehalt; Erlös ist Entnahme, Wiedereinstieg offen | E-232, E-237, E-270 |
| **Mails** | eigene Mail für **jeden Kaufschritt** beider Töpfe, eine Mail für BTC, ETH und SOL gemeinsam, höchstens eine am Tag, Kennung [HANDLUNG], ohne Betrag, mit Vorbehalt; nach der Nachzeichnung 3 bis 6 je Tiefphase | E-323 |
| **Beträge** | das System nennt Anteile, nie Euro; Zusatzgeld zuerst BTC, dann ETH; kaufen und verkaufen tust du | E-233, E-239 |
| **Stufe** | Ziel „Signal (Ereignis)“, heute Bewertung mit Vorbehalt | E-242, E-244 |

Die Reserve in drei Runden 20/30/50 % der alten Kette (AZ-4 Baustein 3, 12.07.2026) ist für das Zielregelwerk abgelöst. Das Reserve-Minimum RM-4 ist Sicherheitsgeld und **nicht** Teil von Topf 2.

### Stand 19.12.2026 — Aktien, ETF, Metalle und Rohstoffe (Block E, E-320) — Zielregelwerk, Umsetzung erst, wenn Krypto trägt

| Was | Gilt | Entscheidung |
|---|---|---|
| **Klassen** | Aktien · Themen-ETF · Gold/Silber · Kupfer/Erdgas, jede mit eigenem Maß; nie über Klassen hinweg ordnen | E-222, E-320 |
| **Absicherung** | inverse ETF sind keine eigene Strategie, sondern Teil von „Risiko quer“; gemessen am Gesamtbestand, nur für Tage bis wenige Wochen | E-320 |
| **Frage und Horizont** | **wann** handeln, nicht welcher Wert; rund ein Monat, länger nur Information | E-320 |
| **Stufe** | Ziel Signal, heute Information; Führung vorhandener Werte vor Einstieg | E-320 |
| **Zugelassen** | nur steuereinfache Werte aus dem Wertpapierbereich von Bitpanda; keine Bitpanda Metals, keine Wertpapiere mit hinterlegtem Metall (Lesart) | E-321 |
| **Zweck** | **Ertrag** bei den eher sicheren Werten; ein Signal (Stufe 2 und 3) muss besser sein als Halten derselben Klasse | E-321 |
| **Sparplan** | nur breiter Aktien-ETF, besser 15 bis 20 Jahre; läuft durch, keine Raten-Mail, keine Pause | E-321 |
| **Stabile Grundlage** | ein breiter Aktien-ETF auf die ganze Welt; wird gehalten, kein Signal, Anzeige von Stand und Lage; Produkt und Rate legt der Nutzer fest; Aufnahme in P3 | E-322 |
| **Risikostufen** | 0 ruhig (Geldmarkt, kurze Anleihen) · 1 Grundlage (breite Aktien; Gold als Ergänzung) · 2 erhöht · 3 hoch (Minen, Themen, Einzelaktien) · 4 sehr hoch (BTC, ETH, BNB, XRP) · 5 extrem (SOL, übrige Altcoins) · nicht zum Halten (Erdgas, inverse ETF, Hebel). Einordnung, kein Signal, keine Schwelle | Voranalyse E §6.2 |
| **Daten** | Betrieb Bitpanda; Messen mit freien Reihen; Yahoo nie Grundlage einer Freischaltung | E-211, E-282, E-320 |

Die alte Multi-Asset-Kette (§16) ruht und ist dafür keine Vorgabe (E-67).

### Stand 19.12.2026 — Rolle der KI im Zielregelwerk (IK, E-303 bis E-315) — entschieden in P2, gebaut und gemessen in P3

| Was | Gilt | Entscheidung |
|---|---|---|
| **Maßstab** | jede KI-Funktion muss bei der Bewertung und der Wahrscheinlichkeit für Kauf, Halten oder Verkauf helfen | E-314 |
| **Nutzen** | KI nur mit nachgewiesenem Nutzen gegen die Fassung ohne KI; das System läuft auch ohne sie | E-313 |
| **Umfang** | Texte, Einwand und eigenes Urteil werden **getestet**; ein Urteil wird erst bei Nachweis gezeigt und **löst nie aus** | E-315, E-289 |
| **Standardfragen** | das System beantwortet feste Fragen selbständig, je Strategie, Handlung und Betragshöhe; kein Punkt spricht für sich allein dafür oder dagegen, und das Risiko, nicht investiert zu sein, zählt mit | E-315 |
| **Anzeige** | ganze Sätze nach festen Regeln, die Zahl klein darunter | E-311 |
| **Erste Messung** | Stichprobe zu Zinsterminen und Makrofragen als erste KI-Messung in P3 | E-309, E-310 |

### Stand 16.10.2026 — Flughöhe: was welche Ebene darf

| Ebene | Zeitskala | Rolle | belegt durch |
|---|---|---|---|
| 1 Makro | Monate | **Fakt** (Statusseite oben, Zeile in jeder Handlungsmail); keine Bremse | O53 nicht belegt (die ATR trägt es mit), O54 |
| 2 Markt-Regime kurz | Tage–Wochen | **Auskunft**; kein Gewicht, keine Sperre | 2.670 (24–120 h), 2.686 (30 T), §23.62 (7 T: Vorzeichen wechselt je Jahr) |
| 3 Termin | Stunden | **Fakt mit Messwert** in der REGEL0-Mail | O52 (×1,8 in 2 h, für REGEL0 nicht belegt) |
| 4 Asset-Lage | Signalstunde | **einziger Auslöser** (REGEL0) | 2.688 ff. |

⚠️ Eine Regime-Größe darf nur dann Gewicht oder Sperre werden, wenn ihr Vorzeichen **vorab** feststeht (in jedem Jahr gleich) und sie in einem Zustand **umkehrt** (Sperre) oder deutlich abschwächt (Gewicht). Die Prüfung läuft immer mit **Tagesblöcken**: Einstiege desselben Tages sehen dasselbe Regime.

## 14. Portfolio-Vollständigkeit — Cash-Sperren, Staking, Margin-Trading

**Zweck (2026-07-11, Nutzer-Fund):** eine Nachfrage zur Cash-Reserve-Anzeige
deckte auf, dass der von der App gesehene Portfoliowert deutlich kleiner war als
der tatsächliche (Bitpanda selbst zeigte 15.694,69 €, die App kam nur auf
9.934,31 € — eine Lücke von ca. 5.760 €, rund 37 % des echten Vermögens). Diese
Sektion hält fest, was die Lücke verursacht hat, was schon behoben ist, und was
bewusst offen bleibt.

### Gefundene Ursachen, im Detail geprüft

| Ursache | Betrag (Live-Test) | Status |
|---|---|---|
| In offener Bitpanda-Fusion-Limit-Order gebunden ("Committed Balance") | ~188 € | Erkannt + dokumentiert; RM-4 rechnete schon immer korrekt (siehe unten), Aktualität jetzt zusätzlich per automatischem Sync abgesichert |
| Aktuell gestakte Krypto-Bestände (ETH, SOL, AVAX, SUI, TAO, HYPE, NEAR, SEI, BNB) | ~2.435 € | **Behoben** — Anzeige (Portfolio-Tab, Remote-Seite) UND `risk_gate.py` (ETH-Ausnahme, siehe unten) |
| PLTR/VST: yfinance liefert nur USD, keine EUR-Umrechnung | ~660 € | **Behoben** |
| Historische, aktuell nicht offene Margin-/Hebel-Trading-Aktivität (Krypto) | — | Kein Handlungsbedarf (aktuell keine offene Position, Nutzer bestätigt) |
| Zwei offene Margin-Positionen in anderen Assetklassen | — | Bewusst außerhalb des Tool-Scopes |

### Committed Balance (offene Fusion-Orders)

Bitpanda sperrt den für eine offene Limit-Order benötigten Betrag sofort aus dem
Wallet-Guthaben (offiziell dokumentiert in den Bitpanda-Fusion-Terms als
"Committed Balance") — unsere `/fiatwallets`-Abfrage liefert bereits den
**bereinigten, wirklich freien** Betrag, das ist für RM-4 (Cash-Reserve-Minimum)
die korrekte, sicherheitsseitig richtige Zahl. Das Problem war nur, dass die
App nicht erkennen ließ, ob dieser Wert *aktuell* ist. **Behoben (2026-07-11):**
`database/db.py::get/set_cash_reserve_synced_at()` + neues Label im Portfolio-Tab
("Bitpanda-Sync: vor X Min") — bewusst OHNE Stale-Färbung wie bei Preisen, da ein
manueller Sync normalerweise stundenlang zurückliegt, ohne dass etwas falsch ist.

**Klargestellt (2026-07-11): keine Schätzung des gesperrten Betrags nötig.** Eine
ursprünglich angedachte Herleitung aus der Transaktionshistorie (Cash-Delta minus
sichtbare Trades/Transfers) erübrigt sich — `/fiatwallets` liefert den gesperrten
Betrag serverseitig bereits korrekt heraus, das war für RM-4 nie das Problem.
**Stattdessen umgesetzt: automatischer Sync alle 30 Minuten**
(damals `scheduler/background.py::refresh_bitpanda_cash_job`, neue Funktion
`importer/bitpanda_sync.py::sync_fiat_cash_from_bitpanda()`, aus dem bestehenden
manuellen Sync extrahiert) — damit RM-4 nie länger als eine halbe Stunde auf
einem veralteten Cash-Stand rechnet, ohne dass dafür die vollen Bestände
automatisch mitlaufen müssen (damals noch nicht möglich, siehe Kap. 6).
**Überholt (2026-07-16):** dank Staking-Verifikation läuft seither auch der
volle Bestandsabgleich automatisch im selben Takt (`refresh_bitpanda_
holdings_job`) — dieser Cash-only-Job wurde dadurch ersetzt, siehe Kap. 6.
Details/Verifikation: Memory `project-portfolio-vollstaendigkeit-cash-staking`.

### Staking-Sichtbarkeit

Gestakte Bestände sind über die normalen Bitpanda-Wallet-Endpunkte strukturell
unsichtbar (bereits länger bekannt, siehe `[[project-bitpanda-exchange]]`) — neu
ist, dass sich das jetzt **automatisch aus der Transaktionshistorie berechnen**
lässt, ohne eine eigene Order-API zu brauchen: jeder "stake"-Transfer bucht die
Menge aus der normalen Wallet ab, jeder "unstake"-Transfer wieder zu — der
verbleibende, noch nicht zurückgeholte Rest ist die aktuell gestakte Menge.

**Umgesetzt (2026-07-11):** `importer/bitpanda_avg_cost.py::compute_staked_quantities()`
läuft automatisch bei jedem "Einstandspreise berechnen"-Sync mit (kein
zusätzlicher API-Aufruf, nutzt dieselben bereits geladenen Transaktionen), neue
Spalte `holdings.staked_quantity`. Portfolio-Tab und Remote-Steuer-Seite zeigen
den gestakten Anteil jetzt separat ausgewiesen im Gesamtwert.

**Jetzt auch in `risk_gate.py` berücksichtigt (2026-07-11, eigene Planungs-
Session).** Die zunächst bewusst zurückgestellte Einbindung (RG-6-unantastbare
Datei) wurde nachgeholt: `_portfolio_values_usd()` zählt `staked_quantity`
seitdem additiv zu `quantity` — sowohl in die Gesamtwert-Basis (RM-1/RM-2) als
auch, für Stablecoins, automatisch in die Cash-Reserve (RM-4), da der
bestehende Stablecoin-Filter dieselbe erweiterte Zahl liest. **Eine
Ausnahme:** ETH ist laut Nutzer-Erfahrung der einzige Bitpanda-Staking-Fall,
bei dem Un-/Restaking bisher nicht instant möglich war (alle anderen bisher
gestakten Assets waren es) — ETH-Staking bleibt deshalb konservativ (Z-1) von
der Risikoberechnung ausgeschlossen (`STAKING_ILLIQUID_SYMBOLS`-Konstante in
`risk_gate.py`), mit einer sichtbaren Hinweiszeile im Check-Protokoll. Live
gegen die echte DB verifiziert: Gesamtwert-Basis stieg um ~1.949 USD (die
gestakten Nicht-ETH-Bestände), die ~832 USD gestaktes ETH blieben korrekt
außen vor.

### Margin-/Hebel-Trading — Rahmenbedingungen jetzt vollständig entschieden (2026-07-14)

**Status: komplett fertig.** Alle sechs Phasen (Screening, Risiko-/
Liquidationsformeln, Positions-Rekonstruktion, Cerebras-Anbindung +
KI-Empfehlung, Budget-Allocator, UI-Tab) sind gebaut und gegen echte Daten
verifiziert. Hebel-Empfehlungen laufen vollautomatisch im 15-Min-Takt, mit
demselben Tagesbudget wie Marktscan und deine Spot-Signal-Rotation, UND sind
jetzt im neuen "Hebel"-Tab in der App selbst sichtbar. Volle technische
Herleitung in `docs/hebel_positionsformel.md`, hier die für dich relevante
Zusammenfassung.

**RM-10 korrigiert:** stand bisher als "nur Long, kein Short" — das war aber
nur ein Bitpanda-Fakt (Bitpanda kann aktuell kein Short ausführen), keine
bewusste Risiko-Entscheidung gegen Short. **Short bleibt Teil der Empfehlungs-
Logik** (rein beratend wie überall sonst — der Agent führt nie selbst aus),
du bekommst also auch Short-Empfehlungen angezeigt, kannst sie aktuell nur
nicht über Bitpanda direkt umsetzen.

**Echte Bitpanda-Margin-Historie ausgewertet** (rein lesend, dieselbe API wie
beim Bestände-Abgleich): 185 vollständig geschlossene Positionen (22.09.2025
bis 07.05.2026) chronologisch rekonstruiert (Korrektur 2026-07-14: die
ursprünglich hier notierte Zahl 311 war ein Bug im ersten Auswertungs-Skript
— 126 Phantom-Einträge ohne echten Wert wurden mitgezählt; beim Bau des
richtigen, wiederverwendbaren Codes aufgefallen und korrigiert):
- Genutzter Hebel real: klare Bitpanda-Stufen 2x/3x/5x/10x, Ø 6,44x je
  Einzelkauf — **`max_hebel` deshalb von 3x auf 10x angehoben**, der alte
  Wert war niedriger als deine eigene bisherige Praxis
- Ø Haltedauer nur 1,1 Tage (Min 0, Max 16,7) — laut dir Marktreaktion, keine
  bewusste Kurzfrist-Strategie
- **4 wahrscheinliche Liquidationen erkannt**, obwohl Bitpandas API das nicht
  extra kennzeichnet — über eine Gebühren-Auffälligkeit gefunden (die
  betroffenen Closes zeigten ca. 1 Prozentpunkt mehr Gebühr als normal, exakt
  Bitpandas dokumentierte Zwangsliquidations-Gebühr). Bewusst **keine
  Testposition mit echtem Geld** eröffnet, um das weiter zu prüfen — die
  vorhandenen Daten waren überzeugend genug.

**Liquidationspreis-Formel (Schätzung, nie Bitpandas exakter Wert):**
Bitpanda veröffentlicht die genaue Formel nicht — unsere Schätzung ist bewusst
konservativ (zeigt Liquidation eher zu früh als zu spät an):
```
Long:  Liquidationspreis ≈ Entry × (1 − 1/Hebel + Tage_gehalten × 0,0018)
Short: Liquidationspreis ≈ Entry × (1 + 1/Hebel − Tage_gehalten × 0,0018)
```
Die 0,18 %/Tag-Finanzierungsgebühr lässt den Wert mit der Zeit näher rücken,
auch ohne Kursbewegung — gegen die echte Historie geprüft, passt gut (nur
0,08 Prozentpunkte Abweichung im Schnitt).

**Positionsgröße bei Hebel — eigener, niedrigerer Risikowert:** Bei Spot
riskierst du 2 % pro Trade (RM-1). Bei Hebel setzen wir das bewusst auf
**1 %** herunter — Gründe: Kurs kann in schnellen Bewegungen über den
Stop-Loss hinweg direkt Richtung Liquidation springen (Slippage), dazu
kommt die laufende Gebühr, und die 4 echten Liquidationen zeigen, dass das
kein theoretisches Risiko ist. Der gewählte Hebel wird zusätzlich so
gedeckelt, dass zwischen Stop-Loss und geschätztem Liquidationspreis immer
ein Sicherheitsabstand bleibt (15-20 %) — ein weiter Stop-Loss erlaubt also
automatisch nur einen niedrigeren Hebel.

**Automatische Positions-Verfolgung (statt manueller Bestätigung) — gebaut:**
⭐ **Seit 16.10.2026 (P11b):** Die Positionen kommen aus dem **Buch je Symbol** der neuen Bitpanda-Schnittstelle (`importer/hebel_buch.py`, `/v1/operations`), eine Zeile je Lebenszyklus. Liquidationen sind ausdrücklich gekennzeichnet; die Rekonstruktion aus `/wallets/transactions` unten ist abgelöst (Befund 2.679). Die alten Zeilen stehen in `hebel_positions_alt_bis_16_10`.
Sobald eine Hebel-Position wirklich offen ist, erkennt die App das
**automatisch** aus deinen echten Bitpanda-Transaktionen (`importer/
bitpanda_margin_positions.py`, alle 15 Min huckepack auf dem Hebel-
Screening-Takt) — keine manuelle "ich hab's umgesetzt"-Bestätigung wie bei
Spot-Signalen nötig. Grund: bei "den fragilsten, zeitkritischsten Positionen"
(deine eigene Einordnung) ist eine vergessene manuelle Bestätigung besonders
riskant. Der geschätzte Liquidationspreis wird bei jedem Tick mit den echten
verstrichenen Tagen neu berechnet. Aktuell hast du keine offene Hebel-
Position — dieser Pfad ist gebaut und mit einer künstlichen Testposition
durchgespielt, aber noch nicht an einer echten offenen Position beobachtet.

**Zusätzliche Sicherheitsregel aus AZ-7:** in einem Extrem-Krise-Regime wird
Hebel komplett deaktiviert, unabhängig von der reinen Rechnung; ansonsten
tendiert die Empfehlung zum unteren Ende des sicher berechneten Hebel-
Korridors statt zum Maximum.

**KI-Empfehlung selbst (Cerebras + Analyst) — gebaut:** aus einem
Screening-Kandidaten wird jetzt eine vollständige Empfehlung mit Begründung,
Kurszonen, Hebel-Vorschlag und Halte-Kriterium (gleicher Aufbau wie bei
Spot-Signalen, plus Hebel-spezifische Felder wie "Einmal-Trade vs.
Swing-Strategie"). Läuft über Cerebras (zweite, kostenlose KI-Ebene neben
Groq) statt über dein bestehendes Groq-Tagesbudget, damit die Hebel-
Empfehlungen die knappe Spot-/Marktscan-Kapazität nicht verdrängen. Dein
gewählter Hebel-Vorschlag wird - wie überall im System - nie blind
übernommen: die Sicherheitsregeln oben (Liquidations-Sicherheitsmarge,
Extrem-Krise-Deaktivierung) werden danach nochmal deterministisch erzwungen.
Echt gegen die Produktions-DB getestet: für AIOZ (ein automatisch erkannter
Short-Kandidat) kam eine vollständige, plausible Empfehlung heraus (Short-
Eröffnung, 5-facher Hebel, Kurszonen samt Liquidationspreis-Schätzung).

**Budget-Allocator — gebaut:** entscheidet jetzt automatisch, wann welcher
Kandidat (Hebel/Marktscan/Spot-Rotation) eine echte KI-Analyse bekommt,
verteilt über euer gemeinsames Tagesbudget (siehe
`docs/budget_queue_design.md`) - läuft huckepack auf dem 15-Min-Hebel-
Screening-Takt. Der fixe tägliche 05:00-Uhr-Job für Spot-Signale ist damit
entfallen (der Allocator übernimmt Spot-Rotation jetzt viel häufiger mit),
der manuelle "Fällige Signale jetzt berechnen"-Button bleibt trotzdem
bestehen. Wichtiger Fund dabei: Cerebras (deine zweite, kostenlose KI-Ebene)
hat ein echtes, deutlich größeres Tageslimit als bisher angenommen (~166
statt Groqs ~15-18 Analysen/Tag) - Hebel-/Marktscan-/Spot-Empfehlungen
können dadurch bei Bedarf automatisch auf Cerebras ausweichen, ohne dein
Groq-Kontingent zu belasten.

**Neuer "Hebel"-Tab in der App — gebaut:** zeigt die zuletzt berechnete
Empfehlung je Symbol (gleicher Aufbau wie der Signale-Tab), noch nicht
analysierte Screening-Kandidaten (optisch abgesetzt, mit einem "Jetzt
analysieren"-Button für den sofortigen manuellen Einzel-Wunsch), sowie ein
kompaktes Panel mit deinen aktuell offenen Hebel-Positionen. Damit ist die
komplette Hebel-Roadmap (alle 6 Phasen) abgeschlossen.

### Nachtrag (2026-07-17): Mistral als neue zweite Fallback-Stufe, Cerebras-Rückbau vorbereitet

**Auslöser:** Cerebras beendet seinen kostenlosen API-Tier zum **2026-08-16**
(siehe Memory `project_cerebras_free_tier_aenderung_2026-08-16`) — nach dem
$5-Einmalguthaben ist die API ohne echte Bezahlung nutzlos (harter Stopp,
kein Auto-Billing, aber auch keine dauerhafte Lösung). Ausgiebige Recherche
über vier Runden (Cerebras' eigene PayGo-FAQ, NVIDIA NIMs echte Terms of
Service, Groq/Cerebras/Mistral/Gemini-Vertragsvergleich) führte zu:

- **Mistral** übernimmt Cerebras' bisherige Rolle als zweite Fallback-Stufe —
  echt im eigenen Kontingent-Dashboard des Nutzers verifiziert:
  `mistral-small-2506` mit **2.250.000 Tokens/Min, 5 Anfragen/Sek. (≈ 300/Min)**
  — ca. 20x mehr als Geminis Kapazität. Vertraglich zudem günstiger als
  Gemini: keine EWR/CH/UK-Sonderklausel, keine Warnung vor vertraulichen/
  Finanzdaten, Trainings-Nutzung im Free-Tier abwählbar.
- **Gemini** bleibt integriert, rutscht aber bewusst auf die letzte, seltenste
  Fallback-Stufe zurück — von allen vier Anbietern vertraglich die
  ungünstigsten Bedingungen (EWR/CH/UK-Sonderklausel + explizite Warnung vor
  vertraulichen/Finanzdaten + nicht abwählbare Trainings-Nutzung).
- **NVIDIA NIM** wurde anhand der echten Terms of Service (PDF-Primärquelle)
  endgültig abgelehnt — Produktivbetrieb ist ohne kostenpflichtige
  Enterprise-Lizenz vertraglich verboten, kein Grenzfall für ein Hobby-Projekt.
- **Neue Ziel-Reihenfolge:** Groq → Mistral → Cerebras (nur noch bis
  2026-08-16) → Gemini.

**Echter Nebenfund + Bugfix:** Cerebras war bisher an zwei Stellen
UNBEDINGT vorausgesetzt statt optional (anders als Gemini) —
`agent/krypto/budget_allocator.py`s drei `calls`-Listen hängten
`("cerebras", ...)` ohne Existenz-Check an, UND
`scheduler/background.py::hebel_screening_job()` ließ den kompletten
Budget-Allocator nur laufen, `if groq_client is not None and cerebras_client
is not None` — ohne CEREBRAS_API_KEY wäre der gesamte Allocator
stillgelegt worden, nicht nur die Cerebras-Stufe. Beide Stellen jetzt
korrigiert (Cerebras ist jetzt genauso optional wie Gemini/Mistral) — die
Entfernung zum 2026-08-16 ist damit nur noch "Key aus `.env` löschen", kein
weiterer Code-Eingriff nötig.

**Neu:** `api/mistral.py::MistralClient` (identisches `.chat()`-Interface wie
Groq/Cerebras/Gemini). Verdrahtet in `budget_allocator.py`,
`signal_batch.py::run_signal_batch()`, `scheduler/background.py`, `main.py`,
`ui/app.py`/`ui/hebel_view.py`/`ui/signals_view.py`, `remote/server.py`
(API-Status-Karte). Verifiziert: 8 synthetische Tests (Fallback-Reihenfolge,
Cerebras-Optionalität, Gate-Bugfix, `llm_model_label()`-Erkennung,
Tk-Smoke-Test) plus ein echter Live-API-Testaufruf gegen `api.mistral.ai`
(2026-07-17, nachdem der Nutzer den Key in die `.env` eingetragen hat):
einfacher Chat-Call sowie ein Call mit
`response_format={"type": "json_object"}` (exakt das Format aus
`analyst.py:656`) beide erfolgreich — Mistral verhält sich formatkompatibel
zu den anderen drei OpenAI-kompatiblen Anbietern.

### Nachtrag (2026-07-17, gleicher Tag): Korrektur — Cerebras sofort vollständig entfernt statt bis 2026-08-16 auslaufen zu lassen

Der oben dokumentierte Plan ("Cerebras bleibt bis 2026-08-16 als dritte
Stufe aktiv") war der zum damaligen Zeitpunkt abgesegnete Stand. Der Nutzer
hat sich nach Sichtung der Remote-Steuer-Seite (Provider-Performance zeigte
weiterhin echte Cerebras-Calls) explizit umentschieden: Cerebras sollte
bereits jetzt vollständig durch Mistral ersetzt werden, einzige Ausnahme
der `CEREBRAS_API_KEY` in `.env` (Wert unverändert, nur als obsolet für die
Produktion kommentiert).

**Umgesetzt:** `api/cerebras.py` gelöscht; `cerebras_client`-Parameter und
alle Cerebras-Zweige aus `main.py`, `agent/krypto/budget_allocator.py`
(inkl. `cerebras_taegliches_budget`, `AllocationResult`-Felder, alle drei
`calls`-Listen), `scheduler/background.py`, `ui/app.py`/`ui/hebel_view.py`/
`ui/signals_view.py`, `agent/krypto/signal_batch.py`,
`agent/krypto/llm_provider.py::llm_model_label()` und
`remote/server.py::API_HEALTH_GROUPS` entfernt. **Aktive Fallback-Kette
jetzt: Groq → Mistral → Gemini.**

Bewusst NICHT angetastet: historische DB-Einträge mit `"cerebras:..."`-
Provider-Präfix (Provider-Performance-Statistik) sowie
`provider_from_label()` (bleibt generisch, liest Altbestand weiterhin
korrekt). Details siehe Memory
`project_cerebras_free_tier_aenderung_2026-08-16.md`, Abschnitt "KORREKTUR".

### Nachtrag (2026-07-17): Selektiver Desktop↔Notebook-Sync für manuelle Einstandspreise

**Auslöser:** beim Vervollständigen der Einstandspreise für 13 Bitpanda-
"Stocks"-Positionen (Aktien/ETF/Rohstoffe — Kostenbasis lässt sich hier NICHT
automatisch aus Bitpanda-Transaktionen berechnen, da diese Produktklasse im
`/wallets/transactions`-Feed gar nicht auftaucht, live bestätigt) stellte sich
die Frage, wie diese manuellen Werte zuverlässig aufs 24/7-Notebook kommen,
ohne dabei die dortige, laufend selbst erzeugte Produktivdaten-Historie
(`signals`/`hebel_*`/`price_history*`/`macro_snapshot`/`marktscan_candidates`/
`api_health_status`) durch eine volle DB-Kopie zu überschreiben.

**Lösung:** `database/db.py::HOLDINGS_MANUAL_OVERRIDES_PATH`
(`data/holdings_manual_overrides.json`, gitignored wie `Assets.xlsx`) —
enthält ausschließlich `{symbol: avg_buy_price_manual_eur}` für alle Zeilen
mit gesetztem Override.
- `export_holdings_manual_overrides()` schreibt diese Datei automatisch bei
  jedem Aufruf von `set_holding_avg_buy_price_manual()` neu (egal ob über den
  Portfolio-Tab-Dialog oder ein Skript) — kein manueller Export-Schritt.
- `import_holdings_manual_overrides()` liest sie automatisch bei jedem
  `init_db()`-Durchlauf (also bei jedem App-Start) ein und schreibt die
  Werte in die lokale `holdings`-Tabelle zurück — NUR für Symbole, die dort
  bereits eine echte Zeile haben (keine Phantom-Zeilen; die Zeile selbst
  entsteht ausschließlich über den echten Bitpanda-Bestandsabgleich).
  Idempotent, berührt keine andere Tabelle.

**Für den USB-Stick-Sync (siehe Memory `reference_usb_sync_workflow.md`)
bedeutet das:** ab jetzt genügt es, diese eine kleine JSON-Datei mitzunehmen
statt der gesamten `tradinginfotool.db` — sie wird beim nächsten Start auf
dem Zielgerät automatisch angewendet, ohne dort laufende Produktivdaten zu
gefährden. Verifiziert: echter Simulationstest (Kopie der Produktions-DB,
Overrides zurückgesetzt, `init_db()` komplett durchlaufen lassen — Werte
korrekt wiederhergestellt) plus Phantom-Symbol-Schutztest (unbekanntes Symbol
in der JSON legt keine neue `holdings`-Zeile an) plus Regressionstest (frische
leere DB, `init_db()` läuft fehlerfrei durch).

### Nachtrag (2026-07-17): BUGFIX — "Nur Long" griff nicht bei offenen Short-Positionen

> **ÜBERHOLT seit 2026-08-05.** Beide hier beschriebenen Filter sind entfernt —
> der Schalter steuert nur noch Anzeige und Versand (siehe Kap. 6, „Schalter
> ‚Nur Long' für Hebel — UMGEBAUT"). Der Abschnitt bleibt stehen, weil er die
> **Fehlerursache** erklärt, die auch nach dem Umbau gilt: das LLM wählt seine
> Richtung frei, ein Filter auf `trigger.richtung` erfasst das nicht. Genau
> deshalb sitzt der Filter jetzt am Versand statt in der Verarbeitung.
> Bemerkenswert: die damalige Beobachtung „`_notify_hebel_signal()` prüft die
> Richtung seinerseits nicht" ist seit dem Umbau **behoben** — dort sitzt sie
> jetzt.

**Auslöser:** Nutzer meldete weiterhin unnötige Short-Empfehlungs-E-Mails,
obwohl `hebel_richtung_modus: nur_long` (Einstellungen-Dialog) aktiv war.

**Ursache gefunden (Code-Review, nicht nur Vermutung):** die Einstellung
filterte in `budget_allocator.py` nur `hebel_pending` (frisch entdeckte
Trigger-Kandidaten, seit 2026-07-15 so gebaut). Die zweite, unabhängige
Kandidatenquelle `_offene_positionen_als_kandidaten()` (seit 2026-07-16,
garantiert bestehenden offenen Hebel-Positionen eine regelmäßige KI-
Neubewertung) hatte **keinen** Richtungsfilter — offene SHORT-Positionen
wurden weiterhin unbegrenzt dem LLM vorgelegt, neue Signale erzeugt, und
`scheduler/background.py::_notify_hebel_signal()` prüft die Richtung
seinerseits nicht (nur `action != HALTEN`) — jedes daraus entstehende
Signal wurde gemailt.

**Fix:** derselbe `if hebel_richtung_modus == "nur_long":`-Filter
(`richtung == RICHTUNG_LONG`) jetzt auch auf `_offene_positionen_als_
kandidaten()`-Ergebnisse angewendet, bevor der Cooldown-Filter läuft —
konsistent mit der bereits bestehenden Filterung von `hebel_pending`.

**Verifiziert:** echter End-to-End-Lauf gegen `run_budget_allocator()` mit
einer echten temporären SQLite-DB (zwei offene Positionen: BTC LONG, ETH
SHORT) — im Modus `nur_long` erreicht nur BTC den (gemockten) LLM-Aufruf,
ETH wird korrekt herausgefiltert. Regressionstest: im Modus `beide` erreichen
weiterhin beide Positionen den LLM-Aufruf (keine Verhaltensänderung für den
Standardmodus).

### Nachtrag (2026-07-17): Regelwerk-Überarbeitung nach LINK-Fall — vier Punkte

**Auslöser:** dieselbe LINK-Empfehlungsfolge (ERÖFFNEN 5x LONG während
bereits erkanntem `baer`-Regime, 20 Stunden später fast wortgleiches
HEBEL_SENKEN) warf eine grundsätzlichere Frage auf als der Long/Short-Bugfix
oben: sollte ein 5x-gehebelter Long überhaupt eröffnet werden, WÄHREND das
Regime selbst schon bärisch eingestuft ist? Nutzer-Einschätzung: ein rein
mathematischer Konfidenz-Schwellenwert (R-5.10) reicht dafür nicht aus
("deterministisch dumm"). Vier konkrete Nachbesserungen, alle deterministisch
UND als expliziter Fakt fürs Modell selbst:

**1. Bisher ungenutzte Modell-Wahrscheinlichkeiten jetzt scharf geschaltet:**
das Modell erzeugt bei jedem Signal ohnehin eine Drei-Szenario-Prognose
(`forecast.bull/base/bear.probability_pct`) — bisher nur zur Anzeige, von
keiner Gate-Logik gelesen. Neu: liegt die Gegenszenario-Wahrscheinlichkeit
(Bear bei LONG, Bull bei SHORT) über `gegenszenario_wahrscheinlichkeit_
schwelle_prozent` (Config, Startwert 35%), wird der maximal erlaubte Hebel
zusätzlich auf `gegenszenario_hebel_deckel` (Startwert 3.0) gedeckelt.

**2. Regime-Richtungs-Konflikt (der eigentliche LINK-Auslöser):** eine
Position GEGEN das aktuelle Regime (LONG im `bär`-Regime, SHORT im
`bulle`-Regime) ist eine gehebelte Gegen-Trend-Wette — strukturell riskanter
als beides einzeln. Zwei Ebenen: (a) expliziter Fakt
`regime.richtungs_konflikt_mit_trigger` im Fakten-JSON, das Modell soll das
selbst gegenrechnen (Prompt-Regel 2 entsprechend erweitert); (b)
deterministischer Rückfall-Deckel `regime_konflikt_hebel_deckel` (Startwert
3.0) in `hebel_risk_gate.py::post_check_hebel()`, unabhängig davon ob das
Modell den Konflikt selbst berücksichtigt hat.

**3. `HEBEL_SENKEN` war bisher weder konkret noch ehrlich ausführbar:**
bedeutet praktisch "Eigenkapital nachschießen" (kein Ein-Klick-Vorgang in der
Bitpanda-App), aber (a) es gab nie eine konkrete EUR-Zahl dafür — neue Spalte
`hebel_senkung_eigenkapital_nachschuss_eur`, deterministisch berechnet
(Ziel-Eigenkapital = Positionswert / Ziel-Hebel, Differenz zum aktuellen
Eigenkapital); (b) der Ausführbarkeits-Hinweis war stumm dazu — jetzt
explizit erweitert ("Erfordert manuellen Eigenkapital-Nachschuss von ca. X
EUR … kein Ein-Klick-'Hebel senken'"). **Nebenfund dabei:** `HEBEL_SENKEN`
bekam bisher NIE ein `hebel_final` (war nicht in `_HEBEL_ACTIONS_MIT_HEBEL`
enthalten, dieser Zweig existierte für `HEBEL_SENKEN` schlicht nicht) — ohne
das wäre der konkrete Nachschussbetrag nie berechenbar gewesen. Bewusst OHNE
CRV-Pflicht (eine Risikoreduktion braucht keine Chance-Risiko-
Rechtfertigung), aber MIT denselben Sicherheits-Deckeln wie ERÖFFNEN
(gemeinsamer Helper `_hebel_deckel_kandidaten()`, Refactoring ohne
Verhaltensänderung für die bestehenden drei Aktionen).

**4. Keine Erkennung wiederholter, wirkungsloser Empfehlungen:** die zweite
HEBEL_SENKEN-Empfehlung wusste nichts von der ersten, unwirksam gebliebenen.
Neu: `_build_position_aktuell_facts()` vergleicht den `hebel_effektiv` der
offenen Position mit dem `hebel_final` des letzten Signals für dasselbe
Symbol+dieselbe Richtung (`database/db.py::get_hebel_signal_history()`,
limit=1) — bei unverändertem Hebel UND mindestens 2 Stunden verstrichener
Zeit wird `vorherige_hebel_empfehlung_nicht_umgesetzt` als eigener Fakt
mitgegeben, das Modell soll explizit darauf eingehen statt wortgleich zu
wiederholen (Prompt-Regel 3 entsprechend erweitert).

**Verifiziert:** 7 isolierte Testfälle in `hebel_risk_gate.py` (Regime-
Konflikt LONG/SHORT, Gegenszenario-Deckel, Normalfall unverändert,
HEBEL_SENKEN mit/ohne Konflikt), 5 isolierte Testfälle in
`_build_position_aktuell_facts()` (Wiederholung erkannt/noch zu frisch/
umgesetzt/kein Vorsignal/nur-HALTEN-Vorsignal), sowie ein echter
End-to-End-Lauf durch `generate_hebel_signal()` mit **ETH statt LINK**
(bewusst ein anderes Symbol, um Generik zu belegen — nichts an der neuen
Logik ist LINK-spezifisch): offene ETH-LONG-Position bei 5x, eine 20 Stunden
alte, unwirksame HEBEL_SENKEN-Empfehlung, `bär`-Regime, gemocktes LLM-Signal
mit 45 % Bear-Wahrscheinlichkeit — Ergebnis bestätigt alle vier Punkte
gleichzeitig (Konflikt-Fakt gesetzt, Wiederholungs-Fakt gesetzt, `hebel_final`
korrekt auf 3.0 gedeckelt, Eigenkapital-Nachschuss korrekt auf 66,67 EUR
berechnet). Regressionstest des Long/Short-Bugfixes von weiter oben lief
danach unverändert erfolgreich durch.

---

## 15. Offene / vorläufige Werte — die naheliegendsten Kandidaten für spätere Anpassung

Diese Werte sind laut Spezifikation ausdrücklich **vorläufig** (`[OFFEN]`-markiert) und
noch nicht durch echte Ergebnisse verifiziert — sie sind der wahrscheinlichste
Startpunkt, sobald Backward-Tracking/Outcome-Daten vorliegen:

- RM-2 Core-Allokations-Limit (35 % für BTC/ETH) — nachträglich erhöht, weil die reale
  BTC-Allokation das alte 25%-Limit überschritt; "BTC hat den Lead"-Frage insgesamt
  noch nicht grundsätzlich besprochen.
- Small-Cap-Budget je Regime (0/4/8/12/15 %)
- Mindest-Konfidenz je Regime (85/75/65/60/60 %)
- Die vier Gewichte je Regime (Technik/Fundamental/Momentum/Makro)
- RG-4 Makro-Multiplikator (`risikoappetit_faktor`, aktuell fix auf 1,0)
- RM-10 max. Hebel (10x, 2026-07-14 gegen echte Bitpanda-Historie kalibriert,
  aktuell ohnehin deaktiviert) — Liquidations-Sicherheitsmarge (15-20 %, Mitte
  0,175 als Startwert) und die Hebel-Trigger-Schwellenwerte selbst (OI-Änderung
  ±3 %, Kursänderung ±2 %, Long-Anteil 75 %/25 %) sind noch unbestätigte
  Platzhalter, siehe `docs/hebel_positionsformel.md`
- **NEU (2026-07-11):** die ETH-Ausnahme in `risk_gate.py`
  (`STAKING_ILLIQUID_SYMBOLS`, siehe Kap. 14) beruht auf einer einzelnen
  Nutzer-Erfahrung, nicht auf einer systematischen Prüfung aller Bitpanda-
  Staking-Produkte — bei künftigen neuen gestakten Assets prüfen, ob die Liste
  erweitert werden muss.
- **ERLEDIGT, war hier gelistet (2026-07-11):** eine Schätzung des in offenen
  Fusion-Orders gebundenen Cash-Betrags erwies sich als unnötig — `/fiatwallets`
  liefert den korrekten, bereinigten Betrag bereits serverseitig; gelöst wurde
  stattdessen die Aktualität per automatischem 30-Minuten-Sync (Kap. 6/14).
- **ERLEDIGT, Design UND Code (2026-07-14):** RM-10/RM-11 (Hebel) Positions-
  Rekonstruktion aus den `margin_trading.*`-Transaktions-Tags (Kap. 14) —
  Logik gegen 185 echte historische Positionen (korrigierte Zahl, siehe dort)
  erfolgreich getestet, läuft automatisch alle 15 Min. Aktuell keine offene
  Position zum Live-Beobachten.
- **KORRIGIERT (2026-07-16), echter Nutzer-Fund an einer offenen LINK-
  Position:** `estimate_liquidation_price()` ignorierte den unbekannten
  Bitpanda-Maintenance-Margin-Puffer komplett — Bitpandas realer
  Liquidationspreis lag ~7% HÖHER (LONG, löst früher aus) als die alte
  Schätzung, also in die unsichere statt die dokumentierte "lieber zu früh
  warnen"-Richtung. Fix: `liquidations_sicherheitsmarge_relativ` (bisher nur
  in `max_safe_hebel()` verwendet) wird jetzt auch in die Liquidationspreis-
  Schätzung selbst eingerechnet, mathematisch aus Eigenkapital/Positionswert-
  Verhältnis hergeleitet (nicht nur genähert) — mit dem empirischen Wert
  reproduziert die Formel den echten Fall fast exakt. Auch geprüft:
  Bitpandas öffentliche API bietet keinerlei Einsicht in offene Stop-Loss-/
  Take-Profit-Limit-Orders (weder eigener Code noch offizielle Doku kennen
  einen solchen Endpunkt) — nur Wallet-Salden und bereits ausgeführte
  Trades sind zugänglich. Volle Details: `docs/hebel_positionsformel.md`.
- **NEU (2026-07-12):** Boden-Zielzone (Abschnitt 4, `config.yaml
  boden_zielzone:`) — `reifegrad_daempfer_staerke` (0,15), `equities_baermarkt_
  schwelle_prozent` (20), `equities_baermarkt_lookback_jahre` (5),
  `equities_overlay_shift_std` (0,2) sind erste plausible Startwerte, noch nicht
  gegen echte Ergebnisse validiert. `equities_baermarkt_verknuepfung: entweder`
  ist dagegen eine bewusste, feste Nutzer-Entscheidung (kein `[OFFEN]`).
- **NEU (2026-07-15):** `budget_allocator.spot_cooldown_stunden` (20 Std.,
  Kap. 6) — erster plausibler Startwert für den neuen Spot-Rotation-Cooldown
  (< 24 Std., damit die tägliche Rotation nicht durch feste Tick-Zeiten
  driftet), noch nicht gegen mehrere Tage echten Betrieb verifiziert.
- **NEU (2026-07-16):** `budget_allocator.spot_cooldown_stunden_kern` (10
  Std., Kap. 6) — erster plausibler Wert für die kürzere Kern-Cooldown-Stufe
  (core/gehaltene Assets), ebenfalls noch nicht über mehrere Tage echten
  Betrieb verifiziert.
- **ERLEDIGT (2026-07-17), war hier gelistet (2026-07-16):** Hebel hatte
  noch keine "Signal-Historie"-Ansicht analog zum Signale-Tab (Kap. 7) — die
  Überholt-Erkennung schrieb den Status zwar korrekt in
  `hebel_signals.outcome_status`, war im Hebel-Tab aber nirgends sichtbar.
  `ui/hebel_view.py` hat jetzt einen Signal-Historie-Dialog analog zum
  Spot-Pendant.
- **NEU (2026-07-16, Klassifikations-Redesign, siehe Kap. 17):**
  `spot_cooldown_stunden_ausgemustert`/`hebel_cooldown_stunden_ausgemustert`
  (je 120 Std. = 5 Tage) und `hebel_position_cooldown_stunden` (3 Std.) sind
  erste plausible Startwerte für die neuen Cooldown-Stufen, noch nicht gegen
  echten Betrieb kalibriert.

---

## 16. Multi-Asset-Erweiterung — Aktien-Agent-Pipeline Phase 1 (2026-07-15)

**Hintergrund:** Non-Krypto-Assets (Aktien/ETFs/Rohstoffe) hatten bisher nur
Kursanzeige — kein Regime, kein Risiko-Gate, keine KI-Empfehlung. Nach der
Non-Krypto-Margin-Recherche (RM-10/11 lässt sich für Aktien/ETFs technisch
NICHT rekonstruieren, siehe Kap. 14 — Bitpanda-API bietet dafür keine
Transaktionshistorie an) hat der Nutzer stattdessen entschieden, das größere
Thema anzugehen: eine echte Agent-Pipeline auch für diese Assetklassen, mit
Marktscan-Äquivalent als Fernziel.

**Architektur-Entscheidung (bereits 2026-07-09 in der Spezifikation getroffen,
jetzt erstmals umgesetzt):** eigene Agent-Logik pro Assetklasse
(`agent/aktien/`, künftig `agent/etfs/`, `agent/rohstoffe/`) statt einer
verallgemeinerten Engine — vermeidet sowohl eine aufgeblähte If/Else-Kaskade
als auch einen verwässerten kleinsten gemeinsamen Nenner. Eine gemeinsame
Datenbank (`signals`-Tabelle wird direkt mitgenutzt, kein neues Schema nötig).

**Was Phase 1 umfasst (Einzelaktien PLTR/VST):**
- Neues Modul `agent/aktien/` (Analyst + Pipeline), mirror von
  `agent/krypto/`, aber mit eigenem Prompt/Schema — OHNE Bitpanda-Veto,
  TAUSCHEN-Aktion, BTC-Matrix, On-Chain-Zyklus-Risiko oder
  Funding-Rate/Open-Interest (kein Aktien-Äquivalent). Vier statt fünf
  Aktionen (kein TAUSCHEN — Aktienverkauf ist immer steuerlich relevant,
  anders als der österreichische Krypto-zu-Krypto-Tausch).
- **Wiederverwendet direkt, kein Duplikat:** `agent/krypto/risk_gate.py`
  (RM-1/RM-2/RM-4/RM-5-Mathematik ist bereits assetklassen-neutral; der
  Bitpanda-Veto war anfangs auf `assetklasse == "krypto"` beschränkt — als
  echte Lücke erkannt und am 2026-07-16 behoben, siehe Nachtrag unten),
  `agent/krypto/pipeline.py::compute_current_regime()` (liefert
  Liquiditäts-Regime + Aktien-Bärenmarkt-Overlay als Nebenprodukt der
  ohnehin nötigen BTC-Regime-Berechnung), `indicators/calculations.py`
  (bereits generisch).
- **Neu: Fundamentaldaten** (KGV, Forward-KGV, Gewinn-/Umsatzwachstum,
  Dividendenrendite, Analysten-Konsens + Kursziel, Marktkapitalisierung,
  Sektor, nächstes Earnings-Datum) über die bereits vorhandene `yfinance`-
  Abhängigkeit (`Ticker.info`/`.calendar`, bisher ungenutzt) — komplett neue
  Datenkategorie. Eigene Bewertungs-/Bubble-Risiko-Regel: **wichtige
  Nachbesserung nach dem ersten Testlauf** (Nutzer-Nachfrage "welche Regeln
  fehlen noch?") — die Regel verglich anfangs nur das trailing-KGV, ohne
  Wachstumsdaten mitzuschicken, wodurch ein echter Testlauf PLTRs hohes KGV
  fälschlich als "ohne erkennbares Wachstum" bewertete, obwohl real ein
  Gewinnwachstum von +325 %/Umsatzwachstum von +85 % vorlag. Jetzt vergleicht
  die Regel trailing- GEGEN forward-KGV UND die Wachstumsraten, bevor ein
  Bewertungsrisiko ausgesprochen wird — zweiter Testlauf bestätigt eine
  deutlich fundiertere Einordnung ("dank starkem Gewinnwachstum attraktives
  Bewertungsprofil", zusätzlich weiterhin der Blasen-Hinweis bei fehlender
  Wachstumsbestätigung). Analysten-Konsens/Kursziel fließen nur als
  niedrig gewichtete Drittmeinung ein (inkl. deterministisch vorberechnetem
  Kursziel-Potenzial in Prozent), nie als eigene Empfehlung.
- **Neu: echte OHLC-Historie** statt nur Schlusskurs — `price_history_ohlc`
  war bereits nach Symbol (nicht Coingecko-ID) geschlüsselt, also strukturell
  schon assetklassen-neutral, bisher nur von Kraken befüllt. Wird jetzt bei
  Bedarf automatisch aus derselben yfinance-Antwort befüllt, die ohnehin
  für den Schlusskurs abgerufen wird (kein zusätzlicher Netzwerk-Call).
- **Eigener, großzügigerer Staleness-Schwellenwert** für die Kurshistorie
  (5 Tage statt der Krypto-üblichen 2) — Aktienmärkte schließen an
  Wochenenden/Feiertagen, der Krypto-Schwellenwert (24/7-Handel) hätte an
  jedem Montag fälschlich "veraltet" ausgelöst.
- **Manueller Button, bewusst kein Scheduler-Automatismus** in Phase 1 (wie
  beim ursprünglichen Krypto-Aufbau) — im Signale-Tab erscheinen Aktien
  jetzt zusätzlich zu Krypto-Assets in derselben Liste, "Signal berechnen"
  verzweigt automatisch zur richtigen Pipeline.

**Live verifiziert (2026-07-15):** echter End-to-End-Lauf für PLTR und VST
gegen die Produktions-DB, inkl. echtem LLM-Call (Groq 429 korrekt auf
Cerebras abgefangen) — beide Signale korrekt mit Regime-Konfidenz-Veto
(R-5.10) auf HALTEN korrigiert, CRV-Zonen plausibel, Bewertungs- und
Earnings-Nähe-Hinweise korrekt erkannt.

**Nachtrag: zwei Lücken aus dem Asset-Verwaltungs-Audit behoben (2026-07-16).**
Der Nutzer bat um eine Prüfung, ob sich in der Asset-Verwaltung über alle
Klassen Lücken angesammelt haben, seit sich Rahmenbedingungen (Cooldowns,
Gewichtung) geändert haben. Zwei echte Fundstellen, beide sofort behoben:

1. **Kein automatischer OHLC-Refresh für Aktien.** Der tägliche Backward-
   Tracking-Job (Kap. 7) läuft automatisch über ALLE `signals`-Zeilen ohne
   Assetklassen-Filter — aber Phase 1 aktualisierte `price_history_ohlc`
   nur bei manuellem Signal-Klick (`_ensure_ohlc_backfilled()`, 5-Tage-
   Schwelle). Ein offenes PLTR/VST-KAUFEN-Signal wäre also zunehmend gegen
   veraltete Kurse geprüft worden. Fix: neuer Scheduler-Job
   `refresh_aktien_ohlc_job` (alle 24 Std., wie der Kraken-OHLC-Refresh),
   `api/yfinance_history.py::backfill_all_aktien_ohlc()`. Live gegen eine
   Kopie der Produktions-DB verifiziert: VST 2455→2456, PLTR 1452→1453
   OHLC-Punkte.
2. **Fehlender Bitpanda-Check bei Aktien.** `risk_gate.py::pre_check()`
   prüfte den Bitpanda-Veto bisher nur für `assetklasse == "krypto"` — die
   Aktien-Pipeline reichte `bitpanda_gelistet=None` hartkodiert durch, der
   Veto konnte nie auslösen. Aktuell unkritisch (alle 13 Non-Krypto-
   Einträge sind bereits bestätigt gehaltene Positionen), würde aber zum
   echten Problem sobald Phase 4 (Discovery) neue, ungeprüfte Kandidaten
   vorschlägt. Fix: neue `api/bitpanda.py::get_listed_non_crypto_assets()`
   (derselbe öffentliche `/v3/assets`-Feed wie beim Krypto-Check, live
   verifiziert: PLTR/VST als Gruppe `stock` gefunden), `pre_check()`s
   Bitpanda-Bedingung ist jetzt assetklassen-neutral. Live verifiziert
   (echte DB-Kopie, echter Bitpanda-Call): `bitpanda_gelistet=False` löst
   jetzt korrekt einen Veto aus (`kauf_erlaubt=False`), `True` lässt den
   Kauf zu, `None` wird wie zuvor übersprungen (P-10).

**Roadmap (konzeptionell, noch nicht umgesetzt):**

| Phase | Umfang | Kern-Unterschied |
|---|---|---|
| 1 (erledigt) | Einzelaktien (PLTR/VST) | Fundamentaldaten/Bewertung/Bubble-Risiko |
| 2 | Rohstoff-ETCs (Gold/Silber/Kupfer/Erdgas) | Kein KGV, sondern Angebot/Nachfrage + Zyklen/Knappheit; festes kleines Universum, keine Discovery nötig |
| 3 | Themen-ETFs (Food&Bev/Agribusiness/Bioenergy/Rare Earth/Copper Miners) | Sektor-Rotation/Themen-Zyklen |
| 4 | Discovery/Marktscan-Äquivalent | Neue Aktien/ETFs vorschlagen — braucht zuerst eine freie Screener-Datenquelle (kein CoinGecko-Äquivalent bekannt); Bitpanda-Check jetzt bereit dafür |

---

## 17. Asset-Klassifikation — drei Achsen statt zwei Felder (2026-07-16)

### Ausgangslage und Diagnose

Bis hierhin gab es zwei Felder je Watchlist-Asset: `typ` (core|taktisch|
stablecoin) und `status` (aktiv|watchlist). Auslöser für die Überarbeitung:
der BRETT-Kauf zeigte, dass `status` nach einem echten Kauf veraltet stehen
blieb (erst per Auto-Hochstufung gefixt, siehe Kap. 14/16-Historie), und die
symmetrische Frage beim Verkauf ("sollen wir auch zurückstufen?") führte zur
kritischen Nutzer-Nachfrage: *warum automatisieren wir den ganzen
Bestandsabgleich nicht durchgängig, wo ist das Risiko?*

Bei der Prüfung zeigten sich drei echte Probleme, nicht nur das
Rückstufungs-Symptom:

1. **`status` war ein manuell gepflegtes Duplikat einer Tatsache, die die App
   bereits live kennt.** Ob ein Asset gehalten wird, steht in `holdings`
   (Bestand + gestakte Menge). `status` versuchte, dieselbe Information ein
   zweites Mal manuell zu pflegen — und driftete deshalb strukturell (Kauf-
   UND Verkaufsfall).
2. **Kein Code las `status` risikorelevant.** Alle vier Lesestellen waren
   kosmetisch (LLM-Kontext-Fakt, Remote-Zähler, UI-Spalte) — die einzige
   Stelle, wo "gehalten" tatsächlich zählte (Zwei-Stufen-Cooldown, Kap. 6),
   las `status` schon vorher NICHT, sondern direkt `db.get_all_holdings()`.
3. **`typ` vermischte zwei Achsen in einem Feld.** `core`/`taktisch` ist eine
   Risiko-Rolle (gilt sinnvoll für jede Assetklasse), `stablecoin` ist keine
   Rolle auf derselben Skala, sondern eine Cash-Charakter-Eigenschaft (nie
   core/taktisch).

### Das neue Modell: drei unabhängige Achsen

1. **`rolle`** (`core`|`taktisch`) — rein strategisch, manuell, UNABHÄNGIG
   vom Bestand (ein Asset kann `rolle=core` tragen, bevor es je gekauft
   wurde — bewusster Erstkauf-Kandidat). Bestimmt weiterhin RM-2-Obergrenze,
   Kern-Cooldown-Mitwirkung, LLM-Fakt.
2. **"gehalten"** — KEIN gespeichertes Feld mehr, sondern live aus
   `db.get_all_holdings()` (Spot) UND `db.get_open_hebel_positions()` (Hebel)
   abgeleitet. Kann dadurch nie veralten — es gibt nichts mehr, das beim
   Kauf/Verkauf synchronisiert werden müsste. `config.py::
   update_watchlist_status()` und die zugehörige Checkbox im
   `BitpandaDecreaseConfirmDialog` wurden ersatzlos entfernt (Netto-
   Code-Reduktion statt eines weiteren Sonderfalls).
3. **`beobachtungsstatus`** (`beobachtung`|`ausgemustert`) — manuell, nur
   relevant solange NICHT gehalten. `ausgemustert` bedeutet niedrigste
   Priorität, **kein** Ausschluss ("darf nicht sterben", Nutzer-
   Formulierung) — wirkt nur als dritte, längere Cooldown-Stufe (siehe
   unten). Wird NIE automatisch geschrieben (weder hoch- noch
   heruntergestuft), rein manuell über den neuen GUI-Bearbeiten-Dialog.

Zusätzlich ersetzt `ist_cash_aequivalent: bool` den Sonderfall
`typ==stablecoin` (aktuell nur EURCV) — eine eigene Achse statt eines
dritten Werts auf der Rolle-Skala. Für Cash-Äquivalente trägt `rolle` einen
harmlosen Füllwert (`taktisch`), da jeder rolle-lesende Codepfad Cash-
Äquivalente vorher bereits ausschließt (A-1, `pipeline.py::generate_signal()`
bricht sofort mit HALTEN ab).

### Drei-Stufen-Cooldown (Präzedenz: Kern > Ausgemustert > Taktisch/Beobachtung)

Ein Asset gilt als **Kern** (kürzester Cooldown), wenn `rolle==core` ODER es
aktuell gehalten wird (Spot) ODER eine offene Hebel-Position darauf existiert
— echtes Engagement (Spot oder gehebelt) verdient IMMER die höchste
Priorität, unabhängig von `beobachtungsstatus`. Nur wenn keine Kern-
Bedingung zutrifft UND `beobachtungsstatus==ausgemustert`, gilt die neue,
deutlich längere Ausgemustert-Stufe. Sonst gilt der Standardwert
(Taktisch/Beobachtung).

| Kontext | Kern | Taktisch/Beobachtung (Standard) | Ausgemustert |
|---|---|---|---|
| Spot (`signal_batch.py`) | 10 Std. | 20 Std. | 120 Std. (5 Tage, `[OFFEN]`) |
| Hebel-Trigger (`budget_allocator.py`) | 3,5 Std. (unverändert) | 3,5 Std. (unverändert) | 120 Std. (5 Tage, `[OFFEN]`) |

### Offene Hebel-Positionen — eigene, unabhängige Prioritätsstufe

Nutzer-Anliegen: *"getätigte und aktive Positionen haben hohe Priorität
unabhängig davon, ob es eine Empfehlung gab — nach Wegfall/Verkauf/Stop-Loss
ist wieder die normale Ausgangslage vorhanden."* Geprüft: das galt bisher
NICHT — Tier-1-Kandidaten kamen ausschließlich aus `hebel_screening.py`s
deterministischen Triggern; eine offene Position ohne aktuell feuernden
Trigger wurde nicht regelmäßig neu bewertet.

Fix: `budget_allocator.py::_offene_positionen_als_kandidaten()` liest
`db.get_open_hebel_positions()` direkt und erzeugt daraus synthetische
`HebelTrigger`-Kandidaten mit eigenem, engem Cooldown
(`hebel_position_cooldown_stunden`, 3 Std. — deutlich enger als der
Standard-Trigger-Cooldown, aber budgetverträglich: 15 Min hätte bei nur
einer offenen Position bereits mehr Budget verbraucht als der gesamte
Tagesdeckel). `_dedupe_hebel_kandidaten()` verhindert einen doppelten
LLM-Call, falls eine offene Position zusätzlich einen frischen Trigger hat.
Schließt die Position, verschwindet sie automatisch aus dieser Quelle (keine
gespeicherte Sondermarkierung nötig) und fällt in die normale Trigger-Logik
zurück — genau das gewünschte Verhalten.

### Regel 7/8 (Spot-Analyst) erweitert

Die strikte "ist die langfristige These noch intakt"-Prüfung (bisher nur
`rolle==core`) gilt jetzt auch für taktische Beobachtungs-/Wiedereinstiegs-
Kandidaten (`rolle==taktisch`, nicht gehalten, `beobachtungsstatus==
beobachtung`) — sowohl in `agent/krypto/analyst.py` als auch `agent/aktien/
analyst.py` (identisches Schema). Der LLM-Fakt `asset.status` wurde durch
`asset.wird_aktuell_gehalten` (live abgeleitet) ersetzt.

### "Letzte Bewertung" — kein neues Feld nötig

Ursprünglich als "Notizfeld" angefragt, dann verworfen: die gewünschte
Information (kurz-/mittel-/langfristige Einschätzung je Asset) existiert
bereits strukturiert in jedem Signal (`long_reasoning.technisch/fundamental/
makro`, `top_gruende`), asset-klassen-übergreifend (Spot-Krypto UND Aktien
identisches Schema), automatisch bei jedem echten Analyse-Lauf neu
geschrieben — auch bei stark reduzierter Frequenz (Ausgemustert-Stufe) bleibt
die Einschätzung damit immer aktuell, ohne Drift-Risiko eines manuell
gepflegten Felds. Fehlend war nur die Anzeige-Oberfläche: der Signale-Tab
zeigte das bereits bei Zeilenauswahl an (auch für nicht gehaltene Assets),
neu ist ein Button "Letzte Bewertung anzeigen" im Portfolio-Tab
(`ui/letzte_bewertung.py`, wiederverwendet von beiden Tabs).

### Neuer GUI-Dialog: Asset hinzufügen/bearbeiten

Bisher gab es keinen generischen Weg, ein neues Asset über die GUI
hinzuzufügen — nur das Marktscan-"Übernehmen" (fest `taktisch`/`beobachtung`)
oder manuelles Editieren von `config.yaml`. Neu: "Asset hinzufügen…"/"Asset
bearbeiten…" im Watchlist-Tab (`ui/app.py::AssetAddDialog`/
`AssetEditDialog`). `rolle` ist dabei frei wählbar (core oder taktisch,
keine Einschränkung) — löst das Solana-Beispiel des Nutzers (Rolle=core
festlegen, bevor je gekauft wurde). Vor dem Hinzufügen läuft eine Live-
Validierung gegen CoinGecko (löst die ID auf echte Preisdaten auf?) und
Bitpanda (Symbol/Name gelistet?) — analog zum manuellen BRETT-Check aus
derselben Session, jetzt fest eingebaut. Warnungen blockieren nicht (P-10),
der Nutzer entscheidet nach Kenntnis der Warnung final selbst.

### Auto-Add unbekannter Hebel-Symbole

Geprüfter Nachbar-Fund: eine neu eröffnete Hebel-Position auf einem noch
nicht in der Watchlist geführten Symbol wurde zwar vom Positions-Sync
korrekt in `hebel_positions` gespeichert (rein transaktionsbasiert,
watchlist-unabhängig), aber Screening/Preisversorgung/die neue Positions-
Priorität liefen für dieses Symbol ins Leere, da sie alle auf einen
Watchlist-Eintrag angewiesen sind. Fix:
`importer/bitpanda_margin_positions.py::auto_add_unknown_hebel_symbols()`
ergänzt bei jedem `hebel_screening_job`-Lauf automatisch fehlende Einträge
für offene Positionen (Default `rolle=taktisch`, `beobachtungsstatus=
beobachtung`, Bitpanda-Listing geprüft) — `coingecko_id` bleibt bewusst leer
(keine zuverlässige Symbol→ID-Auflösung verfügbar, analog zu Aktien/ETF/
Rohstoffe), kann später manuell über den neuen Bearbeiten-Dialog ergänzt
werden.

### Migration

`config.yaml`: alle 54 Watchlist-Einträge migriert (`typ:`→`rolle:` mit
Wertübernahme, `stablecoin`→`taktisch`+`ist_cash_aequivalent: true` für
EURCV; `status:`→`beobachtungsstatus:`, alle Einträge einheitlich auf
`beobachtung` — niemand startet als bewusst "ausgemustert", das ist ein
neuer, erst ab jetzt aktiv vergebener Zustand). Reine Text-Transformation
(kein `yaml.dump()`), Backup vorher, `yaml.safe_load()`-Validierung danach.

### Verifikation

Synthetischer Test (6 Gruppen): Drei-Stufen-Cooldown inkl. Kern-Präzedenz
(auch für ein ausgemustertes, aber gehaltenes Asset), Hebel-Trigger-
Ausgemustert-Stufe + Präzedenz, offene-Positionen-Kandidatenquelle +
Dedupe, `config.py`-Roundtrip (`add_watchlist_entry`/
`update_watchlist_rolle`/`update_watchlist_beobachtungsstatus`, inkl.
No-Op-Erkennung bei identischem Wert), Auto-Add unbekannter Hebel-Symbole
inkl. Idempotenz beim zweiten Lauf — alle bestanden. Zusätzlich gegen eine
Kopie der echten Produktions-DB + der echten migrierten `config.yaml`
verifiziert (54 Assets korrekt geladen, 13 core, 1 Cash-Äquivalent,
Spot-Cooldown-Selektion/Kern-Symbol-Berechnung/Remote-Status liefen
fehlerfrei, 0 aktuell offene Hebel-Positionen bestätigt).

---

## 18. GUI-Refresh: Auswahl/Sortierung über Refresh hinweg erhalten + Zeilen-Hover (2026-07-16)

### Ausgangslage und Root Cause

Nutzer-Beobachtung: eine aktive Spaltensortierung "zerstört sich" von selbst,
und eine Zeilenauswahl (z. B. für "Asset bearbeiten…") muss "unter
Zeitdruck" getroffen werden, bevor sie wieder verschwindet. Code-Audit über
alle 5 Treeview-Bereiche bestätigte die Vermutung des Nutzers: der Watchlist-
und der Portfolio-Tab werden von `ui/app.py::_poll_prices()` automatisch
**alle 3 Sekunden** komplett neu aufgebaut (`tree.delete()` + Neueinfügen in
fester Reihenfolge) — dabei gehen zwangsläufig sowohl eine aktive Sortierung
als auch die aktuelle Zeilenauswahl verloren.

**Befund je Bereich vor dem Fix:**

| Tab | Stabile iid | Auswahl erhalten | Sortierung erhalten | Trigger |
|---|---|---|---|---|
| Watchlist | ✗ | ✗ | ✗ | alle 3 Sek. |
| Portfolio | ✗ | ✗ | ✗ | alle 3 Sek. |
| Signale | ✓ | ✗ | ✗ | nur Nutzeraktion |
| Marktscan | ✓ | ✗ | ✗ | nur Nutzeraktion |
| Hebel | ✓ | ✓ (bereits gelöst) | ✗ | nur Nutzeraktion |

`ui/hebel_view.py` hatte das Auswahl-Problem bereits sauber gelöst (Auswahl
vor dem Neuaufbau merken, stabile iid vergeben, danach Auswahl anhand der
iid wiederherstellen) — dieses Muster fehlte nur bei den anderen vier Tabs.

### Fix

1. **`ui/sortable_tree.py::make_sortable()`** gibt jetzt eine
   `reapply_sort()`-Funktion zurück (No-Op, solange nie sortiert wurde) —
   wendet die zuletzt vom Nutzer gewählte Spalte/Richtung nach einem
   Neuaufbau erneut an.
2. **Alle 5 `refresh()`/`_refresh_list()`-Funktionen** (Watchlist, Portfolio,
   Signale, Marktscan, Hebel) merken jetzt die Auswahl vor dem Neuaufbau,
   vergeben eine stabile iid (Symbol bzw. bereits vorhandene stabile ID),
   stellen die Auswahl danach wieder her und rufen `reapply_sort()` auf.
3. Bewusst **keine Checkboxen** eingeführt — mit stabiler Auswahl/Sortierung
   entfällt der ursprüngliche Auslöser ("Zeitdruck"); Checkboxen wären nur
   für einen anderen Anwendungsfall sinnvoll (mehrere Zeilen gleichzeitig
   markieren für Bulk-Aktionen), der aktuell nicht gebraucht wird.

### Neue Mouseover-Funktion: Zeilen-Hover-Tooltips

Bestehende Infrastruktur (`ui/heading_tooltip.py`) deckte bisher nur
Spaltenkopf-Tooltips ab. Neues, analog aufgebautes `ui/row_tooltip.py`
(`add_row_tooltips()`) zeigt Zusatzinfo beim Hover über eine Datenzeile —
der Text wird bewusst LAZY erst beim tatsächlichen Hover berechnet (kein
Vorab-Fetch bei jedem 3-Sekunden-Refresh):

- **Watchlist:** letztes Signal (Aktion, Zeitpunkt, Konfidenz, Kurzbegründung)
  ohne in den Signale-Tab wechseln zu müssen.
- **Portfolio:** volle Einstandspreis-Herkunft (manuell/berechnet/unbekannt),
  Menge ohne bekannten Einstandspreis, Gewinn/Verlust — nutzt einen während
  `refresh()` bereits gefüllten Cache (`_cost_basis_by_symbol`), keine
  zusätzliche Berechnung beim Hover selbst.
- Signale/Marktscan/Hebel bekamen bewusst KEINEN Zeilen-Hover — die zeigen
  bereits ein vollständiges Detail-Panel bei Zeilenauswahl, ein Hover wäre
  dort redundant.

### Verifikation

Tk-Smoke-Test (echter, versteckter Tk-Root, kein `mainloop()`): `make_
sortable()`s `reapply_sort()` erhält eine aktive Sortierung über einen
simulierten Neuaufbau hinweg; `PortfolioView` erhält sowohl Auswahl als
auch Sortierung über `refresh()` hinweg; `SignalsView`/`MarktscanView`
erhalten die Auswahl über `_refresh_list()` hinweg; `HebelView.refresh()`
läuft nach der Sortierungs-Ergänzung weiterhin fehlerfrei. Portfolio-
Hover-Tooltip-Text separat gegen einen bekannten und einen unbekannten
Symbol-Fall geprüft (liefert Text bzw. `None` wie erwartet).

### Nachtrag (2026-07-16): periodischer Refresh für Signale/Marktscan

Nutzer-Beobachtung: die Signale-/Marktscan-Tabelle aktualisierte sich
scheinbar nicht, obwohl im Hintergrund bereits E-Mails zu neuen
Empfehlungen verschickt wurden. Ursache: `ui/app.py::_poll_prices()`
(3-Sekunden-Timer) rief bereits `self._hebel_view.refresh()` mit auf, aber
NICHT `_signals_view`/`_marktscan_view` — beide zeigten neue
Scheduler-Ergebnisse (`budget_allocator`, 15-Min-Takt) erst nach einer
manuellen Aktion im jeweiligen Tab (z. B. Tab-Wechsel oder eigener
Signal-Lauf). **Fix:** `_signals_view._refresh_list()` und
`_marktscan_view._refresh_list()` einfach konsistent mit dem bereits
etablierten Hebel-Muster in denselben 3-Sekunden-Takt aufgenommen — kein
neuer, separater Timer/Tick-Zähler nötig, da der bewusst gebaute
GUI-Refresh-Fix (Auswahl/Sortierung überleben `refresh()`, siehe oben)
genau dafür sorgt, dass ein häufiger Neuaufbau unauffällig bleibt.

### Nachtrag (2026-07-16): rechtes Detail-Panel flackerte bei jedem periodischen Refresh

Nutzer-Fund direkt im Anschluss an den periodischen Refresh (siehe oben):
das rechte Detail-Panel (Signale/Marktscan/Hebel) baute sich bei JEDEM
3-Sekunden-Tick komplett neu auf, auch wenn sich am angezeigten Signal/
Kandidaten nichts geändert hatte — "extrem störend" beim Lesen (Scroll-
Position sprang zurück auf Anfang, jede Textauswahl ging verloren).

**Ursache:** `tree.selection_set(vorher_iid)` (Teil des GUI-Refresh-Fixes
oben) stellt die Auswahl nach jedem Neuaufbau der Liste wieder her — aber
Tkinter feuert `<<TreeviewSelect>>` dabei IMMER, auch wenn exakt dieselbe
Zeile erneut ausgewählt wird. Das löste bei jedem Tick einen kompletten
Re-Render des Detail-Panels aus, unabhängig davon, ob sich die
zugrundeliegenden Daten geändert hatten.

**Fix (`ui/signals_view.py`, `ui/marktscan_view.py`, `ui/hebel_view.py`):**
ein Guard (`self._suppress_select_event`) unterdrückt das durch die
programmatische `selection_set()` ausgelöste `<<TreeviewSelect>>` komplett.
Stattdessen vergleicht der Refresh die frisch geladenen Daten der
ausgewählten Zeile explizit mit dem zuletzt gerenderten Objekt (Dataclass-
Vergleich per `!=`) und rendert das Detail-Panel NUR neu, wenn sich
tatsächlich etwas geändert hat (z. B. eine neue automatische Analyse für
das gerade angezeigte Asset) — ein echter Klick des Nutzers auf eine Zeile
läuft weiterhin unverändert über `_on_select()`.

### Nachtrag (2026-07-16, zweite Runde): Fix griff nach App-Neustart trotzdem nicht — Guard kam zu spät

Nutzer-Fund NACH einem echten App-Neustart mit dem obigen Fix: das
Detail-Panel im Hebel-Tab resettete die Scroll-Position weiterhin bei einem
bereits berechneten Signal (kein Kandidat, dessen Score sich laufend
ändert). Der erste Fix-Ansatz (Guard direkt im `finally`-Block
zurücksetzen) hatte in einem synchronen Test (kein laufender `mainloop()`)
funktioniert, aber in der echten App versagt.

**Ursache (per echtem `mainloop()`-Test bestätigt, siehe
`project_technische_lektionen_uebergreifend`):** Tk feuert `<<TreeviewSelect>>`
NICHT synchron innerhalb von `selection_set()`, sondern hängt das virtuelle
Event hinten an die Tcl-Event-Queue an — es wird erst beim nächsten
Durchlauf des Event-Loops zugestellt. Der Guard wurde aber bereits im
`finally`-Block SOFORT zurückgesetzt, also lange bevor das verzögerte
Event tatsächlich ankam — zu diesem Zeitpunkt war die Unterdrückung schon
wieder deaktiviert, `_on_select()` lief also doch durch. Ein synchroner
Test ohne echten `mainloop()` bekommt das verzögerte Event nie zugestellt
und hätte den Bug nie zeigen können — daher unauffällig in den ersten
Tests.

**Fix:** Guard wird jetzt per `self.after_idle(self._clear_suppress_select_event)`
zurückgesetzt statt sofort im `finally`-Block — `after_idle()` läuft erst,
nachdem alle bereits anstehenden Events (inklusive des verzögerten
`<<TreeviewSelect>>`) abgearbeitet wurden.

**Verifiziert:** neuer Tk-Smoke-Test mit ECHTEM laufenden `mainloop()`
(`root.after(ms, root.quit)` + `root.mainloop()`, damit verzögerte Events
tatsächlich zugestellt werden) für alle drei Tabs — bestätigt kein
Re-Render ohne Datenänderung UND weiterhin korrektes Re-Render bei
tatsächlicher Änderung.

**Verifikation:** synthetischer Test für alle drei Tabs — bestätigt sowohl
"kein Re-Render ohne Datenänderung" als auch "Re-Render, sobald sich die
Daten für die ausgewählte Zeile ändern" (je 2 Fälle, 6 insgesamt).

## 19. Hebel-These: Einmaltrade vs. Swing (2026-07-16)

`agent/krypto/hebel_analyst.py` liefert bei jeder Hebel-Empfehlung ein
Feld `trade_thesis_typ` mit zwei möglichen Werten:

- **`einmal_trade`** — kurzlebige, ereignisgetriebene Gegenbewegung
  (Trigger-Zweig "Kontra", z. B. ein Squeeze nach Übertreibung).
- **`swing_strategie`** — bestätigter, mehrtägiger bis wochenlanger Trend
  (Trigger-Zweig "Trendfolge").

**Wichtig — was dieses Feld NICHT ist:** es ist keine Vorgabe für dein
eigenes Handelsverhalten und ändert NICHTS an der Ausführung. In beiden
Fällen gilt exakt derselbe Ablauf: Position eröffnen, Stop-Loss setzen,
in der Take-Profit-Zone ODER am Stop-Loss wieder aussteigen. Das Feld
beschreibt ausschließlich den von der KI eingeschätzten Zeithorizont der
zugrundeliegenden Marktthese — nicht, wie lange DU die Position halten
sollst. Der Prompt weist die KI explizit an, dieses Feld NICHT anhand
einer angenommenen "typischen Haltedauer" zu schätzen (der Nutzer hält
historisch im Schnitt nur ca. 1 Tag).

Der Feldname ist auch unabhängig von `richtung` (LONG/SHORT) und von der
separaten Bitpanda-Short-Einschränkung (siehe Kap. 6, "Nur Long"-Schalter)
— beides sind unabhängige Achsen, keine Kombination davon ändert die
Ausführungsregel oben.

**Sichtbarkeit in der GUI:** neue Spalte "These" in der Hebel-Liste
(`ui/hebel_view.py`, Werte "Einmaltrade"/"Swing"), mit Mouseover-Erklärung
über `add_heading_tooltips()` (identischer Mechanismus wie bei allen
anderen Spaltenköpfen) — Text der Erklärung entspricht den zwei
Absätzen oben. Bei dieser Gelegenheit einen echten, unabhängig davon
bereits bestehenden Anzeigefehler gefunden und behoben:
`HebelView.refresh()` nutzte `db.get_latest_hebel_signal_per_symbol()`
(nur pro Symbol, nicht pro Richtung) statt der bereits an anderer Stelle
(`hebel_backward_tracking.py`) korrekt verwendeten `..._and_richtung()`-
Variante — dadurch konnte ein älteres, weiterhin relevantes Signal einer
Richtung (z. B. LONG) unsichtbar werden, sobald für dasselbe Symbol die
andere Richtung (SHORT) neuer analysiert wurde. Jetzt konsistent
richtungsbewusst wie überall sonst im Hebel-Code.


---

## 21. Ausführungspreis im Backward-Tracking — gap-bewusst (2026-08-02)

**Was sich geändert hat.** Wenn ein Signal seine Stop-Loss- oder Take-Profit-Zone
erreicht, muss das Backward-Tracking einen Preis annehmen, zu dem der Trade
geschlossen worden wäre. Bis zum 02.08. gab es dafür **zwei verschiedene
Konventionen** im System:

| | bis 02.08. | ab 02.08. |
|---|---|---|
| Spot-Familie | tatsächlicher Tages-Extremwert (Hoch bei Take, Tief bei Stop) | Zonen-Grenze, bei Gap der Eröffnungskurs |
| Hebel | Zonen-Grenze | Zonen-Grenze, bei Gap der Eröffnungskurs |

Die Spot-Variante entsprach der ursprünglichen Beschreibung vom 10.07. („mit
dem tatsächlich erreichten Kurs statt der Zonen-Grenze"). Sie war aber in sich
widersprüchlich: einen Stop zum Tagestief anzusetzen ist pessimistisch, einen
Take-Profit zum Tageshoch optimistisch. Die Kombination bläht genau die
**Streuung** auf, die der SQN als Zielgröße bestraft — real gemessen lagen
Spot-Verluste dadurch im Mittel bei −1,19 R statt −1,00 R (n=7), während Hebel
exakt bei −1,000 R lag (n=70).

**Warum die alte Absicht entfallen ist.** Sie sollte abbilden, wie weit der
Markt tatsächlich gelaufen ist. Diese Rolle hat seit dem **27.07.** ein eigenes
Feld: die *Maximum Favorable Excursion* (`outcome_max_realisiertes_crv`), also
der günstigste Punkt, den der Kurs während der Laufzeit erreicht hat. Die
Doku-Konvention stammt 17 Tage davor — sie war der einzige damals verfügbare
Weg, diese Information überhaupt zu erfassen. `realisiertes_crv` bildet jetzt
sauber das **Ausführungsergebnis** ab, MFE das **Marktpotential**.

**Die Gap-Ausnahme.** Eine Stop- oder Limit-Order füllt normalerweise genau an
ihrer Schwelle. Eröffnet der Tag aber bereits jenseits davon — der Kurs ist über
Nacht über die Schwelle gesprungen —, kommt die Order erst zum Eröffnungskurs
zum Zug: bei einem Stop schlechter als geplant, bei einem Take-Profit besser.
Häufigkeit in den eigenen Daten (Stand 02.08.): 1 von 49 prüfbaren Hebel-Stops
(Gap-Höhe 2,0 %), 2 von 11 Take-Profits, bei Spot 0 von 6. Selten, aber nicht
null — und für Aktien und Themen-ETFs mit echten Wochenendlücken strukturell
häufiger als bei durchgehend gehandelten Kryptowerten.

Bewusst **keine pauschale Slippage-Annahme**, obwohl die Backtesting-Literatur
das verbreitet empfiehlt: das wäre ein frei gewählter Parameter ohne
Datengrundlage im eigenen System. Der Gap-Fall dagegen ist aus den vorhandenen
OHLC-Daten direkt ablesbar.

**Wo im Code:** `agent/krypto/backward_tracking.py::gap_bewusster_fill()`, von
`agent/krypto/hebel_backward_tracking.py` importiert — eine gemeinsame Funktion
für beide Seiten, damit die Konventionen nicht wieder auseinanderlaufen können.
Greift in allen sechs Auswertungszweigen (Spot und Hebel, je real /
Veto-Schatten / selbst gewähltes HALTEN). Im Proxy-Zweig (nur Tagesschlusskurs,
kein OHLC) gibt es keinen Eröffnungskurs — dort bleibt es bei der Zonen-Grenze.

**Folge für Altdaten:** Bewertungen aus der Zeit davor stehen noch nach den
alten Konventionen in der Datenbank. Ohne Neuberechnung mischen sich zwei
Maßstäbe in Expectancy und SQN.

## 22. Was der KI-Agent über Kosten, Ausstieg und die eigene Bilanz weiß (2026-08-05)

Bis zum 05.08. hat der Agent Stop und Ziel gesetzt, **ohne drei Dinge zu kennen,
die das System längst ausgerechnet hatte**: was ein Trade an Gebühren kostet,
dass es eine Ausstiegsregel gibt, und wie die bisherigen Signale ausgegangen sind.
Seither bekommt er alle drei — als **Hebel-Regeln 30 und 31**.

### Regel 30 — die Handelskosten

Der Agent erhält eine Tabelle „Kosten in R" über fünf Stop-Abstände (2 / 3 / 5 /
8 / 12 %) und drei Haltedauern (1 / 3 / 5 Tage), dazu die gemessene typische
Haltedauer (Median 2,6 Tage).

„Kosten in R" heißt: **welcher Anteil deines Risikobudgets an Gebühren geht,
bevor der Trade überhaupt etwas verdient.** 0,40 bedeutet, dass 40 % des Risikos
schon weg sind. Die Zahlen sind keine Schätzung, sondern folgen aus der
Bitpanda-Kostenstruktur (Schließung 0,3 % + gestaffelte Tagesgebühr).

Die entscheidende Aussage steht in zwei Sätzen im Prompt: **enge Stops sind
doppelt teuer** — sie werden häufiger getroffen *und* tragen je R eine höhere
Kostenlast, weil der Stop-Abstand im Nenner steht. Bei 2 % Abstand und drei Tagen
sind 28 % des Risikobudgets weg, bei 8 % nur 7 %.

**Ausdrücklich kein Limit.** Es gibt keine Kostenschwelle, ab der ein Signal
abgelehnt wird, und der Prompt sagt das auch so. Grund: die richtige Reaktion auf
Kosten hängt vom Setup ab — ein enger Stop direkt an echtem Support kann trotz
höherer Kostenlast die bessere Wahl sein. Die Struktur hat Vorrang vor der
Kostenrechnung.

### Regel 31 — die Ausstiegsregel und die eigene Systemgüte

**Teil 1, die Ausstiegsregel** (seit 05.08. scharf, siehe Kapitel 6): sobald eine
Position einmal 1 R im Plus stand, wird der Stop auf „höchster Buchgewinn minus
1 R" nachgezogen und nie zurückgenommen. Der Agent erfährt das jetzt — vorher hat
er Ziele gegen eine Regel gesetzt, von der er nichts wusste.

Ausdrücklich mitgeliefert wird auch, was **nicht** passiert: **kein
Breakeven-Lock.** Der wurde am 01.08. gemessen und verworfen, weil er 63 % der
Gewinner kostet — der Kurs läuft nach dem ersten Antippen von 1 R regelmäßig noch
einmal unter den Einstand, bevor er das Ziel nimmt.

Was daraus für die Zielzone folgt, entscheidet der Agent selbst. Der Prompt nennt
**beide** Lesarten — weiteres Ziel, weil der Rückfall aus dem Gewinn begrenzt ist,
oder näheres Ziel, weil der Trailing ohnehin früher greift — und schreibt keine
vor.

**Teil 2, die eigene Systemgüte:** Erwartungswert, SQN und Profitfaktor der
tatsächlich eröffneten Hebel-Trades. Stand 05.08.: 124 Trades, Erwartungswert
−0,114 R, SQN −0,77 („kaum handelbar"), Profitfaktor 0,84.

**Warum das heikel ist und wie es gelöst wurde.** Die Zahl ist unerfreulich. Die
naheliegende Formulierung wäre „sei deshalb vorsichtiger" — und genau die wäre ein
Fehler. Derselbe Mechanismus hat schon einmal zugeschlagen: als der Agent testweise
erfuhr, dass SHORT-Signale nicht ausgeführt werden, fiel seine ERÖFFNEN-Quote von
93 % auf 3 %. Ein Agent, der aus einer schlechten Bilanz schließt, gar nichts mehr
vorzuschlagen, löst das Problem nicht — er versteckt es.

Deshalb steht im Prompt wörtlich: **Kalibrierungs-Kontext, KEINE
Handlungsanweisung und kein Grund, grundsätzlich zurückhaltender zu werden.** Die
Zahl sagt, wie streng die Latte für ein lohnendes Setup liegt — nicht, dass keines
mehr vorgeschlagen werden soll.

**Untergrenze:** unter 30 ausgewerteten Trades wird der Block weggelassen. Eine
Systemgüte aus fünf Signalen wäre irreführender als gar keine. Praktisch heißt
das: **derzeit nur Hebel.** Krypto-Spot liegt bei 19, Aktien/ETF/Rohstoffe
praktisch bei null — dort sieht der Agent den Block nicht.

### Was das gebracht hat — ehrlich

**Keine nachweisbare Wirkung.** 24 gepaarte Testfälle, Effekt auf den
Stop-Abstand −0,33 Prozentpunkte; für einen Nachweis wären 212 Fälle nötig. Der
Effekt halbierte sich beim Verdoppeln der Stichprobe — die typische Signatur eines
Nullbefunds.

**Auch kein Schaden:** die ERÖFFNEN-Quote blieb bei 92,5 / 92,1 / 95,7 % über die
drei Testarme. Diese Messung war Pflicht, gerade wegen des 93→3-%-Einbruchs oben.

**Die Regeln bleiben trotzdem**, aus drei Gründen: bei 0,3 Prozentpunkten Effekt
gegen 4,5 Prozentpunkte Messrauschen ist „nicht nachweisbar" eine Aussage über die
Messgrenze und nicht über die Wirkung; es ist kein Schaden messbar; und sie
schließen Lücken, die seit dem 04.08. namentlich als offen dokumentiert waren.

**Ein Beobachtungspunkt bleibt offen:** die beiden Arme mit den neuen Fakten lagen
konsistent ~3 Prozentpunkte unter dem Arm ohne sie. Das ist nicht von Rauschen zu
trennen, aber es ist genau die Richtung, vor der Regel 31 selbst warnt.

**Damit das entscheidbar bleibt, gibt es ein Ausstiegsverfahren** — bewusst kein
einfacher Schwellwert. Fällt die ERÖFFNEN-Quote der Signale mit Systemgüte-Block
über mindestens 60 aufgelöste Fälle unter **85 %**, löst das eine **Prüfpflicht**
aus, keine automatische Entfernung. Denn eine gesunkene Quote kann auch vom
Regime kommen, von einem Anbieter-Drift wie am 31.07., oder von einer anderen
Änderung im selben Zeitraum. Wer beim ersten Unterschreiten entfernt, hat gute
Chancen, das Falsche zu entfernen und den echten Grund nie zu finden.

Erst wenn diese drei Alternativen ausgeschlossen sind, wird entschieden — und die
Entfernung wird wie jede Regeländerung behandelt: mit schriftlicher Begründung im
Entscheidungslog, einem Nachtrag an der Codestelle (damit sie nicht versehentlich
zurückkehrt) und einer Messung, ob die Entfernung überhaupt geholfen hat.
Entfernt wird dabei nur der verdächtige Block, nicht die Gruppe — Kosten und
Ausstiegsregel tragen die Warnung nicht.

**Kein Ausstiegsgrund ist eine weiterhin negative Systemgüte.** Der Block soll die
Zahl melden, nicht sie verbessern — wer ihn daran misst, misst das System und
nicht den Block. Ebenso wenig zählt ein weiterhin fehlender Wirkungsnachweis: bei
0,3 Prozentpunkten gegen 4,5 Prozentpunkte Messrauschen wäre die Entfernung
genauso unbegründet wie die Einführung es wäre.

*Das vollständige vierstufige Verfahren steht in `Fakten_Entscheidungsmappe.md`
Abschnitt 7.4b und gilt für jeden Fakt, nicht nur für diesen.*

### Was dem Agenten sonst noch fehlt

Am 06.08. wurde vollständig aufgenommen, welche berechneten Größen den Agenten
**nicht** erreichen — durch Abgleich aller 48 Export-Blöcke gegen die 20 Blöcke,
die er tatsächlich bekommt. Ergebnis: `Fakten_Entscheidungsmappe.md` Abschnitt 8.

**Die klarste Lücke ist eine Asymmetrie zwischen den Pipelines.** Der Hebel-Agent
*setzt* das Chance-Risiko-Verhältnis, kennt aber nur die Mindestgrenze — keine
gemessene Einordnung. Der Spot-Agent, dessen Datenbasis mit 19 ausgewerteten
Trades weit dünner ist, bekommt seit dem 03.08. die vollen gemessenen Bänder
(Regel 36). **Die Pipeline mit den belastbaren Daten hat die schwächere Regel.**
Das ist der einzige heute umsetzungsreife Kandidat.

Alles Weitere ist bewusst nachgelagert: zwei Kandidaten (eigene HALTEN-Bilanz,
Konfidenz-Versatz) warten auf den Abschluss des Ausstiegsverfahrens oben — zwei
Selbstbewertungs-Fakten gleichzeitig einzuführen machte einen negativen Befund
unzuordenbar. Die Zieldauer ist Datenarbeit statt Prompt-Arbeit. Das
Klumpenrisiko im Portfolio ist offen und wartet auf eine Entscheidung, nach
welcher Achse gruppiert wird. Zwei Kandidaten sind begründet abgelehnt, jeweils
mit Bedingung für eine erneute Prüfung.

**Noch nicht bestätigt:** dass die Blöcke im echten Betrieb ankommen. Der letzte
Datenexport ist älter als die Änderung — die Funktion ist isoliert geprüft, die
Ankunft im Produktivlauf ist Prüfpunkt des nächsten Exports.

*Details, Herleitung und Katalog-Einträge: `Fakten_Entscheidungsmappe.md`,
Abschnitte 4.3 und 7.*

### Nachtrag (2026-08-09): beide Selbstbewertungs-Fakten bekommen ihre Bezugsgröße

**Ist-Zustand seit 2026-08-09.** Regel 14 (Hebel) bzw. 23/17/18/19 (Spot-Familie)
und Regel 31 Teil 2 sind unverändert — geändert hat sich, **was in den Fakten
steht**, den diese Regeln lesen.

**`historische_erfolgsquote`** liefert jetzt zusätzlich zur absoluten Quote:

| Feld | Bedeutung |
|---|---|
| `crv_median` | Median-CRV der ausgewerteten Signale |
| `breakeven_trefferquote_pct` | `1/(1+CRV)` — die Latte, gegen die die Quote gehört |
| `vorsprung_vor_breakeven_pp` | der Abstand dazu |
| `je_richtung` | LONG und SHORT getrennt, **je mit eigenem Breakeven** (nur Hebel — Spot hat keine Richtung) |
| `geschrumpft` | zum Breakeven gewichtet, Pseudo-Stichprobe 50 |
| `nicht_enthalten_ueberholt` | wie viele Signale aus der Rechnung fielen, weil eine neuere Analyse sie ersetzte |

An echten Zahlen (Hebel, Stand 09.08.): statt „16,0 %" liest das Modell
„16,0 % gegen einen Breakeven von 26,7 % bei Median-CRV 2,74, Abstand
−10,7 pp; 43 Signale nicht enthalten". Spot bekommt seine **eigene** Latte aus
seinem eigenen CRV-Profil: 25,0 % gegen 28,9 %, Abstand −3,9 pp.

**`systemguete`** reicht jetzt durch, was `compute_systemguete()` längst
berechnete und die Übergabefunktion wegwarf: `basislinie_erwartungswert_r`
(−0,094 R), `signalbeitrag_r` (−0,055 R), `erwartungswert_ci`
(**[−0,407; +0,147] — enthält die Null**) und `aufloesungsquote`.

**Die Schrumpfung und ihre Anker.** Beide folgen der Frage „was nehme ich an,
wenn ich nichts weiß?":

| Größe | Anker | Begründung |
|---|---|---|
| Trefferquote | ihr Breakeven | ohne Information weder besser noch schlechter als die Zielgeometrie verlangt |
| Erwartungswert | **die Basislinie** (−0,094 R) | ohne Information liefert man wie ein mechanischer Einstieg |
| Signalbeitrag | **0** | ohne Information fügt man dem Markt nichts hinzu — der Beitrag ist eine Differenz, kein Niveau |

> **Null ist beim Erwartungswert der falsche Anker** und wird bewusst nicht
> verwendet: ein System mit 0 R gibt es in diesem Markt nicht, ein mechanischer
> Einstieg verliert 0,094 R. Gegen Null zu schrumpfen ergäbe −0,108 statt
> −0,134 R — um 0,026 R schöngerechnet.

**Die Rohzahlen bleiben in allen Fällen unverändert im Fakt.** Es wird nichts
ersetzt, nur eingeordnet.

**Gate-Schwelle (nur Hebel).** `hebel_risk_gate.py` bewertet die Trefferquote
nicht mehr gegen feste 30/60, sondern gegen den Abstand zum Breakeven:
negativ unter dem Breakeven, positiv ab +10 pp darüber. Dieselbe Quote von
25 % ist damit bei CRV 2,0 „negativ" und bei CRV 4,0 „neutral". Fehlt das
Breakeven-Feld (ältere gespeicherte Fakten), gilt die alte Schwelle weiter.
Die Spot-Familie hat keinen Trefferquoten-Zweig im Gate — bewusst, bei 12
aufgelösten Signalen wäre das ein Gate auf Rauschen.

**Warum:** gemessen am 09.08. drückten beide Fakten in ihrer alten Form die
LONG-Konfidenz in **jedem** Regime (−4,89 bis −33,33) und die SHORT-Konfidenz
in **keinem** — eine gerichtete Wirkung, die durch die Ergebnisse nicht
gedeckt ist (LONG 16,2 % Trefferquote gegen SHORT 15,0 %). Herleitung,
Gegenprüfungen und was ausdrücklich **nicht** belegt ist: Entscheidungslog
2026-08-09 und `Basisinfos/Arbeitsstand_Deadloop_09_08.md`.

## 23. Regime: warum ein steigender Kurs bisher nichts änderte (2026-08-06)

**Auslöser war eine Beobachtung des Nutzers:** „BTC ist drei Tage leicht
gestiegen, aber keine Änderung in den Signalen." Nachgemessen stimmte das —
+1,78 % über drei Tage, und die Signale blieben unverändert.

### Der Grund ist keine Trägheit, sondern eine ODER-Bedingung

Das Regime wird so bestimmt:

> Kurs **unter** der EMA50 **ODER** Fear & Greed im Angstbereich → „bär"

**Eine der beiden Bedingungen genügt.** Fear & Greed stand an allen 31
beobachteten Tagen zwischen 20 und 33, also durchgehend in der Angst. Damit war
„bär" gesetzt, egal was der Kurs tat. Zur Einordnung: **ausnahmslos jedes Signal
der gesamten Projekthistorie trägt „bär"** — 1.391 Hebel-, 2.223 Spot-Signale.
Kein anderes Label ist je vorgekommen.

**Die Folge war ein blinder Fleck:** ein Markt, in dem der Kurs schon über der
EMA50 liegt, die Stimmung aber noch ängstlich ist, bekam dasselbe Label wie ein
voll bärischer Markt — und damit dieselbe harte Konfidenzschwelle von 75 %.
Dieser Zustand war für das System **nicht darstellbar**.

### Zwei Änderungen, beide ohne Wirkung auf den laufenden Betrieb

**1. Der Agent sieht jetzt beide Bestandteile einzeln** (Krypto-Spot Regel 37,
Hebel Regel 33). Neu im Faktensatz:

```
regime.btc_zu_ema50.abstand_prozent: −0,74
regime.btc_zu_ema50.einordnung:      "knapp darunter"
```

Bewusst **beide Formen**: die Zahl für die Größenordnung, die Einordnung für die
Verlässlichkeit — Sprachmodelle schließen über kategoriale Angaben deutlich
zuverlässiger als über rohe Zahlen. Dasselbe Prinzip steckt schon in den
CRV-Bändern und in der Kostentabelle.

Die Regel sagt dem Agenten: stimmen Kurs und Stimmung überein, trägt das Label.
Laufen sie auseinander, ist das **eine eigene, benennbare Lage und ausdrücklich
keine unklare** — bei Kurs über der EMA50 und weiter ängstlicher Stimmung dreht
der Preis vor der Stimmung, das typische Bild einer frühen Erholung.

> **Warum die Formulierung so vorsichtig gewählt ist:** ein Label wie
> „Übergang" oder „unklar" wäre für ein Sprachmodell eine Unsicherheits-Angabe
> — und darauf reagieren Modelle mit Zurückhaltung statt mit Anpassung. Genau
> dieser Mechanismus hat in diesem System schon einmal die Vorschlagsquote von
> 93 % auf 3 % gedrückt. Die Regel benennt die Lage deshalb positiv und sagt
> ausdrücklich, dass sie **kein Grund für pauschale Vorsicht** ist.

**2. Die Konfidenzschwelle wird stetig berechnet — vorerst nur im Schatten.**
Statt vier fester Stufen (85 / 75 / 65 / 60) gibt es einen gleitenden Übergang.
Kleine Marktänderung, kleine Schwellenänderung — keine Sprungstelle mehr.

**Der Wert wird berechnet und ausgewiesen, steuert aber noch kein Gate.** Die
Aktivierung ist ein eigener, bewusster Schritt.

### Was die Umstellung heute ändert: nachweislich nichts

Die Stützstellen sind so gelegt, dass der heutige Zustand **74,7** ergibt statt
hart 75,0. Und weil **alle 3.614 Konfidenzwerte im System ganzzahlig sind**,
filtert 74,7 exakt wie 75,0 — nachgerechnet: 594 durchgelassene Signale in
beiden Fällen, kein einziger Unterschied.

Sichtbar wird die Änderung erst in Lagen, die es heute nicht gibt:

| Zustand | bisher | stetig |
|---|---|---|
| BTC an der EMA50, Angst | 75,0 | 75,6 |
| BTC +3 % über EMA50, Angst | 75,0 | 73,7 |
| BTC +6 % über EMA50, Angst | 75,0 | 71,7 |
| Krise (Extremfall) | 85,0 | 85,0 |

### Warum nicht einfach „schneller reagieren"

Ein Regime mit **festen Stufen** muss entweder träge sein — dann hinkt es dem
Markt hinterher — oder schnell, dann springt es bei jeder Schwankung hin und
her. An der Geschwindigkeit zu drehen verschiebt nur, welches der beiden
Probleme man bekommt. Der Ausweg ist, nicht den Zustand schneller zu machen,
sondern seinen **Einfluss gleitend**: dann gibt es keine Stufe, die springen
könnte.

Dieselbe Bewegung hat das System beim Chance-Risiko-Verhältnis schon vollzogen
— weg von der harten Ja/Nein-Schwelle, hin zu gemessenen Bändern.

## 20. Entscheidungslog — wo die Entstehungsgeschichte steht

Dieses Manual beschreibt den **Ist-Zustand** der Regeln. Die vollständige
Chronologie aller Änderungen, Untersuchungen und bewusst verworfenen Optionen
(146 Einträge, 2026-07-17 bis heute) steht in
`Basisinfos/Regelwerk_Entscheidungslog.md` — dort mit thematischem Index.

**Wichtiger Hinweis zum Stand:** die Kapitel 1-19 oben bilden den Stand bis ca.
2026-07-17 strukturiert ab; nachgezogen sind bisher nur Kapitel 6 (Ausstiegsregel,
2026-08-05), 21 (Ausführungspreis, 2026-08-02) und 22 (Regeln 30/31,
2026-08-05). Übrige Regeländerungen danach (u.a. Signal-Fazit,
Kontrathese-Übersetzung, Veto-Schatten-Tracking, ATR-Leitplanken für Stop-Loss
und Take-Profit, Nur-Long-Deckel, Regime-Konflikt für die Spot-Familie) sind
bisher **nur im Entscheidungslog** dokumentiert und noch nicht in die Kapitel
eingearbeitet. Bei einer Frage nach dem aktuellen Stand einer Regel deshalb
immer beide Dokumente prüfen.

Verwandte Referenzdokumente:

- `Fakten_Entscheidungsmappe.md` — welcher Fakt gehört ins Gate, welcher ans LLM
- `Test_und_Verifikationsmethodik.md` — Statistik-Standards für jede Messung
- `Regler_Signal_Pipeline_Abhaengigkeiten.md` — wie Stage 1/2/3 zusammenhängen

---

# Nachtrag 2026-08-09: LLM-Kette, Antwortformat und Tranchen für alle Klassen

## Die Fallback-Kette lautet jetzt Gemini → OpenRouter → Mistral

Gilt für **beide** Ketten — Krypto-Allocator und Multi-Asset-Batch. Begründet mit
Durchsatz, Verfügbarkeit und Vertragslage, **ausdrücklich nicht** mit
Urteilsqualität: dafür gibt es keine Daten (Gemini hatte null aufgelöste
Signale).

- **Gemini zuerst** — einziger Anbieter mit belegtem Durchsatz am echten
  Signal-Prompt (5/5 gültig, Median 5,5 s). Der Grund für seine bisherige späte
  Position (nicht abwählbare Trainings-Nutzung) ist durch die
  Nutzer-Entscheidung vom 08.08. entfallen.
- **OpenRouter zweitens** — `nemotron-3-super-120b`, echte Redundanz statt einer
  zweiten Meinung. Läuft nur, wenn Gemini ausfällt.
- **Mistral zuletzt** — kehrt ca. 31.08. zurück und würde den Primärplatz sonst
  stillschweigend zurückerobern; sein Free-Plan ist ein 10-$-Monatsbudget
  kontoweit.

Der Schalter ist `budget_allocator.openrouter_aktiv` und **absichtlich getrennt**
von `gegenpruefung.openrouter_aktiv` — zwei Entscheidungen an zwei Stellen der
Pipeline. Die Gegenprüfung läuft weiterhin über Z.ai.

## Das Antwortformat ist anbieterabhängig

| Anbieter | Format | Grund (gemessen 09.08.) |
|---|---|---|
| **OpenRouter** | `json_schema` (strict) | Einziger mit echten Formfehlern (2/38 und 2/20), unter Schema 0. ERÖFFNEN-Quote unberührt |
| **Gemini** | `json_object` | 38/38 formgültig — es gäbe nichts zu gewinnen, und striktes Schema kostet **16 pp** ERÖFFNEN-Quote |
| **Z.ai** | `json_object` | Unter Schema liefert es **gar kein JSON** mehr, und bei t=0,0 die 2,3-fache Dauer |
| **Mistral** | `json_object` | ungemessen (402 bis ca. 31.08.) |

**Kein Komplettumstieg** — strikt genau dort, wo es etwas repariert. Die
Entscheidung samt Messwerten steht in `agent/llm_schema.py`, die Formatwahl
selbst an **einer** Stelle (`response_format_fuer()`).

Ein Formfehler ist kein Schönheitsfehler: er endet in einem erzwungenen
HALTEN-Signal, das sich nie auflösen kann und damit direkt in den Dead Loop
einzahlt.

## Regel 21 — Tranchen jetzt für alle Assetklassen

Gestaffelter Kauf/Verkauf statt einer einzigen Zone, bisher nur Krypto-Spot,
seit 09.08. auch Aktien, Rohstoffe, Themen-ETF und Hedge.

**Zwei Bedingungen müssen zusammenkommen:**

1. **Der Schalter je Asset** (Watchlist-Tab). Vorgabewert: an für BTC/ETH/SOL und
   für die am 09.08. gehaltenen 13 Multi-Asset-Positionen. Der Schalter ist seit
   09.08. für **jedes** Watchlist-Asset erreichbar — vorher war er auf drei
   Symbole verdrahtet, für alle anderen hätte er nie gesetzt werden können.
2. **Das Marktumfeld**, und hier unterscheiden sich die Klassen:
   - **Krypto:** Regime `baer`, `krise_extrem` oder `seitwaerts` (BTC-basiert)
   - **Nicht-Krypto:** Aktien-Bärenmarkt **oder** VIX ab „erhöht" (≥ 20).
     **BTC wird für Multi-Asset ausdrücklich nicht als Basis verwendet.**

Der Schalter ist die *Erlaubnis*, nicht die Garantie. Ein fehlerhafter
Tranchen-Vorschlag wird verworfen und protokolliert — er darf ein sonst valides
Signal nicht mitreißen.

## Schwerpunkt-Priorität im Multi-Asset-Batch

Assets in einem manuell gesetzten Schwerpunkt werden vorgezogen — als **stabile
Partition**, nicht als Umsortierung nach Trendstärke. Letzteres täte das
Gegenteil von antizyklisch, und genau dagegen war der Schwerpunkt gedacht.
Wirkt nur auf die Reihenfolge, nicht auf die Auswahl.

> ⚠️ **Überholt seit 23.08.2026 (A1).** Der Satz stammt aus der Zeit, als es
> keine Auswahl gab und die Reihenfolge das Einzige war, was sich steuern
> ließ. **Heute gibt es eine Auswahl-Stufe** — siehe `R-A9` unten.

## Die Rollen-Ebene — Regeln des neuen LLM-Aufbaus (2026-08-11)

> ⚠️ **STANDKORREKTUR 24.08.2026.** Hier stand: *„Geprüft, aber noch nicht
> verdrahtet. Die produktive Pipeline arbeitet unverändert nach den Regeln
> oben."* **Das ist seit dem 15.08. falsch und entwertete diesen ganzen
> Block:** die Rollen-Kette ist der produktive Weg und bedient **alle sechs
> Gruppen**. Die Regeln unten sind **geltender IST-Zustand**, nicht Papier.
>
> Umgekehrt gilt: die Kapitel **oben** beschreiben die **alte** Krypto-
> Pipeline. Wo sie der Rollen-Kette widersprechen (etwa der
> Zwei-Stufen-Cooldown der Spot-Rotation in Kap. 6, oder „am längsten nicht
> analysiert zuerst"), **gilt diese Ebene hier** — die Uhr wählt seit `R-A9`
> nicht mehr aus.

**R-A1 — Rolle A kennt kein Asset.** Sie beurteilt ausschließlich die Marktlage
und läuft ein- bis zweimal täglich, nicht je Asset. Damit kann sie eine
Marktbeurteilung nicht nachträglich zur Rechtfertigung einer Einzelentscheidung
formen.

**R-A2 — Kein Modell nennt einen Betrag.** Weder Lagebild noch
Befund/Entscheidung. Der Betrag folgt deterministisch aus der Zahl unabhängiger
Belege (3+ → 500 EUR, 2 → 300, 1 → 100, 0 → keine Handlung). Extern belegt:
Sprachmodelle sind bei der Positionsgröße am schwächsten; das Praxismuster
entkoppelt Richtungslogik von quantitativer Größenbestimmung. Das bestehende
Risikomanagement (RM-1 bis RM-7, Cash-Reserve, Positionsgrößen-Deckel) bleibt
unberührt und deterministisch.

> **GEBAUT ERST AM 11.08.2026 — vom 10.08. bis dahin galt diese Regel nur auf
> dem Papier.** Der Umbau vom 10.08. entfernte `tranche_eur` /
> `max_tranche_eur` aus Schema und Pflichtfeldern, **ließ aber die Frage in
> beiden Prompts stehen**. Beide Modelle wurden bei jedem Aufruf aufgefordert,
> eine Zahl zu nennen, die das Schema nicht entgegennimmt — der Modul-Docstring
> und der Prompt darunter widersprachen einander. Seit 11.08. ist die Frage aus
> den Betriebsprompts entfernt und nur noch als Vergleichsarm schaltbar
> (`SYSTEM_PROMPT_*_MIT_BETRAG`). **Alle Messbefunde vom 10./11.08. gehören zum
> Prompt-Stand `2026-08-10b` und wurden folglich MIT der Betragsfrage
> erhoben** — siehe `Regelwerk_Entscheidungslog.md` Nachtrag 205 und
> `Arbeitsstand_Deadloop_09_08.md` 7.10/7.11.

**R-A3 — Keine Konfidenz wird erfragt.** Verbalisierte Konfidenz ist extern
belegt schlecht kalibriert und war es im eigenen System (77,5 % vorhergesagt
gegen 33,3 % tatsächlich). An ihrer Stelle steht die Zahl **unabhängiger**
Belege — ob drei Belege drei Dinge sagen oder dreimal dasselbe.

**R-A4 — Keine Vorsichtssprache im Prompt.** Kein „sei zurückhaltend", kein
„beachte die Risiken". Negative Rahmung treibt Modelle belegt in Risikoaversion.
Die Fakten tragen die Vorsicht, der Prompt tut es nicht.

**R-A5 — Formfehler korrigieren, Sinnfehler ablehnen.** Eine Ablehnung erzeugt
eine Wiederholung und am Ende kein Signal — derselbe Deadloop an anderer Stelle.
Es bleiben **vier** harte Ablehnungsgründe: Rolle A ohne brauchbaren Betrag
(vor R-A2) bzw. ohne Lage und Belege; Rolle BC ohne `aktion` oder mit einer
erfundenen. Alles andere wird korrigiert, degradiert oder vermerkt — sichtbar
als `_korrekturen`, `_degradiert`, `_warnung`, `_luecken` **in der Antwort**.

**R-A6 — Bei der Aktion wird die Schreibweise vereinheitlicht, aber kein Synonym
geraten.** Der Unterschied zwischen VERKAUFEN und REDUZIEREN ist Geld.

**R-A7 — Eine Kaufempfehlung ohne Ausstieg wird auf NICHTS_TUN
zurückgenommen**, nicht verworfen. Die Analyse bleibt erhalten, die Handlung
nicht — der Nutzer sieht die Belege und den Grund.

**R-A8 — Ein Gegenprüfer läuft niemals im selben Aufruf.** Dort greift die
Selbstvalidierung: ein Modell bestätigt, was es gerade geschrieben hat.

**R-A9 — Der Rangplatz wählt aus, nicht die Uhr** (A1, 23.08.2026,
`agent/auswahl.py`). Eine eigene Trichterstufe `auswahl` bestimmt je Gruppe,
**welche Werte überhaupt beurteilt werden**: die besten `k` nach der
Entwicklung über **250 Handelstage** (`RUECKBLICK_TAGE`). `k = 2` ab zehn
Symbolen, `k = 1` darunter — und **`k` ist nie gleich `n`**: „Rang 2 von 2"
wäre eine Begründung, die keine ist.

> **Der Anlass war Ihre Vorgabe:** *„Jede Entscheidung zu einem Trade soll eine
> Begründung haben. Der Grund ‚das Asset ist in der Zeitschleife dran' ist
> keine."* Bis dahin wählte der Cooldown: von 41 Symbolen passierten 30 den
> Fingerabdruck und **null** den Cooldown — die einzige wirksame Auswahl war
> eine Zeitregel ohne jeden Beleg.

⚠️ **Die Uhr ist nicht abgeschafft, sie ist entmachtet.** Der Cooldown bleibt
als **Mindestabstand** (Stufe `wiederholung`) — sonst würde dieselbe Auswahl
alle fünfzehn Minuten neu befragt. Er wählt nur nicht mehr aus.

⚠️ **Bestand passiert die Auswahl IMMER.** Bei einem gehaltenen Wert lautet die
Frage nicht „kaufen?", sondern „halten oder verkaufen?" — die stellt sich
unabhängig vom Rangplatz. Ohne diese Ausnahme hätte die gesamte Verkaufsseite
geschwiegen (gemessen: 21 von 24 Beständen wären stumm geblieben).

⚠️ **Der Marktzustand ist hier Schatten, keine Schranke.** BTCs Abstand zum
eigenen 200-Schnitt rechnet mit, steht in der Mail und **sperrt nichts** — ein
Wächter, der selbst verwirft, macht seine eigene Wirkung unsichtbar.
Herleitung: `A1_Auswahl_Dimensionierung_23_08.md`.

**R-A10 — Wer praktisch gleichauf liegt, kommt mit** (K4, 24.08.2026,
`GLEICHSTAND_ANTEIL = 0.01`). Liegt ein weiterer Wert innerhalb **1 % der
Tagesspannweite** an der Grenze, passiert er ebenfalls. Zwischen zwei fast
gleichen Werten zu schneiden ist willkürlich.

⚠️ **Die Regel verbessert nichts — das gehört dazu.** Gemessen ist sie bei 1 %
kostenfrei (Abstand H5 +0,79 %, t 3,32 gegen 3,29) und ab 5 % teuer. Ihre
Begründung ist nicht ein höherer Vorsprung, sondern **der Wegfall einer
willkürlichen Grenze**.

**R-A11 — Ein HALTEN auf einer gehaltenen Position ist keine Leerlauf-Runde**
(L1, 23.08.2026). Die Deadloop-Bremse `LEERLAUF_ABBRUCH` zählt nur noch
**Nicht-Bestand**. Grund: seit `R-A9` steht der Bestand vorn in der
Warteschlange, und ein HALTEN erzeugt kein Signal — acht gehaltene Positionen
hätten den Lauf angehalten, **bevor die ausgewählten Kandidaten überhaupt
gefragt werden**. Genau die Umkehrung dessen, wofür A1 gebaut ist.

Ersatz ist der laufübergreifende Zähler `auswahl.stumme_laeufe()`: er
**meldet**, statt abzubrechen — die Einstiegsseite darf auffallen, ohne den
Lauf zu töten.

⚠️ **Nicht zu verwechseln mit dem „Leerlauf" der Z1-Wächterregeln** weiter
unten. Zwei verschiedene Dinge, gleiches Wort: hier eine Abbruchbremse, dort
eine Prüfung auf inhaltsleere Modellantworten.

**R-A12 — Der Ausstieg schreibt seine Fakten mit, auch wenn er nicht mailt**
(B1–B3, 23./24.08.2026). Bis dahin trug die Verkaufsseite einen **17-Zeichen-
Stummel** in `facts_json`, während die Einstiegsseite ~2.000 Zeichen schrieb.
Damit war der Befund **O-29** („kein Merkmal trennt Verkaufen von Halten, alle
p > 0,47") nicht auflösbar — es gab schlicht nichts zu messen.

Jetzt gilt: Faktensatz **und** Merkmalsfamilien stehen an der Ausstiegszeile,
und jeder Ausstieg bekommt eine Z.ai-Gegenprüfung.

⚠️ **Nein-Zeilen ausdrücklich NICHT** — bei ~21 Beurteilungen je Umlauf gegen
zwei gleichzeitige Z.ai-Aufrufe wäre das der halbe Takt. Eine bewusste
Kapazitätsentscheidung, keine Lücke.

⚠️ **Und sie mailt weiterhin nicht sofort:** die Zeile wird geschrieben, die
Mail baut `verkaufsrechnung.sammel_mail()` **einmal je Lauf**. Elf Einzelmails
neben zehn Kaufmails wären genau die Flut, die der Nutzer am 14.08. gerügt hat.

---

### R-T1 bis R-T9 — die FORM eines Fakts (neu 2026-08-11)

*Die R-A-Regeln sagen, wie die Rollen-Ebene arbeitet. Diese hier sagen, wie ein
Fakt formuliert sein muss. Die Lücke wurde am 11.08. sichtbar: `_struktur()`
trug ein absolutes Etikett („ein intakter Abwärtstrend") auf einem Fenster von
wenigen Tagen, und das Modell folgte der Beschriftung statt der Zahl daneben.
Herleitung und Belege: `Fakten_Entscheidungsmappe.md` Kapitel 11.5.*

**R-T1 — Jede Aussage nennt ihr Fenster.** Keine Behauptung ohne den Zeitraum,
für den sie gilt. „Die Marktstruktur zeigt tiefere Hochs" ist unvollständig;
„auf Sicht der letzten 8 Handelstage" ist die Aussage.

**R-T2 — Kein absolutes Etikett, wo ein relatives möglich ist.** Ein Wort wie
„intakter Abwärtstrend" bekommt mehr Gewicht als die Zahl daneben. Gemessen über
44 Symbole: das Aufwärts-Etikett stimmt nur in **42 %** der Fälle mit der
60-Tage-Bewegung überein, das Abwärts-Etikett in 74 %. Korrekturen gehören
**symmetrisch** — der häufigere Fehler ist „Aufwärtstrend" bei fallendem Fenster
(11,39 % gegen 6,21 %).

**R-T3 — Keine Werturteile im Faktensatz.** `enthaelt_werturteile()` prüft das.

**R-T4 — Keine Selbstauskünfte des Systems** (Trefferquote, Systemgüte,
Konfidenz-Kalibrierung). Status: Hypothese, am alten Aufbau gemessen.

**R-T5 — Relative Einheiten statt absoluter.** ATR-Vielfache, Prozent vom
Durchschnitt — das macht Fälle über Assets hinweg vergleichbar.

**R-T6 — Kein konstantes Feld.** `finde_konstanten()` prüft das. Ein Feld, das
über alle Fälle denselben Wert trägt, kann per Definition nicht unterscheiden —
und schiebt, wenn es eine Richtung nahelegt, jede Antwort in dieselbe.

**R-T7 — Keine rohen Zahlenreihen.** Tokenisierung zerlegt sie in bedeutungslose
Fragmente.

**R-T8 — Blöcke dürfen einander nicht widersprechen, und keine Zwischenausgabe
darf zuspitzen, was die Eingabe nicht hergibt.** Neu und tragend: die bisherigen
Wächter prüfen **Eingaben**. Die Ausgabe des Lagebilds ist die Eingabe der
Entscheidung — und wurde nie geprüft. Beispiel vom 11.08.: aus „8 % über der
50-Tage-Linie, in 46 % der Fälle war dieser Anteil niedriger" wurde „**extreme
Schieflage mit starkem Abwärtsdruck**", und dieser Satz erreichte die
Entscheidung als Beleg mit Gewicht *hoch*. Prüfung:
`agent/waechter_zuspitzung.py`.

**R-T9 — Position ist Teil der Aussage.** Was zuerst steht, wiegt schwerer
(3,2 pp bei 5,3-fachem Rauschboden). „Bestand zuerst" ist der Anwendungsfall —
mit der Einschränkung, dass genau das die Belege einfärben kann (offen, 8c.3/M3).

**Stand R-R3 (16.08.2026 abends).** Rolle G erfüllt ihre Mindestgrundlage für
**Krypto**: Terminmarkt (`open_interest_snapshot`) und Börsenzu-/-abflüsse
(CoinMetrics) sind zwei Erhebungen mit zwei Fragen. Für Aktien, Rohstoffe,
Themen-ETF und Absicherung steht es bei **null** Quellen — die Clients liegen
fertig in `api/` und sind nicht verdrahtet.

> **Drei Börsen sind eine Quelle.** `QUELLEN_G` zählt nach Informationsart,
> nicht nach Endpunkt. G1 durch dreifaches Zählen derselben Größe zu erfüllen
> wäre eine Selbsttäuschung im Code.
>
> **Und G2 wird getrennt geprüft.** Eine marktweite Größe wie der BTC-Fluss
> deckt G1 ab und **nie** G2 — sie sagt über ein einzelnes Symbol nichts.

**R-T10 — der Prompt rechnet nicht vor (neu 2026-08-16).** Stehen zwei Werte
UND ihr Abstand im selben Satz, ist die dritte Zahl eine Rechenaufgabe an ein
Modell, das nicht rechnen soll — und obendrein redundant. Anlass war der eigene
Entwurf der Börsendivergenz (*„OKX +0,0 %, Bybit −1,3 %"* plus *„Spanne 1,3
Prozentpunkte"*); Nutzerhinweis: *„LLMs können nicht mit Zahlen umgehen bzw.
sollen auch nicht rechnen."*

> **Die Richtung trägt die Aussage, das Perzentil den Maßstab.** Aus den drei
> Zahlen wurde ein zahlenfreier Richtungssatz plus ein Perzentil mit Fenster.

**R-T11 — ein Perzentil ohne Einordnung ist eine halbe Angabe.** *„Das 92.
Perzentil"* verlangt vom Leser die Entscheidung, ob das viel ist. Jedes
Perzentil trägt ein Wort dazu (*„im gewohnten Bereich"*, *„außergewöhnlich
viele"*), und zwar aus **denselben** Grenzen — zwei Maßstäbe nebeneinander wären
schlimmer als keiner.

> Rückwirkend geprüft am 16.08. über **445 gerenderte Sätze** aller drei Rollen:
> ein Fund, der Long-Anteil in Rolle G, in **37 von 37** Fällen. Er verstieß
> gegen R-T11 und gegen R-T1 (Fenster nicht genannt) und ist älter als der Fund.

**Prüfung:** `pruefe_zahlen_in_prompts.py` (rendert echte Daten, mit
Selbsttest) — abgegrenzt gegen `pruefe_fakten_bezugsgroessen.py`, das dieselbe
Frage auf **JSON-Feldern** der alten Pipelines stellt, nicht auf Sätzen.

**R-T12 — kein Etikett in die Gegenprüfung (neu 2026-08-16 abends).** Ein
fertiges Urteil, das wir selbst gerechnet haben, darf nicht als Fakt in eine
Rolle, die urteilen soll. Anlass: das Marktregime stand in Rolle G, war in
**2.549 von 2.549** Signalen `'baer'`, und das Modell gab den Satz **wörtlich
als Einwand** zurück, während jeder echte Positionierungsfakt „im gewohnten
Bereich" sagte.

> **Die Wächter konnten es nicht sehen.** `enthaelt_werturteile` und
> `finde_konstanten` prüfen **Feldnamen in einem dict**; Rolle G bekommt
> **Sätze**. Dieselbe Lücke wie zwischen `pruefe_fakten_bezugsgroessen` und
> `pruefe_zahlen_in_prompts` — deshalb prüft letzteres jetzt auch **N4
> (Etikett)** und **N5 (über alle Symbole wortgleich)**.

**Der Fall war aktenkundig:** `finde_konstanten` nennt ihn im eigenen
Docstring — *„`regime` war auf allen 1.022 Fällen 'baer' … kam deshalb 1 von
1.022 Mal auf LONG"*. Derselbe Feldname, dieselbe Rolle, Wochen später erneut.

**Vor jedem Lauf, ohne Modellaufruf:** Werturteil-Wächter
(`enthaelt_werturteile`), Konstanten-Wächter (`finde_konstanten`),
Kausalitätsprobe (Beschreibung aus voller Reihe gegen abgeschnittene, bitgleich).


**R-A13 — Die Strategie gehört zum ASSET, nicht zum Lauf** (A, 27.08.2026,
`handelsauftrag.strategie_fuer()`). Ein Krypto-Asset mit gesetztem
Akkumulations-Schalter läuft als `akkumulation`, alle anderen als `einstieg`.

⚠️ **Nur Krypto, und nur auf der Spot-Seite.** `nur_klassen={"krypto"}` hält
den Schalter von Aktien und ETFs fern — dort ist Akkumulation ohne Stop etwas
anderes (Handelszeiten, Kurslücken über Nacht, −80 % ist meist ein
Fundamentalproblem statt eines Zyklus). Und `if i != "spot"` hält ihn von der
Hebel-Seite fern.

**Standard sind BTC, ETH, SOL** (`_DCA_ERLAUBT_DEFAULT_SYMBOLS`, gekürzt am
28.08. von 16 auf 3). Die 13 zuvor enthaltenen Aktien/ETFs stammten aus der
Tranchen-Zeit und stellten die GUI-Spalte auf „An", ohne zu wirken.

---

**R-A14 — Eine Position je Symbol, nicht je Signal** (B, 27.08.2026,
`agent/positionsfuehrung.py`). Bei Akkumulation vertritt das **jüngste** Signal
die Position; die Zahl dahinter steht in der Mail („eine Position aus 17
Signalen"). BTC hatte am 26.08. siebzehn offene Signale, ETH zwölf, SOL sechs.

⚠️ **Seit dem 28.08. liest die Führung BEIDE Quellen** (`signals` und
`hebel_signals`). Vorher wählte sie eine Tabelle über `instrument == "hebel"` —
und seit S6b ist `instrument` immer `"spot"`, also wurde `hebel_signals` nie
gelesen. Ein Symbol mit Hebelposition erschien nur mit seinem Spot-Teil.

⚠️ **Das Modul ist gebaut und geprüft, aber noch nicht verdrahtet** (offener
Punkt B1). Es steht in der Toten-Liste der Modulkarte.

---

**R-A15 — Akkumulation hat keinen Stop und kein H** (C + I-4, 27./28.08.2026).
`ausstiegsrechnung` gibt bei `strategie == "akkumulation"` keine
Trailing-Empfehlung, und der Vorfilter H wird übersprungen.

**Der Grund ist das Erfolgsmaß, nicht die Bequemlichkeit.** `handelsauftrag`
gibt der Akkumulation ausdrücklich *„Durchschnittskurs und Endvermögen statt
Ziel vor Stop"*. H ist eine **Barrierenfrage** (Ziel vor Stop, bei CRV 2,0
gemessen) — auf eine Strategie ohne Barriere angewandt liefert es eine Zahl
aus der falschen Messung.

⚠️ **Die Rechnung liefert trotzdem einen Stop.** Ohne die ausdrückliche
Ausnahme hätte H ihn genommen und geurteilt.

---

**R-A16 — Der Kern bekommt keinen Verbilligungssatz** (B+C, 28.08.2026,
`agent/akkumulationslage.py`). Die Lage zum eigenen 200-Tage-Schnitt steht in
der Mail; die daraus gemessene Verbilligungserwartung **nur bei Werten
außerhalb von BTC/ETH/SOL**.

**Gemessen** (`messe_akkumulationsmass.py`, 505 lückenlose Krypto-Reihen,
sieben Kontrollen bestanden):

| | Rang | p |
|---|---|---|
| 505 Reihen, UNTER_SMA, H=90 | **+0,0283** | 0,000 |
| BTC | −0,0251 | 0,723 |
| ETH | −0,0308 | 0,810 |
| SOL | −0,0291 | 0,855 |

Kein n=3-Rauschen: Streuung je Symbol 0,0397, die Kernwerte liegen **2,39
Standardfehler** unter dem Mittel; nur 14,3 % aller Symbole sind negativ, alle
drei darunter. ⚠️ **`spot × akkumulation` ist genau auf diese drei
freigeschaltet** — der Befund hat damit keinen Anwendungsort, an dem er gilt.

Die Mail sagt das ausdrücklich: *„für BTC ist die Verbilligung NICHT belegt —
dieser Wert wird gehalten, weil er überleben soll, nicht weil der Zeitpunkt
günstig ist."*

---

**R-A17 — Die Sachfrage „ist das ein Hebelgeschäft?" steht an EINER Stelle**
(I-1, 28.08.2026, `handelsauftrag.ist_hebelgeschaeft()`). Sie liest das
**Ergebnis-Etikett** der Rechnung; `instrument` bleibt Rückfall für Aufrufer
ohne Rechnung.

⚠️ **Warum das nötig wurde.** Seit S6b (22.08.) gibt es nur noch einen Lauf je
Asset, `INSTRUMENTE_JE_GRUPPE["krypto"] = ("spot",)`. Zwölf Stellen fragten
weiter `instrument == "hebel"` und bekamen seither **immer nein**:

| Stelle | Folge | Stand |
|---|---|---|
| `asset_schalter.py:89` | der Hebel-Schalter je Asset wurde **nie gefragt** | ✔ behoben (I-1b) |
| `positionsfuehrung.py:164` | `hebel_signals` **nie gelesen** | ✔ behoben (I-3) |
| `trefferbilanz.py:191` | Kosten mit Spot-Tier: **0,60 R statt 0,76 R** (21 % zu wenig) | ✔ behoben (I-1a) |
| `entscheidungsrechnung.py:573` | ⚠️ **negiert formuliert** (`!= "hebel"`) — das Risikobudget ist dadurch keine Grenze | siehe R-A18 |

**Dauerprüfung:** `pruefe_instrument_verzweigungen.py` führt alle 22 Stellen
mit Urteil (11 weiterhin tot, jede begründet).

---

**R-A18 — Das Risikobudget ist heute eine Rechengröße, keine Grenze — und das
Umlegen ist C2** (28.08.2026).

```
risiko_quelle = "folgt aus Betrag und Stopabstand"    entscheidungsrechnung.py:576
```

**Gemessen an 1.033 Einstiegssignalen seit dem 19.08.** (nach S5): **768 =
74,3 %** haben einen rechnerischen Hebel unter 1,0. Der Deckel auf 1,0 lässt
den vollen Betrag investieren — das Budget wird im **Median um 46 %**
überschritten, im 75. Perzentil um 83 %, maximal um 480 %.

⚠️ **Die Formel ist in sich richtig.** `L = VA/stop` heißt: bei 8 % Stop dürfte
nur 0,75 × der Einsatz investiert werden. Solange **L > 1** ist, hält das
Budget von selbst (`L × stop = VA`). Das Problem entsteht **ausschließlich**
dort, wo L < 1 — also wo der Stop weiter ist als der Verlustanteil.

**Was seit dem 28.08. gilt:**

| | |
|---|---|
| **Vorgabe unverändert** | Der Betrag bleibt die Entscheidung des Nutzers. `risikobudget_hart = False` |
| ✔ **Neu: der Überschuss wird benannt** | `budget_ueberschritten_um` steht in der Rechnung. Das war der eigentliche Fehler — nicht die Größe, sondern das Schweigen |
| **Schalter liegt bereit** | `risikobudget_hart = True` lässt den **Betrag** dem Budget folgen: 0 Überschreitungen in allen 1.033 Fällen, Mindestgröße nie unterschritten |

⚠️ **Das Umlegen ist C2, keine Korrektur.** `Umbauplan_Gesamtsystem_12_08.md`
führt sie als *„festes Risiko oder fester Betrag — offen, Geldfrage"*. Paket Q
(14.08.) hält den Grund fest: *„Bei Spot OHNE Stop-Order gibt es keine Größe,
die aus dem Stop folgen könnte"* — und *„dort stand 960, wo der Nutzer 800
gesagt hatte"*.

---

## Die sechs Stufen des Ablaufs — Bezeichnung, Aufgabe, Wirkung

⚠️ **NACHGETRAGEN AM 29.08.2026 auf Nutzereinwand.** Der Ablauf war über R-A1
bis R-A18 verteilt beschrieben, aber nirgends **als Ablauf**. Drei Stufen
tragen zudem einen Namen, der ihre Aufgabe falsch beschreibt — das ist der
Grund, warum sich das System nicht mehr einordnen ließ.

⚠️ **Trichter ist nicht gleich Ablauf.** Die elf Trichterstufen sind eine
**Zählung** („wo verlieren wir Signale"), keine Ablaufbeschreibung. Sie sind
über die sechs Stufen unten verteilt.

### 1 · Der Takt

| | |
|---|---|
| **Was es ist** | ⚠️ **kein eigener Job.** `fuehre_umlauf` hängt im `hebel_screening_job` |
| **Frequenz** | alle **15 Minuten** (`HEBEL_SCREENING_INTERVAL_MINUTES = 15`) |
| **Aufgabe** | anstoßen — sonst nichts |
| **Wirkung** | ⚠️ **er ist heute faktisch der Auslöser.** Läuft der Cooldown ab, wird gefragt |
| **Nutzen** | Ohne Takt kein Betrieb. Als *Begründung* wertlos — Regel 1 des Ziels: „Der Takt ist nie Signalgeber" |

⚠️ **Der Name ist historisch.** Der Job hieß so, als er Hebel screente; beim
Vollumstieg wurde der Umlauf hineingehängt, statt einen eigenen zu bauen. Wer
den Herzschlag der Rollen-Kette sucht, findet ihn unter „Hebel-Screening".

### 2 · Die Vorstufe

| | |
|---|---|
| **Korrekt** | **Faktenaufbau und Formprüfung** — `rollen_eingabe.baue_fall()` plus Trichterstufen 1–2 |
| **Aufgabe** | aus Kursen, Beständen, Marktdaten **einen** Faktensatz bauen und prüfen, ob er zum Urteilen reicht |
| **Was sie TUT** | Kurs und ATR aus der Reihe · Bestand aus beiden Quellen · Marken (Unterstützung, Widerstand) · das Lagebild von Rolle A einsetzen · Mindestkriterien prüfen (R-R1 bis R-R3) |
| **Was sie NICHT tut** | ⚠️ **keine Bewertung.** Sie prüft *Vollständigkeit*, nicht *Güte*. „Faktenlage ausreichend" heißt „genug zum Fragen", nicht „gut genug zum Handeln" |
| **Nutzen** | Hoch. Sie ist die „eine Stelle" gegen sechs Kopien — bis 12.08. baute jedes Messskript die Eingabe selbst |

✔ **Aufgabe klar, eingehalten, sinnvoll integriert.** Hier ist nichts zu ändern.

### 3 · LLM 1 · Rolle A

| | |
|---|---|
| **Korrekt** | **Rolle A — die Marktlage** (`rolle_analyst`) |
| **Aufgabe, wörtlich** | *„Wie viel Risiko ist heute angemessen?"* |
| **Häufigkeit** | **ein** Aufruf je Durchgang, nicht je Asset. Bei 40 Coins: 1 statt 40 |
| **Was sie NICHT tut** | kein Asset ansehen (R-A1) · keinen Betrag nennen (R-A2) · keine Konfidenz nennen (R-A3) |
| **Nutzen** | Hoch, und die Abgrenzung *ist* der Nutzen: sie kann nicht vom Einzelfall her rationalisieren |

### 4 · LLM 1 · Rolle BC

| | |
|---|---|
| **Korrekt** | **Rolle BC — Aufbau beurteilen und daraus handeln** (`rolle_trader`) |
| **Aufgabe** | zwei Rollen in **einem** Aufruf: bewerten *und* die Handlung folgern |
| **Häufigkeit** | ein Aufruf **je Asset** |
| **Warum zusammengelegt** | getrennt wären es rund 162 Aufrufe täglich statt 40 — Nutzerentscheidung 10.08.: „nicht tragbar". Anchoring ist hier **gewollt**: die Handlung soll auf den Belegen aufbauen |

### 5 · Die Gegenprüfung — zwei verschiedene Dinge

| | **Z1** | **Rolle G / Z.ai** |
|---|---|---|
| Modul | `gegenpruefer_rollen` | `zweite_meinung` |
| Art | **deterministisch**, kostenlos | **zweites Modell** (LLM 2) |
| Frage | *Ist die Antwort ihrer eigenen Faktenlage treu?* | *Ist das Urteil klug?* |
| prüft | Zahlendeckung, Richtungstreue, Zuspitzung, Leerlauf | den Fall inhaltlich |
| Wirkung | **zählt, verwirft nicht** | 49,8 % der Signale, jüngste 26.08. |
| Zeitpunkt | in der Kette | ⚠️ **nach der Mail**, in einem Thread |

⚠️ **`positionierung.py` ist NICHT Rolle G** — es liefert nur die Fakten, die
Rolle G bekannt gemacht werden („die Fakten, die der Trader nicht sieht").

⚠️ **Rolle Gs Aufgabe widerspricht ihrem Zeitpunkt:** eine Gegenprüfung nach
dem Versand kann nichts mehr verhindern. Sie ist heute eine
**Nachdokumentation**, keine Prüfung.

### 6 · Der „Vorfilter" — ein **Nachmerkmal**

| | |
|---|---|
| **Korrekt** | **Nachmerkmal H** — es filtert nicht, es beschreibt |
| **Aufgabe heute** | zwei Mailzeilen schreiben, das Urteil speichern |
| **Wirkung** | **keine.** Kein Signal wird verhindert, keine Reihenfolge geändert, kein Budget umgelenkt |
| **Position** | Zeile 1741 — **nach** Rolle BC (1108), **nach** der Rechnung (1517), **nach** dem Entscheider (1592) |

**Warum es nicht vorn stehen kann — technisch zwingend:**

```
vorfilter.bewerte(marken_werte, stop_eur, ziel_eur, ist_short, assetklasse)
  -> Stop und Ziel entstehen in der Rechnung (Zeile 1517)
     -> die Rechnung braucht das Urteil von Rolle BC (Zeile 1108)
        -> H kann fruehestens ab Zeile 1517 laufen
```

⚠️ **Der Grund ist NICHT, Datenverlust zu vermeiden.** Der Docstring nennt die
eigentliche Abwägung: *„Dort standen Stop und Ziel auf fester Geometrie
(k × ATR, CRV 2,0); hier stehen die **echten** Werte des Signals."*

**Ein echter Vorfilter würde also nicht Information abschneiden, sondern über
eine FREMDE Geometrie urteilen** — über k × ATR statt über den Stop, den das
Signal tatsächlich hat. Die Abwägung fiel zugunsten der echten Werte; die
Folge ist, dass H nichts mehr sparen kann.

**Drei mögliche Aufgaben, und keine ist entschieden:**

| H steht … | braucht | kann | Preis |
|---|---|---|---|
| **vorn** | feste Geometrie (k × ATR, CRV 2,0) | Modellaufrufe **sparen** | urteilt über eine Geometrie, die nicht die gehandelte ist |
| **hinten** *(heute)* | das fertige Signal | nur beschreiben | der Aufruf ist längst bezahlt |
| **in Stufe 11** | das fertige Signal — *wie heute* | die Handlung **begründen** oder verwerfen | keiner: dieselbe Stelle, nur mit Wirkung |

⚠️ **Nur die dritte Zeile passt zum Ziel, und sie kostet nichts.** Was fehlt,
ist nicht die Position, sondern die **Wirkung**.

### Wo Trichter und Quoten liegen

**Der Trichter** ist über die Stufen 2 bis 6 verteilt und **zählt**, wo Signale
verloren gehen. Elf Stufen, drei Arten von Aufgabe:

| Art | Stufen | Was sie prüfen |
|---|---|---|
| **Form** (7) | auftrag · fakten · lagebild · urteil · aktion · geometrie · risikoschicht | ist die Eingabe brauchbar, die Ausgabe verwertbar? |
| **Kosten** (2) | anlass · wiederholung | lohnt der Modellaufruf? |
| **Inhalt** (2) | **auswahl** · **entscheider** | ist das ein guter Fall? |

⚠️ **Nur zwei Stufen fragen nach Inhalt — und keine nach dem Potential.**
`auswahl` fragt *relativ* („gehört er zu den besten k?"), `entscheider`
**zählt nur** und hätte als Maßstab die Gebührendeckung.

**Die Quoten** sind keine eigene Stufe, sondern Rechengrößen:

| | |
|---|---|
| **Basisrate** | `1/(1+CRV)` — was ein Barrierensystem auf driftfreiem Pfad ohnehin trifft. Bei CRV 2,0 also 33,3 %. **Keine Leistung, Geometrie** |
| **Quote** | Basisrate **plus** Beiträge. Heute trägt genau **einer** von fünf: Vorfilter H mit +4,5 Punkten |
| **Breakeven** | `(1+Kosten)/(1+CRV)` — die Quote, ab der sich der Handel **nach Gebühren** trägt. Bei 3 % Spot-Kosten und CRV 2,0: **53,3 %** statt 33,3 % |
| **Potential** | `quote × CRV − (1−quote)` — der Erwartungswert in R, **gebührenfrei** |

⚠️ **Das Potential ist bei reiner Basisrate per Konstruktion NULL** — bei jedem
CRV. Nur was die Quote über ihre Basisrate hebt, erzeugt Potential. Heute ist
das ausschließlich H, und H läuft als Schatten bis etwa 19.09.2026.

⚠️ **`potential.py` ist gebaut, geprüft — und an nichts angeschlossen.** Kein
Modul importiert es.

---

## Bewertung der drei Verdachtsstufen — Aufgabe, Wirkung, Nutzen

⚠️ **NACHGETRAGEN AM 29.08.2026.** Nutzerauftrag: *„nicht nur was sie tut,
sondern auch **ob und warum** sie das tut."* Die Abschnitte oben beschreiben,
was passiert. Hier steht, ob es seinen Zweck erfüllt.

**Drei Prüffragen je Stufe:**

1. Was ist die **konkrete Aufgabe** — heute und laut Plan?
2. Erfüllen die Unterpunkte ihren Zweck **für die Stufe selbst**?
3. Erfüllen sie ihn **für die weiteren Abläufe**?

---

### Der Trichter

**Aufgabe laut Plan — wörtlich aus `rollen_gate.py`:**

> *„WOFÜR DIESES MODUL WIRKLICH DA IST: **DIE DURCHLÄSSIGKEIT ZU ZÄHLEN.**
> Der Deadloop ist die Frage ‚warum kauft das System nie?', und die lässt sich
> ohne Zahlen nicht beantworten. Bisher konnte man am Ende sehen, dass nichts
> herauskam — aber nicht, an welcher Stufe es verschwand."*

✔ **Der Trichter ist ein Messinstrument, kein Filter.** Das ist die
ursprüngliche Aufgabe, und sie ist erfüllt: seit dem 13.08. ist sichtbar, wo
Signale verschwinden.

⚠️ **Aber er hat eine zweite Rolle bekommen, die nie beschlossen wurde.** Zehn
seiner elf Stufen verwerfen tatsächlich. Aus dem Messinstrument ist nebenbei
die Filterkette geworden — und niemand hat je entschieden, ob die Stufen, die
gut *messen*, auch gut *filtern*.

**Und der Plan sagt ausdrücklich etwas anderes:**

> *„DER ERSATZ IST KEINE NEUE SCHWELLE, SONDERN DER ENTSCHEIDER. Die
> kalibrierte Trefferquote gegen den Kosten-Breakeven **IST der Filter**."*

⚠️⚠️ **Der Plan sieht Stufe 11 als den Filter vor. Sie zählt nur.** Damit
filtern zehn Stufen, die es nicht sollen, und eine filtert nicht, die es soll.

#### Prüffrage 2: erfüllen die Unterpunkte ihren Zweck für die Stufe selbst?

| Stufe | Aufgabe | für sich selbst |
|---|---|---|
| 1 auftrag | Paar erlaubt? | ✔ ja |
| 2 fakten | Datenlage reicht? | ✔ ja |
| 3 lagebild | Rolle A geliefert? | ✔ ja |
| 4 anlass | Faktensatz geändert? | ✔ ja — misst, sperrt nicht (O-36) |
| 5 auswahl | beste k der Gruppe? | ✔ ja, **gemessen** (+1,01 %, t 3,20) |
| 6 wiederholung | kürzlich gefragt? | ✔ ja |
| 7 urteil | vertragskonform? | ✔ ja |
| 8 aktion | ein Einstieg? | ✔ ja |
| 9 geometrie | Zonen rechenbar? | ✔ ja |
| 10 risikoschicht | Topf und Cash da? | ✔ ja |
| **11 entscheider** | trägt sich der Handel? | ⚠️ **rechnet richtig, wirkt nicht** |

✔ **Zehn von elf erfüllen ihren eigenen Zweck einwandfrei.** An den Form- und
Kostenstufen ist nichts auszusetzen.

#### Prüffrage 3: erfüllen sie ihn für die weiteren Abläufe?

⚠️ **Hier bricht es.** Drei Befunde:

**(a) Die Reihenfolge verbrennt Modellaufrufe.** Stufe 11 ist die einzige
inhaltliche Bewertung — und sie steht **nach** dem Modellaufruf (Stufe 7).
Wenn ein Fall sich nicht trägt, ist der Aufruf längst bezahlt. Eine Bewertung,
die nach der teuersten Stufe steht, kann nichts sparen.

**(b) „Zählen statt verwerfen" beruht auf einem Zustand, den es nicht mehr
gibt.** Die Begründung steht in `gegenpruefer_rollen.py`:

> *„Ein Wächter, der selbst verwirft, macht seine eigene Wirkung unsichtbar —
> man sieht nur noch, was durchkam, nie was er weggenommen hat. **Und das
> System hat monatelang nicht gekauft**; ein weiterer stiller Filter ist genau
> das Risiko, das gerade beseitigt wurde."*

⚠️ **Der zweite Halbsatz gilt nicht mehr.** Das System hat seit dem 19.08.
über 1.000 Einstiegssignale erzeugt. Die Vorsichtsmaßnahme aus der
Deadloop-Zeit läuft weiter, obwohl ihr Anlass entfallen ist.

**(c) Der Maßstab von Stufe 11 ist der verworfene.** Sie rechnet
`Breakeven = (1 + Kosten)/(1 + CRV)` — also **mit Gebühren**. Bei 3 %
Spot-Kosten und CRV 2,0 verlangt sie 53,3 % statt 33,3 %. Als Filter wäre das
genau die Definition, die am 25.08. verworfen wurde („guter Trade = Potential,
nicht Gebührendeckung"). **Dass sie nur zählt, ist deshalb heute ein Glück —
nicht ein Mangel.**

⚠️ **Daraus folgt eine klare Reihenfolge:** Erst muss Stufe 11 den richtigen
Maßstab bekommen (Potential statt Breakeven), **dann** darf sie verwerfen.
Umgekehrt wäre es schädlich.

---

### Die Vorstufe

**Übergeordnete Aufgabe:** aus verstreuten Quellen **einen** Faktensatz bauen
und prüfen, ob er zum Fragen reicht.

**Was im Detail passiert:**

| Schritt | Was | Ergebnis geht an |
|---|---|---|
| Kursreihe lesen | Kurs, ATR über `rollen_eingabe.kurs_eur/atr_eur` | Rechnung (Stop), Rolle BC (Text) |
| Bestand lesen | ⚠️ **beide** Quellen, Hebelposition hat Vorrang (S6b) | Rolle BC, Positionsführung |
| Marken bestimmen | Unterstützung, Widerstand mit Berührungszahl | Rolle BC **und später H** |
| Lagebild einsetzen | das Ergebnis von Rolle A | Rolle BC |
| Zusatzfakten | Lebendigkeit, Termine, Positionierung (Rolle G) | Mail, teilweise Rolle BC |
| Mindestkriterien | R-R1 bis R-R3 | Trichterstufe 2 |

**Was sie NICHT tut, und warum das richtig ist:**

⚠️ **Sie bewertet nicht.** „Faktenlage ausreichend" heißt *genug zum Fragen*,
nicht *gut genug zum Handeln*. Das ist die saubere Trennung: eine Stufe, die
Vollständigkeit prüft, darf nicht heimlich über Güte entscheiden.

#### Bewertung

| Prüffrage | Urteil |
|---|---|
| **1 Aufgabe klar?** | ✔ ja, und sie ist die „eine Stelle" — bis 12.08. baute jedes Messskript die Eingabe selbst, sechs Kopien |
| **2 Zweck für sich?** | ✔ ja |
| **3 Zweck für die weiteren Abläufe?** | ⚠️ **eine Lücke: N-9** |

⚠️ **N-9 — elf Zusatzfakten erreichen keine Mail.** `bc_ein["fakten_roh"]`
wird gebaut, aber an der Naht (`rollen_lauf.py:1487/1537`) nicht gelesen. Die
Vorstufe liefert korrekt; der Abnehmer fehlt. **Seit dem 13.08. offen.**

✔ **Ansonsten unverdächtig.** Die Vorstufe ist die sauberste Stufe des
Systems: klare Aufgabe, keine Vermischung, ein Ort.

---

### Der „Vorfilter" — Nachmerkmal H

**Übergeordnete Aufgabe laut Plan:** *markieren, nicht sperren* — vier Wochen
mitschreiben, dann prüfen, ob die von H aussortierten Signale wirklich die
schlechteren waren.

**Was im Detail passiert:**

| Schritt | Was |
|---|---|
| **A — frei** | keine Marke über dem Kurs mit ≥ 2 Berührungen unterhalb des **Ziels** |
| **B — gedeckt** | eine Marke unter dem Kurs mit ≥ 2 Berührungen oberhalb des **Stops** |
| **H = A und B** | nur LONG. Für SHORT `h = None`, nicht `h = False` |

**Was mit den Ergebnissen geschieht — drei Wege, alle verdrahtet:**

| Weg | Ziel | Zweck |
|---|---|---|
| **eigene Tabelle** | `vorfilter.schreibe()`, Zeile 1966 | die Schatten-Auswertung ab ~19.09. |
| **Wahrscheinlichkeit** | `_WK.saetze(h=…)`, Zeile 1763 | +4,5 Punkte auf die Quote — **der einzige tragende Beitrag** |
| **Mail** | zwei Zeilen | der Nutzer sieht, was ein späterer Filter wegnähme |

✔ **Die Ergebnisverwertung ist vollständig und sauber.** Nichts fällt heraus.

#### Bewertung

| Prüffrage | Urteil |
|---|---|
| **1 Aufgabe klar?** | ✔ ja — „Schatten bis ~19.09., dann Entscheidung" |
| **2 Zweck für sich?** | ✔ **ja.** Er schreibt mit, was er soll, und die Auswertung ist dadurch möglich |
| **3 Zweck für die weiteren Abläufe?** | ⚠️ **nein — und der Grund ist der Name** |

⚠️ **Warum er „Vorfilter" heißt und keiner ist.** Er braucht Stop und Ziel des
Signals; die entstehen erst in der Rechnung (Zeile 1517), und die braucht das
Urteil von Rolle BC (Zeile 1108). H kann frühestens ab 1517 laufen — heute
läuft er bei 1741.

**Die Abwägung dahinter ist dokumentiert und war bewusst:**

> *„Ein Unterschied zur Messung bleibt, und er ist beabsichtigt. Dort standen
> Stop und Ziel auf fester Geometrie (k × ATR, CRV 2,0); hier stehen die
> **echten** Werte des Signals."*

⚠️ **Damit ist die Vermutung „er steht hinten, damit keine Daten verloren
gehen" nicht der Grund** — aber sie trifft etwas Verwandtes: Ein echter
Vorfilter würde nicht Information *abschneiden*, sondern über eine **fremde
Geometrie** urteilen. Er würde k × ATR bewerten statt den Stop, den das Signal
wirklich bekommt.

**Drei mögliche Aufgaben — keine ist beschlossen:**

| H steht … | braucht | kann | Preis |
|---|---|---|---|
| **vorn** | feste Geometrie (k × ATR, CRV 2,0) | Modellaufrufe **sparen** | urteilt über eine Geometrie, die nicht die gehandelte ist |
| **hinten** *(heute)* | das fertige Signal | nur beschreiben | der Aufruf ist längst bezahlt |
| **in Stufe 11** | das fertige Signal — *wie heute* | die Handlung **begründen** oder verwerfen | keiner: dieselbe Stelle, nur mit Wirkung |

✔ **Fachliche Einordnung:** H ist heute korrekt gebaut und falsch benannt. Sein
Beitrag von +4,5 Punkten fließt bereits in die Quote — er ist damit faktisch
schon **ein Teil von Stufe 11**, nur ohne deren Wirkung. Der Weg in die dritte
Zeile ist deshalb kein Umbau, sondern eine Freischaltung.

---

> ## ⚠️ STANDVERMERK 17.09.2026 — der Rollenteil unten ist auf dem Stand 29.08.
>
> ⚠️ **Bewusst NICHT von Hand nachgetragen** (Nutzerentscheidung 15.09., Weg A,
> Schritt 58: das geltende Regelblatt wird aus dem Code **erzeugt**, weil ein
> handgepflegtes Manual dreimal veraltet ist). Dieser Vermerk sagt nur, **was
> hier nicht mehr stimmt**, damit niemand die alten Sätze anwendet:
>
> | Regel | hier | heute |
> |---|---|---|
> | R-A1 | Rolle A „ein- bis zweimal täglich“ | Lagebild bis **3 h** gültig, je Umlauf neu |
> | R-A2 | feste Betragsstaffel (3+ → 500 EUR …) | Betrag aus **r(q)** und Kapital (Paket B, 11.09.) |
> | R-R6 | „was in A steht, weiß BC“ | BC bekommt **nur Lage und Gleichlauf**, nie die Einstufung je Klasse (2.457-w2) |
> | R-R3 G3 | „keine G-Quelle im BC-Faktentext“ | seit **01.09.** verletzt: BC bekommt die Terminmarkt-Sätze (2.457-w1) |
> | G-Abschnitt | „nach der Mail“, „49,8 % der Signale“, Regime bei G | G läuft **nebenläufig nach dem Urteil**, Zahlen von 26.08. sind alt; G wird auch nur mit Rahmen-Sätzen gefragt (2.457-w9) |
>
> Verbindlich ist bis zum Regelblatt aus Schritt 58 der **Code**, dazu
> `Basisinfos/REGISTER_Befunde.md` und der Plan zu Schritt 59.

### Rolle G — was und warum nach dem Versand geprüft wird

**Was sie prüft:** den Fall auf **anderer** Faktengrundlage als Rolle BC —
offene Kontrakte, Finanzierungsrate als Perzentil, Anteil der Long-Konten,
Marktregime mit Dauer. *„Nichts davon steht im Faktentext von Rolle BC."*

**Was sie ausdrücklich NICHT sieht, jeweils mit Grund:**

| | |
|---|---|
| die gerechnete Geometrie | Stop, Ziel, Betrag, CRV liegen auf der deterministischen Schiene — das Modell hat sie nicht erzeugt und soll sie nicht beurteilen |
| die Trefferbilanz | sie entsteht **aus** den Urteilen des Modells; sie zurückzugeben macht aus einer Messung eine Rückkopplung |
| Aktion und Begründung | sonst echot das zweite Modell das erste — Anker-Effekt |

⚠️ **Von drei Aufrufen sind zwei weggefallen:**

| | |
|---|---|
| Richtungsabgleich | stillgelegt 16.08. — 17× LONG in 2.469 Prüfungen, **dieselben Fakten** wie Rolle BC (Homogeneous Debate) |
| Konsistenzprüfung | entfernt 17.08. — vom Nutzer abgelehnt: *„war nie meine Anforderung"* |

**Warum nach dem Versand:** Sie läuft in einem eigenen Thread
(`threading.Thread(daemon=True)`, Zeile 715), *„damit ein hängender Aufruf
nicht die ganze Reihe blockiert"*. Der Hauptfaden wartet
`WARTE_MAX_SEKUNDEN`, dann geht die Mail — mit oder ohne Einwand.

⚠️ **Der Grund ist Durchsatz, nicht Fachlichkeit.** Z.ai erlaubt 2
gleichzeitige Aufrufe; ein Umlauf braucht 20–40. Ohne Nebenläufigkeit stünde
die ganze Reihe.

#### Bewertung

| Prüffrage | Urteil |
|---|---|
| **1 Aufgabe klar?** | ✔ ja — unabhängige Zweitmeinung auf fremder Faktengrundlage. Die Abgrenzung (was sie nicht sieht) ist vorbildlich begründet |
| **2 Zweck für sich?** | ⚠️ **teilweise** — sie erreicht nur **49,8 %** der Signale |
| **3 Zweck für die weiteren Abläufe?** | ⚠️ **nein** |

⚠️ **Eine Gegenprüfung nach dem Versand kann nichts mehr verhindern.** Sie ist
heute eine **Nachdokumentation**: 1.151 Urteile, 749 konsistent, 354
Widerspruch — und jeder dieser 354 Widersprüche betrifft eine Mail, die schon
beim Nutzer war.

**Das ist kein Baufehler, sondern ein ungelöster Zielkonflikt:**

| Wenn Rolle G … | dann | Preis |
|---|---|---|
| **vor** der Mail läuft | kann sie **widersprechen** | die Mail wartet bis zu 9 Minuten, bei 2 gleichzeitigen Plätzen und 20–40 Fällen je Umlauf |
| **nach** der Mail läuft *(heute)* | Durchsatz bleibt | ⚠️ ihr Widerspruch ändert nichts mehr |
| **nur bei Grenzfällen** vorher | beides | ⚠️ „Grenzfall" ist nicht definiert — es bräuchte das Potential |

⚠️ **Die dritte Zeile hängt am selben fehlenden Baustein wie alles andere.**
Ohne eine Zahl, die sagt „dieser Fall ist knapp", lässt sich nicht
entscheiden, wo sich das Warten lohnt.

---

## Die vollständige Matrix — jede Stufe, drei Prüffragen

⚠️ **NACHGETRAGEN AM 29.08.2026, ZWEITER ANLAUF.** Der erste Versuch lieferte
Fließtext mit Sammelurteilen („zehn von elf einwandfrei") statt der einzelnen
Zeilen. Damit war das Gesamtbild nicht bewertbar. Hier steht **jede** Stufe
einzeln.

**Die drei Prüffragen:**

| | |
|---|---|
| **F1** | Was ist die konkrete Aufgabe — heute bzw. laut Plan? |
| **F2** | Erfüllt die Stufe ihren Zweck **für sich selbst**? |
| **F3** | Erfüllt sie ihn **für die weiteren Abläufe** — also für alles, was danach kommt? |

**Namenskonvention in diesem Abschnitt:** jede Stufe wird mit Nummer **und**
Namen genannt. „Stufe 11" allein ist keine Auskunft.

---

### Teil A — Die elf Trichterstufen einzeln

| Nr | Stufe | F1 · Aufgabe | F2 · für sich | F3 · für die weiteren Abläufe |
|---|---|---|---|---|
| **1** | **Auftrag**<br>„Instrument und Strategie erlaubt" | Prüft das Paar gegen `ERLAUBTE_PAARE`. Verhindert `hebel × akkumulation` und `absicherung × swing` | ✔ **ja** | ⚠️ **nein.** Sie läuft **einmal am Lauf-Anfang mit der Vorgabe**. Danach setzt R-A13 (Strategie gehoert zum Asset) die Asset-Strategie, und die Rechnung erzeugt das Etikett — beides ungeprüft. Seit I-2 wird der Konflikt wenigstens **gemeldet** |
| **2** | **Fakten**<br>„Faktenlage ausreichend" | Mindestkriterien R-R1 bis R-R3: reicht die Datenlage zum Fragen? | ✔ **ja** | ⚠️ **teilweise.** Sie prüft, was **Rolle BC** braucht. Die elf Zusatzfakten (N-9) prüft sie nicht — die erreichen ohnehin keine Mail |
| **3** | **Lagebild**<br>„Lagebild geliefert" | Hat **Rolle A** (Marktlage, erstes Modell, ein Aufruf je Umlauf) geantwortet? | ✔ **ja** | ✔ **ja.** Das Lagebild geht in jeden Faktensatz |
| **4** | **Anlass**<br>„Faktensatz hat sich geändert" | Kostenfilter: lohnt der Modellaufruf, wenn sich nichts geändert hat? | ✔ **ja** — misst, sperrt nicht (O-36: Anlass misst statt zu sperren) | ✔ **ja.** Er spart genau dort, wo Kosten anfallen: **vor** dem Modellaufruf |
| **5** | **Auswahl**<br>„gehört zu den besten k der Gruppe" | Wählt je Gruppe die besten `k` nach Entwicklung über 250 Handelstage (R-A9: der Rangplatz waehlt aus, nicht die Uhr) | ✔ **ja**, und **gemessen**: +1,01 %, t 3,20 | ⚠️ **teilweise.** Sie ist der größte Filter (3 von 4) und steht richtig — **vor** dem Modellaufruf. Aber sie sagt „besser als die anderen vier", nicht „lohnt sich". Eine **relative** Auswahl ersetzt keine Bewertung |
| **6** | **Wiederholung**<br>„nicht kürzlich schon gefragt" | Cooldown je Strategie und Ergebnis (R-A13 Strategie je Asset, L4/L5 Cooldown je Strategie und Ergebnis): Spot 12 h, Akkumulation 48 h, nach Hebel 3,5 h | ✔ **ja** | ⚠️ **nein — und das ist der Kern des Zielproblems.** Sie ist die **letzte** Stufe vor dem Modellaufruf. Wer sie passiert, wird gefragt. Damit ist **der Takt der faktische Auslöser** |
| **7** | **Urteil**<br>„Urteil geliefert und vertragskonform" | Hat **Rolle BC** (erstes Modell, ein Aufruf je Asset) geantwortet, und hält die Antwort den Vertrag? | ✔ **ja** | ✔ **ja.** Formfehler werden korrigiert, Sinnfehler abgelehnt (R-A5: Formfehler korrigieren, Sinnfehler ablehnen) |
| **8** | **Aktion**<br>„Aktion ist ein Einstieg" | Trennt Einstiege von HALTEN/REDUZIEREN | ✔ **ja** | ✔ **ja.** Nur Einstiege brauchen Geometrie und Budget |
| **9** | **Geometrie**<br>„Zonen rechenbar" | Lassen sich Einstieg, Stop und Ziel rechnen? | ✔ **ja** | ✔ **ja.** Ohne Zonen kein Signal |
| **10** | **Risikoschicht**<br>„Töpfe, Cash, Positionsgröße" | Reichen Topf und Cash für die Position? | ✔ **ja** | ⚠️ **teilweise.** Sie prüft, ob **Geld da ist** — nicht, ob das Budget **eingehalten** wird. Nach R-A18 (Risikobudget ist heute eine Rechengroesse) wird es in 74,3 % der Fälle überschritten |
| **11** | **Entscheider**<br>„Trefferquote schlägt den Breakeven" | Laut Plan **der** Filter: kalibrierte Trefferquote gegen Kosten-Breakeven | ⚠️ **rechnet richtig, wirkt nicht** — bucht „verloren", ohne zu verwerfen | ⚠️ **nein**, aus drei Gründen — siehe Teil C |

---

### Teil B — Die drei Stufen außerhalb des Trichters

| Stufe | F1 · Aufgabe | F2 · für sich | F3 · für die weiteren Abläufe |
|---|---|---|---|
| **Vorstufe**<br>Faktenaufbau (`rollen_eingabe`) | Aus Kursen, Beständen, Marken und dem Lagebild **einen** Faktensatz bauen | ✔ **ja.** Die „eine Stelle" gegen sechs Kopien | ⚠️ **eine Luecke: N-9 (elf Zusatzfakten erreichen keine Mail).** `bc_ein["fakten_roh"]` wird gebaut, aber an der Naht nicht gelesen. Sie liefert korrekt, **der Abnehmer fehlt** — offen seit 13.08. |
| **Nachmerkmal H**<br>(`vorfilter.py`, Zeile 1741) | Markieren, nicht sperren: vier Wochen mitschreiben, dann entscheiden | ✔ **ja.** Alle drei Wege verdrahtet: eigene Tabelle · +4,5 Punkte in die Quote · zwei Mailzeilen | ⚠️ **nein.** Er kann nichts sparen (steht nach dem Modellaufruf) und nichts verwerfen. Sein Beitrag fließt aber **schon** in die Quote — er ist faktisch Teil von Stufe 11 (Entscheider) ohne deren Wirkung |
| **Rolle G**<br>(Z.ai, das **zweite Modell**) | Zweitmeinung auf **fremder** Faktengrundlage: Terminmarkt, Funding, Long-Anteil, Regime | ⚠️ **teilweise.** Erreicht **49,8 %** der Signale. Zwei von drei Aufrufen sind weggefallen (Richtungsabgleich 16.08., Konsistenzpruefung 17.08.) | ⚠️ **nein.** Sie läuft **nach** dem Versand — 354 Widersprüche betreffen Mails, die schon beim Nutzer waren |

⚠️ **Nicht verwechseln:** `positionierung.py` ist **nicht** Rolle G. Es liefert
nur die Fakten, die Rolle G bekommt. Und **Z1**
(`gegenpruefer_rollen.py`) ist ein *deterministischer* Prüfer, **kein Modell** —
er fragt nur, ob die Antwort ihrer eigenen Faktenlage treu ist.

---

### Teil C — Warum Stufe 11 (Entscheider) F3 nicht erfüllt

Drei Gründe, jeder einzeln belegt:

| | Befund | Beleg |
|---|---|---|
| **C1** | Sie steht **nach** dem Modellaufruf (Stufe 7, Urteil). Eine Bewertung nach der teuersten Stufe kann nichts sparen | Zeile 1592 gegen Zeile 1108 |
| **C2** | Sie **verwirft nicht**. Die Begründung („das System hat monatelang nicht gekauft") ist entfallen — seit 19.08. über 1.000 Einstiegssignale | `gegenpruefer_rollen.py:240 ff.` |
| **C3** | Ihr Maßstab ist die **Gebührendeckung** — `(1+Kosten)/(1+CRV)`, bei 3 % Spot-Kosten 53,3 % statt 33,3 % | `trefferbilanz.breakeven()` |

✔ **Daraus folgt eine Reihenfolge, keine Liste:** Zuerst **C3** (der Maßstab
muss das gebührenfreie Potential werden), dann **C2** (dann darf sie
verwerfen), dann **C1** (dann lohnt es, sie nach vorn zu ziehen, soweit die
Geometrie es zulässt). **Umgekehrt wäre jeder Schritt schädlich** — eine Stufe
scharf zu schalten, die den falschen Maßstab hat, filtert nach
Gebührendeckung.

---

### Teil D — Das Gesamtbild in einem Satz je Zeile

| | Anzahl | Stufen |
|---|---|---|
| **F2 erfüllt** *(Zweck für sich selbst)* | **12 von 14** | alle außer Stufe 11 (Entscheider) und Rolle G |
| **F3 erfüllt** *(Zweck für die weiteren Abläufe)* | **5 von 14** | 3 Lagebild · 4 Anlass · 7 Urteil · 8 Aktion · 9 Geometrie · **und sonst nichts** |
| **F3 teilweise** | 4 | 2 Fakten · 5 Auswahl · 10 Risikoschicht · Vorstufe |
| **F3 nicht erfüllt** | **5** | 1 Auftrag · 6 Wiederholung · 11 Entscheider · Nachmerkmal H · Rolle G |

⚠️ **Das Muster ist eindeutig: Was Form prüft, funktioniert. Was Inhalt prüfen
soll, wirkt nicht.** Die fünf Stufen mit vollem F3 sind ausnahmslos
Formprüfungen (3 Lagebild · 7 Urteil · 8 Aktion · 9 Geometrie) und der Kostenfilter 4 Anlass. Keine einzige inhaltliche Stufe
erfüllt F3.

⚠️ **Und die Stufe, die heute faktisch auslöst, ist Nr. 6 (Wiederholung) —
der Cooldown.** Sie ist die letzte vor dem Modellaufruf; wer sie passiert,
wird gefragt. Genau das benennt die Zielvorgabe als das, was **nicht** sein
soll.


---

# Nachtrag 2026-08-13: Einstieg, Ausstieg und Gate der Rollen-Kette

Was hier steht, ist der **IST-Zustand der Regeln** für die neue Rollen-Kette.
Die Herleitung mit allen Messungen steht im `Regelwerk_Entscheidungslog.md`
(Nachtrag 12./13.08.) und in `Umbauplan_Gesamtsystem_12_08.md` Kap. 12–13.

## A. Wer welche Zahl bestimmt

**Das Sprachmodell nennt keine Risikoparameter.** Es liefert ein Urteil in
Worten — Richtung, Begründung, Gegengrund — und **zwei** Zahlen, und die auch
nur, weil sie Urteile sind und keine Schätzungen:

| Feld | was es ist |
|---|---|
| `umgeworfen_preis_eur` | der Kurs, bei dem das Modell seine eigene Begründung für widerlegt erklärt |
| `umgeworfen_bis` | bis wann die Begründung gelten soll |

**Alles andere rechnet das System** (`agent/entscheidungsrechnung.py`):
Einstiegszone, Stop, Ziel, Haltedauer, Betrag, Hebel.

> Der Unterschied liegt in der **Frage**, nicht in der Zahl. Auf „wo setzt du
> den Stop?" antwortet ein Sprachmodell mit einem Risikoparameter, den es nicht
> schätzen kann — im Live-Lauf 1,26 %, ein Band mit gemessen 0,0 % Trefferquote.
> Auf „was widerlegt dich?" antwortet es mit einem Urteil über die eigene
> Begründung.

## B. Der Stop — drei Grenzen

| | Wert | Quelle |
|---|---|---|
| **Zielwert** | 2,5 × ATR | zwischen den Praxisstandards (Chandelier 3×, Elder 2×) |
| **Untergrenze RM-1b** | 2,5 % des Kurses | `risiko.sl_abstand_eng_schwelle_relativ` |
| **Untergrenze RM-1c** | 0,75 × ATR | `risiko.sl_abstand_min_atr_faktor` |
| **Obergrenze** | **25 % des Kurses** | **NEU 12.08.** |

Es gilt die **strengere** der beiden Untergrenzen — also der *größere*
geforderte Abstand, das heißt die *niedrigere* Stopmarke.

**Warum es erstmals eine Obergrenze gibt:** ein Stop von 40 % fällt durch jede
Untergrenze und ruiniert die Rechnung trotzdem — er macht die Position winzig
und die Haltedauer unbegrenzt. Nur fällt er niemandem auf, weil er „vorsichtig"
aussieht.

**Der Widerlegungspreis setzt den Stop, wenn er innerhalb dieser Grenzen
liegt.** Sonst gilt der Rauschboden bzw. die Obergrenze, und der Text sagt es
(„Widerlegungspreis lag im Rauschen").

## C. Das Ziel — an der Struktur, nicht an der Formel

Das Ziel geht **kurz vor** den nächsten Widerstand (¼ ATR Abstand), nicht
mechanisch auf CRV 2,0. Liegt der Widerstand jenseits des mechanischen Ziels,
bleibt es beim mechanischen.

**Reicht der Weg nicht für CRV 2,0, wird das ausgewiesen, nicht
hochgerechnet.** Ein Ziel hinter einer Mauer ist kein Ziel.

## D. Betrag und Hebel

`Risiko = Betrag × Hebel × Stopabstand`. Zwei der drei sind vorgegeben
(Risikobudget, Wunschbetrag), der dritte folgt. Bei Spot ist der Hebel 1, dann
folgt der Betrag.

**Reihenfolge: erst die Deckel auf den Einsatz, dann der Hebel.** Andersherum
blieb nach einem greifenden Topf-Deckel die Hälfte des Risikobudgets ungenutzt.

**Deckel:** Topf (absolut in Euro, nicht als Portfolio-Anteil), Höchstbetrag
1.000 €, Mindestbetrag 100 €. Dazu RM-11 (Liquidationsabstand) und der
Höchsthebel.

**Kein Ergebnis ohne Grundlage:** fehlt Kurs, ATR oder Risikobudget, kommt
**keine** Empfehlung — nicht eine geratene.

## E. Der Ausstieg — fünf Wege, ein Termin

`agent/ausstiegsrechnung.py`, täglich 07:15 nach dem Backward-Tracking (6:00).
**Advisory-only:** es wird nichts ausgeführt.

| Auslöser | Empfehlung | Neu? |
|---|---|---|
| Ziel zu **75 %** erreicht | ZIEL IN REICHWEITE → **Verkaufsauftrag hinterlegen** | neu 13.08. |
| Ziel **erreicht**, Position noch im Depot | ZIEL ERREICHT — VERKAUFEN | neu 13.08. |
| Nachgezogener Stop bereits unterschritten | JETZT SCHLIESSEN | neu 13.08. |
| Widerlegungspreis erreicht | JETZT SCHLIESSEN | neu 13.08. |
| MFE ≥ +1 R | STOP NACHZIEHEN (Trailing) | seit 05.08. |
| Frist abgelaufen | Zusatz „· FRIST ABGELAUFEN" | neu 13.08. |

**Der Trailing-Stop bleibt unverändert** — ab +1 R auf `MFE − 1 R`, nie
zurückgenommen. Bei genau +1 R sichert er null (er steht auf dem Einstand);
das ist der am 01.08. verworfene Breakeven-Lock, aber die gemessenen +0,092 R
sind **mit** diesem Randfall gemessen. Er wird benannt, nicht wegdefiniert.

**Nur echter Bestand löst eine Mail aus.** `signals` enthält Empfehlungen; von
45 Signal-Symbolen lagen 28 nicht im Depot. Was dort nicht liegt, erscheint als
Messpunkt unter „Signalverfolgung", nicht als Handlungsanweisung.

**Was nicht maschinell prüfbar ist, wird nicht behauptet:** `umgeworfen_durch`
ist Prosa und wird gezeigt, nicht ausgewertet.

## F. Das Gate — was entfällt, was gezählt wird

**Die Konfidenz-Schwelle ist ersatzlos entfallen.** Nicht durch Wahl, sondern
als Folge: die neue Kette produziert keine Konfidenz. Sie hat auch nie gewirkt
(r = +0,073 gegen das realisierte CRV, n = 92), und das Regime stand über 1.022
Fälle konstant auf „baer" — die Schwelle also faktisch immer bei 75.

**Der Ersatz ist der Entscheider:** die kalibrierte Trefferquote gegen den
Kosten-Breakeven. Eine Mechanik statt zwei.

**Die Faktorzahl wird mitgeschrieben, nicht scharf geschaltet** — sie zeigte in
der Messung keinen Effekt.

**Neu: die Durchlässigkeit wird je Stufe gezählt** (`agent/rollen_gate.py`,
Tabelle `gate_durchlaessigkeit`). **Elf Stufen** (Stand 24.08.2026; bis zum
22.08. acht), und die letzte zählt nur. Damit ist erstmals beantwortbar, *wo*
die Kette Signale verliert.

**Die RM-Schicht bleibt unangetastet** (RM-1…RM-7, Cash-Reserve,
Positionsgrößen-Deckel).

## G. Betriebsregeln

**Der Staleness-Watchdog prüft jetzt auch den Preis-Cache**, nicht nur Historie
und Kraken-OHLC. Ausgefallen war am 19.07. genau das, was nicht überwacht
wurde — am 21.07. wurden daraufhin 42 von 42 Assets abgewiesen, ohne dass es
jemand merkte.

**Ein Lauf, der ALLES abweist, meldet sich** — einmal je drei Stunden, erst ab
drei Werten. Ein Lauf ohne Signale ist sonst von einem Lauf ohne Gelegenheiten
nicht zu unterscheiden.

**Ein Prädikat für „Empfehlung":** `db.IST_EMPFEHLUNG` =
`groq_raw_response IS NOT NULL`. `gate_passed` wäre falsch — der
AnalystResponseInvalid-Fallback setzt es auf True, ohne dass eine Modellantwort
vorliegt. `db.pruefe_signal_kriterien()` schlägt Alarm, sobald die drei
möglichen Kriterien auseinanderlaufen.

## H. Zwei Schienen, zwei Textregeln

| | wer liest es | Regel |
|---|---|---|
| **Faktentext** | das Sprachmodell | R-T1…R-T9: relativ vor absolut, benanntes Fenster |
| **Faktenblock / E-Mail** | der Nutzer | **absolut zuerst**, Etikett statt Perzentil, **eine** Währung, keine R-Angaben |

R-T1/R-T2 wurden für ein Modell hergeleitet, das absolute Zahlen nicht
einordnen kann. Der Nutzer kann das.


---

# Nachtrag 2026-08-13 (abends): Betrieb, Gate und Hebel

Ergänzt den Nachtrag vom selben Tag. Dort steht der IST-Zustand der *Regeln*,
hier der des *Betriebs*.

## Wie ein Lauf gestartet wird

`agent/rollen_lauf.py` ist der einzige Ort, an dem die Kette zusammengesetzt
wird. Drei Betriebsarten:

| | Modellaufruf | Netz | Schreiben | Mail |
|---|---|---|---|---|
| **trocken** | nein | **nein** | nein | nein |
| **probe** | ja | ja | in die übergebene Verbindung | gebaut, nicht verschickt |
| **scharf** | ja | ja | ja | verschickt |

**Die Verbindung wird übergeben, nie im Modul geöffnet** — wer den Lauf
startet, entscheidet, auf welche Datenbank er wirkt. Ein unvorgesehenes
Instrument/Strategie-Paar bricht **vor** der Schleife ab.

**Trocken heißt auch: kein Netz.** `baue_fall()` holt sonst die
Finanzierungsrate, und jeder externe Aufruf bucht seinen Gesundheitsstand in
`api_health_status` — ein Trockenlauf schriebe damit in die Produktivdatenbank.

## Das Gate zählt, es filtert nicht

**Elf Stufen** (Stand 24.08.2026, `agent/rollen_gate.py::STUFEN_NAMEN` — dort
nachsehen, nicht hier abschreiben):

Auftrag · Fakten · Lagebild · **Anlass** · **Auswahl** · **Wiederholung** ·
Urteil · Aktion · Geometrie · Risikoschicht · Entscheider

**Die letzte zählt nur** — sie meldet, dass sich ein Trade rechnerisch nicht
trägt, und nimmt ihn nicht heraus.

⚠️ **Drei der elf sind BREMSEN, keine Mängel** — der Unterschied gehört in
jede Auswertung, sonst liest sich ein gesparter Aufruf wie ein verworfenes
Urteil:

| Stufe | ein Verlust dort heißt |
|---|---|
| `anlass` | Faktensatz unverändert — **gewollt**, spart einen Aufruf |
| `auswahl` | nicht unter den besten k (`R-A9`) — **gewollt** |
| `wiederholung` | Mindestabstand (Cooldown) — **gewollt** |
| `fakten` · `lagebild` · `auftrag` | ⚠️ **Datenlücke — hier fehlt etwas** |
| `urteil` | das Modell wurde **gefragt** und die Antwort verworfen |

Am 24.08. hat eine Zusammenfassung „größter Verlust bei `anlass`" als
*„der LLM-Generator hängt"* gelesen. `anlass` ist ein **Hash des
Faktentextes**, kein Modell.

**Die Konfidenz-Schwelle ist ersatzlos entfallen.** Ihr Ersatz ist der
Entscheider selbst, nicht eine neue Schwelle.

**Die Faktorzahl wird mitgeschrieben, nicht scharf geschaltet** — und seit dem
13.08. ist auch klar, warum sie es nicht sein *kann*: sie nimmt nur zwei Werte
an und sagt die Aktion fast vollständig voraus (Umbauplan Kap. 15).

## Hebel

Sieben Aktionen statt fünf, in der Schreibweise der alten Kette. **Das Modell
nennt die Richtung, das System rechnet den Faktor** — der folgt aus
Risikobudget und Liquidationsabstand.

**Die Richtung wird nicht geraten.** Fehlt sie bei ERÖFFNEN oder NACHKAUFEN,
wird die Antwort abgewiesen: bei der Tranche ist die kleinste Größe die
vorsichtige Antwort, bei der Richtung gibt es keine.

Bei SHORT drehen **Stop, Ziel und Liquidation** — die Liquidation ist dabei die
stillste: läge sie unter dem Einstieg, könnte sie nie greifen.

## Z1 zählt, es verwirft nicht

Vier Regeln (Zahlendeckung · Richtungstreue · Zuspitzung · Leerlauf). Ein
Verstoß wird in der Durchlässigkeit vermerkt und steht in der Mail — er nimmt
nichts aus dem Lauf. Über 20 echte Antworten (Stand **13.08.**):
**null Verstöße.**

⚠️ **Der „Leerlauf" hier ist NICHT `LEERLAUF_ABBRUCH`** aus `R-A11`. Gleiches
Wort, zwei Dinge: hier eine Prüfung auf inhaltsleere Antworten, dort eine
Abbruchbremse gegen den Deadloop.

**Seit P1 (24.08.2026) steht das Urteil auch an der SIGNALZEILE** — bis dahin
gab es es nur in der Durchlässigkeit (aggregiert je Lauf) und in der Mail
(flüchtig). Damit ist erstmals fragbar, ob Signale **mit** einem Treuebruch
anders laufen als saubere:

| Spalte | Bedeutung |
|---|---|
| `z1_verletzt` | `NULL` = **nicht gelaufen** · `""` = geprüft und **sauber** · `"Z-1"` = verletzt |
| `z1_zahlen_geprueft` | wie viele Zahlen die Prüfung tatsächlich gegengelesen hat |

⚠️ **Die Dreiwertigkeit ist der Punkt.** `NULL` und `""` dürfen nie
zusammenfallen — „nicht geprüft" ist etwas anderes als „geprüft und in
Ordnung". Genau diese Verwechslung hat das Projekt beim Cooldown am 14.08.
schon einmal Zeit gekostet. Beide Spalten reisen im NB-Export mit.

---

# Nachtrag 2026-08-16: Die drei Rollen, verbindlich

**Warum dieser Abschnitt existiert.** Die Aufgabe der zweiten Stufe war
**nirgends festgeschrieben** — im ganzen Manual standen zwei Halbsätze
(*„Die Gegenprüfung läuft weiterhin über Z.ai"* und eine Formatnotiz). Alles
Übrige lebte in Code-Kommentaren. Eine Rolle ohne festgeschriebenen Auftrag
lässt sich weder prüfen noch widerlegen.

## R-R1 Die Rollen und ihre Namen

| | **Rolle A** | **Rolle BC** | **Rolle G** |
|---|---|---|---|
| Name | Marktanalyst | Händler | **Gegenprüfer** |
| Stufe | LLM1, Aufruf 1 | LLM1, Aufruf 2 | **LLM2**, Aufruf 3 |
| Aufgabe | Wie steht der MARKT? | Was tun wir mit DIESEM Wert? | Spricht etwas AUSSERHALB unserer Kursdaten dagegen? |
| Grundlage | Leitmärkte, Makro, Stimmung | Kursreihe, Depot, Auftrag, Lagebild | **ausschließlich Fremdquellen** |
| darf NICHT | einzelne Assets beurteilen | Positionsgröße oder Hebelfaktor wählen | **die Empfehlung kippen** |
| Ausgabe | Lage + Einstufung je Klasse | Belege, Aktion, Begründung, Falsifikator | Einwand ja/nein/unklar + Grund + Grundlage |

> **Das B und das C in „Rolle BC" gehören LLM1** — B beurteilt, C handelt; seit
> dem 10.08. in einem Aufruf. **Z.ai ist NICHT dieses C.** Es hieß bis zum
> 17.08. so und war eine Namenskollision.

> ## ⚠️ NACHTRAG 03.10.2026 — die LLM-Ebene der REGEL0 ist eine EIGENE (E-50, E-51, E-52)
>
> Die Tabelle oben gilt für die **Spot-Kette**. Für den Hebel löst seit E-46 die
> **REGEL0** aus (deterministisch, gemessen). Ihre LLM-Ebene ist **neu gebaut**:
> Übernommen sind die Befunde dieses Manuals, kein Prompt-Code.
>
> | | **Markt** | **Trader** | **Entscheider** | Gegenprüfer (nachgelagert) |
> |---|---|---|---|---|
> | Frage | Trägt das **Umfeld** eine Gegenbewegung in Krypto über 24 h? | Trägt die eigene Kurs- und Volumenlage **dieses Werts** die Gegenbewegung? | **Bestätigst** du den Handel? | Spricht etwas außerhalb der Kursdaten dagegen? |
> | Eingabe | Leitmärkte, Makro, Stimmung; **kein** Asset | **anonym**, ohne rsi-Spiegel, **ohne** Markt | nur die **Ergebnisse** von Markt und Trader | nur Fremdquellen (Text) |
> | Ausgabe | *stützt / neutral / spricht dagegen* + Beleg + Gegengrund | dasselbe | *bestätigt / mit Vorbehalt / Einwand* | Einwand |
> | darf NICHT | das Signal kippen (F2), Hebel oder Größe wählen | dasselbe | dasselbe | befürworten |
>
> Aus der REGEL0 kennen die Rollen **nur den Plan**: LONG, Hebel, Ein- und
> Ausstieg nach 24 h und, seit 0.1b, **dass auf eine Gegenbewegung gesetzt
> wird**. Ohne diese Angabe beurteilten sie einen Trendhandel und urteilten
> konstant dagegen (P1, 03.10.). **Nicht** übergeben werden v̂, rsi, Normal,
> Liquidationsgefahr und Trefferquote (R-T4, Anker, R-R2).
>
> **Namen im Code:** `agent/regel0_llm.py`, Rollenkatalog
> `Basisinfos/regel0_llm.yaml`. Sie sind nicht zu verwechseln mit der
> deterministischen Stufe `entscheider` der Spot-Kette oder mit den
> deterministischen Rollen A/B/C des Hebel-Neubaus (Richtung, Bewegung, Sperre).
>
> **Stand 04.10.2026 (E-53, Fassung 0.1e):** In der Mail stehen der **Trader** (5 Stimmen, Mehrheit, sonst *uneinig*)
> und das **Umfeld** nur als Beschreibung, ohne Urteilswort (es urteilte über 2025/26 zu 85 % gleich). Der
> **Entscheider ist ausgesetzt**: Mit nur dem Trader als Eingang wiederholte er ihn (39 von 40). Er ist nicht gestrichen.
> Die Urteilsstufen und der Entscheider werden mit dem Rückspiel neu geprüft (Plan Hebel O22). Bis dahin ist der Block
> **Auskunft, ungemessen**.
> **Riegel gegen Abfragestau:** derselbe Client wie die Spot-Kette, Tageslimit,
> höchstens 6 Signale je Lauf, Abbruch nach 3 Fehlern in Folge. Ausführlich:
> `Voranalyse_Schritt7_Betrieb_02_10.md` §20 bis §20.12.

## R-R2 Die Konstruktionsbedingung

**Ein Parameter gehört zu GENAU EINEM Modell.**

Das ist keine Sparregel. Erhalten zwei Prüfer identische Eingaben, bildet die
Debatte ein **Martingal** — die erwartete Korrektheit verbessert sich über
Runden nicht; LLM-Fehler korrelieren zu über 60 %. Was hilft, ist
**Informationsasymmetrie**: die Prüfung trägt nur, wenn der Prüfer Information
hat, die dem Urteilenden fehlt.

**Gemessen am eigenen System:** der Richtungsabgleich bekam dieselben Fakten wie
Rolle BC und sagte in 2.469 Prüfungen **17-mal LONG**. Genau das vorhergesagte
Verhalten.

## R-R3 Mindestgrundlage der Rolle G

| | |
|---|---|
| G1 | mindestens **zwei unabhängige Quellen** |
| G2 | davon mindestens eine **symbolspezifisch** |
| G3 | **keine** davon im Faktentext von Rolle BC |
| G4 | jede Aussage als **Perzentil oder Extremwert**, nie als Rohwert |
| G5 | liegt zu einem Wert **keine** Grundlage vor, wird **nicht gefragt** |

**IMPLEMENTIERT SEIT 16.08. abends** in `agent/mindestkriterien.py` - geprueft wird bei jedem Aufruf, gemeldet immer, gesperrt nur auf Ansage (`config.yaml mindestkriterien.sperren`). **G1 ist heute nicht erfüllt** — die drei Terminmarktzahlen stammen aus einer
Tabelle. Der Zustand ist dokumentiert, nicht behoben; die Schwelle ist
vorläufig „höchstens zwei fehlende Angaben".

## R-R4 Aufnahme eines Parameters — sieben Prüfungen

| | Prüfung | fällt durch, wenn |
|---|---|---|
| P1 | **Auftrag** | gehört zur Aufgabe einer anderen Rolle |
| P2 | **Eignung** | nur plausibel — **gemessen > Praxis > Vermutung** |
| P3 | **Nicht-Redundanz** | weitere Übersetzung desselben Fakts |
| P4 | **Informationsgrenze** | die andere Stufe hat ihn schon |
| **P5a** | **Gehört er ins Modell?** | verzerrt, etikettiert oder verdrängt mehr, als er trägt |
| **P5b** | **Korrekt übersetzt?** | Rohwert, fehlender Maßstab, Wertung im Satz |
| P6 | **Unterscheidungskraft** | über Assets **und** Zeit konstant |
| P7 | **Risikoklasse** | gelb/rot ohne gepaarten Vergleich |

**Verfügbarkeit ist kein Aufnahmegrund.** *„Es ist gerechnet und liegt ungenutzt
herum"* beantwortet keine dieser Prüfungen.

**Und Aufnehmen ist ein Tausch, keine Ergänzung.** Ab fünf Indikatoren sinkt die
Trefferquote gegenüber ein bis zwei klaren Regeln; ab zwölf verlangsamt sich die
Entscheidung messbar. Budgets: Rolle A **16**, Rolle BC **14**, Rolle G **8**
Aussagen.

## R-R7 Die Zuordnungsmatrix ist Teil der Regel (neu 2026-08-17)

**Nutzervorgabe:** *„die unterschiedlichen Zuordnungen der Parameter je Asset
und Handelsform bitte sauber dokumentieren — sonst vermutet man Fehler, wo
keine sind."*

**Wo ein Parameter steht, ist begründet — und die Begründung gehört
aufgeschrieben.** Die vollständige Matrix je Rolle, Assetklasse und
Handelsform steht in **Umbauplan Kapitel 66**.

### Die fünf Fragen, in dieser Reihenfolge

| | Frage | Antwort |
|---|---|---|
| 1 | Beschreibt es **den Markt** oder **diesen Wert**? | Markt → **A**, Wert → **BC/G** (P1) |
| 2 | Ist der Wert bei uns **gemessen**? | ja → **A/BC**, nein → **G** (R-R6) |
| 3 | Steht es schon in einer anderen Rolle? | dann **nirgends sonst** (R-R2) |
| 4 | **Ereignis** statt Zustand? | dann **A/BC**, nie G |
| 5 | Hat der Wert den Gegenstand überhaupt? | nein → **kein Satz**, fail-closed |

> ⚠️ **Frage 5 ist der häufigste Grund für scheinbare Fehler.** Ein
> Spot-Käufer zahlt keine Finanzierung, ein Zertifikat hat keinen Gewinn, ein
> Coin kein Umsatzwachstum. Der fehlende Satz ist die richtige Antwort.

**Der Musterfall — Finanzierungsrate über Kreuz:**

| | Rolle BC | Rolle G |
|---|:-:|:-:|
| **Spot** | — | ✓ |
| **Hebel** | ✓ | — |

Bei Spot in G, weil sie dort **gemessen** in 63 % der Urteile zitiert wurde,
obwohl ein Spot-Käufer kein Funding zahlt. Beim Hebel in BC, weil sie dort ein
echter Kostenfaktor **und** der einzige Nicht-Chart-Fakt der entscheidenden
Rolle ist.

> **Bis zum 17.08. stand sie in beiden** — kein Beschluss, sondern ein
> Nebenprodukt: der Plan sprach nur vom Spot-Prompt und schwieg zum Hebel.

---

## R-R6 Ein Fakt, eine Rolle — und welche, entscheidet der Belegstand (neu 2026-08-16)

**Nutzerfrage:** *„warum kann dieser Fakt nicht in A und G sein — welche Regel
spricht dagegen?"*

**Der Grund ist mechanisch, keine Ordnungsvorschrift.** Das Lagebild der Rolle A
geht als `marktlage_beurteilung` in die Eingabe der Rolle BC
(`rollen_lauf.py:799`). Was in A steht, **weiß BC**.

| Fakt steht in | BC weiß ihn | G hat etwas, das BC fehlt |
|---|---|---|
| nur A | ja | nein |
| **nur G** | nein | **ja** |
| A **und** G | ja | **nein** |

> Steht ein Fakt in beiden, ist die zweite Stufe an dieser Stelle keine
> Gegenprüfung mehr, sondern eine zweite Lesung derselben Information — und
> genau das war der Zustand, der **17 × LONG in 2.469 Prüfungen** erzeugt hat.

**Literaturgrundlage:** gleiche Informationsgrenze → die Debatte bildet ein
**Martingal**; LLM-Fehler korrelieren über **60 %**; es hilft ausschließlich
**konstruierte** Informationsasymmetrie.

### Welche Rolle — nach Belegstand, nicht nach Nützlichkeit

**Rolle G ist einseitig gebaut:** sie kann nur einwenden, nie befürworten
(Nutzervorgabe 29.07.). Rolle A wirkt über BC **in beide Richtungen**.

| Belegstand (P2) | Kanal | warum |
|---|---|---|
| **Rang 1** — bei uns gemessen | **A / BC** | darf in beide Richtungen wirken |
| **Rang 2** — Praxis, unbelegt | **G** | setzt nur eine Fahne, die ein Mensch liest |
| **Rang 3** — Vermutung | **gar nicht** | nicht aufnahmefähig |

### Zustand oder Ereignis — wo R-R6 nicht greift (Zusatz 16.08. abends)

Die Tabelle oben ordnet **Zustandsbeschreibungen**. Für **Ereignisse** gilt sie
nicht:

| | beschreibt | Beispiel |
|---|---|---|
| Zustand | wie es steht | „der Anteil steht im 82. Perzentil" |
| **Ereignis** | was geschehen ist | „die Quartalszahlen liegen vor" |

**Ein Zustand kann geprüft werden; ein Ereignis ändert die Fakten, statt eine
zu sein.** Für Ereignisse entscheidet die **Wirkrichtung**: sie brauchen einen
Kanal, der in beide Richtungen wirkt — also **A / BC**, nie G.

> **Angewandt auf Nachrichten:** nach Belegstand (Rang 2) läge die Antwort bei
> G — nach Wirkrichtung bei **BC**. Eine Nachricht ist der *Katalysator*, und
> ein Katalysator, der ausschließlich vetieren kann, ist keiner. Siehe
> Kapitel 63; dort auch, warum die Schiene trotzdem noch nicht bewertbar ist
> (eine Schlagzeile **ist** ein Etikett — R-T12).

**Angewandt am Börsenfluss (16.08.):** Rang 2 → bleibt in **G**. Die Platzierung
gilt bis zur ersten Messung — trägt er, gehört er nach A; unterscheidet er
nichts, fliegt er ganz raus.

> ⚠️ **Die Trennlinie verläuft NICHT zwischen einzeln und marktweit.** Auch
> Terminmarktdaten sind Marktaggregate. Sie verläuft zwischen **Positionierung**
> (G) und **Marktlage** (A). Das Regime fiel nicht wegen seiner Marktweite
> heraus, sondern weil es ein **Etikett** war (R-T12).

---

## R-R5 Textregeln, unverändert gültig

R-T1 Fenster nennen · R-T2 kein Etikett · R-T3 keine Wertung · R-T5 relativ
statt roh · R-T6 kein konstantes Feld · R-T8 Widerspruch prüfbar halten ·
R-T9 was zuerst steht, wiegt schwerer.

> **R-T9 gilt auch für WIEDERHOLUNG.** Eine Zahl, die zweimal im selben Prompt
> steht, wiegt schwerer — dieselbe Mechanik über eine andere Achse. Am 17.08.
> an der 60-Tage-Bewegung gefunden: sie stand in zwei Blöcken, bitgleich
> gerechnet, in **42 von 42** Reihen.


---

# ⚠️ STANDVERMERK 22.08.2026 — RM-10/RM-11 (Hebel) beschreiben die ALTE Kette

**Der Eintrag oben führt Hebel als „AKTIV, automatisch im 15-Min-Takt" mit
„eigenem Risiko-pro-Trade von 1 % (statt 2 % bei Spot)" und „max. 10x".
Für die Rollen-Kette, die seit dem 15.08.2026 alle Gruppen bedient, stimmt
davon Punkt für Punkt Folgendes NICHT:**

| Behauptung | Wirklichkeit |
|---|---|
| eigenes Risiko-pro-Trade 1 % | **derselbe Verlustanteil (6 %) wie Spot** — die Unterscheidung existiert nicht mehr |
| max. 10x aus der Konfiguration | `max_hebel` ist wirkungslos; es gilt die Modulkonstante `GRENZEN["hebel_max"]` |
| AKTIV im 15-Min-Takt | das **Screening** läuft, der **Abnehmer** nicht — `hebel_triggers` wird von der Rollen-Kette nicht gelesen |
| AZ-7 „im Extrem-Krise-Regime komplett aus" | **läuft nicht** — `pre_check_hebel` steht nur in der alten Kette |

**Was weiterhin gilt:** RM-11 (Liquidationsabstand, `max_safe_hebel`) läuft
auch in der neuen Kette.

**Volle Herleitung:** `Umbauplan_Gesamtsystem_12_08.md`, Kapitel 131.


---

# ⚠️ NACHTRAG 22.08.2026 (S6a/S6b) — ein Vokabular, ein Lauf

**Ergänzt den Standvermerk oben.** Zwei weitere Punkte des Hebel-Eintrags
sind überholt:

| | |
|---|---|
| **sieben Hebel-Aktionen** | ✘ **fünf, für beide Instrumente** (S6a). `HEBEL_ERHÖHEN`/`HEBEL_SENKEN` entfallen — sie ließen das Modell den Hebelfaktor setzen, was Abschnitt A verbietet |
| **zwei Läufe je Krypto-Symbol** | ✘ **einer** (S6b). Das Instrument fällt aus `dimensioniere()` an |

**Neu und verbindlich:** `assetklassen.hebel_handelbar(gruppe)` — die
Handelbarkeit ist eine Eigenschaft der **Gruppe**, nicht des Laufs. Bei
Bitpanda nur Krypto.

**Was unverändert gilt:** die Richtung kommt vom Modell (ein Urteil), der
Hebelfaktor nicht (ein Risikoparameter). RM-11 Liquidationsabstand läuft.

**Herleitung:** `Umbauplan_Gesamtsystem_12_08.md`, Kapitel 132–134.

---

# ⚠️ R-R8 Aufnahme eines BEWERTUNGSBEITRAGS — die Wirksamkeitskette (30.08.2026)

**R-R4 regelt die Aufnahme eines Parameters in einen Rollen-Prompt.** Für einen
**Bewertungsbeitrag** — eine Größe, die in `wahrscheinlichkeit.BEITRAEGE`
Punkte trägt und damit die Empfehlung beeinflusst — fehlte das Gegenstück.
Diese Regel schließt die Lücke.

**Anlass:** Nutzerkorrektur vom 30.08.2026, wörtlich: *„du sollst nicht alte
messungen wiederholen sondern diese auf **Wirksamkeit bei praktischer
Anwendung** prüfen — halte dich daran, sonst misst du wieder nur unser
System."*

## Die sechs Bedingungen

| | Bedingung | fällt durch, wenn |
|---|---|---|
| **B1** | **Richtige FORM** | die Rohgröße geprüft wurde, wo die Praxis ein **Verhältnis** oder ein **Niveau** meint (Methodik 2.85) |
| **B2** | **Richtige EBENE** | Querschnitt und Zeitreihe verwechselt; ein Querschnittsvergleich ohne **Kalendertag als Klammer** (2.86) |
| **B3** | ⚠️ **Als REGEL gerechnet** | nur als Merkmal gemessen. **Drei Zahlen sind Pflicht: wie viele Fälle · waren die schlechter · was bleibt netto** (2.87) |
| **B4** | **Häufigkeit ausgewiesen** | eine Wirkungszahl ohne die Angabe, auf welchem Anteil der Fälle sie anfällt |
| **B5** | **Trennschärfe belegt** | keine Positivkontrolle über ein **künstliches Merkmal**; eine Pflanzung ins Ergebnis genügt nicht (2.88) |
| **B6** | **Beide Historienhälften** | der Befund trägt nur in der ersten Hälfte |

## Warum B4 eine eigene Bedingung ist

**Ohne die Häufigkeit dreht sich die Rangfolge:**

| | Einzelwirkung | Häufigkeit | **effektiv je Signal** |
|---|---|---|---|
| Vorfilter H | +4,5 Punkte | **5,0 %** | ≈ 0,23 Punkte |
| Funding-Regel | +0,8 Punkte | **100 %** | **≈ 0,80 Punkte** |

**Der scheinbar kleinere Beitrag wirkt dreieinhalbmal so stark.** H galt zwei
Wochen als *der* tragende Beitrag, weil +4,5 neben +0,8 größer aussieht.

## Warum B3 die schwerste ist

Dieselbe Größe, zwei Zahlen:

```
Funding als MERKMAL  (unterstes gegen oberstes Fuenftel)   +0,1320 R
Funding als REGEL    ("kein Einstieg ab Rangplatz 80 %")   +0,0242 R
```

**Faktor 5,5**, und arithmetisch zwingend: Eine Regel, die 20 % der Fälle
sperrt, kann höchstens diesen Anteil des Merkmalsunterschieds heben — und nur,
wenn die Gesperrten wirklich die schlechteren waren.

⚠️ **Ein Beitrag wird mit der WIRKSAMKEITSzahl kalibriert, nie mit der
Merkmalszahl.** Sonst behauptet das System eine Wirkung, die es nicht hat.

## Stand der Kandidaten nach dieser Regel (30.08.2026)

| Beitrag | B1 | B2 | B3 | B4 | B5 | B6 | Urteil |
|---|---|---|---|---|---|---|---|
| **Funding-Niveau** | ✔ | ✔ | ✔ +0,0244 R | ✔ 20,6 % | ✔ | ✔ | ✔ **aufnahmefähig** |
| Turnover | ✔ | ✔ | ✔ +0,0616 R | ✔ 21,2 % | ✔ | ✔ | ⚠️ **Survivorship offen** (71 % gegen 90 %) |
| MC/TVL | ✔ | ✔ | — | — | — | ✔ | ⚠️ **zu schmal** (12 Symbole/Tag) |
| **Vorfilter H** *(im System)* | ✔ | ✔ | ✖ **nie als Regel gerechnet** | ✔ 5,0 % | ✔ | ⚠️ episodisch | ⚠️ **B3 offen** |
| Amihud · Momentum 12-1 · TVL · Adressen · NVM | ✔ | ✔ | ✔ | ✔ | ✔ | — | ✖ **null, belastbar** |

**Vollständige Prüfliste:** `Test_und_Verifikationsmethodik.md` **2.91**
(zwanzig Stufen). **Befundstand:** `Befundkarte.md` 3.9/3.10.

---

# ⚠️ R-R9 Die Schwelle wird bei JEDER Beitragsänderung neu kalibriert (30.08.2026)

**Nutzervorgabe, wörtlich:** *„deine Anmerkung — mehr Beiträge, andere
Kalibrierung bzw. Quote — muss eigentlich eine feste Regel sein, sonst kippt
das System."*

## Warum das System sonst kippt

Die Potentialschwelle trennt „genug Grund" von „kein Grund". **Jeder neue
tragende Beitrag verschiebt aber alle Potentialwerte nach oben** — bei
gleicher Schwelle kommen dadurch mehr Signale durch, ohne dass sich ihre
Qualität geändert hätte.

**Gerechnet, bei Schwelle 0,010 und den heutigen zwei Beiträgen:**

| zusätzlicher Beitrag | Durchlass |
|---|---:|
| — *(heute)* | **39 %** |
| +0,5 Punkte | 54 % |
| +1,0 Punkte | 77 % |
| +2,0 Punkte | **89 %** |

⚠️⚠️ **Ein Filter, der mit jedem Fortschritt durchlässiger wird, hebt sich
selbst auf.** Nach drei bis vier weiteren Beiträgen ließe er praktisch alles
durch — und das Ziel *„keine Empfehlung ohne Potential"* wäre wieder verloren,
ohne dass jemand etwas falsch gemacht hätte.

## Die Regel

> **Wird ein Beitrag aufgenommen, entfernt oder in seinem Wert geändert, wird
> die Schwelle im selben Schritt neu kalibriert.** Ein Beitragswechsel ohne
> Kalibrierung ist unvollständig — wie eine Waage, der man Gewichte hinzufügt,
> ohne sie zu tarieren.

**Wie kalibriert wird** (Methodik 2.93):

| # | |
|---|---|
| 1 | Schwellen von 0,000 aufwärts durchrechnen |
| 2 | Jede gegen den **quotengleichen Zufall** — nie gegen die Gesamtmenge |
| 3 | **Durchlassquote** neben jede Zahl schreiben |
| 4 | ⚠️ Nicht das Maximum wählen — der Effekt wächst **linear** mit der Sperrquote, es gibt kein Optimum. Die Wahl ist eine Abwägung Signalzahl gegen Qualität |
| 5 | Ergebnis in `config.yaml` → `bewertung: potential_schwelle_r` |

## Die Zielgröße, an der kalibriert wird

**Nicht die Wirkung, sondern die Durchlassquote.** Die Wirkung wächst mit
jedem Beitrag — die Frage ist, wie viele Empfehlungen das System liefern soll.

⚠️ **Diese Zahl ist eine Nutzerentscheidung** und gehört neben die Schwelle
dokumentiert. Ohne sie ist jede Kalibrierung willkürlich.

Verwandt: **R-R8** (Aufnahme eines Bewertungsbeitrags) — R-R9 ist ihr
Pflichtanhang: **B7. Nach der Aufnahme wird kalibriert.**


---

# ⚠️ R-R10 Die Dokumente zum Thema werden GEÖFFNET, nicht gegrept (01.09.2026)

**Anlass, wörtlich vom Nutzer:** *„Dieses Loch müsste dir doch aufgefallen
sein, und wenn nicht, dann begründe das — wir reden schon seit drei Tagen,
wie wir Hebel umsetzen wollen, und dann fehlt das Wichtigste."*

## Die Regel

**Vor jeder Ausarbeitung zu einem Thema:**

1. **Auflisten**, welche Dokumente das Thema führen — nach Trefferdichte,
   nicht nach Erinnerung:
   `for f in Basisinfos/*.md; do echo "$(grep -ci THEMA $f) $f"; done | sort -rn`
2. **Die drei dichtesten öffnen und lesen** — ganz, nicht die Fundstelle.
3. **Erst danach** einen Vorschlag formulieren.

## Warum `grep` dafür nicht genügt

**`grep` findet, was man schon vermutet.** Ein Befunddokument, dessen
Kernsatz man nicht erwartet, findet es nie — man müsste den Satz kennen,
um nach ihm zu suchen.

**Der Fall, der die Regel erzwungen hat:** Drei Tage Arbeit an der
Hebel-Umsetzung. Der tragende Satz stand seit dem **28.08.** in
`Befund_Instrument_nach_S6b_28_08.md`:

> *„…daraus, dass **‚spot' und ‚hebel' dasselbe Signal mit zwei Etiketten
> sind**."*

Das Dokument wurde in diesen drei Tagen **nie geöffnet**. Gesucht wurde
nach `hebel`, `instrument`, `bewertung` — alle drei kommen darin vor, aber
die Fundstellen führten in Abschnitte, die die Frage nicht beantworten.

## ⚠️ Und die zweite Hälfte: Tabellen sind keine Dokumente

Der zweite Satz, der die Lücke bereits benannte, stand in einem Dokument,
das **sehr wohl offen war** — `Anforderungen_Umbau_28_08.md`, Abschnitt 5.2:

> *„Das Instrument fällt weiterhin aus dem Stopabstand an… Der Stop
> bestimmt, ob es ein Hebel-Trade wird. Das ist vertretbar, **wenn die
> Kostenrechnung dem Etikett folgt (L3)**."*

**Gelesen wurde die Übersichtstabelle darunter, nicht der Fließtext
darüber.** Die Tabelle nennt nur *„Kostenrechnung folgt dem Etikett (L3)"*
— die **Bedingung**, an der ein ganzer Kompromiss hängt, steht in Prosa.

**Ein Plan wird nicht an seiner Übersicht gelesen.** Wo eine Tabelle einen
Schritt nennt, ist der Absatz darüber die Begründung — und die Begründung
trägt die Bedingungen.

## Die Verbindung zu den bestehenden Regeln

| Regel | Ebene |
|---|---|
| **F7** / *„`zeige_modulkarte.py` vor jeder Ausarbeitung"* | **Module** — was ist gebaut? |
| **Werkzeugkasten 2.13** | **Messwerkzeuge** — was ist gemessen? |
| **R-R10** *(neu)* | **Dokumente** — was ist entschieden und begründet? |

Die dritte Landkarte hat gefehlt. Alle drei beantworten dieselbe Frage in
verschiedenen Beständen: **existiert das schon, und was steht dazu fest?**

## Was der Verstoß gekostet hat

Vier Tage. Der Kompromiss aus 5.2 stand unter der Bedingung L3; L3 galt
seit dem 28.08. als erledigt, war es aber nur zur Hälfte — dem Hebel-Tier
fehlte die Handelsgebühr auf das Nominal, wodurch ein Hebeltrade in der
Mail **siebenmal billiger** erschien als derselbe Trade in Spot.

⚠️ **Verschärfend:** Die eigene Prüfsuite bestätigte die falsche Antwort,
weil sie auf **einem einzigen Parameterwert** stand (30 Tage Haltedauer).
Siehe dazu `Test_und_Verifikationsmethodik.md` — *eine Aussage, die nur bei
einem Parameterwert hält, ist keine.*

Verwandt: **R-R9** (Neukalibrierung bei Beitragswechsel) ·
`Anforderungen_Umbau_28_08.md` Nachtrag Abschnitt 9 ·
`Befund_Instrument_nach_S6b_28_08.md` Abschnitt 6

## R-R12 ⚠️ Eine Pflichtkontrolle reproduziert im BAND, nicht in der Zahl (02.09.2026)

> ⚠️ **UMNUMMERIERT AM 17.09.2026** (Schritt 59 Phase 0.5). Diese Regel stand
> bis dahin ebenfalls unter **R-R11** – dieselbe Nummer wie die
> Reproduktionspflicht vom 06.09. weiter unten, auf die sich rund 120 Stellen
> in Code, CLAUDE.md und Basisinfos beziehen. Die jüngere Nummer bleibt
> deshalb bei der Reproduktionspflicht, die Band-Regel heißt ab jetzt R-R12.

**Anlass F-171.** Jeder Messlauf beginnt mit einer Pflichtkontrolle —
*„Funding muss +0,0242 R reproduzieren"*, *„Turnover muss +0,0616 R
reproduzieren"*. Am 02.09. gab ein korrekter Lauf **+0,0481 R** statt
+0,0616 R, und nach dem Wortlaut hätte der ganze Befund verworfen werden
müssen.

**Nachgerechnet war beides richtig.** Die beiden Läufe unterschieden sich
um **0,9 %** der Anker (verschiedene Startindizes) — und das bewegte die
Wirkung um **22 %**. Beide Werte liegen im selben Band.

> **Eine Kontrolle gilt als reproduziert, wenn der neue Wert im BAND des
> registrierten liegt.** Gleiche Zahlen sind bei verschiedenen Ankermengen
> nicht zu erwarten und auch nicht zu fordern.

### ⚠️ Und die Umkehrung ist die wichtigere

Wer nur den Punktwert vergleicht, verwirft eine korrekte Messung — oder,
schlimmer, hält eine falsche für bestätigt, weil die Zahl zufällig passt.

**Daraus folgt für das Registrieren:** zu jeder Beitragszahl gehört ihr
**Band**. Bei Turnover fehlte es und ist mit **[+0,0203 .. +0,1111]**
erheblich; die größten Stufen des Systems stehen auf der unsichersten
Zahl. Seit dem 02.09. steht es in `wahrscheinlichkeit.BEITRAEGE`.


---

# ⚠️⚠️⚠️ R-R11 — DIE REPRODUKTIONSPFLICHT (06.09.2026)

**Nutzervorgabe:** *„bevor ein zuvor tragender Wert umgestoßen wird, ist
dies sauber zu begründen — welche Hypothese liegt zugrunde, was wurde warum
gemessen, gilt das nur für den Einzelwert oder fehlt eine weitere
Bewertungsebene damit dieser trägt. **Sonst bleiben wir in der
Umbauschleife.**"*

## Die Regel

> **Ein registrierter Befund darf nur von einer Messung umgestoßen werden,
> die ihn ZUERST REPRODUZIERT.** Wer die Basis ändert und ein anderes
> Ergebnis bekommt, hat nichts widerlegt — er hat etwas anderes gemessen.

## Die vier Pflichtschritte vor jedem Widerruf

| # | | |
|---|---|---|
| **1** | **REPRODUKTION** | auf der Registrierungsbasis: derselbe Horizont, derselbe Zeitraum, dieselbe Form. Kommt die Zahl zurück? |
| **2** | **EINE Größe ändern** | Horizont **oder** Zeitraum **oder** Form — nie zwei gleichzeitig, sonst ist die Ursache nicht zuordenbar |
| **3** | **VERWENDUNGSFORM prüfen** | ist der Wert ein SCHALTER oder ein REGLER? Wird er live als das gemessen, was er ist? |
| **4** | **NÄCHSTE BEWERTUNGSEBENE** | Kombination · Schichtentest · andere Zielgröße. Trägt er nicht allein, kann er in Verbindung tragen |

⚠️ **Erst wenn alle vier durch sind und alle negativ ausfallen, ist ein
Widerruf zulässig.**

## Was ein abweichendes Ergebnis stattdessen bedeutet

    Reproduktion OK, andere Basis weicht ab   -> GELTUNGSBEREICH,
                                                 kein Widerruf
    Reproduktion MISSLINGT                    -> die Registrierung selbst
                                                 pruefen, nicht den Wert
    alle Basen negativ + Ebene 3 und 4 leer   -> Widerruf zulaessig

## ⚠️ Der Anlass — und er war ein Beinahe-Schaden

Schritt 3 (06.09.) maß alle Kandidaten bei **H5 ab 2024**. Registriert
waren sie bei **H20 über die volle Historie**. Daraus wurde gemeldet, beide
registrierten Beiträge seien gefallen und `oi_aenderung` trage auf keinem
Maßstab.

**Nach der Reproduktion blieb davon nichts übrig:**

    funding        +0,0274 gegen registriert +0,0246   reproduziert
    turnover       +0,0635 gegen registriert +0,0616   reproduziert
    oi_aenderung   +0,0142 gegen registriert +0,0145   reproduziert

Und der vermeintliche Epochenverfall war **Datenmangel**: auf einem gleich
langen Fenster aus der früheren Historie fallen dieselben Werte ebenso.

## ⚠️ Zwei Nebenregeln, die daraus folgen

**A — Die Blockzahl ist notwendig, nicht hinreichend.** 63 Blöcke bestehen
die 20er-Schwelle und reichen für einen Effekt von 0,004 R trotzdem nicht.
**Maßgeblich ist die Trennschärfe.**

**B — Ein Kandidat ist in der Form zu messen, in der er VERWENDET wird.**
`oi_aenderung` ist ein Schalter auf H20; als abgestufter Beitrag bei H5
gemessen misst man etwas anderes.

**Verwandt:** R-R9 (Beitragswechsel = Neukalibrierung) · R-R10 (Dokumente
öffnen, nicht greppen) · Methodik 2.119

---

# ⭐⭐⭐ R-R13 — DER HEBEL-NEUBAU HAT EIN EIGENES REGELWERK (28.09.2026)

> ⚠️ **Dieser Abschnitt ist NACH dem Messstandard entstanden** (28.09.2026) —
> der Standkopf oben gilt für den Rest des Manuals, nicht für ihn.

**Seit dem 25.09. wird der Hebel-Arm vollständig neu gebaut** (Nutzer:
*„wir bauen den Hebel-Arm vollständig neu"*). Die RM-10/RM-11-Hebelregeln
dieses Manuals beschreiben die **alte** Kette (Standvermerk 22.08.). Wie
aus einer Messung eine **Hebelregel** wird, steht in:

| | |
|---|---|
| **Regelwerk** | `Basisinfos/Regelwerk_Hebel_Bewertung_27_09.md` — die Anwendungsebene K1–K7 und der **Pflichtablauf** (Fassung 28.09.) |
| **Stand aus Code** | `python hebel_neubau.py` (`REGELWERK`, `BEITRAGSLAGE`) · Wache `pruefe_pakete.py --paket Hebelneubau` |
| **Plan** | `Basisinfos/Plan_Hebel_fuenf_Phasen_27_09.md` |

## Die vom Nutzer entschiedenen Regeln (Wortlaut und Datum)

| Regel | Nutzer | Inhalt |
|---|---|---|
| **K1–K7** | 27.09., je Punkt *„ja, so eintragen“* | Wirkungskurven statt Schalter · Urteil gegen die **Phase** des eigenen Assets · Kontextfläche · Ereignis q5 · Schwelle auf kalibriertem q, 3–5 Stufen · Hebelstufe aus der Liquidationsgefahr · Messbasis Binance |
| **K5 geändert** | 28.09.: *„ja, K5 Schwelle auf den Beitrag"* — und *„vorerst: wenn das auch nicht klappt, müssen wir wieder abstimmen"* | die Schwelle liegt auf dem **Beitrag** (Vorsprung gegen das eigene Normal), nicht auf Normal + Kurven; vorläufig |
| **Beitragssystem** | E-4: *„der HEBEL ist ein Beitragssystem und KEIN Blocksystem“* | ein Beitrag ist schwach, die **Kombination** ist die Anwendung |
| **Grundgesamtheit** | 27./28.09. (N1–N5 *„wie empfohlen“*) | die eingestellten Paare gehören dazu — Messbasis `--menge unverzerrt`; ohne sie ist jede Messung überlebensverzerrt (2.668/2.669) |
| **A4 — bestätigt oder gelaufen** | 28.09.: *„nur bestätigte Bewegung, also positiv, oder die Bewegung ist bereits gelaufen … sonst wird es ein Blocker“* | jeder Einstiegsträger wird je bisherigem Anstieg in eigener ATR ausgewiesen |
| **Randkriterium, vorab** | 28.09.: *„so festlegen und neu rechnen … 1 Meter bleibt 1 Meter auch nach 10 Messungen“* | eine Urteilsregel wird **vor** der Rechnung festgelegt und committet; nachgemessen werden darf beliebig oft, das **Maßband** wird nicht nach dem Ergebnis gewählt |
| **Regeltest** | 28.09.: *„darum muss die Regel dann auch in unseren Tests und Simulationen funktionieren“* | jede Urteilsregel geht vor der Verwendung durch **Zufallsmerkmale** (Soll: fast nie *trägt*) und eine **gepflanzte** Wirkung bekannter Größe; im Betrieb erst nach der **Simulation** (Ebene 3) |
| **Rollen, geprüft** | 29.09.: *JA … DU musst noch prüfen und gegenprüfen* | A Richtung entscheidet **ob**, B Bewegungserwartung **wie weit**, C Risikosperre mit der ATR **wie viel Hebel** — keine Summe, kein Blocker (E-16) |
| **Black Swans** | 29.09.: *so ein Ereignis kann man nicht abfangen … Black-Swan-Events haben keine Möglichkeit der Messung* | nur als Störfaktor mit/ohne ausweisen; kein Modell, keine Schwelle, kein Deckel daran |
| **Fortsetzung als Einstieg** | 29.09.: *Quant hat 400 % gemacht … u. U. ist ein Einstieg möglich, und man nimmt 300 statt 400 mit* | A *während* ist ein eigener Einstiegstyp; die Positionsführung entscheidet (2.656) |
| **Archiv** | 29.09.: *erst wenn wir die Daten nicht mehr aktiv benötigen, frühestens ab M1* | `archiv.py` vorbereitet, Einsatz erst dann |
| **Begriffe** | 29.09.: *präziser werden … mehrere Messungen, um das zu belegen* (P1–P8 *ok*) | Beitrag · Kontext · Gewicht · Sperre, je mit Prüfung (E-20) |
| **Urteil ab 2024** | 29.09.: *der Markt hat sich seit 2021 massiv geändert … Fokus ab 2023 bzw. 2024* | 2022 nur Gegenprobe, Fallzahl nie mit alten Jahren auffüllen (E-21) |
| **Schwelle auf der Summe, Kern zuerst** | 29.09.: *wie können wir das festlegen, ohne die LAGE der ANDEREN Beiträge zu kennen* · *ja, Kern zuerst* | K5 zurückgestellt; der Kern Ende zu Ende als Test (E-23) |
| **Zahlen gemessen, nicht gewählt** | 29.09.: *deine Wahl ist wie immer keine Wahl* | Schwellen und Grenzen per vorab festgelegter Regel, einmal bestätigt (E-24) |
| **Lösungspflicht** | 29.09.: *an der Messung herumschrauben NEIN, aber … mögliche Lösungen JA, MUSS* | fällt ein Schritt: Fehler, Annahmen, Aussage, Lösung (E-25) |
| **Zeitfenster** | 29.09.: *Hebel ist kurz, schnell, hoch — es geht um das ZEITFENSTER* | Chance und Risiko im selben Fenster, das Fenster als Achse (E-26) |
| **Bewertung neutral** | 30.09.: *die neutrale Bewertung beim Einstieg, ohne Wirtschaftlichkeit — die Börse ist kein Thema, erst mit Eröffnen des Trades und der Positionsführung* | Kosten nie in Bewertung oder Beitragsauswahl, nur in Erfolgsmessung (Simulation) und Positionsführung |
| **Optimierungsloop** | 30.09.: *das Optimierungsthema werden wir über mehrere Ebenen ausreizen* | je Ebene Wahl auf 2024, einmalige Bestätigung, später die Monate ab 2026-09 |
| **Bewertung 1 mit Potential (bedingt)** | 30.09.: Ja zu L4 Q1 | E-28: Ereignis + Potential-Summe, **nur wenn der Spiegel hält**. ⛔ Er hielt nicht (2.693), Bewertung 1 bleibt Ereignis + Chance |
| **Kern-Short** | 30.09.: *bitte abgrenzen zur Short-Strategie Krypto* | E-32: Messarm W3, nicht der Betriebs-SHORT, nicht die Absicherung |
| **Lage kurz vorher** (Haltung, kein Auftrag) | 30.09.: *sollte in unseren Lösungsansätzen und Messungen nicht ausgeschlossen werden* | früher verworfene Beiträge sind auf dem Kern neu messbar (R-R11, andere Frage) |

| **Stop von Hand** | 01.10.: *BP bietet keinen Trailing-Stop als Funktion, das muss ich händisch erledigen* | Positionsführung wird **mit Ausführungsverzug** gemessen (A, 2.702) |
| **Kein Filter ohne Qualitätsgewinn** | 01.10.: *zusätzliche Sperre oder Filter sehe ich kritisch, wenn diese nur Einstiege wegnehmen ohne Qualitätsgewinn* | ein Filter besteht nur, wenn die weggenommenen schlechter sind (vorab festgelegt) |
| **Signalbilanz je Asset** | 01.10.: *das müssen wir ohnehin je Anpassung der REGEL0 durchführen* · *für alle Assets in Watchlist, Portfolio bzw. Bestand* | jede REGELn meldet die Signale je Asset vorher/nachher (`messe_signalbilanz_je_asset.py`) |
| **Übergeordnete Kräfte gewichten** | 01.10.: *Institutionen, Krisen, Ölpreis, Zinsen … können wir nur gewichten, das muss ich in den laufenden Trades selbst bewerten* | keine Regel daraus, höchstens Information in der Mail. Datenmangel und gestauchte Phasen fängt das Regelwerk ab |
| **Datenbasis: alles halten** | 01.10.: *wir nehmen alles, was es gibt, vor allem, wenn es im Bestand ist* | E-40: alle Binance-Krypto-Assets stündlich, Zuordnung mit Preisprüfung und Sperren |
| **Bewerten, nicht trainieren** | 01.10.: *Ja wie empfohlen* (Frage 4) | neue Assets nutzen das Modell, verändern es aber nicht; die Lernmenge per Regel (O12) ist eigener Schritt |
| **Nächster Schritt Betrieb** | 02.10.: *Ja, 1. wie von dir empfohlen* | E-41: Schritt 7 Betriebsvorbereitung, zuerst die Voranalyse |
| **Hypothesen nicht starr** | 05.10.: *sollten wir während der Messungen zur Erkenntnis gelangen, dass die Annahmen und Hypothesen geändert werden müssen, dies bitte berücksichtigen* (E-63) | Fassung n+1 mit Begründung aus der **Ursache**; die alte bleibt stehen; Zahl der Blicke ausweisen; auf derselben Menge nur Beschreibung, der Test kommt aus neuen Daten |
| **Spot offen abstimmen** | 05.10.: *das geht nicht in ein paar Zeilen* · Altcoins Monate bis 1–2 Jahre, Akkumulation über mehrere Zyklen mit Teilverkauf (E-66) | G1 zuerst fachlich und technisch bewerten (Voranalyse_Spot §10), erst dann etwas festlegen |
| **Altcoins: Asymmetrie** | 06.10.: *aus den unsicheren Assets jene identifizieren, welche ein ausgewogeneres bzw. möglichst asymmetrisches Chance-Risiko-Verhältnis aufzeigen* (E-71) | Zielgröße rechtes gegen linkes Ende je Asset, nicht Mittel/Median gegen BTC (Voranalyse_Spot §19) |
| **Delegiert** | 06.10.: *du entscheidest jetzt* (E-72) | Spiegelprobe bewegungsgleich; Maßstab Systemfunktion / Hinweis / Newsletter vorab |
| **Erst verstehen, dann bauen** | 06.10.: *ich kann mir noch immer nicht vorstellen, was das System leistet* (E-73) | W1–W7 vorläufig; vor dem Bau ein Beispiel aus echten Daten |
| **Zwei Ebenen** | 06.10.: Quant als Prüfstein; *das Strukturprofil werden wir noch besser gruppieren* (E-74) | Fortbestand (Fakten, Nutzer gewichtet) vor Gelegenheit (gemessener Rang); Klassen nach Marktwert; Smallcaps in der Liste |
| **Datenquellen vor dem Bau** | 07.10.: *ohne Datenquellen und Abdeckungsprüfung bringt das System nichts* (E-75) | Inventar und Abdeckung je Bedarf, Nachweis am NB, vor jedem Bau (Voranalyse_Spot §27) |
| **LLM-Block und -Stufe** | 07.10. (E-76, E-78 bis E-82) | keine Entscheidung über den Block jetzt; Ziel *besser als die Regel*, Minimum *gleich oder etwas darüber*; weitere Information nur statistisch und vorwärts bewertet; Fassung 0.2 rückblickend (N5); der Entscheider bleibt, braucht eigene Information |
| **Reihenfolge Hebel vor Spot-Bau** | 07.10. (E-77) | Hebel A1/A2 zuerst, Spot-Bau O28 nach der Testwoche |
| **Binance-Ankündigung als Fakt** | 07.10. (E-83, E-84) · 28.11.: *„Ja, abschalten“* (E-203) | als Fakt in die Signalmail, kein Auslöser; eingeschaltet 10.10. (E-94), **abgeschaltet 28.11.** — robots.txt sperrt `*/bapi/` (R-R15) |
| **Nur kostenfreie Quellen** | 08.10.: *Kostenpflichtiges gar nicht als Option vorlegen* | Projektregel für alle Daten und Dienste |
| **Quellen nur im Rahmen ihrer Bedingungen** | 28.11.: *„wenn es kritisch sein sollte beenden wir alle Abfragen in der Produktion“* · *„Ja, abschalten“* (E-202, E-203) | vor jedem automatischen Abruf Bedingungen und robots.txt; ROT im Betrieb wird abgeschaltet oder abgelöst — **R-R15** |
| **Spot: Einstieg UND Führung** | 08.10. (E-85): *„ein Newsletter ohne konkrete Handlungen ist nicht das eigentliche Ziel“* | je Asset ein Einstieg und je Bestand eine Führung; Spot misst mit Wahl 2023, Urteil ab 2024 |
| **Spot: zwei Rollen** | 08.10. (E-86, E-87) | L Season-Option / K Ausbruch; Altbestand per Vorschlag; Season-Ampel kalibriert |
| **H15 Warnung bei 15 %** | 09.10. (E-88): *„Ja H15 zuerst, Warnung bei 15 % Abstand“* | Hebelführung echter Positionen im Abgleich-Lauf, Stufen 15/10/5 %; Rangfolge Handlung vor Warnung (E-92, eigene) |
| **Spot-Rollen und Default** | 09.10. (E-89, E-90): *„A3 ja so“* | Kern BTC/ETH/SOL fest, alle anderen automatisch L, kein Pflichteintrag; K erst mit funktionierender Lösung |
| **Jede Mail eine Handlung** | 09.10. (E-91): *„ohne konkrete Ableitung auf eine Handlung … bei 30+ Assets ist das nur Arbeit“* | Mail nur mit Coin, Handlung, Frist, gemessener Begründung; der Rest im App-Tab; Monatsmail nur Option (O35) |
| **Spot und Hebel getrennt, gestakt = Spot** | 09.10. (E-93): *„wir brauchen … eine klare Trennung“* · *„gestaked und wie normale Spot-Positionen zu führen, Ausnahme nur ETH“* | Trennung nach Bitpanda-Wallet-Art, Zuordnung über die Menge; Bestand = frei + gestakt; ETH-Handlungen nennen die Entstake-Dauer |
| **Makro-Umfeld** | 14.10.: *„eine fachlich korrekte und messbare Grundlage“* · *„sinnvoll kombinieren“* · *„JA – finde ich gut“* (E-104) | eine Makro-Grundlage für alle Klassen, Urteil nur Krypto; gemessen **nicht entscheidbar** → Fakt-Anzeige, kein Gewicht |

➤ **Verhältnis zu R-R11:** gilt unverändert — auch im Neubau stößt nur
eine Messung einen Befund um, die ihn zuerst reproduziert (zuletzt 2.672,
2.675).

# ⚠️⚠️⚠️ R-R14 — BEI TRÄGEN REIHEN IST DIE ZEITVERSCHIEBUNG KEINE NULLWELT (14.10.2026)

**Anlass:** Makro-Messung Spot §51.7 (E-104). Die im Plan vorab festgelegte Nullwelt *zirkuläre Verschiebung mit Rand 365 T* fiel im eigenen Selbsttest durch: **9 statt 0,8** Fehlalarme über Bonferroni. Sie hätte *Dollar kurz* als TRÄGT ausgegeben.

## Die Regel

| # | |
|---|---|
| 1 | Ist das **Merkmal träge** (Niveau, Monats- oder Wochenreihe, rollierendes Perzentil) **und** das Ziel überlappend (90 T an Monatsersten), dann ist eine Zeitverschiebung als Nullwelt **zu eng**: Der Abstand ist glatt in der Verschiebung, und der ganze Gipfel zählt als extrem |
| 2 | Die Nullwelt wird dann aus **Surrogaten des Merkmals** gebaut (Phasen-Randomisierung; bei mehreren Kanälen **gemeinsam**, damit Gesamt und Weglassprobe stimmen) |
| 3 | ⚠️ Der Selbsttest läuft **in beide Richtungen**: Surrogat-Merkmal gegen echtes Ziel **und** echtes Merkmal gegen synthetisches Ziel. Der erste allein ist bei Surrogaten zirkulär |
| 4 | Ist auch die Ersatz-Nullwelt zu großzügig, gilt sie nur für **„nicht belegt“**, nie für **„trägt“** |
| 5 | Vor dem Urteil *trägt nicht* steht die **Auflösung** (Pflanzung). Reicht sie nicht für die gemessene Größe, heißt das Urteil *nicht entscheidbar* |

➤ Gilt für jede Messung mit langsamen Umfeldgrößen (Makro, Dominanz, Season-Ampel). Verwandt: Messstandard (Nullpunkt aus Ziehungen), R-R11.

## Nachtrag 26.10.2026 — drei Prüfregeln aus L1-c und L2-a (E-149 bis E-151)

| # | Regel | Woraus |
|---|---|---|
| 1 | **Reproduziert wird auf der GRÖSSE des registrierten Befunds**, nicht auf einer neuen. Wer als Schritt 0 eine andere Kennzahl ansetzt, hat nichts reproduziert. Er hat etwas Neues gemessen und hält den Unterschied fälschlich für einen Widerspruch | L2-a Schritt 0 (E-149/E-151): „an gegen alle“ statt E-126s S1 |
| 2 | **Der Ertrag beginnt NACH dem Zeitpunkt der Information.** Bei Quellen mit gröberem Takt (Wochen gegen Tage) ist der Startpunkt die erste Beobachtung **nach** dem Stichtag, nie die letzte davor | p92b/V3: Der CMC-Ertrag begann bis zu 6 T vor dem Stichtag und drückte das Ergebnis künstlich (Berichtigung E-149) |
| 3 | **Ein historischer Rang braucht die historische Größe.** Die heutige Umlaufmenge auf die Vergangenheit angewandt ist ein Vorgriff. Tokens mit großen Freigaben stehen dann zu hoch (ENA 2024-06: Rang 9 statt 61). Vor jeder Messung mit Marktwert-Klassen den Rang gegen eine zeitrichtige Quelle (CMC-Wochen) prüfen | L1-c-Ursache (E-151): A1-Top-30 ohne den Vorgriff nicht trennbar |

**Betrieb B4 (E-212, 01.12.2026):** die B4-Klasse nimmt für t−1M und t−2M den Umlauf des **Stichtags** — im Betrieb kein Vorgriff (am Stichtag bekannt), aber eine Näherung des Vormonatsrangs, gemessen 0,2 % anderes Fünftel (Voranalyse_Scheideweg §24.15). Für **Messungen** gilt Regel 3 unverändert.

**Umsetzung von Regel 3 (26.10.2026, E-153/E-154):**
- `mk_messung.RANG_QUELLE` hat die Vorgabe `"cmc"`: Marktwert zeitrichtig aus den CMC-Wochen. Rangkorrelation zu CMC 0,997.
- `"eigen"` (alter Rang) gilt **nur zum Nachrechnen** alter Befunde (Umgebung `MK_RANG_QUELLE=eigen`).
- ⚠️ **Altbestand:** Werkzeuge, die den Marktwert selbst aus `MK.umlauf(s, t) × Kurs` bilden (`lage_e3`, `e33_analyse`, `v32_*`, `p88_gegenprobe`), tragen den Vorgriff weiter. Ihre Befunde gelten nur mit Vorbehalt.

**Nachtrag 26.10.2026 (E-160) — Regel 4: Perzentil-Zustände auf Reihen mit Niveauwechsel nur im rollenden Fenster.**
- Ein Zustand „oberes Fünftel des **wachsenden** Fensters“ auf einer Reihe, deren Niveau strukturell fällt (DVOL 89 → 40, BTC-Schwankung halbiert), ist nach einigen Jahren **nie mehr an**. Er misst dann den Anfang der Reihe, nicht die Lage.
- **Vor jeder Messung den Anteil *an* je Jahr ausweisen.** Fällt er gegen null, ist der Zustand im rollenden Fenster zu bilden (oder die Wahl zu begründen).
- Gleiches Muster: Klima q im ETF-Markt (E-69), DVOL D1/D2 (E-160).

# ⚠️⚠️ R-R15 — DATENQUELLEN NUR IM RAHMEN IHRER BEDINGUNGEN (28.11.2026)

**Nutzervorgaben 28.11.2026:** *„wenn es kritisch sein sollte beenden wir alle Abfragen in der Produktion“* · *„Ja, abschalten“*
(E-203) · dazu die Projektregel *nur kostenfreie Quellen* (08.10.). Grundlage: Rechtslage-Dokument
[`Rechtslage_KI_Dienste_YouTube_28_11.docx`](Rechtslage_KI_Dienste_YouTube_28_11.docx) Abschnitt 11,
[`Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md`](Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md) §24.10.

## Die Regel

| # | Regel |
|---|---|
| 1 | **Vor jedem automatischen Abruf** einer fremden Quelle (Job, Sammler, Messwerkzeug, GUI-Automatik): Bedingungen, Lizenz und robots.txt lesen und die Einstufung festhalten. Gelesen werden nur diese Seiten, keine Datenendpunkte; Cookie-Banner nur ablehnen |
| 2 | **Welche Regel gilt:** bei einer **dokumentierten offiziellen API** deren API-Bedingungen (die robots.txt der API-Hosts richtet sich an Suchroboter); bei einer **undokumentierten Webseiten-Schnittstelle** die Webseiten-Bedingungen **und** die robots.txt voll |
| 3 | **ROT im Betrieb** wird abgeschaltet oder durch eine zulässige Quelle abgelöst — nicht „weil es bisher lief“ weiterbetrieben. Bis zur Ablösung steht der Punkt offen im Plan (G22) |
| 4 | **Speichern ist eine eigene Frage.** Viele Bedingungen erlauben den Abruf, aber nicht das Speichern über ein Caching hinaus (CoinGecko § 6.2, Tiingo-Gratisstufe § 1.6(a)). Eine Historie, die aus einer solchen Quelle wächst, ist ein Verstoß, auch wenn jeder einzelne Abruf erlaubt ist |
| 5 | **Ein Schalter gehört zu jedem Abruf** — Datenquellen in `Basisinfos/quellen_schalter.yaml` (je Aufruf gelesen, E-204), REGEL0-Abrufe in `regel0_betrieb.yaml`. Ein Abruf, der sich nur per Codeänderung stoppen lässt, verzögert jede Abschaltung (Yahoo 28.11.: sieben Abrufe, keiner mit Schalter). Der Wert 0 für ein Intervall ist kein Aus |
| 6 | **Folge abschätzen, nicht übertreiben:** die schärfste Folge ist fast überall eine Sperre (IP, Schlüssel, Lizenz); Ausnahme mit Vertragsstrafe: DefiLlama Ziffer 14. Kritisch im Sinne von Haftung oder Strafe war am 28.11. keine Quelle |
| 7 | **Wiedereinschalten** einer abgeschalteten Quelle nur mit neuer Entscheidung; die Suite prüft den Stand (Paket Regel0Betrieb E-202/E-203, Paket Gesamtplan „abgeschaltet → false“) |

## Stand 28.11.2026

| Einstufung | Quellen |
|---|---|
| **ROT im Betrieb** | Yahoo/yfinance — ETF-Stückzahl, Fundamentaldaten, S&P-Historie, Screener-Automatik **abgeschaltet** (E-204), Zinskurve **abgeschaltet** (E-205); offen Kurse (G22 Weg 3) · Binance-Ankündigungen `/bapi/` (**abgeschaltet**, E-203) |
| ROT bis GELB | CoinGecko — Speichern über Caching hinaus (Desktop-Historie und Betrieb; G22 Weg 4) |
| GELB bis ROT | FINRA ohne Konto (**abgeschaltet**, E-204) |
| GELB | Binance REST, Binance Vision im Betrieb, Kraken, Upbit, Bybit/Coinbase/Deribit (nicht prüfbar), FRED ICE-BofA, DefiLlama, blockchain.com, Eastmoney, Farside |
| GRÜN | OKX, Bitpanda (eigener Schlüssel), FRED, EIA, CFTC, EZB, Bank of Japan, SEC (User-Agent-Pflicht), CoinMetrics Community, alternative.me, GDELT, Finnhub, mempool.space |

➤ KI-Dienste und YouTube: dasselbe Dokument, Abschnitte 1–10; Prüfblock stillgelegt (E-202), YouTube-Sammler gesperrt (E-201).
Verwandt: Memory-Regel „robots.txt vor jedem automatischen Abruf“ (nach dem Fehlgriff mit dem YouTube-RSS am 28.11.).

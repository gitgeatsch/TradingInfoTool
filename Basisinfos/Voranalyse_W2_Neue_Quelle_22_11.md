# Voranalyse W-II — neue Informationsquelle über das Asset (22.11.2026)

> Zurück zum laufenden Plan: [`Gesamtplan.md`](Gesamtplan.md) · Grundlage: [`Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md`](Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md)
> §8 · [`Vorabfestlegung_W8_Liquiditaet_je_Tag_21_11.md`](Vorabfestlegung_W8_Liquiditaet_je_Tag_21_11.md) §7 · Nutzer 22.11.: *„Ja, W-II“*

**Stand: Voranalyse, nichts gemessen, nichts geladen, kein Blick gegen den Kurs.** Proben: `Rechenkern_02_10/w2_quellenprobe.py`
→ `.txt` (je eine Abfrage oder Liste), Gegenprobe `w2_quellenprobe_gegen.py` → `.txt` (Ticker-Identität über den Preis).

## 0. Das Ergebnis in sechs Sätzen

1. **Der Engpass** (W-VIII, 22.11.): Für die REGEL0-Einstiege eines Tages liegt im Rückspiel fast nur Kursinformation von Binance vor;
   weder zwölf Zahlen (A2 Teil 2) noch die Liquidität ordnen sie. Gesucht ist **Information über das einzelne Asset, die nicht aus dem
   Binance-Kurs stammt**, für 12/2025 – 10/2026 vorliegt **und** am NB kostenfrei live abrufbar ist.
2. **Der einzige bisher genannte Kandidat entfällt:** CryptoCompare/CoinDesk Data (E-155 b) hat die Gratisstufe am **21.05.2026**
   eingestellt; ohne Abo antworten beide Schnittstellen mit 401. Santiment (Social) liefert gratis nur mit **30 Tagen Verzug** — für den
   Betrieb unbrauchbar. Das freie Nachrichtenarchiv *Free Crypto News* liefert für Dez. 2025 und März 2026 **nichts** (nur die letzten Wochen).
3. **Zwei Quellen sind frei, nie gemessen und decken Menge b:** **(A) Preisabstand anderer Börsen** je Asset (Upbit, Bithumb, Coinbase
   gegen Binance) — **71 %** der Einstiege; **(B) Orderbuch** je Asset (Binance-Archiv `bookDepth`, alle 30 s, ±1–5 %) — **92 %**.
   Beide reichen lückenlos bis heute, auch Sep./Okt., und sind am NB ohne Schlüssel live abrufbar (am NB **noch nicht nachgewiesen**).
4. **Begründung, warum gerade sie trennen könnten** (verlangt in Scheideweg §4.2): REGEL0 kauft eine **Gegenbewegung nach einem
   Rückgang**. (A) zeigt, ob **außerhalb von Binance** noch zu höheren Preisen gekauft wird (Rückgang dort örtlich, eher Gegenbewegung)
   oder ob überall verkauft wird. (B) zeigt, ob **unter** dem Kurs mehr Kaufaufträge stehen als **über** ihm Verkaufsaufträge.
   Beides steckt in keinem Kursmerkmal. ⚠️ Für (B) spricht die Literatur eher dagegen (Tiefe bedingt die 15-min-Umkehr nicht, O30).
5. **Gegengeprüft:** Gleicher Ticker ist fast immer dieselbe Münze — 211 Upbit-, 313 Bithumb- und 39 Coinbase-Werte liegen im Median bei
   1,00 des Binance-Preises (P5–P95 0,98–1,01); auffällig sind 4 Ticker (9 Einstiege, EDGE eine andere Münze). Das Werkzeug prüft das
   je Einstieg selbst.
6. **Empfehlung:** (A) und (B) **gemeinsam** in **einer** Vorabfestlegung als feste Familie mit Holm über zwei, Messung je genau einmal
   wie W-VIII. Damit ist die Suche nach neuer Asset-Information **begrenzt und abschließbar** — der Einwand aus E-155 (Mehrfachtesten)
   wird durch die feste Familie aufgefangen, nicht beseitigt.

## 1. Die Frage

Unter den REGEL0-Einstiegen **eines Tages** (Menge b, 2.435 Einstiege, 551 Symbole, 02.12.2025 – 29.10.2026): ordnet eine Zahl aus
einer **neuen** Quelle, bekannt **vor** der Einstiegsstunde, die Zielgröße `ertrag_s` (wie B5/W-VIII)? Drift-frei (Tagesklammer),
Querschnitt, mit Regel 3 vereinbar.

**Bedarf je Quelle (die Abdeckungsprüfung):**

| Bedarf | warum |
|---|---|
| b1 asset-genau | ein Marktwert kann innerhalb des Tages nicht ordnen |
| b2 nicht aus dem Binance-Kurs | sonst wiederholt es A2/L2/W-VIII |
| b3 Historie 12/2025 – 10/2026 mit Zeitstempel | Messung auf Menge b ohne Vorgriff |
| b4 Abdeckung ≥ ~50 % der Einstiege, ≥ 2 je Tag | Auflösung wie W-VIII |
| b5 kostenfrei, live am NB ohne Verzug | sonst kein Betrieb (Projektregel *nur kostenfrei*) |
| b6 Begründung, warum es trennen sollte | Scheideweg §4.2 |

## 2. Inventar — was frei ist, was gemessen ist, was entfällt

Grundlage: die bestehenden Inventare (Spot §27.2/§45, Schritt7 §23.22/§23.26 O30, E-155, Voranalyse W-VIII §2/§3) — kein neues Schema.
Neu geprüft am 22.11. sind nur die Zeilen mit ✱.

| Quelle | b1 | b2 | b3 | b4 | b5 | Stand |
|---|---|---|---|---|---|---|
| Kurs, Umsatz, Liquidität (Binance) | ✔ | ✘ | ✔ | ✔ | ✔ | gemessen: A2, L2, W-VIII — trägt nicht |
| Terminmarkt (Funding, OI, Prämie, Käuferanteil, Long/Short, Taker) | ✔ | ◐ | ✔ ✱ Archiv `metrics` bis heute | ✔ | ◐ | gemessen: A2 — trägt nicht (Archiv schlösse nur die Sep./Okt.-Lücke, **keine neue Information**) |
| Ereignisse Binance/Upbit, Delisting | ✔ | ✔ | ✔ | dünn | ✔ | gemessen: 0/3, „stützend“ an Holm gefallen |
| Wale, On-Chain, TVL, Gebühren | ◐ | ✔ | ✘ endet 08/2026 | 9–18 % | ✘ kein NB-Job | gemessen (G16, Spot §45/§46) — trägt nicht |
| Nachrichten (eigenes RSS-Archiv) | ✔ | ✔ | ◐ | 12 % | ✔ | im finalen LLM gemessen — trägt nicht |
| ✱ **CryptoCompare / CoinDesk Data** (E-155 b) | ✔ | ✔ | – | – | ✘ | **entfällt**: Gratisstufe seit 21.05.2026 eingestellt, 401 ohne Abo |
| ✱ **Free Crypto News** (cryptocurrency.cv) | ✔ | ✔ | ✘ Dez. 2025 / März 2026: 0 Meldungen | – | ◐ | **entfällt** fürs Rückspiel; der Datumsfilter `date` wird ignoriert, Inhalte nur der letzten Wochen |
| ✱ **Santiment** (Social, Entwickler) | ✔ | ✔ | ◐ | ? | ✘ 30 T Verzug, 1.000 Abrufe/Monat | **entfällt** für den Betrieb |
| Token-Freigaben, Börsenbestände, Liquidationshistorie, X/Reddit, Google Trends | | | | | ✘ | kostenpflichtig oder keine Schnittstelle (E-155) |
| Liquidationen (Binance-Stream), Upbit-Warnmerkmale | ✔ | ✔ | ✘ nur vorwärts | ✔ | ✔ | nur **Vorwärtsprotokoll** — Messung erst nach Monaten |
| ✱ **(A) Preisabstand anderer Börsen** | ✔ | ✔ | ✔ | **71 %** | ✔ | **nie gemessen** (Kimchi-Prämie nur als Markt-Größe für S5/S6 vorgemerkt) |
| ✱ **(B) Orderbuch-Schieflage und -Tiefe** | ✔ | ✔ | ✔ | **92 %** | ✔ | **nie gemessen** (O30 K2, P7 nie gelaufen) |

## 3. Die zwei Kandidaten im Einzelnen (Proben 22.11.)

### 3.1 (A) Preisabstand anderer Börsen

| | |
|---|---|
| Größe (Entwurf) | Abstand des Stundenschlusses an Upbit/Bithumb (KRW, über KRW-USDT umgerechnet) und Coinbase (USD) zum Binance-Schluss derselben Stunde, in der Stunde **vor** dem Einstieg; je Einstieg der Mittelwert der vorhandenen Börsen |
| Abdeckung Menge b | Upbit 211 Symbole (1.219 Einstiege) · Bithumb 315 (1.604) · Coinbase 239 (1.351) · **zusammen 1.720 Einstiege (70,6 %)**, 292 Tage mit ≥ 2 |
| Historie | Stundenkerzen frei ohne Schlüssel: Upbit, Bithumb (KRW-ARB vor 02.12.2025 ✔), Coinbase (ARB-USD 01.12.2025 ✔) |
| Ladung (nur nach Ja) | ≈ 1 Abfrage je Einstieg und Börse, ≈ 4.200 kleine Abfragen, wenige MB; Upbit 10/s → unter einer Stunde |
| Betrieb | dieselben Schnittstellen live, ohne Schlüssel; am NB nicht nachgewiesen |
| Ticker-Identität | Gegenprobe ✔ (§0 Satz 5); im Werkzeug: Einstieg fällt heraus, wenn das Verhältnis außerhalb 0,8–1,25 liegt |
| ⚠️ Risiken | (1) **Streuung klein:** heute P5–P95 ≈ ±1 % — die Größe ist schmal, das Rauschen aus nicht zeitgleichen Schlusskursen kann sie überdecken. (2) **Zeitzone:** Bithumb deutet `to` offenbar in KST (Probe lieferte 14:00 UTC statt 23:00) — Vorgriffsgefahr, das Werkzeug prüft jeden Zeitstempel. (3) Wechselkurs über USDT statt amtlich — gewollt, es ist der Preis, zu dem dort gehandelt wird |
| Erwartung | niedrig bis mittel; keine mir bekannte Studie auf Asset-Ebene für 24 h — **ehrlich: eine Begründung, kein Beleg** |

### 3.2 (B) Orderbuch-Schieflage und -Tiefe

| | |
|---|---|
| Größe (Entwurf) | Schieflage = (Kaufseite − Verkaufsseite) / Summe bei ±1 % und ±2 %, gemittelt über die Stunde **vor** dem Einstieg; Auskunft: Tiefe gegen Umsatz |
| Abdeckung Menge b | Binance-USDT-Perpetuals: 478 Symbole, **2.241 Einstiege (92,0 %)**, 311 Tage mit ≥ 2; je Monat 87–95 % (auch Sep./Okt.) |
| Historie | Archiv `futures/um/daily/bookDepth` frei: 2023-06 bis 20.11.2026 ✔, auch kleine Werte (BEAMX) |
| Ladung (nur nach Ja) | 2.241 Symbol-Tage × ≈ 0,5 MB ≈ **1,1 GB**, mit Vortag bei frühen Einstiegsstunden bis ≈ 2 GB; nur gepackte Tagesdateien, Auswertung lokal |
| Betrieb | `/fapi/v1/depth` live, ohne Schlüssel; am NB nicht nachgewiesen |
| ⚠️ Risiken | (1) Literatur (O30, arXiv 2608.21888): verbrauchte Tiefe bedingt die 15-min-Umkehr **nicht**; 24 h offen. (2) Tiefe hängt an der Liquidität, die gerade **nicht** trug — neu ist nur die **Schieflage**, darum ist sie die Hauptgröße. (3) Terminmarkt-Buch, auch für Spot-Einstiege (dasselbe Asset) |
| Erwartung | niedrig bis mittel |

## 4. Messanlage (Übernahme aus W-VIII, nichts Neues erfunden)

- Statistik S wie W-VIII (Rang im Tag, `ertrag_s` minus Tagesmittel, einseitig in der vorab festgelegten Richtung; Richtung je Kandidat
  aus der Begründung: (A) **Prämie anderswo → besser**, (B) **mehr Kaufseite → besser**).
- Nullwelt Platzhalter (Asset-Niveau vertauscht) und Vertauschung im Tag als Auskunft; Selbsttest 1.000 Ziehungen **vor** dem Blick,
  zweiter Rechenweg, Sperrdatei je Messung.
- **Holm über zwei:** der bessere p muss ≤ 0,025, der zweite ≤ 0,05 sein. Auflösung grob wie W-VIII (98 % ab 0,2 σ ≈ 0,85 %), durch
  Holm und kleinere Menge etwas schlechter — der Selbsttest weist sie aus, bevor gemessen wird.
- Zielgröße, Menge, Ausschlüsse (Ticker-Identität, Zeitstempel) stehen in der Vorabfestlegung **vor** jeder Ladung.

## 5. Zur Entscheidung (eine Frage)

| | Möglichkeit | Auswirkung |
|---|---|---|
| **1** | **(A) und (B) gemeinsam: eine Vorabfestlegung, feste Familie, Holm über zwei** (Empfehlung) | Ein Durchgang beantwortet W-II für alle freien, rückwirkend messbaren Quellen. Danach gibt es keinen weiteren freien Kandidaten mehr — trägt nichts, ist W-II **beantwortet**, ohne „noch eine Quelle“. Kosten: zwei Ladungen nach Ja (≈ 4.200 kleine Abfragen + ≈ 1–2 GB), etwa zwei Tage Arbeit bis zur Messung |
| 2 | nur (A) Preisabstand | billigste Ladung, die neueste Familie; (B) bliebe offen — misst man es später, ist es ein zweiter Test **nach** einem gesehenen Ergebnis (genau das Muster aus E-155) |
| 3 | nur (B) Orderbuch | höchste Abdeckung (92 %), aber die Literatur spricht eher dagegen, und die Tiefe ist der Liquidität verwandt |
| 4 | W-II ohne Messung als **beantwortet** vermerken | keine Ladung; Begründung wäre „Erwartung niedrig“. Dagegen: beide Quellen erfüllen b1–b6, und die Scheideweg-Bedingung (konkrete Quelle + Begründung) ist erfüllt — ein Nein ohne Messung wäre eine Bewertung, kein Fakt |

**Empfehlung: 1.** Sie hält die Suche begrenzt (zwei Kandidaten, vorab genannt), nutzt die W-VIII-Anlage unverändert und endet in
jedem Fall mit einer klaren Antwort für den Scheideweg.

**Was nach einem Ja folgt:** Vorabfestlegung schreiben (ohne Blick), dir vorlegen; erst danach die Ladungen (je ein eigenes Ja, mit
Umfang und Quelle), Selbsttest, Gegenweg, dann die Messfreigabe. Am NB ändert sich nichts — Betrieb erst nach der ganzen Kette; ein
NB-Nachweis der Erreichbarkeit käme erst, falls etwas trägt.

## 6. Gegenprüfung dieser Voranalyse

| Prüfpunkt | Weg | Ergebnis |
|---|---|---|
| Abdeckung (A) | Abgleich der Markt-Listen gegen Menge b, dann **zweiter Weg** über den aktuellen Preis je Ticker (Sammelabfragen) | 211/313/39 Werte verglichen, Median 1,001 / 0,994 / 0,999; Ausreißer AI, BLUR, KAVA (Prämie ≈ +28–30 %, bei Bithumb KAVA ×2,1) und EDGE (×0,29, andere Münze) — 9 Einstiege |
| Historie (A) | je eine Kerzenabfrage vor dem 02.12.2025 an allen drei Börsen | ✔ |
| Historie und Größe (B) | HEAD auf vier Symbol-Tage (2023-06 bis 2026-11, ARB, BEAMX, BTC) | ✔ alle 200, 0,33–0,53 MB |
| CryptoCompare entfällt | Herstellerseite CoinDesk Data (Mitteilung vom 17.04.2026) und zwei unabhängige Berichte | übereinstimmend: frei bis 21.05.2026, danach 401 |
| Free Crypto News | drei Abfragen mit Datums- und Tickerfilter | Datumsfilter ohne Wirkung; Zeitraum Dez. 2025 / März 2026 leer |
| Santiment | offizielle Plan- und Einschränkungsseiten | 30 T Verzug im Gratisplan; Fenster 1 oder 2 Jahre widersprüchlich angegeben — für den Betrieb unerheblich |
| Was nicht geprüft ist | — | Erreichbarkeit am NB; die zeitliche Gleichheit der Stundenkerzen zwischen den Börsen (macht das Werkzeug) |

Quellen: [CoinDesk Data — Änderung der Gratisstufe](https://data.coindesk.com/blogs/changes-to-coindesk-data-indices-api-free-tier-access) ·
[CoinGecko: CoinDesk-API-Alternativen](https://www.coingecko.com/learn/coindesk-api-alternatives) ·
[Santiment API-Pläne](https://academy.santiment.net/products-and-plans/sanapi-plans) ·
[Santiment Einschränkungen](https://academy.santiment.net/sanapi/historical-and-realtime-data-restrictions/) ·
[Binance Public Data](https://data.binance.vision/) · Upbit/Bithumb/Coinbase öffentliche Schnittstellen (Proben in `w2_quellenprobe.txt`)

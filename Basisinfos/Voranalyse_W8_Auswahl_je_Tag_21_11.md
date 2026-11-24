# Voranalyse W-VIII — Auswahl je Tag mit Asset-Information (21.11.2026)

> Zurück zum laufenden Plan: [`Gesamtplan.md`](Gesamtplan.md) · Grundlage: [`Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md`](Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md)
> §6 · E-183 (*„Weiter mit W-VIII“*) · Nutzer 21.11.: *„Ja, W-VIII“*

**Stand: Voranalyse, nichts gemessen, kein Blick gegen den Kurs.** Werkzeug `Rechenkern_02_10/w8_voranalyse_abdeckung.py` → `.txt`
(nur lesend, zwei Rechenwege, alle Zahlen gleich). Die Liste der früheren Messungen (§3) hat ein Prüfer ohne Beteiligung am Entwurf
zusammengetragen; A2 Teil 2, L2 Teil B und 2.704 sind an der Quelle nachgeprüft.

## 0. Das Ergebnis in fünf Sätzen

1. Im Rückspiel (Menge b, 2.435 REGEL0-Einstiege, 02.12.2025 – 29.10.2026) gibt es **für jeden** Einstieg nur **Kursinformation**
   (2.435 von 2.435). Alles andere je Asset deckt 9–57 % der Einstiege und endet am Desktop im Aug./Sep. 2026; Sep./Okt.
   (424 Einstiege, 17 %) sind fast leer.
2. **88 %** der Einstiege hatten keine Meldung zum Asset (7 T); sie sahen über das Asset nur drei Kurs-Fakten (Kurs-Lage,
   REGEL0-Lage, Hebel-Abstand). Das schärft P-U2: das finale LLM *nutzte* Asset-Information kaum — es **bekam** auch kaum welche.
3. Die deterministische Form **b) ist im Kern schon gemessen:** A2 Teil 2 (07.10.) prüfte zwölf Zahlen je Asset **innerhalb des
   Tages** auf den REGEL0-Einstiegen 2024–2026 — Funding, OI, Prämie, Käuferanteil, Long/Short u. a. — **keine trägt**; dazu H-1,
   Wale Stufe 2 (tagesbereinigt), Auswahl-Fünftel (Tagesklammer), Schwankungs-Fünftel, ATR-Gewicht: trägt nicht.
4. Form **a) (LLM reiht)** wäre billig (1 Aufruf je Tag, 322 Aufrufe, unter einem Kontingenttag), hätte aber für 88 % der Einstiege
   nur Zahlen, deren Ordnung innerhalb des Tages schon gemessen nicht trägt — ein LLM, das Zahlen reiht, ist eine verrauschte Form b.
5. Offen sind **eine** Zahlen-Spur (Liquidität, 2.704: 2024 „geringe Liquidität besser“, 4/4 mit Spiegel; als Gewicht offen, auf
   2025–26 nach den Unterlagen nie gemessen) und ein Hinweis (Ereignis „stützend“, M1 B, an Holm gefallen). **Korrektur zu §6 der
   Scheideweg-Voranalyse:** für den Rückspielzeitraum ab Dez. 2025 ist gemini-3.5-flash-lite **sauber** (Horizont Okt./Nov. 2025);
   die Nennung „nur gpt-oss-120b, ministral-8b“ hat die Kontaminationsregel pauschal übertragen.

## 1. Die Frage (aus Scheideweg §6)

Unter den REGEL0-Einstiegen **eines Tages** wird gereiht, nur nach Information über das Asset (keine S1–S8, kein Markt): **a)** ein LLM
reiht die Einstiege des Tages gegeneinander, **b)** deterministisch aus registrierten Asset-Beiträgen. Drift-frei (Tagesklammer), mit
Regel 3 vereinbar (Querschnitt). Platz ist da: innerhalb des Tages 0,93 σ, perfekte Auswahl −1,30 σ (P-U6).

## 2. Welche Asset-Information liegt im Rückspiel vor? (Menge b, 2.435 Einstiege, Wert bis zum Informationszeitpunkt)

| Quelle | Einstiege mit Wert | Ende am Desktop | Bemerkung |
|---|---|---|---|
| **Kurse** (G7-Kopie, beide Dateien) | **2.435 (100 %)** | 02.11.2026 | daraus: Kurs-Lage (236 mit „zu kurzer Reihe“ < 200 T), Fall, Schwankung/ATR, Volumen, Liquidität, Alter der Reihe |
| Umlaufmenge CoinGecko | 1.388 (57,0 %) | 22.09. | Zeitpunkt des Wissens unklar, rückwirkend korrigiert (E-175) |
| Funding | 1.372 (56,3 %) | 31.08. | Sep. 2 %, Okt. 0 % |
| Markpreis (Futures-Prämie) | 1.106 (45,4 %) | 31.08. | |
| turnover (Umsatz je Umlauf) | 953 (39,1 %) | 12.09. | Reihe beginnt erst 13.09.2025 |
| OI stündlich | 906 (37,2 %) | 02.09. | |
| Käuferanteil / Prämie (Richtung) | je 803 (33,0 %) | 31.08. | 116 Symbole |
| Long/Short-Konten (Tag) | 440 (18,1 %) | 31.08. | |
| TVL | 433 (17,8 %) | 30.08. | |
| Aktive Adressen (onchain) | 230 (9,4 %) | 29.08. | 66 Symbole |
| **Meldungen zum Asset** (Block 3, ≤ 7 T) | **290 von 2.379 (12,2 %)** | – | je Monat 6–16 %; Juni/Juli 9 / 6 % (Archiv bricht ein, Stufe-3-Voranalyse S3-6) |
| Wal-Zustand | – | 08/2026 | 168 von 551 Assets, kein Live-Job (E-175, nicht neu gezählt) |

⚠️ **Live gilt dasselbe (Ü8):** am NB gibt es für Funding, OI, Käuferanteil, Prämie, Konten, TVL, Adressen **keinen Schreiber**
(CLAUDE.md, Messbasis-Tabelle). Was über die Kurse hinausgeht, bräuchte einen neuen NB-Job **und** schließt im Rückspiel die Lücke
Sep./Okt. nicht von selbst. Nachladbar wären Funding und Kerzen (Käuferanteil, Prämie); die OI-Historie gibt Binance nach meinem
Kenntnisstand nur rund 30 Tage rückwirkend (nicht neu geprüft) — Sep. wäre verloren. Ein Nachladen ist ein Download und nur auf
ausdrückliches Ja.

## 3. Was auf REGEL0-Einstiegen schon gemessen ist

| Merkmal je Asset | Menge | Zielgröße | Ergebnis | Fundstelle |
|---|---|---|---|---|
| **A2 Teil 2**: zwölf Zahlen — Markpreis-Prämie, Kapitulation, Docht, Fall 6 h/24 h, BTC 24 h/7 T, OI 24 h, Konten Long/Short, Taker, Funding Vortag, Käuferanteil 6 h | kern48jbz, 4 Mengen, Wahl 2024, Bestätigung 2025-01 – 2026-08, **Nullwelt Vertauschung im Tag** | Chance (+5 % vor −5 % in 24 h), Spiegel | **keine trägt** (3 gewählt, 0 bestätigt); nicht blind: 2–3 Pp Chance wären erkannt worden | `Voranalyse_Schritt7_Betrieb_02_10.md` §23.18 ✔ nachgeprüft |
| **L2 Teil B**: volumenschub, vola_kausal, oi_aenderung, oi_je_umsatz, bandenge, ema_abstand_atr, taker, top_konten, funding_eigen/markt, konten | Kern-Einstiege | Chance, Potential, Risiko (ATR) | ema_abstand_atr, volumenschub heben das **Potential**, nicht die Chance (L4: Spiegel fällt 4/4 — Bewegung, keine Richtung); oi_aenderung im Band | `Voranalyse_L2_Kern_anheben_30_09.md` ✔ nachgeprüft · Befund 2.692 |
| **Liquidität** (USD-Volumen 24 h) | Kern-Einstiege, **nur 2024** | Chance, Spot | **Hinweis**: geringe Liquidität besser (4/4, Spiegel ✔, überwiegend ATR-frei); als Mindestfilter nicht bestanden; **als Gewicht offen** | Befund 2.704 ✔ nachgeprüft · `Regelwerk_Hebel_Bewertung_27_09.md` |
| Binance-Delisting/Monitoring | kern48jbz | 24 h, Chance | trägt nicht (2/4) | Schritt7 Betrieb §23 (07.10.) |
| Ereignisgruppen je Asset (Binance/Upbit) | kern48jbz, gepoolt | Vorsprung gegen die Drift je Tag | 0/3; „stützend“ p 0,028, an Holm gefallen → Hinweis | `Voranalyse_G18_M1_Regelkatalog_07_11.md` |
| Wal-Spotfluss (Fünftel je Asset) | 4 Mengen, ungesehene Symbole, tagesbereinigt | 24 h | trägt nicht bis 0,50 Pp | `Messplan_Wale_29_10.md` |
| Auswahl-Fünftel (B4/Watchlist) × Einstieg | Referenz, Lauf A, Tagesklammer | 24 h | trägt nicht bis 0,50 Pp | `Voranalyse_Vorsprungs_Atlas_25_10.md` |
| Schwankungs-Fünftel · ATR-Gewicht V-1 | 4 Mengen · Größen je Tag vertauscht | Rohvorteil · Rückgang | uneinheitlich · nicht trennbar | `Voranalyse_REGEL0_Kosten_23_10.md`, `Voranalyse_REGEL0_Reife_Vola_26_10.md` |
| H-1: eigener 50-T-Trend, Extrem, Stärke gegen BTC 30 T | kern48jbz, Tagesklammer | Haltedauer | trägt nicht; Extrem 24 h schwächer als die übrigen desselben Tages (Hinweis) | `Messplan_H1_Lagegerechte_Handlung_28_10.md` |
| LLM über Asset-Zahlen (N5) | 249 N4-Anker | 24 h | verkehrt | Schritt7 Betrieb (15.10.) |
| finales LLM (G7 Stufe 3) | Menge a / b | `ertrag_s` 24 h | trägt nicht (p 0,48 / 0,36) | Stufe-3-Voranalyse §10 |

**Registrierte „trägt“-Beiträge** (REGISTER_Kandidaten, gemessen auf allgemeinen Ankern H5/H20, nicht auf REGEL0-Einstiegen):
`funding` und `oi_aenderung` sind auf den Einstiegen in anderer Form geprüft (A2, L2) und trugen dort nicht; `turnover` wurde auf
Einstiegen **nie** gemessen — auf der Referenzmenge 2024–26 fehlt die Reihe (beginnt 13.09.2025), auf Menge b deckt sie 39 %.

⚠️ Die Kern-Befunde stammen aus der Kern-Fassung (Ruhe 24/48 h, Sep./Okt.), nicht aus REGEL0 0.1 in heutiger Form, und die Zielgröße
war meist die **Chance**, nicht `ertrag_s`. Die Frage „ordnet eine Zahl je Asset die Einstiege desselben Tages?“ ist damit gestellt,
aber nicht in jeder Einzelheit wie W-VIII.

## 4. Modell, Kontingent, Laufzeit, Auflösung

| | Form a (LLM reiht) | Form b (deterministisch) |
|---|---|---|
| Modell | gemini-3.5-flash-lite, **sauber** ab 12/2025 (Horizont Okt./Nov. 2025, Memory Kontamination), dasselbe wie Stufe 3; gpt-oss-120b (Groq, 200.000 Token/Tag) als zweite Stimme möglich | – |
| Aufrufe | 1 je Tag: **322** (b) bzw. 204 (a); höchstens 29 Einstiege an einem Tag, P90 13. Mit 5 Stimmen (U4) ≈ 1.600 | – |
| Kontingent | flash-lite Schlüssel 2: eigener Topf ≈ 500/Tag → 1 Stimme < 1 Tag, 5 Stimmen ≈ 3–4 Tage | keins |
| Ablauf | Selbsttest der Auswahl-Nullwelt (Vertauschung im Tag), Vorprüfung nach E-174, dann genau einmal | Selbsttest, zweiter Weg, genau einmal; Stunden |
| Auflösung | wie B5 auf b: sicher ab ≈ 0,94 % je Handel (0,2 σ, 15 % der perfekten Auswahl); um 0,5 % bleibt offen (P-U1) | gleich |

## 5. Was daraus folgt — zur Entscheidung (eine Frage)

| | Möglichkeit | Auswirkung |
|---|---|---|
| **1** | **W-VIII als „im Kern beantwortet“ vermerken** (Empfehlung) | Kein Lauf, kein Kontingent. Form b ist mit A2/H-1/Wale/Atlas gemessen; Form a hätte ohne neue Information nur verrauschte Zahlen. Der Engpass „Information über das Asset“ wird bei **W-II** (neue Quelle) festgehalten. Die Liquiditäts-Spur bleibt als offener Hinweis vermerkt. Weiter mit dem nächsten W-Weg |
| 2 | Vorher die **Liquidität** als letzte Zahlen-Spur messen: Vorabfestlegung, Richtung aus 2024 („geringer besser“), **innerhalb des Tages** auf den 2025–26-Einstiegen, die dafür nie angesehen wurden | ≈ ½–1 Tag mit Selbsttest und zweitem Weg, ohne LLM, Kurse decken 100 %. Erwartung niedrig (zwölf Zahlen trugen nicht; Liquidität hängt mit der ATR zusammen, ρ +0,44 bis +0,57), aber es wäre die einzige echte Bestätigungsprobe eines registrierten Hinweises |
| 3 | Form a trotzdem als LLM-Rückspiel | 322 Aufrufe + Vorprüfung, etwa 1–2 Tage mit Bau. Misst für 88 % der Einstiege ein LLM über drei Kurs-Fakten; ein „trägt nicht“ wäre erwartbar und wenig lehrreich |

**Nicht Teil dieser Entscheidung:** neue Asset-Information beschaffen (Nachladen Sep./Okt., neuer NB-Job, neue Quelle) — das gehört
zu W-II und braucht eine eigene Voranalyse mit Abdeckung je Bedarf.

## 6. Entscheidung und Ergebnis

- **E-184** (Nutzer 21.11.: *„2 Liquidität messen“*): Option 2 —
  [`Vorabfestlegung_W8_Liquiditaet_je_Tag_21_11.md`](Vorabfestlegung_W8_Liquiditaet_je_Tag_21_11.md).
- **Ergebnis 22.11. (genau einmal): TRÄGT NICHT** — S −0,030 σ gegen P95 +0,091 (p 0,70), zweiter Weg gleich; ein Unterschied von
  der Größe 2024 (0,5–1 %) ist ausgeschlossen. ➤ W-VIII **im Kern beantwortet**; Engpass „Information über das Asset“ → W-II.

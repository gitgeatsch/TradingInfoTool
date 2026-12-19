# Leistungsliste — was das System je Strategie und Handlungsphase leisten soll

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Stand 19.12.2026** · angelegt nach **Vorgabe V16** (Voranalyse Scheideweg §27.30, „30 c → Vorgabe V16“); N taxativ abgeschlossen mit E-277.

- **Inhalt:** je Zeile und Spalte die fünf Angaben aus E-223. Der Prüfmaßstab steht **nur als Verweis** (E-Nummer; Register-Schlüssel ab P3).
- **Eine Quelle:** Begründungen stehen nur in [`Entscheidungen_Hebelneubau.md`](Entscheidungen_Hebelneubau.md) (E-220–E-323) und in den Voranalysen §27.6–§27.31, M und F. Hier stehen Ergebnis und Beleg.
- **Führung:** von Hand bis P3; dann aus `bestand.py` erzeugt (`REGISTER_Leistungsliste.md`, Suite-Prüfung), ab dann nie von Hand (V16). Bis P3 prüft die Suite nur den Rückverweis, nicht den Inhalt.
- **Geltung:** N ist **taxativ abgeschlossen** außer den Vermerken „hängt an F“ (E-263, E-277; Liste in §7). Es gelten die Vorgaben V1–V18 und V20–V28 aus §27.30/§27.31 (zum Widerspruch gestellt, nicht widersprochen; V19 entfällt, E-273) sowie V29–V40 aus E-277.
- *Lesart* zeigt, was gefolgert und nicht vom Nutzer entschieden ist; die in V40 aufgezählten Lesarten gelten als Vorgaben (widersprechbar).

---

## Kurzübersicht — Ziel-Stufe / Heute-Stufe

- **Hebel Long** — Ziel: Signal in allen vier Spalten (E-247) · Heute: nach Messnorm trägt nichts; REGEL0-Stufe offen → R; H15 Information.
- **Hebel Short** — Ziel: Signal in allen vier Spalten (E-251) · Heute: nichts trägt; nicht ausführbar (E-250).
- **Spot Kern** — Ziel: „Signal (Ereignis)“ für die fünf Hinweis-Gruppen (E-244) · Heute: Bewertung, Hinweis mit Vorbehalt.
- **Spot Alt** — Ziel: Signal in allen vier Spalten (V3) · Heute: Spot-B1/-B3/-B4 „Signal (Altbefund)“ (E-267); Season-Ampel Bewertung.
- **Multiasset** — Ziel: Signal in allen vier Spalten (E-320) · Heute: Information; Zweck Ertrag, nur steuereinfache Werte (E-321); Umsetzung erst, wenn Krypto trägt.
- **Quer** — Ereignis (Auslösertyp) · Risiko (S-5 nur durch gemessene Regel, Z-3 Alarm) · Phasenbild und Dashboard (Information, Muss).

---

## 0. Raster und Legende

**Zeilen** (E-221, E-222): Hebel Long · Hebel Short · Spot Kern · Spot Alt · Multiasset (§5, E-320). **Quer**, keine eigene Zeile: Ereignis · Risiko (E-221); Phasenbild und Dashboard zugeordnet in V13/V14.

**Spalten = Handlungsphase, vier: Meiden · Einstieg · Führung · Ausstieg** (E-224, M1; E-220 kannte drei, E-224 stellt Meiden davor).
- Meiden = Lage, in der ein Einstieg unterbleiben soll, **ohne** Bestand; Verkauf oder Abbau eines Bestands steht in Führung/Ausstieg (E-224).
- Ein Meide-Eintrag **unterdrückt** nur mit Heute-Stufe Signal, sonst kennzeichnet er nur (E-224).
- Ausgabe von Meiden: **keine eigene Mail** über Werte, die man nicht hält — Zusatz der Einstiegsmail und Statusseite (E-224).

**Assetklasse:** je Zeile der Geltungsbereich, in dem gemessen wird bzw. der Betrieb läuft (E-222, A1). Einzelasset ist keine Achse; Bewertung je Asset samt Gründen in der Mail (Regel 3).

**Marktphase** = Kryptophase + Makrolage (E-220, V1), eingetragen **nur, wo die Leistung abweicht**. Die **Makrolage** wird **regional und global** geführt (Nutzervorgabe, E-277): je Region (USA · Eurozone · Japan · China · Großbritannien/Schweiz · Schwellenländer) Geldpolitik je Notenbank samt Bilanz, Fiskal/Politik, Konjunktur/Inflation/Arbeitsmarkt, Währung, Kredit/Banken, Aktien, Risikoappetit (die Treiber aus E-220 bleiben, den Regionen zugeordnet); global Weltliquidität, Dollar, Welthandel/Zölle, Geopolitik, Energie, Rohstoffe/Edelmetalle, Stablecoins (Regionenliste offen für weitere, wo ein Treiber herkommt). Zustände: Straffung · neutral · Lockerung, dazu **Schock/Krise** und **Liquiditätsflut** (massives QE). *„Ob die Lage es zulässt“* wird je Zeile regional und global beurteilt; ob das sperrt oder gewichtet → F. Sie ist **Fakt** im Phasenbild, keine Begründung; ob sie Regeln wählen darf, entscheidet **F** (E-220).

**Die fünf Angaben je Zelle** (E-223, L1):
- **Ziel-Stufe:** Signal · Bewertung · Information · leer.
- **Heute-Stufe:** Signal nur, wo es nach Maßstab trägt; sonst Bewertung oder Information, nie Auslöser.
- **Muss / Soll / Kann:** Muss = ohne das erfüllt kein Umbau/Neubau das Zielbild (P3 sieht es vor — *vorsehen, nicht sperren, nicht vertrauen*, E-245) · Soll = gehört zum Zielbild, darf später kommen · Kann = nur bei geringem Aufwand.
- **Prüfmaßstab:** nur Verweis (V16, E-257).
- **ausführbar:** ja/nein als Fakt.

**Gekennzeichnete Signal-Stufen** (je eigener Maßstab, keine weichere Hürde): „Signal (Ereignis)“ Spot Kern (E-242) · „Signal (Altbefund)“ nur Spot-B1/-B3/-B4 (E-267) · „Signal (lang, in Bewährung)“ → „Signal (lang)“ (E-269) · Hebel: **keine** eigene Ereignis-Stufe, seltene Termin- und Meide-Regeln nach Messnorm gepoolt über alle Regionen (V37) · Hebel: „Signal“ = trägt nach Messnorm **und** Niveau-Freigabe brutto (E-262).

**Ausgabeort:** Bewertung und Information nie als eigene Mail, nie nur in der GUI — Zusatz einer Handlungsmail oder Statusseite (E-223). Ausnahmen stehen je Zeile.

**Kosten:** nie Urteilsgröße und nie Prüfmaßstab (Regel 2); Kosten je Regel werden bei der Freischaltung entschieden, netto je Handel als Auskunft (E-266, KB0).

**Orte für Offenes** (Voranalyse §27.2): **F** Regelwahl aus der Lage · **R** REGEL0 (E-199) · **K** Katalog/Auswahl · **M** Marktlage · **O** Oberfläche · **E** Eckpunkte Spot/Multiasset · **H** Kriterien P3 + Halt · **P3** Messplan · **Bau** · **vor Betrieb**.

---

## 1. Hebel Long

**Für die ganze Zeile**
- **Klassen:** Kern BTC/ETH/SOL · Altcoins gepoolt; H/M/S als W-XIV vorgemerkt (E-222, E-191).
- **Marktphase:** die Zelle füllen **Tageszustand und Ereignisse** — Termine **aller Regionen** (Notenbanken Fed, EZB, BoJ, PBoC, BoE, SNB …, Inflation, Arbeitsmarkt, Wachstum, Staatsfinanzierung; V38), welche davon Regeln werden → K; Kryptophase/Makrolage nur Information (E-220). Regelwahl aus der langsamen Lage: nicht (Information + Bewertung); aus **Lage-Ereignissen** zulässig, wenn gemessen (**E-283**).
- **Horizont:** Messfenster je Regel vorab (Vorgabe 24 h, bis 5 T), Haltedauer aus dem Ausstieg der Regel (E-225).
- **Ziel-Stufe:** Signal in allen vier Spalten, beide Klassen (E-247, ZH1).
- **Muss/Soll/Kann:** alles **Muss** — fünf Plätze (vier Spalten + Regelwahl) und verallgemeinerte Bausteine (E-249, MH1).
- **Prüfmaßstab:** E-257 (Messnorm in der Zeit, Formenprobe, Maßstab-Register) · E-258 (Datenbeginn) · Pflichtauskünfte E-259, E-260, E-261 · Niveau-Freigabe E-262. *Vorprüfung, kein Maßstab:* Machbarkeitszeile E-265. Register-Schlüssel → P3.
- **ausführbar:** ja, durch dich — Long mit Hebel bei Bitpanda; das System meldet nur (V33, E-277).
- **Heute-Stufe:** nach Messnorm trägt nichts (E-247). REGEL0 rechnet weiter, **Einstiegsmails aus** (E-328, ändert E-199; am NB ab dem nächsten Pull); sofortiger Ersatz verlangt (**E-324**), Entwurf „Marktsignal mit Lage“ abgelehnt (**E-325**); Grundkonzept in `Grundkonzept_Dynamische_Regeln_19_12.md`, Fassung 5 in fünf Stufen, davor Altcoin-Auswahl nach Nutzen (**E-326**, **E-328**), Indikatoren in `Indikatorenliste_Geruest_19_12.md` (**E-329**; Wale nur Auskunft; **E-330**: 106 freie Reihen nachgeladen, keine sagt 30 Tage voraus, Halterzahlen und Stress als Lage); Reihenfolge Krypto Spot → Multiasset → Hebel nur, wenn er funktioniert (**E-327**).

**Plätze** (Ziel Signal, E-247; Muss, E-249)
- **Meiden:** Platz „Sperre“. Heute nichts im Betrieb. Inhalt → K; ob ein Querschnitts-Fünftel als Hebel-Sperre zulässig ist → K (E-264).
- **Einstieg:** Platz samt Signalmail (Handlung, gemessene Begründung mit Belegstufe, Chart). Heute REGEL0-Signalmail mit Vorbehalt „nicht robust“ — Stufe, Mailzeilen, Korrekturmail → R. Neue Einstiegsmessung nur mit neuer Information (E-156, E-170 F-C); Kandidaten nach Ziel-Lücken (E-264).
- **Führung:** Platz. Heute **H15** als **eigene Mail** + Statusseite — Ausnahme vom Ausgabeort (E-248); *Lesart* E-248: H15 = Information (Ziel- und Heute-Stufe). 72-h-Erinnerung → R; Plan-Führung der alten Kette → Bau.
- **Ausstieg:** Platz. Haltedauer ist Teil der Regel (E-225); *Lesart* E-247: ein Ausstieg, der Teil der Einstiegsregel ist, trägt deren Stufe. 24-h-Erinnerung → R; ob W-XII eigener Ausstieg ist → Messplan der Regel.
- **Regelwahl aus neuer Information:** eigener Platz (E-249).

**Bausteine quer über die Spalten** (Muss, E-249): ATR-Stufe als Teil jeder Einstiegsregel (E-225) · Rechnung der Positionsgröße (Werte deine Sache, E-44) · Ausführbarkeit am Handelsplatz · H15-Hebelführung · Positionen aus Bitpanda · Erfolgsmessung und Bewährung je neuer Regel (E-200 B; REGEL0 → R) · Hebel-Schalter je Asset · Kern-Absicherung.

---

## 2. Hebel Short

**Für die ganze Zeile**
- **Klassen:** wie Long — Kern · gepoolt; W-XIV nur Long (E-250, KS1).
- **Ziel-Stufe:** Signal in allen vier Spalten (E-251, ZK1).
- **Heute-Stufe:** nichts trägt (E-251); die Mess-Sperre `richtung='short'` fällt frühestens in P3 (E-253).
- **Muss/Soll/Kann:** alles **Muss**, samt Richtungsschalter (E-256, SH1).
- **Prüfmaßstab:** derselbe wie Hebel Long, **gespiegelt** — nur der Maßstab, nicht die Regeln; Short-Regeln eigens finden und messen (E-253; E-257–E-262 in Positionsrichtung).
- **ausführbar:** **nein** — bei Bitpanda noch nicht angeboten (E-250, E-254).
- **Marktphase:** Regelwahl aus der langsamen Lage: nicht; aus Lage-Ereignissen zulässig, wenn gemessen (**E-283**; E-256).

**Plätze mit Richtung** (Ziel Signal, E-251; Muss, E-256): Regelwahl · Meiden · Einstieg · Führung · Ausstieg. Heute überall nichts.

**Ausgabe**
- Solange nicht ausführbar: ein tragender Short-Eintrag wird **mitgeschrieben, nicht gemailt**, nur **auf Abruf** angezeigt; `nur_long` heißt nur Versand und Standardanzeige Long; unter `beide` kommen Short-Einträge als Signalmail (E-252, CS3).
- H15 bei gehaltener Short-Position: **eigene Mail**, wie E-248 (E-255, HS1); Umbau `importer/hebel_buch.py` in P3.

**Bausteine** (Muss, E-256): Richtungsschalter `hebel_richtung_modus` (`beide` · `nur_long`; `nur_short` beim Bau) · ATR-Stufe für Short · Positionen aus Bitpanda und H15 für Short · Erfolgsmessung/Bewährung samt Stand auf der Statusseite · Ausführbarkeit Short · *Lesart* E-256: Positionsgröße, Hebel-Schalter je Asset, Kern-Absicherung für Short.

---

## 3. Spot Kern

**Für die ganze Zeile**
- **Klasse:** eine — BTC, ETH, SOL (E-222). **Auslöser ist die BTC-Lage** für alle drei; je Asset der eigene Stand als Fakt (E-236).
- **Stellung des Sparplans:** Grundlinie und Nullpunkt beim Nutzer; am Boden zusätzlich investieren (E-226); bedingt — Pause im Bullenmarkt, Maximum im Absturz (E-227); Pause-Raten sammeln sich und werden am Boden eingesetzt (E-231). Nullpunkt der Messung: DCA ohne Bedingung (E-227, E-243).
- **Marktphase:** Auslöser hängen an der **Lage** (q, Sturz in der Zone; E-229, E-230), nicht an der Kryptophase. Pause-Maß = q, „hängt an F“ entfällt dafür (E-272).
- **Ziel-Stufe:** „Signal (Ereignis)“ für die fünf Hinweis-Gruppen (E-244, ZS1).
- **Heute-Stufe:** **Bewertung** — Hinweis mit Vorbehalt, kein Auslöser (E-242, E-244).
- **Muss/Soll/Kann:** alles **Muss** (E-245, MS6); Platz BTC-Vollausstieg ebenfalls Muss (V24).
- **Prüfmaßstab:** Ereignis-Maßstab (E-242), je Gruppe unten. Machbarkeitszeile hier nur Auskunft (E-265).
- **ausführbar:** ja, durch dich — Spot bei Bitpanda; das System nennt keinen Betrag und führt nichts aus (E-233).

**Hinweis-Gruppen** (Spalte · Prüfmaßstab)
- **Pause-Raten** (aussetzen · wieder aufnehmen · Maximum) — Meiden / Einstieg · **W7 F** (E-243), ohne Teilverkauf (V20).
- **Zusatzgeld „bereithalten“** — Einstieg · *Lesart* E-244: an den Fehlhinweisen, Schwelle → P3.
- **Zusatzgeld „einsetzen“** — Einstieg · *Lesart* E-244: F2-H1 (E-242).
- **Teilverkauf K1 (BTC) / K2 (ETH, SOL)** — Führung · *Lesart* E-270: gegen Halten mit Entnahme, nur für die Zehntel-Hinweise.
- **BTC-Vollausstieg** (Platz) — Ausstieg · Inhalt und Maßstab → K (V24, E-270).

*Zuordnung „wieder aufnehmen“ → Einstieg, Teilverkauf → Führung:* gesetzt in §27.20 Teil A.

**Hinweise und Ausgabeort**
- **aussetzen / wieder aufnehmen** — Maß q; Pause-Schwelle ist Messung in P3 (E-272), *Lesart* auch die Wiederaufnahme-Schwelle. **Still bis zur Freigabe** (W7 F): keine Mail, nur Statusseite *„q-Pause wäre jetzt aktiv“*; danach Wechselmail mit Vorbehalt (E-228, E-272). Erst mit Heute-Stufe „Signal (Ereignis)“ (Rang auf Prüfzeit-Ereignissen **und** Freigabe, E-243) wird der Meide-Eintrag zur **Kaufsperre der Rate** (V22).
- ⚠️ **Geändert durch E-317/E-318 (19.12.), geht den folgenden Zeilen vor:** **Topf 1 Stufenkauf** (braucht keine Kapitulation): je ⅓ an q ≤ 0,20 / 0,10 / 0,05, Rest im weichen Übergang (¼ und ½ des Wegs zum alten Rekord, letzter Teil bei q > 0,50). **Topf 2 Cashreserve** (nur nach **echter Kapitulation** = Absturz in der Zone **und** hohes Volumen): je ⅓ an der Kapitulation und an den nächsten zwei von zweites Tief, ¼, ½ des Wegs; sonst unangetastet. Reserve rund 20 %, Stufenkauf rund 80 % (E-319). Einzelheiten IK §4.4.9; welches Geld in welchen Topf, Restreserve und offene Mail-Frage: Voranalyse E §5 (E-320).
- **Maximum (Pause-Raten einsetzen)** — erst ab der Kapitulation (Bestätigung), je ⅓ (V18, E-273); weitere ⅓ nur an **weiteren Kapitulationen derselben Zonen-Episode** (E-275); ohne Bestätigung „sidelined“, keine Rest-Regel (E-273); **je Asset** zurück ins eigene (E-274). Vor der Freigabe entstehen keine Pause-Raten (E-272). „Maximum“ ist ein **Ereignis** (Einsatz an der Kapitulation), kein Dauerzustand; es endet mit dem Einsatz, ohne Ende-Mail; eine erhöhte laufende Rate ist nicht vorgesehen (V34).
- **bereithalten** — **eigene Mail** mit Vorbehalt + Statusseite, höchstens eine je Zonen-Episode; neue Episode erst nach q über 0,50 (E-234, E-235, E-246). Ende von „bereit“: nur Statusseite (V23).
- **einsetzen** — Zusatz der **Wechselmail „Maximum“** + Statusseite, mit Nachfüll-Satz (E-235, E-246); an jeder **weiteren Kapitulation eigene Mail** + Statusseite (E-275, E-276). Kein Betrag (E-233); primär BTC, dann ETH (E-239); verteilt nach Positionen innerhalb der Bänder, Arbeitswerte BTC 50–70 · ETH 20–30 · SOL 10–20 % (E-240, E-241).
- **K1 / K2** — Mail mit Vorbehalt + Statusseite; je Regel höchstens drei je Zyklus, Sammelmail am selben Tag (E-232, E-237). Erlös = **Entnahme**, Tausch in EURCV als Weg (E-270); Bänder in der Mail als Fakt, keine Sperre (V21).
- **Sparplan-Höhen** setzt du; *Lesart* E-274: künftig BTC > ETH > SOL (heute drei gleiche Beträge). In P3 kein Ausgleich über die Raten (V26).

**Mail-Ausnahmen von E-223 in dieser Zeile:** Wechselmail (E-228) · K1/K2 (E-232, erweitert E-237) · „bereithalten“ (E-235) · „einsetzen (weitere Kapitulation)“ als Erweiterung von E-235 (E-276) · **jeder Kaufschritt der zwei Töpfe** (E-323).

**Begleitende Information — Muss** (E-245): Kapitulationsmarken „k von n“, sperren nichts, mitgeschrieben ab Start (E-229; als Bedingung wären sie ein K-Kandidat, V35) · Pause-Raten samt Stand des Sparplans · q-Stufen als Dollar-Grenzen · Kanal (fremd, im Nachhinein gesetzt; Messkandidat) · Fakt je Asset (E-236) · Bestand je Asset (E-240, E-241) · K1/K2-Status · Bilanz der Episoden in Einheiten (E-243) · Vorbehalt je Hinweis.

**Vorbedingungen P3** (E-245; Vorgabe nach V40): Coin-Metrics-Bedingungen · lange Tagesreihen am NB in eigener Datei. *(Nicht verwechseln mit den Vorgaben V1/V2 aus §27.30.)*

---

## 4. Spot Alt

**Für die ganze Zeile** (Vorgaben §27.30 Teil A, gelten)
- **Geltung:** alle Krypto-Bestände außer BTC/ETH/SOL.
- **Klassen:** H · M · S nach Abbau (Spot-B4); geurteilt gepoolt, je Klasse Auskunft (E-222, V1).
- **Ziel-Stufe:** Signal in allen vier Spalten (V3).
- **Muss/Soll/Kann:** alles **Muss** — Meiden, Einstieg (Rolle K), Führung, Ausstieg, Season-Ampel, Kandidatenliste (V6).
- **Prüfmaßstab:** fester Maßstab je Regeltyp (E-268, PB1); Typ je Regel in der Tabelle unten.
- **ausführbar:** ja, durch dich (Spot bei Bitpanda); je Bestand vor dem Bau als Fakt prüfen (V7).
- **Marktphase:** Regelwahl aus der Kryptophase: nur ein **Phasenwechsel** als Ereignis (E-283; praktisch leer, 1–2 Wechsel im Messfokus); Abbau ohne Regimeschalter; Mitnahme-Stufe je Phase nur Auskunft (V10).
- **Umsetzung:** neue Spot-Regeln erst, wenn der Hebel trägt; B1/B3/B4 und Season-Ampel laufen weiter (V9, E-169 F2).
- **Kosten:** nie Urteilsgröße; Kosten der Mitnahme als Information in der Mail (V8, E-100); neue Regeln je Regel bei Freischaltung (E-266).
- **Grundgesamtheit:** vor jeder Querschnittsregel am NB prüfen (V11).
- **Erlös** aus B1/B3/B4 = **Entnahme**; Mail nennt „verkaufen oder in EURCV tauschen“; Steuer beim Abbau in beide Richtungen nur Auskunft; Reinvestition → K, Erlös in BTC als Messidee bei K (V17, E-122, E-270).

**Meiden** — Ziel Signal (V3) · Muss (V6) · Heute nichts (V32); Meiden ist Ziel-Lücke (§27.30, E-267). F2 Börsen-Ereignisse auf der Meideseite → K (V12).

**Einstieg** — Ziel Signal · Muss · **Rolle K: leer, bis eine Lösung funktioniert** (V4); Kandidatenliste geordnet (V4, V6). **Season-Ampel** (V29): Ziel Signal · Heute **Bewertung** (E-124) · Muss · Prüfmaßstab E-268, Typ in P3 · ausführbar ja; Mail nur beim Wechsel in eine Stufe mit Handlung — Ausnahme nach dem Muster E-228 (V5). **Kandidatenliste** (V30): Ziel **Signal als Teil der Einstiegsregel** (Potential im Vergleich) · Heute Bewertung als Zusatz der Season-Ampel-Mail · Muss · Prüfmaßstab E-268, Typ in P3. Einstieg ist Ziel-Lücke (E-264).

**Gewichtung nach der Lage** (dein Eingang E-239, *„stärker auf bestimmte altcoins wenn es der Markt zulässt“*; V36): Ziel Signal in Einstieg und Meiden · Heute nichts, Träger der Information ist die Season-Ampel · ob die Phase Regeln wählt → F · die Regel → K.

**Führung / Ausstieg** (Verkauf oder Abbau eines Bestands, E-224)
- **Spot-B1 Mitnahme ×3** — Signal (Altbefund) · Typ lang-wann (E-267, E-268).
- **Spot-B4 Abbau unteres Fünftel** — Signal (Altbefund) · Typ lang-welches (E-267, E-268).
- **Spot-B3 Upbit-Verkauf** — Signal (Altbefund, selten) · Typ selten (E-267, E-268, V2).
- Dazu gehört der Satz *„nach eigenem Vorab-Messplan Okt. 2026, nicht nach Messnorm“* (E-267). **Nachprüfung P3**, zuerst reproduziert (R-R11); B1/B4 danach „Signal (lang, in Bewährung)“, nach Test „Signal (lang)“ (E-267, E-269). Hält ein Altbefund nicht: Vorlage, nicht automatisch.
- *Lesart:* B1/B4 in Führung (E-102, E-224), B3 in Ausstieg (V2). Führung/Ausstieg bleiben Ziel-Lücken bis P3 (E-267).

**Vorgemerkt bei K** (V12): W-XI (Trendzustand, E-193) · W-XV · F2. **Messplan P3:** Zeitfrage je Asset im Altcoin-Querschnitt (E-241, V28).

---

## 5. Multiasset

**Für die ganze Zeile** (Vorgaben E-320, widersprechbar; Einzelheiten [Voranalyse E](Voranalyse_E_Eckpunkte_19_12.md))
- **Klassen:** Aktien · Themen-ETF · Gold/Silber · Kupfer/Erdgas (Schema E-222). Absicherung (inverse ETF) → „Risiko quer“.
- **Ziel-Stufe:** Signal in allen vier Spalten · **Heute-Stufe:** Information (keine Regel trägt).
- **Muss/Soll/Kann:** Information über die Lage je Klasse **Muss** (E-277, Teil des Dashboards); Signale **Soll**, erst wenn Krypto trägt (E-67, E-169); Führung vor Einstieg *(Lesart)*.
- **Prüfmaßstab:** Messnorm, Horizont rund ein Monat, Frage „wann“, keine Rangliste; bei den eher sicheren Werten **Ertrag** (E-321); ein Signal muss besser sein als Halten derselben Klasse.
- **Zugelassen:** nur steuereinfache Werte aus dem Wertpapierbereich von Bitpanda, keine hinterlegten Metalle (E-321).
- **Sparplan:** nur breiter Aktien-ETF, läuft durch, keine Raten-Mail; **stabile Grundlage = ein breiter Welt-ETF** (E-322), Anzeige ohne Signal; Produkt und Rate bei dir. Risikostufen: Voranalyse E §6.2.
- **ausführbar:** ja, durch dich bei Bitpanda, Montag bis Freitag 07:30–23:00 (vor dem Bau nachprüfen).
- **Marktphase:** Regelwahl nur aus Ereignissen (E-283); der Dauerzustand ist Information.

---

## 6. Quer

### 6.1 Ereignis
- Auslösertyp quer, keine Zeile (E-221): Spot Alt B3 (E-103) · Hebel-Termine aller Regionen (E-220, V38).
- **Maßstab je Zeile:** Spot Kern E-242 · Spot Alt Typ „selten“ (E-268) · Hebel: eine Ereignis- oder Meide-Regel darf ein längeres, vorab festgelegtes Fenster haben (E-225); seltene Termin- und Meide-Regeln des Hebels: Messnorm, gepoolt über die Termine aller Regionen, keine eigene Stufe (V37).
- W-XV (Delisting, Futures-Start, Upbit außerhalb der Stichprobe): bei K (V12).

### 6.2 Risiko
- **Platz „Risiko quer“** nimmt Kapitalschutz S-5 auf; **füllen darf ihn nur eine Regel, die nach ihrem Maßstab trägt** (E-271, KS4).
- Kandidaten: Hebel **W-IV** (anwendbar, sobald es trägt, E-284; vor Makro-Termin und Monats-/Quartalsverfall nur Senken/Schließen, E-285/E-287) · Spot **keiner** — eine Drawdown-Regel wäre K, gemessen gegen Halten mit Entnahme und gegen die Bodenlogik (E-271).
- **Z-3 Drawdown-Notbremse** (V31): Ziel und Heute **Information** (ein Drawdown ist ein Fakt) · Muss (V15) · kein Prüfmaßstab · ausführbar entfällt (V39); die Alarm-Mail nennt als Handlung *Bestand und offene Hebel prüfen* — die Spannung zu *„jede Mail eine Handlung“* ist gemildert, nicht aufgelöst. Bleibt Alarm, unverändert, geschützt RG-6 (E-210, E-271). Ein Kursverlust allein löst nichts aus.
- **Fakten-Zusatz der Z-3-Mail** (Anteile je Zeile, offener Hebel, EURCV-Anteil, Tauschweg, Lagebild M): Information, ausführbar entfällt (V39), Bau P3 (E-271, V31).
- **Vermerk NB-Bündel/P3:** `config.yaml` führt S-5 unter `strategien` als `aktiv: true` und reicht die Namen an die alte KI-Analyse (E-271).

### 6.3 Phasenbild und Dashboard (V13, V14)
- **Phasenbild aller Zeilen:** Inhalt und Stufe in N, Darstellung in O (V13). Kryptophase + Makrolage **regional und global** (E-277) = **Information, Muss** (V13); ausführbar entfällt (V39); Zusätze Volatilitätsregime, Breite, Dominanz, Kopplung BTC–Nasdaq = Kann (E-220, V13). Definition „Übergang“ aus M; Regelwahl nur aus seinen Ereignissen (E-283).
- **Wirkungsbild je Markt** (E-277): je Region und global Richtung → Abhängigkeit (Zins, Dollar, Yen-Carry, Liquidität, Risikoappetit, Kredit) → **Auswirkung je Assetklasse** (Krypto Kern, Altcoins, Aktien, ETF, Rohstoffe/Metalle; Anleihen/Dollar als Übertragungsweg). Bewertung (Rückblick je Ereignis) bzw. Information, Muss; Inhalt → M, Prüfung → P3, Sperre/Regel nur über Ereignisse (E-283), Gewicht = Bewertung, du gewichtest.
- **Nutzer-Eingang „Lage für alle Strategien“** (E-275): wo/wann im Markt, Bärenmarkt-Ausstieg = Übergang der Kryptophase (E-220), Schock/Krise und Liquiditätsflut (QE) sind Zustände der Makrolage (E-277); Definition und Schwellen → M, Regelwahl → F.
- **Mindestziel Dashboard mit Mail, mit und ohne LLM:** Muss (V14, E-197); ausführbar entfällt (V39). Befund-Karte und Rückblick tragen die Bewertung, das LLM bereitet auf und urteilt nicht (E-187). Form und Gerät → O.

---

## 7. Vermerke „hängt an F“ (E-263)

- Hebel Long und Short: Regelwahl aus der langsamen Lage (E-220, E-249, E-256).
- Risiko quer: Anwendung von W-IV braucht eine Änderung von F-B (E-196, E-271).
- Spot Alt: Regelwahl aus der Kryptophase (V10).
- Phasenbild: ob Kryptophase/Makrolage Regeln wählen dürfen (E-220, V13).
- Marktlage-Ideen aus M: ihre Stelle in K hängt an F (E-264).
- Spannung *„ob die Lage es zulässt“* gegen F-B *„kein Deckel aus Markt oder Makro“* — je Strategie verschieden (E-275).
- ✔ **F1 entschieden (E-283, Ereignisroute):** Ereignisse der Lage aus M (Zustandswechsel, Termine aller Regionen, Schock/Krise, Depeg, Kapitulation) gelten als neue Information — Regeln dürfen daran auslösen oder für ein festes Fenster sperren, sobald sie nach Maßstab tragen; der **Dauerzustand** bleibt Information + Bewertung (du gewichtest), kein Deckel. Folgen als Vorgaben: Hebel/Spot Alt/Phasenbild/REGEL0 nur über Ereignisse; M-a Ereignis-Kandidat (alter Kandidat, Riegel 4) · K42 Risiko-Kandidat mit W-IV; Sperren aus Tageszuständen → K. ✔ **F3 entschieden (E-284):** Senken/Schließen laufender Trades an Ereignissen nur, wenn gemessen (W-IV, gepaarter Vergleich, Abzug ATR); nie aus dem Dauerzustand; Handlung bei dir. ✔ **F3.2 (E-285):** vor einem angekündigten Termin nur Senken/Schließen laufender Hebel-Positionen, wenn gemessen; kein Meiden, kein Auslöser, nicht Spot. ✔ **E-286 (Vorgabe, Nutzer 17.12.):** zu jedem Ereignis Information + Bewertung (Rückblick mit Fallzahl), auch ohne Regel; Handlung beim Nutzer; Ziel bleibt Signal. ✔ **F3.3 (E-287):** Monats-/Quartalsverfall wie ein Makro-Termin (vorher nur Senken/Schließen laufender Hebel-Positionen, gemessen); Tägliches/Wöchentliches und Funding-Abrechnung = Takt; Funding-Höhe/OI → K. ✔ **E-288 (Vorgabe, Nutzer 17.12.):** jede Lageänderung wird auf ihre Auswirkung eingeordnet — je Strategie, Horizont (kurz/mittel/lang, samt Liquiditätsaussicht) und Kombination, Risiko und Chance; Gesamtmenge L1–L12 taxativ (Voranalyse F §11). ✔ **F8 entschieden (E-289, A-a):** eigene gebündelte Lage-Mail nur bei seltenen großen Ereignissen (Schock/Krise/Energie, Krypto-Sturz, Kryptophase, Flut, USD-Depeg, Geldpolitik-Zustand, Gegenlauf, Kurvenumkehr); Lesart: Kumulation (K-1 Breite = L13, K-2 Neubewertung nur Ausgabeanlass, nicht baubar bis P3) ebenfalls; EURCV-Depeg und Z-3 sofort. **F abgeschlossen.** Leitlinie P3: einordnen statt Regel abbilden (E-289 Teil C). F5 als Folge erledigt (Bestätigung nur über Ereignisse).
- **Entfallen:** Pause-Maß Spot Kern (E-272); *Lesart* auch die Wiederaufnahme-Schwelle.

---

## 8. Offen — nicht N, mit Ort

- **R:** REGEL0-Stufe samt Signalmail-Zeilen, Korrekturmail, 24-h- und 72-h-Erinnerung, Bewährung REGEL0 (E-248, E-249).
- **K:** Regeln für die Hebel-Plätze (E-249, E-256) · Short-Regeln eigens (E-253) · Querschnitts-Fünftel als Sperre (E-264) · Inhalt BTC-Vollausstieg (V24) · Reinvestition (V25, E-270) · Spot-Alt-Einstieg Rolle K (V4) · Gewichtung der Altcoins nach der Lage (V36) · W-XI/W-XV/F2 (V12), welcher Prüfweg bei W-XI urteilt (E-268) · Spot-Schutzregel (E-271) · Kapitulationsmarken als Bedingung (V35) · welche Termine Hebel-Regeln werden (V38) · Reihenfolge der Ziel-Lücken zwischen den Zellen (E-264).
- **P3 (Messplan):** Messanlage, Daten, Selbsttest, Nullwelten (E-242, E-243) · Pause- und Wiederaufnahme-Schwelle (E-272) · Schwelle der Fehlhinweise „bereithalten“ (E-244) · Rest der Drittel in der nächsten Episode (E-275) · W-XII (E-247) · Fenster-Abgleich E-262/E-266 · Schnitte-Frage (E-259–E-262) · Bezugsmenge `barriere` (E-261) · Ort der Short-Sperre und Blockzählung (E-257, E-265) · O1/O3–O12 (E-258) · Nachprüfung Spot-B1/-B3/-B4 (E-267) · Zeitfrage je Asset Spot Alt (E-241, V28) · Register-Schlüssel aller Prüfmaßstäbe (E-257, E-268) · Grundgesamtheit 398/517 als Vorbedingung (E-249).
- **Bau:** `nur_short`, Hebel-Schalter je Richtung (E-256) · Ziehungsmenge der Zufallslisten, Schalter je Asset für Short (E-260, E-253) · Startzustand K1/K2/„bereithalten“, q Tag oder Vortag (E-245, E-246) · K1-Schwelle ≥ oder > 0,90, Fakt je Asset in der K1/K2-Mail (E-237) · Wortlaut des Nachfüll-Satzes, auch auf der Statusseite? (E-246) · Verhältnis als Zahl in der Mail (E-240) · Sammelmails · Restverteilung (E-241) · Plan-Führung (E-248).
- **vor Betrieb:** Bandzahlen, harte Grenze oder Toleranz, ob 70/20/10 Ziel bleibt (V27, E-241).
- **M:** ~~Lagebild je Region und global, Datenquellen je Region~~ beschrieben in M §4 (16.12., Stand und Lücken; Datenlücke je Region → je Kandidat, E-282) · ~~Definition „Übergang“~~ gesetzt in **E-278** (Bärenmarkt −50 % vom Rekord, Übergang „Erholung“ +50 % / „gefestigt“ +100 % vom Tief, bestätigt am neuen Rekord; M §5) · ~~Schwellen für Schock/Krise und Liquiditätsflut~~ gesetzt in **E-279** (M §6) · ~~Straffung · neutral · Lockerung, Risk-on/off, Zustand je Region~~ gesetzt in **E-280** (M §7) · ~~Vor- und Nachläufer, Abhängigkeit Geldpolitik × Konjunkturphase~~ gesetzt in **E-281** (M §8; Gegenlauf, „bekannt am“ und Echtzeitstand je Fakt; Zukunftsaussage = Bewertung → K/E-265) · ~~Wirkungsbild-Zahlen, Empfindlichkeit je Asset, Lücken, Stablecoins, Termine, Yahoo-ROT~~ erledigt in **E-282** (M §9; Corona-Tag berichtigt, Gleichlauf je Asset als Information, Lückenregel, Datenlücke je Kandidat über E-265 Punkt 5 statt pauschal) — **M abgeschlossen, bereit für F**.
- **F:** Vermerke §7 — ✔ **F abgeschlossen** (E-283–E-289; Vorgaben E-286, E-288; `Voranalyse_F_Regelwahl_16_12.md`). **M-Nachträge aus F** (Ort: vor K bzw. P3): EURCV-Depeg-Definition · Depeg gegen USD · Kanal-Richtung als Wechsel · Kredit außerhalb USA · Inflation/Arbeitsmarkt als Wechsel · V38 politische Termine (Wahlen, Zollfristen, Schuldenobergrenze) · ETF-Flüsse/Hacks/MiCA · freie Quelle für Schock/Krise (L4) und Risikoappetit (L7). **R:** Eingang Nutzerurteil Trichter/REGEL0 (E-289 C). ✔ **O abgeschlossen** bis auf Fakten K-O-1/K-OB13-1 (`Voranalyse_O_Oberflaeche_17_12.md`: Nutzer 17.12.: komfortable Android-App, All-in-One, Gmail nur Nebenkonto → ✔ **OB1 = native Android-App mit Flutter (E-291)**, Web-App Rückfall; Tunnel bleibt Tailscale (eigener VPN fachlich aus), Stufe 2 Tunnel in der App später; ✔ OB2 = Google FCM nur als Klingel, Inhalte über den Tunnel (E-292); Grundfunktionen-Inventar §4.4 (18 Ergänzungen, u. a. Kurs-Chart mit Indikatoren); Lage-Dashboard §4.6 (L1–L13, Wechselbedingungen symmetrisch, Bullenmarkt-Pfad E-278, Multiasset sichtbar); ✔ OB14 eigener Reiter Lage (E-293), ✔ OB15 Farbe = Bewertung je Strategie, Grün Chance/Rot Risiko/Grau kein Befund (E-294); ✔ OB7 Mail-Gestaltung (E-295, O §5: vier Kennungen ALARM/HANDLUNG/LAGE/SYSTEM + ENTWARNUNG vor dem heutigen Betreff, E-56-Aufbau, Lage-Mail höchstens 1×/Tag, kein Doppelversand; OB7-S = S-c: Systemmail immer, Klingel nur bei Aufgabe); ✔ OB11-W = W-a: deine Betriebswahlen in der App änderbar (E-296, O §6: K1–K5, K4 Schutz nur lesend, eine Quelle am NB); ✔ OB11-A = A-ja: Aktion „Bitpanda-Abgleich jetzt“ (E-297) — OB11 abgeschlossen; ✔ OB12-D = D-a: am Desktop dieselbe App als Web-App/PWA in Edge mit FCM-Web-Push, Abnahme in 9 Prüfungen mit Schwellen G-a (E-299), Rückfall nach Rücksprache; NB künftig ohne Fenster (E-298, O §7) — OB12 abgeschlossen; OB13 (Systemzustand/NB-Ausfall, O §8): ✔ OB13-W = W-b Wächter-Skript im Google-Konto (E-300); Fernzugang = bestehender Chrome Remote Desktop (E-301); Autostart bei Anmeldung (E-302) → **OB13 abgeschlossen, alle in O vorzulegenden Entscheidungen getroffen**; beim Bau vorgemerkt FCM-Klingel des Wächters; offen Fakten K-O-1 (mit Folgefrage), K-OB13-1; NB-Kontrolle K-OB13-1; klickbare Probeansicht mit Beispieldaten). **IK läuft** (E-290, `Voranalyse_IK_Intelligente_Komponente_18_12.md` Fassung 2: Linie Messinstrument + Erklärer, Matrix 14 Bereiche × 11 Einsatzarten, IK-1 = M-a E-303; §8 Lückenanalyse G1–G17 + Zusammenhangs-Analyst IK-5 = Z-a E-304; Nutzervorgabe Indikator-Auswahl je Horizont mit Wahrscheinlichkeit; **Indikator-Architektur E-305** `Voranalyse_IA_Indikator_Architektur_18_12.md` mit Rechtsprüfung (FRED → IA-R1 = Urquellen E-307; Abdeckungsurteil §6.5, Börsen §6.6) und **Episoden-Atlas E-306** (Stufen der Aussagekraft A–D fürs Dashboard); IK-2 ✔ Stichprobe in P3 (E-309/E-310); Markterwartung vor Zinsterminen als Satz in Kachel 6 (E-311); ✔ IK-3 = Gemini bleibt, bis Besseres gemessen, KI nur mit Nutzen (E-313); Fragefunktion zurückgezogen, dafür Handelsblatt je Asset (E-314); IK-4 ✔ (E-315: volle Nutzung als Test, zehn Standardfragen selbständig, Antwort je Strategie und Betragshöhe), Kaufstufen mit weichem Übergang, Spot Kern (E-317), zwei Töpfe, Reserve rund 20 % (E-318/E-319, IK §4.4.9)): wie und wann eine intelligente Komponente eingesetzt wird, Literatur `Recherche_LLM_Einsatz_17_12.md`; nach O, vor R/K/H. **E:** Multiasset (E-221).

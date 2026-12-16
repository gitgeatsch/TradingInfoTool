# Leistungsliste — was das System je Strategie und Handlungsphase leisten soll

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md) – Ziel, Betrieb, Vorhaben, offene Punkte und Dokumentenlandkarte.

**Stand 16.12.2026** · angelegt nach **Vorgabe V16** (Voranalyse Scheideweg §27.30, „30 c → Vorgabe V16“), als N geschlossen war (E-276).

- **Inhalt:** je Zeile und Spalte die fünf Angaben aus E-223. Der Prüfmaßstab steht **nur als Verweis** (E-Nummer; Register-Schlüssel ab P3).
- **Eine Quelle:** Begründungen stehen nur in [`Entscheidungen_Hebelneubau.md`](Entscheidungen_Hebelneubau.md) (E-220–E-276) und in der Voranalyse §27.6–§27.31. Hier stehen Ergebnis und Beleg.
- **Führung:** von Hand bis P3; dann aus `bestand.py` erzeugt (`REGISTER_Leistungsliste.md`, Suite-Prüfung), ab dann nie von Hand (V16). Bis P3 prüft die Suite nur den Rückverweis, nicht den Inhalt.
- **Geltung:** N ist geschlossen **außer den Vermerken „hängt an F“** (E-263, E-276; Liste in §7). Die Vorgaben V1–V18 und V20–V28 aus §27.30/§27.31 **gelten** — sie standen zum Widerspruch, widersprochen wurde nicht; V19 entfällt (E-273).
- *Lesart* ist gekennzeichnet, wo eine Angabe nicht vom Nutzer entschieden, sondern gefolgert ist.

---

## Kurzübersicht — Ziel-Stufe / Heute-Stufe

- **Hebel Long** — Ziel: Signal in allen vier Spalten (E-247) · Heute: nach Messnorm trägt nichts; REGEL0-Stufe offen → R; H15 Information.
- **Hebel Short** — Ziel: Signal in allen vier Spalten (E-251) · Heute: nichts trägt; nicht ausführbar (E-250).
- **Spot Kern** — Ziel: „Signal (Ereignis)“ für die fünf Hinweis-Gruppen (E-244) · Heute: Bewertung, Hinweis mit Vorbehalt.
- **Spot Alt** — Ziel: Signal in allen vier Spalten (V3) · Heute: Spot-B1/-B3/-B4 „Signal (Altbefund)“ (E-267); Season-Ampel Bewertung.
- **Multiasset** — Platzhalter, alles offen → E.
- **Quer** — Ereignis (Auslösertyp) · Risiko (S-5 nur durch gemessene Regel, Z-3 Alarm) · Phasenbild und Dashboard (Information, Muss).

---

## 0. Raster und Legende

**Zeilen** (E-221, E-222): Hebel Long · Hebel Short · Spot Kern · Spot Alt · Multiasset (Platzhalter). **Quer**, keine eigene Zeile: Ereignis · Risiko (E-221); Phasenbild und Dashboard zugeordnet in V13/V14.

**Spalten = Handlungsphase, vier: Meiden · Einstieg · Führung · Ausstieg** (E-224, M1; E-220 kannte drei, E-224 stellt Meiden davor).
- Meiden = Lage, in der ein Einstieg unterbleiben soll, **ohne** Bestand; Verkauf oder Abbau eines Bestands steht in Führung/Ausstieg (E-224).
- Ein Meide-Eintrag **unterdrückt** nur mit Heute-Stufe Signal, sonst kennzeichnet er nur (E-224).
- Ausgabe von Meiden: **keine eigene Mail** über Werte, die man nicht hält — Zusatz der Einstiegsmail und Statusseite (E-224).

**Assetklasse:** je Zeile der Geltungsbereich, in dem gemessen wird bzw. der Betrieb läuft (E-222, A1). Einzelasset ist keine Achse; Bewertung je Asset samt Gründen in der Mail (Regel 3).

**Marktphase** = Kryptophase + Makrolage (E-220, V1), eingetragen **nur, wo die Leistung abweicht**. Sie ist **Fakt** im Phasenbild, keine Begründung; ob sie Regeln wählen darf, entscheidet **F** (E-220).

**Die fünf Angaben je Zelle** (E-223, L1):
- **Ziel-Stufe:** Signal · Bewertung · Information · leer.
- **Heute-Stufe:** Signal nur, wo es nach Maßstab trägt; sonst Bewertung oder Information, nie Auslöser.
- **Muss / Soll / Kann:** Muss = ohne das erfüllt kein Umbau/Neubau das Zielbild (P3 sieht es vor — *vorsehen, nicht sperren, nicht vertrauen*, E-245) · Soll = gehört zum Zielbild, darf später kommen · Kann = nur bei geringem Aufwand.
- **Prüfmaßstab:** nur Verweis (V16, E-257).
- **ausführbar:** ja/nein als Fakt.

**Gekennzeichnete Signal-Stufen** (je eigener Maßstab, keine weichere Hürde): „Signal (Ereignis)“ Spot Kern (E-242) · „Signal (Altbefund)“ nur Spot-B1/-B3/-B4 (E-267) · „Signal (lang, in Bewährung)“ → „Signal (lang)“ (E-269) · Hebel: „Signal“ = trägt nach Messnorm **und** Niveau-Freigabe brutto (E-262).

**Ausgabeort:** Bewertung und Information nie als eigene Mail, nie nur in der GUI — Zusatz einer Handlungsmail oder Statusseite (E-223). Ausnahmen stehen je Zeile.

**Kosten:** nie Urteilsgröße und nie Prüfmaßstab (Regel 2); Kosten je Regel werden bei der Freischaltung entschieden, netto je Handel als Auskunft (E-266, KB0).

**Orte für Offenes** (Voranalyse §27.2): **F** Regelwahl aus der Lage · **R** REGEL0 (E-199) · **K** Katalog/Auswahl · **M** Marktlage · **O** Oberfläche · **E** Eckpunkte Spot/Multiasset · **H** Kriterien P3 + Halt · **P3** Messplan · **Bau** · **vor Betrieb**.

---

## 1. Hebel Long

**Für die ganze Zeile**
- **Klassen:** Kern BTC/ETH/SOL · Altcoins gepoolt; H/M/S als W-XIV vorgemerkt (E-222, E-191).
- **Marktphase:** die Zelle füllen **Tageszustand und Ereignisse** (auch FOMC, CPI, BoJ, QRA); Kryptophase/Makrolage nur Information (E-220). Regelwahl aus der langsamen Lage → **hängt an F** (E-220, E-249).
- **Horizont:** Messfenster je Regel vorab (Vorgabe 24 h, bis 5 T), Haltedauer aus dem Ausstieg der Regel (E-225).
- **Ziel-Stufe:** Signal in allen vier Spalten, beide Klassen (E-247, ZH1).
- **Muss/Soll/Kann:** alles **Muss** — fünf Plätze (vier Spalten + Regelwahl) und verallgemeinerte Bausteine (E-249, MH1).
- **Prüfmaßstab:** E-257 (Messnorm in der Zeit, Formenprobe, Maßstab-Register) · E-258 (Datenbeginn) · Pflichtauskünfte E-259, E-260, E-261 · Niveau-Freigabe E-262. *Vorprüfung, kein Maßstab:* Machbarkeitszeile E-265. Register-Schlüssel → P3.
- **ausführbar:** ja, durch dich — Long mit Hebel bei Bitpanda; das System meldet nur (§27.21 Teil A; *kein E-Eintrag*).
- **Heute-Stufe:** nach Messnorm trägt nichts (E-247). REGEL0 läuft unverändert, Stufe → **R** (E-199).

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
- **Marktphase:** Regelwahl aus der langsamen Lage → **hängt an F** (E-256).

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
- **Maximum (Pause-Raten einsetzen)** — erst ab der Kapitulation (Bestätigung), je ⅓ (V18, E-273); weitere ⅓ nur an **weiteren Kapitulationen derselben Zonen-Episode** (E-275); ohne Bestätigung „sidelined“, keine Rest-Regel (E-273); **je Asset** zurück ins eigene (E-274). Vor der Freigabe entstehen keine Pause-Raten (E-272).
- **bereithalten** — **eigene Mail** mit Vorbehalt + Statusseite, höchstens eine je Zonen-Episode; neue Episode erst nach q über 0,50 (E-234, E-235, E-246). Ende von „bereit“: nur Statusseite (V23).
- **einsetzen** — Zusatz der **Wechselmail „Maximum“** + Statusseite, mit Nachfüll-Satz (E-235, E-246); an jeder **weiteren Kapitulation eigene Mail** + Statusseite (E-275, E-276). Kein Betrag (E-233); primär BTC, dann ETH (E-239); verteilt nach Positionen innerhalb der Bänder, Arbeitswerte BTC 50–70 · ETH 20–30 · SOL 10–20 % (E-240, E-241).
- **K1 / K2** — Mail mit Vorbehalt + Statusseite; je Regel höchstens drei je Zyklus, Sammelmail am selben Tag (E-232, E-237). Erlös = **Entnahme**, Tausch in EURCV als Weg (E-270); Bänder in der Mail als Fakt, keine Sperre (V21).
- **Sparplan-Höhen** setzt du; *Lesart* E-274: künftig BTC > ETH > SOL (heute drei gleiche Beträge). In P3 kein Ausgleich über die Raten (V26).

**Mail-Ausnahmen von E-223 in dieser Zeile:** Wechselmail (E-228) · K1/K2 (E-232, erweitert E-237) · „bereithalten“ (E-235) · „einsetzen (weitere Kapitulation)“ als Erweiterung von E-235 (E-276).

**Begleitende Information — Muss** (E-245): Kapitulationsmarken „k von n“, sperren nichts, mitgeschrieben ab Start (E-229) · Pause-Raten samt Stand des Sparplans · q-Stufen als Dollar-Grenzen · Kanal (fremd, im Nachhinein gesetzt; Messkandidat) · Fakt je Asset (E-236) · Bestand je Asset (E-240, E-241) · K1/K2-Status · Bilanz der Episoden in Einheiten (E-243) · Vorbehalt je Hinweis.

**Vorbedingungen P3** (E-245, *Folgerung, vom Nutzer nicht eigens entschieden*): Coin-Metrics-Bedingungen · lange Tagesreihen am NB in eigener Datei. *(Nicht verwechseln mit den Vorgaben V1/V2 aus §27.30.)*

---

## 4. Spot Alt

**Für die ganze Zeile** (Vorgaben §27.30 Teil A, gelten)
- **Geltung:** alle Krypto-Bestände außer BTC/ETH/SOL.
- **Klassen:** H · M · S nach Abbau (Spot-B4); geurteilt gepoolt, je Klasse Auskunft (E-222, V1).
- **Ziel-Stufe:** Signal in allen vier Spalten (V3).
- **Muss/Soll/Kann:** alles **Muss** — Meiden, Einstieg (Rolle K), Führung, Ausstieg, Season-Ampel, Kandidatenliste (V6).
- **Prüfmaßstab:** fester Maßstab je Regeltyp (E-268, PB1); Typ je Regel in der Tabelle unten.
- **ausführbar:** ja, durch dich (Spot bei Bitpanda); je Bestand vor dem Bau als Fakt prüfen (V7).
- **Marktphase:** Regelwahl aus der Kryptophase → **hängt an F**; Abbau ohne Regimeschalter; Mitnahme-Stufe je Phase nur Auskunft (V10).
- **Umsetzung:** neue Spot-Regeln erst, wenn der Hebel trägt; B1/B3/B4 und Season-Ampel laufen weiter (V9, E-169 F2).
- **Kosten:** nie Urteilsgröße; Kosten der Mitnahme als Information in der Mail (V8, E-100); neue Regeln je Regel bei Freischaltung (E-266).
- **Grundgesamtheit:** vor jeder Querschnittsregel am NB prüfen (V11).
- **Erlös** aus B1/B3/B4 = **Entnahme**; Mail nennt „verkaufen oder in EURCV tauschen“; Steuer beim Abbau in beide Richtungen nur Auskunft; Reinvestition offen, Erlös in BTC als Messidee bei K (V17, E-122, E-270).

**Meiden** — Ziel Signal (V3) · Muss (V6) · Heute nichts; Meiden ist Ziel-Lücke (§27.30, E-267). F2 Börsen-Ereignisse auf der Meideseite → K (V12).

**Einstieg** — Ziel Signal · Muss · **Rolle K: leer, bis eine Lösung funktioniert** (V4); Kandidatenliste geordnet (V4, V6). **Season-Ampel-Mail:** Heute-Stufe Bewertung (E-124); Mail nur beim Wechsel in eine Stufe mit Handlung — Ausnahme nach dem Muster E-228 (V5). Einstieg ist Ziel-Lücke (E-264).

**Führung / Ausstieg** (Verkauf oder Abbau eines Bestands, E-224)
- **Spot-B1 Mitnahme ×3** — Signal (Altbefund) · Typ lang-wann (E-267, E-268).
- **Spot-B4 Abbau unteres Fünftel** — Signal (Altbefund) · Typ lang-welches (E-267, E-268).
- **Spot-B3 Upbit-Verkauf** — Signal (Altbefund, selten) · Typ selten (E-267, E-268, V2).
- Dazu gehört der Satz *„nach eigenem Vorab-Messplan Okt. 2026, nicht nach Messnorm“* (E-267). **Nachprüfung P3**, zuerst reproduziert (R-R11); B1/B4 danach „Signal (lang, in Bewährung)“, nach Test „Signal (lang)“ (E-267, E-269). Hält ein Altbefund nicht: Vorlage, nicht automatisch.
- *Lesart:* B1/B4 in Führung (E-102, E-224), B3 in Ausstieg (V2). Führung/Ausstieg bleiben Ziel-Lücken bis P3 (E-267).

**Vorgemerkt bei K** (V12): W-XI (Trendzustand, E-193) · W-XV · F2. **Messplan P3:** Zeitfrage je Asset im Altcoin-Querschnitt (E-241, V28).

---

## 5. Multiasset (Platzhalter)

- **Klassen:** Aktien · ETF · Rohstoffe/Metalle — Schema `config.py` (E-222).
- **Inhalt und alle fünf Angaben:** offen → **E** (G21, E-169 F3, E-221).

---

## 6. Quer

### 6.1 Ereignis
- Auslösertyp quer, keine Zeile (E-221): Spot Alt B3 (E-103) · Hebel Makro-Termine FOMC/CPI (E-220).
- **Maßstab je Zeile:** Spot Kern E-242 · Spot Alt Typ „selten“ (E-268) · Hebel: eine Ereignis- oder Meide-Regel darf ein längeres, vorab festgelegtes Fenster haben (E-225); eine eigene Ereignis-Stufe für den Hebel wäre eine eigene Frage (E-257).
- W-XV (Delisting, Futures-Start, Upbit außerhalb der Stichprobe): bei K (V12).

### 6.2 Risiko
- **Platz „Risiko quer“** nimmt Kapitalschutz S-5 auf; **füllen darf ihn nur eine Regel, die nach ihrem Maßstab trägt** (E-271, KS4).
- Kandidaten: Hebel **W-IV** (Betrieb braucht Änderung von F-B → F; E-196) · Spot **keiner** — eine Drawdown-Regel wäre K, gemessen gegen Halten mit Entnahme und gegen die Bodenlogik (E-271).
- **Z-3 Drawdown-Notbremse:** Muss (V15); bleibt Alarm, unverändert (E-210, E-271). Offene Spannung: Alarm ohne Handlung gegen *„jede Mail eine Handlung“* (E-271). Ein Kursverlust allein löst nichts aus.
- **Fakten-Zusatz der Z-3-Mail** (Anteile je Zeile, offener Hebel, EURCV-Anteil, Tauschweg, Lagebild M): Bau P3 (E-271).
- **Vermerk NB-Bündel/P3:** `config.yaml` führt S-5 unter `strategien` als `aktiv: true` und reicht die Namen an die alte KI-Analyse (E-271).

### 6.3 Phasenbild und Dashboard (V13, V14)
- **Phasenbild aller Zeilen:** Inhalt und Stufe in N, Darstellung in O (V13). Kryptophase + Makrolage = **Information, Muss** (V13); Zusätze Volatilitätsregime, Breite, Dominanz, Kopplung BTC–Nasdaq = Kann (E-220, V13). Definition „Übergang“ aus M; Regelwahl daraus → F.
- **Nutzer-Eingang „Lage für alle Strategien“** (E-275): wo/wann im Markt, Bärenmarkt-Ausstieg = Übergang der Kryptophase (E-220), Krisen und QE einordnen → M und F; nichts entschieden.
- **Mindestziel Dashboard mit Mail, mit und ohne LLM:** Muss (V14, E-197). Befund-Karte und Rückblick tragen die Bewertung, das LLM bereitet auf und urteilt nicht (E-187). Form und Gerät → O.

---

## 7. Vermerke „hängt an F“ (E-263)

- Hebel Long und Short: Regelwahl aus der langsamen Lage (E-220, E-249, E-256).
- Risiko quer: Anwendung von W-IV braucht eine Änderung von F-B (E-196, E-271).
- Spot Alt: Regelwahl aus der Kryptophase (V10).
- Phasenbild: ob Kryptophase/Makrolage Regeln wählen dürfen (E-220, V13).
- Marktlage-Ideen aus M: ihre Stelle in K hängt an F (E-264).
- Spannung *„ob die Lage es zulässt“* gegen F-B *„kein Deckel aus Markt oder Makro“* — je Strategie verschieden (E-275).
- **Entfallen:** Pause-Maß Spot Kern (E-272); *Lesart* auch die Wiederaufnahme-Schwelle.

---

## 8. Offen — mit Ort

- **R:** REGEL0-Stufe samt Signalmail-Zeilen, Korrekturmail, 24-h- und 72-h-Erinnerung, Bewährung REGEL0 (E-248, E-249).
- **K:** Regeln für die Hebel-Plätze (E-249, E-256) · Short-Regeln eigens (E-253) · Querschnitts-Fünftel als Sperre (E-264) · Inhalt BTC-Vollausstieg (V24) · Reinvestition (V25, E-270) · Spot-Alt-Einstieg Rolle K (V4) · W-XI/W-XV/F2 (V12) · Spot-Schutzregel (E-271).
- **P3 (Messplan):** Messanlage, Daten, Selbsttest, Nullwelten (E-242, E-243) · Pause- und Wiederaufnahme-Schwelle (E-272) · Schwelle der Fehlhinweise „bereithalten“ (E-244) · Rest der Drittel in der nächsten Episode (E-275) · W-XII (E-247) · Fenster-Abgleich E-262/E-266 · Nachprüfung Spot-B1/-B3/-B4 (E-267) · Zeitfrage je Asset Spot Alt (E-241, V28) · Register-Schlüssel aller Prüfmaßstäbe (E-257, E-268).
- **Bau:** `nur_short` (E-256) · Ziehungsmenge der Zufallslisten, Schalter je Asset für Short (E-260, E-253) · Startzustand K1/K2/„bereithalten“, q Tag oder Vortag (E-245, E-246) · Sammelmails · Restverteilung (E-241) · Plan-Führung (E-248).
- **vor Betrieb:** Bandzahlen, harte Grenze oder Toleranz, ob 70/20/10 Ziel bleibt (V27, E-241).
- **eigene Frage, nicht gestellt:** Kapitulationsmarken als Bedingung (E-244) · *„Maximum gilt fort“* bleibt Annahme (E-235, E-276).
- **Nicht eigens gesetzt:** Ziel-/Heute-Stufe und Maßstab von Season-Ampel und Kandidatenliste über V3/E-124 hinaus · Stufe von Z-3 und Fakten-Zusatz (nur Muss, V15).
- **E:** Multiasset (E-221). **M / F:** Lagebild, Übergang (Bärenmarkt-Ausstieg), QE und Krisen (E-275).

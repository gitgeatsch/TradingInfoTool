# Voranalyse O — Oberfläche: Dashboard am Handy, Mail, Darstellung (17.12.2026)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md). Vorgänger: [`Voranalyse_F_Regelwahl_16_12.md`](Voranalyse_F_Regelwahl_16_12.md) (F abgeschlossen, E-289). Nachfolger: Block IK (E-290), Literatur [`Recherche_LLM_Einsatz_17_12.md`](Recherche_LLM_Einsatz_17_12.md).

> **Stand:** Fassung 2 nach Regelprüfung (17.12.); OB1–OB15 entschieden bzw. vorgegeben bis 18.12. (E-291–E-302, §8.5). Kein Bau (E-216), nur Recherche, Abstimmung und Ansicht als Entwurf.

## 0. Auftrag

- **Scheideweg §27.2, Zeile O:** *„Form: Statusseite wie heute · Web-App vom NB über Tailscale (am Handy wie eine App, kostenfrei) · native App ·
  Mail allein · Messenger-Bot (Bedingungen zu prüfen) — je Aufwand, Kosten 0, Sicherheit“*. Form: Recherche + Abstimmung + Ansicht als Entwurf.
  Ändert die Antwort: **ja**, denn *„eine Handy-Oberfläche verlangt einen sauberen Datenteil, der heute in GUI, Statusseite und Mails verstreut ist“*.
- **Nutzerhaltung 29.11.:** *„das Dashboard wäre nach meinen Vorstellungen zukünftig als Mobile app am handy die bessere Lösung für mich“*.
- **Nutzer 17.12.:** *„weiter mit O“*.

## 1. Bestand

| Teil | heute | Quelle |
|---|---|---|
| Statusseite | `remote/server.py` + `remote/status.py` (Flask, `0.0.0.0:8765`, HTTP), erreichbar über Tailscale; Token im Handy-Lesezeichen; Status + 4 Aktionen | Regelwerksmanual §13, Tailscale-Setup-Anleitung (Android, Play Store) |
| Mail | Handlungsmails, Alarm (Z-3), Zusätze; Ort nach E-223; Versand über Gmail-SMTP (`api/email_notify.py`), also **im Klartext beim Mailanbieter** | E-223, V31 |
| GUI | tkinter am NB, mit Eingaben (Bestand, Watchlist, Schalter, Positionsgröße) | Projektstruktur, E-44, E-249 |
| **Bestehendes Dashboard-Schema** | Gesamtplan §4.0 „Stufe I Dashboard“ · `Voranalyse_Dashboard_LLM_28_10.md` (I1–I3, Aufgaben A1–A6, Prinzipien P1–P9) · `Bauplan_Dashboard_A3_A4_28_10.md` · `Voranalyse_G19_Dashboard_Bau_07_11.md` (Karte Asset-Lage, B2/B4 gebaut, Schalter `asset_lage_aktiv`) · E-188 (Landkarte statt Strang-Raster) | dort |
| Muss aus N | **Dashboard mit Mail, mit und ohne LLM** (V14, E-197): Befund-Karte (Stufe A) und Rückblick (B) tragen die Bewertung, das LLM (C) kommt hinzu (E-187); Phasenbild aller Zeilen (V13) | Leistungsliste §6.3 |
| aus F | Lage-Mail A-a + Kumulation (E-289), Alarm sofort, Termine als Vorschau; Gestaltung, Bündelungszeit, Reihenfolge → O | E-288, E-289 |

## 2. Die Punkte von O (Vorsilbe OB, weil O1–O12, P1–P8 schon vergeben sind)

Abgeleitet aus: §27.2 Zeile O · allen Verweisen „→ O“ in N und F · allen Entscheidungen E-220 bis E-289, die etwas **auf die Statusseite** legen
(Suche 17.12.: **32 Einträge**, Liste in OB4) · dem Bestand (§1).

| # | Punkt | Art |
|---|---|---|
| OB1 | **Form und Gerät** des Dashboards | ✔ native Android-App mit Flutter (E-291, §3.7) |
| OB2 | **Benachrichtigung am Handy** (Mail, Push, Klingel) | ✔ FCM nur Klingel + Tunnel für Inhalte (E-291/E-292, §3.8) |
| OB3 | **Gliederung** des Dashboards: Bereiche und Reihenfolge — Lage/Phasenbild (V13), Makrolage je Region und global (E-277), Wirkungsbild je Markt, Lage-Ereignisse + Auswirkung (E-288), **Potential je Asset im Vergleich samt Bewertungsgründen** (übergeordnetes Ziel, Regel 3), Signale je Strategie, Bestand/Risiko, Termine, Systemzustand | Inhalt aus N/F vorgegeben; Reihenfolge = Entwurf OB10 |
| OB4 | **„Statusseite“ in den Entscheidungen = Dashboard aus OB1.** Inventar der 32 Einträge, die dort etwas zeigen: E-223, E-224 (Meiden als Zusatz), E-227, E-228/E-229/E-232–E-237 (Spot Kern: bereithalten/einsetzen, K1/K2, Zone), E-242, E-245 (Kapitulationsmarken „k von n“, Pause-Raten, q-Stufen, Episodenbilanz), E-246, E-248/E-255 (H15), E-249, E-252 (Short nur auf Abruf, Umschalter „alle“), E-254, E-256/E-269 (Bewährungsstand), E-259–E-261 (Pflichtauskünfte), E-267, E-272 („q-Pause wäre jetzt aktiv“), E-276, E-277, E-278, E-283, E-284, E-286; dazu V23, V29 (Season-Ampel), V30 (Kandidatenliste), E-282 (Anzeige „Lücke“); **nachgetragen 17.12.** (Suche „Statusseite | Phasenbild | Dashboard | Anzeige“): E-220, E-221, E-279 („20-Tage-Rendite −x %, y σ“), E-288 (Phasenbild immer, Liquiditätsaussicht), E-289 (Kumulation); Zuordnung je Eintrag in §4.3 | fachlich vorgegeben (bereits entschieden) |
| OB5 | **Kennzeichnung und Pflichtangaben** quer über alle Bereiche: Ziel- und Heute-Stufe · gekennzeichnete Signal-Stufen (Ereignis, Altbefund, „lang, in Bewährung“) · Vorbehalt · „ungeprüft“ beim LLM-Teil (E-187) · „gesehen am (Verblindung)“ (E-288; nicht als Lesebestätigung, die heißt „gelesen“) · Pflichtauskünfte **neben jedem Hebel-Urteil** (MFE/MAE samt Nullwelt, Notebook-Liste gegen Zufall, d je Arm, „kippt“; E-259–E-261, nicht in der Mail) · „gemessen bis“, Fallzahl bzw. „zu wenige Fälle“ (E-286) · „unterdrückt wegen …“ · „Stand der Regel“ je Strategie · „bekannt am“ und Zeitstempel (E-281) · Quellenangaben (CoinGecko, Fear & Greed, Coin Metrics) | fachlich vorgegeben |
| OB6 | **Schichten**: jeder Bereich ist **vollständig auch ohne LLM** (V14, E-187); Einordnung je Bereich als eigener Platz, Inhalt aus Block **IK** (E-290) | fachlich vorgegeben |
| OB7 | **Mail-Gestaltung**: Handlungsmail mit Zusätzen, Lage-Mail, Alarm; **Kennung im Betreff je Mailart** (z. B. [ALARM], [LAGE], [SIGNAL] — *abgelöst durch §5.2: ALARM · HANDLUNG · LAGE · SYSTEM · ENTWARNUNG*); Bündelungszeit; Reihenfolge; kein Doppelversand | ✔ Mail-Gestaltung §5 (E-295, OB7-S = S-c) |
| OB8 | **Zugang und Sicherheit** | vorgegeben, ein Fakt offen (§3.3) |
| OB9 | **Datenteil**: Daten getrennt von der Anzeige, eine Schnittstelle für Handy, Mail und GUI | fachlich vorgegeben (§27.2); Übernahme von Bestehendem → P3 |
| OB10 | **Ansicht als Entwurf** (Mockup) | ✔ Probeansicht mit Beispieldaten (privates Artefakt); Reihenfolge endgültig im Bau |
| OB11 | **Eingaben und Schalter** (heute GUI): Bestand eintragen, Watchlist übernehmen, `hebel_richtung_modus`, Hebel-Schalter je Asset, Positionsgröße mit anpassbaren Werten (E-44/E-249) — Inventar, bevor über die GUI entschieden wird | ✔ OB11 abgeschlossen: W-a (E-296), A-ja (E-297), §6 |
| OB12 | **Desktop-GUI und Desktop-Benachrichtigung** (CLAUDE.md-Anforderung): Zukunft → P3, Rücksprache vor jedem Entfernen | ✔ D-a Web-App/PWA mit FCM-Web-Push (E-298), Abnahme-Schwellen G-a (E-299), §7 |
| OB13 | **Systemzustand**: „Stand vor x min“ an jedem Bereich (Pflicht); Meldung, wenn das NB selbst ausfällt (Push und Mail kommen beide vom NB) | ✔ Wächter-Skript (E-300), Fernzugang Chrome Remote Desktop (E-301), Autostart bei Anmeldung (E-302), §8; Fakten K-OB13-1 |
| OB14 | **Ort des Lage-Dashboards** (§4.6) | ✔ eigener Reiter „Lage“ (E-293) |
| OB15 | **Bedeutung der Farben** (§4.6) | ✔ Farbe = Bewertung je Strategie (E-294) |

## 3. OB1 Form und Gerät, OB2 Benachrichtigung — Recherche 17.12.

### 3.1 Was im Code schon steckt (geprüft)

- `GET /` und `GET /api/status` (JSON, 53 Teilfunktionen mit Cache in `status.py`).
- POST `refresh-prices`, `marktscan`, `reset-lock`, `restart-app`.
- Ein Token wird für **jede** Route geprüft (`before_request`, Header `X-Access-Token` oder `?token=`).
- HTTP auf `0.0.0.0:8765`.
- Seite fragt alle 5 s ab.
- **Kein Manifest, kein Service Worker.**
- Daten und Anzeige sind damit **trennbar**. Ob Bestehendes übernommen wird, entscheidet P3 (E-206).

### 3.2 Vergleich (Quellen: Recherche 17.12., u. a. tailscale.com/kb/1153, /kb/1312, docs.ntfy.sh, telegram.org/tos/bot-developers, RFC 8291)

| Form | Kosten | Aufwand | Datenweg | Push | unterwegs | Haken |
|---|---|---|---|---|---|---|
| a Statusseite wie heute | 0 | 0 | im Tailnet | nein | nur mit Tailscale | kein Push, HTTP, Token in der URL |
| **b Web-App (PWA) über `tailscale serve`** | 0 | ~2–3 Sitzungen | im Tailnet; HTTPS-Zertifikat in öffentlichen CT-Protokollen (**Geräte- und Tailnet-Name sichtbar**) | ja (Web Push) | letzter Stand offline, frisch nur mit Tailscale | Manifest/Service Worker nicht hinter dem Token; unbeaufsichtigter Betrieb unter Windows am NB zu prüfen |
| c native App Android | Sideload 0 / Play 25 $ | ~6–10 Sitzungen | wie b | ja, zuverlässiger; Widgets | ja | Mehraufwand ohne Mehrleistung im Muss; ab 2027 Entwicklerprüfung |
| c native App iOS | Mac + wohl 99 $/Jahr | hoch | wie b | nur bezahlt | ja | **kostet** |
| d Mail allein | 0 (läuft) | 0 | Gmail, Klartext | Gmail-App sofort, ohne VPN | ja | **kein Dashboard** |
| e Telegram-/Signal-Bot | 0 | ~1–3 | Telegram liest mit / Signal ohne offizielle Schnittstelle | ja | ja | **kein Dashboard** |
| g öffentlicher Zugang (Tailscale Funnel, Cloudflare Tunnel) | 0 | ~1 | öffentlich erreichbar; bei Cloudflare liest ein Dritter mit | – | ja, ohne VPN | **öffentliche Angriffsfläche bei vorhandenen Schreibaktionen** |

### 3.3 Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. **OB1 = b, Web-App (PWA) über Tailscale.**
   - Gründe: Sie ist die einzige Form, die „wie eine App am Handy“ (29.11.) **und** das Muss „Dashboard“ (V14) bei Kosten 0 erfüllt, ohne öffentliche
     Angriffsfläche.
   - Es scheiden aus:
     - d und e: kein Dashboard, nur Kanal;
     - iOS nativ: kostet;
     - Android nativ: Mehraufwand ohne Mehrleistung im Muss (Widgets wären Kann);
     - g: öffentlich erreichbar mit Schreibaktionen.
   - a ist die Vorstufe von b, keine eigene Wahl.
2. **Mail bleibt** Kanal für Handlungen, Lage-Mail, Alarm und Archiv. **Push ist immer Zusatz** zur Mail und ersetzt sie nie (Z-3 geschützt RG-6). Es gibt
   **nie mehr per Push als per Mail**.
3. **Kennung im Betreff je Mailart** ([ALARM], [LAGE], [SIGNAL] … — *abgelöst durch §5.2*). Damit kannst du am Handy je Art einen eigenen Ton einstellen, ohne Bau eines Push-Wegs
   (Bau P3, klein).
4. **Sicherheit beim Bau (P3):**
   - neutraler Gerätename **und** ein nicht persönlicher Tailnet-Name, vor HTTPS;
   - Port 8765 danach nur an `127.0.0.1`, Zugang nur über `tailscale serve`;
   - Token aus der URL in einen Cookie mit Schutz der POST-Aktionen (`SameSite=Strict` bzw. Header), danach **neues Token**;
   - Alternative: Identitäts-Header von `tailscale serve` + ACL nur für Handy und Desktop.
5. **Offener Fakt:** Ist die Statusseite heute auch aus dem **WLAN/LAN** erreichbar (HTTP, Token im Klartext)? Eingetragen als manuelle Kontrolle
   **K-O-1** in `nb_kontrollen.yaml`. Wenn ja, kommt die Frage, ob die Bindung schon im nächsten NB-Bündel geändert wird oder erst in P3 (E-206: kein
   Altcode-Aufräumen vor P3). Jetzt keine Betriebsänderung.
6. **Aktionen am Handy:** die vier von heute bleiben. Neue Aktionen nur auf eigene Frage. Kein Handel über das System (V33).
7. **Desktop-GUI** bleibt bis P3, Rücksprache vor jedem Entfernen (OB11, OB12).

### 3.4 Deine Entscheidung — OB2: Was soll dich am Handy außer der Mail sofort erreichen?

Ausgangslage:
- Die Mail kommt am Android über die Gmail-App **schon sofort und ohne VPN** an.
- Mit der Kennung im Betreff (3.3 Nr. 3) bekommt jede Mailart ihren eigenen Ton.
- Die Frage ist nur, ob **zusätzlich** ein Push-Weg gebaut wird.

| Option | was | Auswirkung |
|---|---|---|
| **PU-a Mail mit Kennung, kein eigener Push** *(Empfehlung)* | Alarm, Lage und Signal kommen als Mail mit eigenem Ton je Kennung | **nichts weiter zu bauen**, kein weiterer Dritter, wirkt sofort nach dem Bau der Kennung. Die Web-App ist zum Nachsehen da, nicht zum Benachrichtigen |
| PU-b Web Push aus der Web-App (Bau P3) | Benachrichtigung direkt aus der Web-App, Tippen öffnet den Bereich | alles in **einer App**, Sprung direkt in den Bereich. Läuft über Google FCM (Inhalt verschlüsselt), ~1 Sitzung zusätzlich in P3, VAPID-Schlüssel |
| PU-c ntfy selbst gehostet | eigene Push-App, Server am NB | kein Dritter, aber nur bei laufendem Tailscale, Hintergrunddienst kostet Akku, zweite App |
| PU-d Klingel ohne Inhalt (ntfy.sh oder Telegram) | nur „neue Meldung, siehe Dashboard“ | ohne VPN, kein Inhalt beim Dritten, aber ein Dienst mehr und keine Information in der Nachricht |

**Empfehlung PU-a**, weil:
- die Mail schon sofort ankommt und mit eigenem Ton je Art den Alarm vom Rest trennt;
- es keinen zweiten Weg zu bauen und zu warten gibt;
- „nie mehr als die Mail“ automatisch erfüllt ist.

PU-b bleibt als **Kann** beim Bau der Web-App offen, falls du später direkt in die App springen willst.

**Annahme zum Widerspruch:** Das Handy ist Android mit Google-Diensten (Installation über Play Store laut Tailscale-Anleitung), und die Mails liest du in
der Gmail-App. Liest du sie in einer anderen App, sag es: dann prüfe ich dort den Ton je Absender oder Betreff.

## 3.5 Nutzer-Eingang 17.12. und Fassung 3 von OB1/OB2

> *„nein ich nutze gmail nur nebenbei, ist nicht mein Hauptaccount. Meine Ursprüngliche Idee ziehlt auf eine komfortable Android App ab wo die
> unterschiedlichen Bereiche und Dateils ersichtlich sind. Die Webseite (Statusseite) ist heute bereits überladen und der Aufbau passt nicht zur Struktur.
> Sollte eine Android App zu aufwändig sein bzw. höhere Anforderungen haben müssen wir eine Alternative suchen. Eigentlich will ich eine all in One
> Lösung - App am Handy - verbindung mit dem NB - am besten über eigenen Tunnel ohne zusatzsoftware - du erstellst einen eigenen VPN Tunnel für die
> Anwendung. Was sagt der Experte?“*

**Folgen:**
- §3.3 Nr. 1 („OB1 = Web-App fachlich vorgegeben“) ist **abgelöst**. Ein Grund, die native App auszuschließen, war „keine Mehrleistung im Muss“. Dein Ziel
  „komfortable App, All-in-One“ ist aber eine Anforderung, und die erfüllt die native App besser. OB1 ist damit eine **echte Wahl**.
- PU-a (Mail mit Kennung) entfällt als Empfehlung, weil Gmail nicht dein Hauptkonto ist. **OB2** hängt jetzt an OB1 und kommt danach.

**Faktenprüfung 17.12.** (Quellen: developer.android.com/develop/connectivity/vpn, tailscale.com/docs/features/tsnet, github.com/WireGuard/wireguard-android,
developer.android.com/developer-verification/guides, firebase.google.com/pricing, docs.ntfy.sh):

| Frage | Befund |
|---|---|
| eigener VPN-Tunnel in der App | Android erlaubt **eine** aktive VPN-App je Profil. Ein eigener VpnService (auch WireGuard) schaltet Tailscale ab |
| eigenes Tunnel- bzw. Kryptoprotokoll | fachlicher Konsens dagegen (Schneier: *„Don't roll your own anything if you can help it“*) |
| direkter WireGuard ohne Vermittler | braucht Portweiterleitung am Router, öffentliche IP und DynDNS. Bei CGNAT/DS-Lite unmöglich ohne kostenpflichtigen Relay. Am NB wäre wieder ein Zusatzdienst nötig |
| Tunnel **in die App eingebettet** (tsnet, ohne Tailscale-App am Handy, ohne VPN-Platz) | technisch möglich, auf Android aber **nur inoffiziell**: Community-Paket für Flutter, vor Version 1.0, ein Entwickler. Tailscale-Konto und -Dienst am NB bleiben |
| Entwicklerprüfung 2027 | kein Hindernis: Installation per ADB/Android Studio bleibt ausgenommen; kostenloses Konto für begrenzte Verteilung |
| Push ohne Gmail | FCM kostenlos (Google-Konto + Play-Dienste, **kein** Gmail-Postfach nötig), oder ntfy/UnifiedPush selbst betrieben (kein Google, etwas Akku) |
| Aufwand (Schätzung, nicht belegt) | Web-App 3–6 Sitzungen · Flutter 8–14 · Kotlin 8–15 · Python (BeeWare/Kivy) 10–20, Build-Risiko · eingebetteter Tunnel +5–10 plus Pflege |
| Werkzeuge | Android Studio, SDK, Flutter kostenfrei am Desktop |

### 3.6 Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. **Kein selbst gebauter Tunnel.**
   - Ein eigenes Protokoll ist ein Sicherheitsrisiko ohne Gewinn.
   - Ein eigener VPN-Tunnel in der App würde Tailscale am Handy verdrängen.
   - Ein direkter WireGuard-Zugang hängt an Router, öffentlicher IP und Zusatzdienst am NB.
2. **Die Verbindung bleibt Tailscale** (WireGuard darunter, kostenfrei, offiziell, funktioniert hinter jedem Anschluss). Der Weg dorthin in zwei Stufen:
   - **Stufe 1:** Die App spricht über die vorhandene Tailscale-App mit dem NB. Tailscale läuft im Hintergrund dauerhaft und ist für dich unsichtbar.
   - **Stufe 2 (Kann, später):** Der Tunnel kommt **in die App selbst** (eingebettetes Tailscale), dann entfällt die Tailscale-App am Handy. Das kommt erst,
     wenn das Paket stabil ist (Version 1.0 oder offiziell) und ein eigener Dauertest am Handy hält.
3. **Die Ursache für „überladen, Aufbau passt nicht“ ist die Struktur, nicht die Technik.** Deshalb gilt für jede Form dieselbe Gliederung:
   - **Übersicht** (je Bereich eine Kachel mit Zustandsfarbe, „Stand vor x min“);
   - **Bereich** (OB3/OB4);
   - **Detail** (Begründung, Fallzahl, Kennzeichnung OB5).

   Die Gliederung wird in O als **Entwurf** (OB10) abgestimmt, bevor etwas gebaut wird.
4. **Bau erst in P3** (E-216, E-206). In O werden nur Form, Gliederung und Entwurf festgelegt.
5. **Mail bleibt** als Archiv und Rückfall, auch für Z-3 (RG-6). Der Hauptkanal für Benachrichtigungen wird die App (OB2 nach OB1). Ob die Mails an ein
   anderes Postfach gehen, kannst du jederzeit sagen; das ist eine Einstellung, kein Bau.
6. **Wenn native App:** Werkzeug **Flutter**. Gründe:
   - Es ist das einzige Rahmenwerk mit einem fertigen Weg zu Stufe 2 (eingebetteter Tunnel).
   - Aufwand wie Kotlin.
   - Kostenfrei am Desktop.

   Python-Apps (BeeWare/Kivy) scheiden aus: höchstes Build-Risiko, weniger Komfort.

### 3.7 Deine Entscheidung — OB1: Native Android-App oder Web-App?

| Option | was | Auswirkung |
|---|---|---|
| **A-nat Native Android-App (Flutter)** *(Empfehlung)* | eigene App mit Übersicht → Bereich → Detail, eigene Benachrichtigungen, später Tunnel eingebaut | trifft dein Ziel **komfortable All-in-One-App** am besten: echte App-Bedienung, zuverlässige Benachrichtigungen, Widgets möglich, Stufe 2 ohne Tailscale-App erreichbar. Kosten 0. Aufwand **~8–14 Sitzungen in P3** (Web-App 3–6), dazu Pflege bei Android-Updates. Installation per Kabel/ADB vom Desktop |
| A-web Web-App (PWA) über Tailscale | Seite als App auf dem Startbildschirm, neu gegliedert | **halber Aufwand**, keine Werkzeugkette, Änderungen sofort ohne Neuinstallation. Läuft aber im Browser: weniger Komfort, Benachrichtigungen schwächer, Stufe 2 (Tunnel in der App) **nicht möglich**, die Tailscale-App bleibt immer |

**Empfehlung A-nat**, weil:
- dein Ziel ausdrücklich Komfort und All-in-One ist und nur die native App beides erreicht;
- der Mehraufwand (~5–8 Sitzungen) einmalig in P3 anfällt;
- es keine höheren Anforderungen gibt: Kosten 0, keine Entwicklerprüfung für die eigene Installation, Werkzeuge am Desktop vorhanden.

Die Web-App bleibt die Rückfall-Lösung, falls der Bau in P3 hakt; Datenteil und Gliederung sind dieselben.

**✔ Entschieden 17.12.: A-nat, native Android-App mit Flutter (E-291).**

## 3.8 OB2 — Benachrichtigung in der App

**Ausgangslage:**
- Eine Benachrichtigung muss das Handy auch erreichen, wenn die App geschlossen ist. Dafür gibt es zwei Wege:
  - Ein Dienst schickt sie zu (Google FCM).
  - Die App hält selbst eine Verbindung zum NB offen.
- Gmail scheidet als Hauptkanal aus (Nebenkonto).

### Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. **Was eine Benachrichtigung enthält:** nur **Art und Kurztitel** (z. B. „ALARM Drawdown“, „LAGE Schock USA“, „SIGNAL Hebel BTC“; *Kennungen seit §5.2: ALARM · HANDLUNG · LAGE · SYSTEM · ENTWARNUNG*). **Keine Bestände,
   keine Beträge.** Die Details lädt die App beim Öffnen über den Tunnel. Grund: Datensparsamkeit, denn bei jedem Zustelldienst sieht ein Dritter
   zumindest die Nachricht.
2. **Was benachrichtigt:** genau das, was nach E-223/E-288/E-289 eine Mail bekommt. Nie mehr; Kennung je Art, damit du je Art Ton und Wichtigkeit am Handy
   einstellen kannst.
3. Die **Mail bleibt parallel** als Archiv und Rückfall.
4. **Bau in P3.**

### Deine Entscheidung — OB2: Über welchen Weg kommt die Benachrichtigung?

| Option | was | Auswirkung |
|---|---|---|
| **N-fcm Google FCM** *(Empfehlung)* | das NB schickt an Google, Google stellt zu | kommt **immer** an, auch wenn Tailscale gerade aus ist oder das Handy schläft. **Kein Akkuverbrauch**. Braucht ein Google-Konto für ein kostenloses Firebase-Projekt (nicht Gmail als Postfach) und die Play-Dienste am Handy. Google sieht Art und Kurztitel, sonst nichts |
| N-eigen Eigener Weg ohne Google | die App hält über Tailscale eine Verbindung zum NB (Prinzip ntfy/UnifiedPush) | **kein Dritter**. Kommt aber nur an, solange Tailscale am Handy verbunden ist. Braucht einen Dauerdienst mit ständiger Anzeige in der Statusleiste und kostet etwas Akku. Ein Alarm kann verloren gehen, wenn die Verbindung gerade weg ist |
| N-beide | FCM für die Zustellung, eigener Weg zusätzlich | doppelte Sicherheit, doppelter Bau und Pflege |

**Empfehlung N-fcm**, weil:
- der kritische Fall (sofortiger Alarm) **immer** ankommen muss, unabhängig davon, ob der Tunnel gerade steht;
- der Inhalt durch Punkt 1 auf Art und Kurztitel begrenzt ist;
- es keinen Akku kostet und keine Daueranzeige braucht.

**✔ Entschieden 17.12.: N-fcm, Google FCM (E-292).**

## 3.9 Nutzerfrage 17.12.: Sofort sichtbar, Asset-Daten, Einstellungen — reicht FCM, oder braucht es eine direkte Verbindung?

> *„wichtig wäre für mich dass die Dashboard informationen und Änderungen sofort in der App ersichtlich sind - ergänzend bzw. offen ist für mich wie sehe
> ich die Daten meiner Assets und welche Einstellungen kann ich vornehmen ist das über FCM abbildbar bzw. benötigen wir hier eine direkte Verbindung?“*

**Einordnung (fachlich, keine Entscheidung):**

| Aufgabe | über FCM? | Weg |
|---|---|---|
| **Klingel**: „es gibt etwas Neues“ bei geschlossener App | ja, dafür ist FCM da | FCM (E-292) |
| **Dashboard-Inhalt** (Kacheln, Bereiche, Details) | **nein**. FCM trägt höchstens ~4 KB je Nachricht, hat keine verlässliche Reihenfolge und ist kein Datenkanal. Zudem sähe Google sonst die Inhalte (gegen E-292) | **direkte Verbindung App ↔ NB über den Tunnel** |
| **Daten deiner Assets** (Bestand frei + gestakt, Wert, Ergebnis, offene Hebel, Lage und Potential je Asset) | **nein** | direkte Verbindung |
| **Einstellungen ändern** | **nein**. FCM geht nur vom Server zum Handy, nicht zurück | direkte Verbindung, mit Schutz (siehe unten) |

**Folge — so wird „sofort sichtbar“ erreicht:**
- **App offen:** Die App hält über den Tunnel eine Live-Verbindung zum NB (Server meldet jede Änderung sofort, z. B. Server-Sent Events oder WebSocket).
  Änderungen erscheinen **innerhalb von Sekunden** ohne Neuladen.
- **App geschlossen:** Das NB schickt bei jeder Mail-würdigen Änderung eine FCM-Klingel (Art + Kurztitel). Tippen öffnet die App direkt im Bereich, und
  sie lädt den frischen Stand über den Tunnel.
- **Kein Tunnel** (Tailscale aus oder kein Netz): Die App zeigt den **letzten Stand** mit deutlichem Hinweis „Stand vor x min, keine Verbindung“. Die
  Klingel kommt trotzdem (FCM).
- **Voraussetzung:** Tailscale am Handy ist dauerhaft verbunden (Stufe 1; in Stufe 2 übernimmt das die App selbst).

**Asset-Daten in der App:**
- Kachel „Bestand & Risiko“ → Liste je Asset → **Asset-Detail** mit:
  - Bestand (frei + gestakt) und Wert;
  - Ergebnis zum Schlusskurs (nie „realisiert“);
  - offene Hebel mit H15-Abstand;
  - Lage und Potential des Assets samt Gründen;
  - Signale und Bewährung des Assets.
- Quelle bleibt der Bitpanda-Abgleich am NB. Die App zeigt nur an, sie rechnet nichts selbst (eine Quelle).

**Einstellungen in der App:**
- **Was** einstellbar wird, legt das Inventar OB11 fest. Kandidaten:
  - Watchlist;
  - Bestand von Hand ergänzen;
  - Richtungsschalter und Hebel-Schalter je Asset;
  - Werte der Positionsgröße;
  - Benachrichtigung je Art (Ton/aus);
  - die 4 Aktionen von heute.
- **Fachlich vorgegeben für jede Änderung aus der App:**
  - nur über den Tunnel, mit Anmeldung;
  - **Rückfrage vor dem Speichern** mit Anzeige von alt → neu;
  - Prüfung des Werts am NB (gültiger Bereich);
  - Protokoll (wer, wann, alt, neu) und Rücknahme mit einem Tipp;
  - **kein Handel** über die App (V33).
- Eine Einstellung, die heute in `config.yaml` steht, ist eine **Betriebsänderung**. Die App ändert sie nur über eine dafür gebaute, geprüfte Schnittstelle,
  nie durch freies Bearbeiten der Datei.
- **Welche** Einstellungen die App tatsächlich bekommt, ist eine **spätere Entscheidung je Einstellung** (nach dem Inventar OB11, im Entwurf). → **entschieden in §6 / E-296** (Bestand nicht eintragbar, kommt aus Bitpanda).

## 4. OB3/OB10 — Gliederung der App: Übersicht → Bereich → Detail (Entwurf, Fassung 2 nach Gegenprüfung)

### 4.1 Grundsatz (fachlich vorgegeben, widersprechbar)

- **Jede Ebene beantwortet eine Frage:**
  - Übersicht: *„Gibt es Neues, und wie steht es?“*
  - Bereich: *„Was genau, je Strategie bzw. Asset?“*
  - Detail: *„Warum, wie sicher, seit wann?“*
- **Unten drei Reiter** *(seit E-293 vier: Übersicht · Lage · Assets · Einstellungen)*: **Übersicht** · **Assets** (Liste und Suche, je Asset alles an einem Ort) · **Einstellungen**.
- **Kopfzeile oben** über den Kacheln: **Lage in einer Zeile**, also Kryptophase und Makrolage je Region und global. Das erfüllt deine Entscheidung E-114
  (*„auf der Statusseite als Bereich oben“*). Antippen öffnet Kachel 4 *(seit E-293: den Reiter „Lage“)*.
- **Die Farbe an einer Kachel zeigt nur ihren Zustand:** neue Meldung · veraltet · Fehler. **Nie** ein Urteil über den Markt aus einem Fakt; Zustand,
  Wechselfortschritt und Kursrichtung bekommen keine Wertungsfarbe (E-283 „du gewichtest“; „Fakt, kein Signal“). *Seit E-294:* Eine Wertungsfarbe
  (Grün Chance, Rot Risiko, Grau kein Befund) tragen nur **Bewertungen je Strategie mit Band** — das gilt für Lage und Potential gleich.
  *Nachtrag 17.12. (§4.6, E-294):* Der Wechselfortschritt der Lage ist ein Fakt mit neutralem Füllstand. Wertungsfarbe gibt es nur für eine Bewertung mit Band: Grün = Chance, Rot = Risiko je Strategie, Grau = kein Befund (OB15 = F-a).
- **Jede Kachel** zeigt einen Satz aus dem Code (nicht vom LLM) und „Stand vor x min“.
- **Jedes Detail** zeigt die Kennzeichnung OB5 und einen Platz „Einordnung (ungeprüft)“ aus IK; ohne LLM ist es vollständig (V14).
- **Jeder Inhalt hat genau eine Kachel.** Wo er auch anderswo passt, steht dort ein Verweis.
- Fußzeile „Daten: CoinGecko u. a.“ (Pflichtnennung).

### 4.2 Die 8 Kacheln

| # | Kachel | Frage | Inhalt (Bereich) |
|---|---|---|---|
| 1 | **Meldungen** | Was ist neu? | **alle Mailarten**, je Eintrag Kennung und **Stufe** (Signal · Hinweis mit Vorbehalt · Alarm = Information · Lage). Dazu gehören: Signale; Spot-Kern-Hinweise (aussetzen/aufnehmen, bereithalten/einsetzen, K1/K2); H15; Z-3; EURCV; Lage-Mail A-a und Kumulation; Wechsel der Season-Ampel; Abgleich- und Systemmails; offene Erinnerungen. **Nie** Meiden-Zeilen, **nie** Short. Der Name heißt „Meldungen“, nicht „Jetzt zu tun“, weil Alarm und Lage Information sind (V31, E-286) |
| 2 | **Strategien** | Wie steht jede Strategie? | **Hebel Long:** Stand der Regel, Ziel-/Heute-Stufe, Meiden als Zusatz, Ausführbarkeit; Short nur auf Abruf. **Spot Kern:** Sparplan-Stand, Zone/q-Stufen in Dollar, bereithalten/einsetzen, K1/K2, „q-Pause wäre jetzt aktiv“, Episode, „k von n“, Ende „bereit“, Fakt je Asset. **Spot Alt:** B1/B3/B4 als „Signal (Altbefund)“ mit Vorbehalt; Season-Ampel → Verweis auf 5. **Multiasset** (später) |
| 3 | **Bestand & Risiko** | Was halte ich, wo liegt das Risiko? | Bestand frei + gestakt, Wert; offene Hebel mit H15-Abstand, Ergebnis **zum Schlusskurs**; Drawdown Z-3; EURCV-Anteil; SHORT-Warnung „nicht im Buch“; Auswirkung laufender Lage-Ereignisse **je Assetklasse** als Bewertung; eine Empfehlung nur aus gemessener Regel (E-284) |
| 4 | **Lage** | Wo stehen wir im Markt? | Kryptophase („+x % vom Tief …“), Makrolage je Region und global, Wirkungsbild, Lage-Ereignisse L1–L13 mit Auswirkung je Strategie und Horizont (Information + Bewertung, Fallzahl, „unterdrückt wegen …“), Kumulation, Liquiditätsaussicht, Schock-Anzeige (E-279), Kann-Zusätze (Volatilität, Breite, Dominanz, Kopplung BTC–Nasdaq), **„Lücke“ an Ort und Stelle** (E-282) |
| 5 | **Potential** | Wo ist am meisten zu holen? | Potential je Asset im Vergleich samt Gründen (Heute Bewertung, Ziel Signal), Season-Ampel, Kandidatenliste. **Nie** Hebel-Auswahl oder Hebelgröße (Regel 3); das Hebel-Potential steht im Detail der Regel |
| 6 | **Termine** | Was kommt? | Vorschau aller Regionen und Verfall. Vor Zinsterminen die Markterwartung als Satz, Zahl klein darunter (E-311). Je Termin Information + Bewertung (E-286) und **Stand der Risiko-Regel** (heute trägt keine). Was E-285 zulässt: nur Senken/Schließen laufender Hebel, nur wenn gemessen; kein Meiden, kein Auslöser, nicht Spot |
| 7 | **Bewährung** | Wie gut waren die Signale? | Bewährungsstand monatlich (E-256, E-269), Short-Bewährung als Zusammenfassung, Signalbilanz je Strategie und Asset, Erfolgsmessung |
| 8 | **System** | Läuft alles? | Datenfrische je Quelle, Ausfälle, Jobs, Kontrollen, Kontingente je Verbraucher (CoinGecko, LLM), letzte Fehler, Hinweis zur Short-Freischaltung, die 4 Aktionen, **lesend** die Schalter und Parameter; Meldung bei NB-Ausfall (Wächter-Skript, E-300) |

**Reiter Assets:** Liste aller Assets (Bestand, Watchlist, Kandidaten) mit Suche; je Asset die **Asset-Karte**:
- Bestand und Wert;
- offene Hebel;
- Lage und Potential samt Gründen;
- Signale, Hinweise und Meiden;
- Bewährung.

Das ist die Befund-Karte aus V14/G19 (Stufe A). Die Kacheln 2, 3 und 5 verweisen dorthin.

**Reiter Einstellungen:**
- zuerst **nur lesend** (Schalter, Parameter, Benachrichtigung je Art);
- Benachrichtigung je Art lässt sich am Handy selbst einstellen (Android-Kanäle).
- Ob Bestand, Watchlist, Schalter und Positionsgröße **aus der App schreibbar** werden, entscheidest du je Einstellung nach dem Inventar OB11 (§3.9 Schutzregeln). → **entschieden in §6 / E-296** (Bestand nicht eintragbar, kommt aus Bitpanda).

### 4.3 Zuordnung der Einträge (Gegenprüfung 17.12.)

- **Kachel 2:** E-224, E-227, E-228, E-229, E-232–E-237, E-242 (Wartekosten, nicht entschieden), E-245, E-246, E-252 (Short auf Abruf), E-254
  (Ausführbarkeit), E-267, E-272, E-276, V23.
- **Kachel 3:** E-248, E-255, E-284; Teile von E-249 (H15).
- **Kachel 4:** E-220, E-221, E-277, E-278, E-279, E-283, E-286, E-288, E-289, E-282.
- **Kachel 5:** V29 (verlinkt von 2 und 4), V30.
- **Kachel 6:** Termine aus E-286.
- **Kachel 7:** E-256, E-269; Erfolgsmessung aus E-249.
- **Detail (OB5):** E-259–E-261.
- **Quer (OB5):** E-223, E-245 (Quellenangabe).
- **Einstellungen (lesend):** Schalter und Positionsgröße aus E-249.

**Heutige Karten ohne neue Kachel (Rücksprache vor dem Entfernen, OB12):** Letzter Marktscan · Marktscan-Erfolgsquote · „Stop nachziehen“ (alte Kette,
stillgelegt) · Multi-Asset (ruht). Vorschlag: nach P3 prüfen, ob noch ein Leser da ist.

### 4.4 Grundfunktionen-Inventar (Nutzer 17.12.: *„Prüfe noch einmal ob alle Grundfunktionalitäten und Details z.B. Charts etc berücksichtigt sind“*)

**Quellen des Inventars:**
- GUI `ui/*.py`;
- Statusseite;
- alle Mailarten;
- `CLAUDE.md` (Anforderungen);
- Leistungsliste.

Das Ergebnis: Die meisten Punkte sind abgedeckt; **ergänzt** werden:

| # | Ergänzung | Ort |
|---|---|---|
| 1 | **Kurs-Chart** je Asset: Kerzen; Zeitraum 7 T · 30 T · 90 T · 1 J · Max; Tag/Woche; Indikatoren einzeln zuschaltbar (EMA 20/50/200, Bollinger, RSI 14, MACD 12/26/9, ATR, Unterstützung/Widerstand, Fibonacci); Antippen zeigt den Wert; EUR/USD. Quelle Binance-Kurse, weil die CoinGecko-Historie abgeschaltet ist (E-214) | Asset-Detail |
| 2 | **Signal-Chart** (REGEL0 mit Einstieg), Wochen- und Tageschart wie in der Mail | Detail einer Meldung bzw. eines Signals |
| 3 | **Season-Ampel-Verlauf** 12 Monate | Detail Kachel 5 |
| 4 | **Portfolio-Verlauf** (Wert, Drawdown mit Z-3-Linie); Daten gibt es schon (`portfolio_historie`) | Detail Kachel 3 |
| 5 | **Signal-Historie mit Ausgang** je Asset und je Strategie; **Meldungsarchiv** mit Suche und „gelesen“ | Asset-Detail, Kachel 7, Kachel 1 |
| 6 | **Rückmeldung „umgesetzt?“** und Zuordnung Bestandsänderung → Signal (Anforderung „Signale dem Portfolio zuordnen“) | Meldung und Asset-Karte; schreibbar? → OB11 |
| 7 | **Marktliste (Top-Coins)** als Filter „Markt“ im Reiter Assets: Kurs, 24h %, Marktkapitalisierung, nur Fakt, kein Rang-Urteil (Regel 3) | Reiter Assets |
| 8 | **Sortieren, Filtern, Suchen** in allen Listen (Klasse, Rolle, Bestand, „bei Bitpanda handelbar“; Meldungen nach Art/Stufe; Signale nach Zeitraum) | überall |
| 9 | **Erklärung bei Antippen** (Ersatz für die Mouseover-Hilfen der GUI) | jedes Detail |
| 10 | **Asset neu aufnehmen mit Suche**, bearbeiten, entfernen | Reiter Assets; schreibbar? → OB11 |
| 11 | **Bestand-Export** und Anstoß **„Bitpanda-Abgleich“** | Kachel 8 bzw. Einstellungen; → OB11 |
| 12 | **Einstellungen:** Hell/Dunkel (Systemthema), Währung EUR/USD, Sprache Deutsch, Benachrichtigung je Art | Reiter Einstellungen |
| 13 | **Offline-Stand** zwischenspeichern, „offline seit …“ | überall (OB13) |
| 14 | **Haftungshinweis** | Fußzeile + Einstellungen → Info |
| 15 | **Fear & Greed** ausdrücklich | Kachel 4 |
| 16 | Auskünfte aus der Leistungsliste im Detail: **Kanal**, **Bänder**, **Sparplan-Höhen** (Spot Kern), **Kosten netto je Handel** (E-266), **Kosten der Mitnahme** (V8), **Steuer als Auskunft** (V17) | Detail Kachel 2 bzw. Asset |
| 17 | **ETF-Zusammensetzung** | Asset-Karte, wenn Multiasset kommt |
| 18 | **Kurs, 24h %, Stammdaten** (Rolle, Klasse, Status) und **„Preis veraltet“** je Kurs | Asset-Liste und Asset-Karte |

**Heute ohne Leser** (stillgelegt oder ruhend; OB12, **Rücksprache vor dem Entfernen**, Entscheidung in P3, §7.2 Nr. 2):
- Marktscan mit Erfolgsquote
- Screener Aktien/ETF
- Regime-Reiter
- Schwerpunkte/Thesen
- Signale-Reiter der alten Kette
- „Stop nachziehen“
- Mail-Schalter „nur Bitpanda“
- Charts der alten Kette
- Kurs-Chart Krypto (heute leer)

**Hinweis:** Eine Desktop-Benachrichtigung (Anforderung in `CLAUDE.md`) gab es nie. Der FCM-Push (E-292) ist eine **Handy**-Benachrichtigung, keine Desktop-Benachrichtigung → OB12 (§7). *(berichtigt 18.12.)*

### 4.5 Klickbare Probeansicht (OB10, Fassung 1, 17.12.)

- **Was:** eine private Seite in Claude (nur für dich sichtbar), Handyformat, **nur Beispieldaten**, nichts gemessen. Der Bauplan liegt außerhalb des
  Repos.
- **Inhalt:**
  - Übersicht mit Lage-Kopfzeile und 8 Kacheln;
  - Meldungen mit Filter;
  - **Beispiel einer Lage-Meldung mit Bewertung je Strategie und Horizont** (der Mehrwert: Fakt → Kontext → Auswirkung je Strategie mit Fallzahl
    gegen die Drift → Stand der Regel → Einordnung ungeprüft → Handlung bei dir);
  - Strategien, Bestand & Risiko mit Portfolio-Verlauf, Lage, Potential, Termine, Bewährung, System;
  - Reiter Assets mit Suche/Filter und **Asset-Detail mit Kerzen-Chart** (Zeitraum 30 T/90 T/180 T/1 J; EMA 20, Bollinger, RSI 14 zuschaltbar);
  - Reiter Einstellungen (lesend).
- **Zweck:** daran klären, ob Aufbau, Bewertung und Detailtiefe passen. Danach folgt Fassung 2.

### 4.6 Lage-Dashboard: Wechsel, Bullenmarkt-Pfad, Multiasset (Fassung 2 nach Gegenprüfung, 17.12.)

**Nutzer 17.12.:** *„vom Grundaufbau ok - das Dashboard mit den Abhängigen Makro und sonstigen Daten etc. als Ampel was ist grün gelb Rot und wie diese als Anforderung für einen Regime oder Finanzpolitischen Wechsel etc. fehlt mir hier. Die abhängigen Faktoren wie z.B. wann und wie tritt ein Bullenmarkt ein - Multiassets fehlt ebenfalls bzw. ist nicht ersichtlich.“*

**Befund:** Die Definitionen sind beschlossen (M: E-277 bis E-282; Betrieb: Season-Ampel E-124; F: E-288/E-289). Die Probeansicht zeigte bisher nur den Zustand, nicht die **Bedingungen für den Wechsel**.

**Fassung 1 → 2:** Die Gegenprüfung fand 26 Befunde. Die wichtigsten:
- eine Farbe je gewähltem Ziel; dadurch hatte derselbe Zustand zwei Farben;
- ein falsches „k von n“ bei der Geldpolitik (dort gilt eine ODER-Logik) und beim CLI;
- eine stille Schwelle für „zu wenige Fälle“;
- E-259–E-261 falsch zitiert;
- die Episodenliste wich von M §5.3 ab;
- „taxativ“ stimmte nicht.

Alles ist hier eingearbeitet.

**Fachlich vorgegeben (keine Entscheidung für dich):**

1. **Inhalt = die Ereignismenge L1–L13 (F §11.1)**, abgeleitet, nicht neu aufgezählt.
   - Je Zeile stehen der Zustand, „bekannt am“ bzw. der Echtzeitstand (E-281) und die **Lücke an Ort und Stelle** (E-282).
   - Lücken sind z. B.: SNB, PBoC, Schwellenländer; die Leitreihen für Risikoappetit und Schock sind nach Yahoo-ROT noch Bau.
   - Die Zeilen im Einzelnen:
     - Kryptophase: Pfad samt Rückfall (L1);
     - Krypto-Sturz (L2);
     - Zone/Kapitulation, als Verweis auf Spot Kern (L3);
     - Schock, Krise, Energieschock samt Krisenende (L4);
     - Flut (L5);
     - Geldpolitik je Notenbank, mit Zählzeile „Notenbanken je Zustand“ (L6);
     - Risikoappetit je Region, mit Zählzeile (L7);
     - Konjunkturphase, Gegenlauf, Nachzügler (L8);
     - Zinskurve (L9);
     - Stablecoin-Depeg und Mengen (L10);
     - Termine, als Verweis auf Kachel 6 (L11);
     - Season-Ampel (L12);
     - Kumulation (L13).
2. **Je Zeile werden alle Nachbarzustände gezeigt, symmetrisch** (aufwärts wie abwärts), nie ein ausgewähltes Ziel. Je Nachbar zählen nur die Bedingungen, die sich **ändern müssen**:
   - **UND-Logik mit mindestens zwei solchen Bedingungen:** „k von n“ als Füllstand.
   - **Eine Bedingung:** Abstand als Zahl und Balken.
   - **ODER-Logik** (Geldpolitik E-280: die gerichtete Seite zählt, gegenläufig = gemischt): Zins und Bilanz getrennt, das Ergebnis nach der Gesamtregel, kein k von n.
   - **Season-Ampel:** eigene Stufennamen mit Muster (Vorlauf = B2+B3, ungewohnt = B1+B2, Season-Klima = alle drei, Überhitzung = alle drei und Breite ≥ 0,60, Ende = alle drei in 90 T erfüllt und jetzt nicht mehr, sonst kalt). Eine Stufe gilt ab dem 7. Tag.
   - **Keine neue Schwelle** (E-216).
3. **Der Wechselfortschritt ist ein Fakt** und bekommt **keine Wertungsfarbe**: neutraler Füllstand, Text immer dabei.
4. **Bewertung je Strategie und Horizont** (E-286, E-288): Median, Drift, Band und n.
   - Ob etwas ein **Befund** ist, entscheidet die Messnorm (Block max(15 T, 3 × H), unter 20 Blöcken **kein Befund**), keine eigene Grenze.
   - Bei wenigen Fällen stehen die **Episoden einzeln**, ohne Quote, und zwar **alle**, auch die Gegenfälle; bei der Flut z. B. 2013–16 im Bärenmarkt.
   - Beim Hebel zählt nur täglich Bekanntes (E-283 Riegel 3); der Rest ist Information.
   - Kumulation: ohne Seite und ohne Nenner, bis P3 die Grenze setzt.
5. **„Wann und wie tritt ein Bullenmarkt ein“** wird in zwei Teilen beantwortet.
   - **(a) Fakt:** der Pfad Bärenmarkt → Erholung (+50 % vom Tief) → gefestigt (+100 %) → **Aufwärts** (Bärenmarkt-Ausstieg am neuen Rekord bestätigt; dein Begriff „Bullenmarkt“ in Klammern). Dazu zwei Pflichtanzeigen:
     - **„Tief hält seit n Tagen“**;
     - der **Rückfall-Abstand** (E-278).
   - **(b) Abhängigkeiten als Information:** die **5 abgeschlossenen Episoden seit 2013** aus M §5.3, je mit Datum je Stufe, den Rückfällen (Erholung 4-mal in 6 Episoden) und dem Stand der Faktoren zu jedem Zeitpunkt (Geldpolitik, Flut, Risikoappetit, CLI, Season).
     - Keine Quote. Ob ein Faktor den Wechsel **vorab** anzeigt, ist eine Messfrage (P3).
     - Dein Beispiel 2021 (Fed-Flut → Top und Altseason) steht dort als Episode, neben den Gegenfällen.
6. **Multiasset wird sichtbar, ohne E vorwegzunehmen.**
   - **Wirkungsbild je Assetklasse** (E-277): Krypto Kern, Altcoins, Aktien, ETF, Rohstoffe/Metalle. Anleihen und Dollar erscheinen als **Kanal** (Information).
   - **Klassenfilter** inkl. Rohstoffe und Stablecoins (E-207).
   - Zeile „Multiasset (Platzhalter)“: Signale je Strategie × Phase × Assetklasse kommen aus **E**.
   - *Nachtrag 19.12. zu Nr. 4 und 5 (E-306):* Wo hier „ohne Quote“ steht, gilt jetzt Stufe B: „k von n“ **mit Grundquote** und allen Gegenfällen, als
     Information, ohne Wahrscheinlichkeit und ohne Wertungsfarbe.
7. **Einordnung (ungeprüft)**, der Platz für IK: nur Verdichtung und Gegenargument, **kein** Urteil über die Zukunft (E-187).
8. **§4.1 wird nachgezogen.** Farbe gibt es nur für den Kachelzustand und, je nach OB15, für Bewertungen mit Band. Der vierte Reiter steht unter dem Vorbehalt von OB14. *(Nachgezogen: OB14 = E-293, OB15 = F-a = E-294.)*

**Deine Entscheidung:**
- **OB14: Wo steht das Lage-Dashboard?** ✔ **entschieden: eigener Reiter „Lage“ (E-293, 17.12.)**
  - **Eigener Reiter „Lage“** (vier Reiter). Alles ist mit einem Tipp erreichbar. Das ist die **Empfehlung**, weil die Lage die Eingangsgröße aller Strategien ist; das Regime wiegt rund zwölfmal mehr als die Lage eines Assets.
  - **Detail der Kachel 4.** Die App bleibt bei drei Reitern, die Lage braucht einen Tipp mehr.
- **OB15: Was bedeuten Rot, Gelb und Grün?** ✔ **entschieden: F-a, Farbe = Bewertung je Strategie (E-294, 17.12.)**
  - **F-a: Farbe = Bewertung je Strategie.** Grün = Chance und Rot = Risiko, beides nur, wenn das Band die Drift ausschließt und die Messnorm einen Befund zulässt. Grau = kein Befund. Der Wechselfortschritt ist neutral gefüllt.
    - **Auswirkung:** Die Farbe sagt, was es für deine Strategie heißt. Heute ist fast alles grau, weil die Fallzahlen klein sind. Das ist ehrlich.
    - Das ist die **Empfehlung**.
  - **F-b: Farbe = Wechselfortschritt.** Gelb = teilweise erfüllt.
    - **Auswirkung:** Farbe ist überall sichtbar. Grün und Rot lesen sich aber als „gut“ und „schlecht“, obwohl sie nur die Nähe zu einem Wechsel zeigen. Das wäre genau das versteckte Urteil, das die Prüfung bemängelt hat.

**Probeansicht Fassung 3** *(Fassung 4 nach E-294: Kursrichtung neutral, Legende ohne „Vorschlag“)*:
- alle Punkte oben, Darstellung nach F-a (Empfehlung);
- BTC-Werte einheitlich aus einer Reihe, Tief 30.06.2026 wie in E-278;
- Meldungsdetail berichtigt (Kryptophase, Band, Einordnung).

## 5. OB7 — Mail-Gestaltung (Fassung 2 nach Gegenprüfung, 17.12.; ✔ E-295, 18.12.)

**Rolle der Mail seit E-291/E-292:** Die App ist der Hauptkanal, FCM ist die Klingel. Die Mail läuft **parallel** als Archiv und Rückfall (§3.6 Nr. 5,
§3.8 Nr. 3). Gestaltung, Bündelungszeit und Reihenfolge kommen aus F §11.6 Nr. 6 hierher. **IK** = der Block „intelligente Komponente“ (E-290), der
festlegt, wann und wie ein LLM einordnet.

**Gegenprüfung 17.12. (Fassung 1 → 2), 10 Befunde eingearbeitet:**
- Aufbau und Betreff widersprachen **E-56** (deine Entscheidung 04.10.: Handlung → Chart → Einschätzung → Begründung → Technik; *„Der Betreff bleibt,
  damit Mailfilter weiter greifen“*) → E-56 gilt, die Kennung wird nur **vorangestellt**.
- „H15 und REGEL0-Erinnerung in eine Mail“ widersprach **E-248** (H15 eigene Mail, 72-h-Erinnerung geht zu R) → gestrichen.
- [ALARM] war uneinheitlich (Z-3 „beendet“ als Alarm, Hebel-Wallet fehlte, Stillstand mal System, mal Alarm) → feste Regel „Schutz blind bei offener
  Hebel-Position“, jeder H15-Zustand einzeln, alle 30 Mailarten in §5.4.
- „nie nach Rang (Regel 3)“ zitierte Regel 3 falsch: sie gilt nur beim Hebel → berichtigt.
- „schon zugestellt“ war nicht bestimmt; „Ursache vor Folge“ hätte Information aus der Mail genommen → beides bestimmt.
- OB7-S: Option S-c fehlte, S-a war überzeichnet → ergänzt.
- Zwei falsche Quellen (V31 ist Z-3, nicht der Versandweg; „nach Nr. 6“) → berichtigt.

### 5.1 Bestand heute (Inventar 17.12., Code und `config.yaml`, nur gelesen)

- **44 Mailarten**: **30 heute erreichbar** (§5.4), dazu die Stop-Nachzieh-Mail (§5.4 #31; *berichtigt 18.12.: wegen S-2 heute nicht erreichbar*); 13 weitere stillgelegt bzw. abgeschaltet (alte Kette, Marktscan, Allocator, Thesen). Die 14 gehören zu
  **OB12** (Rücksprache vor jedem Entfernen), hier nicht weiter.
- **Kein einheitlicher Betreff:** meist „TradingInfoTool: …“; die REGEL0-Mails ohne Vorsatz (`agent/regel0_mail.py`:152 über `_sende_hinweismail`),
  die Startfehler-Mail mit doppeltem Vorsatz (`main.py`:94/300). **Keine Kennung je Art.** Jobfehler, verpasster Lauf (Misfire) und Datenfrische tragen
  denselben Betreff „Job '…' fehlgeschlagen“ und teilen sich die Sperre je Job.
- **Keine zentrale Bündelung, keine Reihenfolge** außer den Jobzeiten (06:30 Z-3 → 06:40 Datenfrische → 07:10 Mitnahme → 07:15 Stop-Nachzieh (läuft
  leer, S-2; §5.4 #31) → 07:25 Abbau → 07:30 Season; stündlich REGEL0; alle 15 min Hebelführung). Gebündelt wird nur innerhalb einer Art.
- **Sperren gegen Mehrfachversand** liegen bei mehreren Arten **nur im Speicher** und beginnen nach jedem Neustart neu (z. B. Datenfrische kommt nach
  jedem Neustart wieder). Dauerhaft gespeichert sind sie u. a. bei Z-3, Hebel-Wallet, Bitpanda-Bestand und Schlüsseln.
- **Doppelversand heute** (dasselbe Ereignis in mehreren Mails):
  1. Stillstand: „Stillstand“ + je verpasstem Job eine Misfire-Mail + „REGEL0 nachgeholt“;
  2. Bitpanda-Schlüssel abgelehnt: Schlüsselmail + „Hebel-Abgleich ausgefallen“ + Datenfrische;
  3. Terminmarkt-Ausfall: eigene Mail + Datenfrische;
  4. Kurs-/Netzausfall: „KEINE ANALYSE“ + Jobfehler + ggf. Datenfrische.
- **Farbe in der Mail:** `ui/formatting.py`:388–406 färbt Risiko- und Fazitzeilen grün/rot. Das ist Altbestand und nicht nach E-294.

### 5.2 Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. **Vier Kennungen und die Entwarnung.** Die Kennung sagt, **wie dringend und welcher Art** eine Mail ist, nicht ihre Stufe; die Stufe (OB5) steht in der ersten Zeile.
   Dieselbe Kennung trägt die Klingel (E-292).

   | Kennung | Bedeutung | Zustellung |
   |---|---|---|
   | **[ALARM]** | **sofort prüfen:** Kapital in Gefahr **oder** ein Schutz ist blind, während eine Hebel-Position offen ist | sofort, nie gebündelt, nie von einer Sperre anderer Art unterdrückt — auch die Klingel nicht |
   | **[HANDLUNG]** | eine Strategie oder ein Schutz nennt eine Handlung; entscheiden tust du (E-286) | zum Zeitpunkt der Regel |
   | **[LAGE]** | Lage-Ereignis mit Information, Bewertung und Auswirkung je Strategie und Horizont (E-286/E-288) | höchstens einmal am Tag, gebündelt (Nr. 4) |
   | **[SYSTEM]** | am System ist etwas zu prüfen | nach Nr. 5 und deiner Entscheidung OB7-S |
   | **[ENTWARNUNG]** | schließt einen gemeldeten Strang (Z-3 beendet, Schlüssel wieder in Ordnung) | sofort, aber **leise** (eigener Kanal in der App) |

   - **Feste Regel „Schutz blind“:** Jede Störung, die bei **offener Hebel-Position** den Schutz blind macht, ist [ALARM]: Hebel-Abgleich ausgefallen,
     Hebelposition passt nicht zu Bitpanda, H15 „Kurs fehlt“, „KEINE ANALYSE“, Stillstand. Ohne offene Hebel-Position ist dieselbe Störung [SYSTEM].
   - **Entwarnungen** haben eine eigene Kennung: Kennung = Klingelkanal (E-292), und ein „[ALARM] Z-3 BEENDET“ würde laut klingeln, obwohl kein Kapital in
     Gefahr ist.
   - Das Wort **[SIGNAL]** wird nicht benutzt. Eine Handlungsmail hat nicht immer die Stufe „Signal (gemessen)“; eine Kennung darf keine höhere Stufe
     andeuten als der Inhalt (Regel 4, OB5). Die Beispiele mit SIGNAL in §2 (OB7), §3.3 und §3.8 sind dadurch abgelöst.
   - Eine Sammelmail mit gemischtem Inhalt (z. B. H15) trägt die **dringendste** enthaltene Kennung.
   - Ob [HANDLUNG] in der App je Strategie einen eigenen Ton hat (REGEL0 eilt binnen der Stunde, Spot-Hinweise binnen Tagen), ist eine **Einstellung**
     (OB11), keine Entscheidung.
2. **Betreff: Kennung vorn, der heutige Betreff bleibt** (E-56, Mailfilter greifen weiter). Beispiel: `[HANDLUNG] REGEL0 Hebel LONG SOL 3x - Einstieg 17.12. 14:00`.
   - Ein Testvermerk steht nach der Kennung: `[HANDLUNG] [TESTWOCHE] REGEL0 …`.
   - **Keine Bestände, keine Beträge** im Betreff, denn er ist der Klingeltext (E-292 Nr. 1). Die Hebelstufe ist erlaubt (kein Betrag). Prozentwerte
     des Portfolios (Z-3 „Rückschlag x %“) bleiben im Mailbetreff, entfallen aber im **Klingeltext** (Datensparsamkeit, Grund von E-292 Nr. 1).
   - Berichtigt wird nur, was falsch ist: der doppelte Vorsatz der Startfehler-Mail; Jobfehler, verpasster Lauf und Datenfrische bekommen je einen
     eigenen Betreff.
3. **Aufbau nach E-56** (beschlossen für die REGEL0-Signalmail; *Lesart, widersprechbar:* gilt für alle Mails mit Handlung, weil dieselbe Frage — was
   ist zu tun — vorn stehen muss): Handlung (mit Stufe, „bekannt am“ mit Uhrzeit, Frist) → Chart → Einschätzung → Begründung (Regel,
   Fallzahl, Band nach Messnorm, Vorbehalt) → Technik. Handlungsrelevantes in EUR und Ortszeit.
   - **Zusätze** stehen nach der Begründung: Lage in einer Zeile (wie die Kopfzeile der App), Fakten zur Position (Liquidationsabstand, Haltedauer; Kosten
     nur nachgelagert, Regel 2).
   - **Fuß:** „In der App öffnen“ (Sprung direkt in die Meldung) · Stand · Nennung CoinGecko (E-212).
   - Die **Einschätzung** an Platz 3 ist die **Einordnung (ungeprüft)** aus IK, als eigener Block gekennzeichnet; die Mail ist ohne sie vollständig
     (V14, E-187). Der Platz nach E-56 gilt, **bis IK ihn ändert**.
   - Die [LAGE]-Mail hat statt der Handlung je Ereignis: Information → Bewertung → Auswirkung je Strategie und Horizont mit Stand der Regel (E-288),
     danach die **Vorschau der Termine** (F §11.6 Nr. 3: Termine nur als Vorschau, keine eigene Mail).
4. **[LAGE]-Mail: höchstens eine je Tag, nur an Tagen mit Ereignis, nach dem morgendlichen Datenlauf.**
   - Grund: Was kurz wirkt und eine offene Hebel-Position trifft, ist [ALARM] und kommt sofort (F §11.6 Nr. 2). Eine neue Hebel-Einstiegsmail trägt die Lage
     als Zusatz; ein „Meiden“ bekommt keine Mail (E-224). Was übrig bleibt, wirkt auf **mittlere und lange Horizonte** (Spot Alt, Multiasset, Spot Kern;
     E-288). Dort ändern Stunden nichts, mehrere Mails in einer Nacht (US-Schluss 22:00, Krypto-Tag 01:00) aber schon. In der App ist jede Änderung
     **sofort** sichtbar (§3.9). Schon F8 war in Maildays gerechnet (F §11.6).
   - **Ehrlich:** Ein Ereignis kurz nach dem Versand wartet bis zu 24 Stunden auf die Mail (nicht auf die App).
   - Uhrzeit: nach dem Datenlauf (heute 06:30–06:40), z. B. 07:00. Die genaue Uhrzeit ist eine **Einstellung** (OB11).
   - Regel 1 ist nicht berührt: Der Versandzeitpunkt ist Ausgabe, kein Auslöser.
   - **Als zugestellt gilt ein Lage-Ereignis nur**, wenn seine **Auswirkung je Strategie** vollständig gemailt wurde. Ein Zusatz in einer Handlungsmail
     oder ein Hebel-Alarm zählen nie; das Ereignis kommt trotzdem in die [LAGE]-Mail (E-289).
5. **Kein Doppelversand — taxativ:**
   1. **Ein Ereignis, eine Mail.** Folgemeldungen derselben Ursache kommen in **dieselbe** Mail (Stillstand: eine Mail mit verpassten Läufen und
      Nachholung).
   2. **Ursache vor Folge:** Solange eine Ursache gemeldet und offen ist (z. B. Schlüssel abgelehnt), bekommen ihre Folgen keine eigene Mail. Die Mail
      zur Ursache **nennt die Folgen namentlich** (Ansatz in `agent/schluessel_wache.py` besteht schon); so geht nichts verloren. **[ALARM] wird nie
      unterdrückt.**
   3. **Sperren werden dauerhaft gespeichert**, nicht im Speicher: Ein Neustart löst keine Wiederholung aus.
   4. Wiederholung nur bei **neuer Information** (Muster Z-3-Episode).
   5. **Nicht zusammengelegt** werden H15 und die REGEL0-Erinnerungen (E-248: H15 eigene Mail; 24-h- und 72-h-Erinnerung gehen zu R).
6. **Reihenfolge, wenn mehrere Mails zugleich fällig sind:** [ALARM] → [HANDLUNG] → [LAGE] → [SYSTEM], innerhalb einer Art nach Zeit.
   - **In Sammelmails:** beim Hebel nach Name, **nie nach Rang** (Regel 3). Sonst früheste Frist zuerst, dann Name. Eine Reihenfolge, die die Regel selbst
     ausgibt (Spot Abbau), bleibt.
7. **Klingel und Mail:** Es gibt **nie mehr Klingeln als Mails**. *Lesart von E-292 („benachrichtigt wird genau, was eine Mail bekommt, nie mehr“),
   widersprechbar:* „genau“ ist die **Obergrenze**, keine Gleichheit; jede Klingel hat eine Mail, nicht jede Mail eine eigene Klingel. Mehrere Mails eines Laufs (z. B. drei REGEL0-Einstiege zur selben Stunde) klingeln
   **einmal** („REGEL0: 3 Einstiege“); die Mail bleibt je Asset, damit das Archiv je Asset auffindbar ist. **[ALARM] klingelt immer einzeln.**
8. **Farbe in der Mail nach E-294:** Wertungsfarbe nur für eine Bewertung mit Band; Kursrichtung neutral; Zustandsfarbe für [ALARM] und Fehler erlaubt.
   Die heutige Grün/Rot-Hervorhebung (`ui/formatting.py`:388–406) wird in P3 umgestellt.
9. **Unverändert:** Versand über das eigene Gmail-Konto im Klartext (`api/email_notify.py`, §1); das Ziel-Postfach ist eine Einstellung (§3.6 Nr. 5); immer
   Hell-Darstellung, Bild ohne Querlauf.
10. **Z-3 bleibt geschützt (RG-6):** Kennung, Betreff und die Regeln gegen Doppelversand ändern weder Schwelle noch Alarm. Z-3 fällt nie unter OB7-S oder
    „Ursache vor Folge“.
11. **Fällt das NB selbst aus**, kommt weder Mail noch Klingel; die Stillstand-Mail kommt erst nach dem Neustart. Das ist **OB13**.
12. **Bau in P3**, gebündelt als Betriebsänderung. **Am Betrieb ändert sich jetzt nichts.**

### 5.3 Deine Entscheidung — OB7-S: Welche [SYSTEM]-Meldungen kommen als Mail, welche klingeln?

**✔ Entschieden 18.12.: S-c, Mail immer, Klingel nur bei Aufgabe (E-295).** §5.2 gilt mit.

**Ausgangslage:** Heute geht **jede** Systemstörung als Mail hinaus, auch wenn sie sich beim nächsten Lauf selbst behebt. Nach §5.2 Nr. 5 fallen die
Wiederholungen schon weg (Stillstand in einer Mail, Sperren dauerhaft). Übrig bleiben **einmalige Störungen, die sich selbst beheben**. Dagegen steht
deine Vorgabe *„jede Mail eine Handlung“*. Wie viele das je Monat sind, ist **nicht gezählt**: Die Mails stehen nur im Log am NB; die Zählung kommt
gebündelt in die nächste NB-Diagnose. Die Entscheidung hängt nicht daran, weil sie jederzeit umkehrbar ist.

| Option | was | Auswirkung |
|---|---|---|
| S-a Alle wie heute | jede Störung als [SYSTEM]-Mail, jede klingelt | nichts fällt weg. Auch eine Störung ohne Aufgabe für dich (Jobfehler, der eine Stunde später von selbst verschwindet) klingelt |
| S-b Nur wenn du handeln musst | Mail **und** Klingel nur, wenn (1) du etwas tun musst (Schlüssel, Bestand passt nicht, Zuordnung fehlt, Kontingent) **oder** (2) die Störung den **nächsten regulären Lauf überdauert**. Der Rest steht nur in der App unter **Systemzustand** (OB13) | die wenigsten Mails, jede verlangt etwas. Eine Störung, die sich selbst behebt, siehst du nur in der App. Bei **Tagesjobs** (z. B. Datenfrische) heißt „nächster Lauf“: bis zu 24 Stunden bis zur Mail |
| **S-c Mail immer, Klingel nur bei Aufgabe** *(Empfehlung)* | jede Störung als [SYSTEM]-Mail (Archiv). **Klingeln** tut sie nur unter den Bedingungen von S-b; sonst liegt sie still in der App und im Postfach | **keine Information verlässt die Mail**, kein Umbau mit Rücksprache. Am Handy klingelt nur, was etwas von dir will. Das Postfach (Nebenkonto) bleibt vollständig |

**Empfehlung S-c**, weil:
- nichts aus der Mail genommen wird (kein Entfernen, keine Rücksprache-Frage);
- *„jede Mail eine Handlung“* dort greift, wo sie stört: beim Handy, das klingelt (*Lesart deiner Vorgabe, widersprechbar:* seit die App Hauptkanal ist,
  zählt die Klingel als Zustellung, die Mail als Archiv);
- die Mail ohnehin Archiv ist (E-292), seit die App der Hauptkanal ist.

### 5.4 Die heute erreichbaren Mailarten und ihre Kennung (Inventar 17.12., Nachprüfung eingearbeitet)

| # | heutiger Betreff (gekürzt) | Kennung | Bemerkung |
|---|---|---|---|
| 1 | REGEL0 Hebel LONG {name} {n}x - Einstieg … | [HANDLUNG] | E-56 |
| 2 | REGEL0 KORREKTUR … | [HANDLUNG] | geht zu R (E-46, E-248) |
| 3 | REGEL0 AUSSTIEG faellig … (24 h) | [HANDLUNG] | geht zu R (E-248) |
| 4 | REGEL0 … seit {h} h offen (72 h) | [HANDLUNG] | geht zu R (E-248) |
| 5 | REGEL0 Zuordnung zweifelhaft - Signal nicht gemailt | [SYSTEM] | zurückgehaltene Handlung mit Stundenfrist: klingelt immer (Aufgabe) |
| 6 | REGEL0 nachgeholt … | [SYSTEM] | Folgemeldung, kommt in die Stillstand-Mail (Nr. 5.1) |
| 7 | Hebelfuehrung: … (H15, Sammelmail) | je Zustand: LIQUIDATION NAHE/ERREICHT, KURS FEHLT → [ALARM]; HEBEL SENKEN (RM-11) → [ALARM]; SCHLIESSEN, STOP NACHZIEHEN → [HANDLUNG] | Stufe Information (E-248). HEBEL SENKEN, SCHLIESSEN, STOP NACHZIEHEN sind **Plan-Führung, in E-248 offen**. Der Betreff zeigt künftig den **dringendsten** Posten, heute den ersten (`agent/hebelfuehrung.py`:676) |
| 8 | Hebelposition passt nicht zu Bitpanda | [ALARM] bei offener Position, sonst [SYSTEM] | Schutz blind |
| 9 | Hebel-Abgleich … ausgefallen | [ALARM] bei offener Position, sonst [SYSTEM] | Schutz blind |
| 10 | Terminmarkt-Daten … nicht aktualisiert | [SYSTEM] | |
| 11 | Terminmarkt-Daten … veraltet | [SYSTEM] | |
| 12 | Spot: Hälfte von {S} verkaufen oder in EURCV tauschen | [HANDLUNG] | |
| 13 | Spot: … (Upbit-Listing) | [HANDLUNG] | |
| 14 | Spot: Abbau-Reihenfolge … | [HANDLUNG] | Reihenfolge der Regel bleibt |
| 15 | Season-Ampel {Stufe} – {handlung} | [HANDLUNG] | nennt eine Handlung; L12, nicht in A-a |
| 16 | Z-3 AUSGELOEST / NEUES TIEF / ERNEUT UEBER DER SCHWELLE | [ALARM] | Stufe Information, Kennung = Dringlichkeit; RG-6 |
| 16b | Z-3 BEENDET | [ENTWARNUNG] | Fall von #16 (Z-3 ist **eine** Mailart mit vier Fällen) |
| 17 | Bitpanda-Bestand - … | [SYSTEM] | Aufgabe: klingelt |
| 18 | {Schlüssel} abgelehnt - Handlung noetig | [SYSTEM] | Aufgabe: klingelt; nennt die Folgen (Nr. 5.2) |
| 19 | {Schlüssel} wieder in Ordnung | [ENTWARNUNG] | |
| 20 | beim Start fehlt {Variable} | [SYSTEM] | Aufgabe: klingelt |
| 21 | {Schlüssel} laeuft in n Tagen ab / abgelaufen | [SYSTEM] | Aufgabe: klingelt |
| 22 | KEINE ANALYSE - alle Kurse veraltet | [ALARM] bei offener Position, sonst [SYSTEM] | Schutz blind |
| 23 | {h} STUNDEN STILLSTAND | [ALARM] bei offener Position, sonst [SYSTEM] | sammelt #6 und #28 (Nr. 5.1) |
| 24 | Job 'datenfrische' fehlgeschlagen | [SYSTEM] | eigener Betreff (Nr. 2) |
| 25 | Wertpapier ohne Bitpanda-Kurs | [SYSTEM] | Aufgabe: klingelt |
| 26 | Kuerzen {was} fehlgeschlagen | [SYSTEM] | |
| 27 | Job '{id}' fehlgeschlagen | [SYSTEM] | |
| 28 | Job '{id}' fehlgeschlagen (Misfire) | [SYSTEM] | eigener Betreff; Folgemeldung des Stillstands |
| 29 | CoinGecko-Kontingent n % erreicht | [SYSTEM] | Aufgabe: klingelt |
| 30 | Start fehlgeschlagen (doppelter Vorsatz) | [SYSTEM] | Vorsatz berichtigt |
| 31 | {n} Stop-Nachzieh-Empfehlung(en) | [HANDLUNG] | Altbestand: *berichtigt 18.12.:* **nicht erreichbar** — der Job kehrt bei S-2 vor Rechnung und Mail zurück; Verbleib → OB12 (§7) |

„Aufgabe: klingelt“ gilt unter S-b und S-c. Unter S-a klingelt jede Zeile.

## 6. OB11 — Einstellungen und Eingaben in der App (Fassung 2 nach Gegenprüfung, 18.12.; ✔ OB11-W = E-296, ✔ OB11-A = E-297)

**Frage:** Was kannst du in der App **ändern**, was nur **sehen**? Vorgaben aus §3.3 Nr. 6 (*„Neue Aktionen nur auf eigene Frage“*) und §3.9 (Schutzregeln
für jede Änderung).

**Gegenprüfung 18.12. (Fassung 1 → 2), 7 Muss-Befunde und 11 Hinweise eingearbeitet; Nachprüfung: 2 weitere (A6-Nebenwirkung beim Ausschalten von B1; Zuordnungsfenster nur, wo die Regel eins hat):**
- Zwei Faktenfehler: Die automatische Zuordnung Signal ↔ Position ist für Hebel Long **schon gebaut** (E-120); das Fiat-Guthaben kommt **aus dem Abgleich**.
- RG-6 trug den Schutz-Grund nur für Z-3. Die Spot-Mailschalter waren als „vorgegeben“ versteckt, sind aber deine Wahl.
- `hebel_richtung_modus` stand fälschlich bei der alten Kette (E-222/E-256: wird übernommen).
- „Eine Quelle am NB“ ändert den Ort aus E-44 und war nicht als Änderung markiert.
- In K3 fehlten künftige Eingaben (Bänder im Kern, Short-Schalter, Rolle je Bestand).

### 6.1 Bestand heute (Inventar 18.12., Code nur gelesen)

- **GUI:** 38 Bedienelemente, die etwas schreiben oder auslösen. Zur **stillgelegten alten Kette** gehören: Signale-Reiter samt „Rückmeldung erfassen“,
  Marktscan, Regime-Override, Akkumulation, Bitpanda-Override, Mailfilter „nur Bitpanda“, Thesen-Vorschläge → **OB12**.
  `hebel_richtung_modus` ist heute ohne Wirkung, wird aber als Richtungsschalter **übernommen** (E-222, E-256).
- **Wirksam im Betrieb** sind heute:
  - **Hebel-Schalter je Asset** (`asset_hebel_settings`): entscheidet über die REGEL0-Mail; beim Ausschalten eines Kernwerts BTC/ETH/SOL kommt eine
    Rückfrage (`agent/kernwerte.py`);
  - **Watchlist** = Grundliste in `config.yaml` (versioniert) + Ergänzung in der DB (aufnehmen, bearbeiten, entfernen; Entfernen gesperrt bei Bestand
    oder offener Hebel-Position); der Hebel-Importer ergänzt sie auch selbst. Wirkt auf Spot-Führung und Abbau B3/B4;
  - **Bestand und Fiat-Guthaben** aus dem **Bitpanda-Abgleich alle 30 min** (`importer/bitpanda_bestand.py`, Cash je Lauf). Das Fiat-Feld in der GUI ist
    ausdrücklich eine Ausnahme und hält nur bis zum nächsten Lauf;
  - Einstandspreis von Hand (nur Anzeige; gelesen nur noch von der alten Kette), Dark Mode (nur Anzeige).
- **Nur per Datei** (Desktop oder NB, dann Commit/Pull): Positionsgröße (E-44, `regel0_betrieb.yaml`), Liquidationswarnung und H15 an/aus, Strategie- und
  Mailschalter des Betriebs (`spot_mitnahme_aktiv` usw., je **nach NB-Kontrolle und deinem Ja** eingeschaltet), Z-3-Schwelle, Mail an/aus und Empfänger,
  Quellenschalter, LLM-Rollen, Symbolzuordnung, Kategorien, Schlüssel (`.env`).
- **Statusseite:** 4 Aktionen, 3 wirksam (Kurse abrufen, Job-Sperre lösen, App neu starten), „Marktscan“ ohne Wirkung. Keine ändert eine Einstellung. Ein
  Token, `0.0.0.0:8765`, kein Schutz gegen fremd ausgelöste POST-Anfragen (§3.3 Nr. 4).
- **Zuordnung „umgesetzt“:** Für **Hebel Long** ordnet das NB echte Positionen **automatisch** zu (E-120, `agent/regel0_messstand.py`: dasselbe Asset,
  Eröffnung 1–26 h nach der Signalstunde; bei mehreren Kandidaten gilt das **jüngste** Signal). **Lücke** nur bei Spot (Verkaufs- und Mitnahme-Mails,
  Sparplan) und Short.
- **Zwei Fallen:**
  1. Schalter und Watchlist-Ergänzung gelten nur auf dem Gerät, auf dem sie gesetzt werden. Ein Hebel-Schalter, den du am **Desktop** umlegst, wirkt am NB
     **nicht**.
  2. `config.yaml`-Änderungen erreichen das andere Gerät erst nach Commit, Push und Pull und wirken erst nach einem Neustart.

### 6.2 Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. **Fünf Klassen.** Jede Eingabe gehört genau zu einer:

   | Klasse | was | in der App |
   |---|---|---|
   | **K1 Anzeige** | Hell/Dunkel (Systemthema), Währung EUR/USD, Sprache, Filter, Sortierung | frei, nur am Handy gespeichert |
   | **K2 Benachrichtigung** | Ton/stumm je Kennung (E-292, E-295); je Strategie innerhalb [HANDLUNG] (*Lesart:* §5.2 Nr. 1, mit E-295 übernommen, nennt das eine Einstellung); Uhrzeit der [LAGE]-Mail | Ton/stumm frei am Handy. **Stumm** schaltet nur die Klingel, nie die Mail. [ALARM] lässt die App nicht stumm schalten; schaltet Android den Kanal ab, **warnt** die App. Die Uhrzeit ist ein Wert am NB, muss nach dem Datenlauf liegen und läuft mit dem Schutz aus Nr. 5 |
   | **K3 deine Betriebswahl** | (1) **Schalter je Asset je Strategie** (Nutzervorgabe 12.08., `agent/asset_schalter.py`): heute Hebel Long; künftig Short je Asset und Richtungsschalter (E-222, E-256, sobald Short ausführbar). (2) **Watchlist**: aufnehmen, bearbeiten samt Zuordnung je Asset (CoinGecko-ID, Kategorie, **Vorrang-Rolle** der Watchlist), entfernen. (3) **Werte der Positionsgröße** (E-44: *„Kapitalschutz ist meine Angelegenheit“*; E-249: die Werte bleiben deine Sache). (4) **Strategie ausschalten** (Betriebsschalter `spot_*_aktiv`, `season_ampel_aktiv`). (5) künftig **Bänder im Kern** (E-240/E-241) und **Spot-Rolle je Bestand** (Kern/L/Abbau, E-89/E-90, Dialog mit K; nicht zu verwechseln mit der Vorrang-Rolle der Watchlist), sobald gebaut | **deine Entscheidung OB11-W** (§6.3) |
   | **K4 Regelwerk und Schutz** | Z-3: Schwelle (Abschalten gibt es nicht, RG-6); **Mail an/aus gesamt** (Z-3 wirkt als Mail, RG-6); Liquidationswarnung: Abstand (fachlich gesetzt, E-88) und H15 an/aus (Muss-Baustein, E-249); Hebelstufe (ATR-Modell, nie einstellbar); **Strategie einschalten** (nur nach NB-Kontrolle und Doku, wie bisher jedes Mal); Messnorm | **nur lesend.** Änderung am Desktop mit Doku und Commit |
   | **K5 Zugang und Technik** | Schlüssel (`.env`), Mail-Empfänger, Quellenschalter, LLM-Rollen, die **Listen** Symbolzuordnung und Kategorien (die Zuordnung **je Asset** gehört zu K3 (2)), alte Kette; dazu automatisch: Meldung des FCM-Geräte-Tokens ans NB (unter Anmeldung) | **nicht** in der App. Der Wechsel des Postfachs bleibt eine Einstellung (§3.6 Nr. 5), aber am Desktop: Mit Handyzugang ließen sich sonst alle Mails samt Beständen umleiten |

   - **Stummschalten** (K2, nur Klingel) ist etwas anderes als **ausschalten** (K3 (4), Betrieb) und **einschalten** (K4, braucht NB-Kontrolle).
   - Einstandspreis von Hand: nur Anzeige, gelesen nur von der alten Kette → **OB12**, nicht in der App.
   - Ob die **Sparplan-Höhen** (E-274 *„die du setzt“*) eine Eingabe brauchen oder von Bitpanda kommen, ist eine **Faktfrage beim Bau**; braucht es eine
     Eingabe, gehört sie zu K3 (5).
2. **Eine Quelle am NB — Änderung am Ort aus E-44 (fachlich abgeleitet, widersprechbar; gilt bei W-a und W-b — unter W-c schreibt die App nichts, E-44 bleibt, die Fallen aus §6.1 bleiben).** Was die App schreibt, liegt **am NB** in einer eigenen
   Einstellungs-Ablage. E-44 wollte *„einfach und flexibel“*; die Datei war nur gewählt, um Konflikte beim Pull zu vermeiden. Dazu gehört:
   - **Vorrang:** Die Ablage am NB gilt. Die Datei im Repo liefert nur den Startwert; eine spätere Änderung der Datei meldet die Prüfung, sie wirkt nicht still.
   - Die Prüfung je Wert ist die schon gebaute (`agent/regel0_groesse.lade`: bekannte Schlüssel, min ≤ max). **Kein** neuer inhaltlicher Deckel: die Werte
     sind deine Sache (E-44).
   - Werte und Protokoll stehen in der NB-Diagnose, damit der Desktop sie kennt; `pruefe_pakete.py --paket Regel0Betrieb` wird umgebaut.
   - **Nachtrag zu E-44** beim Beschluss von OB11-W. Damit fallen beide Fallen aus §6.1 weg; auch die Desktop-GUI schreibt künftig über dieselbe Schnittstelle.
3. **Bestand kommt aus Bitpanda** (eine Quelle, Bestand = frei + gestakt, Fiat aus dem Abgleich). Die App zeigt ihn und trägt ihn **nicht** von Hand ein: Der
   nächste Abgleich würde jeden Handwert ohnehin überschreiben. **Annahme:** alle deine Bestände liegen bei Bitpanda — ✔ **bestätigt 18.12.** (*„aktuell liegt der Bestand bei Bitpanda“*): keine Eingabe für
   Bestände außerhalb; ändert sich das, kommt sie als Eingabe in K3. Rückgänge: der Bestand folgt Bitpanda; ein Rückgang ohne Verkaufsbuchung wird gemeldet und nicht als Umsetzung
   eines Signals verbucht (E10). Die Handbestätigung bei gescheiterter Staking-Prüfung gibt es nur im alten Bestandsweg → OB12.
4. **„Umgesetzt?“ wird zugeordnet, nicht eingetippt.** Für Hebel Long ist das gebaut (E-120, 1–26 h, jüngstes Signal). Für Spot und Short gilt dasselbe
   Prinzip aus den Bitpanda-Daten, **wo die Regel ein Fenster hat** (REGEL0 1–26 h, B3 Upbit ≤ 6 h). B4 Abbau und der Sparplan haben keins; ein Fenster
   dort wäre ein neuer Parameter — offen, vorgelegt beim Bau bzw. in R/K. Ob bei mehreren Kandidaten statt „jüngstes Signal“
   gefragt wird, ist eine Änderung an E-120 und gehört mit REGEL0 zu **R** (E-249: REGEL0-Form der Bausteine samt Erfolgsmessung → R).
5. **Schutz für jede Änderung aus der App** (§3.9): nur über den Tunnel mit Anmeldung; Rückfrage **alt → neu**; Prüfung am NB; Protokoll (wann, alt, neu) und
   Rücknahme mit einem Tipp; **kein Handel** (V33). Dazu:
   - Kernwert BTC/ETH/SOL ausschalten: zusätzliche Rückfrage wie heute (`agent/kernwerte.py`; Kern immer zugelassen);
   - Watchlist entfernen: gesperrt bei Bestand oder offener Hebel-Position, wie heute;
   - Watchlist neu aufnehmen: nur, wenn das NB den Stammsatz findet (Bitpanda-Name, Binance-Symbol, CoinGecko-ID; „vier Symbolwelten“); sonst „am Desktop
     zuordnen“;
   - eine Strategie, die du in der App **ausschaltest**, kannst du mit der Rücknahme wieder einschalten (das stellt nur den geprüften Zustand her); ein
     **neues** Einschalten bleibt K4;
   - ~~Ausschalten darf keine Altmail wecken; B1 erst nach Entkopplung des A6-Filters~~ — **berichtigt 18.12. (Inventar OB12):** der Job
     `ausstiegs_empfehlungen` kehrt bei der Stilllegung S-2 (E-166, `scheduler/rollen_job.py` `ALTE_KETTE_STILLGELEGT = True`) **vor** dem A6-Filter
     zurück (`scheduler/background.py` 1075–1078); die Stop-Nachzieh-Mail kann heute nicht gehen. B1 ist daher wie jede Strategie ausschaltbar. Die
     Kopplung zählt nur, falls S-2 je zurückgenommen würde → OB12 (§7);
   - **Schreiben erst, wenn §3.3 Nr. 4 gebaut ist** (Port nur lokal, Schutz der POST-Anfragen, neues Token) und K-O-1 geklärt ist.
6. **Aktionen:** Die drei wirksamen von heute bleiben; „Marktscan“ → OB12 (Rücksprache).
7. **Alte Kette** (§6.1) kommt nicht in die App → OB12, Rücksprache vor jedem Entfernen aus der Desktop-GUI.
8. **Bau in P3.** Die Maske für die Positionsgröße kommt erst nach **R** (E-249: die REGEL0-Form der Positionsgröße geht zu R). Am Betrieb ändert sich jetzt
   nichts.

### 6.3 Deine Entscheidung 1 — OB11-W: Welche deiner Betriebswahlen (K3) kannst du in der App ändern?

**✔ Entschieden 18.12.: W-a, alle (E-296).** §6.2 gilt mit; Nachtrag zu E-44 eingetragen.

| Option | was | Auswirkung |
|---|---|---|
| **W-a Alle** *(Empfehlung)* | (1) Schalter je Asset je Strategie · (2) Watchlist · (3) Positionsgröße · (4) Strategie ausschalten · (5) künftige Eingaben, sobald gebaut | die App ist wirklich *„All-in-One“*. Auch die klingelnde Aufgabe „Bitpanda-Position ohne Watchlist-Eintrag“ (E-295) erledigst du am Handy. Ein Fehltipp ist durch Rückfrage, Kernwert-Rückfrage und Rücknahme abgefangen. Größter Bau. (3) kommt erst nach R |
| W-b Alle außer „Strategie ausschalten“ | (1)–(3), (5) schreibbar; (4) nur am Desktop | eine Strategie kannst du am Handy nur **stumm** schalten (K2), nicht abschalten. Abschalten bleibt wie heute eine Datei-Änderung mit Doku |
| W-c Nur lesend | alles K3 lesend | kein Schreibweg, nichts zu sichern. Die beiden Fallen aus §6.1 bleiben bestehen. Die Aufgabe „Position ohne Watchlist-Eintrag“ lässt sich am Handy nicht erledigen. Widerspricht deinem Ziel *„All-in-One App am Handy“* |

**Empfehlung W-a**, weil alles in K3 ausdrücklich deine Wahl ist (E-44, E-249, Nutzervorgabe 12.08.), der Schutz aus Nr. 5 jeden Fehltipp abfängt und das
Einschalten einer Strategie ohnehin geprüft bleibt (K4).

### 6.4 Deine Entscheidung 2 — OB11-A: Bekommt die App die Aktion „Bitpanda-Abgleich jetzt“? *(nach OB11-W)*

**✔ Entschieden 18.12.: A-ja (E-297). OB11 ist damit abgeschlossen.**

| Option | was | Auswirkung |
|---|---|---|
| **A-ja** *(Empfehlung)* | stößt den Abgleich an, wie „Kurse abrufen“; mit Sperrfrist gegen Mehrfachtipp; Rückgänge wie im Takt (gemeldet, nicht als Umsetzung verbucht) | nach einem Trade siehst du den neuen Stand sofort statt nach **bis zu 30 min** (Bestand) bzw. **15 min** (Hebel-Positionen) |
| A-nein | nur die drei wirksamen Aktionen von heute | du wartest nach einem Trade bis zum nächsten Lauf |

**Empfehlung A-ja:** kleiner Bau, gleiche Art wie die bestehende Aktion „Kurse abrufen“, kein Eingriff in Werte.

## 7. OB12 — Desktop-GUI, Desktop-Benachrichtigung und Altbestand (Fassung 2 nach Gegenprüfung, 18.12.; ✔ OB12-D = D-a, E-298; ✔ OB12-G = G-a, E-299)

**Frage:** Welche Rolle hat die Desktop-GUI (tkinter), wenn die App steht (E-291)? Was wird aus der CLAUDE.md-Anforderung „Desktop-Benachrichtigungen bei
neuen Signalen“? Und was geschieht mit dem Altbestand der stillgelegten alten Kette? Rahmen: **kein Altcode-Aufräumen vor P3** (E-206), **Rücksprache vor
jedem Entfernen**, Umbau oder Neubau bleibt offen (Altcode §25).

**Gegenprüfung 18.12. (Fassung 1 → 2), 5 Muss-Befunde und 10 Hinweise eingearbeitet:**
- „Eigener Dienst“ widersprach deiner Entscheidung vom 13.07. (kein Windows-Dienst, kein Auto-Restart, Tray bleibt).
- Die tkinter-GUI kann nicht einfach „weiterlaufen“: Sie ist der Wirtsprozess des Betriebs und liest die DB **ihres** Geräts.
- Die Option **Web-App im Browser** fehlte; „FCM gibt es für Windows nicht“ gilt nur für Programme, nicht für den Browser. Die Empfehlung ist daraufhin
  neu abgewogen (jetzt D-a Web).
- §4.4 nannte den Handy-Push „erste Umsetzung“ der Desktop-Benachrichtigung → berichtigt.
- „Akkumulation“ und „Multiasset über die Lage“ waren missverständlich bzw. nahmen E vorweg.

### 7.1 Bestand heute (Inventar 18.12., Code nur gelesen)

- **Die GUI hält den Betrieb am Leben.** `main.py` startet Scheduler, Statusseite (Daemon-Thread) und dann die GUI; `app.mainloop()` blockiert, danach
  wird der Scheduler beendet (`main.py` 399–439). **Fenster schließen = ganzer Betrieb steht**, auch die Statusseite. Seit 08.10. endet beim normalen
  Schließen auch der Watchdog (Exit-Code 0, `monitor/watchdog.py` 205–210): das Tray-Symbol verschwindet, nichts wird rot; gemeldet wird erst beim
  nächsten Start („STUNDEN STILLSTAND“). Der Watchdog misst am **Herzschlag der GUI** (`data/gui_heartbeat.txt`). Einen Betrieb ohne Fenster gibt es nicht.
- **Die GUI liest die DB ihres Geräts.** Am Desktop zeigt sie den Desktop-Stand, nicht den Betrieb am NB (dieselbe Ursache wie Falle 1 in §6.1).
- **Reiter:** Watchlist, Bestand, Hebel, Spot, Markt (Krypto) **leben** und haben eine Entsprechung in der App (Reiter Assets, Kacheln 1–5, Reiter Lage,
  Einstellungen K3). Signale, Marktscan, Screener, Regime, Schwerpunkte zeigen nur **alte Daten** oder ruhen. Das Chart-Fenster ist **leer**
  (CoinGecko-Historie aus, E-214).
- **Desktop-Benachrichtigung gab es nie** — kein Toast, kein Ton, keine Sprechblase am Tray-Symbol; `messagebox` nur als Antwort auf eine eigene
  Bedienung. Die CLAUDE.md-Anforderung ist offen seit Juli.
- **Nur am Desktop** (Messungen, Suite, `hole_*`, K4-Dateien, Symbolzuordnung, NB-Export lesen): alles **Kommandozeile oder Datei**, keine GUI nötig.
  Ausnahme: Import/Export `Assets.xlsx` von Hand nur im GUI-Menü (bei leerer DB zusätzlich Erstimport beim Start, `main.py` 320–336).
- **Altbestand** (alle gesperrt oder leer laufend): Signal-, Sammel-, Ausstiegs-, Marktscan- und Kategorie-Mails der alten Kette (13) und die
  Stop-Nachzieh-Mail; Marktscan samt Erfolgsquote; Regime-Override und -Reiter; Schwerpunkte/Thesen; Signale-Reiter samt „Rückmeldung erfassen“; der alte
  Strategieschalter **„Akkumulation umschalten (Krypto)“** (`ui/app.py` 411/928, Signaltyp `akkumulation` — nicht zu verwechseln mit Spot Kern, E-66/E-148);
  Bitpanda-Override; Mailfilter „nur Bitpanda“; Einstandspreis von Hand; Screener Aktien/ETF; Multi-Asset-Batch; Charts der alten Kette; alter
  Bestandsweg mit Handbestätigung; die Leerlauf-Jobs aus §25.2. `makro_analog` läuft **ohne** Sperre; gelesen von der Datenfrische, der alten Kette und
  dem stillgelegten REGEL0-Prüfblock (E-166, E-202).
- **Zwei Funde:**
  - **(F1) Stop-Nachzieh-Mail nicht erreichbar.** Der Job kehrt bei der Stilllegung S-2 (E-166) **vor** Rechnung, A6-Filter und Mail zurück
    (`scheduler/background.py` 1075–1078); einen zweiten Sendeweg gibt es nicht. In §5.4 #31, E-295 Nr. 9 und E-296 Nr. 4 stand, sie könne noch gehen →
    **berichtigt**; die Einschränkung „B1 erst nach Entkopplung A6“ entfällt. (Getrennt davon läuft „STOP NACHZIEHEN“ in H15 weiter, §5.4 #7.)
  - **(F2) „Jetzt scannen“ im Marktscan-Reiter umgeht den Schalter** `marktscan.aktiv: false` (dein Entscheid 10.10.: *„weiterlaufen, bis der Spot-Tab
    steht, dann entfallen“*). Ein Klick löst CoinGecko-Abrufe und eine Regime-Rechnung aus und **schreibt** Kandidaten in die DB (`ui/marktscan_view.py`
    441–458, `agent/krypto/marktscan.py` 686); keine Mail, keine Watchlist-Aufnahme. Am NB-Fenster ist das ein Schreibweg in die Produktion. Die Suite
    verlangt den freien Knopf heute (Paket GuiKette).
- **Was beim Entfernen bricht:** jede Mail rendert über `ui.formatting` (`api/email_notify.py`:21); H15 nutzt Teile von `agent/krypto/backward_tracking`;
  REGEL0 importiert `messe_*`-Skripte (Altcode §25 E); der NB-Export importiert Funktionen der alten Kette; Statusseiten-Karten und die 26-h-Regel für
  Jobs; die Datenfrische prüft `makro_analog`; rund 20 Prüfpakete der Suite. Dazu ein veralteter Kommentar in `agent/regel0_groesse.py` (40–41, 149:
  „die alte Stop-Nachzieh-Mail läuft weiter“), vorgemerkt für das nächste Bündel.

### 7.2 Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. **Der Betrieb am NB läuft künftig ohne Fenster** (Bau P3), gleich wie du unten entscheidest: Scheduler und Statusseite als **eigener
   Hintergrundprozess unter dem bestehenden Watchdog** — **kein** Windows-Dienst, **kein** Auto-Restart, das Tray-Symbol bleibt (deine Entscheidung
   13.07.). Der Watchdog misst den Herzschlag des **Schedulers**; „App neu starten“ bleibt. Grund: Heute stoppt ein geschlossenes Fenster alles, ohne dass
   etwas rot wird; mit der neuen Oberfläche braucht das NB kein Fenster mehr zum Anschauen. **Reihenfolge:** Nr. 1 wird **zusammen mit dem Abbau der
   tkinter-GUI** gebaut — eine Umstellung, nach Bewährung der neuen Oberfläche; bis dahin bleibt die heutige Prozessstruktur unverändert. (Bei D-c, wo
   die GUI bleibt, wird sie stattdessen vom Scheduler getrennt.)
2. **Nichts vor P3** (E-206). In P3 gilt: bei **Umbau** wird je Posten nach Rücksprache entfernt (stilllegen statt ersetzen); bei **Neubau** wird nur
   übernommen, was gewählt ist, der Rest bleibt über die Git-Marke lesbar.
3. **Alte Bewertungen kommen nicht ins Zielbild**, solange kein Befund nach Messnorm trägt: Marktscan-Wertung (dein Entscheid 10.10.: entfällt, wenn
   der Spot-Tab steht), Regime, Thesen, alte Signale, der alte Akkumulations-Schalter, Multi-Asset-Batch, Screener. Die **Fakt-Teile** haben Ersatz:
   Marktliste (§4.4 #7), Asset aufnehmen (§4.4 #10), Filter „bei Bitpanda handelbar“ (§4.4 #8) statt Mailfilter und Bitpanda-Override, Zuordnung
   „umgesetzt?“ (E-296). Was Multiasset im Zielbild leistet, ist offen → **E** (E-221); der alte Batch ist dafür keine Vorgabe.
4. **Reihenfolge beim Entfernen:** zuerst die Abhängigkeiten lösen (§7.1 letzter Punkt), **dann** entfernen — sonst bricht der Betrieb.
5. **Falls S-2 je zurückgenommen wird** (deine Entscheidung, E-166 ist umkehrbar): vorher den A6-Filter von B1 entkoppeln; zurück kämen auch die
   Hebel-Zeilen alter Signale und die übrigen Altjobs.
6. **F2 im nächsten NB-Bündel beheben** (Knopf an den Schalter binden, Prüfung GuiKette im selben Bündel umdrehen) — wie die G23-Kleinpunkte, die E-206
   schon in P1 zuließ; nicht erst in P3, sonst bleibt die Lücke wochenlang offen. Bis dahin: am NB-Fenster **nicht klicken**.
7. **Signale am Desktop** erreichen dich in jeder Option über **Mail**; die Desktop-Benachrichtigung hängt an der Entscheidung unten.

**Nicht hier entschieden:** ob der Import von `Assets.xlsx` noch gebraucht wird (Bestand kommt aus Bitpanda, E-296) — Rücksprache vor dem Entfernen,
offen bis P3. *(Erledigt 18.12.: Faktfrage „alle Bestände bei Bitpanda“ ✔ ja; Nachtrag zu E-296 und Hinweis in `CLAUDE.md` eingetragen, E-298.)*

### 7.3 Deine Entscheidung — OB12-D: Was ist am Desktop deine Oberfläche, wenn die App steht?

**✔ Entschieden 18.12.: D-a Web-App, „wenn gut aufgebaut“ — Nachprüfung §7.4 bestätigt (E-298).**

Für D-a, D-b und D-d gilt: die tkinter-GUI bleibt am NB unverändert, bis die neue Oberfläche sich bewährt hat; dann Abbau nach Rücksprache, zusammen
mit Nr. 1. Eine Desktop-Benachrichtigung folgt E-292/E-295 (Kennung, Klingel ≤ Mail, [ALARM] einzeln, keine Beträge im Text); sperrt der Browser oder
Windows sie, warnt die Oberfläche (wie E-296 K2). Bei Ereignissen klingeln Handy und Desktop dann **beide**; stumm je Gerät stellst du in K2 ein.
Aufwände sind Schätzungen, nicht belegt.

| Option | was | Auswirkung |
|---|---|---|
| **D-a Web-App im Browser** *(Empfehlung)* | derselbe Flutter-Code als Web-Ausgabe, im Browser am Desktop über den Tunnel mit HTTPS (z. B. Tailscale Serve; kostenfrei, beim Bau prüfen) | eine Oberfläche, am großen Bildschirm breiter. **Desktop-Benachrichtigung über denselben FCM-Weg wie am Handy** (Web-Push in Chrome/Edge, auch bei geschlossenem Tab, solange der Browser läuft) → CLAUDE.md-Anforderung erfüllt. Ist zugleich der Rückfall aus E-291. Kein Installieren, kein Visual Studio. Flutter-Web fühlt sich etwas weniger flüssig an als ein Programm. HTTPS braucht MagicDNS + Zertifikate im Tailnet: Gerätename und Tailnet-Name werden im öffentlichen Zertifikatsprotokoll sichtbar → neutrale Namen vor HTTPS (§3.3 Nr. 4). Schreiben aus dem Browser nur mit POST-Schutz (Token im Header, §3.3 Nr. 4). Mehraufwand ~1–2 Sitzungen (Web-Ausgabe, Service Worker, HTTPS, Prüfung der Plugins im Web) |
| D-b Dieselbe App als Windows-Programm | Flutter baut ein Windows-Programm, Verbindung über den Tunnel | eine Oberfläche, Programm-Gefühl. Benachrichtigung nur, solange das Programm läuft: dafür Tray und Autostart nötig und ein **eigener** Meldeweg über den Tunnel (FCM gibt es für Windows-Programme nicht). Visual Studio Community (kostenfrei für Einzelpersonen). Mehraufwand geschätzt ~2–3 Sitzungen |
| D-c tkinter-GUI bleibt | auf die lebenden Reiter verschlankt | du kennst sie. Aber sie muss vom Scheduler getrennt werden und am Desktop **alle** Reiter über den Tunnel vom NB lesen statt aus der eigenen DB; danach **zwei Oberflächen** pflegen (jede neue Anzeige, Lage-Reiter, Farben E-294, Charts zweimal). Benachrichtigung eigens bauen. Größter Aufwand |
| D-d Keine Desktop-Oberfläche | am Desktop nur Handy, Mail, Statusseite | kleinster Bau. Am großen Bildschirm kein Dashboard. **Keine Desktop-Benachrichtigung** — die CLAUDE.md-Anforderung entfiele (mit deinem Ja) |

**Empfehlung D-a:** derselbe Code und derselbe Meldeweg wie am Handy (FCM), dazu der ohnehin vorgesehene Rückfall aus E-291 — damit bekommst du die
Desktop-Oberfläche und die Desktop-Benachrichtigung mit dem kleinsten Mehrbau. D-b lohnt nur, wenn dir ein eigenes Programm statt eines Browser-Tabs
wichtig ist.

### 7.4 Nachprüfung D-a auf deine Rückfrage (18.12.)

**Du:** *„ja WEB App wenn diese gut aufgebaut ist. Prüfe erneut ob dies die optimale Lösung ist.“* Geprüft mit einer Recherche zum Stand Dezember 2026
(Herstellerdoku; Quellen: docs.flutter.dev/platform-integration/web/wasm · docs.flutter.dev/platform-integration/web/faq ·
firebase.google.com/docs/cloud-messaging/flutter/client · learn.microsoft.com/microsoft-edge/progressive-web-apps/ux ·
learn.microsoft.com/DeployEdge/microsoft-edge-browser-policies/backgroundmodeenabled · web.dev/articles/push-notifications-faq ·
tailscale.com/kb/1312/serve · tailscale.com/kb/1153 (HTTPS, CT-Protokoll) · pub.dev/packages/fl_chart · syncfusion.com/sales/communitylicense ·
Einstellung Windows-Subsystem für Android: theregister.com 05.03.2024).

**Gegenprüfung 18.12.:** 4 Muss-Befunde eingearbeitet — Rückfall war als Automatik angelegt (jetzt nach Rücksprache); die Abnahme-Schwellen legen fest,
was „gut“ heißt, und gehören darum **dir** (§7.5); offline fehlte der letzte Datenstand (Nachtrag E-292); eine zitierte „Projektregel“ gab es nicht.

**Ergebnis: D-a bleibt die beste Lösung — aber nur mit fünf Bauvorgaben, die Flutter Web nicht von selbst mitbringt.** Ein Dashboard mit Kacheln, Listen,
Charts und Formularen ist genau der Fall, für den Flutter Web gedacht ist; schwach ist es bei Dokument-Inhalten, Browsersuche und Erstladezeit.
Verglichen:

| Weg | Urteil |
|---|---|
| **Flutter Web als installierte PWA in Edge** | eigenes Fenster, Taskleiste, Startmenü, Autostart; Push über FCM auch bei geschlossenem Fenster, **solange Edge im Hintergrund läuft**; ein Update am NB gilt sofort überall; gleicher Code und gleicher Meldeweg wie am Handy → **beste Lösung** |
| Flutter-Windows-Programm (gleicher Code) | kein FCM: Meldung nur über einen eigenen Weg durch den Tunnel, solange es im Tray läuft; dazu jedes Update neu bauen und verteilen, Tray/Autostart nur über Fremdpakete → **Rückfall** |
| eigene schlanke Weboberfläche (Flask/htmx) | leicht, echter Text — aber zweite Oberfläche, doppelte Pflege → nur, wenn Flutter insgesamt scheitert |
| Android-App unter Windows | **entfällt:** Microsoft hat das Windows-Subsystem für Android am 05.03.2025 eingestellt |

**Fachlich vorgegeben — Bauvorgaben für „gut aufgebaut“** (sonst ist D-a nicht gut):
1. **Edge als PWA, WebAssembly-Build** (`--wasm`; Edge ist vorinstalliert und nutzt WebAssembly von selbst); **Edge-Hintergrundmodus** an — sonst kommt
   nach einem Neustart kein Push, bis Edge einmal offen war. Folge: Edge läuft dauerhaft im Hintergrund. Ob sich das **Fenster** bei der Anmeldung selbst
   öffnet (Autostart), ist deine Einstellung in Edge, keine Vorgabe; Abnahme 6 prüft den Push ohne Öffnen.
2. **Ein eigener Service Worker** für FCM **und** den Zwischenspeicher der App-Hülle (Flutter legt keinen mehr an), dazu der **letzte Datenstand lokal
   mit Zeitstempel** (Nachtrag E-292: „Stand vor x min, keine Verbindung“) — sonst zeigt die App bei NB-Ausfall nur eine weiße Seite. Ressourcen und
   Schriften **lokal ausliefern** statt von Google-Servern nachladen (Schalter je SDK-Fassung beim Bau prüfen). Die aktive Meldung bei NB-Ausfall bleibt
   OB13.
3. **Plattformneutraler Code** (`dart:js_interop`/`package:web`, Benachrichtigung hinter einer Schnittstelle) — dann ist der Rückfall Windows-Programm
   eine Bauvariante, kein Umbau.
4. **Charts mit `fl_chart`** (MIT-Lizenz, keine Registrierung); die Indikatoren rechnet ohnehin das NB. *Nicht* Syncfusion: deren Gratis-Lizenz prüft die
   Berechtigung über ein LinkedIn-/Xing-Profil — unnötige Datenweitergabe (Datensparsamkeit wie E-292), und `fl_chart` reicht.
5. **Zugang wie §3.3 Nr. 4:** NB-Port nur lokal, Auslieferung über **Tailscale Serve mit HTTPS** (für Service Worker und Push Pflicht; Web-Push stellt in Edge
   Microsofts Push-Dienst zu, er sieht nur verschlüsselten Inhalt);
   Schreibaktionen **zusätzlich** über den Kopf `Tailscale-User-Login`, den Serve setzt und nicht fälschen lässt (in §3.3 Nr. 4 war er nur Alternative —
   hier bewusst verschärft; Voraussetzung: Geräte nicht getaggt; ein Prozess am NB selbst könnte ihn über 127.0.0.1 umgehen, darum bleibt das Token).
   **Keine neue Entscheidung:** HTTPS über Serve gehört zur gewählten Option D-a (§7.3) und stand schon in §3.3 Nr. 4 („neutrale Namen vor HTTPS“). Folge, offen genannt: Gerätename und Tailnet-Name stehen im öffentlichen
   Zertifikatsprotokoll — darum zufälliger Tailnet-Name und neutraler NB-Name **vor** dem Einschalten; Zugriff von außen bleibt unmöglich.

**Abnahme im Bau (P3)** — die Schwellen legen fest, was „gut aufgebaut“ heißt; **du bestätigst sie** (§7.5). Fachlich gesetzt ist nur 16 ms (= 60 Bilder/s):

| # | Prüfung | Schwelle |
|---|---|---|
| 1 | Laden über den Tunnel | erster Aufruf bedienbar ≤ 3 s, folgende ≤ 1 s; WebAssembly aktiv |
| 2 | Chart und Liste | 1.000 Kerzen + 3 Indikatoren verschieben/zoomen flüssig (95 % der Bilder ≤ 16 ms); 100 Assets ruckelfrei, Sortieren/Filtern < 0,1 s |
| 3 | Layout | Liste und Detail nebeneinander bei 1280 und 1920 px Breite, Windows-Skalierung 125 % und 150 %, nichts abgeschnitten |
| 4 | Bedienung | Tastatur (Tab, Enter/Esc, Pfeile), Suche in der App (Strg+F des Browsers findet nichts), Mausrad, Tooltip im Chart, Begründungen markier- und kopierbar |
| 5 | Adressen | jede Ansicht eigene Adresse; F5, Zurück/Vor; Klick auf die Benachrichtigung öffnet die richtige Ansicht |
| 6 | Push | Fenster zu: 10 von 10 Meldungen ≤ 60 s; nach Windows-Neustart ohne Öffnen ebenso; Verhalten bei „Nicht stören“ beschrieben |
| 7 | NB weg | Hülle und letzter Datenstand laden aus dem Speicher, „Stand vor x min, keine Verbindung“, Schreiben gesperrt, nach Rückkehr nichts doppelt ausgeführt |
| 8 | Schreiben | Prüfung über `Tailscale-User-Login`, Rückfrage alt → neu, Quittung (E-296) |
| 9 | Update | nach einem Update am NB beim nächsten Start die neue Fassung, kein Mischstand |

**Rückfall:** Scheitert ein einzelner Punkt → gezielt beheben (z. B. Chart-Bibliothek wechseln) — fachlich. Scheitern **6 oder 7 grundsätzlich**, wird der
Rückfall **mit dir abgestimmt**; Empfehlung dann: Windows-Programm aus demselben Code (D-b; Meldung über einen eigenen Weg durch den Tunnel, kein FCM,
kein HTTPS). Scheitert Flutter insgesamt → Empfehlung schlanke Weboberfläche (Flask/htmx), ebenfalls nach Rücksprache.

### 7.5 Deine Entscheidung — OB12-G: Was heißt „gut aufgebaut“? (die Abnahme-Schwellen)

**✔ Entschieden 18.12.: G-a wie vorgeschlagen (E-299). OB12 ist damit abgeschlossen.**

| Option | was | Auswirkung |
|---|---|---|
| **G-a Schwellen wie §7.4** *(Empfehlung)* | Laden ≤ 3 s / ≤ 1 s, Sortieren/Filtern < 0,1 s, Chart 16 ms, Push 10 von 10 in ≤ 60 s auch nach Neustart, Layout 1280/1920 px bei 125/150 %, Tastatur/Adressen/NB weg/Schreiben/Update wie Tabelle | die Web-App muss sich anfühlen wie ein Programm und darf keine Meldung verlieren; das ist, was „gut“ im Alltag heißt |
| G-b strenger | z. B. Laden ≤ 2 s, Push ≤ 30 s | mehr Bauaufwand (Vorladen); die Push-Zeit hängt teils an Google/Microsoft und ist nicht voll steuerbar — Risiko, an einer Schwelle zu scheitern, die nicht an uns liegt |
| G-c lockerer | z. B. Laden ≤ 5 s, Push ≤ 5 min | leichter zu erfüllen; 5 min Verzug ist bei REGEL0 (stündlich) tragbar, bei [ALARM] nicht |

**Empfehlung G-a:** Dort unterscheidet sich eine Web-App nicht mehr spürbar von einem Programm, und [ALARM] kommt noch rechtzeitig.

## 8. OB13 — Systemzustand und Ausfall des NB (Fassung 2 nach Gegenprüfung, 18.12.) ✔ (E-300–E-302)

**Frage:** Woran erkennst du in App und Mail, wie frisch ein Stand ist — und wer meldet es, wenn das NB **selbst** ausfällt? Push und Mail kommen beide
vom NB; ein totes NB kann seinen Ausfall nicht melden (§5.2 Nr. 11). Rahmen: Nutzerentscheidung **13.07.: kein Windows-Dienst, kein Auto-Restart, der
Mensch bleibt in der Schleife** (Grund damals: eine kaputte Neustart-Schleife wäre selbst ein stilles Fehlerbild); E-292 Nachtrag (ohne Tunnel letzter
Stand); E-295 (Kennungen, kein Doppelversand, S-c); E-298 (NB künftig ohne Fenster, Watchdog misst den Scheduler).

**Gegenprüfung 18.12. (Fassung 1 → 2), 6 Muss-Befunde und 14 Hinweise eingearbeitet:**
- Die NB-Kontrolle K-OB13-1 war unsichtbar (ohne `status`) und hätte die Suite abbrechen lassen; ihr Nachweis ließ Deckel und Akkubetrieb aus.
- Beim externen Wächter waren Kennung, Zustellweg und Doppelversand nicht zu Ende gedacht (E-295).
- Die Option **Apps Script** war unfair schwach dargestellt — sie ist jetzt die Empfehlung.

### 8.1 Bestand heute (Inventar 18.12., Code nur gelesen)

**Kernbefund: Fällt das NB oder die Anwendung aus, meldet das keine Stelle, solange der Ausfall dauert.** Die einzige Ausfallmail („STUNDEN STILLSTAND“,
ab 45 min Lücke) schickt das NB selbst — **nach** dem Neustart, 15 min nach dem Start. Jüngster Fall: **03.12. 07:46 bis 04.12. 14:02, 30,3 h**, erfahren erst
über diese Mail.

| Ausfall | heute | erfährst du es unterwegs? |
|---|---|---|
| Programm stürzt ab | kein Neustart (13.07.), Tray rot — nur am NB-Bildschirm sichtbar | erst nach deinem Neustart |
| Scheduler steht, GUI lebt | Tray bleibt **grün** (Herzschlag nur von der GUI); Statusseite: veraltete Preise ab 30 min, Job-Alter gelb ab 26 h | nur, wenn du die Statusseite öffnest |
| Fenster geschlossen | alles steht, Watchdog endet mit, **nichts wird rot** | erst nach dem Neustart |
| Windows-Neustart/Update | **kein Autostart** im Repo | erst nach dem Neustart |
| Strom/Akku/Standby | keine Schlafsperre im Code. Befund 2.482: drei Lücken in 72 h (10,2 %), Kandidaten Standby, Neustart, Abmeldung, Speichermangel — nicht bewiesen | erst nach dem Aufwachen |
| Internet am NB weg | Jobs scheitern; Ereignismails (Stillstand, Jobfehler) **gehen verloren**; Zustandsmails mit Sperre nur bei Erfolg kommen beim nächsten Lauf wieder | teils |
| Mailversand scheitert | nur Log; **kein zweiter Kanal** | nein |
| Platte voll | **nicht überwacht** (freier Speicher nur im Teilexport auf Anforderung) | kaum |
| Datenquelle tot | Kurse: „KEINE ANALYSE“ nach ~15–30 min; übrige Quellen: Datenfrische 06:40 (bis 24 h) | ja |
| Job fehlt still | nur gelbe Anzeige ab 26 h | nein |

- **„Stand vor x min“ je Bereich gibt es heute nicht**; die Statusseite zeigt „zuletzt aktualisiert“ in **Browserzeit**.
- **Ein externer Wächter existiert nicht**; der Watchdog hat keinen Mailweg.

### 8.2 Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar)

1. **„Stand vor x min“ an jedem Bereich** der App (Pflicht, §2 OB13): jeder Datenstand trägt den **Zeitstempel des NB** (UTC); die App rechnet das Alter
   gegen die eigene Uhr und prüft bei Verbindung die Uhrabweichung. Oben in der App ein **Systemzustand**: Alter des NB-Herzschlags, offene Störungen,
   letzter Abgleich.
2. **Der Herzschlag kommt aus einem Scheduler-Job** (nicht aus der GUI, nicht aus einem eigenen Faden) — nur so wird „Programm hängt“ erkannt. Für den
   externen Wächter (Nr. 4) wird das **vorgezogen**: das Lebenszeichen nach außen schickt der Scheduler selbst, unabhängig vom späteren Umbau des
   Watchdogs (E-298 Nr. 1).
3. **Was das NB noch melden kann, meldet es:**
   - **Postausgang mit Nachsenden:** eine Mail, die wegen fehlenden Netzes nicht rausgeht, wird gespeichert und nachgesendet, gekennzeichnet „verspätet,
     entstanden …“. Der Postausgang setzt die Sperre der Mailart (sonst Doppelversand, E-295). Eine nachgesandte [HANDLUNG] mit abgelaufener Frist
     (E-56) kommt als „Frist abgelaufen“, nicht als Handlung.
   - **Mailversand scheitert dauerhaft** (z. B. Zugang widerrufen): [SYSTEM]-Klingel über FCM — eine Aufgabe nach S-c.
   - **Freier Speicher** wird mitgeprüft; zu wenig → [SYSTEM]. Die Schwelle ist technisch und wird beim Bau gesetzt.
4. **Was das NB nicht melden kann** (tot, Strom, Internet am NB weg, Windows-Neustart, Scheduler steht), meldet ein **Wächter außerhalb** (§8.3). Dabei:
   - **ein Ausfall, eine Alarmmeldung:** der Wächter ist der **einzige** Live-Melder. Stürzt das Programm ab, meldet der Watchdog das **an den Wächter**
     (sofortiges „Fehler“-Signal) statt selbst zu mailen; keine Erinnerungen, **keine** „wieder da“-Meldung des Wächters. Die Stillstand-Mail nach dem
     Neustart bleibt und ist der **Abschluss** (nennt „extern gemeldet um …“) — eine begründete **Ausnahme** zu „ein Ereignis, eine Mail“ (§5.2 Nr. 5),
     weil der Absender unabhängig sein muss;
   - **planmäßig beendet ist kein Ausfall:** beim normalen Beenden (Pull, USB-Kopie, Urlaub) meldet sich das NB beim Wächter ab; bei W-a geht das nur von
     Hand im Dashboard des Dienstes (sonst Fehlalarm);
   - übertragen wird **nur ein Lebenszeichen** (neutraler Absendername), nie Bestände, Beträge oder Text; einzig der Zustand „Hebel offen ja/nein“, wo der
     Wächter ihn auswerten kann (W-b);
   - **Kennung:** [ALARM], wenn beim letzten Lebenszeichen eine Hebel-Position offen war (Schutz blind, E-295), sonst [SYSTEM] — *Lesart:* der letzte
     bekannte Zustand gilt; ist er unbekannt (W-a), immer [ALARM];
   - **Schwelle:** höchstens die heutigen 45 min, so kurz wie die Wartungslücken erlauben — gemessen beim Bau aus dem Laufzeitprotokoll (eine Schwelle ist
     eine Messung). Mit Abmeldung beim planmäßigen Beenden fallen Wartungsneustarts ohnehin weg. Zur Einordnung: 45 min sind bei offenem Hebel drei
     verpasste Läufe der Hebelführung;
   - **Zustellung:** Mail an dein übliches Postfach (wie alle Systemmails) mit Kennung vorn; die FCM-Klingel nur, wo der Wächter FCM ohne den Schlüssel
     vom NB senden kann (E-292: der Schlüssel verlässt das NB nie);
   - **von außen ist „NB tot“ nicht von „Internet am NB weg“ zu unterscheiden** — das kann nur ein Gerät im selben Netz (NAS, Raspberry Pi).
5. **Standby ist eine Einstellung, kein Code:** ob Standby, Ruhezustand oder Deckel-Zuklappen das NB anhalten, prüft die manuelle NB-Kontrolle
   **K-OB13-1** (nur lesen, `powercfg /query`, Netz **und** Akku; keine Ursachensuche im Ereignisprotokoll — deine Vorgabe 20.09.). Steht dort Standby an,
   kannst du es in den Energieoptionen sofort selbst ändern (kein Code, E-206 berührt es nicht); eine Schlafsperre im Programm wäre die Folgeoption gegen
   Leerlauf-Standby (nicht gegen den Deckel).
6. **Bau in P3** (bis auf die Einstellung in Nr. 5); am Betrieb ändert sich jetzt nichts. Konten bzw. Skripte in deinem Google-Konto legst **du** an
   (ich lege keine Konten an).

### 8.3 Deine Entscheidung 1 — OB13-W: Wer meldet, wenn das NB selbst ausfällt? ✔ **W-b (E-300, 18.12.)**

| Option | was | Auswirkung |
|---|---|---|
| **W-b Wächter-Skript in deinem Google-Konto** *(Empfehlung)* ✔ **gewählt** | ein kleines Google-Apps-Script im Konto, über das das NB schon mailt: es nimmt das Lebenszeichen über eine geheime Adresse an (kein Schlüssel am NB) und prüft alle 5 min dessen Alter | **kein neuer Anbieter, kein neues Konto** — Google hat die Mails ohnehin. Betreff frei, also **[ALARM]/[SYSTEM] vorn** wie E-295; kennt „Hebel offen ja/nein“ aus dem Lebenszeichen; **Abmeldung beim planmäßigen Beenden** möglich, also keine Fehlalarme bei Wartung. FCM-Klingel ggf. über dein eigenes Google-Konto (beim Bau prüfen, ob das Firebase-Projekt dazu passt). Google gibt keine Zusage für die Pünktlichkeit der Zeitauslöser; das Skript (~50 Zeilen) liegt in deinem Konto und muss mitgepflegt werden. Bau mittel |
| W-a Totmannschalter healthchecks.io | das NB pingt den Dienst; bleibt der Ping aus, mailt der Dienst (Kanäle auch ntfy, Telegram, Signal — kostenfrei) | Bau klein; quelloffen (ließe sich später selbst betreiben). Aber: **neuer Anbieter mit Konto** (Ein-Personen-Firma in Lettland, Server bei Hetzner, Sicherungen bei AWS; keine Zusage, Kündigung jederzeit möglich laut Bedingungen); Betreff fest („DOWN \| Name“), Kennung nur im Namen, **Hebel-Zustand unbekannt → immer [ALARM]**; „wieder da“-Meldung muss abgeschaltet werden; **planmäßiges Beenden nur von Hand pausierbar**, sonst Fehlalarm. Übertragen: Ping, Zeit, IP, Absendername |
| W-c Die Handy-App wacht | die App fragt im Hintergrund alle ≥ 15 min das NB | kein Dritter. Android verzögert Hintergrundarbeit im Ruhezustand stundenlang und drosselt eine 8 Tage nicht geöffnete App auf 1× täglich (abmilderbar mit „Akku uneingeschränkt“ oder Widget); Fehlalarm, wenn das Handy selbst kein Netz hat. **Als alleiniger Wächter ungeeignet** — die App-Anzeige „Stand vor x min“ (Nr. 1) ist ohnehin der zweite Weg |
| W-d Kein externer Wächter | nur §8.2 Nr. 1–3 | kein Dritter. Einen Totalausfall merkst du erst beim Blick in die App („Stand vor 30 h“) oder nach dem Neustart — wie am 03./04.12. |

Weitere kostenlose Dienste (Better Stack, Monitor.io/ex Cronitor, Dead Man's Snitch) gleichen W-a, sind im Gratisumfang aber kleiner; ein Gerät im Haus
(NAS/Pi) ginge zusätzlich, nur falls vorhanden.

**Empfehlung W-b:** der Wächter meldet einen Totalausfall **unterwegs und von selbst**, hält dabei **alle Regeln aus E-295** ein (Kennung vorn,
[ALARM] nur bei offenem Hebel, keine Fehlalarme bei Wartung, keine Entwarnung mit Alarm-Kennung) und braucht **keinen neuen Anbieter**. W-a ist kleiner
gebaut, verletzt aber zwei dieser Regeln und bringt ein weiteres Konto.

**Präzisierungen nach Gegenprüfung von E-300 (18.12.):** Abschluss-Mail mit [ENTWARNUNG], wenn der Wächter gemeldet hat; leise [ENTWARNUNG] nach
Netzrückkehr, wenn keine Prozesslücke entstand; Abmeldung nur ausdrücklich mit Ablaufzeit, nie über Exit-Code/Herunterfahren; Skript-Adresse ist ein
Geheimnis wie `.env`; FCM-Klingel aus dem Skript ist eine eigene Bauentscheidung (zweites Geheimnis), bis dahin Mail — Wortlaut in E-300.

### 8.4 OB13-S: Wie kommt das Programm nach Absturz oder Windows-Neustart wieder in Gang? (Fassung 3, 18.12.: S1 entfällt als Wahl, E-301; S2 bleibt)

*Gegenprüfung Fassung 1 → 2: 5 Muss-Befunde (falsche Handlungsanweisung beim Absturz, fehlende Regel „trennen, nicht abmelden“, Tailnet-Beschränkung
nicht von selbst, zwei Fragen vermischt, verdeckte Wahl in Nr. 2) und 10 Hinweise eingearbeitet. Die Frage ist jetzt in **zwei** Entscheidungen geteilt.*

**Bestand:** Start heute nur von Hand (Verknüpfung → Watchdog → Programm). Kein Autostart, keine Aufgabe, kein Dienst. Der Watchdog braucht eine
**angemeldete** Sitzung (Tray). Nach einem Update-Neustart steht Windows am **Anmeldebildschirm**. Ist das Programm tot, gibt es unterwegs **weder
Statusseite noch „App neu starten“** (beide leben im Programm). Gerät: ThinkPad T440 — offiziell nicht Windows-11-fähig (CPU 4. Generation, TPM 1.2),
läuft also vermutlich unter Windows 10 (Support endete 10/2025, Sicherheitsupdates nur mit ESU-Registrierung). Edition, Version, BitLocker, Kontoart und
Tailscale „unbeaufsichtigt“ sind unbekannt → Lesepunkte in K-OB13-1.

**Fachlich vorgegeben (keine Entscheidung für dich, widersprechbar):**
1. **Die Haltung vom 13.07. bleibt:** kein Dienst, **kein Neustart nach Absturz**, nichts „bei Fehler neu starten“. *Lesart:* ein **einmaliger Start bei
   der Anmeldung** ist keine Neustart-Schleife und widerspricht ihr nicht.
2. **Kein Start beim Hochfahren ohne Anmeldung** (Aufgabe „unabhängig von der Anmeldung“): das Tray wäre unsichtbar, und der Weg kommt dem am 13.07.
   abgelehnten Dienst gleich. **Wenn Autostart, dann über den Autostart-Ordner** — bei gleicher Wirkung wie die Aufgabenplanung sichtbar und einfach
   (Einstellungen › Apps › Autostart).
3. **Zwei Fehler im Startweg werden beim Bau behoben** (für jede Option): die PID-Datei bleibt nach **jedem** Neustart, jeder Abmeldung und jedem
   Stromausfall liegen und kann einen Start still verhindern — künftig wird geprüft, ob wirklich der Watchdog dahinter läuft; die Startfehler-Mail geht
   **vor** dem Fehlerfenster raus (in einer gesperrten Sitzung klickt niemand). Bis P3 gilt das Risiko weiter; auch der Alarm aus E-300 kommt erst ab P3.
4. **Bedienregeln** (in die Anleitung): eine Remote-Sitzung wird **getrennt, nie abgemeldet** — Abmelden beendet Watchdog und Programm. Nach einem
   **Absturz** startet „Neu starten“ im Tray-Menü das Programm; die Verknüpfung hilft nur, wenn auch der Watchdog weg ist. Vor einem **selbst
   ausgelösten** Neustart beim Wächter „Wartung bis …“ melden (E-300).
5. **Updates seltener:** Nutzungszeit (max. 18 h) und Pausieren (max. 35 Tage) sind deine Windows-Einstellungen; über die Einstellungen verhindern sie
   Neustarts nicht.
6. **Was eingerichtet wird, richtest du ein**; ich ändere nichts am NB. Kostenpflichtiges (z. B. Upgrade auf Pro) scheidet aus (nur kostenfrei).

#### 8.4.1 OB13-S1 Fernzugang ✔ **besteht: Chrome Remote Desktop (E-301, 18.12.)**

*Fassung 3 (18.12.): Fassung 2 schlug Windows-Remotedesktop vor und **übersah**, dass seit **16.07.2026** Chrome Remote Desktop (Google) am NB
eingerichtet ist (Regelwerksmanual „Zusätzlicher Fernzugriffsweg“, Memory). Nutzer 18.12.: „Ein Fernzugriff ist jedenfalls erforderlich und aktuell ist
dies bereits über Chrome umgesetzt.“ Remotedesktop/F-a entfällt.*

**Was am NB besteht (laut Regelwerksmanual/Memory 16.07.; den Ist-Zustand am NB liest K-OB13-1 nach — Dienst „Chrome Remote Desktop Service“
Status/Starttyp, Host-Version, „online“ nach dem letzten Neustart):** Vollzugriff auf den Bildschirm über Chrome Remote Desktop, unabhängig von Tailscale; daneben die
Statusseite über Tailscale für den schnellen Blick. Zwei getrennte Wege — fällt Tailscale aus, bleibt Chrome Remote Desktop und umgekehrt.

**Belegt:** Zugang mit Google-Konto + PIN, Sitzungen vollständig verschlüsselt, Trennen beendet die Sitzung (Google-Hilfe); Verbindung bis zum
**Windows-Anmeldebildschirm** und Anmeldung dort mit dem Windows-Passwort (Google-Cloud-Anleitung); der Host läuft als Windows-Dienst unter SYSTEM
(Chromium-Architektur). **Am T440 unbelegt:** ob der Host nach einem Neustart zuverlässig wieder „online“ ist (Nutzerberichte: „ausgegraut nach
Neustart“) — daher Lesepunkte und Probe in K-OB13-1.
Im Standby ist das NB auch so nicht erreichbar.

**Fachlich daraus:** die Bedienregeln aus §8.4 Nr. 4 gelten für Chrome Remote Desktop genauso (**trennen, nie abmelden**; **sperren mit Win+L ist
unschädlich**; nach Absturz „Neu starten“ im Tray). Der Lesepunkt „Tailscale unbeaufsichtigt“ betraf den entfallenen Remotedesktop-Vorschlag und ist
nur noch Information. Der Fernzugang hängt wie Mail und Wächter (E-300) am Google-Konto — gemeinsame Abhängigkeit, hingenommen; die Statusseite über Tailscale ist
davon unabhängig.

#### 8.4.2 Deine Entscheidung 2 — OB13-S2: Startet das Programm nach einem Windows-Neustart von selbst? (Fassung 3) ✔ **S2-b (E-302, 18.12.)**

| Option | was | Auswirkung |
|---|---|---|
| S2-a nein | du startest nach jeder Anmeldung von Hand (Verknüpfung) | wie heute; nach einem Neustart meldest du dich per Chrome Remote Desktop an und startest selbst |
| **S2-b Autostart bei deiner Anmeldung** *(Empfehlung)* ✔ **gewählt** | Verknüpfung zum Watchdog in den Autostart-Ordner (du legst sie an, **mit dem PID-Fix in P3**) | meldest du dich an — am NB oder per Chrome Remote Desktop —, startet das Programm von selbst; ein Handgriff weniger und kein vergessener Start. **Keine Anmeldedaten auf der Platte**, kein Neustart nach Absturz (13.07. bleibt). Nach einem Update-Neustart läuft es erst, wenn du dich anmeldest — ab P3 meldet der Wächter die Lücke, bis dahin nur die Stillstand-Mail danach. **Vor P3** kann die liegengebliebene PID-Datei den Autostart still verhindern; richtest du ihn früher ein, gilt: nach jeder Anmeldung Tray grün prüfen |
| S2-c S2-b + automatische Anmeldung nach Update (ARSO) | Windows meldet dich nach dem Neustart an und sperrt sofort | Update-Neustarts laufen von selbst weiter. Greift auf privaten Geräten auch bei selbst ausgelösten Neustarts. Anmeldedaten liegen kurz auf der Platte (Microsoft rät bei stehlbaren Geräten ab); hängt an BitLocker — **am T440 (TPM 1.2) unbelegt** |
| S2-d S2-b + automatische Anmeldung bei jedem Start | Windows-eigene automatische Anmeldung, danach sperren | jeder Start läuft von selbst, auch nach Stromausfall. Sicherheit am schwächsten: Passwort für Administratoren auslesbar |

**Empfehlung S2-b:** Mit Chrome Remote Desktop kannst du dich nach einem Neustart **selbst** anmelden; dann reicht der Start bei deiner Anmeldung, und
es braucht keine gespeicherten Anmeldedaten. S2-b gilt unabhängig von der Probe (hilft auch bei Anmeldung am NB); **scheitert** die Probe in K-OB13-1,
lege ich S2-c/S2-d als **Ergänzung** vor.

### 8.5 Stand O nach OB13 (18.12.)

**Alle in O vorzulegenden Entscheidungen sind getroffen** (E-291–E-302); **OB13 abgeschlossen**. Beim Bau vorgemerkt: FCM-Klingel des Wächters
(E-300 Nr. 5). Bedingt: Folgefrage aus K-O-1, S2-c/S2-d nur bei gescheiterter Probe. Zurückgestellt außerhalb von O: Zuordnungsfenster B4/Sparplan
(→ R/K), Import `Assets.xlsx` (bis P3), Schlafsperre als Folgeoption (§8.2 Nr. 5). Offen sind sonst nur zwei **Fakten** am NB, die du nachliest:
- **K-O-1** — ist die Statusseite aus dem WLAN erreichbar? Wenn ja, folgt eine kleine Frage (Bindung im nächsten NB-Bündel oder in P3, §3.3 Nr. 5).
- **K-OB13-1** — Energieoptionen, Lesepunkte, Chrome-Remote-Desktop-Probe. Scheitert die Probe, lege ich S2-c/S2-d als Ergänzung vor; zeigt sie
  Standby, änderst du die Energieoptionen selbst.

Beide sind bis 08.01.2027 fällig. Nächster Block nach Plan: **IK** (E-290), danach E, R, K/H.

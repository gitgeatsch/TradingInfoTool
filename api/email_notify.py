"""E-Mail-Benachrichtigung (U-8, 2026-07-12, siehe Basisinfos/Regelwerksmanual.md
Kap. 12) - smtplib (Python-Standardbibliothek), keine neue Abhaengigkeit.

Bewusst Gmail fest verdrahtet (smtp.gmail.com), nicht konfigurierbar - die
konzeptionelle Vorentscheidung (2026-07-11) war ein eigener "Robot"-Gmail-Account
mit App-Passwort statt eines vollen SMTP-/Mail-API-Dienstes. Ein generischer
SMTP-Host waere hier ueberdimensioniert.

P-8: fehlen Absender/App-Passwort in der Umgebung, bleibt die Funktion komplett
deaktiviert (kein Fehler, nur ein Info-Log) - Kernfunktionen der App duerfen nie
von einem optionalen Benachrichtigungs-Kanal abhaengen."""
from __future__ import annotations

import logging
import os
import smtplib
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from ui.formatting import render_detail_html

logger = logging.getLogger(__name__)

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_TIMEOUT_SECONDS = 15

_INLINE_IMAGE_CID = "liquiditaetszonen-chart"

# E-212 (01.12.2026): Nennung nach den CoinGecko-API-Bedingungen 4.1.3 - Pflicht, solange irgendein CoinGecko-Wert laeuft (Kurs-
# Rueckfall, ID-Suche, Umlauf fuer die B4-Klassen). Steht unter JEDER Mail: eine Auswahl "nur Mails mit CoinGecko-Werten" muesste
# jeden Mailbau kennen und veraltete still, sobald ein neuer dazukommt.
NENNUNG_TEXT = "Powered by CoinGecko (https://www.coingecko.com)"
NENNUNG_HTML = ('<p style="font-size:11px;color:#666666;margin-top:16px;">Powered by '
                '<a href="https://www.coingecko.com" style="color:#666666;">CoinGecko</a></p>')


def html_mit_bildern(html: str, bild_tags: str) -> str:
    """O25 (04.10.2026): jedes Bild an seine Stelle ``{{BILD:i}}``; ein Bild ohne Stelle kommt ans Ende, eine Stelle ohne
    Bild verschwindet - nie bleibt ein Platzhalter in der Mail stehen."""
    import re
    inhalt = html
    for i, tag in enumerate(bild_tags.split("<img")[1:]):
        stelle = "{{BILD:%d}}" % i
        inhalt = inhalt.replace(stelle, "<img" + tag) if stelle in inhalt else inhalt + "<img" + tag
    return re.sub(r"\{\{BILD:\d+\}\}", "", inhalt)


def send_notification_email(
    subject: str, body: str, empfaenger: str, inline_images: list[dict] | None = None, html: str | None = None,
) -> bool:
    """Best-effort - faengt JEDE Exception selbst ab (P-10: ein E-Mail-Fehlschlag
    darf niemals den eigentlichen Fehlerpfad ueberdecken oder die App zum Absturz
    bringen, egal ob es sich um einen Start-Fehler oder einen Job-Ausfall handelt,
    ueber den gerade benachrichtigt werden soll). Gibt zurueck, ob der Versand
    geklappt hat - Aufrufer koennen das fuer eigene Zwecke nutzen (z.B. Cooldown-
    Zeitstempel nur bei Erfolg aktualisieren), muessen es aber nicht auswerten.

    `inline_images` (2026-07-23, Nutzer-Wunsch: Liquiditaetszonen-Grafik auch in
    der E-Mail, nicht nur in der App; 2026-07-25 auf eine Liste umgestellt, um
    zusaetzlich die Signal-Stabilitaets-Grafik in derselben Mail unterzubringen)
    - optional Liste von `{"png": bytes, "alt": str, "filename": str}`-Dicts,
    `None`/leere Liste bewahrt fuer alle bestehenden Aufrufer den bisherigen
    reinen Text-Pfad unveraendert (kein Regressionsrisiko fuer Job-Ausfall-/
    Cash-Veto-Mails etc., die kein Bild mitgeben). Sind Bilder uebergeben, wird
    eine multipart/related-Mail mit Text-Alternative (Fallback fuer Clients ohne
    HTML/Bilder) UND je einem eingebetteten Inline-Bild gebaut - kein Anhang,
    direkt im Mailtext sichtbar, in der uebergebenen Reihenfolge.

    Echter Nutzer-Fund (2026-07-23): Gmails automatisches Dark-Mode-Farb-
    Invertieren griff sowohl den eingebetteten Chart (macht ein fast-weisses
    Diagramm mit dezenten Grautoenen praktisch unlesbar) als auch den reinen,
    unformatierten <pre>-Text an (keine Hervorhebung wie im App-Detail-Panel).
    Fix: `color-scheme`/`supported-color-schemes`-Meta-Tags erzwingen fuer
    DIESE Mail immer Light-Mode-Darstellung (unterdrueckt Gmails Invertierung
    komplett), das Bild bekommt zusaetzlich einen expliziten weissen
    Hintergrund+Rahmen (verhindert ein nahtloses Verschmelzen mit dunklem
    Mail-Chrome), und der Text nutzt dieselbe Zeilen-Hervorhebung
    (render_detail_html(), siehe ui/formatting.py) wie das App-Detail-Panel."""
    absender = os.environ.get("GMAIL_ABSENDER_ADRESSE")
    app_passwort = os.environ.get("GMAIL_APP_PASSWORT")
    if not absender or not app_passwort:
        logger.info("E-Mail-Benachrichtigung: kein Absender/App-Passwort gesetzt - übersprungen (P-8)")
        return False

    try:
        # FARBE HING AN DEN BILDERN - und das war ein Unfall (Fund 2026-08-06,
        # Nutzer-Beobachtung "die farbliche Kennzeichnung ist nicht ueberall
        # vorhanden"). Bis hierher wurde die HTML-Fassung NUR gebaut, wenn
        # `inline_images` gesetzt war; ohne Bilder ging eine reine Textmail
        # raus, ganz ohne Hervorhebung. Zwei voellig unabhaengige Dinge -
        # Bildanhang und Textformatierung - hingen an derselben Bedingung.
        #
        # Sichtbar wurde es an den Hedge-Mails: Hedge-Instrumente bekommen
        # bewusst KEINE technische Analyse und damit auch keine
        # Liquiditaetszonen-/Stabilitaets-Grafik - also nie ein Bild, also nie
        # Farbe. Dieselbe Mailstruktur sah je nach Assetklasse anders aus,
        # ohne dass das je entschieden worden waere.
        #
        # Ab jetzt: die HTML-Alternative wird IMMER gebaut. Bilder kommen
        # zusaetzlich dazu, wenn welche da sind. Die Textfassung bleibt als
        # Alternative erhalten (Clients ohne HTML), und die
        # color-scheme-Meta-Tags gelten damit fuer JEDE Mail - auch die
        # Job-Ausfall- und Z-3-Mails, die Gmails Dark-Mode-Invertierung bisher
        # ungeschuetzt ausgesetzt waren.
        bild_tags = "".join(
            f"<img src=\"cid:{_INLINE_IMAGE_CID}-{i}\" alt=\"{bild.get('alt', '')}\" "
            # max-width/height:auto (04.10.2026): ein 900 px breites Chart erzwang am Handy den seitlichen Bildlauf
            "style=\"background:#ffffff;border:1px solid #dddddd;padding:8px;margin-top:12px;display:block;"
            "max-width:100%;height:auto;box-sizing:border-box;\">"
            for i, bild in enumerate(inline_images or [])
        )
        msg = MIMEMultipart("related")
        alternative = MIMEMultipart("alternative")
        alternative.attach(MIMEText(body.rstrip("\n") + "\n\n" + NENNUNG_TEXT + "\n", "plain", "utf-8"))
        # `html` (04.10.2026, O25): eine Mail mit EIGENEM Aufbau (REGEL0) bringt ihr HTML mit; die Bilder stehen dort, wo
        # `{{BILD:i}}` steht - der Rest unten wie bisher. Ohne `html` bleibt alles wie zuvor (der Text als <pre>).
        inhalt = html_mit_bildern(html, bild_tags) if html else render_detail_html(body) + bild_tags
        html_body = (
            "<html><head>"
            "<meta name=\"color-scheme\" content=\"light\">"
            "<meta name=\"supported-color-schemes\" content=\"light\">"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
            "</head><body style=\"background:#ffffff;color:#1a1a1a;margin:0;padding:12px;\">"
            + inhalt + NENNUNG_HTML +
            "</body></html>"
        )
        alternative.attach(MIMEText(html_body, "html", "utf-8"))
        msg.attach(alternative)
        for i, bild in enumerate(inline_images or []):
            mime_bild = MIMEImage(bild["png"], "png")
            mime_bild.add_header("Content-ID", f"<{_INLINE_IMAGE_CID}-{i}>")
            mime_bild.add_header(
                "Content-Disposition", "inline",
                filename=bild.get("filename", f"grafik-{i}.png"),
            )
            msg.attach(mime_bild)
        msg["Subject"] = subject
        msg["From"] = absender
        msg["To"] = empfaenger
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=SMTP_TIMEOUT_SECONDS) as server:
            server.starttls()
            server.login(absender, app_passwort)
            server.sendmail(absender, [empfaenger], msg.as_string())
        logger.info("E-Mail-Benachrichtigung an %s gesendet: %s", empfaenger, subject)
        return True
    except Exception:
        logger.exception("E-Mail-Benachrichtigung fehlgeschlagen")
        return False

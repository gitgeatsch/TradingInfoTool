"""Versiegelte Pruefzeit ("Siegelzeit") ab 01.12.2026 - Stichtag und Inventur (E-200, 28.11.2026).

Nutzer 28.11.2026: *"ja 1. - können wir machen"* (Scheideweg-Voranalyse §23), nach der Klaerung A/B: *"Ja, so eintragen"*.

⚠️ NAME: Im Text heisst es "versiegelte Pruefzeit" (Nutzerwort). Im Code heisst es SIEGELZEIT, weil "Pruefzeit" im Befundregister
und in `bestand.py` schon den zurueckgehaltenen Zeitraum frueherer Messungen bezeichnet (z. B. 2.675 "Pruefzeit-Versatz") -
Gegenpruefung 28.11.

WOZU: Alles bis zum Stichtag ist gesehen - vom Projekt und vom Assistenten (Wissensstand bis etwa Mitte 2026). Daten AB dem
Stichtag dienen NICHT zum Erfinden, Einstellen oder Auswaehlen neuer Regeln, sondern nur dem EINEN bestaetigenden Test einer
vorab committeten Regel. Der Betrieb (REGEL0, Spot, Hebelfuehrung, Mails, Statusseite, Dashboard) nutzt die neuen Daten
unveraendert - die Siegelzeit ist eine BEWAEHRUNG, kein Tor vor der Umsetzung (E-200 B).

STUFE 1 (sofort, hier): der Stichtag und die INVENTUR. Sie DURCHSUCHT das Projekt nach SQLite-Dateien (erkannt am Dateikopf,
nicht an der Endung) und meldet jede, die Werte ab dem Stichtag traegt, aber keine Marke ``_siegelzeit`` hat (Tabelle, Muster
``_nur_betrieb`` / ``_nur_messbasis``). Was aufgezaehlt wird, veraltet (CLAUDE.md-Pruefregel 4) - deshalb wird gesucht.

STUFE 2 (vor der ersten Messung auf der Siegelzeit, eigenes Ja): die Messleser brechen auf markierten Dateien ab, ausser eine
Freigabe nennt Regel und Commit ihrer Vorabfestlegung. ⚠️ Der Riegel sitzt dann NUR am Messleser, nie an Hole-Wegen oder am
Notebook - ein Riegel an beiden legte den Betrieb still (Befund 2.528).

WAS TUN, WENN DIE SUITE NACH DEM 01.12. ROT WIRD: Eine Datei im Projekt traegt Daten ab dem Stichtag ohne Marke. Entweder
(a) es ist eine MESSKOPIE, die diese Daten tragen darf → ``markiere(pfad)`` setzt die Marke (nur am Desktop, nie in
``data/tradinginfotool.db``, nie am NB); oder (b) die Daten gehoeren dort nicht hin → nicht laden bzw. entfernen.

GRENZEN (bewusst, Gegenpruefung 28.11.):
- Nur SQLite. Rohdateien (zip, json, csv, pkl) unter ``data/`` haben keine Marke; die Inventur nennt als AUSKUNFT, welche nach dem
  Stichtag geaendert wurden.
- Der Austauschordner (Google Drive) wird NICHT durchsucht: Lesen wuerde gestreamte Dateien herunterladen, und die NB-Kopien dort
  tragen Betriebsdaten ab dem Stichtag zu Recht. Kommt eine Datei von dort ins Projekt, sieht die Inventur sie.
- ``immutable=1`` liest keine -wal-Datei. Ist eine -wal-Datei nicht leer, ist die Inventur dieser Datei UNVOLLSTAENDIG → Fehler -
  bewusst vorsichtig, auch wenn das -wal schon zurueckgeschrieben ist (laeuft die Desktop-App, kann die Pruefung deshalb rot werden).
  Ein liegengebliebenes Rollback-Journal verbirgt nichts (es haelt alte Seiten) → nur Hinweis.
- Die BETRIEBS-DB ``tradinginfotool.db`` (App, Zaehler, Fehlerstatus) traegt nach dem Stichtag zwangslaeufig neue Werte → nur
  AUSKUNFT, nie markierbar; die Messleser schneiden dort in Stufe 2 am Stichtag ab.
- Je Textform eine eigene Abfrage (ISO, DD.MM.YYYY, Ziffern), jede mit der Grenze "bis heute" - ein gemeinsames max() ueber
  gemischte Formen verdeckte in der zweiten Fassung echte Beobachtungen (Nachpruefung 28.11., Mutationstest belegt die Grenze).
- Grosse Tabellen (rowid > GROSS_ZEILEN): nur die juengsten ENDE_ZEILEN Zeilen nach rowid (neue Daten werden angehaengt). Luecken:
  Nachladen von mehr als ENDE_ZEILEN alten Zeilen nach den neuen, explizit gesetzte INTEGER PRIMARY KEY, sortierter Neuaufbau.
  ``inventur(voll=True)`` liest alles (≈ 3 min statt ≈ 11 s).
- Text-Zeitpunkte: ISO (mit T/Z), 'YYYY-MM', 'DD.MM.YYYY', Epoche als Ziffern-Text; Zahlen: s, ms, µs, ns. Nicht: Julian Day.

⚠️ OHNE SEITENEFFEKT: jede Datei wird mit ``mode=ro&immutable=1`` geoeffnet - kein Schreiben, keine -wal/-shm-Dateien. Die
Produktions-DB am Notebook wird nie beruehrt (die Suite laeuft dort nicht).
"""
from __future__ import annotations

import os
import re
import sqlite3
from datetime import datetime, timezone

STICHTAG = "2026-12-01"                                    # 00:00 UTC, E-200
MARKE = "_siegelzeit"

GROSS_ZEILEN = 2_000_000
ENDE_ZEILEN = 200_000

# Spaltennamen, die einen Zeitpunkt tragen koennen ...
_DATUM = re.compile(r"(stunde|datum|^tag$|^tag_|_tag$|zeit|date|time|^ts$|_ts$|_ms$|anker|monat|einstieg|ausstieg|_am$|_at$|"
                    r"utc|stichtag|woche|quartal|jahr)", re.I)
# ... ausser solchen, die einen Preis oder eine Menge im Namen tragen (Werte, keine Zeit - `einstieg_preis` = 1.8e9 waere sonst ein
# Fehlalarm, Gegenpruefung 28.11.) ...
_WERT = re.compile(r"(preis|kurs|volum|usd|eur|menge|betrag)", re.I)
# ... und solche, die nur sagen, WANN etwas geholt, geschrieben oder geplant wurde. Sie zaehlen NUR, wenn eine Tabelle keine andere
# Zeitspalte hat - dann IST der Abrufzeitpunkt die Beobachtung (Momentaufnahmen wie `price_cache`, `open_interest_snapshot`).
_META = re.compile(r"(geholt|gezogen|abgerufen|abruf|erstellt|geschrieben|aktualisiert|geprueft|gelesen|berechnet|"
                   r"created|fetched|updated|inserted|discovered|screened|last_success|last_error)", re.I)
# Eine Meta-Spalte ist nur dann ein ZEITPUNKT, wenn ihr Name es sagt (nicht `abruf_status`, nicht `geholt_zeilen` - Nachpruefung 28.11.)
_META_ZEIT = re.compile(r"^(geholt|gezogen|abgerufen|erstellt|berechnet|aktualisiert)$", re.I)
# Die BETRIEBS-DB am Desktop (App, Zaehler, Fehlerstatus) traegt nach dem Stichtag zwangslaeufig neue Werte und darf keine Marke
# bekommen - sie wird nur als AUSKUNFT gemeldet; die Messleser schneiden dort in Stufe 2 am Stichtag ab (Nachpruefung 28.11.)
BETRIEB = {"tradinginfotool.db"}
# Plan- und Zielspalten zaehlen nie (erste Inventur 28.11.: `signals.halte_kriterium_ziel_datum` = 2026-12-31)
_PLAN = re.compile(r"(ziel|plan|faellig|bis$)", re.I)
# Traegt eine Tabelle den Zeitpunkt, AB dem eine Information bekannt war, zaehlt dieser (Termin ist Monate vorher bekannt)
_BEKANNT = "bekannt_ab"

_AUSLASSEN = {".git", "node_modules", "__pycache__", ".venv", "venv"}
_SQLITE_KOPF = b"SQLite format 3\x00"
_ROH_ENDUNG = (".zip", ".json", ".csv", ".pkl", ".parquet", ".gz")


def _s(stichtag: str) -> int:
    return int(datetime.strptime(stichtag, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp())


STICHTAG_S = _s(STICHTAG)
STICHTAG_MS = STICHTAG_S * 1000


def ab_stichtag(wert, stichtag: str = STICHTAG) -> bool:
    """True, wenn ein einzelner Wert ein Zeitpunkt AB dem Stichtag ist (Formate siehe Kopf)."""
    if wert is None:
        return False
    sek = _s(stichtag)
    if isinstance(wert, str) and wert.strip().isdigit():
        wert = int(wert.strip())                              # Epoche als Text (TEXT-Spalte wandelt die Zahl um)
    if isinstance(wert, (int, float)):
        if wert >= 1e17:
            wert = wert / 1e6                                 # Nanosekunden -> ms
        elif wert >= 1e14:
            wert = wert / 1e3                                 # Mikrosekunden -> ms
        if wert > 1e12:
            return wert >= sek * 1000
        if 1e9 <= wert < 1e11:
            return wert >= sek
        return False
    s = str(wert).strip()
    m = re.match(r"^(\d{4})-(\d{2})(?:-(\d{2}))?", s)
    if m:
        tag = "%s-%s-%s" % (m.group(1), m.group(2), m.group(3) or "01")
        return tag >= stichtag
    m = re.match(r"^(\d{2})\.(\d{2})\.(\d{4})", s)
    if m:
        return "%s-%s-%s" % (m.group(3), m.group(2), m.group(1)) >= stichtag
    return False


def _ro(pfad: str) -> sqlite3.Connection:
    uri = "file:%s?mode=ro&immutable=1" % pfad.replace("\\", "/")
    return sqlite3.connect(uri, uri=True)


def _hat_rowid(c: sqlite3.Connection, tabelle: str) -> bool:
    try:
        c.execute('SELECT rowid FROM "%s" LIMIT 1' % tabelle).fetchall()
        return True
    except sqlite3.OperationalError:
        return False


def _nicht_leer(pfad: str) -> bool:
    try:
        return os.path.getsize(pfad) > 0
    except OSError:
        return False


def pruefe_datei(pfad: str, gross_zeilen: int = GROSS_ZEILEN, ende_zeilen: int = ENDE_ZEILEN,
                 heute: datetime | None = None, stichtag: str = STICHTAG, voll: bool = False) -> dict:
    """Eine Datenbank: {'markiert', 'treffer': [(tabelle, spalte, hoechstwert)], 'fehler': str|None, 'hinweise': [str]}.

    Gezaehlt werden nur Werte zwischen Stichtag und ``heute``: eine BEOBACHTUNG kann nicht in der Zukunft liegen; was nach heute
    datiert, ist ein Plan oder ein Kalendereintrag. ``heute`` und ``stichtag`` sind fuer Selbsttest und Generalprobe einstellbar."""
    erg = {"markiert": False, "treffer": [], "fehler": None, "hinweise": []}
    if _nicht_leer(pfad + "-wal"):
        erg["fehler"] = "Inventur unvollstaendig: -wal nicht leer (immutable liest es nicht)"
    if _nicht_leer(pfad + "-journal"):
        erg["hinweise"].append("liegengebliebenes Rollback-Journal")
    j = (heute or datetime.now(timezone.utc)).astimezone(timezone.utc)
    heute_txt = j.strftime("%Y-%m-%d")
    jetzt_s = int(j.timestamp())
    try:
        c = _ro(pfad)
    except sqlite3.Error as e:
        erg["fehler"] = "%s: %s" % (type(e).__name__, e)
        return erg
    try:
        try:
            tabellen = [r[0] for r in c.execute("SELECT name FROM sqlite_master WHERE type='table'")]
        except sqlite3.Error as e:
            erg["fehler"] = "%s: %s" % (type(e).__name__, e)
            return erg
        erg["markiert"] = MARKE in tabellen
        for t in tabellen:
            if t.startswith("sqlite_") or t == MARKE:
                continue
            try:                                              # ein Fehler in einer Tabelle ueberspringt nicht die uebrigen
                spalten = [r[1] for r in c.execute('PRAGMA table_info("%s")' % t)]
                zeit = [s for s in spalten if _DATUM.search(s) and not _WERT.search(s) and not _PLAN.search(s)]
                daten = [s for s in zeit if not _META.search(s)]
                meta = [s for s in spalten if _META.search(s) and not _PLAN.search(s) and not _WERT.search(s)
                        and (_DATUM.search(s) or _META_ZEIT.match(s))]
                abruf = meta[0] if meta else None
                if _BEKANNT in spalten:
                    anders = [s for s in daten if s != _BEKANNT]
                    ausdruecke = [('COALESCE("%s","%s")' % (_BEKANNT, anders[0])) if anders else '"%s"' % _BEKANNT]
                elif daten:
                    ausdruecke = ['"%s"' % s for s in daten]
                else:
                    ausdruecke = ['"%s"' % s for s in meta]   # Momentaufnahme: der Abruf ist die Beobachtung
                if not ausdruecke:
                    continue
                quelle = '"%s"' % t
                if not voll and _hat_rowid(c, t):
                    mx = c.execute('SELECT max(rowid) FROM "%s"' % t).fetchone()[0] or 0
                    if mx > gross_zeilen:
                        quelle = '(SELECT * FROM "%s" WHERE rowid > %d)' % (t, mx - ende_zeilen)
                for a in ausdruecke:
                    # Ein `bekannt_ab` NACH dem Abrufzeitpunkt ist berechnet (Terminkalender), nicht beobachtet. Nur ein TEXT-
                    # Abrufzeitpunkt wird verglichen; als Zahl gespeichert bleibt die Zeile drin (vorsichtig: lieber melden)
                    zusatz = (" AND (\"%s\" IS NULL OR typeof(\"%s\")!='text' OR substr(%s,1,10) <= substr(\"%s\",1,10))"
                              % (abruf, abruf, a, abruf)
                              if a.startswith(('COALESCE("%s"' % _BEKANNT, '"%s"' % _BEKANNT)) and abruf else "")
                    # JE FORM EINE EIGENE ABFRAGE (Nachpruefung 28.11.): ein gemeinsames max() ueber gemischte Textformen liefert
                    # einen Fremd- oder Zukunftswert, und die echte Beobachtung bleibt unsichtbar. Obere Grenze ist immer heute.
                    zahl_grenze = ("(({x} >= 1e17 AND {x} <= {ns}) OR ({x} >= 1e14 AND {x} < 1e17 AND {x} <= {us}) OR "
                                   "({x} > 1e12 AND {x} < 1e14 AND {x} <= {ms}) OR ({x} >= 1e9 AND {x} < 1e11 AND {x} <= {s}))")
                    gz = dict(ns=jetzt_s * 10 ** 9, us=jetzt_s * 10 ** 6, ms=jetzt_s * 1000, s=jetzt_s)
                    iso = "substr(%s,1,10)" % a
                    punkt = "(substr(%s,7,4)||'-'||substr(%s,4,2)||'-'||substr(%s,1,2))" % (a, a, a)
                    ziff = "CAST(%s AS INTEGER)" % a
                    abfragen = [
                        (iso, "typeof(%s)='text' AND %s GLOB '[12][0-9][0-9][0-9]-[0-9][0-9]*' AND %s <= '%s'%s"
                         % (a, a, iso, heute_txt, zusatz)),
                        (punkt, "typeof(%s)='text' AND %s GLOB '[0-3][0-9].[01][0-9].[12][0-9][0-9][0-9]*' AND %s <= '%s'%s"
                         % (a, a, punkt, heute_txt, zusatz)),
                        (ziff, "typeof(%s)='text' AND %s NOT GLOB '*[^0-9]*' AND length(%s) >= 10 AND %s%s"
                         % (a, a, a, zahl_grenze.format(x=ziff, **gz), zusatz)),
                        (a, "typeof(%s) IN ('integer','real') AND %s" % (a, zahl_grenze.format(x=a, **gz))),
                    ]
                    for ausdruck, bed in abfragen:
                        w = c.execute("SELECT max(%s) FROM %s WHERE %s" % (ausdruck, quelle, bed)).fetchone()[0]
                        if ab_stichtag(w, stichtag) and not _zukunft(w, j):
                            erg["treffer"].append((t, a.replace('"', ""), w))
            except sqlite3.Error as e:
                erg["hinweise"].append("Tabelle %s nicht lesbar: %s" % (t, e))
    finally:
        c.close()
    return erg


def _zukunft(w, j: datetime) -> bool:
    """Textwerte im Format DD.MM.YYYY oder als Ziffern umgehen die SQL-Grenze 'heute' - hier nachgeholt."""
    return ab_stichtag(w, (j.date().fromordinal(j.date().toordinal() + 1)).isoformat())


def _ist_sqlite(pfad: str) -> bool:
    try:
        with open(pfad, "rb") as f:
            return f.read(16) == _SQLITE_KOPF
    except OSError:
        return False


def datenbanken(wurzel: str) -> list:
    """Alle SQLite-Dateien unter der Wurzel - GESUCHT am Dateikopf, nicht an der Endung, nicht aufgezaehlt."""
    out = []
    for d, ordner, dateien in os.walk(wurzel):
        ordner[:] = [o for o in ordner if o not in _AUSLASSEN]
        for f in dateien:
            if f.lower().endswith(_ROH_ENDUNG + ("-wal", "-shm", "-journal", ".py", ".md", ".txt")):
                continue
            p = os.path.join(d, f)
            if _ist_sqlite(p):
                out.append(p)
    return sorted(out)


def rohdateien_nach(wurzel: str, stichtag: str = STICHTAG) -> list:
    """AUSKUNFT: Rohdateien (zip, json, csv, pkl ...) unter data/, die nach dem Stichtag geaendert wurden."""
    ziel = os.path.join(wurzel, "data")
    sek = _s(stichtag)
    out = []
    for d, ordner, dateien in os.walk(ziel):
        ordner[:] = [o for o in ordner if o not in _AUSLASSEN]
        for f in dateien:
            if f.lower().endswith(_ROH_ENDUNG):
                p = os.path.join(d, f)
                try:
                    if os.path.getmtime(p) >= sek:
                        out.append(p)
                except OSError:
                    pass
    return sorted(out)


def inventur(wurzel: str | None = None, gross_zeilen: int = GROSS_ZEILEN, ende_zeilen: int = ENDE_ZEILEN,
             heute: datetime | None = None, stichtag: str = STICHTAG, voll: bool = False) -> dict:
    """{'dateien', 'unmarkiert': [(pfad, treffer)], 'markiert': [pfad], 'betrieb': [(pfad, treffer)], 'fehler', 'hinweise'}.

    ``unmarkiert`` ist der Befund: Daten ab dem Stichtag in einer Datei OHNE Marke. ``betrieb``: die Betriebs-DB (BETRIEB) -
    nur Auskunft, sie traegt neue Werte zwangslaeufig."""
    wurzel = wurzel or os.path.dirname(os.path.abspath(__file__))
    erg = {"dateien": 0, "unmarkiert": [], "markiert": [], "betrieb": [], "fehler": [], "hinweise": []}
    for p in datenbanken(wurzel):
        erg["dateien"] += 1
        d = pruefe_datei(p, gross_zeilen, ende_zeilen, heute, stichtag, voll)
        if d["fehler"]:
            erg["fehler"].append((p, d["fehler"]))
        erg["hinweise"] += [(p, h) for h in d["hinweise"]]
        if d["treffer"]:
            if os.path.basename(p).lower() in BETRIEB:
                erg["betrieb"].append((p, d["treffer"]))
            elif d["markiert"]:
                erg["markiert"].append(p)
            else:
                erg["unmarkiert"].append((p, d["treffer"]))
    return erg


def stand(pfade: list) -> dict:
    """Aenderungszeit und Groesse je Datei - fuer den Nachweis, dass die Inventur nichts schreibt."""
    out = {}
    for p in pfade:
        try:
            st = os.stat(p)
            out[p] = (st.st_mtime_ns, st.st_size)
        except OSError:
            pass
    return out


def veraendert(vorher: dict) -> list:
    """Dateien, deren Aenderungszeit oder Groesse sich gegen ``vorher`` geaendert hat (oder die verschwunden sind)."""
    jetzt = stand(list(vorher))
    return [p for p, v in vorher.items() if jetzt.get(p) != v]


def markiere(pfad: str, grund: str) -> None:
    """Setzt die Marke auf eine MESSKOPIE am Desktop. Verweigert die Betriebs-DB, eine Datei ohne Grund und alles, was keine
    bestehende SQLite-Datei ist (ein Tippfehler im Pfad wuerde sonst eine neue DB anlegen)."""
    norm = os.path.normcase(os.path.abspath(pfad))
    if os.path.basename(norm) in BETRIEB or not grund.strip() or not _ist_sqlite(pfad):
        raise ValueError("Marke verweigert: %s (Betriebs-DB, ohne Grund oder keine bestehende SQLite-Datei)" % pfad)
    c = sqlite3.connect(pfad)
    try:
        c.execute('CREATE TABLE IF NOT EXISTS "%s" (hinweis TEXT, gesetzt TEXT)' % MARKE)
        c.execute('INSERT INTO "%s" VALUES (?, ?)' % MARKE, (grund, datetime.now(timezone.utc).isoformat()))
        c.commit()
    finally:
        c.close()


if __name__ == "__main__":
    import sys
    _pos = [x for x in sys.argv[1:] if not x.startswith("--")]
    e = inventur(_pos[0] if _pos else None, voll="--voll" in sys.argv)
    print("Siegelzeit ab %s · %d SQLite-Dateien durchsucht" % (STICHTAG, e["dateien"]))
    for p, t in e["unmarkiert"]:
        print("  UNMARKIERT  %s  %s" % (p, t[:3]))
    for p, t in e["betrieb"]:
        print("  Betrieb     %s  %s" % (p, t[:3]))
    for p in e["markiert"]:
        print("  markiert    %s" % p)
    for p, f in e["fehler"]:
        print("  FEHLER      %s  %s" % (p, f))
    for p, h in e["hinweise"]:
        print("  Hinweis     %s  %s" % (p, h))
    print("Befund: %s" % ("keine Datei mit Daten ab dem Stichtag ohne Marke" if not e["unmarkiert"]
                          else "%d Datei(en) mit Daten ab dem Stichtag OHNE Marke" % len(e["unmarkiert"])))

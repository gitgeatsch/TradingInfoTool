"""P22 Verwaesserung als FAKT in Mail und Statusseite (15.10.2026; Voranalyse_Spot_Neubau_04_10.md §53, §54).

Nutzer 15.10.: *"Ja, P22 bauen, pruefen und gegenpruefen"* · *"haette gerne immer die Verwaesserung auch beim Kauf"* · *"die GUI nutze
ich nur zur Wartung ... der Rest kommt alles per eMail"*.

WAS ES IST: die Umlaufmenge (Free Float, CoinGecko, ``umlaufmenge_cg.db``) heute gegen vor 90 Tagen, log und als Prozent, und ihr
Fuenftel in der B4-Klasse (H/M/S nach Marktwert, dasselbe Universum wie B4). Fuenftel 5 = staerkste, 1 = geringste Verwaesserung.

WAS ES NICHT IST: kein Ausloeser, keine eigene Mail, keine Begruendung einer Handlung (Regel 4), kein Gewicht in B4 (die B4-Regel bleibt
bitgleich). Es steht als Faktenzeile in Mails, die ohnehin eine Handlung tragen (B4, B1, B3, REGEL0-Signal = "beim Kauf"), und auf der
Statusseite.

GEMESSEN (§54.1, Betriebsform = B4-Universum und B4-Klassen, 01-06/2026): geringstes Fuenftel +5,8 log-Pp in 90 T gegen die Klasse
(p 0,015), staerkstes -3,8 (p 0,055, nicht belegt); EIN Jahr, EIN Regime. Deshalb steht der Satz MESSLAGE dabei.

DATEN: die Rechnung am Monatsstichtag schreibt ``verw_universum`` (alle Coins des B4-Universums) in ``data/spot_betrieb.db``.
Fuer Mails zwischen den Stichtagen wird der Wert HEUTE aus der Mengenreihe gelesen und an den Fuenftelgrenzen der Klasse vom letzten
Stichtag eingeordnet. Lesegrenze wie B4 (``spot_abbau._asof``: der Wert darf hoechstens 7 T alt sein). NUR LESEND auf der Mengenreihe.
"""
from __future__ import annotations

import json
import os
import sqlite3
from datetime import date, datetime, timezone

import numpy as np
import pandas as pd

TAGE = 90


def aktiv() -> bool:
    """E-212 P-b (01.12.2026): die Verwaesserung braucht 90 Tage Umlauf-VERLAUF - mit ``coingecko_umlauf_verlauf`` AUS gibt es ihn
    nicht (CoinGecko § 6.2), und jeder Eingang hier schweigt: keine Faktzeile, keine Ablage, keine Statuszeile."""
    from agent import umlauf_cache as _UC
    return _UC.verlauf_an()
MIN_ZELLE = 10                    # wie B4: ein Fuenftel nur in Klassen mit >= 10 Coins mit Wert
MESSLAGE = ("Verwässerung = wie stark die Umlaufmenge in 90 Tagen gewachsen ist (Freigaben, Ausgabe). Fakt, nicht Teil der Regel. "
            "Gemessen 01–06/2026: das geringste Fünftel lag 90 Tage später +5,8 Prozentpunkte über seiner Klasse (belegt), das "
            "stärkste −3,8 (nicht belegt) – ein Jahr, ein Marktregime")
WORT = {5: "stärkstes Fünftel", 4: "4. Fünftel", 3: "Mitte", 2: "2. Fünftel", 1: "geringstes Fünftel"}


def _ablage(ordner: str) -> str:
    from agent import spot_mitnahme as SM
    return os.path.join(ordner, SM.ABLAGE)


def schema(c: sqlite3.Connection) -> None:
    c.execute("CREATE TABLE IF NOT EXISTS verw_universum (stichtag TEXT, symbol TEXT, klasse TEXT, verw90 REAL, fuenftel INTEGER, "
              "PRIMARY KEY (stichtag, symbol))")
    c.execute("CREATE TABLE IF NOT EXISTS verw_grenzen (stichtag TEXT, klasse TEXT, grenzen TEXT, n INTEGER, PRIMARY KEY (stichtag, klasse))")


def wert(reihe: pd.Series | None, t) -> float | None:
    """log(Umlauf t / Umlauf t-90) mit der B4-Lesegrenze; None, wenn einer der beiden Werte fehlt."""
    if reihe is None:
        return None
    from agent import spot_abbau as SA
    t = pd.Timestamp(t)
    a, b = SA._asof(reihe, t), SA._asof(reihe, t - pd.Timedelta(days=TAGE))
    if not a or not b:
        return None
    return float(np.log(a / b))


def fuenftel_je_klasse(z: pd.DataFrame) -> tuple:
    """``z``: DataFrame mit ``sym``, ``kl``, ``v`` (log-Wachstum oder NaN). -> (Series Fuenftel je sym, {Klasse: (Grenzen, n)}).
    Grenzen = die 20/40/60/80-Perzentile der Klasse; dieselbe Einteilung wie die Messung (Rang in der Zelle, p > 0,8 = Fuenftel 5)."""
    q = pd.Series(np.nan, index=z.sym.values)
    grenzen = {}
    for k, g in z.groupby("kl"):
        g = g[g.v.notna()]
        if len(g) < MIN_ZELLE:
            continue
        p = g.v.rank(pct=True)
        q[g.sym.values] = np.clip(np.ceil(p.values * 5), 1, 5)
        grenzen[k] = ([float(x) for x in np.quantile(g.v.values, [0.2, 0.4, 0.6, 0.8])], int(len(g)))
    return q, grenzen


def speichere(c: sqlite3.Connection, stichtag: str, z: pd.DataFrame, reihen: dict) -> int:
    """Am B4-Stichtag: Verwaesserung fuer das ganze Universum ``z`` (sym, kl) - schreibt nur verw_universum / verw_grenzen."""
    if not aktiv():                                          # E-212: keine Ablage ohne Umlauf-Verlauf
        return None
    schema(c)
    z = z[["sym", "kl"]].copy()
    z["v"] = [wert(reihen.get(s), stichtag) for s in z.sym]
    z["v"] = z.v.astype(float)
    q, grenzen = fuenftel_je_klasse(z)
    c.execute("DELETE FROM verw_universum WHERE stichtag=?", (stichtag,))
    c.executemany("INSERT INTO verw_universum VALUES (?,?,?,?,?)",
                  [(stichtag, s, k, None if v != v else float(v), None if q[s] != q[s] else int(q[s])) for s, k, v in zip(z.sym, z.kl, z.v)])
    c.execute("DELETE FROM verw_grenzen WHERE stichtag=?", (stichtag,))
    c.executemany("INSERT INTO verw_grenzen VALUES (?,?,?,?)", [(stichtag, k, json.dumps(g), n) for k, (g, n) in grenzen.items()])
    return int(z.v.notna().sum())


def _einordnen(v: float, grenzen: list) -> int:
    return int(1 + sum(v > g for g in grenzen))


def _binance(symbol: str) -> str:
    from agent import spot_abbau as SA
    try:
        return SA._zuordnung().get(symbol, (symbol, 1.0))[0]
    except Exception:                                            # noqa: BLE001
        return symbol


# ══ P22c Freigabe-Rhythmus (15.10.2026, Spot §55) - Fakt ueber die VERGANGENHEIT, kein Kalender ═══════════════════════════════
# Regel wie in der Rueckschau p55_rhythmus_voranalyse.py gemessen (nichts neu gewaehlt):
SPRUNG = 0.01                             # Ereignis: Umlauf >= +1 % gegen den Vortag; Ereignistage mit <= 3 T Abstand = EIN Ereignis
BAENDER = {"monatlich": (26, 35), "vierteljährlich": (80, 100), "wöchentlich": (6, 8)}
# Rueckschau 15.10.2026 (Desktop-Reihe 09/2025-09/2026): naechster Termin = letztes Ereignis + Median-Abstand, Treffer +-3 T
# KORREKTUR 15.10. (Pruefstand p22c C2): die Zahl stammt aus der Rueckschau MIT DIESEM CODE. Die Voranalyse p55 kannte die Mindestlaenge
# von 30 T nicht und zaehlte einen Fall mehr (XUSD am 22. Datentag, woechentlich): 74 % von 23 -> hier 77 % von 22. Monatlich gleich.
TREFFER = {"monatlich": (88, 76), "wöchentlich": (77, 22)}           # (Prozent, Faelle); Zufallsdatum 21 bzw. 22 % (p55)


def ereignisse(r: pd.Series) -> pd.DatetimeIndex:
    r = r.sort_index()
    if not len(r):
        return pd.DatetimeIndex([])
    r = r.reindex(pd.date_range(r.index[0], r.index[-1], freq="D")).ffill(limit=3)
    p = r.pct_change(fill_method=None)
    t = p.index[(p >= SPRUNG).values]
    if not len(t):
        return pd.DatetimeIndex([])
    return pd.DatetimeIndex([t[0]] + [b for a, b in zip(t[:-1], t[1:]) if (b - a).days > 3])


def rhythmus(r: pd.Series | None, heute) -> dict | None:
    """Lebender Rhythmus der Freigaben bis ``heute`` (nur Vergangenheit) - oder None."""
    if r is None:
        return None
    heute = pd.Timestamp(heute)
    r = r[r.index <= heute]
    if len(r) < 30:
        return None
    ev = ereignisse(r)
    e = ev[ev > heute - pd.Timedelta(days=365)]
    if len(e) < 4:
        return None
    ab = np.diff(e.values).astype("timedelta64[D]").astype(int)
    for name, (lo, hi) in BAENDER.items():
        im = (ab >= lo) & (ab <= hi)
        if im.mean() >= 0.7 and im[-2:].all() and (heute - e[-1]).days <= hi + 5:
            med = int(np.median(ab[im]))
            rr = r.sort_index()
            rr = rr.reindex(pd.date_range(rr.index[0], rr.index[-1], freq="D")).ffill(limit=3)
            g = rr.pct_change(fill_method=None).reindex(e)
            return {"art": name, "n": int(len(e)), "abstand": med, "letzte": e[-1].date(), "naechste": (e[-1] + pd.Timedelta(days=med)).date(),
                    "je_freigabe": float(np.nanmedian(g.values)), "heute": heute.date()}
    return None


def rhythmus_text(rh: dict | None) -> str | None:
    if not rh:
        return None
    t = "Freigaben zuletzt %s (%d in 12 Monaten, je etwa %s), zuletzt am %s" % (
        rh["art"], rh["n"], ("%+.1f %%" % (100 * rh["je_freigabe"])).replace(".", ","), rh["letzte"].strftime("%d.%m.%Y"))
    if (rh["heute"] - rh["naechste"]).days > 3:
        t += "; bei gleichem Rhythmus wäre die nächste um den %s fällig gewesen – noch keine sichtbar" % rh["naechste"].strftime("%d.%m.%Y")
    else:
        t += "; bei gleichem Rhythmus die nächste um den %s" % rh["naechste"].strftime("%d.%m.%Y")
    tr = TREFFER.get(rh["art"])
    if tr:
        t += " (rückgeschaut lag ein so abgeleiteter Termin in %d %% von %d Fällen auf ±3 Tage richtig; Fakt aus der Vergangenheit, kein Kalender)" % tr
    else:
        t += " (dieser Rhythmus ist nicht rückgeprüft; Fakt aus der Vergangenheit, kein Kalender)"
    return t


def alle_reihen(ordner: str) -> tuple:
    """P22b: (Reihen der Hauptreihe UND der Zusatztabelle, Menge der Zusatz-Symbole). Die Hauptreihe hat Vorrang. Nur lesend.
    ⚠️ NUR fuer Verwaesserung und Rhythmus - die B4-Klassen und turnover lesen weiter allein ``umlaufmenge`` (Grundgesamtheit, §57)."""
    from agent import spot_abbau as SA
    from agent import umlauf_zusatz as UZ
    haupt = SA._umlauf(ordner)
    zus = {s: r for s, r in UZ.reihen(ordner).items() if s not in haupt}
    return {**zus, **haupt}, set(zus)


ZUSATZ_VERMERK = "angewandt, nicht auf diesem Coin gemessen – außerhalb der Binance-Messmenge"


def fakt(ordner: str, symbol: str, heute: date | None = None, reihen: dict | None = None, zusatz: set | None = None) -> dict | None:
    """Die Verwaesserung eines Coins als Fakt: {'heute', 'fuenftel', 'klasse', 'stichtag', 'v_stichtag', 'q_stichtag', 'text'} oder
    {'text': Grund} wenn nichts da ist. ``symbol`` = Bestand- oder Binance-Symbol (Zuordnung wie B4). Scheitert nie."""
    if not aktiv():                                          # E-212: keine Faktzeile ohne Umlauf-Verlauf
        return {"symbol": symbol, "text": None, "aus": True}
    try:
        heute = heute or datetime.now(timezone.utc).date()
        b = _binance(symbol)
        zusatz = set(zusatz or ())                              # G19 (07.11.2026): wer ``reihen`` mitgibt, gibt die Zusatz-Menge mit (P22b-Vermerk)
        if reihen is None:
            reihen, zusatz = alle_reihen(ordner)
        r = (reihen.get(b) if reihen else None)
        if r is None and reihen and symbol in reihen:            # Zusatz-Coins tragen das Watchlist-Symbol
            r, b = reihen[symbol], symbol
        v = wert(r, heute)
        aus = {"symbol": symbol, "reihe": b, "hat_reihe": r is not None, "heute": v, "fuenftel": None, "klasse": None, "stichtag": None,
               "v_stichtag": None, "q_stichtag": None, "zusatz": b in zusatz}
        p = _ablage(ordner)
        if os.path.exists(p):
            from agent import spot_mitnahme as SM
            c = SM._ro(p)
            try:
                if c.execute("SELECT 1 FROM sqlite_master WHERE name='verw_universum'").fetchone():
                    aus["universum_da"] = bool(c.execute("SELECT 1 FROM verw_universum LIMIT 1").fetchone())
                    zeile = c.execute("SELECT stichtag, klasse, verw90, fuenftel FROM verw_universum WHERE symbol=? ORDER BY stichtag DESC LIMIT 1",
                                      (b,)).fetchone()
                    if zeile:
                        aus.update(stichtag=zeile[0], klasse=zeile[1], v_stichtag=zeile[2], q_stichtag=zeile[3])
                        g = c.execute("SELECT grenzen FROM verw_grenzen WHERE stichtag=? AND klasse=?", (zeile[0], zeile[1])).fetchone()
                        if g and v is not None:
                            aus["fuenftel"] = _einordnen(v, json.loads(g[0]))
            finally:
                c.close()
        aus["rhythmus"] = rhythmus(r, heute)
        aus["text"] = text(aus)
        rt = rhythmus_text(aus["rhythmus"])
        if rt:
            aus["text"] += " · " + rt
        return aus
    except Exception as exc:                                     # noqa: BLE001
        return {"symbol": symbol, "text": "Verwässerung nicht lesbar (%s)" % type(exc).__name__}


def _pct(v: float) -> str:
    return ("%+.1f %%" % (100 * np.expm1(v))).replace(".", ",")


def text(f: dict) -> str:
    """Eine Zeile fuer die Mail."""
    if f.get("heute") is None and f.get("v_stichtag") is None:
        if not f.get("hat_reihe"):
            return "Verwässerung 90 T: für %s gibt es keine Mengenreihe (CoinGecko-Umlauf nicht erfasst)" % f.get("reihe")
        return "Verwässerung 90 T: noch keine 90 Tage Mengenhistorie"
    if f.get("heute") is not None:
        # P22b: exakt 0 heisst bei CoinGecko oft "nicht nachgefuehrt" - fuer neue Token ist das nicht gegenpruefbar (§57)
        t = ("Umlaufmenge laut CoinGecko unverändert in 90 Tagen" if abs(f["heute"]) < 1e-9 else
             "Umlaufmenge %s in 90 Tagen" % _pct(f["heute"]))
        if f.get("zusatz"):
            t += " (" + ZUSATZ_VERMERK + ")"
        if f.get("fuenftel"):
            t += " (%s der Klasse %s, Grenzen vom Stichtag %s)" % (WORT[f["fuenftel"]], f["klasse"], _de(f["stichtag"]))
        elif f.get("klasse") is None and not f.get("universum_da"):
            t += " (Einordnung in die Klasse ab dem nächsten B4-Stichtag)"
        elif f.get("klasse") is None:
            t += " (nicht im B4-Universum – ohne Einordnung)"
        return t
    return "Umlaufmenge %s in 90 Tagen am Stichtag %s (%s der Klasse %s; heute kein frischer Wert)" % (
        _pct(f["v_stichtag"]), _de(f["stichtag"]), WORT.get(f["q_stichtag"], "ohne Fünftel"), f["klasse"])


def _de(s: str) -> str:
    return date.fromisoformat(str(s)[:10]).strftime("%d.%m.%Y")


def mailteil(ordner: str, symbol: str, heute: date | None = None) -> dict:
    """Fuer die REGEL0-Signalmail (Muster ``ankuendigung``): {'ein': Zeile, 'technik': [(k, v)]}."""
    if not aktiv():                                          # E-212: kein Mailteil ohne Umlauf-Verlauf
        return {}
    f = fakt(ordner, symbol, heute)
    return {"ein": f["text"], "technik": [("Verwässerung", "Fakt, nicht Teil der Regel (P22) · " + MESSLAGE)]}


def stand_bestand(ordner: str, bestand_reihen: dict) -> list:
    """Statusseite: Bestandscoins im staerksten Fuenftel am letzten Stichtag. ``bestand_reihen``: {Bestandsymbol: Binance-Symbol}.
    -> [(Symbol, Prozent-Text, Klasse, Stichtag)]."""
    if not aktiv():                                          # E-212
        return []
    p = _ablage(ordner)
    if not os.path.exists(p):
        return []
    from agent import spot_mitnahme as SM
    c = SM._ro(p)
    try:
        if not c.execute("SELECT 1 FROM sqlite_master WHERE name='verw_universum'").fetchone():
            return []
        t = c.execute("SELECT MAX(stichtag) FROM verw_universum").fetchone()[0]
        if not t:
            return []
        w = {r[0]: r[1:] for r in c.execute("SELECT symbol, klasse, verw90, fuenftel FROM verw_universum WHERE stichtag=?", (t,))}
    finally:
        c.close()
    aus = []
    for s, b in sorted(bestand_reihen.items()):
        x = w.get(b)
        if x and x[2] == 5 and x[1] is not None:
            aus.append((x[1], s, _pct(x[1]), x[0], t))
    return [r[1:] for r in sorted(aus, reverse=True)]


def text_stichtag(v: float | None, q: int | None, rh_text: str | None = None) -> str:
    """Kurzform fuer die B4-Mail (Fakten am Stichtag); ``rh_text`` = P22c-Satz zum Freigabe-Rhythmus oder None."""
    if v is None:
        t = "Verwässerung 90 T: keine Mengenreihe oder noch keine 90 Tage Historie"
    else:
        t = "Verwässerung 90 T %s%s" % (_pct(v), (" (%s)" % WORT[q]) if q else "")
    return t + (" · " + rh_text if rh_text else "")


def rhythmus_bestand(ordner: str, bestand_reihen: dict, heute=None, reihen: dict | None = None) -> list:
    """Statusseite/Teilexport (P22c): Bestandscoins mit lebendem Rhythmus -> [(Symbol, Art, naechste, je Freigabe %)] nach Termin."""
    if not aktiv():                                          # E-212
        return []
    reihen = alle_reihen(ordner)[0] if reihen is None else reihen
    heute = heute or datetime.now(timezone.utc).date()
    aus = []
    for s, b in bestand_reihen.items():
        rh = rhythmus(reihen.get(b), heute)
        if rh:
            aus.append((s, rh["art"], rh["naechste"].isoformat(), ("%+.1f %%" % (100 * rh["je_freigabe"])).replace(".", ",")))
    return sorted(aus, key=lambda x: x[2])

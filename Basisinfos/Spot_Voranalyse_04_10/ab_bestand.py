"""Aufteilung BTC zu Altcoins — BESTAND einlesen (Vorabfestlegung_Aufteilung_BTC_Alts_19_11.md §3). Nur lesend.

    python Basisinfos/Spot_Voranalyse_04_10/ab_bestand.py

Quelle: die NEUESTE DB-Sicherung im Austauschordner (entsteht beim NB-Export), entpackt in eine WEGWERFDATEI unter data/_aufteilung/
(nie die Produktion, nur mode=ro). Bestand = holdings.quantity + staked_quantity. Bewertet mit dem letzten Tagesschluss aus
price_history_ohlc (EUR; sonst USD / EURUSD aus dem BTC-Paar EUR/USD desselben Tages). Ausgabe: Prozente je Wert, BTC-Anteil w,
Bargeld getrennt; die Zeilen source='import' und die Meldungen 'ohne Watchlist' werden zur Entscheidung aufgelistet.
Mengen und Beträge nur in data/_aufteilung/bestand.json (nicht im Git).
"""
import glob
import gzip
import json
import os
import shutil
import sqlite3
import sys

WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(WURZEL)
sys.path.insert(0, WURZEL)
sys.stdout.reconfigure(encoding="utf-8")
import extract_notebook_diagnose as X  # noqa: E402

BARGELD = {"EURCV", "EUR", "USDC", "USDT", "EURC", "BEST_EUR"}
ABLAGE = os.path.join("data", "_aufteilung")
os.makedirs(ABLAGE, exist_ok=True)
# ASSETKLASSE aus den Watchlist-Stammdaten des NB-Exports (NB-Stand, Grundliste + Ergänzung), sonst aus config. Nur 'krypto' zählt in w;
# Aktien/ETF/Rohstoffe werden getrennt ausgewiesen (Multiasset, Strang 3 - nicht Teil dieser Frage).
_EXPORT = json.load(open(os.path.join(X.ZIEL_ORDNER, "notebook_diagnose.json"), encoding="utf-8"))
KLASSE = {s: v.get("assetklasse") for s, v in (_EXPORT.get("watchlist_stammdaten") or {}).items()}
try:
    import config  # noqa: E402
    for _a in config.get_watchlist():
        KLASSE.setdefault(_a.symbol, _a.assetklasse)
except Exception as exc:  # noqa: BLE001
    print("config nicht lesbar: %s" % exc)

quelle = sorted(glob.glob(os.path.join(os.path.dirname(X.ZIEL_ORDNER), "DB_Backups", "*.db.gz")), key=os.path.getmtime)[-1]
kopie = os.path.join(ABLAGE, "_wegwerf_nb_sicherung.db")
with gzip.open(quelle, "rb") as a, open(kopie, "wb") as b:
    shutil.copyfileobj(a, b, 1 << 24)
c = sqlite3.connect("file:" + os.path.abspath(kopie).replace(os.sep, "/") + "?mode=ro", uri=True)
print("Sicherung %s · quick_check %s" % (os.path.basename(quelle), c.execute("pragma quick_check").fetchone()[0]))
meta = dict(c.execute("select key, value from meta where key like 'bitpanda%'").fetchall())
print("Bestand abgeglichen: %s · Buchungen bis: %s" % (meta.get("bitpanda_holdings_synced_at"), meta.get("bitpanda_buchungen_stand")))

H = c.execute("select symbol, quantity, coalesce(staked_quantity,0), source, updated_at from holdings "
              "where quantity + coalesce(staked_quantity,0) > 0").fetchall()


def kurs(sym):
    r = c.execute("select date, close from price_history_ohlc where symbol=? and currency='EUR' and close>0 order by date desc limit 1",
                  (sym,)).fetchone()
    if r:
        return r[1], r[0], "EUR"
    u = c.execute("select date, close from price_history_ohlc where symbol=? and currency='USD' and close>0 order by date desc limit 1",
                  (sym,)).fetchone()
    if not u:
        return None, None, None
    be = c.execute("select close from price_history_ohlc where symbol='BTC' and currency='EUR' and date=?", (u[0],)).fetchone()
    bu = c.execute("select close from price_history_ohlc where symbol='BTC' and currency='USD' and date=?", (u[0],)).fetchone()
    if not (be and bu):
        return None, u[0], "USD ohne Kurs EUR/USD"
    return u[1] * be[0] / bu[0], u[0], "USD→EUR"


zeilen, ohne_kurs = [], []
for sym, q, s, src, upd in H:
    k, tag, art = kurs(sym)
    if k is None:
        ohne_kurs.append((sym, src, art))
        continue
    zeilen.append({"symbol": sym, "frei": q, "gestakt": s, "kurs_eur": k, "kurstag": tag, "kursart": art, "wert_eur": (q + s) * k,
                   "source": src, "updated_at": upd, "klasse": "bargeld" if sym in BARGELD else KLASSE.get(sym, "UNBEKANNT")})

json.dump({"quelle": os.path.basename(quelle), "meta": meta, "zeilen": zeilen, "ohne_kurs": ohne_kurs},
          open(os.path.join(ABLAGE, "bestand.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)


def bericht(titel, Z):
    krypto = [z for z in Z if z["klasse"] == "krypto"]
    gesamt = sum(z["wert_eur"] for z in Z)
    summe = sum(z["wert_eur"] for z in krypto)
    btc = sum(z["wert_eur"] for z in krypto if z["symbol"] == "BTC")
    print("\n%s: %d Kryptowerte · BTC-Anteil am Krypto-Teil w = %.1f %%" % (titel, len(krypto), 100 * btc / summe))
    je = {}
    for z in Z:
        je[z["klasse"]] = je.get(z["klasse"], 0) + z["wert_eur"]
    print("  Anteil am Gesamtbestand je Klasse: " + " · ".join("%s %.1f %%" % (k, 100 * v / gesamt) for k, v in sorted(je.items(), key=lambda x: -x[1])))
    print("  nicht Krypto: " + ", ".join("%s (%s)" % (z["symbol"], z["klasse"]) for z in Z if z["klasse"] not in ("krypto", "bargeld")))
    for z in sorted(krypto, key=lambda z: -z["wert_eur"]):
        print("  %-7s %5.1f %%  (gestakt %3.0f %% · Kurs %s %s · %s)" % (z["symbol"], 100 * z["wert_eur"] / summe,
              100 * z["gestakt"] / (z["frei"] + z["gestakt"]), z["kurstag"], z["kursart"], z["source"]))


bericht("MIT allen Zeilen", zeilen)
bericht("OHNE die import-Zeilen", [z for z in zeilen if z["source"] != "import"])
print("\nZeilen source='import' (zur Entscheidung):")
for z in zeilen:
    if z["source"] == "import":
        print("  %-7s %-9s zuletzt geändert %s · Anteil am Gesamtbestand %.2f %%" % (z["symbol"], z["klasse"], str(z["updated_at"])[:10],
              100 * z["wert_eur"] / sum(y["wert_eur"] for y in zeilen)))
print("Ohne Kurs (nicht bewertbar):", ohne_kurs or "keine")
print("\nPositionen OHNE Watchlist-Eintrag (nicht in holdings, Stand des Abgleichs):")
try:
    ow = json.loads(meta.get("bitpanda_ohne_watchlist") or "{}")
    for p in ow.get("positionen", []):
        print("  " + " · ".join("%s=%s" % (k, v) for k, v in p.items() if k != "asset_id"))
except ValueError as exc:
    print("  nicht lesbar: %s" % exc)
print("Zuletzt 'verschwunden' gemeldet (Position nicht mehr im Bitpanda-Bestand):")
print("  " + ", ".join("%s (%s)" % (k.split("verschwunden_")[1], str(v)[:10]) for k, v in meta.items() if "verschwunden_" in k))
c.close()
for _f in (kopie, kopie + "-shm", kopie + "-wal"):
    if os.path.exists(_f):
        os.remove(_f)
print("\nWegwerfkopie gelöscht: %s" % kopie)

"""W-VIII Voranalyse (21.11.2026): welche Asset-Information liegt im Rückspiel auf den REGEL0-Einstiegen (Menge b, 2.435) vor?
NUR LESEND (alle Datenbanken mode=ro), keine Zielgröße, kein Blick gegen den Kurs. Ausgabe: w8_voranalyse_abdeckung.txt.
Weg 1: bisect je Symbol. Weg 2 (Gegenprüfung): pandas merge_asof. Tageswerte gelten erst ab Ende des Tages (kein Vorgriff).
Meldungen: aus der gespeicherten Eingabe des finalen LLM (data/_g7/finales_llm.db), zwei Zählwege.
    python Basisinfos/Rechenkern_02_10/w8_voranalyse_abdeckung.py   (aus dem Projektordner)"""
import bisect, collections, csv, os, re, sqlite3
from datetime import datetime, timedelta
import pandas as pd

AUS = os.path.join("Basisinfos", "Rechenkern_02_10", "w8_voranalyse_abdeckung.txt")
TXT = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); TXT.append(s)
def ro(f):
    return sqlite3.connect("file:%s?mode=ro" % os.path.abspath(f).replace("\\", "/"), uri=True)

MENGE = os.path.join("Basisinfos", "Rechenkern_02_10", "g7_stufe3_menge_b.csv")
M = list(csv.DictReader(open(MENGE, encoding="utf-8"), delimiter=";"))
c = collections.Counter(r["stunde"][:10] for r in M); v = sorted(c.values())
p("Menge b: %d Einstiege, %d Symbole, %s .. %s · Tage %d, je Tag Median %d, P90 %d, Max %d, Tage mit >= 2: %d" % (
    len(M), len({r["symbol"] for r in M}), min(r["stunde"] for r in M), max(r["stunde"] for r in M),
    len(c), v[len(v) // 2], v[int(.9 * len(v))], v[-1], sum(x >= 2 for x in v)))
p("je Monat:", " ".join("%s:%d" % (k, n) for k, n in sorted(collections.Counter(r["stunde"][:7] for r in M).items())))

QUELLEN = [("funding (täglich)", "data/funding_historie.db", "funding", "datum", 48),
           ("OI stündlich (terminmarkt)", "data/terminmarkt_historie.db", "terminmarkt", "stunde", 3),
           ("terminmarkt_tag", "data/terminmarkt_historie.db", "terminmarkt_tag", "tag", 48),
           ("onchain adractcnt", "data/onchain_historie.db", "adractcnt", "datum", 72),
           ("Käuferanteil (richtung fluss)", "data/richtung_historie.db", "fluss", "stunde", 3),
           ("Prämie (richtung premium)", "data/richtung_historie.db", "premium", "stunde", 3),
           ("Umlaufmenge CoinGecko", "data/umlaufmenge_cg.db", "umlaufmenge", "datum", 72),
           ("TVL", "data/tvl_historie.db", "tvl_historie", "datum", 72),
           ("Markpreis", "data/markpreis_alle.db", "markpreis", "stunde", 2),
           ("turnover (markt_historie)", "data/markt_historie.db", "turnover", "datum", 72),
           ("Kurse G7-Kopie (stundenkurse)", "data/_g7/kurse/stundenkurse.db", "stundenkurse", "stunde", 2),
           ("Kurse G7-Kopie (stundenkurse_alle)", "data/_g7/kurse/stundenkurse_alle.db", "stundenkurse", "stunde", 2)]
def ts(s):
    return datetime.strptime(s[:13], "%Y-%m-%d %H") if len(s) > 10 else datetime.strptime(s[:10], "%Y-%m-%d")
syms = sorted({r["symbol"] for r in M})
p("\nWEG 1 (bisect) — Einstiege mit Wert bis zum Informationszeitpunkt (Spalte stunde):")
erg1 = {}
for name, db, tab, zs, alter in QUELLEN:
    con = ro(db)
    rng = con.execute('select min(%s), max(%s), count(distinct symbol) from "%s"' % (zs, zs, tab)).fetchone()
    zeiten = {}
    for s in syms:
        z = [ts(x[0]) for x in con.execute('select %s from "%s" where symbol=? and %s>=? order by %s' % (zs, tab, zs, zs), (s, "2025-11-01"))]
        if z: zeiten[s] = z
    ok = 0; okm = {}
    for r in M:
        t = ts(r["stunde"]); z = zeiten.get(r["symbol"]); hit = False
        if z:
            if zs == "stunde":
                i = bisect.bisect_right(z, t) - 1; lim = timedelta(hours=alter)
            else:
                i = bisect.bisect_left(z, datetime(t.year, t.month, t.day)) - 1; lim = timedelta(hours=alter + 24)
            hit = i >= 0 and (t - z[i]) <= lim
        ok += hit; m = r["stunde"][:7]; a, b = okm.get(m, (0, 0)); okm[m] = (a + hit, b + 1)
    erg1[name] = ok
    p("  %-36s %s .. %s, %3d Symbole | %4d / %d = %5.1f %% | je Monat %%: %s" % (name, rng[0][:10], rng[1][:10], rng[2], ok, len(M),
      100 * ok / len(M), " ".join("%s:%d" % (k[2:], round(100 * a / b)) for k, (a, b) in sorted(okm.items()))))

p("\nWEG 2 (pandas merge_asof, Gegenprüfung):")
D = pd.DataFrame(M); D["t"] = pd.to_datetime(D["stunde"]); D = D.sort_values("t")
for name, db, tab, zs, alter in QUELLEN:
    Q = pd.read_sql('select distinct symbol, %s as z from "%s" where %s >= ?' % (zs, tab, zs), ro(db), params=("2025-11-01",))
    Q["z"] = pd.to_datetime(Q["z"])
    if zs != "stunde": Q["z"] = Q["z"] + pd.Timedelta(days=1)
    Q = Q.sort_values("z"); Q["q"] = Q["z"]
    J = pd.merge_asof(D, Q[["symbol", "z", "q"]], left_on="t", right_on="z", by="symbol", direction="backward")
    tol = pd.Timedelta(hours=alter) if zs == "stunde" else pd.Timedelta(hours=alter)
    ok = int(((J["t"] - J["q"]) <= tol).sum())
    p("  %-36s %4d / %d · Weg 1 %4d · %s" % (name, ok, len(J), erg1[name], "GLEICH" if ok == erg1[name] else "ABWEICHUNG %+d" % (ok - erg1[name])))

p("\nMELDUNGEN ZUM ASSET (Block 3 der gespeicherten Eingabe, höchstens 7 Tage alt):")
E = list(ro("data/_g7/finales_llm.db").execute("select stunde, eingabe from urteil"))
mit1 = 0; mon = collections.defaultdict(lambda: [0, 0]); kurz = 0
for st, e in E:
    m = re.search(r"MELDUNGEN ZUM ASSET[^\n]*\n(.*?)\n\n", e, re.S)
    z = [l for l in (m.group(1) if m else "").split("\n") if l.strip() and "(keine)" not in l]
    mit1 += bool(z); mon[st[:7]][0] += bool(z); mon[st[:7]][1] += 1; kurz += "zu kurze Reihe" in e
keine = sum(1 for _, e in E if e.split("MELDUNGEN ZUM ASSET")[1].split("\n")[1].strip() == "(keine)")
p("  Weg 1: %d von %d = %.1f %% mit >= 1 Meldung · je Monat %%: %s" % (mit1, len(E), 100 * mit1 / len(E),
  " ".join("%s:%d" % (k[2:], round(100 * a / b)) for k, (a, b) in sorted(mon.items()))))
p("  Weg 2: '(keine)' bei %d -> mit Meldung %d · %s" % (keine, len(E) - keine, "GLEICH" if len(E) - keine == mit1 else "ABWEICHUNG"))
p("  200-T-Schnitt 'zu kurze Reihe': %d von %d" % (kurz, len(E)))
open(AUS, "w", encoding="utf-8").write("\n".join(TXT) + "\n")

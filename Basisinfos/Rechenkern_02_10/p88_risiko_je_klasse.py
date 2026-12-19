# -*- coding: utf-8 -*-
"""p88 - Risiko je Assetklasse und Sparplan-Rueckblick (Block E, 19.12.2026).

BESCHREIBUNG, KEINE MESSUNG (E-216, E-63): nur Schwankung, Rueckgang, Dauer unter Wasser.
Wertpapierreihen: Yahoo-Herkunft (M §9.6), hier nur Anschauung. KURSE OHNE AUSSCHUETTUNG.
US-Aktienmarkt und Industrielaender ohne USA: Kenneth French, MIT Ausschuettung, monatlich.
Alles in USD, ohne Kosten, Steuer und Inflation. Datenbank nur lesend.
"""
import csv, io, sqlite3, statistics as st, sys, zipfile
from pathlib import Path

W = Path(__file__).resolve().parents[2]
DB = sqlite3.connect(f"file:{(W/'data/messdaten.db').as_posix()}?mode=ro", uri=True)
ENDE = "2026-09-03"          # gemeinsames Ende der Wertpapierreihen
WERTE = [("Geldmarkt USA", "BIL"), ("Anleihen USA 1-3 Jahre", "SHY"), ("Anleihen USA breit", "AGG"), ("Anleihen USA ueber 20 J", "TLT"), ("Aktien Welt", "VT"), ("Aktien Welt (ACWI)", "ACWI"), ("Aktien USA S&P 500", "SPY"), ("Aktien Europa", "VGK"),
         ("Nasdaq-100", "QQQ"), ("Schwellenlaender", "EEM"), ("Dividendenaktien USA", "VIG"), ("Schwankungsarme US-Aktien", "USMV"),
         ("Basiskonsum USA", "XLP"), ("Gold", "GLD"), ("Rohstoffkorb", "DBC"), ("Silber", "SLV"), ("Kupfer", "CPER"),
         ("Erdgas (Papier)", "UNG"), ("Goldminen", "GDX"), ("Versorger USA", "XLU"), ("GOOGL", "GOOGL"), ("PLTR", "PLTR"),
         ("Bitcoin", "BTC"), ("Ethereum", "ETH"), ("Solana", "SOL"), ("BNB", "BNB"), ("XRP", "XRP"), ("Chainlink", "LINK"), ("Cardano", "ADA"), ("Dogecoin", "DOGE")]


def reihe(sym, ab="1900-01-01", kl=None):
    r = DB.execute("select date, close from price_history_ohlc where symbol=? and date>=? and date<=? and close>0 and (? is null or assetklasse=?) "
                   "order by date", (sym, ab, ENDE, kl, kl)).fetchall()
    return [x[0][:10] for x in r], [x[1] for x in r]


def rueckgang(d, p):
    """Groesster Rueckgang mit Hoch- und Tieftag; laengste Zeit unter einem alten Hoch (Jahre)."""
    from datetime import date
    D = [date.fromisoformat(x) for x in d]
    hoch, hi, dd, wann, unter = p[0], 0, 0.0, (d[0], d[0]), 0
    for i, x in enumerate(p):
        if x >= hoch:
            unter = max(unter, (D[i] - D[hi]).days); hoch, hi = x, i
        elif x / hoch - 1 < dd:
            dd, wann = x / hoch - 1, (d[hi], d[i])
    offen = (D[-1] - D[hi]).days
    return dd, wann, max(unter, offen) / 365.25, offen > unter and offen > 0


def schwankung(d, p):
    """Aus Wochenschluessen (jeder 5. Boersentag / 7. Kalendertag), damit 7-Tage-Maerkte vergleichbar sind."""
    import math
    from datetime import date
    woche = {}
    for a, b in zip(d, p):
        woche[date.fromisoformat(a).isocalendar()[:2]] = b
    w = list(woche.values())
    return st.stdev(math.log(b / a) for a, b in zip(w, w[1:])) * math.sqrt(52)


def schlechtestes_jahr(d, p):
    from bisect import bisect_right
    from datetime import date, timedelta
    D = [date.fromisoformat(x) for x in d]; m = None
    for i, t in enumerate(D):
        z = t + timedelta(days=365)
        if z > D[-1]: break
        e = p[bisect_right(D, z) - 1] / p[i] - 1
        m = e if m is None or e < m else m
    return m


def french(datei, spalte_rf=True):
    z = zipfile.ZipFile(W / "data/_ra" / datei)
    t = z.read(z.namelist()[0]).decode("latin-1").splitlines()
    out = []
    for zeile in t:
        f = [x.strip() for x in zeile.split(",")]
        if len(f[0]) == 6 and f[0].isdigit() and len(f) >= 5:
            out.append((f[0], (float(f[1]) + float(f[-1])) / 100))
        elif out and len(f[0]) == 4 and f[0].isdigit():
            break
    return out


def sparplan(r, jahre):
    """Monatsrate am Monatsanfang, alle Startmonate. Ergebnis: Endwert je eingezahltem Geld."""
    n, aus = jahre * 12, []
    for i in range(len(r) - n + 1):
        w = 0.0
        for _, x in r[i:i + n]:
            w = (w + 1) * (1 + x)
        aus.append((w / n, r[i][0]))
    return aus


def main():
    print("A) ganze eigene Historie | B) ab 2018-01-01 | Kurse in USD ohne Ausschuettung, bis", ENDE)
    print(f"{'Klasse':28s} ab      Rueckgang max (Hoch -> Tief)            unter Wasser  | ab 2018: Schwankung  Rueckgang  schlecht. 12 M")
    for n, s in WERTE:
        d, p = reihe(s)
        if len(p) < 200: print(n, s, "fehlt"); continue
        dd, w, u, offen = rueckgang(d, p)
        d2, p2 = reihe(s, "2018-01-01"); dd2 = rueckgang(d2, p2)[0]
        print(f"{n:28s} {d[0][:7]} {dd*100:5.0f} %  {w[0]} -> {w[1]}  {u:5.1f} J{' (laeuft)' if offen else '         '} | "
              f"{schwankung(d2,p2)*100:5.0f} %  {dd2*100:5.0f} %  {schlechtestes_jahr(d2,p2)*100:5.0f} %  (ab {d2[0]})")
    for kl, name in (("aktien", "Einzelaktien, heutige Liste ohne OTC-Kuerzel auf F/Y"), ("krypto", "Altcoins (mit eingestellten)")):
        sy = [x[0] for x in DB.execute("select symbol from price_history_ohlc where assetklasse=? group by 1 having count(*)>=400", (kl,))]
        sy = [x for x in sy if x not in ("BTC", "ETH", "SOL")]
        if kl == "aktien": sy = [x for x in sy if not (len(x) == 5 and x[-1] in "FY")]
        v, r = [], []
        for s in sy:
            d, p = reihe(s, "2018-01-01", kl)
            if len(p) < 400: continue
            if schwankung(d, p) < 0.25 and kl == "krypto": continue      # gebundene Werte
            v.append(schwankung(d, p)); r.append(rueckgang(d, p)[0])
        r.sort()
        print(f"{name}: n={len(r)}  Schwankung Median {st.median(v)*100:.0f} %  Rueckgang Median {st.median(r)*100:.0f} %  "
              f"mehr als halbiert: {sum(x<=-.5 for x in r)/len(r)*100:.0f} %  ueber 80 % verloren: {sum(x<=-.8 for x in r)/len(r)*100:.0f} %")
    print("\nSparplan, jeder Startmonat, mit Ausschuettung, USD, ohne Kosten/Steuer/Inflation")
    for n, f in (("US-Aktienmarkt", "F-F_Research_Data_Factors_CSV.zip"), ("Industrielaender ohne USA", "Developed_ex_US_3_Factors_CSV.zip")):
        r = french(f)
        for teil, rr in ((f"{r[0][0]}-{r[-1][0]}", r), ("ab 197001", [x for x in r if x[0] >= "197001"])):
            for j in (1, 5, 10, 15, 20):
                e = sparplan(rr, j)
                if not e: continue
                x = sorted(a for a, _ in e); m = min(e)
                print(f"{n:26s} {teil:14s} {j:2d} J: n={len(x):4d} ueberlappend ({len(rr)//(12*j)} getrennte)  im Plus {sum(a>1 for a in x)/len(x)*100:3.0f} %  "
                      f"Median {st.median(x):.2f}  schlechtester {m[0]:.2f} (Start {m[1]})")

    print("\nKaufkraft (US-Verbraucherpreise, FRED-Abzug vom 09.12., nur Beschreibung): Endwert je eingezahlter Kaufkraft")
    cpi = {}
    for z in csv.reader(open(W / "data/_ra/m8_fred.csv", encoding="utf-8")):
        if z[0] in ("CPIAUCSL", "CPIAUCNS") and z[2] not in ("", "."):
            cpi.setdefault(z[0], {})[z[1][:4] + z[1][5:7]] = float(z[2])
    c = cpi.get("CPIAUCSL") or cpi.get("CPIAUCNS")
    for n, f in (("US-Aktienmarkt", "F-F_Research_Data_Factors_CSV.zip"), ("Industrielaender ohne USA", "Developed_ex_US_3_Factors_CSV.zip")):
        r = [x for x in french(f) if x[0] >= min(c)]
        ci, letzt = [], None
        for m, _ in r:
            letzt = c.get(m, letzt); ci.append(letzt)
        for j in (10, 15, 20):
            k, aus = j * 12, []
            for i in range(len(r) - k + 1):
                w = 0.0
                for _, x in r[i:i + k]: w = (w + 1) * (1 + x)
                aus.append(w / ci[i + k - 1] / sum(1 / q for q in ci[i:i + k]))
            print(f"{n:26s} {r[0][0]}-{r[-1][0]} {j} J: n={len(aus)}  Kaufkraft erhalten {sum(a > 1 for a in aus)/len(aus)*100:.0f} %  schlechtester {min(aus):.2f}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); main()

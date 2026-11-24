"""W-VIII Option 2 (E-184) — LIQUIDITÄT INNERHALB DES TAGES auf den REGEL0-Einstiegen der Menge b (Dez. 2025 – Okt. 2026).
Vorabfestlegung: Basisinfos/Vorabfestlegung_W8_Liquiditaet_je_Tag_21_11.md. Nur lesend (mode=ro), kein Netz, kein LLM.

VORAB FESTGELEGT
  Menge       g7_stufe3_menge_b.csv (2.435 Einstiege); HAUPTMENGE = Kurse vom SPOT (stundenkurse.db, oder _quelle.markt = spot),
              Liquidität bekannt (> 0) und ertrag_s bekannt; davon nur Tage mit ≥ 2 Einstiegen
  Merkmal     L = Σ Volumen × Schluss über die 24 lückenlosen Stunden bis EINSCHLIESSLICH der Einstiegsstunde `stunde`
              (Definition 2.704, Volumen NULL zählt 0); x = ln L
  Zielgröße   ertrag_s aus B5 (data/_g7/regel0/stufe3_zielgroesse_b.csv) = ln(Schluss +24 h / Schluss) / σ 60 T — unverändert
  Statistik   je Tag q = Rang(−x)/(n−1) − 0,5 (dünnster +0,5, liquidester −0,5), e = ertrag_s − Tagesmittel;
              S = Σ q·e / Σ q²  = Unterschied in σ zwischen dem dünnsten und dem liquidesten Einstieg desselben Tages
  Richtung    aus 2024 (2.704): geringe Liquidität BESSER -> einseitig „oben“
  Nullwelt    HAUPT „Platzhalter-Liquidität“: x* = a_π(s) + v_s · d   (a = Asset-Niveau = Mittel von x je Symbol in der Hauptmenge,
              über die Symbole vertauscht; d = Abweichung vom eigenen Niveau, je Symbol mit zufälligem Vorzeichen v_s) — erhält die
              Beharrlichkeit je Asset, so dass „Glück einzelner Assets“ in der Nullwelt steckt. AUSKUNFT: Vertauschung im Tag
  „trägt“     S > 95. Perzentil der Haupt-Nullwelt (2.000 Ziehungen) UND ≥ 20 Blöcke (15 T, messnorm)
  Selbsttest  Platzhalter-Merkmale OHNE Bezug zur Zukunft auf dem ECHTEN ertrag_s (G-Asset, G-Asset+Zeit, G-Handel), 1.000 Ziehungen,
              Soll ≤ 5 %, Toleranz 6,5 %; Pflanzung e + s·q(Platzhalter) -> Auflösungskurve

    python w8_liquiditaet.py              # Anlage + Selbsttest (KEIN Blick auf Liquidität gegen Ertrag)
    python w8_liquiditaet.py --messung    # GENAU EINMAL, nur nach Freigabe
"""
import os
import sqlite3
import sys
import time
from datetime import datetime

import numpy as np
import pandas as pd

HIER = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HIER))
sys.path.insert(0, PROJ)
import messnorm  # noqa: E402

KOPIE = os.path.join(PROJ, "data", "_g7", "kurse")
MENGE = os.path.join(HIER, "g7_stufe3_menge_b.csv")
ZIEL = os.path.join(PROJ, "data", "_g7", "regel0", "stufe3_zielgroesse_b.csv")
SPUR = os.path.join(PROJ, "data", "_g7", "regel0", "w8_liquiditaet_einstiege.csv")
SPERRE = os.path.join(PROJ, "data", "_g7", "regel0", "w8_liquiditaet_MESSUNG_GELAUFEN.txt")
N_NULL = 2000
MIN_BLOECKE = 20
TXT = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    TXT.append(s)


def _ro(f):
    return sqlite3.connect("file:%s?mode=ro" % os.path.join(KOPIE, f).replace("\\", "/"), uri=True)


def lade() -> pd.DataFrame:
    """Alle 2.435 Einstiege mit markt, L (USD 24 h), ertrag_s (B5), sigma, a24/b24, ertrag24."""
    E = pd.read_csv(MENGE, sep=";")
    con = {f: _ro(f) for f in ("stundenkurse.db", "stundenkurse_alle.db")}
    mb = {r[0] for r in con["stundenkurse.db"].execute("SELECT DISTINCT symbol FROM stundenkurse")}
    q = dict(con["stundenkurse_alle.db"].execute("SELECT symbol, markt FROM _quelle").fetchall())
    L = {}
    for sym, g in E.groupby("symbol"):
        c = con["stundenkurse.db" if sym in mb else "stundenkurse_alle.db"]
        k = pd.DataFrame(c.execute("SELECT stunde, close, volumen FROM stundenkurse WHERE symbol=? AND stunde >= '2025-11-01'",
                                   (sym,)).fetchall(), columns=["stunde", "close", "vol"])
        k.index = pd.to_datetime(k.stunde)
        usd = (k.vol.fillna(0.0).astype(float) * k.close.astype(float)).sort_index()
        voll = usd.reindex(pd.date_range(usd.index.min(), usd.index.max(), freq="h"))   # Lücke -> NaN -> Summe NaN
        r24 = voll.rolling(24, min_periods=24).sum()
        for st in g.stunde:
            L[(sym, st)] = float(r24.get(pd.Timestamp(st), np.nan))
    for c_ in con.values():
        c_.close()
    E["markt"] = E.symbol.map(lambda s: "spot" if s in mb else q.get(s, "?"))
    E["L"] = [L[(s, t)] for s, t in zip(E.symbol, E.stunde)]
    Z = pd.read_csv(ZIEL, sep=";")
    E = E.merge(Z[["symbol", "stunde", "tag", "ertrag24", "sigma", "ertrag_s", "a24", "b24"]], on=["symbol", "stunde"], how="left",
                validate="one_to_one")
    return E


def hauptmenge(E: pd.DataFrame, markt="spot") -> pd.DataFrame:
    H = E[(E.markt == markt) & (E.L > 0) & np.isfinite(E.L) & E.ertrag_s.notna()].copy()
    H = H[H.groupby("tag").symbol.transform("size") >= 2]
    H = H.sort_values(["tag", "symbol"]).reset_index(drop=True)
    H["x"] = np.log(H.L)
    return H


class Anlage:
    """Vorberechnete Tagesstruktur; S für viele Merkmale auf einmal (Zeilen = Ziehungen)."""

    def __init__(self, H: pd.DataFrame):
        self.tag_nr = pd.factorize(H.tag)[0]
        _, self.start, self.anz = np.unique(self.tag_nr, return_index=True, return_counts=True)
        self.n_t = self.anz[self.tag_nr]
        self.sym_nr, self.syms = pd.factorize(H.symbol)
        self.off = self.tag_nr.astype(float) * 1e6

    def q(self, X: np.ndarray) -> np.ndarray:
        """X (m × n) -> q (m × n): Rang von −x im Tag, auf [−0,5; +0,5]. Tagesgrenzen über einen Versatz (|x| < 1e5)."""
        X = np.atleast_2d(X)
        o = np.argsort(self.off[None, :] - X, axis=1, kind="stable")        # innerhalb des Tages: höchstes x zuerst -> Rang 0
        r = np.empty_like(o)
        r[np.arange(len(X))[:, None], o] = np.arange(X.shape[1])[None, :]
        rang = r - self.start[self.tag_nr][None, :]                         # 0 .. n_t−1, 0 = liquidester
        return rang / (self.n_t - 1)[None, :] - 0.5

    def e(self, z: np.ndarray) -> np.ndarray:
        m = np.bincount(self.tag_nr, z) / self.anz
        return z - m[self.tag_nr]

    def S(self, X: np.ndarray, z: np.ndarray) -> np.ndarray:
        Q = self.q(X)
        return (Q @ self.e(z)) / (Q * Q).sum(axis=1)

    def null_platzhalter(self, x: np.ndarray, rng, m: int) -> np.ndarray:
        a = np.bincount(self.sym_nr, x) / np.bincount(self.sym_nr)
        d = x - a[self.sym_nr]
        k = len(a)
        perm = np.argsort(rng.random((m, k)), axis=1)                       # π je Ziehung
        v = np.where(rng.random((m, k)) < 0.5, -1.0, 1.0)
        return a[perm][:, self.sym_nr] + v[:, self.sym_nr] * d[None, :]

    def null_tag(self, x: np.ndarray, rng, m: int) -> np.ndarray:
        """Vertauschung im Tag: zufällige Reihenfolge je Tag."""
        o = np.argsort(self.off[None, :] + rng.random((m, len(x))), axis=1)
        return x[o]


def bloecke(tage) -> int:
    t = pd.to_datetime(pd.Series(tage))
    return int(((t - pd.Timestamp("2025-12-01")).dt.days // messnorm._block(1)).nunique())


def anteile(x: np.ndarray, A: Anlage) -> tuple:
    a = np.bincount(A.sym_nr, x) / np.bincount(A.sym_nr)
    return float(np.var(a[A.sym_nr]) / np.var(x)), a


# ---- Platzhalter-Merkmale OHNE Bezug zur Zukunft (Selbsttest) -------------------------------------------------------------
def g_asset(A, rng, H):
    return rng.normal(size=len(A.syms))[A.sym_nr] + 0.05 * rng.normal(size=len(H))


def g_asset_zeit(A, rng, H, b, phi=0.9):
    """Niveau je Asset (Anteil b der Varianz) + AR(1) über die Einstiege des Assets (zeitlich geordnet) + Rauschen."""
    lev = rng.normal(size=len(A.syms))[A.sym_nr] * np.sqrt(b)
    w = np.empty(len(H))
    for s, ix in H.groupby(A.sym_nr).indices.items():
        ix = ix[np.argsort(H.stunde.to_numpy()[ix])]
        y = rng.normal() ; w[ix[0]] = y
        for j in ix[1:]:
            y = phi * y + np.sqrt(1 - phi * phi) * rng.normal(); w[j] = y
    return lev + np.sqrt(1 - b) * (np.sqrt(0.7) * w + np.sqrt(0.3) * rng.normal(size=len(H)))


def g_handel(A, rng, H):
    return rng.normal(size=len(H))


def urteil(S0, null):
    return dict(S=float(S0), mitte=float(null.mean()), p5=float(np.percentile(null, 5)), p95=float(np.percentile(null, 95)),
                p_oben=float((null >= S0).mean()))


def main():
    rng = np.random.default_rng(20261121)
    t0 = time.time()
    p("W-VIII LIQUIDITÄT INNERHALB DES TAGES — Anlage und Selbsttest · %s" % datetime.now().strftime("%Y-%m-%d %H:%M"))
    E = lade()
    p("\n1  MENGE b: %d Einstiege · Spot %d · Terminmarkt %d · sonst %d" % (len(E), (E.markt == "spot").sum(), (E.markt == "futures").sum(),
                                                                        (~E.markt.isin(["spot", "futures"])).sum()))
    for m in ("spot", "futures"):
        Em = E[E.markt == m]
        p("   %-8s Liquidität bekannt %d (fehlt %d, = 0: %d) · ertrag_s bekannt %d" % (
            m, int((np.isfinite(Em.L) & (Em.L > 0)).sum()), int((~np.isfinite(Em.L)).sum()), int((Em.L == 0).sum()), int(Em.ertrag_s.notna().sum())))
    H = hauptmenge(E)
    A = Anlage(H)
    x = H.x.to_numpy(); z = H.ertrag_s.to_numpy()
    b, _a = anteile(x, A)
    p("   HAUPTMENGE (Spot, beide bekannt, Tage ≥ 2): %d Einstiege · %d Tage · %d Assets · Blöcke (15 T) %d%s" % (
        len(H), H.tag.nunique(), H.symbol.nunique(), bloecke(H.tag), "" if bloecke(H.tag) >= MIN_BLOECKE else "  ⚠ < 20: KEIN BEFUND"))
    nt = H.groupby("tag").size()
    p("   je Tag: Median %d, P90 %d, max %d · Liquidität Median %.2f Mio USD (P10 %.2f, P90 %.1f) · Anteil Asset-Niveau an Var(ln L) %.2f"
      % (nt.median(), nt.quantile(0.9), nt.max(), np.median(H.L) / 1e6, np.quantile(H.L, 0.1) / 1e6, np.quantile(H.L, 0.9) / 1e6, b))
    p("   Einstiege je Asset: Median %d, max %d (%s) · ρ(ln L, σ) %+.2f  [nur Merkmal gegen Merkmal, kein Ertrag]" % (
        H.symbol.value_counts().median(), H.symbol.value_counts().max(), H.symbol.value_counts().index[0],
        pd.Series(x).corr(H.sigma.reset_index(drop=True), method="spearman")))
    H.drop(columns=["x"]).to_csv(SPUR, sep=";", index=False)

    # Gegenprobe der Rechenwege (Platzhalter-Merkmal, nicht die Liquidität)
    xf = rng.normal(size=len(H))
    s_vec = float(A.S(xf, z)[0])
    num = den = 0.0
    for _t, g in pd.DataFrame({"t": H.tag, "x": xf, "z": z}).groupby("t"):
        n = len(g); r = (-g.x).rank().to_numpy() - 1
        q = r / (n - 1) - 0.5; e = g.z.to_numpy() - g.z.mean()
        num += (q * e).sum(); den += (q * q).sum()
    p("   Gegenprobe S (Matrix gegen Tagesschleife, Platzhalter): Abweichung %.1e" % abs(s_vec - num / den))
    Xn = A.null_tag(xf, rng, 3)
    ok_perm = all(sorted(Xn[i][A.tag_nr == d]) == sorted(xf[A.tag_nr == d]) for i in range(3) for d in range(0, A.tag_nr.max() + 1, 37))
    p("   Gegenprobe Vertauschung im Tag: jede Zeile eine Umordnung innerhalb der Tage: %s" % ok_perm)

    # 2 Selbsttest
    N, M = 1000, 400
    p("\n2  SELBSTTEST NULL (Platzhalter ohne Bezug zur Zukunft, ECHTES ertrag_s; einseitig oben; Soll ≤ 5 %%, Toleranz 6,5 %%; %d Ziehungen,"
      " Nullwelt je Ziehung %d)" % (N, M))
    p("   %-36s %18s %18s" % ("Generator", "HAUPT (Platzhalter)", "AUSKUNFT (im Tag)"))
    gens = [("G-Asset (nur Niveau)", lambda: g_asset(A, rng, H)), ("G-Asset+Zeit (Niveau %.2f, AR 0,9)" % b, lambda: g_asset_zeit(A, rng, H, b)),
            ("G-Handel (unabhängig)", lambda: g_handel(A, rng, H))]
    bestanden = True
    for name, gen in gens:
        fh = ft = fh_u = 0
        for _ in range(N):
            xg = gen()
            S0 = A.S(xg, z)[0]
            nh = A.S(A.null_platzhalter(xg, rng, M), z)
            nn = A.S(A.null_tag(xg, rng, M), z)
            fh += S0 > np.percentile(nh, 95); fh_u += S0 < np.percentile(nh, 5); ft += S0 > np.percentile(nn, 95)
        ok_ = fh / N <= 0.065
        bestanden &= ok_
        p("   %-36s %14.1f %% %16.1f %%   (unten %.1f %%)%s" % (name, 100 * fh / N, 100 * ft / N, 100 * fh_u / N, "" if ok_ else "  ⚠ über der Toleranz"))

    # 3 Auflösung
    med = float(H.sigma.median())
    p("\n3  AUFLÖSUNG (Pflanzung ertrag_s + s·q(Platzhalter G-Asset+Zeit); 300 Ziehungen je Stärke; Fundquote HAUPT; σ Median %.2f %%)" % (100 * med))
    zeile = []
    for s in (0.05, 0.1, 0.2, 0.3, 0.5):
        k = 0
        for _ in range(300):
            xg = g_asset_zeit(A, rng, H, b)
            zp = z + s * A.q(xg)[0]
            k += A.S(xg, zp)[0] > np.percentile(A.S(A.null_platzhalter(xg, rng, M), zp), 95)
        zeile.append("%.2fσ (≈%.2f %%): %3.0f %%" % (s, 100 * s * med, k / 3))
    p("   " + " · ".join(zeile))
    p("   (s = Unterschied dünnster − liquidester Einstieg desselben Tages; die untere Hälfte gegen die obere ≈ s/2)")
    p("\n   => ANLAGE %s (%.0f s)" % ("BESTANDEN (HAUPT ≤ 6,5 % in allen drei Generatoren)" if bestanden else "⚠ NICHT BESTANDEN", time.time() - t0))
    with open(os.path.join(HIER, "w8_liquiditaet_anlage.txt"), "w", encoding="utf-8") as f_:
        f_.write("\n".join(TXT) + "\n")


def messung():
    if os.path.exists(SPERRE):
        sys.exit("Die Messung ist schon gelaufen (%s) — nie wieder." % SPERRE)
    with open(SPERRE, "w", encoding="utf-8") as f_:
        f_.write("gestartet %s\n" % datetime.now().isoformat(timespec="seconds"))
    rng = np.random.default_rng(20261122)
    p("W-VIII LIQUIDITÄT INNERHALB DES TAGES — MESSUNG (genau einmal) · %s" % datetime.now().strftime("%Y-%m-%d %H:%M"))
    E = lade()
    H = hauptmenge(E)
    A = Anlage(H)
    x = H.x.to_numpy(); z = H.ertrag_s.to_numpy()
    nb = bloecke(H.tag)
    S0 = A.S(x, z)[0]
    uh = urteil(S0, A.S(A.null_platzhalter(x, rng, N_NULL), z))
    ut = urteil(S0, A.S(A.null_tag(x, rng, N_NULL), z))
    traegt = nb >= MIN_BLOECKE and uh["S"] > uh["p95"]
    p("\nHAUPT: %d Einstiege · %d Tage · %d Assets · %d Blöcke" % (len(H), H.tag.nunique(), H.symbol.nunique(), nb))
    p("   S = %+.4f σ (dünnster − liquidester desselben Tages) · Platzhalter-Null Mitte %+.4f, P5 %+.4f, P95 %+.4f, p(oben) %.3f"
      % (uh["S"], uh["mitte"], uh["p5"], uh["p95"], uh["p_oben"]))
    p("   Auskunft Vertauschung im Tag: P5 %+.4f, P95 %+.4f, p(oben) %.3f" % (ut["p5"], ut["p95"], ut["p_oben"]))
    p("   => %s%s" % ("TRÄGT" if traegt else "TRÄGT NICHT", "" if traegt or uh["S"] >= uh["p5"] else " — GEGENRICHTUNG (unter P5, keine Aussage nach vorn)"))

    p("\nAUSKUNFT (kein Urteil, vorab festgelegt):")
    q = A.q(x)[0]; e = A.e(z)
    halb = np.where(q > 0, 1, np.where(q < 0, 0, np.nan))
    d_ = pd.DataFrame({"t": H.tag, "h": halb, "e": e, "r": H.ertrag24.to_numpy(), "c": (H.a24.astype(float) - H.b24.astype(float)).to_numpy()})
    g = d_.dropna().groupby(["t", "h"])[["e", "r", "c"]].mean().unstack()
    g = g.dropna()
    p("   a) dünne Hälfte − liquide Hälfte je Tag, gemittelt über %d Tage: ertrag_s %+.3f σ · Ertrag 24 h %+.2f %% · Chance−Spiegel (A24−B24) %+.3f"
      % (len(g), (g["e"][1] - g["e"][0]).mean(), 100 * (g["r"][1] - g["r"][0]).mean(), (g["c"][1] - g["c"][0]).mean()))
    terz = pd.qcut(H.sigma, 3, labels=["σ niedrig", "σ mittel", "σ hoch"])
    for t_ in terz.cat.categories:
        Hs = H[terz == t_]
        Hs = Hs[Hs.groupby("tag").symbol.transform("size") >= 2].reset_index(drop=True)
        if len(Hs) > 20:
            p("   b) innerhalb %-9s %4d Einstiege: S %+.3f" % (t_, len(Hs), Anlage(Hs).S(np.log(Hs.L.to_numpy()), Hs.ertrag_s.to_numpy())[0]))
    for nm, Hs in (("Dez–Apr", H[H.tag < "2026-05-01"]), ("Mai–Okt", H[H.tag >= "2026-05-01"]), ("nur gemailt (a)", H[H.teil == "a_gemailt"])):
        Hs = Hs[Hs.groupby("tag").symbol.transform("size") >= 2].reset_index(drop=True)
        p("   c) %-16s %4d Einstiege %3d Tage: S %+.3f" % (nm, len(Hs), Hs.tag.nunique(), Anlage(Hs).S(np.log(Hs.L.to_numpy()), Hs.ertrag_s.to_numpy())[0]))
    F = hauptmenge(E, "futures")
    if len(F) > 20:
        AF = Anlage(F)
        uf = urteil(AF.S(F.x.to_numpy(), F.ertrag_s.to_numpy())[0], AF.S(AF.null_platzhalter(F.x.to_numpy(), rng, N_NULL), F.ertrag_s.to_numpy()))
        p("   d) Terminmarkt-Einstiege unter sich: %d Einstiege %d Tage: S %+.3f · Platzhalter P95 %+.3f, p(oben) %.3f" % (
            len(F), F.tag.nunique(), uf["S"], uf["p95"], uf["p_oben"]))
    stufen = [0, 1e6, 5e6, 20e6, np.inf]
    lab = ["< 1 Mio", "1–5 Mio", "5–20 Mio", "≥ 20 Mio"]
    H2 = H.assign(e=e, st=pd.cut(H.L, stufen, labels=lab, right=False))
    p("   e) absolute Stufen wie 2.704 (ertrag_s abzüglich Tagesmittel): " + " · ".join(
        "%s %+.3f (%d)" % (l_, H2[H2.st == l_].e.mean(), (H2.st == l_).sum()) for l_ in lab))
    with open(os.path.join(HIER, "w8_liquiditaet_messung.txt"), "w", encoding="utf-8") as f_:
        f_.write("\n".join(TXT) + "\n")
    with open(SPERRE, "a", encoding="utf-8") as f_:
        f_.write("fertig %s · S %+.4f · %s\n" % (datetime.now().isoformat(timespec="seconds"), S0, "TRÄGT" if traegt else "TRÄGT NICHT"))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    messung() if "--messung" in sys.argv else main()

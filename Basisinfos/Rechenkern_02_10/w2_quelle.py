"""W-II (E-185) — PREISABSTAND ANDERER BÖRSEN (A) und ORDERBUCH-SCHIEFLAGE (B) auf den REGEL0-Einstigen der Menge b.
Vorabfestlegung: Basisinfos/Vorabfestlegung_W2_Neue_Quelle_22_11.md (§1–§7, Ladungen §9). Nur lesend, kein Netz, kein LLM.
Messanlage wie W-VIII (w8_liquiditaet.py), einzige Änderungen laut Festlegung: q rangt x (höchstes x +0,5), zwei Kandidaten mit
Holm, Merkmal aus der Signalstunde.

VORAB FESTGELEGT
  Menge       g7_stufe3_menge_b.csv (2.435); HAUPTMENGE je Kandidat = Merkmal bekannt UND ertrag_s bekannt, nur Tage mit ≥ 2;
              Spot- und Terminmarkt-Einstiege gemeinsam
  Merkmale    x_A = data/_w2/preisabstand/x_a.csv (Spalte x_a) · x_B = data/_w2/bookdepth/x_b.csv (Spalte x_b, E-186: nur ±1/±2)
  Zielgröße   ertrag_s aus B5 (data/_g7/regel0/stufe3_zielgroesse_b.csv) — unverändert
  Statistik   je Tag q = Rang(x)/(n−1) − 0,5 (höchstes x +0,5), e = ertrag_s − Tagesmittel; S = Σ q·e / Σ q²
  Nullwelt    HAUPT Platzhalter (Asset-Niveau vertauscht, Abweichung mit zufälligem Vorzeichen je Asset), 2.000 Ziehungen,
              p = Anteil der Nullwelt ≥ S · AUSKUNFT Vertauschung im Tag
  Holm        kleinerer p ≤ 0,025 -> dieser trägt; dann der andere bei p ≤ 0,05; „trägt“ zusätzlich nur mit ≥ 20 Blöcken
  Selbsttest  G-Asset, G-Asset+Zeit (Niveauanteil und Beharrlichkeit aus dem ECHTEN Merkmal, ohne Ertrag), G-Handel; 1.000 Ziehungen,
              Nullwelt 400; Soll je Kandidat ≤ 2,5 % (Toleranz 3,5 %), Familie ≤ 5 % (Toleranz 6,5 %)
  Auflösung   Pflanzung ertrag_s + s·q(Platzhalter) in EINEN Kandidaten, s = 0,05/0,10/0,20/0,30/0,50 σ, 300 je Stärke, Fund unter Holm

    python w2_quelle.py                # Anlage + Selbsttest + Auflösung (KEIN Blick auf ein Merkmal gegen den Ertrag)
    python w2_quelle.py --genauigkeit  # nur bei Überschreitung: neuer Startwert, 4.000 Ziehungen (wie W-VIII §3.1)
    python w2_quelle.py --messung      # GENAU EINMAL, nur nach Freigabe (Sperrdatei)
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

MENGE = os.path.join(HIER, "g7_stufe3_menge_b.csv")
ZIEL = os.path.join(PROJ, "data", "_g7", "regel0", "stufe3_zielgroesse_b.csv")
XA = os.path.join(PROJ, "data", "_w2", "preisabstand", "x_a.csv")
XB = os.path.join(PROJ, "data", "_w2", "bookdepth", "x_b.csv")
KOPIE = os.path.join(PROJ, "data", "_g7", "kurse")
SPERRE = os.path.join(PROJ, "data", "_g7", "regel0", "w2_quelle_MESSUNG_GELAUFEN.txt")
N_NULL = 2000
MIN_BLOECKE = 20
ALPHA1, ALPHA2 = 0.025, 0.05
KAND = ("A", "B")
NAME = {"A": "(A) Preisabstand", "B": "(B) Orderbuch"}
SPALTE = {"A": "x_a", "B": "x_b"}
BOERSEN = ("upbit", "bithumb", "coinbase")
TXT = []
ROH = {}


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    TXT.append(s)


def lade() -> pd.DataFrame:
    """Alle 2.435 Einstiege mit beiden Merkmalen und der Zielgröße (eine Zeile je Einstieg, Schlüssel symbol + stunde)."""
    E = pd.read_csv(MENGE, sep=";")
    Z = pd.read_csv(ZIEL, sep=";")
    E = E.merge(Z[["symbol", "stunde", "tag", "ertrag24", "sigma", "ertrag_s", "a24", "b24"]], on=["symbol", "stunde"], how="left",
                validate="one_to_one")
    A = pd.read_csv(XA, sep=";")
    a_sp = ["x_a", "n_boersen"] + ["%s_%s" % (b, k) for b in BOERSEN for k in ("niveau", "dev")]
    E = E.merge(A[["symbol", "signalstunde", "stunde"] + a_sp], on=["symbol", "signalstunde", "stunde"], how="left", validate="one_to_one")
    B = pd.read_csv(XB, sep=";")
    E = E.merge(B[["symbol", "signalstunde", "stunde", "x_b", "i1", "i2", "tiefe2_usdt"]], on=["symbol", "signalstunde", "stunde"],
                how="left", validate="one_to_one")
    assert len(E) == 2435, len(E)
    E["i"] = np.arange(len(E))
    return E


def hauptmenge(E: pd.DataFrame, spalte: str) -> pd.DataFrame:
    H = E[np.isfinite(E[spalte].astype(float)) & E.ertrag_s.notna()].copy()
    H = H[H.groupby("tag").symbol.transform("size") >= 2]
    H = H.sort_values(["tag", "symbol"]).reset_index(drop=True)
    H["x"] = H[spalte].astype(float)
    return H


class Anlage:
    """Vorberechnete Tagesstruktur; S für viele Merkmale auf einmal (Zeilen = Ziehungen)."""

    def __init__(self, H: pd.DataFrame):
        self.tag_nr = pd.factorize(H.tag)[0]
        _, self.start, self.anz = np.unique(self.tag_nr, return_index=True, return_counts=True)
        self.n_t = self.anz[self.tag_nr]
        self.sym_nr, self.syms = pd.factorize(H.symbol)
        self.off = self.tag_nr.astype(float) * 1e6
        self.stunde = H.stunde.to_numpy()
        self.idx = H.i.to_numpy()

    def q(self, X: np.ndarray) -> np.ndarray:
        """X (m × n) -> q (m × n): Rang von x im Tag auf [−0,5; +0,5], HÖCHSTES x +0,5. Tagesgrenzen über einen Versatz (|x| < 1e5)."""
        X = np.atleast_2d(X)
        o = np.argsort(self.off[None, :] + X, axis=1, kind="stable")        # innerhalb des Tages: kleinstes x zuerst -> Rang 0
        r = np.empty_like(o)
        r[np.arange(len(X))[:, None], o] = np.arange(X.shape[1])[None, :]
        rang = r - self.start[self.tag_nr][None, :]                         # 0 .. n_t−1, n_t−1 = höchstes x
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


def anteil_niveau(x: np.ndarray, A: Anlage) -> float:
    a = np.bincount(A.sym_nr, x) / np.bincount(A.sym_nr)
    return float(np.var(a[A.sym_nr]) / np.var(x))


def beharrlichkeit(x: np.ndarray, A: Anlage) -> tuple:
    """Lag-1-Korrelation der Abweichung vom eigenen Niveau über die zeitlich geordneten Einstiege je Asset (nur Merkmal)."""
    a = np.bincount(A.sym_nr, x) / np.bincount(A.sym_nr)
    d = x - a[A.sym_nr]
    u, w = [], []
    for s in range(len(A.syms)):
        ix = np.where(A.sym_nr == s)[0]
        if len(ix) >= 2:
            ix = ix[np.argsort(A.stunde[ix], kind="stable")]
            u.extend(d[ix[:-1]]); w.extend(d[ix[1:]])
    return float(np.corrcoef(u, w)[0, 1]), len(u)


# ---- Platzhalter-Merkmale OHNE Bezug zur Zukunft (Selbsttest) -------------------------------------------------------------
def g_asset(A, rng):
    return rng.normal(size=len(A.syms))[A.sym_nr] + 0.05 * rng.normal(size=len(A.sym_nr))


def g_asset_zeit(A, rng, b, phi):
    """Niveau je Asset (Anteil b der Varianz) + AR(phi) über die Einstiege des Assets (zeitlich geordnet) + Rauschen."""
    n = len(A.sym_nr)
    lev = rng.normal(size=len(A.syms))[A.sym_nr] * np.sqrt(b)
    w = np.empty(n)
    for ix in A._folgen:
        y = rng.normal(); w[ix[0]] = y
        for j in ix[1:]:
            y = phi * y + np.sqrt(1 - phi * phi) * rng.normal(); w[j] = y
    return lev + np.sqrt(1 - b) * (np.sqrt(0.7) * w + np.sqrt(0.3) * rng.normal(size=n))


def g_handel(A, rng):
    return rng.normal(size=len(A.sym_nr))


def folgen(A: Anlage):
    A._folgen = [ix[np.argsort(A.stunde[ix], kind="stable")] for ix in pd.Series(A.sym_nr).groupby(A.sym_nr).indices.values()]


def p_oben(S0: float, null: np.ndarray) -> float:
    return float((null >= S0).mean())


def holm(pa: float, pb: float) -> dict:
    """Holm über zwei: kleinerer p ≤ 0,025 -> verworfen, dann der andere bei ≤ 0,05. Gleichstand: beide gleich behandelt."""
    lo, hi = ("A", "B") if pa <= pb else ("B", "A")
    pv = {"A": pa, "B": pb}
    r = {"A": False, "B": False}
    if pv[lo] <= ALPHA1:
        r[lo] = True
        r[hi] = pv[hi] <= ALPHA2
    return r


def kopf(E, H, A, k):
    x = H.x.to_numpy()
    nt = H.groupby("tag").size()
    nb = bloecke(H.tag)
    p("   HAUPTMENGE %-17s %4d Einstiege · %3d Tage · %3d Assets · Blöcke (15 T) %d%s" % (
        NAME[k], len(H), H.tag.nunique(), H.symbol.nunique(), nb, "" if nb >= MIN_BLOECKE else "  ⚠ < 20: KEIN BEFUND"))
    gl = int(H.assign(x=x).groupby("tag").x.apply(lambda s: s.duplicated().sum()).sum())
    p("      je Tag Median %d, P90 %d, max %d · Spot %d / Terminmarkt %d · x P5 %+.4f · Median %+.4f · P95 %+.4f · Gleichstände im Tag %d"
      % (nt.median(), nt.quantile(0.9), nt.max(), int((H.zusatz == 0).sum()), int((H.zusatz == 1).sum()),
         *np.percentile(x, [5, 50, 95]), gl))
    vc = H.symbol.value_counts()
    p("      Einstiege je Asset Median %d, max %d (%s) · ρ(x, σ) %+.2f  [nur Merkmal gegen Merkmal, kein Ertrag]" % (
        vc.median(), vc.max(), vc.index[0], pd.Series(x).corr(H.sigma.reset_index(drop=True), method="spearman")))


def gegenproben(Hs, As, rng):
    p("\n   Gegenproben der Rechenwege (Platzhalter-Merkmale, nicht die echten):")
    for k in KAND:
        H, A = Hs[k], As[k]
        z = H.ertrag_s.to_numpy()
        xf = rng.normal(size=len(H))
        s_vec = float(A.S(xf, z)[0])
        num = den = 0.0
        for _t, g in pd.DataFrame({"t": H.tag, "x": xf, "z": z}).groupby("t"):
            n = len(g); r = g.x.rank().to_numpy() - 1                 # höchstes x -> n−1 -> +0,5
            q = r / (n - 1) - 0.5; e = g.z.to_numpy() - g.z.mean()
            num += (q * e).sum(); den += (q * q).sum()
        Xn = A.null_tag(xf, rng, 3)
        ok_perm = all(sorted(Xn[i][A.tag_nr == d]) == sorted(xf[A.tag_nr == d]) for i in range(3) for d in range(0, A.tag_nr.max() + 1, 37))
        Xp = A.null_platzhalter(xf, rng, 3)
        ok_pl = all(np.allclose(np.sort(np.abs(Xp[i] - np.bincount(A.sym_nr, Xp[i])[A.sym_nr] / np.bincount(A.sym_nr)[A.sym_nr])),
                                np.sort(np.abs(xf - np.bincount(A.sym_nr, xf)[A.sym_nr] / np.bincount(A.sym_nr)[A.sym_nr])))
                    for i in range(3))
        hx = A.q(np.arange(len(H), dtype=float))[0]
        ok_r = bool(np.allclose(hx[A.start + A.anz - 1], 0.5) and np.allclose(hx[A.start], -0.5))
        p("     %s: S Matrix gegen Tagesschleife %.1e · Vertauschung im Tag %s · Platzhalter erhält |Abweichung| %s · höchstes x = +0,5 %s"
          % (NAME[k], abs(s_vec - num / den), ok_perm, ok_pl, ok_r))
    t = [holm(0.02, 0.04), holm(0.04, 0.02), holm(0.02, 0.06), holm(0.06, 0.01), holm(0.03, 0.04), holm(0.025, 0.05)]
    soll = [{"A": True, "B": True}, {"A": True, "B": True}, {"A": True, "B": False}, {"A": False, "B": True},
            {"A": False, "B": False}, {"A": True, "B": True}]
    p("     Holm an sechs Hand-Fällen: %s" % ("alle richtig" if t == soll else "⚠ FALSCH %s" % t))


def selbsttest(Hs, As, par, rng, N, M):
    z = {k: Hs[k].ertrag_s.to_numpy() for k in KAND}
    gens = [("G-Asset (nur Niveau)", lambda k: g_asset(As[k], rng)),
            ("G-Asset+Zeit (Niveau/Beharrlichkeit echt)", lambda k: g_asset_zeit(As[k], rng, *par[k])),
            ("G-Handel (unabhängig)", lambda k: g_handel(As[k], rng)),
            ("Auskunft: G-Asset+Zeit wie W-VIII (b roh, AR 0,9)", lambda k: g_asset_zeit(As[k], rng, ROH[k], 0.9))]
    p("   %-50s %12s %12s %12s   %s" % ("Generator", "(A) ≤ 0,025", "(B) ≤ 0,025", "FAMILIE", "Auskunft: im Tag (A)/(B) · unten (A)/(B)"))
    bestanden = True
    for name, gen in gens:
        f = {"A": 0, "B": 0, "fam": 0, "tA": 0, "tB": 0, "uA": 0, "uB": 0}
        for _ in range(N):
            pv = {}
            for k in KAND:
                xg = gen(k)
                S0 = As[k].S(xg, z[k])[0]
                nh = As[k].S(As[k].null_platzhalter(xg, rng, M), z[k])
                nn = As[k].S(As[k].null_tag(xg, rng, M), z[k])
                pv[k] = p_oben(S0, nh)
                f[k] += pv[k] <= ALPHA1
                f["t" + k] += p_oben(S0, nn) <= ALPHA1
                f["u" + k] += float((nh <= S0).mean()) <= ALPHA1
            f["fam"] += any(holm(pv["A"], pv["B"]).values())
        ok_ = f["A"] / N <= 0.035 and f["B"] / N <= 0.035 and f["fam"] / N <= 0.065
        if not name.startswith("Auskunft"):                                 # die vierte Zeile zählt nicht zum Urteil
            bestanden &= ok_
        p("   %-50s %10.1f %% %10.1f %% %10.1f %%   %.1f / %.1f %% · %.1f / %.1f %%%s" % (
            name, 100 * f["A"] / N, 100 * f["B"] / N, 100 * f["fam"] / N, 100 * f["tA"] / N, 100 * f["tB"] / N,
            100 * f["uA"] / N, 100 * f["uB"] / N, "" if ok_ else "  ⚠ über der Toleranz"))
    return bestanden


def aufloesung(E, Hs, As, par, rng, M):
    zg = E.ertrag_s.to_numpy().astype(float)
    for ziel in KAND:
        ander = "B" if ziel == "A" else "A"
        med = float(Hs[ziel].sigma.median())
        zeile = []
        for s in (0.05, 0.1, 0.2, 0.3, 0.5):
            k_ = 0
            for _ in range(300):
                xg = {kk: g_asset_zeit(As[kk], rng, *par[kk]) for kk in KAND}
                zp = zg.copy()
                zp[As[ziel].idx] += s * As[ziel].q(xg[ziel])[0]                # Pflanzung NUR in den Zielkandidaten
                pv = {}
                for kk in KAND:
                    zk = zp[As[kk].idx]
                    pv[kk] = p_oben(As[kk].S(xg[kk], zk)[0], As[kk].S(As[kk].null_platzhalter(xg[kk], rng, M), zk))
                k_ += holm(pv["A"], pv["B"])[ziel]
            zeile.append("%.2fσ (≈%.2f %%): %3.0f %%" % (s, 100 * s * med, k_ / 3))
        p("   in %-17s (σ Median %.2f %%, %s unbepflanzt): %s" % (NAME[ziel], 100 * med, NAME[ander], " · ".join(zeile)))
    p("   (s = Unterschied höchster − niedrigster Einstieg desselben Tages; obere Tageshälfte gegen untere ≈ s/2; Fund = unter Holm verworfen)")


def kalibriere(A: Anlage, b_ist: float, phi_ist: float, rng, wdh=12):
    """Niveauanteil b und Beharrlichkeit phi für G-Asset+Zeit so wählen, dass der Generator AUF DERSELBEN Anlage dieselben zwei
    Kennzahlen liefert wie das echte Merkmal. Grund: bei median 2–3 Einstiegen je Asset sind beide Kennzahlen roh verzerrt
    (Abweichungen vom eigenen Mittel summieren sich zu null -> Lag-1-Korrelation nach unten, Niveauanteil nach oben).
    Nur Merkmal, kein Ertrag."""
    best = None
    for b in np.arange(0.0, 0.951, 0.05):
        for phi in (-0.8, -0.6, -0.4, -0.3, -0.2, -0.1, 0.0, 0.2, 0.4, 0.5, 0.6, 0.7, 0.8, 0.85, 0.9, 0.95):   # auch Gegenbeharrlichkeit
            kb = kp = 0.0
            for _ in range(wdh):
                xg = g_asset_zeit(A, rng, b, phi)
                kb += anteil_niveau(xg, A); kp += beharrlichkeit(xg, A)[0]
            kb /= wdh; kp /= wdh
            d = (kb - b_ist) ** 2 + (kp - phi_ist) ** 2
            if best is None or d < best[0]:
                best = (d, float(b), float(phi), kb, kp)
    return best


def vorbereiten(E, rng):
    Hs = {k: hauptmenge(E, SPALTE[k]) for k in KAND}
    As = {k: Anlage(Hs[k]) for k in KAND}
    par = {}
    for k in KAND:
        folgen(As[k])
        x = Hs[k].x.to_numpy()
        b = anteil_niveau(x, As[k])
        phi, npaar = beharrlichkeit(x, As[k])
        d, bk, pk, kb, kp = kalibriere(As[k], b, phi, rng)
        par[k] = (bk, pk)
        ROH[k] = b
        p("      %s: roh Anteil Asset-Niveau an Var(x) %.2f · Lag-1 der Abweichung je Asset (%d Paare) %+.2f" % (NAME[k], b, npaar, phi))
        p("         -> G-Asset+Zeit kalibriert b %.2f, phi %.2f (liefert auf derselben Anlage roh %.2f / %+.2f, Abstand %.4f)" % (bk, pk, kb, kp, d))
    return Hs, As, par


def main(genau=False):
    rng = np.random.default_rng(20261124 if genau else 20261123)
    N = 4000 if genau else 1000
    M = 400
    t0 = time.time()
    p("W-II PREISABSTAND (A) und ORDERBUCH (B) — %s · %s" % ("GENAUIGKEITSLAUF (neuer Startwert, 4.000 Ziehungen)" if genau else
                                                             "Anlage, Selbsttest, Auflösung", datetime.now().strftime("%Y-%m-%d %H:%M")))
    E = lade()
    p("\n1  MENGE b: %d Einstiege · ertrag_s bekannt %d · x_A bekannt %d · x_B bekannt %d · beide %d" % (
        len(E), int(E.ertrag_s.notna().sum()), int(E.x_a.notna().sum()), int(E.x_b.notna().sum()), int((E.x_a.notna() & E.x_b.notna()).sum())))
    Hs, As, par = vorbereiten(E, rng)
    for k in KAND:
        kopf(E, Hs[k], As[k], k)
    gem = len(set(Hs["A"].i) & set(Hs["B"].i))
    p("      gemeinsame Einstiege beider Hauptmengen %d · ρ(x_A, x_B) auf ihnen %+.2f  [Merkmal gegen Merkmal]" % (
        gem, E.loc[E.i.isin(set(Hs["A"].i) & set(Hs["B"].i)), ["x_a", "x_b"]].corr(method="spearman").iloc[0, 1]))
    gegenproben(Hs, As, rng)

    p("\n2  SELBSTTEST NULL (Platzhalter ohne Bezug zur Zukunft, ECHTES ertrag_s; einseitig oben; %d Ziehungen, Nullwelt je Ziehung %d)" % (N, M))
    p("   Soll je Kandidat ≤ 2,5 % (Toleranz 3,5 %) · Familie (Holm, mind. einer verworfen) ≤ 5 % (Toleranz 6,5 %)")
    bestanden = selbsttest(Hs, As, par, rng, N, M)

    if not genau:
        p("\n3  AUFLÖSUNG (Pflanzung ertrag_s + s·q(Platzhalter G-Asset+Zeit) in EINEN Kandidaten; 300 Ziehungen je Stärke)")
        aufloesung(E, Hs, As, par, rng, M)
    p("\n   => ANLAGE %s (%.0f s)" % ("BESTANDEN (alle drei Generatoren in der Toleranz)" if bestanden else "⚠ NICHT BESTANDEN", time.time() - t0))
    with open(os.path.join(HIER, "w2_quelle_genauigkeit.txt" if genau else "w2_quelle_anlage.txt"), "w", encoding="utf-8") as f_:
        f_.write("\n".join(TXT) + "\n")


# ---- MESSUNG (genau einmal) ------------------------------------------------------------------------------------------------
def umsatz_24h(E: pd.DataFrame) -> np.ndarray:
    """Auskunft f: Umsatz USD über die 24 lückenlosen Stunden BIS EINSCHLIESSLICH der Signalstunde (nichts ab t), Kurskopie mode=ro."""
    con = {f: sqlite3.connect("file:%s?mode=ro" % os.path.join(KOPIE, f).replace("\\", "/"), uri=True)
           for f in ("stundenkurse.db", "stundenkurse_alle.db")}
    mb = {r[0] for r in con["stundenkurse.db"].execute("SELECT DISTINCT symbol FROM stundenkurse")}
    U = {}
    for sym, g in E.groupby("symbol"):
        c = con["stundenkurse.db" if sym in mb else "stundenkurse_alle.db"]
        k = pd.DataFrame(c.execute("SELECT stunde, close, volumen FROM stundenkurse WHERE symbol=? AND stunde >= '2025-11-01'",
                                   (sym,)).fetchall(), columns=["stunde", "close", "vol"])
        if k.empty:
            continue
        k.index = pd.to_datetime(k.stunde)
        usd = (k.vol.fillna(0.0).astype(float) * k.close.astype(float)).sort_index()
        voll = usd.reindex(pd.date_range(usd.index.min(), usd.index.max(), freq="h"))
        r24 = voll.rolling(24, min_periods=24).sum()
        for st in g.signalstunde:
            U[(sym, st)] = float(r24.get(pd.Timestamp(st), np.nan))
    for c_ in con.values():
        c_.close()
    return np.array([U.get((s, t), np.nan) for s, t in zip(E.symbol, E.signalstunde)])


def S_von(E, spalte, teil=None):
    Ex = E if teil is None else E[teil]
    H = hauptmenge(Ex, spalte)
    if len(H) < 20:
        return None, len(H), H.tag.nunique()
    return float(Anlage(H).S(H.x.to_numpy(), H.ertrag_s.to_numpy())[0]), len(H), H.tag.nunique()


def messung():
    if os.path.exists(SPERRE):
        sys.exit("Die Messung ist schon gelaufen (%s) — nie wieder." % SPERRE)
    with open(SPERRE, "w", encoding="utf-8") as f_:
        f_.write("gestartet %s\n" % datetime.now().isoformat(timespec="seconds"))
    rng = np.random.default_rng(20261125)
    p("W-II PREISABSTAND (A) und ORDERBUCH (B) — MESSUNG (genau einmal) · %s" % datetime.now().strftime("%Y-%m-%d %H:%M"))
    E = lade()
    Hs = {k: hauptmenge(E, SPALTE[k]) for k in KAND}
    As = {k: Anlage(Hs[k]) for k in KAND}
    U = {}
    for k in KAND:
        H, A = Hs[k], As[k]
        x, z = H.x.to_numpy(), H.ertrag_s.to_numpy()
        S0 = A.S(x, z)[0]
        nh = A.S(A.null_platzhalter(x, rng, N_NULL), z)
        nn = A.S(A.null_tag(x, rng, N_NULL), z)
        U[k] = dict(S=float(S0), mitte=float(nh.mean()), p5=float(np.percentile(nh, 5)), p95=float(np.percentile(nh, 95)),
                    p=p_oben(S0, nh), p_unten=float((nh <= S0).mean()), p_tag=p_oben(S0, nn), nb=bloecke(H.tag))
    h = holm(U["A"]["p"], U["B"]["p"])
    erg = {}
    for k in KAND:
        u = U[k]
        erg[k] = h[k] and u["nb"] >= MIN_BLOECKE
        p("\n%s: %d Einstiege · %d Tage · %d Assets · %d Blöcke" % (NAME[k], len(Hs[k]), Hs[k].tag.nunique(), Hs[k].symbol.nunique(), u["nb"]))
        p("   S = %+.4f σ (höchster − niedrigster Einstieg desselben Tages) · Platzhalter-Null Mitte %+.4f, P5 %+.4f, P95 %+.4f · p(oben) %.4f"
          % (u["S"], u["mitte"], u["p5"], u["p95"], u["p"]))
        p("   Auskunft Vertauschung im Tag p(oben) %.4f · Gegenrichtung p(unten) %.4f%s" % (
            u["p_tag"], u["p_unten"], "  — GEGENRICHTUNG (≤ 0,025, keine Aussage nach vorn, nur Vermerk)" if u["p_unten"] <= ALPHA1 else ""))
    p("\nHOLM über zwei (kleinerer p ≤ 0,025, dann der andere ≤ 0,05; dazu ≥ 20 Blöcke):")
    for k in KAND:
        p("   %s => %s" % (NAME[k], "TRÄGT" if erg[k] else "TRÄGT NICHT"))

    p("\nAUSKUNFT (kein Urteil, kein Befund, vorab festgelegt §6):")
    for b in BOERSEN:                                                       # a
        s_, n_, t_ = S_von(E, "%s_dev" % b)
        p("   a) (A) nur %-9s %4d Einstiege %3d Tage: S %s" % (b, n_, t_, "%+.3f" % s_ if s_ is not None else "—"))
    niv = E[["%s_niveau" % b for b in BOERSEN]].where(E[["%s_dev" % b for b in BOERSEN]].notna().to_numpy())
    E["x_a_niveau"] = niv.mean(axis=1, skipna=True)
    s_, n_, t_ = S_von(E, "x_a_niveau")                                     # b
    p("   b) (A) Niveau p_b(Signalstunde) statt Abweichung %4d Einstiege %3d Tage: S %s" % (n_, t_, "%+.3f" % s_ if s_ is not None else "—"))
    for k in KAND:
        for nm, teil in (("Spot (zusatz 0)", E.zusatz == 0), ("Terminmarkt (zusatz 1)", E.zusatz == 1),     # c
                         ("Dez–Apr", E.tag < "2026-05-01"), ("Mai–Okt", E.tag >= "2026-05-01"), ("nur gemailt (a)", E.teil == "a_gemailt")):  # d
            s_, n_, t_ = S_von(E, SPALTE[k], teil)
            p("   %s) %s %-23s %4d Einstiege %3d Tage: S %s" % ("c" if "zusatz" in nm else "d", NAME[k], nm, n_, t_,
                                                               "%+.3f" % s_ if s_ is not None else "—"))
    for k in KAND:                                                          # e
        H, A = Hs[k], As[k]
        q = A.q(H.x.to_numpy())[0]; e = A.e(H.ertrag_s.to_numpy())
        halb = np.where(q > 0, 1, np.where(q < 0, 0, np.nan))
        d_ = pd.DataFrame({"t": H.tag, "h": halb, "e": e, "r": H.ertrag24.to_numpy(),
                           "c": (H.a24.astype(float) - H.b24.astype(float)).to_numpy()})
        g = d_.dropna().groupby(["t", "h"])[["e", "r", "c"]].mean().unstack().dropna()
        p("   e) %s obere − untere Tageshälfte über %d Tage: ertrag_s %+.3f σ · Ertrag 24 h %+.2f %% · Chance−Spiegel (A24−B24) %+.3f" % (
            NAME[k], len(g), (g["e"][1] - g["e"][0]).mean(), 100 * (g["r"][1] - g["r"][0]).mean(), (g["c"][1] - g["c"][0]).mean()))
    E["u24"] = umsatz_24h(E)                                                # f
    E["tiefe_rel"] = np.log(E.tiefe2_usdt.astype(float) / E.u24)
    E.loc[~np.isfinite(E.tiefe_rel) | E.x_b.isna(), "tiefe_rel"] = np.nan
    for sp, nm in (("tiefe_rel", "Tiefe ±2 %% / Umsatz 24 h (ln)"), ("i1", "Schieflage nur ±1 %%"), ("i2", "Schieflage nur ±2 %%")):
        Ex = E.copy()
        Ex.loc[Ex.x_b.isna(), sp] = np.nan
        s_, n_, t_ = S_von(Ex, sp)
        p("   f) (B) %-32s %4d Einstiege %3d Tage: S %s" % (nm % (), n_, t_, "%+.3f" % s_ if s_ is not None else "—"))
    G = E[E.x_a.notna() & E.x_b.notna() & E.ertrag_s.notna()].copy()       # g
    G = G[G.groupby("tag").symbol.transform("size") >= 2].sort_values(["tag", "symbol"]).reset_index(drop=True)
    if len(G) >= 20:
        AG = Anlage(G)
        G["x"] = AG.q(G.x_a.to_numpy().astype(float))[0] + AG.q(G.x_b.to_numpy().astype(float))[0]
        p("   g) beide zusammen (Rangsumme) auf %d gemeinsamen Einstiegen, %d Tage: S %+.3f  — nur Auskunft, kein dritter Test" % (
            len(G), G.tag.nunique(), AG.S(G.x.to_numpy(), G.ertrag_s.to_numpy())[0]))
    with open(os.path.join(HIER, "w2_quelle_messung.txt"), "w", encoding="utf-8") as f_:
        f_.write("\n".join(TXT) + "\n")
    with open(SPERRE, "a", encoding="utf-8") as f_:
        f_.write("fertig %s · S(A) %+.4f p %.4f · S(B) %+.4f p %.4f · A %s · B %s\n" % (
            datetime.now().isoformat(timespec="seconds"), U["A"]["S"], U["A"]["p"], U["B"]["S"], U["B"]["p"],
            "TRÄGT" if erg["A"] else "TRÄGT NICHT", "TRÄGT" if erg["B"] else "TRÄGT NICHT"))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    if "--messung" in sys.argv:
        messung()
    else:
        main(genau="--genauigkeit" in sys.argv)

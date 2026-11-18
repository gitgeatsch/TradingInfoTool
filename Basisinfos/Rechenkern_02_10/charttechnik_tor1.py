"""Charttechnik Tor 1 — M-A1 Swing-Marken, M-A2 runde Zahlen, M-C Trendfolge (Vorabfestlegung_Charttechnik_Tor1_17_11.md, E-179).

Freigegeben vom Nutzer 18.11.2026 (*„Ja, freigeben“*). Nur lesend auf der Messbasis ``data/messdaten.db`` (mode=ro), kein Netz, kein LLM.

    python charttechnik_tor1.py --bau          # Ereignisse + Signale rechnen, in data/_charttechnik/ ablegen (KEIN Urteil, keine Zahl echt/künstlich)
    python charttechnik_tor1.py --pruefe       # Vorgriffsprobe + zweiter Weg (30 Assets)
    python charttechnik_tor1.py --selbsttest   # Generator-Nullwelten, Pflanzung, M-C-Nullwelten, Asset-Vorurteil (aus dem Bau)
    python charttechnik_tor1.py --synthetisch  # synthetische Welten M-A (Stunden, Hintergrund)
    python charttechnik_tor1.py --messung      # GENAU EINMAL, erst nach bestandenem Selbsttest
    python charttechnik_tor1.py --mc_treu --welten 400   # M-C treuer Generator + Treueprobe (§13), kein k = 0 der echten Daten
    python charttechnik_tor1.py --messung_mc   # M-C GENAU EINMAL (§14), erst nach bestandener Treueprobe und Freigabe

⚠️ Der Bau rechnet die echten Ereignisse mit, gibt aber KEINE Zahl aus, die echte gegen künstliche Marken vergleicht. Diese Zahl
entsteht nur in ``--messung``; das Werkzeug verweigert sie, solange ``charttechnik_tor1_selbsttest.txt`` nicht „FREIGEGEBEN“ trägt.

Umsetzungsdetails, die die Vorabfestlegung nicht ausschreibt (vor dem ersten Blick festgelegt, 18.11.):
  * Ein Ereignis zählt nur, wenn sein ganzes Fenster H = 10 Tage im Abschnitt liegt (letzte Periode nicht abgeschlossen).
  * M-A: Ereignisse ab 2019-01-01 (2019–22 Epochen-Auskunft), Urteil ab 2023-01-01. Künstliche Abstände aus den echten
    nächsten Abständen derselben Art, Seite, Asset, Kalenderjahr; gibt es dort keine, entfällt die künstliche Marke an dem Tag.
  * Ziehungen 0..39 = Messung (R = 40), 40..139 = Vorrat für die Generator-Nullwelten (100).
  * M-C: Abschnitte mit Zeilen ab 2023; ein Abschnitt mit < 2 Zeilen entfällt.
"""
from __future__ import annotations

import argparse
import math
import os
import pickle
import sys
import time
import zlib
from datetime import date, timedelta

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HIER))
sys.path.insert(0, PROJ)
os.chdir(PROJ)

DB = "data/messdaten.db"
ABLAGE = os.path.join(PROJ, "data", "_charttechnik")
BAU = os.path.join(ABLAGE, "tor1_bau.pkl")
TXT_SELBST = os.path.join(HIER, "charttechnik_tor1_selbsttest.txt")
TXT_MESS = os.path.join(HIER, "charttechnik_tor1.txt")
TXT_PRUEF = os.path.join(HIER, "charttechnik_tor1_pruefung.txt")
TXT_SYN = os.path.join(HIER, "charttechnik_tor1_synthetisch.txt")
TXT_MCSYN = os.path.join(HIER, "charttechnik_tor1_mc_synthetisch.txt")
TXT_MESS_MC = os.path.join(HIER, "charttechnik_tor1_mc.txt")

SAAT = 20261118
KERN = {"BTC", "ETH", "SOL"}
PEG = {"USDC", "TUSD", "USDP", "FDUSD", "USD1", "XUSD", "BUSD", "PAX", "SUSD", "EUR", "EURI", "AEUR", "GBP", "AUD", "PAXG", "BFUSD", "USDSOLD"}
PEG_NACHTRAG = {"BFUSD", "USDSOLD"}     # 18.11. Prüfer: Stablecoins fehlten (Bau und synthetische Welten liefen noch mit ihnen als „rest“;
                                        # USDSOLD endet 2020, ohne Wirkung auf das Urteil)
GEBUNDEN = {"WBTC", "WBETH", "BNSOL"}   # an BTC/ETH/SOL gebunden — bleiben in „übrige“, Anteil wird ausgewiesen
K_GRUPPE = 9                            # Je-Tag-Versatz aus Gruppen von 9 Welten (≈ 540 Assets ≈ echte Größe, Prüfer 18.11. MUSS 1)
TAG0 = date(2019, 1, 1)                 # erster Ereignistag (Auskunft)
URTEIL0 = date(2023, 1, 1)
ENDE = date(2026, 9, 20)
NTAGE = (ENDE - TAG0).days + 1
U0 = (URTEIL0 - TAG0).days              # Index des ersten Urteilstags
H = 10                                  # Fenster M-A
X_ATR = 1.0
TOTZONE = 0.5
CLUSTER = 0.3
BLOCK_A = 30                            # max(15, 3*10)
BLOCK_C = 21                            # max(15, 3*7)
NBLOCK_A = (NTAGE - U0 + BLOCK_A - 1) // BLOCK_A
KLASSEN = (0.5, 1.0, 1.5, 2.5)          # Untergrenzen der Abstandsklassen
R_MESS = 40
R_VORRAT = 100
R_ALLE = R_MESS + R_VORRAT
VERSUCHE = 10
TSM_LANG, TSM_ZIEL, SIGMA_N = 14, 7, 60
K_BAHN = np.arange(60, 380)             # 320 Bahnen
MIN_GRUPPE = 5
ZIEH_BOOT = 1000
ALPHA = 0.05

ART = ("swing", "rund")
SEITE = ("unten", "oben")               # unten = Unterstützung, oben = Widerstand


# ---------------------------------------------------------------------------------------------------------------- Daten
def gruppe(sym: str) -> str:
    return "kern" if sym in KERN else ("peg" if sym in PEG else "rest")


def lade() -> dict:
    """Symbol -> Liste von Abschnitten (c, h, l, tage als date) — getrennt an jeder Kalenderlücke > 1 Tag."""
    from simuliere_bremse import _reihen_roh, klassen_aus_db
    roh = _reihen_roh(DB, "krypto", klassen_aus_db(DB))
    aus = {}
    for sym, (c, h, l, _v, _a, _off, d) in roh.items():
        t = np.array([date.fromisoformat(x) for x in d])
        sprung = np.flatnonzero(np.array([(t[i] - t[i - 1]).days for i in range(1, len(t))]) != 1) + 1
        teile = np.split(np.arange(len(t)), sprung)
        aus[sym] = [(np.asarray(c[ix], float), np.asarray(h[ix], float), np.asarray(l[ix], float), t[ix]) for ix in teile if len(ix)]
    return aus


def atr14(c, h, l) -> np.ndarray:
    """Einfaches 14-T-Mittel der True Range wie ``simuliere_bremse._atr``; Index = Tag (nan vor Tag 14)."""
    a = np.full(len(c), np.nan)
    if len(c) < 15:
        return a
    tr = np.maximum(h[1:] - l[1:], np.maximum(abs(h[1:] - c[:-1]), abs(l[1:] - c[:-1])))
    for i in range(14, len(c)):              # Tag i: TR der Tage i-13..i = tr[i-14..i-1]
        a[i] = tr[i - 14:i].mean()           # dieselbe Rechenfolge wie _atr (18.11.: Summendifferenz kippte Kursraster-Grenzfälle)
    return a


def klasse_von(d: np.ndarray) -> np.ndarray:
    return np.searchsorted(np.array(KLASSEN), d, side="right") - 1


def raster(kurs: float) -> float:
    return 5.0 * 10.0 ** (math.floor(math.log10(kurs)) - 1)


# ---------------------------------------------------------------------------------------------------------------- M-A
def marken_tag(sp, c, h, l, j, a):
    """Echte Marken am Ende von Tag j (für Ereignistag j+1). Produktionsform: nächste je Seite jenseits der Totzone, ohne Filter.
    -> (unten, oben, beruehr_unten, beruehr_oben, alle signierten Abstände in ATR)"""
    from messe_marken import _niveaus_schnell
    n = _niveaus_schnell(sp, c, h, l, j, a)
    k = c[j]
    un = max(n["unten"], key=lambda m: m["preis"]) if n["unten"] else None
    ob = min(n["oben"], key=lambda m: m["preis"]) if n["oben"] else None
    alle = np.array([(m["preis"] - k) / a for m in n["unten"] + n["oben"]], float)
    return (un["preis"] if un else None, ob["preis"] if ob else None,
            un["beruehrungen"] if un else 0, ob["beruehrungen"] if ob else 0, alle)


def rund_tag(kurs, a):
    g = raster(kurs)
    un = math.floor((kurs - TOTZONE * a) / g) * g
    ob = math.ceil((kurs + TOTZONE * a) / g) * g
    return (un if un > 0 else None), ob, g


def ausgang(cw: np.ndarray, L: np.ndarray, a: float, unten: bool):
    """cw = Schlüsse der Tage i..i+H-1. -> (u, bruch, Tag-Versatz des Ausgangs) je Level."""
    if unten:
        hu, hb = cw[None, :] >= (L + X_ATR * a)[:, None], cw[None, :] <= (L - X_ATR * a)[:, None]
    else:
        hu, hb = cw[None, :] <= (L - X_ATR * a)[:, None], cw[None, :] >= (L + X_ATR * a)[:, None]
    fu = np.where(hu.any(1), hu.argmax(1), H)
    fb = np.where(hb.any(1), hb.argmax(1), H)
    u = fu < fb
    b = fb < fu
    ende = np.minimum(np.minimum(fu, fb), H - 1)
    return u, b, ende


def asset_ma(args):
    """Ein Asset (alle Abschnitte). args = (sym, abschnitte, saat, ab_index, nur_mess).
    Rückgabe: echte Ereignisse (Liste), Messziehungen je Tag (dicht), Vorrat je Block (dicht)."""
    sym, abschnitte, saat, ab, nur_mess = args
    from messe_marken import _SwingSpeicher
    rng = np.random.default_rng(saat)
    R = R_MESS if nur_mess else R_ALLE
    echt = []                                                     # (tag, art, seite, klasse, u, bruch, beruehr>=2, schrittklasse)
    mess = np.zeros((NTAGE, 4, 2, 2, 2), np.int32)                # tag, klasse, art, seite, (n,u)
    vorrat = None if nur_mess else np.zeros((R_VORRAT, NBLOCK_A, 4, 2, 2, 2), np.int32)
    for c, h, l, t in abschnitte:
        n = len(c)
        if n < 30:
            continue
        a = atr14(c, h, l)
        ti = np.array([(x - TAG0).days for x in t])
        sp = _SwingSpeicher(h, l)
        # --- Durchgang 1: Marken je Tag (für Tag i aus Tag i-1)
        tage = [i for i in range(15, n - H + 1) if ti[i] >= ab and np.isfinite(a[i - 1]) and a[i - 1] > 0 and c[i - 1] > 0]
        if not tage:
            continue
        info = {}
        pool = {}                                                 # (art, seite, jahr) -> Abstände
        for i in tage:
            k, A = c[i - 1], a[i - 1]
            su, so, bu, bo, alle = marken_tag(sp, c, h, l, i - 1, A)
            ru, ro, g = rund_tag(k, A)
            info[i] = (k, A, (su, so), (ru, ro), (bu, bo), alle, g)
            j = t[i].year
            for art_i, (lu, lo) in enumerate(((su, so), (ru, ro))):
                if lu is not None:
                    pool.setdefault((art_i, 0, j), []).append((k - lu) / A)
                if lo is not None:
                    pool.setdefault((art_i, 1, j), []).append((lo - k) / A)
        pool = {q: np.array(v) for q, v in pool.items()}
        # --- Durchgang 2: Ereignisse, echt (Ziehung -1) und künstlich (0..R-1)
        sperre = np.full((2, 2, R + 1), -1)                       # art, seite, ziehung(0 = echt)
        for i in tage:
            k, A, lsw, lrd, ber, alle, g = info[i]
            cw = c[i:i + H]
            for art_i in range(2):
                for s_i in range(2):
                    Lr = (lsw, lrd)[art_i][s_i]
                    if Lr is None:
                        continue
                    q = pool.get((art_i, s_i, t[i].year))
                    if q is None or not len(q):
                        continue
                    d = rng.choice(q, size=R)
                    ok = np.zeros(R, bool)
                    for _v in range(VERSUCHE):
                        x = -d if s_i == 0 else d                 # signierter Abstand in ATR
                        if art_i == 0:
                            frei = np.ones(R, bool) if not len(alle) else (np.abs(x[:, None] - alle[None, :]).min(1) >= CLUSTER)
                        else:
                            Lx = k + x * A
                            frei = np.abs(Lx - np.round(Lx / g) * g) >= CLUSTER * A
                        ok |= frei
                        neu = ~ok
                        if not neu.any():
                            break
                        d = np.where(neu, rng.choice(q, size=R), d)
                    Lk = k + (-d if s_i == 0 else d) * A
                    L = np.concatenate([[Lr], Lk])
                    gueltig = np.concatenate([[True], ok])
                    if s_i == 0:
                        beruehrt = l[i] <= L
                        dist = (k - L) / A
                    else:
                        beruehrt = h[i] >= L
                        dist = (L - k) / A
                    frei = sperre[art_i, s_i] < i
                    ev = gueltig & beruehrt & frei & (L > 0)
                    if not ev.any():
                        continue
                    w = np.flatnonzero(ev)
                    u, b, ende = ausgang(cw, L[w], A, s_i == 0)
                    sperre[art_i, s_i, w] = i + ende
                    kl = klasse_von(dist[w])
                    for z, kk, uu, bb in zip(w, kl, u, b):
                        if kk < 0:
                            continue
                        if z == 0:
                            sk = -1 if art_i == 0 else (0 if g / k < 0.10 else (1 if g / k < 0.25 else 2))
                            echt.append((ti[i], art_i, s_i, kk, int(uu), int(bb), int(ber[s_i] >= 2), sk))
                        elif z - 1 < R_MESS:
                            mess[ti[i], kk, art_i, s_i, 0] += 1
                            mess[ti[i], kk, art_i, s_i, 1] += int(uu)
                        elif ti[i] >= U0:
                            vorrat[z - 1 - R_MESS, (ti[i] - U0) // BLOCK_A, kk, art_i, s_i, 0] += 1
                            vorrat[z - 1 - R_MESS, (ti[i] - U0) // BLOCK_A, kk, art_i, s_i, 1] += int(uu)
    return sym, np.array(echt, np.int32).reshape(-1, 8), mess, vorrat


# ---------------------------------------------------------------------------------------------------------------- M-C
def mc_zeilen(daten: dict) -> dict:
    """Zeilen ab 2023 je Abschnitt: tag, s (+1/-1), r7 (ln), sigma. Nur aus Daten bis i (Signal, sigma) bzw. i+7 (Ziel)."""
    Z = {k: [] for k in ("sym", "gr", "abs", "tag", "s", "r7", "sig")}
    nr = 0
    for sym, abschnitte in daten.items():
        for c, _h, _l, t in abschnitte:
            n = len(c)
            if n < SIGMA_N + TSM_LANG + TSM_ZIEL + 2:
                continue
            lc = np.log(c)
            r1 = np.diff(lc)
            ti = np.array([(x - TAG0).days for x in t])
            zeilen = []
            for i in range(max(SIGMA_N, TSM_LANG), n - TSM_ZIEL):
                if ti[i] < U0:
                    continue
                m = lc[i] - lc[i - TSM_LANG]
                if m == 0:
                    continue
                sig = r1[i - SIGMA_N:i].std(ddof=1)               # Erträge der Tage i-59..i
                if not sig > 0:
                    continue
                zeilen.append((ti[i], 1 if m > 0 else -1, lc[i + TSM_ZIEL] - lc[i], sig))
            if len(zeilen) < 2:
                continue
            for tg, s, r7, sg in zeilen:
                Z["sym"].append(sym); Z["gr"].append(gruppe(sym)); Z["abs"].append(nr)
                Z["tag"].append(tg); Z["s"].append(s); Z["r7"].append(r7); Z["sig"].append(sg)
            nr += 1
    out = {k: np.array(v) for k, v in Z.items()}
    return out


def mc_vorbereiten(Z: dict, maske: np.ndarray) -> dict:
    """Zielgröße gegen die Drift (Tagesmittel über die Menge), Abschnitts-Indizes für die Kreisbahn."""
    tag, s, r7, sig, ab = Z["tag"][maske], Z["s"][maske], Z["r7"][maske], Z["sig"][maske], Z["abs"][maske]
    zr = r7 / sig
    td = tag - U0
    T = td.max() + 1
    cnt = np.bincount(td, minlength=T)
    z = zr - (np.bincount(td, zr, T) / np.maximum(cnt, 1))[td]
    pp = 100 * (np.exp(r7) - 1)
    ppd = pp - (np.bincount(td, pp, T) / np.maximum(cnt, 1))[td]
    o = np.lexsort((tag, ab))                                     # je Abschnitt zeitlich
    ab_o = ab[o]
    start = np.r_[0, np.flatnonzero(np.diff(ab_o)) + 1]
    laenge = np.diff(np.r_[start, len(ab_o)])
    sid = np.repeat(np.arange(len(start)), laenge)
    pos = np.arange(len(ab_o)) - start[sid]
    return dict(td=td[o], s=s[o], z=z[o], zr=zr[o], pp=pp[o], ppd=ppd[o], T=T, start=start[sid], laenge=laenge[sid], pos=pos,
                sym=Z["sym"][maske][o])


def mc_quelle(V: dict, k: int) -> np.ndarray:
    return V["start"] + (V["pos"] + k) % V["laenge"]


def mc_stat(V: dict, s: np.ndarray, z: np.ndarray | None = None, je_tag: bool = False):
    """S = Mittel über die Tage von Mittel(z|+) − Mittel(z|−), nur Tage mit >= 5 je Gruppe."""
    z = V["z"] if z is None else z
    td, T = V["td"], V["T"]
    p = s > 0
    np_ = np.bincount(td[p], minlength=T); nm = np.bincount(td[~p], minlength=T)
    sp_ = np.bincount(td[p], z[p], T); sm = np.bincount(td[~p], z[~p], T)
    ok = (np_ >= MIN_GRUPPE) & (nm >= MIN_GRUPPE)
    D = np.where(ok, sp_ / np.maximum(np_, 1) - sm / np.maximum(nm, 1), np.nan)
    S = float(np.nanmean(D)) if ok.any() else np.nan
    return (S, D) if je_tag else S


def mc_bahn(V: dict, s: np.ndarray, ks, z=None) -> np.ndarray:
    return np.array([mc_stat(V, s[mc_quelle(V, int(k))], z) for k in ks])


# ---------------------------------------------------------------------------------------------------------------- Statistik M-A
def bloecke_aus_tagen(arr_tag: np.ndarray, block: int = BLOCK_A) -> np.ndarray:
    """(NTAGE, ...) -> (Blöcke, ...) ab dem Urteilstag (block = 30, beim doppelten Block 60)."""
    x = arr_tag[U0:]
    nb = (len(x) + block - 1) // block
    pad = nb * block - len(x)
    if pad:
        x = np.concatenate([x, np.zeros((pad,) + x.shape[1:], x.dtype)])
    return x.reshape((nb, block) + x.shape[1:]).sum(1)


def delta_klassen(En, Eu, Kn, Ku):
    """Δ = Σ_c w_c (Quote echt_c − Quote künstlich_c), w aus den echten Ereignissen; Klassen ohne künstliche fallen heraus."""
    with np.errstate(divide="ignore", invalid="ignore"):
        qe = Eu / En
        qk = Ku / Kn
        ok = (En > 0) & (Kn > 0)
        w = np.where(ok, En, 0)
        return np.sum(np.where(ok, w * (qe - qk), 0), -1) / np.sum(w, -1)


def boot_ma(Ebn, Ebu, Kbn, Kbu, rng, n=ZIEH_BOOT):
    """Block-Bootstrap (gepaart): Arrays (Blöcke, Klassen). -> Δ*-Verteilung."""
    B = Ebn.shape[0]
    idx = rng.integers(0, B, size=(n, B))
    return delta_klassen(Ebn[idx].sum(1), Ebu[idx].sum(1), Kbn[idx].sum(1), Kbu[idx].sum(1))


def p_werte(dstar):
    m = len(dstar)
    return (1 + np.sum(dstar <= 0)) / (1 + m), (1 + np.sum(dstar >= 0)) / (1 + m)


# ---------------------------------------------------------------------------------------------------------------- Bau
def bau():
    t0 = time.time()
    os.makedirs(ABLAGE, exist_ok=True)
    daten = lade()
    print("geladen: %d Reihen, %d Abschnitte, %.0f s" % (len(daten), sum(len(v) for v in daten.values()), time.time() - t0), flush=True)
    from multiprocessing import Pool
    auftraege = [(s, daten[s], SAAT + zlib.crc32(s.encode()), 0, False) for s in sorted(daten)]
    erg = {}
    with Pool(max(1, os.cpu_count() - 2)) as P:
        for nr, (sym, echt, mess, vorrat) in enumerate(P.imap_unordered(asset_ma, auftraege), 1):
            erg[sym] = (echt, mess, vorrat)
            if nr % 50 == 0:
                print("  M-A %d/%d  %.1f min" % (nr, len(auftraege), (time.time() - t0) / 60), flush=True)
    Z = mc_zeilen(daten)
    with open(BAU, "wb") as f:
        pickle.dump(dict(ma=erg, mc=Z, gruppen={s: gruppe(s) for s in daten},
                         abschnitte={s: [(len(a[0]), str(a[3][0]), str(a[3][-1])) for a in daten[s]] for s in daten}), f)
    print("Bau fertig: %.1f min -> %s" % ((time.time() - t0) / 60, BAU), flush=True)


def lade_bau():
    with open(BAU, "rb") as f:
        return pickle.load(f)


def summen(B, gruppen=("kern", "rest")):
    """Echte Ereignisse (Liste), Messziehungen je Tag, Vorrat je Block — über die Assets der Gruppen summiert."""
    syms = [s for s, g in B["gruppen"].items() if g in gruppen and s in B["ma"]]
    echt = np.concatenate([B["ma"][s][0] for s in syms]) if syms else np.zeros((0, 8), np.int32)
    mess = sum(B["ma"][s][1].astype(np.int64) for s in syms)
    vorrat = sum(B["ma"][s][2].astype(np.int64) for s in syms if B["ma"][s][2] is not None)
    return echt, mess, vorrat, syms


def echt_je_tag(echt, art=None, seite=None):
    """-> (NTAGE, 4 Klassen, 2: n,u)"""
    e = echt
    if art is not None:
        e = e[e[:, 1] == art]
    if seite is not None:
        e = e[e[:, 2] == seite]
    out = np.zeros((NTAGE, 4, 2), np.int64)
    np.add.at(out, (e[:, 0], e[:, 3], 0), 1)
    np.add.at(out, (e[:, 0], e[:, 3], 1), e[:, 4])
    return out


# ---------------------------------------------------------------------------------------------------------------- Ausgabe
class Aus:
    def __init__(self, pfad):
        self.pfad, self.z = pfad, []

    def __call__(self, *a):
        s = " ".join(str(x) for x in a)
        try:
            print(s, flush=True)
        except UnicodeEncodeError:                                  # Konsole cp1252 (18.11.: Absturz nach 63 min Synthetik)
            print(s.encode("ascii", "replace").decode(), flush=True)
        self.z.append(s)

    def schreibe(self):
        with open(self.pfad, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(self.z) + "\n")


# ---------------------------------------------------------------------------------------------------------------- Prüfung (zweiter Weg)
def zweiter_weg_asset(sym, abschnitte, ab_tag):
    """Unabhängige Schleifenrechnung der ECHTEN Ereignisse: Marken über ``LB.niveaus_werte`` auf GEKÜRZTEN Reihen (c[:i]),
    ATR über ``simuliere_bremse._atr`` auf gekürzten Reihen, Ausgang und Sperre als einfache Schleife."""
    from agent import lagebeschreibung as LB
    from simuliere_bremse import _atr
    aus = []
    for c, h, l, t in abschnitte:
        n = len(c)
        sperre = {}
        for i in range(15, n - H + 1):
            tg = (t[i] - TAG0).days
            if tg < ab_tag:
                continue
            A = float(_atr(h[:i], l[:i], c[:i])[-1])          # Tage bis i-1
            k = float(c[i - 1])
            if not (A > 0 and k > 0):
                continue
            nv = LB.niveaus_werte(c[:i], h[:i], l[:i], i - 1, A, 1.0, 1.0)
            su = nv["unterstuetzung"]
            so = nv["widerstand"]
            g = 5.0 * 10.0 ** (math.floor(math.log10(k)) - 1)
            ru = math.floor((k - 0.5 * A) / g) * g
            ro = math.ceil((k + 0.5 * A) / g) * g
            marken = {(0, 0): (su["preis_eur"], su["beruehrungen"]) if su else None,
                      (0, 1): (so["preis_eur"], so["beruehrungen"]) if so else None,
                      (1, 0): (ru, 0) if ru > 0 else None, (1, 1): (ro, 0)}
            for (art, seite), m in marken.items():
                if m is None or sperre.get((art, seite), -1) >= i:
                    continue
                L, ber = m
                if (seite == 0 and l[i] > L) or (seite == 1 and h[i] < L):
                    continue
                erg, ende = 0, H - 1
                for j in range(H):
                    cj = c[i + j]
                    um = cj >= L + A if seite == 0 else cj <= L - A
                    br = cj <= L - A if seite == 0 else cj >= L + A
                    if um or br:
                        erg, ende = (1 if um else 2), j
                        break
                sperre[(art, seite)] = i + ende
                d = (k - L) / A if seite == 0 else (L - k) / A
                kl = sum(1 for x in KLASSEN if d >= x) - 1
                if kl < 0:
                    continue
                aus.append((tg, art, seite, kl, int(erg == 1), int(erg == 2), int(ber >= 2) if art == 0 else 0))
    return aus


def pruefe():
    P = Aus(TXT_PRUEF)
    P("Charttechnik Tor 1 — Vorgriffsprobe und zweiter Weg (%s)" % time.strftime("%Y-%m-%d %H:%M"))
    B = lade_bau()
    daten = lade()
    rng = np.random.default_rng(SAAT + 7)
    kand = sorted(s for s in daten if s in B["ma"])
    wahl = list(rng.choice(kand, 30, replace=False))
    P("30 Assets:", " ".join(wahl))
    start = (date(2022, 11, 1) - TAG0).days
    vergleich = (date(2023, 3, 1) - TAG0).days
    abw = 0
    n_alle = 0
    for sym in wahl:
        w = sorted(x for x in zweiter_weg_asset(sym, daten[sym], start) if x[0] >= vergleich)
        e = B["ma"][sym][0]
        b = sorted(tuple(int(v) for v in r[:7]) for r in e if r[0] >= vergleich)
        b = [x if x[1] == 0 else x[:6] + (0,) for x in b]
        n_alle += len(b)
        if w != b:
            abw += 1
            sw, sb = set(w), set(b)
            P("  ABWEICHUNG %s: zweiter Weg %d, Bau %d, nur zweiter Weg %d, nur Bau %d" % (sym, len(w), len(b), len(sw - sb), len(sb - sw)))
    P("M-A echte Ereignisse ab 2023-03 (Schleife ab 2022-11 auf gekürzten Reihen): %d verglichen, Assets mit Abweichung: %d von 30 -> %s"
      % (n_alle, abw, "GLEICH" if abw == 0 else "UNGLEICH"))
    Z = B["mc"]
    ix = rng.choice(len(Z["tag"]), 20, replace=False)
    mc_abw = 0
    for q in ix:
        sym, tg = Z["sym"][q], Z["tag"][q]
        for c, _h, _l, t in daten[sym]:
            ti = np.array([(x - TAG0).days for x in t])
            hit = np.flatnonzero(ti == tg)
            if not len(hit):
                continue
            i = int(hit[0])
            ck = c[:i + 1]                                          # nur bis i
            s = 1 if math.log(ck[-1] / ck[-1 - TSM_LANG]) > 0 else -1
            r = np.diff(np.log(ck))[-SIGMA_N:]
            sig = float(np.std(r, ddof=1))
            r7 = math.log(c[i + TSM_ZIEL] / c[i])
            if s != Z["s"][q] or abs(sig - Z["sig"][q]) > 1e-12 or abs(r7 - Z["r7"][q]) > 1e-12:
                mc_abw += 1
    P("M-C 20 Zeilen (Signal, sigma aus c[:i+1]; Ziel i+7): Abweichungen %d -> %s" % (mc_abw, "GLEICH" if mc_abw == 0 else "UNGLEICH"))
    import pandas as pd
    V = mc_vorbereiten(Z, np.isin(Z["gr"], ["kern", "rest"]))
    s100 = V["s"][mc_quelle(V, 100)]
    _S1, D1 = mc_stat(V, s100, je_tag=True)
    df = pd.DataFrame({"t": V["td"], "s": s100, "z": V["z"]})
    g = df.groupby(["t", "s"]).z.agg(["mean", "count"]).unstack()
    ok = (g["count"][1] >= 5) & (g["count"][-1] >= 5)
    D2 = (g["mean"][1] - g["mean"][-1])[ok]
    P("M-C Tageswerte zweiter Weg (pandas, VERSCHOBENES Signal k = 100, kein Urteil): größte Abweichung %.1e über %d Tage"
      % (float(np.max(np.abs(D1[D2.index.to_numpy()] - D2.to_numpy()))), len(D2)))
    P.schreibe()


# ---------------------------------------------------------------------------------------------------------------- Selbsttest
def selbsttest(nur_ma=False):
    S = Aus(TXT_SELBST)
    S("Charttechnik Tor 1 — SELBSTTEST vor dem ersten Blick (%s)" % time.strftime("%Y-%m-%d %H:%M"))
    S("Es wird KEINE Zahl echt gegen künstlich und KEIN unverschobenes M-C-Signal gerechnet.")
    B = lade_bau()
    rng = np.random.default_rng(SAAT + 11)
    _e, _m, vorrat, syms = summen(B)
    S("Hauptmenge: %d Assets (ohne %d Peg-Werte); Vorrat %d Ziehungen x %d Blöcke" % (len(syms), len(PEG), vorrat.shape[0], vorrat.shape[1]))
    bestanden = True
    aufloesung = {}
    for art in (0, 1):
        V = vorrat[:, :, :, art, :, :].sum(3)                       # ziehung, block, klasse, (n,u)
        S("")
        S("M-A%d %s — Generator-Nullwelten (1.000) und Pflanzung (200 je Stufe)" % (art + 1, ART[art]))
        S("  Ereignisse je Ziehung im Urteilszeitraum: Mittel %.0f, Blöcke mit Ereignis %d von %d"
          % (V[:, :, :, 0].sum((1, 2)).mean(), int((V[:, :, :, 0].sum((0, 2)) > 0).sum()), V.shape[1]))
        pu, pd_ = [], []
        for _w in range(1000):
            e = rng.integers(R_VORRAT)
            andere = rng.choice(np.delete(np.arange(R_VORRAT), e), R_MESS, replace=False)
            K = V[andere].sum(0)
            d = boot_ma(V[e, :, :, 0], V[e, :, :, 1], K[:, :, 0], K[:, :, 1], rng)
            a, b = p_werte(d)
            pu.append(a)
            pd_.append(b)
        pu, pd_ = np.array(pu), np.array(pd_)
        if art == 0:
            fo, fu = np.mean(pu <= ALPHA), np.mean(pd_ <= ALPHA)
            S("  Fehlalarm einseitig oben %.1f %% · unten %.1f %% (Soll <= 5 %%, Toleranz 6,5 %%)" % (100 * fo, 100 * fu))
            ok = fo <= 0.065 and fu <= 0.065
        else:
            p2 = np.minimum(1, 2 * np.minimum(pu, pd_))
            f2 = np.mean(p2 <= ALPHA)
            S("  Fehlalarm zweiseitig %.1f %% (je Ende oben %.1f / unten %.1f %%) (Soll <= 5 %%, Toleranz 6,5 %%)"
              % (100 * f2, 100 * np.mean(pu <= ALPHA / 2), 100 * np.mean(pd_ <= ALPHA / 2)))
            ok = f2 <= 0.065
        bestanden &= bool(ok)
        S("  -> %s" % ("BESTANDEN" if ok else "NICHT BESTANDEN"))
        grund = V[:, :, :, 1].sum() / max(1, V[:, :, :, 0].sum())
        for q in (0.01, 0.02, 0.04, 0.08):
            treffer = 0
            for _w in range(200):
                e = rng.integers(R_VORRAT)
                andere = rng.choice(np.delete(np.arange(R_VORRAT), e), R_MESS, replace=False)
                K = V[andere].sum(0)
                En = V[e, :, :, 0]
                Eu = V[e, :, :, 1] + rng.binomial(V[e, :, :, 0] - V[e, :, :, 1], q)
                a, b = p_werte(boot_ma(En, Eu, K[:, :, 0], K[:, :, 1], rng))
                p = a if art == 0 else min(1, 2 * min(a, b))
                treffer += p <= ALPHA / 3
            S("  gepflanzt q = %.0f Pp (wirksam %.2f Pp, Grundquote %.1f %%): Fundquote beim Holm-Niveau 0,05/3 %d %%"
              % (100 * q, 100 * q * (1 - grund), 100 * grund, treffer // 2))
            if treffer >= 160 and art not in aufloesung:
                aufloesung[art] = 100 * q * (1 - grund)
        S("  Auflösung (Fundquote >= 80 %%): %s" % (("%.2f Pp" % aufloesung[art]) if art in aufloesung else "über 8 Pp"))

    if nur_ma:                                                    # E-180: M-C-Selbsttest über synthetische Welten (mc_synthetisch)
        S("")
        S("M-C: Selbsttest über synthetische Welten (E-180), hier nicht gerechnet")
        S("ERGEBNIS SELBSTTEST M-A (Generator, Pflanzung; Nullpunkt-Versatz über synthetische Welten): %s" % ("BESTANDEN" if bestanden else "NICHT BESTANDEN"))
        S.schreibe()
        with open(os.path.join(ABLAGE, "aufloesung.pkl"), "wb") as f:
            pickle.dump(dict(aufloesung=aufloesung, bestanden=bool(bestanden), kmin=None), f)
        return
    S("")
    S("M-C Trendfolge — Nullwelten (1.000), Asset-Vorurteil (200), Pflanzung (100 je Stufe)")
    Z = B["mc"]
    V = mc_vorbereiten(Z, np.isin(Z["gr"], ["kern", "rest"]))
    S("  %d Asset-Tage, %d Abschnitte, %d Tage; Abschnitte < 400 Zeilen: %d (Anteil Asset-Tage %.1f %%)"
      % (len(V["s"]), len(np.unique(V["start"])), len(np.unique(V["td"])), len(np.unique(V["start"][V["laenge"] < 400])),
         100 * np.mean(V["laenge"] < 400)))
    q60 = V["pos"] + 60 < V["laenge"]
    ak = float(np.corrcoef(V["s"][q60], V["s"][np.flatnonzero(q60) + 60])[0, 1])
    S("  Autokorrelation des Signals bei Abstand 60: %+.3f (Grenze 0,15) -> %s" % (ak, "ok" if abs(ak) <= 0.15 else "UNTERGRENZE VERDOPPELN"))
    kmin = 60 if abs(ak) <= 0.15 else 120
    offs = np.arange(kmin, 2 * 379 + 1)
    Soff = {int(o): mc_stat(V, V["s"][mc_quelle(V, int(o))]) for o in offs}
    p = []
    for _w in range(1000):
        k0 = int(rng.integers(kmin, 380))
        bahn = np.array([Soff[k0 + int(k)] for k in K_BAHN if k0 + int(k) in Soff])
        p.append((1 + np.sum(bahn >= Soff[k0])) / (1 + len(bahn)))
    p = np.array(p)
    f = np.mean(p <= ALPHA)
    S("  Fehlalarm (einseitig oben) %.1f %% · beim Holm-Niveau 0,05/3 %.1f %% (Soll <= 5 %%, Toleranz 6,5 %%) -> %s"
      % (100 * f, 100 * np.mean(p <= ALPHA / 3), "BESTANDEN" if f <= 0.065 else "NICHT BESTANDEN"))
    bestanden &= bool(f <= 0.065)
    syms_mc = np.unique(V["sym"])
    pv = []
    for _w in range(200):
        fest = rng.choice(syms_mc, max(1, int(0.2 * len(syms_mc))), replace=False)
        m = np.isin(V["sym"], fest)
        k0 = int(rng.integers(kmin, 380))
        s2 = np.where(m, 1, V["s"][mc_quelle(V, k0)])
        z2 = V["z"] + 0.05 * m
        bahn = mc_bahn(V, s2, K_BAHN, z2)
        pv.append((1 + np.sum(bahn >= mc_stat(V, s2, z2))) / (1 + len(bahn)))
    fv = np.mean(np.array(pv) <= ALPHA)
    S("  Asset-Vorurteil (20 %% immer +, Asset-Mittel +0,05 sigma): Fehlalarm %.1f %% -> %s" % (100 * fv, "BESTANDEN" if fv <= 0.065 else "NICHT BESTANDEN"))
    bestanden &= bool(fv <= 0.065)
    for st_ in (0.01, 0.02, 0.05, 0.10, 0.20):
        tr = 0
        for _w in range(100):
            k0 = int(rng.integers(kmin, 380))
            s2 = V["s"][mc_quelle(V, k0)]
            z2 = V["z"] + st_ * (s2 > 0)
            bahn = mc_bahn(V, s2, K_BAHN, z2)
            tr += (1 + np.sum(bahn >= mc_stat(V, s2, z2))) / (1 + len(bahn)) <= ALPHA / 3
        S("  gepflanzt %.2f sigma an den +-Tagen: Fundquote beim Holm-Niveau %d %%" % (st_, tr))
        if tr >= 80 and "mc" not in aufloesung:
            aufloesung["mc"] = st_
    S("  Auflösung: %s" % (("%.2f sigma" % aufloesung["mc"]) if "mc" in aufloesung else "über 0,20 sigma"))
    S("")
    S("ERGEBNIS SELBSTTEST (ohne synthetische Welten): %s" % ("BESTANDEN" if bestanden else "NICHT BESTANDEN"))
    S.schreibe()
    with open(os.path.join(ABLAGE, "aufloesung.pkl"), "wb") as f:
        pickle.dump(dict(aufloesung=aufloesung, bestanden=bool(bestanden), kmin=kmin), f)


# ---------------------------------------------------------------------------------------------------------------- synthetische Welten
def synth_abschnitte(abschnitte, rng):
    rel = [np.stack([h[1:] / c[:-1], l[1:] / c[:-1], c[1:] / c[:-1]], 1) for c, h, l, _t in abschnitte if len(c) > 1]
    rel = np.concatenate(rel)
    M = len(rel)
    aus = []
    for c, h, l, t in abschnitte:
        n = len(c)
        ix = np.empty(max(0, n - 1), int)
        j = int(rng.integers(M))
        neu = rng.random(max(0, n - 1)) < 1 / 20
        sprung = rng.integers(M, size=max(0, n - 1))
        for q in range(n - 1):
            if q and neu[q]:
                j = int(sprung[q])
            ix[q] = j
            j = (j + 1) % M
        r = rel[ix]
        cc = np.empty(n)
        cc[0] = c[0]
        cc[1:] = c[0] * np.cumprod(r[:, 2])
        hh = np.empty(n)
        ll = np.empty(n)
        hh[0], ll[0] = h[0], l[0]
        hh[1:] = cc[:-1] * r[:, 0]
        ll[1:] = cc[:-1] * r[:, 1]
        aus.append((cc, hh, ll, t))
    return aus


def synth_spiegel(abschnitte, eps):
    """Zweiter Generator (E-180): Tagesrichtung um die Asset-Drift gespiegelt, je Tag für alle Assets gemeinsam (eps[tag] = ±1).
    Beträge, Spannen und Volatilitätsfolge echt; jede Abhängigkeit der Richtung von der Vergangenheit zerstört."""
    teile = [(np.log(c[1:] / c[:-1]), np.log(h[1:] / c[:-1]), np.log(l[1:] / c[:-1])) for c, h, l, _t in abschnitte if len(c) > 1]
    mu = float(np.concatenate([x[0] for x in teile]).mean())
    aus = []
    for c, h, l, t in abschnitte:
        n = len(c)
        if n < 2:
            aus.append((c, h, l, t))
            continue
        lc, lh, ll = np.log(c[1:] / c[:-1]), np.log(h[1:] / c[:-1]), np.log(l[1:] / c[:-1])
        e = eps[np.array([(x - TAG0).days for x in t[1:]])] < 0
        lc2 = np.where(e, 2 * mu - lc, lc)
        lh2 = np.where(e, 2 * mu - ll, lh)
        ll2 = np.where(e, 2 * mu - lh, ll)
        cc = np.empty(n); hh = np.empty(n); lo = np.empty(n)
        cc[0], hh[0], lo[0] = c[0], h[0], l[0]
        cc[1:] = c[0] * np.exp(np.cumsum(lc2))
        hh[1:] = cc[:-1] * np.exp(lh2)
        lo[1:] = cc[:-1] * np.exp(ll2)
        aus.append((cc, hh, lo, t))
    return aus


def synth_auftrag(args):
    welt, sym, abschnitte, gen = args
    rng = np.random.default_rng(SAAT + 100000 * welt + zlib.crc32(sym.encode()) % 99991)
    if gen == "spiegel":
        eps = np.random.default_rng(SAAT + 300000 + welt).choice((-1.0, 1.0), NTAGE)
        syn = synth_spiegel(abschnitte, eps)
    else:
        syn = synth_abschnitte(abschnitte, rng)
    _s, echt, mess, _v = asset_ma((sym, syn, int(rng.integers(2**31)), U0, True))
    return welt, echt, mess


def synthetisch(welten=200, je=60, gen="block"):
    S = Aus(TXT_SYN if gen == "block" else TXT_SYN.replace(".txt", "_spiegel.txt"))
    S("Charttechnik Tor 1 — SYNTHETISCHE WELTEN M-A (%s): %d Welten zu je %d Assets, %s"
      % (time.strftime("%Y-%m-%d %H:%M"), welten, je, "stationärer Block-Bootstrap (mittl. Block 20 T)" if gen == "block"
         else "Spiegelwelten (Tagesrichtung je Tag gemeinsam zufällig um die Asset-Drift gespiegelt, E-180)"))
    t0 = time.time()
    daten = lade()
    haupt = sorted(s for s in daten if gruppe(s) != "peg" and any(a[3][-1] >= URTEIL0 for a in daten[s]))
    rng = np.random.default_rng(SAAT + 13)
    auftr = [(w, s, daten[s], gen) for w in range(welten) for s in rng.choice(haupt, je, replace=False)]
    E = {w: [] for w in range(welten)}
    Mx = {w: np.zeros((NTAGE, 4, 2, 2, 2), np.int64) for w in range(welten)}
    from multiprocessing import Pool
    with Pool(max(1, os.cpu_count() - 2)) as P:
        for nr, (w, echt, mess) in enumerate(P.imap_unordered(synth_auftrag, auftr, chunksize=4), 1):
            E[w].append(echt)
            Mx[w] += mess
            if nr % 600 == 0:
                print("  %d/%d  %.1f min" % (nr, len(auftr), (time.time() - t0) / 60), flush=True)
    with open(os.path.join(ABLAGE, "synthetisch_roh.pkl" if gen == "block" else "synthetisch_spiegel_roh.pkl"), "wb") as f:     # Zwischenstand sichern, bevor ausgewertet wird
        pickle.dump(dict(E=E, Mx=Mx), f)
    rb = np.random.default_rng(SAAT + 17)
    for art in (0, 1):
        dd, pu, pd_ = [], [], []
        for w in range(welten):
            e = np.concatenate(E[w])
            et = echt_je_tag(e[e[:, 1] == art])
            Eb = bloecke_aus_tagen(et)
            Kb = bloecke_aus_tagen(Mx[w][:, :, art, :, :].sum(2))
            dd.append(float(delta_klassen(Eb[:, :, 0].sum(0), Eb[:, :, 1].sum(0), Kb[:, :, 0].sum(0), Kb[:, :, 1].sum(0))))
            a, b = p_werte(boot_ma(Eb[:, :, 0], Eb[:, :, 1], Kb[:, :, 0], Kb[:, :, 1], rb))
            pu.append(a)
            pd_.append(b)
        dd, pu, pd_ = np.array(dd), np.array(pu), np.array(pd_)
        S("M-A%d %s: Δ über die Welten Mittel %+.2f Pp (Std. %.2f, Standardfehler %.2f) · Fehlalarm oben %.1f %% · unten %.1f %%%s"
          % (art + 1, ART[art], 100 * dd.mean(), 100 * dd.std(), 100 * dd.std() / math.sqrt(len(dd)), 100 * np.mean(pu <= ALPHA),
             100 * np.mean(pd_ <= ALPHA),
             "" if art == 0 else " · zweiseitig %.1f %%" % (100 * np.mean(np.minimum(1, 2 * np.minimum(pu, pd_)) <= ALPHA))))
    S("Laufzeit %.0f min. Soll: mittleres Δ innerhalb ± der halben Auflösung (Selbsttest) und Fehlalarm <= 6,5 %% je Seite." % ((time.time() - t0) / 60))
    S.schreibe()


# ---------------------------------------------------------------------------------------------------------------- synthetische Welten M-C (18.11.)
# Anlass: die verschobenen Signale liefern nur ~16 unabhängige Nullwelten (Autokorrelationszeit ~20 Verschiebungen),
# zu wenig, um einen Fehlalarm von 5 % gegen 6,5 % zu unterscheiden. Hier: viele unabhängige Welten OHNE Trendfolge.
# Bau je Welt: r = Tagesmittel m_t + Rest e. Vorzeichen von (m_t - Mittel m) je Tag gemeinsam, von (e - Abschnittsmittel e)
# je Asset-Tag unabhängig zufällig umgedreht. Erhalten: Volatilitätshäufung, gemeinsame Marktbewegung (Betrag),
# Drift je Asset und Markt. Zerstört: jede Abhängigkeit des Vorzeichens von der Vergangenheit -> keine Trendfolge.
_MCS = {}


def _mcs_init():
    daten = lade()
    teile = []
    for sym, abschnitte in daten.items():
        if gruppe(sym) == "peg":
            continue
        for c, _h, _l, t in abschnitte:
            if len(c) < SIGMA_N + TSM_LANG + TSM_ZIEL + 2:
                continue
            ti = np.array([(x - TAG0).days for x in t])
            teile.append((sym, c[0], np.diff(np.log(c)), ti))
    sm = np.zeros(NTAGE); sn = np.zeros(NTAGE)
    for _s, _c0, r, ti in teile:
        np.add.at(sm, ti[1:], r); np.add.at(sn, ti[1:], 1)
    m = np.where(sn > 0, sm / np.maximum(sn, 1), 0.0)
    mq = float(sm.sum() / sn.sum())
    zer = []
    for sym, c0, r, ti in teile:
        e = r - m[ti[1:]]
        zer.append((sym, c0, ti, e.mean(), e - e.mean()))
    _MCS.update(teile=zer, m=m, mq=mq)


def _mc_methoden(V, s, z, bahn_s):
    """-> (p Rang wie vorab, p Blockbootstrap gepaart 21 T, p Vorhersageintervall t) für ein Signal s und seine Bahn."""
    from scipy import stats
    S0, D0 = mc_stat(V, s, z, je_tag=True)
    DB = np.array([mc_stat(V, sb, z, je_tag=True)[1] for sb in bahn_s])
    Sb = np.nanmean(DB, 1)
    p_rang = (1 + np.sum(Sb >= S0)) / (1 + len(Sb))
    ok = np.isfinite(D0) & np.isfinite(DB).all(0)
    x = D0[ok] - DB[:, ok].mean(0)
    nb = len(x) // BLOCK_C
    xb = x[:nb * BLOCK_C].reshape(nb, BLOCK_C).mean(1)
    rng = np.random.default_rng(int(abs(S0) * 1e9) % 2**31)
    mm = xb[rng.integers(0, nb, (ZIEH_BOOT, nb))].mean(1)
    p_boot = (1 + np.sum(mm <= 0)) / (1 + ZIEH_BOOT)
    y = Sb - Sb.mean()
    rho = [np.corrcoef(y[:-l], y[l:])[0, 1] for l in range(1, 60)]
    tau = 1 + 2 * sum(r for r in rho if r > 0.05)
    neff = max(3.0, len(Sb) / tau)
    t_ = (S0 - Sb.mean()) / (Sb.std(ddof=1) * math.sqrt(1 + 1 / neff))
    p_t = float(stats.t.sf(t_, neff - 1))
    return p_rang, p_boot, p_t, S0 - Sb.mean(), neff


def mc_synth_welt(welt, markt_echt=False):
    """markt_echt (E-180, Gegenprobe): Tagesmittel unverändert echt, nur der Asset-Rest mit zufälligem Vorzeichen."""
    if isinstance(welt, tuple):
        welt, markt_echt = welt
    if not _MCS:
        _mcs_init()
    rng = np.random.default_rng(SAAT + 500000 + welt + (900000 if markt_echt else 0))
    m, mq = _MCS["m"], _MCS["mq"]
    eps = np.ones(NTAGE) if markt_echt else rng.choice((-1.0, 1.0), NTAGE)
    daten = {}
    for sym, c0, ti, emit, erest in _MCS["teile"]:
        r = mq + eps[ti[1:]] * (m[ti[1:]] - mq) + emit + rng.choice((-1.0, 1.0), len(erest)) * erest
        c = c0 * np.exp(np.concatenate([[0.0], np.cumsum(r)]))
        t = np.array([TAG0 + timedelta(days=int(x)) for x in ti])
        daten.setdefault(sym, []).append((c, c, c, t))
    Z = mc_zeilen(daten)
    V = mc_vorbereiten(Z, np.ones(len(Z["tag"]), bool))
    s = V["s"]
    bahn = [s[mc_quelle(V, int(k))] for k in K_BAHN]
    aus = {"null": _mc_methoden(V, s, V["z"], bahn)}
    for st_ in (0.02, 0.05, 0.10):
        aus["pflanz_%.2f" % st_] = _mc_methoden(V, s, V["z"] + st_ * (s > 0), bahn)
    syms = np.unique(V["sym"])
    fest = np.isin(V["sym"], rng.choice(syms, max(1, int(0.2 * len(syms))), replace=False))
    aus["vorurteil"] = _mc_methoden(V, np.where(fest, 1, s), V["z"] + 0.05 * fest, [np.where(fest, 1, b) for b in bahn])
    return welt, aus


def mc_synthetisch(welten=200, markt_echt=False):
    S = Aus(TXT_MCSYN if not markt_echt else TXT_MCSYN.replace(".txt", "_markt_echt.txt"))
    S("Charttechnik Tor 1 — SYNTHETISCHE WELTEN M-C (%s): %d Welten ohne Trendfolge (Vorzeichen zufällig, Beträge echt)%s"
      % (time.strftime("%Y-%m-%d %H:%M"), welten, " — Gegenprobe E-180: Marktverlauf echt, nur Asset-Rest zufällig" if markt_echt else ""))
    t0 = time.time()
    from multiprocessing import Pool
    erg = {}
    with Pool(max(1, os.cpu_count() - 2)) as P:
        for nr, (w, aus) in enumerate(P.imap_unordered(mc_synth_welt, [(w, markt_echt) for w in range(welten)]), 1):
            erg[w] = aus
            if nr % 10 == 0:
                print("  %d/%d  %.1f min" % (nr, welten, (time.time() - t0) / 60), flush=True)
    with open(os.path.join(ABLAGE, "mc_synthetisch_roh.pkl" if not markt_echt else "mc_synthetisch_markt_echt_roh.pkl"), "wb") as f:
        pickle.dump(erg, f)
    namen = ("Rang (vorab)", "Blockbootstrap 21 T", "Vorhersageintervall t")
    for fall in ["null", "vorurteil"] + ["pflanz_%.2f" % x for x in (0.02, 0.05, 0.10)]:
        P_ = np.array([erg[w][fall][:3] for w in sorted(erg)])
        ab = np.array([erg[w][fall][3] for w in sorted(erg)])
        teile = []
        for j, nm in enumerate(namen):
            if fall in ("null", "vorurteil"):
                teile.append("%s %.1f %% (Holm %.1f %%)" % (nm, 100 * np.mean(P_[:, j] <= ALPHA), 100 * np.mean(P_[:, j] <= ALPHA / 3)))
            else:
                teile.append("%s Fund %.0f %%" % (nm, 100 * np.mean(P_[:, j] <= ALPHA / 3)))
        S("%-12s Abstand Mittel %+.4f Std %.4f · %s" % (fall, ab.mean(), ab.std(), " · ".join(teile)))
    neff = np.array([erg[w]["null"][4] for w in sorted(erg)])
    S("effektive Bahnlänge (unabhängige Verschiebungen): Median %.0f, 10.-90. Perzentil %.0f-%.0f" % (np.median(neff), *np.quantile(neff, [.1, .9])))
    S("Soll: Fehlalarm Null und Vorurteil <= 5 %% (Toleranz 6,5 %%); 200 Welten -> Standardfehler ~1,5 Pp. Laufzeit %.0f min"
      % ((time.time() - t0) / 60))
    S.schreibe()


# ---------------------------------------------------------------------------------------------------------------- Messung (E-180)
def delta_je_tag(Et, Kt):
    """Auskunft: jeder Tag mit echtem Ereignis gleich gewichtet; je Tag Klassen wie delta_klassen. Et, Kt: (NTAGE, 4, 2)."""
    En, Eu, Kn, Ku = Et[U0:, :, 0], Et[U0:, :, 1], Kt[U0:, :, 0], Kt[U0:, :, 1]
    with np.errstate(divide="ignore", invalid="ignore"):
        ok = (En > 0) & (Kn > 0)
        w = np.where(ok, En, 0)
        num = np.sum(np.where(ok, w * (Eu / En - Ku / Kn), 0), 1)
        den = w.sum(1)
    tage = den > 0
    return float(np.mean(num[tage] / den[tage])) if tage.any() else float("nan")


def ma_werte(echt, mess, art, maske_echt=None):
    """-> (Δ gepoolt, Δ je Tag, Eb, Kb, Tagesreihe Δ_t für pruefe_block, Zahl Ereignisse, Blöcke mit Ereignis)."""
    e = echt[echt[:, 1] == art]
    if maske_echt is not None:
        e = e[maske_echt(e)]
    e = e[e[:, 0] >= U0]
    Et = echt_je_tag(e)
    Kt = mess[:, :, art, :, :].sum(2)
    Eb, Kb = bloecke_aus_tagen(Et), bloecke_aus_tagen(Kt)
    d = float(delta_klassen(Eb[:, :, 0].sum(0), Eb[:, :, 1].sum(0), Kb[:, :, 0].sum(0), Kb[:, :, 1].sum(0)))
    dt = delta_je_tag(Et, Kt)
    reihe = {}
    for t in range(U0, NTAGE):
        if Et[t, :, 0].sum() > 0:
            with np.errstate(divide="ignore", invalid="ignore"):
                x = delta_klassen(Et[t, :, 0], Et[t, :, 1], Kt[t, :, 0], Kt[t, :, 1])
            if np.isfinite(x):
                reihe[t] = float(x)
    return d, dt, Eb, Kb, reihe, len(e), int((Eb[:, :, 0].sum(1) > 0).sum())


def _maske_mess(mess, a_, b_):
    m = np.zeros_like(mess)
    m[a_:b_] = mess[a_:b_]
    return m


def versatz_ma():
    """Versatz je Generator aus den gesicherten Rohdaten der synthetischen Welten: gepoolt und je Tag."""
    aus = {}
    for gen, datei in (("block", "synthetisch_roh.pkl"), ("spiegel", "synthetisch_spiegel_roh.pkl")):
        with open(os.path.join(ABLAGE, datei), "rb") as f:
            R = pickle.load(f)
        ws = sorted(R["E"])
        for art in (0, 1):
            dd, dt = [], []
            for w in ws:
                e = np.concatenate(R["E"][w])
                d_, t_, *_r = ma_werte(e, R["Mx"][w], art)
                dd.append(d_)
                dt.append(t_)
            dd, dt = np.array(dd), np.array(dt)
            # Prüfer 18.11. MUSS 1: der Je-Tag-Schätzer (Verhältnis je Tag) hängt an der Weltgröße (60er-Welt +0,27 gegen
            # 9 × 60 +0,49 Pp), der gepoolte nicht -> Je-Tag-Versatz aus Gruppen von K_GRUPPE Welten (≈ echte Größe)
            dg = []
            for j in range(len(ws) // K_GRUPPE):
                gw = ws[K_GRUPPE * j: K_GRUPPE * (j + 1)]
                dg.append(ma_werte(np.concatenate([np.concatenate(R["E"][w]) for w in gw]), sum(R["Mx"][w] for w in gw), art)[1])
            dg = np.array(dg)
            aus[(gen, art)] = dict(v=float(dd.mean()), se=float(dd.std(ddof=1) / math.sqrt(len(dd))), sd=float(dd.std(ddof=1)),
                                   v_tag=float(np.mean(dg)), v_tag_se=float(dg.std(ddof=1) / math.sqrt(len(dg))), v_tag_gruppen=len(dg),
                                   v_tag_60=float(np.nanmean(dt)), welten=len(dd))
    return aus


def versatz_mc():
    aus = {}
    for gen, datei in (("flip", "mc_synthetisch_roh.pkl"), ("markt_echt", "mc_synthetisch_markt_echt_roh.pkl")):
        with open(os.path.join(ABLAGE, datei), "rb") as f:
            M = pickle.load(f)
        ab = np.array([M[w]["null"][3] for w in sorted(M)])
        aus[gen] = dict(v=float(ab.mean()), sd=float(ab.std(ddof=1)), se=float(ab.std(ddof=1) / math.sqrt(len(ab))), welten=len(ab),
                        werte=ab)
    with open(os.path.join(ABLAGE, "mc_gepoolt_versatz.pkl"), "rb") as f:
        G = pickle.load(f)
    for gen in aus:
        aus[gen]["v_gepoolt"] = float(np.mean(G[gen]))
    return aus


def mc_gepoolt(s, z):
    p = s > 0
    return float(z[p].mean() - z[~p].mean())


def mc_gepoolt_welt(args):
    """Versatz der gepoolten Auskunft (Asset-Tage gleich gewichtet) in synthetischen Welten, nur Nullfall."""
    welt, markt_echt = args
    if not _MCS:
        _mcs_init()
    rng = np.random.default_rng(SAAT + 600000 + welt + (900000 if markt_echt else 0))
    m, mq = _MCS["m"], _MCS["mq"]
    eps = np.ones(NTAGE) if markt_echt else rng.choice((-1.0, 1.0), NTAGE)
    daten = {}
    for sym, c0, ti, emit, erest in _MCS["teile"]:
        r = mq + eps[ti[1:]] * (m[ti[1:]] - mq) + emit + rng.choice((-1.0, 1.0), len(erest)) * erest
        c = c0 * np.exp(np.concatenate([[0.0], np.cumsum(r)]))
        t = np.array([TAG0 + timedelta(days=int(x)) for x in ti])
        daten.setdefault(sym, []).append((c, c, c, t))
    Z = mc_zeilen(daten)
    V = mc_vorbereiten(Z, np.ones(len(Z["tag"]), bool))
    s = V["s"]
    g0 = mc_gepoolt(s, V["z"])
    gb = np.mean([mc_gepoolt(s[mc_quelle(V, int(k))], V["z"]) for k in K_BAHN])
    return markt_echt, g0 - gb


def mc_gepoolt_versatz(welten=100):
    from multiprocessing import Pool
    with Pool(max(1, os.cpu_count() - 2)) as P:
        r = P.map(mc_gepoolt_welt, [(w, me) for me in (False, True) for w in range(welten)])
    G = {"flip": [x for me, x in r if not me], "markt_echt": [x for me, x in r if me]}
    with open(os.path.join(ABLAGE, "mc_gepoolt_versatz.pkl"), "wb") as f:
        pickle.dump(G, f)
    print("gepoolter Versatz: flip %+.4f (Std %.4f), markt_echt %+.4f (Std %.4f), je %d Welten"
          % (np.mean(G["flip"]), np.std(G["flip"]), np.mean(G["markt_echt"]), np.std(G["markt_echt"]), welten), flush=True)


# ---------------------------------------------------------------------------------------------------------------- M-C treuer Generator (§13, 18.11.)
# Anlass §11 M1: feste Abschnittsdrift über die ganze Reihe und Vorzeichen des Rests je Asset-Tag unabhängig -> Welten 20-mal zu
# stark gedriftet und zu ruhig. Hier: EIN Vorzeichen je Kalendertag für alle Assets, Asset-Mittel nur aus dem Urteilszeitraum.
GEN_TREU = ("G-S", "G-M")
W_TREU = 400
TXT_TREU = os.path.join(HIER, "charttechnik_tor1_mc_treu.txt")
_MCT = {}


def _mct_init():
    daten = lade()
    roh = []
    for sym, abschnitte in daten.items():
        if gruppe(sym) == "peg":
            continue
        for c, _h, _l, t in abschnitte:
            if len(c) < SIGMA_N + TSM_LANG + TSM_ZIEL + 2:
                continue
            ti = np.array([(x - TAG0).days for x in t])
            if int((ti[1:] >= U0).sum()) < TSM_ZIEL + 1:          # ohne Urteilstage: liefert keine Zeile, kein Asset-Mittel
                continue
            roh.append((sym, float(c[0]), ti, np.diff(np.log(c))))
    off = -min(0, min(int(x[2].min()) for x in roh))              # Tage vor 2019 nicht ans Arrayende (Prüfer SOLLTE §11)
    n = NTAGE + off
    sm = np.zeros(n); sn = np.zeros(n)
    for _s, _c0, ti, r in roh:
        np.add.at(sm, ti[1:] + off, r); np.add.at(sn, ti[1:] + off, 1)
    m = np.where(sn > 0, sm / np.maximum(sn, 1), 0.0)
    teile = []
    for sym, c0, ti, r in roh:
        u = ti[1:] >= U0
        mt = m[ti[1:] + off]
        e = r - mt
        teile.append(dict(sym=sym, c0=c0, ti=ti, ix=ti[1:] + off, r=r, mt=mt, e=e, mu=float(r[u].mean()), eta=float(e[u].mean())))
    _MCT.update(teile=teile, off=off, n=n)


def mc_treu_daten(welt: int, gen: str) -> dict:
    """Eine synthetische Welt ohne Trendfolge (§13). Ein Vorzeichen je Kalendertag, für alle Assets gemeinsam."""
    if not _MCT:
        _mct_init()
    eps = np.random.default_rng(SAAT + 700000 + welt + (900000 if gen == "G-M" else 0)).choice((-1.0, 1.0), _MCT["n"])
    daten = {}
    for T_ in _MCT["teile"]:
        x = eps[T_["ix"]]
        if gen == "G-S":
            r = T_["mu"] + x * (T_["r"] - T_["mu"])
        else:
            r = T_["mt"] + T_["eta"] + x * (T_["e"] - T_["eta"])
        c = T_["c0"] * np.exp(np.concatenate([[0.0], np.cumsum(r)]))
        t = np.array([TAG0 + timedelta(days=int(v)) for v in T_["ti"]])
        daten.setdefault(T_["sym"], []).append((c, c, c, t))
    return daten


def se21(D: np.ndarray) -> float:
    """21-T-Standardfehler einer Tagesreihe D (Index = Tag ab Urteilsbeginn, nan = kein Wert): Std der Blockmittel / √Blöcke."""
    ok = np.isfinite(D)
    b = np.arange(len(D)) // BLOCK_C
    n = np.bincount(b[ok], minlength=b.max() + 1)
    s = np.bincount(b[ok], D[ok], b.max() + 1)
    bm = s[n > 0] / n[n > 0]
    return float(bm.std(ddof=1) / math.sqrt(len(bm)))


def mc_treue_kenn(V: dict, s: np.ndarray, z=None) -> dict:
    """T1–T3 der Treueprobe an den verschobenen Bahnen k = 60…379 (nie k = 0). -> auch die Bahnreihen für die Messgrößen."""
    assert int(K_BAHN.min()) >= 60
    DB = np.array([mc_stat(V, s[mc_quelle(V, int(k))], z, je_tag=True)[1] for k in K_BAHN])
    Sb = np.nanmean(DB, 1)
    return dict(T1=float(Sb.mean()), T2=float(Sb.std(ddof=1)), T3=float(np.mean([se21(d) for d in DB])), DB=DB, Sb=Sb)


PFLANZ_MC = (0.02, 0.05, 0.10, 0.15, 0.20)


def mc_rest(V: dict, z=None) -> np.ndarray:
    """E-182: z_R = z minus Mittel von z über die Zeilen desselben Abschnitts (V["start"] = Abschnittskennung) in V."""
    z = V["z"] if z is None else z
    seg = V["start"]
    n = int(seg.max()) + 1
    return z - (np.bincount(seg, z, n) / np.maximum(np.bincount(seg, minlength=n), 1))[seg]


def mc_treu_welt(args):
    """-> (welt, gen, Kennzahlen) auf z_R (E-182). Nullfall: Treue T1–T3, S0, gepoolt; Pflanzung an den +-Tagen vor dem Abzug."""
    welt, gen = args
    Z = mc_zeilen(mc_treu_daten(welt, gen))
    V = mc_vorbereiten(Z, np.ones(len(Z["tag"]), bool))
    s = V["s"]
    zR = mc_rest(V)
    K = mc_treue_kenn(V, s, zR)
    aus = dict(T1=K["T1"], T2=K["T2"], T3=K["T3"], S0=mc_stat(V, s, zR), Sg=mc_gepoolt(s, zR), zeilen=len(s), tage=int(V["T"]))
    for st_ in PFLANZ_MC:
        aus["S0_%.2f" % st_] = mc_stat(V, s, mc_rest(V, V["z"] + st_ * (s > 0)))
    return welt, gen, aus


def mc_treue_echt() -> dict:
    """T1–T3 (auf z_R, E-182) der ECHTEN Daten an den verschobenen Bahnen (k >= 60). Gruppen aus gruppe() neu (Peg-Nachtrag 18.11.)."""
    B = lade_bau()
    Z = B["mc"]
    gr = np.array([gruppe(x) for x in Z["sym"]])
    V = mc_vorbereiten(Z, gr != "peg")
    K = mc_treue_kenn(V, V["s"], mc_rest(V))                     # E-182: auf z_R
    return dict(T1=K["T1"], T2=K["T2"], T3=K["T3"], zeilen=len(V["s"]), tage=int(V["T"]),
                profil=[(int(k), float(K["Sb"][k - 60])) for k in range(60, 380, 40)])


def mc_treu(welten=W_TREU, gens=GEN_TREU, ablage=None, txt=None):
    """Synthetische Welten §13 rechnen, Rohdaten sichern, Treueprobe auswerten (kein k = 0 der echten Daten)."""
    ablage = ablage or ABLAGE
    S = Aus(txt or TXT_TREU)
    S("Charttechnik Tor 1 — M-C TREUER GENERATOR, Treueprobe (§13, Zielgröße z_R ohne Asset-Mittel §14/E-182) %s: %d Welten je Generator %s"
      % (time.strftime("%Y-%m-%d %H:%M"), welten, "/".join(gens)))
    t0 = time.time()
    E = mc_treue_echt()
    S("echt (nur verschobene Bahnen k = 60…379): T1 %+.4f · T2 %.4f · T3 %.4f · %d Asset-Tage, %d Tage"
      % (E["T1"], E["T2"], E["T3"], E["zeilen"], E["tage"]))
    from multiprocessing import Pool
    erg = {g: {} for g in gens}
    with Pool(max(1, os.cpu_count() - 2)) as P:
        for nr, (w, g, a) in enumerate(P.imap_unordered(mc_treu_welt, [(w, g) for g in gens for w in range(welten)]), 1):
            erg[g][w] = a
            if nr % 20 == 0:
                print("  %d/%d  %.1f min" % (nr, welten * len(gens), (time.time() - t0) / 60), flush=True)
    with open(os.path.join(ablage, "mc_treu_roh.pkl"), "wb") as f:
        pickle.dump(dict(erg=erg, echt=E, welten=welten, gens=gens), f)
    R = treueprobe(erg, E)
    for g in gens:
        S("")
        S("Generator %s (%d Welten): Asset-Tage je Welt %d" % (g, len(erg[g]), int(np.median([a["zeilen"] for a in erg[g].values()]))))
        for t_ in ("T1", "T2", "T3"):
            r = R[g][t_]
            S("  %s echt %+.4f · Welten Median %+.4f (2,5–97,5 %%: %+.4f … %+.4f) · Verhältnis %.2f · Perzentil echt %.1f %% · Rang-p %.4f -> %s"
              % (t_, r["echt"], r["med"], r["lo"], r["hi"], r["verh"], r["perz"], r["p"], "ok" if r["ok"] else "NICHT TREU"))
        S("  -> Generator %s %s" % (g, "TREU" if R[g]["ok"] else "NICHT TREU"))
    S("")
    S("Profil echt S_k (Auskunft): " + " ".join("%d:%+.3f" % kv for kv in E["profil"]))
    ok = all(R[g]["ok"] for g in gens)
    S("ERGEBNIS TREUEPROBE (beide Generatoren, je T1–T3 Rang-p >= 0,05/3): %s" % ("BESTANDEN" if ok else "NICHT BESTANDEN"))
    S("Laufzeit %.0f min. S0 und Versatz werden hier NICHT ausgegeben (erst nach bestandener Treueprobe)." % ((time.time() - t0) / 60))
    S.schreibe()
    return R


def treueprobe(erg: dict, E: dict) -> dict:
    R = {}
    for g, W in erg.items():
        R[g] = {}
        for t_ in ("T1", "T2", "T3"):
            x = np.array([W[w][t_] for w in sorted(W)])
            jen = min(np.sum(x >= E[t_]), np.sum(x <= E[t_]))
            p = min(1.0, 2 * (1 + jen) / (1 + len(x)))
            R[g][t_] = dict(echt=E[t_], med=float(np.median(x)), lo=float(np.quantile(x, 0.025)), hi=float(np.quantile(x, 0.975)),
                            verh=float(np.median(x) / E[t_]) if E[t_] else float("nan"), perz=float(100 * np.mean(x < E[t_])),
                            p=float(p), ok=bool(p >= ALPHA / 3))
        R[g]["ok"] = all(R[g][t_]["ok"] for t_ in ("T1", "T2", "T3"))
    return R


def holm(p: dict) -> dict:
    """-> je Frage: Holm-signifikant ja/nein (schrittweise, Abbruch beim ersten Nicht)."""
    ordnung = sorted(p, key=lambda q: p[q])
    aus, weiter = {}, True
    for j, q in enumerate(ordnung):
        ok = weiter and p[q] <= ALPHA / (len(p) - j)
        aus[q] = ok
        weiter = ok
    return aus


def lesart(P, Pg, ROH, AUF):
    """Vorabfestlegung §5 mit E-180. P: p in Hypothesenrichtung, Pg: p Gegenrichtung (M-A2 zweiseitig -> keine)."""
    H_ = holm(P)
    Hg = {q: holm({**P, q: Pg[q]})[q] for q in Pg}                 # Prüfer M2: „verkehrt“ in der Familie der DREI (m = 3)
    erg = {}
    for q in sorted(P):
        r = ROH[q]
        bed = (r["band_ok"], r["zweit_ok"], r["vz_ok"], r["peg_ok"])
        if r["kein"]:
            u = "KEIN BEFUND (Mindestmaß oder Block zu kurz)"
        elif H_[q] and all(bed):
            u = "TRÄGT"
        elif H_[q]:
            u = ("NICHT TRÄGT — Holm-signifikant, aber Bedingung verfehlt (Band %s, zweiter Weg %s, je Tag/gepoolt %s, mit Peg %s)"
                 % bed)
        elif q != "M-A2" and Hg[q]:
            u = "VERKEHRT (Gegenrichtung Holm-signifikant) -> Ursachenanalyse wie Fall 4"
        elif P[q] < ALPHA:
            u = "ROH AUFFÄLLIG (p < 0,05 ohne Korrektur, nur Auskunft, kein Tor 2)"
        else:
            a_ = AUF.get(q)
            u = "TRÄGT NICHT" + ((" — ausgeschlossen ab %s" % a_) if a_ else "")
        erg[q] = u
    return erg, H_


def _messung_alt_entwurf():
    """ENTWURF vor dem Prüfer (18.11.), nur noch als Vorlage für den M-C-Teil — wird nicht aufgerufen (M-C-Welten nicht treu, M1)."""
    raise SystemExit("alter Entwurf — nicht ausführen")
    marke = os.path.join(ABLAGE, "MESSUNG_GELAUFEN.txt")
    if os.path.exists(marke):
        raise SystemExit("Messung ist schon gelaufen (%s) — genau einmal, kein zweiter Lauf." % marke)
    with open(os.path.join(ABLAGE, "aufloesung.pkl"), "rb") as f:
        AUF0 = pickle.load(f)
    AUF = {"M-A1": "%.2f Pp" % AUF0["aufloesung"][0] if 0 in AUF0["aufloesung"] else None,
           "M-A2": "%.2f Pp" % AUF0["aufloesung"][1] if 1 in AUF0["aufloesung"] else None,
           "M-C": mc_aufloesung_text()}
    VA, VC = versatz_ma(), versatz_mc()
    for art in (0, 1):                                            # E-180: Abweichung der Generatoren > halbe Auflösung -> nicht messen
        if abs(VA[("block", art)]["v"] - VA[("spiegel", art)]["v"]) > 0.0028:
            raise SystemExit("M-A%d: Versätze weichen > 0,28 Pp ab — nicht messen, neu vorlegen (E-180)." % (art + 1))
    if abs(VC["flip"]["v"] - VC["markt_echt"]["v"]) > 0.04:
        raise SystemExit("M-C: Versätze weichen > 0,04 sigma ab — nicht messen, neu vorlegen (E-180).")
    with open(marke, "w", encoding="utf-8") as f:
        f.write("Messung gestartet %s\n" % time.strftime("%Y-%m-%d %H:%M:%S"))
    import messnorm
    import pandas as pd
    from scipy import stats
    S = Aus(TXT_MESS)
    S("Charttechnik Tor 1 — MESSUNG (genau einmal, %s) · Vorabfestlegung 17.11. mit E-180 (Nullpunkt aus synthetischen Welten)"
      % time.strftime("%Y-%m-%d %H:%M"))
    B = lade_bau()
    echt, mess, _v, syms = summen(B)
    echt_p, mess_p, _vp, syms_p = summen(B, ("kern", "rest", "peg"))
    rng = np.random.default_rng(SAAT + 21)
    P, Pg, ROH = {}, {}, {}
    gens_a = ("block", "spiegel")
    for art in (0, 1):
        q = "M-A%d" % (art + 1)
        S("")
        S("%s %s — Hauptmenge %d Assets (Peg-Werte nur Auskunft), Urteilszeitraum ab %s" % (q, ART[art], len(syms), URTEIL0))
        d, dt, Eb, Kb, reihe, n_e, n_b = ma_werte(echt, mess, art)
        dstar = boot_ma(Eb[:, :, 0], Eb[:, :, 1], Kb[:, :, 0], Kb[:, :, 1], rng)
        pb = messnorm.pruefe_block(reihe, BLOCK_A)
        S("  echte Ereignisse %d, Blöcke mit Ereignis %d von %d · pruefe_block Abstand %d: AK %+.3f -> %s"
          % (n_e, n_b, NBLOCK_A, BLOCK_A, pb["ak"], pb["grund"]))
        kein = n_e < 300 or n_b < 20 or not pb["ok"]
        pg, band_ok, vz_ok = [], True, True
        for gen in gens_a:
            v = VA[(gen, art)]
            b_ = v["v"] + v["se"] * rng.standard_normal(len(dstar))
            x = dstar - b_
            pu, pd_ = (1 + np.sum(x <= 0)) / (1 + len(x)), (1 + np.sum(x >= 0)) / (1 + len(x))
            p = pu if art == 0 else min(1.0, 2 * min(pu, pd_))
            pg.append((p, pu, pd_))
            lo, hi = np.quantile(x, [0.05, 0.95] if art == 0 else [0.025, 0.975])
            S("  Generator %-7s: Versatz %+.2f Pp (SE %.2f, %d Welten) · Δ roh %+.2f Pp · Δ gegen Versatz %+.2f Pp, Band %+.2f … %+.2f · p oben %.4f unten %.4f%s"
              % (gen, 100 * v["v"], 100 * v["se"], v["welten"], 100 * d, 100 * (d - v["v"]), 100 * lo, 100 * hi, pu, pd_,
                 "" if art == 0 else " · zweiseitig %.4f" % p))
            richtung = 1 if (art == 0 or d - v["v"] > 0) else -1
            band_ok &= bool(lo > 0) if richtung > 0 else bool(hi < 0)
            vz_ok &= bool(np.sign(dt - v["v_tag"]) == np.sign(d - v["v"]))
            S("    Auskunft je Tag gleich gewichtet: %+.2f Pp gegen Versatz je Tag %+.2f -> %+.2f Pp"
              % (100 * dt, 100 * v["v_tag"], 100 * (dt - v["v_tag"])))
        P[q] = max(x_[0] for x_ in pg)
        if art == 0:
            Pg[q] = max(x_[2] for x_ in pg)
        dp = ma_werte(echt_p, mess_p, art)[0]
        peg_ok = all(np.sign(dp - VA[(g, art)]["v"]) == np.sign(d - VA[(g, art)]["v"]) for g in gens_a)
        S("  Auskunft Menge mit Peg (%d Assets): Δ %+.2f Pp -> gegen Versatz %s"
          % (len(syms_p), 100 * dp, " / ".join("%+.2f" % (100 * (dp - VA[(g, art)]["v"])) for g in gens_a)))
        e = echt[(echt[:, 1] == art) & (echt[:, 0] >= U0)]
        de = pd.DataFrame(e[:, [3, 4]], columns=["k", "u"]).groupby("k").u.agg(["sum", "count"])
        Kt = mess[U0:, :, art, :, :].sum((0, 2))
        g = de.join(pd.DataFrame({"kn": Kt[:, 0], "ku": Kt[:, 1]}), how="inner")
        g = g[(g["count"] > 0) & (g["kn"] > 0)]
        d2 = float(((g["sum"] / g["count"] - g["ku"] / g["kn"]) * g["count"]).sum() / g["count"].sum())
        zweit_ok = abs(d2 - d) < 1e-9
        S("  zweiter Weg der Zahl (pandas): Δ %+.6f Pp gegen %+.6f -> %s" % (100 * d2, 100 * d, "GLEICH" if zweit_ok else "UNGLEICH"))
        ROH[q] = dict(d=d, dt=dt, pg=pg, kein=bool(kein), band_ok=bool(band_ok), vz_ok=bool(vz_ok), peg_ok=bool(peg_ok),
                      zweit_ok=bool(zweit_ok), d_korr=[d - VA[(g_, art)]["v"] for g_ in gens_a])
        S("  Auskünfte (Δ gegen Versatz block / spiegel, Pp):")
        for name, gr in (("Kern", ("kern",)), ("übrige", ("rest",))):
            e2, m2, _x, s2 = summen(B, gr)
            r2 = ma_werte(e2, m2, art)
            S("    %-8s (%3d Assets, %6d Ereignisse): %s" % (name, len(s2), r2[5], " / ".join("%+.2f" % (100 * (r2[0] - VA[(g_, art)]["v"])) for g_ in gens_a)))
        for jahr in (2023, 2024, 2025, 2026):
            a_, b_ = (date(jahr, 1, 1) - TAG0).days, (date(jahr + 1, 1, 1) - TAG0).days
            r2 = ma_werte(echt, _maske_mess(mess, a_, b_), art, lambda x, a_=a_, b_=b_: (x[:, 0] >= a_) & (x[:, 0] < b_))
            S("    Epoche %d (%6d Ereignisse): %s" % (jahr, r2[5], " / ".join("%+.2f" % (100 * (r2[0] - VA[(g_, art)]["v"])) for g_ in gens_a)))
        if art == 0:
            for wert, name in ((1, ">= 2 Berührungen"), (0, "1 Berührung")):
                ee = e[e[:, 6] == wert]
                S("    %-17s: %6d Ereignisse, Umkehrquote echt %.1f %% (roh, ohne Vergleich)" % (name, len(ee), 100 * ee[:, 4].mean() if len(ee) else float("nan")))
        else:
            for sk in (0, 1, 2):
                ee = e[e[:, 7] == sk]
                S("    Schrittklasse %d: %6d Ereignisse, Umkehrquote echt %.1f %% (roh, ohne Vergleich)" % (sk, len(ee), 100 * ee[:, 4].mean() if len(ee) else float("nan")))
        S("    Ausgänge echt: Umkehr %.1f %% · Bruch %.1f %% · offen %.1f %%" % (100 * e[:, 4].mean(), 100 * e[:, 5].mean(), 100 * (1 - e[:, 4] - e[:, 5]).mean()))
        with np.errstate(divide="ignore", invalid="ignore"):
            bl = np.array([delta_klassen(Eb[j, :, 0], Eb[j, :, 1], Kb[j, :, 0], Kb[j, :, 1]) for j in range(len(Eb))])
        bl = bl[np.isfinite(bl)]
        S("    je 30-T-Block (Klassen, roh): Mittel %+.2f Pp, Blöcke über dem Versatz (block): %d von %d"
          % (100 * bl.mean(), int((bl > VA[("block", art)]["v"]).sum()), len(bl)))
    # ------------------------------------------------------------------ M-C
    q = "M-C"
    S("")
    S("M-C Trendfolge 14 T -> 7 T gegen die Drift — Hauptmenge")
    Z = B["mc"]
    V = mc_vorbereiten(Z, np.isin(Z["gr"], ["kern", "rest"]))
    s = V["s"]
    S0, D0 = mc_stat(V, s, je_tag=True)
    DB = np.array([mc_stat(V, s[mc_quelle(V, int(k))], je_tag=True)[1] for k in K_BAHN])
    Sb = np.nanmean(DB, 1)
    ab = S0 - Sb.mean()
    q60 = V["pos"] + 60 < V["laenge"]
    ak = float(np.corrcoef(s[q60], s[np.flatnonzero(q60) + 60])[0, 1])
    okd = np.isfinite(D0)
    pb = messnorm.pruefe_block({int(t): float(D0[t]) for t in np.flatnonzero(okd)}, BLOCK_C)
    nbl = int(okd.sum()) // BLOCK_C
    S("  Tage mit Wert %d (Blöcke zu 21 T: %d) · Autokorrelation Signal Abstand 60 %+.3f · pruefe_block %+.3f -> %s"
      % (okd.sum(), nbl, ak, pb["ak"], pb["grund"]))
    S("  S = %+.4f sigma · Bahnmittel %+.4f · Abstand %+.4f · Rang-p wie vorab (nur Auskunft, Selbsttest nicht bestanden) %.4f"
      % (S0, Sb.mean(), ab, (1 + np.sum(Sb >= S0)) / (1 + len(Sb))))
    ok = okd & np.isfinite(DB).all(0)
    x = D0[ok] - DB[:, ok].mean(0)
    nb = len(x) // BLOCK_C
    xb = x[:nb * BLOCK_C].reshape(nb, BLOCK_C).mean(1)
    mm = xb[rng.integers(0, nb, (ZIEH_BOOT, nb))].mean(1)
    pg, band_ok = [], True
    for gen in ("flip", "markt_echt"):
        v = VC[gen]
        w_ = v["werte"]                                           # 18.11.: exakter Rang unter den synthetischen Welten (Normal-Näherung
        pu = (1 + np.sum(w_ >= ab)) / (1 + len(w_))               # gab 7,0 / 7,5 % Fehlalarm, schwerer rechter Rand) — Normal nur Auskunft
        pd_ = (1 + np.sum(w_ <= ab)) / (1 + len(w_))
        zz = (ab - v["v"]) / math.sqrt(v["sd"] ** 2 + v["se"] ** 2)
        pg.append((pu, pu, pd_))
        lo, hi = np.quantile(mm - v["v"], [0.05, 0.95])
        band_ok &= bool(lo > 0)
        S("  Generator %-10s: Versatz %+.4f (Streuung %.4f, %d Welten) · Abstand gegen Versatz %+.4f sigma · Rang-p oben %.4f unten %.4f"
          " (Auskunft normal z %+.2f, p %.4f) · 21-T-Band %+.4f … %+.4f"
          % (gen, v["v"], v["sd"], v["welten"], ab - v["v"], pu, pd_, zz, float(stats.norm.sf(zz)), lo, hi))
    P[q] = max(x_[0] for x_ in pg)
    Pg[q] = max(x_[2] for x_ in pg)
    g0 = mc_gepoolt(s, V["z"]) - np.mean([mc_gepoolt(s[mc_quelle(V, int(k))], V["z"]) for k in K_BAHN])
    vz_ok = all(np.sign(g0 - VC[g_]["v_gepoolt"]) == np.sign(ab - VC[g_]["v"]) for g_ in VC)
    S("  Auskunft gepoolt (Asset-Tage): Abstand %+.4f -> gegen Versatz %s" % (g0, " / ".join("%+.4f" % (g0 - VC[g_]["v_gepoolt"]) for g_ in VC)))
    Vp = mc_vorbereiten(Z, np.ones(len(Z["tag"]), bool))
    Sp = mc_stat(Vp, Vp["s"]) - np.mean([mc_stat(Vp, Vp["s"][mc_quelle(Vp, int(k))]) for k in K_BAHN])
    peg_ok = all(np.sign(Sp - VC[g_]["v"]) == np.sign(ab - VC[g_]["v"]) for g_ in VC)
    S("  Auskunft Menge mit Peg: Abstand %+.4f -> gegen Versatz %s" % (Sp, " / ".join("%+.4f" % (Sp - VC[g_]["v"]) for g_ in VC)))
    df = pd.DataFrame({"t": V["td"], "s": s, "z": V["z"]})
    gg = df.groupby(["t", "s"]).z.agg(["mean", "count"]).unstack()
    okp = (gg["count"][1] >= MIN_GRUPPE) & (gg["count"][-1] >= MIN_GRUPPE)
    S2 = float((gg["mean"][1] - gg["mean"][-1])[okp].mean())
    zweit_ok = abs(S2 - S0) < 1e-9
    S("  zweiter Weg der Zahl (pandas): S %+.10f gegen %+.10f -> %s" % (S2, S0, "GLEICH" if zweit_ok else "UNGLEICH"))
    ROH[q] = dict(S0=S0, ab=ab, kein=bool(nbl < 20 or not pb["ok"]), band_ok=bool(band_ok), vz_ok=bool(vz_ok), peg_ok=bool(peg_ok),
                  zweit_ok=bool(zweit_ok), pg=pg)
    S("  Auskünfte:")
    for nm, zz_ in (("roh in Pp gegen Tagesmittel", V["ppd"]), ("absolut in Pp (ohne Drift-Abzug)", V["pp"])):
        a0 = mc_stat(V, s, zz_) - np.mean([mc_stat(V, s[mc_quelle(V, int(k))], zz_) for k in K_BAHN])
        S("    %-34s: Abstand zur Bahn %+.3f Pp (ohne synthetischen Versatz, nur Auskunft)" % (nm, a0))
    kern = np.isin(V["sym"], list(KERN))
    S("    Kern gepoolt (%d Asset-Tage): Mittel z|+ − z|− %+.4f (roh)" % (int(kern.sum()), mc_gepoolt(s[kern], V["z"][kern]) if kern.any() else float("nan")))
    for jahr in (2023, 2024, 2025, 2026):
        a_, b_ = (date(jahr, 1, 1) - TAG0).days - U0, (date(jahr + 1, 1, 1) - TAG0).days - U0
        m_ = np.zeros(len(D0), bool)
        m_[max(0, a_):max(0, min(len(D0), b_))] = True
        S("    Epoche %d: S %+.4f · Bahnmittel %+.4f · Abstand %+.4f" % (jahr, np.nanmean(D0[m_]), np.nanmean(DB[:, m_]), np.nanmean(D0[m_]) - np.nanmean(DB[:, m_])))
    S("    Profil S_k (k = 60…379, je 40): " + " ".join("%d:%+.3f" % (k, Sb[k - 60]) for k in range(60, 380, 40)))
    # ------------------------------------------------------------------ Holm und Lesart
    erg, H_ = lesart(P, Pg, ROH, AUF)
    S("")
    S("Holm über die drei p (je Frage das größere der beiden Generatoren): "
      + " · ".join("%s p %.4f %s" % (q_, P[q_], "SIGNIFIKANT" if H_[q_] else "nicht") for q_ in sorted(P)))
    for q_ in sorted(P):
        S("  %-5s -> %s" % (q_, erg[q_]))
    S.schreibe()
    with open(os.path.join(ABLAGE, "messung_ergebnis.pkl"), "wb") as f:
        pickle.dump(dict(P=P, Pg=Pg, ROH=ROH, ERG=erg, VA=VA, VC=VC, AUF=AUF), f)
    with open(marke, "a", encoding="utf-8") as f:
        f.write("Messung beendet %s\n" % time.strftime("%Y-%m-%d %H:%M:%S"))


def fehlalarm_volle_regel(VA_roh=None, saat=5):
    """M4 (Prüfer 18.11.): Fehlalarm der VOLLEN Messregel E-180 in den Welten JEDES Generators (Versatz der eigenen Art
    Leave-one-out; p gegen beide Versätze, das größere zählt). -> {(art, gen): (oben, unten, zweiseitig, zweiseitig Bonferroni)}."""
    W = {}
    for g, datei in (("block", "synthetisch_roh.pkl"), ("spiegel", "synthetisch_spiegel_roh.pkl")):
        with open(os.path.join(ABLAGE, datei), "rb") as f:
            R = pickle.load(f)
        for art in (0, 1):
            L = []
            for w in sorted(R["E"]):
                d, _dt, Eb, Kb, *_r = ma_werte(np.concatenate(R["E"][w]), R["Mx"][w], art)
                L.append((d, Eb, Kb))
            W[(g, art)] = L
    aus = {}
    for art in (0, 1):
        for wahr in ("block", "spiegel"):
            rng = np.random.default_rng(saat)
            n = len(W[(wahr, art)])
            fo = fu = f2 = f2b = fob = 0
            for w in range(n):
                _d, Eb, Kb = W[(wahr, art)][w]
                ds = boot_ma(Eb[:, :, 0], Eb[:, :, 1], Kb[:, :, 0], Kb[:, :, 1], rng)
                pus, pds, p2s = [], [], []
                for g in ("block", "spiegel"):
                    dd = np.array([x[0] for x in W[(g, art)]])
                    if g == wahr:
                        dd = np.delete(dd, w)
                    x = ds - (dd.mean() + dd.std(ddof=1) / math.sqrt(len(dd)) * rng.standard_normal(len(ds)))
                    pu, pd_ = (1 + np.sum(x <= 0)) / (1 + len(x)), (1 + np.sum(x >= 0)) / (1 + len(x))
                    pus.append(pu)
                    pds.append(pd_)
                    p2s.append(min(1.0, 2 * min(pu, pd_)))
                fo += max(pus) <= ALPHA
                fob += max(pus) <= ALPHA / 3
                fu += max(pds) <= ALPHA
                f2 += max(p2s) <= ALPHA
                f2b += max(p2s) <= ALPHA / 3
            aus[(art, wahr)] = (fo / n, fu / n, f2 / n, f2b / n, fob / n)
    return aus


def selbsttest_freigabe(pfad) -> bool:
    """Freigabe nur, wenn die Ergebniszeile da ist und BESTANDEN trägt (nicht NICHT BESTANDEN)."""
    with open(pfad, encoding="utf-8") as f:
        zeilen = [z for z in f.read().splitlines() if z.startswith("ERGEBNIS SELBSTTEST")]
    return bool(zeilen) and all(z.rstrip().endswith("BESTANDEN") and "NICHT BESTANDEN" not in z for z in zeilen)


def messung(teil="ma"):
    """GENAU EINMAL je Teil (Vorabfestlegung §5, E-180). Nutzer 18.11. „Ok a deine Empfehlung“: M-A jetzt, M-C später mit einem
    treuen Generator. Bis M-C gemessen ist, gilt für M-A Bonferroni 0,05/3 je Frage (= erste Holm-Stufe; jede Ablehnung jetzt
    bleibt unter dem späteren Holm über alle drei bestehen). Reihenfolge: erst alles laden und alle Tore prüfen, DANN die Marke."""
    if teil == "mc":                                              # §14 / E-182: eigener Teil mit eigenen Toren und eigener Marke
        return messung_mc()
    if teil != "ma":
        raise SystemExit("unbekannter Teil %r" % teil)
    marke = os.path.join(ABLAGE, "MESSUNG_MA_GELAUFEN.txt")
    for m_ in (marke, os.path.join(ABLAGE, "MESSUNG_GELAUFEN.txt")):
        if os.path.exists(m_):
            raise SystemExit("Messung ist schon gelaufen (%s) — genau einmal, kein zweiter Lauf." % m_)
    import messnorm
    import pandas as pd
    # ------------------------------------------------------------------ Tore (vor der Marke, ohne echte Zahl)
    with open(os.path.join(ABLAGE, "aufloesung.pkl"), "rb") as f:
        AUF0 = pickle.load(f)
    if not AUF0.get("bestanden"):
        raise SystemExit("Selbsttest M-A nicht bestanden (aufloesung.pkl) — keine Messung.")
    t_bau = os.path.getmtime(BAU)                                 # Prüfer SOLLTE 3: alle Freigaben NACH dem Bau entstanden
    for datei in (os.path.join(ABLAGE, "aufloesung.pkl"), TXT_SELBST, TXT_PRUEF,
                  os.path.join(ABLAGE, "synthetisch_roh.pkl"), os.path.join(ABLAGE, "synthetisch_spiegel_roh.pkl")):
        if os.path.getmtime(datei) <= t_bau:
            raise SystemExit("%s ist älter als der Bau — Freigabe gilt nicht, keine Messung." % datei)
    if not selbsttest_freigabe(TXT_SELBST):                       # Prüfer 18.11.: „NICHT BESTANDEN“ enthält „BESTANDEN“
        raise SystemExit("Selbsttest-Ausgabe trägt kein ERGEBNIS … BESTANDEN — keine Messung.")
    with open(TXT_PRUEF, encoding="utf-8") as f:
        pr = f.read()
    if "UNGLEICH" in pr or pr.count("-> GLEICH") < 2:
        raise SystemExit("Vorgriffsprobe/zweiter Weg nicht GLEICH (%s) — keine Messung." % TXT_PRUEF)
    VA = versatz_ma()
    # Auflösung unter der Regel „größeres p“: Selbsttest (ein Nullpunkt) plus Abstand der beiden Versätze (18.11., vor dem Blick)
    AUF = {}
    for art in (0, 1):
        a0 = AUF0["aufloesung"].get(art)
        if a0 is not None:
            lu = abs(VA[("block", art)]["v"] - VA[("spiegel", art)]["v"])
            AUF["M-A%d" % (art + 1)] = ("%.2f–%.2f Pp (je nachdem, welcher Generator dem wahren Nullpunkt näher ist; gilt unter der Annahme "
                                        "von E-180, dass der wahre Nullpunkt zwischen beiden liegt%s)"
                                        % (a0, a0 + 100 * lu, "" if art == 0 else "; gepflanzt nur „mehr Umkehr“, für „weniger Umkehr“ nicht belegt"))
    for art in (0, 1):                                            # E-180: Abweichung der Generatoren > halbe Auflösung -> nicht messen
        if abs(VA[("block", art)]["v"] - VA[("spiegel", art)]["v"]) > 0.0028:
            raise SystemExit("M-A%d: Versätze weichen > 0,28 Pp ab — nicht messen, neu vorlegen (E-180)." % (art + 1))
    FA = fehlalarm_volle_regel()                                  # M4: Fehlalarm im zweiten (und ersten) Generator <= 6,5 %
    for (art, gen), (fo, fu, f2, f2b, fob) in FA.items():
        for seite, wert in ((("oben", fo), ("unten", fu)) if art == 0 else (("zweiseitig", f2),)):   # §6: je Seite (Prüfer SOLLTE 2)
            if wert > 0.065:
                raise SystemExit("M-A%d: Fehlalarm der vollen Regel (%s) in den Welten '%s' %.1f %% > 6,5 %% — nicht messen (E-180)."
                                 % (art + 1, seite, gen, 100 * wert))
    B = lade_bau()
    B["gruppen"] = {s: gruppe(s) for s in B["gruppen"]}          # Gruppen nach der AKTUELLEN Peg-Liste (18.11.: BFUSD)
    echt, mess, _v, syms = summen(B)
    echt_p, mess_p, _vp, syms_p = summen(B, ("kern", "rest", "peg"))
    if not len(echt) or len(syms) < 300:
        raise SystemExit("Bau unvollständig (%d Assets) — keine Messung." % len(syms))
    # ------------------------------------------------------------------ ab hier zählt der Lauf
    with open(marke, "x", encoding="utf-8") as f:               # "x": zwei gleichzeitige Läufe kommen nicht beide durch
        f.write("Messung M-A gestartet %s\n" % time.strftime("%Y-%m-%d %H:%M:%S"))
    S = Aus(TXT_MESS)
    status = "abgebrochen mit Fehler"
    try:
        S("Charttechnik Tor 1 — MESSUNG M-A (genau einmal, %s) · Vorabfestlegung 17.11. mit E-180 (Nullpunkt aus synthetischen Welten)"
          % time.strftime("%Y-%m-%d %H:%M"))
        S("Schwelle bis M-C gemessen ist: Bonferroni 0,05/3 = %.4f je Frage (Nutzer 18.11.); M-C hier NICHT gemessen (Prüfer M1)." % (ALPHA / 3))
        S("VORLÄUFIG: unter dem späteren Holm über alle drei bleibt jedes „signifikant“ bestehen; ein „roh auffällig“ kann dann noch "
          "signifikant werden (P und Pg liegen in messung_ma_ergebnis.pkl).")
        S("Je-Tag-Versatz aus Gruppen von %d Welten (≈ echte Größe): M-A1 block %+.2f / spiegel %+.2f, M-A2 %+.2f / %+.2f Pp "
          "(60er-Welten zum Vergleich %+.2f / %+.2f, %+.2f / %+.2f)"
          % ((K_GRUPPE,) + tuple(100 * VA[(g_, a_)]["v_tag"] for a_ in (0, 1) for g_ in ("block", "spiegel"))
             + tuple(100 * VA[(g_, a_)]["v_tag_60"] for a_ in (0, 1) for g_ in ("block", "spiegel"))))
        S("Tore vor dem Lauf: Selbsttest bestanden · Versatz block/spiegel M-A1 %+.2f/%+.2f, M-A2 %+.2f/%+.2f Pp (Grenze 0,28) · "
          "Fehlalarm volle Regel (oben bzw. zweiseitig; Bonferroni-Niveau): %s"
          % (100 * VA[("block", 0)]["v"], 100 * VA[("spiegel", 0)]["v"], 100 * VA[("block", 1)]["v"], 100 * VA[("spiegel", 1)]["v"],
             " · ".join("M-A%d %s %.1f %% (%.1f %%)" % (a_ + 1, g_, 100 * (x[0] if a_ == 0 else x[2]), 100 * (x[4] if a_ == 0 else x[3]))
                        for (a_, g_), x in sorted(FA.items()))))
        neu_peg = sorted(s for s in B["gruppen"] if B["gruppen"][s] == "peg" and s in PEG_NACHTRAG)

        def _n(menge, art):
            return sum(int(((B["ma"][s][0][:, 1] == art) & (B["ma"][s][0][:, 0] >= U0)).sum()) for s in menge if s in B["ma"])
        teile = []
        for art in (0, 1):
            n_alt, n_neu, n_geb = _n(list(syms) + neu_peg, art), _n(neu_peg, art), _n(GEBUNDEN, art)
            teile.append("%s: nachgetragen %d von %d Ereignissen ab 2023 (%.3f %%), gebunden %s %d (%.2f %%)"
                         % (ART[art], n_neu, n_alt, 100 * n_neu / max(1, n_alt), "/".join(sorted(GEBUNDEN)), n_geb, 100 * n_geb / max(1, n_alt)))
        S("Grundgesamtheit: Hauptmenge %d Assets, mit Peg %d. Auf die Peg-Liste nachgetragen: %s · %s"
          % (len(syms), len(syms_p), ", ".join(neu_peg) or "—", " · ".join(teile)))
        rng = np.random.default_rng(SAAT + 21)
        P, Pg, ROH = {}, {}, {}
        gens_a = ("block", "spiegel")
        for art in (0, 1):
            q = "M-A%d" % (art + 1)
            S("")
            S("%s %s — Hauptmenge %d Assets (Peg-Werte nur Auskunft), Urteilszeitraum ab %s" % (q, ART[art], len(syms), URTEIL0))
            d, dt, Eb, Kb, reihe, n_e, n_b = ma_werte(echt, mess, art)
            pb = messnorm.pruefe_block(reihe, BLOCK_A)
            blk = BLOCK_A
            S("  echte Ereignisse %d, Blöcke mit Ereignis %d von %d · pruefe_block Abstand %d: AK %+.3f -> %s"
              % (n_e, n_b, NBLOCK_A, BLOCK_A, pb["ak"], pb["grund"]))
            if not pb["ok"]:                                      # M3: §5 „zu kurzer Block, der sich mit dem doppelten nicht behebt“
                pb2 = messnorm.pruefe_block(reihe, 2 * BLOCK_A)
                S("  doppelter Block %d: AK %+.3f -> %s" % (2 * BLOCK_A, pb2["ak"], pb2["grund"]))
                if pb2["ok"]:
                    blk = 2 * BLOCK_A
                    pb = pb2
                    Eb = bloecke_aus_tagen(echt_je_tag(echt[(echt[:, 1] == art) & (echt[:, 0] >= U0)]), blk)
                    Kb = bloecke_aus_tagen(mess[:, :, art, :, :].sum(2), blk)
                    n_b = int((Eb[:, :, 0].sum(1) > 0).sum())
                    S("  -> Bootstrap über %d-T-Blöcke, Blöcke mit Ereignis %d (Mindestmaß 20 gilt auf diesen Blöcken)" % (blk, n_b))
            kein = n_e < 300 or n_b < 20 or not pb["ok"]
            dstar = boot_ma(Eb[:, :, 0], Eb[:, :, 1], Kb[:, :, 0], Kb[:, :, 1], rng)
            pg, band_ok, vz_ok, richt = [], True, True, []
            for gen in gens_a:
                v = VA[(gen, art)]
                b_ = v["v"] + v["se"] * rng.standard_normal(len(dstar))
                x = dstar - b_
                pu, pd_ = (1 + np.sum(x <= 0)) / (1 + len(x)), (1 + np.sum(x >= 0)) / (1 + len(x))
                p = pu if art == 0 else min(1.0, 2 * min(pu, pd_))
                pg.append((p, pu, pd_))
                lo, hi = np.quantile(x, [0.05, 0.95] if art == 0 else [0.025, 0.975])
                S("  Generator %-7s: Versatz %+.2f Pp (SE %.2f, %d Welten) · Δ roh %+.2f Pp · Δ gegen Versatz %+.2f Pp, Band %+.2f … %+.2f · p oben %.4f unten %.4f%s"
                  % (gen, 100 * v["v"], 100 * v["se"], v["welten"], 100 * d, 100 * (d - v["v"]), 100 * lo, 100 * hi, pu, pd_,
                     "" if art == 0 else " · zweiseitig %.4f" % p))
                richtung = 1 if (art == 0 or d - v["v"] > 0) else -1
                richt.append(richtung)
                band_ok &= bool(lo > 0) if richtung > 0 else bool(hi < 0)
                vz_ok &= bool(np.sign(dt - v["v_tag"]) == np.sign(d - v["v"]))
                S("    Auskunft je Tag gleich gewichtet: %+.2f Pp gegen Versatz je Tag %+.2f -> %+.2f Pp"
                  % (100 * dt, 100 * v["v_tag"], 100 * (dt - v["v_tag"])))
            gen_gleich = bool(np.sign(d - VA[("block", art)]["v"]) == np.sign(d - VA[("spiegel", art)]["v"]))
            P[q] = max(x_[0] for x_ in pg)
            if art == 0:
                Pg[q] = max(x_[2] for x_ in pg)
            dp = ma_werte(echt_p, mess_p, art)[0]
            peg_ok = all(np.sign(dp - VA[(g, art)]["v"]) == np.sign(d - VA[(g, art)]["v"]) for g in gens_a)
            S("  Auskunft Menge mit Peg (%d Assets): Δ %+.2f Pp -> gegen Versatz %s"
              % (len(syms_p), 100 * dp, " / ".join("%+.2f" % (100 * (dp - VA[(g, art)]["v"])) for g in gens_a)))
            e = echt[(echt[:, 1] == art) & (echt[:, 0] >= U0)]
            de = pd.DataFrame(e[:, [3, 4]], columns=["k", "u"]).groupby("k").u.agg(["sum", "count"])
            Kt = mess[U0:, :, art, :, :].sum((0, 2))
            g = de.join(pd.DataFrame({"kn": Kt[:, 0], "ku": Kt[:, 1]}), how="inner")
            g = g[(g["count"] > 0) & (g["kn"] > 0)]
            d2 = float(((g["sum"] / g["count"] - g["ku"] / g["kn"]) * g["count"]).sum() / g["count"].sum())
            zweit_ok = abs(d2 - d) < 1e-9
            S("  zweiter Weg der Zahl (pandas): Δ %+.6f Pp gegen %+.6f -> %s" % (100 * d2, 100 * d, "GLEICH" if zweit_ok else "UNGLEICH"))
            S("  beide Generatoren gleiche Richtung: %s" % ("ja" if gen_gleich else "NEIN"))
            ROH[q] = dict(d=d, dt=dt, pg=pg, kein=bool(kein), band_ok=bool(band_ok), vz_ok=bool(vz_ok), peg_ok=bool(peg_ok),
                          zweit_ok=bool(zweit_ok), gen_gleich=gen_gleich, block=blk,
                          d_korr=[d - VA[(g_, art)]["v"] for g_ in gens_a])
            S("  Auskünfte (Δ gegen Versatz block / spiegel, Pp; Kern mit 3 Assets: Versatz aus 60er-Welten dort nicht belegt — Vorbehalt):")
            for name, gr in (("Kern", ("kern",)), ("übrige", ("rest",))):
                e2, m2, _x, s2 = summen(B, gr)
                r2 = ma_werte(e2, m2, art)
                S("    %-8s (%3d Assets, %6d Ereignisse): %s" % (name, len(s2), r2[5], " / ".join("%+.2f" % (100 * (r2[0] - VA[(g_, art)]["v"])) for g_ in gens_a)))
            for jahr in (2023, 2024, 2025, 2026):
                a_, b_ = (date(jahr, 1, 1) - TAG0).days, (date(jahr + 1, 1, 1) - TAG0).days
                r2 = ma_werte(echt, _maske_mess(mess, a_, b_), art, lambda x, a_=a_, b_=b_: (x[:, 0] >= a_) & (x[:, 0] < b_))
                S("    Epoche %d (%6d Ereignisse): %s" % (jahr, r2[5], " / ".join("%+.2f" % (100 * (r2[0] - VA[(g_, art)]["v"])) for g_ in gens_a)))
            if art == 0:
                for wert, name in ((1, ">= 2 Berührungen"), (0, "1 Berührung")):
                    ee = e[e[:, 6] == wert]
                    S("    %-17s: %6d Ereignisse, Umkehrquote echt %.1f %% (roh, ohne Vergleich)" % (name, len(ee), 100 * ee[:, 4].mean() if len(ee) else float("nan")))
            else:
                for sk in (0, 1, 2):
                    ee = e[e[:, 7] == sk]
                    S("    Schrittklasse %d: %6d Ereignisse, Umkehrquote echt %.1f %% (roh, ohne Vergleich)" % (sk, len(ee), 100 * ee[:, 4].mean() if len(ee) else float("nan")))
            S("    Ausgänge echt: Umkehr %.1f %% · Bruch %.1f %% · offen %.1f %%" % (100 * e[:, 4].mean(), 100 * e[:, 5].mean(), 100 * (1 - e[:, 4] - e[:, 5]).mean()))
            with np.errstate(divide="ignore", invalid="ignore"):
                bl = np.array([delta_klassen(Eb[j, :, 0], Eb[j, :, 1], Kb[j, :, 0], Kb[j, :, 1]) for j in range(len(Eb))])
            bl = bl[np.isfinite(bl)]
            S("    je %d-T-Block (Klassen, roh): Mittel %+.2f Pp, Blöcke über dem Versatz (block / spiegel): %d / %d von %d"
              % (blk, 100 * bl.mean(), int((bl > VA[("block", art)]["v"]).sum()), int((bl > VA[("spiegel", art)]["v"]).sum()), len(bl)))
        # ------------------------------------------------------------------ Lesart (Bonferroni 0,05/3 bis M-C gemessen ist)
        erg = lesart_ma(P, Pg, ROH, AUF)
        S("")
        S("Bonferroni 0,05/3 = %.4f je Frage (je Frage das größere p der beiden Generatoren): " % (ALPHA / 3)
          + " · ".join("%s p %.4f %s" % (q_, P[q_], "SIGNIFIKANT" if P[q_] <= ALPHA / 3 else "nicht") for q_ in sorted(P))
          + " · Gegenrichtung M-A1 p %.4f" % Pg["M-A1"])
        for q_ in sorted(P):
            S("  %-5s -> %s" % (q_, erg[q_]))
        with open(os.path.join(ABLAGE, "messung_ma_ergebnis.pkl"), "wb") as f:
            pickle.dump(dict(P=P, Pg=Pg, ROH=ROH, ERG=erg, VA=VA, FA=FA, AUF=AUF), f)
        status = "beendet"
    except BaseException:
        import traceback
        S("FEHLER im Lauf:\n" + traceback.format_exc())
        raise
    finally:
        S.schreibe()                                              # auch bei einem Fehler: was gerechnet ist, bleibt sichtbar
        with open(marke, "a", encoding="utf-8") as f:
            f.write("Messung M-A %s %s\n" % (status, time.strftime("%Y-%m-%d %H:%M:%S")))


# ---------------------------------------------------------------------------------------------------------------- Messung M-C (§14, E-182)
MARKE_MC = "MESSUNG_MC_GELAUFEN.txt"


def lade_mc_treu(ablage=None) -> dict:
    with open(os.path.join(ablage or ABLAGE, "mc_treu_roh.pkl"), "rb") as f:
        return pickle.load(f)


def versatz_mc_treu(R: dict) -> dict:
    aus = {}
    for g, W in R["erg"].items():
        x = np.array([W[w]["S0"] for w in sorted(W)])
        aus[g] = dict(v=float(x.mean()), sd=float(x.std(ddof=1)), se=float(x.std(ddof=1) / math.sqrt(len(x))), welten=len(x), werte=x,
                      v_gepoolt=float(np.mean([W[w]["Sg"] for w in W])))
    return aus


def _p_rang(werte, x, ohne=None):
    """-> (p oben, p unten) als Rang unter den Welten, optional ohne Welt Nr. ohne (Leave-one-out)."""
    w = np.delete(werte, ohne) if ohne is not None else werte
    return (1 + np.sum(w >= x)) / (1 + len(w)), (1 + np.sum(w <= x)) / (1 + len(w))


def p_mc_voll(VC: dict, x: float, eigen=None, ohne=None):
    """Volle Regel §14: p gegen jeden Generator, das größere zählt. -> (p oben, p unten)."""
    ps = [_p_rang(VC[g]["werte"], x, ohne if g == eigen else None) for g in VC]
    return max(p[0] for p in ps), max(p[1] for p in ps)


def fehlalarm_mc(R: dict) -> dict:
    VC = versatz_mc_treu(R)
    aus = {}
    for g in VC:
        pp = np.array([p_mc_voll(VC, a, g, i) for i, a in enumerate(VC[g]["werte"])])
        aus[g] = dict(oben=float(np.mean(pp[:, 0] <= ALPHA)), unten=float(np.mean(pp[:, 1] <= ALPHA)),
                      oben_b=float(np.mean(pp[:, 0] <= ALPHA / 3)), unten_b=float(np.mean(pp[:, 1] <= ALPHA / 3)))
    return aus


def aufloesung_mc(R: dict) -> dict:
    """Kleinste Pflanzung mit Fundquote >= 80 % unter der vollen Regel beim Niveau 0,05/3, je Generator der gepflanzten Welt."""
    VC = versatz_mc_treu(R)
    aus = {}
    for g, W in R["erg"].items():
        ws = sorted(W)
        aus[g] = {"stufe": None, "fund": {}, "wirksam": {}}
        for st_ in PFLANZ_MC:
            fund = np.mean([p_mc_voll(VC, W[w]["S0_%.2f" % st_], g, i)[0] <= ALPHA / 3 for i, w in enumerate(ws)])
            aus[g]["fund"][st_] = float(fund)
            aus[g]["wirksam"][st_] = float(np.mean([W[w]["S0_%.2f" % st_] - W[w]["S0"] for w in ws]))
            if aus[g]["stufe"] is None and fund >= 0.8:
                aus[g]["stufe"] = st_
    return aus


def freigabe_zeile(pfad, kopf) -> bool:
    """Freigabe nur, wenn eine Zeile mit kopf da ist, auf BESTANDEN endet und nicht NICHT BESTANDEN trägt."""
    with open(pfad, encoding="utf-8") as f:
        zeilen = [z for z in f.read().splitlines() if z.startswith(kopf)]
    return bool(zeilen) and all(z.rstrip().endswith("BESTANDEN") and "NICHT BESTANDEN" not in z for z in zeilen)


def mc_roh_reproduziert(R: dict, welten=(0, 1)) -> list:
    """Prüfer 18.11. MUSS 1: die Rohdaten müssen mit dem AKTUELLEN Code bitgleich reproduzierbar sein. -> Liste der Abweichungen."""
    fehl = []
    for g in GEN_TREU:
        for w in welten:
            _w, _g, a = mc_treu_welt((w, g))
            alt = R["erg"][g][w]
            for k_, v_ in a.items():
                # 18.11.: Toleranz 1e-9 statt bitgleich — dieselbe Rechnung weicht je Prozess in der letzten Stelle ab
                # (gemessen 1e-16 … 1e-13, Summationsreihenfolge/Speicherausrichtung); eine Codeänderung wäre um Größenordnungen größer
                if k_ not in alt or not (abs(v_ - alt[k_]) < 1e-9 or (isinstance(v_, float) and math.isnan(v_) and math.isnan(alt[k_]))):
                    fehl.append("%s Welt %d %s: %r gegen %r" % (g, w, k_, v_, alt.get(k_)))
    return fehl


def mc_zweiter_weg(Z: dict, maske: np.ndarray, k: int) -> float:
    """Prüfer 18.11. SOLLTE 4: S der Zielgröße z_R bei Verschiebung k, unabhängig mit pandas aus (sym, abs, tag) gebildet."""
    import pandas as pd
    df = pd.DataFrame({c: Z[c][maske] for c in ("sym", "abs", "tag", "s", "r7", "sig")})
    df = df.sort_values(["sym", "abs", "tag"]).reset_index(drop=True)
    df["z"] = df.r7 / df.sig
    df["z"] = df.z - df.groupby("tag").z.transform("mean")
    df["zR"] = df.z - df.groupby(["sym", "abs"]).z.transform("mean")
    df["sk"] = df.groupby(["sym", "abs"]).s.transform(lambda x: np.roll(x.values, -k))
    g = df.groupby(["tag", "sk"]).zR.agg(["mean", "count"]).unstack()
    ok = (g["count"][1] >= MIN_GRUPPE) & (g["count"][-1] >= MIN_GRUPPE)
    return float((g["mean"][1] - g["mean"][-1])[ok].mean())


def messung_mc():
    """GENAU EINMAL (Vorabfestlegung §14, E-182). Erst alles laden und alle Tore prüfen, DANN die Marke."""
    marke = os.path.join(ABLAGE, MARKE_MC)
    for m_ in (marke, os.path.join(ABLAGE, "MESSUNG_GELAUFEN.txt")):
        if os.path.exists(m_):
            raise SystemExit("Messung M-C ist schon gelaufen (%s) — genau einmal, kein zweiter Lauf." % m_)
    import messnorm
    import pandas as pd
    # ------------------------------------------------------------------ Tore (vor der Marke, ohne echte Zahl)
    roh = os.path.join(ABLAGE, "mc_treu_roh.pkl")
    t_bau = os.path.getmtime(BAU)
    for datei in (roh, TXT_TREU, TXT_PRUEF):
        if os.path.getmtime(datei) <= t_bau:
            raise SystemExit("%s ist älter als der Bau — Freigabe gilt nicht, keine Messung." % datei)
    if not freigabe_zeile(TXT_TREU, "ERGEBNIS TREUEPROBE"):
        raise SystemExit("Treueprobe nicht BESTANDEN (%s) — keine Messung (§14)." % TXT_TREU)
    with open(TXT_PRUEF, encoding="utf-8") as f:
        pr = f.read()
    if "UNGLEICH" in pr or pr.count("-> GLEICH") < 2:
        raise SystemExit("Vorgriffsprobe/zweiter Weg nicht GLEICH (%s) — keine Messung." % TXT_PRUEF)
    R = lade_mc_treu()
    if any(len(R["erg"][g]) < W_TREU for g in GEN_TREU):
        raise SystemExit("weniger als %d Welten je Generator — keine Messung." % W_TREU)
    E0 = mc_treue_echt()                                          # Treue aus den Rohdaten NEU gegen die echten Bahnen (k >= 60)
    TP = treueprobe(R["erg"], E0)
    if not all(TP[g]["ok"] for g in GEN_TREU):
        raise SystemExit("Treueprobe aus den Rohdaten nicht bestanden — keine Messung (§14).")
    fehl = mc_roh_reproduziert(R)                                 # Prüfer MUSS 1: Welten aus dem aktuellen Codestand
    if fehl:
        raise SystemExit("Rohdaten mit dem aktuellen Code nicht reproduziert — keine Messung: " + " | ".join(fehl[:10]))
    VC = versatz_mc_treu(R)
    FA = fehlalarm_mc(R)
    for g, f_ in FA.items():
        for seite in ("oben", "unten"):
            if f_[seite] > 0.065:
                raise SystemExit("M-C: Fehlalarm der vollen Regel (%s) in den Welten %s %.1f %% > 6,5 %% — nicht messen." % (seite, g, 100 * f_[seite]))
    AU = aufloesung_mc(R)
    st_ = [AU[g]["stufe"] for g in GEN_TREU]
    halb = 0.5 * min(x for x in st_ if x is not None) if any(x is not None for x in st_) else 0.1
    lu = abs(VC["G-S"]["v"] - VC["G-M"]["v"])
    if lu > halb:
        raise SystemExit("M-C: Versätze weichen %.4f sigma ab > halbe Auflösung %.4f — nicht messen, neu vorlegen (E-180)." % (lu, halb))
    auf_text = ("%s–%s (je nach Generator der gepflanzten Welt)"
                % tuple(("%.2f σ" % x) if x is not None else "über 0,20 σ" for x in sorted(st_, key=lambda v: (v is None, v))))
    with open(os.path.join(ABLAGE, "messung_ma_ergebnis.pkl"), "rb") as f:
        MA = pickle.load(f)
    B = lade_bau()
    Z = B["mc"]
    gr = np.array([gruppe(x) for x in Z["sym"]])
    V = mc_vorbereiten(Z, gr != "peg")
    if len(V["s"]) < 100000:
        raise SystemExit("Bau unvollständig (%d Asset-Tage) — keine Messung." % len(V["s"]))
    zw = []                                                       # Prüfer SOLLTE 4: zweiter Weg VOR der Marke (echt nur k = 100)
    zw.append(("echt k = 100", mc_zweiter_weg(Z, gr != "peg", 100), mc_stat(V, V["s"][mc_quelle(V, 100)], mc_rest(V))))
    Zs = mc_zeilen(mc_treu_daten(0, "G-S"))
    Vs = mc_vorbereiten(Zs, np.ones(len(Zs["tag"]), bool))
    zw.append(("synthetisch k = 0", mc_zweiter_weg(Zs, np.ones(len(Zs["tag"]), bool), 0), mc_stat(Vs, Vs["s"], mc_rest(Vs))))
    for nm, a_, b_ in zw:
        if not abs(a_ - b_) < 1e-9:
            raise SystemExit("zweiter Weg %s ungleich (%+.12f gegen %+.12f) — keine Messung." % (nm, a_, b_))
    # ------------------------------------------------------------------ ab hier zählt der Lauf
    with open(marke, "x", encoding="utf-8") as f:
        f.write("Messung M-C gestartet %s\n" % time.strftime("%Y-%m-%d %H:%M:%S"))
    S = Aus(TXT_MESS_MC)
    status = "abgebrochen mit Fehler"
    try:
        S("Charttechnik Tor 1 — MESSUNG M-C (genau einmal, %s) · Vorabfestlegung §14 / E-182: Zielgröße z_R ohne Asset-Mittel, "
          "Nullpunkt aus %d Welten je Generator (G-S, G-M), größeres p zählt" % (time.strftime("%Y-%m-%d %H:%M"), W_TREU))
        S("Tore vor dem Lauf: Treueprobe bestanden (%s) · Versatz G-S %+.4f / G-M %+.4f σ (Abstand %.4f, Grenze halbe Auflösung %.4f) · "
          "Fehlalarm volle Regel oben/unten (Niveau 0,05/3): %s · Auflösung %s"
          % (" · ".join("%s %s" % (g, "/".join("%s p %.3f" % (t_, TP[g][t_]["p"]) for t_ in ("T1", "T2", "T3"))) for g in GEN_TREU),
             VC["G-S"]["v"], VC["G-M"]["v"], lu, halb,
             " · ".join("%s %.1f/%.1f %% (%.1f/%.1f %%)" % (g, 100 * FA[g]["oben"], 100 * FA[g]["unten"], 100 * FA[g]["oben_b"], 100 * FA[g]["unten_b"]) for g in GEN_TREU),
             auf_text))
        neu_peg = sorted(set(Z["sym"][gr == "peg"]) & PEG_NACHTRAG)
        geb = np.isin(V["sym"], list(GEBUNDEN))
        S("Vorab-Tore Code: Rohdaten reproduziert (2 Welten je Generator, |Δ| < 1e-9) · zweiter Weg vorab: %s"
          % " · ".join("%s %+.6f = %+.6f" % z_ for z_ in zw))
        S("Hinweis (Prüfer 18.11.): das Fehlalarm-Tor kann bei Rang-p mit Leave-one-out nicht über 5 % steigen — es prüft die Rechnung, "
          "nicht die Wirklichkeit; die gilt unter der Annahme von E-180, dass der wahre Nullpunkt zwischen G-S und G-M liegt.")
        S("Grundgesamtheit: %d Assets, %d Asset-Tage (ohne Peg). Auf die Peg-Liste nachgetragen: %s · gebunden %s %d Asset-Tage (%.2f %%)"
          % (len(np.unique(V["sym"])), len(V["s"]), ", ".join(neu_peg) or "—", "/".join(sorted(GEBUNDEN)), int(geb.sum()), 100 * geb.mean()))
        s = V["s"]
        zR = mc_rest(V)
        S0, D0 = mc_stat(V, s, zR, je_tag=True)
        okd = np.isfinite(D0)
        reihe = {int(t): float(D0[t]) for t in np.flatnonzero(okd)}
        pb = messnorm.pruefe_block(reihe, BLOCK_C)
        blk = BLOCK_C
        S("")
        S("M-C Trendfolge 14 T -> 7 T, Zielgröße z_R (gegen Tagesmittel und Asset-Mittel)")
        S("  Tage mit Wert %d · pruefe_block Abstand %d: AK %+.3f -> %s" % (okd.sum(), BLOCK_C, pb["ak"], pb["grund"]))
        if not pb["ok"]:
            pb2 = messnorm.pruefe_block(reihe, 2 * BLOCK_C)
            S("  doppelter Block %d: AK %+.3f -> %s" % (2 * BLOCK_C, pb2["ak"], pb2["grund"]))
            if pb2["ok"]:
                blk, pb = 2 * BLOCK_C, pb2
        dd = D0[okd]
        tg = np.flatnonzero(okd)
        bid = tg // blk
        ub = np.unique(bid)
        bm = np.array([dd[bid == b].sum() for b in ub]); bn = np.array([(bid == b).sum() for b in ub])
        nbl = len(ub)
        kein = nbl < 20 or not pb["ok"]
        rng = np.random.default_rng(SAAT + 31)
        ix = rng.integers(0, nbl, (ZIEH_BOOT, nbl))
        mm = bm[ix].sum(1) / bn[ix].sum(1)                        # Block-Bootstrap des Tagesmittels
        S("  Blöcke zu %d T: %d (Mindestmaß 20) · S0 = %+.4f σ" % (blk, nbl, S0))
        pg, band_ok, richt = [], True, []
        for g in GEN_TREU:
            v = VC[g]
            pu, pd_ = _p_rang(v["werte"], S0)
            pg.append((pu, pu, pd_))
            lo, hi = np.quantile(mm - v["v"], [0.05, 0.95])
            band_ok &= bool(lo > 0)
            richt.append(np.sign(S0 - v["v"]))
            S("  Generator %s: Versatz %+.4f σ (Streuung %.4f, %d Welten) · S0 gegen Versatz %+.4f σ, Band %+.4f … %+.4f · Rang-p oben %.4f unten %.4f"
              % (g, v["v"], v["sd"], v["welten"], S0 - v["v"], lo, hi, pu, pd_))
        gen_gleich = bool(richt[0] == richt[1])
        P = {"M-A1": MA["P"]["M-A1"], "M-A2": MA["P"]["M-A2"], "M-C": max(x[0] for x in pg)}
        Pg_c = max(x[2] for x in pg)
        g0 = mc_gepoolt(s, zR)
        vz_ok = all(np.sign(g0 - VC[g]["v_gepoolt"]) == np.sign(S0 - VC[g]["v"]) for g in GEN_TREU)
        S("  Auskunft gepoolt (Asset-Tage): %+.4f -> gegen gepoolten Versatz %s" % (g0, " / ".join("%+.4f" % (g0 - VC[g]["v_gepoolt"]) for g in GEN_TREU)))
        Vp = mc_vorbereiten(Z, np.ones(len(Z["tag"]), bool))
        Sp = mc_stat(Vp, Vp["s"], mc_rest(Vp))
        peg_ok = all(np.sign(Sp - VC[g]["v"]) == np.sign(S0 - VC[g]["v"]) for g in GEN_TREU)
        S("  Auskunft Menge mit Peg (%d Asset-Tage): S0 %+.4f -> gegen Versatz %s" % (len(Vp["s"]), Sp, " / ".join("%+.4f" % (Sp - VC[g]["v"]) for g in GEN_TREU)))
        df = pd.DataFrame({"t": V["td"], "seg": V["start"], "s": s, "z": V["z"]})
        df["zR"] = df.z - df.groupby("seg").z.transform("mean")
        gg = df.groupby(["t", "s"]).zR.agg(["mean", "count"]).unstack()
        okp = (gg["count"][1] >= MIN_GRUPPE) & (gg["count"][-1] >= MIN_GRUPPE)
        S2 = float((gg["mean"][1] - gg["mean"][-1])[okp].mean())
        zweit_ok = abs(S2 - S0) < 1e-9
        S("  zweiter Weg der Zahl (pandas): S0 %+.10f gegen %+.10f -> %s" % (S2, S0, "GLEICH" if zweit_ok else "UNGLEICH"))
        S("  beide Generatoren gleiche Richtung: %s" % ("ja" if gen_gleich else "NEIN"))
        S("  Auskünfte (kein Befund):")
        S("    z mit Asset-Mittel (alte Zielgröße, nicht treu §13): S0 %+.4f σ" % mc_stat(V, s))
        for nm, zz_ in (("roh in Pp gegen Tagesmittel", V["ppd"]), ("absolut in Pp (ohne Drift-Abzug)", V["pp"])):
            S("    %-34s: S0 %+.3f Pp, ohne Asset-Mittel %+.3f Pp (ohne synthetischen Versatz)" % (nm, mc_stat(V, s, zz_), mc_stat(V, s, mc_rest(V, zz_))))
        kern = np.isin(V["sym"], list(KERN))
        S("    Kern gepoolt (%d Asset-Tage): Mittel z_R|+ − z_R|− %+.4f (roh)" % (int(kern.sum()), mc_gepoolt(s[kern], zR[kern]) if kern.any() else float("nan")))
        for jahr in (2023, 2024, 2025, 2026):
            a_, b_ = (date(jahr, 1, 1) - TAG0).days - U0, (date(jahr + 1, 1, 1) - TAG0).days - U0
            m_ = np.zeros(len(D0), bool)
            m_[max(0, a_):max(0, min(len(D0), b_))] = True
            S("    Epoche %d: S0 %+.4f σ (%d Tage; Versatz gilt für den ganzen Zeitraum)" % (jahr, np.nanmean(D0[m_]), int(np.isfinite(D0[m_]).sum())))
        K = mc_treue_kenn(V, s, zR)
        S("    Profil verschobene Bahnen z_R (k = 60…379, je 40): " + " ".join("%d:%+.3f" % (k, K["Sb"][k - 60]) for k in range(60, 380, 40)))
        # ------------------------------------------------------------------ Holm und Lesart
        H_ = holm(P)
        Hg = holm({**P, "M-C": Pg_c})["M-C"]
        bed = (band_ok, zweit_ok, vz_ok, peg_ok, gen_gleich)
        if kein:
            u = "KEIN BEFUND (Mindestmaß oder Block auch doppelt zu kurz)"
        elif H_["M-C"] and all(bed):
            u = "TRÄGT"
        elif H_["M-C"]:
            u = ("NICHT TRÄGT — Holm-signifikant, aber Bedingung verfehlt (Band %s, zweiter Weg %s, gepoolt %s, mit Peg %s, Generatoren gleich %s)" % bed)
        elif Hg:
            u = "VERKEHRT (Gegenrichtung Holm-signifikant) -> Ursachenanalyse wie Fall 4"
        elif P["M-C"] < ALPHA:
            u = "ROH AUFFÄLLIG (p < 0,05 ohne Korrektur, nur Auskunft)"
        else:
            u = "TRÄGT NICHT — ausgeschlossen ab %s" % auf_text
        S("")
        S("Holm über die drei p (M-A gemessen 18.11., je Frage das größere p der beiden Generatoren): "
          + " · ".join("%s p %.4f %s" % (q_, P[q_], "SIGNIFIKANT" if H_[q_] else "nicht") for q_ in sorted(P))
          + " · Gegenrichtung M-C p %.4f" % Pg_c)
        S("  M-C  -> %s" % u)
        with open(os.path.join(ABLAGE, "messung_mc_ergebnis.pkl"), "wb") as f:
            pickle.dump(dict(P=P, Pg_c=Pg_c, S0=S0, VC={g: {k: v for k, v in VC[g].items() if k != "werte"} for g in VC}, FA=FA, AU=AU, TP=TP,
                             urteil=u, bed=bed, kein=kein, pg=pg), f)
        status = "beendet"
    except BaseException:
        import traceback
        S("FEHLER im Lauf:\n" + traceback.format_exc())
        raise
    finally:
        S.schreibe()
        with open(marke, "a", encoding="utf-8") as f:
            f.write("Messung M-C %s %s\n" % (status, time.strftime("%Y-%m-%d %H:%M:%S")))


def lesart_ma(P, Pg, ROH, AUF):
    """Vorabfestlegung §5 für M-A allein, Bonferroni 0,05/3 (m = 3 auch für „verkehrt“, Prüfer M2)."""
    erg = {}
    gr = ALPHA / 3
    for q in sorted(P):
        r = ROH[q]
        bed = (r["band_ok"], r["zweit_ok"], r["vz_ok"], r["peg_ok"], r["gen_gleich"])
        if r["kein"]:
            u = "KEIN BEFUND (Mindestmaß oder Block auch doppelt zu kurz)"
        elif P[q] <= gr and all(bed):
            u = "TRÄGT" + ("" if q == "M-A1" else (" — Richtung %s" % ("mehr Umkehr" if r["d_korr"][0] > 0 else "weniger Umkehr (Bruch)")))
        elif P[q] <= gr:
            u = ("NICHT TRÄGT — signifikant, aber Bedingung verfehlt (Band %s, zweiter Weg %s, je Tag %s, mit Peg %s, Generatoren gleich %s)"
                 % bed)
        elif q in Pg and Pg[q] <= gr:
            u = "VERKEHRT (Gegenrichtung signifikant) -> Ursachenanalyse wie Fall 4"
        elif P[q] < ALPHA:
            u = "ROH AUFFÄLLIG (p < 0,05 ohne Korrektur, nur Auskunft, kein Tor 2)"
        else:
            a_ = AUF.get(q)
            u = "TRÄGT NICHT" + ((" — ausgeschlossen ab %s" % a_) if a_ else "")
        erg[q] = u
    return erg


def mc_aufloesung_text():
    """Auflösung M-C (E-180): kleinste Pflanzung mit Fundquote >= 80 % beim Holm-Niveau, gegen den Versatz beider Generatoren."""
    texte = []
    for gen, datei in (("flip", "mc_synthetisch_roh.pkl"), ("markt_echt", "mc_synthetisch_markt_echt_roh.pkl")):
        with open(os.path.join(ABLAGE, datei), "rb") as f:
            M = pickle.load(f)
        ab = np.array([M[w]["null"][3] for w in sorted(M)])
        st = None
        for x in (0.02, 0.05, 0.10):
            a = np.array([M[w]["pflanz_%.2f" % x][3] for w in sorted(M)])
            if np.mean((a - ab.mean()) / ab.std(ddof=1) > 2.128) >= 0.8:
                st = x
                break
        texte.append("%s %s" % (gen, ("%.2f sigma" % st) if st else "über 0,10 sigma"))
    return " / ".join(texte)


# ---------------------------------------------------------------------------------------------------------------- main
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    for x in ("bau", "pruefe", "selbsttest", "synthetisch", "mc_synthetisch", "mc_gepoolt", "nur_ma", "messung", "mc_treu", "messung_mc"):
        ap.add_argument("--" + x, action="store_true")
    ap.add_argument("--welten", type=int, default=200)
    ap.add_argument("--je", type=int, default=60)
    ap.add_argument("--gen", default="block", choices=("block", "spiegel"))
    ap.add_argument("--markt_echt", action="store_true")
    a = ap.parse_args()
    if a.bau:
        bau()
    if a.pruefe:
        pruefe()
    if a.selbsttest:
        selbsttest(nur_ma=a.nur_ma)
    if a.synthetisch:
        synthetisch(a.welten, a.je, a.gen)
    if a.mc_synthetisch:
        mc_synthetisch(a.welten, a.markt_echt)
    if a.mc_gepoolt:
        mc_gepoolt_versatz(100)
    if a.mc_treu:
        mc_treu(a.welten)
    if a.messung:
        messung()
    if a.messung_mc:
        messung("mc")

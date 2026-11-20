"""Trendfilter je Asset — Vorabfestlegung_Trendfilter_je_Asset_19_11.md, FASSUNG 2.1. NUR LESEND (mode=ro).

    python Basisinfos/Spot_Voranalyse_04_10/tg_trendfilter_je_asset.py --reproduktion   # R-R11: E-126 (BTC Teil B, ETH) nachrechnen
    python Basisinfos/Spot_Voranalyse_04_10/tg_trendfilter_je_asset.py --probe          # Rechenwerk gegen bekannte Wahrheit
    python Basisinfos/Spot_Voranalyse_04_10/tg_trendfilter_je_asset.py --vorgriff       # §8.4 Vorgriffsprobe (20 Zustände je Form)
    python Basisinfos/Spot_Voranalyse_04_10/tg_trendfilter_je_asset.py --positiv        # §8.2 Positivkontrolle (Orakel, Kurve L) — kein echtes Ergebnis
    python Basisinfos/Spot_Voranalyse_04_10/tg_trendfilter_je_asset.py --fehlalarm Q1 --welten 20   # §8.3 Zeitmessung / Teil-Lauf
    python Basisinfos/Spot_Voranalyse_04_10/tg_trendfilter_je_asset.py --trocken        # ganze Messung auf Zufallskursen (kein Ergebnis)
    python Basisinfos/Spot_Voranalyse_04_10/tg_trendfilter_je_asset.py --messung        # GENAU EINMAL, nur nach Freigabe (Marke)

AUSLEGUNG, vor dem ersten Lauf festgelegt (19.11.2026; wo die Vorabfestlegung nichts Genaues sagt):
- Zeit: Entscheidung zum Tagesschluss D, Ausführung zum Schluss D+1; der Tagesertrag von Tag i zählt, wenn am Schluss von i−1
  eine Position bestand (wie ma_messung.lauf, E-126). Draußen = Bargeld 0 %. Brutto (Regel 2).
- Entscheidungstage: F1 Monatsletzter (Monatsschluss über dem Mittel der letzten 10, laufender Monat eingeschlossen, wie E-126);
  F2 jeder Tag (Schluss über dem 50-T-Mittel); F3 jeder Sonntag (28-T-Ertrag > 0); B2/B3 = F2/F3 auf BTC (CoinMetrics, EUR).
- Fenster je Wert: ab dem ersten Tag, an dem ALLE Formen der Frage UND der Volatilitätsarm (90 T) einen Zustand haben (gleiche
  Asset-Tage für alle Formen, §4); Kohortenwerte frühestens ab Eintritt; Ende = Reihenende (Einstellung, Tausch, Schnitt) oder
  2026-09-20. Eingestellte Werte bis zum letzten Kurs, der Verlust zählt.
- Hauptgröße: mittlere Tiefe T = Mittel über alle Fenstertage von V/max(V) − 1; r = 1 − T(Regel)/T(Halten).
  Gruppe: R = 1 − Σ w·T(Regel) / Σ w·T(Halten), w = Beobachtungsjahre.
- Block je Wert und Form: erster Abstand ≥ 15 T, bei dem die Autokorrelation der TÄGLICHEN Position unter 0,15 fällt; konstante
  Position → kein Block (KEIN BEFUND). Gruppe: Median der Blöcke ihrer Werte; Blöcke auf dem Kalender (erster bis letzter Tag).
- Nullwelt Einzelwert: die Entscheidungsfolge im Fenster wird zirkulär verschoben, k von einem Block bis J − ein Block (in
  Entscheidungsschritten); F2/B2 in Schritten von 7 Tagen, F3/B3 jede Woche, F1 jeder Monat. Rang = Anteil der Verschiebungen,
  die SCHLECHTER sind; p = (1 + #Verschiebungen ≥ echt) / (N + 1). Holm auf p.
- Nullwelt Gruppe (Hauptweg): gemeinsames u in 200 Schritten (u = (j + ½)/200), k_i = u·J_i auf den Schritt der Form gerundet,
  in [Block, J_i − Block] geklemmt (zu kurze Werte: k_i = J_i/2).
- Zweiter Weg: Block-Bootstrap des Kalenders (Blocklänge der Form, gleiche Blöcke für alle Werte, 1.000 Ziehungen); Tage, deren
  gezogener Quelltag außerhalb des Fensters eines Werts liegt, fallen bei Regel UND Halten heraus (Anteil ausgewiesen). Bei Gruppen
  zusätzlich die gemeinsame Kalenderverschiebung (zirkulär auf dem Kalender, Schritt 7 T) ohne Auffüllen. Weicht ein Rang des
  zweiten Wegs um mehr als 0,10 vom Hauptweg ab, gilt der schlechtere (größeres p).
- Volatilitätsarm: Gewicht min(1, c / σ90) (σ90 = Standardabweichung der Tageserträge über 90 T), c so, dass die mittlere
  Exposition im Fenster gleich dem mittleren Drin-Anteil der Form ist (Halbierung, 60 Schritte).
- X2 (Auskunft): raus, wenn der Schluss 35 % unter dem Hoch seit Einstieg oder 50 % unter dem Einstieg liegt; WIEDEREINSTIEG
  (in §21.3 nicht festgelegt, hier vor dem Lauf): wenn der Schluss 35 % über dem Tief seit Ausstieg liegt.
- Orakel (§8.2): draußen vom Hoch bis zum Tief jedes BESTÄTIGTEN Absturzes der Formstufe (F1: −50 % mit ≥ 183 T Hoch→Tief; sonst
  −30 %), an beiden Enden um L verzögert (F1 5 Monate = 152 T, F2/B2 25 T, F3/B3 21 T); Nullwelt wie die Form (Schritt F1 30 T).
"""
import argparse
import json
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ab_geruest as G  # noqa: E402

ABLAGE = os.path.join("data", "_trendfilter")
MARKE = os.path.join(ABLAGE, "MESSUNG_TRENDFILTER_GELAUFEN.txt")
SELBSTTEST = os.path.join(ABLAGE, "selbsttest_ergebnis.json")
ALPHA = 0.10
FORMEN_Q = {"Q1": ("F1", "F2", "F3"), "Q2": ("F1", "F2", "F3", "B2", "B3"), "Q3": ("F2", "F3", "B2", "B3"),
            "Q4": ("F2", "F3", "B2", "B3"), "Q5": ("F2", "F3", "B2", "B3")}
AUSK_F1 = ("Q3", "Q4", "Q5")                 # F1 dort nur Auskunft
L_ORAKEL = {"F1": 152, "F2": 25, "B2": 25, "F3": 21, "B3": 21}
STUFE = {"F1": 0.5, "F2": 0.3, "F3": 0.3, "B2": 0.3, "B3": 0.3}
SCHRITT_TAGE = {"F1": 30, "F2": 7, "B2": 7, "F3": 7, "B3": 7}   # nur Orakel und Kalenderwege
N_U = 200
N_BOOT = 1000
KOSTEN_SEITE = {"BTC": (0.0028, 0.00405), "ALT": 0.0125}


# ================================================================================================= Zustände
def entscheidungen(px, form):
    """-> pd.Series bool, Index = Entscheidungstage (nur Tage mit gültigem Zustand)."""
    px = px.dropna()
    if form == "F1":
        M = px.resample("ME").last()
        z = (M > M.rolling(10).mean()).where(M.rolling(10).count() == 10)
    elif form == "F2":
        z = (px > px.rolling(50).mean()).where(px.rolling(50).count() == 50)
    elif form == "F3":
        q = px / px.shift(28)
        z = (q > 1).where(q.notna())
        z = z[z.index.dayofweek == 6]
    else:
        raise ValueError(form)
    return z.dropna().astype(bool)


def sigma90(px):
    return px.pct_change(fill_method=None).rolling(90, min_periods=90).std()


class Wert:
    """Ein Asset im Fenster [start, ende]: Erträge, Halten, Entscheidungen je Form (nur die im Fenster wirksamen)."""

    def __init__(self, name, px, formen, btc, start_min=None, ende=None, extra_tag=None):
        px = px.dropna()
        ende = min(ende or px.index[-1], px.index[-1])
        self.name, self.formen = name, list(formen)
        roh = {f: (entscheidungen(btc if f.startswith("B") else px, "F" + f[1]) ) for f in formen}
        s90 = sigma90(px)
        # erster Tag mit Zustand: erste Entscheidung + 1 T; Volatilitätsarm ab erstem σ90 + 1 T
        erst = [z.index[0] + pd.Timedelta(days=1) for z in roh.values() if len(z)] + [s90.first_valid_index() + pd.Timedelta(days=1)]
        if len(erst) < len(formen) + 1:
            self.leer = True
            return
        start = max(erst + [px.index[0]] + ([pd.Timestamp(start_min)] if start_min is not None else []))
        self.leer = start >= ende - pd.Timedelta(days=60)
        if self.leer:
            return
        self.tage = pd.date_range(start, ende)
        p = px.reindex(self.tage).ffill().values
        self.px = pd.Series(p, index=self.tage)
        r = np.r_[0.0, p[1:] / p[:-1] - 1]
        if extra_tag is not None:              # Auskunft Einstellungs-Schranke: ein Tag mit −100 % bzw. −50 % nach dem letzten Kurs
            r = np.r_[r, extra_tag]
            self.tage = self.tage.append(pd.DatetimeIndex([self.tage[-1] + pd.Timedelta(days=1)]))
        self.r = r
        self.n = len(r)
        self.jahre = self.n / 365.25
        self.d, self.welche = {}, {}
        for f, z in roh.items():
            eff = z.index + pd.Timedelta(days=1)
            j = np.searchsorted(eff.values, self.tage.values, side="right") - 1
            j0 = j[0]
            self.d[f] = z.values[j0:j[-1] + 1].astype(float)
            self.welche[f] = j - j0
        s = s90.reindex(self.tage).ffill().values
        self.s90 = s

    def position(self, f, k=0):
        d = self.d[f] if k == 0 else np.roll(self.d[f], k)
        return d[self.welche[f]]


def vol_position(w, ziel_exposition):
    """Gewicht min(1, c/σ90) am Tag D entschieden, ab D+1 gehalten. c per Halbierung auf die Ziel-Exposition."""
    s = np.where(np.isfinite(w.s90) & (w.s90 > 0), w.s90, np.nan)
    s = pd.Series(s).ffill().bfill().values
    # Ausführung am Folgetag: gehalten am Schluss von i = Entscheidung von i−1
    s_h = np.r_[s[0], s[:-1]]

    def expo(c):
        return np.minimum(1.0, c / s_h)

    lo, hi = 0.0, float(np.nanmax(s_h)) * 2
    for _ in range(60):
        mid = (lo + hi) / 2
        if expo(mid).mean() < ziel_exposition:
            lo = mid
        else:
            hi = mid
    return expo((lo + hi) / 2)


def x2_position(w):
    p = w.px.values
    pos = np.empty(len(p))
    drin, einstieg, hoch, tief = True, p[0], p[0], None
    for i in range(len(p)):
        if drin:
            hoch = max(hoch, p[i])
            if p[i] <= 0.65 * hoch or p[i] <= 0.5 * einstieg:
                drin, tief = False, p[i]
        else:
            tief = min(tief, p[i])
            if p[i] >= 1.35 * tief:
                drin, einstieg, hoch = True, p[i], p[i]
        pos[i] = 1.0 if drin else 0.0          # Entscheidung am Schluss i
    pos = np.r_[1.0, pos[:-1]]                  # Ausführung am Schluss i+1
    if len(pos) < w.n:
        pos = np.r_[pos, pos[-1:]]
    return pos


# ================================================================================================= Rechenwerk
def vermoegen(r, P):
    """r: (n,) Tageserträge (r[0] unbenutzt); P: (m, n) gehaltene Position am Schluss jedes Tags. -> V (m, n)."""
    P = np.atleast_2d(P)
    g = 1.0 + r[None, 1:] * P[:, :-1]
    return np.concatenate([np.ones((P.shape[0], 1)), np.cumprod(g, axis=1)], axis=1)


def tiefe(V):
    return (V / np.maximum.accumulate(V, axis=1) - 1).mean(axis=1)


def rueckgang(V):
    return (V / np.maximum.accumulate(V, axis=1) - 1).min(axis=1)


def masse(r, P, maske=None):
    """-> (T, Endvermögen) je Zeile; maske: Tage, die zählen (andere fallen bei Regel UND Halten heraus)."""
    P = np.atleast_2d(P)
    if maske is None:
        V = vermoegen(r, P)
        return tiefe(V), V[:, -1]
    T, E = [], []
    for k in range(P.shape[0]):
        m = maske[k]
        rr = np.where(m, r, 0.0)
        g = 1.0 + rr[1:] * P[k, :-1]
        V = np.r_[1.0, np.cumprod(g)]
        x = (V / np.maximum.accumulate(V) - 1)[m]
        T.append(x.mean() if len(x) else np.nan)
        E.append(V[-1])
    return np.array(T), np.array(E)


def autokorr_block(pos, min_lag=15, max_lag=2000):
    x = np.asarray(pos, float)
    n = len(x)
    if n < 2 * min_lag or x.std() == 0:
        return None
    x = x - x.mean()
    f = np.fft.rfft(x, 2 * n)
    ac = np.fft.irfft(f * np.conj(f))[:n]
    ac = ac / ac[0]
    # pandas.autocorr nutzt Pearson auf überlappenden Stücken; hier die übliche Schätzung (Nenner n) — gegengeprüft in --probe
    for lag in range(min_lag, min(max_lag, n // 2)):
        x1, x2 = x[:-lag], x[lag:]
        c = np.corrcoef(x1, x2)[0, 1] if x1.std() > 0 and x2.std() > 0 else 1.0
        if c < 0.15:
            return lag
    return None


def schritte(f):
    return 7 if f in ("F2", "B2") else 1


def abstand_tage(f):
    return {"F1": 30.44, "F2": 1.0, "B2": 1.0, "F3": 7.0, "B3": 7.0}[f]


def kmin_entscheidungen(f, block):
    return int(np.ceil(block / abstand_tage(f)))


def verschiebungen(J, kmin, step):
    if J - kmin <= kmin:
        return np.array([], int)
    return np.arange(kmin, J - kmin + 1, step)


def p_wert(echt, null):
    null = np.asarray(null)
    null = null[np.isfinite(null)]
    return (1 + np.sum(null >= echt)) / (len(null) + 1), float(np.mean(null < echt)) if len(null) else np.nan, len(null)


def p_paar(echt, null):
    """Gepaart: echt[k] und null[k] auf DENSELBEN Asset-Tagen der Welt k. -> (p, Rang, N)."""
    echt, null = np.asarray(echt), np.asarray(null)
    ok = np.isfinite(echt) & np.isfinite(null)
    e, n = echt[ok], null[ok]
    return (1 + np.sum(n >= e)) / (len(n) + 1), float(np.mean(n < e)) if len(n) else np.nan, len(n)


# ================================================================================================= Einzelwert
def einzel(w, f, mit_zweitem=True, rng=None, nur_haupt=False, ks_ueber=None, mit_abgrenzung=False):
    """-> dict mit r, Endvermögen-Verhältnis, Rängen, Block. ks_ueber: Verschiebungen vorgeben (nur R-R11).
    mit_abgrenzung: Rang der Differenz r(Form) − r(Volatilität), beide Positionen um DIESELBEN k Tage zirkulär verschoben
    (Fassung 2.2, Prüfer F2: die Kopplung Form–Volatilität bleibt, nur die Lage zu den Kursen geht verloren)."""
    P0 = w.position(f)
    H = np.ones_like(P0)
    Th, Eh = masse(w.r, H)
    T0, E0 = masse(w.r, P0)
    r0 = 1 - T0[0] / Th[0]
    out = {"r": r0, "e": E0[0] / Eh[0], "drin": float(P0.mean()), "n": w.n, "J": len(w.d[f])}
    block = autokorr_block(P0)
    out["block"] = block
    out["bloecke"] = (w.n // block) if block else 0
    if not block and ks_ueber is None:
        out["kein_befund"] = "konstante Position oder zu kurz"
        return out
    ks = np.asarray(ks_ueber) if ks_ueber is not None else verschiebungen(len(w.d[f]), kmin_entscheidungen(f, block), schritte(f))
    if len(ks) == 0:
        out["kein_befund"] = "keine Verschiebung möglich"
        return out
    PM = np.stack([w.position(f, k) for k in ks])
    Tn, En = masse(w.r, PM)
    rn, en = 1 - Tn / Th[0], En / Eh[0]
    out["null_r"], out["null_e"], out["null_P"] = rn, en, None
    out["p_r"], out["rang_r"], out["N"] = p_wert(r0, rn)
    out["p_e"], out["rang_e"], _ = p_wert(out["e"], en)
    out["p_r_final"] = out["p_r"]
    if ks_ueber is not None:
        out["null_rg"] = rueckgang(vermoegen(w.r, PM))
    if mit_abgrenzung and 0 < P0.mean() < 1:
        vp = vol_position(w, P0.mean())
        rv0 = 1 - masse(w.r, vp[None, :])[0][0] / Th[0]
        kd = np.arange(block, w.n - block + 1, 7)
        Tf = masse(w.r, np.stack([np.roll(P0, k) for k in kd]))[0]
        Tv = masse(w.r, np.stack([np.roll(vp, k) for k in kd]))[0]
        dn = (1 - Tf / Th[0]) - (1 - Tv / Th[0])
        out["r_vol"] = rv0
        out["abgr_d"] = r0 - rv0
        _p, out["abgr_rang"], _n = p_wert(r0 - rv0, dn)
    if nur_haupt or not mit_zweitem:
        return out
    # zweiter Weg: Block-Bootstrap des Fensters (eigener Kalender), Quelltag immer im Fenster -> kein Herausfallen
    rng = rng or np.random.default_rng(11)
    idx = np.stack([_boot_index(w.n, block, rng) for _ in range(N_BOOT)])
    T, E = masse(w.r, P0[idx])
    rb = 1 - T / Th[0]
    pb, rang_b, _ = p_wert(r0, rb)
    out["p_r_boot"], out["rang_r_boot"] = pb, rang_b
    out["p_r_final"] = max(out["p_r"], pb) if abs(rang_b - out["rang_r"]) > 0.10 else out["p_r"]
    return out


def _boot_index(n, block, rng):
    teile, laenge = [], 0
    while laenge < n:
        s = rng.integers(0, n)
        teile.append((np.arange(s, s + block) % n))
        laenge += block
    return np.concatenate(teile)[:n]


# ================================================================================================= Gruppe
def _kalender(W):
    kal0 = min(w.tage[0] for w in W)
    kal1 = max(w.tage[-1] for w in W)
    return kal0, (kal1 - kal0).days + 1


def _gruppe_paar(W, saetze, quellen):
    """GEPAARTE Kalender-Nullwelt (Fassung 2.2, Prüfer F1/F11). quellen: (K, C) Kalendertag -> Quelltag je Welt, gleich für alle
    Werte. Je Welt k zählen nur die Asset-Tage, deren Quelltag im Fenster des Werts liegt (Maske m_k); ein Tagesertrag zählt nur,
    wenn auch der Vortag zählt (kein Ertrag über eine Lücke). Auf DENSELBEN Tagen werden die echten Positionen (echt) und die
    verschobenen (null) gerechnet, Gewicht = gezählte Jahre. saetze: dict Name -> Liste Positionen je Wert.
    -> dict Name -> (R_echt[K], R_null[K], e_echt[K], e_null[K]), Anteil herausgefallen[K]."""
    kal0, C = _kalender(W)
    K = quellen.shape[0]
    acc = {s: {"ne": np.zeros(K), "nn": np.zeros(K), "le": np.zeros(K), "ln": np.zeros(K)} for s in saetze}
    den, gsum, fehl, ges = np.zeros(K), np.zeros(K), np.zeros(K), 0
    for i, w in enumerate(W):
        o = (w.tage[0] - kal0).days
        q = quellen[:, o:o + w.n] - o
        m = (q >= 0) & (q < w.n)
        mr = m.copy()
        mr[:, 1:] &= m[:, :-1]
        rr = np.where(mr, w.r[None, :], 0.0)
        anz = m.sum(axis=1)
        g = anz / 365.25

        def tief_end(P):
            V = np.concatenate([np.ones((K, 1)), np.cumprod(1 + rr[:, 1:] * P[:, :-1], axis=1)], axis=1)
            t = np.where(m, V / np.maximum.accumulate(V, axis=1) - 1, 0.0).sum(axis=1) / np.maximum(anz, 1)
            return t, np.log(V[:, -1])
        th, lh = tief_end(np.ones((K, w.n)))
        den += g * th
        for s, Ps in saetze.items():
            p = Ps[i]
            te, le = tief_end(np.broadcast_to(p, (K, w.n)))
            tn, ln = tief_end(np.where(m, p[np.clip(q, 0, w.n - 1)], 0.0))
            acc[s]["ne"] += g * te
            acc[s]["nn"] += g * tn
            acc[s]["le"] += g * (le - lh)
            acc[s]["ln"] += g * (ln - lh)
        gsum += g
        fehl += w.n - anz
        ges += w.n
    out = {}
    with np.errstate(invalid="ignore", divide="ignore"):
        for s, a in acc.items():
            out[s] = (1 - a["ne"] / den, 1 - a["nn"] / den, np.exp(a["le"] / gsum), np.exp(a["ln"] / gsum))
    return out, fehl / ges


def _verschiebungs_quellen(C, ks):
    t = np.arange(C)
    return np.stack([(t - k) % C for k in ks])


def _boot_quellen(C, block, n, rng):
    return np.stack([_boot_index(C, block, rng) for _ in range(n)])


def gruppe(werte, f, mit_zweitem=True, rng=None, nur_haupt=False, P_ueber=None, mit_abgrenzung=False):
    """Hauptweg = GEMEINSAME Kalenderverschiebung ohne Auffüllen, GEPAART auf denselben Asset-Tagen (Fassung 2.2: der u-Weg
    zerstört den Gleichlauf der Zustände über die Werte — Rang 0,00 im Trockenlauf ohne Trend; ungepaart war die Nullwelt bei
    ungleich langen Werten schief — Prüfer F1). Zweiter Weg: Block-Bootstrap des Kalenders, ebenfalls gepaart. Auskunft: u-Weg.
    P_ueber: Positionen statt der Form (Orakel)."""
    W = [w for w in werte if not w.leer]
    gew = np.array([w.jahre for w in W])
    Th = np.array([masse(w.r, np.ones(w.n))[0][0] for w in W])
    Eh = np.array([masse(w.r, np.ones(w.n))[1][0] for w in W])
    P0 = P_ueber if P_ueber is not None else [w.position(f) for w in W]
    T0 = np.array([masse(w.r, p)[0][0] for w, p in zip(W, P0)])
    E0 = np.array([masse(w.r, p)[1][0] for w, p in zip(W, P0)])
    R0 = 1 - np.sum(gew * T0) / np.sum(gew * Th)
    with np.errstate(divide="ignore", invalid="ignore"):
        le = np.log(E0) - np.log(Eh)
    e0 = float(np.exp(np.sum(gew * le) / gew.sum()))   # Endvermögen-Verhältnis: gewichtetes geometrisches Mittel
    bl = [autokorr_block(p) for p in P0]
    bl_ok = [b for b in bl if b]
    out = {"R": R0, "e": e0, "n_werte": len(W), "asset_jahre": float(gew.sum()),
           "drin": float(np.average([p.mean() for p in P0], weights=gew)),
           "diff_pp": float(100 * (np.sum(gew * T0) - np.sum(gew * Th)) / gew.sum())}
    if not bl_ok:
        out["kein_befund"] = "keine Blöcke"
        return out
    block = int(np.median(bl_ok))
    kal0, C = _kalender(W)
    out["block"], out["bloecke"] = block, C // block
    saetze = {"form": P0}
    if mit_abgrenzung:
        saetze["vol"] = [vol_position(w, p.mean()) if 0 < p.mean() < 1 else np.full(w.n, p.mean()) for w, p in zip(W, P0)]
        Tv = np.array([masse(w.r, v[None, :])[0][0] for w, v in zip(W, saetze["vol"])])
        out["r_vol"] = 1 - np.sum(gew * Tv) / np.sum(gew * Th)
    ks = np.arange(block, C - block + 1, 7)
    res, ant = _gruppe_paar(W, saetze, _verschiebungs_quellen(C, ks))
    Re, Rn, ee, en = res["form"]
    out["null_r"], out["echt_r_k"], out["anteil_kal_raus"] = Rn, Re, float(np.mean(ant))
    out["p_r"], out["rang_r"], out["N"] = p_paar(Re, Rn)
    out["p_e"], out["rang_e"], _ = p_paar(ee, en)
    out["p_r_final"] = out["p_r"]
    if mit_abgrenzung:
        Ve, Vn, _a, _b = res["vol"]
        out["abgr_d"] = R0 - out["r_vol"]
        _p, out["abgr_rang"], _n = p_paar(Re - Ve, Rn - Vn)
    if nur_haupt or not mit_zweitem:
        return out
    rng = rng or np.random.default_rng(12)
    resb, antb = _gruppe_paar(W, {"form": P0}, _boot_quellen(C, block, N_BOOT, rng))
    Rbe, Rbn, _x, _y = resb["form"]
    pb, rang_b, _ = p_paar(Rbe, Rbn)
    out["p_r_boot"], out["rang_r_boot"], out["anteil_boot_raus"] = pb, rang_b, float(np.mean(antb))
    if abs(rang_b - out["rang_r"]) > 0.10:
        out["p_r_final"] = max(out["p_r"], pb)
    if P_ueber is None:            # Auskunft: u-Weg (je Wert eigene relative Verschiebung)
        us = (np.arange(N_U) + 0.5) / N_U
        Tn = np.zeros((N_U, len(W)))
        for i, w in enumerate(W):
            J = len(w.d[f])
            km = kmin_entscheidungen(f, bl[i] or block)
            st = schritte(f)
            kk = [J // 2 if J < 2 * km + 1 else min(max(int(round(u * J / st)) * st, km), J - km) for u in us]
            Tn[:, i] = masse(w.r, np.stack([w.position(f, k) for k in kk]))[0]
        Ru = 1 - (Tn @ gew) / np.sum(gew * Th)
        out["p_r_u"], out["rang_r_u"], _ = p_wert(R0, Ru)
    return out


# ================================================================================================= Holm
def holm(pw, m, alpha=ALPHA):
    """pw: dict Form -> p (None = nicht gemessen, zählt mit p = 1). -> dict Form -> (verworfen, Schwelle)."""
    items = sorted(((p if p is not None else 1.0), f) for f, p in pw.items())
    items += [(1.0, "_leer%d" % i) for i in range(m - len(items))]
    out, weiter = {}, True
    for i, (p, f) in enumerate(items):
        s = alpha / (m - i)
        ok = weiter and p <= s
        weiter = ok
        out[f] = (ok, s)
    return out


# ================================================================================================= Orakel
def orakel_position(w, f, L):
    stufe = STUFE[f]
    ph = [(h, t) for h, t, d, b in G.zickzack(w.px, stufe) if b and (f != "F1" or (t - h).days >= 183)]
    pos = np.ones(w.n)
    t0 = w.tage[0]
    for h, t in ph:
        a = (h - t0).days + L
        b = (t - t0).days + L
        pos[max(a, 0):max(min(b, w.n), 0)] = 0.0
    return pos, len(ph)


def orakel_einzel(w, f, L, step_tage=None):
    """Orakel als Position (täglich), Nullwelt = zirkuläre Verschiebung um k Tage im Schritt der Form."""
    P0, nph = orakel_position(w, f, L)
    H = np.ones(w.n)
    Th, _ = masse(w.r, H)
    T0, _ = masse(w.r, P0)
    r0 = 1 - T0[0] / Th[0]
    block = autokorr_block(P0) or 15
    st = step_tage or SCHRITT_TAGE[f]
    ks = np.arange(block, w.n - block + 1, st)
    if len(ks) == 0 or nph == 0:
        return {"r": r0, "p": 1.0, "rang": np.nan, "phasen": nph}
    PM = np.stack([np.roll(P0, k) for k in ks])
    Tn, _ = masse(w.r, PM)
    p, rang, _ = p_wert(r0, 1 - Tn / Th[0])
    return {"r": r0, "p": p, "rang": rang, "phasen": nph}


def orakel_gruppe(W, f, L):
    W = [w for w in W if not w.leer]
    P = [orakel_position(w, f, L)[0] for w in W]
    o = gruppe(W, f, nur_haupt=True, P_ueber=P)
    return {"r": o["R"], "p": o.get("p_r", 1.0), "rang": o.get("rang_r", np.nan)}


# ================================================================================================= Daten der Fragen
def fragen_daten(X=None, synth=None, nur=None, mit_f1=True):
    """-> dict Frage -> Liste Wert (Q1–Q3 je ein Wert, Q4/Q5 Gruppen).
    Das Fenster bilden NUR die gemessenen Formen der Frage (Prüfer F8). F1 als Auskunft (Q3–Q5) bekommt eigene Werte mit eigenem,
    späterem Fenster: Schlüssel 'Q3_F1', 'Q4_F1', 'Q5_F1'.
    Q5 endet für einen Wert, der später in Q4 eintritt, am Vortag seines Q4-Eintritts OHNE Verlust (Prüfer F3 — sonst fehlen Q5
    die Aufsteiger). Der Eintritt beruht nur auf Umsätzen bis zum Vortag.
    synth: Funktion (name, px) -> px (Trocken-/Fehlalarm-Welt); BTC wird ebenfalls ersetzt (B2/B3 folgen der Welt)."""
    X = X or G.lade()
    tr = synth or (lambda n, p: p)
    btc = tr("BTC_CM", X["btc_eur"])
    out = {}
    if nur is None or "Q1" in nur:
        out["Q1"] = [Wert("BTC", btc, FORMEN_Q["Q1"], btc)]
    if nur is None or "Q2" in nur:
        out["Q2"] = [Wert("ETH", tr("ETH_CM", X["eth_eur"]), FORMEN_Q["Q2"], btc)]
    Ke = X["Ke"]
    if nur is None or "Q3" in nur:
        sol = tr("SOL", Ke["SOL"])
        out["Q3"] = [Wert("SOL", sol, FORMEN_Q["Q3"], btc)]
        if mit_f1:
            out["Q3_F1"] = [Wert("SOL", sol, ("F1",), btc)]
    koh = X["kohorte"]
    if nur is None or "Q4" in nur:
        px4 = {s: tr(s, Ke[s]) for s in koh.index}
        out["Q4"] = [Wert(s, px4[s], FORMEN_Q["Q4"], btc, start_min=m) for s, m in koh.items()]
        if mit_f1:
            out["Q4_F1"] = [Wert(s, px4[s], ("F1",), btc, start_min=m) for s, m in koh.items()]
    if nur is None or "Q5" in nur:
        q5, q5f1 = [], []
        for s in X["alts"]:
            px = tr(s, Ke[s])
            ende = (koh[s] - pd.Timedelta(days=1)) if s in koh.index else None
            for formen, ziel in ((FORMEN_Q["Q5"], q5), (("F1",), q5f1)):
                if formen == ("F1",) and not mit_f1:
                    continue
                w = Wert(s, px, formen, btc, ende=ende)
                if not w.leer and w.tage[0].day != 1:          # Eintritt am ersten Monatsersten mit Zustand
                    w = Wert(s, px, formen, btc, start_min=w.tage[0] + pd.offsets.MonthBegin(1), ende=ende)
                ziel.append(w)
        out["Q5"] = q5
        if mit_f1:
            out["Q5_F1"] = q5f1
    return out


# ================================================================================================= R-R11 (E-126)
def reproduktion():
    """E-126 Teil B und ETH mit dem NEUEN Rechenwerk: Wert, position, einzel (Verschiebungen wie E-126 vorgegeben: k = 12 … n − 12
    Monate), vermoegen/rueckgang. Daten wie E-126 (ma_messung: CoinMetrics, EZB), Fenster 2017-01-01 bis 2026-09-30."""
    import ma_messung as M
    px = M.in_eur(M.kurse("btc")).loc[:"2026-09-30"]
    w = Wert("BTC", px, ("F1",), px, start_min="2017-01-01", ende=pd.Timestamp("2026-09-30"))
    J = len(w.d["F1"])
    o = einzel(w, "F1", ks_ueber=np.arange(12, J - 11))
    V = vermoegen(w.r, w.position("F1")[None, :])
    H = vermoegen(w.r, np.ones((1, w.n)))
    rg, rgh = rueckgang(V)[0], rueckgang(H)[0]
    rang_rg = float(np.mean(o["null_rg"] < rg))
    pe = M.in_eur(M.kurse("eth")).loc[:"2026-09-30"]
    we = Wert("ETH", pe, ("F1",), pe, start_min="2016-06-01", ende=pd.Timestamp("2026-09-30"))
    Ve = vermoegen(we.r, we.position("F1")[None, :])
    qe = Ve[0, -1] / vermoegen(we.r, np.ones((1, we.n)))[0, -1]
    rge = rueckgang(Ve)[0]
    print("R-R11 E-126 mit dem neuen Rechenwerk (Wert/einzel): BTC Teil B %s bis %s Endvermögen ÷ Halten %.3f · Rückgang %.1f %% "
          "(Halten %.1f %%) · Rang Rückgang %.2f / Endvermögen %.2f aus %d · ETH %.3f · %.1f %%"
          % (w.tage[0].date(), w.tage[-1].date(), o["e"], 100 * rg, 100 * rgh, rang_rg, o["rang_e"], o["N"], qe, 100 * rge))
    ok = (abs(o["e"] - 1.401) <= 0.0015 and abs(100 * rg + 73.0) <= 0.05 and abs(100 * rgh + 83.0) <= 0.05 and abs(rang_rg - 0.80) <= 0.005
          and abs(o["rang_e"] - 0.86) <= 0.005 and o["N"] == 94 and abs(qe - 0.135) <= 0.0015 and abs(100 * rge + 93.6) <= 0.05)
    print("  Soll 1,401 · −73,0 %% · −83,0 %% · 0,80 / 0,86 aus 94 · ETH 0,135 · −93,6 %%: %s" % ("BESTANDEN" if ok else "NICHT BESTANDEN"))
    if not ok:
        sys.exit(1)
    return ok


# ================================================================================================= Probe gegen bekannte Wahrheit
def probe():
    f = []
    idx = pd.date_range("2020-01-01", periods=1200)
    rng = np.random.default_rng(3)
    px = pd.Series(np.exp(np.cumsum(rng.normal(0, 0.03, len(idx)))), index=idx)
    w = Wert("X", px, ("F2", "F3", "F1"), px)
    V = vermoegen(w.r, np.ones((1, w.n)))
    f.append(("Halten = Kursverhältnis", abs(V[0, -1] - w.px.iloc[-1] / w.px.iloc[0]) < 1e-9))
    P = w.position("F2")
    v = 1.0
    for i in range(1, w.n):
        v *= 1 + (w.r[i] if P[i - 1] else 0.0)
    f.append(("Tagesschleife = vermoegen", abs(vermoegen(w.r, P[None, :])[0, -1] - v) < 1e-9))
    D = w.tage[100]
    z = px.loc[:D]
    hand = bool(z.iloc[-1] > z.iloc[-50:].mean())
    f.append(("F2 per Hand, gehalten ab D+1", bool(w.position("F2")[101]) == hand))
    e3 = entscheidungen(px, "F3")
    f.append(("F3 nur sonntags", set(e3.index.dayofweek) == {6}))
    x = np.array([1.0, 2.0, 1.0, 1.5, 3.0])
    f.append(("mittlere Tiefe per Hand", abs(tiefe(x[None, :])[0] - np.mean([0, 0, -0.5, -0.25, 0])) < 1e-12))
    Th = masse(w.r, np.ones(w.n))[0][0]
    f.append(("r Halten = 0, draußen = 1", abs(1 - masse(w.r, np.ones(w.n))[0][0] / Th) < 1e-12
              and abs(1 - masse(w.r, np.zeros(w.n))[0][0] / Th - 1) < 1e-12))
    b = autokorr_block(P)
    s = pd.Series(P)
    soll = next((L for L in range(15, len(P) // 2) if s.autocorr(L) < 0.15), None)
    f.append(("Block = pandas.autocorr", b == soll))
    h = holm({"a": 0.01, "b": 0.04, "c": 0.2}, 3, 0.10)
    f.append(("Holm 0,01/0,04/0,2 -> ja/ja/nein", h["a"][0] and h["b"][0] and not h["c"][0]))
    pw, rg, N = p_wert(0.5, [0.1, 0.6, 0.4, 0.5])
    f.append(("p = (1 + #≥)/(N+1)", abs(pw - 3 / 5) < 1e-12 and abs(rg - 0.5) < 1e-12))
    m = np.ones(w.n, bool)
    m[200:400] = False
    T1, _ = masse(w.r, np.ones((1, w.n)), maske=m[None, :])
    rr = np.where(m, w.r, 0.0)
    Vm = np.r_[1.0, np.cumprod(1 + rr[1:])]
    f.append(("Maske: Tage fallen heraus", abs(T1[0] - (Vm / np.maximum.accumulate(Vm) - 1)[m].mean()) < 1e-12))
    vp = vol_position(w, 0.6)
    f.append(("Volatilitätsarm Exposition 0,60", abs(vp.mean() - 0.6) < 1e-6))
    o, nph = orakel_position(w, "F2", 0)
    ph = [(hh, t) for hh, t, d, bb in G.zickzack(w.px, 0.3) if bb]
    f.append(("Orakel L=0 draußen Hoch..Tief", nph == len(ph) and all(o[(hh - w.tage[0]).days] == 0 and o[(t - w.tage[0]).days] == 1 for hh, t in ph)))
    f.append(("Verschiebung k=0 = echt", np.array_equal(w.position("F2", 0), P)))
    f.append(("Fenster ab Zustand aller Formen", all(w.welche[ff][0] >= 0 for ff in w.formen)))
    # 15 gepaarte Kalender-Nullwelt vektorisiert = Schleife (zwei Werte mit versetztem Fenster, kein Ertrag über eine Lücke)
    px2 = pd.Series(np.exp(np.cumsum(rng.normal(0, 0.03, len(idx)))), index=idx)
    w2 = Wert("Y", px2, ("F2", "F3", "F1"), px, start_min=idx[500])
    W = [w, w2]
    P0 = [xx.position("F2") for xx in W]
    kal0, C = _kalender(W)
    k = 140
    res, _a = _gruppe_paar(W, {"form": P0}, _verschiebungs_quellen(C, [k]))
    Re, Rn = res["form"][0][0], res["form"][1][0]

    def schleife(Pw):
        num = den = 0.0
        for xx, p in zip(W, Pw):
            oo = (xx.tage[0] - kal0).days
            q = (np.arange(xx.n) + oo - k) % C - oo
            mm = (q >= 0) & (q < xx.n)
            pk = p(q, mm) if callable(p) else p
            Vr, Vh, sr, sh = 1.0, 1.0, [], []
            hr = hh_ = 1.0
            for i in range(xx.n):
                if i > 0 and mm[i] and mm[i - 1]:
                    Vr *= 1 + xx.r[i] * pk[i - 1]
                    Vh *= 1 + xx.r[i]
                hr, hh_ = max(hr, Vr), max(hh_, Vh)
                if mm[i]:
                    sr.append(Vr / hr - 1)
                    sh.append(Vh / hh_ - 1)
            num += len(sr) / 365.25 * np.mean(sr)
            den += len(sh) / 365.25 * np.mean(sh)
        return 1 - num / den
    re_s = schleife(P0)
    rn_s = schleife([lambda q, mm, p=p, nn=xx.n: np.where(mm, p[np.clip(q, 0, nn - 1)], 0.0) for p, xx in zip(P0, W)])
    f.append(("gepaarte Kalender-Nullwelt = Schleife", abs(Re - re_s) < 1e-12 and abs(Rn - rn_s) < 1e-12))
    # 16 Q6: alle Teile mit demselben Kurs -> Halten = Kursverhältnis (Prüfer F4)
    f.append(("Q6 Halten = Kursverhältnis (monatlich)", _probe_q6()))
    # 17 Holm-Anhebung: Kandidat unter dem kleinsten beobachteten p
    f.append(("C: kleinste mögliche Schwelle versucht", _schwelle([(0.002, 0.1, 1.0)] * 40 + [(0.5, 0.1, 0.2)] * 960, 1000, 0.0333, 1 / 801) == 1 / 801))
    for name, ok in f:
        print("  %-42s %s" % (name, "OK" if ok else "FEHLER"))
    if not all(ok for _, ok in f):
        sys.exit(1)


def _probe_q6():
    idx = pd.date_range("2019-01-01", G.ENDE)      # Vorlauf, damit am 2021-06-01 alle Formen einen Zustand haben
    rng = np.random.default_rng(8)
    px = pd.Series(np.exp(np.cumsum(rng.normal(0, 0.03, len(idx)))), index=idx)
    ws = {n: Wert(n, px, ("F1", "F2", "F3", "B2", "B3"), px) for n in ("BTC", "ETH", "SOL", "R1", "R2")}
    teile = {"BTC": (0.70, [ws["BTC"]]), "ETH": (0.10, [ws["ETH"]]), "SOL": (0.05, [ws["SOL"]]), "Rest": (0.15, [ws["R1"], ws["R2"]])}
    tage = pd.date_range("2021-06-01", G.ENDE)
    Vh = _q6_lauf(teile, tage, "F2", "monatlich", regel=False)
    return abs(Vh[-1] - px.loc[G.ENDE] / px.loc["2021-06-01"]) < 1e-9


# ================================================================================================= Vorgriffsprobe
def vorgriff():
    X = G.lade()
    rng = np.random.default_rng(5)
    btc = X["btc_eur"]
    gut = ges = 0
    for f in ("F1", "F2", "F3"):
        z = entscheidungen(btc, f)
        for D in rng.choice(z.index[z.index <= G.ENDE], 20, replace=False):
            D = pd.Timestamp(D)
            nur = entscheidungen(btc.loc[:D], f)
            ges += 1
            gut += int(D in nur.index and bool(nur.loc[D]) == bool(z.loc[D]))
    for s in list(X["kohorte"].index[:5]):
        for f in ("F2", "F3"):
            px = X["Ke"][s].dropna()
            z = entscheidungen(px, f)
            for D in rng.choice(z.index, 4, replace=False):
                D = pd.Timestamp(D)
                nur = entscheidungen(px.loc[:D], f)
                ges += 1
                gut += int(bool(nur.loc[D]) == bool(z.loc[D]))
    print("Vorgriffsprobe: %d von %d Zuständen aus Kursen nur bis zum Entscheidungstag gleich — %s" % (gut, ges, "OK" if gut == ges else "FEHLER"))
    print("Kohorte nachgerechnet (eigene Rangbildung nur aus Umsätzen bis zum Vortag, ab_gegenprobe.pruefe_kohorte):")
    import ab_gegenprobe
    ab_gegenprobe.pruefe_kohorte()
    return gut == ges


# ================================================================================================= Positivkontrolle
def positivkontrolle(Q=None, nur=None):
    Q = Q or fragen_daten(nur=nur, mit_f1=False)
    erg = {}
    for q in ("Q1", "Q2", "Q3", "Q4", "Q5"):
        if q not in Q:
            continue
        werte = Q[q]
        m = len(FORMEN_Q[q])
        streng = ALPHA / m
        for f in FORMEN_Q[q]:
            L = L_ORAKEL[f]
            kurve = []
            for LL in sorted({0, L // 2, L, 2 * L}):
                o = orakel_einzel(werte[0], f, LL) if q in ("Q1", "Q2", "Q3") else orakel_gruppe(werte, f, LL)
                kurve.append((LL, o))
            oL = dict(kurve)[L]
            ok = oL["p"] <= streng
            erg[(q, f)] = ok
            kurz = ""
            if q in ("Q1", "Q2", "Q3"):
                ph = [(h, t) for h, t, d, b in G.zickzack(werte[0].px, STUFE[f]) if b and (f != "F1" or (t - h).days >= 183)]
                kurz = " · Abstürze %d, davon kürzer als L %d" % (len(ph), sum((t - h).days <= L for h, t in ph))
            print("  %s %s: Orakel bei L=%d p %.4f (strengste Holm-Stufe %.4f) → %s%s · Kurve %s"
                  % (q, f, L, oL["p"], streng, "entscheidbar" if ok else "NICHT ENTSCHEIDBAR", kurz,
                     " · ".join("L%d: r %.2f p %.3f" % (LL, o["r"], o["p"]) for LL, o in kurve)))
    return erg


# ================================================================================================= Fehlalarm (Tagesvorzeichen-Welt)
def vorzeichen_welt(rng):
    """-> Funktion (name, px) -> px: Log-Erträge jedes Kalendertags bekommen ein zufälliges Vorzeichen, für ALLE Werte dasselbe."""
    tage = pd.date_range("2010-01-01", G.ENDE + pd.Timedelta(days=2))
    zeichen = pd.Series(rng.choice([-1.0, 1.0], len(tage)), index=tage)

    def tr(name, px):
        p = px.dropna()
        lr = np.log(p).diff().fillna(0.0)
        lr = lr * zeichen.reindex(lr.index).values
        neu = pd.Series(np.exp(np.cumsum(lr.values)) * p.iloc[0], index=p.index)
        return neu.reindex(px.index)
    return tr


def _cp_oben(k, n):
    from scipy.stats import beta
    return float(beta.ppf(0.95, k + 1, n - k)) if k < n else 1.0


def _schwelle(pr, n, soll, p_min):
    """§8.3: strengste Schwelle s ≤ soll, bei der die obere 95-%-Grenze der K1-Quote ≤ soll liegt. Kandidaten: beobachtete p ≤ soll
    und die kleinste mögliche Stufe p_min (Rang 1,00). None = auch dort zu hoch -> NICHT ENTSCHEIDBAR."""
    kand = sorted({x[0] for x in pr if x[0] <= soll} | {p_min}, reverse=True)
    for s in kand:
        kk = sum(1 for p_, r_, _g in pr if p_ <= s + 1e-15 and r_ > 0)
        if _cp_oben(kk, n) <= soll:
            return s
    return None


def _eine_welt(args):
    """Eine Tagesvorzeichen-Welt mit festem eigenem Zufallsstart [2026, i] — unabhängig davon, wie die Welten verteilt werden."""
    i, fragen = args
    X = G.lade()
    tr = vorzeichen_welt(np.random.default_rng([2026, i]))
    Q = fragen_daten(X, synth=tr, nur=fragen, mit_f1=False)
    out = {}
    for q in ("Q1", "Q2", "Q3", "Q4", "Q5"):
        if q not in Q:
            continue
        werte = Q[q]
        einzeln = q in ("Q1", "Q2", "Q3")
        for f in FORMEN_Q[q]:
            o = einzel(werte[0], f, nur_haupt=True, mit_abgrenzung=True) if einzeln else gruppe(werte, f, nur_haupt=True, mit_abgrenzung=True)
            haupt = "r" if einzeln else "R"
            out["%s %s" % (q, f)] = {"p": float(o["p_r"]) if "p_r" in o else None, "r": float(o[haupt]),
                                     "rang": float(o["rang_r"]) if "rang_r" in o else None, "N": int(o.get("N", 0)),
                                     "abgr": float(o["abgr_rang"]) if "abgr_rang" in o else None}
    return i, out


def fehlalarm(fragen, welten, schreiben=False, prozesse=1):
    """(b) Tagesvorzeichen-Welt: je Frage und Form Quote K1 (r > 0 und p ≤ α/m), Rangverteilung, Quote Abgrenzung (Rang der
    Differenz ≥ 0,90, Soll ~10 %); dazu (a) verschobene echte Zustände als 'Regel'. Ablage nur mit schreiben (alle Fragen).
    prozesse > 1: die Welten laufen verteilt; jede Welt hat ihren festen Zufallsstart, das Ergebnis hängt nicht davon ab.
    Zwischenstand je 10 Welten in data/_trendfilter/selbsttest_zwischenstand.json (Neustart setzt dort fort)."""
    import multiprocessing as mp
    X = G.lade()
    zwischen = os.path.join(ABLAGE, "selbsttest_zwischenstand.json")
    welt_erg = {}
    if schreiben and os.path.exists(zwischen):
        alt = json.load(open(zwischen, encoding="utf-8"))
        if alt.get("welten") == welten:
            welt_erg = {int(k): v for k, v in alt["erg"].items()}
            print("  Fortsetzung: %d Welten aus dem Zwischenstand" % len(welt_erg))
    offen = [i for i in range(welten) if i not in welt_erg]
    t0 = time.time()
    fertig = 0
    if prozesse > 1:
        pool = mp.Pool(prozesse)
        it = pool.imap_unordered(_eine_welt, [(i, fragen) for i in offen])
    else:
        pool = None
        it = map(_eine_welt, [(i, fragen) for i in offen])
    for i, out in it:
        welt_erg[i] = out
        fertig += 1
        if fertig == 1 or fertig % 10 == 0 or fertig == len(offen):
            print("  Welt %d/%d · %.1f s je Welt (Wanduhr)" % (len(welt_erg), welten, (time.time() - t0) / fertig), flush=True)
            if schreiben:
                json.dump({"welten": welten, "erg": welt_erg}, open(zwischen, "w", encoding="utf-8"))
    if pool:
        pool.close()
        pool.join()
    zaehl = {}
    for i in sorted(welt_erg):
        for key, x in welt_erg[i].items():
            q, f = key.split()
            m = len(FORMEN_Q[q])
            z = zaehl.setdefault((q, f), {"k": 0, "n": 0, "pr": [], "abgr": [], "pmin": 0.0})
            z["n"] += 1
            if x["p"] is not None:
                z["k"] += int(x["r"] > 0 and x["p"] <= ALPHA / m)
                z["pr"].append((x["p"], x["r"], x["rang"]))
                z["pmin"] = max(z["pmin"], 1.0 / (x["N"] + 1))
            if x["abgr"] is not None:
                z["abgr"].append(x["abgr"])
    erg = {}
    for (q, f), z in zaehl.items():
        m = len(FORMEN_Q[q])
        soll = ALPHA / m
        ob = _cp_oben(z["k"], z["n"])
        schwelle = soll if ob <= soll else _schwelle(z["pr"], z["n"], soll, z["pmin"])
        raenge = np.array([x[2] for x in z["pr"]]) if z["pr"] else np.array([np.nan])
        ab = np.array(z["abgr"]) if z["abgr"] else np.array([np.nan])
        erg["%s %s" % (q, f)] = {"treffer": z["k"], "welten": z["n"], "obere_95": ob, "soll": soll, "ok": ob <= soll, "schwelle": schwelle,
                                 "umgekehrt": int(np.sum(raenge <= 0.10)), "rang_mittel": float(np.nanmean(raenge)),
                                 "abgr_quote": float(np.nanmean(ab >= 0.90)), "abgr_n": int(np.sum(np.isfinite(ab)))}
        e = erg["%s %s" % (q, f)]
        print("  %s %s: K1 in %d von %d · obere 95-%%-Grenze %.4f · Soll ≤ %.4f → %s · Rang ≤ 0,10 in %d (Soll ~10 %%) · Rang im Mittel %.2f · "
              "Abgrenzung ≥ 0,90 in %.0f %% (Soll ~10 %%)"
              % (q, f, z["k"], z["n"], ob, soll, "OK" if e["ok"] else ("ZU HOCH, Schwelle p ≤ %s" % schwelle), e["umgekehrt"], e["rang_mittel"],
                 100 * e["abgr_quote"]))
    if schreiben:
        print("(a) verschobene echte Zustände als Regel:")
        fa = fehlalarm_a(fragen_daten(X, mit_f1=False))
        json.dump({"fehlalarm": erg, "fehlalarm_a": fa, "welten": welten, "stand": str(pd.Timestamp.now())},
                  open(SELBSTTEST, "w", encoding="utf-8"), ensure_ascii=False)
        print("Selbsttest abgelegt: %s" % SELBSTTEST)
    return erg


def fehlalarm_a(Q, n_einzel=1000, n_gruppe=100):
    """(a) Eine zufällige zirkuläre Verschiebung der ECHTEN Positionen (Tage, Schritt 7) als 'Regel', geprüft wie die Form —
    Quote K1. Einzelwert 1.000, Gruppe 100 Ziehungen (Rechenzeit; gleiches k in Tagen für alle Werte)."""
    rng = np.random.default_rng(7)
    out = {}
    for q in ("Q1", "Q2", "Q3", "Q4", "Q5"):
        werte = [w for w in Q[q] if not w.leer]
        m = len(FORMEN_Q[q])
        for f in FORMEN_Q[q]:
            k1 = n = 0
            if q in ("Q1", "Q2", "Q3"):
                w = werte[0]
                P0 = w.position(f)
                Th = masse(w.r, np.ones(w.n))[0][0]
                block = autokorr_block(P0)
                if not block:
                    continue
                kd = np.arange(block, w.n - block + 1, 7)
                Tk = masse(w.r, np.stack([np.roll(P0, k) for k in kd]))[0]
                rk = 1 - Tk / Th
                for _ in range(n_einzel):
                    j = rng.integers(len(rk))
                    p, _r, _n = p_wert(rk[j], np.delete(rk, j))
                    k1 += int(rk[j] > 0 and p <= ALPHA / m)
                    n += 1
            else:
                for _ in range(n_gruppe):
                    k = 7 * int(rng.integers(5, 200))
                    P = [np.roll(w.position(f), k) for w in werte]
                    o = gruppe(werte, f, nur_haupt=True, P_ueber=P)
                    k1 += int("p_r" in o and o["R"] > 0 and o["p_r"] <= ALPHA / m)
                    n += 1
            out["%s %s" % (q, f)] = {"treffer": k1, "n": n, "obere_95": _cp_oben(k1, n), "soll": ALPHA / m}
            print("  (a) %s %s: K1 in %d von %d · obere 95-%%-Grenze %.4f · Soll ≤ %.4f" % (q, f, k1, n, _cp_oben(k1, n), ALPHA / m))
    return out


# ================================================================================================= Messung
def urteil(o, ok_pos, ok_fa, holm_ok, abgr_ok):
    """§9 — UMGEKEHRT nur, wenn K1 verfehlt ist (Prüfer F6)."""
    if o.get("kein_befund") or o.get("bloecke", 0) < 20:
        return "KEIN BEFUND"
    if not ok_pos:
        return "NICHT ENTSCHEIDBAR (Positivkontrolle verfehlt)"
    if not ok_fa:
        return "NICHT ENTSCHEIDBAR (Fehlalarm zu hoch, auch bei Rang 1,00)"
    k1 = o["r" if "r" in o else "R"] > 0 and holm_ok
    k2 = o.get("rang_e", 0) >= 0.25
    if not k1 and (o.get("rang_r", 1) <= 0.10 or o.get("rang_e", 1) <= 0.10):
        return "UMGEKEHRT"
    if k1 and k2 and abgr_ok:
        return "BREMSE MIT ZEITPUNKT-INFORMATION"
    if k1 and k2:
        return "BREMSE ÜBER SCHWANKUNG"
    if k1:
        return "SENKT RISIKO, KOSTET ERTRAG"
    return "NICHT TRENNBAR"


def gesperrt(u):
    """§8.2/§9: bei NICHT ENTSCHEIDBAR wird das echte Ergebnis nicht angesehen (Prüfer F5)."""
    return u.startswith("NICHT ENTSCHEIDBAR")


# ================================================================================================= Auskunft je Wert
def auskunft_wert(w, f, P=None):
    P = w.position(f) if P is None else P
    V = vermoegen(w.r, P[None, :])[0]
    H = vermoegen(w.r, np.ones((1, w.n)))[0]
    draussen = P[:-1] == 0
    kum_aus = float(np.prod(1 + w.r[1:][draussen]) - 1) if draussen.any() else 0.0
    wechsel = int(np.sum(P[1:] != P[:-1]))
    px = w.px.reindex(w.tage).ffill().values
    fa = n_aus = 0
    i = 1
    while i < len(P):
        if P[i - 1] == 1 and P[i] == 0:
            j = i
            while j < len(P) and P[j] == 0:
                j += 1
            if j < len(P):
                n_aus += 1
                fa += int(px[j] > px[i])
            i = j
        i += 1
    return {"rg_regel": float(rueckgang(V[None, :])[0]), "rg_halten": float(rueckgang(H[None, :])[0]), "kum_draussen": kum_aus,
            "wechsel": wechsel, "fehlaus": (fa, n_aus)}


def je_absturz(w, f, P):
    """Formstufe: Anteil vermieden, Ausstiegs- und Wiedereinstiegsverspätung je bestätigtem Absturz."""
    out = []
    V = vermoegen(w.r, P[None, :])[0]
    px = w.px.reindex(w.tage).ffill()
    t0 = w.tage[0]
    for h, t, d, b in G.zickzack(px.dropna(), STUFE[f]):
        if not b or (f == "F1" and (t - h).days < 183):
            continue
        ih, it = (h - t0).days, (t - t0).days
        if ih < 0 or it >= w.n:
            continue
        dk = px.iloc[it] / px.iloc[ih] - 1
        dv = V[it] / V[ih] - 1
        aus = next((k for k in range(ih, it + 1) if P[k] == 0), None)
        ein = next((k for k in range(it, w.n) if P[k] == 1), None)
        out.append({"hoch": h, "kurs": dk, "vermieden": 1 - dv / dk if dk else 0.0,
                    "aus_tage": (aus - ih) if aus is not None else None, "ein_tage": (ein - it) if ein is not None else None})
    return out


def netto(w, P, alt):
    """Kosten je Seite abgezogen (BTC 0,28 / 0,405 % = 0,56 / 0,81 % je Runde, Altcoins 1,25 %). -> Endvermögen ÷ Halten je Satz."""
    saetze = KOSTEN_SEITE["BTC"] if not alt else (KOSTEN_SEITE["ALT"],)
    res = []
    for c in saetze:
        V = 1.0 - c if P[0] else 1.0
        for i in range(1, w.n):
            V *= 1 + (w.r[i] if P[i - 1] else 0.0)
            if P[i] != P[i - 1]:
                V *= 1 - c
        res.append(V / ((1 - c) * np.prod(1 + w.r[1:])))
    return res


def breakeven(e_ratio, wechsel):
    """Kostensatz je Wechsel, bei dem die Regel netto gleich Halten wäre; None, wenn sie schon brutto darunter liegt."""
    if wechsel == 0 or e_ratio <= 1:
        return None
    return 1 - (1 / e_ratio) ** (1 / wechsel)


def epochen_r(w, f):
    """Epochen wie ab_geruest.EPOCHEN (E3 ab 2024-01-11, die registrierte Grenze; die .md nennt gerundet 2024-02)."""
    out = {}
    P = w.position(f)
    for ep, a, b in G.EPOCHEN:
        a = pd.Timestamp(a) if a else w.tage[0]
        b = pd.Timestamp(b) if b else w.tage[-1]
        m = (w.tage >= a) & (w.tage <= b)
        if m.sum() < 365:
            continue
        idx = np.where(m)[0]
        rr = w.r[idx].copy()
        rr[0] = 0.0
        out[ep] = 1 - masse(rr, P[idx][None, :])[0][0] / masse(rr, np.ones((1, len(idx))))[0][0]
    return out


def arme(w, f):
    """Vergleichsarme auf denselben Asset-Tagen: fester Mix, Volatilität, X2 -> r je Arm."""
    P = w.position(f)
    Th = masse(w.r, np.ones(w.n))[0][0]
    d = P.mean()
    rmix = 1 - masse(w.r, np.full((1, w.n), d))[0][0] / Th
    vp = vol_position(w, d) if 0 < d < 1 else np.full(w.n, d)
    rvol = 1 - masse(w.r, vp[None, :])[0][0] / Th
    xp = x2_position(w)[:w.n]
    rx2 = 1 - masse(w.r, xp[None, :])[0][0] / Th
    return {"mix": rmix, "vol": rvol, "x2": rx2}


# ================================================================================================= Bestand Q6 (Auskunft)
def _q6_lauf(teile, tage, f, ausgleich, regel):
    """teile: dict Teil -> (Gewicht, Liste Wert). Je Wert Tageswachstum 1 + r·Position(Vortag) (Halten: 1 + r).
    monatlich: am Monatsersten NACH dem Wachstum des Tages auf die Gewichte zurückgesetzt (Prüfer F4), lebende Werte eines Teils
    gleich gewichtet. drift: nur am ersten Tag gesetzt; ein Wert, der endet, wird Bargeld; neue Kohortenwerte kommen NICHT hinzu
    (offen gelegt, Prüfer F14)."""
    wachs = {}
    for g, (wt, ws) in teile.items():
        spalten = {}
        for w in ws:
            if w.leer:
                continue
            ff = f if f in w.d else ("F" + f[1])
            P = w.position(ff) if regel else np.ones(w.n)
            spalten[w.name] = pd.Series(np.r_[1.0, 1 + w.r[1:] * P[:-1]], index=w.tage[:w.n]).reindex(tage)
        wachs[g] = (wt, pd.DataFrame(spalten, index=tage))
    stand, V, out = None, 1.0, []
    for i, t in enumerate(tage):
        if i > 0:
            for g, (wt, D) in wachs.items():
                for c in list(stand[g]):
                    if c == "_bar":
                        continue
                    x = D.at[t, c]
                    if pd.isna(x):
                        stand[g]["_bar"] = stand[g].get("_bar", 0.0) + stand[g].pop(c)
                    else:
                        stand[g][c] *= x
            V = sum(sum(d.values()) for d in stand.values())
        if i == 0 or (ausgleich == "monatlich" and t.day == 1):
            stand = {}
            for g, (wt, D) in wachs.items():
                leb = [c for c in D.columns if pd.notna(D.at[t, c])]
                stand[g] = {c: wt * V / len(leb) for c in leb} if leb else {"_bar": wt * V}
        out.append(V)
    return np.array(out)


def bestand_q6(Q):
    tage = pd.date_range("2021-06-01", G.ENDE)
    erg = []
    for rest_name, rq in (("Rest = Q4 ohne ETH/SOL", "Q4"), ("Rest = Q5", "Q5")):
        for form in ("F1", "F2", "F3"):
            for steuer in (("eigen", "BTC") if form != "F1" else ("eigen",)):
                fb = form if steuer == "eigen" else "B" + form[1]
                sol = Q["Q3_F1" if form == "F1" else "Q3"]
                rest = [w for w in Q[rq + ("_F1" if form == "F1" else "")] if not w.leer and w.name not in ("ETH", "SOL")]
                teile = {"BTC": (0.70, Q["Q1"]), "ETH": (0.10, Q["Q2"]), "SOL": (0.05, sol), "Rest": (0.15, rest)}
                for ausg in ("monatlich", "drift"):
                    Vr = _q6_lauf(teile, tage, fb, ausg, True)
                    Vh = _q6_lauf(teile, tage, fb, ausg, False)
                    Tr = (Vr / np.maximum.accumulate(Vr) - 1).mean()
                    Th = (Vh / np.maximum.accumulate(Vh) - 1).mean()
                    erg.append((rest_name, form, steuer, fb, ausg, 1 - Tr / Th, 100 * (Tr - Th), Vr[-1] / Vh[-1],
                                float((Vr / np.maximum.accumulate(Vr) - 1).min()), float((Vh / np.maximum.accumulate(Vh) - 1).min())))
    return erg


# ================================================================================================= Messung
def lies_selbsttest():
    if not os.path.exists(SELBSTTEST):
        return None
    return json.load(open(SELBSTTEST, encoding="utf-8"))


def messung(trocken=False):
    st = lies_selbsttest()
    if not trocken:
        if os.path.exists(MARKE):
            print("Die Messung ist schon gelaufen oder wurde begonnen (%s). Nie ein zweites Mal." % MARKE)
            sys.exit(3)
        if st is None or st.get("welten", 0) < 1000 or "fehlalarm_a" not in st:
            print("Kein vollständiger Selbsttest (%s: 1.000 Welten und Teil (a)) — die Messung läuft erst danach." % SELBSTTEST)
            sys.exit(4)
        reproduktion()
        open(MARKE, "w", encoding="utf-8").write("Messung Trendfilter BEGONNEN %s. NIE ein zweites Mal --messung.\n" % pd.Timestamp.now())
    X = G.lade()
    synth = None
    if trocken:
        synth = vorzeichen_welt(np.random.default_rng(99))
        print("TROCKENLAUF in einer Tagesvorzeichen-Welt — KEIN Ergebnis")
    tr = synth or (lambda n, p: p)
    Q = fragen_daten(X, synth=synth)
    print("\nPOSITIVKONTROLLE (Orakel)")
    pos = positivkontrolle(Q)
    erg, sperre_f = {}, set()
    for q in ("Q1", "Q2", "Q3", "Q4", "Q5"):
        werte = Q[q]
        einzeln = q in ("Q1", "Q2", "Q3")
        m = len(FORMEN_Q[q])
        haupt = "r" if einzeln else "R"
        print("\n" + "=" * 24 + " %s %s " % (q, werte[0].name if einzeln else "Gruppe (%d Werte)" % sum(not w.leer for w in werte)) + "=" * 24)
        if einzeln:
            print("Fenster %s bis %s · %.1f Jahre" % (werte[0].tage[0].date(), werte[0].tage[-1].date(), werte[0].jahre))
        res = {f: (einzel(werte[0], f, mit_abgrenzung=True) if einzeln else gruppe(werte, f, mit_abgrenzung=True)) for f in FORMEN_Q[q]}
        pw = {f: res[f].get("p_r_final") for f in FORMEN_Q[q] if not res[f].get("kein_befund") and res[f].get("bloecke", 0) >= 20}
        h = holm(pw, m)
        erg[q] = {}
        for f in FORMEN_Q[q]:
            o = res[f]
            fa_ok, fa_txt = True, "Selbsttest fehlt"
            x = (st or {}).get("fehlalarm", {}).get("%s %s" % (q, f))
            hk = h.get(f, (False, 0.0))
            if x:
                fa_ok = x["ok"] or x["schwelle"] is not None
                fa_txt = "%d/%d, obere Grenze %.4f%s" % (x["treffer"], x["welten"], x["obere_95"],
                                                       "" if x["ok"] else " — Schwelle angehoben auf p ≤ %s" % x["schwelle"])
                if not x["ok"] and x["schwelle"] is not None:
                    hk = (hk[0] and o.get("p_r_final", 1.0) <= x["schwelle"], hk[1])
            sperre = None
            if f == "F1" and einzeln:
                ph = [(hh, tt) for hh, tt, d, b in G.zickzack(werte[0].px, 0.5) if b and (tt - hh).days >= 183]
                sperre = len(ph) >= 3
            abgr_ok = o.get("abgr_rang", 0.0) >= 0.90
            if sperre is False:
                u = "NICHT ENTSCHEIDBAR (Sperre Phasen: < 3 abgeschlossene −50 %-Abstürze ≥ 183 T)"
            else:
                u = urteil(o, pos.get((q, f), False), fa_ok, hk[0], abgr_ok)
            erg[q][f] = {"urteil": u}
            print("  %s: Block %s T, %s Blöcke · Positivkontrolle %s · Fehlalarm %s%s"
                  % (f, o.get("block"), o.get("bloecke"), "bestanden" if pos.get((q, f)) else "NICHT bestanden", fa_txt,
                     " · Sperre Phasen %s" % ("erfüllt" if sperre else "verfehlt") if sperre is not None else ""))
            if gesperrt(u):
                sperre_f.add((q, f))
                print("      ⇒ %s — Ergebnis nicht angesehen" % u)
                continue
            erg[q][f].update({k: v for k, v in o.items() if not isinstance(v, np.ndarray)})
            zeile = "      %s %.3f · Endvermögen ÷ Halten %.3f · drin %.0f %%" % (haupt, o[haupt], o["e"], 100 * o["drin"])
            if "p_r" in o:
                zeile += " · Rang %.2f (%s Bootstrap %s) · p %.4f → final %.4f · Holm-Schwelle %.4f %s · Rang Endvermögen %.2f" % (
                    o["rang_r"], "u-Weg %.2f ·" % o["rang_r_u"] if "rang_r_u" in o else "", "%.2f" % o.get("rang_r_boot", np.nan),
                    o["p_r"], o["p_r_final"], hk[1], "verworfen" if hk[0] else "nicht verworfen", o["rang_e"])
            print(zeile)
            if "abgr_rang" in o:
                print("      Abgrenzung: %s(Volatilität) %.3f · Differenz %+.3f · Rang der Differenz (Form und Volatilität gemeinsam verschoben) %.2f"
                      % (haupt, o["r_vol"], o["abgr_d"], o["abgr_rang"]))
            if not einzeln and "anteil_kal_raus" in o:
                print("      herausgefallene Asset-Tage: Kalender %.0f %% · Bootstrap %.0f %% · mittlere Tiefe Regel − Halten %+.1f Pp · %.0f Asset-Jahre"
                      % (100 * o["anteil_kal_raus"], 100 * o.get("anteil_boot_raus", np.nan), o["diff_pp"], o["asset_jahre"]))
            print("      ⇒ %s" % u)
            if u == "UMGEKEHRT" and x:
                # Selbsttest 20.11. (Vorabfestlegung §16): ohne jeden Trend liegt der Rang von r je Form in 9–32 % der Welten ≤ 0,10 —
                # UMGEKEHRT heißt „schlechter als ein zufälliger Zeitpunkt“, nicht „der Markt läuft gegen den Trend“.
                print("      ⚠️ Lesart: in der Tagesvorzeichen-Welt (kein Trend) lag der Rang von %s bei dieser Form in %d von %d Welten "
                      "(%.0f %%) ≤ 0,10 — ein UMGEKEHRT kommt auch ohne Trend vor; der Rang des Endvermögens ist dort nicht geeicht"
                      % (haupt, x["umgekehrt"], x["welten"], 100 * x["umgekehrt"] / x["welten"]))
            if einzeln:
                w = werte[0]
                a = auskunft_wert(w, f)
                ar = arme(w, f)
                print("      Auskunft: fester Mix r %.3f · Volatilität r %.3f · X2 r %.3f · größter Rückgang %.1f %% (Halten %.1f %%) · "
                      "Halten in den Draußen-Tagen %+.0f %% · Wechsel %d · Fehlausstiege %d von %d"
                      % (ar["mix"], ar["vol"], ar["x2"], 100 * a["rg_regel"], 100 * a["rg_halten"], 100 * a["kum_draussen"], a["wechsel"],
                         a["fehlaus"][0], a["fehlaus"][1]))
                ja = je_absturz(w, f, w.position(f))
                if ja:
                    o0 = orakel_einzel(w, f, 0)
                    print("      Abstürze der Formstufe (%d)%s: " % (len(ja), "" if o0["p"] <= ALPHA / m else " — Orakel L=0 erfüllt es NICHT, nur Auskunft")
                          + " · ".join("%s %.0f %% verm. %.0f %% (%s, %s)" % (str(x["hoch"].date())[:7], 100 * x["kurs"], 100 * x["vermieden"],
                                                                         "nie draußen" if x["aus_tage"] is None else "aus +%d T" % x["aus_tage"],
                                                                         "kein Wiedereinstieg" if x["ein_tage"] is None else "ein +%d T" % x["ein_tage"])
                                       for x in ja))
                be = breakeven(o["e"], a["wechsel"])
                print("      Epochen r: %s · netto Endvermögen ÷ Halten %s · Breakeven je Wechsel %s" % (
                    " · ".join("%s %.3f" % kv for kv in epochen_r(w, f).items()) or "—",
                    " / ".join("%.3f" % x for x in netto(w, w.position(f), alt=(q != "Q1"))),
                    "%.2f %%" % (100 * be) if be is not None else "keiner (brutto schon unter Halten)"))
    # ---- F1 als Auskunft (Q3–Q5)
    print("\nAUSKUNFT F1 (10-Monats-Linie) in Q3–Q5 — kein Kriterium, eigenes späteres Fenster:")
    for q in ("Q3", "Q4", "Q5"):
        ws = Q[q + "_F1"]
        o = einzel(ws[0], "F1", mit_zweitem=False) if q == "Q3" else gruppe(ws, "F1", mit_zweitem=False)
        hk_ = "r" if q == "Q3" else "R"
        print("  %s F1: %s %.3f · Endvermögen ÷ Halten %.3f · Rang %s · %s Blöcke%s" % (
            q, hk_, o[hk_], o["e"], "%.2f" % o["rang_r"] if "rang_r" in o else "—", o.get("bloecke"),
            " (KEIN BEFUND, < 20)" if o.get("bloecke", 0) < 20 else ""))
    # ---- Q1 F1 Teile A/B (E-126) und Q2 zweiter Weg Binance USD
    if ("Q1", "F1") not in sperre_f:
        print("AUSKUNFT Q1 F1 Teile A/B wie E-126:")
        for teil, (s, e) in {"A": ("2011-05-01", "2016-12-31"), "B": ("2017-01-01", "2026-09-20")}.items():
            b_ = tr("BTC_CM", X["btc_eur"])
            w = Wert("BTC-" + teil, b_, ("F1",), b_, start_min=s, ende=pd.Timestamp(e))
            o = einzel(w, "F1", mit_zweitem=False)
            print("  Teil %s: r %.3f · Endverm. ÷ Halten %.3f · Rang r %s · Rang Endverm. %s" % (
                teil, o["r"], o["e"], "%.2f" % o["rang_r"] if "rang_r" in o else "—", "%.2f" % o["rang_e"] if "rang_e" in o else "—"))
    print("AUSKUNFT Q2 zweiter Weg (ETH Binance USD ab 2017-08, BTC-Zustand aus CoinMetrics USD):")
    wb = Wert("ETH-USD", tr("ETH_BIN", X["Kc"]["ETH"]), FORMEN_Q["Q2"], tr("BTC_CM", X["btc_usd"]))
    for f in FORMEN_Q["Q2"]:
        if ("Q2", f) in sperre_f:
            print("  %s: nicht angesehen (Q2 %s nicht entscheidbar)" % (f, f))
            continue
        o = einzel(wb, f, mit_zweitem=False)
        print("  %s: r %.3f · Rang r %s · Endverm. %.3f" % (f, o["r"], "%.2f" % o["rang_r"] if "rang_r" in o else "—", o["e"]))
    print("AUSKUNFT Einstellungs-Schranke (Q4/Q5): eingestellte Werte bekommen nach dem letzten Kurs einen Tag mit −100 %% bzw. −50 %%. "
          "Die mittlere Tiefe ändert sich dadurch nur um etwa 1/n je Wert (Prüfer F12) — das Endvermögen zeigt die Schranke:")
    for q in ("Q4", "Q5"):
        n_ein = [w for w in Q[q] if not w.leer and X["ende"].get(w.name, (None, ""))[1] == "eingestellt" and w.tage[-1] >= X["ende"][w.name][0]]
        for f in FORMEN_Q[q]:
            if (q, f) in sperre_f:
                continue
            drauss = sum(1 for w in n_ein if w.position(f)[-1] == 0)
            for sch in (-1.0, -0.5):
                ws = []
                for w in Q[q]:
                    if w.leer:
                        continue
                    if w in n_ein:
                        ws.append(Wert(w.name, tr(w.name, X["Ke"][w.name]), w.formen, tr("BTC_CM", X["btc_eur"]), start_min=w.tage[0], extra_tag=sch))
                    else:
                        ws.append(w)
                o = gruppe(ws, f, mit_zweitem=False)
                print("  %s %s Schranke %.0f %%: R %.3f · Rang %.2f · Endvermögen ÷ Halten %.3f" % (q, f, 100 * sch, o["R"], o.get("rang_r", np.nan), o["e"]))
            print("  %s %s: eingestellt im Fenster %d, davon am Ende draußen %d" % (q, f, len(n_ein), drauss))
    print("AUSKUNFT Grundgesamtheit NB (398): nicht berechenbar — die Betriebskopie am NB trägt 500 Tage, Kohorten-Eintritte brauchen 730 T "
          "Kurs und Umsatzränge seit 2018; offen gelegt, nicht gerechnet.")
    print("\nAUSKUNFT Q6 dein Bestand 70 / 10 / 5 / 15 (ab 2021-06; eine lange Phase, kein Urteil; nur Formen, die bei BTC (Q1) nicht gesperrt sind):")
    q6 = bestand_q6(Q)
    for rn, form, steuer, fb, ausg, r6, dpp, e6, rg_r, rg_h in q6:
        sperr = ("Q1", form) in sperre_f
        if sperr:
            continue
        print("  %-24s %s %-5s %-9s r %.3f (mittlere Tiefe %+.1f Pp) · Endverm. ÷ Halten %.3f · größter Rückgang %.1f %% (Halten %.1f %%)"
              % (rn, form, steuer, ausg, r6, dpp, e6, 100 * rg_r, 100 * rg_h))
    print("\nZUSAMMENFASSUNG")
    for q, d in erg.items():
        print("  %s: " % q + " · ".join("%s %s" % (f, x["urteil"]) for f, x in d.items()))
    if trocken:
        return erg
    pd.to_pickle({"erg": erg, "q6": q6}, os.path.join(ABLAGE, "messung_ergebnis.pkl"))
    open(MARKE, "w", encoding="utf-8").write("Messung Trendfilter GELAUFEN %s. NIE ein zweites Mal --messung.\n" % pd.Timestamp.now())
    return erg


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--reproduktion", action="store_true")
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--vorgriff", action="store_true")
    ap.add_argument("--positiv", action="store_true")
    ap.add_argument("--fehlalarm", nargs="*")
    ap.add_argument("--welten", type=int, default=20)
    ap.add_argument("--schreiben", action="store_true")
    ap.add_argument("--prozesse", type=int, default=1)
    ap.add_argument("--trocken", action="store_true")
    ap.add_argument("--messung", action="store_true")
    a = ap.parse_args()
    os.makedirs(ABLAGE, exist_ok=True)
    if a.probe:
        probe()
    if a.reproduktion:
        reproduktion()
    if a.vorgriff:
        vorgriff()
    if a.positiv:
        print("Positivkontrolle auf echten Kursen: es wird nur das ORAKEL gezeigt, keine Form.")
        positivkontrolle()
    if a.fehlalarm is not None:
        if a.schreiben and a.fehlalarm:
            print("--schreiben nur mit allen Fragen (ohne Liste)")
            sys.exit(2)
        fehlalarm(a.fehlalarm or None, a.welten, schreiben=a.schreiben, prozesse=a.prozesse)
    if a.trocken:
        messung(trocken=True)
    if a.messung:
        messung()

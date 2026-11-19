"""Aufteilung BTC zu Altcoins — Fragen A/B/C (Vorabfestlegung_Aufteilung_BTC_Alts_19_11.md, Fassung 1.1). NUR LESEND.

    python Basisinfos/Spot_Voranalyse_04_10/ab_aufteilung.py --reproduktion     # R-R11: D1 nachrechnen (USD, dann EUR)
    python Basisinfos/Spot_Voranalyse_04_10/ab_aufteilung.py --probe            # Rechenwerk gegen bekannte Wahrheit (synthetisch)
    python Basisinfos/Spot_Voranalyse_04_10/ab_aufteilung.py --messung          # GENAU EINMAL, nur nach Freigabe (Marke)

AUSLEGUNG, vor dem ersten Lauf festgelegt (19.11.2026, im Plan nicht genau bestimmt):
- Rechenwerk wie D1 (`d_kern_teilverkauf.d1`): Kauf zum Tagesschluss; Sparplan = 1 Einheit am Starttag und an jedem Monatsersten;
  Bestand = 1 Einheit am Starttag. Ausgleich jährlich an Tag 365, 730 … nach dem Start (nach dem Kauf des Tages), monatlich an
  jedem Monatsersten nach dem Start, nie = nie. Brutto, keine Gebühren (Regel 2).
- Ziel je Ausgleich und je Kauf: w BTC, (1 − w) Alt-Teil mit den Alt-Gewichten DIESES Tages (neue Mitglieder kommen so beim
  nächsten Kauf/Ausgleich hinzu). Bei 'nie' bleiben die Mitglieder des Starttags fest (auch für die Sparplan-Käufe).
- Endet eine Reihe (eingestellt, Sprung, Tausch, Datenende), wird der Wert zum letzten Kurs Bargeld (0 %) bis zum nächsten Ausgleich.
- Größter Rückgang: Sparplan auf Vermögen ÷ eingezahlt (wie D1), Bestand auf das Vermögen.
- C: kleinstes w auf 1 %-Schritten (0 … 100 %), ab dem alle größeren die Schranke erfüllen — keine vorgegebenen Prüfwerte
  (Nutzer 19.11.); dazu die Stelle, an der das nächstkleinere w scheitert.
- Absturz-Bedingung (B, C): BTC-Abstürze −50 % (Zickzack auf BTC in EUR, auch der laufende) mit Hoch ≥ Start; je Absturz
  Rückgang der Mischung = min(V[Hoch..Tief]) ÷ V[Hoch] − 1; Bedingung: Median über die Starts ≥ BTC-Rückgang − 5 Pp.
- Bootstrap (nur Auskunft zu A): nur Sparplan, jährlich, gepaarte Differenz zu w*, Blöcke über den Kalender (alle Werte gemeinsam).
"""
import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ab_geruest as G  # noqa: E402

ABLAGE = os.path.join("data", "_aufteilung")
MARKE = os.path.join(ABLAGE, "MESSUNG_AUFTEILUNG_GELAUFEN.txt")
D1_STARTS = [pd.Timestamp(x) for x in ("2020-10-01", "2021-01-01", "2022-01-01", "2023-01-01", "2024-01-11")]
RASTER = [i / 10 for i in range(11)]
# C sucht das kleinste Verhältnis SELBST (Nutzer 19.11.: „40 oder 50 war ein Beispiel … das Kleinste sinnvolle Verhältnis finden und
# keine Vorgaben messen“) — auf 1 %-Schritten, keine vorgegebenen Prüfwerte. Das 10 %-Raster bleibt nur für Tabellen und A.
FEIN = [i / 100 for i in range(101)]
SCHRANKE = 0.05
AUSK_SCHRANKEN = (0.03, 0.10)
KOSTEN_SEITE = {"BTC": 0.0028, "ALT": 0.0125}  # Anwendungszeile: BTC 0,56 % je Runde, Altcoins 1,25 % je Seite


# ------------------------------------------------------------------------------------------------ Rechenwerk
def simuliere(P, alt_gew, w_liste, start, ende, rahmen="sparplan", ausgleich="jaehrlich", btc="BTC", abziehen_btc=None):
    """abziehen_btc: None = brutto (Kosten nur gezählt); sonst Kostensatz BTC je Seite (0,0028 oder 0,00405), Altcoins 0,0125 —
    die Kosten werden bei jedem Ausgleich vom Vermögen ABGEZOGEN (Anwendungszeile netto, nachgelagert, Regel 2)."""
    """P: DataFrame Kurse (Tagesindex, NaN außerhalb der Lebensdauer). alt_gew(t) -> dict Symbol -> Gewicht im Alt-Teil (Summe 1).
    -> (V: DataFrame Tage × w, ein: Series eingezahlt)."""
    idx = pd.date_range(start, ende)
    Pa = P.reindex(idx)
    syms = list(Pa.columns)
    ib = syms.index(btc)
    A = Pa.values
    W = np.array(w_liste, dtype=float)
    u = np.zeros((len(W), len(syms)))
    bar = np.zeros(len(W))
    fest = alt_gew(idx[0]) if ausgleich == "nie" else None
    out = np.empty((len(idx), len(W)))
    kosten = np.zeros(len(W))
    ein, eins = 0.0, np.empty(len(idx))
    letzt = np.where(np.isnan(A[0]), 0.0, A[0])

    def ziel(t, p):
        g = fest if fest is not None else alt_gew(t)
        z = np.zeros((len(W), len(syms)))
        z[:, ib] = W
        lebt = {s: v for s, v in g.items() if s in syms and not np.isnan(p[syms.index(s)])}
        tot = sum(lebt.values())
        if tot > 0:
            for s, v in lebt.items():
                z[:, syms.index(s)] += (1 - W) * v / tot
        else:
            z[:, ib] = 1.0
        return z

    for i, t in enumerate(idx):
        p = A[i]
        weg = np.isnan(p) & (u.sum(axis=0) > 0)
        if weg.any():
            bar += (u[:, weg] * letzt[weg]).sum(axis=1)
            u[:, weg] = 0.0
        pp = np.where(np.isnan(p), 0.0, p)
        kauf = (i == 0) or (rahmen == "sparplan" and t.day == 1)
        if kauf:
            ein += 1.0
            z = ziel(t, p)
            with np.errstate(divide="ignore", invalid="ignore"):
                u += np.where(pp > 0, z / pp, 0.0)
        reset = (ausgleich == "jaehrlich" and i > 0 and i % 365 == 0) or (ausgleich == "monatlich" and i > 0 and t.day == 1)
        if reset:
            alt_w = u * pp
            V = alt_w.sum(axis=1) + bar
            z = ziel(t, p)
            with np.errstate(divide="ignore", invalid="ignore"):
                u = np.where(pp > 0, z * V[:, None] / pp, 0.0)
            d = np.abs(u * pp - alt_w)                      # Umsatz je Wert (Bargeld aus Reihenenden geht als Kauf mit ein)
            kb = KOSTEN_SEITE["BTC"] if abziehen_btc is None else abziehen_btc
            c = d[:, ib] * kb + (d.sum(axis=1) - d[:, ib]) * KOSTEN_SEITE["ALT"]
            kosten += c
            if abziehen_btc is not None:
                u = u * ((V - c) / V)[:, None]
            bar = np.zeros(len(W))
        out[i] = (u * pp).sum(axis=1) + bar
        eins[i] = ein
        letzt = np.where(np.isnan(p), letzt, p)
    simuliere.kosten = kosten  # Anwendungszeile (nicht abgezogen, Regel 2)
    return pd.DataFrame(out, index=idx, columns=w_liste), pd.Series(eins, index=idx)


def rueckgang(v, ein=None):
    x = np.asarray(v) / (np.asarray(ein) if ein is not None else 1.0)
    if not np.all(np.isfinite(x)) or (x <= 0).any():
        raise ValueError("Vermögen nicht endlich oder <= 0 (%d Tage) — Datenfehler, kein Ergebnis" % int((~np.isfinite(x) | (x <= 0)).sum()))
    return float((x / np.maximum.accumulate(x) - 1).min())


# ------------------------------------------------------------------------------------------------ R-R11 D1
def reproduktion():
    X = G.lade()
    for waehr in ("USD", "EUR"):
        if waehr == "USD":
            P = pd.DataFrame({"BTC": X["btc_usd"], "ETH": X["eth_usd"], "SOL": X["Kc"]["SOL"]})
        else:
            P = pd.DataFrame({"BTC": X["btc_eur"], "ETH": X["eth_eur"], "SOL": X["Ke"]["SOL"]})
        P = P.loc[:G.ENDE]
        v2 = lambda t: {"ETH": 2 / 3, "SOL": 1 / 3}  # noqa: E731  (V2 70/20/10: Alt-Teil 20:10)
        q, rg, rg0, q_r0_2021 = [], [], [], None
        for st in D1_STARTS:
            V, ein = simuliere(P, v2, [1.0, 0.7], st, G.ENDE, "sparplan", "jaehrlich")
            q.append(V[0.7].iloc[-1] / V[1.0].iloc[-1])
            rg.append(rueckgang(V[0.7], ein))
            rg0.append(rueckgang(V[1.0], ein))
            if st == pd.Timestamp("2021-01-01"):
                V0, _ = simuliere(P, v2, [1.0, 0.7], st, G.ENDE, "sparplan", "nie")
                q_r0_2021 = V0[0.7].iloc[-1] / V0[1.0].iloc[-1]
        med, mrg, mrg0 = float(np.median(q)), float(np.median(rg)), float(np.median(rg0))
        print("D1 V2 R2 in %s: je Start %s · Median %.4f · Rückgang Median %.1f %% · BTC %.1f %% · V2 R0 ab 2021 %.3f"
              % (waehr, " / ".join("%.3f" % x for x in q), med, 100 * mrg, 100 * mrg0, q_r0_2021))
        if waehr == "USD":
            ok = abs(med - 1.00) <= 0.01 and abs(100 * mrg + 62) <= 1 and abs(100 * mrg0 + 59) <= 1 and abs(q_r0_2021 - 1.00) <= 0.01
            print("  R-R11 gegen D1 (1,00 · −62 %% · −59 %% · 1,00; Toleranz ±0,01 / ±1 Pp): %s" % ("BESTANDEN" if ok else "NICHT BESTANDEN"))
            if not ok:
                sys.exit(1)


# ------------------------------------------------------------------------------------------------ Probe gegen bekannte Wahrheit
def probe():
    """Synthetisch: (1) Alt-Teil = BTC-Kopie -> jedes w gleich; (2) Alt fällt auf 0 -> Rückgang linear in (1-w) ohne Ausgleich;
    (3) Bestand ohne Ausgleich -> Endwert = w·BTC-Faktor + (1-w)·Alt-Faktor; (4) Ausgleich jährlich: Endwert per Hand."""
    idx = pd.date_range("2020-01-01", "2022-12-31")
    n = len(idx)
    rng = np.random.default_rng(1)
    b = pd.Series(np.exp(np.cumsum(rng.normal(0, 0.03, n))), index=idx)
    a = pd.Series(np.exp(np.cumsum(rng.normal(0, 0.05, n))), index=idx)
    P = pd.DataFrame({"BTC": b, "KOPIE": b, "ALT": a})
    f = []
    V, _ = simuliere(P, lambda t: {"KOPIE": 1.0}, RASTER, idx[0], idx[-1], "bestand", "jaehrlich")
    f.append(("Kopie: alle w gleich", float(V.iloc[-1].max() - V.iloc[-1].min()) < 1e-9))
    V, _ = simuliere(P, lambda t: {"ALT": 1.0}, [0.3], idx[0], idx[-1], "bestand", "nie")
    soll = 0.3 * b.iloc[-1] / b.iloc[0] + 0.7 * a.iloc[-1] / a.iloc[0]
    f.append(("nie: Endwert = w·B + (1−w)·A", abs(V[0.3].iloc[-1] - soll) < 1e-9))
    seg = [0, 365, 730, n - 1]
    v = 1.0
    for s, e in zip(seg[:-1], seg[1:]):
        v *= 0.3 * b.iloc[e] / b.iloc[s] + 0.7 * a.iloc[e] / a.iloc[s]
    V, _ = simuliere(P, lambda t: {"ALT": 1.0}, [0.3], idx[0], idx[-1], "bestand", "jaehrlich")
    f.append(("jährlich: Endwert per Hand", abs(V[0.3].iloc[-1] - v) < 1e-9))
    a0 = a.copy()
    a0.iloc[400:] = np.nan
    P2 = pd.DataFrame({"BTC": b, "ALT": a0})
    V, _ = simuliere(P2, lambda t: {"ALT": 1.0}, [0.5], idx[0], idx[-1], "bestand", "nie")
    soll = 0.5 * b.iloc[-1] / b.iloc[0] + 0.5 * a.iloc[399] / a.iloc[0]
    f.append(("Reihenende -> Bargeld zum letzten Kurs", abs(V[0.5].iloc[-1] - soll) < 1e-9))
    rb = pd.Series(b.pct_change().fillna(0.0).values, index=idx)
    lo, hi, _ak = bootstrap_a(rb, rb, [idx[0], idx[365]], RASTER, 0.5, 90, n=50)
    f.append(("Bootstrap: gleiche Reihen -> Band 0", float(np.abs(lo).max() + np.abs(hi).max()) < 1e-9))
    ra, rbb = alt_index(P, lambda t: {"ALT": 1.0}, idx[0])
    f.append(("Alt-Index eines Werts = dessen Erträge", float((ra - a.pct_change().fillna(0.0)).abs().max()) < 1e-12))
    V, _ = simuliere(P, lambda t: {"ALT": 1.0}, [1.0, 0.0], idx[0], idx[-1], "bestand", "nie")
    ph = [(idx[100], idx[200], 0, True)]
    tab = absturz_tab(V, ph, idx[0])
    fen = a.iloc[100:201]
    soll = float((fen / fen.cummax() - 1).min())
    f.append(("Absturz: größter Rückgang w=0 im Fenster", abs(tab[0][2][0.0] - soll) < 1e-9))
    hoch_spaet = pd.Series(np.r_[np.linspace(1, 2, 50), np.linspace(2, 1, 51)], index=idx[100:201])
    tab2 = absturz_tab(pd.DataFrame({0.0: hoch_spaet}), [(idx[100], idx[200], 0, True)], idx[0])
    f.append(("Absturz: Hoch der Mischung nach BTC-Hoch", abs(tab2[0][2][0.0] - (-0.5)) < 1e-9))
    Vb, _ = simuliere(P, lambda t: {"KOPIE": 1.0}, [0.3], idx[0], idx[-1], "bestand", "jaehrlich")
    Vn, _ = simuliere(P, lambda t: {"KOPIE": 1.0}, [0.3], idx[0], idx[-1], "bestand", "jaehrlich", abziehen_btc=0.0028)
    f.append(("netto = brutto ohne Umschichtung (Kopie)", abs(Vb[0.3].iloc[-1] - Vn[0.3].iloc[-1]) < 1e-9))
    Vb, _ = simuliere(P, lambda t: {"ALT": 1.0}, [0.3], idx[0], idx[-1], "bestand", "jaehrlich")
    Vn, _ = simuliere(P, lambda t: {"ALT": 1.0}, [0.3], idx[0], idx[-1], "bestand", "jaehrlich", abziehen_btc=0.0028)
    f.append(("netto < brutto mit Umschichtung", Vn[0.3].iloc[-1] < Vb[0.3].iloc[-1]))
    k, gr = _kleinst(lambda w: (w >= 0.37 - 1e-12, [] if w >= 0.37 - 1e-12 else ["x"]))
    k2, _ = _kleinst(lambda w: (w >= 0.37 - 1e-12 and not abs(w - 0.55) < 1e-9, []))
    f.append(("C findet 37 % auf 1 %-Schritten, Grund darunter", abs(k - 0.37) < 1e-12 and gr == ["x"]))
    f.append(("C: Lücke bei 55 % -> 56 % (alle größeren)", abs(k2 - 0.56) < 1e-12))
    for name, ok in f:
        print("  %-42s %s" % (name, "OK" if ok else "FEHLER"))
    if not all(ok for _, ok in f):
        sys.exit(1)


# ------------------------------------------------------------------------------------------------ Messung A/B/C


def daten_messung():
    """-> (P Kurse EUR, alt_teile: Name -> (Gewichtsfunktion, Beginn), w_dein, echt_anteil(t) für T1)."""
    X = G.lade()
    koh = X["kohorte"]
    best = json.load(open(os.path.join(ABLAGE, "bestand.json"), encoding="utf-8"))
    kz = [r for r in best["zeilen"] if r["klasse"] == "krypto"]
    tot = sum(r["wert_eur"] for r in kz)
    w_dein = sum(r["wert_eur"] for r in kz if r["symbol"] == "BTC") / tot
    g1 = {r["symbol"]: r["wert_eur"] for r in kz if r["symbol"] != "BTC"}
    s1 = sum(g1.values())
    g1 = {s: v / s1 for s, v in g1.items()}
    spalten = sorted(set(koh.index) | (set(g1) & set(X["Ke"].columns)) | {"SOL"})
    # ⚠️ Index AUSDRÜCKLICH ab 2015-08-08: ein DataFrame aus den Binance-Reihen hätte den Binance-Kalender (ab 2017-08) und
    # BTC/ETH vor 2017 still abgeschnitten (im Trockenlauf 19.11. gefunden: T3 hatte 609 Tage den Wert 0).
    tage = pd.date_range("2015-08-08", G.ENDE)
    P = pd.DataFrame({s: X["Ke"][s].reindex(tage) for s in spalten if s != "ETH"}, index=tage)
    P["ETH"] = X["eth_eur"].reindex(tage)
    P["BTC"] = X["btc_eur"].reindex(tage)
    assert P["BTC"].notna().all() and P["ETH"].notna().all(), "BTC/ETH müssen ab 2015-08-08 lückenlos sein"
    erst = {s: P[s].first_valid_index() for s in P.columns}

    def lebt(s, t):
        return s in P.columns and erst[s] is not None and erst[s] <= t and not np.isnan(P.at[t, s])

    def t2(t, ohne=()):
        m = [s for s, e in koh.items() if e <= t and s not in ohne and lebt(s, t)]
        return {s: 1 / len(m) for s in m} if m else {}

    def t1(t):
        out, rest = {}, 0.0
        for s, v in g1.items():
            if lebt(s, t):
                out[s] = out.get(s, 0) + v
            else:
                rest += v
        if rest > 0:
            for s, v in t2(t).items():
                out[s] = out.get(s, 0) + rest * v
        return out

    def echt(t):
        return sum(v for s, v in g1.items() if lebt(s, t))

    def t4(t):
        r = t2(t, ohne=("ETH", "SOL"))
        out = {"ETH": 1 / 3}
        if lebt("SOL", t):
            out["SOL"] = 1 / 6
        for s, v in r.items():
            out[s] = out.get(s, 0) + 0.5 * v
        return out

    U90 = X["U"].rolling(90, min_periods=30).mean().shift(1)

    def t2u(t):
        g = t2(t)
        u = {s: U90.at[t, s] for s in g if s in U90.columns and pd.notna(U90.at[t, s]) and U90.at[t, s] > 0}
        tot = sum(u.values())
        return {s: v / tot for s, v in u.items()} if tot > 0 else g

    teile = {"T1 dein Alt-Teil (Stellvertreter T2)": (t1, pd.Timestamp("2021-07-29")),
             "T2 Kohorte grosse Altcoins": (t2, koh.min()),
             "T3 ETH allein": (lambda t: {"ETH": 1.0}, pd.Timestamp("2015-08-08")),
             "T4 ETH/SOL/Rest 10:5:15": (t4, pd.Timestamp("2020-10-01")),
             "T2u Kohorte nach 90-T-Umsatz (Auskunft)": (t2u, koh.min())}
    return P, teile, w_dein, echt


def starts_bc(beginn):
    s = (beginn + pd.offsets.MonthBegin(0)).normalize()
    out = []
    while s <= G.ENDE - pd.DateOffset(months=24):
        out.append(s)
        s = s + pd.DateOffset(months=6)
    return out


def starts_a(name, beginn):
    s = [x for x in D1_STARTS if x >= beginn]
    if name.startswith("T3"):
        s = [pd.Timestamp("%d-01-01" % j) for j in range(2016, 2021)] + s
    return s


def absturz_tab(V, btc_phasen, start):
    """-> Liste (Hoch, Tief, größter Rückgang je w im Fenster BTC-Hoch .. BTC-Tief) für BTC-Abstürze mit Hoch >= start."""
    out = []
    for h, t, _d, _b in btc_phasen:
        if h < start or h > V.index[-1]:
            continue
        seg = V.loc[h:min(t, V.index[-1])]
        out.append((h, t, (seg / seg.cummax() - 1).min()))     # größter Rückgang IM Fenster (Prüfer 19.11.)
    return out


def alt_index(P, fn, beginn):
    """Täglich gewichteter Alt-Index (Näherung NUR für den Bootstrap): r(t) = Σ g_i(t-1) · r_i(t) über die am Vortag lebenden."""
    idx = pd.date_range(beginn, G.ENDE)
    R = P.reindex(idx).pct_change(fill_method=None)
    r = np.zeros(len(idx))
    for i in range(1, len(idx)):
        g = fn(idx[i - 1])
        tot, s = 0.0, 0.0
        for k, v in g.items():
            x = R.at[idx[i], k]
            if np.isnan(x):
                x = 0.0          # Reihenende: zum letzten Kurs, an diesem Tag ohne Ertrag
            s += v * x
            tot += v
        r[i] = s / tot if tot > 0 else 0.0
    return pd.Series(r, index=idx), R["BTC"].fillna(0.0)


def bootstrap_a(rb, ra, starts, W, wstern, block, n=1000, saat=20261119):
    """Gepaarter Block-Bootstrap (Sparplan, jährlich) auf zwei Reihen. -> (Band 5./95. Perzentil der Differenz des Medians über die
    Starts von Endvermögen ÷ BTC zu w*, je w; Autokorrelation |r| beim Blockabstand)."""
    rng = np.random.default_rng(saat)
    rb_, ra_ = rb.values, ra.values
    L = len(rb_)
    Wv = np.array(W)[None, :]
    anf = rng.integers(1, L - block + 1, size=(n, L // block + 2))
    ix = (anf[:, :, None] + np.arange(block)[None, None, :]).reshape(n, -1)[:, :L]
    gb, ga = rb_[ix], ra_[ix]                      # (n, L), gleiche Blöcke für beide Reihen (gepaart)
    qs = []
    for st in starts:
        i0 = int((st - rb.index[0]).days)
        tage = rb.index[i0:]
        pb, pa = np.ones((n, 1)), np.ones((n, 1))
        ub, ua = np.zeros((n, len(W))), np.zeros((n, len(W)))
        for j in range(len(tage)):
            if j > 0:
                pb = pb * (1 + gb[:, [i0 + j]])
                pa = pa * (1 + ga[:, [i0 + j]])
            if j == 0 or tage[j].day == 1:
                ub = ub + Wv / pb
                ua = ua + (1 - Wv) / pa
            if j > 0 and j % 365 == 0:
                V = ub * pb + ua * pa
                ub, ua = Wv * V / pb, (1 - Wv) * V / pa
        V = ub * pb + ua * pa
        qs.append(V / V[:, [W.index(1.0)]])
    med = np.median(np.stack(qs), axis=0)          # (n, W)
    diff = med - med[:, [W.index(wstern)]]
    sys.path.insert(0, G.WURZEL)
    import messnorm  # noqa: E402
    pb_ = messnorm.pruefe_block({t: float(x) for t, x in zip(rb.index, ra_ - rb_)}, block)   # Tageswirkung: Alt minus BTC
    return np.percentile(diff, 5, axis=0), np.percentile(diff, 95, axis=0), pb_


def synth(P, art=True):
    """Zufallskurse mit denselben Lebensdauern. art True: alle σ 4 %/Tag ohne Drift, unabhängig. 'scharf': BTC σ 3 %, Altcoins
    1,5 × BTC + Eigenanteil σ 2 % mit Drift −0,05 %/Tag — damit die Entscheidung C mitten ins Raster fällt und die Gegenprobe trennt."""
    rng = np.random.default_rng(7)
    if art == "scharf":
        rb = rng.normal(0.0, 0.03, len(P))
        R = 1.5 * rb[:, None] + rng.normal(-0.0005, 0.02, P.shape)      # Altcoins laufen mit dem Markt (Faktor 1,5), dazu Eigenanteil
        R[:, list(P.columns).index("BTC")] = rb
    else:
        R = rng.normal(0, 0.04, P.shape)
    Z = np.exp(np.cumsum(R, axis=0))
    return pd.DataFrame(np.where(P.isna().values, np.nan, Z), index=P.index, columns=P.columns)


def _kleinst(bed, raster=None):
    """C: kleinstes w (1 %-Schritte), ab dem ALLE größeren die Bedingung erfüllen (Abwärtsschleife mit Abbruch).
    -> (kleinstes w oder None, Stellen, an denen das nächstkleinere w scheitert — leer, wenn schon 0 % genügt)."""
    k, grund = None, []
    for w in sorted(FEIN if raster is None else raster, reverse=True):
        ok, fehl = bed(w)
        if ok:
            k = w
        else:
            grund = fehl
            break
    return k, grund


def _pz(w):
    return "%d %%" % round(100 * w) if w is not None else "keins"


def _pfadmasse(v):
    v = np.asarray(v)
    tiefe = v / np.maximum.accumulate(v) - 1
    jahre = len(v) / 365.25
    return float(tiefe.mean()), float((v[-1] / v[0]) ** (1 / jahre) - 1), float((tiefe < -0.20).mean())


def messung(trocken=False):
    """trocken=True: dieselbe Rechnung auf ZUFALLSKURSEN mit denselben Lebensdauern (Prüfung des Codes ohne echtes Ergebnis);
    keine Marke, keine Ablage."""
    if not trocken:
        if os.path.exists(MARKE):
            print("Die Messung ist schon gelaufen oder wurde begonnen (%s). Nie ein zweites Mal." % MARKE)
            sys.exit(3)
        reproduktion()
        # Marke VOR der ersten Ausgabe (Prüfer 19.11.): bricht der Lauf ab, ist er trotzdem verbraucht
        open(MARKE, "w", encoding="utf-8").write("Messung Aufteilung BEGONNEN %s. NIE ein zweites Mal --messung.\n" % pd.Timestamp.now())
    P, teile, w_dein, echt = daten_messung()
    if trocken:
        P = synth(P, trocken)
        print("TROCKENLAUF auf Zufallskursen (%s) — KEIN Ergebnis" % trocken)
    btc_ph = G.zickzack(P["BTC"].dropna()) if trocken else G.zickzack(G.lade()["btc_eur"])
    print("\nDein BTC-Anteil am Krypto-Teil w = %.1f %% · Raster %s" % (100 * w_dein, ", ".join("%d" % (100 * w) for w in RASTER)))
    wd = round(w_dein, 4)
    assert all(abs(wd - x) > 1e-9 for x in FEIN), "dein w liegt auf dem Gitter - doppelte Spalte"
    W = RASTER + [wd]
    erg = {}
    for name, (fn, beginn) in teile.items():
        print("\n" + "=" * 20 + " " + name + " (Beginn %s)" % beginn.date() + " " + "=" * 20)
        e = erg[name] = {}
        # ---------------- A: Sparplan, jährlich, D1-Starts
        sa = starts_a(name, beginn)
        q, rg = {w: [] for w in W}, {w: [] for w in W}
        for st in sa:
            V, ein = simuliere(P, fn, W, st, G.ENDE, "sparplan", "jaehrlich")
            for w in W:
                q[w].append(V[w].iloc[-1] / V[1.0].iloc[-1])
                rg[w].append(rueckgang(V[w], ein))
        m0 = float(np.median(rg[1.0]))
        a_wenig = len(sa) < 3
        print("A (Sparplan, jährlich, %d Starts %s): Median Endvermögen ÷ BTC · Median Rückgang (BTC %.1f %%)%s"
              % (len(sa), "/".join(str(s.date())[:7] for s in sa), 100 * m0, " — ZU WENIG DATEN (< 3 Starts)" if a_wenig else ""))
        zul = []
        for w in RASTER:
            mq, mr = float(np.median(q[w])), float(np.median(rg[w]))
            ok = mr >= m0 - SCHRANKE
            zul += [(round(mq, 2), w)] if ok else []
            print("   w %3d %%: %.3f · %.1f %% %s" % (100 * w, mq, 100 * mr, "" if ok else "(Schranke verfehlt)"))
        wstern = sorted(zul, key=lambda x: (-x[0], -x[1]))[0][1] if zul else None
        print("   ⇒ A w* = %s%s" % (_pz(wstern),
                                   " — KEIN VERHÄLTNIS SCHLÄGT BTC" if wstern == 1.0 else ""))
        e["A"] = {"starts": [str(s.date()) for s in sa], "q": q, "rg": rg, "w_stern": wstern, "zu_wenig": a_wenig}
        if wstern is not None:
            ra, rb = alt_index(P, fn, beginn)
            ber_alle = set()
            for block in (90, 180):
                lo, hi, pbk = bootstrap_a(rb, ra, sa, RASTER, wstern, block)
                ber = [w for i, w in enumerate(RASTER) if lo[i] <= 0 <= hi[i] and float(np.median(rg[w])) >= m0 - SCHRANKE]
                ber_alle |= set(ber)
                print("   Auskunft Bereich zu A (Bootstrap %d T, zwei Reihen, Näherung): %s · pruefe_block: Autokorrelation %.2f — %s"
                      % (block, ", ".join("%d" % (100 * w) for w in ber) or "nur w*", pbk["ak"], pbk["grund"]))
            print("   Auskunft Bereich zu A, es gilt die breitere Spanne (Vereinigung): %s"
                  % ", ".join("%d" % (100 * w) for w in sorted(ber_alle)))
            e["A"]["bereich"] = sorted(ber_alle)
        # ---------------- B/C: Bestand, jährlich, Halbjahresstarts (+ Auskunft-Varianten)
        sb = starts_bc(beginn)
        res, kost, pfad = {}, {w: [] for w in W}, {w: [] for w in W}
        Wf = FEIN + [wd]                    # C auf 1 %-Schritten (simuliere rechnet alle w in einem Gang)
        for ausg in ("jaehrlich", "monatlich", "nie"):
            for rahmen in ("bestand", "sparplan"):
                rgs, qs, abst = {w: [] for w in Wf}, {w: [] for w in Wf}, {}
                for st in sb:
                    V, ein = simuliere(P, fn, Wf, st, G.ENDE, rahmen, ausg)
                    if (ausg, rahmen) == ("jaehrlich", "bestand"):
                        for k, w in enumerate(Wf):
                            if w in kost:
                                kost[w].append(simuliere.kosten[k] / V[w].iloc[-1])
                                pfad[w].append(_pfadmasse(V[w]))
                    for w in Wf:
                        rgs[w].append(rueckgang(V[w], ein if rahmen == "sparplan" else None))
                        qs[w].append(V[w].iloc[-1] / V[1.0].iloc[-1])
                    if rahmen == "bestand":
                        for h, t, d in absturz_tab(V, btc_ph, st):
                            abst.setdefault((h, t), []).append(d)
                res[(ausg, rahmen)] = (rgs, qs, abst)

        def bedingung(ausg, rahmen, w, schr):
            """-> (erfüllt, Liste der Stellen, an denen es scheitert)."""
            rgs_, _qs, abst_ = res[(ausg, rahmen)]
            fehl = []
            if float(np.median(rgs_[w])) < float(np.median(rgs_[1.0])) - schr:
                fehl.append("größter Rückgang über alle Starts")
            for (h, t), L in abst_.items():
                d = pd.DataFrame(L)
                if float(d[w].median()) < float(d[1.0].median()) - schr:
                    fehl.append("Absturz %s→%s" % (h.date(), t.date()))
            return (not fehl), fehl

        rgs, qs, abst = res[("jaehrlich", "bestand")]
        zu_wenig = len(sb) < 3 or len(abst) < 2
        print("B/C (Bestand, jährlich, %d Starts %s): Median Rückgang · Median Endvermögen ÷ BTC · je Absturz · Schranke%s"
              % (len(sb), "/".join(str(s.date())[:7] for s in sb), " — ZU WENIG DATEN" if zu_wenig else ""))
        print("   Abstürze (BTC −50 %%, Hoch ≥ Start, Median über die Starts): %s"
              % " · ".join("%s→%s (%d Starts)" % (h.date(), t.date(), len(L)) for (h, t), L in abst.items()))
        if name.startswith("T1"):
            print("   echter Anteil deines Alt-Teils je Start: " + " · ".join("%s %.0f %%" % (str(s.date())[:7], 100 * echt(s)) for s in sb))
        for w in W:
            zeile = "   w %5.1f %%: %.1f %% · %.3f" % (100 * w, 100 * float(np.median(rgs[w])), float(np.median(qs[w])))
            for (h, t), L in abst.items():
                zeile += " · %s %.0f %%" % (str(h.date())[:7], 100 * float(pd.DataFrame(L)[w].median()))
            ok, fehl = bedingung("jaehrlich", "bestand", w, SCHRANKE)
            print(zeile + " · " + ("erfüllt" if ok else "VERFEHLT an: " + "; ".join(fehl)))
        kleinst, grund = _kleinst(lambda w: bedingung("jaehrlich", "bestand", w, SCHRANKE))
        print("   ⇒ C kleinstes w (1 %%-Schritte, ab dem alle größeren die Schranke erfüllen): %s%s · darunter scheitert es an: %s"
              % (_pz(kleinst), " (ZU WENIG DATEN)" if zu_wenig else "",
                 "; ".join(grund) if grund else ("— schon 0 % BTC genügt" if kleinst == 0.0 else "—")))
        if kleinst is not None:
            print("   Auskunft Verlauf um C (Median Rückgang · Abstand zur Schranke an der engsten Stelle — alle Starts oder ein Absturz, Pp): " + " · ".join(
                "%d: %.1f %%/%+.1f" % (round(100 * w), 100 * float(np.median(rgs[w])), 100 * min(
                    [float(np.median(rgs[w])) - float(np.median(rgs[1.0])) + SCHRANKE]
                    + [float(pd.DataFrame(L)[w].median()) - float(pd.DataFrame(L)[1.0].median()) + SCHRANKE for L in abst.values()]))
                for w in FEIN if abs(w - kleinst) <= 0.05 + 1e-9))
        okd, fehld = bedingung("jaehrlich", "bestand", wd, SCHRANKE)
        e["C"] = {"kleinst": kleinst, "grund": grund, "zu_wenig": zu_wenig}
        e["B"] = {"erfuellt": okd, "fehl": fehld, "zu_wenig": zu_wenig}
        print("   dein w %.1f %%: Schranke %s" % (100 * wd, "erfüllt" if okd else "VERFEHLT an: " + "; ".join(fehld)))
        # ---------------- Auskunft
        zb = [(round(float(np.median(qs[w])), 2), w) for w in RASTER
              if float(np.median(rgs[w])) >= float(np.median(rgs[1.0])) - SCHRANKE]
        print("   Auskunft w* im Bestand-Rahmen: %s" % ("%d %%" % (100 * sorted(zb, key=lambda x: (-x[0], -x[1]))[0][1]) if zb else "keins"))
        vor = [i for i, s in enumerate(sb) if s < pd.Timestamp("2022-11-01")]
        nach = [i for i, s in enumerate(sb) if s >= pd.Timestamp("2022-11-01")]
        for titel, ix in (("Starts vor 11/2022", vor), ("Starts ab 11/2022", nach)):
            if ix:
                print("   Auskunft %s (%d): " % (titel, len(ix)) + " · ".join(
                    "%d: %.0f %%/%.2f" % (round(100 * w), 100 * float(np.median([rgs[w][i] for i in ix])),
                                          float(np.median([qs[w][i] for i in ix]))) for w in W))
        print("   Auskunft Pfad (Median über Starts) mittlere Tiefe / Ertrag p. a. / Zeit > 20 % unter Hoch: " + " · ".join(
            "%d: %.0f %%/%+.0f %%/%.0f %%" % (round(100 * w), 100 * np.median([x[0] for x in pfad[w]]),
                                              100 * np.median([x[1] for x in pfad[w]]), 100 * np.median([x[2] for x in pfad[w]]))
            for w in W))
        print("   Anwendungszeile Kosten brutto gezählt (in % des Endvermögens): " + " · ".join(
            "%d: %.1f %%" % (round(100 * w), 100 * float(np.median(kost[w]))) for w in W))
        for kb in (0.0028, 0.00405):
            qn = {w: [] for w in W}
            for st in sb:
                V, _ = simuliere(P, fn, W, st, G.ENDE, "bestand", "jaehrlich", abziehen_btc=kb)
                for w in W:
                    qn[w].append(V[w].iloc[-1] / V[1.0].iloc[-1])
            print("   Anwendungszeile NETTO (BTC %.2f %% je Runde, Altcoins 1,25 %% je Seite, abgezogen): Endvermögen ÷ BTC " % (200 * kb)
                  + " · ".join("%d: %.3f" % (round(100 * w), float(np.median(qn[w]))) for w in W))
        for ausg, rahmen in (("monatlich", "bestand"), ("nie", "bestand"), ("jaehrlich", "sparplan")):
            ks, _g = _kleinst(lambda w, a=ausg, r=rahmen: bedingung(a, r, w, SCHRANKE))
            print("   Auskunft %s/%s: kleinstes w %s" % (rahmen, ausg, _pz(ks)))
        for schr in AUSK_SCHRANKEN:
            ks, _g = _kleinst(lambda w, s=schr: bedingung("jaehrlich", "bestand", w, s))
            print("   Auskunft Schranke %d Pp: kleinstes w %s" % (round(100 * schr), _pz(ks)))
        for ep, a, b in G.EPOCHEN:
            s = max(pd.Timestamp(a) if a else beginn, beginn)   # Epochengrenze genau (E3 ab 11.01.2024), nicht gerundet
            en = min(pd.Timestamp(b) if b else G.ENDE, G.ENDE)
            if (en - s).days < 365:
                continue
            V, _ = simuliere(P, fn, W, s, en, "bestand", "jaehrlich")
            print("   Auskunft Epoche %s (%s bis %s, ein Start): " % (ep, s.date(), en.date()) + " · ".join(
                "%d: %.2f/%.0f %%" % (100 * w, V[w].iloc[-1] / V[1.0].iloc[-1], 100 * rueckgang(V[w])) for w in RASTER))
    # ---------------- Zusammenfassung
    t1, t2 = "T1 dein Alt-Teil (Stellvertreter T2)", "T2 Kohorte grosse Altcoins"
    print("\n" + "=" * 30 + " ZUSAMMENFASSUNG " + "=" * 30)
    for nm in teile:
        if nm.startswith("T2u"):
            continue
        a_, c_ = erg[nm]["A"], erg[nm]["C"]
        print("  %-38s A w* %s%s · C kleinstes w %s%s" % (
            nm, _pz(a_["w_stern"]), " (zu wenig Daten)" if a_["zu_wenig"] else "",
            _pz(c_["kleinst"]), " (zu wenig Daten)" if c_["zu_wenig"] else ""))
    b1, b2 = erg[t1]["B"], erg[t2]["B"]
    if b1["zu_wenig"]:
        urteil = "ZU WENIG DATEN"
    elif b1["erfuellt"] and b2["erfuellt"]:
        urteil = "TRAGBAR"
    elif b1["erfuellt"]:
        urteil = "TRAGBAR NUR MIT VORBEHALT — dank Rückschau"
    else:
        urteil = "NICHT TRAGBAR"
    print("  B dein Bestand (w = %.1f %%): %s · T1 %s · T2 %s" % (
        100 * w_dein, urteil, "erfüllt" if b1["erfuellt"] else "verfehlt an " + "; ".join(b1["fehl"]),
        "erfüllt" if b2["erfuellt"] else "verfehlt an " + "; ".join(b2["fehl"])))
    erg["B_urteil"] = urteil
    if trocken:
        return erg
    pd.to_pickle(erg, os.path.join(ABLAGE, "messung_ergebnis.pkl"))
    open(MARKE, "w", encoding="utf-8").write("Messung Aufteilung GELAUFEN %s. NIE ein zweites Mal --messung.\n" % pd.Timestamp.now())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--reproduktion", action="store_true")
    ap.add_argument("--probe", action="store_true")
    ap.add_argument("--messung", action="store_true")
    ap.add_argument("--trocken", action="store_true")
    a = ap.parse_args()
    if a.probe:
        probe()
    if a.reproduktion:
        reproduktion()
    if a.trocken:
        messung(trocken=True)
        messung(trocken="scharf")
    if a.messung:
        messung()

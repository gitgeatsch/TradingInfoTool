"""Gegenprobe zum Trendfilter je Asset (Vorabfestlegung_Trendfilter_je_Asset_19_11.md §11). NUR LESEND. Eigener Rechenweg:

    python Basisinfos/Spot_Voranalyse_04_10/tg_gegenprobe.py --trocken    # in einer Tagesvorzeichen-Welt (kein Ergebnis)
    python Basisinfos/Spot_Voranalyse_04_10/tg_gegenprobe.py --messung    # NUR nach der Messung

Eigene Zustände (Schleife über die Tage, eigene Mittelwerte), eigene Tagesschleife für Vermögen und mittlere Tiefe, eigene
Gruppenformel; dazu für Q1 F2 und Q4 F2 die Nullwelt auf eigenem Weg (Verschiebung der TÄGLICHEN Position um k Entscheidungen,
hier über die Entscheidungstage abgezählt). Verglichen: r/R, Endvermögen ÷ Halten, Rang. Kohorte: ab_gegenprobe.py --kohorte.
"""
import argparse
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ab_geruest as G  # noqa: E402
import tg_trendfilter_je_asset as T  # noqa: E402


def zustand_eigen(px, form, tag):
    """Zustand am Entscheidungstag 'tag' nur aus Kursen bis 'tag' (eigene Rechnung)."""
    p = px.loc[:tag].dropna()
    if form == "F2":
        if len(p) < 50:
            return None
        return float(p.iloc[-1]) > float(np.mean(p.iloc[-50:].values))
    if form == "F3":
        if tag.dayofweek != 6 or len(p) < 29:
            return None
        t28 = tag - pd.Timedelta(days=28)
        if t28 not in p.index:
            return None
        return float(p.loc[tag]) > float(p.loc[t28])
    if form == "F1":
        if tag != tag + pd.offsets.MonthEnd(0):
            return None
        werte = []
        for m in pd.date_range(end=tag, periods=10, freq="ME"):
            stueck = p[(p.index > m - pd.offsets.MonthEnd(1)) & (p.index <= m)]
            if stueck.empty:
                return None
            werte.append(float(stueck.iloc[-1]))
        return werte[-1] > float(np.mean(werte))
    raise ValueError(form)


def position_eigen(w, f, btc):
    """Tägliche Position am Schluss jedes Fenstertags: letzter Entscheidungstag D mit D + 1 ≤ Tag."""
    quelle = btc if f.startswith("B") else w.px_voll
    form = "F" + f[1]
    pos = np.empty(w.n)
    letzte = None
    # Startzustand: letzte Entscheidung vor dem Fenster
    t = w.tage[0] - pd.Timedelta(days=1)
    while letzte is None:
        letzte = zustand_eigen(quelle, form, t)
        t -= pd.Timedelta(days=1)
    stand = letzte
    for i, tag in enumerate(w.tage[:w.n]):
        vortag = tag - pd.Timedelta(days=1)
        if i > 0:
            z = zustand_eigen(quelle, form, vortag)
            if z is not None:
                stand = z
        pos[i] = 1.0 if stand else 0.0
    return pos


def start_eigen(px, btc, formen, eintritt):
    kand = []
    for f in formen:
        quelle = (btc if f.startswith("B") else px).dropna()
        form = "F" + f[1]
        if form == "F2":
            erst = quelle.index[49]
        elif form == "F3":
            erst = next(t for t in quelle.index[28:] if t.dayofweek == 6)
        else:
            erst = quelle.resample("ME").last().index[9]
        kand.append(erst + pd.Timedelta(days=1))
    p = px.dropna()
    kand.append(p.index[90] + pd.Timedelta(days=1))      # σ90 braucht 90 Erträge = 91 Kurse
    kand.append(p.index[0])
    if eintritt is not None:
        kand.append(eintritt)
    return max(kand)


def tiefe_eigen(r, pos):
    V, hoch, summe = 1.0, 1.0, 0.0
    for i in range(len(r)):
        if i > 0 and pos[i - 1] == 1.0:
            V *= 1 + r[i]
        hoch = max(hoch, V)
        summe += V / hoch - 1
    return summe / len(r), V


def pruefe(trocken):
    X = G.lade()
    synth = None
    if trocken:
        synth = T.vorzeichen_welt(np.random.default_rng(99))
    Q = T.fragen_daten(X, synth=synth, nur=("Q1", "Q2", "Q3", "Q4"), mit_f1=False)
    tr = synth or (lambda n, p: p)
    btc = tr("BTC_CM", X["btc_eur"])
    roh = {"BTC": btc, "ETH": tr("ETH_CM", X["eth_eur"])}
    for q in ("Q1", "Q2", "Q3", "Q4"):
        for f in T.FORMEN_Q[q]:
            werte = [w for w in Q[q] if not w.leer]
            if q == "Q4":
                werte = werte[:12]      # Laufzeit: 12 Kohortenwerte mit eigener Tagesschleife (Gruppe im Werkzeug auf denselben 12)
            num = den = 0.0
            ab_r, ab_e = [], []
            for w in werte:
                # Q1/Q2: CoinMetrics; Q3/Q4: Binance in EUR (auch ETH in der Kohorte)
                w.px_voll = roh[w.name] if q in ("Q1", "Q2") else tr(w.name, X["Ke"][w.name])
                # eigenes Fenster und eigene Erträge (Prüfer F9): Start = spätester erster Zustand der gemessenen Formen + 1 T,
                # σ90 erstmals + 1 T, Kohorten-Eintritt; Ende = letzter Kurs bzw. Messende
                start = start_eigen(w.px_voll, btc, T.FORMEN_Q[q], X["kohorte"].get(w.name) if q == "Q4" else None)
                ende = min(w.px_voll.dropna().index[-1], G.ENDE)
                tage = pd.date_range(start, ende)
                if tage[0] != w.tage[0] or tage[-1] != w.tage[-1]:
                    print("  ⚠️ %s %s %s: Fenster eigen %s–%s / Werkzeug %s–%s" % (q, f, w.name, tage[0].date(), tage[-1].date(),
                                                                               w.tage[0].date(), w.tage[-1].date()))
                    continue
                pv = w.px_voll.dropna().reindex(tage).ffill().values
                r_e = np.r_[0.0, pv[1:] / pv[:-1] - 1]
                ab_ret = float(np.max(np.abs(r_e - w.r)))
                if ab_ret > 1e-12:
                    print("  ⚠️ %s %s %s: Erträge weichen ab (%.1e)" % (q, f, w.name, ab_ret))
                P = position_eigen(w, f, btc)
                Pt = w.position(f)
                ab_pos = int(np.sum(P != Pt))
                Te, Ve = tiefe_eigen(r_e, P)
                Th, Vh = tiefe_eigen(r_e, np.ones(w.n))
                o = T.einzel(w, f, nur_haupt=True)
                ab_r.append(abs((1 - Te / Th) - o["r"]))
                ab_e.append(abs(Ve / Vh - o["e"]))
                num += w.jahre * Te
                den += w.jahre * Th
                if ab_pos:
                    print("  ⚠️ %s %s %s: %d Tage mit anderer Position" % (q, f, w.name, ab_pos))
            zeile = "  %s %s (%d Werte): größte Abweichung r %.1e · Endvermögen %.1e" % (q, f, len(werte), max(ab_r), max(ab_e))
            if q == "Q4":
                og = T.gruppe(werte, f, nur_haupt=True)
                zeile += " · Gruppe R eigen %.6f / Werkzeug %.6f" % (1 - num / den, og["R"])
            print(zeile + (" → GLEICH" if max(ab_r) < 1e-9 and max(ab_e) < 1e-9 else " → ⚠️ ABWEICHUNG"))
    # Nullwelt Q1 F2 auf eigenem Weg: Entscheidungen als Liste, k-fach zirkulär verschoben, eigene Abbildung auf die Tage
    w = Q["Q1"][0]
    w.px_voll = roh["BTC"]
    o = T.einzel(w, "F2", nur_haupt=True)
    z = T.entscheidungen(w.px_voll, "F2")
    z = z[(z.index + pd.Timedelta(days=1) <= w.tage[-1])]
    erste = z.index[z.index + pd.Timedelta(days=1) <= w.tage[0]][-1]
    z = z.loc[erste:]
    vals, tage_z = z.values.astype(float), list(z.index)
    Th, _ = tiefe_eigen(w.r, np.ones(w.n))
    block = o["block"]
    ks = list(range(block, len(vals) - block + 1, 7))
    rn = []
    for k in ks[::10]:
        v = np.roll(vals, k)
        pos, j = np.empty(w.n), 0
        for i, tag in enumerate(w.tage):
            while j + 1 < len(tage_z) and tage_z[j + 1] + pd.Timedelta(days=1) <= tag:
                j += 1
            pos[i] = v[j]
        rn.append(1 - tiefe_eigen(w.r, pos)[0] / Th)
    werk = o["null_r"][::10]
    print("  Nullwelt Q1 F2 eigen (jede 10. Verschiebung, %d): größte Abweichung %.1e → %s"
          % (len(rn), np.max(np.abs(np.array(rn) - werk)), "GLEICH" if np.max(np.abs(np.array(rn) - werk)) < 1e-9 else "⚠️ ABWEICHUNG"))
    zusatz(Q, X, synth)


def zusatz(Q, X, synth):
    # Blocklänge eigen (pandas.autocorr) je Frage und Form
    ab_b = []
    for q in ("Q1", "Q2", "Q3"):
        ww = Q[q][0]
        for f in T.FORMEN_Q[q]:
            s = pd.Series(ww.position(f))
            eig = next((L for L in range(15, len(s) // 2) if s.autocorr(L) < 0.15), None)
            ab_b.append((q, f, eig, T.einzel(ww, f, nur_haupt=True)["block"]))
    print("  Blocklänge eigen gegen Werkzeug: " + " · ".join("%s %s %s/%s" % x for x in ab_b)
          + (" → GLEICH" if all(x[2] == x[3] for x in ab_b) else " → ⚠️ ABWEICHUNG"))
    # gepaarte Kalender-Nullwelt Q4 F2 auf eigenem Weg (Tagesschleife, 12 Werte, drei Verschiebungen)
    werte = [w for w in Q["Q4"] if not w.leer][:12]
    og = T.gruppe(werte, "F2", nur_haupt=True)
    kal0 = min(w.tage[0] for w in werte)
    C = (max(w.tage[-1] for w in werte) - kal0).days + 1
    ks = np.arange(og["block"], C - og["block"] + 1, 7)
    abw = []
    for j in (0, len(ks) // 3, 2 * len(ks) // 3):
        k = int(ks[j])
        num_e = num_n = den = 0.0
        for w in werte:
            p = w.position("F2")
            o_ = (w.tage[0] - kal0).days
            te, tn, th = [], [], []
            Ve = Vn = Vh = 1.0
            he = hn = hh = 1.0
            vorher, pe_vor, pn_vor = False, 0.0, 0.0
            for i in range(w.n):
                qd = (i + o_ - k) % C - o_
                drin = 0 <= qd < w.n
                if drin and vorher:
                    Ve *= 1 + w.r[i] * pe_vor
                    Vn *= 1 + w.r[i] * pn_vor
                    Vh *= 1 + w.r[i]
                if drin:
                    he, hn, hh = max(he, Ve), max(hn, Vn), max(hh, Vh)
                    te.append(Ve / he - 1)
                    tn.append(Vn / hn - 1)
                    th.append(Vh / hh - 1)
                    pe_vor, pn_vor = p[i], p[qd]
                vorher = drin
            if te:
                g = len(te) / 365.25
                num_e += g * np.mean(te)
                num_n += g * np.mean(tn)
                den += g * np.mean(th)
        abw.append(max(abs((1 - num_e / den) - og["echt_r_k"][j]), abs((1 - num_n / den) - og["null_r"][j])))
    print("  gepaarte Kalender-Nullwelt Q4 F2 eigen (12 Werte, 3 Verschiebungen): größte Abweichung %.1e → %s"
          % (max(abw), "GLEICH" if max(abw) < 1e-9 else "⚠️ ABWEICHUNG"))
    # Q6 auf eigenem Weg: Rest = Q4 ohne ETH/SOL, F2 eigen, monatlich zurückgesetzt (Wachstum des Tages vor dem Zurücksetzen)
    Qv = T.fragen_daten(X, synth=synth, nur=("Q1", "Q2", "Q3", "Q4"))
    tage = pd.date_range("2021-06-01", G.ENDE)
    teile = [(0.70, Qv["Q1"]), (0.10, Qv["Q2"]), (0.05, Qv["Q3"]),
             (0.15, [w for w in Qv["Q4"] if not w.leer and w.name not in ("ETH", "SOL")])]

    def lauf(regel):
        reihen = []
        for wt, ws in teile:
            r_ = {}
            for w in ws:
                P = w.position("F2") if regel else np.ones(w.n)
                r_[w.name] = dict(zip(w.tage, np.r_[1.0, 1 + w.r[1:] * P[:-1]]))
            reihen.append((wt, r_))
        V, out, best = 1.0, [], None
        for i, t in enumerate(tage):
            if i > 0:
                for gi, (wt, r_) in enumerate(reihen):
                    for nme in list(best[gi]):
                        if nme == "_bar":
                            continue
                        x = r_[nme].get(t)
                        if x is None:
                            best[gi]["_bar"] = best[gi].get("_bar", 0.0) + best[gi].pop(nme)
                        else:
                            best[gi][nme] *= x
                V = sum(sum(d.values()) for d in best)
            if i == 0 or t.day == 1:
                best = []
                for wt, r_ in reihen:
                    leb = [nme for nme, d in r_.items() if t in d]
                    best.append({nme: wt * V / len(leb) for nme in leb} if leb else {"_bar": wt * V})
            out.append(V)
        return np.array(out)
    Vr, Vh = lauf(True), lauf(False)
    r6 = 1 - (Vr / np.maximum.accumulate(Vr) - 1).mean() / (Vh / np.maximum.accumulate(Vh) - 1).mean()
    q6 = [x for x in T.bestand_q6(T.fragen_daten(X, synth=synth))
          if x[0].startswith("Rest = Q4") and x[1] == "F2" and x[2] == "eigen" and x[4] == "monatlich"][0]
    print("  Q6 eigen (Rest Q4, F2 eigen, monatlich): r %.6f / Werkzeug %.6f · Endverm. %.6f / %.6f → %s"
          % (r6, q6[5], Vr[-1] / Vh[-1], q6[7], "GLEICH" if abs(r6 - q6[5]) < 1e-9 and abs(Vr[-1] / Vh[-1] - q6[7]) < 1e-9 else "⚠️ ABWEICHUNG"))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--trocken", action="store_true")
    ap.add_argument("--messung", action="store_true")
    a = ap.parse_args()
    if a.trocken:
        pruefe(True)
    if a.messung:
        pruefe(False)

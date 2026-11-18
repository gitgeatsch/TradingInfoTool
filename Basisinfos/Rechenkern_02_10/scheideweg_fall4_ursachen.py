# -*- coding: utf-8 -*-
"""SCHEIDEWEG FALL 4 — Ursachenprüfungen P-U6, P-U1, P-U3, P-U2, P-U5, P-U10 (Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md §2).
Nutzer 17.11.2026: *„ja alle Punkte mit P-U5 - prüfen gegenprüfen und Doku“*. Festlegung vor dem Rechnen: Arbeitsstand, Stand 17.11. abends.

    python -X utf8 Basisinfos/Rechenkern_02_10/scheideweg_fall4_ursachen.py   -> scheideweg_fall4_ursachen.txt

Alles AUSKUNFT, nie hochgestuft. Nur lesend: finales_llm.db (mode=ro), stufe3_zielgroesse_b.csv, g7_stufe3_menge_b.csv, Ausgaben der
Messanlagen. Keine LLM-Aufrufe, keine Änderung an finales_llm, g7_stufe3_anlage, Messung B5. Schreibt nur die .txt hier.
"""
import hashlib
import json
import os
import re
import sqlite3
import sys
from collections import Counter

import numpy as np
import pandas as pd

HIER = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HIER))
sys.path.insert(0, PROJ)
sys.path.insert(0, HIER)
import g7_stufe3_anlage as A  # noqa: E402

DB = os.path.join(PROJ, "data", "_g7", "finales_llm.db")
ZIEL = os.path.join(PROJ, "data", "_g7", "regel0", "stufe3_zielgroesse_b.csv")
MENGE = os.path.join(HIER, "g7_stufe3_menge_b.csv")
AUS = os.path.join(HIER, "scheideweg_fall4_ursachen.txt")
TXT = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    TXT.append(s)


def lade():
    c = sqlite3.connect("file:%s?mode=ro" % DB.replace("\\", "/"), uri=True)
    U = pd.read_sql("SELECT symbol, stunde, bedenken, felder FROM urteil WHERE form_ok=1 AND phase IN ('3a','3b')", c)
    c.close()
    Z = pd.read_csv(ZIEL, sep=";")
    M = pd.read_csv(MENGE, sep=";")[["teil", "symbol", "stunde"]]
    D = M.merge(Z, on=["symbol", "stunde"]).merge(U, on=["symbol", "stunde"])
    D = D.dropna(subset=["ertrag_s"]).sort_values(["stunde", "symbol"]).reset_index(drop=True)
    D["u"] = (D.bedenken >= 1).astype(int)
    D["b24"] = D.b24.astype(str).eq("True").astype(float)
    return D


def anova_icc(werte: pd.Series, gruppe: pd.Series) -> dict:
    """Einweg-ANOVA-Schätzer für ungleiche Gruppen (n0-Korrektur). -> Varianzanteile zwischen/innerhalb."""
    g = pd.DataFrame({"x": werte.to_numpy(float), "g": gruppe.to_numpy()})
    N, k = len(g), g.g.nunique()
    n_i = g.groupby("g").size()
    m_i = g.groupby("g").x.mean()
    m = g.x.mean()
    ssb = float((n_i * (m_i - m) ** 2).sum())
    ssw = float(((g.x - g.g.map(m_i)) ** 2).sum())
    msb, msw = ssb / (k - 1), ssw / (N - k)
    n0 = (N - (n_i ** 2).sum() / N) / (k - 1)
    sb2 = max((msb - msw) / n0, 0.0)
    return dict(N=N, k=k, n0=n0, sb=np.sqrt(sb2), sw=np.sqrt(msw), icc=sb2 / (sb2 + msw), sd=float(g.x.std(ddof=1)))


def orakel(D: pd.DataFrame, z: str, anteil: float, je_tag: bool) -> float:
    """Perfekte Auswahl: die schlechtesten `anteil` (je Tag oder gesamt) heißen 'Bedenken'. -> Mittel(ja) − Mittel(nein)."""
    if je_tag:
        r = D.groupby("tag")[z].rank(method="first", pct=False)
        n = D.groupby("tag")[z].transform("size")
        ja = (r - 0.5) / n <= anteil
    else:
        ja = (D[z].rank(method="first") - 0.5) / len(D) <= anteil
    return float(D.loc[ja, z].mean() - D.loc[~ja, z].mean())


def main():
    sha = hashlib.sha256(open(os.path.abspath(__file__), "rb").read()).hexdigest()[:16]
    p("SCHEIDEWEG FALL 4 — URSACHENPRÜFUNGEN · Werkzeug %s · Voranalyse_Scheideweg_Fall4_Ursachen_17_11.md §2 · alles AUSKUNFT" % sha)
    D = lade()
    mengen = {"b": D, "a": D[D.teil == "a_gemailt"].reset_index(drop=True)}

    p("\n0  REPRODUKTION B5 (R-R11) — muss g7_stufe3_messung.txt treffen (a +0,0102 p 0,483 · b −0,0333 p 0,359)")
    for n_, X in mengen.items():
        r = A.messe(X, X.u.to_numpy())
        p("   %s: n %d · Tage %d · Anteil Bedenken %.3f · Stat %+.4f · p %.3f · Band unten %+.4f" % (
            n_, len(X), X.tag.nunique(), X.u.mean(), r["stat"], r["p"], r["band_unten"]))

    p("\nP-U6  STREUUNG TAG GEGEN EINSTIEG (ANOVA, ungleiche Gruppen)")
    for n_, X in mengen.items():
        for z in ("ertrag_s", "ertrag24"):
            r = anova_icc(X[z], X.tag)
            f = 100 if z == "ertrag24" else 1
            e = " %" if z == "ertrag24" else " σ"
            p("   %s %-9s N %4d Tage %3d n0 %.2f · Streuung gesamt %.3f%s · zwischen Tagen %.3f%s · innerhalb %.3f%s · Tagesanteil %.1f %%" % (
                n_, z, r["N"], r["k"], r["n0"], f * r["sd"], e, f * r["sb"], e, f * r["sw"], e, 100 * r["icc"]))
    X = mengen["b"]
    mehr = X.groupby("tag").filter(lambda g: len(g) >= 2)
    p("   b: Tage mit ≥ 2 Einstiegen %d (Einstiege %d); Median Einstiege je Tag %.0f" % (
        mehr.tag.nunique(), len(mehr), X.groupby("tag").size().median()))

    p("\nP-U1  WAS IST AUSGESCHLOSSEN? (Orakel-Trennung als Maßstab, Auflösung aus den Selbsttests)")
    aufl = open(os.path.join(HIER, "g7_stufe3_anlage_mengen.txt"), encoding="utf-8").read()
    for n_, X in mengen.items():
        a = X.u.mean()
        ot = orakel(X, "ertrag_s", a, True)
        og = orakel(X, "ertrag_s", a, False)
        ot_r = orakel(X, "ertrag24", a, True)
        zeile = [l_ for l_ in aufl.splitlines() if l_.strip().startswith(n_ + " ")]
        p("   %s: Bedenken-Anteil %.3f · Orakel je Tag %+.3f σ (%+.2f %% roh) · Orakel gesamt %+.3f σ · Median σ_Tag %.2f %%" % (
            n_, a, ot, 100 * ot_r, og, 100 * X.sigma.median()))
        if zeile:
            p("      Auflösung (g7_stufe3_anlage_mengen.txt):", re.sub(r"\s+", " ", zeile[0].split("Fund G-Handel/G-Tag:")[1].split("·  ")[0]).strip())
    p("   S1 / S7 (Selbsttests, σ der Zielgröße): S1 0,2 σ 66 % · 0,3 σ 90 % · S7 0,2 σ 71 % · 0,3 σ 93 % (g7_stufe2_s1s3_selbsttest.txt, g7_s7_anlage.txt)")

    p("\nP-U3  IST DIE BEDENKEN-STUFE EINE TAGESSTIMMUNG?")
    rng = np.random.default_rng(20261117)
    for n_, X in mengen.items():
        r = anova_icc(X.u, X.tag)
        null = [anova_icc(pd.Series(rng.permutation(X.u.to_numpy())), X.tag)["icc"] for _ in range(200)]
        g = X.groupby("tag").u.agg(["size", "mean"])
        g2 = g[g["size"] >= 2]
        p("   %s: Tagesanteil der Bedenken %.1f %% (Null aus 200 Mischungen: Mittel %.1f %%, P95 %.1f %%) · Tage mit ≥ 2: %d, davon "
          "alle gleich %d (%.0f %%), gemischt %d" % (n_, 100 * r["icc"], 100 * np.mean(null), 100 * np.percentile(null, 95), len(g2),
                                                     int(((g2["mean"] == 0) | (g2["mean"] == 1)).sum()),
                                                     100 * ((g2["mean"] == 0) | (g2["mean"] == 1)).mean(),
                                                     int(((g2["mean"] > 0) & (g2["mean"] < 1)).sum())))
    p("   Verteilung Bedenken 0/1/2 (b): %s" % dict(mengen["b"].bedenken.value_counts().sort_index()))

    p("\nP-U2  WORAUF STÜTZT DAS LLM SEINE BEDENKEN? (Kennungen der Gründe, gezählt)")
    X = mengen["b"]
    zaehl, je = {}, Counter()
    wort = {"Trend": r"trend", "200-T-Schnitt/Durchschnitt": r"durchschnitt|200", "Abwärts/Rückgang": r"abwärts|rückgang|fallend",
            "Liquidation/Hebel": r"liquidat|hebel", "Ton/Stimmung": r"\bton\b|stimmung"}
    wz = {b: Counter() for b in (0, 1, 2)}
    for _, z in X.iterrows():
        f = json.loads(z.felder)
        je[z.bedenken] += 1
        for gr in f.get("gruende", []):
            k = str(gr.get("beleg", "?")).strip()
            k = "Meldung (E…)" if re.fullmatch(r"E\d+", k) else k
            k = k or "(leer)"
            zaehl.setdefault(k, Counter())[z.bedenken] += 1
            t = str(gr.get("grund", "")).lower()
            for w, rx in wort.items():
                if re.search(rx, t):
                    wz[z.bedenken][w] += 1
    p("   Urteile je Stufe: %s · je Urteil zwei Gründe" % dict(sorted(je.items())))
    p("   %-16s %s" % ("Beleg", "  ".join("Stufe %d (je 100 Urteile)" % b for b in (0, 1, 2))))
    for k in sorted(zaehl, key=lambda k_: -sum(zaehl[k_].values())):
        p("   %-16s %s" % (k, "  ".join("%22.1f" % (100 * zaehl[k][b] / je[b] if je[b] else 0) for b in (0, 1, 2))))
    p("   Wörter in den Gründen (je 100 Urteile): " + " · ".join(
        "%s %s" % (w, "/".join("%.0f" % (100 * wz[b][w] / je[b] if je[b] else 0) for b in (0, 1, 2))) for w in wort) + "  (Stufe 0/1/2)")
    stich = X.sample(8, random_state=17)
    p("   Stichprobe (8, zufällig, Saat 17) — erster Grund:")
    for _, z in stich.iterrows():
        g0 = json.loads(z.felder)["gruende"][0]
        p("     %s %-8s B%d [%s] %s" % (z.stunde[:10], z.symbol, z.bedenken, g0.get("beleg"), str(g0.get("grund"))[:150]))

    p("\nP-U5  SAGEN BEDENKEN DAS RISIKO? — Hauptgröße b24 (−5 %% vor +5 %% binnen 24 h), Tagesbahn, einseitig OBEN, Hinweis > P95")
    for n_, X in mengen.items():
        s, null = A.arm_handel_tage(X.u.to_numpy(), X.b24.to_numpy(), A.bahn_tage(X))
        p("   %s: b24 ja %.3f / nein %.3f · Stat %+.4f · Band P5/P95 %+.4f/%+.4f · p oben %.3f · %d Verschiebungen · %s" % (
            n_, X.loc[X.u == 1, "b24"].mean(), X.loc[X.u == 0, "b24"].mean(), s, np.percentile(null, 5), np.percentile(null, 95),
            float((null >= s).mean()), len(null), "HINWEIS (über P95)" if s > np.percentile(null, 95) else "kein Hinweis (im Band)"))

    p("\nP-U10  VORZEICHEN ALLER VORHANDENEN MESSUNGEN — nur zusammengestellt, kein neuer Blick")
    for z in (
            "S1 LLM       erwartet unten · +0,209 · Band −0,166/+0,165 · p 0,988 → VERKEHRT (über P95)         g7_stufe2_s1s3.txt",
            "S1 ohne LLM  erwartet unten · +0,214 (Zahl ● gleicher Tage)                → gleiche Seite wie LLM  Stufe 1 §4.3",
            "S7 (d)       erwartet oben  · t +0,18 · Grenze P96,5 +4,16 · p 0,464        → richtige Seite, im Band Stufe 1 §4.5",
            "S7w (e)      erwartet oben  · t −0,27 · p 0,563                              → falsche Seite, im Band  Stufe 1 §4.5",
            "S8           erwartet oben  · +0,170 · Band bis +0,678 · p 0,231 (Auskunft)  → richtige Seite, im Band g7_stufe2_s8.txt",
            "St3 a        erwartet unten · +0,0102 · p unten 0,483                        → falsche Seite, im Band  g7_stufe3_messung.txt",
            "St3 b        erwartet unten · −0,0333 · p unten 0,359                        → richtige Seite, im Band g7_stufe3_messung.txt",
            "N5           erwartet stützt > dagegen · 2025 −2,60 Pp · 2026 −3,95 Pp        → VERKEHRT                Memory N5 / Schritt7 §23.51",
            "M1 B stützend (ohne LLM) erwartet oben · t +1,84 · p 0,028 (roh)             → richtige Seite, Holm nicht E-173 / G18 M1 §7"):
        p("   " + z)


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass
    main()
    with open(AUS, "w", encoding="utf-8") as f_:
        f_.write("\n".join(TXT) + "\n")

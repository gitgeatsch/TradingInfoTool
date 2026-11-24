"""Ursache G-Handel 6,6 % (Selbsttest w8_liquiditaet_anlage.txt, Toleranz 6,5 %): Zufall der 1.000 Ziehungen oder Bauart?
Genauigkeitslauf: 4.000 Ziehungen, neuer Startwert, Nullwelt je Ziehung 400; Rate mit 95-%-Band (Wilson). Kein Blick auf die Liquidität.
    python w8_liquiditaet_ursache.py
"""
import os
import sys

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import w8_liquiditaet as W  # noqa: E402


def wilson(k, n, z=1.96):
    p = k / n; d = 1 + z * z / n
    m = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return 100 * p, 100 * (m - h), 100 * (m + h)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    rng = np.random.default_rng(20261123)
    H = W.hauptmenge(W.lade()); A = W.Anlage(H); z = H.ertrag_s.to_numpy()
    b, _ = W.anteile(H.x.to_numpy(), A)
    out = ["Genauigkeitslauf Selbsttest W-VIII Liquidität (Startwert 20261123, 4.000 Ziehungen, Nullwelt 400)"]
    for name, gen in (("G-Handel", lambda: W.g_handel(A, rng, H)), ("G-Asset+Zeit", lambda: W.g_asset_zeit(A, rng, H, b))):
        N = 4000; kh = kt = 0
        for _ in range(N):
            xg = gen(); S0 = A.S(xg, z)[0]
            kh += S0 > np.percentile(A.S(A.null_platzhalter(xg, rng, 400), z), 95)
            kt += S0 > np.percentile(A.S(A.null_tag(xg, rng, 400), z), 95)
        out.append("   %-14s HAUPT %.2f %% (95-%%-Band %.2f–%.2f) · im Tag %.2f %% (%.2f–%.2f)" % ((name,) + wilson(kh, N) + wilson(kt, N)))
        print(out[-1], flush=True)
    open(os.path.join(HIER, "w8_liquiditaet_ursache.txt"), "w", encoding="utf-8").write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()

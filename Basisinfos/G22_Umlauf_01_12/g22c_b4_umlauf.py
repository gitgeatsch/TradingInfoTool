"""G22 Strom C (01.12.2026) - wie stark haengt B4 an der GESPEICHERTEN Umlauf-Historie? Nur lesend (Messbasis am Desktop).

Bezug: B4 wie gemessen/betrieben mit voller CoinGecko-Umlaufreihe (cgh_nur, asof <= 7 T).
  V1 'nur Stichtag'  : Umlauf nur am Stichtag t, auch fuer t-1M und t-2M (= 24-h-Zwischenspeicher am Stichtag, Ersatzregel dauerhaft)
  V2 'ohne Umlauf'   : kein Umlauf -> Umsatz-Klasse (Ersatzregel im Code, = Weg C3)
Stichtage: alle Monatsersten, an denen der Bezug t-2M mit Umlauf hat (ab 2025-12-01) bis zum Ende der Messbasis.
"""
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, r"D:\CLAUDE_Projects\SoftwareProjekte\TradingInfoTool\Basisinfos\Spot_Voranalyse_04_10")
sys.argv = ["x", "-"]
import p18_voranalyse as P  # noqa: E402

MK = P.MK
K, U = P.G["K"], P.G["U"]
aus = set(P.G["SONDER"]) | {s for s in K.columns if s not in P.G["UNIV"]}
print("Messbasis bis", K.index.max().date(), "· Universum", len(P.G["UNIV"]))


def nur_stichtag(t):
    def u(s, m):
        h = MK._asof(MK.CGH.get(s), t)
        return h if h is not None else np.nan
    return u


def ohne(s, m):
    return np.nan


tage = [t for t in pd.date_range("2025-12-01", K.index.max(), freq="MS") if t in K.index]
summe = {"V1": [0, 0, 0, 0], "V2": [0, 0, 0, 0]}
for t in tage:
    voll = P.B4(K, U, aus, P.cgh_nur).fuenftel(t)
    for name, fn in (("V1", nur_stichtag(t)), ("V2", ohne)):
        z = P.B4(K, U, aus, fn).fuenftel(t)
        m = voll.merge(z, on="sym", suffixes=("_v", "_n"))
        m = m[m.q_v.notna() & m.q_n.notna()]
        d_q = int((m.q_v != m.q_n).sum())
        d_k = int((m.kl_v != m.kl_n).sum())
        u_raus = int(((m.q_v == 1) & (m.q_n != 1)).sum())
        u_neu = int(((m.q_n == 1) & (m.q_v != 1)).sum())
        for i, v in enumerate((len(m), d_q, d_k, u_raus + u_neu)):
            summe[name][i] += v
        hv = dict(voll.kl.value_counts())
        hn = dict(z.kl.value_counts())
        print("%s %s gemeinsam %3d · anderes Fuenftel %3d (%4.1f %%) · andere Klasse %3d · H/M/S %s/%s/%s -> %s/%s/%s · "
              "unteres Fuenftel verlassen %d / neu %d" % (
                  t.date(), name, len(m), d_q, 100.0 * d_q / max(len(m), 1), d_k,
                  hv.get("H", 0), hv.get("M", 0), hv.get("S", 0), hn.get("H", 0), hn.get("M", 0), hn.get("S", 0), u_raus, u_neu))
for name, (n, dq, dk, du) in summe.items():
    print("SUMME %s: %d Stichtag-Coins · anderes Fuenftel %d (%.1f %%) · andere Klasse %d · Wechsel am unteren Fuenftel %d" % (
        name, n, dq, 100.0 * dq / max(n, 1), dk, du))

# -*- coding: utf-8 -*-
"""SCHEIDEWEG Frage 1 (Fall 5, S8) - 17.11.2026: Termintage und 15-T-Bloecke je Zeitraum, NUR GEZAEHLT (keine Kurse, kein LLM).
    python -X utf8 Basisinfos/Rechenkern_02_10/scheideweg_s8_zaehlung.py   -> scheideweg_s8_zaehlung.txt (von Hand umgeleitet)
Weg 1: agent.zustaende.termine() = die Eingabe, die das LLM sah (Ablage mode=ro); Reproduktion A = g7_stufe2_s8.txt.
Weg 2: Rohlisten (agent.cycles FOMC, Rohzeilen reihe cpi/nfp) ohne zustaende. Nur lesend."""
def weg1():
    import os, sys
    from collections import Counter
    import pandas as pd
    PROJ = r"D:\CLAUDE_Projects\SoftwareProjekte\TradingInfoTool"
    sys.path.insert(0, PROJ)
    from agent import zustaende as Z  # noqa
    import messnorm  # noqa
    
    AB = Z.Ablage()
    BLOCK = messnorm._block(1)
    ZR = {"A Dez25-Okt26 (Stufe 1)": ("2025-12-01", "2026-10-31"),
          "B 2025 Jan-Nov (Stufe 5)": ("2025-01-01", "2025-11-30"),
          "C 2024": ("2024-01-01", "2024-12-31"),
          "D 2023 Feb-Dez": ("2023-02-01", "2023-12-31")}
    
    
    def abstand(tag):
        T = Z._T(tag)
        return {z.symbol: z.wert for z in Z.termine(AB, T) if z.wert is not None}
    
    
    for name, (von, bis) in ZR.items():
        tage = pd.date_range(von, bis)
        n = {t: abstand(t.strftime("%Y-%m-%d")) for t in tage}
        nah = Counter(a for t in tage for a, x in n[t].items() if x <= 1)
        m1 = [t for t in tage if min(n[t].values(), default=9) <= 1]
        f1 = [t for t in tage if n[t].get("fomc", 9) <= 1]
        f3 = [t for t in tage if n[t].get("fomc", 9) <= 3]
        bl = lambda xs: len(set((t - pd.Timestamp(von)).days // BLOCK for t in xs))  # noqa
        print("%-26s Tage %3d · Bloecke gesamt %2d · Termin<=1T je Art %s · irgendein<=1T: %d Tage in %d Bloecken · "
              "FOMC<=1T: %d Tage/%d Bl. · FOMC<=3T: %d Tage/%d Bl." % (
                  name, len(tage), bl(list(tage)), dict(nah), len(m1), bl(m1), len(f1), bl(f1), len(f3), bl(f3)))

def weg2():
    import sqlite3, sys
    from datetime import date, timedelta
    sys.path.insert(0, r"D:\CLAUDE_Projects\SoftwareProjekte\TradingInfoTool")
    from agent import cycles as C
    fomc = set(C.FOMC_ERKLAERUNG_2023_2025) | {e for _, e in C.FOMC_MEETING_DATES_2026}
    c = sqlite3.connect("file:D:/CLAUDE_Projects/SoftwareProjekte/TradingInfoTool/data/_sichten/sichten.db?mode=ro", uri=True)
    roh = {a: {date.fromisoformat(d) for (d,) in c.execute("select distinct datum from reihe where quelle='termin' and symbol=?", (a,))} for a in ("cpi", "nfp")}
    ZR = [("A", "2025-12-01", "2026-10-31"), ("B", "2025-01-01", "2025-11-30"), ("C", "2024-01-01", "2024-12-31"), ("D", "2023-02-01", "2023-12-31")]
    for n, v, b in ZR:
        v, b = date.fromisoformat(v), date.fromisoformat(b)
        tage = [v + timedelta(k) for k in range((b - v).days + 1)]
        je = {"fomc": [t for t in tage if t in fomc], "cpi": [t for t in tage if t in roh["cpi"]], "nfp": [t for t in tage if t in roh["nfp"]]}
        alle = sorted(set(sum(je.values(), [])))
        f3 = [t for t in tage if any(0 <= (f - t).days <= 2 for f in fomc)]
        bl = lambda xs: len({(t - v).days // 15 for t in xs})
        print(n, {k: len(x) for k, x in je.items()}, "irgendein:", len(alle), "Tage /", bl(alle), "Bl. · FOMC<=3T:", len(f3), "/", bl(f3), "Bl.")

if __name__ == "__main__":
    print("WEG 1 (zustaende.termine)"); weg1(); print("WEG 2 (Rohlisten)"); weg2()

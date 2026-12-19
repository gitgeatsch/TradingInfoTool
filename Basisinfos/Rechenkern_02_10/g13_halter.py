"""g13 Halterzahlen von Bitcoin je Zyklustief (E-330). Nur Beschreibung, vier Faelle, nach dem ersten Blick gerechnet. Liest nur."""
import pandas as pd, numpy as np
b = pd.read_csv("data/_ind/krypto/bitview.csv", parse_dates=["datum"]).set_index("datum")[:"2026-12-18"]; p = b.price
Z = {"2011": ("2011-06-08", "2011-11-18", "2013-12-04"), "2015": ("2013-12-04", "2015-01-14", "2017-12-16"), "2018": ("2017-12-16", "2018-12-15", "2021-11-08"), "2022": ("2021-11-08", "2022-11-21", "2025-10-06"), "jetzt": ("2025-10-06", None, "2026-12-18")}
G = {"Coins im Verlust >= 50 %": b.supply_in_loss_share >= 50, "Coins im Verlust >= 55 %": b.supply_in_loss_share >= 55, "Langzeithalter verkaufen mit Verlust (SOPR Monat < 1)": b.lth_sopr_1m < 1, "Kurs unter Einstand aller (MVRV < 1)": b.mvrv < 1, "Kurs unter Einstand der Langzeithalter": b.lth_mvrv < 1, "Minereinnahmen unter Haelfte (Puell < 0,5)": b.puell_multiple < .5}
for n, m in G.items():
    print("\n" + n)
    for z, (h, t, e) in Z.items():
        x = m[h:e]; x = x[x]
        if not len(x): print(f"   {z}: noch nie"); continue
        a = x.index[0]; tt = pd.Timestamp(t) if t else p[h:e].idxmin(); n365 = p.get(a + pd.Timedelta(days=365), np.nan)
        print(f"   {z}: zuerst {a:%d.%m.%Y} bei {p[a]:,.0f} $ ({p[a]/p[:a].max()-1:+.0%} vom Hoch) | Tief {(tt-a).days:+d} Tage spaeter, von da noch {p[a:e].min()/p[a]-1:+.0%} | ein Jahr spaeter {n365/p[a]-1:+.0%} | Tage erfuellt {len(x)}")
print("\nFalsche Alarme: Tage ab 2011 mit Coins im Verlust >= 55 % je Jahr:", (b.supply_in_loss_share >= 55)["2011":].groupby(lambda i: i.year).sum().to_dict())
print("Werte an den Tiefs und jetzt\n", b.loc[["2011-11-18", "2015-01-14", "2018-12-15", "2022-11-21", "2026-11-30", "2026-12-18"], ["supply_in_loss_share", "lth_sopr_1m", "mvrv", "lth_mvrv", "sth_mvrv", "puell_multiple", "realized_price", "price"]].round(2).to_string())

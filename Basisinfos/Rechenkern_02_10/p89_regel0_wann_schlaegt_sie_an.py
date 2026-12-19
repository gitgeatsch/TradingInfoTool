# -*- coding: utf-8 -*-
"""p89 - Wann schlaegt REGEL0 an? (Block R, 19.12.2026). BESCHREIBUNG DER EINGANGSLAGE, KEINE MESSUNG (E-216).

Nur Kurse VOR dem Signal; kein Ertrag, kein Ausgang. Frage (Nutzer 16.12., E-266): "da diese anschlaegt wenn der breite
markt kurz angestiegen ist" - gegen den Satz in E-199 "marktweite Signaltage folgen auf breite Rueckgaenge".
Markt = Median der Aenderung ueber alle Coins der stundenkurse.db; Vergleich = alle Stunden desselben Zeitraums.
Signalstunde = Einstiegsstunde - 1. Nur lesend."""
import csv, sqlite3, sys
from datetime import datetime, timedelta
from pathlib import Path
import numpy as np, pandas as pd

W = Path(__file__).resolve().parents[2]; NULL = datetime(2020, 1, 1)
d = sqlite3.connect(f"file:{(W/'data/stundenkurse.db').as_posix()}?mode=ro", uri=True)
t = pd.read_sql("select symbol, stunde, close from stundenkurse where stunde>='2023-12-01' and close>0", d)
p = t.pivot(index="stunde", columns="symbol", values="close").sort_index()
p.index = pd.to_datetime(p.index); p = p[~p.index.duplicated()].asfreq("h")
F = (3, 24, 72, 168)
eig = {h: p / p.shift(h) - 1 for h in F}
markt = {h: eig[h].median(axis=1) for h in F}


def zeige(name, sig):
    s = sig[sig.zeit.isin(p.index) & sig.symbol.isin(p.columns)].copy()
    je_tag = s.groupby(s.zeit.dt.date).size()
    s["n_tag"] = s.zeit.dt.date.map(je_tag)
    grund = (p.index >= s.zeit.min()) & (p.index <= s.zeit.max())
    print(f"\n{name}: {len(s)} Signale an {len(je_tag)} Tagen, {s.zeit.min()} bis {s.zeit.max()} ({len(sig)-len(s)} ohne Reihe)")
    for h in F:
        g = markt[h][grund].dropna(); m = markt[h].reindex(s.zeit).to_numpy()
        ei = np.array([eig[h].at[z, x] for z, x in zip(s.zeit, s.symbol)])
        tag = pd.Series(m, index=s.zeit.dt.date.values).groupby(level=0).mean()
        gr = pd.Series(m)[(s.n_tag > 20).to_numpy()]; tg = tag[[je_tag[x] > 20 for x in tag.index]]
        print(f"  davor {h:3d} h: Markt gestiegen bei {np.nanmean(m>0)*100:3.0f} % der Signale ({np.nanmean(tag>0)*100:3.0f} % der Signaltage), sonst {np.mean(g>0)*100:3.0f} % aller Stunden | "
              f"Markt Median {np.nanmedian(m)*100:+5.2f} % gegen {g.median()*100:+5.2f} % | eigener Coin gestiegen {np.nanmean(ei>0)*100:3.0f} %, Median {np.nanmedian(ei)*100:+5.2f} % | "
              f"Tage > 20 Signale: gestiegen {np.mean(gr>0)*100:3.0f} % der Signale, {np.mean(tg>0)*100:3.0f} % der {len(tg)} Tage")


def lies(pf):
    r = pd.read_csv(W / pf, sep=";", encoding="utf-8")
    r["zeit"] = pd.to_datetime(r.signalstunde) if "signalstunde" in r else [NULL + timedelta(hours=int(x) - 1) for x in r.stunde]
    return r


def zusatz(name, sig, dateien):
    """Nachtrag nach der Gegenpruefung 19.12.: 12 h, die Tage davor OHNE den letzten Tag (72 bis 24 h), der Coin gegen den
    Markt; wahlweise mit den uebrigen 537 Coins (stundenkurse_alle.db), weil die Betriebsrechnung dort die meisten Signale hat."""
    teile = []
    for f in dateien:
        c = sqlite3.connect(f"file:{(W/'data'/f).as_posix()}?mode=ro", uri=True)
        teile.append(pd.read_sql("select symbol, stunde, close from stundenkurse where stunde>=? and stunde<'2026-12-01' and close>0", c,
                                 params=((sig.zeit.min() - timedelta(days=9)).strftime("%Y-%m-%d"),)))
    k = pd.concat(teile).drop_duplicates(["symbol", "stunde"]).pivot(index="stunde", columns="symbol", values="close").sort_index()
    k.index = pd.to_datetime(k.index); k = k.asfreq("h")
    s = sig[sig.zeit.isin(k.index) & sig.symbol.isin(k.columns)]
    grund = (k.index >= s.zeit.min()) & (k.index <= s.zeit.max())
    nt = sig.groupby(sig.zeit.dt.date).size(); viel = s.zeit.dt.date.map(nt).to_numpy() > 20
    print(f"\nZUSATZ {name}: {len(s)} von {len(sig)} Signalen abgedeckt, {k.shape[1]} Coins")
    for txt, a, b in (("3 h", 0, 3), ("12 h", 0, 12), ("24 h", 0, 24), ("72 h", 0, 72), ("168 h", 0, 168), ("72 bis 24 h davor", 24, 72)):
        e = k.shift(a) / k.shift(b) - 1; m = e.median(axis=1)
        ms = m.reindex(s.zeit).to_numpy(); es = e.to_numpy()[k.index.get_indexer(s.zeit), k.columns.get_indexer(s.symbol)]
        ok = ~np.isnan(es) & ~np.isnan(ms)
        print(f"  {txt:18s} Markt gestiegen {np.mean(ms[ok]>0)*100:3.0f} % gegen {np.mean(m[grund].dropna()>0)*100:3.0f} % aller Stunden | "
              f"Tage > 20 Signale {np.mean(ms[ok & viel]>0)*100:3.0f} %, uebrige {np.mean(ms[ok & ~viel]>0)*100:3.0f} % | Coin staerker als Markt {np.mean(es[ok]>ms[ok])*100:3.0f} %")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    zeige("Referenz (Messung 2024-26)", lies("data/_g7/regel0/a_referenz_nachgerechnet.csv"))
    zeige("Lange Historie ab 2019", lies("data/_hist/einstiege_R1_2019-06.csv"))
    zeige("Betriebsrechnung", lies("data/_g7/regel0/b_einstiege_betrieb.csv"))
    zusatz("Referenz", lies("data/_g7/regel0/a_referenz_nachgerechnet.csv"), ["stundenkurse.db"])
    zusatz("Betriebsrechnung, alle Coins", lies("data/_g7/regel0/b_einstiege_betrieb.csv"), ["stundenkurse.db", "stundenkurse_alle.db"])

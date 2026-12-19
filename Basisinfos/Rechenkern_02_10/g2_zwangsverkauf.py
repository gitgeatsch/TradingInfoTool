"""g2 Konzeptpruefung - S1: Rueckprall nach Zwangsverkauf gegen Nachricht. Vorab: Vorabfestlegung_Konzeptpruefung_19_12.md"""
import warnings; warnings.filterwarnings("ignore")
import sqlite3, numpy as np, pandas as pd
from r1_diagnose import RASTER
P = np.load("data/_r1/panel.npz"); sy = list(P["symbole"]); C = P["c"].astype(float); OI = P["oi"].astype(float); V = P["v"].astype(float) * C; T = len(C); rg = np.random.default_rng(7)
r1 = np.diff(np.log(C), axis=0, prepend=np.nan); mk = np.nanmean(np.where(np.isfinite(r1), np.clip(r1, -.5, .5), np.nan), 1); M = np.nancumsum(mk); m24 = pd.Series(M).diff(24); sd = m24.rolling(24 * 90, min_periods=24 * 45).std().shift(24); z = (m24 / sd).to_numpy()
doi = np.full_like(OI, np.nan); doi[24:] = np.log(OI[24:] / OI[:-24]); doi = np.where(np.abs(doi) < 2, doi, np.nan); dk = np.nanmedian(doi, 1); fu = np.nanmedian(P["fu"], 1); vs = np.nanmedian(V, 1); um = pd.Series(np.nansum(np.where(np.isfinite(V), V, 0), 1)); um = (um.rolling(24).sum() / um.rolling(24 * 30).sum() * 30).to_numpy()
c = sqlite3.connect("file:data/messdaten.db?mode=ro", uri=True); q = pd.read_pickle("data/_g1/panel.pkl")["Z"]; nd = np.log(q["Nasdaq"]).diff(); nd = nd / nd.rolling(60).std(); tn = nd.reindex(pd.date_range("2021-01-01", RASTER[-1].normalize())).ffill(limit=3)
def ereignis(sw):
    o, lz = [], -999
    for t in np.where(z <= sw)[0]:
        if t - lz >= 72 and t + 74 < T: o.append(t)
        lz = t
    return np.array(o)
J = [sy.index(x) for x in ("BTC", "ETH")]; mn = np.exp(M)
def nach(t, h): return dict(Korb=np.array([np.nanmean(np.clip(C[a + 1 + h] / C[a + 1] - 1, -.9, 1.5)) for a in t]), BTC=C[t + 1 + h, J[0]] / C[t + 1, J[0]] - 1, ETH=C[t + 1 + h, J[1]] / C[t + 1, J[1]] - 1)
def rk(a, b): m = np.isfinite(a) & np.isfinite(b); return np.corrcoef(pd.Series(a[m]).rank(), pd.Series(b[m]).rank())[0, 1], m.sum()
for sw in (-2., -1.5):
    t = ereignis(sw); jahr = RASTER.year.to_numpy()[t]; ND = tn.reindex(RASTER[t].normalize() - pd.Timedelta(days=0)).to_numpy(); print(f"== Sturz ≤ {sw} Schwankungen: {len(t)} Episoden, je Jahr", dict(zip(*np.unique(jahr, return_counts=True))), f"| Marktrueckgang typ {np.median(m24.to_numpy()[t])*100:.1f}%, Kontrakte typ {np.nanmedian(dk[t])*100:.1f}%")
    for h in (24, 72):
        y = nach(t, h); al = np.arange(3000, T - 74, 24); g = nach(al, h)
        for n, v in y.items():
            b = [rg.choice(v, len(v)).mean() for _ in range(4000)]; s = [f"{nm} {rk(x, v)[0]:+.2f} (p {np.mean([abs(rk(rg.permutation(x), v)[0]) >= abs(rk(x, v)[0]) for _ in range(1000)]):.2f})" for nm, x in (("Kontraktabbau", -dk[t]), ("Sturztiefe", -z[t]), ("Funding", fu[t]), ("Umsatz", um[t]), ("Aktien fallen", -ND))]
            hi = -dk[t] >= np.nanmedian(-dk[t]); print(f"  {h}h {n:5s} Mittel {v.mean()*100:+.2f}% [{np.percentile(b,2.5)*100:+.2f};{np.percentile(b,97.5)*100:+.2f}] gewoehnlich {np.nanmean(g[n])*100:+.2f}% im Plus {(v>0).mean():.0%} | viel Abbau {v[hi].mean()*100:+.2f}% wenig {v[~hi].mean()*100:+.2f}% | Rang: " + ", ".join(s) + " | je Jahr " + " ".join(f"{j}:{v[jahr==j].mean()*100:+.1f}" for j in np.unique(jahr)))

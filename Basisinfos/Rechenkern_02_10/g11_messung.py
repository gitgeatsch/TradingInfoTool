"""g11 Neue Indikatorreihen (E-330, Vorabfestlegung Geldfluss Nachtrag 9). selbsttest | wenden | vorlauf | fonds. Liest nur. Urteil nur mit Daten bis 30.11.2026 (E-200)."""
import json, sys, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
ENDE = pd.Timestamp("2026-11-30"); rg = np.random.default_rng(330); KAL = pd.date_range("1975-01-01", ENDE)
TOP = ["2013-12-04", "2017-12-16", "2021-11-08", "2025-10-06"]; TIEF = ["2011-11-18", "2015-01-14", "2018-12-15", "2022-11-21"]
def tag(s): s = s[s.index <= ENDE]; r = s.reindex(s.index.union(KAL)).ffill().reindex(KAL); r[r.index > s.index[-1] + pd.Timedelta(days=200)] = np.nan; return r
def rang(x): return x.rolling(1826, min_periods=730).rank(pct=True)
def formen(N):
    F = {}
    for n, s in N.items(): x = tag(s); F[n, "Stand"] = rang(x); F[n, "Aenderung 3 M"] = rang(x - x.shift(91))
    return F
def preise():
    D = pd.DataFrame(json.load(open("data/_g7w/cm_fluss.json"))); d = D[D.asset == "btc"]; Z = pd.read_pickle("data/_g1/panel.pkl")["Z"]
    return {"Bitcoin": pd.Series(pd.to_numeric(d.PriceUSD, errors="coerce").to_numpy(), pd.to_datetime(d.time.str[:10])).dropna().sort_index(), "Nasdaq": Z["Nasdaq"].dropna(), "Gold": Z["Gold"].dropna()}
def ziele():
    Y = {}
    for n, p in preise().items():
        l = np.log(p[p > 0]); l = l[~l.index.duplicated()].reindex(KAL).ffill(limit=6); Y[n] = (l.shift(-31) - l.shift(-1)).where(KAL <= ENDE - pd.Timedelta(days=31))
    return Y
from scipy.stats import norm
def ersatz(Y, S, schritt=7):
    """Kuenstliche Ertragsreihen: gleiche Traegheit wie das Original, zufaellige Phasen, gemeinsame Phasen fuer alle Ziele."""
    W = KAL[::schritt]; R = {}
    for z, y in Y.items():
        q = y.reindex(W); i = np.flatnonzero(q.notna()); q = q.iloc[i[0]:i[-1] + 1].ffill(); g = norm.ppf((q.rank() - .5) / len(q)).astype(np.float32); n = len(g); f = np.abs(np.fft.rfft(g, 2 * n)) / np.sqrt(2); ph = np.random.default_rng(99).random((S, 4000))[:, :len(f)] * 2 * np.pi if len(f) <= 4000 else np.random.default_rng(99).random((S, len(f))) * 2 * np.pi
        e = np.fft.irfft(f * np.exp(1j * ph), 2 * n)[:, :n].astype(np.float32) * np.sqrt(2); R[z] = (i[0], g, e)
    return R
def vorlauf(F, Y, E=None, S=1000):
    W = KAL[::7]; E = E or ersatz(Y, S); Z = []; K = []
    for (n, f), x in F.items():
        a = x.reindex(W).to_numpy()
        for z, (i0, g, e) in E.items():
            u = a[i0:i0 + len(g)]; m = ~np.isnan(u); N = m.sum()
            if N < 258: Z.append((n, f, z, N) + (np.nan,) * 4); continue
            u = pd.Series(u[m]).rank().to_numpy(); c = lambda p, q: np.corrcoef(p, q)[0, 1]; gm = g[m]; su = ((u - u.mean()) / u.std()).astype(np.float32); em = e[:, m]; nl = em @ su / N / em.std(axis=1); sd = nl.std(); h = N // 2; r = c(u, gm)
            Z.append((n, f, z, N, r, r / sd, c(u[:h], gm[:h]), c(u[h:], gm[h:]))); K.append(nl / sd)
    T = pd.DataFrame(Z, columns=["Reihe", "Form", "Ziel", "Wochen", "rho", "z", "Haelfte 1", "Haelfte 2"])
    mx = np.max(np.abs(np.stack(K)), axis=0); ok = T.z.notna(); T.loc[ok, "p gemeinsam"] = [np.mean(mx >= abs(v)) for v in T.z[ok]]; T.loc[ok, "p einzeln"] = [np.mean(np.abs(q) >= abs(v)) for q, v in zip(K, T.z[ok])]
    return T, mx
def wenden(F, druck=True):
    G = {k: x for k, x in F.items() if k[1] == "Stand"}; t = [pd.Timestamp(q) for q in TOP + TIEF]; a0, b0 = pd.Timestamp("2011-09-01"), ENDE; L = (b0 - a0).days
    A = {k: x[a0:b0].to_numpy() for k, x in G.items()}; o = np.array([(q - a0).days for q in t])
    def tr(v, off):
        w = v[(o + off) % L]; h, l = w[:4], w[4:]; h, l = h[~np.isnan(h)], l[~np.isnan(l)]; return None if len(h) < 3 or len(l) < 3 else (h.min() > l.max()) or (h.max() < l.min())
    Z = [dict(Reihe=k[0], **{f"Hoch {q[:4]}": v[(pd.Timestamp(q) - a0).days] for q in TOP}, **{f"Tief {q[:4]}": v[(pd.Timestamp(q) - a0).days] for q in TIEF}, heute=v[L], trennt=tr(v, 0), robust=sum(bool(tr(v, d)) for d in (-30, -14, 0, 14, 30))) for k, v in A.items()]
    T = pd.DataFrame(Z); g = [k for k, v in A.items() if tr(v, 0) is not None]; nl = np.array([sum(bool(tr(A[k], d)) for k in g) for d in range(120, L - 120, 3)]); return T, len(g), nl
def fonds(N, Y):
    EE = ersatz({"Bitcoin": Y["Bitcoin"]}, 2000, 1); x = tag(N["Vermoegensverwalter netto Bitcoin"]); P = Y["Bitcoin"]
    for nm, q in (("Stand", x), ("Aenderung 4 Wochen", x - x.shift(28))):
        r = q.rolling(730, min_periods=365).rank(pct=True); l = np.where(r > .8, 1, np.where(r < .2, -1, 0)); m = (r.notna() & P.notna()).to_numpy(); l, y = l[m], P[m].to_numpy(); st = lambda a: y[a == 1].mean() - y[a == -1].mean(); d = st(l); i = np.flatnonzero(m); i0, g, e = EE["Bitcoin"]; e = e[:, i - i0]; so = np.sort(y); yk = so[np.argsort(np.argsort(e, axis=1), axis=1)]; w = yk[:, l == 1].mean(axis=1) - yk[:, l == -1].mean(axis=1)
        print(f"{nm}: ab {KAL[m][0]:%m/%Y}, Bloecke zu 90 T {len(l)/90:.0f} | viel minus wenig {d*100:+.1f} Punkte in 30 Tagen, p {np.mean(np.abs(w-w.mean())>=abs(d-w.mean())):.3f}, Zufallsstreuung {w.std()*100:.1f} | im Plus nach viel {np.mean(y[l==1]>0):.0%}, wenig {np.mean(y[l==-1]>0):.0%}, immer {np.mean(y>0):.0%}")
if __name__ == "__main__":
    was = sys.argv[1]; Y = ziele()
    if was == "selbsttest":
        W = KAL[::7]; treffer = hit = ein = anz = 0; n = 100; E = ersatz(Y, 600)
        for i in range(n):
            F = {}
            for j in range(40):
                ph = rg.choice([.95, .98, .995]); e = rg.standard_normal(len(KAL) // 7 + 1); s = np.zeros(len(e))
                for q in range(1, len(e)): s[q] = ph * s[q - 1] + e[q]
                ab = rg.choice([0, 900, 1800, 2100]); F[j, "x"] = pd.Series(np.r_[np.full(ab, np.nan), s[ab:]][:len(W)], W)
            T, _ = vorlauf(F, Y, E); treffer += T["p gemeinsam"].min() < .05; ein += (T["p einzeln"] < .05).sum(); anz += T.z.notna().sum()
            if i < 40:  # gepflanzt: eine Reihe kennt den Ertrag teilweise
                y = Y["Nasdaq"].reindex(W); F[0, "x"] = pd.Series(.25 * ((y - y.mean()) / y.std()).fillna(0).to_numpy() + F[1, "x"].fillna(0).to_numpy() / 5, W); T, _ = vorlauf(F, Y, E); hit += T[(T.Reihe == 0) & (T.Ziel == "Nasdaq")]["p gemeinsam"].iloc[0] < .05
        print(f"Selbsttest: Fehlalarm {treffer}/{n} (Soll rund 5), Einzeltests {ein/anz:.1%} (Soll 5 %), gepflanzter Zusammenhang gefunden {hit}/40")
    else:
        import g10_basis as GB; F = formen(GB.N)
        if was == "wenden":
            T, g, nl = wenden(F); k = [c for c in T if c[:4] in ("Hoch", "Tief") or c == "heute"]; T[k] = (T[k] * 100).round(); T["Kurs"] = T.Reihe.isin(GB.PREIS); u = set(GB.N) - GB.PREIS; _, gu, nu = wenden({a: b for a, b in F.items() if a[0] in u}); eu = (T[~T.Kurs].trennt == True).sum(); print("ohne Reihen mit Bitcoin-Kurs: pruefbar", gu, "trennt", eu, "Zufall", nu.mean().round(1), "95 %", np.percentile(nu, 95), "p", np.mean(nu >= eu).round(3)); T.to_csv("data/_ind/wenden.csv", index=False); print(T.to_string(index=False, na_rep="-", float_format=lambda v: f"{v:.0f}")); e = (T.trennt == True).sum(); print("pruefbar", g, "| trennt", e, "| Zufall Mittel", nl.mean().round(1), "95 %", np.percentile(nl, 95), "p", np.mean(nl >= e).round(3))
        if was == "vorlauf":
            T, mx = vorlauf(F, Y); T["nachtraeglich geaendert"] = T.Reihe.isin(GB.REV); T["enthaelt Kurs"] = T.Reihe.isin(GB.PREIS); T.to_csv("data/_ind/vorlauf.csv", index=False); print("Tests", T.z.notna().sum(), "von", len(T), "| groesster Zufallswert, 95 %:", np.percentile(mx, 95).round(2)); print(T.sort_values("p gemeinsam").head(25).to_string(index=False, float_format=lambda v: f"{v:.3f}")); print("einzeln p < 0,05:", (T["p einzeln"] < .05).sum(), "erwartet", round(T.z.notna().sum() * .05))
        if was == "fonds": fonds(GB.N, Y)

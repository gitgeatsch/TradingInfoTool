"""g5 Teil H: Geruest, Vergangenheit nachgespielt. Vorab: Vorabfestlegung_Geldfluss_Geruest_19_12.md Teil H, Nachtrag 4"""
from g4_basis import *
from g4_basis import _c
rg = np.random.default_rng(50); cash = R["Cash"].fillna(0).apply(np.expm1); SY = lambda s: etf(s)
KL = {"US-Aktien": P["US-Aktien"], "Gold": P["Gold"], "Rohstoffe": P["Rohstoffe breit"], "Bitcoin": P["Bitcoin"], "Ethereum": P["Ethereum"]}; KL = {k: x[:"2026-09-03"] for k, x in KL.items()}  # Gegenpruefung 19.12.: ETF-Kurse enden am 03.09.2026
KR = {"Bitcoin", "Ethereum"}
def anteil(p, krypto, v="H3", fen=60, hor=(21, 63, 126, 252), tag=0):
    p = p.ffill(limit=7); l = np.log(p); r = l.diff(); tr = sum((l > l.shift(h)).astype(float) for h in hor) / len(hor); vol = r.rolling(fen, min_periods=fen - 10).std(); ge = (vol.rolling(756, min_periods=252).median() / vol).clip(upper=1.)
    hi = p.rolling(2600, min_periods=250).max(); seit = pd.Series(np.arange(len(p)), p.index) - pd.Series(np.where(p >= hi, np.arange(len(p)), np.nan), p.index).ffill(); bo = (p <= .6 * hi) & (seit >= 252); gu = l.shift(252).notna() & ge.notna()
    w = {"H0": gu * 1., "H1": ge, "H2": ge * tr, "H3": ge * (tr.where(~(bo & krypto), tr.clip(lower=.5)))}[v].where(gu)
    w = w.where(pd.Series(p.index.dayofweek == tag, p.index)).ffill(limit=8).where(gu); return w.shift(1), np.expm1(r)
def lauf(v, nur=None, **k):
    W, Q = {}, {}
    for n, p in KL.items():
        if nur is None or n in nur: W[n], Q[n] = anteil(p, n in KR, v, **k)
    W, Q = pd.DataFrame(W), pd.DataFrame(Q); n = W.notna().sum(axis=1); w = W.fillna(0).div(n.where(n > 0), axis=0); s = W.first_valid_index(); ret = (w * Q.fillna(0)).sum(axis=1) + (1 - w.sum(axis=1)) * cash; um = w.diff().abs(); ko = sum(um[c] * (.015 if c in KR else .0025) for c in w).fillna(0); return ret[s:], w[s:], ko[s:]
def mass(x): x = x.dropna(); e = (1 + x).cumprod(); j = len(x) / 260; ex = x - cash.reindex(x.index); return (e.iloc[-1] ** (1 / j) - 1) * 100, (e / e.cummax() - 1).min() * 100, ex.mean() / ex.std() * np.sqrt(260)
def band(a, b, bl=60, n=2000):
    a, b = a[:"2026-09-03"].dropna(), b[:"2026-09-03"].dropna(); a, b = a.align(b, join="inner"); c_ = cash.reindex(a.index).to_numpy(); a, b = a.to_numpy() - c_, b.to_numpy() - c_; N = len(a); o = []
    for _ in range(n): i = (rg.integers(0, N, N // bl + 1)[:, None] + np.arange(bl)).ravel()[:N] % N; o.append(a[i].mean() / a[i].std() - b[i].mean() / b[i].std())
    return np.percentile(np.array(o) * np.sqrt(260), [5, 95])
EP = (("gesamt", "2007", "2026-09-03"), ("bis 2019", "2007", "2019-12-31"), ("2020-22", "2020", "2022-12-31"), ("2023-26", "2023", "2026-09-03"))
def konst(w, nur=None): # HZ: gleicher mittlerer Anteil je Klasse, unveraendert
    r0, w0, _ = lauf("H0", nur); Q = pd.DataFrame({n: np.expm1(np.log(KL[n].ffill(limit=7)).diff()) for n in w.columns}); m = (w.sum() / w0[w.columns].sum()); wz = w0[w.columns] * m; return (wz * Q.reindex(w.index).fillna(0)).sum(axis=1) + (1 - wz.sum(axis=1)) * cash.reindex(w.index), m
def bericht(nm, nur=None):
    print(f"== {nm}"); X = {v: lauf(v, nur) for v in ("H0", "H1", "H2", "H3")}; hz, m = konst(X["H3"][1], nur); rz = {v: x[0]["2007":] for v, x in X.items()}; rz["HZ"] = hz["2007":]; st = max(x.index[0] for x in rz.values())
    for v, x in rz.items():
        o = []
        for e, a, b in EP:
            y = x[a:b]
            if len(y) < 200: o.append(f"{e}: -"); continue
            q = mass(y); o.append(f"{e}: {q[0]:+6.1f}%/J, Rueckgang {q[1]:5.0f}%, Guete {q[2]:+.2f}")
        z = ""
        if v not in ("H0",): d = band(x, rz["H0"]); z += f" | gegen Halten {d[0]:+.2f}..{d[1]:+.2f}"
        if v in ("H1", "H2", "H3"): d = band(x, rz["HZ"]); z += f" | gegen gleichen festen Anteil {d[0]:+.2f}..{d[1]:+.2f}"; kk = X[v][2]["2007":]; z += f" | investiert {X[v][1].sum(axis=1)['2007':].mean():.0%}, Kosten {kk.sum()/(len(kk)/260)*100:.1f} %/J"
        print(f"   {v}: " + " · ".join(o) + z)
    return X, rz
X, rz = bericht("Geruest, alle fuenf Klassen")
for n in KL: bericht(n + " allein", [n])
print("== Reaktion auf Brueche (Anteil H3 je Klasse in % des Platzes: am Tag / +5 / +20 / +60; Ertrag bis +60 Geruest gegen Halten)"); w3 = X["H3"][1]; w0 = X["H0"][1]; q = (w3 / w0.where(w0 > 0) * 100).round(0)
for d in ("2020-02-19", "2020-03-23", "2021-11-10", "2022-01-03", "2022-05-04", "2022-11-08", "2022-11-21", "2024-03-14", "2025-04-02", "2025-10-06"):
    i = BD.get_loc(pd.Timestamp(d)); t = [BD[min(i + k, N_ - 1)] for N_ in (len(BD),) for k in (0, 5, 20, 60)]; g = lambda x: (1 + x[t[0]:t[3]].iloc[1:]).prod() - 1; print(f"   {d}: " + " · ".join(f"{c} " + "/".join(f"{q[c].get(z, np.nan):.0f}" for z in t) for c in q) + f" | {g(rz['H3'])*100:+.1f}% gegen {g(rz['H0'])*100:+.1f}%")
print("   Stand 03.09.2026:", q.iloc[-1].to_dict())
print("== Empfindlichkeit H3 alle Klassen (Guete gesamt / bis 2019 / 2020-22 / 2023-26; Halten:", " / ".join(f"{mass(rz['H0'][a:b])[2]:.2f}" for _, a, b in EP), ")")
for nm, k in (("Fenster 30", dict(fen=30)), ("Fenster 120", dict(fen=120)), ("ohne 1 M", dict(hor=(63, 126, 252))), ("ohne 3 M", dict(hor=(21, 126, 252))), ("ohne 6 M", dict(hor=(21, 63, 252))), ("ohne 12 M", dict(hor=(21, 63, 126))), *((f"Tag {t}", dict(tag=t)) for t in range(1, 5))): r_ = lauf("H3", **k)[0]["2007":]; print(f"   {nm:12s} " + " / ".join(f"{mass(r_[a:b])[2]:.2f}" for _, a, b in EP) + f"  Rueckgang {mass(r_)[1]:.0f}%")
print("== neue Positionen einzeln, H0 gegen H2/H3 (Guete, Rueckgang)")
for nm, s, kr in (("Welt-ETF (ueber VT)", "VT", 0), ("Amazon", "AMZN", 0), ("Microsoft", "MSFT", 0), ("Exxon Mobil", "XOM", 0), ("Brent-Oel (ueber USO)", "USO", 0), ("Uniswap", "UNI", 1), ("Uniswap", "UNIUSDT", 1)):
    p = etf(s)
    if p.notna().sum() < 600: print("  ", nm, s, "zu wenig Kurse", p.notna().sum()); continue
    o = []; 
    for v in ("H0", "H2", "H3"): w, r = anteil(p, bool(kr), v); a = w.first_valid_index(); y = (w * r.fillna(0) + (1 - w) * cash)[a:p.last_valid_index()]; z = mass(y); o.append((v, y, f"{v} {z[0]:+.1f}%/J Rueckgang {z[1]:.0f}% Guete {z[2]:+.2f}"))
    d = band(o[1][1], o[0][1]); w, _ = anteil(p, bool(kr), "H3"); print(f"   {nm:22s} ab {a:%m/%y} " + " · ".join(x[2] for x in o) + f" | H2 gegen Halten {d[0]:+.2f}..{d[1]:+.2f} | letzter Anteil {w[p.last_valid_index()]:.0%} ({p.last_valid_index():%d.%m.%y})")
def netto(v, nur=None, kosten=True):
    """Gegenpruefung 19.12.: echter woechentlicher Ausgleich mit Kursdrift, Kosten auf jeden Umschlag - auch beim Halten"""
    _, w, _ = lauf(v, nur); Q = pd.DataFrame({n: np.expm1(np.log(KL[n].ffill(limit=7)).diff()) for n in w}).reindex(w.index).fillna(0).to_numpy(); c = cash.reindex(w.index).fillna(0).to_numpy(); z = w.to_numpy(); k = np.array([.015 if n in KR else .0025 for n in w]); h = np.zeros(z.shape[1]); o = np.zeros(len(z)); alt = np.full(z.shape[1], -1.)
    for i in range(len(z)):
        ko = 0.
        if w.index[i].dayofweek == 1 or not np.allclose(z[i], alt): ko = (np.abs(z[i] - h) * k).sum() if kosten else 0.; h = z[i].copy(); alt = z[i]
        g = (h * Q[i]).sum() + (1 - h.sum()) * c[i]; o[i] = (1 + g) * (1 - ko) - 1; h = h * (1 + Q[i]) / (1 + g)
    return pd.Series(o, w.index)["2007":]
print("== Nach Kosten (0,25 % / 1,5 %), woechentlicher Ausgleich auf beiden Seiten")
for nm, nur in (("alle fuenf", None), ("ohne Krypto", ["US-Aktien", "Gold", "Rohstoffe"]), ("nur Bitcoin", ["Bitcoin"])):
    a, b = netto("H2", nur), netto("H0", nur); d = band(a, b); print(f"   {nm}: " + " | ".join(f"{e} Trend {mass(a[x:y])[0]:+.0f}%/J {mass(a[x:y])[1]:.0f}% {mass(a[x:y])[2]:.2f} gegen Halten {mass(b[x:y])[0]:+.0f}%/J {mass(b[x:y])[1]:.0f}% {mass(b[x:y])[2]:.2f}" for e, x, y in EP) + f" | Band Guete {d[0]:+.2f}..{d[1]:+.2f}")
pd.DataFrame(rz).to_csv("data/_g4/geruest.csv")

# -*- coding: utf-8 -*-
"""r1_regel1 - Regel1: Lage-Urteil (Markt) x Auswahl (Coin), monatlich vorwaerts gelernt (Vorabfestlegung_Regel1_19_12.md, Teil B).
Anker jede 4. Stunde; Einstieg 1 h nach dem Anker (wie REGEL0); Ertrag 24 h (72 h Auskunft) brutto.   python r1_regel1.py [echt|null|pflanze]"""
import sys, time
from pathlib import Path
import numpy as np, pandas as pd

W = Path(__file__).resolve().parents[2]; D = W / "data"; sys.path.insert(0, str(Path(__file__).parent))
from r1_diagnose import RASTER, lage, spanne  # noqa: E402
SCHRITT = 4; LUECKE = 8 * 24; RUHE = 48; ANTEIL = 0.01; LAM = (1e2, 1e3, 1e4, 1e5); UMSATZ = 1e6
roll = lambda x, n, f="mean", m=None: getattr(pd.DataFrame(x).rolling(n, min_periods=m or n // 2), f)().to_numpy(np.float32)


def bau():
    P = np.load(D / "_r1/panel.npz"); C = P["c"]; N = C.shape[1]; J = {s: j for j, s in enumerate(P["symbole"])}
    def vor(x, h): e = np.full_like(x, np.nan); e[h:] = x[h:] / x[:-h] - 1; return e
    def nach(h):
        e = np.full_like(C, np.nan); e[:-h - 1] = C[h + 1:] / C[1:-h] - 1; return np.clip(e, -.9, 3)
    Y = {h: nach(h) for h in (24, 72)}
    r1 = np.clip(vor(C, 1), -.5, .5); vol = roll(r1, 720, "std", 480) * np.sqrt(24)
    um = np.where(np.isfinite(P["q"]), P["q"], P["v"] * C); um24 = roll(um, 24, "sum", 12); um720 = roll(um, 720, "mean", 360) * 24
    ok = np.isfinite(C) & (um720 >= UMSATZ) & np.isfinite(vol) & (vol > .002) & (np.cumsum(np.isfinite(C), 0) >= 2160)
    f = {f"ret{h}": vor(C, h) / (vol * np.sqrt(h / 24)) for h in (3, 12, 24, 72, 168, 720)}
    f["hoch30"] = C / roll(P["h"], 720, "max") - 1; f["tief30"] = C / roll(P["l"], 720, "min") - 1; f["vol"] = vol
    f["volschub"] = roll(r1, 24, "std") * np.sqrt(24) / vol; f["umschub"] = um24 / um720; f["groesse"] = um720
    f["kauf24"] = roll(P["kq"], 24, "sum", 12) / roll(P["q"], 24, "sum", 12); f["kauf168"] = roll(P["kq"], 168, "sum", 84) / roll(P["q"], 168, "sum", 84)
    f["prem"] = roll(P["p"], 24); f["fund"] = P["fu"]; oi = np.where(P["oi"] > 0, P["oi"], np.nan)
    f["oi24"] = vor(oi, 24); f["oi168"] = vor(oi, 168); f["oihebel"] = P["oi_wert"] / um720 if "oi_wert" in P else oi * C / um720
    f["konten"] = P["kv"]; f["konten24"] = vor(np.where(P["kv"] > 0, P["kv"], np.nan), 24); f["top"] = P["ts"]; f["taker"] = roll(P["tv"], 24)
    A = np.arange(SCHRITT - 1 + 2400, C.shape[0], SCHRITT); ok = ok[A]; X = []
    for x in f.values():                                                                    # Rang unter allen Coins derselben Stunde, -0,5..0,5
        x = np.where(ok & np.isfinite(x[A]), x[A], np.nan); q = pd.DataFrame(x).rank(axis=1, pct=True).to_numpy(np.float32) - .5
        X.append(np.where(np.isfinite(q), q, 0))
    X = np.stack(X, 2).astype(np.float32)
    med = lambda x: np.nanmedian(np.where(ok, x[A], np.nan), 1); btc = C[:, J["BTC"]]; eth = C[:, J["ETH"]]; b = pd.Series(btc).ffill()
    m = {f"markt{h}": med(vor(C, h)) for h in (3, 12, 24, 72, 168, 720)}; m["breite24"] = np.nanmean(np.where(ok, vor(C, 24)[A] > 0, np.nan), 1)
    m.update({f"btc{h}": (btc / np.roll(btc, h) - 1)[A] for h in (24, 168, 720)}); m["btc200"] = (b / b.rolling(4800, min_periods=2400).mean() - 1).to_numpy()[A]
    m["ethbtc"] = (eth / btc / np.roll(eth / btc, 168) - 1)[A]; m["volm"] = med(vol); m["streu"] = np.nanstd(np.where(ok, np.clip(vor(C, 24)[A], -.5, .5), np.nan), 1)
    for a, x in (("fundm", P["fu"]), ("premm", f["prem"]), ("oim", f["oi24"]), ("kaufm", f["kauf24"]), ("kontenm", P["kv"])): m[a] = med(x)
    G = lage(); G = G.drop(columns=[c for c in G if "kurs." in c]); tag = RASTER[A].normalize()
    for c in G: m[c] = G[c].reindex(tag).to_numpy(); m[c + "|5T"] = G[c].diff(5).reindex(tag).to_numpy()       # Zeile T kennt nur Werte vor T 00:00
    Z = pd.DataFrame(m).astype(float); mu = Z.expanding(540).mean(); sd = Z.expanding(540).std(); Z = ((Z - mu) / sd).clip(-3, 3).fillna(0).to_numpy(np.float32)
    return dict(X=X, Z=Z, zn=list(m), fn=list(f), ok=ok, A=A, vol=vol[A], Y={h: np.where(ok, Y[h][A], np.nan) for h in Y}, sy=P["symbole"])


def ridge(XX, Xy, lam): return np.linalg.solve(XX + lam * np.eye(len(XX)), Xy)


ZUSTAND = ("markt12", "markt72", "btc200", "volm", "streu", "fundm", "S3.yfinance.^VIX", "S3.yfinance.^NDX|5T", "S4.yfinance.DX-Y.NYB|5T", "S1.gdelt_ton.krypto", "S7.gdelt_ton.konflikt", "S2.gdelt_ton.fed")


def rechne(B, h=24, wahl=None, modus="echt", saat=0, staerke=0.0):
    ok, A, vol = B["ok"], B["A"], B["vol"]; T, N = ok.shape; y = B["Y"][h]; mk = np.nanmean(y, 1); rng = np.random.default_rng(saat)
    if modus != "echt":                                                                      # Nullwelt: Ertraege blockweise gegen die Merkmale verschoben
        s = int(rng.integers(T // 5, 4 * T // 5)); y = np.roll(y, s, 0)[:, rng.permutation(N)];   # Coins zusaetzlich vertauscht (Fassung 2: sonst bleibt die Eigenart des Coins)
        y = np.where(ok & np.isfinite(y), y, np.nan)
        if modus == "pflanze": y = y + staerke * np.sign(B["X"][:, :, 7] * B["Z"][:, [B["zn"].index("btc200")]])   # bekannt: haengt an Coin x Lage
        mk = np.nanmean(y, 1)
    gut = np.isfinite(y); rel = np.where(gut, np.clip((y - mk[:, None]) / vol, -4, 4), 0); zi = [B["zn"].index(z) for z in ZUSTAND]
    K = B["X"].shape[2]; X = B["X"]; S = B["Z"][:, zi]
    tage = A // 24; monat = (RASTER[A].year * 12 + RASTER[A].month).to_numpy(); ms = np.unique(monat)
    F = {"coin": K, "coin+lage": K * (1 + len(zi))}
    def blk(w, art):                                                                         # Zeilen eines Monats als Merkmalsmatrix
        t, j = np.nonzero(gut[w] if art[1] else ok[w]); t = w[t]; x = X[t, j]
        return t, j, x if art[0] == "coin" else np.concatenate([x] + [x * S[t, [k]][:, None] if False else x * S[t, k][:, None] for k in range(len(zi))], 1)
    # Auswahl: je Monat Kreuzprodukte, dann aufsummiert mit Abstand
    pr = {a: np.full((T, N), np.nan, np.float32) for a in F}; kreuz = {a: {} for a in F}
    for mo in ms:
        w = np.nonzero(monat == mo)[0]; w2 = w[A[w] + LUECKE <= A[w[-1]] + 1] if h <= 168 else w  # letzte 8 Tage des Monats fallen aus dem Lernen
        for a in F:
            t, j, x = blk(w2, (a, True)); kreuz[a][mo] = (x.T @ x, x.T @ rel[t, j])
    test = [mo for mo in ms if mo >= 2023 * 12 + 1]
    def vorwaerts(a, lam, monate):
        for mo in monate:
            alt = [q for q in ms if q < mo]; XX = sum(kreuz[a][q][0] for q in alt); Xy = sum(kreuz[a][q][1] for q in alt)
            w = np.nonzero(monat == mo)[0]; t, j, x = blk(w, (a, False)); pr[a][t, j] = x @ ridge(XX, Xy, lam)
    jahr = RASTER[A].year.to_numpy(); lam = {}
    def rangmass(p, w):                                                                      # mittlere Rangkorrelation je Stunde
        return float(np.mean([np.corrcoef(pd.Series(p[t][gut[t]]).rank(), pd.Series(y[t][gut[t]]).rank())[0, 1] for t in w if gut[t].sum() > 20]))
    for a in F:
        erg = {}
        for l in LAM: vorwaerts(a, l, [q for q in test if q <= 2023 * 12 + 12]); erg[l] = rangmass(pr[a], np.nonzero(jahr == 2023)[0][::6])
        lam[a] = max(erg, key=erg.get); vorwaerts(a, lam[a], test)
    # Lage-Urteil: erwarteter Marktertrag, je Monat neu
    g = np.isfinite(mk); zm = np.clip(mk, -.15, .15); ml = np.full(T, np.nan); Z1 = np.c_[np.ones(T), B["Z"]]
    def markt(l, monate):
        for mo in monate:
            w = np.nonzero(monat == mo)[0]; e = np.nonzero(g & (A + LUECKE <= A[w[0]]))[0]; R = l * np.eye(Z1.shape[1]); R[0, 0] = 1e-6
            ml[w] = Z1[w] @ np.linalg.solve(Z1[e].T @ Z1[e] + R, Z1[e].T @ zm[e])
    erg = {}
    for l in LAM: markt(l, [q for q in test if q <= 2023 * 12 + 12]); w = (jahr == 2023) & g; erg[l] = np.corrcoef(ml[w], zm[w])[0, 1]
    lam["markt"] = max(erg, key=erg.get); markt(lam["markt"], test)
    return dict(pr=pr, ml=ml, lam=lam, y=y, mk=mk, gut=gut, A=A, jahr=jahr, ok=ok, vol=vol, rangmass=rangmass, monat=monat)


def einstiege(E, p, tor=None):
    """Schwelle je Monat = 99. Perzentil der Vorhersagen ALLER frueheren Monate (ab 2023); Ruhe 48 h je Coin."""
    A, mo = E["A"], E["monat"]; aus = []; letzt = np.full(p.shape[1], -10**9)
    for q in np.unique(mo[E["jahr"] >= 2024]):
        al = p[(mo < q) & (E["jahr"] >= 2023)]; gr = np.nanpercentile(al, 100 * (1 - ANTEIL)); 
        for t in np.nonzero(mo == q)[0]:
            if tor is not None and not tor[t]: continue
            for j in np.nonzero(p[t] > gr)[0]:
                if A[t] - letzt[j] >= RUHE: letzt[j] = A[t]; aus.append((t, j))
    return np.array(aus) if aus else np.zeros((0, 2), int)


def bericht(E, name, e, druck=True):
    if len(e): e = e[E["gut"][e[:, 0], e[:, 1]]]
    if len(e) < 60: print(f"{name:38s} {len(e)} zu wenig"); return None
    t, j = e.T; y = E["y"][t, j]; v = y - E["mk"][t]; tag = E["A"][t] // 24; a, b = spanne(v, tag); c, d = spanne(y, tag); jt = pd.Series(v).groupby(tag).mean().mean()
    js = [f"{jj}:{v[E['jahr'][t] == jj].mean()*100:+.2f}/{y[E['jahr'][t] == jj].mean()*100:+.2f}" for jj in (2024, 2025, 2026) if (E['jahr'][t] == jj).any()]
    if druck: print(f"{name:38s} {len(e):6d} Tage {len(set(tag)):4d} Ertrag {y.mean()*100:+6.2f}% [{c*100:+.2f};{d*100:+.2f}] Vorsprung {v.mean()*100:+6.2f}% [{a*100:+.2f};{b*100:+.2f}] je Tag {jt*100:+6.2f}%  Jahr Vorspr./Ertrag {' '.join(js)}")
    return v.mean(), a, b, y.mean()


def alles(E, h):
    print(f"--- Haltedauer {h} h, Daempfung {E['lam']}"); w = np.nonzero(E["jahr"] >= 2024)[0]
    for a, p in E["pr"].items(): print(f"  Rangkorrelation {a}: " + " ".join(f"{jj}:{E['rangmass'](p, np.nonzero(E['jahr'] == jj)[0][::3]):+.3f}" for jj in (2023, 2024, 2025, 2026)))
    g = np.isfinite(E["mk"]) & np.isfinite(E["ml"]); print("  Lage-Urteil gegen Marktertrag (Korrelation): " + " ".join(f"{jj}:{np.corrcoef(E['ml'][g & (E['jahr'] == jj)], E['mk'][g & (E['jahr'] == jj)])[0, 1]:+.3f}" for jj in (2023, 2024, 2025, 2026)))
    gu = E["gut"] & (E["jahr"] >= 2024)[:, None]; t, j = np.nonzero(gu); s = np.random.default_rng(1).choice(len(t), 20000, False); bericht(E, "Zufall (alle Coins, alle Stunden)", np.c_[t[s], j[s]])
    tor = E["ml"] > 0; stark = E["ml"] > np.nanpercentile(E["ml"][E["jahr"] == 2023], 67)
    x = np.nonzero(tor & (E["jahr"] >= 2024))[0]; s2 = np.isin(t[s], x); bericht(E, "nur Lage-Urteil > 0 (Zufallscoin)", np.c_[t[s][s2], j[s][s2]])
    s2 = np.isin(t[s], np.nonzero(stark)[0]); bericht(E, "nur Lage-Urteil stark (Zufallscoin)", np.c_[t[s][s2], j[s][s2]])
    for a, p in E["pr"].items():
        bericht(E, f"Auswahl {a}", einstiege(E, p)); bericht(E, f"Auswahl {a} UND Lage > 0", einstiege(E, p, tor)); bericht(E, f"Auswahl {a} UND Lage stark", einstiege(E, p, stark))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); z = time.time(); B = bau(); print(f"Panel {B['X'].shape}, zulaessig je Stunde {B['ok'].sum(1)[::2000]}, {time.time()-z:.0f} s", flush=True)
    m = sys.argv[1] if len(sys.argv) > 1 else "selbsttest"
    if m == "selbsttest":
        ab, anz = int(sys.argv[2]), int(sys.argv[3])
        for modus, st in (("null", 0), ("pflanze", .003), ("pflanze", .006)):
            for s in range(ab, ab + (anz if modus == "null" else max(1, anz // 3))):
                E = rechne(B, 24, modus=modus, saat=s, staerke=st); e = einstiege(E, E["pr"]["coin+lage"]); bericht(E, f"{modus} {st} Welt {s}", e); sys.stdout.flush()
    else:
        for h in (24, 72): alles(rechne(B, h), h)
        print(f"{time.time()-z:.0f} s")

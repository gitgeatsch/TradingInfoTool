"""g1 Grossatlas - Daten: alle Reihen, alle Klassen, ab Datenbeginn. Liest nur (mode=ro), schreibt data/_g1/panel.pkl.
Vorabfestlegung: Basisinfos/Vorabfestlegung_Grossatlas_19_12.md"""
import io, os, re, sqlite3, zipfile
import numpy as np, pandas as pd

ENDE = pd.Timestamp("2026-11-30")          # E-200: ab 01.12. versiegelt


def ro(p):
    return sqlite3.connect(f"file:{p}?mode=ro", uri=True)


def fred():
    d = pd.concat([pd.read_csv(f"data/_ra/{f}.csv", parse_dates=["datum"])
                   for f in ("p73_fred", "p74_fred", "m7_fred", "m8_fred", "m9_fred")])
    d = d.dropna().drop_duplicates(["reihe", "datum"], keep="last")
    return {r: g.set_index("datum").wert.sort_index()[:ENDE] for r, g in d.groupby("reihe")}


F = fred()
Z = {}                                     # Zielmaerkte: Kursindex je Tag
# US-Gesamtmarkt 1926-
z = zipfile.ZipFile("data/_ra/F-F_Research_Data_Factors_daily_CSV.zip")
t = [x for x in z.read(z.namelist()[0]).decode("latin1").splitlines() if re.match(r"^\d{8},", x)]
ff = pd.DataFrame([[float(v) for v in x.split(",")[1:]] for x in t], index=pd.to_datetime([x[:8] for x in t]))
Z["Aktien USA gesamt"] = ((ff[0] + ff[3]) / 100 + 1).cumprod()
Z["Nasdaq"] = F["NASDAQCOM"]
Z["Aktien Japan"] = F["NIKKEI225"]
Z["Oel WTI"] = F["DCOILWTICO"].where(F["DCOILWTICO"] > 5)   # 20.04.2020 negativ
y = F["DGS10"] / 100                       # 10J-Staatsanleihe aus der Rendite, Duration rund 8
Z["Staatsanleihen USA 10J"] = (1 - 8 * y.diff() + y.shift() / 252).fillna(1).cumprod()
Z["Dollar breit"] = F["DTWEXBGS"]
c = ro("data/messdaten.db")
for s, n in [("EFA", "Aktien Industrielaender ohne USA"), ("EEM", "Aktien Schwellenlaender"), ("SMH", "Halbleiter/KI"),
             ("GLD", "Gold"), ("SLV", "Silber"), ("HG=F", "Kupfer"), ("GSG", "Rohstoffe breit"), ("HYG", "Hochzinsanleihen")]:
    q = pd.read_sql("select date,close from price_history_ohlc where symbol=? order by date", c, params=[s], parse_dates=["date"])
    Z[n] = q.drop_duplicates("date", keep="last").set_index("date").close
# Krypto
cm = pd.read_sql("select * from tag", ro("data/_spot/coinmetrics.db"), parse_dates=["tag"])
for a, n, cb in (("btc", "Bitcoin", "CBBTCUSD"), ("eth", "Ethereum", "CBETHUSD")):
    p = cm[cm.asset == a].set_index("tag").PriceUSD.dropna()
    x = F[cb]
    Z[n] = pd.concat([p, x[x.index > p.index.max()]])
Z["Ethereum"] = Z["Ethereum"]["2015-09-01":]
Z["Bitcoin"] = Z["Bitcoin"]["2010-08-01":]
k = pd.read_sql("select symbol,date,close from price_history_ohlc where assetklasse like '%rypto%'", c, parse_dates=["date"])
k = k.drop_duplicates(["symbol", "date"], keep="last").pivot(index="date", columns="symbol", values="close").sort_index()
aus = [s for s in k.columns if re.match(r"^(BTC|ETH|USDC|BUSD|TUSD|USDP|PAX|DAI|FDUSD|EUR|GBP|AUD|USDT|UST|USTC|PAXG|WBTC|AEUR|EURI|USD1|XUSD|BFUSD|USDE)([-/]?USD[T]?)?$", s)]
k = k.drop(columns=aus)
r = k.pct_change(fill_method=None).clip(-.9, 3)
nn = r.notna().sum(axis=1)
Z["Altcoins (Schnitt)"] = (1 + r.mean(axis=1)[nn >= 10]).cumprod()
n_alt = int(nn.max())
Z = {n: s.dropna()[:ENDE].sort_index() for n, s in Z.items()}

KAL = pd.date_range("1925-01-01", ENDE, freq="D")
TAG, WOC, MON, MON2 = 1, 7, 45, 60
IND, REV = {}, set()


def leg(name, s, verzug, rev=False, art="pegel"):
    s = s.dropna().copy()
    s.index = s.index + pd.Timedelta(days=verzug)
    s = s[~s.index.duplicated(keep="last")]
    v = s.reindex(KAL.union(s.index)).ffill().reindex(KAL)
    v[KAL > s.index.max() + pd.Timedelta(days=120)] = np.nan
    IND[name] = (v, art)
    if rev:
        REV.add(name)


# Geldpolitik
for r_, n in [("FEDFUNDS", "Leitzins USA"), ("IRSTCI01JPM156N", "Geldmarkt Japan"), ("IRSTCI01GBM156N", "Geldmarkt GB"),
              ("IRSTCI01CHM156N", "Geldmarkt Schweiz")]:
    leg(n, F[r_], MON)
leg("Leitzins Eurozone", F["ECBDFR"], TAG)
leg("Diskont China", F["INTDSRCNM193N"], MON)
for r_, n in [("DGS2", "Zins USA 2J"), ("DGS10", "Zins USA 10J"), ("T10Y2Y", "Zinskurve 10J-2J"), ("T10Y3M", "Zinskurve 10J-3M"),
              ("T10YIE", "Inflationserwartung 10J")]:
    leg(n, F[r_], TAG)
leg("Realzins 10J", (F["DGS10"] - F["T10YIE"]), TAG)
for r_, n in [("IRLTLT01DEM156N", "Zins Deutschland 10J"), ("IRLTLT01JPM156N", "Zins Japan 10J"), ("IRLTLT01GBM156N", "Zins GB 10J"),
              ("IRLTLT01ITM156N", "Zins Italien 10J")]:
    leg(n, F[r_], MON)
leg("Aufschlag Italien-Deutschland", F["IRLTLT01ITM156N"] - F["IRLTLT01DEM156N"], MON)
# Liquiditaet
L = "wachstum"
leg("Geldmenge M2 USA", F["M2SL"], MON2, True, L)
leg("M2 real USA", (F["M2SL"] / F["CPIAUCSL"]), MON2, True, L)
leg("Fed-Bilanz", F["WALCL"], WOC, art=L)
leg("Fed Ruecknahme RRP", F["RRPONTSYD"], TAG)
leg("Konto des US-Finanzministeriums", F["WTREGEN"], WOC)
d = lambda n: IND[n][0]
IND["Netto-Liquiditaet USA"] = (d("Fed-Bilanz") - d("Konto des US-Finanzministeriums") - d("Fed Ruecknahme RRP").fillna(0) * 1000, L)
leg("EZB-Bilanz", F["ECBASSETSW"], WOC, art=L)
leg("BoJ-Bilanz", F["JPNASSETS"], MON, art=L)
leg("Firmenkredite USA", F["BUSLOANS"], MON, True, L)
# Stress
for r_, n, v, rv in [("VIXCLS", "VIX", TAG, 0), ("NFCI", "Finanzbedingungen NFCI", WOC, 1), ("STLFSI4", "Stressindex St.Louis", WOC, 1),
                     ("BAA10Y", "Kreditaufschlag BAA", TAG, 0), ("DRTSCILM", "Kreditstandards Banken", MON, 0)]:
    leg(n, F[r_], v, bool(rv))
# Konjunktur und Preise
for r_, n in [("CPIAUCSL", "Inflation CPI"), ("CPILFESL", "Kerninflation CPI"), ("PCEPILFE", "Kerninflation PCE"), ("INDPRO", "Industrieproduktion"),
              ("PAYEMS", "Beschaeftigung"), ("PERMIT", "Baugenehmigungen"), ("NEWORDER", "Auftragseingang"), ("ICSA", "Erstantraege")]:
    leg(n, F[r_], WOC if r_ == "ICSA" else (MON2 if r_ in ("PCEPILFE", "NEWORDER") else MON), True, L)
for r_, n in [("UNRATE", "Arbeitslosenquote"), ("SAHMREALTIME", "Sahm-Regel"), ("AWHMAN", "Wochenstunden Industrie")]:
    leg(n, F[r_], MON)
for cc, n in [("USA", "USA"), ("G7", "G7"), ("CHN", "China"), ("JPN", "Japan"), ("DEU", "Deutschland"), ("GBR", "GB"), ("IND", "Indien"),
              ("KOR", "Korea"), ("BRA", "Brasilien")]:
    leg("Fruehindikator " + n, F[cc + "LOLITOAASTSAM"], MON, True)
# Rohstoffe und Waehrungen
leg("Oelpreis", Z["Oel WTI"], TAG, art=L)
leg("Kupferpreis", F["PCOPPUSDM"], MON, art=L)
leg("Dollar breit", F["DTWEXBGS"], WOC, art=L)
for r_, n in [("DEXJPUS", "Dollar/Yen"), ("DEXUSEU", "Euro/Dollar"), ("DEXCHUS", "Dollar/Yuan"), ("DEXSZUS", "Dollar/Franken")]:
    leg(n, F[r_], WOC, art=L)
# Maerkte untereinander
for n in ("Aktien USA gesamt", "Nasdaq", "Aktien Japan", "Aktien Schwellenlaender", "Halbleiter/KI", "Gold", "Kupfer", "Hochzinsanleihen",
          "Staatsanleihen USA 10J", "Bitcoin", "Altcoins (Schnitt)"):
    leg("Kurs " + n, Z[n], TAG, art=L)
g = lambda n: d("Kurs " + n)
IND["Kupfer zu Gold"] = (g("Kupfer") / g("Gold"), L)
IND["Altcoins zu Bitcoin"] = (g("Altcoins (Schnitt)") / g("Bitcoin"), L)
IND["Schwellenlaender zu USA"] = (g("Aktien Schwellenlaender") / g("Aktien USA gesamt"), L)
# Krypto-intern
for a, n in (("btc", "Bitcoin"), ("eth", "Ethereum")):
    leg("Bewertung MVRV " + n, cm[cm.asset == a].set_index("tag").CapMVRVCur, TAG)
oc = ro("data/onchain_historie.db")
for tb, n in (("adractcnt", "Aktive Adressen"), ("txtfrvaladjusd", "Ueberwiesener Wert")):
    for s in ("BTC", "ETH"):
        q = pd.read_sql(f"select datum,wert from {tb} where symbol like ?", oc, params=[s + "%"], parse_dates=["datum"])
        if len(q):
            q = q.drop_duplicates("datum").set_index("datum").wert.sort_index()
            leg(f"{n} {s}", q.rolling(7).mean(), TAG, art=L)
si = pd.read_sql("select quelle,symbol,datum,wert from reihe where quelle in ('basis_quartal','breite','coinbase_praemie','dvol','funding','oi','stablecoins','gdelt_ton','yfinance')",
                 ro("data/_sichten/sichten.db"), parse_dates=["datum"])
nm = {"basis_quartal": "Terminaufschlag", "breite": "Marktbreite Krypto", "coinbase_praemie": "Coinbase-Aufschlag", "dvol": "Erwartete Schwankung DVOL",
      "funding": "Funding", "oi": "Offene Kontrakte", "stablecoins": "Stablecoin-Menge", "gdelt_ton": "Nachrichtenton"}
for (q, s), gr in si.groupby(["quelle", "symbol"]):
    x = gr.drop_duplicates("datum").set_index("datum").wert.sort_index()[:ENDE]
    if q == "yfinance":
        if s == "^MOVE":
            leg("Zinsschwankung MOVE", x, TAG)
        continue
    if q in ("funding", "coinbase_praemie", "gdelt_ton"):
        x = x.rolling(7).mean()
    leg(f"{nm[q]} {s}", x, TAG, art=L if q in ("oi", "stablecoins") else "pegel")
fg = pd.read_csv("data/_ra/p79_fng.csv", index_col=0, parse_dates=True).fng
leg("Fear & Greed", fg, TAG)

# Formen: Rang in den letzten 5 Jahren (mind. 1 Jahr), streng rueckschauend
MERK = {}


def rang(x):
    w = x.iloc[::7]                                      # Wochenraster fuer die Verteilung genuegt
    return x.rolling(1825, min_periods=365).rank(pct=True) - .5


for n, (v, art) in IND.items():
    v = v.astype(float)
    if art == "pegel":
        MERK[(n, "Niveau")] = rang(v)
        for t_, b in ((30, "1 M"), (91, "3 M"), (365, "12 M")):
            MERK[(n, "Aenderung " + b)] = rang(v - v.shift(t_))
    else:
        lv = np.log(v.where(v > 0))
        for t_, b in ((7, "1 W"), (30, "1 M"), (91, "3 M"), (365, "12 M")):
            MERK[(n, "Aenderung " + b)] = rang(lv - lv.shift(t_))
        w3 = lv - lv.shift(91)
        MERK[(n, "Beschleunigung")] = rang(w3 - w3.shift(91))
M = pd.DataFrame({k_: s.astype("float32") for k_, s in MERK.items()}, index=KAL)

EIG = {}                                                 # eigene Kursgroessen je Zielmarkt auf seinem Handelskalender
for n, p in Z.items():
    l = np.log(p); r_ = l.diff()
    e = pd.DataFrame(index=p.index)
    for t_, b in ((5, "1 W"), (21, "1 M"), (63, "3 M"), (126, "6 M"), (252, "12 M")):
        e["Trend " + b] = l - l.shift(t_)
    e["Abstand zum 200-Tage-Schnitt"] = l - l.rolling(200).mean()
    e["Abstand zum Hoch"] = l - l.rolling(1260, min_periods=252).max()
    e["Abstand zum Tief"] = l - l.rolling(1260, min_periods=252).min()
    e["Schwankung 20 T"] = r_.rolling(20).std()
    e["Schwankung 60 T"] = r_.rolling(60).std()
    e["Schwankung 20 zu 120 T"] = r_.rolling(20).std() / r_.rolling(120).std()
    e["Schiefe 60 T"] = r_.rolling(60).skew()
    EIG[n] = e.rolling(1260, min_periods=252).rank(pct=True).astype("float32") - .5
pd.to_pickle(dict(Z=Z, M=M, EIG=EIG, REV=REV, n_alt=n_alt), "data/_g1/panel.pkl")
print("Zielmaerkte", len(Z)); [print(f"  {n:36s}{p.index[0].date()} - {p.index[-1].date()}  {len(p)}") for n, p in Z.items()]
print("Grundreihen", len(IND), "| Merkmale", M.shape[1], "+ eigene", e.shape[1], "| Altcoins max", n_alt)
print("Beginn je Merkmal:", M.apply(lambda s: s.first_valid_index()).dt.year.value_counts().sort_index().to_dict())

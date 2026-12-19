"""g10 Neue Indikatorreihen (E-330) aus data/_ind/roh in einheitlicher Form: Serie je Tag der BEKANNTGABE (Verzug eingerechnet). Liest nur.
Verzug = Tage vom Stempel der Reihe bis zur Veroeffentlichung, eher zu lang als zu kurz. REV = wird nachtraeglich geaendert (Vorgriff moeglich)."""
import json, warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
D = "data/_ind/roh/"; N, REV, HERK = {}, set(), {}
def leg(name, s, verzug, datei, rev=False):
    s = pd.to_numeric(s, errors="coerce").replace([np.inf, -np.inf], np.nan).dropna(); s.index = pd.DatetimeIndex(s.index) + pd.Timedelta(days=verzug); N[name] = s[~s.index.duplicated(keep="last")].sort_index(); HERK[name] = datei
    if rev: REV.add(name)
def xl(f, blatt=0, **k): return pd.read_excel(D + f, sheet_name=blatt, **k)
def ez(f): d = pd.read_csv(D + f); return d.set_index(pd.to_datetime(d.TIME_PERIOD)).OBS_VALUE
# Politik
g = xl("gpr_tag.xls"); g.index = pd.to_datetime(g.date)
leg("Geopolitisches Risiko", g.GPRD.rolling(30, min_periods=20).mean(), 7, "gpr_tag.xls", True); leg("Geopolitik: Drohungen", g.GPRD_THREAT.rolling(30, min_periods=20).mean(), 7, "gpr_tag.xls", True); leg("Geopolitik: Taten", g.GPRD_ACT.rolling(30, min_periods=20).mean(), 7, "gpr_tag.xls", True)
t = xl("tpu.xlsx", "TPU_MONTHLY"); leg("Handelspolitik und Zoelle", t.set_index(pd.to_datetime(t.DATE, errors="coerce")).TPU[lambda s: s.index.notna()], 45, "tpu.xlsx", True)
e = pd.read_csv(D + "epu_usa_tag.csv"); e.index = pd.to_datetime(e[["year", "month", "day"]], errors="coerce"); leg("Politische Unsicherheit USA", e[e.index.notna()].daily_policy_index.rolling(30, min_periods=20).mean(), 3, "epu_usa_tag.csv", True)
l = xl("epu_laender.xlsx"); l = l[pd.to_numeric(l.Year, errors="coerce").notna() & l.Month.notna()]; l.index = pd.to_datetime(dict(year=l.Year.astype(int), month=l.Month.astype(int), day=1))
for sp, nm in (("GEPU_current", "Welt"), ("China", "China"), ("Germany", "Deutschland"), ("Japan", "Japan")):
    if sp in l: leg("Politische Unsicherheit " + nm, l[sp], 50, "epu_laender.xlsx", True)
# Haendlerpositionen (CFTC): Anteil an allen offenen Kontrakten, Bericht Dienstag, bekannt Freitag
def cf(f): d = pd.read_csv(D + f); d.index = pd.to_datetime(d.report_date_as_yyyy_mm_dd); return d.sort_index()
for f, n in (("cftc_bitcoin", "Bitcoin"), ("cftc_ether", "Ether"), ("cftc_yen", "Yen"), ("cftc_euro", "Euro"), ("cftc_sp500", "S&P 500"), ("cftc_nasdaq", "Nasdaq")):
    d = cf(f + ".csv"); o = d.open_interest_all
    leg(f"Vermoegensverwalter netto {n}", (d.asset_mgr_positions_long - d.asset_mgr_positions_short) / o * 100, 4, f + ".csv"); leg(f"Hedgefonds netto {n}", (d.lev_money_positions_long - d.lev_money_positions_short) / o * 100, 4, f + ".csv")
for f, n in (("cftc_gold", "Gold"), ("cftc_silber", "Silber"), ("cftc_kupfer", "Kupfer"), ("cftc_oel", "Oel")):
    d = cf(f + ".csv"); leg(f"Fonds netto {n}", (d.m_money_positions_long_all - d.m_money_positions_short_all) / d.open_interest_all * 100, 4, f + ".csv")
# Stress, Kredit
o = pd.read_csv(D + "ofr_fsi.csv"); o.index = pd.to_datetime(o.Date)
for sp, n in (("OFR FSI", "Stressindex OFR"), ("Credit", "Stress: Kredit"), ("Funding", "Stress: Geldmarkt"), ("Emerging markets", "Stress: Schwellenlaender")): leg(n, o[sp], 5, "ofr_fsi.csv", True)
for f, n in (("eurozone", "Eurozone"), ("usa", "USA"), ("china", "China")): leg("Stress EZB " + n, ez(f"ciss_{f}.csv"), 9 if f == "china" else 3, f"ciss_{f}.csv")
b = pd.read_csv(D + "ebp.csv"); b.index = pd.to_datetime(b.date); leg("Kreditaufschlag Fed (EBP)", b.ebp, 50, "ebp.csv", True); leg("Kreditaufschlag Fed gesamt", b.gz_spread, 50, "ebp.csv", True)
s = pd.read_csv(D + "sofr.csv"); s.index = pd.to_datetime(s["Effective Date"], errors="coerce"); s = s[s.index.notna()]; f = pd.DataFrame(json.load(open(D + "effr.json"))["refRates"]); f.index = pd.to_datetime(f.effectiveDate); leg("Geldmarktzins minus Fed-Obergrenze", (s["Rate (%)"] - f.targetRateTo).rolling(5, min_periods=3).mean(), 1, "sofr.csv + effr.json")
a = xl("acm_laufzeitpraemie.xls", "ACM Daily"); a.index = pd.to_datetime(a.DATE, format="%d-%b-%Y"); leg("Laufzeitpraemie USA 10J", a.ACMTP10, 2, "acm_laufzeitpraemie.xls", True)
c = xl("gscpi.xls", "GSCPI Monthly Data"); c.index = pd.to_datetime(c.Date, errors="coerce", format="%d-%b-%Y"); leg("Lieferkettendruck", c[c.index.notna()].GSCPI, 8, "gscpi.xls", True)
# Inflation je Region
i = pd.read_csv(D + "inflation_oecd.csv"); i["t"] = pd.to_datetime(i.TIME_PERIOD)
for r, n in (("GBR", "GB"), ("CHN", "China"), ("IND", "Indien"), ("KOR", "Korea"), ("DEU", "Deutschland")): leg("Inflation " + n, i[i.REF_AREA == r].set_index("t").OBS_VALUE, 55, "inflation_oecd.csv")
z = pd.read_csv(D + "inflation_bis.csv"); z["t"] = pd.to_datetime(z.TIME_PERIOD)
for r, n in (("JP", "Japan"), ("CH", "Schweiz"), ("AT", "Oesterreich")): leg("Inflation " + n, z[z.REF_AREA == r].set_index("t").OBS_VALUE, 60, "inflation_bis.csv")
j = json.load(open(D + "hvpi_eurozone_neu.json")); zt = {v: k for k, v in j["dimension"]["time"]["category"]["index"].items()}; h = pd.Series({pd.Timestamp(zt[int(k)]): v for k, v in j["value"].items()}); leg("Inflation Eurozone", h, 48, "hvpi_eurozone_neu.json")
# BIS: Kredit in % der Wirtschaftsleistung, Kreditimpuls = Beschleunigung ueber ein Jahr; Quartalsende + 170 Tage
k = pd.read_csv(D + "kredit_bis.csv"); k["t"] = pd.PeriodIndex(k.TIME_PERIOD.str.replace("-", ""), freq="Q").to_timestamp("Q")
for r, n in (("CN", "China"), ("US", "USA"), ("XM", "Eurozone")):
    q = k[k.BORROWERS_CTY == r].set_index("t").OBS_VALUE.sort_index(); leg("Kreditimpuls " + n, q.diff(4) - q.diff(4).shift(4), 170, "kredit_bis.csv", True)
q = pd.read_csv(D + "liquiditaet_bis.csv"); q["t"] = pd.PeriodIndex(q.TIME_PERIOD.str.replace("-", ""), freq="Q").to_timestamp("Q"); q = q.set_index("t").OBS_VALUE.sort_index(); leg("Dollar-Kredite weltweit (Wachstum)", q.pct_change(4) * 100, 130, "liquiditaet_bis.csv", True)
# Nachtrag aus der Quellenrecherche
import zipfile
x = xl("cmdi.xlsx"); x.index = pd.to_datetime(x.eow_friday); leg("Anleihemarkt-Stress USA (CMDI)", x["Market CMDI"], 35, "cmdi.xlsx", True); leg("Anleihemarkt-Stress Hochzins (CMDI)", x["HY CMDI"], 35, "cmdi.xlsx", True)
x = pd.read_csv(D + "fci_g.csv"); x.index = pd.to_datetime(x.date); leg("Finanzbedingungen Fed (FCI-G)", x["FCI-G Index (baseline)"], 30, "fci_g.csv", True)
x = pd.read_csv(D + "philly.csv"); dt = pd.to_datetime(x.DATE, format="%b-%y"); x.index = dt.where(dt <= "2027", dt - pd.DateOffset(years=100)); leg("Industrieumfrage Philadelphia", x.GAC, 22, "philly.csv"); leg("Industrieumfrage: Auftraege", x.NOC, 22, "philly.csv"); leg("Industrieumfrage: Preise", x.PPC, 22, "philly.csv")
x = xl("ads.xlsx"); x.index = pd.to_datetime(x.Date, format="%Y:%m:%d"); leg("Konjunktur USA taeglich (ADS)", x.ADS_Index, 8, "ads.xlsx", True)
x = xl("wei.xlsx", "2008-current"); x.index = pd.to_datetime(x.Date); leg("Wochenkonjunktur USA (WEI)", x.WEI, 6, "wei.xlsx", True)
x = xl("nachrichten_sf.xlsx", "Data"); x.index = pd.to_datetime(x.date); leg("Nachrichtenton Wirtschaft USA", x["News Sentiment"], 5, "nachrichten_sf.xlsx", True)
x = xl("risikoaufschlag_aktien.xlsx"); sp = [c for c in x.columns if str(c).startswith("ERP")]; x.index = pd.to_datetime(x["Start of month"], errors="coerce"); x = x[x.index.notna()]; leg("Risikoaufschlag Aktien (USA)", x["ERP (T12m)"] * 100, 5, "risikoaufschlag_aktien.xlsx", True)
x = xl("shiller.xls", "Data", header=7); m = pd.to_numeric(x.iloc[:, 0], errors="coerce"); c = [q for q in x.columns if str(q).strip().upper().startswith(("CAPE", "P/E10"))]; x = x[m.notna()]; m = m.dropna(); x.index = pd.to_datetime(dict(year=m.astype(int), month=((m % 1) * 100).round().astype(int), day=1)); leg("Shiller-KGV", x[c[0]], 35, "shiller.xls", True)
for f, n, mnem in (("hedgefonds_hebel.json", "Hebel der Hedgefonds", 160), ("geldmarktfonds.json", "Geldmarktfonds (Wachstum)", 25)):
    q = json.load(open(D + f)); q = pd.Series({pd.Timestamp(a): b for a, b in q}).sort_index(); leg(n, q if "Hebel" in n else q.pct_change(12) * 100, mnem, f, True)
def qu(f, sp, r, sel=None): d = pd.read_csv(D + f); d = d[d[sp] == r]; d.index = pd.PeriodIndex(d.TIME_PERIOD.str.replace("-", ""), freq="Q").to_timestamp("Q"); return d.OBS_VALUE.sort_index()
leg("Schuldendienst USA", qu("schuldendienst_bis.csv", "BORROWERS_CTY", "US"), 170, "schuldendienst_bis.csv", True); leg("Schuldendienst China", qu("schuldendienst_bis.csv", "BORROWERS_CTY", "CN"), 170, "schuldendienst_bis.csv", True)
leg("Kreditluecke USA", qu("kreditluecke_bis.csv", "BORROWERS_CTY", "US"), 170, "kreditluecke_bis.csv", True); leg("Kreditluecke China", qu("kreditluecke_bis.csv", "BORROWERS_CTY", "CN"), 170, "kreditluecke_bis.csv", True)
for r, n in (("US", "USA"), ("CN", "China")): leg(f"Hauspreise {n} real (Wachstum)", qu("hauspreise_bis.csv", "REF_AREA", r).pct_change(4) * 100, 150, "hauspreise_bis.csv", True)
x = pd.read_csv(D + "dollar_real_bis.csv"); x["t"] = pd.to_datetime(x.TIME_PERIOD)
for r, n in (("US", "Dollar"), ("CN", "Yuan"), ("JP", "Yen")): leg(f"{n} real gegen alle", x[x.REF_AREA == r].set_index("t").OBS_VALUE, 50, "dollar_real_bis.csv", True)
x = pd.read_csv(D + "leitzins_china_bis.csv"); leg("Leitzins China", x.set_index(pd.to_datetime(x.TIME_PERIOD)).OBS_VALUE.diff(12), 32, "leitzins_china_bis.csv")
x = xl("weltbank_rohstoffe.xlsx", "Monthly Prices", header=4); x = x[x.iloc[:, 0].astype(str).str.match(r"^\d{4}M\d\d$")]; x.index = pd.to_datetime(x.iloc[:, 0].str.replace("M", "-")); x.columns = [str(q).strip() for q in x.columns]
for sp, n in (("Natural gas, Europe", "Gaspreis Europa (Wachstum)"), ("Copper", "Kupfer Weltbank (Wachstum)"), ("Gold", "Gold Weltbank (Wachstum)"), ("Crude oil, average", "Oel Weltbank (Wachstum)")): leg(n, pd.to_numeric(x[sp], errors="coerce").pct_change(12) * 100, 34, "weltbank_rohstoffe.xlsx")
j = json.load(open(D + "stimmung_eurozone.json")); zt = {v: k for k, v in j["dimension"]["time"]["category"]["index"].items()}; leg("Wirtschaftsstimmung Eurozone", pd.Series({pd.Timestamp(zt[int(k)]): v for k, v in j["value"].items()}), 30, "stimmung_eurozone.json", True)
x = xl("welthandel_cpb.xlsx", "trade_out", header=None); r = x.index[x[1].astype(str).str.strip() == "World trade"][0]; q = pd.Series(x.iloc[r, 5:].to_numpy(), pd.to_datetime(x.iloc[3, 5:].astype(str).str.replace("m", "-").to_numpy())); leg("Welthandel (Wachstum)", pd.to_numeric(q).pct_change(12) * 100, 85, "welthandel_cpb.xlsx", True)
z = zipfile.ZipFile(D + "branchen49.zip"); tx = z.read(z.namelist()[0]).decode("latin1").splitlines(); a0, a1 = [n for n, v in enumerate(tx) if "Average" in v][:2]
x = pd.DataFrame([[float(v) for v in l.split(",")[1:]] for l in tx[a0 + 2:a1] if l[:8].isdigit()], index=pd.to_datetime([l[:8] for l in tx[a0 + 2:a1] if l[:8].isdigit()])).replace([-99.99, -999], np.nan); kb = (1 + x / 100).where(x.notna()).cumprod(); ue = (kb > kb.rolling(200).mean()).where(kb.rolling(200).mean().notna())
leg("Anteil US-Branchen im Aufwaertstrend", ue.mean(axis=1, skipna=True) * 100, 50, "branchen49.zip"); BR = x
# aus vorhandenen Reihen gerechnet
import g1_daten_fred as GF
y = GF.F["DGS10"]; leg("Zinsschwankung selbst gerechnet", y.diff().rolling(21).std() * 100 * 252 ** .5, 1, "DGS10"); leg("Zinsabstand USA zu Japan 10J", GF.F["DGS10"] - GF.F["IRLTLT01JPM156N"].shift(45, freq="D").reindex(GF.F["DGS10"].index, method="ffill"), 1, "DGS10, IRLTLT01JPM156N")
# Krypto (g12): PREIS = enthaelt den Bitcoin-Kurs selbst, also kein unabhaengiger Beleg
O = "data/_ind/krypto/"; PREIS = set(); KRYPTO = set()
def kr(n, s, verzug, datei, preis=False):
    leg(n, s, verzug, "krypto/" + datei); KRYPTO.add(n)
    if preis: PREIS.add(n)
b = pd.read_csv(O + "bitview.csv", parse_dates=["datum"]).set_index("datum")["2010-08":]; b = b[b.index <= "2026-12-18"]; um = b.lth_supply / b.lth_supply_share * 100
for sp, n, pr in (("lth_supply_share", "Langzeithalter: Anteil am Bestand", False), ("supply_in_loss_share", "Coins im Verlust", True), ("sopr_1m", "Verkauf mit Gewinn oder Verlust (SOPR)", True), ("lth_sopr_1m", "Langzeithalter verkaufen mit Gewinn oder Verlust", True), ("sth_sopr_1m", "Kurzzeithalter verkaufen mit Gewinn oder Verlust", True), ("sth_mvrv", "Kurs gegen Einstand der Kurzzeithalter", True), ("lth_mvrv", "Kurs gegen Einstand der Langzeithalter", True), ("puell_multiple", "Minereinnahmen (Puell)", True)): kr(n, b[sp], 1, "bitview.csv", pr)
kr("Kapitalzufluss in Bitcoin 30 T", b.realized_cap.pct_change(30) * 100, 1, "bitview.csv", True); kr("Realisierte Verluste 30 T zum Kapital", b.realized_loss_sum_1m / b.realized_cap * 100, 1, "bitview.csv", True)
for sp, n in (("balance_100_to_1k_btc_supply", "Adressen 100 bis 1.000 BTC"), ("balance_1k_to_10k_btc_supply", "Adressen 1.000 bis 10.000 BTC"), ("balance_10k_to_100k_btc_supply", "Adressen 10.000 bis 100.000 BTC")): kr(n, b[sp] / um * 100, 1, "bitview.csv")
kr("Alte Coins bewegt (Coin-Tage 30 T)", b.coindays_destroyed.rolling(30).sum() / um, 1, "bitview.csv")
x = pd.read_csv(O + "bitfinex_leihzins.csv"); x.index = pd.to_datetime(x.ms, unit="ms"); kr("Dollar-Leihzins Bitfinex", x.schluss.rolling(30, min_periods=20).mean() * 36500, 1, "bitfinex_leihzins.csv")
import os
if os.path.exists(O + "bitfinex_positionen_BTC.csv"): x = pd.read_csv(O + "bitfinex_positionen_BTC.csv", parse_dates=["datum"]).set_index("datum"); kr("Kreditkaeufe Bitcoin Bitfinex", x["long"], 1, "bitfinex_positionen_BTC.csv"); kr("Kreditverkaeufe Bitcoin Bitfinex", x["short"], 1, "bitfinex_positionen_BTC.csv")
x = pd.read_csv(O + "wikipedia.csv"); x["t"] = pd.to_datetime(x.timestamp.astype(str).str[:8]); x = x.pivot_table(index="t", columns="article", values="views")
kr("Wikipedia-Abrufe Bitcoin", x.Bitcoin.rolling(30, min_periods=20).mean(), 2, "wikipedia.csv"); leg("Wikipedia-Abrufe Rezession", x.Recession.rolling(30, min_periods=20).mean(), 2, "krypto/wikipedia.csv")
ez2 = lambda c: pd.read_csv(O + f"ezb_{c}.csv", parse_dates=["TIME_PERIOD"]).set_index("TIME_PERIOD").OBS_VALUE; up = pd.read_csv(O + "upbit_btc.csv", parse_dates=["candle_date_time_utc"]).set_index("candle_date_time_utc").trade_price.sort_index(); kw = (ez2("KRW") / ez2("USD")).dropna().reindex(up.index, method="ffill")
cm = pd.DataFrame(json.load(open("data/_g7w/cm_fluss.json"))); cm = cm[cm.asset == "btc"]; cm = pd.Series(pd.to_numeric(cm.PriceUSD, errors="coerce").to_numpy(), pd.to_datetime(cm.time.str[:10])); kr("Korea-Aufschlag", ((up / kw / cm - 1) * 100).dropna().rolling(7).mean(), 1, "upbit_btc.csv")
zahl = lambda s: pd.to_numeric(s.astype(str).str.replace(r"[(]", "-", regex=True).str.replace(r"[),*]", "", regex=True), errors="coerce")
for k, n in (("btc", "Bitcoin"), ("eth", "Ethereum")):
    x = pd.read_csv(O + f"etf_{k}.csv"); dt = pd.to_datetime(x.iloc[:, 0], format="%d %b %Y", errors="coerce"); q = zahl(x.iloc[:, -1])[dt.notna()]; q.index = dt[dt.notna()]; kr(f"ETF-Geld {n} 30 T", q.asfreq("D").fillna(0).rolling(30).sum(), 1, f"etf_{k}.csv"); ETF = globals().setdefault("ETF", {}); ETF[k] = q
if os.path.exists(O + "marktwert_woche.csv"):
    x = pd.read_csv(O + "marktwert_woche.csv", parse_dates=["time"]); STABIL = set("usdt usdc busd dai tusd usdp gusd fdusd usde usds pyusd usd1 frax lusd susd husd usdd rlusd ust ustc eurc eurt usdt_eth usdt_trx usdt_omni usdc_eth wbtc steth wsteth wbeth weth cbbtc weeth reth paxg xaut usdg usdy usd0 buidl".split())
    x = x[~x.asset.isin(STABIL) & (~x.asset.str.contains("_") | (x.asset == "tao_bittensor"))]; s = x.groupby("time").CapMrktEstUSD.sum(); kr("Bitcoin-Anteil am Markt", (x[x.asset == "btc"].set_index("time").CapMrktEstUSD / s * 100).dropna(), 1, "marktwert_woche.csv"); m = x[~x.asset.isin(["btc"]) & x.CapMVRVCur.notna()].groupby("time").CapMVRVCur.median(); kr("Typischer Altcoin gegen Einstand (MVRV)", m, 1, "marktwert_woche.csv", True); MW = x
if __name__ == "__main__":
    for n, s in N.items(): print(f"{n:38s}{s.index[0]:%Y-%m} bis {s.index[-1]:%Y-%m-%d} n {len(s):6d} letzter {s.iloc[-1]:9.2f} min {s.min():9.2f} ({s.idxmin():%Y-%m}) max {s.max():9.2f} ({s.idxmax():%Y-%m}) groesste Luecke {s.index.to_series().diff().dt.days.max():.0f} T")

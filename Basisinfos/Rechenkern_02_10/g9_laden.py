"""g9 Laden der fehlenden freien Indikatoren (E-330, Nutzer-Ja 19.12.2026). Rohdateien nach data/_ind/roh, Herkunft in data/_ind/herkunft.csv.
Je Anbieter nacheinander mit Pause, Anbieter nebeneinander. Vorhandene Dateien werden nicht erneut geladen (--neu erzwingt). robots.txt und Bedingungen: Indikatorenliste §8."""
import csv, hashlib, os, sys, time, urllib.parse as up, urllib.request as u
from concurrent.futures import ThreadPoolExecutor
ORD = "data/_ind/roh"; UA = {"User-Agent": "private-research-script/1.0 (non-commercial)"}
def cftc(ds, code, feld="cftc_contract_market_code"):
    return f"https://publicreporting.cftc.gov/resource/{ds}.csv?" + up.urlencode({"$where": f"{feld}='{code}'", "$order": "report_date_as_yyyy_mm_dd", "$limit": "5000"})
TFF, DIS = "gpe5-46if", "72hh-3qpy"
Q = {
 "gpr_tag.xls": "https://www.matteoiacoviello.com/gpr_files/data_gpr_daily_recent.xls",
 "gpr_monat.xls": "https://www.matteoiacoviello.com/gpr_files/data_gpr_export.xls",
 "tpu.xlsx": "https://www.matteoiacoviello.com/tpu_files/tpu_web_latest.xlsx",
 "epu_usa_tag.csv": "https://www.policyuncertainty.com/media/All_Daily_Policy_Data.csv",
 "epu_laender.xlsx": "https://www.policyuncertainty.com/media/All_Country_Data.xlsx",
 "cftc_bitcoin.csv": cftc(TFF, "133741"), "cftc_bitcoin_micro.csv": cftc(TFF, "133742"), "cftc_ether.csv": cftc(TFF, "146021"),
 "cftc_yen.csv": cftc(TFF, "097741"), "cftc_euro.csv": cftc(TFF, "099741"), "cftc_sp500.csv": cftc(TFF, "13874A"), "cftc_nasdaq.csv": cftc(TFF, "209742"),
 "cftc_gold.csv": cftc(DIS, "088691"), "cftc_silber.csv": cftc(DIS, "084691"), "cftc_kupfer.csv": cftc(DIS, "085692"), "cftc_oel.csv": cftc(DIS, "067651"),
 "ofr_fsi.csv": "https://www.financialresearch.gov/financial-stress-index/data/fsi.csv",
 "ciss_eurozone.csv": "https://data-api.ecb.europa.eu/service/data/CISS/D.U2.Z0Z.4F.EC.SS_CIN.IDX?format=csvdata",
 "ciss_usa.csv": "https://data-api.ecb.europa.eu/service/data/CISS/D.US.Z0Z.4F.EC.SS_CIN.IDX?format=csvdata",
 "ciss_china.csv": "https://data-api.ecb.europa.eu/service/data/CISS/D.CN.Z0Z.4F.EC.SS_CIN.IDX?format=csvdata",
 "hvpi_eurozone.csv": "https://data-api.ecb.europa.eu/service/data/ICP/M.U2.N.000000.4.ANR?format=csvdata",
 "acm_laufzeitpraemie.xls": "https://www.newyorkfed.org/medialibrary/media/research/data_indicators/ACMTermPremium.xls",
 "gscpi.xls": "https://www.newyorkfed.org/medialibrary/research/interactives/gscpi/downloads/gscpi_data.xlsx",
 "sofr.csv": "https://markets.newyorkfed.org/api/rates/secured/sofr/search.csv?startDate=2018-04-02&endDate=2026-12-18&type=rate",
 "effr.json": "https://markets.newyorkfed.org/api/rates/unsecured/effr/search.json?startDate=2018-04-02&endDate=2026-12-18&type=rate",
 "ebp.csv": "https://www.federalreserve.gov/econres/notes/feds-notes/ebp_csv.csv",
 "inflation_oecd.csv": "https://sdmx.oecd.org/public/rest/data/OECD.SDD.TPS,DSD_PRICES@DF_PRICES_ALL,1.0/GBR+JPN+USA+CHN+IND+KOR+CHE+DEU+AUT.M.N.CPI.PA._T.N.GY?startPeriod=1960-01&format=csvfilewithlabels",
 "hvpi_eurozone_neu.json": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_minr?geo=EA&unit=RCH_A&coicop18=TOTAL&sinceTimePeriod=1997-01",
 "inflation_bis.csv": "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_LONG_CPI/1.0/M.JP+CH+AT+XM+GB.771?format=csv",
 "kredit_bis.csv": "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_TC/2.0/Q.CN+US+XM+JP.P.A.M.770.A?format=csv",
 "liquiditaet_bis.csv": "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_GLI/1.0/Q.USD.3P.N.A.I.B.USD?format=csv",
 "cmdi.xlsx": "https://www.newyorkfed.org/medialibrary/research/interactives/data/cmdi/cmdi_interactive_data.xlsx",
 "fci_g.csv": "https://www.federalreserve.gov/econres/notes/feds-notes/fci_g_public_monthly_3yr.csv",
 "philly.csv": "https://www.philadelphiafed.org/-/media/FRBP/Assets/Surveys-And-Data/MBOS/Historical-Data/Diffusion-Indexes/bos_dif.csv",
 "ads.xlsx": "https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/ads/ads_index_most_current_vintage.xlsx",
 "wei.xlsx": "https://www.dallasfed.org/-/media/documents/research/wei/weekly-economic-index.xlsx",
 "nachrichten_sf.xlsx": "https://www.frbsf.org/wp-content/uploads/news_sentiment_data.xlsx",
 "zinsueberraschung_sf.xlsx": "https://www.frbsf.org/wp-content/uploads/monetary-policy-surprises-data.xlsx",
 "risikoaufschlag_aktien.xlsx": "https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPbymonth.xlsx",
 "hedgefonds_hebel.json": "https://data.financialresearch.gov/hf/v1/series/timeseries?mnemonic=FPF-ALLQHF_GAVN10_LEVERAGERATIO_AVERAGE",
 "geldmarktfonds.json": "https://data.financialresearch.gov/v1/series/timeseries?mnemonic=MMF-MMF_TOT-M",
 "schuldendienst_bis.csv": "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.US+CN.P?format=csv",
 "kreditluecke_bis.csv": "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CREDIT_GAP/1.0/Q.US+CN+XM.P.A.C?format=csv",
 "hauspreise_bis.csv": "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_SPP/1.0/Q.US+CN+XM.R.628?format=csv",
 "leitzins_china_bis.csv": "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_CBPOL/1.0/M.CN?format=csv",
 "dollar_real_bis.csv": "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_EER/1.0/M.R.B.US+CN+JP?format=csv",
 "weltbank_rohstoffe.xlsx": "https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/CMO-Historical-Data-Monthly.xlsx",
 "stimmung_eurozone.json": "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/ei_bssi_m_r2?geo=EA21&indic=BS-ESI-I&s_adj=SA",
 "branchen49.zip": "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/49_Industry_Portfolios_daily_CSV.zip",
 "aktien_usa_ff.zip": "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_daily_CSV.zip",
 "shiller.xls": "https://img1.wsimg.com/blobby/go/e5e77e0b-59d1-44d9-ab25-4763ac982e53/downloads/0d0587e6-7cac-4f90-aca1-314aab25f4ae/ie_data.xls",
 "welthandel_cpb.xlsx": "https://www.cpb.nl/system/files/cpbmedia/CPB-world-trade-monitor-september-2026.xlsx",
}
def hole(p):
    out = []
    for n, l in p:
        z = os.path.join(ORD, n)
        if os.path.exists(z) and "--neu" not in sys.argv: continue
        try:
            with u.urlopen(u.Request(l, headers=UA), timeout=120) as r: b, st, ct = r.read(20_000_001), r.status, r.headers.get("Content-Type", "")
            if len(b) > 20_000_000: raise ValueError("ueber 20 MB, nicht gespeichert")
            if b[:200].lstrip().lower().startswith((b"<!doctype", b"<html")): raise ValueError("HTML statt Daten")
            open(z, "wb").write(b); out.append([n, l, time.strftime("%Y-%m-%d %H:%M"), len(b), hashlib.sha256(b).hexdigest()[:16], st, ct])
        except Exception as e: out.append([n, l, time.strftime("%Y-%m-%d %H:%M"), 0, "", f"FEHLER {e}", ""])
        time.sleep(1.2)
    return out
if __name__ == "__main__":
    g = {}
    for n, l in Q.items(): g.setdefault(up.urlparse(l).hostname, []).append((n, l))
    with ThreadPoolExecutor(8) as p: R = [x for y in p.map(hole, g.values()) for x in y]
    with open("data/_ind/herkunft.csv", "a", newline="", encoding="utf-8") as f: csv.writer(f).writerows(R)
    for x in R: print(f"{x[0]:26s}{x[3]/1000:9.0f} kB  {x[5]}")

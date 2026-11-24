"""W-II L-A — dritter Blick: Stichprobe frisch abgefragter Signalstunden-Kerzen (count=1 bzw. enges Fenster) gegen die gespeicherten
Rohantworten, und größte Kerzenzeit je Coinbase-Antwort gegen die Signalstunde. Je Börse 10 Einstiege (fester Zufall)."""
import glob, json, os, random, sys, time, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
sys.stdout.reconfigure(encoding="utf-8")
HIER = os.path.dirname(os.path.abspath(__file__))
ROH = os.path.join(os.path.dirname(os.path.dirname(HIER)), "data", "_w2", "preisabstand", "roh")
g = lambda u: json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "w2-pruef/1.0"}), timeout=30).read())
TXT = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s, flush=True); TXT.append(s)
random.seed(20261123)
for b in ("upbit", "bithumb", "coinbase"):
    fs = [f for f in glob.glob(os.path.join(ROH, b, "*.json")) if os.path.getsize(f) > 10]
    gleich = n = 0
    for f in random.sample(fs, 10):
        sym, st = os.path.basename(f)[:-5].rsplit("_", 1)
        sig = datetime.strptime(st, "%Y%m%d%H")
        d = json.load(open(f, encoding="utf-8"))
        if b == "coinbase":
            alt = {datetime.fromtimestamp(k[0], tz=timezone.utc).replace(tzinfo=None): k[4] for k in d}
            u = "https://api.exchange.coinbase.com/products/%s-USD/candles?granularity=3600&start=%s&end=%s" % (
                sym, sig.strftime("%Y-%m-%dT%H:%M:%SZ"), sig.strftime("%Y-%m-%dT%H:%M:%SZ"))
            neu = {datetime.fromtimestamp(k[0], tz=timezone.utc).replace(tzinfo=None): k[4] for k in g(u)}
        else:
            alt = {datetime.fromisoformat(k["candle_date_time_utc"]): k["trade_price"] for k in d}
            to = sig + timedelta(hours=1) if b == "upbit" else sig + timedelta(hours=10)
            u = ("https://api.upbit.com/v1/candles/minutes/60?market=KRW-%s&to=%s&count=1" % (sym, to.strftime("%Y-%m-%dT%H:%M:%SZ"))
                 if b == "upbit" else "https://api.bithumb.com/v1/candles/minutes/60?market=KRW-%s&to=%s&count=1" % (
                     sym, urllib.parse.quote(to.strftime("%Y-%m-%d %H:%M:%S"))))
            neu = {datetime.fromisoformat(k["candle_date_time_utc"]): k["trade_price"] for k in g(u)}
        a, z = alt.get(sig), neu.get(sig)
        n += 1; gleich += (a is not None and a == z)
        if not (a is not None and a == z):
            p("  %s %s %s: gespeichert %s · frisch %s (Zeiten frisch %s)" % (b, sym, sig, a, z, sorted(neu)[:2]))
        time.sleep(0.3)
    p("%s: Signalstunden-Schluss gespeichert = frisch bei %d von %d" % (b, gleich, n))
mx = timedelta(0)
for f in glob.glob(os.path.join(ROH, "coinbase", "*.json")):
    sig = datetime.strptime(os.path.basename(f)[:-5].rsplit("_", 1)[1], "%Y%m%d%H")
    for k in json.load(open(f, encoding="utf-8")):
        mx = max(mx, datetime.fromtimestamp(k[0], tz=timezone.utc).replace(tzinfo=None) - sig)
p("Coinbase: späteste Kerze in einer Antwort liegt %s nach der Signalstunde (verworfen; erlaubt ist nur +1 h aus dem Anfragefenster)" % mx)
open(os.path.join(HIER, "w2_preisabstand_stichprobe.txt"), "w", encoding="utf-8").write("\n".join(TXT) + "\n")

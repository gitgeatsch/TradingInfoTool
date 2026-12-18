# Recherche: Wann und wie ein LLM sinnvoll eingesetzt werden kann (Stand 17.12.2026)

> 🧭 **Laufender Plan:** [`Gesamtplan.md`](Gesamtplan.md). Eigene Vorbefunde: [`Bilanz_LLM_Komponente_21_10.md`](Bilanz_LLM_Komponente_21_10.md) (elf geprüfte Wege), [`Voranalyse_Dashboard_LLM_28_10.md`](Voranalyse_Dashboard_LLM_28_10.md), [`Voranalyse_G7_Stufe3_finales_LLM_08_11.md`](Voranalyse_G7_Stufe3_finales_LLM_08_11.md).

---

## §0 Zweck und Stand

**Auftrag (Nutzer, 17.12.2026, sinngemäß):** Für die „intelligente Komponente“ soll ein **eigener Block** geprüft werden. Es geht nicht nur darum, einem LLM Fragen zu stellen. Zu klären ist, **wie und wann** ein LLM eingesetzt werden kann: Dashboard, Makro-Bewertung, Signale, Risiko, Abhängigkeiten, Wahrscheinlichkeiten. Dazu gibt es laut Nutzer schon Literatur.

**Was dieses Blatt ist:** eine Literatur- und Praxisübersicht. Sie dient als Eingang für P3 (E-206). **Es ist keine Entscheidung und keine Messung.**

**Methode:**
- Websuche am 17.12.2026, rund 35 Suchen und Seitenabrufe.
- Bevorzugt: begutachtete Arbeiten (NeurIPS, ICLR, ICML, EMNLP, NAACL, KDD, Science Advances, Economics Letters), Notenbank-Arbeitspapiere (Fed, EZB, Richmond Fed, St. Louis Fed), NBER, SSRN und arXiv.
- Zahlen wurden, wo möglich, an der Abstract-Seite nachgeprüft. Wo nur eine Zusammenfassung Dritter vorlag, steht das dabei.

**Gütestufen in diesem Blatt:**

| Kürzel | Bedeutung |
|---|---|
| **B** | begutachtet (Konferenz oder Zeitschrift) |
| **AP** | Arbeitspapier einer Notenbank oder des NBER (intern geprüft, nicht extern begutachtet) |
| **P** | Preprint (arXiv/SSRN), nicht begutachtet |
| **Praxis** | Wettbewerb, Plattform oder Presse; keine wissenschaftliche Prüfung |
| ⚠️ | ausdrücklicher Vorbehalt (zurückgezogen, kleine Stichprobe, Kontamination möglich) |

**Einordnung zum Projekt (Vorwissen, nicht wiederholt geprüft):** Der eigene G7-Rückspieltest hat gezeigt, dass LLM-Gutachten über **dieselben Zahlen** wie die Regel nicht trennen. Die Bilanz vom 21.10. nennt als Ursache: *Information ist der Engpass, nicht das Modell.* **Die Literatur stützt diesen Befund weitgehend** (§1, §5, §6). Sie zeigt aber auch Felder, in denen ein LLM belegt Nutzen bringt. Diese Felder liegen fast alle bei **Text → Struktur**, nicht bei **Zahl → Prognose** (§3, §7, §9).

---

## §1 Vorhersage von Kursen und Renditen durch LLMs

**Kernfrage:** Kann ein LLM aus Text (oder aus Zahlen) künftige Renditen vorhersagen? Was hält den Replikationen stand?

| Quelle | Kernergebnis | Güte / Vorbehalt | Bedeutung für das Projekt |
|---|---|---|---|
| **Lopez-Lira & Tang** (2023, Fassung 6 vom 28.10.2025): *Can ChatGPT Forecast Stock Price Movements? Return Predictability and Large Language Models*. [arXiv 2304.07619](https://arxiv.org/abs/2304.07619) | GPT bewertet Schlagzeilen als gut, schlecht oder neutral. Die Werte hängen positiv mit der Rendite des Folgetags zusammen. Kleine Modelle (GPT-1/2, BERT) können das nicht. Die Wirkung sitzt bei **kleinen Werten und schlechten Nachrichten**. In der neuesten Fassung **fällt der Strategieertrag, je mehr LLMs im Markt genutzt werden**. Nach dem Wissensstichtag trifft GPT-4 vor allem die **nicht handelbare Erstreaktion**. | P, aber sehr häufig zitiert und mehrfach überarbeitet. Aktien (USA), Schlagzeilen von Einzelfirmen, Tagesfrist. ⚠️ Die frühen Fassungen liegen im Trainingszeitraum der Modelle (Kontamination, §2). | **Signale:** Der Effekt ist **textgetrieben**, nicht zahlengetrieben. Er schwindet mit der Verbreitung. Für Krypto gibt es keine gleichwertige Replikation (siehe unten). |
| **Chen, Kelly & Xiu** (ab 2022, mehrfach überarbeitet): *Expected Returns and Large Language Models*. [SSRN/Diskussion](https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2024/09/ExpectedReturnAndLLM_Discussion_SophiaZhengziLi_NoPause.pdf) | **Einbettungen** (Vektoren) von Nachrichtentexten in 16 Märkten und 13 Sprachen sagen Renditen über wenige Handelstage voraus. Sie bringen Information **über klassische Prädiktoren hinaus**. | AP/P, viel zitiert. Grundlage für viele Folgearbeiten. Die Endfassung habe ich nicht eingesehen. | **Signale:** Das LLM dient als **Merkmalsgeber** für ein nachgelagertes statistisches Modell, **nicht als Urteiler**. Das ist eine andere Rolle als im G7-Test. |
| **Kim, Muhn & Nikolaev** (2024): *Financial Statement Analysis with Large Language Models*. [arXiv 2407.17866](https://arxiv.org/abs/2407.17866v3) | Die frühen Fassungen meldeten: GPT-4 sagt Gewinnrichtungen aus anonymisierten Bilanzen besser voraus als der Median der Analysten. | ⚠️⚠️ **Am 20.02.2025 von den Autoren zurückgezogen.** Ein Mitautor fand bei der Replikation Unstimmigkeiten in Daten und Auswertung. **Nicht als Beleg verwenden.** Wird im Netz weiter häufig zitiert. | **Lehre für alle Bereiche:** Eine stark beachtete Behauptung „LLM schlägt Analysten bei Zahlen“ hielt der eigenen Replikation nicht stand. |
| **Bybee** (2023, später *The Ghost in the Machine*): *Surveying Generative AI's Economic Expectations*. [arXiv 2305.02823](https://arxiv.org/abs/2305.02823) | Ein LLM liest WSJ-Artikel (1984–2021) und gibt Erwartungen ab. Makro-Erwartungen **reagieren zu schwach**, wie Umfragen auch. Rendite-Erwartungen **extrapolieren** und hängen **negativ** mit späteren Renditen zusammen. | AP/P (NBER-Konferenz). Bezug nach dem Stichtag geprüft. | **Makro, Wahrscheinlichkeiten:** Ein LLM bildet **menschliche Verzerrungen** nach (Extrapolation), nicht eine bessere Erwartung. Als **Stimmungsmaß** brauchbar, als Prognose nicht. |
| **Faria-e-Castro & Leibovici** (2023/2024): *Artificial Intelligence and Inflation Forecasts*. [St. Louis Fed Review](https://www.stlouisfed.org/publications/review/2024/nov/artificial-intelligence-and-inflation-forecasts) | PaLM-Inflationsprognosen 2019–2023 haben meist einen kleineren Fehler als die Umfrage der Berufsprognostiker (SPF). | AP. ⚠️ **Rückblickend und im Trainingszeitraum**: Das Modell kannte die tatsächliche Inflation vermutlich. Folgearbeiten nennen den Test deshalb nicht sauber außerhalb der Stichprobe. | **Makro:** Ein Lehrbeispiel dafür, wie Kontamination ein Ergebnis gut aussehen lässt (§2). |
| **CryptoTrade** — Li et al. (2024): *A Reflective LLM-based Agent to Guide Zero-shot Cryptocurrency Trading*. [ACL Anthology EMNLP 2024](https://aclanthology.org/2024.emnlp-main.63/) | GPT-4-Agent auf BTC, ETH und SOL mit Kurs- und Nachrichtendaten. Schlägt Zeitreihen-Netze, liegt aber **etwa gleichauf mit MACD**. Im ETH-Bullenfenster rund 3 Prozentpunkte über Kaufen-und-Halten. | B (EMNLP), aber ⚠️ **kurze Prüffenster, Prüfzeitraum im Trainingszeitraum von GPT-4**. | **Signale (Krypto):** Kein Beleg für einen Vorsprung gegenüber einfachen Regeln. |
| **Krypto allgemein** | Ich habe **keine begutachtete Studie** gefunden, die LLM-Nachrichtensentiment sauber nach dem Stichtag gegen Krypto-Renditen prüft. | Lücke | Das deckt sich mit dem eigenen L-C-Befund: Die kleinen Werte kommen in Nachrichten kaum vor. |

**Was hält, was nicht (Einordnung):**
- **Hält (mittel):** Text, besonders **firmenspezifische Nachrichten**, enthält kurzfristig verwertbare Information. Ein LLM kann sie lesen. Die Wirkung ist klein, sitzt bei kleinen Werten und **verschwindet mit der Verbreitung**.
- **Hält nicht oder ist unbelegt:** LLM als **Zahlenprognostiker** (Bilanzen, Kurse). Das wichtigste Beispiel wurde zurückgezogen. Rückblickende Makroprognosen sind kontaminiert.
- **Für Krypto:** Es gibt keine belastbare Evidenz. Die bekannten Arbeiten betreffen US-Aktien.

---

## §2 Look-ahead-Bias und Kontamination: wie man fair testet

| Quelle | Kernergebnis | Güte / Vorbehalt | Bedeutung für das Projekt |
|---|---|---|---|
| **Glasserman & Lin** (2023): *Assessing Look-Ahead Bias in Stock Return Predictions Generated by GPT Sentiment Analysis*. [arXiv 2309.17322](https://arxiv.org/abs/2309.17322) | Firmennamen in Schlagzeilen werden anonymisiert. Im Trainingszeitraum schneiden **anonymisierte** Schlagzeilen **besser** ab. Das allgemeine Wissen über eine Firma **lenkt ab** und macht das Modell überzuversichtlich. Das wiegt schwerer als der Vorgriff. Am stärksten bei großen Firmen. | P, oft zitiert | **Alle Bereiche:** Zwei Verzerrungen, nicht eine: **Vorgriff** (kennt den Ausgang) und **Ablenkung** (kennt das Asset). Beim Kern BTC/ETH/SOL ist die Ablenkung vermutlich am größten. |
| **Lopez-Lira, Tang & Zhu** (2025): *The Memorization Problem: Can We Trust LLMs' Economic Forecasts?* [arXiv 2504.14765](https://arxiv.org/abs/2504.14765v2) / [SSRN 5217505](https://papers.ssrn.com/abstract=5217505) | LLMs geben die **exakten Werte** wichtiger Wirtschaftsgrößen vor ihrem Stichtag wieder, danach nicht. Anweisungen wie „nutze nur Wissen bis Datum X“ **verhindern das nicht**. Maskieren hilft nicht, weil das Modell Firma und Datum aus wenig Kontext erschließt. Kleine Proben nach dem Stichtag sind **kein gültiger Robustheitstest**. | P (Autoren der Studie in §1). Aussage als **Untergrenze** formuliert. | **Bestätigt die Projektregel** (Kontamination, „Rückspiel nur mit Modell vor dem Prüfzeitraum“). Verschärft sie: **Anweisungen im Prompt schützen nicht.** |
| **Sarkar & Vafa** (2024): *Lookahead Bias in Pretrained Language Models*. [ICML 2025](https://icml.cc/virtual/2025/48685) | Test: Ein Modell darf ein **unvorhersehbares** Ereignis nicht vorhersagen können. Gelingt es doch, liegt Vorgriff vor. Nachgewiesen bei Risikofaktoren aus Telefonkonferenzen und bei Wahlsiegern aus Lebensläufen. | B (ICML) | **Prüfwerkzeug:** Eine **Positivkontrolle** auf Vorgriff. Das Projekt nutzt sie schon (Bilanz §3). |
| **Didisheim, Fraschini & Somoza** (2025): *AI's Predictable Memory in Financial Analysis*. [ESSEC](https://faculty.essec.edu/research/16148-ais-predictable-memory-in-financial-analysis) | Das Erinnerungsproblem ist am größten bei **niedriger Frequenz** (Monat, Jahr) und **Gesamtmarkt**-Aussagen. Bei feiner Auflösung und kleinen Modellen ist es klein. | B (Economics Letters) | **Makro, Zyklus:** Gerade Aussagen über Phasen und Gesamtmarkt (E-278) sind am stärksten gefährdet. |
| **He, Lv, Manela & Wu** (2025): *Chronologically Consistent Large Language Models* (ChronoBERT/ChronoGPT). [arXiv 2502.21206](https://arxiv.org/abs/2502.21206) | Modelle nur auf Text bis zum jeweiligen Datum trainiert. Bei Renditeprognosen aus Nachrichten ähnliche Sharpe-Werte wie ein viel größeres Llama. Der Vorgriff sei dort **„modest“** (gering). | P | **Point-in-time** ist praktikabel. Gering heißt aber nur: **für diese Aufgabe**. |
| **Kelly, Malamud, Schwab & Xu** (2026): *Scaling Point-in-Time Language Models*. [arXiv 2607.11889](https://arxiv.org/abs/2607.11889), [NBER w35247](https://www.nber.org/papers/w35247) | Modelle bis 4 Mrd. Parameter, monatliche Stände 2013–2024. Mit der Größe schrumpft der Abstand zu unbeschränkten Modellen. Auf einigen Aufgaben **bleibt ein Abstand**. Die Pipeline ist veröffentlicht. | AP/P, NeurIPS-2026-Poster laut Konferenzseite | **Zukunftsoption:** Monatsgenaue Modelle machen Rückspiele erst sauber. Ob die Gewichte frei verfügbar sind, war nicht zu bestätigen. |
| **Ludwig, Mullainathan & Rambachan** (2024/2025): *Large Language Models: An Applied Econometric Framework*. [arXiv 2412.07031](https://arxiv.org/abs/2412.07031), [NBER w33344](https://www.nber.org/papers/w33344) | Trennt **Vorhersage** und **Messung**. Für Vorhersage gilt eine Bedingung: **kein Überlapp** zwischen Trainingsdaten und Prüfstichprobe. Für Messung (LLM als Etikettierer) braucht es eine **kleine Prüfstichprobe mit Wahrheit**. Ohne sie verändern Modell- und Promptwahl die Schätzungen stark. | AP (NBER) | **Evaluationsdesign (§8):** Das ist der methodische Rahmen für jeden LLM-Einsatz im Projekt. |
| **Wu & Yang** (08.12.2026): *Look-Ahead Bias and Point-in-Time Modeling in LLM-Based Financial Forecasting: A Survey*. [arXiv 2612.13003](https://arxiv.org/abs/2612.13003) | Übersicht über drei Linien: point-in-time-Modelle, Abhilfe bei normalen Modellen, Messung des Vorgriffs. Die Evidenz sei **bruchstückhaft und aufgabenabhängig**. | P, ganz neu. Nur der Abstract wurde gelesen. | Als **Einstieg** für P3 vormerken. |

**Was für einen fairen Test folgt:**
1. **Prüfzeitraum ganz nach dem Wissensstichtag** des Modells, und den Stichtag **selbst messen** (Positivkontrolle mit erzwungener Schätzung), nicht der Anbieterangabe glauben.
2. **Anonymisieren hilft gegen Ablenkung, nicht sicher gegen Erinnerung.** Bei BTC/ETH/SOL ist echte Anonymisierung kaum möglich (Kursniveau verrät das Asset).
3. **Prompt-Anweisungen zum Stichtag schützen nicht.**
4. **Point-in-time-Modelle** sind die saubere Lösung. Sie sind aber klein und schwächer, und kostenfrei verfügbare Fassungen sind noch nicht geprüft.
5. Am saubersten ist eine **echte Vorwärtsaufzeichnung**. Laut Projektregel ist eine 2-Jahres-Vorwärtslösung allein keine Option. Es braucht also kurze Fristen und viele Fälle (§10).

---

## §3 LLM als Analyst und Einordner (Text → Struktur)

| Quelle | Kernergebnis | Güte / Vorbehalt | Bedeutung für das Projekt |
|---|---|---|---|
| **Hansen & Kazinnik** (2023/2024): *Can ChatGPT Decipher Fedspeak?* [FRBSF/Richmond Fed](https://www.frbsf.org/research-and-insights/publications/system-research-richmond-fed/2024/03/can-chatgpt-decipher-fedspeak/) | GPT ordnet Sätze aus Fed-Erklärungen (2010–2020) als restriktiv oder locker ein. Das gelingt gut, besser als BERT und Wörterbuchverfahren, im Vergleich mit menschlichen Etiketten. Menschen ersetzt es nicht ganz. | AP (Fed-System) | **Makro (E-280 Geldpolitik):** Ein **Klassifikator für Notenbanktexte** ist belegt brauchbar. |
| **Peskoff et al.** (2023): *GPT Deciphering Fedspeak: Quantifying Dissent Among Hawks and Doves*. [ACL Findings EMNLP 2023](https://aclanthology.org/2023.findings-emnlp.434/) / [arXiv 2407.19110](https://arxiv.org/abs/2407.19110v1) | GPT-4 etikettiert 3.728 FOMC-Aussagen (1994–2016) auf einer Fünferskala. Grenzfälle gingen an einen Fachexperten. Ergebnis: ein Maß für **Uneinigkeit** im Gremium. | B (EMNLP Findings) | **Makro:** Nicht nur die Richtung, auch die **Streuung der Stimmen** ist messbar. Das wäre ein mögliches Ereignismerkmal. |
| **Xu & Vilán** (09.10.2026): *Assessing Monetary Policy Globally: Evidence from LLMs and Semi-structural Models*. [FEDS Notes](https://www.federalreserve.gov/econres/notes/feds-notes/assessing-monetary-policy-globally-evidence-from-llms-and-semi-structural-models-20261009.html) | BIS-Notenbankreden 1996–2025, eingeordnet mit Wörterbuch **und** LLM (Claude Haiku 4.5), zu Länder- und Weltindizes verdichtet. An Wendepunkten gleiche Richtung wie das Modell-Maß. Das LLM-Maß **reagiert früher**, schwankt aber kurzfristig mehr. **Ergänzend, nicht ersetzend.** | AP (Fed-Notiz, kurz) | **Makro je Region (E-277, E-280):** Direkt einschlägig. Ein LLM-Tonmaß je Notenbank als **früher Hinweis** neben der regelbasierten Zinsbewegung. ⚠️ Prüfzeitraum liegt im Trainingszeitraum. |
| **Kellner, Lang, Rusnák & Nagy** (Juli 2026): *A SPOT in the dark: using AI to assess financial stability risks* (EZB WP 3262). [EZB PDF](https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp3262~7169a94638.en.pdf), [EconPapers](https://econpapers.repec.org/RePEc:ecb:ecbwps:20263262) | Ein strukturierter Prompt über mehr als 1 Mio. Finanznachrichten (2005–2026): Beschreibt der Artikel einen möglichen **Auslöser** mit schwerer Folge für den Euroraum? Wahrscheinlichkeit × Schwere = **SPOT-Index**. Er steigt vor großen historischen Auslösern, erkennt die Quelle richtig und verbessert Growth-at-Risk-Modelle bei 1 Quartal und 1 Jahr. | AP (EZB). ⚠️ Die Werte stammen aus Abstract und Zusammenfassung. Das PDF ließ sich nicht als Text lesen. | **Risiko, Ereignisroute (E-283, E-288):** Das beste Vorbild für „LLM erkennt Ereignisse, ein Modell misst die Wirkung“. Der Nutzen liegt im **Abwärtsrisiko** (Verteilungsrand), nicht in der Richtung. |
| **FinanceBench** — Islam et al. (2023). [arXiv 2311.11944](https://arxiv.org/abs/2311.11944v1) | Fragen zu Geschäftsberichten. GPT-4-Turbo mit Abrufsystem beantwortet **81 %** falsch oder gar nicht (Stichprobe 150). Mit langem Kontext deutlich besser (rund 21 % Fehler laut Anbieter). Llama 2 erfindet eher, GPT-4 verweigert eher. | P (Anbieter des Prüfdatensatzes), Modellstand 2023 | **Dashboard, Erklärung:** Zahlen aus Dokumenten **nie ungeprüft** übernehmen. Das Abrufsystem ist oft die Schwachstelle. |
| **Si et al.** (2024): *Large Language Models Help Humans Verify Truthfulness — Except When They Are Convincingly Wrong*. [NAACL 2024](https://aclanthology.org/2024.naacl-long.81) | Mit LLM-Erklärungen prüfen Menschen schneller bei gleicher Trefferquote. Sie **verlassen sich aber zu sehr darauf, wenn die Erklärung falsch ist**. Erklärungen für beide Seiten (dafür und dagegen) dämpfen das. | B (NAACL) | **Dashboard, Mail:** Eine LLM-Begründung in der Mail kann den Nutzer **überzeugend falsch** lenken. Sie sollte **dafür und dagegen** zeigen und mit Quellen belegt sein. |

**Einordnung:** Das ist das Feld mit der **besten Evidenz**: Klassifikation, Etikettierung und Extraktion aus Text, gemessen gegen menschliche Etiketten. Notenbanken nutzen es selbst (Fed, EZB). Der Wert entsteht, wenn das LLM **Text in eine Zahl oder Kategorie** übersetzt und **ein Modell danach die Wirkung misst**. Das LLM fällt dabei kein Urteil über den Markt.

---

## §4 Wahrscheinlichkeiten, Kalibrierung, Ensembles

| Quelle | Kernergebnis | Güte / Vorbehalt | Bedeutung für das Projekt |
|---|---|---|---|
| **Halawi, Zhang, Chen & Steinhardt** (2024): *Approaching Human-Level Forecasting with Language Models*. [arXiv 2402.18563](https://arxiv.org/abs/2402.18563), [NeurIPS 2024](https://nips.cc/virtual/2024/poster/95949) | Ein LLM mit Nachrichtenabruf beantwortet 914 Fragen, die nach Juni 2023 geöffnet wurden. Es **nähert sich dem Menschen-Mittel** (Brier rund 0,240 zu 0,247; Zufall 0,25). Wo die Menge unsicher ist, ist es fast gleich gut. Mit gutem Abruf **bleibt die Menge besser** (0,175 zu 0,143). | B (NeurIPS). Die Brier-Werte stammen aus einer Zusammenfassung Dritter. | **Wahrscheinlichkeiten:** Der Nutzen hängt am **Abruf aktueller Information**. Ohne Nachrichten ist es nahe am Zufall. |
| **Schoenegger, Tuminauskaite, Park & Tetlock** (2024): *Wisdom of the Silicon Crowd*. [Science Advances, DOI 10.1126/sciadv.adp1528](https://researchonline.lse.ac.uk/id/eprint/125626) | 12 LLMs auf 31 Ja/Nein-Fragen: Das **Ensemble** ist statistisch nicht vom Menschen-Mittel (925 Personen) zu unterscheiden. Zeigt menschenähnliche Verzerrung (Zustimmungsneigung). Sieht ein Modell den Menschen-Median, wird es 17–28 % genauer. **Einfaches Mitteln von Mensch und Maschine ist noch besser.** | B (Science Advances). ⚠️ **Nur 31 Fragen.** | **Wahrscheinlichkeiten:** **Mehrere Modelle mitteln** statt eines fragen. Eine **Basisrate** oder Messung als Anker mitgeben. |
| **Karger et al.** (2025): *ForecastBench*. [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/ea74e45a229dac70b5b63b28d8934db6-Abstract-Conference.html), [arXiv 2409.19839](https://arxiv.org/abs/2409.19839), [forecastbench.org](https://www.forecastbench.org/) | Laufend erneuerte Fragen über **künftige** Ereignisse, deshalb ohne Datenleck. Im Paper sind LLMs **deutlich schlechter als Superforecaster**. Laut FRI-Fortschreibung (Okt. 2025) schließt sich die Lücke um rund 0,016 Brier je Jahr. **Gleichstand hochgerechnet etwa Ende 2026**, mit breitem Band (Ende 2025 bis Anfang 2028). | B (ICLR), Fortschreibung Praxis/Blog. Die aktuelle Rangliste war nicht abrufbar. | **Wahrscheinlichkeiten:** Der **sauberste Prüfstand** für LLM-Prognosen. Ein linearer Trend ist eine Hochrechnung, kein Befund. |
| **Lu** (2025): *Evaluating LLMs on Real-World Forecasting Against Expert Forecasters*. [arXiv 2507.04562](https://arxiv.org/abs/2507.04562) | 464 Metaculus-Fragen: Spitzenmodelle sind **scheinbar besser als die Menge**, aber **klar schlechter als Experten**. | P | Wie oben: „besser als der Durchschnitt“ ist leicht, „besser als die Besten“ nicht. |
| **Metaculus AI Benchmark** (Quartale 2024–2026). [Q2 2025](https://www.lesswrong.com/posts/Surnjh8A4WjgtQTkZ/q2-ai-benchmark-results-pros-maintain-clear-lead), [Sommer 2026](https://forum.effectivealtruism.org/posts/LBuyFzF5R45JLTMHS/futureeval-summer-2026-results-pros-beat-bots-gap-remains) | 2025 schlagen Profis die Bots deutlich (Q1 −17,7, Q2 −20,0; negativ heißt Profis besser). **2026 schließt sich die Lücke** (Frühjahr −1,25, Sommer −0,26, nicht signifikant). | Praxis (Plattform wertet selbst aus). Fragen und Bots wechseln je Quartal. | **Wahrscheinlichkeiten:** Bei **allgemeinen Ereignisfragen mit Webabruf** sind LLM-Systeme 2026 nahe an guten Menschen. Das gilt **nicht** für Kursrichtungen. |
| **Xiong et al.** (2024): *Can LLMs Express Their Uncertainty?* [ICLR 2024](https://iclr.cc/virtual/2024/poster/18135), [arXiv 2306.13063](https://arxiv.org/abs/2306.13063) | **In Worten** genannte Sicherheit ist **zu hoch** (Überzuversicht). Besser kalibriert ist die **Konsistenz über mehrere Ziehungen** und gemischte Verfahren. Mit der Modellgröße wird es besser, bleibt aber weit vom Ideal. | B (ICLR) | **Wahrscheinlichkeiten:** Nie „Wie sicher bist du? 80 %“ als Wahrscheinlichkeit verwenden. Stattdessen **Anteil über n Ziehungen**, danach **nachkalibrieren** gegen gemessene Häufigkeiten. |

**Einordnung:**
- **Belegt (mittel bis stark):** LLM-**Ensembles mit Nachrichtenabruf** liefern für **allgemeine Ereignisfragen** (Politik, Wirtschaft, Termine) Wahrscheinlichkeiten nahe an guten Menschen. 2026 nähern sie sich Profis.
- **Nicht belegt:** dasselbe für **Kursrichtung oder Rendite**. Das ist eine andere Frage mit sehr wenig Signal (§5, §6).
- **Methodisch fest:** In Worten genannte Wahrscheinlichkeiten sind überzuversichtlich. Ensembles und Mitteln mit einem Anker helfen.

---

## §5 Zeitreihen-Basismodelle (Chronos, TimesFM, TimeGPT, Moirai, Kronos)

| Quelle | Kernergebnis | Güte / Vorbehalt | Bedeutung für das Projekt |
|---|---|---|---|
| **Tan, Merrill, Gupta, Althoff & Hartvigsen** (2024): *Are Language Models Actually Useful for Time Series Forecasting?* [NeurIPS 2024 Spotlight](https://proceedings.neurips.cc/paper_files/paper/2024/hash/6ed5bf446f59e2c6646d23058c86424b-Abstract.html) | Wird das **Sprachmodell** in LLM-Zeitreihenverfahren entfernt oder durch eine einfache Attention-Schicht ersetzt, ist das Ergebnis **gleich gut oder besser** und schneller. Vortrainierte LLMs erfassen die zeitliche Abhängigkeit nicht und helfen auch bei wenigen Daten nicht. | B (NeurIPS Spotlight) | **Signale:** Starke Gegenevidenz zu „das LLM liest die Kurve“. Deckt sich mit G7. |
| **Upadhyay** (09.11.2026): *Do Time-Series Foundation Models Forecast Index-Futures Returns? A Preregistered Evaluation*. [arXiv 2611.12141](https://arxiv.org/abs/2611.12141) | **Vorab registriert.** Fünf Modelle (Chronos-Bolt, Chronos-2, TimesFM 2.5, Moirai 2.0, TiRex) auf NQ/ES-Futures, 5–120 Minuten. **0 von 160** Kombinationen schlagen „keine Änderung“ (SPA-Test p = 1,000). Eine Rang-IC von +0,35 sah gut aus, aber eine triviale Umkehrregel erreichte dasselbe, und eine Nullwelt mit zufälligem Vorzeichen bildete 95 % davon nach. | P, aber **vorbildliches Design** (Vorabregistrierung, Nullwelt, gepflanzte Signale) | **Methodik:** Dieselbe Lehre wie die eigene Messnorm (Nullpunkt, Selbsttest mit gepflanztem Effekt). **Irreführende Kennzahlen** sind das Hauptrisiko. |
| **Rahimikia, Ni & Wang** (2025/2026): *Re(Visiting) Time Series Foundation Models in Finance*. [arXiv 2511.18578](https://arxiv.org/abs/2511.18578) | Fertige Modelle schneiden auf täglichen Überrenditen im Querschnitt **schlecht** ab, schlechter als CatBoost/LightGBM. **Vortraining auf Finanzdaten** verbessert lange Fenster, schlägt starke Vergleichsmodelle aber nicht verlässlich. | P | **Signale:** Zero-shot bringt nichts. Ein eigenes Vortraining ist für das Projekt nicht machbar. |
| **Noguer i Alonso & Franklin** (2026): *Pretrained Time-Series Foundation Models for Financial Return Forecasting*. [arXiv 2606.27100](https://arxiv.org/abs/2606.27100) | Fünf Einzelaktien. Moirai-2.0 und TimesFM-2.5 haben die besten Mittelränge. Signifikant besser nur in **2 Einzelfällen**. Die Gewinne sind klein und vereinzelt. | P, sehr kleine Menge | Kein tragfähiger Beleg. |
| **Shi, Fu et al.** (2025): *Kronos: A Foundation Model for the Language of Financial Markets*. [arXiv 2508.02739](https://arxiv.org/abs/2508.02739), AAAI 2026 | Auf über 12 Mrd. Kerzen (OHLCV) aus 45 Börsen vortrainiert. Laut Autoren rund **9 % kleinerer Fehler bei Volatilität** und deutlich höhere Rang-IC als andere Basismodelle. Gewichte frei verfügbar. | B (AAAI 2026), aber **Selbstauskunft der Entwickler**. In der vorab registrierten Prüfung oben schlug Kronos bei Renditen ebenfalls nichts. | **Risiko:** Volatilität ist **vorhersagbarer** als Richtung. Als Vergleichsarm denkbar, nicht als Signalgeber. |
| **Volatilität allgemein** (mehrere Preprints, z. B. [arXiv 2607.05291](https://arxiv.org/abs/2607.05291)) | Gemischt. Teils gleichauf mit HAR/EWMA, selten klar besser. In der vorab registrierten Studie schlug ein Modell HAR, aber **nicht das EWMA, das in seinem eigenen Eingang steckt**. | P | **Risiko:** Ein einfaches EWMA bleibt der Maßstab. |

**Einordnung:** Für **Renditen und Richtung** gibt es **Gegenevidenz** (begutachtet und vorab registriert). Für **Volatilität** ist die Lage schwach bis gemischt. TimeGPT ist kostenpflichtig und fällt nach Projektregel ohnehin weg.

---

## §6 Agenten- und Mehragenten-Handelssysteme

| Quelle | Kernergebnis | Güte / Vorbehalt | Bedeutung für das Projekt |
|---|---|---|---|
| **Li, Kim, Cucuringu & Ma** (2025): *Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?* (FINSABER). [arXiv 2505.07078](https://arxiv.org/abs/2505.07078) | FinMem und FinAgent wurden ursprünglich auf **rund 6 Monaten und 4–6 Aktien** geprüft. Mit **2004–2024 und 63–91 Werten** gilt: **Kaufen-und-Halten ist signifikant besser**, kein signifikantes Alpha, einfache Regeln und ARIMA oft gleich gut. Im Bullenmarkt zu vorsichtig, im Bärenmarkt zu riskant. Risikosteuerung zählt mehr als Architektur. | B (KDD 2026 laut v4) | **Signale, Risiko:** Der stärkste Beleg gegen die Agenten-Erzählung. Kurze Fenster und wenige Werte machen Ergebnisse **künstlich gut**. |
| **Xiao et al.** (2024): *TradingAgents: Multi-Agents LLM Financial Trading Framework*. [arXiv 2412.20138](https://arxiv.org/abs/2412.20138) | Bildet ein Handelshaus nach (Analysten, Bull/Bear-Debatte, Trader, Risiko). Meldet höhere Rendite und Sharpe gegenüber Vergleichsverfahren. | P. ⚠️ Laut FINSABER **rund 3 Monate, 3 große US-Aktien**. Kein offener Code für Nachtests zum Zeitpunkt von FINSABER. Das Projekt-Repo selbst nennt das Risiko, dass das **Grundmodell die Ausgänge kennt** ([Issue #805](https://github.com/TauricResearch/TradingAgents/issues/805)). | **Hype-Kennzeichen:** viel Architektur, kurze Prüfung, Prüfzeitraum im Trainingszeitraum. **Kein Beleg.** |
| **Yu et al.** (2023/2024): *FinMem*. [arXiv 2311.13743](https://arxiv.org/abs/2311.13743), AAAI Spring Symposium 2024 | Agent mit geschichtetem Gedächtnis und Persönlichkeit. Meldet bessere Rendite auf wenigen Aktien. | B (Symposium), Nachtest siehe FINSABER: **trägt nicht** | wie oben |
| **Alpha Arena (nof1)**, Saison 1 (Okt./Nov. 2025). [Protos](https://protos.com/llm-crypto-trading-contest-finds-llms-cant-trade-crypto), [Decrypt](https://decrypt.co/345006/ai-crypto-trading-showdown-deepseek-grok-winning-gemini-implodes) | Sechs LLMs, je 10.000 USD **echtes Geld**, Krypto-Perpetuals auf Hyperliquid, gut zwei Wochen. **4 von 6 im Minus**, das schwächste rund −60 %. Starkes Übertraden und Hebel. Der Veranstalter sagt selbst: möglicherweise Glück, ein Modell eigenständig handeln zu lassen sei noch nicht machbar. | Praxis, ⚠️ **eine Runde, wenige Wochen, n = 6**. Statistisch wertlos, aber ein ehrlicher Vorwärtstest ohne Kontamination. | **Krypto, Hebel:** Der einzige echte Vorwärtstest mit Krypto-Hebel endete überwiegend mit Verlust. Die Projekthaltung (Handlung beim Nutzer, LLM entscheidet nicht) ist richtig. |

**Einordnung:** Die Evidenz für LLM-**Entscheider** im Handel ist **dagegen**. Die Gründe: zu kurze Prüffenster, Überlebensverzerrung, Kontamination, keine Signifikanz, keine Nullwelt. Die eigene Bilanz (Entscheider wegen „Echo 39/40“ abgeschaltet) fügt sich ein.

---

## §7 Risiko und Abhängigkeiten: Ereignisse, Regime, Kausalketten, Szenarien; Grenzen

| Quelle | Kernergebnis | Güte / Vorbehalt | Bedeutung für das Projekt |
|---|---|---|---|
| **EZB SPOT** (2026), siehe §3 | Ereignisse (Auslöser) aus Nachrichten, mit Wahrscheinlichkeit und Schwere | AP | **Risiko:** Vorbild für eine Ereignisroute mit Wirkungsmessung |
| **Yi et al.** (Mai 2026): LLM liest FOMC-Protokolle, kombiniert mit einem VAR-Test auf Regimewechsel bei Staatsanleihen. [arXiv 2605.30363](https://arxiv.org/abs/2605.30363) | Text liefert den meisten Zusatznutzen bei **Entscheidungen auf Regimeebene**. Die Kandidaten werden in beide Richtungen statistisch gegengeprüft. | P, Ergebnis aus der Suchzusammenfassung | **Abhängigkeiten, Makro:** Das LLM **schlägt Wechsel vor**, die Statistik **prüft** sie. Diese Arbeitsteilung passt zur Messnorm. |
| **Mudarisov et al.** (ICAIF 2024): Regimeerkennung aus Nachrichten. [City Research Online](https://openaccess.city.ac.uk/id/eprint/34110/) | FinBERT-Ensemble erkennt Marktwechsel in zwei Szenarien | B (ICAIF), kein allgemeines LLM | Ein kleines Fachmodell reicht für Klassifikation oft aus. |
| **Kontrafaktische Stressszenarien** (Dez. 2025). [arXiv 2512.07867](https://arxiv.org/abs/2512.07867) | LLM erzeugt makrofinanzielle Stressszenarien mit Quellenabruf. Die Risikovariation wird vor allem von **Portfolio und Promptgestaltung** getrieben, kaum vom Abruf. | P | **Risiko, Szenarien:** Szenarien hängen am Prompt. Brauchbar als **Gesprächsanstoß**, nicht als Messgröße. |
| **Atil et al.** (2024): *Non-Determinism of „Deterministic“ LLM Settings*. [arXiv 2408.04667](https://arxiv.org/abs/2408.04667) | Fünf Modelle bei Temperatur 0, acht Aufgaben, je 10 Läufe. Genauigkeit schwankt bis etwa **15 %** zwischen Läufen mit gleichem Eingang. Texte oft nicht identisch. Ursache ist vor allem die Infrastruktur (Stapelgröße, Gleitkomma). | P, mehrfach überarbeitet | **Alle Bereiche:** Jede LLM-Ausgabe ist eine **Ziehung**, kein fester Wert. Deckt sich mit dem eigenen Befund (5/5 einig nur 34–45 %). |
| **Sclar, Choi, Tsvetkov & Suhr** (2024): *Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design*. [ICLR 2024](https://iclr.cc/virtual/2024/poster/18650) | Rein **formale** Änderungen am Prompt mit gleicher Bedeutung verschieben die Genauigkeit im Mittel um rund 10 Punkte, im Extremfall um bis zu 76. Größere Modelle und mehr Beispiele beheben das nicht. | B (ICLR) | **Evaluationsdesign:** **Spannweite über mehrere Promptformen** ausweisen, nicht eine Form. |

**Einordnung:**
- **Ereigniserkennung** (Text → „Auslöser ja/nein, Art, Region, Schwere“) ist **belegt brauchbar**, wenn danach gemessen wird (EZB, Fed).
- **Kausalketten und Szenarien** aus dem LLM sind **schwach belegt**. Sie sind promptabhängig und nicht wiederholbar. Als **Erklärhilfe** sind sie geeignet, als **Bewertung** nicht.
- **Grenzen sind gut belegt:** Nichtdeterminismus, Promptempfindlichkeit, Überzuversicht, überzeugend falsche Erklärungen, erfundene Zahlen bei Dokumentfragen.

---

## §8 Praxis-Leitlinien und Evaluationsdesign

**Was die Literatur übereinstimmend nahelegt** (zusammengezogen aus §1–§7, besonders Ludwig/Mullainathan/Rambachan, Lopez-Lira/Tang/Zhu, Sclar, Xiong, Upadhyay, FINSABER):

| # | Leitlinie | Herkunft |
|---|---|---|
| 1 | **Rolle festlegen:** Das LLM ist **Messinstrument** (Text → Etikett oder Zahl), nicht **Prognostiker** über dieselben Zahlen | Ludwig et al.; Tan et al.; G7 |
| 2 | **Prüfstichprobe mit Wahrheit:** Für jede Etikettierung eine kleine, von Hand geprüfte Menge, gegen die gemessen wird | Ludwig et al.; Hansen & Kazinnik |
| 3 | **Prüfzeitraum nach dem Wissensstichtag**, den Stichtag selbst messen. Prompt-Anweisungen schützen nicht | Lopez-Lira/Tang/Zhu; Sarkar & Vafa |
| 4 | **Mehrere Ziehungen und Promptformen**, Spannweite ausweisen. Der Anteil über Ziehungen statt der genannten Sicherheit | Atil; Sclar; Xiong |
| 5 | **Ensemble mehrerer Modelle** und Mitteln mit einem Anker (Basisrate, Messung) | Schoenegger et al. |
| 6 | **Nullwelt und triviale Vergleichsregel** (keine Änderung, Kaufen-und-Halten, Umkehrregel), vorab registriert | Upadhyay; FINSABER |
| 7 | **Lange Zeiträume, breiter Querschnitt, Regime getrennt** | FINSABER |
| 8 | **Erklärungen dafür und dagegen**, mit Quelle. Zahlen in Texten maschinell gegen die Quelle prüfen | Si et al.; FinanceBench |
| 9 | **Verbreitung frisst den Vorsprung:** Was alle mit LLMs lesen, ist bald eingepreist | Lopez-Lira & Tang (Fassung 6) |

**Wann sinnvoll** (belegt): Text lesen und strukturieren (Notenbanktexte, Nachrichten, Ankündigungen), Ereignisse erkennen und einordnen, Stimmung als Merkmal für ein nachgelagertes Modell, Wahrscheinlichkeiten für **allgemeine Ereignisfragen** im Ensemble mit Abruf, Aufbereitung und Erklärung für den Menschen.

**Wann nicht sinnvoll** (belegt dagegen): numerische Prognose von Kurs oder Rendite aus denselben Zahlen, autonome Handelsentscheidung, Rückspiele im Trainingszeitraum, in Worten genannte Wahrscheinlichkeiten ohne Nachkalibrierung.

---

## §9 Synthese: wann und wie ein LLM eingesetzt werden kann

**Evidenzstufen:**
- **stark** = mehrere begutachtete Arbeiten oder Notenbankpraxis, gegen Wahrheit gemessen
- **mittel** = begutachtet, aber eng oder mit Vorbehalt
- **schwach** = Preprints, Selbstauskunft, kleine Mengen
- **dagegen** = begutachtete oder vorab registrierte Gegenevidenz

| Einsatzart | Evidenz | Belege | Projektbereich | Bemerkung |
|---|---|---|---|---|
| **Notenbanktexte einordnen** (restriktiv/locker, Uneinigkeit) | **stark** | Hansen & Kazinnik; Peskoff (B); Xu & Vilán (Fed 2026) | **Makro** (E-280 je Notenbank) | Ergänzt das regelbasierte Maß und reagiert früher. Wirkung auf Kurse ist **separat zu messen** |
| **Ereignisse aus Nachrichten erkennen** (Auslöser, Art, Region, Schwere) | **stark bis mittel** | EZB SPOT (AP); Lopez-Lira & Tang | **Risiko, Makro** (Ereignisroute E-283/E-288) | Gestützt ist das **Abwärtsrisiko**, nicht die Richtung. Für Krypto ungeprüft |
| **Text → Merkmal (Einbettung/Stimmung) für ein Messmodell** | **mittel** | Chen/Kelly/Xiu; ChronoGPT | **Signale** (als Beitrag, über die Messnorm) | Klein, kurzfristig, schwindet mit Verbreitung. Für Krypto keine saubere Replikation |
| **Aufbereitung und Zusammenfassung für Dashboard und Mail** | **mittel** | Si et al. (B), FinanceBench | **Dashboard** | Effizienzgewinn belegt. **Übervertrauen** und **erfundene Zahlen** sind belegte Risiken. Zahlen gegenprüfen, Dafür und Dagegen zeigen |
| **Wahrscheinlichkeiten für allgemeine Ereignisfragen** (Termin, Politik, Makro-Ausgang) | **mittel**, 2026 steigend | Halawi; Schoenegger; ForecastBench; Metaculus | **Wahrscheinlichkeiten, Makro** | Nur als **Ensemble mit Abruf**, nachkalibriert, nur nach dem Stichtag geprüft |
| **Regimewechsel vorschlagen** (Kandidaten aus Text, statistische Prüfung) | **schwach** | Yi et al. (P); Mudarisov (B, FinBERT) | **Abhängigkeiten, Makro** | Arbeitsteilung: LLM schlägt vor, Statistik prüft |
| **Kausalketten und Stressszenarien erzählen** | **schwach** | arXiv 2512.07867; Kausal-Preprints | **Abhängigkeiten, Risiko** (nur Information) | Promptabhängig, nicht wiederholbar. **Erklärhilfe, keine Bewertung** |
| **Volatilitätsprognose mit Zeitreihen-Basismodell** | **schwach** | Kronos (B, Selbstauskunft); gemischte Preprints | **Risiko** | EWMA/HAR bleiben der Maßstab |
| **Rendite/Richtung mit Zeitreihen-Basismodell** | **dagegen** | Tan et al. (B); Upadhyay (vorab registriert); Rahimikia | **Signale** | Fertige Modelle schlagen „keine Änderung“ nicht |
| **LLM-Gutachten über dieselben Zahlen wie die Regel** | **dagegen** | Tan et al.; FINSABER; Kim et al. zurückgezogen; eigenes G7 | **Signale** | Deckt sich mit G7 |
| **Autonomer LLM-Handelsagent** | **dagegen** | FINSABER (B); Alpha Arena (Praxis) | **Signale, Hebel** | Handlung bleibt beim Nutzer, das ist richtig |
| **In Worten genannte Sicherheit als Wahrscheinlichkeit** | **dagegen** | Xiong et al. (B) | **Wahrscheinlichkeiten** | Überzuversichtlich. Anteil über Ziehungen plus Nachkalibrierung |
| **Rückspiel mit Modell im Trainingszeitraum** | **dagegen** (methodisch ungültig) | Lopez-Lira/Tang/Zhu; Glasserman & Lin; Sarkar & Vafa; Faria-e-Castro (Beispiel) | **Alle** | Bestätigt die Projektregel |

**Die Linie in einem Satz:** Ein LLM lohnt sich dort, wo es **neue Information aus Text** in eine messbare Form bringt oder **dem Menschen** Gemessenes erklärt. Es lohnt sich nicht dort, wo es **dieselben Zahlen** noch einmal beurteilt oder selbst handelt.

**Hype gegen Beleg (ehrlich gekennzeichnet):**
- **Hype:** Mehragenten-„Handelshäuser“ mit Bull/Bear-Debatte, „LLM schlägt Analysten bei Bilanzen“ (zurückgezogen), „Basismodelle verstehen Kurse“ (nicht belegt) und Ranglisten aus Live-Wettbewerben über zwei Wochen.
- **Beleg:** Klassifikation von Notenbanktexten, Ereignisindizes für das Abwärtsrisiko, Ensemble-Wahrscheinlichkeiten für allgemeine Ereignisse, und die Kontaminationsbefunde.

---

## §10 Offene Fragen und Vorschlag für P3 (nur Vorschlag, keine Messung jetzt)

### 10.1 Fachlich vorgegeben (keine Entscheidung für dich)

Diese Punkte folgen aus Literatur und Projektregeln. Sie sind widersprechbar, aber keine Wahl:

1. **Rolle:** In P3 wird ein LLM nur als **Messinstrument** (Text → Struktur), als **Ensemble-Schätzer für Ereignisfragen** oder als **Erklärer** geprüft. Ein Urteil über dieselben Zahlen wie die Regel wird **nicht erneut** geprüft (G7 und Literatur übereinstimmend).
2. **Jede Prüfung** läuft **nach dem gemessenen Wissensstichtag** des Modells, mit Nullwelt nach Messnorm, Selbsttest mit gepflanztem Effekt, mehreren Ziehungen und Promptformen sowie einer Spannweite.
3. **Gebühren** bleiben außerhalb der Bewertung. **Ein Etikett ist ein Fakt**, keine Begründung. Erst die **gemessene Wirkung** des Ereignisses ist eine Bewertung.
4. **Kostenfrei:** Nur kostenfreie Modelle (Kontingente belegen je Modell). TimeGPT und kostenpflichtige point-in-time-Modelle entfallen.

### 10.2 Messvorschläge für P3 (Reihenfolge nach erwartetem Nutzen)

| # | Vorschlag | Frage | Wie zu messen (Skizze) | Bereich |
|---|---|---|---|---|
| **P3-L1** | **Notenbank-Tonmaß je Region** | Erkennt ein LLM-Tonmaß Wendepunkte der Geldpolitik **früher** als die regelbasierte Zinsbewegung aus E-280? | Reden und Erklärungen (BIS-Redenarchiv, Notenbankseiten; vorher robots.txt prüfen). Etiketten gegen eine **kleine handgeprüfte Menge**. Danach Vorlauf gegen die Zinsentscheidung. Kurswirkung **getrennt** über die Ereignisroute | Makro |
| **P3-L2** | **Ereignisindex nach SPOT-Vorbild** | Steigt ein LLM-Index (Wahrscheinlichkeit × Schwere) aus freien Nachrichtenquellen **vor** den Schock-Ereignissen aus E-279? | Nur Zeitraum nach dem Stichtag. Gemessen wird der **Rand** (Abwärtsrisiko), nicht die Richtung. Nullwelt: Zufallstage im Tagesblock. Eigenen Vorbefund L-C2 (trägt nicht) **zuerst reproduzieren** (R-R11) und den Unterschied begründen (Region und Makro statt Krypto-Vortag) | Risiko, Ereignisroute |
| **P3-L3** | **Wahrscheinlichkeiten für Ereignisfragen** | Wie gut ist ein Ensemble aus 3–5 kostenfreien Modellen mit Abruf bei Fragen wie „Senkt Notenbank X am Termin Y?“ | Brier gegen Basisrate und gegen Marktpreise, wo frei verfügbar. Anteil über Ziehungen statt genannter Sicherheit. Nachkalibrierung. Viele kurze Fragen statt langer Vorwärtsfrist | Wahrscheinlichkeiten, Makro |
| **P3-L4** | **Treue der Erklärung in Mail und Dashboard** | Stimmt jede Zahl und jede Aussage im LLM-Text mit der Quelle überein? | Maschinelle Prüfung jeder Zahl gegen die Quelle. Anteil erfundener oder verdrehter Aussagen. Format „dafür und dagegen“. Das ist **keine Ertragsmessung** | Dashboard |
| **P3-L5** | **Stabilitätsprobe** | Wie stark schwanken die Etiketten aus L1–L3 über Läufe und Promptformen? | 10 Läufe × 3 Formulierungen, Spannweite. Ein Kriterium für jede Freigabe | alle |
| **P3-L6** | **Negativkontrolle Zeitreihen-Basismodell** (niedrige Priorität) | Schlägt Kronos oder Chronos zero-shot „keine Änderung“ oder EWMA bei **Volatilität** von Kernwerten? | Vorab registriert. Erwartung laut Literatur: nein. Nur sinnvoll, wenn es billig ist | Risiko |

### 10.3 Offene Fragen (aus der Literatur nicht beantwortbar)

- **Krypto-spezifisch:** Es gibt keine saubere Replikation von Nachrichten → Rendite für Krypto nach dem Stichtag. Der eigene L-C-Befund (kleine Werte kommen in Nachrichten kaum vor) deutet auf eine **strukturelle** Grenze.
- **Wirkung des Ereignisses je Assetklasse und Horizont** (E-288): Die Literatur misst vor allem Aktien und Bruttoinlandsprodukt. Für Krypto muss das selbst gemessen werden.
- **Point-in-time-Modelle, kostenfrei:** Sind ChronoGPT oder die Kelly-Modelle frei nutzbar und für Deutsch oder Mehrsprachigkeit tauglich? Nicht geprüft.
- **Verbreitung:** Wenn LLM-Lesen von Notenbanktexten Standard ist, ist der Frühvorteil vielleicht schon eingepreist (Lopez-Lira & Tang, Fassung 6).

### 10.4 Deine Entscheidung (später, in P3)

Hier nicht vorgelegt. Diese Recherche ist ein Eingang. Ob und in welcher Reihenfolge P3-L1 bis L6 laufen, ist **eine Entscheidung je Frage**, sobald P3 beginnt.

---

## §11 Quellenliste

**Renditeprognose**
1. Lopez-Lira, A. & Tang, Y. (2023, Fassung 6 2025). *Can ChatGPT Forecast Stock Price Movements? Return Predictability and Large Language Models.* https://arxiv.org/abs/2304.07619
2. Chen, Y., Kelly, B. & Xiu, D. (ab 2022). *Expected Returns and Large Language Models.* Diskussion: https://jacobslevycenter.wharton.upenn.edu/wp-content/uploads/2024/09/ExpectedReturnAndLLM_Discussion_SophiaZhengziLi_NoPause.pdf
3. Kim, A., Muhn, M. & Nikolaev, V. (2024). *Financial Statement Analysis with Large Language Models.* **Zurückgezogen 20.02.2025.** https://arxiv.org/abs/2407.17866v3
4. Bybee, L. (2023). *Surveying Generative AI's Economic Expectations* / *The Ghost in the Machine.* https://arxiv.org/abs/2305.02823
5. Faria-e-Castro, M. & Leibovici, F. (2024). *Artificial Intelligence and Inflation Forecasts.* Federal Reserve Bank of St. Louis Review. https://www.stlouisfed.org/publications/review/2024/nov/artificial-intelligence-and-inflation-forecasts
6. Li, Y. et al. (2024). *A Reflective LLM-based Agent to Guide Zero-shot Cryptocurrency Trading* (CryptoTrade). EMNLP 2024. https://aclanthology.org/2024.emnlp-main.63/

**Kontamination und Vorgriff**
7. Glasserman, P. & Lin, C. (2023). *Assessing Look-Ahead Bias in Stock Return Predictions Generated by GPT Sentiment Analysis.* https://arxiv.org/abs/2309.17322
8. Lopez-Lira, A., Tang, Y. & Zhu, M. (2025). *The Memorization Problem: Can We Trust LLMs' Economic Forecasts?* https://arxiv.org/abs/2504.14765 · https://papers.ssrn.com/abstract=5217505
9. Sarkar, S. K. & Vafa, K. (2024). *Lookahead Bias in Pretrained Language Models.* ICML 2025. https://icml.cc/virtual/2025/48685
10. Didisheim, A., Fraschini, M. & Somoza, L. (2025). *AI's Predictable Memory in Financial Analysis.* Economics Letters. https://faculty.essec.edu/research/16148-ais-predictable-memory-in-financial-analysis
11. He, S., Lv, L., Manela, A. & Wu, J. (2025). *Chronologically Consistent Large Language Models.* https://arxiv.org/abs/2502.21206
12. Kelly, B., Malamud, S., Schwab, J. & Xu, T. A. (2026). *Scaling Point-in-Time Language Models.* https://arxiv.org/abs/2607.11889 · https://www.nber.org/papers/w35247
13. Ludwig, J., Mullainathan, S. & Rambachan, A. (2024/2025). *Large Language Models: An Applied Econometric Framework.* https://arxiv.org/abs/2412.07031 · https://www.nber.org/papers/w33344
14. Wu, Y. & Yang, Y. (2026). *Look-Ahead Bias and Point-in-Time Modeling in LLM-Based Financial Forecasting: A Survey.* https://arxiv.org/abs/2612.13003

**Analyst und Einordner**
15. Hansen, A. L. & Kazinnik, S. (2023/2024). *Can ChatGPT Decipher Fedspeak?* https://www.frbsf.org/research-and-insights/publications/system-research-richmond-fed/2024/03/can-chatgpt-decipher-fedspeak/
16. Peskoff, D. et al. (2023). *GPT Deciphering Fedspeak: Quantifying Dissent Among Hawks and Doves.* Findings of EMNLP 2023. https://aclanthology.org/2023.findings-emnlp.434/
17. Xu, W. & Vilán, D. (2026). *Assessing Monetary Policy Globally: Evidence from LLMs and Semi-structural Models.* FEDS Notes. https://www.federalreserve.gov/econres/notes/feds-notes/assessing-monetary-policy-globally-evidence-from-llms-and-semi-structural-models-20261009.html
18. Kellner, D., Lang, J. H., Rusnák, M. & Nagy, L. J. (2026). *A SPOT in the dark: using AI to assess financial stability risks.* ECB Working Paper 3262. https://econpapers.repec.org/RePEc:ecb:ecbwps:20263262
19. Islam, P. et al. (2023). *FinanceBench: A New Benchmark for Financial Question Answering.* https://arxiv.org/abs/2311.11944
20. Si, C. et al. (2024). *Large Language Models Help Humans Verify Truthfulness — Except When They Are Convincingly Wrong.* NAACL 2024. https://aclanthology.org/2024.naacl-long.81

**Wahrscheinlichkeiten und Kalibrierung**
21. Halawi, D., Zhang, F., Chen, C. & Steinhardt, J. (2024). *Approaching Human-Level Forecasting with Language Models.* NeurIPS 2024. https://arxiv.org/abs/2402.18563
22. Schoenegger, P., Tuminauskaite, I., Park, P. S. & Tetlock, P. E. (2024). *Wisdom of the Silicon Crowd.* Science Advances. https://researchonline.lse.ac.uk/id/eprint/125626
23. Karger, E. et al. (2025). *ForecastBench: A Dynamic Benchmark of AI Forecasting Capabilities.* ICLR 2025. https://arxiv.org/abs/2409.19839 · https://www.forecastbench.org/ · Fortschreibung: https://forecastingresearch.substack.com/p/llms-are-closing-the-gap-on-human
24. Lu, J. (2025). *Evaluating LLMs on Real-World Forecasting Against Expert Forecasters.* https://arxiv.org/abs/2507.04562
25. Metaculus AI Benchmark (2025/2026), Auswertungen: https://www.lesswrong.com/posts/Surnjh8A4WjgtQTkZ/q2-ai-benchmark-results-pros-maintain-clear-lead · https://forum.effectivealtruism.org/posts/LBuyFzF5R45JLTMHS/futureeval-summer-2026-results-pros-beat-bots-gap-remains
26. Xiong, M. et al. (2024). *Can LLMs Express Their Uncertainty?* ICLR 2024. https://arxiv.org/abs/2306.13063

**Zeitreihen-Basismodelle**
27. Tan, M., Merrill, M. A., Gupta, V., Althoff, T. & Hartvigsen, T. (2024). *Are Language Models Actually Useful for Time Series Forecasting?* NeurIPS 2024. https://arxiv.org/abs/2406.16964
28. Upadhyay, R. (2026). *Do Time-Series Foundation Models Forecast Index-Futures Returns? A Preregistered Evaluation.* https://arxiv.org/abs/2611.12141
29. Rahimikia, E., Ni, H. & Wang, W. (2025/2026). *Re(Visiting) Time Series Foundation Models in Finance.* https://arxiv.org/abs/2511.18578
30. Noguer i Alonso, M. & Franklin (2026). *Pretrained Time-Series Foundation Models for Financial Return Forecasting.* https://arxiv.org/abs/2606.27100
31. Shi, Y., Fu, Z. et al. (2025). *Kronos: A Foundation Model for the Language of Financial Markets.* AAAI 2026. https://arxiv.org/abs/2508.02739
32. Volatilität mit Basismodellen (2026). https://arxiv.org/abs/2607.05291

**Agenten**
33. Li, W. W., Kim, H., Cucuringu, M. & Ma, T. (2025). *Can LLM-based Financial Investing Strategies Outperform the Market in Long Run?* (FINSABER). KDD 2026. https://arxiv.org/abs/2505.07078
34. Xiao, Y. et al. (2024). *TradingAgents: Multi-Agents LLM Financial Trading Framework.* https://arxiv.org/abs/2412.20138 · Issue zum Vorgriff: https://github.com/TauricResearch/TradingAgents/issues/805
35. Yu, Y. et al. (2023/2024). *FinMem.* AAAI Spring Symposium 2024. https://arxiv.org/abs/2311.13743
36. Alpha Arena (nof1), Saison 1, Presseberichte: https://protos.com/llm-crypto-trading-contest-finds-llms-cant-trade-crypto · https://decrypt.co/345006/ai-crypto-trading-showdown-deepseek-grok-winning-gemini-implodes

**Risiko, Abhängigkeiten, Grenzen**
37. Yi et al. (2026). LLM und VAR zu Regimewechseln bei Staatsanleihen. https://arxiv.org/abs/2605.30363
38. Mudarisov et al. (2024). Regimeprognose aus Nachrichten. ICAIF 2024. https://openaccess.city.ac.uk/id/eprint/34110/
39. LLM-erzeugte Stressszenarien (2025). https://arxiv.org/abs/2512.07867
40. Atil, B. et al. (2024). *Non-Determinism of „Deterministic“ LLM Settings.* https://arxiv.org/abs/2408.04667
41. Sclar, M., Choi, Y., Tsvetkov, Y. & Suhr, A. (2024). *Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design.* ICLR 2024. https://arxiv.org/abs/2310.11324

**Hinweis zur Güte der Angaben:**
- Bei Nr. 2, 18, 30, 32, 37, 38 und 39 stammen die Kernaussagen aus Abstracts oder Suchzusammenfassungen. Den Volltext habe ich nicht gelesen.
- Die Brier-Werte bei Nr. 21 stammen aus einer Zusammenfassung Dritter.
- Die Alpha-Arena-Zahlen (Nr. 36) weichen je nach Pressequelle voneinander ab.
- Vor einer Verwendung in einer E-Nummer an der Quelle nachprüfen.

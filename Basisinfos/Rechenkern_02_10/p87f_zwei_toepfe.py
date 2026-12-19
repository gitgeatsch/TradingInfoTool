"""p87f (19.12.2026) — BESCHREIBUNG, keine Messung (E-216, E-63; weiterer Blick auf dieselben Zyklen). Nutzer 19.12.: ohne Kapitulation bereits gut investiert; die Bodenbildung
nach der Kapitulation ist ein längerer Prozess und kommt aus einer eigenen Cashreserve.
Topf 1 (Stufen): je 1/3 beim ersten q <= 0,20 / 0,10 / 0,05; was übrig ist: 1/3 nach 1/4, 1/2 nach 1/2 des log. Wegs zum alten Rekord, Rest beim Verlassen der Zone (q > 0,50).
Topf 2 (Reserve), Fassung 2 nach Gegenprüfung: drei gleiche Teile, der erste an der echten Kapitulation (Regel E-317), die übrigen zwei an den nächsten zwei dieser Ereignisse:
  zweites Tief = neuer tiefster Schluss seit der Kapitulation, nachdem der Kurs zwischendurch über dem Kapitulationstag schloss (oder weitere echte Kapitulation, neu nach > 30 T
  ohne weiteren Sturz) · 1/4 des Wegs · 1/2 des Wegs (vom Tief seit Zoneneintritt, log.). Ohne echte Kapitulation bleibt Topf 2 unangetastet.
  Verworfen: Fassung 1 (Teil 2 nach 30-Tage-Frist = Kalender; Rest ganz bei 1/4 - Reserve 2015 nach 50 T und 2020 nach 24 T leer).
Kauf am Folgetag. streng = Umsatz nicht prüfbar zählt nicht; offen = zählt. Nur lesend, Daten bis 04.10.2026. Aufruf vom Projektordner."""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "p87d_staffel_nachzeichnung.py"), encoding="utf-8").read()
exec(src[:src.index("def weg(")])


def toepfe(a, e, offen):
    A, B, ra, er, kap, letzt, tief = [], [], 1.0, set(), None, None, p[a]
    for t in p[a:a + pd.Timedelta(days=1200)].index:
        if t + TAG > p.index[-1]:
            break
        tief = min(tief, p[t])
        x = np.log(p[t] / tief) / np.log(rek[t] / tief)
        if t <= e:
            for g in (0.20, 0.10, 0.05):
                if q[t] <= g and g not in er:
                    er.add(g)
                    n_ = min(1 / 3, ra)
                    A.append((t + TAG, n_, "Stufe %.2f" % g)); ra -= n_
        for m, teil in ((1 / 4, 1 / 3), (1 / 2, 1 / 2)):
            if x >= m and m not in er and ra > 1e-9:
                er.add(m)
                A.append((t + TAG, ra * teil, "Weg %.2f" % m)); ra -= ra * teil
        if q[t] > 0.50 and ra > 1e-9:
            A.append((t + TAG, ra, "Zone verlassen")); ra = 0
        sturz_ = t <= e and best[t]
        echt = sturz_ and (umr[t] >= 0.90 or (offen and np.isnan(umr[t])))
        neu = echt and (letzt is None or (t - letzt).days > 30)
        if sturz_:
            letzt = t
        if kap is None:
            if neu:
                kap, kt, drueber = t, p[t], False
                B.append((t + TAG, 1 / 3, "Kapitulation"))
        elif len(B) < 3:
            anl = []
            if neu or (drueber and p[t] < kt):
                anl.append("zweites Tief")
                drueber = False
            for m in (1 / 4, 1 / 2):
                if x >= m and ("B", m) not in er:
                    er.add(("B", m))
                    anl.append("Weg %.2f" % m)
            for n_ in anl[:3 - len(B)]:
                B.append((t + TAG, 1 / 3, n_))
            kt = min(kt, p[t])
            drueber = drueber or p[t] > p[kap]
    return A, B


for a, e, zu in epi:
    tief = p[a:e].idxmin()
    h = p[tief:].index[p[tief:] >= 1.5 * p[tief]]
    er = h[0] + TAG if len(h) else None
    print("\nEpisode %s bis %s%s · Tief %s" % (a.date(), e.date(), "" if zu else " (läuft)", tief.date()))
    for offen in (False, True):
        A, B = toepfe(a, e, offen)
        s = lambda K, d: sum(g for t, g, _ in K if d is not None and t <= d)
        print(" %s  Topf 1: am Tief %3.0f %%, nach +50 %% %3.0f %% | Topf 2: am Tief %3.0f %%, nach +50 %% %3.0f %%" % ("offen " if offen else "streng", 100 * s(A, tief), 100 * s(A, er), 100 * s(B, tief), 100 * s(B, er)))
        for r in (0.2, 0.3, 0.4):
            print("      Reserve %2.0f %%: gesamt am Tief %3.0f %% -> nach +50 %% %3.0f %% -> am Ende %3.0f %%" % (100 * r, 100 * ((1 - r) * s(A, tief) + r * s(B, tief)), 100 * ((1 - r) * s(A, er) + r * s(B, er)), 100 * ((1 - r) * s(A, p.index[-1]) + r * s(B, p.index[-1]))))
        if not offen:
            print("      Topf 1:", " · ".join("%s %s %.0f %% zu %.0f" % (t.date(), n_, 100 * g, p[t]) for t, g, n_ in A))
        print("      Topf 2:", " · ".join("%s %s %.0f %% zu %.0f" % (t.date(), n_, 100 * g, p[t]) for t, g, n_ in B) or "unangetastet")

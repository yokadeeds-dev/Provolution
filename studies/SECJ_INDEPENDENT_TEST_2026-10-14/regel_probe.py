"""
Probe der Entscheidungsregel (PROTOCOL.md §7) mit absichtlich wertlosen Bewertungen.

Frage: Fällt der Test durch, wenn die Bewerter:innen gar nicht zwischen den Fällen unterscheiden?
Aufruf: python regel_probe.py · ändert nichts, liest nur author_scores.csv.
Auswertung der Ergebnisse: canon/decisions/DEC_2026-12-20_unabhaengiger_test_optionen.md
"""
import warnings

import numpy as np

import analyze as a

warnings.filterwarnings("ignore")
np.seterr(all="ignore")


def main():
    _, author = a.load()
    codes = sorted(author)
    rng = np.random.default_rng(42)
    wrong = dict(zip(codes, codes[1:] + codes[:1]))
    faelle = {f"alle geben überall {v:.2f}": (lambda k, c, x, v=v: v) for v in (0.75, 0.80, 0.85, 0.90, 0.95, 1.00)}
    faelle["reiner Zufall zwischen 0,80 und 1,00"] = lambda k, c, x: rng.uniform(0.8, 1.0)
    faelle["Autoren-Werte des falschen Falls"] = lambda k, c, x: author[wrong[c]][x]
    for name, f in faelle.items():
        ratings = {f"R{k}": {c: {x: float(f(k, c, x)) for x in a.AXES} for c in codes} for k in range(5)}
        res = a.evaluate(ratings, author, verbose=False)
        print(f"{name:<40} MAE SEC-J {res['SECJ']['mae']:.3f} · {a.verdict(res)}")


if __name__ == "__main__":
    main()

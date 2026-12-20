"""
Probe der Entscheidungsregel (PROTOCOL.md §7) mit erfundenen Bewerter:innen.

Wertlose Bewertungen müssen durchfallen, brauchbare sollen bestehen. Je Szenario 100 Durchläufe mit 5 Bewerter:innen.
Aufruf: python regel_probe.py · ändert nichts. Endet mit Fehler, wenn ein wertloses Szenario zu oft besteht.
"""
import sys
import warnings
from collections import Counter

import numpy as np

import analyze as a

warnings.filterwarnings("ignore")
np.seterr(all="ignore")
N = 100


def main():
    _, author, contrast = a.load()
    core = sorted(author)
    codes = sorted(core + list(contrast))
    rng = np.random.default_rng(42)

    def wahr(lo, hi, weak=(0.2, 0.5)):
        """Angenommene wahre Fallwerte: Band-4-Fälle in [lo, hi], Vergleichsfälle in weak."""
        return {c: {x: rng.uniform(*(weak if c in contrast else (lo, hi))) for x in a.AXES} for c in codes}

    def rauschen(w, sd):
        return lambda k, c, x: np.clip(w[c][x] + rng.normal(0, sd), 0, 1)

    def autoren():
        weak = wahr(0, 1)
        return {c: author.get(c, weak[c]) for c in codes}

    def vertauscht(w):
        idx = rng.permutation(len(codes))
        return {c: w[codes[i]] for c, i in zip(codes, idx)}

    wertlos = {f"alle geben überall {v:.2f}": (lambda v=v: lambda k, c, x: v) for v in (0.50, 0.75, 0.90, 1.00)}
    wertlos |= {
        "überall 0,90 mit kleinem Rauschen (0,05)": lambda: lambda k, c, x: np.clip(0.9 + rng.normal(0, 0.05), 0, 1),
        "jede Person ihr eigener Pauschalwert": lambda: (lambda p: lambda k, c, x: p[k])(rng.uniform(0.5, 1, 5)),
        "reiner Zufall zwischen 0,80 und 1,00": lambda: lambda k, c, x: rng.uniform(0.8, 1.0),
        "reiner Zufall zwischen 0 und 1": lambda: lambda k, c, x: rng.uniform(0, 1),
        "einig, aber Fälle zufällig vertauscht": lambda: rauschen(vertauscht(wahr(0.7, 1.0)), 0.05),
    }
    brauchbar = {
        "Band-4-Hebel breit gestreut, Rauschen 0,05": lambda: rauschen(wahr(0.4, 1.0), 0.05),
        "Band-4-Hebel breit gestreut, Rauschen 0,10": lambda: rauschen(wahr(0.4, 1.0), 0.10),
        "frühere Autoren-Werte, Rauschen 0,05": lambda: rauschen(autoren(), 0.05),
        "frühere Autoren-Werte, Rauschen 0,10": lambda: rauschen(autoren(), 0.10),
        "nur zwei Schubladen: Band 4 0,90, Rest 0,30": lambda: lambda k, c, x: 0.3 if c in contrast else 0.9,
    }
    fehler = 0
    for gruppe, faelle in (("WERTLOS", wertlos), ("BRAUCHBAR", brauchbar)):
        print(f"{gruppe:<46}{'bestanden':>10}{'grob':>6}{'nicht':>7}")
        for name, mk in faelle.items():
            z = Counter()
            for _ in range(1 if "überall" in name and "Rauschen" not in name else N):
                f = mk()
                ratings = {f"R{k}": {c: {x: float(f(k, c, x)) for x in a.AXES} for c in codes} for k in range(5)}
                z[a.verdict(a.evaluate(ratings, author, contrast, verbose=False))[0]] += 1
            n = sum(z.values())
            print(f"  {name:<44}{100 * z['bestanden'] / n:>9.0f}%{100 * z['grob'] / n:>5.0f}%{100 * z['nicht bestanden'] / n:>6.0f}%")
            if gruppe == "WERTLOS" and (z["bestanden"] + z["grob"]) / n > 0.05 + 0.03:
                fehler += 1
    if fehler:
        sys.exit(f"{fehler} wertlose Szenarien bestehen zu oft")


if __name__ == "__main__":
    main()

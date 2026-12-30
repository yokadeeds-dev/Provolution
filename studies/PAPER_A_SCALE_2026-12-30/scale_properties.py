"""
Paper A: Belegstand und Eigenschaften der SEC-J-Skala
=====================================================
Rechnet alle Zahlen nach, die Paper A in den Results nennt: Belegstand je Achse, Vergleich mit den
zurückgezogenen Werten, Kombinationen der fünf Ankerstufen, Empfindlichkeit von C11.
Quelle: canon/data/impact_master.yaml (sec_j_scores). Kein Zufall, keine Schätzung.

Aufruf: python studies/PAPER_A_SCALE_2026-12-30/scale_properties.py
"""
import itertools
import os
import statistics
import sys
from fractions import Fraction as F

import yaml

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
AXES = "secj"
W = dict(s=F(30, 100), e=F(25, 100), c=F(30, 100), j=F(15, 100))
W_JUSTICE = dict(s=F(25, 100), e=F(15, 100), c=F(20, 100), j=F(40, 100))
STUFEN = [F(i, 4) for i in range(5)]
VETO, KANDIDATEN = F(1, 2), {"I35", "I36"}  # Kandidaten: geprüft, aber nicht im Katalog der 44 Hebel


def score(v, w=W):
    return sum(w[a] * v[a] for a in AXES)


def klasse(x):
    for grenze, name in ((F(80, 100), "viable"), (F(60, 100), "conditionally viable"), (F(40, 100), "deficient")):
        if x >= grenze:
            return name
    return "not viable"


def laden():
    with open(os.path.join(ROOT, "canon", "data", "impact_master.yaml"), encoding="utf-8") as f:
        s = yaml.safe_load(f)["sec_j_scores"]
    einzeln = {k[:3]: v for k, v in s["individual_calculated"].items()}
    ohne_e = s["e_nicht_belegt"]["hebel"]
    return {**einzeln, **ohne_e}, einzeln, s["neue_hebel_2026_12_27"]["hebel"]


def main():
    hebel, einzeln, neu = laden()
    belegt = {a: [k for k, v in hebel.items() if v.get(a) is not None] for a in AXES}
    print(f"Bewertete Hebel: {len(hebel)}, davon {len(set(hebel) - KANDIDATEN)} aus dem Katalog; mit eigenem J: {len(einzeln)}")
    for a in AXES:
        print(f"  {a.upper()} belegt: {len(belegt[a])}  {', '.join(f'{k} {hebel[k][a]:.2f}' for k in sorted(belegt[a]))}")
    print(f"  belegte Werte zusammen: {sum(map(len, belegt.values()))}")
    je = {k: sum(v.get(a) is not None for a in AXES) for k, v in hebel.items()}
    for n in range(4, -1, -1):
        treffer = sorted(k for k in je if je[k] == n)
        print(f"  {n} Achsen belegt: {len(treffer)}" + (f"  {', '.join(treffer)}" if n else f"  Domänen ganz ohne Beleg: {', '.join(d for d in sorted({k[0] for k in je}) if not any(je[k] for k in je if k[0] == d))}"))
    print(f"  spätere Hebel: {len(neu)}, J belegt: {sum(v['j'] is not None for v in neu.values())}")

    print("\nAlt gegen neu (nur belegte Werte)")
    alle = []
    for a in AXES:
        paare = []
        for k in belegt[a]:
            alt = [v for n, v in hebel[k].items() if n.startswith(f"{a}_bis_")]
            assert len(alt) == 1, (k, a, alt)
            paare.append((alt[0], hebel[k][a]))
        diff = [n - o for o, n in paare]
        alle += diff
        print(f"  {a.upper()}: n = {len(diff)}, niedriger: {sum(d < 0 for d in diff)}, Median der Änderung {statistics.median(diff):+.2f} ({min(diff):+.2f} bis {max(diff):+.2f})")
    print(f"  alle: n = {len(alle)}, niedriger: {sum(d < 0 for d in alle)}, Median {statistics.median(alle):+.2f}")

    print("\nAlle Kombinationen der fünf Ankerstufen")
    kombis = [dict(zip(AXES, t)) for t in itertools.product(STUFEN, repeat=4)]
    frei = [v for v in kombis if v["j"] >= VETO]
    print(f"  {len(kombis)} insgesamt, {len(frei)} ohne Veto")
    for name in ("viable", "conditionally viable", "deficient", "not viable"):
        print(f"    {name}: {sum(klasse(score(v)) == name for v in frei)}")
    for a in "sec":
        null = [v for v in frei if v[a] == 0]
        ok = [v for v in null if score(v) >= F(60, 100)]
        print(f"  {a.upper()} = 0: {len(ok)} von {len(null)} erreichen 0,60; höchster Wert {float(max(map(score, null))):.3f}")
    c = [v for v in frei if v["c"] == F(1, 2) and v["j"] == F(1, 2)]
    print(f"  C = J = 0,50: höchster Wert {float(max(map(score, c))):.3f} ({klasse(max(map(score, c)))})")

    c11 = {a: F(str(hebel['C11'][a])) for a in AXES}
    print(f"\nC11: {float(score(c11)):.4f} ({klasse(score(c11))}); Gleichgewichtung {float(sum(c11.values()) / 4):.4f}; JUSTICE-Gewichte {float(score(c11, W_JUSTICE)):.4f}")
    for a in AXES:
        for d in (F(-1, 4), F(1, 4)):
            v = {**c11, a: c11[a] + d}
            print(f"  {a.upper()} {float(d):+.2f}: {'Veto' if v['j'] < VETO else f'{float(score(v)):.4f} ({klasse(score(v))})'}")


if __name__ == "__main__":
    main()

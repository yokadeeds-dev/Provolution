"""
SEC-J Independent Test · Auswertung (vorab festgelegt, PROTOCOL.md §6)
=====================================================================

Liest ratings/*.csv (eine Datei pro Bewerter:in, Format score_sheet_template.csv) und
author_scores.csv. Erst nach Abschluss aller Bewertungen ausführen.

Über das Ergebnis entscheiden nur die externen Bewertungen (Protokoll 2.0, Entscheidung 2026-12-20):
  - Krippendorff-α (Intervallskala) über alle Fälle und getrennt über die Band-4-Fälle → Reliabilität
  - mittlere Streuung zwischen den Bewerter:innen je Achse                             → Reliabilität
  - Abstand der Band-4-Fälle zu den vier Vergleichsfällen, exakter Permutationstest    → Trennschärfe
Nur berichtet, ohne Einfluss auf das Ergebnis:
  - ICC(2,1) und ICC(2,k)
  - Vergleich mit den früheren Autoren-Werten (Stand impact v2.14): MAE, Spearman-ρ, J-Warnschwelle, J-Veto
Selbsttest mit synthetischen Daten: python analyze.py --selftest
"""

import csv
import glob
import itertools
import os
import sys
import warnings

import numpy as np

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
AXES = ["S", "E", "C", "J"]
W = {"S": 0.30, "E": 0.25, "C": 0.30, "J": 0.15}


def krippendorff_alpha_interval(m):
    """m: Bewerter × Fälle, np.nan = fehlend. Intervall-Metrik."""
    m = np.asarray(m, dtype=float)
    vals, d_o_num, n_pairable = [], 0.0, 0
    for col in m.T:
        v = col[~np.isnan(col)]
        if len(v) < 2:
            continue
        vals.append(v)
        diffs = (v[:, None] - v[None, :]) ** 2
        d_o_num += diffs.sum() / (len(v) - 1)
        n_pairable += len(v)
    if n_pairable < 2:
        return np.nan
    allv = np.concatenate(vals)
    d_e = ((allv[:, None] - allv[None, :]) ** 2).sum() / (n_pairable * (n_pairable - 1))
    d_o = d_o_num / n_pairable
    return np.nan if d_e == 0 else 1 - d_o / d_e


def icc2(m):
    """ICC(2,1) und ICC(2,k) nach Shrout & Fleiss; m: Fälle × Bewerter, vollständig."""
    m = np.asarray(m, dtype=float)
    if np.isnan(m).any():  # „?“ vergeben: ICC nicht berechenbar, α schon
        return np.nan, np.nan
    n, k = m.shape
    grand = m.mean()
    msr = k * ((m.mean(1) - grand) ** 2).sum() / (n - 1)
    msc = n * ((m.mean(0) - grand) ** 2).sum() / (k - 1)
    sse = ((m - m.mean(1, keepdims=True) - m.mean(0, keepdims=True) + grand) ** 2).sum()
    mse = sse / ((n - 1) * (k - 1))
    icc1 = (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)
    icck = (msr - mse) / (msr + (msc - mse) / n)
    return icc1, icck


def spearman(a, b):
    ok = ~(np.isnan(a) | np.isnan(b))
    a, b = np.asarray(a)[ok], np.asarray(b)[ok]
    ra = np.argsort(np.argsort(a)).astype(float)
    rb = np.argsort(np.argsort(b)).astype(float)
    return float(np.corrcoef(ra, rb)[0, 1])


def cohen_kappa(x, y):
    x, y = np.asarray(x, bool), np.asarray(y, bool)
    po = np.mean(x == y)
    pe = np.mean(x) * np.mean(y) + np.mean(~x) * np.mean(~y)
    return np.nan if pe == 1 else (po - pe) / (1 - pe)


def secj(s, e, c, j):
    return W["S"] * s + W["E"] * e + W["C"] * c + W["J"] * j


def _matrix(ratings, codes, ax):
    """Bewerter × Fälle für eine Achse oder den Gesamtwert SECJ."""
    if ax == "SECJ":
        return np.array([[secj(*(ratings[r][c][a] for a in AXES)) for c in codes] for r in sorted(ratings)])
    return np.array([[ratings[r][c][ax] for c in codes] for r in sorted(ratings)])


def _fallmittel(m):
    """Mittel über die Bewerter:innen je Fall; „?“ zählt nicht mit, nur „?“ ergibt nan."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmean(m, axis=0)


def separation(means, is_contrast):
    """Abstand Band-4-Fälle minus Vergleichsfälle und exakter einseitiger Permutations-p-Wert."""
    means, is_contrast = np.asarray(means, float), np.asarray(is_contrast, bool)
    ok = ~np.isnan(means)  # Fälle, für die niemand einen Gesamtwert vergeben hat, zählen nicht mit
    means, is_contrast = means[ok], is_contrast[ok]
    k = int(is_contrast.sum())
    if k < 3 or len(means) - k < 3:
        return np.nan, np.nan
    total, n = means.sum(), len(means)

    def diff(weak_sum):
        return (total - weak_sum) / (n - k) - weak_sum / k

    obs = diff(means[is_contrast].sum())
    perm = np.array([diff(means[list(i)].sum()) for i in itertools.combinations(range(n), k)])
    return float(obs), float(np.mean(perm >= obs - 1e-12))


def evaluate(ratings, author, contrast, verbose=True):
    """ratings: {rater: {code: {axis: wert}}} · author: {code: {axis: wert}} (nur Band-4-Fälle, nur Vergleich)
    contrast: Menge der Codes der Vergleichsfälle"""
    codes = sorted(next(iter(ratings.values())))
    core = [c for c in codes if c not in contrast]
    res = {}
    for ax in AXES + ["SECJ"]:
        m = _matrix(ratings, codes, ax)
        i1, ik = icc2(m.T)
        mean_core = _fallmittel(_matrix(ratings, core, ax))
        auth = np.array([secj(*(author[c][a] for a in AXES)) if ax == "SECJ" else author[c][ax] for c in core])
        res[ax] = {
            "alpha": krippendorff_alpha_interval(m),
            "alpha_core": krippendorff_alpha_interval(_matrix(ratings, core, ax)),
            "icc21": i1, "icc2k": ik,
            "rater_sd": float(np.mean([np.nanstd(c, ddof=1) for c in m.T if np.sum(~np.isnan(c)) > 1] or [np.nan])),  # mittlere Streuung zwischen Bewerter:innen je Fall
            "fehlend": float(np.mean(np.isnan(m))),  # Anteil „?“
            "mae": float(np.nanmean(np.abs(mean_core - auth))), "spearman": spearman(mean_core, auth),
        }
    m = _matrix(ratings, codes, "SECJ")
    rng = np.random.default_rng(42)
    boots = [krippendorff_alpha_interval(m[:, rng.integers(0, len(codes), len(codes))]) for _ in range(1000 if verbose else 0)]
    res["SECJ"]["alpha_ci90"] = tuple(np.nanpercentile(boots, [5, 95])) if boots else (np.nan, np.nan)
    res["sep"], res["sep_p"] = separation(_fallmittel(m), [c in contrast for c in codes])
    jm = _fallmittel(_matrix(ratings, core, "J"))
    ja = np.array([author[c]["J"] for c in core])
    res["J_warn_kappa"] = cohen_kappa(jm < 0.80, ja < 0.80)
    res["J_veto_rater"] = int(np.sum(_fallmittel(_matrix(ratings, codes, "J")) < 0.50))
    if verbose:
        print(f"Bewerter:innen: {len(ratings)} · Fälle: {len(codes)}, davon {len(codes) - len(core)} Vergleichsfälle")
        print(f"{'Achse':<6}{'α alle':>8}{'α Band4':>9}{'Streuung':>10}{'ICC21':>8}{'ICC2k':>8}{'?':>6}  | nur Vergleich: {'MAE':>6}{'ρ':>7}")
        for ax in AXES + ["SECJ"]:
            r = res[ax]
            print(f"{ax:<6}{r['alpha']:8.2f}{r['alpha_core']:9.2f}{r['rater_sd']:10.3f}{r['icc21']:8.2f}{r['icc2k']:8.2f}{100 * r['fehlend']:5.0f}%"
                  f"  | {'':<14} {r['mae']:6.3f}{r['spearman']:7.2f}")
        lo, hi = res["SECJ"]["alpha_ci90"]
        print(f"SEC-J α, 90 %-KI (Bootstrap über Fälle): {lo:.2f} … {hi:.2f}")
        print(f"Trennschärfe: Band-4-Fälle liegen {res['sep']:+.2f} über den Vergleichsfällen (p = {res['sep_p']:.3f})")
        print(f"J-Veto laut Bewerter-Mittel: {res['J_veto_rater']} · J-Warnschwelle κ zu Autoren (nur Vergleich): {res['J_warn_kappa']:.2f}")
        print(verdict(res)[1])
    return res


ALPHA_OK, ALPHA_GUT = 0.667, 0.80  # Krippendorff: vorläufig / zuverlässig
MAX_RATER_SD = 0.20                # größte zulässige mittlere Streuung zwischen Bewerter:innen auf einer Achse
MAX_FEHLEND = 0.25                 # größter zulässiger Anteil von Bewertungen ohne Gesamtwert (mindestens ein „?“)
MIN_SEP, MAX_P = 0.10, 0.05        # Mindestabstand und Signifikanz der Trennschärfe


def verdict(res):
    """Vorab festgelegte Entscheidungsregel (PROTOCOL.md §7). Rückgabe: (Stufe, Text). Autoren-Werte gehen nicht ein.

    nicht bestanden · grob (trennt stark von schwach, nicht die Band-4-Hebel untereinander) · bestanden
    """
    s = res["SECJ"]
    sd = max(res[ax]["rater_sd"] for ax in AXES)
    gruende = []
    if s["fehlend"] > MAX_FEHLEND:
        gruende.append(f"{100 * s['fehlend']:.0f} % der Bewertungen ohne Gesamtwert (zu viele „?“)")
    if not s["alpha"] >= ALPHA_OK:  # auch NaN (alle Werte gleich) fällt durch
        gruende.append(f"α = {s['alpha']:.2f} < {ALPHA_OK}")
    if sd > MAX_RATER_SD:
        gruende.append(f"Streuung auf einer Achse {sd:.2f} > {MAX_RATER_SD}")
    if not (res["sep"] >= MIN_SEP and res["sep_p"] <= MAX_P):
        gruende.append(f"keine Trennschärfe (Abstand {res['sep']:+.2f}, p = {res['sep_p']:.3f})")
    if gruende:
        return "nicht bestanden", "Ergebnis: NICHT BESTANDEN: " + "; ".join(gruende)
    guete = "zuverlässig" if s["alpha"] >= ALPHA_GUT else "vorläufig zuverlässig"
    schwach = [ax for ax in AXES if not res[ax]["alpha"] >= ALPHA_OK]
    zusatz = f"; Achsen mit α < {ALPHA_OK}: {', '.join(schwach)}" if schwach else ""
    if not s["alpha_core"] >= ALPHA_OK:
        return "grob", (f"Ergebnis: GROB BESTANDEN: {guete} (α = {s['alpha']:.2f}), trennt die Vergleichsfälle ab, "
                        f"unterscheidet die Band-4-Hebel untereinander aber nicht verlässlich (α = {s['alpha_core']:.2f}){zusatz}")
    return "bestanden", (f"Ergebnis: BESTANDEN: {guete} (α = {s['alpha']:.2f}, nur Band-4-Hebel {s['alpha_core']:.2f}), "
                         f"Trennschärfe {res['sep']:+.2f}{zusatz}")


def _wert(r, a):
    """Zahl zwischen 0 und 1 oder „?“ (nicht beurteilbar → nan). Leere Felder sind ein Fehler."""
    txt = r[a].strip().replace(",", ".")
    if txt == "?":
        return np.nan
    try:
        v = float(txt)
    except ValueError:
        v = -1.0
    if not 0 <= v <= 1:
        sys.exit(f"{r['rater_id']} {r['code']} {a}: „{r[a]}“ ist weder eine Zahl von 0 bis 1 noch „?“")
    return v


def load():
    """Rückgabe: ratings, author (nur Band-4-Fälle), contrast (Codes der Vergleichsfälle)"""
    with open(os.path.join(HERE, "cases.csv"), encoding="utf-8") as f:
        cases = {r["code"]: r["rolle"] for r in csv.DictReader(f)}
    contrast = {c for c, rolle in cases.items() if rolle == "vergleich"}
    test = contrast | {c for c, rolle in cases.items() if rolle == "test"}
    author = {}
    with open(os.path.join(HERE, "author_scores.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            author[r["code"]] = {a: float(r[a.lower()]) for a in AXES}
    ratings = {}
    for path in sorted(glob.glob(os.path.join(HERE, "ratings", "*.csv"))):
        with open(path, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                if r["code"] not in test or r.get("runde", "1") != "1":
                    continue
                ratings.setdefault(r["rater_id"], {})[r["code"]] = {a: _wert(r, a) for a in AXES}
    for rater, d in ratings.items():
        if set(d) != test:
            sys.exit(f"{rater}: Bewertungen unvollständig, es fehlen {sorted(test - set(d))}")
    return ratings, author, contrast


def selftest():
    """Prüft die Kennzahlen gegen Referenzwerte und die Regel gegen synthetische Bewertungen."""
    rng = np.random.default_rng(42)
    codes = [f"F{i:02d}" for i in range(1, 17)]
    contrast = set(codes[12:])
    truth = {c: {a: float(rng.uniform(0.2, 0.4) if c in contrast else rng.uniform(0.4, 1.0)) for a in AXES} for c in codes}
    author = {c: truth[c] for c in codes if c not in contrast}
    out = {}
    for noise in (0.02, 0.30):
        ratings = {f"R{k}": {c: {a: float(np.clip(truth[c][a] + rng.normal(0, noise), 0, 1)) for a in AXES}
                             for c in codes} for k in range(1, 6)}
        gut = ratings if noise == 0.02 else gut
        out[noise] = evaluate(ratings, author, contrast, verbose=False)
    lo, hi = out[0.02], out[0.30]
    assert lo["SECJ"]["alpha"] > 0.9 and verdict(lo)[0] == "bestanden", verdict(lo)
    assert hi["SECJ"]["alpha"] < lo["SECJ"]["alpha"] and verdict(hi)[0] == "nicht bestanden", verdict(hi)
    # Autoren-Werte dürfen das Ergebnis nicht beeinflussen
    falsch = {c: {a: 0.0 for a in AXES} for c in author}
    assert verdict(evaluate(ratings, falsch, contrast, verbose=False)) == verdict(hi)
    # „?“: wenige schaden nicht, viele lassen den Test durchfallen
    for anteil, soll in ((0.10, "bestanden"), (0.50, "nicht bestanden")):
        mit = {r: {c: dict(v) for c, v in d.items()} for r, d in gut.items()}
        for d in mit.values():
            for v in d.values():
                if rng.uniform() < anteil:
                    v["E"] = np.nan
        assert verdict(evaluate(mit, author, contrast, verbose=False))[0] == soll, (anteil, soll)
    # Krippendorff-α-Referenz: perfekte Übereinstimmung = 1
    assert abs(krippendorff_alpha_interval([[0.2, 0.5, 0.9], [0.2, 0.5, 0.9]]) - 1) < 1e-12
    # Referenzbeispiel Krippendorff (2011) „Computing Krippendorff's Alpha-Reliability“, 4 × 12, Intervall-α = 0,849
    n = np.nan
    ref = [[1, 2, 3, 3, 2, 1, 4, 1, 2, n, n, n], [1, 2, 3, 3, 2, 2, 4, 1, 2, 5, n, 3],
           [n, 3, 3, 3, 2, 3, 4, 2, 2, 5, 1, n], [1, 2, 3, 3, 2, 4, 4, 1, 2, 5, 1, n]]
    assert abs(krippendorff_alpha_interval(ref) - 0.849) < 0.0005, krippendorff_alpha_interval(ref)
    # Permutationstest: perfekte Trennung von 4 aus 16 → p = 1/1820
    assert abs(separation(np.r_[np.full(12, 0.9), np.full(4, 0.3)], [False] * 12 + [True] * 4)[1] - 1 / 1820) < 1e-9
    print(f"Selbsttest OK · Rauschen 0,02: α = {lo['SECJ']['alpha']:.2f}, {verdict(lo)[0]} · "
          f"Rauschen 0,30: α = {hi['SECJ']['alpha']:.2f}, {verdict(hi)[0]}")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        ratings, author, contrast = load()
        if len(ratings) < 3:
            sys.exit(f"Nur {len(ratings)} vollständige Bewertungssätze in ratings/ — mindestens 3 nötig (PROTOCOL.md §4).")
        evaluate(ratings, author, contrast)

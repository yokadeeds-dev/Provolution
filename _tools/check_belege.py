"""
Belegprüfung (Stufe 1): Kanon-Zahl gegen Quelle
================================================
v0.1 · 2026-12-21

Prüft canon/data/belege.yaml gegen canon/data/co2_master.yaml und die
abgelegten Quelltexte. Deterministisch, ohne Netz.

Fehlercodes (jeder macht die CI rot):
  OHNE_BELEG        Kanon-Zahl steht weder unter belege noch unter offen
  OFFEN_VERWAIST    Eintrag unter offen gibt es im Kanon nicht (mehr)
  ZIEL_UNBEKANNT    ziel zeigt auf keinen Wert im Kanon
  DOPPELT           ziel ist mehrfach belegt oder zugleich offen
  DRIFT             wert im Beleg weicht vom Kanon ab
  QUELLE_UNBEKANNT  Zahl nennt eine Quelle, die unter quellen fehlt
  ZITAT_FEHLT       Quelle ist intern/auszug, aber die Zahl hat kein Zitat
  ZITAT_NICHT_IN_QUELLE  Zitat steht nicht wörtlich im Quelltext
  ZAHL_NICHT_IM_ZITAT    Zahl kommt im Zitat nicht vor
  RECHNUNG          Rechnung ergibt nicht den Kanon-Wert (Rundung auf dessen Stellen)
  BEDEUTUNG         Rolle des Kanon-Werts passt nicht zur Bedeutung der Quellzahlen
                    (z. B. ein Anteil trägt eine Einsparung: EMF-45-%-Fall)
  GRENZE            Annahme liegt über der belegten Obergrenze aus einer Quelle
  SCHEMA            Pflichtfeld fehlt oder hat einen unbekannten Wert
  PROGNOSE_IM_KANON   Prognose aus zu_pruefen.yaml steht zugleich als Wert im Kanon oder zählt in der Summe
  PROGNOSE_HERKUNFT   Eingangszahl der Prognose hat weder quelle noch art: annahme
  PROGNOSE_RECHNUNG   Spanne oder Summe der Prognosen passt nicht zur Rechnung
  PROFIL_OHNE_BELEG   Zeichen im Boden-und-Arten-Profil ohne vollständigen Beleg
  PROFIL_AUFLAGE      Minus im Profil ohne Auflage
  PROFIL_PFLICHT      Pflicht-Hebel fehlt im Profil oder das Profil wird verrechnet
  MSA_OHNE_QUELLE     MSA-Wert in impact_master.yaml ohne Quelle

canon/data/zu_pruefen.yaml hält Prognosen für nicht belegte Hebel. Optionales Feld kanon_ziel
nennt den Kanon-Wert, zu dem die Prognose gehört; der muss null (nicht belegt) sein.

Zahlen mit art: annahme sind Setzungen von Provolution (z. B. Zielfläche).
Sie werden gezählt und, wo vorhanden, gegen obergrenze {quelle, wert, zitat} geprüft.
Zahlen mit art: ohne_quelle sind Messgrößen (z. B. Raten), für die keine Primärquelle
vorliegt. Sie werden gezählt und im Bericht ausgewiesen.

Aufrufe:
  python _tools/check_belege.py              Prüfung + Bericht
  python _tools/check_belege.py --selbsttest Fehlfälle aus canon/belege/fehlfaelle/
                                             müssen jeweils ihren Fehler auslösen
  python _tools/check_belege.py --pdf ID=PFAD
                                             Zitate der Quelle ID gegen das lokale
                                             PDF prüfen (braucht pypdf), SHA-256 ausgeben
"""
from __future__ import annotations

import ast
import copy
import hashlib
import math
import re
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
BELEGE = ROOT / "canon/data/belege.yaml"
ZU_PRUEFEN = ROOT / "canon/data/zu_pruefen.yaml"
PROFIL = ROOT / "canon/data/boden_arten_profil.yaml"
IMPACT = ROOT / "canon/data/impact_master.yaml"
FEHLFAELLE = ROOT / "canon/belege/fehlfaelle"
KANON = {"co2_master.yaml": ROOT / "canon/data/co2_master.yaml"}

QUELLTYPEN = {"intern", "auszug", "ausstehend"}
BEDEUTUNGEN = {"einsparung", "anteil", "minderungsanteil", "bestand", "rate", "flaeche"}
# anteil           = Anteil an etwas (z. B. "45 % der Emissionen stammen aus Material"): trägt nie einen Kanon-Wert
# minderungsanteil = Anteil eines Bestands, der wegfällt (in %, höchstens 100): Einsparung = minderungsanteil × bestand
ROLLEN = {"einsparung", "bestand"}
PROFIL_ZEICHEN = {"+", "0", "-", "+-", "?"}
PROFIL_GELESEN = {"volltext", "zusammenfassung"}
KONSTANTEN = {"C_ZU_CO2": 44 / 12}


# ---------- Kanon lesen ----------

def kanon_zahlen(kanon: dict[str, dict]) -> dict[str, object]:
    """Alle Kanon-Zahlen, für die ein Beleg verlangt wird (Pfad -> Wert)."""
    out: dict[str, object] = {}
    co2 = kanon["co2_master.yaml"]
    for dom, d in (co2.get("domains") or {}).items():
        for app, v in (d.get("apps") or {}).items():
            out[f"co2_master.yaml#domains.{dom}.apps.{app}"] = v
    for cid, c in ((co2.get("community_integrations") or {}).get("integrations") or {}).items():
        out[f"co2_master.yaml#community_integrations.integrations.{cid}.co2_impact_gt_per_year"] = c.get("co2_impact_gt_per_year")
    out["co2_master.yaml#validation.global_emissions_baseline"] = (co2.get("validation") or {}).get("global_emissions_baseline")
    return out


def wert_an(kanon: dict[str, dict], ziel: str):
    datei, _, pfad = ziel.partition("#")
    node = kanon.get(datei)
    if node is None:
        raise KeyError(ziel)
    for teil in pfad.split("."):
        if not isinstance(node, dict) or teil not in node:
            raise KeyError(ziel)
        node = node[teil]
    return node


# ---------- Text und Zahlen ----------

def norm(text: str) -> str:
    t = unicodedata.normalize("NFKC", text)
    t = t.replace("\u00ad", "")
    t = re.sub(r"-\s*\n\s*", "-", t)  # Trennstrich am Zeilenende
    for a, b in (("\u2212", "-"), ("\u2013", "-"), ("\u2014", "-"), ("\u2019", "'"), ("\u2018", "'"),
                 ("\u201c", '"'), ("\u201d", '"'), ("\u201e", '"'), ("\u00a0", " "), ("\u202f", " ")):
        t = t.replace(a, b)
    t = re.sub(r"\s+", " ", t).strip()
    # Tiefgestellte Ziffern trennt die PDF-Extraktion oft ab: "CO 2 e" -> "CO2e"
    t = re.sub(r"\b(CO|CH|N) ?([24]) ?(e|eq)\b", r"\1\2\3", t)
    return re.sub(r"\b(CO|CH) ([24])\b", r"\1\2", t)


def zahlen_im_text(text: str) -> list[float]:
    """Alle Lesarten jeder Zahl im Text (deutsch und englisch)."""
    werte: list[float] = []
    for tok in re.findall(r"\d+(?:[.,]\d+)*", text):
        kand = set()
        if "." in tok and "," in tok:
            if tok.rfind(",") > tok.rfind("."):
                kand.add(tok.replace(".", "").replace(",", "."))
            else:
                kand.add(tok.replace(",", ""))
        elif "," in tok:
            kand.add(tok.replace(",", "."))
            if re.fullmatch(r"\d{1,3}(,\d{3})+", tok):
                kand.add(tok.replace(",", ""))
        elif "." in tok:
            kand.add(tok)
            if re.fullmatch(r"\d{1,3}(\.\d{3})+", tok):
                kand.add(tok.replace(".", ""))
        else:
            kand.add(tok)
        for k in kand:
            try:
                werte.append(float(k))
            except ValueError:
                pass
    # Tausender mit Leerzeichen ("13 800 million tonnes", IEA-Schreibweise)
    for tok in re.findall(r"(?<![\d.,])\d{1,3}(?: \d{3})+(?![\d.,])", text):
        werte.append(float(tok.replace(" ", "")))
    return werte


def stellen(x: float) -> int:
    s = repr(float(x))
    if "e" in s:
        return 12
    return len(s.split(".")[1].rstrip("0")) if "." in s else 0


# ---------- Rechnung ----------

def mitte(a, b):
    return (a + b) / 2


FUNKTIONEN = {"mitte": mitte}
_ERLAUBT = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Name, ast.Load, ast.Constant, ast.Call,
            ast.Add, ast.Sub, ast.Mult, ast.Div, ast.USub, ast.UAdd)


def rechne(ausdruck: str, namen: dict[str, float]) -> float:
    baum = ast.parse(ausdruck, mode="eval")
    for n in ast.walk(baum):
        if not isinstance(n, _ERLAUBT):
            raise ValueError(f"nicht erlaubt in Rechnung: {type(n).__name__}")
        if isinstance(n, ast.Call) and not (isinstance(n.func, ast.Name) and n.func.id in FUNKTIONEN):
            raise ValueError("nur Funktion mitte() erlaubt")
    umgebung = {**KONSTANTEN, **FUNKTIONEN, **namen}
    return float(eval(compile(baum, "<rechnung>", "eval"), {"__builtins__": {}}, umgebung))


def namen_in(ausdruck: str) -> set[str]:
    return {n.id for n in ast.walk(ast.parse(ausdruck, mode="eval")) if isinstance(n, ast.Name)} - set(FUNKTIONEN) - set(KONSTANTEN)


# ---------- Prüfung ----------

def pruefe(belege: dict, kanon: dict[str, dict], root: Path = ROOT) -> tuple[list[tuple[str, str, str]], dict]:
    fehler: list[tuple[str, str, str]] = []
    stat = {"belegt": 0, "ohne_quelle": 0, "annahmen": 0, "annahmen_mit_grenze": 0, "zitate_geprueft": 0, "zitate_intern": 0, "zitate_ausstehend": 0, "zitate_auszug_unbestaetigt": 0, "offen": 0}

    def f(code, wo, text):
        fehler.append((code, wo, text))

    quellen = belege.get("quellen") or {}
    texte: dict[str, str] = {}
    for qid, q in quellen.items():
        typ = q.get("typ")
        if typ not in QUELLTYPEN:
            f("SCHEMA", qid, f"Quelltyp {typ!r} unbekannt")
            continue
        if typ in ("intern", "auszug"):
            p = root / str(q.get("datei", ""))
            if not q.get("datei") or not p.is_file():
                f("SCHEMA", qid, f"Quelldatei fehlt: {q.get('datei')}")
            else:
                texte[qid] = norm(p.read_text(encoding="utf-8"))

    alle = kanon_zahlen(kanon)
    gesehen: dict[str, str] = {}

    for b in belege.get("belege") or []:
        bid = str(b.get("id", "?"))
        ziel = b.get("ziel")
        for feld in ("id", "ziel", "wert", "rolle", "zahlen", "rechnung"):
            if feld not in b:
                f("SCHEMA", bid, f"Feld {feld} fehlt")
        if "ziel" not in b or "rechnung" not in b or "zahlen" not in b:
            continue
        if ziel in gesehen:
            f("DOPPELT", bid, f"{ziel} schon belegt durch {gesehen[ziel]}")
        gesehen[ziel] = bid
        try:
            kw = wert_an(kanon, ziel)
        except KeyError:
            f("ZIEL_UNBEKANNT", bid, ziel)
            continue
        wert = b.get("wert")
        if kw is None or wert is None or not math.isclose(float(kw), float(wert), abs_tol=1e-12):
            f("DRIFT", bid, f"Beleg {wert} ≠ Kanon {kw}")
        rolle = b.get("rolle")
        if rolle not in ROLLEN:
            f("SCHEMA", bid, f"Rolle {rolle!r} unbekannt")

        zahlen = b.get("zahlen") or {}
        werte: dict[str, float] = {}
        for zn, z in zahlen.items():
            wo = f"{bid}.{zn}"
            if z.get("bedeutung") not in BEDEUTUNGEN:
                f("SCHEMA", wo, f"Bedeutung {z.get('bedeutung')!r} unbekannt")
            werte[zn] = float(z.get("wert"))
            if z.get("bedeutung") == "minderungsanteil" and not (0 < werte[zn] <= 100 and z.get("einheit") == "%"):
                f("SCHEMA", wo, "minderungsanteil braucht einheit % und einen Wert über 0 bis 100")
            if z.get("art") not in (None, "annahme", "ohne_quelle"):
                f("SCHEMA", wo, f"art {z.get('art')!r} unbekannt")
            if z.get("art") == "ohne_quelle":
                stat["ohne_quelle"] += 1
            if z.get("art") == "annahme":
                stat["annahmen"] += 1
                og = z.get("obergrenze")
                if og:
                    stat["annahmen_mit_grenze"] += 1
                    gq, gz, gw = og.get("quelle"), og.get("zitat"), og.get("wert")
                    if gq not in quellen or quellen[gq].get("typ") == "ausstehend" or not gz or gw is None:
                        f("SCHEMA", wo, "obergrenze braucht abgelegte quelle, wert und zitat")
                    elif gq in texte and norm(gz) not in texte[gq]:
                        f("ZITAT_NICHT_IN_QUELLE", wo, f"Obergrenze {gz!r} nicht in {quellen[gq].get('datei')}")
                    elif not any(math.isclose(v, float(gw), rel_tol=1e-9) for v in zahlen_im_text(norm(gz))):
                        f("ZAHL_NICHT_IM_ZITAT", wo, f"Obergrenze {gw} nicht in {gz!r}")
                    elif abs(werte[zn]) > float(gw) + 1e-12:
                        f("GRENZE", wo, f"Annahme {z.get('wert')} über Obergrenze {gw} ({gq})")
            qid = z.get("quelle")
            if qid not in quellen:
                f("QUELLE_UNBEKANNT", wo, str(qid))
                continue
            typ = quellen[qid].get("typ")
            zitat = z.get("zitat")
            if typ == "ausstehend":
                stat["zitate_ausstehend"] += 1
                if zitat:
                    f("SCHEMA", wo, "Zitat bei Quelle 'ausstehend': Quelle erst ablegen")
                continue
            if not zitat:
                f("ZITAT_FEHLT", wo, f"Quelle {qid} ist {typ}")
                continue
            if qid in texte and norm(zitat) not in texte[qid]:
                f("ZITAT_NICHT_IN_QUELLE", wo, f"{zitat!r} nicht in {quellen[qid].get('datei')}")
                continue
            if not any(math.isclose(v, abs(werte[zn]), rel_tol=1e-9) for v in zahlen_im_text(norm(zitat))):
                f("ZAHL_NICHT_IM_ZITAT", wo, f"{z.get('wert')} nicht in {zitat!r}")
                continue
            if typ == "intern":
                stat["zitate_intern"] += 1
            elif not quellen[qid].get("pdf_sha256"):
                stat["zitate_auszug_unbestaetigt"] += 1
            else:
                stat["zitate_geprueft"] += 1

        try:
            benutzt = namen_in(b["rechnung"])
            fremd = benutzt - set(zahlen)
            if fremd:
                f("RECHNUNG", bid, f"unbekannte Namen {sorted(fremd)}")
            else:
                erg = rechne(b["rechnung"], werte)
                if wert is not None:
                    tol = 0.5 * 10 ** (-stellen(float(wert))) + 1e-12
                    if abs(erg - float(wert)) > tol:
                        f("RECHNUNG", bid, f"{b['rechnung']} = {erg:.6g}, Kanon {wert} (Toleranz {tol:.2g})")
        except (SyntaxError, ValueError, ZeroDivisionError) as e:
            f("RECHNUNG", bid, str(e))
            benutzt = set(zahlen)

        bed = {zahlen[n].get("bedeutung") for n in benutzt if n in zahlen}
        if "anteil" in bed:
            f("BEDEUTUNG", bid, "ein Anteil trägt keinen absoluten Kanon-Wert")
        elif rolle == "einsparung" and "einsparung" not in bed and not {"rate", "flaeche"} <= bed \
                and not {"minderungsanteil", "bestand"} <= bed:
            f("BEDEUTUNG", bid, f"Einsparung braucht eine Einsparung, Rate × Fläche oder Minderungsanteil × Bestand, hat {sorted(bed)}")
        elif rolle == "bestand" and "bestand" not in bed:
            f("BEDEUTUNG", bid, f"Bestand braucht eine Bestandszahl, hat {sorted(bed)}")
        stat["belegt"] += 1

    gruende = {"indirekt_nicht_addiert", "null_nicht_belegt", "in_anderem_wert_enthalten",
               "summenwirksam_ohne_herleitung"}
    stat["offen_nach_grund"] = {}
    for eintrag in belege.get("offen") or []:
        ziel = eintrag.get("ziel") if isinstance(eintrag, dict) else eintrag
        grund = eintrag.get("grund") if isinstance(eintrag, dict) else None
        if grund not in gruende:
            f("SCHEMA", str(ziel), f"Grund {grund!r} unbekannt")
        stat["offen_nach_grund"][grund] = stat["offen_nach_grund"].get(grund, 0) + 1
        if grund == "null_nicht_belegt" and ziel in alle and alle[ziel] is not None:
            f("SCHEMA", str(ziel), f"Grund null_nicht_belegt, Kanon-Wert ist aber {alle[ziel]}")
        if ziel in gesehen:
            f("DOPPELT", ziel, "zugleich belegt und offen")
        gesehen.setdefault(ziel, "offen")
        if ziel not in alle:
            f("OFFEN_VERWAIST", ziel, "nicht (mehr) im Kanon")
        stat["offen"] += 1
    for ziel in alle:
        if ziel not in gesehen:
            f("OHNE_BELEG", ziel, f"Kanon-Wert {alle[ziel]} ohne Beleg und nicht unter offen")
    return fehler, stat


def pruefe_prognosen(zp: dict, kanon: dict[str, dict]) -> list[tuple[str, str, str]]:
    """Prognosen bleiben vom Kanon getrennt, haben eine Herkunft und rechnen auf."""
    fehler: list[tuple[str, str, str]] = []
    if zp.get("zaehlt_in_summe") is not False:
        fehler.append(("PROGNOSE_IM_KANON", "zu_pruefen", "zaehlt_in_summe muss false sein"))
    summe = [0.0, 0.0]
    for eid, e in (zp.get("eintraege") or {}).items():
        for feld in ("name", "zahlen", "fehlt"):
            if feld not in e:
                fehler.append(("SCHEMA", eid, f"Feld {feld} fehlt"))
        ziel = e.get("kanon_ziel")
        if ziel:
            try:
                if wert_an(kanon, ziel) is not None:
                    fehler.append(("PROGNOSE_IM_KANON", eid, f"{ziel} hat einen Kanon-Wert"))
            except KeyError:
                fehler.append(("ZIEL_UNBEKANNT", eid, ziel))
        zahlen = e.get("zahlen") or {}
        for zn, z in zahlen.items():
            if not z.get("quelle") and z.get("art") != "annahme":
                fehler.append(("PROGNOSE_HERKUNFT", f"{eid}.{zn}", "weder quelle noch art: annahme"))
        spanne = e.get("prognose")
        if spanne is None:
            continue
        werte = {n: float(z["wert"]) for n, z in zahlen.items()}
        try:
            for i, feld in enumerate(("rechnung_hoch", "rechnung_tief")):
                erg = rechne(e[feld], werte)
                if abs(erg - spanne[i]) > 0.005 + 1e-9:
                    fehler.append(("PROGNOSE_RECHNUNG", eid, f"{feld} = {erg:.4g}, eingetragen {spanne[i]}"))
                summe[i] += spanne[i]
        except (KeyError, NameError, SyntaxError, ValueError, ZeroDivisionError) as err:
            fehler.append(("PROGNOSE_RECHNUNG", eid, str(err)))
    soll = (zp.get("summe") or {}).get("prognose") or [None, None]
    if None in soll or any(abs(a - b) > 0.005 for a, b in zip(summe, soll)):
        fehler.append(("PROGNOSE_RECHNUNG", "summe", f"Summe der Grenzen {summe[0]:.2f} bis {summe[1]:.2f}, eingetragen {soll}"))
    return fehler


def pruefe_profil(profil: dict) -> list[tuple[str, str, str]]:
    """Boden-und-Arten-Profil: jedes Zeichen außer ? hat einen Beleg, jedes Minus eine Auflage."""
    fehler: list[tuple[str, str, str]] = []
    if profil.get("verrechnet") is not False:
        fehler.append(("PROFIL_PFLICHT", "profil", "verrechnet muss false sein"))
    hebel = profil.get("hebel") or {}
    for h in profil.get("pflicht") or []:
        if not hebel.get(h):
            fehler.append(("PROFIL_PFLICHT", h, "Pflicht-Hebel ohne Profil"))
    for eid, e in [*hebel.items(), *(profil.get("massnahmen") or {}).items()]:
        if not e:
            continue
        for feld in profil["felder"]:
            wo, zeichen = f"{eid}.{feld}", e.get(feld)
            if zeichen not in PROFIL_ZEICHEN:
                fehler.append(("SCHEMA", wo, f"unbekanntes Zeichen {zeichen!r}"))
                continue
            if zeichen == "?":
                continue
            beleg = (e.get("belege") or {}).get(feld) or {}
            if not (beleg.get("doi") and beleg.get("befund")) or beleg.get("gelesen") not in PROFIL_GELESEN:
                fehler.append(("PROFIL_OHNE_BELEG", wo, "doi, befund oder gelesen fehlt"))
            elif beleg["gelesen"] == "zusammenfassung" and beleg.get("vorlaeufig") is not True:
                fehler.append(("PROFIL_OHNE_BELEG", wo, "nur Zusammenfassung gelesen, vorlaeufig: true fehlt"))
            for w in beleg.get("weitere") or []:
                if not (w.get("doi") and w.get("befund")) or w.get("gelesen") not in PROFIL_GELESEN:
                    fehler.append(("PROFIL_OHNE_BELEG", wo, f"weitere Quelle {w.get('kurz')}: doi, befund oder gelesen fehlt"))
            if zeichen == "-" and not e.get("auflage"):
                fehler.append(("PROFIL_AUFLAGE", wo, "Minus ohne auflage"))
    return fehler


def pruefe_msa(msa: dict) -> list[tuple[str, str, str]]:
    """MSA-Werte (zurückgezogen 2026-12-22) dürfen nur mit Quelle zurückkehren."""
    felder = ("baseline", "provolution_scenario_2050", "improvement")
    if msa.get("quelle"):
        return []
    return [("MSA_OHNE_QUELLE", f"msa_index.{f}", f"{msa[f]} ohne quelle") for f in felder if msa.get(f) is not None]


def lade_msa() -> dict:
    return yaml.safe_load(IMPACT.read_text(encoding="utf-8"))["environmental"]["biodiversity"]["msa_index"]


def lade_kanon() -> dict[str, dict]:
    return {k: yaml.safe_load(p.read_text(encoding="utf-8")) for k, p in KANON.items()}


def setze(kanon: dict, ziel: str, wert) -> None:
    datei, _, pfad = ziel.partition("#")
    node = kanon[datei]
    teile = pfad.split(".")
    for t in teile[:-1]:
        node = node.setdefault(t, {})
    node[teile[-1]] = wert


def selbsttest() -> int:
    """Jeder Fehlfall muss seinen erwarteten Fehler auslösen. Sonst fällt der Prüfer durch."""
    basis = yaml.safe_load(BELEGE.read_text(encoding="utf-8"))
    kanon0 = lade_kanon()
    faelle = sorted(FEHLFAELLE.glob("*.yaml"))
    if not faelle:
        print("❌ keine Fehlfälle gefunden")
        return 1
    durch = 0
    for p in faelle:
        fall = yaml.safe_load(p.read_text(encoding="utf-8"))
        belege = copy.deepcopy(basis)
        kanon = copy.deepcopy(kanon0)
        for ziel, w in (fall.get("kanon_zusatz") or {}).items():
            setze(kanon, ziel, w)
        if "beleg" in fall:
            ersetzt = fall["beleg"]
            belege["belege"] = [b for b in belege["belege"] if b.get("id") != ersetzt.get("id")] + [ersetzt]
        fehler, _ = pruefe(belege, kanon)
        if "prognose_zusatz" in fall:
            zp = yaml.safe_load(ZU_PRUEFEN.read_text(encoding="utf-8"))
            zp["eintraege"].update(fall["prognose_zusatz"])
            fehler += pruefe_prognosen(zp, kanon)
        if "profil_zusatz" in fall:
            profil = yaml.safe_load(PROFIL.read_text(encoding="utf-8"))
            profil["hebel"].update(fall["profil_zusatz"])
            fehler += pruefe_profil(profil)
        if "msa_zusatz" in fall:
            fehler += pruefe_msa({**lade_msa(), **fall["msa_zusatz"]})
        codes = {c for c, _, _ in fehler}
        ok = fall["erwartet"] in codes
        durch += not ok
        print(f"{'✅' if ok else '❌ DURCHGEWUNKEN'} {p.name}: erwartet {fall['erwartet']}, gefunden {sorted(codes) or '—'}")
    print(f"\nSelbsttest: {len(faelle) - durch}/{len(faelle)} Fehlfälle erkannt")
    return 1 if durch else 0


def pdf_pruefung(arg: str) -> int:
    qid, _, pfad = arg.partition("=")
    try:
        from pypdf import PdfReader
    except ImportError:
        print("pypdf fehlt: pip install pypdf")
        return 2
    daten = Path(pfad).read_bytes()
    text = norm("\n".join(s.extract_text() or "" for s in PdfReader(pfad).pages))
    belege = yaml.safe_load(BELEGE.read_text(encoding="utf-8"))
    fehlt = 0
    for b in belege.get("belege") or []:
        for zn, z in (b.get("zahlen") or {}).items():
            if z.get("quelle") == qid and z.get("zitat"):
                ok = norm(z["zitat"]) in text
                fehlt += not ok
                print(f"{'✅' if ok else '❌'} {b['id']}.{zn}: {z['zitat']!r}")
    print(f"\nsha256: {hashlib.sha256(daten).hexdigest()}")
    print("Alle Zitate im PDF: Hash als pdf_sha256 eintragen." if not fehlt else f"{fehlt} Zitat(e) nicht im PDF.")
    return 1 if fehlt else 0


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if "--selbsttest" in sys.argv:
        return selbsttest()
    if "--pdf" in sys.argv:
        return pdf_pruefung(sys.argv[sys.argv.index("--pdf") + 1])
    belege = yaml.safe_load(BELEGE.read_text(encoding="utf-8"))
    kanon = lade_kanon()
    fehler, s = pruefe(belege, kanon)
    zp = yaml.safe_load(ZU_PRUEFEN.read_text(encoding="utf-8"))
    fehler += pruefe_prognosen(zp, kanon)
    profil = yaml.safe_load(PROFIL.read_text(encoding="utf-8"))
    fehler += pruefe_profil(profil) + pruefe_msa(lade_msa())
    for code, wo, text in fehler:
        print(f"❌ {code} {wo}: {text}")
    print(f"\nBelegt: {s['belegt']} Werte · offen: {s['offen']} · "
          f"Annahmen: {s['annahmen']} (davon {s['annahmen_mit_grenze']} mit Obergrenze aus Quelle) · "
          f"Messgrößen ohne Primärquelle: {s['ohne_quelle']}")
    for g, n in sorted(s["offen_nach_grund"].items(), key=lambda x: str(x[0])):
        print(f"  offen, {g}: {n}")
    print(f"Zitate: {s['zitate_geprueft']} gegen Primärquelle (PDF-Hash) · "
          f"{s['zitate_intern']} nur gegen Repo-Text (keine Primärquelle) · "
          f"{s['zitate_auszug_unbestaetigt']} nur gegen Auszug (PDF-Abgleich fehlt) · "
          f"{s['zitate_ausstehend']} ausstehend")
    hoch, tief = zp["summe"]["prognose"]
    print(f"Zu prüfen: {len(zp['eintraege'])} Einträge · Prognose {hoch} bis {tief} Gt/Jahr, zählt nicht in der Summe")
    geprueft = sum(e["status"] != "nicht_geprueft" for e in profil["hebel"].values() if e)
    print(f"Boden-und-Arten-Profil: {geprueft} von {len(profil['pflicht'])} Pflicht-Hebeln mindestens teilweise geprüft")
    print("✅ keine Fehler" if not fehler else f"\n{len(fehler)} Fehler")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())

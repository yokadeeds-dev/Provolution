# DEC 2026-12-21: Belegregel auch für J

**Status:** ✅ ENTSCHIEDEN am 2026-12-21 (Yoka, „nach Empfehlung“ auf die offenen Punkte von Paper A). **Umgesetzt** am 2026-12-21: `DEC_2026-12-21_j_belege_pruefung.md`, `impact_master.yaml` v2.21. Veto-Umgang mit `?` (Punkt 2): „Veto ungeprüft“ (Yoka, Entscheidungskarte 2026-12-21).
**Anlass:** Paper A (Protokollpaper, `manuscript/paper_a/`) beschreibt die Belegregel als Kern. Seit `DEC_2026-12-19_E_methode` und `DEC_2026-12-20_s_c_belege_pruefung` gilt sie für S, E und C, nicht für J. Ein Gutachter würde fragen, warum ausgerechnet die Achse mit Veto ohne Beleg bleibt.

## Entscheidung

Die Belegregel gilt für alle vier Achsen. Ein J-Wert zählt nur, wenn eine zitierte Quelle ihn stützt; sonst steht `?`.

## Umsetzung (offen)

1. Quellenprüfung der 25 einzeln geführten J-Werte in `canon/data/impact_master.yaml` (`sec_j_scores.individual_calculated`), Verfahren wie bei S und C: neue Werte auf den fünf Ankerstufen, alte Werte kein Ausgangspunkt, Ergebnis als eigene DEC.
2. Vorher ist festzulegen, wie das Veto mit `?` umgeht. Ohne belegtes J kann weder ein Veto ausgelöst noch ausgeschlossen werden.
3. Danach `STATUS.md` §3 (J-Veto-Auslösungen, Warnschwellen) und Paper A anpassen.

## Bis dahin

Die J-Werte bleiben unverändert stehen und gelten als **vorläufige Autoren-Urteile, nicht quellengeprüft**. Aussagen wie „kein Hebel löst das Veto aus“ und „drei Hebel unter der Warnschwelle“ sind entsprechend als vorläufig zu kennzeichnen.

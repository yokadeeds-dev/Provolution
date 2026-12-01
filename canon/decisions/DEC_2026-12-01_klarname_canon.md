# DEC 2026-12-01: Klarname im Canon und in den Studien durch „Yoka“ ersetzt

**Status:** ✅ Entscheidung von Yoka (2026-12-01, „folge deiner Empfehlung“); Regel: Der bürgerliche Name wird nicht verwendet, immer „Yoka“.
**Umfang:** `canon/` und `studies/`: 14 Dateien, 23 Zeilen (Autor- und Verfasser-Felder, Fußzeilen). Der Probatio-Familia-Spiegel (`yokadeeds-dev/Probatio-Familia`, PR 47) wurde gleichzeitig angepasst, damit Canon und Spiegel übereinstimmen.
**Nicht geändert, bewusst offen (Rückfrage an Yoka):** Zitier- und Veröffentlichungsdaten (`CITATION.cff`, `.zenodo.json`, Zitierhinweis und Autorenzeile in `README.md`), `manuscript/` samt `peer_reviews/` und das Blind-Skript `_tools/make_blind.py`. Dort dient der Name der Zitierbarkeit und Zuordnung (Zenodo, Journal-Einreichung), und das Blind-Skript ersetzt den Namen für das Peer-Review durch „[Author]“. Eine Änderung braucht eine eigene Entscheidung, weil sie die Zitierung und bereits vergebene Kennungen berührt.
**Nicht geändert:** Der Git-Verlauf (das Repo ist öffentlich). Umschreiben nur nach eigenem Ja von Yoka.
**Prüfung:** `_tools/spec_consistency_audit.py --ci` besteht.

## Nachtrag 2026-12-01: Zitier- und Einreichungsdateien (Entscheidung von Yoka)
Wo der Name **sachlich gebraucht** wird (Zitierdaten, Einreichung, Blind-Skript), steht der bürgerliche Name **ohne** „Yoka“. „Yoka“ ist der Arbeitsname und gehört nicht in den formalen Namen. Überall sonst steht nur „Yoka“.
- **Ohne „Yoka“ im Namen:** `CITATION.cff` (`given-names`), `.zenodo.json` (`creators.name`), Zitierhinweis in `README.md` („Nachname, T.“), `manuscript/` (Titelseite, Anschreiben, Einreichungs- und Peer-Review-Paket, Entwurf, BibTeX-Eintrag) und `_tools/make_blind.py` (Suchtext für „[Author]“ an die neue Schreibweise angepasst).
- **Nur „Yoka“:** Autorenzeile in `README.md`, Autorfelder in `manuscript/peer_reviews/` (Systemprompts).
- **Unverändert:** Git-Verlauf und die GitHub-Releases v2.2 und v2.3. Es existiert noch keine Zenodo-DOI.
- **Offen:** ORCID-Profil (veröffentlichter Name) und die tatsächliche Einreichung bei der Zeitschrift, beides liegt bei Yoka.
**Prüfung:** `_tools/spec_consistency_audit.py --ci` besteht, `make_blind.py` kompiliert.
**Blind-Skript getestet (2026-12-01):** `_tools/make_blind.py` nutzt jetzt Pfade relativ zum Repo (`manuscript/MANUSCRIPT_DRAFT_v0.1.md`, Ausgabe in `manuscript/_blind_out/`, nicht eingecheckt) und liest auch Dateien mit Windows-Zeilenenden. Die Blind-Fassung enthält weder den Namen noch Kontakt-Mail, ORCID, Ort oder Repo-URL (0 Treffer). Nicht geprüft: weitere Hinweise auf die Autorschaft im Text, etwa Projektname oder Domäne (`provolution.org`).

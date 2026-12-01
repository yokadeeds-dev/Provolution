# DEC 2026-12-01: Klarname im Canon und in den Studien durch „Yoka“ ersetzt

**Status:** ✅ Entscheidung von Yoka (2026-12-01, „folge deiner Empfehlung“); Regel: Der bürgerliche Name wird nicht verwendet, immer „Yoka“.
**Umfang:** `canon/` und `studies/`: 14 Dateien, 23 Zeilen (Autor- und Verfasser-Felder, Fußzeilen). Der Probatio-Familia-Spiegel (`yokadeeds-dev/Probatio-Familia`, PR 47) wurde gleichzeitig angepasst, damit Canon und Spiegel übereinstimmen.
**Nicht geändert, bewusst offen (Rückfrage an Yoka):** Zitier- und Veröffentlichungsdaten (`CITATION.cff`, `.zenodo.json`, Zitierhinweis und Autorenzeile in `README.md`), `manuscript/` samt `peer_reviews/` und das Blind-Skript `_tools/make_blind.py`. Dort dient der Name der Zitierbarkeit und Zuordnung (Zenodo, Journal-Einreichung), und das Blind-Skript ersetzt den Namen für das Peer-Review durch „[Author]“. Eine Änderung braucht eine eigene Entscheidung, weil sie die Zitierung und bereits vergebene Kennungen berührt.
**Nicht geändert:** Der Git-Verlauf (das Repo ist öffentlich). Umschreiben nur nach eigenem Ja von Yoka.
**Prüfung:** `_tools/spec_consistency_audit.py --ci` besteht.

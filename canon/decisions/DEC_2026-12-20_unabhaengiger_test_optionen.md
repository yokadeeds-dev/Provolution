# DEC 2026-12-20: Unabhängiger Test, womit wird verglichen?

**Status:** ✅ ENTSCHIEDEN am 2026-12-20: **Option A** (Yoka, Entscheidungskarte „Ja, alle drei (1A 2A 3A)“). Umgesetzt im Protokoll 2.0.
**Auftrag:** Yoka, 2026-12-20 („weiter“ zu den offenen Punkten nach der E-Methode)
**Vorgänger:** `DEC_2026-10-14_secj_independent_test` · `DEC_2026-12-19_E_methode`
**Zeitpunkt:** Es sind noch keine Bewertungen erhoben und nichts ist vorab registriert. Jede Änderung ist jetzt noch sauber möglich.

## Entscheidung und Umsetzung

Der Test misst, ob die Externen untereinander übereinstimmen und schwache von starken Fällen trennen. Die Autoren-Werte zählen nur noch als Vergleich.

- **Vier Vergleichsfälle** sind geschrieben: Biokraftstoffe, Kernkraft-Neubau, BECCS/DAC, Solar-Geoengineering (`vergleichsfaelle/`, mit Quellen). Alle 16 Fälle sind neu gemischt (F01–F16).
- **Neue Regel** in `PROTOCOL.md` §7 und `analyze.py`. Die Autoren-Werte können das Ergebnis nicht mehr beeinflussen; der Selbsttest prüft das.
- **`?` ist erlaubt**, höchstens 25 % der Gesamtwerte dürfen deshalb fehlen.
- **Abweichung von Punkt 2 der Empfehlung:** Alle Autoren-Werte kommen aus dem Stand v2.14, auch S, C und J, weil S und C seit der Neubewertung meist `?` sind.

**Probe mit erfundenen Bewertern** (`regel_probe.py`):

| Art | Verhalten der Bewerter:innen | bestanden | grob | nicht |
|---|---|---:|---:|---:|
| wertlos | alle geben überall 0,50 | 0 % | 0 % | 100 % |
| wertlos | alle geben überall 0,75 | 0 % | 0 % | 100 % |
| wertlos | alle geben überall 0,90 | 0 % | 0 % | 100 % |
| wertlos | alle geben überall 1,00 | 0 % | 0 % | 100 % |
| wertlos | überall 0,90 mit kleinem Rauschen (0,05) | 0 % | 0 % | 100 % |
| wertlos | jede Person ihr eigener Pauschalwert | 0 % | 0 % | 100 % |
| wertlos | reiner Zufall zwischen 0,80 und 1,00 | 0 % | 0 % | 100 % |
| wertlos | reiner Zufall zwischen 0 und 1 | 0 % | 0 % | 100 % |
| wertlos | einig, aber Fälle zufällig vertauscht | 4 % | 1 % | 95 % |
| brauchbar | Band-4-Hebel breit gestreut, Rauschen 0,05 | 100 % | 0 % | 0 % |
| brauchbar | Band-4-Hebel breit gestreut, Rauschen 0,10 | 79 % | 21 % | 0 % |
| brauchbar | frühere Autoren-Werte, Rauschen 0,05 | 1 % | 99 % | 0 % |
| brauchbar | frühere Autoren-Werte, Rauschen 0,10 | 0 % | 100 % | 0 % |
| brauchbar | nur zwei Schubladen: Band 4 0,90, Rest 0,30 | 0 % | 100 % | 0 % |

Pauschalwerte fallen jetzt immer durch. Die unterste Zeilengruppe zeigt auch die Grenze: Liegen die Band-4-Hebel wirklich so eng beieinander wie in den früheren Autoren-Werten, ist nur „grob bestanden“ erreichbar.

## Anlass

Der Test vergleicht externe Bewertungen mit den Autoren-Werten vom Stand v2.14. Von den 12 Testfällen haben seit der E-Methode nur noch zwei einen E-Wert: F09 (D16, 0,75) und F10 (K02, 0,00). Für die anderen zehn gibt es keinen gültigen SEC-J mehr, mit dem man vergleichen könnte.

## Wichtiger Nebenbefund: Die Regel lässt wertlose Bewertungen durch (Stand vor der Änderung)

Die Autoren-Werte der Testfälle liegen alle eng beieinander (SEC-J 0,85 bis 0,93). Ich habe die festgelegte Regel mit absichtlich unbrauchbaren Bewertungen geprüft (je 5 erfundene Bewerter):

| Verhalten der Bewerter | Abweichung SEC-J | Urteil nach damaliger Regel |
|---|---:|---|
| alle geben überall 0,90 | 0,017 | zuverlässig, **reproduziert** |
| alle geben überall 1,00 | 0,098 | zuverlässig, **reproduziert** |
| Zufallszahlen zwischen 0,80 und 1,00 | 0,017 | zuverlässig, **reproduziert** |
| Autoren-Werte, aber jeweils vom falschen Hebel | 0,025 | zuverlässig, **reproduziert** |
| alle geben überall 0,80 | 0,102 | zuverlässig, teilweise reproduziert |

Ein bestandener Test würde also nicht zeigen, dass jemand die Hebel unterscheiden kann. In einem Peer-Review wäre das ein naheliegender Einwand. Das Protokoll nennt die enge Spannweite als Einschränkung, zieht diese Folge aber nicht. Das gilt unabhängig von der E-Methode.

## Optionen

| | Vergleich mit | Was der Test aussagt | Schwäche |
|---|---|---|---|
| **A (Empfehlung)** | nichts als Maßstab. Bewertet wird blind; entscheidend ist, ob die Externen untereinander übereinstimmen und die Fälle unterscheiden | ob die Skala trägt | sagt allein nichts darüber, ob die Autoren-Werte stimmen |
| **B** | geltende Werte | ob S, C und J reproduziert werden | E und SEC-J nur bei 2 von 12 Fällen prüfbar |
| **C** | alte Werte (v2.14), wie heute vorgesehen | ob frühere Werte reproduziert werden | prüft Werte, die nicht mehr gelten; Regel lässt Zufall durch |
| **D** | geltende Werte, neue Fälle | vollständiger Vergleich | nur 5 Hebel haben E, zwei davon sind Trainingsfälle. Zu wenige |

## Empfehlung im Einzelnen: A, mit den Autoren-Werten nur als Beigabe

1. **Hauptfrage ist F1** (Übereinstimmung der Externen untereinander). Sie braucht keine Autoren-Werte und ist von der E-Methode nicht betroffen.
2. **Die Autoren-Werte werden mitberichtet**, aber ohne „bestanden“ oder „nicht bestanden“: S, C und J gegen den geltenden Stand; E und SEC-J gegen v2.14, ausdrücklich als historische Referenz.
3. **`?` ist für Bewerter erlaubt**, wenn die Fallmappe für E nicht reicht. Heute verlangt die Skala, keine Achse leer zu lassen. Wie oft `?` vorkommt, wird selbst ein Ergebnis.
4. **Arm B wird Pflicht** (Biokraftstoffe, Kernkraft, BECCS/DAC, Solar-Geoengineering). Ohne schwache Fälle lässt sich nicht zeigen, dass die Skala unterscheidet. Das beantwortet zugleich Punkt 1 der offenen Fragen in `DEC_2026-10-14_secj_independent_test`.
5. **Zusatzbedingung für „zuverlässig“:** Krippendorff-α muss über alle 16 Fälle mindestens 0,667 erreichen. Gleichförmige Bewertungen (α nicht berechenbar, zählt als nicht bestanden) und reiner Zufall fallen dann durch.
6. **Gegenprobe:** Vor der Registrierung muss das Auswertungsskript die gleichförmigen und die zufälligen Bewertungen aus der Tabelle durchfallen lassen. Vertauschte Hebel erkennt die Übereinstimmung untereinander nicht, dafür wird die Rangfolge gegenüber den Autoren-Werten mitberichtet.

**Aufwand für die Externen:** 16 statt 12 Fälle, nach der bisherigen Schätzung etwa 3 bis 4 statt 2 bis 3 Stunden.

## Folgen nach der Wahl

| Wahl | Zu ändern |
|---|---|
| A | PROTOCOL §1, §5 bis §7, RUBRIC (Hinweis zu `?`), `analyze.py`, vier neutrale Fallmappen, Anfrage-Vorlage |
| B | `author_scores.csv`, `analyze.py` (fehlende Werte), PROTOCOL §1 und §7 |
| C | PROTOCOL: Hinweis, dass historische Werte geprüft werden |
| D | erst möglich, wenn deutlich mehr Hebel einen belegten E-Wert haben |

## Unabhängig von der Wahl

- Auch S und C der Autoren sind bei keinem Hebel voll belegt (`DEC_2026-12-20_s_c_belege_pruefung`). Ein Vergleich mit ihnen (Option B) prüft also ebenfalls nur Autoren-Urteile. Das spricht zusätzlich für A.
- `author_scores.csv` enthält für K02 und K03 S-Werte, die mit den früheren, höheren CO₂-Mengen vergeben wurden (`DEC_2026-12-19_d19_k03_flaechenrechnung`, `DEC_2026-12-20_k01_k02_k04_herleitung`).
- Skala: Die Bewerter arbeiten in Schritten von 0,05, die geltenden E-Werte nutzen nur die fünf Ankerstufen. Für den Vergleich ist das unkritisch, es gehört aber ins Protokoll.
- Weiter offen aus dem Oktober: wer anfragt, Aufwandsentschädigung, Plattform für die Registrierung.

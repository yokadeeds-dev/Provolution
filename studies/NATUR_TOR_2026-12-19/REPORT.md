# Natur-Tor: erste Prüfung von fünf Hebeln (C11, C12, B12, D19, K03)

**Datum:** 2026-12-19 · **Status:** KI-Ersteinschätzung, kein unabhängiges Review; die Auflagen gelten mit dem Merge durch Yoka
**Regel:** [`canon/de/06_framework_extensions_v2.0_SECJ.md` §12](../../canon/de/06_framework_extensions_v2.0_SECJ.md) · [`DEC_2026-12-18_natur_tor`](../../canon/decisions/DEC_2026-12-18_natur_tor.md)

> **Normative Setzung, keine Messung:** Verknüpfungen, Skalen und die Schwelle 0,50 sind Wertentscheidungen. Die J_Natur-Werte unten sind begründete Schätzungen, keine Messwerte.

## Ergebnis

| Hebel | Ergebnis | Kern |
|---|---|---|
| **C11** Erneuerbare | BESTANDEN MIT AUFLAGE | nicht in Schutzgebieten, keine neuen Staudämme an frei fließenden Flüssen |
| **C12** Speicher | BESTANDEN MIT AUFLAGE | kein Lithium aus gefährdeten Salzseen, Pumpspeicher nur abseits von Flüssen |
| **B12** Biomasse | **NICHT GEPRÜFT** (nicht bestimmbar) | der Kanon beschreibt nicht, woher die Biomasse kommt |
| **D19** Algen-Bioraffinerie | NICHT BERÜHRT | geschlossene Anlagen an Industriestandorten |
| **K03** Kelp | BESTANDEN MIT AUFLAGE | Wiederherstellung ja, Großkulturen erst nach Prüfung |

Kein Hebel erhält als Ganzes ein Natur-Veto. Einzelne **Teilpfade** sind gestoppt. J, SEC-J und alle CO₂-Werte bleiben unverändert.

## Methode

Ein globaler Hebel ist kein einzelnes Projekt. Geprüft werden deshalb seine Teilpfade. „Bestanden mit Auflage“ heißt: Der Hebel ist zulässig, soweit er die zulässigen Teilpfade nutzt. Das ersetzt keine Prüfung des einzelnen Standorts.

„J_Natur vorher“ ist der geschätzte Wert vor der Veto-Kaskade. Gibt es in Stufe 1 oder 2 eine bessere Alternative, ist sie Pflicht und der schädliche Teilpfad gestoppt. Wo nur der Einzelfall entscheidet, steht „am Standort“.

## C11 Erneuerbare

| Teilpfad | J_Natur vorher | Grund | Kaskade | Ergebnis |
|---|---|---|---|---|
| Solar auf Dächern und versiegelten Flächen | – | kein Eingriff in einen Lebensraum | – | nicht berührt |
| Anlagen in Schutzgebieten, Key Biodiversity Areas, Wildnis | ≥ 0,7 (V, K) | 2.206 Anlagen in Betrieb und 922 in Entwicklung liegen in solchen Gebieten [1] | Stufe 1: andere Standorte vorhanden, also Pflicht | Teilpfad gestoppt |
| Neue Staudämme an frei fließenden Flüssen | ≥ 0,8 (V, K) | Wanderfische: Index −81 % von 1970 bis 2020 [2]; Ausbaupläne erhöhen die Zerschneidung in Amazonas, Kongo und Mekong um 20 bis 40 Prozentpunkte [3] | Stufe 1 und 2: Solar, Wind und Netz als Ersatz | Teilpfad gestoppt |
| Windkraft außerhalb dieser Gebiete | am Standort | Fledermäuse und Vögel sterben an Anlagen (Pfad B, Ve > 0) | Stufe 2: Abschaltung bei schwachem Wind senkte Fledermaus-Verluste im Mittel um 63 % [4] | zulässig nach Standortprüfung, mit Abschaltung |

Der Rückgang der Wanderfische hat mehrere Ursachen. Laut [2] entfällt rund die Hälfte der erfassten Bedrohungen auf Lebensraumverlust, knapp ein Drittel auf Übernutzung. Er ist kein Maß allein für Staudämme.

**Auflage C11:** keine neuen Anlagen in Schutzgebieten, Key Biodiversity Areas oder Wildnis; keine neuen Staudämme an frei fließenden Flüssen; Standortprüfung und Abschaltregeln bei Windkraft; keine Rohstoffe aus Tiefseebergbau (U hoch).

## C12 Speicher

| Teilpfad | J_Natur vorher | Grund | Kaskade | Ergebnis |
|---|---|---|---|---|
| Lithium aus Salzseen mit bedrohten Arten | 0,6 bis 0,8 (V, K, U) | Salar de Atacama: Bergbau hängt mit geringerem Bestand bei zwei von drei bedrohten Flamingo-Arten zusammen; regional kein Trend [5] | Stufe 1 und 2: andere Zellchemie, Recycling, Pumpspeicher, Wärmespeicher | Teilpfad gestoppt, solange die Wasserbilanz nicht nachweislich gesichert ist |
| Pumpspeicher im geschlossenen Kreislauf, abseits von Flüssen | am Standort | Flächenbedarf vorhanden, aber Auswahl groß: 616.000 mögliche Standorte außerhalb von Schutzgebieten mit 23.000 TWh [6]; der Hebel braucht 3 TWh | Stufe 1: Standort mit geringem Schutzbedarf wählen | zulässig nach Standortprüfung |
| Neue Pumpspeicher an frei fließenden Flüssen | ≥ 0,8 | wie Staudämme bei C11 | Stufe 1: geschlossener Kreislauf | Teilpfad gestoppt |

[5] zeigt einen statistischen Zusammenhang, keinen Beweis für die Ursache. Der Atlas [6] nennt ein theoretisches Standortpotenzial, kein baureifes.

**Auflage C12:** kein Lithium aus Salzseen mit bedrohten Arten ohne nachgewiesene Wasserbilanz; Pumpspeicher nur im geschlossenen Kreislauf und außerhalb von Schutzgebieten. Die bestehende C12-Auflage zu Lieferketten bleibt.

## B12 Biomasse

B12 ist nur als Wert in den YAML-Dateien geführt (−2,5 Gt), ohne Vollkonzept in Band 4. Rohstoff, Herkunft und Mengen fehlen. Das Tor lässt sich deshalb für den Hebel nicht entscheiden. Nach Teilpfaden:

| Teilpfad | J_Natur vorher | Grund | Ergebnis |
|---|---|---|---|
| Abfälle, feines Restholz innerhalb lokaler Grenzwerte | niedrig | senkt Emissionen kurzfristig, ohne den Zustand der Wälder zu verschlechtern [7] | zulässig |
| Grobes Totholz, Baumstümpfe | > 0,5 (K) | schadet Wäldern und hilft dem Klima wenig [7] | gestoppt |
| Umwandlung von naturnahen, Primär- und alten Wäldern in Plantagen | ≥ 0,9 (V, K) | schadet Wäldern und hilft dem Klima wenig [7] | gestoppt; bei Primär- und alten Wäldern absolutes Veto (Stufe 5) |

**Offen für B12:** Im Vollkonzept für Band 4 muss stehen, welcher Teil der −2,5 Gt aus zulässigen Quellen stammt. Bis dahin ist nicht belegt, dass die Menge ohne Natur-Veto erreichbar ist. Als vorläufige Auflage gilt die Tabelle, zusätzlich zur bestehenden B12-Auflage (keine Nahrungsflächen, FPIC).

## D19 Algen-Bioraffinerie

Mikroalgen in geschlossenen Reaktoren an Industriestandorten. Kein Eingriff in einen Lebensraum, keine Tiere (L ≈ 0). Das gilt für den beschriebenen Umfang von 5.000 ha auf Industrieflächen und geschlossene Anlagen mit Schutz vor Austritt. Offene Becken oder Anlagen auf naturnahen Flächen wären neu zu prüfen.

## K03 Kelp

| Teilpfad | J_Natur vorher | Grund | Ergebnis |
|---|---|---|---|
| Wiederaufbau zerstörter Kelp-Wälder | – | Wiederherstellung löst das Tor nicht aus | nicht berührt |
| Entnahme von Seeigeln | höchstens 0,3 | Pfad B: L = 0,3 angesetzt wie bei Insekten (Vorsorge, keine Einstufung für Seeigel gefunden), selbst bei T = Ve = 1 nicht über 0,3. Pfad A: in kahl gefressenen Gebieten überhöhter Bestand, Ziel ist der historische Stand | bestanden |
| Große Kelp- und Algenkulturen | etwa 0,6 (U) | Krankheiten, veränderte Genetik und Wasserchemie; kleine Kulturen gelten als risikoarm, für große fehlt Wissen [8] | Stufe 1: klein beginnen, heimische Bestände, Monitoring; große Kulturen bis dahin gestoppt |

Seeigel zu entfernen wirkt, muss aber mit den Ursachen der Überzahl verbunden werden [9]. Das stützt die Rückkehr der Fressfeinde als Teil des Hebels.

**Auflage K03:** Seeigel nur bis zum historischen Bestand entnehmen und Fressfeinde mit fördern; Kulturen nur mit heimischem Material, stufenweise und mit Monitoring.

## Nebenbefund: zwei CO₂-Werte passen nicht zu ihren eigenen Annahmen

Beim Lesen aufgefallen, gehört nicht zum Natur-Tor. **Am selben Tag korrigiert** (D19 −0,0003 Gt, K03 −0,01 Gt): `canon/decisions/DEC_2026-12-19_d19_k03_flaechenrechnung.md`. Die Tabelle zeigt den Stand davor:

| Hebel | Angaben in Band 4 | Daraus gerechnet | Geführter Wert (bis 2026-12-19) |
|---|---|---|---|
| D19 | 5.000 ha · 30 t/ha/Jahr · 1,8 t CO₂/t | 0,27 **Mt**/Jahr = 0,00027 Gt | 0,3 Gt (rund 1.100-fach) |
| K03 | 5 bis 8 Mio ha · 1 bis 2 t CO₂/ha/Jahr | 5 bis 16 Mt/Jahr = 0,005 bis 0,016 Gt | 0,20 Gt (rund 12- bis 40-fach) |

Für 0,3 Gt bräuchte D19 mit diesen Annahmen rund 5,6 Mio ha. Dann wäre auch das Ergebnis „nicht berührt“ neu zu prüfen. Auch die +50 Mio t Eiweiß von D19 passen nicht zu 0,15 Mio t Biomasse. Bei K03 nennt Band 4 zusätzlich einen Export in die Tiefsee, aber ohne Zahl. Beide alten Werte gingen mit zusammen 0,5 Gt in die Headline ein (−57,05 Gt, seither −56,56 Gt).

## Grenzen

- Ersteinschätzung durch eine KI, ein Durchgang, keine zweite unabhängige Bewertung.
- Von [1], [3], [4], [5], [7], [8] und [9] wurde das Abstract gelesen, von [2] zusätzlich Textauszüge, von [6] nur Suchauszüge, unter anderem von Seiten der Australian National University. Volltexte wurden nicht ausgewertet.
- Metallbedarf (Kupfer, seltene Erden) und Vogelschlag sind nur benannt, nicht bewertet.
- 44 Hebel sind weiter ungeprüft.

## Quellen

1. Rehbein et al. 2020, *Global Change Biology* 26, 3040–3051. https://doi.org/10.1111/gcb.15067
2. Living Planet Index for migratory freshwater fishes, 2024. https://www.wwf.de/fileadmin/fm-wwf/Publikationen-PDF/S%C3%BC%C3%9Fwasser/Living-Planet-Index-for-migratory-freshwater-fishes.pdf
3. Barbarossa & Schmitt 2022, EGU General Assembly (Konferenz-Abstract). https://doi.org/10.5194/egusphere-egu22-5817
4. Adams et al. 2021, *PLoS ONE* (36 Vergleiche aus 17 Windparks in Nordamerika). https://doi.org/10.1371/journal.pone.0256382
5. Gutiérrez et al. 2022, *Proceedings of the Royal Society B* 289, 20212388. https://doi.org/10.1098/rspb.2021.2388
6. Stocks et al. 2021, *Joule* 5, 270–284. https://doi.org/10.1016/j.joule.2020.11.015
7. Giuntoli et al. 2022, *Renewable and Sustainable Energy Reviews*. https://doi.org/10.1016/j.rser.2022.112180
8. Campbell et al. 2019, *Frontiers in Marine Science*. https://doi.org/10.3389/fmars.2019.00107
9. Miller & Shears 2022, *Restoration Ecology*. https://doi.org/10.1111/rec.13754

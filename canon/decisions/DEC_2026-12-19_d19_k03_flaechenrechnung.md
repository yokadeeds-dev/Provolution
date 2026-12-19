# DEC 2026-12-19: CO₂-Werte von D19 und K03 aus der Flächenrechnung

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge durch Yoka · **Datum:** 2026-12-19
**Auftrag:** Yoka, 2026-12-19 („nach Empfehlung“: beide Werte zurückverfolgen und eine Korrektur vorschlagen)
**Präzedenz:** `DEC_2026-10-14_d18_band4_canonical` (Wert ohne Herleitung wird durch den aus Band 4 ableitbaren ersetzt)
**Betroffen:** `co2_master.yaml` v1.9 · `impact_master.yaml` v2.14 · `overlap_matrix.yaml` · Monte-Carlo, Figuren, Tabellen · STATUS · Band 4 · neu `canon/en/CORRIGENDUM_2026-12-19.md`

## Befund

| | D19 Algen-Bioraffinerie | K03 Kelp |
|---|---|---|
| Geführt bis v1.8 | −0,3 Gt | −0,20 Gt |
| Erstes Auftreten | Commit `12ba394`, 2026-05-28 | derselbe Commit |
| Herleitung | keine. Nur „konservativ“, „+0,3 bis +0,5 Gt bei Promotion“ | keine. „STUB Mittelwert“ einer Bandbreite −0,1 bis −0,3 |
| Angaben in Band 4 | 5.000 ha · 30 t/ha/Jahr · 1,8 t CO₂/t | 5 bis 8 Mio ha · 1 bis 2 t CO₂/ha/Jahr |
| Daraus gerechnet | 0,27 Mt = **0,00027 Gt** | 5 bis 16 Mt = **0,005 bis 0,016 Gt** |

Durchsucht: dieses Repo samt Historie, Provolution-legacy und die Bilanz-Studie.

**Warum der Wert falsch ist und nicht die Fläche (D19):** Kosten (25 Mrd € bei 5 Mio €/ha) und Anlagenzahl (1.000 × 5 ha) passen zu 5.000 ha. Für 0,3 Gt wären rund 5,6 Mio ha nötig, zum selben Hektarpreis rund 28 Billionen €.

**Gegenprobe Literatur (K03):** Alle Algenwälder der Welt exportieren so viel Kohlenstoff in die Tiefe, dass geschätzt 4 bis 44 Mt C/Jahr für 100 Jahre festliegen [1]. Das sind 15 bis 161 Mt CO₂. Die alten 200 Mt allein aus 5 bis 8 Mio ha Wiederherstellung lägen über diesem Weltwert. Nicht enthalten sind dort Ablagerung auf dem Schelf und gelöster Kohlenstoff.

## Entscheidung

- `D19_algen_bioraffinerie: -0.0003`
- `K03_kelp: -0.01` (Mitte 6,5 Mio ha × 1,5 t ≈ 10 Mt; Bandbreite −0,005 bis −0,016). Der Tiefsee-Export bleibt ohne Zahl, weil keine belegte Rate je wiederhergestellter Fläche vorliegt.

| Wert | vorher | **neu** |
|---|---:|---:|
| Domain D | −8,15 | **−7,85** |
| Domain K | −1,50 | **−1,31** |
| CO₂-Potenzial (reduktion_hart) | −57,05 | **−56,56** |
| CO₂-Gesamtpotenzial | −85,55 | **−85,06** |
| Anteil an 57,7 Gt | 98,9 % | **98,0 %** |
| CO₂ netto B (Monte-Carlo) | −42,2 [−51,6 … −33,8] | **−41,9 [−51,2 … −33,5]** |
| CO₂ netto A / C / S | −30,4 / −59,9 / −14,3 | **−30,2 / −59,5 / −14,2** |
| alle Treibhausgase brutto | −68,90 | **−68,41** |
| alle Treibhausgase netto B | −51,2 | **−50,9 [−60,5 … −42,4]** |

Hebel-Anzahl (49), SEC-J, J und Natur-Tor bleiben unverändert.

## Offen, nicht mit geändert

1. **D19, übrige Mengen:** 5.000 ha ergeben 0,15 Mt Biomasse/Jahr. Dazu passen weder +50 Mio t Eiweiß noch 5 Mrd L Biodiesel noch 15 % CO₂-Recycling bei Großemittenten. Die Eiweißmenge steht auch in der Begründung von J.
2. **D19, Verbleib:** Die 1,8 t CO₂/t sind Brutto-Fixierung. Nahrung, Futter und Biodiesel geben das CO₂ wieder frei, der Energiebedarf der Reaktoren ist nicht abgezogen.
3. **S-Werte** von D19 (0,85) und K03 (0,90) wurden mit den alten Mengen vergeben.
4. **K01, K02, K04:** Fläche × Rate aus Band 4 ergibt für K01 0,035 bis 0,10 Gt (geführt 0,75) und für K02 0,02 bis 0,03 Gt (geführt 0,35). Anders als bei K03 stützt die Literatur die Größenordnung der Summe, weil der Schutz der Sedimentspeicher und höhere Raten dazukommen: 304 (141 bis 466) Mt durch Schutz plus 841 (621 bis 1.064) Mt durch Wiederherstellung, zusammen rund 1,15 Gt CO₂eq/Jahr [2], gegen geführte 1,30 Gt. Deshalb kein Wert geändert. Es fehlt eine Herleitung je Hebel mit Quelle.

## Nebenbei korrigiert

Die Zielwahrscheinlichkeiten in den Bildunterschriften zu Figur 4 stammten noch von der 55-Gt-Baseline (Szenario B 96,3 %). Die Figur selbst war richtig. Jetzt einheitlich: A 16,2 %, B 92,5 %, C 100 % für den Klima-positiv-Pfad; Net-Zero B 0,3 %, C 60,4 %.

## Quellen

Von beiden wurde das Abstract gelesen, nicht der Volltext.

1. Filbee-Dexter et al. 2024, *Nature Geoscience*. https://doi.org/10.1038/s41561-024-01449-7
2. Macreadie et al. 2021, *Nature Reviews Earth & Environment*. https://doi.org/10.1038/s43017-021-00224-1

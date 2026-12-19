# DEC 2026-12-20: Herleitung der CO₂-Werte von K01, K02 und K04

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge durch Yoka · **Datum:** 2026-12-20
**Auftrag:** Yoka, 2026-12-19 („ja“ zur Herleitung mit Quellen für Mangroven, Seegras und Salzmarschen)
**Vorgänger:** `DEC_2026-12-19_d19_k03_flaechenrechnung` (offener Punkt 4)
**Betroffen:** `co2_master.yaml` v1.10 · `impact_master.yaml` v2.16 · Monte-Carlo, Figuren, Tabellen · STATUS · Band 4 · neu `canon/en/CORRIGENDUM_2026-12-20.md`

## Befund

Alle drei Werte waren Mittelwerte einer STUB-Bandbreite ohne Rechnung. Die Aufteilung je Ökosystem steht im Anhang von Griscom et al. 2017 [1], Tabelle S1.

## Rechnung

Wert = Schutz (vermiedene Verluste) + Wiederherstellung (Fläche × Rate). Die Rate ist die Summe aus vermiedenem Abbau des alten Speichers und neuer Bindung, umgerechnet mit 44/12.

| | K01 Mangroven | K02 Seegras | K04 Salzmarschen |
|---|---:|---:|---:|
| Schutz [1] | 130 Mt | 132 Mt | 42 Mt |
| Fläche Wiederherstellung | 8,5 Mio ha (Band 4: 7 bis 10) | 10 Mio ha (Band 4) | 2 Mio ha ([1]: 0,2 bis 3,2; Band 4 nennt keine) |
| vermiedener Abbau [1] | 8,80 t C/ha/Jahr | 2,00 | 3,57 |
| neue Bindung [1] | 6,4 t C/ha/Jahr | 1,4 | 2,2 |
| Rate zusammen | 55,7 t CO₂/ha/Jahr | 12,5 | 21,2 |
| Wiederherstellung | 474 Mt | 125 Mt | 42 Mt, in [1] gerundet geführt als 36 Mt |
| **Summe** | **604 Mt** | **257 Mt** | **78 Mt** |
| Bandbreite | 360 bis 883 | 104 bis 408 | 24 bis 158 |
| bisher | 750 | 350 | 200 |
| **neu (Gt)** | **−0,60** | **−0,26** | **−0,08** |

**K04:** Fläche × Raten ergibt 42 Mt, die Quelle selbst nennt 36 Mt, vermutlich wegen gerundeter Eingangswerte. Übernommen ist der Wert der Quelle; auf zwei Stellen macht es keinen Unterschied.
**Bandbreite:** untere und obere Fläche (K02 fest 10 Mio ha) mal 95-%-Grenzen der Gesamtrate aus [1] (K01 12,0 bis 18,4 · K02 1,87 bis 4,89 · K04 3,43 bis 8,07 t C/ha/Jahr). Dazu der Schutz, verkleinert oder vergrößert im Verhältnis der Grenzen der jährlichen Verlustfläche in [1]. Alle Grenzen zugleich ausgereizt, also eher weit.

## Folgen

| Wert | vorher | **neu** |
|---|---:|---:|
| Domain K | −1,31 | **−0,95** |
| CO₂-Potenzial (reduktion_hart) | −56,56 | **−56,20** |
| CO₂-Gesamtpotenzial | −85,06 | **−84,70** |
| Anteil an 57,7 Gt | 98,0 % | **97,4 %** |
| CO₂ netto B (Monte-Carlo) | −41,9 [−51,2 … −33,5] | **−41,6 [−51,0 … −33,4]** |
| CO₂ netto A / C / S | −30,2 / −59,5 / −14,2 | **−30,0 / −59,2 / −14,0** |
| alle Treibhausgase brutto | −68,41 | **−68,05** |
| alle Treibhausgase netto B | −50,9 | **−50,7 [−60,2 … −42,2]** |

Hebel-Anzahl (49), S, E, C, J und SEC-J bleiben unverändert.

## Gegenprobe

- **Macreadie et al. 2021 [2] ist keine unabhängige Bestätigung.** Schutz 304 (141 bis 466) und Wiederherstellung 841 (621 bis 1.064) Mt sind genau die Summen aus [1]. Das stellt die Aussage in der Entscheidung vom 2026-12-19 richtig, die [2] als Stütze nannte.
- **Ward et al. 2026 [3]** nennen im Abstract rund 109 Mt C/Jahr Aufnahme durch Wiederherstellung und bis zu 63 Mt C/Jahr Emissionen durch Verlust. Das sind 400 plus 231, zusammen rund 630 Mt CO₂. Die drei Hebel liegen mit 940 Mt darüber, die Bandbreite (488 bis 1.449 Mt) schließt 630 ein. Ob Algen mitgezählt sind, sagt das Abstract nicht.

## Offen

1. **Vermiedener Abbau:** Er macht 58 % der Wiederherstellung aus und beruht auf der Annahme in [1], dass degradierte Flächen noch 50 % ihres Speichers haben. Er endet nach etwa 20 Jahren. Ohne ihn blieben zusammen rund 0,57 statt 0,94 Gt.
2. **Verlustrate Mangroven:** [1] rechnet mit 0,7 % pro Jahr. Neuere Flächendaten zeigen 152.604 km² (1996) und 147.605 km² (2019) [4], netto also rund 0,14 % pro Jahr. Der Schutz-Wert von 130 Mt kann deshalb zu hoch sein. Nettoverlust und Bruttoverlust sind nicht dasselbe, darum hier nicht umgerechnet.
3. **Zeitpunkt:** Die Werte gelten für die volle wiederhergestellte Fläche, nach Band 4 also erst nach rund 30 Jahren. Bis dahin endet der vermiedene Abbau auf den ersten Flächen bereits.
4. **Kosten:** [1] setzt für Seegras-Wiederherstellung im 2-Grad-Ziel 0 % an, weil sie zu teuer ist. Das passt zu E = 0,00 für K02.
5. **S-Werte** der drei Hebel wurden mit den alten Mengen vergeben.

## Quellen

1. Griscom et al. 2017, *PNAS*. https://doi.org/10.1073/pnas.1710465114. Gelesen: die Küstenteile des Anhangs (SI Appendix). Die Berichtigung von 2019 (https://doi.org/10.1073/pnas.1900868116) betrifft die Abbildungen S1 bis S3 und Tabelle S3, nicht diese Werte.
2. Macreadie et al. 2021, *Nature Reviews Earth & Environment*. https://doi.org/10.1038/s43017-021-00224-1. Gelesen: Abstract.
3. Ward et al. 2026, *Annual Review of Environment and Resources* 51, 163 bis 188. https://doi.org/10.1146/annurev-environ-121522-043142. Gelesen: Abstract.
4. Zhang et al. 2025, *Nature Communications* 16, 1297. https://doi.org/10.1038/s41467-025-56587-2. Gelesen: Abstract und die Stelle zu den Flächen.

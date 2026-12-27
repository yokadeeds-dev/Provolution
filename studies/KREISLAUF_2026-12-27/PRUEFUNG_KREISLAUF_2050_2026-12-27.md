# B07 Kreislaufwirtschaft: eigene Rechnung für 2050

**Datum:** 2026-12-27 · **Ergebnis:** B07 bleibt bei −3,7 Gt mit der Spanne −1,41 bis −3,7. Die eigene Rechnung ergibt 1,8 bis 3,7 Gt, in der Mitte rund 2,5 Gt. Der Kanon-Wert ist damit erreichbar, aber nur im ehrgeizigen Fall.

## Frage

Die −3,7 Gt stammen aus einer einzigen Quelle (Ellen MacArthur Foundation 2019). Lässt sich die Größenordnung für 2050 je Material aus anderen Quellen nachrechnen?

## Rechnung je Material (Gt im Jahr 2050, gegen eine Entwicklung ohne Maßnahmen)

| Material | Ausstoß 2050 ohne Maßnahmen | vorsichtig | Mitte | ehrgeizig |
|---|---:|---:|---:|---:|
| Zement und Beton | 3,8 | 0,57 | 0,84 | 1,27 |
| Stahl (nur direkt) | 2,7 | 0,54 | 0,54 | 0,54 |
| Kunststoff | 6,5 | 0,40 | 0,80 | 1,60 |
| Aluminium | 1,6 | 0,27 | 0,27 | 0,27 |
| **Summe** | | **1,78** | **2,45** | **3,68** |

### Woher die Zahlen kommen

- **Zement und Beton:** [GCCA-Fahrplan](https://gccassociation.org/concretefuture/wp-content/uploads/2021/10/GCCA_Concrete-Future_Roadmap_Embargoed.pdf): 3,8 Gt ohne Maßnahmen; sparsameres Planen und Bauen 0,84 Gt (Mitte), dazu sparsamere Betonherstellung 0,43 Gt (ehrgeizig). Die Zuordnung der Zahlen zu den Maßnahmen ist aus dem Diagrammtext erschlossen. Vorsichtig: 15 % weniger Zementbedarf wie bei der [IEA](https://iea.org/reports/material-efficiency-in-clean-energy-transitions) (für 2060). Klinkerarmer Zement ist nicht enthalten, er steht in `zu_pruefen.yaml`.
- **Stahl:** [IEA](https://www.iea.org/reports/iron-and-steel-technology-roadmap): 2,7 Gt im Jahr 2050, Bedarf rund ein Fünftel kleiner. Strom und andere indirekte Emissionen fehlen.
- **Kunststoff:** [Zheng & Suh 2019](https://doi.org/10.1038/s41558-019-0459-z): 6,5 Gt CO₂e; vollständiges Recycling spart rund 1,6 Gt. **Eigene Annahme:** ein Viertel davon (vorsichtig) und die Hälfte (Mitte).
- **Aluminium:** [Weltverband IAI](https://international-aluminium.org/wp-content/uploads/2021/10/1.5-Degree-Scenario.pdf): 1,6 Gt CO₂e ohne Maßnahmen; 17 % weniger Bedarf wie bei der IEA (für 2060).

## Gegenprobe

- **Gebäude allein:** [Zhong 2021](https://doi.org/10.1038/s41467-021-26212-z) findet für Baumaterial von Wohn- und Gewerbegebäuden 78 Gt CO₂e Einsparung von 2020 bis 2060, im Mittel rund 2 Gt im Jahr. Darin steckt auch kleinere Fläche je Person.
- **Kunststoffbedarf:** Wächst er um 2 statt 4 % im Jahr, spart das laut Zheng & Suh 56 %, rechnerisch rund 3,6 Gt. Das ist oben nicht eingerechnet.

Beides spricht dafür, dass 3,7 Gt für alle Anwendungen zusammen nicht zu hoch greifen muss.

## Warum der Wert bleibt

- Die Mitte von rund 2,5 Gt hängt an der eigenen Annahme zum Recycling. Sie ist kein besserer Beleg als die veröffentlichte Zahl.
- Weniger Bedarf an Kunststoff fehlt in der Rechnung, sie ist an dieser Stelle zu klein.
- Das Ergebnis liegt ganz in der bestehenden Spanne. Der vorsichtige Fall liegt über der Untergrenze von 1,41 Gt, die für 2030 gilt.

## Grenzen

- Die Quellen rechnen mit verschiedenen Vergleichswegen, zum Teil für 2060, zum Teil in CO₂e statt CO₂.
- Bei Kunststoff und Aluminium ist Strom enthalten. Ein Teil überschneidet sich mit den Erneuerbaren (C11).
- Alle Werte sind gegen einen Ausstoß gerechnet, der ohne Maßnahmen wächst. Die Kanon-Summe vergleicht mit den heutigen Emissionen. Gegen heute gerechnet wäre die Einsparung kleiner.
- GCCA und IAI sind Industrieverbände.

Coverage: Die Quellen kamen als automatische Zusammenfassung ihrer Seiten, nicht als Originaltext. Vor einer Veröffentlichung sind die Einzelzahlen am Original zu prüfen.

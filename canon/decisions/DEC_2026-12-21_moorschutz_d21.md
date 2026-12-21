# DEC 2026-12-21: Moorschutz und Wiedervernässung als neuer Hebel D21

**Status:** vorgeschlagen im Pull Request, gilt mit dem Merge · **Datum:** 2026-12-21
**Auftrag:** Yoka, 2026-12-21, 21:01 Uhr (Entscheidungskarte „Wie soll der Moor-Hebel D21 in den Kanon?“, gewählt: „Option b: Schutz + Vernässung“)
**Grundlage:** PS-U-Report `studies/AUTO_INTEGRATE_AUDIT_2026-12-21/PS_U_REPORT_D20_D21_2026-12-21.md` (PR 101), Vorprüfung `KANDIDATEN_D20_D21_VORPRUEFUNG.md` im selben Ordner
**Betroffen:** `co2_master.yaml` v1.15 · `impact_master.yaml` v2.23 · `overlap_matrix.yaml` v1.4 · `belege.yaml` · Auszug `griscom2017_si.txt` · Monte-Carlo, Figuren, Tabellen · STATUS · Hebel-Katalog · Band 4 · neu `canon/en/CORRIGENDUM_2026-12-21_PEATLAND_D21.md`

## Befund

1. **Moorschutz fehlte im Kanon.** Die Ur-Hebelliste vom 2025-11-11 nannte „Wiederbewaldung, Moor- und Meeren-Renaturierung“ (Punkt 7). Beim Kanon-Übergang 2026 ging das verloren (Vorprüfung §1). Seit PR 97 stand nur die Moor-Wiederherstellung (0,394 Gt) als Teil von D16.
2. **Die oft genannten „~2 Gt“ sind kein Hebelpotenzial.** Leifeld und Menichetti 2018 [2] beziffern die heutigen Emissionen entwässerter Moore auf 1,91 (0,31–3,38) Gt CO₂e/Jahr. Was ein Hebel davon kosteneffizient vermeiden kann, steht in [1].
3. **Senken-Anteil 0.** [1] rechnet bei der Moor-Wiederherstellung keine Bindung, nur vermiedene Emissionen, weil Methan aus wiedervernässten Mooren die Bindung aufwiegen kann (SI S. 76).

## Rechnung

Quelle: Griscom et al. 2017 [1], SI Tabelle S4, Spalte „<2°C Mitigation“ (kosteneffizient, < 100 USD/t CO₂e), Bezugsjahr 2030. Zitate in `canon/belege/auszuege/griscom2017_si.txt`, gegen das PDF geprüft (SHA-256 852c10f8…).

| Pfad [1] | Maximum (Tg) | 95-%-Spanne (Tg) | kosteneffizient (Tg) | Seite | Kanon |
|---|---:|---|---:|---|---|
| Avoided Peatland Impacts | 754 | 237 – 1.212 | **678** (90 %) | S. 26 | D21 neu |
| Peatland Restoration | 815 | 705 – 2.471 | **394** (48 %) | S. 27 | von D16 nach D21 |
| **D21 zusammen** | | | **1.072** | | **D21: −1,072** |

D16 behält Wiederbewaldung 3,037 und Biochar 0,331: **−3,762 → −3,368**. Netto neu im Kanon ist nur der Moorschutz (0,678).

## Doppelzählung

- **D21 gegen D20 Entwaldungsstopp:** 0. [1] schließt Moorwälder aus Avoided Forest Conversion aus und meldet keine räumliche Überlappung (SI Tab. S2, S. 12).
- **Schutz gegen Wiederherstellung:** getrennte Flächen in [1] (intakte gegen schon entwässerte Moore).
- **D21 gegen D16:** durch die Verschiebung gelöst, die 0,394 zählen nur einmal.
- **D-Deckel aus v1.14:** D15 + D16 ≤ 4,1 Gt (DEC_2026-12-21_c11_strom_deckel) bleibt eingehalten, das Netto der Gruppe sinkt von 3,762 auf 3,368.
- **D21 gegen D15:** 0 in der CO₂-Schicht. D15 ist Kohlenstoff im Ackerboden (No-Till, Zwischenfrüchte, Fruchtfolge, Band 4 D15), Moore nennt D15 nicht, und D15 zählt ohnehin nicht zusätzlich (Abzug D15/D16 bleibt 4,0). Flächenkonflikt: wiedervernässte Agrarmoore fallen für D15 weg.
- **D21 gegen D17 Hanf:** im CO₂-Wert kein Overlap. Flächenrisiko siehe Offen Nr. 4.
- **D21 gegen K (Küsten-Feuchtgebiete):** getrennte Pfade in [1].

## Folgen

| Wert | vorher | **neu** |
|---|---:|---:|
| D16 | −3,762 | **−3,368** |
| D21 Moorschutz und Wiedervernässung | – | **−1,072** |
| Domäne D | −6,83 | **−7,51** |
| CO₂-Potenzial (reduktion_hart) = Gesamtpotenzial | −29,62 | **−30,30** |
| Anteil an 57,7 Gt | 51,3 % | **52,5 %** |
| CO₂ netto B (Monte-Carlo) | −15,9 [−20,2 … −11,9] | **−16,3 [−20,7 … −12,3]** |
| CO₂ netto A / C / S | −11,8 / −22,6 / −2,49 | **−12,2 / −23,1 / −2,72** |
| alle Treibhausgase brutto | −43,47 | **−44,15** |
| alle Treibhausgase netto B | −26,4 [−31,1 … −22,2] | **−26,9 [−31,6 … −22,5]** |
| Senken-Anteil an Schicht 1 (Monte-Carlo-Sensitivität) | 4,7 Gt (15,9 %) | **4,3 Gt (14,3 %)** |
| Hebel im Kanon | 50 | **51** |
| belegte Kanon-Werte (belege.yaml) | 12 | **13** |

Gegen ein Primär-PDF geprüft sind damit 3,7 (B07) + 0,12 (D17) + 0,95 (K) + 3,368 (D16) + 2,897 (D20) + 1,072 (D21) = **12,11 Gt**, rund **40 %** von 30,30. Dazu kommt C11 (11,04), belegt gegen einen Auszug, PDF-Abgleich ausstehend.

Der Senken-Anteil sinkt, weil die 0,394 jetzt als vermiedene Emission gelten und nicht mehr als Senke in D16.

S, E, C, J und SEC-J bleiben unverändert. D21 hat keinen SEC-J-Eintrag: Der PS-U-Report findet S nicht belegt (Literatur streut die Problemgröße um den Faktor zehn), SEC-J ist damit nicht berechenbar. Vorgeschlagene Teilwerte dort: E 0,75 (knapp), C 0,50, J 0,50.

## Offen

1. **Methan und Lachgas der Wiedervernässung:** eigene Rechnung im PS-U-Report (§5): CH₄ +0,058, N₂O −0,034, netto **+0,024 Gt CO₂e/Jahr** (Fläche 18,9 Mio. ha aus [1], Faktoren aus Günther et al. 2020 [3] Tab. 2). Gehört in die Gas-Schicht (`impact_master.yaml`, z. B. `ch4_D21_wiedervernaessung`), nicht in den CO₂-Wert. Eigene DEC empfohlen, hier nicht entschieden.
2. **SEC-J für D21:** S braucht eine belegte Problemgröße; J-Auflage aus dem Report: Ausgleich für Ertragsverluste auf Moor-Grünland und Übergang zu Paludikultur (Analogie D16 mit G27-Monitoring).
3. **Bezugsjahr und Kostenschwelle:** wie DEC_2026-12-21_entwaldungsstopp_d16 (2030, < 100 USD/t). Das Maximum wäre 1,569 Gt.
4. **Fläche:** Vorschlag, nicht entschieden: D17 Hanf nicht auf wiedervernässten Mooren und nicht auf nach 2020 gerodeten Flächen. `freed_land` (+420 Mio. ha) in `impact_master.yaml` steht ohne Quelle; ein Flächenabgleich D16 + D17 + D21 ist erst mit belegter Zahl sinnvoll.
5. **Weitere Pfade aus [1]** bleiben offen: Waldbewirtschaftung 0,882, Plantagen 0,266, Feuer 0,127, Brennholz 0,110, Grünland 0,035 Gt.

## Quellen

1. Griscom, B. W. et al. (2017): Natural climate solutions. *PNAS* 114(44), 11645–11650. https://doi.org/10.1073/pnas.1710465114. Gelesen: SI Appendix, Tab. S2 und S4, Methodenteil S. 75–76 (PDF von Yoka).
2. Leifeld, J., Menichetti, L. (2018): The underappreciated potential of peatlands in global climate change mitigation strategies. *Nature Communications* 9, 1071. https://doi.org/10.1038/s41467-018-03406-6. Gelesen: Zusammenfassung (PubMed).
3. Günther, A. et al. (2020): Prompt rewetting of drained peatlands reduces climate warming despite methane emissions. *Nature Communications*. https://doi.org/10.1038/s41467-020-15499-z. Gelesen: Volltext (PMC7118086), Tab. 2.

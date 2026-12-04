# Engineering Mechanics (Seminar, Statik) – Plan

Interne Übersicht, kein Foliensatz. Inhaltliche Planung (Themen, Aufgabenzahl, Status-Log): `SEMINAR_PLAN.md`.
Prüfen/Bauen: `make check S=Engineering_Mechanics` / `make pdf S=Engineering_Mechanics`.
Regeln: `.claude/skills/vorlesung/SKILL.md`. Stand der Prüfung: 2026-12-04.

## Foliensätze

| Nr. | Ordner | Thema | Prüfung |
|---|---|---|---|
| 1 | `e_01` | Concurrent force system | ok |
| 2 | `e_02` | General force system | ok |
| 3 | `e_03` | Equilibrium & support reactions | ok |
| 4 | `e_04` | Worked examples, distributed loads | ok |
| 5 | `e_05` | Trusses I – method of joints | 2 Warnungen (Bildauflösung) |
| 6 | `e_06` | Trusses II – method of sections | 1 Warnung (Bildauflösung) |
| 7 | `e_07` | Trusses III – calculation practice | ok |
| 8 | `e_08` | Hinges in beams – introduction | ok |
| 9 | `e_09` | Hinges in beams – calculations | ok |
| 10 | `e_10` | Internal forces I | ok |
| 11 | `e_11` | Internal forces III | ok |
| 12 | `e_12` | Second moment of area | ok |
| 13 | `e_13` | Normal and bending stress | ok |

## Offene Punkte

- [ ] Bilder < 600 px als TikZ neu erzeugen: `e_05/assets/em_s05_ex2_jointC.png`, `em_s05_ex3_jointB.png`, `e_06/assets/em_s06_ex5_jointG.png`
- [ ] `e_10` Folie 8: Lösungsbild reicht oben bis an das Hochschul-Logo (Überlappung, vom Prüfskript nicht erkannt) – Bild etwas kleiner bzw. tiefer setzen
- [ ] „Internal forces II“ fehlt noch (siehe `SEMINAR_PLAN.md`, e_14)
- [ ] PDFs aller Foliensätze nach `pdf/` bauen (`make pdf S=Engineering_Mechanics`)

# Engineering Mechanics (Seminar, Statik) – Plan

Interne Übersicht, kein Foliensatz. Inhaltliche Planung (Themen, Aufgabenzahl, Status-Log): `SEMINAR_PLAN.md`.
Prüfen/Bauen: `make check S=Engineering_Mechanics` / `make pdf S=Engineering_Mechanics`.
Regeln: `.claude/skills/vorlesung/SKILL.md`. Stand der Prüfung: 2026-12-08.
Neue Skizzen (e_10–e_14): `beamfig.py` + `e_XX/assets/gen_figs.py` → `em_sXX_figs.tex` (gemeinsamer Bildstil `figstyle`).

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
| 9 | `e_09` | Introduction to internal forces and moments | ok |
| 10 | `e_10` | Internal forces II – 4 exercises with solutions (3, 2, 2, 3 regions) | ok |
| 11 | `e_11` | Internal forces III – exam practice, 5 tasks without solutions | ok |
| 12 | `e_12` | Second moment of area – Theorie + 4 Aufgaben mit Lösung | ok |
| 13 | `e_13` | Bending stress – Theorie + 4 Aufgaben mit Lösung | ok |
| 14 | `e_14` | Review – Theorie (5 Folien) + 5 Prüfungsaufgaben mit Lösung | ok |

## Fragenkatalog

`question_catalogue/` – 20 Theoriefragen (keine Rechnungen, ohne Fachwerke/Schnittgrößen), 4 davon in der Klausur; `./build.sh` → `EM_question_catalogue.pdf` und `EM_question_catalogue_solutions.pdf`. Regeln: Skill `vorlesung`, Abschnitt „Fragenkatalog“.

## Offene Punkte

- [ ] Bilder < 600 px als TikZ neu erzeugen: `e_05/assets/em_s05_ex2_jointC.png`, `em_s05_ex3_jointB.png`, `e_06/assets/em_s06_ex5_jointG.png`
- [ ] `e_09` Folie 8: Lösungsbild reicht oben bis an das Hochschul-Logo (Überlappung, vom Prüfskript nicht erkannt) – Bild etwas kleiner bzw. tiefer setzen
- [x] 2026-12-08: alter Foliensatz „Hinges – calculations“ (e_09) gestrichen, danach neu nummeriert: e_10→e_09, e_11→e_10, e_12→e_11, e_13→e_12 (Ordner, Seminar- und Aufgabennummern, QR-Links, Pages-Workflow)
- [ ] Alte Skizzen (e_01–e_09) auf den gemeinsamen Bildstil `figstyle` (Schrift 12 pt, feste Fläche) umstellen
- [ ] PDFs aller Foliensätze nach `pdf/` bauen (`make pdf S=Engineering_Mechanics`)

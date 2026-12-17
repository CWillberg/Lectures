# Faserverbundwerkstoffe – Plan

Interne Übersicht, kein Foliensatz. Prüfen/Bauen: `make check S=Faserverbundwerkstoffe` / `make pdf S=Faserverbundwerkstoffe`.
Regeln: `.claude/skills/vorlesung/SKILL.md`. Stand der Analyse: 2026-12-16 (eigenes Skript; `make check` lief nicht:
kein `node`, nur Python 3.8 → Überlauf nicht gemessen).

`Faserverbundwerkstoffe/index.md` ist eine ältere Fast-Kopie von `composites_v01_einfuehrung` (Altlast, nicht anfassen).

## Vorlesungen und Seminare

Benennung (seit 2026-12-16): `composites_vNN_<thema>` = Vorlesung, `composites_sNN_<thema>` = Seminar zur Vorlesung NN.
`a`/`b` = zwei Seminare zur selben Vorlesung (zusammenführen, s. offene Punkte).

| Nr. | Vorlesung | Folien | Seminar | Folien | Bemerkung |
|---|---|---|---|---|---|
| 01 | `composites_v01_einfuehrung` | 36 | – | | |
| 02 | `composites_v02_fasern` | 117 | `composites_s02_fasern` | 12 | Vorlesung sehr lang |
| 03 | `composites_v03_matrix` | 64 | – | | |
| 04 | `composites_v04_halbzeuge` | 73 | – | | |
| 05 | `composites_v05_fertigung` | 63 | – | | |
| 06 | `composites_v06_ud_elastizitaet` | 32 | `composites_s06a_ud_elastizitaet`, `composites_s06b_ud_elastizitaet` | 24, 26 | zusammenführen |
| 07 | `composites_v07_ud_festigkeit` | 87 | `composites_s07a_ud_festigkeit`, `composites_s07b_ud_festigkeit` | 27, 31 | zusammenführen |
| 08 | `composites_v08_mikromechanik` | 73 | – | | 4 Rechenbeispiele in der Vorlesung |
| 09 | `composites_v09_laminattheorie` | 52 | `composites_s09a_laminattheorie`, `composites_s09b_laminattheorie` | 25, 24 | zusammenführen |
| 10 | `composites_v10_auslegung` | 46 | – | | |
| 11 | `composites_v11_schaeden` | 25 | – | | |
| 12 | `composites_v12_fuegen_1` | 93 | – | | |
| 13 | `composites_v13_fuegen_2` | 30 | `composites_s13_fuegen` | 11 | Seminar deckt 12 + 13 ab |

Alte → neue Ordner: 01–09 → v01–v09, 11 → v10, 12 → v11, 13 → v12, 14 → v13; 02_seminar → s02,
06_seminar → s06a, s02 → s06b, 07_Seminar → s07a, s01 → s07b, 10 → s09a, 15_seminar → s09b, 14_seminar → s13.

## Status-Log

- 2026-12-16: Ordner umbenannt (Vorlesung `v`, Seminar `s`, s. Tabelle), Kopfzeilen „Faserverbundwerkstoffe – Vorlesung/Seminar NN: …“,
  QR-Codes und Pages-Workflow angepasst. **Alte URLs/gedruckte QR-Codes führen ins Leere.**
- 2026-12-16 (vor der Umbenennung, alte Namen): Fehler behoben – Bildpfade (`composites_01` FKV_struktur, `composites_02` phWert_einfluss,
  ORCID in `composites_02_seminar` und `composites_03`); QR-Ziele (`composites_02_seminar`, `composites_14_seminar`,
  `composites_15_seminar`); QR-Code ergänzt (`composites_s01`, `composites_s02`); `composites_s02` in den
  Pages-Workflow; Kopfzeile `composites_12`; Bild `modellierung thermisch_zyk.png` → `modellierung_thermisch_zyk.png`.
  Zwei Bild-Platzhalter auskommentiert (`<!-- TODO Bild fehlt … -->`, s. offene Punkte).

## Offene Punkte

- [ ] Fehlende Bilder: `composites_v05_fertigung` (Leitwerk oder Wurzel einer WEA, dicke Laminate), `composites_v06_ud_elastizitaet` (Abb. 7.1, 3D-Spannungszustand – als TikZ zeichnen)
- [ ] Inhalt trennen: Rechenbeispiele aus Vorlesungen (v. a. `composites_v08_mikromechanik`) ins Seminar, Theorie-Folien in Seminaren auf Formelübersicht kürzen
- [ ] Doppelte Seminare zusammenführen: s06a + s06b, s07a + s07b, s09a + s09b (danach ohne `a`/`b`)
- [ ] Schriftverkleinerung entfernen (`font-size` ca. 260×, v. a. v12: 62×, v05/v08: je 20×) – Folien teilen statt verkleinern
- [ ] Lange Folien teilen (25 Folien mit > 22 Zeilen, v. a. s06a, s06b, s09b, s13); danach Überlauf mit `make check` messen
- [ ] Quellen ergänzen: 4 Fremdbilder in v02, je 1 in v04 und v10
- [ ] Sehr lange Vorlesungen kürzen/teilen: v02 (117), v12 (93), v07 (87)
- [ ] Reihenfolge prüfen: Mikromechanik (v08) schließt an das Elastizitätsgesetz (v06) an, steht aber hinter der Festigkeit (v07)
- [ ] Ordner `pdf/` anlegen und PDFs bauen (sobald `node`/Marp verfügbar)
- [ ] Rechtschreibung je Foliensatz (z. B. v05: „Temperaturprofuk“)

## Trennung Vorlesung/Seminar

Regel: Skill `vorlesung`, Abschnitt „Vorlesung und Seminar trennen“.

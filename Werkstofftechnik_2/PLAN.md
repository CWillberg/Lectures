# Werkstofftechnik II (2. Semester) – Plan

Interne Übersicht, kein Foliensatz. Prüfen/Bauen: `make check` / `make pdf` (Default-Reihe).
Regeln: `.claude/skills/vorlesung/SKILL.md` (v. a. „Vorlesung und Seminar trennen“). Stand der Prüfung: 2026-12-04.

## Benennung (seit 2026-12-16)

`wst2_mb_vNN_<thema>` = Vorlesung (fortlaufend), `wst2_mb_sNN_<thema>` = Seminar zur Vorlesung NN,
`wst2_mb_pNN_<thema>` = Praxis-Seminar ohne eigene Vorlesung (Labor, Projekt, Vortrag).
`a`/`b` = zwei Seminare zur selben Vorlesung (zusammenführen). Die Woche steht nur hier im Plan.

## Vorlesungen und Seminare

| Nr. | Woche | Vorlesung | Seminar | Überlauf-Folien (Stand 2026-12-04) | Alter Ordner |
|---|---|---|---|---|---|
| 00 | 0 | `wst2_mb_v00_kurs` | – | – | w0_Kurs |
| 01 | 1 | `wst2_mb_v01_bindungen` | `wst2_mb_s01_bindungen` | V: 34, 51 | w1_bindungen(_seminar) |
| 02 | 2 | `wst2_mb_v02_festigkeit_plastizitaet` | `wst2_mb_s02_festigkeit_plastizitaet` | V: 11 Folien | w2_…(_seminar) |
| 03 | 3 | `wst2_mb_v03_spannungen_dehnungen` | `wst2_mb_s03_spannungen_dehnungen` | V: 19 | w3_Spannungen_Dehnungen(_Seminar) |
| 04 | 3 | `wst2_mb_v04_thermisch_elektrisch` | `wst2_mb_s04a_thermisch_elektrisch`, `wst2_mb_s04b_thermisch_elektrisch` (*Kopie*) | V: 6 · S: 4, 6, 10 | w3_thermisch_elektrisch(_seminar), w11_Seminar_thermisch_elektrisch |
| 05 | ? | `wst2_mb_v05_thermische_eigenschaften` | – | | thermische_eigenschaften |
| 06 | ? | `wst2_mb_v06_elektrische_eigenschaften` | – | V: 32, 35, 37, 42 | elektrische_eigenschaften |
| 07 | 4 | `wst2_mb_v07_ekd` | `wst2_mb_s07_ekd` (*Platzhalter*) | 4 Folien | w4_EKD, EKD_seminar |
| 08 | 4 | `wst2_mb_v08_ekd_2` | – | 11 Folien | w4_EKD_II |
| 09 | 5 | `wst2_mb_v09_doe` | `wst2_mb_s09_doe` | V: 6, 22 | w5_DOE(_Seminar) |
| 10 | 7 | `wst2_mb_v10_ermuedung_rissbildung` | `wst2_mb_s10_ermuedung_rissbildung` | V: 9 Folien · S: 7 Folien | w7_Ermuedung…, w8_Seminar_Ermuedung… |
| 11 | 9 | `wst2_mb_v11_faserverbund` | – | V: 9 Folien | w9_Faserverbundwerkstoffe |
| 12 | 12 | `wst2_mb_v12_fkv` (*Kopie*) | – | | w12_FKV |
| 13 | ? | `wst2_mb_v13_zfp` | – | V: 4, 5, 56 | ZfP |
| 14 | ? | `wst2_mb_v14_wiederholung` | – | V: 3, 5, 17 | wiederholung |
| 15 | ? | `wst2_mb_v15_erste_vorlesung` (Entwurf) | – | | erste_vorlesung |
| 16 | ? | `wst2_mb_v16_kursinhalte` (Entwurf) | – | | 08 |
| 17 | ? | `wst2_mb_v17_mechanische_kenngroessen` (Entwurf) | – | | mechanische_kenngroessen |
| 18 | ? | `wst2_mb_v18_dehnungsmasse` (Entwurf) | – | | `wst2_mb_` |

## Praxis-Seminare

| Nr. | Woche | Ordner | Überlauf | Alter Ordner |
|---|---|---|---|---|
| P01 | 6 | `wst2_mb_p01_normen` | S: 12 | w6_Seminar_Normen |
| P02 | 6 | `wst2_mb_p02_cad` (*Kopie*) | | w6_Seminar_CAD |
| P03 | 7 | `wst2_mb_p03_3d_druck` (*Kopie*) | | w7_Seminar_3D_Druck |
| P04 | 8 | `wst2_mb_p04_zugversuch` (*Kopie*) | | w8_Seminar_Zugversuch |
| P05 | 10 | `wst2_mb_p05_mikroskopie_ergebnisse` (*Kopie*) | | w10_Seminar_Mikroskopie_Ergebnisse |
| P06 | 12 | `wst2_mb_p06_vortrag` (*Kopie*) | | w12_Seminar_Vortrag |

*Kopie* = Datei identisch mit 5 anderen (Platzhalter mit Inhalt „Festigkeit und Plastizität“/Versetzungen) – Inhalt fehlt noch.
*Entwurf* = wenige Folien, Notizen/alte Kursübersicht; Zuordnung oder Streichung offen.

## Status-Log

- 2026-12-16: Ordner umbenannt (Schema oben), Kopfzeilen „Werkstofftechnik II – Vorlesung/Seminar/Praxis-Seminar NN: …“,
  QR-Codes (14, inkl. Korrektur `v13_zfp` und `s09_doe`), Pages-Workflow und `pdf/*.pdf` mitgezogen.
  PDFs nur umbenannt, nicht neu gebaut (kein `node`) – QR im PDF zeigt noch auf die alte URL.
  **Alte URLs/gedruckte QR-Codes führen ins Leere.**

## Offene Punkte

- [ ] PDFs neu bauen (`make pdf`), sobald `node`/Marp verfügbar
- [ ] Reihenfolge festlegen: Wochen für v05, v06, v13–v18; v05/v06 gegen v04 abgrenzen (gleiches Thema)
- [ ] Entwürfe v15–v18 und v14 sichten: füllen, in andere Sätze übernehmen oder streichen
- [ ] Platzhalter-Kopien mit Inhalt füllen (v12, s04b, p02–p06); `s07_ekd` ist nur ein Hinweis auf Aufgaben
- [ ] Inhalt trennen: Seminare s01, s02, s09 haben ca. die Hälfte Theorie („Gleichung & Bedeutung“) – auf Formelübersicht kürzen
- [ ] `s04a` + `s04b` zusammenführen
- [ ] v11 (173 Folien) mit der Reihe `Faserverbundwerkstoffe` abgleichen/kürzen
- [ ] Überlauf in allen markierten Folien beheben (`make check`)
- [ ] QR-Code fehlt in 18 Foliensätzen
- [ ] 17 Foliensätze nicht im GitHub-Pages-Workflow
- [ ] Bilder < 600 px (41 Stellen, davon 27 in `v13_zfp`) ersetzen oder als TikZ neu zeichnen
- [ ] Rechtschreibung je Foliensatz

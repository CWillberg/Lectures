# Werkstoff- und Fertigungstechnik (MTI) – Plan

Interne Übersicht, kein Foliensatz. Prüfen/Bauen: `make check S=MTI` / `make pdf S=MTI`.
Regeln: `.claude/skills/vorlesung/SKILL.md`. Stand der Prüfung: 2026-12-04 (0 Fehler).
Werkstoff-Teile weitgehend identisch mit `Werkstofftechnik_1/` – Korrekturen dort mitziehen.

## Foliensätze

| Nr. | Ordner | Thema | Warnungen (Stand) |
|---|---|---|---|
| 1 | `mti_ft_01` | Einführung | – |
| 2 | `mti_ft_02` | Struktur der Werkstoffe | – |
| 3 | `mti_ft_03` | Fertigungstechnik | 2 × Bildauflösung |
| 4 | `mti_ft_04` | Reale Strukturen und Eigenschaften | 3 × Bildauflösung |
| 5 | `mti_ft_05` | Umformen | – |
| 6 | `mti_ft_06` | Legierungsbildung | 11 × Bildauflösung |
| 7 | `mti_ft_07` | Stahl- und Gusseisensorten | – |
| 8 | `mti_ft_08` | Trennen | 6 Video-Folien mit Zusatzinhalt |
| 9 | `mti_ft_09` | Fügen | 10 Video-Folien mit Zusatzinhalt |
| 10 | `mti_ft_10` | Ermüdung und Verschleiß | – |
| 11 | `mti_ft_11` | Werkstoffprüfung | 1 × Bildauflösung |
| 12 | `mti_ft_12` | Korrosion & Beschichtung | 2 × Bildauflösung, 1 Video-Folie |
| 13 | `mti_ft_13` | Nichteisenwerkstoffe | 7 × Bildauflösung |
| 14 | `mti_ft_14` | Wiederholung | – |
| 15 | `mti_ft_15` | Wiederholung (*Doppel zu 14?*) | – |
| 16 | `mti_ft_16` | Beschichten | 9 × Bildauflösung |
| 17 | `mti_ft_17` | Seminar Schadensfall Aloha 243 | – |
| 18 | `mti_ft_18` | Nachhaltigkeit (neu 2026-12-11, gleicher Inhalt wie `Werkstofftechnik_1/wst_mb_13`) | – |

ZfP ist in MTI keine eigene Vorlesung (Teil von `mti_ft_11`) – dort war keine Änderung nötig.

## Offene Punkte

- [ ] Video-Folien in `mti_ft_08`, `mti_ft_09`, `mti_ft_12` trennen: Text auf eigene Folie, Video als Einzelfolie
- [ ] Bilder < 600 px ersetzen oder als TikZ neu zeichnen
- [ ] `mti_ft_14` und `mti_ft_15` vergleichen (gleicher Titel „Wiederholung“)
- [ ] `mti_ft_03` und `mti_ft_05` haben denselben `title:` („MTI - Fertigungstechnik“) – präzisieren
- [ ] Bildquellen ergänzen, Rechtschreibung je Foliensatz durchsehen
- [ ] PDFs nach `pdf/` bauen (`make pdf S=MTI`)

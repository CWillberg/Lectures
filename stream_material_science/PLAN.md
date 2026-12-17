# Materials and Production Engineering – Materials (englisch) – Plan

Interne Übersicht, kein Foliensatz. Prüfen/Bauen: `make check S=stream_material_science` / `make pdf S=stream_material_science`.
Regeln: `.claude/skills/vorlesung/SKILL.md`. Stand der Prüfung: 2026-12-04 (0 Fehler).
Englische Fassung von `Werkstofftechnik_1/` – Korrekturen dort mitziehen. Folientexte englisch.

## Foliensätze

| Nr. | Ordner | Thema | Warnungen (Stand) |
|---|---|---|---|
| 1 | `stream_wst_01` | Materials (introduction) | – |
| 2 | `stream_wst_02` | Structures of materials | – |
| 3 | `stream_wst_03` | Real structures and properties | 3 × Bildauflösung |
| 4 | `stream_wst_04` | Alloy formation | 8 × Bildauflösung |
| 5 | `stream_wst_05` | Phase diagrams | 5 × Bildauflösung |
| 6 | `stream_wst_06` | Iron-carbon system | 1 × Bildauflösung |
| 7 | `stream_wst_07` | Heat treatment | – |
| 8 | `stream_wst_08` | Fatigue and wear | – |
| 9 | `stream_wst_09` | Materials testing | English version of MTI `mti_ft_11` (since 2026-12-11); figures from `assets/gen_figs.py` |
| 10 | `stream_wst_10` | Corrosion | 2 × Bildauflösung (`whitespace.png`) |
| 11 | `stream_wst_11` | Non-iron materials | – |
| 12 | `stream_wst_12` | Sustainability (new 2026-12-11; replaces the separate NDT lecture) | – |

2026-12-11: separate lecture "Non-destructive testing" (old `stream_wst_12`) removed – content is part of `stream_wst_09`
(eddy current slide moved there).

## Offene Punkte

- [ ] Bilder < 600 px ersetzen oder als TikZ neu zeichnen
- [ ] Teile von `stream_wst_08` nutzen deutschsprachige Grafiken (tec-science, Haigh-Diagramm) – englische Version suchen
- [ ] Videos `sym.avi`/`asym.avi` als MP4 umwandeln
- [ ] Bildquellen ergänzen, Rechtschreibung (englisch) je Foliensatz durchsehen
- [ ] PDFs nach `pdf/` bauen (`make pdf S=stream_material_science`)

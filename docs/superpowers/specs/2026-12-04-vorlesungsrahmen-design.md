# Vorlesungsrahmen – Design (kurz)

**Ziel:** Einheitliches Gerüst für alle Vorlesungsreihen (Marp-Folien): Ordnerstruktur
nach Muster `Engineering_Mechanics`, Build per `make`, automatische Prüfungen, und
eine Claude-Skill ("App für Claude"), die die Folienregeln kennt.
Pilot: **Werkstofftechnik 2** (2. Semester, bisher `wst2_mb_*` im Root).

## Entscheidungen (mit Nutzer abgestimmt)
- Ansatz A: zentrales `Makefile` + Prüfskript (statt manueller Prüfungen).
- Pilot `Werkstofftechnik_2/`; Unterordnernamen bleiben (`wst2_mb_...`), nur der Pfad davor ändert sich.
- Häberle-Hinweise: nicht anfassen. Altlasten im Root: kümmert sich der Nutzer.

## Struktur
```
<Reihe>/PLAN.md            Themen/Status
<Reihe>/pdf/<deck>.pdf     alle PDFs, in git (.gitignore-Ausnahme)
<Reihe>/<deck>/index.md
<Reihe>/<deck>/assets/     *.tex (TikZ, standalone) + erzeugte *.png
```

## Werkzeuge (`tools/lecture/`)
- `make figs|pdf|check|all S=<Reihe>` (Default `S=Werkstofftechnik_2`).
- `figs.py`: `assets/*.tex` → PDF (latexmk) → PNG 300 dpi (PyMuPDF). Namen per `% png: a, b` im .tex.
- `check.py`: Bildpfade, Bildauflösung, QR-URL passt zum Ordner + im Pages-Workflow, Video-Folien nur mit Video, Überlauf (via `overflow.mjs`, headless Chrome misst Elemente außerhalb der Folie).
- Rechtschreibung: übernimmt Claude über die Skill (kein Wörterbuch lokal installiert).

## Theme
Zentrale Klassen in `themes/h2.css`: `.columns` (2 Spalten), `.merke/.hinweis/.aufgabe/.loesung/.eq`, `.quelle` (klein, unten).
Bestehende Klassen bleiben, Decks mit eigenen `<style>`-Blöcken funktionieren weiter.

## Claude-Skill
`.claude/skills/vorlesung/SKILL.md` im Repo: Regeln (2 Spalten, Farbboxen, Quellen unten, TikZ,
Video = Einzelfolie, QR, kein Überlauf, Rechtschreibung) + Ablauf (`make check` → beheben → `make pdf`).

## Nicht-Ziele
Inhaltliche Überarbeitung aller WST2-Decks in diesem Schritt (folgt deckweise mit der Skill).

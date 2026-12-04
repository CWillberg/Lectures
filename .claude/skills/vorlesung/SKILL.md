---
name: vorlesung
description: Foliensätze (Marp) einer Vorlesungsreihe in diesem Repo erstellen, überarbeiten, prüfen und als PDF bauen – Ordnerstruktur, 2 Spalten, Farbboxen, Quellen unten, TikZ-Skizzen, Video als Einzelfolie, QR-Codes, kein Überlauf, Rechtschreibung. Nutzen, wenn eine Vorlesung/ein Seminar/ein Foliensatz angelegt, geprüft, verbessert oder gebaut werden soll.
---

# Vorlesungsrahmen

Werkzeuge: `Makefile` (Root) und `tools/lecture/`. Vorlage: `tools/lecture/vorlage/index.md`.
Muster für eine fertige Reihe: `Engineering_Mechanics/` (Seminar-Stil). Pilot: `Werkstofftechnik_2/`.

## Struktur einer Reihe

```
<Reihe>/PLAN.md                  Themen, Reihenfolge, Status, Regeln dieser Reihe
<Reihe>/pdf/<foliensatz>.pdf     alle PDFs (in git; .gitignore-Ausnahme)
<Reihe>/<foliensatz>/index.md
<Reihe>/<foliensatz>/assets/     *.tex (TikZ) + erzeugte *.png, sonstige Bilder
```

- Bilder aus dem gemeinsamen Pool: `../../assets/...`; eigene: `./assets/...`.
- Neuer Foliensatz: Vorlage kopieren, Platzhalter ersetzen, Eintrag `- <Reihe>/<foliensatz>`
  in `.github/workflows/github-pages.yml` (sonst ist der QR-Link tot), Zeile in `PLAN.md`.
- Ordner/Dateinamen ohne Leerzeichen (make).

## Befehle

| Befehl | Wirkung |
|---|---|
| `make check S=<Reihe> [D=<foliensatz>]` | Bildpfade (inkl. Groß-/Kleinschreibung), Bildauflösung, QR-Ziel, Pages-Workflow, Video-Folien, **Überlauf** (headless Chrome) |
| `make figs S=… [D=…]` | `assets/*.tex` → PNG (300 dpi); Namen über `% png: a, b` je Seite |
| `make deck S=… D=…` / `make pdf S=…` | PDF(s) nach `<Reihe>/pdf/` (Videos werden im PDF zum Link-Kasten) |
| `make check S=… D=… ` + `--online` direkt am Skript | prüft zusätzlich, ob die QR-URL erreichbar ist |

Bei Hintergrund-Aufrufen immer `< /dev/null` anhängen bzw. `marp --no-stdin` nutzen – Marp wartet sonst auf stdin.

## Ablauf beim Überarbeiten eines Foliensatzes

1. `make check S=… D=…` – Befund notieren.
2. Folien überarbeiten (Regeln unten). Skizzen als TikZ in `assets/*.tex`, dann `make figs`.
3. Rechtschreibung: Text der Folien selbst lesen (deutsch, Fachbegriffe korrekt, Umlaute,
   Bindestriche, „…“-Anführungszeichen, Dezimalkomma). Nur echte Fehler korrigieren, Stil nicht umschreiben.
4. `make check` erneut, bis 0 Fehler. Warnungen bewerten und im Bericht nennen.
5. `make deck`, PDF-Seiten mit PyMuPDF rendern (`page.get_pixmap(dpi=50)`) und **ansehen**:
   kein Text außerhalb, nichts überlappt, Bilder scharf.
6. Dem Nutzer berichten: was geändert, was offen (z. B. niedrig aufgelöste Bilder ohne Ersatz).

## Folienregeln

- **Kein Inhalt außerhalb der Folie.** Lieber auf zwei Folien teilen als Schrift verkleinern.
  Gleichungen lieber zweizeilig als kleiner.
- **2 Spalten** als Standard für Text + Bild:
  `<div class="columns"><div>…Text…</div><div>…Bild…</div></div>`
  (`.wide-left` 60/40, `.wide-right` 40/60). Leerzeilen um Markdown in den divs lassen.
- **Farbliche Untermalung** (Klassen in `themes/h2.css`): `.kasten` (Hausfarbe), `.merke` (gelb),
  `.hinweis` (blau), `.aufgabe` (orange), `.loesung` (grün), `.eq` (Formel, violett).
  Sparsam: höchstens 1–2 Boxen pro Folie.
- **Quellen klein unten**: letzte Zeile der Folie `<div class="quelle">Quelle: …</div>`.
  Jedes fremde Bild/Zitat braucht eine Quelle. Eigene TikZ-Skizzen brauchen keine.
- **Skizzen mit TikZ** (`standalone`, Farben wie EM: `mainblue #001158`, `accent #8592bc`,
  `lightaccent #e7e9f2`). Fotos/Mikroskopie bleiben Rasterbilder. Unscharfe Diagramme/Skizzen
  (< 600 px) als TikZ neu zeichnen.
- **Video = Einzelfolie**: `<!-- _class: video -->`, Überschrift, ein `<iframe src="https://www.youtube.com/embed/ID?start=S">`,
  Quelle. Nichts sonst. Kein `youtu.be`/`watch?v=` im iframe.
- **QR-Code** auf der Titelfolie zeigt auf `https://cwillberg.github.io/Lectures/<Reihe>/<foliensatz>/`.
- **Überschriften**: `#` einzeilig; bei `bg right`-Folien keine `##`-Untertitel (überlappen).
- Seminare (wie Engineering_Mechanics): wenig Theorie, Aufgaben mit allen Zahlen und Winkeln,
  Lösungsbild = Freikörperbild passend zu den Gleichungen.
- Häberle-Hinweise nicht anfassen. Altlasten im Root-Verzeichnis nicht verschieben/löschen.

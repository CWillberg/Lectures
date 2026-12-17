---
name: vorlesung
description: Foliensätze (Marp) einer Vorlesungsreihe in diesem Repo erstellen, überarbeiten, prüfen und als PDF bauen – Ordnerstruktur, 2 Spalten, Farbboxen, Quellen unten, TikZ-Skizzen, Video als Einzelfolie, QR-Codes, kein Überlauf, Rechtschreibung. Auch für Fragenkataloge zur Klausur (Theoriefragen, PDF mit/ohne Lösung). Nutzen, wenn eine Vorlesung/ein Seminar/ein Foliensatz oder ein Fragenkatalog angelegt, geprüft, verbessert oder gebaut werden soll.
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
| `make check S=<Reihe> [D=<foliensatz>]` | Bildpfade (inkl. Groß-/Kleinschreibung), Bildauflösung, QR-Ziel, Pages-Workflow, Video-Folien, **Überlauf** und **Überlappung** (Text/Bild/Formel/Kasten/`![bg]` untereinander und mit dem h2-Logo; headless Chrome, `overlap.mjs`) |
| `make figs S=… [D=…]` | `assets/*.tex` → PNG (300 dpi); Namen über `% png: a, b` oder `%% PNG: name` vor jedem Bild; warnt bei falscher Bildfläche |
| `make deck S=… D=…` / `make pdf S=…` | PDF(s) nach `<Reihe>/pdf/` (Videos werden im PDF zum Link-Kasten) |
| `make check S=… D=… ` + `--online` direkt am Skript | prüft zusätzlich, ob die QR-URL erreichbar ist |
| `python3 tools/lecture/aufloesung.py [<Reihe> …] --md Bildaufloesung.md` | **Bildschärfe**: angezeigte Breite auf der Folie / echte Bildbreite (erkennt auch hochskalierte Dateien), Typ Diagramm/Foto, Liste nach Datei (läuft auch mit Python 3.8, ohne `node`) |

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

- **Kein Inhalt außerhalb der Folie, nichts überlappt** (auch nicht Titel/QR-Code auf der Titelfolie oder das h2-Logo).
  Lieber auf zwei Folien teilen als Schrift verkleinern. Titelfolie mit QR-Code: `<style scoped>h2 { max-width: 780px; }</style>`.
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
- **Einheitliche Schrift und Schriftgröße in allen eigenen Bildern** (TikZ und matplotlib):
  - TikZ: `\documentclass[tikz,12pt,border=0pt,multi=tikzpicture]{standalone}` + `\input{figstyle}`
    (`tools/lecture/figstyle.tex`: Latin Modern Sans 12 pt, Farben, Kraft-/Maß-/Lager-Makros).
    In Knoten **keine** `\small`, `\large`, `font=…`-Größen.
  - matplotlib: `import figstyle` (`tools/lecture/figstyle.py`), `figstyle.figure("col")`, `figstyle.save(...)`;
    keine `fontsize=`-Angaben.
  - **Feste Bildfläche**, damit die Schrift auf der Folie gleich groß erscheint: jedes Bild endet mit
    `\figcanvas{half}` (12 × 13,5 cm, für `![bg right fit]`), `{col}` (12 × 8 cm, Bild in einer
    `.columns`-Spalte), `{full}` (24 × 13,5 cm) oder `{strip}` (24 × 6,75 cm). Zeichnen im Maßstab
    der Fläche (z. B. Balken ≈ 9 cm), nicht kleiner zeichnen und hochskalieren lassen.
  - Bilder mit Standardfläche einbinden: `half` nur als `bg right fit` (nicht `bg right:40%`),
    `col` nur in Spalten. `make figs` warnt, wenn ein Bild größer als seine Fläche ist.
- **Video = Einzelfolie**: `<!-- _class: video -->`, Überschrift, ein `<iframe src="https://www.youtube.com/embed/ID?start=S">`,
  Quelle. Nichts sonst. Kein `youtu.be`/`watch?v=` im iframe.
- **ORCID immer am Namen:** Überall, wo „Christian Willberg“ auf einer Folie steht (Titel-, Kontakt-,
  Fragen-Folie), direkt dahinter `[![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)`
  (Pfad relativ zum Foliensatz; Größe regelt `themes/h2.css`). Nur `author:`/`title:` im Kopf bleiben ohne.
- **QR-Code** auf der Titelfolie zeigt auf `https://cwillberg.github.io/Lectures/<Reihe>/<foliensatz>/`.
- **Überschriften**: `#` einzeilig; bei `bg right`-Folien keine `##`-Untertitel (überlappen).
- Seminare (wie Engineering_Mechanics): wenig Theorie, Aufgaben mit allen Zahlen und Winkeln,
  Lösungsbild = Freikörperbild passend zu den Gleichungen.
- Häberle-Hinweise nicht anfassen. Altlasten im Root-Verzeichnis nicht verschieben/löschen.

## Bildschärfe (seit 2026-12-16)

- **Kein verpixeltes Bild auf der Folie.** Maß: Faktor = angezeigte Breite (1280-px-Folie) / echte Bildbreite,
  geprüft mit `tools/lecture/aufloesung.py`. Ziel ≤ 1 (scharf); 1–1,5 leicht unscharf (bei Gelegenheit ersetzen);
  > 1,5 verpixelt, > 2,5 stark verpixelt → **ersetzen**. Auf dem Full-HD-Beamer wirkt alles 1,5-mal stärker.
- **Diagramme, Plots, Skizzen selbst neu erstellen:** Plots mit Daten/Kurven als TikZ/pgfplots oder matplotlib
  (`figstyle`), Prinzipskizzen als TikZ – nie ein unscharfes Bildschirmfoto eines Diagramms übernehmen.
  Quelle der Daten/Idee bleibt als `<div class="quelle">nach: …</div>` stehen.
- **Fotos/Mikroskopie** bleiben Rasterbilder: höher aufgelöste Quelle suchen oder kleiner anzeigen
  (`bg right:30%`, `w:`), nie künstlich hochskalieren (hochskalierte Dateien erkennt das Skript als unscharf).
- Ein Bild, das in mehreren Reihen liegt (`assets/Figures/…`), einmal neu erstellen und an allen Stellen
  ersetzen – Arbeitsliste „Nach Datei“ in `Bildaufloesung.md`.

## Vorlesung und Seminar trennen (seit 2026-12-16)

- **Ordner:** `<präfix>_vNN_<thema>` = Vorlesung, `<präfix>_sNN_<thema>` = Seminar zur Vorlesung `NN`
  (gleiche Nummer, zweistellig; `<thema>` kurz, klein, ASCII, `_` statt Leerzeichen, z. B. `ud_elastizitaet`).
  Muster: `Faserverbundwerkstoffe/` (`composites_v06_ud_elastizitaet` ↔ `composites_s06a_ud_elastizitaet`).
- **Praxis-Seminare ohne eigene Vorlesung** (Labor, CAD, 3D-Druck, Vortrag …): `<präfix>_pNN_<thema>`,
  Kopfzeile `'<Reihe> – Praxis-Seminar PNN: <Thema>'`. Muster: `Werkstofftechnik_2/` (`wst2_mb_p01_normen`).
- Vorlesungen fortlaufend nummerieren (`v00` = Kursübersicht erlaubt); die Woche steht nur in `PLAN.md`.
- **Kopfzeile:** `header: '<Reihe> – Vorlesung NN: <Thema>'` bzw. `'<Reihe> – Seminar NN: <Thema>'`.
- **Vorlesung:** Theorie, Herleitungen, Anschauungsbeispiele. **Keine Übungsaufgaben mit Lösung** –
  Rechenbeispiele gehören ins Seminar.
- **Seminar:** nur Aufgaben mit Lösungen (`.aufgabe`/`.loesung`); Theorie höchstens 1–2 Folien
  Formelübersicht (`.eq`/`.merke`) mit Verweis auf die Vorlesung.
- **Höchstens ein Seminar pro Vorlesung.** Übergangsweise `sNNa`/`sNNb`, bis zusammengeführt.
- **Umbenennen** immer mit `git mv`; danach QR-URL im Foliensatz, Eintrag im Pages-Workflow,
  `PLAN.md` (Tabelle + Zuordnung alt → neu) und ggf. `pdf/<alt>.pdf` mitziehen. Alte URLs und gedruckte
  QR-Codes werden ungültig – im Status-Log vermerken.

## Fragenkatalog (Theoriefragen zur Klausur)

Muster: `Engineering_Mechanics/question_catalogue/` (Stand 2026-12-16).

- **Zwei PDFs aus einer Quelle:** `catalogue.tex` (LaTeX, kein Marp) → `<Kürzel>_question_catalogue.pdf`
  (nur Fragen) und `<Kürzel>_question_catalogue_solutions.pdf` (mit Lösungen); Umschalter
  `\withsolutions`, Bau mit `./build.sh` (zweimal `lualatex`, `TEXINPUTS=../../tools/lecture//:`).
- **Umfang:** ca. 20 Fragen; **4** davon kommen in der Klausur – Deckblatt nennt das.
  Ein Kasten pro Frage mit **2–3 Teilaufgaben** a)–c), alle Fragen etwa gleich schwer.
- **Nur Theorie, keine Rechnungen:** Definitionen, Erklären/Begründen, Skizzieren, Einordnen
  (z. B. statisch bestimmt/unbestimmt/beweglich anhand eines Bildes). Keine Zahlenaufgaben.
- **Was in der Klausur gerechnet wird, gehört nicht in den Katalog** (Engineering Mechanics:
  Fachwerke und Schnittgrößen). Alle übrigen Themen der Reihe abdecken, gegliedert nach Themen
  in Reihenfolge der Foliensätze.
- Sprache, Begriffe und Notation wie in den Foliensätzen der Reihe (EM: Englisch, $A_x$, $G_x$,
  $I_y$, $W_y$, CCW positiv, $z$ nach unten).
- Lösungen knapp, aber vollständig (das, was als volle Punktzahl zählt).
- Skizzen als TikZ mit `figstyle` (eigene `fig_*.tex` im Ordner, per `\input`); Bilder in den
  Fragen, wenn die Aufgabe eines braucht (Lagerungen, Gelenkträger), sonst nur in der Lösung.
- Prüfen: Seiten mit Ghostscript rendern (`gs -sDEVICE=png16m -r70`, PyMuPDF ist nicht
  installiert) und ansehen; keine Overfull-Boxen.
- **Nicht committen** ohne Rückfrage (PDFs sind ohnehin per `*.pdf` ignoriert; das Repo ist öffentlich).


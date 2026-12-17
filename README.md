## Vorlesung für Werkstofftechnik
Prof. Dr.-Ing. Christian Willberg\
Professur für Werkstofftechnik\
Hochschule Magdeburg-Stendal\
University of applied sciences\
Breitscheidstraße 2 - Haus 10, Raum 2.13\
D-39114 Magdeburg, Germany\
www.h2.de

## Vorlesungsrahmen (make)

Jede Reihe: `<Reihe>/<foliensatz>/index.md` + `assets/`, alle PDFs in `<Reihe>/pdf/`.

```
make check S=Werkstofftechnik_2            # Pfade, Auflösung, QR, Videos, Überlauf
make figs  S=Werkstofftechnik_2            # TikZ (assets/*.tex) -> PNG
make pdf   S=Werkstofftechnik_2            # alle PDFs nach Werkstofftechnik_2/pdf/
make deck  S=Werkstofftechnik_2 D=wst2_mb_v01_bindungen
```

Regeln und Ablauf für Claude: `.claude/skills/vorlesung/SKILL.md`, Vorlage: `tools/lecture/vorlage/index.md`.

Einzelner Foliensatz von Hand: Um einen Foliensatz in pdf umzuwandeln, nutze folgenden Befehl in WSL.

```
marp composites_06/index.md \
--pdf \
--theme-set themes/h2.css \
--allow-local-files \
--html \
-o composites_06.pdf
```
- videos mittels embed einbauen
- youtu.be → youtube.com/embed für alle problematischen URLs
- &t=X Parameter umgewandelt zu &start=X (das richtige Format für embed-URLs)

[PeriLab - Peridynamics Research](https://github.com/PeriHub/PeriLab.jl)






#!/usr/bin/env python3
"""TikZ-Figuren einer Vorlesungsreihe bauen: <Reihe>/<deck>/assets/*.tex -> PNG.

Jede .tex-Datei mit \\documentclass{standalone} wird mit latexmk übersetzt.
Jede Seite des PDFs wird als PNG (300 dpi) gespeichert.

Benennung der PNGs:
  - Zeile '% png: name_a, name_b' im .tex -> Seite 1 = name_a.png, Seite 2 = name_b.png
  - oder vor jedem Bild eine Zeile '%% PNG: name' (in dieser Reihenfolge)
  - sonst: <stem>.png (eine Seite) bzw. <stem>_1.png, <stem>_2.png, ...

Gemeinsamer Stil: im .tex `\\input{figstyle}` (tools/lecture/figstyle.tex, über TEXINPUTS gefunden).
Bildfläche: Seiten, die keiner Standardfläche (\\figcanvas half/full/strip) entsprechen, ergeben eine Warnung.

Aufruf: figs.py <Reihe> [<deck>]   (nur neu bauen, wenn .tex neuer als die PNGs)
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import pymupdf

DPI = 300
HERE = Path(__file__).resolve().parent
CANVAS_CM = {"half": (12, 13.5), "col": (12, 8), "full": (24, 13.5), "strip": (24, 6.75)}


def canvas_check(tex: Path, doc) -> None:
    """Warnen, wenn ein Bild mit figstyle keine Standardfläche hat (Schrift wäre auf der Folie anders groß)."""
    if "figstyle" not in tex.read_text(encoding="utf-8", errors="ignore"):
        return
    for i, page in enumerate(doc, 1):
        w, h = page.rect.width / 72 * 2.54, page.rect.height / 72 * 2.54
        if not any(abs(w - cw) < 0.05 and abs(h - ch) < 0.05 for cw, ch in CANVAS_CM.values()):
            print(f"  WARNUNG  {tex.name} Seite {i}: {w:.1f} x {h:.1f} cm - Inhalt größer als die Fläche "
                  f"oder \\figcanvas fehlt")


def png_names(tex: Path, pages: int) -> list[str]:
    src = tex.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"^%\s*png:\s*(.+)$", src, re.M)
    per_pic = re.findall(r"^%%\s*PNG:\s*(\S+)", src, re.M)   # EM-Schreibweise: je Bild eine Zeile
    if m or per_pic:
        names = ([n.strip().removesuffix(".png") for n in m.group(1).split(",") if n.strip()] if m
                 else [n.removesuffix(".png") for n in per_pic])
        if len(names) != pages:
            print(f"  WARNUNG {tex.name}: {pages} Seiten, aber {len(names)} Namen in '% png:'")
        names += [f"{tex.stem}_{i}" for i in range(len(names) + 1, pages + 1)]
        return names[:pages]
    if pages == 1:
        return [tex.stem]
    return [f"{tex.stem}_{i}" for i in range(1, pages + 1)]


def build(tex: Path) -> bool:
    src = tex.read_text(encoding="utf-8", errors="ignore")
    if "\\documentclass" not in src:
        return True  # Include-Datei, kein eigenes Dokument
    named = re.search(r"^%\s*png:|^%%\s*PNG:", src, re.M)
    if not named and src.count("\\begin{tikzpicture}") > 1:
        print(f"  übersprungen {tex.name}: mehrere Bilder, aber keine Namen ('% png:' bzw. '%% PNG:')")
        return True
    pdf = tex.with_suffix(".pdf")
    if pdf.exists() and pdf.stat().st_mtime >= tex.stat().st_mtime:
        with pymupdf.open(pdf) as doc:
            outs = [tex.parent / f"{n}.png" for n in png_names(tex, doc.page_count)]
        if all(o.exists() and o.stat().st_mtime >= pdf.stat().st_mtime for o in outs):
            print(f"  aktuell  {tex.name}")
            return True
    print(f"  baue     {tex.name}")
    r = subprocess.run(
        ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error", tex.name],
        cwd=tex.parent, capture_output=True, text=True,
        env={**os.environ, "TEXINPUTS": f"{HERE}//:" + os.environ.get("TEXINPUTS", "")},
    )
    if r.returncode != 0:
        err = [l for l in r.stdout.splitlines() if l.startswith("!")][:5]
        print(f"  FEHLER   {tex.name}: " + (" | ".join(err) or "siehe .log"))
        return False
    subprocess.run(["latexmk", "-c", tex.name], cwd=tex.parent, capture_output=True)
    with pymupdf.open(pdf) as doc:
        canvas_check(tex, doc)
        for page, name in zip(doc, png_names(tex, doc.page_count)):
            page.get_pixmap(dpi=DPI, alpha=False).save(tex.parent / f"{name}.png")
            print(f"           -> {name}.png")
    return True


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    series = Path(sys.argv[1])
    decks = [series / sys.argv[2]] if len(sys.argv) > 2 and sys.argv[2] else sorted(
        p.parent for p in series.glob("*/index.md"))
    ok = True
    for deck in decks:
        texs = sorted((deck / "assets").glob("*.tex"))
        if not texs:
            continue
        print(f"{deck.name}:")
        for tex in texs:
            ok &= build(tex)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

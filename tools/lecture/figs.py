#!/usr/bin/env python3
"""TikZ-Figuren einer Vorlesungsreihe bauen: <Reihe>/<deck>/assets/*.tex -> PNG.

Jede .tex-Datei mit \\documentclass{standalone} wird mit latexmk übersetzt.
Jede Seite des PDFs wird als PNG (300 dpi) gespeichert.

Benennung der PNGs:
  - Zeile '% png: name_a, name_b' im .tex -> Seite 1 = name_a.png, Seite 2 = name_b.png
  - sonst: <stem>.png (eine Seite) bzw. <stem>_1.png, <stem>_2.png, ...

Aufruf: figs.py <Reihe> [<deck>]   (nur neu bauen, wenn .tex neuer als die PNGs)
"""
import re
import subprocess
import sys
from pathlib import Path

import pymupdf

DPI = 300


def png_names(tex: Path, pages: int) -> list[str]:
    m = re.search(r"^%\s*png:\s*(.+)$", tex.read_text(encoding="utf-8", errors="ignore"), re.M)
    if m:
        names = [n.strip().removesuffix(".png") for n in m.group(1).split(",") if n.strip()]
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
    )
    if r.returncode != 0:
        err = [l for l in r.stdout.splitlines() if l.startswith("!")][:5]
        print(f"  FEHLER   {tex.name}: " + (" | ".join(err) or "siehe .log"))
        return False
    subprocess.run(["latexmk", "-c", tex.name], cwd=tex.parent, capture_output=True)
    with pymupdf.open(pdf) as doc:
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

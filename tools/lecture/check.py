#!/usr/bin/env python3
"""Prüft die Foliensätze einer Vorlesungsreihe.

  FEHLER   Bildpfad fehlt / falsche Groß-Kleinschreibung (GitHub Pages ist case-sensitiv)
  FEHLER   QR-Code zeigt nicht auf diesen Foliensatz
  WARNUNG  Foliensatz fehlt im GitHub-Pages-Workflow (QR-Link wäre tot)
  WARNUNG  kein QR-Code im Foliensatz
  WARNUNG  Rasterbild mit geringer Auflösung (< MIN_PX an der längeren Seite)
  WARNUNG  Video-Folie enthält weiteren Inhalt / youtube-Link nicht als embed
  FEHLER   Inhalt ragt über den Folienrand (headless Chrome, siehe overflow.mjs)
  FEHLER   Text/Bild/Formel/Kasten überdeckt sich gegenseitig oder das h2-Logo (overlap.mjs)

Aufruf: check.py <Reihe> [<deck>] [--no-overflow] [--online]
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
TOOLS = Path(__file__).resolve().parent
BASE_URL = "https://cwillberg.github.io/Lectures"
WORKFLOW = ROOT / ".github/workflows/github-pages.yml"
MIN_PX = 600
RASTER = {".png", ".jpg", ".jpeg", ".gif", ".webp"}

IMG_RE = [
    # Markdown-Bild; Pfad darf balancierte Klammern enthalten, z. B. "(SHM)"
    re.compile(r"!\[[^\]]*\]\(\s*<?((?:[^()\s>]|\([^()\s]*\))+)"),
    re.compile(r"""\bsrc\s*=\s*["']([^"']+)["']"""),
    re.compile(r"""url\(\s*["']?([^)"']+)["']?\s*\)"""),
]
QR_RE = re.compile(r"quickchart\.io/qr\?text=([^&)\"'\s]+)")


class Report:
    def __init__(self):
        self.lines, self.errors, self.warnings = [], 0, 0

    def err(self, msg):
        self.errors += 1
        self.lines.append(f"  FEHLER   {msg}")

    def warn(self, msg):
        self.warnings += 1
        self.lines.append(f"  WARNUNG  {msg}")


def split_slides(decks: list[Path]) -> dict[Path, list[tuple[int, str]]]:
    """(Foliennummer, Markdown der Folie) je Foliensatz – Einteilung exakt wie Marp."""
    files = [str(d / "index.md") for d in decks]
    r = subprocess.run(["node", str(TOOLS / "slides.mjs"), *files],
                       capture_output=True, text=True, check=True)
    ranges = json.loads(r.stdout)
    out = {}
    for d, f in zip(decks, files):
        lines = (d / "index.md").read_text(encoding="utf-8", errors="replace").splitlines()
        starts = [a for a, _ in ranges[f]] + [len(lines)]
        out[d] = [(n, "\n".join(lines[starts[n - 1]:starts[n]]))
                  for n in range(1, len(starts))]
    return out


def exact_exists(p: Path) -> bool:
    """Existenz inkl. exakter Groß-/Kleinschreibung jedes Pfadteils."""
    p = p.resolve() if not p.is_absolute() else p
    if not p.exists():
        return False
    cur = Path(p.anchor)
    for part in p.parts[1:]:
        try:
            if part not in os.listdir(cur):
                return False
        except (NotADirectoryError, PermissionError):
            return False
        cur = cur / part
    return True


def check_images(deck: Path, slides, rep: Report):
    seen = set()
    for n, body in slides:
        for rx in IMG_RE:
            for ref in rx.findall(body):
                if re.match(r"^(https?:|data:|#|mailto:)", ref) or "{" in ref:
                    continue
                ref = urllib.parse.unquote(ref.split("#")[0].split("?")[0])
                if not ref or (ref, n) in seen:
                    continue
                seen.add((ref, n))
                p = (deck / ref)
                if not p.exists():
                    rep.err(f"Folie {n}: Bild fehlt: {ref}")
                    continue
                if not exact_exists(p):
                    rep.err(f"Folie {n}: Groß-/Kleinschreibung falsch: {ref}")
                if p.suffix.lower() in RASTER:
                    try:
                        with Image.open(p) as im:
                            w, h = im.size
                        if max(w, h) < MIN_PX:
                            rep.warn(f"Folie {n}: geringe Auflösung {w}x{h}px: {ref}")
                    except Exception as e:  # noqa: BLE001
                        rep.warn(f"Folie {n}: Bild nicht lesbar ({e.__class__.__name__}): {ref}")


def check_qr(series: str, deck: Path, text: str, workflow: str, online: bool, rep: Report):
    expected = f"{BASE_URL}/{series}/{deck.name}/"
    in_wf = re.search(rf"^\s*-\s*{re.escape(series)}/{re.escape(deck.name)}\s*$", workflow, re.M)
    qrs = QR_RE.findall(text)
    if not qrs:
        rep.warn(f"kein QR-Code (erwartet: {expected})")
    for url in sorted(set(qrs)):
        if url.rstrip("/") != expected.rstrip("/"):
            rep.err(f"QR-Code zeigt auf {url} – erwartet {expected}")
    if not in_wf:
        rep.warn(f"nicht im GitHub-Pages-Workflow: '- {series}/{deck.name}' fehlt")
    if online and qrs:
        try:
            req = urllib.request.Request(expected, method="HEAD")
            with urllib.request.urlopen(req, timeout=10) as r:
                if r.status >= 400:
                    rep.err(f"QR-Ziel nicht erreichbar ({r.status}): {expected}")
        except Exception as e:  # noqa: BLE001
            rep.err(f"QR-Ziel nicht erreichbar ({e}): {expected}")


def check_videos(slides, rep: Report):
    for n, body in slides:
        if not re.search(r"<(iframe|video)\b", body, re.I):
            continue
        for u in re.findall(r"""src=["']([^"']+)""", body):
            if re.search(r"youtu\.be/|youtube\.com/watch", u):
                rep.warn(f"Folie {n}: YouTube-Link nicht als /embed/: {u}")
        rest = re.sub(r"<!--.*?-->", "", body, flags=re.S)
        rest = re.sub(r"<style.*?</style>", "", rest, flags=re.S | re.I)
        rest = re.sub(r"<(iframe|video)\b.*?(</\1>|/>)", "", rest, flags=re.S | re.I)
        extra = [l for l in rest.splitlines()
                 if l.strip() and l.strip() != "---"
                 and not l.lstrip().startswith("#")
                 and not re.fullmatch(r"\s*</?(div|center|p|span|br)[^>]*>\s*", l)
                 and not re.search(r'class=["\']quelle|^\s*Quelle', l)]
        if len(re.findall(r"<(iframe|video)\b", body, re.I)) > 1:
            rep.warn(f"Folie {n}: mehr als ein Video auf der Folie")
        if extra:
            rep.warn(f"Folie {n}: Video-Folie mit weiterem Inhalt: {extra[0].strip()[:60]}")


def overflow(decks: list[Path], reports: dict):
    htmls = []
    for d in decks:
        out = d / ".check_overflow.html"
        r = subprocess.run(
            ["marp", "--no-stdin", str(d / "index.md"), "--html", "--allow-local-files", "--template", "bare",
             "--theme-set", str(ROOT / "themes"), "-o", str(out)],
            capture_output=True, text=True)
        if r.returncode != 0:
            reports[d].err(f"marp fehlgeschlagen: {r.stderr.strip()[:200]}")
        else:
            htmls.append((d, out))
    if not htmls:
        return
    try:
        r = subprocess.run(["node", str(TOOLS / "overflow.mjs"), *[str(h) for _, h in htmls]],
                           capture_output=True, text=True, timeout=120 + 90 * len(htmls))
        if r.returncode != 0:
            print(f"Überlaufprüfung fehlgeschlagen: {r.stderr.strip()[:300]}")
            return
        data = json.loads(r.stdout)
        for d, h in htmls:
            for line in r.stderr.splitlines():
                if line.strip().startswith(f"Hinweis {h}:"):
                    reports[d].warn(line.split(":", 1)[1].strip())
            for hit in data.get(str(h), []):
                if hit["what"].startswith("Überschrift"):
                    reports[d].err(f"Folie {hit['slide']}: {hit['what']} ({hit['dy']}px)")
                    continue
                side = "unten" if hit["dy"] >= hit["dx"] else "rechts"
                reports[d].err(f"Folie {hit['slide']}: ragt {max(hit['dx'], hit['dy'])}px "
                               f"{side} heraus: {hit['what']}")
        r = subprocess.run(["node", str(TOOLS / "overlap.mjs"), *[str(h) for _, h in htmls]],
                           capture_output=True, text=True, timeout=120 + 90 * len(htmls))
        if r.returncode != 0:
            print(f"Überlappungsprüfung fehlgeschlagen: {r.stderr.strip()[:300]}")
            return
        data = json.loads(r.stdout)
        for d, h in htmls:
            for hit in data.get(str(h), []):
                reports[d].err(f"Folie {hit['slide']}: Überlappung {hit['w']}x{hit['h']}px: "
                               f"[{hit['a']}] / [{hit['b']}]")
    finally:
        for _, h in htmls:
            h.unlink(missing_ok=True)


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}
    if not args:
        print(__doc__)
        return 2
    os.chdir(ROOT)
    series = args[0].rstrip("/")
    decks = ([Path(series) / args[1]] if len(args) > 1 and args[1]
             else sorted(p.parent for p in Path(series).glob("*/index.md")))
    workflow = WORKFLOW.read_text(encoding="utf-8") if WORKFLOW.exists() else ""
    reports = {d: Report() for d in decks}
    all_slides = split_slides(decks)
    for d in decks:
        text = (d / "index.md").read_text(encoding="utf-8", errors="replace")
        slides = all_slides[d]
        check_images(d, slides, reports[d])
        check_qr(series, d, text, workflow, "--online" in flags, reports[d])
        check_videos(slides, reports[d])
    if "--no-overflow" not in flags:
        overflow(decks, reports)

    total_e = total_w = 0
    for d, rep in reports.items():
        total_e += rep.errors
        total_w += rep.warnings
        status = "ok" if not rep.lines else f"{rep.errors} Fehler, {rep.warnings} Warnungen"
        print(f"{d.name}: {status}")
        print("\n".join(rep.lines)) if rep.lines else None
    print(f"\n{len(decks)} Foliensätze, {total_e} Fehler, {total_w} Warnungen")
    return 1 if total_e else 0


if __name__ == "__main__":
    sys.exit(main())

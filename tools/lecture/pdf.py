#!/usr/bin/env python3
"""PDF eines Foliensatzes bauen: <deck>/index.md -> <out.pdf>.

Eingebettete Videos (<iframe>/<video>) laufen im PDF nicht und lassen den
Chrome-Export hängen. Sie werden für das PDF durch einen anklickbaren
Link-Kasten ersetzt; die HTML-Version (GitHub Pages) behält das Video.

Aufruf: pdf.py <deck-ordner> <out.pdf>
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VIDEO_RE = re.compile(r"<(iframe|video)\b[^>]*?\bsrc=[\"']([^\"']+)[\"'][^>]*>(.*?</\1>)?", re.S | re.I)


def watch_url(src: str) -> str:
    m = re.search(r"youtube(?:-nocookie)?\.com/embed/([\w-]+)(?:\?(?:.*&)?start=(\d+))?", src)
    if m:
        return f"https://www.youtube.com/watch?v={m.group(1)}" + (f"&t={m.group(2)}s" if m.group(2) else "")
    return src


def replace(m: re.Match) -> str:
    url = watch_url(m.group(2))
    return (f'<div class="kasten" style="font-size:1.1em;">'
            f'&#9654; <strong>Video</strong> (in der Online-Version eingebettet):<br>'
            f'<a href="{url}">{url}</a></div>')


def main() -> int:
    deck, out = Path(sys.argv[1]), Path(sys.argv[2])
    src = (deck / "index.md").read_text(encoding="utf-8")
    tmp = deck / ".pdf_index.md"  # gleiche Tiefe -> relative Pfade bleiben gültig
    tmp.write_text(VIDEO_RE.sub(replace, src), encoding="utf-8")
    out.parent.mkdir(parents=True, exist_ok=True)
    try:
        r = subprocess.run(["marp", "--no-stdin", str(tmp), "--pdf", "--theme-set", str(ROOT / "themes"),
                            "--allow-local-files", "--html", "-o", str(out)], timeout=600)
        return r.returncode
    finally:
        tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(main())

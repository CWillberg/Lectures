"""Baut alle Bilder dieses Ordners (TikZ de/en + matplotlib). Aufruf: python3 build.py [name ...]"""
import os, subprocess, sys
from pathlib import Path
import pymupdf
here = Path(__file__).resolve().parent
env = {**os.environ, "TEXINPUTS": f"{here.parents[2] / 'tools' / 'lecture'}//:"}
TEX = ["korrosionselement", "tropfen", "daniell", "ueberzug", "kks"]
PY = ["passivierung", "pourbaix"]
sel = sys.argv[1:] or TEX + PY
for name in [t for t in TEX if t in sel]:
    for L, pre in (("de", ""), ("en", "\\def\\EN{}")):
        job = f"{name}_{L}"
        r = subprocess.run(["lualatex", "-interaction=nonstopmode", f"-jobname={job}", pre + f"\\input{{{name}}}"],
                           cwd=here, env=env, capture_output=True, text=True)
        if r.returncode:
            print(r.stdout[-2500:]); sys.exit(1)
        with pymupdf.open(here / f"{job}.pdf") as d:
            p = d[0]; print(job, round(p.rect.width / 72 * 2.54, 1), "x", round(p.rect.height / 72 * 2.54, 1), "cm")
            p.get_pixmap(dpi=300, alpha=False).save(here / f"{job}.png")
        for ext in (".aux", ".log", ".pdf"):
            (here / f"{job}{ext}").unlink(missing_ok=True)
for name in [p for p in PY if p in sel]:
    subprocess.run([sys.executable, str(here / f"{name}.py")], cwd=here, check=True)

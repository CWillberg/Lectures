"""Baut alle Bilder dieses Ordners (TikZ de/en + matplotlib)."""
import os, subprocess, sys
from pathlib import Path
import pymupdf
here = Path(__file__).resolve().parent
env = {**os.environ, "TEXINPUTS": f"{here.parents[2] / 'tools' / 'lecture'}//:"}
for L, pre in (("de", ""), ("en", "\\def\\EN{}")):
    job = f"lebenszyklus_{L}"
    subprocess.run(["lualatex", "-interaction=nonstopmode", f"-jobname={job}", pre + "\\input{lebenszyklus}"],
                   cwd=here, env=env, capture_output=True, check=True)
    with pymupdf.open(here / f"{job}.pdf") as d:
        p = d[0]; print(job, round(p.rect.width / 72 * 2.54, 1), "x", round(p.rect.height / 72 * 2.54, 1), "cm")
        p.get_pixmap(dpi=300, alpha=False).save(here / f"{job}.png")
    for ext in (".aux", ".log", ".pdf"):
        (here / f"{job}{ext}").unlink(missing_ok=True)
subprocess.run([sys.executable, str(here / "co2.py")], cwd=here, check=True)

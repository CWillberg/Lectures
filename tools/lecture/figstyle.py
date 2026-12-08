"""Gemeinsamer Abbildungsstil für matplotlib – Gegenstück zu figstyle.tex.

    import sys; sys.path.insert(0, "<repo>/tools/lecture"); import figstyle
    fig, ax = figstyle.figure("half")     # 12 x 13.5 cm (bg right) | "col" 12 x 8 (Spalte) | "full" 24 x 13.5 | "strip" 24 x 6.75
    ...
    figstyle.save(fig, "name.png")        # 300 dpi, feste Bildfläche (kein bbox_inches="tight")

Schrift: Latin Modern Sans 12 pt, Formeln Computer Modern – wie in den TikZ-Bildern.
Keine fontsize-Angaben in einzelnen Texten setzen (Ausnahme: nichts) – dann ist die Schrift überall gleich.
"""
import glob
import os
import subprocess

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

CM = 1 / 2.54
CANVAS = {"half": (12, 13.5), "col": (12, 8), "full": (24, 13.5), "strip": (24, 6.75)}
COLORS = {"mainblue": "#001158", "accent": "#8592bc", "lightaccent": "#e7e9f2", "highlight": "#e67e22"}
SIZE = 12


def _register_font():
    try:
        root = subprocess.run(["kpsewhich", "lmsans10-regular.otf"], capture_output=True, text=True).stdout.strip()
    except FileNotFoundError:
        root = ""
    files = glob.glob(os.path.join(os.path.dirname(root), "lmsans*.otf")) if root else []
    for f in files:
        font_manager.fontManager.addfont(f)
    return "Latin Modern Sans" if files else "DejaVu Sans"


plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": [_register_font(), "DejaVu Sans"],
    "mathtext.fontset": "cm",
    "font.size": SIZE, "axes.titlesize": SIZE, "axes.labelsize": SIZE,
    "xtick.labelsize": SIZE, "ytick.labelsize": SIZE, "legend.fontsize": SIZE,
    "axes.edgecolor": COLORS["mainblue"], "axes.labelcolor": COLORS["mainblue"],
    "xtick.color": COLORS["mainblue"], "ytick.color": COLORS["mainblue"], "text.color": COLORS["mainblue"],
    "axes.prop_cycle": matplotlib.cycler(color=[COLORS["mainblue"], COLORS["highlight"], COLORS["accent"]]),
    "lines.linewidth": 2.2, "grid.alpha": 0.3,
})


def figure(canvas="half", **kw):
    w, h = CANVAS[canvas]
    return plt.subplots(figsize=(w * CM, h * CM), layout="constrained", **kw)


def save(fig, path, dpi=300):
    fig.savefig(path, dpi=dpi)  # feste Bildfläche: nicht "tight" beschneiden
    plt.close(fig)

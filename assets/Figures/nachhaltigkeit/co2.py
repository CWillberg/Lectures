"""CO2-Fußabdruck (cradle-to-gate) von Werkstoffen, Richtwerte als Bandbreite. Aufruf über build.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools" / "lecture"))
import figstyle
import matplotlib.ticker as mt

# (de, en, min, max, Gruppe) in kg CO2-Äq. je kg Werkstoff
DATA = [
    ("Beton", "concrete", 0.1, 0.15, "n"),
    ("Bauholz", "timber", 0.3, 0.5, "n"),
    ("Stahl, Schrottroute", "steel, scrap route", 0.4, 0.7, "r"),
    ("Aluminium, recycelt", "aluminium, recycled", 0.5, 1.0, "r"),
    ("PE / PP", "PE / PP", 1.5, 2.0, "p"),
    ("Stahl, Hochofenroute", "steel, blast furnace", 1.8, 2.3, "p"),
    ("Kupfer, primär", "copper, primary", 3.0, 5.0, "p"),
    ("Aluminium, primär", "aluminium, primary", 8.0, 16.0, "p"),
    ("CFK", "CFRP", 20.0, 30.0, "p"),
    ("Titan", "titanium", 30.0, 40.0, "p"),
]
COL = {"n": figstyle.COLORS["accent"], "r": "#27ae60", "p": figstyle.COLORS["mainblue"]}
for L in ("de", "en"):
    fig, ax = figstyle.figure("half")
    for k, (de, en, lo, hi, g) in enumerate(DATA):
        ax.barh(k, hi - lo, left=lo, height=0.6, color=COL[g])
        ax.text(hi * 1.15, k, f"{lo:g} … {hi:g}", va="center")
    ax.set_yticks(range(len(DATA)))
    ax.set_yticklabels([d[0] if L == "de" else d[1] for d in DATA])
    ax.set_xscale("log"); ax.set_xlim(0.05, 600)
    ax.xaxis.set_major_formatter(mt.FuncFormatter(lambda v, _: f"{v:g}"))
    ax.set_xlabel("kg CO$_2$-Äq. / kg" if L == "de" else "kg CO$_2$-eq. / kg")
    ax.grid(True, axis="x", which="major", alpha=0.3)
    ax.set_title("Herstellung bis Werkstor (Richtwerte)" if L == "de" else "cradle to gate (typical values)")
    figstyle.save(fig, f"co2_werkstoffe_{L}.png")

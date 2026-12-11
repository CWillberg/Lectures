"""Stromdichte-Potential-Kurve eines passivierbaren Metalls (schematisch), de/en."""
import sys, numpy as np
sys.path.insert(0, "../../../tools/lecture"); import figstyle
C = figstyle.COLORS
E = np.linspace(-0.6, 1.6, 600)
from scipy.interpolate import PchipInterpolator
P = [(-0.6, -6), (-0.35, -3.6), (-0.15, -1.75), (-0.05, -1.3), (0.05, -1.75), (0.15, -4.6), (0.25, -5),
     (1.1, -5), (1.2, -4.6), (1.35, -3.2), (1.6, -1.4)]
_f = PchipInterpolator(*zip(*P))
def i(E):
    return 10 ** _f(E)
from matplotlib.ticker import FuncFormatter
for L in ("de", "en"):
    T = (lambda d, e: d) if L == "de" else (lambda d, e: e)
    fig, ax = figstyle.figure("col")
    ax.semilogy(E, i(E), color=C["mainblue"])
    for x0, x1, lab in [(-0.6, -0.1, T("aktiv", "active")), (0.15, 1.15, T("passiv", "passive")), (1.15, 1.6, T("trans-\npassiv", "trans-\npassive"))]:
        ax.axvspan(x0, x1, color=C["lightaccent"] if lab.startswith(("p",)) else "white", zorder=0)
        ax.text((x0 + x1) / 2, 3, lab, ha="center", va="top")
    ax.annotate(T("kritische Passivier-\nungsstromdichte $i_{krit}$", "critical passivation\ncurrent density $i_{crit}$"), (-0.05, 10 ** -1.3), (0.3, 10 ** -1.5),
                arrowprops=dict(arrowstyle="->", color=C["mainblue"]))
    ax.annotate(T("Passivfilm (wenige nm):\nPassivstromdichte $i_p$ sehr klein", "passive film (a few nm):\npassive current density $i_p$ very small"), (0.6, 1e-5), (0.25, 10 ** -3.6),
                arrowprops=dict(arrowstyle="->", color=C["mainblue"]))
    ax.set_xlabel(T("Potential $E$ [V]", "potential $E$ [V]"))
    ax.set_ylabel(T("Stromdichte $i$ [A/cm²]", "current density $i$ [A/cm²]"))
    ax.set_ylim(1e-6, 5); ax.set_xlim(-0.6, 1.6); ax.set_yticks([1e-6, 1e-4, 1e-2, 1]); ax.grid(alpha=0.3, which="major")
    if L == "de":
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:.1f}".replace(".", ",").replace("-", "−")))
    figstyle.save(fig, f"passivierung_{L}.png")
print("passivierung ok")

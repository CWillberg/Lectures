"""Vereinfachtes Pourbaix-Diagramm Fe-H2O (25 °C, Ionenaktivität 1e-6), de/en."""
import sys, numpy as np
sys.path.insert(0, "../../../tools/lecture"); import figstyle
from matplotlib.ticker import FuncFormatter
C = figstyle.COLORS
pH = np.linspace(0, 14, 300)
# Grenzlinien (V gegen SHE), a = 1e-6
fe_fe2 = -0.617                        # Fe/Fe2+
fe2_fe3 = 0.771                        # Fe2+/Fe3+
pH_fe3_ox = 1.76                       # Fe3+/Fe2O3
l_fe2_fe2o3 = lambda p: 1.083 - 0.1773 * p
l_fe2_fe3o4 = lambda p: 1.512 - 0.2364 * p
l_fe_fe3o4 = lambda p: -0.085 - 0.0591 * p
l_fe3o4_fe2o3 = lambda p: 0.221 - 0.0591 * p
pA, pB = 7.27, 9.03                    # Schnittpunkte
for L in ("de", "en"):
    T = (lambda d, e: d) if L == "de" else (lambda d, e: e)
    fig, ax = figstyle.figure("half")
    top, bot = 1.6, -1.2
    # Flächen
    pc = np.linspace(0, pB, 200)
    upper = np.where(pc < pH_fe3_ox, fe2_fe3, np.where(pc < pA, l_fe2_fe2o3(pc), l_fe2_fe3o4(pc)))
    ax.fill_between(pc, fe_fe2, upper, color=C["highlight"], alpha=0.35, lw=0)                     # Korrosion Fe2+
    ax.fill_between(np.linspace(0, pH_fe3_ox, 50), fe2_fe3, top, color=C["highlight"], alpha=0.35, lw=0)  # Fe3+
    ax.fill_between(pH, bot, np.where(pH < pB, fe_fe2, l_fe_fe3o4(pH)), color=C["accent"], alpha=0.45, lw=0)  # Immunität
    # Linien
    k = dict(color=C["mainblue"], lw=1.8)
    ax.plot([0, pB], [fe_fe2] * 2, **k)
    ax.plot([0, pH_fe3_ox], [fe2_fe3] * 2, **k)
    ax.plot([pH_fe3_ox] * 2, [fe2_fe3, top], **k)
    p1 = np.linspace(pH_fe3_ox, pA, 50); ax.plot(p1, l_fe2_fe2o3(p1), **k)
    p2 = np.linspace(pA, pB, 50); ax.plot(p2, l_fe2_fe3o4(p2), **k)
    p3 = np.linspace(pB, 14, 50); ax.plot(p3, l_fe_fe3o4(p3), **k)
    p4 = np.linspace(pA, 14, 50); ax.plot(p4, l_fe3o4_fe2o3(p4), **k)
    # Wasserstabilität
    ax.plot(pH, -0.0591 * pH, color=C["accent"], ls="--", lw=1.4)
    ax.plot(pH, 1.229 - 0.0591 * pH, color=C["accent"], ls="--", lw=1.4)
    ax.text(1.6, -0.0591 * 1.6 + 0.04, "$\\mathrm{H_2O/H_2}$", ha="center", va="bottom", rotation=-9, color=C["accent"])
    ax.text(6.0, 1.229 - 0.0591 * 6.0 + 0.04, "$\\mathrm{O_2/H_2O}$", ha="center", va="bottom", rotation=-9, color=C["accent"])
    # Beschriftung
    ax.text(3.0, 0.4, T("Korrosion\n$\\mathrm{Fe^{2+}}$", "corrosion\n$\\mathrm{Fe^{2+}}$"), ha="center", va="center")
    ax.text(0.85, 1.3, "$\\mathrm{Fe^{3+}}$", ha="center")
    ax.text(10.8, 0.2, T("Passivität\n$\\mathrm{Fe_2O_3}$", "passivity\n$\\mathrm{Fe_2O_3}$"), ha="center", va="center")
    ax.text(12.6, -0.61, "$\\mathrm{Fe_3O_4}$", ha="center", va="center")
    ax.text(5, -0.95, T("Immunität (Fe)", "immunity (Fe)"), ha="center", va="center")
    ax.annotate(T("kathodischer\nSchutz", "cathodic\nprotection"), (5.3, -0.8), (5.3, -0.3), ha="center",
                arrowprops=dict(arrowstyle="->", color=C["mainblue"], lw=1.5))
    ax.set_xlim(0, 14); ax.set_ylim(bot, top)
    ax.set_xlabel(T("pH-Wert", "pH")); ax.set_ylabel(T("Potential $E$ gegen NHE [V]", "potential $E$ vs. SHE [V]"))
    ax.set_title(T("Fe–Wasser, 25 °C (vereinfacht)", "Fe–water, 25 °C (simplified)"))
    if L == "de":
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: f"{v:.1f}".replace(".", ",").replace("-", "−")))
    figstyle.save(fig, f"pourbaix_{L}.png")
print("pourbaix ok")

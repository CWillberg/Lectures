# Woehler-Diagramme fuer Werkstofftechnik_1 (wst_mb_08), MTI (mti_ft_10), stream (stream_wst_08)
# Aufruf: python3 woehler.py  -> woehler_{bereiche,streuung,werkstoffe}_{de,en}.png
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.ticker as mt
blue, acc, orange, green, grey = "#001158", "#8592bc", "#e67e22", "#27ae60", "#888888"
plt.rcParams.update({"font.size": 14, "font.family": "sans-serif"})
T = {
 "de": dict(N="Schwingspielzahl $N$", sa=r"Spannungsamplitude $\sigma_a$ [MPa]", knee=r"Knickpunkt $(N_D,\ \sigma_D)$",
            K="K", Z="Z", D="D", Kl="Kurzzeit-\nfestigkeit", Zl="Zeit-\nfestigkeit", Dl="Dauer-\nfestigkeit",
            pts="Bruch", run="Durchläufer (kein Bruch)", P50=r"$P_\ddot{U}$ = 50 %", P10=r"$P_\ddot{U}$ = 90 %", P90=r"$P_\ddot{U}$ = 10 %",
            steel="Stahl (krz)", alu="Al-Legierung (kfz)", corr="Stahl in Korrosion", tech=r"technische Dauerfestigkeit bei $N = 10^8$",
            rm="$R_m$ (Zugversuch)"),
 "en": dict(N="Number of cycles $N$", sa=r"Stress amplitude $\sigma_a$ [MPa]", knee=r"Knee point $(N_D,\ \sigma_D)$",
            K="LCF", Z="HCF", D="FL", Kl="Low cycle\nfatigue", Zl="Finite\nlife", Dl="Fatigue\nlimit",
            pts="Fracture", run="Run-out (no fracture)", P50=r"$P_S$ = 50 %", P10=r"$P_S$ = 90 %", P90=r"$P_S$ = 10 %",
            steel="Steel (bcc)", alu="Al alloy (fcc)", corr="Steel, corrosive", tech=r"endurance strength at $N = 10^8$",
            rm="$R_m$ (tensile test)"),
}
sD, ND, k = 240.0, 2e6, 6.0
def curve(N, sD=sD, ND=ND, k=k): return np.where(N < ND, sD*(N/ND)**(-1/k), sD)

def axes(ax, t, ylim=(150, 700), yt=(150, 200, 240, 300, 400, 500, 700), xlim=(1e3, 1e9)):
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_yticks(yt); ax.set_yticklabels([str(v) for v in yt]); ax.yaxis.set_minor_formatter(mt.NullFormatter())
    ax.set_xlabel(t["N"]); ax.set_ylabel(t["sa"]); ax.grid(True, which="both", alpha=0.3)

for L, t in T.items():
    # 1) Bereiche
    fig, ax = plt.subplots(figsize=(8, 5)); axes(ax, t, ylim=(150, 800), yt=(150, 200, 240, 300, 400, 600, 800))
    N = np.logspace(3, 9, 400); ax.plot(N, curve(N), color=blue, lw=2.5); ax.plot(ND, sD, "o", color=blue)
    for x0, x1, a, b in [(1e3, 1e4, t["K"], t["Kl"]), (1e4, ND, t["Z"], t["Zl"]), (ND, 1e9, t["D"], t["Dl"])]:
        xm = np.sqrt(x0*x1); ax.text(xm, 690, a, ha="center", color=acc, fontsize=16, weight="bold")
        ax.text(xm, 560, b, ha="center", va="center", color=acc, fontsize=11)
    for x in (1e4, ND): ax.axvline(x, color=acc, ls="--", lw=1)
    ax.annotate(t["knee"], (ND, sD), (3e6, 330), color=blue, arrowprops=dict(arrowstyle="->", color=blue))
    ax.annotate(r"$N=N_D\left(\frac{\sigma_a}{\sigma_D}\right)^{-k}$", (2.2e4, 190), color=blue, fontsize=16)
    fig.tight_layout(); fig.savefig(f"woehler_bereiche_{L}.png", dpi=200); plt.close(fig)

    # 2) Streuung: Brueche, Durchlaeufer, Streuband P_Ue 10/50/90 %
    rng = np.random.default_rng(3); s = 0.22; u = 1.2816*s
    fig, ax = plt.subplots(figsize=(8, 5)); axes(ax, t, ylim=(190, 480), yt=(200, 240, 300, 400), xlim=(1e4, 1e8))
    def sc(sa, n): return 10**(np.log10(ND*(sa/sD)**(-k)) + s*rng.standard_normal(n))
    br, du = [], []
    for sa in (420, 360, 310, 275, 255, 245, 235, 225):
        sDi = sD*10**(s*rng.standard_normal(6)/k)          # Dauerfestigkeit der einzelnen Probe streut
        for x, d in zip(sc(sa, 6), sDi):
            (br if (sa > d and x < 1e7) else du).append((min(x, 1e7), sa))
    br, du = np.array(br), np.array(du)
    ax.plot(br[:, 0], br[:, 1], "o", ms=7, color=blue, alpha=0.8, label=t["pts"])
    for sa in np.unique(du[:, 1]):
        n = int((du[:, 1] == sa).sum()); ax.plot(1e7*1.28**np.arange(n), [sa]*n, ">", ms=8, color=orange)
    ax.plot([], [], ">", ms=8, color=orange, label=t["run"])
    N = np.logspace(4, 8, 300)
    ax.plot(N, curve(N), color=blue, lw=2.5, label=t["P50"])
    for dz in (-u, u): ax.plot(N, curve(N, sD=sD*10**(dz/k)), color=acc, lw=2, ls="--",
                               label=t["P10"] + " /" + t["P90"].split("=")[1] if dz < 0 else None)
    ax.legend(loc="upper right", fontsize=11, framealpha=0.95)
    fig.tight_layout(); fig.savefig(f"woehler_streuung_{L}.png", dpi=200); plt.close(fig)

    # 3) Werkstoffe
    fig, ax = plt.subplots(figsize=(8, 5)); axes(ax, t, ylim=(60, 700), yt=(60, 100, 150, 240, 400, 700), xlim=(1, 1e9))
    N = np.logspace(0, 9, 400)
    st = np.where(N < ND, sD*(N/ND)**(-1/12), sD); st = np.minimum(st, 600)
    ax.plot(N, st, color=blue, lw=2.5, label=t["steel"])
    cr = np.where(N < ND, st, sD*(N/ND)**(-1/5)); ax.plot(N[N >= ND], cr[N >= ND], color=blue, lw=2, ls=":", label=t["corr"])
    al = np.minimum(400, 150*(N/1e6)**(-1/9)); al = np.where(N > 1e6, 150*(N/1e6)**(-1/25), al)
    ax.plot(N, al, color=orange, lw=2.5, label=t["alu"])
    a8 = 150*(1e8/1e6)**(-1/25); ax.plot(1e8, a8, "o", color=orange)
    ax.annotate(t["tech"], (1e8, a8), (1e4, 75), color=orange, fontsize=11, arrowprops=dict(arrowstyle="->", color=orange))
    ax.annotate(t["rm"], (1, 600), (8, 640), color=grey, fontsize=11, va="center")
    ax.legend(loc="upper right", fontsize=11, framealpha=0.95)
    fig.tight_layout(); fig.savefig(f"woehler_werkstoffe_{L}.png", dpi=200); plt.close(fig)

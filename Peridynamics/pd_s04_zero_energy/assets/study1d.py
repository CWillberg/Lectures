"""1D-Studie: Correspondence (CCM) vs. bond-based (BB) Peridynamik.

Nodale Quadratur, Gitterabstand h, Horizont delta = m*h, Querschnitt A = 1, omega = 1.
  - Dispersion lambda(k): Steifigkeit einer Welle u = cos(k x)  -> Zero-Energy-Mode bei k h = pi
  - Konvergenz: statische Lösung mit Volumen-Randbedingung, u_ex = sin(pi x)
  - Stabilisierungsvarianten: Strafterm (Silling/"Global" in PeriLab), BB-Hybrid, bond-associated F

Aufruf: python3 study1d.py  -> Zahlen auf stdout, Bilder fig_*.png
"""
import sys
import os
import numpy as np

E = 1.0


def neighbours(x, delta, periodic=None):
    n = len(x)
    nb = []
    for i in range(n):
        d = x - x[i]
        if periodic:
            d = (d + periodic / 2) % periodic - periodic / 2
        j = np.nonzero((np.abs(d) <= delta * (1 + 1e-9)) & (np.arange(n) != i))[0]
        nb.append((j, d[j]))
    return nb


def op_bb(u, nb, V, c):
    L = np.zeros_like(u)
    for i, (j, xi) in enumerate(nb):
        L[i] = np.sum(c * (u[j] - u[i]) / np.abs(xi) * V)
    return L


def ccm_F(u, nb, V):
    """F - 1 und Formtensor K je Punkt."""
    Fm1 = np.zeros_like(u); K = np.zeros_like(u)
    for i, (j, xi) in enumerate(nb):
        K[i] = np.sum(xi * xi * V)
        Fm1[i] = np.sum((u[j] - u[i]) * xi * V) / K[i]
    return Fm1, K


def op_ccm(u, nb, V, Gz=0.0, alpha=0.0, c_bb=None):
    """Correspondence; Gz: Strafterm (Steifigkeit Gz*E/K auf z = eta - (F-1) xi), alpha: BB-Anteil."""
    Fm1, K = ccm_F(u, nb, V)
    sig = E * Fm1
    L = np.zeros_like(u)
    for i, (j, xi) in enumerate(nb):
        # T_i<xi_ij> - T_j<xi_ji> = sig_i xi/K_i + sig_j xi/K_j
        L[i] = np.sum((sig[i] / K[i] + sig[j] / K[j]) * xi * V)
        if Gz:
            z_ij = (u[j] - u[i]) - Fm1[i] * xi
            z_ji = (u[i] - u[j]) + Fm1[j] * xi
            L[i] += np.sum(Gz * E * (z_ij / K[i] - z_ji / K[j]) * V)
    if alpha:
        L = (1 - alpha) * L + alpha * op_bb(u, nb, V, c_bb)
    return L


def op_ba(u, nb, V, delta, x, periodic=None):
    """Bond-associated: F_ij aus den Nachbarn von i, die auch im Horizont von j liegen
    (Bond-Horizont H_i ∩ H_j); Kraftzustand T = sigma(F_ij) K_i^-1 xi."""
    L = np.zeros_like(u)
    idx = {i: dict(zip(j, xi)) for i, (j, xi) in enumerate(nb)}
    T = {}
    for i, (j, xi) in enumerate(nb):
        for jj, xij in zip(j, xi):
            ks = [k for k, xik in idx[i].items() if abs(xik - xij) <= delta * (1 + 1e-9)]
            xs = np.array([idx[i][k] for k in ks])
            Kb = np.sum(xs * xs * V)
            Fm1 = np.sum((u[ks] - u[i]) * xs * V) / Kb
            Ki = np.sum(xi * xi * V)
            T[(i, jj)] = E * Fm1 * xij / Ki  # Spannung je Bond, Kraftzustand wie CCM
    for i, (j, xi) in enumerate(nb):
        L[i] = sum((T[(i, jj)] - T[(jj, i)]) * V for jj in j)
    return L


def dispersion(op, m, kh):
    """lambda(k) h^2 / E für eine Welle auf einer periodischen Kette."""
    N = 64; h = 1.0 / N; x = np.arange(N) * h
    nb = neighbours(x, m * h, periodic=1.0)
    out = []
    for q in kh:
        n = int(round(q / (2 * np.pi * h) * 1.0 * h * N / h / N))  # Wellenzahl-Index
        k = 2 * np.pi * round(q / h / (2 * np.pi)) 
        u = np.cos(k * x)
        out.append(-op(u, nb, h, x, m * h)[0] * h * h / E)
    return np.array(out)


def solve_static(kind, m, N):
    """Stab [0,1], u_ex = sin(pi x), b = E pi^2 sin(pi x); Randschicht der Breite 2 delta vorgegeben
    (so haben alle Punkte, die mit inneren Punkten wechselwirken, einen vollen Horizont)."""
    h = 1.0 / N; delta = m * h
    x = np.arange(-2 * m, N + 2 * m + 1) * h
    nb = neighbours(x, delta)
    inner = np.nonzero((x > 1e-12) & (x < 1 - 1e-12))[0]
    uex = np.sin(np.pi * x); b = E * np.pi ** 2 * np.sin(np.pi * x)
    c_cont = 2 * E / delta ** 2
    c_disc = 2 * E / (h * h * m * (m + 1))           # diskrete Energieäquivalenz
    ops = {
        "BB (c kontinuierlich)": lambda u: op_bb(u, nb, h, c_cont),
        "BB (c diskret)": lambda u: op_bb(u, nb, h, c_disc),
        "CCM": lambda u: op_ccm(u, nb, h),
        "CCM + Strafterm": lambda u: op_ccm(u, nb, h, Gz=1.0),
        "CCM + 10 % BB": lambda u: op_ccm(u, nb, h, alpha=0.1, c_bb=c_disc),
        "CCM bond-associated": lambda u: op_ba(u, nb, h, delta, x),
    }
    op = ops[kind]
    # lineares System: L(u) + b = 0 auf den inneren Punkten
    u0 = np.where(np.isin(np.arange(len(x)), inner), 0.0, uex)
    r0 = op(u0)[inner]
    A = np.zeros((len(inner), len(inner)))
    for c, i in enumerate(inner):
        e = np.zeros(len(x)); e[i] = 1.0
        A[:, c] = op(e)[inner]
    ui = np.linalg.solve(A, -(r0 + b[inner]))
    u = u0.copy(); u[inner] = ui
    cond = np.linalg.cond(A)
    return x[inner], u[inner], uex[inner], cond


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, "../../../tools/lecture"))
    import figstyle

    # --- Dispersion ---------------------------------------------------------
    kh = np.linspace(0.0, np.pi, 33)
    N = 64; h = 1.0 / N; xg = np.arange(N) * h
    def lam(opname, m):
        nb = neighbours(xg, m * h + 1e-12, periodic=1.0)
        c_disc = 2 * E / (h * h * m * (m + 1))
        res = []
        for q in kh:
            k = q / h
            u = np.cos(k * xg)
            if opname == "BB":
                L = op_bb(u, nb, h, c_disc)
            elif opname == "CCM":
                L = op_ccm(u, nb, h)
            elif opname == "CCM+Straf":
                L = op_ccm(u, nb, h, Gz=1.0)
            elif opname == "BA":
                L = op_ba(u, nb, h, m * h + 1e-12, xg, periodic=1.0)
            res.append(-L[0] * h * h / E)
        return np.array(res)
    # Wellen mit k h = q passen nur für ganzzahlige Perioden exakt -> q auf Gitter N runden
    kh = 2 * np.pi * np.round(kh / (2 * np.pi) * N) / N
    D = {name: lam(*name.split("@")[:1], int(name.split("@")[1])) for name in
         ["BB@1", "BB@3", "CCM@1", "CCM@3", "CCM+Straf@3", "BA@3"]}
    print("Dispersion lambda h^2/E bei k h = pi:")
    for k_, v in D.items():
        print(f"  {k_:12s} {v[-1]:.4f}   (lokal: pi^2 = {np.pi**2:.3f})")

    fig, ax = figstyle.figure("col")
    ax.plot(kh, kh ** 2, color="0.6", ls="--", label="local: $(kh)^2$")
    ax.plot(kh, D["BB@1"], label="BB, $m=1$ (= FEM)")
    ax.plot(kh, D["CCM@1"], label="CCM, $m=1$")
    ax.plot([np.pi], [0], "o", color=figstyle.COLORS["highlight"])
    ax.annotate("zero-energy mode", (np.pi, 0), (1.6, 3.2), arrowprops=dict(arrowstyle="->"))
    ax.set_xlim(0, np.pi); ax.set_ylim(0, 6)
    ax.set_xticks([0, np.pi / 2, np.pi], ["0", r"$\pi/2$", r"$\pi$"])
    ax.set_xlabel(r"wave number $k\,\Delta x$"); ax.set_ylabel(r"stiffness $\lambda\,\Delta x^2/E$")
    ax.legend(loc="upper left", frameon=False); ax.grid(True)
    figstyle.save(fig, os.path.join(here, "fig_dispersion.png"))

    fig, ax = figstyle.figure("col")
    ax.plot(kh, 9 * kh ** 2, color="0.6", ls="--", label=r"local: $(k\delta)^2$")
    ax.plot(kh, 9 * D["CCM@3"], label="CCM (no control)")
    ax.plot(kh, 9 * D["CCM+Straf@3"], label="CCM + penalty")
    ax.plot(kh, 9 * D["BA@3"], color=figstyle.COLORS["accent"], label="bond-associated")
    ax.plot(kh, 9 * D["BB@3"], color="0.5", ls=":", label="bond-based")
    ax.plot([np.pi], [0], "o", color=figstyle.COLORS["highlight"])
    ax.set_xlim(0, np.pi); ax.set_ylim(0, 12)
    ax.set_xticks([0, np.pi / 2, np.pi], ["0", r"$\pi/2$", r"$\pi$"])
    ax.set_xlabel(r"wave number $k\,\Delta x$  ($m = \delta/\Delta x = 3$)"); ax.set_ylabel(r"stiffness $\lambda\,\delta^2/E$")
    ax.legend(loc="upper left", frameon=False); ax.grid(True)
    figstyle.save(fig, os.path.join(here, "fig_stabilization.png"))

    # --- Konvergenz ----------------------------------------------------------
    kinds = ["BB (c kontinuierlich)", "BB (c diskret)", "CCM", "CCM + Strafterm", "CCM + 10 % BB", "CCM bond-associated"]
    Ns = [10, 20, 40, 80, 160]
    print("\nKonvergenz, m = 3, Fehler max|u - u_ex| / max|u_ex|, Konditionszahl:")
    err = {k: [] for k in kinds}
    for k in kinds:
        for N in Ns:
            xs, u, ue, cond = solve_static(k, 3, N)
            err[k].append(np.max(np.abs(u - ue)))
            print(f"  {k:22s} N={N:4d} delta={3/N:.4f} err={err[k][-1]:.2e} cond={cond:.1e}")
    fig, ax = figstyle.figure("col")
    d = 3.0 / np.array(Ns)
    lab = {"BB (c kontinuierlich)": r"BB, $c$ from integral", "BB (c diskret)": r"BB, $c$ discrete",
           "CCM": "CCM (no control)", "CCM + Strafterm": "CCM + penalty"}
    sty = {"BB (c kontinuierlich)": dict(color="0.5", ls=":"), "BB (c diskret)": dict(color=figstyle.COLORS["mainblue"]),
           "CCM": dict(color=figstyle.COLORS["highlight"]), "CCM + Strafterm": dict(color=figstyle.COLORS["accent"], ls="--")}
    for k in lab:
        ax.loglog(d, err[k], marker="o", label=lab[k], **sty[k])
    ax.loglog(d, 0.5 * d ** 2, color="0.6", lw=1, label=r"$\propto\delta^2$")
    ax.set_xlabel(r"horizon $\delta$ ($m=3$ fixed)"); ax.set_ylabel(r"error $\max|u-u_\mathrm{ex}|$")
    ax.legend(frameon=False, loc="upper left"); ax.grid(True, which="both")
    ax.set_ylim(1e-4, 30)
    figstyle.save(fig, os.path.join(here, "fig_convergence.png"))

    # --- Zero-Energy-Mode sichtbar machen: Punktlast in der Mitte ----------
    def point_load(kind, m, N):
        h = 1.0 / N; x = np.arange(-2 * m, N + 2 * m + 1) * h
        nb = neighbours(x, m * h)
        inner = np.nonzero((x > 1e-12) & (x < 1 - 1e-12))[0]
        op = {"CCM": lambda u: op_ccm(u, nb, h), "Straf": lambda u: op_ccm(u, nb, h, Gz=1.0)}[kind]
        A = np.zeros((len(inner), len(inner)))
        for c, i in enumerate(inner):
            e = np.zeros(len(x)); e[i] = 1.0
            A[:, c] = op(e)[inner]
        b = np.zeros(len(inner)); b[np.argmin(np.abs(x[inner] - 0.5))] = 1.0 / h   # F = 1
        return x[inner], np.linalg.solve(A, -b)
    fig, ax = figstyle.figure("col")
    xs, u = point_load("CCM", 1, 20)
    print("\nPunktlast CCM m=1: max u EA/(FL) =", u.max(), " exakt 0.25")
    ax.plot(xs, (0.5 - np.abs(xs - 0.5)) / 2, color="0.6", ls="--", lw=4, label="exact (local)")
    ax.plot(xs, u, "o-", color=figstyle.COLORS["highlight"], label="CCM, $m=1$, no control")
    xs, u = point_load("Straf", 1, 20)
    print("Punktlast CCM+Straf m=1: max =", u.max())
    ax.plot(xs, u, "s-", color=figstyle.COLORS["mainblue"], label="CCM + penalty")
    ax.set_xlabel("$x/L$"); ax.set_ylabel(r"$u\,EA/(F L)$"); ax.legend(frameon=False, loc="upper left"); ax.grid(True)
    ax.set_ylim(-0.02, 0.8)
    figstyle.save(fig, os.path.join(here, "fig_zem_solution.png"))

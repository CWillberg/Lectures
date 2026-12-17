---
marp: true
theme: h2
header: 'Peridynamics – Lecture 04: Numerics'
footer: ''
paginate: false
title: Peridynamics – Discretization and Solvers
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Peridynamics – Discretization and Solvers

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_v04_numerics/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Learning objectives

<div class="kasten">

- Discretize the PD equation of motion with a **meshfree point cloud**
- Choose horizon $\delta$, grid spacing $\Delta x$ and $m = \delta/\Delta x$
- Explain the **surface effect** and how to correct it
- Integrate in time with **Velocity Verlet** and estimate the stable time step
- Obtain **quasi-static** results with an explicit solver

</div>

---

## Meshfree discretization

<div class="columns">
<div>

Integral → sum over neighbours $j$ of point $i$:

<div class="eq">

$$\rho\,\ddot{\mathbf{u}}_i = \sum_{j \in \mathcal{H}_i} \mathbf{f}(\mathbf{u}_j - \mathbf{u}_i, \mathbf{x}_j - \mathbf{x}_i)\,V_j + \mathbf{b}_i$$

</div>

- Each point: position $\mathbf{x}_i$, volume $V_i$, block
- Neighbours: $|\mathbf{x}_j - \mathbf{x}_i| \le \delta$
- Midpoint quadrature, no elements

</div>
<div>

![w:520](./assets/grid_horizon.png)

</div>
</div>

---

## Input of a PD model

<div class="columns">
<div>

**Mesh file** (PeriLab `Text File`):

```text
header: x y block_id volume
0.0 0.0 1 1.0e-6
0.001 0.0 1 1.0e-6
...
```

- 2D: volume $= \Delta x^2 \cdot t$
- 3D: volume $= \Delta x^3$
- Node sets: lists of point IDs for BCs

</div>
<div>

**Alternatives**
- Convert FE meshes: one point per element, $V$ = element volume (PeriLab: Abaqus/Exodus input)
- Scripts (Julia, Python) for regular grids

<div class="hinweis">

Write the grid yourself in Seminar 2 – then you know exactly what PeriLab reads.

</div>

</div>
</div>

---

## Choosing $\delta$ and $m$

| $m = \delta/\Delta x$ | Neighbours 2D | Neighbours 3D | Use |
|---|---|---|---|
| 1 | 4 | 6 | ≈ FEM bar/spring network, no nonlocality |
| 2 | 12 | 32 | coarse, grid-dependent |
| **3** | **28** | **122** | **standard choice** |
| 4 | 48 | 256 | accurate, expensive |

- Use $\delta = 3.015\,\Delta x$ instead of exactly $3\Delta x$ → round-off cannot drop neighbours
- Cost ∝ number of bonds ∝ $N \cdot m^d$

<div class="quelle">Bobaru et al.: Int. J. Numer. Meth. Eng. 77 (2009) 852–877</div>

---

## Partial volumes

<div class="columns">
<div>

- Points near the horizon boundary are only **partially** inside $\mathcal{H}$
- Full-volume quadrature over-counts these bonds
- Correction: scale $V_j$ by the overlap fraction

$$\beta_{ij} = \begin{cases} 1 & |\boldsymbol{\xi}| \le \delta - \tfrac{\Delta x}{2} \\ \dfrac{\delta + \Delta x/2 - |\boldsymbol{\xi}|}{\Delta x} & \text{else} \end{cases}$$

</div>
<div>

<div class="merke">

Without correction, the stiffness depends on $m$ even for a homogeneous deformation – the error decreases with growing $m$.

</div>

</div>
</div>

---

## Surface effect

<div class="columns">
<div>

- Points near free surfaces have **fewer neighbours**
- Micromodulus $c$ was calibrated for a full horizon
- → material appears **softer** within $\delta$ of a surface
- Error grows with $\delta$, vanishes for $\delta \to 0$

**Corrections:** volume, energy, position-aware $\omega$; OSB: $m_i$ per point

</div>
<div>

![w:520](./assets/surface_effect.png)

</div>
</div>

<div class="quelle">Le, Bobaru: Comput. Mech. 61 (2018) 499–518</div>

---

## Time integration: Velocity Verlet

<div class="eq">

$$\mathbf{v}^{n+\frac12} = \mathbf{v}^{n} + \tfrac{\Delta t}{2}\,\mathbf{a}^{n}, \quad \mathbf{u}^{n+1} = \mathbf{u}^{n} + \Delta t\,\mathbf{v}^{n+\frac12}, \quad \mathbf{v}^{n+1} = \mathbf{v}^{n+\frac12} + \tfrac{\Delta t}{2}\,\mathbf{a}^{n+1}$$

</div>

<div class="columns">
<div>

- Explicit: one force evaluation per step
- No system matrix, easy to parallelize
- Damage is updated in each step

</div>
<div>

- **Conditionally stable:** $\Delta t \le \Delta t_\text{crit}$
- PeriLab `Verlet:` `Safety Factor` scales $\Delta t_\text{crit}$
- `Numerical Damping` reduces oscillations

</div>
</div>

---

## Stable time step

<div class="columns">
<div>

Bond-based (von Neumann analysis):

<div class="eq">

$$\Delta t_\text{crit} = \sqrt{\frac{2\rho}{\sum_j V_j\,\dfrac{c}{|\boldsymbol{\xi}_{ij}|}}}$$

</div>

Rule of thumb (CFL):

$$\Delta t \approx \frac{\Delta x}{c_w},\qquad c_w = \sqrt{E/\rho}$$

</div>
<div>

<div class="hinweis">

**Steel:** $E = 210$ GPa, $\rho = 7850$ kg/m³ → $c_w = 5172$ m/s.
With $\Delta x = 1$ mm: $\Delta t \approx 1.9\cdot10^{-7}$ s.
1 ms of physical time needs ≈ 5200 steps.

</div>

</div>
</div>

<div class="quelle">Silling, Askari: Comput. Struct. 83 (2005) 1526–1535</div>

---

## Quasi-static problems with an explicit solver

<div class="columns">
<div>

**Problem:** a sudden load creates waves – the response oscillates around the static solution.

**Remedies**
- Load slowly: ramp time $T \gg L/c_w$ (≥ 10 transit times)
- Numerical damping
- Adaptive dynamic relaxation (ADR)
- Mass scaling (increase $\rho$ → larger $\Delta t$)

</div>
<div>

**Implicit static solver**
- Solve $\mathbf{K}\mathbf{u} = \mathbf{F}$ with Newton iterations
- Large steps, but: system matrix, convergence problems at crack growth

<div class="merke">

Check: kinetic energy ≪ strain energy → solution is quasi-static.

</div>

</div>
</div>

---

## Convergence studies

<div class="columns">
<div>

**$m$-convergence**
- fixed $\delta$, refine $\Delta x$
- converges to the **nonlocal** solution for this $\delta$

**$\delta$-convergence**
- fixed $m$, reduce $\delta$ and $\Delta x$ together
- converges to the **classical** solution

</div>
<div>

**$\delta m$-convergence**
- $\delta \to 0$ and $m \to \infty$
- needed for strict convergence to the local limit

<div class="hinweis">

In practice: $m \approx 3$, $\delta$ chosen from the physics (microstructure) or so small that the result no longer changes.

</div>

</div>
</div>

<div class="quelle">Bobaru et al.: Int. J. Numer. Meth. Eng. 77 (2009) 852–877</div>

---

## Summary

<div class="kasten">

- Point cloud with volumes, neighbours within $\delta$ – no elements
- Standard: $m \approx 3$ ($\delta = 3.015\,\Delta x$), 28 neighbours in 2D
- Partial volumes and surface corrections reduce discretization errors
- Velocity Verlet: explicit, $\Delta t \approx \Delta x/c_w$
- Quasi-static with explicit solver: slow ramp, damping, check kinetic energy

</div>

**Seminars 2, 8 and 9:** writing meshes, convergence in $m$ and $\Delta x$, time step and wave speed.

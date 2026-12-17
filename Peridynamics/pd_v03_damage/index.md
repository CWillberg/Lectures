---
marp: true
theme: h2
header: 'Peridynamics – Lecture 03: Damage and Fracture'
footer: ''
paginate: false
title: Peridynamics – Damage and Fracture
author: Christian Willberg
math: katex
---

## Peridynamics – Damage and Fracture

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_v03_damage/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Kontakt: christian.willberg@h2.de

---

<!-- paginate: true -->

## Learning objectives

<div class="kasten">

- Explain why cracks need **no special treatment** in peridynamics
- Define bond breakage $\mu$ and the damage index $\varphi$
- Derive the **critical stretch** $s_c$ from the fracture energy $G_c$
- Distinguish **stretch-based** and **energy-based** damage criteria
- Judge the influence of horizon $\delta$ and grid spacing $\Delta x$ on crack results

</div>

---

## Why fracture is hard for classical mechanics

<div class="columns">
<div>

**Classical continuum mechanics**
- Equilibrium uses $\nabla\cdot\boldsymbol{\sigma}$ – undefined across a crack
- Crack tip: $\sigma \propto 1/\sqrt{r}$ (singular)
- Crack growth needs **extra rules**: path, direction, speed
- FEM: remeshing, XFEM enrichment, cohesive elements

</div>
<div>

**Peridynamics**
- Integral equation – **no derivatives** of $\mathbf{u}$
- Valid on and across discontinuities
- Crack = set of **broken bonds**
- Path, branching, coalescence follow from the solution

</div>
</div>

<div class="merke">

In PD, fracture is part of the **constitutive model**, not an extra algorithm.

</div>

---

## Bond breakage

<div class="columns">
<div>

History-dependent scalar per bond:

<div class="eq">

$$\mu(\boldsymbol{\xi},t) = \begin{cases} 1 & s(\boldsymbol{\xi},t') < s_c \ \ \forall\, t' \le t \\ 0 & \text{otherwise} \end{cases}$$

</div>

- Bond force is multiplied by $\mu$: $\ \mathbf{f} = \mu\, c\, s\, \mathbf{e}$
- **Irreversible:** once broken, always broken
- No remeshing, no topology change

</div>
<div>

![w:520](./assets/bond_crack.png)

</div>
</div>

---

## Damage index

<div class="columns">
<div>

Share of broken bonds in the neighbourhood:

<div class="eq">

$$\varphi(\mathbf{x},t) = 1 - \frac{\int_{\mathcal{H}} \mu(\boldsymbol{\xi},t)\,dV'}{\int_{\mathcal{H}} dV'} \in [0,1]$$

</div>

- $\varphi = 0$: intact, $\ \varphi = 1$: isolated point
- Points next to a straight crack: $\varphi \approx 0.5$
- Only for **post-processing** – the crack is the set of broken bonds

</div>
<div>

![w:520](./assets/damage_index.png)

</div>
</div>

---

## Critical stretch from fracture energy

Idea: the energy to break **all bonds crossing a unit crack area** equals $G_c$.

<div class="columns">
<div>

Bond-based, micro-potential $w = \tfrac{1}{2}\,c\,s^2\,|\boldsymbol{\xi}|$:

$$G_c = \int_0^{\delta}\!\!\int_z^{\delta}\!\!\int_0^{2\pi}\!\!\int_0^{\cos^{-1}(z/\xi)} w_c\,\xi^2 \sin\phi\;d\phi\,d\theta\,d\xi\,dz$$

$$\Rightarrow\; G_c = \frac{\pi\,c\,s_c^2\,\delta^5}{10}$$

</div>
<div>

<div class="eq">

$$s_c^{3\text{D}} = \sqrt{\frac{5\,G_c}{9\,K\,\delta}} \qquad s_c^{2\text{D}} = \sqrt{\frac{4\pi\,G_c}{9\,E\,\delta}}$$

</div>

with $c^{3\text{D}} = \dfrac{18K}{\pi\delta^4}$, $\ c^{2\text{D}} = \dfrac{9E}{\pi t\,\delta^3}$ (plane stress, $t$ thickness)

</div>
</div>

<div class="quelle">Silling, Askari: Comput. Struct. 83 (2005) 1526–1535; Ha, Bobaru: Int. J. Fract. 162 (2010) 229–244</div>

---

## Consequences of $s_c \propto 1/\sqrt{\delta}$

<div class="columns">
<div>

- Smaller horizon → **larger** critical stretch
- But: the stress needed for $s_c$ is similar – the **energy** $G_c$ is the material parameter, not $s_c$
- For $\delta \to 0$ PD approaches **LEFM** (Griffith)
- Fit $s_c$ once from $G_c$ – **do not** change it when the mesh changes

</div>
<div>

<div class="hinweis">

**Example** (glass, 2D): $E = 72$ GPa, $G_c = 8$ J/m², $\delta = 3$ mm

$$s_c = \sqrt{\frac{4\pi \cdot 8}{9 \cdot 72\cdot 10^9 \cdot 0.003}} = 2.27\cdot10^{-4}$$

</div>

</div>
</div>

---

## Energy-based criterion

Each bond stores energy. Bond breaks when its energy density exceeds a critical value:

<div class="columns">
<div>

<div class="eq">

$$w(\boldsymbol{\xi},t) \ge w_c \;\Rightarrow\; \mu = 0$$

</div>

Constant $w_c$ for all bonds:

$$G_c^{3\text{D}} = \frac{\pi\,w_c\,\delta^4}{4},\qquad G_c^{2\text{D}} = \frac{2\,w_c\,\delta^3}{3}$$

</div>
<div>

- Works for **any** material model (state-based, correspondence) – energy is always available
- Mixed mode: tension and shear contributions can be weighted
- PeriLab: `Damage Model: Critical Energy`, `Critical Value` = $G_c$

</div>
</div>

<div class="quelle">Foster, Silling, Chen: Int. J. Numer. Meth. Eng. 87 (2011) 1047–1065</div>

---

## Stretch vs. energy criterion

| | Critical stretch | Critical energy |
|---|---|---|
| Input | $s_c$ (from $G_c$) | $G_c$ |
| Material models | bond-based (ordinary) | all |
| Compression | no failure ($s<0$) | depends on definition |
| Shear (mode II) | only via stretch | via bond energy |
| PeriLab | `Critical Stretch` | `Critical Energy` |

<div class="merke">

Both criteria are **local** to the bond – the crack path emerges from the global solution.

</div>

---

## Crack path and branching

- Crack grows where bonds reach $s_c$ first: ahead of the tip
- High loading rate → **branching** (dynamic fracture)
- Several cracks can **coalesce** without extra rules
- Crack speed limited by the Rayleigh wave speed

---

## Example: DCB in PeriLab

<iframe src="https://perilab-results.nimbus-extern.dlr.de/models/DCB?step=65&variable=Damage&displFactor=200" width="1000" height="520"></iframe>

<div class="quelle">PeriLab results gallery, DLR</div>

---

## Influence of discretization

| Parameter | Effect on cracks |
|---|---|
| Horizon $\delta$ | width of damaged zone ≈ $2\delta$; length scale of the model |
| Grid spacing $\Delta x$ | crack path resolution; zig-zag along grid lines |
| $m = \delta/\Delta x$ | $m \approx 3$ usual; small $m$ → grid-dependent path |
| Grid type | regular grid prefers $0°/45°/90°$ – use perturbed or random grids for curved paths |

<div class="hinweis">

**$\delta$-convergence:** $\delta \to 0$ with fixed $m$ → classical (local) solution. **$m$-convergence:** $m \to \infty$ with fixed $\delta$ → exact nonlocal solution.

</div>

---

## Preventing unphysical damage

- **Boundary layer:** points at loaded edges see large stretch → exclude from damage (no damage model in the load block)
- **Compression:** bond-based stretch criterion ignores $s < 0$
- **Zero-energy modes** (correspondence): spurious stretch → use zero-energy control
- **Initial cracks:** remove bonds crossing a line before the first step (pre-crack)

<div class="merke">

PeriLab: assign the damage model only to blocks where cracks may grow (`Damage Model:` per block).

</div>

---

## Summary

<div class="kasten">

- Crack = broken bonds, $\mu \in \{0,1\}$, irreversible
- Damage index $\varphi$ visualizes cracks, $\varphi \approx 0.5$ at crack faces
- $s_c$ follows from $G_c$: $s_c^{2\text{D}} = \sqrt{4\pi G_c/(9E\delta)}$
- Energy criterion: $G_c^{2\text{D}} = 2 w_c\delta^3/3$ – works for all material models
- $\delta$ and $\Delta x$ control crack zone width and path resolution

</div>

**Seminars 10–12:** critical stretch and energy in PeriLab, fracture benchmark (CT/DCB) vs. LEFM.

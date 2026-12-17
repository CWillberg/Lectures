---
marp: true
theme: h2
header: 'Peridynamics – Seminar 08: Correspondence Models'
footer: ''
paginate: false
title: Peridynamics – Seminar 08
author: Christian Willberg
math: katex
---

## Seminar 08 – Correspondence Models and Zero-Energy Modes

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s08_correspondence/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Kontakt: christian.willberg@h2.de

---

<!-- paginate: true -->

## Formulas (Lecture 02)

<div class="columns">
<div>

<div class="eq">

$$\mathbf K = \sum_j \omega_{ij}\,\boldsymbol\xi_{ij} \otimes \boldsymbol\xi_{ij}\,V_j$$

$$\mathbf N = \sum_j \omega_{ij}\,\mathbf Y_{ij} \otimes \boldsymbol\xi_{ij}\,V_j$$

$$\mathbf F = \mathbf N\,\mathbf K^{-1}$$

</div>

</div>
<div>

- $\mathbf Y = \boldsymbol\xi + \boldsymbol\eta$: deformed bond
- $\mathbf F$ → any classical law $\boldsymbol\sigma(\mathbf F)$ → force state
- PeriLab: `Correspondence Elastic`, needs `Pre Calculation: Deformation Gradient, Shape Tensor`
- `Zero Energy Control: "Global"` against hourglassing

</div>
</div>

---

## Exercise 1 – Deformation gradient in 1D

<div class="aufgabe">

1D, $\delta = 2$ mm, two neighbours at $\xi = \pm2$ mm, $V_j = 1$ mm³, $\omega = 1$. Relative displacements $\eta = \pm0.004$ mm.

a) Compute $K$.
b) Compute $N$ and $F$.
c) Compare with the classical strain $\varepsilon = \eta/\xi$.

</div>

<div class="loesung">

a) $K = 2^2 + (-2)^2 = 8\ \text{mm}^5$

b) $Y = \pm 2.004$ mm; $\ N = 2.004\cdot2 + (-2.004)(-2) = 8.016\ \text{mm}^5$; $\ F = 8.016/8 = 1.002$

c) $\varepsilon = F - 1 = 0.002 = 0.004/2$ ✓ – for homogeneous deformation $\mathbf F$ is exact.

</div>

---

## Exercise 2 – 2D point with four neighbours

<div class="aufgabe">

Neighbours at $(\pm1, 0)$ and $(0, \pm1)$ mm, $V_j = 1$ mm³. Deformed: $x$-neighbours at $(\pm1.001, 0)$, $y$-neighbours at $(0, \pm0.9997)$. Steel $E = 210$ GPa, $\nu = 0.3$, plane stress.

a) Compute $\mathbf K$, $\mathbf N$ and $\mathbf F$.
b) Compute $\boldsymbol\varepsilon$ and $\boldsymbol\sigma$.
c) What kind of load is this?

</div>

<div class="loesung">

a) $\mathbf K = \text{diag}(2, 2)$, $\ \mathbf N = \text{diag}(2.002,\ 1.9994)$, $\ \mathbf F = \text{diag}(1.001,\ 0.9997)$

b) $\varepsilon_{11} = 0.001$, $\varepsilon_{22} = -0.0003$; $\ \sigma_{11} = \dfrac{E}{1-\nu^2}(\varepsilon_{11} + \nu\varepsilon_{22}) = 210$ MPa, $\ \sigma_{22} = 0$

c) Uniaxial tension in $x$ with free lateral contraction ($\varepsilon_{22} = -\nu\varepsilon_{11}$).

</div>

---

## Exercise 3 – A zero-energy mode

<div class="aufgabe">

1D chain as in Exercise 1. The neighbours of point $i$ are displaced **both** by $+a$, point $i$ itself by $0$ (zig-zag pattern $0, a, 0, a, \dots$).

a) Compute $N$ and $F$ for point $i$.
b) Which force does the correspondence model produce? Which force would a bond-based model produce?
c) Why is this dangerous in a dynamic simulation?

</div>

<div class="loesung">

a) $Y_{+} = 2 + a$, $\ Y_{-} = -2 + a$ → $N = (2+a)\,2 + (-2+a)(-2) = 8$ → $F = 1$

b) Correspondence: $\boldsymbol\sigma = 0$ → **no force**. Bond-based: both bonds change length → restoring force.

c) Nothing stops the pattern: noise grows (**hourglassing**).

</div>

---

## Exercise 4 – Plate with correspondence in PeriLab

<div class="aufgabe">

Plate from Seminar 6, $\nu = 0.25$.

a) Run `plate_ccm.yaml` (with zero-energy control) and `plate_ccm_nozec.yaml` (without).
b) Compare $E_\text{eff}$, $\nu_\text{eff}$ and the noise (rms deviation from the linear fit) with BB and OSB.
c) Look at $u_y$ in ParaView for both runs.

</div>

---

## Solution 4

<div class="loesung">

| Model | $F$ [N] | $E_\text{eff}$ [MPa] | $\nu_\text{eff}$ | noise |
|---|---|---|---|---|
| bond-based | 3994 | 72 360 (+3.4 %) | 0.309 (fixed) | 0.09 % |
| OSB, $\nu = 0.25$ | 4055 | 73 030 (+4.3 %) | 0.223 | 0.09 % |
| CCM + control | 3906 | 70 430 (**+0.6 %**) | 0.233 | **0.03 %** |
| CCM, no control | 3778 | 71 360 | 0.252 | **3.0 %** |

</div>

<div class="merke">

Correspondence reproduces the classical law best – **with** zero-energy control. Without it the field is 100 × noisier; $E$ and $\nu$ from a fit are then random.

</div>

---

## Exercise 5 – Which model when?

<div class="aufgabe">

Choose bond-based, OSB or correspondence and give a reason:
a) Brittle crack in glass, many runs for a parameter study
b) Plastic deformation of an aluminium part before failure
c) Concrete with $\nu = 0.2$, crack pattern

</div>

<div class="loesung">

a) Bond-based – cheap, stable, $\nu$ of glass ($\approx 0.22$) is secondary for the crack path
b) Correspondence – uses the classical plasticity law (`Correspondence Plastic`)
c) OSB – correct $\nu$, bond-wise forces, fracture as in bond-based PD

</div>

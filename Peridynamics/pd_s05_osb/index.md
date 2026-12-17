---
marp: true
theme: h2
header: 'Peridynamics – Seminar 05: Energy-based Models'
footer: ''
paginate: false
title: Peridynamics – Seminar 05
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 05 – Energy-based Models on the Plate: OSB and Bond-based

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s05_osb/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Formulas (Lecture 02, Part 3)

<div class="columns">
<div>

<div class="eq">

$$m = \int_{H} \omega\,|\boldsymbol\xi|^2\,dV$$

$$\theta = \frac{3}{m}\int_{H} \omega\,|\boldsymbol\xi|\,e\,dV$$

$$e = |\boldsymbol\xi + \boldsymbol\eta| - |\boldsymbol\xi|, \quad e^d = e - \frac{\theta|\boldsymbol\xi|}{3}$$

</div>

</div>
<div>

<div class="eq">

$$t = \frac{3K\theta}{m}\,\omega|\boldsymbol\xi| + \frac{15G}{m}\,\omega\,e^d$$

</div>

- $m$: weighted volume, $\theta$: dilatation
- $K$ from the volume part, $G$ from the deviatoric part → **two** constants
- PeriLab: `PD Solid Elastic`
- **Bond-based:** $t = c\,s$, only $c$ → $\nu$ fixed; `Bond-based Elastic`

</div>
</div>

---

## Exercise 1 – Weighted volume and dilatation

<div class="aufgabe">

3D, aluminium $E = 70$ GPa, $\nu = 0.33$, $\delta = 3$ mm, $\omega = 1$. All bonds are stretched uniformly, $s = 0.001$ ($e = s|\xi|$).

a) Compute $m$ (continuum, sphere).
b) Compute $\theta$. Compare with the classical volume strain for $\varepsilon_{11} = \varepsilon_{22} = \varepsilon_{33} = s$.
c) Compute $K$, $G$ and the scalar force state $t$ for $|\xi| = 2$ mm.

</div>

---

## Solution 1

<div class="loesung">

a) $m = \displaystyle\int_0^\delta r^2 \cdot 4\pi r^2\,dr = \frac{4\pi\delta^5}{5} = \frac{4\pi\cdot243}{5} = 610.7\ \text{mm}^5$

b) $\theta = \dfrac{3}{m}\displaystyle\int |\xi|\, s|\xi|\,dV = 3s\,\dfrac{m}{m} = 3s = 0.003$ ✓ $= \varepsilon_{11}+\varepsilon_{22}+\varepsilon_{33}$

c) $K = \dfrac{E}{3(1-2\nu)} = 68\,627$ MPa, $\ G = \dfrac{E}{2(1+\nu)} = 26\,316$ MPa
$e^d = s|\xi| - \theta|\xi|/3 = 0$ (pure volume change)
$t = \dfrac{3 \cdot 68\,627 \cdot 0.003}{610.7} \cdot 2 = 2.02\ \text{N/mm}^6$

</div>

---

## Exercise 2 – Discrete weighted volume

<div class="aufgabe">

2D grid, $\Delta x = 1$ mm, $\delta = 3.015$ mm, $V_j = 1$ mm³, $\omega = 1$.

a) Compute the continuum value $m = \int r^2\,dA = \pi\delta^4/2$.
b) Compute the discrete sum $m = \sum_j |\xi_j|^2 V_j$ over the 28 neighbours.
c) PeriLab uses the discrete $m$. Why does this partly correct the quadrature error?

</div>

<div class="loesung">

a) $m = \pi \cdot 3.015^4/2 = 129.8\ \text{mm}^4$

b) $|\xi|^2$: $1\,(4\times)$, $2\,(4)$, $4\,(4)$, $5\,(8)$, $8\,(4)$, $9\,(4)$ → $4+8+16+40+32+36 = 136\ \text{mm}^4$ (+4.8 %)

c) $\theta$ uses the same discrete sum as $m$ → a homogeneous dilatation is **exact**; only the deviatoric part keeps a quadrature error.

</div>

---

## Exercise 3 – Plate with OSB in PeriLab

<div class="aufgabe">

Use the plate from Seminar 03 with `plate_osb.yaml` (`PD Solid Elastic`, $\nu = 0.25$). Repeat with $\nu = 0.40$.

a) Predict $\varepsilon_{yy}$ for both cases from the hand calculation ($\varepsilon_{xx} = 1.111\cdot10^{-3}$).
b) Run both and compare $E_\text{eff}$ and $\nu_\text{eff}$ with correspondence (Seminar 03).

</div>

---

## Solution 3

<div class="loesung">

a) $\varepsilon_{yy} = -2.78\cdot10^{-4}$ ($\nu = 0.25$), $\ -4.44\cdot10^{-4}$ ($\nu = 0.40$)

b)

| Model | $\nu$ input | $F$ [N] | $E_\text{eff}$ [MPa] | $\nu_\text{eff}$ |
|---|---|---|---|---|
| CCM + control | 0.25 | 3906 | 70 430 | 0.233 |
| OSB | 0.25 | 4055 | 73 030 | 0.223 |
| OSB | 0.40 | 4089 | 73 430 | 0.370 |

</div>

---

## Exercise 4 – Bond-based plate

<div class="aufgabe">

a) Compute the 2D micromodulus $c = \dfrac{9E}{\pi t \delta^3}$. PeriLab writes $c = \dfrac{12E}{\pi (1+\frac13)\delta^3}$ – the same?
b) Run `plate_bb.yaml` and evaluate with `eval_plate.py`.
c) Compare $F$, $E_\text{eff}$ and $\nu_\text{eff}$ with the hand calculation of Seminar 03 ($F = 3889$ N, $\varepsilon_{xx} = 1.111\cdot10^{-3}$).

</div>

<div class="loesung">

a) $c = \dfrac{9 \cdot 70\,000}{\pi \cdot 1 \cdot 3.015^3} = 7317\ \text{N/mm}^6$; $\ \dfrac{12}{4/3} = 9$ ✓

b) $F = 3994$ N, $\ \varepsilon_{xx} = 1.104\cdot10^{-3}$, $\ \varepsilon_{yy} = -3.41\cdot10^{-4}$

c) $F$: +2.7 %; $\ E_\text{eff} = 72\,360$ MPa (+3.4 %); $\ \nu_\text{eff} = 0.309$ – close to $1/3$, not $0.25$. The +3.4 % is the quadrature error of the grid with $m = 3$ (Seminar 08).

</div>

---

## Exercise 5 – Change Poisson's ratio

<div class="aufgabe">

Set `Poisson's Ratio: 0.25` in `plate_bb.yaml` and run again.

a) Predict the result before you run it.
b) Compare $F$ and $\nu_\text{eff}$ with Exercise 4.
c) Why can the bond-based model not represent $\nu = 0.25$ in plane stress?

</div>

<div class="loesung">

a) & b) **Identical**: $F = 3994$ N, $\nu_\text{eff} = 0.309$. PeriLab computes $c$ from $E$ only (plane stress); $\nu$ is ignored.

c) Each bond force depends only on its **own** stretch (pair potential). This gives the Cauchy relation $C_{12} = C_{66}$, i.e. one independent constant: $\nu = 1/3$ (plane stress), $\nu = 1/4$ (plane strain, 3D).

</div>

---

## Exercise 6 – Interpretation

<div class="aufgabe">

a) Does OSB reproduce $\nu$? How large is the error?
b) Why is OSB more expensive than bond-based?
c) What happens to $\theta$ at a free surface? What does that mean for the surface effect?

</div>

---

## Solution 6

<div class="loesung">

a) Yes, $\nu_\text{eff}$ follows the input: −11 % ($0.25$), −7.5 % ($0.40$); $E_\text{eff}$ +4.3–4.9 % – the same grid error as bond-based (Seminar 08).

b) Two loops per step: first $\theta_i$ for all points, then the forces with $\theta_i$ and $\theta_j$; more data per point.

c) Near a surface $m$ and $\theta$ are computed over a truncated horizon. With the discrete $m$ per point this is partly compensated, but $\theta$ is still biased → surface correction needed for accurate results.

</div>

<div class="merke">

OSB: two independent constants, still bond-wise forces – fracture works the same way as in bond-based PD.

</div>

---

## Exercise 7 – Where does bond-based PD fit?

<div class="aufgabe">

Which materials can you model with bond-based PD without a large error? Use $\nu$ of steel (0.30), aluminium (0.33), concrete (0.20), rubber (0.49), PMMA (0.37).

</div>

<div class="loesung">

- Plane stress ($\nu = 1/3$): aluminium ✓, steel and PMMA acceptable (±10 %)
- Concrete ($0.2$) and rubber ($0.49$): **not** possible – use OSB or correspondence (Seminar 03)
- Bond-based remains useful for brittle fracture studies where $\nu$ is of minor importance

</div>

<div class="merke">

Bond-based PD: simple, robust, cheap – but **one** elastic constant.

</div>

---

## Exercise 8 – Which model when?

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

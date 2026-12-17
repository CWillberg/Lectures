---
marp: true
theme: h2
header: 'Peridynamics – Seminar 08: Discretization Study'
footer: ''
paginate: false
title: Peridynamics – Seminar 08
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 08 – Discretization: $m$, $\Delta x$ and the Surface Effect

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s08_discretization/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Two kinds of convergence (Lecture 04)

<div class="columns">
<div>

**$m$-convergence**
- $\delta$ fixed, $\Delta x \to 0$, $m = \delta/\Delta x \to \infty$
- Converges to the **nonlocal** solution
- Error: quadrature of the bond sum

</div>
<div>

**$\delta$-convergence**
- $m$ fixed, $\delta \to 0$
- Converges to the **classical** solution
- Error: surface effect, nonlocal length

</div>
</div>

<div class="kasten">

Bond-based 2D: $\ c = \dfrac{9E}{\pi t \delta^3}$ is calibrated with the **integral** $\int_{H_\delta} \dots \, dA$. PeriLab uses the **sum** $\sum_j \dots V_j$ over grid points (no partial volumes).

</div>

---

## The study

All runs: aluminium, $E = 70\,000$ MPa, $L = 100$ mm, ramp to $u = 0.1$ mm and hold (Seminar 9), files in `assets/perilab/`.

| Run | $\Delta x$ [mm] | $m$ | $\delta$ [mm] | $H$ [mm] | $H/\delta$ |
|---|---|---|---|---|---|
| A | 1 | 1 | 1.015 | 10 | 9.9 |
| B | 1 | 2 | 2.015 | 10 | 5.0 |
| C | 1 | 3 | 3.015 | 10 | 3.3 |
| D | 1 | 3 | 3.015 | 20 | 6.6 |
| E | 1 | 3 | 3.015 | 40 | 13.3 |
| F | 0.5 | 3 | 1.508 | 10 | 6.6 |

Mesh: `julia make_variant.jl L H dx m`, then set `Horizon` in `bar.yaml`.

---

## Exercise 1 – Predict, then run

<div class="aufgabe">

a) Which runs test $m$-convergence, which $\delta$-convergence, which the surface effect?
b) Predict the order of $E_\text{eff}$ for C, D, E. Which run should be closest to the bulk value?
c) Runs D and F have the same $H/\delta$. What do you expect?
d) Run all six and fill in $E_\text{eff}$ and $\nu_\text{eff}$ with `eval_bar.py`.

</div>

<div class="loesung">

a) A → B → C: $m$ ($\Delta x$ fixed); C → F: $\delta$ at fixed $m$ and $H$; C → D → E: width $H/\delta$
b) Surface layer of width $\delta$ is softer: C < D < E; E is closest to the bulk value
c) Same $E_\text{eff}$ – for fixed $m$ only the ratio $H/\delta$ matters

</div>

---

## Results (PeriLab 1.0.6)

| Run | $m$ | $H/\delta$ | $F$ [N] | $\varepsilon_\text{mid}\,[10^{-3}]$ | $E_\text{eff}$ [MPa] | $\nu_\text{eff}$ |
|---|---|---|---|---|---|---|
| A | 1 | 9.9 | 2019 | 1.053 | 191 800 | 0.000 |
| B | 2 | 5.0 | 901.5 | 1.049 | 85 900 | 0.208 |
| C | 3 | 3.3 | 724.5 | 1.046 | 69 300 | 0.351 |
| D | 3 | 6.6 | 1494 | 1.047 | 71 300 | 0.334 |
| E | 3 | 13.3 | 3033 | 1.048 | 72 400 | 0.326 |
| F | 3 | 6.6 | 753.1 | 1.056 | 71 300 | 0.334 |

<div class="merke">

D = F: confirmed. But E is **stiffer** than $E = 70\,000$ MPa – the bulk value itself is wrong by +3.4 %.

</div>

---

## Exercise 2 – Where do +3.4 % come from?

<div class="aufgabe">

For uniaxial strain $\varepsilon$ in $x$ the bond energy is proportional to $\sum_j \cos^4\theta_j / |\xi_j|$ (grid, $V_j = \Delta x^2$) or $\int_0^\delta\!\int_0^{2\pi} \cos^4\theta \, r \, d\theta\, dr = \tfrac{\pi\delta^3}{4}$ (continuum).

a) Compute the ratio $R = \text{sum}/\text{integral}$ for $m = 1$ by hand (only the $\pm x$ bonds contribute).
b) For $m = 1$: $\nu = 0$, so $E = C_{11}$. In the continuum $E = C_{11}(1-\nu^2) = \tfrac89 C_{11}$. Predict $E_\text{eff}/E$.
c) `quadrature.py` gives $R$ and $\nu$ for $m = 2, 3, 6$. Compare with the table.

</div>

---

## Solution 2

<div class="loesung">

a) $\sum = 2 \cdot \dfrac{1}{1} = 2$, $\ \dfrac{\pi \cdot 1.015^3}{4} = 0.821$ → $R = 2.435$

b) $E_\text{eff}/E = 2.435 \cdot 1 / \tfrac89 = 2.74$ → $191\,800$ MPa – PeriLab run A: **191 800** ✓

</div>

---

## Solution 2 (continued)

<div class="loesung">

c) Prediction for the bulk vs. the widest PeriLab strip:

| $m$ | $R$ | $\nu_\text{grid}$ | $E/E_0$ predicted | PeriLab (widest strip) |
|---|---|---|---|---|
| 2 | 1.154 | 0.191 | 1.251 | 1.227 (B) |
| 3 | 1.037 | 0.318 | 1.049 | 1.034 (E) |
| 6 | 0.983 | 0.345 | 0.975 | – |

</div>

<div class="merke">

The bulk error is a **quadrature error** that decays with $m$; $m \approx 3$ is the usual compromise.

</div>

---

## Exercise 3 – Cost

<div class="aufgabe">

a) How do the number of points, bonds and time steps scale when $\Delta x$ is halved at fixed $m$ (2D)?
b) Run C took $t_C$. Estimate the time for run F.
c) What would $m = 6$ with $\Delta x = 0.5$ cost compared with C?

</div>

<div class="loesung">

a) Points × 4, bonds per point constant → bonds × 4, $\Delta t$ halves → steps × 2: **× 8**

b) $t_F \approx 8\,t_C$

c) Points × 4, bonds per point $28 \to 112$ (× 4), $\Delta t$ ≈ halved → about **× 32**

</div>

<div class="hinweis">

Start with $m = 3$ and a coarse grid, refine only where it matters.

</div>

---
marp: true
theme: h2
header: 'Peridynamics – Seminar 07: Stiffness Matrix and FEM'
footer: ''
paginate: false
title: Peridynamics – Seminar 07
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 07 – Stiffness Matrix and FEM Comparison

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s07_stiffness/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Formulas

<div class="columns">
<div>

Static, linearized bond-based PD:

<div class="eq">

$$\mathbf{K}\,\mathbf{u} = \mathbf{F}$$

$$K_{ij} = -\frac{c}{|\xi_{ij}|}\,\omega_{ij}\,V_j \quad (i \ne j)$$

$$K_{ii} = -\sum_{j \ne i} K_{ij}$$

</div>

</div>
<div>

- $c$ from **discrete** energy equivalence (Lecture 02): $c = \dfrac{2E}{A\,\Delta x^2\,m(m+1)}$
- Multiply by $V_i$ to get forces instead of force densities
- Row sum zero → rigid body mode, matrix singular without BC
- Bandwidth = number of neighbours on one side ($\approx m$ in 1D)

</div>
</div>

---

## Exercise 1 – Assemble a chain

<div class="aufgabe">

1D chain of 4 points, spacing $\Delta x = 1$, $E = 1$, $A = 1$, $V = 1$, horizon $\delta = 1$ (nearest neighbours only, $m = 1$).

a) Compute the discrete $c$ and the off-diagonal entries.
b) Assemble the $4\times4$ matrix $\mathbf{K}$.
c) What is the rank of $\mathbf{K}$? Interpret the zero eigenvalue.

</div>

---

## Solution 1

<div class="loesung">

a) $c = 2/(1\cdot1\cdot1\cdot2) = 1$; $\ K_{i,i\pm1} = -\tfrac{1}{1}\cdot 1 = -1$

b) $\mathbf{K} = \begin{bmatrix} 1 & -1 & 0 & 0\\ -1 & 2 & -1 & 0\\ 0 & -1 & 2 & -1\\ 0 & 0 & -1 & 1\end{bmatrix}$

Identical to three FE bar elements with $EA/L = 1$

c) Rank 3. Eigenvector $(1,1,1,1)^T$ with eigenvalue 0: **rigid body translation** – one displacement BC is needed.

</div>

---

## Exercise 2 – Equivalence with the FE bar

<div class="aufgabe">

Bar: $E = 210$ GPa, $A = 50\ \text{mm}^2$, $L = 0.5$ m. Two points, $\Delta x = \delta = L$ ($m = 1$), $\omega = 1$, $V = AL$.

a) Compute the discrete $c$. Compare with the integral value $2E/(A\delta^2)$.
b) Compute $K_{12}$ as force density and convert to force (multiply by $V$).
c) Compare with the FE stiffness $EA/L$.

</div>

<div class="loesung">

a) $c = \dfrac{E}{AL^2} = \dfrac{210\cdot10^9}{50\cdot10^{-6}\cdot0.25} = 1.68\cdot10^{16}\ \text{N/m}^6$ – half the integral value

b) $K_{12} = -\dfrac{1.68\cdot10^{16}}{0.5}\cdot 25\cdot10^{-6} = -8.4\cdot10^{11}\ \text{N/m}^4$; $\ \cdot V$: $\ -2.1\cdot10^{7}$ N/m

c) $EA/L = \dfrac{210\cdot10^9 \cdot 50\cdot10^{-6}}{0.5} = 2.1\cdot10^7$ N/m ✓ – PD with $\delta = \Delta x$ **is** the FE bar.

</div>

---

## Exercise 3 – Larger horizon

<div class="aufgabe">

Chain of 5 points, spacing $1$, $\delta = 2$ ($m = 2$, two neighbours on each side), $E = A = V = \omega = 1$.

a) Compute the discrete $c$. Which entries of row 3 (middle point) are non-zero? Compute them.
b) What is the bandwidth of $\mathbf{K}$ for $\delta = 1$ and $\delta = 2$?
c) What does this mean for the cost of a static solver?

</div>

<div class="loesung">

a) $c = 2/(1\cdot2\cdot3) = 1/3$; $\ K_{32} = K_{34} = -\tfrac13$, $\ K_{31} = K_{35} = -\tfrac16$, $\ K_{33} = 1$

b) $\delta = 1$: 1 (tridiagonal); $\delta = 2$: 2 (pentadiagonal) – in general $\approx m$

c) More non-zeros per row ($2m$ in 1D, $\approx \pi m^2$ in 2D) → more memory and time; PD matrices are much denser than FE matrices.

</div>

---

## Exercise 4 – Damage in the matrix

<div class="aufgabe">

Use the chain from Exercise 1. The bond between points 2 and 3 breaks ($\omega_{23} = 0$).

a) Write the new matrix $\mathbf{K}$.
b) What is its rank now? What does the second zero eigenvalue mean?
c) Point 1 is fixed, a force $F$ acts on point 4. What happens?

</div>

---

## Solution 4

<div class="loesung">

a) $\mathbf{K} = \begin{bmatrix} 1 & -1 & 0 & 0\\ -1 & 1 & 0 & 0\\ 0 & 0 & 1 & -1\\ 0 & 0 & -1 & 1\end{bmatrix}$

b) Rank 2: two independent rigid body modes – the chain is split into $\{1,2\}$ and $\{3,4\}$.

c) $\{3,4\}$ is not supported → no static solution (singular system); dynamically the part flies away. This is a **crack** – without any remeshing.

</div>

---

## Exercise 5 – Is $\delta = \Delta x$ also FEM in 2D?

<div class="aufgabe">

Strip from Seminar 6 ($E = 70\,000$ MPa, $\Delta x = 1$ mm, $t = 1$ mm) with $\delta = 1.015$ mm ($m \approx 1$).

a) How many neighbours does an interior point have? Which directions?
b) PeriLab uses $c = \dfrac{9E}{\pi t \delta^3}$. Estimate $E_\text{eff}$ from the energy of the two $x$-bonds per point: $W = \tfrac12 \cdot 2 \cdot \tfrac12 c\,\varepsilon^2 |\xi| V$.
c) Predict $\nu_\text{eff}$.
d) Run `bar_m1.yaml` and compare.

</div>

---

## Solution 5

<div class="loesung">

a) 4 neighbours: $\pm x$, $\pm y$ – a lattice of springs **without diagonals**.

b) $c = \dfrac{9\cdot70\,000}{\pi \cdot 1 \cdot 1.015^3} = 191\,800\ \text{N/mm}^6$; $\ W = \tfrac12 c\,\varepsilon^2 \cdot 1 \cdot 1 = \tfrac12 E_\text{eff}\,\varepsilon^2$ → $E_\text{eff} \approx 191\,800$ MPa $\approx 2.7\,E$

c) $x$-bonds do not change their length under lateral contraction and vice versa → $\nu_\text{eff} = 0$; no shear stiffness at all.

d) PeriLab (ramp and hold): $F = 2019$ N, $\varepsilon_\text{mid} = 1.053\cdot10^{-3}$, $E_\text{eff} = 191\,800$ MPa, $\nu_\text{eff} = 0.000$ – exactly the estimate. With $m \approx 1$ there is no surface effect: edge points miss no $x$-bonds.

</div>

<div class="merke">

In 1D, $\delta = \Delta x$ reproduces the FE bar exactly. In 2D the continuum calibration of $c$ needs **many** neighbours – use $m \approx 3$.

</div>

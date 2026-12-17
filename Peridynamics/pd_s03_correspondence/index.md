---
marp: true
theme: h2
header: 'Peridynamics – Seminar 03: Correspondence'
footer: ''
paginate: false
title: Peridynamics – Seminar 03
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 03 – Correspondence: Deformation Gradient and Convergence

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s03_correspondence/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Formulas (Lecture 02, Part 1)

<div class="columns">
<div>

<div class="eq">

$$\mathbf K = \sum_j \omega_{ij}\,\boldsymbol\xi_{ij} \otimes \boldsymbol\xi_{ij}\,V_j$$

$$\mathbf N = \sum_j \omega_{ij}\,\mathbf Y_{ij} \otimes \boldsymbol\xi_{ij}\,V_j, \qquad \mathbf F = \mathbf N\,\mathbf K^{-1}$$

</div>

1D:
$$F - 1 = \frac{\sum_j \eta_{ij}\,\xi_{ij}\,V_j}{\sum_j \xi_{ij}^2\,V_j} = u' + \frac{u'''}{6}\,\frac{\sum\xi^4 V}{\sum\xi^2 V} + \dots$$

</div>
<div>

- $\mathbf Y = \boldsymbol\xi + \boldsymbol\eta$: deformed bond
- $\mathbf F$ → any classical law $\boldsymbol\sigma(\mathbf F)$ → force state $\underline{\mathbf T} = \omega\,\mathbf P\,\mathbf K^{-1}\boldsymbol\xi$
- PeriLab: `Correspondence Elastic`
- `Zero Energy Control: "Global"` – topic of Seminar 04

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

## Exercise 2 – A non-homogeneous field

<div class="aufgabe">

Grid $\Delta x = 1$ mm, $V_j = 1$ mm³, $\omega = 1$, $m = 2$ (neighbours at $\xi = \pm1, \pm2$ mm). Displacement $u(x) = 10^{-4}\,x^3$ (mm).

a) Compute $K$ and $F - 1$ at the point $x = 2$ mm.
b) Compare with the local strain $u'(2)$. How large is the error?
c) Check the error with the Taylor formula from Lecture 02.
d) How large is the error if $\Delta x$ is halved ($m = 2$ fixed)?

</div>

---

## Solution 2

<div class="loesung">

a) $K = 1 + 1 + 4 + 4 = 10\ \text{mm}^5$. Displacements at $x = 0 \dots 4$: $0,\ 10^{-4},\ 8\cdot10^{-4},\ 2.7\cdot10^{-3},\ 6.4\cdot10^{-3}$

$\sum\eta\,\xi = (-8\cdot10^{-4})(-2) + (-7\cdot10^{-4})(-1) + (1.9\cdot10^{-3})(1) + (5.6\cdot10^{-3})(2) = 1.54\cdot10^{-2}$ → $F - 1 = 1.54\cdot10^{-3}$

b) $u'(2) = 3\cdot10^{-4}\cdot4 = 1.20\cdot10^{-3}$ → PD is **28 % higher**.

c) $\dfrac{u'''}{6}\dfrac{\sum\xi^4}{\sum\xi^2} = \dfrac{6\cdot10^{-4}}{6}\cdot\dfrac{34}{10} = 3.4\cdot10^{-4}$ ✓ – exact here, because $u'''' = 0$.

d) $\sum\xi^4/\sum\xi^2 \propto \Delta x^2$ → error $/4$: $0.85\cdot10^{-4}$ (7 %). The error vanishes with $\delta^2$.

</div>

---

## Exercise 3 – 2D point with four neighbours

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

## The plate model (Seminars 03–05)

<div class="columns">
<div>

- Plate $50 \times 50 \times 1$ mm, $\Delta x = 1$ mm, $\delta = 3.015$ mm, 2500 points
- Aluminium $E = 70\,000$ MPa, $\nu = 0.25$, plane stress
- Left grip ($x < 3$): $u_x = 0$, one point $u_y = 0$
- Right grip ($x > 47$): ramp to $u_x = 0.05$ mm in $2\cdot10^{-4}$ s, hold until $3.5\cdot10^{-4}$ s
- Strains from a linear fit in the centre $15 < x < 35$, $10 < y < 40$

</div>
<div>

**Files** (`assets/perilab/`)
- `make_plate.jl` – mesh and node sets
- `plate_ccm.yaml` – correspondence elastic
- `eval_plate.py` – $F$, $\varepsilon_{xx}$, $\varepsilon_{yy}$, $E_\text{eff}$, $\nu_\text{eff}$, noise

```text
julia make_plate.jl
julia -e 'using PeriLab; PeriLab.main("plate_ccm.yaml")'
python3 eval_plate.py plate.e plate_curve.csv
```

</div>
</div>

---

## Exercise 4 – Plate with correspondence in PeriLab

<div class="aufgabe">

a) Hand calculation: the innermost grip points are at $x = 2.5$ and $47.5$ mm. Compute $\varepsilon_{xx}$, $\varepsilon_{yy}$, $\sigma_{xx}$ and $F$.
b) Run `plate_ccm.yaml` and evaluate with `eval_plate.py`.
c) Compare $F$, $E_\text{eff}$ and $\nu_\text{eff}$ with a).

</div>

<div class="loesung">

a) $\varepsilon_{xx} = 0.05/45 = 1.111\cdot10^{-3}$, $\ \varepsilon_{yy} = -0.25\,\varepsilon_{xx} = -2.78\cdot10^{-4}$, $\ \sigma_{xx} = 77.8$ MPa, $\ F = 3889$ N

b) PeriLab 1.0.6: $F = 3906$ N, $\ E_\text{eff} = 70\,430$ MPa, $\ \nu_\text{eff} = 0.233$, noise 0.03 %

c) $F$ +0.4 %, $E$ +0.6 %, $\nu$ −7 % – correspondence reproduces the classical law closely: $\mathbf K$ uses the same sum as $\mathbf F$ (patch test).

</div>

---

## Exercise 5 – Convergence in 1D

<div class="aufgabe">

Run `python3 assets/study1d.py` (bar with $u_\text{ex} = \sin\pi x$, $m = 3$, $\delta \to 0$).

a) Read the errors of `CCM` and `BB (c kontinuierlich)` at $\delta = 0.15$ and $0.075$.
b) Compute the order $p = \log_2(e_{0.15}/e_{0.075})$.
c) Why does one model converge and the other not?

</div>

<div class="loesung">

a) CCM: $9.16\cdot10^{-2} \to 1.98\cdot10^{-2}$; BB with integral $c$: $0.257 \to 0.256$

b) CCM: $p = 2.2$ ≈ 2 as derived in Lecture 02. BB: $p \approx 0$.

c) CCM normalises with the **discrete** $K$ → consistent for every $m$. BB uses $c$ from the integral; the grid sum is $(m+1)/m$ = 1.33 × stiffer – the error stays (fix: discrete $c$, Seminar 07).

</div>

---

## Checklist

<div class="kasten">

- $\mathbf F$ in PD is a **weighted least-squares fit** over the horizon
- Exact for homogeneous deformation – for curved fields error $\propto \delta^2$
- Correspondence uses any classical material law
- Next, Seminar 04: what the average **cannot** see – zero-energy modes

</div>

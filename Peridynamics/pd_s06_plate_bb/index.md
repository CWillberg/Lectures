---
marp: true
theme: h2
header: 'Peridynamics – Seminar 06: Plate with Bond-based PD'
footer: ''
paginate: false
title: Peridynamics – Seminar 06
author: Christian Willberg
math: katex
---

## Seminar 06 – Plate in Tension: Bond-based PD

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s06_plate_bb/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Kontakt: christian.willberg@h2.de

---

<!-- paginate: true -->

## The model (used in Seminars 6–8)

<div class="columns">
<div>

- Plate $50 \times 50 \times 1$ mm, $\Delta x = 1$ mm, $\delta = 3.015$ mm, 2500 points
- Aluminium $E = 70\,000$ MPa, plane stress
- Left grip ($x < 3$): $u_x = 0$, one point $u_y = 0$
- Right grip ($x > 47$): ramp to $u_x = 0.05$ mm in $2\cdot10^{-4}$ s, hold until $3.5\cdot10^{-4}$ s
- Strains from a linear fit in the centre $15 < x < 35$, $10 < y < 40$

</div>
<div>

**Files** (`assets/perilab/`)
- `make_plate.jl` – mesh and node sets
- `plate_bb.yaml` – bond-based elastic
- `eval_plate.py` – $F$, $\varepsilon_{xx}$, $\varepsilon_{yy}$, $E_\text{eff}$, $\nu_\text{eff}$, noise

```text
julia make_plate.jl
julia -e 'using PeriLab; PeriLab.main("plate_bb.yaml")'
python3 eval_plate.py plate.e plate_curve.csv
```

</div>
</div>

---

## Exercise 1 – Micromodulus and hand calculation

<div class="aufgabe">

a) Compute the 2D micromodulus $c = \dfrac{9E}{\pi t \delta^3}$. PeriLab writes $c = \dfrac{12E}{\pi (1+\frac13)\delta^3}$ – the same?
b) The innermost grip points are at $x = 2.5$ and $47.5$ mm. Compute $\varepsilon_{xx}$, $\sigma_{xx}$ and $F$.
c) Compute $\varepsilon_{yy}$ for $\nu = 1/3$.

</div>

<div class="loesung">

a) $c = \dfrac{9 \cdot 70\,000}{\pi \cdot 1 \cdot 3.015^3} = 7317\ \text{N/mm}^6$; $\ \dfrac{12}{4/3} = 9$ ✓

b) $\varepsilon_{xx} = 0.05/45 = 1.111\cdot10^{-3}$, $\ \sigma_{xx} = 77.8$ MPa, $\ F = 77.8 \cdot 50 \cdot 1 = 3889$ N

c) $\varepsilon_{yy} = -\tfrac13 \cdot 1.111\cdot10^{-3} = -3.70\cdot10^{-4}$

</div>

---

## Exercise 2 – PeriLab and comparison

<div class="aufgabe">

a) Run `plate_bb.yaml` and evaluate with `eval_plate.py`.
b) Compare $F$, $E_\text{eff}$ and $\nu_\text{eff}$ with Exercise 1.
c) Use the result of Seminar 5 to explain the deviation.

</div>

<div class="loesung">

a) $F = 3994$ N, $\ \varepsilon_{xx} = 1.104\cdot10^{-3}$, $\ \varepsilon_{yy} = -3.41\cdot10^{-4}$

b) $F$: +2.7 %; $\ E_\text{eff} = 72\,360$ MPa (+3.4 %); $\ \nu_\text{eff} = 0.309$ (−7 %)

c) Quadrature error of the grid with $m = 3$: predicted $E/E_0 = 1.049$, $\nu = 0.318$ (Seminar 5). The wide plate has almost no surface effect, so the bulk error is visible.

</div>

---

## Exercise 3 – Change Poisson's ratio

<div class="aufgabe">

Set `Poisson's Ratio: 0.25` in `plate_bb.yaml` and run again.

a) Predict the result before you run it.
b) Compare $F$ and $\nu_\text{eff}$ with Exercise 2.
c) Why can the bond-based model not represent $\nu = 0.25$ in plane stress?

</div>

<div class="loesung">

a) & b) **Identical**: $F = 3994$ N, $\nu_\text{eff} = 0.309$. PeriLab computes $c$ from $E$ only (plane stress); $\nu$ is ignored.

c) Each bond force depends only on its **own** stretch (pair potential). This gives the Cauchy relation $C_{12} = C_{66}$, i.e. one independent constant: $\nu = 1/3$ (plane stress), $\nu = 1/4$ (plane strain, 3D).

</div>

---

## Exercise 4 – Where does bond-based PD fit?

<div class="aufgabe">

Which materials can you model with bond-based PD without a large error? Use $\nu$ of steel (0.30), aluminium (0.33), concrete (0.20), rubber (0.49), PMMA (0.37).

</div>

<div class="loesung">

- Plane stress ($\nu = 1/3$): aluminium ✓, steel and PMMA acceptable (±10 %)
- Concrete ($0.2$) and rubber ($0.49$): **not** possible – use ordinary state-based (Seminar 7) or correspondence (Seminar 8)
- Bond-based remains useful for brittle fracture studies where $\nu$ is of minor importance

</div>

<div class="merke">

Bond-based PD: simple, robust, cheap – but **one** elastic constant.

</div>

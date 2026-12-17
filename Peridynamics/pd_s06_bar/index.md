---
marp: true
theme: h2
header: 'Peridynamics – Seminar 06: Bar in Tension'
footer: ''
paginate: false
title: Peridynamics – Seminar 06
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 06 – Bar in Tension (Bond-based)

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s06_bar/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Formulas (Lecture 02)

<div class="columns">
<div>

<div class="eq">

$$s = \frac{|\boldsymbol{\xi}+\boldsymbol{\eta}| - |\boldsymbol{\xi}|}{|\boldsymbol{\xi}|} \;\xrightarrow{\text{1D}}\; \frac{\eta}{\xi}$$

$$f_{ij} = c\,\omega_{ij}\,s$$

</div>

- $\xi = x_j - x_i$, $\ \eta = u_j - u_i$
- $\omega_{ij}$: influence function, $\omega = 0$ → broken bond

</div>
<div>

<div class="eq">

$$c^{1\text{D}} = \frac{2E}{A\,\delta^2} \qquad c^{2\text{D}} = \frac{9E}{\pi\,t\,\delta^3}$$

</div>

- From energy equivalence $W_\text{PD} = \tfrac12 E\varepsilon^2$
- Bond-based: $\nu$ fixed ($\nu = 1/3$ in 2D plane stress)

</div>
</div>

---

## Exercise 1 – Stretch and bond force

<div class="aufgabe">

A bond between $x_i = 0$ and $x_j = 1$ m. After loading: $u_i = 0$, $u_j = 0.02$ m. $c = 2\cdot10^{11}\ \text{N/m}^6$, $\omega_{ij} = 1$.

a) Compute $\xi$, $\eta$ and the stretch $s$.
b) Compute the bond force density $f_{ij}$.
c) What does $f_{ij} > 0$ mean? What happens for $\omega_{ij} = 0$?

</div>

<div class="loesung">

a) $\xi = 1$ m, $\eta = 0.02$ m, $s = \eta/\xi = 0.02$ (2 %)
b) $f_{ij} = 2\cdot10^{11} \cdot 1 \cdot 0.02 = 4\cdot10^9\ \text{N/m}^6$ (force per volume squared)
c) Tension – the bond pulls the points together. $\omega_{ij} = 0$: $f_{ij} = 0$ for any stretch – the bond is broken.

</div>

---

## Exercise 2 – Micromodulus of a steel bar

<div class="aufgabe">

1D steel bar: $E = 210$ GPa, $A = 1\ \text{mm}^2$, horizon $\delta = 3$ mm.

a) Compute the micromodulus $c^{1\text{D}}$ in N/mm⁶.
b) A bond of length $2$ mm is stretched to $2.012$ mm. Compute $s$ and $f$.
c) How does $c$ change if $\delta$ is halved? Why must $c$ depend on $\delta$?

</div>

<div class="loesung">

a) $c = \dfrac{2 \cdot 210\,000}{1 \cdot 3^2} = 46\,667\ \text{N/mm}^6$
b) $s = 0.012/2 = 0.006$; $\ f = 46\,667 \cdot 0.006 = 280\ \text{N/mm}^6$
c) $c \propto 1/\delta^2$ → **4 ×** larger. Fewer and shorter bonds must carry the same stress – the macroscopic stiffness $E$ must stay the same.

</div>

---

## The model: strip in tension

<div class="columns">
<div>

- Strip $L \times H \times t = 100 \times 10 \times 1$ mm
- Aluminium: $E = 70\,000$ MPa, $\nu = 1/3$, $\rho = 2.7\cdot10^{-9}\ \text{t/mm}^3$
- $\Delta x = 1$ mm, $\delta = 3.015$ mm (1000 points)
- Block 1 ($x < 3$): $u_x = 0$
- Block 3 ($x > 97$): ramp to $u_x = 0.1$ mm in $3\cdot10^{-4}$ s, then hold until $6\cdot10^{-4}$ s
- Bond-based elastic, Verlet with damping

</div>
<div>

**Files** (`assets/perilab/`)
- `make_mesh.jl` – mesh, node sets (Seminar 2)
- `bar.yaml` – PeriLab input
- `eval_bar.py` – strain, force, $E_\text{eff}$, $\nu_\text{eff}$

```text
julia make_mesh.jl
julia -e 'using PeriLab; PeriLab.main("bar.yaml")'
python3 eval_bar.py bar.e bar_curve.csv 10
```

</div>
</div>

---

## Exercise 3 – Hand calculation

<div class="aufgabe">

The innermost constrained points are at $x = 2.5$ mm and $x = 97.5$ mm. End displacement $u = 0.1$ mm.

a) Compute strain $\varepsilon$, stress $\sigma$ and the reaction force $F$.
b) Compute the lateral contraction $\Delta H$ for $\nu = 1/3$.
c) Why is the free length $95$ mm and not $100$ mm?

</div>

<div class="loesung">

a) $\varepsilon = 0.1/95 = 1.053\cdot10^{-3}$, $\ \sigma = E\varepsilon = 73.7$ MPa, $\ F = \sigma H t = 737$ N
b) $\Delta H = -\nu\,\varepsilon\,H = -\tfrac13 \cdot 1.053\cdot10^{-3}\cdot 10 = -3.5\cdot10^{-3}$ mm
c) The three outer columns at each end are prescribed – the strain acts between $x = 2.5$ and $97.5$ mm.

</div>

---

## Exercise 4 – PeriLab and comparison

<div class="aufgabe">

a) Run `bar.yaml`. Read the reaction force at the end of the hold phase and the strain in the middle of the strip (`eval_bar.py`).
b) Compute $E_\text{eff} = F/(A\,\varepsilon)$ and $\nu_\text{eff}$. Compare with Exercise 3.
c) Name two reasons for the difference.

</div>

---

## Solution 4

<div class="loesung">

a) PeriLab at $t = 5.9\cdot10^{-4}$ s: $u = 0.100$ mm, $\ F = 724.5$ N, $\ \varepsilon_\text{mid} = 1.046\cdot10^{-3}$

b) $E_\text{eff} = \dfrac{724.5}{10 \cdot 1.046\cdot10^{-3}} = 69\,260$ MPa (**−1.1 %**), $\ \nu_\text{eff} = 0.351$ (+5 %)
Hand calculation: $F = 737$ N → PeriLab **−1.7 %**

c) – **Surface effect:** points within $\delta$ of the free edges $y = 0$, $y = 10$ miss bonds → softer.
– **Load introduction:** the clamped blocks also deform slightly, $\varepsilon_\text{mid} < 0.1/95$.
– **Bond-based:** $\nu$ is fixed – the input $\nu$ is not reproduced exactly.

</div>

<div class="merke">

Without the hold phase (end of ramp): $E_\text{eff} = 65\,900$ MPa – inertia, not material. Seminars 08 and 09 quantify both effects.

</div>

---

## Exercise 5 – Read the input file

<div class="aufgabe">

a) Which line sets the **horizon**, which the **load ramp**? What is $m$?
b) Why is `Poisson's Ratio` given although the model is bond-based?
c) How many neighbours does an interior point have?

</div>

<div class="loesung">

a) `Horizon: 3.015` (each block), `Value: "0.1*min(t/3.0e-4, 1.0)"` (BC_2); $m = 3.015$
b) PeriLab needs two elastic constants to compute the bulk modulus for $c$; bond-based itself is limited to $\nu = 1/3$ (2D) – the measured $\nu_\text{eff} = 0.35$ confirms this.
c) 28 (Lecture 04: $m = 3$); check with `Number of Neighbors` in ParaView.

</div>

---
marp: true
theme: h2
header: 'Peridynamics – Seminar 04: Zero-Energy Modes'
footer: ''
paginate: false
title: Peridynamics – Seminar 04
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 04 – Zero-Energy Modes and their Control

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s04_zero_energy/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Formulas (Lecture 02, Part 2)

<div class="columns">
<div>

<div class="eq">

$$\underline{\mathbf Y} = \mathbf F\,\boldsymbol\xi + \underline{\mathbf z}$$

$$\underline{\mathbf T}_\text{stab} = \underline{\mathbf T} + G_z\,\omega\,\mathbb C\,\mathbf K^{-1}\,\underline{\mathbf z}$$

</div>

1D:
$$z_{ij} = \eta_{ij} - (F_i - 1)\,\xi_{ij}, \qquad T^z_{ij} = \frac{G_z\,E\,\omega\,z_{ij}}{K_i}$$

</div>
<div>

- **Zero-energy mode:** non-rigid $\mathbf u$ with $\mathbf F = \mathbf I$ everywhere
- $\underline{\mathbf z}$: non-uniform part, invisible to $\mathbf F$
- Internal force: $\sum_j \bigl(T_{ij} - T_{ji}\bigr)\,V_j$
- PeriLab: `Zero Energy Control: "Global"` ($G_z = 1$)

</div>
</div>

---

## Exercise 1 – The sawtooth in 1D

<div class="aufgabe">

Chain with $\Delta x = 2$ mm, $V_j = 1$ mm³, $\omega = 1$. Point $i$ stays at $u = 0$, its direct neighbours move by $+a$, the next ones by $0$ (pattern $\dots, 0, a, 0, a, 0, \dots$).

a) $m = 1$ (neighbours at $\pm2$ mm): compute $K$, $N$ and $F_i$.
b) $m = 2$ (neighbours at $\pm2$ and $\pm4$ mm): compute $K$, $N$ and $F_i$.
c) Which force does correspondence produce? Which force would bond-based PD produce?
d) Why is this dangerous in a dynamic simulation?

</div>

---

## Solution 1

<div class="loesung">

a) $K = 8$; $\ Y_\pm = \pm2 + a$ → $N = (2+a)\,2 + (-2+a)(-2) = 8$ → $F_i = 1$

b) $K = 8 + 32 = 40$; the neighbours at $\pm4$ have $\eta = 0$: $N = 8 + 4\cdot4 + (-4)(-4) = 40$ → $F_i = 1$

c) Correspondence: $\sigma = 0$ → **no force**, for every $m$. Bond-based: the bonds to $i\pm1$ are stretched/compressed → restoring force.

d) Nothing stops the pattern: it is excited by impacts or point loads and grows as noise (**hourglassing**). In a static solver the stiffness matrix is singular.

</div>

<div class="merke">

The term $a\,\xi$ of the bond $+\xi$ cancels the term $a\,(-\xi)$ of the bond $-\xi$ – the average hides the pattern.

</div>

---

## Exercise 2 – Checkerboard in 2D

<div class="aufgabe">

Square grid, $\Delta x = 1$ mm, $V_j = 1$ mm³. Point $i$ at $\mathbf u = \mathbf 0$; its four direct neighbours $(\pm1, 0)$, $(0, \pm1)$ move by $\mathbf u = (a, a)$.

a) Show that $\mathbf N = \mathbf K$, i.e. $\mathbf F = \mathbf I$.
b) Add the four diagonal neighbours ($\delta = 1.5$ mm). They move like point $i$ (checkerboard). Is $\mathbf F$ still $\mathbf I$?
c) Compute the stretch of the four direct bonds (first order in $a$). Which net force would bond-based PD give?

</div>

---

## Solution 2

<div class="loesung">

a) $\mathbf N = \sum(\boldsymbol\xi + \boldsymbol\eta)\otimes\boldsymbol\xi = \mathbf K + (a, a)\otimes\sum\boldsymbol\xi = \mathbf K$, because $\sum\boldsymbol\xi = \mathbf 0$ for a symmetric neighbourhood.

b) Diagonal neighbours: $\boldsymbol\eta = \mathbf 0$ → they add the same to $\mathbf N$ and $\mathbf K$ → $\mathbf F = \mathbf I$.

c) $s \approx \boldsymbol\eta\cdot\boldsymbol\xi/|\boldsymbol\xi|^2$: bonds $(1,0)$, $(0,1)$: $s = +a$; bonds $(-1,0)$, $(0,-1)$: $s = -a$.
Forces $c\,s\,\mathbf e$: $(1,0)$: $c a\,(1,0)$; $(-1,0)$: $-c a\,(-1,0) = c a\,(1,0)$; likewise in $y$ → net $2ca\,(1, 1)\,V$: pulls $i$ **towards** its neighbours – restoring.

</div>

---

## Exercise 3 – Penalty control by hand

<div class="aufgabe">

1D chain, $\Delta x = 1$ mm, $A = 1$ mm², $V = 1$ mm³, $m = 1$, $E = 70\,000$ MPa. Sawtooth: $u_i = 0$, $u_{i\pm1} = a = 0.001$ mm, $u_{i\pm2} = 0$.

a) Compute $F_i$ and $F_{i+1}$.
b) Compute $z_{i,i+1}$ and $z_{i+1,i}$.
c) Compute the penalty force density on point $i$ with $G_z = 1$ ($K = 2$ mm⁵).
d) Compare with bond-based PD with discrete micromodulus $c = E/(A\,\Delta x^2)$.

</div>

---

## Solution 3

<div class="loesung">

a) $F_i = 1$ (Exercise 1); point $i+1$ sees $\eta = -a$ to both sides → $F_{i+1} = 1$

b) $z_{i,i+1} = \eta - 0 = +a$, $\ z_{i+1,i} = -a$

c) $T^z_{i,i+1} = E\,z/K = 70\,000 \cdot 0.001/2 = 35\ \text{N/mm}^6$, $\ T^z_{i+1,i} = -35\ \text{N/mm}^6$
Per bond: $(35 - (-35)) \cdot 1 = 70\ \text{N/mm}^3$; both bonds: $L_i = 140\ \text{N/mm}^3$ towards $+x$

d) $c = 70\,000\ \text{N/mm}^6$; per bond $f = c\,(a/\Delta x)\,V = 70\ \text{N/mm}^3$ → $140\ \text{N/mm}^3$ – **identical**.

</div>

<div class="merke">

With $m = 1$ and $G_z = 1$ the penalty restores the sawtooth exactly like the FE bar.

</div>

---

## Exercise 4 – PeriLab with and without control

<div class="aufgabe">

Plate from Seminar 03 (`assets/perilab/`).

a) Run `plate_ccm.yaml` (`Zero Energy Control: "Global"`) and `plate_ccm_nozec.yaml` (without).
b) Compare $F$, $E_\text{eff}$, $\nu_\text{eff}$ and the noise (rms deviation from the linear fit).
c) Plot $u_x$ along a horizontal line for both runs. Which pattern does the noise have?

</div>

---

## Solution 4

<div class="loesung">

| Model | $F$ [N] | $E_\text{eff}$ [MPa] | $\nu_\text{eff}$ | noise |
|---|---|---|---|---|
| CCM + control | 3906 | 70 430 (+0.6 %) | 0.233 | **0.03 %** |
| CCM, no control | 3778 | 71 360 | 0.252 | **3.0 %** |

c) Without control $u_x$ alternates along $x$: the **sawtooth** $(-1)^i$ of Exercise 1 (≈ 90 % of the local noise); $u_y$ is noisiest next to the grips.

</div>

<div class="merke">

Without control: 100 × more noise. Always run correspondence **with** zero-energy control.

</div>

---

## Exercise 5 – Compare the variants

<div class="aufgabe">

Run `python3 assets/study1d.py` and open `fig_stabilization.png` ($m = 3$).

a) Which variants have $\lambda > 0$ at $k\Delta x = \pi$ (sawtooth)?
b) The penalty curve lies below bond-based but above CCM for short waves. What does that mean for a crack tip?
c) Which variant would you use in PeriLab 1.0.6 and how do you check it?

</div>

---

## Solution 5

<div class="loesung">

a) Penalty ($\lambda\delta^2/E = 5.1$), bond-associated (2.6), 10 % BB (0.8), BB (8.0); CCM: 0.

b) Short waves (steep gradients) are stiffened by the penalty, but less than by bonds; at a crack tip the penalty adds stiffness that the classical law does not have → keep $G_z$ moderate.

c) `Zero Energy Control: "Global"` – it is the variant available. Check: run with and without, compare noise and $E_\text{eff}$ (Exercise 4).

</div>

---

## Checklist

<div class="kasten">

- Zero-energy mode: $\mathbf F = \mathbf I$, but $\mathbf u$ is not rigid – 1D sawtooth, 2D checkerboard
- Bond-wise models (BB, OSB) see these modes, the averaged $\mathbf F$ does not
- Penalty on $\underline{\mathbf z}$: cheap, passes the patch test, PeriLab `Global`
- Next, Seminar 05: energy-based models on the same plate
- Lecture 02, Part 3 for the energy-based formulations

</div>

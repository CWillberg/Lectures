---
marp: true
theme: h2
header: 'Peridynamics – Seminar 10: Critical Stretch'
footer: ''
paginate: false
title: Peridynamics – Seminar 10
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 10 – Damage I: Critical Stretch

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s10_damage_stretch/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Formulas (Lecture 03)

<div class="columns">
<div>

**Critical stretch** from $G_c$ (bond-based)

<div class="eq">

$$s_c^{3\text{D}} = \sqrt{\frac{5\,G_c}{9\,K\,\delta}} \qquad s_c^{2\text{D}} = \sqrt{\frac{4\pi\,G_c}{9\,E\,\delta}}$$

</div>

Bond breaks irreversibly: $\ s > s_c \Rightarrow \omega_{ij} = 0$

</div>
<div>

**Damage index**

<div class="eq">

$$\varphi_i = 1 - \frac{\sum_j \omega_{ij} V_j}{\sum_j V_j}$$

</div>

- $\varphi = 0$: intact, $\varphi \approx 0.4$–$0.5$: on a crack face
- Bond-based 3D: $\nu = 1/4$, $K = 2E/3$

</div>
</div>

---

## Exercise 1 – Does the bond break?

<div class="aufgabe">

Steel, 3D bond-based: $E = 210$ GPa, $G_c = 2.5$ N/mm, $\delta = 3$ mm. A bond is stretched by $s = 0.006$.

a) Compute $K$ and $s_c$.
b) Does the bond break?
c) How does $s_c$ change for $\delta = 1.5$ mm? What does this mean for a mesh study?

</div>

---

## Solution 1

<div class="loesung">

a) $K = \tfrac23 \cdot 210\,000 = 140\,000$ MPa; $\ s_c = \sqrt{\dfrac{5 \cdot 2.5}{9 \cdot 140\,000 \cdot 3}} = 1.82\cdot10^{-3}$

b) $s = 0.006 > s_c$ → **yes**, $\omega_{ij} = 0$ from now on.

c) $s_c \propto \delta^{-1/2}$: $\ s_c = 2.57\cdot10^{-3}$ (+41 %). $G_c$ is the material constant, $s_c$ must be recomputed for every $\delta$.

</div>

---

## Exercise 2 – PMMA plate in 2D

<div class="aufgabe">

PMMA, plane stress: $E = 3300$ MPa, $G_c = 0.35$ N/mm.

a) Compute $s_c$ for $\delta = 3.015$ mm and $\delta = 2.015$ mm.
b) Compare $s_c$ with the failure strain of a tensile test, $\varepsilon_f \approx 0.03$. Why is $s_c$ smaller?
c) A plate without a notch is stretched by $\varepsilon = 0.005$. Does it break?

</div>

---

## Solution 2

<div class="loesung">

a) $\delta = 3.015$: $s_c = \sqrt{\dfrac{4\pi\cdot0.35}{9\cdot3300\cdot3.015}} = 7.01\cdot10^{-3}$; $\ \delta = 2.015$: $8.57\cdot10^{-3}$

b) $s_c$ is calibrated against **crack growth** ($G_c$), not against the strength of a defect-free specimen.

c) No: uniform strain → all bonds have $s \le 0.005 < s_c$. PD needs a stress concentration or a stretch $> s_c$ everywhere.

</div>

---

## Exercise 3 – Damage index next to a crack

<div class="aufgabe">

Grid $\Delta x = 1$ mm, $\delta = 3.015$ mm (28 neighbours). A straight crack runs along $y = 25$, the points sit at $y = \dots, 23.5, 24.5, 25.5, \dots$

a) How many bonds of a point at $y = 24.5$ cross the crack? Compute $\varphi$.
b) The same for $y = 23.5$ and $y = 22.5$.
c) Why is $\varphi$ on the crack face below 0.5?

</div>

---

## Solution 3

<div class="loesung">

a) Neighbours with $\Delta y > 0$: 28 total, 6 with $\Delta y = 0$ → $(28-6)/2 = 11$ bonds cross → $\varphi = 11/28 = 0.393$

b) $y = 23.5$: $\Delta y \ge 2$: $\Delta y = 2$, $|\Delta x| \le 2$ (5) + $\Delta y = 3$, $\Delta x = 0$ (1) = 6 → $\varphi = 0.214$
$y = 22.5$: only $\Delta y = 3$, $\Delta x = 0$ → $\varphi = 1/28 = 0.036$

c) The bonds along the crack ($\Delta y = 0$) stay intact.

</div>

<div class="kasten">

**PeriLab** (`sent_energy.yaml`, pre-crack $a = 10$ mm, $t = 2.5\cdot10^{-5}$ s, point $x = 5.5$):
$\varphi = 0.3929,\ 0.2143,\ 0.0357$ at $y = 24.5,\ 23.5,\ 22.5$ – **exactly** 11, 6, 1 of 28 bonds.

</div>

---

## Exercise 4 – Critical stretch in PeriLab

<div class="aufgabe">

Run `sent_stretch.yaml` (SENT plate $50\times50$ mm, edge crack $a = 10$ mm, $s_c = 7.01\cdot10^{-3}$, opening $\pm0.15$ mm) and `sent_energy.yaml` (same, Critical Energy $G_c = 0.35$ N/mm).

a) Plot the damage field at the end. Where is the crack?
b) Estimate the far-field stretch at the end: $\varepsilon = 0.3/44$. Should bonds at the crack tip break?
c) Compare the two runs and find the reason.

</div>

---

## Solution 4

<div class="loesung">

a) `sent_stretch`: $\varphi = 0$ everywhere – not even the pre-crack forms, the force rises linearly to 1094 N. `sent_energy`: pre-crack forms, crack grows at $F_\text{max} = 435$ N straight through the plate.

b) $\varepsilon = 6.8\cdot10^{-3} \approx s_c$ already in the far field; at the tip $s \gg s_c$ → bonds **must** break.

c) PeriLab 1.0.6, `Critical_Stretch.jl`, line 66: `for jID in nneighbors[iID]` loops over **one number** (the last bond), not over `1:nneighbors[iID]`. Only one bond per point is checked.

</div>

<div class="merke">

Do not trust a result you cannot check by hand. A simple plausibility test (here: no damage at $s \gg s_c$) finds even errors in the code.

</div>

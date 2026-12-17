---
marp: true
theme: h2
header: 'Peridynamics – Seminar 12: Fracture Test vs. LEFM'
footer: ''
paginate: false
title: Peridynamics – Seminar 12
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 12 – Fracture Test: DCB vs. LEFM

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s12_fracture/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Double cantilever beam (DCB)

<div class="columns">
<div>

- Two arms, height $h = 10$ mm, $b = 1$ mm, length $L = 100$ mm
- Pre-crack $a = 30$ mm along $y = 0$
- Load points $x < 2$: $u_y = \pm u$, ramp to 1.5 mm in $2\cdot10^{-3}$ s
- Right end ($x > 97$) clamped
- PMMA, $G_c = 0.35$ N/mm, bond-based, `Critical Energy`

</div>
<div>

**Beam theory** (per arm, $I = bh^3/12$)

<div class="eq">

$$v = \frac{P a^3}{3EI}, \qquad G = \frac{P^2 a^2}{b\,E\,I}$$

</div>

Corrected: $a \to a + 0.67\,h$ (root rotation)

Files: `make_dcb.jl`, `dcb.yaml`, `eval_dcb.py`

</div>
</div>

---

## Exercise 1 – Hand calculation

<div class="aufgabe">

a) Compute $I$ and the critical load $P_c$ from $G = G_c$ (simple beam theory).
b) Compute the arm deflection $v_c$ at $P_c$.
c) Repeat with the corrected crack length $a + 0.67h$.
d) What happens to $P$ when the crack grows under displacement control?

</div>

<div class="loesung">

a) $I = 10^3/12 = 83.3\ \text{mm}^4$; $\ P_c = \sqrt{\dfrac{G_c\,b\,E\,I}{a^2}} = \sqrt{\dfrac{0.35 \cdot 3300 \cdot 83.3}{900}} = 10.3$ N

b) $v_c = \dfrac{10.3 \cdot 30^3}{3 \cdot 3300 \cdot 83.3} = 0.34$ mm

c) $a_\text{eff} = 36.7$ mm: $\ P_c = 8.5$ N, $\ v_c = 0.51$ mm

d) $P \propto a^{-2}$ at fixed $v$ → $P$ **drops** – stable crack growth.

</div>

---

## Exercise 2 – PeriLab

<div class="aufgabe">

Run `dcb.yaml` and evaluate with `eval_dcb.py`.

a) At which $u$ does the crack tip move? Compare with $v_c$.
b) Read the force at the start of the curve ($u \approx 0$). Estimate the inertial force $\rho\,c_w\,v\,A$ of the moving load points ($v = 750$ mm/s, $A = 10$ mm²).
c) Look at the damage field at the end. Where are the cracks?

</div>

---

## Solution 2

<div class="loesung">

a) Tip moves at $u \approx 0.68$ mm ($28.5 \to 29.5$ mm), $F_\text{max} = 27.8$ N at $u = 0.75$ mm – **1.3–2 ×** the beam-theory deflection.

b) $F(u \to 0) = 9.2$ N. $\ \rho c_w v A = 1.19\cdot10^{-9} \cdot 1.67\cdot10^{6} \cdot 750 \cdot 10 = 15$ N – same order: a large part of the force is **dynamic**.

c) The crack does **not** run along $y = 0$: it kinks at $x \approx 30$ mm into both arms ($|y| = 1.5 \dots 6.5$ mm). Also damage at the load points $x = 0.5$ mm.

</div>

<div class="hinweis">

The DCB has a large positive T-stress (bending of the arms) → straight mode I cracks are unstable. Real tests use side grooves.

</div>

---

## Exercise 3 – Improve the model

<div class="aufgabe">

Propose changes for each problem and explain how you would verify them:

a) Dynamic force contribution
b) Damage at the load points
c) Crack kinking into the arms
d) Comparison PD – LEFM

</div>

---

## Solution 3

<div class="loesung">

a) Slower ramp ($4T$, $8T$) until $F(u)$ no longer changes; damping only in the hold phase
b) No damage model in the load blocks (separate block, as in Lecture 03)
c) "Side groove": lower $G_c$ in a thin layer along $y = 0$ (interblock value), higher $G_c$ in the arms
d) Compare $G$ from the compliance $dC/da$ of the PD model with $G_c$ – independent of beam theory

</div>

---

## Summary

<div class="merke">

- A fracture test is only a good benchmark if the **specimen** behaves as assumed: quasi-static, crack on its plane, clean load introduction
- PD gives the crack path for free – including paths you did not want
- Use the comparison with LEFM to calibrate $G_c$ **and** to find model errors

</div>

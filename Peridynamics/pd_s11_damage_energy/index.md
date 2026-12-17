---
marp: true
theme: h2
header: 'Peridynamics – Seminar 11: Critical Energy'
footer: ''
paginate: false
title: Peridynamics – Seminar 11
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 11 – Damage II: Critical Energy and Loading Rate

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s11_damage_energy/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Formulas

<div class="columns">
<div>

**PeriLab `Critical Energy`** (2D)

<div class="eq">

$$w_{ij} > \frac{3\,G_c}{\pi\,\delta^3} \;\Rightarrow\; \omega_{ij} = 0$$

</div>

- $w_{ij}$: energy stored in bond $ij$
- `Critical Value` = $G_c$ directly
- Works for every material model (BB, OSB, correspondence)

</div>
<div>

**LEFM** (plane stress)

<div class="eq">

$$K_{Ic} = \sqrt{E\,G_c}, \qquad K_I = \sigma\sqrt{\pi a}\;f(a/W)$$

</div>

- Edge crack, $a/W = 0.2$: $f = 1.12$ (half-plane) … $1.37$ (SENT, free ends)
- Clamped grips lower $f$

</div>
</div>

---

## The model: SENT plate

<div class="columns">
<div>

- PMMA: $E = 3300$ MPa, $\nu = 1/3$, $\rho = 1.19\cdot10^{-9}$ t/mm³, $G_c = 0.35$ N/mm
- Plate $50 \times 50 \times 1$ mm, edge crack $a = 10$ mm at $y = 25$
- Grips ($y < 3$, $y > 47$): $u_y = \mp u$, $u_x = 0$
- Ramp to $u = 0.15$ mm in $10^{-3}$ s
- Pre-crack: blocks 2 / 5 with interblock $G_c \approx 0$

</div>
<div>

**Files** (`assets/perilab/`)
- `make_sent.jl` – mesh, blocks, node sets
- `sent.yaml` – slow loading
- `sent_fast.yaml` – $u = 0.3$ mm in $5\cdot10^{-5}$ s
- `eval_sent.py` – $F_\text{max}$, crack tip over time

</div>
</div>

---

## Exercise 1 – LEFM estimate

<div class="aufgabe">

a) Compute $K_{Ic}$ of PMMA.
b) Compute the critical far-field stress $\sigma_c$ and force $F_c = \sigma_c W t$ for $f = 1.12$ and $f = 1.37$.
c) The grips are $44$ mm apart. Which grip displacement $u$ (each side) belongs to $F_c$ without the crack?

</div>

<div class="loesung">

a) $K_{Ic} = \sqrt{3300 \cdot 0.35} = 34.0\ \text{MPa}\sqrt{\text{mm}}$ ($= 1.08\ \text{MPa}\sqrt{\text{m}}$)

b) $\sqrt{\pi \cdot 10} = 5.60$ → $\sigma_c = 5.4$ MPa ($f = 1.12$) … $4.4$ MPa ($f = 1.37$); $\ F_c = 270$ … $220$ N

c) $\varepsilon = \sigma/E = 1.6\cdot10^{-3}$ … $1.3\cdot10^{-3}$ → $u = \varepsilon \cdot 44/2 = 0.036$ … $0.029$ mm

</div>

---

## Exercise 2 – PeriLab, slow loading

<div class="aufgabe">

a) Run `sent.yaml` and evaluate with `eval_sent.py`. When does the crack start, where does it run?
b) Compare $F_\text{max}$ with Exercise 1.
c) Name reasons for the difference and how you would check each one.

</div>

<div class="loesung">

a) Pre-crack forms at once ($\varphi = 0.39$ on the faces). Crack starts at $u = 0.064$ mm, runs **straight** through the plate in $\approx 1.3\cdot10^{-4}$ s.

b) $F_\text{max} = 435$ N – **60–100 % above** LEFM.

c) $\delta/a = 0.3$ is not small (refine at fixed $m$); stiffness +5 % from the grid (Seminar 8); loading rate (run with $2T$); calibration of the energy criterion (compare with a DCB test, Seminar 12).

</div>

---

## Exercise 3 – Fast loading

<div class="aufgabe">

Run `sent_fast.yaml`: $u = 0.3$ mm in $5\cdot10^{-5}$ s.

a) Compute the grip velocity and the time a wave needs from grip to crack ($c_w = \sqrt{E/\rho}$).
b) Compare $F_\text{max}$ and the damage pattern with Exercise 2.
c) Which result is the material property?

</div>

---

## Solution 3

<div class="loesung">

a) $v = 0.3/5\cdot10^{-5} = 6000$ mm/s; $\ c_w = 1.67\cdot10^{6}$ mm/s, $\ 22\ \text{mm}/c_w = 1.3\cdot10^{-5}$ s – the load is applied in only 4 wave transits.

b) $F_\text{max} = 1229$ N (2.8 ×). Main crack plus **branches** from $(29, 9)$ to $(40, 16)$ and damage at the grip corners.

c) Neither alone: slow loading gives the quasi-static fracture load; fast loading shows dynamic effects (inertia, branching) that are physical for impact, but not for a static test.

</div>

---

## Summary

<div class="merke">

- Critical energy: `Critical Value` $= G_c$, independent of $\delta$ and of the material model
- Always compare the fracture load with LEFM – and find out **why** it differs
- Loading rate changes load, path and damage pattern: check with $2T$

</div>

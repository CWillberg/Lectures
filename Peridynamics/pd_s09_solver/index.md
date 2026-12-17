---
marp: true
theme: h2
header: 'Peridynamics – Seminar 09: Explicit Solver and Time Step'
footer: ''
paginate: false
title: Peridynamics – Seminar 09
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 09 – Explicit Solver, Waves and Time Step

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s09_solver/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Formulas (Lecture 04)

<div class="columns">
<div>

**Velocity Verlet**

<div class="eq">

$$\dot{\mathbf u}^{n+\frac12} = \dot{\mathbf u}^{n} + \tfrac{\Delta t}{2}\,\ddot{\mathbf u}^{n}$$

$$\mathbf u^{n+1} = \mathbf u^{n} + \Delta t\,\dot{\mathbf u}^{n+\frac12}$$

$$\ddot{\mathbf u}^{n+1} = \mathbf f(\mathbf u^{n+1})/\rho$$

</div>

</div>
<div>

**Stable time step** (Silling & Askari)

<div class="eq">

$$\Delta t_\text{crit} = \min_i \sqrt{\frac{2\rho}{\sum_j \dfrac{c\,V_j}{|\xi_{ij}|}}}$$

</div>

- PeriLab: $c = \dfrac{18K}{\pi\delta^4}$, $\ \Delta t = \text{SF}\cdot\Delta t_\text{crit}$
- Wave speed $c_w = \sqrt{E/\rho}$

</div>
</div>

---

## Exercise 1 – Time step by hand

<div class="aufgabe">

Strip from Seminar 6: $E = 70\,000$ MPa, $\nu = 1/3$ ($K = 70\,000$ MPa), $\rho = 2.7\cdot10^{-9}$ t/mm³, $\Delta x = 1$ mm, $V_j = 1$ mm³, $\delta = 3.015$ mm.

a) Compute $c_w$ and the "CFL" estimate $\Delta x / c_w$.
b) An interior point has 28 neighbours; $\sum_j 1/|\xi_{ij}| = 15.15\ \text{mm}^{-1}$. Compute $c$ and $\Delta t_\text{crit}$.
c) $T = 4\cdot10^{-5}$ s, SF $= 0.9$: how many time steps?

</div>

<div class="loesung">

a) $c_w = \sqrt{70\,000/2.7\cdot10^{-9}} = 5.09\cdot10^{6}$ mm/s; $\ \Delta x/c_w = 1.96\cdot10^{-7}$ s

b) $c = \dfrac{18\cdot70\,000}{\pi\cdot3.015^4} = 4844\ \text{N/mm}^6$; $\ \Delta t_\text{crit} = \sqrt{\dfrac{2\cdot2.7\cdot10^{-9}}{4844\cdot15.15}} = 2.71\cdot10^{-7}$ s

c) $\Delta t = 0.9\cdot2.71\cdot10^{-7} = 2.44\cdot10^{-7}$ s → $4\cdot10^{-5}/2.44\cdot10^{-7} \approx 164$ steps

</div>

---

## Exercise 2 – Check in PeriLab

<div class="aufgabe">

Run `wave.yaml`: the right block jumps to $u_x = 0.01$ mm at $t = 0$, no damping.

a) Read the number of steps from the log (`Number of steps`). Compare with Exercise 1.
b) Set `Safety Factor` to 1.5 and 2.5. What happens?
c) Why is the PeriLab estimate conservative?

</div>

---

## Solution 2

<div class="loesung">

a) PeriLab: **165 steps**, $\Delta t = 2.42\cdot10^{-7}$ s – matches the hand value within 1 %.

b) SF 1.5: 99 steps, still stable. SF 2.5: 60 steps, $|u|$ grows to $10^{7}$ mm after $10^{-5}$ s → **unstable**.

c) $\Delta t_\text{crit}$ is a lower bound (row sum, 3D micromodulus). The real limit lies between SF 1.5 and 2.5.

</div>

---

## Exercise 3 – Wave arrival

<div class="aufgabe">

a) The front starts at $x = 97$ mm. When does it reach the probe point $x = 50.5$ mm?
b) PeriLab: plot $u_x(t)$ at $(50.5,\,5.5)$ from `wave.e`. When does the point move?
c) Why does $u_x$ overshoot the end value 0.01 mm?

</div>

<div class="loesung">

a) $t = 46.5/5.09\cdot10^{6} = 9.1\cdot10^{-6}$ s

b) First motion $|u| > 10^{-6}$ mm at $9.2\cdot10^{-6}$ s; half amplitude at $1.36\cdot10^{-5}$ s; peak $0.0117$ mm at $1.8\cdot10^{-5}$ s.

c) No damping: the step contains all frequencies. PD is **dispersive** (short waves are slower) → the front is smeared and oscillates (≈ 17 % overshoot).

</div>

---

## Exercise 4 – Quasi-static loading

<div class="aufgabe">

Seminar 6: ramp to $u = 0.1$ mm in $T = 3\cdot10^{-4}$ s, then hold, damping 0.05.

a) How many wave transits $L/c_w$ fit into $T$?
b) Remove the hold: `"0.1*t/4.0e-4"`, `Final Time: 4.0e-4`. Compare $E_\text{eff}$ at the end.
c) Give a rule for the ramp time.

</div>

<div class="loesung">

a) $L/c_w = 100/5.09\cdot10^{6} = 1.96\cdot10^{-5}$ s → 15 transits

b) Ramp and hold: $F = 724.5$ N, $E_\text{eff} = 69\,260$ MPa (−1.1 %). Ramp only ($T = 4\cdot10^{-4}$ s, 20 transits): $F = 678.6$ N, $E_\text{eff} = 65\,900$ MPa (**−5.8 %**) – the difference is inertia.

c) $T \gtrsim 10\text{–}20\,L/c_w$, then hold until the force is constant; check with $2T$.

</div>

---

## Summary

<div class="merke">

- PeriLab 1.0.6 has only the explicit Verlet solver – statics = slow loading + damping + hold
- $\Delta t$ from the stable time step; SF $\le 1$ is safe, instability grows exponentially
- Check the solution: force constant in the hold phase, same result for $2T$

</div>

---
marp: true
theme: h2
header: 'Peridynamics – Seminar 13: Project Set-up'
footer: ''
paginate: false
title: Peridynamics – Seminar 13
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 13 – Project: Set-up and Plausibility

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s13_project/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Project topics

<div class="columns">
<div>

**Topic 1 – L-shape fracture**
- L-shaped plate, load on one leg
- Vary the **corner radius** $r$ (sharp, 2, 5, 10 mm)
- Compare **bond-based**, **ordinary state-based**, **correspondence**
- Result: failure load and crack path vs. $r$ and model

</div>
<div>

**Topic 2 – Anisotropic failure**
- Plate with notch, fibre angle $\theta = 0°, 30°, 45°, 60°, 90°$
- Different critical values along/across fibres
- Result: crack path angle and failure load vs. $\theta$
- Link to *Faserverbundwerkstoffe* ($R_\parallel$, $R_\perp$)

</div>
</div>

---

## Deliverables

<div class="kasten">

- Mesh script (`make_mesh.jl` or Python) – reproducible
- PeriLab input files (`*.yaml`) for all variants
- Exodus results of the final runs
- Report, max. 6 pages: model, parameters, convergence check, results, discussion
- Presentation in Seminar 14 (10 min + 5 min discussion)

</div>

<div class="hinweis">

Groups of two. The results must be reproducible from your files with PeriLab 1.0.6.

</div>

---

## Exercise 1 – Plan the model

<div class="aufgabe">

For your topic, fill in the planning sheet **before** you write any file:

a) Geometry and dimensions, thickness, plane stress or plane strain?
b) Material: $E$, $\nu$, $\rho$, $G_c$ – with source
c) Grid spacing $\Delta x$, horizon $\delta$, number of points and bonds
d) Load: which node sets, which ramp time $T$? Wave transit time $L/c_w$?
e) Expected result from a hand calculation (LEFM, notch factor, …)

</div>

---

## Solution 1 – Example L-shape

<div class="loesung">

a) Legs $100 \times 40$ mm, $t = 5$ mm, plane stress, corner radius $r = 0 \dots 10$ mm
b) PMMA: $E = 3300$ MPa, $\nu = 1/3$, $\rho = 1.19\cdot10^{-9}$ t/mm³, $G_c = 0.35$ N/mm
c) $\Delta x = 1$ mm, $\delta = 3.015$ mm; area $\approx 100\cdot40 + 60\cdot40 = 6400$ mm² → 6400 points, $\approx 28 \cdot 6400/2 \approx 90\,000$ bonds
d) Bottom leg clamped, upper leg end displaced; $c_w = \sqrt{3300/1.19\cdot10^{-9}} = 1.67\cdot10^{6}$ mm/s, $L/c_w = 6\cdot10^{-5}$ s → $T \ge 10\,L/c_w = 6\cdot10^{-4}$ s
e) Notch factor $K_t$ from tables for each $r$; sharp corner: crack starts at the corner

</div>

---

## Exercise 2 – Plausibility checks

<div class="aufgabe">

Before the final runs, check your model with the tests from Seminars 3–12:

a) Elastic: is the initial stiffness close to an FE or analytical estimate?
b) Static: is the kinetic energy small, does the result change with $T$?
c) Discretization: does the failure load change by more than 10 % for $\Delta x/2$?
d) Boundaries: does damage start at a loaded edge?

</div>

<div class="loesung">

a) Compare the slope of the force–displacement curve with $EA/L$ or an FE model – deviations > 10 % → check $\delta$, surface effect, BC layer
b) Run with $2T$: same peak force (± 5 %) → quasi-static
c) Halve $\Delta x$ with constant $m$ ($\delta$-convergence) – report both values
d) Damage at loaded edges is an artefact → no damage model in the load blocks (Lecture 03)

</div>

---

## Exercise 3 – First run and review

<div class="aufgabe">

a) Run the elastic model (no damage) and check (a) and (b) from Exercise 2.
b) Add the damage model, run, and plot force–displacement and the damage field.
c) Present your plan and the first curve in 3 minutes to the group.

</div>

<div class="merke">

Feedback in the seminar – changes to the model are cheaper now than in the week before the presentation.

</div>

---

## Timeline

| Week | Step |
|---|---|
| Seminar 13 | plan, mesh, elastic check, first damage run |
| +1 week | parameter study (radius or fibre angle), convergence check |
| +2 weeks | report, slides |
| Seminar 14 | presentation, discussion, submission |

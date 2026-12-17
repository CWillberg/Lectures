---
marp: true
theme: h2
header: 'Peridynamics – Seminar 14: Project Presentations'
footer: ''
paginate: false
title: Peridynamics – Seminar 14
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 14 – Project Presentations

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s14_presentation/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Format

<div class="columns">
<div>

**Presentation** (10 min + 5 min discussion)
1. Question and model (geometry, material, $\Delta x$, $\delta$)
2. Plausibility checks (elastic, quasi-static, convergence)
3. Results: force–displacement, crack paths, parameter study
4. Discussion: limits of the model, comparison with theory
5. Conclusion in **one** sentence

</div>
<div>

**Submission**
- Mesh script, YAML files, Exodus results
- Report (max. 6 pages)
- Slides as PDF

<div class="hinweis">

Every number on a slide must come from your submitted files.

</div>

</div>
</div>

---

## Assessment criteria

| Criterion | Weight |
|---|---|
| Model set-up and parameters justified | 20 % |
| Plausibility and convergence checks | 25 % |
| Results and parameter study | 25 % |
| Discussion (limits, comparison with theory) | 20 % |
| Presentation and reproducibility of the files | 10 % |

---

## Questions for the discussion

<div class="aufgabe">

Prepare short answers for your own project:

a) Which result changes most when you halve $\Delta x$? Why?
b) Would a classical FE model give the same crack path? What would it need?
c) Which parameter would you measure in a test to calibrate your model?

</div>

<div class="loesung">

a) Typically the failure load and the crack path near the start point – damage zone width ≈ $2\delta$, grid-direction bias (Lecture 03).
b) FE needs a crack criterion, a direction rule and remeshing/XFEM; the path is an input there, an output in PD.
c) $G_c$ (or $K_{Ic}$) from a fracture test (CT/DCB, Seminar 12) and $E$, $\nu$ from a tensile test.

</div>

---

## Wrap-up of the course

<div class="kasten">

- Nonlocal mechanics: integral equation, horizon $\delta$, valid across cracks
- Formulations: bond-based → ordinary state-based → correspondence
- Damage: bond breakage, $s_c$ or $w_c$ from $G_c$
- Numerics: $m \approx 3$, surface effect, explicit time step, quasi-static loading
- Always: **by hand → PeriLab → comparison**

</div>

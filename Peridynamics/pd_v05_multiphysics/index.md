---
marp: true
theme: h2
header: 'Peridynamics – Lecture 05: Extensions'
footer: ''
paginate: false
title: Peridynamics – Anisotropy, Thermal Coupling, Contact
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Peridynamics – Anisotropy, Thermal Coupling, Contact

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_v05_multiphysics/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Learning objectives

<div class="kasten">

- Model **anisotropic** materials (fibre composites) in PD
- Couple PD with **heat conduction** and thermal expansion
- Describe **contact** between bodies with short-range forces
- Know when to **couple PD with FEM**
- Select the matching PeriLab models for a project

</div>

---

## Anisotropy – two routes

<div class="columns">
<div>

**Bond-based / ordinary**
- Bond stiffness depends on direction: $c = c(\theta)$
- Fibre bonds (stiff) and matrix bonds (soft)
- Simple, but limited set of elastic constants

</div>
<div>

**Correspondence**
- Deformation gradient $\mathbf{F}$ → any classical law
- Anisotropic stiffness tensor $\mathbb{C}$, rotated by the fibre angle
- PeriLab: `Correspondence Elastic` with `Symmetry: anisotropic`, angles per point

</div>
</div>

<div class="merke">

Unidirectional ply: crack runs **parallel to the fibres** – the PD model must reproduce $R_\perp \ll R_\parallel$.

</div>

---

## Fracture of anisotropic materials

<div class="columns">
<div>

- Different critical values for fibre and matrix bonds
- Crack path depends on fibre angle $\theta$ and load
- Kinking towards fibre direction observed in experiments

</div>
<div>

**Project topic 2:** rotate the fibre angle $\theta = 0°\dots90°$ and record crack path and failure load.

<div class="hinweis">

Link to the lecture *Faserverbundwerkstoffe*: UD stiffness and strength $E_\parallel$, $E_\perp$, $R^+_\perp$.

</div>

</div>
</div>

---

## Thermal expansion

<div class="columns">
<div>

Mechanical stretch minus thermal stretch:

<div class="eq">

$$s_\text{mech} = s - \alpha\,\Delta T$$

</div>

- Free expansion: $s = \alpha\Delta T$ → no force
- Constrained: thermal stress, cracks under thermal shock
- PeriLab: `Thermal Expansion`

</div>
<div>

**Typical application**
- Thermal shock in ceramics
- Residual stresses in additive manufacturing
- Curing of composites

</div>
</div>

---

## Peridynamic heat conduction

<div class="eq">

$$\rho\,c_p\,\dot{T}_i = \sum_{j \in \mathcal{H}_i} \kappa_{ij}\,\frac{T_j - T_i}{|\boldsymbol{\xi}_{ij}|}\,V_j + q_i$$

</div>

<div class="columns">
<div>

- Same neighbourhood as mechanics
- Micro-conductivity $\kappa_{ij}$ calibrated against Fourier's law
- Broken bonds stop heat flow → crack acts as **insulator**

</div>
<div>

- PeriLab: `Thermal Flow`, `Heat Transfer` (to the environment)
- Explicit in time, stable step $\propto \Delta x^2$

</div>
</div>

---

## Contact

<div class="columns">
<div>

- Bonds only connect points of the **same** body
- Different bodies or crack faces may **penetrate**
- Short-range force: repulsion if distance $< d_c$

$$\mathbf{f}_\text{c} = \begin{cases} k\,\bigl(d_c - |\mathbf{y}_j-\mathbf{y}_i|\bigr)\,\mathbf{n} & |\mathbf{y}_j-\mathbf{y}_i| < d_c \\ \mathbf{0} & \text{else}\end{cases}$$

</div>
<div>

- Needed for impact, indentation, closing cracks
- Search in deformed configuration → extra cost
- PeriLab: contact model `Short Range`

</div>
</div>

---

## Coupling PD with FEM

<div class="columns">
<div>

**Why couple?**
- PD is expensive (many bonds)
- Cracks only in a small region
- FEM: efficient for the elastic bulk

</div>
<div>

**How?**
- PD region around the crack, FEM elsewhere
- Overlap or interface zone with blending
- Same mesh: PeriLab can run FE elements (`FEM:` block) next to PD points

</div>
</div>

<div class="merke">

Coupling introduces **ghost forces** at the interface – check with a homogeneous patch test.

</div>

---

## Plasticity and other material models

| Model | PeriLab name | Typical use |
|---|---|---|
| Bond-based elastic | `Bond-based Elastic` | brittle, $\nu$ fixed |
| Ordinary state-based | `PD Solid Elastic` | isotropic, any $\nu$ |
| Correspondence elastic | `Correspondence Elastic` | anisotropic, classical laws |
| Correspondence plastic | `Correspondence Plastic` | metals, von Mises |
| Thermal | `Thermal Expansion`, `Thermal Flow` | thermo-mechanics |

---

## Summary

<div class="kasten">

- Anisotropy: directional bond stiffness or correspondence with rotated $\mathbb{C}$
- Thermal: $s_\text{mech} = s - \alpha\Delta T$, nonlocal heat conduction
- Contact: short-range repulsion between non-bonded points
- PD–FEM coupling: PD only where cracks are expected

</div>

**Projects (Seminars 13–14):** L-shape fracture or anisotropic failure – select models from this lecture.

---
marp: true
theme: h2
header: 'Peridynamics – Seminar 01: Setup and First Run'
footer: ''
paginate: false
title: Peridynamics – Seminar 01
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 01 – Setup and First Run

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s01_setup/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## How the seminars work

<div class="columns">
<div>

**Every seminar: three steps**
1. **By hand** – a small calculation you can check
2. **PeriLab** – the same model on the computer
3. **Comparison** – hand result, analytical solution or FEM

</div>
<div>

**One model grows over the semester**
bar (1D) → plate (2D) → plate with crack → fracture specimen → project

<div class="hinweis">

You write mesh, node sets and YAML yourself. Templates: `assets/perilab/` of each seminar.

</div>

</div>
</div>

---

## Installation

<div class="columns">
<div>

1. Install Julia with **juliaup**: [julialang.org/downloads](https://julialang.org/downloads/)
2. Start `julia`, then

```julia
using Pkg
Pkg.add(name="PeriLab", version="1.0.6")
```

3. Install [ParaView](https://www.paraview.org) for post-processing

</div>
<div>

<div class="merke">

Use the **same PeriLab version** as in the seminar (1.0.6). Model names in the YAML change between versions.

</div>

Test:

```julia
using PeriLab
PeriLab.get_examples()   # copies ./examples
```

</div>
</div>

---

## Exercise 1 – Read a PeriLab input file

<div class="aufgabe">

Open `examples/Dogbone/Dogbone.yaml`.

a) Which section defines **geometry and points**, which the **material**, which the **loading**, which the **time integration**?
b) How many blocks exist? Which block may be **damaged** – and why only this one?
c) Which **material model** and which **damage model** are used?
d) What is the prescribed displacement of `Node Set 2` at the **final time**?

</div>

---

## Solution 1

<div class="loesung">

a) `Discretization` → points, mesh file, node sets · `Physics` → material and damage models · `Boundary Conditions` → loading · `Solver` → time, Verlet, damping · `Outputs` → result files

b) Five blocks (`block_1` … `block_5`). Only `block_3` has `Damage Model: Damage` – the gauge section. The clamped and loaded ends must not crack at the boundary.

c) `PD Solid Elastic` (ordinary state-based, plane stress) with `Critical Energy` damage.

d) `Value: 0.5*t` with `Final Time: 1e-7` → $u = 0.5 \cdot 10^{-7} = 5\cdot 10^{-8}$ (length unit of the mesh).

</div>

---

## Exercise 2 – First run

<div class="aufgabe">

a) Run the dogbone model:

```julia
using PeriLab
PeriLab.main("examples/Dogbone/Dogbone.yaml")
```

b) Which files are written? Open the Exodus file in ParaView.
c) Colour by **Displacements** (X) at the last output step. Where does the specimen move?
d) Show **Number of Neighbors**. Why is it not the same for all points?

</div>

---

## Solution 2

<div class="loesung">

a) The first run takes a few minutes (compilation); later runs ≈ 1 min.

b) `Dogbone_Output.e` (Exodus, field data), `Dogbone_Output.csv` (global values from `Compute Class Parameters`), `Dogbone.log`.

c) Last step $t = 9.4\cdot10^{-8}$: $u_x^\text{max} = 4.7\cdot10^{-8}$ $(= 0.5\,t)$. Only points with $x \ge 12.1$ move – the rest of the specimen is still at rest.

d) 10 to 54 neighbours: the mesh is irregular (different spacing in the clamps and the gauge section), and points at the boundary miss neighbours.

</div>

---

## Exercise 3 – Predict, then run

<div class="aufgabe">

Copy to `Dogbone_mod.yaml` and set `Young's Modulus: 1.4e+6` (doubled).

a) Predict: how do the maximum forces change?
b) Run and compare `Forces` (X) at the last step. Explain the result.
c) Estimate the wave speed $c_w = \sqrt{E/\rho}$ ($E = 7\cdot10^{5}$, $\rho = 1.4\cdot10^{-8}$) and the time a wave needs for the length $L = 12.9$.

</div>

---

## Solution 3

<div class="loesung">

a) Static expectation: forces double (displacement control, linear elastic).

b) PeriLab: $|F_x|^\text{max} = 5.68\cdot10^{-3}$ → $5.61\cdot10^{-3}$ – **almost unchanged**. The load is applied faster than a wave can cross the specimen: the response is **dynamic**, not static.

c) $c_w = \sqrt{7\cdot10^{5}/1.4\cdot10^{-8}} = 7.1\cdot10^{6}$, $\ t_L = L/c_w = 1.8\cdot10^{-6}$ ≈ 19 × the final time $10^{-7}$. In $9.4\cdot10^{-8}$ the wave travels $0.67$ (+ horizon $0.3$) – exactly the moving zone from Exercise 2c.

</div>

<div class="merke">

Quasi-static results need a load time of at least ≈ 10 transit times – topic of Seminar 9.

</div>

---

## Checklist for next week

- PeriLab 1.0.6 and ParaView work on your laptop
- You can name the five main sections of a PeriLab YAML
- You can open an Exodus file and read values at a given time step

**Seminar 02:** write your own point cloud and node sets.

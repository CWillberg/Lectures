---
marp: true
theme: h2
header: 'Peridynamics – Seminar 02: Mesh and Input'
footer: ''
paginate: false
title: Peridynamics – Seminar 02
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Seminar 02 – Mesh and Input

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_s02_mesh/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Recap (Lecture 04)

<div class="columns">
<div>

<div class="eq">

$$\mathcal{H}_i = \{\, j : |\mathbf{x}_j - \mathbf{x}_i| \le \delta \,\}$$

</div>

- Point $i$: position $\mathbf{x}_i$, volume $V_i$, block id
- 2D: $V_i = \Delta x^2 \cdot t$
- $m = \delta/\Delta x$, standard $\delta = 3.015\,\Delta x$

</div>
<div>

**PeriLab text mesh**

```text
header: x y block_id volume
0.5 0.5 1 1.0
1.5 0.5 1 1.0
```

**Node set file**

```text
header: global_id
1
6
```

Files: `assets/perilab/` (`pdmesh.jl`, `make_mesh.jl`, `grid5.yaml`, `read_exodus.py`)

</div>
</div>

---

## Exercise 1 – Grid by hand

<div class="aufgabe">

A square plate $5 \times 5$ mm, thickness $t = 1$ mm, is discretized with $\Delta x = 1$ mm (cell centres).

a) Give the coordinates of the first and last point and the volume of one point. Check: sum of all volumes.
b) Horizon $\delta = 1.5$ mm: number of neighbours of a **corner**, an **edge** and an **interior** point. Total number of bonds?
c) Horizon $\delta = 2.015$ mm: neighbours of the **centre** point and of a **corner** point.
d) Why $\delta = 2.015$ mm and not exactly $2$ mm?

</div>

---

## Solution 1

<div class="loesung">

a) First point $(0.5;\,0.5)$, last $(4.5;\,4.5)$; $V = 1 \cdot 1 \cdot 1 = 1\ \text{mm}^3$; $\ \sum V = 25\ \text{mm}^3 = 5 \cdot 5 \cdot 1$ ✓

b) Distances $1$ and $\sqrt{2} = 1.41$ are inside, $2$ is outside:
corner **3**, edge **5**, interior **8**.
Sum over all points: $4\cdot3 + 12\cdot5 + 9\cdot8 = 144$ → $144/2 = $ **72 bonds** (each bond counted from both ends).

c) Additionally distance $2$ (but not $\sqrt{5} = 2.24$): centre $4 + 4 + 4 =$ **12**, corner $2 + 1 + 2 =$ **5**.

d) Distances equal to $\delta$ are compared in floating-point arithmetic. A tiny round-off error can drop a neighbour; $3.015\,\Delta x$ or $2.015\,\Delta x$ keeps the count stable.

</div>

---

## Exercise 2 – Write the mesh yourself

<div class="aufgabe">

a) Complete `make_mesh.jl`: create the $5\times5$ grid with `grid2d`, write `grid5.txt`, node set `ns_left.txt` (column $x = 0.5$) and `ns_right.txt` (column $x = 4.5$).
b) How many ids does each node set contain? Which ids?
c) Run `grid5.yaml` (horizon 1.5) and output `Number of Neighbors`. Compare with Exercise 1b.
d) Change the horizon to 2.015 and compare with 1c.

</div>

```julia
include("pdmesh.jl")
pts = grid2d(5.0, 5.0, 1.0)            # Lx, Ly, dx  (t = 1)
write_mesh("grid5.txt", pts)
write_nodeset("ns_left.txt",  pts, p -> p.x < 1.0)
```

---

## Solution 2

<div class="loesung">

b) 5 ids each. Points are numbered row by row: left column $1, 6, 11, 16, 21$; right column $5, 10, 15, 20, 25$.

c) PeriLab, $\delta = 1.5$:

| row | | | | | |
|---|---|---|---|---|---|
| $y = 4.5$ | 3 | 5 | 5 | 5 | 3 |
| $y = 2.5$ | 5 | 8 | 8 | 8 | 5 |
| $y = 0.5$ | 3 | 5 | 5 | 5 | 3 |

identical to the hand count.

d) $\delta = 2.015$: centre **12**, corners **5**, edge centres 8 – identical to 1c.

</div>

---

## Exercise 3 – Block ids and node sets

<div class="aufgabe">

For Seminar 6 you need a strip $100 \times 10$ mm, $\Delta x = 1$ mm, with three blocks:
block 1: $x < 3$ mm (clamp), block 3: $x > 97$ mm (load), block 2: rest.

a) How many points does each block contain?
b) Write the `block` function for `grid2d` and the two node sets.
c) Why is the loaded region **three** points wide and not one?

</div>

---

## Solution 3

<div class="loesung">

a) $100 \cdot 10 = 1000$ points: block 1: $3 \cdot 10 = 30$, block 3: $30$, block 2: $940$.

b)

```julia
pts = grid2d(100.0, 10.0, 1.0;
             block = (x, y) -> x < 3 ? 1 : (x > 97 ? 3 : 2))
write_nodeset("ns_left.txt",  pts, p -> p.x < 3)
write_nodeset("ns_right.txt", pts, p -> p.x > 97)
```

c) A point interacts with all points within $\delta \approx 3\,\Delta x$. A boundary condition on a single row acts like a point load and creates artificial local deformation. Rule: apply BCs on a layer of thickness $\approx \delta$.

</div>

---

## Checklist

- You can write a text mesh and node sets with a script
- You can predict the number of neighbours for a given $\delta/\Delta x$
- You know why BCs are applied on a layer of thickness $\delta$

**Seminar 03:** correspondence – deformation gradient by hand, then the plate in PeriLab.

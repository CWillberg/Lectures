---
marp: true
header: 'Engineering Mechanics - Seminar 10: Internal Forces I'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# Internal Forces I
## Engineering Mechanics - Seminar 10
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_10/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---

## Overview

- Three internal reactions at any cut through a beam: normal force $N$, shear force $V$, bending moment $M$
- Sign convention: tension, "clockwise shear", sagging
- How to compute and sketch $V(x)$ and $M(x)$ along a beam
- Three worked examples: a point load, a cantilever, a full uniform load - the three basic diagram shapes

---

# Theory

---

## Internal forces: cutting the beam

Every beam carries loads *through itself* by developing internal forces at every cross-section. Cut the beam anywhere and ask: what must the material transmit across that cut to keep both halves in equilibrium?

- **Normal force $N$** - along the beam axis (tension/compression)
- **Shear force $V$** - perpendicular to the axis
- **Bending moment $M$** - resists rotation of the cut faces

All three are found the same way as every free-body diagram so far: isolate one side, apply $\sum F_x=0,\sum F_y=0,\sum M=0$.

---

## Sign convention

![bg right fit](./assets/em_s09_concept.png)

- Positive $N$: **tension** - the two cut faces pulled apart
- Positive $V$: would **rotate** a thin slice at the cut **clockwise**
- Positive $M$: **sagging** - the beam curves like a smile, bottom fibre in tension

This seminar only needs $V(x)$ and $M(x)$ - no axial load acts in any example, so $N\equiv0$ throughout.

---

## Procedure for $V(x)$ and $M(x)$

1. Find the support reactions (whole beam)
2. Cut at a variable position $x$ within each load region (at most 3 regions per problem here)
3. Take **one** side (whichever has fewer forces) as a free body
4. $V(x)=$ net transverse force on that side; $M(x)=$ net moment of that side's forces about the cut
5. Plot $V(x)$ and $M(x)$ along the full length - $M$ is extremal wherever $V=0$ (or changes sign)

---

# Exercise 10.1

Beam $AB$ ($L=6\ \text{m}$): pin at $A$, roller at $B$. $P=1200\ \text{N}$ at $2\ \text{m}$ from $A$.

**Find** $V(x)$ and $M(x)$, and sketch both diagrams.

![bg right fit](./assets/em_s09_ex1_problem.png)

---

## Solution 10.1 - reactions and cuts

![bg right fit](./assets/em_s09_ex1_fbd.png)

$$\begin{aligned}
& \sum M_B = -A_y\cdot6+P\cdot4=0 \\
&\quad \Rightarrow\ A_y=800\ \text{N}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = A_y+B_y-P=0 \\
&\quad \Rightarrow\ B_y=400\ \text{N}
\end{aligned}$$

Left part at each cut:

$$\begin{aligned}
0\le x<2: &\quad V=A_y=800\ \text{N} \\
&\quad M(x)=A_y\,x \\[4pt]
2<x\le6: &\quad V=A_y-P=-400\ \text{N} \\
&\quad M(x)=A_y\,x-P(x-2)
\end{aligned}$$

---

## Solution 10.1 - diagrams

![bg right fit](./assets/em_s09_ex1_solution.png)

$M$ is **linear** on each side, peaking at the load: $M(2)=1600\ \text{N}\!\cdot\!\text{m}$.

$V$ **jumps** by $-P$ exactly where the point load acts - a general rule.

---

# Exercise 10.2

Cantilever $AB$ ($L=3\ \text{m}$): fixed at $A$, free at $B$, $P=900\ \text{N}$ at the tip.

**Find** $V(x)$ and $M(x)$.

![bg right fit](./assets/em_s09_ex2_problem.png)

---

## Solution 10.2

![bg right fit](./assets/em_s09_ex2_fbd.png)

For a cantilever, cut from the **free end** - that side never needs the (unknown) reactions. Measuring $\xi$ from the tip, positive $V$ and $M$ on the **left** face of the right part:

$$\begin{aligned}
& \sum F_y = V-P=0 \\
&\quad \Rightarrow\ V=P=900\ \text{N}
\end{aligned}$$
$$\begin{aligned}
& \sum M_{\text{cut}} = -M-P\,\xi=0 \\
&\quad \Rightarrow\ M(\xi)=-P\,\xi \\
&\quad M(L)=-2700\ \text{N}\!\cdot\!\text{m}
\end{aligned}$$

---

## Solution 10.2 - diagrams

$M$ is **negative throughout** - hogging (top fibre in tension), the opposite of Exercise 10.1's sagging. $V$ is constant, $M$ is linear - just like a point-load region, but with no second region to switch to.

![bg right fit](./assets/em_s09_ex2_solution.png)

---

# Exercise 10.3

Beam $AB$ ($L=4\ \text{m}$): pin at $A$, roller at $B$, $q=500\ \text{N/m}$ over the whole span.

**Find** $V(x)$ and $M(x)$.

![bg right fit](./assets/em_s09_ex3_problem.png)

---

## Solution 10.3 - cut at $x$

![bg right fit](./assets/em_s09_ex3_fbd.png)

By symmetry, $A_y=B_y=q L/2=1000\ \text{N}$. Left part of length $x$, load $q\,x$ at $x/2$:

$$\sum F_y = A_y-q\,x-V=0$$
$$\Rightarrow\ V(x)=1000-500x$$
$$\sum M_{\text{cut}} = -A_y\,x+q\,x\cdot\tfrac{x}{2}+M=0$$
$$\Rightarrow\ M(x)=1000x-250x^2$$

---

## Solution 10.3 - diagrams

![bg right fit](./assets/em_s09_ex3_solution.png)

Unlike the point-load case, $q$ is distributed: $V$ is now **linear**, not constant, and $M$ is **parabolic**, not piecewise-straight.

$M$ is maximal at $x=2\ \text{m}$ (where $V=0$): $M(2)=1000\ \text{N}\!\cdot\!\text{m}$.

---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

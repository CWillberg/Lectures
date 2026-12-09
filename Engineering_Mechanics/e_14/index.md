---
marp: true
header: 'Engineering Mechanics - Seminar 14: Review'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# Review - Theory and Practice
## Engineering Mechanics - Seminar 14
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_14/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---

## Overview

- **Theory:** the key ideas of the whole course on five slides
- **Practice:** five exam-type exercises, one per topic, with solutions
  - concurrent forces - truss - beam with hinge - internal forces - bending stress
- Work on each exercise first, then compare with the solution

<!--
Timing (90 min): 20 min theory review, 5 x 12 min exercises, 10 min questions.
-->

---

# Theory

---

## 1 Forces, supports, equilibrium

**Equilibrium** of a rigid body in the plane - three equations:

$$\sum F_x = 0 \qquad \sum F_y = 0 \qquad \sum M_P = 0$$

| Support | Reactions |
|---|---|
| roller (Loslager) | 1: force perpendicular to the support |
| pin (Festlager) | 2: $A_x$, $A_y$ |
| fixed (Einspannung) | 3: $A_x$, $A_y$, $M_A$ |

- Concurrent forces (all through one point): only $\sum F_x = 0$, $\sum F_y = 0$
- Always start with the **free-body diagram**; choose the moment point where unknowns meet

---

## 2 Trusses

- Members carry only **axial forces** $S_i$ - assume **tension**, a negative result means compression
- Statically determinate: $m + r = 2j$ (members + reactions = 2 × joints)
- **Method of joints:** start at a joint with at most two unknown members
- **Method of sections:** cut through at most three members; a moment about the intersection of two of them gives the third directly
- **Zero-force members:** unloaded joint with two non-collinear members, or with three members of which two are collinear

---

## 3 Beams with hinges

- A hinge transmits **forces** $G_x$, $G_y$ but **no moment**: $M_G = 0$
- Cut at the hinge → two free bodies; on the second body $G_x$, $G_y$ act in the **opposite** direction
- Start with the segment that has **only three** unknowns (usually the one without the fixed support)
- One extra equation per hinge: the structure stays statically determinate

---

## 4 Internal forces

- A new **region** starts at every point load, support, hinge and at the start/end of a distributed load
- Region $i$: coordinate $x_i$ from its left border, $0 \le x_i \le l_i$
- Cut at $x_i$, left part with $N$, $V$, $M$ positive: $\sum F_x = 0 \Rightarrow N$, $\sum F_y = 0 \Rightarrow V$, $\sum M_S = 0 \Rightarrow M$

<div class="merke">

Point load → jump in $V$, kink in $M$ · no load → $V$ constant, $M$ linear · uniform $q$ → $V$ linear, $M$ parabolic · $M$ extremal where $V = 0$ · $M = 0$ at a free end and at a hinge

</div>

---

## 5 Cross-section and bending stress

- Second moment of area: rectangle $\dfrac{b h^3}{12}$, circle $\dfrac{\pi d^4}{64}$
- Composite sections: centroid $z_S = \dfrac{\sum A_i z_i}{\sum A_i}$, Steiner $I_y = \sum \left(I_i + A_i a_i^2\right)$
- Bending stress, linear over the height, zero at the neutral axis:

$$\sigma(z) = \frac{M}{I_y}\,z \qquad \sigma_{max} = \frac{|M|_{max}}{W_y} \qquad W_y = \frac{I_y}{z_{max}}$$

- Design: $W_{y,req} = |M|_{max} / \sigma_{allow}$; with normal force: $\sigma = N/A + M z / I_y$

---

# Practice

---

# Exercise 14.1

![bg right fit](./assets/em_s14_ex1.png)

A lamp ($G = 500\ \text{N}$) hangs from two cables. Cable 1 makes $30^\circ$, cable 2 makes $45^\circ$ with the horizontal.

**Find** the cable forces $S_1$ and $S_2$.

---

## Solution 14.1

![bg right fit](./assets/em_s14_ex1_fbd.png)

Free body: the ring - a concurrent force system.

$$\sum F_x = -S_1\cos30^\circ + S_2\cos45^\circ = 0$$

$$\sum F_y = S_1\sin30^\circ + S_2\sin45^\circ - G = 0$$

From the first: $S_1 = 0.816\,S_2$, inserted:

$$\begin{aligned}
& (0.408 + 0.707)\,S_2 = 500\ \text{N} \\
&\quad \Rightarrow\ S_2 = 448\ \text{N},\ \ S_1 = 366\ \text{N}
\end{aligned}$$

---

# Exercise 14.2

![bg right fit](./assets/em_s14_ex2.png)

Triangular truss: pin at $A$, roller at $B$, span $4\ \text{m}$, height $2\ \text{m}$, $F = 10\ \text{kN}$ at $C$.

**Find**
a) the support reactions
b) the member forces $S_1$, $S_2$, $S_3$ (tension or compression?)

---

## Solution 14.2

![bg right fit](./assets/em_s14_ex2_fbd.png)

Whole truss, symmetric: $A_x = 0$, $\ A_y = B_y = 5\ \text{kN}$

Joint $A$ ($S_1$ at $45^\circ$):

$$\begin{aligned}
& \sum F_y = A_y + S_1\sin45^\circ = 0 \\
&\quad \Rightarrow\ S_1 = -7.07\ \text{kN}\ \ \text{(C)}
\end{aligned}$$

$$\begin{aligned}
& \sum F_x = S_1\cos45^\circ + S_3 = 0 \\
&\quad \Rightarrow\ S_3 = +5\ \text{kN}\ \ \text{(T)}
\end{aligned}$$

Symmetry: $S_2 = S_1 = -7.07\ \text{kN}$ (C)

---

# Exercise 14.3

![bg right fit](./assets/em_s14_ex3.png)

Beam with hinge $G$: fixed at $A$, hinge $3\ \text{m}$ from $A$, roller at $B$ ($5\ \text{m}$ from $A$). $F = 6\ \text{kN}$ at $4\ \text{m}$ from $A$.

**Find**
a) the hinge forces
b) the reactions at $A$ and $B$

---

## Solution 14.3 - segment GB

![bg right fit](./assets/em_s14_ex3_gb.png)

Segment $GB$ has three unknowns - start here:

$$\sum F_x = G_x = 0$$

$$\begin{aligned}
& \sum M_G = B_y\cdot2 - F\cdot1 = 0 \\
&\quad \Rightarrow\ B_y = 3\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = G_y + B_y - F = 0 \\
&\quad \Rightarrow\ G_y = 3\ \text{kN}
\end{aligned}$$

---

## Solution 14.3 - segment AG

![bg right fit](./assets/em_s14_ex3_ag.png)

$G_y = 3\ \text{kN}$ now acts **downwards** on segment $AG$; $A_x = 0$

$$\begin{aligned}
& \sum F_y = A_y - G_y = 0 \\
&\quad \Rightarrow\ A_y = 3\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_A = M_A - G_y\cdot3 = 0 \\
&\quad \Rightarrow\ M_A = 9\ \text{kNm}
\end{aligned}$$

---

# Exercise 14.4

![bg right fit](./assets/em_s14_ex4_problem.png)

Beam with overhang: pin at $A$, roller at $B$ ($4\ \text{m}$ from $A$), free end $2\ \text{m}$ beyond $B$. Uniform load $q = 2\ \text{kN/m}$ over the whole length.

**Find**
a) the support reactions
b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in both regions and the diagrams
c) the largest field moment and the moment at $B$

---

## Solution 14.4 - support reactions

![bg right fit](./assets/em_s14_ex4_fbd.png)

Whole beam (forces in kN, lengths in m):

$$\sum F_x = A_x = 0 \;\Rightarrow\; A_x = 0\,\text{kN}$$

$$\begin{aligned}
& \sum M_A = B_y\cdot4 - q\cdot6\cdot3 = 0 \\
&\quad \Rightarrow\ B_y = 9\,\text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - q\cdot6 = 0 \\
&\quad \Rightarrow\ A_y = 3\,\text{kN}
\end{aligned}$$

---

## Solution 14.4 - region 1

![bg right fit](./assets/em_s14_ex4_cut1.png)

$0 \le x_1 \le 4\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - q\,x_1 - V = 0 \\
&\quad \Rightarrow\ V(x_1) = (3 - 2\,x_1)\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,x_1 + q\,\frac{x_1^2}{2} + M = 0 \\
&\quad \Rightarrow\ M(x_1) = (3\,x_1 - x_1^2)\ \text{kNm}
\end{aligned}$$

$M(0) = 0\ \text{kNm}$, $\ M(4) = -4\ \text{kNm}$

---

## Solution 14.4 - region 2

![bg right fit](./assets/em_s14_ex4_cut2.png)

$0 \le x_2 \le 2\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - q\,(4 + x_2) - V = 0 \\
&\quad \Rightarrow\ V(x_2) = (4 - 2\,x_2)\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,(4 + x_2) - B_y\,x_2 \\
&\qquad  + q\,\frac{(4 + x_2)^2}{2} + M = 0 \\
&\quad \Rightarrow\ M(x_2) = (-4 + 4\,x_2 - x_2^2)\ \text{kNm}
\end{aligned}$$

$M(0) = -4\ \text{kNm}$, $\ M(2) = 0\ \text{kNm}$

---

## Solution 14.4 - diagrams

![bg right fit](./assets/em_s14_ex4_nvm.png)

- $N = 0$ everywhere - no force along the beam axis
- $V = 0$ inside a region at $x = 1.5\ \text{m}$ → extremum of $M$
- $|M|_{max} = 4\ \text{kNm}$ at $x = 4\ \text{m}$
- field moment: $V = 0$ at $x = 1.5\ \text{m}$, $M = 2.25\ \text{kNm}$
- over the support $B$: $M_B = -4\ \text{kNm}$ (hogging)

---

# Exercise 14.5

![bg right fit](./assets/em_s14_ex4_nvm.png)

The beam of Exercise 14.4 has a rectangular cross-section with width $b = 50\ \text{mm}$. Allowable stress $\sigma_{allow} = 100\ \text{MPa}$.

**Find**
a) the required section modulus
b) the required height $h$ (round up to full 10 mm)

---

## Solution 14.5

![bg right fit](./assets/em_s14_ex4_nvm.png)

Largest moment (magnitude) at the support $B$: $|M|_{max} = 4\ \text{kNm}$

$$W_{req} = \frac{4\cdot10^6\ \text{Nmm}}{100\ \text{MPa}} = 40\,000\ \text{mm}^3$$

$$\begin{aligned}
& \frac{b\,h^2}{6} \ge W_{req} \\
&\quad \Rightarrow\ h \ge \sqrt{\frac{6\cdot40\,000}{50}} = 69.3\ \text{mm}
\end{aligned}$$

Chosen: $h = 70\ \text{mm}$; check $\sigma = 4\cdot10^6 / 40\,833 = 98\ \text{MPa}$ ✓

---

## Exam checklist

- Free-body diagram for **every** equation you write - with all forces named
- Units: kN and m for reactions and moments, N and mm for stresses (1 MPa = 1 N/mm²)
- Signs: member forces as tension, $V$ and $M$ positive as drawn on the cut
- Check with an equation you have not used yet
- Plausibility: does the direction of the reaction make sense?

---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

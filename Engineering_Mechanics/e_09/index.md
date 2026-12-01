---
marp: true
header: 'Engineering Mechanics - Seminar 9: Hinges - Worked Calculations'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# Hinges - Worked Calculations
## Engineering Mechanics - Seminar 9
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_09/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---

## Overview

- No new theory - the same cut-at-the-hinge method from Seminar 8, applied to three harder cases
- Exercise 9.1: a **link support** instead of a roller - the hinge now carries a horizontal force too
- Exercise 9.2: **two hinges**, three segments - which one do you solve first?
- Exercise 9.3: an **applied couple** at the free end instead of a point load

---

## Recap: the procedure

1. Find the segment that is determinate **on its own** (its own supports + the hinge give exactly 3 reaction components)
2. Solve it with $\sum F_x=0,\sum F_y=0,\sum M=0$
3. The neighbouring segment feels the **same hinge force, reversed** (Newton's third law)
4. Repeat outward until every segment is solved

---

# Exercise 9.1

Segment 1: **fixed** $A$, to hinge $G$ ($3\ \text{m}$). Segment 2: $G$ to **link support** $B$ at $\varphi=45^\circ$ ($4\ \text{m}$), to free end $C$ ($2\ \text{m}$ further), $P=800\ \text{N}$ at $C$.

**Find** all reactions at $A$ and the strut force $S$.

![bg right fit](./assets/em_s08_ex1_problem.png)

---

## Solution 9.1 - segment 2 first

![bg right fit](./assets/em_s08_ex1_seg2.png)

$S$ along the strut: $B_x=S\cos45^\circ$, $B_y=S\sin45^\circ$.

$$\begin{aligned}
& \sum M_G = B_y\cdot4-P\cdot6=0 \\
&\quad \Rightarrow\ B_y=1200\ \text{N},\ \boxed{S\approx1697.1\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = G_y+B_y-P=0 \\
&\quad \Rightarrow\ \boxed{G_y=-400\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_x = G_x+B_x=0 \\
&\quad \Rightarrow\ \boxed{G_x=-1200\ \text{N}}
\end{aligned}$$

---

## Solution 9.1 - segment 1

![bg right fit](./assets/em_s08_ex1_seg1.png)

Segment 1 receives the reversed hinge force - for the **first time** with a horizontal part: $1200\ \text{N}$ rightward, $400\ \text{N}$ upward.

$$\begin{aligned}
& \sum F_x = A_x+1200=0 \\
&\quad \Rightarrow\ \boxed{A_x=-1200\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = A_y+400=0 \\
&\quad \Rightarrow\ \boxed{A_y=-400\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum M_A = M_A+400\cdot3=0 \\
&\quad \Rightarrow\ \boxed{M_A=-1200\ \text{N}\!\cdot\!\text{m}}
\end{aligned}$$

---

# Exercise 9.2

$A$ (fixed) - $G_1$ ($2\ \text{m}$) - $D$ (roller, $3\ \text{m}$) - $G_2$ ($2\ \text{m}$) - $B$ (roller, $3\ \text{m}$) - $C$ (free end, $2\ \text{m}$), $P=900\ \text{N}$ at $C$.

**Which segment do you solve first?** The one determinate on its own - here, segment 3 ($G_2$-$B$-$C$): hinge + roller = 3 unknowns, 3 equations.

![bg right fit](./assets/em_s08_ex2_problem.png)

---

## Solution 9.2 - segment 3 first

![bg right fit](./assets/em_s08_ex2_seg3.png)

Segment 3 ($G_2$-$B$-$C$) is determinate on its own:

$$\begin{aligned}
& \sum M_{G_2} = B_y\cdot3-P\cdot5=0 \\
&\quad \Rightarrow\ \boxed{B_y=1500\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = G_{2y}+B_y-P=0 \\
&\quad \Rightarrow\ G_{2y}=-600\ \text{N}
\end{aligned}$$

---

## Solution 9.2 - segment 2

![bg right fit](./assets/em_s08_ex2_seg2.png)

Segment 2 receives the reversed force at $G_2$: $600\ \text{N}$ **upward**.

$$\begin{aligned}
& \sum M_{G_1} = D_y\cdot3+600\cdot5=0 \\
&\quad \Rightarrow\ \boxed{D_y=-1000\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = G_{1y}+D_y+600=0 \\
&\quad \Rightarrow\ G_{1y}=400\ \text{N}
\end{aligned}$$

---

## Solution 9.2 - segment 1

![bg right fit](./assets/em_s08_ex2_seg1.png)

Segment 1 receives the reversed force at $G_1$: $400\ \text{N}$ **downward**.

$$\begin{aligned}
& \sum F_y = A_y-400=0 \\
&\quad \Rightarrow\ \boxed{A_y=400\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum M_A = M_A-400\cdot2=0 \\
&\quad \Rightarrow\ \boxed{M_A=800\ \text{N}\!\cdot\!\text{m}}
\end{aligned}$$
$$\boxed{A_x=0}$$

---

# Exercise 9.3

Segment 1: **fixed** $A$, to hinge $G$ ($3\ \text{m}$). Segment 2: $G$ to **roller** $B$ ($4\ \text{m}$), to free end $C$ ($2\ \text{m}$ further) - but now an **applied couple** $M_0=600\ \text{N}\!\cdot\!\text{m}$ (counterclockwise) acts at $C$, no force.

**Find** all reactions at $A$ and $B$.

![bg right fit](./assets/em_s08_ex3_problem.png)

---

## Solution 9.3 - segment 2 first

![bg right fit](./assets/em_s08_ex3_seg2.png)

A pure couple contributes **no** term to $\sum F_x$ or $\sum F_y$, and enters the moment equation unchanged (no lever arm):

$$\begin{aligned}
& \sum M_G = B_y\cdot4+M_0=0 \\
&\quad \Rightarrow\ \boxed{B_y=-150\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = G_y+B_y=0 \\
&\quad \Rightarrow\ \boxed{G_y=150\ \text{N}}
\end{aligned}$$
$$\sum F_x = G_x = 0$$

---

## Solution 9.3 - segment 1

![bg right fit](./assets/em_s08_ex3_seg1.png)

Segment 1 receives $150\ \text{N}$ **downward** at $G$:

$$\begin{aligned}
& \sum F_y = A_y-150=0 \\
&\quad \Rightarrow\ \boxed{A_y=150\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum M_A = M_A-150\cdot3=0 \\
&\quad \Rightarrow\ \boxed{M_A=450\ \text{N}\!\cdot\!\text{m}}
\end{aligned}$$
$$\boxed{A_x=0}$$

---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

---
marp: true
header: 'Engineering Mechanics - Seminar 8: Hinges in Beams'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# Hinges in Beams
## Engineering Mechanics - Seminar 8
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_08/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---

## Overview

- What a hinge is and how it differs from a rigid joint **and** from a support
- Why a hinge makes an otherwise indeterminate multi-span beam solvable
- The procedure: cut the structure apart at the hinge, solve the self-sufficient segment first
- Three worked examples, all single-hinge, with increasingly different load cases

---

# Theory

---

## What is a hinge?

![bg right fit](./assets/em_s07_concept_joint.png)

- A **support** connects a structure to the ground; a **hinge** connects two parts of the *same* structure to each other
- A rigid connection transmits $F_x$, $F_y$, **and** $M$
- A hinge transmits $F_x$, $F_y$ **only** - by definition, $M=0$ at a hinge
- A **hinged multi-span beam** (Gerber beam) is a beam with one or more internal hinges

---

## Cutting the structure at the hinge

![bg right fit](./assets/em_s07_concept_cut.png)

- Cutting at the hinge turns one structure into **two separate free bodies**
- The hinge forces $G_x$, $G_y$ are **internal** - equal and opposite on the two cut faces (Newton's third law) - and vanish when the whole system is considered together
- No hinge moment ever appears, on either side

---

## Solution procedure

1. Identify the segments and the hinge(s) between them
2. Find the segment that is **statically determinate on its own** (its own supports + the hinge give exactly 3 independent reaction components) - solve it first with $\sum F_x=0,\sum F_y=0,\sum M=0$
3. By Newton's third law, the **other** segment feels the *same* hinge force, **reversed**
4. Solve the remaining segment the same way

A segment resting on the hinge alone (no support of its own) is **not** stable - every segment needs enough of its *own* supports besides the hinge.

---

# Exercise 8.1

Segment 1: **fixed** at $A$, to hinge $G$ ($3\ \text{m}$). Segment 2: $G$ to **roller** $B$ ($4\ \text{m}$) to free end $C$ ($2\ \text{m}$ further), with $P=1000\ \text{N}$ at $C$.

**Find** all reactions at $A$ and $B$.

![bg right fit](./assets/em_s07_ex1_problem.png)

---

## Solution 8.1 - segment 2 first

![bg right fit](./assets/em_s07_ex1_seg2.png)

Segment 2 (hinge $G$ + roller $B$) is determinate on its own - solve it first:

$$\begin{aligned}
& \sum M_G = B_y\cdot4 - P\cdot6=0 \\
&\quad \Rightarrow\ \boxed{B_y=1500\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = G_y+B_y-P=0 \\
&\quad \Rightarrow\ G_y=1000-1500=\boxed{-500\ \text{N}}
\end{aligned}$$
$$\sum F_x = G_x = 0$$

$G_y$ negative: segment 1 actually pulls **down** on segment 2 at $G$.

---

## Solution 8.1 - segment 1

![bg right fit](./assets/em_s07_ex1_seg1.png)

By Newton's third law, segment 2 pulls **up** on segment 1 at $G$ with $500\ \text{N}$:

$$\sum F_x = A_x = 0 \ \Rightarrow\ \boxed{A_x=0}$$
$$\begin{aligned}
& \sum F_y = A_y+500=0 \\
&\quad \Rightarrow\ \boxed{A_y=-500\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum M_A = M_A+500\cdot3=0 \\
&\quad \Rightarrow\ \boxed{M_A=-1500\ \text{N}\!\cdot\!\text{m}}
\end{aligned}$$

Check (whole system): $A_y+B_y-P=-500+1500-1000=0$ ✓

---

# Exercise 8.2

Segment 1: **pin** $A$, **roller** $D$ ($3\ \text{m}$ apart), to hinge $G$ ($2\ \text{m}$ further). Segment 2: $G$ to **roller** $B$ ($3\ \text{m}$), $P=900\ \text{N}$ at midspan.

**Find** all reactions at $A$, $D$, $B$.

![bg right fit](./assets/em_s07_ex2_problem.png)

---

## Solution 8.2 - segment 2 first

![bg right fit](./assets/em_s07_ex2_seg2.png)

Segment 2 (hinge + roller, determinate alone):
$$\begin{aligned}
& \sum M_G = B_y\cdot3 - P\cdot1.5=0 \\
&\quad \Rightarrow\ \boxed{B_y=450\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = G_y+B_y-P=0 \\
&\quad \Rightarrow\ G_y=900-450=\boxed{450\ \text{N}}
\end{aligned}$$
$$\sum F_x = G_x = 0$$

---

## Solution 8.2 - segment 1

![bg right fit](./assets/em_s07_ex2_seg1.png)

Segment 1 receives $450\ \text{N}$ **downward** at $G$ (opposite of $G_y$ above):

$$\begin{aligned}
& \sum M_A = D_y\cdot3 - 450\cdot5=0 \\
&\quad \Rightarrow\ \boxed{D_y=750\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = A_y+D_y-450=0 \\
&\quad \Rightarrow\ \boxed{A_y=450-750=-300\ \text{N}}
\end{aligned}$$
$$\sum F_x = A_x = 0 \ \Rightarrow\ \boxed{A_x=0}$$

---

# Exercise 8.3

Segment 1: **fixed** at $A$, to hinge $G$ ($3\ \text{m}$). Segment 2: $G$ to **roller** $B$ ($4\ \text{m}$) to free end $C$ ($2\ \text{m}$ further) - but now $q=500\ \text{N/m}$ acts over the **entire** $6\ \text{m}$ of segment 2.

**Find** all reactions at $A$ and $B$.

![bg right fit](./assets/em_s07_ex3_problem.png)

---

## Solution 8.3 - segment 2 first

![bg right fit](./assets/em_s07_ex3_seg2.png)

Resultant $R=q\cdot6=3000\ \text{N}$ at the centroid, $3\ \text{m}$ from $G$ (Seminar 4 technique):

$$\begin{aligned}
& \sum M_G = B_y\cdot4-R\cdot3=0 \\
&\quad \Rightarrow\ \boxed{B_y=2250\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = G_y+B_y-R=0 \\
&\quad \Rightarrow\ G_y=3000-2250=\boxed{750\ \text{N}}
\end{aligned}$$
$$\sum F_x = G_x = 0$$

---

## Solution 8.3 - segment 1

![bg right fit](./assets/em_s07_ex3_seg1.png)

Segment 1 receives $750\ \text{N}$ **downward** at $G$:

$$\sum F_x = A_x = 0 \ \Rightarrow\ \boxed{A_x=0}$$
$$\begin{aligned}
& \sum F_y = A_y-750=0 \\
&\quad \Rightarrow\ \boxed{A_y=750\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum M_A = M_A-750\cdot3=0 \\
&\quad \Rightarrow\ \boxed{M_A=2250\ \text{N}\!\cdot\!\text{m}}
\end{aligned}$$

---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

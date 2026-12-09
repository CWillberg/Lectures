---
marp: true
header: 'Engineering Mechanics - Seminar 9: Internal Forces and Moments'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# Introduction to Internal Forces and Moments
## Engineering Mechanics - Seminar 9
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_09/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---

## Overview

- Internal forces at a cut through a beam: normal force $N$, shear force $V$, bending moment $M$
- Regions and their coordinates $x_i$
- $N(x_i)$, $V(x_i)$, $M(x_i)$ from the three equilibrium conditions of the cut part
- Three worked examples: point load, cantilever, uniform load - the basic diagram shapes


---

# Theory


---

## Internal forces: cutting the beam

![bg right fit](./assets/em_s09_concept.png)

Cut the beam: the material transmits three internal forces.

- **Normal force $N$** - along the axis, positive = **tension**
- **Shear force $V$** - perpendicular to the axis
- **Bending moment $M$**

Equal and opposite on the two faces. The figure fixes the **positive** directions.


---

## Regions and coordinates

![bg right fit](./assets/em_s09_ex1_problem.png)

- A new **region** starts at every support, point load and at the start and end of a distributed load
- Region $i$ gets its own coordinate $x_i$, starting at its **left** border:
$$0 \le x_i \le l_i$$
- In each region $N$, $V$, $M$ are simple functions of $x_i$ (constant, linear, quadratic)

Example: two regions, $0 \le x_1 \le 2\ \text{m}$ and $0 \le x_2 \le 4\ \text{m}$


---

## Procedure

1. **Support reactions** from the free-body diagram of the whole beam
2. **Regions** and coordinates $x_1, x_2, \dots$
3. In each region: cut at $x_i$, free-body diagram of the **left part** with $N$, $V$, $M$ drawn **positive**
4. Three equilibrium conditions, moments about the cut point $S$:
$$\sum F_x = 0 \Rightarrow N \qquad \sum F_y = 0 \Rightarrow V \qquad \sum M_S = 0 \Rightarrow M$$
5. Diagrams of $N$, $V$, $M$; check the values at the region borders


---

# Exercise 9.1

![bg right fit](./assets/em_s09_ex1_problem.png)

Beam $AB$ ($L = 6\ \text{m}$): pin at $A$, roller at $B$. $F = 6\ \text{kN}$ at $2\ \text{m}$ from $A$.

**Find**
a) the support reactions
b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in both regions
c) the diagrams of $N$, $V$, $M$


---

## Solution 9.1 - support reactions

![bg right fit](./assets/em_s09_ex1_fbd.png)

Whole beam (forces in kN, lengths in m):

$$\sum F_x = A_x = 0 \;\Rightarrow\; A_x = 0\,\text{kN}$$

$$\begin{aligned}
& \sum M_A = B_y\cdot6 - F\cdot2 = 0 \\
&\quad \Rightarrow\ B_y = 2\,\text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - F = 0 \\
&\quad \Rightarrow\ A_y = 4\,\text{kN}
\end{aligned}$$


---

## Solution 9.1 - region 1

![bg right fit](./assets/em_s09_ex1_cut1.png)

$0 \le x_1 \le 2\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - V = 0 \\
&\quad \Rightarrow\ V(x_1) = 4\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,x_1 + M = 0 \\
&\quad \Rightarrow\ M(x_1) = 4\,x_1\ \text{kNm}
\end{aligned}$$

$M(0) = 0\ \text{kNm}$, $\ M(2) = 8\ \text{kNm}$


---

## Solution 9.1 - region 2

![bg right fit](./assets/em_s09_ex1_cut2.png)

$0 \le x_2 \le 4\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - F - V = 0 \\
&\quad \Rightarrow\ V(x_2) = -2\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,(2 + x_2) + F\,x_2 + M = 0 \\
&\quad \Rightarrow\ M(x_2) = (8 - 2\,x_2)\ \text{kNm}
\end{aligned}$$

$M(0) = 8\ \text{kNm}$, $\ M(4) = 0\ \text{kNm}$


---

## Solution 9.1 - diagrams

![bg right fit](./assets/em_s09_ex1_nvm.png)

- $N = 0$ everywhere - no force along the beam axis
- $|M|_{max} = 8\ \text{kNm}$ at $x = 2\ \text{m}$
- $V$ jumps by $F$ under the load, $M$ has a kink there


---

# Exercise 9.2

![bg right fit](./assets/em_s09_ex2_problem.png)

Cantilever $AB$ ($L = 3\ \text{m}$): fixed at $A$, free at $B$. $F = 4\ \text{kN}$ at the free end.

**Find**
a) the support reactions
b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in the region
c) the diagrams of $N$, $V$, $M$


---

## Solution 9.2 - support reactions

![bg right fit](./assets/em_s09_ex2_fbd.png)

Whole beam (forces in kN, lengths in m):

$$\sum F_x = A_x = 0 \;\Rightarrow\; A_x = 0\,\text{kN}$$

$$\begin{aligned}
& \sum M_A = M_A - F\cdot3 = 0 \\
&\quad \Rightarrow\ M_A = 12\,\text{kNm}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y - F = 0 \\
&\quad \Rightarrow\ A_y = 4\,\text{kN}
\end{aligned}$$


---

## Solution 9.2 - region 1

![bg right fit](./assets/em_s09_ex2_cut1.png)

$0 \le x_1 \le 3\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - V = 0 \\
&\quad \Rightarrow\ V(x_1) = 4\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,x_1 + M_A + M = 0 \\
&\quad \Rightarrow\ M(x_1) = (-12 + 4\,x_1)\ \text{kNm}
\end{aligned}$$

$M(0) = -12\ \text{kNm}$, $\ M(3) = 0\ \text{kNm}$


---

## Solution 9.2 - diagrams

![bg right fit](./assets/em_s09_ex2_nvm.png)

- $N = 0$ everywhere - no force along the beam axis
- $|M|_{max} = 12\ \text{kNm}$ at $x = 0\ \text{m}$
- $M < 0$ everywhere: **hogging**, top fibre in tension
- $|M|$ is largest at the clamp: $M(0) = -M_A$
- at the free end $M = 0$, $V = F$


---

# Exercise 9.3

![bg right fit](./assets/em_s09_ex3_problem.png)

Beam $AB$ ($L = 4\ \text{m}$): pin at $A$, roller at $B$. Uniform load $q = 2\ \text{kN/m}$ over the whole length.

**Find**
a) the support reactions
b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in the region
c) the diagrams of $N$, $V$, $M$


---

## Solution 9.3 - support reactions

![bg right fit](./assets/em_s09_ex3_fbd.png)

Whole beam (forces in kN, lengths in m):

$$\sum F_x = A_x = 0 \;\Rightarrow\; A_x = 0\,\text{kN}$$

$$\begin{aligned}
& \sum M_A = B_y\cdot4 - q\cdot4\cdot2 = 0 \\
&\quad \Rightarrow\ B_y = 4\,\text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - q\cdot4 = 0 \\
&\quad \Rightarrow\ A_y = 4\,\text{kN}
\end{aligned}$$


---

## Solution 9.3 - region 1

![bg right fit](./assets/em_s09_ex3_cut1.png)

$0 \le x_1 \le 4\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - q\,x_1 - V = 0 \\
&\quad \Rightarrow\ V(x_1) = (4 - 2\,x_1)\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,x_1 + q\,\frac{x_1^2}{2} + M = 0 \\
&\quad \Rightarrow\ M(x_1) = (4\,x_1 - x_1^2)\ \text{kNm}
\end{aligned}$$

$M(0) = 0\ \text{kNm}$, $\ M(4) = 0\ \text{kNm}$


---

## Solution 9.3 - diagrams

![bg right fit](./assets/em_s09_ex3_nvm.png)

- $N = 0$ everywhere - no force along the beam axis
- $V = 0$ inside a region at $x = 2\ \text{m}$ → extremum of $M$
- $|M|_{max} = 4\ \text{kNm}$ at $x = 2\ \text{m}$
- uniform $q$: $V$ linear, $M$ parabolic


---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

---
marp: true
header: 'Engineering Mechanics - Seminar 10: Internal Forces II'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# Internal Forces II
## Engineering Mechanics - Seminar 10
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_10/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---

## Overview

- Beams with **several regions**: point loads, distributed loads, overhang
- Each region $i$ has its own coordinate $x_i$ and its own $N(x_i)$, $V(x_i)$, $M(x_i)$
- Four exercises: three, two, two (overhang) and three regions
- Every solution: support reactions, one free-body diagram per region, diagrams of $N$, $V$, $M$


---

## Procedure and checks

1. Support reactions from the free-body diagram of the whole beam
2. Regions and coordinates $x_1, x_2, \dots$ - each $x_i$ starts at the left border of its region
3. In each region: left part, $N$, $V$, $M$ drawn positive, $\sum F_x = 0$, $\sum F_y = 0$, $\sum M_S = 0$
4. Diagrams of $N$, $V$, $M$

<div class="merke">

**Checks:** values at a region border must agree from both sides (except jumps at point loads) · point load → jump in $V$, kink in $M$ · no load → $V$ constant, $M$ linear · uniform $q$ → $V$ linear, $M$ parabolic · $M$ extremal where $V = 0$ · $M = 0$ at a free end and at pin/roller ends

</div>


---

# Exercise 10.1

![bg right fit](./assets/em_s10_ex1_problem.png)

Beam $AB$ ($L = 6\ \text{m}$): pin at $A$, roller at $B$. $F_1 = 6\ \text{kN}$ at $2\ \text{m}$, $F_2 = 3\ \text{kN}$ at $4\ \text{m}$ from $A$.

**Find**
a) the support reactions
b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in all 3 regions
c) the diagrams of $N$, $V$, $M$ and $|M|_{max}$


---

## Solution 10.1 - support reactions

![bg right fit](./assets/em_s10_ex1_fbd.png)

Whole beam (forces in kN, lengths in m):

$$\sum F_x = A_x = 0 \;\Rightarrow\; A_x = 0\,\text{kN}$$

$$\begin{aligned}
& \sum M_A = B_y\cdot6 - F_1\cdot2 - F_2\cdot4 = 0 \\
&\quad \Rightarrow\ B_y = 4\,\text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - F_1 - F_2 = 0 \\
&\quad \Rightarrow\ A_y = 5\,\text{kN}
\end{aligned}$$


---

## Solution 10.1 - region 1

![bg right fit](./assets/em_s10_ex1_cut1.png)

$0 \le x_1 \le 2\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - V = 0 \\
&\quad \Rightarrow\ V(x_1) = 5\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,x_1 + M = 0 \\
&\quad \Rightarrow\ M(x_1) = 5\,x_1\ \text{kNm}
\end{aligned}$$

$M(0) = 0\ \text{kNm}$, $\ M(2) = 10\ \text{kNm}$


---

## Solution 10.1 - region 2

![bg right fit](./assets/em_s10_ex1_cut2.png)

$0 \le x_2 \le 2\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - F_1 - V = 0 \\
&\quad \Rightarrow\ V(x_2) = -1\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,(2 + x_2) + F_1\,x_2 + M = 0 \\
&\quad \Rightarrow\ M(x_2) = (10 - x_2)\ \text{kNm}
\end{aligned}$$

$M(0) = 10\ \text{kNm}$, $\ M(2) = 8\ \text{kNm}$


---

## Solution 10.1 - region 3

![bg right fit](./assets/em_s10_ex1_cut3.png)

$0 \le x_3 \le 2\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - F_1 - F_2 - V = 0 \\
&\quad \Rightarrow\ V(x_3) = -4\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,(4 + x_3) + F_1\,(2 + x_3) \\
&\qquad  + F_2\,x_3 + M = 0 \\
&\quad \Rightarrow\ M(x_3) = (8 - 4\,x_3)\ \text{kNm}
\end{aligned}$$

$M(0) = 8\ \text{kNm}$, $\ M(2) = 0\ \text{kNm}$


---

## Solution 10.1 - diagrams

![bg right fit](./assets/em_s10_ex1_nvm.png)

- $N = 0$ everywhere - no force along the beam axis
- $|M|_{max} = 10\ \text{kNm}$ at $x = 2\ \text{m}$
- jumps in $V$ at every point load and support, kinks in $M$


---

# Exercise 10.2

![bg right fit](./assets/em_s10_ex2_problem.png)

Beam $AB$ ($L = 5\ \text{m}$): pin at $A$, roller at $B$. Uniform load $q = 2\ \text{kN/m}$ from $A$ over $3\ \text{m}$.

**Find**
a) the support reactions
b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in all 2 regions
c) the diagrams of $N$, $V$, $M$ and $|M|_{max}$


---

## Solution 10.2 - support reactions

![bg right fit](./assets/em_s10_ex2_fbd.png)

Whole beam (forces in kN, lengths in m):

$$\sum F_x = A_x = 0 \;\Rightarrow\; A_x = 0\,\text{kN}$$

$$\begin{aligned}
& \sum M_A = B_y\cdot5 - q\cdot3\cdot1.5 = 0 \\
&\quad \Rightarrow\ B_y = 1.8\,\text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - q\cdot3 = 0 \\
&\quad \Rightarrow\ A_y = 4.2\,\text{kN}
\end{aligned}$$


---

## Solution 10.2 - region 1

![bg right fit](./assets/em_s10_ex2_cut1.png)

$0 \le x_1 \le 3\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - q\,x_1 - V = 0 \\
&\quad \Rightarrow\ V(x_1) = (4.2 - 2\,x_1)\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,x_1 + q\,\frac{x_1^2}{2} + M = 0 \\
&\quad \Rightarrow\ M(x_1) = (4.2\,x_1 - x_1^2)\ \text{kNm}
\end{aligned}$$

$M(0) = 0\ \text{kNm}$, $\ M(3) = 3.6\ \text{kNm}$


---

## Solution 10.2 - region 2

![bg right fit](./assets/em_s10_ex2_cut2.png)

$0 \le x_2 \le 2\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - q\cdot3 - V = 0 \\
&\quad \Rightarrow\ V(x_2) = -1.8\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,(3 + x_2) + q\cdot3\,(1.5 + x_2) \\
&\qquad  + M = 0 \\
&\quad \Rightarrow\ M(x_2) = (3.6 - 1.8\,x_2)\ \text{kNm}
\end{aligned}$$

$M(0) = 3.6\ \text{kNm}$, $\ M(2) = 0\ \text{kNm}$


---

## Solution 10.2 - diagrams

![bg right fit](./assets/em_s10_ex2_nvm.png)

- $N = 0$ everywhere - no force along the beam axis
- $V = 0$ inside a region at $x = 2.1\ \text{m}$ → extremum of $M$
- $|M|_{max} = 4.41\ \text{kNm}$ at $x = 2.1\ \text{m}$
- jumps in $V$ at every point load and support, kinks in $M$


---

# Exercise 10.3

![bg right fit](./assets/em_s10_ex3_problem.png)

Beam with overhang: pin at $A$, roller at $B$ ($4\ \text{m}$ from $A$), free end $2\ \text{m}$ beyond $B$. $F = 4\ \text{kN}$ at the free end.

**Find**
a) the support reactions
b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in all 2 regions
c) the diagrams of $N$, $V$, $M$ and $|M|_{max}$


---

## Solution 10.3 - support reactions

![bg right fit](./assets/em_s10_ex3_fbd.png)

Whole beam (forces in kN, lengths in m):

$$\sum F_x = A_x = 0 \;\Rightarrow\; A_x = 0\,\text{kN}$$

$$\begin{aligned}
& \sum M_A = B_y\cdot4 - F\cdot6 = 0 \\
&\quad \Rightarrow\ B_y = 6\,\text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - F = 0 \\
&\quad \Rightarrow\ A_y = -2\,\text{kN}
\end{aligned}$$


---

## Solution 10.3 - region 1

![bg right fit](./assets/em_s10_ex3_cut1.png)

$0 \le x_1 \le 4\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - V = 0 \\
&\quad \Rightarrow\ V(x_1) = -2\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,x_1 + M = 0 \\
&\quad \Rightarrow\ M(x_1) = -2\,x_1\ \text{kNm}
\end{aligned}$$

$M(0) = 0\ \text{kNm}$, $\ M(4) = -8\ \text{kNm}$


---

## Solution 10.3 - region 2

![bg right fit](./assets/em_s10_ex3_cut2.png)

$0 \le x_2 \le 2\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - V = 0 \\
&\quad \Rightarrow\ V(x_2) = 4\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,(4 + x_2) - B_y\,x_2 + M = 0 \\
&\quad \Rightarrow\ M(x_2) = (-8 + 4\,x_2)\ \text{kNm}
\end{aligned}$$

$M(0) = -8\ \text{kNm}$, $\ M(2) = 0\ \text{kNm}$


---

## Solution 10.3 - diagrams

![bg right fit](./assets/em_s10_ex3_nvm.png)

- $N = 0$ everywhere - no force along the beam axis
- $|M|_{max} = 8\ \text{kNm}$ at $x = 4\ \text{m}$
- $A_y < 0$: the support $A$ pulls the beam **down**
- $M \le 0$ everywhere (hogging), $|M|$ largest over the support $B$


---

# Exercise 10.4

![bg right fit](./assets/em_s10_ex4_problem.png)

Beam $AB$ ($L = 6\ \text{m}$): pin at $A$, roller at $B$. $q = 2\ \text{kN/m}$ from $A$ over $3\ \text{m}$, $F = 4\ \text{kN}$ at $4.5\ \text{m}$ from $A$.

**Find**
a) the support reactions
b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in all 3 regions
c) the diagrams of $N$, $V$, $M$ and $|M|_{max}$


---

## Solution 10.4 - support reactions

![bg right fit](./assets/em_s10_ex4_fbd.png)

Whole beam (forces in kN, lengths in m):

$$\sum F_x = A_x = 0 \;\Rightarrow\; A_x = 0\,\text{kN}$$

$$\begin{aligned}
& \sum M_A = B_y\cdot6 - F\cdot4.5 - q\cdot3\cdot1.5 = 0 \\
&\quad \Rightarrow\ B_y = 4.5\,\text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - F - q\cdot3 = 0 \\
&\quad \Rightarrow\ A_y = 5.5\,\text{kN}
\end{aligned}$$


---

## Solution 10.4 - region 1

![bg right fit](./assets/em_s10_ex4_cut1.png)

$0 \le x_1 \le 3\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - q\,x_1 - V = 0 \\
&\quad \Rightarrow\ V(x_1) = (5.5 - 2\,x_1)\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,x_1 + q\,\frac{x_1^2}{2} + M = 0 \\
&\quad \Rightarrow\ M(x_1) = (5.5\,x_1 - x_1^2)\ \text{kNm}
\end{aligned}$$

$M(0) = 0\ \text{kNm}$, $\ M(3) = 7.5\ \text{kNm}$


---

## Solution 10.4 - region 2

![bg right fit](./assets/em_s10_ex4_cut2.png)

$0 \le x_2 \le 1.5\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - q\cdot3 - V = 0 \\
&\quad \Rightarrow\ V(x_2) = -0.5\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,(3 + x_2) + q\cdot3\,(1.5 + x_2) \\
&\qquad  + M = 0 \\
&\quad \Rightarrow\ M(x_2) = (7.5 - 0.5\,x_2)\ \text{kNm}
\end{aligned}$$

$M(0) = 7.5\ \text{kNm}$, $\ M(1.5) = 6.75\ \text{kNm}$


---

## Solution 10.4 - region 3

![bg right fit](./assets/em_s10_ex4_cut3.png)

$0 \le x_3 \le 1.5\ \text{m}$, left part, $S$ = cut point:

$$\sum F_x = A_x + N = 0 \;\Rightarrow\; N = 0\,\text{kN}$$

$$\begin{aligned}
& \sum F_y = A_y - F - q\cdot3 - V = 0 \\
&\quad \Rightarrow\ V(x_3) = -4.5\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_S = -A_y\,(4.5 + x_3) + F\,x_3 \\
&\qquad  + q\cdot3\,(3 + x_3) + M = 0 \\
&\quad \Rightarrow\ M(x_3) = (6.75 - 4.5\,x_3)\ \text{kNm}
\end{aligned}$$

$M(0) = 6.75\ \text{kNm}$, $\ M(1.5) = 0\ \text{kNm}$


---

## Solution 10.4 - diagrams

![bg right fit](./assets/em_s10_ex4_nvm.png)

- $N = 0$ everywhere - no force along the beam axis
- $V = 0$ inside a region at $x = 2.75\ \text{m}$ → extremum of $M$
- $|M|_{max} = 7.56\ \text{kNm}$ at $x = 2.75\ \text{m}$
- $V$ jumps by $F$ at $4.5\ \text{m}$, $M$ has a kink there


---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

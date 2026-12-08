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

- Beams with **several load regions**: point loads and distributed loads
- One cut per region - each cut gives its own $V(x)$ and $M(x)$
- Four exercises: three regions, two regions, two regions (overhang), three regions
- Every solution: reactions, one free-body diagram per region, then the diagrams

---

## Procedure and checks

1. Support reactions from the free-body diagram of the whole beam
2. Split the beam into **regions** - a new region starts at every point load, support and start/end of a distributed load
3. Cut once in each region; take the side with fewer forces
4. $V$ and $M$ on the cut face drawn **positive** as in the free-body diagrams

<div class="merke">

**Check the diagrams:** point load → jump in $V$, kink in $M$ · no load → $V$ constant, $M$ linear · uniform load $q$ → $V$ linear, $M$ parabolic · $M$ is extremal where $V = 0$ · $M = 0$ at a free end and at pin/roller ends

</div>

---

# Exercise 10.1

![bg right fit](./assets/em_s11_ex1_problem.png)

Beam $AB$ ($L = 6\ \text{m}$): pin at $A$, roller at $B$.
$F_1 = 6\ \text{kN}$ at $2\ \text{m}$, $F_2 = 3\ \text{kN}$ at $4\ \text{m}$ from $A$.

**Find**
a) the support reactions
b) $V(x)$ and $M(x)$ in all **three** regions
c) the diagrams and $M_{max}$

---

## Solution 10.1 - reactions

![bg right fit](./assets/em_s11_ex1_fbd.png)

$$\sum F_x = A_x = 0$$

$$\begin{aligned}
& \sum M_A = B_y\cdot6 - F_1\cdot2 - F_2\cdot4 = 0 \\
&\quad \Rightarrow\ B_y = 4\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - F_1 - F_2 = 0 \\
&\quad \Rightarrow\ A_y = 5\ \text{kN}
\end{aligned}$$

---

## Solution 10.1 - region 1

![bg right fit](./assets/em_s11_ex1_cut1.png)

$0 \le x < 2\ \text{m}$, left part:

$$\begin{aligned}
& \sum F_y = A_y - V = 0 \\
&\quad \Rightarrow\ V = 5\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_{\text{cut}} = -A_y\,x + M = 0 \\
&\quad \Rightarrow\ M(x) = 5x
\end{aligned}$$

$M(0) = 0$, $\ M(2) = 10\ \text{kNm}$

---

## Solution 10.1 - region 2

![bg right fit](./assets/em_s11_ex1_cut2.png)

$2 < x < 4\ \text{m}$, left part:

$$\begin{aligned}
& \sum F_y = A_y - F_1 - V = 0 \\
&\quad \Rightarrow\ V = -1\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_{\text{cut}} = -A_y\,x + F_1(x-2) + M = 0 \\
&\quad \Rightarrow\ M(x) = 12 - x
\end{aligned}$$

$M(2) = 10\ \text{kNm}$, $\ M(4) = 8\ \text{kNm}$

---

## Solution 10.1 - region 3

![bg right fit](./assets/em_s11_ex1_cut3.png)

$4 < x \le 6\ \text{m}$, left part:

$$\begin{aligned}
& \sum F_y = A_y - F_1 - F_2 - V = 0 \\
&\quad \Rightarrow\ V = -4\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_{\text{cut}} = -A_y\,x + F_1(x-2) \\
&\qquad + F_2(x-4) + M = 0 \\
&\quad \Rightarrow\ M(x) = 24 - 4x
\end{aligned}$$

$M(4) = 8\ \text{kNm}$, $\ M(6) = 0$ ✓

---

## Solution 10.1 - diagrams

![bg right fit](./assets/em_s11_ex1_vm.png)

- $V$ is constant in each region and **jumps** by $F_1$ and $F_2$
- $M$ is linear in each region with a **kink** under each load
- $V$ changes sign at $F_1$:

$$M_{max} = M(2) = 10\ \text{kNm}$$

Check: $M(6) = 0$ at the roller.

---

# Exercise 10.2

![bg right fit](./assets/em_s11_ex2_problem.png)

Beam $AB$ ($L = 5\ \text{m}$): pin at $A$, roller at $B$.
Uniform load $q = 2\ \text{kN/m}$ from $A$ over $3\ \text{m}$.

**Find**
a) the support reactions
b) $V(x)$ and $M(x)$ in both regions
c) the position and value of $M_{max}$

---

## Solution 10.2 - reactions

![bg right fit](./assets/em_s11_ex2_fbd.png)

Resultant: $q\cdot3\ \text{m} = 6\ \text{kN}$ at $1.5\ \text{m}$; $\ A_x = 0$

$$\begin{aligned}
& \sum M_A = B_y\cdot5 - 6\cdot1.5 = 0 \\
&\quad \Rightarrow\ B_y = 1.8\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - 6 = 0 \\
&\quad \Rightarrow\ A_y = 4.2\ \text{kN}
\end{aligned}$$

---

## Solution 10.2 - region 1

![bg right fit](./assets/em_s11_ex2_cut1.png)

$0 \le x \le 3\ \text{m}$, left part, load $q\,x$ at $x/2$:

$$\begin{aligned}
& \sum F_y = A_y - q\,x - V = 0 \\
&\quad \Rightarrow\ V(x) = 4.2 - 2x
\end{aligned}$$

$$\begin{aligned}
& \sum M_{\text{cut}} = -A_y\,x + q\,x\cdot\tfrac{x}{2} + M = 0 \\
&\quad \Rightarrow\ M(x) = 4.2x - x^2
\end{aligned}$$

---

## Solution 10.2 - region 2

![bg right fit](./assets/em_s11_ex2_cut2.png)

$3 \le x \le 5\ \text{m}$: the **right** part is simpler. $\xi = 5\ \text{m} - x$ measured from $B$:

$$\begin{aligned}
& \sum F_y = V + B_y = 0 \\
&\quad \Rightarrow\ V = -1.8\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_{\text{cut}} = B_y\,\xi - M = 0 \\
&\quad \Rightarrow\ M = 1.8\,\xi = 1.8\,(5 - x)
\end{aligned}$$

Check: $M(3) = 3.6\ \text{kNm}$ from both regions ✓

---

## Solution 10.2 - diagrams

![bg right fit](./assets/em_s11_ex2_vm.png)

$V = 0$ inside region 1:

$$4.2 - 2x = 0 \ \Rightarrow\ x = 2.1\ \text{m}$$

$$\begin{aligned}
M_{max} &= 4.2\cdot2.1 - 2.1^2 \\
&= 4.41\ \text{kNm}
\end{aligned}$$

The maximum is **not** at the end of the load - it lies where $V$ crosses zero.

---

# Exercise 10.3

![bg right fit](./assets/em_s11_ex3_problem.png)

Beam with overhang: pin at $A$, roller at $B$ ($4\ \text{m}$ from $A$), free end $2\ \text{m}$ beyond $B$.
$F = 4\ \text{kN}$ at the free end.

**Find**
a) the support reactions
b) $V(x)$ and $M(x)$ in both regions
c) the diagrams - where is $|M|$ largest?

---

## Solution 10.3 - reactions

![bg right fit](./assets/em_s11_ex3_fbd.png)

$A_x = 0$

$$\begin{aligned}
& \sum M_A = B_y\cdot4 - F\cdot6 = 0 \\
&\quad \Rightarrow\ B_y = 6\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - F = 0 \\
&\quad \Rightarrow\ A_y = -2\ \text{kN}
\end{aligned}$$

$A_y < 0$: the support at $A$ pulls the beam **down** - the overhang load lifts the beam off at $A$.

---

## Solution 10.3 - region 1

![bg right fit](./assets/em_s11_ex3_cut1.png)

$0 \le x < 4\ \text{m}$, left part:

$$\begin{aligned}
& \sum F_y = A_y - V = 0 \\
&\quad \Rightarrow\ V = -2\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_{\text{cut}} = -A_y\,x + M = 0 \\
&\quad \Rightarrow\ M(x) = -2x
\end{aligned}$$

$M(4) = -8\ \text{kNm}$

---

## Solution 10.3 - region 2

![bg right fit](./assets/em_s11_ex3_cut2.png)

$4 < x \le 6\ \text{m}$: right part, $\xi = 6\ \text{m} - x$ measured from the free end:

$$\begin{aligned}
& \sum F_y = V - F = 0 \\
&\quad \Rightarrow\ V = 4\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_{\text{cut}} = -F\,\xi - M = 0 \\
&\quad \Rightarrow\ M = -4\,\xi
\end{aligned}$$

At $B$ ($\xi = 2\ \text{m}$): $M = -8\ \text{kNm}$ ✓

---

## Solution 10.3 - diagrams

![bg right fit](./assets/em_s11_ex3_vm.png)

- $M \le 0$ everywhere: the beam is **hogging** (top fibre in tension)
- $|M|$ is largest **over the support** $B$:

$$M_B = -F\cdot2\ \text{m} = -8\ \text{kNm}$$

- $V$ jumps by $B_y = 6\ \text{kN}$ at the support

---

# Exercise 10.4

![bg right fit](./assets/em_s11_ex4_problem.png)

Beam $AB$ ($L = 6\ \text{m}$): pin at $A$, roller at $B$.
Uniform load $q = 2\ \text{kN/m}$ from $A$ over $3\ \text{m}$, $F = 4\ \text{kN}$ at $4.5\ \text{m}$ from $A$.

**Find**
a) the support reactions
b) $V(x)$ and $M(x)$ in all **three** regions
c) the position and value of $M_{max}$

---

## Solution 10.4 - reactions

![bg right fit](./assets/em_s11_ex4_fbd.png)

Resultant: $q\cdot3\ \text{m} = 6\ \text{kN}$ at $1.5\ \text{m}$; $\ A_x = 0$

$$\begin{aligned}
& \sum M_A = B_y\cdot6 - 6\cdot1.5 - F\cdot4.5 = 0 \\
&\quad \Rightarrow\ B_y = 4.5\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum F_y = A_y + B_y - 6 - F = 0 \\
&\quad \Rightarrow\ A_y = 5.5\ \text{kN}
\end{aligned}$$

---

## Solution 10.4 - region 1

![bg right fit](./assets/em_s11_ex4_cut1.png)

$0 \le x \le 3\ \text{m}$, left part, load $q\,x$ at $x/2$:

$$\begin{aligned}
& \sum F_y = A_y - q\,x - V = 0 \\
&\quad \Rightarrow\ V(x) = 5.5 - 2x
\end{aligned}$$

$$\begin{aligned}
& \sum M_{\text{cut}} = -A_y\,x + q\,x\cdot\tfrac{x}{2} + M = 0 \\
&\quad \Rightarrow\ M(x) = 5.5x - x^2
\end{aligned}$$

---

## Solution 10.4 - region 2

![bg right fit](./assets/em_s11_ex4_cut2.png)

$3 \le x < 4.5\ \text{m}$, left part, the **whole** load $6\ \text{kN}$ at $1.5\ \text{m}$:

$$\begin{aligned}
& \sum F_y = A_y - 6 - V = 0 \\
&\quad \Rightarrow\ V = -0.5\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_{\text{cut}} = -A_y\,x + 6\,(x-1.5) + M = 0 \\
&\quad \Rightarrow\ M(x) = 9 - 0.5x
\end{aligned}$$

$M(3) = 7.5\ \text{kNm}$, $\ M(4.5) = 6.75\ \text{kNm}$

---

## Solution 10.4 - region 3

![bg right fit](./assets/em_s11_ex4_cut3.png)

$4.5 < x \le 6\ \text{m}$: right part, $\xi = 6\ \text{m} - x$ measured from $B$:

$$\begin{aligned}
& \sum F_y = V + B_y = 0 \\
&\quad \Rightarrow\ V = -4.5\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_{\text{cut}} = B_y\,\xi - M = 0 \\
&\quad \Rightarrow\ M = 4.5\,\xi
\end{aligned}$$

Check: $M(4.5) = 4.5\cdot1.5 = 6.75\ \text{kNm}$ ✓

---

## Solution 10.4 - diagrams

![bg right fit](./assets/em_s11_ex4_vm.png)

$V = 0$ in region 1:

$$5.5 - 2x = 0 \ \Rightarrow\ x = 2.75\ \text{m}$$

$$\begin{aligned}
M_{max} &= 5.5\cdot2.75 - 2.75^2 \\
&\approx 7.56\ \text{kNm}
\end{aligned}$$

$V$ jumps by $F$ at $4.5\ \text{m}$; $M$ has a kink there.

---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

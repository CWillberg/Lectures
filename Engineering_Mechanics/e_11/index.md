---
marp: true
header: 'Engineering Mechanics - Seminar 11: Internal Forces III - Exam Practice'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# Internal Forces III - Exam Practice
## Engineering Mechanics - Seminar 11
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_11/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---

## Overview

- **No new theory** - a pure calculation session
- One beam type, **five variations**: pin support, roller support, a distributed load $q$ and a force $F$
- Every beam has exactly **two regions** with the coordinates $x_1$, $x_2$ shown in the sketch
- Exam type: this is the kind of beam you will meet in the written exam
- Only the tasks are given here - the solutions are discussed in the seminar

<!--
Timing (90 min): 5 min introduction, 5 x 15 min exercises (work in pairs, then compare at the board), 10 min wrap-up.
Solutions intentionally not on the slides - values in SEMINAR_PLAN.md.
-->


---

## Working procedure

1. **Free-body diagram** of the whole beam - supports replaced by their reactions, $q$ by its resultant
2. **Support reactions** from $\sum F_x = 0$, $\sum F_y = 0$, $\sum M = 0$
3. **Region 1** ($0 \le x_1 \le l_1$) and **region 2** ($0 \le x_2 \le l_2$): free-body diagram of the left part with $N$, $V$, $M$ positive
4. $\sum F_x = 0 \Rightarrow N(x_i)$, $\ \sum F_y = 0 \Rightarrow V(x_i)$, $\ \sum M_S = 0 \Rightarrow M(x_i)$
5. **Diagrams** of $N$, $V$, $M$ with all values at the region borders; $M_{max}$ where $V = 0$

<div class="merke">

**Don't forget the sketches!** Every free-body diagram counts in the exam.

</div>


---

# Exercise 11.1

![bg right fit](./assets/em_s11_ex1.png)

- $L = 6\ \text{m}$; $A$: pin support, $B$: roller support
- $q = 2\ \text{kN/m}$ over the whole length
- $F = 6\ \text{kN}$ vertical at $2\ \text{m}$ from $A$

**Find:** a) support reactions $\cdot$ b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in both regions $\cdot$ c) diagrams of $N$, $V$, $M$, position and value of $|M|_{max}$


---

# Exercise 11.2

![bg right fit](./assets/em_s11_ex2.png)

- $L = 6\ \text{m}$; $A$: pin support, $B$: roller support
- $q = 2\ \text{kN/m}$ from $A$ over $3\ \text{m}$
- $F = 4\ \text{kN}$ vertical at the end of $q$ ($3\ \text{m}$ from $A$)

**Find:** a) support reactions $\cdot$ b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in both regions $\cdot$ c) diagrams of $N$, $V$, $M$, position and value of $|M|_{max}$


---

# Exercise 11.3

![bg right fit](./assets/em_s11_ex3.png)

- Overhang: $A$: pin support, $B$: roller support $5\ \text{m}$ from $A$, free end $2\ \text{m}$ beyond $B$
- $q = 2\ \text{kN/m}$ between $A$ and $B$
- $F = 4\ \text{kN}$ vertical at the free end

**Find:** a) support reactions $\cdot$ b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in both regions $\cdot$ c) diagrams of $N$, $V$, $M$, position and value of $|M|_{max}$


---

# Exercise 11.4

![bg right fit](./assets/em_s11_ex4.png)

- $L = 8\ \text{m}$; $A$: pin support, $B$: roller support
- $q = 1.5\ \text{kN/m}$ from $F$ to $B$ ($5\ \text{m}$)
- $F = 6\ \text{kN}$ at $3\ \text{m}$ from $A$, downwards to the right at $60^\circ$ to the beam axis

**Find:** a) support reactions $\cdot$ b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in both regions $\cdot$ c) diagrams of $N$, $V$, $M$, position and value of $|M|_{max}$


---

# Exercise 11.5

![bg right fit](./assets/em_s11_ex5.png)

- $L = 6\ \text{m}$; $A$: roller, $B$: pin support
- $H = 4\ \text{kN}$ at $A$, horizontal to the left
- $F = 4\ \text{kN}$ at $2\ \text{m}$, $60^\circ$ to the axis
- $q = 3\ \text{kN/m}$ from $F$ to $B$

**Find:** a) support reactions $\cdot$ b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in both regions $\cdot$ c) diagrams of $N$, $V$, $M$, position and value of $|M|_{max}$


---

## Before you hand in

- Is every free-body diagram drawn - whole beam **and** the left part for each region?
- Do the reactions satisfy **all three** equilibrium equations?
- Is $N$ determined in both regions (also if it is zero)?
- Does $V$ jump by the force at every point load and support?
- Do $N$, $V$ and $M$ from both regions agree at the border $x_1 = l_1$, $x_2 = 0$?

<div class="hinweis">

Exam tip: the slope of $M$ equals $V$. A quick look at the $V$ diagram tells you where $M$ rises, falls and has its maximum.

</div>


---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

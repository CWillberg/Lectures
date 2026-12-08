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
- Exam type: this is the kind of beam you will meet in the written exam
- Use the methods from Seminars 9 and 10
- Only the tasks are given here - the solutions are discussed in the seminar

<!--
Timing (90 min): 5 min introduction, 5 x 15 min exercises (work in pairs, then compare at the board), 10 min wrap-up.
Solutions intentionally not on the slides - values in SEMINAR_PLAN.md.
-->

---

## Working procedure

1. **Free-body diagram** of the whole beam - replace supports by their reactions, $q$ by its resultant
2. **Support reactions** from $\sum F_x = 0$, $\sum F_y = 0$, $\sum M = 0$
3. **Regions**: a new region starts at every force, support and start/end of $q$
4. **One cut per region** with a free-body diagram - $V(x)$ and $M(x)$
5. **Diagrams** of $V$ and $M$ with all values at the region borders
6. $M_{max}$: where $V = 0$ or $V$ changes sign

<div class="merke">

**Don't forget the sketches!** Every free-body diagram counts in the exam.

</div>

---

# Exercise 11.1

![bg right fit](./assets/em_s12_ex1.png)

$L = 6\ \text{m}$; $A$: pin support, $B$: roller support

- $q = 3\ \text{kN/m}$ from $A$ over $4\ \text{m}$
- $F = 5\ \text{kN}$ vertical at $5\ \text{m}$ from $A$

**Find:** a) support reactions $\cdot$ b) $V(x)$, $M(x)$ in all regions $\cdot$ c) $V$ and $M$ diagrams, $M_{max}$

---

# Exercise 11.2

![bg right fit](./assets/em_s12_ex2.png)

$L = 6\ \text{m}$; $A$: pin support, $B$: roller support

- $F = 8\ \text{kN}$ vertical at $2\ \text{m}$ from $A$
- $q = 2\ \text{kN/m}$ over the last $3\ \text{m}$

**Find:** a) support reactions $\cdot$ b) $V(x)$, $M(x)$ in all regions $\cdot$ c) $V$ and $M$ diagrams, $M_{max}$

---

# Exercise 11.3

![bg right fit](./assets/em_s12_ex3.png)

Overhang: $A$: pin support, $B$: roller support $5\ \text{m}$ from $A$, free end $2\ \text{m}$ beyond $B$

- $q = 2\ \text{kN/m}$ between $A$ and $B$
- $F = 4\ \text{kN}$ vertical at the free end

**Find:** a) support reactions $\cdot$ b) $V(x)$, $M(x)$ in both regions $\cdot$ c) diagrams - where is $|M|$ largest?

---

# Exercise 11.4

![bg right fit](./assets/em_s12_ex4.png)

$L = 8\ \text{m}$; $A$: pin support, $B$: roller support

- $F = 6\ \text{kN}$ at $2\ \text{m}$ from $A$, downwards to the right at $60^\circ$ to the beam axis
- $q = 1.5\ \text{kN/m}$ over the last $4\ \text{m}$

**Find:** a) components of $F$ $\cdot$ b) support reactions $\cdot$ c) $N(x)$, $V(x)$, $M(x)$ in all regions, diagrams, $M_{max}$

---

# Exercise 11.5

![bg right fit](./assets/em_s12_ex5.png)

$L = 6\ \text{m}$; supports **swapped**: $A$: roller support, $B$: pin support

- $F = 3\ \text{kN}$ vertical at $1\ \text{m}$ from $A$
- $q = 4\ \text{kN/m}$ over the last $4\ \text{m}$

**Find:** a) support reactions $\cdot$ b) $V(x)$, $M(x)$ in all regions $\cdot$ c) $V$ and $M$ diagrams, $M_{max}$

---

## Before you hand in

- Is every free-body diagram drawn - whole beam **and** one cut per region?
- Do the reactions satisfy **all three** equilibrium equations?
- Does $V$ jump by the force at every point load and support?
- Is $M = 0$ at a support at the beam end and at a free end?
- Do $V$ and $M$ from neighbouring regions agree at the borders?

<div class="hinweis">

Exam tip: the slope of $M$ equals $V$. A quick look at the $V$ diagram tells you where $M$ rises, falls and has its maximum.

</div>

---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

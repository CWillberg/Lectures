---
marp: true
header: 'Engineering Mechanics - Seminar 13: Bending Stress'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# Bending Stress
## Engineering Mechanics - Seminar 13
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_13/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---

## Overview

- From the internal moment $M$ (Seminars 9-11) and $I_y$ (Seminar 12) to the **stress** in the beam
- Bending stress formula, neutral axis, section modulus $W$
- Design: how big must the cross-section be?
- Normal force and bending together
- Four exercises: check a beam, size a shaft, T-section, combined loading

---

# Theory

---

## Bending stress

![bg right fit](./assets/em_s13_concept.png)

A sagging moment shortens the top fibres and stretches the bottom fibres. In between lies the **neutral axis** - no strain, no stress.

$$\sigma(z) = \frac{M}{I_y}\, z$$

- linear over the height
- neutral axis passes through the **centroid** $S$
- $z$ measured from the neutral axis, positive downwards
- largest stress in the **outermost fibre**

---

## Section modulus

The largest stress occurs at the largest distance $z_{max}$:

$$\sigma_{max} = \frac{M}{I_y}\, z_{max} = \frac{M}{W_y} \qquad W_y = \frac{I_y}{z_{max}}$$

| Cross-section | $W_y$ |
|---|---|
| rectangle, width $b$, height $h$ | $\dfrac{b\,h^2}{6}$ |
| solid circle, diameter $d$ | $\dfrac{\pi\, d^3}{32}$ |
| unsymmetric section (e.g. T) | two values: $I_y / z_{top}$ and $I_y / z_{bottom}$ |

---

## Design and combined loading

**Design:** the largest stress must not exceed the allowable stress

$$\sigma_{max} = \frac{|M|_{max}}{W_y} \le \sigma_{allow} \quad\Rightarrow\quad W_{y,req} = \frac{|M|_{max}}{\sigma_{allow}}$$

**Normal force and bending** add up (superposition):

$$\sigma(z) = \frac{N}{A} + \frac{M}{I_y}\, z$$

<div class="merke">

**Procedure:** reactions → $M(x)$ diagram → $|M|_{max}$ → $I_y$, $W_y$ → $\sigma_{max}$ → compare with $\sigma_{allow}$

</div>

---

# Exercise 13.1

![bg right fit](./assets/em_s13_ex1.png)

Beam $AB$ ($L = 4\ \text{m}$): pin at $A$, roller at $B$, $F = 10\ \text{kN}$ at mid-span. Rectangular cross-section $b = 60\ \text{mm}$, $h = 120\ \text{mm}$ (upright).

**Find**
a) the largest bending moment
b) the largest bending stress
c) the stress if the beam is laid **flat**

---

## Solution 13.1 - moment

![bg right fit](./assets/em_s13_ex1_vm.png)

Symmetric: $A_y = B_y = F/2 = 5\ \text{kN}$

Largest moment under the load:

$$\begin{aligned}
M_{max} &= A_y\cdot\frac{L}{2} = 5\ \text{kN}\cdot2\ \text{m} \\
&= 10\ \text{kNm} = 10\cdot10^6\ \text{Nmm}
\end{aligned}$$

---

## Solution 13.1 - stress

![bg right fit](./assets/em_s13_concept.png)

Upright:

$$W_y = \frac{60\cdot120^2}{6} = 144\,000\ \text{mm}^3$$

$$\sigma_{max} = \frac{10\cdot10^6}{144\,000} = 69.4\ \text{MPa}$$

Flat ($b = 120$, $h = 60$):

$$W_y = \frac{120\cdot60^2}{6} = 72\,000\ \text{mm}^3$$

$$\sigma_{max} = 138.9\ \text{MPa}$$

Flat: **twice** the stress.

---

# Exercise 13.2

![bg right fit](./assets/em_s13_ex2.png)

Cantilever ($L = 2\ \text{m}$), fixed at $A$, uniform load $q = 3\ \text{kN/m}$. Solid round steel bar, $\sigma_{allow} = 120\ \text{MPa}$.

**Find**
a) the largest bending moment
b) the required diameter $d$ (round up to full mm)

---

## Solution 13.2 - moment

![bg right fit](./assets/em_s13_ex2_fbd.png)

Resultant $q L = 6\ \text{kN}$ at $L/2$:

$$\begin{aligned}
& \sum F_y = A_y - q\,L = 0 \\
&\quad \Rightarrow\ A_y = 6\ \text{kN}
\end{aligned}$$

$$\begin{aligned}
& \sum M_A = M_A - q\,L\cdot\tfrac{L}{2} = 0 \\
&\quad \Rightarrow\ M_A = 6\ \text{kNm}
\end{aligned}$$

$|M|_{max} = 6\ \text{kNm}$ at the clamp (hogging).

---

## Solution 13.2 - diameter

![bg right fit](./assets/em_s13_ex2.png)

$$W_{req} = \frac{6\cdot10^6\ \text{Nmm}}{120\ \text{MPa}} = 50\,000\ \text{mm}^3$$

$$\begin{aligned}
d &\ge \sqrt[3]{\frac{32\,W_{req}}{\pi}} = \sqrt[3]{509\,000} \\
&= 79.9\ \text{mm} \ \Rightarrow\ d = 80\ \text{mm}
\end{aligned}$$

Check: $W = \pi\cdot80^3/32 = 50\,265\ \text{mm}^3$, $\ \sigma = 119.4\ \text{MPa} \le 120\ \text{MPa}$ ✓

---

# Exercise 13.3

![bg right fit](./assets/em_s13_ex3.png)

The T-section of Exercise 12.2 ($I_y = 3.14\cdot10^6\ \text{mm}^4$, centroid $32.2\ \text{mm}$ below the top edge) carries a sagging moment $M = 2\ \text{kNm}$.

**Find**
a) the stress in the top and in the bottom fibre
b) which fibre is critical?

---

## Solution 13.3

![bg right fit](./assets/em_s13_ex3.png)

Top fibre $z = -32.2\ \text{mm}$, bottom fibre $z = +67.8\ \text{mm}$:

$$\sigma_{top} = \frac{2\cdot10^6}{3.14\cdot10^6}\cdot(-32.2) = -20.5\ \text{MPa}$$

$$\sigma_{bottom} = \frac{2\cdot10^6}{3.14\cdot10^6}\cdot67.8 = +43.1\ \text{MPa}$$

The bottom fibre (tension) is critical - it is farther from the neutral axis. For brittle materials (cast iron, concrete), place the flange on the **tension** side.

---

# Exercise 13.4

![bg right fit](./assets/em_s13_ex4.png)

A rectangular bar $b = 40\ \text{mm}$, $h = 80\ \text{mm}$ carries a tensile force $N = 48\ \text{kN}$ and a sagging moment $M = 1.6\ \text{kNm}$.

**Find**
a) the stress from $N$ and from $M$ alone
b) the resulting stress in the top and bottom fibre

---

## Solution 13.4

![bg right fit](./assets/em_s13_ex4.png)

$A = 3200\ \text{mm}^2$, $\ W_y = \dfrac{40\cdot80^2}{6} = 42\,667\ \text{mm}^3$

$$\frac{N}{A} = \frac{48\,000}{3200} = 15\ \text{MPa}$$

$$\frac{M}{W_y} = \frac{1.6\cdot10^6}{42\,667} = 37.5\ \text{MPa}$$

$$\sigma_{bottom} = 15 + 37.5 = 52.5\ \text{MPa}$$

$$\sigma_{top} = 15 - 37.5 = -22.5\ \text{MPa}$$

The neutral axis is **shifted** - it no longer passes through the centroid.

---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

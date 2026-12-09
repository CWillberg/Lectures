---
marp: true
header: 'Engineering Mechanics - Seminar 12: Second Moment of Area'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# Second Moment of Area
## Engineering Mechanics - Seminar 12
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_12/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---

## Overview

- Why the **shape** of a cross-section decides how well a beam carries bending
- Definition of the second moment of area $I_y$
- Standard shapes, centroid of composite sections, **parallel-axis theorem** (Steiner)
- Four exercises: rectangle, T-section, I-beam, tube

Next seminar: with $I_y$ we can compute the **bending stress**.

---

# Theory

---

## Why the shape matters

Take a wooden ruler and bend it - once **flat**, once **upright**.

- same material, same cross-sectional area $A$
- upright it is many times **stiffer and stronger**

The area alone does not describe the resistance to bending. What counts is **how far** the material lies from the bending axis - material far away carries much more.

<div class="merke">

Material far from the axis counts with the **square** of its distance: $I_y = \int z^2\,dA$

</div>

---

## Definition

![bg right fit](./assets/em_s12_concept.png)

Second moment of area about the $y$-axis through the centroid $S$:

$$I_y = \int_A z^2\, dA$$

- $z$: distance of the area element $dA$ from the axis
- unit: $\text{mm}^4$ (or $\text{cm}^4$)
- always **positive**
- depends on the **axis**: upright and flat rectangle give different values

---

## Standard shapes

| Cross-section | $I_y$ (axis through $S$) |
|---|---|
| rectangle, width $b$, height $h$ | $\dfrac{b\,h^3}{12}$ |
| solid circle, diameter $d$ | $\dfrac{\pi\, d^4}{64}$ |
| tube, outer $D$, inner $d_i$ | $\dfrac{\pi\,(D^4 - d_i^4)}{64}$ |

$h$ is the dimension **perpendicular** to the bending axis - it enters with the **third power**.

---

## Parallel-axis theorem (Steiner)

![bg right fit](./assets/em_s12_steiner.png)

Moment of inertia about an axis $y$ parallel to the centroidal axis $y_S$ at distance $a$:

$$I_y = I_S + A\,a^2$$

- $I_S$: about the part's **own** centroid
- $A\,a^2$: **Steiner term** - always added
- the smallest $I$ of all parallel axes is the one through the centroid

---

## Procedure for composite sections

1. Split the section into simple parts $i$ (rectangles, circles)
2. **Centroid** of the whole section:
$$z_S = \frac{\sum A_i\, z_i}{\sum A_i}$$
3. Distance of each part's centroid from $S$: $a_i = z_i - z_S$
4. **Sum** with Steiner:
$$I_y = \sum \left( I_i + A_i\, a_i^2 \right)$$

Holes or cut-outs: subtract their $I_i + A_i a_i^2$.

---

# Exercise 12.1

![bg right fit](./assets/em_s12_ex1.png)

A rectangular wooden beam $40\ \text{mm} \times 120\ \text{mm}$ is used (a) upright and (b) flat.

**Find**
a) $I_y$ for both orientations
b) the ratio $I_a / I_b$

---

## Solution 12.1

![bg right fit](./assets/em_s12_ex1.png)

(a) upright: $b = 40$, $h = 120$

$$I_a = \frac{40\cdot120^3}{12} = 5.76\cdot10^6\ \text{mm}^4$$

(b) flat: $b = 120$, $h = 40$

$$I_b = \frac{120\cdot40^3}{12} = 0.64\cdot10^6\ \text{mm}^4$$

$$\frac{I_a}{I_b} = \left(\frac{120}{40}\right)^2 = 9$$

Same area - **9 times** the bending stiffness upright.

---

# Exercise 12.2

![bg right fit](./assets/em_s12_ex2.png)

T-section: flange $100 \times 20\ \text{mm}$, web $20 \times 80\ \text{mm}$.

**Find**
a) the position $z_S$ of the centroid (from the top edge)
b) the second moment of area $I_y$ about the horizontal axis through $S$

---

## Solution 12.2 - centroid

![bg right fit](./assets/em_s12_ex2_sol.png)

| Part | $A_i$ in $\text{mm}^2$ | $z_i$ in mm | $A_i z_i$ in $\text{mm}^3$ |
|---|---|---|---|
| 2 flange | 2000 | 10 | 20 000 |
| 1 web | 1600 | 60 | 96 000 |
| $\sum$ | 3600 | | 116 000 |

$$z_S = \frac{116\,000}{3600} = 32.2\ \text{mm}$$

The centroid lies close to the flange - most of the area is there.

---

## Solution 12.2 - Steiner

![bg right fit](./assets/em_s12_ex2_sol.png)

$a_2 = 32.2 - 10 = 22.2\ \text{mm}$, $\ a_1 = 60 - 32.2 = 27.8\ \text{mm}$

$$\begin{aligned}
I_2 &= \tfrac{100\cdot20^3}{12} + 2000\cdot22.2^2 \\
&= 0.067\cdot10^6 + 0.988\cdot10^6
\end{aligned}$$

$$\begin{aligned}
I_1 &= \tfrac{20\cdot80^3}{12} + 1600\cdot27.8^2 \\
&= 0.853\cdot10^6 + 1.235\cdot10^6
\end{aligned}$$

$$I_y = I_1 + I_2 = 3.14\cdot10^6\ \text{mm}^4$$

---

# Exercise 12.3

![bg right fit](./assets/em_s12_ex3.png)

Symmetric I-beam: height $200\ \text{mm}$, flanges $100 \times 10\ \text{mm}$, web thickness $10\ \text{mm}$.

**Find**
a) $I_y$ - use the **subtraction method**
b) compare with a square solid section of the same area

---

## Solution 12.3

![bg right fit](./assets/em_s12_ex3_sol.png)

Outer rectangle minus two cut-outs $45 \times 180$:

$$\begin{aligned}
I_y &= \frac{100\cdot200^3}{12} - 2\cdot\frac{45\cdot180^3}{12} \\
&= 66.7\cdot10^6 - 43.7\cdot10^6 \\
&= 22.9\cdot10^6\ \text{mm}^4
\end{aligned}$$

Area $A = 2\cdot1000 + 1800 = 3800\ \text{mm}^2$ → square side $61.6\ \text{mm}$:

$$I_\square = \frac{61.6^4}{12} = 1.2\cdot10^6\ \text{mm}^4$$

The I-beam is **19 times** stiffer with the same material.

---

# Exercise 12.4

![bg right fit](./assets/em_s12_ex4.png)

A solid shaft $d = 40\ \text{mm}$ is to be replaced by a tube with $D = 60\ \text{mm}$ and the **same area** (same weight).

**Find**
a) the inner diameter $d_i$ of the tube
b) $I_y$ of both, and the ratio

---

## Solution 12.4

![bg right fit](./assets/em_s12_ex4.png)

Same area: $D^2 - d_i^2 = d^2$

$$d_i = \sqrt{60^2 - 40^2} = 44.7\ \text{mm}$$

$$I_{solid} = \frac{\pi\cdot40^4}{64} = 0.126\cdot10^6\ \text{mm}^4$$

$$\begin{aligned}
I_{tube} &= \frac{\pi\,(60^4 - 44.7^4)}{64} \\
&= 0.440\cdot10^6\ \text{mm}^4
\end{aligned}$$

Ratio $3.5$ - this is why shafts, bicycle frames and masts are **tubes**.

---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

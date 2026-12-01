---
marp: true
header: 'Engineering Mechanics - Seminar 5: Trusses I - Method of Joints'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# Trusses I - Method of Joints
## Engineering Mechanics - Seminar 5
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_05/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---

## Trusses in practice - bridges

<div style="display:flex; gap:20px; justify-content:center; align-items:flex-start;">
<figure style="margin:0; text-align:center;">
<img src="https://upload.wikimedia.org/wikipedia/commons/thumb/5/54/Forth_Bridge_20140319.jpg/1280px-Forth_Bridge_20140319.jpg" style="height:360px;width:auto;max-width:none;">
<figcaption style="font-size:22px;">Forth Bridge, Scotland (1890)</figcaption>
</figure>
<figure style="margin:0; text-align:center;">
<img src="https://upload.wikimedia.org/wikipedia/commons/thumb/4/44/Solingen_--_M%C3%BCngstener_Br%C3%BCcke_%2810403938084%29.jpg/1280px-Solingen_--_M%C3%BCngstener_Br%C3%BCcke_%2810403938084%29.jpg" style="height:360px;width:auto;max-width:none;">
<figcaption style="font-size:22px;">Müngsten Bridge, Solingen (1897)</figcaption>
</figure>
</div>

Large spans from slender steel members - each member carries only tension or compression.

<div style="font-size:14px; color:#666;">Images: Suicasmo, CC BY-SA 4.0; InterCityImpress, CC BY-SA 2.0 - Wikimedia Commons</div>

---

## Trusses in practice - cranes, pylons, towers

<div style="display:flex; gap:20px; justify-content:center; align-items:flex-start;">
<figure style="margin:0; text-align:center;">
<img src="https://upload.wikimedia.org/wikipedia/commons/thumb/b/b8/Liebherr_tower_crane_at_reconstruction_of_the_GES-2_in_Moscow.jpg/1280px-Liebherr_tower_crane_at_reconstruction_of_the_GES-2_in_Moscow.jpg" style="height:380px;width:auto;max-width:none;">
<figcaption style="font-size:22px;">Tower crane jib</figcaption>
</figure>
<figure style="margin:0; text-align:center;">
<img src="https://upload.wikimedia.org/wikipedia/commons/thumb/1/16/Electricity_Pylon_-_Norris_Dam%2C_Rocky_Top%2C_Tennessee_-_March_8%2C_2015.jpg/1280px-Electricity_Pylon_-_Norris_Dam%2C_Rocky_Top%2C_Tennessee_-_March_8%2C_2015.jpg" style="height:380px;width:auto;max-width:none;">
<figcaption style="font-size:22px;">Transmission pylon</figcaption>
</figure>
<figure style="margin:0; text-align:center;">
<img src="https://upload.wikimedia.org/wikipedia/commons/thumb/a/a8/Tour_Eiffel_Wikimedia_Commons.jpg/1280px-Tour_Eiffel_Wikimedia_Commons.jpg" style="height:380px;width:auto;max-width:none;">
<figcaption style="font-size:22px;">Eiffel Tower (1889)</figcaption>
</figure>
</div>

<div style="font-size:14px; color:#666;">Images: Dmitry Ivanov, CC BY-SA 4.0; Lee Ann Ratledge, CC BY 4.0; Benh Lieu Song, public domain - Wikimedia Commons</div>

---

## Overview


- **Member, bar**: a straight, slender bar connected to the rest of the structure by a pin at each end, loaded only at these ends (strut - bar under compression, tie - bar under tension)
- **Truss**: a structure built only from such members, joined at pin joints
- Why every member carries **only axial force** (tension or compression) - a so-called **two-force member**
- Static determinacy: $m+r=2j$ with $m$ = number of members, $r$ = number of support reactions, $j$ = number of joints
- The **method of joints** - the concurrent-force method from Seminar 1, applied joint by joint
- Two shortcut rules for spotting **zero-force members**
- Three worked examples

---

# Theory

---

## What is a truss?


![bg right fit](./assets/em_s05_concept.png)

- **Member, bar**: straight, slender bar (length ≫ cross-section) with a pin at each end
- Straight members connected at **pin joints**
- **Idealization:** loads/reactions act **only at joints**; pins frictionless, member weight neglected
- Consequence: every member is a **two-force member** - force acts **only along its axis**

---

## Static determinacy of a truss

For a 2D truss:
- $m$ = number of **members** → one unknown force each
- $r$ = number of **support reactions**, e.g. pin = 2, roller = 1
- $j$ = number of **joints**, including the support joints

$$m + r = 2j \quad\Rightarrow\quad \textbf{statically determinate}$$

Each joint gives 2 equilibrium equations ($\sum F_x=0$, $\sum F_y=0$) - a concurrent force system, same method as Seminar 1. Total equations $=2j$; total unknowns $=m$ member forces $+\,r$ reactions.

All trusses in this seminar satisfy $m+r=2j$.

---

## Method of joints

1. Find the **support reactions** first (whole truss, Seminar 3 method)
2. Pick a joint with **at most 2 unknown** member forces
3. Draw that joint's free-body diagram: reactions/loads **and** member forces, assumed in **tension** (pulling away from the joint)
4. Apply $\sum F_x=0$, $\sum F_y=0$ - a concurrent system, solve for the 2 unknowns
5. Move to the next joint that now has $\le2$ unknowns; repeat until all members are solved

A **positive** result confirms tension; a **negative** result means the member is actually in **compression**.

---

## Zero-force members - two shortcuts

![bg right fit](./assets/em_s05_zero_force_rules.png)

Spotting these *before* solving saves work - but when in doubt, the joint equations always confirm them automatically (Exercise 5.2).

---

# Exercise 5.1

Truss $ABC$: **pin** at $A$, **roller** at $B$, apex $C$ above the midpoint. Base $4\ \text{m}$, height $3\ \text{m}$; both inclined members make $\theta = 56.3^\circ$ with the horizontal. A vertical load $P=1000\ \text{N}$ acts at $C$.

**Find** the support reactions and all member forces $S_{AB}$, $S_{AC}$, $S_{BC}$.

![bg right fit](./assets/em_s05_ex1_truss.png)

---

## Solution 5.1 - reactions

![bg right fit](./assets/em_s05_ex1_fbd.png)

Whole truss cut free, supports replaced by $A_x$, $A_y$, $B_y$:

$$\begin{aligned}
& \sum M_A = B_y\cdot4 - P\cdot2=0 \\
&\quad \Rightarrow\ \boxed{B_y=500\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = A_y+B_y-P=0 \\
&\quad \Rightarrow\ \boxed{A_y=500\ \text{N}} \\
& \boxed{A_x=0}
\end{aligned}$$

Both inclined members make $\theta = 56.3^\circ$ with the horizontal (given): $\sin\theta=0.8321,\ \cos\theta=0.5547$.

---

## Solution 5.1 - joint B

Joint $B$ has only 2 unknowns ($S_{AB}$, $S_{BC}$) - start here.

![bg right fit](./assets/em_s05_ex1_jointB.png)

$$\begin{aligned}
& \sum F_y = B_y + S_{BC}\sin\theta = 0 \\
&\quad \Rightarrow\ S_{BC}=\frac{-500}{0.8321} \\
&\quad \phantom{\Rightarrow\ S_{BC}} \approx\boxed{-601.0\ \text{N} \;(\text{C})}
\end{aligned}$$
$$\begin{aligned}
& \sum F_x = -S_{AB} - S_{BC}\cos\theta = 0 \\
&\quad \Rightarrow\ S_{AB}=-S_{BC}\cos\theta \\
&\quad \phantom{\Rightarrow\ S_{AB}} \approx\boxed{333.3\ \text{N} \;(\text{T})}
\end{aligned}$$

---

## Solution 5.1 - joint A

With $S_{AB}$ now known, joint $A$ has only 1 new unknown, $S_{AC}$.

![bg right fit](./assets/em_s05_ex1_jointA.png)

$$\begin{aligned}
& \sum F_y = A_y + S_{AC}\sin\theta = 0 \\
&\quad \Rightarrow\ S_{AC}\approx\boxed{-601.0\ \text{N} \;(\text{C})}
\end{aligned}$$

Matches $S_{BC}$ by symmetry - the bottom chord $AB$ is in **tension**, both inclined legs are in **compression**, as expected for an A-frame carrying a downward apex load.

---

# Exercise 5.2

Truss $A$–$B$–$C$–$D$: **pin** at $A$, **roller** at $C$, bottom chord $AB=BC=2\ \text{m}$, apex $D$ at height $2\ \text{m}$, $1\ \text{m}$ to the right of $A$ (not above the centre). Angles with the horizontal: $AD$: $63.4^\circ$, $BD$: $116.6^\circ$ (measured from $BC$), $CD$: $33.7^\circ$. A vertical load $P=1200\ \text{N}$ acts at $D$.

**Find** all 5 member forces.

![bg right fit](./assets/em_s05_ex2_truss.png)

---

## Solution 5.2 - reactions

![bg right fit](./assets/em_s05_ex2_fbd.png)

Whole truss cut free:

$$\begin{aligned}
& \sum M_A = C_y\cdot4 - P\cdot1=0 \\
&\quad \Rightarrow\ \boxed{C_y=300\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = A_y + C_y - P = 0 \\
&\quad \Rightarrow\ \boxed{A_y=900\ \text{N}}, \quad \boxed{A_x=0}
\end{aligned}$$

---

## Solution 5.2 - joint A

![bg right fit](./assets/em_s05_ex2_jointA.png)

$AD$ at $63.4^\circ$: $\sin=0.8944,\ \cos=0.4472$

$$\begin{aligned}
& \sum F_y = A_y + S_{AD}\sin63.4^\circ = 0 \\
&\quad \Rightarrow\ S_{AD}\approx\boxed{-1006.2\ \text{N}\;(\text{C})}
\end{aligned}$$
$$\begin{aligned}
& \sum F_x = A_x + S_{AB} \\
&\quad + S_{AD}\cos63.4^\circ = 0 \\
&\quad \Rightarrow\ S_{AB}\approx\boxed{450.0\ \text{N}\;(\text{T})}
\end{aligned}$$

---

## Solution 5.2 - joint C

![bg right fit](./assets/em_s05_ex2_jointC.png)

$CD$ at $33.7^\circ$: $\sin=0.5547,\ \cos=0.8321$

$$\begin{aligned}
& \sum F_y = C_y + S_{CD}\sin33.7^\circ = 0 \\
&\quad \Rightarrow\ S_{CD}\approx\boxed{-540.8\ \text{N}\;(\text{C})}
\end{aligned}$$
$$\begin{aligned}
& \sum F_x = -S_{CB} - S_{CD}\cos33.7^\circ = 0 \\
&\quad \Rightarrow\ S_{CB}\approx\boxed{450.0\ \text{N}\;(\text{T})}
\end{aligned}$$

---

## Solution 5.2 - joint D

![bg right fit](./assets/em_s05_ex2_jointD.png)

Only **one** unknown left, $S_{BD}$ ($AD$ and $BD$ both at $63.4^\circ$, $CD$ at $33.7^\circ$):

$$\begin{aligned}
\sum F_x &= -S_{AD}\cos63.4^\circ \\
&\quad + S_{BD}\cos63.4^\circ \\
&\quad + S_{CD}\cos33.7^\circ = 0
\end{aligned}$$
$$\begin{aligned}
& \Rightarrow\ 450.0 + 0.4472\,S_{BD} - 450.0 = 0 \\
&\quad \Rightarrow\ \boxed{S_{BD}=0}
\end{aligned}$$

Confirmed, not merely assumed: $BD$ is a **zero-force member**.

---

# Exercise 5.3

Truss $ABC$: **pin** at $A$, **roller** at $B$, $AB=4\ \text{m}$ (horizontal), $AC=3\ \text{m}$ (vertical, directly above $A$), $BC$ at $36.9^\circ$ to the horizontal. A **horizontal** load $P=500\ \text{N}$ acts at $C$.

**Find** the reactions and all member forces.

![bg right fit](./assets/em_s05_ex3_truss.png)

---

## Solution 5.3 - support reactions

![bg right fit](./assets/em_s05_ex3_fbd.png)

$$\begin{aligned}
& \sum M_A = B_y\cdot4 - P\cdot3=0 \\
&\quad \Rightarrow\ \boxed{B_y=375\ \text{N}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_y = A_y+B_y=0 \\
&\quad \Rightarrow\ \boxed{A_y=-375\ \text{N}} \\
& \sum F_x = A_x+P=0 \\
&\quad \Rightarrow\ \boxed{A_x=-500\ \text{N}}
\end{aligned}$$

---

## Solution 5.3 - joint B

![bg right fit](./assets/em_s05_ex3_jointB.png)

$BC$ at $36.9^\circ$: $\sin=0.6,\ \cos=0.8$

$$\begin{aligned}
& \sum F_y = B_y + S_{BC}\cdot0.6 = 0 \\
&\quad \Rightarrow\ S_{BC}\approx\boxed{-625.0\ \text{N (C)}}
\end{aligned}$$
$$\begin{aligned}
& \sum F_x = -S_{AB} - S_{BC}\cdot0.8 = 0 \\
&\quad \Rightarrow\ S_{AB}\approx\boxed{500.0\ \text{N (T)}}
\end{aligned}$$

---

## Solution 5.3 - joint A

![bg right fit](./assets/em_s05_ex3_jointA.png)

$$\begin{aligned}
& \sum F_y = A_y + S_{AC} = 0 \\
&\quad \Rightarrow\ S_{AC}=\boxed{375.0\ \text{N (T)}}
\end{aligned}$$

Check: $\sum F_x = A_x + S_{AB} = -500 + 500 = 0$ ✓

---

<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09

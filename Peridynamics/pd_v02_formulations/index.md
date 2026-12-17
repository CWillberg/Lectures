---
marp: true
theme: h2
header: 'Peridynamics – Lecture 02: Formulations'
footer: ''
paginate: false
title: Peridynamics – Correspondence, Zero-Energy Modes, Energy-based Formulations
author: Christian Willberg
math: katex
---

<style scoped>h2 { max-width: 780px; }</style>

## Peridynamics – Formulations: from Correspondence to Energy

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_v02_formulations/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

Contact: christian.willberg@h2.de

---

<!-- paginate: true -->

## Learning objectives

<div class="kasten">

- Derive the **correspondence** model in 1D and show that it converges to $E\,u''$
- Explain where it differs from the local model – and why this creates **zero-energy modes**
- Compare the **variants that suppress** zero-energy modes
- Derive **energy-based** models (state-based, bond-based) from a strain energy density
- Show that the **FE bar is part of bond-based PD**: $\delta = \Delta x$, only direct neighbours

</div>

---

## Road map of this lecture

| Step | Formulation | Starting point | Key issue |
|---|---|---|---|
| 1 | Correspondence (CCM) | classical $\boldsymbol{\sigma}(\mathbf{F})$ | non-local $\mathbf{F}$ |
| 2 | Zero-energy modes | null space of $\mathbf{F}$ | stabilisation |
| 3 | Ordinary state-based (OSB) | energy $W(\theta, \underline{e}^d)$ | stable by construction |
| 4 | Bond-based (BB) | energy of each bond | $\nu$ fixed, FEM for $\delta=\Delta x$ |

<div class="hinweis">

Order: from what you know (stress, strain, Hooke) to what is new (energy of bonds). Seminars 03–08 follow the same order.

</div>

---

## Common frame: peridynamic equation of motion

<div class="columns">
<div>

- Point $\mathbf{x}$ interacts with all $\mathbf{x}'$ in the **horizon** $\mathcal{H}_\delta(\mathbf{x})$
- Bond $\boldsymbol{\xi} = \mathbf{x}'-\mathbf{x}$, relative displacement $\boldsymbol{\eta} = \mathbf{u}'-\mathbf{u}$
- Deformed bond $\underline{\mathbf{Y}}\langle\boldsymbol{\xi}\rangle = \boldsymbol{\xi}+\boldsymbol{\eta}$
- **Force state** $\underline{\mathbf{T}}[\mathbf{x}]\langle\boldsymbol{\xi}\rangle$: force density in bond $\boldsymbol{\xi}$, unit N/m⁶

</div>
<div>

<div class="eq">

$$\rho\,\ddot{\mathbf{u}} = \int_{\mathcal{H}} \Bigl(\underline{\mathbf{T}}[\mathbf{x}]\langle\boldsymbol{\xi}\rangle - \underline{\mathbf{T}}[\mathbf{x}']\langle-\boldsymbol{\xi}\rangle\Bigr)\,dV' + \mathbf{b}$$

</div>

The formulations differ **only** in how $\underline{\mathbf{T}}$ is computed from the deformation.

</div>
</div>

<div class="quelle">Silling et al.: J. Elasticity 88 (2007) 151–184</div>

---

## Part 1 – Correspondence (CCM)

<div class="kasten">

**Idea:** keep the classical material law $\boldsymbol{\sigma}(\boldsymbol{\varepsilon})$. Replace the local gradient $\partial\mathbf{u}/\partial\mathbf{x}$ by a **non-local deformation gradient** – a weighted average over the horizon.

</div>

<div class="columns">
<div>

**Local (FEM)**
$$\mathbf{F} = \mathbf{I} + \nabla\mathbf{u}$$
derivative at one point

</div>
<div>

**Correspondence**
$$\mathbf{F} = \Bigl[\int_{\mathcal{H}}\omega\,\underline{\mathbf{Y}}\otimes\boldsymbol{\xi}\,dV'\Bigr]\mathbf{K}^{-1}$$
least-squares fit over all bonds

</div>
</div>

---

## CCM in 1D – step 1: deformation gradient

<div class="columns">
<div>

Bar, cross-section $A$, $dV' = A\,d\xi$, weight $\omega(\xi)$:

**Shape "tensor"** (a scalar in 1D)
$$K = \int_{-\delta}^{\delta}\omega\,\xi^2\,dV'$$

**Deformation gradient** – minimise $\int\omega\,(\eta - (F-1)\,\xi)^2\,dV'$:
$$F - 1 = \frac{1}{K}\int_{-\delta}^{\delta}\omega\,\eta\,\xi\,dV'$$

</div>
<div>

Taylor series $\eta = u'\xi + \tfrac12 u''\xi^2 + \tfrac16 u'''\xi^3 + \dots$

- even powers of $\xi$ in $\eta\,\xi$ survive, odd powers cancel:

<div class="eq">

$$F - 1 = u' + \frac{u'''}{6}\,\frac{\int\omega\,\xi^4\,dV'}{K} + \dots$$

</div>

$\omega = 1$: $\;F - 1 = u' + \dfrac{\delta^2}{10}\,u''' + O(\delta^4)$

</div>
</div>

---

## CCM in 1D – step 2: force state from energy

<div class="columns">
<div>

Classical law: $\sigma = E\,(F-1)$, energy density $W = \tfrac12 E (F-1)^2$.

**Power must match** (energy equivalence):
$$\dot W = \sigma\,\dot F = \sigma\,\frac{1}{K}\int\omega\,\dot\eta\,\xi\,dV' \overset{!}{=} \int T\langle\xi\rangle\,\dot\eta\,dV'$$

</div>
<div>

<div class="eq">

$$T\langle\xi\rangle = \frac{\omega\,\sigma\,\xi}{K}$$

</div>

Internal force density (with $T[x']\langle-\xi\rangle = -\omega\,\sigma(x')\,\xi/K$):

$$L(x) = \int_{-\delta}^{\delta}\frac{\omega\,\xi}{K}\Bigl(\sigma(x) + \sigma(x+\xi)\Bigr)dV'$$

</div>
</div>

<div class="hinweis">

In 3D the same argument gives $\underline{\mathbf{T}} = \omega\,\mathbf{P}\,\mathbf{K}^{-1}\boldsymbol{\xi}$ with the first Piola–Kirchhoff stress $\mathbf{P}$.

</div>

---

## CCM in 1D – step 3: convergence

<div class="columns">
<div>

Taylor series of $\sigma(x+\xi)$ in $L(x)$:

$$L = \frac{1}{K}\int\omega\,\xi\Bigl(2\sigma + \sigma'\xi + \tfrac12\sigma''\xi^2 + \tfrac16\sigma'''\xi^3\Bigr)dV'$$

odd terms vanish, $\int\omega\,\xi^2\,dV' = K$:

$$L = \sigma' + \frac{\delta^2}{10}\,\sigma''' + O(\delta^4)$$

</div>
<div>

With $\sigma = E\,(F-1)$ from step 1:

<div class="eq">

$$L = E\,u'' + \frac{E\,\delta^2}{5}\,u'''' + O(\delta^4)$$

</div>

- $\delta \to 0$: **classical** equilibrium $E\,u'' + b = 0$
- the error is of order $\delta^2$
- for a linear field $u$: $F$ and $L$ are **exact** for every $\delta$ (patch test)

</div>
</div>

---

## Where is the difference? Discrete CCM with $m = 1$

<div class="columns">
<div>

Grid $\Delta x$, $\delta = \Delta x$: neighbours $i\pm1$, $V = A\Delta x$

$$F_i - 1 = \frac{u_{i+1} - u_{i-1}}{2\Delta x}$$

= **central difference** over $2\Delta x$; point $i$ itself does not appear.

$$L_i = \frac{\sigma_{i+1} - \sigma_{i-1}}{2\Delta x} = E\,\frac{u_{i+2} - 2u_i + u_{i-2}}{4\Delta x^2}$$

</div>
<div>

Compare FEM (linear bar, lumped mass):

$$L_i = E\,\frac{u_{i+1} - 2u_i + u_{i-1}}{\Delta x^2}$$

<div class="merke">

CCM couples $i$ only with $i\pm2$: even and odd points form **two separate chains**. A displacement of one chain against the other costs **no energy**.

</div>

</div>
</div>

---

## Convergence in the 1D study

<div class="columns">
<div>

Bar $[0,1]$, $u_\text{ex} = \sin\pi x$, $m = 3$ fixed, $\delta \to 0$, boundary values prescribed in a layer of $2\delta$.

| Model | error at $\delta = 0.019$ |
|---|---|
| BB, $c$ from integral | $2.5\cdot10^{-1}$ |
| BB, $c$ discrete | $1.9\cdot10^{-4}$ |
| CCM | $9.9\cdot10^{-4}$ |
| CCM + penalty | $2.3\cdot10^{-4}$ |

</div>
<div>

![w:560](./assets/fig_convergence.png)

</div>
</div>

<div class="quelle">Script: <code>assets/study1d.py</code> (nodal quadrature, $\omega = 1$)</div>

---

## Reading the convergence plot

<div class="columns">
<div>

- Consistent models converge with $\delta^2$ – as derived
- **BB, $c$ from the integral:** no convergence – $\sum|\xi|V$ is $(m+1)/m$ times $\int|\xi|\,dV$
- **CCM** passes the patch test for every $m$: $K$ uses the same sum as $F$
- CCM without control is less accurate: the boundary layer excites the zero-energy mode

</div>
<div>

<div class="merke">

Two different questions:
- **$\delta \to 0$**: does PD approach the local model? (yes, $O(\delta^2)$)
- **$\Delta x \to 0$ at fixed $\delta$**: does the sum approach the integral? (Lecture 04)

</div>

</div>
</div>

---

## CCM in 2D/3D – algorithm

| Step | Operation | Formula |
|---|---|---|
| 1 | Shape tensor (once) | $\mathbf{K} = \int_{\mathcal{H}} \omega\,\boldsymbol{\xi}\otimes\boldsymbol{\xi}\,dV'$ |
| 2 | Deformation gradient | $\mathbf{F} = \bigl[\int_{\mathcal{H}} \omega\,\underline{\mathbf{Y}}\otimes\boldsymbol{\xi}\,dV'\bigr]\mathbf{K}^{-1}$ |
| 3 | Strain | $\boldsymbol{\varepsilon} = \tfrac12(\mathbf{F}+\mathbf{F}^T) - \mathbf{I}$ |
| 4 | Stress (any classical law) | $\boldsymbol{\sigma} = \mathbb{C}:\boldsymbol{\varepsilon}$, plasticity, … |
| 5 | Force state | $\underline{\mathbf{T}}\langle\boldsymbol{\xi}\rangle = \omega\,\mathbf{P}\,\mathbf{K}^{-1}\boldsymbol{\xi}$ |
| 6 | Internal force | $\int_{\mathcal{H}}(\underline{\mathbf{T}}\langle\boldsymbol{\xi}\rangle - \underline{\mathbf{T}}'\langle-\boldsymbol{\xi}\rangle)\,dV'$ |

<div class="hinweis">

CCM = non-ordinary state-based (NOSB) with a classical law: $\underline{\mathbf{T}}$ is **not** parallel to the bond. Any FE material model can be used.

</div>

---

## Part 2 – Zero-energy modes

<div class="kasten">

**Definition:** a displacement field that is **not** a rigid-body motion, but gives $\mathbf{F} = \mathbf{I}$ at every point. Then $\boldsymbol{\sigma} = \mathbf{0}$, $W = 0$ – no restoring force.

</div>

<div class="columns">
<div>

- The averaging $\mathbf{u} \mapsto \mathbf{F}$ has a **null space** larger than the rigid-body motions
- Same effect as **hourglass modes** of reduced-integration finite elements
- Excited by point loads, contact, cracks, boundaries, impact

</div>
<div>

Split the deformed bond:
$$\underline{\mathbf{Y}}\langle\boldsymbol{\xi}\rangle = \mathbf{F}\boldsymbol{\xi} + \underline{\mathbf{z}}\langle\boldsymbol{\xi}\rangle$$

The **non-uniform part** $\underline{\mathbf{z}}$ enters neither $\mathbf{F}$ nor $W$ – it is invisible to the material model.

</div>
</div>

---

## The 1D sawtooth mode

<div class="columns">
<div>

Displacement $u_j = (-1)^j\,a$ on a regular grid:

- **odd** distance $n\Delta x$: $\eta = -2a(-1)^i$; **even**: $\eta = 0$
- bonds $\pm n\Delta x$: **same** $\eta$, opposite $\xi$

$$\sum_j \eta_{ij}\,\xi_{ij}\,V_j = 0 \;\Rightarrow\; F_i = 1$$

holds for **every** $m$ – not only for $m=1$.

</div>
<div>

![w:560](./assets/fig_zem_chain.png)

</div>
</div>

---

## Consequence: point load on a CCM bar

<div class="columns">
<div>

Bar fixed at both ends, force $F$ at the centre, $m = 1$:

- the load acts on the **even** chain only
- the odd chain stays at $u = 0$
- the even chain has spacing $2\Delta x$ → displacement **twice** the exact value
- with penalty control: exact nodal values

</div>
<div>

![w:560](./assets/fig_zem_solution.png)

</div>
</div>

<div class="quelle">Script: <code>assets/study1d.py</code></div>

---

## Zero-energy modes in the wave picture

<div class="columns">
<div>

Apply a wave $u = \cos(kx)$ and compute the restoring force $L = -\lambda\,u$:

- local: $\lambda = E\,k^2$
- BB, $m=1$ (= FEM): $\lambda = \tfrac{4E}{\Delta x^2}\sin^2\tfrac{k\Delta x}{2}$
- CCM: $\lambda = E\,S^2$, $\ S = \tfrac{1}{K}\sum\xi\sin(k\xi)\,V$

$k\Delta x = \pi$ is the sawtooth: $\sin(n\pi) = 0 \Rightarrow \lambda = 0$.

</div>
<div>

![w:560](./assets/fig_dispersion.png)

</div>
</div>

---

## Zero-energy modes in 2D

<div class="columns">
<div>

Checkerboard mode $\mathbf{u}_{ij} = (-1)^{i+j}a\,(1,1)$:

- direct neighbours move opposite, diagonal ones equally
- $\sum\omega\,\underline{\mathbf{Y}}\otimes\boldsymbol{\xi}\,V = \mathbf{K}$ → $\mathbf{F} = \mathbf{I}$
- 2D/3D: **several** such modes

**PeriLab plate (Seminar 04):** without control 3 % noise – $u_x$ is the 1D sawtooth $(-1)^i$; with control 0.03 %.

</div>
<div>

![w:560](./assets/fig_hourglass.png)

</div>
</div>

---

## Suppressing zero-energy modes – overview

| Variant | Idea | Drawback |
|---|---|---|
| **Penalty on $\underline{\mathbf{z}}$** (cheap) | force against non-uniform part | parameter $G_z$ |
| **Hybrid with BB** (cheap) | add a fraction $\alpha$ of BB forces | changes $E$, $\nu$ |
| **Bond-associated $\mathbf{F}$** | one $\mathbf{F}$ per bond, $\mathcal{H}_i\cap\mathcal{H}_j$ | memory, cost |
| **Higher order, stress points** | better quadrature of $\mathbf{F}$ | complex |
| **Energy-based model** | OSB/BB, no $\mathbf{F}$ | no classical law |

<div class="quelle">Silling 2017; Littlewood 2011; Breitenfeld et al. 2014; Chen 2018; Breitzman, Dayal 2018; Yaghoobi, Chorzepa 2017; Luo, Sundararaghavan 2018 – full references on the last slide</div>

---

## Variant 1: penalty on the non-uniform part

<div class="columns">
<div>

Add a bond force against $\underline{\mathbf{z}} = \underline{\mathbf{Y}} - \mathbf{F}\boldsymbol{\xi}$:

<div class="eq">

$$\underline{\mathbf{T}}_\text{stab} = \underline{\mathbf{T}} + G_z\,\omega\;\mathbb{C}\,\mathbf{K}^{-1}\,\underline{\mathbf{z}}$$

</div>

1D:
$$T_\text{stab} = \frac{\omega\,\xi}{K}\,\sigma + G_z\,\frac{E\,\omega}{K}\,\bigl(\eta - (F-1)\,\xi\bigr)$$

</div>
<div>

- $\underline{\mathbf{z}} = \mathbf{0}$ for every linear field → **patch test** still passed
- stiffness from the material ($\mathbb{C}$), no extra unit
- PeriLab: `Zero Energy Control: "Global"` with $G_z = 1$, i.e. stiffness $\mathbb{C}\,\mathbf{K}^{-1}$
- too large $G_z$: the model becomes stiffer for non-uniform fields (bending, crack tips)

</div>
</div>

<div class="quelle">Silling: CMAME 322 (2017) 42–57; Littlewood: ASME IMECE 2011</div>

---

## Variants 2 and 3: hybrid and bond-associated

<div class="columns">
<div>

**Hybrid with bond-based**

$$L = (1-\alpha)\,L_\text{CCM} + \alpha\,L_\text{BB}$$

- BB springs see the sawtooth ($\lambda_\text{BB}(\pi) > 0$)
- small $\alpha$ (5–10 %) is enough to remove the null space
- $\alpha$ moves $\nu$ towards $1/4$ – the material law is no longer exact

</div>
<div>

**Bond-associated deformation gradient**

- for bond $ij$: $\mathbf{F}_{ij}$ from the neighbours of $i$ that also lie in $\mathcal{H}_j$
- each bond has its **own** stress $\boldsymbol{\sigma}(\mathbf{F}_{ij})$
- the sawtooth no longer averages out: the bond horizon is **not symmetric**
- more memory: one $\mathbf{F}$ per bond

</div>
</div>

<div class="quelle">Chen: Mech. Res. Commun. 90 (2018) 34–41; Breitzman, Dayal: JMPS 110 (2018) 192–204</div>

---

## Comparing the variants (1D, $m = 3$)

<div class="columns wide-left">
<div>

| Variant | $\lambda(\pi)\,\delta^2/E$ | error, $\delta = 0.019$ |
|---|---|---|
| CCM | 0 | $9.9\cdot10^{-4}$ |
| + penalty | 5.1 | $2.3\cdot10^{-4}$ |
| + 10 % BB | 0.8 | $8.6\cdot10^{-4}$ |
| bond-assoc. | 2.6 | $2.8\cdot10^{-4}$ |
| BB | 8.0 | $1.9\cdot10^{-4}$ |

</div>
<div>

![w:480](./assets/fig_stabilization.png)

</div>
</div>

<div class="quelle">Script: <code>assets/study1d.py</code></div>

---

## Zero-energy modes – what to remember

<div class="kasten">

- Cause: $\mathbf{F}$ is an **average** – the map $\mathbf{u} \mapsto \mathbf{F}$ has a null space
- In 1D the sawtooth $(-1)^j a$ is a zero-energy mode for **every** horizon
- Symptoms: oscillating displacements, noisy strains, spurious damage at load points
- Cure: give the non-uniform part $\underline{\mathbf{z}}$ a stiffness (penalty, BB fraction) or use a bond-wise $\mathbf{F}$
- Check: run with and without control, compare the strain field

</div>

<div class="merke">

Energy-based formulations (next part) define the force from the energy of **each bond** – the sawtooth stretches bonds, so it always costs energy.

</div>

---

## Part 3 – Energy-based formulations

<div class="columns">
<div>

Start from a **strain energy density** of the point, written with the bonds directly:

$$W = W\bigl(\underline{\mathbf{Y}}\langle\boldsymbol{\xi}\rangle\ \ \forall\,\boldsymbol{\xi}\in\mathcal{H}\bigr)$$

Force state = derivative of the energy (Fréchet derivative):

<div class="eq">

$$\underline{\mathbf{T}} = \frac{\partial W}{\partial\underline{\mathbf{Y}}}$$

</div>

</div>
<div>

- If $W > 0$ for every non-rigid deformation: **no zero-energy modes**
- Material parameters by **energy equivalence**: $W_\text{PD} = W_\text{classical}$ for a homogeneous deformation
- **Ordinary**: $\underline{\mathbf{T}}$ parallel to the deformed bond
- **Bond-based**: $W$ is a sum of independent bond energies

</div>
</div>

---

## Ordinary state-based (OSB): energy

<div class="columns">
<div>

Extension state $\underline{e} = |\underline{\mathbf{Y}}| - |\boldsymbol{\xi}|$, weighted volume

$$m = \int_{\mathcal{H}}\omega\,|\boldsymbol{\xi}|^2\,dV'$$

**Dilatation** (volume change)
$$\theta = \frac{3}{m}\int_{\mathcal{H}}\omega\,|\boldsymbol{\xi}|\,\underline{e}\,dV'$$

Deviatoric extension $\underline{e}^d = \underline{e} - \theta\,|\boldsymbol{\xi}|/3$

</div>
<div>

Linear peridynamic solid (3D):

<div class="eq">

$$W = \frac{K\,\theta^2}{2} + \frac{15\,G}{2m}\int_{\mathcal{H}}\omega\,(\underline{e}^d)^2\,dV'$$

</div>

- volume term with bulk modulus $K$
- shape term with shear modulus $G$
- two parameters → **any** $\nu$

</div>
</div>

<div class="quelle">Silling et al.: J. Elasticity 88 (2007) 151–184</div>

---

## OSB: force state by differentiation

<div class="columns">
<div>

$\partial W/\partial\underline{e}$ with $\partial\theta/\partial\underline{e} = 3\,\omega\,|\boldsymbol{\xi}|/m$:

<div class="eq">

$$\underline{t} = \frac{3K\theta}{m}\,\omega\,|\boldsymbol{\xi}| + \frac{15G}{m}\,\omega\,\underline{e}^d$$

$$\underline{\mathbf{T}} = \underline{t}\,\frac{\underline{\mathbf{Y}}}{|\underline{\mathbf{Y}}|}$$

</div>

</div>
<div>

- force along the deformed bond (**ordinary**)
- force in one bond depends on **all** bonds through $\theta$
- sawtooth: $\underline{e} \ne 0$ in the odd bonds → $W > 0$
- PeriLab: `PD Solid Elastic` (Seminar 05)

</div>
</div>

---

## Bond-based (BB): the simplest energy

<div class="columns">
<div>

Each bond is an independent spring, micro-potential:

$$w = \tfrac12\,c\,s^2\,|\boldsymbol{\xi}|,\qquad s = \frac{|\underline{\mathbf{Y}}| - |\boldsymbol{\xi}|}{|\boldsymbol{\xi}|}$$

$$W = \frac12\int_{\mathcal{H}} w\,dV'$$

<div class="eq">

$$\mathbf{f} = \frac{\partial w}{\partial\boldsymbol{\eta}} = c\,s\,\frac{\underline{\mathbf{Y}}}{|\underline{\mathbf{Y}}|}$$

</div>

</div>
<div>

- OSB without the dilatation term
- one parameter $c$ → $\nu$ is **fixed**: $\nu = 1/4$ (3D, plane strain), $\nu = 1/3$ (plane stress)
- energy equivalence:

| | $c$ |
|---|---|
| 1D | $2E/(A\,\delta^2)$ |
| 2D plane stress | $9E/(\pi t\,\delta^3)$ |
| 3D | $12E/(\pi\,\delta^4)$ |

</div>
</div>

---

## BB in 1D: convergence to the local model

<div class="columns">
<div>

Force density in a bar ($dV' = A\,d\xi$):

$$L(x) = \int_{-\delta}^{\delta} c\,\frac{u(x+\xi) - u(x)}{|\xi|}\,A\,d\xi$$

Taylor series, odd terms cancel:

$$L = c A\Bigl[u''\!\int_0^\delta\!\xi\,d\xi + \frac{u''''}{12}\int_0^\delta\!\xi^3\,d\xi\Bigr]$$

</div>
<div>

With $c = 2E/(A\delta^2)$:

<div class="eq">

$$L = E\,u'' + \frac{E\,\delta^2}{24}\,u'''' + O(\delta^4)$$

</div>

- $\delta \to 0$: classical bar $E\,u'' + b = 0$
- same order $\delta^2$ as CCM, smaller constant ($1/24$ vs. $1/5$)
- no null space: every non-rigid $u$ stretches some bond

</div>
</div>

---

## BB with $\delta = \Delta x$: the FE bar is inside PD

<div class="columns">
<div>

Only the **direct neighbours** interact. Point $i$:

$$L_i\,V = \frac{c\,V^2}{\Delta x}\,\bigl(u_{i+1} - 2u_i + u_{i-1}\bigr)$$

Bond stiffness with discrete energy equivalence $c = E/(A\Delta x^2)$:

$$k = \frac{c\,V^2}{\Delta x} = \frac{EA}{\Delta x}\;\begin{bmatrix}1 & -1\\-1 & 1\end{bmatrix}$$

= stiffness matrix of the **linear FE bar element**.

</div>
<div>

![w:560](./assets/fig_bb_fem.png)

<div class="merke">

$\delta \to \Delta x$: PD = FEM with lumped mass. $\delta > \Delta x$: FEM plus long-range bonds.

</div>

</div>
</div>

---

## Discrete energy equivalence

<div class="columns">
<div>

The integral calibration assumes $\int_{-\delta}^{\delta}|\xi|\,d\xi = \delta^2$. The grid sum with $\delta = m\Delta x$:

$$\sum_{n=-m}^{m}|n\Delta x|\,\Delta x = m(m+1)\,\Delta x^2$$

$$\Rightarrow\; c_\text{discrete} = \frac{2E}{A\,\Delta x^2\,m(m+1)} = \frac{m}{m+1}\,c$$

</div>
<div>

| $m$ | $c_\text{discrete}/c$ | stiffness with $c$ |
|---|---|---|
| 1 | 0.50 | $2.0\,E$ |
| 2 | 0.67 | $1.5\,E$ |
| 3 | 0.75 | $1.33\,E$ |
| 6 | 0.86 | $1.17\,E$ |

<div class="hinweis">

Partial volumes and surface correction (Lecture 04) do the same job in 2D/3D. Seminar 07: assemble the matrices.

</div>

</div>
</div>

---

## CCM vs. BB with direct neighbours only

| | CCM, $m = 1$ | BB, $m = 1$ (= FEM) |
|---|---|---|
| Stencil | $\dfrac{u_{i+2} - 2u_i + u_{i-2}}{4\Delta x^2}$ | $\dfrac{u_{i+1} - 2u_i + u_{i-1}}{\Delta x^2}$ |
| Couples | $i$ with $i\pm2$ | $i$ with $i\pm1$ |
| Sawtooth $(-1)^j a$ | $\lambda = 0$ | $\lambda = 4E/\Delta x^2$ (maximum) |
| Patch test, any $m$ | passed | only with discrete $c$ |
| Material law | any classical law | one spring constant, $\nu$ fixed |

<div class="merke">

The difference lies in **what carries the energy**: CCM uses the averaged $\mathbf{F}$, BB uses each bond. The average hides the sawtooth; the bonds do not.

</div>

---

## Comparison of all formulations

| Property | CCM | OSB | BB |
|---|---|---|---|
| Starting point | classical $\boldsymbol{\sigma}(\mathbf{F})$ | energy $W(\theta, \underline{e}^d)$ | bond energy $w(s)$ |
| Poisson's ratio | any | any | fixed |
| Plasticity, anisotropy | directly | special models | no |
| Zero-energy modes | **yes** | no | no |
| PeriLab model | Correspondence Elastic | PD Solid Elastic | Bond-based Elastic |

---

## Summary

<div class="columns">
<div>

**Correspondence**
- $\mathbf{F}$ = weighted average over the horizon
- 1D: $L = E u'' + E\delta^2 u''''/5$ → converges with $\delta^2$
- null space → zero-energy modes (sawtooth, checkerboard)
- control: penalty on $\underline{\mathbf{z}}$, BB fraction, bond-associated $\mathbf{F}$

</div>
<div>

**Energy-based**
- $\underline{\mathbf{T}} = \partial W/\partial\underline{\mathbf{Y}}$, stable by construction
- OSB: $K$ and $G$, any $\nu$
- BB: $L = E u'' + E\delta^2 u''''/24$, $\nu$ fixed
- $\delta = \Delta x$: BB stiffness matrix = FE bar

</div>
</div>

**Seminars:** 03 correspondence · 04 zero-energy modes · 05 OSB and BB on the plate · 06 BB bar · 07 stiffness matrix and FEM · 08 discretization

---

<style scoped>li { font-size: 19px; }</style>

## References

- Silling, Epton, Weckner, Xu, Askari: Peridynamic states and constitutive modeling. J. Elasticity 88 (2007) 151–184
- Silling: Stability of peridynamic correspondence material models and their particle discretizations. CMAME 322 (2017) 42–57
- Littlewood: A nonlocal approach to modeling crack nucleation in AA 7075-T651. ASME IMECE 2011
- Breitenfeld, Geubelle, Weckner, Silling: Non-ordinary state-based peridynamic analysis of stationary crack problems. CMAME 272 (2014) 233–250
- Chen: Bond-associated deformation gradients for peridynamic correspondence model. Mech. Res. Commun. 90 (2018) 34–41
- Breitzman, Dayal: Bond-level deformation gradients and energy averaging in peridynamics. JMPS 110 (2018) 192–204
- Yaghoobi, Chorzepa: Higher-order approximation to suppress the zero-energy mode in non-ordinary state-based peridynamics. Comput. Struct. 188 (2017) 63–79
- Luo, Sundararaghavan: Stress-point method for stabilizing zero-energy modes in non-ordinary state-based peridynamics. IJSS 150 (2018) 197–207

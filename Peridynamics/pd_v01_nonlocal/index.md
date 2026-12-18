---
marp: true

theme: h2
header: 'Peridynamics – Lecture 01: Non-local Mechanics'
footer: ''

title:  Non-local structural mechanics and Peridynamics

author: Christian Willberg
---




<style>
.container{
  display: flex;
  }
.col{
  flex: 1;
  }
</style>

<style scoped>
.column-container {
    display: flex;
    flex-direction: row;
}

.column {
    flex: 1;
    padding: 0 20px; /* Platzierung der Spalten */
}

.centered-image {
    display: block;
    margin: 0 auto;
}
</style>

<style>
footer {
    font-size: 14px; /* Ändere die Schriftgröße des Footers */
    color: #888; /* Ändere die Farbe des Footers */
    text-align: right; /* Ändere die Ausrichtung des Footers */
}
img[alt="ORCID"] {
    height: 15px !important;
    width: auto !important;
    vertical-align: top !important;
    display: inline !important;
    margin: 0 !important;
}
</style>


##  Non-local structural mechanics and Peridynamics
Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)
Magdeburg-Stendal University of Applied Sciences

![bg right](../../assets/Figures/PeriMesh.PNG)

Kontakt: christian.willberg@h2.de



---

<!--paginate: true-->

<style scoped>ul { max-width: 700px; }</style>

## Lecture

- Analytical part by [Prof. Dr.-Ing. habil. Konstantin Naumenko](mailto:konstantin.naumenko@ovgu.de)
    - Wednesday 15:00 - 17:00, G40B-231
- Numerics and application by [Prof. Dr.-Ing. Christian Willberg](mailto:christian.willberg@h2.de) [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)
    -   Wednesday 11:00 - 12:30, G05-117


<div style="position: absolute; top: 200px; left: 850px;"> 
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Peridynamics/pd_v01_nonlocal/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

---



![bg fit](https://m.blog.hu/az/azenrakom/image/imported/2017-09-26/14637984/35484062_broken_tempered_glass_closeup_background_of_glass_was_smashed_stock_photo.jpg)
![bg fit](../../assets/Figures/CT_crack.png)


---
![bg 80%](../../assets/Figures/Isotropic_Scan.png)
![bg fit](../../assets/Figures/Anisotropic_Scan.png)

---

<!-- _header: "" -->

![bg fit vertical](../../assets/Figures/cracksurfaces_PMMA.png)

![bg fit](../../assets/Figures/crack.jpg)

---

![bg 50%](../../assets/Figures/Testpyramide.png)

---

Understanding of fractures is needed for
- reducing experiments
- fatigue prediction
- crack growth and residual strength estimation

---

## Assumptions in classical continuum mechanics

- Continuous medium		
- $\mathbf{u}$ 2x continuously differentiable	
- Conservation equations satisfied (momentum, angular momentum and energy)

![bg right 90%](../../assets/Figures/impulserhaltung.png)
![bg 90%](../../assets/Figures/drehimpulserhaltung.png)
![bg 90%](../../assets/Figures/energieerhaltung.png)


---

**Conservation of Momentum**
$\text{div}\boldsymbol{\sigma}+\mathbf{b}=\rho\ddot{\mathbf{u}}$

---
## Implications 1D

truss with 2 areas

$\sigma_1 = \frac{F}{A_1}$, $\sigma_2 = \frac{F}{A_2}$

$\text{div}\sigma=\frac{d\sigma}{dx}$

no derivative exists at the position, where $A_1$ becomes $A_2$


---

<!-- _header: "" -->

![bg fit](../../assets/Figures/Strukturebene_Metall-2.jpg)

---

## Reality is non-local

![bg right fit](../../assets/Figures/Bindungskraefte_zwischen_Atome.svg)

---



# Peridynamics (PD)

![bg 70%](../../assets/Figures/model_comp.png)


---

$\int_{\mathcal{H}}(\underline{\textbf{T}}(\textbf{x},t)-
\underline{\textbf{T}}(\textbf{x}',t))dV_{\textbf{x}}+\textbf{b} =\rho\ddot{\textbf{u}}$


![bg fit right](../../assets/Figures/PeriMesh.PNG)


- material point
- bond
- neighbor
- integral domain
- horizon
- deformed bond state
...


## PD is a continuum formulation!


---

| Model  | Conservation of Momentum | Conservation of Angular Momentum |
|---------|-------------------------|----------------------------------|
| bond-based | bond                      | bond                             |
| ordinary state-based | integral                    | bond                               |
| non-ordinary state-based | integral                      | integral                               |

---

![bg vertical 50%](../../assets/Figures/bondbased.png)
![bg 50%](../../assets/Figures/osb.png)
![bg 50%](../../assets/Figures/nosb.png)

---


## Software


---

<iframe src="https://perilab-results.nimbus-extern.dlr.de/models/Dogbone?step=36&variable=von%20Mises%20Stress" width="1050" height="560"></iframe>


---


<iframe src="https://perilab-results.nimbus-extern.dlr.de/models/DCB?step=65&variable=Damage&displFactor=200" width="1050" height="560"></iframe>


---

<iframe src="https://perilab-results.nimbus-extern.dlr.de/models/RVE?step=1&variable=Damage&displFactor=20" width="1050" height="560"></iframe>


---

<iframe src="https://perilab-results.nimbus-extern.dlr.de/models/Additive?step=1&variable=Temperature" width="1050" height="560"></iframe>

---



## Software
![bg right fit](https://raw.githubusercontent.com/PeriHub/PeriLab.jl/main/assets/PeriLab_crack.gif)
[PeriLab Repository](https://github.com/PeriHub/PeriLab.jl)

- install julia programming language
- start julia
- write in the console

using Pkg
Pkg.add("PeriLab")

- Install [ParaView](paraview.org) as a Postprocessing tool 

---

## Application - run julia


using PeriLab

PeriLab.get_examples() (optional)
PeriLab.main("examples/DCB/DCBmodel.yaml") (run run model)

---

# Next steps

- **Seminar 1:** install Julia, PeriLab and ParaView – first run
- Seminars follow the pattern **by hand → PeriLab → comparison**
- Project (Seminars 13–14): L-shape fracture or anisotropic failure

Links: [PeriLab theory](https://perihub.github.io/PeriLab.jl/dev/theory/theory/) · [Results gallery](https://perilab-results.nimbus-extern.dlr.de/)

---

# Contact

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)
Magdeburg-Stendal university of applied sciences

Kontakt: christian.willberg@h2.de

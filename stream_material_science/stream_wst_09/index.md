---
marp: true

theme: h2
header: 'Materials Testing'
footer: ''

title: Materials Testing
author: Christian Willberg
math: katex
---

<style>
footer {
    font-size: 14px;
    color: #888;
    text-align: right;
}
img[alt="ORCID"] {
    height: 15px !important;
    width: auto !important;
    vertical-align: top !important;
    display: inline !important;
    margin: 0 !important;
}
.container{
  display: flex;
  gap: 1.5em;
  }
.col{
  flex: 1;
  }
.merke {
  border-left: 4px solid #d4a017;
  background-color: #fdf6e3;
  padding: 10px 15px;
  margin: 10px 0;
  border-radius: 4px;
}
.hinweis {
  border-left: 4px solid #2e86c1;
  background-color: #eaf2f8;
  padding: 10px 15px;
  margin: 10px 0;
  border-radius: 4px;
}
.aufgabe {
  border: 2px solid #e67e22;
  background-color: #fdf2e9;
  padding: 10px 15px;
  margin: 10px 0;
  border-radius: 8px;
}
.loesung {
  border-left: 4px solid #27ae60;
  background-color: #eafaf1;
  padding: 10px 15px;
  margin: 10px 0;
  border-radius: 4px;
}
.eq {
  border: 2px solid #c39bd3;
  background-color: #f4ecf7;
  padding: 10px 15px;
  margin: 10px 0;
  border-radius: 8px;
  text-align: center;
}
table th {
  background-color: var(--accent-color);
  color: white;
}
table tr:nth-child(even) {
  background-color: var(--light-accent-color);
}
</style>



## Lecture - Materials Testing
Prof. Dr.-Ing.  Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

![bg right](https://pub.mdpi-res.com/aerospace/aerospace-10-00430/article_deploy/html/images/aerospace-10-00430-g008.png?1683204034)

Contact: christian.willberg@h2.de

---

<!--paginate: true-->

# Contents

<style scoped>section{font-size:26px;}</style>

- Why test? Models, test pyramid, standards
- Destructive testing: tension, compression, bending, torsion
- Fracture mechanics and Charpy impact test
- Fatigue and creep
- Hardness testing
- Non-destructive testing: VT, PT, MT, ET, RT, UT, thermography
- Structural health monitoring, microscopy
- Exercises

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/stream_material_science/stream_wst_09/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>

<!--
Duration: approx. 2 x 90 min. Sensible split before "Non-Destructive Testing".
Part 1 (90 min): introduction 10, tensile test incl. exercise 1 25, compression/bending/torsion incl. exercise 2 15,
                 fracture mechanics + exercise 3 15, Charpy + exercise 4 15, fatigue/creep 10
Part 2 (90 min): hardness + exercise 5 15, NDT basics/POD 10, VT/PT/MT/ET + exercise 6 20,
                 RT + exercise 7 10, UT + exercises 8/9 20, method selection exercise 10 10, SHM/microscopy 5
-->

---

## Learning Objectives

After this lecture you can ...

- explain **which properties** each test delivers and what they are needed for
- evaluate a **stress-strain diagram** ($E$, $R_{p0.2}$, $R_m$, $A$, $Z$)
- **calculate** impact energy, hardness and critical crack lengths
- classify the most important **NDT methods** by principle, defect location and material
- **select a suitable test method** for a component and justify it

---

# Why Test?

---

## Tasks of Materials Testing

<div class="container">
<div class="col">

**Determine properties**
- strength, stiffness, toughness, hardness
- basis of every design (data sheet!)

**Assure quality**
- incoming goods, acceptance testing (inspection certificate to EN 10204)
- production control (e.g. weld seams)

</div>
<div class="col">

**Safety in service**
- periodic inspection (aircraft, pressure vessels, bridges)
- assess remaining service life

**Failure analysis**
- Why did the component fail?
- fracture surface, microstructure, mixed-up materials

</div>
</div>

---

## Models

What are models and why do we need them?

---

![bg fit 60%](https://upload.wikimedia.org/wikipedia/commons/6/62/Ratte-Vache.jpeg)

---

![bg fit 45%](https://upload.wikimedia.org/wikipedia/commons/c/cb/Paramecium.jpg)

---

![bg fit 70%](https://espirituracer.com/archivos/2018/06/crash-test-volvo-855x463.jpg)

---

![bg fit 60%](../../assets/Figures/KIC.png)

---

[Simulation example](https://perilab-results.nimbus-extern.dlr.de/models/ForgedCT?step=65&variable=von%20Mises%20Stress&displFactor=20)

---

## Test Pyramid

![bg fit 60%](../../assets/Figures/Testpyramide.png)

<!--
Bottom to top: many cheap coupon tests, few expensive component and full-scale tests.
The higher, the more realistic, but the fewer tests.
-->

---

## Classification of Test Methods

| | destructive | quasi non-destructive | non-destructive (NDT) |
|---|---|---|---|
| specimen/part | is destroyed | small indentation | remains intact |
| examples | tensile, bending, impact, fatigue test | hardness test | ultrasound, X-ray, penetrant, magnetic particle testing |
| result | properties, limits | hardness, strength estimate | defects: location, size, type |
| scope | samples | samples up to 100 % | up to 100 %, also in service |

---

## Standards - Making Properties Comparable

<style scoped>section{font-size:24px;}</style>

| Test | Standard |
|---|---|
| tensile test, metals | ISO 6892-1 |
| Charpy impact test | ISO 148-1 |
| hardness Brinell / Vickers / Rockwell | ISO 6506 / 6507 / 6508 |
| hardness conversion | ISO 18265 |
| bending test (plastics / ceramics) | ISO 178 / EN 843-1 |
| fracture toughness $K_{Ic}$ | ASTM E399, ISO 12737 |
| qualification of NDT personnel (level 1-3) | ISO 9712 |
| inspection documents | EN 10204 (e.g. inspection certificate 3.1) |

Standards define specimen, test speed, temperature and evaluation. Without a standard, two values are **not comparable**.

---

# Destructive Testing

Certain properties of a material or component can only be determined by loading it until failure.

---

## Tensile Test

- determination of
  - Young's modulus
  - yield or proof strength
  - tensile strength, elongation at fracture
  - each **in one direction**
- the key test: delivers the data sheet values

![bg right fit](https://upload.wikimedia.org/wikipedia/commons/0/0c/Inspekt_desk_50kN_IMGP8563.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original)

![bg right fit](https://upload.wikimedia.org/wikipedia/commons/6/6f/Al_tensile_test.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original)


Assumption: constant stress over the cross-section

$\sigma = \frac{F}{S_0} = E\varepsilon = E\frac{\Delta L}{L_0}$

---

## Procedure and Testing Machine

<style scoped>section{font-size:25px;}</style>

- specimen is clamped in the grips, the crosshead moves at **constant speed** (strain or displacement controlled)
- measured: **force** $F$ (load cell) and **elongation** $\Delta L$ (clip-on extensometer or optical)
- the test speed is standardised: proof strengths depend on the strain rate
- result: force-elongation curve → convert to **stress-strain**

$$\sigma = \frac{F}{S_0} \qquad \varepsilon = \frac{\Delta L}{L_0}$$

$S_0$: initial cross-section, $L_0$: initial gauge length. Both are measured **before** the test. That is why the result is called *engineering* stress.

---

## Specimen Geometry

![](https://www.zwickroell.com/fileadmin/_processed_/2/7/csm_ASTME8_Probenkoerper_mit_Massen_a69594facc.jpg)

[Video 1](https://eng.libretexts.org/Bookshelves/Materials_Science/TLP_Library_II/5%3A_Mechanical_Testing_of_Metals/5.5%3A_Tensile_Testing_-_Practical_Basics)

![bg right fit ](https://upload.wikimedia.org/wikipedia/commons/0/09/Cruciform.png)

![bg right fit ](https://upload.wikimedia.org/wikipedia/commons/3/30/Pruefstaebchen.jpg?utm_source=de.wikipedia.org&utm_campaign=imageinfo&utm_content=original)


---

## Proportional Specimen

<style scoped>section{font-size:26px;}</style>

- The elongation at fracture depends on the gauge length: necking is local, its share is larger for a short gauge length
- Therefore: gauge length **proportional** to the cross-section

<div class="eq">

$L_0 = k\sqrt{S_0}$ with $k = 5.65$ (short proportional specimen) → elongation at fracture $A$ (formerly $A_5$)
$k = 11.3$ (long proportional specimen) → elongation at fracture $A_{11.3}$

</div>

For round specimens with $k = 5.65$: $L_0 = 5\,d_0$

<div class="merke">

$A_{11.3} < A$ for the same material. Only compare elongations for the same specimen shape!

</div>

---

## Stress-Strain Diagram

![w:1150](./assets/zug_kennwerte.png)

---

## Properties from the Tensile Test

<style scoped>section{font-size:23px;}</style>

| Property | Meaning |
|---|---|
| $E$ | Young's modulus, slope of the Hookean line |
| $R_{eH}$, $R_{eL}$ | upper / lower yield strength (only with a distinct yield point, e.g. structural steel) |
| $R_{p0.2}$ | 0.2 % proof strength: stress at 0.2 % **permanent** strain (parallel to the Hookean line) |
| $R_m = F_{max}/S_0$ | tensile strength |
| $A_g$ | uniform elongation: up to $F_{max}$ the specimen elongates uniformly |
| $A = \frac{L_u - L_0}{L_0}$ | elongation at fracture: **permanent** elongation after fracture ($L_u$: gauge length after fracture) |
| $Z = \frac{S_0 - S_u}{S_0}$ | reduction of area: measure of ductility ($S_u$: smallest cross-section after fracture) |

Yield strength: limit up to which a material deforms (practically) elastically. It is **the** design value for statically loaded components.

---

## Necking and Ductile Fracture

- up to $F_{max}$: uniform elongation over the whole gauge length
- afterwards: **necking strain** only in the necking zone
- the force drops although the local stress keeps rising
- ductile fracture: voids form, grow and coalesce → cup-and-cone fracture

![bg right 60%](https://upload.wikimedia.org/wikipedia/commons/thumb/2/28/Deroulement_rupture_ductile.svg/1920px-Deroulement_rupture_ductile.svg.png)

---

## Engineering and True Stress

<style scoped>section{font-size:25px;}</style>

<div class="container">
<div class="col">

- engineering: related to $S_0$, $L_0$
- true: related to the **current** cross-section $S$

$$\sigma_t = \frac{F}{S} = \sigma\,(1+\varepsilon)$$
$$\varepsilon_t = \ln\frac{L}{L_0} = \ln(1+\varepsilon)$$

(valid up to $A_g$, constant volume)

- true stress rises until fracture: the material keeps hardening
- important for metal forming and simulation (flow curve)

</div>
<div class="col">

![w:520](./assets/zug_wahr.png)

</div>
</div>

---

## Typical Values

<style scoped>section{font-size:24px;}</style>

| Material | $E$ [GPa] | $R_{p0.2}$ / $R_{eH}$ [MPa] | $R_m$ [MPa] | $A$ [%] |
|---|---|---|---|---|
| S235JR (structural steel) | 210 | ≥ 235 | 360-510 | ≥ 26 |
| C45 quenched and tempered | 210 | ≈ 430 | ≈ 650-800 | ≥ 16 |
| 42CrMo4 quenched and tempered | 210 | ≥ 650 | 900-1100 | ≥ 12 |
| X5CrNi18-10 (1.4301) | 200 | ≥ 230 | 540-750 | ≥ 45 |
| EN AW-6082 T6 | 70 | ≥ 260 | ≥ 310 | ≥ 6 |
| Ti-6Al-4V | 114 | ≈ 880 | ≈ 950 | ≥ 10 |
| PA6 (dry) | 3 | - | ≈ 80 | > 50 |

Typical values, depending on product form and thickness. The data sheet or standard always governs.

---

## Exercise 1 - Evaluating a Tensile Test

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

Round specimen of quenched and tempered steel, $d_0 = 10$ mm, short proportional specimen. Measured:
- in the elastic range: $F = 15.7$ kN at $\Delta L = 0.0476$ mm
- force at 0.2 % permanent strain: $F_{p0.2} = 33.8$ kN
- maximum force: $F_{max} = 51.05$ kN
- after fracture: gauge length $L_u = 60.0$ mm, smallest diameter $d_u = 6.5$ mm

Determine $S_0$, $L_0$, $E$, $R_{p0.2}$, $R_m$, $A$ and $Z$.

</div>



---

## Solution Exercise 1

<style scoped>section{font-size:25px;}</style>

<div class="loesung">

$S_0 = \frac{\pi \cdot 10^2}{4} = 78.5\ \text{mm}^2 \qquad L_0 = 5.65\sqrt{78.5} = 50\ \text{mm}$

$E = \frac{F/S_0}{\Delta L/L_0} = \frac{15700/78.5}{0.0476/50} = \frac{200\ \text{MPa}}{0.000952} \approx 210\,000\ \text{MPa} = 210\ \text{GPa}$

$R_{p0.2} = \frac{33800}{78.5} \approx 430\ \text{MPa} \qquad R_m = \frac{51050}{78.5} \approx 650\ \text{MPa}$

$A = \frac{60 - 50}{50} = 20\ \% \qquad S_u = \frac{\pi \cdot 6.5^2}{4} = 33.2\ \text{mm}^2 \qquad Z = \frac{78.5 - 33.2}{78.5} \approx 58\ \%$

</div>

Yield ratio $R_{p0.2}/R_m = 0.66$: sufficient reserve until fracture.

---

## Influencing Factors and Anisotropy

<div class="container">
<div class="col">

**Influencing factors**
- temperature: strength drops, ductility rises (mostly)
- strain rate: fast loading → higher strength
- slip in the grips
- specimen geometry and sampling location
- surface condition

</div>
<div class="col">

**Anisotropy**
- sheets (rolling direction), fibre composites, 3D printing
- measurement at different angles (0°, 45°, 90°)
- properties only apply to the tested direction

</div>
</div>

---

## Compression Parameters

Compressive yield strength
  - above this limit plastic deformation starts (ductile material)
  - brittle materials develop cracks and then [fracture](https://youtu.be/Fjgpvi8igbE?si=ptlpAR_vQfDV_qYW&t=36)
  - the compressive strength of brittle materials (grey cast iron, concrete, ceramics) is **several times** their tensile strength

Stability
  - buckling of bars
  - [buckling of shells](https://www.youtube.com/watch?v=ZYfLLozCNbw)

---

## Compression Deformation

![bg left 80%](../../assets/Figures/Verformungszonen_Druck.svg)

I - low deformation (friction restraint)
II - moderate tensile deformation
III - high shear deformation

Friction at the platens → specimen becomes **barrel-shaped**. Lubrication or specimens with $h/d \approx 1.5 \dots 2$ reduce the effect.

---

## Bending Test

<style scoped>section{font-size:26px;}</style>

- usually flat specimens with rectangular cross-section
- mainly for **brittle** materials (ceramics, glass, grey cast iron, fibre composites): tensile specimens would be hard to clamp
- the assumptions of Bernoulli beam theory must hold: slender specimen, $l > 20\,h$

| Quantity | Meaning |
|---|---|
| $F$ | test force |
| $u$ | deflection (at the load point) |
| $h$, $b$ | height, width of the rectangular cross-section |
| $l_b$ | support span or length of the cantilever |

---

## 2-Point Bending Test (Cantilever)

![](../../assets/Figures/kragbalken.svg)

$u = \frac{F l_b^3}{3EI}$ with $I = \frac{bh^3}{12}$ $\quad\Rightarrow\quad E=\frac{4\,l_b^3 F}{u\,b\,h^3}$

---

## 3-Point Bending Test

![](../../assets/Figures/3Punktbiege.svg)

<style scoped>section{font-size:26px;}</style>

$u = \frac{F l_b^3}{48EI} \Rightarrow E=\frac{l_b^3 F}{4\,u\,b\,h^3}$ $\qquad$ flexural strength: $\sigma_{bB} = \frac{M_{max}}{W} = \frac{3\,F_{max}\,l_b}{2\,b\,h^2}$

---

## 4-Point Bending Test

![](../../assets/Figures/4Punktbiege.svg)

The aim is a region without shear force and therefore a constant bending moment

$E=\frac{l_a^2(2l_a+3l_b) F}{u\,b\,h^3}$

$l_a$ distance between support and nearer loading point, $l_b$ distance between the loading points, $u$ deflection at the loading points

---

## Stress Distributions

[Video](https://www.tec-science.com/wp-content/uploads/2021/03/de-animation-biegeversuch-spannungsverlauf-mit-verfestigung.mp4)

- bending stress
  - $\sigma_b = \frac{M_b}{I_{yy}}\,z$, maximum at the surface: $\sigma_{b,max} = \frac{M_b}{W}$
  - neutral axis in the middle
- the ENF (end-notched flexure) test deliberately uses the neutral axis

![](../../assets/Figures/ENF.svg)

---

## Exercise 2 - Flexural Strength of a Ceramic

<div class="aufgabe">

An Al₂O₃ specimen ($b = 4$ mm, $h = 3$ mm) is tested in 3-point bending with a support span $l_b = 40$ mm. It fails at $F_{max} = 200$ N.

a) What is the flexural strength $\sigma_{bB}$?
b) Why are ceramics not tested in a tensile test?

</div>

<div class="loesung">

a) $\sigma_{bB} = \frac{3 \cdot 200 \cdot 40}{2 \cdot 4 \cdot 3^2} = \frac{24000}{72} \approx 333\ \text{MPa}$

b) Brittle and notch-sensitive: stress peaks form at the grips and the specimen breaks there. Bending specimens are simple and cheap.

</div>

---

## Torsion Test

<style scoped>section{font-size:26px;}</style>

- a round specimen is twisted by a torque $M_t$, the angle of twist $\varphi$ is measured
- delivers the **shear modulus** $G$ and the **torsional strength**
- pure shear: no necking, large deformations measurable (metal forming)

$$\tau_{max} = \frac{M_t}{W_t},\quad W_t = \frac{\pi d^3}{16} \qquad G = \frac{M_t\,L}{\varphi\,I_p},\quad I_p = \frac{\pi d^4}{32}$$

Check for isotropic materials: $G = \frac{E}{2(1+\nu)}$, for steel $G \approx 81$ GPa

---

## Determination of Toughness

- resistance of a material against fracture or crack propagation
- ability to absorb mechanical energy through plastic deformation

$Z = \int_0^{\varepsilon_{B}}\sigma\, d \varepsilon$

- energy release rate $G = \frac{Z}{A_{fracture}}$
- influence of the loading rate

![bg right 90%](../../assets/Figures/varying_storedElastic_energy.svg)

<div style="position: absolute; bottom: 10px; left: 520px; color: blue; font-size: 20px;">
    <a href="https://doi.org/10.1007/s00466-021-02017-1" style="color: blue;">Image reference</a>
</div>

---

## Excursion: Fracture Mechanics

- fractures can be divided into these modes
- each mode has its specific energy release rate

![](https://wiki.polymerservice-merseburg.de/images/thumb/d/df/Rissoeffnungsmoden.jpg/600px-Rissoeffnungsmoden.jpg)

[List of experiments to determine these energies](https://wiki.polymerservice-merseburg.de/index.php/Pr%C3%BCfk%C3%B6rper_f%C3%BCr_bruchmechanische_Pr%C3%BCfungen)

---

## Stress Intensity Factor and Fracture Toughness

<style scoped>section{font-size:25px;}</style>

<div class="container">
<div class="col">

At the crack tip the stress theoretically becomes infinite. The **intensity** of the stress field is described by

<div class="eq">

$K_I = Y\,\sigma\,\sqrt{\pi a}$

</div>

- $a$: crack length (edge crack) or half crack length (internal crack)
- $Y$: geometry factor (edge crack in a wide plate: 1.12)
- fracture when $K_I \geq K_{Ic}$ (**fracture toughness**)
- $K_{Ic}$ is determined on CT specimens with a fatigue pre-crack

</div>
<div class="col">

| Material | $K_{Ic}$ [MPa√m] |
|---|---|
| glass | 0.7 |
| PMMA | 1 |
| Al₂O₃ | 3-5 |
| Al 7075-T6 | 25-30 |
| Ti-6Al-4V | 50-90 |
| Q&T steel | 50-150 |

</div>
</div>

---

## Exercise 3 - Critical Crack Length

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

A plate with an edge crack ($Y = 1.12$) is loaded in tension with $\sigma$. At which crack length $a_c$ does it fail?

a) Al 7075-T6: $K_{Ic} = 29$ MPa√m, $\sigma = 250$ MPa
b) Q&T steel: $K_{Ic} = 80$ MPa√m, $\sigma = 500$ MPa
c) What does this mean for non-destructive testing?

</div>

<div class="loesung">

$a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\sigma}\right)^2$

a) $a_c = \frac{1}{\pi}\left(\frac{29}{1.12 \cdot 250}\right)^2 = 3.4$ mm $\qquad$ b) $a_c = \frac{1}{\pi}\left(\frac{80}{1.12 \cdot 500}\right)^2 = 6.5$ mm

c) The test method must reliably find cracks **much smaller than $a_c$** (POD, see NDT), otherwise there is no reserve until fracture.

</div>

---

## Charpy Impact Test

<div class="container">
<div class="col">

<style scoped>section{font-size:25px;}</style>

- a pendulum hammer breaks a notched specimen
- the **absorbed energy** is measured:

$$KV = m\,g\,(h_0 - h_1)$$

- standard specimen: 10 × 10 × 55 mm, 2 mm deep V-notch
- impact loading + notch + low temperature = worst conditions for toughness
- at least 3 specimens per temperature

[Test](https://youtu.be/mpUdV2WHiEE?si=5jwBppXbsEsnqHsc&t=86) · [Explanation video](https://www.youtube.com/watch?v=Ll69bzegoNY)

</div>
<div class="col">

![w:480](./assets/pendelschlagwerk.png)

</div>
</div>

---

## Impact Energy-Temperature Curve

<div class="container">
<div class="col">

<style scoped>section{font-size:23px;}</style>

- **upper shelf**: ductile fracture (dull, fibrous)
- **transition**: mixed fracture
- **lower shelf**: cleavage fracture (brittle, shiny, crystalline)
- bcc metals (structural steel) show a transition, fcc metals (Al, Cu, austenitic steel) do not
- transition temperature: do **not** use the material below it

</div>
<div class="col">

![w:600](./assets/kerbschlag_T.png)

</div>
</div>

---

## Significance of the Charpy Test

<style scoped>section{font-size:25px;}</style>

- $KV$ is **not a design value** (for that: $K_{Ic}$)
- but a simple, cheap **quality criterion** for acceptance and material selection
- it is part of the steel designation: S355**J2** = at least 27 J at −20 °C

| Quality grade | JR | J0 | J2 | K2 |
|---|---|---|---|---|
| min. $KV$ | 27 J | 27 J | 27 J | 40 J |
| at | +20 °C | 0 °C | −20 °C | −20 °C |

<div class="hinweis">

Liberty ships (1943) and Titanic: steels on the lower shelf, brittle fractures in cold water. Since then impact testing has been mandatory for shipbuilding and structural steels.

</div>

---

## Exercise 4 - Pendulum Impact Tester

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

Pendulum mass $m = 20$ kg, drop height $h_0 = 1.5$ m. A specimen of S355J2 is tested.

a) How much energy is available?
b) At +20 °C the pendulum rises to $h_1 = 0.65$ m after fracture. What is $KV$?
c) At −20 °C: $h_1 = 1.35$ m. Does the steel meet its quality grade?

</div>

<div class="loesung">

a) $E_0 = 20 \cdot 9.81 \cdot 1.5 = 294$ J
b) $KV = 20 \cdot 9.81 \cdot (1.5 - 0.65) = 167$ J (upper shelf)
c) $KV = 20 \cdot 9.81 \cdot 0.15 = 29.4$ J ≥ 27 J → **met** (just, close to the transition)

</div>

---

## Fatigue Test according to Wöhler

- test setups
  - rotating bending test
  - torsion test
  - tension/compression test (resonance pulser, servo-hydraulic)
- result: S-N curve, fatigue limit and finite-life strength (details: lecture 8, Fatigue and Wear)

![bg right:40% fit](../../assets/Figures/Whoehlerversuch.svg)

---

## Fatigue Test according to Wöhler

Influencing factors
- temperature
- corrosive media
- notches
- surface finish
  - smooth surfaces are favourable
- heat treatment, residual stresses
- test frequency

<div class="merke">

Fatigue tests **scatter strongly**: many specimens per load level, statistical evaluation (failure probability 10 %, 50 %, 90 %).

</div>

---

## Structural Fatigue Test

<br/>
<iframe width="1150" height="500" src="https://www.youtube.com/embed/BOpBzKanX9k" title="Fatigue test" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

---

<details>
<summary>Challenges?</summary>
<div>

- representative loads
- heating due to too fast loading
- the sequence of loads influences the service life
- test duration: months to years for an aircraft

</div>
</details>

---

## Creep and Stress Rupture Test

<div class="container">
<div class="col">

<style scoped>section{font-size:24px;}</style>

- constant load at **high temperature**, strain over time
- relevant from $T \gtrsim 0.4\,T_m$ (melting temperature in K): steel from approx. 400 °C, lead and plastics already at room temperature
- properties: creep rupture strength $R_{u/t/T}$, e.g. $R_{u/100000/550}$ = stress that causes rupture at 550 °C after 100 000 h
- applications: power plant, turbine, exhaust system, plastic pipe
- tests take years → extrapolation (Larson-Miller)

</div>
<div class="col">

![w:560](./assets/kriechkurve.png)

</div>
</div>

---

## Other Tests

- burst tests (pipes, vessels)
- shear tests (adhesive joints, rivets)
- pull-out tests (fibre-matrix, anchors)
- corrosion tests (salt spray)
- flammability tests (plastics, fire protection)
- Erichsen cupping test (formability of sheet metal)

---

## Hardness Testing

- hardness: resistance against the penetration of a harder body
- the specimen or component is not completely destroyed → quasi non-destructive
- fast, cheap, possible on the finished component
- most common: Rockwell (HR), Brinell (HBW), Vickers (HV), Shore (plastics, rubber)
- the surface hardness of a component influences fatigue and wear

---

## Hardness Test Methods Compared

<style scoped>section{font-size:22px;}</style>

| | Brinell | Vickers | Rockwell C |
|---|---|---|---|
| indenter | carbide ball $D$ = 1 … 10 mm | diamond pyramid, 136° | diamond cone, 120° |
| measured | indentation diameter $d$ | indentation diagonal $d$ | permanent indentation depth $t$ |
| range | soft to medium-hard materials, up to 650 HBW | all materials, also thin layers | hardened steel |
| advantage | large indentation → averages over the microstructure (cast iron) | one method for all hardnesses, microhardness | direct reading, fast, production |
| disadvantage | large indentations, not for hard materials | specimen must be polished | low accuracy |
| notation | 210 HBW 10/3000 | 640 HV 30 | 60 HRC |

Specimen thickness at least **10 times** the indentation depth; distance between indentations at least $3d$.

---

## Rockwell

<style scoped>section{font-size:23px;}</style>

- measured: permanent indentation depth $t$; $\;\text{HR}=N-\frac{t}{s}$
- indenter depends on the **scale**:

| Scale | Indenter | $N$ | $s$ in mm |
|---|---|---|---|
| A, C, D | **diamond cone** 120° | 100 | 0.002 |
| B, E–H, K | **carbide ball** 1.588 / 3.175 mm | 130 | 0.002 |
| N | **diamond cone** 120° | 100 | 0.001 |
| T | **carbide ball** 1.588 mm | 100 | 0.001 |

**HRB** (ball): soft materials · **HRC** (diamond): hardened steel · sketch: cone

![bg right:40% fit](../../assets/Figures/haerte/haerte_rockwell_en.png)

---

## Brinell

- a carbide ball is pressed onto the surface with a defined force
- the mean indentation diameter is determined
- hardness = force / **surface area** of the spherical cap

![bg right fit](../../assets/Figures/haerte/haerte_brinell_en.png)

$\text{HBW}=\frac{0.102 \cdot 2F}{\pi D \left(D-\sqrt{D^2-d^2}\right)}$
with $d=\frac{d_1+d_2}{2}$, $F$ in N, $D$, $d$ in mm

---

## Vickers

- similar to Brinell, but with a square diamond pyramid (face angle 136°) instead of a ball
- smaller indentations than Brinell, also microhardness (microstructural constituents, layers)

![bg right fit](../../assets/Figures/haerte/haerte_vickers_en.png)

$\text{HV}=\frac{0.204\,F\cos 22°}{d^2} = 0.1891\,\frac{F}{d^2}$

with $d=\frac{d_1+d_2}{2}$, $F$ in N, $d$ in mm

---

## Hardness and Tensile Strength

- hardness and tensile strength both depend on the resistance to plastic deformation
- for steels, approximately (conversion to ISO 18265):

<div class="eq">

$R_m \approx 3.5 \cdot \text{HBW} \approx 3.3 \cdot \text{HV}$ (in MPa)

</div>

- useful when no tensile specimen can be taken (finished component, incoming goods)
- **approximation only**: not for cold-worked material, cast iron, non-ferrous metals

---

## Exercise 5 - Hardness Testing

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

a) Brinell on a steel shaft: $D = 10$ mm, $F = 29.42$ kN (3000 kgf), indentation $d_1 = 4.15$ mm, $d_2 = 4.25$ mm. Calculate HBW and estimate $R_m$.
b) Vickers HV 30 ($F = 294.2$ N): $d_1 = 0.52$ mm, $d_2 = 0.54$ mm. Calculate HV and estimate $R_m$.

</div>

<div class="loesung">

a) $d = 4.2$ mm: $\text{HBW} = \frac{0.102 \cdot 2 \cdot 29420}{\pi \cdot 10\,(10-\sqrt{100-17.64})} = \frac{6002}{\pi \cdot 10 \cdot 0.925} \approx 207$ → **207 HBW 10/3000**, $R_m \approx 720$ MPa

b) $d = 0.53$ mm: $\text{HV} = 0.1891 \cdot \frac{294.2}{0.53^2} \approx 198$ → **198 HV 30**, $R_m \approx 650$ MPa

</div>

---

# Non-Destructive Testing

---

## Goals of Non-Destructive Testing (NDT)

- find defects **without** damaging the component → 100 % inspection possible
- **describe** defects: location, size, type, orientation
- **assess** the component: is the defect acceptable (standard, fracture mechanics)?
- in production (casting, welding, fibre composites) and **in service** (periodic inspection)
- test personnel are qualified to ISO 9712 (level 1: test, level 2: evaluate, level 3: define procedures)

---

## Development Stages

NDT 1.0 – tools (to sharpen the senses)
NDT 2.0 – analogue systems (to look inside components)
NDT 3.0 – digital processing and automation
NDT 4.0 – transparency of information, technical & digital aids and autonomous, decentralised decisions

---

## Methods

- in principle, any measurable physical quantity can be used
  - mechanical
  - optical
  - electromagnetic
  - electrical
  - thermal
  - magnetic

---

## Overview of NDT Methods

<style scoped>section{font-size:20px;}</style>

| Code | Method | Principle | finds | Materials |
|---|---|---|---|---|
| VT | visual testing | light, eye/camera | visible surface defects | all |
| PT | penetrant testing | capillary action | surface-**breaking** cracks | non-porous |
| MT | magnetic particle testing | magnetic leakage flux | cracks at/just below the surface | **ferromagnetic** only |
| ET | eddy current testing | induction | near-surface cracks, conductivity, coating thickness | electrically conductive |
| RT | radiographic testing | attenuation of X-rays/gamma rays | **volumetric defects**: pores, shrinkage cavities, inclusions | all |
| UT | ultrasonic testing | reflection of sound waves | internal defects, planar (cracks, lack of fusion), wall thickness | sound-transmitting |
| TT | thermography | heat flow | delaminations, disbonds near the surface | esp. fibre composites |
| AT | acoustic emission | sound from growing cracks | **active** damage under load | all |

---

## Probability of Detection

- metric giving the probability of detecting a defect of a certain size

![bg right 80%](https://sentin.ai/wp-content/uploads/2020/08/POD-Curve-768x768.jpg)

- the permissible defect size is known (e.g. from $a_c$, exercise 3)
- value $a_{90/95}$: defects of this size are found with **90 %** probability at a confidence of **95 %**
- POD depends on the method, the component **and the inspector**

---

## Damage Size

- the detectable damage size varies with the method
- _smaller detectable damage_ $=$ _better_ does not always hold
- minimum damage $l \approx \frac{\lambda}{2}$
$c = \lambda f$
- $c$ is the speed of light or sound

$\lambda = \frac{c}{f} = \frac{6000\ \text{m/s}}{10^6\ \text{1/s}} = 6\ \text{mm}$
![bg right fit](../../assets/Figures/sandwichvarianten.png)
![bg vertical fit](https://upload.wikimedia.org/wikipedia/commons/4/44/Kohlenstofffasermatte.jpg)

---

## Compromise

- short wavelength = higher resolution = more interaction = shorter range

- long wavelength = lower resolution = less interaction = longer range

- 5G vs. 4G, FM vs. long wave, etc.

---

## Visual Testing (VT)

- can be done with different tools and is the **most common** method
- direct visual testing
  - eye, magnifier, mirror
  - borescopes (endoscopes, mirror tubes, ...): engine, pipe interior
- indirect visual testing
  - cameras
  - drones (bridges, wind turbines)
- requirements: illumination (≥ 500 lx), inspector's eyesight (vision test), clean surface

---

## Human Factor

<style scoped>section{font-size:25px;}</style>

- visual testing is cheap, but **strongly depends on the inspector**: fatigue, monotony, expectation ("there is never anything there")
- Aloha Airlines flight 243 (1988): fatigue cracks at rivet rows overlooked during visual inspection → fuselage roof torn off (see lecture 8, Fatigue)
- countermeasures
  - qualification and vision test (ISO 9712)
  - checklists, breaks, four-eyes principle
  - automated evaluation, AI image analysis, SHM

<div class="merke">

A test method is only as good as its application: the POD applies to the method **and** the inspector.

</div>

---

## Penetrant Testing (PT)

![h:200](https://upload.wikimedia.org/wikipedia/commons/thumb/3/3b/Ressuage_principe_2.svg/330px-Ressuage_principe_2.svg.png)

1. cleaning, 2. apply penetrant and let it soak in (capillary action), 3. wipe off the excess, 4. apply developer: draws the penetrant back out of the crack

- colour penetrant (red, daylight) or fluorescent (UV light, in the dark, more sensitive)
- finds only **surface-breaking** defects, no information on depth

---

## Magnetic Particle Testing (MT)

<style scoped>section{font-size:25px;}</style>

![w:780](./assets/magnetpulver_streufluss.png)

- the component is magnetised (yoke, current flow, coil)
- at a crack the field leaks out (**leakage flux**) and collects iron powder: indication much wider than the crack
- cracks are only found if they lie **across** the field → magnetise in two directions
- **ferromagnetic** materials only (structural steel yes; austenitic steel, Al, Ti no); demagnetise afterwards

---

## Eddy Current Testing (ET)

<div class="container">
<div class="col">

<style scoped>section{font-size:23px;}</style>

- a coil with alternating current induces eddy currents in the conductive component
- a crack disturbs the eddy currents → the coil impedance changes
- contactless, fast, automatable (tubes, wire, aircraft rivets)
- also: conductivity, mixed-up materials, coating thickness

<div class="eq">

$\delta = \frac{1}{\sqrt{\pi f \mu_0 \mu_r \sigma}}$

</div>

High frequency → small penetration depth → surface only

</div>
<div class="col">

![w:560](./assets/wirbelstrom_eindringtiefe.png)

</div>
</div>

---

## Exercise 6 - Eddy Current Penetration Depth

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

$\mu_0 = 4\pi \cdot 10^{-7}$ Vs/(Am). Calculate the penetration depth $\delta$ for
a) aluminium ($\sigma = 35 \cdot 10^6$ S/m, $\mu_r = 1$) at $f = 1$ kHz and $f = 100$ kHz
b) ferritic steel ($\sigma = 6 \cdot 10^6$ S/m, $\mu_r \approx 100$) at $f = 100$ kHz
c) Which frequency do you use to look for cracks in the **lower** layer of a 2 mm thick Al riveted joint?

</div>

<div class="loesung">

a) 1 kHz: $\delta = 2.7$ mm $\qquad$ 100 kHz: $\delta = 0.27$ mm
b) $\delta = 0.065$ mm: in steel the eddy current hardly penetrates
c) low frequency (approx. 1 kHz), so that $\delta$ is larger than the sheet thickness

</div>

---

## Radiographic Testing (RT)

- X-rays or gamma rays, rarely synchrotron radiation
- radiation is attenuated in the component; where there is less material (pore, shrinkage cavity), more arrives → dark spot on film/detector
- also usable as **computed tomography** (3D)
- radiation protection: controlled area, dose limits, expert knowledge

![bg right fit](https://www.researchgate.net/profile/Christian-Willberg/publication/258207141/figure/fig1/AS:297342013067264@1447903268377/Plate-and-actuator_W640.jpg)
![bg vertical fit](https://www.researchgate.net/profile/Christian-Willberg/publication/258207141/figure/fig3/AS:297342013067266@1447903268956/The-continues-debonding-region-A-shown-by-C-T-images-in-several-frames-see-Fig-2_W640.jpg)

---

## Attenuation Law

<div class="container">
<div class="col">

<style scoped>section{font-size:25px;}</style>

<div class="eq">

$I = I_0\, e^{-\mu x}$

</div>

- $\mu$: attenuation coefficient (material, radiation energy)
- half-value layer: $x_{1/2} = \frac{\ln 2}{\mu}$
- planar defects (cracks) are only visible if they lie **parallel to the beam**
- volumetric defects (pores, slag) are clearly visible

</div>
<div class="col">

![w:480](./assets/half_value_layer.png)

![w:480](./assets/rt_schweissnaht_riss.png)
<div style="font-size:16px;">Longitudinal crack in a weld seam on a radiograph</div>

</div>
</div>

---

## Exercise 7 - Radiography of a Steel Plate

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

Steel plate, $x = 20$ mm, X-rays with $\mu = 1.15$ cm⁻¹.
a) What is the half-value layer?
b) Which fraction of the radiation passes through the plate?
c) The plate contains a pore with 2 mm diameter. By what percentage is the intensity behind the pore higher?

</div>

<div class="loesung">

a) $x_{1/2} = \frac{0.693}{1.15\ \text{cm}^{-1}} = 0.60$ cm = 6 mm
b) $I/I_0 = e^{-1.15 \cdot 2.0} = 0.100$ → 10 %
c) $I/I_0 = e^{-1.15 \cdot 1.8} = 0.126$ → 26 % more: the pore is clearly visible. A 0.1 mm wide crack across the beam changes the intensity by only approx. 1 % and is hardly visible.

</div>

---

## Thermography (TT)

**passive**
- the component is warm itself (operation, production) and is measured with an IR camera
- differences in the temperature distribution reveal defects (e.g. thermal bridges, hot bearings)
- process adjustments are possible

**active**
- the component is excited (flash lamp, halogen lamp, induction, ultrasound) and the response is measured
- delaminations disturb the heat flow → "hot spot"
- inductive heating for carbon fibre composite components

---

## Modal Analysis

$\mathbf{M}\ddot{\mathbf{u}}+\mathbf{Ku}=\mathbf{0}$

- mode shapes
- natural frequencies

$(\mathbf{K}-\omega^2\mathbf{M})\hat{\mathbf{x}}=\mathbf{0}$

**Spring pendulum**
$m\ddot{u}+cu=0$

$c-\omega^2 m = 0$

$\omega = 2\pi f = \sqrt{\frac{c}{m}}$

---

## Modal Analysis

- excitation with a shaker or impulse hammer
- measuring points with accelerometer or laser
- one excitation point -> many measuring points
- many excitation points -> one measuring point
- damage → stiffness drops → natural frequency drops

![bg right 50%](https://www.researchgate.net/profile/Andrzej-Rysak/publication/291827506/figure/fig4/AS:322054793515011@1453795254691/Modal-analysis-of-the-vibrating-beam-in-the-fixed-mass-case-The-corresponding-bending_W640.jpg)

![bg vertical 50%](https://upload.wikimedia.org/wikipedia/commons/thumb/5/54/Modal_testing-detail.tif/lossy-page1-489px-Modal_testing-detail.tif.jpg)

---

## Ultrasonic Testing (UT)

**Wave types**
- longitudinal waves (P-waves)
- transverse waves (S-waves)
- Love waves
- Rayleigh waves (surface waves)
- Lamb waves, or guided ultrasonic waves
  - symmetric, antisymmetric modes and shear waves
- torsional waves (pipes)

---

![](https://upload.wikimedia.org/wikipedia/commons/0/07/Overview_Seismic_Waves.jpg)

---

## Lamb Waves - Symmetric and Antisymmetric Modes

- **symmetric** ($S_0$): the plate is stretched and compressed, similar to a longitudinal wave → [Video](../../assets/Videos/sym.avi)
- **antisymmetric** ($A_0$): the plate bends, similar to a transverse wave → [Video](../../assets/Videos/asym.avi)
- propagate over long distances in thin plates and pipes → SHM

---

## Sound Velocities

$c_{L}=\sqrt{\frac{E(1-\nu)}{\rho(1+\nu)(1-2\nu)}}$
$c_{T}= \sqrt{\frac{G}{\rho}}$

Steel ($E = 210$ GPa, $\nu = 0.3$, $\rho = 7850$ kg/m³): $c_L \approx 5900\ \text{m/s}$, $c_T \approx 3200\ \text{m/s}$

![bg right 70%](https://upload.wikimedia.org/wikipedia/commons/e/e7/Sym_asym_sigma0.27_und_0.34_edited2.svg)

Guided ultrasonic waves are dispersive: they have a group and a phase velocity

---

## Dispersion

- group velocity - how fast the envelope moves
- phase velocity - how fast the phase moves (single frequency)

- without dispersion, group and phase velocity are identical

![](https://upload.wikimedia.org/wikipedia/commons/b/bd/Wave_group.gif)

- for frequency-dependent phase velocities the envelope broadens -> dispersion

---

## Piezoelectric Effect

- actuator effect
- sensor effect
- $d_{31}$: electric voltage in direction 3 and deformation in direction 1 or 2
- $d_{33}$: electric voltage in direction 3 and deformation in direction 3

![bg right 70%](../../assets/Figures/piezo.png)

![bg vertical 100%](../../assets/Figures/Polarization_2.png)

---

## Reflections at Interfaces
- acoustic impedance $Z = \rho\, c_L$

_Reflected sound_
$R = \frac{p_{r}}{p_{i}}=\frac{Z_2-Z_1}{Z_2+Z_1}$

_Transmitted sound_
$D = \frac{p_{t}}{p_{i}}=\frac{2Z_2}{Z_2+Z_1}$

![bg right fit](../../assets/Figures/reflexion.png)

---

## Exercise 8 - Reflection at Interfaces

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

Calculate the sound pressure reflection coefficient $R$ for the transition from water or air into steel, aluminium and PMMA. Why is a couplant needed?

| | air | water | steel | aluminium | PMMA |
|---|---|---|---|---|---|
| $Z$ [10⁶ kg/(m²s)] | 0.0004 | 1.48 | 46.5 | 17.1 | 3.2 |

</div>

<div class="loesung">

| $R$ | steel | aluminium | PMMA |
|---|---|---|---|
| from water | 0.94 | 0.84 | 0.37 |
| from air | 0.99998 | 0.99995 | 0.9997 |

From air practically **everything** is reflected → avoid an air gap between probe and component: couplant (water, gel).

</div>

---

## Signal-to-Noise Ratio

$SNR = \frac{P_{signal}}{P_{noise}}$

- repeated measurements reduce the noise (averaging over $n$ measurements: SNR rises with $\sqrt{n}$)

---

## Measurement Setup

- 1 - 2 transducers
- amplifier
- data acquisition

![bg right 95%](../../assets/Figures/csm_STD_HP_Ultraschall_03_18_07ef793d11.jpg)

<div style="position: absolute; bottom: 10px; left: 520px; color: blue; font-size: 20px;">
    <a href="http://std-partners.de/fileadmin/_processed_/csm_STD_HP_Ultraschall_03_18_07ef793d11.jpg" style="color: blue;">Image reference</a>
</div>

---

## Coupling the Probe to the Surface

<div class="container">
<div class="col">

Water
- cheap
- easy to automate (immersion technique)

Engine oil, grease
- already present on the component
- not optimised for testing

</div>
<div class="col">

Glycerine, gel
- high viscosity and high acoustic impedance
- rough surfaces and strongly damping materials (weld inspection)

Air
- no couplant needed
- a lot of noise (see exercise 8)

</div>
</div>

---

## Pulse-Echo Method

- the probe sends a short pulse and receives the echoes
- defect depth from the **time of flight**: $d = \frac{c\,t}{2}$ (there and back)
- "dead zone" directly below the surface
  - time to switch from transmitting to receiving
- through-transmission with two probes
  - measurement on both sides
  - accessibility and effort

![bg right fit](https://upload.wikimedia.org/wikipedia/commons/thumb/a/ae/UT_principe.svg/660px-UT_principe.svg.png)

---

## Measurement Image

![](https://upload.wikimedia.org/wikipedia/commons/0/08/Swing_shaft_spline_cracking.png)

---

## Exercise 9 - Wall Thickness and Defect Depth

<div class="aufgabe">

A steel component ($c_L = 5920$ m/s) is tested with the pulse-echo method. The back-wall echo arrives after $t_R = 10.1\ \mu$s, an intermediate echo after $t_F = 6.1\ \mu$s.

a) How thick is the component?
b) At which depth is the defect?
c) What is the wavelength of a 4 MHz probe? Roughly how small may a defect be?

</div>

<div class="loesung">

a) $d = \frac{5920 \cdot 10.1 \cdot 10^{-6}}{2} = 29.9$ mm $\quad$ b) $d_F = \frac{5920 \cdot 6.1 \cdot 10^{-6}}{2} = 18.1$ mm
c) $\lambda = \frac{5920}{4 \cdot 10^6} = 1.48$ mm → defects from approx. $\lambda/2 \approx 0.7$ mm

</div>

---

## Weld Inspection

<style scoped>section{font-size:24px;}</style>

- angle-beam testing with an angle probe (mostly transverse waves at 45°, 60°, 70°): the weld reinforcement prevents normal coupling
- finds lack of fusion and cracks that are hard to see in radiography

![bg right fit](https://www.karldeutsch.de/wp-content/uploads/2018/12/UT-2-2-DE.png)

## Adhesive Layers

- are tested similarly
- so-called "kissing bonds" can occur: contact without adhesion, almost invisible to ultrasound

---

## Wall Thickness Measurement

![](https://www.karldeutsch.de/wp-content/uploads/2018/12/UT-2-1-DE.png)

---

## Imaging

- measurement data can be displayed in different ways

---

## A-Scan (Amplitude)

- time of flight vs. amplitude
- at constant velocity a defect can be detected in the signal for one point

![bg right fit](https://wiki.polymerservice-merseburg.de/images/4/40/A_bild.JPG)

---

## B-Scan (Brightness)

- for a single point it is just another representation of the A-scan (echo intensity shown as brightness)
- recording the beam direction allows 2D or 3D images

![bg right 70%](https://www.spektrum.de/lexika/images/physik/fff925_w.jpg)

---

## C-Scan

- a projected image of the defect sizes (top view)

![](https://upload.wikimedia.org/wikipedia/de/1/1f/C-bild-2.jpg)

---

## D-Scan

- area scan

![bg right 80%](https://wiki.polymerservice-merseburg.de/images/a/a7/D_Bild_Technik-4.JPG)

![](https://wiki.polymerservice-merseburg.de/images/a/af/D_Bild_Technik-1.JPG)

---

## Thickness Measurement using Guided Ultrasonic Waves

- the velocity of Lamb waves depends on the product frequency × thickness
- measured velocity → wall thickness (e.g. corrosion loss in pipes)

![bg right 70%](https://upload.wikimedia.org/wikipedia/commons/e/e7/Sym_asym_sigma0.27_und_0.34_edited2.svg)

---

## Acoustic Emission Testing (AT)

- **passive** method: the component emits the signal itself
- growing cracks, fibre breaks, delaminations release elastic energy → sound waves
- several sensors → localisation from time-of-arrival differences
- finds only **active** damage that grows under the current load
- applications: pressure testing of vessels, bridge monitoring, fibre composite tests

---

## Exercise 10 - Which Test Method?

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

Choose a suitable method and give a short reason:

1. pores and shrinkage cavities in an aluminium cast housing
2. fatigue cracks at holes of a crane hook suspension made of structural steel
3. cracks on the surface of a turbine blade made of a nickel-base alloy
4. lack of fusion in a 30 mm thick butt weld of a pressure vessel
5. delamination after impact in a CFRP plate
6. cracks in the lower sheet of a riveted joint on an aircraft fuselage (Al)

</div>

*Time: 8 minutes, discuss in pairs*

---

## Solution Exercise 10

<style scoped>section{font-size:23px;}</style>

<div class="loesung">

1. **RT (X-ray, CT)**: volumetric defects, aluminium is easy to penetrate
2. **MT**: structural steel is ferromagnetic, surface cracks, fast on site
3. **PT** (or ET): nickel-base alloy is not ferromagnetic, cracks are surface-breaking
4. **UT** with angle probe: planar defects, large wall thickness (RT as a complement)
5. **UT** (C-scan) or **active thermography**: delaminations lie parallel to the surface
6. **ET** at low frequency: through the upper sheet, without disassembly (exercise 6)

</div>

<div class="merke">

Method selection: **material** (magnetic? conductive? sound-transmitting?) + **defect location** (surface or volume) + **defect orientation** + **accessibility**

</div>

---

# Structural Health Monitoring

- monitoring a structure during operation with permanently installed sensors
- related to condition monitoring
  - e.g. gearbox monitoring -> detection of bearing damage

---

Goals:
- reduce maintenance costs
  - fewer repairs
  - simpler inspection
  - timely maintenance
- load adaptation in case of damage
- extend service life
- increase safety

---

## There Are 4 Levels

<style scoped>section{font-size:26px;}</style>

**Level 1** - a system can detect that an event has occurred

**Level 2** - ... and where it took place

**Level 3** - ... and what took place (type of event)

**Level 4** - ... and how harmful this event is for the structure

---

## Methods

- modal analysis
- guided ultrasonic waves
- acoustic emission
- load path analyses
  - example: calculate parallel springs
- strain measurement
- model-based approaches

---

## Technical Applications

### Bridges
- Second Penang Bridge - Penang, Malaysia
  ![](https://www.geosig.com/images/page_image_111.png)

---

### Pipelines
- use of torsional waves
- in the chemical industry, pipe lengths > 40000 km per site exist

![bg right fit](../../assets/Figures/Smart%20structural%20health%20monitoring%20(SHM)%20system%20for%20on-board%20localization%20of%20defects%20in%20pipes%20using%20torsional%20ultrasonic%20guided%20waves.png)

<div style="position: absolute; bottom: 10px; left: 120px; color: black; font-size: 20px;">
    Image from S. Patil et al. "Smart structural health monitoring (SHM) system for on-board localization of defects in pipes using torsional ultrasonic guided waves"; arXiv:2403.11110v1
</div>

---

## Technical Applications

Aircraft
- load path analysis
- monitoring of joints
- safety is not the main focus in aviation

![bg right fit](https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig5.jpeg)

![bg right fit](https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig4.jpeg)

![bg vertical fit](https://journals.sagepub.com/cms/10.1177/1475921720919678/asset/images/large/10.1177_1475921720919678-fig2.jpeg)

---

Wind energy

![](https://onlinelibrary.wiley.com/cms/asset/7f3901c5-5735-4b5f-8ce1-655b4e3fcfe7/mfig001.jpg)

---

## Modal Analysis in SHM

$(\mathbf{K}-\omega^2\mathbf{M})\mathbf{\hat{x}}=0$

- natural frequency $\omega=2\pi f$
- mode shapes $\mathbf{\hat{x}}$
  - [MAC](https://community.sw.siemens.com/s/article/modal-assurance-criterion-mac) criterion
  - angle between mode shapes

---

$MAC=\frac{\left|\mathbf{\hat{x}}_i^T\mathbf{\hat{x}}_{i, ref}\right|^2}{\left(\mathbf{\hat{x}}_i^T\mathbf{\hat{x}}_{i}\right)\left(\mathbf{\hat{x}}_{i,ref}^T\mathbf{\hat{x}}_{i, ref}\right)}$

- MAC = 1: mode shapes identical, MAC = 0: orthogonal

[Software](https://github.com/dagghe/pyOMA2?tab=readme-ov-file)

![bg right fit](https://www.researchgate.net/profile/Joseph-Morlier/publication/233854676/figure/fig3/AS:339754907389955@1458015290184/Modal-Assurance-Criteria-MAC-of-modeshapes-of-undamaged-plate-Vs-damaged-plate-gives-no_W640.jpg)

---

## Guided Ultrasonic Waves

- excitation via piezo composites
- reception with piezo composites or fibre Bragg gratings

![bg right fit](https://pub.mdpi-res.com/aerospace/aerospace-10-00430/article_deploy/html/images/aerospace-10-00430-g008.png?1683204034)

---

![](../../assets/Figures/sensornetzwerke.png)

---

## Challenges
- temperature
- humidity
- internal structure of the material
- mode conversion
- stresses in the structure
- ageing

---

## Potentials
Example aircraft
- BVID (barely visible impact damage)
- size is defined by visibility
  - at the empennage the damage is larger than at the wing

- SHM systems allow smaller damage in the design

- an estimated [1 - 5 %](https://elib.dlr.de/123946/1/1475921718813279.pdf) of structural mass could be saved

---

## Microscopy

- analysis of the microstructure of materials
- local analysis of the material or grain composition
- specimen preparation: cutting, embedding, grinding, polishing, **etching** (reveals grain boundaries)
- light sources strongly influence the contrast
- filters

![bg right fit](https://www.ikts.fraunhofer.de/de/abteilungen/werkstoff_prozesscharakterisierung/korrelative_mikroskopie_und_materialdaten/fa_multiskalige-3D-analytik_datenkorrelation_und_praeparation_in_der_halbleiterentwicklung/jcr:content/contentPar/sectioncomponent_cop/sectionParsys/imagerow/imageComponent1/image.img.4col.jpg/1683533051397/39-4-3d-detailansicht-eines-cpu-chips.jpg)

---

## Light Microscopy

- grain size analysis of metals and alloys
- planimetric method
- intercept method (grain boundary intersections with lines drawn into the image by the inspector)
- microstructural constituents (ferrite, pearlite, martensite), inclusions, layer thicknesses

![bg right fit](https://static1.olympus-ims.com/data/Image/appnotes/GrainSizeAnalysis_AppNote_img4_rev.jpg?rev=9463)

---

## Scanning Electron Microscope (SEM)

- uses electron beams for scanning
- resolution therefore much higher: $1 \dots 2$ nm
- magnification up to approx. 1 000 000 : 1 (light microscope approx. 2000 : 1)
- large depth of field → ideal for **fracture surfaces** (fatigue striations, dimples in ductile fracture)
- with EDX: chemical composition

![bg right fit](https://upload.wikimedia.org/wikipedia/commons/e/ef/Funktionsprinzip_REM.gif)

---

## Scanning Probe Microscopy

- scanning the structure with a tip
- the interaction is not mechanical and differs between microscopes
  - tunnelling current
  - van der Waals forces (correlated with spring stiffness)
  - magnetic forces

![bg right fit](https://upload.wikimedia.org/wikipedia/commons/0/0f/AFM_%28used%29_cantilever_in_Scanning_Electron_Microscope%2C_magnification_1000x.GIF)

---

## Summary

<style scoped>section{font-size:24px;}</style>

- **tensile test**: $E$, $R_{p0.2}$/$R_{eH}$, $R_m$, $A$, $Z$ - the basis of every data sheet
- **bending test** for brittle materials, **torsion** for shear
- **fracture toughness** $K_{Ic}$ → critical crack length $a_c$; **impact energy** $KV$ as a quality criterion (transition!)
- **fatigue** and **creep tests** for time-dependent failure
- **hardness**: fast, on the component, estimate of $R_m$
- **NDT**: choose the method by material, defect location and orientation; POD determines what is reliably found
- **SHM**: testing in service with permanently installed sensors

---

## Review Questions

1. Why is $R_{eH}$ given for structural steel, but $R_{p0.2}$ for aluminium?
2. Why does the force in the tensile test drop after $F_{max}$ although the material keeps hardening?
3. Why do you choose S235J2 instead of S235JR for use at −20 °C?
4. Why does magnetic particle testing not find cracks in aluminium?
5. A crack lies perpendicular to the X-ray beam. Why is it hardly visible?
6. Why does ultrasonic testing need a couplant?

---

## Thank You for Your Attention

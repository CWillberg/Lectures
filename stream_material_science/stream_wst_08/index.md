---
marp: true

theme: h2
header: 'Fatigue and Wear'
footer: ''

title: Fatigue and Wear
author: Christian Willberg
---

<style>
.container {
  display: flex;
}
.col {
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
  padding: 0 20px;
}

.centered-image {
  display: block;
  margin: 0 auto;
}
</style>

<style>
footer {
  font-size: 14px;
  color: #888;
  text-align: right;
}
</style>

## Fatigue and Wear

<!-- _class: cols-2 -->

<div class="ldiv">

Prof. Dr.-Ing. Christian Willberg<a href="https://orcid.org/0000-0003-2433-9183"><img src="../../assets/styles/ORCIDiD_iconvector.png" alt="ORCID Symbol" style="height:15px;width:auto;vertical-align: top;background-color:transparent;"></a>
Magdeburg-Stendal University of Applied Sciences

Contact: christian.willberg@h2.de  
Parts of the script are adopted from Prof. Dr.-Ing. Jürgen Häberle  

</div>
<div class="rimg">

<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/stream_material_science/stream_wst_08/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:300px;width:auto;background-color:transparent;">

</div>

---

<!--paginate: true-->




# Learning Objectives

After this lecture, you will be able to:

- Recognize and explain fatigue mechanisms
- Read and interpret Wöhler diagrams
- Distinguish different types of wear
- Name countermeasures to prevent fatigue and wear

---

# Part 1: Fatigue

---

# Fatigue

<details>
<summary>What is fatigue?</summary>

<img src="https://upload.wikimedia.org/wikipedia/commons/7/7e/Sleeping_students.jpg" alt="Alternative text" width="500">

</details>

---

## Definition: Fatigue

**Fatigue** is the progressive failure of a material under cyclic (repeated) loading.

**Important:**
- Load is **below** the tensile strength
- Failure occurs after many load cycles
- Begins with microscopically small cracks

**Everyday example:** Bending a paper clip back and forth repeatedly

---

## Case Study: de Havilland Comet (1954)

<div class="columns">
<div>

- first jet airliner; in 1954 two aircraft broke up in cruise: **56 dead**
- every flight = **one load cycle** (cabin pressurised and released)
- cause: **fatigue cracks** at the corners of fuselage cut-outs (notch effect)
- proof: complete fuselage cycled in a water tank

</div>
<div>

![w:560](https://upload.wikimedia.org/wikipedia/commons/b/b2/Fatigue_Test_on_Fuselage_of_Comet_1_G-ALYU_%2827698073420%29.jpg)

Fuselage section from the fatigue test (G&#8209;ALYU). Consequence: round windows, full-scale tests

</div>
</div>

<div class="quelle">Image: Clemens Vasters, Wikimedia Commons, CC BY 2.0</div>

---

## Case Study: Aloha Airlines 243 (1988)

<div class="columns">
<div>

- Boeing 737, 19 years old, about **90,000 flights** (short island hops)
- at 7,300 m, 5.5 m of the fuselage roof tore off: 1 dead, 65 injured
- cause: **many small fatigue cracks** along a rivet row (plus corrosion) linked up
- each single crack was too small for the visual inspection

</div>
<div>

![w:560](https://upload.wikimedia.org/wikipedia/commons/1/1e/Aloha_Airlines_Flight_243_fuselage.png)

</div>
</div>

<div class="quelle">Image: National Transportation Safety Board (NTSB), public domain</div>

---

## Case Study: ICE Disaster at Eschede (1998)

<div class="columns">
<div>

- ICE 884 derailed at 200 km/h: **101 dead**
- cause: **fatigue fracture of a wheel tyre** on a rubber-sprung wheel
- the tyre deforms in **every revolution**; heavily worn → higher stress
- crack from the **inside**, not detected. Consequence: **monobloc wheels**

</div>
<div>

![](../../assets/Figures/ermuedung/eschede_rad_en.png)

</div>
</div>

---

## What the Cases Have in Common

| Case | Load cycles from | Crack location | Why not detected? |
|---|---|---|---|
| Comet (1954) | fuselage pressure cycles | corner of a cut-out (notch) | fatigue underestimated in design |
| Aloha 243 (1988) | about 90,000 pressure cycles | many small cracks along a rivet row | each crack too small |
| Eschede (1998) | every wheel revolution | inside of the wheel tyre | crack hidden, unsuitable inspection |

<div class="merke">

In all cases the stress was **below the yield strength**. With the S-N curve, notch effect and crack growth the failure was **predictable** – which is exactly what this chapter is about.

</div>

---

## Types of Fatigue

- Typically occurs under cyclic loading
  - **Isothermal mechanical fatigue**
    - Oscillating load
    - Aircraft fuselages (pressure build-up and release)
  - **Thermal fatigue**
    - Furnaces, heating elements
  - **Thermomechanical fatigue**
    - High-pressure vessels
  - **Electrothermal fatigue**
    - Electrical conductors (filaments)

---



<br/>
<iframe width="1150" height="500" src="https://www.youtube.com/embed/_qVXkAWtH60" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>



---
<!-- _header: "" -->


![bg 60%](https://leichtbau.dlr.de/wp-content/uploads/2021/11/Abbildung-2_Innovationsbericht_Wasserstofftank_CG06.png)

---

## Fatigue Mechanism

- The load is below the yield strength $R_{p0.2}$
  - > _Reminder: What does $R_{p0.2}$ mean?_
  - $R_{p0.2}$ = 0.2% proof stress (stress at 0.2% plastic strain)
- Stress concentrations occur at:
  - Material defects (pores, microcracks)
  - In the crystal (dislocations, defects)
- Initially, random regions of plastic deformation form locally under alternating load
- These points represent stress concentration areas that grow over time and can lead to fracture

[Explanatory video](https://www.youtube.com/watch?v=o-6V_JoRX1g)

---

## Three Phases of Fatigue

1. **Crack initiation** (approx. 90% of lifetime)
   - Formation of microcracks at defect sites

2. **Crack propagation** (approx. 10% of lifetime)
   - Slow growth of the crack
   - Visible as "beach marks" on the fracture surface

3. **Final fracture**
   - Spontaneous failure when remaining cross-section is too small

---

## The Wöhler Test

<div class="columns wide-left">
<div>

**August Wöhler** (1819–1914) investigated railway axle failures from 1858 on

**Procedure**
1. many identical, polished specimens
2. load each with a **constant** amplitude $\sigma_a$
3. count cycles $N$ to fracture; no fracture up to $N_G = 10^7$: **run-out**
4. plot on log-log axes

</div>
<div>

![w:520](https://upload.wikimedia.org/wikipedia/commons/1/1c/Woehlerlinie.png)

</div>
</div>

<div class="quelle">Source: Wikimedia Commons, "Woehlerlinie.png"</div>

---

## Regions of the S-N Curve

<div class="columns">
<div>

| Region | Cycles |
|---|---|
| Low cycle fatigue (LCF) | $N < 10^4$ |
| Finite life (HCF) | $10^4 … N_D$ |
| Fatigue limit (FL) | $N > N_D$ |

- $N_D$: knee point, steel $10^6 … 10^7$
- $\sigma_D$: fatigue limit
- rule of thumb, steel, smooth specimen: $\sigma_W \approx 0.4 … 0.5 \cdot R_m$
- for $N \to 1$ the curve approaches the tensile strength $R_m$

</div>
<div>

![](../../assets/Figures/woehler/woehler_bereiche_en.png)

</div>
</div>

---

## Scatter of Test Results

<div class="columns">
<div>

- identical specimens, identical load → cycles to failure scatter by a **factor of 3 … 10**
- causes: defects, inclusions, surface, microstructure
- statistical evaluation: lines of equal **probability of survival** $P_S$
- handbook values mostly for $P_S = 50\,\%$, design often with $P_S = 90 … 99\,\%$

<div class="merke">

An S-N curve without $P_S$ is a mean value – not a safe limit.

</div>

</div>
<div>

![](../../assets/Figures/woehler/woehler_streuung_en.png)

</div>
</div>

---

## Fatigue Limit: Not Every Material Has One

<div class="columns">
<div>

- **steel, titanium** (bcc/hcp): distinct knee, no fracture below it
- **Al, Cu, Ni alloys** (fcc): no knee, the curve keeps falling
  → **endurance strength** defined at e.g. $N = 10^8$
- **corrosion** removes the fatigue limit of steel as well (corrosion fatigue)
- very high cycle numbers ($N > 10^8$, VHCF): steel can still fail (cracks from internal inclusions)

</div>
<div>

![](../../assets/Figures/woehler/woehler_werkstoffe_en.png)

</div>
</div>

---

## Finite Life Calculation (Basquin)

In the finite life region the S-N curve is a **straight line** on log-log axes:

<div class="eq">

$$N = N_D \cdot \left(\frac{\sigma_a}{\sigma_D}\right)^{-k} \qquad \text{for } \sigma_a > \sigma_D$$

</div>

- $k$: **slope exponent** – the larger $k$, the flatter the curve
- typical: welded joints $k = 3$, notched components $k \approx 5$, smooth specimens $k \approx 8 … 15$

<div class="merke">

Small stress increase, large effect: for $k = 6$ only **12 % more** stress halves the lifetime ($1.12^6 \approx 2$).

</div>

---

## S-N Diagram – Application and Limits

**Application**
- design: infinite life ($\sigma_a < \sigma_D$) or finite life (required lifetime $N$)
- lifetime prediction, material selection, inspection intervals

**Limits**
- only valid for the tested material, specimen shape and stress ratio $R$ of the test
- a component is weaker than the smooth specimen: notches, surface, size, environment (→ reduction factors)
- real loads have varying amplitudes → load spectrum and damage accumulation (Palmgren-Miner)

---

## Stress Ratio and Mean Stress

**Stress ratio:**
$$R = \frac{\sigma_u}{\sigma_o}$$

**Mean stress:**
$$\sigma_m=\frac{\sigma_u+\sigma_o}{2}$$

**Stress amplitude:**
$$\sigma_a=\frac{\sigma_o-\sigma_u}{2}$$

$\sigma_o$ - Upper stress
$\sigma_u$ - Lower stress

![bg right 90%](../../assets/Figures/sinuskurven_mit_offset.png)

---

## Different Loading Cases

| Loading case | R-ratio | Example |
|----------------|--------------|----------|
| Fully reversed | R = -1 | Bending shaft |
| Pulsating | 0 < R < 1 | Tension spring |
| Tension pulsating | R = 0 | Cable with self-weight |
| Compression pulsating | R = ∞ | Compression spring |

**Note:** The higher the mean stress, the lower the tolerable amplitude!

---

## Calculation Example: Stress Calculation

**Given:**
- Upper stress: $\sigma_o = 200$ MPa
- Lower stress: $\sigma_u = -100$ MPa

**Find:**
- Stress ratio R
- Mean stress $\sigma_m$
- Stress amplitude $\sigma_a$

---

## Solution

$$R = \frac{\sigma_u}{\sigma_o} = \frac{-100}{200} = -0.5$$

$$\sigma_m = \frac{\sigma_u + \sigma_o}{2} = \frac{-100 + 200}{2} = 50 \text{ MPa}$$

$$\sigma_a = \frac{\sigma_o - \sigma_u}{2} = \frac{200-(-100)}{2} = 150 \text{ MPa}$$

**Interpretation:** Fully reversed loading with tensile mean stress

---
<!-- _header: "" -->

![bg](https://www.ing-hanke.de/wp-content/uploads/2022/05/Fatigue_Bereiche.jpg)

---

## Constant Life Diagrams

**Purpose:** Representation of allowable stresses as a function of mean stress and amplitude

**Two main types:**
- Haigh diagram
- Smith diagram

Both recommended according to DIN 50100

---

## Haigh Diagram

**Axes:**
- X-axis: Mean stress $\sigma_m$
- Y-axis: Stress amplitude $\sigma_a$

**Interpretation:**
- Each curve represents a number of load cycles
- Area inside the curve: safe
- Area outside: failure

![bg right 90%](https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-erstellung.jpg)

---

## Haigh Diagram - Application

<div class="columns wide-right">
<div>

<div class="merke">

**Lines of constant R-ratio** run as straight lines through the origin

</div>
</div>
<div>

![](https://www.tec-science.com/wp-content/uploads/2021/03/de-dauerschwingversuch-haigh-diagramm-spannungsverhaeltnis.jpg)

</div>
</div>

<div class="quelle">Image: tec-science.com</div>

---

## Smith Diagram

- X-axis: Mean stress $\sigma_m$
- Y-axis: Upper and lower stress $\sigma_o$, $\sigma_u$

**Construction:**
- Draw angle bisector
- Top and bottom (parallel lines) → static compression and tensile strength
- Curves are determined from Wöhler experiments with different R

![bg right 80%](https://www.ing-hanke.de/wp-content/uploads/2020/03/Dauerfestigkeitsschaulbild_Smith-Diagramm.jpg)

---

## Smith vs. Haigh - Comparison

| Property | Smith Diagram | Haigh Diagram |
|-------------|----------------|----------------|
| Y-axis | $\sigma_o$, $\sigma_u$ | $\sigma_a$ |
| Clarity | Better for practitioners | Better for calculation |
| Representation R | Lines through intersection with angle bisector | Lines through origin |
| Usage | Construction | Science |

---

## Term Definitions

- **Lifetime:** Number of cycles until failure
- **Fatigue crack:** Crack formed by repeated loading
- **Fatigue fracture:** Final failure
- **Low Cycle Fatigue (LCF):** N < 10⁴
- **High Cycle Fatigue (HCF):** 10⁴ < N < 10⁶
- **Very High Cycle Fatigue (VHCF):** N > 10⁶

![bg right fit 60%](https://upload.wikimedia.org/wikipedia/commons/9/96/Pedalarm_Bruch.jpg)
![bg vertical 60%](https://farm6.staticflickr.com/5522/12140479094_6f746014ab_z.jpg)

---

## Factors Influencing Fatigue Strength

1. **Material**
   - Strength, toughness, microstructure

2. **Component geometry**
   - Notches, transitions, cross-section changes

3. **Surface**
   - Roughness, residual stresses, work hardening

4. **Environment**
   - Temperature, corrosion, frequency

---

## Notch Effect

**Form factor:** $\alpha_k = \frac{\sigma_{max}}{\sigma_{nom}}$

**Notch sensitivity factor:** $\beta_k = \frac{\sigma_{D,smooth}}{\sigma_{D,notch}}$

**Important:**
- Notches concentrate stresses
- $\beta_k$ is always < $\alpha_k$ (material can deform plastically locally)
- Avoid sharp transitions in design!

![bg right 90%](https://www.maschinenbau-wissen.de/bilder/skripte/mechanik/kerbspannung-01.PNG)

---

## Countermeasures Against Fatigue

**Design:**
- Reduce notch effect (increase radii)
- Avoid stress concentrations
- Adapt design so local stress does not exceed allowable limits

**Material technology:**
- Material adaptation (higher strength)
- Heat treatment

---

**Surface treatment:**
- Smooth surface (polishing)
- Introduce compressive residual stresses (e.g., shot peening)

**Operation:**
- Regular inspections


![bg fit right](https://www.ing-hanke.de/wp-content/uploads/2020/03/Abminderungsfaktoren_Dauerfestigkeit_Rauheit_Sproedheit_Stahl.jpg)

---

## Calculation Example: Lifetime Estimation

<div class="aufgabe">

**Given:**
- steel component, fatigue limit $\sigma_D = 300$ MPa at $N_D = 10^7$
- slope exponent of the S-N curve $k = 10$
- operating stress $\sigma_a = 400$ MPa

**Find:**
a) expected lifetime $N$
b) lifetime if the amplitude is reduced to 350 MPa

</div>

---

## Solution

<div class="loesung">

**a)**

$$N = N_D \cdot \left(\frac{\sigma_a}{\sigma_D}\right)^{-k} = 10^7 \cdot \left(\frac{400}{300}\right)^{-10} = \frac{10^7}{17.76} \approx 5.6 \cdot 10^5$$

**b)**

$$N = 10^7 \cdot \left(\frac{350}{300}\right)^{-10} = \frac{10^7}{4.67} \approx 2.1 \cdot 10^6$$

</div>

**Interpretation:** 12.5 % less stress → almost **four times** the lifetime ($5.6 \cdot 10^5 \to 2.1 \cdot 10^6$)

---

## Summary Part 1: Fatigue

- Fatigue = failure under cyclic loading below yield strength
- Wöhler diagram describes stress vs. number of load cycles
- Constant life diagrams (Smith/Haigh) consider mean stress
- Three phases: initiation, propagation, final fracture
- Countermeasures: design, material, surface, inspection

---

# Part 2: Wear

---

## Definition: Wear

**Wear** is a permanent change in form and material at the surface of solids as a result of friction

**Important:**
- Technologically unintended
- Represents functional failure
- Leads to dimensional changes and loss of function

---

## Factors Influencing Wear

Influenced by:
- **Friction pair** (e.g., metal-metal, metal-plastic)
- **Condition of boundary layers** and intermediate material (lubricant)
- **Type of motion** (sliding, rolling, impact)
- **Load level** (surface pressure, velocity)

---

## Four Main Types of Wear

**Adhesive wear**
**Abrasive wear**
**Surface fatigue**
**Tribooxidation**

Often several mechanisms occur simultaneously!

---

## Adhesive Wear (Scuffing)

**Mechanism:**
- Occurs with insufficient lubrication
- At high surface pressure, surfaces adhere to each other (cold welding)
- When sliding occurs, surface layer particles are torn out
- Holes and flake-like material particles form
- These often adhere to the sliding surface of the harder partner

**Typical damage:** Scuffing, material transfer, "welding"

---

## Surface Parameters / Surface Roughness

**Important parameters:**
- **$R_a$:** Arithmetic mean roughness
- **$R_z$:** Mean roughness depth
- **$R_t$:** Total height of profile

**Rule:** The smoother the surface, the lower the wear (with adequate lubrication!)

![bg right fit](https://upload.wikimedia.org/wikipedia/commons/3/31/Rt%2BRv%2BRp.gif)


---

## Abrasive Wear (Grooving)

**Mechanism:**
- Hard particles in a lubricant or
- Roughness peaks of a friction partner
- penetrate into the surface layer
- → scratching and micro-machining occur
- Also: grooving wear or erosive wear

**Countermeasures:**
- Correct choice of material pairing
- Metal-plastic or metal-ceramic pairings
- Filter lubrication

---

## Practical Example: Wind Energy

- Sand in the wind "sands down" the rotor blades
- Surface becomes rough
- Aerodynamic efficiency decreases
- Energy losses of up to 20%!

**Solution:**
- Coatings
- Regular maintenance

![bg right 100%](https://encyclopedia.pub/media/item_content/202209/6333de2d03ef5energies-15-05672-g008.png)

---

## Surface Fatigue

**Mechanism:**
- Alternating or pulsating mechanical stresses at the surface
- Similar to fatigue (cyclic loading)
- Leads to fatigue or creep of the material
- Material "fatigues" and flakes off

**Typical for:**
- Rolling bearings
- Gears
- Wheel-rail contact

---

## Tribooxidation (Fretting Corrosion)

- Formation of intermediate layers (e.g., oxide layers)
- Through chemical reaction
- Mechanical destruction by movement of components
- Loose, abrasive oxidation product forms

---
## Tribooxidation (Fretting Corrosion)
**Special feature:**
- Almost always occurs together with adhesive wear
- Also called "fretting rust"

![bg right fit](https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg)

---

## Overview of Wear Types by Loading

| Wear type | Appearance | Primary occurrence |
|---------------|-------------|-------------------|
| **Sliding wear** | Grooves or scoring from abrasion, material transfer, or local melting | Unlubricated bearings, clutches, brakes |
| **Rolling wear** | Flaking from fatigue cracks | Wheel/rail, rolling bearings |
| **Pitting** | Pit formation | Rolling elements, especially gears |

---

## Overview of Wear Types (Continued)

| Wear type | Appearance | Primary occurrence |
|---------------|-------------|-------------------|
| **Abrasive wear** | Plastic deformation, erosion | Excavators, bulk material transport, particle impact |
| **Cavitation** | Surface damage from vapor bubble impact | Water turbines, pumps |
| **Tribooxidation** | Loose oxidation product | Machine elements with form-fit or force-fit connections |

---

## Sliding Wear - Quantification

**Wear path ratio:**
$$W = k \cdot \frac{F_N}{A} \cdot 10^6$$

Where:
- $k$ = specific wear coefficient in $\left[\frac{mm^3}{Nm}\right]$ (load-independent, material-specific)
- $F_N$ = normal force
- $A$ = bearing surface

---

Influenced by:
- Mean roughness depth $R_z$
- Contact pressure
- Sliding velocity

![bg right fit 90%](https://media.springernature.com/original/springer-static/image/chp:10.1007%2F978-3-658-17851-2_4/MediaObjects/299062_3_De_4_Fig17_HTML.gif)

---

## Calculation Example: Wear Calculation

**Given:**
- Plain bearing with $k = 2 \cdot 10^{-6}$ mm³/(Nm)
- Normal force: $F_N = 1000$ N
- Bearing surface: $A = 10$ cm² = 1000 mm²
- Sliding distance: $s = 1000$ m

**Find:** Volume wear $V$

---

## Solution

**Wear intensity:**
$$W = k \cdot \frac{F_N}{A} \cdot 10^6 = 2 \cdot 10^{-6} \cdot \frac{1000}{1000} \cdot 10^6 = 2 \text{ mm}^3/\text{m}$$

**Volume wear:**
$$V = W \cdot s = 2 \cdot 1000 = 2000 \text{ mm}^3 = 2 \text{ cm}^3$$

**Interpretation:** After 1000 m sliding distance, 2 cm³ of material has been removed

---

## Rolling Wear

**Special feature:**
- [Rolling](https://link.springer.com/chapter/10.1007/978-3-658-17851-2_6) combines rolling and sliding (slip)
- Small contact area → high surface pressure (Hertzian pressure)
- Leads to surface fatigue

**Damage mechanisms:**
- Plastic deformation
- Microstructural changes
- Crack formation and propagation

![bg right fit 70%](https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig1_HTML.gif?as=webp)

---

## Lubrication in Rolling Wear

**Specific lubricant film thickness:**
$$\lambda = \frac{h_{min}}{R_q}$$

Where:
- $h_{min}$ = minimum lubricant film thickness
- $R_q$ = root mean square roughness

![bg right fit 60%](https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig10_HTML.gif?as=webp)


---

**Lubrication states:**
- $\lambda < 1$: Boundary lubrication (solid contact)
- $1 < \lambda < 3$: Mixed lubrication
- $\lambda > 3$: Hydrodynamic lubrication (ideal)

![bg right fit 60%](https://media.springernature.com/full/springer-static/image/chp%3A10.1007%2F978-3-658-17851-2_6/MediaObjects/299062_3_De_6_Fig10_HTML.gif?as=webp)

---

# Cavitation - Physical Background


<details>
<summary>Physical cause?</summary>
<div>

**Bernoulli principle:**
- Static pressure depends on the velocity of a fluid
- When falling below vapor pressure, vapor bubbles form
- These bubbles move into areas with higher pressure
- Bubbles condense abruptly
- → Pressure and temperature peaks occur (up to 1000 bar!)
</div>
</details>


---


# Cavitation - Physical Background

<br/>
<iframe width="1150" height="500" src="https://www.youtube.com/embed/J0H0Nw44oA4" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

---

## Cavitation Damage

- Local loads on the surface (microjet at high velocity)
- Areas fatigue and break off ("pitting")

**Impairment:**
- Efficiency reduction
- Corrosion (on roughened surface)
- Areas where cracks can initiate
- Noise and vibrations

![bg right fit](https://upload.wikimedia.org/wikipedia/commons/b/bf/Cavitation.jpg)

---

## Cavitation - Countermeasures

1. **Design:**
   - Avoid areas of low pressure
   - Flow optimization

2. **Material:**
   - Cavitation-resistant materials
   - Coatings

3. **Operating mode:**
   - Increase pressure
   - Lower temperature
   - Adjust speed

---

## Fretting Corrosion (Fretting Rust)

**Mechanism:**
- Small sliding movements between two highly loaded components
- Mostly with insufficient interference → loose fits
- Oxidation product acts abrasively
- Intensifies wear

![bg right fit](https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg)

---

**Recognition features:**
- Rust-colored powder (for steel: Fe₃O₄)
- At fit surfaces (shafts, hubs)

![bg right fit](https://upload.wikimedia.org/wikipedia/commons/2/27/Corrosion_de_contact_sur_un_bout_d%27arbre_01.jpg)

---

## Countermeasures for Fretting Corrosion

1. **Fit adjustment:**
   - Sufficient interference
   - Tight press fit

2. **Material selection:**
   - Stainless steels
   - Coatings

3. **Design:**
   - Avoid relative movements
   - Shrink fits instead of adhesive bonds

---

4. **Assembly:**
   - Clean, dry surfaces
   - Use assembly paste

---

## Material Pairings

**Basic principle:** "Hard against soft"

| Pairing | Wear behavior | Application |
|---------|---------------------|-----------|
| Steel-steel | Unfavorable (adhesion) | With lubrication |
| Steel-bronze | Good | Plain bearings |
| Steel-plastic | Very good | Dry running possible |
| Ceramic-steel | Good at high temperatures | High performance |

---

## Comparison: Fatigue vs. Wear

| Property | Fatigue | Wear |
|-------------|----------|------------|
| Cause | Cyclic loading | Friction/contact |
| Location | Volume and surface | Surface only |
| Damage | Crack formation | Material removal |
| Failure | Sudden (fracture) | Gradual (dimensional change) |
| Prediction | With Wöhler diagram | With wear rates |

---

## Summary Part 2: Wear

- Wear = surface damage through friction
- Four main types: adhesive, abrasive, surface fatigue, tribooxidation
- Quantification possible via wear coefficient
- Countermeasures: material selection, lubrication, design
- Cavitation as special case in flows

---

## Practical Application: Wear Protection

**Design measures:**
- Make wear parts replaceable
- Provide lubrication system
- Optimize surface roughness

**Operating measures:**
- Regular lubrication
- Monitoring (condition monitoring)
- Timely replacement

**Economics:** Prevention is cheaper than repair!

---

## Comprehension Questions

1. Why does a material fail in fatigue below the yield strength?
2. What is the difference between fatigue limit and finite life?
3. Which type of wear occurs in an unlubricated bearing?
4. How can cavitation in pumps be prevented?
5. Why is surface roughness important for wear?


---

## Summary Overall Lecture

**Fatigue:**
- Failure through cyclic loading
- Wöhler diagram as central tool
- Three phases: initiation, propagation, fracture

**Wear:**
- Undesired surface damage through friction


**Together:** Both lead to component failure and are avoidable or minimizable through appropriate measures


---

## Questions?

![bg right 70%](https://upload.wikimedia.org/wikipedia/commons/thumb/4/48/Question_mark_alternate.svg/1200px-Question_mark_alternate.svg.png)

**Contact:**
christian.willberg@h2.de



![bg right](https://upload.wikimedia.org/wikipedia/commons/b/bd/Smith2.svg)
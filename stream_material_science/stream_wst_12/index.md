---
marp: true

theme: h2
header: 'Sustainability'
footer: ''

title: Materials-and-Production-Engineering-Lecture  Sustainability
author: Christian Willberg
---

<style>
footer { font-size: 14px; color: #888; text-align: right; }
img[alt="ORCID"] { height: 15px !important; width: auto !important; vertical-align: top !important; display: inline !important; margin: 0 !important; }
</style>

## Materials and Production Engineering - Sustainability

<!-- _class: cols-2 -->

<div class="ldiv">

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

Contact: christian.willberg@h2.de

</div>
<div class="rimg">

<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/stream_material_science/stream_wst_12/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:300px;width:auto;background-color:transparent;">

</div>

---

<!--paginate: true-->

# Learning Objectives

<div class="kasten">

- describe the life cycle of a component and name the phases of a life cycle assessment
- classify the carbon footprint and recyclability of important materials
- compare materials by CO₂ **per function** instead of per kilogram
- estimate when lightweight design pays off over the use phase
- apply rules of design for recycling

</div>

---

## Why Sustainability Is a Materials Topic

- Producing materials causes a large share of global greenhouse gas emissions:
  - **steel** about 7 … 9 %
  - **cement** about 7 … 8 %
  - **aluminium** about 2 %
- Raw materials are limited, some are **critical** (supply risk)
- Legislation and customers ask for evidence: LCA, carbon footprint, recycling rate

<div class="merke">

Material selection during design fixes a large part of a product's environmental impact - later it can hardly be changed.

</div>

<div class="quelle">Sources: worldsteel association; International Energy Agency (IEA); International Aluminium Institute (IAI) - shares rounded</div>

---

## Life Cycle of a Component

![bg right fit](../../assets/Figures/nachhaltigkeit/lebenszyklus_en.png)

- **raw material → material → manufacturing → use → end of life**
- every phase consumes energy and causes emissions
- which phase dominates depends on the product:
  - bridge, building: **production**
  - car, aircraft: **use**
- loops: reuse, remanufacture, recycle

---

## Life Cycle Assessment (ISO 14040/14044)

1. **Goal and scope** - functional unit, system boundaries (e.g. "cradle to gate" or "cradle to grave")
2. **Inventory analysis** - record all material and energy flows
3. **Impact assessment** - impact categories, e.g.
   - global warming potential (GWP) in kg CO₂ equivalent
   - primary energy, water use, acidification
4. **Interpretation** - hot spots, comparison of variants

<div class="hinweis">

**Functional unit:** always compare the same **function** (e.g. "a tie that carries 10 kN"), not the same mass.

</div>

---

## Carbon Footprint of Materials

![bg right fit](../../assets/Figures/nachhaltigkeit/co2_werkstoffe_en.png)

- values **cradle to gate** (production only, no use phase)
- wide range: electricity mix, process, recycled content
- **recycling** reduces it strongly: aluminium about 95 % less energy, steel from scrap about a quarter of the emissions

<div class="quelle">Typical values after M. F. Ashby: Materials and the Environment, 3rd ed. 2021; worldsteel; IAI</div>

---

## Recycling of the Material Groups

| Material | Recycling | Limits |
|---|---|---|
| steel, aluminium, copper | almost any number of times, no loss of properties | tramp elements (e.g. Cu in steel scrap), many alloys |
| thermoplastics | remelt and reshape | chain degradation, mixing → often **downcycling** |
| thermosets, elastomers | cannot be melted | mostly shredding or energy recovery |
| fibre composites (CFRP, GFRP) | recover fibres (pyrolysis, solvolysis) | shorter fibres, costly |
| ceramics, glass | glass well, technical ceramics hardly | sorting purity |

---

## Circular Economy

**Waste hierarchy** (EU Waste Framework Directive) - in this order:

1. **prevention**
2. preparing for **re-use**
3. **recycling**
4. other recovery, e.g. energy recovery
5. **disposal**

<div class="merke">

Recycling is not the best option, only level 3. A component that lasts longer or is reused saves more than any recycling.

</div>

---

## Material Selection: CO₂ per Function

Example: tie with a required **stiffness** (force $F$, length $L$, allowed elongation $\Delta L$)

$$A = \frac{F\,L}{E\,\Delta L} \qquad m = \rho\,A\,L \qquad m_{CO_2} = c\cdot m$$

The carbon footprint of the tie is therefore

$$m_{CO_2} = \frac{F\,L^2}{\Delta L}\cdot\frac{\rho\, c}{E}$$

<div class="merke">

The **material index** $\rho\,c/E$ decides - not $c$ alone. A material with a high CO₂ per kg can do well per function if it is very stiff and light.

</div>

---

## Exercise 1: Tie

<div class="aufgabe">

A tie ($L = 2\ \text{m}$) carries $F = 10\ \text{kN}$ and may elongate by at most $\Delta L = 1\ \text{mm}$.

| Material | $E$ in GPa | $\rho$ in kg/m³ | $c$ in kg CO₂/kg |
|---|---|---|---|
| steel (blast furnace) | 210 | 7850 | 2.0 |
| aluminium primary / recycled | 70 | 2700 | 12 / 0.8 |
| CFRP | 120 | 1550 | 25 |
| timber (along the grain) | 11 | 500 | 0.4 |

Calculate cross-section, mass and carbon footprint for each material. Which one is best?

</div>

---

## Solution Exercise 1

<div class="loesung">

$A = F L / (E\,\Delta L)$, $\ m = \rho A L$, $\ m_{CO_2} = c\,m$

| Material | $A$ in mm² | $m$ in kg | $m_{CO_2}$ in kg |
|---|---|---|---|
| steel | 95 | 1.50 | 3.0 |
| aluminium primary | 286 | 1.54 | 18.5 |
| aluminium recycled | 286 | 1.54 | 1.2 |
| CFRP | 167 | 0.52 | 12.9 |
| timber | 1818 | 1.82 | 0.7 |

</div>

CFRP is the lightest, timber and recycled aluminium have the lowest footprint. Primary aluminium is **15 times** worse than recycled.

---

## Lightweight Design and the Use Phase

- In vehicles every kilogram less saves **fuel or electricity** - over the whole mileage
- Rule of thumb, car with combustion engine: **about 0.3 … 0.5 l per 100 km per 100 kg** of mass
- Burning 1 l of petrol emits about **2.4 kg CO₂**
- Lightweight design with "CO₂-expensive" materials (primary aluminium, CFRP) pays off only after a **break-even distance**

<div class="hinweis">

For an electric car the saving depends strongly on the electricity mix - the production phase becomes **more important**.

</div>

---

## Exercise 2: Aluminium Bonnet?

<div class="aufgabe">

A steel bonnet (15 kg) is to be replaced by an aluminium one (8 kg).

- CO₂ of the materials: steel 2.0 kg/kg, aluminium primary 12 kg/kg, recycled 0.8 kg/kg
- fuel saving: 0.35 l per 100 km per 100 kg, 2.4 kg CO₂ per litre
- vehicle mileage: 200,000 km

a) additional or reduced emissions in production?
b) after which distance does the (primary) aluminium bonnet break even?
c) what about recycled aluminium?

</div>

---

## Solution Exercise 2

<div class="loesung">

a) steel: $15 \cdot 2.0 = 30\ \text{kg}$ CO₂, aluminium primary: $8 \cdot 12 = 96\ \text{kg}$ → **66 kg more**

b) saving: $7\ \text{kg} \to 0.35 \cdot \tfrac{7}{100} = 0.0245\ \text{l}/100\ \text{km}$, i.e. $0.059\ \text{kg CO}_2$ per 100 km

$$s = \frac{66\ \text{kg}}{0.059\ \text{kg}/100\ \text{km}} \approx 112{,}000\ \text{km}$$

over 200,000 km: advantage about 52 kg CO₂

c) recycled: $8 \cdot 0.8 = 6.4\ \text{kg}$ - already **better** than steel in production

</div>

---

## Critical Raw Materials

- The EU keeps a list of **critical raw materials**: high economic importance, high supply risk
- Examples from materials engineering:
  - **magnesium** (lightweight design, alloying element in aluminium)
  - **cobalt, tungsten** (hard metals, superalloys)
  - **rare earth elements** (permanent magnets)
  - **lithium, natural graphite** (batteries)
- Countermeasures: economical use, substitution, recycling, recovery from end-of-life products

<div class="quelle">Source: European Commission, list of critical raw materials (Critical Raw Materials Act, 2024)</div>

---

## Design for Recycling

- **few, pure materials** - avoid material diversity
- **detachable joints** (screws, clips) instead of bonding and hybrid construction where possible
- **mark** plastics (e.g. `>PP<` according to ISO 11469)
- avoid incompatible pairs, e.g. copper in steel parts, steel inserts in cast aluminium
- plan for disassembly: accessibility, standard tools
- extend the **service life**: corrosion protection, replaceable wear parts, repairable

---

## Current Developments

- **Green steel:** direct reduction with hydrogen instead of the blast furnace, then electric arc furnace
- **Aluminium** with renewable electricity and a high recycled content
- **Natural fibres and bio-based plastics** (e.g. flax, PLA) - not automatically better, an LCA is needed
- **CFRP recycling** and re-use of fibres
- **Regulation:** EU Ecodesign Regulation with digital product passport, Carbon Border Adjustment Mechanism (CBAM) for steel and aluminium

---

## Summary

- Material production is a major source of emissions - steel, cement, aluminium
- LCA according to ISO 14040/14044: always refer to a **functional unit**
- Recycling saves a lot, but is only level 3 of the waste hierarchy
- Compare materials by CO₂ **per function**, e.g. $\rho\,c/E$ for stiff ties
- Lightweight design pays off over the use phase - after a break-even distance
- Design decides on recyclability and service life

---

## Review Questions

1. Name the four phases of a life cycle assessment.
2. Why are materials compared per function and not per kilogram?
3. Why is recycled aluminium so much better than primary aluminium?
4. Which levels does the waste hierarchy have?
5. When does lightweight design with CFRP pay off in a vehicle?
6. Name three rules of design for recycling.

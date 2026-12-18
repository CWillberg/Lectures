---
marp: true

theme: h2
header: 'Corrosion'
footer: ''

title: Corrosion
author: Christian Willberg
---



<style>
footer {
    font-size: 14px; /* Footer font size */
    color: #888; /* Footer color */
    text-align: right; /* Footer alignment */
}
</style>


## Corrosion

<!-- _class: cols-2 -->

<div class="ldiv">

Prof. Dr.-Ing.  Christian Willberg<a href="https://orcid.org/0000-0003-2433-9183"><img src="../../assets/styles/ORCIDiD_iconvector.png" alt="ORCID Symbol" style="height:15px;width:auto;vertical-align: top;background-color:transparent;"></a>
Magdeburg-Stendal University of Applied Sciences 

Contact: christian.willberg@h2.de
Parts of the script are taken from \
Prof. Dr.-Ing. Jürgen Häberle

</div>
<div class="rimg">

<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/stream_material_science/stream_wst_10/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:300px;width:auto;background-color:transparent;">

</div>



---

<!--paginate: true-->

# Contents

- Why corrosion matters
- Electrochemical fundamentals
- Forms of corrosion with examples
- Corrosion protection
- Exercises




![bg right](https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg)


---

# Corrosion

---

## Learning Objectives

After this lecture you can ...

- explain corrosion as an **electrochemical process**: anode, cathode, electrolyte, electronic conduction
- use the **electrochemical series** to predict which metal is attacked
- recognise the most important **forms of corrosion** and name their causes
- calculate metal loss and anode consumption with **Faraday's law**
- select and justify a suitable **protection concept**

---

## Why Corrosion Matters

<div class="columns">
<div>

- global cost approx. **3–4 % of gross domestic product** (NACE study 2016: 2.5 trillion US-$)
- a large part could be avoided with known methods
- safety: bridges, pipelines, pressure vessels, aircraft
- resources: corroded steel has to be produced again

</div>
<div>

<div class="hinweis">

**Silver Bridge (USA, 1967):** a crack in a chain link (eyebar) grew by **stress corrosion cracking** and corrosion fatigue. The bridge collapsed, 46 people died. The crack was in a location that could not be inspected.

</div>

</div>
</div>

<div class="quelle">Source: NACE International, IMPACT study (2016)</div>

---

## Definition

<div class="kasten">

**Corrosion** (ISO 8044): physicochemical interaction between a metal and its environment that results in changes in the properties of the metal.
**Corrosion damage:** the function of the component or system is impaired.

</div>

- Not every corrosion is damage: the patina on copper and the oxide layer on aluminium **protect**
- **Why do metals corrode?** Energy is added to the ore during smelting. The metal wants to return to a state of low energy: oxide, hydroxide, salt. Rust (FeOOH) resembles iron ore.

---

## Chemical and Electrochemical Corrosion

<div class="columns">
<div>

**Chemical corrosion**
- direct reaction with a gas, without electrolyte
- mainly at **high temperatures**: scaling during forging and hot rolling

$$\mathrm{2\,Fe + O_2 \rightarrow 2\,FeO}$$

- the scale grows more slowly over time (diffusion through the layer)

</div>
<div>

**Electrochemical corrosion**
- in the presence of an **electrolyte** (water, moisture film, soil)
- oxidation and reduction take place **at separate locations**, connected by an electric circuit
- **more than 90 %** of all corrosion damage
- a moisture film of a few nanometres is enough (relative humidity above approx. 60 %)

</div>
</div>

---

# Electrochemical Fundamentals

---

## Redox Reaction: Oxidation and Reduction

<div class="columns">
<div>

**Oxidation** = loss of electrons, takes place at the **anode**

$$\mathrm{Fe \rightarrow Fe^{2+} + 2\,e^-}$$

**Reduction** = gain of electrons, takes place at the **cathode**

$$\mathrm{O_2 + 2\,H_2O + 4\,e^- \rightarrow 4\,OH^-}$$

</div>
<div>

- both partial reactions **always** run simultaneously: electrons are not stored
- charge balance: electrons released = electrons consumed
- mnemonic: **OIL RIG** – oxidation is loss, reduction is gain; **An Ox** and **Red Cat**

<div class="merke">

The metal dissolves only at the **anode**. At the cathode another substance is reduced (usually oxygen).

</div>

</div>
</div>

---

## The Corrosion Cell: Four Conditions

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

Electrochemical corrosion needs **all four**:

1. **anode**: less noble area, metal is oxidised
2. **cathode**: more noble area, reduction
3. **electronic connection** (metal)
4. **electrolyte**: ionic conductor, closes the circuit

<div class="merke">

If **one** condition is missing, there is no corrosion. Every protection method interrupts one of them.

</div>

</div>
<div>

![w:560](../../assets/Figures/korrosion/korrosionselement_en.png)

</div>
</div>

---

## Electrolyte

- medium in which **ions** can move (ionic conduction, not electronic conduction)
- examples: rain and tap water, seawater, condensate, moist soil, pore water in concrete, molten salts
- **conductivity** rises with salt content: seawater (approx. 5 S/m) is about 100 times more conductive than tap water
  - higher conductivity → anode and cathode can be further apart → stronger galvanic corrosion
- the **pH value** determines which cathodic reaction takes place:
  - pH < 7 acidic, pH = 7 neutral, pH > 7 basic (alkaline)
- **chloride ions** (road salt, seawater) locally destroy protective layers → pitting

---

## Electrode Potential

<div class="columns">
<div>

- when a metal is immersed in an electrolyte, metal ions go into solution, electrons stay behind
- an electric **double layer** forms with a voltage: the electrode potential
- cannot be measured on its own → measured against a **reference electrode**
- **standard hydrogen electrode (SHE)**: 0 V by definition
- standard conditions: 25 °C, ion activity 1 mol/l

</div>
<div>

**Less noble** (strongly negative): releases electrons easily, dissolves readily → becomes the **anode**

**Noble** (positive): releases electrons reluctantly → becomes the **cathode**

<div class="hinweis">

In practice, saturated calomel (SCE), silver/silver chloride or copper/copper sulphate electrodes are used. The values are then shifted relative to the SHE.

</div>

</div>
</div>

---

## Electrochemical Series

<style scoped>section{font-size:22px;}</style>

<div class="columns">
<div>

| Electrode | $E^0$ vs. SHE |
|---|---|
| $\mathrm{Au^{3+}/Au}$ | +1.50 V |
| $\mathrm{Pt^{2+}/Pt}$ | +1.18 V |
| $\mathrm{Ag^{+}/Ag}$ | +0.80 V |
| $\mathrm{Cu^{2+}/Cu}$ | +0.34 V |
| $\mathrm{2H^{+}/H_2}$ | **0.00 V** |
| $\mathrm{Pb^{2+}/Pb}$ | −0.13 V |
| $\mathrm{Sn^{2+}/Sn}$ | −0.14 V |

</div>
<div>

| Electrode | $E^0$ vs. SHE |
|---|---|
| $\mathrm{Ni^{2+}/Ni}$ | −0.25 V |
| $\mathrm{Fe^{2+}/Fe}$ | −0.44 V |
| $\mathrm{Cr^{3+}/Cr}$ | −0.74 V |
| $\mathrm{Zn^{2+}/Zn}$ | −0.76 V |
| $\mathrm{Ti^{2+}/Ti}$ | −1.63 V |
| $\mathrm{Al^{3+}/Al}$ | −1.66 V |
| $\mathrm{Mg^{2+}/Mg}$ | −2.37 V |

</div>
</div>

Top **noble**, bottom **less noble**. Thermodynamic values: they tell **whether** a metal can corrode, not **how fast**.

---

## Galvanic Cell

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

- two metals in electrolytes, electrically connected
- the less noble metal (Zn) becomes the **anode** and dissolves
- copper is deposited on the more noble metal (Cu) (reduction)
- electrons flow through the wire to the cathode, ions through the salt bridge

<div class="eq">

$U = E^0_\text{cathode} - E^0_\text{anode}$

</div>

Battery and corrosion are **the same process**. In corrosion the component itself is the short circuit.

</div>
<div>

![w:520](../../assets/Figures/korrosion/daniell_en.png)

</div>
</div>

---

## Electroplating: the Reverse Process

<div class="columns wide-left">
<div>

- an **external voltage source** drives the reaction in the opposite direction
- component = **cathode**: metal ions from the bath are reduced and deposited

$$\mathrm{Me^{n+} + n\,e^- \rightarrow Me}$$

- at the anode, metal is oxidised and replenishes the ions in the bath
- applications: electro-galvanising (zinc), nickel, chromium, copper plating

</div>
<div>

![w:520](https://kluthe.com/magazin/wp-content/uploads/2023/02/Galvanisierung-850x448.jpg)

</div>
</div>

<div class="quelle">Image: Kluthe Magazin</div>

---

## Cathodic Reactions

<div class="columns">
<div>

**Hydrogen type** (acid corrosion)
- in **acidic** electrolytes (pH < approx. 4), also without oxygen

$$\mathrm{2\,H^+ + 2\,e^- \rightarrow H_2}$$

- gas bubbles on the metal
- examples: pickling, acidic waste water, battery acid
- atomic hydrogen can enter high-strength steels → **hydrogen embrittlement**

</div>
<div>

**Oxygen type**
- in **neutral** and basic electrolytes with dissolved oxygen: the normal case in air, water and soil

$$\mathrm{O_2 + 2\,H_2O + 4\,e^- \rightarrow 4\,OH^-}$$

- rate depends on the **oxygen supply**
- hardly any corrosion without oxygen: closed, deaerated heating circuits hardly rust

</div>
</div>

---

## Rusting of Iron Step by Step

<style scoped>section{font-size:25px;}</style>

1. anode: $\mathrm{Fe \rightarrow Fe^{2+} + 2\,e^-}$
2. cathode: $\mathrm{O_2 + 2\,H_2O + 4\,e^- \rightarrow 4\,OH^-}$
3. the ions meet in the electrolyte: $\mathrm{Fe^{2+} + 2\,OH^- \rightarrow Fe(OH)_2}$ (greenish white)
4. further oxidation in air: $\mathrm{4\,Fe(OH)_2 + O_2 \rightarrow 4\,FeOOH + 2\,H_2O}$ (rust, reddish brown)

<div class="eq">

Overall: $\mathrm{4\,Fe + 3\,O_2 + 2\,H_2O \rightarrow 4\,FeOOH}$

</div>

- rust is **porous** and adheres poorly → it does not protect, corrosion continues underneath
- rust has a larger volume than steel → spalling, cracks in reinforced concrete
- different for Al, Cr, Ti, Zn, Cu: dense, adherent layers → **passivation** or patina

---

## Differential Aeration Cell: the Water Drop

<div class="columns">
<div>

- a drop on bare steel, only one metal!
- a lot of oxygen reaches the edge → the **cathodic reaction** takes place there
- little oxygen in the centre → the steel becomes the **anode** there
- rust forms a ring between both zones

<div class="merke">

The area with **less** oxygen is attacked: the cause of crevice and pitting corrosion.

</div>

</div>
<div>

![w:560](../../assets/Figures/korrosion/tropfen_en.png)

</div>
</div>

---

## Galvanic Series in Seawater

<style scoped>section{font-size:21px;} td,th{padding:3px 10px;}</style>

<div class="columns wide-left">
<div>

| Material | approx. potential vs. SCE |
|---|---|
| graphite | +0.25 V |
| titanium | 0.0 V |
| stainless steel (passive) | −0.05 V |
| nickel | −0.15 V |
| copper, brass | −0.35 V |
| stainless steel (active) | −0.50 V |
| carbon steel | −0.65 V |
| aluminium alloys | −0.80 V |
| zinc | −1.00 V |
| magnesium | −1.60 V |

</div>
<div>

- measured on the **real material in the real medium**, not under standard conditions
- **surface layers** change the order: titanium and aluminium are very base in the standard series, but protected by their oxide layer in practice
- stainless steel appears twice: passive noble, active (layer destroyed) base
- for material combinations in design, **this** series applies

</div>
</div>

<div class="quelle">Values rounded after ASTM G82 / LaQue</div>

---

## Passivity

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

- passivating metals form a **dense oxide layer** of a few nanometres in air
  - $\mathrm{Cr_2O_3}$ on stainless steel (from approx. 10.5 % Cr)
  - $\mathrm{Al_2O_3}$ on aluminium, $\mathrm{TiO_2}$ on titanium
- the layer **heals** itself if oxygen is present
- current density (= corrosion rate) drops by orders of magnitude
- **chlorides** break through the layer locally → pitting

</div>
<div>

![w:560](../../assets/Figures/korrosion/passivierung_en.png)

<div style="font-size:16px;">current density-potential curve (schematic)</div>

</div>
</div>

---

## Pourbaix Diagram: When Does Iron Corrode?

<div class="columns">
<div>

- shows which state is stable at a given **potential** and **pH**
- **corrosion**: iron goes into solution as an ion
- **passivity**: a solid oxide covers the surface
- **immunity**: the metal is stable, no corrosion possible
- ways out of corrosion: **lower** the potential (cathodic protection) or **raise** the pH (steel in alkaline concrete, pH ≈ 13, is passive)

</div>
<div>

![w:450](../../assets/Figures/korrosion/pourbaix_en.png)

</div>
</div>

---

## Area Rule

<div class="columns wide-left">
<div>

- anodic and cathodic current are equal: $I_A = I_C$
- distributed over different areas:

<div class="eq">

$i_A \cdot A_A = i_C \cdot A_C \quad\Rightarrow\quad i_A = i_C \dfrac{A_C}{A_A}$

</div>

- **small anode, large cathode**: the anode is removed very quickly
- **large anode, small cathode**: attack is spread out, usually uncritical

</div>
<div>

<div class="merke">

Steel rivets in copper sheet: the rivets dissolve quickly.
Copper rivets in steel sheet: the sheet corrodes somewhat more, but uniformly.

</div>

- therefore never coat the **less noble** part and leave the noble one bare: every pore in the coating becomes a tiny anode

</div>
</div>

---

## Faraday's Law: How Much Metal Is Lost?

<div class="columns">
<div>

The charge that has flowed determines the converted mass:

<div class="eq">

$m = \dfrac{M \cdot I \cdot t}{z \cdot F}$

</div>

- $M$: molar mass, $z$: valence of the ions
- $F = 96\,485$ C/mol (Faraday constant)
- as a corrosion rate: $\dot{s} = \dfrac{M \cdot i}{z \cdot F \cdot \rho}$

</div>
<div>

**Rules of thumb** for $i = 1\ \mu\text{A/cm}^2$:

| Metal | loss |
|---|---|
| iron | 11.6 µm/year |
| zinc | 15.0 µm/year |
| aluminium | 10.9 µm/year |

Small currents, big effect: 10 µA/cm² on steel is more than 0.1 mm per year.

</div>
</div>

---

## Exercise 1 - Which Metal Corrodes?

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

a) A steel bolt holds a copper sheet, both are wetted with salt water. Which metal is the anode? Which voltage results from the standard series?
b) A galvanised steel sheet has a scratch down to the steel. What corrodes?
c) Why is case a) particularly critical?

</div>

<div class="loesung">

a) Steel (Fe, −0.44 V) is less noble than Cu (+0.34 V) → steel is the **anode**. $U = 0.34 - (-0.44) = 0.78$ V
b) Zinc (−0.76 V) is less noble than Fe → **zinc** dissolves, the steel in the scratch stays protected (cathodic protection effect)
c) Area rule: small bolt (anode), large sheet (cathode) → high current density at the bolt, fast loss

</div>

---

## Exercise 2 - Faraday's Law

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

a) A zinc sacrificial anode delivers an average current of $I = 0.1$ A. How much zinc does it consume per year? ($M_\text{Zn} = 65.4$ g/mol, $z = 2$)
b) A steel vessel uniformly loses 0.1 mm of wall thickness per year. Which corrosion current density does this correspond to? ($M_\text{Fe} = 55.85$ g/mol, $z = 2$, $\rho = 7.87$ g/cm³)

</div>

<div class="loesung">

a) $t = 1\ \text{a} = 3.15 \cdot 10^7$ s: $\quad m = \dfrac{65.4 \cdot 0.1 \cdot 3.15 \cdot 10^7}{2 \cdot 96\,485} \approx 1070\ \text{g} \approx 1.1\ \text{kg}$

b) $i = \dfrac{\dot{s}\, z\, F\, \rho}{M} = \dfrac{(0.01\ \text{cm}/3.15 \cdot 10^7\ \text{s}) \cdot 2 \cdot 96\,485 \cdot 7.87}{55.85} \approx 8.6\ \mu\text{A/cm}^2$

With the rule of thumb (1 µA/cm² ≙ 11.6 µm/a): 100 µm/a ÷ 11.6 ≈ 8.6 µA/cm²

</div>

---

# Forms of Corrosion

---

## Overview of Corrosion Forms

<style scoped>section{font-size:24px;}</style>

ISO 8044 describes more than 30 forms of corrosion. The most important ones:

| without mechanical load | with mechanical load |
|---|---|
| uniform corrosion | stress corrosion cracking |
| pitting corrosion | corrosion fatigue |
| crevice corrosion | erosion and cavitation corrosion |
| galvanic corrosion | fretting corrosion |
| intergranular corrosion | hydrogen embrittlement |
| selective corrosion (dezincification) | |
| filiform corrosion, microbial corrosion | |

<div class="merke">

The **localised** forms are the most dangerous: little mass loss, hard to see, sudden failure.

</div>

---

## Uniform Corrosion

<div class="columns wide-left">
<div>

- anodes and cathodes constantly change position → the loss is nearly **uniform** over the surface
- typical for carbon steel in air, water, soil
- easy to see, easy to **calculate**: corrosion rate in µm/year
- design with a **corrosion allowance** (e.g. +1 to 3 mm wall thickness)
- largest total amount, but rarely the cause of sudden failures

</div>
<div>

![w:520](https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg)

</div>
</div>

<div class="quelle">Image: Wikimedia Commons</div>

---

## Pitting Corrosion

<style scoped>section{font-size:23px;}</style>

<div class="columns">
<div>

- local breakdown of the passive layer, mostly by **chlorides**
- in the pit: small anode, surroundings: large cathode → fast growth in depth
- the pit becomes acidic (hydrolysis of metal ions) → the pit "feeds itself"
- often a small opening with a large cavity underneath → hard to detect
- affected: stainless steels, aluminium in salt water

</div>
<div>

![h:220](https://upload.wikimedia.org/wikipedia/commons/8/84/Pitting_corrosion-scheme.png)
![h:220](https://upload.wikimedia.org/wikipedia/commons/b/b3/Corrosion.Pit.jpg)

</div>
</div>

<div class="quelle">Images: Cl Cu111 (CC BY-SA 3.0), Wikimedia Commons</div>

---

## Crevice Corrosion

<style scoped>section{font-size:23px;}</style>

<div class="columns">
<div>

- in narrow gaps (0.01–0.1 mm): overlaps, gaskets, bolt heads, partially penetrated welds
- oxygen is consumed in the crevice and not replenished → **differential aeration cell**
- inside the crevice becomes the anode, chlorides accumulate, pH drops
- typical for stainless steel in seawater
- remedy: **avoid crevices by design** or seal them, use fully penetrated welds

</div>
<div>

![h:220](https://upload.wikimedia.org/wikipedia/commons/5/55/Crevice-corrosion_scheme.png)
![h:220](https://upload.wikimedia.org/wikipedia/commons/9/9d/Crevice_corrosion_of_316_stainless_steel_in_desalination.jpg)

<div style="font-size:16px;">right: crevice corrosion on 316 stainless steel in a desalination plant</div>

</div>
</div>

<div class="quelle">Images: Cl Cu111, Webcorr (both CC BY-SA 3.0)</div>

---

## Galvanic Corrosion

<style scoped>section{font-size:23px;}</style>

<div class="columns">
<div>

- two **different metals**, electrically connected, common electrolyte
- the less noble metal (galvanic series!) is attacked more, the noble one is protected
- stronger with large potential difference, seawater, **small anode area**
- examples: steel bolt in aluminium, CFRP on aluminium (carbon is noble!)
- remedy: suitable materials, **electrical insulation**

</div>
<div>

![h:220](https://upload.wikimedia.org/wikipedia/commons/7/7e/Galvanic-corrosion_scheme.png)
![h:220](https://upload.wikimedia.org/wikipedia/commons/0/08/Galvanic_corrosion_of_aluminum_and_steel_in_seawater.jpg)

<div style="font-size:16px;">right: aluminium on steel in seawater</div>

</div>
</div>

<div class="quelle">Images: Cl Cu111, Webcorr (both CC BY-SA 3.0)</div>

---

## Intergranular Corrosion

<style scoped>section{font-size:23px;}</style>

<div class="columns">
<div>

- attack **along the grain boundaries**, the grain interior remains almost intact
- stainless steel: during welding (450–850 °C) chromium carbides form at grain boundaries, chromium is depleted next to them → no passive layer
- grain disintegration without visible loss
- Al alloys: **exfoliation corrosion** (bottom right)
- remedy: low carbon content ("L" grades such as 316L), steels stabilised with Ti or Nb

</div>
<div>

![h:220](https://upload.wikimedia.org/wikipedia/commons/2/28/Intergranular_corrosion.JPG)
![h:220](https://upload.wikimedia.org/wikipedia/commons/b/b4/Corrosi%C3%B3n_por_exfoliaci%C3%B3n_en_aluminio_-_01.jpg)

</div>
</div>

<div class="quelle">Images: Antkyr (CC BY-SA 3.0), Carlos Delgado (CC BY-SA 4.0)</div>

---

## Stress Corrosion Cracking (SCC)

<style scoped>section{font-size:23px;}</style>

<div class="columns">
<div>

- **three conditions at the same time**: susceptible material + specific medium + tensile stress (also residual stress!)
- cracks with little deformation, branched, often far below the yield strength
- examples: austenitic steel + chlorides above approx. 50 °C, brass + ammonia, high-strength prestressing steel
- remedy: stress-relief annealing, shot peening, different material

</div>
<div>

![h:220](https://upload.wikimedia.org/wikipedia/commons/6/62/Stress_corrosion_cracking_revealed_by_magnetic_particles.JPG)
![h:220](https://upload.wikimedia.org/wikipedia/commons/7/72/Stress-Corrosion-Cracking-caused-by-weld-stress-01.jpg)

<div style="font-size:16px;">top: revealed by magnetic particles, bottom: caused by weld residual stress</div>

</div>
</div>

<div class="quelle">Images: Davidmack (CC0), CEphoto, Uwe Aranas (CC BY-SA 3.0)</div>

---

## Corrosion Fatigue and Hydrogen Embrittlement

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

**Corrosion fatigue**
- cyclic load + corrosive medium
- occurs in **every** metal in **every** electrolyte
- in a corrosive medium there is **no fatigue limit** any more: the S-N curve keeps falling
- examples: pump shafts, offshore structures, ropes

</div>
<div>

**Hydrogen embrittlement**
- atomic hydrogen (pickling, electroplating, cathodic reaction, welding) diffuses into the steel
- mainly affects **high-strength steels** (above approx. 1000 MPa) and high-strength bolts
- delayed brittle fracture hours to days after assembly
- remedy: heat treatment after electroplating ("baking"), different coating

</div>
</div>

---

## Selective Corrosion: Dezincification of Brass

<div class="columns wide-left">
<div>

- one alloying element is **preferentially dissolved**
- brass (CuZn) in water: zinc dissolves, porous copper without strength remains
- shape is preserved → damage hard to detect
- related: graphitic corrosion of grey cast iron (graphite skeleton remains)
- remedy: dezincification-resistant brass (DZR), gunmetal

</div>
<div>

![w:520](https://upload.wikimedia.org/wikipedia/commons/e/e0/Pfropfenentzinkung.jpg)

<div style="font-size:16px;">plug-type dezincification in a cross-section</div>

</div>
</div>

<div class="quelle">Image: Eisenbeisser (CC BY-SA 3.0)</div>

---

## Erosion and Filiform Corrosion

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

**Erosion/cavitation corrosion**
- flowing medium (with particles) or collapsing vapour bubbles remove the protective layer
- fresh metal is attacked again and again
- pump impellers, pipe bends, ship propellers

![h:150](https://upload.wikimedia.org/wikipedia/commons/4/46/ErosionCorrosion.jpg)

</div>
<div>

**Filiform corrosion**
- thread-like undermining **beneath paint layers**, mostly on aluminium
- starts at edges and defects
- often caused by poor pretreatment

![h:150](https://upload.wikimedia.org/wikipedia/commons/0/0c/Filiform_corrosion_on_painted_aluminum.jpg)

</div>
</div>

<div class="quelle">Images: Dr. Báder Imre (CC BY-SA 3.0), Matador (CC BY-SA 4.0)</div>

---

## Other Forms of Corrosion

- **microbiologically influenced corrosion (MIC)**: bacteria (e.g. sulphate-reducing) produce aggressive substances or aeration cells; sewage, kerosene tanks, soil
- **fretting corrosion**: micro-movements between pressed surfaces destroy the oxide layer (fretting rust on shaft-hub connections), often the origin of fatigue cracks
- **high-temperature corrosion**: scaling, sulphidation, carburisation in turbines, boilers, exhaust systems
- **stray current corrosion**: direct currents from railway systems leave through pipelines and dissolve the metal at the exit point

---

# Corrosion Protection

---

## Corrosion Protection - Group Work

- work in small groups, 10–15 minutes of research
- identify 3 passive and 3 active protection methods
- which of the four conditions of the corrosion cell does each method interrupt?
- brief presentation of results (use the board if needed)

---

## Protection Concepts: Interrupt One Condition

<style scoped>section{font-size:23px;}</style>

| Concept | Measure | interrupts |
|---|---|---|
| **material selection** | more noble or passivating material, pair identical metals | anode / potential difference |
| **design** | avoid crevices, let water drain, insulate metals | electrolyte, connection |
| **influence the medium** | dry, deaerate, inhibitors, raise pH | electrolyte, cathodic reaction |
| **coating (passive protection)** | paint, plastic, enamel, metallic coating | electrolyte does not reach the metal |
| **electrochemical (active protection)** | cathodic or anodic protection | potential is shifted → immunity / passivity |

<div class="merke">

In practice concepts are **combined**: e.g. a pipeline with PE coating **and** cathodic protection.

</div>

---

## Material Selection

<div class="columns">
<div>

- **stainless steels**: passive from approx. 10.5 % Cr, Mo and N improve resistance to pitting and crevice corrosion
- pitting resistance equivalent number:

<div class="eq">

$\text{PREN} = \%\text{Cr} + 3.3 \cdot \%\text{Mo} + 16 \cdot \%\text{N}$

</div>

- others: aluminium, titanium, copper alloys, plastics, fibre composites
- compare costs over the **service life**, not just the purchase price

</div>
<div>

| Steel | PREN | Use |
|---|---|---|
| 1.4301 (304) | approx. 19 | indoor, food |
| 1.4404 (316L) | approx. 24 | chemical, coast |
| 1.4462 (duplex) | approx. 35 | chloride media |
| super duplex | > 40 | seawater |

</div>
</div>

---

## Design for Corrosion Protection

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

**Water and dirt**
- arrange profiles so that water **drains** (no open U-profiles facing up)
- drainage holes, no hollows or pockets
- seal or ventilate hollow sections

**Crevices**
- continuous instead of intermittent welds
- seal overlaps

</div>
<div>

**Galvanic corrosion**
- pair identical or neighbouring materials
- insulating layers, sleeves, washers
- fasteners **more noble** than the component (area rule)

**Accessibility**
- surfaces must be coatable, inspectable and repairable
- round edges (paint retracts from sharp edges)

</div>
</div>

<div class="quelle">cf. ISO 12944-3</div>

---

## Influencing the Medium

- **drying**: below approx. 60 % relative humidity there is no moisture film → hardly any atmospheric corrosion (air conditioning, desiccants in packaging)
- **deaeration**: remove oxygen → the cathodic reaction stops (heating and boiler feed water)
- **raise the pH**: in the alkaline range steel is passive (concrete, boiler water)
- **inhibitors**: additives in small amounts that slow down a partial reaction
  - anodic inhibitors promote passivation (e.g. phosphates)
  - cathodic inhibitors hinder oxygen reduction
  - applications: cooling circuits, antifreeze, drilling fluids, VCI films

---

## Atmospheric Corrosivity

<style scoped>section{font-size:23px;} td,th{padding:2px 10px;}</style>

The category determines the thickness and build-up of the corrosion protection and thus its durability.

| Category | Corrosivity | Example (outdoor) | zinc loss µm/year | steel loss µm (1st year) |
|---|---|---|---|---|
| C1 | very low | heated interiors | ≤ 0.1 | ≤ 1.3 |
| C2 | low | rural, low pollution | 0.1–0.7 | 1.3–25 |
| C3 | medium | urban, industrial, coast with little salt | 0.7–2.1 | 25–50 |
| C4 | high | industrial, coast with moderate salt | 2.1–4.2 | 50–80 |
| C5 | very high | industrial with high humidity, coast | 4.2–8.4 | 80–200 |
| CX | extreme | offshore, tropics | 8.4–25 | 200–700 |

<div class="quelle">after ISO 9223 and ISO 12944-2</div>

---

## Passive Protection: Coatings

<div class="columns">
<div>

**Organic coatings**
- paint system: primer (adhesive, often with zinc dust or inhibitor), intermediate and top coat
- powder coating (polyester, epoxy), 60–300 µm
- PE or PP coating for pipelines
- act as a **diffusion barrier** against water, oxygen and ions

</div>
<div>

**Inorganic layers**
- phosphating: thin conversion layer (1–5 µm) as a primer for paint
- anodising of aluminium: reinforced oxide layer 5–25 µm
- enamelling: glass-like layer, very resistant chemically and thermally

<div class="hinweis">

**Surface preparation** (blasting, degreasing) is decisive.

</div>

</div>
</div>

---

## Metallic Coatings: Less Noble or More Noble?

![w:1150](../../assets/Figures/korrosion/ueberzug_en.png)

- **zinc** (hot-dip galvanising 50–150 µm, electro-galvanising 5–25 µm): barrier **and** cathodic protection, also at scratches and cut edges
- **tin, nickel, chromium**: barrier only. When damaged, the steel becomes a small anode → fast local attack

---

## Active Protection: Cathodic Protection

![w:1150](../../assets/Figures/korrosion/kks_en.png)

- the component is made the **cathode**: electrons are supplied, the potential drops into the region of **immunity**
- protection criterion for steel in soil: $E \leq -0.85$ V vs. Cu/CuSO₄ electrode
- works only where there is an **electrolyte** (water, soil), not in air

---

## Sacrificial Anode vs. Impressed Current

<style scoped>section{font-size:24px;}</style>

| | sacrificial anode (galvanic) | impressed current |
|---|---|---|
| driving force | potential difference to the less noble metal | rectifier (external voltage) |
| anode material | Mg (fresh water, soil), Zn, Al (seawater) | graphite, mixed metal oxide titanium (MMO), Si cast iron |
| anode | is consumed, must be replaced | hardly consumed |
| range | small (m) | large (km) |
| control | none | potential adjustable and monitorable |
| application | boats, hot water tanks, offshore structures | pipelines, large ships, reinforced concrete, tanks |

<div class="hinweis">

**Anodic protection**: only for passivating metals. A potentiostat raises the potential into the passive range, e.g. steel tanks for sulphuric acid. If the current fails, severe corrosion starts immediately.

</div>

---

## Examples of Combined Protection

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

**Pipeline**
1. sand blasting, PE coating (main protection)
2. cathodic protection by impressed current: protects defects in the coating
3. rectifiers every 10–50 km, potential measurement at test points
4. pigging and ultrasonic testing from inside

</div>
<div>

**Ship hull**
1. coating system: epoxy primer, antifouling top coat
2. sacrificial anodes of zinc or aluminium on hull, rudder and shaft
3. on large ships an impressed current system (ICCP) with automatic potential control

</div>
</div>

<div class="merke">

A coating alone has defects, cathodic protection alone needs a lot of current. **Together** they are economical.

</div>

---

## Exercise 3 - Galvanising and Durability

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

A steel railing is hot-dip galvanised (zinc layer 85 µm).
a) How long does the protection last next to an industrial road (C4) and in the countryside (C2)?
b) Why does a hole drilled afterwards not rust at first?
c) The railing is to be fastened with stainless steel bolts (1.4301). Is that a problem?

</div>

<div class="loesung">

a) C4: 85 µm ÷ (2.1 … 4.2 µm/a) ≈ **20 … 40 years**; C2: 85 ÷ (0.1 … 0.7) ≈ more than 100 years
b) Zinc is less noble and protects the exposed steel cathodically (effective over a few mm)
c) Stainless steel is more noble than zinc: galvanic corrosion of the zinc. But the bolt is small and the zinc area large (area rule) → usually uncritical, better with insulating washers

</div>

---

## Exercise 4 - Choosing a Protection Concept

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

Which measures do you propose? Justify with the four conditions of the corrosion cell.

1. buried steel pipeline, 30 km long
2. aluminium bicycle frame with stainless steel bolts
3. steel cooling water circuit
4. stainless steel tank for seawater with a bolted lid

</div>

<div class="loesung">

1. PE coating + cathodic protection by impressed current (great length)
2. galvanic corrosion: insulating washers/sleeves or thread-locking compound, let water drain
3. influence the electrolyte: inhibitor, remove oxygen, raise pH
4. crevice corrosion at the lid: choose a higher-alloyed steel (PREN > 40), seal or avoid the crevice

</div>

---

## Summary

<style scoped>section{font-size:24px;}</style>

- corrosion is mostly **electrochemical**: anode (metal is oxidised) + cathode (oxygen or H⁺ is reduced) + electronic conduction + electrolyte
- the **electrochemical series** tells which metal becomes the anode; in practice the series in the real medium applies (surface layers!)
- **aeration cells** and the **area rule** explain why localised corrosion can be so fast
- **Faraday**: current ↔ mass loss; 1 µA/cm² ≙ approx. 12 µm/year for steel
- the **localised** forms are dangerous: pitting, crevice, galvanic, intergranular and stress corrosion cracking
- **protection** means interrupting one of the four conditions – material, design, medium, coating, cathodic protection, usually combined

---

## Review Questions

1. Which four conditions does a corrosion cell need? Name a protection measure for each.
2. Why does a steel sheet under a water drop corrode in the centre and not at the edge?
3. Why are steel rivets in a copper sheet more dangerous than copper rivets in a steel sheet?
4. Aluminium is very base in the standard series. Why does it hardly corrode in air?
5. Why does a zinc coating protect even at a scratch, but a nickel coating does not?
6. Which three conditions must be fulfilled simultaneously for stress corrosion cracking?

---

## Thank You for Your Attention

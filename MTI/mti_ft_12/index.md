---
marp: true

theme: h2
header: 'Korrosion & Beschichtung'
footer: ''

title: MTI - Korrosion & Beschichtung
author: Christian Willberg
---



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


<style scoped>h1,h2,p,ul,ol{max-width:740px;}</style>

## Vorlesung MTI - Korrosion & Beschichtung
Prof. Dr.-Ing.  Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)
<div style="position: absolute; top: 200px; left: 850px;"> 
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/MTI/mti_ft_12/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>


Kontakt: christian.willberg@h2.de
Teile des Skripts sind von \
Prof. Dr.-Ing. Jürgen Häberle übernommen



---

<!--paginate: true-->

# Inhalte

![bg right](https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg)
- Warum Korrosion wichtig ist
- Elektrochemische Grundlagen
- Korrosionsarten mit Beispielen
- Korrosionsschutz
- Übungen
- Beschichten

---

# Korrosion

---

## Lernziele

Nach dieser Vorlesung können Sie ...

- Korrosion als **elektrochemischen Vorgang** erklären: Anode, Kathode, Elektrolyt, Elektronenleitung
- mit der **Spannungsreihe** vorhersagen, welches Metall angegriffen wird
- die wichtigsten **Korrosionsarten** erkennen und ihre Ursachen nennen
- Abtrag und Anodenverbrauch mit dem **Faraday-Gesetz** berechnen
- ein passendes **Schutzkonzept** auswählen und begründen

---

## Warum Korrosion wichtig ist

<div class="columns">
<div>

- weltweite Kosten ca. **3–4 % des Bruttoinlandsprodukts** (NACE-Studie 2016: 2,5 Billionen US-$)
- ein großer Teil wäre mit bekannten Mitteln vermeidbar
- Sicherheit: Brücken, Rohrleitungen, Druckbehälter, Flugzeuge
- Ressourcen: korrodierter Stahl muss neu erzeugt werden

</div>
<div>

<div class="hinweis">

**Silver Bridge (USA, 1967):** Ein Riss in einem Kettenglied (Augenstab) wuchs durch **Spannungsrisskorrosion** und Korrosionsermüdung. Die Brücke stürzte ein, 46 Menschen starben. Der Riss lag an einer Stelle, die nicht prüfbar war.

</div>

</div>
</div>

<div class="quelle">Quelle: NACE International, IMPACT-Studie (2016)</div>

---

## Definition

<div class="kasten">

**Korrosion** (DIN EN ISO 8044): physikochemische Wechselwirkung zwischen einem Metall und seiner Umgebung, die zu einer Veränderung der Eigenschaften des Metalls führt.
**Korrosionsschaden:** die Funktion des Bauteils oder Systems wird beeinträchtigt.

</div>

- Nicht jede Korrosion ist ein Schaden: Patina auf Kupfer und die Oxidschicht auf Aluminium **schützen**
- **Warum korrodieren Metalle?** Bei der Verhüttung wird dem Erz Energie zugeführt. Das Metall will zurück in den Zustand niedriger Energie: Oxid, Hydroxid, Salz. Rost (FeOOH) ähnelt dem Eisenerz.

---

## Chemische und elektrochemische Korrosion

<div class="columns">
<div>

**Chemische Korrosion**
- direkte Reaktion mit einem Gas, ohne Elektrolyt
- vor allem bei **hohen Temperaturen**: Verzundern beim Schmieden und Warmwalzen

$$\mathrm{2\,Fe + O_2 \rightarrow 2\,FeO}$$

- Zunderschicht wächst mit der Zeit langsamer (Diffusion durch die Schicht)

</div>
<div>

**Elektrochemische Korrosion**
- in Gegenwart eines **Elektrolyten** (Wasser, Feuchtefilm, Boden)
- Oxidation und Reduktion laufen **räumlich getrennt** ab, verbunden durch einen Stromkreis
- **über 90 %** aller Korrosionsschäden
- schon ein Feuchtefilm von wenigen Nanometern reicht (Luftfeuchte über ca. 60 %)

</div>
</div>

---

# Elektrochemische Grundlagen

---

## Redoxreaktion: Oxidation und Reduktion

<div class="columns">
<div>

**Oxidation** = Abgabe von Elektronen, findet an der **Anode** statt

$$\mathrm{Fe \rightarrow Fe^{2+} + 2\,e^-}$$

**Reduktion** = Aufnahme von Elektronen, findet an der **Kathode** statt

$$\mathrm{O_2 + 2\,H_2O + 4\,e^- \rightarrow 4\,OH^-}$$

</div>
<div>

- beide Teilreaktionen laufen **immer gleichzeitig** ab: Elektronen werden nicht gespeichert
- Ladungsbilanz: abgegebene Elektronen = aufgenommene Elektronen
- Merkhilfe: **A**node – **O**xidation (beide Vokale), **K**athode – **R**eduktion (beide Konsonanten)

<div class="merke">

Das Metall löst sich nur an der **Anode** auf. An der Kathode wird ein anderer Stoff reduziert (meist Sauerstoff).

</div>

</div>
</div>

---

## Das Korrosionselement: vier Bedingungen

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

Elektrochemische Korrosion braucht **alle vier**:

1. **Anode**: unedlerer Bereich, Metall wird oxidiert
2. **Kathode**: edlerer Bereich, Reduktion
3. **elektronenleitende Verbindung** (Metall)
4. **Elektrolyt**: ionenleitend, schließt den Stromkreis

<div class="merke">

Fehlt **eine** Bedingung, gibt es keine Korrosion. Jeder Schutz unterbricht eine davon.

</div>

</div>
<div>

![w:560](../../assets/Figures/korrosion/korrosionselement_de.png)

</div>
</div>

---

## Elektrolyt

- Medium, in dem sich **Ionen** bewegen können (Ionenleitung, nicht Elektronenleitung)
- Beispiele: Regen- und Leitungswasser, Meerwasser, Kondensat, feuchter Boden, Beton-Porenwasser, Salzschmelzen
- **Leitfähigkeit** steigt mit dem Salzgehalt: Meerwasser (ca. 5 S/m) ist etwa 100-mal leitfähiger als Leitungswasser
  - höhere Leitfähigkeit → größere Abstände zwischen Anode und Kathode wirksam → stärkere Kontaktkorrosion
- **pH-Wert** bestimmt, welche Kathodenreaktion abläuft:
  - pH < 7 sauer, pH = 7 neutral, pH > 7 basisch (alkalisch)
- **Chlorid-Ionen** (Streusalz, Meerwasser) zerstören Schutzschichten örtlich → Lochfraß

---

## Elektrodenpotential

<div class="columns">
<div>

- taucht ein Metall in einen Elektrolyten, gehen Metallionen in Lösung, Elektronen bleiben zurück
- es bildet sich eine elektrische **Doppelschicht** mit einer Spannung: dem Elektrodenpotential
- einzeln nicht messbar → gemessen gegen eine **Bezugselektrode**
- **Normal-Wasserstoffelektrode (NHE)**: per Definition 0 V
- Standardbedingungen: 25 °C, Ionenaktivität 1 mol/l

</div>
<div>

**Unedel** (stark negativ): gibt leicht Elektronen ab, löst sich gerne auf → wird zur **Anode**

**Edel** (positiv): gibt Elektronen schwer ab → wird zur **Kathode**

<div class="hinweis">

In der Praxis misst man gegen gesättigte Kalomel- (SCE), Silber/Silberchlorid- oder Kupfer/Kupfersulfat-Elektroden. Die Werte sind dann gegenüber der NHE verschoben.

</div>

</div>
</div>

---

## Elektrochemische Spannungsreihe

<style scoped>section{font-size:22px;}</style>

<div class="columns">
<div>

| Elektrode | $E^0$ gegen NHE |
|---|---|
| $\mathrm{Au^{3+}/Au}$ | +1,50 V |
| $\mathrm{Pt^{2+}/Pt}$ | +1,18 V |
| $\mathrm{Ag^{+}/Ag}$ | +0,80 V |
| $\mathrm{Cu^{2+}/Cu}$ | +0,34 V |
| $\mathrm{2H^{+}/H_2}$ | **0,00 V** |
| $\mathrm{Pb^{2+}/Pb}$ | −0,13 V |
| $\mathrm{Sn^{2+}/Sn}$ | −0,14 V |

</div>
<div>

| Elektrode | $E^0$ gegen NHE |
|---|---|
| $\mathrm{Ni^{2+}/Ni}$ | −0,25 V |
| $\mathrm{Fe^{2+}/Fe}$ | −0,44 V |
| $\mathrm{Cr^{3+}/Cr}$ | −0,74 V |
| $\mathrm{Zn^{2+}/Zn}$ | −0,76 V |
| $\mathrm{Ti^{2+}/Ti}$ | −1,63 V |
| $\mathrm{Al^{3+}/Al}$ | −1,66 V |
| $\mathrm{Mg^{2+}/Mg}$ | −2,37 V |

</div>
</div>

Oben **edel**, unten **unedel**. Thermodynamische Werte: sie sagen, **ob** ein Metall korrodieren kann, nicht **wie schnell**.

---

## Galvanisches Element

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

- zwei Metalle in Elektrolyten, leitend verbunden
- das unedlere Metall (Zn) wird zur **Anode** und löst sich auf
- am edleren (Cu) scheidet sich Kupfer ab (Reduktion)
- Elektronen fließen im Draht zur Kathode, Ionen durch die Salzbrücke

<div class="eq">

$U = E^0_\text{Kathode} - E^0_\text{Anode}$

</div>

Batterie und Korrosion sind **derselbe Vorgang**. Bei der Korrosion ist das Bauteil selbst der Kurzschluss.

</div>
<div>

![w:520](../../assets/Figures/korrosion/daniell_de.png)

</div>
</div>

---

## Galvanisieren: die Umkehrung

<div class="columns wide-left">
<div>

- eine **äußere Spannungsquelle** treibt die Reaktion in umgekehrter Richtung
- Bauteil = **Kathode**: Metallionen aus dem Bad werden reduziert und scheiden sich ab

$$\mathrm{Me^{n+} + n\,e^- \rightarrow Me}$$

- an der Anode wird Metall oxidiert und ergänzt die Ionen im Bad
- Anwendung: galvanisch verzinken, vernickeln, verchromen, verkupfern

</div>
<div>

![w:520](https://kluthe.com/magazin/wp-content/uploads/2023/02/Galvanisierung-850x448.jpg)

</div>
</div>

<div class="quelle">Bild: Kluthe Magazin</div>

---

## Kathodenreaktionen

<div class="columns">
<div>

**Wasserstofftyp** (Säurekorrosion)
- in **sauren** Elektrolyten (pH < ca. 4), auch ohne Sauerstoff

$$\mathrm{2\,H^+ + 2\,e^- \rightarrow H_2}$$

- Gasblasen am Metall
- Beispiele: Beizen, saure Abwässer, Batteriesäure
- atomarer Wasserstoff kann in hochfeste Stähle eindringen → **Wasserstoffversprödung**

</div>
<div>

**Sauerstofftyp**
- in **neutralen** und basischen Elektrolyten mit gelöstem Sauerstoff: der Normalfall an Luft, in Wasser und Boden

$$\mathrm{O_2 + 2\,H_2O + 4\,e^- \rightarrow 4\,OH^-}$$

- Geschwindigkeit hängt vom **Sauerstoffnachschub** ab
- ohne Sauerstoff kaum Korrosion: geschlossene, entlüftete Heizungskreisläufe rosten kaum

</div>
</div>

---

## Rosten von Eisen Schritt für Schritt

<style scoped>section{font-size:25px;}</style>

1. Anode: $\mathrm{Fe \rightarrow Fe^{2+} + 2\,e^-}$
2. Kathode: $\mathrm{O_2 + 2\,H_2O + 4\,e^- \rightarrow 4\,OH^-}$
3. im Elektrolyten treffen sich die Ionen: $\mathrm{Fe^{2+} + 2\,OH^- \rightarrow Fe(OH)_2}$ (grünlich-weiß)
4. weitere Oxidation an Luft: $\mathrm{4\,Fe(OH)_2 + O_2 \rightarrow 4\,FeOOH + 2\,H_2O}$ (Rost, rotbraun)

<div class="eq">

Gesamt: $\mathrm{4\,Fe + 3\,O_2 + 2\,H_2O \rightarrow 4\,FeOOH}$

</div>

- Rost ist **porös** und haftet schlecht → schützt nicht, die Korrosion geht darunter weiter
- Rost hat ein größeres Volumen als der Stahl → Abplatzungen, im Stahlbeton Risse im Beton
- anders bei Al, Cr, Ti, Zn, Cu: dichte, haftende Schichten → **Passivierung** bzw. Patina

---

## Belüftungselement: der Wassertropfen

<div class="columns">
<div>

- ein Tropfen auf blankem Stahl, nur ein Metall!
- am Rand kommt viel Sauerstoff hin → dort läuft die **Kathodenreaktion**
- in der Mitte ist wenig Sauerstoff → dort wird der Stahl zur **Anode**
- der Rost bildet einen Ring zwischen beiden Zonen

<div class="merke">

Die Stelle mit **weniger** Sauerstoff wird angegriffen: Ursache von Spalt- und Lochkorrosion.

</div>

</div>
<div>

![w:560](../../assets/Figures/korrosion/tropfen_de.png)

</div>
</div>

---

## Praktische Spannungsreihe in Meerwasser

<style scoped>section{font-size:21px;} td,th{padding:3px 10px;}</style>

<div class="columns wide-left">
<div>

| Werkstoff | ca. Potential gegen SCE |
|---|---|
| Graphit | +0,25 V |
| Titan | 0,0 V |
| nichtrostender Stahl (passiv) | −0,05 V |
| Nickel | −0,15 V |
| Kupfer, Messing | −0,35 V |
| nichtrostender Stahl (aktiv) | −0,50 V |
| unlegierter Stahl | −0,65 V |
| Aluminiumlegierungen | −0,80 V |
| Zink | −1,00 V |
| Magnesium | −1,60 V |

</div>
<div>

- gemessen am **realen Werkstoff im realen Medium**, nicht unter Standardbedingungen
- **Deckschichten** verschieben die Reihenfolge: Titan und Aluminium sind nach der Normalreihe sehr unedel, in der Praxis aber durch ihre Oxidschicht geschützt
- nichtrostender Stahl erscheint zweimal: passiv edel, aktiv (Schicht zerstört) unedel
- für die Werkstoffpaarung in der Konstruktion gilt **diese** Reihe

</div>
</div>

<div class="quelle">Werte gerundet nach ASTM G82 / LaQue</div>

---

## Passivität

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

- passivierbare Metalle bilden an Luft eine **dichte Oxidschicht** von wenigen Nanometern
  - $\mathrm{Cr_2O_3}$ auf nichtrostendem Stahl (ab ca. 10,5 % Cr)
  - $\mathrm{Al_2O_3}$ auf Aluminium, $\mathrm{TiO_2}$ auf Titan
- die Schicht **heilt** von selbst, wenn Sauerstoff da ist
- Stromdichte (= Abtragsrate) sinkt um Zehnerpotenzen
- **Chloride** durchbrechen die Schicht örtlich → Lochfraß

</div>
<div>

![w:560](../../assets/Figures/korrosion/passivierung_de.png)

<div style="font-size:16px;">Stromdichte-Potential-Kurve (schematisch)</div>

</div>
</div>

---

## Pourbaix-Diagramm: wann korrodiert Eisen?

<div class="columns">
<div>

- zeigt, welcher Zustand bei gegebenem **Potential** und **pH-Wert** stabil ist
- **Korrosion**: Eisen geht als Ion in Lösung
- **Passivität**: ein festes Oxid bedeckt die Oberfläche
- **Immunität**: das Metall ist stabil, keine Korrosion möglich
- Wege aus der Korrosion: Potential **absenken** (kathodischer Schutz) oder pH **erhöhen** (Stahl im alkalischen Beton, pH ≈ 13, ist passiv)

</div>
<div>

![w:450](../../assets/Figures/korrosion/pourbaix_de.png)

</div>
</div>

---

## Flächenregel

<div class="columns wide-left">
<div>

- Anoden- und Kathodenstrom sind gleich groß: $I_A = I_K$
- verteilt auf unterschiedliche Flächen:

<div class="eq">

$i_A \cdot A_A = i_K \cdot A_K \quad\Rightarrow\quad i_A = i_K \dfrac{A_K}{A_A}$

</div>

- **kleine Anode, große Kathode**: die Anode wird sehr schnell abgetragen
- **große Anode, kleine Kathode**: Angriff verteilt sich, meist unkritisch

</div>
<div>

<div class="merke">

Stahlniete in Kupferblech: Niete lösen sich rasch auf.
Kupferniete in Stahlblech: das Blech korrodiert etwas stärker, aber flächig.

</div>

- darum nie das **unedlere** Teil beschichten und das edlere blank lassen: jede Pore in der Beschichtung wird zur winzigen Anode

</div>
</div>

---

## Faraday-Gesetz: wie viel Metall geht verloren?

<div class="columns">
<div>

Die geflossene Ladung bestimmt die umgesetzte Masse:

<div class="eq">

$m = \dfrac{M \cdot I \cdot t}{z \cdot F}$

</div>

- $M$: molare Masse, $z$: Wertigkeit der Ionen
- $F = 96\,485$ C/mol (Faraday-Konstante)
- als Abtragsrate: $\dot{s} = \dfrac{M \cdot i}{z \cdot F \cdot \rho}$

</div>
<div>

**Faustwerte** für $i = 1\ \mu\text{A/cm}^2$:

| Metall | Abtrag |
|---|---|
| Eisen | 11,6 µm/Jahr |
| Zink | 15,0 µm/Jahr |
| Aluminium | 10,9 µm/Jahr |

Kleine Ströme, große Wirkung: 10 µA/cm² auf Stahl sind über 0,1 mm pro Jahr.

</div>
</div>

---

## Übung 1 - Wer korrodiert?

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

a) Ein Stahlbolzen hält ein Kupferblech, beides wird mit Salzwasser benetzt. Welches Metall ist die Anode? Welche Spannung stellt sich nach der Normalspannungsreihe ein?
b) Ein verzinktes Stahlblech hat einen Kratzer bis auf den Stahl. Was korrodiert?
c) Warum ist Fall a) besonders kritisch?

</div>

<div class="loesung">

a) Stahl (Fe, −0,44 V) ist unedler als Cu (+0,34 V) → Stahl ist die **Anode**. $U = 0{,}34 - (-0{,}44) = 0{,}78$ V
b) Zink (−0,76 V) ist unedler als Fe → **Zink** löst sich, der Stahl im Kratzer bleibt geschützt (kathodische Schutzwirkung)
c) Flächenregel: kleiner Bolzen (Anode), großes Blech (Kathode) → hohe Stromdichte am Bolzen, schneller Abtrag

</div>

---

## Übung 2 - Faraday-Gesetz

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

a) Eine Zink-Opferanode gibt im Mittel $I = 0{,}1$ A ab. Wie viel Zink verbraucht sie pro Jahr? ($M_\text{Zn} = 65{,}4$ g/mol, $z = 2$)
b) Ein Stahlbehälter verliert gleichmäßig 0,1 mm Wanddicke pro Jahr. Welcher Korrosionsstromdichte entspricht das? ($M_\text{Fe} = 55{,}85$ g/mol, $z = 2$, $\rho = 7{,}87$ g/cm³)

</div>

<div class="loesung">

a) $t = 1\ \text{a} = 3{,}15 \cdot 10^7$ s: $\quad m = \dfrac{65{,}4 \cdot 0{,}1 \cdot 3{,}15 \cdot 10^7}{2 \cdot 96\,485} \approx 1070\ \text{g} \approx 1{,}1\ \text{kg}$

b) $i = \dfrac{\dot{s}\, z\, F\, \rho}{M} = \dfrac{(0{,}01\ \text{cm}/3{,}15 \cdot 10^7\ \text{s}) \cdot 2 \cdot 96\,485 \cdot 7{,}87}{55{,}85} \approx 8{,}6\ \mu\text{A/cm}^2$

Mit dem Faustwert (1 µA/cm² ≙ 11,6 µm/a): 100 µm/a ÷ 11,6 ≈ 8,6 µA/cm²

</div>

---

# Korrosionsarten

---

## Übersicht der Korrosionsarten

<style scoped>section{font-size:24px;}</style>

DIN EN ISO 8044 beschreibt über 30 Korrosionsarten. Die wichtigsten:

| ohne mechanische Last | mit mechanischer Last |
|---|---|
| gleichmäßige Flächenkorrosion | Spannungsrisskorrosion |
| Lochkorrosion | Schwingungsrisskorrosion |
| Spaltkorrosion | Erosions- und Kavitationskorrosion |
| Kontaktkorrosion (galvanisch) | Reibkorrosion |
| interkristalline Korrosion | Wasserstoffversprödung |
| selektive Korrosion (Entzinkung) | |
| Filiformkorrosion, mikrobielle Korrosion | |

<div class="merke">

Gefährlich sind vor allem die **örtlichen** Arten: wenig Masseverlust, schwer zu sehen, plötzliches Versagen.

</div>

---

## Gleichmäßige Flächenkorrosion

<div class="columns wide-left">
<div>

- Anoden und Kathoden wechseln ständig ihren Ort → der Abtrag ist über die Fläche nahezu **gleichmäßig**
- typisch für unlegierten Stahl an Luft, in Wasser, im Boden
- gut sichtbar, gut **berechenbar**: Abtragsrate in µm/Jahr
- Auslegung mit **Korrosionszuschlag** (z. B. +1 bis 3 mm Wanddicke)
- größte Gesamtmenge, aber selten die Ursache plötzlicher Schäden

</div>
<div>

![w:520](https://upload.wikimedia.org/wikipedia/commons/thumb/9/92/Rost.jpg/1920px-Rost.jpg)

</div>
</div>

<div class="quelle">Bild: Wikimedia Commons</div>

---

## Lochkorrosion (Lochfraß)

<style scoped>section{font-size:23px;}</style>

<div class="columns">
<div>

- örtlicher Durchbruch der Passivschicht, meist durch **Chloride**
- im Loch: kleine Anode, Umgebung: große Kathode → schnelles Tiefenwachstum
- im Loch wird es sauer (Hydrolyse der Metallionen) → das Loch "füttert sich selbst"
- oft kleine Öffnung, große Höhlung darunter → schwer zu erkennen
- betroffen: nichtrostende Stähle, Aluminium in Salzwasser

</div>
<div>

![h:220](https://upload.wikimedia.org/wikipedia/commons/8/84/Pitting_corrosion-scheme.png)
![h:220](https://upload.wikimedia.org/wikipedia/commons/b/b3/Corrosion.Pit.jpg)

</div>
</div>

<div class="quelle">Bilder: Cl Cu111 (CC BY-SA 3.0), Wikimedia Commons</div>

---

## Spaltkorrosion

<style scoped>section{font-size:23px;}</style>

<div class="columns">
<div>

- in engen Spalten (0,01–0,1 mm): Überlappungen, Dichtungen, Schraubenköpfe, nicht durchgeschweißte Nähte
- im Spalt wird Sauerstoff verbraucht und nicht nachgeliefert → **Belüftungselement**
- Spaltinneres wird Anode, Chloride reichern sich an, pH sinkt
- typisch bei nichtrostendem Stahl in Meerwasser
- Abhilfe: Spalte **konstruktiv vermeiden** oder abdichten, Nähte durchschweißen

</div>
<div>

![h:220](https://upload.wikimedia.org/wikipedia/commons/5/55/Crevice-corrosion_scheme.png)
![h:220](https://upload.wikimedia.org/wikipedia/commons/9/9d/Crevice_corrosion_of_316_stainless_steel_in_desalination.jpg)

<div style="font-size:16px;">rechts: Spaltkorrosion an 1.4401 (316) in einer Meerwasserentsalzung</div>

</div>
</div>

<div class="quelle">Bilder: Cl Cu111, Webcorr (beide CC BY-SA 3.0)</div>

---

## Kontaktkorrosion (galvanische Korrosion)

<style scoped>section{font-size:23px;}</style>

<div class="columns">
<div>

- zwei **verschiedene Metalle**, leitend verbunden, gemeinsamer Elektrolyt
- das unedlere Metall (praktische Spannungsreihe!) wird verstärkt abgetragen, das edlere geschützt
- stärker bei großer Potentialdifferenz, Meerwasser, **kleiner Anodenfläche**
- Beispiele: Stahlschraube in Aluminium, CFK an Aluminium (Kohlenstoff ist edel!)
- Abhilfe: passende Werkstoffe, **elektrisch isolieren**

</div>
<div>

![h:220](https://upload.wikimedia.org/wikipedia/commons/7/7e/Galvanic-corrosion_scheme.png)
![h:220](https://upload.wikimedia.org/wikipedia/commons/0/08/Galvanic_corrosion_of_aluminum_and_steel_in_seawater.jpg)

<div style="font-size:16px;">rechts: Aluminium an Stahl in Meerwasser</div>

</div>
</div>

<div class="quelle">Bilder: Cl Cu111, Webcorr (beide CC BY-SA 3.0)</div>

---

## Interkristalline Korrosion

<style scoped>section{font-size:23px;}</style>

<div class="columns">
<div>

- Angriff **entlang der Korngrenzen**, das Korninnere bleibt fast unversehrt
- nichtrostender Stahl: beim Schweißen (450–850 °C) bilden sich Chromkarbide an den Korngrenzen, daneben fehlt Chrom → keine Passivschicht
- Kornzerfall ohne sichtbaren Abtrag
- Al-Legierungen: **Schichtkorrosion** (rechts unten)
- Abhilfe: niedriger C-Gehalt ("L"-Güten wie 1.4404), mit Ti oder Nb stabilisierte Stähle

</div>
<div>

![h:220](https://upload.wikimedia.org/wikipedia/commons/2/28/Intergranular_corrosion.JPG)
![h:220](https://upload.wikimedia.org/wikipedia/commons/b/b4/Corrosi%C3%B3n_por_exfoliaci%C3%B3n_en_aluminio_-_01.jpg)

</div>
</div>

<div class="quelle">Bilder: Antkyr (CC BY-SA 3.0), Carlos Delgado (CC BY-SA 4.0)</div>

---

## Spannungsrisskorrosion (SpRK)

<style scoped>section{font-size:23px;}</style>

<div class="columns">
<div>

- **drei Bedingungen gleichzeitig**: empfindlicher Werkstoff + spezifisches Medium + Zugspannung (auch Eigenspannung!)
- verformungsarme Risse, verzweigt, oft weit unter der Streckgrenze
- Beispiele: austenitischer Stahl + Chloride über ca. 50 °C, Messing + Ammoniak, hochfester Spannstahl
- Abhilfe: Spannungsarmglühen, Kugelstrahlen, anderer Werkstoff

</div>
<div>

![h:220](https://upload.wikimedia.org/wikipedia/commons/6/62/Stress_corrosion_cracking_revealed_by_magnetic_particles.JPG)
![h:220](https://upload.wikimedia.org/wikipedia/commons/7/72/Stress-Corrosion-Cracking-caused-by-weld-stress-01.jpg)

<div style="font-size:16px;">oben: mit Magnetpulver sichtbar gemacht, unten: durch Schweißeigenspannungen</div>

</div>
</div>

<div class="quelle">Bilder: Davidmack (CC0), CEphoto, Uwe Aranas (CC BY-SA 3.0)</div>

---

## Schwingungsrisskorrosion und Wasserstoffversprödung

<div class="columns">
<div>

**Schwingungsrisskorrosion**
- schwingende Last + korrosives Medium
- tritt bei **jedem** Metall in **jedem** Elektrolyten auf
- in korrosivem Medium gibt es **keine Dauerfestigkeit** mehr: die Wöhlerlinie fällt weiter ab
- Beispiele: Pumpenwellen, Offshore-Strukturen, Seile

</div>
<div>

**Wasserstoffversprödung**
- atomarer Wasserstoff (Beizen, Galvanisieren, Kathodenreaktion, Schweißen) diffundiert in den Stahl
- betrifft vor allem **hochfeste Stähle** (über ca. 1000 MPa) und hochfeste Schrauben
- verzögerter Sprödbruch Stunden bis Tage nach der Montage
- Abhilfe: Wärmebehandlung nach dem Galvanisieren ("Tempern"), andere Beschichtung

</div>
</div>

---

## Selektive Korrosion: Entzinkung von Messing

<div class="columns wide-left">
<div>

- ein Legierungsbestandteil wird **bevorzugt herausgelöst**
- Messing (CuZn) in Wasser: Zink geht in Lösung, poröses Kupfer ohne Festigkeit bleibt
- Form bleibt → Schaden schwer erkennbar
- verwandt: Spongiose bei Grauguss (Graphitgerüst bleibt)
- Abhilfe: entzinkungsbeständiges Messing (DZR), Rotguss

</div>
<div>

![w:520](https://upload.wikimedia.org/wikipedia/commons/e/e0/Pfropfenentzinkung.jpg)

<div style="font-size:16px;">Pfropfenentzinkung im Schliff</div>

</div>
</div>

<div class="quelle">Bild: Eisenbeisser (CC BY-SA 3.0)</div>

---

## Erosions- und Filiformkorrosion

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

**Erosions-/Kavitationskorrosion**
- strömendes Medium (mit Partikeln) oder implodierende Dampfblasen tragen die Schutzschicht ab
- frisches Metall wird ständig neu angegriffen
- Pumpenlaufräder, Rohrbögen, Schiffspropeller

![h:150](https://upload.wikimedia.org/wikipedia/commons/4/46/ErosionCorrosion.jpg)

</div>
<div>

**Filiformkorrosion**
- fadenförmige Unterwanderung **unter Lackschichten**, meist an Aluminium
- startet an Kanten und Beschädigungen
- Ursache oft schlechte Vorbehandlung

![h:150](https://upload.wikimedia.org/wikipedia/commons/0/0c/Filiform_corrosion_on_painted_aluminum.jpg)

</div>
</div>

<div class="quelle">Bilder: Dr. Báder Imre (CC BY-SA 3.0), Matador (CC BY-SA 4.0)</div>

---

## Weitere Korrosionsarten

- **mikrobiell beeinflusste Korrosion (MIC)**: Bakterien (z. B. sulfatreduzierende) erzeugen aggressive Stoffe oder Belüftungselemente; Abwasser, Kerosintanks, Erdboden
- **Reibkorrosion**: Mikrobewegungen zwischen gepressten Flächen zerstören die Oxidschicht (Passungsrost an Wellen-Naben-Verbindungen), oft Ausgangspunkt von Ermüdungsrissen
- **Hochtemperaturkorrosion**: Verzunderung, Aufschwefelung, Aufkohlung in Turbinen, Kesseln, Abgasanlagen
- **Streustromkorrosion**: Gleichströme aus Bahnanlagen treten über Rohrleitungen aus und lösen das Metall an der Austrittsstelle

---

# Korrosionsschutz

---

## Schutzkonzepte: eine Bedingung unterbrechen

<style scoped>section{font-size:23px;}</style>

| Konzept | Maßnahme | unterbricht |
|---|---|---|
| **Werkstoffauswahl** | edlerer oder passivierbarer Werkstoff, gleiche Metalle paaren | Anode / Potentialdifferenz |
| **Konstruktion** | Spalte vermeiden, Wasser ablaufen lassen, Metalle isolieren | Elektrolyt, Leitung |
| **Medium beeinflussen** | trocknen, entlüften, Inhibitoren, pH anheben | Elektrolyt, Kathodenreaktion |
| **Beschichten (passiver Schutz)** | Lack, Kunststoff, Email, Metallüberzug | Elektrolyt erreicht das Metall nicht |
| **elektrochemisch (aktiver Schutz)** | kathodischer oder anodischer Schutz | Potential wird verschoben → Immunität / Passivität |

<div class="merke">

In der Praxis werden Konzepte **kombiniert**: z. B. Pipeline mit PE-Umhüllung **und** kathodischem Schutz.

</div>

---

## Werkstoffauswahl

<div class="columns">
<div>

- **nichtrostende Stähle**: ab ca. 10,5 % Cr passiv, Mo und N verbessern die Beständigkeit gegen Loch- und Spaltkorrosion
- Wirksumme gegen Lochfraß:

<div class="eq">

$\text{PREN} = \%\text{Cr} + 3{,}3 \cdot \%\text{Mo} + 16 \cdot \%\text{N}$

</div>

- weitere: Aluminium, Titan, Kupferlegierungen, Kunststoffe, Faserverbunde
- Kosten über die **Lebensdauer** vergleichen, nicht nur den Kaufpreis

</div>
<div>

| Stahl | PREN | Einsatz |
|---|---|---|
| 1.4301 (304) | ca. 19 | Innenraum, Lebensmittel |
| 1.4404 (316L) | ca. 24 | Chemie, Küste |
| 1.4462 (Duplex) | ca. 35 | Chloridhaltige Medien |
| Superduplex | > 40 | Meerwasser |

</div>
</div>

---

## Korrosionsschutzgerechte Konstruktion

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

**Wasser und Schmutz**
- Profile so anordnen, dass Wasser **abläuft** (keine offenen U-Profile nach oben)
- Ablauflöcher, keine Mulden und Taschen
- Hohlprofile dicht verschließen oder belüften

**Spalte**
- durchgehend schweißen statt unterbrochen
- Überlappungen abdichten

</div>
<div>

**Kontaktkorrosion**
- gleiche oder benachbarte Werkstoffe paaren
- isolierende Zwischenlagen, Hülsen, Scheiben
- Verbindungsmittel **edler** als das Bauteil (Flächenregel)

**Zugänglichkeit**
- Flächen müssen beschichtet, geprüft und ausgebessert werden können
- Kanten runden (Lack zieht sich an scharfen Kanten zurück)

</div>
</div>

<div class="quelle">vgl. DIN EN ISO 12944-3</div>

---

## Beeinflussung des Mediums

- **Trocknen**: unter ca. 60 % relativer Luftfeuchte fehlt der Feuchtefilm → kaum atmosphärische Korrosion (Klimatisierung, Trockenmittel in Verpackungen)
- **Entlüften**: Sauerstoff entfernen → die Kathodenreaktion stoppt (Heizungs- und Kesselspeisewasser)
- **pH anheben**: im alkalischen Bereich ist Stahl passiv (Beton, Kesselwasser)
- **Inhibitoren**: Zusätze in geringer Menge, die eine Teilreaktion hemmen
  - anodische Inhibitoren fördern die Passivierung (z. B. Phosphate)
  - kathodische Inhibitoren behindern die Sauerstoffreduktion
  - Anwendung: Kühlkreisläufe, Frostschutzmittel, Bohrlochflüssigkeiten, VCI-Folien

---

## Atmosphärische Korrosivität

<style scoped>section{font-size:23px;} td,th{padding:2px 10px;}</style>

Die Kategorie bestimmt Schichtdicke und Aufbau des Korrosionsschutzes und damit die Schutzdauer.

| Kategorie | Korrosivität | Beispiel (außen) | Zinkabtrag µm/Jahr | Stahlabtrag µm (1. Jahr) |
|---|---|---|---|---|
| C1 | unbedeutend | beheizte Innenräume | ≤ 0,1 | ≤ 1,3 |
| C2 | gering | ländlich, gering verunreinigt | 0,1–0,7 | 1,3–25 |
| C3 | mäßig | Stadt, Industrie, Küste mit wenig Salz | 0,7–2,1 | 25–50 |
| C4 | stark | Industrie, Küste mit mäßig Salz | 2,1–4,2 | 50–80 |
| C5 | sehr stark | Industrie mit hoher Feuchte, Küste | 4,2–8,4 | 80–200 |
| CX | extrem | Offshore, Tropen | 8,4–25 | 200–700 |

<div class="quelle">nach DIN EN ISO 9223 und DIN EN ISO 12944-2</div>

---

## Passiver Schutz: Beschichtungen

<div class="columns">
<div>

**Organische Beschichtungen**
- Lacksystem: Grundbeschichtung (haftend, oft mit Zinkstaub oder Inhibitor), Zwischen- und Deckbeschichtung
- Pulverbeschichtung (Polyester, Epoxid), 60–300 µm
- PE- oder PP-Umhüllung bei Rohrleitungen
- wirkt als **Diffusionsbarriere** gegen Wasser, Sauerstoff und Ionen

</div>
<div>

**Anorganische Schichten**
- Phosphatieren: dünne Konversionsschicht (1–5 µm) als Haftgrund für Lack
- Anodisieren (Eloxieren) von Aluminium: verstärkte Oxidschicht 5–25 µm
- Emaillieren: glasartige Schicht, chemisch und thermisch sehr beständig

<div class="hinweis">

Entscheidend ist die **Oberflächenvorbereitung** (Strahlen, Entfetten).

</div>

</div>
</div>

---

## Metallische Überzüge: unedler oder edler?

![w:1150](../../assets/Figures/korrosion/ueberzug_de.png)

- **Zink** (Feuerverzinken 50–150 µm, galvanisch 5–25 µm): Barriere **und** kathodischer Schutz, auch an Kratzern und Schnittkanten
- **Zinn, Nickel, Chrom**: nur Barriere. Bei Beschädigung wird der Stahl zur kleinen Anode → schneller örtlicher Angriff

---

## Aktiver Schutz: kathodischer Korrosionsschutz

![w:1150](../../assets/Figures/korrosion/kks_de.png)

- das Bauteil wird zur **Kathode** gemacht: Elektronen werden zugeführt, das Potential sinkt in den Bereich der **Immunität**
- Schutzkriterium für Stahl im Boden: $E \leq -0{,}85$ V gegen Cu/CuSO₄-Elektrode
- funktioniert nur, wo ein **Elektrolyt** ist (Wasser, Boden), nicht an Luft

---

## Opferanode und Fremdstrom im Vergleich

<style scoped>section{font-size:24px;}</style>

| | Opferanode (galvanisch) | Fremdstrom |
|---|---|---|
| Antrieb | Potentialdifferenz zum unedlen Metall | Gleichrichter (äußere Spannung) |
| Anodenwerkstoff | Mg (Süßwasser, Boden), Zn, Al (Meerwasser) | Graphit, Mischoxid-Titan (MMO), Si-Guss |
| Anode | wird verbraucht, muss ersetzt werden | verbraucht sich kaum |
| Reichweite | gering (m) | groß (km) |
| Regelung | keine | Potential einstellbar und überwachbar |
| Anwendung | Boote, Warmwasserspeicher, Offshore-Strukturen | Pipelines, große Schiffe, Stahlbeton, Tanks |

<div class="hinweis">

**Anodischer Schutz**: nur für passivierbare Metalle. Das Potential wird mit einem Potentiostaten in den Passivbereich angehoben, z. B. Stahltanks für Schwefelsäure. Fällt der Strom aus, droht sofort starke Korrosion.

</div>

---

## Beispiele für kombinierten Schutz

<style scoped>section{font-size:24px;}</style>

<div class="columns">
<div>

**Pipeline**
1. Sandstrahlen, PE-Umhüllung (Hauptschutz)
2. kathodischer Schutz mit Fremdstrom: schützt Fehlstellen in der Umhüllung
3. Gleichrichter alle 10–50 km, Potentialmessung an Messstellen
4. Molchen und Ultraschallprüfung von innen

</div>
<div>

**Schiffsrumpf**
1. Beschichtungssystem: Epoxid-Grundierung, Antifouling-Deckschicht
2. Opferanoden aus Zink oder Aluminium an Rumpf, Ruder und Welle
3. bei großen Schiffen Fremdstromanlage (ICCP) mit automatischer Potentialregelung

</div>
</div>

<div class="merke">

Beschichtung allein hat Fehlstellen, kathodischer Schutz allein braucht viel Strom. **Zusammen** sind sie wirtschaftlich.

</div>

---

## Übung 3 - Verzinkung und Schutzdauer

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

Ein Stahlgeländer wird feuerverzinkt (Zinkschicht 85 µm).
a) Wie lange hält der Schutz an einer Industriestraße (C4) bzw. auf dem Land (C2)?
b) Warum rostet eine Schnittkante, die nachträglich gebohrt wurde, zunächst nicht?
c) Das Geländer soll mit Edelstahlschrauben (1.4301) befestigt werden. Ist das ein Problem?

</div>

<div class="loesung">

a) C4: 85 µm ÷ (2,1 … 4,2 µm/a) ≈ **20 … 40 Jahre**; C2: 85 ÷ (0,1 … 0,7) ≈ über 100 Jahre
b) Zink ist unedler und schützt den freiliegenden Stahl kathodisch (Fernwirkung einige mm)
c) Edelstahl ist edler als Zink: Kontaktkorrosion am Zink. Die Schraube ist aber klein, die Zinkfläche groß (Flächenregel) → meist unkritisch, mit Isolierscheiben besser

</div>

---

## Übung 4 - Schutzkonzept wählen

<style scoped>section{font-size:25px;}</style>

<div class="aufgabe">

Welche Maßnahmen schlagen Sie vor? Begründen Sie mit den vier Bedingungen des Korrosionselements.

1. Stahlrohrleitung im Erdboden, 30 km lang
2. Aluminium-Fahrradrahmen mit Edelstahlschrauben
3. Kühlwasserkreislauf aus Stahl
4. Edelstahlbehälter für Meerwasser mit verschraubtem Deckel

</div>

<div class="loesung">

1. PE-Umhüllung + kathodischer Schutz mit Fremdstrom (große Länge)
2. Kontaktkorrosion: isolierende Scheiben/Hülsen oder Schraubensicherungslack, Wasser ablaufen lassen
3. Elektrolyt beeinflussen: Inhibitor, Sauerstoff entfernen, pH anheben
4. Spaltkorrosion am Deckel: höher legierten Stahl (PREN > 40) wählen, Spalt abdichten oder vermeiden

</div>

---

## Zusammenfassung

<style scoped>section{font-size:24px;}</style>

- Korrosion ist meist **elektrochemisch**: Anode (Metall wird oxidiert) + Kathode (Sauerstoff oder H⁺ wird reduziert) + Elektronenleitung + Elektrolyt
- die **Spannungsreihe** sagt, welches Metall Anode wird; in der Praxis gilt die Reihe im realen Medium (Deckschichten!)
- **Belüftungselemente** und die **Flächenregel** erklären, warum örtliche Korrosion so schnell sein kann
- **Faraday**: Strom ↔ Masseverlust; 1 µA/cm² ≙ ca. 12 µm/Jahr bei Stahl
- gefährlich sind **örtliche** Arten: Loch-, Spalt-, Kontakt-, interkristalline und Spannungsrisskorrosion
- **Schutz** heißt: eine der vier Bedingungen unterbrechen – Werkstoff, Konstruktion, Medium, Beschichtung, kathodischer Schutz, meist kombiniert

---

## Kontrollfragen

1. Welche vier Bedingungen braucht ein Korrosionselement? Nennen Sie zu jeder eine Schutzmaßnahme.
2. Warum korrodiert ein Stahlblech unter einem Wassertropfen in der Mitte und nicht am Rand?
3. Warum sind Stahlniete in einem Kupferblech gefährlicher als Kupferniete in einem Stahlblech?
4. Aluminium ist nach der Normalspannungsreihe sehr unedel. Warum korrodiert es an Luft trotzdem kaum?
5. Warum schützt ein Zinküberzug auch an einem Kratzer, ein Nickelüberzug aber nicht?
6. Welche drei Bedingungen müssen für Spannungsrisskorrosion gleichzeitig erfüllt sein?

---

# Beschichten
## Definition
![bg right](https://quantec-industrieboden.de/wp-content/themes/emk_publisher/img_system/quantec/beschichtung_hover.png)

Unter [Beschichten](https://de.wikipedia.org/wiki/Beschichten) (englisch coating) ist das Aufbringen einer festhaftenden Schicht aus formlosem Stoff auf die Oberfläche eines Werkstückes. 


---
## Ziele?


---

- Abnutzung reduzieren
- Korrosionsschutz
- fehlenden Werkstoff ergänzen
- Erzeugen bestimmter Oberflächeneigenschaften

---

## Verfahrensgruppen

Unterscheidbar nahc Ausgangszustand des Beschichtungsmaterials


| Zustand   | Verfahren                             |
|-----------|---------------------------------------|
| Gasförmig | Chemische Gasphasenabscheidung, ...   |
| Flüssig   | Lackieren, Bemalen, Emailieren, ...   |
| Gelöst    | Galvanisieren, Verzinken, Chromatieren, ... |
| Fest      | Plasma-Pulver-Auftragsschweißen, Pulverbeschichten, ... |

---
# Lackieren

- mit Pinseln, Walzen oder Spritzen aufgetragen

<br/>
<iframe width="550" height="300" src="https://www.youtube.com/embed/LHXEeSr0KAE" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>




![bg right](https://www.hst-oberflaechenschutz.de/images/resource/HST_Antihaft_Beispiel_6agr.jpg)

---

## Auftragsschweißen
- Schweißraupe wird auf der Oberfläche angebunden 

Auftragsfläche


$\gamma = \frac{A_E}{A_E+A_A}100\%$
$\gamma$ sollte möglichst klein sein -> Einbrandtiefe $t$ und Einbrandfläche $A_E$ sind klein



---

<br/>
<iframe width="1150" height="500" src="https://www.youtube.com/embed/a4WS1jHU6Ro?start=30" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

---

**Referenzen**
Birgit Awiszus et al. (2007) "Grundlagen der Fertigungstechnik"


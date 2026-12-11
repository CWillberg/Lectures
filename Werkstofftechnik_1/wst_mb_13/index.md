---
marp: true

theme: h2
header: 'Nachhaltigkeit'
footer: ''

title: Vorlesung Nachhaltigkeit
author: Christian Willberg
---

<style>
footer { font-size: 14px; color: #888; text-align: right; }
img[alt="ORCID"] { height: 15px !important; width: auto !important; vertical-align: top !important; display: inline !important; margin: 0 !important; }
</style>

## Vorlesung Werkstofftechnik - Nachhaltigkeit

<!-- _class: cols-2 -->

<div class="ldiv">

Prof. Dr.-Ing. Christian Willberg [![ORCID](../../assets/styles/ORCIDiD_iconvector.png)](https://orcid.org/0000-0003-2433-9183)

Kontakt: christian.willberg@h2.de

</div>
<div class="rimg">

<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Werkstofftechnik_1/wst_mb_13/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:300px;width:auto;background-color:transparent;">

</div>

---

<!--paginate: true-->

# Lernziele

<div class="kasten">

- den Lebenszyklus eines Bauteils beschreiben und die Phasen einer Ökobilanz nennen
- CO₂-Fußabdruck und Recyclingfähigkeit wichtiger Werkstoffe einordnen
- Werkstoffe nach CO₂ **pro Funktion** statt pro Kilogramm vergleichen
- abschätzen, wann sich Leichtbau über die Nutzungsphase lohnt
- Regeln für recyclinggerechtes Konstruieren anwenden

</div>

---

## Warum Nachhaltigkeit ein Werkstoffthema ist

- Die Herstellung von Werkstoffen verursacht einen großen Teil der weltweiten Treibhausgasemissionen:
  - **Stahl** rund 7 … 9 %
  - **Zement** rund 7 … 8 %
  - **Aluminium** rund 2 %
- Rohstoffe sind begrenzt, manche sind **kritisch** (Versorgungsrisiko)
- Gesetze und Kunden verlangen Nachweise: Ökobilanz, CO₂-Bilanz, Recyclingquote

<div class="merke">

Die Werkstoffwahl in der Konstruktion legt einen großen Teil der Umweltwirkung eines Produkts fest - später ist sie kaum noch zu ändern.

</div>

<div class="quelle">Quellen: worldsteel association; International Energy Agency (IEA); International Aluminium Institute (IAI) - Anteile gerundet</div>

---

## Lebenszyklus eines Bauteils

![bg right fit](../../assets/Figures/nachhaltigkeit/lebenszyklus_de.png)

- **Rohstoff → Werkstoff → Fertigung → Nutzung → Lebensende**
- jede Phase verbraucht Energie und verursacht Emissionen
- es dominiert je nach Produkt:
  - Brücke, Gebäude: **Herstellung**
  - Auto, Flugzeug: **Nutzung**
- Kreisläufe: wiederverwenden, aufarbeiten, recyceln

---

## Ökobilanz (LCA) nach DIN EN ISO 14040/14044

1. **Ziel und Untersuchungsrahmen** - funktionelle Einheit, Systemgrenzen (z. B. „cradle to gate“ oder „cradle to grave“)
2. **Sachbilanz** - alle Stoff- und Energieflüsse aufnehmen
3. **Wirkungsabschätzung** - Wirkungskategorien, z. B.
   - Treibhauspotenzial (GWP) in kg CO₂-Äquivalent
   - Primärenergiebedarf, Wasserverbrauch, Versauerung
4. **Auswertung** - Schwachstellen, Vergleich von Varianten

<div class="hinweis">

**Funktionelle Einheit:** verglichen wird immer dieselbe **Funktion** (z. B. „ein Träger, der 10 kN trägt“), nicht dieselbe Masse.

</div>

---

## CO₂-Fußabdruck von Werkstoffen

![bg right fit](../../assets/Figures/nachhaltigkeit/co2_werkstoffe_de.png)

- Werte gelten **bis zum Werkstor** (Herstellung, ohne Nutzung)
- große Bandbreite: Strommix, Verfahren, Recyclinganteil
- **Recycling** senkt ihn stark: Aluminium rund 95 % weniger Energie, Stahl aus Schrott etwa ein Viertel der Emissionen

<div class="quelle">Richtwerte nach M. F. Ashby: Materials and the Environment, 3. Aufl. 2021; worldsteel; IAI</div>

---

## Recycling der Werkstoffgruppen

| Werkstoff | Recycling | Grenzen |
|---|---|---|
| Stahl, Aluminium, Kupfer | nahezu beliebig oft, ohne Eigenschaftsverlust | Begleitelemente (z. B. Cu im Stahlschrott), Legierungsvielfalt |
| Thermoplaste | einschmelzen und neu formen | Abbau der Ketten, Vermischung → oft **Downcycling** |
| Duroplaste, Elastomere | nicht schmelzbar | meist nur zerkleinern oder energetisch nutzen |
| Faserverbunde (CFK, GFK) | Fasern zurückgewinnen (Pyrolyse, Solvolyse) | Fasern werden kürzer, aufwendig |
| Keramik, Glas | Glas gut, technische Keramik kaum | Sortenreinheit |

---

## Kreislaufwirtschaft

**Abfallhierarchie** (Kreislaufwirtschaftsgesetz, § 6 KrWG) - in dieser Rangfolge:

1. **Vermeidung**
2. Vorbereitung zur **Wiederverwendung**
3. **Recycling**
4. sonstige Verwertung, z. B. energetisch
5. **Beseitigung**

<div class="merke">

Recycling ist nicht die beste Lösung, sondern erst Stufe 3. Ein Bauteil, das länger hält oder wiederverwendet wird, spart mehr als jedes Recycling.

</div>

---

## Werkstoffwahl: CO₂ pro Funktion

Beispiel: Zugstab mit vorgegebener **Steifigkeit** (Kraft $F$, Länge $L$, zulässige Verlängerung $\Delta L$)

$$A = \frac{F\,L}{E\,\Delta L} \qquad m = \rho\,A\,L \qquad m_{CO_2} = c\cdot m$$

Damit ist der CO₂-Fußabdruck des Stabs

$$m_{CO_2} = \frac{F\,L^2}{\Delta L}\cdot\frac{\rho\, c}{E}$$

<div class="merke">

Der **Werkstoffkennwert** $\rho\,c/E$ entscheidet - nicht $c$ allein. Ein Werkstoff mit hohem CO₂ pro kg kann pro Funktion gut abschneiden, wenn er sehr steif und leicht ist.

</div>

---

## Aufgabe 1: Zugstab

<div class="aufgabe">

Ein Zugstab ($L = 2\ \text{m}$) überträgt $F = 10\ \text{kN}$ und darf sich höchstens um $\Delta L = 1\ \text{mm}$ verlängern.

| Werkstoff | $E$ in GPa | $\rho$ in kg/m³ | $c$ in kg CO₂/kg |
|---|---|---|---|
| Stahl (Hochofenroute) | 210 | 7850 | 2,0 |
| Aluminium primär / recycelt | 70 | 2700 | 12 / 0,8 |
| CFK | 120 | 1550 | 25 |
| Bauholz (in Faserrichtung) | 11 | 500 | 0,4 |

Berechne für jeden Werkstoff Querschnitt, Masse und CO₂-Fußabdruck. Welcher Werkstoff ist am günstigsten?

</div>

---

## Lösung Aufgabe 1

<div class="loesung">

$A = F L / (E\,\Delta L)$, $\ m = \rho A L$, $\ m_{CO_2} = c\,m$

| Werkstoff | $A$ in mm² | $m$ in kg | $m_{CO_2}$ in kg |
|---|---|---|---|
| Stahl | 95 | 1,50 | 3,0 |
| Aluminium primär | 286 | 1,54 | 18,5 |
| Aluminium recycelt | 286 | 1,54 | 1,2 |
| CFK | 167 | 0,52 | 12,9 |
| Bauholz | 1818 | 1,82 | 0,7 |

</div>

Am leichtesten ist CFK, am klimafreundlichsten Holz und recyceltes Aluminium. Primäraluminium ist **15-mal** schlechter als recyceltes.

---

## Leichtbau und Nutzungsphase

- In Fahrzeugen spart jedes Kilogramm weniger **Kraftstoff bzw. Strom** - über die ganze Laufleistung
- Faustwert Pkw mit Verbrennungsmotor: **etwa 0,3 … 0,5 l pro 100 km je 100 kg** Masse
- 1 l Benzin verursacht beim Verbrennen etwa **2,4 kg CO₂**
- Leichtbau mit „CO₂-teuren“ Werkstoffen (Primäraluminium, CFK) lohnt sich erst nach einer **Amortisationsstrecke**

<div class="hinweis">

Beim Elektroauto hängt die Einsparung stark vom Strommix ab - die Herstellungsphase wird dadurch **wichtiger**.

</div>

---

## Aufgabe 2: Motorhaube aus Aluminium?

<div class="aufgabe">

Eine Motorhaube aus Stahl (15 kg) soll durch eine aus Aluminium (8 kg) ersetzt werden.

- CO₂ der Werkstoffe: Stahl 2,0 kg/kg, Aluminium primär 12 kg/kg, recycelt 0,8 kg/kg
- Kraftstoffeinsparung: 0,35 l pro 100 km je 100 kg, 2,4 kg CO₂ je Liter
- Laufleistung des Fahrzeugs: 200 000 km

a) Mehr- oder Minderemission bei der Herstellung?
b) Nach welcher Strecke ist die Aluminiumhaube (primär) im Vorteil?
c) Wie sieht es mit recyceltem Aluminium aus?

</div>

---

## Lösung Aufgabe 2

<div class="loesung">

a) Stahl: $15 \cdot 2{,}0 = 30\ \text{kg}$ CO₂, Aluminium primär: $8 \cdot 12 = 96\ \text{kg}$ → **66 kg mehr**

b) Einsparung: $7\ \text{kg} \to 0{,}35 \cdot \tfrac{7}{100} = 0{,}0245\ \text{l}/100\ \text{km}$, also $0{,}059\ \text{kg CO}_2$ je 100 km

$$s = \frac{66\ \text{kg}}{0{,}059\ \text{kg}/100\ \text{km}} \approx 112\,000\ \text{km}$$

über 200 000 km: Vorteil rund 52 kg CO₂

c) recycelt: $8 \cdot 0{,}8 = 6{,}4\ \text{kg}$ - schon bei der Herstellung **besser** als Stahl

</div>

---

## Kritische Rohstoffe

- Die EU führt eine Liste **kritischer Rohstoffe**: hohe wirtschaftliche Bedeutung, hohes Versorgungsrisiko
- Beispiele aus der Werkstofftechnik:
  - **Magnesium** (Leichtbau, Legierungselement im Aluminium)
  - **Kobalt, Wolfram** (Hartmetalle, Superlegierungen)
  - **Seltene Erden** (Permanentmagnete)
  - **Lithium, Naturgraphit** (Batterien)
- Gegenmaßnahmen: sparsamer Einsatz, Substitution, Recycling, Rückgewinnung aus Altprodukten

<div class="quelle">Quelle: Europäische Kommission, Liste kritischer Rohstoffe (Critical Raw Materials Act, 2024)</div>

---

## Recyclinggerecht konstruieren

- **wenige, sortenreine Werkstoffe** - Werkstoffvielfalt vermeiden
- **lösbare Verbindungen** (Schrauben, Clips) statt Kleben und Verbundbauweise, wo möglich
- Kunststoffe **kennzeichnen** (z. B. `>PP<` nach DIN EN ISO 11469)
- unverträgliche Paarungen vermeiden, z. B. Kupfer in Stahlbauteilen, Stahleinleger in Aluminiumguss
- Demontage mitdenken: Zugänglichkeit, Standardwerkzeug
- **Lebensdauer** verlängern: Korrosionsschutz, Verschleißteile austauschbar, reparierbar

---

## Aktuelle Entwicklungen

- **Grüner Stahl:** Direktreduktion mit Wasserstoff statt Hochofen, danach Elektrolichtbogenofen
- **Aluminium** mit Strom aus erneuerbaren Quellen und hohem Recyclinganteil
- **Naturfasern und biobasierte Kunststoffe** (z. B. Flachs, PLA) - nicht automatisch besser, Ökobilanz nötig
- **CFK-Recycling** und Wiederverwendung von Fasern
- **Regulierung:** EU-Ökodesign-Verordnung mit digitalem Produktpass, CO₂-Grenzausgleich (CBAM) für Stahl und Aluminium

---

## Zusammenfassung

- Werkstoffherstellung ist ein großer Emissionstreiber - Stahl, Zement, Aluminium
- Ökobilanz nach ISO 14040/14044: immer auf eine **funktionelle Einheit** beziehen
- Recycling spart viel, steht aber erst an Stelle 3 der Abfallhierarchie
- Werkstoffe nach CO₂ **pro Funktion** vergleichen, z. B. $\rho\,c/E$ für steife Zugstäbe
- Leichtbau lohnt sich über die Nutzungsphase - mit Amortisationsstrecke
- Konstruktion entscheidet über Recyclingfähigkeit und Lebensdauer

---

## Kontrollfragen

1. Nenne die vier Phasen einer Ökobilanz.
2. Warum vergleicht man Werkstoffe nicht pro Kilogramm, sondern pro Funktion?
3. Warum ist recyceltes Aluminium so viel günstiger als Primäraluminium?
4. Welche Stufen hat die Abfallhierarchie des Kreislaufwirtschaftsgesetzes?
5. Wann lohnt sich Leichtbau mit CFK in einem Fahrzeug?
6. Nenne drei Regeln für recyclinggerechtes Konstruieren.

"""Erzeugt e_10: index.md und assets/em_s10_figs.tex (Internal Forces II, 4 Aufgaben mit Lösung).
Aufruf: python3 gen_deck.py && make figs S=Engineering_Mechanics D=e_10"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import beamfig as bf
import emdeck

EX = {
    "10.1": (dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")], points=[(2, 6, "F_1"), (4, 3, "F_2")]),
             "Beam $AB$ ($L = 6\\ \\text{m}$): pin at $A$, roller at $B$. $F_1 = 6\\ \\text{kN}$ at $2\\ \\text{m}$, $F_2 = 3\\ \\text{kN}$ at $4\\ \\text{m}$ from $A$."),
    "10.2": (dict(L=5, supports=[("pin", 0, "A"), ("roller", 5, "B")], udl=[(0, 3, 2, "q")]),
             "Beam $AB$ ($L = 5\\ \\text{m}$): pin at $A$, roller at $B$. Uniform load $q = 2\\ \\text{kN/m}$ from $A$ over $3\\ \\text{m}$."),
    "10.3": (dict(L=6, supports=[("pin", 0, "A"), ("roller", 4, "B")], points=[(6, 4, "F")]),
             "Beam with overhang: pin at $A$, roller at $B$ ($4\\ \\text{m}$ from $A$), free end $2\\ \\text{m}$ beyond $B$. $F = 4\\ \\text{kN}$ at the free end."),
    "10.4": (dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")], udl=[(0, 3, 2, "q")], points=[(4.5, 4, "F")]),
             "Beam $AB$ ($L = 6\\ \\text{m}$): pin at $A$, roller at $B$. $q = 2\\ \\text{kN/m}$ from $A$ over $3\\ \\text{m}$, $F = 4\\ \\text{kN}$ at $4.5\\ \\text{m}$ from $A$."),
}

NOTES = {
    "10.3": ["$A_y < 0$: the support $A$ pulls the beam **down**",
             "$M \\le 0$ everywhere (hogging), $|M|$ largest over the support $B$"],
    "10.4": ["$V$ jumps by $F$ at $4.5\\ \\text{m}$, $M$ has a kink there"],
}

slides = [emdeck.title(10, "Internal Forces II")]
slides.append("""## Overview

- Beams with **several regions**: point loads, distributed loads, overhang
- Each region $i$ has its own coordinate $x_i$ and its own $N(x_i)$, $V(x_i)$, $M(x_i)$
- Four exercises: three, two, two (overhang) and three regions
- Every solution: support reactions, one free-body diagram per region, diagrams of $N$, $V$, $M$""")
slides.append("""## Procedure and checks

1. Support reactions from the free-body diagram of the whole beam
2. Regions and coordinates $x_1, x_2, \\dots$ - each $x_i$ starts at the left border of its region
3. In each region: left part, $N$, $V$, $M$ drawn positive, $\\sum F_x = 0$, $\\sum F_y = 0$, $\\sum M_S = 0$
4. Diagrams of $N$, $V$, $M$

<div class="merke">

**Checks:** values at a region border must agree from both sides (except jumps at point loads) · point load → jump in $V$, kink in $M$ · no load → $V$ constant, $M$ linear · uniform $q$ → $V$ linear, $M$ parabolic · $M$ extremal where $V = 0$ · $M = 0$ at a free end and at pin/roller ends

</div>""")
pics = []
for num, (b, text) in EX.items():
    n = num.split(".")[1]
    fig = f"em_s10_ex{n}"
    pics += bf.figures(b, fig)
    nreg = len(bf.regions(b))
    slides.append(f"""# Exercise {num}

![bg right fit](./assets/{fig}_problem.png)

{text}

**Find**
a) the support reactions
b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in all {nreg} regions
c) the diagrams of $N$, $V$, $M$ and $|M|_{{max}}$""")
    slides += bf.solution_slides(b, num, fig, NOTES.get(num, ())).split("\n---\n\n")
    print(num, bf.summary(b))
slides.append(emdeck.QUESTIONS)
emdeck.write(Path(__file__).parent, "em_s10_figs.tex", pics, slides)

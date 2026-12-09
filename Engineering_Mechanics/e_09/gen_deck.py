"""Erzeugt e_09: index.md und assets/em_s09_figs.tex (Introduction to internal forces and moments).
Aufruf: python3 gen_deck.py && make figs S=Engineering_Mechanics D=e_09"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import beamfig as bf
import emdeck

EX = {
    "9.1": (dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")], points=[(2, 6, "F")]),
            "Beam $AB$ ($L = 6\\ \\text{m}$): pin at $A$, roller at $B$. $F = 6\\ \\text{kN}$ at $2\\ \\text{m}$ from $A$."),
    "9.2": (dict(L=3, supports=[("fixed", 0, "A")], points=[(3, 4, "F")]),
            "Cantilever $AB$ ($L = 3\\ \\text{m}$): fixed at $A$, free at $B$. $F = 4\\ \\text{kN}$ at the free end."),
    "9.3": (dict(L=4, supports=[("pin", 0, "A"), ("roller", 4, "B")], udl=[(0, 4, 2, "q")]),
            "Beam $AB$ ($L = 4\\ \\text{m}$): pin at $A$, roller at $B$. Uniform load $q = 2\\ \\text{kN/m}$ over the whole length."),
}

NOTES = {
    "9.1": ["$V$ jumps by $F$ under the load, $M$ has a kink there",],
    "9.2": ["$M < 0$ everywhere: **hogging**, top fibre in tension",
            "$|M|$ is largest at the clamp: $M(0) = -M_A$",
            "at the free end $M = 0$, $V = F$"],
    "9.3": ["uniform $q$: $V$ linear, $M$ parabolic"],
}

CONCEPT = r"""\begin{tikzpicture}
% linkes Teil
\fill[lightaccent] (0,-0.35) rectangle (3,0.35); \draw[mainblue, line width=1.2pt] (0,-0.35) rectangle (3,0.35);
\draw[cut] (3,-1.1) -- (3,1.1);
\draw[force] (3.1,0) -- (4.2,0); \node[right] at (4.2,0) {$N$};
\draw[force] (3.15,1.3) -- (3.15,0.45); \node[right] at (3.2,1.2) {$V$};
\draw[moment] ($(3,0)+(-60:0.85)$) arc (-60:55:0.85); \node[right] at (3.6,-0.8) {$M$};
\node at (1.5,-0.85) {left part};
% rechtes Teil
\fill[lightaccent] (7.2,-0.35) rectangle (10.2,0.35); \draw[mainblue, line width=1.2pt] (7.2,-0.35) rectangle (10.2,0.35);
\draw[cut] (7.2,-1.1) -- (7.2,1.1);
\draw[force] (7.1,0) -- (5.9,0); \node[left] at (5.9,0) {$N$};
\draw[force] (7.05,-1.3) -- (7.05,-0.45); \node[left] at (7.0,-1.2) {$V$};
\draw[moment] ($(7.2,0)+(240:0.85)$) arc (240:125:0.85); \node[left] at (6.6,0.8) {$M$};
\node at (8.7,-0.85) {right part};
% Achsen
\draw[-{Stealth[length=2.5mm]}, mainblue, line width=0.8pt] (0,-2.6) -- (1.2,-2.6) node[right] {$x$};
\draw[-{Stealth[length=2.5mm]}, mainblue, line width=0.8pt] (0,-2.6) -- (0,-1.6) node[above] {$y$};
\node[align=center] at (5.1,-3.9) {positive internal forces:\\equal and opposite on the two faces};
\figcanvas{half}
\end{tikzpicture}"""

slides = [emdeck.title(9, "Introduction to Internal Forces and Moments", "Internal Forces and Moments")]
slides.append("""## Overview

- Internal forces at a cut through a beam: normal force $N$, shear force $V$, bending moment $M$
- Regions and their coordinates $x_i$
- $N(x_i)$, $V(x_i)$, $M(x_i)$ from the three equilibrium conditions of the cut part
- Three worked examples: point load, cantilever, uniform load - the basic diagram shapes""")
slides.append("# Theory")
slides.append("""## Internal forces: cutting the beam

![bg right fit](./assets/em_s09_concept.png)

Cut the beam: the material transmits three internal forces.

- **Normal force $N$** - along the axis, positive = **tension**
- **Shear force $V$** - perpendicular to the axis
- **Bending moment $M$**

Equal and opposite on the two faces. The figure fixes the **positive** directions.""")
slides.append("""## Regions and coordinates

![bg right fit](./assets/em_s09_ex1_problem.png)

- A new **region** starts at every support, point load and at the start and end of a distributed load
- Region $i$ gets its own coordinate $x_i$, starting at its **left** border:
$$0 \\le x_i \\le l_i$$
- In each region $N$, $V$, $M$ are simple functions of $x_i$ (constant, linear, quadratic)

Example: two regions, $0 \\le x_1 \\le 2\\ \\text{m}$ and $0 \\le x_2 \\le 4\\ \\text{m}$""")
slides.append("""## Procedure

1. **Support reactions** from the free-body diagram of the whole beam
2. **Regions** and coordinates $x_1, x_2, \\dots$
3. In each region: cut at $x_i$, free-body diagram of the **left part** with $N$, $V$, $M$ drawn **positive**
4. Three equilibrium conditions, moments about the cut point $S$:
$$\\sum F_x = 0 \\Rightarrow N \\qquad \\sum F_y = 0 \\Rightarrow V \\qquad \\sum M_S = 0 \\Rightarrow M$$
5. Diagrams of $N$, $V$, $M$; check the values at the region borders""")
pics = [("em_s09_concept", CONCEPT)]
for num, (b, text) in EX.items():
    n = num.split(".")[1]
    fig = f"em_s09_ex{n}"
    pics += bf.figures(b, fig)
    nreg = len(bf.regions(b))
    reg = "both regions" if nreg == 2 else ("all regions" if nreg > 2 else "the region")
    slides.append(f"""# Exercise {num}

![bg right fit](./assets/{fig}_problem.png)

{text}

**Find**
a) the support reactions
b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in {reg}
c) the diagrams of $N$, $V$, $M$""")
    slides += bf.solution_slides(b, num, fig, NOTES.get(num, ())).split("\n---\n\n")
    print(num, bf.summary(b))
slides.append(emdeck.QUESTIONS)
emdeck.write(Path(__file__).parent, "em_s09_figs.tex", pics, slides)

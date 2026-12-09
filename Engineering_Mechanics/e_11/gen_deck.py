"""Erzeugt e_11: index.md und assets/em_s11_figs.tex (Internal Forces III - Exam Practice, 5 Aufgaben, je 2 Bereiche).
Lösungswerte (nur Dozent) werden ausgegeben und stehen in SEMINAR_PLAN.md.
Aufruf: python3 gen_deck.py && make figs S=Engineering_Mechanics D=e_11"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import beamfig as bf
import emdeck

EX = {
    "11.1": (dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")], points=[(2, 6, "F")], udl=[(0, 6, 2, "q")]),
             ["$L = 6\\ \\text{m}$; $A$: pin support, $B$: roller support",
              "$q = 2\\ \\text{kN/m}$ over the whole length",
              "$F = 6\\ \\text{kN}$ vertical at $2\\ \\text{m}$ from $A$"]),
    "11.2": (dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")], udl=[(0, 3, 2, "q")], points=[(3, 4, "F")]),
             ["$L = 6\\ \\text{m}$; $A$: pin support, $B$: roller support",
              "$q = 2\\ \\text{kN/m}$ from $A$ over $3\\ \\text{m}$",
              "$F = 4\\ \\text{kN}$ vertical at the end of $q$ ($3\\ \\text{m}$ from $A$)"]),
    "11.3": (dict(L=7, supports=[("pin", 0, "A"), ("roller", 5, "B")], udl=[(0, 5, 2, "q")], points=[(7, 4, "F")]),
             ["Overhang: $A$: pin support, $B$: roller support $5\\ \\text{m}$ from $A$, free end $2\\ \\text{m}$ beyond $B$",
              "$q = 2\\ \\text{kN/m}$ between $A$ and $B$",
              "$F = 4\\ \\text{kN}$ vertical at the free end"]),
    "11.4": (dict(L=8, supports=[("pin", 0, "A"), ("roller", 8, "B")], points=[(3, 6, "F", 60)], udl=[(3, 8, 1.5, "q")]),
             ["$L = 8\\ \\text{m}$; $A$: pin support, $B$: roller support",
              "$q = 1.5\\ \\text{kN/m}$ from $F$ to $B$ ($5\\ \\text{m}$)",
              "$F = 6\\ \\text{kN}$ at $3\\ \\text{m}$ from $A$, downwards to the right at $60^\\circ$ to the beam axis"]),
    "11.5": (dict(L=6, supports=[("roller", 0, "A"), ("pin", 6, "B")],
                  points=[(0, 4, "H", 180), (2, 4, "F", 60)], udl=[(2, 6, 3, "q")]),
             ["$L = 6\\ \\text{m}$; $A$: roller, $B$: pin support",
              "$H = 4\\ \\text{kN}$ at $A$, horizontal to the left",
              "$F = 4\\ \\text{kN}$ at $2\\ \\text{m}$, $60^\\circ$ to the axis",
              "$q = 3\\ \\text{kN/m}$ from $F$ to $B$"]),
}

slides = [emdeck.title(11, "Internal Forces III - Exam Practice")]
slides.append("""## Overview

- **No new theory** - a pure calculation session
- One beam type, **five variations**: pin support, roller support, a distributed load $q$ and a force $F$
- Every beam has exactly **two regions** with the coordinates $x_1$, $x_2$ shown in the sketch
- Exam type: this is the kind of beam you will meet in the written exam
- Only the tasks are given here - the solutions are discussed in the seminar

<!--
Timing (90 min): 5 min introduction, 5 x 15 min exercises (work in pairs, then compare at the board), 10 min wrap-up.
Solutions intentionally not on the slides - values in SEMINAR_PLAN.md.
-->""")
slides.append("""## Working procedure

1. **Free-body diagram** of the whole beam - supports replaced by their reactions, $q$ by its resultant
2. **Support reactions** from $\\sum F_x = 0$, $\\sum F_y = 0$, $\\sum M = 0$
3. **Region 1** ($0 \\le x_1 \\le l_1$) and **region 2** ($0 \\le x_2 \\le l_2$): free-body diagram of the left part with $N$, $V$, $M$ positive
4. $\\sum F_x = 0 \\Rightarrow N(x_i)$, $\\ \\sum F_y = 0 \\Rightarrow V(x_i)$, $\\ \\sum M_S = 0 \\Rightarrow M(x_i)$
5. **Diagrams** of $N$, $V$, $M$ with all values at the region borders; $M_{max}$ where $V = 0$

<div class="merke">

**Don't forget the sketches!** Every free-body diagram counts in the exam.

</div>""")
pics = []
for num, (b, given) in EX.items():
    n = num.split(".")[1]
    fig = f"em_s11_ex{n}"
    pics.append((fig, bf.problem(b)))
    g = "\n".join(f"- {t}" for t in given)
    slides.append(f"""# Exercise {num}

![bg right fit](./assets/{fig}.png)

{g}

**Find:** a) support reactions $\\cdot$ b) $N(x_i)$, $V(x_i)$, $M(x_i)$ in both regions $\\cdot$ c) diagrams of $N$, $V$, $M$, position and value of $|M|_{{max}}$""")
    print(num, bf.summary(b))
slides.append("""## Before you hand in

- Is every free-body diagram drawn - whole beam **and** the left part for each region?
- Do the reactions satisfy **all three** equilibrium equations?
- Is $N$ determined in both regions (also if it is zero)?
- Does $V$ jump by the force at every point load and support?
- Do $N$, $V$ and $M$ from both regions agree at the border $x_1 = l_1$, $x_2 = 0$?

<div class="hinweis">

Exam tip: the slope of $M$ equals $V$. A quick look at the $V$ diagram tells you where $M$ rises, falls and has its maximum.

</div>""")
slides.append(emdeck.QUESTIONS)
emdeck.write(Path(__file__).parent, "em_s11_figs.tex", pics, slides)

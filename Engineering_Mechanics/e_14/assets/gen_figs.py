"""Erzeugt em_s14_figs.tex (Seminar 14: Review). Aufruf: python3 gen_figs.py && make figs S=Engineering_Mechanics D=e_14"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import beamfig as bf

B4 = dict(L=6, supports=[("pin", 0, "A"), ("roller", 4, "B")], udl=[(0, 6, 2, "q")])

HDR = r"\newcommand{\gelenk}[1]{\draw[draw=mainblue, fill=white, line width=1.3pt] #1 circle (0.13);}" + "\n"

CABLES = r"""\begin{tikzpicture}
\fill[sample] (-5.9,3.2) rectangle (3.6,3.5); \draw[line width=1pt] (-5.9,3.2) -- (3.6,3.2);
\draw[mainblue, line width=1.2pt] (0,0) -- (150:6.4) coordinate (L);
\draw[mainblue, line width=1.2pt] (0,0) -- (45:4.525) coordinate (R);
\fill[mainblue] (0,0) circle (2.5pt);
\draw[mainblue, line width=1pt] (0,0) -- (0,-1.2);
\draw[fill=lightaccent, draw=mainblue, line width=1pt] (-0.7,-1.2) -- (0.7,-1.2) -- (0.35,-1.9) -- (-0.35,-1.9) -- cycle;
\node[right] at (0.8,-1.55) {$G = 500\,\text{N}$};
\draw[guide] (-3.2,0) -- (3.2,0);
\draw[dim] (-1.4,0) arc (180:150:1.4); \node at (-1.95,0.33) {$30^\circ$};
\draw[dim] (1.4,0) arc (0:45:1.4); \node at (1.85,0.6) {$45^\circ$};
\node[above left] at (-2.2,1.4) {$1$}; \node[above left] at (1.4,1.6) {$2$};
\figcanvas{half}
\end{tikzpicture}"""

CABLES_FBD = r"""\begin{tikzpicture}
\fill[mainblue] (0,0) circle (3pt);
\draw[force] (0,0) -- (150:2.6); \node[above left] at (150:2.6) {$S_1$};
\draw[force] (0,0) -- (45:2.6); \node[above right] at (45:2.6) {$S_2$};
\draw[force] (0,0) -- (0,-2.2); \node[below] at (0,-2.2) {$G$};
\draw[guide] (-2.8,0) -- (2.8,0);
\draw[dim] (-1.2,0) arc (180:150:1.2); \node at (-1.75,0.3) {$30^\circ$};
\draw[dim] (1.2,0) arc (0:45:1.2); \node at (1.65,0.55) {$45^\circ$};
\draw[-{Stealth[length=2.5mm]}, accent, line width=0.8pt] (2.2,-1.8) -- (3.2,-1.8) node[right] {$x$};
\draw[-{Stealth[length=2.5mm]}, accent, line width=0.8pt] (2.2,-1.8) -- (2.2,-0.8) node[above] {$y$};
\figcanvas{half}
\end{tikzpicture}"""

TRUSS = r"""\begin{tikzpicture}
\draw[mainblue, line width=1.4pt] (0,0) -- (8,0) -- (4,4) -- cycle;
\foreach \p in {(0,0),(8,0),(4,4)} \fill[mainblue] \p circle (2.5pt);
\festlager{(0,0)} \loslager{(8,0)}
\node[left] at (-0.4,-0.3) {$A$}; \node[right] at (8.4,-0.3) {$B$}; \node[above left] at (3.9,4.05) {$C$};
\draw[force] (4,5.4) -- (4,4.08); \node[above] at (4,5.45) {$F = 10\,\text{kN}$};
\node[above] at (5.6,0) {$S_3$}; \node[above left] at (2,2) {$S_1$}; \node[above right] at (6,2) {$S_2$};
\draw[dimline] (0,-1.5) -- (4,-1.5); \node[below] at (2,-1.55) {$2\,\text{m}$};
\draw[dimline] (4,-1.5) -- (8,-1.5); \node[below] at (6,-1.55) {$2\,\text{m}$};
\draw[dimline] (9.2,0) -- (9.2,4); \node[right] at (9.25,2) {$2\,\text{m}$};
\draw[guide] (4,4) -- (9.4,4); \draw[guide] (8.4,0) -- (9.4,0); \draw[guide] (4,0) -- (4,-1.65);
\figcanvas{half}
\end{tikzpicture}"""

TRUSS_FBD = r"""\begin{tikzpicture}
\fill[mainblue] (0,0) circle (3pt);
\node[below left] at (-0.1,-0.1) {$A$};
\draw[mainblue, line width=1.4pt] (0,0) -- (1.2,1.2); \draw[mainblue, line width=1.4pt] (0,0) -- (1.7,0);
\draw[force] (1.2,1.2) -- (2.6,2.6); \node[above right] at (2.6,2.6) {$S_1$};
\draw[force] (1.7,0) -- (3.4,0); \node[right] at (3.4,0) {$S_3$};
\draw[force] (0,-1.6) -- (0,-0.12); \node[below] at (0,-1.65) {$A_y$};
\draw[dim] (1.0,0) arc (0:45:1.0); \node at (1.45,0.45) {$45^\circ$};
\node[align=center] at (1.2,-3.2) {joint $A$, member forces\\assumed as tension};
\figcanvas{half}
\end{tikzpicture}"""

HINGE = r"""\begin{tikzpicture}
\einspannung{(0,0)}
\draw[beam] (0,0) -- (8,0);
\gelenk{(4.8,0)}
\loslager{(8,0)}
\node[below left] at (0,-0.6) {$A$}; \node[above] at (4.8,0.2) {$G$}; \node[below right] at (8.24,-0.8) {$B$};
\draw[force] (6.4,1.4) -- (6.4,0.06); \node[above] at (6.4,1.42) {$F = 6\,\text{kN}$};
\dimx{0}{4.8}{-1.7}{$3\,\text{m}$} \dimx{4.8}{6.4}{-1.7}{$1\,\text{m}$} \dimx{6.4}{8}{-1.7}{$1\,\text{m}$}
\foreach \x in {0,4.8,6.4,8} \draw[guide] (\x,-0.95) -- (\x,-1.85);
\figcanvas{half}
\end{tikzpicture}"""

HINGE_GB = r"""\begin{tikzpicture}
\draw[beam] (4.8,0) -- (8,0);
\gelenk{(4.8,0)}
\node[above left] at (4.72,0.15) {$G$}; \node[above right] at (8.08,0.1) {$B$};
\draw[force] ($(4.8,0)+(-1.3,0)$) -- ($(4.8,0)+(-0.17,0)$); \node[left] at ($(4.8,0)+(-1.35,0)$) {$G_x$};
\draw[force] (4.8,-1.3) -- (4.8,-0.17); \node[below] at (4.8,-1.35) {$G_y$};
\ry{(8,0)}{B_y}
\draw[force] (6.4,1.4) -- (6.4,0.06); \node[above] at (6.4,1.42) {$F$};
\refpt{(4.8,0)}
\dimx{4.8}{6.4}{-2.3}{$1\,\text{m}$} \dimx{4.8}{8}{-3.05}{$2\,\text{m}$}
\figcanvas{half}
\end{tikzpicture}"""

HINGE_AG = r"""\begin{tikzpicture}
\draw[beam] (0,0) -- (4.8,0);
\gelenk{(4.8,0)}
\node[above left] at (-0.05,0.1) {$A$}; \node[above right] at (4.88,0.15) {$G$};
\draw[force] ($(0,0)+(-1.3,0)$) -- ($(0,0)+(-0.12,0)$); \node[left] at ($(0,0)+(-1.35,0)$) {$A_x$};
\draw[force] (0,-1.3) -- (0,-0.12); \node[below] at (0,-1.35) {$A_y$};
\draw[moment] (-60:0.75) arc (-60:200:0.75); \node[above] at (0,0.85) {$M_A$};
\draw[force] (4.8,1.3) -- (4.8,0.17); \node[above] at (4.8,1.35) {$G_y = 3\,\text{kN}$};
\refpt{(0,0)}
\dimx{0}{4.8}{-2.3}{$3\,\text{m}$}
\figcanvas{half}
\end{tikzpicture}"""

pics = [
    ("em_s14_ex1", CABLES), ("em_s14_ex1_fbd", CABLES_FBD),
    ("em_s14_ex2", TRUSS), ("em_s14_ex2_fbd", TRUSS_FBD),
    ("em_s14_ex3", HINGE), ("em_s14_ex3_gb", HINGE_GB), ("em_s14_ex3_ag", HINGE_AG),
    ]
pics += bf.figures(B4, "em_s14_ex4")
pics += [
]
tex = bf.document(pics).replace("\\input{figstyle}\n", "\\input{figstyle}\n" + HDR)
Path(__file__).with_name("em_s14_figs.tex").write_text(tex, encoding="utf-8")
print("14.4:", bf.summary(B4))

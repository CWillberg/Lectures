"""Erzeugt em_s13_figs.tex (Seminar 13: Bending stress). Aufruf: python3 gen_figs.py && make figs S=Engineering_Mechanics D=e_13"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import beamfig as bf

B1 = dict(L=4, supports=[("pin", 0, "A"), ("roller", 4, "B")], points=[(2, 10, "F")])

CONCEPT = r"""\begin{tikzpicture}
% Balkenstück unter positivem Moment (durchhängend)
\fill[lightaccent] (-3,0.9) to[bend right=10] (1,0.9) -- (1,-0.9) to[bend left=10] (-3,-0.9) -- cycle;
\draw[mainblue, line width=1.2pt] (-3,0.9) to[bend right=10] (1,0.9);
\draw[mainblue, line width=1.2pt] (-3,-0.9) to[bend right=10] (1,-0.9);
\draw[mainblue, line width=1.2pt] (-3,0.9) -- (-3,-0.9); \draw[mainblue, line width=1.2pt] (1,0.9) -- (1,-0.9);
\draw[guide] (-3.6,0) to[bend left=0] (1.6,0); \node[right, text=accent] at (1.6,0.25) {neutral axis};
\draw[moment] (-3.4,-0.8) arc (210:150:1.6); \node[left] at (-3.8,0) {$M$};
\draw[moment] (1.4,-0.8) arc (-30:30:1.6); \node[right] at (1.85,0.6) {$M$};
\node[above] at (-1,1.25) {compression};
\node[below] at (-1,-1.25) {tension};
% Spannungsverteilung
\begin{scope}[shift={(0,-4.6)}]
\draw[axisline] (0,1.6) -- (0,-1.6);
\fill[lightaccent] (0,1.2) -- (-1.6,1.2) -- (1.6,-1.2) -- (0,-1.2) -- cycle;
\draw[diagram] (-1.6,1.2) -- (1.6,-1.2);
\draw[mainblue, line width=0.6pt] (-1.6,1.2) -- (0,1.2); \draw[mainblue, line width=0.6pt] (1.6,-1.2) -- (0,-1.2);
\draw[guide] (-2.6,0) -- (2.6,0);
\draw[-{Stealth[length=2.5mm]}, line width=0.8pt, mainblue] (0,0) -- (0,-1.9) node[below] {$z$};
\node[left] at (-1.6,1.2) {$\sigma < 0$};
\node[right] at (1.6,-1.2) {$\sigma > 0$};
\node[right] at (2.2,0.55) {$\sigma(z) = \dfrac{M}{I_y}\,z$};
\end{scope}
\figcanvas{half}
\end{tikzpicture}"""

CANT = r"""\begin{tikzpicture}
\einspannung{(0,0)}
\draw[beam] (0,0) -- (8,0);
\qarrows{0}{8}{0}{0.7}
\node[above] at (4,0.72) {$q = 3\,\text{kN/m}$};
\node[below left] at (0,-0.6) {$A$};
\dimx{0}{8}{-1.4}{$L = 2\,\text{m}$}
\begin{scope}[shift={(4,-4.2)}]
\draw[fill=lightaccent, draw=mainblue, line width=1.2pt] (0,0) circle (1.1);
\draw[dimline] (-1.1,-1.5) -- (1.1,-1.5); \node[below] at (0,-1.55) {$d = ?$};
\node[right] at (1.4,0.4) {solid round bar};
\end{scope}
\figcanvas{half}
\end{tikzpicture}"""

CANT_FBD = r"""\begin{tikzpicture}
\qghost{0}{8}{0}{0.6}
\draw[beam] (0,0) -- (8,0);
\draw[force] (-1.3,0) -- (-0.14,0); \node[left] at (-1.35,0) {$A_x$};
\draw[force] (0,-1.3) -- (0,-0.14); \node[below] at (0,-1.35) {$A_y$};
\draw[moment] (-60:0.75) arc (-60:200:0.75); \node[above] at (0,0.85) {$M_A$};
\draw[force] (4,1.7) -- (4,0.06); \node[above] at (4,1.75) {$q\,L$};
\refpt{(0,0)}
\dimx{0}{4}{-2.3}{$L/2$}
\dimx{0}{8}{-3.05}{$L$}
\figcanvas{half}
\end{tikzpicture}"""

T_STRESS = r"""\begin{tikzpicture}
\begin{scope}[scale=0.043]
\draw[fill=lightaccent, draw=mainblue, line width=1.2pt] (-50,0) -- (50,0) -- (50,-20) -- (10,-20) -- (10,-100) -- (-10,-100) -- (-10,-20) -- (-50,-20) -- cycle;
\draw[mainblue, line width=1pt] (-60,-32.22) -- (60,-32.22);
\draw[dimline] (-62,0) -- (-62,-32.22); \node[left] at (-63,-16) {$32.2$};
\draw[dimline] (-62,-32.22) -- (-62,-100); \node[left] at (-63,-66) {$67.8$};
\draw[guide] (-50,0) -- (-66,0); \draw[guide] (-10,-100) -- (-66,-100);
\node[above] at (0,4) {T-section of Ex. 12.2};
% Spannung
\begin{scope}[shift={(108,0)}]
\draw[axisline] (0,8) -- (0,-108);
\fill[lightaccent] (0,0) -- (-20.5,0) -- (43.1,-100) -- (0,-100) -- cycle;
\draw[diagram] (-20.5,0) -- (43.1,-100);
\draw[mainblue, line width=0.6pt] (-20.5,0) -- (0,0); \draw[mainblue, line width=0.6pt] (43.1,-100) -- (0,-100);
\draw[guide] (-40,-32.22) -- (60,-32.22);
\node[left] at (-21,0) {$-20.5$};
\node[right] at (44,-100) {$+43.1$};
\node[above] at (0,10) {$\sigma$ in MPa};
\end{scope}
\end{scope}
\figcanvas{half}
\end{tikzpicture}"""

COMBINED = r"""\begin{tikzpicture}
\begin{scope}[scale=0.04]
\foreach \xs/\top/\bot/\lt/\lb/\tit in {0/15/15/{15}/{15}/{N/A}, 95/-37.5/37.5/{-37.5}/{+37.5}/{M\,z/I_y}, 200/-22.5/52.5/{-22.5}/{+52.5}/{\sigma}} {
  \begin{scope}[shift={(\xs,0)}]
  \draw[axisline] (0,48) -- (0,-48);
  \fill[lightaccent] (0,40) -- (\top,40) -- (\bot,-40) -- (0,-40) -- cycle;
  \draw[diagram] (\top,40) -- (\bot,-40);
  \draw[mainblue, line width=0.6pt] (\top,40) -- (0,40); \draw[mainblue, line width=0.6pt] (\bot,-40) -- (0,-40);
  \node[above] at (0,52) {$\tit$};
  \node[above] at (\top,40) {$\lt$};
  \node[below] at (\bot,-40) {$\lb$};
  \end{scope}}
\node at (55,0) {$+$}; \node at (150,0) {$=$};
\end{scope}
\node at (4.5,-3.6) {stresses in MPa, top and bottom fibre};
\figcanvas{half}
\end{tikzpicture}"""

pics = [
    ("em_s13_concept", CONCEPT),
    ("em_s13_ex1", bf.problem(B1)),
    ("em_s13_ex1_vm", bf.diagrams(B1)),
    ("em_s13_ex2", CANT),
    ("em_s13_ex2_fbd", CANT_FBD),
    ("em_s13_ex3", T_STRESS),
    ("em_s13_ex4", COMBINED),
]
Path(__file__).with_name("em_s13_figs.tex").write_text(bf.document(pics), encoding="utf-8")
print("13.1:", bf.summary(B1))

"""Erzeugt em_s11_figs.tex (Aufgaben, Freikörperbilder, V/M-Linien) für Seminar 10.
Aufruf: python3 gen_figs.py && make figs S=Engineering_Mechanics D=e_11"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import beamfig as bf

EX = {
    1: dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")], points=[(2, 6, "F_1"), (4, 3, "F_2")]),
    2: dict(L=5, supports=[("pin", 0, "A"), ("roller", 5, "B")], udl=[(0, 3, 2, "q")]),
    3: dict(L=6, supports=[("pin", 0, "A"), ("roller", 4, "B")], points=[(6, 4, "F")]),
    4: dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")], udl=[(0, 3, 2, "q")], points=[(4.5, 4, "F")]),
}
# Schnitte je Bereich: (x-Position der Zeichnung, Seite)
CUTS = {
    1: [(1.2, "left"), (3.0, "left"), (5.0, "left")],
    2: [(1.8, "left"), (4.0, "right")],
    3: [(2.5, "left"), (5.0, "right")],
    4: [(1.8, "left"), (3.8, "left"), (5.3, "right")],
}
pics = []
for n, b in EX.items():
    pics.append((f"em_s11_ex{n}_problem", bf.problem(b)))
    pics.append((f"em_s11_ex{n}_fbd", bf.fbd_whole(b)))
    for i, (xc, side) in enumerate(CUTS[n], 1):
        pics.append((f"em_s11_ex{n}_cut{i}", bf.fbd_cut(b, xc, side)))
    pics.append((f"em_s11_ex{n}_vm", bf.diagrams(b)))
    print(f"10.{n}:", bf.summary(b))
Path(__file__).with_name("em_s11_figs.tex").write_text(bf.document(pics), encoding="utf-8")

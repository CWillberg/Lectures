"""Erzeugt em_s12_figs.tex (Aufgabenskizzen) für Seminar 11 und druckt die Lösungswerte (nur für den Dozenten).
Aufruf: python3 gen_figs.py && make figs S=Engineering_Mechanics D=e_12"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import beamfig as bf

EX = {
    1: dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")], udl=[(0, 4, 3, "q")], points=[(5, 5, "F")]),
    2: dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")], points=[(2, 8, "F")], udl=[(3, 6, 2, "q")]),
    3: dict(L=7, supports=[("pin", 0, "A"), ("roller", 5, "B")], udl=[(0, 5, 2, "q")], points=[(7, 4, "F")]),
    4: dict(L=8, supports=[("pin", 0, "A"), ("roller", 8, "B")], points=[(2, 6, "F", 60)], udl=[(4, 8, 1.5, "q")]),
    5: dict(L=6, supports=[("roller", 0, "A"), ("pin", 6, "B")], points=[(1, 3, "F")], udl=[(2, 6, 4, "q")]),
}
pics = []
for n, b in EX.items():
    pics.append((f"em_s12_ex{n}", bf.problem(b)))
    print(f"11.{n}:", bf.summary(b))
Path(__file__).with_name("em_s12_figs.tex").write_text(bf.document(pics), encoding="utf-8")

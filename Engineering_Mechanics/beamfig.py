"""Balken-Skizzen (TikZ, gemeinsamer Stil tools/lecture/figstyle.tex) und Schnittgrößen für e_11/e_12.

Ein Balken wird als dict beschrieben (Einheiten kN, m):
    dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")],
         points=[(2, 6, "F_1")],                 # (x, F nach unten, Name) – optional 4. Wert: Winkel zur Balkenachse in Grad
         udl=[(0, 3, 2, "q")])                    # (x0, x1, q nach unten, Name)
solve(b) liefert Lagerkräfte, V(x), M(x). Die tex-Bausteine liefern je ein tikzpicture (Fläche „half“).
"""
import math

import numpy as np

W_BEAM = 9.0  # cm, Zeichenlänge des Balkens


def fmt(v, unit=""):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    if s == "-0":
        s = "0"
    return s + (f"\\,\\text{{{unit}}}" if unit else "")


def scale(b):
    return min(1.5, W_BEAM / b["L"])


# ---------------------------------------------------------------- Mechanik
def solve(b):
    """Lagerkräfte für einen Fest- und einen Loslager (vertikale Rollenreaktion)."""
    pin = next(s for s in b["supports"] if s[0] == "pin")
    rol = next(s for s in b["supports"] if s[0] == "roller")
    Fy, Fx, Mp = 0.0, 0.0, 0.0  # Summen der Lasten (y nach unten positiv), Moment um pin (gegen Uhrzeiger +)
    for p in b.get("points", []):
        x, F = p[0], p[1]
        a = math.radians(p[3]) if len(p) > 3 else math.pi / 2
        fy, fx = F * math.sin(a), F * math.cos(a)  # Kraft schräg nach unten-rechts
        Fy += fy; Fx += fx; Mp += -fy * (x - pin[1])
    for x0, x1, q, _ in b.get("udl", []):
        R = q * (x1 - x0); Fy += R; Mp += -R * ((x0 + x1) / 2 - pin[1])
    Ry_rol = -Mp / (rol[1] - pin[1])
    Ry_pin = Fy - Ry_rol
    Rx_pin = -Fx
    return {pin[2] + "_x": Rx_pin, pin[2] + "_y": Ry_pin, rol[2] + "_y": Ry_rol}


def VM(b, x):
    """V(x), M(x) am linken Teil (positiv: V nach unten am rechten Ufer, M durchhängend)."""
    r = solve(b)
    V = np.zeros_like(x, dtype=float); M = np.zeros_like(x, dtype=float)
    for s in b["supports"]:
        R = r[s[2] + "_y"]; m = x > s[1] - 1e-12
        V += R * m; M += R * (x - s[1]) * m
    for p in b.get("points", []):
        a = math.radians(p[3]) if len(p) > 3 else math.pi / 2
        fy = p[1] * math.sin(a); m = x > p[0] + 1e-9
        V -= fy * m; M -= fy * (x - p[0]) * m
    for x0, x1, q, _ in b.get("udl", []):
        l = np.clip(x - x0, 0, x1 - x0)
        V -= q * l; M -= q * l * (x - x0 - l / 2)
    return V, M


def breakpoints(b):
    pts = {0.0, float(b["L"])}
    pts |= {float(s[1]) for s in b["supports"]}
    pts |= {float(p[0]) for p in b.get("points", [])}
    for x0, x1, *_ in b.get("udl", []):
        pts |= {float(x0), float(x1)}
    return sorted(pts)


def summary(b):
    """Text mit Lösungswerten (für SEMINAR_PLAN, Dozent)."""
    r = solve(b)
    x = np.linspace(0, b["L"], 200001)
    V, M = VM(b, x)
    i = np.argmax(np.abs(M))
    parts = [f"{k} = {fmt(v)} kN" for k, v in r.items() if abs(v) > 1e-9 or k.endswith("_y")]
    return ", ".join(parts) + f"; |M|max = {fmt(abs(M[i]))} kNm at x = {fmt(x[i])} m"


# ---------------------------------------------------------------- TikZ
def _support_label(kind, xc, name):
    if kind == "pin":
        return f"\\festlager{{({xc:.3f},0)}}\n\\node[below left] at ({xc - 0.25:.3f},-0.6) {{${name}$}};"
    return f"\\loslager{{({xc:.3f},0)}}\n\\node[below right] at ({xc + 0.25:.3f},-0.8) {{${name}$}};"


def _loads(b, s, values=True):
    out = []
    pts = [p[0] for p in b.get("points", [])]
    qh = 0.7
    for x0, x1, q, n in b.get("udl", []):
        out.append(f"\\qarrows{{{x0 * s:.3f}}}{{{x1 * s:.3f}}}{{0}}{{{qh}}}")
        # Beschriftung dort, wo keine Einzellast in der Nähe ist
        cand = np.linspace(x0, x1, 41)
        dist = lambda c: min([abs(c - p) for p in pts] + [1e9])
        free = [c for c in cand if dist(c) >= 1.6]          # mind. 1.6 m Abstand zu Einzellasten
        xl = (min(free, key=lambda c: abs(c - (x0 + x1) / 2)) if free else max(cand, key=dist))
        lab = f"{n}={fmt(q, 'kN/m')}" if values else n
        out.append(f"\\node[above] at ({xl * s:.3f},{qh + 0.02}) {{${lab}$}};")
    for p in b.get("points", []):
        x, F, n = p[0], p[1], p[2]
        lab = f"{n}={fmt(F, 'kN')}" if values else n
        on_q = any(x0 - 1e-9 <= x <= x1 + 1e-9 for x0, x1, *_ in b.get("udl", []))
        length = 2.0 if on_q else 1.4
        if len(p) > 3:
            a = math.radians(p[3])
            tx, ty = x * s - length * math.cos(a), length * math.sin(a)
            out.append(f"\\draw[force] ({tx:.3f},{ty:.3f}) -- ({x * s - 0.04:.3f},0.04);")
            out.append(f"\\node[above left] at ({tx:.3f},{ty:.3f}) {{${lab}$}};")
            out.append(f"\\draw[dim] ({x * s - 0.9:.3f},0) arc (180:{180 - p[3]}:0.9);")
            am = math.radians(180 - p[3] / 2)
            out.append(f"\\node at ({x * s + 1.3 * math.cos(am):.3f},{1.3 * math.sin(am):.3f}) {{${p[3]}^\\circ$}};")
        else:
            out.append(f"\\draw[force] ({x * s:.3f},{length:.2f}) -- ({x * s:.3f},0.05);")
            out.append(f"\\node[above] at ({x * s:.3f},{length + 0.03:.2f}) {{${lab}$}};")
    return out


def problem(b, dims=True):
    """Aufgabenskizze: Balken, Lager, Lasten mit Werten, Maßkette."""
    s = scale(b)
    o = ["\\begin{tikzpicture}"]
    o.append(f"\\draw[beam] (0,0) -- ({b['L'] * s:.3f},0);")
    for kind, x, n in b["supports"]:
        o.append(_support_label(kind, x * s, n))
    o += _loads(b, s)
    if dims:
        bp = breakpoints(b)
        y = -1.7
        for a, c in zip(bp, bp[1:]):
            o.append(f"\\dimx{{{a * s:.3f}}}{{{c * s:.3f}}}{{{y}}}{{${fmt(c - a, 'm')}$}}")
        for xx in bp:
            o.append(f"\\draw[guide] ({xx * s:.3f},-0.95) -- ({xx * s:.3f},{y - 0.15});")
    o += ["\\figcanvas{half}", "\\end{tikzpicture}"]
    return "\n".join(o)


def fbd_whole(b):
    """Freikörperbild ganzer Balken: Lagerreaktionen, Linienlast als Resultierende, Hebelarme ab A."""
    s = scale(b)
    pin = next(x for x in b["supports"] if x[0] == "pin")
    rol = next(x for x in b["supports"] if x[0] == "roller")
    o = ["\\begin{tikzpicture}"]
    for x0, x1, q, n in b.get("udl", []):
        o.append(f"\\qghost{{{x0 * s:.3f}}}{{{x1 * s:.3f}}}{{0}}{{0.6}}")
    o.append(f"\\draw[beam] (0,0) -- ({b['L'] * s:.3f},0);")
    o.append(f"\\rxy{{({pin[1] * s:.3f},0)}}{{{pin[2]}_x}}{{{pin[2]}_y}}")
    o.append(f"\\ry{{({rol[1] * s:.3f},0)}}{{{rol[2]}_y}}")
    o.append(f"\\node[above left] at ({pin[1] * s - 0.05:.3f},0.1) {{${pin[2]}$}};")
    o.append(f"\\node[above right] at ({rol[1] * s + 0.05:.3f},0.1) {{${rol[2]}$}};")
    arms = []
    for x0, x1, q, n in b.get("udl", []):
        xc = (x0 + x1) / 2; R = q * (x1 - x0)
        o.append(f"\\draw[force] ({xc * s:.3f},1.7) -- ({xc * s:.3f},0.06);")
        o.append(f"\\node[above] at ({xc * s:.3f},1.75) {{${fmt(R, 'kN')}$}};")
        arms.append(xc)
    for p in b.get("points", []):
        o.append(f"\\ldown{{({p[0] * s:.3f},0)}}{{{p[2]}}}")
        arms.append(p[0])
    arms.append(rol[1])
    o.append(f"\\refpt{{({pin[1] * s:.3f},0)}}")
    y = -2.3
    for a in sorted(set(arms)):
        if abs(a - pin[1]) < 1e-9:
            continue
        o.append(f"\\dimx{{{pin[1] * s:.3f}}}{{{a * s:.3f}}}{{{y:.2f}}}{{${fmt(abs(a - pin[1]), 'm')}$}}")
        y -= 0.75
    o += ["\\figcanvas{half}", "\\end{tikzpicture}"]
    return "\n".join(o)


def fbd_cut(b, xc, side="left", xlabel=None):
    """Freikörperbild eines Schnittteils. side='left': Teil 0..xc, sonst xc..L."""
    s = scale(b)
    L = b["L"]
    lo, hi = (0, xc) if side == "left" else (xc, L)
    o = ["\\begin{tikzpicture}"]
    arms = []
    for x0, x1, q, n in b.get("udl", []):
        a, c = max(x0, lo), min(x1, hi)
        if c - a < 1e-9:
            continue
        o.append(f"\\qghost{{{a * s:.3f}}}{{{c * s:.3f}}}{{0}}{{0.6}}")
        m = (a + c) / 2
        if side == "left" and abs(c - xc) < 1e-9:      # Teillast bis zum Schnitt
            lab = f"{n}\\,x" if abs(a) < 1e-9 else f"{n}\\,(x-{fmt(a)})"
        else:
            lab = fmt(q * (c - a), "kN")
        o.append(f"\\draw[force] ({m * s:.3f},1.7) -- ({m * s:.3f},0.06);")
        o.append(f"\\node[above] at ({m * s:.3f},1.75) {{${lab}$}};")
        arms.append((m, "x/2" if lab == f"{n}\\,x" else None))
    o.append(f"\\draw[beam] ({lo * s:.3f},0) -- ({hi * s:.3f},0);")
    for kind, x, n in b["supports"]:
        if lo - 1e-9 <= x <= hi + 1e-9:
            o.append(f"\\ry{{({x * s:.3f},0)}}{{{n}_y}}")
            o.append(f"\\node[above left] at ({x * s - 0.05:.3f},0.1) {{${n}$}};")
            arms.append((x, None))
    for p in b.get("points", []):
        if lo - 1e-9 <= p[0] <= hi + 1e-9:
            o.append(f"\\ldown{{({p[0] * s:.3f},0)}}{{{p[2]}}}")
            arms.append((p[0], None))
    o.append(("\\cutright" if side == "left" else "\\cutleft") + f"{{({xc * s:.3f},0)}}")
    y = -2.3
    ref = 0.0 if side == "left" else L
    for a, lab in sorted(set(arms), key=lambda t: abs(t[0] - ref)):
        if abs(a - ref) < 1e-9:
            continue
        l, r = sorted((ref, a))
        o.append(f"\\dimx{{{l * s:.3f}}}{{{r * s:.3f}}}{{{y:.2f}}}{{${lab or fmt(abs(a - ref), 'm')}$}}")
        y -= 0.75
    xlabel = xlabel or ("x" if side == "left" else "\\xi")
    l, r = sorted((ref, xc))
    o.append(f"\\dimx{{{l * s:.3f}}}{{{r * s:.3f}}}{{{y:.2f}}}{{${xlabel}$}}")
    o += ["\\figcanvas{half}", "\\end{tikzpicture}"]
    return "\n".join(o)


def diagrams(b, labels_M=None):
    """Balken (klein) + V-Linie + M-Linie, positive Werte nach oben, Werte an den Knickpunkten."""
    s = scale(b)
    L = b["L"]
    o = ["\\begin{tikzpicture}"]
    o.append(f"\\draw[beam] (0,0) -- ({L * s:.3f},0);")
    for kind, x, n in b["supports"]:
        o.append(("\\festlager" if kind == "pin" else "\\loslager") + f"{{({x * s:.3f},0)}}")
    o += _loads(b, s, values=False)
    bp = breakpoints(b)
    yV, yM = -3.6, -8.4
    x = np.linspace(0, L, 2001)
    x = np.unique(np.concatenate([x, np.array(bp), np.array(bp) - 1e-7, np.array(bp) + 1e-7]))
    x = x[(x >= 0) & (x <= L)]
    V, M = VM(b, x)
    V[0] = 0; V[-1] = 0  # Linie startet/endet auf der Achse
    hV, hM = 1.4 / max(1e-9, np.abs(V).max()), 2.0 / max(1e-9, np.abs(M).max())
    for xx in bp:
        o.append(f"\\draw[guide] ({xx * s:.3f},-0.9) -- ({xx * s:.3f},{yM - 2.2:.2f});")
    for y0, lab in ((yV, "V \\text{ in kN}"), (yM, "M \\text{ in kNm}")):
        o.append(f"\\draw[axisline] (-0.3,{y0}) -- ({L * s + 0.3:.3f},{y0});")
        o.append(f"\\node[left, align=right] at (-0.3,{y0}) {{${lab.split(' ')[0]}$\\\\in {lab.split('in ')[1].rstrip('}')}}};")
    pV = " -- ".join(f"({a * s:.3f},{yV + v * hV:.3f})" for a, v in zip(x, V))
    pM = " -- ".join(f"({a * s:.3f},{yM + m * hM:.3f})" for a, m in zip(x[::4], M[::4]))
    o.append(f"\\fill[lightaccent, opacity=0.7] (0,{yV}) -- {pV} -- ({L * s:.3f},{yV}) -- cycle;")
    o.append(f"\\draw[diagram] {pV};")
    o.append(f"\\fill[lightaccent, opacity=0.7] (0,{yM}) -- {pM} -- ({L * s:.3f},{yM}) -- cycle;")
    o.append(f"\\draw[diagram] {pM};")
    # Werte: V je Bereich am Anfang/Ende, M an den Knickpunkten und im Extremum
    regs = list(zip(bp, bp[1:]))
    ends = [(VM(b, np.array([a + 1e-7]))[0][0], VM(b, np.array([c - 1e-7]))[0][0]) for a, c in regs]
    for k, ((a, c), (va, vc)) in enumerate(zip(regs, ends)):
        if abs(va - vc) < 1e-4:  # konstant: ein Wert in der Mitte
            if k > 0 and abs(ends[k - 1][1] - va) < 1e-4:
                continue
            pos = "above" if va >= 0 else "below"
            o.append(f"\\node[{pos}] at ({(a + c) / 2 * s:.3f},{yV + va * hV:.3f}) {{${fmt(va)}$}};")
            continue
        for xx, v, anc, show in ((a, va, "west", not (k > 0 and abs(ends[k - 1][1] - va) < 1e-4)),
                                 (c, vc, "east", True)):
            if not show or abs(v) < 1e-9:
                continue
            anchor = f"south {anc}" if v >= 0 else f"north {anc}"
            o.append(f"\\node[anchor={anchor}] at ({xx * s:.3f},{yV + v * hV:.3f}) {{${fmt(v)}$}};")
    xm = np.linspace(0, L, 100001); _, Mm = VM(b, xm)
    pts = [(xx, VM(b, np.array([xx]))[1][0]) for xx in bp[1:-1]]
    i = np.argmax(np.abs(Mm))
    if all(abs(xm[i] - xx) > 0.05 for xx in bp):
        pts.append((xm[i], Mm[i]))
        o.append(f"\\draw[guide] ({xm[i] * s:.3f},{yV:.2f}) -- ({xm[i] * s:.3f},{yM + Mm[i] * hM:.3f});")
        o.append(f"\\node[below] at ({xm[i] * s:.3f},{yM - 0.05:.2f}) {{$x={fmt(xm[i], 'm')}$}};")
    xext = xm[i]
    for xx, m in pts:
        if abs(m) < 1e-9:
            continue
        pos = "above" if m >= 0 else "below"
        if abs(xx - xext) > 1e-6 and abs(xx - xext) < 0.8:   # neben dem Extremum: seitlich setzen
            side = "west" if xx > xext else "east"
            pos = f"anchor={'south' if m >= 0 else 'north'} {side}"
        o.append(f"\\node[{pos}] at ({xx * s:.3f},{yM + m * hM:.3f}) {{${fmt(m)}$}};")
    o += ["\\figcanvas{half}", "\\end{tikzpicture}"]
    return "\n".join(o)


def document(pictures):
    """pictures: Liste (png-name, tikz) -> vollständige .tex-Datei."""
    names = ", ".join(n for n, _ in pictures)
    body = "\n\n".join(f"%% PNG: {n}\n{t}" for n, t in pictures)
    return ("% Erzeugt von gen_figs.py – nicht von Hand ändern.\n"
            f"% png: {names}\n"
            "\\documentclass[tikz,12pt,border=0pt,multi=tikzpicture]{standalone}\n"
            "\\input{figstyle}\n\\begin{document}\n\n" + body + "\n\n\\end{document}\n")

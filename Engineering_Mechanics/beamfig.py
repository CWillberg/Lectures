"""Gerade Balken: Lagerkräfte, Schnittgrößen N, V, M, TikZ-Skizzen und Lösungsfolien (Markdown).

Balken als dict (Einheiten kN, m):
    dict(L=6, supports=[("pin", 0, "A"), ("roller", 6, "B")],   # oder [("fixed", 0, "A")]
         points=[(2, 6, "F_1")],          # (x, F, Name[, Winkel zur Balkenachse in Grad]); Kraft zeigt nach unten
                                          #   (schräg: nach unten rechts); ohne Winkel senkrecht
         udl=[(0, 3, 2, "q")])            # (x0, x1, q, Name), Linienlast nach unten

Konventionen (formal, in allen Seminaren gleich):
  - x nach rechts, Lasten/Lagerkräfte: y nach oben positiv, Momente gegen den Uhrzeigersinn positiv
  - Bereiche zwischen allen Lagern, Einzellasten und Rändern von Linienlasten; Bereich i hat die
    Koordinate x_i (0 <= x_i <= l_i) ab seinem linken Rand
  - freigeschnitten wird immer das LINKE Teil; am Schnittufer wirken N (nach rechts, Zug),
    V (nach unten) und M (gegen den Uhrzeigersinn) positiv
Alle Bilder: Fläche „half“ (figstyle).
"""
import math

import numpy as np
import sympy as sp

W_BEAM = 8.6  # cm, Zeichenlänge des Balkens


def fmt(v, unit=""):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s + (f"\\,\\text{{{unit}}}" if unit else "")


def scale(b):
    return min(1.5, W_BEAM / b["L"])


def _horiz(p):
    """Horizontale Einzellast: Winkel 0 (nach rechts) oder 180 (nach links)."""
    return len(p) > 3 and p[3] in (0, 180)


def _comp(p):
    """(F_x nach rechts, F_y nach UNTEN) einer Einzellast."""
    if _horiz(p):
        return (p[1] if p[3] == 0 else -p[1]), 0.0
    a = math.radians(p[3]) if len(p) > 3 else math.pi / 2
    return p[1] * math.cos(a), p[1] * math.sin(a)


def _fx_term(p):
    """Term der Einzellast in sum F_x (oder None)."""
    if _horiz(p):
        return ("+" if p[3] == 0 else "-", p[2])
    if len(p) > 3:
        return ("+", f"{p[2]}\\cos{p[3]}^\\circ")
    return None


def _fy_name(p):
    """Name der vertikalen Komponente (oder None bei horizontaler Last)."""
    if _horiz(p):
        return None
    return f"{p[2]}\\sin{p[3]}^\\circ" if len(p) > 3 else p[2]


# ---------------------------------------------------------------- Mechanik
def solve(b):
    """Lagerreaktionen als dict, z. B. {'A_x':.., 'A_y':.., 'B_y':..} oder {'A_x','A_y','M_A'}."""
    Fx = sum(_comp(p)[0] for p in b.get("points", []))
    Fy = sum(_comp(p)[1] for p in b.get("points", [])) + sum(q * (x1 - x0) for x0, x1, q, _ in b.get("udl", []))
    # Moment der Lasten um x=0 (gegen Uhrzeiger +): Last nach unten bei x -> -F x
    M0 = -sum(_comp(p)[1] * p[0] for p in b.get("points", [])) \
         - sum(q * (x1 - x0) * (x0 + x1) / 2 for x0, x1, q, _ in b.get("udl", []))
    sup = b["supports"]
    if len(sup) == 1 and sup[0][0] == "fixed":
        n, xa = sup[0][2], sup[0][1]
        # sum M_A = M_A + (M0 + Fy*xa) = 0   (Lasten um A statt um 0)
        return {f"{n}_x": -Fx, f"{n}_y": Fy, f"M_{n}": -(M0 + Fy * xa)}
    pin = next(s for s in sup if s[0] == "pin")
    rol = next(s for s in sup if s[0] == "roller")
    Mp = M0 + Fy * pin[1]                                # Lastmoment um den Festlagerpunkt
    Rr = -Mp / (rol[1] - pin[1])
    out = {f"{pin[2]}_x": -Fx, f"{pin[2]}_y": Fy - Rr, f"{rol[2]}_y": Rr}
    return dict(sorted(out.items(), key=lambda kv: (kv[0][0], kv[0])))


def NVM(b, x):
    """N, V, M am linken Teil bei globalem x (Array)."""
    r = solve(b)
    x = np.asarray(x, dtype=float)
    N = np.zeros_like(x); V = np.zeros_like(x); M = np.zeros_like(x)
    for kind, xs, n in b["supports"]:
        m = x > xs + 1e-12
        if f"{n}_x" in r:
            N -= r[f"{n}_x"] * m
        V += r[f"{n}_y"] * m; M += r[f"{n}_y"] * (x - xs) * m
        if kind == "fixed":
            M -= r[f"M_{n}"] * m
    for p in b.get("points", []):
        fx, fy = _comp(p); m = x > p[0] + 1e-9
        N -= fx * m; V -= fy * m; M -= fy * (x - p[0]) * m
    for x0, x1, q, _ in b.get("udl", []):
        l = np.clip(x - x0, 0, x1 - x0)
        V -= q * l; M -= q * l * (x - x0 - l / 2)
    return N, V, M


def VM(b, x):
    _, V, M = NVM(b, x)
    return V, M


def breakpoints(b):
    pts = {0.0, float(b["L"])}
    pts |= {float(s[1]) for s in b["supports"]}
    pts |= {float(p[0]) for p in b.get("points", [])}
    for x0, x1, *_ in b.get("udl", []):
        pts |= {float(x0), float(x1)}
    return sorted(pts)


def regions(b):
    bp = breakpoints(b)
    return list(zip(bp, bp[1:]))


def summary(b):
    r = solve(b)
    x = np.linspace(0, b["L"], 200001)
    N, V, M = NVM(b, x)
    i = int(np.argmax(np.abs(M)))
    parts = [f"{k} = {fmt(v)}" for k, v in r.items()]
    return ", ".join(parts) + f"; |M|max = {fmt(abs(M[i]))} kNm at x = {fmt(x[i])} m; max|N| = {fmt(np.abs(N).max())} kN"


# ---------------------------------------------------------------- TikZ-Bausteine
def _support(kind, xc, name):
    if kind == "pin":
        return f"\\festlager{{({xc:.3f},0)}}\n\\node[below left] at ({xc - 0.25:.3f},-0.6) {{${name}$}};"
    if kind == "roller":
        return f"\\loslager{{({xc:.3f},0)}}\n\\node[below right] at ({xc + 0.25:.3f},-0.8) {{${name}$}};"
    return f"\\einspannung{{({xc:.3f},0)}}\n\\node[below left] at ({xc - 0.1:.3f},-0.6) {{${name}$}};"


def _point_load(p, s, lab, on_q):
    x = p[0]
    length = 2.0 if on_q else 1.4
    o = []
    if _horiz(p):
        sg = -1 if p[3] == 180 else 1          # nach links: Pfeil beginnt am Balken; nach rechts: endet am Balken
        x0, x1 = (x * s - 0.08, x * s - 1.5) if sg < 0 else (x * s - 1.5, x * s - 0.08)
        o.append(f"\\draw[force] ({x0:.3f},0) -- ({x1:.3f},0);")
        o.append(f"\\node[above] at ({x * s - 0.8:.3f},0.05) {{${lab}$}};")
        return o
    if len(p) > 3:
        a = math.radians(p[3])
        tx, ty = x * s - length * math.cos(a), length * math.sin(a)
        o.append(f"\\draw[force] ({tx:.3f},{ty:.3f}) -- ({x * s - 0.04:.3f},0.04);")
        o.append(f"\\node[above left] at ({tx:.3f},{ty:.3f}) {{${lab}$}};")
        o.append(f"\\draw[dim] ({x * s - 0.9:.3f},0) arc (180:{180 - p[3]}:0.9);")
        am = math.radians(180 - p[3] / 2)
        o.append(f"\\node at ({x * s + 1.3 * math.cos(am):.3f},{1.3 * math.sin(am):.3f}) {{${p[3]}^\\circ$}};")
    else:
        o.append(f"\\draw[force] ({x * s:.3f},{length:.2f}) -- ({x * s:.3f},0.05);")
        o.append(f"\\node[above] at ({x * s:.3f},{length + 0.03:.2f}) {{${lab}$}};")
    return o


def _loads(b, s, values=True):
    out = []
    pts = [p[0] for p in b.get("points", [])]
    qh = 0.7
    for x0, x1, q, n in b.get("udl", []):
        out.append(f"\\qarrows{{{x0 * s:.3f}}}{{{x1 * s:.3f}}}{{0}}{{{qh}}}")
        cand = np.linspace(x0, x1, 41)
        dist = lambda c: min([abs(c - p) for p in pts] + [1e9])
        free = [c for c in cand if dist(c) >= 1.6]
        xl = (min(free, key=lambda c: abs(c - (x0 + x1) / 2)) if free else max(cand, key=dist))
        lab = f"{n}={fmt(q, 'kN/m')}" if values else n
        out.append(f"\\node[above] at ({xl * s:.3f},{qh + 0.02}) {{${lab}$}};")
    for p in b.get("points", []):
        lab = f"{p[2]}={fmt(p[1], 'kN')}" if values else p[2]
        on_q = any(x0 - 1e-9 <= p[0] <= x1 + 1e-9 for x0, x1, *_ in b.get("udl", []))
        out += _point_load(p, s, lab, on_q)
    return out


def problem(b, dims=True, coords=True):
    """Aufgabenskizze: Balken, Lager, Lasten mit Werten, Maßkette, Bereichskoordinaten x_i."""
    s = scale(b)
    o = ["\\begin{tikzpicture}"]
    o.append(f"\\draw[beam] (0,0) -- ({b['L'] * s:.3f},0);")
    for kind, x, n in b["supports"]:
        o.append(_support(kind, x * s, n))
    o += _loads(b, s)
    bp = breakpoints(b)
    if dims:
        y = -1.7
        for a, c in zip(bp, bp[1:]):
            o.append(f"\\dimx{{{a * s:.3f}}}{{{c * s:.3f}}}{{{y}}}{{${fmt(c - a, 'm')}$}}")
        for xx in bp:
            o.append(f"\\draw[guide] ({xx * s:.3f},-0.95) -- ({xx * s:.3f},{y - 0.15});")
    if coords:
        y = -3.0
        for i, (a, c) in enumerate(zip(bp, bp[1:]), 1):
            ln = min(1.3, 0.6 * (c - a) * s)
            o.append(f"\\draw[mainblue, line width=0.6pt] ({a * s:.3f},{y + 0.15}) -- ({a * s:.3f},{y - 0.15});")
            o.append(f"\\draw[-{{Stealth[length=2mm]}}, mainblue, line width=0.9pt] ({a * s:.3f},{y}) -- "
                     f"({a * s + ln:.3f},{y}) node[right] {{$x_{i}$}};")
    o += ["\\figcanvas{half}", "\\end{tikzpicture}"]
    return "\n".join(o)


def _reactions_tikz(b, s, upto=None):
    """Lagerreaktionen (als Unbekannte gezeichnet) aller Lager links von upto."""
    o = []
    for kind, x, n in b["supports"]:
        if upto is not None and x > upto - 1e-9:
            continue
        p = f"({x * s:.3f},0)"
        if kind in ("pin", "fixed"):
            o.append(f"\\rxy{{{p}}}{{{n}_x}}{{{n}_y}}")
        else:
            o.append(f"\\ry{{{p}}}{{{n}_y}}")
        if kind == "fixed":
            o.append(f"\\draw[moment] ($({x * s:.3f},0)+(15:0.65)$) arc (15:165:0.65); "
                     f"\\node[above] at ({x * s:.3f},0.68) {{$M_{n}$}};")
            o.append(f"\\node[below right] at ({x * s + 0.05:.3f},-0.05) {{${n}$}};")
        else:
            o.append(f"\\node[above left] at ({x * s - 0.05:.3f},0.1) {{${n}$}};")
    return o


def fbd_whole(b):
    """Freikörperbild ganzer Balken: Lagerreaktionen, Linienlasten als Resultierende, Hebelarme ab dem Bezugspunkt."""
    s = scale(b)
    ref = next(x for x in b["supports"] if x[0] in ("pin", "fixed"))
    o = ["\\begin{tikzpicture}"]
    for x0, x1, q, n in b.get("udl", []):
        o.append(f"\\qghost{{{x0 * s:.3f}}}{{{x1 * s:.3f}}}{{0}}{{0.6}}")
    o.append(f"\\draw[beam] (0,0) -- ({b['L'] * s:.3f},0);")
    o += _reactions_tikz(b, s)
    arms = []
    for x0, x1, q, n in b.get("udl", []):
        xc = (x0 + x1) / 2
        o.append(f"\\draw[force] ({xc * s:.3f},1.7) -- ({xc * s:.3f},0.06);")
        o.append(f"\\node[above] at ({xc * s:.3f},1.75) {{${n}\\cdot{fmt(x1 - x0)}\\,\\text{{m}}$}};")
        arms.append(xc)
    for p in b.get("points", []):
        on_q = any(x0 - 1e-9 <= p[0] <= x1 + 1e-9 for x0, x1, *_ in b.get("udl", []))
        o += _point_load(p, s, p[2], on_q)
        arms.append(p[0])
    for kind, x, n in b["supports"]:
        if kind == "roller":
            arms.append(x)
    o.append(f"\\refpt{{({ref[1] * s:.3f},0)}}")
    y = -2.3
    for a in sorted(set(round(v, 6) for v in arms), key=lambda v: abs(v - ref[1])):
        if abs(a - ref[1]) < 1e-9:
            continue
        l, r = sorted((ref[1], a))
        o.append(f"\\dimx{{{l * s:.3f}}}{{{r * s:.3f}}}{{{y:.2f}}}{{${fmt(abs(a - ref[1]), 'm')}$}}")
        y -= 0.75
    o += ["\\figcanvas{half}", "\\end{tikzpicture}"]
    return "\n".join(o)


def fbd_region(b, i):
    """Freikörperbild des linken Teils für einen Schnitt im Bereich i (1-basiert)."""
    s = scale(b)
    a, c = regions(b)[i - 1]
    X = a + 0.55 * (c - a)
    o = ["\\begin{tikzpicture}"]
    for x0, x1, q, n in b.get("udl", []):
        if x0 >= X:
            continue
        e = min(x1, X)
        o.append(f"\\qghost{{{x0 * s:.3f}}}{{{e * s:.3f}}}{{0}}{{0.6}}")
        m = (x0 + e) / 2
        if x1 > a + 1e-9:   # Linienlast reicht in den Bereich
            d = a - x0
            lab = f"{n}\\,x_{i}" if d < 1e-9 else f"{n}\\,({fmt(d)}+x_{i})"
        else:
            lab = f"{n}\\cdot{fmt(x1 - x0)}\\,\\text{{m}}"
        o.append(f"\\draw[force] ({m * s:.3f},1.7) -- ({m * s:.3f},0.06);")
        o.append(f"\\node[above] at ({m * s:.3f},1.75) {{${lab}$}};")
    o.append(f"\\draw[beam] (0,0) -- ({X * s:.3f},0);")
    o += _reactions_tikz(b, s, upto=X)
    for p in b.get("points", []):
        if p[0] < X:
            on_q = any(x0 - 1e-9 <= p[0] <= x1 + 1e-9 for x0, x1, *_ in b.get("udl", []))
            o += _point_load(p, s, p[2], on_q)
    # Schnittufer: N nach rechts, V nach unten, M gegen den Uhrzeigersinn
    Xs = X * s
    o.append(f"\\draw[cut] ({Xs:.3f},-0.9) -- ({Xs:.3f},0.9);")
    o.append(f"\\draw[force] ({Xs + 0.1:.3f},0) -- ({Xs + 1.4:.3f},0); \\node[right] at ({Xs + 1.4:.3f},0) {{$N$}};")
    o.append(f"\\draw[force] ({Xs + 0.15:.3f},1.1) -- ({Xs + 0.15:.3f},0.1); \\node[right] at ({Xs + 0.2:.3f},1.0) {{$V$}};")
    o.append(f"\\draw[moment] ($({Xs:.3f},0)+(-60:0.8)$) arc (-60:55:0.8); \\node[right] at ({Xs + 0.55:.3f},-0.75) {{$M$}};")
    # Maßkette: alle Punkte links des Bereichsanfangs, dann x_i
    bp = [v for v in breakpoints(b) if v <= a + 1e-9]
    y = -2.4
    for u, v in zip(bp, bp[1:]):
        o.append(f"\\dimx{{{u * s:.3f}}}{{{v * s:.3f}}}{{{y}}}{{${fmt(v - u, 'm')}$}}")
    o.append(f"\\dimx{{{a * s:.3f}}}{{{Xs:.3f}}}{{{y}}}{{$x_{i}$}}")
    for v in bp + [X]:
        o.append(f"\\draw[guide] ({v * s:.3f},-0.2) -- ({v * s:.3f},{y - 0.15});")
    o += ["\\figcanvas{half}", "\\end{tikzpicture}"]
    return "\n".join(o)


def diagrams(b):
    """Balken (klein) + N-, V- und M-Linie (positive Werte nach oben), Werte an den Bereichsgrenzen."""
    s = scale(b)
    L = b["L"]
    o = ["\\begin{tikzpicture}"]
    o.append(f"\\draw[beam] (0,0) -- ({L * s:.3f},0);")
    for kind, x, n in b["supports"]:
        o.append({"pin": "\\festlager", "roller": "\\loslager", "fixed": "\\einspannung"}[kind] + f"{{({x * s:.3f},0)}}")
    o += _loads(b, s, values=False)
    bp = breakpoints(b)
    yN, yV, yM = -2.5, -5.3, -8.9
    x = np.linspace(0, L, 2001)
    x = np.unique(np.concatenate([x, np.array(bp), np.array(bp) - 1e-7, np.array(bp) + 1e-7]))
    x = x[(x >= 0) & (x <= L)]
    N, V, M = NVM(b, x)
    N[0] = N[-1] = 0; V[0] = V[-1] = 0
    hN = 0.8 / max(1e-9, np.abs(N).max()) if np.abs(N).max() > 1e-9 else 0
    hV = 1.2 / max(1e-9, np.abs(V).max())
    hM = 1.7 / max(1e-9, np.abs(M).max())
    for xx in bp:
        o.append(f"\\draw[guide] ({xx * s:.3f},-0.9) -- ({xx * s:.3f},{yM - 1.9:.2f});")
    for y0, sym, unit in ((yN, "N", "kN"), (yV, "V", "kN"), (yM, "M", "kNm")):
        o.append(f"\\draw[axisline] (-0.3,{y0}) -- ({L * s + 0.3:.3f},{y0});")
        o.append(f"\\node[left, align=right] at (-0.3,{y0}) {{${sym}$\\\\in {unit}}};")

    def curve(vals, y0, h, step=1):
        pts = " -- ".join(f"({a * s:.3f},{y0 + v * h:.3f})" for a, v in zip(x[::step], vals[::step]))
        return (f"\\fill[lightaccent, opacity=0.7] (0,{y0}) -- {pts} -- ({L * s:.3f},{y0}) -- cycle;\n"
                f"\\draw[diagram] {pts};")

    if hN:
        o.append(curve(N, yN, hN))
    else:
        o.append(f"\\draw[diagram] (0,{yN}) -- ({L * s:.3f},{yN}); \\node[above] at ({L * s / 2:.3f},{yN}) {{$N = 0$}};")
    o.append(curve(V, yV, hV))
    o.append(curve(M, yM, hM, step=4))

    regs = regions(b)

    def label_piecewise(fun, y0, h):
        ends = [(fun(np.array([a + 1e-7]))[0], fun(np.array([c - 1e-7]))[0]) for a, c in regs]
        for k, ((a, c), (va, vc)) in enumerate(zip(regs, ends)):
            prev = ends[k - 1][1] if k > 0 else None
            if abs(va - vc) < 1e-4:
                if (prev is not None and abs(prev - va) < 1e-4) or abs(va) < 1e-4:
                    continue
                o.append(f"\\node[{'above' if va >= 0 else 'below'}] at ({(a + c) / 2 * s:.3f},{y0 + va * h:.3f}) {{${fmt(va)}$}};")
                continue
            for xx, v, anc, show in ((a, va, "west", prev is None or abs(prev - va) >= 1e-4), (c, vc, "east", True)):
                if show and abs(v) >= 1e-4:
                    o.append(f"\\node[anchor={'south' if v >= 0 else 'north'} {anc}] at ({xx * s:.3f},{y0 + v * h:.3f}) {{${fmt(v)}$}};")

    if hN:
        label_piecewise(lambda z: NVM(b, z)[0], yN, hN)
    label_piecewise(lambda z: NVM(b, z)[1], yV, hV)
    # M: Werte an inneren Bereichsgrenzen, an den Enden (falls != 0) und in Extrema (V = 0 im Bereich)
    xm = np.linspace(0, L, 100001); _, Vm, Mm = NVM(b, xm)
    pts = [(xx, NVM(b, np.array([min(max(xx, 1e-9), L - 1e-9)]))[2][0]) for xx in bp]
    ext = []
    for k in np.where((Vm[:-1] * Vm[1:] <= 0) & ((Vm[:-1] != 0) | (Vm[1:] != 0)))[0]:
        if all(abs(xm[k] - xx) > 0.05 for xx in bp) and abs(Vm[k] - Vm[k + 1]) < 0.01 * max(1, np.abs(Vm).max()):
            if not ext or abs(xm[k] - xm[ext[-1]]) > 0.05:
                ext.append(k if abs(Vm[k]) <= abs(Vm[k + 1]) else k + 1)
    for k in ext:
        pts.append((xm[k], Mm[k]))
        o.append(f"\\draw[guide] ({xm[k] * s:.3f},{yV:.2f}) -- ({xm[k] * s:.3f},{yM + Mm[k] * hM:.3f});")
        o.append(f"\\node[{'below' if Mm[k] >= 0 else 'above'}] at ({xm[k] * s:.3f},{yM:.2f}) {{$x={fmt(xm[k], 'm')}$}};")
    xext = [xm[k] for k in ext]
    for xx, m in pts:
        if abs(m) < 1e-6:
            continue
        pos = "above" if m >= 0 else "below"
        near = [e for e in xext if 1e-6 < abs(xx - e) < 0.8]
        if near:
            pos = f"anchor={'south' if m >= 0 else 'north'} {'west' if xx > near[0] else 'east'}"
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


# ---------------------------------------------------------------- Lösungsfolien (Markdown)
def _num(v):
    return fmt(v)


def _poly(expr, var):
    """sympy-Polynom in var -> LaTeX mit Dezimalzahlen, absteigend sortiert nach Ordnung aufsteigend."""
    p = sp.Poly(sp.expand(expr), var)
    terms = []
    for (k,), c in sorted(p.terms(), key=lambda t: t[0][0]):
        c = float(c)
        if abs(c) < 1e-9:
            continue
        mag = fmt(abs(c))
        v = "" if k == 0 else (var.name if k == 1 else f"{var.name}^{k}")
        v = v.replace("x", "x_") if v else v
        coef = mag if (k == 0 or mag != "1") else ""
        t = f"{coef}\\,{v}" if coef and v else (coef or v)
        terms.append(("-" if c < 0 else "+", t))
    if not terms:
        return "0"
    out = ("-" if terms[0][0] == "-" else "") + terms[0][1]
    for sg, t in terms[1:]:
        out += f" {sg} {t}"
    return out


def _unit(p, u):
    """Polynom mit Einheit: mehrgliedrig in Klammern."""
    return (f"({p})" if (" + " in p or " - " in p) else p) + f"\\ \\text{{{u}}}"


def _arm(d, i):
    """Hebelarm (d + x_i) als LaTeX, d in m."""
    return f"x_{i}" if d < 1e-9 else f"({fmt(d)} + x_{i})"


# ---------------------------------------------------------------- Folien-Generator
def _plain_len(t):
    import re
    t = re.sub(r"\\(cdot|sin|cos|frac|quad|qquad|text|circ|left|right|,)", "", t)
    return len(re.sub(r"[{}\\^_ ]", "", t))


def eq2(name, terms, result, single_ok=False):
    """Gleichung 'name = terms = 0' -> Ergebnis; lange Summen zweizeilig, kurze ggf. einzeilig."""
    def join(ts, first=True):
        s = ""
        for k, (sg, t) in enumerate(ts):
            s += (("-" if sg == "-" else "") + t) if (k == 0 and first) else f" {sg} {t}"
        return s
    body = join(terms)
    if single_ok and _plain_len(name + body + result) < 34:
        return f"$${name} = {body} = 0 \;\\Rightarrow\; {result}$$"
    if _plain_len(body) > 17 and len(terms) > 2:
        k = (len(terms) + 1) // 2
        l1, l2 = join(terms[:k]), join(terms[k:], first=False)
        return (f"$$\\begin{{aligned}}\n& {name} = {l1} \\\\\n&\\qquad {l2} = 0 \\\\\n"
                f"&\\quad \\Rightarrow\\ {result}\n\\end{{aligned}}$$")
    return f"$$\\begin{{aligned}}\n& {name} = {body} = 0 \\\\\n&\\quad \\Rightarrow\\ {result}\n\\end{{aligned}}$$"


def reaction_terms(b):
    """[(name, terms, result)] für Fx, M, Fy am ganzen Balken."""
    r = solve(b)
    sup = b["supports"]
    ref = next(x for x in sup if x[0] in ("pin", "fixed"))
    n0, x0 = ref[2], ref[1]
    pts, udl = b.get("points", []), b.get("udl", [])
    fx = [("+", f"{n0}_x")] + [_fx_term(p) for p in pts if _fx_term(p)]
    mt = [("+", f"M_{n0}")] if ref[0] == "fixed" else []
    for kind, x, n in sup:
        if kind == "roller":
            d = x - x0
            mt.append(("+" if d > 0 else "-", f"{n}_y\\cdot{fmt(abs(d))}"))
    for p in pts:
        d = p[0] - x0
        if abs(d) > 1e-9 and _fy_name(p):
            fy = _fy_name(p)
            mt.append(("-" if d > 0 else "+", f"{fy}\\cdot{fmt(abs(d))}"))
    for u0, u1, q, n in udl:
        d = (u0 + u1) / 2 - x0
        mt.append(("-" if d > 0 else "+", f"{n}\\cdot{fmt(u1 - u0)}\\cdot{fmt(abs(d))}"))
    unk = f"M_{n0}" if ref[0] == "fixed" else next(f"{n}_y" for k, x, n in sup if k == "roller")
    fyt = [("+", f"{n}_y") for k, x, n in sup]
    fyt += [("-", _fy_name(p)) for p in pts if _fy_name(p)]
    fyt += [("-", f"{n}\\cdot{fmt(u1 - u0)}") for u0, u1, q, n in udl]
    last = n0 + "_y" if unk != n0 + "_y" else next(f"{n}_y" for k, x, n in sup if f"{n}_y" != unk)
    return [("\\sum F_x", fx, f"{n0}_x = {fmt(r[n0 + '_x'], 'kN')}"),
            (f"\\sum M_{n0}", mt, f"{unk} = {fmt(r[unk], 'kNm' if unk.startswith('M') else 'kN')}"),
            ("\\sum F_y", fyt, f"{last} = {fmt(r[last], 'kN')}")]


def region_terms(b, i):
    """[(name, terms, result)] für Fx, Fy, M_S am linken Teil im Bereich i, dazu Randwerte und Polynome."""
    r = solve(b)
    a, c = regions(b)[i - 1]
    xi = sp.Symbol(f"x{i}")
    fx, fy, mt = [], [], []
    Nx = Vy = Ms = 0
    for kind, xs, n in b["supports"]:
        if xs > a + 1e-9:
            continue
        if f"{n}_x" in r:
            fx.append(("+", f"{n}_x")); Nx += r[f"{n}_x"]
        fy.append(("+", f"{n}_y")); Vy += r[f"{n}_y"]
        mt.append(("-", f"{n}_y\\,{_arm(a - xs, i)}")); Ms += -r[f"{n}_y"] * (a - xs + xi)
        if kind == "fixed":
            mt.append(("+", f"M_{n}")); Ms += r[f"M_{n}"]
    for p in b.get("points", []):
        if p[0] > a + 1e-9:
            continue
        cx, cy = _comp(p)
        if _fx_term(p):
            fx.append(_fx_term(p)); Nx += cx
        nm = _fy_name(p)
        if nm:
            fy.append(("-", nm)); Vy -= cy
            mt.append(("+", f"{nm}\\,{_arm(a - p[0], i)}")); Ms += cy * (a - p[0] + xi)
    for u0, u1, q, n in b.get("udl", []):
        if u0 >= c - 1e-9:
            continue
        if u1 <= a + 1e-9:
            l = u1 - u0; d = a - (u0 + u1) / 2
            fy.append(("-", f"{n}\\cdot{fmt(l)}")); Vy -= q * l
            mt.append(("+", f"{n}\\cdot{fmt(l)}\\,{_arm(d, i)}")); Ms += q * l * (d + xi)
        else:
            d = a - u0
            fy.append(("-", f"{n}\\,x_{i}" if d < 1e-9 else f"{n}\\,({fmt(d)} + x_{i})")); Vy -= q * (d + xi)
            sq = f"x_{i}^2" if d < 1e-9 else f"({fmt(d)} + x_{i})^2"
            mt.append(("+", f"{n}\\,\\frac{{{sq}}}{{2}}")); Ms += q * (d + xi) ** 2 / 2
    N, V, M = -Nx, sp.expand(Vy), sp.expand(-Ms)
    eqs = [("\\sum F_x", fx + [("+", "N")], f"N = {fmt(float(N), 'kN')}"),
           ("\\sum F_y", fy + [("-", "V")], f"V(x_{i}) = {_unit(_poly(V, xi), 'kN')}"),
           ("\\sum M_S", mt + [("+", "M")], f"M(x_{i}) = {_unit(_poly(M, xi), 'kNm')}")]
    l = c - a
    Mv = lambda t: float(sp.sympify(M).subs(xi, t))
    return eqs, l, (Mv(0), Mv(l))


def solution_slides(b, num, fig, notes=()):
    """Markdown aller Lösungsfolien einer Aufgabe. fig: Präfix der PNGs (…_fbd, …_cut{i}, …_nvm)."""
    out = []
    eqs = reaction_terms(b)
    body = "\n\n".join(eq2(n, t, r, single_ok=(k == 0)) for k, (n, t, r) in enumerate(eqs))
    out.append(f"## Solution {num} - support reactions\n\n![bg right fit](./assets/{fig}_fbd.png)\n\n"
               f"Whole beam (forces in kN, lengths in m):\n\n{body}\n")
    for i in range(1, len(regions(b)) + 1):
        eqs, l, (m0, ml) = region_terms(b, i)
        body = "\n\n".join(eq2(n, t, r, single_ok=(k == 0)) for k, (n, t, r) in enumerate(eqs))
        out.append(f"## Solution {num} - region {i}\n\n![bg right fit](./assets/{fig}_cut{i}.png)\n\n"
                   f"$0 \\le x_{i} \\le {fmt(l)}\\ \\text{{m}}$, left part, $S$ = cut point:\n\n{body}\n\n"
                   f"$M(0) = {fmt(m0)}\\ \\text{{kNm}}$, $\\ M({fmt(l)}) = {fmt(ml)}\\ \\text{{kNm}}$\n")
    # Diagramme
    xm = np.linspace(0, b["L"], 200001); N, V, M = NVM(b, xm)
    k = int(np.argmax(np.abs(M)))
    lines = []
    if np.abs(N).max() < 1e-6:
        lines.append("- $N = 0$ everywhere - no force along the beam axis")
    else:
        lines.append(f"- $N$ is constant per region, largest value $|N| = {fmt(np.abs(N).max())}\\ \\text{{kN}}$")
    zero = [xm[j] for j in np.where((V[:-1] * V[1:] <= 0))[0] if all(abs(xm[j] - p) > 0.05 for p in breakpoints(b))]
    if zero:
        lines.append(f"- $V = 0$ inside a region at $x = {fmt(zero[0])}\\ \\text{{m}}$ → extremum of $M$")
    lines.append(f"- $|M|_{{max}} = {fmt(abs(M[k]))}\\ \\text{{kNm}}$ at $x = {fmt(xm[k])}\\ \\text{{m}}$")
    lines += [f"- {t}" for t in notes] or ["- jumps in $V$ at every point load and support, kinks in $M$"]
    out.append(f"## Solution {num} - diagrams\n\n![bg right fit](./assets/{fig}_nvm.png)\n\n" + "\n".join(lines) + "\n")
    return "\n---\n\n".join(out)


def figures(b, fig):
    """Alle Bilder einer Aufgabe: Aufgabe, FKB ganz, FKB je Bereich, N-V-M-Linien."""
    pics = [(f"{fig}_problem", problem(b)), (f"{fig}_fbd", fbd_whole(b))]
    pics += [(f"{fig}_cut{i}", fbd_region(b, i)) for i in range(1, len(regions(b)) + 1)]
    pics.append((f"{fig}_nvm", diagrams(b)))
    return pics

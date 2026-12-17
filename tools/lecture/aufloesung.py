#!/usr/bin/env python3
"""Bildschärfe aller Foliensätze prüfen (wie verpixelt erscheint ein Bild auf der Folie?).

Für jedes Rasterbild:
  angezeigt   Breite in px auf der 1280x720-Folie (aus Marp-Syntax: bg, bg right:NN%, fit, NN%, w:, h:, vertical, <img>)
  echt        "effektive" Breite: Dateibreite geteilt durch einen Hochskalierungsfaktor, der aus dem Bildinhalt
              geschätzt wird (ein aus 400 px auf 1600 px vergrößertes Bild zählt als 400 px)
  Faktor      angezeigt / echt  (> 1: Bild wird auf der Folie vergrößert -> unscharf/verpixelt)
  Typ         Diagramm/Skizze (viel Weiß, wenige Farben -> Kandidat für TikZ/matplotlib) oder Foto

Bewertung (Faktor): <= 1 scharf · 1-1.5 leicht unscharf · 1.5-2.5 verpixelt · > 2.5 stark verpixelt.
Auf einem Full-HD-Beamer wirkt alles noch 1,5-mal stärker vergrößert.

Aufruf: aufloesung.py [<Reihe> ...] [--md DATEI]   (ohne Reihe: alle Foliensätze im Repo)
"""
import re
import sys
import urllib.parse
from pathlib import Path

from PIL import Image, ImageChops, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
SW, SH = 1280, 720            # Foliengröße (Marp-Standard)
CONTENT_W = 1280 - 2 * 70     # nutzbare Breite für Inline-Bilder (ungefähr)
RASTER = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"}
SKIP = re.compile(r"(assets/QR/|ORCID|quickchart\.io|logo|whitespace\.png)", re.I)


def slides(text):
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    return re.split(r"\n---\s*\n", body)


def _pct(img, mask, q=0.9):
    h = img.histogram(mask=mask)
    n, c = sum(h), 0
    if n == 0:
        return 0
    for i, v in enumerate(h):
        c += v
        if c >= n * q:
            return i
    return 255


def upscale_factor(im):
    """Geschätzter Faktor, um den die Datei bereits hochskaliert ist (1 = echte Auflösung).
    Idee: Ein um k vergrößertes Bild ändert sich kaum, wenn man es um k verkleinert und wieder
    vergrößert. Gemessen wird nur an Kantenpixeln (90-%-Perzentil der Abweichung), damit weiße
    Flächen nicht zählen. k gilt als 'schon hochskaliert', wenn die Abweichung absolut klein (< 20)
    und klein gegenüber starker Verkleinerung ist (< 35 % des Maximums)."""
    g = im.convert("L")
    scale = 1.0
    if g.width > 1600:  # Rechenzeit begrenzen
        scale = g.width / 1600
        g = g.resize((1600, max(1, int(g.height / scale))), Image.BICUBIC)
    mask = g.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 12 else 0)
    prof = []
    for k in (1.5, 2, 3, 4, 6, 8):
        w, h = int(g.width / k), int(g.height / k)
        if w < 24 or h < 24:
            break
        back = g.resize((w, h), Image.LANCZOS).resize(g.size, Image.BICUBIC)
        prof.append((k, _pct(ImageChops.difference(g, back), mask)))
    ref = max((v for _, v in prof), default=255)
    best = 1.0
    for k, v in prof:
        if k > 6 or v >= 20 or v >= 0.35 * ref:
            break
        best = k
    # bei großen Dateien wurde die 1600-px-Fassung gemessen: echte Breite = 1600 / best
    return best * scale


def kind(im):
    t = im.convert("RGB").resize((160, max(1, int(160 * im.height / im.width))))
    px = list(t.getdata())
    white = sum(1 for r, g, b in px if r > 235 and g > 235 and b > 235) / len(px)
    colors = len({(r >> 4, g >> 4, b >> 4) for r, g, b in px})
    if white > 0.4 and colors < 400:
        return "Diagramm/Skizze"
    if white > 0.1 and colors < 40:
        return "prüfen"          # wenige Grautöne: Skizze mit Hintergrund oder Schliffbild
    return "Foto/Bild"


def displayed_width(alt, iw, ih, slide_bgs, idx_in_group):
    a = alt.lower()
    if re.search(r"\bbg\b", a):
        # Bereich: ganze Folie oder linke/rechte Spalte
        cw, ch = SW, SH
        m = re.search(r"\b(left|right)(?::(\d+)%)?", a)
        if m:
            cw = SW * (int(m.group(2)) if m.group(2) else 50) / 100
        n, vertical = slide_bgs
        if n > 1:
            if vertical:
                ch = ch / n
            else:
                cw = cw / n
        pct = re.search(r"(?<![:\d])(\d+(?:\.\d+)?)%", re.sub(r"(left|right):\d+%", "", a))
        if pct:
            return cw * float(pct.group(1)) / 100
        if "fit" in a or "contain" in a:
            return iw * min(cw / iw, ch / ih)
        if re.search(r"\bauto\b", a):
            return iw
        return iw * max(cw / iw, ch / ih)  # cover (Standard)
    m = re.search(r"(?:w|width):\s*(\d+)", a)
    if m:
        return float(m.group(1))
    m = re.search(r"(?:h|height):\s*(\d+)", a)
    if m:
        return float(m.group(1)) * iw / ih
    return min(iw, CONTENT_W)


TYP = {"Diagramm/Skizze": "**TikZ?**", "prüfen": "prüfen", "Foto/Bild": "Foto"}

IMG_MD = re.compile(r"!\[([^\]]*)\]\(([^)]+?)\)")
IMG_HTML = re.compile(r"<img\b([^>]*)>", re.I)


def images_in(slide):
    out = []
    for m in IMG_MD.finditer(slide):
        out.append((m.group(1), m.group(2).strip().split(" ")[0]))
    for m in IMG_HTML.finditer(slide):
        attrs = m.group(1)
        src = re.search(r'src\s*=\s*"([^"]+)"', attrs)
        if not src:
            continue
        w = re.search(r'width\s*[:=]\s*"?(\d+)px', attrs) or re.search(r'width="(\d+)"', attrs)
        h = re.search(r'height\s*[:=]\s*"?(\d+)px', attrs)
        alt = (f"w:{w.group(1)}" if w else "") + (f" h:{h.group(1)}" if h and not w else "")
        out.append((alt, src.group(1)))
    return out


def check_deck(index):
    rows = []
    text = index.read_text(encoding="utf-8", errors="replace")
    for n, s in enumerate(slides(text), start=1):
        imgs = [(a, src) for a, src in images_in(s) if not SKIP.search(src) and not SKIP.search(a)]
        bgs = [a for a, _ in imgs if re.search(r"\bbg\b", a.lower())]
        groups = {}
        for a in bgs:
            side = "r" if "right" in a.lower() else "l" if "left" in a.lower() else "c"
            groups.setdefault(side, []).append(a)
        for alt, src in imgs:
            if src.startswith("http"):
                rows.append(dict(folie=n, bild=src, status="extern (nicht geprüft)"))
                continue
            p = (index.parent / urllib.parse.unquote(src)).resolve()
            if p.suffix.lower() not in RASTER:
                continue
            if not p.exists():
                rows.append(dict(folie=n, bild=src, status="fehlt"))
                continue
            try:
                im = Image.open(p)
                im.load()
            except Exception as e:  # noqa
                rows.append(dict(folie=n, bild=src, status=f"nicht lesbar ({e.__class__.__name__})"))
                continue
            iw, ih = im.size
            side = "r" if "right" in alt.lower() else "l" if "left" in alt.lower() else "c"
            grp = groups.get(side, [])
            vertical = any("vertical" in g.lower() for g in grp)
            disp = displayed_width(alt, iw, ih, (len(grp), vertical), 0)
            k = upscale_factor(im)
            eff = iw / k
            rows.append(dict(folie=n, bild=src, datei=p, px=f"{iw}x{ih}", eff=int(eff),
                             disp=int(disp), faktor=disp / eff, typ=kind(im), status="ok"))
    return rows


def rating(f):
    if f <= 1.0:
        return "scharf"
    if f <= 1.5:
        return "leicht unscharf"
    if f <= 2.5:
        return "verpixelt"
    return "stark verpixelt"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    md = sys.argv[sys.argv.index("--md") + 1] if "--md" in sys.argv else None
    if md in args:
        args.remove(md)
    decks = []
    for idx in sorted(ROOT.rglob("index.md")):
        rel = idx.relative_to(ROOT)
        if rel.parts[0] in {"node_modules", "tools", ".git", "public", "tmp"} or len(rel.parts) < 2:
            continue
        if args and rel.parts[0] not in args:
            continue
        decks.append(idx)
    allrows = []
    for d in decks:
        for r in check_deck(d):
            r["deck"] = str(d.parent.relative_to(ROOT))
            allrows.append(r)
    ok = [r for r in allrows if r["status"] == "ok"]
    bad = sorted([r for r in ok if r["faktor"] > 1.0], key=lambda r: (r["deck"], -r["faktor"]))
    other = [r for r in allrows if r["status"] != "ok"]

    lines = ["# Bildauflösung aller Foliensätze", "",
             f"Erzeugt mit `tools/lecture/aufloesung.py`. Geprüft: {len(decks)} Foliensätze, "
             f"{len(ok)} Rasterbilder (SVG, QR-Codes, ORCID-Logos ausgenommen).", "",
             "**Faktor** = angezeigte Breite auf der 1280-px-Folie / echte Bildbreite (bei hochskalierten Dateien "
             "die geschätzte Ursprungsbreite). Über 1 wird das Bild vergrößert: "
             "1–1,5 leicht unscharf · 1,5–2,5 verpixelt · über 2,5 stark verpixelt. "
             "Auf einem Full-HD-Beamer ist alles 1,5-mal stärker vergrößert.", "",
             "**TikZ?** = Diagramm/Skizze (viel Weiß) – neu zeichnen mit TikZ/matplotlib. **prüfen** = wenige Grautöne, Skizze mit Hintergrund oder Schliffbild – von Hand entscheiden. **Foto** = höher aufgelöste Quelle suchen.", ""]
    cnt = {}
    for r in bad:
        cnt[rating(r["faktor"])] = cnt.get(rating(r["faktor"]), 0) + 1
    lines += ["## Übersicht", "", "| Bewertung | Anzahl | davon Diagramm/Skizze |", "|---|---|---|"]
    for lab in ("stark verpixelt", "verpixelt", "leicht unscharf"):
        n = cnt.get(lab, 0)
        nd = sum(1 for r in bad if rating(r["faktor"]) == lab and r["typ"].startswith("Diagramm"))
        lines.append(f"| {lab} | {n} | {nd} |")
    lines += ["", "### Nach Reihe (verpixelt + stark verpixelt)", "", "| Reihe | Bilder | davon Diagramm/Skizze |", "|---|---|---|"]
    series = {}
    for r in bad:
        if r["faktor"] > 1.5:
            s = r["deck"].split("/")[0]
            a, b = series.get(s, (0, 0))
            series[s] = (a + 1, b + (1 if r["typ"].startswith("Diagramm") else 0))
    for s, (a, b) in sorted(series.items(), key=lambda x: -x[1][0]):
        lines.append(f"| {s} | {a} | {b} |")
    # Nach Datei: ein Bild neu zeichnen behebt alle Verwendungen
    files = {}
    for r in bad:
        if r["faktor"] <= 1.5:
            continue
        key = str(Path(r["datei"]).relative_to(ROOT))
        e = files.setdefault(key, dict(f=0, typ=r["typ"], px=r["px"], eff=r["eff"], uses=[]))
        e["f"] = max(e["f"], r["faktor"])
        e["uses"].append(f"{r['deck'].split('/')[-1]}:{r['folie']}")
    lines += ["", "## Nach Datei (verpixelt + stark verpixelt) – Arbeitsliste", "",
              "Sortiert: erst Diagramme/Skizzen (neu zeichnen mit TikZ/matplotlib), dann Fotos (höher aufgelöste Quelle suchen); "
              "innerhalb nach Faktor. *Verwendungen* = Foliensatz:Folie.", "",
              "| Datei | Datei-px | echt | max. Faktor | Typ | Verwendungen |", "|---|---|---|---|---|---|"]
    for key, e in sorted(files.items(), key=lambda x: ({"Diagramm/Skizze": 0, "prüfen": 1}.get(x[1]["typ"], 2), -x[1]["f"])):
        u = ", ".join(e["uses"][:6]) + (f" (+{len(e['uses']) - 6})" if len(e["uses"]) > 6 else "")
        lines.append(f"| `{key}` | {e['px']} | {e['eff']} | {e['f']:.1f} | "
                     f"{TYP[e['typ']]} | {u} |")
    lines += ["", "# Alle Stellen nach Reihe (Faktor > 1)"]
    cur = None
    for r in bad:
        s = r["deck"].split("/")[0]
        if s != cur:
            cur = s
            lines += ["", f"## {s}", "", "| Foliensatz | Folie | Bild | Datei-px | echt | angezeigt | Faktor | Bewertung | Typ |",
                      "|---|---|---|---|---|---|---|---|---|"]
        name = Path(urllib.parse.unquote(r["bild"])).name
        lines.append(f"| {r['deck'].split('/', 1)[-1]} | {r['folie']} | `{name}` | {r['px']} | {r['eff']} | {r['disp']} "
                     f"| {r['faktor']:.1f} | {rating(r['faktor'])} | {TYP[r['typ']]} |")
    if other:
        lines += ["", "## Nicht geprüft", "", "| Foliensatz | Folie | Bild | Status |", "|---|---|---|---|"]
        for r in other:
            lines.append(f"| {r['deck']} | {r['folie']} | `{r['bild']}` | {r['status']} |")
    out = "\n".join(lines) + "\n"
    if md:
        Path(md).write_text(out, encoding="utf-8")
    print("\n".join(lines[:30]))
    print(f"\n... {len(bad)} Bilder mit Faktor > 1, {len(other)} nicht geprüft")


if __name__ == "__main__":
    main()

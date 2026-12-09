"""Gerüst für generierte EM-Foliensätze (Titel, Fragen-Folie, Schreiben von index.md und Bildquelle)."""
from pathlib import Path

import beamfig as bf


def title(nr, title, header=None):
    return f"""---
marp: true
header: 'Engineering Mechanics - Seminar {nr}: {header or title}'
theme: h2
paginate: true
math: katex
---

<!-- _class: lead -->
# {title}
## Engineering Mechanics - Seminar {nr}
Prof. Dr.-Ing. Christian Willberg
Hochschule Magdeburg-Stendal

<div style="position: absolute; top: 200px; left: 850px;">
<img src="https://quickchart.io/qr?text=https://cwillberg.github.io/Lectures/Engineering_Mechanics/e_{nr:02d}/&light=0000&size=300&centerImageUrl=https://raw.githubusercontent.com/CWillberg/Lectures/main/assets/QR/h2.png"
     style="height:380px;width:auto;vertical-align:top;background-color:transparent;">
</div>
"""


QUESTIONS = """<!-- _class: lead -->
# Questions?

Prof. Dr.-Ing. Christian Willberg
christian.willberg@h2.de
Office: Building 10, Room 2.09
"""


def write(deck_dir, texname, pics, slides):
    """pics: [(png, tikz)], slides: [markdown je Folie] (ohne Trenner)."""
    deck_dir = Path(deck_dir)
    (deck_dir / "assets").mkdir(exist_ok=True)
    (deck_dir / "assets" / texname).write_text(bf.document(pics), encoding="utf-8")
    md = slides[0].rstrip() + "\n\n---\n\n" + "\n\n---\n\n".join(s.strip() + "\n" for s in slides[1:])
    (deck_dir / "index.md").write_text(md, encoding="utf-8")

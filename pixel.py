#!/usr/bin/env python3
"""Workshop-and-data pixel banner for Awesome Craft Dynamics365. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


# 3x5 pixel font
F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "D": ["110", "101", "101", "101", "110"],
    "F": ["111", "100", "110", "100", "100"],
    "I": ["111", "010", "010", "010", "111"],
    "M": ["101", "111", "111", "101", "101"],
    "N": ["101", "111", "111", "101", "101"],
    "R": ["110", "101", "110", "101", "101"],
    "S": ["011", "100", "010", "001", "110"],
    "T": ["111", "010", "010", "010", "010"],
    "Y": ["101", "101", "010", "010", "010"],
    "3": ["110", "001", "010", "001", "110"],
    "5": ["111", "100", "110", "001", "110"],
    "6": ["011", "100", "110", "101", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
.tw2{animation:tw 3.1s steps(2) infinite .8s}
.tw3{animation:tw 1.9s steps(2) infinite 1.4s}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.pulse{animation:pulse 1.4s steps(2) infinite}
@keyframes pulse{0%,100%{opacity:.45}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.flow{animation:flow 2.2s steps(2) infinite}
.flow2{animation:flow 2.6s steps(2) infinite .6s}
@keyframes flow{0%,100%{opacity:.4}50%{opacity:1}}
</style>
"""

# Cool workshop wall, dusk teal (original palette, not a product colourway)
wall = ["#07141c", "#0b1a24", "#10202c", "#142634", "#1a2e3c", "#203644", "#263e4c"]
for i, c in enumerate(wall):
    r(0, i * 4, W, 4, c)
r(0, 28, W, 6, "#0a161c")
r(0, 28, W, 1, "#1e3a44")

# Title: CRAFT DYNAMICS365  (18 glyphs * 4 = 72, start at 14)
title = "CRAFT DYNAMICS365"
tx, ty = 14, 2


def glyph(ch, x, y, col="#ecfeff"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#ecfeff")

# Status LEDs under the title
for i, x in enumerate(range(4, 96, 6)):
    cls = ["led", "led2", "led3"][i % 3]
    col = ["#67e8f9", "#5eead4", "#fde68a", "#93c5fd"][i % 4]
    r(x, 8, 1, 1, col, cls)

# Workbench
r(2, 26, 96, 2, "#334155")
r(2, 28, 96, 5, "#1e293b")
r(2, 28, 96, 1, "#475569")

# Left: a tools chest (not a branded box)
r(4, 16, 16, 10, "#1e293b")
r(4, 16, 16, 1, "#22d3ee")
r(5, 18, 4, 3, "#0ea5e9")
r(10, 18, 4, 3, "#14b8a6")
r(15, 18, 4, 3, "#38bdf8")
r(5, 22, 6, 3, "#0369a1")
r(12, 22, 7, 3, "#0f766e")
# handle
r(10, 25, 4, 1, "#94a3b8")

# Centre: data tables / record grid on a screen
r(24, 12, 28, 14, "#0b1220")
r(24, 12, 28, 1, "#22d3ee")
r(24, 12, 1, 14, "#164e63")
r(51, 12, 1, 14, "#164e63")
r(24, 25, 28, 1, "#164e63")
# column headers
r(26, 14, 6, 1, "#67e8f9", "led")
r(33, 14, 6, 1, "#5eead4", "led2")
r(40, 14, 6, 1, "#93c5fd", "led3")
# rows
for i, y in enumerate((16, 18, 20, 22)):
    r(26, y, 24, 1, "#1e3a4c" if i % 2 == 0 else "#163042")
    r(27, y, 3 if i != 2 else 5, 1, "#2dd4bf" if i < 3 else "#64748b")

# Connector / flow of records to the right (a simple pipeline, not a logo)
def line(x1, y1, x2, y2, c, cls=None):
    steps = max(abs(x2 - x1), abs(y2 - y1), 1)
    for s in range(steps + 1):
        x = x1 + round((x2 - x1) * s / steps)
        y = y1 + round((y2 - y1) * s / steps)
        r(x, y, 1, 1, c, cls)


nodes = [
    (56, 16, "#67e8f9", "glow"),
    (64, 14, "#5eead4", "glow2"),
    (72, 17, "#93c5fd", "glow3"),
    (80, 15, "#fde68a", "glow"),
    (88, 18, "#67e8f9", "glow2"),
    (60, 21, "#c4b5fd", "pulse"),
    (70, 22, "#2dd4bf", "pulse"),
    (82, 21, "#7dd3fc", "glow3"),
]
edges = [
    (0, 1, "flow"),
    (1, 2, "flow2"),
    (2, 3, "flow"),
    (3, 4, "flow2"),
    (0, 5, "flow"),
    (5, 6, "flow2"),
    (6, 7, "flow"),
    (2, 6, "flow2"),
    (7, 4, "flow"),
]
for a, b, cls in edges:
    x1, y1, _, _ = nodes[a]
    x2, y2, _, _ = nodes[b]
    line(x1, y1, x2, y2, "#1e3a4c", cls)
for x, y, c, cls in nodes:
    r(x, y, 2, 2, c, cls)

# Small CLI prompt on the far right of the bench
r(84, 23, 14, 3, "#020617")
r(85, 24, 1, 1, "#34d399", "led")
r(87, 24, 6, 1, "#64748b")

# Status bar
out.append(
    f'<text x="{8}" y="{H*P-8}" font-family="monospace" font-size="12" fill="#99f6e4">'
    f"&gt; solution unpacked, pipeline ready"
    f'<tspan class="blink">_</tspan></text>'
)

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    + style
    + "".join(out)
    + "</svg>"
)

dest = Path(__file__).resolve().parent / "assets" / "craft-dynamics365.svg"
dest.write_text(svg)
print(f"wrote {dest} ({dest.stat().st_size} bytes)")

"""Builds the three Baagvaani logo concepts (black, 256 x 256) and their horizontal lockups.

Usage: python build_concepts.py <fonts dir> <out dir> [version]
Needs: fonttools, uharfbuzz (for the Poppins text set as outlines).
"""
import math
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = Path(sys.argv[1])
OUT = Path(sys.argv[2])
VERSION = sys.argv[3] if len(sys.argv) > 3 else "v1"
OUT.mkdir(parents=True, exist_ok=True)
INK = "#111111"
SEMI = FONTS / "Poppins-SemiBold.ttf"


def f(n):
    return f"{n:.2f}".rstrip("0").rstrip(".")


def svg(body, w=256, h=256, title="Baagvaani concept"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}">'
            f"<title>{title}</title>{body}</svg>\n")


# ---------------------------------------------------------------- text and glyphs as outlines
def text_path(text, size, font_file=SEMI):
    """Returns (svg path d, bounds) of shaped text; baseline at y=0, y grows down."""
    face = hb.Face(Path(font_file).read_bytes())
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    tt = TTFont(font_file)
    glyphs, order = tt.getGlyphSet(), tt.getGlyphOrder()
    scale = size / tt["head"].unitsPerEm
    pen, bounds, x = SVGPathPen(glyphs), BoundsPen(glyphs), 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        t = (scale, 0, 0, -scale, (x + pos.x_offset) * scale, -pos.y_offset * scale)
        glyphs[order[info.codepoint]].draw(TransformPen(pen, t))
        glyphs[order[info.codepoint]].draw(TransformPen(bounds, t))
        x += pos.x_advance
    return pen.getCommands(), bounds.bounds


def placed(d, b, x, y, scale=1.0):
    """Moves an outline so its ink box starts at (x, y)."""
    return f'<path fill="{INK}" transform="translate({f(x - b[0] * scale)} {f(y - b[1] * scale)}) scale({f(scale)})" d="{d}"/>'


# ---------------------------------------------------------------- A: blossom bubble
def blossom():
    cx, cy, d, r = 128, 118, 50, 41          # centre, petal distance, petal radius
    angles = [-90 + 72 * i for i in range(5)]
    half = math.radians(36)
    # Outer meeting point of two neighbouring petals, on the line between them.
    reach = d * math.cos(half) + math.sqrt(r * r - (d * math.sin(half)) ** 2)

    def at(deg, dist):
        a = math.radians(deg)
        return cx + dist * math.cos(a), cy + dist * math.sin(a)

    start = at(angles[0] - 36, reach)
    path = f"M{f(start[0])} {f(start[1])}"
    for a in angles:
        end = at(a + 36, reach)
        path += f" A{r} {r} 0 1 1 {f(end[0])} {f(end[1])}"
    path += " Z"
    # Centre: a real hole, drawn the other way round.
    hr = 17
    path += f" M{cx - hr} {cy} A{hr} {hr} 0 1 0 {cx + hr} {cy} A{hr} {hr} 0 1 0 {cx - hr} {cy} Z"
    # Speech tail from the lower-left petal (petal centre at 126°).
    pcx, pcy = at(126, d)
    # A wide, slightly curved tail (like a chat bubble's), rooted deep inside the petal.
    # Drawn in the same turning direction as the outline (outer edge first), so it adds instead of cutting.
    path += (f" M{f(pcx + 22)} {f(pcy + 26)} C{f(pcx + 6)} {f(pcy + 50)} {f(pcx - 24)} {f(pcy + 70)} {f(pcx - 62)} {f(pcy + 76)}"
             f" C{f(pcx - 44)} {f(pcy + 56)} {f(pcx - 30)} {f(pcy + 30)} {f(pcx - 26)} {f(pcy - 4)} Z")
    return f'<path fill="{INK}" d="{path}"/>'


# ---------------------------------------------------------------- B: ridge voice
def ridge():
    """A Himalayan ridge built from vertical bars: the hills are made of voice (and of orchard rows)."""
    # Ridge line: (x, y) points, peaks at 104 and 184.
    line = [(16, 182), (104, 29.6), (146, 102.3), (182, 66.3), (240, 124.3)]  # 60° and 45° slopes

    def ridge_y(x):
        for (x1, y1), (x2, y2) in zip(line, line[1:]):
            if x1 <= x <= x2:
                return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
        return line[-1][1]

    w, gap, base = 30, 16, 226
    count = 5
    x0 = (256 - (count * w + (count - 1) * gap)) / 2
    bars = ""
    for i in range(count):
        xl = x0 + i * (w + gap)
        xr = xl + w
        top_l, top_r = ridge_y(xl), ridge_y(xr)
        # Bars touching a peak get the peak point, so the summit stays sharp.
        pts = [(xl, base), (xl, top_l)]
        for px, py in line:
            if xl < px < xr:
                pts.append((px, py))
        pts += [(xr, top_r), (xr, base)]
        bars += f'<path fill="{INK}" d="M' + " L".join(f"{f(x)} {f(y)}" for x, y in pts) + ' Z"/>'
    return bars


# ---------------------------------------------------------------- C: ब on the branch
def ba_branch():
    d, b = text_path("ब", 240)
    gw, gh = b[2] - b[0], b[3] - b[1]
    s = 168 / gh                              # glyph height 168 of 256
    gx = 256 - 28 - gw * s                    # glyph flush right, room on the left for the branch
    gy = 50
    glyph = placed(d, b, gx, gy, s)
    # Headline thickness in Poppins SemiBold Devanagari ≈ 0.105 of the glyph height (measured).
    t = gh * s * 0.105
    # The headline runs on to the left as a branch and ends in a leaf (pointed tip, tilted slightly up).
    mid = gy + t / 2
    root = 92                                 # where the branch swells into the leaf
    tip_x, tip_y = 10, mid - 30
    branch = f'<rect x="{f(root - 4)}" y="{f(gy)}" width="{f(gx - root + 12)}" height="{f(t)}" fill="{INK}"/>'
    leaf = (f'<path fill="{INK}" d="M{f(root)} {f(gy)} C{f(root - 30)} {f(gy - 34)} {f(tip_x + 34)} {f(tip_y - 18)} {f(tip_x)} {f(tip_y)}'
            f' C{f(tip_x + 22)} {f(tip_y + 34)} {f(root - 40)} {f(gy + t + 22)} {f(root)} {f(gy + t)} Z"/>')
    # Optical centring (the leaf makes the left side light).
    return f'<g transform="translate(8.6 9.7)">{branch + leaf + glyph}</g>'


CONCEPTS = {"a-blossom": blossom(), "b-ridge": ridge(), "c-ba": ba_branch()}

en_d, en_b = text_path("Baagvaani", 100)
hi_d, hi_b = text_path("बागवाणी", 76)
for name, body in CONCEPTS.items():
    (OUT / f"{name}-{VERSION}.svg").write_text(svg(body), encoding="utf-8")
    # Horizontal lockup: symbol 256 tall, names right of it.
    tx = 256 + 44
    en_h, hi_h, gap = en_b[3] - en_b[1], hi_b[3] - hi_b[1], 22
    ty = (256 - (en_h + gap + hi_h)) / 2
    w = tx + max(en_b[2] - en_b[0], hi_b[2] - hi_b[0]) + 8
    lockup = body + placed(en_d, en_b, tx, ty) + placed(hi_d, hi_b, tx + 3, ty + en_h + gap)
    (OUT / f"{name}-lockup-{VERSION}.svg").write_text(svg(lockup, w, 256), encoding="utf-8")
print("built", sorted(p.name for p in OUT.glob(f"*-{VERSION}.svg")))

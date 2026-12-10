"""Builds the Baagvaani logo SVGs (icon, icon on teal, horizontal, stacked) and PNG previews.

Usage: python make_logo.py <fonts dir> <out dir>
"""
import sys
from pathlib import Path

import resvg_py
import uharfbuzz as hb
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

FONTS = Path(sys.argv[1])
OUT = Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)

TEAL = "#00695C"
AMBER = "#FFB300"

# ---------------------------------------------------------------- symbol (1024 box)
APPLE = (
    "M512 300"                           # deep stem cavity
    " C490 268 450 246 400 242"          # left top lobe, rising out of the cavity
    " C280 234 180 312 168 440"          # left shoulder (widest part, high up)
    " C158 560 200 690 280 780"          # tapering towards the bottom
    " C320 826 372 858 430 862"          # bottom-left lobe
    " C462 864 492 852 512 842"          # soft dimple (calyx) at the bottom
    " C534 854 566 866 600 864"
    " C662 860 716 830 756 784"          # bottom-right lobe
    " C838 690 870 560 860 440"          # right side, a touch fuller than the left
    " C850 310 752 232 632 240"          # right shoulder and top lobe
    " C580 244 536 266 512 300 Z"
)
STEM = "M510 302 C508 246 500 200 482 168"
LEAF = "M512 236 C548 176 628 140 720 150 C690 222 610 262 512 236 Z"


def symbol(apple=TEAL, stem=TEAL, leaf=AMBER, shine=None):
    return (
        f'<path fill="{apple}" d="{APPLE}"/>'
        f'<path fill="none" stroke="{stem}" stroke-width="30" stroke-linecap="round" d="{STEM}"/>'
        f'<path fill="{leaf}" d="{LEAF}"/>'
    )


SYMBOL_BOX = (158, 140, 870, 866)  # x0, y0, x1, y1 of the drawing inside 1024


# ---------------------------------------------------------------- text as outlines
def text_path(text, font_file, size):
    """Shapes text with HarfBuzz (Hindi joins correctly) and returns (svg path d, bounds)."""
    data = Path(font_file).read_bytes()
    face = hb.Face(data)
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})

    tt = TTFont(font_file)
    glyphs = tt.getGlyphSet()
    order = tt.getGlyphOrder()
    scale = size / tt["head"].unitsPerEm

    svg = SVGPathPen(glyphs)
    bounds = BoundsPen(glyphs)
    x = 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        t = (scale, 0, 0, -scale, (x + pos.x_offset) * scale, -pos.y_offset * scale)
        glyphs[name].draw(TransformPen(svg, t))
        glyphs[name].draw(TransformPen(bounds, t))
        x += pos.x_advance
    return svg.getCommands(), bounds.bounds  # bounds = (xMin, yMin, xMax, yMax), y down


SEMI = FONTS / "Poppins-SemiBold.ttf"
MED = FONTS / "Poppins-Medium.ttf" if (FONTS / "Poppins-Medium.ttf").exists() else SEMI


def placed(d, bounds, x, y, color):
    """Puts a text path so its ink box starts at (x, y)."""
    return f'<path fill="{color}" transform="translate({x - bounds[0]:.1f} {y - bounds[1]:.1f})" d="{d}"/>'


def svg_doc(w, h, body, bg=None):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{rect}{body}</svg>'


def symbol_at(x, y, height, **colors):
    """The symbol scaled so its drawing is `height` tall, top-left of the drawing at (x, y)."""
    sx0, sy0, sx1, sy1 = SYMBOL_BOX
    s = height / (sy1 - sy0)
    return f'<g transform="translate({x - sx0 * s:.2f} {y - sy0 * s:.2f}) scale({s:.5f})">{symbol(**colors)}</g>', (sx1 - sx0) * s


def save(name, svg, png_width):
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    png = resvg_py.svg_to_bytes(svg_string=svg, width=png_width)
    (OUT / f"{name}.png").write_bytes(bytes(png))


# 1. Icon on a transparent square
save("icon", svg_doc(1024, 1024, f'<g transform="translate(-2 9)">{symbol()}</g>'), 1024)

# 2. App icon: white apple on teal, rounded corners
inner, _ = symbol_at(212, 190, 640, apple="#FFFFFF", stem="#FFFFFF", leaf=AMBER, shine=TEAL)
save("icon-teal", svg_doc(1024, 1024, f'<rect width="1024" height="1024" rx="224" fill="{TEAL}"/>' + inner), 1024)

# 3. Horizontal: symbol left, two names right
en_d, en_b = text_path("Baagvaani", SEMI, 150)
hi_d, hi_b = text_path("बागवाणी", SEMI, 112)
sym_h = 300
pad = 40
sym, sym_w = symbol_at(pad, pad, sym_h)
tx = pad + sym_w + 56
en_h = en_b[3] - en_b[1]
hi_h = hi_b[3] - hi_b[1]
gap = 30
block = en_h + gap + hi_h
ty = pad + (sym_h - block) / 2 + 10
w = tx + max(en_b[2] - en_b[0], hi_b[2] - hi_b[0]) + pad
h = sym_h + 2 * pad
body = sym + placed(en_d, en_b, tx, ty, TEAL) + placed(hi_d, hi_b, tx + 4, ty + en_h + gap, TEAL)
save("horizontal", svg_doc(round(w), round(h), body), round(w))

# 4. Stacked: symbol on top, names centred below
sym_h = 440
en_w = en_b[2] - en_b[0]
hi_w = hi_b[2] - hi_b[0]
W = round(max(en_w, hi_w) + 2 * 80)
sym, sym_w = symbol_at((W - (SYMBOL_BOX[2] - SYMBOL_BOX[0]) * sym_h / (SYMBOL_BOX[3] - SYMBOL_BOX[1])) / 2, 70, sym_h)
y = 70 + sym_h + 60
body = sym + placed(en_d, en_b, (W - en_w) / 2, y, TEAL)
y += en_h + gap
body += placed(hi_d, hi_b, (W - hi_w) / 2, y, TEAL)
H = round(y + hi_h + 70)
save("stacked", svg_doc(W, H, body), W)

# 5. Small-size check strip: the icon at 16, 24, 32, 48, 64, 96 px
from PIL import Image  # noqa: E402

strip = Image.new("RGBA", (16 + 24 + 32 + 48 + 64 + 96 + 7 * 20, 136), "white")
x = 20
for size in (16, 24, 32, 48, 64, 96):
    im = Image.open(OUT / "icon.png").resize((size, size), Image.LANCZOS)
    strip.alpha_composite(im, (x, 20))
    x += size + 20
strip.save(OUT / "small-sizes.png")
print("done", sorted(p.name for p in OUT.iterdir()))

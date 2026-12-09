"""Round 3: a grower in a Himachali topi walking uphill with an empty kilta on his back (flat colour, side view).

Usage: python build_kilta.py <fonts dir> <out dir> [version]
Kilta details from the reference photos (brand/logo/reference/kilta/): tall flaring cone, fine horizontal weave,
a thicker band a third of the way down, a bound rim, cloth/rope straps over the shoulders held at the chest.
"""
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
SEMI = FONTS / "Poppins-SemiBold.ttf"

PINE = "#0B5D4F"       # the grower and the name
BAMBOO = "#D9A441"     # kilta
WEAVE = "#B07D2B"      # weave lines on the kilta
BARK = "#6B4226"       # rim, band, straps
TOPI_BAND = "#C8372D"  # the topi's coloured band


def f(n):
    return f"{n:.2f}".rstrip("0").rstrip(".")


def svg(body, w=256, h=256, title="Baagvaani"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}"><title>{title}</title>{body}</svg>\n'


def line(d, color, width):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'


def kilta(cid, stakes=True):
    """Local frame: point of the cone at (0 0), mouth 124 up. Flared cone like the photos."""
    cone = ("M-44 -124 L44 -124 Q38 -96 30 -70 Q18 -32 10 -8 Q0 4 -10 -8 "
            "Q-18 -32 -30 -70 Q-38 -96 -44 -124 Z")
    out = f'<clipPath id="{cid}"><path d="{cone}"/></clipPath><path fill="{BAMBOO}" d="{cone}"/>'
    lines = "".join(line(f"M-60 {y} L60 {y}", WEAVE, 3.2) for y in range(-76, 4, 9))
    if stakes:  # the open top band: wide vertical stakes, as in the new bamboo kilta
        lines += "".join(line(f"M{x} -124 L{x * 0.62:.1f} -84", WEAVE, 3.2) for x in (-30, -15, 0, 15, 30))
    out += f'<g clip-path="url(#{cid})">{lines}</g>'
    out += line("M-33 -82 L33 -82", BARK, 7)        # reinforcing ring
    out += line("M-48 -125 L48 -125", BARK, 11)     # bound rim
    return out


HIP, SHOULDER, HEAD = (130, 150), (152, 98), (176, 74)


def grower(legs=True):
    out = ""
    if legs:  # uphill: the front foot lands higher than the back one
        out += line("M130 150 L112 190 L96 224", PINE, 17)
        out += line("M132 150 L162 180 L166 212", PINE, 17)
        out += line("M90 226 L110 226", PINE, 12) + line("M162 213 L182 211", PINE, 12)
    out += line(f"M{HIP[0]} {HIP[1]} L{SHOULDER[0]} {SHOULDER[1]}", PINE, 36)   # torso, leaning forward
    out += line("M156 92 L168 80", PINE, 14)                                     # neck
    out += f'<circle cx="{HEAD[0]}" cy="{HEAD[1]}" r="16" fill="{PINE}"/>'
    # Kullu topi: flat-topped cap, coloured band around the front.
    out += f'<path fill="{PINE}" d="M158 68 L160 52 Q178 45 197 51 L198 68 Z"/>'
    out += f'<path fill="{TOPI_BAND}" d="M170 60 L198 59 L198 68 L170 68 Z"/>'
    return out


def straps_and_arm():
    out = line("M138 92 Q160 78 170 96 L176 120", BARK, 6)   # shoulder strap from the ring, down the chest
    out += line("M154 104 L160 136 L178 118", PINE, 13)      # arm, hand gripping the strap
    return out


def figure(cid, legs=True):
    basket = f'<g transform="translate(106 150) rotate(6)">{kilta(cid)}</g>'
    return basket + grower(legs) + straps_and_arm()


def shape(text, size):
    face = hb.Face(SEMI.read_bytes())
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    tt = TTFont(SEMI)
    glyphs, order = tt.getGlyphSet(), tt.getGlyphOrder()
    scale = size / tt["head"].unitsPerEm
    pen, bounds, x = SVGPathPen(glyphs), BoundsPen(glyphs), 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        t = (scale, 0, 0, -scale, (x + pos.x_offset) * scale, -pos.y_offset * scale)
        glyphs[order[info.codepoint]].draw(TransformPen(pen, t))
        glyphs[order[info.codepoint]].draw(TransformPen(bounds, t))
        x += pos.x_advance
    return pen.getCommands(), bounds.bounds


def lockup(symbol_body, name):
    en_d, en_b = shape("Baagvaani", 100)
    hi_d, hi_b = shape("बागवाणी", 76)
    tx, gap = 256 + 36, 20
    en_h, hi_h = en_b[3] - en_b[1], hi_b[3] - hi_b[1]
    ty = (256 - (en_h + gap + hi_h)) / 2
    w = tx + max(en_b[2] - en_b[0], hi_b[2] - hi_b[0]) + 10
    text = (f'<path fill="{PINE}" transform="translate({f(tx - en_b[0])} {f(ty - en_b[1])})" d="{en_d}"/>'
            f'<path fill="{PINE}" transform="translate({f(tx + 3 - hi_b[0])} {f(ty + en_h + gap - hi_b[1])})" d="{hi_d}"/>')
    (OUT / f"{name}-lockup-{VERSION}.svg").write_text(svg(symbol_body + text, w, 256), encoding="utf-8")


full = f'<g transform="translate(-6 6)">{figure("kw-a")}</g>'
bust = f'<g transform="translate(-74 -4) scale(1.5)">{figure("kw-b", legs=False)}</g>'
for name, body in {"k1-walking": full, "k2-bust": bust}.items():
    (OUT / f"{name}-{VERSION}.svg").write_text(svg(body), encoding="utf-8")
    lockup(body, name)
print("built", sorted(p.name for p in OUT.glob(f"*-{VERSION}.svg")))

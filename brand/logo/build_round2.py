"""Round 2: four Baagvaani logo ideas about बागवानी (the craft of fruit growing), in colour.

Usage: python build_round2.py <fonts dir> <out dir> [version]
Ideas: kilta (harvest basket), graft (taped graft union), grafted wordmark, apple box.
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

# Orchard palette (a proposal): pine teal for words, bark, leaf green, kilta amber, fruit red.
PINE = "#0B5D4F"
LEAF = "#3E9B4F"
AMBER = "#E39A1E"
BARK = "#7A4A2A"
RED = "#C8372D"


def f(n):
    return f"{n:.2f}".rstrip("0").rstrip(".")


def svg(body, w=256, h=256, title="Baagvaani"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f(w)} {f(h)}"><title>{title}</title>{body}</svg>\n'


def shape(text, size):
    """Shaped text → (path d, ink bounds, list of (glyph name, x of glyph start), total advance)."""
    face = hb.Face(SEMI.read_bytes())
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": True})
    tt = TTFont(SEMI)
    glyphs, order = tt.getGlyphSet(), tt.getGlyphOrder()
    scale = size / tt["head"].unitsPerEm
    pen, bounds, x, starts = SVGPathPen(glyphs), BoundsPen(glyphs), 0, []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        name = order[info.codepoint]
        t = (scale, 0, 0, -scale, (x + pos.x_offset) * scale, -pos.y_offset * scale)
        glyphs[name].draw(TransformPen(pen, t))
        glyphs[name].draw(TransformPen(bounds, t))
        own = BoundsPen(glyphs)
        glyphs[name].draw(TransformPen(own, t))
        starts.append((name, own.bounds))
        x += pos.x_advance
    return pen.getCommands(), bounds.bounds, starts, x * scale


def leaf(x, y, length, angle, color, width=0.42):
    """A pointed leaf from (x, y), `length` long, turned `angle` degrees (0 = pointing right)."""
    w = length * width
    d = (f"M0 0 C{f(length * 0.3)} {f(-w)} {f(length * 0.75)} {f(-w * 0.8)} {f(length)} 0"
         f" C{f(length * 0.75)} {f(w * 0.8)} {f(length * 0.3)} {f(w)} 0 0 Z")
    return f'<path fill="{color}" transform="translate({f(x)} {f(y)}) rotate({f(angle)})" d="{d}"/>'


# ---------------------------------------------------------------- 1. Kilta: the harvest basket, full of fruit
def kilta():
    body = ""
    # Apples peeking out of the top (real apple shapes, not balls), the rim covers their bottoms.
    body += apple(94, 98, 25, RED) + apple(162, 98, 25, RED) + apple(128, 84, 31, RED)
    body += f'<path d="M128 58 C128 50 130 44 134 39" stroke="{BARK}" stroke-width="6" stroke-linecap="round" fill="none"/>'
    body += leaf(133, 45, 30, -28, LEAF)
    # The tall cone basket with a small flat base.
    cone = "M54 118 L202 118 L150 234 Q148 240 142 240 L114 240 Q108 240 106 234 Z"
    body += f'<clipPath id="kilta-weave"><path d="{cone}"/></clipPath>'
    body += f'<path fill="{AMBER}" d="{cone}"/>'
    # Woven criss-cross (diagonal strips both ways), clipped to the cone.
    weave = ""
    for k in range(-6, 8):
        x0 = 20 + k * 30
        weave += f'<path d="M{x0} 118 L{x0 + 130} 248" stroke="{BARK}" stroke-opacity="0.45" stroke-width="5"/>'
        weave += f'<path d="M{x0 + 130} 118 L{x0} 248" stroke="{BARK}" stroke-opacity="0.45" stroke-width="5"/>'
    body += f'<g clip-path="url(#kilta-weave)">{weave}</g>'
    # Rim and the carrying strap looping down the side (what makes it a kilta, not a cone).
    body += f'<rect x="46" y="108" width="164" height="18" rx="9" fill="{BARK}"/>'
    body += f'<path d="M58 124 C24 150 30 206 104 214" stroke="{BARK}" stroke-width="9" stroke-linecap="round" fill="none"/>'
    return body


APPLE_PATH = ("M512 300 C490 268 450 246 400 242 C280 234 180 312 168 440 C158 560 200 690 280 780"
              " C320 826 372 858 430 862 C462 864 492 852 512 842 C534 854 566 866 600 864"
              " C662 860 716 830 756 784 C838 690 870 560 860 440 C850 310 752 232 632 240"
              " C580 244 536 266 512 300 Z")


def apple(cx, cy, r, color):
    """The apple outline from round 0, scaled so it is 2r wide, centred on (cx, cy)."""
    s = 2 * r / 700
    return (f'<path fill="{color}" transform="translate({f(cx - 514 * s)} {f(cy - 553 * s)}) scale({s:.5f})"'
            f' d="{APPLE_PATH}"/>')


# ---------------------------------------------------------------- 2. Graft: the taped graft union of a young tree
def graft():
    body = ""
    sw = 34                      # stem width
    x = 128 - sw / 2
    # Rootstock: from the ground up to a slanted cut.
    body += f'<path fill="{BARK}" d="M{f(x)} 236 L{f(x)} 150 L{f(x + sw)} 128 L{f(x + sw)} 236 Z" />'
    # Scion: from the slanted cut up, a younger green shoot that narrows.
    body += f'<path fill="{LEAF}" d="M{f(x)} 142 L{f(x + sw)} 120 L{f(x + sw - 6)} 58 Q128 48 {f(x + 6)} 58 Z"/>'
    # Graft tape wrapped round the union, with two wrap lines.
    body += f'<rect x="{f(x - 12)}" y="118" width="{f(sw + 24)}" height="42" rx="12" fill="{AMBER}"/>'
    for yy in (130, 146):
        body += f'<path d="M{f(x - 4)} {yy + 6} L{f(x + sw + 4)} {yy - 4}" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round"/>'
    # The new shoot's leaves.
    body += leaf(130, 70, 74, -38, LEAF)
    body += leaf(126, 84, 66, 212, LEAF)
    body += leaf(128, 60, 44, -92, LEAF, 0.4)
    return body


# ---------------------------------------------------------------- 3. Grafted wordmark (both scripts share the graft tape)
def wordmark():
    en_d, en_b, en_starts, en_adv = shape("Baagvaanı", 120)   # dotless ı: we draw its "dot" as a leaf
    hi_d, hi_b, hi_starts, _ = shape("बागवाणी", 92)
    # Latin ı: its own ink box is exactly the stem.
    ib = en_starts[-1][1]
    stem_cx, stem_w, stem_top = (ib[0] + ib[2]) / 2, ib[2] - ib[0], ib[1]
    x_height = -stem_top
    body_en = f'<path fill="{PINE}" d="{en_d}"/>'
    tape_en = (f'<rect x="{f(stem_cx - stem_w / 2 - 5)}" y="{f(stem_top + x_height * 0.38)}" width="{f(stem_w + 10)}"'
               f' height="{f(x_height * 0.26)}" rx="4" fill="{AMBER}"/>')
    leaf_en = leaf(stem_cx - 3, stem_top - 10, 40, -62, LEAF)
    # Hindi: the ी matra is the last glyph; its stem is the right edge of its ink box, the hook sits above the headline.
    mb = hi_starts[-1][1]
    hstem_w = stem_w * 0.92
    hx = mb[2] - hstem_w / 2
    tape_hi = (f'<rect x="{f(hx - hstem_w / 2 - 5)}" y="{f(-92 * 0.36)}" width="{f(hstem_w + 10)}"'
               f' height="{f(92 * 0.17)}" rx="4" fill="{AMBER}"/>')
    body_hi = f'<path fill="{PINE}" d="{hi_d}"/>'
    # Lay out: English on top, Hindi below, left aligned.
    pad = 10
    en_h = en_b[3] - (-x_height - 12 - 40)
    top = pad - (-x_height - 12 - 40)
    gap = 26
    hi_top = top + en_b[3] + gap - hi_b[1]
    w = max(en_b[2], hi_b[2]) - min(en_b[0], hi_b[0]) + 2 * pad
    h = hi_top + hi_b[3] + pad
    dx = pad - min(en_b[0], hi_b[0])
    word = (f'<g transform="translate({f(dx)} {f(top)})">{body_en}{tape_en}{leaf_en}</g>'
            f'<g transform="translate({f(dx)} {f(hi_top)})">{body_hi}{tape_hi}</g>')
    # The app icon: the grafted ı alone, big.
    icon = (f'<rect x="113" y="88" width="30" height="148" rx="15" fill="{PINE}"/>'
            f'<rect x="101" y="140" width="54" height="40" rx="10" fill="{AMBER}"/>'
            + leaf(126, 70, 82, -62, LEAF))
    return word, w, h, icon


# ---------------------------------------------------------------- 4. Apple box: fruit stacked up like the hills
def box():
    body = ""
    fruit = [(74, 132, 24), (128, 132, 24), (182, 132, 24), (101, 90, 24), (155, 90, 24), (128, 48, 24)]
    for cx, cy, r in fruit:
        body += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{RED}"/>'
    body += leaf(130, 26, 26, -30, LEAF)
    # The wooden box: three planks with gaps, a hand-hole in the top plank.
    for y, h in [(150, 30), (186, 22), (214, 22)]:
        body += f'<rect x="38" y="{y}" width="180" height="{h}" rx="5" fill="{AMBER}"/>'
    body += f'<rect x="108" y="158" width="40" height="12" rx="6" fill="{BARK}"/>'
    # Corner posts.
    body += f'<rect x="32" y="146" width="16" height="94" rx="5" fill="{BARK}"/>'
    body += f'<rect x="208" y="146" width="16" height="94" rx="5" fill="{BARK}"/>'
    return body


def lockup(symbol_body, name):
    en_d, en_b, _, _ = shape("Baagvaani", 100)
    hi_d, hi_b, _, _ = shape("बागवाणी", 76)
    tx, gap = 256 + 40, 20
    en_h, hi_h = en_b[3] - en_b[1], hi_b[3] - hi_b[1]
    ty = (256 - (en_h + gap + hi_h)) / 2
    w = tx + max(en_b[2] - en_b[0], hi_b[2] - hi_b[0]) + 10
    text = (f'<path fill="{PINE}" transform="translate({f(tx - en_b[0])} {f(ty - en_b[1])})" d="{en_d}"/>'
            f'<path fill="{PINE}" transform="translate({f(tx + 3 - hi_b[0])} {f(ty + en_h + gap - hi_b[1])})" d="{hi_d}"/>')
    (OUT / f"{name}-lockup-{VERSION}.svg").write_text(svg(symbol_body + text, w, 256), encoding="utf-8")


for name, body in {"1-kilta": kilta(), "2-graft": graft(), "4-box": box()}.items():
    (OUT / f"{name}-{VERSION}.svg").write_text(svg(body), encoding="utf-8")
    lockup(body, name)

word, w, h, icon = wordmark()
(OUT / f"3-wordmark-{VERSION}.svg").write_text(svg(icon), encoding="utf-8")
(OUT / f"3-wordmark-lockup-{VERSION}.svg").write_text(svg(word, w, h), encoding="utf-8")
print("built", sorted(p.name for p in OUT.glob(f"*-{VERSION}.svg")))

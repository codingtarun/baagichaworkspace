"""
Make the website copies of the ink sketches.

Reads the original PNGs in ink-sktech/ (never changes them) and writes resized WebP files
into ink-sktech/web/, one file per width, named <web name>-<width>.webp, then copies them to
the website (baagicha_php/public/images/ink/).

Since 2026-11-29 (the Teal Valley look) each copy is the drawing alone: the cream paper is
transparent and the lines are the site's teal (#00695C), so a sketch sits on any light
background (white cards, the mint page) without a box. How dark a line was becomes how solid
it is, so shading and soft edges stay. Before, the cream was shifted to the page colour and
CSS tinted it (filter + multiply), which showed as an odd box on white cards.

    python ink-sktech/web/convert.py
"""

import shutil
from pathlib import Path

from PIL import Image, ImageStat

HERE = Path(__file__).resolve().parent
ORIGINALS = HERE.parent
SITE = ORIGINALS.parent / 'baagicha_php' / 'public' / 'images' / 'ink'
INK = (0x00, 0x69, 0x5C)  # the site's action teal ($color-action)
PAPER_GRAIN = 12          # this much darker than the paper still counts as paper (its texture)
QUALITY = 80              # the colour is one flat teal, so this costs almost nothing
ALPHA_FLOOR = 32          # fainter than this (of 255) = empty paper: drops paper specks
ALPHA_LEVELS = 16         # shades of solidity kept: looks the same as 256 on line art, files ~60 % smaller

# Original file -> (web name, widths to make). See ../image-map.md for which page uses which.
HERO = (1200, 800, 480)  # headers sit at about 600 px on desktop: 1200 for sharp screens, 800 for phones
SQUARE_SMALL = (640, 320)
IMAGES = {
    'Himalayan Orchard Harvest Conversation.png': ('hero-fruits', HERO),
    'Apple Harvest in the Himalayan Orchard.png': ('hero-varieties', HERO),
    'Himalayan Orchard Planting in Winter.png': ('hero-rootstocks', HERO),
    'Himalayan Orchard Leaf Inspection.png': ('hero-diseases', HERO),
    'Himalayan Orchard Mixing Scene.png': ('hero-chemicals', HERO),
    'Terraced Orchard Blossom Spraying.png': ('hero-spray', HERO),
    'Himalayan Orchard Companions.png': ('hero-blog', HERO),
    'Himalayan Orchard Family Gathering.png': ('hero-about', HERO),
    'Himalayan Orchard Weather Watch.png': ('hero-weather', HERO),
    'Himachal Orchard Blossom Harvest.png': ('hero-plus', HERO),
    'Family Harvest Under the Apple Tree.png': ('hero-app', HERO),
    'Welcoming Orchard Gate in the Mountains-2.png': ('hero-login', HERO),
    'Welcoming Gate to the Mountain Orchard-1.png': ('hero-login-alt', HERO),
    'Apple Terraces Beneath Mountain Peaks.png': ('footer', (1920, 1280, 768)),
    'Terraced Orchard with Sapling and Tools.png': ('home-grow', HERO),
    'Apple Orchard Dashboard Sketch.png': ('home-app', (800, 480)),
    'Orchard Crate and Fallen Apple.png': ('empty-nothing', SQUARE_SMALL),
    'Forked Paths Through the Himalayan Orchard.png': ('empty-404', SQUARE_SMALL),
    'Seedling Pot with Orchard Hills.png': ('empty-soon', SQUARE_SMALL),
    'Rustic Orchard Gate Among Apple Trees.png': ('empty-locked', SQUARE_SMALL),
}


def background(image):
    """The cream: the median colour of the four corners (always empty paper)."""
    w, h = image.size
    boxes = [(0, 0, 40, 40), (w - 40, 0, w, 40), (0, h - 40, 40, h), (w - 40, h - 40, w, h)]
    medians = [ImageStat.Stat(image.crop(box)).median for box in boxes]
    return tuple(sum(m[c] for m in medians) / 4 for c in range(3))


def to_ink(image):
    """The drawing alone: teal lines whose solidity is how much darker than the paper they were.

    Paper (and its faint grain) becomes fully transparent; the darkest line is fully solid.
    """
    paper = sum(background(image)) / 3
    grey = image.convert('L')
    darkest = min(grey.resize((grey.width // 8, grey.height // 8)).getextrema()[0] + 10, paper - 60)
    top = paper - PAPER_GRAIN
    alpha = grey.point(lambda v: 0 if v >= top else min(255, round((top - v) / (top - darkest) * 255)))
    ink = Image.new('RGB', image.size, INK)
    ink.putalpha(alpha)
    return ink


def simplify(image):
    """Fewer shades of solidity, and no faint specks, so the transparency compresses well."""
    step = 255 / (ALPHA_LEVELS - 1)
    alpha = image.split()[3].point(lambda v: 0 if v < ALPHA_FLOOR else round(round(v / step) * step))
    image.putalpha(alpha)
    return image


def main():
    total = 0
    for name, (web_name, widths) in IMAGES.items():
        original = Image.open(ORIGINALS / name).convert('RGB')
        fixed = to_ink(original)
        for width in widths:
            width = min(width, original.width)  # never enlarge
            height = round(original.height * width / original.width)
            out = HERE / f'{web_name}-{width}.webp'
            simplify(fixed.resize((width, height), Image.LANCZOS)).save(out, 'WEBP', quality=QUALITY, alpha_quality=100, method=6)
            if (SITE / out.name).exists():  # only the files the website uses (not the -alt picture)
                shutil.copyfile(out, SITE / out.name)
            size = out.stat().st_size
            total += size
            print(f'{out.name:28} {width}x{height:<5} {size / 1024:6.0f} KB')
    print(f'\n{total / 1024 / 1024:.1f} MB in all')


if __name__ == '__main__':
    main()

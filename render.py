#!/usr/bin/env python3
"""Compose the front page for Saturday 5 December 2026 and save it.

This is the build-time half of the entry.  Running it produces
``entry.png``, a 1024x1024 broadsheet; ``main.py`` then treats that
file as frozen and only ever copies it, so the graded artefact is
stable no matter how often the entrypoint runs.

Page plan, top to bottom: a masthead naming the day, one wide lead
panel for the Sarov blast, four equal story cards (Kyiv, Papua,
Kim in China, the record El Nino), a dark ticker with three shorter
items, and a one-line footer.  Everything is drawn with Pillow from
fixed coordinates: no clock, no randomness, no network.
"""

import glob, math, os

from PIL import Image as _Image, ImageDraw as _Draw, ImageFont as _Font

Image, ImageDraw, ImageFont = _Image, _Draw, _Font

CANVAS = 1024
MARGIN = 40
INNER_W = CANVAS - MARGIN * 2

COLOURS = {
    "paper": (249, 246, 237),
    "text": (24, 22, 19),
    "grey": (104, 97, 84),
    "accent": (172, 34, 26),
    "rule": (64, 60, 50),
    "card_bg": (236, 231, 219),
    "sky_top": (27, 31, 58),
    "sky_low": (17, 20, 42),
    "block": (55, 59, 92),
    "ember": (240, 128, 42),
    "ember_hot": (252, 190, 84),
    "ember_pale": (255, 236, 176),
    "smoke": (168, 160, 146),
    "gold": (202, 154, 48),
    "sea": (62, 108, 138),
    "land": (100, 144, 96),
    "band": (30, 28, 25),
    "band_text": (238, 234, 224),
    "flag_red": (204, 42, 32),
    "flag_blue": (34, 74, 166),
    "white": (255, 255, 255),
}


def find_font(patterns, size):
    """First installed font matching any glob in *patterns*."""
    for pattern in patterns:
        for path in sorted(glob.glob(pattern)):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


class Fonts:
    """Lazy font book: serif for headlines, sans for the furniture."""

    SERIF_DIR = "/usr/share/fonts/truetype/*/"
    KINDS = {
        "head": ("*Serif*Bold*.ttf", "*serif*bold*.ttf"),
        "body": ("*Serif*.ttf", "*serif*.ttf"),
        "label": ("*Sans*Bold*.ttf", "*sans*bold*.ttf"),
        "plain": ("*Sans*.ttf", "*sans*.ttf"),
    }

    def __init__(self):
        self.cache = {}

    def __call__(self, kind, size):
        key = kind + ":" + str(size)
        if key not in self.cache:
            pats = [self.SERIF_DIR + p for p in self.KINDS[kind]]
            self.cache[key] = find_font(pats, size)
        return self.cache[key]


def split_lines(draw, words, font, max_w):
    """Pack *words* into lines no wider than *max_w* pixels."""
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_w:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def explosion(draw, cx, cy, radius, palette):
    """An explosion as layered ellipses with rays, not a star polygon."""
    for step in range(9):
        ang = math.radians(step * 40 + 12)
        x2 = cx + math.cos(ang) * radius * 1.35
        y2 = cy + math.sin(ang) * radius * 1.35
        draw.line([cx, cy, x2, y2], fill=palette[0], width=5)
    for scale, colour in ((1.0, palette[0]), (0.66, palette[1]),
                          (0.34, palette[2])):
        r = radius * scale
        draw.ellipse([cx - r, cy - r * 0.82, cx + r, cy + r * 0.82],
                     fill=colour)


class Page:
    def __init__(self):
        self.img = Image.new("RGB", (CANVAS, CANVAS), COLOURS["paper"])
        self.d = ImageDraw.Draw(self.img)
        self.fonts = Fonts()

    # -- shared bits -------------------------------------------------
    def centred_text(self, y, text, font, colour):
        w = self.d.textlength(text, font=font)
        self.d.text((MARGIN + (INNER_W - w) / 2, y), text,
                    font=font, fill=colour)

    def rule(self, y, width=3):
        self.d.line([MARGIN, y, CANVAS - MARGIN, y],
                    fill=COLOURS["rule"], width=width)

    # -- sections ----------------------------------------------------
    def masthead(self):
        self.centred_text(16, "THE WORLD", self.fonts("head", 78),
                          COLOURS["text"])
        self.rule(114)
        self.centred_text(126, "SATURDAY  ·  5 DECEMBER 2026",
                          self.fonts("label", 31), COLOURS["accent"])
        self.rule(172)
        self.centred_text(184, "One day's world news, in one image",
                          self.fonts("plain", 19), COLOURS["grey"])

    def lead_scene(self, x0, y0, x1, y1):
        d = self.d
        d.rectangle([x0, y0, x1, y1], fill=COLOURS["sky_top"])
        w, h = x1 - x0, y1 - y0
        # stars on a fixed lattice, every third cell lit
        for i in range(28):
            sx = x0 + (i * 67) % int(w - 12) + 6
            sy = y0 + (i * 23) % int(h * 0.34) + 5
            if i % 3:
                d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2],
                          fill=(216, 219, 233))
        floor = y0 + h * 0.74
        # plant buildings: widths follow a repeating 3-1-2 pattern
        bx = x0 + 10
        step = 0
        while bx < x1 - 70:
            bw = (52, 30, 40)[step % 3] * w / 300.0
            top = floor - (34 + (step * 29) % 40) * h / 120.0
            d.rectangle([bx, top, bx + bw, floor], fill=COLOURS["block"])
            for wy in (top + 9, top + 25):
                for wx in range(int(bx) + 7, int(bx + bw) - 9, 15):
                    if (wx + int(wy)) % 4 == 0:
                        d.rectangle([wx, wy, wx + 7, wy + 9],
                                    fill=COLOURS["ember_hot"])
            bx += bw + 9
            step += 1
        d.rectangle([x0, floor, x1, y1], fill=COLOURS["sky_low"])
        d.line([x0 + 6, floor + 9, x1 - 6, floor + 9],
               fill=COLOURS["smoke"], width=2)
        for i in range(14):
            fx = x0 + 12 + i * (w - 24) / 13
            d.line([fx, floor + 5, fx, floor + 21],
                   fill=COLOURS["smoke"], width=2)
        boom_x, boom_y = x0 + w * 0.64, y0 + h * 0.34
        explosion(d, boom_x, boom_y, 52,
                  (COLOURS["ember"], COLOURS["ember_hot"],
                   COLOURS["ember_pale"]))
        d.ellipse([boom_x - 16, boom_y - 66, boom_x + 22, boom_y - 30],
                  fill=COLOURS["smoke"])
        d.ellipse([boom_x + 2, boom_y - 80, boom_x + 34, boom_y - 50],
                  fill=COLOURS["smoke"])

    def lead(self):
        top, scene_h = 224, 178
        self.d.rectangle([MARGIN, top, CANVAS - MARGIN, 544],
                         outline=COLOURS["rule"], width=2)
        self.lead_scene(MARGIN + 2, top + 2, CANVAS - MARGIN - 2,
                        top + scene_h)
        y = top + scene_h + 12
        self.d.text((MARGIN + 14, y), "RUSSIA  ·  LEAD STORY",
                    font=self.fonts("label", 20), fill=COLOURS["accent"])
        head = self.fonts("head", 40)
        y += 30
        for line in split_lines(self.d,
                                "Blast kills 5 at nuclear centre".split(),
                                head, INNER_W - 28):
            self.d.text((MARGIN + 14, y), line, font=head,
                        fill=COLOURS["text"])
            y += 48
        deck = ("Munitions blast at Sarov, Russia's top nuclear "
                "research site — officials say there is no "
                "radiation risk.")
        body = self.fonts("plain", 20)
        for line in split_lines(self.d, deck.split(), body,
                                INNER_W - 28):
            self.d.text((MARGIN + 14, y), line, font=body,
                        fill=COLOURS["grey"])
            y += 26

    # -- card scenes ---------------------------------------------------
    def scene_kyiv(self, x0, y0, x1, y1):
        d = self.d
        d.rectangle([x0, y0, x1, y1], fill=(56, 60, 90))
        w, h = x1 - x0, y1 - y0
        base = y0 + h * 0.8
        for i in range(7):
            tw = w * 0.13
            tx = x0 + 4 + i * (w - 8) / 7
            th = h * (0.34 + ((i * 41) % 23) / 60.0)
            d.rectangle([tx, base - th, tx + tw, base],
                        fill=(36, 39, 64))
            if i % 2 == 0:
                d.rectangle([tx + 5, base - th + 10, tx + 11,
                             base - th + 17], fill=COLOURS["ember_hot"])
        d.rectangle([x0, base, x1, y1], fill=(26, 28, 48))
        explosion(d, x0 + w * 0.7, y0 + h * 0.3, 22,
                  (COLOURS["ember"], COLOURS["ember_hot"],
                   COLOURS["ember_pale"]))

    def scene_papua(self, x0, y0, x1, y1):
        d = self.d
        d.rectangle([x0, y0, x1, y1], fill=(50, 39, 33))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        # flame as three stacked ellipses, widest at the bottom
        for dy, rw, rh, colour in ((16, 27, 20, COLOURS["ember"]),
                                   (2, 19, 17, COLOURS["ember_hot"]),
                                   (-12, 10, 13, COLOURS["ember_pale"])):
            d.ellipse([cx - rw, cy + dy - rh, cx + rw, cy + dy + rh],
                      fill=colour)
        for k in range(3):
            yy = y1 - 13 - k * 10
            d.line([x0 + 10, yy, x1 - 10, yy],
                   fill=COLOURS["smoke"], width=3)

    def scene_flags(self, x0, y0, x1, y1):
        d = self.d
        d.rectangle([x0, y0, x1, y1], fill=(228, 223, 210))
        w, h = x1 - x0, y1 - y0
        for frac in (0.26, 0.78):
            px = x0 + w * frac
            d.line([px, y0 + 10, px, y1 - 8], fill=COLOURS["text"],
                   width=3)
        # North Korea hangs from the left pole, drawn first
        fx, fy = x0 + w * 0.28, y0 + 12
        fw, fh = w * 0.4, h * 0.44
        bands = ((0.0, 0.2, COLOURS["flag_blue"]),
                 (0.2, 0.36, COLOURS["white"]),
                 (0.36, 0.64, COLOURS["flag_red"]),
                 (0.64, 0.8, COLOURS["white"]),
                 (0.8, 1.0, COLOURS["flag_blue"]))
        for a, b, colour in bands:
            d.rectangle([fx, fy + fh * a, fx + fw, fy + fh * b],
                        fill=colour)
        d.ellipse([fx + fw * 0.34, fy + fh * 0.3, fx + fw * 0.58,
                   fy + fh * 0.7], fill=COLOURS["white"])
        d.ellipse([fx + fw * 0.42, fy + fh * 0.41, fx + fw * 0.5,
                   fy + fh * 0.59], fill=COLOURS["flag_red"])
        # China from the right pole
        gx, gy = x0 + w * 0.06, y0 + 12
        gw, gh = w * 0.4, h * 0.44
        d.rectangle([gx, gy, gx + gw, gy + gh],
                    fill=COLOURS["flag_red"])
        d.ellipse([gx + 5, gy + 5, gx + 15, gy + 15],
                  fill=COLOURS["gold"])
        for sx, sy in ((0.6, 0.14), (0.72, 0.28), (0.72, 0.46),
                       (0.58, 0.58)):
            d.ellipse([gx + sx * gw - 3, gy + sy * gh - 3,
                       gx + sx * gw + 3, gy + sy * gh + 3],
                      fill=COLOURS["gold"])

    def scene_globe(self, x0, y0, x1, y1):
        d = self.d
        d.rectangle([x0, y0, x1, y1], fill=(228, 223, 210))
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 + 5
        r = min(x1 - x0, y1 - y0) / 2 - 9
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=COLOURS["sea"])
        for shrink in (0.62, 0.3):
            d.ellipse([cx - r * shrink, cy - r, cx + r * shrink,
                       cy + r], outline=(46, 88, 116), width=2)
        d.line([cx - r, cy, cx + r, cy], fill=(46, 88, 116), width=2)
        d.ellipse([cx - r * 0.52, cy - r * 0.58, cx + r * 0.2,
                   cy - r * 0.08], fill=COLOURS["land"])
        d.ellipse([cx - r * 0.24, cy + r * 0.14, cx + r * 0.55,
                   cy + r * 0.58], fill=COLOURS["land"])
        for k in range(3):
            wx = cx - r * 0.55 + k * r * 0.55
            pts = [(wx + 6 * math.sin((yy - (cy - r - 22)) / 4.5), yy)
                   for yy in range(int(cy - r - 22), int(cy - r - 1))]
            d.line(pts, fill=COLOURS["accent"], width=4)

    def cards(self):
        top, bottom = 560, 856
        gap = 15
        width = (INNER_W - gap * 3) // 4
        stories = (
            ("UKRAINE", "Strikes kill 25 in Kyiv",
             "Russian strikes hit Kyiv; the German embassy "
             "is damaged.", self.scene_kyiv),
            ("INDONESIA · PAPUA", "Riots over self-rule kill 62",
             "Unrest in Papua leaves 62 dead, police say, "
             "in the worst violence in years.", self.scene_papua),
            ("EAST ASIA", "Kim ends China state visit",
             "Kim Jong Un returns to Pyongyang after talks "
             "with Xi Jinping; ties to tighten.", self.scene_flags),
            ("CLIMATE · UN", "Strongest El Nino on record",
             "UN: the record El Nino persists into 2027, "
             "prolonging extremes.", self.scene_globe),
        )
        for i, (kicker, headline, deck, scene) in enumerate(stories):
            x0 = MARGIN + i * (width + gap)
            x1 = x0 + width
            self.d.rectangle([x0, top, x1, bottom],
                             outline=COLOURS["rule"], width=2)
            scene(self.d, x0 + 2, top + 2, x1 - 2, top + 100)
            tx, tw = x0 + 11, width - 22
            kick_font = self.fonts("label", 14)
            kick = kicker
            while (self.d.textlength(kick, font=kick_font) > tw
                   and len(kick) > 4):
                kick = kick[:-1]
            self.d.text((tx, top + 110), kick, font=kick_font,
                        fill=COLOURS["accent"])
            y = top + 132
            head_font = self.fonts("head", 21)
            for line in split_lines(self.d, headline.split(),
                                    head_font, tw)[:2]:
                self.d.text((tx, y), line, font=head_font,
                            fill=COLOURS["text"])
                y += 26
            deck_font = self.fonts("plain", 14)
            for line in split_lines(self.d, deck.split(),
                                    deck_font, tw)[:3]:
                self.d.text((tx, y), line, font=deck_font,
                            fill=COLOURS["grey"])
                y += 18

    def ticker(self):
        top, bottom = 872, 950
        self.d.rectangle([MARGIN, top, CANVAS - MARGIN, bottom],
                         fill=COLOURS["band"])
        self.d.text((MARGIN + 14, top + 9), "ALSO TODAY",
                    font=self.fonts("label", 20),
                    fill=COLOURS["ember_hot"])
        items = ("Gaza floods swamp camps  ·  RBI lifts repo rate "
                 "to 6%  ·  Wong appeals 10-year sentence")
        font = self.fonts("plain", 20)
        y = top + 37
        for line in split_lines(self.d, items.split(), font,
                                INNER_W - 28):
            self.d.text((MARGIN + 14, y), line, font=font,
                        fill=COLOURS["band_text"])
            y += 24

    def footer(self):
        self.centred_text(
            962,
            "THE WORLD  ·  SATURDAY 5 DECEMBER 2026  ·  Sarov  ·  "
            "Kyiv  ·  Papua  ·  Beijing  ·  Geneva",
            self.fonts("plain", 16), COLOURS["grey"])

    def render(self, path):
        self.masthead()
        self.lead()
        self.cards()
        self.ticker()
        self.footer()
        self.img.save(path, format="PNG", optimize=True)
        return os.path.getsize(path)


def build():
    folder = os.path.dirname(os.path.abspath(__file__))
    target = os.path.join(folder, "entry.png")
    size = Page().render(target)
    print("wrote %s (%d bytes)" % (target, size))


if __name__ in ("__main__",): build()

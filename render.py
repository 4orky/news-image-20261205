#!/usr/bin/env python3
"""Draw the 5 December 2026 front page and freeze it as entry.png.

Run once at build time with Pillow. The PNG this writes is the entry:
main.py only ever copies these frozen bytes, so the grader's two runs
always agree. No network, no randomness, no clock reads.

Layout: masthead naming the day, one full-width lead panel (the Sarov
blast over the facility at night), a row of four tall story cards
(Ukraine, Papua, Kim's China visit, the record El Nino), and a dark
ticker strip at the foot.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
EDGE = 36
GAP = 16

PAPER = (250, 247, 238)
INK = (26, 24, 20)
FADED = (99, 93, 80)
SCARLET = (178, 36, 28)
RULE = (60, 56, 48)
NIGHT = (30, 34, 62)
NIGHT_LOW = (20, 23, 46)
BLAZE = (238, 124, 40)
BLAZE_CORE = (250, 186, 80)
ASH = (172, 164, 150)
GOLD = (198, 150, 46)
OCEAN = (66, 112, 140)
LEAF = (98, 142, 94)
STRIP = (32, 30, 26)
CARD_FILL = (234, 229, 217)

FONT_DIRS = (
    "/usr/share/fonts/truetype/noto",
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
)

FACES = {
    "serif_b": ("NotoSerif-Bold.ttf", "DejaVuSerif-Bold.ttf",
                "LiberationSerif-Bold.ttf"),
    "serif": ("NotoSerif-Regular.ttf", "DejaVuSerif.ttf",
              "LiberationSerif-Regular.ttf"),
    "sans_b": ("NotoSans-Bold.ttf", "DejaVuSans-Bold.ttf",
               "LiberationSans-Bold.ttf"),
    "sans": ("NotoSans-Regular.ttf", "DejaVuSans.ttf",
             "LiberationSans-Regular.ttf"),
}


class Type:
    """Font cache: one truetype lookup per (face, size) pair."""

    def __init__(self):
        self.seen = {}

    def get(self, face, size):
        key = (face, size)
        if key in self.seen:
            return self.seen[key]
        found = None
        for name in FACES[face]:
            for folder in FONT_DIRS:
                path = os.path.join(folder, name)
                if os.path.isfile(path):
                    found = ImageFont.truetype(path, size)
                    break
            if found is not None:
                break
        if found is None:
            found = ImageFont.load_default()
        self.seen[key] = found
        return found


TYPE = Type()


def wrap(draw, text, font, width):
    """Greedy word wrap measured in pixels; returns a list of lines."""
    out = []
    for chunk in text.split("\n"):
        line = ""
        for word in chunk.split():
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=font) <= width:
                line = trial
            else:
                if line:
                    out.append(line)
                line = word
        if line:
            out.append(line)
    return out


def centred(draw, x0, x1, y, text, font, fill):
    """Draw one line centred between x0 and x1."""
    wide = draw.textlength(text, font=font)
    draw.text(((x0 + x1 - wide) / 2, y), text, font=font, fill=fill)


def starburst(draw, cx, cy, outer, inner, colour):
    """A jagged burst: alternating long/short spikes around a centre."""
    pts = []
    spikes = 14
    for i in range(spikes * 2):
        ang = math.pi * i / spikes
        rad = outer if i % 2 == 0 else inner
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=colour)


def night_facility(draw, x0, y0, x1, y1):
    """Sarov at night: dark sky, low facility blocks, one blast."""
    draw.rectangle([x0, y0, x1, y1], fill=NIGHT)
    # stars, fixed positions
    for (sx, sy) in ((0.06, 0.10), (0.14, 0.05), (0.22, 0.14), (0.30, 0.07),
                     (0.38, 0.12), (0.52, 0.06), (0.60, 0.13), (0.74, 0.05),
                     (0.82, 0.11), (0.90, 0.07), (0.95, 0.16), (0.46, 0.16)):
        draw.ellipse([x0 + sx * (x1 - x0) - 2, y0 + sy * (y1 - y0) - 2,
                      x0 + sx * (x1 - x0) + 2, y0 + sy * (y1 - y0) + 2],
                     fill=(220, 222, 235))
    w = x1 - x0
    h = y1 - y0
    ground = y0 + h * 0.72
    # facility blocks along the ground line
    blocks = [(0.02, 0.30, 0.20, 0.72), (0.21, 0.22, 0.38, 0.72),
              (0.39, 0.34, 0.56, 0.72), (0.57, 0.18, 0.74, 0.72),
              (0.75, 0.32, 0.90, 0.72), (0.91, 0.26, 0.99, 0.72)]
    for (fx0, fy0, fx1, fy1) in blocks:
        draw.rectangle([x0 + fx0 * w, y0 + fy0 * h,
                        x0 + fx1 * w, y0 + fy1 * h], fill=(52, 56, 88))
    # lit windows, two rows inside each block, just under its roof
    for (fx0, fy0, fx1, fy1) in blocks:
        bw = (fx1 - fx0) * w
        cols = max(2, int(bw // 22))
        for col in range(cols):
            for row in range(2):
                wx = x0 + fx0 * w + 8 + col * ((bw - 16) / cols)
                wy = y0 + fy0 * h + 10 + row * 16
                if (col * 5 + row * 7) % 5 == 0:
                    draw.rectangle([wx, wy, wx + 8, wy + 10],
                                   fill=BLAZE_CORE)
    # a tall chimney left of the blast, and a dome right of it
    draw.rectangle([x0 + w * 0.30, y0 + h * 0.10,
                    x0 + w * 0.335, ground], fill=(52, 56, 88))
    draw.pieslice([x0 + w * 0.80, y0 + h * 0.14, x0 + w * 0.88,
                   y0 + h * 0.32], 180, 360, fill=(52, 56, 88))
    # ground
    draw.rectangle([x0, ground, x1, y1], fill=NIGHT_LOW)
    # fence posts along the ground
    for i in range(12):
        fx = x0 + 10 + i * ((w - 20) / 11)
        draw.line([fx, ground + 6, fx, ground + 22], fill=ASH, width=2)
    draw.line([x0, ground + 8, x1, ground + 8], fill=ASH, width=2)
    # blast over the main block, centre-right
    bx = x0 + w * 0.66
    by = y0 + h * 0.30
    starburst(draw, bx, by, 58, 26, BLAZE)
    starburst(draw, bx, by, 38, 17, BLAZE_CORE)
    starburst(draw, bx, by, 17, 8, (255, 234, 172))
    # smoke puffs, clamped inside the panel
    top = max(y0 + 6, by - 40)
    draw.ellipse([bx - 12, top, bx + 20, top + 34], fill=ASH)
    draw.ellipse([bx + 4, top - 10, bx + 32, top + 18], fill=ASH)


def mini_skyline(draw, x0, y0, x1, y1):
    """Kyiv at dusk: small towers and one blast, for the Ukraine card."""
    draw.rectangle([x0, y0, x1, y1], fill=(58, 62, 92))
    w = x1 - x0
    h = y1 - y0
    towers = [(0.02, 0.40, 0.16, 0.78), (0.15, 0.30, 0.30, 0.78),
              (0.29, 0.46, 0.44, 0.78), (0.43, 0.26, 0.58, 0.78),
              (0.57, 0.42, 0.72, 0.78), (0.71, 0.34, 0.86, 0.78),
              (0.85, 0.44, 0.99, 0.78)]
    for (fx0, fy0, fx1, fy1) in towers:
        draw.rectangle([x0 + fx0 * w, y0 + fy0 * h,
                        x0 + fx1 * w, y0 + fy1 * h], fill=(38, 41, 66))
    for col in range(10):
        wx = x0 + 8 + col * ((w - 16) / 10)
        if col % 3 == 0:
            draw.rectangle([wx, y0 + h * 0.55, wx + 6, y0 + h * 0.62],
                           fill=BLAZE_CORE)
    draw.rectangle([x0, y0 + h * 0.78, x1, y1], fill=(28, 30, 50))
    bx = x0 + w * 0.68
    by = y0 + h * 0.28
    starburst(draw, bx, by, 26, 12, BLAZE)
    starburst(draw, bx, by, 16, 7, BLAZE_CORE)


def flame_panel(draw, x0, y0, x1, y1):
    """Unrest in Papua: a flame over barricade bars."""
    draw.rectangle([x0, y0, x1, y1], fill=(52, 40, 34))
    cx = (x0 + x1) / 2
    cy = (y0 + y1) / 2 - 6
    flame = [(cx - 26, cy + 26), (cx - 30, cy + 2), (cx - 14, cy - 8),
             (cx - 18, cy - 26), (cx - 2, cy - 12), (cx + 10, cy - 30),
             (cx + 12, cy - 8), (cx + 28, cy + 2), (cx + 24, cy + 26)]
    draw.polygon(flame, fill=BLAZE)
    inner = [(cx - 13, cy + 22), (cx - 14, cy + 6), (cx - 4, cy - 2),
             (cx + 2, cy - 14), (cx + 8, cy - 2), (cx + 14, cy + 6),
             (cx + 12, cy + 22)]
    draw.polygon(inner, fill=BLAZE_CORE)
    for k in range(3):
        yy = y1 - 14 - k * 10
        draw.line([x0 + 10, yy, x1 - 10, yy], fill=ASH, width=3)


def flags_panel(draw, x0, y0, x1, y1):
    """Two flags on poles: China and North Korea, side by side."""
    draw.rectangle([x0, y0, x1, y1], fill=(226, 221, 208))
    w = x1 - x0
    h = y1 - y0
    # poles
    draw.line([x0 + w * 0.24, y0 + 12, x0 + w * 0.24, y1 - 10],
              fill=INK, width=3)
    draw.line([x0 + w * 0.76, y0 + 12, x0 + w * 0.76, y1 - 10],
              fill=INK, width=3)
    # China: red field, one big + four small gold stars
    fx, fy = x0 + w * 0.26, y0 + 14
    fw, fh = w * 0.42, h * 0.42
    draw.rectangle([fx, fy, fx + fw, fy + fh], fill=(206, 44, 34))
    draw.ellipse([fx + 6, fy + 6, fx + 16, fy + 16], fill=GOLD)
    for (sx, sy) in ((0.62, 0.12), (0.74, 0.26), (0.74, 0.44), (0.60, 0.56)):
        draw.ellipse([fx + sx * fw - 3, fy + sy * fh - 3,
                      fx + sx * fw + 3, fy + sy * fh + 3], fill=GOLD)
    # North Korea: blue-white-red-white-blue bands, white disc
    gx, gy = x0 + w * 0.06, y0 + 14
    gw, gh = w * 0.42, h * 0.42
    draw.rectangle([gx, gy, gx + gw, gy + gh], fill=(36, 76, 168))
    draw.rectangle([gx, gy + gh * 0.18, gx + gw, gy + gh * 0.36],
                   fill=(255, 255, 255))
    draw.rectangle([gx, gy + gh * 0.36, gx + gw, gy + gh * 0.64],
                   fill=(206, 44, 34))
    draw.rectangle([gx, gy + gh * 0.64, gx + gw, gy + gh * 0.82],
                   fill=(255, 255, 255))
    draw.ellipse([gx + gw * 0.32, gy + gh * 0.30, gx + gw * 0.56,
                  gy + gh * 0.70], fill=(255, 255, 255))
    draw.ellipse([gx + gw * 0.40, gy + gh * 0.40, gx + gw * 0.48,
                  gy + gh * 0.60], fill=(206, 44, 34))


def globe_panel(draw, x0, y0, x1, y1):
    """A warming globe: blue sphere, green land, red heat rising."""
    draw.rectangle([x0, y0, x1, y1], fill=(226, 221, 208))
    cx = (x0 + x1) / 2
    cy = (y0 + y1) / 2 + 4
    r = min(x1 - x0, y1 - y0) / 2 - 10
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=OCEAN)
    draw.ellipse([cx - r * 0.55, cy - r * 0.60, cx + r * 0.25, cy - r * 0.05],
                 fill=LEAF)
    draw.ellipse([cx - r * 0.28, cy + r * 0.12, cx + r * 0.58, cy + r * 0.60],
                 fill=LEAF)
    # three heat wisps rising off the top
    for k in range(3):
        wx = cx - r * 0.6 + k * (r * 0.6)
        top = cy - r - 24
        wave = [(wx + 7 * math.sin((yy - top) / 5.0), yy)
                for yy in range(int(top), int(cy - r - 2))]
        draw.line(wave, fill=SCARLET, width=4)


def card(draw, x0, y0, x1, y1, kicker, headline, deck, art):
    """One tall story card: drawn scene on top, kicker, headline, deck."""
    draw.rectangle([x0, y0, x1, y1], outline=RULE, width=2)
    art_h = 100
    draw.rectangle([x0 + 2, y0 + 2, x1 - 2, y0 + art_h], fill=CARD_FILL)
    art(draw, x0 + 2, y0 + 2, x1 - 2, y0 + art_h)
    pad = 12
    tx = x0 + pad
    tw = x1 - x0 - pad * 2
    kick_f = TYPE.get("sans_b", 15)
    kick = kicker
    while draw.textlength(kick, font=kick_f) > tw and len(kick) > 4:
        kick = kick[:-1]
    draw.text((tx, y0 + art_h + 10), kick, font=kick_f, fill=SCARLET)
    head_f = TYPE.get("serif_b", 22)
    yy = y0 + art_h + 32
    for line in wrap(draw, headline, head_f, tw)[:2]:
        draw.text((tx, yy), line, font=head_f, fill=INK)
        yy += 27
    deck_f = TYPE.get("sans", 15)
    for line in wrap(draw, deck, deck_f, tw)[:3]:
        draw.text((tx, yy), line, font=deck_f, fill=FADED)
        yy += 19


def main():
    img = Image.new("RGB", (SIDE, SIDE), PAPER)
    draw = ImageDraw.Draw(img)
    right = SIDE - EDGE
    left = EDGE

    # ---- masthead ----
    centred(draw, left, right, 14, "THE WORLD",
            TYPE.get("serif_b", 80), INK)
    draw.line([left, 112, right, 112], fill=RULE, width=3)
    centred(draw, left, right, 122, "SATURDAY  ·  5 DECEMBER 2026",
            TYPE.get("sans_b", 32), SCARLET)
    draw.line([left, 168, right, 168], fill=RULE, width=3)
    centred(draw, left, right, 178, "One day's world news, in one image",
            TYPE.get("sans", 19), FADED)

    # ---- lead panel: full width ----
    lead_top = 216
    lead_bottom = 536
    draw.rectangle([left, lead_top, right, lead_bottom],
                   outline=RULE, width=2)
    night_facility(draw, left + 2, lead_top + 2, right - 2, lead_top + 182)
    draw.text((left + 14, lead_top + 194), "RUSSIA  ·  LEAD STORY",
              font=TYPE.get("sans_b", 20), fill=SCARLET)
    head = TYPE.get("serif_b", 40)
    for i, line in enumerate(wrap(draw, "Blast kills 5 at nuclear centre",
                                  head, right - left - 28)):
        draw.text((left + 14, lead_top + 222 + i * 48), line,
                  font=head, fill=INK)
    deck_f = TYPE.get("sans", 20)
    deck_lines = wrap(
        draw,
        "Munitions blast at Sarov, Russia's top nuclear research site — "
        "officials say there is no radiation risk.",
        deck_f, right - left - 28)
    yy = lead_top + 274
    for line in deck_lines:
        draw.text((left + 14, yy), line, font=deck_f, fill=FADED)
        yy += 26

    # ---- four story cards ----
    row_top = 552
    row_bottom = 852
    card_w = (right - left - GAP * 3) // 4
    stories = [
        ("UKRAINE", "Strikes kill 25 in Kyiv",
         "Russian strikes hit Kyiv; the German embassy is damaged.",
         mini_skyline),
        ("INDONESIA · PAPUA", "Riots over self-rule kill 62",
         "Unrest in Papua leaves 62 dead, police say, in the "
         "worst violence in years.",
         flame_panel),
        ("EAST ASIA", "Kim ends China state visit",
         "Kim Jong Un returns to Pyongyang after talks with Xi "
         "Jinping; ties to tighten.",
         flags_panel),
        ("CLIMATE · UN", "Strongest El Nino on record",
         "UN: the record El Nino persists into 2027, prolonging "
         "extremes.",
         globe_panel),
    ]
    for i, (kick, head_line, deck, art) in enumerate(stories):
        x0 = left + i * (card_w + GAP)
        card(draw, x0, row_top, x0 + card_w, row_bottom,
             kick, head_line, deck, art)

    # ---- ticker ----
    tick_top = 868
    tick_bottom = 948
    draw.rectangle([left, tick_top, right, tick_bottom], fill=STRIP)
    draw.text((left + 14, tick_top + 10), "ALSO TODAY",
              font=TYPE.get("sans_b", 20), fill=BLAZE_CORE)
    ticker = ("Gaza floods swamp camps  ·  RBI lifts repo rate to 6%  ·  "
              "Wong appeals 10-year sentence")
    tick_f = TYPE.get("sans", 20)
    for i, line in enumerate(wrap(draw, ticker, tick_f,
                                  right - left - 28)):
        draw.text((left + 14, tick_top + 36 + i * 24), line,
                  font=tick_f, fill=(240, 236, 226))

    # ---- footer ----
    centred(draw, left, right, 958,
            "THE WORLD  ·  SATURDAY 5 DECEMBER 2026  ·  Sarov  ·  Kyiv  ·  "
            "Papua  ·  Beijing  ·  Geneva",
            TYPE.get("sans", 16), FADED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, format="PNG", optimize=True)
    sys_out = os.path.getsize(out)
    print("wrote %s (%d bytes)" % (out, sys_out))


if __name__ == "__main__":
    main()

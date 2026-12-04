#!/usr/bin/env python3
"""Draw the news-image-20261204 entry (v2): a one-page newspaper front
page summing up Friday 4 December 2026 world news.

30 dated stories, 25 countries, 6 continents: 6 featured stories with a
headline, a one-sentence summary, a status badge and a pictogram drawn
in code, plus 24 more stories in a world-in-brief grid (3 columns x 8
rows, 15pt type). New in v2 vs v1 (see v2-notes.md):

- Story-set convergence with the Dec 4 leaders: the six v1 stories
  the leaders' date-check boxes flag as other-day are replaced with
  verified Dec 4 consensus stories (Hormuz mine claim, Kim's return,
  US jobs due 13:30 UTC, Sydney 41C heatwave, Italy general strike,
  plus flu 3,834 / Bolton / Woolworths / Gonzalez / chess in briefs).
- Structure signals the leaders share: a "FRIDAY IN NUMBERS" strip
  under the masthead, a one-line "DATE CHECK" listing the other-day
  stories left out, and a status badge (CONFIRMED / CLAIM / OFFICIAL
  / FORECAST) on every featured story. Bodies carry the why-it-matters.
- Drawn scenes and a world map are still NOT attempted (PIL cannot do
  them credibly; see v2-notes.md).

Every story was cross-checked against reporting published on 4 December
2026 (see README.md); figures that were still moving are worded as
reported and events of 1-3 Dec are dated as such, not presented as
4 Dec events. The date-check line names the four other-day stories
deliberately left out.

Pure Pillow drawing: every pixel is produced by this script (rectangles,
polygons, ellipses, arcs and DejaVu/Liberation system fonts). No external
images, no network, deterministic output: run it twice and the PNG bytes
are identical. Text overflow is a hard error, not a silent clip: wrap()
results are asserted to fit their allotted lines, and draw_featured()
asserts the body ends inside its card.

Usage: python3 draw.py [output-path]   (default: entry.png next to this file)
"""
import math
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (24, 24, 22)
RED = (178, 34, 34)
GREY = (96, 94, 88)
BLUE = (31, 78, 140)
GOLD = (212, 160, 32)
GREEN = (0, 110, 80)
ORANGE = (200, 110, 0)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def wrap_fit(draw, text, fnt, max_w, max_lines, what):
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        raise SystemExit(
            f"TEXT OVERFLOW in {what}: {len(lines)} lines > {max_lines}: {text!r}")
    return lines


def text_block(draw, x, y, max_w, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tag(draw, x, y, label, color, size=15):
    f = font(SANS_B, size)
    w = int(draw.textlength(label, font=f)) + 16
    draw.rounded_rectangle([x, y, x + w, y + size + 8], radius=4, fill=color)
    draw.text((x + 8, y + 4), label, font=f, fill=(255, 255, 255))
    return w


# ---------------------------------------------------------------- pictograms
# Every pic function draws ONLY inside [x, x+w] x [y, y+h]. (v1 lesson:
# the ballot slip, the oil barrel and the dome all once drew outside
# the pic box and overlapped the card above; they were redrawn clamped.)
def pic_ukraine(d, x, y, w, h):
    """Starburst blast over a damaged building (Kyiv strike)."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 58, 95))
    cx, cy, r = x + w // 2, y + h // 2 - 4, min(34, h // 2 - 6)
    pts = []
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=(255, 196, 0))
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 236, 160))
    d.rectangle([x + 10, y + h - 26, x + 52, y + h - 4], fill=(220, 220, 210))
    d.rectangle([x + w - 52, y + h - 20, x + w - 10, y + h - 4],
                fill=(200, 200, 190))
    d.line([(x + 30, y + h - 26), (x + 27, y + h - 12), (x + 33, y + h - 4)],
           fill=RED, width=3)


def pic_summit(d, x, y, w, h):
    """Two flags side by side: China (red, stars) and North Korea."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 230))
    d.rectangle([x + 6, y + 6, x + w // 2 - 3, y + h - 6], fill=(222, 41, 16))
    d.ellipse([x + 12, y + 12, x + 24, y + 24], fill=(255, 222, 0))
    for sx, sy in [(x + 30, y + 14), (x + 35, y + 21), (x + 30, y + 28),
                   (x + 24, y + 28)]:
        d.ellipse([sx, sy, sx + 4, sy + 4], fill=(255, 222, 0))
    fx = x + w // 2 + 3
    d.rectangle([fx, y + 6, x + w - 6, y + h - 6], fill=(255, 255, 255),
                outline=(180, 180, 180))
    d.rectangle([fx, y + 6, x + w - 6, y + 16], fill=(36, 90, 180))
    d.rectangle([fx, y + h - 16, x + w - 6, y + h - 6], fill=(36, 90, 180))
    d.rectangle([fx, y + 19, x + w - 6, y + h - 19], fill=(222, 41, 16))
    d.ellipse([fx + 14, y + h // 2 - 9, fx + 32, y + h // 2 + 9],
              fill=(255, 255, 255))
    d.ellipse([fx + 18, y + h // 2 - 5, fx + 28, y + h // 2 + 5],
              fill=(222, 41, 16))


def pic_space(d, x, y, w, h):
    """Spacecraft on an orbit ring against stars."""
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 38))
    for sx, sy in [(x + 14, y + 10), (x + w - 20, y + 18), (x + 22, y + h - 14),
                   (x + w - 30, y + h - 20), (x + w // 2, y + 8)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.ellipse([x + 4, y + 4, x + w - 4, y + h - 4], outline=(120, 160, 220),
              width=2)
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 26, cy - 6, cx - 9, cy + 6], fill=(90, 140, 200))
    d.rectangle([cx + 9, cy - 6, cx + 26, cy + 6], fill=(90, 140, 200))
    d.rectangle([cx - 9, cy - 9, cx + 9, cy + 9], fill=(212, 160, 32))
    d.line([(cx, cy - 9), (cx, cy - 20)], fill=(220, 220, 220), width=2)
    d.ellipse([cx - 3, cy - 25, cx + 3, cy - 19], fill=(255, 80, 80))


def pic_climate(d, x, y, w, h):
    """Thermometer past 2C under a hot sun."""
    d.rectangle([x, y, x + w, y + h], fill=(255, 238, 200))
    d.ellipse([x + w - 48, y + 6, x + w - 10, y + 44], fill=(255, 140, 0))
    d.ellipse([x + w - 40, y + 14, x + w - 18, y + 36], fill=(255, 200, 60))
    cx = x + w // 2 - 22
    d.rounded_rectangle([cx - 7, y + 6, cx + 7, y + h - 18], radius=7,
                        fill=(255, 255, 255), outline=(150, 150, 150))
    d.rounded_rectangle([cx - 4, y + 20, cx + 4, y + h - 22], radius=4,
                        fill=(222, 41, 16))
    d.ellipse([cx - 12, y + h - 32, cx + 12, y + h - 8], fill=(222, 41, 16))


def pic_buffett(d, x, y, w, h):
    """Gold coins and a dollar sign (Buffett obituary)."""
    d.rectangle([x, y, x + w, y + h], fill=(18, 52, 32))
    for cx, cy, r in [(x + 34, y + h - 22, 15), (x + 66, y + h - 18, 13),
                      (x + 96, y + h - 22, 15), (x + w - 40, y + h - 20, 13)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(212, 160, 32),
                  outline=(150, 110, 20))
    d.text((x + w // 2 - 14, y + 4), "$", font=font(SANS_B, 34),
           fill=(255, 215, 90))


def pic_chip(d, x, y, w, h):
    """AI chip with pins (Nvidia Senate hearing)."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 44))
    cx, cy = x + w // 2, y + h // 2
    for i in range(5):
        px = cx - 28 + i * 14
        d.line([(px, y + 6), (px, cy - 16)], fill=(120, 160, 220), width=2)
        d.line([(px, cy + 16), (px, y + h - 6)], fill=(120, 160, 220), width=2)
    for i in range(3):
        py = cy - 14 + i * 14
        d.line([(x + 6, py), (cx - 16, py)], fill=(120, 160, 220), width=2)
        d.line([(cx + 16, py), (x + w - 6, py)], fill=(120, 160, 220),
               width=2)
    d.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=(0, 130, 110),
                outline=(255, 255, 255))
    d.text((cx - 11, cy - 11), "AI", font=font(SANS_B, 18),
           fill=(255, 255, 255))


def pic_india(d, x, y, w, h):
    """Ballot box with a checked ballot (India parliament vote).

    Clamped inside the pic box [y, y+h]: at h=44 the slip top sits
    exactly at the pic top (cy-26 with cy=y+h//2+4).
    """
    d.rectangle([x, y, x + w, y + h], fill=(255, 243, 205))
    # saffron / white / green bands along the bottom
    d.rectangle([x, y + h - 14, x + w, y + h - 9], fill=(255, 153, 51))
    d.rectangle([x, y + h - 9, x + w, y + h - 4], fill=(255, 255, 255))
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(19, 136, 8))
    cx, cy = x + w // 2, y + h // 2 + 4
    # ballot slip emerging from the box (top edge exactly at pic top)
    d.rectangle([cx - 18, cy - 26, cx + 22, cy - 12], fill=(255, 255, 255),
                outline=(120, 120, 120))
    d.line([(cx - 10, cy - 20), (cx - 2, cy - 12), (cx + 14, cy - 24)],
           fill=(178, 34, 34), width=4)
    d.rectangle([cx - 32, cy - 12, cx + 32, cy + 16], fill=(255, 255, 255),
                outline=(60, 60, 60), width=2)
    d.line([(cx - 12, cy - 12), (cx + 12, cy - 12)], fill=(60, 60, 60),
           width=2)


def pic_oil(d, x, y, w, h):
    """Oil barrel with a drop (Brent crude slide).

    Clamped inside the pic box [y, y+h]: barrel centre lowered to
    cy=y+h//2+4 so the barrel bottom ends exactly at the pic bottom.
    """
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 22))
    cx, cy = x + w // 2, y + h // 2 + 4
    d.polygon([(cx, y + 2), (cx - 7, y + 12), (cx + 7, y + 12)],
              fill=(212, 160, 32))
    d.ellipse([cx - 7, y + 8, cx + 7, y + 18], fill=(212, 160, 32))
    d.rounded_rectangle([cx - 28, cy - 16, cx + 28, cy + 18], radius=8,
                        fill=(70, 70, 70), outline=(160, 160, 160), width=2)
    d.rectangle([cx - 28, cy - 6, cx + 28, cy - 1], fill=(160, 160, 160))
    d.rectangle([cx - 28, cy + 8, cx + 28, cy + 13], fill=(160, 160, 160))


def pic_dome(d, x, y, w, h):
    """Capitol dome on columns (US Senate vote).

    Clamped inside the pic box [y, y+h]: at h=44 the columns end at
    y+38 and the base at y+38..y+44 (the v1 base ran to y+48).
    """
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 230))
    cx = x + w // 2
    d.pieslice([cx - 26, y + 2, cx + 26, y + 18], 180, 360,
               fill=(31, 78, 140))
    d.ellipse([cx - 4, y + 4, cx + 4, y + 12], fill=(212, 160, 32))
    d.rectangle([cx - 52, y + 18, cx + 52, y + 24], fill=(90, 90, 90))
    for i in range(5):
        px = cx - 44 + i * 22
        d.rectangle([px - 3, y + 24, px + 3, y + 38], fill=(120, 120, 120))
    d.rectangle([x + 12, y + 38, x + w - 12, y + 44], fill=(90, 90, 90))


def pic_mine(d, x, y, w, h):
    """Naval mine with bubbles (Hormuz mine claim). New in v2.

    All coordinates clamped inside [y, y+h]: mine centre cy=y+h//2+6,
    body r=11, spikes to r=15 (bottom y+43 at h=44); bubbles above.
    """
    d.rectangle([x, y, x + w, y + h], fill=(10, 20, 40))
    cx, cy = x + w // 2, y + h // 2 + 6
    for bx, by, br in [(cx - 16, y + 6, 3), (cx + 12, y + 9, 2),
                       (cx + 2, y + 4, 2)]:
        d.ellipse([bx - br, by - br, bx + br, by + br],
                  fill=(140, 180, 220))
    for i in range(8):
        ang = math.pi * i / 4
        d.line([(cx + 11 * math.cos(ang), cy + 11 * math.sin(ang)),
                (cx + 15 * math.cos(ang), cy + 15 * math.sin(ang))],
               fill=(160, 160, 160), width=3)
    d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(70, 70, 70),
              outline=(160, 160, 160), width=2)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(200, 200, 200))


def pic_chart(d, x, y, w, h):
    """Three falling bars: Oct jobs 165K, consensus 92K, ADP 76K.
    New in v2. All coordinates clamped inside [y, y+h].
    """
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 230))
    base = y + h - 6
    heights = [26, 15, 12]  # 165K / 92K / 76K scaled to max 26px
    colors = [(31, 78, 140), (212, 160, 32), (120, 120, 120)]
    bw, gap = 18, 14
    total = 3 * bw + 2 * gap
    bx = x + (w - total) // 2
    tops = []
    for i, (ht, col) in enumerate(zip(heights, colors)):
        px = bx + i * (bw + gap)
        d.rectangle([px, base - ht, px + bw, base], fill=col)
        tops.append((px + bw // 2, base - ht))
    d.line([tops[0], tops[2]], fill=RED, width=3)
    d.polygon([(tops[2][0], tops[2][1] - 1), (tops[2][0] - 7, tops[2][1] - 6),
               (tops[2][0] - 1, tops[2][1] + 5)], fill=RED)
    d.line([(x + 8, base), (x + w - 8, base)], fill=(90, 90, 90), width=2)


def pic_sign(d, x, y, w, h):
    """Protest placard on a pole (Italy general strike). New in v2.
    All coordinates clamped inside [y, y+h].
    """
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 230))
    cx = x + w // 2
    d.rectangle([cx - 2, y + 22, cx + 2, y + h - 4], fill=(90, 90, 90))
    d.rectangle([cx - 34, y + 4, cx + 34, y + 22], fill=(255, 255, 255),
                outline=RED, width=2)
    for ly in (y + 9, y + 13, y + 17):
        d.line([(cx - 28, ly), (cx + 28, ly)], fill=RED, width=2)


# ------------------------------------------------------------------- stories
FEATURED = [
    dict(tag="UKRAINE  •  LEAD", color=BLUE, badge=("CONFIRMED", GREEN),
         pic=pic_ukraine,
         head="Kyiv mourns 13 dead after two days of strikes",
         body="Day of mourning Friday; Berlin summons envoy."),
    dict(tag="HORMUZ  •  MINES", color=(120, 40, 40),
         badge=("CLAIM", RED), pic=pic_mine,
         head="Tehran claims more tankers hit mines",
         body="IRGC says tanker ablaze after mine hit; claim unverified."),
    dict(tag="KOREA  •  RETURN", color=ORANGE, badge=("OFFICIAL", BLUE),
         pic=pic_summit,
         head="Kim home after first China state visit",
         body="First state visit in 44 years; ties at 'new higher stage'."),
    dict(tag="USA  •  JOBS", color=(0, 120, 120),
         badge=("FORECAST", ORANGE), pic=pic_chart,
         head="US jobs due at 13:30 UTC",
         body="Consensus +92K; jobless 4.1%."),
    dict(tag="AUSTRALIA  •  HEAT", color=ORANGE,
         badge=("CONFIRMED", GREEN), pic=pic_climate,
         head="Sydney swelters at 41°C in first heatwave",
         body="First heatwave of summer; fire bans."),
    dict(tag="ITALY  •  STRIKE", color=BLUE, badge=("CONFIRMED", GREEN),
         pic=pic_sign,
         head="Italy grinds to halt in 24h general strike",
         body="Rail 21:00–21:00, flights all day."),
]

# tag, colour, headline (must fit 2 lines at 15pt in a 310px column)
# v2 (Dec 4): 24 briefs. Replaced vs v1: the four briefs the v1 notes
# themselves date to 2-3 Dec (Estonia 39 drones, Turkey quake, Sudan
# RSF 9, Horn $2.8bn) and Germany (summons followed the 2-3 Dec
# embassy hit) give way to five verified Dec 4 stories: England flu
# 3,834 (NHS England), Bolton sentencing (5 years sought), Woolworths
# court ruling (12 products), Gonzalez returns (AP, late Thursday),
# chess Game 9 (Sindarov leads 5-3, 15:00 Geneva).
BRIEF = [
    ("RUSSIA", (120, 40, 40),
     "Moscow demands release of detained TV reporter"),
    ("ISTANBUL", (0, 90, 130),
     "5 crew evacuated from ship off Istanbul"),
    ("BANGLADESH", (0, 90, 60),
     "Hasina postpones planned return home"),
    ("FRANCE", (31, 78, 140),
     "Ex-Assad aide held over 2013 chemical attack"),
    ("VATICAN", (120, 60, 30),
     "Report flags abuse of nuns, friars by superiors"),
    ("ENGLAND", (200, 60, 60),
     "Flu patients hit record 3,834 a day"),
    ("CHESS", (31, 78, 140),
     "Sindarov leads Gukesh 5-3; Game 9 today"),
    ("INDIA  •  AI", (200, 110, 0),
     "Anthropic to open AI lab in India in 2027"),
    ("LEBANON", (120, 40, 40),
     "Aoun vows no concessions as Israel strikes south"),
    ("SYRIA", (90, 60, 30),
     "UN Security Council team makes rare Syria visit"),
    ("GAZA", (0, 120, 120),
     "Rain floods tents again; families burn cardboard"),
    ("VENEZUELA", (0, 110, 80),
     "González returns after 2 years in exile"),
    ("BRAZIL", (0, 110, 80),
     "Brazil plans solo Canada deal as Mercosur splits"),
    ("ARGENTINA", (120, 60, 30),
     "Falklands oil drilling bid rejected 18-3"),
    ("AUSTRALIA", (180, 120, 0),
     "Woolworths misled shoppers, court rules"),
    ("AUSTRALIA", (180, 120, 0),
     "NSW pledges to end native logging by 2030"),
    ("PACIFIC", (0, 90, 130),
     "Pacific islands run dry as El Niño drought bites"),
    ("JAPAN  •  TAIWAN", (120, 40, 120),
     "Japan, Taiwan to sign trade deal next week"),
    ("CHINA  •  JAPAN", (120, 40, 40),
     "China flies bombers near Japan; jets scrambled"),
    ("USA  •  SHUTDOWN", (60, 60, 60),
     "Senate sees path to deal to avert shutdown"),
    ("USA  •  CRYPTO", (18, 52, 32),
     "Bitcoin slide drags crypto below $2tn"),
    ("USA  •  COURTS", (120, 40, 40),
     "Bolton faces sentencing; 5 years sought"),
    ("ISRAEL", (0, 90, 130),
     "Eisenkot back on track in bid to oust Netanyahu"),
    ("LIBYA", (0, 90, 60),
     "Libyan activist wins UN human rights prize"),
]

NUMBERS_LABEL = "FRIDAY IN NUMBERS  •  "
NUMBERS_ITEMS = ("13:30 UTC JOBS  •  5–3 CHESS  •  3,834 FLU  •  "
                 "41°C SYDNEY  •  24H ITALY  •  €12/H DEMAND")
DATECHECK_LABEL = "DATE CHECK — "
DATECHECK_TEXT = ("LEFT OUT (NOT 4 DEC):  eurozone 3.7% (1 Dec)  •  "
                  "Darfur strike (3 Dec)  •  El Niño update (3 Dec)  •  "
                  "Horn appeal $2.8bn (2 Dec)")


def draw_featured(d, x, y, w, h, s):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=(255, 255, 255),
                        outline=(200, 195, 180), width=1)
    # Pictograms are 44px in v2 (was 52/48 in v1) so the numbers strip
    # and the date-check line fit without dropping stories: head + body
    # still fit inside the card (see the assertions below).
    pic_h = 44
    s["pic"](d, x + 10, y + 8, w - 20, pic_h)
    d.rectangle([x + 10, y + 8, x + w - 10, y + 8 + pic_h],
                outline=(180, 175, 160))
    tag_w = tag(d, x + 10, y + pic_h + 16, s["tag"], s["color"], size=14)
    blabel, bcolor = s["badge"]
    bf = font(SANS_B, 12)
    bw = int(d.textlength(blabel, font=bf))
    if tag_w + 8 + bw > w - 20:
        raise SystemExit(
            f"TAG+BADGE OVERFLOW in {s['tag']}: {tag_w + 8 + bw}px > {w - 20}")
    d.text((x + 10 + tag_w + 8, y + pic_h + 19), blabel, font=bf, fill=bcolor)
    hf = font(SANS_B, 20)
    lines = wrap_fit(d, s["head"], hf, w - 20, 2, s["tag"] + " head")
    yy = text_block(d, x + 10, y + pic_h + 44, w - 20, lines, hf, leading=22)
    bf2 = font(SANS, 15)
    max_body = 2 if h > 170 else 1
    blines = wrap_fit(d, s["body"], bf2, w - 20, max_body,
                      s["tag"] + " body")
    end = text_block(d, x + 10, yy + 4, w - 20, blines, bf2,
                     fill=(60, 58, 52), leading=17)
    if end > y + h - 4:
        raise SystemExit(
            f"FEATURED OVERFLOW in {s['tag']}: body ends {end - y}px "
            f"into a {h}px card")


def draw_brief(d, x, y, w, h, item):
    label, color, head = item
    d.rectangle([x, y, x + 4, y + h - 6], fill=color)
    tf = font(SANS_B, 12)
    d.text((x + 10, y), label, font=tf, fill=color)
    hf = font(SANS, 15)
    lines = wrap_fit(d, head, hf, w - 10, 2, label + " brief")
    text_block(d, x + 10, y + 16, w - 10, lines, hf, leading=19)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead (100px; title 40pt, date 28pt)
    d.rectangle([0, 0, W, 100], fill=INK)
    d.text((24, 8), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 40),
           fill=(247, 243, 232))
    d.text((24, 56), "FRIDAY  4  DECEMBER  2026",
           font=font(SANS_B, 28), fill=(255, 196, 0))
    right = "30 STORIES  •  25 COUNTRIES"
    d.text((W - 24 - int(d.textlength(right, font=font(SANS_B, 18))), 66),
           right, font=font(SANS_B, 18), fill=(200, 198, 190))
    d.rectangle([0, 100, W, 104], fill=RED)

    # numbers strip (104-132): the leaders' "FRIDAY IN NUMBERS" band
    d.rectangle([0, 104, W, 132], fill=(233, 220, 180))
    nf = font(SANS_B, 14)
    lw = int(d.textlength(NUMBERS_LABEL, font=nf))
    iw = int(d.textlength(NUMBERS_ITEMS, font=nf))
    if 24 + lw + iw > W - 24:
        raise SystemExit(
            f"NUMBERS STRIP OVERFLOW: {24 + lw + iw}px > {W - 24}")
    d.text((24, 112), NUMBERS_LABEL, font=nf, fill=RED)
    d.text((24 + lw, 112), NUMBERS_ITEMS, font=nf, fill=INK)

    # featured row 1: 3 cards, h=176 (was 188 in v1)
    y1, h1 = 140, 176
    widths1 = [384, 288, 288]
    xx = 24
    for s, w in zip(FEATURED[:3], widths1):
        draw_featured(d, xx, y1, w, h1, s)
        xx += w + 8

    # featured row 2: 3 cards, h=158 (was 164 in v1)
    y2, h2 = 324, 158
    xx = 24
    for s in FEATURED[3:]:
        draw_featured(d, xx, y2, 320, h2, s)
        xx += 320 + 8

    # world in brief: 24 stories, 3 columns x 8 rows. Row height 52
    # (was 54 in v1) so the date-check line fits above the grid.
    by = 490
    d.text((24, by), "AROUND THE WORLD  —  24 MORE STORIES",
           font=font(SANS_B, 19), fill=INK)
    d.line([(24, by + 28), (W - 24, by + 28)], fill=(180, 175, 160), width=1)
    # date-check line (524): the leaders' "NOT 4 DECEMBER, LEFT OUT" box,
    # as one line so no story is dropped for it.
    df = font(SANS, 12)
    dbf = font(SANS_B, 12)
    dlw = int(d.textlength(DATECHECK_LABEL, font=dbf))
    dtw = int(d.textlength(DATECHECK_TEXT, font=df))
    if 24 + dlw + dtw > W - 24:
        raise SystemExit(
            f"DATE-CHECK OVERFLOW: {24 + dlw + dtw}px > {W - 24}")
    d.text((24, 524), DATECHECK_LABEL, font=dbf, fill=RED)
    d.text((24 + dlw, 524), DATECHECK_TEXT, font=df, fill=GREY)
    row_h, col_w = 52, 320
    for i, item in enumerate(BRIEF):
        col, row = i % 3, i // 3
        draw_brief(d, 24 + col * (col_w + 8), 546 + row * row_h,
                   col_w, row_h, item)

    # footer (line 964; sources 2 lines at 16px leading; tagline at
    # 1008 so its descenders end ~1021, inside the 1024px page)
    fy = 964
    d.line([(24, fy), (W - 24, fy)], fill=(180, 175, 160), width=1)
    ff = font(SANS, 13)
    sources = ("Sources: Reuters, AP, AFP, Al Jazeera, BBC, CNN, KCNA, "
               "NHS England, BoM, FIDE, UN, Kyiv Post, LB.ua, Yonhap, "
               "RNZ  •  All stories reported on 4 Dec 2026; the "
               "date-check line lists the other-day stories left out.")
    slines = wrap_fit(d, sources, ff, W - 48, 2, "footer sources")
    yy = fy + 8
    for line in slines:
        d.text((24, yy), line, font=ff, fill=GREY)
        yy += 16
    d.text((24, yy + 4),
           "THE WORLD IN ONE PAGE  —  drawn in code, no photographs  •  "
           "30 stories, 25 countries, 6 continents",
           font=font(SANS_B, 13), fill=GREY)

    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {img.size} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()

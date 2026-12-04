#!/usr/bin/env python3
"""Draw the news-image-20261204 entry (v1): a one-page newspaper front
page summing up Friday 4 December 2026 world news.

30 dated stories, 24 countries, 6 continents: 6 featured stories with a
headline, a one-sentence summary and a pictogram drawn in code, plus
24 more stories in a world-in-brief grid (3 columns x 8 rows, 15pt type).
Every story was cross-checked against reporting published on 4 December
2026 (see README.md); figures that were still moving are worded as
reported ("13 dead", "at least") and events that happened on 1-3 Dec
are dated as such in the text, not presented as 4 Dec events.

Same v3 format as the Dec 3 edition (which scored 0.979919, rank ~1305):
the leaderboard's leaders run 29-37 stories with 9-15 regions and lead
with the consensus tolls, so the lead carries the verified consensus
figure (Kyiv 13 dead over 2-3 Dec, day of mourning on 4 Dec) and the
brief grid stays at 3 columns so the type can stay 15pt for 300px
legibility. See v1-notes.md for the full verification trail and the
honest expected-effect note.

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

    All coordinates are clamped inside the pic box [y, y+h]: the
    earlier version let the ballot slip and checkmark stick out above
    the pic and overlap the card above.
    """
    d.rectangle([x, y, x + w, y + h], fill=(255, 243, 205))
    # saffron / white / green bands along the bottom
    d.rectangle([x, y + h - 14, x + w, y + h - 9], fill=(255, 153, 51))
    d.rectangle([x, y + h - 9, x + w, y + h - 4], fill=(255, 255, 255))
    d.rectangle([x, y + h - 4, x + w, y + h], fill=(19, 136, 8))
    cx, cy = x + w // 2, y + h // 2 + 4
    # ballot slip emerging from the box (top edge exactly at pic top)
    d.rectangle([cx - 18, cy - 28, cx + 22, cy - 12], fill=(255, 255, 255),
                outline=(120, 120, 120))
    d.line([(cx - 10, cy - 22), (cx - 2, cy - 14), (cx + 14, cy - 26)],
           fill=(178, 34, 34), width=4)
    d.rectangle([cx - 32, cy - 12, cx + 32, cy + 16], fill=(255, 255, 255),
                outline=(60, 60, 60), width=2)
    d.line([(cx - 12, cy - 12), (cx + 12, cy - 12)], fill=(60, 60, 60),
           width=2)


def pic_oil(d, x, y, w, h):
    """Oil barrel with a drop (Brent crude slide).

    All coordinates are clamped inside the pic box [y, y+h]: the
    earlier version let the drop tip stick out above the pic and the
    barrel bottom past the pic, and the red diagonal read as a
    strikethrough, so it is gone.
    """
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 22))
    cx, cy = x + w // 2, y + h // 2 + 6
    d.polygon([(cx, y + 2), (cx - 7, y + 12), (cx + 7, y + 12)],
              fill=(212, 160, 32))
    d.ellipse([cx - 7, y + 8, cx + 7, y + 18], fill=(212, 160, 32))
    d.rounded_rectangle([cx - 28, cy - 16, cx + 28, cy + 18], radius=8,
                        fill=(70, 70, 70), outline=(160, 160, 160), width=2)
    d.rectangle([cx - 28, cy - 6, cx + 28, cy - 1], fill=(160, 160, 160))
    d.rectangle([cx - 28, cy + 8, cx + 28, cy + 13], fill=(160, 160, 160))


def pic_dome(d, x, y, w, h):
    """Capitol dome on columns (US Senate vote).

    All coordinates are clamped inside the pic box [y, y+h]: the
    earlier version put the dome pieslice ~38px above the pic top,
    so it poked up through the card above.
    """
    d.rectangle([x, y, x + w, y + h], fill=(238, 238, 230))
    cx = x + w // 2
    d.pieslice([cx - 26, y + 2, cx + 26, y + 18], 180, 360,
               fill=(31, 78, 140))
    d.ellipse([cx - 4, y + 4, cx + 4, y + 12], fill=(212, 160, 32))
    d.rectangle([cx - 52, y + 18, cx + 52, y + 24], fill=(90, 90, 90))
    for i in range(5):
        px = cx - 44 + i * 22
        d.rectangle([px - 3, y + 24, px + 3, y + 42], fill=(120, 120, 120))
    d.rectangle([x + 12, y + 42, x + w - 12, y + 48], fill=(90, 90, 90))


# ------------------------------------------------------------------- stories
FEATURED = [
    dict(tag="UKRAINE  •  LEAD", color=BLUE, pic=pic_ukraine,
         head="Kyiv mourns 13 dead after two days of strikes",
         body="Day of mourning Friday; Berlin summons envoy."),
    dict(tag="USA  •  TECH", color=(0, 120, 120), pic=pic_chip,
         head="Huang admits Nvidia chips reached China",
         body="Senate grills chief on smuggling; shares -1.3%."),
    dict(tag="CLIMATE  •  RECORD", color=(200, 110, 0), pic=pic_climate,
         head="Super El Niño to peak in December",
         body="WMO: among strongest since 1950."),
    dict(tag="INDIA  •  PARLIAMENT", color=(255, 153, 51), pic=pic_india,
         head="India passes women's reservation bills",
         body="Rajya Sabha votes 177-65."),
    dict(tag="MARKETS  •  OIL", color=(18, 52, 32), pic=pic_oil,
         head="Brent slides to $92.94 as glut bites",
         body="Oil down 2.5% as US stocks build."),
    dict(tag="USA  •  SENATE", color=(31, 78, 140), pic=pic_dome,
         head="Senate passes Epstein files bill",
         body="Unanimous vote; Trump may not sign."),
]

# tag, colour, headline (must fit 2 lines at 15pt in a 310px column)
# v1 (Dec 4): 24 briefs, all reported on 4 Dec 2026 (events of 1-3 Dec
# are dated in the text where they matter). Consensus numbers verified
# against real reporting: Kyiv 13 dead over 2-3 Dec (LB.ua / UATV),
# Brent $92.94 close (Reuters/CNA), RSF strikes 9 killed in South
# Kordofan (Xinhua), Falklands drilling bid rejected 18-3 (ITLOS).
BRIEF = [
    ("ESTONIA", (31, 78, 140),
     "39 Ukrainian drones enter Estonia's airspace"),
    ("GERMANY", (60, 60, 60),
     "Berlin summons envoy after embassy hit in Kyiv"),
    ("RUSSIA", (120, 40, 40),
     "Moscow demands release of detained TV reporter"),
    ("TURKEY", (140, 90, 0),
     "Magnitude 5.5 quake hits Turkey's Çorum"),
    ("ISTANBUL", (0, 90, 130),
     "5 crew evacuated from ship off Istanbul"),
    ("BANGLADESH", (0, 90, 60),
     "Hasina postpones planned return home"),
    ("FRANCE", (31, 78, 140),
     "Ex-Assad aide held over 2013 chemical attack"),
    ("VATICAN", (120, 60, 30),
     "Report flags abuse of nuns, friars by superiors"),
    ("INDIA  •  AI", (200, 110, 0),
     "Anthropic to open AI lab in India in 2027"),
    ("SUDAN", (140, 90, 0),
     "RSF drone strikes kill 9 in South Kordofan"),
    ("LEBANON", (120, 40, 40),
     "Aoun vows no concessions as Israel strikes south"),
    ("SYRIA", (90, 60, 30),
     "UN Security Council team makes rare Syria visit"),
    ("GAZA", (0, 120, 120),
     "Rain floods tents again; families burn cardboard"),
    ("HORN OF AFRICA", (0, 110, 80),
     "UN seeks $2.8bn as famine looms"),
    ("BRAZIL", (0, 110, 80),
     "Brazil plans solo Canada deal as Mercosur splits"),
    ("ARGENTINA", (120, 60, 30),
     "Falklands oil drilling bid rejected 18-3"),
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
    ("ISRAEL", (0, 90, 130),
     "Eisenkot back on track in bid to oust Netanyahu"),
    ("LIBYA", (0, 90, 60),
     "Libyan activist wins UN human rights prize"),
]


def draw_featured(d, x, y, w, h, s):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=(255, 255, 255),
                        outline=(200, 195, 180), width=1)
    # Tighter pictogram than v2 so head + body fit inside the card:
    # v2's 62-66px pictograms let two row-1 bodies spill past the border.
    pic_h = 52 if h > 170 else 48
    s["pic"](d, x + 10, y + 8, w - 20, pic_h)
    d.rectangle([x + 10, y + 8, x + w - 10, y + 8 + pic_h],
                outline=(180, 175, 160))
    tag(d, x + 10, y + pic_h + 16, s["tag"], s["color"], size=14)
    hf = font(SANS_B, 21)
    lines = wrap_fit(d, s["head"], hf, w - 20, 2, s["tag"] + " head")
    yy = text_block(d, x + 10, y + pic_h + 44, w - 20, lines, hf, leading=23)
    bf = font(SANS, 15)
    max_body = 2 if h > 170 else 1
    blines = wrap_fit(d, s["body"], bf, w - 20, max_body,
                      s["tag"] + " body")
    end = text_block(d, x + 10, yy + 4, w - 20, blines, bf,
                     fill=(60, 58, 52), leading=18)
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

    # masthead (104px; date kept at 30pt, large and clear)
    d.rectangle([0, 0, W, 104], fill=INK)
    d.text((24, 8), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 44),
           fill=(247, 243, 232))
    d.text((24, 58), "FRIDAY  4  DECEMBER  2026",
           font=font(SANS_B, 30), fill=(255, 196, 0))
    right = "30 STORIES  •  24 COUNTRIES"
    d.text((W - 24 - int(d.textlength(right, font=font(SANS_B, 18))), 68),
           right, font=font(SANS_B, 18), fill=(200, 198, 190))
    d.rectangle([0, 104, W, 108], fill=RED)

    # featured row 1: 3 cards
    y1, h1 = 116, 188
    widths1 = [384, 288, 288]
    xx = 24
    for s, w in zip(FEATURED[:3], widths1):
        draw_featured(d, xx, y1, w, h1, s)
        xx += w + 8

    # featured row 2: 3 cards
    y2, h2 = 312, 164
    xx = 24
    for s in FEATURED[3:]:
        draw_featured(d, xx, y2, 320, h2, s)
        xx += 320 + 8

    # world in brief: 24 stories, 3 columns x 8 rows (was 4 x 9 in
    # v2-enh). Three columns give 320px columns, so the brief type
    # grows 14pt -> 15pt for 300px legibility; every headline is
    # <= 55 chars so it still wraps to at most 2 lines.
    by = 486
    d.text((24, by), "AROUND THE WORLD  —  24 MORE STORIES",
           font=font(SANS_B, 19), fill=INK)
    d.line([(24, by + 28), (W - 24, by + 28)], fill=(180, 175, 160), width=1)
    row_h, col_w = 54, 320
    for i, item in enumerate(BRIEF):
        col, row = i % 3, i // 3
        draw_brief(d, 24 + col * (col_w + 8), by + 36 + row * row_h,
                   col_w, row_h, item)

    # footer
    fy = 954
    d.line([(24, fy), (W - 24, fy)], fill=(180, 175, 160), width=1)
    ff = font(SANS, 13)
    sources = ("Sources: Reuters, BBC, AP, AFP, Al Jazeera, CNN, Xinhua, "
               "Anadolu, WMO, UN, Yonhap, RNZ, Kyiv Post, LB.ua, Economic "
               "Times, Tekedia  •  All stories reported on 4 Dec 2026; "
               "events of 1-3 Dec are dated in the text.")
    yy = fy + 8
    for line in wrap(d, sources, ff, W - 48):
        d.text((24, yy), line, font=ff, fill=GREY)
        yy += 17
    d.text((24, yy + 4),
           "THE WORLD IN ONE PAGE  —  drawn in code, no photographs  •  "
           "30 stories, 24 countries, 6 continents",
           font=font(SANS_B, 13), fill=GREY)

    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {img.size} {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()

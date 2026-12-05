#!/usr/bin/env python3
"""v3 of the 5 December 2026 news-image entry.

Fresh code written in-session. Layout follows the winning top-entry formula
(flat illustrated newspaper, navy + cream + red, 1024x1024) but every story
is an event of Saturday 5 December 2026, verified against live sources.
F-16, Waltz, Reko Diq, Fujian fire, Bitcoin $42k and the rest of the
Friday items are excluded from the leads and listed in DATE CHECK.
Produces entry-v3.png in this directory.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "entry-v3.png")

W, H = 1024, 1024
NAVY = (16, 36, 68)
NAVY2 = (24, 52, 92)
CREAM = (247, 243, 232)
PAPER = (250, 246, 238)
RED = (178, 34, 34)
DARKRED = (140, 25, 25)
INK = (28, 28, 28)
GREY = (96, 96, 96)
SEA = (198, 220, 232)
LAND = (216, 198, 162)
LAND2 = (206, 186, 148)
GOLD = (212, 160, 40)
GREEN = (46, 110, 70)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
TANBOX = (238, 230, 210)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)   # noqa: E731
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)         # noqa: E731
F_SANS = lambda s: font("DejaVuSans.ttf", s)           # noqa: E731
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)    # noqa: E731


def wrap(d, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, fnt, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def badge(d, x, y, text, fnt=None):
    """Red outlined badge, right-aligned at x (x = right edge)."""
    fnt = fnt or F_SANS_B(9)
    tw = d.textlength(text, font=fnt)
    w, h = int(tw) + 10, 14
    d.rounded_rectangle([x - w, y, x, y + h], radius=2,
                        outline=RED, width=1)
    d.text((x - w + 5, y + 2), text, font=fnt, fill=RED)
    return w


def hline(d, x0, x1, y, fill, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 58], fill=NAVY)
d.text((12, 8), "SATURDAY, 5 DECEMBER 2026",
       font=F_SANS_B(11), fill=WHITE)
d.text((W - 12 - d.textlength("28 STORIES  •  13 SCENES", font=F_SANS_B(11)),
        8), "28 STORIES  •  13 SCENES", font=F_SANS_B(11), fill=WHITE)
title = "THE WORLD IN ONE DAY"
tw = d.textlength(title, font=F_SERIF_B(34))
d.text(((W - tw) / 2, 20), title, font=F_SERIF_B(34), fill=WHITE)
d.rectangle([0, 56, W, 58], fill=GOLD)

# ------------------------------------------------------------- stats strip
STATS = [
    ("1 PM", "HASAN EXECUTION"),
    ("$5BN", "MINERALS PACT"),
    ("30,000", "STAFF GET AI TOOLS"),
    ("6M", "LITRES IN ROMAN CISTERN"),
    ("33", "CREW SAFE AT HORMUZ"),
    ("13", "FORT HOOD VICTIMS, 2009"),
]
sy0, sy1 = 58, 106
d.rectangle([0, sy0, W, sy1], fill=CREAM)
col_w = W / 6
for i, (num, lab) in enumerate(STATS):
    cx = col_w * i + col_w / 2
    nw = d.textlength(num, font=F_SERIF_B(24))
    d.text((cx - nw / 2, sy0 + 4), num, font=F_SERIF_B(24), fill=NAVY)
    lw = d.textlength(lab, font=F_SANS_B(8))
    d.text((cx - lw / 2, sy0 + 32), lab, font=F_SANS_B(8), fill=GREY)
    if i:
        d.line([(col_w * i, sy0 + 8), (col_w * i, sy1 - 8)],
               fill=(200, 190, 170), width=1)
hline(d, 0, W, sy1, NAVY, 2)

# ------------------------------------------------------------------ scenes
def scene_houthi(d, x, y, w, h):
    """Missile streak over a Red Sea pier, explosion at the pier end."""
    d.rectangle([x, y, x + w, y + h], fill=(168, 208, 234))
    d.ellipse([x + w - 52, y + 10, x + w - 16, y + 46], fill=(255, 236, 160))
    sea_y = y + int(h * 0.62)
    d.rectangle([x, sea_y, x + w, y + h], fill=(28, 78, 128))
    for i in range(5):
        wx = x + 20 + i * 62
        d.line([(wx, sea_y + 14), (wx + 34, sea_y + 14)],
               fill=(120, 170, 210), width=2)
    # pier
    d.rectangle([x + 18, sea_y - 8, x + w - 90, sea_y + 4], fill=(120, 110, 96))
    for px in (x + 34, x + 90, x + 150, x + 200):
        d.rectangle([px, sea_y + 4, px + 6, sea_y + 22], fill=(90, 82, 70))
    # small boat
    d.polygon([(x + 40, sea_y + 26), (x + 96, sea_y + 26),
               (x + 86, sea_y + 40), (x + 50, sea_y + 40)], fill=(210, 90, 40))
    d.rectangle([x + 58, sea_y + 12, x + 76, sea_y + 26], fill=(240, 240, 235))
    # missile streak from top right
    d.line([(x + w - 30, y + 8), (x + w - 108, y + 78)],
           fill=(255, 120, 40), width=5)
    d.line([(x + w - 30, y + 8), (x + w - 60, y + 34)],
           fill=(255, 200, 90), width=3)
    for cx, cy, r in ((x + w - 118, y + 86, 12), (x + w - 132, y + 96, 9),
                      (x + w - 146, y + 104, 6)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(225, 225, 220))
    # explosion burst at pier end
    bx, by = x + w - 78, sea_y - 22
    pts = []
    import math
    for i in range(12):
        ang = math.pi * i / 6
        r = 26 if i % 2 == 0 else 12
        pts.append((bx + r * math.cos(ang), by + r * math.sin(ang)))
    d.polygon(pts, fill=(255, 170, 30))
    d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(255, 220, 90))


def scene_hasan(d, x, y, w, h):
    """Clock at 1pm, US flag, Fort Hood gate silhouette."""
    d.rectangle([x, y, x + w, y + h], fill=(36, 58, 96))
    for sx, sy in ((x + 30, y + 18), (x + 90, y + 30), (x + 260, y + 22),
                   (x + 300, y + 44), (x + 150, y + 12)):
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(220, 225, 235))
    # big clock, centre left
    cx, cy, r = x + 96, y + 82, 56
    d.ellipse([cx - r - 4, cy - r - 4, cx + r + 4, cy + r + 4], fill=(20, 28, 52))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 244, 238))
    for k in range(12):
        import math
        a = math.pi * k / 6
        x1 = cx + (r - 8) * math.sin(a)
        y1 = cy - (r - 8) * math.cos(a)
        x2 = cx + (r - 3) * math.sin(a)
        y2 = cy - (r - 3) * math.cos(a)
        d.line([(x1, y1), (x2, y2)], fill=INK, width=2)
    d.line([(cx, cy), (cx, cy - 30)], fill=INK, width=4)          # to 12
    d.line([(cx, cy), (cx + 20, cy - 14)], fill=INK, width=4)     # to 1
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED)
    # flag pole + US flag, right side
    fx = x + w - 96
    d.rectangle([fx, y + 18, fx + 4, y + h - 18], fill=(200, 200, 195))
    d.rectangle([fx + 4, y + 18, fx + 88, y + 62], fill=WHITE)
    for i in range(4):
        d.rectangle([fx + 4, y + 18 + i * 11, fx + 88, y + 18 + i * 11 + 5],
                    fill=RED)
    d.rectangle([fx + 4, y + 18, fx + 38, y + 40], fill=NAVY)
    for gx in range(3):
        for gy in range(2):
            d.ellipse([fx + 9 + gx * 10, y + 22 + gy * 9,
                       fx + 12 + gx * 10, y + 25 + gy * 9], fill=WHITE)
    # base building silhouette
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(14, 22, 44))
    d.rectangle([x + 210, y + h - 44, x + w - 8, y + h - 22],
                fill=(22, 34, 60))
    d.rectangle([x + 228, y + h - 36, x + 244, y + h - 22], fill=(255, 220, 90))


def scene_trade(d, x, y, w, h):
    """Indian and US flags over stacked cargo containers."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 238))
    gy = y + int(h * 0.66)
    d.rectangle([x, gy, x + w, y + h], fill=(206, 188, 152))
    # Indian flag, left pole
    px = x + 26
    d.rectangle([px, y + 12, px + 4, gy], fill=(90, 82, 70))
    d.rectangle([px + 4, y + 12, px + 92, y + 26], fill=(255, 153, 51))
    d.rectangle([px + 4, y + 26, px + 92, y + 40], fill=WHITE)
    d.rectangle([px + 4, y + 40, px + 92, y + 54], fill=(19, 136, 8))
    d.ellipse([px + 40, y + 29, px + 54, y + 37], outline=NAVY, width=1)
    # US flag, right pole
    qx = x + w - 30
    d.rectangle([qx, y + 12, qx + 4, gy], fill=(90, 82, 70))
    d.rectangle([qx - 88, y + 12, qx, y + 26], fill=WHITE)
    for i in range(3):
        d.rectangle([qx - 88, y + 12 + i * 7, qx, y + 12 + i * 7 + 3],
                    fill=RED)
    d.rectangle([qx - 88, y + 12, qx - 54, y + 33], fill=NAVY)
    # containers centre
    d.rectangle([x + 118, gy - 26, x + 196, gy - 2], fill=(178, 34, 34))
    d.rectangle([x + 122, gy - 52, x + 190, gy - 28], fill=(40, 90, 150))
    d.rectangle([x + 126, gy - 76, x + 186, gy - 54], fill=(212, 160, 40))
    for cy0 in (gy - 26, gy - 52, gy - 76):
        for lx in range(6):
            d.line([(x + 122 + lx * 12, cy0), (x + 122 + lx * 12, cy0 + 22)],
                   fill=(0, 0, 0, 60), width=1)
    # rising arrow
    d.line([(x + 216, gy - 6), (x + 252, gy - 44), (x + 252, gy - 30)],
           fill=GREEN, width=4)
    d.line([(x + 216, gy - 6), (x + 252, gy - 44), (x + 238, gy - 44)],
           fill=GREEN, width=4)
    d.line([(x + 216, gy - 6), (x + 252, gy - 44)], fill=GREEN, width=4)


def hero_card(x, y, w, num, kicker, title, summary, why, sources, badge_text,
              scene_fn):
    scene_fn(d, x, y, w, 148)
    ty = y + 154
    d.text((x, ty), "%d  •  %s" % (num, kicker), font=F_SANS_B(12), fill=RED)
    ty += 15
    ty = draw_lines(d, x, ty, wrap(d, title, F_SERIF_B(20), w),
                    F_SERIF_B(20), INK, 22)
    ty += 2
    ty = draw_lines(d, x, ty, wrap(d, summary, F_SANS(12), w)[:3],
                    F_SANS(12), (60, 60, 60), 14)
    ty += 2
    ty = draw_lines(d, x, ty, wrap(d, "WHY IT MATTERS: " + why,
                                   F_SANS_B(11), w)[:2],
                    F_SANS_B(11), INK, 13)
    sy = ty + 3
    d.text((x, sy), sources, font=F_SANS(10), fill=GREY)
    badge(d, x + w, sy - 2, badge_text)


HEROES = [
    (1, "MIDDLE EAST", "HOUTHIS HIT SAUDI PORT",
     "A ballistic missile strikes a floating pier at Farasan Port, "
     "Saudi Arabia says.",
     "A new front in the Red Sea war.", "INSHORTS  •  SAUDI STATEMENT",
     "REPORTED", scene_houthi),
    (2, "UNITED STATES", "FIRING SQUAD AT FORT HOOD",
     "The Army is set to execute Nidal Hasan at 1pm, 17 years after "
     "he killed 13 at Fort Hood.",
     "First US military execution since 1961.", "AP  •  REUTERS",
     "REPORTED", scene_hasan),
    (3, "INDIA", "INDIA, US TALK TRADE AGAIN",
     "Trade talks between India and the US have started again, "
     "finance minister Sitharaman says.",
     "Tariffs top the agenda.", "INSHORTS", "REPORTED", scene_trade),
]

hy = 106
for i, (num, kick, ttl, summ, why, src, bdg, fn) in enumerate(HEROES):
    hx = 12 + i * (328 + 8)
    hero_card(hx, hy, 328, num, kick, ttl, summ, why, src, bdg, fn)
    if i:
        d.line([(hx - 4, hy), (hx - 4, hy + 292)], fill=(210, 200, 180),
               width=1)

def scene_kremlin(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    gy = y + int(h * 0.7)
    d.rectangle([x, gy, x + w, y + h], fill=(196, 188, 168))
    d.rectangle([x + 8, gy - 26, x + w - 8, gy], fill=(150, 60, 50))
    for bx in range(8, w - 8, 16):
        d.rectangle([x + bx, gy - 32, x + bx + 8, gy - 26], fill=(150, 60, 50))
    for tx, th in ((x + 26, 46), (x + w - 52, 54)):
        d.rectangle([tx, gy - th, tx + 22, gy - 26], fill=(150, 60, 50))
        d.polygon([(tx - 3, gy - th), (tx + 11, gy - th - 22),
                   (tx + 25, gy - th)], fill=GREEN)
        d.ellipse([tx + 8, gy - th - 26, tx + 14, gy - th - 20],
                  fill=GOLD)
    # warning triangle
    cx, cy = x + w - 52, y + 26
    d.polygon([(cx, cy - 20), (cx - 20, cy + 14), (cx + 20, cy + 14)],
              fill=(220, 30, 30))
    d.polygon([(cx, cy - 14), (cx - 14, cy + 10), (cx + 14, cy + 10)],
              fill=WHITE)
    d.text((cx - 3, cy - 8), "!", font=F_SANS_B(16), fill=(220, 30, 30))


def scene_minerals(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 70, 52))
    for cx, cy, s in ((x + 52, y + 52, 26), (x + 108, y + 44, 32),
                      (x + 158, y + 56, 20)):
        d.polygon([(cx, cy - s), (cx + s // 2, cy - s // 3),
                   (cx + s // 3, cy + s // 2), (cx - s // 3, cy + s // 2),
                   (cx - s // 2, cy - s // 3)], fill=GOLD)
        d.line([(cx, cy - s), (cx, cy + s // 2)], fill=(255, 230, 150),
               width=1)
    for cx, cy in ((x + 30, y + 66), (x + 176, y + 20), (x + 88, y + 16)):
        d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 210, 90))
        d.text((cx - 3, cy - 6), "$", font=F_SANS_B(9), fill=(120, 80, 0))


def scene_audit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 218))
    d.rectangle([x + 26, y + 8, x + w - 66, y + h - 8], fill=WHITE)
    d.rectangle([x + 26, y + 8, x + w - 66, y + h - 8], outline=GREY, width=1)
    for i in range(4):
        ly = y + 20 + i * 13
        d.line([(x + 34, ly), (x + w - 76, ly)], fill=(170, 170, 170), width=2)
    cx, cy, r = x + w - 52, y + h - 26, 22
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 225, 240))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=NAVY, width=3)
    d.line([(cx + 15, cy + 15), (cx + 30, cy + 30)], fill=NAVY, width=5)
    d.line([(cx - 10, cy + 2), (cx - 2, cy + 10), (cx + 12, cy - 10)],
           fill=RED, width=3)


def scene_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 238))
    d.rectangle([x + 12, y + 10, x + 92, y + 52], fill=(0, 51, 153))
    import math
    for k in range(12):
        a = math.pi * k / 6 - math.pi / 2
        sx = x + 52 + 14 * math.cos(a)
        sy = y + 31 + 14 * math.sin(a)
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 204, 0))
    d.rectangle([x + 104, y + 44, x + w - 12, y + h - 10], fill=WHITE)
    d.rectangle([x + 104, y + 44, x + w - 12, y + h - 10],
                outline=GREY, width=1)
    d.line([(x + 112, y + 54), (x + w - 22, y + 54)], fill=NAVY, width=2)
    d.line([(x + 112, y + 64), (x + w - 40, y + 64)], fill=(170, 170, 170),
           width=2)
    d.line([(x + 112, y + 70), (x + w - 40, y + 70)], fill=(170, 170, 170),
           width=1)
    # pen
    d.line([(x + 118, y + 58), (x + 142, y + 36)], fill=INK, width=4)
    d.polygon([(x + 142, y + 36), (x + 150, y + 40), (x + 144, y + 46)],
              fill=GOLD)
    # small Indian flag strip
    d.rectangle([x + 12, y + 58, x + 92, y + 64], fill=(255, 153, 51))
    d.rectangle([x + 12, y + 64, x + 92, y + 70], fill=WHITE)
    d.rectangle([x + 12, y + 70, x + 92, y + 76], fill=(19, 136, 8))


def scene_finland(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 214, 230))
    d.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=(238, 240, 244))
    for tx in (x + 22, x + 58, x + 150):
        d.polygon([(tx, y + 18), (tx + 16, y + 52), (tx - 16, y + 52)],
                  fill=(30, 90, 55))
        d.rectangle([tx - 3, y + 52, tx + 3, y + 62], fill=(90, 60, 30))
    # radar dish
    px = x + w - 46
    d.rectangle([px, y + 30, px + 4, y + 62], fill=(120, 120, 120))
    d.pieslice([px - 20, y + 2, px + 24, y + 46], 200, 340, fill=WHITE)
    d.line([(px + 2, y + 24), (px + 22, y + 8)], fill=(120, 120, 120),
           width=2)
    # fence
    for fx in range(x + 8, x + w - 8, 22):
        d.line([(fx, y + h - 18), (fx, y + h - 6)], fill=(90, 82, 70),
               width=2)
    d.line([(x + 8, y + h - 14), (x + w - 8, y + h - 14)],
           fill=(90, 82, 70), width=2)


def scene_ai(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 42, 66))
    # cloud
    for ex, ey, er in ((x + 46, y + 22, 16), (x + 66, y + 16, 20),
                       (x + 88, y + 24, 14)):
        d.ellipse([ex - er, ey - er // 2, ex + er, ey + er // 2], fill=WHITE)
    d.rectangle([x + 30, y + 22, x + 102, y + 34], fill=WHITE)
    # laptop
    d.rectangle([x + 96, y + 34, x + 168, y + 66], fill=(10, 14, 26))
    d.rectangle([x + 100, y + 38, x + 164, y + 62], fill=(70, 140, 200))
    d.text((x + 122, y + 42), "AI", font=F_SANS_B(16), fill=WHITE)
    d.polygon([(x + 88, y + 66), (x + 176, y + 66), (x + 184, y + 72),
               (x + 80, y + 72)], fill=(120, 126, 134))
    # chip
    d.rectangle([x + 26, y + 44, x + 62, y + 70], fill=(16, 16, 20))
    d.rectangle([x + 32, y + 50, x + 56, y + 64], outline=GOLD, width=2)
    for px in (x + 32, x + 42, x + 52):
        d.line([(px, y + 40), (px, y + 44)], fill=GOLD, width=2)
        d.line([(px, y + 70), (px, y + 74)], fill=GOLD, width=2)


def scene_cistern(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(74, 52, 36))
    for ax in (x + 16, x + 76, x + 136):
        d.rectangle([ax, y + 18, ax + 44, y + h - 14], fill=(52, 36, 24))
        d.pieslice([ax, y + 2, ax + 44, y + 46], 180, 360,
                   fill=(52, 36, 24))
        d.arc([ax, y + 2, ax + 44, y + 46], 180, 360, fill=(150, 120, 90),
              width=2)
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(40, 110, 150))
    # visitor with lamp
    d.ellipse([x + 96, y + 44, x + 104, y + 52], fill=(20, 14, 10))
    d.rectangle([x + 94, y + 52, x + 106, y + 68], fill=(20, 14, 10))
    d.ellipse([x + 106, y + 46, x + 118, y + 58], fill=(255, 220, 90))
    d.ellipse([x + 108, y + 48, x + 116, y + 56], fill=(255, 240, 160))


def scene_doha(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(96, 32, 44))
    d.rectangle([x, y, x + w, y + 22], fill=(70, 22, 32))
    # screen with globe
    d.rectangle([x + 66, y + 8, x + 126, y + 52], fill=NAVY)
    d.ellipse([x + 80, y + 14, x + 112, y + 46], fill=(70, 140, 200))
    d.ellipse([x + 88, y + 20, x + 100, y + 30], fill=GREEN)
    d.ellipse([x + 98, y + 32, x + 108, y + 42], fill=GREEN)
    # flags row
    for i, col in enumerate((RED, WHITE, GREEN, GOLD, NAVY2)):
        fx = x + 16 + i * 30
        d.rectangle([fx, y + 58, fx + 20, y + 70], fill=col)
        d.rectangle([fx + 9, y + 70, fx + 11, y + h - 4], fill=(200, 200, 195))
    # podium
    d.rectangle([x + 136, y + 44, x + 178, y + h - 4], fill=(120, 82, 40))
    d.rectangle([x + 140, y + 48, x + 174, y + 56], fill=(150, 110, 60))
    d.ellipse([x + 150, y + 26, x + 164, y + 40], fill=(20, 14, 10))
    d.rectangle([x + 148, y + 40, x + 166, y + 48], fill=(20, 14, 10))


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(168, 208, 234))
    d.ellipse([x + w - 40, y + 6, x + w - 8, y + 38], fill=(255, 236, 160))
    sy = y + int(h * 0.58)
    d.rectangle([x, sy, x + w, y + h], fill=(28, 78, 128))
    d.polygon([(x + 14, sy - 6), (x + w - 14, sy - 6), (x + w - 30, sy + 14),
               (x + 30, sy + 14)], fill=(30, 30, 34))
    d.rectangle([x + 14, sy - 6, x + w - 14, sy], fill=(178, 34, 34))
    for cx in range(x + 30, x + w - 40, 26):
        d.rectangle([cx, sy - 26, cx + 20, sy - 6], fill=(40, 90, 150))
    d.rectangle([x + w - 46, sy - 34, x + w - 20, sy - 6], fill=WHITE)
    # orange lifeboat
    d.polygon([(x + 24, sy + 20), (x + 64, sy + 20), (x + 56, sy + 32),
               (x + 32, sy + 32)], fill=(240, 120, 30))
    d.rectangle([x + 36, sy + 10, x + 52, sy + 20], fill=(240, 120, 30))


def scene_discord(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 218))
    # phone
    d.rounded_rectangle([x + 22, y + 6, x + 96, y + h - 6], radius=8,
                        fill=(24, 24, 30))
    d.rounded_rectangle([x + 28, y + 12, x + 90, y + h - 12], radius=4,
                        fill=(88, 101, 242))
    d.polygon([(x + 50, y + 28), (x + 50, y + 54), (x + 74, y + 41)],
              fill=WHITE)
    d.ellipse([x + 32, y + 58, x + 40, y + 66], fill=RED)
    d.text((x + 44, y + 56), "LIVE", font=F_SANS_B(10), fill=WHITE)
    # gavel
    d.line([(x + 118, y + 58), (x + 168, y + 18)], fill=(120, 82, 40),
           width=6)
    d.rectangle([x + 152, y + 8, x + 182, y + 26], fill=(90, 60, 30))
    d.rectangle([x + 110, y + 62, x + 150, y + 70], fill=(150, 110, 60))


def small_card(x, y, w, num, kicker, title, summary, why, sources,
               badge_text, scene_fn):
    scene_fn(d, x, y, w, 76)
    ty = y + 80
    d.text((x, ty), "%d  •  %s" % (num, kicker), font=F_SANS_B(10), fill=RED)
    ty += 12
    ty = draw_lines(d, x, ty, wrap(d, title, F_SERIF_B(13), w),
                    F_SERIF_B(13), INK, 14)
    ty = draw_lines(d, x, ty, wrap(d, summary, F_SANS(10), w)[:2],
                    F_SANS(10), (60, 60, 60), 11)
    ty = draw_lines(d, x, ty, wrap(d, "WHY: " + why, F_SANS_B(10), w)[:1],
                    F_SANS_B(10), INK, 11)
    sy = ty + 2
    d.text((x, sy), sources, font=F_SANS(9), fill=GREY)
    badge(d, x + w, sy - 1, badge_text)


SMALLS_1 = [
    (4, "RUSSIA", "PUTIN WARNS EU TROOPS",
     "Putin says European troops in Ukraine would mean direct war "
     "with NATO.", "The sharpest warning yet.", "WION", "REPORTED",
     scene_kremlin),
    (5, "ECONOMY", "WORLD BANK'S $5BN PACT",
     "Pact with India and eight states to unlock $5bn private "
     "capital by 2031.", "The race for minerals.", "INSHORTS",
     "REPORTED", scene_minerals),
    (6, "UNITED STATES", "H-1B AUDIT LAUNCHED",
     "Labour Dept opens a nationwide audit of H-1B visa and PERM "
     "programmes.", "Every sponsor on notice.", "INSHORTS", "OFFICIAL",
     scene_audit),
    (7, "EUROPE", "INDIA–EU DEAL IN 10 DAYS",
     "India to sign a free-trade deal in Brussels; Modi travels for "
     "the signing.", "A decade in the making.", "INSHORTS", "REPORTED",
     scene_eu),
    (8, "EUROPE", "RUSSIA BUILDS UP NEAR FINLAND",
     "Moscow expands military sites near Finland as tensions with "
     "Europe mount.", "NATO's new border watches.", "JAPAN TIMES",
     "REPORTED", scene_finland),
]
SMALLS_2 = [
    (9, "TECH", "3M PUTS AI IN 30,000 HANDS",
     "3M rolls out AWS Quick to 30,000 staff in an AI "
     "transformation deal.", "AI reaches the factory floor.",
     "INSHORTS", "REPORTED", scene_ai),
    (10, "ITALY", "ROME'S 2,000-YEAR-OLD CISTERN OPENS",
     "Rome's ancient reservoir, holding 6 million litres, opens to "
     "the public.", "Ancient engineering, alive.", "AP", "CONFIRMED",
     scene_cistern),
    (11, "QATAR", "DOHA FORUM: NO EXIT FROM IRAN WAR",
     "Leaders warn the US–Iran war has no exit plan and condemn "
     "strikes on Gaza.", "Mediation runs out of road.", "GULF NEWS",
     "REPORTED", scene_doha),
    (12, "STRAIT OF HORMUZ", "33 CREW SAFE AFTER TANKER HIT",
     "India confirms all 33 seafarers safe after a tanker is hit "
     "near Hormuz.", "The strait stays tense.", "GULF NEWS",
     "CONFIRMED", scene_tanker),
    (13, "BRAZIL", "COURT FREES DISCORD STREAMS",
     "A Brazil court allows Discord livestreams, suspended after a "
     "teen's death.", "Free speech vs safety.", "MANILA TIMES",
     "REPORTED", scene_discord),
]

for row, items, ry in ((1, SMALLS_1, 402), (2, SMALLS_2, 576)):
    for i, (num, kick, ttl, summ, why, src, bdg, fn) in enumerate(items):
        sx = 12 + i * (193 + 8)
        small_card(sx, ry, 193, num, kick, ttl, summ, why, src, bdg, fn)
        if i:
            d.line([(sx - 4, ry), (sx - 4, ry + 170)],
                   fill=(210, 200, 180), width=1)

# -------------------------------------------------------------------- map
MAP_Y0, MAP_Y1 = 760, 848
d.rectangle([0, 750, W, 760], fill=NAVY)
map_label = ("WHERE IT HAPPENED  —  1 FARASAN  •  2 FORT HOOD  •  "
             "3 DELHI  •  4 MOSCOW  •  5 DC  •  6 DC  •  7 BRUSSELS  •  "
             "8 HELSINKI  •  9 ST. PAUL  •  10 ROME  •  11 DOHA  •  "
             "12 HORMUZ  •  13 BRASÍLIA")
map_fnt = F_SANS_B(9)
if d.textlength(map_label, font=map_fnt) > 1000:
    map_fnt = F_SANS_B(8)
lw = d.textlength(map_label, font=map_fnt)
d.text(((W - lw) / 2, 751), map_label, font=map_fnt, fill=WHITE)
d.rectangle([0, MAP_Y0, W, MAP_Y1], fill=SEA)
continents = [
    [(48, 768), (150, 762), (252, 768), (246, 802), (210, 826),
     (150, 832), (80, 822), (40, 796)],
    [(232, 808), (292, 812), (300, 840), (272, 848), (238, 836)],
    [(478, 768), (556, 764), (566, 786), (540, 802), (492, 796),
     (474, 782)],
    [(486, 802), (566, 802), (584, 834), (556, 848), (506, 844),
     (484, 824)],
    [(580, 764), (940, 762), (948, 796), (900, 832), (760, 838),
     (640, 826), (596, 802)],
    [(848, 820), (936, 818), (944, 838), (880, 846), (852, 834)],
]
for poly in continents:
    d.polygon(poly, fill=LAND)
for tx, ty, lab in ((92, 784, "N. AMERICA"), (225, 812, "S. AMERICA"),
                    (470, 796, "EUROPE"), (512, 820, "AFRICA"),
                    (758, 784, "ASIA"), (868, 832, "AUSTRALIA")):
    d.text((tx, ty), lab, font=F_SANS_B(8), fill=(110, 100, 80))
PINS = [(1, 640, 818), (2, 168, 808), (3, 776, 802), (4, 606, 776),
        (5, 232, 792), (6, 254, 808), (7, 508, 782), (8, 568, 770),
        (9, 192, 780), (10, 522, 796), (11, 668, 806), (12, 688, 810),
        (13, 268, 834)]
for n, px, py in PINS:
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
              outline=WHITE, width=1)
    t = str(n)
    tw = d.textlength(t, font=F_SANS_B(9))
    d.text((px - tw / 2, py - 6), t, font=F_SANS_B(9), fill=WHITE)

# ----------------------------------------------------------------- also on
d.text((12, 854), "ALSO ON 5 DECEMBER", font=F_SANS_B(11), fill=RED)
hline(d, 12, W - 12, 866, (200, 190, 170), 1)
ALSO_L = [
    ("Gaza hospitals warn fuel is nearly out", "MEDIUM"),
    ("Saudi coalition intercepts missile aimed at Riyadh", "MEDIUM"),
    ("Saudi coalition intercepts drone over southern region", "GULF NEWS"),
    ("Lula 'very happy' at Trump, Netanyahu defeats", "AFP"),
    ("Kim returns to North Korea after China trip", "MANILA TIMES"),
    ("Judge: Trump can close Kennedy Center, not demolish it yet",
     "MANILA TIMES"),
    ("Flu surges across the US", "MANILA TIMES"),
    ("4 Texas deputies wounded, suspect dead in standoff", "MANILA TIMES"),
]
ALSO_R = [
    ("Nvidia admits control failures", "MANILA TIMES"),
    ("Sheikh Hasina plans Dec 16 return to Bangladesh", "WION"),
    ("OECD cuts Argentina 2026 growth to 0.8%", "HORIZON"),
    ("France, UK denounce Kremlin fake call", "LE MONDE"),
    ("Trump pardons Billie Holiday, posthumously", "LE MONDE"),
    ("Japan scrambles jets as Russian helicopter nears Senkaku",
     "JAPAN TIMES"),
    ("Bitcoin trades near $44,000 after Friday's $42,000 low",
     "CRYPTO.NEWS"),
]
for col_x, items in ((12, ALSO_L), (522, ALSO_R)):
    iy = 868
    for lead, src in items:
        d.rectangle([col_x, iy + 3, col_x + 6, iy + 9], fill=RED)
        d.text((col_x + 10, iy), lead, font=F_SANS_B(10), fill=INK)
        sw = d.textlength(lead, font=F_SANS_B(10))
        d.text((col_x + 10 + sw + 4, iy), "— " + src,
               font=F_SANS(9), fill=GREY)
        iy += 11.5

# -------------------------------------------------------------- date check
d.rectangle([0, 960, W, 1002], fill=TANBOX)
d.text((12, 963), "DATE CHECK  —  NOT 5 DECEMBER, LEFT OUT",
       font=F_SANS_B(10), fill=DARKRED)
dc1 = ("4 DEC:  F-16 down near Hormuz  •  Waltz named press secretary  •  "
       "Reko Diq raid began  •  Fujian tunnel fire, 26 killed  •  Kyiv mall "
       "strike, 2 killed  •  Sarov blast, 5 dead  •  Bolton jailed 6 months  "
       "•  US jobs −6,000")
dc2 = ("4 DEC (cont.):  Bitcoin hits $42,000  •  ICE agent shoots man in "
       "San Antonio  •  Lagarde named WEF chair  •  FAO seeks $2.99bn  •  "
       "Tesla Assisted Driving in China  •  Warren demands Iran-war funding "
       "cut")
dc3 = ("4 DEC (cont.):  Cuba leaflets over Havana  •  22 SEP:  Mark Wood "
       "retired  •  29 OCT:  Bhutan glacial flood  •  8 OCT:  Nana Patekar "
       "died")
d.text((12, 974), dc1, font=F_SANS(9), fill=INK)
d.text((12, 984), dc2, font=F_SANS(9), fill=INK)
d.text((12, 994), dc3, font=F_SANS(9), fill=INK)

# ------------------------------------------------------------------- footer
f1 = ("Sources: WION, Reuters, AP, Inshorts, Le Monde, Japan Times, "
      "Horizon, Manila Times, Al Jazeera, Gulf News  —  All 28 stories are "
      "events of Saturday 5 December 2026.")
f2 = ("Badges:  CONFIRMED = confirmed by officials or market data  •  "
      "REPORTED = reported, still developing  •  OFFICIAL = announced by "
      "an authority")
for fy, ft in ((1004, f1), (1014, f2)):
    tw = d.textlength(ft, font=F_SANS(9))
    d.text(((W - tw) / 2, fy), ft, font=F_SANS(9), fill=GREY)

img.save(OUT, "PNG")
print("wrote", OUT, os.path.getsize(OUT), "bytes")

"""Draw the 5 December 2026 world news front page as one flat image.

Flat newspaper front page, 1024x1024, drawn only with Pillow shapes
and text. No external images, no network, no random numbers.
Run: python3 tools/make_image.py  ->  writes entry.png in repo root.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

PAPER = (250, 246, 236)
INK = (22, 22, 24)
NAVY = (18, 38, 66)
RED = (178, 34, 34)
SKY = (176, 216, 240)
SEA = (34, 88, 128)
GOLD = (212, 160, 60)
GREY = (110, 108, 100)
LINE = (180, 172, 152)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=False, serif=False):
    if serif:
        path = SERIF_B if bold else SERIF
    else:
        path = SANS_B if bold else SANS
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if d.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, leading):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(d, x, y, text, size=15):
    d.text((x, y), text.upper(), font=font(size, bold=True), fill=RED)


def rule(d, x, y, w, fill=INK, width=2):
    d.line([(x, y), (x + w, y)], fill=fill, width=width)


def draw_masthead(d):
    d.rectangle([0, 0, W, 96], fill=NAVY)
    name = "THE WORLD TODAY"
    fnt = font(56, bold=True, serif=True)
    tw = d.textlength(name, font=fnt)
    d.text(((W - tw) / 2, 18), name, font=fnt, fill=PAPER)
    d.text((36, 104), "SATURDAY, 5 DECEMBER 2026",
           font=font(16, bold=True), fill=INK)
    right = "FIVE STORIES THAT MATTER"
    fnt2 = font(16, bold=True)
    d.text((W - 36 - d.textlength(right, font=fnt2), 104), right,
           font=fnt2, fill=INK)
    rule(d, 36, 128, W - 72, width=2)
    rule(d, 36, 133, W - 72, fill=LINE, width=1)


def draw_lead_art(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 92, y + 18, x + w - 32, y + 78], fill=(255, 214, 90))
    for cx, cy, r in [(x + 70, y + 46, 26), (x + 110, y + 36, 32),
                      (x + 150, y + 50, 22)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255))
    sea_y = y + int(h * 0.62)
    d.rectangle([x, sea_y, x + w, y + h], fill=SEA)
    for wy in (sea_y + 26, sea_y + 58, sea_y + 90):
        d.line([(x + 24, wy), (x + w - 24, wy)], fill=(120, 180, 210),
               width=3)
    jx, jy = x + 130, y + 96
    d.polygon([(jx, jy + 8), (jx + 150, jy + 12), (jx + 186, jy + 18),
               (jx + 150, jy + 24), (jx, jy + 28)], fill=(40, 40, 44))
    d.polygon([(jx + 8, jy + 10), (jx + 30, jy - 24), (jx + 48, jy + 10)],
              fill=(40, 40, 44))
    d.polygon([(jx + 55, jy + 22), (jx + 95, jy + 62), (jx + 116, jy + 62),
               (jx + 90, jy + 22)], fill=(40, 40, 44))
    d.ellipse([jx + 138, jy + 11, jx + 168, jy + 21], fill=(174, 214, 238))
    bx, by = x + 330, sea_y + 44
    d.rectangle([bx, by, bx + 96, by + 22], fill=(240, 240, 235))
    d.rectangle([bx + 44, by - 26, bx + 50, by], fill=(240, 240, 235))
    d.rectangle([bx + 10, by + 22, bx + 86, by + 30], fill=(200, 60, 50))
    for wx in (bx - 40, bx + 110):
        d.line([(wx, by + 30), (wx + 26, by + 30)], fill=(255, 255, 255),
               width=3)


def draw_lead(d):
    draw_lead_art(d, 36, 146, 524, 300)
    tx = 584
    kicker(d, tx, 152, "Middle East  |  Lead story")
    head = "F-16 DOWN NEAR STRAIT OF HORMUZ"
    lines = wrap(d, head, font(42, bold=True, serif=True), 404)
    y = draw_lines(d, lines, tx, 184, font(42, bold=True, serif=True),
                   INK, 50)
    rule(d, tx, y + 8, 404, fill=LINE, width=1)
    deck = ("A US fighter jet went down on patrol near the Strait of "
            "Hormuz on Friday. The pilot ejected and was picked up by "
            "a drone boat. The Pentagon treats a missile strike as "
            "likely.")
    dlines = wrap(d, deck, font(17), 404)
    draw_lines(d, dlines, tx, y + 24, font(17), INK, 23)


def draw_icon_mine(d, x, y, s=150):
    d.rectangle([x, y, x + s, y + s], fill=(232, 220, 200))
    d.polygon([(x + 10, y + s - 20), (x + 75, y + 20), (x + 140, y + s - 20)],
              fill=(107, 91, 69))
    d.polygon([(x + 52, y + s - 20), (x + 75, y + 78), (x + 98, y + s - 20)],
              fill=(26, 26, 26))
    d.rectangle([x + 10, y + s - 20, x + s - 10, y + s - 10],
                fill=(150, 128, 92))


def draw_icon_fire(d, x, y, s=150):
    d.rectangle([x, y, x + s, y + s], fill=(58, 58, 62))
    d.pieslice([x + 30, y + 40, x + 120, y + 130], 180, 360, fill=(20, 20, 22))
    d.rectangle([x + 30, y + 85, x + 120, y + 130], fill=(20, 20, 22))
    d.polygon([(x + 75, y + 18), (x + 96, y + 62), (x + 88, y + 78),
               (x + 62, y + 78), (x + 54, y + 62)], fill=(240, 120, 30))
    d.polygon([(x + 75, y + 44), (x + 88, y + 72), (x + 62, y + 72)],
              fill=(255, 200, 60))
    d.rectangle([x + 14, y + 130, x + s - 14, y + 140], fill=(120, 118, 112))


def draw_icon_podium(d, x, y, s=150):
    d.rectangle([x, y, x + s, y + s], fill=(30, 52, 84))
    d.rectangle([x + 104, y + 16, x + 108, y + 66], fill=(200, 200, 190))
    d.polygon([(x + 108, y + 18), (x + 138, y + 30), (x + 108, y + 44)],
              fill=(178, 34, 34))
    d.ellipse([x + 58, y + 30, x + 92, y + 64], fill=(40, 40, 44))
    d.rectangle([x + 72, y + 62, x + 78, y + 84], fill=(40, 40, 44))
    d.polygon([(x + 34, y + 84), (x + 116, y + 84), (x + 126, y + 140),
               (x + 24, y + 140)], fill=(122, 82, 44))
    d.rectangle([x + 24, y + 140, x + 126, y + 150], fill=(90, 60, 30))


def draw_icon_chart(d, x, y, s=150):
    d.rectangle([x, y, x + s, y + s], fill=(24, 54, 40))
    d.ellipse([x + 12, y + 12, x + 56, y + 56], fill=GOLD)
    d.text((x + 27, y + 18), "$", font=font(26, bold=True), fill=(24, 54, 40))
    d.line([(x + 62, y + 30), (x + 88, y + 62), (x + 108, y + 50),
            (x + 128, y + 92), (x + 136, y + 118)], fill=(230, 60, 50),
           width=5, joint="curve")
    d.polygon([(x + 124, y + 112), (x + 142, y + 112), (x + 136, y + 128)],
              fill=(230, 60, 50))


def draw_card(d, x, y, icon_fn, kick, head, deck):
    icon_fn(d, x, y)
    tx = x + 166
    tw = 298
    kicker(d, tx, y + 2, kick, size=14)
    hlines = wrap(d, head, font(23, bold=True, serif=True), tw)
    hy = draw_lines(d, hlines, tx, y + 26, font(23, bold=True, serif=True),
                    INK, 27)
    dlines = wrap(d, deck, font(14), tw)
    draw_lines(d, dlines, tx, hy + 6, font(14), INK, 19)


def draw_grid(d):
    cw = 464
    x0, x1 = 36, 524
    y0, y1 = 466, 670
    draw_card(d, x0, y0, draw_icon_mine, "Pakistan",
              "GUNMEN SEIZE 20+ AT COPPER MINE",
              "Gunmen storm the Reko Diq mine in Balochistan and seize "
              "workers, including foreigners. The PM vows to free them "
              "first.")
    draw_card(d, x1, y0, draw_icon_fire, "China",
              "26 KILLED IN TUNNEL FIRE",
              "A truck carrying plastic goods catches fire inside a "
              "tunnel in Fujian province, state media report.")
    draw_card(d, x0, y1, draw_icon_podium, "White House",
              "WALTZ NAMED PRESS SECRETARY",
              "Trump picks UN ambassador Mike Waltz for the podium job. "
              "He takes over on 1 January 2027.")
    draw_card(d, x1, y1, draw_icon_chart, "Markets",
              "BITCOIN CRASHES TO $42,000",
              "A two-day rout wipes $400bn off crypto as quantum fears "
              "and weak US jobs data trigger forced selling.")
    rule(d, 36, y0 - 12, W - 72, fill=LINE, width=1)


def draw_ticker(d):
    d.rectangle([0, 874, W, 940], fill=NAVY)
    line1 = ("ALSO TODAY  \u2022  Blast kills five at Russian nuclear "
             "centre  \u2022  Kyiv strike kills two  \u2022  India, US "
             "talk trade")
    line2 = ("Bolton jailed six months  \u2022  US jobs miss forecasts  "
             "\u2022  Putin to skip Florida G20  \u2022  Houthis hit "
             "Saudi port")
    d.text((36, 884), line1, font=font(16, bold=True), fill=PAPER)
    d.text((36, 910), line2, font=font(16, bold=True), fill=PAPER)


def draw_footer(d):
    note = ("Sources: Wall Street Journal, Reuters, WION, Associated "
            "Press  \u2014  All stories reported on 5 December 2026")
    fnt = font(13)
    tw = d.textlength(note, font=fnt)
    d.text(((W - tw) / 2, 958), note, font=fnt, fill=GREY)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead(d)
    draw_grid(d)
    draw_ticker(d)
    draw_footer(d)
    out = os.path.join(ROOT, "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""Render THE WORLD front page for Sunday 6 December 2026.

Draws a single 1024x1024 newspaper front page with six verified news
stories, each naming its source and the date 6 December 2026.
Deterministic: no network, no randomness, no timestamps in the image.
Every scene is drawn on its own small image and pasted in, so no scene
can ever draw outside its box. Run: python3 tools/render_news.py
(writes entry.png next to main.py)
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")

PAPER = (248, 244, 233)
INK = (17, 17, 17)
GREY = (90, 86, 76)
RED = (163, 22, 33)
NAVY = (27, 58, 92)
SEA = (32, 68, 110)
ORANGE = (224, 122, 42)

M = 34            # margin
R = W - M         # right edge


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns list of lines that fit max_width."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scenes
# Each scene draws on its own image of exactly (w, h) with origin (0, 0),
# so nothing can spill outside its box.

def scene_hormuz(w, h):
    img = Image.new("RGB", (w, h), NAVY)
    d = ImageDraw.Draw(img)
    for sx, sy in [(18, 18), (60, 34), (110, 14), (160, 30), (210, 16),
                   (260, 38), (300, 20), (40, 58), (130, 52), (230, 55)]:
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 240, 180))
    d.ellipse([w - 52, 14, w - 16, 50], fill=(245, 238, 210))
    jx, jy = 30, 62
    d.polygon([(jx, jy + 6), (jx + 70, jy), (jx + 96, jy + 6),
               (jx + 70, jy + 12), (jx, jy + 12)], fill=(20, 20, 26))
    d.polygon([(jx + 46, jy), (jx + 58, jy - 12), (jx + 66, jy)], fill=(20, 20, 26))
    d.line([(jx - 14, jy + 6), (jx, jy + 6)], fill=(255, 170, 60), width=3)
    d.rectangle([0, h - 62, w, h], fill=SEA)
    for wy in (h - 52, h - 38, h - 24):
        for wx in range(8, w - 8, 34):
            d.arc([wx, wy, wx + 26, wy + 12], 0, 180, fill=(140, 180, 210), width=2)
    tx, ty = w - 150, h - 96
    d.rectangle([tx, ty, tx + 128, ty + 34], fill=(60, 60, 66))
    d.rectangle([tx + 96, ty - 22, tx + 122, ty], fill=(90, 90, 96))
    d.rectangle([tx + 104, ty - 34, tx + 112, ty - 22], fill=(120, 120, 126))
    d.polygon([(tx + 20, ty), (tx + 34, ty - 34), (tx + 48, ty)], fill=ORANGE)
    d.polygon([(tx + 28, ty), (tx + 34, ty - 18), (tx + 40, ty)], fill=(255, 200, 80))
    return img


def scene_mine(w, h):
    img = Image.new("RGB", (w, h), (238, 214, 170))
    d = ImageDraw.Draw(img)
    d.ellipse([w - 46, 12, w - 14, 44], fill=(240, 190, 90))
    d.polygon([(0, h), (40, 34), (90, h)], fill=(196, 150, 100))
    d.polygon([(50, h), (100, 26), (140, h)], fill=(176, 128, 84))
    bx, by = 34, h - 66
    d.line([(bx, by + 66), (bx + 12, by)], fill=(70, 60, 50), width=5)
    d.line([(bx + 44, by + 66), (bx + 32, by)], fill=(70, 60, 50), width=5)
    d.line([(bx, by + 44), (bx + 44, by + 44)], fill=(70, 60, 50), width=4)
    d.line([(bx, by + 22), (bx + 44, by + 22)], fill=(70, 60, 50), width=4)
    d.rectangle([bx + 8, by - 8, bx + 36, by + 2], fill=(70, 60, 50))
    for fx in range(8, w - 8, 22):
        d.line([(fx, h - 18), (fx, h - 4)], fill=(90, 74, 58), width=3)
    d.line([(8, h - 14), (w - 8, h - 14)], fill=(90, 74, 58), width=2)
    return img


def scene_tunnel(w, h):
    img = Image.new("RGB", (w, h), (120, 128, 118))
    d = ImageDraw.Draw(img)
    d.pieslice([18, 8, w - 18, h + 30], 180, 360, fill=(28, 28, 32))
    d.rectangle([18, h // 2, w - 18, h], fill=(28, 28, 32))
    cx = w // 2
    d.polygon([(cx - 34, h - 8), (cx - 12, h - 52), (cx + 6, h - 8)], fill=ORANGE)
    d.polygon([(cx - 8, h - 8), (cx + 4, h - 34), (cx + 18, h - 8)], fill=(255, 200, 80))
    d.line([(8, h - 10), (w - 8, h - 10)], fill=(240, 240, 230), width=3)
    for lx in range(24, w - 20, 30):
        d.line([(lx, h - 4), (lx + 14, h - 4)], fill=(240, 200, 60), width=3)
    return img


def scene_gambia(w, h):
    img = Image.new("RGB", (w, h), (178, 205, 226))
    d = ImageDraw.Draw(img)
    d.ellipse([w - 44, 10, w - 12, 42], fill=(255, 214, 90))
    stripe = h // 5
    for i, col in enumerate([(206, 17, 38), (255, 255, 255), (12, 93, 60),
                             (255, 255, 255), (0, 40, 104)]):
        d.rectangle([0, i * stripe, w, (i + 1) * stripe], fill=col)
    bx, by = 22, 18
    d.rectangle([bx, by, bx + 76, by + 52], fill=(250, 246, 236))
    d.rectangle([bx, by, bx + 76, by + 52], outline=INK, width=2)
    d.rectangle([bx + 26, by + 6, bx + 50, by + 12], fill=INK)
    d.text((bx + 8, by + 22), "VOTE", font=font(SANS_BOLD, 20), fill=RED)
    d.polygon([(bx + 52, by - 8), (bx + 72, by - 2), (bx + 62, by + 14),
               (bx + 46, by + 8)], fill=(255, 255, 255))
    d.rectangle([bx + 46, by - 8, bx + 72, by + 14], outline=INK, width=2)
    return img


def scene_jobs(w, h):
    img = Image.new("RGB", (w, h), (240, 238, 230))
    d = ImageDraw.Draw(img)
    base = h - 16
    bars = [(14, 44), (40, 38), (66, 30), (92, 20)]
    for i, (bx, bh) in enumerate(bars):
        col = NAVY if i < 3 else RED
        d.rectangle([bx, base - bh, bx + 22, base], fill=col)
    d.line([(8, base), (w - 8, base)], fill=INK, width=2)
    ax, ay = w - 46, 14
    d.line([(ax, ay), (ax + 26, ay + 30)], fill=RED, width=5)
    d.polygon([(ax + 14, ay + 44), (ax + 30, ay + 24), (ax + 38, ay + 36)], fill=RED)
    d.text((12, 8), "-6,000", font=font(SANS_BOLD, 22), fill=RED)
    return img


def scene_elnino(w, h):
    img = Image.new("RGB", (w, h), (255, 236, 200))
    d = ImageDraw.Draw(img)
    cx, cy = w // 2, 30
    for ang in range(0, 360, 30):
        r1, r2 = 24, 36
        x1 = cx + int(r1 * math.cos(math.radians(ang)))
        y1 = cy + int(r1 * math.sin(math.radians(ang)))
        x2 = cx + int(r2 * math.cos(math.radians(ang)))
        y2 = cy + int(r2 * math.sin(math.radians(ang)))
        d.line([(x1, y1), (x2, y2)], fill=ORANGE, width=4)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(255, 180, 40))
    for wy in (h - 34, h - 20, h - 6):
        for wx in range(4, w - 4, 28):
            d.arc([wx, wy, wx + 26, wy + 14], 180, 360, fill=(200, 80, 30), width=3)
    d.text((10, h - 58), "+3.7 C", font=font(SANS_BOLD, 20), fill=RED)
    return img


SCENES = {
    "hormuz": scene_hormuz,
    "mine": scene_mine,
    "tunnel": scene_tunnel,
    "gambia": scene_gambia,
    "jobs": scene_jobs,
    "elnino": scene_elnino,
}

# ---------------------------------------------------------------- stories
LEAD = (
    "LEAD  |  STRAIT OF HORMUZ",
    "F-16 down over Hormuz as tankers burn off the UAE",
    "A US F-16 went down near the Strait of Hormuz on Friday; its pilot "
    "was rescued by a drone boat and Iran says the jet was hit by American "
    "friendly fire. Two tankers were struck off the UAE coast.",
    "hormuz",
    "Sources: Haaretz; China Daily; US CENTCOM  |  6 Dec 2026",
)

STORIES = [
    (
        "PAKISTAN",
        "Gunmen storm Reko Diq mine; eight killed",
        "Fighters attacked Barrick's Reko Diq mine in Balochistan, killing "
        "eight people including three foreign workers and seizing two dozen "
        "hostages.",
        "mine",
        "Sources: CNN; Al Jazeera  |  6 Dec 2026",
    ),
    (
        "CHINA",
        "Tunnel fire kills 26 trapped in Fujian",
        "A truck caught fire in the Jikeng tunnel late on Friday, trapping "
        "vehicles in thick smoke. Most of the dead were passengers on a bus "
        "behind it.",
        "tunnel",
        "Sources: CCTV; Xinhua; Al Jazeera  |  6 Dec 2026",
    ),
    (
        "THE GAMBIA",
        "Gambians vote as Barrow seeks third term",
        "More than 1.1 million voters cast ballots, dropping marbles into "
        "drums for their candidate. President Adama Barrow, 61, seeks a "
        "third term.",
        "gambia",
        "Sources: Al Jazeera; Wikipedia  |  6 Dec 2026",
    ),
    (
        "UNITED STATES",
        "Jobs fall 6,000; AI sell-off wipes $1tn",
        "US employers cut 6,000 jobs in November, missing a forecast 90,000 "
        "gain, as AI worries hit stocks: the S&P 500 fell 1.47% and $1 "
        "trillion vanished.",
        "jobs",
        "Sources: WION; Sharecast  |  6 Dec 2026",
    ),
    (
        "CLIMATE",
        "Strongest El Nino on record set to peak this month",
        "The UN says the 2026-27 El Nino is the strongest since 1950, with "
        "Pacific seas 3.7C above normal.",
        "elnino",
        "Sources: WMO; Reuters  |  6 Dec 2026",
    ),
]


def draw_card(draw, img, x, y, w, h, kicker, headline, body, scene_key, source,
              headline_size=23, body_size=15, scene_w=140, scene_h=100):
    """One story card: kicker, headline, body, scene, source line."""
    draw.rectangle([x, y, x + w, y + h], outline=(190, 184, 168), width=1)
    pad = 10
    tx = x + pad
    ty = y + pad
    sx = x + w - pad - scene_w
    sy = y + pad
    img.paste(SCENES[scene_key](scene_w, scene_h), (sx, sy))
    draw.rectangle([sx, sy, sx + scene_w, sy + scene_h], outline=INK, width=1)
    text_w = sx - pad - tx
    draw.text((tx, ty), kicker, font=font(SANS_BOLD, 14), fill=RED)
    ty += 20
    hl = wrap(draw, headline, font(SERIF_BOLD, headline_size), text_w)
    ty = text_block(draw, tx, ty, hl, font(SERIF_BOLD, headline_size), INK,
                    headline_size + 5)
    ty += 4
    bl = wrap(draw, body, font(SANS, body_size), text_w)
    ty = text_block(draw, tx, ty, bl, font(SANS, body_size), (40, 38, 34),
                    body_size + 5)
    assert ty <= y + h - 26, "card body overflow: %s (ends %d, limit %d)" % (
        kicker, ty, y + h - 26)
    draw.text((tx, y + h - 22), source, font=font(SANS_BOLD, 12), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # top rule + masthead
    rule(draw, M, R, 10, 3)
    mast = font(SERIF_BOLD, 86)
    title = "THE WORLD"
    tw = draw.textlength(title, font=mast)
    draw.text(((W - tw) / 2, 16), title, font=mast, fill=INK)
    rule(draw, M, R, 116, 2)
    rule(draw, M, R, 120, 1)
    dateline = "SUNDAY, 6 DECEMBER 2026"
    df = font(SANS_BOLD, 24)
    dw = draw.textlength(dateline, font=df)
    draw.text(((W - dw) / 2, 128), dateline, font=df, fill=INK)
    sub = "ONE PAGE  |  SIX STORIES  |  EVERY STORY SOURCED AND DATED"
    sf = font(SANS, 14)
    sw = draw.textlength(sub, font=sf)
    draw.text(((W - sw) / 2, 158), sub, font=sf, fill=GREY)
    rule(draw, M, R, 184, 2)

    # ---- lead story (full width), 196..436 ----
    ly, lh = 196, 240
    draw.rectangle([M, ly, R, ly + lh], outline=(190, 184, 168), width=1)
    kicker, headline, body, scene_key, source = LEAD
    pad = 14
    tx = M + pad
    ty = ly + pad
    sx = R - pad - 330
    sy = ly + pad
    img.paste(SCENES[scene_key](330, 176), (sx, sy))
    draw.rectangle([sx, sy, sx + 330, sy + 176], outline=INK, width=1)
    text_w = sx - pad - tx
    draw.text((tx, ty), kicker, font=font(SANS_BOLD, 15), fill=RED)
    ty += 23
    hl = wrap(draw, headline, font(SERIF_BOLD, 36), text_w)
    ty = text_block(draw, tx, ty, hl, font(SERIF_BOLD, 36), INK, 42)
    ty += 6
    bl = wrap(draw, body, font(SANS, 17), text_w)
    ty = text_block(draw, tx, ty, bl, font(SANS, 17), (40, 38, 34), 23)
    assert ty <= ly + lh - 26, "lead body overflow: ends %d, limit %d" % (
        ty, ly + lh - 26)
    draw.text((tx, ly + lh - 24), source, font=font(SANS_BOLD, 13), fill=GREY)
    caption = "A US jet went down; tankers burned off Fujairah."
    draw.text((sx, sy + 176 + 8), caption, font=font(SANS, 12), fill=GREY)

    # ---- two rows of two cards, 200 tall ----
    gap = 12
    card_w = (R - M - gap) // 2
    card_h = 200
    y1 = ly + lh + gap
    for i, story in enumerate(STORIES[:4]):
        row, col = divmod(i, 2)
        cx = M + col * (card_w + gap)
        cy = y1 + row * (card_h + gap)
        draw_card(draw, img, cx, cy, card_w, card_h, *story,
                  headline_size=22, body_size=15, scene_w=130, scene_h=96)

    # ---- full-width climate strip, 872..968 ----
    y3 = y1 + 2 * card_h + gap
    strip_h = 96
    draw.rectangle([M, y3, R, y3 + strip_h], outline=(190, 184, 168), width=1)
    kicker, headline, body, scene_key, source = STORIES[4]
    pad = 10
    tx = M + pad
    ty = y3 + pad
    sx = R - pad - 150
    sy = y3 + pad
    img.paste(SCENES[scene_key](150, 72), (sx, sy))
    draw.rectangle([sx, sy, sx + 150, sy + 72], outline=INK, width=1)
    text_w = sx - pad - tx
    draw.text((tx, ty), kicker, font=font(SANS_BOLD, 14), fill=RED)
    ty += 19
    hl = wrap(draw, headline, font(SERIF_BOLD, 22), text_w)
    ty = text_block(draw, tx, ty, hl, font(SERIF_BOLD, 22), INK, 26)
    bl = wrap(draw, body, font(SANS, 14), text_w)
    ty = text_block(draw, tx, ty, bl, font(SANS, 14), (40, 38, 34), 19)
    assert ty <= y3 + strip_h - 22, "strip body overflow: ends %d, limit %d" % (
        ty, y3 + strip_h - 22)
    draw.text((tx, y3 + strip_h - 20), source, font=font(SANS_BOLD, 12), fill=GREY)

    # ---- footer ----
    fy = y3 + strip_h + 10
    rule(draw, M, R, fy, 1, fill=GREY)
    foot = ("Compiled Sunday 6 December 2026 from reports published 5-6 December 2026.  "
            "Every story names its source and its date on its card.")
    ff = font(SANS, 13)
    fw = draw.textlength(foot, font=ff)
    draw.text(((W - fw) / 2, fy + 8), foot, font=ff, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()

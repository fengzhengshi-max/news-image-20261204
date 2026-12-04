"""Draw the 4 December 2026 world-news front page as a PNG.

Run:  python3 draw.py [output-path]
The picture is a newspaper front page: one lead story with a drawn
city scene, four shorter stories down the right column, and a ticker
of smaller items along the bottom. Every pixel is drawn here with
Pillow shapes and text; no photo or outside image is used.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 675
OUT_W, OUT_H = 1024, 576  # the gate caps each side at 1024 px

PAPER = (247, 243, 234)
INK = (20, 20, 24)
NAVY = (18, 33, 61)
NAVY_LIGHT = (30, 52, 92)
RED = (178, 34, 34)
RED_SOFT = (214, 69, 65)
AMBER = (232, 164, 32)
TEAL = (15, 118, 110)
GREY = (110, 108, 100)
LINE = (200, 192, 175)
CARD = (255, 255, 255)
SKY_TOP = (38, 64, 110)
SKY_BOT = (214, 140, 82)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    """Split text into lines that fit inside width pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_skyline(draw, x0, y0, x1, y1):
    """Dusk skyline with a struck mall block, smoke and blast glow."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY_TOP)
    # low sun band
    for i in range(60):
        t = i / 60
        r = int(SKY_TOP[0] + (SKY_BOT[0] - SKY_TOP[0]) * t)
        g = int(SKY_TOP[1] + (SKY_BOT[1] - SKY_TOP[1]) * t)
        b = int(SKY_TOP[2] + (SKY_BOT[2] - SKY_TOP[2]) * t)
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=(r, g, b))
    # blast glow behind the mall block
    cx, cy = x0 + int((x1 - x0) * 0.62), y0 + 118
    for rad, col in ((86, (255, 196, 90)), (60, (255, 150, 60)),
                     (36, (255, 110, 40))):
        draw.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col)
    # buildings, back row lighter, front row dark
    back = [(0, 150, 70, 60), (78, 128, 64, 82), (150, 158, 86, 52),
            (244, 138, 60, 72), (312, 160, 78, 50), (398, 142, 66, 68),
            (472, 152, 74, 58), (554, 132, 60, 78)]
    for bx, by, bw, bh in back:
        draw.rectangle([x0 + bx, y1 - bh - 26, x0 + bx + bw, y1 - 26],
                       fill=(72, 84, 118))
    front = [(20, 96, 84), (128, 118, 96), (250, 84, 74), (356, 126, 104),
             (500, 92, 82)]
    for bx, bh, bw in front:
        draw.rectangle([x0 + bx, y1 - bh - 26, x0 + bx + bw, y1 - 26],
                       fill=(24, 28, 44))
        for wy in range(y1 - bh - 14, y1 - 34, 16):
            for wx in range(x0 + bx + 8, x0 + bx + bw - 8, 16):
                draw.rectangle([wx, wy, wx + 6, wy + 8], fill=(255, 214, 120))
    # the mall block, mid-left, with a broken roofline and smoke
    mx0, my0 = x0 + 300, y1 - 96
    draw.rectangle([mx0, my0, mx0 + 150, y1 - 26], fill=(38, 40, 58))
    draw.polygon([(mx0, my0), (mx0 + 52, my0 - 26), (mx0 + 96, my0),
                  (mx0 + 150, my0)], fill=(52, 54, 74))
    for sx in range(mx0 + 12, mx0 + 140, 22):
        draw.rectangle([sx, my0 + 16, sx + 12, my0 + 30], fill=(255, 214, 120))
    # smoke column rising from the roof, kept inside the picture
    smoke = [(mx0 + 62, my0 - 22, 22), (mx0 + 74, my0 - 42, 28),
             (mx0 + 58, my0 - 60, 34), (mx0 + 78, my0 - 78, 38)]
    for sx, sy, sr in smoke:
        draw.ellipse([sx - sr // 2, sy - sr // 2, sx + sr // 2, sy + sr // 2],
                     fill=(90, 88, 92))
    # three small drones in the sky
    for dx, dy in ((x0 + 60, y0 + 34), (x0 + 150, y0 + 58), (x0 + 470, y0 + 26)):
        draw.ellipse([dx - 5, dy - 3, dx + 5, dy + 3], fill=(20, 20, 24))
        draw.line([(dx - 12, dy), (dx + 12, dy)], fill=(20, 20, 24), width=2)
    # ground line
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(16, 18, 30))


def icon_chip(draw, x, y, s, col):
    draw.rounded_rectangle([x, y, x + s, y + s], radius=4, fill=col)
    draw.rectangle([x + s * 0.28, y + s * 0.28, x + s * 0.72, y + s * 0.72],
                   fill=(255, 255, 255))
    for i in range(3):
        px = x + s * (0.28 + i * 0.22)
        draw.line([(px, y - 6), (px, y)], fill=col, width=3)
        draw.line([(px, y + s), (px, y + s + 6)], fill=col, width=3)
        py = y + s * (0.28 + i * 0.22)
        draw.line([(x - 6, py), (x, py)], fill=col, width=3)
        draw.line([(x + s, py), (x + s + 6, py)], fill=col, width=3)


def icon_dome(draw, x, y, s, col):
    draw.pieslice([x, y, x + s, y + s], start=180, end=360, fill=col)
    draw.rectangle([x, y + s // 2, x + s, y + s], fill=col)
    for i in range(4):
        cx = x + s * (0.18 + i * 0.22)
        draw.rectangle([cx - 2, y + s * 0.58, cx + 2, y + s], fill=PAPER)
    draw.rectangle([x - 4, y + s * 0.5, x + s + 4, y + s * 0.56], fill=col)
    draw.rectangle([x - 6, y + s, x + s + 6, y + s + 5], fill=col)


def icon_chess(draw, x, y, s, col):
    cell = s // 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                draw.rectangle([x + c * cell, y + r * cell,
                                x + (c + 1) * cell, y + (r + 1) * cell],
                               fill=col)
    draw.rectangle([x, y, x + s, y + s], outline=col, width=3)
    draw.ellipse([x + s * 0.3, y + s * 0.28, x + s * 0.7, y + s * 0.68],
                 fill=RED)


def icon_aid(draw, x, y, s, col):
    draw.rectangle([x + s * 0.1, y + s * 0.3, x + s * 0.9, y + s * 0.95],
                   fill=col)
    draw.polygon([(x + s * 0.1, y + s * 0.3), (x + s * 0.5, y),
                  (x + s * 0.9, y + s * 0.3)], fill=(col[0] + 30,
                   col[1] + 30, col[2] + 30))
    draw.rectangle([x + s * 0.42, y + s * 0.48, x + s * 0.58, y + s * 0.8],
                   fill=(255, 255, 255))
    draw.rectangle([x + s * 0.3, y + s * 0.6, x + s * 0.7, y + s * 0.68],
                   fill=(255, 255, 255))


def story_block(draw, x, y, w, tag, tag_col, headline, fact, icon_fn):
    draw.rectangle([x, y, x + w, y + 2], fill=tag_col)
    draw.text((x, y + 8), tag, font=font(SANS_B, 14), fill=tag_col)
    icon_fn(draw, x + w - 40, y + 6, 34, tag_col)
    hl = wrap(draw, headline, font(SERIF_B, 25), w - 50)
    yy = y + 30
    for line in hl[:2]:
        draw.text((x, yy), line, font=font(SERIF_B, 25), fill=INK)
        yy += 30
    for line in wrap(draw, fact, font(SANS, 15), w):
        draw.text((x, yy + 2), line, font=font(SANS, 15), fill=(74, 72, 66))
        yy += 20
    return yy


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("entry.png")
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 96], fill=NAVY)
    d.text((36, 16), "WORLD NEWS", font=font(SERIF_B, 58), fill=(255, 255, 255))
    d.text((36, 78), "THE DAY IN ONE PICTURE", font=font(SANS_B, 13),
           fill=(170, 190, 220))
    d.rounded_rectangle([W - 396, 20, W - 36, 76], radius=6, fill=RED)
    d.text((W - 380, 28), "FRIDAY", font=font(SANS_B, 20), fill=(255, 255, 255))
    d.text((W - 380, 50), "4 DECEMBER 2026", font=font(SANS_B, 20),
           fill=(255, 255, 255))
    d.rectangle([0, 96, W, 100], fill=AMBER)

    # ---- lead story ----
    lx, lw = 36, 660
    d.text((lx, 116), "UKRAINE  ·  LEAD STORY", font=font(SANS_B, 16), fill=RED)
    head = wrap(d, "MISSILE HITS KYIV MALL", font(SERIF_B, 46), lw)
    yy = 140
    for line in head:
        d.text((lx, yy), line, font=font(SERIF_B, 46), fill=INK)
        yy += 52
    deck = wrap(d, "Four killed as Russia strikes the capital for a third "
                   "straight day", font(SANS, 21), lw)
    for line in deck:
        d.text((lx, yy + 2), line, font=font(SANS, 21), fill=(74, 72, 66))
        yy += 28
    pic_y0, pic_y1 = yy + 12, 500
    draw_skyline(d, lx, pic_y0, lx + lw, pic_y1)
    d.text((lx, pic_y1 + 8), "A shopping mall in Kyiv, hit on Thursday. "
           "Ten people were killed in the capital the day before.",
           font=font(SANS, 14), fill=GREY)
    # fact chips
    chips = [("4", "KILLED IN THE MALL"), ("DAY 3", "OF STRIKES"),
             ("21", "KILLED ON WEDNESDAY")]
    cx = lx
    cy = 536
    for num, label in chips:
        f1, f2 = font(SANS_B, 22), font(SANS_B, 12)
        cw = d.textlength(num, font=f1) + d.textlength(label, font=f2) + 30
        d.rounded_rectangle([cx, cy, cx + cw, cy + 40], radius=20,
                            outline=NAVY, width=2)
        d.text((cx + 12, cy + 8), num, font=f1, fill=RED)
        d.text((cx + 16 + d.textlength(num, font=f1), cy + 13), label,
               font=f2, fill=NAVY)
        cx += cw + 12

    # ---- right column ----
    rx, rw = 728, 436
    d.line([(712, 116), (712, 580)], fill=LINE, width=2)
    stories = [
        ("USA · TECH", TEAL, "Senate grills Nvidia chief",
         "Huang admits AI chips were smuggled to China.",
         icon_chip),
        ("INDIA", NAVY_LIGHT, "Women's quota bills pass",
         "Rajya Sabha votes 177–65 to pass the bills.",
         icon_dome),
        ("SPORT · CHESS", (122, 90, 10), "Gukesh ends losing run",
         "Draw in Game 7 of the World Chess Championship.",
         icon_chess),
        ("AFRICA · AID", (150, 60, 20), "UN seeks $2.8bn to fight hunger",
         "Guterres warns of famine risk in the Horn of Africa.",
         icon_aid),
    ]
    sy = 116
    for tag, col, hl, fact, icon in stories:
        sy = story_block(d, rx, sy, rw, tag, col, hl, fact, icon)
        sy += 12

    # ---- ticker ----
    d.rectangle([0, 592, W, 640], fill=NAVY)
    d.text((36, 606), "ALSO TODAY", font=font(SANS_B, 16), fill=AMBER)
    d.text((170, 606), "Magnitude 4.0 quake rattles Los Angeles  ·  "
           "Sheikh Hasina delays return to Bangladesh  ·  "
           "Anthropic to open AI lab in India",
           font=font(SANS, 16), fill=(255, 255, 255))

    # ---- footer ----
    d.text((36, 650), "Sources: Reuters · The Economic Times · Edex Live  —  "
           "4 December 2026", font=font(SANS, 13), fill=GREY)
    d.text((W - 36 - d.textlength("ONE DAY · ONE PICTURE", font(SANS_B, 13)),
            650), "ONE DAY · ONE PICTURE", font=font(SANS_B, 13), fill=GREY)

    img = img.resize((OUT_W, OUT_H), Image.LANCZOS)
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} {img.size} {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()

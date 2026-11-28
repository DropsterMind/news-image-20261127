#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news image (1024x1024, deterministic).

Layout: masthead, one hero story, then three rows of five cards
(16 verified stories).
Every story was verified to a primary source on 27 Nov 2026; see
work/research-20261127.md. Plain PIL shapes only, no external images,
no randomness, no timestamps inside the picture beyond the fixed date.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 240)
INK = (26, 26, 26)
MUTED = (90, 88, 80)
NAVY = (20, 50, 79)
TEAL = (15, 118, 110)
AMBER = (217, 119, 6)
RED = (179, 38, 30)
GREEN = (46, 125, 50)
SKY = (186, 218, 232)
CARD_LINE = (227, 221, 208)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, fnt, fill, max_w, line_h=None):
    """Draw wrapped text; return the y just below the block."""
    if line_h is None:
        line_h = int(fnt.size * 1.25)
    for line in wrap(text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=fill)
        y += line_h
    return y


def card(d, x, y, w, h, scene, headline, fact, accent):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=WHITE,
                        outline=CARD_LINE, width=1)
    # scene band
    d.rounded_rectangle([x, y, x + w, y + 104], radius=10, fill=accent)
    d.rectangle([x, y + 94, x + w, y + 104], fill=accent)
    scene(d, x, y, w, 104)
    ty = y + 114
    ty = text_block(d, x + 10, ty, headline, font(SANS_B, 16), INK, w - 20, 20)
    text_block(d, x + 10, ty + 4, fact, font(SANS, 13), MUTED, w - 20, 17)


# ---------------------------------------------------------------- scenes
def scene_nz(d, x, y, w, h):
    # Wellington parliament: Beehive cylinder + tower, over a seats bar.
    d.rectangle([x, y, x + w, y + h], fill=(223, 232, 238))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 144, 120))
    # Beehive
    bx, by = x + 30, y + 46
    d.rounded_rectangle([bx, by, bx + 92, by + 76], radius=8, fill=(70, 110, 130))
    d.ellipse([bx + 8, by - 16, bx + 84, by + 14], fill=(70, 110, 130))
    for i in range(5):
        d.line([bx + 8, by + 16 + i * 13, bx + 84, by + 16 + i * 13],
               fill=(52, 88, 106), width=2)
    # tower
    tx, ty = x + 150, y + 30
    d.rectangle([tx, ty, tx + 64, ty + 92], fill=(94, 122, 140))
    d.polygon([(tx - 6, ty), (tx + 32, ty - 24), (tx + 70, ty)],
              fill=(60, 88, 106))
    for r in range(3):
        for c in range(3):
            d.rectangle([tx + 10 + c * 18, ty + 12 + r * 26,
                         tx + 22 + c * 18, ty + 30 + r * 26],
                        fill=(240, 236, 220))
    # flag
    d.line([x + w - 46, y + 18, x + w - 46, y + 92], fill=INK, width=3)
    d.polygon([(x + w - 46, y + 18), (x + w - 12, y + 28),
               (x + w - 46, y + 38)], fill=RED)
    # seats bar: 65 of 130
    bar_y = y + h - 14
    d.rectangle([x + 24, bar_y, x + w - 24, bar_y + 8], fill=(200, 200, 200))
    d.rectangle([x + 24, bar_y, x + 24 + (w - 48) // 2, bar_y + 8],
                fill=TEAL)
    d.line([x + 24 + (w - 48) // 2 + 2, bar_y - 3,
            x + 24 + (w - 48) // 2 + 2, bar_y + 11], fill=RED, width=3)


def scene_taiwan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # coast
    d.polygon([(x, y + 52), (x + 90, y + 30), (x + w, y + 58),
               (x + w, y, ), (x, y)], fill=(120, 160, 110))
    # sea
    d.rectangle([x, y + 58, x + w, y + h], fill=(14, 116, 144))
    for i in range(3):
        d.arc([x + 20 + i * 60, y + 96, x + 60 + i * 60, y + 112],
              0, 180, fill=(120, 200, 220), width=2)
    # floating bridge segments
    for i in range(4):
        bx = x + 18 + i * 40
        d.rectangle([bx, y + 78, bx + 34, y + 88], fill=AMBER)
        d.line([bx + 17, y + 78, bx + 17, y + 70], fill=AMBER, width=2)
    # ships
    for sx, sy, s in [(x + 14, y + 66, 0.9), (x + 108, y + 60, 0.75)]:
        d.polygon([(sx, sy + 12), (sx + 52 * s, sy + 12),
                   (sx + 44 * s, sy + 26), (sx + 8 * s, sy + 26)],
                  fill=(40, 40, 44))
        d.rectangle([sx + 18 * s, sy, sx + 30 * s, sy + 12], fill=(40, 40, 44))
    # satellite
    d.line([x + w - 58, y + 12, x + w - 30, y + 34], fill=MUTED, width=2)
    d.rectangle([x + w - 52, y + 16, x + w - 34, y + 30], fill=(90, 90, 96))
    d.polygon([(x + w - 52, y + 20), (x + w - 66, y + 10),
               (x + w - 66, y + 26)], fill=(60, 90, 160))
    d.polygon([(x + w - 34, y + 20), (x + w - 20, y + 10),
               (x + w - 20, y + 26)], fill=(60, 90, 160))


def scene_korea(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 240))
    d.rectangle([x, y + 74, x + w, y + h], fill=(29, 94, 168))
    for i in range(3):
        d.arc([x + 16 + i * 58, y + h - 28, x + 56 + i * 58, y + h - 12],
              0, 180, fill=(140, 190, 220), width=2)
    # border line
    d.line([x + w // 2, y + 10, x + w // 2, y + h - 8], fill=RED, width=3)
    for i in range(5):
        yy = y + 14 + i * 20
        d.line([x + w // 2, yy, x + w // 2, yy + 10], fill=WHITE, width=3)
    # boat
    bx, by = x + 34, y + 62
    d.polygon([(bx, by + 10), (bx + 64, by + 10), (bx + 54, by + 26),
               (bx + 10, by + 26)], fill=(250, 250, 250))
    d.rectangle([bx + 22, by, bx + 42, by + 10], fill=(200, 60, 50))
    d.line([bx + 32, by - 16, bx + 32, by], fill=INK, width=2)
    d.polygon([(bx + 32, by - 16), (bx + 52, by - 10), (bx + 32, by - 4)],
              fill=RED)
    # arrow home
    d.line([x + w - 96, y + 34, x + w - 40, y + 34], fill=TEAL, width=4)
    d.polygon([(x + w - 40, y + 34), (x + w - 54, y + 26),
               (x + w - 54, y + 42)], fill=TEAL)


def scene_australia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 226, 200))
    # courthouse
    cx, cy = x + 40, y + 18
    d.polygon([(cx, cy + 18), (cx + 105, cy + 18), (cx + 52, cy - 8)],
              fill=(124, 45, 18))
    d.rectangle([cx + 6, cy + 18, cx + 99, cy + 26], fill=(150, 70, 30))
    for i in range(4):
        d.rectangle([cx + 12 + i * 24, cy + 26, cx + 24 + i * 24, cy + 84],
                    fill=(220, 205, 170))
    d.rectangle([cx, cy + 84, cx + 105, cy + 92], fill=(150, 70, 30))
    # scales
    sx, sy = x + w - 62, y + 78
    d.line([sx, sy - 26, sx, sy + 14], fill=INK, width=3)
    d.line([sx - 22, sy - 22, sx + 22, sy - 22], fill=INK, width=3)
    d.polygon([(sx - 22, sy - 22), (sx - 32, sy - 6), (sx - 12, sy - 6)],
              fill=AMBER)
    d.polygon([(sx + 22, sy - 22), (sx + 12, sy - 6), (sx + 32, sy - 6)],
              fill=AMBER)


def scene_turkey(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 236, 224))
    # dome
    d.ellipse([x + 52, y + 26, x + 132, y + 96], fill=(22, 101, 52))
    d.rectangle([x + 52, y + 66, x + 132, y + 104], fill=(22, 101, 52))
    d.line([x + 92, y + 12, x + 92, y + 26], fill=(212, 175, 55), width=3)
    d.ellipse([x + 86, y + 6, x + 98, y + 16], fill=(212, 175, 55))
    # minarets
    for mx in (x + 24, x + 150):
        d.rectangle([mx, y + 40, mx + 10, y + 104], fill=(200, 200, 200))
        d.polygon([(mx - 3, y + 40), (mx + 5, y + 24), (mx + 13, y + 40)],
                  fill=(22, 101, 52))
    # three stars (three parties)
    for sx in (x + 34, x + 88, x + 142):
        d.ellipse([sx, y + 88, sx + 14, y + 100], fill=(212, 175, 55))


def scene_latvia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 41, 59))
    for sx, sy in [(30, 30), (90, 55), (150, 24), (60, 80), (120, 88)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    # radar arcs
    cx, cy = x + 44, y + 96
    for r in (18, 30, 42):
        d.arc([cx - r, cy - r, cx + r, cy + r], 270, 360,
              fill=(74, 222, 128), width=2)
    d.line([cx, cy, cx + 30, cy - 30], fill=(74, 222, 128), width=2)
    # drone
    dx, dy = x + 104, y + 44
    d.ellipse([dx - 8, dy - 6, dx + 8, dy + 6], fill=(220, 220, 220))
    for px, py in [(-16, -10), (16, -10), (-16, 10), (16, 10)]:
        d.line([dx, dy, dx + px, dy + py], fill=(160, 160, 160), width=2)
        d.ellipse([dx + px - 7, dy + py - 2, dx + px + 7, dy + py + 2],
                  fill=(200, 200, 200))
    # jet
    jx, jy = x + 130, y + 92
    d.polygon([(jx, jy), (jx + 34, jy - 6), (jx + 34, jy + 6)], fill=RED)
    d.polygon([(jx + 8, jy - 12), (jx + 20, jy), (jx + 8, jy + 2)],
              fill=RED)


def scene_serbia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 228, 226))
    # parliament block
    px, py = x + 24, y + 44
    d.rectangle([px, py, px + 136, py + 66], fill=(120, 124, 130))
    d.polygon([(px + 8, py), (px + 68, py - 22), (px + 128, py)],
              fill=(90, 94, 100))
    for i in range(5):
        d.rectangle([px + 12 + i * 24, py + 14, px + 26 + i * 24, py + 52],
                    fill=(240, 240, 238))
    # clock
    cx, cy = x + w - 44, y + 34
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=WHITE,
              outline=INK, width=2)
    d.line([cx, cy, cx, cy - 13], fill=INK, width=3)
    d.line([cx, cy, cx + 10, cy + 4], fill=INK, width=3)
    # empty chair
    chx, chy = x + 62, y + 82
    d.rectangle([chx, chy, chx + 60, chy + 8], fill=(150, 70, 30))
    d.rectangle([chx + 6, chy + 8, chx + 12, chy + 26], fill=(120, 55, 20))
    d.rectangle([chx + 48, chy + 8, chx + 54, chy + 26], fill=(120, 55, 20))


def scene_china_stocks(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(254, 242, 242))
    # buildings
    for bx, bh, bc in [(18, 52, (180, 180, 180)), (48, 78, (150, 150, 150)),
                       (84, 44, (200, 200, 200)), (150, 60, (170, 170, 170))]:
        d.rectangle([x + bx, y + h - 10 - bh, x + bx + 22, y + h - 10],
                    fill=bc)
    # rising line
    pts = [(x + 16, y + 92), (x + 52, y + 84), (x + 82, y + 88),
           (x + 112, y + 62), (x + 142, y + 56), (x + 168, y + 26)]
    d.line(pts, fill=(185, 28, 28), width=4)
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 14, pts[-1][1] - 2),
               (pts[-1][0] - 2, pts[-1][1] + 12)], fill=(185, 28, 28))
    d.text((x + 20, y + 12), "+3%", font=font(SANS_B, 26), fill=(185, 28, 28))


def scene_asia_markets(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 23, 42))
    # ticker rows
    rows = [("NIKKEI", "+0.7%", GREEN), ("BRENT", "$96.14", AMBER),
            ("DOLLAR", "+1.8%", GREEN)]
    for i, (name, val, col) in enumerate(rows):
        yy = y + 18 + i * 34
        d.text((x + 14, yy), name, font=font(SANS_B, 16), fill=WHITE)
        d.text((x + 104, yy), val, font=font(SANS_B, 16), fill=col)
        d.polygon([(x + 92, yy + 12), (x + 98, yy + 4), (x + 104, yy + 12)],
                  fill=col)


def scene_duterte(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 235, 220))
    # podium
    px, py = x + 56, y + 44
    d.polygon([(px, py), (px + 72, py), (px + 62, py + 58),
               (px + 10, py + 58)], fill=(120, 72, 20))
    d.rectangle([px + 8, py + 58, px + 64, py + 66], fill=(90, 52, 14))
    # microphone
    d.line([px + 36, py - 18, px + 36, py], fill=INK, width=3)
    d.ellipse([px + 30, py - 28, px + 42, py - 16], fill=INK)
    # gavel
    gx, gy = x + w - 58, y + 84
    d.line([gx, gy, gx + 34, gy - 18], fill=(90, 52, 14), width=4)
    d.rectangle([gx + 26, gy - 26, gx + 44, gy - 12], fill=(60, 35, 10))
    # flag pole
    d.line([x + 22, y + 16, x + 22, y + 104], fill=INK, width=3)
    d.polygon([(x + 22, y + 16), (x + 52, y + 24), (x + 22, y + 32)],
              fill=(0, 56, 168))


def scene_costa_rica(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 238, 244))
    # terminal
    tx, ty = x + 20, y + 66
    d.rectangle([tx, ty, tx + 90, ty + 44], fill=(200, 210, 214))
    for i in range(4):
        d.rectangle([tx + 10 + i * 20, ty + 10, tx + 24 + i * 20, ty + 28],
                    fill=(90, 140, 180))
    # plane
    px, py = x + 118, y + 34
    d.ellipse([px, py, px + 52, py + 14], fill=(60, 60, 66))
    d.polygon([(px + 40, py + 4), (px + 62, py - 8), (px + 62, py + 8)],
              fill=(60, 60, 66))
    d.polygon([(px + 12, py + 12), (px + 26, py + 26), (px + 34, py + 12)],
              fill=(60, 60, 66))
    # no-entry sign
    cx, cy = x + w - 40, y + 88
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=WHITE,
              outline=RED, width=5)
    d.line([cx - 13, cy + 13, cx + 13, cy - 13], fill=RED, width=5)


def scene_cloudone(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 23, 42))
    # cloud: three overlapping ellipses
    d.ellipse([x + 28, y + 34, x + 92, y + 72], fill=(200, 210, 225))
    d.ellipse([x + 58, y + 20, x + 122, y + 58], fill=(220, 228, 238))
    d.ellipse([x + 96, y + 36, x + 156, y + 72], fill=(200, 210, 225))
    d.rectangle([x + 28, y + 58, x + 156, y + 72], fill=(200, 210, 225))
    # red warning triangle
    tx, ty = x + 132, y + 78
    d.polygon([(tx, ty), (tx + 34, ty), (tx + 17, ty - 24)],
              fill=(220, 38, 38))
    d.text((tx + 14, ty - 20), "!", font=font(SANS_B, 16), fill=WHITE)
    # breach crack
    d.line([(x + 40, y + 84), (x + 58, y + 76), (x + 72, y + 88),
            (x + 90, y + 78)], fill=(220, 38, 38), width=3)


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 41, 59))
    for sx, sy in [(24, 18), (80, 12), (150, 22), (60, 88), (120, 92)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=WHITE)
    # three drones in formation
    for dx, dy in [(x + 48, y + 34), (x + 96, y + 26), (x + 140, y + 40)]:
        d.ellipse([dx - 9, dy - 5, dx + 9, dy + 5], fill=(220, 220, 220))
        for px, py in [(-15, -8), (15, -8), (-15, 8), (15, 8)]:
            d.line([dx, dy, dx + px, dy + py], fill=(160, 160, 160),
                   width=2)
            d.ellipse([dx + px - 6, dy + py - 2, dx + px + 6, dy + py + 2],
                      fill=(200, 200, 200))
    # explosion burst, lower left
    ex, ey = x + 34, y + 86
    for k in range(8):
        ang = k * 3.14159 / 4
        import math
        ex2 = ex + int(16 * math.cos(ang))
        ey2 = ey + int(16 * math.sin(ang))
        d.line([ex, ey, ex2, ey2], fill=(245, 158, 11), width=3)
    d.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=(220, 38, 38))


def scene_spain(d, x, y, w, h):
    # Spanish flag bands as the backdrop
    d.rectangle([x, y, x + w, y + 26], fill=(170, 21, 27))
    d.rectangle([x, y + 26, x + w, y + 78], fill=(241, 191, 0))
    d.rectangle([x, y + 78, x + w, y + h], fill=(170, 21, 27))
    # ballot box
    bx, by = x + 56, y + 34
    d.rectangle([bx, by, bx + 72, by + 52], fill=WHITE, outline=INK, width=2)
    d.rectangle([bx + 22, by + 6, bx + 50, by + 12], fill=INK)
    # ballot paper going in
    d.polygon([(bx + 26, by - 16), (bx + 46, by - 16), (bx + 46, by + 8),
               (bx + 26, by + 8)], fill=(255, 255, 255),
              outline=(170, 21, 27))
    d.line([bx + 30, by - 10, bx + 42, by - 10], fill=(170, 21, 27), width=2)
    d.line([bx + 30, by - 4, bx + 42, by - 4], fill=(170, 21, 27), width=2)


def scene_hunger(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 220, 180))
    # sun
    d.ellipse([x + w - 52, y + 12, x + w - 20, y + 44], fill=(217, 119, 6))
    # cracked earth lines
    for x1, y1, x2, y2 in [(20, 60, 60, 74), (60, 74, 110, 66),
                           (110, 66, 150, 80), (90, 88, 130, 96)]:
        d.line([x + x1, y + y1, x + x2, y + y2], fill=(150, 110, 60),
               width=2)
    # empty bowl
    bx, by = x + 56, y + 62
    d.pieslice([bx, by, bx + 72, by + 34], 0, 180, fill=(120, 72, 20))
    d.rectangle([bx, by, bx + 72, by + 4], fill=(150, 95, 30))
    # wheat stalk
    wx = x + 150
    d.line([wx, y + 52, wx, y + 96], fill=(180, 140, 40), width=3)
    for wy in (56, 68, 80):
        d.ellipse([wx - 8, y + wy, wx + 8, y + wy + 10],
                  fill=(200, 160, 50))


def scene_forest(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(46, 125, 50))
    # mowing stripes
    for i in range(4):
        d.rectangle([x, y + i * 26, x + w, y + i * 26 + 13],
                    fill=(52, 138, 56) if i % 2 == 0 else (46, 125, 50))
    # halfway line + centre circle
    d.line([x, y + h // 2, x + w, y + h // 2], fill=WHITE, width=2)
    d.ellipse([x + w // 2 - 18, y + h // 2 - 18, x + w // 2 + 18,
               y + h // 2 + 18], outline=WHITE, width=2)
    # goal, right side
    d.rectangle([x + w - 26, y + 22, x + w - 8, y + 82], outline=WHITE,
                width=3)
    # ball
    d.ellipse([x + 30, y + 66, x + 48, y + 84], fill=WHITE)
    d.ellipse([x + 36, y + 72, x + 42, y + 78], fill=INK)


CARDS = [
    (scene_taiwan, "China's Taiwan landing drills",
     "Satellite study: ships built an 800m bridge", (14, 116, 144)),
    (scene_korea, "Six North Koreans sent home",
     "Boat crossed the border Friday; one stayed", (29, 94, 168)),
    (scene_australia, "Australia sanctions Iran-linked pair",
     "Accused of 2024 synagogue arson attacks", (124, 45, 18)),
    (scene_turkey, "Turkey ratifies Mecca defence pact",
     "Deal with Pakistan and Saudi Arabia signed", (22, 101, 52)),
    (scene_latvia, "Drone intrudes into Latvian airspace",
     "NATO jets scrambled; no damage reported", (30, 41, 59)),
    (scene_serbia, "Serbia's new rulers still lack a PM",
     "No cabinet a month on; budget deadline nears", (90, 94, 100)),
    (scene_china_stocks, "China stocks surge on Beijing pledge",
     "Shanghai +3%, best session in two years", (185, 28, 28)),
    (scene_asia_markets, "Asian shares steady; dollar climbs",
     "Nikkei +0.7%, Brent $96.14, dollar up", (15, 23, 42)),
    (scene_duterte, "Duterte: resignation out of question",
     "VP defiant as trial proceeds", (120, 72, 20)),
    (scene_costa_rica, "Costa Rica bars UN envoy at airport",
     "Albanese denied entry over 'terror alert'", (14, 116, 144)),
    (scene_cloudone, "Hackers breach USAF Cloud One",
     "Control plane reached; culprit unknown", (15, 23, 42)),
    (scene_drones, "155 Russian drones hit Ukraine",
     "One killed; NATO jets scrambled", (179, 38, 30)),
    (scene_spain, "Spain ends election campaign",
     "Final rallies Friday; vote Sunday", (185, 28, 28)),
    (scene_hunger, "UN: hunger worsens in 16 hotspots",
     "Famine risk in Sudan, South Sudan", (217, 119, 6)),
    (scene_forest, "Forest stun Chelsea 3-2",
     "Gibbs-White double; third straight loss", (46, 125, 50)),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 56], fill=NAVY)
    d.text((25, 10), "FRIDAY, 27 NOVEMBER 2026", font=font(SANS_B, 28),
           fill=WHITE)
    d.text((W - 25 - font(SANS, 17).getlength("THE DAY'S WORLD NEWS IN ONE IMAGE"),
            21), "THE DAY'S WORLD NEWS IN ONE IMAGE",
           font=font(SANS, 17), fill=(180, 200, 220))

    # hero: New Zealand
    hx, hy, hw, hh = 25, 66, W - 50, 240
    d.rounded_rectangle([hx, hy, hx + hw, hy + hh], radius=12, fill=WHITE,
                        outline=CARD_LINE, width=1)
    scene_nz(d, hx, hy, 400, hh)
    tx = hx + 424
    text_block(d, tx, hy + 18, "Coalition falls one seat short",
               font(SANS_B, 36), INK, hw - 448, 44)
    text_block(d, tx, hy + 112,
               "Luxon's coalition wins 65 of 130 seats, one short of a "
               "majority. The centrist Opportunity Party now decides who "
               "governs New Zealand.",
               font(SANS, 17), MUTED, hw - 448, 22)
    d.text((tx, hy + 208), "WELLINGTON  •  FINAL COUNT",
           font=font(SANS_B, 15), fill=TEAL)

    # card rows
    cw, ch, gap = 185, 216, 12
    for row in range(3):
        y = 316 + row * (ch + 12)
        for col in range(5):
            scene, headline, fact, accent = CARDS[row * 5 + col]
            card(d, 25 + col * (cw + gap), y, cw, ch, scene, headline,
                 fact, accent)

    # footer
    d.text((25, 1000), "27 NOVEMBER 2026  •  SIXTEEN VERIFIED STORIES",
           font=font(SANS_B, 14), fill=MUTED)
    d.text((W - 25 - font(SANS, 14).getlength("make.fun — news-image-20261127"),
            1002), "make.fun — news-image-20261127",
           font=font(SANS, 14), fill=MUTED)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

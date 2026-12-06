#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 news-image newspaper.

Canvas 2048x2048, flat vector art only (zero gradients), warm cream paper,
muted palette. Saves entry.png at 2048, then downscales with PIL LANCZOS to
1024x1024 IN PLACE so re-running reproduces the submitted file exactly.
Also keeps entry-2048.png for full-res verification (not submitted).

Content: research-20261205.md — 31 stories (3 leads + 12 cards + 16 briefs),
9 regions, 17 fields. Layout follows doanhung #1 (top05/01-doanhung.webp)
pattern-for-pattern: navy top bar, serif masthead + red date box, numbers
strip on cream, 3 leads, cards, gold narrative timeline, dark navy map +
briefs, red DATE CHECK box.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 2048
MX = 28                      # side margin
CW = W - 2 * MX              # content width = 1992

# --- palette: flat, warm cream + muted (NO gradients anywhere) ---
CREAM   = (247, 241, 227)
PAPER   = (250, 246, 236)
NAVY    = (22, 35, 63)
NAVY2   = (30, 48, 84)
NAVY3   = (16, 26, 48)
RED     = (178, 34, 34)
RED_DK  = (150, 26, 26)
GOLD    = (201, 162, 39)
GOLD_BG = (212, 175, 55)
INK     = (26, 26, 26)
MUTED   = (96, 90, 78)
LINE    = (200, 190, 168)
GREEN   = (46, 125, 50)     # CONFIRMED badge
ORANGE  = (196, 108, 18)    # REPORTED badge
BLUE    = (38, 84, 138)     # OFFICIAL badge
GREY    = (108, 108, 108)   # CLAIM badge
WHITE   = (255, 255, 255)
SAGE    = (134, 160, 110)   # map continents
SAGE_DK = (110, 136, 90)

FD = "/usr/share/fonts/truetype/dejavu"
SERIF   = os.path.join(FD, "DejaVuSerif.ttf")
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SANS    = os.path.join(FD, "DejaVuSans.ttf")
SANS_B  = os.path.join(FD, "DejaVuSans-Bold.ttf")


def F(size, serif=False, bold=False):
    if serif:
        return ImageFont.truetype(SERIF_B if bold else SERIF, size)
    return ImageFont.truetype(SANS_B if bold else SANS, size)


def wrap(d, text, font, max_w):
    """Greedy word wrap to a list of lines fitting max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, x, y, lines, font, color, lh):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=color)
        y += lh
    return y


def badge(d, x_right, y, text, bg, h=30, fsize=21):
    """Status pill, text vertically centred (anchor lm) — the 5 Dec v5 fix:
    never draw badge text with anchor 'la' near a pill edge."""
    f = F(fsize, bold=True)
    tw = d.textlength(text, font=f)
    w = int(tw + 22)
    x = int(x_right - w)
    d.rounded_rectangle([x, y, x_right, y + h], radius=h // 2, fill=bg)
    d.text((x + 11, y + h / 2), text, font=f, fill=WHITE, anchor="lm")
    return x


def tag(d, x_right, y, text, h=34, fsize=20):
    """Red tag pill at the top-right corner of a scene."""
    f = F(fsize, bold=True)
    tw = d.textlength(text, font=f)
    w = int(tw + 20)
    x = int(x_right - w)
    d.rounded_rectangle([x, y, x_right, y + h], radius=4, fill=RED)
    d.text((x + 10, y + h / 2), text, font=f, fill=WHITE, anchor="lm")
    return x


def num_circle(d, cx, cy, n, diam=56, fsize=26):
    d.ellipse([cx - diam // 2, cy - diam // 2, cx + diam // 2, cy + diam // 2],
              fill=RED, outline=WHITE, width=3)
    f = F(fsize, bold=True)
    d.text((cx, cy), str(n), font=f, fill=WHITE, anchor="mm")


def rule(d, x0, x1, y, color=LINE, width=2):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


# =====================================================================
# SCENES — flat vector, solid colours only. Each takes (d, x, y, w, h).
# =====================================================================

def scene_ukraine(d, x, y, w, h):
    """Night city + Kaniv dam. Sky, moon, skyline, fire, dam, river, missiles."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 38, 66))
    d.ellipse([x + w - 130, y + 22, x + w - 62, y + 90], fill=(240, 230, 200))
    # missile streaks
    for (x0, y0, x1, y1) in [(x + 60, y + 30, x + 150, y + 110),
                             (x + w - 260, y + 18, x + w - 170, y + 96)]:
        d.line([(x0, y0), (x1, y1)], fill=(255, 220, 120), width=6)
        d.ellipse([x1 - 8, y1 - 8, x1 + 8, y1 + 8], fill=(255, 180, 60))
    # skyline, back row
    bw = w / 9
    heights = [0.42, 0.55, 0.38, 0.62, 0.48, 0.58, 0.40, 0.52, 0.45]
    base = y + h * 0.62
    for i, hh in enumerate(heights):
        bx = x + i * bw
        d.rectangle([bx + 3, base - h * hh, bx + bw - 3, base], fill=(52, 54, 70))
        for wy in range(3):
            for wx in range(2):
                if (i * 3 + wy * 2 + wx) % 3:
                    d.rectangle([bx + 10 + wx * 16, base - h * hh + 12 + wy * 22,
                                 bx + 20 + wx * 16, base - h * hh + 24 + wy * 22],
                                fill=(255, 200, 90))
    # fire in one building
    fx = x + w * 0.44
    d.polygon([(fx - 34, base - 6), (fx - 12, base - 70), (fx + 6, base - 30),
               (fx + 26, base - 78), (fx + 40, base - 6)], fill=(230, 110, 40))
    d.polygon([(fx - 16, base - 6), (fx - 4, base - 44), (fx + 12, base - 6)],
              fill=(255, 190, 60))
    # smoke
    for (sx, sy, sr) in [(fx - 30, base - 110, 26), (fx + 10, base - 140, 32),
                         (fx + 44, base - 118, 22)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(72, 72, 82))
    # dam wall across the bottom
    dy = y + h * 0.72
    d.rectangle([x, dy, x + w, dy + h * 0.12], fill=(120, 118, 112))
    for i in range(9):
        px = x + i * (w / 9) + 8
        d.rectangle([px, dy, px + 10, dy + h * 0.12], fill=(96, 94, 88))
    # broken section with water bursting through
    bx = x + w * 0.62
    d.rectangle([bx, dy, bx + w * 0.16, dy + h * 0.12], fill=(40, 70, 110))
    d.polygon([(bx, dy + h * 0.12), (bx + w * 0.16, dy + h * 0.12),
               (bx + w * 0.10, y + h), (bx + w * 0.06, y + h)], fill=(52, 96, 140))
    # river
    d.rectangle([x, dy + h * 0.12, x + w, y + h], fill=(40, 70, 110))
    for i in range(5):
        wx = x + 40 + i * (w / 5)
        d.line([(wx, y + h - 18 - (i % 2) * 10), (wx + 60, y + h - 18 - (i % 2) * 10)],
               fill=(120, 170, 210), width=4)


def scene_rekodiq(d, x, y, w, h):
    """Desert mining camp: sun, mountains, dunes, containers, headframe, truck."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 200, 150))
    d.ellipse([x + w - 140, y + 26, x + w - 66, y + 100], fill=(240, 180, 60))
    # mountains
    d.polygon([(x, y + h * 0.42), (x + w * 0.22, y + h * 0.14),
               (x + w * 0.44, y + h * 0.42)], fill=(170, 120, 80))
    d.polygon([(x + w * 0.34, y + h * 0.42), (x + w * 0.58, y + h * 0.10),
               (x + w * 0.82, y + h * 0.42)], fill=(150, 104, 68))
    d.polygon([(x + w * 0.52, y + h * 0.16), (x + w * 0.58, y + h * 0.10),
               (x + w * 0.64, y + h * 0.16)], fill=(250, 240, 225))
    # dunes
    d.polygon([(x, y + h * 0.62), (x + w * 0.3, y + h * 0.50),
               (x + w * 0.62, y + h * 0.62), (x, y + h * 0.66)], fill=(228, 186, 124))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(220, 180, 120))
    # headframe (mine tower)
    tx = x + w * 0.72
    d.polygon([(tx - 34, y + h * 0.66), (tx - 12, y + h * 0.30),
               (tx + 12, y + h * 0.30), (tx + 34, y + h * 0.66)], fill=(60, 60, 60))
    d.rectangle([tx - 16, y + h * 0.26, tx + 16, y + h * 0.34], fill=(60, 60, 60))
    d.line([(tx - 30, y + h * 0.62), (tx + 30, y + h * 0.34)], fill=(40, 40, 40), width=4)
    # containers
    for i, col in enumerate([(240, 240, 235), (70, 110, 150), (200, 90, 50)]):
        cx = x + 40 + i * 130
        d.rectangle([cx, y + h * 0.68, cx + 110, y + h * 0.84], fill=col)
        for k in range(4):
            d.line([(cx + 22 + k * 26, y + h * 0.68), (cx + 22 + k * 26, y + h * 0.84)],
                   fill=(0, 0, 0, 40), width=2)
    # truck
    d.rectangle([x + w * 0.52, y + h * 0.82, x + w * 0.66, y + h * 0.92], fill=(180, 60, 40))
    d.rectangle([x + w * 0.60, y + h * 0.76, x + w * 0.66, y + h * 0.84], fill=(180, 60, 40))
    for wx in (x + w * 0.55, x + w * 0.63):
        d.ellipse([wx, y + h * 0.90, wx + 22, y + h * 0.90 + 22], fill=(30, 30, 30))
    # fence posts
    for i in range(8):
        px = x + 20 + i * (w / 8)
        d.line([(px, y + h * 0.60), (px, y + h * 0.68)], fill=(90, 70, 50), width=3)
    d.line([(x + 20, y + h * 0.62), (x + w - 20, y + h * 0.62)], fill=(90, 70, 50), width=3)


def scene_gambia(d, x, y, w, h):
    """Marble voting: sun, tree, coloured drums, marbles, voters, ballot box."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 220, 170))
    d.ellipse([x + 40, y + 24, x + 110, y + 94], fill=(240, 180, 60))
    # tree
    d.rectangle([x + w - 90, y + h * 0.42, x + w - 74, y + h * 0.78], fill=(110, 80, 50))
    d.ellipse([x + w - 150, y + h * 0.22, x + w - 20, y + h * 0.50], fill=(60, 120, 60))
    d.ellipse([x + w - 120, y + h * 0.14, x + w - 44, y + h * 0.38], fill=(74, 138, 70))
    # ground
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(200, 170, 110))
    # drums: green, red, blue, yellow
    cols = [(40, 140, 70), (200, 60, 50), (50, 90, 180), (240, 200, 50)]
    dw = w * 0.17
    for i, col in enumerate(cols):
        dx = x + 40 + i * (dw + 34)
        d.rectangle([dx, y + h * 0.52, dx + dw, y + h * 0.80], fill=col)
        d.ellipse([dx - 4, y + h * 0.48, dx + dw + 4, y + h * 0.56], fill=col)
        d.ellipse([dx + dw * 0.3, y + h * 0.50, dx + dw * 0.7, y + h * 0.54],
                  fill=(30, 30, 30))
    # marbles dropping into drums
    for (mx, my) in [(x + 96, y + h * 0.38), (x + 300, y + h * 0.34),
                     (x + 470, y + h * 0.40)]:
        d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(255, 255, 255))
    # voters (simple figures with coloured shirts)
    for i, col in enumerate([(200, 60, 50), (50, 90, 180), (40, 140, 70)]):
        fx = x + 90 + i * 190
        fy = y + h * 0.62
        d.ellipse([fx - 16, fy - 52, fx + 16, fy - 20], fill=(96, 66, 44))  # head
        d.rectangle([fx - 18, fy - 18, fx + 18, fy + 44], fill=col)          # shirt
        d.rectangle([fx - 16, fy + 44, fx - 2, fy + 92], fill=(50, 50, 55))  # legs
        d.rectangle([fx + 2, fy + 44, fx + 16, fy + 92], fill=(50, 50, 55))
    # ballot box
    d.rectangle([x + w - 210, y + h * 0.66, x + w - 150, y + h * 0.80], fill=(240, 240, 235))
    d.rectangle([x + w - 206, y + h * 0.70, x + w - 154, y + h * 0.72], fill=(30, 30, 30))


def scene_forthood(d, x, y, w, h):
    """US flag, fort wall, firing-squad line, sun."""
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 240))
    d.ellipse([x + w - 80, y + 12, x + w - 24, y + 68], fill=(250, 220, 130))
    # flag on a pole
    d.rectangle([x + 26, y + 8, x + 32, y + h * 0.62], fill=(80, 80, 80))
    fx, fy, fw, fh = x + 34, y + 12, 120, 64
    for i in range(7):
        d.rectangle([fx, fy + i * (fh // 7), fx + fw, fy + (i + 1) * (fh // 7)],
                    fill=(180, 40, 40) if i % 2 == 0 else WHITE)
    d.rectangle([fx, fy, fx + 48, fy + 34], fill=(40, 60, 120))
    for (sx, sy) in [(fx + 10, fy + 8), (fx + 26, fy + 8), (fx + 40, fy + 8),
                     (fx + 18, fy + 20), (fx + 34, fy + 20)]:
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=WHITE)
    # fort wall
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(150, 140, 120))
    for i in range(6):
        cx = x + i * (w / 6)
        d.rectangle([cx, y + h * 0.56, cx + w / 6 - 8, y + h * 0.62], fill=(150, 140, 120))
    # firing-squad line: 5 figures
    for i in range(5):
        px = x + w * 0.42 + i * 52
        d.ellipse([px - 9, y + h * 0.66, px + 9, y + h * 0.66 + 18], fill=(60, 52, 44))
        d.rectangle([px - 10, y + h * 0.66 + 18, px + 10, y + h * 0.88], fill=(70, 78, 60))
        d.line([(px + 12, y + h * 0.74), (px + 30, y + h * 0.70)], fill=(40, 40, 40), width=4)
    # ground
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(120, 110, 90))


def scene_riyadh(d, x, y, w, h):
    """Night Riyadh skyline, Kingdom tower, interceptor burst, stars, moon."""
    import math
    d.rectangle([x, y, x + w, y + h], fill=(20, 25, 50))
    for (sx, sy) in [(x + 30, y + 18), (x + 120, y + 40), (x + w - 90, y + 26),
                     (x + w * 0.5, y + 14), (x + 200, y + 60)]:
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 255, 255))
    d.ellipse([x + w - 70, y + 16, x + w - 26, y + 60], fill=(240, 230, 200))
    # skyline — heights are FRACTIONS of h so buildings never leave the box
    base = y + h * 0.78
    for i, (bw, bhf) in enumerate([(46, 0.42), (60, 0.58), (40, 0.36),
                                   (52, 0.66), (44, 0.48)]):
        bx = x + 14 + i * 58
        bh = h * bhf
        d.rectangle([bx, base - bh, bx + bw, base], fill=(90, 95, 120))
        nwin = max(1, int((bh - 14) // 24))
        for wy in range(nwin):
            wy0 = base - bh + 8 + wy * 24
            d.rectangle([bx + 8, wy0, bx + bw - 8, wy0 + 7], fill=(255, 200, 90))
    # Kingdom Centre tower with arch
    kx = x + w * 0.68
    d.rectangle([kx, y + h * 0.10, kx + 64, base], fill=(110, 115, 140))
    d.pieslice([kx + 8, y + h * 0.10, kx + 56, y + h * 0.10 + 60], 180, 360,
               fill=(20, 25, 50))
    d.rectangle([kx + 8, y + h * 0.10 + 30, kx + 56, y + h * 0.10 + 44], fill=(20, 25, 50))
    # interceptor burst
    bx, by = x + w * 0.42, y + h * 0.30
    for ang in range(0, 360, 45):
        ex = bx + 26 * math.cos(math.radians(ang))
        ey = by + 26 * math.sin(math.radians(ang))
        d.line([(bx, by), (ex, ey)], fill=(255, 180, 60), width=5)
    d.ellipse([bx - 12, by - 12, bx + 12, by + 12], fill=(255, 220, 120))
    # missile streak
    d.line([(x + 40, y + h * 0.16), (bx - 16, by - 8)], fill=(255, 220, 120), width=4)
    d.rectangle([x, base, x + w, y + h], fill=(40, 42, 60))


def scene_tankers(d, x, y, w, h):
    """Dusk sea, three tankers, one burning, smoke, sun."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 170, 90))
    d.ellipse([x + w - 110, y + 16, x + w - 40, y + 86], fill=(250, 210, 110))
    sea = y + h * 0.52
    d.rectangle([x, sea, x + w, y + h], fill=(20, 50, 90))
    for i in range(4):
        wx = x + 20 + i * (w / 4)
        d.line([(wx, sea + 24 + (i % 2) * 14), (wx + 44, sea + 24 + (i % 2) * 14)],
               fill=(90, 140, 190), width=3)
    # tankers
    for i, (tx, tw) in enumerate([(x + 16, 84), (x + w * 0.42, 96)]):
        ty = sea + 6 + i * 8
        d.rectangle([tx, ty, tx + tw, ty + 26], fill=(30, 30, 35))
        d.rectangle([tx + tw * 0.6, ty - 16, tx + tw * 0.72, ty], fill=(180, 50, 40))
    # burning tanker
    bx = x + w * 0.70
    d.rectangle([bx, sea + 10, bx + 90, sea + 36], fill=(30, 30, 35))
    d.polygon([(bx + 18, sea + 10), (bx + 34, sea - 34), (bx + 52, sea - 8),
               (bx + 70, sea - 40), (bx + 82, sea + 10)], fill=(255, 140, 30))
    d.polygon([(bx + 34, sea + 10), (bx + 46, sea - 16), (bx + 60, sea + 10)],
              fill=(255, 200, 80))
    d.ellipse([bx + 20, sea - 44, bx + 62, sea - 12], fill=(80, 80, 85))
    d.ellipse([bx + 44, sea - 50, bx + 84, sea - 18], fill=(96, 96, 100))


def scene_gaza(d, x, y, w, h):
    """Flooded tents: grey sky, rain, tent triangles, flood water, clouds."""
    d.rectangle([x, y, x + w, y + h], fill=(150, 170, 190))
    for (cx, cy, cr) in [(x + 60, y + 18, 34), (x + 170, y + 24, 36), (x + 260, y + 22, 30)]:
        d.ellipse([cx - cr, cy - cr // 2, cx + cr, cy + cr // 2], fill=(120, 130, 140))
    for i in range(14):
        rx = x + 12 + i * 23
        d.line([(rx, y + 44), (rx - 6, y + 66)], fill=(200, 215, 225), width=3)
    # tents
    cols = [(220, 205, 170), (240, 238, 230), (205, 190, 155), (235, 228, 215)]
    for i, col in enumerate(cols):
        tx = x + 18 + i * 76
        ty = y + h * 0.52
        d.polygon([(tx, ty + 48), (tx + 34, ty), (tx + 68, ty + 48)], fill=col)
        d.polygon([(tx + 28, ty + 48), (tx + 34, ty + 30), (tx + 40, ty + 48)],
                  fill=(60, 50, 40))
    # flood water
    wy = y + h * 0.78
    d.rectangle([x, wy, x + w, y + h], fill=(70, 110, 150))
    for i in range(4):
        wx = x + 24 + i * 74
        d.line([(wx, wy + 12 + (i % 2) * 8), (wx + 40, wy + 12 + (i % 2) * 8)],
               fill=(160, 200, 230), width=3)


def scene_doha(d, x, y, w, h):
    """Doha Forum hall: sky, modern hall with arched roof, flags, palms, sun."""
    import math
    d.rectangle([x, y, x + w, y + h], fill=(200, 225, 240))
    d.ellipse([x + w - 76, y + 12, x + w - 20, y + 68], fill=(250, 215, 120))
    # hall
    hx = x + w * 0.16
    d.rectangle([hx, y + h * 0.48, hx + w * 0.68, y + h * 0.86], fill=(240, 240, 235))
    d.pieslice([hx + w * 0.10, y + h * 0.22, hx + w * 0.58, y + h * 0.62], 180, 360,
               fill=(120, 170, 200))
    for i in range(5):
        wx = hx + 24 + i * 44
        d.rectangle([wx, y + h * 0.58, wx + 26, y + h * 0.86], fill=(120, 170, 200))
    # flags row
    fcols = [(200, 60, 50), (255, 255, 255), (50, 90, 180), (40, 140, 70),
             (240, 200, 50), (150, 60, 140)]
    for i, col in enumerate(fcols):
        fx = x + 16 + i * 48
        d.rectangle([fx, y + h * 0.90, fx + 2, y + h], fill=(80, 80, 80))
        d.rectangle([fx + 2, y + h * 0.86, fx + 34, y + h * 0.86 + 14], fill=col)
    # palms
    for px in (x + w - 44, x + w * 0.06):
        d.rectangle([px, y + h * 0.62, px + 6, y + h * 0.90], fill=(110, 80, 50))
        for ang in (-40, 0, 40):
            ex = px + 3 + 26 * math.sin(math.radians(ang))
            ey = y + h * 0.62 - 14 * abs(math.cos(math.radians(ang)))
            d.line([(px + 3, y + h * 0.62), (ex, ey)], fill=(50, 110, 60), width=5)


def scene_bitcoin(d, x, y, w, h):
    """Dark bg, big gold B coin, red down arrow, falling chart, small coins."""
    d.rectangle([x, y, x + w, y + h], fill=(25, 30, 55))
    # falling chart
    pts = [(x + 16, y + h * 0.30), (x + w * 0.30, y + h * 0.42),
           (x + w * 0.55, y + h * 0.36), (x + w * 0.78, y + h * 0.62),
           (x + w - 20, y + h * 0.74)]
    d.line(pts, fill=(220, 60, 50), width=5, joint="curve")
    # coin
    cx, cy, r = x + w * 0.50, y + h * 0.52, 42
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 180, 40),
              outline=(200, 140, 20), width=4)
    f = F(52, bold=True)
    d.text((cx, cy - 4), "B", font=f, fill=(150, 100, 10), anchor="mm")
    d.line([(cx - 12, cy - r - 6), (cx - 12, cy + r + 6)], fill=(150, 100, 10), width=4)
    d.line([(cx + 12, cy - r - 6), (cx + 12, cy + r + 6)], fill=(150, 100, 10), width=4)
    # red down arrow
    ax = x + w - 52
    d.line([(ax, y + 14), (ax, y + h - 30)], fill=(220, 60, 50), width=8)
    d.polygon([(ax - 16, y + h - 44), (ax + 16, y + h - 44), (ax, y + h - 12)],
              fill=(220, 60, 50))
    # small coins
    for (sx, sy, sr) in [(x + 30, y + h - 30, 12), (x + 62, y + h - 22, 9)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(220, 160, 40))


def scene_spicejet(d, x, y, w, h):
    """Plane on runway, terminal, sun, clouds."""
    d.rectangle([x, y, x + w, y + h], fill=(190, 220, 240))
    d.ellipse([x + w - 70, y + 10, x + w - 22, y + 58], fill=(250, 220, 130))
    for (cx, cy, cr) in [(x + 50, y + 16, 26), (x + 120, y + 30, 20)]:
        d.ellipse([cx - cr, cy - cr // 2, cx + cr, cy + cr // 2], fill=WHITE)
    # terminal
    d.rectangle([x + 12, y + h * 0.52, x + 96, y + h * 0.76], fill=(200, 200, 195))
    d.rectangle([x + 20, y + h * 0.58, x + 88, y + h * 0.70], fill=(120, 170, 200))
    # plane
    px, py = x + w * 0.34, y + h * 0.52
    d.ellipse([px, py, px + 170, py + 26], fill=WHITE)
    d.polygon([(px + 150, py + 4), (px + 196, py - 14), (px + 196, py + 12)],
              fill=(200, 50, 40))
    d.polygon([(px + 60, py), (px + 84, py - 26), (px + 100, py)], fill=(200, 200, 205))
    d.rectangle([px + 10, py + 8, px + 60, py + 16], fill=(120, 170, 200))
    d.ellipse([px + 176, py + 8, px + 186, py + 18], fill=(200, 50, 40))
    # runway
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(110, 110, 115))
    for i in range(6):
        dx = x + 14 + i * 52
        d.rectangle([dx, y + h * 0.87, dx + 30, y + h * 0.87 + 6], fill=WHITE)


def scene_machado(d, x, y, w, h):
    """Road convoy: hills, road, cars, crowd, Venezuelan flags, sun."""
    d.rectangle([x, y, x + w, y + h], fill=(230, 220, 190))
    d.ellipse([x + w - 66, y + 10, x + w - 18, y + 58], fill=(250, 210, 110))
    d.polygon([(x, y + h * 0.50), (x + w * 0.35, y + h * 0.28),
               (x + w * 0.70, y + h * 0.50)], fill=(110, 150, 90))
    d.polygon([(x + w * 0.55, y + h * 0.50), (x + w * 0.85, y + h * 0.30),
               (x + w, y + h * 0.50)], fill=(95, 135, 80))
    # road
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.52),
               (x + w * 0.62, y + h * 0.52), (x + w, y + h)], fill=(120, 115, 110))
    d.line([(x + w * 0.46, y + h * 0.66), (x + w * 0.50, y + h)], fill=WHITE, width=4)
    # convoy cars
    for i, col in enumerate([(200, 50, 40), (50, 90, 180), (240, 240, 235)]):
        cx = x + w * 0.36 + i * 62
        cy = y + h * 0.60
        d.rectangle([cx, cy, cx + 52, cy + 20], fill=col)
        d.rectangle([cx + 10, cy - 12, cx + 40, cy], fill=col)
    # crowd figures
    for i in range(4):
        fx = x + 24 + i * 34
        d.ellipse([fx - 7, y + h * 0.70, fx + 7, y + h * 0.70 + 14], fill=(96, 66, 44))
        d.rectangle([fx - 8, y + h * 0.70 + 14, fx + 8, y + h * 0.92], fill=(60, 60, 65))
    # flag (yellow/blue/red)
    d.rectangle([x + w - 60, y + h * 0.56, x + w - 56, y + h * 0.86], fill=(80, 80, 80))
    d.rectangle([x + w - 56, y + h * 0.56, x + w - 16, y + h * 0.56 + 10], fill=(240, 200, 50))
    d.rectangle([x + w - 56, y + h * 0.56 + 10, x + w - 16, y + h * 0.56 + 20],
                fill=(50, 90, 180))
    d.rectangle([x + w - 56, y + h * 0.56 + 20, x + w - 16, y + h * 0.56 + 30],
                fill=(200, 50, 40))


def scene_meloni(d, x, y, w, h):
    """Circus Maximus: sky, Roman columns, stage, crowd, Italian flags."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 210, 150))
    d.ellipse([x + 24, y + 12, x + 76, y + 64], fill=(250, 220, 130))
    # columns
    for i in range(4):
        cx = x + 22 + i * 74
        d.rectangle([cx, y + h * 0.34, cx + 30, y + h * 0.78], fill=(220, 210, 190))
        d.rectangle([cx - 5, y + h * 0.30, cx + 35, y + h * 0.34], fill=(205, 195, 175))
        d.rectangle([cx - 5, y + h * 0.78, cx + 35, y + h * 0.84], fill=(205, 195, 175))
    d.rectangle([x + 12, y + h * 0.24, x + w - 12, y + h * 0.30], fill=(205, 195, 175))
    # stage
    d.rectangle([x + w * 0.62, y + h * 0.66, x + w - 16, y + h * 0.86], fill=(150, 60, 50))
    d.rectangle([x + w * 0.62, y + h * 0.60, x + w - 16, y + h * 0.66], fill=(120, 45, 40))
    # crowd
    for i in range(6):
        fx = x + 30 + i * 44
        d.ellipse([fx - 8, y + h * 0.84, fx + 8, y + h * 0.84 + 14], fill=(96, 66, 44))
        d.rectangle([fx - 9, y + h * 0.84 + 14, fx + 9, y + h], fill=(70, 70, 80))
    # Italian flags (green/white/red vertical)
    for fx in (x + w * 0.30, x + w * 0.55):
        d.rectangle([fx, y + h * 0.44, fx + 2, y + h * 0.66], fill=(80, 80, 80))
        d.rectangle([fx + 2, y + h * 0.44, fx + 14, y + h * 0.44 + 12], fill=(40, 140, 70))
        d.rectangle([fx + 14, y + h * 0.44, fx + 26, y + h * 0.44 + 12], fill=WHITE)
        d.rectangle([fx + 26, y + h * 0.44, fx + 38, y + h * 0.44 + 12], fill=(200, 50, 40))


def scene_zaporizhzhia(d, x, y, w, h):
    """Nuclear plant: cooling towers, reactor, pylons, workers, sun."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 225, 235))
    d.ellipse([x + w - 70, y + 10, x + w - 22, y + 58], fill=(250, 220, 130))
    # cooling towers
    for i, tx in enumerate([x + 20, x + 96]):
        d.polygon([(tx, y + h * 0.80), (tx + 12, y + h * 0.34),
                   (tx + 52, y + h * 0.34), (tx + 64, y + h * 0.80)], fill=(200, 200, 195))
        d.ellipse([tx + 8, y + h * 0.30, tx + 56, y + h * 0.40], fill=(225, 225, 220))
        d.ellipse([tx + 18, y + h * 0.16, tx + 46, y + h * 0.30], fill=(235, 235, 230))
    # reactor building
    d.rectangle([x + 176, y + h * 0.52, x + 262, y + h * 0.80], fill=(180, 180, 175))
    d.rectangle([x + 196, y + h * 0.44, x + 242, y + h * 0.52], fill=(180, 180, 175))
    # pylons
    for px in (x + w - 60, x + w - 100):
        d.line([(px, y + h * 0.80), (px, y + h * 0.40)], fill=(80, 80, 85), width=4)
        d.line([(px - 16, y + h * 0.46), (px + 16, y + h * 0.46)], fill=(80, 80, 85),
               width=4)
    d.line([(x + w - 100, y + h * 0.44), (x + w - 60, y + h * 0.44)], fill=(80, 80, 85),
           width=3)
    # workers in orange vests
    for i, fx in enumerate([x + 200, x + 236]):
        d.ellipse([fx - 7, y + h * 0.82, fx + 7, y + h * 0.82 + 12], fill=(96, 66, 44))
        d.rectangle([fx - 8, y + h * 0.82 + 12, fx + 8, y + h * 0.98], fill=(240, 120, 30))
    d.rectangle([x, y + h * 0.80, x + w, y + h], fill=(150, 155, 145))


def scene_chelsea(d, x, y, w, h):
    """Football pitch: striped grass, goal, ball, players, stands."""
    d.rectangle([x, y, x + w, y + h], fill=(60, 140, 70))
    for i in range(4):
        d.rectangle([x + i * (w // 4), y, x + (i + 1) * (w // 4), y + h],
                    fill=(60, 140, 70) if i % 2 == 0 else (50, 120, 60))
    # stands
    d.rectangle([x, y, x + w, y + h * 0.18], fill=(100, 100, 110))
    for i in range(12):
        d.ellipse([x + 12 + i * 26, y + h * 0.06, x + 22 + i * 26, y + h * 0.06 + 10],
                  fill=(220, 220, 220) if i % 3 else (240, 200, 60))
    # goal
    d.rectangle([x + w * 0.62, y + h * 0.34, x + w * 0.92, y + h * 0.62],
                outline=WHITE, width=4)
    for i in range(5):
        gx = x + w * 0.62 + i * (w * 0.30 / 5)
        d.line([(gx, y + h * 0.34), (gx, y + h * 0.62)], fill=WHITE, width=2)
    # ball
    d.ellipse([x + w * 0.44, y + h * 0.52, x + w * 0.44 + 22, y + h * 0.52 + 22],
              fill=WHITE, outline=(30, 30, 30), width=2)
    # players: blue scorer + red defender
    for (px, col) in [(x + w * 0.30, (40, 60, 160)), (x + w * 0.58, (180, 40, 40))]:
        d.ellipse([px - 8, y + h * 0.58, px + 8, y + h * 0.58 + 16], fill=(96, 66, 44))
        d.rectangle([px - 10, y + h * 0.58 + 16, px + 10, y + h * 0.86], fill=col)
        d.rectangle([px - 9, y + h * 0.86, px - 1, y + h], fill=(30, 30, 30))
        d.rectangle([px + 1, y + h * 0.86, px + 9, y + h], fill=(30, 30, 30))
    # touchline
    d.line([(x, y + h * 0.90), (x + w, y + h * 0.90)], fill=WHITE, width=3)


def scene_greece(d, x, y, w, h):
    """Cyber-attack: laptop with warning triangle, server racks, cable."""
    d.rectangle([x, y, x + w, y + h], fill=(220, 225, 230))
    # server racks
    for i in range(3):
        sx = x + 14 + i * 46
        d.rectangle([sx, y + h * 0.30, sx + 38, y + h * 0.82], fill=(90, 95, 105))
        for k in range(3):
            d.rectangle([sx + 6, y + h * 0.36 + k * 26, sx + 32, y + h * 0.36 + k * 26 + 10],
                        fill=(60, 200, 90) if k != 1 else (220, 60, 50))
    # laptop — scaled to fit the scene box (screen to ly+62, base to ly+70)
    lx, ly = x + w * 0.52, y + h * 0.30
    d.rectangle([lx, ly, lx + 130, ly + 62], fill=(40, 45, 60))
    d.rectangle([lx + 8, ly + 8, lx + 122, ly + 56], fill=(25, 30, 50))
    # warning triangle
    tx, ty = lx + 65, ly + 32
    d.polygon([(tx, ty - 22), (tx - 22, ty + 16), (tx + 22, ty + 16)], fill=(240, 200, 40))
    d.rectangle([tx - 2, ty - 10, tx + 2, ty + 4], fill=(30, 30, 30))
    d.ellipse([tx - 2, ty + 8, tx + 2, ty + 12], fill=(30, 30, 30))
    d.polygon([(lx - 14, ly + 62), (lx + 144, ly + 62), (lx + 154, ly + 70),
               (lx - 24, ly + 70)], fill=(70, 75, 85))
    # cable
    d.line([(x + 130, y + h * 0.82), (lx + 20, ly + 68)], fill=(60, 60, 65), width=4)


SCENES = {
    1: scene_ukraine, 2: scene_rekodiq, 3: scene_gambia, 4: scene_forthood,
    5: scene_riyadh, 6: scene_tankers, 7: scene_gaza, 8: scene_doha,
    9: scene_bitcoin, 10: scene_spicejet, 11: scene_machado, 12: scene_meloni,
    13: scene_zaporizhzhia, 14: scene_chelsea, 15: scene_greece,
}


# =====================================================================
# CONTENT — every number/claim/headline from research-20261205.md only.
# =====================================================================

NUMBERS = [  # (number, story_no, caption) — one line each
    ("12", 1, "killed in Russian attacks"),
    ("8", 2, "hostages executed at Reko Diq"),
    ("1.15M", 3, "Gambians registered to vote"),
    ("1961", 4, "last US military execution"),
    ("5", 6, "tankers Iran claims exploded"),
    ("$42K", 9, "Bitcoin's Saturday low"),
]

LEADS = [
    {"n": 1, "tag": "12 KILLED", "cat": "UKRAINE · WAR",
     "headline": "Russian attacks kill at least 12 across Ukraine",
     "deck": "123 drones and 25 cruise missiles overnight; ballistic missiles hit "
             "Kyiv and Kaniv. 4 killed in Zaporizhzhia, 2 in Balabyne, 1 in Rivne, "
             "1 in Izium.",
     "why": "WHY IT MATTERS: Strikes on the Kaniv dam mark escalation against "
            "vital civilian infrastructure in winter.",
     "src": "5 Dec · Reuters · Al Jazeera", "badge": ("CONFIRMED", GREEN), "scene": 1},
    {"n": 2, "tag": "8 KILLED", "cat": "PAKISTAN · ATTACK",
     "headline": "Mine siege ends: 8 hostages and 7 gunmen dead",
     "deck": "BLF gunmen stormed the Reko Diq copper-gold camp; troops cleared it "
             "and evacuated 1,251 people. 8 hostages executed; 1 soldier killed; "
             "14 wounded.",
     "why": "WHY IT MATTERS: An attack on Pakistan's biggest foreign mining "
            "project — a blow to Islamabad's investment drive.",
     "src": "5 Dec · AP · BBC", "badge": ("CONFIRMED", GREEN), "scene": 2},
    {"n": 3, "tag": "1.15M VOTERS", "cat": "THE GAMBIA · ELECTION",
     "headline": "Gambians vote by marble as Barrow seeks a third term",
     "deck": "1.15 million voters at 1,773 stations pick from 7 candidates; marbles "
             "drop into coloured drums. Polls 08:00-17:00 GMT; results Sunday.",
     "why": "WHY IT MATTERS: The second vote since Jammeh's 2017 fall — a test "
            "of term-limit norms in West Africa.",
     "src": "5 Dec · IEC · AP", "badge": ("OFFICIAL", BLUE), "scene": 3},
]

CARDS = [
    {"n": 4, "tag": "1ST SINCE 1961", "cat": "UNITED STATES · JUSTICE",
     "headline": "Fort Hood gunman executed",
     "deck": "Nidal Hasan, 56, died 13:17 CST — first US military execution "
             "since 1961.",
     "src": "5 Dec · US Army · AP", "badge": ("CONFIRMED", GREEN), "scene": 4},
    {"n": 5, "tag": "3RD NIGHT", "cat": "SAUDI ARABIA · WAR",
     "headline": "Houthi missile to Riyadh intercepted",
     "deck": "Coalition destroyed it early Saturday — the third night in a row "
             "Riyadh was targeted.",
     "src": "5 Dec · Reuters · SPA", "badge": ("CONFIRMED", GREEN), "scene": 5},
    {"n": 6, "tag": "5 TANKERS", "cat": "IRAN · WAR",
     "headline": "IRGC claims 5 tankers exploded",
     "deck": "IRGC Navy says ships caught fire in ship-to-ship transfers; AP "
             "could not verify.",
     "src": "5 Dec · IRGC Navy · AP", "badge": ("CLAIM", GREY), "scene": 6},
    {"n": 7, "tag": "12 CAMPS", "cat": "GAZA · HUMANITARIAN",
     "headline": "Storms flood 12 Gaza camps",
     "deck": "Rain swamped 12 camps, hitting 4,000+ people; WHO counts 570 "
             "meningitis cases.",
     "src": "5 Dec · Al Jazeera", "badge": ("REPORTED", ORANGE),
     "scene": 7},
    {"n": 8, "tag": "24TH FORUM", "cat": "QATAR · DIPLOMACY",
     "headline": "Doha Forum opens on 'Global Trust'",
     "deck": "24th forum opens: 6,750 people from 126 nations, 25+ ministers; "
             "Guterres attends.",
     "src": "5 Dec · QNA · Gulf Times", "badge": ("OFFICIAL", BLUE), "scene": 8},
    {"n": 9, "tag": "-29% WEEK", "cat": "MARKETS · CRYPTO",
     "headline": "Bitcoin crashes to $42K on Saturday",
     "deck": "-17% in 24 hours, -29% in a week — worst since June 2022. "
             "$3.79bn liquidated.",
     "src": "5 Dec · CoinGlass", "badge": ("CONFIRMED", GREEN), "scene": 9},
    {"n": 10, "tag": "6-DAY HALT", "cat": "INDIA · AVIATION",
     "headline": "SpiceJet halts flights for six days",
     "deck": "All scheduled flights stop 5-10 Dec; charters continue. Fuel "
             "costs doubled.",
     "src": "5 Dec · Reuters · PTI", "badge": ("OFFICIAL", BLUE), "scene": 10},
    {"n": 11, "tag": "CONVOY HIT", "cat": "VENEZUELA · POLITICS",
     "headline": "Stones thrown at Machado convoy",
     "deck": "Machado was heading to the Coromoto pilgrimage; no injuries; the "
             "convoy carried on.",
     "src": "5 Dec · Reuters · AFP", "badge": ("CONFIRMED", GREEN), "scene": 11},
    {"n": 12, "tag": "18:00 CET", "cat": "ITALY · POLITICS",
     "headline": "Meloni opens Atreju at 18:00 CET",
     "deck": "PM opens the Fratelli d'Italia festival at Circus Maximus; 119 "
             "events, 4-13 Dec.",
     "src": "5 Dec · ANSA · Guardian", "badge": ("OFFICIAL", BLUE), "scene": 12},
    {"n": 13, "tag": "28TH BLACKOUT", "cat": "UKRAINE · ENERGY",
     "headline": "IAEA truce to fix Zaporizhzhia line",
     "deck": "Ceasefire lets crews fix the 330 kV line — the plant's 28th "
             "blackout since Feb 2022.",
     "src": "5 Dec · IAEA", "badge": ("OFFICIAL", BLUE), "scene": 13},
    {"n": 14, "tag": "3-0", "cat": "ENGLAND · SPORT",
     "headline": "Chelsea beat 10-man Liverpool 3-0",
     "deck": "Caicedo 17', Emegha 82', Estevao 87'; Barcola sent off at 60'. "
             "Chelsea rise to 6th.",
     "src": "5 Dec · Liverpool FC", "badge": ("CONFIRMED", GREEN),
     "scene": 14},
    {"n": 15, "tag": "3 HOURS", "cat": "GREECE · CYBER",
     "headline": "Greek tax portal offline",
     "deck": "myAADE was down 12:45-15:30 after an attack; no data leak seen.",
     "src": "5 Dec · BBC", "badge": ("CONFIRMED", GREEN), "scene": 15},
]

BRIEFS = [  # (n, region, text, source) — one line each, doanhung style
    (16, "UKRAINE", "Rolling blackouts; 6 regions dark.", "UKRENERGO"),
    (17, "IRAN/US", "Iran claims US F-16 downed its own jet.", "CBS"),
    (18, "NAURU", "HIV tests ordered for travellers via Fiji.", "ABC"),
    (19, "UAE", "Hadjar takes first F1 pole at Abu Dhabi.", "F1"),
    (20, "S. AFRICA", "Storms batter KZN coast; lighthouse falls.", "SAWS"),
    (21, "AUSTRALIA", "BoM heatwave warning; Sydney fire bans.", "BOM"),
    (22, "BOLIVIA", "Transport strike, day six; 45+ detained.", "INFOBAE"),
    (23, "US", "Mangione asks judge for 25-year maximum.", "REUTERS"),
    (24, "LEBANON", "No forced Hezbollah disarmament: Mitri.", "AL JAZEERA"),
    (25, "INDIA", "Modi, Shah lead police chiefs' summit.", "PIB"),
    (26, "UAE", "Mitsotakis opens Gulf tour in Abu Dhabi.", "TO VIMA"),
    (27, "US", "SpaceX targets Falcon 9 NROL-132 launch.", "SPACEX"),
    (28, "EUROPE", "16 sides play WWC 2027 deciders.", "UEFA · FIFA"),
    (29, "US", "NBA Cup quarters: Grizzlies-Blazers.", "NBA"),
    (30, "US", "Title Saturday: Georgia-Texas; Indiana-UCLA.", "NCAA"),
    (31, "JAPAN", "Tokyo Grand Slam judo opens.", "IJF"),
]

TIMELINE = ("DAWN Riyadh missile downed • 03:00 UTC Bitcoin under $50K • "
            "08:00 UTC Gambia polls open • 17:00 UTC Gambia polls close • "
            "19:00 Fort Hood execution • TONIGHT IRGC tanker claim")

DATE_CHECK_LEFT = [  # 20 items, all dated 1-4 Dec — NOT 5 Dec
    "Fujian tunnel fire, 26 dead — 4 Dec",
    "Kim returns from China — 4 Dec",
    "RBI hikes repo to 6.00% — 4 Dec",
    "Papua toll 62 — 4 Dec",
    "Bolton jailed 6 months — 4 Dec",
    "Billie Holiday pardon — 4 Dec",
    "US payrolls -6,000 — 4 Dec",
    "F-16 down off Hormuz — 4 Dec",
    "Sarov blast, 5 dead — 3 Dec",
    "Mauritania boat, 100+ dead — 1 Dec",
    "Tunisia boat sinks, 23 dead — 4 Dec",
    "Sindarov-Gukesh Game 9 draw — 4 Dec",
    "UN Horn of Africa $2.8bn plea — 2 Dec",
    "King Charles AI principles — 4 Dec",
    "Nvidia 10-Q late — 4 Dec",
    "Putin-Modi summit, Delhi — 4 Dec",
    "EU pays Ukraine €1.79bn — 4 Dec",
    "Beirut grenade attack — 4 Dec",
    "Çorum quake M5.5 — 3 Dec",
    "Kyiv hit again Friday, 2 dead — 4 Dec",
]

NOT_YET = [
    "Gambia results — Sun 6 Dec",
    "Doha Forum day 2 — Sun 6 Dec",
    "Chess Game 10 — Sun 6 Dec",
    "Le Pen at Atreju — Sun 6 Dec",
    "Abascal at Atreju — Sat 12 Dec",
    "SpiceJet resumes — Fri 11 Dec",
    "Mangione verdict — 18 Dec",
    "Duterte trial vote — 17 Dec",
    "G20 Miami — 14-15 Dec",
]

# Map pins: (story_no, lon, lat)
PINS = [
    (1, 30.5, 50.4), (2, 62.0, 29.0), (3, -16.6, 13.4), (4, -97.8, 31.1),
    (5, 46.7, 24.7), (6, 56.5, 26.5), (7, 34.5, 31.5), (8, 51.5, 25.3),
    (9, -74.0, 40.7), (10, 77.2, 28.6), (11, -69.7, 9.0), (12, 12.5, 41.9),
    (13, 35.2, 47.8), (14, -0.1, 51.5), (15, 23.7, 38.0),
]

# Continents as (lon, lat) polygons — simplified flat shapes.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-80, 73), (-75, 72), (-65, 62), (-55, 52), (-60, 46), (-70, 42),
     (-75, 35), (-80, 32), (-81, 25), (-90, 21), (-95, 18), (-100, 16),
     (-105, 20), (-110, 23), (-115, 30), (-125, 40), (-125, 49), (-140, 60),
     (-155, 58), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 60), (-40, 65), (-30, 68), (-20, 70), (-25, 76),
     (-40, 80), (-58, 76)],
    # South America
    [(-80, 10), (-75, 12), (-70, 12), (-62, 10), (-52, 5), (-50, 0),
     (-44, -3), (-35, -8), (-40, -20), (-48, -28), (-55, -35), (-65, -41),
     (-70, -50), (-73, -53), (-75, -44), (-73, -37), (-80, -20), (-80, -5)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (25, 65),
     (20, 70), (15, 70), (10, 68), (5, 60), (-5, 58), (-10, 54), (-10, 43)],
    # UK
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53)],
    # Africa
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 2), (40, -10), (35, -18), (30, -26), (20, -35),
     (15, -30), (12, -18), (9, -1), (9, 4), (-8, 4), (-13, 8)],
    # Asia
    [(30, 36), (36, 36), (40, 42), (48, 42), (52, 38), (55, 28), (58, 25),
     (62, 25), (66, 25), (70, 20), (75, 15), (80, 10), (85, 20), (90, 22),
     (95, 16), (100, 10), (105, 2), (103, 8), (100, 14), (108, 18), (110, 20),
     (115, 23), (120, 28), (122, 32), (127, 35), (130, 38), (135, 43),
     (140, 45), (142, 50), (140, 55), (135, 60), (130, 65), (125, 70),
     (120, 73), (110, 74), (100, 76), (90, 75), (80, 73), (70, 72), (60, 70),
     (50, 68), (45, 66), (40, 64), (35, 62), (32, 55), (30, 45), (28, 42)],
    # Japan
    [(130, 31), (133, 34), (136, 35), (139, 37), (141, 40), (142, 44),
     (140, 42), (137, 38), (134, 34), (131, 32)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -11), (137, -12), (135, -15), (132, -12),
     (130, -13), (126, -14), (122, -17), (118, -20)],
    # New Zealand
    [(167, -45), (170, -42), (174, -39), (177, -38), (175, -41), (172, -43),
     (168, -46)],
]


# =====================================================================
# LAYOUT — fixed heights; each section returns its end y.
# =====================================================================

def top_bar(d, y):
    d.rectangle([0, y, W, y + 32], fill=NAVY)
    f1 = F(20, bold=True)
    d.text((MX, y + 16), "THE WORLD IN ONE DAY", font=f1, fill=GOLD, anchor="lm")
    f2 = F(19, bold=True)
    txt = "31 DATED STORIES · 9 REGIONS · 17 FIELDS · 15 DRAWN SCENES · EVERY ITEM SOURCED"
    d.text((W - MX, y + 16), txt, font=f2, fill=(240, 235, 220), anchor="rm")
    return y + 32


def masthead(d, y):
    f = F(82, serif=True, bold=True)
    d.text((MX, y + 54), "Saturday 5 December 2026", font=f, fill=NAVY, anchor="lm")
    # red date box, right
    bx0, bx1 = W - MX - 560, W - MX
    by0, by1 = y + 12, y + 96
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=8, outline=RED, width=4)
    f2 = F(24, bold=True)
    d.text((bx0 + 18, by0 + 26), "Every story on this page happened", font=f2,
           fill=RED, anchor="lm")
    d.text((bx0 + 18, by0 + 58), "or was first reported on Sat 5 Dec 2026", font=f2,
           fill=RED, anchor="lm")
    return y + 108


def subline(d, y):
    f = F(26, serif=True)
    txt = ("Russian attacks kill 12 in Ukraine · Reko Diq siege ends · Fort Hood "
           "executed · Gambia votes by marble · Bitcoin crashes to $42K")
    d.text((MX, y + 13), txt, font=f, fill=NAVY, anchor="lm")
    return y + 26


def numbers_strip(d, y):
    h = 84
    rule(d, MX, W - MX, y, color=NAVY, width=3)
    rule(d, MX, W - MX, y + h, color=NAVY, width=3)
    # label cell
    f_lab = F(20, bold=True)
    d.text((MX, y + 26), "SATURDAY", font=f_lab, fill=RED, anchor="lm")
    d.text((MX, y + 50), "IN NUMBERS", font=f_lab, fill=RED, anchor="lm")
    f_cap = F(14)
    d.text((MX, y + 72), "story no. in red", font=f_cap, fill=MUTED, anchor="lm")
    lx = MX + 200
    cell_w = (W - MX - lx) // 6
    f_num = F(50, serif=True, bold=True)
    f_sup = F(20, bold=True)
    f_txt = F(17)
    for i, (num, sno, cap) in enumerate(NUMBERS):
        cx = lx + i * cell_w
        if i:
            d.line([(cx, y + 10), (cx, y + h - 10)], fill=LINE, width=2)
        nx = cx + 14
        d.text((nx, y + 40), num, font=f_num, fill=NAVY, anchor="lm")
        nw = d.textlength(num, font=f_num)
        d.text((nx + nw + 2, y + 24), str(sno), font=f_sup, fill=RED, anchor="lm")
        lines = wrap(d, cap, f_txt, cell_w - 28)
        if len(lines) > 1:
            print("WARN numbers caption wraps:", cap)
        draw_lines(d, nx, y + 62, lines[:1], f_txt, MUTED, 20)
    return y + h


def draw_lead(d, x, y, w, item):
    """Lead: scene 390 + text 291 + 6 breathing = 687 total."""
    scene_h = 390
    SCENES[item["scene"]](d, x, y, w, scene_h)
    num_circle(d, x + 34, y + 34, item["n"], diam=56, fsize=26)
    tag(d, x + w - 8, y + 10, item["tag"], h=36, fsize=20)
    ty = y + scene_h + 6
    f_cat = F(21, bold=True)
    d.text((x, ty), item["cat"], font=f_cat, fill=RED, anchor="la")
    ty += 24 + 4
    f_hl = F(38, serif=True, bold=True)
    lines = wrap(d, item["headline"], f_hl, w)
    if len(lines) > 2:
        print("WARN lead", item["n"], "headline wraps to", len(lines), "lines")
    draw_lines(d, x, ty, lines[:2], f_hl, NAVY, 44)
    ty += 2 * 44 + 4
    f_deck = F(23)
    lines = wrap(d, item["deck"], f_deck, w)
    if len(lines) > 3:
        print("WARN lead", item["n"], "deck wraps to", len(lines), "lines")
    draw_lines(d, x, ty, lines[:3], f_deck, INK, 27)
    ty += 3 * 27 + 4
    # WHY IT MATTERS — red bold prefix, ink rest
    f_why = F(21)
    f_why_b = F(21, bold=True)
    lines = wrap(d, item["why"], f_why, w)
    if len(lines) > 2:
        print("WARN lead", item["n"], "why wraps to", len(lines), "lines")
    prefix = "WHY IT MATTERS: "
    first = lines[0][len(prefix):] if lines and lines[0].startswith(prefix) else ""
    d.text((x, ty), prefix, font=f_why_b, fill=RED, anchor="la")
    pw = d.textlength(prefix, font=f_why_b)
    if first:
        d.text((x + pw, ty), first, font=f_why, fill=INK, anchor="la")
    ty += 25
    if len(lines) > 1:
        d.text((x, ty), lines[1], font=f_why, fill=INK, anchor="la")
        ty += 25
    ty += 4
    f_src = F(19)
    d.text((x, ty), item["src"], font=f_src, fill=MUTED, anchor="la")
    badge(d, x + w, ty - 4, item["badge"][0], item["badge"][1], h=30, fsize=21)
    return y + 687


def leads(d, y):
    lw = (CW - 2 * 16) // 3
    for i, item in enumerate(LEADS):
        draw_lead(d, MX + i * (lw + 16), y, lw, item)
    return y + 687


def timeline(d, y):
    d.rectangle([MX, y, W - MX, y + 28], fill=GOLD_BG)
    f = F(18, bold=True)
    tw = d.textlength(TIMELINE, font=f)
    if tw > CW - 20:
        print("WARN timeline too wide:", tw)
    d.text((MX + CW // 2, y + 14), TIMELINE, font=f, fill=NAVY, anchor="mm")
    return y + 28


def draw_card(d, x, y, w, item):
    """Card: scene 100 + text 201 + 6 breathing = 307 total."""
    scene_h = 100
    SCENES[item["scene"]](d, x, y, w, scene_h)
    num_circle(d, x + 26, y + 26, item["n"], diam=44, fsize=22)
    tag(d, x + w - 6, y + 8, item["tag"], h=30, fsize=18)
    ty = y + scene_h + 6
    f_cat = F(19, bold=True)
    d.text((x, ty), item["cat"], font=f_cat, fill=RED, anchor="la")
    ty += 24 + 4
    f_hl = F(27, serif=True, bold=True)
    lines = wrap(d, item["headline"], f_hl, w)
    if len(lines) > 2:
        print("WARN card", item["n"], "headline wraps to", len(lines), "lines:",
              item["headline"])
    draw_lines(d, x, ty, lines[:2], f_hl, NAVY, 33)
    ty += 2 * 33 + 4
    f_deck = F(20)
    lines = wrap(d, item["deck"], f_deck, w)
    if len(lines) > 3:
        print("WARN card", item["n"], "deck wraps to", len(lines), "lines")
    draw_lines(d, x, ty, lines[:3], f_deck, INK, 23)
    ty += 3 * 23 + 4
    f_src = F(16)
    d.text((x, ty), item["src"], font=f_src, fill=MUTED, anchor="la")
    badge(d, x + w, ty - 4, item["badge"][0], item["badge"][1], h=28, fsize=18)
    # guard: source text must not run under the badge
    sw = d.textlength(item["src"], font=f_src)
    bw = d.textlength(item["badge"][0], font=F(18, bold=True)) + 22
    if sw > w - bw - 4:
        print("WARN card", item["n"], "source overlaps badge")
    return y + 307


def cards(d, y):
    cw = (CW - 5 * 14) // 6
    for row in range(2):
        for col in range(6):
            item = CARDS[row * 6 + col]
            draw_card(d, MX + col * (cw + 14), y + row * 307, cw, item)
    return y + 614


def draw_map(d, mx, my, mw, mh):
    """Dark navy map, sage continents, red pins with deterministic repulsion."""
    d.rectangle([mx, my, mx + mw, my + mh], fill=NAVY3)
    def proj(lon, lat):
        return (mx + (lon + 170) / 360.0 * mw,
                my + (75 - lat) / 120.0 * mh)
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=SAGE, outline=SAGE_DK)
    # pins with repulsion (min 26px), deterministic order
    pts = [(n, proj(lon, lat)) for n, lon, lat in PINS]
    pos = {n: [px, py] for n, (px, py) in pts}
    for _ in range(8):
        for i, (n1, lon1, lat1) in enumerate(PINS):
            for n2, lon2, lat2 in PINS[i + 1:]:
                x1, y1 = pos[n1]
                x2, y2 = pos[n2]
                dx, dy = x2 - x1, y2 - y1
                dist = (dx * dx + dy * dy) ** 0.5
                if dist < 26 and dist > 0.01:
                    push = (26 - dist) / 2
                    ux, uy = dx / dist, dy / dist
                    pos[n1][0] -= ux * push
                    pos[n1][1] -= uy * push
                    pos[n2][0] += ux * push
                    pos[n2][1] += uy * push
    for n, (px, py) in pos.items():
        px = min(max(px, mx + 14), mx + mw - 14)
        py = min(max(py, my + 14), my + mh - 14)
        d.ellipse([px - 13, py - 13, px + 13, py + 13], fill=RED,
                  outline=WHITE, width=2)
        f = F(16, bold=True)
        d.text((px, py), str(n), font=f, fill=WHITE, anchor="mm")


def bottom_row(d, y):
    h = 204
    f_h = F(22, bold=True)
    d.text((MX, y + 12), "THE DAY ON THE MAP", font=f_h, fill=RED, anchor="lm")
    f_p = F(16)
    d.text((MX + 560, y + 12), "PINS 1-15", font=f_p, fill=MUTED, anchor="rm")
    bx = MX + 560 + 24
    bw = W - MX - bx
    d.text((bx, y + 12), "ALSO ON SATURDAY 5 DECEMBER", font=f_h, fill=NAVY,
           anchor="lm")
    d.text((W - MX, y + 12), "16 MORE · ALL SOURCED", font=f_p, fill=MUTED,
           anchor="rm")
    my = y + 24
    draw_map(d, MX, my, 560, 158)
    d.text((MX, my + 158 + 6), "Pins match stories 1-15 · 6 continents",
           font=F(15), fill=MUTED, anchor="la")
    # briefs: 2 columns x 8 rows, one line each
    col_w = (bw - 20) // 2
    f_num = F(18, bold=True)
    f_reg = F(18, bold=True)
    f_txt = F(18)
    f_src = F(16)
    for i, (n, region, text, src) in enumerate(BRIEFS):
        col = i // 8
        row = i % 8
        bx0 = bx + col * (col_w + 20)
        by = my + row * 20
        d.text((bx0, by), str(n), font=f_num, fill=RED, anchor="la")
        nw = d.textlength(str(n), font=f_num)
        rx = bx0 + nw + 8
        d.text((rx, by), region, font=f_reg, fill=RED, anchor="la")
        rw = d.textlength(region, font=f_reg)
        tx = rx + rw + 8
        d.text((tx, by), text, font=f_txt, fill=INK, anchor="la")
        sw = d.textlength(src, font=f_src)
        d.text((bx0 + col_w, by), src, font=f_src, fill=MUTED, anchor="ra")
    return y + h


def date_check(d, y):
    x0, x1 = MX, W - MX
    f_h = F(20, bold=True)
    d.rectangle([x0, y, x1, y + 28], fill=RED)
    d.text((x0 + 14, y + 14), "DATE CHECK — NOT 5 DECEMBER · LEFT OUT ON PURPOSE",
           font=f_h, fill=WHITE, anchor="lm")
    yy = y + 28 + 6
    f_item = F(16)
    col_w = (CW - 3 * 16) // 4
    for i, item in enumerate(DATE_CHECK_LEFT):
        col = i // 5
        row = i % 5
        ix = x0 + col * (col_w + 16)
        iy = yy + row * 19
        d.text((ix, iy), "×", font=F(16, bold=True), fill=RED, anchor="la")
        d.text((ix + 18, iy), item, font=f_item, fill=INK, anchor="la")
    yy += 5 * 19 + 6
    rule(d, x0 + 14, x1 - 14, yy, color=LINE, width=2)
    yy += 8
    d.text((x0 + 14, yy), "NOT YET —", font=F(18, bold=True), fill=RED, anchor="la")
    yy += 19
    col_w3 = (CW - 2 * 16) // 3
    for i, item in enumerate(NOT_YET):
        col = i // 3
        row = i % 3
        ix = x0 + col * (col_w3 + 16)
        iy = yy + row * 19
        d.text((ix, iy), "•", font=f_item, fill=RED, anchor="la")
        d.text((ix + 16, iy), item, font=f_item, fill=INK, anchor="la")
    yy += 3 * 19 + 8
    return yy


def footer(d, y):
    f = F(17)
    d.text((MX, y + 10), "All 31 stories occurred or broke on Saturday 5 December "
                         "2026 (any time zone).", font=f, fill=MUTED, anchor="lm")
    f2 = F(15)
    d.text((W - MX, y + 10), "CONFIRMED 2+ outlets · OFFICIAL agency/data · "
                             "REPORTED one outlet · CLAIM unverified",
           font=f2, fill=MUTED, anchor="rm")
    return y + 20


def main():
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    y = 0
    y = top_bar(d, y)
    y = masthead(d, y)
    y = subline(d, y)
    y = numbers_strip(d, y)
    y = leads(d, y)
    y = timeline(d, y)
    y = cards(d, y)
    y = bottom_row(d, y)
    y = date_check(d, y)
    y = footer(d, y)
    print("FINAL Y:", y, "of", H, "spare:", H - y)
    assert y <= H, f"OVERFLOW by {y - H}px"
    d.rectangle([2, 2, W - 3, H - 3], outline=NAVY, width=4)
    im.save(os.path.join(HERE, "entry.png"))
    im.save(os.path.join(HERE, "entry-2048.png"))
    small = im.resize((1024, 1024), Image.LANCZOS)
    small.save(os.path.join(HERE, "entry.png"))
    print("entry.png:", os.path.getsize(os.path.join(HERE, "entry.png")),
          "bytes, 1024x1024")
    print("entry-2048.png:", os.path.getsize(os.path.join(HERE, "entry-2048.png")),
          "bytes, 2048x2048")


if __name__ == "__main__":
    main()

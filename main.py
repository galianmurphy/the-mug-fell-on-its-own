# Entry for make.fun "The Cat Clearly Did Not Knock Over That Mug".
# One square picture, standard library only: a ginger cat sitting
# very calmly beside a toppled blue mug, coffee everywhere, paw
# prints leading away, wearing its most innocent face.
# Writes /output/entry.png. Locally: MAKEFUN_OUTPUT_DIR=out python3 main.py
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def span(y, x0, x1, c):
    x0 = max(0, int(x0)); x1 = min(W - 1, int(x1))
    if x1 < x0 or not (0 <= y < H):
        return
    i = (y * W + x0) * 3
    px[i:i + (x1 - x0 + 1) * 3] = bytes(c) * (x1 - x0 + 1)


def ellipse(cx, cy, rx, ry, c):
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        if abs(t) <= 1:
            dx = rx * math.sqrt(1 - t * t)
            span(y, cx - dx, cx + dx, c)


def rect(x0, y0, x1, y1, c):
    for y in range(int(y0), int(y1) + 1):
        span(y, x0, x1, c)


def tri(ax, ay, bx, by, cx, cy, c):
    lo = int(min(ay, by, cy)); hi = int(max(ay, by, cy))
    for y in range(lo, hi + 1):
        xs = []
        for (x1, y1, x2, y2) in ((ax, ay, bx, by), (bx, by, cx, cy), (cx, cy, ax, ay)):
            if y1 == y2:
                continue
            if min(y1, y2) <= y <= max(y1, y2):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        if len(xs) >= 2:
            span(y, min(xs), max(xs), c)


def line(x0, y0, x1, y1, w, c):
    steps = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
    for i in range(steps + 1):
        t = i / steps
        ellipse(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, w, w, c)


def ring(cx, cy, r, w, c):
    for a in range(0, 360, 2):
        t = math.radians(a)
        ellipse(cx + r * math.cos(t), cy + r * math.sin(t), w, w, c)


# room: teal wall, warm floor, skirting
rect(0, 0, W, 700, (64, 122, 128))
rect(0, 700, W, H, (146, 96, 58))
for x in range(0, W, 128):
    rect(x, 700, x + 4, H, (120, 76, 44))
rect(0, 684, W, 706, (240, 232, 210))
# window with daylight, left
rect(70, 80, 330, 420, (246, 240, 218))
rect(88, 98, 312, 402, (176, 216, 228))
ellipse(250, 160, 42, 42, (250, 214, 110))
ellipse(150, 300, 90, 34, (238, 246, 248))
ellipse(240, 330, 80, 28, (238, 246, 248))
rect(192, 98, 208, 402, (246, 240, 218))
rect(88, 240, 312, 256, (246, 240, 218))
# picture frame, right: a fish, obviously framed evidence
rect(700, 90, 940, 320, (90, 58, 34))
rect(718, 108, 922, 302, (244, 236, 214))
ellipse(810, 205, 70, 34, (232, 140, 70))
tri(868, 205, 910, 168, 910, 242, (232, 140, 70))
ellipse(772, 196, 7, 7, (40, 34, 30))
# rug
ellipse(512, 880, 430, 120, (172, 64, 64))
ellipse(512, 880, 380, 96, (196, 92, 80))
ellipse(512, 880, 300, 68, (172, 64, 64))

GINGER = (232, 146, 64)
DARK = (196, 108, 40)
CREAM = (252, 238, 216)
# tail curling around, tip twitching
for i in range(26):
    t = i / 25
    x = 250 + 260 * t
    y = 900 - 46 * math.sin(t * math.pi)
    ellipse(x, y, 30, 24, GINGER)
ellipse(516, 896, 30, 24, DARK)
# body, sitting upright and composed
ellipse(400, 730, 168, 196, GINGER)
ellipse(400, 790, 104, 132, CREAM)
for sx in (300, 340, 460, 500):
    line(sx, 620, sx - 14, 700, 9, DARK)
# front legs, paws placed neatly together (suspiciously clean)
rect(338, 800, 388, 934, GINGER)
rect(414, 800, 464, 934, GINGER)
ellipse(362, 940, 38, 20, CREAM)
ellipse(440, 940, 38, 20, CREAM)
# head
tri(292, 470, 322, 330, 396, 428, GINGER)
tri(508, 470, 478, 330, 404, 428, GINGER)
tri(312, 448, 330, 368, 376, 428, (244, 176, 168))
tri(488, 448, 470, 368, 424, 428, (244, 176, 168))
ellipse(400, 520, 158, 138, GINGER)
ellipse(400, 576, 96, 74, CREAM)
for sx in (352, 400, 448):
    line(sx, 396, sx, 446, 8, DARK)
# innocent eyes, looking firmly away from the mug
ellipse(338, 512, 34, 40, (255, 255, 255))
ellipse(462, 512, 34, 40, (255, 255, 255))
ellipse(322, 504, 15, 20, (52, 120, 84))
ellipse(446, 504, 15, 20, (52, 120, 84))
ellipse(322, 504, 7, 12, (30, 26, 24))
ellipse(446, 504, 7, 12, (30, 26, 24))
ellipse(316, 494, 5, 5, (255, 255, 255))
ellipse(440, 494, 5, 5, (255, 255, 255))
# raised brows, tiny mouth: butter would not melt
line(306, 456, 366, 444, 6, DARK)
line(494, 456, 434, 444, 6, DARK)
tri(386, 560, 414, 560, 400, 576, (216, 110, 110))
line(400, 576, 400, 590, 4, (150, 90, 70))
line(400, 590, 378, 600, 4, (150, 90, 70))
line(400, 590, 422, 600, 4, (150, 90, 70))
for s in (-1, 1):
    for dy in (-16, 0, 16):
        line(400 + s * 92, 566 + dy, 400 + s * 196, 552 + dy * 2, 3, (250, 246, 236))
# halo of innocence (a ring of light, purely decorative)
ring(400, 326, 96, 8, (252, 230, 140))

# toppled blue mug on its side, handle up
BLUE = (52, 96, 168)
ellipse(742, 884, 150, 44, (84, 48, 28))          # coffee pool
ellipse(690, 866, 96, 30, (104, 62, 34))
ellipse(820, 906, 70, 22, (84, 48, 28))
rect(648, 796, 806, 892, BLUE)
ellipse(648, 844, 26, 48, (38, 72, 132))
ellipse(648, 844, 16, 36, (84, 48, 28))
ellipse(806, 844, 22, 48, (76, 126, 196))
ring(742, 764, 40, 11, BLUE)
ellipse(742, 844, 34, 30, (250, 246, 236))        # white paw emblem
for dx, dy in ((-30, -26), (-10, -34), (12, -34), (30, -24)):
    ellipse(742 + dx, 844 + dy, 9, 12, (250, 246, 236))
# coffee paw-print trail from mug toward the cat, then stopping
for (x, y, s) in ((612, 916, 1.0), (566, 884, 0.9), (528, 922, 0.8)):
    ellipse(x, y, 16 * s, 12 * s, (104, 62, 34))
    for dx in (-18, -6, 7, 18):
        ellipse(x + dx * s, y - 18 * s, 6 * s, 8 * s, (104, 62, 34))
# one drip still falling
ellipse(636, 830, 7, 12, (104, 62, 34))

out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out, exist_ok=True)
raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))


def chunk(tag, data):
    return (struct.pack('>I', len(data)) + tag + data
            + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff))


png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 9))
       + chunk(b'IEND', b''))
with open(os.path.join(out, 'entry.png'), 'wb') as f:
    f.write(png)
print(f'wrote entry.png {len(png)} bytes')

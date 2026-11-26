"""Draws the Focus Timer app icons as PNG files, using only Python's standard library.

The icon is a white stopwatch ring with a hand on a black rounded background,
matching the app's default black-and-white look.

Run from the project folder:   python tools/make_icons.py
Writes icons/icon-192.png, icons/icon-512.png, icons/maskable-512.png and
icons/apple-touch-icon.png (180 px, used by iPhone/iPad home screens).
"""
import math
import struct
import zlib
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "icons"


def write_png(path, size, pixels):
    """pixels: function (x, y) -> (r, g, b, a). Writes an RGBA PNG."""
    rows = bytearray()
    for y in range(size):
        rows.append(0)  # filter type 0 (none) for each row
        for x in range(size):
            rows.extend(pixels(x, y))

    def chunk(kind, data):
        c = kind + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))  # 8-bit RGBA
    png += chunk(b"IDAT", zlib.compress(bytes(rows), 9))
    png += chunk(b"IEND", b"")
    path.write_bytes(png)


def coverage(d, edge):
    """Soft edge (anti-aliasing): 1 inside, 0 outside, smooth across ~1 px."""
    return max(0.0, min(1.0, 0.5 - d / edge))


def icon(size, safe_zone=1.0, rounded=True):
    """safe_zone < 1 shrinks the drawing so Android's mask (circle/squircle) never cuts it."""
    c = size / 2
    s = size * safe_zone          # size of the drawing area
    ring_r = s * 0.30             # stopwatch ring radius
    ring_w = s * 0.045            # ring thickness
    hand_w = s * 0.04
    cy = c + s * 0.03             # ring sits a little low to leave room for the top button
    corner = size * 0.22 if rounded else 0
    aa = size / 512 * 1.2         # anti-alias width in pixels

    def seg_dist(px, py, ax, ay, bx, by):
        # distance from point to line segment a-b
        vx, vy = bx - ax, by - ay
        t = max(0.0, min(1.0, ((px - ax) * vx + (py - ay) * vy) / (vx * vx + vy * vy)))
        return math.hypot(px - (ax + t * vx), py - (ay + t * vy))

    hand_end = (c + ring_r * 0.62 * math.sin(math.radians(40)), cy - ring_r * 0.62 * math.cos(math.radians(40)))
    stem_top, stem_bot = cy - ring_r - s * 0.085, cy - ring_r

    def px(x, y):
        X, Y = x + 0.5, y + 0.5
        # background: black square with rounded corners (fully square for maskable icons)
        if corner:
            dx = max(abs(X - c) - (c - corner), 0)
            dy = max(abs(Y - c) - (c - corner), 0)
            bg = coverage(math.hypot(dx, dy) - corner, aa)
        else:
            bg = 1.0
        # white parts: ring, hand, centre dot, top button + stem
        d_ring = abs(math.hypot(X - c, Y - cy) - ring_r) - ring_w / 2
        d_hand = seg_dist(X, Y, c, cy, *hand_end) - hand_w / 2
        d_dot = math.hypot(X - c, Y - cy) - s * 0.035
        d_stem = seg_dist(X, Y, c, stem_top, c, stem_bot) - hand_w / 2
        d_btn = seg_dist(X, Y, c - s * 0.06, stem_top, c + s * 0.06, stem_top) - hand_w / 2
        white = coverage(min(d_ring, d_hand, d_dot, d_stem, d_btn), aa)
        v = int(round(255 * white))
        return (v, v, v, int(round(255 * bg)))

    return px


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    write_png(OUT / "icon-192.png", 192, icon(192))
    write_png(OUT / "icon-512.png", 512, icon(512))
    write_png(OUT / "maskable-512.png", 512, icon(512, safe_zone=0.78, rounded=False))
    write_png(OUT / "apple-touch-icon.png", 180, icon(180, rounded=False))
    print("Icons written to", OUT)

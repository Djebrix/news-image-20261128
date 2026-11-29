#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - 28 November 2026.

Draws a 1024x1024 newspaper front page summing up Saturday 28 November
2026, using only the Python standard library. Deterministic: no network,
no clock, no randomness. Writes entry.png to $MAKEFUN_OUTPUT_DIR.
"""

import os
import struct
import zlib

W, H = 1024, 1024

# ---- palette ---------------------------------------------------------------
CREAM = (246, 241, 230)
PAPER = (255, 253, 247)
INK = (26, 26, 26)
NAVY = (16, 35, 61)
NAVY2 = (24, 52, 88)
RED = (179, 35, 27)
GOLD = (201, 162, 39)
GREY = (110, 104, 90)
BORDER = (216, 208, 189)
TEAL = (18, 110, 105)
MAROON = (122, 28, 44)

# ---- 5x7 bitmap font -------------------------------------------------------
# Each glyph is 7 rows of 5 bits, written as strings of 0/1.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "*": ("00000", "10101", "01110", "11111", "01110", "10101", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
}

CHAR_W = 6  # advance per glyph, in font units (5 px + 1 px gap)


def text_width(text, scale):
    return len(text) * CHAR_W * scale - scale


def wrap_text(text, scale, max_w):
    """Greedy word wrap; returns list of lines that fit max_w pixels."""
    words = text.split(" ")
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_width(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


class Canvas:
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(w * h * 3)
        self.fill(0, 0, w, h, bg)

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def fill(self, x, y, w, h, c):
        x0, y0 = max(x, 0), max(y, 0)
        x1, y1 = min(x + w, self.w), min(y + h, self.h)
        for yy in range(y0, y1):
            base = (yy * self.w + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i], self.px[i + 1], self.px[i + 2] = c

    def hline(self, x, y, w, c, t=1):
        self.fill(x, y, w, t, c)

    def vline(self, x, y, h, c, t=1):
        self.fill(x, y, t, h, c)

    def rect(self, x, y, w, h, c, t=1):
        self.hline(x, y, w, c, t)
        self.hline(x, y + h - t, w, c, t)
        self.vline(x, y, h, c, t)
        self.vline(x + w - t, y, h, c, t)

    def line(self, x0, y0, x1, y1, c):
        # Bresenham
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy
        x, y = x0, y0
        while True:
            self.set(x, y, c)
            if x == x1 and y == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy

    def circle(self, cx, cy, r, c, filled=True):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d2 = (xx - cx) ** 2 + (yy - cy) ** 2
                if filled:
                    if d2 <= r * r:
                        self.set(xx, yy, c)
                else:
                    if abs(d2 - r * r) <= r:
                        self.set(xx, yy, c)

    def star(self, cx, cy, r, c):
        # 4-point star (compass rose) for the epicentre marker
        for k in range(-r, r + 1):
            self.set(cx + k, cy, c)
            self.set(cx, cy + k, c)
        for k in range(-r // 2, r // 2 + 1):
            self.set(cx + k, cy + k, c)
            self.set(cx + k, cy - k, c)

    def draw_text(self, x, y, text, scale, color):
        cx = x
        for ch in text:
            glyph = FONT.get(ch.upper(), FONT[" "])
            for row in range(7):
                bits = glyph[row]
                for col in range(5):
                    if bits[col] == "1":
                        self.fill(cx + col * scale, y + row * scale,
                                  scale, scale, color)
            cx += CHAR_W * scale
        return cx

    def draw_text_centered(self, cx, y, text, scale, color):
        self.draw_text(cx - text_width(text, scale) // 2, y, text, scale, color)

    def draw_para(self, x, y, text, scale, color, max_w, leading=None):
        if leading is None:
            leading = 9 * scale
        for line in wrap_text(text, scale, max_w):
            self.draw_text(x, y, line, scale, color)
            y += leading
        return y


def write_png(path, canvas):
    def chunk(kind, data):
        out = struct.pack(">I", len(data)) + kind + data
        out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
        return out

    ihdr = struct.pack(">IIBBBBB", canvas.w, canvas.h, 8, 2, 0, 0, 0)
    raw = bytearray()
    for y in range(canvas.h):
        raw.append(0)  # filter: none
        raw += canvas.px[y * canvas.w * 3:(y + 1) * canvas.w * 3]
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", ihdr)
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


# ---- the day's stories -----------------------------------------------------
# All eight happened or were first reported on Saturday 28 November 2026.
LEAD = {
    "kicker": "LEAD STORY  -  UNITED STATES",
    "head1": "LOS ANGELES SHAKEN",
    "head2": "BY MAGNITUDE 5.0 QUAKE",
    "body": ("A 5.0 earthquake struck off Manhattan Beach at 9:30 a.m., the "
             "strongest to hit the Los Angeles area in 12 years. Glass "
             "shattered at LAX and a Delta jet aborted its landing as dozens "
             "of aftershocks followed. No major damage or injuries reported."),
}

STORIES = [
    ("MIDDLE EAST", RED,
     "TANKER HITS MINE IN HORMUZ STRAIT",
     "Iran's navy says a tanker struck a mine in the strait."),
    ("UKRAINE", NAVY2,
     "162 DRONES HIT UKRAINE OVERNIGHT",
     "Strikes hit Dnipro and Kremenchuk; seven dead in Nizhyn."),
    ("GAZA", MAROON,
     "EIGHT KILLED IN GAZA OVERNIGHT",
     "Two guards at a Doctors Without Borders clinic were among the dead."),
    ("TAIWAN", TEAL,
     "KMT KEEPS TAIPEI IN LOCAL VOTE",
     "Chiang Wan-an wins a second term with about 54% of the vote."),
    ("BRITAIN", NAVY2,
     "CYBERATTACK HITS UK WELFARE",
     "Benefit and pension services go offline after the cyber incident."),
    ("MYANMAR", MAROON,
     "AIRSTRIKES KILL DOZENS IN MYANMAR",
     "A wedding venue and a market were hit in the five-year civil war."),
    ("NEW YORK", RED,
     "100TH MACY'S PARADE, TWO DAYS LATE",
     "Storm-delayed for the first time ever, the parade marches at last."),
]


def draw_seismograph(cv, x, y, w, h):
    """A jagged seismograph trace with one big spike, drawn deterministically."""
    mid = y + h // 2
    cv.hline(x, mid, w, BORDER, 2)
    pts = []
    n = 90
    for i in range(n + 1):
        px = x + i * w // n
        if i < 18:
            amp = 2 + (i % 3)
        elif i < 24:
            amp = 6 + (i - 18) * 3
        elif i == 24:
            amp = h // 2 - 4
        elif i < 30:
            amp = h // 2 - 6 - (i - 24) * 4
        elif i < 60:
            amp = 10 - (i - 30) // 4 + (i % 2) * 3
        else:
            amp = 3 + (i % 3)
        sign = 1 if i % 2 == 0 else -1
        pts.append((px, mid + sign * amp))
    for a, b in zip(pts, pts[1:]):
        cv.line(a[0], a[1], b[0], b[1], RED)
    # epicentre star at the spike
    cv.star(x + 24 * w // n, mid, 12, RED)


def main():
    cv = Canvas(W, H, CREAM)
    mx = 28  # margin

    # ---- masthead ----------------------------------------------------------
    cv.fill(0, 0, W, 118, NAVY)
    cv.fill(0, 118, W, 4, GOLD)
    cv.draw_text_centered(W // 2, 18, "THE WORLD IN ONE DAY", 7, (255, 255, 255))
    cv.draw_text_centered(W // 2, 82, "SATURDAY  -  28 NOVEMBER 2026", 3, GOLD)

    # ---- lead story --------------------------------------------------------
    ly, lh = 132, 288
    cv.fill(mx, ly, W - 2 * mx, lh, PAPER)
    cv.rect(mx, ly, W - 2 * mx, lh, BORDER, 2)
    cv.fill(mx, ly, 10, lh, RED)
    tx = mx + 30
    cv.draw_text(tx, ly + 16, LEAD["kicker"], 2, RED)
    cv.draw_text(tx, ly + 44, LEAD["head1"], 5, INK)
    cv.draw_text(tx, ly + 84, LEAD["head2"], 4, INK)
    cv.draw_para(tx, ly + 132, LEAD["body"], 2, INK, W - 2 * mx - 60)
    draw_seismograph(cv, tx, ly + 218, W - 2 * mx - 60, 52)

    # ---- seven stories: 2 columns x 4 rows --------------------------------
    gy, gh = 434, 566
    rows, cols = 4, 2
    cw = (W - 2 * mx - 12) // cols
    ch = (gh - 3 * 12) // rows
    for idx, (tag, color, head, body) in enumerate(STORIES):
        r, c = divmod(idx, cols)
        x = mx + c * (cw + 12)
        y = gy + r * (ch + 12)
        cv.fill(x, y, cw, ch, PAPER)
        cv.rect(x, y, cw, ch, BORDER, 2)
        cv.fill(x, y, cw, 6, color)
        px = x + 16
        cv.draw_text(px, y + 16, tag, 2, color)
        hy = y + 38
        for line in wrap_text(head, 3, cw - 32):
            cv.draw_text(px, hy, line, 3, INK)
            hy += 28
        cv.draw_para(px, hy + 4, body, 2, (64, 60, 52), cw - 32)

    # ---- footer cell (8th grid cell) ---------------------------------------
    fx = mx + (cw + 12)
    fy = gy + 3 * (ch + 12)
    cv.fill(fx, fy, cw, ch, NAVY)
    cv.draw_text(fx + 16, fy + 20, "ABOUT THIS PAGE", 2, GOLD)
    cv.draw_para(fx + 16, fy + 46,
                 "Every story above happened, or was first reported, on "
                 "Saturday 28 November 2026. Sources: AP, USGS, Reuters, "
                 "Central News Agency, MSF.",
                 2, (255, 255, 255), cw - 32)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    write_png(os.path.join(out_dir, "entry.png"), cv)


if __name__ == "__main__":
    main()

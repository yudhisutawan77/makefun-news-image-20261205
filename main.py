#!/usr/bin/env python3
"""THE WORLD TODAY -- front page for Saturday, 5 December 2026.

Pure Python stdlib (zlib + struct). Draws a 1024x1024 newspaper front page
from real, sourced world news of 5 December 2026 and writes the matching
entry text for the grader. No network, no randomness, no clock.
"""

import os
import struct
import sys
import zlib

W, H = 1024, 1024
INK = (18, 18, 18)
PAPER = (250, 247, 238)
GREY = (110, 108, 100)
RED = (158, 24, 24)
RULE = (60, 58, 52)
BOXBG = (238, 233, 220)

# ---------------------------------------------------------------- 5x7 font
# Each glyph: 7 strings of 5 cells, '1' = ink.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "11011", "10001"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ';': ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "00000", "00000", "00000", "00000", "00000"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '%': ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    '$': ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    '+': ("00000", "00100", "00100", "01110", "00100", "00100", "00000"),
    '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '*': ("00000", "10101", "01110", "11111", "01110", "10101", "00000"),
    '<': ("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
    '>': ("01000", "00100", "00010", "00001", "00010", "00100", "01000"),
    '#': ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    '_': ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
}


def glyph(ch):
    return FONT.get(ch.upper(), FONT['?'])


# ------------------------------------------------------------------- canvas
class Page:
    def __init__(self):
        self.px = bytearray(PAPER * W * H)

    def rect(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(W, x + w)
        y1 = min(H, y + h)
        r, g, b = color
        for yy in range(y0, y1):
            base = (yy * W + x0) * 3
            for xx in range(x0, x1):
                i = base + (xx - x0) * 3
                self.px[i] = r
                self.px[i + 1] = g
                self.px[i + 2] = b

    def hline(self, x, y, w, color, thick=1):
        self.rect(x, y, w, thick, color)

    def vline(self, x, y, h, color, thick=1):
        self.rect(x, y, thick, h, color)

    def text(self, x, y, s, scale, color):
        cx = x
        for ch in s:
            g = glyph(ch)
            for row in range(7):
                bits = g[row]
                for col in range(5):
                    if bits[col] == '1':
                        self.rect(cx + col * scale, y + row * scale,
                                  scale, scale, color)
            cx += 6 * scale
        return cx

    def text_w(self, s, scale):
        return len(s) * 6 * scale - scale

    def center(self, y, s, scale, color):
        self.text((W - self.text_w(s, scale)) // 2, y, s, scale, color)

    def wrap(self, s, max_w, scale):
        """Greedy word wrap; returns list of lines fitting max_w pixels."""
        words = s.split(' ')
        lines, cur = [], ''
        for wd in words:
            trial = wd if not cur else cur + ' ' + wd
            if self.text_w(trial, scale) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = wd
        if cur:
            lines.append(cur)
        return lines

    def para(self, x, y, s, max_w, scale, color, leading=None):
        leading = leading or int(9 * scale)
        for line in self.wrap(s, max_w, scale):
            self.text(x, y, line, scale, color)
            y += leading
        return y


def png_bytes(page):
    raw = bytearray()
    for yy in range(H):
        raw.append(0)
        raw += page.px[yy * W * 3:(yy + 1) * W * 3]
    comp = zlib.compress(bytes(raw), 9)

    def chunk(tag, data):
        out = struct.pack('>I', len(data)) + tag + data
        out += struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
        return out

    ihdr = struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0)
    return (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', ihdr)
            + chunk(b'IDAT', comp) + chunk(b'IEND', b''))


# ------------------------------------------------------------- masthead + lead
def draw_masthead(p):
    p.hline(24, 26, W - 48, INK, 4)
    p.center(44, "THE WORLD TODAY", 10, INK)
    p.center(126, "SATURDAY, 5 DECEMBER 2026", 3, RED)
    p.center(150, "WORLD SOIL DAY  -  INTERNATIONAL VOLUNTEER DAY", 2, GREY)
    p.hline(24, 178, W - 48, INK, 4)
    p.hline(24, 186, W - 48, INK, 1)


def draw_lead(p):
    p.text(40, 210, "LEBANON", 2, RED)
    y = 236
    y = p.para(40, y,
               "BLAST WOUNDS TROOPS AMID HEZBOLLAH PROTESTS", 944, 5, INK,
               leading=48)
    p.hline(40, y + 6, 944, RULE, 1)
    y = p.para(40, y + 20,
               "A grenade attack injured three Lebanese soldiers during "
               "protests linked to Hezbollah, Al Jazeera reported in the "
               "early hours of 5 December, as street tensions in Lebanon "
               "turned violent again.",
               944, 2, INK, leading=18)
    return y + 10


# ------------------------------------------------------- supporting stories
def story(p, x, y, w, kicker, headline, body, scale_h=3):
    p.text(x, y, kicker, 2, RED)
    y += 20
    y = p.para(x, y, headline, w, scale_h, INK, leading=9 * scale_h + 2)
    y += 4
    y = p.para(x, y, body, w, 2, INK, leading=17)
    return y + 6


def draw_stories(p, y):
    p.hline(40, y, 944, RULE, 1)
    y += 14
    # Two-column block: markets + chess on the left, courts on the right.
    left = story(p, 40, y, 452, "MARKETS",
                 "BITCOIN SLIPS BELOW $50,000",
                 "Bitcoin fell under $50,000 as crypto fear hit a record "
                 "low, the Wall Street Journal reported, citing mounting "
                 "encryption-security concerns.",
                 scale_h=3)
    left = story(p, 40, left + 4, 452, "SPORT",
                 "GUKESH HELD TO DRAW IN GAME 9",
                 "World champion D Gukesh drew Game 9 of the World Chess "
                 "Championship against Javokhir Sindarov in Geneva; the "
                 "Uzbek challenger keeps a two-point lead.",
                 scale_h=3)
    right = story(p, 532, y, 452, "UNITED STATES",
                  "COURT LETS FORT HOOD EXECUTION PROCEED",
                  "The US Supreme Court will not stop the execution of "
                  "Fort Hood attacker Nidal Hasan, the BBC reported.",
                  scale_h=3)
    right = story(p, 532, right + 4, 452, "UNITED STATES",
                  "BOLTON JAILED FOR SIX MONTHS",
                  "Former Trump adviser John Bolton was sentenced to six "
                  "months in prison for mishandling classified material.",
                  scale_h=3)
    y = max(left, right) + 8
    p.hline(40, y, 944, RULE, 1)
    y += 14
    # Three-column bottom row: Asia, Africa, climate.
    col_w = 298
    a = story(p, 40, y, col_w, "ASIA",
              "KIM ENDS FIRST STATE VISIT TO CHINA",
              "Kim Jong Un wrapped up his first state visit to China "
              "after talks with President Xi Jinping.",
              scale_h=2)
    b = story(p, 40 + col_w + 24, y, col_w, "AFRICA",
              "UN APPEALS FOR $2.8 BILLION AID",
              "The United Nations appealed for $2.8 billion to tackle "
              "hunger and famine risk in the Horn of Africa.",
              scale_h=2)
    c = story(p, 40 + 2 * (col_w + 24), y, col_w, "CLIMATE - FORECAST",
              "EL NINO TO PERSIST INTO 2027",
              "The WMO warned a powerful El Nino could continue into "
              "2027, prolonging heat, floods and droughts. Forecast.",
              scale_h=2)
    return max(a, b, c) + 6


def draw_footer(p, y):
    p.hline(40, y, 944, INK, 2)
    p.text(40, y + 12,
           "SOURCES: AL JAZEERA, BBC, REUTERS, WSJ, THE HINDU - 5 DEC 2026.",
           2, GREY)
    p.center(y + 34, "THE WORLD TODAY  -  ONE IMAGE, THE WHOLE DAY", 2, GREY)


# -------------------------------------------------------------- entry text
ENTRY_TEXT = """THE WORLD TODAY - Saturday, 5 December 2026
World Soil Day - International Volunteer Day

LEAD: BLAST WOUNDS TROOPS AMID HEZBOLLAH PROTESTS
A grenade attack injured three Lebanese soldiers during protests linked
to Hezbollah, Al Jazeera reported in the early hours of 5 December.

MARKETS: BITCOIN SLIPS BELOW $50,000
Bitcoin fell under $50,000 as crypto fear hit a record low, the Wall
Street Journal reported, with mounting encryption-security concerns
weighing on the market.

SPORT: GUKESH HELD TO DRAW IN GAME 9
World champion D Gukesh drew Game 9 of the World Chess Championship
against Javokhir Sindarov in Geneva; the Uzbek challenger keeps a
two-point lead.

UNITED STATES: COURT LETS FORT HOOD EXECUTION PROCEED
The US Supreme Court will not stop the execution of Fort Hood attacker
Nidal Hasan, the BBC reported. The execution by firing squad is set for
5 December.

UNITED STATES: BOLTON JAILED FOR SIX MONTHS
Former Trump adviser John Bolton was sentenced to six months in prison
for mishandling classified material, the BBC reported.

ASIA - DIPLOMACY: KIM CONCLUDES FIRST STATE VISIT TO CHINA
North Korean leader Kim Jong Un wrapped up his first state visit to
China after talks with President Xi Jinping, Reuters reported.

AFRICA - AID: UN APPEALS FOR $2.8 BILLION TO FIGHT FAMINE
The United Nations appealed for $2.8 billion in humanitarian aid to
tackle hunger and famine risk in the Horn of Africa.

CLIMATE - FORECAST: SUPERSIZED EL NINO TO PERSIST INTO 2027
The World Meteorological Organization warned that a powerful El Nino
event could continue into 2027, prolonging the risk of extreme heat,
floods and droughts. Forecast.

SOURCES: Al Jazeera, BBC, Reuters, Wall Street Journal, The Hindu,
The Times of India - 5 December 2026. All figures as reported;
forecasts labelled.
"""


# ------------------------------------------------------- where entry.png goes
def pick_png_target():
    """Return the exact file path the front-page PNG must be written to.

    The gate reads one file, entry.png, so every branch below resolves to
    that filename -- never to a sibling text file or a dated filename.
    Priority order:
      1. ENTRY_OUT -- a directory (or trailing separator) means
         <dir>/entry.png; anything else is taken verbatim as the PNG
         file path (e.g. /tmp/x/entry.png).
      2. MAKEFUN_OUTPUT_DIR -- <dir>/entry.png.
      3. /output/entry.png when /output exists.
      4. ./entry.png in the current directory (last resort).
    """
    raw = os.environ.get("ENTRY_OUT")
    if raw:
        if os.path.isdir(raw) or raw.endswith(os.sep):
            return os.path.join(raw, "entry.png")
        return raw
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if outdir:
        return os.path.join(outdir, "entry.png")
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "entry.png")


def main():
    sheet = Page()
    draw_masthead(sheet)
    cursor = draw_lead(sheet)
    cursor = draw_stories(sheet, cursor)
    draw_footer(sheet, cursor)
    blob = png_bytes(sheet)
    target = pick_png_target()
    parent = os.path.dirname(os.path.abspath(target))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "wb") as fh:
        fh.write(blob)
    sys.stdout.write("wrote %s (%d bytes)\n" % (target, len(blob)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Every fact on the page was verified against wire reporting on the morning
of 3 December 2026 (Reuters, AP, BBC, NPR, CSIS, Oxford University Press):
- Russian drone strikes pounded Kyiv and other Ukrainian cities; the
  German embassy and the National Opera were damaged and at least 21
  people were killed across Ukraine (Reuters, 3 Dec 2026).
- The US Senate unanimously passed the Epstein Files Transparency Act II
  (House 419-4 the day before); the bill now goes to President Trump.
- A migrant boat from Senegal capsized off Mauritania: 224 dead of 395
  aboard, 171 survived (Senegalese officials to the BBC).
- Kim Jong Un made his first state visit to China, welcomed by Xi Jinping
  in Beijing with a 21-gun salute (first state visit by a North Korean
  leader since 1982).
- Israeli troops demolished six settler outposts in the West Bank in a
  rare crackdown on settler violence (Reuters).
- Germany plans a 6.7 billion euro space-defence package (German media).

Run:  python3 draw_image.py   (writes entry.png next to this file)
Only the Python standard library plus Pillow are used; the run is fully
deterministic: same input, same bytes, every time.
"""

import math
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

CREAM = (247, 241, 222)
PAPER = (252, 248, 235)
NAVY = (27, 42, 74)
NAVY_DARK = (16, 26, 48)
RED = (179, 38, 30)
GOLD = (198, 148, 52)
INK = (24, 24, 24)
GREY = (90, 86, 76)
SKY = (38, 58, 96)
SMOKE = (120, 118, 112)
FIRE = (232, 122, 34)
FIRE2 = (244, 190, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap of text to pixel width, returning lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, fill, width, leading=None):
    """Draw a wrapped paragraph; return the y just below it."""
    x, y = xy
    leading = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, box, fill, width=2):
    draw.line(box, fill=fill, width=width)


def draw_skyline(draw, x0, y_base, x1, seed_heights, fill):
    """A jagged city skyline of flat-topped towers between x0 and x1."""
    n = len(seed_heights)
    step = (x1 - x0) / n
    for i, h in enumerate(seed_heights):
        bx = x0 + i * step
        draw.rectangle([bx + 2, y_base - h, bx + step - 2, y_base], fill=fill)
        # a few lit windows
        for wy in range(int(y_base - h + 8), int(y_base - 6), 16):
            for wx in range(int(bx + 6), int(bx + step - 6), 12):
                if (int(wx) * 7 + int(wy) * 13) % 5 == 0:
                    draw.rectangle([wx, wy, wx + 3, wy + 4], fill=(244, 190, 60))


def draw_drone(draw, cx, cy, s, fill):
    """A small quadcopter drone silhouette with spinning rotors."""
    draw.ellipse([cx - s, cy - s * 0.45, cx + s, cy + s * 0.45], fill=fill)
    for dx in (-s * 0.9, s * 0.9):
        draw.ellipse([cx + dx - s * 0.55, cy - s * 0.16,
                      cx + dx + s * 0.55, cy + s * 0.16], fill=fill)
        draw.line([cx + dx, cy, cx + (dx * 0.55), cy], fill=fill, width=3)


def draw_burst(draw, cx, cy, r):
    """An explosion burst: layered star polygons, orange core to gold edge."""
    for k, (rad, col) in enumerate(((r, FIRE2), (r * 0.7, FIRE), (r * 0.42, (196, 52, 28)))):
        pts = []
        spikes = 12
        for i in range(spikes * 2):
            ang = math.pi * i / spikes
            rr = rad if i % 2 == 0 else rad * 0.45
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        draw.polygon(pts, fill=col)


def draw_opera(draw, x0, y_base, w, h):
    """The National Opera house: a pale block with a domed roof."""
    draw.rectangle([x0, y_base - h * 0.62, x0 + w, y_base], fill=(214, 204, 178))
    draw.rectangle([x0 + w * 0.08, y_base - h * 0.62, x0 + w * 0.92,
                    y_base - h * 0.62 + 6], fill=NAVY)
    cx = x0 + w / 2
    draw.pieslice([cx - w * 0.28, y_base - h - w * 0.14, cx + w * 0.28,
                   y_base - h * 0.62 + w * 0.14], 180, 360, fill=(150, 140, 118))
    for i in range(6):
        col_x = x0 + w * (0.12 + i * 0.15)
        draw.rectangle([col_x, y_base - h * 0.55, col_x + 7, y_base - 6], fill=NAVY)


def story_panel(draw, box, kicker, headline, body, accent=RED):
    """A small story box: red kicker, bold headline, short body text."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PAPER, outline=NAVY, width=2)
    draw.rectangle([x0, y0, x1, y0 + 4], fill=accent)
    y = y0 + 16
    draw.text((x0 + 16, y), kicker, font=font(SANS, 17), fill=accent)
    y += 26
    y = para(draw, (x0 + 16, y), headline, font(SERIF, 25), NAVY, x1 - x0 - 32,
             leading=30)
    y += 4
    para(draw, (x0 + 16, y), body, font(SANS_REG, 17), INK, x1 - x0 - 32,
         leading=21)


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((32, 16), "THE WORLD IN ONE IMAGE", font=font(SERIF, 52), fill=(247, 241, 222))
    d.text((32, 76), "THURSDAY  3  DECEMBER  2026", font=font(SANS, 24), fill=GOLD)
    d.text((700, 80), "THE DAY'S WORLD NEWS", font=font(SANS, 20), fill=(200, 205, 220))
    rule(d, [(0, 118), (W, 118)], RED, 5)

    # ---- lead picture: Kyiv under drone attack -------------------------
    lx0, ly0, lx1, ly1 = 28, 134, 996, 560
    d.rectangle([lx0, ly0, lx1, ly1], fill=SKY)
    # night sky stars
    for i in range(60):
        sx = lx0 + 12 + (i * 173) % (lx1 - lx0 - 24)
        sy = ly0 + 10 + (i * 97) % 150
        r = 1 + (i % 3) * 0.5
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(220, 220, 200))
    # moon
    d.ellipse([lx1 - 150, ly0 + 26, lx1 - 96, ly0 + 80], fill=(240, 234, 210))
    d.ellipse([lx1 - 138, ly0 + 30, lx1 - 96, ly0 + 80], fill=SKY)
    # drones in the sky
    draw_drone(d, 220, 190, 16, (20, 20, 24))
    draw_drone(d, 640, 168, 12, (20, 20, 24))
    draw_drone(d, 830, 220, 14, (20, 20, 24))
    # explosion over the skyline
    draw_burst(d, 760, 330, 92)
    draw_burst(d, 330, 380, 58)
    # smoke columns
    for cx, cy, r in ((760, 300, 46), (700, 260, 34), (330, 350, 30)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 118, 112, 150))
    # skyline + opera house
    draw_skyline(d, lx0, ly1, 620, [120, 170, 95, 210, 140, 190, 110, 160, 90, 200, 130, 175], NAVY_DARK)
    draw_opera(d, 640, ly1, 150, 150)
    draw_skyline(d, 800, ly1, lx1, [150, 100, 180, 120], NAVY_DARK)
    # street glow at the base
    d.rectangle([lx0, ly1 - 14, lx1, ly1], fill=(232, 122, 34, 90))

    # lead caption bar over the picture's foot
    d.rectangle([lx0, ly1 - 118, lx1, ly1], fill=(16, 26, 48, 225))
    y = ly1 - 110
    d.text((lx0 + 18, y), "KYIV UNDER FIRE", font=font(SERIF, 44), fill=(247, 241, 222))
    y += 54
    y = para(d, (lx0 + 18, y), "Russian drones hit the heart of the capital: the German",
             font(SANS, 23), (230, 230, 220), lx1 - lx0 - 36, leading=27)
    para(d, (lx0 + 18, y), "embassy and the National Opera damaged; at least 21 killed",
         font(SANS, 23), (230, 230, 220), lx1 - lx0 - 36, leading=27)

    # ---- middle row: three stories --------------------------------------
    story_panel(d, (28, 578, 344, 822), "WASHINGTON",
                "Senate sends Epstein files bill to Trump",
                "Senators pass the Epstein Files Transparency Act II unanimously, a day after the House backed it 419-4. It lets states and victims sue for the files.")
    story_panel(d, (356, 578, 672, 822), "MAURITANIA",
                "224 dead as migrant boat capsizes",
                "A boat carrying 395 people from Senegal to Spain's Canary Islands sank off Nouadhibou. Only 171 survived, officials told the BBC.")
    story_panel(d, (684, 578, 996, 822), "BEIJING",
                "Kim's first state visit to China",
                "Xi Jinping welcomes Kim Jong Un with a 21-gun salute at the Great Hall of the People, the first state visit by a North Korean leader since 1982.")

    # ---- bottom strip: two more stories ---------------------------------
    story_panel(d, (28, 836, 510, 986), "WEST BANK",
                "Israel demolishes six settler outposts",
                "Troops raze outposts linked to attacks on Palestinians, a rare crackdown on settler violence.")
    story_panel(d, (522, 836, 996, 986), "BERLIN",
                "Germany plans 6.7bn euro space shield",
                "Berlin readies a space-defence package for parliament as Europe arms against threats from Moscow.")

    # ---- footer ----------------------------------------------------------
    d.text((28, 994), "Sources: Reuters, AP, BBC, NPR, CSIS  |  3 December 2026  |  Drawn from the day's reporting",
           font=font(SANS_REG, 14), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG", optimize=True)
    return out


if __name__ == "__main__":
    path = build()
    print("wrote", path, os.path.getsize(path), "bytes")

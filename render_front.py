#!/usr/bin/env python3
"""Draw the front page for Sunday 6 December 2026 as one 1024x1024 PNG.

Fresh layout for this day: masthead with the full date -> hero panel on
the five tankers ablaze in the Strait of Hormuz (drawn night sea scene)
-> two lead boxes (Eisenkot's coalition deadline in Israel; the Azores
floods) -> 9 regional cards with drawn icons -> a schematic world map
with pins plus a Day in Numbers panel -> 13 one-line briefs -> sources
footer. Every picture is drawn in code with Pillow; no photographs.

Run:  python3 render_front.py   # writes entry.png next to this file
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 24
CW = W - 2 * MARGIN  # 976

PAPER = (247, 243, 232)
INK = (26, 26, 26)
MUTED = (96, 91, 80)
RULE = (178, 170, 148)
NAVY = (16, 32, 54)
NAVY2 = (24, 48, 80)
SEA = (13, 42, 66)
CREAM = (245, 238, 220)
GOLD = (201, 162, 39)
RED = (179, 39, 30)
RED_SOFT = (214, 84, 66)
ORANGE = (232, 122, 32)
YELLOW = (245, 196, 66)
WHITE = (255, 255, 255)
SKY = (214, 226, 235)
LAND = (168, 178, 158)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_line(draw, text, fnt, max_w):
    """Shorten at a word boundary with an ellipsis until the line fits."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    words = text.split()
    out = ""
    for w in words:
        trial = f"{out} {w}".strip()
        if draw.textlength(trial + " ...", font=fnt) <= max_w:
            out = trial
        else:
            break
    return (out + " ...") if out else text[:12] + "..."


def draw_tanker(d, x, y, s, hull, flame_h):
    """One burning tanker, side view, origin at waterline centre."""
    hw = int(74 * s)
    hh = int(15 * s)
    # hull
    d.polygon([(x - hw, y - hh), (x + hw, y - hh), (x + hw - 8 * s, y),
               (x - hw + 8 * s, y)], fill=hull, outline=(10, 10, 10))
    d.rectangle([x - hw, y - hh, x + hw, y - hh + 3 * s], fill=RED)
    # deck + superstructure + funnel
    d.rectangle([x + hw - 34 * s, y - hh - 16 * s, x + hw - 12 * s, y - hh],
                fill=(226, 222, 210), outline=(10, 10, 10))
    d.rectangle([x - hw + 8 * s, y - hh - 10 * s, x - hw + 18 * s, y - hh],
                fill=(200, 60, 40), outline=(10, 10, 10))
    # flames: layered teardrops
    fx = x - hw // 3
    for k, (fw, fh, col) in enumerate([(26, 1.0, ORANGE), (18, 0.75, YELLOW),
                                       (10, 0.5, (255, 240, 180))]):
        fhh = int(flame_h * fh * s)
        fww = int(fw * s)
        d.polygon([(fx - fww, y - hh), (fx + fww, y - hh),
                   (fx + fww // 2, y - hh - fhh // 2),
                   (fx, y - hh - fhh), (fx - fww // 2, y - hh - fhh // 2)],
                  fill=col)
    # smoke
    for k in range(3):
        sx = fx + k * 14 * s - 8 * s
        sy = y - hh - flame_h * s - 18 * s - k * 16 * s
        r = int((10 + k * 5) * s)
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(90, 90, 92))
    # reflection
    d.polygon([(x - hw + 10 * s, y + 2), (x + hw - 10 * s, y + 2),
               (x + hw // 2, y + 12 * s), (x - hw // 2, y + 12 * s)],
              fill=(232, 122, 32))


def draw_hero(d, x0, y0, w, h):
    """Night sea with five burning tankers in the Strait of Hormuz."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=NAVY)
    # sky bands
    for i in range(6):
        yy = y0 + i * (h // 3) // 6
        d.rectangle([x0, yy, x0 + w, yy + (h // 3) // 6 + 1],
                    fill=(16 + i * 3, 32 + i * 4, 54 + i * 5))
    # stars
    import random
    rnd = random.Random(6)
    for _ in range(40):
        sx = x0 + rnd.randint(6, w - 6)
        sy = y0 + rnd.randint(6, h // 3 - 6)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 225, 235))
    # moon
    d.ellipse([x0 + w - 78, y0 + 18, x0 + w - 38, y0 + 58], fill=(240, 236, 210))
    d.ellipse([x0 + w - 70, y0 + 26, x0 + w - 58, y0 + 38], fill=(214, 208, 180))
    # sea
    sy0 = y0 + h // 3
    d.rectangle([x0, sy0, x0 + w, y0 + h], fill=SEA)
    for i in range(8):
        yy = sy0 + 14 + i * 16
        d.line([x0 + 10, yy, x0 + w - 10, yy], fill=(38, 74, 108), width=2)
    # glow behind the fires
    for r in (95, 68, 42):
        d.ellipse([x0 + w // 2 - r, sy0 - r // 3, x0 + w // 2 + r, sy0 + r // 3],
                  fill=(232, 122, 32) if r == 42 else (200, 100, 40) if r == 68
                  else (160, 70, 30))
    # five tankers, staggered
    spots = [(0.14, 1.00, 0.95), (0.32, 0.86, 1.10), (0.50, 1.06, 0.95),
             (0.68, 0.88, 1.08), (0.86, 1.00, 0.92)]
    for fx, fy, fs in spots:
        draw_tanker(d, x0 + int(w * fx), sy0 + int(h * 0.42 * fy),
                    fs, (44, 52, 60), 52)
    # caption strip
    d.rectangle([x0, y0 + h - 26, x0 + w, y0 + h], fill=(10, 20, 34))
    d.text((x0 + 12, y0 + h - 21), "STRAIT OF HORMUZ  ·  DRAWN SCENE — FIVE TANKERS ABLAZE",
           font=font(SANS_B, 12), fill=(245, 196, 66))
    d.text((x0 + w - 52, y0 + h - 21), "5", font=font(SERIF_B, 16), fill=WHITE)


def draw_flood(d, x0, y0, w, h):
    """Flooded street in the Azores: rain, a half-submerged car."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(58, 74, 84))
    d.rectangle([x0, y0 + h * 0.62, x0 + w, y0 + h], fill=(46, 82, 104))
    # rain
    for i in range(26):
        rx = x0 + 8 + (i * 37) % (w - 16)
        ry = y0 + 6 + (i * 23) % int(h * 0.55)
        d.line([rx, ry, rx - 5, ry + 12], fill=(200, 212, 220), width=2)
    # houses
    for hx, hw in [(8, 40), (56, 36), (104, 38)]:
        d.rectangle([x0 + hx, y0 + 26, x0 + hx + hw, y0 + 66], fill=(196, 178, 148))
        d.polygon([(x0 + hx - 4, y0 + 26), (x0 + hx + hw + 4, y0 + 26),
                   (x0 + hx + hw // 2, y0 + 10)], fill=(140, 60, 50))
    # half-submerged car
    cx, cy = x0 + w - 150, y0 + int(h * 0.62)
    d.rounded_rectangle([cx, cy - 16, cx + 92, cy + 8], radius=8, fill=(178, 44, 36))
    d.rounded_rectangle([cx + 16, cy - 32, cx + 70, cy - 14], radius=6,
                        fill=(200, 80, 64))
    d.ellipse([cx + 10, cy + 2, cx + 30, cy + 22], fill=(20, 20, 20))
    d.ellipse([cx + 62, cy + 2, cx + 82, cy + 22], fill=(20, 20, 20))
    # waves
    for i in range(5):
        wx = x0 + 14 + i * 44
        d.arc([wx, y0 + h - 22, wx + 34, y0 + h - 6], 180, 360,
              fill=(200, 220, 230), width=2)


def draw_seatbar(d, x0, y0, w, h):
    """Knesset seat bar: Yashar 27 vs Likud 27, 61 needed of 120."""
    total, need = 120, 61
    unit = w / total
    yb = y0 + 26
    d.text((x0, y0), "YASHAR 27", font=font(SANS_B, 14), fill=(24, 58, 96))
    d.text((x0 + 27 * unit + 6, y0), "LIKUD 27", font=font(SANS_B, 14),
           fill=(120, 30, 30))
    d.rectangle([x0, yb, x0 + w, yb + 22], fill=(222, 216, 200))
    d.rectangle([x0, yb, x0 + 27 * unit, yb + 22], fill=(24, 58, 96))
    d.rectangle([x0 + 27 * unit, yb, x0 + 54 * unit, yb + 22], fill=(120, 30, 30))
    # 61-seat marker with its label above the bar
    mx = x0 + need * unit
    d.line([mx, yb - 4, mx, yb + 26], fill=RED, width=3)
    d.text((mx + 5, y0), "61 TO GOVERN", font=font(SANS_B, 12), fill=RED)


ICON_COLORS = {"vote": (24, 58, 96), "car": (120, 30, 30), "space": (40, 40, 70),
               "crowd": (90, 60, 20), "quota": (24, 90, 60), "lock": (60, 60, 60),
               "sun": (220, 130, 20), "trade": (24, 90, 110), "flag": (150, 30, 90)}


def draw_icon(d, kind, cx, cy, r=15):
    col = ICON_COLORS.get(kind, (60, 60, 60))
    if kind == "vote":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=WHITE)
    elif kind == "car":
        d.rounded_rectangle([cx - r, cy - 4, cx + r, cy + 8], radius=4, fill=col)
        d.rounded_rectangle([cx - 9, cy - 12, cx + 9, cy - 3], radius=3, fill=col)
        d.ellipse([cx - 11, cy + 4, cx - 3, cy + 12], fill=INK)
        d.ellipse([cx + 3, cy + 4, cx + 11, cy + 12], fill=INK)
    elif kind == "space":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=3)
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=col)
        d.line([cx - r - 4, cy + r + 2, cx + r + 4, cy - r - 2], fill=col, width=3)
    elif kind == "crowd":
        for dx in (-10, 0, 10):
            d.ellipse([cx + dx - 5, cy - 10, cx + dx + 5, cy], fill=col)
            d.pieslice([cx + dx - 8, cy - 2, cx + dx + 8, cy + 16], 180, 360, fill=col)
    elif kind == "quota":
        d.polygon([(cx - 10, cy + 12), (cx - 10, cy - 8), (cx + 2, cy - 8),
                   (cx + 2, cy + 2), (cx + 12, cy + 2), (cx + 12, cy + 12)],
                  fill=col)
        d.text((cx - 13, cy - 14), "%", font=font(SANS_B, 18), fill=col)
    elif kind == "lock":
        d.rectangle([cx - 10, cy - 2, cx + 10, cy + 12], fill=col)
        d.arc([cx - 7, cy - 12, cx + 7, cy + 4], 180, 360, fill=col, width=3)
    elif kind == "sun":
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=col)
        for a in range(8):
            import math
            ang = a * math.pi / 4
            d.line([cx + 11 * math.cos(ang), cy + 11 * math.sin(ang),
                    cx + 16 * math.cos(ang), cy + 16 * math.sin(ang)],
                   fill=col, width=3)
    elif kind == "trade":
        d.line([cx - 14, cy - 8, cx + 14, cy - 8], fill=col, width=3)
        d.polygon([(cx + 14, cy - 8), (cx + 6, cy - 13), (cx + 6, cy - 3)], fill=col)
        d.line([cx - 14, cy + 8, cx + 14, cy + 8], fill=col, width=3)
        d.polygon([(cx - 14, cy + 8), (cx - 6, cy + 3), (cx - 6, cy + 13)], fill=col)
    elif kind == "flag":
        d.line([cx - 10, cy - 14, cx - 10, cy + 14], fill=col, width=3)
        d.polygon([(cx - 10, cy - 14), (cx + 14, cy - 8), (cx - 10, cy - 2)],
                  fill=col)


# --- schematic world map -------------------------------------------------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-117, 33), (-125, 40), (-125, 49), (-140, 60), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 70), (-30, 76), (-55, 76), (-60, 70)],
    [(-80, 10), (-60, 10), (-50, 0), (-35, -8), (-40, -20), (-48, -28),
     (-58, -38), (-65, -45), (-70, -55), (-73, -40), (-70, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (43, 12),
     (51, 11), (40, 0), (35, -18), (28, -33), (18, -35), (12, -18), (9, 4),
     (-8, 5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (8, 54), (18, 56), (21, 59),
     (30, 60), (30, 70), (40, 68), (50, 69), (40, 60), (30, 55), (20, 54),
     (15, 45), (12, 44), (3, 43), (-2, 37)],
    [(40, 68), (60, 70), (80, 73), (110, 76), (140, 72), (170, 66), (180, 65),
     (160, 60), (142, 50), (140, 40), (130, 35), (122, 30), (110, 20),
     (105, 10), (100, 8), (95, 15), (90, 22), (80, 8), (75, 20), (65, 25),
     (55, 26), (48, 30), (43, 35), (40, 42)],
    [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38), (150, -37),
     (153, -27), (146, -19), (142, -11), (136, -12), (132, -11), (126, -14),
     (122, -17), (114, -21)],
]

PINS = [("Hormuz", 56.5, 26.6), ("Israel", 34.8, 31.0), ("Azores", -25.7, 37.8),
        ("Gambia", -15.3, 13.4), ("Venezuela", -66.0, 8.0), ("Beirut", 35.5, 33.9),
        ("India", 77.0, 20.0), ("Sydney", 151.2, -33.9), ("Canada", -75.7, 45.4),
        ("Abu Dhabi", 54.4, 24.5)]


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 236, 238))
    for poly in CONTINENTS:
        pts = [(x0 + (lon + 180) / 360 * w, y0 + (90 - lat) / 180 * h)
               for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=(120, 130, 118))
    for name, lon, lat in PINS:
        px = x0 + (lon + 180) / 360 * w
        py = y0 + (90 - lat) / 180 * h
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED, outline=WHITE, width=1)
    d.text((x0 + 6, y0 + 4), "WHERE IT HAPPENED", font=font(SANS_B, 11),
           fill=(60, 70, 80))


CARDS = [
    ("vote", "GAMBIA · ELECTION", "Gambia counts its marble votes",
     "Marbles in a drum; Barrow seeks term 3."),
    ("car", "VENEZUELA · POLITICS", "Machado convoy stoned",
     "No one hurt; Rodriguez calls for calm."),
    ("space", "CHINA · DEFENCE", "China's 'brazen' space test",
     "US admiral: space warfare is now visible."),
    ("crowd", "LEBANON · UNREST", "Hezbollah backers block Beirut",
     "Day 5 of protests over a weapons case."),
    ("quota", "INDIA · POLITICS", "States race to ratify quota",
     "33% quota; 14 of 28 states must ratify."),
    ("lock", "TECH · SECURITY", "AI models found encryption flaws",
     "Unreleased models found maths weaknesses."),
    ("sun", "AUSTRALIA · WEATHER", "Sydney bakes above 40°C",
     "First major heatwave; fire bans in Sydney."),
    ("trade", "INDIA–CANADA · TRADE", "India–Canada deal 'very close'",
     "Trade $30bn to $70bn by 2030; Modi visits."),
    ("flag", "SPORT · F1", "F1 finale in Abu Dhabi",
     "Piastri 5th; Red Bull v McLaren for 3rd."),
]

BRIEFS = [
    "Snooker: UK final in York — Trump v world champion Wu Yize",
    "US South faces rare Level 3 severe-storm risk for Sunday",
    "Sudan army vows to respect UN and aid sites after Nyala strike",
    "Ladakh: 72% turnout in hill-council vote",
    "Ukraine: EBRD chief says anti-graft drive is showing progress",
    "India–UK: Sitharaman seeks a fix for the Scotch tariff",
    "Singapore: Standard Chartered online banking goes down",
    "UN arms forum urges human control of AI weapons",
    "CIA chief: Iran to lose all oil revenue by year-end",
    "Pentagon puts a $58.3bn price tag on its munitions gap",
    "US football: No. 1 Georgia beats No. 3 Texas for SEC title, 34–17",
    "Nigeria: 30 killed in attacks in Plateau state, youth group says",
    "Doha Forum: Araghchi says Gulf needs new collective security",
]

NUMBERS = [
    ("5", "tankers ablaze"),
    ("27–27", "Yashar v Likud"),
    ("13", "hurt in Azores floods"),
    ("33%", "women's quota"),
    ("40°C", "Sydney heat"),
    ("61", "seats to govern Israel"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.text((MARGIN, 14), "THE WORLD ON ONE PAGE  ·  EVERY ITEM DATED  ·  NEWS OF SUNDAY, IN ANY TIME ZONE",
           font=font(SANS_B, 13), fill=MUTED)
    d.text((MARGIN, 34), "THE WORLD TODAY", font=font(SERIF_B, 56), fill=INK)
    d.rectangle([MARGIN, 96, MARGIN + CW, 100], fill=INK)
    d.text((MARGIN, 104), "SUNDAY 6 DECEMBER 2026",
           font=font(SERIF_B, 20), fill=RED)
    d.text((W - MARGIN - d.textlength("make.fun · news-image-20261206", font=font(SANS, 13)),
            108), "make.fun · news-image-20261206", font=font(SANS, 13), fill=MUTED)

    # ---- hero: Hormuz ----
    hy0, hy1 = 134, 396
    hx0, hx1 = MARGIN, MARGIN + 536
    draw_hero(d, hx0, hy0, hx1 - hx0, hy1 - hy0)
    tx = hx1 + 20
    tw = W - MARGIN - tx
    d.text((tx, hy0 + 2), "LEAD · MIDDLE EAST", font=font(SANS_B, 14), fill=RED)
    head_lines = wrap(d, "FIVE TANKERS ABLAZE IN THE STRAIT OF HORMUZ",
                      font(SERIF_B, 30), tw)
    for i, line in enumerate(head_lines):
        d.text((tx, hy0 + 26 + i * 36), line, font=font(SERIF_B, 30), fill=INK)
    body = ("Iran's Revolutionary Guard says five oil tankers exploded "
            "and caught fire in the eastern strait while transferring "
            "crude on unauthorised routes, tracking systems off. "
            "Tehran named no vessels and gave no cause; the claim is "
            "unverified.")
    by = hy0 + 26 + len(head_lines) * 36 + 10
    for i, line in enumerate(wrap(d, body, font(SANS, 16), tw)):
        d.text((tx, by + i * 21), line, font=font(SANS, 16), fill=(40, 40, 40))
    # sources are listed in the page footer

    # ---- leads row ----
    ly0, ly1 = 408, 552
    lw = (CW - 8) // 2
    # Lead A: Eisenkot
    d.rectangle([MARGIN, ly0, MARGIN + lw, ly1], outline=RULE, width=1, fill=WHITE)
    d.text((MARGIN + 14, ly0 + 10), "LEAD · ISRAEL", font=font(SANS_B, 13), fill=RED)
    d.text((MARGIN + 14, ly0 + 30), "Eisenkot's deadline to oust Netanyahu",
           font=font(SERIF_B, 21), fill=INK)
    d.text((MARGIN + 14, ly0 + 58),
           "Six Bennett defectors join Yashar; he must tell President",
           font=font(SANS, 14), fill=(40, 40, 40))
    d.text((MARGIN + 14, ly0 + 76),
           "Herzog by Sunday whether he can form a coalition.",
           font=font(SANS, 14), fill=(40, 40, 40))
    draw_seatbar(d, MARGIN + 14, ly0 + 100, lw - 28, 44)
    # Lead B: Azores
    bx0 = MARGIN + lw + 8
    d.rectangle([bx0, ly0, bx0 + lw, ly1], outline=RULE, width=1, fill=WHITE)
    draw_flood(d, bx0 + 1, ly0 + 1, 150, ly1 - ly0 - 2)
    tx2 = bx0 + 164
    d.text((tx2, ly0 + 10), "LEAD · PORTUGAL", font=font(SANS_B, 13), fill=RED)
    for i, line in enumerate(wrap(d, "Floods sweep cars through Azores streets",
                                  font(SERIF_B, 20), lw - 178)):
        d.text((tx2, ly0 + 30 + i * 24), line, font=font(SERIF_B, 20), fill=INK)
    for i, line in enumerate(wrap(d, "At least 5 hurt, dozens homeless on São Miguel; hundreds of cars damaged.",
                                  font(SANS, 13), lw - 178)):
        d.text((tx2, ly0 + 82 + i * 17), line, font=font(SANS, 13), fill=(40, 40, 40))

    # ---- cards: 3 x 3 ----
    cy0 = 560
    cw3 = (CW - 16) // 3
    ch3, gap = 58, 4
    for idx, (icon, kick, title, detail) in enumerate(CARDS):
        r, c = divmod(idx, 3)
        x0 = MARGIN + c * (cw3 + 8)
        y0 = cy0 + r * (ch3 + gap)
        d.rectangle([x0, y0, x0 + cw3, y0 + ch3], outline=RULE, width=1, fill=WHITE)
        draw_icon(d, icon, x0 + 24, y0 + 24)
        tx3 = x0 + 46
        d.text((tx3, y0 + 5), kick, font=font(SANS_B, 10), fill=MUTED)
        d.text((tx3, y0 + 19), fit_line(d, title, font(SANS_B, 13), cw3 - 56),
               font=font(SANS_B, 13), fill=INK)
        d.text((tx3, y0 + 38), fit_line(d, detail, font(SANS, 11), cw3 - 56),
               font=font(SANS, 11), fill=(60, 60, 60))

    # ---- map + numbers band ----
    my0, my1 = 750, 858
    d.rectangle([MARGIN, my0, MARGIN + 600, my1], outline=RULE, width=1)
    draw_map(d, MARGIN + 1, my0 + 1, 598, my1 - my0 - 2)
    nx0 = MARGIN + 608
    d.rectangle([nx0, my0, W - MARGIN, my1], outline=RULE, width=1, fill=NAVY)
    d.text((nx0 + 12, my0 + 8), "THE DAY IN NUMBERS", font=font(SANS_B, 12),
           fill=(245, 196, 66))
    for i, (num, lab) in enumerate(NUMBERS):
        r, c = divmod(i, 2)
        xx = nx0 + 12 + c * 180
        yy = my0 + 30 + r * 26
        d.text((xx, yy), num, font=font(SERIF_B, 17), fill=WHITE)
        d.text((xx + d.textlength(num + " ", font=font(SERIF_B, 17)), yy + 3),
               lab, font=font(SANS, 12), fill=(200, 210, 220))

    # ---- briefs ----
    by0 = 866
    d.text((MARGIN, by0), "ALSO TODAY", font=font(SANS_B, 13), fill=RED)
    d.rectangle([MARGIN, by0 + 20, W - MARGIN, by0 + 21], fill=RULE)
    bcol_w = (CW - 24) // 2
    for i, b in enumerate(BRIEFS):
        col, row = divmod(i, 7)
        x = MARGIN + col * (bcol_w + 24)
        y = by0 + 26 + row * 15
        d.text((x, y), "•", font=font(SANS_B, 12), fill=RED)
        d.text((x + 12, y), fit_line(d, b, font(SANS, 12), bcol_w - 12),
               font=font(SANS, 12), fill=(40, 40, 40))

    # ---- footer ----
    fy = 1008
    d.rectangle([MARGIN, fy - 8, W - MARGIN, fy - 7], fill=RULE)
    d.text((MARGIN, fy), "Sources: make.fun news edition 2026-12-06 (provisional) · Al Jazeera · IRNA · Reuters · Times of India · AP · UKMTO · Concacaf · F1",
           font=font(SANS, 11), fill=MUTED)

    out = Path(__file__).resolve().with_name("entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

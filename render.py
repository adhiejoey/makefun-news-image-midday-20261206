#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 one-page newspaper (1024x1024 PNG).

Build-time only. Uses Pillow; main.py (the submitted entrypoint) is stdlib-only
and merely copies the rendered entry.png.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

BLACK = (12, 12, 12)
INK = (25, 25, 25)
GREY = (90, 90, 90)
RED = (178, 24, 24)
DARKRED = (120, 10, 10)
SEA = (38, 90, 140)
SKY = (168, 205, 235)
RULE = (180, 180, 180)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, color=INK):
    x, y = xy
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, w=2, color=BLACK):
    draw.line([(x0, y), (x1, y)], fill=color, width=w)


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=font(SANS_B, 14), fill=color)
    return y + 20


def source_line(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS, 12), fill=GREY)
    return y + 16


def caption_bar(draw, x0, y1, x1, text):
    """Dark strip at the bottom of an illustration with a white caption."""
    draw.rectangle([x0, y1 - 20, x1, y1], fill=(0, 0, 0))
    draw.text((x0 + 6, y1 - 17), text, font=font(SANS, 11), fill=(255, 255, 255))


# ---------------------------------------------------------------- lead art
def draw_lead_art(draw, x0, y0, x1, y1):
    """Strait of Hormuz rescue scene: sky, sea, jet, parachute, drone boat."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    cx, cy = x0 + 62, y0 + 42
    draw.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(245, 200, 90))
    # distant tanker with smoke
    tx0, ty = x0 + 400, y0 + 88
    draw.rectangle([tx0, ty, tx0 + 150, ty + 24], fill=(60, 60, 66))
    draw.rectangle([tx0 + 30, ty - 20, tx0 + 44, ty], fill=(60, 60, 66))
    for i, r in enumerate((22, 17, 12)):
        draw.ellipse([tx0 + 30 + i * 6, ty - 52 + i * 8, tx0 + 30 + i * 6 + r * 2,
                      ty - 52 + i * 8 + r], fill=(140, 140, 140))
    # sea
    draw.rectangle([x0, y0 + 112, x1, y1], fill=SEA)
    for wy in (y0 + 118, y0 + 130, y0 + 142):
        for wx in range(x0 + 8, x1 - 20, 52):
            draw.arc([wx, wy, wx + 34, wy + 12], 180, 360, fill=(150, 195, 225), width=2)
    # jet silhouette (side view, nose right, swept wings)
    jx, jy = x0 + 120, y0 + 40
    jet = [(jx, jy + 8), (jx + 110, jy + 2), (jx + 132, jy + 8), (jx + 110, jy + 14),
           (jx + 60, jy + 16), (jx + 46, jy + 30), (jx + 34, jy + 16),
           (jx + 10, jy + 18), (jx, jy + 12)]
    draw.polygon(jet, fill=(30, 30, 34))
    # tail fin + cockpit canopy
    draw.polygon([(jx + 6, jy + 8), (jx + 16, jy - 8), (jx + 26, jy + 8)], fill=(30, 30, 34))
    draw.ellipse([jx + 92, jy + 2, jx + 106, jy + 8], fill=(120, 180, 220))
    # parachute + pilot
    px, py = x0 + 300, y0 + 30
    draw.pieslice([px - 44, py - 28, px + 44, py + 32], 180, 360, fill=(200, 40, 40))
    draw.line([(px - 44, py + 2), (px, py + 50)], fill=(60, 60, 60), width=2)
    draw.line([(px + 44, py + 2), (px, py + 50)], fill=(60, 60, 60), width=2)
    draw.line([(px, py + 2), (px, py + 50)], fill=(60, 60, 60), width=2)
    draw.ellipse([px - 6, py + 50, px + 6, py + 62], fill=(25, 25, 25))
    # drone boat (Saronic Corsair) with wake — sits in the sea band, above
    # the caption bar (the old y put it under the bar / on white, invisible)
    bx, by = x0 + 250, y0 + 132
    draw.polygon([(bx, by), (bx + 84, by), (bx + 72, by + 14), (bx + 10, by + 14)],
                 fill=(235, 235, 235), outline=(40, 40, 40))
    draw.rectangle([bx + 26, by - 12, bx + 52, by], fill=(200, 200, 200))
    draw.line([(bx + 39, by - 18), (bx + 39, by - 12)], fill=(200, 200, 200), width=3)
    for i in range(3):
        draw.arc([bx - 30 - i * 12, by - 4 + i * 4, bx + 10 - i * 12, by + 16 + i * 4],
                 90, 270, fill=(255, 255, 255), width=2)
    caption_bar(draw, x0, y1, x1,
                "ILLUSTRATION: An F-16 goes down near the Strait of Hormuz; a drone boat reaches the pilot first.")


def draw_tunnel_art(draw, x0, y0, x1, y1):
    """Tunnel mouth at night: pointed flame tongues over a burning truck."""
    draw.rectangle([x0, y0, x1, y1], fill=(35, 32, 30))
    draw.pieslice([x0 + 24, y0 + 4, x1 - 24, y1 + 50], 180, 360, fill=(70, 66, 62))
    draw.rectangle([x0 + 24, y0 + (y1 - y0) // 2, x1 - 24, y1], fill=(20, 18, 16))
    # pointed flame tongues rising from the truck, inside the tunnel mouth
    base = y1 - 20
    for (fx, fw, fh, col) in [(150, 34, 26, (240, 120, 20)),
                              (128, 22, 18, (245, 180, 40)),
                              (172, 22, 20, (250, 200, 60)),
                              (150, 14, 14, (255, 230, 120))]:
        draw.polygon([(x0 + fx - fw // 2, base), (x0 + fx, base - fh),
                      (x0 + fx + fw // 2, base)], fill=col)
    # burning truck silhouette under the flames (tall enough to read as a
    # truck above the caption bar, not a thin red strip)
    tx, ty = x0 + 116, y1 - 32
    draw.rectangle([tx, ty, tx + 68, ty + 12], fill=(150, 40, 30))
    draw.rectangle([tx + 70, ty + 2, tx + 84, ty + 12], fill=(90, 90, 95))
    # smoke curling at the top of the mouth
    for i, r in enumerate((8, 11, 13)):
        draw.ellipse([x0 + 220 + i * 14, y0 + 2 + i * 2, x0 + 220 + i * 14 + r * 2,
                      y0 + 2 + i * 2 + r], fill=(150, 150, 150))
    caption_bar(draw, x0, y1, x1, "Jikeng tunnel, Fujian, China")


def draw_forthood_art(draw, x0, y0, x1, y1):
    for i in range(7):
        draw.rectangle([x0, y0 + i * ((y1 - y0) // 7), x1, y0 + (i + 1) * ((y1 - y0) // 7)],
                       fill=(178, 34, 52) if i % 2 == 0 else (255, 255, 255))
    draw.rectangle([x0, y0, x0 + 96, y0 + 34], fill=(28, 44, 90))
    for r in range(2):
        for c in range(5):
            draw.ellipse([x0 + 10 + c * 18, y0 + 8 + r * 14,
                          x0 + 16 + c * 18, y0 + 14 + r * 14], fill=(255, 255, 255))
    caption_bar(draw, x0, y1, x1, "Fort Hood, Texas, USA")


# ---------------------------------------------------------------- world map
CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 80),
                  (-85, 70), (-75, 62), (-70, 45), (-80, 32), (-84, 30),
                  (-90, 21), (-97, 26), (-105, 20), (-115, 28), (-125, 40),
                  (-140, 60), (-158, 58), (-168, 66)],
    "S America": [(-80, 10), (-70, 12), (-60, 5), (-52, 4), (-40, -5),
                  (-35, -10), (-40, -20), (-48, -28), (-58, -35), (-65, -41),
                  (-70, -52), (-73, -40), (-75, -20), (-80, -5), (-80, 10)],
    "Europe": [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 58), (10, 62),
               (18, 70), (30, 70), (40, 68), (45, 60), (40, 50), (30, 46),
               (28, 40), (23, 36), (15, 38), (8, 44), (3, 42), (-2, 37),
               (-10, 36)],
    "Africa": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31),
               (35, 28), (43, 12), (51, 11), (48, -1), (40, -10), (35, -18),
               (32, -26), (20, -35), (15, -30), (12, -18), (9, -1), (9, 4),
               (-8, 5), (-17, 15)],
    "Asia": [(45, 68), (60, 70), (75, 73), (90, 75), (110, 76), (130, 72),
             (160, 70), (178, 66), (170, 60), (158, 52), (142, 45), (140, 38),
             (130, 33), (122, 30), (115, 22), (108, 12), (100, 8), (95, 16),
             (90, 22), (80, 13), (75, 8), (70, 20), (62, 25), (57, 26),
             (50, 29), (48, 30), (44, 39), (40, 42), (42, 46), (45, 55),
             (45, 68)],
    "Australia": [(114, -22), (122, -14), (132, -12), (142, -11), (146, -19),
                  (150, -23), (153, -27), (150, -37), (140, -38), (130, -32),
                  (124, -33), (115, -35), (114, -22)],
}
# (label, lon, lat, label dx, label dy)
MARKERS = [
    ("Strait of Hormuz", 57, 26, 12, -16),
    ("Fort Hood, Texas", -98, 31, 9, -7),
    ("Fujian, China", 118, 26, -40, 9),
    ("Reko Diq, Pakistan", 62, 29, -60, 14),
    ("Banjul, The Gambia", -17, 13, 9, -7),
]


def draw_map(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(226, 238, 248))
    draw.rectangle([x0, y0, x1, y1], outline=BLACK, width=1)

    def proj(lon, lat):
        return (x0 + (lon + 180) / 360.0 * (x1 - x0),
                y0 + (85 - lat) / 140.0 * (y1 - y0))

    for poly in CONTINENTS.values():
        pts = [proj(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=(196, 205, 180), outline=(120, 130, 110))
    for name, lon, lat, dx, dy in MARKERS:
        mx, my = proj(lon, lat)
        draw.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=RED, outline=(255, 255, 255), width=2)
        draw.text((mx + dx, my + dy), name, font=font(SANS_B, 11), fill=DARKRED)


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(img)
    M = 24
    R = W - M
    d.rectangle([M - 6, M - 6, R + 6, H - M + 6], outline=BLACK, width=3)

    # ---- masthead
    y = M + 6
    d.text((M, y), "THE WORLD IN ONE PAGE", font=font(SANS_B, 15), fill=RED)
    w = d.textlength("No. 1  •  PRICE: FREE", font=font(SANS, 13))
    d.text((R - w, y + 2), "No. 1  •  PRICE: FREE", font=font(SANS, 13), fill=GREY)
    y += 22
    d.text((M, y), "SUNDAY 6 DECEMBER 2026", font=font(SERIF, 56), fill=BLACK)
    y += 64
    rule(d, M, y, R, 4)
    y += 8
    d.text((M, y), "All the news that matters, from every corner of the world — in a single page.",
           font=font(SANS, 15), fill=INK)
    w = d.textlength("6 DECEMBER 2026  •  UTC", font=font(SANS_B, 14))
    d.text((R - w, y + 1), "6 DECEMBER 2026  •  UTC", font=font(SANS_B, 14), fill=RED)
    y += 26
    rule(d, M, y, R, 2)

    # ---- lead story (left) + right column
    top = y + 12
    lead_x0, lead_x1 = M, 648
    right_x0 = 664
    ly = top
    ly = kicker(d, lead_x0, ly, "LEAD STORY  —  STRAIT OF HORMUZ")
    d.text((lead_x0, ly), "F-16 DOWN IN THE STRAIT", font=font(SERIF, 38), fill=BLACK)
    ly += 44
    d.text((lead_x0, ly), "PILOT SAVED BY A DRONE BOAT", font=font(SANS_B, 19), fill=RED)
    ly += 30
    art_y0, art_y1 = ly, ly + 172
    draw_lead_art(d, lead_x0, art_y0, lead_x1, art_y1)
    ly = art_y1 + 10
    ly = para(d, (lead_x0, ly),
              "A US Air Force F-16 went down near the Strait of Hormuz on Friday, 4 December. "
              "The pilot ejected over the sea off Oman and was pulled from the water by an "
              "uncrewed drone boat, the Saronic Corsair, before helicopters flew him to safety.",
              font(SERIF_R, 15), lead_x1 - lead_x0, 20)
    ly = para(d, (lead_x0, ly),
              "US officials are investigating whether the jet was hit by friendly fire. Iran "
              "says another American jet shot it down. The pilot is in good condition.",
              font(SERIF_R, 15), lead_x1 - lead_x0, 20)
    ly += 2
    lead_end = source_line(d, lead_x0, ly, "Source: CNN, 6 Dec 2026 — US Central Command, 5 Dec 2026")

    # RIGHT COLUMN card 2: Fort Hood
    ry = top
    ry = kicker(d, right_x0, ry, "UNITED STATES  —  FORT HOOD")
    ry = para(d, (right_x0, ry), "HASAN EXECUTED BY FIRING SQUAD",
              font(SERIF, 23), R - right_x0, 27, BLACK)
    ry += 2
    draw_forthood_art(d, right_x0, ry, R, ry + 44)
    ry += 52
    ry = para(d, (right_x0, ry),
              "Former Army Major Nidal Hasan was executed on Saturday, 5 December, at the Texas "
              "base where he killed 13 people in 2009. Dead at 1:17 p.m. CST — the first US "
              "military execution since 1961.",
              font(SERIF_R, 14), R - right_x0, 18)
    ry = source_line(d, right_x0, ry, "Source: AP / BBC, 6 Dec 2026")
    ry += 10
    rule(d, right_x0, ry, R, 1, RULE)
    ry += 10
    # RIGHT COLUMN card 3: tunnel fire
    ry = kicker(d, right_x0, ry, "CHINA  —  FUJIAN")
    ry = para(d, (right_x0, ry), "26 KILLED IN HIGHWAY TUNNEL FIRE",
              font(SERIF, 23), R - right_x0, 27, BLACK)
    ry += 2
    draw_tunnel_art(d, right_x0, ry, R, ry + 44)
    ry += 52
    ry = para(d, (right_x0, ry),
              "A truck tyre caught fire late on Friday, 4 December, inside the Jikeng tunnel. "
              "Smoke trapped a passenger bus behind it. Twenty-six people died; 10 others were injured.",
              font(SERIF_R, 14), R - right_x0, 18)
    right_end = source_line(d, right_x0, ry, "Source: Jist Feed world desk, 6 Dec 2026")

    # ---- second row: Reko Diq + Gambia
    row2 = max(lead_end, right_end) + 12
    rule(d, M, row2, R, 2)
    row2 += 10
    mid = 512
    cy = row2
    cy = kicker(d, M, cy, "PAKISTAN  —  BALOCHISTAN")
    cy = para(d, (M, cy), "8 WORKERS DEAD IN ATTACK ON REKO DIQ MINE",
              font(SERIF, 22), mid - M - 16, 26, BLACK)
    cy = para(d, (M, cy),
              "Baloch militants stormed a camp at the Reko Diq copper-gold project on Friday night, "
              "4 December. Eight workers died, including one Australian and two South Africans; "
              "all seven attackers were killed.",
              font(SERIF_R, 14), mid - M - 16, 18)
    cy = source_line(d, M, cy, "Source: Jist Feed / Reuters, 6 Dec 2026")
    gy = row2
    gy = kicker(d, mid + 16, gy, "THE GAMBIA  —  ELECTION")
    gy = para(d, (mid + 16, gy), "BARROW LEADS AS GAMBIA COUNTS THE VOTE",
              font(SERIF, 22), R - mid - 16, 26, BLACK)
    gy = para(d, (mid + 16, gy),
              "Gambians voted on Saturday, 5 December, dropping glass marbles into drums. With "
              "18.87% counted by 03:00 GMT today, President Adama Barrow leads with 49.04%; "
              "Ousainou Darboe has 29.81%. The final result is due today.",
              font(SERIF_R, 14), R - mid - 16, 18)
    gy = source_line(d, mid + 16, gy, "Source: The Alkamba Times / Reuters, 6 Dec 2026")
    row2_end = max(cy, gy)

    # ---- world map
    map_y0 = row2_end + 12
    d.text((M, map_y0), "WHERE IT HAPPENED", font=font(SANS_B, 14), fill=RED)
    map_y0 += 16
    map_h = 78
    draw_map(d, M, map_y0, R, map_y0 + map_h)

    # ---- timeline
    tl_y = map_y0 + map_h + 12
    rule(d, M, tl_y, R, 2)
    tl_y += 6
    d.text((M, tl_y), "THE WEEK IN BRIEF  —  ALL TIMES UTC", font=font(SANS_B, 14), fill=RED)
    tl_y += 20
    items = [
        ("1 DEC", "Five tankers hit mines"),
        ("3 DEC", "Clipper Earth flyby"),
        ("4 DEC", "F-16 down; 26 die in fire"),
        ("5 DEC", "Hasan executed"),
        ("6 DEC", "Barrow 49.04%"),
    ]
    x = M
    seg = (R - M) / len(items)
    for date, txt in items:
        d.text((x, tl_y), date, font=font(SANS_B, 13), fill=RED)
        para(d, (x, tl_y + 17), txt, font(SANS, 11), seg - 12, 14)
        x += seg

    # ---- footer
    fy = H - M - 14
    rule(d, M, fy, R, 1, RULE)
    d.text((M, fy + 6),
           "Sources: CNN  •  AP  •  BBC  •  Reuters  •  NASA  •  The Alkamba Times  —  All stories reported on Sunday, 6 December 2026 (UTC).",
           font=font(SANS, 12), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")
    print("lead_end", lead_end, "right_end", right_end, "row2_end", row2_end,
          "timeline_y", tl_y, "footer", fy)


if __name__ == "__main__":
    build()

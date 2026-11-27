#!/usr/bin/env python3
"""Draw the front page of THE WORLD for Friday, 27 November 2026.

A single 1024x1024 newspaper front page summarising the day's world
news, drawn from scratch with Pillow. No network, no external assets.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (17, 17, 17)
RED = (179, 32, 44)
NAVY = (24, 38, 68)
GREY = (90, 86, 76)
LIGHT = (233, 227, 210)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, spacing=6):
    lines = wrap(draw, text, fnt, max_w)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def centre(draw, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def rule(draw, y, x0=40, x1=984, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)
    return y + width


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 20)
    draw.text((x, y), text, font=f, fill=color)
    return y + 26


def headline(draw, x, y, text, max_w, size=30):
    f = font(SERIF_B, size)
    return draw_wrapped(draw, x, y, text, f, max_w, spacing=4)


def body(draw, x, y, text, max_w, size=19):
    f = font(SANS, size)
    return draw_wrapped(draw, x, y, text, f, max_w, fill=(40, 38, 32), spacing=5)


def lead_art(draw, x, y, w, h):
    """Night sky over a Gulf skyline: a drone, a burst, a runway of lights."""
    draw.rectangle([x, y, x + w, y + h], fill=NAVY)
    # stars
    for sx, sy, r in [(60, 18, 2), (180, 34, 2), (300, 14, 3), (430, 28, 2),
                      (560, 16, 2), (700, 30, 3), (840, 18, 2), (900, 40, 2),
                      (120, 52, 2), (500, 48, 2), (640, 52, 2), (780, 12, 2)]:
        draw.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r],
                     fill=(255, 255, 255))
    # skyline
    base = y + h
    for bx, bw, bh in [(0, 70, 46), (80, 46, 66), (136, 90, 38), (236, 52, 74),
                       (298, 110, 50), (418, 48, 84), (476, 84, 42),
                       (570, 60, 68), (640, 96, 46), (746, 52, 78),
                       (808, 90, 40), (908, 36, 60)]:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(10, 16, 30))
        for wy in range(base - bh + 8, base - 6, 14):
            for wx in range(x + bx + 8, x + bx + bw - 6, 16):
                draw.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 205, 90))
    # drone silhouette
    dx, dy = x + 640, y + 26
    draw.ellipse([dx - 34, dy - 6, dx + 34, dy + 6], fill=(220, 220, 220))
    draw.ellipse([dx - 46, dy - 12, dx - 22, dy - 2], fill=(180, 180, 180))
    draw.ellipse([dx + 22, dy - 12, dx + 46, dy - 2], fill=(180, 180, 180))
    draw.rectangle([dx - 4, dy + 6, dx + 4, dy + 16], fill=(220, 220, 220))
    # explosion burst on the left
    cx, cy = x + 190, y + 58
    for i, (ox, oy) in enumerate([(-38, 0), (38, 0), (0, -30), (0, 30),
                                  (-27, -22), (27, -22), (-27, 22), (27, 22)]):
        draw.line([(cx, cy), (cx + ox, cy + oy)], fill=(255, 170, 40),
                  width=5)
    draw.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(255, 210, 90))
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 120, 30))
    # caption tag
    draw.rectangle([x + w - 210, y + h - 30, x + w - 10, y + h - 8],
                   fill=RED)
    tf = font(SANS_B, 16)
    draw.text((x + w - 198, y + h - 28), "KUWAIT  •  27 NOV",
              font=tf, fill=(255, 255, 255))


def story(draw, x, y, w, kicker_text, head, text, head_size=29):
    y = kicker(draw, x, y, kicker_text)
    y = headline(draw, x, y, head, w, size=head_size)
    y = body(draw, x, y + 2, text, w, size=18)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    y = 26
    y = centre(d, y, "THE WORLD", font(SERIF_B, 88))
    y = rule(d, y + 8)
    y = centre(d, y + 6, "FRIDAY, 27 NOVEMBER 2026",
               font(SANS_B, 24))
    y = centre(d, y + 4, "One day's world news in one page",
               font(SERIF, 19), fill=GREY)
    y = rule(d, y + 8, width=3)
    y = rule(d, y + 3, width=1)

    # ---- lead story ----
    y = kicker(d, 40, y + 12, "MIDDLE EAST  —  KUWAIT")
    y = headline(d, 40, y, "Iran drones strike Kuwait; two Italians killed",
                 944, size=46)
    y = body(d, 40, y + 4,
             "Kuwait said it thwarted an Iranian drone attack on a critical "
             "site and diverted civilian flights. Two Italian citizens were "
             "killed and four people were hurt, Kuwait's defence ministry "
             "said, as Iran denied the strike and the region braced for more.",
             944, size=20)
    lead_art(d, 40, y + 8, 944, 100)
    y = y + 8 + 100

    # ---- divider ----
    y = rule(d, y + 10, width=2)

    # ---- two-column grid ----
    col_w = 452
    left_x, right_x = 40, 532
    gy = y + 10

    ly = story(d, left_x, gy, col_w, "GAZA",
               "Israel warns of new Gaza operation",
               "Its defence minister warned of an operation that could "
               "displace a million Palestinians, as strikes killed 10 in "
               "Gaza and Hamas weighed its response.", head_size=25)
    ry = story(d, right_x, gy, col_w, "UNITED STATES",
               "Thanksgiving storm grounds flights",
               "A fierce storm battered the US on Thanksgiving, cancelling "
               "hundreds of flights and cutting power to more than 500,000 "
               "homes. Macy's 100th parade was postponed for the first "
               "time.", head_size=25)
    gy = max(ly, ry) + 10
    gy = rule(d, gy, x0=40, x1=492, width=1, fill=GREY)
    gy = rule(d, gy, x0=532, x1=984, width=1, fill=GREY)
    gy += 8

    ly = story(d, left_x, gy, col_w, "SPORT  —  CHAMPIONS LEAGUE",
               "Lille stun Bayern 2–1",
               "Lille came from behind to hand Bayern Munich their first "
               "defeat of the season, Ueda levelling before a Pavlovic own "
               "goal sealed it.", head_size=25)
    ry = story(d, right_x, gy, col_w, "CHESS  —  WORLD CHAMPIONSHIP",
               "Gukesh, Sindarov still level",
               "Game 3 of the world championship in Geneva ended in a "
               "60-move draw. The 14-game match is tied after three draws.",
               head_size=25)
    gy = max(ly, ry) + 10

    # ---- full-width bottom story ----
    gy = rule(d, gy, width=2)
    gy = story(d, 40, gy + 8, 944, "EUROPE",
               "EU leaders weigh Ukraine aid",
               "EU leaders discussed new financial aid for Ukraine as Trump "
               "pressed Putin to end the war.", head_size=25)

    # ---- footer ----
    rule(d, H - 44, width=2)
    centre(d, H - 36, "THE WORLD  •  FRIDAY, 27 NOVEMBER 2026",
           font(SANS, 16), fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png")


if __name__ == "__main__":
    main()

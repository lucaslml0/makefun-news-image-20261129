#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up Sunday 29 November 2026.

All headlines/facts were verified by web search in this session against
Reuters, AP/NPR, BBC/AFP reporting, Taiwan's Central Election Commission
counts, and Adobe Analytics. Everything is drawn with code; no fetched
images. Output is deterministic: fixed layout, fixed fonts, no timestamps,
no randomness.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (24, 48, 88)
GREY = (90, 86, 76)
RULE = (60, 58, 52)
ACCENT = (196, 148, 44)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


# ---------- small pictograms, drawn with code ----------
def icon_ballot(d, x, y, s):
    # ballot box with a ballot paper
    d.rectangle([x, y + s * 0.35, x + s, y + s * 0.95], outline=NAVY, width=4)
    d.rectangle([x + s * 0.30, y, x + s * 0.70, y + s * 0.55], fill=(255, 255, 255),
                outline=RED, width=3)
    d.line([(x + s * 0.38, y + s * 0.28), (x + s * 0.47, y + s * 0.38),
            (x + s * 0.63, y + s * 0.12)], fill=RED, width=4)
    d.text((x + s * 0.18, y + s * 0.58), "VOTE", font=font(SANS_B, int(s * 0.24)),
           fill=NAVY)


def icon_island(d, x, y, s):
    # Taiwan island shape + ballot check
    pts = [(x + s * 0.55, y + s * 0.05), (x + s * 0.75, y + s * 0.25),
           (x + s * 0.70, y + s * 0.60), (x + s * 0.50, y + s * 0.95),
           (x + s * 0.35, y + s * 0.70), (x + s * 0.30, y + s * 0.30)]
    d.polygon(pts, fill=(70, 130, 90), outline=NAVY)
    d.line([(x + s * 0.05, y + s * 0.75), (x + s * 0.20, y + s * 0.90),
            (x + s * 0.45, y + s * 0.55)], fill=RED, width=5)


def icon_tanker(d, x, y, s):
    d.polygon([(x, y + s * 0.55), (x + s * 0.15, y + s * 0.45),
               (x + s * 0.85, y + s * 0.45), (x + s, y + s * 0.55),
               (x + s * 0.90, y + s * 0.85), (x + s * 0.10, y + s * 0.85)],
              fill=(120, 60, 40), outline=INK)
    d.rectangle([x + s * 0.30, y + s * 0.20, x + s * 0.45, y + s * 0.45],
                fill=NAVY)
    d.rectangle([x + s * 0.55, y + s * 0.28, x + s * 0.68, y + s * 0.45],
                fill=NAVY)
    d.line([(x + s * 0.15, y + s * 0.10), (x + s * 0.15, y + s * 0.45)],
           fill=INK, width=3)
    d.ellipse([x + s * 0.05, y, x + s * 0.28, y + s * 0.20], fill=RED)


def icon_plane(d, x, y, s):
    d.polygon([(x + s * 0.05, y + s * 0.55), (x + s * 0.55, y + s * 0.35),
               (x + s * 0.95, y + s * 0.15), (x + s * 0.80, y + s * 0.45),
               (x + s * 0.60, y + s * 0.60), (x + s * 0.45, y + s * 0.95),
               (x + s * 0.35, y + s * 0.60), (x + s * 0.15, y + s * 0.75)],
              fill=NAVY)
    d.ellipse([x + s * 0.55, y + s * 0.72, x + s * 0.75, y + s * 0.88],
              fill=RED)


def icon_school(d, x, y, s):
    d.polygon([(x + s * 0.50, y + s * 0.05), (x + s * 0.95, y + s * 0.35),
               (x + s * 0.05, y + s * 0.35)], fill=RED)
    d.rectangle([x + s * 0.10, y + s * 0.35, x + s * 0.90, y + s * 0.90],
                fill=(235, 220, 180), outline=INK, width=3)
    d.rectangle([x + s * 0.40, y + s * 0.55, x + s * 0.60, y + s * 0.90],
                fill=NAVY)
    d.rectangle([x + s * 0.18, y + s * 0.45, x + s * 0.32, y + s * 0.60],
                fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x + s * 0.68, y + s * 0.45, x + s * 0.82, y + s * 0.60],
                fill=(255, 255, 255), outline=INK, width=2)


def icon_drone(d, x, y, s):
    d.ellipse([x + s * 0.35, y + s * 0.35, x + s * 0.65, y + s * 0.65],
              fill=INK)
    d.line([(x + s * 0.50, y + s * 0.50), (x + s * 0.08, y + s * 0.15)],
           fill=INK, width=3)
    d.line([(x + s * 0.50, y + s * 0.50), (x + s * 0.92, y + s * 0.15)],
           fill=INK, width=3)
    d.line([(x + s * 0.50, y + s * 0.50), (x + s * 0.08, y + s * 0.85)],
           fill=INK, width=3)
    d.line([(x + s * 0.50, y + s * 0.50), (x + s * 0.92, y + s * 0.85)],
           fill=INK, width=3)
    for cx, cy in [(0.08, 0.15), (0.92, 0.15), (0.08, 0.85), (0.92, 0.85)]:
        d.ellipse([x + s * cx - 7, y + s * cy - 7, x + s * cx + 7, y + s * cy + 7],
                  outline=RED, width=3)


def icon_cross(d, x, y, s):
    d.rectangle([x + s * 0.05, y + s * 0.05, x + s * 0.95, y + s * 0.95],
                fill=(255, 255, 255), outline=NAVY, width=3)
    d.rectangle([x + s * 0.40, y + s * 0.18, x + s * 0.60, y + s * 0.82],
                fill=RED)
    d.rectangle([x + s * 0.18, y + s * 0.40, x + s * 0.82, y + s * 0.60],
                fill=RED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 30  # margin
    # frame
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=4)
    d.rectangle([16, 16, W - 17, H - 17], outline=RULE, width=1)

    # ---- masthead ----
    title = "THE WORLD TODAY"
    f_title = font(SERIF_B, 62)
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 26), title, font=f_title, fill=INK)
    d.text((M, 96), "ONE DAY'S WORLD NEWS — IN ONE IMAGE",
           font=font(SANS_B, 15), fill=GREY)
    d.text((W - M - d.textlength("SUNDAY EDITION", font=font(SANS_B, 15)),
            96), "SUNDAY EDITION", font=font(SANS_B, 15), fill=GREY)
    hline(d, M, W - M, 122, 3)

    # ---- date band ----
    d.rectangle([M, 132, W - M, 176], fill=RED)
    date_txt = "SUNDAY  ·  29 NOVEMBER 2026"
    f_date = font(SERIF_B, 30)
    dw = d.textlength(date_txt, font=f_date)
    d.text(((W - dw) / 2, 140), date_txt, font=f_date, fill=(255, 255, 255))
    f_sub = font(SANS_I, 16)
    sub = "Seven stories from one day — as reported around the world"
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 184), sub, font=f_sub, fill=GREY)

    # ---- lead story: Spain votes ----
    y0 = 216
    hline(d, M, W - M, y0, 2)
    f_kick = font(SANS_B, 16)
    d.text((M, y0 + 10), "LEAD  •  EUROPE", font=f_kick, fill=RED)
    f_lead = font(SERIF_B, 40)
    lead_head = ["SPAIN VOTES IN", "SNAP ELECTION"]
    yy = y0 + 34
    for ln in lead_head:
        d.text((M, yy), ln, font=f_lead, fill=INK)
        yy += 46
    f_body = font(SANS, 16)
    lead_cap = ("Spaniards vote today in a snap general election called by Prime "
                "Minister Pedro Sanchez. Polls open 09:00-20:00 CET; 38.7 million "
                "voters choose 350 seats in Congress, 176 for a majority. "
                "Polls favour the right.")
    lines = wrap(d, lead_cap, f_body, 600)
    text_block(d, M, yy + 4, lines, f_body, INK, 22)
    # ballot illustration, right side
    d.rectangle([648, y0 + 10, 994, y0 + 196], fill=(255, 255, 255),
                outline=NAVY, width=3)
    icon_ballot(d, 720, y0 + 22, 110)
    d.text((700, y0 + 162), "MADRID  •  POLLS CLOSE 20:00 CET",
           font=font(SANS_B, 13), fill=NAVY)
    hline(d, M, W - M, y0 + 212, 2)

    # ---- grid of six stories ----
    stories = [
        ("TAIWAN  •  ASIA", "KMT takes 11 of 22 posts;",
         "voters back nuclear power",
         "The opposition Kuomintang won 11 mayor and county posts to the "
         "ruling DPP's 10. A referendum to revive nuclear power passed "
         "with 62% — 7.43m yes to 4.56m no.", icon_island),
        ("STRAIT OF HORMUZ  •  MIDDLE EAST", "Iran says two more tankers",
         "hit mines near Khasab",
         "The Revolutionary Guards say two oil tankers exploded and caught "
         "fire after striking mines. The US calls Iran's account a "
         "fabrication; the strait stays tense.", icon_tanker),
        ("MYANMAR  •  ASIA", "Airstrikes kill about 60",
         "in three days",
         "Military jets hit a wedding in Moe Bye — 21 dead, five of them "
         "children — a school in Magway and a market in Rakhine, "
         "rescuers and witnesses say.", icon_plane),
        ("AFGHANISTAN  •  ASIA", "School blast kills 10,",
         "wounds 110",
         "An explosion at a mining-explosives depot beside a school in "
         "Asadabad, Kunar, killed 10 people and wounded 110 more, "
         "most of them children.", icon_school),
        ("KUWAIT  •  MIDDLE EAST", "Drone attack kills two",
         "Italian technicians",
         "Antonio Saccoccio, 65, and Emanuele Lo Russo, 36, died when "
         "debris from intercepted drones hit a military site. A Kuwaiti "
         "and a Pakistani were wounded.", icon_drone),
        ("GAZA  •  MIDDLE EAST", "Funerals for two MSF staff",
         "killed at a clinic",
         "Mourners gathered in Gaza City for two Medecins Sans Frontieres "
         "watchmen killed outside a clinic on Friday night. MSF staff "
         "killed in Gaza now number 17.", icon_cross),
    ]
    gx0, gy0 = M, 446
    cw, ch = 472, 140
    gapx, gapy = 20, 10
    f_skick = font(SANS_B, 13)
    f_shead = font(SERIF_B, 21)
    f_sbody = font(SANS, 13)
    for i, (kick, h1, h2, cap, icon) in enumerate(stories):
        col, row = i % 2, i // 2
        x = gx0 + col * (cw + gapx)
        y = gy0 + row * (ch + gapy)
        d.rectangle([x, y, x + cw, y + ch], fill=(255, 255, 255),
                    outline=RULE, width=1)
        d.line([(x, y), (x + 5, y), (x + 5, y + ch)], fill=RED, width=5)
        icon(d, x + 16, y + 14, 62)
        tx = x + 92
        d.text((tx, y + 8), kick, font=f_skick, fill=RED)
        d.text((tx, y + 28), h1, font=f_shead, fill=INK)
        d.text((tx, y + 54), h2, font=f_shead, fill=INK)
        lines = wrap(d, cap, f_sbody, cw - 104)
        text_block(d, tx, y + 82, lines[:3], f_sbody, INK, 17)

    # ---- ticker strip ----
    ty = 896
    d.rectangle([M, ty, W - M, ty + 54], fill=NAVY)
    f_tick = font(SANS_B, 15)
    d.text((M + 14, ty + 6), "ALSO TODAY", font=f_tick, fill=ACCENT)
    tick1 = ("BLACK FRIDAY: US online spend hits a record $13.1bn, up 11%  •  "
             "MACY'S 100th Thanksgiving parade steps off")
    tick2 = ("DAVIS CUP: Spain beat Britain 2-0 to reach the final  •  FRANCE: 44,500 march, "
             "turnout down sharply")
    d.text((M + 14, ty + 25), tick1, font=font(SANS, 13), fill=(255, 255, 255))
    d.text((M + 14, ty + 41), tick2, font=font(SANS, 13), fill=(255, 255, 255))

    # ---- footer ----
    fy = 960
    hline(d, M, W - M, fy, 2)
    f_foot = font(SANS, 13)
    foot = ("All stories as reported on 29 November 2026. Sources: Reuters, AP, BBC, AFP, "
            "Taiwan Central Election Commission, Adobe Analytics.")
    d.text((M, fy + 10), foot, font=f_foot, fill=GREY)
    d.text((M, fy + 30), "Drawn entirely with code — no photographs. Every figure checked against "
           "the reporting of the day.", font=f_foot, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()

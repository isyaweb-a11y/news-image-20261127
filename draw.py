#!/usr/bin/env python3
"""Render the 27 November 2026 world-news front page (1024x1024 PNG).

Three verified leads, each with real figures and sources:
  1. Duterte ICC trial opens Monday 30 Nov 2026 (ICC, Reuters, Amnesty).
  2. New Zealand final election count: 65-65 deadlock, Opportunity holds balance
     (NZ Electoral Commission, Reuters/AP).
  3. Two Italians killed in an Iranian drone strike in Kuwait (Reuters, 26 Nov).
Drawn with Pillow at build time only; main.py never imports this file.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 231)
INK = (26, 26, 26)
RED = (178, 28, 28)
NAVY = (30, 58, 95)
GOLD = (176, 138, 20)
GREY = (110, 108, 100)
LIGHT = (232, 226, 214)
BLUE2 = (58, 96, 140)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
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


def draw_justice(draw, x, y, w, h):
    """Scales of justice, drawn from primitives."""
    cx = x + w // 2
    top = y + 18
    base_y = y + h - 26
    # pillar and base
    draw.rectangle([cx - 7, top + 26, cx + 7, base_y - 14], fill=NAVY)
    draw.polygon([(cx - 52, base_y - 14), (cx + 52, base_y - 14),
                  (cx + 38, base_y), (cx - 38, base_y)], fill=NAVY)
    draw.rectangle([cx - 12, top + 14, cx + 12, top + 30], fill=NAVY)
    # beam
    draw.rectangle([x + 18, top + 26, x + w - 18, top + 34], fill=NAVY)
    draw.ellipse([cx - 9, top + 6, cx + 9, top + 24], fill=RED)
    # chains and pans
    for side in (-1, 1):
        px = cx + side * (w // 2 - 34)
        draw.line([px, top + 34, px - 26, base_y - 62], fill=NAVY, width=3)
        draw.line([px, top + 34, px + 26, base_y - 62], fill=NAVY, width=3)
        draw.line([px, top + 34, px, base_y - 62], fill=NAVY, width=3)
        draw.polygon([(px - 34, base_y - 62), (px + 34, base_y - 62),
                      (px, base_y - 34)], fill=GOLD)


def draw_seats(draw, x, y, w, h):
    """Stacked seat bar: 65 / 58 / 7 of 130 seats, majority line at 66."""
    bar_y = y + 44
    bar_h = 52
    total = 130
    segs = [(65, NAVY, "65"), (58, RED, "58"), (7, GOLD, "7")]
    bx = x
    for n, col, lab in segs:
        sw = int(round(w * n / total))
        draw.rectangle([bx, bar_y, bx + sw - 2, bar_y + bar_h], fill=col)
        # the 7-seat segment is too narrow for an in-bar label
        if sw >= 40:
            draw.text((bx + sw // 2, bar_y + bar_h // 2), lab,
                      font=font(SANS_B, 30), fill=(255, 255, 255), anchor="mm")
        bx += sw
    # majority marker at 66/130
    mx = x + int(round(w * 66 / total))
    for yy in range(bar_y - 12, bar_y + bar_h + 12, 8):
        draw.line([mx, yy, mx, yy + 5], fill=INK, width=3)
    draw.text((mx, bar_y - 22), "66 needed", font=font(SANS_B, 20),
              fill=INK, anchor="mb")
    # legend: two short labels that cannot collide
    draw.text((x, bar_y + bar_h + 12), "RIGHT 65", font=font(SANS_B, 18),
              fill=NAVY)
    draw.text((x + w, bar_y + bar_h + 12), "LEFT 58 · OPP 7",
              font=font(SANS_B, 18), fill=RED, anchor="ra")


def draw_radar(draw, x, y, w, h):
    """Radar rings with a small drone silhouette."""
    cx, cy = x + w // 2, y + h // 2
    for r, col in ((96, (200, 210, 220)), (70, (170, 188, 204)),
                   (44, (140, 164, 184))):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=4)
    draw.line([cx - 100, cy, cx + 100, cy], fill=(200, 210, 220), width=3)
    draw.line([cx, cy - 100, cx, cy + 100], fill=(200, 210, 220), width=3)
    # drone: body + 4 rotors
    draw.ellipse([cx - 34, cy - 14, cx + 34, cy + 14], fill=NAVY)
    draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
    for dx, dy in ((-52, -30), (52, -30), (-52, 30), (52, 30)):
        draw.line([cx + dx * 0.55, cy + dy * 0.55, cx + dx, cy + dy],
                  fill=NAVY, width=5)
        draw.ellipse([cx + dx - 15, cy + dy - 6, cx + dx + 15, cy + dy + 6],
                     outline=NAVY, width=4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 40  # margin
    # --- masthead ---
    d.rectangle([M, 26, W - M, 32], fill=RED)
    d.text((W // 2, 84), "THE WORLD IN ONE IMAGE",
           font=font(SERIF_B, 58), fill=INK, anchor="mm")
    d.text((W // 2, 132), "F R I D A Y ,  2 7  N O V E M B E R  2 0 2 6",
           font=font(SANS_B, 25), fill=RED, anchor="mm")
    d.rectangle([M, 154, W - M, 158], fill=INK)

    tx = 380          # text column x
    tw = W - M - tx   # text width
    iw = 300          # illustration width

    # --- story 1: Duterte ---
    y0 = 182
    d.rectangle([M, y0, M + iw, y0 + 250], outline=NAVY, width=3)
    draw_justice(d, M, y0, iw, 250)
    d.text((tx, y0 + 4), "THE HAGUE  ·  MONDAY", font=font(SANS_B, 22), fill=RED)
    h1 = wrap(d, "Duterte to face ICC trial", font(SERIF_B, 48), tw)
    for i, line in enumerate(h1):
        d.text((tx, y0 + 36 + i * 54), line, font=font(SERIF_B, 48), fill=INK)
    body1 = ("Trial opens 30 Nov on 3 counts of crimes against humanity, "
             "2011–2019. First former Asian leader before the court; "
             "500+ victims join.")
    yy = y0 + 36 + len(h1) * 54 + 8
    for line in wrap(d, body1, font(SANS, 24), tw):
        d.text((tx, yy), line, font=font(SANS, 24), fill=INK)
        yy += 30
    d.line([M, 452, W - M, 452], fill=GREY, width=2)

    # --- story 2: New Zealand ---
    y0 = 474
    d.text((tx, y0 + 4), "WELLINGTON  ·  FINAL COUNT", font=font(SANS_B, 22),
           fill=RED)
    h2 = wrap(d, "New Zealand deadlocked 65–65", font(SERIF_B, 44), tw)
    for i, line in enumerate(h2):
        d.text((tx, y0 + 36 + i * 50), line, font=font(SERIF_B, 44), fill=INK)
    body2 = ("One seat short of a 66 majority in the 130-seat Parliament. "
             "Opportunity's 7 MPs hold the balance of power.")
    yy = y0 + 36 + len(h2) * 50 + 8
    for line in wrap(d, body2, font(SANS, 24), tw):
        d.text((tx, yy), line, font=font(SANS, 24), fill=INK)
        yy += 30
    draw_seats(d, M, y0 + 8, iw, 200)
    d.line([M, 692, W - M, 692], fill=GREY, width=2)

    # --- story 3: Kuwait ---
    y0 = 714
    d.rectangle([M, y0, M + iw, y0 + 218], outline=NAVY, width=3)
    draw_radar(d, M, y0, iw, 218)
    d.text((tx, y0 + 4), "KUWAIT  ·  THURSDAY", font=font(SANS_B, 22), fill=RED)
    h3 = wrap(d, "Two Italians killed in Kuwait drone strike",
              font(SERIF_B, 40), tw)
    for i, line in enumerate(h3):
        d.text((tx, y0 + 36 + i * 46), line, font=font(SERIF_B, 40), fill=INK)
    body3 = ("An Iranian drone hit a facility in Kuwait. The victims were "
             "technicians for Rheinmetall's Italian unit; Rome condemns "
             "the attack.")
    yy = y0 + 36 + len(h3) * 46 + 8
    for line in wrap(d, body3, font(SANS, 24), tw):
        d.text((tx, yy), line, font=font(SANS, 24), fill=INK)
        yy += 30

    # --- footer ---
    d.rectangle([M, 962, W - M, 966], fill=INK)
    d.text((W // 2, 984), "Sources: ICC · Reuters · New Zealand Electoral Commission",
           font=font(SANS, 19), fill=GREY, anchor="mm")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

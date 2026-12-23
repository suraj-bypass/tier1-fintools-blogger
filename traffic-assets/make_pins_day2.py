#!/usr/bin/env python3
"""Day-2 Pinterest pins 6-10, 1000x1500 PNG, same FinTools Hub theme as Day 1."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pins")
os.makedirs(OUT, exist_ok=True)

NAVY = (15, 23, 42); NAVY2 = (30, 41, 59); BLUE = (37, 99, 235)
EMERALD = (16, 185, 129); EMERALD_D = (5, 150, 105)
WHITE = (255, 255, 255); MUTED = (203, 213, 225); GOLD = (251, 191, 36)
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)

def wrap(draw, text, fnt, max_w):
    words = text.split(); lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def draw_pin(fname, hook_lines, highlight, big_number, big_label, footer, url):
    W, H = 1000, 1500
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 14], fill=EMERALD)
    d.polygon([(W, 1180), (W, H), (620, H)], fill=NAVY2)
    pill = "  FINTOOLS HUB  •  FREE CALCULATOR  "
    pf = font(34); pw = d.textlength(pill, font=pf)
    d.rounded_rectangle([(W-pw)/2 - 18, 64, (W+pw)/2 + 18, 126], radius=31, fill=BLUE)
    d.text(((W-pw)/2, 78), pill, font=pf, fill=WHITE)
    y = 190; hf = font(88)
    for line in hook_lines:
        lw = d.textlength(line, font=hf); x = (W - lw) / 2
        if highlight and highlight in line:
            pre, rest = line.split(highlight, 1)
            d.text((x, y), pre, font=hf, fill=WHITE); x += d.textlength(pre, font=hf)
            d.text((x, y), highlight, font=hf, fill=EMERALD); x += d.textlength(highlight, font=hf)
            d.text((x, y), rest, font=hf, fill=WHITE)
        else:
            d.text((x, y), line, font=hf, fill=WHITE)
        y += 108
    d.rectangle([(W-120)/2, y + 18, (W+120)/2, y + 26], fill=GOLD)
    cy = y + 70
    d.rounded_rectangle([80, cy, W-80, cy + 330], radius=28, fill=WHITE)
    nf = font(132); nw = d.textlength(big_number, font=nf)
    d.text(((W-nw)/2, cy + 42), big_number, font=nf, fill=EMERALD_D)
    lf = font(40); lw = d.textlength(big_label, font=lf)
    d.text(((W-lw)/2, cy + 220), big_label, font=lf, fill=NAVY2)
    fy = H - 260
    d.rectangle([0, fy, W, H], fill=BLUE)
    ff = font(44); flines = wrap(d, footer, ff, W - 120); yy = fy + 36
    for ln in flines:
        lw = d.textlength(ln, font=ff)
        d.text(((W-lw)/2, yy), ln, font=ff, fill=WHITE); yy += 58
    uf = font(34, bold=False); uw = d.textlength(url, font=uf)
    d.text(((W-uw)/2, H - 62), url, font=uf, fill=MUTED)
    img.save(os.path.join(OUT, fname), "PNG")
    print(fname, img.size)

PINS = [
    ("pin-6-paycheck-tax.png",
     ["Your $75,000 Salary", "Isn't $75,000 —", "See Your Real", "Take-Home Pay"],
     "$75,000", "$2,243", "net per paycheck  •  bi-weekly",
     "Free US Paycheck & Take-Home Tax Calculator",
     "finmetrictools.blogspot.com"),
    ("pin-7-credit-card-payoff.png",
     ["Debt-Free in", "29 Months?", "The Avalanche Method", "Saves $2,588"],
     "$2,588", "29 months", "to debt freedom  •  vs minimums only",
     "Free Credit Card Payoff & Debt Avalanche Calculator",
     "finmetrictools.blogspot.com"),
    ("pin-8-car-loan-vs-lease.png",
     ["$35,000 Car:", "Buy or Lease?", "5-Year Cost Differs", "by $3,355"],
     "$3,355", "$3,355", "5-year cash gap  •  but buying keeps equity",
     "Free Car Loan vs Lease Cost Calculator",
     "finmetrictools.blogspot.com"),
    ("pin-9-401k-retirement.png",
     ["$80K Salary + 10%", "+ Employer Match =", "$1,704,578", "at Age 65"],
     "$1,704,578", "$1,704,578", "projected balance  •  4% rule: $5,682/mo",
     "Free 401(k) Retirement & Employer Match Calculator",
     "finmetrictools.blogspot.com"),
    ("pin-10-emergency-fund.png",
     ["How Many Months", "Could You Survive", "Without a", "Paycheck?"],
     "1.7 months", "1.7 months", "your runway today  •  goal: 6 months",
     "Free Emergency Fund & Financial Runway Calculator",
     "finmetrictools.blogspot.com"),
]

for p in PINS:
    draw_pin(*p)
print("done")

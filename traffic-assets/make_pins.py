#!/usr/bin/env python3
"""Generate 5 Pinterest pins, 1000x1500 PNG, navy/white/emerald FinTools Hub theme.
Exact hook text is rendered with PIL (no AI text hallucination)."""
import os, textwrap
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pins")
os.makedirs(OUT, exist_ok=True)

NAVY = (15, 23, 42)
NAVY2 = (30, 41, 59)
BLUE = (37, 99, 235)
EMERALD = (16, 185, 129)
EMERALD_D = (5, 150, 105)
WHITE = (255, 255, 255)
MUTED = (203, 213, 225)
GOLD = (251, 191, 36)

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_pin(fname, kicker, hook_lines, highlight, big_number, big_label, footer, url):
    W, H = 1000, 1500
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    # emerald top strip
    d.rectangle([0, 0, W, 14], fill=EMERALD)
    # subtle diagonal accent blocks (bottom-right)
    d.polygon([(W, 1180), (W, H), (620, H)], fill=NAVY2)
    # kicker pill
    pill = "  FINTOOLS HUB  •  FREE CALCULATOR  "
    pf = font(34)
    pw = d.textlength(pill, font=pf)
    d.rounded_rectangle([ (W-pw)/2 - 18, 64, (W+pw)/2 + 18, 64 + 62 ], radius=31, fill=BLUE)
    d.text(((W-pw)/2, 78), pill, font=pf, fill=WHITE)
    # hook lines (highlight word rendered in emerald)
    y = 190
    hf = font(88)
    for line in hook_lines:
        lw = d.textlength(line, font=hf)
        x = (W - lw) / 2
        if highlight and highlight in line:
            pre, rest = line.split(highlight, 1)
            d.text((x, y), pre, font=hf, fill=WHITE)
            x += d.textlength(pre, font=hf)
            d.text((x, y), highlight, font=hf, fill=EMERALD)
            x += d.textlength(highlight, font=hf)
            d.text((x, y), rest, font=hf, fill=WHITE)
        else:
            d.text((x, y), line, font=hf, fill=WHITE)
        y += 108
    # gold divider
    d.rectangle([(W-120)/2, y + 18, (W+120)/2, y + 26], fill=GOLD)
    # big number card
    cy = y + 70
    d.rounded_rectangle([80, cy, W-80, cy + 330], radius=28, fill=WHITE)
    nf = font(132)
    nw = d.textlength(big_number, font=nf)
    d.text(((W-nw)/2, cy + 42), big_number, font=nf, fill=EMERALD_D)
    lf = font(40)
    lw = d.textlength(big_label, font=lf)
    d.text(((W-lw)/2, cy + 220), big_label, font=lf, fill=NAVY2)
    # footer strip
    fy = H - 260
    d.rectangle([0, fy, W, H], fill=BLUE)
    ff = font(44)
    flines = wrap(d, footer, ff, W - 120)
    yy = fy + 36
    for ln in flines:
        lw = d.textlength(ln, font=ff)
        d.text(((W-lw)/2, yy), ln, font=ff, fill=WHITE)
        yy += 58
    uf = font(34, bold=False)
    uw = d.textlength(url, font=uf)
    d.text(((W-uw)/2, H - 62), url, font=uf, fill=MUTED)
    img.save(os.path.join(OUT, fname), "PNG")
    print(fname, img.size)

PINS = [
    ("pin-1-freelance-rate.png", "FREELANCE RATES  •  USA",
     ["Want $80,000/Year", "Freelancing?", "You Must Charge", "$70/Hr (Not $40!)"],
     "$70/Hr", "$70/hr", "your real freelance rate",
     "Free US Freelance Rate Calculator — FinTools Hub",
     "finmetrictools.blogspot.com"),
    ("pin-2-mortgage-truth.png", "MORTGAGE TRUTH  •  USD / GBP / CAD / AUD",
     ["A $300K Home", "at 6.5% Costs", "$1,896/Mo —", "See Total Interest", "Paid"],
     "$1,896/Mo", "$1,896/mo", "monthly payment  •  30 years",
     "Free Mortgage & Loan Calculator (USD/GBP/CAD/AUD)",
     "finmetrictools.blogspot.com"),
    ("pin-3-subscription-leak.png", "SUBSCRIPTION AUDIT  •  30 SECONDS",
     ["How Much Are", "Your Hidden", "Subscriptions Costing", "You Over 5 Years?"],
     "$2,248", "$2,248", "5-year cost of $37.47/mo in subscriptions",
     "Free 30-Second Subscription Cost Auditor",
     "finmetrictools.blogspot.com"),
    ("pin-4-compound-wealth.png", "COMPOUND INTEREST  •  WITH INFLATION",
     ["$10,000 + $200/Mo", "at 7% =", "$54,713", "in 10 Years"],
     "$54,713", "$54,713", "future value  •  year-by-year table",
     "Free Compound Interest & Inflation Calculator",
     "finmetrictools.blogspot.com"),
    ("pin-5-creator-rpm.png", "CREATOR INCOME  •  YOUTUBE / BLOG / TIKTOK",
     ["100K YouTube Views", "in Finance =", "$1,332/Mo?", "Check Your Niche RPM"],
     "$1,332/Mo", "$1,332/mo", "finance niche  •  60% Tier-1 traffic",
     "Free Creator Ad Revenue Estimator",
     "finmetrictools.blogspot.com"),
]

for p in PINS:
    draw_pin(*p)
print("done")

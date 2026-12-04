#!/usr/bin/env python3
"""Build The Daily Ledger front page for 4 December 2026 (news-image-20261204).
All text is typeset with PIL from verified headlines only; the hero art is a
text-free generated woodcut illustration (Kyiv mall strike, dignified, no gore).
Verified headlines (multi-source, 4 Dec 2026):
 1. Russia strikes Kyiv shopping mall — third straight day of attacks, four killed.
 2. India's Rajya Sabha passes women's reservation and delimitation bills, 177-65.
 3. Nvidia chief Jensen Huang admits computers with Nvidia chips are being
    smuggled to China, Senate Banking Committee grilling.
 Backup: Eisenkot on cusp of new Israel government (Japan Times)."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
MARGIN = 34
PAPER = (242, 234, 216)      # aged cream
INK = (22, 18, 16)           # near-black
RED = (139, 22, 22)          # deep red
GOLD = (176, 141, 58)
GOLD_LT = (214, 178, 94)

SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SERIF_IT = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def draw_center(draw, y, text, fnt, fill, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(draw, x, y, text, fnt, fill, max_w, leading=None):
    lh = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# --- outer frame ---
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
d.rectangle([18, 18, W - 19, H - 19], outline=GOLD, width=1)

y = 30
# top line: vol / price
f_small = font(SERIF, 17)
d.text((MARGIN, y), "VOL. CXXXV — No. 338", font=f_small, fill=INK)
t = "PRICE: ONE DAY'S NEWS"
d.text((W - MARGIN - d.textlength(t, font=f_small), y), t, font=f_small, fill=INK)
y += 26
d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=1)
y += 8

# --- masthead ---
f_mast = font(SERIF_BLACK, 84)
draw_center(d, y, "THE DAILY LEDGER", f_mast, INK)
y += 92
d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=2)
y += 4
d.line([(MARGIN, y), (W - MARGIN, y)], fill=GOLD, width=1)
y += 10

# --- date band (deep red, gold text, unmissable) ---
band_h = 48
d.rectangle([MARGIN, y, W - MARGIN, y + band_h], fill=RED)
f_date = font(SERIF_BOLD, 32)
draw_center(d, y + 8, "FRIDAY,  4  DECEMBER  2026", f_date, (245, 222, 170))
y += band_h + 8

# --- main headline ---
f_head = font(SERIF_BLACK, 74)
draw_center(d, y, "KYIV MALL HIT", f_head, INK)
y += 82
f_deck = font(SERIF_BOLD, 27)
y = draw_wrapped(d, MARGIN + 8, y,
                 "Russia Strikes Kyiv Shopping Mall — Third Straight Day of Attacks; Four Killed",
                 f_deck, INK, W - 2 * MARGIN - 16, leading=33)
y += 6
d.line([(MARGIN, y), (W - MARGIN, y)], fill=GOLD, width=2)
y += 6

# --- hero image ---
hero = Image.open(os.path.join(HERE, "..",
    "media-generation-news-image-20261204-hero-0-d0431b57-d256-4e14-80a0-1f9b15fac384.png")).convert("RGB")
print("hero size:", hero.size)
tw, th = W - 2 * MARGIN, 300
src_ratio = hero.width / hero.height
tgt_ratio = tw / th
if src_ratio > tgt_ratio:
    nw = int(hero.height * tgt_ratio)
    x0 = (hero.width - nw) // 2
    hero = hero.crop((x0, 0, x0 + nw, hero.height))
else:
    nh = int(hero.width / tgt_ratio)
    y0 = (hero.height - nh) // 2
    hero = hero.crop((0, y0, hero.width, y0 + nh))
hero = hero.resize((tw, th), Image.LANCZOS)
img.paste(hero, (MARGIN, y))
d.rectangle([MARGIN, y, MARGIN + tw - 1, y + th - 1], outline=INK, width=2)
y += th + 8

# caption
f_cap = font(SERIF_IT, 17)
y = draw_wrapped(d, MARGIN + 4, y,
                 "Smoke rises over a Kyiv shopping mall after a Russian strike, the third straight day of attacks on the capital. Four people were killed.",
                 f_cap, (60, 50, 45), W - 2 * MARGIN - 8, leading=21)
y += 4
d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=1)
y += 8

# --- two columns ---
col_w = (W - 2 * MARGIN - 24) // 2
x_left = MARGIN
x_right = MARGIN + col_w + 24
col_top = y
f_sub = font(SERIF_BOLD, 25)
f_body = font(SERIF, 19)

y1 = draw_wrapped(d, x_left, y, "INDIA PASSES WOMEN'S RESERVATION BILL", f_sub, INK, col_w, leading=30)
y1 += 4
y1 = draw_wrapped(d, x_left, y1,
                  "The Rajya Sabha passes the women's reservation and delimitation bills, 177 votes to 65.",
                  f_body, INK, col_w, leading=24)

y2 = draw_wrapped(d, x_right, y, "NVIDIA CHIPS SMUGGLED TO CHINA", f_sub, INK, col_w, leading=30)
y2 += 4
y2 = draw_wrapped(d, x_right, y2,
                  "Chief Jensen Huang admits computers with Nvidia chips are being smuggled to China, under grilling at the Senate Banking Committee.",
                  f_body, INK, col_w, leading=24)

y = max(y1, y2)
d.line([(MARGIN + col_w + 12, col_top), (MARGIN + col_w + 12, y)], fill=GOLD, width=1)
y += 8
d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=1)
y += 8

# --- also today strip ---
f_also = font(SANS_BOLD, 17)
d.text((MARGIN, y), "ALSO TODAY", font=f_also, fill=RED)
y += 24
f_also_body = font(SERIF, 19)
y = draw_wrapped(d, MARGIN, y,
                 "Eisenkot on the cusp of a new government in Israel.",
                 f_also_body, INK, W - 2 * MARGIN, leading=24)
y += 8
d.line([(MARGIN, y), (W - MARGIN, y)], fill=GOLD, width=1)
y += 8
f_foot = font(SERIF, 16)
draw_center(d, y, "THE DAILY LEDGER  •  WORLD NEWS IN ONE PAGE  •  4 DECEMBER 2026", f_foot, (90, 75, 60))

print("final content bottom y:", y)
out = os.path.join(HERE, "news.png")
img.save(out, optimize=True)
print("saved", out, os.path.getsize(out), "bytes")

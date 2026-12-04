#!/usr/bin/env python3
"""Typeset The Daily Ledger front page for Friday 4 December 2026.

Everything on the page comes from the verified headlines listed in HEADLINES
below (multi-source verified for 4 Dec 2026; no other news wording is used).
The hero woodcut is a text-free generated illustration of the lead story.
Run: python3 build_frontpage.py  ->  writes news.png (1024x1024, < 1 MiB).
"""
import os

from PIL import Image, ImageDraw, ImageFont, ImageOps

BASE = os.path.dirname(os.path.abspath(__file__))
HERO_PATH = os.path.join(
    BASE, "..",
    "media-generation-news-image-20261204-hero-0-d0431b57-d256-4e14-80a0-1f9b15fac384.png",
)

PAGE = 1024
EDGE = 34
COLOURS = {
    "paper": (242, 234, 216),
    "ink": (22, 18, 16),
    "red": (139, 22, 22),
    "gold": (176, 141, 58),
    "caption": (60, 50, 45),
    "foot": (90, 75, 60),
    "band_text": (245, 222, 170),
}
FONT_DIR = "/usr/share/fonts/truetype/noto"
FONTS = {
    "mast": ("NotoSerifDisplay-Black.ttf", 84),
    "date": ("NotoSerifDisplay-Bold.ttf", 32),
    "lead": ("NotoSerifDisplay-Black.ttf", 74),
    "deck": ("NotoSerifDisplay-Bold.ttf", 27),
    "sub": ("NotoSerifDisplay-Bold.ttf", 25),
    "body": ("NotoSerif-Regular.ttf", 19),
    "cap": ("NotoSerif-Italic.ttf", 17),
    "small": ("NotoSerif-Regular.ttf", 17),
    "foot": ("NotoSerif-Regular.ttf", 16),
    "flag": ("NotoSans-Bold.ttf", 17),
}

HEADLINES = {
    "masthead": "THE DAILY LEDGER",
    "date": "FRIDAY,  4  DECEMBER  2026",
    "lead_head": "KYIV MALL HIT",
    "lead_deck": (
        "Russia Strikes Kyiv Shopping Mall \u2014 Third Straight Day of "
        "Attacks; Four Killed"
    ),
    "caption": (
        "Smoke rises over a Kyiv shopping mall after a Russian strike, the "
        "third straight day of attacks on the capital. Four people were killed."
    ),
    "columns": [
        (
            "INDIA PASSES WOMEN'S RESERVATION BILL",
            "The Rajya Sabha passes the women's reservation and delimitation "
            "bills, 177 votes to 65.",
        ),
        (
            "NVIDIA CHIPS SMUGGLED TO CHINA",
            "Chief Jensen Huang admits computers with Nvidia chips are being "
            "smuggled to China, under grilling at the Senate Banking Committee.",
        ),
    ],
    "also": "Eisenkot on the cusp of a new government in Israel.",
    "footer": "THE DAILY LEDGER  \u2022  WORLD NEWS IN ONE PAGE  \u2022  4 DECEMBER 2026",
}


def load_fonts():
    """Return {name: ImageFont} for every entry in FONTS."""
    out = {}
    for name, (filename, size) in FONTS.items():
        out[name] = ImageFont.truetype(os.path.join(FONT_DIR, filename), size)
    return out


def split_lines(draw, text, font, width):
    """Greedy word wrap of text to the given pixel width."""
    lines = []
    current = ""
    for word in text.split():
        candidate = (current + " " + word).strip()
        if draw.textlength(candidate, font=font) <= width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


class Page:
    """A 1024x1024 front page with a vertical cursor."""

    def __init__(self):
        self.img = Image.new("RGB", (PAGE, PAGE), COLOURS["paper"])
        self.draw = ImageDraw.Draw(self.img)
        self.fonts = load_fonts()
        self.y = 0

    def rule(self, weight=1, colour="ink", gap_after=0):
        self.draw.line(
            [(EDGE, self.y), (PAGE - EDGE, self.y)],
            fill=COLOURS[colour], width=weight,
        )
        self.y += weight + gap_after

    def centred(self, text, font_name, colour="ink"):
        font = self.fonts[font_name]
        width = self.draw.textlength(text, font=font)
        self.draw.text(((PAGE - width) / 2, self.y), text, font=font,
                       fill=COLOURS[colour])
        # Advance past the glyphs, not just the nominal size: a display face
        # at 84pt draws well below y + 84, so the rule under the masthead
        # would strike through the letters if we only advanced font.size.
        self.y += int(font.size * 1.1)

    def paragraph(self, text, font_name, x, width, colour="ink", leading=None):
        font = self.fonts[font_name]
        step = leading or int(font.size * 1.28)
        for line in split_lines(self.draw, text, font, width):
            self.draw.text((x, self.y), line, font=font, fill=COLOURS[colour])
            self.y += step
        return self.y

    def frame(self):
        self.draw.rectangle([10, 10, PAGE - 11, PAGE - 11],
                            outline=COLOURS["ink"], width=3)
        self.draw.rectangle([18, 18, PAGE - 19, PAGE - 19],
                            outline=COLOURS["gold"], width=1)

    def top_line(self):
        small = self.fonts["small"]
        self.draw.text((EDGE, self.y), "VOL. CXXXV \u2014 No. 338",
                       font=small, fill=COLOURS["ink"])
        right = "PRICE: ONE DAY'S NEWS"
        self.draw.text((PAGE - EDGE - self.draw.textlength(right, font=small),
                        self.y), right, font=small, fill=COLOURS["ink"])
        self.y += 26
        self.rule(gap_after=8)

    def date_band(self):
        height = 48
        self.draw.rectangle([EDGE, self.y, PAGE - EDGE, self.y + height],
                            fill=COLOURS["red"])
        font = self.fonts["date"]
        width = self.draw.textlength(HEADLINES["date"], font=font)
        self.draw.text(((PAGE - width) / 2, self.y + 8), HEADLINES["date"],
                       font=font, fill=COLOURS["band_text"])
        self.y += height + 8

    def hero_block(self):
        hero = Image.open(HERO_PATH).convert("RGB")
        print("hero size:", hero.size)
        box_w, box_h = PAGE - 2 * EDGE, 300
        hero = ImageOps.fit(hero, (box_w, box_h), Image.LANCZOS)
        self.img.paste(hero, (EDGE, self.y))
        self.draw.rectangle([EDGE, self.y, EDGE + box_w - 1, self.y + box_h - 1],
                            outline=COLOURS["ink"], width=2)
        self.y += box_h + 8

    def columns(self):
        gap = 24
        col_w = (PAGE - 2 * EDGE - gap) // 2
        top = self.y
        ends = []
        for i, (head, body) in enumerate(HEADLINES["columns"]):
            x = EDGE + i * (col_w + gap)
            self.y = top
            self.paragraph(head, "sub", x, col_w, leading=30)
            self.y += 4
            self.paragraph(body, "body", x, col_w, leading=24)
            ends.append(self.y)
        self.y = max(ends)
        mid = EDGE + col_w + gap // 2
        self.draw.line([(mid, top), (mid, self.y)], fill=COLOURS["gold"], width=1)
        self.y += 8
        self.rule(gap_after=8)

    def also_today(self):
        self.draw.text((EDGE, self.y), "ALSO TODAY", font=self.fonts["flag"],
                       fill=COLOURS["red"])
        self.y += 24
        self.paragraph(HEADLINES["also"], "body", EDGE, PAGE - 2 * EDGE,
                       leading=24)
        self.y += 8
        self.rule(colour="gold", gap_after=8)
        self.centred(HEADLINES["footer"], "foot", colour="foot")

    def build(self):
        self.frame()
        self.y = 30
        self.top_line()
        self.centred(HEADLINES["masthead"], "mast")
        self.rule(weight=2, gap_after=4)
        self.rule(colour="gold", gap_after=10)
        self.date_band()
        self.centred(HEADLINES["lead_head"], "lead")
        self.paragraph(HEADLINES["lead_deck"], "deck", EDGE + 8,
                       PAGE - 2 * EDGE - 16, leading=33)
        self.y += 6
        self.rule(colour="gold", weight=2, gap_after=6)
        self.hero_block()
        self.paragraph(HEADLINES["caption"], "cap", EDGE + 4,
                       PAGE - 2 * EDGE - 8, colour="caption", leading=21)
        self.y += 4
        self.rule(gap_after=8)
        self.columns()
        self.also_today()
        print("final content bottom y:", self.y)
        return self.img


if __name__ == "__main__":
    page = Page()
    front = page.build()
    target = os.path.join(BASE, "news.png")
    front.save(target, optimize=True)
    print("saved", target, os.path.getsize(target), "bytes")

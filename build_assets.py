"""Build-time asset renderer for the news-image-20261204 entry.

Renders every text panel of the one-page front page into a fixed-size
transparent PNG under assets/. This script runs ONCE, here, on the build
machine (Pillow + DejaVu fonts). The graded program, main.py, only
composites these pre-rendered panels with the Python standard library,
so it needs no fonts and no network in the grader sandbox.

Content: the world's news of Friday 4 December 2026, as reported that
day by BBC, Al Jazeera, France 24 and RNZ (via the Journal of
Occurrences world brief and the Just Security early edition).
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (246, 241, 231, 255)
CARD = (255, 253, 248, 255)
INK = (20, 20, 20, 255)
RED = (179, 38, 30, 255)
DARK = (20, 20, 20, 255)
GREY = (185, 185, 185, 255)
RULE = (20, 20, 20, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, path, start_size, min_size, max_width, max_lines):
    """Largest font size (stepping down by 1) whose wrap fits the limits."""
    size = start_size
    while size > min_size:
        fnt = font(path, size)
        if len(wrap(draw, text, fnt, max_width)) <= max_lines:
            return fnt
        size -= 1
    return font(path, min_size)


def render_header():
    w, h = 1024, 148
    img = Image.new("RGBA", (w, h), PAPER)
    d = ImageDraw.Draw(img)
    mast = font(BOLD, 62)
    title = "THE WORLD IN ONE PAGE"
    tw = d.textlength(title, font=mast)
    d.text(((w - tw) / 2, 16), title, font=mast, fill=INK)
    sub = font(BOLD, 21)
    line = "FRIDAY, 4 DECEMBER 2026  \u2022  TEN STORIES FROM FIVE CONTINENTS"
    sw = d.textlength(line, font=sub)
    d.text(((w - sw) / 2, 96), line, font=sub, fill=RED)
    d.rectangle([0, 134, w, 137], fill=RULE)
    d.rectangle([0, 142, w, 143], fill=RULE)
    img.save(os.path.join(ASSETS, "header.png"))


def render_lead():
    w, h = 1024, 180
    img = Image.new("RGBA", (w, h), CARD)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 9, h], fill=RED)
    d.rectangle([0, 0, w, 0], fill=RULE)
    tag = font(BOLD, 18)
    d.text((28, 14), "RUSSIA  \u2022  LEAD STORY", font=tag, fill=RED)
    head = fit_text(d, "BLAST KILLS 5 AT RUSSIA'S NUCLEAR CENTRE",
                    BOLD, 42, 30, w - 56, 2)
    lines = wrap(d, "BLAST KILLS 5 AT RUSSIA'S NUCLEAR CENTRE", head, w - 56)
    y = 40
    for ln in lines:
        d.text((28, y), ln, font=head, fill=INK)
        y += int(head.size * 1.18)
    deck_text = ("Explosion at the Sarov weapons research centre; "
                 "officials say no radiation leaked.")
    deck = fit_text(d, deck_text, REG, 22, 16, w - 56, 1)
    deck_lines = wrap(d, deck_text, deck, w - 56)
    assert len(deck_lines) == 1, deck_lines
    d.text((28, 142), deck_lines[0], font=deck, fill=INK)
    img.save(os.path.join(ASSETS, "lead.png"))


STORIES = [
    ("UNITED STATES",
     "US SHEDS 6,000 JOBS IN NOVEMBER",
     "Unemployment dips to 4.0% days before the Fed meets."),
    ("GAZA",
     "GAZA FORCE READIES TO ENTER IN 60 DAYS",
     "500 troops, led by the US, start with a pilot in Rafah."),
    ("EUROPE",
     "FAKE MACRON\u2013BURNHAM CALL DENOUNCED",
     "London and Paris reject a Kremlin-read transcript as bogus."),
    ("INDONESIA",
     "PAPUA UNREST LEAVES 62 DEAD",
     "11,111 displaced after violence sparked by a dormitory arson."),
    ("SOUTH KOREA",
     "YOON'S SENTENCE CUT TO 23 YEARS",
     "Appeals court merges charges; he already serves life."),
    ("PHILIPPINES",
     "DUTERTE TAKES THE STAND",
     "VP testifies at her impeachment trial over alleged $13m wealth."),
    ("MYANMAR",
     "PROTESTS OVER GENOCIDE RULING",
     "Crowds march against the ICJ verdict on the Rohingya."),
    ("THE GAMBIA",
     "THE GAMBIA VOTES WITH MARBLES",
     "1.14m voters drop glass marbles in drums; Barrow seeks a third term."),
]


def render_cell(idx, tag_text, headline, deck_text):
    w, h = 488, 144
    img = Image.new("RGBA", (w, h), CARD)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w - 1, h - 1], outline=INK, width=2)
    tag = font(BOLD, 16)
    d.text((16, 10), tag_text, font=tag, fill=RED)
    head = fit_text(d, headline, BOLD, 25, 18, w - 32, 2)
    lines = wrap(d, headline, head, w - 32)
    y = 34
    for ln in lines:
        d.text((16, y), ln, font=head, fill=INK)
        y += int(head.size * 1.18)
    deck = fit_text(d, deck_text, REG, 18, 14, w - 32, 2)
    deck_lines = wrap(d, deck_text, deck, w - 32)
    y = 96
    for ln in deck_lines:
        d.text((16, y), ln, font=deck, fill=INK)
        y += int(deck.size * 1.22)
    img.save(os.path.join(ASSETS, "cell_%d.png" % idx))


def render_footer():
    w, h = 1024, 78
    img = Image.new("RGBA", (w, h), DARK)
    d = ImageDraw.Draw(img)
    ticker = (
        "ALSO TODAY \u2014 BOUGAINVILLE: PNG votes no to independence \u2022 "
        "FRANCE: remains of six \u2018human zoo\u2019 victims return after 134 "
        "years \u2022 SYDNEY: 39\u00b0C heatwave, fire bans \u2022 VENEZUELA: "
        "Gonz\u00e1lez returns from exile"
    )
    tick = fit_text(d, ticker, REG, 18, 14, w - 32, 2)
    lines = wrap(d, ticker, tick, w - 32)
    y = 6
    for ln in lines:
        d.text((16, y), ln, font=tick, fill=(255, 255, 255, 255))
        y += int(tick.size * 1.25)
    src = font(REG, 14)
    d.text((16, 58), "Sources: BBC, Al Jazeera, France 24, RNZ \u2014 Friday 4 December 2026",
           font=src, fill=GREY)
    img.save(os.path.join(ASSETS, "footer.png"))


def main():
    os.makedirs(ASSETS, exist_ok=True)
    render_header()
    render_lead()
    for i, (tag, head, deck) in enumerate(STORIES, start=1):
        render_cell(i, tag, head, deck)
    render_footer()
    for name in ["header.png", "lead.png", "footer.png"] + [
            "cell_%d.png" % i for i in range(1, 9)]:
        path = os.path.join(ASSETS, name)
        with Image.open(path) as im:
            print(name, im.size, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()

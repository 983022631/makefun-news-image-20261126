#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

Deterministic: fixed layout, fixed text, no randomness or timestamps.
Run: python3 draw.py  ->  entry.png beside this file.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
GREY = (70, 70, 70)
RED = (179, 35, 42)
BLUE = (29, 78, 137)
GOLD = (201, 138, 27)
TEAL = (23, 107, 102)
RULE = (160, 152, 138)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(f"{FDIR}/{name}", size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, fill, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def story(draw, x, y, w, kicker, color, headline, summary):
    draw.rectangle([x, y, x + w, y + 5], fill=color)
    y += 14
    draw.text((x, y), kicker, font=font(SANS_B, 19), fill=color)
    y += 30
    y = text_block(draw, x, y, headline, font(SERIF_B, 31), w, INK, 36)
    y += 4
    y = text_block(draw, x, y, summary, font(SANS, 19), w, GREY, 25)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 48
    inner = W - 2 * m

    # Masthead
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 66)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 34), title, font=tf, fill=INK)
    d.rectangle([m, 118, W - m, 122], fill=INK)
    d.rectangle([m, 128, W - m, 130], fill=INK)
    dateline = "THURSDAY 26 NOVEMBER 2026  ·  WORLD NEWS FRONT PAGE"
    df = font(SANS_B, 20)
    dw = d.textlength(dateline, font=df)
    d.text(((W - dw) / 2, 140), dateline, font=df, fill=GREY)

    # Lead story
    y = 186
    d.text((m, y), "GLOBAL ECONOMY", font=font(SANS_B, 21), fill=RED)
    y += 34
    y = text_block(d, m, y, "US aims new tariffs at 14 partners",
                   font(SERIF_B, 56), inner - 190, INK, 62)
    y += 6
    y = text_block(
        d, m, y,
        "Washington proposed duties on China, the EU, Japan, India and "
        "others over excess factory capacity. Trading partners pushed "
        "back as Asia-Pacific ministers met in Vietnam.",
        font(SANS, 21), inner - 190, GREY, 28)
    # Big numeral graphic at right of lead
    gx = W - m - 170
    d.rectangle([gx, 196, W - m, 392], outline=RED, width=4)
    nf = font(SERIF_B, 110)
    nw = d.textlength("14", font=nf)
    d.text((gx + (170 - nw) / 2, 214), "14", font=nf, fill=RED)
    lf = font(SANS_B, 17)
    for i, line in enumerate(["TRADING", "PARTNERS", "NAMED"]):
        lw = d.textlength(line, font=lf)
        d.text((gx + (170 - lw) / 2, 330 + i * 21), line, font=lf, fill=INK)

    y = max(y, 392) + 26
    d.rectangle([m, y, W - m, y + 2], fill=RULE)
    y += 24

    # Two-by-two story grid
    col_w = (inner - 36) // 2
    x2 = m + col_w + 36
    y_left = story(
        d, m, y, col_w, "MIDDLE EAST", RED,
        "Israel kills nine in Gaza",
        "Strikes killed Hamas-appointed deputy education minister "
        "Khaled Abu Nada and his wife in Deir al-Balah, medics said — "
        "a third night of attacks despite a year-old ceasefire.")
    y_right = story(
        d, x2, y, col_w, "EUROPE", BLUE,
        "Missiles hit Kyiv; grain ships struck",
        "Russian ballistic missiles hit buildings in Kyiv, wounding "
        "at least seven, and two grain ships were attacked near "
        "Odesa, officials said.")
    y = max(y_left, y_right) + 16
    y_left = story(
        d, m, y, col_w, "ASIA", GOLD,
        "Kim orders wider nuclear deployment",
        "North Korea's leader called deploying tactical nuclear "
        "weapons across domains an urgent task and touted expanded "
        "capacity to produce nuclear material, state media said.")
    y_right = story(
        d, x2, y, col_w, "UNITED STATES", TEAL,
        "Storm postpones Macy's parade",
        "The 100th Thanksgiving Day Parade was moved to Saturday — "
        "its first postponement — as high winds and coastal "
        "flooding threatened New York.")
    y = max(y_left, y_right) + 18

    # Briefs strip
    d.rectangle([m, y, W - m, y + 2], fill=RULE)
    y += 14
    d.text((m, y), "ALSO TODAY", font=font(SANS_B, 19), fill=INK)
    y += 27
    text_block(
        d, m, y,
        "At least 30 dead in Cairo-area highway fire  ·  FedEx cargo "
        "jet overruns Miami runway  ·  EU leaders meet in Brussels "
        "over budget and Ukraine funding",
        font(SANS, 18), inner, GREY, 24)

    img.save(HERE / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Compose the one-image summary of 3 December 2026 world news (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

W = 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (60, 60, 60)

def F(path, size):
    return ImageFont.truetype(path, size)

def cover(img, w, h):
    iw, ih = img.size
    scale = max(w / iw, h / ih)
    img = img.resize((round(iw * scale), round(ih * scale)), Image.LANCZOS)
    x = (img.size[0] - w) // 2
    y = (img.size[1] - h) // 2
    return img.crop((x, y, x + w, y + h))

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

canvas = Image.new("RGB", (W, W), PAPER)
d = ImageDraw.Draw(canvas)

# --- Masthead ---
d.rectangle([0, 0, W, 96], fill=INK)
t = "THE WORLD IN ONE DAY"
f = F(SERIF_B, 54)
d.text(((W - d.textlength(t, font=f)) / 2, 8), t, font=f, fill=(255, 255, 255))
t2 = "Thursday, 3 December 2026  ·  The day's world news in a single picture"
f2 = F(SANS, 21)
d.text(((W - d.textlength(t2, font=f2)) / 2, 66), t2, font=f2, fill=(220, 220, 220))

# --- Hero image + tag ---
hero = Image.open(os.path.join(HERE, "media-generation-news-hero-kyiv-0-2156afe5-1bcf-47bb-8bd7-a34722776fd5.webp")).convert("RGB")
canvas.paste(cover(hero, W, 300), (0, 96))
d.rectangle([0, 374, W, 396], fill=RED)
d.text((18, 377), "TOP STORY", font=F(SANS_B, 17), fill=(255, 255, 255))

# --- Lead headline ---
y = 406
fh = F(SANS_B, 38)
for line in wrap(d, "RUSSIA STRIKES UKRAINE: 25 DEAD, GERMAN EMBASSY HIT IN KYIV", fh, W - 36):
    d.text((18, y), line, font=fh, fill=INK); y += 45
fs = F(SANS, 20)
sub = "US Secretary of State Rubio warns the war risks spreading, as Poland urges NATO to shoot down Russian missiles."
for line in wrap(d, sub, fs, W - 36):
    d.text((18, y + 2), line, font=fs, fill=GREY); y += 25
y += 10
d.line([18, y, W - 18, y], fill=INK, width=3)
y += 14

# --- Three panels ---
panels = [
    ("media-generation-news-buffett-0-73f19eee-8139-4071-b997-7882867e26a7.webp",
     "WARREN BUFFETT DIES AT 96",
     "The legendary investor who built Berkshire Hathaway into an empire is gone."),
    ("media-generation-news-beijing-0-0a3e3869-6546-4911-877f-453d9d38d23c.webp",
     "KIM JONG UN IN BEIJING",
     "First state visit in over a decade: Xi pledges closer China-North Korea ties."),
    ("media-generation-news-congo-0-1e037f4b-9c12-4744-b20e-f8f02e0c1bd2.webp",
     "EBOLA VACCINE TRIAL BEGINS",
     "Doctors in Congo test a vaccine against an outbreak that has killed 6,000+."),
]
pw, gap = 322, 12
x = 18
fph, fpb = F(SANS_B, 21), F(SANS, 17)
for fname, head, body in panels:
    img = Image.open(os.path.join(HERE, fname)).convert("RGB")
    canvas.paste(cover(img, pw, 146), (x, y))
    yy = y + 156
    for line in wrap(d, head, fph, pw - 4):
        d.text((x, yy), line, font=fph, fill=INK); yy += 25
    for line in wrap(d, body, fpb, pw - 4):
        d.text((x, yy + 2), line, font=fpb, fill=GREY); yy += 21
    x += pw + gap

# --- Bottom ticker ---
ticker_top = 884
d.rectangle([0, ticker_top, W, W], fill=INK)
d.text((18, ticker_top + 10), "ALSO TODAY", font=F(SANS_B, 19), fill=(255, 210, 90))
items = ("Senate unanimously passes bill to release more Epstein files  •  "
         "Nvidia chief grilled in Congress over chips reaching China  •  "
         "November was the first month 2C above pre-industrial levels  •  "
         "Nepal flood death toll doubles to 5,366  •  "
         "Record storm floods Southern California")
ft = F(SANS, 19)
yy = ticker_top + 40
for line in wrap(d, items, ft, W - 36):
    d.text((18, yy), line, font=ft, fill=(240, 240, 240)); yy += 26

out = os.path.join(HERE, "entry.png")
canvas.save(out, optimize=True)
size = os.path.getsize(out)
print("saved", out, size, "bytes")
if size > 1_000_000:
    q = canvas.quantize(colors=256, method=Image.MEDIANCUT)
    q.save(out, optimize=True)
    print("quantized ->", os.path.getsize(out), "bytes")

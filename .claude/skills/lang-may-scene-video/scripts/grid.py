#!/usr/bin/env python3
"""Draw a labelled coordinate grid over an image so positions (hidden items, NPC boxes) can be read off by eye.

Usage: grid.py in.png out.jpg [--step 100] [--crop x0,y0,x1,y1]
Coordinates printed on the grid are in the ORIGINAL image's pixels, even when --crop is used.
"""
import argparse
from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("out")
ap.add_argument("--step", type=int, default=100)
ap.add_argument("--crop")
a = ap.parse_args()
im = Image.open(a.src).convert("RGB")
ox = oy = 0
if a.crop:
    ox, oy, x1, y1 = map(int, a.crop.split(","))
    im = im.crop((ox, oy, x1, y1))
scale = 2 if a.crop else 1
im = im.resize((im.width * scale, im.height * scale))
d = ImageDraw.Draw(im, "RGBA")
try:
    f = ImageFont.truetype("DejaVuSans.ttf", 14)
except OSError:
    f = ImageFont.load_default()
step = a.step
start_x = (ox // step + 1) * step
start_y = (oy // step + 1) * step
for x in range(start_x, ox + im.width // scale, step):
    X = (x - ox) * scale
    d.line([(X, 0), (X, im.height)], fill=(0, 255, 255, 110), width=1)
    d.text((X + 2, 2), str(x), fill=(0, 255, 255, 255), font=f)
for y in range(start_y, oy + im.height // scale, step):
    Y = (y - oy) * scale
    d.line([(0, Y), (im.width, Y)], fill=(255, 0, 255, 110), width=1)
    d.text((2, Y + 2), str(y), fill=(255, 0, 255, 255), font=f)
im.save(a.out, quality=88)
print("saved", a.out, im.size)

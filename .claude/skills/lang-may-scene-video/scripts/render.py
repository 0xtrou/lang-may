#!/usr/bin/env python3
"""10-second animatic for the cozy idle-farm concept «Làng Mây».

render.py storyboard.json [--sheet contact.jpg]

Image-based: real 3D is not rendered here. It walks a character sprite (cut from the
difference between `withchar` and `base`), shows harvest taps with coin pop-ups, a
"choose one card" upgrade panel, a reveal of the upgraded farm, and a sunset relight.
All coordinates in config are source pixels of the scene images.
"""
import json, math, subprocess, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import os
_FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")
FB = os.path.join(_FD, "BeVietnamPro-Bold.ttf")
FR = os.path.join(_FD, "BeVietnamPro-Regular.ttf")
W, H, FPS, DUR = 1280, 720, 30, 10.0


def font(sz, bold=True):
    return ImageFont.truetype(FB if bold else FR, sz)


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def ph(t, a, b):
    return ease((t - a) / (b - a)) if b > a else float(t >= a)


def back(x):  # overshoot ease for pops
    x = max(0.0, min(1.0, x)); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


C = json.load(open(sys.argv[1]))
root = sys.argv[1].rsplit("/", 1)[0] + "/" if "/" in sys.argv[1] else ""
L = lambda k: Image.open(root + C["images"][k]).convert("RGB")
base, withc, upg, sun = L("base"), L("withchar"), L("upgraded"), L("sunset")
SW, SH = base.size
for im in (withc, upg, sun):
    assert im.size == base.size, "variants must match base size"

# --- character sprite from the diff ------------------------------------------
x0, y0, x1, y1 = C["sprite"]["box"]
a = np.asarray(base.crop((x0, y0, x1, y1))).astype(int)
b = np.asarray(withc.crop((x0, y0, x1, y1))).astype(int)
m = (np.abs(a - b).sum(2) > C["sprite"].get("threshold", 60)).astype(np.uint8) * 255
mask = Image.fromarray(m).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
sprite = withc.crop((x0, y0, x1, y1)).convert("RGBA"); sprite.putalpha(mask)

# --- icons for the cards ------------------------------------------------------
icons = Image.open(root + C["icons"]["file"]).convert("RGB")
iw = icons.width // 3
card_icons = []
for i in range(3):
    ic = icons.crop((i * iw, 0, (i + 1) * iw, icons.height))
    s = min(ic.size); ic = ic.crop(((ic.width - s) // 2, (ic.height - s) // 2, (ic.width + s) // 2, (ic.height + s) // 2))
    card_icons.append(ic.resize((200, 200), Image.LANCZOS))

# Crop the source to 16:9 around crop_center_y, then camera zoom.
cy = C.get("crop_center_y", SH / 2)
CH = SW * 9 / 16


def view(img, t, zoom, cx=None, cyy=None):
    cx = SW / 2 if cx is None else cx
    cyy = cy if cyy is None else cyy
    w, h = SW / zoom, CH / zoom
    l = min(max(cx - w / 2, 0), SW - w); tp = min(max(cyy - h / 2, 0), SH - h)
    return img.resize((W, H), Image.LANCZOS, box=(l, tp, l + w, tp + h)), (l, tp, W / w)


def to_screen(p, cam):
    l, tp, s = cam
    return ((p[0] - l) * s, (p[1] - tp) * s)


def shadow_text(d, xy, text, f, fill=(255, 250, 240), sh=(70, 45, 25), anchor="la", stroke=0):
    x, y = xy
    d.text((x + 3, y + 4), text, font=f, fill=sh + (160,), anchor=anchor)
    d.text((x, y), text, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sh)


def pill(d, box, fill=(255, 248, 230, 235), outline=(120, 80, 45, 255)):
    d.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fill, outline=outline, width=3)


def coin(d, c, r):
    """Money marker: a hand-drawn paper banknote (grey-green, brown outline, printed lattice), never a metal coin.
    Material bible: coins and polymer notes are anachronistic for 1993-97; art bible section 4: money icon = paper note."""
    w, h = r * 1.7, r * 1.05
    box = (c[0] - w, c[1] - h, c[0] + w, c[1] + h)
    d.rounded_rectangle(box, radius=max(2, r // 4), fill=(143, 168, 138), outline=(90, 58, 40), width=max(2, r // 6))
    step = max(4, int(r * .55))
    x0, y0, x1, y1 = box[0] + r * .3, box[1] + r * .3, box[2] - r * .3, box[3] - r * .3
    lc = (104, 132, 100)
    x = x0
    while x <= x1:
        d.line((x, y0, min(x + (y1 - y0), x1), min(y0 + (x1 - x), y1)), fill=lc, width=1)
        d.line((x, y1, min(x + (y1 - y0), x1), max(y1 - (x1 - x), y0)), fill=lc, width=1)
        x += step


def sparkle(d, c, r, alpha=255):
    x, y = c
    pts = [(x, y - r), (x + r * .22, y - r * .22), (x + r, y), (x + r * .22, y + r * .22), (x, y + r), (x - r * .22, y + r * .22), (x - r, y), (x - r * .22, y - r * .22)]
    d.polygon(pts, fill=(255, 236, 150, alpha))


rnd = random.Random(7)
SPARK = [(rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(.4, 1), rnd.uniform(0, 1)) for _ in range(40)]


def frame(t):
    walk = C["sprite"]["walk"]; taps = C["taps"]
    # camera: slow push-in during the walk and taps, release for the reveal, wider at sunset
    zoom = 1.0 + 0.10 * ph(t, 0, 4.4) - 0.06 * ph(t, 7.0, 8.4) - 0.04 * ph(t, 8.4, 10)
    fx, fy = C.get("focus", [SW / 2, cy])
    k = ph(t, 0, 4.4) * (1 - ph(t, 7.0, 8.4))
    cx = SW / 2 + (fx - SW / 2) * k; cyy = cy + (fy - cy) * k

    if t < 7.0:
        bg = base.copy()
        # sprite walk
        p = ph(t, walk["t0"], walk["t1"])
        off = walk["from"]
        dx = off[0] * (1 - p); dy = off[1] * (1 - p)
        bob = -abs(math.sin(t * 9)) * 6 * (1 if walk["t0"] < t < walk["t1"] else 0)
        bg.paste(sprite, (int(x0 + dx), int(y0 + dy + bob)), sprite)
        img, cam = view(bg, t, zoom, cx, cyy)
    else:
        u, cam = view(upg, t, zoom, cx, cyy)
        b0, _ = view(base, t, zoom, cx, cyy)
        # radial reveal of the upgraded farm from the card point
        r = ph(t, 7.0, 7.9)
        if r < 1:
            mk = Image.new("L", (W, H), 0); md = ImageDraw.Draw(mk)
            R = r * 1500; c = (W / 2, H / 2)
            md.ellipse((c[0] - R, c[1] - R, c[0] + R, c[1] + R), fill=255)
            mk = mk.filter(ImageFilter.GaussianBlur(40))
            u = Image.composite(u, b0, mk)
        img = u
        s = ph(t, 8.4, 9.2)
        if s > 0:
            sv, _ = view(sun, t, zoom, cx, cyy)
            img = Image.blend(img, sv, s)

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)

    # coin counter
    total = C["coins"]
    for tp in taps:
        total += C["tap_value"] * ph(t, tp["t"] + 0.45, tp["t"] + 0.8)
    if t > 6.2:
        total += 0
    pill(d, (W - 250, 24, W - 28, 78)); coin(d, (W - 220, 51), 17)
    d.text((W - 192, 51), f"{int(total):,}", font=font(30), fill=(110, 70, 35), anchor="lm")

    # title
    a_title = 1 - ph(t, 2.2, 2.7)
    if a_title > 0:
        tl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tl)
        shadow_text(td, (40, 30), C["hud"]["title"], font(56), stroke=3)
        shadow_text(td, (44, 100), C["hud"]["subtitle"], font(24), stroke=2)
        tl.putalpha(tl.getchannel("A").point(lambda v: int(v * a_title)))
        ov = Image.alpha_composite(ov, tl); d = ImageDraw.Draw(ov)

    # harvest taps
    for tp in taps:
        q = (t - tp["t"])
        if 0 <= q < 1.3:
            c = to_screen(tp["at"], cam)
            rr = 20 + 70 * ease(q / 0.5)
            al = int(220 * (1 - ease(q / 0.5)))
            if al > 0:
                d.ellipse((c[0] - rr, c[1] - rr * .6, c[0] + rr, c[1] + rr * .6), outline=(255, 255, 255, al), width=5)
            # finger
            if q < 0.35:
                d.ellipse((c[0] - 16, c[1] - 16, c[0] + 16, c[1] + 16), fill=(255, 255, 255, 170), outline=(90, 60, 30, 200), width=3)
            # produce pop then fly to the counter
            pop = back(q / 0.35)
            fly = ease((q - 0.45) / 0.45)
            tx, ty = W - 220, 51
            px = c[0] + (tx - c[0]) * fly; py = c[1] - 60 * pop + (ty - (c[1] - 60)) * fly
            if q < 0.95:
                coin(d, (px, py), int(18 * (1 - 0.4 * fly)))
                if fly <= 0:
                    shadow_text(d, (px + 26, py), f"+{C['tap_value']}", font(30), anchor="lm", stroke=2)
                    shadow_text(d, (c[0], c[1] - 125 * pop), tp["label"], font(22), anchor="mm", stroke=2)

    # progress bubbles (idle production)
    for i, pb in enumerate(C.get("producers", [])):
        if 0.6 < t < 4.6:
            c = to_screen(pb["at"], cam)
            pr = ((t * 0.45 + i * 0.37) % 1.0)
            d.ellipse((c[0] - 26, c[1] - 26, c[0] + 26, c[1] + 26), fill=(255, 248, 230, 225), outline=(120, 80, 45, 255), width=3)
            d.arc((c[0] - 20, c[1] - 20, c[0] + 20, c[1] + 20), -90, -90 + 360 * pr, fill=(110, 170, 70, 255), width=6)
            coin(d, c, 9)

    img = img.convert("RGBA")
    # --- card panel -----------------------------------------------------------
    cp = ph(t, 4.5, 5.0) * (1 - ph(t, 6.6, 7.0))
    if cp > 0:
        dim = Image.new("RGBA", (W, H), (30, 25, 20, int(110 * cp)))
        img = Image.alpha_composite(img, dim)
        pan = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pan)
        oy = int((1 - cp) * 120)
        pd.rounded_rectangle((90, 70 + oy, W - 90, H - 60 + oy), radius=34, fill=(255, 248, 232, 240), outline=(120, 80, 45, 255), width=4)
        pd.text((130, 108 + oy), C["cards"]["title"], font=font(38), fill=(110, 70, 35), anchor="lm")
        pick = C["cards"]["pick"]
        hover = ph(t, 5.2, 5.6); chosen = ph(t, 5.9, 6.2)
        for i, card in enumerate(C["cards"]["items"]):
            cw, chh = 320, 430
            cx0 = 140 + i * 345; cy0 = 160 + oy
            sc = 1.0
            if i == pick:
                sc = 1 + 0.05 * hover + 0.04 * math.sin(max(0, t - 5.9) * 12) * (1 - ph(t, 6.2, 6.5))
            elif chosen > 0:
                sc = 1 - 0.06 * chosen
            ccx, ccy = cx0 + cw / 2, cy0 + chh / 2
            bx = (ccx - cw * sc / 2, ccy - chh * sc / 2, ccx + cw * sc / 2, ccy + chh * sc / 2)
            fade = 1 - 0.55 * chosen if i != pick else 1
            pd.rounded_rectangle(bx, radius=24, fill=(250, 240, 220, int(255 * fade)), outline=(150, 105, 60, int(255 * fade)), width=4 if i != pick else 6)
            ic = card_icons[i].resize((int(200 * sc), int(200 * sc)))
            icm = Image.new("L", ic.size, 0); ImageDraw.Draw(icm).rounded_rectangle((0, 0) + ic.size, radius=20, fill=int(255 * fade))
            pan.paste(ic, (int(ccx - ic.width / 2), int(bx[1] + 26 * sc)), icm)
            pd.text((ccx, bx[1] + 268 * sc), card["name"], font=font(int(30 * sc)), fill=(110, 70, 35, int(255 * fade)), anchor="mm")
            for j, line in enumerate(card["lines"]):
                pd.text((ccx, bx[1] + (318 + j * 36) * sc), line, font=font(int(21 * sc), False), fill=(120, 85, 50, int(255 * fade)), anchor="mm")
            if i == pick and chosen > 0:
                for sx, sy, ss, sp in SPARK[:14]:
                    k2 = (t - 5.9 - sp * 0.3)
                    if k2 > 0:
                        sparkle(pd, (ccx + sx * cw * 0.6 * (1 + k2), ccy + sy * chh * 0.5 * (1 + k2)), 18 * ss * (1 - min(1, k2)), int(255 * (1 - min(1, k2))))
        # cursor
        cur0 = (W - 200, H - 120); cur1 = (140 + pick * 345 + 230, 160 + oy + 170)
        h2 = ph(t, 5.0, 5.6)
        cxp = cur0[0] + (cur1[0] - cur0[0]) * h2; cyp = cur0[1] + (cur1[1] - cur0[1]) * h2
        press = 6 if 5.9 < t < 6.1 else 0
        pd.polygon([(cxp, cyp + press), (cxp + 30, cyp + 44 + press), (cxp + 14, cyp + 42 + press), (cxp + 22, cyp + 62 + press), (cxp + 12, cyp + 66 + press), (cxp + 4, cyp + 46 + press), (cxp - 8, cyp + 56 + press)], fill=(255, 255, 255, 255), outline=(60, 40, 25, 255))
        pan.putalpha(pan.getchannel("A").point(lambda v: int(v * min(1, cp * 1.3))))
        img = Image.alpha_composite(img, pan)

    # reveal sparkles + toast
    ov2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(ov2)
    if 7.0 < t < 8.6:
        for sx, sy, ss, sp in SPARK:
            k3 = ((t - 7.0) * 1.2 + sp) % 1.0
            sparkle(d2, (W / 2 + sx * 520, H / 2 + sy * 280 - k3 * 40), 16 * ss * math.sin(k3 * math.pi), int(230 * math.sin(k3 * math.pi)))
    ta = ph(t, 7.3, 7.6) * (1 - ph(t, 8.6, 8.9))
    if ta > 0:
        tw = 560
        pill(d2, (W / 2 - tw / 2, 600, W / 2 + tw / 2, 656), fill=(255, 248, 230, int(235 * ta)), outline=(120, 80, 45, int(255 * ta)))
        d2.text((W / 2, 628), C["toast"], font=font(26), fill=(110, 70, 35, int(255 * ta)), anchor="mm")
    ea = ph(t, 8.9, 9.4)
    if ea > 0:
        e = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ed = ImageDraw.Draw(e)
        shadow_text(ed, (W / 2, 590), C["end"]["title"], font(54), anchor="mm", stroke=3)
        shadow_text(ed, (W / 2, 650), C["end"]["sub"], font(22), anchor="mm", stroke=2)
        e.putalpha(e.getchannel("A").point(lambda v: int(v * ea)))
        ov2 = Image.alpha_composite(ov2, e)
    img = Image.alpha_composite(img, ov)
    img = Image.alpha_composite(img, ov2)
    return img.convert("RGB")


def main():
    out = root + C["out"]
    if "--frame" in sys.argv:
        t = float(sys.argv[sys.argv.index("--frame") + 1]); frame(t).save(root + "frame.jpg"); return
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = int(DUR * FPS); sheet = []
    for i in range(n):
        t = i / FPS; f = frame(t)
        ff.stdin.write(f.tobytes())
        if i % (n // 8) == 0 and len(sheet) < 8:
            sheet.append(f.resize((640, 360)))
    ff.stdin.close(); ff.wait()
    if "--sheet" in sys.argv:
        s = Image.new("RGB", (1280, 360 * 4))
        for k, f in enumerate(sheet):
            s.paste(f, ((k % 2) * 640, (k // 2) * 360))
        s.save(root + sys.argv[sys.argv.index("--sheet") + 1], quality=85)
    print("wrote", out)


if __name__ == "__main__":
    main()

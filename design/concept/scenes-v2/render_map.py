#!/usr/bin/env python3
"""Second half (10 s) of the 20 s Làng Mây animatic: from the home lot out to the hamlet map.

render_map.py map_storyboard.json
Image-based animatic, not real 3D. Coordinates are source pixels of the map image.
"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".claude", "skills", "lang-may-scene-video", "fonts")
FB, FR = os.path.join(FD, "BeVietnamPro-Bold.ttf"), os.path.join(FD, "BeVietnamPro-Regular.ttf")
W, H, FPS, DUR = 1280, 720, 30, 10.0
C = json.load(open(sys.argv[1]))
root = os.path.dirname(os.path.abspath(sys.argv[1]))
MAP = Image.open(os.path.join(root, C["map"])).convert("RGB")
SW, SH = MAP.size
START = Image.open(os.path.join(root, C["start_frame"])).convert("RGB").resize((W, H))


def font(sz, bold=True):
    return ImageFont.truetype(FB if bold else FR, sz)


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def ph(t, a, b):
    return ease((t - a) / (b - a))


def back(x):
    x = max(0.0, min(1.0, x)); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def view(zoom, cx, cy):
    w = SW / zoom; h = w * H / W
    l = min(max(cx - w / 2, 0), SW - w); tp = min(max(cy - h / 2, 0), SH - h)
    return MAP.resize((W, H), Image.LANCZOS, box=(l, tp, l + w, tp + h)), (l, tp, W / w)


def scr(p, cam):
    return ((p[0] - cam[0]) * cam[2], (p[1] - cam[1]) * cam[2])


def text(d, xy, s, f, fill=(110, 70, 35, 255), anchor="mm"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def label(d, xy, s, a, kind):
    f = font(22)
    tw = d.textlength(s, font=f)
    x, y = xy
    col = {"home": (232, 92, 60), "sale": (90, 140, 70), "place": (120, 80, 45), "player": (60, 110, 190)}[kind]
    box = (x - tw / 2 - 16, y - 58, x + tw / 2 + 16, y - 22)
    d.rounded_rectangle(box, radius=18, fill=(255, 248, 230, int(235 * a)), outline=col + (int(255 * a),), width=3)
    d.polygon([(x - 8, y - 23), (x + 8, y - 23), (x, y - 10)], fill=col + (int(255 * a),))
    text(d, (x, y - 40), s, f, fill=col + (int(255 * a),))


def frame(t):
    z0, z1 = C["zoom_from"], 1.0
    k = ph(t, 0.8, 4.2)
    zoom = z0 + (z1 - z0) * k + 0.06 * ph(t, 4.2, 9.5)
    hx, hy = C["home"]
    cx = hx + (SW / 2 - hx) * k + C["drift"][0] * ph(t, 4.2, 9.5)
    cy = hy + (SH / 2 - hy) * k + C["drift"][1] * ph(t, 4.2, 9.5)
    img, cam = view(zoom, cx, cy)
    img = img.convert("RGBA")
    f0 = 1 - ph(t, 0.0, 0.8)
    if f0 > 0:
        img = Image.blend(img, START.convert("RGBA"), f0)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    ta = ph(t, 0.6, 1.0) * (1 - ph(t, 3.4, 3.8))
    if ta > 0:
        s = C["toast"]; tw = d.textlength(s, font=font(26)) + 60
        d.rounded_rectangle((W / 2 - tw / 2, 600, W / 2 + tw / 2, 656), radius=28, fill=(255, 248, 230, int(235 * ta)), outline=(120, 80, 45, int(255 * ta)), width=3)
        text(d, (W / 2, 628), s, font(26), fill=(110, 70, 35, int(255 * ta)))
    for i, p in enumerate(C["pins"]):
        a = back((t - p["t"]) / 0.4) if t > p["t"] else 0
        a = min(1, max(0, a)) * (1 - ph(t, 8.6, 9.0))
        if a > 0:
            x, y = scr(p["at"], cam)
            bob = math.sin(t * 3 + i) * 3 if p["kind"] == "player" else 0
            label(d, (x, y + bob), p["text"], a, p["kind"])
    ea = ph(t, 8.9, 9.4)
    if ea > 0:
        d.rectangle((0, H - 170, W, H), fill=(40, 28, 18, int(110 * ea)))
        text(d, (W / 2, 600), C["end"]["title"], font(54), fill=(255, 250, 240, int(255 * ea)))
        text(d, (W / 2, 655), C["end"]["sub"], font(22), fill=(255, 240, 220, int(255 * ea)))
    return Image.alpha_composite(img, ov).convert("RGB")


def main():
    out = os.path.join(root, C["out"])
    if "--frame" in sys.argv:
        frame(float(sys.argv[sys.argv.index("--frame") + 1])).save(os.path.join(root, "frame.jpg")); return
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        ff.stdin.write(frame(i / FPS).tobytes())
    ff.stdin.close(); ff.wait(); print("wrote", out)


if __name__ == "__main__":
    main()

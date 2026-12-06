#!/usr/bin/env python3
"""Render a GLB with the standard Làng Mây review viewer (viewer_standard.html).

Usage:
    python3 -I render_asset.py model.glb out.png [--hw 0.86] [--cy 0.15] [--az 45] [--el 30] [--bg cream]

The viewer is the one the owner approved rice paddy lv1 with (D-022): orthographic
camera 45° azimuth / 30° down, ACES exposure 1.0, sun #FFE2B8 4.8, hemisphere
#DDEBFF/#9C8AB0 0.5, sky env #BFE3EE->cream, GTAO 0.9, saturation 1.10,
contrast 1.05, water material "nuoc" -> #7FA8B0 opacity 0.30.
NEVER change those to make an asset look right: fix the materials instead.
Only framing may change: --hw (half width of the view in metres; larger object ->
larger hw), --cy (look-at height) and --cx/--cz (look-at offset on the ground, for
close-ups of a corner). Record both in the task log.

--bg cream replaces the flat background with the concept cream (246,233,204) so
the comparison sheet reads evenly; the shadow on the floor is kept. Only pixels
connected to the image border are replaced (flood fill); a close-up with no
visible background is left raw and the output line says so.

Needs node + playwright (pre-installed) and three r187; three is installed once
into ~/.cache/lang-may-viewer. Exit 2 when the render fails: report NOT ASSESSED.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
THREE_VERSION = "0.187.0"
CACHE = os.path.expanduser("~/.cache/lang-may-viewer")


def ensure_three():
    mod = os.path.join(CACHE, "node_modules", "three")
    if os.path.exists(os.path.join(mod, "build", "three.module.js")):
        return os.path.join(CACHE, "node_modules")
    os.makedirs(CACHE, exist_ok=True)
    r = subprocess.run(["npm", "install", "--no-audit", "--no-fund", "--prefix", CACHE, f"three@{THREE_VERSION}"],
                       capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"NOT ASSESSED: cannot install three@{THREE_VERSION}: {r.stderr[-400:]}")
    return os.path.join(CACHE, "node_modules")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("glb")
    ap.add_argument("out")
    ap.add_argument("--hw", type=float, default=0.86)
    ap.add_argument("--cy", type=float, default=0.15)
    ap.add_argument("--cx", type=float, default=0.0)
    ap.add_argument("--cz", type=float, default=0.0)
    ap.add_argument("--az", type=float, default=45)
    ap.add_argument("--el", type=float, default=30)
    ap.add_argument("--bg", choices=["cream", "raw"], default="cream")
    a = ap.parse_args()
    if not os.path.exists(a.glb):
        sys.exit(f"NOT ASSESSED: no such file {a.glb}")
    nm = ensure_three()
    work = tempfile.mkdtemp(prefix="lm_view_")
    try:
        shutil.copy(os.path.join(HERE, "viewer_standard.html"), work)
        shutil.copy(a.glb, os.path.join(work, "model.glb"))
        os.symlink(nm, os.path.join(work, "node_modules"))
        out = os.path.abspath(a.out)
        env = dict(os.environ)
        groot = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        env["NODE_PATH"] = groot
        q = f"hw={a.hw}&cy={a.cy}&cx={a.cx}&cz={a.cz}&az={a.az}&el={a.el}"
        r = subprocess.run(["node", os.path.join(HERE, "shot.cjs"), work, q, out], env=env)
        if r.returncode or not os.path.exists(out):
            sys.exit(2)
        if os.path.exists(mask_path(out)):
            os.remove(mask_path(out))   # a mask from an earlier render must never describe this one
        if a.bg == "cream":
            # silhouette pass (same camera, model white on black, no floor shadow): the
            # review's foreground, so a cream hat or the floor shadow never confuses it
            raw_mask = mask_path(out) + ".raw.png"
            rm_ = subprocess.run(["node", os.path.join(HERE, "shot.cjs"), work, q + "&mask=1", raw_mask], env=env)
            if rm_.returncode == 0 and os.path.exists(raw_mask):
                from PIL import Image
                Image.open(raw_mask).convert("L").point(lambda v: 255 if v > 127 else 0).save(mask_path(out))
                os.remove(raw_mask)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    note = ""
    if a.bg == "cream":
        note = key_background(out)
    print(f"rendered {out} ({q}){note}")


def mask_path(path):
    """Foreground mask written beside a keyed render: model.png -> model.mask.png."""
    root, ext = os.path.splitext(path)
    return root + ".mask.png"


def key_background(path, tol=26):
    """Replace the viewer's flat background with concept cream.

    Only pixels CONNECTED to the image border and close to the corner colour are
    replaced (flood fill), so model pixels that happen to match the background
    colour (bright leaf creases, pale water) are never touched. When the four
    corners disagree there is no visible background (a close-up filling the frame):
    nothing is replaced and the note says so.
    """
    from PIL import Image, ImageDraw
    import numpy as np
    im = np.array(Image.open(path).convert("RGB")).astype(int)
    h, w, _ = im.shape
    corners = [im[3, 3], im[3, w - 4], im[h - 4, 3], im[h - 4, w - 4]]
    bg = corners[0]
    if any(np.abs(c - bg).sum() >= tol for c in corners[1:]):
        return " | background NOT keyed: corners differ (no visible background), image left raw"
    near = (np.abs(im - bg).sum(-1) < tol).astype("uint8") * 255
    mask = Image.fromarray(near).copy()  # copy: fromarray may share a read-only buffer
    seeds = [(x, y) for x in range(0, w, 8) for y in (0, h - 1)] + \
            [(x, y) for y in range(0, h, 8) for x in (0, w - 1)]
    for s in seeds:
        if mask.getpixel(s) == 255:
            ImageDraw.floodfill(mask, s, 128, thresh=0)
    m = np.array(mask) == 128
    im[m] = (246, 233, 204)
    Image.fromarray(im.astype("uint8")).save(path)
    return f" | background keyed: {m.mean() * 100:.1f}% of pixels"


if __name__ == "__main__":
    main()

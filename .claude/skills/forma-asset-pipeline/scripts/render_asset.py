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
larger hw) and --cy (look-at height). Record both in the task log.

--bg cream replaces the flat background with the concept cream (246,233,204) so
the comparison sheet reads evenly; the shadow on the floor is kept.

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
        q = f"hw={a.hw}&cy={a.cy}&az={a.az}&el={a.el}"
        r = subprocess.run(["node", os.path.join(HERE, "shot.cjs"), work, q, out], env=env)
        if r.returncode or not os.path.exists(out):
            sys.exit(2)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    if a.bg == "cream":
        from PIL import Image
        import numpy as np
        im = np.array(Image.open(out).convert("RGB")).astype(int)
        bg = im[3, 3]
        m = np.abs(im - bg).sum(-1) < 26
        im[m] = (246, 233, 204)
        Image.fromarray(im.astype("uint8")).save(out)
    print(f"rendered {out} ({q})")


if __name__ == "__main__":
    main()

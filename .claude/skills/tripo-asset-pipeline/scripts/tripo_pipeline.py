#!/usr/bin/env python3
"""One-command local half of the Tripo asset flow (Làng Mây, D-031).

Usage:
    python3 tripo_pipeline.py RAW.glb --concept C.png --spec review_spec.json --long 2.589 \
        --out DIR [--yaw auto|DEG] [--hw auto|H] [--cy auto|Y] [--no-grade]

RAW.glb is the model_url download of a Tripo HD task (meshopt-compressed is fine).
Steps, each logged to DIR/pipeline.json:
  1. unmeshopt                       (node + three's MeshoptDecoder, cached by render_asset)
  2. yaw search                      point-splat projection in the locked viewer camera
                                     (ortho, az 45, el 30), silhouette IoU x colour match
                                     against the concept, every 5 degrees
  3. fix                             area-weighted vertex normals (Tripo ships flipped
                                     normals: lavender patches), yaw root, uniform scale to
                                     --long (longest horizontal side, metres), pivot at the
                                     bottom centre
  4. render + review_asset           standard viewer; spec regions_px.model boxes are mapped
                                     from the concept boxes through the foreground boxes
  5. grade (unless --no-grade)       base colour texels of each spec class x concept/render
                                     mean RGB, then render + review again
Exit code: review_asset's (0 PASS, 1 FAIL, 3 NOT ASSESSED); 2 when a step could not run.
"""
import argparse
import io
import json
import math
import os
import shutil
import struct
import subprocess
import sys
import time

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FORMA = os.path.join(HERE, "..", "..", "forma-asset-pipeline", "scripts")
sys.path.insert(0, FORMA)
import render_asset  # noqa: E402

AZ, EL = math.radians(45), math.radians(30)
BG = np.array([246, 233, 204])


# ------------------------------------------------------------------ glb io
def read_glb(path):
    data = open(path, "rb").read()
    jl = struct.unpack("<I", data[12:16])[0]
    j = json.loads(data[20:20 + jl])
    bl = struct.unpack("<I", data[20 + jl:24 + jl])[0]
    return j, bytearray(data[28 + jl:28 + jl + bl])


def write_glb(path, j, binc):
    while len(binc) % 4:
        binc.append(0)
    j["buffers"][0]["byteLength"] = len(binc)
    js = json.dumps(j, separators=(",", ":")).encode()
    js += b" " * (-len(js) % 4)
    with open(path, "wb") as f:
        f.write(struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(binc)))
        f.write(struct.pack("<II", len(js), 0x4E4F534A) + js)
        f.write(struct.pack("<II", len(binc), 0x004E4942) + bytes(binc))


def accessor(j, binc, i):
    a = j["accessors"][i]
    bv = j["bufferViews"][a["bufferView"]]
    dt = {5126: np.float32, 5125: np.uint32, 5123: np.uint16, 5120: np.int8, 5121: np.uint8}[a["componentType"]]
    n = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]
    off = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    arr = np.frombuffer(bytes(binc[off:off + a["count"] * n * np.dtype(dt).itemsize]), dt)
    return arr.reshape(-1, n) if n > 1 else arr


def append_view(j, binc, raw, target=None):
    while len(binc) % 4:
        binc.append(0)
    bv = {"buffer": 0, "byteOffset": len(binc), "byteLength": len(raw)}
    if target:
        bv["target"] = target
    binc += raw
    j["bufferViews"].append(bv)
    return len(j["bufferViews"]) - 1


def base_color_image(j, binc):
    mat = j["materials"][0]["pbrMetallicRoughness"]["baseColorTexture"]["index"]
    src = j["textures"][mat]["source"]
    bv = j["bufferViews"][j["images"][src]["bufferView"]]
    raw = bytes(binc[bv.get("byteOffset", 0):bv.get("byteOffset", 0) + bv["byteLength"]])
    return src, Image.open(io.BytesIO(raw)).convert("RGB")


# ------------------------------------------------------------------ steps
def unmeshopt(src, dst):
    node_modules = render_asset.ensure_three()
    dec = os.path.join(node_modules, "three", "examples", "jsm", "libs", "meshopt_decoder.module.js")
    script = open(os.path.join(HERE, "unmeshopt.mjs")).read().replace("__DECODER__", dec)
    tmp = dst + ".mjs"
    open(tmp, "w").write(script)
    try:
        subprocess.run(["node", tmp, src, dst], check=True, capture_output=True, text=True)
    finally:
        os.remove(tmp)


def mesh_arrays(j, binc):
    prim = j["meshes"][0]["primitives"][0]
    P = accessor(j, binc, prim["attributes"]["POSITION"]).astype(np.float64)
    I = accessor(j, binc, prim["indices"]).reshape(-1, 3)
    UV = accessor(j, binc, prim["attributes"]["TEXCOORD_0"]).astype(np.float64)
    return prim, P, I, UV


def project(P, yaw):
    c, s = math.cos(yaw), math.sin(yaw)
    x = P[:, 0] * c + P[:, 2] * s
    z = -P[:, 0] * s + P[:, 2] * c
    y = P[:, 1]
    r = (math.cos(AZ), 0.0, -math.sin(AZ))
    u = (-math.sin(AZ) * math.sin(EL), math.cos(EL), -math.cos(AZ) * math.sin(EL))
    d = (math.sin(AZ) * math.cos(EL), math.sin(EL), math.cos(AZ) * math.cos(EL))  # towards camera
    return x * r[0] + z * r[2], -(x * u[0] + y * u[1] + z * u[2]), x * d[0] + y * d[1] + z * d[2]


def splat(P, cols, yaw, n=192):
    sx, sy, depth = project(P, yaw)
    x0, x1, y0, y1 = sx.min(), sx.max(), sy.min(), sy.max()
    sc = (n - 1) / max(x1 - x0, y1 - y0)
    ix = ((sx - x0) * sc).astype(int)
    iy = ((sy - y0) * sc).astype(int)
    w, h = int((x1 - x0) * sc) + 1, int((y1 - y0) * sc) + 1
    img = np.zeros((h, w, 3))
    zb = np.full((h, w), -1e9)
    order = np.argsort(depth)                    # far first, near overwrite
    img[iy[order], ix[order]] = cols[order]
    zb[iy[order], ix[order]] = depth[order]
    return img, zb > -1e9


def concept_small(concept, n=192):
    im = np.asarray(Image.open(concept).convert("RGB")).astype(float)
    fg = np.abs(im - BG).sum(2) > 60
    ys, xs = np.where(fg)
    im = im[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    fg = fg[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    sc = (n - 1) / max(im.shape[:2])
    size = (int(im.shape[1] * sc) + 1, int(im.shape[0] * sc) + 1)
    return (np.asarray(Image.fromarray(im.astype(np.uint8)).resize(size)).astype(float),
            np.asarray(Image.fromarray(fg).resize(size)) > 0)


def _score(P, cols, deg, cim, cfg):
    """(score, iou, colour diff, dark overlap) of one yaw against the concept."""
    from PIL import ImageFilter
    img, fg = splat(P, cols, math.radians(deg))
    mim = np.asarray(Image.fromarray(img.astype(np.uint8)).resize(cfg.shape[::-1])).astype(float)
    m8 = Image.fromarray((fg * 255).astype(np.uint8)).resize(cfg.shape[::-1], Image.NEAREST)
    m8 = m8.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))  # close splat gaps
    mfg = np.asarray(m8) > 127
    iou = (mfg & cfg).sum() / max((mfg | cfg).sum(), 1)
    both = mfg & cfg
    cdiff = np.abs(mim[both] - cim[both]).mean() / 255 if both.any() else 1
    aspect = abs(fg.shape[0] / fg.shape[1] - cfg.shape[0] / cfg.shape[1])
    # front/back tie-breaker: dark features (doors, openings, eyes) must land where the concept's are
    lm, lc = mim.mean(2), cim.mean(2)
    dm = both & (lm < 0.6 * np.median(lm[both])) if both.any() else both
    dc = both & (lc < 0.6 * np.median(lc[both])) if both.any() else both
    dark = (dm & dc).sum() / max((dm | dc).sum(), 1)
    score = iou - 0.5 * cdiff - 0.5 * aspect + 0.5 * dark
    return round(score, 4), round(iou, 3), round(cdiff, 3), round(dark, 3)


def yaw_search(P, cols, concept):
    """Every 5 degrees, then 1-degree steps around the best, in the review camera (EL)."""
    cim, cfg = concept_small(concept)
    keep = np.random.default_rng(0).choice(len(P), min(len(P), 300000), replace=False)
    Pk, Ck = P[keep], cols[keep]
    table = [(d,) + _score(Pk, Ck, d, cim, cfg) for d in range(-180, 180, 5)]
    b0 = max(table, key=lambda r: r[1])[0]
    table += [(d,) + _score(Pk, Ck, d, cim, cfg) for d in range(b0 - 4, b0 + 5) if d != b0]
    best = max(table, key=lambda r: r[1])
    return best[0], table


def fix(j, binc, P, I, prim, yaw_deg, long_m, height_m=0):
    fn = np.cross(P[I[:, 1]] - P[I[:, 0]], P[I[:, 2]] - P[I[:, 0]])
    vn = np.zeros_like(P)
    for k in range(3):
        np.add.at(vn, I[:, k], fn)
    vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-12
    vn = vn.astype(np.float32)
    v = append_view(j, binc, vn.tobytes(), 34962)
    j["accessors"].append({"bufferView": v, "componentType": 5126, "type": "VEC3", "count": len(vn)})
    prim["attributes"]["NORMAL"] = len(j["accessors"]) - 1
    lo, hi = P.min(0), P.max(0)
    s = height_m / (hi[1] - lo[1]) if height_m else long_m / max(hi[0] - lo[0], hi[2] - lo[2])
    root_scene = j["scenes"][j.get("scene", 0)]
    mesh_node = root_scene["nodes"][0]
    j["nodes"][mesh_node].update(translation=[-(lo[0] + hi[0]) / 2 * s, -lo[1] * s, -(lo[2] + hi[2]) / 2 * s],
                                 scale=[s, s, s])
    t = math.radians(yaw_deg)
    j["nodes"].append({"name": "yaw_root", "rotation": [0, math.sin(t / 2), 0, math.cos(t / 2)],
                       "children": [mesh_node]})
    root_scene["nodes"] = [len(j["nodes"]) - 1]
    return s, (hi - lo) * s


def fg_box(path):
    im = np.asarray(Image.open(path).convert("RGB")).astype(int)
    ys, xs = np.where(np.abs(im - BG).sum(2) > 60)
    return xs.min(), ys.min(), xs.max(), ys.max()


def map_model_boxes(spec, concept, render):
    cx0, cy0, cx1, cy1 = fg_box(concept)
    mx0, my0, mx1, my1 = fg_box(render)
    sx, sy = (mx1 - mx0) / (cx1 - cx0), (my1 - my0) / (cy1 - cy0)
    for cls in spec.get("classes", {}).values() if isinstance(spec.get("classes"), dict) else []:
        rp = cls.get("regions_px")
        if rp and rp.get("concept"):
            rp["model"] = [[int(mx0 + (a - cx0) * sx), int(my0 + (b - cy0) * sy),
                            int(mx0 + (c - cx0) * sx), int(my0 + (d - cy0) * sy)]
                           for a, b, c, d in rp["concept"]]
            rp["_model_note"] = "mapped from the concept boxes through the foreground boxes (tripo_pipeline)"


def render(glb, png, hw, cy, el):
    r = subprocess.run([sys.executable, "-I", os.path.join(FORMA, "render_asset.py"), glb, png,
                        "--hw", str(hw), "--cy", str(cy), "--el", str(el), "--bg", "cream"],
                       capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError("render failed: " + r.stderr[-400:])


def render_review(glb, spec, concept, out, hw, cy, el=30):
    os.makedirs(out, exist_ok=True)
    render(glb, os.path.join(out, "full.png"), hw, cy, el)
    sp = json.loads(json.dumps(spec))
    sp.update(concept=os.path.abspath(concept), renders=["full.png"], glb=os.path.abspath(glb))
    # size is set by construction (uniform scale to --long/--height); the row checks that the
    # written GLB really has that size, with the input recorded in pipeline.json
    if "_size_m" in sp:
        sp["size_m"] = sp.pop("_size_m")
    map_model_boxes(sp, concept, os.path.join(out, "full.png"))
    json.dump(sp, open(os.path.join(out, "review_spec.json"), "w"), indent=1)
    rr = subprocess.run([sys.executable, "-I", os.path.join(FORMA, "review_asset.py"), "--spec",
                         "review_spec.json", "--out", "."], cwd=out, capture_output=True, text=True)
    return rr.returncode, json.load(open(os.path.join(out, "report.json")))


def class_means(report):
    """(class -> (concept_rgb, model_rgb)) from review_asset colour rows."""
    import re
    out = {}
    for row in report.get("rows", []):
        if row.get("group") == "colour" and row.get("verdict") in ("PASS", "FAIL"):
            m = re.findall(r"#([0-9A-Fa-f]{6})", str(row.get("value", "")))
            if len(m) >= 2:
                h = lambda s: np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], float)  # noqa: E731
                out[row["check"]] = (h(m[0]), h(m[1]))
    return out


def grade(j, binc, spec, report, gain=0.8):
    src, tex = base_color_image(j, binc)
    arr = np.asarray(tex).astype(np.float32)
    hsv = np.asarray(tex.convert("HSV")).astype(np.float32) / 255
    out = arr.copy()
    log = {}
    classes = spec.get("classes", {})
    means = class_means(report)
    # a class limited to pixel boxes in the image (regions_px, e.g. doors) has no matching
    # region in texture space: grading its HSV range would recolour other parts. Skip it.
    for name in list(means):
        cls = classes.get(name, {}) if isinstance(classes, dict) else {}
        if cls.get("regions_px") or cls.get("gate") is False:
            log[name] = {"skipped": "regions_px or ungated class: not graded in texture space"}
            del means[name]
    # masks overlap (roof and door hues share a range): each texel is graded once, by the
    # matching class whose model mean colour is nearest to it
    owner = np.full(arr.shape[:2], -1, np.int8)
    best = np.full(arr.shape[:2], np.inf, np.float32)
    names = list(means)
    for k, name in enumerate(names):
        cls = classes.get(name, {}) if isinstance(classes, dict) else {}
        hr = (cls.get("hsv") or {})
        mask = np.ones(arr.shape[:2], bool)
        for key, ch in (("h", 0), ("s", 1), ("v", 2)):
            if key in hr:
                lo, hi = hr[key]
                if key == "h" and lo > hi:
                    mask &= (hsv[..., ch] >= lo) | (hsv[..., ch] <= hi)
                else:
                    mask &= (hsv[..., ch] >= lo) & (hsv[..., ch] <= hi)
        dist = np.abs(arr - means[name][1]).sum(2)
        take = mask & (dist < best)
        owner[take] = k
        best[take] = dist[take]
    for k, name in enumerate(names):
        c, m = means[name]
        mask = owner == k
        ratio = np.clip(1 + gain * (c / np.maximum(m, 1) - 1), 0.6, 1.6)
        out[mask] = out[mask] * ratio
        log[name] = {"texels": int(mask.sum()), "ratio": ratio.round(3).tolist()}
    buf = io.BytesIO()
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(buf, "JPEG", quality=92)
    v = append_view(j, binc, buf.getvalue())
    j["images"][src] = {"bufferView": v, "mimeType": "image/jpeg", "name": "basecolor_graded"}
    return log


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("raw")
    ap.add_argument("--concept", required=True)
    ap.add_argument("--spec", required=True)
    ap.add_argument("--long", type=float, default=0, help="longest horizontal side in metres (buildings, props)")
    ap.add_argument("--height", type=float, default=0, help="total height in metres (characters); use instead of --long")
    ap.add_argument("--out", required=True)
    ap.add_argument("--yaw", default="auto")
    ap.add_argument("--hw", default="auto")
    ap.add_argument("--cy", default="auto")
    ap.add_argument("--el", default="auto", help="review elevation: auto = 10 for characters (D-033), 30 otherwise")
    ap.add_argument("--no-grade", action="store_true")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    log = {"raw": a.raw, "t": {}}
    t0 = time.time()
    try:
        plain = os.path.join(a.out, "_plain.glb")
        unmeshopt(a.raw, plain)
        log["t"]["unmeshopt"] = round(time.time() - t0, 1)
        j, binc = read_glb(plain)
        os.remove(plain)
        prim, P, I, UV = mesh_arrays(j, binc)
        _, tex = base_color_image(j, binc)
        tarr = np.asarray(tex)
        uvx = np.clip((UV[:, 0] % 1) * (tarr.shape[1] - 1), 0, tarr.shape[1] - 1).astype(int)
        uvy = np.clip((UV[:, 1] % 1) * (tarr.shape[0] - 1), 0, tarr.shape[0] - 1).astype(int)
        cols = tarr[uvy, uvx].astype(float)
        ext = P.max(0) - P.min(0)
        tall0 = ext[1] > max(ext[0], ext[2])
        global EL
        EL = math.radians(float(a.el) if a.el != "auto" else (10.0 if tall0 else 30.0))
        if a.yaw == "auto":
            yaw, table = yaw_search(P, cols, a.concept)
            log["yaw_table"] = table
        else:
            yaw = float(a.yaw)
        log["yaw"] = yaw
        log["t"]["yaw"] = round(time.time() - t0, 1)
        if not (a.long or a.height):
            raise ValueError("give --long (buildings, props) or --height (characters)")
        scale, size = fix(j, binc, P, I, prim, yaw, a.long, a.height)
        log.update(scale=round(scale, 4), size_m=size.round(3).tolist(), triangles=int(len(I)))
        tall = size[1] > max(size[0], size[2])                       # characters: fit by height
        fit = 0.85 * size[1] if tall else 0.62 * max(size[0], size[2]) + 0.05 * max(size)
        hw = float(a.hw) if a.hw != "auto" else round(fit, 2)
        cy = float(a.cy) if a.cy != "auto" else round((0.5 if tall else 0.35) * size[1], 2)
        # D-033: characters are drawn as eye-level sheets, so they are reviewed at el 10;
        # buildings and props keep the locked el 30. The game view (el 30) is always rendered.
        el = float(a.el) if a.el != "auto" else (10.0 if tall else 30.0)
        if el != 30 and a.hw == "auto":
            hw = round(0.75 * size[1], 2)
        log.update(hw=hw, cy=cy, el=el)
        fixed = os.path.join(a.out, "fixed.glb")
        write_glb(fixed, j, bytearray(binc))
        spec = json.load(open(a.spec))
        # size row: the expected world size is computed here from the raw mesh box (centre,
        # scale by --long/--height, rotate by the yaw), independently of the node transforms
        # written into the GLB. glb_stats measures the written GLB the same way (box corners
        # through the node transforms), so a wrong scale or yaw in the file fails this row.
        # --height is also pinned as the y value.
        lo0, hi0 = P.min(0), P.max(0)
        Q = np.array([[x, y, z] for x in (lo0[0], hi0[0]) for y in (lo0[1], hi0[1])
                      for z in (lo0[2], hi0[2])])
        Q = (Q - (lo0 + hi0) / 2) * scale
        t = math.radians(yaw)
        qx = math.cos(t) * Q[:, 0] + math.sin(t) * Q[:, 2]
        qz = -math.sin(t) * Q[:, 0] + math.cos(t) * Q[:, 2]
        gs = [float(qx.max() - qx.min()), float(Q[:, 1].max() - Q[:, 1].min()), float(qz.max() - qz.min())]
        if a.height:
            gs[1] = a.height
        gs = [round(g, 4) for g in gs]
        log["size_world_expected_m"] = gs
        spec["_size_m"] = gs
        code, rep = render_review(fixed, spec, a.concept, os.path.join(a.out, "review_fix"), hw, cy, el)
        log["t"]["review_fix"] = round(time.time() - t0, 1)
        log["verdict_fix"] = code
        final_dir = os.path.join(a.out, "review_fix")
        if not a.no_grade:
            log["grade"] = grade(j, binc, spec, rep)
            graded = os.path.join(a.out, "graded.glb")
            write_glb(graded, j, bytearray(binc))
            code, rep = render_review(graded, spec, a.concept, os.path.join(a.out, "review_graded"), hw, cy, el)
            log["t"]["review_graded"] = round(time.time() - t0, 1)
            final_dir = os.path.join(a.out, "review_graded")
        if el != 30:
            gv_glb = os.path.join(a.out, "graded.glb" if not a.no_grade else "fixed.glb")
            render(gv_glb, os.path.join(a.out, "game_view_el30.png"), round(0.85 * size[1], 2), cy, 30)
        log["verdict"] = {0: "PASS", 1: "FAIL", 3: "NOT ASSESSED"}.get(code, str(code))
        log["final_review"] = final_dir
    except Exception as e:  # noqa: BLE001 — a step that could not run is NOT ASSESSED, never PASS
        log["error"] = f"{type(e).__name__}: {e}"
        json.dump(log, open(os.path.join(a.out, "pipeline.json"), "w"), indent=1)
        print("NOT ASSESSED:", log["error"], file=sys.stderr)
        return 2
    json.dump(log, open(os.path.join(a.out, "pipeline.json"), "w"), indent=1)
    print(f"yaw {log['yaw']} | scale {log['scale']} | size {log['size_m']} | {log['verdict']} | "
          f"{log['t']} s | review: {log['final_review']}")
    return code


if __name__ == "__main__":
    sys.exit(main())

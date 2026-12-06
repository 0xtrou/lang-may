#!/usr/bin/env python3
"""Automatic review of one 3D asset render against its concept image (Làng Mây).

Usage:
    python3 -I review_asset.py --spec review_spec.json --out <dir>
    python3 -I review_asset.py --concept c.png --render r.png [--render r2.png] [--glb m.glb] --out <dir>

Inputs (spec keys or flags; flags override the spec):
    concept      concept image (the target)            REQUIRED
    renders      list of model renders from the standard viewer (first one is measured)
    glb          model file for triangle count, size and pivot
    tri_min      triangle floor for the source model, default 500000 (owner rules D-024, D-025)
    tri_max      information only since D-024 (source models are never trimmed)
    size_m       expected [x, y_up, z] in metres (tolerance size_tol_pct, default 10)
    classes      colour classes, see templates/review_spec.json
    de_max        colour difference limit, CIE76 dE in Lab, default 12
    dl_max        lightness difference limit, |dL| in Lab L units (0-100), default 10
                  (calibrated on the owner-approved rice paddy lv1, D-022: worst gated
                  class dE 11.7, dL -9.3. Per-channel % is printed for information only:
                  it exaggerates low channels, e.g. blue in warm earth.)
    silhouette_iou_min default 0.80
    aspect_tol_pct     default 10
    geom_tol           class bbox tolerance (fraction of foreground width), default 0.08
    bg_threshold       sum |RGB - background| above which a pixel is foreground, default 60

Outputs in --out:
    cmp.png          concept | render(s), same height, labelled
    overlay.png      50 % blend after aligning foreground boxes
    silhouette.png   grey = both, red = concept only, blue = model only
    palette.png      6 dominant colours, concept row over model row
    report.md, report.json

Verdict ranking: FAIL > NOT ASSESSED > PASS. A check that could not run is
NOT ASSESSED with its reason, never PASS. The automatic verdict is only half
of the review: the reviewer still fills the visual checklist in report.md.
Exit code: 0 PASS, 1 FAIL, 3 NOT ASSESSED.
"""
import argparse
import colorsys
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glb_stats  # noqa: E402

PASS, FAIL, NA, INFO = "PASS", "FAIL", "NOT ASSESSED", "INFO"
RANK = {INFO: 0, PASS: 0, NA: 1, FAIL: 2}
WORK_W = 1400


# ----------------------------------------------------------------------------- images
def load_rgb(path):
    if not path or not os.path.exists(path):
        raise FileNotFoundError(f"missing: {path}")
    with open(path, "rb") as fh:
        if fh.read(40).startswith(b"version https://git-lfs"):
            raise ValueError(f"{path} is a Git LFS pointer; run git lfs pull")
    im = Image.open(path).convert("RGB")
    if im.width != WORK_W:
        im = im.resize((WORK_W, round(im.height * WORK_W / im.width)), Image.LANCZOS)
    return im


def background(arr):
    h, w, _ = arr.shape
    k = max(4, min(h, w) // 50)
    corners = np.concatenate([arr[:k, :k], arr[:k, -k:], arr[-k:, :k], arr[-k:, -k:]]).reshape(-1, 3)
    return np.median(corners, axis=0)


def fg_mask(arr, thr, mask_file=None):
    """Foreground of an image. A render keyed by render_asset.py has a sidecar
    <name>.mask.png with the true background (flood fill from the border); use it, so
    a model part close to the background colour (cream hat, pale wall) stays object.
    Without a sidecar (concept images, raw renders) fall back to the colour threshold."""
    if mask_file and os.path.exists(mask_file):
        m = np.array(Image.open(mask_file).convert("L")) > 127
        if m.shape == arr.shape[:2]:
            return m
    return np.abs(arr.astype(int) - background(arr)).sum(axis=2) > thr


def bbox(mask):
    ys, xs = np.nonzero(mask)
    if len(xs) < 100:
        return None
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def crop_norm(im, mask, box, size):
    """Crop the foreground box and scale it to `size` (w, h)."""
    c = im.crop(box).resize(size, Image.LANCZOS)
    m = Image.fromarray((mask[box[1]:box[3], box[0]:box[2]] * 255).astype(np.uint8)).resize(size, Image.NEAREST)
    return c, np.array(m) > 127


# ----------------------------------------------------------------------------- colour
def rgb_to_lab(rgb):
    c = rgb.astype(float) / 255.0
    c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    m = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ m.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def kmeans(px, k=6, iters=25, seed=7):
    rng = np.random.default_rng(seed)
    if len(px) > 40000:
        px = px[rng.choice(len(px), 40000, replace=False)]
    lab = rgb_to_lab(px)
    cent = lab[rng.choice(len(lab), k, replace=False)]
    for _ in range(iters):
        lbl = np.argmin(((lab[:, None] - cent[None]) ** 2).sum(-1), 1)
        cent = np.array([lab[lbl == i].mean(0) if np.any(lbl == i) else cent[i] for i in range(k)])
    lbl = np.argmin(((lab[:, None] - cent[None]) ** 2).sum(-1), 1)
    out = []
    for i in range(k):
        sel = lbl == i
        if sel.any():
            out.append((px[sel].mean(0), cent[i], sel.mean()))
    return sorted(out, key=lambda t: -t[2])


def hsv_arr(arr):
    f = arr.astype(float) / 255.0
    mx, mn = f.max(-1), f.min(-1)
    d = mx - mn
    s = np.where(mx > 0, d / np.maximum(mx, 1e-6), 0)
    r, g, b = f[..., 0], f[..., 1], f[..., 2]
    h = np.zeros_like(mx)
    dd = np.maximum(d, 1e-6)
    h = np.where(mx == r, ((g - b) / dd) % 6, h)
    h = np.where(mx == g, (b - r) / dd + 2, h)
    h = np.where(mx == b, (r - g) / dd + 4, h)
    h = np.where(d == 0, 0, h) / 6.0
    return h, s, mx


def class_mask(arr, fg, spec, which=None):
    """Mask for one colour class inside the foreground (coords normalised to the box)."""
    h, s, v = hsv_arr(arr)
    m = fg.copy()
    hsv = spec.get("hsv", {})
    for key, ch in (("h", h), ("s", s), ("v", v)):
        if key in hsv:
            lo, hi = hsv[key]
            if key == "h" and lo > hi:  # wraps through red
                m &= (ch >= lo) | (ch <= hi)
            else:
                m &= (ch >= lo) & (ch <= hi)
    H, W = fg.shape
    if "region" in spec:
        x0, y0, x1, y1 = spec["region"]
        rm = np.zeros_like(fg)
        rm[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = True
        m &= rm
    rp = (spec.get("regions_px") or {}).get(which) if which else None
    if rp:                                   # per-image pixel boxes (measured on each image), union; same rule for concept and model
        rm = np.zeros_like(fg)
        for x0, y0, x1, y1 in rp:
            rm[int(y0):int(y1), int(x0):int(x1)] = True
        m &= rm
    if "exclude_region" in spec:
        x0, y0, x1, y1 = spec["exclude_region"]
        m[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)] = False
    if spec.get("split") in ("lit", "dark") and m.sum() > 1:
        med = np.median(v[m])
        m &= (v >= med) if spec["split"] == "lit" else (v < med)
    return m


# ----------------------------------------------------------------------------- checks
class Report:
    def __init__(self):
        self.rows = []
        self.fixes = []

    def add(self, group, name, value, threshold, verdict, note=""):
        self.rows.append(dict(group=group, check=name, value=value, threshold=threshold, verdict=verdict, note=note))

    def verdict(self):
        if not self.rows:
            return NA
        return max((r["verdict"] for r in self.rows), key=RANK.get)


def lch_words(la, lb):
    """Lightness, chroma and hue difference of model (lb) against concept (la), plus plain words.

    Warm materials under the standard sun read more orange than their sRGB value
    suggests; these words say which way the model is off so the fix goes the right way.
    """
    ca, cb = float(np.hypot(*la[1:])), float(np.hypot(*lb[1:]))
    ha = float(np.degrees(np.arctan2(la[2], la[1])))
    hb = float(np.degrees(np.arctan2(lb[2], lb[1])))
    dh = (hb - ha + 180) % 360 - 180          # + = toward yellow/green, - = toward red/orange (for warm hues)
    dL = float(lb[0] - la[0])
    w = []
    if abs(dL) >= 4:
        w.append("lighter" if dL > 0 else "darker")
    if abs(cb - ca) >= 5:
        w.append("more saturated" if cb > ca else "duller")
    if abs(dh) >= 6 and min(ca, cb) >= 8:
        w.append("hue toward yellow/green" if dh > 0 else "hue toward red/orange")
    return {"dC": cb - ca, "dh": dh, "words": ", ".join(w) or "close"}


def silhouette_sides(cm, mm, min_share=0.03):
    """Share of concept-only and model-only pixels in each outer third of the box."""
    h, w = cm.shape
    total = max((cm | mm).sum(), 1)
    sides = {"top": (slice(0, h // 3), slice(None)), "bottom": (slice(2 * h // 3, h), slice(None)),
             "left": (slice(None), slice(0, w // 3)), "right": (slice(None), slice(2 * w // 3, w))}
    miss, extra = {}, {}
    for k, s in sides.items():
        miss[k] = float((cm[s] & ~mm[s]).sum()) / total
        extra[k] = float((mm[s] & ~cm[s]).sum()) / total
    fmt = lambda d: ", ".join(f"{k} {v * 100:.0f}%" for k, v in sorted(d.items(), key=lambda kv: -kv[1]) if v >= min_share) or "none"
    text = f"concept-only: {fmt(miss)} | model-only: {fmt(extra)}"
    big_miss = [k for k, v in miss.items() if v >= 2 * min_share]
    big_extra = [k for k, v in extra.items() if v >= 2 * min_share]
    hint = ""
    if big_miss:
        hint += f"model is missing shape at the {', '.join(big_miss)} (the concept is bigger or taller there). "
    if big_extra:
        hint += f"model has extra shape at the {', '.join(big_extra)}."
    return {"text": text, "hint": hint.strip()}



def texture_scales(arr, mask, fine=8, coarse=32, cover=0.8):
    """Surface variation of a class at two scales, in Lab L units.

    fine:   median std of L inside fine x fine windows fully in the mask (grain, speckle, joints).
    coarse: std of the mean L of coarse x coarse blocks that are >= cover inside the mask
            (mottling, stains, patches). An 8 px metric alone misses large lime patches.
    Returns (fine, n_fine, coarse, n_coarse); a value is None when fewer than 10 windows fit.
    """
    L = rgb_to_lab(arr.reshape(-1, 3).astype(float)).reshape(arr.shape[:2] + (3,))[..., 0]
    h, w = mask.shape
    f = []
    for y in range(0, h - fine + 1, fine):
        for x in range(0, w - fine + 1, fine):
            if mask[y:y + fine, x:x + fine].all():
                f.append(L[y:y + fine, x:x + fine].std())
    c = []
    for y in range(0, h - coarse + 1, coarse):
        for x in range(0, w - coarse + 1, coarse):
            m = mask[y:y + coarse, x:x + coarse]
            if m.mean() >= cover:
                c.append(L[y:y + coarse, x:x + coarse][m].mean())
    fv = float(np.median(f)) if len(f) >= 10 else None
    cv = float(np.std(c)) if len(c) >= 10 else None
    return fv, len(f), cv, len(c)

def pct(a, b):
    return round(100.0 * (b - a) / max(a, 1.0), 1)


def check_geometry(rep, cfg, glb):
    if not glb:
        rep.add("mesh", "triangles", "-", "-", NA, "no glb given")
        return None
    try:
        s = glb_stats.stats(glb)
    except Exception as e:  # noqa: BLE001
        rep.add("mesh", "triangles", "-", "-", NA, f"cannot read glb: {e}")
        return None
    # D-024/D-025 (owner): every source model has at least 500k triangles and is never reduced to
    # fit a ceiling. tri_min is a floor; tri_max is information only (runtime comes after the spike).
    tmin = cfg.get("tri_min", 500000)
    v = PASS if s["triangles"] >= tmin else FAIL
    rep.add("mesh", "triangles (source floor, D-025)", f"{s['triangles']:,}", f">= {tmin:,}", v)
    if v == FAIL:
        rep.fixes.append(f"Triangles {s['triangles']:,} under the {tmin:,} floor (D-025): add real detail "
                         "(leaf curvature, veins, bamboo nodes, lashings, strand fringes), never flat cards.")
    if cfg.get("tri_max") is not None:
        rep.add("mesh", "triangles vs old ceiling", f"{s['triangles']:,}", f"info: {cfg['tri_max']:,}", INFO,
                "D-024: source is not trimmed to a ceiling")
    if s["bounds_min"] is None:
        rep.add("mesh", "pivot at ground", "-", "min y = 0 ± 0.01", NA, "no bounds in accessors")
    else:
        y0 = s["bounds_min"][1]
        v = PASS if abs(y0) <= 0.01 else FAIL
        rep.add("mesh", "pivot at ground", f"min y {y0}", "|min y| <= 0.01 m", v)
        if v == FAIL:
            rep.fixes.append(f"Lowest point y = {y0} m: move the model so it touches y = 0 (pivot = ground contact).")
        exp = cfg.get("size_m")
        if exp is None:
            rep.add("mesh", "size m", str(s["size_m"]), "size_m not set", NA, "set size_m in the spec")
        else:
            tol = cfg.get("size_tol_pct", 10)
            diffs = [pct(e, a) if e else 0.0 for e, a in zip(exp, s["size_m"])]
            v = PASS if all(abs(d) <= tol for d in diffs) else FAIL
            rep.add("mesh", "size m (x, y-up, z)", str(s["size_m"]), f"{exp} ± {tol}%", v, f"diff % {diffs}")
            if v == FAIL:
                rep.fixes.append(f"Size {s['size_m']} vs expected {exp} (diff % {diffs}).")
    rep.add("mesh", "materials", len(s["materials"]), "info", PASS, ", ".join(s["materials"][:12]))
    return s


def run(cfg, out):
    os.makedirs(out, exist_ok=True)
    rep = Report()
    thr = cfg.get("bg_threshold", 60)
    renders = [r for r in cfg.get("renders", []) if r]

    # ---- inputs
    try:
        concept = load_rgb(cfg.get("concept"))
    except Exception as e:  # noqa: BLE001
        concept = None
        rep.add("input", "concept image", "-", "required", NA, str(e))
    model_ims = []
    for r in renders:
        try:
            g_ = cfg.get("glb")
            if g_ and os.path.exists(g_) and os.path.exists(r) and os.path.getmtime(r) < os.path.getmtime(g_):
                rep.add("input", f"render {os.path.basename(r)}", "-", "newer than glb", NA, "render older than glb: re-render before reviewing")
                continue                                  # stale render: never measure it (SKILL obligation 1)
            model_ims.append((r, load_rgb(r)))
        except Exception as e:  # noqa: BLE001
            rep.add("input", f"render {os.path.basename(r)}", "-", "required", NA, str(e))
    if not renders:
        rep.add("input", "render", "-", "required", NA, "no render given")

    glb_info = check_geometry(rep, cfg, cfg.get("glb"))

    if concept is None or not model_ims:
        for g in ("silhouette", "colour"):
            rep.add(g, "all", "-", "-", NA, "needs concept and at least one render")
        return finish(rep, cfg, out, glb_info)

    # ---- comparison sheet
    H = 760
    tiles = [("CONCEPT", concept)] + [(os.path.basename(p), im) for p, im in model_ims]
    tiles = [(t, im.resize((round(im.width * H / im.height), H))) for t, im in tiles]
    sheet = Image.new("RGB", (sum(im.width for _, im in tiles), H + 40), (246, 233, 204))
    dr = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 24)
    except OSError:
        font = ImageFont.load_default()
    x = 0
    for t, im in tiles:
        sheet.paste(im, (x, 40))
        dr.text((x + 12, 8), t, fill=(60, 40, 30), font=font)
        x += im.width
    sheet.save(os.path.join(out, "cmp.png"))

    # ---- align foreground boxes
    model_path, model = model_ims[0]
    ca, ma = np.array(concept), np.array(model)
    sidecar = os.path.splitext(model_path)[0] + ".mask.png"
    cfm, mfm = fg_mask(ca, thr), fg_mask(ma, thr, sidecar)
    rep.add("silhouette", "model foreground source", "render sidecar mask" if os.path.exists(sidecar)
            else f"colour threshold {thr}", "info", INFO, "sidecar = true background from render_asset keying")
    cb, mb = bbox(cfm), bbox(mfm)
    if cb is None or mb is None:
        rep.add("silhouette", "foreground", "-", "-", NA,
                "could not separate object from background (raise/lower bg_threshold)")
        return finish(rep, cfg, out, glb_info)
    cw, ch = cb[2] - cb[0], cb[3] - cb[1]
    size = (cw, ch)
    cc, cm = crop_norm(concept, cfm, cb, size)
    mc, mm = crop_norm(model, mfm, mb, size)

    # overlay
    ov = concept.copy()
    ov.paste(Image.blend(cc, mc, 0.5), cb[:2])
    ov.save(os.path.join(out, "overlay.png"))

    # silhouette
    sil = np.full((ch, cw, 3), 246, np.uint8)
    sil[cm & mm] = (150, 150, 150)
    sil[cm & ~mm] = (220, 60, 60)
    sil[~cm & mm] = (60, 90, 220)
    Image.fromarray(sil).save(os.path.join(out, "silhouette.png"))
    iou = (cm & mm).sum() / max((cm | mm).sum(), 1)
    imin = cfg.get("silhouette_iou_min", 0.80)
    v = PASS if iou >= imin else FAIL
    rep.add("silhouette", "IoU after box alignment", round(float(iou), 3), f">= {imin}", v)
    if v == FAIL:
        rep.fixes.append(f"Silhouette IoU {iou:.2f}: see silhouette.png; red = concept only (missing in model), "
                         "blue = model only (extra in model).")
    # where the mismatch sits, in words, so nobody has to guess "too big" vs "too small" from the picture
    where = silhouette_sides(cm, mm)
    rep.add("silhouette", "mismatch by side (share of box)", where["text"], "info", INFO,
            "concept-only = model is missing shape there; model-only = model has extra shape there")
    if where["hint"]:
        rep.fixes.append("Silhouette by side: " + where["hint"])
    asp_c = ch / cw
    asp_m = (mb[3] - mb[1]) / (mb[2] - mb[0])
    atol = cfg.get("aspect_tol_pct", 10)
    d = pct(asp_c, asp_m)
    v = PASS if abs(d) <= atol else FAIL
    note_ = f"{d:+}%"
    if not cfg.get("aspect_gate", True):            # explicit exception: shown as INFO with the reason, never hidden
        note_ += f" info only ({v} if gated): " + cfg.get("aspect_note", "aspect not gated")
        v = INFO
    rep.add("silhouette", "box height / width", f"concept {asp_c:.3f} model {asp_m:.3f}", f"± {atol}%", v, note_)
    if v == FAIL:
        rep.fixes.append(f"Overall height/width {d:+}% vs concept: object is {'too tall' if d > 0 else 'too flat'} "
                         "(check wall height, vertical parts) — or the camera is not the standard one.")

    # ---- palette (always runs; does not gate)
    cpal, mpal = kmeans(np.array(cc)[cm]), kmeans(np.array(mc)[mm])
    pal = Image.new("RGB", (6 * 120, 2 * 80 + 10), (255, 255, 255))
    pd = ImageDraw.Draw(pal)
    for row, P in enumerate((cpal, mpal)):
        for i, (rgb, _lab, w) in enumerate(P[:6]):
            pd.rectangle([i * 120, row * 90, i * 120 + 116, row * 90 + 78], fill=tuple(int(c) for c in rgb))
            pd.text((i * 120 + 4, row * 90 + 4), f"{w * 100:.0f}%", fill=(0, 0, 0))
    pal.save(os.path.join(out, "palette.png"))
    worst = 0.0
    for rgb, lab, w in cpal:
        if w < 0.05:
            continue
        dE = min(float(np.sqrt(((lab - l2) ** 2).sum())) for _, l2, _ in mpal)
        worst = max(worst, dE)
        rep.add("palette", f"concept colour #{''.join(f'{int(c):02X}' for c in rgb)} ({w * 100:.0f}%)",
                f"nearest model dE {dE:.1f}", "info (dE <= 10 good, > 20 wrong hue)", PASS)

    # ---- colour classes
    classes = cfg.get("classes") or {}
    if not classes:
        rep.add("colour", "classes", "-", "spec.classes", NA,
                "no colour classes in the spec: per-part colour is unchecked")
    de_max = cfg.get("de_max", 12)
    dl_max = cfg.get("dl_max", 10)
    gtol = cfg.get("geom_tol", 0.08)
    carr, marr = np.array(cc), np.array(mc)
    for name, spec in classes.items():
        a = class_mask(carr, cm, spec, 'concept')
        b = class_mask(marr, mm, spec, 'model')
        min_px = spec.get("min_pixels", 400)
        if a.sum() < min_px or b.sum() < min_px:
            rep.add("colour", name, f"pixels concept {int(a.sum())} model {int(b.sum())}", f">= {min_px} px", NA,
                    "class not found in one image; fix the hsv/region in the spec or the part is missing")
            continue
        ta, tb = carr[a].mean(0), marr[b].mean(0)
        la, lb = rgb_to_lab(ta[None])[0], rgb_to_lab(tb[None])[0]
        dE = float(np.sqrt(((la - lb) ** 2).sum()))
        dL = float(lb[0] - la[0])
        diffs = [float(pct(x, y)) for x, y in zip(ta, tb)]
        gate = spec.get("gate", True)
        ok = dE <= de_max and abs(dL) <= dl_max
        v = (PASS if ok else FAIL) if gate else INFO
        hexa = "#" + "".join(f"{int(c):02X}" for c in ta)
        hexb = "#" + "".join(f"{int(c):02X}" for c in tb)
        lch = lch_words(la, lb)
        rep.add("colour", name, f"concept {hexa} model {hexb}", f"dE <= {de_max}, |dL| <= {dl_max}", v,
                f"dE {dE:.1f}, dL {dL:+.1f}, dC {lch['dC']:+.1f}, dh {lch['dh']:+.0f} deg ({lch['words']}), "
                f"R,G,B % {diffs}" + ("" if gate else " (info only: " + spec.get("why", "not gated") + ")"))
        if v == FAIL:
            if abs(dL) > dl_max:
                hint = f"make it {'brighter' if dL < 0 else 'darker'} (dL {dL:+.1f}); model reads {lch['words']}"
            else:
                hint = f"model reads {lch['words']}: fix hue/saturation (dC {lch['dC']:+.1f}, dh {lch['dh']:+.0f} deg)"
            rep.fixes.append(f"{name}: model {hexb} vs concept {hexa}: {hint}. Edit the sRGB value in kit_lib "
                             "(Forma converts sRGB to linear once), never the viewer.")
        # surface variation (aged look): fine grain and coarse mottling, concept vs model
        if spec.get("texture", True):
            tol = cfg.get("texture_tol_pct", 25)
            tgate = cfg.get("texture_gate", False) and gate
            cpx = int((cfg.get("coarse_px") or {}).get(name, 32))      # per-class coarse block size (small objects, e.g. doors); the +-tol is unchanged
            ca, cb = texture_scales(carr, a, coarse=cpx), texture_scales(marr, b, coarse=cpx)
            for label, i, n in (("fine 8px", 0, 1), (f"coarse {cpx}px", 2, 3)):
                if ca[i] is None or cb[i] is None:
                    # an ungated row that could not run says so, but cannot hold the verdict
                    rep.add("texture", f"{name} {label}", f"windows concept {ca[n]} model {cb[n]}", ">= 10",
                            NA if tgate else INFO,
                            ("" if tgate else "not measured (info row): ") +
                            "too few windows inside the class mask: render a close-up of this surface")
                    continue
                d = pct(ca[i], cb[i])
                tv = (PASS if abs(d) <= tol else FAIL) if tgate else INFO
                note = f"{d:+}%" + ("" if tgate else
                                    f" info only ({'PASS' if abs(d) <= tol else 'FAIL'} if gated): set texture_gate true")
                rep.add("texture", f"{name} {label}", f"concept {ca[i]:.2f} model {cb[i]:.2f} (L std)",
                        f"± {tol}%", tv, note)
                if tv == FAIL:
                    rep.fixes.append(f"{name}: {label} surface variation {d:+}% vs concept "
                                     f"({'too smooth' if d < 0 else 'too busy'}).")
        # where the class sits and how big it is, in foreground-box units
        if spec.get("geometry", spec.get("split") is None):
            def g(m):
                ys, xs = np.nonzero(m)
                return np.array([xs.mean() / cw, ys.mean() / ch, (np.percentile(ys, 95) - np.percentile(ys, 5)) / cw,
                                 m.sum() / max(1, m.size)])
            ga, gb = g(a), g(b)
            dg = gb - ga
            v = PASS if max(abs(dg[:3])) <= gtol else FAIL
            if not spec.get("gate", True):          # not gated: report the value as INFO with the reason, never hide it
                v_raw, v = v, INFO
            rep.add("proportion", f"{name} centre x,y / height / area",
                    f"concept {np.round(ga, 3).tolist()} model {np.round(gb, 3).tolist()}", f"± {gtol} of width", v,
                    ("" if spec.get("gate", True) else f"info only ({v_raw} if gated): " + spec.get("why", "not gated")))
            if v == FAIL:
                parts = []
                if abs(dg[1]) > gtol:
                    parts.append(f"sits {'lower' if dg[1] > 0 else 'higher'} by {abs(dg[1]):.2f}")
                if abs(dg[0]) > gtol:
                    parts.append(f"shifted {'right' if dg[0] > 0 else 'left'} by {abs(dg[0]):.2f}")
                if abs(dg[2]) > gtol:
                    parts.append(f"{'taller' if dg[2] > 0 else 'shorter'} by {abs(dg[2]):.2f}")
                rep.fixes.append(f"{name}: {', '.join(parts)} (fractions of plot width).")

    # ---- user measurements (pixel boxes measured by the reviewer)
    for m in cfg.get("measurements", []):
        if "model" not in m or "concept" not in m:
            rep.add("proportion", m.get("name", "measurement"), "-", "-", NA, "needs concept and model values")
            continue
        if not m.get("model_source"):
            # a typed model value with no record of how it was measured is a claim, not a measurement
            rep.add("proportion", m["name"], f"concept {m['concept']} model {m['model']}", "-", NA,
                    "no model_source: measure the render with concept_probe.py and record the command")
            continue
        d = pct(m["concept"], m["model"])
        t = m.get("tol_pct", 10)
        v = PASS if abs(d) <= t else FAIL
        rep.add("proportion", m["name"], f"concept {m['concept']} model {m['model']}", f"± {t}%", v, f"{d:+}%")
        if v == FAIL:
            rep.fixes.append(f"{m['name']}: {d:+}% vs concept.")
    return finish(rep, cfg, out, glb_info)


VISUAL = [
    "Silhouette reads as the same object as the concept at the 45° camera",
    "Every concept part present (list missing ones as fixes)",
    "No floating or detached parts (roofs, hats, discs, leaves)",
    "Parts face the right way (baskets open side up, roofs pitched down)",
    "Detail density matches (no bare flat areas the concept fills)",
    "Era check: nothing outside material-bible 199x rules",
    "Kit reuse: repeated parts come from kit_lib, not re-modelled",
]


def finish(rep, cfg, out, glb_info):
    verdict = rep.verdict()
    name = cfg.get("asset", "asset")
    lines = [f"# Review: {name}", "", f"**Automatic verdict: {verdict}** (FAIL > NOT ASSESSED > PASS)", ""]
    na = [r for r in rep.rows if r["verdict"] == NA]
    if na:
        lines.append("Not assessed: " + "; ".join(f"{r['group']}/{r['check']} ({r['note']})" for r in na))
        lines.append("")
    lines += ["| Group | Check | Value | Threshold | Verdict | Note |", "|---|---|---|---|---|---|"]
    for r in rep.rows:
        lines.append(f"| {r['group']} | {r['check']} | {r['value']} | {r['threshold']} | {r['verdict']} | {r['note']} |")
    lines += ["", "## Fix list (automatic)", ""]
    lines += [f"{i}. {f}" for i, f in enumerate(rep.fixes, 1)] or ["(none)"]
    lines += ["", "## Visual checklist (reviewer fills; each line PASS / FAIL + reason)", ""]
    lines += [f"- [ ] {v}: NOT ASSESSED" for v in VISUAL]
    lines += ["", "Images: cmp.png, overlay.png, silhouette.png, palette.png", ""]
    with open(os.path.join(out, "report.md"), "w") as fh:
        fh.write("\n".join(lines))
    with open(os.path.join(out, "report.json"), "w") as fh:
        json.dump({"asset": name, "verdict": verdict, "rows": rep.rows, "fixes": rep.fixes, "glb": glb_info},
                  fh, indent=2, default=str)
    print("\n".join(lines[:4 + (2 if na else 0)]))
    for r in rep.rows:
        if r["group"] != "palette":
            print(f"  {r['verdict']:13s} {r['group']}/{r['check']}: {r['value']} [{r['threshold']}] {r['note']}")
    for i, f in enumerate(rep.fixes, 1):
        print(f"  fix {i}. {f}")
    print(f"report: {os.path.join(out, 'report.md')}")
    return {PASS: 0, FAIL: 1, NA: 3}[verdict]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--spec")
    ap.add_argument("--concept")
    ap.add_argument("--render", action="append")
    ap.add_argument("--glb")
    ap.add_argument("--tri-max", type=int)
    ap.add_argument("--tri-min", type=int)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cfg = {}
    base = "."
    if a.spec:
        with open(a.spec) as fh:
            cfg = json.load(fh)
        base = os.path.dirname(os.path.abspath(a.spec))
        for k in ("concept", "glb"):
            if cfg.get(k) and not os.path.isabs(cfg[k]):
                cfg[k] = os.path.join(base, cfg[k])
        cfg["renders"] = [r if os.path.isabs(r) else os.path.join(base, r) for r in cfg.get("renders", [])]
    if a.concept:
        cfg["concept"] = a.concept
    if a.render:
        cfg["renders"] = a.render
    if a.glb:
        cfg["glb"] = a.glb
    if a.tri_max is not None:
        cfg["tri_max"] = a.tri_max
    if a.tri_min is not None:
        cfg["tri_min"] = a.tri_min
    sys.exit(run(cfg, a.out))


if __name__ == "__main__":
    main()

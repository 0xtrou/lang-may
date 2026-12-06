#!/usr/bin/env python3
"""Make a light web-preview GLB from a pipeline output (graded.glb or fixed.glb).

The source GLBs are 4-5 M triangles and 130-170 MB: too heavy for a browser page or an
artifact (32 MiB per file). This bakes the yaw_root and placement transforms into the
vertices, decimates by vertex clustering (UV seams kept: the key includes a coarse UV cell),
recomputes area-weighted normals (smoothed across UV seams: normals are summed per position cell) and writes one primitive with the base colour texture
resized to JPEG. Preview only: never a runtime mesh (ADR-0003) and never reviewed.

  web_preview.py graded.glb out.glb [--tris 400000] [--tex 2048] [--quality 85]

Exit 2 if the target cannot be reached within the search (output is not written).
"""
import argparse
import io
import json
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tripo_pipeline import read_glb, mesh_arrays, base_color_image  # noqa: E402


def world_matrix(j):
    """Compose node TRS along the single scene chain (yaw_root -> mesh node)."""
    def trs(n):
        m = np.eye(4)
        if "matrix" in n:
            return np.array(n["matrix"], float).reshape(4, 4).T
        x, y, z, w = n.get("rotation", [0, 0, 0, 1])
        r = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                      [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                      [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
        m[:3, :3] = r * np.array(n.get("scale", [1, 1, 1]))
        m[:3, 3] = n.get("translation", [0, 0, 0])
        return m
    m = np.eye(4)
    idx = j["scenes"][j.get("scene", 0)]["nodes"][0]
    while True:
        n = j["nodes"][idx]
        m = m @ trs(n)
        if "mesh" in n:
            return m
        idx = n["children"][0]


def cluster(P, UV, I, cell, uvcell):
    q = np.floor(P / cell).astype(np.int64)
    u = np.floor(UV / uvcell).astype(np.int64)
    # position: one mean per position cell, shared by every UV copy of it, so the two sides
    # of a UV seam stay welded (averaging per (position, UV) key opened cracks along seams)
    _, pinv, pcnt = np.unique(q, axis=0, return_inverse=True, return_counts=True)
    pinv = pinv.ravel()
    Pm = np.zeros((len(pcnt), 3)); np.add.at(Pm, pinv, P); Pm /= pcnt[:, None]
    key = np.stack([pinv, u[:, 0], u[:, 1]], 1)
    _, inv, cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True)
    inv = inv.ravel()
    k = len(cnt)
    UV2 = np.zeros((k, 2)); np.add.at(UV2, inv, UV); UV2 /= cnt[:, None]
    P2 = np.zeros((k, 3)); P2[inv] = Pm[pinv]
    T = inv[I]
    ok = (T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])
    T = T[ok]
    T = T[np.unique(np.sort(T, 1), axis=0, return_index=True)[1]]
    used = np.unique(T)
    remap = -np.ones(k, np.int64); remap[used] = np.arange(len(used))
    return P2[used], UV2[used], remap[T]


def normals(P, T):
    fn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]])
    vn = np.zeros_like(P)
    for c in range(3):
        np.add.at(vn, T[:, c], fn)
    _, g = np.unique(P, axis=0, return_inverse=True)   # UV copies of one point share a normal
    g = g.ravel()
    gs = np.zeros((g.max() + 1, 3)); np.add.at(gs, g, vn)
    vn = gs[g]
    return vn / (np.linalg.norm(vn, axis=1)[:, None] + 1e-12)


def write(path, P, N, UV, T, jpg):
    parts, views, accs = [], [], []

    def add(raw, target=None):
        off = sum(len(p) for p in parts)
        pad = (-len(raw)) % 4
        parts.append(raw + b"\0" * pad)
        v = {"buffer": 0, "byteOffset": off, "byteLength": len(raw)}
        if target:
            v["target"] = target
        views.append(v)
        return len(views) - 1

    def acc(arr, ctype, typ, target, mm=False):
        a = {"bufferView": add(arr.tobytes(), target), "componentType": ctype, "count": len(arr), "type": typ}
        if mm:
            a["min"] = arr.min(0).tolist(); a["max"] = arr.max(0).tolist()
        accs.append(a)
        return len(accs) - 1

    pa = acc(P.astype(np.float32), 5126, "VEC3", 34962, True)
    na = acc(N.astype(np.float32), 5126, "VEC3", 34962)
    ua = acc(UV.astype(np.float32), 5126, "VEC2", 34962)
    ia = acc(T.astype(np.uint32).ravel(), 5125, "SCALAR", 34963)
    img = add(jpg)
    j = {"asset": {"version": "2.0", "generator": "lang-may web_preview.py"},
         "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"mesh": 0, "name": "preview"}],
         "meshes": [{"primitives": [{"attributes": {"POSITION": pa, "NORMAL": na, "TEXCOORD_0": ua},
                                     "indices": ia, "material": 0}]}],
         "materials": [{"pbrMetallicRoughness": {"baseColorTexture": {"index": 0}, "metallicFactor": 0,
                                                 "roughnessFactor": 0.85}}],
         "textures": [{"source": 0, "sampler": 0}], "samplers": [{"magFilter": 9729, "minFilter": 9987}],
         "images": [{"bufferView": img, "mimeType": "image/jpeg"}],
         "bufferViews": views, "accessors": accs}
    binc = b"".join(parts)
    j["buffers"] = [{"byteLength": len(binc)}]
    js = json.dumps(j, separators=(",", ":")).encode()
    js += b" " * ((-len(js)) % 4)
    with open(path, "wb") as f:
        f.write(b"glTF" + (2).to_bytes(4, "little") + (12 + 8 + len(js) + 8 + len(binc)).to_bytes(4, "little"))
        f.write(len(js).to_bytes(4, "little") + b"JSON" + js)
        f.write(len(binc).to_bytes(4, "little") + b"BIN\0" + binc)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("glb"); ap.add_argument("out")
    ap.add_argument("--tris", type=int, default=400000)
    ap.add_argument("--tex", type=int, default=2048)
    ap.add_argument("--quality", type=int, default=85)
    a = ap.parse_args(argv)
    j, binc = read_glb(a.glb)
    _, P, I, UV = mesh_arrays(j, binc)
    m = world_matrix(j)
    P = P @ m[:3, :3].T + m[:3, 3]
    ext = float((P.max(0) - P.min(0)).max())
    # the triangle count falls roughly with cell^2: search the cell size
    cell, best = ext / 400, None
    for _ in range(12):
        Pc, UVc, T = cluster(P, UV, I, cell, cell / ext * 8)
        best = (Pc, UVc, T, cell)
        r = len(T) / a.tris
        if 0.85 <= r <= 1.0:
            break
        cell *= math.sqrt(r) * (1.03 if r > 1 else 0.97)
    Pc, UVc, T, cell = best
    if len(T) > a.tris * 1.25:
        sys.exit(f"NOT WRITTEN: {len(T)} triangles after search, target {a.tris}")
    _, tex = base_color_image(j, binc)
    tex.thumbnail((a.tex, a.tex))
    buf = io.BytesIO(); tex.save(buf, "JPEG", quality=a.quality)
    write(a.out, Pc, normals(Pc, T), UVc, T, buf.getvalue())
    print(f"{len(I)} -> {len(T)} triangles, cell {cell:.4f} m, size {(Pc.max(0) - Pc.min(0)).round(3).tolist()}, "
          f"{os.path.getsize(a.out) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()

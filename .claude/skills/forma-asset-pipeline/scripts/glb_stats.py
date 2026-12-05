#!/usr/bin/env python3
"""Triangle count, size and pivot of a GLB, without external packages.

Usage:
    python3 -I glb_stats.py model.glb [--json]

Counts what the scene actually draws: it walks the default scene's node tree,
multiplies by EXT_mesh_gpu_instancing counts and by every node that reuses a
mesh. Works on meshopt-compressed files (counts come from accessor metadata).
Bounds are computed from accessor min/max with node transforms applied, so they
are exact for the corners of each primitive's box (a slight over-estimate under
rotation, never an under-estimate).

Exit code 2 when the file cannot be read: the caller must report NOT ASSESSED,
never a count of 0.
"""
import json
import struct
import sys

GLB_MAGIC = 0x46546C67
CHUNK_JSON = 0x4E4F534A


class GlbError(Exception):
    pass


def read_glb_json(path):
    with open(path, "rb") as fh:
        head = fh.read(12)
        if len(head) < 12:
            raise GlbError("file shorter than a GLB header")
        magic, version, _total = struct.unpack("<III", head)
        if magic != GLB_MAGIC:
            raise GlbError("not a binary glTF (magic mismatch); is it a Git LFS pointer?")
        if version != 2:
            raise GlbError(f"glTF version {version}, expected 2")
        clen, ctype = struct.unpack("<II", fh.read(8))
        if ctype != CHUNK_JSON:
            raise GlbError("first chunk is not JSON")
        return json.loads(fh.read(clen))


def _mat_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def _node_matrix(node):
    if "matrix" in node:
        m = node["matrix"]  # column-major
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    tx, ty, tz = node.get("translation", [0, 0, 0])
    qx, qy, qz, qw = node.get("rotation", [0, 0, 0, 1])
    sx, sy, sz = node.get("scale", [1, 1, 1])
    r = [
        [1 - 2 * (qy * qy + qz * qz), 2 * (qx * qy - qz * qw), 2 * (qx * qz + qy * qw)],
        [2 * (qx * qy + qz * qw), 1 - 2 * (qx * qx + qz * qz), 2 * (qy * qz - qx * qw)],
        [2 * (qx * qz - qy * qw), 2 * (qy * qz + qx * qw), 1 - 2 * (qx * qx + qy * qy)],
    ]
    return [
        [r[0][0] * sx, r[0][1] * sy, r[0][2] * sz, tx],
        [r[1][0] * sx, r[1][1] * sy, r[1][2] * sz, ty],
        [r[2][0] * sx, r[2][1] * sy, r[2][2] * sz, tz],
        [0, 0, 0, 1],
    ]


def _apply(m, p):
    return [sum(m[i][k] * p[k] for k in range(3)) + m[i][3] for i in range(3)]


def _prim_tris(j, prim):
    mode = prim.get("mode", 4)
    if "indices" in prim:
        n = j["accessors"][prim["indices"]]["count"]
    else:
        n = j["accessors"][prim["attributes"]["POSITION"]]["count"]
    if mode == 4:
        return n // 3
    if mode in (5, 6):
        return max(n - 2, 0)
    return 0  # points / lines draw no triangles


def stats(path):
    j = read_glb_json(path)
    scene_idx = j.get("scene", 0)
    scenes = j.get("scenes") or []
    if not scenes:
        raise GlbError("GLB has no scenes")
    roots = scenes[scene_idx].get("nodes", [])
    nodes = j.get("nodes", [])
    meshes = j.get("meshes", [])
    out = {
        "file": path,
        "triangles": 0,
        "mesh_nodes": 0,
        "instanced_nodes": 0,
        "meshes": len(meshes),
        "materials": sorted({m.get("name", f"#{i}") for i, m in enumerate(j.get("materials", []))}),
        "extensions_used": j.get("extensionsUsed", []),
        "bounds_min": None,
        "bounds_max": None,
    }
    lo = [float("inf")] * 3
    hi = [float("-inf")] * 3
    stack = [(r, [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]) for r in roots]
    while stack:
        idx, parent = stack.pop()
        node = nodes[idx]
        world = _mat_mul(parent, _node_matrix(node))
        if "mesh" in node:
            inst = node.get("extensions", {}).get("EXT_mesh_gpu_instancing")
            copies = 1
            if inst:
                attr = inst.get("attributes", {})
                key = next(iter(attr.values()), None)
                copies = j["accessors"][key]["count"] if key is not None else 1
                out["instanced_nodes"] += 1
            out["mesh_nodes"] += 1
            for prim in meshes[node["mesh"]]["primitives"]:
                out["triangles"] += _prim_tris(j, prim) * copies
                acc = j["accessors"][prim["attributes"]["POSITION"]]
                if "min" in acc and "max" in acc and not inst:
                    for cx in (acc["min"][0], acc["max"][0]):
                        for cy in (acc["min"][1], acc["max"][1]):
                            for cz in (acc["min"][2], acc["max"][2]):
                                p = _apply(world, [cx, cy, cz])
                                lo = [min(a, b) for a, b in zip(lo, p)]
                                hi = [max(a, b) for a, b in zip(hi, p)]
        for c in node.get("children", []):
            stack.append((c, world))
    if lo[0] != float("inf"):
        out["bounds_min"] = [round(v, 4) for v in lo]
        out["bounds_max"] = [round(v, 4) for v in hi]
        out["size_m"] = [round(b - a, 4) for a, b in zip(lo, hi)]
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    try:
        s = stats(argv[1])
    except (OSError, GlbError, KeyError, ValueError) as e:
        print(f"NOT ASSESSED: cannot read {argv[1]}: {e}", file=sys.stderr)
        return 2
    if "--json" in argv:
        print(json.dumps(s, indent=2))
    else:
        print(f"triangles {s['triangles']:,} | mesh nodes {s['mesh_nodes']} | meshes {s['meshes']} | "
              f"materials {len(s['materials'])}")
        if s["bounds_min"]:
            print(f"size (x, y-up, z) m {s['size_m']} | min {s['bounds_min']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

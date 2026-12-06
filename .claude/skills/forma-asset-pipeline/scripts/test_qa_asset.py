"""Self-tests for qa_asset.py: each gate is watched failing on a synthetic GLB.

Run: python3 -m pytest -q .claude/skills/forma-asset-pipeline/scripts/test_qa_asset.py
"""
import json
import struct

import pytest

import qa_asset


def write_glb(path, parts, yaw_root=True, material=None):
    """parts: list of (name, (x, y, z) centre, (sx, sy, sz) size). JSON-only GLB."""
    accessors, meshes, nodes = [], [], []
    for i, (name, c, s) in enumerate(parts):
        lo = [c[k] - s[k] / 2 for k in range(3)]
        hi = [c[k] + s[k] / 2 for k in range(3)]
        accessors.append({"count": 36, "type": "VEC3", "componentType": 5126, "min": lo, "max": hi})
        meshes.append({"primitives": [{"attributes": {"POSITION": i}}]})
        nodes.append({"name": name, "mesh": i})
    root = {"name": "yaw_root", "rotation": [0, 0.5446, 0, 0.8387],
            "children": list(range(len(nodes)))}
    nodes.append(root)
    doc = {"asset": {"version": "2.0"}, "scene": 0, "scenes": [{"nodes": [len(nodes) - 1]}],
           "nodes": nodes, "meshes": meshes, "accessors": accessors}
    if material:
        doc["materials"] = [material]
    js = json.dumps(doc).encode()
    js += b" " * (-len(js) % 4)
    with open(path, "wb") as fh:
        fh.write(struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(js)))
        fh.write(struct.pack("<II", len(js), 0x4E4F534A))
        fh.write(js)
    return str(path)


def make_doc(tests):
    return {"asset": "t", "frame_root": "yaw_root", "tests": [
        dict({"hypothesis": "h", "source": "s"}, **t) for t in tests]}


def run(tmp_path, tests, glb=None, extra=()):
    tp = tmp_path / "t.json"
    tp.write_text(json.dumps(make_doc(tests)))
    args = [str(tp)] + (["--glb", glb] if glb else []) + list(extra) + ["--json"]
    return qa_asset.main(args)


def tile_rows(n_rows, per_row):
    return [(f"tilef{r}_{c}", (c * 0.1, 0.8 + r * 0.05, 0.4 - r * 0.1), (0.09, 0.02, 0.15))
            for r in range(n_rows) for c in range(per_row)]


ROWS = {"id": "rows", "kind": "clusters", "nodes": "^tilef", "axis": "y", "gap": 0.01,
        "stat": "count", "expect": {"min": 7, "max": 8}}


def test_red_without_glb(tmp_path):
    assert run(tmp_path, [ROWS]) == 2  # NOT ASSESSED, never PASS


def test_rows_pass_and_fail(tmp_path):
    good = write_glb(tmp_path / "g.glb", tile_rows(7, 19))
    bad = write_glb(tmp_path / "b.glb", tile_rows(5, 19))
    assert run(tmp_path, [ROWS], good) == 0
    assert run(tmp_path, [ROWS], bad) == 1


def test_house_frame_ignores_yaw(tmp_path):
    glb = write_glb(tmp_path / "w.glb", [("wfront", (0, 0.5, 0), (1.6, 1.0, 0.1))])
    t = {"id": "len", "kind": "extent", "nodes": "^wfront$", "axis": "x",
         "expect": {"target": 1.6, "tol_pct": 1}}
    assert run(tmp_path, [t], glb) == 0


def test_no_matching_node_is_not_assessed(tmp_path):
    glb = write_glb(tmp_path / "w.glb", [("wfront", (0, 0.5, 0), (1.6, 1.0, 0.1))])
    t = {"id": "x", "kind": "extent", "nodes": "^nothing$", "axis": "x", "expect": {"min": 0}}
    assert run(tmp_path, [t], glb) == 2


def test_ratio_with_difference(tmp_path):
    parts = [("wfront", (0, 0.5, 0), (1.6, 1.0, 0.1)), ("pil1", (0, 0.5, 0.35), (0.08, 1.0, 0.08)),
             ("dd1L0", (-0.07, 0.4, -0.03), (0.14, 0.46, 0.016)),
             ("dd1L1", (0.07, 0.4, -0.03), (0.14, 0.46, 0.016))]
    glb = write_glb(tmp_path / "p.glb", parts)
    t = {"id": "porch", "kind": "ratio",
         "num": {"a": {"nodes": "^pil1$", "axis": "z", "stat": "center"},
                 "b": {"nodes": "^wfront$", "axis": "z", "stat": "max"}},
         "den": {"nodes": "^dd1L[01]$", "axis": "x"}, "expect": {"target": 1.07, "tol_pct": 5}}
    assert run(tmp_path, [t], glb) == 0
    t["expect"] = {"target": 2.0, "tol_pct": 5}
    assert run(tmp_path, [t], glb) == 1


def test_info_test_never_gates(tmp_path):
    bad = write_glb(tmp_path / "b.glb", tile_rows(5, 19))
    assert run(tmp_path, [dict(ROWS, gate=False)], bad) == 0


def test_report_row_and_missing_report(tmp_path):
    rep = tmp_path / "r.json"
    rep.write_text(json.dumps({"rows": [
        {"group": "texture", "check": "roof fine 8px", "verdict": "FAIL", "value": "x"},
        {"group": "texture", "check": "door coarse", "verdict": "NOT ASSESSED", "note": "few"},
        {"group": "silhouette", "check": "IoU", "verdict": "PASS", "value": "0.83"},
        {"group": "silhouette", "check": "mismatch", "verdict": "INFO"}]}))
    t = lambda c, g="texture": {"id": c, "kind": "report", "group": g, "check": c}  # noqa: E731
    assert run(tmp_path, [t("IoU", "silhouette")], extra=["--report", str(rep)]) == 0
    assert run(tmp_path, [t("roof fine")], extra=["--report", str(rep)]) == 1
    assert run(tmp_path, [t("door coarse")], extra=["--report", str(rep)]) == 2
    assert run(tmp_path, [t("mismatch", "silhouette")], extra=["--report", str(rep)]) == 2
    assert run(tmp_path, [t("IoU", "silhouette")]) == 2  # no report given


def test_material_colour(tmp_path):
    mat = {"name": "ngoi0", "pbrMetallicRoughness": {"baseColorFactor": [0.565, 0.122, 0.034, 1]}}
    glb = write_glb(tmp_path / "m.glb", [("a", (0, 0, 0), (1, 1, 1))], material=mat)
    t = {"id": "c", "kind": "material_rgb", "material": "ngoi0", "target": [198, 98, 52],
         "expect": {"max": 12}}
    assert run(tmp_path, [t], glb) == 0
    t["target"] = [60, 120, 200]
    assert run(tmp_path, [t], glb) == 1


def test_bad_tests_file(tmp_path):
    tp = tmp_path / "t.json"
    tp.write_text(json.dumps({"tests": [{"id": "a", "kind": "extent"}]}))
    assert qa_asset.main([str(tp)]) == 3


def test_measurement(tmp_path):
    m = tmp_path / "m.json"
    m.write_text(json.dumps({"gable_front_ratio": 0.145}))
    t = {"id": "g", "kind": "measurement", "name": "gable_front_ratio",
         "expect": {"target": 0.149, "tol_pct": 10}}
    assert run(tmp_path, [t], extra=["--measurements", str(m)]) == 0
    assert run(tmp_path, [t]) == 2


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
